# Research Data Navigator

## What this skill does (plain language)

The Research Data Navigator helps UCSD students, faculty, and researchers find and work with research datasets. Ask it something like "Is there data about wildfire risk in San Diego?" and it searches the UCSD Library's curated research data collections, the Library's A-Z database list, and the Library's data guides, then answers with direct links, short descriptions, and access notes (open vs. library sign-in required). It can also explain a dataset in more depth, suggest analyses it could support, compare two datasets, or help you get started analyzing one. Its answers are grounded in a local snapshot of Library content: it does not guess links or invent datasets, and every link it gives is checked against that snapshot before it is shown.

## How the pieces fit together (technical overview)

The skill is a set of instructions plus a small data pipeline. Content from the Library's shared Google Drive folder is downloaded to a local, date-stamped folder, normalized into a SQLite database, and queried at response time. A link checker validates every cited URL against that database. Nothing in the Drive folders is ever modified.

```
Google Drive (read-only source)
        |  refresh_data.ps1  (download + flatten + remove zips)
        v
data/Library Content Sources-YYYYMMDD/   (raw snapshot: CSVs, JSON, HTML)
        |  build_database.py  (parse, score, index)
        v
data/library_content.sqlite             (searchable database with FTS indexes)
        |                                   |
        v                                   v
   SKILL.md (query rules)            check_links.py (link validation)
        |
        v
   references/*.md (hierarchy, source map, response shapes)
```

### Files

