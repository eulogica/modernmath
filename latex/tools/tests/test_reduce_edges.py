"""Tests of site_map.reduce_edges, which leaves out of the maps the links that others imply.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import random
import sys
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import site_map  # noqa: E402


def reached(edges):
    """The pairs (a, b) such that a path of the edges leads from a to b."""
    pairs = set(edges)
    while True:
        more = {(a, d) for a, b in pairs for c, d in edges if b == c} - pairs
        if not more:
            return pairs
        pairs |= more


class ReduceEdgesTest(unittest.TestCase):
    def test_an_implied_edge_is_left_out(self):
        self.assertEqual(site_map.reduce_edges({(1, 2), (2, 3), (1, 3)}), {(1, 2), (2, 3)})

    def test_a_cycle_stays(self):
        self.assertEqual(site_map.reduce_edges({(1, 2), (2, 1)}), {(1, 2), (2, 1)})

    def test_the_edges_given_are_not_changed(self):
        edges = {(1, 2), (2, 3), (1, 3)}
        site_map.reduce_edges(edges)
        self.assertEqual(edges, {(1, 2), (2, 3), (1, 3)})

    def test_what_reaches_what_is_kept_and_no_edge_is_superfluous(self):
        numbers = random.Random(0)
        for _ in range(200):
            size = numbers.randint(2, 8)
            edges = {(numbers.randrange(size), numbers.randrange(size)) for _ in range(20)}
            edges = {(u, v) for u, v in edges if u != v}
            kept = site_map.reduce_edges(edges)
            self.assertLessEqual(kept, edges)
            self.assertEqual(reached(kept), reached(edges))
            for e in kept:
                self.assertNotIn(e, reached(kept - {e}))

    def test_a_large_map_takes_seconds(self):
        """The map of the front page has thousands of edges, and grows with every page."""
        edges = {(u, v) for u in range(700) for v in range(u + 1, min(u + 10, 700))}
        start = time.monotonic()
        self.assertEqual(site_map.reduce_edges(edges), {(u, u + 1) for u in range(699)})
        self.assertLess(time.monotonic() - start, 30)


if __name__ == "__main__":
    unittest.main()
