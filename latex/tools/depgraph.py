#!/usr/bin/env python3
"""The dependency graph of each area, as an interactive page at /depgraph/<area>/.

Reads the LaTeX sources with site_map.read(), as the map on the front page and the
proof trees do, so the statements, numbers and \\uses lists are those of both sites,
and the flags of the results with status.py. For each area that holds pages it
writes depgraph/<area>/index.html, where <area> is the area's folder without its
number (as in the addresses of the MyST site), and depgraph/index.html lists them.
The page (template: depgraph.html, next to this file) draws three views with the
dagre layout: the pages of the area, one page, and the statements one statement rests on
or that rest on it.

The graph is cleaned before it is drawn:
  * a statement's own \\uses and those of its proof are kept apart;
  * links implied by other links are removed (site_map.reduce_edges, which keeps what
    reaches what even where the links form cycles), between statements and between
    pages; the graph can show them again;
  * dependencies on other areas are grouped by area.

Usage:
  python3 latex/tools/depgraph.py SITE [--vaults DIR]
      writes SITE/depgraph/; with --vaults, the folder where tools/obsidian/make_vaults.py
      wrote its vaults, also zips the vault of each area into its page's folder and the
      vault of the whole encyclopaedia into SITE/depgraph/, and links them from the
      pages.

The graph of each page is embedded in it, and that of each area in its introduction, in the
dropdown under the title that msc/tools/pages.py writes (with graph_url, embed_url, area_url
and area_embed_url from here) for myst/tools/site_map.py and latex/tools/postprocess.py.

The graph keeps its view in the address (#entry=<source file of a page> or
#s=<label>), so that pages and statements can link to their place in the graph;
with ?embed it shows only the graph and its bar, as in these dropdowns. The graph of a page is
then a simplified proof tree: the statements of the page and what they rest on, with the other
pages of the area that it uses in one box, which opens into them, and without the pages that use
it. A page without results shows its definitions there and in the full graph.
"""
import html
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))

import layout  # noqa: E402
import site_map  # noqa: E402

SITE_URL = layout.SITE
REPO_URL = "https://github.com/eulogica/modernmath"


def slug(part):
    return layout.unnumbered(part)


def area_code(part):
    return part[:2] + "-XX"   # as in tools/obsidian/make_vaults.py


def git_commit():
    out = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True)
    return out.stdout.strip() or "unknown"


