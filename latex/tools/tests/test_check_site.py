"""Tests of latex/tools/check_site.py, which reads the built site as readers see it.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import check_site  # noqa: E402


class CheckSite(unittest.TestCase):
    def problems(self, body):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "page.html"
            path.write_text(f"<html><head><title>Page</title></head><body>{body}</body></html>",
                            encoding="utf-8")
            return check_site.problems(path)

    def test_unresolved_reference(self):
        found = self.problems("<p>as shown in Sections ?? and ??.</p>")
        self.assertEqual(len(found), 1)
        self.assertTrue(found[0].startswith("unresolved reference"), found)

    def test_resolved_reference_question_and_code(self):
        self.assertEqual(self.problems(
            '<p>By Section <a href="#a">46L40.5.1.2</a>, is it closed? <code>a ?? b</code></p>'
            "<script>const c = a ?? b;</script>"), [])

    def test_raw_tex(self):
        self.assertEqual(len(self.problems("<p>a stray \\label{sec:a}</p>")), 1)

    def test_accents_and_letters_written_as_commands(self):
        for word in (r"Fr\'ed\'eric", r"G\"odel", r"\v{C}ech", r"Dubinski\u{\i}", r"Dubinski\u\i", r"gar\c{c}on",
                     r"Erd\H{o}s", r"S\o rensen", r"S{\o}rensen", r"Pawe\l", r"\~n", r"\'{e}", r"\'\i"):
            with self.subTest(word=word):
                self.assertEqual(len(self.problems(f"<p>a space of {word}</p>")), 1)
                label = word.replace('"', "&quot;")
                self.assertEqual(len(self.problems(f'<p><a aria-label="{label}">a</a></p>')), 1)

    def test_a_backslash_that_is_no_command(self):
        for text in ("closure s \\ s", "A \\ {0}", "X\\Y", "Čech and Frédéric", "it's a \"loop\"", "x^2 and x_0"):
            with self.subTest(text=text):
                self.assertEqual(self.problems(f"<p>{text}</p>"), [])


class Formulas(unittest.TestCase):
    """The formulas of the pages that MathJax typesets in the browser."""

    def problems(self, body, head='<script src="https://cdn.example/mathjax@3/es5/tex-svg.js"></script>'):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "page.html"
            path.write_text(f"<html><head><title>Page</title>{head}</head><body>{body}</body></html>",
                            encoding="utf-8")
            return check_site.problems(path)

    def test_formulas_that_mathjax_knows(self):
        self.assertEqual(self.problems(
            r"<p>\(\boldsymbol {\Sigma }^0_1\) and \(\left\lVert x\right\rVert \{ 0\} \)</p>"
            r'<div class="displaymath">\[ \begin{array}{c|c} \text{for $x\quad y$}&amp;1\\'
            r"\text{the next line of \eqref{eq:a}}&amp;2 \end{array} \]</div>"
            r'<div class="equation"><div class="equation_content">\begin{equation} '
            r"\bigcap _{\substack {0{\lt}a\\b\leq c}}H \label{eq:a}\end{equation}</div></div>"), [])

    def test_unknown_environment(self):
        found = self.problems(r'<div class="displaymath">\[ \substack {a\\ \begin{bgroup} b \end{bgroup}} \]</div>')
        self.assertEqual(len(found), 1, found)
        self.assertIn("the environment bgroup", found[0])

    def test_unknown_command(self):
        for formula in (r"\( x=y.\qedhere \)", r"\begin{equation*} x=y.\qedhere \end{equation*}"):
            found = self.problems(f"<p>{formula}</p>")
            self.assertEqual(len(found), 1, found)
            self.assertIn("does not know \\qedhere", found[0])

    def test_command_in_text(self):
        found = self.problems(r"<p>\(x\text{\quad for }y\) and \(\text{as in \textup{(2)}}\)</p>")
        self.assertEqual(len(found), 2, found)
        self.assertIn("shows \\quad inside", found[0])
        self.assertIn("shows \\textup inside", found[1])

    def test_code_and_pages_without_mathjax(self):
        self.assertEqual(self.problems(r"<pre>\(x\qedhere\)</pre><script>'\\(\\foo\\)'</script>"), [])
        found = self.problems(r'<span class="katex"><annotation>\begin{foo}\end{foo}</annotation></span>')
        self.assertEqual(found, [])

    def test_names_are_those_of_the_version_of_the_site(self):
        self.assertIn("/mathjax@3.2.2/es5/tex-svg.js", (ROOT / "latex" / "build.sh").read_text(encoding="utf-8"))


class SectionNumbers(unittest.TestCase):
    def test_website_numbers_sections_as_the_pdf(self):
        """The class of the PDF numbers sections to depth 3; plasTeX must do the same."""
        self.assertIn("--sec-num-depth=3", (ROOT / "latex" / "build.sh").read_text(encoding="utf-8"))
        self.assertNotIn("secnumdepth", (ROOT / "latex" / "modernmath.tex").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
