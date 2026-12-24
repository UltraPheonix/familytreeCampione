"""Optional: lay out the "Whole family" view with Graphviz dot, if it is installed.

Couples sit side by side, children hang from the couple, and dot keeps crossings low.
If dot is missing, the viewer falls back to its own in-browser layout. Standard library only.
"""
import shutil
import subprocess

W, H = 168, 46  # card size in the viewer, in pixels


def _visible(row):
    return row.get("status") != "lead"


def whole_family_layout(data):
    dot = shutil.which("dot")
    if not dot or not data.get("People"):
        return None
    people = {p["id"]: p for p in data["People"] if _visible(p)}
    root = next(iter(people), None)
    rels = [r for r in data["Relationships"] if _visible(r) and r["from_id"] in people and r["to_id"] in people]
    parents, spouses = {}, {}
    for r in rels:
        if r["type"].endswith("parent"):
            parents.setdefault(r["to_id"], set()).add(r["from_id"])
        elif r["type"] not in ("sibling", "half_sibling"):
            spouses.setdefault(r["from_id"], set()).add(r["to_id"])
            spouses.setdefault(r["to_id"], set()).add(r["from_id"])
    sibs = {}
    for r in rels:
        if r["type"] in ("sibling", "half_sibling"):
            sibs.setdefault(r["from_id"], set()).add(r["to_id"])
            sibs.setdefault(r["to_id"], set()).add(r["from_id"])
    # everyone connected to the root
    nbr = {}
    for c, ps in parents.items():
        for p in ps:
            nbr.setdefault(c, set()).add(p)
            nbr.setdefault(p, set()).add(c)
    for d in (spouses, sibs):
        for a, bs in d.items():
            nbr.setdefault(a, set()).update(bs)
    seen, todo = {root}, [root]
    while todo:
        x = todo.pop()
        for y in nbr.get(x, ()):
            if y not in seen:
                seen.add(y)
                todo.append(y)
    # unions: one per parent set, plus childless couples
    unions = {}
    for c, ps in parents.items():
        if c in seen:
            unions.setdefault(tuple(sorted(ps)), []).append(c)
    for a, bs in spouses.items():
        for b in bs:
            if a in seen and b in seen:
                unions.setdefault(tuple(sorted((a, b))), [])
    # a child with one recorded parent whose parent also has a couple union: keep it separate but near
    lines = ["digraph G {", "graph [rankdir=TB, nodesep=0.3, ranksep=0.95, splines=false, mclimit=4, searchsize=200];",
             f'node [shape=box, fixedsize=true, width={W/72:.3f}, height={H/72:.3f}, label=""];']
    for pid in sorted(seen):
        lines.append(f'"{pid}";')
    for i, (ps, kids) in enumerate(sorted(unions.items())):
        u = f"U{i}"
        lines.append(f'"{u}" [shape=point, width=0.01, height=0.01, fixedsize=true];')
        if len(ps) == 2:
            a, b = ps
            lines.append(f'{{rank=same; "{a}" -> "{u}" -> "{b}" [weight=40, minlen=1];}}')
        else:
            lines.append(f'"{ps[0]}" -> "{u}" [weight=40, minlen=0];')
        for k in sorted(kids):
            lines.append(f'"{u}" -> "{k}" [weight=4];')
    lines.append("}")
    try:
        out = subprocess.run([dot, "-Tplain"], input="\n".join(lines), capture_output=True, text=True, timeout=120, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    nodes, upos = {}, {}
    scale = 72.0
    height = 0
    for line in out.splitlines():
        f = line.split()
        if f[0] == "graph":
            height = float(f[3]) * scale
        elif f[0] == "node":
            name, x, y = f[1].strip('"'), float(f[2]) * scale, float(f[3]) * scale
            (upos if name.startswith("U") else nodes)[name] = [round(x - W / 2, 1), round(height - y - H / 2, 1)]
    uni = []
    for i, (ps, kids) in enumerate(sorted(unions.items())):
        if f"U{i}" in upos:
            uni.append({"p": list(ps), "c": sorted(kids)})
    return {"nodes": nodes, "unions": uni, "w": W, "h": H}
