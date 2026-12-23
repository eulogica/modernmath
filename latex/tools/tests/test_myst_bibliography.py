"""Tests of the copies of the .bib files that the MyST build reads (myst/tools/site_map.py):
the name of every journal is marked so that mystmd shows it as written, not in English
title case, a family name such as "von Neumann" is put in braces so that mystmd cites it
whole, the maths of the titles is written in Unicode, and nothing else changes.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import layout  # noqa: E402  (latex/tools/layout.py)

spec = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
myst_site_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(myst_site_map)

MARKED = re.compile(r'<span class="nocase">(.*?)</span>\}', re.S)
ENTRY = """@article{Sako2014,
  author  = {Sako, Hiroki},
  title   = {Property {A} and the operator norm localization property},
  journal = {Journal f{\\"u}r die reine und angewandte Mathematik},
  volume  = {690},
  year    = {2014},
}
"""


class JournalsAsWrittenTest(unittest.TestCase):
    def test_the_name_of_the_journal_is_marked(self):
        self.assertIn('  journal = {<span class="nocase">Journal f{\\"u}r die reine und angewandte '
                      'Mathematik</span>},\n', myst_site_map.journals_as_written(ENTRY))

    def test_the_other_fields_are_left_alone(self):
        marked = myst_site_map.journals_as_written(ENTRY)
        self.assertEqual(marked.count("nocase"), 1)
        self.assertEqual(MARKED.sub(r"\1}", marked), ENTRY)

    def test_braces_inside_the_name_stay_inside_the_mark(self):
        bib = "  JournalTitle = {{Bulletin} de la Soci{\\'e}t{\\'e} {Math\\'ematique} de France}\n"
        self.assertEqual(myst_site_map.journals_as_written(bib),
                         '  JournalTitle = {<span class="nocase">{Bulletin} de la Soci{\\\'e}t{\\\'e} '
                         '{Math\\\'ematique} de France</span>}\n')

    def test_every_journal_of_the_bibliography_is_marked_and_nothing_else_changes(self):
        for path in layout.bibliographies():
            bib = path.read_text(encoding="utf-8")
            marked = myst_site_map.journals_as_written(bib)
            with self.subTest(path.name):
                self.assertEqual(marked.count('<span class="nocase">'),
                                 len(myst_site_map.JOURNAL.findall(bib)))
                self.assertEqual(MARKED.sub(r"\1}", marked), bib)


class NamesInFullTest(unittest.TestCase):
    def test_a_family_name_with_a_particle_is_put_in_braces(self):
        bib = ("  author = {Bekka, Bachir and de la Harpe, Pierre\n             and von Neumann, J.},\n"
               "  Editor = {van der Waerden, B. L.}\n")
        self.assertEqual(myst_site_map.names_in_full(bib),
                         "  author = {Bekka, Bachir and {de la Harpe}, Pierre\n"
                         "             and {von Neumann}, J.},\n"
                         "  Editor = {{van der Waerden}, B. L.}\n")

    def test_the_other_names_and_fields_are_left_alone(self):
        for bib in (ENTRY, "  author = {Van Wesep, Robert and {\\'E}tale, A. and others},\n",
                    "  author = {{von Neumann}, John},\n", "  title = {the rings of von Neumann, revisited},\n"):
            self.assertEqual(myst_site_map.names_in_full(bib), bib)

    def test_every_such_name_of_the_bibliography_is_whole_and_nothing_else_changes(self):
        for path in layout.bibliographies():
            bib = path.read_text(encoding="utf-8")
            whole = myst_site_map.names_in_full(bib)
            with self.subTest(path.name):
                self.assertEqual(re.sub(r"(?<=[{\s])\{([a-z][^,{}]*)\}(?=, )", r"\1", whole), bib)
                for m in myst_site_map.PEOPLE.finditer(whole):
                    people, _ = myst_site_map.site_map.balanced(whole, m.end() - 1)
                    for name in re.split(r"\s+and\s+", people):
                        # A small first letter, or a small word in "John von Neumann".
                        self.assertNotRegex(name, r"^(?!others$)[a-z]|^[^,]* [a-z][^,]*$")


class MathsInTitlesTest(unittest.TestCase):
    def test_every_command_in_the_title_of_a_work_has_its_symbol(self):
        """A command that untex() does not know shows by its name: "φ(x)cdotφ(y)"."""
        tools = myst_site_map.site_map
        known = {*tools.SYMBOLS, *tools.WRAPPERS.split("|"), "mathbb", "mathcal", "lim"}
        for path in layout.bibliographies():
            bib = path.read_text(encoding="utf-8")
            for m in re.finditer(r"^\s*(?:book)?title\s*=\s*\{", bib, re.I | re.M):
                title, _ = tools.balanced(bib, m.end() - 1)
                for maths in re.findall(r"\$([^$]+)\$", title):
                    with self.subTest(title):
                        self.assertLessEqual(set(re.findall(r"\\([A-Za-z]+)", maths)), known,
                                             "add the symbol to SYMBOLS in latex/tools/site_map.py")


if __name__ == "__main__":
    unittest.main()
