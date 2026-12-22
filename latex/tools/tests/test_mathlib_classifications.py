"""Regression checks for the reviewed placements in msc/mathlib-review.md.

These record editorial decisions supported by pinned documentation; they are not
an automated proof of mathematical suitability. Set MATHLIB_CHECKOUT to a clean
checkout at formal/sources.yaml's pin to also verify the Kernel coverage split and
the coverage of the functional-calculus modules.
"""
import os
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "msc" / "tools"))

import mathlib  # noqa: E402


class ReviewedMathlibClassificationsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mapping = mathlib.read()

    def codes_for(self, path):
        return {code for code, paths in self.mapping.items() if path in paths}

    def test_ordinary_logarithms_keep_both_reviewed_routes(self):
        codes = self.codes_for("Mathlib/Analysis/SpecialFunctions/Log")
        self.assertTrue({"26A09", "33Bxx"} <= codes)
        self.assertTrue({"33B10", "33B30"}.isdisjoint(codes))

    def test_special_functions_overview_preserves_specific_descendants(self):
        folder = "Mathlib/Analysis/SpecialFunctions"
        self.assertIn(folder, self.mapping["33-XX"])
        self.assertIn(folder + "/Bernstein.lean", self.mapping["41A36"])
        self.assertIn(folder + "/SmoothTransition.lean", self.mapping["26E10"])
        self.assertIn(folder + "/Trigonometric", self.mapping["33B10"])
        self.assertIn(folder + "/Trigonometric/Chebyshev", self.mapping["33C45"])

    def test_foundational_kernels_do_not_reintroduce_the_mixed_parent(self):
        folder = "Mathlib/Probability/Kernel"
        foundational = self.mapping["60A10"]
        self.assertNotIn(folder, foundational)
        for child in ("Defs.lean", "Basic.lean", "CondDistrib.lean", "Condexp.lean",
                      "Category", "Composition", "RadonNikodym.lean"):
            self.assertIn(f"{folder}/{child}", foundational)
        specialized = {"Disintegration": "28A50", "IonescuTulcea": "60G05",
                       "Invariance.lean": "60J05", "Irreducible.lean": "60J05",
                       "Posterior.lean": "62F15"}
        for child, code in specialized.items():
            path = f"{folder}/{child}"
            with self.subTest(path=path):
                self.assertIn(path, self.mapping[code])
                self.assertNotIn(path, foundational)

    def test_markov_categories_have_the_measure_and_the_axiomatic_routes(self):
        self.assertEqual(self.codes_for("Mathlib/Probability/Kernel/Category"),
                         {"60A05", "60A10"})

    def test_cw_complexes_keep_the_general_overview_and_graph_route(self):
        folder = "Mathlib/Topology/CWComplex"
        self.assertIn(folder, self.mapping["57-XX"])
        self.assertNotIn(folder, self.mapping.get("57Q05", []))
        self.assertIn(folder + "/Classical/Graph.lean", self.mapping["57M15"])

    def test_trapezoidal_rule_uses_the_specific_quadrature_subject(self):
        path = "Mathlib/MeasureTheory/Integral/IntervalIntegral/TrapezoidalRule.lean"
        codes = self.codes_for(path)
        self.assertTrue({"41A55", "65D32"} <= codes)
        self.assertNotIn("65D30", codes)

    CFC = "Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus"
    CFC_MODULES = ("Abs", "ExpLog/Basic", "ExpLog/Order", "PosPart/Basic", "PosPart/Isometric",
                   "Rpow/Basic", "Rpow/ConjSqrt", "Rpow/IntegralRepresentation", "Rpow/Isometric",
                   "Rpow/Measurable", "Rpow/Order", "Rpow/RingInverseOrder")

    def test_functional_calculus_modules_have_both_functional_calculus_subjects(self):
        for module in self.CFC_MODULES:
            path = f"{self.CFC}/{module}.lean"
            with self.subTest(path=path):
                self.assertEqual(self.codes_for(path), {"46H30", "47A60"})
        self.assertEqual(len(self.mapping["46H30"]), len(self.CFC_MODULES))
        self.assertEqual(self.mapping["46H30"], self.mapping["47A60"])
        # The non-recursive overview of SpecialFunctions stays at 33-XX.
        self.assertIn("Mathlib/Analysis/SpecialFunctions", self.mapping["33-XX"])

    def test_areas_without_a_generated_list_are_only_46_and_47(self):
        self.assertEqual(mathlib.PAGES_ONLY, {"46-XX", "47-XX"})
        mapped = {code for code in self.mapping if code[:2] in ("46", "47")}
        self.assertEqual(mapped, {"46H30", "47A60"})

    @unittest.skipUnless(os.environ.get("MATHLIB_CHECKOUT"),
                         "set MATHLIB_CHECKOUT for the pinned coverage check")
    def test_functional_calculus_links_cover_every_pinned_module(self):
        checkout = Path(os.environ["MATHLIB_CHECKOUT"])
        _, pin = mathlib.pinned()
        tracked, _ = mathlib.pinned_tree(checkout, pin)
        expected = {p for p in tracked if p.startswith(self.CFC + "/") and p.endswith(".lean")}
        self.assertEqual(expected, {f"{self.CFC}/{m}.lean" for m in self.CFC_MODULES},
                         "the functional-calculus modules changed: recheck their placement "
                         "(msc/mathlib-review.md)")

    @unittest.skipUnless(os.environ.get("MATHLIB_CHECKOUT"),
                         "set MATHLIB_CHECKOUT for the pinned coverage check")
    def test_kernel_split_covers_every_pinned_module(self):
        checkout = Path(os.environ["MATHLIB_CHECKOUT"])
        _, pin = mathlib.pinned()
        head = subprocess.run(["git", "-C", str(checkout), "rev-parse", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(head, pin, "coverage must be checked at the documented pin")
        folder = "Mathlib/Probability/Kernel"
        # Tracked files at the pin, not the file system: untracked files cannot interfere.
        tracked, folders = mathlib.pinned_tree(checkout, pin)
        self.assertIn(folder, folders)
        expected = {p for p in tracked if p.startswith(folder + "/") and p.endswith(".lean")}
        self.assertEqual(len(expected), 45, "the Kernel tree changed: recheck its split "
                                            "(msc/mathlib-review.md)")
        links = {path for paths in self.mapping.values() for path in paths
                 if path.startswith(folder + "/")}
        covered = set()
        for path in links:
            covered.update({path} & tracked if path.endswith(".lean")
                           else {p for p in expected if p.startswith(path + "/")})
        self.assertEqual(covered, expected)


if __name__ == "__main__":
    unittest.main()