- **SKILL.md** - The entry point the assistant loads. Defines user-facing framing, semantic-search expansion, source routing, result formatting, mandatory link-integrity checks, task routing (discover / understand / analyze / access / compare), and result-ranking rules (data over documents, collection-level responses for large collections, tier deduplication, A-Z tag priority).
- **build_database.py** - Rebuilds `data/library_content.sqlite` from the most recent date-stamped snapshot folder. Loads A-Z database JSON, DAMS collection and object CSVs, and LibGuides HTML; creates FTS5 full-text indexes; scores each object's data-likeness from its component file types; computes per-collection object counts and data shares; and records snapshot metadata.
- **check_links.py** - Validates DAMS ARKs and resource URLs cited in any markdown against the database. Reports ERROR (unresolvable or wrong-type ARK), MISMATCH (link text does not match record title), and WARN (truncated or unmatched library URL). Mandatory before finalizing any response that contains links.
- **refresh_data.ps1** - Downloads the shared Drive folder with gdown into `data/Library Content Sources-YYYYMMDD/`, flattens gdown's nesting, removes zip archives, and reports the file inventory.
- **script_utils.py** - Shared helper module (UTF-8 stdout setup) used by both Python scripts.
- **references/dams-structure.md** - How the Research Data Collections metadata hierarchy fits together (Unit > Collection > Object > Component), how records join across export files, and how spreadsheet rows map to public web URLs. Consult for file-level questions.
- **references/response_patterns.md** - Response shapes per task type (discovery, dataset understanding, comparison, analysis, access), plus persona-aware depth guidance.
- **references/source_map.md** - The refresh workflow, snapshot-date rule, and pointer to the raw export fallback in Drive.
- **expert-review-needed.md** - Open items where skill behavior or wording needs review by library subject experts before it is treated as settled guidance.
- **data/library_content.sqlite** - The built database (searchable tables and FTS indexes). Regenerated, not hand-edited.
- **data/Library Content Sources-YYYYMMDD/** - Raw downloaded snapshots; one per refresh run.
- **tests/** - Live transcripts of real question-and-answer test runs (`01`-`12`, named by task type and topic).
- **tests/archive/** - Superseded test iterations and QA meta-documents, kept for history.
- **agents/openai.yaml** - Harness display metadata for the skill.

### Data model quick reference

| Table | Contents |
|---|---|
| `dams_collections` | Collection-level records with per-collection object counts and data share |
| `dams_objects` | The searchable dataset level, with `data_score` / `is_data_object` and resolved collection context |
| `dams_components` | File-level lookup layer (not FTS-indexed), joined to objects via parent ARK |
| `az_databases` | A-Z database list with a `is_datasets_stats` tag flag |
| `libguides_assets` | Individual assets extracted from the Data & Statistics guide HTML |
| `*_fts` tables | FTS5 full-text indexes over the corresponding tables |
| `unified_search` | Convenience view across A-Z, objects, and LibGuides |
| `db_metadata` | Snapshot date, build time, row counts, collection-size statistics |

## Local setup: getting the data (removable step)

The `data/` folder is not tracked in version control (large files), so a fresh clone contains no grounding content. The skill cannot work without it: `check_links.py` exits with "Database not found," `build_database.py` raises `FileNotFoundError` for the snapshot folder, and because the skill is only allowed to cite database-verified links, it will not produce grounded answers until the data exists.

**Automated setup (for local testing).** Run these two commands from the skill root:

```
powershell -File refresh_data.ps1    # downloads the Drive snapshot into data/ (installs gdown if needed)
python build_database.py             # builds data/library_content.sqlite
```

`refresh_data.ps1` is the entire automation piece, and it is deliberately easy to remove later: it touches only `data/` (download, flatten, zip cleanup), never the Drive source, and deleting the script plus `data/` leaves the rest of the skill intact. For hosted deployment, replace this step with whatever snapshot distribution the deployment environment uses - the database build and skill queries do not care how `data/Library Content Sources-YYYYMMDD/` arrived.

**Manual alternative.** Download the folder directly from https://drive.google.com/drive/folders/1J1twiIPc3HPAPSfEEbOSwz3_T31MED2_ into `data/` as a date-stamped folder named `Library Content Sources-YYYYMMDD` (flat, with the export subfolders `A_Z_Databases/`, `DAMS metadata/`, and `LibGuides/` at its top level), then run `python build_database.py`.

## Iteration log

**1. Initial build.** The skill was created from the product requirements document with grounding content sourced from the shared Drive folder. SKILL.md established the core behaviors - grounded answers only, user-facing framing that hides internal source names, source routing across the three Library sources, and task routing by question type. Reference documents captured the response patterns and the source map.

**2. Local storage and the SQLite pipeline.** The grounding content moved from Drive to a local, date-stamped working copy with a reusable refresh script, and the raw exports were normalized into a single SQLite database with full-text search indexes. Tests were run against the database-backed workflow, with special attention to how DAMS collection, object, and component levels relate to each other. A standalone structure document was written so future file-level queries would resolve records correctly.

**3. Response quality refinement.** Feedback from test rounds drove the ranking rules: prioritize data-tagged and data-formatted content, search collections before objects, keep components as a fallback, and respond at the collection level for very large collections. Data-likeness scoring was derived from component file types so document-heavy collections no longer outrank real datasets, and A-Z results learned to prioritize "Datasets & Statistics"-tagged entries with URL verification for untagged ones. A second round of six new-domain questions confirmed the improvements and caught remaining issues.

**4. DAMS structure corrections.** Detailed review of the metadata established that assembled and provenance collections are functionally equivalent, that components and sub-components attach directly to objects, and that curator-only administrative objects and the Public Source Download flag carry no useful signal for AI projects. These corrections were folded into the structure document and the skill. Query behavior settled on object-level responses with appropriate collection context.

**5. Link integrity as a rule.** An audit revealed that some earlier test responses contained plausible-looking but wrong ARKs and truncated URLs, so link checking was promoted from hygiene to a mandatory rule: every response with links must be validated against the database before it is sent. A dedicated checker was built and hardened (OpenAthens URL decoding, NULL handling, generic-anchor tolerance), all historical test documents were corrected against the database, and the full audit now passes clean.

**6. Streamlining.** A holistic review identified complexity accumulated during iteration, and the approved items were implemented without changing behavior: a generic FTS builder, extracted data-scoring functions, a single read of the collection CSV, deduplicated ranking rules between SKILL.md and the response patterns, snapshot-frozen counts removed from the structure document, a trimmed source map, and superseded tests archived. The rebuilt database matched the previous build exactly.
