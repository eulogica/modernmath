"""Tests of the labels of the pages (layout.page_labels): the primary MSC2020 code of a page
and its number among the pages with that code, as in Page 18A05.1, "Categories, objects and
morphisms". Statements, figures and sections are numbered within it, on both sites and in
the PDF, and readers are never told how many main results a page has.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import re
import sys
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "msc"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import layout  # noqa: E402
import menu  # noqa: E402
import pages  # noqa: E402
import site_map  # noqa: E402


class PageLabels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.labels = layout.page_labels()
        cls.src = site_map.read(layout.LATEX)
        cls.tree = pages.Tree()

    def test_the_example_of_the_rule(self):
        stem = "18-category-theory/01-categories"
        entry = next(e for e in self.src["entries"] if e["file"] == stem)
        self.assertEqual((entry["page"], entry["title"]), ("18A05.1", "Categories, objects, and morphisms"))

    def test_a_label_is_the_primary_code_and_a_number_from_one(self):
        numbers = defaultdict(list)
        for stem in layout.stems():
            if stem != layout.FRONT and not layout.is_intro(stem):
                code, n = self.labels[stem].split(".")
                self.assertEqual(code, self.tree.entries[stem]["primary"], stem)
                numbers[code].append(int(n))
        for code, found in numbers.items():
            self.assertEqual(found, list(range(1, len(found) + 1)), code)

    def test_introductions_have_the_code_of_their_area(self):
        self.assertEqual(self.labels[layout.FRONT], "0")
        for part, _, _ in layout.PARTS:
            self.assertEqual(self.labels[f"{part}/00-about"], f"{part[:2]}-XX")

    def test_every_page_has_a_label_of_its_own(self):
        self.assertEqual(list(self.labels), list(layout.stems()))
        self.assertEqual(len(set(self.labels.values())), len(self.labels))
        for label in self.labels.values():
            self.assertRegex(label, rf"\A{layout.PAGE_LABEL}\Z")

    def test_statements_are_numbered_within_their_page(self):
        count = defaultdict(int)
        for s in self.src["statements"]:
            page = self.labels[s["file"]]
            count[page] += 1
            self.assertEqual(s["num"], f"{page}.{count[page]}", s["label"])
        for f in self.src["figures"]:
            self.assertRegex(f["num"], rf"\A{layout.PAGE_LABEL}\.\d+\Z")

    def test_latex_reads_the_same_labels_in_the_order_of_its_sections(self):
        lines = re.findall(r"^\\expandafter\\gdef\\csname page:(\d+)\\endcsname\{([^}]*)\}$",
                           menu.page_labels(), re.M)
        self.assertEqual(lines, [(str(k), v) for k, v in enumerate(self.labels.values(), 1)])
        # One \section to a file, so that the k-th \section is the k-th page.
        for stem in layout.stems():
            text = (layout.LATEX / "entries" / f"{stem}.tex").read_text(encoding="utf-8")
            self.assertEqual(len(re.findall(r"^\\section\{", text, re.M)), 1, stem)

    def test_a_page_without_a_code_stops_the_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            latex = Path(tmp) / "latex"
            (Path(tmp) / "msc").mkdir()
            (Path(tmp) / layout.CODES).write_text("stem\tprimary\tsecondary\n", encoding="utf-8")
            with self.assertRaises(SystemExit) as stop:
                layout.page_labels(_sources(latex))
            self.assertIn("18-category-theory/01-categories has no line", str(stop.exception))


def _sources(latex):
    """A small document in this folder: the front matter and one page of category theory."""
    folder = latex / "entries" / "18-category-theory"
    folder.mkdir(parents=True)
    (latex / layout.MAIN).write_text("\\input{entries/00-modernmath}\n\\input{entries/18-category-theory/part}\n",
                                     encoding="utf-8")
    (folder / "part.tex").write_text("\\input{entries/18-category-theory/01-categories}\n", encoding="utf-8")
    return latex


class References(unittest.TestCase):
    """The sources call a page a page."""

    def test_a_reference_to_a_page_says_page(self):
        label = {}
        for stem in layout.stems():
            text = (layout.LATEX / "entries" / f"{stem}.tex").read_text(encoding="utf-8")
            label[re.search(r"\\section\{.*?\}\s*\\label\{([^}]+)\}", text, re.S).group(1)] = stem
        for stem in layout.stems():
            text = (layout.LATEX / "entries" / f"{stem}.tex").read_text(encoding="utf-8")
            for m in re.finditer(r"\b([Ss]ections?|[Ee]ntry|[Ee]ntries)~\\ref\{([^}]+)\}", text):
                self.assertNotIn(m.group(2), label, f"{stem}: {m.group(0)}: write Page~\\ref{{...}}")


if __name__ == "__main__":
    unittest.main()
