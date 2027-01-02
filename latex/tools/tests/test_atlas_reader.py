"""Check the Atlas builder and its browser-side selection and layout functions.

    python3 -m unittest discover -s latex/tools/tests -p test_atlas_reader.py
"""

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))
import atlas  # noqa: E402


def fixture():
    """The root uses a certified statement, a remark and a lemma. There is a cycle."""
    files = ["03-mathematical-logic/52-ordinals", "05-combinatorics/11-example"]
    entries = [dict(file=f, title="Page", page=n) for f, n in zip(files, ("03E10.1", "05A05.1"))]
    statements = [dict(label="thm:" + c, title=c, num=str(i), file=files[int(i > 0)],
                       kind="remark" if c == "c" else "theorem") for i, c in enumerate("abcdefg")]
    deps = {"thm:a": dict(statement=["thm:b", "thm:c"], proof=["thm:d"]),
            "thm:b": dict(statement=["thm:e"], proof=[]),
            "thm:c": dict(statement=["thm:f"], proof=[]),
            "thm:f": dict(statement=["thm:c"], proof=[]),
            "thm:g": dict(statement=[], proof=["thm:a"])}
    proofs = [dict(target="thm:a", uses=["thm:d"]), dict(target="thm:a", uses=["thm:b"])]
    src = dict(entries=entries, statements=statements, deps=deps, proofs=proofs)
    with patch.object(atlas.formal, "sources", return_value={}), patch.object(atlas.formal, "data", return_value={}):
        return atlas.build(src, {}, {}, certs={"thm:b": ("full", True), "thm:f": ("part", False)},
                           codes={files[0]: ("03E10", []), files[1]: ("05A05", ["03E10"])},
                           titles={}, tags={"thm:a": "A001"})


class AtlasReader(unittest.TestCase):
    def test_review_and_scope_are_both_required_for_full_credit(self):
        cases = {"a": dict(current=True, counts=True, reviewed=True),
                 "b": dict(current=True, counts=False, reviewed=False),
                 "c": dict(current=True, counts=False, reviewed=True),
                 "d": dict(current=False, counts=False, reviewed=True)}
        with patch.object(atlas.formal, "read_certificates", return_value=cases):
            self.assertEqual(atlas.read_certificates(), {"a": ("full", True),
                                                        "b": ("part", False),
                                                        "c": ("part", True)})

    def test_roles_keep_overlapping_uses_and_work_counts_once(self):
        rows = fixture()["statements"]
        self.assertEqual(rows[0]["u"], [1, 2, 3])
        self.assertEqual(rows[0]["roles"], "BSP")
        self.assertEqual(rows[0]["w"], 2.5)
        self.assertEqual(rows[1]["cert"], ["full", True])
        for row in rows:
            self.assertEqual(len(row["u"]), len(row["roles"]))

    @unittest.skipUnless(shutil.which("node"), "Node runs the Atlas reader")
    def test_reader(self):
        markup = (TOOLS / "atlas.html").read_text(encoding="utf-8")
        script = markup.split("<script>")[-1].split("</script>")[0].replace("%%DATA%%", json.dumps(fixture()))
        subprocess.run(["node", "--check"], input=script, text=True, check=True)

        def section(a, b):
            start = script.index(a)
            return script[start:script.index(b, start)]

        # Use the actual template functions with a URL and two form controls.
        source = (section("const DATA =", "const $ =") + section("function linkGroups(", "function coveringNames(") + section("function go(", "const P =")
                  + section("function labelSpace(", "function layoutLabels("))
        subprocess.run(["node"], input=source + CHECKS, text=True, check=True)


CHECKS = r"""
const assert = require("node:assert/strict");
const location = new URL("https://example.org/atlas/");
const $ = id => id === "closure" ? {value: "all"} : {checked: false};
const read = hash => fromHash(new URLSearchParams(hash));
assert.deepEqual(linkGroups({lean: [1,2,3], leanGroups: [2,1]}), [[1,2],[3]]);
assert.deepEqual(linkGroups({lean: [1,2]}), [[1],[2]]);
const root = read("tag=a001");
assert.deepEqual(root, {view: "statement", i: 0});
assert.deepEqual(read("s=thm:a"), root);
assert.deepEqual(read("entry=03E10.1"), read("entry=03-mathematical-logic/52-ordinals"));
assert.deepEqual(read("area=03-XX"), {view:"area", i:0});
assert.deepEqual(read("sun"), {view:"sun"});
go("s=thm:a");
assert.equal(location.hash, "#tag=A001&scope=all&remarks=0");
const ids = (state, mode, remarks = true) => [...selection(state, mode, remarks).on].sort();
assert.deepEqual(ids(root, "direct"), [0, 1, 2, 3, 6]);
assert.deepEqual(ids(root, "all"), [0, 1, 2, 3, 4, 5]);
assert.deepEqual(ids(root, "all", false), [0, 1, 3, 4, 5]);
assert.deepEqual(ids(root, "work"), [0, 3, 5]);
assert.deepEqual(ids(read("s=thm:b"), "all"), [1, 4]);
assert.deepEqual(ids(read("s=thm:b"), "work"), [1]);
assert.deepEqual(ids(read("s=thm:c"), "direct", false), [0, 2, 5]);
assert.deepEqual(ids(read("entry=03E10.1"), "all"), ids(root, "all"));
assert.deepEqual(ids(read("area=03-XX"), "work"), ids(root, "work"));
assert.deepEqual([...selection(read("msc=03E10"), "direct", true).secondary], [1]);
assert.deepEqual(selection(root, "work", true).links, [[3, 0, "down"]]);
assert.equal(roleOf(1, 0), "B");
for (const [w, h] of [[320, 290], [1320, 530]]) {
  const take = labelSpace(w, h, [w - 120, h - 48, w, h]);
  assert.equal(take(w / 2, 20, "middle", 110, 24), true);
  assert.equal(take(w / 2 + 50, 35, "start", 70, 24), false);
  assert.equal(take(w - 10, 20, "start", 50, 24), false);
  assert.equal(take(w - 10, 20, "end", 50, 24), true);
  assert.equal(take(w - 10, h - 15, "end", 50, 24), false);
}
"""
