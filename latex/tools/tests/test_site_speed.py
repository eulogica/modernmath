"""The site is immutable for the duration of each command."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import check_site  # noqa: E402


class SiteChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.site = Path(temp.name)

    def check(self, name, workers=2):
        return subprocess.run([sys.executable, str(TOOLS / name), str(self.site)],
                              env=dict(os.environ, MM_SITE_WORKERS=str(workers)),
                              capture_output=True, text=True, timeout=90)

    def test_parent_and_anchor(self):
        for name in ('a', 'b'):
            sub = self.site / name
            sub.mkdir()
            (sub / 'index.html').write_text(
                f'<a href="local.html#{name}">relative</a>'
                '<a href="/a/local#a">absolute</a>'
                '<a href="/a/l%6fcal.html#a">encoded</a>'
                '<a href="../a/">index</a>', encoding='utf8')
            (sub / 'local.html').write_text(f'<b id="{name}">local</b>', encoding='utf8')
        r = self.check('check_links.py')
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn('8 internal links checked', r.stdout)
        (self.site / 'b/local.html').write_text('<a href="/missing">1</a>' * 3, encoding='utf8')
        r = self.check('check_links.py')
        self.assertEqual(r.returncode, 1)
        self.assertIn('3 links', r.stdout)
        self.assertIn('1 missing anchors', r.stdout)
        self.assertIn('local.html#b', r.stdout)

    def test_sorted_diagnostics_across_batch_boundary(self):
        for i in range(515):
            text = '<p>??</p>' if i in (0, 37, 511, 512, 514) else '<code>??</code>'
            (self.site / f'{i:03}.html').write_text(text, encoding='utf8')
        one = self.check('check_site.py', 1)
        self.assertEqual(one.returncode, 1)
        self.assertIn('5 of 515', one.stdout)
        for count in (2, 3):
            many = self.check('check_site.py', count)
            self.assertEqual((one.stdout, one.stderr, one.returncode),
                             (many.stdout, many.stderr, many.returncode))

    def test_worker_error_propagates(self):
        with self.assertRaises(FileNotFoundError):
            list(check_site.reports([self.site / 'missing.html'] * 40, 2))

    def test_invalid_setting(self):
        self.assertNotEqual(self.check('check_site.py', 0).returncode, 0)

    def test_large_page_does_not_reorder_the_report(self):
        for i in range(34):
            text = '<p>??</p>' if i in (1, 20, 32) else '<b>ok</b>'
            if i == 20:
                text += '<!--' + 'z' * (4 * 1024 * 1024) + '-->'
            (self.site / f'{i:02}.html').write_text(text, encoding='utf8')
        one, two = self.check('check_site.py', 1), self.check('check_site.py', 2)
        self.assertEqual(one.returncode, 1)
        self.assertIn('3 of 34', one.stdout)
        self.assertEqual((one.stdout, one.stderr, one.returncode),
                         (two.stdout, two.stderr, two.returncode))


if __name__ == "__main__":
    unittest.main()
