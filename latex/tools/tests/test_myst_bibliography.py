"""Tests of the copies of the .bib files that the MyST build reads (myst/tools/site_map.py):
the name of every journal is marked so that mystmd shows it as written, not in English
title case, and nothing else changes.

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


if __name__ == "__main__":
    unittest.main()
