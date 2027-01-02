#!/usr/bin/env python3
"""Turn the plasTeX output into the encyclopaedia website.

Adds, on top of plasTeX + plastexdepgraph:
  * a permanent-tag badge on every tagged page, section and statement, and in the heading
    of a page its label, as "Page 18A05.1" (name_pages());
  * one page per tag, tag/XXXX.html, or for a page tag/<code>+<keyword>.html
    (page_tags.py), to which its four-character tag and the tags it had before
    forward: the statement, what it uses and what uses it (in its statement or in
    its proof), its proof tree, and how to cite it. The proof tree of a definition
    or result draws everything it rests on, directly or through other statements,
    as declared with \\uses in the statements and their proofs, together with the
    results of other works that these statements and proofs cite with a precise
    locator;
  * tags.html, an index of all tags with a lookup box;
  * graph.html, the dependency graph of the areas (area_overview.py; SVG drawn by
    Graphviz at build time, so it needs no WebAssembly in the browser);
  * dep_graph_document.html, which leads to the interactive graphs, in the place of the graph
    of all the statements that plastexdepgraph writes there;
  * the menu of the site, the tree of ModernMath in four levels, as in the MyST version
    (menu.py);
  * above the title of every page, the path from the root of the tree of ModernMath to
    the subject of its primary MSC2020 code, and under the title a dropdown with its label,
    its codes, its dependency graph and the links to its place in the dependency graph of its area and
    in the atlas, and under the title of the introduction of an area that holds pages the
    same dropdown for the area (msc/tools/pages.py);
  * after every statement, the flag of a result and a dropdown with its dependencies and
    links, and then its proof, folded;
  * at the foot of every page a dropdown with the History of the page (after the line \\history),
    and one with the note on the formalisation of the page, its source files on GitHub
    (LaTeX and MyST twins), their history and the GitHub editor, its date, copies and
    licence, and the works it cites (page_foot());
  * on every page, and on that of every area and of its introduction, the page in the
    MyST version as the canonical address, with a link to it;
  * the few formulas that MathJax cannot typeset as plasTeX writes them, in a form that it
    can (mend_formulas());
  * extra navigation links and a small stylesheet;
  * the interactive proof tree of the whole encyclopaedia, written by
    proof_tree_page.py to proof-tree/index.html beside SITE_DIR (so at
    /proof-tree/ when SITE_DIR is the site's latex/ folder), and the proof
    trees of the main results at proof-tree/main/index.html.

Usage: python3 tools/postprocess.py SITE_DIR
"""
import concurrent.futures
import copy
import gc
import html
import json
import multiprocessing
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from bs4 import BeautifulSoup

import dates
import area_overview
import copies
import layout
import legacy_pages
import menu
import page_tags
import proof_tree_page
import site_map
import statement_sources
from result_citations import result_cites
import status as result_status
from proof_tree_page import by_id
import depgraph
import atlas

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "formal" / "tools"))
import formal  # noqa: E402  (formal/tools/formal.py: the links to formal proofs)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "msc" / "tools"))
import pages as msc_pages  # noqa: E402  (msc/tools/pages.py: the tree of ModernMath)

ROOT = Path(__file__).resolve().parent.parent
REPO = layout.REPO
BRANCH = "main"
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
TITLE = layout.TITLE
SITE = Path(sys.argv[1])
SKIP = {"dep_graph_document.html", "graph.html", "tags.html"}
KIND_ABBR = {"Definition": "Def.", "Theorem": "Thm.", "Proposition": "Prop.",
             "Corollary": "Cor.", "Lemma": "Lem.", "Remark": "Rem.",
             "Example": "Ex.", "Conjecture": "Conj.", "Figure": "Fig.", "Table": "Table"}
KIND_FILL = {"Definition": "#e8f0e3", "Theorem": "#f6e3d3",
             "Proposition": "#e4ebf4", "Corollary": "#efe6f2",
             "Lemma": "#e4ebf4", "Conjecture": "#f4f0d8"}

CSS = """
.msc-areas { columns: 3 16em; column-gap: 2em; padding-left: 1.2em; }
.msc-areas li { break-inside: avoid; }
.tag-badge{display:inline-block;margin-left:.6em;padding:0 .45em;border:1px solid #8a9bb0;
  border-radius:3px;font:600 .75em/1.6 ui-monospace,Menlo,Consolas,monospace;color:#2e4a6b;
  text-decoration:none;vertical-align:.15em;background:#f3f6fa}
.tag-badge:hover{background:#2e4a6b;color:#fff}
/* The tag of a page, longer than the others: small, on a line of its own under the title. */
h1>.tag-badge{display:table;margin:.7em 0 .2em;font-size:.4em;white-space:normal;overflow-wrap:anywhere}
.tag-page .context{color:#555;margin:.2em 0 1.2em}
.tag-page h2{font-size:1.05em;margin:1.6em 0 .4em}
.tag-page .cite-as{background:#f6f6f2;border-left:3px solid #b9b39a;padding:.6em .9em;font-size:.95em}
.tag-index{border-collapse:collapse;width:100%;font-size:.95em}
.tag-index th,.tag-index td{text-align:left;padding:.35em .6em;border-bottom:1px solid #e3e3e3;vertical-align:top}
.tag-index td:first-child{white-space:nowrap}
.tag-lookup{margin:1em 0 1.5em}
.tag-lookup input{font:1em ui-monospace,Menlo,Consolas,monospace;width:22em;max-width:100%;box-sizing:border-box;padding:.3em .4em}
.tag-lookup output{display:block;margin-top:.5em}
.page-tags td:first-child{white-space:normal;overflow-wrap:break-word}
.tag-lookup button{padding:.3em .8em}
.graph-wrap{overflow:auto;border:1px solid #e3e3e3;background:#fff;padding:.5em}
.graph-wrap svg{display:block;margin:auto;max-width:none;height:auto}
/* The graph of the areas shrinks to the width of the page while it can be read, then scrolls. */
.graph-wrap.areas svg{max-width:100%;min-width:60em}
.area-notice{background:#fdf6e3;border-left:4px solid #9a6700;padding:.6em .9em}
/* The table of all the links between the areas, under their graph. The padding keeps a link that
   takes the focus from under the row of headers. */
.area-links{overflow:auto;max-height:80vh;scroll-padding-top:5em;border:1px solid #e3e3e3}
.area-links table{border-collapse:collapse;width:100%;margin:0;font-size:.95em}
.area-links caption{text-align:left;padding:.5em .6em}
.area-links th,.area-links td{text-align:left;vertical-align:top;font-size:1em;font-weight:400;padding:.35em .6em;border-bottom:1px solid #e3e3e3}
.area-links thead th{position:sticky;top:0;background:#f6f6f2;font-weight:600}
.area-links thead th:nth-child(3),.area-links td:nth-child(3){text-align:right;font-variant-numeric:tabular-nums}
@media (max-width:480px){.area-links table{font-size:.85em}.area-links th,.area-links td{padding:.35em .3em}}
.graph-wrap:focus-visible,.area-links:focus-visible{outline:3px solid #2e4a6b;outline-offset:2px}
.graph-wrap.areas a:focus-visible,.area-links a:focus-visible{outline:2px solid #2e4a6b;outline-offset:2px}
@media print{.area-links{max-height:none;overflow:visible}}
div.content-wrapper.wide{max-width:100%}
.graph-legend span{display:inline-block;margin-right:1.2em}
.graph-legend i{display:inline-block;width:1em;height:1em;border:1px solid #888;vertical-align:-.15em;margin-right:.3em}
nav.toc ul.extra-nav{margin-top:1.2em;padding-top:.8em;border-top:1px solid rgba(0,0,0,.12)}
/* The menu (menu.py, menu.js): the tree of ModernMath in four levels, each indented under
   the one above, as in the menu of the MyST site. */
@media (min-width:1024px){nav.toc{max-width:none;width:20rem}}
nav.toc ul.mm-menu,nav.toc ul.mm-menu ul,nav.toc ul.extra-nav{font:400 .92rem/1.35 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.toc ul.mm-menu li{display:block;background:none}
.toc ul.mm-menu ul{min-width:0;margin-left:.8rem;border-left:1px solid #dfe3e9}
.toc ul.mm-menu ul[hidden]{display:none}
.toc ul.mm-menu .row{display:flex;align-items:flex-start;border-radius:4px}
.toc ul.mm-menu .row:hover{background:#e9edf2}
.toc ul.mm-menu .row a,.toc ul.mm-menu .row>span{display:block;flex:1 1 auto;min-width:0;max-width:none;
  padding:.36rem .3rem .36rem .7rem;font-size:inherit;color:#2b3644}
.toc ul.mm-menu .row a:hover{background:none}
.toc ul.mm-menu>li>.row a{font-weight:500}
.toc ul.mm-menu .empty>.row a{opacity:.6}
.toc ul.mm-menu a[aria-current]{color:#1f4e9c;font-weight:700}
.toc ul.mm-menu button{display:flex;flex:0 0 auto;align-items:flex-start;margin:0;padding:.36rem .5rem;
  border:0;background:none;color:#2b3644;font:inherit;text-align:left;cursor:pointer}
.toc ul.mm-menu button>span{flex:1 1 auto}
.toc ul.mm-menu button:only-child{flex:1 1 auto;padding-left:.7rem}
.toc ul.extra-nav a{font-size:inherit}
/* The arrow at the right of what opens: a line of the menu and every dropdown. */
.toc ul.mm-menu button::after,details.mm-fold>summary::after{content:"";flex:none;width:.45em;height:.45em;
  margin:.4em .25em 0 .6em;border:solid #7b8794;border-width:1.5px 1.5px 0 0;transform:rotate(45deg);transition:transform .15s}
.toc ul.mm-menu li.open>.row>button::after,details.mm-fold[open]>summary::after{transform:rotate(135deg)}
/* The dropdowns, as the theme of the MyST site draws them: a card whose heading is a bar,
   with the arrow at its right. No "overflow:hidden" here: MathJax 3 does not break a formula in
   a line of text, and the end of a long one would be cut off. It runs into the margin instead,
   and where the margin is narrow (below 1280 pixels) the text of the card scrolls sideways. */
details.mm-fold{margin:0 0 1.25rem;border-radius:6px;background:#f9fafb;
  box-shadow:0 1px 3px rgba(0,0,0,.12),0 1px 2px -1px rgba(0,0,0,.12)}
details.mm-fold>summary{display:flex;justify-content:space-between;align-items:flex-start;list-style:none;
  padding:.4rem .6rem .4rem .75rem;border-radius:6px;background:#eef3fb;color:#1f2933;cursor:pointer;
  font:500 1.1rem/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
details.mm-fold[open]>summary{border-radius:6px 6px 0 0}
details.mm-fold>summary::-webkit-details-marker{display:none}
details.mm-fold>summary:hover{background:#e6edf8}
details.mm-fold>.mm-body{display:flow-root;padding:.3rem .9rem .5rem}
@media screen and (max-width:1279.98px){details.mm-fold>.mm-body,details.proof_wrapper>.proof_content{overflow-x:auto}}
details.mm-fold>.mm-body>:first-child{margin-top:.4rem}
hr.mm-rule{margin:2.2rem 0 1.4rem;border:0;border-top:1px solid #dfe3e9}
.mm-page-foot{font-size:.95em}
.mm-page-foot h2{margin:1.2em 0 .4em;font-size:1.1em}
dl.mm-references{margin:0;font-size:.88em;line-height:1.45}
dl.mm-references dt{float:left;clear:left;min-width:2.6em;margin:0;color:#4a5560}
dl.mm-references dd{margin:0 0 .45em 3.2em}
dl.mm-references dd p{margin:0}
.source-links{font-size:.85em;color:#666;margin:.3em 0 1.2em}
.mm-page-foot .source-links{font-size:inherit;color:inherit;margin:0 0 .8em}
.source-links a{color:#2e4a6b}
.msc-path{font-size:.9em;color:#4a5560;margin:.3em 0 .2em}
.msc-path a{color:#2e4a6b}
.msc-path.mm-crumbs{font-size:.85em;margin:.2em 0 1em}
.msc-path.mm-crumbs a{text-decoration:none}
.msc-path.mm-crumbs a:hover{text-decoration:underline}
.tag-page .tree-note{font-size:.9em;color:#555;margin:.2em 0 .6em}
.tag-page .graph-wrap{max-height:80vh}
.graph-wrap svg a{text-decoration:none}
.dep-links{font-size:.85em;line-height:1.5;color:#4a5560;background:#f3f5f8;border-left:3px solid #a9b8c9;
  padding:.3em .8em;margin:.3em 0 1.2em}
.dep-links p{margin:.15em 0}.dep-links b{color:#2b3540;font-weight:600}
/* The box after a statement, as on the MyST site: the flag of a result shows, as a chip and
   the colour of the edge; the rest is folded, a plain line inside the box. */
.dep-links details.mm-fold{margin:.1em 0;border-radius:0;background:none;box-shadow:none}
.dep-links details.mm-fold>summary{padding:.1em 0;border-radius:0;background:none;color:#2b3540;font-size:1em;line-height:1.5}
.dep-links details.mm-fold>.mm-body{padding:.1em 0 .2em}
.dep-links.flag-certified{border-left-color:#2e7d32}
.dep-links.flag-published{border-left-color:#9ccc65}
.dep-links.flag-preprint{border-left-color:#f57c00}
.dep-links p.flag{margin:.15em 0 .25em}
.dep-links p.flag .status-badge{margin:0;font-size:.88em}
.dep-links p.flag a.status-badge,.dep-links p.flag a.status-badge:visited{text-decoration:none}
.dep-links p.flag .st-certified,.dep-links p.flag .st-certified:visited{color:#fff}
.dep-links p.flag .st-published,.dep-links p.flag .st-published:visited{color:#1b3a0e}
.dep-links p.flag .st-preprint,.dep-links p.flag .st-preprint:visited{color:#1f1300}
/* A proof, folded under its statement: the card of the MyST site, with a grey edge. */
details.proof_wrapper{border-left:4px solid #6b7280;border-radius:0}
details.proof_wrapper>summary.proof_heading{border-radius:0;font-size:1em;color:#098a4d;background:#f3f5f8}
details.proof_wrapper>summary.proof_heading:hover{background:#e9edf2}
details.proof_wrapper>.proof_content{padding:.3rem .9rem .5rem}
.fold-note{font-size:.85em;color:#4a5560;margin:.2em 0 1em}
.fold-note button.all-proofs,.fold-note button.all-links{font:inherit;color:inherit;background:none;
  border:1px solid #a9b8c9;border-radius:3px;padding:0 .5em;cursor:pointer}
details.links-area>summary{cursor:pointer;margin:.5em 0;font-weight:600;color:#2b3540}
details.links-area .links-count{font-weight:400;color:#4a5560;font-size:.9em}
@media (max-width:1023.98px){.table-scroll{overflow-x:auto}}
.moved-proof{font-size:.85em;color:#4a5560;border-left:3px solid #d5dbe3;padding:.1em .8em;margin:.4em 0 1em}
.moved-proof p{margin:.2em 0}
.lean-code pre{font-size:.85em;line-height:1.45;padding:.6em .8em;overflow:auto;max-height:36em;white-space:pre;border-radius:3px;margin:.3em 0 .6em}
details.lean-code-block .lean-decl{margin:.6em 0 .2em}
details.lean-long>summary{cursor:pointer;color:#2e4a6b;margin:.3em 0}
figure{margin:1.2em 0 1.4em}
figure img{display:block;margin:0 auto}
figure>.tag-badge{align-self:center;margin:.4em 0 0}
.enc-widget{margin:.4em 0 1.6em}
.dep-links button.all-proofs{font:inherit;color:inherit;background:none;border:1px solid #a9b8c9;
  border-radius:3px;padding:.05em .5em;cursor:pointer}
.graph-legend i.cited{background:#fff;border-style:dashed}
.graph-legend i.this{background:#fff;border:2px solid #2e4a6b}
header .site-mark{margin-left:auto;line-height:0}
header .site-mark img{display:block}
div.centered.emblems,.emblems{display:flex;flex-direction:row;flex-wrap:wrap;justify-content:center;align-items:center}
img.emblem{width:auto;height:auto;max-width:100%;max-height:200px;margin:.4em 1em;border-radius:4px}
.titlepage .author img{display:block;margin:.8em auto 0}
.titlepage img.mm-hero{display:block;width:100%;max-width:760px;height:auto;margin:.3em auto 1.4em;
  border-radius:10px;box-shadow:0 1px 2px rgba(1,44,104,.08),0 10px 28px -14px rgba(1,44,104,.35)}
.lean-badge{display:inline-block;padding:0 .45em;border-radius:3px;font-size:.92em;
  background:#e7f3e8;color:#1f5f24;border:1px solid #9cc9a0;white-space:nowrap}
.lean-badge.partial,.lean-badge.statement{background:#f4f8ee;color:#40602a;border-style:dashed}
.lean-badge.related{background:#f4f4f4;color:#555;border-color:#ccc}
.lean-flag{display:inline-block;padding:0 .4em;border-radius:3px;font-size:.8em;line-height:1.5;
  border:1px solid;white-space:nowrap;vertical-align:.08em}
.lean-flag.prov-mathlib{background:#eef3fb;color:#1f4a7a;border-color:#a9c1e0}
.lean-flag.prov-tauceti{background:#f4effb;color:#4a2f7a;border-color:#c6b4e2}
.lean-flag.prov-paperformalizer{background:#eef7f2;color:#1f5a3c;border-color:#a8d0ba}
.lean-flag.prov-modernmath{background:#fbf6ea;color:#6b4a0f;border-color:#dfc68a}
.lean-flag.review-done{background:#e7f3e8;color:#1f5f24;border-color:#9cc9a0}
.lean-flag.review-none{background:#fff3e6;color:#8a4b00;border-color:#efbf87}
.lean-flag[class*=upstream-]{background:#f4f6f8;color:#3c4a57;border-color:#c5ced8}
.lean-flag.upstream-accepted{background:#e7f3e8;color:#1f5f24;border-color:#9cc9a0}
a>.lean-flag{text-decoration:underline}
.native-table code,.formal-table code{font-size:.92em}
.native-table td:first-child{white-space:normal}
.native-table td:nth-child(3){font-size:.85em}
.native-table td:nth-child(3) code{font-size:inherit}
.native-table .lean-flag{white-space:normal}
.native-table td:nth-child(5){min-width:7em}
.native-table td:nth-child(6){min-width:8em}
.cert-table td:last-child{white-space:nowrap}
.dep-links code,.formal code{font-size:.92em}
.formal{border:1px solid #cfe3d1;border-left:3px solid #2e7d32;background:#fafdfa;padding:.5em .9em;
  margin:.6em 0 1em}
.formal p{margin:.35em 0}
.formal pre.lean{background:#f6f8f6;border:1px solid #e1e8e1;padding:.6em .8em;overflow:auto;
  font:.85em/1.45 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap}
.formal .credit,.formal .checked{font-size:.82em;color:#667}
.formal-table td:nth-child(3){white-space:nowrap}
.graph-legend i.lean{border:2px solid #2e7d32;background:#fff}
.graph-legend i.lean-partial{border:2px dashed #2e7d32;background:#fff}
.status-badge{display:inline-block;margin-left:.6em;padding:0 .5em;border-radius:3px;
  font:600 .76em/1.65 system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:.02em;
  vertical-align:.12em;white-space:nowrap}
.status-badge.st-certified{background:#2e7d32;color:#fff}
.status-badge.st-published{background:#9ccc65;color:#1b3a0e}
.status-badge.st-preprint{background:#f57c00;color:#1f1300}
.status-line{margin:.5em 0 .9em}.status-line .status-badge{margin-left:0;margin-right:.5em}
div[class$=_thmheading]>.status-badge,div[class$=_thmheading]>.tag-badge{align-self:flex-start;flex:none;white-space:nowrap;margin-top:.15em}
.graph-legend i.st-certified{border:2.5px solid #2e7d32;background:#fff}
.graph-legend i.st-published{border:2.5px solid #9ccc65;background:#fff}
.graph-legend i.st-preprint{border:2.5px solid #f57c00;background:#fff}
.status-table td:not(:first-child),.status-table th:not(:first-child){text-align:right}
/* The look of the MyST site, over plasTeX's theme-white.css: a white header with a
   hairline, navy titles and headings, a light sidebar, navy links that turn green on
   hover, green proof headings, and a Palatino-like serif for the text. */
body{font-family:"Palatino Linotype",Palatino,"Book Antiqua","TeX Gyre Pagella",Georgia,serif;color:#1f2933}
body>header{background:#fff;border-bottom:1px solid #e5e7eb;box-shadow:0 1px 3px rgba(1,44,104,.05)}
body>header #doc_title,body>header #doc_title a{color:#012c68;font:600 1.12rem/1 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;letter-spacing:.01em}
body>header #toc-toggle{fill:#012c68}
nav.toc{background:#f7f8fa;border-right:1px solid #e6e9ee}
nav.toc a,nav.toc a:visited{color:#2b3644}
nav.toc li.current>a,nav.toc li.current>a .toc_entry{color:#012c68}
nav.toc .toc_ref{color:#7b8794}
.main-text h1,.main-text h2,.main-text h3,.main-text h4,.titlepage h1{color:#012c68}
.main-text h1 .page-label{display:block;margin-bottom:.15em;color:#098a4d;letter-spacing:.02em;
  font:600 .5em/1.3 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.main-text a,.main-text a:visited{color:#1f4e9c}
.main-text a:hover{color:#098a4d}
[class*="_thmheading"]{color:#012c68}
.proof_heading{color:#098a4d}
"""

