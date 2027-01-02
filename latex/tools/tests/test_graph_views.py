"""Exercise both graph viewers and the static proof tree with overlapping inputs.

For UI tests, run python latex/tools/tests/test_graph_views.py --fixture SITE
and open /proof-tree/#tag=000C under that test site's root.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

import depgraph  # noqa: E402
import proof_tree_page  # noqa: E402
import site_map  # noqa: E402
import test_page_graph  # noqa: E402


# A -> C is declared twice and also implied by A -> B -> C.
# E -> C is a path only when D is hidden. The citation is both direct and indirect.
LABELS = ["thm:a", "thm:b", "thm:c", "def:d", "thm:e"]
TAGS = {label: "000" + label[-1].upper() for label in LABELS}
STATEMENT = {"thm:b": ["thm:a"], "thm:c": ["thm:a", "def:d"], "def:d": ["thm:e"]}
PROOF = {"thm:c": ["thm:a", "thm:b"]}
CITES = {label: [("Book", "Theorem 1")] for label in ["thm:b", "thm:c"]}
BIB = {"Book": ("bib.html#Book", "1")}
ITEMS = {label: dict(tag=TAGS[label], page="test.html", num=str(i), place=i, title="",
                     kind="Definition" if label == "def:d" else "Theorem",
                     uses=STATEMENT.get(label, []), uses_proof=PROOF.get(label, []))
         for i, label in enumerate(LABELS, 1)}


def fixture(site):
    page = "".join(f'<div id="{label}"><div class="theorem_thmcontent">Statement {i}</div></div>'
                   for i, label in enumerate(LABELS, 1))
    out = Path(site) / "proof-tree" / "index.html"
    with patch.object(proof_tree_page.layout, "myst_pages", return_value=[]):
        proof_tree_page.write(out, ITEMS, STATEMENT, PROOF, CITES, BIB,
                              {"test.html": BeautifulSoup(page, "html.parser")}, {}, site, {})
    return json.loads(out.with_name("graph.json").read_text(encoding="utf-8"))


def area():
    part = "03-mathematical-logic"
    stem = part + "/52-ordinals"
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "latex" / "entries" / (stem + ".tex")
        path.parent.mkdir(parents=True)
        path.write_text(r"""
\section{Ordinals}\label{sec:test}
\begin{theorem}\label{thm:old}\label{thm:a}A\end{theorem}
\begin{theorem}\label{thm:b}\uses{thm:a}B\end{theorem}
\begin{theorem}\label{thm:c}\uses{thm:a}C\end{theorem}
\begin{proof}\uses{thm:b}\end{proof}
\begin{proof}\proves{thm:c}\uses{thm:old}\end{proof}
""", encoding="utf-8")
        src = site_map.read(Path(tmp) / "latex", selection={stem: "03E10.1"})
        with patch.object(depgraph, "ROOT", Path(tmp)):
            return depgraph.area_data(src, {}, TAGS, part, "test")


class GraphViews(unittest.TestCase):
    def test_areas_read_raw_proofs_and_aliases(self):
        data = area()
        self.assertEqual(data["both"], [["thm:a", "thm:c"]])
        self.assertEqual(len(data["edges"]), 3)
        self.assertEqual(len(data["reduced"]), 2)

    @unittest.skipUnless(shutil.which("node"), "needs Node")
    def test_area_keeps_incident_arrows_in_both_directions(self):
        views = test_page_graph.PageGraphTest().views
        for fragment in ("#tag=000C", "#s=thm:c", "#tag=000A&dir=up", "#s=thm:b&dir=both"):
            view, = views(area(), fragment)
            self.assertEqual(view["full"].split("#")[1], fragment[1:])
            self.assertEqual(len(view["edges"]), 2 if "thm:b" in fragment else 3)

    def test_one_edge_per_pair(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = fixture(tmp)
        pairs = {(e["s"], e["t"]): e for e in data["edges"]}
        self.assertEqual(len(pairs), len(data["edges"]))
        self.assertTrue(pairs["thm:a", "thm:c"]["both"])
        self.assertEqual(pairs["thm:a", "thm:c"]["via"], "statement")
        self.assertEqual(pairs["thm:b", "thm:c"]["via"], "proof")
        self.assertEqual(pairs["cite:Book:Theorem 1", "thm:c"]["basis"], "cite")

    @unittest.skipUnless(shutil.which("dot"), "needs Graphviz")
    def test_static_direct_roles(self):
        with patch.object(sys, "argv", ["postprocess.py", "test-site"]):
            import postprocess
        uses = {k: set(v["uses"] + v["uses_proof"]) for k, v in ITEMS.items()}
        svg = postprocess.proof_tree_svg("thm:c", ITEMS, uses, CITES, BIB, str)
        self.assertIn("S+P: statement and proof", svg)
        self.assertIn("P: proof", svg)
        self.assertIn("S: statement", svg)
        self.assertEqual(svg.count('xlink:title="Cited result"'), 2)

    @unittest.skipUnless(shutil.which("node"), "needs Node")
    def test_tree_focus_selection_filters_and_roles(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = fixture(tmp)
        viewer = proof_tree_page.VIEWER.split('<script type="module">')[1].split('</script>')[0]
        program = "const data=" + json.dumps(data) + ";\n" + r"""
