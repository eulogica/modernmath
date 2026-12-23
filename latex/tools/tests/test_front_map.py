"""Tests of the map of the areas on the front page of the MyST site: its data go into the
widget that draws it, so that the page stays short (mystmd takes very long to parse a page
with the data in it).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import site_map  # noqa: E402  (latex/tools/site_map.py)

spec = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
myst_site_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(myst_site_map)

WIDGET = myst_site_map.MAP_WIDGET.read_text(encoding="utf-8")


def data_in(code):
    line = next(l for l in code.split("\n") if l.startswith("const DATA = "))
    return json.loads(line[len("const DATA = "):-1])


class FrontMapTest(unittest.TestCase):
    def test_the_widget_in_the_repository_holds_no_data(self):
        self.assertIsNone(data_in(WIDGET))
        self.assertIn('model.get("data") ?? DATA', WIDGET)

    def test_the_data_go_into_the_widget_and_change_nothing_else(self):
        data = site_map.map_data(site_map.read(ROOT / "latex"), "myst")
        code = myst_site_map.with_map_data(WIDGET, data)
        self.assertEqual(data_in(code), json.loads(json.dumps(data)))
        self.assertTrue(data_in(code)["nodes"])
        self.assertEqual(myst_site_map.with_map_data(code, None), WIDGET)

    def test_a_page_is_named_by_its_label_and_not_by_the_number_of_its_main_results(self):
        """SECTION 108 · 3 MAIN RESULTS was the old name of Page 18A05.1."""
        data = site_map.map_data(site_map.read(ROOT / "latex"), "myst")
        self.assertEqual({e["title"]: e["page"] for e in data["entries"]}["Categories, objects, and morphisms"],
                         "18A05.1")
        self.assertIn("const pageName = n => `Page ${entries.get(n).page}`;", WIDGET)
        self.assertNotRegex(WIDGET, r"SECTION|MAIN RESULT|Section \$\{|\bmains\}|\} main result")

    def test_the_data_are_written_as_they_are(self):
        data = {"title": "\\1 \\g<0> \"S∞\" \n;"}
        self.assertEqual(data_in(myst_site_map.with_map_data(WIDGET, data)), data)

    def test_a_widget_without_the_line_of_its_data_stops_the_build(self):
        with self.assertRaises(SystemExit):
            myst_site_map.with_map_data("export default {};\n", {})


if __name__ == "__main__":
    unittest.main()