# Proof trees on tag pages.
ENV_RE = re.compile(r"\\begin\{(definition|theorem|proposition|corollary|lemma|conjecture|"
                    r"example|remark|proof)\}(.*?)\\end\{\1\}", re.S)
USES_RE = re.compile(r"\\uses\{([^}]*)\}")
PROVES_RE = re.compile(r"\\proves\{([^}]*)\}")
# Items with a tag that are not statements: no proof tree, no links after them.
# A "Page" is the \\section of a file, which readers know by its label (layout.page_labels()),
# and a "Section" is a \\subsection or a \\subsubsection of a page.
HEADINGS = {"Page", "Section"}
NOT_STATEMENTS = HEADINGS | {"Figure", "Table", "Equation", "Item"}
TREE_SKIP = NOT_STATEMENTS | {"Remark", "Example"}
LONGEST_LIST = 12  # longer lists of links after a statement end with a link to its tag page
MAX_TREE = 120
DRAW_LIMIT = 30 * 60  # seconds that Graphviz gets for one drawing (draw)
MOST_PROCESSES = 8  # at once (in_parallel); a runner of GitHub has four processors


def read_tags():
    pairs = []
    for line in (ROOT / "tags").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            tag, label = line.split()
            pairs.append((tag, label))
    return pairs


# What plasTeX writes in a formula and MathJax does not typeset (mend_formulas).
GROUP_LINE = re.compile(r"\\(?:begin|end)\s*\{bgroup\}")
QEDHERE = re.compile(r"\\qedhere(?![A-Za-z])")
TEXT_IN_FORMULA = re.compile(r"\\text\s*\{((?:[^{}]|\{[^{}]*\})*)\}")
QUAD = re.compile(r"\\(q?quad)(?![A-Za-z])\s*")
UPRIGHT = re.compile(r"\\textup\s*\{([^{}]*)\}")


def mend_text(m):
    """MathJax shows a command inside \\text{...} as it is written. Put the spaces \\quad and
    \\qquad beside the text, and leave out \\textup, since MathJax sets the text upright."""
    words = UPRIGHT.sub(r"\1", m.group(1))
    pieces = QUAD.split(words) if "$" not in words and "\\(" not in words else [words]
    if len(pieces) == 1:
        return m.group(0) if words == m.group(1) else f"\\text{{{words}}}"
    # The odd pieces are the names of the spaces. The braces keep the whole one argument.
    return "{" + "".join(f"\\{piece} " if i % 2 else f"\\text{{{piece}}}" if piece else ""
                         for i, piece in enumerate(pieces)) + "}"


def mend_formulas(page):
    """The HTML of a page as plasTeX wrote it, with the formulas in a form that MathJax
    typesets. The sources are right: the PDF and the MyST version show these formulas well.
      * plasTeX writes the second line of some \\substack, as of one in an array, as an
        environment "bgroup", and MathJax shows an error message in place of the formula.
      * \\qedhere places the end mark of a proof in the PDF; MathJax shows its name in red.
      * Commands inside \\text{...}: see mend_text().
    check_site.py stops the build at a formula with another name that MathJax does not know."""
    return TEXT_IN_FORMULA.sub(mend_text, QEDHERE.sub("", GROUP_LINE.sub("", page)))


def load_pages():
    pages = {}
    for path in sorted(SITE.glob("*.html")):
        if path.name not in SKIP:
            pages[path.name] = BeautifulSoup(mend_formulas(path.read_text(encoding="utf-8")), "html.parser")
    return pages


def pdf_numbers():
    """The numbers that the PDF gives to labels, from modernmath.aux (build.sh runs
    pdflatex before plasTeX)."""
    aux = ROOT / "modernmath.aux"
    if not aux.exists():
        return {}
    return dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux.read_text(encoding="utf-8", errors="replace")))


NUMBERS = pdf_numbers()
THEOREM_ENVS = ("definition", "theorem", "lemma", "proposition", "corollary", "conjecture",
                "example", "remark")
LIST_RE = re.compile(r"\\(begin|end)\{(enumerate|itemize)\}|\\item(?![A-Za-z])")


def labelled_items():
    """For each \\label on an \\item of a statement's list: (the statement's label, the
    position of the list among the statement's lists, the position of the item in it)."""
    env = re.compile(r"\\begin\{(%s)\*?\}" % "|".join(THEOREM_ENVS))
    out = {}
    for f in sorted((ROOT / "entries").rglob("*.tex")):
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r"\\item(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}", text):
            begin = None
            for b in env.finditer(text, 0, m.start()):
                begin = b
            if not begin or f"\\end{{{begin.group(1)}}}" in text[begin.end():m.start()]:
                continue
            own = LABEL_RE.search(text, begin.end(), m.start())
            if not own:
                continue
            stack, lists = [], 0
            for t in LIST_RE.finditer(text, begin.end(), m.start() + len("\\item")):
                if t.group(1) == "begin":
                    stack.append([lists, 0])
                    lists += 1
                elif t.group(1) == "end":
                    stack.pop()
                elif stack:
                    stack[-1][1] += 1
            if stack:
                out[m.group(1)] = (own.group(1), stack[-1][0], stack[-1][1])
    return out


ITEMS = labelled_items()


def anchor_equations_and_items(pages):
    """plasTeX numbers equations in its own way, not as the PDF does: it writes its number
    beside an equation environment, and none on an align. It gives an anchor to the first
    label of a display only, and none to a labelled \\item. Show on each labelled equation
    its number in the PDF, give references to equations and items that number, and give
    every label an anchor."""
    for soup in pages.values():
        ids = by_id(soup)
        for span in soup.select("div.equation .equation_label") if NUMBERS else ():
            number = NUMBERS.get(span.find_parent("div", class_="equation").get("id"))
            if number:
                span.string = number
            else:  # no label: the number in the PDF is not known, and nothing refers to it
                span.decompose()
        for div in soup.find_all("div", class_="displaymath"):
            labels = [l for s in div.find_all(string=True) for l in LABEL_RE.findall(s)]
            for s in list(div.find_all(string=True)):
                new = LABEL_RE.sub(lambda m: (f"\\tag{{{NUMBERS[m.group(1)]}}}" if m.group(1) in NUMBERS else "")
                                   + m.group(0), str(s))
                if new != str(s):
                    s.replace_with(new)
            for l in labels:
                if l != div.get("id") and l not in ids:
                    a = ids[l] = soup.new_tag("span", id=l)
                    a["class"] = ["eq-anchor"]
                    div.insert_before(a)
        for label, (owner, k, n) in ITEMS.items():
            el = ids.get(owner)
            if el is None or label in ids:
                continue
            lists = [x for x in el.find_all(["ol", "ul"]) if "uses" not in (x.get("class") or [])]
            lis = lists[k].find_all("li", recursive=False) if k < len(lists) else []
            if 0 < n <= len(lis):
                lis[n - 1]["id"] = label
                ids[label] = lis[n - 1]
        for a in soup.find_all("a", href=True):
            frag_ = a["href"].split("#", 1)[1] if "#" in a["href"] else ""
            if frag_.startswith(("eq:", "item:")) and frag_ in NUMBERS:
                n = NUMBERS[frag_]
                a.string = f"({n})" if "eqref" in (a.get("class") or []) else n


# The heading of a page, "18A05.1 Categories, ...", or of a section, "18A05.1.2 Functors".
HEADING = re.compile(rf"({layout.PAGE_LABEL})((?:\.\d+)*)\s+(.*)")


def name_pages(pages):
    """Write the label of each page in its heading as readers name it: "Page 18A05.1", then
    the title. (After describe(), which reads the headings as plasTeX writes them.)"""
    for soup in pages.values():
        for h in soup.select(".main-text h1[id]"):
            first = next((s for s in h.find_all(string=True) if s.strip()), None)
            m = first and re.match(rf"\s*({layout.PAGE_LABEL})(?=\s|$)", first)
            if m:
                rest = str(first)[m.end():]
                first.replace_with(rest if rest[:1].isspace() else " " + rest)
                label = soup.new_tag("span")
                label["class"] = ["page-label"]
                label.string = f"Page {m.group(1)}"
                h.insert(0, label)


def describe(el):
    """(kind, number, title) of a statement block, a figure, the heading of a page or of a
    section of one, an equation or an item of a list."""
    classes = el.get("class") or []
    if el.name == "li":
        return "Item", NUMBERS.get(el["id"], ""), ""
    if {"displaymath", "equation", "eq-anchor"} & set(classes):  # plasTeX: \[...\], equation
        return "Equation", NUMBERS.get(el["id"], ""), ""
    if el.name == "figure" or "table" in classes:
        ref = el.find("span", class_="caption_ref")
        return "Figure" if el.name == "figure" else "Table", ref.get_text(strip=True) if ref else "", ""
    classes = " ".join(el.get("class", []))
    if "_thmwrapper" in classes:
        def part(suffix):
            span = el.find("span", class_=lambda c: c and c.endswith(suffix))
            return " ".join(span.get_text(" ").split()) if span else ""
        title = re.sub(r"\s*\[\s*\d+(\s*,\s*\d+)*\s*\]", "", part("_thmtitle")).strip()
        title = re.sub(r"\s+([,;.:])", r"\1", title)
        return part("_thmcaption"), part("_thmlabel"), title
    text = " ".join(el.get_text(" ").split())
    m = HEADING.match(text)
    if not m:
        return "Section", "", text
    return "Section" if m.group(2) else "Page", m.group(1) + m.group(2), m.group(3)


def uses_of(el):
    ul = el.find("ul", class_="uses")
    if not ul:
        return []
    return [a["href"].split("#", 1)[1] for a in ul.find_all("a", href=True) if "#" in a["href"]]


def prefix_relative(soup, prefix):
    for tag, attr in (("a", "href"), ("link", "href"), ("script", "src"), ("img", "src"),
                      ("use", "xlink:href")):
        for node in soup.find_all(tag):
            v = node.get(attr)
            if v and not re.match(r"^(https?:|mailto:|#|/|data:)", v):
                node[attr] = prefix + v


def tag_page_title(it, name, entry):
    """The browser-tab title of a tag page, which search results show: the statement by its
    name, as in "Topological group (Definition in Topological groups, tag 7002)", or by its
    kind when it has none. None for an equation, an item, a figure or a table."""
    if it["kind"] in HEADINGS:
        return f'{it["title"]} (tag {it["tag"]})'
    if it["kind"] in NOT_STATEMENTS:
        return None
    where = f' in {entry}' if entry else ""
    return (f'{name} ({it["kind"]}{where}, tag {it["tag"]})' if name
            else f'{it["kind"]}{where} (tag {it["tag"]})')


def set_main(soup, nodes, doc_title, tab=None):
    """Put nodes in the main text of a page made from another, and give it its title in the
    browser tab: tab followed by the site's name, or the site's name and doc_title."""
    main = soup.find("div", class_="main-text")
    main.clear()
    for n in nodes:
        main.append(n)
    if soup.title:
        soup.title.string = site_map.untex(f"{tab} · {TITLE}" if tab else f"{TITLE}: {doc_title}")
    # The menu stays open at the entry of the page this one is made from (a tag page), which
    # is not the page shown; a page made from the front page is at no entry.
    for ul in soup.select("nav.toc ul.mm-menu[data-current]"):
        front = ul["data-current"] == "index.html"
        for a in ul.select("[aria-current]"):
            if front:
                del a["aria-current"]
            else:
                a["aria-current"] = "true"
        if front:
            del ul["data-current"]
    pun = soup.find("nav", class_="prev_up_next")
    if pun:
        pun.decompose()


def frame_of(page):
    """A copy of a page without its text. The pages made from it, such as those of the tags of
    its items, start from a copy of this frame: a copy of the whole page for each of them, whose
    text set_main() drops, took a quarter of the build."""
    frame = copy.deepcopy(page)
    frame.find("div", class_="main-text").clear()
    return frame


JOBS = []  # what the processes of in_parallel() do


def run_job(i):
    return JOBS[i]()