def area_data(src, flags, tags, part, commit):
    """The data of the page of one area."""
    allst = {s["label"]: s for s in src["statements"]}
    entries = [e for e in src["entries"] if layout.part_of(e["file"]) == part
               and not layout.is_intro(e["file"])]
    sections = {e["n"] for e in entries}
    st = [s for s in src["statements"] if s["section"] in sections]
    labels = {s["label"] for s in st}
    lines = {}
    for e in entries:
        text = (ROOT / layout.tex_rel(e["file"])).read_text(encoding="utf-8").split("\n")
        for i, l in enumerate(text, 1):
            for lab in site_map.LABEL.findall(l):
                lines.setdefault(lab, i)
    # site_map.deps keeps proof-only uses. Recover overlaps from the complete,
    # alias-resolved proof lists, including separate proofs of the same result.
    proof_inputs = {}
    for proof in src.get("proofs", ()):
        proof_inputs.setdefault(proof["target"], set()).update(proof["uses"])
    raw, external, both = [], {}, []
    for s in st:
        d = src["deps"].get(s["label"], {"statement": [], "proof": []})
        shared = proof_inputs.get(s["label"], set()).intersection(d["statement"])
        for kind, us in (("s", d["statement"]), ("p", d["proof"])):
            for u in us:
                if u == s["label"]:
                    continue
                if u in labels:
                    raw.append((u, s["label"], kind))
                    if u in shared:
                        both.append([u, s["label"]])
                elif u in allst:
                    other = layout.part_of(allst[u]["file"])
                    external.setdefault(s["label"], []).append(dict(
                        label=u, area=layout.PART_TITLE.get(other, other), kind=kind,
                        both=u in shared,
                        num=allst[u]["num"], title=site_map.untex(allst[u]["title"]),
                        what=site_map.KIND_NAME.get(allst[u]["kind"], allst[u]["kind"]),
                        href="../../" + layout.myst_slug(allst[u]["file"])
                             + "#" + layout.myst_id(u)))
    kept = site_map.reduce_edges({(u, v) for u, v, _ in raw})
    kind_of = {}
    for u, v, k in raw:   # a link declared in a statement wins over the same in its proof
        if kind_of.get((u, v)) != "s":
            kind_of[(u, v)] = k
    users = {}
    for u, v, _ in raw:
        users.setdefault(u, set()).add(v)
    strong = ("theorem", "proposition", "corollary", "lemma", "definition")
    mains = {s["label"] for s in st if s["kind"] == "theorem"
             and not any(allst[w]["kind"] in strong for w in users.get(s["label"], ()))}
    entry_of = {s["label"]: s["section"] for s in st}
    ecount = {}
    for u, v, _ in raw:
        a, b = entry_of[u], entry_of[v]
        if a != b:
            ecount[(a, b)] = ecount.get((a, b), 0) + 1
    ekept = site_map.reduce_edges(set(ecount))
    blob = f"{REPO_URL}/blob/{commit}/"
    return dict(
        area=layout.PART_TITLE.get(part, part), code=area_code(part), slug=slug(part),
        commit=commit[:7],
        intro="../../" + layout.myst_slug(f"{part}/00-about"),
        entries=[dict(n=e["n"], page=e["page"], stem=e["file"], title=site_map.untex(e["title"]),
                      href="../../" + layout.myst_slug(e["file"]),
                      src=blob + layout.tex_rel(e["file"])) for e in entries],
        nodes=[dict(id=s["label"], kind=s["kind"], num=s["num"],
                    title=site_map.untex(s["title"]), entry=s["section"],
                    flag=flags.get(s["label"]), main=s["label"] in mains,
                    tag=tags.get(s["label"], ""),
                    href="../../" + layout.myst_slug(s["file"]) + "#" + layout.myst_id(s["label"]),
                    src=blob + layout.tex_rel(s["file"]) + f"#L{lines.get(s['label'], 1)}",
                    ext=external.get(s["label"], []))
               for s in st],
        edges=[[u, v, k] for u, v, k in sorted(raw)],
        both=sorted(both),  # retain the original three-field edge format
        reduced=[[u, v, kind_of[(u, v)]] for u, v in sorted(kept)],
        entryEdges=[[a, b, ecount[(a, b)]] for a, b in sorted(ekept)],
        entryEdgesAll=len(ecount),
    )


def has_graph(file):
    """Whether the entry with this source file is drawn in its area's graph (every entry
    is, except the introductions of the areas and the front matter)."""
    return not layout.is_intro(file) and file != layout.FRONT


def area_has_graph(part):
    """Whether an area has a graph: one that holds no entry yet, only its introduction,
    has none (main() writes no page for it), so nothing links to one."""
    return any(layout.part_of(stem) == part and has_graph(stem) for stem in layout.stems())


def graph_url(file, label=None, base=SITE_URL):
    """The address of the graph of the entry with this source file, opened at the
    statement `label`, or at the entry itself; `base` is the site's root, absolute or
    relative ("..", from the LaTeX site)."""
    where = f"#s={label}" if label else f"#entry={file}"
    return f"{area_url(layout.part_of(file), base)}{where}"


def embed_url(file, base=SITE_URL):
    """The address of the entry's graph, embedded (graph and bar only)."""
    return f"{area_embed_url(layout.part_of(file), base)}#entry={file}"


def area_url(part, base=SITE_URL):
    """The address of the graph of the area in this folder, opened at its entries."""
    return f"{base}/depgraph/{slug(part)}/"


def area_embed_url(part, base=SITE_URL):
    """The address of the area's graph, embedded (graph and bar only)."""
    return f"{area_url(part, base)}?embed"


