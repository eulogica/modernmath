"""Tests of latex/tools/page_tags.py: every page has one tag, its code and its keyword, and a
tag that a page once had goes on naming it, whatever becomes of its code.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import layout  # noqa: E402
import page_tags  # noqa: E402

NOW = {"sec:turan-theorem": "05C35+turan-theorem", "sec:about-combinatorics": "05-XX+about-combinatorics"}


class PagesOfModernMath(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = page_tags.by_stem()

    def test_every_page_has_a_tag_of_its_own(self):
        self.assertEqual(list(self.pages), [s for s in layout.stems() if s != layout.FRONT])
        keywords = [tag.partition("+")[2] for _, tag in self.pages.values()]
        self.assertEqual(len(set(keywords)), len(keywords))

    def test_a_tag_is_the_code_and_the_keyword(self):
        self.assertEqual(self.pages["05-combinatorics/24-triangle-removal-lemma"],
                         ("sec:triangle-removal-lemma", "05C35+triangle-removal-lemma"))
        self.assertEqual(self.pages["05-combinatorics/00-about"][1], "05-XX+about-combinatorics")
        labels = layout.page_labels()
        for stem, (_, tag) in self.pages.items():
            self.assertEqual(tag.partition("+")[0], labels[stem].partition(".")[0], stem)

    def test_a_page_may_have_a_keyword_that_is_not_its_label(self):
        tags = dict(self.pages.values())
        self.assertEqual(tags["sec:umf"], "37B05+universal-minimal-flow")
        for label, keyword in page_tags.read_keywords():
            self.assertEqual(tags[label].partition("+")[2], keyword)

    def test_the_files_of_modernmath(self):
        self.assertEqual(page_tags.errors(), [])
        self.assertEqual(page_tags.keyword_errors(), [])

    def test_the_tags_at_a_commit_are_read_as_those_of_the_files(self):
        tags, former = page_tags.at("HEAD")
        self.assertEqual(page_tags.lost(tags, former, page_tags.current(), page_tags.read_former()), [])
        self.assertGreater(len(tags), 400)


class Former(unittest.TestCase):
    def lost(self, old, now, former=(), old_former=()):
        return page_tags.lost(old, list(old_former), now, list(former))

    def test_a_new_page_takes_nothing_away(self):
        self.assertEqual(self.lost(NOW, {**NOW, "sec:new": "05C35+new"}), [])

    def test_a_change_of_code_must_be_recorded(self):
        now = {**NOW, "sec:turan-theorem": "05C42+turan-theorem"}
        found = self.lost(NOW, now)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].splitlines()[1], "05C35+turan-theorem\tsec:turan-theorem")
        former = [("05C35+turan-theorem", "sec:turan-theorem")]
        self.assertEqual(self.lost(NOW, now, former), [])
        self.assertEqual(page_tags.errors(now, former), [])
        self.assertEqual(page_tags.forwards(now, former), {"05C35+turan-theorem": "05C42+turan-theorem"})

    def test_a_code_that_changes_back(self):
        """Its line stays, and names the page without forwarding it to itself."""
        former = [("05C35+turan-theorem", "sec:turan-theorem"), ("05C42+turan-theorem", "sec:turan-theorem")]
        self.assertEqual(page_tags.errors(NOW, former), [])
        self.assertEqual(page_tags.forwards(NOW, former), {"05C42+turan-theorem": "05C35+turan-theorem"})

    def test_a_keyword_that_changes_and_a_page_that_goes(self):
        renamed = {"sec:turan": "05C35+turan", "sec:about-combinatorics": "05-XX+about-combinatorics"}
        self.assertEqual(len(self.lost(NOW, renamed)), 1)
        merged = [("05C35+turan-theorem", "sec:turan")]
        self.assertEqual(self.lost(NOW, renamed, merged), [])
        self.assertEqual(page_tags.forwards(renamed, merged), {"05C35+turan-theorem": "05C35+turan"})

    def test_a_recorded_line_stays(self):
        line = ("05C42+turan-theorem", "sec:turan-theorem")
        self.assertEqual(len(self.lost(NOW, NOW, [], [line])), 1)
        self.assertEqual(len(self.lost(NOW, NOW, [(line[0], "sec:about-combinatorics")], [line])), 1)
        self.assertEqual(self.lost(NOW, NOW, [line], [line]), [])

    def test_what_is_wrong_with_the_file(self):
        good = ("05C42+turan-theorem", "sec:turan-theorem")
        for lines in ([good, good], [("05C42+turan-theorem",)], [("05C42.1", "sec:turan-theorem")],
                      [("05C42+old", "sec:not-a-page")]):
            self.assertEqual(len(page_tags.errors(NOW, lines)), 1, lines)

    def test_a_published_keyword_stays(self):
        now = {**NOW, "sec:turan-theorem": "05C42+turan"}
        found = self.lost(NOW, now)
        self.assertEqual(len(found), 1)
        self.assertIn("give sec:turan-theorem the keyword turan-theorem again", found[0])

    def test_a_label_that_gives_no_tag(self):
        self.assertEqual(len(page_tags.errors({"sec:Turan": "05C35+Turan"}, [])), 1)
        self.assertEqual(len(page_tags.errors({"sec:turan_theorem": "05C35+turan_theorem"}, [])), 1)


class Keywords(unittest.TestCase):
    def test_the_table_goes_before_the_label(self):
        table = page_tags.parse("# a comment\nsec:umf\tuniversal-minimal-flow\n")
        self.assertEqual(page_tags.tag_of("37B05", "sec:umf", table), "37B05+universal-minimal-flow")
        self.assertEqual(page_tags.tag_of("37B05", "sec:veech", table), "37B05+veech")

    def test_two_pages_with_the_same_keyword(self):
        now = {**NOW, "sec:turan": "05C42+turan-theorem"}
        self.assertEqual(len(page_tags.errors(now, [])), 1)

    def test_what_is_wrong_with_the_table(self):
        good = ("sec:turan-theorem", "turan")
        self.assertEqual(page_tags.keyword_errors(NOW, [good]), [])
        for lines in ([good, good], [("sec:turan-theorem",)], [("sec:not-a-page", "turan")]):
            self.assertEqual(len(page_tags.keyword_errors(NOW, lines)), 1, lines)

    def test_the_tags_at_a_commit(self):
        """They are read with the table of that commit; before the table no tag was published."""
        with tempfile.TemporaryDirectory() as root:
            def git(*args):
                subprocess.run(["git", "-C", root, "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                                "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)
            files = {"msc/entries.tsv": (layout.ROOT / layout.CODES).read_text(encoding="utf-8"),
                     "latex/entries/05-combinatorics/24-triangle-removal-lemma.tex":
                     "\\section{Triangles}\\label{sec:triangles}\n"}
            for path, text in files.items():
                (Path(root) / path).parent.mkdir(parents=True, exist_ok=True)
                (Path(root) / path).write_text(text, encoding="utf-8")
            git("init", "-q")
            git("add", "-A")
            git("commit", "-q", "-m", "before")
            self.assertEqual(page_tags.at("HEAD", root), ({}, []))
            (Path(root) / "latex" / page_tags.KEYWORDS).write_text(
                "sec:triangles\ttriangle-removal-lemma\n", encoding="utf-8")
            git("add", "-A")
            git("commit", "-q", "-m", "after")
            self.assertEqual(page_tags.at("HEAD", root),
                             ({"sec:triangles": "05C35+triangle-removal-lemma"}, []))


if __name__ == "__main__":
    unittest.main()
