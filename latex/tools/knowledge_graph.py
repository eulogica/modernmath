#!/usr/bin/env python3
"""Export the dependency graph at /explore/. Use --check-copies for a release."""
import argparse
import csv
import graphlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import layout
import page_tags
import proof_groups
from result_citations import result_cites as external_results
import search
import site_map

HERE = Path(__file__).resolve().parent
PILOT = {"03-mathematical-logic/" + name for name in (
    "52-ordinals", "53-cardinals", "54-cardinal-arithmetic", "56-normal-functions-ordinals",
    "57-zfc-sets-classes", "58-ordinal-notations")} | {"46-functional-analysis/02-baire-principles"}


def metadata():
    with (layout.ROOT / "msc/entries.tsv").open(encoding="utf-8") as f:
        rows = csv.DictReader((r for r in f if not r.startswith("#")), delimiter="\t",
                              quoting=csv.QUOTE_NONE)
        return {r["stem"]: (r["primary"], r["secondary"].split()) for r in rows}


def sample(meta):
    count, selection = Counter(), {}
    for stem, (code, _) in meta.items():
        count[code] += 1
        if stem in PILOT:
            selection[stem] = f"{code}.{count[code]}"
    if selection.keys() != PILOT:
        raise ValueError(f"Missing pilot pages {PILOT - selection.keys()}")
    return selection


def build(src, tags, meta, keywords, commit, pilot=False, *, rules=None, links=None):
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("A graph needs an exact source revision")
    pages, indices = [], {}
    for e in src["entries"]:
        stem = e["file"]
        if stem == layout.FRONT:
            continue
        code, secondary = meta.get(stem, (e["page"], []))
        if stem in indices or (not layout.is_intro(stem) and stem not in meta):
            raise ValueError(f"Missing classification or duplicate page {stem}")
        indices[stem] = len(pages)
        pages.append(dict(stem=stem, tag=page_tags.tag_of(code, e["label"], keywords),
                          code=e["page"], title=e["title"], short=e["title"],
                          msc=code, secondary=secondary, url=layout.SITE + "/" + layout.myst_slug(stem),
                          source=f"https://github.com/eulogica/modernmath/blob/{commit}/latex/entries/{stem}.tex"))
    nodes, edges, proofs, records = {}, {}, [], {}

    def identifier(label):
        tag = tags.get(label, "")
        if not re.fullmatch("[A-Z0-9]{4}", tag):
            raise ValueError(f"Missing or invalid tag for {label!r}")
        if tag in nodes and nodes[tag]["label"] != label:
            raise ValueError(f"Duplicate tag {tag}")
        return tag

    def add(label, s=None):
        t = identifier(label)
        if t in nodes:
            raise ValueError(f"Repeated statement {label}")
        title = s["title"] if s else ""
        node = dict(tag=t, label=label, name=title or label.split(":")[-1].replace("-", " ").capitalize(),
                    titleGiven=bool(title), href=f"{layout.SITE}/latex/tag/{t}.html",
                    page=-1, proofCount=None, kind="reference", num="")
        if s:
            stem = s["file"]
            node.update(page=indices[stem], area=layout.unnumbered(layout.part_of(stem)),
                        kind=s["kind"], num=s["num"], proofCount=0, line=s["line"])
            records[label] = t
        nodes[t] = node

    external, formal_links = [], []
    links = links or {}

    def record_results(t, index, block):
        for key, loc in dict.fromkeys(external_results(block.get("text", ""))):
            external.append(dict(target=t, index=index, key=key, locator=loc))

    for s in src["statements"]:
        add(s["label"], s)
        t = records[s["label"]]
        record_results(t, 0, s)
        for index, link in enumerate(links.get(s["label"], []), 1):
            formal_links.append(dict(target=t, index=index, source=link["source"],
                                     decls=list(link["decls"]), match=link["match"],
                                     note=link.get("note", ""), checked=link.get("checked", "")))

    def uses(label, inputs, role):
        if label not in records:
            raise ValueError(f"Unresolved target {label!r}")
        for dep in dict.fromkeys(inputs):
            a = identifier(dep)
            if a not in nodes:
                if not pilot:
                    raise ValueError(f"Missing prerequisite {dep!r} of {label!r}")
                add(dep)
            edges.setdefault((a, records[label]), []).append(role)

    for label, d in src["deps"].items():
        uses(label, d["statement"], "S")
    # The old union removes proof inputs occurring in the statement. Read the
    # original records, including relocated proofs and proofs with no uses.
    groups = proof_groups.classify(src, rules, complete=not pilot)
    for p in src["proofs"]:
        label = p["target"]
        if label not in records:
            if pilot and label and identifier(label):
                continue  # proof for a target outside this bounded projection
            raise ValueError(f"Unresolved proof target {label!r} at {p['file']}:{p['line']}")
        t = records[label]
        nodes[t]["proofCount"] += 1
        index = nodes[t]["proofCount"]
        block = groups[label][index-1]
        proofs.append(dict(target=t, index=index, page=indices[p["file"]], line=p["line"],
                           route=block["route"], title=block["title"]))
        record_results(t, index, p)
        uses(label, p["uses"], f"P{index}")
    pred = {tag: [] for tag in nodes}
    for a, b in edges:
        pred[b].append(a)
    order = list(graphlib.TopologicalSorter(pred).static_order())
    return dict(format=2, externalResults=external, formalLinks=formal_links, commit=commit, scope="pilot" if pilot else "complete",
                licence=layout.LICENCE_URL,
                credit="Adapted from ModernMath, edited by LogicArtificialis. Titles and links reorganised. CC BY 4.0.",
                pages=pages, nodes=nodes, edges=[[a, b, roles] for (a, b), roles in edges.items()],
                order=order, proofs=proofs)


