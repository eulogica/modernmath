"""Tests of latex/tools/tags.py: latex/tags never gives one tag to two labels, nor two
tags to one label.

Tags are assigned in order within a block, so two pieces of work on the same block
done in parallel can each take the same next tag; when both are merged the file
still has a tag for every label, so `tags.py check` must also catch the clash. A block
is one character or, under Z, two (latex/tools/layout.py).

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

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

    def test_the_file_of_modernmath(self):
        pairs = tags.read_tags()
        self.assertTrue(pairs)
        self.assertEqual(tags.tags_used_twice(pairs), {})
        self.assertEqual(tags.labels_tagged_twice(pairs), {})


if __name__ == "__main__":
    unittest.main()
