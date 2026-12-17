"""
Builds library_content.sqlite from the latest Library Content Sources folder.
Usage: python build_database.py [--data-dir PATH]
Recreates the database from scratch each run (safe to re-run after refresh).
"""
import json, os, csv, re, sqlite3, glob, argparse, statistics
from datetime import datetime
import html as html_mod

from script_utils import setup_stdout

setup_stdout()

# Data-likeness signals from component file types. Tabular and container
# files are the strongest signals; images count as research data only in
# collections that are not document-oriented (policy PDFs, slides,
# newspaper scans); software never counts as data on its own but boosts
# objects whose data files are analysis-ready.
TABULAR_EXTS = {"csv","tsv","xls","xlsx","dbf","dta","sav","por","rdata","rds",
                "mat","nc","cdf","hdf","hdf5","h5","parquet","fits","fit",
                "grib","grib2","grd","geojson","shp","shx","gpkg","sqlite",
                "db","sas7bdat","xpt"}
CONTAINER_EXTS = {"zip","tar","tgz","gz","bz2","xz","7z","rar","iso"}
OTHER_DATA_EXTS = {"bin","dat","raw","asc","xml","json","yaml","yml","kml","gpx"}
IMAGE_EXTS = {"jpg","jpeg","png","tif","tiff","jp2","gif","bmp"}
SOFTWARE_EXTS = {"py","r","ipynb","rmd","m","c","cc","cpp","h","f","f90","for",
                 "java","js","jl","pl","sas","do","exe","dll","jar","sh","bat","sql","nb"}
DOCUMENT_EXTS = {"pdf","doc","docx","ppt","pptx","odt","odp","rtf","epub"}

# Key DAMS collection fields stored as named columns; everything else in the
# export goes into other_metadata as a JSON blob.
COLLECTION_KEY_FIELDS = [
    "Level",
    "Object Unique ID", "Title", "Brief description", "Note:description",
    "Note:preferred citation", "Note:scope and content", "Note:funding",
    "Note:extent", "Access control", "Restriction message",
    "Subject:geographic", "Subject:topic", "Subject:topic FAST",
    "Date:collected", "Begin date", "End date", "Date:issued",
    "Type of Resource", "Language", "unit"
]


def find_latest_folder(data_dir):
    """Find the most recent Library Content Sources-YYYYMMDD folder."""
    pattern = os.path.join(data_dir, "Library Content Sources-*")
    candidates = sorted(glob.glob(pattern), reverse=True)
    if not candidates:
        raise FileNotFoundError(f"No Library Content Sources folders found in {data_dir}")
    # Prefer extracted folders over zips
    for c in candidates:
        if os.path.isdir(c):
            return c
    raise FileNotFoundError(f"No extracted folder found in {data_dir}")


def build_fts(db, fts_table, content_table, columns, select_sql, content_rowid="rowid"):
    """Create an external-content FTS5 index over an existing table."""
    col_list = ", ".join(columns)
    db.execute(f"DROP TABLE IF EXISTS {fts_table}")
    db.execute(f"""
        CREATE VIRTUAL TABLE {fts_table} USING fts5(
            {col_list},
            content='{content_table}', content_rowid='{content_rowid}'
        )
    """)
    db.execute(f"INSERT INTO {fts_table}(rowid, {col_list}) {select_sql}")
    print(f"  {fts_table}: FTS5 index created")


