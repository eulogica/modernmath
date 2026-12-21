"""Tests of latex/tools/tags.py: latex/tags never gives one tag to two labels, nor two
tags to one label; it only grows; and the areas, their tag blocks and their
registration agree.

Tags are assigned in order within a block, so two pieces of work on the same block
done in parallel can each take the same next tag; when both are merged the file
still has a tag for every label, so `tags.py check` must also catch the clash. A block
is one character or, under Z, two (latex/tools/layout.py). A merge resolved by hand
can also reorder or rewrite published lines, or register an area twice, with a block
of the former parts or with a block other than that of its tags: `tags.py check
--base` catches these too.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import layout  # noqa: E402
import tags  # noqa: E402


class TagsTest(unittest.TestCase):
    def test_tag_given_to_two_labels(self):
        pairs = [("9302", "thm:a"), ("9303", "prop:b"), ("9303", "sec:c"), ("9304", "def:d")]
        self.assertEqual(tags.tags_used_twice(pairs), {"9303": ["prop:b", "sec:c"]})
        self.assertEqual(tags.labels_tagged_twice(pairs), {})

    def test_label_given_two_tags(self):
        pairs = [("9302", "thm:a"), ("9303", "thm:a")]
        self.assertEqual(tags.labels_tagged_twice(pairs), {"thm:a": ["9302", "9303"]})
        self.assertEqual(tags.tags_used_twice(pairs), {})

    def test_two_character_blocks(self):
        used = {"9302", "Z000", "Z001", "Z1ZZ"}
        self.assertEqual(tags.next_tag(("K",), used), "K000")
        self.assertEqual(tags.next_tag(("9",), used), "9303")
        self.assertEqual(tags.next_tag(("Z0",), used), "Z002")
        self.assertEqual(tags.next_tag(("Z1", "Z2"), used), "Z200")

    def test_full_blocks_stop_the_assignment(self):
        with self.assertRaises(SystemExit):
            tags.next_tag(("Z1",), {"Z1ZZ"})

    def test_block_errors(self):
        self.assertEqual(tags.block_errors({"a": ("K",), "b": ("Z0", "Z1")}), [])
        self.assertEqual(len(tags.block_errors({"a": ("Z",)})), 1)
        self.assertEqual(len(tags.block_errors({"a": ("Z00",)})), 1)
        self.assertEqual(len(tags.block_errors({"a": ("K",), "b": ("K",)})), 1)
        self.assertEqual(tags.block_errors(), [])

    def test_reserved_blocks_and_areas_registered_twice(self):
        self.assertEqual(len(tags.block_errors({"a": ("0",)})), 1)  # the front matter's
        self.assertEqual(len(tags.block_errors({"a": ("5",)})), 1)  # a former part's
        self.assertEqual(tags.block_errors({"a": ("9",)}), [])
        self.assertEqual(len(tags.block_errors([("a", ("K",)), ("a", ("K",))])), 1)
        self.assertEqual(len(tags.block_errors([("a", ())])), 1)

    def test_a_block_that_holds_tags_but_no_area(self):
        pairs = [("K000", "sec:about-operator-theory"), ("K001", "thm:a"), ("3000", "thm:old")]
        self.assertEqual(tags.stray_blocks(pairs, [("47-operator-theory", ("ZJ",))]), {"K": 2})
        self.assertEqual(tags.stray_blocks(pairs, [("47-operator-theory", ("K",))]), {})

    def test_the_file_of_modernmath(self):
        pairs = tags.read_tags()
        self.assertTrue(pairs)
        self.assertEqual(tags.tags_used_twice(pairs), {})
        self.assertEqual(tags.labels_tagged_twice(pairs), {})
        self.assertEqual(tags.malformed_tags(pairs), [])
        self.assertEqual(tags.stray_blocks(pairs), {})


class LedgerTest(unittest.TestCase):
    """latex/tags only grows: its lines at the base begin the file, unchanged."""
    OLD = ["# Permanent tags", "0001 sec:about", "H5MR prop:moved-corona", "H5MS sec:choquet-theory"]

    def test_appending(self):
        self.assertEqual(tags.ledger_errors(self.OLD, self.OLD + ["K000 sec:about-operator-theory"]), [])
        self.assertEqual(tags.ledger_errors([], ["0001 sec:about"]), [])

    def test_a_line_inserted_before_the_end(self):
        # As in PR #198: a new line in the middle of the file.
        new = self.OLD[:3] + ["H5Q3 cor:af-corona-inner-invariance"] + self.OLD[3:]
        [error] = tags.ledger_errors(self.OLD, new)
        self.assertIn("inserted", error)

    def test_lines_changed_swapped_reordered_or_dropped(self):
        old = self.OLD
        for new in (old[:2] + ["H5MR sec:choquet-theory", "H5MS prop:moved-corona"],
                    old[:2] + [old[3], old[2]], old[:2] + old[3:], old[:-1], []):
            self.assertEqual(len(tags.ledger_errors(old, new)), 1, new)

    def test_new_tags_lie_in_the_block_of_their_area(self):
        where = {"sec:about": "00-modernmath", "sec:about-operator-theory": "47-operator-theory/00-about",
                 "thm:a": "47-operator-theory/03-compact-operators"}
        old = [("0001", "sec:about")]
        new = old + [("K000", "sec:about-operator-theory"), ("K001", "thm:a")]
        self.assertEqual(tags.new_tag_errors(old, new, where), [])
        self.assertEqual(len(tags.new_tag_errors(old, old + [("ZJ00", "thm:a")], where)), 1)
        self.assertEqual(len(tags.new_tag_errors(old, old + [("K001", "thm:gone")], where)), 1)
        # A tag of the base stays where it is, whichever area its item has moved to.
        self.assertEqual(tags.new_tag_errors([("5000", "thm:a")], [("5000", "thm:a")], where), [])

    def test_the_base_is_read_with_git(self):
        old = tags.ledger_at("HEAD")
        self.assertTrue(old)
        self.assertEqual(tags.ledger_errors(old, tags.TAGS.read_text(encoding="utf-8").splitlines()), [])
        with self.assertRaises(SystemExit):
            tags.ledger_at("no-such-commit-of-modernmath")


class RegistrationTest(unittest.TestCase):
    """Each area of layout.PARTS has its line in latex/modernmath.tex and in the table of
    contents of myst/myst.yml, once and in order."""
    INPUT = "\\input{entries/47-operator-theory/part}\n"
    TOC = "    - file: 47-operator-theory/index.md\n"
    TOC46 = "    - file: 46-functional-analysis/index.md\n"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.latex, self.myst = Path(self.tmp.name) / "latex", Path(self.tmp.name) / "myst"
        self.latex.mkdir()
        self.myst.mkdir()
        self.tex = (layout.LATEX / layout.MAIN).read_text(encoding="utf-8")
        self.yml = (layout.MYST / "myst.yml").read_text(encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self, tex, yml):
        (self.latex / layout.MAIN).write_text(tex, encoding="utf-8", newline="\n")
        (self.myst / "myst.yml").write_text(yml, encoding="utf-8", newline="\n")
        return layout.registration_errors(self.latex, self.myst)

    def test_the_files_of_modernmath(self):
        self.assertEqual(layout.registration_errors(), [])
        self.assertEqual(self.errors(self.tex, self.yml), [])

    def test_an_area_missing_listed_twice_or_out_of_order(self):
        tex, yml, INPUT, TOC, TOC46 = self.tex, self.yml, self.INPUT, self.TOC, self.TOC46
        self.assertIn(INPUT, tex)
        self.assertIn(TOC, yml)
        swapped = yml.replace(TOC46, "\0").replace(TOC, TOC46).replace("\0", TOC)
        for case in ((tex.replace(INPUT, ""), yml), (tex.replace(INPUT, 2 * INPUT), yml),
                     (tex, yml.replace(TOC, "")), (tex, yml.replace(TOC, 2 * TOC)), (tex, swapped),
                     (tex, yml.replace(TOC, TOC + "    - file: 99-nowhere/index.md\n"))):
            self.assertEqual(len(self.errors(*case)), 1, case[1] != yml)


if __name__ == "__main__":
    unittest.main()
