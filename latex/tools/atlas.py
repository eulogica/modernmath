#!/usr/bin/env python3
"""The atlas of ModernMath: every statement on one zoomable map, at /atlas/.

The map borrows the picture of the Tau Ceti Atlas (taucetiproject.org/atlas): what is
formalised is a sun at the centre, and everything else lies farther out the more of
what it rests on remains to be formalised. Nothing is judged by hand or by a model:
every number comes from what the two sites already compute.

  * the statements, their entries and their \\uses lists: site_map.read(), as for the
    map on the front page, the proof trees and the dependency graphs;
  * the flags of the results: status.py;
  * the formal links (formal/links/) and, when they are there, the ledger of the Lean
    code (formal/ledger.json, written by formal/tools/ledger.py) and the certificates
    of ModernMath's Lean proofs (formal/tools/formal.py, read_certificates: the folder
    _certificates that the build fetches from the branch formal-data, or the folder
    given with --certificates); a stale certificate counts for nothing;
  * the place of each entry in the tree of MSC2020: msc/entries.tsv.

The distance of a statement from the sun is the work that remains before it is
formalised. A statement counts 0 if it is formalised (a formal link that matches it
in full, or a fully reviewed certificate with complete page coverage), 0.5 if it is formalised in part (a partial link,
a statement without proof, a certificate in part) and 1 otherwise. Its remaining work
is its own count plus the counts of the definitions and results it rests on, directly
or through others, following the \\uses lists of statements and of proofs but not
past a formalised statement (what Mathlib has proved needs nothing more). The work of
an entry is that of all its statements together. Distances run from 0 to 10, as
10 log(1 + work) / log(1 + the largest work of an entry), so the farthest entry is at 10.

The layout: each area of ModernMath is a sector, in the order of MSC2020, clockwise
from the top; within it each sub-area (the first three characters of the entries'
primary codes) is a narrower sector, and each entry a ray in it, in document order.
An entry's statements lie along its ray at their distances, the entry itself at the
tip (its work is at least that of each of its statements). Overlaps are pushed apart
beside the entry's ray and along it, never far from a statement's distance. Formalised statements lie
in the sun, in the direction of their area.

Usage:
  python3 latex/tools/atlas.py SITE [--certificates DIR]
      writes SITE/atlas/index.html (template: atlas.html, next to this file) and
      SITE/atlas/atlas.json, the same data for other tools (see the README there).
  python3 latex/tools/atlas.py --check
      computes the data and prints a summary, without writing anything.

The page keeps its view in the address: #s=<label>, #entry=<source file of a page>,
#area=<area, as in the addresses of the MyST site> or #msc=<class of MSC2020>.
"""
import json
import math
import sys
import zlib
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "formal" / "tools"))
sys.path.insert(0, str(ROOT / "msc" / "tools"))

import depgraph  # noqa: E402
import formal  # noqa: E402
import layout  # noqa: E402
import site_map  # noqa: E402

SITE_URL = layout.SITE
REPO_URL = depgraph.REPO_URL

# The kinds whose remaining work counts when another statement rests on them; a remark,
# an example or a conjecture counts only for itself.
WORK = ("theorem", "proposition", "corollary", "lemma", "definition")
KABBR = {"theorem": "T", "proposition": "P", "corollary": "C", "lemma": "L",
         "definition": "D", "remark": "R", "example": "E", "conjecture": "J"}
FLAGS = {"published": "p", "preprint": "q", "certified": "c"}
PARTIAL = {"partial", "statement"}

# The geometry, in the units of the map. Keep in step with atlas.html.
SUN = 120.0
AREA_GAP = 3.0      # degrees between two areas
SUB_GAP = 0.9       # degrees between two sub-areas of one area
SPREAD = 40.0       # how far a statement may move off its distance to make room
WIDEN = 2.0         # degrees a statement may move beside its entry's ray, besides the ray's own width
SIZE = {"theorem": 3.4, "proposition": 2.8, "corollary": 2.5, "lemma": 2.3, "definition": 2.5,
        "remark": 1.8, "example": 1.8, "conjecture": 3.0}