INDEX = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dependency graphs of ModernMath</title>
<script src="../search/search.js" defer></script>
<style>
body {{ font: 15px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; max-width: 52rem; margin: 2rem auto; padding: 0 1rem; color: #24303b; }}
@media (prefers-color-scheme: dark) {{ body {{ background: #161a1f; color: #dde3e8; }} a {{ color: #7fa8ea; }} }}
table {{ border-collapse: collapse; width: 100%; }} td, th {{ padding: .3rem .5rem; border-bottom: 1px solid #d6dbe0; text-align: left; }}
td.n {{ text-align: right; }}
</style></head><body>
<p><a href="../">ModernMath</a> · <a href="../privacy/">Privacy</a></p>
<h1>Dependency graphs</h1>
<form class="mm-search" action="../search/" role="search" data-here="graph" style="max-width:28rem"><input type="search" placeholder="Search ModernMath (/)" aria-label="Search ModernMath"></form>
<p>One page for each area of ModernMath: the statements of the area and what each rests on,
read from the <code>uses</code> lists of the LaTeX sources and rebuilt on every change. Links
implied by other links are hidden by default. Selecting a statement restores its direct
links to all visible neighbours. Solid lines show statement uses (S), dashed lines proof
uses (P), and double lines both (S+P).{vault} The <a href="../atlas/">atlas</a> draws the statements of every
area on one map.</p>
<p>How often one area uses another is in the <a href="../latex/graph.html#area-dependencies">table
of all the links between the areas</a>, under the simplified <a href="../latex/graph.html">dependency
graph of the areas</a>.</p>
<p>Around a statement, the graph of its area shows both what it rests on and what rests on it,
within the area. The proof tree of a statement looks only down, but goes all the way: it is the
part of the dependency graph that lies below the statement, followed into every area, with the
results of other works that it and what it rests on cite with a precise locator. Each statement
links to its proof tree; the <a href="../proof-tree/">interactive proof tree</a> draws the
dependency graph of the whole encyclopaedia, with these cited results.</p>
<table><tr><th>Area</th><th>Pages</th><th>Statements</th><th>Links</th><th>After reduction</th><th>Obsidian vault</th></tr>
{rows}
</table>
<p>Built from commit <a href="{repo}/commit/{commit}">{short}</a>. The text of the pages is
under <a rel="license" href="{licence_url}">{licence}</a>, in the vaults too. The
vaults also contain the classes of MSC2020, © 2020 Mathematical Reviews and zbMATH, under
CC BY-NC-SA 4.0.</p>
</body></html>
"""


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    site = Path(argv[0]).resolve()
    vaults = Path(argv[argv.index("--vaults") + 1]) if "--vaults" in argv else None
    import status
    src = site_map.read(ROOT / "latex")
    flags = status.classify(src)
    tags = {}
    for line in (ROOT / "latex" / "tags").read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2:
            tags[parts[1]] = parts[0]
    commit = git_commit()
    template = (HERE / "depgraph.html").read_text(encoding="utf-8")
    out = site / "depgraph"
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    whole = None
    if vaults and (vaults / "ModernMath").is_dir():
        whole = shutil.make_archive(str(out / "ModernMath"), "zip", vaults, "ModernMath")
    for part, title, _ in layout.PARTS:
        data = area_data(src, flags, tags, part, commit)
        if not data["nodes"]:
            continue
        folder = out / data["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        name = f"ModernMath {data['code']}"
        data["vault"] = data["vaultAll"] = ""
        if vaults and (vaults / name).is_dir():
            shutil.make_archive(str(folder / name.replace(" ", "-")), "zip", vaults, name)
            data["vault"] = name.replace(" ", "-") + ".zip"
        if whole:
            data["vaultAll"] = "../ModernMath.zip"
        page = template.replace("%%TITLE%%", html.escape(f"Dependency graph: {data['area']}"))
        page = page.replace("%%DATA%%", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
        (folder / "index.html").write_text(page, encoding="utf-8", newline="\n")
        vault_cell = (f'<a href="{data["slug"]}/{data["vault"]}">{name}</a>' if data["vault"] else "")
        rows.append(f'<tr><td><a href="{data["slug"]}/">{html.escape(title)}</a></td>'
                    f'<td class="n">{len(data["entries"])}</td><td class="n">{len(data["nodes"])}</td>'
                    f'<td class="n">{len(data["edges"])}</td><td class="n">{len(data["reduced"])}</td>'
                    f'<td>{vault_cell}</td></tr>')
        print(f"{title}: {len(data['nodes'])} statements, {len(data['edges'])} links "
              f"({len(data['reduced'])} after reduction), {len(data['entries'])} pages")
    vault_note = (' The <a href="ModernMath.zip">Obsidian vault of the whole encyclopaedia</a> and '
                  'the vault of each area, written by <code>tools/obsidian/make_vaults.py</code>, '
                  'are rebuilt with them.') if whole else ""
    (out / "index.html").write_text(INDEX.format(rows="\n".join(rows), vault=vault_note, repo=REPO_URL,
                                                 commit=commit, short=commit[:7], licence=layout.LICENCE,
                                                 licence_url=layout.LICENCE_URL), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main(sys.argv[1:])
