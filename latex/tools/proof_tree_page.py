#!/usr/bin/env python3
"""Write the interactive proof tree of the whole encyclopaedia, served at /proof-tree/.

postprocess.py calls write() once it has read the LaTeX site. The page draws every
statement and what it rests on, as declared with \\uses in the statements and their
proofs, together with the results of other works that they cite with a precise
locator. Main results sit at the top. Selecting a statement shows it, with its proof,
and links to it in both versions and to its tag page; "Show what it rests on" keeps
only its proof tree. Links of the form /proof-tree/#tree=thm:ellis open a proof tree,
and /proof-tree/#thm:ellis selects a statement.

With trees= (a function from a label to the SVG of its proof tree, as on the tag
pages), write() also writes /proof-tree/main/: every main result, in order, with its
statement and its proof tree.

The viewer is adapted from the proof-tree skill's interactive page.
"""

import hashlib
import html
import json
import re
from pathlib import Path

from bs4 import BeautifulSoup

import layout

FAMILY = {"Definition": "definition", "Notation": "definition", "Theorem": "result",
          "Proposition": "result", "Corollary": "result", "Lemma": "result", "Claim": "result",
          "Conjecture": "open", "Question": "open", "Remark": "aside", "Example": "aside"}
LOCATOR_ABBR = [("Theorems", "Thms"), ("Theorem", "Thm"), ("Propositions", "Props"),
                ("Proposition", "Prop"), ("Corollary", "Cor"), ("Corollaries", "Cors"),
                ("Lemma", "Lem"), ("Lemmas", "Lems"), ("Section", "§"), ("Remark", "Rem")]


def myst_slugs(myst_dir):
    """MyST label -> URL path of its page on the site."""
    out = {}
    for path in layout.myst_pages():
        if not path.exists():
            continue
        slug = layout.myst_slug(layout.stem_of_myst(path))
        for m in re.finditer(r"^:label:\s*(\S+)", path.read_text(encoding="utf-8"), re.M):
            out[m.group(1)] = slug
    return out


def clean(el, ids):
    """Inner HTML of a plasTeX block for the panel: in-graph links, site-relative others."""
    el = BeautifulSoup(str(el), "html.parser")
    for x in el.select(".tag-badge, .thm_header_hidden_extras, .expand-proof, .source-links, svg"):
        x.decompose()
    for a in el.find_all("a"):
        href = a.get("href", "")
        frag = href.split("#", 1)[1] if "#" in href else ""
        if frag in ids:
            a.attrs = {"class": ["ref"], "data-id": frag}
        elif href and not re.match(r"[a-z]+:|/|#", href):
            a["href"] = "../latex/" + href
    root = el.find(True)
    return root.decode_contents().strip() if root else ""


def plain(s):
    """A statement title as plain text: TeX in it reduced to its letters."""
    s = re.sub(r"\\[()\[\]]", "", s or "")
    s = re.sub(r"\\(?:mathcal|mathrm|mathbb|operatorname|mathfrak|textup|emph)\s*\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\([A-Za-z]+)\s*", r"\1", s).replace("{", "").replace("}", "")
    return " ".join(s.split())


def bibliography(pages):
    """Citation key -> plain text of its entry."""
    out = {}
    for soup in pages.values():
        for a in soup.select("dt a[name]"):
            dd = a.find_parent("dt").find_next_sibling("dd")
            if dd:
                out[a["name"]] = " ".join(dd.get_text(" ").split())
    return out


def by_id(soup):
    """id -> the first element of a page that has it. (soup.find(id=...) reads the page from its
    beginning, and the pages have thousands of labels.)"""
    found = {}
    for el in soup.find_all(id=True):
        found.setdefault(el["id"], el)
    return found


def main_results(items, uses_stmt, uses_proof):
    """The labels of the main results: the theorems that no result and no definition uses."""
    used = {u for v, it in items.items()
            if it["kind"] in ("Theorem", "Proposition", "Corollary", "Lemma", "Definition")
            for u in [*uses_stmt.get(v, ()), *uses_proof.get(v, ())] if u != v}
    return [label for label, it in items.items() if it["kind"] == "Theorem" and label not in used]


def rendered_proofs(src, groups, pages, page_of_file):
    """Match source proofs to their rendered wrappers before postprocess moves them.

    Use the same mapping for the proof tree and the article. Two parts can
    appear on different pages and only one may be linked from the theorem.
    Refuse to guess a multipart order if a page has a different wrapper count.
    """
    by_file, by_target = {}, {}
    for i, p in enumerate(src["proofs"]):
        by_file.setdefault(p["file"], []).append(i)
        by_target.setdefault(p["target"], []).append(i)
    wrappers, locations = {}, {}
    for stem, name in page_of_file.items():
        if name not in pages:
            continue
        rendered = pages[name].select("div.proof_wrapper")
        indices = by_file.get(stem, [])
        if len(rendered) != len(indices):
            print(f"{stem}: {len(rendered)} proofs on the page, {len(indices)} in the source; "
                  "its proofs are left as they are")
            continue
        for i, wrapper in zip(indices, rendered):
            wrappers[i], locations[i] = wrapper, name
    parts = {}
    for label, records in groups.items():
        indices = by_target[label]
        if len(indices) != len(records):
            raise ValueError(f"Different numbers of proof records and source proofs for {label}")
        for index, record in enumerate(records):
            i = indices[index]
            p = src["proofs"][i]
            if (record["index"], record["file"], record["line"]) != (index + 1, p["file"], p["line"]):
                raise ValueError(f"Proof order changed for {label}")
            body = wrappers[i].find("div", class_="proof_content") if i in wrappers else None
            if body is None:
                if len(records) > 1:
                    raise ValueError(f"Missing rendered proof part for {label} at {p['file']}:{p['line']}")
                continue  # old single-proof link fallback
            parts.setdefault(label, []).append((record, body))
    return wrappers, locations, parts


def proof_previews(label, el, on_page, elements, ids, parts):
    """The compatibility HTML and, for multipart proofs, individually addressable bodies."""
    records = parts.get(label, [])
    if not records:
        # Legacy fixtures and older pages with no source-order mapping. Keep
        # every distinct link, without inferring alternative proofs from it.
        seen = set()
        for a in (el.select(".thm_header_hidden_extras a[href]") if el else []):
            if "proof" not in a.get("class", []) and a.find("svg") is None and "icon-cogs" not in str(a):
                continue
            name, _, pid = a["href"].partition("#")
            wrapper = (elements.get(name, {}) if name else on_page).get(pid)
            if wrapper is None or id(wrapper) in seen:
                continue
            seen.add(id(wrapper))
            body = wrapper.find("div", class_="proof_content")
            if body:
                head = wrapper.find(class_="proof_heading")
                records.append((dict(index=len(records)+1, route=None, uses=[],
                                     title=head.get_text(" ", strip=True) if head else ""), body))
    if len(records) == 1:
        return clean(records[0][1], ids), []
    previews, sections = [], []
    for record, body in records:
        content = clean(body, ids)
        if not content:
            raise ValueError(f"Empty rendered proof part for {label}")
        wrapper = body.find_parent("div", class_="proof_wrapper")
        head = wrapper.find(class_="proof_heading") if wrapper else None
        heading = head.get_text(" ", strip=True) if head else ""
        previews.append(dict(record, heading=heading, html=content))
        title = html.escape(record["title"] or f"Proof block {record['index']}")
        sections.append(f"<section><h4>{title}</h4>{content}</section>")
    return "\n".join(sections), previews


def write_reader(out_file, data):
    """Keep graph.json for existing clients. Fetch previews on selection in large graphs."""
    def encode(obj):
        return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.with_name("graph.json").write_text(encode(data) + "\n", encoding="utf-8")
    viewer = VIEWER
    if len(data["nodes"]) > 500:
        # Immutable filenames prevent mixing a stale index with newer proof bodies.
        folder = out_file.parent / "previews"
        folder.mkdir(exist_ok=True)
        compact = []
        for start in range(0, len(data["nodes"]), 64):
            batch = data["nodes"][start:start+64]
            fields = ("html", "proof", "proofs")
            preview = {n["id"]: {k: n[k] for k in fields if k in n} for n in batch}
            raw = encode(preview).encode("utf-8")
            key = hashlib.sha256(raw).hexdigest()
            (folder / f"{key}.json").write_bytes(raw)
            for n in batch:
                compact.append({**{k: v for k, v in n.items() if k not in fields}, "preview": key})
        out_file.with_name("index.json").write_text(encode(dict(data, nodes=compact)) + "\n", encoding="utf-8")
        viewer = viewer.replace("fetch('./graph.json')", "fetch('./index.json')")
    out_file.write_text(viewer, encoding="utf-8", newline="\n")


