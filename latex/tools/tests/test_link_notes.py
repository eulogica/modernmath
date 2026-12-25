"""Tests that formal/tools/check.py refuses raw TeX in the notes of formal/links at the start
of the build, and refuses just what latex/tools/check_site.py would refuse at its end.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "formal" / "tools"))
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import check  # noqa: E402
import check_site  # noqa: E402
import formal  # noqa: E402

# Notes that failed the build only at its site check (#292 and #306), and other raw TeX.
RAW = ("for the bounds 2^{-N} it contains that (b) implies (a).",
       "genericMonicPoly n is the polynomial x^n + y_{n-1}x^{n-1} + ... + y_0 with variables",
       "the map $x \\mapsto x^2$ is continuous",
       "a space \\mathbb{R} with its usual topology",
       "written by Fr\\'ed\\'eric Dupuis",
       "the \\v{C}ech complex",
       "the statement of \\ref{thm:tychonoff}, without a word before it")
SHOWN = ("for the bounds 2⁻ᴺ it contains that (b) implies (a).",
         "the polynomial xⁿ + yₙ₋₁xⁿ⁻¹ + … + y₀",
         "x^2 and y_0, as Lean writes them, and Set.Icc_subset",
         "This is Definition~\\ref{def:dense-action} for modules, by Theorem~\\ref{thm:x}.",
         "")


def refused(note):
    return check.raw_tex(check.NOTE_REF.sub(" ", note)) is not None


def refused_on_a_page(note):
    """Whether the site check refuses a page that shows the note as the sites do."""
    body = formal.note_html(note, lambda label: ("1.2", "tag/0001.html"))
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "page.html"
        path.write_text(f"<html><head><title>T</title></head><body><p>{body}</p></body></html>",
                        encoding="utf-8")
        return bool(check_site.problems(path))


class LinkNotes(unittest.TestCase):
    def test_raw_tex_is_refused_as_the_site_check_would(self):
        for notes, expected in ((RAW, True), (SHOWN, False)):
            for note in notes:
                with self.subTest(note=note):
                    self.assertEqual(refused(note), expected)
                    self.assertEqual(refused_on_a_page(note), expected)

    def test_the_pattern_is_that_of_the_site_check(self):
        self.assertEqual(check.TEX.pattern, check_site.TEX.pattern)
        self.assertEqual(check.TEX.flags, check_site.TEX.flags)

    def test_the_words_around_the_tex_are_shown(self):
        self.assertIn("the bounds 2^{-N} it", check.raw_tex(RAW[0]))

    def test_the_check_names_the_statement_and_fails(self):
        links = formal.links()
        label, ls = next((k, v) for k, v in links.items() if v[0]["source"] == "mathlib")
        links = {label: [dict(ls[0], note=RAW[0])]}
        out = io.StringIO()
        with mock.patch.object(formal, "links", lambda: links), contextlib.redirect_stdout(out):
            with self.assertRaises(SystemExit) as stop:
                check.main()
        self.assertEqual(stop.exception.code, 1)
        self.assertEqual(out.getvalue().count("\n"), 1)
        self.assertIn(f"formal/links/{ls[0]['part']}.yaml, {label}: the note has raw TeX", out.getvalue())

    def test_a_note_on_the_way_upstream_is_checked_too(self):
        record = dict(file="ModernMath/A.lean", stage="revising", note=RAW[0])
        native = [dict(file="ModernMath/A.lean", decl="A.b")]
        for note, count in ((RAW[0], 1), (SHOWN[0], 0)):
            with mock.patch.object(formal, "upstream_records", lambda: [dict(record, note=note)]):
                self.assertEqual(len(check.upstream_problems(native)), count)


if __name__ == "__main__":
    unittest.main()
