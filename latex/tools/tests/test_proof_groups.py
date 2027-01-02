"""Editorial grouping, including a multipart route and an independent route."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import layout
import proof_groups
import site_map


class ProofRoutes(unittest.TestCase):
    def setUp(self):
        self.src = dict(proofs=[dict(target="x", text=f"[Part {i}]", file="x", line=i,
                                     uses=[str(i)]) for i in range(1, 4)])
        self.spec = [dict(route=r, title=f"Part {i}", heading=f"Part {i}")
                     for i, r in enumerate([1, 1, 2], 1)]

    def test_routes(self):
        parts = proof_groups.classify(self.src, {"x": self.spec}, complete=True)["x"]
        self.assertEqual([(p["route"], p["index"]) for p in parts], [(1, 1), (1, 2), (2, 3)])

    def test_incomplete_or_stale(self):
        for spec in [self.spec[:2], self.spec[::-1], [self.spec[0]] * 3,
                     [dict(self.spec[0], route=True)] + self.spec[1:],
                     [dict(self.spec[0], title="*Injected*")] + self.spec[1:]]:
            with self.assertRaises(ValueError):
                proof_groups.classify(self.src, {"x": spec})
        with self.assertRaises(ValueError):
            proof_groups.classify(self.src, {"x": self.spec, "y": []}, complete=True)
        with self.assertRaises(ValueError):
            proof_groups.unique([("x", 1), ("x", 2)])

    def test_h0ch_source(self):
        stem = "46-functional-analysis/54-dynamical-length-cartan-pairs"
        src = site_map.read(layout.LATEX, selection={stem: "46L40.3"})
        parts = proof_groups.classify(src)["thm:dlc-geo-thm-main"]
        self.assertEqual([(p["route"], len(p["uses"])) for p in parts], [(1, 2), (1, 1)])