def generate(pilot=False, commit=None):
    import sys
    sys.path.insert(0, str(layout.ROOT / "formal/tools"))
    import formal
    meta = metadata()
    src = site_map.read(layout.LATEX, selection=sample(meta) if pilot else None)
    return build(src, search.read_tags(), meta, page_tags.read_keywords(), commit or search.git_commit(), pilot,
                 links=formal.links())


def myst_anchors(text):
    """Source labels can have capitals. The site normalises them in HTML ids."""
    return Counter(layout.myst_id(label) for label in
                   re.findall(r"^[ \t]*:label:[ \t]*(\S+)", text, re.M))


def check_sources(g):
    """Require one corresponding MyST anchor and an exact TeX opening line."""
    items, proofs = defaultdict(list), defaultdict(list)
    for n in g["nodes"].values():
        items[n["page"]].append(n)
    for p in g["proofs"]:
        proofs[p["page"]].append(p)
    for i, p in enumerate(g["pages"]):
        stem = p["stem"]
        tex = (layout.LATEX / "entries" / (stem + ".tex")).read_text(encoding="utf-8").splitlines()
        anchors = myst_anchors((layout.ROOT / layout.myst_rel(stem)).read_text(encoding="utf-8"))
        for n in items[i]:
            if anchors[layout.myst_id(n["label"])] != 1:
                raise ValueError(f"{stem} needs a unique MyST anchor for {n['label']}")
        for record in items[i] + proofs[i]:
            line = record["line"]
            kind = record.get("kind", "proof")
            if not 1 <= line <= len(tex) or "\\begin{" + kind + "}" not in tex[line-1]:
                raise ValueError(f"{stem}:{line} has no opening {kind}")


def check_copies(graph, copies):
    """Require equality after projecting onto the older, disjoint role lists."""
    if copies["format"] != 2 or copies["commit"] != graph["commit"] or graph["scope"] != "complete":
        raise ValueError("Incompatible statement export or revision")
    pages, nodes = graph["pages"], graph["nodes"]
    if ([(e["id"], e["number"], e["tag"]) for e in copies["entries"]] !=
            [(p["stem"], p["code"], p["tag"]) for p in pages]):
        raise ValueError("Mismatched page identities")
    incoming = defaultdict(lambda: ([], []))
    for a, b, roles in graph["edges"]:
        incoming[b][0 if "S" in roles else 1].append(nodes[a]["label"])
    if list(nodes) != [s["tag"] for s in copies["statements"]]:
        raise ValueError("Mismatched statement identities")
    for s in copies["statements"]:
        t = s["tag"]
        n = nodes[t]
        if (n["label"] != s["label"] or n["num"] != s["number"] or
                pages[n["page"]]["stem"] != s["entry"] or
                incoming[t] != (s["uses"], s["proof_uses"])):
            raise ValueError(f"Statement export differs at {t}")


def write(g, site, portable=False):
    import graph_sqlite
    data = site / "data"
    data.mkdir(parents=True, exist_ok=True)
    text = json.dumps(g, separators=(",", ":"), ensure_ascii=False)
    graph_sqlite.write_db(g, data / "graph-v2.sqlite")
    (data / "graph-v2.json").write_text(text + "\n", encoding="utf-8")
    folder = site / "explore"
    folder.mkdir(exist_ok=True)
    html = (HERE / "explore.html").read_text(encoding="utf-8")
    html = html.replace("/*GRAPH_JS*/", (HERE / "explore.js").read_text(encoding="utf-8"))
    html = html.replace("<!--SEARCH-->", "" if portable else '<script src="../search/search.js"></script>')
    html = html.replace("/*GRAPH_DATA*/ null", text.replace("<", "\\u003c") if portable else "null")
    (folder / "index.html").write_text(html, encoding="utf-8")
    print(f"{len(g['pages'])} pages, {len(g['nodes'])} tags, {len(g['proofs'])} proofs, "
          f"{len(g['edges'])} pairs, {sum(len(r) for _, _, r in g['edges'])} roles")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pilot", action="store_true")
    mode.add_argument("--check-copies", action="store_true")
    parser.add_argument("--portable", action="store_true", help="Embed the data for offline reading")
    args = parser.parse_args()
    graph = generate(args.pilot)
    check_sources(graph)
    if args.check_copies:
        check_copies(graph, json.loads((args.site / "data/statements.json").read_text(encoding="utf-8")))
    write(graph, args.site, args.portable)