def write(out_file, items, uses_stmt, uses_proof, cites, bib_links, pages, locs, myst_dir, kind_abbr,
          trees=None, legend="", labels=None, formal_of=None, status_of=None, too_large=None, quoted=(),
          proof_parts=None):
    """items: label -> dict(tag, page, kind, num, title); uses_*: label -> [labels];
    cites: label -> [(key, locator)]; bib_links: key -> (href, number). With trees, also
    write main/index.html beside out_file; legend is the key to the trees' colours and
    labels maps the file of a page to its label and title ("18A05.1", "Categories, ..."). formal_of(label) is None or
    (status, phrase, links): how the statement is formalised ("yes" or "partial"), in
    words, and links to the declarations. status_of(label) is the flag of a result
    (status.py): "certified", "published", "preprint" or None. too_large(label) says
    whether trees(label) leaves the tree undrawn because it rests on too many statements.
    quoted has the labels of the statements that say where they are from (\\origin)."""
    slugs = myst_slugs(myst_dir) if items else {}
    bib_text = bibliography(pages)
    keep = [l for l, it in items.items() if it["kind"] in FAMILY]
    order = sorted(keep, key=lambda l: (locs.get(l, ("~", 0)), l))
    ids = set(keep)
    edges = []
    for v in keep:
        statement, proof = uses_stmt.get(v, ()), uses_proof.get(v, ())
        for u in dict.fromkeys([*statement, *proof]):
            if u in ids and u != v:
                # Keep the existing via value for readers of graph.json. An
                # overlap is one declared link with two roles, never two arrows.
                via = "statement" if u in statement else "proof"
                edges.append(dict(s=u, t=v, via=via, basis="declared", ev="", decl=True,
                                  **({"both": True} if u in statement and u in proof else {})))
    ext = {}
    for v in keep:
        for key, loc in cites.get(v, []):
            if key not in bib_links:
                continue
            nid = f"cite:{key}:{loc}"
            href, num = bib_links[key]
            if nid not in ext:
                short = loc
                for a, b in LOCATOR_ABBR:
                    short = re.sub(rf"\b{a}\b", b, short)
                ext[nid] = dict(id=nid, kind="cited", fam="external", name=f"[{num}, {loc}]",
                                short=f"[{num}, {short}]", title="", main=False, origin="external",
                                order=10 ** 6 + len(ext), links=[[f"Bibliography entry [{num}]", f"../latex/{href}"]],
                                html=f"<p>{html.escape(loc)} of <a href=\"../latex/{html.escape(href)}\">[{html.escape(num)}]</a>: "
                                     f"{html.escape(bib_text.get(key, key))}</p>", proof="")
            edges.append(dict(s=nid, t=v, via="proof", basis="cite", ev="", decl=False))
    nodes = []
    elements = {name: by_id(soup) for name, soup in pages.items()}
    for i, label in enumerate(order):
        it = items[label]
        on_page = elements[it["page"]]
        el = on_page.get(label)
        content = el.find("div", class_=lambda c: c and c.endswith("_thmcontent")) if el else None
        proof_html, previews = proof_previews(label, el, on_page, elements, ids, proof_parts or {})
        fam = FAMILY[it["kind"]]
        cited = label in quoted
        mlabel = label.replace(":", "-", 1)
        links = []
        if mlabel in slugs:
            links.append(["In the encyclopaedia", f"../{slugs[mlabel]}#{mlabel.lower()}"])
        links.append(["LaTeX version", f"../latex/{it['page']}#{label}"])
        links.append([f"Tag {it['tag']}", f"../latex/tag/{it['tag']}.html"])
        links.append(["Explore", f"../explore/#tag={it['tag']}"])
        lean = formal_of(label) if formal_of else None
        if lean:
            links += [list(l) for l in lean[2]]
        nodes.append(dict(
            id=label, tag=it["tag"], kind=it["kind"].lower(), fam=fam,
            name=f"{it['kind']} {it['num']}".strip(), short=f"{kind_abbr.get(it['kind'], it['kind'])} {it['num']}".strip(),
            title=plain(it["title"]), main=False,
            origin="proved" if proof_html else ("cited" if cited else "stated"),
            order=i, links=links, html=clean(content, ids)[:12000] if content else "", proof=proof_html,
            **({"proofs": previews} if previews else {}),
            **({"lean": dict(s=lean[0], p=lean[1])} if lean else {}),
            **({"st": status_of(label)} if status_of and status_of(label) else {})))
    mains = set(main_results(items, uses_stmt, uses_proof))
    for n in nodes:
        n["main"] = n["id"] in mains
    nodes += list(ext.values())
    data = dict(title="Proof tree of the encyclopaedia", nodes=nodes, edges=edges)
    out_file = Path(out_file)
    write_reader(out_file, data)
    if trees:
        main_file = out_file.parent / "main" / "index.html"
        drawn = write_main(main_file, [n for n in nodes if n["main"]], items, uses_stmt, uses_proof,
                           cites, bib_links, trees, legend, labels or {}, too_large)
        print("proof trees of the main results: %d of %d drawn, in %s"
              % (drawn, sum(n["main"] for n in nodes), main_file))
    return len(nodes), len(edges), sum(n["main"] for n in nodes)


TREE_KINDS_LEFT_OUT = {"Page", "Section", "Remark", "Example"}


def plural(n, one, many):
    return f"{n or 'no'} {one if n == 1 else many}"


def rests_on(label, items, uses_stmt, uses_proof, cites, bib_links):
    """What the proof tree of label contains: results, definitions, cited results."""
    seen, stack = set(), [label]
    while stack:
        v = stack.pop()
        for u in uses_stmt.get(v, []) + uses_proof.get(v, []):
            if u in items and u != label and u not in seen and items[u]["kind"] not in TREE_KINDS_LEFT_OUT:
                seen.add(u)
                stack.append(u)
    defs = sum(1 for u in seen if FAMILY.get(items[u]["kind"]) == "definition")
    cited = {(k, loc) for v in seen | {label} for k, loc in cites.get(v, []) if k in bib_links}
    return len(seen) - defs, defs, len(cited)


def one_level_down(fragment, items):
    """A statement cleaned for /proof-tree/, adjusted for /proof-tree/main/: links between
    statements go to their tag pages, and relative links gain a level."""
    soup = BeautifulSoup(fragment, "html.parser")
    for a in soup.find_all("a"):
        if "ref" in (a.get("class") or []) and a.get("data-id") in items:
            a.attrs = {"href": f"../../latex/tag/{items[a['data-id']]['tag']}.html"}
        elif a.get("href", "").startswith("../"):
            a["href"] = "../" + a["href"]
    return str(soup)


def write_main(out_file, mains, items, uses_stmt, uses_proof, cites, bib_links, trees, legend, labels,
               too_large=None):
    """The page of the proof trees of the main results. Returns how many trees it draws.
    A result without a tree rests on nothing, on too many statements (too_large), or has
    a tree that Graphviz could not draw; its caption says which."""
    rows, blocks, drawn = [], [], 0
    for n in sorted(mains, key=lambda n: n["order"]):
        label, it = n["id"], items[n["id"]]
        title = f" ({html.escape(it['title'])})" if it["title"] else ""
        on = labels.get(it["page"])
        on_html = (f'Page {html.escape(on[0])}, <a href="../../latex/{html.escape(it["page"])}">'
                   f'{html.escape(on[1])}</a>') if on else ""
        res, defs, cited = rests_on(label, items, uses_stmt, uses_proof, cites, bib_links)
        size = (f"{plural(res, 'result', 'results')}, {plural(defs, 'definition', 'definitions')} and "
                f"{plural(cited, 'result', 'results')} of other works")
        svg = trees(label)
        anchor = html.escape(label)
        rows.append(f'<tr><td><a href="#{anchor}">{html.escape(n["name"])}</a>{title}</td>'
                    f'<td>{on_html}</td><td class="num">{res}</td><td class="num">{defs}</td>'
                    f'<td class="num">{cited}</td></tr>')
        links = "".join(f'<a href="{html.escape("../" + h if h.startswith("../") else h)}">{html.escape(t)}</a>'
                        for t, h in n["links"])
        links += f'<a href="../#tree={anchor}">Interactive proof tree</a>'
        if svg:
            drawn += 1
            tree = (f'<p class="size">Rests on {size}.'
                    f' <button class="btn fit" type="button" aria-pressed="false">Fit to width</button></p>'
                    f'<div class="graph-wrap" data-root="{anchor}">{svg}</div>')
        elif too_large and too_large(label):
            tree = (f'<p class="size">Rests on {size}, too many for its tree to be drawn on this page: '
                    f'<a href="../#tree={anchor}">open it in the interactive proof tree</a>.</p>')
        elif res or defs or cited:
            tree = f'<p class="size">Rests on {size}; its tree could not be drawn.</p>'
        else:
            tree = '<p class="size">Rests on no other statement of the encyclopaedia.</p>'
        blocks.append(f'<section class="result" id="{anchor}"><h2>{html.escape(n["name"])}{title}</h2>'
                      f'<p class="meta">{on_html}{" · " if on_html else ""}Tag {html.escape(it["tag"])}</p>'
                      f'<p class="links">{links}</p><div class="stmt">{one_level_down(n["html"], items)}</div>'
                      f'{tree}</section>')
    page = (MAIN.replace("__COUNT__", str(len(mains))).replace("__LEGEND__", legend)
            .replace("__ROWS__", "".join(rows)).replace("__BLOCKS__", "\n".join(blocks)))
    out_file = Path(out_file)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(page, encoding="utf-8", newline="\n")
    return drawn