def build_az_tables(db, source_dir):
    """Load az_databases.json into az_databases table with FTS."""
    az_path = os.path.join(source_dir, "A_Z_Databases", "az_databases.json")
    if not os.path.exists(az_path):
        print("  az_databases.json not found, skipping A-Z tables")
        return 0

    with open(az_path, encoding="utf-8") as f:
        records = json.load(f)

    db.execute("""
        CREATE TABLE IF NOT EXISTS az_databases (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT DEFAULT '',
            more_info TEXT DEFAULT '',
            url TEXT,
            friendly_url TEXT,
            vendor TEXT,
            types TEXT DEFAULT '[]',
            subjects TEXT DEFAULT '[]',
            featured_subjects TEXT DEFAULT '[]',
            access_notes TEXT DEFAULT '[]',
            alt_names TEXT DEFAULT '[]',
            created TEXT,
            updated TEXT,
            is_datasets_stats INTEGER DEFAULT 0,
            source_type TEXT NOT NULL DEFAULT 'az'
        )
    """)

    for r in records:
        types_list = r.get("types", []) or []
        is_ds_stats = 1 if any(
            "datasets" in t.lower() and "statistics" in t.lower() for t in types_list
        ) else 0
        db.execute("""
            INSERT OR REPLACE INTO az_databases
            (id, name, description, more_info, url, friendly_url, vendor,
             types, subjects, featured_subjects, access_notes, alt_names,
             created, updated, is_datasets_stats, source_type)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            r.get("id"), r.get("name"), r.get("description", ""),
            r.get("more_info", ""), r.get("url"), r.get("friendly_url"),
            r.get("vendor"),
            json.dumps(r.get("types", [])),
            json.dumps(r.get("subjects", [])),
            json.dumps(r.get("featured_subjects", [])),
            json.dumps(r.get("access_notes", [])),
            json.dumps(r.get("alt_names", [])),
            r.get("created"), r.get("updated"), is_ds_stats, "az"
        ))

    count = len(records)
    print(f"  az_databases: {count} rows")
    return count


def load_dams_collections(source_dir):
    """Read the collection CSV once; shared by the collections table and the
    object-to-collection title join."""
    dams_path = os.path.join(source_dir, "DAMS metadata", "dams collection md.csv")
    if not os.path.exists(dams_path):
        print("  dams collection md.csv not found, skipping DAMS tables")
        return []
    with open(dams_path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def build_dams_tables(db, coll_rows):
    """Load collection rows into dams_collections."""
    all_cols = list(coll_rows[0].keys()) if coll_rows else []
    db.execute("DROP TABLE IF EXISTS dams_collections")
    db.execute("""
        CREATE TABLE dams_collections (
            rowid_num INTEGER PRIMARY KEY,
            source_type TEXT NOT NULL DEFAULT 'dams',
            other_metadata TEXT DEFAULT '{}',
            "Level" TEXT,
            "Object Unique ID" TEXT,
            "Title" TEXT,
            "Brief description" TEXT,
            "Note:description" TEXT,
            "Note:preferred citation" TEXT,
            "Note:scope and content" TEXT,
            "Note:funding" TEXT,
            "Note:extent" TEXT,
            "Access control" TEXT,
            "Restriction message" TEXT,
            "Subject:geographic" TEXT,
            "Subject:topic" TEXT,
            "Subject:topic FAST" TEXT,
            "Date:collected" TEXT,
            "Begin date" TEXT,
            "End date" TEXT,
            "Date:issued" TEXT,
            "Type of Resource" TEXT,
            "Language" TEXT,
            "unit" TEXT,
            n_objects INTEGER DEFAULT 0,
            n_data_objects INTEGER DEFAULT 0,
            data_share REAL
        )
    """)
    cols = ", ".join(f'"{c}"' for c in COLLECTION_KEY_FIELDS)
    placeholders = ", ".join(["?"] * len(COLLECTION_KEY_FIELDS))
    for i, row in enumerate(coll_rows):
        other = {c: row.get(c, "") for c in all_cols
                 if c not in COLLECTION_KEY_FIELDS and row.get(c)}
        db.execute(f"""
            INSERT INTO dams_collections
            (rowid_num, source_type, other_metadata, {cols})
            VALUES (?, ?, ?, {placeholders})
        """, [i + 1, "dams", json.dumps(other)] + [row.get(c, "") for c in COLLECTION_KEY_FIELDS])

    print(f"  dams_collections: {len(coll_rows)} rows, {len(all_cols)} columns")
    return len(coll_rows)


def parse_collection_refs(value):
    """Parse 'Title @ ark' collection references into a list of (title, ark) pairs."""
    refs = []
    for part in re.split(r"[;|]", value or ""):
        part = part.strip()
        if not part:
            continue
        if "@" in part:
            title, ark = part.rsplit("@", 1)
            refs.append((title.strip(), ark.strip()))
        else:
            refs.append(("", part.strip()))
    return refs


def classify_component_files(db):
    """Count tabular, container, image, software, document, and other file
    extensions per parent object from the components table."""
    counts = {}
    for parent, fname in db.execute("SELECT parent_object_ark, file_name FROM dams_components"):
        ext = fname.rsplit(".", 1)[-1].lower() if "." in (fname or "") else ""
        c = counts.setdefault(parent, {"tab": 0, "cont": 0, "other": 0, "img": 0, "soft": 0, "doc": 0})
        if ext in TABULAR_EXTS:
            c["tab"] += 1
        elif ext in CONTAINER_EXTS:
            c["cont"] += 1
        elif ext in OTHER_DATA_EXTS:
            c["other"] += 1
        elif ext in IMAGE_EXTS:
            c["img"] += 1
        elif ext in SOFTWARE_EXTS:
            c["soft"] += 1
        elif ext in DOCUMENT_EXTS:
            c["doc"] += 1
    return counts


def score_object_data_likeness(db, obj_files):
    """Score each object's data-likeness from its component file mix and
    update dams_objects.data_score / is_data_object. Returns the count of
    objects classified as data."""
    obj_rows = db.execute("SELECT object_ark, collection_ark FROM dams_objects").fetchall()

    # Document-heavy collections demote image files to weak data signals.
    coll_stats = {}
    for ark, coll in obj_rows:
        s = coll_stats.setdefault(coll, [0, 0])  # [objects with doc files, total objects]
        s[1] += 1
        if obj_files.get(ark, {}).get("doc", 0) > 0:
            s[0] += 1

    score_updates = []
    for ark, coll in obj_rows:
        f = obj_files.get(ark, {})
        tab, cont, other = f.get("tab", 0), f.get("cont", 0), f.get("other", 0)
        img, soft = f.get("img", 0), f.get("soft", 0)
        doc_n, total = coll_stats.get(coll, [0, 0])
        doc_oriented = total > 0 and doc_n / total >= 0.5
        img_weight = 0.5 if not doc_oriented else 0.1
        score = (3.0 * min(tab, 5) + 2.0 * min(cont, 5) + 1.5 * min(other, 5)
                 + img_weight * min(img, 5)
                 + (0.5 if soft > 0 and (tab + cont + other) > 0 else 0.0))
        is_data = 1 if ((tab + cont + other) > 0 or (img > 0 and not doc_oriented)) else 0
        score_updates.append((score, is_data, ark))
    db.executemany("UPDATE dams_objects SET data_score = ?, is_data_object = ? WHERE object_ark = ?", score_updates)
    return sum(1 for _, d, _ in score_updates if d)


def build_dams_objects_components(db, source_dir, coll_rows):
    """Load object volumes into dams_objects and dams_components tables.

    Objects are the searchable dataset level; components are a lookup layer
    beneath them and are deliberately not FTS-indexed. Data-likeness scoring
    runs after all volumes are loaded.
    """
    dams_dir = os.path.join(source_dir, "DAMS metadata")
    volume_paths = sorted(glob.glob(os.path.join(dams_dir, "dams object md vol *.csv")),
                          key=lambda p: int(re.search(r"vol (\d+)", p).group(1)))
    if not volume_paths:
        print("  dams object md vol *.csv not found, skipping DAMS object tables")
        return 0, 0, 0.0, 0.0

    # Object rows carry collection context resolved from the collection rows.
    coll_titles = {r["Object Unique ID"]: (r.get("Title") or "").strip() for r in coll_rows}

    db.execute("DROP TABLE IF EXISTS dams_objects")
    db.execute("DROP TABLE IF EXISTS dams_components")
    db.execute("""
        CREATE TABLE dams_objects (
            rowid_num INTEGER PRIMARY KEY,
            object_ark TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            preferred_citation TEXT DEFAULT '',
            doi TEXT DEFAULT '',
            igsn TEXT DEFAULT '',
            data_score REAL DEFAULT 0,
            is_data_object INTEGER DEFAULT 0,
            access_control TEXT DEFAULT '',
            restriction_message TEXT DEFAULT '',
            copyright_status TEXT DEFAULT '',
            license_note TEXT DEFAULT '',
            license_uri TEXT DEFAULT '',
            type_of_resource TEXT DEFAULT '',
            language TEXT DEFAULT '',
            geographic TEXT DEFAULT '',
            topics TEXT DEFAULT '',
            date_collected TEXT DEFAULT '',
            begin_date TEXT DEFAULT '',
            end_date TEXT DEFAULT '',
            date_issued TEXT DEFAULT '',
            collection_ark TEXT,
            collection_title TEXT DEFAULT '',
            extra_collections TEXT DEFAULT '[]',
            source_type TEXT NOT NULL DEFAULT 'dams'
        )
    """)
    db.execute("CREATE INDEX idx_dams_objects_collection ON dams_objects(collection_ark)")
    db.execute("""
        CREATE TABLE dams_components (
            rowid_num INTEGER PRIMARY KEY,
            component_ark TEXT NOT NULL,
            parent_object_ark TEXT NOT NULL,
            level TEXT NOT NULL,
            title TEXT DEFAULT '',
            file_name TEXT DEFAULT '',
            file_use TEXT DEFAULT ''
        )
    """)
    db.execute("CREATE INDEX idx_dams_components_parent ON dams_components(parent_object_ark)")
    db.execute("CREATE INDEX idx_dams_components_ark ON dams_components(component_ark)")

    def first_nonempty(row, *names):
        for n in names:
            v = (row.get(n) or "").strip()
            if v:
                return v
        return ""

    obj_count = 0
    comp_count = 0
    for vol_path in volume_paths:
        with open(vol_path, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                level = (row.get("Level") or "").strip()
                ark = (row.get("Object Unique ID") or "").strip()
                if not ark:
                    continue
                if level in ("Component", "Sub-component"):
                    parent = ark.rsplit("/", 1)[0]
                    db.execute("""
                        INSERT INTO dams_components
                        (component_ark, parent_object_ark, level, title, file_name, file_use)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (ark, parent, level,
                          (row.get("Title") or "").strip(),
                          (row.get("File name") or "").strip(),
                          (row.get("File use") or "").strip()))
                    comp_count += 1
                elif level == "Object":
                    title = (row.get("Title") or "").strip()
                    # Administrative records hold deposit paperwork, not data.
                    if title.lower().startswith("administrative object"):
                        continue
                    refs = parse_collection_refs(row.get("collection(s)"))
                    primary = refs[0] if refs else (None, None)
                    extras = refs[1:]
                    description = first_nonempty(row, "Note:description", "Note:scope and content", "Note:")
                    doi = first_nonempty(row, "Identifier:DOI", "Identifier:doi", "Identifier:EDM")
                    db.execute("""
                        INSERT INTO dams_objects
                        (rowid_num, object_ark, title, description, preferred_citation,
                         doi, igsn, access_control, restriction_message,
                         copyright_status, license_note, license_uri, type_of_resource,
                         language, geographic, topics, date_collected, begin_date,
                         end_date, date_issued, collection_ark, collection_title,
                         extra_collections, source_type)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        obj_count + 1, ark, title, description,
                        (row.get("Note:preferred citation") or "").strip(),
                        doi, (row.get("Identifier:igsn") or "").strip(),
                        (row.get("Access control") or "").strip(),
                        (row.get("Restriction message") or "").strip(),
                        (row.get("copyrightStatus") or "").strip(),
                        (row.get("license:licenseNote") or "").strip(),
                        (row.get("license:licenseURI") or "").strip(),
                        (row.get("Type of Resource") or "").strip(),
                        (row.get("Language") or "").strip(),
                        (row.get("Subject:geographic") or "").strip(),
                        ((row.get("Subject:topic") or "") + " " + (row.get("Subject:topic FAST") or "")).strip(),
                        (row.get("Date:collected") or "").strip(),
                        (row.get("Begin date") or "").strip(),
                        (row.get("End date") or "").strip(),
                        (row.get("Date:issued") or "").strip(),
                        primary[1],
                        coll_titles.get(primary[1], "") if primary[1] else "",
                        json.dumps(extras, ensure_ascii=False),
                        "dams",
                    ))
                    obj_count += 1

    obj_files = classify_component_files(db)
    n_data_objects = score_object_data_likeness(db, obj_files)

    # Object counts per collection drive the large-collection threshold.
    db.execute("""UPDATE dams_collections SET n_objects = (
        SELECT COUNT(*) FROM dams_objects o
        WHERE o.collection_ark = dams_collections."Object Unique ID")""")
    db.execute("""UPDATE dams_collections SET n_data_objects = (
        SELECT COUNT(*) FROM dams_objects o
        WHERE o.collection_ark = dams_collections."Object Unique ID" AND o.is_data_object = 1)""")
    db.execute("""UPDATE dams_collections SET data_share =
        CAST(n_data_objects AS REAL) / NULLIF(n_objects, 0)""")
    coll_counts = [r[0] for r in db.execute("SELECT n_objects FROM dams_collections WHERE n_objects > 0")]
    mean_objects = statistics.mean(coll_counts) if coll_counts else 0.0
    median_objects = statistics.median(coll_counts) if coll_counts else 0.0

    print(f"  dams_objects: {obj_count} rows (administrative objects filtered)")
    print(f"  dams_components: {comp_count} rows")
    print(f"  data-classified objects: {n_data_objects}")
    print(f"  collection object counts: mean {mean_objects:.1f}, median {median_objects:.1f}")
    return obj_count, comp_count, mean_objects, median_objects


def build_libguides_tables(db, source_dir):
    """Parse LibGuides HTML and extract individual assets into libguides_assets table."""
    lg_path = os.path.join(source_dir, "LibGuides",
        "Home - Data & Statistics Sources - LibGuides at University of California San Diego.html")
    if not os.path.exists(lg_path):
        print("  LibGuides HTML not found, skipping LibGuides tables")
        return 0

    with open(lg_path, encoding="utf-8", errors="replace") as f:
        raw = f.read()

    # Find each s-lg-content-{id} block
    pattern = re.compile(
        r'<div\s+id="s-lg-content-(\d+)"[^>]*>(.*?)</div>\s*</li>',
        re.DOTALL
    )
    assets = []
    for match in pattern.finditer(raw):
        content_id = match.group(1)
        block = match.group(2)

        # Extract the main link
        link_match = re.search(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', block, re.DOTALL)
        if not link_match:
            continue
        url = link_match.group(1).strip()
        title = re.sub(r"<[^>]+>", "", link_match.group(2)).strip()
        title = re.sub(r"\s+", " ", title)
        title = html_mod.unescape(title)

        # Extract description
        desc_match = re.search(
            r'<div[^>]*id="s-lg-database-desc-' + content_id + r'"[^>]*>(.*?)</div>',
            block, re.DOTALL
        )
        description = ""
        if desc_match:
            description = re.sub(r"<[^>]+>", " ", desc_match.group(1))
            description = re.sub(r"\s+", " ", description).strip()
            description = html_mod.unescape(description)

        # Extract section/context (look backwards for the nearest box header)
        before = raw[max(0, match.start() - 3000):match.start()]
        box_match = re.findall(r'<h[23][^>]*>(.*?)</h[23]>', before, re.DOTALL)
        section = ""
        if box_match:
            section = re.sub(r"<[^>]+>", "", box_match[-1]).strip()
            section = re.sub(r"\s+", " ", section)
            section = html_mod.unescape(section)

        if title and len(title) > 1:
            assets.append((content_id, title, url, description, section))

    db.execute("DROP TABLE IF EXISTS libguides_assets")
    db.execute("""
        CREATE TABLE libguides_assets (
            content_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            description TEXT DEFAULT '',
            section TEXT DEFAULT '',
            source_type TEXT NOT NULL DEFAULT 'libguides'
        )
    """)
    for cid, title, url, desc, section in assets:
        db.execute("""
            INSERT OR REPLACE INTO libguides_assets
            (content_id, title, url, description, section, source_type)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (cid, title, url, desc, section, "libguides"))

    count = len(assets)
    print(f"  libguides_assets: {count} rows")
    return count


