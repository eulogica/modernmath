"""Tests of status.kind_of, which reads the flag of a result off the works it cites.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import atlas  # noqa: E402
import status  # noqa: E402
sys.path.insert(0, str(ROOT / "formal" / "tools"))
import formal  # noqa: E402

TYPES = {"Book": "book", "Paper": "article", "Preprint": "misc", "Manuscript": "unpublished",
         "StacksProject": "misc"}


class KindOf(unittest.TestCase):
    def kind(self, *keys):
        return status.kind_of(list(keys), TYPES)

    def test_published_works(self):
        self.assertEqual(self.kind("Book", "Paper"), "published")

    def test_a_preprint_beside_a_published_work(self):
        self.assertEqual(self.kind("Book", "Preprint"), "preprint")
        self.assertEqual(self.kind("Manuscript", "Paper"), "preprint")

    def test_the_stacks_project_beside_a_published_work(self):
        self.assertEqual(self.kind("StacksProject", "Book"), "published")
        self.assertEqual(self.kind("Paper", "StacksProject"), "published")

    def test_the_stacks_project_without_a_published_work(self):
        self.assertEqual(self.kind("StacksProject"), "preprint")
        self.assertEqual(self.kind("StacksProject", "Preprint"), "preprint")
        self.assertEqual(self.kind("StacksProject", "Unknown"), "preprint")

    def test_a_preprint_still_decides(self):
        self.assertEqual(self.kind("StacksProject", "Book", "Preprint"), "preprint")

    def test_no_known_work(self):
        self.assertIsNone(self.kind())
        self.assertIsNone(self.kind("Unknown"))

    def test_the_works_of_reference_are_in_the_bibliography(self):
        types = status.bib_types()
        for key in status.REFERENCE_WORKS:
            self.assertIn(types.get(key), status.PREPRINT_TYPES)


class Overrides(unittest.TestCase):
    """references/status.yaml may take a flag away, with a reason. It never certifies."""

    SRC = dict(statements=[dict(label="thm:a", kind="theorem", cites=["Book"]),
                           dict(label="thm:b", kind="theorem", cites=["Book"])], proofs=[])

    def classify(self, label="thm:a", certified=(), **record):
        with patch.object(status, "overrides", return_value={label: (record["status"], record.get("reason", ""))}), \
                patch.object(formal, "certified_labels", return_value=set(certified)):
            return status.classify(self.SRC, links={}, types=TYPES)

    def test_a_misleading_flag_is_taken_away(self):
        self.assertEqual(self.classify(status="none", reason="The book proves a special case."),
                         {"thm:a": None, "thm:b": "published"})
        # Also from a result that a program would certify.
        self.assertIsNone(self.classify(status="none", reason="Wrong link.", certified=["thm:a"])["thm:a"])

    def test_a_reason_is_required(self):
        for reason in ("", "  ", None):
            with self.assertRaisesRegex(ValueError, "needs a reason"):
                self.classify(status="none", reason=reason)

    def test_no_certification_without_formal_evidence(self):
        with self.assertRaisesRegex(ValueError, "cannot supply formal evidence"):
            self.classify(status="certified", reason="An expert says so.")
        self.assertEqual(self.classify(status="certified", reason="Checked.", certified=["thm:a"])["thm:a"], "certified")


class SourcesOfLinks(unittest.TestCase):
    """Which libraries certify a result (formal/README.md, "Other libraries")."""

    def test_the_toolkit_is_shown_and_certifies_nothing(self):
        link = [dict(source="paperformalizer", match="same")]
        self.assertIsNone(formal.status(link))
        self.assertEqual(formal.status(link + [dict(source="tauceti", match="partial")]), "partial")

    def test_every_lean_library_has_the_words_of_its_flag(self):
        for name, src in formal.sources().items():
            if src.get("kind") in ("lean", "native"):
                self.assertIn(name, formal.PROVENANCE)

    def test_a_library_without_documentation_pages_is_read_at_its_source(self):
        src = formal.sources()["paperformalizer"]
        self.assertNotIn("docs", src)
        url = formal.source_url(src, dict(file="Toolkit/A.lean", line=3, start=2, end=5))
        self.assertEqual(url, f"{src['repository']}/blob/{src['commit']}/Toolkit/A.lean#L2-L5")

    def test_the_atlas_does_not_say_that_the_ledger_has_the_toolkit(self):
        sources = formal.sources()
        data = {"paperformalizer": dict(declarations={"T.a": dict(file="Toolkit/A.lean", line=3)})}
        item = atlas.lean_item(dict(source="paperformalizer", match="same"), "T.a", {}, sources, data)
        self.assertEqual(item[:4], ["T.a", "paperformalizer", "same", 0])
        self.assertTrue(item[4].endswith("/Toolkit/A.lean#L3-L3"))
        self.assertEqual(atlas.lean_item(dict(source="tauceti", match="same"), "B", {("tauceti", "B"): 2},
                                         sources, data), ["B", "tauceti", "same", 2])


if __name__ == "__main__":
    unittest.main()
