"""Validates DAMS ARKs and resource URLs cited in markdown against library_content.sqlite.

Usage:
  python check_links.py FILE [FILE ...]
  python check_links.py --all        # every .md file under tests/
  python check_links.py --stdin      # read markdown from stdin

Issue levels:
  ERROR    DAMS ARK missing from the database, or linked as the wrong record type.
  MISMATCH DAMS ARK resolves, but the link text does not match the record title.
  WARN     OpenAthens (A-Z) URL does not match any az_databases record, or a
           library-curated URL appears truncated relative to the database record.
  INFO     External URL (not library-curated); cannot be verified offline.

Exits non-zero if any ERROR is found.
"""
import argparse, glob, os, re, sqlite3, sys
from urllib.parse import unquote, urlparse, parse_qs

from script_utils import setup_stdout

setup_stdout()

SKILL_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(SKILL_DIR, "data", "library_content.sqlite")

MD_LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
DAMS_URL = re.compile(r"library\.ucsd\.edu/dc/(collection|object)/([a-zA-Z0-9]+)", re.I)

GENERIC_ANCHORS = {"uc san diego research data collections"}
ANCHOR_STOPWORDS = {"the", "a", "an", "of", "in", "for", "and", "to",
                    "page", "collection", "object", "data"}


def is_generic_anchor(link_text):
    """Site-wide names and short navigational anchors ("collection page")
    are not meaningful title comparisons."""
    low = link_text.lower().strip()
    return low in GENERIC_ANCHORS or low.endswith(("collection page", "object page"))


def norm_title(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def titles_match(link_text, title):
    if is_generic_anchor(link_text):
        return True
    a, b = norm_title(link_text), norm_title(title)
    if not a or not b:
        return True
    # A short descriptive anchor whose informative tokens all appear in the
    # title ("the CW3E collection") is a match, not a mismatch.
    tokens = [t for t in re.findall(r"[a-z0-9]+", link_text.lower()) if t not in ANCHOR_STOPWORDS]
    if tokens and all(t in b for t in tokens):
        return True
    return a == b or a in b or b in a


def load_db():
    db = sqlite3.connect(DB_PATH)
    return {
        "coll": dict(db.execute('SELECT "Object Unique ID", Title FROM dams_collections')),
        "objs": dict(db.execute("SELECT object_ark, title FROM dams_objects")),
        "az": set(r[0] for r in db.execute("SELECT url FROM az_databases") if r[0]),
        "lg": set(r[0] for r in db.execute("SELECT url FROM libguides_assets") if r[0]),
    }


def check_text(text, db):
    issues = []
    verified = unverified = 0
    all_urls = list(db["az"]) + list(db["lg"])
    for lineno, line in enumerate(text.splitlines(), 1):
        for link_text, url in MD_LINK.findall(line):
            if "go.openathens.net" in url:
                qs = parse_qs(urlparse(url).query)
                target = unquote(qs.get("url", [""])[0]) if qs.get("url") else ""
                if target:
                    url = target
            m = DAMS_URL.search(url)
            if m:
                kind, ark = m.group(1).lower(), m.group(2)
                if kind == "collection":
                    if ark in db["coll"]:
                        title = db["coll"][ark]
                        if not titles_match(link_text, title):
                            issues.append((lineno, "MISMATCH", f"{ark}: link text {link_text!r} vs collection title {title!r}"))
                    elif ark in db["objs"]:
                        issues.append((lineno, "ERROR", f"{ark} is an object ARK but linked as a collection"))
                    else:
                        issues.append((lineno, "ERROR", f"{ark} not found in dams_collections"))
                else:
                    if ark in db["objs"]:
                        title = db["objs"][ark]
                        if not titles_match(link_text, title):
                            issues.append((lineno, "MISMATCH", f"{ark}: link text {link_text!r} vs object title {title!r}"))
                    elif ark in db["coll"]:
                        issues.append((lineno, "ERROR", f"{ark} is a collection ARK but linked as an object"))
                    else:
                        issues.append((lineno, "ERROR", f"{ark} not found in dams_objects"))
            else:
                if url in db["az"] or url in db["lg"]:
                    verified += 1
                elif "go.openathens.net" in url:
                    issues.append((lineno, "WARN", f"OpenAthens URL does not match any A-Z record: {url[:90]}"))
                elif any(u.startswith(url) for u in all_urls):
                    issues.append((lineno, "WARN", f"URL appears truncated relative to the database record: {url[:90]}"))
                elif url.startswith("http"):
                    unverified += 1
    return issues, verified, unverified


def report(label, text, db):
    issues, verified, unverified = check_text(text, db)
    print(f"\n== {label}: {verified} verified links, {unverified} unverified external ==")
    has_error = False
    for lineno, level, msg in issues:
        print(f"  [{level}] line {lineno}: {msg}")
        if level == "ERROR":
            has_error = True
    if not issues:
        print("  no issues")
    return has_error


def read_markdown(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description="Check DAMS/resource links in markdown against the database")
    parser.add_argument("files", nargs="*")
    parser.add_argument("--all", action="store_true", help="check every .md file under tests/")
    parser.add_argument("--stdin", action="store_true", help="read markdown from stdin")
    args = parser.parse_args()

    if not os.path.exists(DB_PATH):
        print(f"Database not found: {DB_PATH}")
        sys.exit(2)
    db = load_db()

    targets = []
    if args.all:
        targets = [(os.path.relpath(p, SKILL_DIR), read_markdown(p))
                   for p in sorted(glob.glob(os.path.join(SKILL_DIR, "tests", "*.md")))]
    elif args.files:
        targets = [(p, read_markdown(p)) for p in args.files]
    if args.stdin:
        targets.append(("<stdin>", sys.stdin.read()))

    any_error = any(report(label, text, db) for label, text in targets)
    sys.exit(1 if any_error else 0)


if __name__ == "__main__":
    main()
