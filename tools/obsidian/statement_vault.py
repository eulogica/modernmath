#!/usr/bin/env python3
"""Build or safely refresh an Obsidian vault of ModernMath statement cards."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
from urllib.parse import quote

if __package__:
    from .vault_sync import refresh, unique
else:
    from vault_sync import refresh, unique


SITE = "https://modernmath.com"
CREDIT = ("Adapted from [ModernMath](https://modernmath.com/), edited by LogicArtificialis. "
          "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).")
BASE = """filters:
  and:
    - file.inFolder("Generated")
    - file.ext == "md"
views:
  - type: table
    name: Subjects
    groupBy:
      property: note.msc_primary
      direction: ASC
    order: [file.name, note.mm_title, note.kind, note.page, note.inputs, note.users, note.scope]
  - type: table
    name: In statement and proof
    filters:
      and:
        - both_roles > 0
    order: [file.name, note.mm_title, note.both_roles, note.msc_primary]
  - type: table
    name: Boundary
    filters:
      and:
        - scope == "boundary"
    order: [file.name, note.mm_title, note.users]
"""
ROUTES = """  - type: table
    name: Multiple proof components
    filters:
      and:
        - proof_components > 1
    order: [file.name, note.mm_title, note.proof_components, note.proof_routes, note.msc_primary]
