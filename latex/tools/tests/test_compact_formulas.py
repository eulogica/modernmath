"""Tests of the plugin that keeps the memory of mystmd in bounds (myst/tools/compact-formulas.mjs).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import json
import subprocess
import unittest
from pathlib import Path

import yaml

MYST = Path(__file__).resolve().parents[3] / "myst"
PLUGIN = MYST / "tools" / "compact-formulas.mjs"
# `run` is the transform of the plugin, as mystmd calls it on the tree of a page.
START = f"""
const {{ default: plugin }} = await import({json.dumps(PLUGIN.as_uri())});
const [transform] = plugin.transforms;
const run = transform.plugin();
"""


def node(script):
    """What a script prints as JSON."""
    done = subprocess.run(["node", "--expose-gc", "--input-type=module", "-e", START + script],
                          capture_output=True, encoding="utf-8")
    if done.returncode:
        raise AssertionError(done.stderr)
    return json.loads(done.stdout)


class CompactFormulasTest(unittest.TestCase):
    def test_the_build_loads_the_plugin_after_the_formulas_are_rendered(self):
        # mystmd goes on without a plugin that it does not find.
        plugins = yaml.safe_load((MYST / "myst.yml").read_text(encoding="utf-8"))["project"]["plugins"]
        self.assertIn(PLUGIN, [MYST / path for path in plugins])
        self.assertEqual(node("console.log(JSON.stringify(transform.stage))"), "document")

    def test_a_page_does_not_change(self):
        formula = {"type": "inlineMath", "value": "x∈𝕊", "html": '<span class="katex">x∈𝕊 &lt; é</span>'}
        page = {"type": "root", "children": [
            {"type": "paragraph", "children": [formula, {"type": "text", "value": "and"}, formula]},
            {"type": "math", "value": r"\bad", "error": True, "message": "not rendered"},
            {"type": "html", "value": "<b>x</b>", "html": "<b>x</b>"},
            {"type": "proof", "children": [{"type": "math", "value": "y", "html": "<span>y</span>", "key": "k"}]}]}
        self.assertEqual(node(f"const page = {json.dumps(page)}; run(page); console.log(JSON.stringify(page));"), page)

    def memory(self, count, html):
        """The memory of a page of so many formulas, before the plugin and after it. `html` makes
        the HTML of formula i."""
        return node(f"""
            const used = () => {{ gc(); gc(); return process.memoryUsage().heapUsed; }};
            const html = {html};
            const start = used();
            const page = globalThis.page = {{ type: 'root', children: [] }};  // in use to the end
            for (let i = 0; i < {count}; i++) page.children.push({{ type: 'inlineMath', html: html(i) }});
            const before = used() - start;
            run(page);
            console.log(JSON.stringify([before, used() - start]));""")

    def test_a_formula_made_of_many_pieces_is_kept_in_one(self):
        # All different, and joined from short strings, as KaTeX does.
        before, after = self.memory(2000, """(i) => {
            let text = '';
            for (let j = 0; j < 500; j++) text += '<i>' + (i * 500 + j) + '</i>';
            return text; }""")
        self.assertLess(after, before / 3)

    def test_a_formula_that_comes_again_is_kept_once(self):
        # Each formula 10 times, in one piece already.
        before, after = self.memory(4000, """(i) => Buffer.from(((i % 400) + '<i>x</i>').repeat(500)).toString()""")
        self.assertLess(after, before / 3)


if __name__ == "__main__":
    unittest.main()