def in_parallel(jobs):
    """What each of the jobs, functions without arguments, returns. They run in one process for
    each processor, forked from this one, so that they have the pages without reading them again.
    What a job changes is lost with its process: it writes files, or returns what is wanted.
    An error in a job, as of draw(), ends the build here. Without fork (on Windows), the jobs run
    one after the other."""
    if "fork" not in multiprocessing.get_all_start_methods():
        return [job() for job in jobs]
    JOBS[:] = jobs
    gc.collect()
    gc.freeze()  # the processes leave alone, and so share, the memory that is in use now
    try:
        processors = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count()
        with concurrent.futures.ProcessPoolExecutor(
                min(processors, MOST_PROCESSES), multiprocessing.get_context("fork")) as pool:
            return list(pool.map(run_job, range(len(jobs))))
    finally:
        gc.unfreeze()
        JOBS.clear()


# How the formalised statements look in the drawn trees and graphs (set in main()).
LEAN = {}  # label -> "yes" or "partial"
LEAN_STYLE = {"yes": ', penwidth=2, color="#2e7d32"',
              "partial": ', penwidth=1.8, color="#2e7d32", style="filled,dashed"'}
MATCH_HELP = {
    "same": "the declaration states this result, up to notation and the usual translation of definitions",
    "general": "the declaration proves a more general result, which gives this one at once",
    "partial": "the declaration proves part of the result, or a special case; the note says which",
    "definition": "the declaration defines this notion; the note says where conventions differ",
    "statement": "the result is stated in Lean, but its proof is not finished",
    "related": "a declaration on the same subject that does not formalise the statement",
}
LEAN_LEGEND = ('<span><i class="lean"></i>Formalised in Lean</span>'
               '<span><i class="lean-partial"></i>Partly formalised</span>')
# The flags of the results (status.py): certified, published, only in preprints.
STATUS = {}  # label -> "certified", "published", "preprint" or None
STATUS_LEGEND = "".join(f'<span><i class="st-{k}"></i>{result_status.LONG[k]}</span>'
                        for k in result_status.ORDER)


def node_style(label):
    """The outline of a statement in the drawn trees: the flag of a result, and for a
    definition whether it is formalised."""
    st = STATUS.get(label)
    if st:
        return f', penwidth=2.4, color="{result_status.COLOR[st]}"'
    return LEAN_STYLE.get(LEAN.get(label), "")


def status_badge(soup, label):
    st = STATUS.get(label)
    if not st:
        return None
    b = soup.new_tag("span", title=result_status.LONG[st] + ": " + result_status.HELP[st])
    b["class"] = ["status-badge", f"st-{st}"]
    b.string = result_status.NAME[st]
    return b


def frag(markup):
    return list(BeautifulSoup(markup, "html.parser").contents)


def breakable(text, after):
    """text, escaped for HTML, with a line break allowed after each of the characters `after`
    (such as "." and "_" in a Lean name, "/" in a path) and nowhere else, so that a long name
    wraps at its parts. (html.escape writes none of ".", "_" and "/".) It is <wbr/> and not <wbr>,
    since Beautiful Soup keeps a list of every <wbr> and reads all of it at each end tag: the page
    of the formalisations has 49,000 of them, and took minutes."""
    return re.sub(f"([{re.escape(after)}])", r"\1<wbr/>", html.escape(text))


def scroll_box(table):
    """A wide table in a box of its own, which on a screen without the side menu (narrower
    than 1024 pixels) scrolls sideways by itself instead of moving the whole page (.table-scroll)."""
    return f'<div class="table-scroll">{table}</div>'


def add_chrome(soup, depth):
    p = "../" * depth
    head = soup.head
    if not head.find("link", href=f"{p}styles/encyclopaedia.css"):
        head.append(soup.new_tag("link", rel="stylesheet", href=f"{p}styles/encyclopaedia.css"))
    # The icon of ModernMath (images/modernmath/icon.svg, its logo on a white tile, copied
    # by main()): the favicon, and a link to the front page at the right of the header.
    mark = f"{p}images/modernmath/icon.svg"
    if not head.find("link", rel="icon"):
        head.append(soup.new_tag("link", rel="icon", type="image/svg+xml", href=mark))
    header = soup.find("header")
    if header and not header.find("a", class_="site-mark"):
        header.append(frag(f'<a class="site-mark" href="{p}index.html" title="ModernMath">'
                           f'<img src="{mark}" alt="ModernMath" width="32" height="32"/></a>')[0])
    # The search of ModernMath (latex/tools/search.py writes /search/ beside latex/): a box
    # at the top of the navigation; without the script, the box sends its query to /search/.
    search = f"{p}../search/search.js"
    if not head.find("script", src=search):
        head.append(soup.new_tag("script", src=search, defer=""))
    toc = soup.find("nav", class_="toc")
    form = toc.find("form", class_="mm-search") if toc else None
    if form is not None:
        form["action"] = f"{p}../search/"   # prefix_relative() leaves forms alone
    elif toc:
        toc.insert(0, frag(f'<form class="mm-search" action="{p}../search/" role="search" '
                           'style="margin:.4em .6em .8em">'
                           '<input type="search" placeholder="Search ModernMath (/)" '
                           'aria-label="Search ModernMath"/></form>')[0])
    if toc and not toc.find("ul", class_="extra-nav"):
        for a in toc.find_all("a", href=re.compile(r"dep_graph_document\.html$")):
            a.parent.decompose() if a.parent.name == "li" else a.decompose()
        extra = BeautifulSoup(
            f'<ul class="sub-toc-0 extra-nav">'
            f'<li><a href="{layout.SITE}/depgraph/"><span class="toc_entry">Dependency graphs by area</span></a></li>'
            f'<li><a href="{layout.SITE}/atlas/"><span class="toc_entry">Atlas</span></a></li>'
            f'<li><a href="{p}graph.html"><span class="toc_entry">Dependency graph of the areas</span></a></li>'
            f'<li><a href="{p}dep_graph_document.html"><span class="toc_entry">Interactive graphs</span></a></li>'
            f'<li><a href="{p}tags.html"><span class="toc_entry">All tags</span></a></li>'
            f'<li><a href="{p}status.html"><span class="toc_entry">Flags of the results</span></a></li>'
            f'<li><a href="{p}formalisation.html"><span class="toc_entry">Formalisation</span></a></li>'
            f'<li><a href="{p}{layout.PDF}"><span class="toc_entry">PDF version</span></a></li>'
            f'<li><a href="{layout.SITE}/"><span class="toc_entry">MyST version</span></a></li>'
            f'<li><a href="{layout.SITE}/privacy/"><span class="toc_entry">Privacy</span></a></li>'
            f'<li><a href="{REPO}"><span class="toc_entry">Source on GitHub</span></a></li>'
            f'<li><a href="{REPO}/blob/{BRANCH}/CONTRIBUTING.md"><span class="toc_entry">How to contribute</span></a></li>'
            f'</ul>', "html.parser")
        toc.append(extra)


def source_locations():
    """Map every LaTeX label to (path in the repository, line number)."""
    locs = {}
    for stem in layout.stems(ROOT):
        path = ROOT / "entries" / f"{stem}.tex"
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in LABEL_RE.finditer(line):
                locs[m.group(1)] = (layout.tex_rel(stem), i)
    return locs


def file_links(path, line=None):
    anchor = f"#L{line}" if line else ""
    return (f'<a href="{REPO}/blob/{BRANCH}/{path}{anchor}">{html.escape(path)}</a> '
            f'(<a href="{REPO}/commits/{BRANCH}/{path}">history</a>, '
            f'<a href="{REPO}/edit/{BRANCH}/{path}">edit</a>)')


NOTE = "\n% formalisation-note\n"  # before the note on the formalisation, at the end of an entry
HISTORY = "\n\\history\n"            # before the History of an entry, which that note follows


def end_of_page(stem, main_text, text, what):
    """The elements that end a page, from the paragraph that begins with the first words of
    text: the source of what an entry has after one of its marks. Stop when no paragraph does."""
    source = [p for p in re.split(r"\n\s*\n", re.sub(r"(?<!\\)%.*", "", text)) if p.strip()]
    start = re.sub(r"\\(?:textbf|emph)\{([^{}]*)\}", r"\1", source[0].strip()) if source else ""

    def words(s):
        return re.findall(r"[a-z]+", s.lower())
    first = words(re.split(r"[\\$~]", start)[0])[:6]   # those before any TeX
    found = main_text.find_all(True, recursive=False)
    for i in range(len(found) - 1, -1, -1):
        if first and found[i].name == "p" and words(found[i].get_text(" "))[:len(first)] == first:
            return found[i:]
    sys.exit(f"{stem}: {what} is not at the end of its page")


def formalisation_note(stem, main_text):
    """What ends an entry after the line `% formalisation-note` (paragraphs, and in the
    introduction of an area the list of msc/tools/mathlib.py), on its page; [] for an entry
    without one. The line is a comment, which plasTeX drops."""
    _, mark, text = (ROOT / "entries" / f"{stem}.tex").read_text(encoding="utf-8").partition(NOTE)
    return end_of_page(stem, main_text, text, "the note after '% formalisation-note'") if mark else []


def history(stem, main_text):
    """The paragraphs of the History of an entry, which follow the line `\\history`, on its
    page, once the note on the formalisation is out of it; [] for an entry without one."""
    text = (ROOT / "entries" / f"{stem}.tex").read_text(encoding="utf-8").partition(NOTE)[0]
    if HISTORY not in text:
        return []
    word = next((b for b in reversed(main_text.select("p > b, p > strong"))
                 if b.get_text().strip() == "History."), None)
    if word is None:
        sys.exit(f"{stem}: the word that \\history prints is not on its page")
    first = word.parent
    word.extract()   # the title of the dropdown says it
    rest = first.find_next_siblings()
    if first.get_text().strip():
        return [first] + rest
    first.extract()  # the word stood in a paragraph of its own
    return rest


def cited_works(main_text, works):
    """The Bibliography of a page: the works that it cites, in the order of their numbers, each
    as the bibliography gives it. works: key -> (its place in the bibliography, its address
    there, its number, its text)."""
    keys = {a["href"].split("#", 1)[1] for a in main_text.select("span.cite a[href*='#']")}
    rows = "".join(f'<dt><a href="{html.escape(href)}">{number}</a></dt><dd>{text}</dd>'
                   for _, href, number, text in sorted(works[k] for k in keys if k in works))
    return f'<h2>Bibliography</h2><dl class="mm-references">{rows}</dl>' if rows else ""


def page_foot(stem, main_text, works, changed):
    """The dropdowns at the foot of the page of a source file, with the content, the order and
    the words of those that myst/tools/source_links.py writes in the MyST version: first the
    History of the entry; then "References", with the note on the formalisation, the source, the
    date, the copies for programs, the licence, and the Bibliography."""
    tex, twin = layout.tex_rel(stem), layout.myst_rel(stem)
    bibliography = cited_works(main_text, works)  # of the whole page, with its note and its History
    note = [p.extract() for p in formalisation_note(stem, main_text)]
    past = [p.extract() for p in history(stem, main_text)]
    rows = [f'<p class="source-links"><em>Source of this page:</em> {file_links(tex)}'
            + (f" and {file_links(twin)}" if (ROOT.parent / twin).exists() else "")
            + f'. To propose a change, see <a href="{REPO}/blob/{BRANCH}/CONTRIBUTING.md">how to '
              'contribute</a>.</p>']
    if stem != layout.FRONT:
        if twin in changed:
            rows.append(f"<p><em>Last changed:</em> {dates.written(changed[twin])}.</p>")
        rows.append(f'<p><em>For programs:</em> <a href="/{layout.markdown_rel(stem)}">this page as '
                    'Markdown</a>, and <a href="/guide/#sec-copies-for-programs">the data of all '
                    'statements</a>.</p>')
    rows.append('<p><em>Licence of the text and the figures:</em> '
                f'<a rel="license" href="{layout.LICENCE_URL}">{layout.LICENCE}</a>. '
                '<a href="/guide/#sec-licence">How to reuse them</a>.</p>')
    rows.append(bibliography)
    main_text.append(frag('<hr class="mm-rule"/>')[0])
    if past:
        fold = frag('<details class="mm-foot mm-fold"><summary>History</summary>'
                    '<div class="mm-body mm-history"></div></details>')[0]
        for p in past:
            fold.div.append(p)
        main_text.append(fold)
    foot = frag('<details class="mm-foot mm-fold">'
                f'<summary>References</summary><div class="mm-body mm-page-foot">{"".join(rows)}</div>'
                '</details>')[0]
    for p in reversed(note):
        foot.div.insert(0, p)
    main_text.append(foot)


def draw(dot, what, limit=DRAW_LIMIT):
    """What Graphviz makes of the graph `dot`: the finished process, with the SVG in its
    `stdout`. A drawing that is not ready after `limit` seconds ends the build with a message
    that names it. A drawing that takes more than ten seconds is reported in the log."""
    start = time.monotonic()
    try:
        drawn = subprocess.run(["dot", "-Tsvg"], input=dot, capture_output=True, text=True, encoding="utf-8",
                               timeout=limit)
    except subprocess.TimeoutExpired:
        sys.exit(f"error: Graphviz had not finished {what} after {limit} seconds")
    seconds = time.monotonic() - start
    if seconds > 10:
        print(f"Graphviz drew {what} in {seconds:.0f} seconds", flush=True)
    return drawn


def skip_optional_arg(body):
    """The body of an environment without its optional [title], which may nest brackets."""
    s = body.lstrip()
    if not s.startswith("["):
        return body
    depth = 0
    for i, ch in enumerate(s):
        depth += ch == "["
        depth -= ch == "]"
        if depth == 0:
            return s[i + 1:]
    return body


def source_dependencies(aliases=None):
    """For each statement label: the labels its statement and its proof declare with
    \\uses, and the results of other works that they rely on (\\source, and none of the lines
    that say where the literature has the statement, such as \\origin); quoted says that its
    statement gives where it is from (\\origin or \\earliest)."""
    aliases = aliases or {}
    deps = {}
    for path in [ROOT / "entries" / f"{stem}.tex" for stem in layout.stems(ROOT)]:
        last = None
        source = re.sub(r"(?<!\\)%.*", "", path.read_text(encoding="utf-8"))
        for m in ENV_RE.finditer(source):
            env, body = m.group(1), m.group(2)
            if env != "proof":
                lab = LABEL_RE.search(body)
                if not lab:
                    continue
                last = target = lab.group(1)
                where, text = "statement", skip_optional_arg(body)
            else:
                pv = PROVES_RE.search(body)
                target = pv.group(1).strip() if pv else last
                if target is None:
                    continue
                where, text = "proof", body
            target = aliases.get(target, target)
            d = deps.setdefault(target, {"statement": [], "proof": [], "cites": [], "quoted": False})
            d["quoted"] |= bool(site_map.QUOTED.search(text))
            text = site_map.without_literature(text, statement_sources.ROWS)
            for u in USES_RE.findall(text):
                for x in u.split(","):
                    x = aliases.get(x.strip(), x.strip())
                    if x and x != target and x not in d[where]:
                        d[where].append(x)
            for c in result_cites(text):
                if c not in d["cites"]:
                    d["cites"].append(c)
    return deps


def bibliography_links(pages):
    """Citation key -> (href of its bibliography entry, its number)."""
    out = {}
    for soup in pages.values():
        for span in soup.find_all("span", class_="cite"):
            for a in span.find_all("a", href=True):
                if "#" in a["href"]:
                    out.setdefault(a["href"].split("#", 1)[1], (a["href"], a.get_text(strip=True)))
    return out


def dot_text(s):
    """A statement title as plain text for a Graphviz label."""
    s = re.sub(r"\\[()\[\]]", "", s)
    s = re.sub(r"\\(?:mathcal|mathrm|mathbb|operatorname|mathfrak|textup|emph)\s*\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\([A-Za-z]+)", r"\1", s).replace("{", "").replace("}", "")
    words, lines, cur = s.split(), [], ""
    for w in words:
        if cur and len(cur) + len(w) > 24:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return "\\n".join(x.replace("\\", "").replace('"', "'") for x in lines)


def transitive_reduction(edges):
    """The edges (u, v) of a graph through which v is not reached from u another way."""
    # Sets of nodes are the bits of numbers here. The graph of the formalisations has 400,000
    # edges, and a search through sets of names for each of them took minutes.
    names = list(dict.fromkeys(x for e in edges for x in e))
    place = {x: i for i, x in enumerate(names)}
    after = [0] * len(names)
    for u, v in edges:
        if u != v:
            after[place[u]] |= 1 << place[v]

    def members(bits):
        while bits:
            low = bits & -bits
            yield low.bit_length() - 1
            bits ^= low

    def another_way(u, v):
        """Whether a way from u to v begins with another edge and does not come back to u."""
        seen = 1 << u
        ahead = after[u] & ~(1 << v)
        while ahead:
            seen |= ahead
            further = 0
            for x in members(ahead):
                further |= after[x]
            if further >> v & 1:
                return True
            ahead = further & ~seen
        return False

    # Most edges are the sum of two others, and only the rest need a search.
    two_steps = [0] * len(names)
    for u in range(len(names)):
        for w in members(after[u]):
            two_steps[u] |= after[w]
    return {(a, b) for a, b in edges if not two_steps[place[a]] >> place[b] & 1
            and not another_way(place[a], place[b])}


