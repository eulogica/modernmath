"""Tests of the graph of a page in latex/tools/depgraph.html, embedded in the page and in full.

    python3 -m unittest discover -s latex/tools/tests

Node runs the script of the template, as it is, on a small area, with stand-ins for the
document and for the layout of dagre, which puts the boxes in a row, 100 pixels apart. Each
step clicks a box of the graph or a part of the path above it, ticks a checkbox, presses a
button, or drags; after each, the driver reports what is drawn.
"""

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "depgraph.html"

PHONE = (320, 290)   # the frame of the graph on a phone, without its bar

DRIVER = r"""
const [html, data, address, steps, frame, size] = JSON.parse(require("fs").readFileSync(0, "utf8"));
const script = html.slice(html.lastIndexOf("<script>") + 8, html.lastIndexOf("</script>"));
function element(id) {
  const e = { id, attrs: {}, childNodes: [], on: {}, dataset: {}, style: {}, value: "", checked: false,
    classList: { set: new Set(), add(c) { this.set.add(c); }, remove(c) { this.set.delete(c); },
                 toggle(c, on) { on ? this.set.add(c) : this.set.delete(c); } },
    setAttribute(k, v) { this.attrs[k] = String(v); }, getAttribute(k) { return this.attrs[k]; },
    appendChild(c) { this.childNodes.push(c); return c; },
    addEventListener(k, f) { this.on[k] = f; }, querySelectorAll: () => [],
    setPointerCapture() {},
    getBoundingClientRect: () => ({ width: frame[0], height: frame[1], left: 0, top: 0 }) };
  // Emptying an element drops its children.
  for (const k of ["innerHTML", "textContent"]) {
    let text = "";
    Object.defineProperty(e, k, { get: () => text, set(v) { text = v; if (!v) this.childNodes = []; } });
  }
  return e;
}
const ids = {};
const byId = (id) => (ids[id] ||= element(id));
byId("depth").value = "2"; byId("dir").value = "down";
let made = {};
const document = { getElementById: byId, body: element("body"), documentElement: {},
  querySelectorAll: () => [], createElement: element,
  createElementNS(_, tag) {
    const e = element(tag), set = e.setAttribute;
    e.setAttribute = function (k, v) { if (k === "id") ids[v] = e; if (k === "data-id") made[v] = e; set.call(e, k, v); };
    return e;
  } };
class Graph {
  constructor() { this.n = new Map(); this.e = new Map(); }
  setGraph() {} setDefaultEdgeLabel() {}
  setNode(v, d) { this.n.set(v, { ...d, x: 50 + 100 * this.n.size, y: size[1] / 2 }); } hasNode(v) { return this.n.has(v); }
  setEdge(v, w, d) { this.e.set(v + "|" + w, [{ v, w }, { ...d, points: [] }]); }
  nodes() { return [...this.n.keys()]; } node(v) { return this.n.get(v); }
  edges() { return [...this.e.values()].map((x) => x[0]); } edge(e) { return this.e.get(e.v + "|" + e.w)[1]; }
  graph() { return this.n.size ? { width: size[0], height: size[1] } : { width: -Infinity, height: -Infinity }; }
}
let graph;
const dagre = { graphlib: { Graph }, layout: (g) => { graph = g; made = {}; } };
const url = new URL(address, "https://modernmath.com/depgraph/topology/");
const location = { pathname: url.pathname, search: url.search, hash: url.hash };
const history = { replaceState(_, __, to) { location.hash = to.startsWith("#") ? to : ""; } };
const window = { addEventListener() {}, matchMedia: () => ({ addEventListener() {} }) };
const getComputedStyle = () => ({ getPropertyValue: () => "#000" });
const text = (e) => e.textContent + e.childNodes.map(text).join("|");
const seen = [];
const report = () => seen.push({
  nodes: graph.nodes().sort(), edges: graph.edges().map((e) => [e.v, e.w]).sort(),
  text: Object.fromEntries(Object.entries(made).map(([id, e]) => [id, text(e)])),
  path: byId("crumbs").childNodes.map((e) => e.textContent).filter((t) => t !== "›"),
  tree: byId("tree").href, full: byId("full").href, body: [...document.body.classList.set].sort(),
  moved: byId("root").attrs.transform, part: !byId("more").hidden, touch: byId("g").style.touchAction,
  place: Object.fromEntries(graph.nodes().map((id) => [id, graph.node(id).x])) });
new Function("document", "dagre", "location", "history", "window", "getComputedStyle",
  script.replace("%%DATA%%", () => JSON.stringify(data)) + `
  ;(${(function (steps, report, byId, box) {
    report();
    for (const [what, which] of steps) {
      if (what === "click") box(which).on.click();
      if (what === "path") byId("crumbs").childNodes.find((e) => e.textContent === which).onclick();
      if (what === "press") byId(which).onclick();
      if (what === "drag") {   // from a box, by so many pixels; the click that follows reaches the box if nothing stops it
        const [id, dx, dy, buttons = 1, pointerType = "mouse"] = which, on = byId("g").on;
        let stopped = false;
        on.pointerdown({ pointerId: 1, clientX: 100, clientY: 100, target: box(id) });
        on.pointermove({ pointerId: 1, clientX: 100 + dx, clientY: 100 + dy, buttons, pointerType });
        on.pointerup({ pointerId: 1 });
        on.click({ stopPropagation() { stopped = true; } });
        if (!stopped) box(id).on.click();
      }
      if (what === "tick") { byId(which).checked = true; byId(which).on.change(); }
      report();
    }
  }).toString()})(...arguments[6])`)(document, dagre, location, history, window, getComputedStyle,
  [steps, report, byId, (id) => made[id]]);
console.log(JSON.stringify(seen));
"""


