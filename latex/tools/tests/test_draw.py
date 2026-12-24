"""Tests of postprocess.draw, which runs Graphviz with a limit, so that a drawing that hangs
ends the build with a message instead of holding back every later build of main.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import contextlib
import io
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))  # postprocess adds formal/tools and msc/tools

with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402

RUN = subprocess.run


def instead_of_dot(code):
    """subprocess.run with a Python program in the place of Graphviz."""
    return mock.patch.object(postprocess.subprocess, "run",
                             lambda args, **options: RUN([sys.executable, "-c", code], **options))


class DrawTest(unittest.TestCase):
    def test_a_drawing_in_time_is_returned(self):
        with instead_of_dot("import sys; print('<svg>' + sys.stdin.read() + '</svg>')"):
            drawn = postprocess.draw("digraph G {}", "a small graph")
        self.assertEqual(drawn.returncode, 0)
        self.assertEqual(drawn.stdout.strip(), "<svg>digraph G {}</svg>")

    def test_a_drawing_that_hangs_ends_the_build_and_is_named(self):
        with instead_of_dot("import time; time.sleep(60)"), self.assertRaises(SystemExit) as end:
            postprocess.draw("digraph G {}", "the dependency graph", limit=1)
        self.assertIn("the dependency graph", str(end.exception.code))
        self.assertIn("1 seconds", str(end.exception.code))

    def test_a_long_drawing_is_reported(self):
        log = io.StringIO()
        with instead_of_dot("pass"), mock.patch.object(postprocess.time, "monotonic", side_effect=[0, 75]), \
                contextlib.redirect_stdout(log):
            postprocess.draw("digraph G {}", "the dependency graph")
        self.assertEqual(log.getvalue(), "Graphviz drew the dependency graph in 75 seconds\n")

    def test_every_drawing_has_the_limit(self):
        source = (ROOT / "latex" / "tools" / "postprocess.py").read_text(encoding="utf-8")
        self.assertEqual(source.count('["dot"'), 1)


if __name__ == "__main__":
    unittest.main()
