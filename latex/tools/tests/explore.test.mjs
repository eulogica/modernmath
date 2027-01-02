import test from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";
const { graphIndex } = createRequire(import.meta.url)("../explore.js");

function graph(nodes, edges, proofs = [], extra = {}) {
  return graphIndex({
    format: 2,
    nodes: Object.fromEntries(nodes.map((t) => [t, { page: 0 }])),
    proofs,
    edges,
    ...extra,
  });
}
function proof(target, index, route, page = 0, line = 8) {
  return { target, index, route, page, line, title: "Proof" };
}
const g = graph(
  ["A", "B", "C", "D", "E"],
  [
    ["A", "B", ["P1"]],
    ["A", "C", ["S"]],
    ["B", "D", ["P1"]],
    ["C", "D", ["P2"]],
    ["A", "D", ["S", "P1"]],
    ["D", "E", ["S"]],
  ],
  [proof("B", 1, 1), proof("D", 1, 1), proof("D", 2, 2, 1, 42)],
);

test("shortest and alternative paths obey direction and roles", () => {
  assert.equal(g.path("A", "D").length, 1);
  assert.equal(g.path("A", "D", "all", true).length, 2);
  assert.equal(g.path("A", "D", "S", true), null);
  assert.equal(g.path("D", "A"), null);
  assert.equal(g.path("missing", "D"), null);
  assert.deepEqual(g.path("D", "D"), []);
  assert.deepEqual(
    [...g.reach("A", true)],
    [
      ["B", 1],
      ["C", 1],
      ["D", 1],
      ["E", 2],
    ],
  );
});
test("a route keeps all statement inputs and the right proof location", () => {
  assert.deepEqual([...g.reach("D", false, "R2").keys()], ["C", "A"]);
  assert.equal(g.evidence.get("D/P2").line, 42);
  assert.equal(g.path("B", "D", "R2"), null);
  assert.ok(g.path("B", "D", "R1"));
  assert.equal(g.includes("D", "P1", "R2", "D"), false);
  assert.equal(g.includes("D", "S", "R2", "D"), true);
  assert.equal(g.selection("D", "R3"), "all");
});
test("the two parts of H0CH are jointly required even on an old component URL", () => {
  const h = graph(
    ["H0CR", "H0CS", "H0B6", "H0CH"],
    [
      ["H0CR", "H0CH", ["P1"]],
      ["H0CS", "H0CH", ["P1"]],
      ["H0B6", "H0CH", ["P2"]],
    ],
    [proof("H0CH", 1, 1, 0, 2524), proof("H0CH", 2, 1, 0, 2539)],
  );
  assert.equal(h.routes.get("H0CH").size, 1);
  assert.deepEqual(
    h.routes
      .get("H0CH")
      .get(1)
      .map((p) => p.line),
    [2524, 2539],
  );
  for (const role of ["all", "P1", "P2", "R1", "R2"]) {
    assert.equal(h.selection("H0CH", role), "all");
    assert.deepEqual([...h.reach("H0CH", false, role).keys()], ["H0CR", "H0CS", "H0B6"]);
    assert.ok(h.path("H0B6", "H0CH", role));
  }
});
test("a multi-part route includes every part, preserves its own premises and never hides impact", () => {
  const h = graph(
    ["A", "B", "C", "D", "E", "F", "G"],
    [
      ["A", "B", ["P1"]],
      ["C", "B", ["P2"]],
      ["B", "D", ["P1"]],
      ["E", "D", ["P2"]],
      ["F", "D", ["P3"]],
      ["G", "D", ["S"]],
    ],
    [proof("B", 1, 1), proof("B", 2, 2), proof("D", 1, 1), proof("D", 2, 1), proof("D", 3, 2)],
  );
  assert.deepEqual([...h.reach("D", false, "R1").keys()], ["B", "E", "G", "A", "C"]);
  assert.deepEqual([...h.reach("D", false, "R2").keys()], ["F", "G"]);
  assert.equal(h.reach("D", false).size, 6);
  assert.deepEqual(
    [...h.reach("C", true)],
    [
      ["B", 1],
      ["D", 2],
    ],
  );
  assert.deepEqual([...h.reach("F", true)], [["D", 1]]);
  assert.equal(h.path("E", "D", "R2"), null);
  assert.equal(h.path("C", "D", "R1").length, 2);
});
test("unknown proof metadata cannot be treated as an alternative", () => {
  assert.throws(() => graph(["A", "B"], [["A", "B", ["P1"]]]), /Missing proof/);
  assert.throws(() => graph(["A"], [], [proof("A", 1, 0)]), /Invalid proof/);
  assert.throws(() => graph(["A"], [], [proof("A", 1, 1), proof("A", 1, 2)]), /Invalid proof/);
});
test("citations and formal links never enter the mathematical graph", () => {
  const h = graph(["A", "B"], [], [], {
    externalResults: [{ target: "A", index: 0, key: "B", locator: "Theorem 2" }],
    formalLinks: [{ target: "A", source: "example", index: 1, decls: ["B", "C"], match: "part" }],
  });
  assert.equal(h.external.get("A")[0].locator, "Theorem 2");
  assert.equal(h.formal.get("A")[0].match, "part");
  assert.equal(h.reach("A", false).size, 0);
  assert.equal(h.reach("B", true).size, 0);
  assert.equal(h.path("B", "A"), null);
});
test("known branches stop while shared prerequisites stay visible", () => {
  const shared = graph(
    ["A", "B", "C", "D"],
    [
      ["A", "B", ["S"]],
      ["A", "C", ["S"]],
      ["B", "D", ["S"]],
      ["C", "D", ["S"]],
    ],
  );
  assert.ok(shared.reach("D", false, "all", new Set(["B"])).has("A"));
  assert.ok(!shared.reach("D", false, "all", new Set(["B", "C"])).has("A"));
  assert.ok(!shared.reach("D", false).has("D"));
});