def create_unified_view(db):
    """Create a view that unions searchable results from all three sources."""
    db.execute("DROP VIEW IF EXISTS unified_search")
    db.execute("""
        CREATE VIEW unified_search AS
        SELECT
            a.name AS title,
            COALESCE(a.friendly_url, a.url) AS url,
            a.description AS description,
            'az' AS source_type,
            a.rowid AS source_rowid
        FROM az_databases a
        UNION ALL
        SELECT
            o.title,
            'https://library.ucsd.edu/dc/object/' || o.object_ark AS url,
            o.description,
            'dams' AS source_type,
            o.rowid_num AS source_rowid
        FROM dams_objects o
        UNION ALL
        SELECT
            l.title,
            l.url,
            l.description,
            'libguides' AS source_type,
            l.rowid AS source_rowid
        FROM libguides_assets l
    """)
    print("  unified_search: view created")


def derive_snapshot_date(source_dir):
    """Extract YYYYMMDD from the folder name (or its parent for nested gdown output)."""
    name = os.path.basename(source_dir)
    if "Library Content Sources-" in name:
        return name.replace("Library Content Sources-", "")
    return os.path.basename(os.path.dirname(source_dir)).replace("Library Content Sources-", "")


def main():
    parser = argparse.ArgumentParser(description="Build library_content.sqlite from latest Library Content Sources folder")
    parser.add_argument("--data-dir", default=os.path.join(os.path.dirname(__file__), "data"))
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    skill_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = args.data_dir if os.path.isabs(args.data_dir) else os.path.join(skill_dir, args.data_dir)
    output = args.output or os.path.join(data_dir, "library_content.sqlite")

    source_dir = find_latest_folder(data_dir)
    # gdown may nest a "Library Content Sources" subfolder
    inner = os.path.join(source_dir, "Library Content Sources")
    if os.path.isdir(inner):
        source_dir = inner

    snapshot_date = derive_snapshot_date(source_dir)
    print(f"Building database from: {source_dir}")
    print(f"Snapshot date: {snapshot_date}")
    print(f"Output: {output}")

    if os.path.exists(output):
        os.remove(output)

    db = sqlite3.connect(output)
    db.execute("PRAGMA journal_mode=WAL")

    az_count = build_az_tables(db, source_dir)
    build_fts(db, "az_fts", "az_databases",
              ["name", "description", "subjects_text", "alt_names_text", "types_text"],
              "SELECT rowid, name, description, subjects, alt_names, types FROM az_databases")
    coll_rows = load_dams_collections(source_dir)
    dams_count = build_dams_tables(db, coll_rows)
    build_fts(db, "dams_fts", "dams_collections",
              ["title", "description", "citation", "geographic", "topics"],
              """SELECT rowid_num AS rowid,
                  COALESCE("Title", ''),
                  COALESCE("Brief description", '') || ' ' || COALESCE("Note:description", ''),
                  COALESCE("Note:preferred citation", ''),
                  COALESCE("Subject:geographic", ''),
                  COALESCE("Subject:topic", '') || ' ' || COALESCE("Subject:topic FAST", '')
              FROM dams_collections""",
              content_rowid="rowid_num")
    obj_count, comp_count, mean_objects, median_objects = build_dams_objects_components(db, source_dir, coll_rows)
    build_fts(db, "dams_objects_fts", "dams_objects",
              ["title", "description", "geographic", "topics"],
              "SELECT rowid_num, title, description, geographic, topics FROM dams_objects",
              content_rowid="rowid_num")
    lg_count = build_libguides_tables(db, source_dir)
    build_fts(db, "libguides_fts", "libguides_assets",
              ["title", "description", "section"],
              "SELECT rowid, title, description, section FROM libguides_assets")
    create_unified_view(db)

    # Store metadata
    db.execute("""
        CREATE TABLE IF NOT EXISTS db_metadata (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    """)
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('snapshot_date', ?)", (snapshot_date,))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('built_at', ?)", (datetime.now().isoformat(),))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('az_count', ?)", (str(az_count),))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('dams_count', ?)", (str(dams_count),))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('dams_objects_count', ?)", (str(obj_count),))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('dams_components_count', ?)", (str(comp_count),))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('mean_objects_per_collection', ?)", (f"{mean_objects:.2f}",))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('median_objects_per_collection', ?)", (f"{median_objects:.2f}",))
    db.execute("INSERT OR REPLACE INTO db_metadata VALUES ('libguides_count', ?)", (str(lg_count),))

    db.commit()
    db.close()

    size = os.path.getsize(output)
    print(f"\nDatabase built: {output} ({size:,} bytes)")
    print(f"  A-Z databases: {az_count}")
    print(f"  DAMS collections: {dams_count}")
    print(f"  DAMS objects: {obj_count}")
    print(f"  DAMS components: {comp_count}")
    print(f"  Objects per collection: mean {mean_objects:.1f}, median {median_objects:.1f}")
    print(f"  LibGuides assets: {lg_count}")


if __name__ == "__main__":
    main()
