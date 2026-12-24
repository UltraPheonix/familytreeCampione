"""Lay out the "Tree map" (whole family) view. Standard library only.

An hourglass layout centred on the first person in the tables:
- every couple sits side by side, with their children directly below;
- the father's ancestors spread to the left and the mother's to the right;
- brothers, sisters, cousins and their families sit beside their own branch;
- anyone left over (in-laws' relatives and so on) is placed next to the nearest
  relative already on the map.
Rows are generations. Positions are in pixels for cards of size W x H.
"""
from collections import defaultdict

W, H = 168, 46      # card size in the viewer
GAP = 22            # space between cards in a row
SPOUSE_GAP = 14     # space between partners
ROW = 118           # distance between generation rows


def _ok(row):
    return row.get("status") != "lead"


def whole_family_layout(data):
    people = {p["id"]: p for p in data.get("People", []) if _ok(p)}
    if not people:
        return None
    root = next(iter(people))
    rels = [r for r in data["Relationships"] if _ok(r) and r["from_id"] in people and r["to_id"] in people]
    parents, children, spouses, sibs = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    for r in rels:
        a, b = r["from_id"], r["to_id"]
        if r["type"].endswith("parent"):
            if a not in parents[b]:
                parents[b].append(a)
            if b not in children[a]:
                children[a].append(b)
        elif r["type"] in ("sibling", "half_sibling"):
            sibs[a].append(b)
            sibs[b].append(a)
        else:
            if b not in spouses[a]:
                spouses[a].append(b)
            if a not in spouses[b]:
                spouses[b].append(a)

    year = {}
    for e in data["Events"]:
        if _ok(e) and str(e.get("sort_year", "")).isdigit():
            for pid in e["person_ids"]:
                y = int(e["sort_year"])
                year[pid] = min(year.get(pid, y), y)

    def by_age(ids):
        return sorted(ids, key=lambda i: (year.get(i, 9999), i))

    # generations from the root
    gen, todo = {root: 0}, [root]
    while todo:
        x = todo.pop(0)
        for y, d in ([(p, -1) for p in parents[x]] + [(c, 1) for c in children[x]] +
                     [(s, 0) for s in spouses[x]] + [(s, 0) for s in sibs[x]]):
            if y not in gen:
                gen[y] = gen[x] + d
                todo.append(y)

    pos = {}
    occ = defaultdict(list)

    def clash(cells, dx):
        for _, x, r in cells:
            x0, x1 = x + dx, x + dx + W
            for a, b in occ[r]:
                if not (x1 + GAP <= a or x0 >= b + GAP):
                    return (x0, x1, a, b)
        return None

    def commit(cells, dx, direction):
        for _ in range(5000):
            c = clash(cells, dx)
            if not c:
                break
            x0, x1, a, b = c
            dx += (b + GAP - x0) if direction > 0 else -(x1 + GAP - a)
        for pid, x, r in cells:
            pos[pid] = x + dx
            occ[r].append((x + dx, x + dx + W))
        return dx

    def desc_block(p, placed):
        """Tidy descendant tree of p as relative cells, skipping anyone already placed."""
        unit = [p] + [s for s in spouses[p] if s not in pos and s not in placed and gen.get(s) == gen[p]]
        placed.update(unit)
        kids = []
        for u in unit:
            for c in by_age(children[u]):
                if c not in placed and c not in pos and c in gen and c not in kids:
                    kids.append(c)
        sub, x = [], 0
        for c in kids:
            if c in placed:
                continue
            cells, w = desc_block(c, placed)
            sub.extend((pid, cx + x, r) for pid, cx, r in cells)
            x += w + GAP
        kids_w = max(0, x - GAP)
        unit_w = len(unit) * W + (len(unit) - 1) * SPOUSE_GAP
        width = max(unit_w, kids_w)
        ux = (width - unit_w) / 2
        sub = [(pid, cx + (width - kids_w) / 2, r) for pid, cx, r in sub]
        cells = [(u, ux + i * (W + SPOUSE_GAP), gen[u]) for i, u in enumerate(unit)] + sub
        return cells, width

    def place_block(p, x_target, direction):
        cells, w = desc_block(p, set())
        px = next(cx for pid, cx, _ in cells if pid == p)
        return commit(cells, x_target - px, direction)

    # 1. the root and their own family
    place_block(root, 0, 1)

    # 2. the direct line first, one generation at a time, so it stays compact:
    #    the father's side moves left when it needs room, the mother's side right
    side, level, direct = {root: 0}, [root], [root]
    while level:
        nxt = []
        for x in sorted(level, key=lambda i: abs(pos[i] - pos[root])):
            ps = [p for p in parents[x] if p in gen][:2]
            new = [p for p in ps if p not in pos]
            if new:
                uw = len(new) * W + (len(new) - 1) * SPOUSE_GAP
                d = side[x] or (1 if len(ps) == 1 else 0)
                cells = [(p, i * (W + SPOUSE_GAP), gen[p]) for i, p in enumerate(new)]
                target = pos[x] + W / 2 - uw / 2
                if d == 0:  # root's parents: nothing is in the way yet
                    d = 1
                commit(cells, target, d)
            for i, p in enumerate(ps):
                if p not in side:
                    side[p] = side[x] or (-1 if (len(ps) == 2 and i == 0) else 1)
                    nxt.append(p)
                    direct.append(p)
        level = nxt

    # 3. brothers, sisters and their families beside each direct ancestor, nearest generations first
    for x in direct:
        d = side[x] or 1
        kids = []
        for p in [q for q in parents[x] if q in pos][:2]:
            for c in by_age(children[p]):
                if c != x and c not in kids and c in gen and c not in pos:
                    kids.append(c)
        edge = pos[x]
        for s in (kids if d > 0 else list(reversed(kids))):
            if s in pos:
                continue
            cells, w = desc_block(s, set())
            sx = next(cx for pid, cx, _ in cells if pid == s)
            target = edge + W + GAP if d > 0 else edge - GAP - W
            commit(cells, target - sx, d)
            edge = pos[s]
        for s in spouses[x]:
            if s not in pos and gen.get(s) == gen[x]:
                place_block(s, pos[x] + d * (W + SPOUSE_GAP), d)

    # 4. everyone else connected, next to the nearest relative already placed
    for _ in range(20):
        left = [p for p in gen if p not in pos]
        if not left:
            break
        for p in sorted(left, key=lambda i: (abs(gen[i]), i)):
            if p in pos:
                continue
            sp = next((s for s in spouses[p] if s in pos), None)
            if sp:
                place_block(p, pos[sp] + W + SPOUSE_GAP, 1)
                continue
            anchor = (next((c for c in children[p] if c in pos), None) or next((q for q in parents[p] if q in pos), None)
                      or next((s for s in sibs[p] if s in pos), None))
            if anchor:
                place_block(p, pos[anchor], 1)

    rmin = min(gen[p] for p in pos)
    x0 = min(pos.values())
    nodes = {p: [round(pos[p] - x0, 1), (gen[p] - rmin) * ROW] for p in pos}
    unions = defaultdict(list)
    for c, ps in parents.items():
        if c in nodes and ps and all(p in nodes for p in ps):
            unions[tuple(sorted(ps))].append(c)
    for a, bs in spouses.items():
        for b in bs:
            if a in nodes and b in nodes:
                unions.setdefault(tuple(sorted((a, b))), [])
    return {"nodes": nodes, "unions": [{"p": list(k), "c": v} for k, v in unions.items()], "w": W, "h": H}