def statement(label, entry, kind="theorem", ext=()):
    return dict(id=label, kind=kind, num=f"54A05.{entry}", title="", entry=entry, flag="published", main=False,
                tag="", href="", src="", ext=[dict(label=x, area=x, kind="s", num="", title="", what="", href="")
                                              for x in ext])


def area(nodes, edges, pages=5):
    return dict(area="General topology", code="54-XX", slug="topology", commit="0", intro="", vault="", vaultAll="",
                entries=[dict(n=n, page=f"54A05.{n}", stem=f"54/{n}", title=f"Title {n}", href="", src="")
                         for n in range(1, pages + 1)],
                nodes=nodes, edges=edges, reduced=edges, entryEdges=[], entryEdgesAll=0)


# Page 1 rests on pages 2 and 3 and on two other areas; pages 4 and 5 use it.
AREA = area([statement("thm:a", 1, ext=["Algebra"]), statement("thm:b", 1, ext=["Algebra", "Logic"]),
             statement("def:c", 1, "definition"), statement("thm:two", 2), statement("thm:three", 3),
             statement("thm:four", 4), statement("thm:five", 5)],
            [["thm:a", "thm:b", "s"], ["thm:two", "thm:a", "p"], ["thm:two", "thm:b", "s"], ["thm:three", "thm:b", "s"],
             ["def:c", "thm:a", "s"], ["thm:b", "thm:four", "s"], ["thm:a", "thm:five", "p"]])