VIEWER = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proof tree · ModernMath</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#121417);--paper:light-dark(#f6f6f2,#1a1d21);--ink:light-dark(#141414,#ecebe6);--soft:light-dark(#4a4a48,#b9b8b2);--faint:light-dark(#8a8a86,#7d7d78);--rule:light-dark(#d9d9d3,#33363b);--def:light-dark(#ecece6,#262a2f);--accent:light-dark(#1f3fb8,#7d97ff);--accent-wash:light-dark(#e6ebfb,#1f2a52);--warm:light-dark(#d2461e,#ff8a65);--warm-wash:light-dark(#fbe9e3,#4a2219)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "STIX Two Text","STIX Two",Georgia,serif;overflow-x:clip}
button,input,label.tg,nav{font:500 14px/1.2 system-ui,-apple-system,"Segoe UI",sans-serif}
nav{padding:12px max(4vw,16px) 0;display:flex;flex-wrap:wrap;gap:6px 18px}nav a{color:var(--accent);text-decoration:none}nav a:hover{text-decoration:underline}
header{padding:14px max(4vw,16px) 12px;display:flex;flex-wrap:wrap;gap:8px 32px;align-items:end;justify-content:space-between}
h1{font-size:clamp(24px,2.6vw,34px);line-height:1.12;margin:0;font-weight:600;max-width:32em}
.sub{font:400 14px/1.45 system-ui,sans-serif;color:var(--soft);margin:6px 0 0;max-width:62em}
.counts{display:flex;gap:22px;flex-wrap:wrap;font:400 13px/1.2 system-ui,sans-serif;color:var(--soft)}
.counts b{display:block;font:600 26px/1.1 Georgia,serif;color:var(--ink)}
.bar{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;padding:8px max(4vw,16px);border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);background:var(--paper);position:sticky;top:0;z-index:3}
.bar input[type=search]{min-height:40px;padding:6px 12px;border:1px solid var(--rule);border-radius:8px;background:var(--bg);color:var(--ink);font-size:16px;width:min(260px,100%)}
label.tg{display:inline-flex;gap:6px;align-items:center;min-height:40px;color:var(--soft);cursor:pointer}
label.tg input{width:18px;height:18px;accent-color:var(--accent)}
.btn{min-height:40px;min-width:40px;padding:6px 12px;border:1px solid var(--rule);border-radius:8px;background:var(--bg);color:var(--ink);cursor:pointer}
.btn:hover{border-color:var(--ink)}.btn:focus-visible,label.tg input:focus-visible,.bar input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.focus{display:none;gap:10px;align-items:center;font:500 14px system-ui,sans-serif;color:var(--accent)}.focus.on{display:inline-flex}
main{display:grid;grid-template-columns:minmax(0,1fr) minmax(320px,32%);min-height:72vh}
.map{position:relative;border-right:1px solid var(--rule);overflow:hidden;min-height:72vh;touch-action:none;background:var(--bg)}
.map svg{position:absolute;inset:0;width:100%;height:100%;cursor:grab}.map svg.drag{cursor:grabbing}
.zoom{position:absolute;right:12px;bottom:12px;display:flex;gap:6px}
.legend{margin:12px;display:flex;flex-wrap:wrap;gap:6px 14px;font:400 12px/1.3 system-ui,sans-serif;color:var(--soft);background:color-mix(in srgb,var(--bg) 88%,transparent);padding:8px 10px;border-radius:8px;border:1px solid var(--rule)}
.legend i{display:inline-block;width:18px;height:11px;border-radius:3px;border:1px solid var(--soft);vertical-align:-1px;margin-right:5px}
.legend i.lean{width:9px;height:9px;border-radius:50%;background:#2e7d32;border-color:#2e7d32}.legend i.lean.p{background:transparent;border:1.6px solid #2e7d32}
.legend i.m{background:var(--accent);border-color:var(--accent)}.legend i.d{background:var(--def);border-color:var(--faint)}.legend i.x{border-style:dashed}.legend i.o{border-style:dotted;border-width:2px}
.legend s{display:inline-block;width:22px;border-top:1.5px solid var(--faint);vertical-align:3px;margin-right:5px}.legend s.pr{border-top-style:dashed}.legend s.both{border-top:4px double}.legend s.ci{border-top:2px dotted}
.n rect{fill:var(--bg);stroke:var(--soft);stroke-width:1}.n text{font:500 12px system-ui,sans-serif;fill:var(--ink);pointer-events:none}.n text.t{font:italic 400 11.5px Georgia,serif;fill:var(--soft)}
.n.k-theorem rect{stroke:var(--ink);stroke-width:1.6}.n.f-definition rect{fill:var(--def);stroke:var(--faint)}.n.f-external rect{stroke-dasharray:4 3}.n.f-open rect{stroke-dasharray:1.5 2.5;stroke-width:1.8}
.n .lm{fill:#2e7d32;stroke:var(--bg);stroke-width:1.2}.n.lean-partial .lm{fill:var(--bg);stroke:#2e7d32;stroke-width:1.6}.badge.lean{background:#e7f3e8;color:#1f5f24;border-color:#9cc9a0}
.n.st-certified rect{stroke:#2e7d32;stroke-width:2.6}.n.st-published rect{stroke:#9ccc65;stroke-width:2.6}.n.st-preprint rect{stroke:#f57c00;stroke-width:2.6}
.n.main.st-certified rect{stroke:#2e7d32;stroke-width:3.2}.n.main.st-published rect{stroke:#9ccc65;stroke-width:3.2}.n.main.st-preprint rect{stroke:#f57c00;stroke-width:3.2}
.n .sm{stroke:var(--bg);stroke-width:1.2}.n.st-certified .sm{fill:#2e7d32}.n.st-published .sm{fill:#9ccc65}.n.st-preprint .sm{fill:#f57c00}
.badge.st-certified{background:#2e7d32;color:#fff;border-color:#2e7d32}.badge.st-published{background:#9ccc65;color:#1b3a0e;border-color:#9ccc65}.badge.st-preprint{background:#f57c00;color:#1f1300;border-color:#f57c00}
.legend i.st{width:9px;height:9px;border-radius:50%;border:0}.legend i.st.c{background:#2e7d32}.legend i.st.p{background:#9ccc65}.legend i.st.o{background:#f57c00}
.n.f-aside rect{stroke:var(--rule)}.n.f-aside text{fill:var(--faint)}
.n.main rect{fill:var(--accent);stroke:var(--accent)}.n.main text{fill:#fff;font-weight:600}.n.main text.t{fill:#dfe5ff}
.n{cursor:pointer}.n:hover rect{stroke:var(--accent);stroke-width:2}.n:focus{outline:none}.n:focus-visible rect{stroke:var(--accent);stroke-width:3}
.n.sel rect{stroke:var(--ink);stroke-width:3}.n.dep rect{stroke:var(--accent);stroke-width:2.4;fill:var(--accent-wash)}.n.use rect{stroke:var(--warm);stroke-width:2.4;fill:var(--warm-wash)}
.n.main.dep rect,.n.main.use rect{fill:var(--accent)}.n.hit rect{stroke:var(--warm);stroke-width:2.6}
.e{fill:none;stroke:var(--faint);stroke-width:1.1;stroke-opacity:.85;marker-end:url(#arw)}.e.dim{stroke-opacity:.16;marker-end:url(#arw-x)}
.e.pr{stroke-dasharray:5 4}.e.ci{stroke-dasharray:1.5 3}.e.hid{stroke-dasharray:4 2 1 2;stroke-opacity:.6;marker-end:url(#arw-h)}
.far .e{stroke-dasharray:none}
.e.dep{stroke:var(--accent);stroke-width:2;stroke-opacity:1;marker-end:url(#arw-d)}.e.use{stroke:var(--warm);stroke-width:2;stroke-opacity:1;marker-end:url(#arw-u)}
.n.dim :is(rect,circle,text){fill-opacity:.16;stroke-opacity:.16}
#arw path{fill:var(--faint);fill-opacity:.85}#arw-h path{fill:var(--faint);fill-opacity:.6}#arw-x path{fill:var(--faint);fill-opacity:.16}#arw-d path{fill:var(--accent)}#arw-u path{fill:var(--warm)}
.e.both{stroke-width:4}.split{fill:none;stroke:var(--bg);stroke-width:1.3;pointer-events:none}
aside{padding:20px 22px 28px;overflow:auto;max-height:calc(100vh - 60px);position:sticky;top:57px}
aside h2{font-size:24px;line-height:1.15;margin:0 0 4px;font-weight:600}aside .meta{font:400 13px/1.45 system-ui,sans-serif;color:var(--soft);margin:0 0 6px}
.links{font:500 13px/1.5 system-ui,sans-serif;margin:0 0 14px;display:flex;flex-wrap:wrap;gap:4px 14px}.links a{color:var(--accent)}
.badge{display:inline-block;font:500 12px/1 system-ui,sans-serif;padding:4px 8px;border-radius:99px;border:1px solid var(--rule);margin-right:6px;color:var(--soft)}
.badge.m{background:var(--accent);color:#fff;border-color:var(--accent)}
.stmt{font-size:17px;line-height:1.6;overflow-x:auto}.stmt a.ref,.proof a.ref,.chips button{color:var(--accent);cursor:pointer;text-decoration:underline;text-underline-offset:2px}
.stmt a,.proof a{color:var(--accent)}.equation_label{display:none}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 12px}.chips button{font:500 13px system-ui,sans-serif;text-decoration:none;border:1px solid var(--rule);background:var(--bg);border-radius:6px;padding:6px 9px;min-height:34px}
.chips button.u{color:var(--warm)}.chips.mains{flex-direction:column;align-items:stretch;gap:4px}.chips.mains button{text-align:left;min-height:30px;padding:5px 9px}.chips.mains i{font:italic 400 13px Georgia,serif;color:var(--soft)}.via{font:400 12px system-ui,sans-serif;color:var(--faint);margin-top:4px}.chips .none{font:400 13px system-ui,sans-serif;color:var(--faint)}
h3{font:600 12.5px/1.3 system-ui,sans-serif;color:var(--soft);margin:18px 0 4px;letter-spacing:.01em}
details{margin-top:12px}summary{cursor:pointer;font:500 14px system-ui,sans-serif;color:var(--soft);min-height:32px}
.proof{font-size:15.5px;color:var(--soft);border-left:2px solid var(--rule);padding-left:12px;overflow-x:auto}
#scope-note{margin:0;padding:10px 16px;background:var(--accent-wash);color:var(--ink);font:400 14px/1.4 system-ui,sans-serif}
#scope-note:empty{display:none}
.empty{color:var(--soft);font:400 15px/1.6 system-ui,sans-serif}.empty b{color:var(--ink)}
.below{padding:18px max(4vw,16px) 40px;border-top:1px solid var(--rule);display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:12px 36px;font:400 14px/1.5 system-ui,sans-serif;color:var(--soft)}
.below h3{margin-top:0}.below .chips button{font-size:12.5px}.below a{color:var(--accent)}
@media(max-width:900px){main{grid-template-columns:1fr}.map{border-right:0;border-bottom:1px solid var(--rule);min-height:62vh}aside{position:static;max-height:none}}
@media(prefers-reduced-motion:no-preference){.n rect,.e{transition:opacity .15s,stroke .15s,fill .15s}}
</style></head><body>
<nav><a href="../">ModernMath</a><a href="../latex/">LaTeX version</a><a href="main/">Proof trees of the main results</a><a href="../latex/graph.html">Dependency graph of the areas</a><a href="../privacy/">Privacy</a></nav>
<header><div><h1>Proof tree of the encyclopaedia</h1><p class="sub">The dependency graph of the whole encyclopaedia: every statement and what it rests on, with the cited results, results of other works that the statements and proofs cite with a precise locator. An arrow runs from an item to each statement whose statement or proof uses it, as declared in the LaTeX sources. Main results, the theorems nothing else uses, sit at the top. Choose “Complete graph” for all statements and their declared links. The proof tree of a statement is the part of the graph that lies below it: select the statement and choose “Show what it rests on”. The page is rebuilt at every update.</p></div><div class="counts" id="counts"></div></header>
<div class="bar"><input type="search" id="q" placeholder="Search ModernMath (/)" aria-label="Search ModernMath: statements, pages, areas, and classes of MSC2020">
<label class="tg"><input type="checkbox" id="t-def"> Definitions</label><label class="tg"><input type="checkbox" id="t-aside"> Remarks and examples</label>
<label class="tg"><input type="checkbox" id="t-ext" checked> Cited results</label><label class="tg"><input type="checkbox" id="t-all"> Implied edges</label>
<button class="btn" id="whole" type="button" title="Every statement and every link declared between statements, without the cited results">Complete graph</button>
<span class="focus" id="focus"><span id="focus-t"></span><button class="btn" id="unfocus" type="button">Overview</button></span></div>
<p id="scope-note" role="status"></p>
<main><div><div class="map" id="map"><svg id="svg" role="img" aria-label="Dependency graph"><defs>
<marker id="arw" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0.5 L9.5,5 L0,9.5 Z"/></marker>
<marker id="arw-h" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0.5 L9.5,5 L0,9.5 Z"/></marker>
<marker id="arw-x" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0.5 L9.5,5 L0,9.5 Z"/></marker>
<marker id="arw-d" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0.5 L9.5,5 L0,9.5 Z"/></marker>
<marker id="arw-u" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0.5 L9.5,5 L0,9.5 Z"/></marker></defs><g id="vp"><g id="eg"></g><g id="ng"></g></g></svg>
<div class="zoom"><button class="btn" id="zi" type="button" aria-label="Zoom in">+</button><button class="btn" id="zo" type="button" aria-label="Zoom out">−</button><button class="btn" id="zf" type="button">Fit</button></div></div>
<div class="legend"><span><i class="m"></i>main result</span><span><i></i>result</span><span><i class="d"></i>definition</span><span><i class="x"></i>cited result</span><span><i class="o"></i>conjecture</span>
<span><s></s>S · statement</span><span><s class="pr"></s>P · proof</span><span><s class="both"></s>S+P · both</span><span><s class="ci"></s>citation</span><span>—·— path through hidden statements</span>
<span><i class="st c"></i>certified by a proof assistant</span><span><i class="st p"></i>published</span><span><i class="st o"></i>only in preprints</span><span><i class="lean"></i>definition formalised in Lean</span></div>
</div>
<aside id="panel" aria-live="polite"><p class="empty">Loading the proof tree…</p></aside></main>
<section class="below" id="below"></section>
<script>
window.MathJax={tex:{inlineMath:[['\\(','\\)']],displayMath:[['\\[','\\]']],processEnvironments:true},svg:{fontCache:'global'},startup:{typeset:false,pageReady(){return MathJax.startup.defaultPageReady().then(()=>{const el=document.getElementById('panel');if(el)return MathJax.typesetPromise([el])})}},options:{enableMenu:false}};
</script>
<script src="../search/search.js"></script>
<script type="module">
const panelElement = document.getElementById('panel');
let D;
try {
  const response = await fetch('./graph.json');
  if (!response.ok) throw new Error(`Proof tree data returned ${response.status}`);
  D = await response.json();
} catch (error) {
  panelElement.textContent = 'The interactive proof tree could not load. Try reloading the page, or browse the proof trees of the main results.';
  throw error;
}
const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const N=new Map(D.nodes.map(n=>[n.id,n]));
const byTag=new Map(D.nodes.filter(n=>n.tag).map(n=>[n.tag,n.id]));
const S={def:false,aside:false,ext:true,all:false,focus:null,sel:null,k:1,x:0,y:0};
const nRes=D.nodes.filter(n=>n.fam==='result').length,nDef=D.nodes.filter(n=>n.fam==='definition').length,nExt=D.nodes.filter(n=>n.fam==='external').length;
const mains=D.nodes.filter(n=>n.main);
$('#counts').innerHTML=[[mains.length,'main results'],[nRes,'results'],[nDef,'definitions'],[nExt,'cited results'],[D.edges.length,'dependencies']].map(([v,l])=>`<div><b>${v}</b>${l}</div>`).join('');
const users={},deps={};for(const e of D.edges){(users[e.s]??=[]).push(e);(deps[e.t]??=[]).push(e)}
const cv=document.createElement('canvas').getContext('2d');
function tw(t,f){cv.font=f;return cv.measureText(t).width}
function visibleBase(n){if(n.fam==='definition')return S.def;if(n.fam==='aside')return S.aside;if(n.fam==='external')return S.ext;return true}
function closure(id,dir){const seen=new Set([id]),st=[id];while(st.length){const u=st.pop();for(const e of(dir==='up'?deps[u]:users[u])||[]){const w=dir==='up'?e.s:e.t;if(!seen.has(w)){seen.add(w);st.push(w)}}}return seen}
// A full-corpus layout can expand into millions of intermediate SVG points.
// In a large view draw only direct links at the selected item or a sample of
// main results. The side lists and reachability queries still use every edge.
function neighbourhood(ids){
  const centre=S.focus?.id||(ids.has(S.sel)?S.sel:null);
  const roots=centre?[centre]:D.nodes.filter(n=>n.main&&ids.has(n.id)).slice(0,12).map(n=>n.id);
  if(!roots.length)roots.push([...ids][0]);
  const keep=new Set(roots),edges=new Set();
  for(const r of roots){
    const es=S.focus?.dir==='down'?(users[r]||[]):S.sel&&!S.focus?[...(deps[r]||[]),...(users[r]||[])]:deps[r]||[];
    for(const e of es){
      if(!ids.has(e.s)||!ids.has(e.t))continue;
      if(keep.size>=(S.sel&&!keep.has(S.sel)&&ids.has(S.sel)?499:500)||edges.size>=1000)break;
      keep.add(e.s);keep.add(e.t);edges.add(e);
    }
  }
  // A selected item reached from a long list may lie beyond the visible layer.
  if(S.sel&&ids.has(S.sel))keep.add(S.sel);
  const E=[...edges];
  return {V:[...keep].map(i=>N.get(i)),E,All:E,omitted:[],scope:ids.size,centre};
}
function graph(){
  let ids=new Set(D.nodes.filter(visibleBase).map(n=>n.id));
  if(S.focus){const c=closure(S.focus.id,S.focus.dir);ids=new Set([...ids].filter(i=>c.has(i)));ids.add(S.focus.id)}
  // Complete graph is an explicit opt-in, also restorable from the URL.
  // Keep every declared arrow and isolated statement. Citations are separate.
  if(!S.focus&&S.def&&S.aside&&!S.ext&&S.all){
    const E=D.edges.filter(e=>ids.has(e.s)&&ids.has(e.t));
    return {V:D.nodes.filter(visibleBase),E,All:E,omitted:[]};
  }
  if(ids.size>500)return neighbourhood(ids);
  const E=[],seen=new Set();
  for(const id of ids){
    const st=[[id,false]],vis=new Set([id]);
    while(st.length){const[u,hid]=st.pop();for(const e of deps[u]||[]){const w=e.s;if(vis.has(w))continue;vis.add(w);
      if(ids.has(w)){const k=w+'\u0001'+id;if(!seen.has(k)){seen.add(k);E.push({s:w,t:id,via:e.via,both:e.both,basis:e.basis,hid:hid||u!==id})}}
      else st.push([w,true]);
      if(E.length>1600)return neighbourhood(ids)}}
  }
  let F=E;if(!S.all){const adj={};for(const e of E)(adj[e.s]??=new Set()).add(e.t);
    F=E.filter(e=>{
      if(!e.hid&&S.focus&&(e.s===S.focus.id||e.t===S.focus.id))return true;
      const st=[...(adj[e.s]||[])].filter(w=>w!==e.t),seen=new Set([e.s]);while(st.length){const w=st.pop();if(w===e.t)return false;if(seen.has(w))continue;seen.add(w);for(const x of adj[w]||[])if(!seen.has(x))st.push(x)}return true})}
  const drawn=new Set(F);
  return{V:[...ids].map(i=>N.get(i)).sort((a,b)=>a.order-b.order),E:F,All:E,omitted:E.filter(e=>!e.hid&&!drawn.has(e))}
}
function layout(V,E){
  const P=new Map(V.map(n=>[n.id,{n,id:n.id,w:0,h:0,r:0,x:0,ins:[],outs:[]}]));
  for(const n of V){const p=P.get(n.id);const a=tw(n.short,'600 12px system-ui'),b=n.title?Math.min(tw(n.title,'italic 11.5px Georgia'),190):0;p.w=Math.max(54,Math.max(a,b)+22);p.h=n.title&&n.fam!=='external'?38:26;p.t=n.title&&n.fam!=='external'?fitT(n.title,150):''}
  for(const e of E){P.get(e.s).outs.push(e.t);P.get(e.t).ins.push(e.s)}
  const state=new Map(),rank=new Map();
  const R=id=>{if(rank.has(id))return rank.get(id);if(state.get(id))return 0;state.set(id,1);const p=P.get(id);let r=0;for(const s of p.ins)r=Math.max(r,R(s)+1);rank.set(id,r);return r};
  for(const n of V)R(n.id);
  for(let it=0;it<2;it++)for(const n of[...V].sort((a,b)=>rank.get(b.id)-rank.get(a.id))){const p=P.get(n.id);if(!p.outs.length)continue;const up=Math.min(...p.outs.map(o=>rank.get(o)))-1;const lo=p.ins.length?Math.max(...p.ins.map(i=>rank.get(i)))+1:0;if(up>rank.get(n.id)&&up>=lo)rank.set(n.id,up)}
  const maxR=Math.max(0,...rank.values());
  const L=[];for(let r=0;r<=maxR;r++)L.push([]);
  for(const n of V){const p=P.get(n.id);p.r=rank.get(n.id);L[p.r].push(p)}
  // The opt-in complete graph has tens of thousands of long arrows.
  // Connect their endpoints directly, avoiding millions of intermediate points.
  const compact=V.length>500;
  const segs=[];let dn=0;
  for(const e of E){let a=P.get(e.s),b=P.get(e.t);if(b.r<=a.r){segs.push({e,pts:[a,b]});continue}const pts=[a];for(let r=a.r+1;!compact&&r<b.r;r++){const d={id:'~'+(dn++),w:10,h:0,r,dummy:true,ins:[],outs:[]};L[r].push(d);pts.push(d)}pts.push(b);
    for(let i=0;i+1<pts.length;i++){pts[i].outs2=(pts[i].outs2||[]);pts[i].outs2.push(pts[i+1]);pts[i+1].ins2=(pts[i+1].ins2||[]);pts[i+1].ins2.push(pts[i])}segs.push({e,pts})}
  L.forEach(l=>l.forEach((p,i)=>p.o=i));
  const bc=(p,nb)=>{const xs=(nb||[]).map(q=>q.o);return xs.length?xs.reduce((a,b)=>a+b,0)/xs.length:p.o};
  for(let s=0;s<10;s++){const down=s%2===0;const order=down?[...L.keys()]:[...L.keys()].reverse();
    for(const r of order){const l=L[r];l.forEach(p=>p.b=bc(p,down?p.ins2:p.outs2));l.sort((a,b)=>a.b-b.b);l.forEach((p,i)=>p.o=i)}}
  const GAP=14,RH=70,box=$('#map').getBoundingClientRect(),cap=Math.max(4,Math.round(Math.sqrt(V.length)*1.15*Math.max(.75,Math.min(1.5,box.width/Math.max(box.height,1)/1.4))));
  const rows=[];for(let r=0;r<=maxR;r++){const l=L[r],k=Math.ceil(l.length/cap);if(k<=1){rows.push(l);continue}const sub=[];for(let j=0;j<k;j++)sub.push([]);l.forEach((p,i)=>sub[i%k].push(p));for(const sr of sub)rows.push(sr)}
  rows.forEach((l,ri)=>l.forEach((p,i)=>{p.o=i;p.row=ri}));
  L.length=0;for(const l of rows)L.push(l);
  for(const l of L){let x=0;for(const p of l){p.x=x+p.w/2;x+=p.w+GAP}}
  for(let it=0;it<24;it++){const down=it%2===0;
    for(const l of(down?L:[...L].reverse())){for(const p of l){const nb=[...(p.ins2||[]),...(p.outs2||[])];if(nb.length)p.want=nb.reduce((a,q)=>a+q.x,0)/nb.length;else p.want=p.x}
      for(let i=0;i<l.length;i++){const p=l[i];const minX=i?l[i-1].x+l[i-1].w/2+GAP+p.w/2:-1e9;p.x=Math.max(minX,(p.x+p.want)/2)}
      for(let i=l.length-2;i>=0;i--){const p=l[i],q=l[i+1];const maxX=q.x-q.w/2-GAP-p.w/2;if(p.x>maxX)p.x=Math.max(maxX,(i?l[i-1].x+l[i-1].w/2+GAP+p.w/2:-1e9))}}}
  const nr=L.length;L.forEach((l,ri)=>l.forEach(p=>p.y=(nr-1-ri)*RH));
  return{P,L,segs}
}
function fitT(t,max){if(tw(t,'italic 11.5px Georgia')<=max)return t;let s=t;while(s.length>4&&tw(s+'…','italic 11.5px Georgia')>max)s=s.slice(0,-1);return s+'…'}
let G=null,LY=null,drawn=false,redraw=0;
// A large graph takes seconds to draw: boxes ticked one after the other share one redraw.
function drawSoon(){clearTimeout(redraw);redraw=setTimeout(draw,G&&(G.scope||G.V.length)>2000?400:0)}
function role(e){return e.hid?'hid':e.basis==='cite'?'ci':e.both?'both':e.via==='statement'?'st':'pr'}
const descriptions={st:'S · statement',pr:'P · proof',both:'S+P · statement and proof',ci:'Cited result',hid:'Path through hidden statements'};
function edgeSVG(e,pts){
  const ps=pts.map((p,i)=>({x:p.x,y:i===0?p.y-p.h/2:i===pts.length-1?p.y+p.h/2+2:p.y}));
  let d=`M${ps[0].x},${ps[0].y}`;for(let i=1;i<ps.length;i++){const p=ps[i-1],q=ps[i],m=(p.y-q.y)/2;d+=` C${p.x},${p.y-m} ${q.x},${q.y+m} ${q.x},${q.y}`}
  const k=role(e);
  return `<path class="e ${k}" data-s="${esc(e.s)}" data-t="${esc(e.t)}" d="${d}"><title>${descriptions[k]}</title></path>`+
    (k==='both'?`<path class="split" d="${d}"/>`:'');
}
function draw(){
  clearTimeout(redraw);
  G=graph();LY=layout(G.V,G.E);
  $('#scope-note').textContent=G.scope?
    'Large view. Showing '+G.V.length+' of '+G.scope+' items after filters, with direct links '+
    (G.centre?'at '+N.get(G.centre).short:'at a sample of main results')+
    '. Select a result to explore a branch. The lists retain all direct links.':'';
  $('#t-all').disabled=!!G.scope&&!!S.focus;
  const eg=[],ng=[];
  for(const{e,pts}of LY.segs)eg.push(edgeSVG(e,pts));
  eg.push('<g id="direct"></g>');
  for(const p of LY.P.values()){const n=p.n;const c=['n','k-'+n.kind,'f-'+n.fam,n.main?'main':'',n.st?'st-'+n.st:(n.lean?'lean lean-'+n.lean.s:'')].join(' ');
    ng.push(`<g class="${c}" data-id="${esc(n.id)}" tabindex="0" role="button" aria-label="${esc(n.name+(n.title?' ('+n.title+')':''))}" transform="translate(${p.x},${p.y})"><title>${esc(n.name+(n.title?' — '+n.title:''))}</title><rect x="${-p.w/2}" y="${-p.h/2}" width="${p.w}" height="${p.h}" rx="${n.fam==='definition'?12:5}"></rect>${n.st?`<circle class="sm" cx="${p.w/2-6}" cy="${-p.h/2+6}" r="3.8"></circle>`:(n.lean?`<circle class="lm" cx="${p.w/2-6}" cy="${-p.h/2+6}" r="3.6"></circle>`:'')}<text text-anchor="middle" y="${p.t?-3:4}">${esc(n.short)}</text>${p.t?`<text class="t" text-anchor="middle" y="12">${esc(p.t)}</text>`:''}</g>`)}
  $('#eg').innerHTML=eg.join('');$('#ng').innerHTML=ng.join('');
  fit(!drawn&&!S.focus);drawn=true;paint();
  const f=$('#focus');f.classList.toggle('on',!!S.focus);if(S.focus){const n=N.get(S.focus.id);$('#focus-t').textContent=(S.focus.dir==='up'?'What ':'What uses ')+n.short+(S.focus.dir==='up'?' rests on':'')+` · ${G.V.length} items`}
}
function bbox(){let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const p of LY.P.values()){a=Math.min(a,p.x-p.w/2);c=Math.max(c,p.x+p.w/2);b=Math.min(b,p.y-p.h/2);d=Math.max(d,p.y+p.h/2)}return a>c?[0,0,1,1]:[a,b,c,d]}
function fit(first){const r=$('#map').getBoundingClientRect(),[a,b,c,d]=bbox(),pad=40;S.k=Math.min((r.width-pad*2)/(c-a||1),(r.height-pad*2-50)/(d-b||1),1.5);S.x=r.width/2-(a+c)/2*S.k;S.y=(r.height-50)/2-(b+d)/2*S.k;
  // Too wide to read whole: open at reading size, with a main result near the top of the view. Take the
  // main result with the most boxes in the view below it: the mean of all of them can fall in an empty
  // stretch between the branches, and then the first view shows nothing.
  if(first&&S.k<.45){const all=[...LY.P.values()],ms=all.filter(p=>p.n.main),pts=ms.length?ms:all.filter(p=>p.y<=b+80);
    S.k=.7;const W=r.width/S.k,H=(r.height-50)/S.k,top=90/S.k;let p0=pts[0],most=-1;
    for(const m of pts){const x0=m.x-W/2,y0=m.y-top;let c=0;for(const p of all)if(p.x>x0&&p.x<x0+W&&p.y>y0&&p.y<y0+H)c++;if(c>most){most=c;p0=m}}
    S.x=r.width/2-p0.x*S.k;S.y=90-p0.y*S.k}
  apply()}
// Zoomed out so far that a dash is under a pixel, the edges are drawn without dashes: they cannot be
// seen, and cutting the long edges of the whole graph into them takes the browser many seconds.
function apply(){$('#vp').classList.toggle('far',S.k<.2);$('#vp').setAttribute('transform',`translate(${S.x},${S.y}) scale(${S.k})`)}
function zoom(f,cx,cy){const r=$('#map').getBoundingClientRect();cx??=r.width/2;cy??=r.height/2;const k=Math.max(.08,Math.min(4,S.k*f));S.x=cx-(cx-S.x)*k/S.k;S.y=cy-(cy-S.y)*k/S.k;S.k=k;apply()}
function centre(id){const p=LY&&LY.P.get(id);if(!p)return;const r=$('#map').getBoundingClientRect();if(S.k<.7)S.k=.9;S.x=r.width/2-p.x*S.k;S.y=r.height/2-p.y*S.k;apply()}
const filters={def:false,aside:false,ext:true,all:false};
function setHash(){
  const parts=[],encode=id=>encodeURIComponent(id).replace(/%3A/g,':');
  if(S.focus){
    const {id,dir}=S.focus;
    parts.push(dir==='down'?'users='+encode(id):S.focus.tag?'tag='+S.focus.tag:'tree='+encode(id));
    if(S.sel&&S.sel!==id)parts.push('sel='+encode(S.sel));
  }else if(S.sel)parts.push(encode(S.sel));
  for(const [key,value] of Object.entries(filters))if(S[key]!==value)parts.push(key+'='+Number(S[key]));
  try{history.replaceState(null,'',parts.length?'#'+parts.join('&'):location.pathname+location.search)}catch(e){}
}
function paint(){
  const sel=S.sel,dset=new Set(),uset=new Set();
  // Reveal redundant direct inputs and uses without laying out the entire graph
  // again or moving the selected node under the reader's pointer.
  $('#direct').innerHTML=sel?G.omitted.filter(e=>e.s===sel||e.t===sel)
    .map(e=>edgeSVG(e,[LY.P.get(e.s),LY.P.get(e.t)])).join(''):'';
  if(sel){for(const e of G.All){if(e.t===sel)dset.add(e.s);if(e.s===sel)uset.add(e.t)}}
  for(const g of document.querySelectorAll('#ng .n')){const id=g.dataset.id;g.classList.toggle('sel',id===sel);g.classList.toggle('dep',dset.has(id));g.classList.toggle('use',uset.has(id));g.classList.toggle('dim',!S.focus&&!!sel&&id!==sel&&!dset.has(id)&&!uset.has(id))}
  for(const p of document.querySelectorAll('#eg .e')){const s=p.dataset.s,t=p.dataset.t;const d=sel&&t===sel,u=sel&&s===sel;p.classList.toggle('dep',!!d);p.classList.toggle('use',!!u);p.classList.toggle('dim',!S.focus&&!!sel&&!d&&!u)}
  panel();setHash();
}
function origin(n){return{proved:'Proved here',cited:'Quoted from the literature',stated:n.fam==='result'?'No proof here':'',external:'Cited, not proved here'}[n.origin]||''}
const ST={certified:'Certified by a proof assistant',published:'Published',preprint:'Only in preprints'};
function chip(id,cls){const n=N.get(id);if(!n)return'';return`<button type="button" class="${cls}" data-go="${esc(id)}" title="${esc(n.name+(n.title?' — '+n.title:''))}">${esc(n.short)}</button>`}
function chipGroups(es,key,cls){
  if(!es.length)return'<div class="chips"><span class="none">nothing</span></div>';
  return ['st','pr','both','ci'].map(k=>{
    const xs=es.filter(e=>role(e)===k);
    return xs.length?`<div class="via">${k==='ci'&&key==='t'?'Cited by':descriptions[k]}</div><div class="chips">${xs.map(e=>chip(e[key],cls)).join('')}</div>`:'';
  }).join('');
}
const previews=new Map();
async function loadPreview(n){
  if(n.loading)return;
  const key=n.preview;
  n.loading=true;
  try{
    if(!/^[0-9a-f]{64}$/.test(key))throw Error('Invalid preview identifier');
    if(!previews.has(key))previews.set(key,fetch('./previews/'+key+'.json').then(r=>{
      if(!r.ok)throw Error('Unavailable preview');
      return r.json();
    }));
    const batch=await previews.get(key),record=batch[n.id];
    if(!record||typeof record.html!=='string')throw Error('Missing preview');
    Object.assign(n,record);
    if(previews.size>8)previews.delete(previews.keys().next().value);
  }catch(error){
    previews.delete(key);n.unavailable=true;
  }finally{
    n.loading=false;
    if(S.sel===n.id)panel();
  }
}
function proofBlocks(n){
  if(!n.proofs?.length)return n.proof?`<details><summary>Proof</summary><div class="proof">${n.proof}</div></details>`:'';
  const routes=new Map();
  for(const p of n.proofs){
    if(!routes.has(p.route))routes.set(p.route,[]);
    routes.get(p.route).push(p);
  }
  const note=routes.size>1?'Each route gives a proof. The graph combines all routes.':
    routes.has(null)?'Proof blocks in document order.':'These parts together prove the result.';
  return `<h3>Proof</h3><p class="empty">${note}</p>`+[...routes].map(([route,parts])=>{
    const heading=routes.size>1?`<h3>Route ${esc(route)}${parts.length>1?' · all parts required':''}</h3>`:'';
    return heading+parts.map((p,i)=>{
      const name=route===null?'Block '+p.index:parts.length>1?'Part '+(i+1)+' of '+parts.length:'Proof';
      const inputs=p.uses.map(id=>chip(id,'')).join('');
      return `<details data-proof="${esc(p.index)}"><summary>${esc(name)}${p.title?' · '+esc(p.title):''}</summary>
        ${inputs?'<h3>Inputs of this block</h3><div class="chips">'+inputs+'</div>':''}
        <div class="proof">${p.html}</div></details>`;
    }).join('');
  }).join('');
}
function panel(){
  const n=S.sel&&N.get(S.sel),el=$('#panel');
  if(!n){const m=mains.map(x=>`<button type="button" data-go="${esc(x.id)}" title="${esc(x.name)}">${esc(x.short)}${x.title?` <i>${esc(x.title)}</i>`:''}</button>`).join('')||'<span class="none">none</span>';
    el.innerHTML=`<h2>Reading the map</h2><p class="empty">Main results sit at the top, the statements they rest on below them. <b>Select a box</b> to read the statement: what it rests on turns blue, what uses it turns red. <b>Double-click</b> a box, or choose "Show what it rests on", to keep only its proof tree, the part of the map below it. The <a href="../depgraph/">dependency graph of each area</a> draws the same map area by area, with what rests on each statement as well. Definitions and remarks are hidden until you tick them above.</p><h3>Main results</h3><div class="chips mains">${m}</div><p class="links"><a href="main/">Their proof trees, one by one</a></p>`;return}
  const ds=(deps[n.id]||[]).filter(e=>N.get(e.s)),us=(users[n.id]||[]).filter(e=>N.get(e.t));
  const links=(n.links||[]).map(([t,h])=>`<a href="${esc(h)}">${esc(t)}</a>`).join('');
  const pending=n.preview&&n.html===undefined;
  if(pending&&!n.unavailable)loadPreview(n);
  el.innerHTML=`<h2>${esc(n.name)}${n.title?` <span style="font-weight:400;font-style:italic">(${esc(n.title)})</span>`:''}</h2>
  <p class="meta">${n.main?'<span class="badge m">Main result</span>':''}${origin(n)?`<span class="badge">${esc(origin(n))}</span>`:''}${n.st?`<span class="badge st-${n.st}">${esc(ST[n.st])}</span>`:''}${n.lean?`<span class="badge lean">${esc(n.lean.p)} in Lean</span>`:''}</p>
  ${links?`<p class="links">${links}</p>`:''}
  <div class="stmt">${pending?(n.unavailable?'Preview unavailable. Open the source links above or reload the page.':'Loading preview…'):n.html||''}</div>
  ${n.proofs?.length?proofBlocks(n):''}
  <div style="margin-top:12px;display:flex;gap:8px;flex-wrap:wrap"><button class="btn" type="button" id="f-up">Show what it rests on</button><button class="btn" type="button" id="f-dn">Show what uses it</button></div>
  <p class="empty">The lists include every direct link, even if its other endpoint is hidden. A dash-dot arrow crosses one or more hidden statements.</p>
  <h3>Rests on (${ds.length})</h3>${chipGroups(ds,'s','')}
  <h3>Used by (${us.length})</h3>${chipGroups(us,'t','u')}
  ${n.proofs?.length?'':proofBlocks(n)}`;
  $('#f-up').onclick=()=>{S.focus={id:n.id,dir:'up'};draw()};$('#f-dn').onclick=()=>{S.focus={id:n.id,dir:'down'};draw()};
  if(window.MathJax&&MathJax.typesetPromise)MathJax.typesetPromise([el]).catch(()=>{});
}
function select(id,c){S.sel=id;if(id&&!LY.P.has(id)){S.focus=null;const n=N.get(id);if(n.fam==='definition'){S.def=true;$('#t-def').checked=true}if(n.fam==='aside'){S.aside=true;$('#t-aside').checked=true}if(n.fam==='external'){S.ext=true;$('#t-ext').checked=true}draw()}else if(G.scope&&!S.focus)draw();else paint();if(c)centre(id)}
function fromHash(){
  const h=location.hash.slice(1),p=new URLSearchParams(h);
  const tag=(p.get('tag')||'').toUpperCase(),tagged=byTag.get(tag);
  const ref=p.get('tree')||p.get('users');
  const root=tagged||(N.has(ref)?ref:byTag.get((ref||'').toUpperCase()));
  let legacy='';
  try{
    const full=decodeURIComponent(h);
    legacy=N.has(full)?full:decodeURIComponent(h.split('&')[0]);
  }catch(e){}
  S.focus=N.has(root)?{id:root,dir:!tagged&&!p.has('tree')?'down':'up',tag:tagged?tag:null}:null;
  S.sel=S.focus?(N.has(p.get('sel'))?p.get('sel'):root):N.has(legacy)?legacy:null;
  const family=N.get(S.sel)?.fam;
  for(const [key,value] of Object.entries(filters)){
    const required={def:'definition',aside:'aside',ext:'external'}[key];
    S[key]=!!required&&required===family|| (p.has(key)?p.get(key)==='1':value);
    $('#t-'+key).checked=S[key];
  }
  draw();
  if(S.sel&&!S.focus)centre(S.sel);
}
const svg=$('#svg');let drag=null,lastNode=null;
svg.addEventListener('pointerdown',ev=>{const g=ev.target.closest('.n');lastNode=g?g.dataset.id:null;drag={x:ev.clientX,y:ev.clientY,sx:S.x,sy:S.y,moved:false,node:lastNode,pid:ev.pointerId}});
svg.addEventListener('pointermove',ev=>{if(!drag)return;const dx=ev.clientX-drag.x,dy=ev.clientY-drag.y;if(!drag.moved&&Math.abs(dx)+Math.abs(dy)>4){drag.moved=true;svg.classList.add('drag');try{svg.setPointerCapture(drag.pid)}catch(e){}}if(drag.moved){S.x=drag.sx+dx;S.y=drag.sy+dy;apply()}});
svg.addEventListener('pointerup',ev=>{if(drag&&!drag.moved){if(drag.node)select(drag.node);else select(null)}drag=null;svg.classList.remove('drag')});
svg.addEventListener('dblclick',ev=>{const id=(ev.target.closest&&ev.target.closest('.n')||{dataset:{}}).dataset.id||lastNode;if(id){S.focus={id,dir:'up'};S.sel=id;draw()}});
svg.addEventListener('wheel',ev=>{ev.preventDefault();const r=svg.getBoundingClientRect();zoom(Math.exp(-ev.deltaY*.0015),ev.clientX-r.left,ev.clientY-r.top)},{passive:false});
svg.addEventListener('keydown',ev=>{const g=ev.target.closest&&ev.target.closest('.n');if(g&&(ev.key==='Enter'||ev.key===' ')){ev.preventDefault();select(g.dataset.id)}});
document.addEventListener('keydown',ev=>{if(ev.target.tagName==='INPUT')return;if(ev.key==='Escape'){S.sel=null;paint()}if(ev.key==='+'||ev.key==='=')zoom(1.25);if(ev.key==='-')zoom(.8);if(ev.key==='f')fit()});
$('#zi').onclick=()=>zoom(1.25);$('#zo').onclick=()=>zoom(.8);$('#zf').onclick=()=>fit();
$('#unfocus').onclick=()=>{S.focus=null;S.sel=null;draw()};
const boxes=[['#t-def','def'],['#t-aside','aside'],['#t-ext','ext'],['#t-all','all']];
for(const[id,key]of boxes)$(id).onchange=e=>{S[key]=e.target.checked;drawSoon()};
$('#whole').onclick=()=>{if(S.sel&&N.get(S.sel)?.fam==='external')S.sel=null;Object.assign(S,{def:true,aside:true,ext:false,all:true,focus:null});for(const[id,key]of boxes)$(id).checked=S[key];drawSoon()};
document.addEventListener('click',ev=>{const b=ev.target.closest('[data-go],a.ref[data-id]');if(!b)return;ev.preventDefault();select(b.dataset.go||b.dataset.id,true)});
const q=$('#q');const hits=()=>{const s=q.value.trim().toLowerCase();return s?D.nodes.filter(n=>(n.name+' '+n.short+' '+(n.title||'')+' '+n.id).toLowerCase().includes(s)):[]};
const light=ids=>{const h=new Set(ids);for(const g of document.querySelectorAll('#ng .n'))g.classList.toggle('hit',h.has(g.dataset.id))};
// The search of ModernMath (/search/search.js): a statement opens here, and the boxes of the
// statements found are outlined as you type; anything else opens in its own view.
if(window.MMSearch)MMSearch.attach(q,{here:'tree',onPick:r=>{if(r.type!=='s'||!N.has(r.id))return false;q.value='';light([]);select(r.id,true);panel();return true},onResults:rs=>light(rs.filter(r=>r.type==='s').map(r=>r.id))});
else{q.oninput=()=>light(hits().map(n=>n.id));q.onkeydown=ev=>{if(ev.key==='Enter'){const h=hits();if(h.length)select(h[0].id,true)}}}
function below(){
  const ext=D.nodes.filter(n=>n.fam==='external');
  $('#below').innerHTML=`<div><h3>Results of other works that the proofs rely on (${ext.length})</h3><div class="chips">${ext.map(n=>chip(n.id,'')).join('')||'<span class="none">none</span>'}</div></div>`+
   `<div><h3>How this page is made</h3><p>Each statement lists what it uses with <code>\\uses</code> in the LaTeX sources, in its statement or in its proof. The build reads these lists, and the citations with a precise locator, at every update of the encyclopaedia. The same data give the proof tree on each <a href="../latex/">tag page</a>, the <a href="../depgraph/">dependency graph of each area</a>, and the <a href="../latex/graph.html">dependency graph of the areas</a>.</p></div>`;
}
let lastW=$('#map').getBoundingClientRect().width;new ResizeObserver(()=>{const w=$('#map').getBoundingClientRect().width;if(LY&&Math.abs(w-lastW)>40){lastW=w;fit(!S.focus);if(S.sel&&!S.focus)centre(S.sel)}}).observe($('#map'));
fromHash();below();
window.addEventListener('hashchange',fromHash);
</script>
<script src="../libraries/mathjax@3.2.2/es5/tex-svg.js" async></script>
</body></html>'''


MAIN = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proof trees of the main results · ModernMath</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#121417);--paper:light-dark(#f6f6f2,#1a1d21);--ink:light-dark(#141414,#ecebe6);--soft:light-dark(#4a4a48,#b9b8b2);--rule:light-dark(#d9d9d3,#33363b);--accent:light-dark(#1f3fb8,#7d97ff)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "STIX Two Text","STIX Two",Georgia,serif}
nav,button,.meta,.links,.size,.legend,table{font:500 14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}
nav{padding:12px max(4vw,16px) 0;display:flex;flex-wrap:wrap;gap:6px 18px}
a{color:var(--accent)}nav a,.links a{text-decoration:none}nav a:hover,.links a:hover{text-decoration:underline}
.page{max-width:1180px;margin:0 auto;padding:0 max(4vw,16px) 48px}
h1{font-size:clamp(26px,2.8vw,36px);line-height:1.12;margin:18px 0 8px;font-weight:600}
.intro{font:400 15px/1.55 system-ui,sans-serif;color:var(--soft);max-width:60em;margin:0 0 10px}
.legend{display:flex;flex-wrap:wrap;gap:4px 18px;color:var(--soft);font-weight:400;margin:0 0 18px}
.legend i{display:inline-block;width:1em;height:1em;border:1px solid #888;vertical-align:-.15em;margin-right:.35em}
.legend i.cited{background:#fff;border-style:dashed}.legend i.this{background:#fff;border:2px solid #2e4a6b}
.legend i.st-certified{background:#fff;border:2.5px solid #2e7d32}.legend i.st-published{background:#fff;border:2.5px solid #9ccc65}.legend i.st-preprint{background:#fff;border:2.5px solid #f57c00}
.toc{overflow-x:auto;margin:0 0 8px}
table{border-collapse:collapse;width:100%;font-weight:400}
th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--rule);vertical-align:top}
th{font-weight:600;color:var(--soft)}td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
.result{border-top:1px solid var(--rule);padding:26px 0 8px;scroll-margin-top:12px}
.result h2{font-size:24px;line-height:1.2;margin:0 0 4px;font-weight:600}
.meta{color:var(--soft);margin:0 0 4px;font-weight:400}
.links{display:flex;flex-wrap:wrap;gap:4px 16px;margin:0 0 10px}
.stmt{font-size:17px;line-height:1.6;max-width:52em;overflow-x:auto}.equation_label{display:none}
.size{color:var(--soft);font-weight:400;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:14px 0 8px}
.btn{min-height:34px;padding:4px 12px;border:1px solid var(--rule);border-radius:8px;background:var(--bg);color:var(--ink);cursor:pointer}
.btn:hover{border-color:var(--ink)}.btn:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.graph-wrap{overflow:auto;max-height:80vh;border:1px solid var(--rule);border-radius:6px;background:#fff;padding:.5em}
.graph-wrap svg{display:block;margin:auto;max-width:none;height:auto}.graph-wrap.fit svg{max-width:100%}
.graph-wrap svg a{text-decoration:none}
</style><script src="../../search/search.js" defer></script>
</head><body>
<nav><a href="../../">ModernMath</a><a href="../../latex/">LaTeX version</a><a href="../">Interactive proof tree</a><a href="../../latex/graph.html">Dependency graph of the areas</a><a href="../../privacy/">Privacy</a><form class="mm-search" action="../../search/" role="search" data-here="tree" style="margin-left:auto;width:min(20rem,100%)"><input type="search" placeholder="Search ModernMath (/)" aria-label="Search ModernMath"></form></nav>
<div class="page">
<h1>Proof trees of the main results</h1>
<p class="intro">The main results are the __COUNT__ theorems of the encyclopaedia that no other statement uses. Each tree shows what a theorem rests on across all areas. Arrows point from an input to what uses it. Solid lines show statement uses (S), dashed lines proof uses (P), double lines both (S+P), and dotted lines citations of other works. Each tree retains every visible direct input of the main result and hides other implied arrows. Click a box to open its tag page. This page is rebuilt at every update of the encyclopaedia.</p>
<p class="legend">__LEGEND__</p>
<div class="toc"><table><thead><tr><th>Main result</th><th>Page</th><th class="num">Results</th><th class="num">Definitions</th><th class="num">Cited</th></tr></thead><tbody>__ROWS__</tbody></table></div>
__BLOCKS__
</div>
<script>
window.MathJax={tex:{inlineMath:[['\\(','\\)']],displayMath:[['\\[','\\]']],processEnvironments:true},svg:{fontCache:'global'},options:{enableMenu:false}};
</script>
<script>{
// A wide tree scrolls sideways: start with the main result in view, at the bottom.
for(const w of document.querySelectorAll('.graph-wrap')){
  const n=[...w.querySelectorAll('g.node')].find(g=>{const t=g.querySelector('title');return t&&t.textContent===w.dataset.root});
  if(n){const r=n.getBoundingClientRect(),b=w.getBoundingClientRect();w.scrollLeft+=r.left+r.width/2-b.left-b.width/2;w.scrollTop=w.scrollHeight}}
for(const b of document.querySelectorAll('button.fit')){
  const w0=b.closest('.result').querySelector('.graph-wrap');if(w0.scrollWidth<=w0.clientWidth+2)b.hidden=true;
  b.onclick=()=>{
  const w=b.closest('.result').querySelector('.graph-wrap'),on=w.classList.toggle('fit');
  b.textContent=on?'Actual size':'Fit to width';b.setAttribute('aria-pressed',on)}}
}</script>
<script src="../../libraries/mathjax@3.2.2/es5/tex-svg.js" async></script>
</body></html>
'''
