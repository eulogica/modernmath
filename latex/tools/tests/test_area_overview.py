"""Tests of the dependency graph of the areas on /latex/graph.html (area_overview.py): which
arrows it draws, that no area is lost, and that each box opens the graph of its area.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import area_overview  # noqa: E402
import depgraph  # noqa: E402
import layout  # noqa: E402
import site_map  # noqa: E402

LOGIC, SETS, ORDER = (part for part, _, _ in layout.PARTS[:3])


def source(files, deps):
    """The data of site_map.read for statements in these files (label -> file) that use
    others in their text and in their proofs (label -> two lists)."""
    return {"statements": [dict(label=label, file=file) for label, file in files.items()],
            "deps": {label: dict(statement=s, proof=p) for label, (s, p) in deps.items()}}


SMALL = source({"a": f"{LOGIC}/01-x", "b": f"{LOGIC}/02-y", "c": f"{SETS}/01-z", "d": f"{SETS}/01-z"},
               {"b": (["a"], []), "c": (["a"], ["a", "b"]), "d": (["c"], ["a", "eq:none"]),
                "sec:none": (["a"], [])})


class UsesTest(unittest.TestCase):
    def test_uses_are_counted_from_the_used_area_to_the_other_once_for_each_statement(self):
        # c uses a (in its text and in its proof: once) and b, and d uses a; b uses a, and d uses
        # c, within their areas; an equation and a section are no statements.
        self.assertEqual(area_overview.uses_across(SMALL), {(LOGIC, SETS): 3})
        self.assertEqual(area_overview.statements_of(SMALL), {LOGIC: 2, SETS: 2})


class ArrowsTest(unittest.TestCase):
    def test_strong_links_are_drawn_and_the_strongest_of_each_area(self):
        uses = Counter({("p", "q"): 40, ("q", "p"): 30, ("p", "r"): 7, ("q", "r"): 5, ("s", "r"): 2})
        self.assertEqual(area_overview.arrows(uses, 30), {("p", "q"), ("q", "p"), ("p", "r"), ("s", "r")})
        self.assertEqual(area_overview.arrows(uses, 1), set(uses))

    def test_of_equally_strong_links_the_first_is_drawn(self):
        pairs = [("p", "r"), ("q", "r"), ("p", "q")]
        for order in (pairs, pairs[::-1]):
            self.assertEqual(area_overview.arrows(Counter({pair: 3 for pair in order}), 9),
                             {("p", "q"), ("p", "r")})

    def test_without_links_there_are_no_arrows(self):
        self.assertEqual(area_overview.arrows(Counter()), set())


class DotTest(unittest.TestCase):
    def test_boxes_and_arrows(self):
        dot = area_overview.dot(source({**{s["label"]: s["file"] for s in SMALL["statements"]},
                                        "e": f"{ORDER}/01-w"}, {"c": (["a"], []), "e": (["c"], [])}))
        self.assertRegex(dot, rf'"{ORDER}" \[label="[^"]*\\n1", .*: 1 statement\. Open')
        self.assertRegex(dot, rf'"{LOGIC}" \[label="[^"]*\\n2", .*: 2 statements\. Open')
        self.assertIn(f'tooltip="{layout.PART_TITLE[SETS]} uses {layout.PART_TITLE[LOGIC]}: 1 time"', dot)
        self.assertEqual(dot.count(" -> "), 2)
        self.assertEqual(dot.count("URL="), 3)


class PointerTest(unittest.TestCase):
    def test_each_arrow_gets_a_wide_unseen_line_and_the_rest_stays(self):
        box = '<path fill="#e4ebf4" stroke="#2e4a6b" d="M9,9"/>'
        arrow = '<path fill="none" stroke="#6b7785" stroke-width="0.8" d="M1,2C3,4 5,6 7,8"/>'
        svg = f"<svg>{box}{arrow}<polygon/></svg>"
        wide = '<path fill="none" stroke="transparent" stroke-width="10" d="M1,2C3,4 5,6 7,8"/>'
        self.assertEqual(area_overview.easy_to_point_at(svg), f"<svg>{box}{wide}{arrow}<polygon/></svg>")


class EncyclopaediaTest(unittest.TestCase):
    """The graph of the encyclopaedia as it is."""

    @classmethod
    def setUpClass(cls):
        cls.src = site_map.read(ROOT / "latex")
        cls.dot = area_overview.dot(cls.src)
        cls.boxes = dict(re.findall(r'^"([^"]+)" \[label="[^"]*", URL="([^"]*)"', cls.dot, re.M))
        cls.drawn = re.findall(r'^"([^"]+)" -> "([^"]+)"', cls.dot, re.M)

    def test_every_area_with_statements_has_a_box_that_opens_its_graph(self):
        with_graph = {part for part, _, _ in layout.PARTS
                      if depgraph.area_data(self.src, {}, {}, part, "0" * 40)["nodes"]}
        self.assertEqual(set(self.boxes), with_graph)
        for part, url in self.boxes.items():
            self.assertEqual(url, f"../depgraph/{depgraph.slug(part)}/")

    def test_every_area_with_a_link_has_an_arrow(self):
        linked = {area for pair in area_overview.uses_across(self.src) for area in pair}
        self.assertEqual({area for pair in self.drawn for area in pair}, linked)
        self.assertLessEqual(linked, set(self.boxes))

    def test_the_source_of_the_graph_is_the_same_in_every_build(self):
        turned = {**self.src, "statements": self.src["statements"][::-1],
                  "deps": dict(reversed(self.src["deps"].items()))}
        self.assertEqual(area_overview.dot(turned), self.dot)


if __name__ == "__main__":
    unittest.main()
