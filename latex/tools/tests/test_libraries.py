"""Tests of latex/tools/libraries.py, which serves the libraries of the pages from the site.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import base64
import hashlib
import io
import re
import sys
import tarfile
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "myst", "msc"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import libraries  # noqa: E402
import light_pages  # noqa: E402
from libraries import Library, outside  # noqa: E402

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.15.2/dist/katex.min.css"
ICONS_CSS = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.css"


def package(**files):
    """A package as the npm registry gives it, and its hash."""
    archive = io.BytesIO()
    with tarfile.open(fileobj=archive, mode="w:gz") as tar:
        for name, content in files.items():
            member = tarfile.TarInfo(name)
            member.size = len(content)
            tar.addfile(member, io.BytesIO(content))
    data = archive.getvalue()
    return data, base64.b64encode(hashlib.sha512(data).digest()).decode()


def a_library(files=("LICENSE", "dist/a.js", "fonts/"), **more):
    data, sha512 = package(**{"package/LICENSE": b"free", "package/dist/a.js": b"1", "package/dist/b.js": b"2",
                              "package/fonts/x.woff2": b"3", "package/fonts/../../out": b"4", **more})
    return Library("@scope/a", "1.0", sha512, files), data


class Get(unittest.TestCase):
    def test_the_files_named_and_no_others(self):
        library, data = a_library()
        self.assertEqual(libraries.published(library, data),
                         {"LICENSE": b"free", "dist/a.js": b"1", "fonts/x.woff2": b"3"})

    def test_a_package_with_another_hash_is_refused(self):
        library, data = a_library()
        with self.assertRaisesRegex(SystemExit, "hash"):
            libraries.published(library, data + b" ")

    def test_a_file_that_the_package_does_not_have(self):
        library, data = a_library(files=("LICENSE", "dist/c.js"))
        with self.assertRaisesRegex(SystemExit, "dist/c.js"):
            libraries.published(library, data)

    def test_a_library_is_fetched_once(self):
        library, data = a_library()
        asked = []
        with tempfile.TemporaryDirectory() as folder:
            for new in (1, 0):
                self.assertEqual(libraries.get(Path(folder), (library,), lambda url: asked.append(url) or data), new)
            self.assertEqual(Path(folder, "libraries/@scope/a@1.0/dist/a.js").read_bytes(), b"1")
            self.assertEqual([p.name for p in Path(folder, "libraries/@scope").iterdir()], ["a@1.0"])
        self.assertEqual(asked, ["https://registry.npmjs.org/@scope/a/-/a-1.0.tgz"])


class Rewrite(unittest.TestCase):
    def test_the_pages_and_the_scripts_of_the_theme(self):
        page = (f'<link rel="stylesheet" href="{KATEX_CSS}" integrity="sha384-x" crossorigin="anonymous"/>'
                f'<link rel="stylesheet" href="{ICONS_CSS}"/><a href="https://www.jsdelivr.com/">é</a>\r\n')
        script = f"a={{rel:`stylesheet`,href:`{KATEX_CSS}`}},b=`https://cdn.jsdelivr.net/npm/`"
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder)
            for name, text in (("index.html", page), ("_assets/root.js", script), ("other.html", "<p>none</p>")):
                (site / name).parent.mkdir(exist_ok=True)
                (site / name).write_bytes(text.encode())
            self.assertEqual(libraries.rewrite(site), 2)
            self.assertEqual((site / "index.html").read_bytes().decode(),
                             page.replace(KATEX_CSS, "/libraries/katex@0.15.2/dist/katex.min.css")
                             .replace(ICONS_CSS, "/libraries/font-awesome@4.7.0/css/font-awesome.css"))
            self.assertEqual((site / "_assets/root.js").read_text(encoding="utf-8"),
                             script.replace(KATEX_CSS, "/libraries/katex@0.15.2/dist/katex.min.css"))


class Outside(unittest.TestCase):
    """What a browser loads as it opens a page, and what it does not."""

    def test_what_a_page_loads(self):
        for text in ('<script src="https://a.example/x"></script>',
                     "<script async src='//a.example/x'></script>",
                     '<script src=https://a.example/x></script>', '<link rel="stylesheet" href="https://a.example/x"/>',
                     '<link href="https://a.example/x" rel="shortcut icon">',
                     '<link rel=preconnect href="https://a.example/x">',
                     '<img alt="a > b" src="https://a.example/x">', '<img srcset="/a.png 1x, https://a.example/x 2x">',
                     '<iframe src="https://a.example/x"></iframe>', '<object data="https://a.example/x"></object>',
                     '<svg><image xlink:href="https://a.example/x"/></svg>',
                     '<style>@import "https://a.example/x";</style>',
                     "<style>a{background:url( 'https://a.example/x' )}</style>",
                     '<p style="background:url(https://a.example/x)">a</p>',
                     '<p style="background:url(&quot;https://a.example/x&quot;)">a</p>',
                     '<script type="module">import {b} from "https://a.example/x"</script>',
                     '<script>import("https://a.example/x")</script>', '<script>fetch(`https://a.example/x`)</script>'):
            with self.subTest(text=text):
                self.assertEqual([u.removeprefix("https:") for u in outside(f"<html>{text}</html>")], ["//a.example/x"])

    def test_what_a_page_does_not_load(self):
        for text in ('<a href="https://a.example/">a</a>', '<link rel="canonical" href="https://a.example/">',
                     '<link rel="license" href="https://a.example/">',
                     '<meta property="og:image" content="https://a.example/x">',
                     '<script src="/a.js"></script><img src="../b.png"><img src="data:image/png;base64,AA//">',
                     '<img src="https://modernmath.com/a.png">', '<!-- <script src="https://a.example/x"></script> -->',
                     '<script>var a = "<img src=\'https://a.example/x\'>", b = "https://a.example/";</script>',
                     '<script>window.a.streamController.enqueue("import \'https://a.example/x\'")</script>',
                     '<svg xmlns="http://www.w3.org/2000/svg"></svg>', '<form action="https://a.example/"></form>'):
            with self.subTest(text=text):
                self.assertEqual(outside(text), [])

    def test_style_sheets_and_scripts(self):
        self.assertEqual(outside("@import url(//a.example/x); b{src:url(c.woff2)}", "css"), ["//a.example/x"])
        self.assertEqual(outside("x={rel:`stylesheet`,href:`https://a.example/x`,integrity:`y`}", "js"),
                         ["https://a.example/x"])
        self.assertEqual(outside('x="https://a.example/";y={rel:`stylesheet`,href:`/b.css`}', "js"), [])


class Check(unittest.TestCase):
    def check(self, page):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()) as said:
            site = Path(folder)
            for name, text in (("libraries/a@1/a.js", 'fetch("https://a.example/")'), ("b/index.html", page)):
                (site / name).parent.mkdir(parents=True)
                (site / name).write_text(text, encoding="utf-8")
            try:
                return libraries.check(site)
            except SystemExit:
                return said.getvalue()

    def test_a_site_that_loads_nothing_from_elsewhere(self):
        self.assertEqual(self.check('<script src="/libraries/a@1/a.js"></script>'
                                    '<script src="../libraries/a@1/a.js"></script>'), 1)

    def test_a_file_from_another_host_is_named_with_its_page(self):
        said = self.check('<script src="https://a.example/x.js"></script>')
        self.assertIn("https://a.example/x.js\n    in b/index.html", said)

    def test_the_scripts_for_notebooks_are_left_out(self):
        script = 'fetch("https://a.example/x.js")'
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()):
            Path(folder, "1.thebe-core.min.js").write_text(script, encoding="utf-8")
            self.assertEqual(libraries.check(Path(folder)), 0)
            Path(folder, "other.js").write_text(script, encoding="utf-8")
            with self.assertRaises(SystemExit):
                libraries.check(Path(folder))

    def test_a_library_that_is_not_there(self):
        for address in ("/libraries/a@2/a.js", "../../libraries/a@1/a.js", "/libraries/a@1/b.js"):
            with self.subTest(address=address):
                self.assertIn(address, self.check(f'<script src="{address}"></script>'))


class Sources(unittest.TestCase):
    """The programs that write the pages, and LIBRARIES."""
    WRITERS = ("latex/build.sh", "latex/tools/atlas.html", "latex/tools/depgraph.html", "latex/tools/search.html",
               "latex/tools/depgraph.py", "latex/tools/proof_tree_page.py", "latex/tools/legacy_pages.py",
               "msc/tools/pages.py", "msc/tools/viewer.html")

    def test_no_page_is_written_with_another_host(self):
        for name in self.WRITERS:
            text = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                self.assertEqual(outside(text), [])
                self.assertNotRegex(text, r"cdn\.jsdelivr|cdnjs|unpkg\.com|googleapis")
        self.assertEqual(outside(light_pages.HEAD), [])

    def test_each_library_that_a_page_asks_for_is_published(self):
        published = {f"{library.name}/{file}" for library in libraries.LIBRARIES for file in library.files}
        asked = set()
        for text in [light_pages.HEAD] + [(ROOT / name).read_text(encoding="utf-8") for name in self.WRITERS]:
            asked |= set(re.findall(r'["/]libraries/([^"\s]+@[^"\s]+)"', text))
        self.assertEqual(len(asked), 5, asked)
        self.assertLessEqual(asked, published)

    def test_each_library_comes_with_its_licence(self):
        for library in libraries.LIBRARIES:
            with self.subTest(library=library.name):
                self.assertTrue({"LICENSE", "README.md"} & set(library.files))


if __name__ == "__main__":
    unittest.main()
