"""Validate the project and rebuild the private offline viewer. Python 3.9+, standard library only."""
import csv, sys
import hashlib
import json
import os
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote, urlsplit
from graphlib import TopologicalSorter, CycleError

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = {
    "Sources": ("S", "id title kind citation locator url file accessed notes"),
    "People": ("P", "id name aliases privacy status source_ids notes"),
    "Relationships": ("R", "id from_id to_id type status source_ids notes"),
    "Events": ("E", "id person_ids event date_text sort_year place status source_ids notes"),
    "Questions": ("Q", "id person_ids question status next_search source_ids notes"),
}
PARENTS = {"parent", "biological_parent", "adoptive_parent", "step_parent"}
TYPES = PARENTS | {"partner", "spouse", "former_spouse", "sibling", "half_sibling"}
REQUIRED = {"Sources":"title kind citation locator", "People":"name privacy status source_ids",
            "Relationships":"from_id to_id type status source_ids", "Events":"person_ids event status source_ids",
            "Questions":"question status"}

def check(ok, message):
    if not ok:
        raise ValueError(message)

def read_tables():
    data, by_id, errors = {}, {}, []
    for table, (prefix, fields) in SCHEMA.items():
        rows = data[table] = []
        path = ROOT / 'Tables' / (table + '.csv')
        with path.open(encoding='utf-8-sig', newline='') as stream:
            rd = csv.DictReader(stream, strict=True)
            check(rd.fieldnames == fields.split(), f"{table}.csv expected columns {fields}")
            for row in rd:
                label = f"{table}.csv line {rd.line_num}"
                if None in row or None in row.values():
                    errors.append(label + " has the wrong field count")
                    continue
                item = {k:v.strip() for k,v in row.items()}
                if not any(item.values()):
                    continue
                key = item["id"]
                if not re.fullmatch(prefix + r"[0-9]+", key) or key in by_id:
                    errors.append(label + " invalid or repeated ID " + key)
                    continue
                item["_location"] = label
                by_id[key] = item
                rows.append(item)
    edges, pairs = {}, set()
    for table, rows in data.items():
        for r in rows:
            label = r.pop("_location")
            try:
                for k in REQUIRED[table].split():
                    check(r[k], "missing " + k)
                if "status" in r:
                    choices = {"open","blocked","resolved"} if table == "Questions" else {"supported","family","lead"}
                    check(r["status"] in choices, "invalid status")
                if table == "Sources":
                    if r["url"]:
                        u = urlsplit(r["url"])
                        check(u.scheme in {"http","https"} and u.hostname and not u.username
                              and not re.search(r"[\s\\]",r["url"]), "use a public http(s) URL")
                    if r["file"]:
                        f = Path(r["file"])
                        check(not f.is_absolute() and ".." not in f.parts and "\\" not in r["file"]
                              and ":" not in r["file"], "use a project-relative path")
                        target = (ROOT / f).resolve()
                        check(ROOT in target.parents and target.is_file(), "missing or outside project " + str(f))
                        r["file_link"] = "../" + quote(f.as_posix())
                if table == "People":
                    check(r["privacy"] in {"living","deceased","unknown"}, "invalid privacy")
                if table == "Events":
                    check(not r["sort_year"] or re.fullmatch(r"-?[0-9]{1,4}",r["sort_year"]), "invalid sort_year")
                if table == "Questions":
                    check(r["notes"] if r["status"] == "resolved" else r["next_search"], "give a next search or resolution")
                if table == "Relationships":
                    a,b,kind = r["from_id"],r["to_id"],r["type"]
                    check(kind in TYPES and a!=b, "unknown relationship type or self-link")
                    pair = (kind, a, b) if kind in PARENTS else (kind,*sorted([a,b]))
                    check(pair not in pairs, "duplicate relationship")
                    pairs.add(pair)
                    r["person_ids"] = a + "|" + b
                    if kind in PARENTS and r["status"] != "lead":
                        edges.setdefault(b,set()).add(a)
                for key,prefix in [("source_ids","S"),("person_ids","P")]:
                    if key not in r:
                        continue
                    ids = [x.strip() for x in r[key].split("|")] if r[key] else []
                    check(len(ids)==len(set(ids)), "repeated " + key)
                    for i in ids:
                        check(i.startswith(prefix) and i in by_id, "missing reference " + i)
                        if prefix == "P" and table != "Questions" and by_id[i]["status"] == "lead":
                            check(r["status"] == "lead", "reference to a lead must be marked lead")
                    r[key] = ids
            except ValueError as err:
                errors.append(f"{label} ({r['id']}) {err}")
    try:
        tuple(TopologicalSorter(edges).static_order())
    except CycleError as err:
        errors.append("Parent cycle " + " -> ".join(err.args[1]))
    check(not errors, "\n".join(errors))
    return data

