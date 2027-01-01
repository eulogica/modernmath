"""Tests of latex/tools/bibliography.py, which finds the entries of the .bib files that are not
closed and the keys that are defined twice. The files themselves are checked by the build workflow.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import bibliography  # noqa: E402

# Two entries as references/category-theory.bib has them, with much of what the files use, and
# nothing wrong.
FIRST = r"""% Checked against the title pages. A set $\{x\}$, a lone } and @book{ in a comment are no fault.

@book{MacLane1995,
  author    = {Mac Lane, Saunders},
  title     = {Homology},
  note      = {Reprint of the {1975} edition, by {\'E}. \"{U}. with \{ in it},
  year      = {1995},
  doi       = {10.1007/978-3-642-62029-4}
}
"""
SECOND = """
@book{Hartshorne1966,
  author    = {Hartshorne, Robin},
  title     = "Residues and {D}uality",
  year      = {1966}
}
"""
# The fault of 28 December 2026: a merge dropped the closing brace of the first entry.
LOST = FIRST.removesuffix("}\n") + SECOND


class EntriesTest(unittest.TestCase):
    def faults(self, text):
        return bibliography.read(text)[1]

    def test_entries_that_are_closed(self):
        self.assertEqual(bibliography.read(FIRST + SECOND), ([(3, "MacLane1995"), (11, "Hartshorne1966")], []))

    def test_the_closing_brace_lost_in_a_merge(self):
        keys, faults = bibliography.read(LOST)
        self.assertEqual(faults, [(3, "the entry MacLane1995 is not closed before the next one, Hartshorne1966, "
                                      "which begins on line 10")])
        self.assertEqual([key for _, key in keys], ["MacLane1995", "Hartshorne1966"])

    def test_the_closing_brace_of_a_field_lost(self):
        (line, what), = self.faults(FIRST.replace("{Homology}", "{Homology") + SECOND)
        self.assertEqual(line, 3)
        self.assertIn("MacLane1995 is not closed before the next one, Hartshorne1966, which begins on line 11", what)

    def test_the_last_entry_not_closed(self):
        self.assertEqual(self.faults(FIRST + SECOND.removesuffix("}\n")),
                         [(11, "the entry Hartshorne1966 is not closed at the end of the file")])

    def test_every_entry_that_is_not_closed_is_named(self):
        self.assertEqual([line for line, _ in self.faults(LOST.removesuffix("}\n"))], [3, 10])

    def test_a_brace_too_many(self):
        # BibTeX says nothing here, and leaves out the note, the year, and the DOI.
        (line, what), = self.faults(FIRST.replace("{Homology}", "{Homology}}") + SECOND)
        self.assertEqual(line, 6)
        self.assertEqual(what, "a brace stands outside the entries: the entry MacLane1995, which begins on line 3, "
                               "is closed before it, on line 5")
        (line, what), = self.faults(FIRST + SECOND + "}\n")
        self.assertEqual(line, 16)
        self.assertIn("Hartshorne1966", what)
        self.assertEqual(self.faults("}\n" + FIRST), [(1, "a brace stands outside the entries")])

    def test_text_between_entries_that_is_no_comment(self):
        self.assertEqual(self.faults(FIRST + "a line of a comment, broken by an editor\n" + SECOND), [])


class FilesTest(unittest.TestCase):
    def run_on(self, files):
        """What the script prints for these files, and the message with which it stops, if it does."""
        out, code = io.StringIO(), None
        with tempfile.TemporaryDirectory() as folder:
            for name, text in files.items():
                path = Path(folder, name)
                path.parent.mkdir(exist_ok=True)
                path.write_text(text, encoding="utf-8")
            check = bibliography.check
            with (mock.patch.object(bibliography, "check", lambda: check(Path(folder))),
                  contextlib.redirect_stdout(out)):
                try:
                    bibliography.main()
                except SystemExit as stop:
                    code = stop.code
        return out.getvalue(), code

    def test_files_without_a_fault(self):
        # The ledger has the keys of some works that references/ has too.
        out, code = self.run_on({"references/a.bib": FIRST, "references/b.bib": SECOND, "ledger/a.bib": SECOND})
        self.assertIsNone(code)
        self.assertIn("The 3 entries of the 3 .bib files are closed", out)

    def test_a_fault_names_the_file_the_line_and_the_key_and_fails(self):
        for name in "references/category-theory.bib", "ledger/modernmath.bib":
            with self.subTest(name):
                out, code = self.run_on({name: LOST})
                self.assertTrue(out.startswith(f"{name}:3: the entry MacLane1995 is not closed"), out)
                self.assertIn("Faults in the .bib files", code)

    def test_a_key_defined_twice(self):
        for files, fault in (
                ({"references/a.bib": FIRST + SECOND, "references/b.bib": SECOND},
                 "references/b.bib:2: the key Hartshorne1966 is already defined at references/a.bib:11\n"),
                ({"references/a.bib": SECOND + SECOND},
                 "references/a.bib:8: the key Hartshorne1966 is already defined at references/a.bib:2\n"),
                ({"references/a.bib": SECOND, "references/b.bib": SECOND.replace("Harts", "harts")},
                 "references/b.bib:2: the key hartshorne1966 is already defined at references/a.bib:2\n")):
            with self.subTest(fault):
                out, code = self.run_on(files)
                self.assertEqual(out, fault)
                self.assertIsNotNone(code)

    def test_the_build_runs_it_before_the_site_is_built(self):
        steps = (ROOT / ".github" / "workflows" / "build.yml").read_text(encoding="utf-8")
        self.assertIn("run: python3 latex/tools/bibliography.py\n", steps)
        self.assertLess(steps.index("latex/tools/bibliography.py"), steps.index("Build MyST version"))


if __name__ == "__main__":
    unittest.main()
