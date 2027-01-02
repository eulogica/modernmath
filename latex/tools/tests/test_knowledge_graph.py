"""Check source identity, compatibility and failure cases for the graph export."""
import graphlib
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import knowledge_graph as kg
import layout
import page_tags
import search
import site_map


class GraphSources(unittest.TestCase):
    def setUp(self):
        self.meta = kg.metadata()
        self.src = site_map.read(layout.LATEX, selection=kg.sample(self.meta))
        self.tags = search.read_tags()

    def graph(self, rules=None):
        return kg.build(self.src, self.tags, self.meta, page_tags.read_keywords(), "a"*40, True, rules=rules)

    def test_case_normalisation_preserves_uniqueness_check(self):
        texts = ":label: lem-qo-MSW\n:label: lem-qo-msw\n:label: prop-gex-exact-range-fiber-A\n"
        anchors = kg.myst_anchors(texts)
        self.assertEqual(anchors[layout.myst_id("lem:qo-MSW")], 2)
        self.assertEqual(anchors[layout.myst_id("prop:gex-exact-range-fiber-A")], 1)

    def test_direct_roles_and_anchors(self):
        g = self.graph()
        kg.check_sources(g)
        edges = {(a, b): roles for a, b, roles in g["edges"]}
        self.assertEqual(edges["93IM", "93IN"], ["S"])
        self.assertIn("P1", edges["93G3", "93IN"])
        self.assertIn("P1", edges["93G3", "93IM"])
        for pre in ("1008", "5004"):
            self.assertEqual(edges[pre, "5014"], ["S", "P1"])
            self.assertEqual(g["nodes"][pre]["page"], -1)
        self.assertIn("93KG", g["nodes"])
        self.assertNotIn("certified", g["nodes"]["93KG"])
        for i, p in enumerate(g["pages"]):
            tex = (layout.LATEX / "entries" / (p["stem"] + ".tex")).read_text(encoding="utf-8").splitlines()
            myst = (layout.ROOT / layout.myst_rel(p["stem"])).read_text(encoding="utf-8")
            anchors = [layout.myst_id(x) for x in re.findall(r"^\s*:label:\s*(\S+)", myst, re.M)]
            for n in g["nodes"].values():
                if n["page"] == i:
                    self.assertIn("\\begin{" + n["kind"] + "}", tex[n["line"] - 1])
                    self.assertEqual(anchors.count(layout.myst_id(n["label"])), 1, n["label"])
            for proof in g["proofs"]:
                if proof["page"] == i:
                    self.assertIn("\\begin{proof}", tex[proof["line"] - 1])

    def test_distinct_and_relocated_proofs(self):
        self.src["proofs"].append(dict(target="prop:cantor-normal-form-comparison",
                                      file=self.src["entries"][0]["file"], line=20,
                                      uses=[self.graph()["nodes"]["93G3"]["label"]]))
        with self.assertRaisesRegex(ValueError, "Classify"):
            self.graph()
        target = "prop:cantor-normal-form-comparison"
        blocks = [p for p in self.src["proofs"] if p["target"] == target]
        for i, p in enumerate(blocks):
            p["text"] = f"[Case {i+1}]"
        g = self.graph({target: [dict(title=s, heading=s, route=1) for s in ("Case 1", "Case 2")]})
        self.assertEqual(g["proofs"][-1], dict(target="93IN", index=2, page=0, line=20, route=1,
                                             title="Case 2"))
        self.assertIn(["93G3", "93IN", ["P1", "P2"]], g["edges"])

    def test_refuse_unknown_missing_duplicate_and_cyclic(self):
        a, b = [s["label"] for s in self.src["statements"][:2]]
        tag = self.tags.pop(b)
        with self.assertRaises(ValueError):
            self.graph()
        self.tags[b] = self.tags[a]
        with self.assertRaises(ValueError):
            self.graph()
        self.tags[b] = tag
        self.src["deps"][a]["statement"].append("unknown:input")
        with self.assertRaises(ValueError):
            self.graph()
        self.src["deps"][a]["statement"][-1] = a
        with self.assertRaises(graphlib.CycleError):
            self.graph()

    def test_copies_have_the_same_revision_and_projection(self):
        g = dict(scope="complete", commit="a"*40, pages=[dict(stem="x", code="03E10.1", tag="x")],
                 nodes={t:dict(label=t, num=t, page=0) for t in "ABC"},
                 edges=[["A", "C", ["S","P1"]], ["B","C",["P1"]]])
        copies = dict(format=2, commit=g["commit"], entries=[dict(id="x", number="03E10.1", tag="x")],
                      statements=[dict(tag=t, entry="x", label=t, number=t, uses=["A"] if t=="C" else [],
                                       proof_uses=["B"] if t=="C" else []) for t in "ABC"])
        kg.check_copies(g, copies)
        with self.assertRaises(ValueError):
            kg.check_copies(g, dict(copies, commit="b"*40))
        copies["statements"][-1]["proof_uses"].append("A")
        with self.assertRaises(ValueError):
            kg.check_copies(g, copies)
