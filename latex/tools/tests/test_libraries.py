"""Tests of latex/tools/libraries.py, which serves the libraries of the pages from this site, and
of the privacy notice, which says that no page loads anything from another host.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import io
import re
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import libraries  # noqa: E402

HEAD = ('<html><head><meta name="generator" content="mystmd"/>'
        '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/jupyter-matplotlib@0.11.3/css/mpl_widget.css"/>'
        '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.css"/>'
        '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.15.2/dist/katex.min.css"/></head>')
SCRIPT = "var a={rel:`stylesheet`,href:`https://cdn.jsdelivr.net/npm/katex@0.15.2/dist/katex.min.css`,integrity:`sha384-a`}"


def package(**files):
    """An archive as npm writes it."""
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w:gz") as tar:
        for name, text in files.items():
            info = tarfile.TarInfo("package/" + name.replace("__", "/").replace("_", "."))
            info.size = len(text)
            tar.addfile(info, io.BytesIO(text.encode()))
    return out.getvalue()


class Copy(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.site = Path(folder.name)
        self.data = package(LICENSE="MIT", dist__a_js="a", dist__fonts__a_woff2="f", dist__fonts__a_ttf="f", src__b_js="b")

    def copy(self, files, checksum=None):
        wanted = {("@scope/a", "1.0.0"): (checksum or libraries.checksum(self.data), files)}
        with mock.patch.object(libraries, "LIBRARIES", wanted):
            return libraries.copy(self.site, lambda name, version: self.data)

    def test_the_files_that_the_site_needs(self):
        self.assertEqual(self.copy(["LICENSE", "dist/a.js", "dist/fonts/"]), 3)
        folder = self.site / "vendor" / "@scope" / "a@1.0.0"
        self.assertEqual(sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()),
                         ["LICENSE", "dist/a.js", "dist/fonts/a.woff2"])
        self.assertEqual(self.copy(["LICENSE"]), 0)   # there already

    def test_another_archive_stops_the_build(self):
        with self.assertRaisesRegex(SystemExit, "checksum"):
            self.copy(["LICENSE"], "sha512-another")
        self.assertFalse((self.site / "vendor").exists())

    def test_a_file_that_is_not_there_stops_the_build(self):
        with self.assertRaisesRegex(SystemExit, "dist/c.js"):
            self.copy(["LICENSE", "dist/c.js"])


class Theme(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.site = Path(folder.name)
        (self.site / "_assets").mkdir()

    def test_pages_and_scripts_name_the_same_addresses(self):
        """The theme writes the head again once it has loaded: were the addresses in its scripts not
        those of the page, it would load the files from the other host after all."""
        (self.site / "index.html").write_text(HEAD, encoding="utf-8")
        (self.site / "_assets" / "root.js").write_text(SCRIPT, encoding="utf-8")
        self.assertEqual(libraries.theme(self.site), 2)
        page = (self.site / "index.html").read_text(encoding="utf-8")
        script = (self.site / "_assets" / "root.js").read_text(encoding="utf-8")
        self.assertNotIn("https://", page + script)
        self.assertIn('href="/vendor/katex@0.15.2/dist/katex.min.css"', page)
        self.assertIn("href:`/vendor/katex@0.15.2/dist/katex.min.css`", script)
        self.assertEqual(page.count("<link"), 3)   # the theme takes over the elements that it finds
        self.assertEqual(len(set(re.findall(r'href="([^"]+)"', page))), 3)

    def test_something_new_in_the_theme_stops_the_build(self):
        (self.site / "_assets" / "root.js").write_text(SCRIPT.replace("0.15.2", "9.9.9"), encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "katex@9.9.9"):
            libraries.theme(self.site)


class Site(unittest.TestCase):
    """The sources of the pages."""

    def test_the_pages_use_the_libraries_that_are_copied(self):
        used = set()
        for folder in ("latex", "msc/tools", "myst/tools"):
            for f in (ROOT / folder).glob("**/*"):
                if f.suffix in (".py", ".html", ".sh", ".js") and "tests" not in f.parts and f.name != "libraries.py":
                    text = f.read_text(encoding="utf-8").replace("{KATEX}", "0.15.6")
                    self.assertNotIn("cdn.jsdelivr.net", text, f)
                    used.update(re.findall(r"/vendor/(@?[\w/-]+)@([\d.]+)/([\w./-]+)", text))
        self.assertTrue(used)
        for name, version, path in used:
            files = libraries.LIBRARIES[name, version][1]
            self.assertTrue(libraries.wanted(path, files), (name, version, path))

    def test_the_version_of_katex_for_the_longest_pages(self):
        text = (ROOT / "myst" / "tools" / "light_pages.py").read_text(encoding="utf-8")
        self.assertIn(("katex", re.search(r'^KATEX = "([\d.]+)"', text, re.M).group(1)), libraries.LIBRARIES)

    def test_every_view_links_to_the_privacy_notice(self):
        for f in ("latex/tools/search.html", "latex/tools/atlas.html", "latex/tools/depgraph.html", "latex/tools/depgraph.py",
                  "latex/tools/proof_tree_page.py", "latex/tools/postprocess.py", "latex/tools/legacy_pages.py",
                  "msc/tools/pages.py", "msc/tools/viewer.html", "myst/myst.yml", "tools/logibot/privacy.html"):
            with self.subTest(file=f):
                self.assertIn("/privacy/", (ROOT / f).read_text(encoding="utf-8"))

    def test_the_notices_name_the_controller_and_the_editor(self):
        for f in ("latex/tools/privacy.html", "tools/logibot/privacy.html"):
            text = (ROOT / f).read_text(encoding="utf-8")
            self.assertIn("Martino Lupini", text)
            self.assertIn("The editor of ModernMath is LogicArtificialis.", text)


if __name__ == "__main__":
    unittest.main()