"""


def plain(value):
    """A title cannot add a link, embed, HTML tag or line to the generated note."""
    return " ".join(str(value).split()).translate(str.maketrans("[]|<>", "［］∣‹›"))


def role(roles, blocks=None):
    """Group all roles on a single edge. P numbers follow source order."""
    labels = ["Statement"] if "S" in roles else []
    for i in sorted(int(r[1:]) for r in roles if r != "S"):
        if blocks is None:  # Format 1 has no grouping information.
            labels.append(f"Proof {i}")
        elif len(blocks) == 1:
            labels.append("Proof")
        else:
            labels.append(f"R{blocks[i]['route']} P{i}")
    return " + ".join(labels)


def source_url(graph, entry):
    """Use the actual source of a statement or a relocated proof component."""
    stem = graph["pages"][entry["page"]]["stem"]
    if (not isinstance(stem, str) or not all(re.fullmatch(r"[\w-]+", x) for x in stem.split("/"))
            or type(entry["line"]) is not int or entry["line"] < 1):
        raise ValueError("Invalid source location")
    return (f'https://github.com/eulogica/modernmath/blob/{graph["commit"]}/'
            f'latex/entries/{quote(stem, safe="/-")}.tex#L{entry["line"]}')


def proof_index(graph):
    """A route is complete only with all its components. Never infer grouping."""
    if graph["format"] == 1:
        return {}
    records = graph.get("proofs")
    if not isinstance(records, list):
        raise ValueError("Expected individual proof components")
    by_tag = defaultdict(dict)
    for p in records:
        t, i = p["target"], p["index"]
        if (t not in graph["nodes"] or graph["nodes"][t]["page"] < 0
                or type(i) is not int or i < 1 or i in by_tag[t]
                or type(p["route"]) is not int or p["route"] < 1
                or type(p["page"]) is not int or not 0 <= p["page"] < len(graph["pages"])
                or not isinstance(p["title"], str) or not p["title"].strip()):
            raise ValueError(f"Invalid proof component {i} for {t}")
        source_url(graph, p)
        by_tag[t][i] = p
    for t, n in graph["nodes"].items():
        if n["page"] < 0:
            continue
        parts = by_tag.get(t, {})
        if len(parts) != n["proofCount"] or set(parts) != set(range(1, len(parts) + 1)):
            raise ValueError(f"Inconsistent proof component numbering at {t}")
        maximum = 0
        for i in sorted(parts):
            route = parts[i]["route"]
            if route > maximum + 1:
                raise ValueError(f"Inconsistent proof route numbering at {t}")
            maximum = max(route, maximum)
    return by_tag


def proof_lines(graph, parts):
    """Describe proof structure in the note and in the Canvas key."""
    if not parts:
        return []
    if len(parts) == 1:
        return [f'[Proof source]({source_url(graph, parts[1])})', ""]
    groups = defaultdict(list)
    for i in sorted(parts):
        groups[parts[i]["route"]].append(i)
    lines = ["## Proof components", ""]
    if len(groups) > 1:
        lines += ["Choose one complete route. All parts within that route are required.", ""]
    else:
        lines += ["All parts of this route are required together.", ""]
    for route in sorted(groups):
        lines += [f"**Route {route} (R{route})**", ""]
        for i in groups[route]:
            p = parts[i]
            name = plain(p["title"])
            lines.append(f'- **P{i}** · {name} · [Source, line {p["line"]}]({source_url(graph, p)})')
        lines.append("")
    return lines


def evidence(graph, components):
    """Annotations on each target. Neither type contributes a dependency edge."""
    cited, formal = defaultdict(list), defaultdict(list)
    for row in graph.get("externalResults", []):
        t, i = row["target"], row["index"]
        if (t not in graph["nodes"] or graph["nodes"][t]["page"] < 0
                or type(i) is not int or i < 0 or (i and i not in components.get(t, {}))):
            raise ValueError(f"Unknown citation target {t} component {i}")
        where = role(["P" + str(i)] if i else ["S"], components.get(t))
        cited[t].append(f'- **{where}** · {plain(row["key"])} · {plain(row["locator"])}')
    for row in graph.get("formalLinks", []):
        t = row["target"]
        if t not in graph["nodes"] or graph["nodes"][t]["page"] < 0:
            raise ValueError(f"Unknown formal correspondence target {t}")
        names = ", ".join(map(plain, row["decls"]))
        scope = " (jointly)" if len(row["decls"]) > 1 else ""
        formal[t].append(f'- {plain(row["source"])} · {names} · {plain(row["match"])}{scope}')
    return cited, formal


def frontmatter(metadata):
    # JSON scalars are valid in YAML and keep all-numeric tags as strings.
    return ["---", *(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in metadata.items()), "---", ""]


def validate(graph):
    if (type(graph["format"]) is not int or graph["format"] not in (1, 2)
            or not re.fullmatch(r"[a-f0-9]{40}", graph["commit"])):
        raise ValueError("Expected a format-1 or format-2 graph with an exact revision")
    pages, nodes = graph["pages"], graph["nodes"]
    for p in pages:
        if not isinstance(p["secondary"], list) or not all(
                re.fullmatch(r"[0-9A-Za-z-]+", c) for c in [p["msc"], *p["secondary"]]):
            raise ValueError(f"Invalid subject list on page {p['code']}")
    rank = {t: i for i, t in enumerate(graph["order"])}
    if len(rank) != len(graph["order"]) or rank.keys() != nodes.keys():
        raise ValueError("Ordering must include each tag exactly once")
    for t, n in nodes.items():
        if not re.fullmatch(r"[A-Z0-9]{4}", t) or n["tag"] != t:
            raise ValueError(f"Bad permanent tag {t}")
        if type(n["page"]) is not int or not -1 <= n["page"] < len(pages):
            raise ValueError(f"Missing page for {t}")
        if n["page"] >= 0 and (type(n["proofCount"]) is not int or n["proofCount"] < 0):
            raise ValueError(f"Missing proof count for {t}")
    seen = set()
    for a, b, roles in graph["edges"]:
        if ((a, b) in seen or a not in rank or b not in rank or rank[a] >= rank[b]
                or nodes[b]["page"] < 0):
            raise ValueError(f"Repeated, unknown or out-of-order pair {a} → {b}")
        seen.add((a, b))
        if not isinstance(roles, list) or not roles or len(roles) != len(set(roles)):
            raise ValueError(f"Bad roles on {a} → {b}")
        for r in roles:
            if r != "S" and (not re.fullmatch(r"P[1-9][0-9]*", r)
                             or int(r[1:]) > (nodes[b]["proofCount"] or 0)):
                raise ValueError(f"Invalid proof role {r} at {b}")
    return proof_index(graph)


def make_canvas(focus, pre, post, link, components, graph):
    """One-hop neighbourhood. Also show explicit links among a few neighbours."""
    inputs = list(pre[focus])
    users = post[focus]
    positions = {focus: (600, 0)}
    for column, x in [(inputs, 0), (users, 1200)]:
        for i, tag in enumerate(column):
            positions[tag] = (x, (2 * i - len(column) + 1) * 125)
    nodes = [dict(id=t, type="text", x=x, y=y, width=365, height=155,
                  text="## " + link(t) if t == focus else link(t))
             for t, (x, y) in positions.items()]
    edges = []
    for b, (bx, by) in positions.items():
        for a, roles in pre[b].items():
            if a not in positions or (len(positions) > 6 and focus not in (a, b)):
                continue
            ax, ay = positions[a]
            sides = ("right", "left") if ax != bx else (("bottom", "top") if ay < by else ("top", "bottom"))
            colour = ("#99570f" if len(roles) > 1 else "#086e64") if "S" in roles else "#785196"
            edges.append(dict(id=a + "-" + b, fromNode=a, toNode=b, label=role(roles, components.get(b)),
                              fromSide=sides[0], toSide=sides[1], fromEnd="none",
                              toEnd="arrow", color=colour))
    key = [f"**{focus} · direct links in this collection**", "",
           "Arrows point from a prerequisite to its user. Open a tag for the full list of inputs."]
    parts = components.get(focus)
    if parts and len(parts) > 1:
        key.extend(["", *proof_lines(graph, parts)])
    elif graph["format"] == 1:
        key.extend(["", "Proof numbers identify source blocks. Their grouping is unknown."])
    height = 160 + sum(29 * (1 + len(line) // 70) for line in key[3:])
    nodes.append(dict(id="legend", type="text", x=410,
                      y=min(y for x, y in positions.values()) - height - 45,
                      width=745, height=height, text="\n".join(key)))
    return json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, indent=2) + "\n"


def render(graph, codes=(), secondary=False, canvases=(), *, offline=False):
    components = validate(graph)
    cited, formal = evidence(graph, components)
    pages, nodes = graph["pages"], graph["nodes"]
    codes = set(codes)
    available = {p["msc"] for p in pages}
    if secondary:
        available.update(code for p in pages for code in p["secondary"])
    if codes - available:
        raise ValueError("Unknown or absent MSC codes " + ", ".join(sorted(codes - available)))
    selected = {i for i, p in enumerate(pages)
                if not codes or p["msc"] in codes or secondary and codes.intersection(p["secondary"])}
    inside = {t for t, n in nodes.items() if n["page"] in selected}
    if not inside:
        raise ValueError("The selection contains no statements")
    maps = sorted(set(canvases))
    if not inside.issuperset(maps):
        raise ValueError("A Canvas target must be in the selection")
    included = set(inside)
    pre, post = defaultdict(dict), defaultdict(list)
    for a, b, roles in graph["edges"]:
        if b in inside:
            pre[b][a] = roles
            post[a].append(b)
            included.add(a)
    names = {t: plain(nodes[t]["name"] or nodes[t]["label"]) for t in included}

    def link(t):
        return f"[[Generated/MM-{t}|{t} · {names[t]}]]"

    out = {"Statements.base": BASE + (ROUTES if graph["format"] == 2 else "")}
    for t in sorted(included):
        n = nodes[t]
        name, kind = names[t], plain(n["kind"])
        url = f"{SITE}/latex/tag/{t}.html"
        meta = dict(mm_tag=t, mm_title=name, kind=kind, aliases=[f"{t} · {name}"],
                    scope="included" if t in inside else "boundary", users=len(post[t]), canonical=url)
        body = [f"# {t} · {name}", "", f"[{kind.capitalize()} and evidence]({url})", ""]
        if t in inside:
            p = pages[n["page"]]
            parts = components.get(t)
            meta.update(page=p["code"], msc_primary=p["msc"], msc_secondary=p["secondary"],
                        proof_components=n["proofCount"], inputs=len(pre[t]),
                        both_roles=sum("S" in r and len(r) > 1 for r in pre[t].values()))
            if graph["format"] == 2:
                meta["proof_routes"] = len({q["route"] for q in (parts or {}).values()})
            area = quote(n["area"], safe="-")
            label = quote(n["label"], safe=":-")
            page = f'Page {plain(p["code"])} · {plain(p["title"])}'
            path = p["url"].removeprefix(SITE)
            if path.startswith("/"):
                page = f'[{page}]({SITE}{quote(path, safe="/%-")})'
            body += [page, ""]
            if n.get("line") and p.get("stem"):
                source = source_url(graph, n)
                body += [f'{plain(n["num"])} · [Source at {graph["commit"][:8]}]({source})', ""]
            if not n["titleGiven"]:
                body += ["The heading is a navigation aid.", ""]
            reader = "" if offline else f"[Explore]({SITE}/explore/#tag={t}) · "
            body += [reader + f'[Atlas]({SITE}/atlas/#s={label}) · [Dependencies]({SITE}/depgraph/{area}/#s={label})'
                     f' · [Proof tree]({SITE}/proof-tree/#tree={label})', ""]
            if graph["format"] == 1 and n["proofCount"] > 1:
                body += ["Proof numbers identify source blocks. Their grouping is unknown in this export.", ""]
            body += proof_lines(graph, parts)
            body += ["## Declared prerequisites", ""]
            for a, roles in pre[t].items():
                body.append(f"- **{role(roles, parts)}** · {link(a)}")
            if not pre[t]:
                body.append("No direct input declared.")
            if cited[t]:
                body += ["", "## Cited results", "", *cited[t]]
            if formal[t]:
                body += ["", "## Formal correspondences", "",
                         "Check the tag page for the extent of coverage and review status.", "", *formal[t]]
        else:
            body.append("This is a boundary reference. Its own inputs are outside the selection.")
        body += ["", f"Used by {len(post[t])} items in this collection. See Backlinks for the list.", "", CREDIT]
        out[f"Generated/MM-{t}.md"] = "\n".join(frontmatter(meta) + body) + "\n"
    for t in maps:
        out[f"Maps/MM-{t}.canvas"] = make_canvas(t, pre, post, link, components, graph)
    scope = ", ".join(sorted(codes)) if codes else "All pages in the source graph"
    if secondary and codes:
        scope += " (primary and secondary)"
    revision = graph["commit"]
    start = ["# ModernMath · Statement cards", "", f"{scope} · {len(inside)} items · "
             f"{len(included - inside)} boundary references.", "",
             f"[Source revision {revision[:8]}](https://github.com/eulogica/modernmath/tree/{revision})"
             " · [[Statements.base|Browse the table]]", ""]
    if maps:
        start += ["## Open a diagram", ""] + [f"- [[Maps/MM-{t}.canvas|{t} · {names[t]}]]" for t in maps] + [""]
    if offline:
        start += ["To explore a tag, enter its four characters in the standalone reader. "
                  "Source, article and evidence links open web pages.", ""]
    start += ["## How to read this collection", "",
              "Each card links to the full statement and its evidence. Some titles are shortened. "
              "In Graph view try the filter `path:Generated`. A card links to its inputs. "
              "Canvas arrows run the other way, from each input to its user. "
              "Repeated roles refer to a single pair. Proof numbers follow source order.", "",
              ("R marks a route and P a proof component. Every component of a route is required. "
               "Different routes offer alternative proofs. Statement inputs apply to every route."
               if graph["format"] == 2 else
               "This older export gives proof blocks without identifying routes. Their grouping is unknown."), "",
              "Citations and formalisation evidence are separate from the declared input links. "
              "Open the tag page to inspect that evidence.", "",
              "Keep your annotations, copied diagrams and custom views in a personal folder. "
              "Link to a card by its path in Generated. To refresh a vault, close Obsidian, "
              "pause sync and preview the update with `--dry-run`. "
              "Do not distribute an annotated vault. Build a fresh copy for sharing.", "", CREDIT, ""]
    out["Start here.md"] = "\n".join(start)
    # Validate the real links in the rendered Markdown and Canvas text.
    for filename, text in out.items():
        if filename.endswith(".canvas"):
            text = "\n".join(n["text"] for n in json.loads(text)["nodes"])
        for target in re.findall(r"\[\[([^|\]\n]+)", text):
            if target not in out and target + ".md" not in out:
                raise ValueError(f"Broken link {target} in {filename}")
    return {name: text.encode("utf-8") for name, text in out.items()}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("--msc", action="append", default=[], help="Exact primary subject code, repeatable")
    parser.add_argument("--secondary", action="store_true", help="Also match secondary subjects")
    parser.add_argument("--canvas", action="append", default=[], help="Statement tag for a Canvas, repeatable")
    parser.add_argument("--offline", action="store_true", help="Omit links to the hosted Explorer during staging")
    parser.add_argument("--dry-run", action="store_true", help="Check and report changes without writing")
    args = parser.parse_args(argv)
    try:
        graph = json.loads(args.graph.read_bytes(), object_pairs_hook=unique)
        files = render(graph, args.msc, args.secondary, args.canvas, offline=args.offline)
        refresh(args.vault, files, graph["commit"], args.dry_run)
        print(sum(name.startswith("Generated/") for name in files), "cards including boundary references")
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
