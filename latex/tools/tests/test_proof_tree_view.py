"""Tests of what the interactive proof tree at /proof-tree/ draws (proof_tree_page.py): with
"Cited results" off and the three other boxes ticked, every statement of the encyclopaedia and
every dependency declared with \\uses, and nothing else. The data are written as in the build, and
the function of the page that chooses what is drawn runs in Node.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import proof_tree_page  # noqa: E402
import site_map  # noqa: E402

COMPLETE = dict({"def": True}, aside=True, ext=False, all=True, focus=None)
RUN = """
const {D, views, code} = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const run = new Function('D', 'S', code + '; return graph()');
console.log(JSON.stringify(views.map(S => {
  const {V, E} = run(D, S);
  return {nodes: V.map(n => n.id), edges: E.map(e => [e.s, e.t, e.via, !!e.hid])};
})));
"""


def chooser():
    """The part of the script of the page that chooses the statements and the arrows."""
    script = proof_tree_page.VIEWER
    index = re.search(r"^const N=new Map.*$", script, re.M).group(0)
    links = re.search(r"^const users=\{\},deps=\{\};.*$", script, re.M).group(0)
    return "\n".join([index, links, script[script.index("function visibleBase("):script.index("function layout(")]])


def draw(data, *views):
    done = subprocess.run(["node", "-e", RUN], input=json.dumps(dict(D=data, views=views, code=chooser())),
                          capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise AssertionError(done.stderr)
    return json.loads(done.stdout)


def data_of(statements, deps, cites=None):
    """graph.json for these statements (label -> kind) and dependencies, as postprocess.py has it written."""
    items = {label: dict(tag="0000", page="p.html", kind=site_map.KIND_NAME[kind], num="1", title="")
             for label, kind in statements.items()}
    with tempfile.TemporaryDirectory() as tmp:
        proof_tree_page.write(Path(tmp) / "index.html", items, {l: d["statement"] for l, d in deps.items()},
                              {l: d["proof"] for l, d in deps.items()}, cites or {}, {"K": ("bib.html#K", "1")},
                              {"p.html": BeautifulSoup("", "html.parser")}, {}, Path(tmp), {})
        return json.loads((Path(tmp) / "graph.json").read_text(encoding="utf-8"))


@unittest.skipUnless(shutil.which("node"), "needs Node")
class ViewTest(unittest.TestCase):
    def test_a_hidden_definition_joins_its_neighbours_until_it_is_shown(self):
        data = data_of({"a": "theorem", "d": "definition", "b": "theorem", "alone": "remark"},
                       {"d": dict(statement=["a"], proof=[]), "b": dict(statement=["d"], proof=["a"])},
                       {"b": [("K", "Theorem 2")]})
        part, whole = draw(data, {**COMPLETE, "def": False, "aside": False}, COMPLETE)
        self.assertEqual((sorted(part["nodes"]), [e[:2] for e in part["edges"]]), (["a", "b"], [["a", "b"]]))
        self.assertEqual(sorted(whole["nodes"]), ["a", "alone", "b", "d"])
        self.assertEqual(sorted(whole["edges"]), [["a", "b", "proof", False], ["a", "d", "statement", False],
                                                  ["d", "b", "statement", False]])

    def test_the_whole_encyclopaedia(self):
        src = site_map.read(ROOT / "latex")
        statements = {s["label"]: s["kind"] for s in src["statements"]}
        declared = sorted([u, v, via, False] for v, d in src["deps"].items() if v in statements
                          for via in ("statement", "proof") for u in d[via] if u in statements and u != v)
        whole, = draw(data_of(statements, src["deps"]), COMPLETE)
        # All the statements, and not only the ends of the arrows: some have no dependency.
        self.assertGreater(len(statements), len({x for e in declared for x in e[:2]}))
        self.assertEqual(sorted(whole["nodes"]), sorted(statements))
        self.assertEqual(sorted(whole["edges"]), declared)


if __name__ == "__main__":
    unittest.main()
