"""Tests of the copies for programs (copies.py), of the dates of the pages (dates.py) and of
the MyST files they are made from.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "myst", "msc"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import copies  # noqa: E402
import dates  # noqa: E402
import head_tags  # noqa: E402
import layout  # noqa: E402
import search  # noqa: E402
import site_map  # noqa: E402
import sitemap  # noqa: E402

STEM = "46-functional-analysis/07-duality"
PAGE = "https://modernmath.com/functional-analysis/duality/"
SOURCE = """---
description: "For search engines"
---

(sec-duality)=
# Dual spaces

See [](#sec-about-functional-analysis), [the theorem](#thm-a), {prf:ref}`thm-a`,
{prf:ref}`this <thm-a>` on $[0,1)$, [](#sec-part) and
[the guide](../guide.md#sec-guide).

% A comment.

(sec-part)=
## A part

:::{prf:theorem} Duals of {cite}`Brezis2011`
:label: thm-a

By {eq}`eq-A` and {cite}`Brezis2011, Davidson2025`:

$$
x=y
$$ (eq-A)

```{list-table}
* - cell
```

After the table.
:::

:::{prf:proof}
Clear.
:::

```{image} a.jpg
:alt: A picture
```

% history

Duals are due to someone {cite:p}`Brezis2011`.

% formalisation-note

It is formalised.
"""


def a_copy(source=SOURCE, said=""):
    """The Copies of a small encyclopaedia, and SOURCE as Markdown; said is the LaTeX of its
    theorem."""
    statement = dict(label="thm:a", kind="theorem", num="46B10.1.1", title="Duals", cites=["Brezis2011"],
                     text=said, section=9, file=STEM)
    src = dict(entries=[dict(file=STEM, n=9, page="46B10.1", title="Dual spaces", label="sec:duality")],
               statements=[statement], deps={"thm:a": dict(statement=[], proof=["def:b"])},
               figures=[], subsections=[], proofs=[])
    made = copies.Copies(src, {"thm:a": "published"}, {"thm:a": "H00A"},
                         {f"myst/{STEM}.md": "2026-12-07"}, {STEM: {"eq-a": "4"}})
    made.place["sec-part"] = ("A part", f"{PAGE}#sec-part")
    path = mock.Mock()
    path.read_text.return_value = source
    path.relative_to.return_value = Path(f"myst/{STEM}.md")
    return made, made.entry(STEM, path)


class MarkdownCopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.made, cls.text = a_copy()

    def test_opens_with_its_title_address_and_date(self):
        self.assertTrue(self.text.startswith(f"# Dual spaces\n\n- Page 46B10.1: <{PAGE}>\n"))
        self.assertIn("- Last changed: 2026-12-07\n", self.text)
        self.assertNotIn("For search engines", self.text)

    def test_names_its_licence(self):
        self.assertIn("- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credit to "
                      "ModernMath, edited by LogicArtificialis\n", self.text)
        with mock.patch.object(copies.search, "main_results", return_value=set()):
            self.assertEqual(self.made.data()["licence"], "https://creativecommons.org/licenses/by/4.0/")

    def test_the_licence_is_the_same_everywhere(self):
        root = copies.layout.ROOT
        self.assertTrue((root / "LICENSE").read_text(encoding="utf-8").startswith("Attribution 4.0 International"))
        self.assertIn("content: CC-BY-4.0", (root / "myst/myst.yml").read_text(encoding="utf-8"))
        for path in ("myst/guide.md", "latex/entries/00-modernmath.tex"):
            self.assertIn(copies.layout.LICENCE_URL, (root / path).read_text(encoding="utf-8"), path)

    def test_statement_opens_with_number_name_tag_and_flag(self):
        self.assertIn("**Theorem 46B10.1.1** (Duals of [Brezis2011]). *[tag H00A]"
                      "(https://modernmath.com/latex/tag/H00A.html), published*\n", self.text)

    def test_references_are_links_with_a_text(self):
        for link in (f"[the theorem]({PAGE}#thm-a)", f"[Theorem 46B10.1.1]({PAGE}#thm-a)",
                     f"[this]({PAGE}#thm-a) on $[0,1)$, [A part]({PAGE}#sec-part)",
                     "[Functional analysis](https://modernmath.com/functional-analysis/)",
                     "[the guide](https://modernmath.com/guide/#sec-guide)"):
            self.assertIn(link, self.text)
        self.assertEqual(self.made.unknown, [])

    def test_the_history_and_the_note_have_headings(self):
        self.assertIn("\n\n## History\n\nDuals are due to someone [Brezis2011].\n\n## Formalisation\n\n"
                      "It is formalised.\n\n## Works cited\n", self.text)

    def test_equations_and_citations(self):
        self.assertIn("By (4) and [Brezis2011, Davidson2025]", self.text)
        self.assertIn("x=y\n\\tag{4} $$", self.text)
        works = self.text.split("## Works cited")[1]
        self.assertIn("[Brezis2011] Haim Brezis, *Functional analysis", works)
        self.assertIn("https://doi.org/10.1007/978-0-387-70914-7", works)

    def test_equation_in_another_entry_links_to_its_owner(self):
        made, _ = a_copy()
        other = "46-functional-analysis/73-relative-lengths-cartan-pairs"
        made.equations[other] = {"eq-moved": "17"}
        self.assertEqual(made.inline("{eq}`eq-moved`", STEM, {}),
                         "[(17)](https://modernmath.com/functional-analysis/relative-lengths-cartan-pairs/#eq-moved)")

    def test_unknown_or_ambiguous_equation_does_not_guess(self):
        made, _ = a_copy()
        made.equations["one"] = {"eq-moved": "17"}
        made.equations["two"] = {"eq-moved": "18"}
        self.assertEqual(made.inline("{eq}`eq-moved`", STEM, {}), "(eq-moved)")
        self.assertEqual(made.inline("{eq}`eq-missing`", STEM, {}), "(eq-missing)")

    def test_nothing_that_only_a_builder_understands_is_left(self):
        self.assertNotRegex(self.text, r"(?m):::|```|\{[\w:]+\}`|^\(sec|^:\w+:|^%|A picture")

    def test_the_data_have_the_text_of_the_statement(self):
        text = self.made.texts["thm:a"]
        self.assertIn("By (4) and [Brezis2011, Davidson2025]", text)
        self.assertIn("After the table.", text)
        self.assertNotIn("Clear", text)

    def test_the_sources_end_the_statement_and_are_in_the_data(self):
        made, text = a_copy(said="\\origin{\\cite[p.~7]{Davidson2025}}\n\\othername{\\cite{Kelley1975}, as X}\n")
        self.assertIn("\n\n*Sources:* [Davidson2025], p. 7\n\n*Other names:* [Kelley1975], as X\n", text)
        # A work that only a source names is among the works cited.
        self.assertIn("\n- [Kelley1975] John L. Kelley", text.split("## Works cited")[1])
        with mock.patch.object(copies.search, "main_results", return_value=set()):
            self.assertEqual(made.data()["statements"][0]["sources"],
                             {"Sources": "[Davidson2025], p. 7", "Other names": "[Kelley1975], as X"})
            self.assertIsNone(self.made.data()["statements"][0]["sources"])
        self.assertNotIn("*Sources:*", self.text)

    def test_the_data_number_a_page_by_its_label(self):
        with mock.patch.object(copies.search, "main_results", return_value=set()):
            data = self.made.data()
        self.assertEqual(data["format"], 2)
        self.assertEqual([e["number"] for e in data["entries"]], ["46B10.1"])
        self.assertEqual([s["number"] for s in data["statements"]], ["46B10.1.1"])
        guide = (copies.layout.MYST / "guide.md").read_text(encoding="utf-8")
        self.assertIn(f"`format` is the number of its form, now {data['format']},", guide)

    def test_a_reference_to_nothing_is_noticed(self):
        made, _ = a_copy(SOURCE + "\n{prf:ref}`thm-none`\n")
        self.assertEqual(made.unknown, [f"{STEM}: thm-none"])


class Sources(unittest.TestCase):
    """What mystmd reads otherwise than the author meant, without an error."""

    def test_the_title_of_a_statement_is_on_one_line(self):
        """Else its label is taken for text, and the links to it lead nowhere."""
        for page in layout.myst_pages():
            for m in re.finditer(r"^:::\{prf:(?!proof)\w+\}[^\n]*\n(?!:label:)[^\n]*",
                                 page.read_text(encoding="utf-8"), re.M):
                self.fail(f"{page.name}: no label under {m.group(0)!r}")

    def test_a_block_inside_a_block_has_another_fence(self):
        """Else the end of the inner block ends the outer one, and what follows shows as code."""
        for page in layout.myst_pages():
            inside = []
            for n, line in enumerate(page.read_text(encoding="utf-8").split("\n"), 1):
                m = re.fullmatch(r"\s*(:{3,}|`{3,})(.*)", line)
                if m and m.group(2).strip():
                    self.assertFalse([f for f in inside if f[0] == m.group(1)[0] and len(f) <= len(m.group(1))],
                                     f"{page.name}:{n}")
                    inside.append(m.group(1))
                elif m:
                    self.assertTrue(inside and inside.pop() == m.group(1), f"{page.name}:{n}")
            self.assertEqual(inside, [], page.name)

    def test_every_statement_has_a_text_and_every_reference_a_target(self):
        src = site_map.read(layout.LATEX)
        made = copies.Copies(src, {}, search.read_tags(), {}, {})
        for stem in layout.stems():
            if stem != layout.FRONT:
                made.entry(stem)
        made.entry(copies.GUIDE, layout.MYST / "guide.md")
        self.assertEqual(made.unknown, [])
        self.assertEqual([s["label"] for s in src["statements"] if not made.texts.get(s["label"])], [])


class Dates(unittest.TestCase):
    def test_only_changes_of_the_text_count(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()

            def commit(day, **files):
                for name, text in files.items():
                    path = root / "myst" / f"{name}.md"
                    path.parent.mkdir(exist_ok=True)
                    path.write_text(text, encoding="utf-8", newline="\n")
                git("add", "-A")
                git("commit", "-qm", "x", day=day)

            def git(*args, day="2026-01-01"):
                when = f"{day}T12:00:00+0000"
                subprocess.run(["git", "-C", folder, "-c", "user.name=T", "-c", "user.email=t@example.org",
                                "-c", "commit.gpgsign=false", *args], check=True, capture_output=True,
                               env={**dates.os.environ, "GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when})

            git("init", "-q")
            body = "# Title\n\n" + "A long text that stays the same. " * 20
            commit("2026-01-01", a=body, b=body + "b")
            commit("2026-01-02", a=body + "More.\n")
            git("mv", "myst/a.md", "myst/c.md")
            git("commit", "-qm", "move", day="2026-01-03")
            commit("2026-01-04", c="---\ndescription: D\n---\n\n" + body + "More.\n")
            commit("2026-01-05", c="---\ndescription: D\n---\n\n" + body.replace(" The", "\nThe") + "\nMore.")
            pages = [root / "myst" / "c.md", root / "myst" / "b.md"]
            with mock.patch.object(layout, "ROOT", root), \
                    mock.patch.object(layout, "myst_pages", lambda: pages):
                dates.modified.cache_clear()
                self.assertEqual(dates.modified(), {"myst/c.md": "2026-01-02", "myst/b.md": "2026-01-01"})
                (root / ".git" / "shallow").write_bytes(dates.git("rev-list", "--max-parents=0", "HEAD"))
                dates.modified.cache_clear()
                self.assertEqual(dates.modified(), {})
        dates.modified.cache_clear()

    def test_written(self):
        self.assertEqual(dates.written("2026-12-07"), "7 December 2026")

    def test_sitemap_and_pages_give_them(self):
        with mock.patch.object(dates, "modified", lambda: {f"myst/{STEM}.md": "2026-12-07",
                                                           "myst/guide.md": "2026-12-08"}):
            self.assertEqual(sitemap.changes(), {"/functional-analysis/duality/": "2026-12-07",
                                                 "/guide/": "2026-12-08"})
            found = head_tags.copied()
        self.assertEqual(found[Path("functional-analysis/duality/index.html")],
                         ("https://modernmath.com/functional-analysis/duality.md", "2026-12-07"))
        self.assertEqual(found[Path("functional-analysis/index.html")],
                         ("https://modernmath.com/functional-analysis.md", None))
        self.assertNotIn(Path("index.html"), found)


if __name__ == "__main__":
    unittest.main()