def radius(d):
    """The distance from the centre of the map of something at distance d (0 to 10)."""
    return SUN + 70 + 110 * d + 6 * d * d


def atlas_url(file=None, label=None, base=SITE_URL):
    """The address of a statement (label), or of the entry with this source file, in the
    atlas; `base` is the site's root, absolute or relative ("..", from the LaTeX site)."""
    where = f"#s={label}" if label else (f"#entry={file}" if file else "")
    return f"{base}/atlas/{where}"


def msc_url(code, base=SITE_URL):
    return f"{base}/atlas/#msc={code}"


def jitter(key, salt=""):
    """A number in [-0.5, 0.5) that depends only on key: the map is the same on every run."""
    return (zlib.crc32((salt + key).encode()) % 10007) / 10007 - 0.5


# ------------------------------------------------------------------------ reading


def read_certificates(folder=None):
    """label -> (coverage, reviewed) from the certificates certify.py writes that are
    current: authenticated at this build, not stale and consistent with the repository
    (formal.read_certificates; its default folder when folder is None)."""
    return {label: ("full" if c["counts"] else "part", c["reviewed"])
            for label, c in formal.read_certificates(folder).items() if c["current"]}


def read_ledger():
    """(source, declaration) -> group, from formal/ledger.json when it is there. Without it,
    a declaration of Mathlib is in group 2 (LEAN-PLAN.md, the ledger) and one of
    ModernMath in group 1."""
    path = ROOT / "formal" / "ledger.json"
    if not path.exists():
        return {}
    try:
        return {(it["source"], it["decl"]): it["group"] for it in json.loads(path.read_text(encoding="utf-8"))}
    except (json.JSONDecodeError, KeyError, TypeError):
        return {}


def lean_item(link, decl, ledger, sources, data):
    """A declaration as the panel lists it: [name, library, match, group of the ledger].
    The ledger leaves out a library that certifies no result (formal.COUNTING_SOURCES):
    its group is 0. The address of the code follows for a library without documentation
    pages, whose declarations the panel cannot address by their names."""
    source = link["source"]
    if source != "modernmath" and source not in formal.COUNTING_SOURCES:
        item = [decl, source, link["match"], 0]
        info = data.get(source, {}).get("declarations", {}).get(decl)
        if info and not sources[source].get("docs"):
            item.append(formal.source_url(sources[source], info))
        return item
    return [decl, source, link["match"], ledger.get((source, decl), 2 if source == "mathlib" else 1)]


def read_tags():
    """label -> permanent tag (latex/tags)."""
    out = {}
    for line in (ROOT / "latex" / "tags").read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2 and not line.startswith("#"):
            out[parts[1]] = parts[0]
    return out


def read_msc():
    """stem -> (primary, secondary) and code -> title, from msc/entries.tsv and MSC2020."""
    import msc
    import pages
    classes = msc.read()
    entries = msc.read_entries(classes)
    codes = {e["stem"]: (e["primary"], e["secondary"]) for e in entries}
    titles = {c: pages.plain(msc.title(c, r)) for c, r in classes.items()}
    return codes, titles


# ------------------------------------------------------------------------ the data


def counts(st, links, certs):
    """label -> (count, formalised): what a statement adds to the remaining work, and
    whether the closure stops there."""
    out = {}
    for label in st:
        match = formal.status(links.get(label, []))
        cert = certs.get(label, (None, False))[0]
        if match in formal.FORMALISED or cert == "full":
            out[label] = (0.0, True)
        elif match in PARTIAL or cert == "part":
            out[label] = (0.5, False)
        else:
            out[label] = (1.0, False)
    return out


def closure(label, deps, count):
    """The statements that label rests on, directly or through others, with label itself,
    not followed past a formalised statement."""
    seen, stack = {label}, [label]
    while stack:
        x = stack.pop()
        if count[x][1]:
            continue
        for u in deps.get(x, ()):
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return seen


