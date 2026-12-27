"""Tests for the folders and files of Mathlib on the classes of MSC2020 (msc/mathlib.yaml,
msc/tools/mathlib.py).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "msc" / "tools"))

import mathlib  # noqa: E402
import pages  # noqa: E402


class MathlibMapTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.map = mathlib.read(cls.tree.classes)

    def test_every_area_of_the_map_has_a_folder_and_a_current_list(self):
        for path, text in mathlib.targets(self.map, self.tree.classes):
            self.assertEqual(path.read_text(encoding="utf-8"), text, path)

    def test_areas_mapped_on_the_class_pages_only_get_no_list(self):
        written = {path.relative_to(mathlib.ROOT).as_posix() for path, _ in
                   mathlib.targets(self.map, self.tree.classes)}
        for area in mathlib.PAGES_ONLY:
            slug = mathlib.folder_of(area)
            with self.subTest(area=area):
                self.assertTrue(slug)
                self.assertNotIn(mathlib.layout.tex_rel(f"{slug}/00-about"), written)
                self.assertNotIn(mathlib.layout.myst_rel(f"{slug}/00-about"), written)

    def test_a_list_in_an_introduction_of_an_area_mapped_on_pages_only_fails(self):
        mapping = {"46H30": ["Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Abs.lean"]}
        stray = f"About.\n{mathlib.BEGIN}\n{mathlib.END}\n"
        with mock.patch.object(Path, "read_text", return_value=stray), \
                self.assertRaisesRegex(SystemExit, "class pages only"):
            mathlib.targets(mapping, self.tree.classes)

    def test_class_pages_of_partially_mapped_areas_say_so(self):
        for code in ("46-XX", "46H30", "47A60"):
            with self.subTest(code=code):
                self.assertIn(pages.esc(mathlib.PARTIAL), pages.mathlib_html(self.tree, code, self.map))
        self.assertNotIn(pages.esc(mathlib.PARTIAL), pages.mathlib_html(self.tree, "33-XX", self.map))

    def test_the_classes_come_in_the_order_of_msc2020(self):
        codes = list(self.map)
        self.assertEqual(codes, sorted(codes, key=mathlib.sort_key))
        self.assertLess(mathlib.sort_key("13-XX"), mathlib.sort_key("13Axx"))
        self.assertLess(mathlib.sort_key("13Axx"), mathlib.sort_key("13A15"))
        self.assertLess(mathlib.sort_key("13A99"), mathlib.sort_key("13Bxx"))

    def read_text(self, text):
        with mock.patch.object(Path, "read_text", return_value=text):
            return mathlib.read(self.tree.classes)

    def test_titles_have_the_marks_of_each_version(self):
        for code, myst, tex in (
                ("46E35", "of \u201csmooth\u201d functions", "of ``smooth'' functions"),
                ("54D25", "\u201c$P$-minimal\u201d", "``\\(P\\)-minimal''"),
                ("54D10", "($T_0$\u2013$T_3$, etc.)", "(\\(T_0\\)--\\(T_3\\), etc.)")):
            title = self.tree.title(code)
            self.assertIn(myst, mathlib.myst_title(title))
            self.assertIn(tex, mathlib.tex_title(title))

    def test_a_path_is_not_listed_under_a_class_and_its_ancestor(self):
        for ancestor in ("13-XX", "13Axx"):
            with self.subTest(ancestor=ancestor), self.assertRaises(SystemExit):
                self.read_text(f"{ancestor}:\n  - Mathlib/RingTheory\n13A15:\n  - Mathlib/RingTheory\n")

    def test_codes_and_paths_are_checked(self):
        for text in ("13-01:\n  - Mathlib/RingTheory\n", "13Q99:\n  - Mathlib/RingTheory\n",
                     "13A15:\n  - RingTheory/Ideal\n", "13A15: []\n"):
            with self.assertRaises(SystemExit, msg=text):
                self.read_text(text)

    def test_malformed_yaml_values_fail_with_a_diagnostic(self):
        for text in ("[]", "0", "false", "a string", "13A15: null", "13A15: text",
                     "13A15: {}", "13A15: [null]", "13A15: [[Mathlib/RingTheory]]",
                     "13A15: [{path: Mathlib/RingTheory}]", "13A15: [",
                     "13: [Mathlib/RingTheory]", "? [13A15]\n: [Mathlib/RingTheory]"):
            with self.subTest(text=text), self.assertRaisesRegex(SystemExit, "mathlib.yaml:"):
                self.read_text(text)

    def test_duplicate_yaml_keys_do_not_silently_discard_paths(self):
        text = ("13A15: [Mathlib/RingTheory/Ideal]\n"
                "13A15: [Mathlib/RingTheory/FractionalIdeal]\n")
        with self.assertRaisesRegex(SystemExit, "duplicate key '13A15'"):
            self.read_text(text)

    def test_paths_have_canonical_components_and_files_have_no_children(self):
        for path in ("Mathlib/../Mathlib/RingTheory", "Mathlib/./RingTheory",
                     "Mathlib//RingTheory", "Mathlib/RingTheory/Ideal.lean/Basic.lean"):
            with self.subTest(path=path), self.assertRaisesRegex(SystemExit, "not a path"):
                self.read_text(f"13A15: [{path}]\n")

    def test_exact_cross_area_sharing_is_retained_and_reported(self):
        path = "Mathlib/Analysis/SpecialFunctions/Log"
        mapping = self.read_text(f"26A09: [{path}]\n33Bxx: [{path}]\n")
        self.assertEqual(mathlib.overlaps(mapping), [{
            "kind": "shared-path", "first_code": "26A09", "first_path": path,
            "second_code": "33Bxx", "second_path": path, "msc_relation": "cross-area"}])
        report = mathlib.audit(mapping)
        self.assertEqual((report["placements"], report["distinct_paths"]), (2, 1))
        self.assertEqual((report["shared_path_pairs"], report["containment_pairs"]), (1, 0))

    def test_containment_is_reported_without_rejecting_navigation_links(self):
        parent = "Mathlib/Analysis/SpecialFunctions"
        mapping = self.read_text(
            f"33-XX: [{parent}]\n33Bxx: [{parent}/Log]\n"
            f"33B10: [{parent}/Exp.lean]\n26A09: [{parent}/Log]\n")
        rows = mathlib.overlaps(mapping)
        contains = [row for row in rows if row["kind"] == "directory-containment"]
        self.assertEqual(len(contains), 3)
        self.assertEqual({(row["first_code"], row["second_code"], row["msc_relation"])
                          for row in contains},
                         {("33-XX", "33Bxx", "ancestor"),
                          ("33-XX", "33B10", "ancestor"),
                          ("33-XX", "26A09", "cross-area")})

    def test_containment_can_cross_incomparable_classes_in_one_area(self):
        parent = "Mathlib/Probability/Kernel"
        mapping = self.read_text(f"60A10: [{parent}]\n60J05: [{parent}/Invariance.lean]\n")
        row, = mathlib.overlaps(mapping)
        self.assertEqual((row["kind"], row["msc_relation"]),
                         ("directory-containment", "same-area"))

    def test_containment_within_a_class_is_visible(self):
        mapping = self.read_text("33Bxx: [Mathlib/Analysis/SpecialFunctions/Log, "
                                 "Mathlib/Analysis/SpecialFunctions/Log/Basic.lean]\n")
        row, = mathlib.overlaps(mapping)
        self.assertEqual((row["kind"], row["msc_relation"]),
                         ("directory-containment", "same-class"))

    def test_path_prefixes_and_lean_stems_are_not_containment(self):
        for directory, path in (("Mathlib/Log", "Mathlib/Logarithm/Basic.lean"),
                                ("Mathlib/Log", "Mathlib/Log.lean"),
                                ("Mathlib/Log.lean", "Mathlib/Log.lean/Basic.lean"),
                                ("Mathlib/Log", "Mathlib/Log")):
            with self.subTest(directory=directory, path=path):
                self.assertFalse(mathlib.contains_path(directory, path))
        self.assertTrue(mathlib.contains_path("Mathlib/Log", "Mathlib/Log/Basic.lean"))

    def test_audit_order_is_independent_of_yaml_order(self):
        mapping = self.read_text("60A10: [Mathlib/Probability/Kernel]\n"
                                 "60J05: [Mathlib/Probability/Kernel/Irreducible.lean, "
                                 "Mathlib/Probability/Kernel/Invariance.lean]\n")
        reverse = {code: list(reversed(paths)) for code, paths in reversed(list(mapping.items()))}
        self.assertEqual(mathlib.audit(mapping), mathlib.audit(reverse))

    def test_audit_json_is_non_fatal_and_independent_of_generated_introductions(self):
        mapping = {"60A10": ["Mathlib/Probability/Kernel"],
                   "60J05": ["Mathlib/Probability/Kernel/Invariance.lean"]}
        output = io.StringIO()
        with mock.patch.object(mathlib, "read", return_value=mapping), \
                mock.patch.object(mathlib, "targets", side_effect=AssertionError("audit must not write")), \
                redirect_stdout(output):
            status = mathlib.main(["mathlib.py", "audit", "--json"])
        self.assertEqual(status, 0)
        self.assertEqual(json.loads(output.getvalue()), mathlib.audit(mapping))

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_checkout_paths_must_be_tracked_at_the_pin_with_exact_spelling(self):
        # A Git tree stands in for the pinned commit: no commit (and no identity) is needed.
        with tempfile.TemporaryDirectory() as tmp:
            kernel = Path(tmp, "Mathlib", "Probability", "Kernel")
            kernel.mkdir(parents=True)
            (kernel / "Defs.lean").write_text("-- tracked\n", encoding="utf-8")
            git = ["git", "-C", tmp]
            subprocess.run(git + ["init", "-q"], check=True)
            subprocess.run(git + ["add", "Mathlib"], check=True)
            tree = subprocess.run(git + ["write-tree"], capture_output=True, text=True,
                                  check=True).stdout.strip()
            (kernel / "Untracked.lean").write_text("-- not tracked\n", encoding="utf-8")
            good = ["Mathlib/Probability/Kernel", "Mathlib/Probability",
                    "Mathlib/Probability/Kernel/Defs.lean"]
            bad = ["Mathlib/probability/kernel/defs.lean", "Mathlib/Probability/kernel",
                   "Mathlib/Probability/Kernel/Untracked.lean", "Mathlib/Probability/Kernel/Defs",
                   "Mathlib/Probability/Kernel.lean"]
            with mock.patch.object(mathlib, "pinned", return_value=("https://example.invalid", tree)):
                problems = mathlib.check_checkout({"60A10": good + bad}, tmp)
            self.assertEqual(sorted(p for p in problems if p.startswith("60A10: ")),
                             sorted(f"60A10: {p} is not a {'file' if p.endswith('.lean') else 'folder'} "
                                    "of Mathlib at the pinned commit" for p in bad))
            with mock.patch.object(mathlib, "pinned", return_value=("https://example.invalid", "0" * 40)):
                problems = mathlib.check_checkout({"60A10": good}, tmp)
            self.assertTrue(any("cannot list the files of the pinned commit" in p for p in problems))

    def test_a_class_page_lists_its_paths_and_those_below_it(self):
        area = next(c for c in self.map if c.endswith("-XX"))
        html = pages.page(self.tree, area, lib=self.map)
        self.assertIn('class="kids mathlib"', html)
        for p in self.map[area]:
            self.assertIn(mathlib.source_url(p), html)
        self.assertNotIn('class="kids mathlib"', pages.page(self.tree, "46Lxx", lib=self.map))

    def test_class_pages_inherit_msc_links_without_expanding_directories(self):
        folder = "Mathlib/Analysis/SpecialFunctions"
        log = folder + "/Log"
        exp = folder + "/Exp.lean"
        mapping = {"33-XX": [folder], "33Bxx": [log], "33B10": [exp]}
        area = pages.mathlib_html(self.tree, "33-XX", mapping)
        subject = pages.mathlib_html(self.tree, "33B10", mapping)
        for path in (folder, log, exp):
            self.assertIn(f'href="{mathlib.source_url(path)}"', area)
        self.assertNotIn(folder + "/Sqrt.lean", area)
        self.assertIn(f'href="{mathlib.source_url(exp)}"', subject)
        self.assertNotIn(f'href="{mathlib.source_url(folder)}"', subject)
        self.assertNotIn(f'href="{mathlib.source_url(log)}"', subject)
        self.assertIn(mathlib.SCOPE, subject)


if __name__ == "__main__":
    unittest.main()
