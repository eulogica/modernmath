"""Tests of how the interactive proof tree at /proof-tree/ redraws (proof_tree_page.py): boxes ticked
one after the other share one redraw, "Complete graph" sets all of them at once, edges have no
dashes where these would be too small to be seen, and nothing of the graph is faded with
``opacity``. The script of the page runs in Node.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import proof_tree_page  # noqa: E402

RUN = """
const elements = {}, timers = new Map(); let last = 0, draws = [];
const element = () => { const classes = new Set(); return {checked: false, setAttribute() {}, classes,
  classList: {toggle: (c, on) => on ? classes.add(c) : classes.delete(c)}}; };
const $ = id => elements[id] ??= element();
const setTimeout = (f, ms) => (timers.set(++last, [f, ms]), last), clearTimeout = id => timers.delete(id);
const run = () => { const waiting = [...timers.values()]; timers.clear(); for (const [f] of waiting) f(); return waiting.map(w => w[1]); };
const S = {def: false, aside: false, ext: true, all: false, focus: {id: 'a', dir: 'up'}, k: 1, x: 0, y: 0};
let size = 3; const graph = () => { draws.push({...S}); return {V: Array(size)}; };
"""


@unittest.skipUnless(shutil.which("node"), "needs Node")
class RedrawTest(unittest.TestCase):
    def run_script(self, steps):
        page = proof_tree_page.VIEWER
        code = [re.search(r"^let G=null.*$", page, re.M).group(0), re.search(r"^function drawSoon.*$", page, re.M).group(0),
                "function draw(){" + re.search(r"^function draw\(\)\{\n(.*?G=graph\(\);)", page, re.M | re.S).group(1) + "}",
                re.search(r"^function apply.*$", page, re.M).group(0),
                page[page.index("const boxes="):page.index("document.addEventListener('click'")]]
        done = subprocess.run(["node", "-e", "\n".join([RUN, *code, steps])], capture_output=True, text=True,
                              encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    TICK = "const tick = (id, on) => { $(id).checked = on; $(id).onchange({target: $(id)}); };"

    def test_boxes_ticked_one_after_the_other_share_one_redraw(self):
        draws, wait = self.run_script(self.TICK + """
            size = 5000; draw(); draws = [];
            tick('#t-ext', false); tick('#t-all', true); tick('#t-def', true); tick('#t-aside', true);
            const wait = run(); console.log(JSON.stringify([draws, wait]));""")
        self.assertEqual(wait, [400])
        self.assertEqual([[d[k] for k in ("def", "aside", "ext", "all")] for d in draws], [[True, True, False, True]])

    def test_a_small_graph_is_redrawn_at_once(self):
        draws, wait = self.run_script(self.TICK + """
            draw(); draws = []; tick('#t-def', true); const wait = run(); console.log(JSON.stringify([draws, wait]));""")
        self.assertEqual((len(draws), wait), (1, [0]))

    def test_another_redraw_takes_the_place_of_the_one_that_waits(self):
        draws = self.run_script(self.TICK + "draw(); tick('#t-def', true); draw(); run(); console.log(draws.length);")
        self.assertEqual(draws, 2)

    def test_complete_graph_is_one_redraw_of_everything(self):
        draws, boxes = self.run_script("""
            draw(); draws = []; $('#t-ext').checked = true; $('#whole').onclick(); run();
            console.log(JSON.stringify([draws, ['#t-def', '#t-aside', '#t-ext', '#t-all'].map(id => $(id).checked)]));""")
        self.assertEqual(boxes, [True, True, False, True])
        state, = draws
        self.assertEqual([state[k] for k in ("def", "aside", "ext", "all", "focus")], [True, True, False, True, None])
        self.assertIn('id="whole"', proof_tree_page.VIEWER)

    def test_dashes_are_left_out_only_where_they_are_under_a_pixel(self):
        page = proof_tree_page.VIEWER
        dashes = [float(x) for d in re.findall(r"^\.e[.{].*$", page, re.M)
                  for x in re.findall(r"stroke-dasharray:([\d.]+)", d)]
        far = self.run_script("""
            const far = [.0045, .19, .2, 1].map(k => (S.k = k, apply(), $('#vp').classes.has('far')));
            console.log(JSON.stringify(far));""")
        self.assertEqual(far, [True, True, False, False])
        self.assertLessEqual(max(dashes) * .2, 1)
        self.assertEqual(len(dashes), 3)
        self.assertGreater(page.index(".far .e{stroke-dasharray:none}"), page.index(".e.hid{stroke-dasharray"))

    def test_boxes_and_edges_are_faded_by_their_paint(self):
        # With `opacity`, the browser composes each of the 45,000 on its own, which takes it many seconds.
        rules = re.findall(r"([^{}]*)\{([^{}]*)\}", re.search(r"<style>(.*?)</style>", proof_tree_page.VIEWER, re.S).group(1))
        graph = [(s, body) for s, body in rules if re.search(r"\.(e|n|dim|far)\b", s)]
        self.assertGreater(len(graph), 20)
        for selector, body in graph:
            self.assertNotRegex(body, r"(?<![\w-])opacity\s*:", selector.strip())
        faded = [s.strip() for s, body in graph if "stroke-opacity:.16" in body]
        self.assertEqual(faded, [".e.dim", ".n.dim :is(rect,circle,text)"])

    def test_every_arrowhead_exists(self):
        page = proof_tree_page.VIEWER
        used = set(re.findall(r"marker-end:url\(#([\w-]+)\)", page))
        self.assertEqual(used, set(re.findall(r'<marker id="([\w-]+)"', page)))
        self.assertEqual(len(used), 5)


if __name__ == "__main__":
    unittest.main()