@unittest.skipUnless(shutil.which("node"), "needs Node")
class PageGraphTest(unittest.TestCase):
    def views(self, data, address, *steps, frame=(800, 476), size=(400, 300)):
        run = subprocess.run(["node", "-e", DRIVER], text=True, encoding="utf-8", capture_output=True,
                             input=json.dumps([TEMPLATE.read_text(encoding="utf-8"), data, address, steps, frame, size]))
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_in_its_page_the_graph_shows_what_the_page_rests_on(self):
        view, = self.views(AREA, "?embed#entry=54/1")
        self.assertEqual(view["nodes"], ["AAlgebra", "ALogic", "P", "thm:a", "thm:b"])
        self.assertEqual(view["edges"], [["AAlgebra", "thm:a"], ["AAlgebra", "thm:b"], ["ALogic", "thm:b"],
                                         ["P", "thm:a"], ["P", "thm:b"], ["thm:a", "thm:b"]])
        self.assertIn("2 other pages of this area", view["text"]["P"])
        self.assertIn("Page 54A05.2, Title 2\nPage 54A05.3, Title 3", view["text"]["P"])

    def test_the_box_of_the_other_pages_opens_into_them_and_closes(self):
        _, opened, closed = self.views(AREA, "?embed#entry=54/1", ["click", "P"], ["path", "Page 54A05.1"])
        self.assertEqual(opened["nodes"], ["AAlgebra", "ALogic", "E2", "E3", "thm:a", "thm:b"])
        self.assertIn(["E3", "thm:b"], opened["edges"])
        self.assertNotIn(["E3", "thm:a"], opened["edges"])
        self.assertEqual(opened["path"], ["Overview", "Page 54A05.1", "with each page it uses"])
        self.assertIn("P", closed["nodes"])
        self.assertEqual(closed["path"], ["Overview", "Page 54A05.1"])

    def test_one_other_page_has_its_own_box(self):
        data = area(AREA["nodes"], [e for e in AREA["edges"] if e[0] != "thm:three"])
        view, = self.views(data, "?embed#entry=54/1")
        self.assertIn("E2", view["nodes"])
        self.assertNotIn("P", view["nodes"])

    def test_the_full_graph_keeps_every_page(self):
        view, = self.views(AREA, "#entry=54/1")
        self.assertEqual(view["nodes"], ["AAlgebra", "ALogic", "E2", "E3", "U4", "U5", "thm:a", "thm:b"])

    def test_a_statement_links_to_its_full_proof_tree(self):
        page, focus = self.views(AREA, "?embed#entry=54/1", ["click", "thm:b"])
        self.assertEqual(page["body"], ["embed"])
        self.assertEqual(focus["body"], ["embed", "focus"])
        self.assertEqual(focus["tree"], "../../proof-tree/#tree=thm%3Ab")
        self.assertEqual(focus["full"], "/depgraph/topology/#s=thm:b")

    def test_a_page_without_results_is_not_empty(self):
        nodes = [statement("def:x", 1, "definition"), statement("rem:x", 1, "remark"), statement("ex:y", 2, "example")]
        for address in ("?embed#entry=54/1", "#entry=54/1"):
            plain, ticked = self.views(area(nodes, []), address, ["tick", "rems"])
            self.assertEqual(plain["nodes"], ["def:x"])
            self.assertEqual(ticked["nodes"], ["def:x", "rem:x"])
        view, = self.views(area(nodes, []), "?embed#entry=54/2")
        self.assertEqual(view["nodes"], ["ex:y"])

    def test_a_page_without_statements_is_placed_in_its_frame(self):
        view, = self.views(area([], []), "?embed#entry=54/1")
        self.assertEqual(view["nodes"], [])
        self.assertNotRegex(view["moved"], "NaN|Infinity")

    def scale(self, view):
        x, y, k = map(float, re.fullmatch(r"translate\((.*),(.*)\) scale\((.*)\)", view["moved"]).groups())
        return x, y, k

    def test_on_a_phone_the_graph_opens_where_it_can_be_read(self):
        nodes = [dict(n, main=n["id"] == "thm:b") for n in AREA["nodes"]]
        opened, whole = self.views(area(nodes, AREA["edges"]), "?embed#entry=54/1", ["press", "fit"],
                                   frame=PHONE, size=(3000, 500))
        x, y, k = self.scale(opened)
        self.assertEqual(k, 0.75)   # labels of 9 pixels
        middle = x + opened["place"]["thm:b"] * k   # the main result, or the edge of the graph
        self.assertTrue(0 < middle <= PHONE[0] / 2, middle)
        self.assertTrue(x <= 0 and x + 3000 * k >= PHONE[0] and y <= 0 and y + 500 * k >= PHONE[1])
        self.assertTrue(opened["part"])
        self.assertLess(self.scale(whole)[2], 0.2)
        self.assertFalse(whole["part"])

    def test_a_graph_that_can_be_read_opens_whole(self):
        for frame, size in ((PHONE, (500, 300)), ((800, 476), (1400, 300))):
            view, = self.views(AREA, "?embed#entry=54/1", frame=frame, size=size)
            self.assertFalse(view["part"])
            self.assertLess(self.scale(view)[2] * size[0], frame[0])

    def test_the_full_graph_opens_whole(self):
        view, = self.views(AREA, "#entry=54/1", frame=PHONE, size=(3000, 500))
        self.assertLess(self.scale(view)[2], 0.2)
        self.assertFalse(view["part"])

    def test_dragging_moves_the_graph_and_opens_no_box(self):
        start, moved, tapped = self.views(AREA, "?embed#entry=54/1", ["drag", ["thm:b", -40, 9]],
                                          ["drag", ["thm:b", 2, 2]], frame=PHONE, size=(3000, 500))
        self.assertEqual(self.scale(moved), (self.scale(start)[0] - 40, self.scale(start)[1] + 9, 0.75))
        self.assertEqual(moved["path"], ["Overview", "Page 54A05.1"])
        self.assertEqual(tapped["path"], ["Overview", "Page 54A05.1", "Thm 54A05.1"])

    def test_a_pointer_released_outside_the_frame_does_not_drag(self):
        start, after = self.views(AREA, "?embed#entry=54/1", ["drag", ["P", -40, 0, 0]], frame=PHONE, size=(3000, 500))
        self.assertIn("E2", after["nodes"])   # the press is a click on P, which opens it
        self.assertNotIn("E2", start["nodes"])

    def test_a_finger_scrolls_the_page_where_the_graph_is_not_higher_than_its_frame(self):
        swipe = ["drag", ["thm:b", -40, -30, 1, "touch"]]
        low, low_moved = self.views(AREA, "?embed#entry=54/1", swipe, frame=PHONE, size=(3000, 300))
        high, high_moved = self.views(AREA, "?embed#entry=54/1", swipe, frame=PHONE, size=(3000, 500))
        self.assertEqual(self.scale(low_moved)[1], self.scale(low)[1])
        self.assertEqual(self.scale(high_moved)[1], self.scale(high)[1] - 30)
        self.assertEqual(low["touch"], "pan-y pinch-zoom")
        self.assertEqual(high["touch"], "pinch-zoom")

    def test_definitions_stay_hidden_beside_results(self):
        plain, ticked = self.views(AREA, "?embed#entry=54/1", ["tick", "defs"])
        self.assertNotIn("def:c", plain["nodes"])
        self.assertIn(["def:c", "thm:a"], ticked["edges"])


if __name__ == "__main__":
    unittest.main()
