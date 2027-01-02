"""The advisory report of roadmap_ready.py on references that no \\uses lists."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import layout  # noqa: E402
import roadmap_ready  # noqa: E402

RESULT = r"""\begin{proposition}\label{prop:alephs}
Every infinite cardinal is an aleph.
\end{proposition}
\begin{proof}
By induction.
\end{proof}
"""


class ReferencesOutsideUsesTest(unittest.TestCase):
    def found(self, remark):
        """The findings (check, label) on a page with RESULT and this remark."""
        stem = next(s for s in layout.stems() if not layout.is_intro(s) and s != layout.FRONT)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "latex"   # the codes of the pages are beside it
            (Path(tmp) / layout.CODES).parent.mkdir(parents=True)
            shutil.copy(layout.LATEX.parent / layout.CODES, Path(tmp) / layout.CODES)
            page = root / "entries" / f"{stem}.tex"
            page.parent.mkdir(parents=True)
            page.write_text("\\section{Alephs}\\label{sec:alephs}\n" + RESULT + remark, encoding="utf-8")
            stems, layout.stems = layout.stems, lambda *a: [stem]
            try:
                found = roadmap_ready.check(root)[1]
            finally:
                layout.stems = stems
        return [(f["check"], f["label"]) for f in found.get(stem, []) if f["check"] in ("uses", "remarks")]

    def remark(self, uses, text):
        return "\\begin{remark}\\label{rem:ch}\n" + uses + text + "\n\\end{remark}\n"

    def test_a_remark_that_rests_on_a_result(self):
        text = r"By Proposition~\ref{prop:alephs} the cardinality of $\mathbb{R}$ is an aleph."
        self.assertEqual(self.found(self.remark("", text)), [("remarks", "rem:ch")])
        self.assertEqual(self.found(self.remark("\\uses{prop:alephs}\n", text)), [])

    def test_a_remark_that_points_to_a_result(self):
        for words in ("See also", "Compare"):
            self.assertEqual(self.found(self.remark("", words + r" Proposition~\ref{prop:alephs}.")), [])


if __name__ == "__main__":
    unittest.main()
