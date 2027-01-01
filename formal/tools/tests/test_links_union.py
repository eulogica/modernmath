"""Tests of formal/tools/links_union.py: a merge that loses a field is found.

  python3 -m unittest discover -s formal/tools/tests -p 'test_*.py'
"""
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import links_union  # noqa: E402

FILE = "formal/links/20-groups.yaml"
OLD = "def:a:\n  - decl: Group\n    note: old\n    checked: 2026-01-01\n"
OURS = OLD + "def:b:\n  - decl: Subgroup\n    checked: 2026-01-02\n"
THEIRS = OLD + "def:c:\n  - decl: [Monoid, Monoid.one]\n    checked: 2026-01-02\n"
BOTH = OURS + THEIRS[len(OLD):]


class LinksUnion(unittest.TestCase):
    def problems(self, merged, base=OLD, ours=OURS, theirs=THEIRS):
        return links_union.problems(*({FILE: text} for text in (base, ours, theirs, merged)))

    def one(self, merged, *words, **sides):
        found = self.problems(merged, **sides)
        self.assertEqual(len(found), 1, found)
        for word in words:
            self.assertIn(word, found[0])

    def test_the_records_of_both_sides(self):
        self.assertEqual(self.problems(BOTH), [])
        self.assertEqual(self.problems(OLD + THEIRS[len(OLD):] + OURS[len(OLD):]), [], "the order is free")

    def test_a_field_lost_where_the_two_sides_meet(self):
        """Both sides end in the same line, and the merge keeps it once."""
        self.one(OURS.removesuffix("    checked: 2026-01-02\n") + THEIRS[len(OLD):], "def:b", "checked", "(nothing)")

    def test_a_record_lost(self):
        self.one(OURS, "def:c")

    def test_a_label_twice(self):
        self.one(BOTH + "def:b:\n  - decl: Submonoid\n", "def:b given twice")
        self.one(BOTH.replace("  - decl: Subgroup\n", "  - decl: Subgroup\n    checked: 1\n"), "checked given twice")
        self.one(BOTH + "  - decl: [Monoid, Monoid.one]\n", "twice")

    def test_a_field_that_one_side_changed(self):
        ours = OURS.replace("note: old", "note: new")
        self.assertEqual(self.problems(BOTH.replace("note: old", "note: new"), ours=ours), [])
        self.one(BOTH, "def:a", "note", "new", ours=ours)

    def test_a_field_that_both_sides_changed(self):
        sides = dict(ours=OURS.replace("note: old", "note: one"), theirs=THEIRS.replace("note: old", "note: two"))
        self.one(BOTH.replace("note: old", "note: one"), "both sides changed it", "decide", **sides)

    def test_what_one_side_removed_stays_removed(self):
        ours, merged = OURS[len(OLD):], BOTH[len(OLD):]
        self.assertEqual(self.problems(merged, ours=ours), [])
        self.one(BOTH, "def:a", ours=ours)

    def test_a_file_that_one_side_adds(self):
        self.assertEqual(links_union.problems({}, {FILE: OLD}, {}, {FILE: OLD}), [])
        self.assertEqual(len(links_union.problems({}, {FILE: OLD}, {}, {})), 1)

    def test_commits_and_a_checkout(self):
        with tempfile.TemporaryDirectory() as folder:
            def git(*args, data=None):
                subprocess.run(["git", "-C", folder, *args], input=data, check=True)
            git("init", "-q")
            stream = ""
            for i, (name, text) in enumerate((("base", OLD), ("ours", OURS), ("theirs", THEIRS)), 1):
                stream += (f"commit refs/heads/{name}\nmark :{i}\ncommitter T <t@example.org> {i} +0000\ndata 0\n"
                           + ("from :1\n" if i > 1 else "") + f"M 100644 inline {FILE}\ndata {len(text)}\n{text}\n")
            git("fast-import", "--quiet", data=stream.encode())
            (Path(folder) / FILE).parent.mkdir(parents=True)
            (Path(folder) / FILE).write_text(BOTH, encoding="utf-8")
            sides = ["--ours", "ours", "--theirs", "theirs"]
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(links_union.main(sides, Path(folder)), 0)
                self.assertEqual(links_union.main([*sides, "--merged", "ours"], Path(folder)), 1)
                self.assertEqual(links_union.main(["--ours", "ours", "--theirs", "nowhere"], Path(folder)), 2)


if __name__ == "__main__":
    unittest.main()