def build_app(page):
    """Write sw.js, which lets the site be installed and opened offline. Its version is a
    fingerprint of every file it keeps, so any change to the site reaches installed copies."""
    keep = [page, ROOT / "index.html", ROOT / "manifest.webmanifest"]
    keep += sorted(p for p in (ROOT / "App").rglob("*") if p.suffix in {".png", ".svg", ".woff2"} and not p.name.startswith("screen-"))
    source = (ROOT / "Tools" / "sw.js").read_text(encoding="utf-8")
    digest = hashlib.sha256(source.encode())
    for f in keep:
        digest.update(f.read_bytes())
    files = ["./"] + [quote(f.relative_to(ROOT).as_posix()) for f in keep]
    text = source.replace("__VERSION__", digest.hexdigest()[:12]).replace("__FILES__", json.dumps(files))
    (ROOT / "sw.js").write_text(text, encoding="utf-8")
    print("Built sw.js", digest.hexdigest()[:12], len(files), "files")

def main():
    sys.path.insert(0, str(ROOT / "Tools"))
    data = read_tables()
    template = (ROOT / "Tools" / "viewer.html").read_text(encoding="utf-8")
    check(template.count("__TABLES__") == 1, "Missing template marker")
    counts = {t: len(rows) for t, rows in data.items()}
    try:
        from layout import whole_family_layout
        lay = whole_family_layout(data)
    except Exception:
        lay = None
    if lay:
        data = dict(data, Layout=lay)
    # Curated list of notable people, kept outside the tables so it can be
    # edited without touching the evidence. Anyone living is dropped.
    nfile = ROOT / 'Tools' / 'notable.csv'
    if nfile.exists():
        people = {r['id']: r for r in data['People']}
        notable = []
        with nfile.open(encoding='utf-8-sig', newline='') as stream:
            for row in csv.DictReader(stream, strict=True):
                person = people.get(row['id'])
                check(person is not None, f"notable.csv names {row['id']}, who is not in People.csv")
                if person['privacy'] == 'living':
                    continue
                notable.append(row)
        data = dict(data, Notable=notable)
    # Outlines and town positions for the Places map, made by Tools/make_map.mjs.
    mfile = ROOT / 'Tools' / 'map.json'
    if mfile.exists():
        data = dict(data, Map=json.loads(mfile.read_text(encoding='utf-8')))
    # Living people appear by name only, so research questions about them stay out of the public page.
    living = {r['id']: r['name'] for r in data['People'] if r['privacy'] == 'living'}
    names = [n for n in living.values() if len(n.split()) > 1]
    def about_living(q):
        text = ' '.join([q['question'], q['next_search'], q['notes']])
        return any(i in living for i in q['person_ids']) or any(i in living for i in re.findall(r'P\d{3,5}', text)) or any(n in text for n in names)
    kept = [q for q in data['Questions'] if not about_living(q)]
    print(f"Left out {len(data['Questions']) - len(kept)} questions that mention living people")
    data = dict(data, Questions=kept)
    raw = json.dumps(data, ensure_ascii=True).replace("<",r"\u003c").replace(">",r"\u003e").replace("&",r"\u0026")
    out = ROOT / "Results" / "Family tree.html"
    out.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile("w",encoding="utf-8",delete=False,dir=out.parent) as tmp:
        tmp.write(template.replace("__TABLES__",raw))
    os.replace(tmp.name, out)
    print("Built Results/Family tree.html", counts)
    build_app(out)

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as err:
        raise SystemExit("Build stopped. Check your tables.\n" + str(err))