def use_role(u, item):
    """The statement (S) and proof (P) declarations for one direct dependency."""
    if u not in item.get("uses_proof", ()):
        return "S"
    return "S+P" if u in item.get("uses", ()) else "P"


def proof_tree_svg(root, items, uses, cites, bib, name_of, tag_prefix="", bib_prefix="../"):
    """SVG of what the statement `root` rests on, or None if it rests on nothing. Its boxes
    link to tag_prefix + "XXXX.html" and to bib_prefix + the bibliography entry; the
    defaults suit the tag pages."""
    seen, stack = set(), [root]
    while stack:
        for u in uses.get(stack.pop(), ()):
            if u in items and u != root and u not in seen and items[u]["kind"] not in TREE_SKIP:
                seen.add(u)
                stack.append(u)
    if len(seen) > MAX_TREE:
        return None
    nodes = [root] + sorted(seen, key=lambda l: items[l]["place"])
    cited = []
    for v in nodes:
        for key, loc in cites.get(v, ()):
            if key in bib:
                cited.append((f"cite:{key}:{loc}", key, loc, v))
    if not seen and not cited:
        return None
    lines = ['digraph G {',
             'graph [bgcolor=transparent, rankdir=TB, nodesep=0.25, ranksep=0.4];',
             'node [fontname="Helvetica", fontsize=10, margin="0.08,0.03"];',
             'edge [color="#6b7785", arrowsize=0.6];']
    for label in nodes:
        it = items[label]
        text = f'{KIND_ABBR.get(it["kind"], it["kind"])} {it["num"]}'
        if it["title"]:
            text += "\\n" + dot_text(it["title"])
        shape = "box" if it["kind"] == "Definition" else "ellipse"
        extra = ', penwidth=2.2, color="#2e4a6b"' if label == root else node_style(label)
        tip = name_of(label).replace('"', "'").replace("\\", "")
        lines.append(f'"{label}" [label="{text}", shape={shape}, style=filled, '
                     f'fillcolor="{KIND_FILL.get(it["kind"], "#ffffff")}", URL="{tag_prefix}{it["tag"]}.html", '
                     f'target="_top", tooltip="{tip} - Tag {it["tag"]}"{extra}];')
    edges = {(u, v) for v in nodes for u in uses.get(v, ()) if u in seen}
    edges |= {(cid, v) for cid, _, _, v in cited}
    for cid, key, loc in dict.fromkeys(c[:3] for c in cited):
        href, num = bib[key]
        lines.append(f'"{cid}" [label="[{num}, {loc}]", shape=box, style="dashed", '
                     f'URL="{bib_prefix}{href}", target="_top", tooltip="Cited result: [{num}, {loc}]"];')
    # Keep every direct input of the root, including a source also cited below.
    shown = transitive_reduction(edges) | {(u, v) for u, v in edges if v == root}
    styles = {
        "S": 'style=solid, tooltip="S: statement"',
        "P": 'style=dashed, tooltip="P: proof"',
        "S+P": 'color="#6b7785:#6b7785", tooltip="S+P: statement and proof"',
        "cite": 'style=dotted, tooltip="Cited result"',
    }
    for u, v in sorted(shown):
        role = "cite" if u.startswith("cite:") else use_role(u, items[v])
        lines.append(f'"{u}" -> "{v}" [{styles[role]}];')
    lines.append("}")
    dot = "\n".join(lines)
    drawn = draw(dot, f"the proof tree of {root}")
    if drawn.returncode != 0:
        print(f"warning: no proof tree for {root}: {drawn.stderr.strip()}", file=sys.stderr)
        return None
    return drawn.stdout[drawn.stdout.find("<svg"):]


def after_opening(heading):
    """Where the opening of an entry ends on its page: its first statement, figure or
    subsection after the title."""
    for node in heading.find_next_siblings():
        classes = " ".join(node.get("class") or [])
        if node.name in ("figure", "h2", "h3") or "_thmwrapper" in classes \
                or node.find(class_=re.compile("_thmwrapper$")):
            return node
    return None


def place_entry(heading, tree, stem):
    """Put an entry's place in the tree on its page, as on the MyST site: above its title the
    breadcrumb, under it the dropdown with its codes and its dependency graph, then the
    opening, then the note on its proofs."""
    end = after_opening(heading)
    put = end.insert_before if end else heading.parent.append
    for node in heading.find_next_siblings("p", class_="fold-note"):
        put(node)
    heading.insert_before(frag(msc_pages.crumbs_html(tree, stem))[0])
    heading.insert_after(frag(msc_pages.entry_info_html(tree, stem))[0])


def place_area(heading, tree, part):
    """Put under the title of an area's introduction the same dropdown, for the area: its
    class of MSC2020 and its dependency graph."""
    heading.insert_after(frag(msc_pages.area_info_html(tree, part))[0])


def name_twin(soup, stem):
    """Name the page of stem in the MyST version, which has the same text, as the canonical
    one, so that search engines show one of the two and not both, and link to it where the
    breadcrumb of an entry (crumbs_html) does not: on the pages of an area, whose breadcrumb
    ends with its title."""
    twin = f"/{layout.myst_slug(stem)}"
    if not soup.head.find("link", rel="canonical"):
        soup.head.append(soup.new_tag("link", rel="canonical", href=layout.SITE + twin))
    main_text = soup.find("div", class_="main-text")
    heading = main_text.find(["h1", "h2"]) if main_text else None
    if heading and not main_text.find("p", class_="msc-path"):
        area = layout.PART_TITLE.get(layout.part_of(stem))
        path = '<a href="/">ModernMath</a>' + (f" › {html.escape(area)}" if area else "")
        heading.insert_before(frag(f'<p class="msc-path mm-crumbs">{path} · '
                                   f'<a href="{twin}">MyST version of this page</a></p>')[0])


def name_twins(pages, page_of_file):
    """name_twin for the page of each entry and of each area's introduction, and for the page
    of each area (part-*.html), which has only its title: its twin is the same as the
    introduction's. Returns how many pages were found."""
    twins = [(name, stem) for stem, name in page_of_file.items() if stem != layout.FRONT]
    twins += [(f"part-{layout.unnumbered(slug)}.html", f"{slug}/00-about") for slug, _, _ in layout.PARTS]
    found = [(pages[name], stem) for name, stem in twins if name in pages]
    for soup, stem in found:
        name_twin(soup, stem)
    return len(found)


def statement_names(src):
    """label -> the name of each statement that has one, without the works that its header
    cites or compares, for the title of its tag page."""
    names = {s["label"]: re.sub(r"^(?:[\s,;]|and\b)+", "",
                                re.split(r"[;,]?\s*\bcompare\b", s["title"])[0]).strip()
             for s in src["statements"]}
    return {label: name for label, name in names.items() if name}