import assert from 'node:assert/strict';
const elements=new Map(),window={addEventListener(){}};
const document={
  querySelector(k){
    if(!elements.has(k))elements.set(k,{addEventListener(){},setAttribute(){},classList:{toggle(){}},
      getBoundingClientRect:()=>({width:960,height:640})});
    return elements.get(k);
  },
  getElementById:id=>document.querySelector('#'+id),querySelectorAll:()=>[],addEventListener(){},
  createElement:()=>({getContext:()=>({measureText:s=>({width:7*s.length})})})
};
class ResizeObserver{observe(){}}
const location=new URL("https://modernmath.com/proof-tree/#tag=000C");
const history={replaceState(_,__,to){location.href=new URL(to,location)}};
const fetch=async ()=>({ok:true,json:async()=>data});
""" + viewer + r"""
const visible=()=>G.E.map(e=>[e.s,e.t,role(e)].join(' '));
assert.equal(S.focus.id,'thm:c');
assert.ok(visible().includes('thm:a thm:c both'));
assert.ok(visible().includes('thm:e thm:c hid'));
assert.ok(visible().includes('cite:Book:Theorem 1 thm:c ci'));
assert.match($('#panel').innerHTML,/explore\/#tag=000C/);
assert.match($('#eg').innerHTML,/class="e both"/);
location.hash='#tree=thm:c&def=1&ext=0';fromHash();
assert.ok(visible().includes('def:d thm:c st'));
assert.ok(!visible().some(k=>k.includes('cite:')||k.endsWith('hid')));
assert.equal(location.hash,'#tree=thm:c&def=1&ext=0');
location.hash='#thm:a';fromHash();
assert.equal(S.focus,null);
assert.match($('#direct').innerHTML,/class="e both"/);
select('thm:b');
assert.equal($('#direct').innerHTML,'');
$('#f-dn').onclick();
assert.equal(location.hash,'#users=thm:b');
location.hash='#users=000A';fromHash();
assert.equal(S.focus.dir,'down');
assert.equal(S.focus.id,'thm:a');
$('#whole').onclick();
await new Promise(resolve=>setTimeout(resolve,10));
assert.equal(S.focus,null);
assert.equal(G.V.length,5);
assert.equal(G.E.length,5);
assert.ok(visible().includes('thm:a thm:c both'));
assert.match(location.hash,/def=1&aside=1&ext=0&all=1/);
fromHash();
assert.equal(G.E.length,5);
"""
        run = subprocess.run(["node", "--input-type=module"], text=True, encoding="utf-8",
                             capture_output=True, input=program)
        self.assertEqual(run.returncode, 0, run.stderr)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--fixture"]:
        fixture(sys.argv[2])
    else:
        unittest.main()
