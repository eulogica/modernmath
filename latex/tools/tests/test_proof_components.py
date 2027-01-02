"""Regression tests for multipart proof previews and bounded graph layout."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import proof_groups  # noqa: E402
import proof_tree_page as pt  # noqa: E402


TARGET = "thm:dlc-geo-thm-main"


def wrapper(pid, body):
    return BeautifulSoup(f'<div id="{pid}" class="proof_wrapper"><div class="proof_heading">{pid}</div>'
                         f'<div class="proof_content"><p>{body}</p></div></div>', "html.parser")


class ProofComponents(unittest.TestCase):
    def setUp(self):
        self.src = dict(proofs=[
            dict(file="a", line=20, target=TARGET, uses=["a", "b"],
                 text=r"[Proof of the geometric assertion of Theorem~\ref{thm:dlc-geo-thm-main}]"),
            dict(file="b", line=30, target=TARGET, uses=["c"],
                 text=r"[Proof of the remaining assertions of Theorem~\ref{thm:dlc-geo-thm-main}]")])
        self.pages = {"a.html": wrapper("first", "GEOMETRY"), "b.html": wrapper("last", "REST"),
                      "test.html": BeautifulSoup(f'<div id="{TARGET}"><div class="theorem_thmcontent">'
                                                 'Statement</div></div>', "html.parser")}
        self.by_file = {"b": "b.html", "a": "a.html"}
        self.groups = proof_groups.classify(self.src)

    def test_h0ch_separate_pages_no_backlinks(self):
        wrappers, locations, parts = pt.rendered_proofs(self.src, self.groups, self.pages, self.by_file)
        self.assertEqual(locations, {0: "a.html", 1: "b.html"})
        self.assertEqual(wrappers[0]["id"], "first")
        items = {key: dict(tag=tag, kind="Theorem", page="test.html", num=str(i), title="")
                 for i, (key, tag) in enumerate(zip([TARGET, "a", "b", "c"], ["H0CH", "H0CR", "H0CS", "H0B6"]))}
        with tempfile.TemporaryDirectory() as tmp, patch.object(pt.layout, "myst_pages", return_value=[]):
            pt.write(Path(tmp)/"index.html", items, {}, {TARGET: ["a", "b", "c"]}, {}, {},
                     self.pages, {}, Path(tmp), {}, proof_parts=parts)
            data = json.loads((Path(tmp)/"graph.json").read_text())
        node = next(n for n in data["nodes"] if n["tag"] == "H0CH")
        self.assertEqual([p["heading"] for p in node["proofs"]], ["first", "last"])
        self.assertEqual([(p["route"], p["title"], p["uses"], p["html"]) for p in node["proofs"]],
                         [(1, "Geometric assertion", ["a", "b"], "<p>GEOMETRY</p>"),
                          (1, "Remaining assertions", ["c"], "<p>REST</p>")])
        self.assertLess(node["proof"].index("GEOMETRY"), node["proof"].index("REST"))
        self.assertEqual({e["s"] for e in data["edges"] if e["t"] == TARGET}, {"a", "b", "c"})

    def test_missing_component_fails_closed(self):
        del self.pages["b.html"]
        with self.assertRaisesRegex(ValueError, "Missing rendered proof part"):
            pt.rendered_proofs(self.src, self.groups, self.pages, self.by_file)

    def test_legacy_links_deduplicate_without_overwriting_or_assigning_routes(self):
        links = BeautifulSoup('<div class="thm_header_hidden_extras"><a class="proof" href="a.html#first">'
                              '</a><a class="proof" href="a.html#first"></a></div>', "html.parser")
        elements = {k: pt.by_id(v) for k, v in self.pages.items()}
        self.assertEqual(pt.proof_previews(TARGET, links, {}, elements, set(), {}), ("<p>GEOMETRY</p>", []))
        links.div.append(links.new_tag("a", attrs={"class": "proof", "href": "b.html#last"}))
        _, parts = pt.proof_previews(TARGET, links, {}, elements, set(), {})
        self.assertEqual([(p["route"], p["html"]) for p in parts], [(None, "<p>GEOMETRY</p>"), (None, "<p>REST</p>")])

    def test_previews_roundtrip_with_full_export(self):
        nodes = [dict(id=str(i), proof="proof", html="statement") for i in range(501)]
        nodes[0]["proofs"] = self.groups[TARGET]
        data = dict(nodes=nodes, edges=[])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pt.write_reader(root/"index.html", data)
            self.assertEqual(data, json.loads((root/"graph.json").read_text()))
            self.assertIn("fetch('./index.json')", (root/"index.html").read_text())
            index = json.loads((root/"index.json").read_text())
            for i in (0, 64, 500):
                node = index["nodes"][i]
                key = node.pop("preview")
                raw = (root/"previews"/f"{key}.json").read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(), key)
                self.assertEqual(node, {"id": str(i)})
                self.assertEqual({**node, **json.loads(raw)[str(i)]}, nodes[i])

    @unittest.skipUnless(shutil.which("node"), "node unavailable")
    def test_reader_distinguishes_routes_and_bounds_large_selections(self):
        js = pt.VIEWER[pt.VIEWER.index("function visibleBase"):pt.VIEWER.index("function layout(")]
        js += pt.VIEWER[pt.VIEWER.index("function proofBlocks"):pt.VIEWER.index("function panel()")]
        subprocess.run(["node", "-e", js + """
            const assert=require('assert'),esc=String,chip=String;
            const proofs=[1,1].map((route,i)=>({index:i+1,route,uses:[],html:'text'}));
            assert(proofBlocks({proofs}).includes('Part 2 of 2'));
            assert(!proofBlocks({proofs}).includes('Route 2'));
            proofs[1].route=2;
            assert(proofBlocks({proofs}).includes('Route 2'));
            assert(!proofBlocks({proofs}).includes('Part 1 of 2'));
            const S={focus:{id:'J0A9',dir:'up'},sel:'J0A9'},users={},deps={},mains=[];
            const D={nodes:[{id:'J0A9'},...Array.from({length:1800},(_,i)=>({id:'n'+i}))]};
            const N=new Map(D.nodes.map(n=>[n.id,n]));
            deps.J0A9=D.nodes.slice(1).map(n=>({s:n.id,t:'J0A9'}));
            const g=graph();
            assert.equal(g.scope,1801);
            assert(g.V.length<=500 && g.E.length>0);
            assert.equal(deps.J0A9.length,1800);
            D.nodes.push({id:'outside',fam:'external'},{id:'alone',fam:'aside'});
            D.edges=[...deps.J0A9,{s:'outside',t:'J0A9',basis:'cite'}];
            Object.assign(S,{def:true,aside:true,ext:false,all:true});
            assert.equal(graph().scope,1801); // a focused view stays bounded
            S.focus=null;
            const whole=graph();
            assert.equal(whole.V.length,1802);
            assert(whole.V.some(n=>n.id==='alone'));
            assert.deepEqual(whole.E,deps.J0A9);
            assert.equal(whole.scope,undefined);
        """], check=True)


if __name__ == "__main__":
    unittest.main()