def main():
    pairs = read_tags()
    tag_of = {label: tag for tag, label in pairs}
    pages = load_pages()
    sources = site_map.read(ROOT)
    page_of_file = {e["file"]: e["label"].replace(":", "-") + ".html" for e in sources["entries"]}

    # The menu, in place of plasTeX's table of contents (first, since the tag pages and the
    # indexes are made from these pages).
    tree = msc_pages.Tree()
    bibliography = next((name for name, soup in pages.items() if soup.find("dl", class_="bibliography")), None)
    the_menu = menu.Menu(tree, page_of_file, [(bibliography, "Bibliography")] if bibliography else [])
    lost = [page for page in the_menu.pages() if page not in pages]
    if lost:
        sys.exit("Pages of the menu that plasTeX did not write: " + ", ".join(lost))
    for name, soup in pages.items():
        the_menu.put(soup, name)
    (SITE / "js").mkdir(exist_ok=True)
    (SITE / "js" / "menu.js").write_text(the_menu.script(), encoding="utf-8", newline="\n")
    # The works of the bibliography, for the references of each page: key -> (place, address,
    # number, text).
    works = {}
    if bibliography:
        for i, dt in enumerate(pages[bibliography].select("dl.bibliography > dt")):
            dd = dt.find_next_sibling("dd")
            works[dt.a["name"]] = (i, f'{bibliography}#{dt.a["name"]}', dt.get_text(strip=True),
                                   dd.decode_contents().strip())

    # Where the literature has each statement (statement_sources.py), a row for each kind of
    # source. A work is named by its authors and its year, as on the MyST site, and leads to the
    # bibliography; the class of its link puts it into the Bibliography of the page too
    # (cited_works).
    fields = copies.works()

    def work_link(key):
        said = html.escape(statement_sources.author_year(fields.get(key, {})) or key)
        return f'<span class="cite"><a href="{html.escape(works[key][1])}">{said}</a></span>' if key in works else said

    literature = {s["label"]: [(title, statement_sources.html_text(row, work_link))
                               for title, row in statement_sources.rows(s["text"])]
                  for s in sources["statements"]}

    def sources_of(label):
        return literature.get(label, [])

    # Figures: plasTeX shows a PNG copy, with the \\includegraphics command as alt text.
    # Show the SVG instead (from ../figures, drawn by figures/make_figures.py), and give it
    # the figure's own description as alt text.
    figures_dir = ROOT.parent / "figures"
    for soup in pages.values():
        for fig in soup.find_all("figure"):
            img = fig.find("img")
            m = re.search(r"\{([^{}]*)\}\s*$", img.get("alt", "")) if img else None
            svg_file = figures_dir / f"{m.group(1)}.svg" if m else None
            if not svg_file or not svg_file.exists():
                continue
            (SITE / "figures").mkdir(exist_ok=True)
            shutil.copy(svg_file, SITE / "figures" / svg_file.name)
            title = re.search(r"<title>(.*?)</title>", svg_file.read_text(encoding="utf-8"), re.S)
            img["src"] = f"figures/{svg_file.name}"
            img["alt"] = html.unescape(title.group(1)) if title else ""
            img["style"] = "width:100%;max-width:680px;height:auto"

    # The icon of ModernMath in the header and the tab of every page (add_chrome).
    (SITE / "images" / "modernmath").mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT.parent / "images" / "modernmath" / "icon.svg", SITE / "images" / "modernmath" / "icon.svg")

    # The artwork of ModernMath (../images/modernmath/art; see AGENTS.md): the banner at
    # the top of the title page, as on the MyST front page, and the picture on the
    # "Page not found" page, which latex/tools/legacy_pages.py writes.
    art = ROOT.parent / "images" / "modernmath" / "art"
    (SITE / "images" / "modernmath" / "art").mkdir(exist_ok=True)
    for name in ("hero-light.jpg", "not-found.jpg"):
        shutil.copy(art / name, SITE / "images" / "modernmath" / "art" / name)
    front = pages.get("index.html")
    titlepage = front.find("div", class_="titlepage") if front else None
    if titlepage and not titlepage.find("img", class_="mm-hero"):
        titlepage.insert(0, frag(
            '<img class="mm-hero" src="images/modernmath/art/hero-light.jpg" width="1168" '
            'height="540" alt="The emblem of ModernMath: a navy serif M entwined with a '
            'green leafy stem, in a network of blue and green nodes."/>')[0])

    # The editor's monogram and emblems (../images/logicartificialis, taken from
    # https://logicartificialis.org): plasTeX shows a copy with the whole
    # \includegraphics command as alt text. Use its alt={...} key instead. Outside
    # the title page (the monogram) these are the emblems at the end of Section 1,
    # which the stylesheet shows side by side at the same height.
    for soup in pages.values():
        for img in soup.find_all("img", alt=re.compile(r"^\\includegraphics")):
            m = re.search(r"alt=\{(.*)\}\]\{[^{}]*\}\s*$", img["alt"], re.S)
            if not m:
                continue
            src = img["alt"]
            img["alt"] = " ".join(m.group(1).split())
            if img.find_parent("div", class_="titlepage"):
                img["style"] = img.get("style", "").rstrip(";") + ";max-width:100%;height:auto"
            else:
                img["class"] = img.get("class", []) + ["emblem"]
                del img["style"]
                h = re.search(r"height=([\d.]+)cm", src)
                if h:  # as high on the page as in the PDF, at about 44 px to the centimetre
                    img["style"] = "max-height:%dpx" % round(float(h.group(1)) * 44.4)
                if "emblems" not in img.parent.get("class", []):
                    img.parent["class"] = img.parent.get("class", []) + ["emblems"]
    locs = source_locations()
    anchor_equations_and_items(pages)

    # Locate every tagged item.
    items = {}  # label -> dict
    for name, soup in pages.items():
        for el in soup.find_all(id=True):
            label = el["id"]
            if label in tag_of and label not in items:
                kind, num, title = describe(el)
                items[label] = dict(tag=tag_of[label], page=name, kind=kind, num=num,
                                    title=title, uses=uses_of(el), place=len(items))
    # A page is known by the tag with its code and keyword (page_tags.py); the
    # four-character tag of its label forwards there.
    tag_of_page = page_tags.current(ROOT)
    for label, tag in tag_of_page.items():
        if label in items:
            items[label].update(tag=tag, short=tag_of[label])
    # What each statement uses, in its statement and in its proof. plastexdepgraph
    # shows only the first on the pages, so both are read from the sources.
    src = source_dependencies(sources["aliases"])
    bib = bibliography_links(pages)
    for label, it in items.items():
        d = src.get(label, {})
        stmt = (sources["aliases"].get(u, u) for u in it["uses"] + d.get("statement", []))
        it["uses"] = [u for u in dict.fromkeys(stmt) if u in items and u != label]
        # Preserve both declarations. Deduplicate only the untyped adjacency list.
        it["uses_proof"] = [u for u in dict.fromkeys(d.get("proof", []))
                            if u in items and u != label]
    uses_all = {label: list(dict.fromkeys(it["uses"] + it["uses_proof"])) for label, it in items.items()}
    cites = {label: d["cites"] for label, d in src.items()}
    quoted = {label for label, d in src.items() if d["quoted"]}
    used_by = {label: [] for label in items}
    for label, it in items.items():
        for u in uses_all[label]:
            if label not in used_by[u]:
                used_by[u].append(label)
    # The label and the title of each page, by its file on the site.
    label_of_page = {}
    for it in items.values():
        if it["kind"] == "Page":
            label_of_page.setdefault(it["page"], (it["num"], it["title"]))
    name_pages(pages)

    def name_of(label):
        it = items[label]
        if it["kind"] in HEADINGS:
            # "Section 18A05.1.2: Functors"; a \paragraph has no number: "Section: Functors".
            return " ".join(filter(None, (it["kind"], it["num"]))) + f": {it['title']}"
        if it["kind"] == "Equation":
            return f"Equation ({it['num']})" if it["num"] else "Equation"
        if it["kind"] == "Item":
            owner = ITEMS.get(label, ("",))[0]
            return f"Item {it['num']} of {name_of(owner)}" if owner in items else f"Item {it['num']}"
        t = f" ({it['title']})" if it["title"] else ""
        return f"{it['kind']} {it['num']}{t}"

    # Formalisations (formal/): which statements are formalised, how, and where.
    F = formal.Formal()
    # The certificates of ModernMath's own Lean proofs (formal.read_certificates).
    CERTS = formal.certificates()
    for label in items:
        st = F.status(label)
        if st in formal.FORMALISED:
            LEAN[label] = "yes"
        elif st == "partial":
            LEAN[label] = "partial"
    STATUS.update(result_status.classify(sources, F.links))
    # The source file of each statement, for the links to its place in the dependency
    # graph of its area (latex/tools/depgraph.py), from its tag page and from the links
    # after it; these also link to its place in the atlas (latex/tools/atlas.py).
    file_of = {s["label"]: s["file"] for s in sources["statements"]}
    status_reasons = {l: r for l, (_, r) in result_status.overrides().items()}

    def note_ref(label):
        it = items.get(label)
        return (it["num"], f'{it["page"]}#{label}') if it else (label, None)

    def lean_row(label):
        """The formalisations of a statement. A declaration of Mathlib or Tau Ceti is
        pointed to, by its documentation and its source at the pinned commit, not
        reproduced."""
        def decl_html(source, d):
            out = f'<a href="{html.escape(F.decl_url(source, d))}"><code>{html.escape(d)}</code></a>'
            if source == "modernmath":
                return out + " " + formal.flags_html(F.flags(source, d)[1:])
            src, info = F.sources[source], F.info(source, d)
            if info.get("file") and src.get("docs"):
                out += f' (<a href="{html.escape(formal.source_url(src, info))}">source</a>)'
            return out

        parts = []
        for l in F.links.get(label, []):
            decls = ", ".join(decl_html(l["source"], d) for d in l["decls"])
            parts.append(f'<span class="lean-badge {l["match"]}">{formal.MATCHES[l["match"]]}</span> '
                         f'in {formal.flags_html(F.flags(l["source"], l["decls"][0])[:1])}: {decls}')
        return ("<b>Lean</b> " + "; ".join(parts)
                + f' · <a href="tag/{items[label]["tag"]}.html#formalisation">details</a>')

    def lean_code_html(info, open_up_to=0):
        """The code of a declaration of ModernMath's own library (highlighted); code
        longer than open_up_to lines starts folded. The code of Mathlib and Tau Ceti is
        not copied: the pages link to it."""
        code = formal.code_of(info)
        if not code:
            return ""
        n = code.count("\n") + 1
        block = (f'<div class="lean-code"><pre class="lean"><code>{formal.highlighted(code)}</code></pre></div>')
        if n > open_up_to:
            block = (f'<details class="lean-long"><summary>The code as written in the library '
                     f'({n} lines)</summary>{block}</details>')
        return block

    def lean_credit(src, info):
        """Where a declaration of ModernMath's own library is, with its file's notice."""
        owner = "; ".join(x for x in (
            f'Copyright (c) {html.escape(info["copyright"])}' if info.get("copyright") else "",
            f'authors: {html.escape(info["authors"])}' if info.get("authors") else "") if x)
        return (f'<p class="credit">ModernMath\'s own code, '
                f'<a href="{html.escape(formal.source_url(src, info))}">formal/lean/{html.escape(info["file"])}, '
                f'lines {info.get("start", info["line"])}–{info.get("end", info["line"])}</a>'
                + (f" ({owner})" if owner else "")
                + f', under the <a href="{html.escape(src["licence_url"])}">'
                  f'{html.escape(src["licence"])}</a>.</p>')

    def lean_code_details(label):
        """Under a statement on its page: the Lean code of ModernMath's own
        declarations linked to it, folded, each with its credit. The code of Mathlib and
        Tau Ceti is not reproduced: lean_row() points to it."""
        parts, names = [], []
        for l in F.links.get(label, []):
            src = F.sources[l["source"]]
            if src.get("kind") != "native":
                continue
            for d in l["decls"]:
                info = F.info(l["source"], d)
                if not info.get("file"):
                    continue
                names.append(src["name"])
                parts.append(f'<p class="lean-decl"><code>{html.escape(d)}</code> '
                             f'<span class="lean-badge {l["match"]}">{formal.MATCHES[l["match"]]}</span> '
                             f'{formal.flags_html(F.flags(l["source"], d))}</p>'
                             + lean_code_html(info, open_up_to=10 ** 6) + lean_credit(src, info))
        if not parts:
            return ""
        where = layout.series(dict.fromkeys(names))
        return (f'<details class="lean-code-block mm-fold"><summary>Lean code in {html.escape(where)}</summary>'
                '<div class="mm-body">' + "".join(parts) + "</div></details>")

    def formal_section(label):
        """The Formalisation section of a tag page (links relative to the LaTeX site)."""
        out = ['<h2 id="formalisation">Formalisation</h2>']
        for l in F.links.get(label, []):
            src = F.sources[l["source"]]
            commit = src.get("commit", "")
            body = [f'<p><span class="lean-badge {l["match"]}">{formal.MATCHES[l["match"]].capitalize()}</span> '
                    f'in <a href="{html.escape(src["repository"])}">{html.escape(src["name"])}</a>, '
                    f'{html.escape(src["about"])}.'
                    + (f' {formal.note_html(l["note"], note_ref)}' if l["note"] else "") + "</p>"]
            for d in l["decls"]:
                info = F.info(l["source"], d)
                refs = [formal.flags_html(F.flags(l["source"], d))]
                if src.get("docs"):
                    refs.append(f'<a href="{html.escape(formal.docs_url(src, d))}">documentation</a>')
                if info.get("file"):
                    refs.append(f'<a href="{html.escape(formal.source_url(src, info))}">source</a> '
                                f'({html.escape(info["file"])}, line {info["line"]})')
                refs += [f'Stacks Project <a href="https://stacks.math.columbia.edu/tag/{t}">{t}</a>'
                         for t in info.get("stacks", [])]
                refs += [f'Wikidata <a href="https://www.wikidata.org/wiki/{q}">{q}</a>'
                         for q in info.get("wikidata", [])]
                body.append(f'<p><code>{html.escape(d)}</code> · ' + " · ".join(refs) + "</p>")
                if src.get("kind") == "native":  # the code of other libraries is linked, not copied
                    body.append(lean_code_html(info, open_up_to=40))
                if info.get("axioms") is not None:
                    ax = ", ".join(f"<code>{html.escape(a)}</code>" for a in info["axioms"]) or "none"
                    body.append(f'<p>Lean checks this {html.escape(info.get("kind", "declaration"))}; '
                                f'the axioms it rests on: {ax}.</p>')
                if info.get("file") and src.get("kind") == "native":
                    body.append(lean_credit(src, info))
            listed = F.listed(l["decls"])
            wikidata = sorted({q for d in l["decls"] for q in F.info(l["source"], d).get("wikidata", [])}
                              | {k for n, k, t, u in listed if n == "1000"})
            where = [f'Mathlib\'s <a href="{html.escape(u)}">{"100" if n == "100" else "1000+"} theorems</a> '
                     f'page, as {html.escape(t)}' for n, k, t, u in listed]
            others = []
            for q in wikidata:
                if q in F.thousand:
                    tp = F.sources["1000-plus"]
                    where.append(f'the <a href="{html.escape(tp["page"].format(id=q))}">1000+ theorems</a> '
                                 f'project, as {html.escape(F.thousand[q]["title"])}')
                    others += F.other_systems(q)
            if where:
                body.append("<p>Listed in " + " and in ".join(where) + "."
                            + (" Formalised also in " + ", ".join(
                                (f'<a href="{html.escape(u)}">{html.escape(sy)}</a>' if u else html.escape(sy))
                                for sy, u in others) + "." if others else "") + "</p>")
            uses = F.lean_uses(l)
            if uses:
                mine = rests_on_all(label)
                labels = sorted({u for u in uses if u in items and u != label}, key=lambda x: items[x]["tag"])
                if labels:
                    body.append(formal.lean_dependencies_html(
                        [(f'tag/{items[u]["tag"]}.html', name_of(u), u in mine) for u in labels]))
            against = ("ModernMath's own code" if src.get("kind") == "native"
                       else f'{html.escape(src["name"])} at commit {commit[:7]}')
            body.append(f'<p class="checked">Link checked on {html.escape(l["checked"])} against '
                        f'{against}. <a href="formalisation.html">About the formalisations</a>.</p>')
            out.append('<div class="formal">' + "".join(body) + "</div>")
        return "".join(out)

    def certificate_row(label):
        """The line under a statement whose own Lean proof has a current certificate:
        authenticated at this build, not stale and consistent with the repository (any
        other is shown only on the tag page, with the reasons)."""
        return (f'<b>Certificate</b> {html.escape(formal.certificate_phrase(CERTS[label]))}'
                f' · <a href="tag/{items[label]["tag"]}.html#certificate">details</a>')

    def certificate_section(label):
        """The section Certificate of a tag page: what the certificate of ModernMath's own
        Lean proof says, and how to check it (LEAN-PLAN.md, "What a certificate is")."""
        c = CERTS[label]
        at = c.get("modernmath", "")
        what = html.escape(formal.certificate_phrase(c))
        checks = c.get("checks") or {}
        others = [k for k, v in (checks.get("kernels") or {}).items()
                  if v == "success" and not k.startswith("Lean")]
        names = [f"<code>{html.escape(a)}</code>" for a in c.get("axioms") or []]
        axioms = layout.series(names)
        out = ['<h2 id="certificate">Certificate</h2>',
               f'<p>{what} The certificate records a check on {html.escape(c.get("issued", "")[:10])}: '
               f'<code>{html.escape(checks.get("tool", "lake comparator --paranoid"))}</code> verified that '
               'each Lean theorem below proves exactly its statement in the statement file, using only '
               f'the axioms {axioms}, and Lean\'s kernel'
               + (f' and the other checkers bundled with Lean ({html.escape(", ".join(others))})'
                  if others else '') + ' accepted it.</p>']
        for d in c.get("certified") or []:
            code = f'theorem {d.get("decl", "")} {d.get("statement", "")}'
            out.append(f'<div class="lean-code"><pre class="lean"><code>{formal.highlighted(code)}'
                       '</code></pre></div>')
        out.append(formal.unproved_html(c))
        if c["counts"]:
            out.append('<p>The current proof and independent review cover the result. '
                       '<span class="status-badge st-certified">Certified</span>.</p>')
        else:
            out.append('<p>This certificate alone does not qualify the result for a certification flag.</p>')
        prov = c.get("provenance") or {}
        if c["authenticated"]:
            out.append('<p><b>Provenance.</b> When this site was built, the signed provenance of the '
                       'certificate was verified (<code>gh attestation verify</code>): GitHub signed '
                       'exactly this file, as <code>'
                       + html.escape(prov.get("subject", "")) + '</code>, for the workflow certify.yml '
                       f'on the branch main at commit {html.escape(at[:7])}, run on GitHub\'s machines '
                       f'(<a href="{html.escape(prov.get("run", ""))}">the signing run</a>). This says '
                       'who issued the certificate, not that the proof is correct: that is the '
                       'comparison below, which anyone can run again.</p>')
        else:
            out.append('<p class="stale"><b>Provenance not verified.</b> When this site was built, '
                       'the signed provenance of this certificate could not be verified, so it counts '
                       'for nothing on this site.</p>')
        if not c["stale"] and not c["consistent"]:
            out.append('<p class="stale"><b>Inconsistent.</b> The certificate does not agree with the '
                       'repository (its tag, declarations, statements, coverage or configuration), so '
                       'it counts for nothing.</p>')
        if c["stale"]:
            why = "; ".join(
                (["these files have changed: " + ", ".join(
                    f"<code>{html.escape(f.removeprefix('formal/lean/'))}</code>" for f in c["changed"])]
                 if c["changed"] else [])
                + [html.escape(d) + " has changed" for d in c.get("drift", [])])
            out.append(f'<p class="stale"><b>Stale.</b> Since the certificate was issued, {why}. It is '
                       'kept for the record and counts for nothing until the workflow issues a new '
                       'one.</p>')
        mathlib = c.get("mathlib", "")
        files = " and ".join(
            f'<a href="{REPO}/blob/{html.escape(at)}/{html.escape(c[k])}">{html.escape(c[k].removeprefix("formal/lean/"))}</a>'
            for k in ("statement_file", "proof_file") if c.get(k))
        out.append(f'<p>Issued on {html.escape(c.get("issued", "")[:10])} by '
                   f'<a href="{html.escape(c.get("run", REPO))}">a run of the workflow certify.yml</a>, '
                   f'at commit <a href="{REPO}/tree/{html.escape(at)}">{html.escape(at[:7])}</a> of '
                   f'ModernMath, with {html.escape(c.get("toolchain", "Lean"))} and Mathlib at commit '
                   f'<a href="https://github.com/leanprover-community/mathlib4/tree/{html.escape(mathlib)}">'
                   f'{html.escape(mathlib[:7])}</a>, from {files}.</p>')
        name = c["url"].rsplit("/", 1)[-1]
        out.append(f'<p><a href="{html.escape(c["url"])}">The certificate</a> (JSON) is signed with '
                   'GitHub\'s build provenance. To check it again without installing anything, '
                   f'<a href="{REPO}/fork">fork ModernMath</a> on GitHub, enable Actions in the fork, and '
                   f'run its workflow <a href="{REPO}/blob/main/.github/workflows/recheck.yml">Check a '
                   f'certificate again</a> with the tag {html.escape(items[label]["tag"])}: on GitHub\'s '
                   'machines, under your account, it verifies the tag, declarations, authenticated '
                   f'commit {html.escape(at[:7])}, dependency pins and comparator report. An optional '
                   'formal-data commit selects an issuance and a SHA-256 pins the bytes. This checks Lean proofs, not human '
                   'review of their meaning. To check provenance alone, download it and run '
                   f'<code>gh attestation verify {html.escape(name)} --repo eulogica/modernmath '
                   '--signer-workflow eulogica/modernmath/.github/workflows/certify.yml '
                   f'--source-ref refs/heads/main --source-digest {html.escape(at)} '
                   f'--signer-digest {html.escape(at)} --deny-self-hosted-runners</code>. '
                   'To check the proof on '
                   'a Linux computer with bubblewrap, the sandbox of lake comparator, clone ModernMath '
                   f'at commit {html.escape(at[:7])} and, in <code>formal/lean</code>, run <code>lake '
                   'exe cache get</code> (first <code>lake update</code> only if that commit has no '
                   '<code>lake-manifest.json</code>), and <code>lake comparator --config '
                   f'comparator/{html.escape(c.get("entry", ""))}.json --paranoid</code>. '
                   '<a href="formalisation.html#certificates">About the certificates</a>.</p>')
        return '<div class="formal certificate">' + "".join(out) + "</div>"

    def rests_on_all(label):
        """Everything a statement rests on here, directly or not."""
        seen, stack = set(), [label]
        while stack:
            for u in uses_all.get(stack.pop(), []):
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        return seen

    def too_large_tree(label):
        """Whether the proof tree of a statement is too large to draw (MAX_TREE)."""
        return len({u for u in rests_on_all(label)
                    if u in items and items[u]["kind"] not in TREE_SKIP}) > MAX_TREE

    def formal_of(label):
        if label not in LEAN:
            return None
        links = [(f'Lean: {d}', F.decl_url(l["source"], d))
                 for l in F.links[label] if l["source"] in formal.COUNTING_SOURCES
                 for d in l["decls"]]
        return (LEAN[label], formal.MATCHES[F.status(label)].capitalize(), links)

    # Badges on the pages.
    for name, soup in pages.items():
        # The anchors of the later labels of a display come last, so that the badges of
        # a display follow the order of its labels.
        tagged = soup.find_all(id=True)
        tagged.sort(key=lambda el: "eq-anchor" in (el.get("class") or []))
        for el in tagged:
            label = el["id"]
            if label not in items or el.find("a", class_="tag-badge"):
                continue
            tag = items[label]["tag"]
            badge = soup.new_tag("a", href=f"tag/{tag}.html", title=f"Permanent tag {tag}")
            badge["class"] = ["tag-badge"]
            badge.string = f"Tag {tag}"
            if "eq-anchor" in (el.get("class") or []):
                heading = el.find_next_sibling("div", class_="displaymath") or el
            else:
                heading = el.find("div", class_=lambda c: c and c.endswith("_thmheading")) or el
            flag = status_badge(soup, label)
            if flag is not None:
                heading.append(flag)
            heading.append(badge)
        add_chrome(soup, 0)

    # The names of the statements, and the titles of the pages that hold them, for the
    # titles of the tag pages.
    statement_name = statement_names(sources)
    entry_title = {e["file"]: e["title"] for e in sources["entries"]}
    statement_entry = {s["label"]: entry_title.get(s["file"], "") for s in sources["statements"]}

    # Tag pages.
    (SITE / "tag").mkdir(exist_ok=True)

    def write_tag_page(label, frame, on_page):
        """The tag page of an item: frame is its page without the text (frame_of), and on_page
        has the elements of that page by id."""
        it = items[label]
        soup = copy.deepcopy(frame)
        block = copy.deepcopy(on_page[label])
        if it["kind"] in HEADINGS:
            block = soup.new_tag("p")
            block.string = it["title"]
        elif "eq-anchor" in (block.get("class") or []):
            block = copy.deepcopy(on_page[label].find_next_sibling("div", class_="displaymath"))
        elif block.name == "li":
            div = soup.new_tag("div")
            div["class"] = ["item-block"]
            for c in list(block.contents):
                div.append(c)
            block = div
        for b in block.find_all("a", class_="tag-badge"):
            b.decompose()
        on = label_of_page.get(it["page"], ("", ""))
        ctx = (f'Appears as <a href="{it["page"]}#{label}">{html.escape(name_of(label))}</a>'
               + (f' on Page {on[0]}, <a href="{it["page"]}">{html.escape(on[1])}</a>.'
                  if it["kind"] != "Page" else "."))
        if "short" in it:
            ctx += f' Its four-character tag, {it["short"]}, leads here too.'
        name = statement_name.get(label, "") if it["kind"] not in NOT_STATEMENTS else ""
        heading = f'Tag {it["tag"]}' + (f": {html.escape(name)}" if name else "")
        nodes = frag(f'<h1>{heading}</h1><p class="context">{ctx}</p>')
        st = STATUS.get(label)
        if st:
            line = (f'<span class="status-badge st-{st}">{result_status.NAME[st]}</span>'
                    f'This result is {html.escape(result_status.HELP[st])}.')
            if st == "certified" and label in F.links:
                line += ' See <a href="#formalisation">Formalisation</a> below.'
            elif st == "certified" and label in CERTS and CERTS[label]["counts"]:
                line += ' See <a href="#certificate">Certificate</a> below.'
            if label in status_reasons and status_reasons[label]:
                line += f' {html.escape(status_reasons[label])}'
            line += ' <a href="status.html">How results are flagged</a>.'
            nodes += frag(f'<p class="status-line">{line}</p>')
        elif status_reasons.get(label):
            nodes += frag(f'<p class="status-line">This result has no flag. {html.escape(status_reasons[label])} '
                          '<a href="status.html">How results are flagged</a>.</p>')
        nodes.append(block)
        if label in locs:
            path, line = locs[label]
            nodes += frag(f'<p class="source-links">Source: {file_links(path, line)}, line {line}.</p>')
        def listing(labels, heading, role):
            if not labels:
                return f"<h2>{heading}</h2><p>Nothing yet.</p>"
            lis = "".join(f'<li><a href="tag/{items[l]["tag"]}.html">Tag {items[l]["tag"]}</a>: '
                          f'{html.escape(name_of(l))} ({role(l)})</li>'
                          for l in labels if l in items)
            return f"<h2>{heading}</h2><ul>{lis}</ul>"
        if it["kind"] not in NOT_STATEMENTS:
            nodes += frag(f'<p class="source-links"><a href="../explore/#tag={it["tag"]}">Explore this tag</a></p>')
        if uses_all[label] or used_by[label]:
            nodes += frag('<p class="tree-note">S means used in the statement, P in the proof and S+P in both.</p>')
        nodes += frag(listing(uses_all[label], "Uses", lambda l: use_role(l, it)))
        nodes += frag(listing(used_by[label], "Used by", lambda l: use_role(label, items[l])))
        if label in F.links:
            nodes += frag(formal_section(label))
        if label in CERTS:
            nodes += frag(certificate_section(label))
        if sources_of(label):
            nodes += frag("<h2>Sources</h2>" + "".join(
                f"<p>{row}</p>" if title == "Sources" else f"<p><b>{title}</b> {row}</p>"
                for title, row in sources_of(label)))
        if it["kind"] not in TREE_SKIP:
            svg = proof_tree_svg(label, items, uses_all, cites, bib, name_of)
            heading = "Proof tree" if it["kind"] not in ("Definition", "Conjecture") else "What it rests on"
            interactive = (f'<a href="../proof-tree/#tree={html.escape(label)}">open this tree in the '
                           'interactive proof tree</a>')
            # The proof tree is the part of the dependency graph below the statement; the
            # graph of its area also shows what rests on it.
            below = "the part of the dependency graph of ModernMath that lies below this statement"
            if label in file_of and depgraph.has_graph(file_of[label]):
                below += (f'; <a href="{html.escape(depgraph.graph_url(file_of[label], label, base=".."))}">'
                             'its place in the dependency graph of its area</a> also shows what rests on it')
            if not svg and too_large_tree(label):
                nodes += frag(
                    f'<h2>{heading}</h2><p class="tree-note">This statement rests on more than '
                    f'{MAX_TREE} statements, too many for its tree to be drawn on this page: '
                    f'{interactive}. The tree is {below}.</p>')
            if svg:
                legend = "".join(f'<span><i style="background:{c}"></i>{k}</span>'
                                 for k, c in KIND_FILL.items() if k != "Lemma")
                legend += ('<span><i class="cited"></i>Cited result</span>'
                           '<span><i class="this"></i>This statement</span>')
                legend += STATUS_LEGEND
                if any(l in LEAN and items[l]["kind"] == "Definition" for l in rests_on_all(label) | {label}):
                    legend += '<span><i class="lean"></i>Definition formalised in Lean</span>'
                nodes += frag(
                    f'<h2>{heading}</h2><p class="tree-note">Everything this statement rests on, '
                    'directly or through other statements, as declared in its source and in the '
                    'sources of its proof. Arrows point from an input to what uses it. Solid lines '
                    'show S, dashed lines P, double lines S+P and dotted lines citations. All direct '
                    'inputs among visible statements are shown. Remarks and examples are omitted. See Uses for the full list. '
                    'Other implied arrows are hidden. Dashed boxes are results of other works that '
                    f'these statements and proofs cite. This is {below}. Click a node to open its tag, '
                    f'or {interactive}.</p>'
                    f'<p class="graph-legend">{legend}</p>')
                wrap = soup.new_tag("div")
                wrap["class"] = ["graph-wrap"]
                wrap.append(BeautifulSoup(svg, "html.parser"))
                nodes.append(wrap)
                # A wide tree scrolls sideways: start with this statement in view.
                nodes += frag(
                    '<script>{const w=document.currentScript.previousElementSibling;'
                    'const n=[...w.querySelectorAll("g.node")].find(g=>{const t=g.querySelector("title");'
                    f'return t&&t.textContent==={json.dumps(label)};}});'
                    'if(n){const r=n.getBoundingClientRect(),b=w.getBoundingClientRect();'
                    'w.scrollLeft+=r.left+r.width/2-b.left-b.width/2;w.scrollTop=w.scrollHeight;}}</script>')
        # The number of a page can change, so its citation has the title and the tag only.
        cited_as = it["title"] if "short" in it else name_of(label)
        nodes += frag(f'<h2>How to cite</h2><p class="cite-as">{html.escape(TITLE)}, '
                      f'Tag {it["tag"]} ({html.escape(cited_as)}).</p>')
        set_main(soup, nodes, f"Tag {it['tag']}",
                 tag_page_title(it, name, statement_entry.get(label, "")))
        soup.find("div", class_="main-text")["class"] = ["main-text", "tag-page"]
        for b in soup.select("nav.toc ul.extra-nav"):
            b.decompose()
        prefix_relative(soup, "../")
        add_chrome(soup, 1)
        if not name:
            # Search engines keep the pages of the statements that have a name, which
            # readers look for. The others are addresses to cite, and their text is on the
            # page that holds it: a statement without a name, a section, an equation, an
            # item, a figure or a table.
            soup.head.append(soup.new_tag("meta", attrs={"name": "robots", "content": "noindex,follow"}))
        (SITE / "tag" / f"{it['tag']}.html").write_text(str(soup), encoding="utf-8", newline="\n")

    def write_tag_pages(name):
        """The tag pages of the items of a page."""
        frame, on_page = frame_of(pages[name]), by_id(pages[name])
        for label in labels_on[name]:
            write_tag_page(label, frame, on_page)

    def dependency_graph():
        """The SVG of the graph of the areas."""
        drawn = draw(area_overview.dot(sources), "the dependency graph of the areas")
        drawn.check_returncode()
        return area_overview.easy_to_point_at(drawn.stdout[drawn.stdout.find("<svg"):])

    def formalisation_graph():
        """The SVG of how the formalisations depend on each other in Lean, directly or through
        other declarations; None when no two of them do."""
        lean_edges = {(u, v) for v in F.links if v in items for l in F.links[v] for u in F.lean_uses(l)
                      if u in items and u != v}
        if not lean_edges:
            return None
        shown = sorted({x for e in lean_edges for x in e}, key=lambda l: items[l]["tag"])
        lines = ['digraph G {', 'graph [bgcolor=transparent, rankdir=TB, nodesep=0.25, ranksep=0.45];',
                 'node [fontname="Helvetica", fontsize=10, margin="0.08,0.03"];',
                 'edge [color="#6b7785", arrowsize=0.6];']
        for label in shown:
            it = items[label]
            text = f'{KIND_ABBR.get(it["kind"], it["kind"])} {it["num"]}' + (f'\\n{dot_text(it["title"])}' if it["title"] else "")
            tip = name_of(label).replace('"', "'").replace("\\", "")
            lines.append(f'"{label}" [label="{text}", shape={"box" if it["kind"] == "Definition" else "ellipse"}, '
                         f'style=filled, fillcolor="{KIND_FILL.get(it["kind"], "#ffffff")}", '
                         f'URL="tag/{it["tag"]}.html#formalisation", target="_top", tooltip="{tip}"'
                         f'{LEAN_STYLE.get(LEAN.get(label), "")}];')
        for u, v in sorted(transitive_reduction(lean_edges)):
            here = u in rests_on_all(v)
            lines.append(f'"{u}" -> "{v}"{"" if here else " [style=dashed]"};')
        lines.append("}")
        drawn = draw("\n".join(lines), "the graph of the formalisations")
        return drawn.stdout[drawn.stdout.find("<svg"):] if drawn.returncode == 0 else None

    # In parallel: the two graphs, the proof trees of the main results, and the tag pages, page by
    # page. What they return is written to its pages below.
    mains = proof_tree_page.main_results(items, {l: it["uses"] for l, it in items.items()},
                                         {l: it["uses_proof"] for l, it in items.items()})
    labels_on = {}
    for label, it in items.items():
        labels_on.setdefault(it["page"], []).append(label)
    svg, lean_svg, *drawn = in_parallel(
        [dependency_graph, formalisation_graph]
        + [lambda label=label: proof_tree_svg(label, items, uses_all, cites, bib, name_of,
                                              tag_prefix="../../latex/tag/", bib_prefix="../../latex/")
           for label in mains]
        + [lambda name=name: write_tag_pages(name) for name in labels_on])
    main_trees = dict(zip(mains, drawn))

    # The four-character tag of a page and the tags it had before forward to its tag.
    moved = {it["short"]: it["tag"] for it in items.values() if "short" in it}
    moved.update(page_tags.forwards(tag_of_page))
    for old, new in moved.items():
        legacy_pages.forward(SITE / "tag" / f"{old}.html", f"/latex/tag/{new}.html")

    # Tags whose items were removed. latex/tags is append-only and a tag is never given
    # to another item, so the tag keeps a page, which says that its item is gone. A
    # label that is still in the sources but has no anchor on the pages is a fault of
    # this script: stop, so that it is fixed.
    in_sources = {l for f in (ROOT / "entries").rglob("*.tex") for l in LABEL_RE.findall(f.read_text(encoding="utf-8"))}
    unanchored = sorted(l for _, l in pairs if l not in items and l in in_sources)
    if unanchored:
        sys.exit("Labels with no anchor on the pages: " + ", ".join(unanchored))
    # A statement merged into another (legacy/merged-labels.tsv) names the one that holds it.
    merged = {}
    table = ROOT.parent / "legacy" / "merged-labels.tsv"
    if table.exists():
        for line in table.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                old_label, new_label = line.split("\t")
                merged[old_label] = new_label.strip()
    front_frame = frame_of(pages["index.html"])
    for tag, label in pairs:
        if label in items:
            continue
        soup = copy.deepcopy(front_frame)
        holder = items.get(merged.get(label))
        if holder is not None:
            nodes = frag(f'<h1>Tag {tag}</h1><p class="context">The item that had this tag '
                         f'(its label was <code>{html.escape(label)}</code>) restated a result '
                         f'that {html.escape(TITLE)} states once: it was merged into '
                         f'<a href="{html.escape(holder["page"])}#{html.escape(merged[label])}">'
                         f'{html.escape(name_of(merged[label]))}</a>, tag '
                         f'<a href="tag/{holder["tag"]}.html">{holder["tag"]}</a>, whose proof is '
                         'the one it had. Tags are never reused, so no other item will have this '
                         'tag.</p><p><a href="tags.html">All tags</a></p>')
        else:
            nodes = frag(f'<h1>Tag {tag}</h1><p class="context">The item that had this tag '
                         f'(its label was <code>{html.escape(label)}</code>) is no longer part of '
                         f'{html.escape(TITLE)}. Tags are never reused, so no other item will have '
                         'this tag.</p><p><a href="tags.html">All tags</a></p>')
        set_main(soup, nodes, f"Tag {tag}")
        soup.find("div", class_="main-text")["class"] = ["main-text", "tag-page"]
        for b in soup.select("nav.toc ul.extra-nav"):
            b.decompose()
        prefix_relative(soup, "../")
        add_chrome(soup, 1)
        # A retired tag remains a permanent address for references to the old item.
        soup.head.append(soup.new_tag("meta", attrs={"name": "robots", "content": "noindex,follow"}))
        (SITE / "tag" / f"{tag}.html").write_text(str(soup), encoding="utf-8", newline="\n")

    # Tag index.
    soup = copy.deepcopy(pages["index.html"])
    def tag_rows(of_pages):
        return "".join(
            f'<tr><td><a href="tag/{it["tag"]}.html">{it["tag"]}</a></td>'
            f'<td>{html.escape(name_of(l))}</td>'
            f'<td><a href="{it["page"]}#{l}">in context</a></td></tr>'
            for l, it in sorted(items.items(), key=lambda kv: kv[1]["tag"]) if ("short" in it) == of_pages)
    # The lookup finds a page by the keyword of its tag, whatever the code before it.
    keywords = {tag.partition("+")[2]: tag for tag in tag_of_page.values()}
    keywords.update({old.partition("+")[2]: new for old, new in page_tags.forwards(tag_of_page).items()
                     if old.partition("+")[2] not in keywords})
    nodes = frag(
        '<h1>All tags</h1>'
        '<p>Every page, section, and statement has a permanent tag. Tags are the way to cite items '
        'of this encyclopaedia, since they always lead to the same item: the label of a page, and '
        'with it the numbers of its statements, can change when pages are added.</p>'
        '<p>The tag of a page is the MSC2020 code of its subject and a keyword, as in '
        '05C35+triangle-removal-lemma. The keyword never changes and is never reused, and it alone '
        'names the page: if the page is given another code, its former tag leads to the new one. '
        'The tag of a section or a statement has four characters, which never change and are never '
        'reused. Pages have such a tag too, which leads to the one with the keyword.</p>'
        '<form class="tag-lookup" id="tag-lookup"><label>Look up a tag: '
        '<input id="tag-input" autocomplete="off" autocapitalize="off" spellcheck="false" '
        'placeholder="05C35+triangle-removal-lemma"></label> '
        '<button type="submit">Go</button><output id="tag-answer"></output></form>'
        '<h2>Pages</h2><table class="tag-index page-tags"><thead><tr><th>Tag</th><th>Page</th>'
        f'<th></th></tr></thead><tbody>{tag_rows(True)}</tbody></table>'
        '<h2>Sections and statements</h2><table class="tag-index"><thead><tr><th>Tag</th>'
        f'<th>Item</th><th></th></tr></thead><tbody>{tag_rows(False)}</tbody></table>'
        '<script>{const f=document.getElementById("tag-lookup");f.addEventListener("submit",'
        f'e=>{{e.preventDefault();const pages={json.dumps(keywords, separators=(",", ":"))};'
        'const v=document.getElementById("tag-input").value.trim().replace(/^tag\\s+/i,"");'
        'const k=v.split("+").pop().toLowerCase();const t=Object.hasOwn(pages,k)?pages[k]:'
        '/^[0-9a-z]{4}$/i.test(v)?v.toUpperCase():"";if(t)location.href="tag/"+t+".html";'
        'else document.getElementById("tag-answer").textContent=v?"No item has the tag "+v+".":"";});}</script>')
    set_main(soup, nodes, "All tags")
    add_chrome(soup, 0)
    (SITE / "tags.html").write_text(str(soup), encoding="utf-8", newline="\n")

    # The formalisations: what is formalised, part by part, and where the data come from.
    soup = copy.deepcopy(pages["index.html"])
    # All links, area by area (None: a statement in no area). Each area is folded on the
    # page: the links are most of its length, and the sections after them stay in reach.
    def area_of(label):
        loc = locs[label][0] if label in locs else ""
        return next((slug for slug, _, _ in layout.PARTS if f"entries/{slug}/" in loc), None)

    link_rows = {}
    for label in sorted((l for l in F.links if l in items), key=lambda l: items[l]["tag"]):
        area = area_of(label)
        for l in F.links[label]:
            src = F.sources[l["source"]]
            decls = "<br>".join(f'<a href="{html.escape(F.decl_url(l["source"], d))}"><code>{breakable(d, "._")}</code></a>'
                                for d in l["decls"])
            link_rows.setdefault(area, []).append(
                f'<tr><td><a href="tag/{items[label]["tag"]}.html#formalisation">{items[label]["tag"]}</a></td>'
                f'<td>{html.escape(name_of(label))}</td>'
                f'<td><span class="lean-badge {l["match"]}">{formal.MATCHES[l["match"]]}</span></td>'
                f'<td>{formal.flags_html(F.flags(l["source"], l["decls"][0])[:1])}: {decls}</td></tr>')
    part_rows = []
    for slug, title, _ in layout.PARTS:
        own = [l for l, it in items.items() if l in locs and f"entries/{slug}/" in locs[l][0]
               and it["kind"] not in TREE_SKIP]
        if not own:
            continue
        linked = [l for l in own if l in F.links]
        name = (f'<a href="#links-{slug}">{html.escape(title)}</a>' if slug in link_rows
                else html.escape(title))
        part_rows.append(f'<tr><td>{name}</td><td>{len(own)}</td>'
                         f'<td>{sum(LEAN.get(l) == "yes" for l in own)}</td>'
                         f'<td>{sum(LEAN.get(l) == "partial" for l in own)}</td><td>{len(linked)}</td></tr>')
    titles = {slug: title for slug, title, _ in layout.PARTS}
    link_sections = "".join(
        f'<details class="links-area" id="links-{area or "other"}"><summary>'
        f'{html.escape(titles.get(area, "Other statements"))} <span class="links-count">'
        f'({len(link_rows[area])} link{"s" * (len(link_rows[area]) != 1)})</span></summary>'
        + scroll_box('<table class="tag-index formal-table"><thead><tr><th>Tag</th><th>Statement</th>'
                     '<th>Link</th><th>Declarations</th></tr></thead><tbody>'
                     + "".join(link_rows[area]) + '</tbody></table>')
        + '</details>'
        for area in [s for s, _, _ in layout.PARTS if s in link_rows] + [None] * (None in link_rows))
    # Open all areas at once, or the one a link (#links-…) leads to.
    links_script = (
        '<script>{const b=document.querySelector("button.all-links"),'
        'd=[...document.querySelectorAll("details.links-area")];'
        'b.addEventListener("click",()=>{const o=b.dataset.open!=="1";d.forEach(x=>{x.open=o});'
        'b.dataset.open=o?"1":"";b.textContent=o?"fold them again":"open all areas";});'
        'const reveal=id=>{const t=id&&document.getElementById(id),x=t&&t.closest("details");'
        'if(x)x.open=true;};'
        'reveal(decodeURIComponent(location.hash.slice(1)));'
        'window.addEventListener("hashchange",()=>reveal(decodeURIComponent(location.hash.slice(1))));'
        'document.querySelectorAll(\'a[href^="#links-"]\').forEach(a=>a.addEventListener("click",'
        '()=>reveal(a.getAttribute("href").slice(1))));}</script>')
    credits = "".join(
        f'<li><a href="{html.escape(src["repository"])}">{html.escape(src["name"])}</a>, {html.escape(src["about"])}: '
        f'commit <a href="{html.escape(src["repository"])}/tree/{src["commit"]}">{src["commit"][:7]}</a> '
        f'({html.escape(str(src.get("date", "")))}), '
        f'<a href="{html.escape(src["licence_url"])}">{html.escape(src["licence"])}</a>.</li>'
        for src in F.sources.values() if src.get("kind") != "native")
    # The certificates of ModernMath's own Lean proofs (formal.read_certificates).
    cert_rows = []
    for label in sorted((l for l in CERTS if l in items), key=lambda l: items[l]["tag"]):
        c = CERTS[label]
        n = len(c.get("certified") or [])
        m = n + len(c.get("not_yet_proved") or [])
        coverage = f"{n} of {m}"
        scope = ("complete" if c["counts"] else c["correspondence"]) if c["current"] else "pending"
        review = "reviewed" if c["reviewed"] else "not yet reviewed"
        provenance = "verified at build" if c["authenticated"] else "not verified"
        state = (f'{html.escape(c.get("issued", "")[:10])}'
                 + (' <span class="lean-flag review-none">stale</span>' if c["stale"] else "")
                 + (' <span class="lean-flag review-none">inconsistent</span>'
                    if not c["stale"] and not c["consistent"] else ""))
        cert_rows.append(
            f'<tr><td><a href="tag/{items[label]["tag"]}.html#certificate">{items[label]["tag"]}</a></td>'
            f'<td>{html.escape(name_of(label))}</td><td>{provenance}</td><td>{coverage}</td><td>{scope}</td>'
            f'<td>{review}</td><td>{state}</td></tr>')
    cert_table = scroll_box(
        '<table class="tag-index cert-table"><thead><tr><th>Tag</th><th>Statement</th><th>Signed provenance</th>'
        '<th>Lean targets</th><th>Page coverage</th><th>Statement review</th><th>Issued</th></tr></thead><tbody>'
        + "".join(cert_rows) + '</tbody></table>') if cert_rows else '<p>None yet.</p>'
    # ModernMath's own Lean code: every declaration of formal/lean/ModernMath, with its
    # review by a person and its way upstream (formal/LEDGER.md, formal/upstream.yaml).
    native_rows = []
    nsrc = F.sources["modernmath"]
    order = {"ForMathlib": 0, "Defs": 1, "Statements": 2, "Proofs": 3}

    def native_key(it):
        # By entry, then its definitions, statements and proofs, in the order of the file.
        _, kind, rest = (it["file"].split("/", 2) + ["", ""])[:3]
        return (rest, order.get(kind, 4), it["line"])

    for it in sorted(F.native, key=native_key):
        review, upstream = formal.native_flags(it)
        stmts = ", ".join(f'<a href="tag/{items[x]["tag"]}.html">{items[x]["tag"]}</a>'
                          for x in it["labels"] if x in items) or "auxiliary"
        native_rows.append(
            f'<tr><td><a href="{html.escape(formal.source_url(nsrc, it))}"><code>{breakable(it["decl"], "._")}</code></a></td>'
            f'<td>{html.escape(it["kind"])}</td>'
            f'<td><code>{breakable(it["file"].removeprefix("ModernMath/"), "/")}</code></td>'
            f'<td>{stmts}</td><td>{formal.flags_html([review])}</td><td>{formal.flags_html([upstream])}</td></tr>')
    native_table = scroll_box(
        '<table class="tag-index native-table"><thead><tr><th>Declaration</th><th>Kind</th><th>File</th>'
        '<th>Statements</th><th>Review</th><th>Upstream</th></tr></thead><tbody>'
        + "".join(native_rows) + '</tbody></table>') if native_rows else '<p>None yet.</p>'
    provenance = "".join(
        f'<li>{formal.flags_html([(f"prov-{k}", name, about, None)])}: {html.escape(about)}.</li>'
        for k, (name, about) in formal.PROVENANCE.items())
    phrases = "".join(f'<li><span class="lean-badge {k}">{v}</span>: {html.escape(MATCH_HELP[k])}</li>'
                      for k, v in formal.MATCHES.items())
    nodes = frag(
        '<h1>Formalisation</h1>'
        '<p>Some statements of this encyclopaedia have been formalised: stated, and usually proved, '
        'in a proof assistant, whose kernel checks every step. Below each such statement a line '
        '<b>Lean</b> names the declarations that formalise it, with links to their documentation '
        'and to their source; the statement\'s tag page says more about them. ModernMath does not '
        'copy external code. It links to each library at the commit named below. '
        'Only links to Mathlib and Tau Ceti count towards coverage. The Linked column '
        'includes all libraries. The area table excludes examples and remarks. '
        'A result formalised as stated or in greater generality in Mathlib or Tau Ceti '
        'is flagged <span class="status-badge '
        'st-certified">Certified</span> (<a href="status.html">flags of the results</a>), and has a '
        'full green outline in the proof trees and the dependency graphs by area. A result that '
        'ModernMath\'s own Lean code proves has a <a href="#certificates">certificate</a>.</p>'
        '<p>Every link was checked by hand, by reading the declaration against the statement, at '
        'the commit of the library named below; the note with each link says how they differ. A '
        'link says one of the following.</p>'
        f'<ul>{phrases}</ul>'
        '<h2>By area</h2>'
        + scroll_box('<table class="tag-index"><thead><tr><th>Area</th><th>Statements</th>'
                     '<th>Formalised</th><th>Partly</th><th>Linked</th></tr></thead><tbody>'
                     + "".join(part_rows) + '</tbody></table>') +
        '<h2 id="links">All links</h2>'
        '<p class="fold-note">The links are folded by area: click an area to open it, or '
        '<button type="button" class="all-links">open all areas</button></p>'
        + link_sections + links_script +
        '<h2 id="certificates">Certificates</h2>'
        '<p>ModernMath\'s own Lean proofs are checked by machine at every change to its Lean '
        'library: <code>lake comparator --paranoid</code> verifies that each Lean theorem of a '
        'proof file proves exactly its statement in the statement file, using only the axioms '
        '<code>propext</code>, <code>Quot.sound</code>, and <code>Classical.choice</code>, and '
        'Lean\'s kernel and the other checkers bundled with Lean accept it. Each result whose '
        'Lean statements pass gets a certificate, signed with GitHub\'s build provenance, that '
        'records them, the checks, and the commits it was issued at; its tag page shows it and '
        'says how to check it again, on a computer of your own or, without installing anything, '
        f'with the workflow <a href="{REPO}/blob/main/.github/workflows/recheck.yml">Check a '
        'certificate again</a> run from a fork of ModernMath on GitHub. A certificate makes the '
        'result <span class="status-badge '
        'st-certified">Certified</span> once it covers all the Lean statements of the result, '
        'these give the whole result (formal/native-coverage.json), an independent person has read '
        'them against the encyclopaedia (formal/reviews.yaml), its signed '
        'provenance is verified when the site is built, and it agrees with the repository (its '
        'tag, declarations, statements and configuration). These are separate facts, shown '
        'separately: the provenance says who issued it, the comparison that the proofs prove the '
        'Lean statements, the targets how many of them are proved, the coverage how much of the '
        'result they give, and the review whether an independent person agrees that they say what '
        'the result says. When its Lean files, the Lean toolchain or the pins of Mathlib or Tau Ceti '
        'change, a certificate is <span class="lean-flag review-none">stale</span> and counts for '
        'nothing until the workflow issues a new one.</p>' + cert_table +
        '<h2 id="provenance">Where the Lean code comes from</h2>'
        '<p>Every declaration of Lean code shown on these pages carries a flag that says where '
        'it comes from.</p>'
        f'<ul>{provenance}</ul>'
        '<p>ModernMath\'s own code carries two more flags. The first says whether a person has '
        'read it against the encyclopaedia: <span class="lean-flag review-none">not reviewed by a '
        'person</span> or <span class="lean-flag review-done">reviewed by …</span>, from the '
        'reviews recorded in formal/reviews.yaml, which go back to <span class="lean-flag '
        'review-none">changed since its review</span> when the code changes. The second says how '
        'far it has gone towards the library it is meant for: the files of '
        '<code>ModernMath/ForMathlib/</code> towards Mathlib, those of the pages towards a Tau '
        'Ceti roadmap, as a <span class="lean-flag upstream-candidate">candidate</span>, then '
        '<span class="lean-flag upstream-revising">being revised</span>, <span class="lean-flag '
        'upstream-proposed">proposed</span> and <span class="lean-flag upstream-accepted">accepted'
        '</span>, as recorded in formal/upstream.yaml. Both are read again at every build.</p>'
        '<h2 id="native">ModernMath\'s own Lean code</h2>'
        '<p>The declarations of ModernMath\'s Lean library (formal/lean), released under the '
        'Apache License 2.0, as the ledger of the Lean code (formal/LEDGER.md) lists them. A '
        'theorem appears twice when its proof file repeats the statement of its statement '
        'file.</p>'
        '<p>The library describes itself in <a href="'
        f'{REPO}/blob/{BRANCH}/formal/lean/formalization.yaml">formal/lean/formalization.yaml</a>, '
        'in the <a href="https://github.com/mathlib-initiative/formalization.yaml">formalization.yaml'
        '</a> format: what it formalises, how much of it is proved, which axioms it uses, how it '
        'was written, and how far a person has reviewed it.</p>' + native_table +
        '<h2>Sources and credits</h2>'
        '<p>The links point to the following works, at the commits named. ModernMath copies '
        'none of their Lean code. Each declaration links to its documentation when available and to its '
        'source file, where its copyright notice and authors are.</p>'
        f'<ul>{credits}</ul>'
        f'<p>How the links are kept and checked, and how to add one: '
        f'<a href="{REPO}/blob/{BRANCH}/formal/README.md">formal/README.md</a>.</p>')
    if lean_svg:  # drawn with the tag pages above
        nodes += frag(
            '<h2>How the formalisations depend on each other</h2>'
            '<p class="tree-note">An arrow from one statement to another means that, in Lean, the '
            'formalisation of the second depends on that of the first, directly or through other '
            'declarations. A solid arrow is also a dependency in this encyclopaedia; a dashed one '
            'is a dependency of the formal proof only. Click a node for its formalisation.</p>')
        wrap = soup.new_tag("div")
        wrap["class"] = ["graph-wrap"]
        wrap.append(BeautifulSoup(lean_svg, "html.parser"))
        nodes.append(wrap)
    set_main(soup, nodes, "Formalisation")
    add_chrome(soup, 0)
    (SITE / "formalisation.html").write_text(str(soup), encoding="utf-8", newline="\n")

    # The flags of the results: what each means, how many, and which.
    soup = copy.deepcopy(pages["index.html"])
    flagged = {l: STATUS.get(l) for l in items if l in STATUS}
    rows = []
    for slug, title, _ in layout.PARTS:
        own = [l for l in flagged if l in locs and f"entries/{slug}/" in locs[l][0]]
        if own:
            rows.append(f'<tr><td>{html.escape(title)}</td><td>{len(own)}</td>'
                        + "".join(f'<td>{sum(flagged[l] == k for l in own)}</td>' for k in result_status.ORDER)
                        + f'<td>{sum(flagged[l] is None for l in own)}</td></tr>')
    rows.append(f'<tr><td><b>All</b></td><td><b>{len(flagged)}</b></td>'
                + "".join(f'<td><b>{sum(v == k for v in flagged.values())}</b></td>' for k in result_status.ORDER)
                + f'<td><b>{sum(v is None for v in flagged.values())}</b></td></tr>')

    def flag_list(key, heading):
        labels = sorted((l for l, v in flagged.items() if v == key), key=lambda l: items[l]["tag"])
        lis = "".join(f'<li><a href="tag/{items[l]["tag"]}.html">Tag {items[l]["tag"]}</a>: '
                      f'{html.escape(name_of(l))}</li>' for l in labels)
        return (f'<details><summary>{heading} ({len(labels)})</summary><ul class="flag-list">{lis}</ul>'
                '</details>') if labels else ""
    meaning = "".join(f'<li><span class="status-badge st-{k}" style="margin-left:0">{result_status.NAME[k]}</span> '
                      f'{html.escape(result_status.HELP[k])}.</li>' for k in result_status.ORDER)
    nodes = frag(
        '<h1>Flags of the results</h1>'
        '<p>A theorem, proposition, lemma, or corollary may carry a flag that says what evidence is '
        'recorded here for it. The flag stands next to the statement, on its tag page, and in the map of '
        'its sub-area, and colours its outline in the proof trees and the dependency graphs by area:</p>'
        f'<ul>{meaning}</ul>'
        '<p>The flag is read off the sources at every build. A result is certified when one of its '
        '<a href="formalisation.html">links to Mathlib or Tau Ceti</a> formalises it as stated or in greater '
        'generality, or when ModernMath\'s own Lean code proves it with a '
        '<a href="formalisation.html#certificates">certificate</a> whose Lean statements a person '
        'has reviewed. Otherwise the works its statement cites decide: if any of them is a preprint or '
        'a manuscript, the result is flagged as a preprint, since part of it is not yet published; '
        'if they are all journal articles, books, or chapters of books, it is flagged as published. '
        'Works that its sources name for another name, another meaning, other hypotheses, or a flawed '
        'proof do not count. '
        'The Stacks Project, which is only online, is passed over where a published work is cited '
        'beside it, and counts as a preprint where none is. '
        'A result whose statement cites nothing takes the flag of the works its proof cites. Some '
        'results have no flag, such as the short consequences proved here and attributed to no work. '
        'A formalisation note says which parts or special cases a linked declaration covers. When a preprint is '
        'published, its bibliography entry becomes a journal article, and the results that rest on '
        'it change flag at the next build. The editor can set the flag of a result whose sources do '
        f'not decide it, or take away a flag that would mislead, with the reason (<a href="{REPO}/blob/{BRANCH}/references/status.yaml">'
        'references/status.yaml</a>); its tag page then gives the reason.</p>'
        '<h2>By area</h2>'
        '<table class="tag-index status-table"><thead><tr><th>Area</th><th>Results</th>'
        + "".join(f'<th>{result_status.NAME[k]}</th>' for k in result_status.ORDER)
        + '<th>No flag</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table>'
        '<h2>The results, flag by flag</h2>'
        + "".join(flag_list(k, result_status.LONG[k]) for k in result_status.ORDER)
        + flag_list(None, "No flag, such as the consequences proved here and attributed to no work")
        + f'<p>How the flags are computed: <a href="{REPO}/blob/{BRANCH}/latex/tools/status.py">'
        'latex/tools/status.py</a>.</p>')
    set_main(soup, nodes, "Flags of the results")
    add_chrome(soup, 0)
    (SITE / "status.html").write_text(str(soup), encoding="utf-8", newline="\n")

    # The dependency graph of the areas, drawn with the tag pages above.
    soup = copy.deepcopy(pages["index.html"])
    set_main(soup, frag(area_overview.page(sources, svg)), "Dependency graph of the areas")
    soup.find("div", class_="content-wrapper")["class"] = ["content-wrapper", "wide"]
    add_chrome(soup, 0)
    (SITE / "graph.html").write_text(str(soup), encoding="utf-8", newline="\n")

    # In the place of the plugin's graph of all the statements, which stopped the browser for
    # minutes, a page that leads to the interactive graphs.
    soup = copy.deepcopy(pages["index.html"])
    set_main(soup, frag(area_overview.interactive(sources)), "Interactive dependency graphs")
    add_chrome(soup, 0)
    (SITE / "dep_graph_document.html").write_text(str(soup), encoding="utf-8", newline="\n")

    # The interactive proof tree of the whole encyclopaedia, next to the LaTeX
    # version: _site/proof-tree/ when this is _site/latex/, and the proof trees of
    # the main results, drawn as on the tag pages, at _site/proof-tree/main/.
    out = SITE.resolve().parent / "proof-tree" / "index.html"
    tree_legend = "".join(f'<span><i style="background:{c}"></i>{k}</span>'
                          for k, c in KIND_FILL.items() if k != "Lemma")
    tree_legend += ('<span><i class="cited"></i>Cited result</span>'
                    '<span><i class="this"></i>The main result</span>')
    import proof_groups
    groups = proof_groups.classify(sources)
    wrapper_of, page_of_proof, proof_parts = proof_tree_page.rendered_proofs(
        sources, groups, pages, page_of_file)
    count = proof_tree_page.write(
        out, items, {l: it["uses"] for l, it in items.items()},
        {l: it["uses_proof"] for l, it in items.items()}, cites, bib, pages, locs,
        ROOT.parent / "myst", KIND_ABBR,
        trees=main_trees.get,
        legend=tree_legend + STATUS_LEGEND, labels=label_of_page, formal_of=formal_of,
        status_of=lambda label: STATUS.get(label), too_large=too_large_tree,
        quoted=quoted, proof_parts=proof_parts)
    print("interactive proof tree: %d nodes, %d dependencies, %d main results, in %s" % (count + (out,)))

    # The box after every statement on its page, as on the MyST site (block() in
    # myst/tools/site_map.py): the flag of a result, and folded under it what the statement
    # and its proof use, what uses it, its formalisations, its sources and the links to its
    # other views.
    # (Added last, so that tag pages and the proof tree pages, which copy the statements, do
    # not repeat it; the flag was in the heading of the statement for them.)
    place = {s["label"]: i for i, s in enumerate(sources["statements"])}  # in document order

    def ref(label):
        it = items[label]
        return (f'<a href="{it["page"]}#{label}">'
                f'{KIND_ABBR.get(it["kind"], it["kind"])}&nbsp;{it["num"]}</a>')

    def listing(labels, label):
        keys = sorted({l for l in labels if l in items and l != label}, key=lambda l: place.get(l, len(place)))
        shown = ", ".join(ref(l) for l in keys[:LONGEST_LIST])
        if len(keys) > LONGEST_LIST:
            shown += f', <a href="tag/{items[label]["tag"]}.html">and {len(keys) - LONGEST_LIST} more</a>'
        return shown

    # The figures that illustrate each statement's proof (\\illustrates in the sources).
    illustrated = {}
    for f in sources["figures"]:
        for target in f["illustrates"]:
            if f["label"] in items:
                illustrated.setdefault(target, []).append(f["label"])

    on_page = {name: by_id(pages[name]) for name in labels_on}
    for label, it in items.items():
        if it["kind"] in NOT_STATEMENTS:
            continue
        el = on_page[it["page"]].get(label)
        nxt = el.find_next_sibling() if el else None
        if not el or (nxt is not None and "dep-links" in (nxt.get("class") or [])):
            continue
        rows = []
        if inputs := listing(it["uses"], label):
            rows.append(f"<b>Uses</b> {inputs}")
        if len(parts := groups.get(label, [])) > 1:
            for part in parts:
                inputs = listing(part["uses"], label) or "No direct inputs listed."
                title = html.escape(part["title"])
                rows.append(f'<b>Route {part["route"]}, P{part["index"]} ({title})</b> {inputs}')
        elif inputs := listing(parts[0]["uses"] if parts else it["uses_proof"], label):
            rows.append(f"<b>Its proof uses</b> {inputs}")
        if users := listing(used_by[label], label):
            rows.append(f"<b>Used by</b> {users}")
        # (Every proof is shown under its statement, so no link to it is needed here.)
        last = []
        figs = [f'<a href="{items[fig]["page"]}#{html.escape(fig)}">Fig.&nbsp;{items[fig]["num"]}</a>'
                for fig in illustrated.get(label, [])]
        if figs:
            last.insert(0, "Illustrated in " + layout.series(figs))
        last.append(f'<a href="../proof-tree/#tree={html.escape(label)}">Proof tree</a>')
        last.append(f'<a href="../explore/#tag={it["tag"]}">Explore</a>')
        if label in file_of and depgraph.has_graph(file_of[label]):
            last.append(f'<a href="{html.escape(depgraph.graph_url(file_of[label], label, base=".."))}">'
                        'Dependency graph</a>')
            last.append(f'<a href="{html.escape(atlas.atlas_url(label=label, base=".."))}">Atlas</a>')
        last.append(f'<a href="tag/{it["tag"]}.html">Tag {it["tag"]}</a>')
        code = ""
        lean = label in F.links
        if lean:
            rows.append(lean_row(label))
            code = lean_code_details(label)
        cert = label in CERTS and CERTS[label]["current"]
        if cert:
            rows.append(certificate_row(label))
        rows += [f"<b>{title}</b> {row}" for title, row in sources_of(label)]
        rows.append(" · ".join(last))
        # Folded, as on the MyST site (myst/tools/site_map.py): readers open it when they
        # want it, and programs read it in the page as it is.
        st = STATUS.get(label)
        flag = (f'<p class="flag"><a class="status-badge st-{st}" href="status.html" title="'
                f'{html.escape(result_status.HELP[st])}">{result_status.LONG[st]}</a></p>') if st else ""
        for badge in el.select("div[class$=_thmheading] > .status-badge"):
            badge.decompose()
        nav = frag(f'<nav class="dep-links{f" flag-{st}" if st else ""}" '
                   f'aria-label="Links for {html.escape(site_map.untex(name_of(label)))}">{flag}'
                   f'<details class="mm-fold"><summary>{site_map.links_summary(lean or cert, sources_of(label))}</summary>'
                   '<div class="mm-body">' + "".join(f"<p>{r}</p>" for r in rows) + code
                   + "</div></details></nav>")
        el.insert_after(nav[0])

    # Every proof is shown under its statement, folded (click its heading to open
    # it), so that the statements can be scanned; the MyST site does the same
    # (myst/tools/site_map.py). A proof that the sources give elsewhere (a proof that
    # a preprint gives after the lemmas it uses) is moved under its statement, and a
    # short note stays where it was. A proof cites the statements it uses by link, as
    # everywhere in ModernMath.
    src = sources
    # The proofs given away from their statements, moved under them.
    moved = 0
    immediate = {p["target"]: i for i, p in enumerate(src["proofs"]) if p["follows"]}
    for target, found in site_map.relocated(src).items():
        if target not in items:
            continue
        here = items[target]["page"]
        el = pages[here].find(id=target)
        if el is None:
            continue
        after = el.find_next_sibling()
        anchor = after if after is not None and "dep-links" in (after.get("class") or []) else el
        attached = immediate.get(target)
        for i, p in found:
            if attached is not None and attached < i:
                anchor = wrapper_of[attached]
                attached = None
            w = wrapper_of.get(i)
            if w is None:
                continue
            there = page_of_proof[i]
            note = frag(f'<div class="moved-proof"><p>The proof of {ref(target)} is shown under its '
                        f'statement (<a href="{html.escape(here)}#{html.escape(w.get("id", target))}">open it</a>).'
                        '</p></div>')[0]
            if there != here:
                # Links to the old place still lead somewhere: the note keeps the ids.
                for k, old in enumerate(([w] if w.get("id") else []) + w.find_all(id=True)):
                    if k == 0:
                        note["id"] = old["id"]
                    else:
                        note.append(frag(f'<span id="{html.escape(old["id"])}"></span>')[0])
                for a in w.find_all(href=True):
                    if a["href"].startswith("#"):
                        a["href"] = there + a["href"]
            w.insert_before(note)
            w.extract()
            anchor.insert_after(w)
            anchor = w
            page_of_proof[i] = here
            for a in el.select(".thm_header_hidden_extras a.proof[href]"):
                if a["href"].endswith("#" + w.get("id", "")):
                    a["href"] = f'{here}#{w["id"]}'
            moved += 1
    print(f"moved {moved} proofs under their statements")

    # Fold every proof: a dropdown like the others, which opens without a script, when a
    # reader searches the page and from the keyboard.
    folded, folded_pages = 0, set()
    for i, w in wrapper_of.items():
        w.name = "details"
        w["class"] = w.get("class", []) + ["folded", "mm-fold"]
        head = w.find("div", class_="proof_heading", recursive=False)
        head.name = "summary"
        arrow = head.find("span", class_="expand-proof")
        if arrow is not None:
            arrow.decompose()
        folded += 1
        folded_pages.add(page_of_proof[i])
    note_row = ('Every proof is folded under its statement: click “Proof” to open one, '
                'or <button type="button" class="all-proofs">open all proofs</button>')
    for stem, name in page_of_file.items():
        soup = pages.get(name)
        if soup is None or name not in folded_pages:
            continue
        main_text = soup.find("div", class_="main-text")
        if main_text is not None and not soup.find("p", class_="fold-note"):
            where = main_text.find("h1")
            if where is not None:
                where.insert_after(frag(f'<p class="fold-note">{note_row}</p>')[0])
        script = soup.new_tag("script")
        script.string = (
            'document.addEventListener("DOMContentLoaded",function(){'
            'var b=document.querySelector("button.all-proofs");'
            'if(b)b.addEventListener("click",function(){var open=b.dataset.open!=="1";'
            'document.querySelectorAll("details.proof_wrapper").forEach(function(w){w.open=open});'
            'b.dataset.open=open?"1":"";b.textContent=open?"fold them again":"open all proofs";});'
            'function reveal(id){var t=id&&document.getElementById(id),shut=false;'
            'for(var d=t&&t.closest("details");d;d=d.parentElement.closest("details"))'
            'if(!d.open){d.open=true;shut=true;}if(shut)t.scrollIntoView();}'
            'function revealHash(){try{reveal(decodeURIComponent(location.hash.slice(1)))}catch(e){if(!(e instanceof URIError))throw e;}}'
            'revealHash();window.addEventListener("hashchange",revealHash);'
            'document.querySelectorAll("a.proof[href], .moved-proof a[href]").forEach(function(a){'
            'a.addEventListener("click",function(){reveal(a.getAttribute("href").split("#")[1])})});'
            '});')
        soup.body.append(script)
    print(f"folded {folded} proofs, on {len(folded_pages)} pages")

    # Interactive figures: a figure fig:NAME is followed by the widget
    # myst/widgets/NAME.mjs when there is one, as on the MyST site (tools/site_map.py).
    for soup in pages.values():
        for fig in soup.find_all("figure", id=True):
            name = fig["id"].split(":", 1)[-1]
            widget = ROOT.parent / "myst" / "widgets" / f"{name}.mjs"
            if not fig["id"].startswith("fig:") or not widget.exists() \
                    or soup.find(id=f"widget-{name}"):
                continue
            (SITE / "widgets").mkdir(exist_ok=True)
            shutil.copy(widget, SITE / "widgets" / widget.name)
            block = frag(f'<div class="enc-widget" id="widget-{name}"></div>'
                         f'<script type="module">import w from "./widgets/{widget.name}";'
                         f'w.render({{model:{{get:()=>undefined}},'
                         f'el:document.getElementById("widget-{name}")}});</script>')
            for node in reversed(block):
                fig.insert_after(node)

    # The map of the encyclopaedia on the front page, drawn by a widget
    # (myst/widgets/encyclopaedia-map.mjs).
    widget = ROOT.parent / "myst" / "widgets" / "encyclopaedia-map.mjs"
    if widget.exists():
        (SITE / "widgets").mkdir(exist_ok=True)
        shutil.copy(widget, SITE / "widgets" / widget.name)
        data = json.dumps(site_map.map_data(site_map.read(ROOT)), ensure_ascii=False)
        data = data.replace("</", "<\\/")
        front = pages["index.html"]
        title = front.find("div", class_="titlepage")
        block = frag(
            '<h2 class="map-title">Map of ModernMath</h2>'
            '<div id="encyclopaedia-map" style="max-width:1180px"></div>'
            f'<script type="application/json" id="encyclopaedia-map-data">{data}</script>'
            '<script type="module">import map from "./widgets/encyclopaedia-map.mjs";'
            'const data=JSON.parse(document.getElementById("encyclopaedia-map-data").textContent);'
            'map.render({model:{get:k=>k==="data"?data:undefined},el:document.getElementById("encyclopaedia-map")});'
            '</script>')
        if title and not front.find(id="encyclopaedia-map"):
            for node in reversed(block):
                title.insert_after(node)
            wrapper = front.find("div", class_="content-wrapper")
            if wrapper:
                wrapper["class"] = ["content-wrapper", "wide"]
        print("map of the encyclopaedia on the front page")

    # The root of the tree of ModernMath is the home page: under its section on the
    # tree, list the children of the root, the areas of MSC2020 (msc/tools/pages.py).
    heading = None
    for name, soup in pages.items():
        heading = next((h for h in soup.find_all(re.compile(r"^h[1-6]$"))
                        if h.get_text(" ", strip=True).endswith("The tree of ModernMath")), None)
        if heading:
            break
    if heading and not heading.find_next(class_="msc-areas"):
        para = heading.find_next("p")
        for node in reversed(frag(msc_pages.areas_html())):
            (para or heading).insert_after(node)
        print(f"areas of MSC2020, the children of the root, in {name} (the front matter)")
    else:
        print("no section 'The tree of ModernMath' in the front matter: areas of MSC2020 not listed")

    # Each entry is a node of the tree (rank 4): above its title, the path from the root
    # down to the subject of its primary MSC2020 code; under it, its codes and its graph.
    first_page = {}
    for label, it in items.items():
        if it["kind"] == "Page" and label in locs:
            path, line = locs[label]
            stem = path[len("latex/entries/"):-len(".tex")]
            if stem in tree.entries and (stem not in first_page or line < first_page[stem][1]):
                first_page[stem] = (label, line)
    placed = 0
    for stem, (label, _) in first_page.items():
        main_text = pages[items[label]["page"]].find("div", class_="main-text")
        heading = main_text.find(["h1", "h2"]) if main_text else None
        if not heading or main_text.find("p", class_="msc-path"):
            continue
        place_entry(heading, tree, stem)
        placed += 1
    print(f"place in the tree of ModernMath on {placed} of the {len(tree.entries)} pages under a subject")

    # The introduction of each area that holds entries, and so has a graph, has the same
    # dropdown, for the area.
    placed = 0
    for part, _, _ in layout.PARTS:
        soup = pages.get(page_of_file.get(f"{part}/00-about"))
        main_text = soup.find("div", class_="main-text") if soup else None
        heading = main_text.find(["h1", "h2"]) if main_text else None
        if heading and depgraph.area_has_graph(part):
            place_area(heading, tree, part)
            placed += 1
    print(f"codes and dependency graph in the introductions of {placed} areas")

    # The foot of every page, folded: its History, then its References (page_foot).
    changed = dates.modified()
    feet = 0
    for stem, name in page_of_file.items():
        main_text = pages[name].find("div", class_="main-text")
        if not main_text.find("details", class_="mm-foot"):
            page_foot(stem, main_text, works, changed)
            feet += 1
    print(f"References folded at the foot of {feet} pages")

    # Each entry, and each area, is also a page of the MyST version.
    print(f"{name_twins(pages, page_of_file)} pages name their page in the MyST version as the canonical one")

    (SITE / "styles" / "encyclopaedia.css").write_text(CSS + formal.highlight_css(".lean-code pre") + "\n",
                                                       encoding="utf-8", newline="\n")
    for name, soup in pages.items():
        # Browser tabs and tooltips (such as those of the arrows to the previous and
        # next pages) show titles as they are, so write their maths in Unicode.
        if soup.title and soup.title.string:
            soup.title.string = site_map.untex(soup.title.string)
        for el in soup.find_all(title=True):
            el["title"] = site_map.untex(el["title"])
        (SITE / name).write_text(str(soup), encoding="utf-8", newline="\n")
    print(f"{len(items)} tagged items, {len(pages)} pages, tag pages in {SITE / 'tag'}")


if __name__ == "__main__":
    main()
