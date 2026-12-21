"""Tests of myst/tools/light_pages.py, which makes the longest MyST pages light.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import io
import json
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "myst"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import check_site  # noqa: E402
import light_pages  # noqa: E402

MATHML = ('<math xmlns="http://www.w3.org/1998/Math/MathML"{}><semantics><mrow><mi>{}</mi></mrow>'
          '<annotation encoding="application/x-tex">\\mathbb{{{}}}</annotation></semantics></math>')


def katex(letter, display=False):
    """A formula as mystmd writes it: MathML, and the HTML of KaTeX with its nested spans."""
    attribute = ' display="block"' if display else ""
    return ('<span class="katex"><span class="katex-mathml">' + MATHML.format(attribute, letter, letter)
            + '</span><span class="katex-html" aria-hidden="true"><span class="base"><span class="strut">'
            f'</span><span class="mord">{letter}</span></span></span></span>')


def light(letter, display=False):
    attribute = ' display="block"' if display else ""
    return (f'<math{attribute}><semantics><mrow><mi>{letter}</mi></mrow><annotation encoding='
            f'"application/x-tex">\\mathbb{{{letter}}}</annotation></semantics></math>')


def short(letter, display=False):
    """A formula in the content of a light page."""
    attribute = ' display="block"' if display else ""
    return f'<math{attribute} data-tex="\\mathbb{{{letter}}}"><mi>{letter}</mi></math>'


BODY = (f'<p>Let <span>{katex("G")}</span> be a group.</p>'
        f'<div><span class="katex-display">{katex("H", True)}</span></div><span>End</span>')
DATA = ["article", {"html": f"<span>{katex('G')}</span>", "value": "\\mathbb{G}"},
        "</script><!-- it's 5 < 6 -->", "line\u2028end\n\\"]


def page(body=BODY, data=DATA):
    stream = json.dumps(json.dumps(data) + "\n").replace("<", "\\u003c").replace(">", "\\u003e")
    return ("<html><head><title>T</title></head><body>" + body
            + "<script>window.__reactRouterContext.streamController.enqueue(" + stream
            + ");</script><p>after</p></body></html>")


def string_of(html):
    """The string of JavaScript that a page gives to the theme, evaluated."""
    literal = re.search(r"enqueue\('((?:[^'\\]|\\.)*)'\);</script>", html).group(1)
    # JSON writes \" for ", and has no \'.
    return json.loads('"' + re.sub(r'\\.|"', lambda m: {"\\'": "'", '"': '\\"'}.get(
        m.group(), m.group()), literal) + '"')


class LightPages(unittest.TestCase):
    def test_formulas_become_mathml_once(self):
        body = light_pages.lighten(page()).split("</head>")[1].split("<script>")[0]
        self.assertEqual(body, f'<body><p>Let <span>{short("G")}</span> be a group.</p><div><span '
                               f'class="katex-display">{short("H", True)}</span></div><span>End</span>')

    def test_tex_is_safe_in_an_attribute(self):
        made = light_pages.trimmed('<math><semantics><mrow><mo>&lt;</mo><mo separator="true">,</mo></mrow><annotation '
                                   'encoding="application/x-tex">a&lt;"b"&amp;</annotation></semantics></math>,')
        self.assertEqual(made, '<math data-tex="a&lt;&quot;b&quot;&amp;"><mo>&lt;</mo><mo>,</mo></math>,')

    def test_only_hidden_icons_lose_their_drawing(self):
        icon = '<svg viewBox="0 0 24 24" class="link-icon"><path d="M13"></path></svg>'
        bare = '<svg class="link-icon"><path></path></svg>'
        link = '<a href="{}" class="link"><span>T</span>{}</a>'
        own, other = "https://modernmath.com/atlas/", "https://doi.org/10.1/x"
        self.assertEqual(light_pages.trimmed(link.format(own, icon) + link.format(other, icon)),
                         link.format(own, bare) + link.format(other, icon))
        css = (ROOT / "myst" / "encyclopaedia.css").read_text(encoding="utf-8")
        self.assertIn('a.link[href^="https://modernmath.com/"] > .link-icon { display: none !important; }', css)

    def test_data_of_the_theme_stay_the_same(self):
        html = light_pages.lighten(page())
        data = json.loads(string_of(html))
        self.assertEqual(data[1], {"html": f"<span>{light('G')}</span>", "value": "\\mathbb{G}"})
        self.assertEqual([data[0], *data[2:]], [DATA[0], *DATA[2:]])

    def test_data_cannot_end_their_script(self):
        html = light_pages.lighten(page())
        script = html[html.index("enqueue("):html.index(");</script><p>after")]
        self.assertNotIn("</script", script)
        self.assertNotIn("<!--", script)
        self.assertNotIn("\u2028", script)

    def test_script_that_draws_is_there_once(self):
        once = light_pages.lighten(page())
        self.assertEqual(once.count(light_pages.DRAW), 1)
        self.assertEqual(light_pages.lighten(once), once)

    def test_a_page_without_data_is_left_alone(self):
        html = f"<html><head></head><body>{BODY}</body></html>"
        self.assertEqual(light_pages.lighten(html), html)

    def test_formula_that_does_not_end_is_an_error(self):
        with self.assertRaises(ValueError):
            light_pages.only_mathml(katex("G")[:-len("</span>")])

    def test_only_long_pages_are_rewritten(self):
        with tempfile.TemporaryDirectory() as folder:
            short, long = Path(folder, "a", "index.html"), Path(folder, "b", "index.html")
            for path, html in ((short, page()), (long, page(BODY * 40))):
                path.parent.mkdir()
                path.write_text(html, encoding="utf-8", newline="\n")
            with mock.patch.object(light_pages, "LIMIT", len(page()) + 1000), \
                    mock.patch.object(sys, "argv", ["light_pages.py", folder]), \
                    redirect_stdout(io.StringIO()) as said:
                light_pages.main()
            self.assertEqual(short.read_text(encoding="utf-8"), page())
            self.assertNotIn("katex-html", long.read_text(encoding="utf-8"))
            self.assertIn("/b/: the content is still", said.getvalue())

    def test_tex_in_mathml_is_not_raw_tex(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "index.html")
            path.write_text(light_pages.lighten(page()), encoding="utf-8", newline="\n")
            self.assertEqual(check_site.problems(path), [])


if __name__ == "__main__":
    unittest.main()
