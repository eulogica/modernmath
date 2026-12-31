"""Offline regression tests for the trust boundary of external Lean links."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "formal/tools"), str(ROOT / "latex/tools")]
import atlas
import check
import formal
import ledger
import roadmap
import status


def link(src="paperformalizer", match="same"):
    return dict(source=src, match=match, decls=["Example.x"])


class TrustTests(unittest.TestCase):
    def test_all_match_classes_and_permutations(self):
        for m in formal.MATCHES:
            p = link(match=m)
            self.assertIsNone(formal.status([p]))
            self.assertEqual(atlas.counts(["x"], {"x": [p]}, {})["x"], (1, False))
            for s in ("mathlib", "tauceti"):
                for n in formal.MATCHES:
                    c = link(s, n)
                    for items in ([p, c], [c, p]):
                        self.assertEqual(formal.status(items), n)
                        self.assertEqual(atlas.counts(["x"], {"x": items}, {}),
                                         atlas.counts(["x"], {"x": [c]}, {}))

    def test_flags_and_native_certificates_are_independent(self):
        src = dict(proofs=[], statements=[dict(label="x", kind="theorem", cites=["P"])])
        with patch.object(status, "overrides", return_value={}), \
                patch.object(formal, "certified_labels", return_value=set()):
            for items, expected in (([link()], "preprint"),
                                    ([link("tauceti", "partial"), link()], "preprint"),
                                    ([link("tauceti", "general")], "certified")):
                self.assertEqual(status.classify(src, {"x": items}, {"P": "misc"})["x"], expected)
        with patch.object(formal, "certified_labels", return_value={"x"}):
            self.assertEqual(status.classify(src, {"x": [link()]}, {})["x"], "certified")
        self.assertEqual(atlas.counts(["x"], {"x": [link()]}, {"x": ("full", False)})["x"], (0, True))

    def test_ledger_and_roadmap_exclude_toolkit_even_for_name_collision(self):
        with patch.object(formal, "links", return_value={"x": [link()], "y": [link("mathlib")]}), \
                patch.object(formal, "data", return_value={}):
            self.assertEqual([(r["source"], r["labels"]) for r in ledger.imported()], [("mathlib", ["y"])])
        self.assertNotIn("paperformalizer", roadmap.SUPPLIERS)
        self.assertEqual(set(roadmap.SUPPLIERS), formal.COUNTING_SOURCES)

    def test_short_link_and_visible_disclaimer(self):
        f = formal.Formal.__new__(formal.Formal)
        f.sources = formal.sources()
        f.links = {"x": [link()]}
        f.data = {"paperformalizer": {"declarations": {"Example.x": dict(file="F.lean", line=4)}}}
        self.assertIn("/blob/" + f.sources["paperformalizer"]["commit"] + "/F.lean#L4-L4",
                      f.short("x")[0][1])
        self.assertIn("does not certify", f.flags("paperformalizer", "Example.x")[0][1])

    def test_precedence(self):
        for s in ("mathlib", "tauceti"):
            self.assertTrue(check.toolkit_problems("x", [link(s), link()]))
            self.assertTrue(check.toolkit_problems("x", [link(), link(s, "partial")]))
            self.assertFalse(check.toolkit_problems("x", [link(s, "partial"), link()]))


if __name__ == "__main__":
    unittest.main()
