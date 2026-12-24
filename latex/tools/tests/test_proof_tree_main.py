"""Tests of the page of the proof trees of the main results (latex/tools/proof_tree_page.py).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import proof_tree_page  # noqa: E402


def item(tag, kind="Theorem"):
    return {"tag": tag, "page": "sec-test.html", "kind": kind, "num": "1", "title": ""}


class OverviewPage(unittest.TestCase):
    def test_graph_data_is_separate_from_the_crawlable_overview(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "proof-tree" / "index.html"
            count = proof_tree_page.write(out, {}, {}, {}, {}, {}, {}, {}, Path(folder), {})
            markup = out.read_text(encoding="utf-8")
            data = json.loads(out.with_name("graph.json").read_text(encoding="utf-8"))
        self.assertEqual(count, (0, 0, 0))
        self.assertEqual(data["nodes"], [])
        self.assertEqual(data["edges"], [])
        self.assertIn("<h1>Proof tree of the encyclopaedia</h1>", markup)
        self.assertIn("fetch('./graph.json')", markup)
        self.assertNotIn('id="pt-data"', markup)


class MainResultCaptions(unittest.TestCase):
    """A main result without a drawn tree says why: it rests on nothing, it rests on too
    many statements, or its tree could not be drawn."""

    def captions(self, too_large):
        items = {"def:x": item("000X", "Definition"), "thm:alone": item("000A"),
                 "thm:drawn": item("000B"), "thm:large": item("000C"), "thm:failed": item("000D")}
        uses = {"thm:drawn": ["def:x"], "thm:large": ["def:x"], "thm:failed": ["def:x"]}
        mains = [{"id": label, "order": i, "name": f"Theorem {i}", "links": [], "html": "<p>A statement.</p>"}
                 for i, label in enumerate(["thm:alone", "thm:drawn", "thm:large", "thm:failed"])]
        trees = lambda label: "<svg></svg>" if label == "thm:drawn" else None
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "main" / "index.html"
            drawn = proof_tree_page.write_main(out, mains, items, uses, {}, {}, {}, trees, "", {},
                                               too_large)
            soup = BeautifulSoup(out.read_text(encoding="utf-8"), "html.parser")
        self.assertEqual(drawn, 1)
        return {label: soup.find("section", id=label).find("p", class_="size").get_text(" ", strip=True)
                for label in ("thm:alone", "thm:drawn", "thm:large", "thm:failed")}

    def test_each_reason_has_its_caption(self):
        text = self.captions(lambda label: label == "thm:large")
        self.assertEqual(text["thm:alone"], "Rests on no other statement of the encyclopaedia.")
        self.assertTrue(text["thm:drawn"].startswith("Rests on no results, 1 definition"))
        self.assertIn("too many for its tree to be drawn on this page", text["thm:large"])
        self.assertIn("open it in the interactive proof tree", text["thm:large"])
        self.assertIn("its tree could not be drawn", text["thm:failed"])
        for label in ("thm:large", "thm:failed"):
            self.assertNotIn("no other statement", text[label])
            self.assertTrue(text[label].startswith("Rests on no results, 1 definition"), text[label])

    def test_without_size_check_a_missing_tree_is_not_called_empty(self):
        text = self.captions(None)
        self.assertIn("its tree could not be drawn", text["thm:large"])
        self.assertEqual(text["thm:alone"], "Rests on no other statement of the encyclopaedia.")


if __name__ == "__main__":
    unittest.main()