def work_of(own, reach, st, count):
    """The remaining work of the statements `own` (a statement, or the statements of an
    entry), whose closure is reach."""
    return sum(count[t][0] for t in reach if t in own or st[t]["kind"] in WORK)


def distance(work, largest):
    return 0.0 if work <= 0 else 10 * math.log1p(work) / math.log1p(largest)


def build(src, flags, links, certs=None, ledger=None, codes=None, titles=None, tags=None,
          commit="unknown"):
    """The data of the atlas, with the layout."""
    tags = read_tags() if tags is None else tags
    certs = certs or {}
    ledger = ledger or {}
    if codes is None or titles is None:
        codes, titles = read_msc()
    st = {s["label"]: s for s in src["statements"]}
    # site_map removes statement uses from the proof list in deps. The individual
    # proofs retain that overlap, so we can explain each edge without counting it twice.
    proof_uses = defaultdict(set)
    for proof in src.get("proofs", []):
        proof_uses[proof["target"]].update(proof["uses"])
    deps, roles = {}, {}
    for label in st:
        d = src["deps"].get(label, {"statement": [], "proof": []})
        deps[label] = [u for u in dict.fromkeys(d["statement"] + d["proof"]) if u in st and u != label]
        statement = set(d["statement"])
        proof = proof_uses[label].union(d["proof"])
        roles[label] = {u: ("P" if u not in statement else "B" if u in proof else "S")
                        for u in deps[label]}
    count = counts(st, links, certs)
    reach = {label: closure(label, deps, count) for label in st}
    swork = {label: work_of({label}, reach[label], st, count) for label in st}

    entries = [e for e in src["entries"]
               if not layout.is_intro(e["file"]) and e["file"] != layout.FRONT]
    members = defaultdict(list)
    for s in src["statements"]:
        members[s["file"]].append(s["label"])
    ework = {}
    for e in entries:
        own = set(members[e["file"]])
        union = set().union(*(reach[l] for l in own)) if own else set()
        ework[e["file"]] = work_of(own, union, st, count)
    largest = max(ework.values()) if ework else 1.0
    sdist = {l: distance(w, largest) for l, w in swork.items()}
    edist = {f: distance(w, largest) for f, w in ework.items()}

    # Sectors: areas in the order of MSC2020, sub-areas in it, entries in document order.
    weight = {e["file"]: 1 + math.sqrt(len(members[e["file"]])) for e in entries}
    areas = []
    for part, title, _ in layout.PARTS:
        es = [e for e in entries if layout.part_of(e["file"]) == part]
        if not es:
            continue
        subs = {}
        for e in es:
            primary = codes.get(e["file"], (part[:2] + "-XX", []))[0]
            subs.setdefault(primary[:3] + "xx", []).append(e)
        areas.append(dict(part=part, title=title, subs=sorted(subs.items())))
    gaps = AREA_GAP * len(areas) + SUB_GAP * sum(len(a["subs"]) - 1 for a in areas)
    total = sum(weight.values())
    per = (360 - gaps) / total
    angle = 0.0
    area_out, sub_out, entry_out = [], [], []
    entry_index, slot = {}, {}
    for ai, a in enumerate(areas):
        a0 = angle
        for si, (code, es) in enumerate(a["subs"]):
            if si:
                angle += SUB_GAP
            s0 = angle
            for e in es:
                w = weight[e["file"]] * per
                slot[e["file"]] = (angle, angle + w, ai, s0)
                angle += w
            sub_out.append(dict(code=code, title=titles.get(code, code), area=ai,
                                a0=round(s0, 3), a1=round(angle, 3),
                                r=0.0, href=f"../msc/{code}/"))
            for e in es:
                slot[e["file"]] = slot[e["file"]][:3] + (len(sub_out) - 1,)
        dists = sorted(edist[e["file"]] for _, es in a["subs"] for e in es)
        area_out.append(dict(slug=layout.unnumbered(a["part"]), title=a["title"],
                             code=a["part"][:2] + "-XX", a0=round(a0, 3), a1=round(angle, 3),
                             d=round(dists[len(dists) // 2], 2),
                             href="../" + layout.myst_slug(f"{a['part']}/00-about"),
                             graph=f"../depgraph/{layout.unnumbered(a['part'])}/"))
        angle += AREA_GAP

    # Positions before the overlaps are removed: each entry at the tip of its ray, each
    # statement on its entry's ray at its own distance, a little to one side or the other.
    nodes = []
    for e in entries:
        f = e["file"]
        lo, hi, ai, si = slot[f]
        mid, width = (lo + hi) / 2, hi - lo
        sub = sub_out[si]
        bounds = (sub["a0"] + 0.15, sub["a1"] - 0.15)
        near = (max(bounds[0], lo - WIDEN - width), min(bounds[1], hi + WIDEN + width))
        n_st = len(members[f])
        nodes.append(dict(kind="entry", key=f, a=mid, r=radius(edist[f]), size=4 + 1.1 * math.sqrt(n_st),
                          bounds=bounds))
        for label in members[f]:
            if count[label][1]:
                # Formalised: in the sun, in the direction of its area.
                a_ = area_out[ai]
                nodes.append(dict(kind="st", key=label, a=(a_["a0"] + a_["a1"]) / 2
                                  + jitter(label, "a") * (a_["a1"] - a_["a0"]) * 0.8,
                                  r=SUN * (0.45 + 0.35 * (jitter(label, "r") + 0.5)),
                                  size=SIZE.get(st[label]["kind"], 2.4), bounds=(a_["a0"], a_["a1"]),
                                  sun=True))
                continue
            nodes.append(dict(kind="st", key=label, a=mid + jitter(label, "a") * width * 0.8,
                              r=radius(sdist[label]) + jitter(label, "r") * 8,
                              size=SIZE.get(st[label]["kind"], 2.4), bounds=near))
    relax(nodes)
    where = {(n["kind"], n["key"]): n for n in nodes}

    for i, e in enumerate(entries):
        f = e["file"]
        n = where[("entry", f)]
        lo, hi, ai, si = slot[f]
        primary, secondary = codes.get(f, ("", []))
        sub_out[si]["r"] = max(sub_out[si]["r"], round(n["rr"] + 40, 1))
        flagged = [flags.get(l) for l in members[f]]
        entry_index[f] = i
        entry_out.append(dict(
            stem=f, n=e["page"], t=site_map.untex(e["title"]), a=ai, s=si, x=n["x"], y=n["y"],
            d=round(edist[f], 2), w=ework[f], z=round(n["size"], 1),
            m=[primary] + list(secondary),
            c=[flagged.count("certified"), flagged.count("published"), flagged.count("preprint"),
               len(members[f])],
            h="../" + layout.myst_slug(f),
            l=f"../latex/{e['label'].replace(':', '-')}.html" if e.get("label") else ""))

    index = {}
    st_out = []
    for e in entries:
        for label in members[e["file"]]:
            index[label] = len(st_out)
            st_out.append(label)
    data_st = []
    sources, lean_data = formal.sources(), formal.data()
    for label in st_out:
        s = st[label]
        n = where[("st", label)]
        lean = []
        for l in links.get(label, []):
            for d in l["decls"]:
                lean.append(lean_item(l, d, ledger, sources, lean_data))
        item = dict(id=label, k=KABBR.get(s["kind"], "R"), n=s["num"], t=site_map.untex(s["title"]),
                    e=entry_index[s["file"]], x=n["x"], y=n["y"], d=round(sdist[label], 2),
                    w=swork[label], u=[index[u] for u in deps[label] if u in index])
        item["roles"] = "".join(roles[label][u] for u in deps[label] if u in index)
        if label in tags:
            item["g"] = tags[label]
        if flags.get(label):
            item["f"] = FLAGS[flags[label]]
        if count[label][1]:
            item["z"] = 1
        elif count[label][0] == 0.5:
            item["z"] = 0.5
        if lean:
            item["lean"] = lean
            # Keep the existing declaration tuples. A correspondence can cover
            # the result only through the declarations taken together.
            sizes = [len(link["decls"]) for link in links[label]]
            if any(n > 1 for n in sizes):
                item["leanGroups"] = sizes
        if label in certs:
            item["cert"] = list(certs[label])
        data_st.append(item)

    # The titles of the classes of MSC2020 that the entries name, and of the classes above them.
    named = {}
    for primary, secondary in codes.values():
        for c in [primary] + list(secondary):
            for k in (c, c[:3] + "xx", c[:2] + "-XX"):
                if k in titles:
                    named[k] = titles[k]
    return dict(
        commit=commit[:7], built=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        sun=SUN, largest=largest, rings=[round(radius(d), 1) for d in range(11)],
        sources={k: dict(name=v.get("name", k), docs=v.get("docs", "")) for k, v in sources.items()
                 if isinstance(v, dict)},
        msc=dict(sorted(named.items())), areas=area_out, subs=sub_out, entries=entry_out,
        statements=data_st)


def relax(nodes, rounds=90):
    """Push overlapping dots apart. Each dot stays in its sector (bounds, in degrees) and
    within SPREAD of its distance from the centre; the dots in the sun stay in it."""
    rad = math.radians
    for n in nodes:
        n["r0"] = n["r"]
        n["x"], n["y"] = n["r"] * math.sin(rad(n["a"])), -n["r"] * math.cos(rad(n["a"]))
    cell = 2 * max(n["size"] for n in nodes) + 2
    for step in range(rounds):
        grid = defaultdict(list)
        for i, n in enumerate(nodes):
            grid[(int(n["x"] // cell), int(n["y"] // cell))].append(i)
        moved = 0
        for (gx, gy), here in grid.items():
            near = [j for dx in (-1, 0, 1) for dy in (-1, 0, 1) for j in grid.get((gx + dx, gy + dy), ())]
            for i in here:
                a = nodes[i]
                for j in near:
                    if j <= i:
                        continue
                    b = nodes[j]
                    dx, dy = b["x"] - a["x"], b["y"] - a["y"]
                    need = a["size"] + b["size"] + 0.8
                    d2 = dx * dx + dy * dy
                    if d2 >= need * need:
                        continue
                    d = math.sqrt(d2)
                    if d < 1e-6:
                        t = rad(360 * (jitter(a["key"] + b["key"]) + 0.5))
                        dx, dy, d = math.cos(t), math.sin(t), 1.0
                    push = (need - d) / 2 / d * 0.9
                    a["x"] -= dx * push
                    a["y"] -= dy * push
                    b["x"] += dx * push
                    b["y"] += dy * push
                    moved += 1
        for n in nodes:
            r = math.hypot(n["x"], n["y"])
            a = math.degrees(math.atan2(n["x"], -n["y"])) % 360
            lo, hi = n["bounds"]
            a = min(max(a, lo), hi)
            if n.get("sun"):
                r = min(max(r, 8 + n["size"]), SUN - 4 - n["size"])
            else:
                r += (n["r0"] - r) * 0.04
                r = min(max(r, n["r0"] - SPREAD), n["r0"] + SPREAD)
            n["x"], n["y"] = r * math.sin(rad(a)), -r * math.cos(rad(a))
        if not moved:
            break
    for n in nodes:
        n["rr"] = math.hypot(n["x"], n["y"])
        n["x"], n["y"] = round(n["x"], 1), round(n["y"], 1)


# ------------------------------------------------------------------------ writing


README = """# The data of the atlas of ModernMath

atlas.json is the data that /atlas/ draws, rebuilt with the sites on every change by
latex/tools/atlas.py (its docstring says how every number is computed). Commit {commit}.

  areas      the areas of ModernMath: slug, title, code, the angles of their sector
             (a0, a1, degrees clockwise from the top) and the median distance d of their pages
  msc        the titles of the classes of MSC2020 that the pages name, and of those above them
  subs       the sub-areas of MSC2020 that hold pages, with their sectors
  entries    the pages: stem (source file), n (label, as 18A05.1), t (title), a and s (area and
             sub-area, as indices), x, y (place on the map), d (distance, 0 to 10), w (remaining work),
             m (MSC2020 codes, primary first), c (certified, published and preprint results,
             statements), h and l (pages of the MyST and LaTeX sites)
  statements id (label), k (kind: T theorem, P proposition, C corollary, L lemma,
             D definition, R remark, E example, J conjecture), n (number), t (title),
             e (page, as an index in entries), g (permanent tag), x, y, d, w, u (the statements it
             uses, as indices), roles (one letter per index in u, S for statement,
             P for proof, B for both, combining the declared uses of all proofs),
             f (flag: p published, q preprint, c certified), z (1 formalised, 0.5 in part),
             lean ([declaration, source, match, group of the ledger, and the
             address of the code if the library has no documentation]),
             leanGroups (successive group sizes in lean, absent for singletons),
             cert (work-count category, reviewed)

Distances: 10 log(1 + work) / log(1 + {largest}), {largest} being the largest work of a page.
The work count stops at z = 1. Only a current, fully reviewed ModernMath certificate
with complete mathematical coverage can do this on its own. The category part
also includes a certificate whose review is pending. See the tag for details.

Link to a statement with #tag=XXXX or #s=LABEL. Other views accept #entry=STEM,
#area=SLUG, #msc=CODE or #sun. Append &scope=all for all declared prerequisites,
including those beyond z = 1, or &scope=work for the selection and the prerequisites
that contribute to remaining work. The default shows direct neighbours for a statement.
Append &remarks=0 to hide remarks and examples without breaking traversal.
"""


def git_commit():
    return depgraph.git_commit()


def summary(data):
    st = data["statements"]
    lines = [f"{len(data['areas'])} areas, {len(data['subs'])} sub-areas, {len(data['entries'])} pages, "
             f"{len(st)} statements; largest work of a page {data['largest']}"]
    lines.append(f"in the sun (formalised): {sum(1 for s in st if s.get('z') == 1)}; "
                 f"formalised in part: {sum(1 for s in st if s.get('z') == 0.5)}")
    far = sorted(data["entries"], key=lambda e: -e["d"])[:3]
    lines.append("farthest pages: " + "; ".join(f"{e['t']} ({e['d']})" for e in far))
    return "\n".join(lines)


def main(argv):
    if not argv or (argv[0].startswith("-") and argv[0] != "--check"):
        sys.exit(__doc__)
    import status
    certs = read_certificates(argv[argv.index("--certificates") + 1] if "--certificates" in argv else None)
    src = site_map.read(ROOT / "latex")
    links = formal.links()
    flags = status.classify(src)
    data = build(src, flags, links, certs, read_ledger(), commit=git_commit())
    print(summary(data))
    if argv[0] == "--check":
        return
    out = Path(argv[0]).resolve() / "atlas"
    out.mkdir(parents=True, exist_ok=True)
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    (out / "atlas.json").write_text(blob, encoding="utf-8", newline="\n")
    (out / "README.md").write_text(README.format(commit=data["commit"], largest=data["largest"]),
                                   encoding="utf-8", newline="\n")
    page = (HERE / "atlas.html").read_text(encoding="utf-8")
    page = page.replace("%%DATA%%", blob.replace("</", "<\\/"))
    (out / "index.html").write_text(page, encoding="utf-8", newline="\n")
    print(f"Wrote {out / 'index.html'} ({len(page) // 1024} KB)")


if __name__ == "__main__":
    main(sys.argv[1:])
