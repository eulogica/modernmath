// Tests of latex/tools/search.js on the whole of ModernMath: the text of the statements is
// used only with the index of its own build, whatever the server or the browser's cache
// answer, and the search finds and ranks as before.
//
//   node --test latex/tools/tests/
//
// search.py writes the site's search into a temporary folder; search.js runs in a context
// of its own, with a fetch that each test answers as it likes (a deployment, a stale copy,
// an error).
import { test, before } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

const TOOLS = join(dirname(fileURLToPath(import.meta.url)), "..");
const JS = readFileSync(join(TOOLS, "search.js"), "utf8");
let INDEX, TEXT, FILE;

before(() => {
  const site = mkdtempSync(join(tmpdir(), "mm-search-"));
  execFileSync("python3", [join(TOOLS, "search.py"), site], { stdio: "ignore" });
  INDEX = JSON.parse(readFileSync(join(site, "search", "index-v2.json"), "utf8"));
  FILE = INDEX.text.file;
  TEXT = JSON.parse(readFileSync(join(site, "search", FILE), "utf8"));
});

const clone = (x) => structuredClone(x);
function response(status, body) {
  return { ok: status >= 200 && status < 300, status,
    json: async () => (typeof body === "string" ? JSON.parse(body) : clone(body)) };
}

/* A fresh search.js; files: name -> body, status number, Error (network failure) or
   function(name, init, n) returning one of these. requests: what was asked. */
function boot(files) {
  const requests = [];
  const fetch = async (url, init) => {
    const name = new URL(url).pathname.replace(/^\/search\//, "");
    requests.push({ name, cache: init && init.cache });
    let a = files[name];
    if (typeof a === "function") a = a(name, init, requests.filter((r) => r.name === name).length);
    if (a instanceof Error) throw a;
    if (a === undefined) return response(404, "");
    if (typeof a === "number") return response(a, "");
    return response(200, a);
  };
  const document = { currentScript: { src: "https://mm.test/search/search.js" }, readyState: "complete",
    addEventListener() {}, querySelectorAll: () => [], head: { appendChild() {} }, body: { appendChild() {} } };
  const window = { addEventListener() {}, document };
  const ctx = vm.createContext({ window, document, location: { href: "https://mm.test/search/" }, fetch, URL, console });
  vm.runInContext(JS, ctx);
  return { S: window.MMSearch, requests };
}

/* Another build: the index and the text with the statement at position k removed. */
function without(k) {
  const d = clone(INDEX), t = clone(TEXT);
  d.statements.splice(k, 1);
  t.labels.splice(k, 1);
  t.statements.splice(k, 1);
  t.proofs = t.proofs.filter(([i]) => i !== k).map(([i, x]) => [i - (i > k), x]);
  t.id = "f".repeat(48) + t.id.slice(48);
  d.text = { file: `text-${t.id.slice(0, 16)}.json`, id: t.id, statements: t.statements.length, proofs: t.proofs.length };
  return { index: d, text: t };
}

const deployed = (index, text) => ({ "index-v2.json": index, [index.text.file]: text });
const statement = (S, label) => S.find(label).find((r) => r.id === label);
/* A statement as readers name it now, as "Theorem 5.2": a new entry changes the numbers after it. */
const numbered = (id) => {
  const [, kind, number] = INDEX.statements.find((s) => s[0] === id);
  return `${kind[0].toUpperCase()}${kind.slice(1)} ${number}`;
};

/* Which statement each proof text was given to, against the labels the text names. */
function attribution(S) {
  const bad = [];
  const owner = new Map();
  for (const [i, x] of TEXT.proofs) (owner.get(x) || owner.set(x, new Set()).get(x)).add(TEXT.labels[i]);
  for (const r of S.find("a").concat(S.find("the")).filter((r) => r.type === "s" && r.pt))
    for (const x of r.pt) if (!owner.get(x) || !owner.get(x).has(r.id)) bad.push(r.id);
  return bad;
}

test("matching index and text: every text goes to the statement with its label", async () => {
  const { S, requests } = boot(deployed(INDEX, TEXT));
  await S.load();
  assert.equal(S.status().text, "none");
  assert.deepEqual(requests.map((r) => r.name), ["index-v2.json"]);
  await S.loadText();
  assert.equal(S.status().text, "ready");
  assert.equal(S.status().id, TEXT.id);
  const recs = new Map();
  for (const q of ["a", "the", "is", "of"]) for (const r of S.find(q)) if (r.type === "s") recs.set(r.id, r);
  let checked = 0;
  TEXT.labels.forEach((label, i) => {
    const r = recs.get(label);
    if (r) { assert.equal(r.st, TEXT.statements[i]); checked++; }
  });
  assert.ok(checked > 1000, `only ${checked} statements seen`);
  assert.deepEqual(attribution(S), []);
});

test("exact pointclasses: the proof of thm:cc-polish-subgroup-classification is its own, and opens it", async () => {
  const { S } = boot(deployed(INDEX, TEXT));
  await S.loadText();
  const all = S.find("exact pointclasses");
  const r = all.find((x) => x.id === "thm:cc-polish-subgroup-classification");
  assert.ok(r, "thm:cc-polish-subgroup-classification is found");
  assert.equal(r.via, "proof");
  const html = S.html(r, { query: "exact pointclasses" });
  assert.match(html, /In its proof:/);
  assert.match(html, /Translate between indices and their <mark>exact<\/mark> pointclasses/);
  assert.match(S.links(r)[0][2], /#thm-cc-polish-subgroup-classification$/);
  const wrong = all.find((x) => x.id === "def:map-relations");
  if (wrong) assert.notEqual(wrong.via, "proof");
});

test("stale index with the new text under its name: refused, nothing attached", async () => {
  const old = without(263);
  // The server answers the old index's text file with the text of the current build.
  const { S } = boot({ "index-v2.json": (n, init) => (init && init.cache === "no-cache" ? old.index : old.index),
    [old.index.text.file]: TEXT });
  await assert.rejects(S.loadText(), /not used/);
  assert.equal(S.status().text, "failed");
  assert.ok(S.find("exact pointclasses").every((r) => !r.via));
});

test("new index with a stale text under its name: refused", async () => {
  const old = without(263);
  const { S } = boot({ "index-v2.json": INDEX, [FILE]: old.text });
  await assert.rejects(S.loadText(), /not used/);
  assert.ok(S.find("exact pointclasses").every((r) => !r.via));
});

test("a page whose index is older than the site reads the new index and its text", async () => {
  const old = without(263);
  let deployedNow = false;
  const { S, requests } = boot({
    "index-v2.json": () => (deployedNow ? INDEX : old.index),
    [old.index.text.file]: () => (deployedNow ? 404 : old.text),
    [FILE]: () => (deployedNow ? TEXT : 404),
  });
  await S.load();
  const before = S.find(numbered("thm:cc-polish-subgroup-classification"))[0];
  assert.equal(before.id, "thm:cc-polish-subgroup-classification");
  deployedNow = true;                  // a deployment while the page is open
  await S.loadText();
  assert.equal(S.status().id, TEXT.id);
  assert.equal(S.data(), (await S.load()));
  assert.deepEqual(requests.filter((r) => r.name === "index-v2.json").map((r) => r.cache), [undefined, "no-cache"]);
  const r = S.find("exact pointclasses").find((x) => x.id === "thm:cc-polish-subgroup-classification");
  assert.equal(r.via, "proof");
  // A result shown before the deployment still links to its own statement, though the
  // statement has another position in the new index.
  assert.notEqual(INDEX.statements[before.i][0], "thm:cc-polish-subgroup-classification");
  assert.match(S.links(before)[0][2], /#thm-cc-polish-subgroup-classification$/);
  assert.deepEqual(attribution(S), []);
});

test("a page left open across two deployments recovers to the latest, not the one between", async () => {
  const a = without(10), b = without(20);
  let now = a;
  const { S } = boot({
    "index-v2.json": () => now.index,
    [a.index.text.file]: () => (now === a ? a.text : 404),
    [b.index.text.file]: () => (now === b ? b.text : 404),
    [FILE]: () => (now.index === INDEX ? TEXT : 404),
  });
  await S.load();
  now = b;                             // a first deployment, unseen by the page
  now = { index: INDEX, text: TEXT };  // a second one
  await S.loadText();
  assert.equal(S.status().id, TEXT.id);
  assert.deepEqual(attribution(S), []);
});

test("404 with no newer index: the index alone, then a retry", async () => {
  let n = 0;
  const { S, requests } = boot({ "index-v2.json": INDEX, [FILE]: () => (++n === 1 ? 404 : TEXT) });
  await assert.rejects(S.loadText(), /404/);
  assert.equal(S.status().text, "failed");
  assert.deepEqual(requests.map((r) => [r.name, r.cache]), [["index-v2.json", undefined], [FILE, undefined], ["index-v2.json", "no-cache"]]);
  assert.ok(S.find("1041").length);
  await S.loadText();
  assert.equal(S.status().text, "ready");
});

for (const [what, answer] of [["HTTP 503", () => 503], ["a network failure", () => new TypeError("Failed to fetch")]]) {
  test(`${what}: the index alone, no second reading of the index, and a retry that works`, async () => {
    let n = 0;
    const { S, requests } = boot({ "index-v2.json": INDEX, [FILE]: () => (++n === 1 ? answer() : TEXT) });
    await assert.rejects(S.loadText());
    assert.equal(S.status().text, "failed");
    assert.equal(requests.filter((r) => r.name === "index-v2.json").length, 1);
    assert.equal(S.find("1041")[0].id, "thm:cc-polish-subgroup-classification");
    await S.loadText();
    assert.equal(S.status().text, "ready");
  });
}

test("malformed JSON: refused, then a retry that works", async () => {
  let n = 0;
  const { S } = boot({ "index-v2.json": INDEX, [FILE]: () => (++n === 1 ? '{"id":"' + TEXT.id + '","labels":["' : TEXT) });
  await assert.rejects(S.loadText());
  await S.loadText();
  assert.equal(S.status().text, "ready");
});

test("missing or malformed fields are refused, whole", async () => {
  const cases = {
    "no id": (t) => { delete t.id; }, "no format": (t) => { delete t.format; }, "format 1": (t) => { t.format = 1; },
    "no labels": (t) => { delete t.labels; }, "no statements": (t) => { delete t.statements; }, "no proofs": (t) => { delete t.proofs; },
    "a label changed": (t) => { t.labels[100] += "x"; }, "two labels exchanged": (t) => { [t.labels[3], t.labels[4]] = [t.labels[4], t.labels[3]]; },
    "a statement missing": (t) => { t.statements.pop(); }, "a statement not a text": (t) => { t.statements[5] = 5; },
    "a proof too many": (t) => { t.proofs.push([0, "x"]); }, "a proof out of range": (t) => { t.proofs[0][0] = t.labels.length; },
    "a proof at -1": (t) => { t.proofs[0][0] = -1; }, "a proof number as text": (t) => { t.proofs[0][0] = "0"; },
    "a proof number 1.5": (t) => { t.proofs[0][0] = 1.5; }, "a proof without text": (t) => { t.proofs[0] = [t.proofs[0][0]]; },
    "a proof text not a text": (t) => { t.proofs[0][1] = null; }, "the text an array": () => [], "the text null": () => null,
  };
  for (const [what, edit] of Object.entries(cases)) {
    const t = clone(TEXT);
    const replaced = edit(t);
    const { S } = boot({ "index-v2.json": INDEX, [FILE]: replaced === undefined ? t : replaced });
    await assert.rejects(S.loadText(), undefined, what);
    assert.ok(S.find("pointclasses").every((r) => !r.via && !r.tw), what);
  }
  for (const [what, edit] of Object.entries({
    "no text in the index": (d) => { delete d.text; }, "a file of another form": (d) => { d.text.file = "text.json"; },
    "a file not of the id": (d) => { d.text.file = "text-0000000000000000.json"; }, "rows miscounted": (d) => { d.text.proofs += 1; },
    "duplicate labels": (d) => { d.statements[1][0] = d.statements[0][0]; } })) {
    const d = clone(INDEX);
    edit(d);
    const { S } = boot({ "index-v2.json": d, [FILE]: TEXT, "text-0000000000000000.json": TEXT, "text.json": TEXT });
    await assert.rejects(S.loadText(), undefined, what);
    assert.ok(S.find("pointclasses").every((r) => !r.via), what);
  }
});

test("the index of an earlier build (index.json, text.json) is never read", async () => {
  const { S, requests } = boot({ ...deployed(INDEX, TEXT), "index.json": INDEX, "text.json": TEXT });
  await S.loadText();
  assert.ok(requests.every((r) => r.name !== "index.json" && r.name !== "text.json"));
});

test("no text is read until it is asked for", async () => {
  const { S, requests } = boot(deployed(INDEX, TEXT));
  await S.load();
  S.find("pointclasses");
  assert.deepEqual(requests.map((r) => r.name), ["index-v2.json"]);
});

test("names, tags, labels, numbers, pages, areas and codes: found first, with or without the text", async () => {
  const area = INDEX.areas[3], entry = INDEX.entries.find((e) => !e[8]);
  const queries = {
    "1041": "thm:cc-polish-subgroup-classification", "thm:cc-polish-subgroup-classification": "thm:cc-polish-subgroup-classification", [numbered("thm:cc-polish-subgroup-classification")]: "thm:cc-polish-subgroup-classification",
    "9146": "def:map-relations", "def:map-relations": "def:map-relations", [numbered("def:map-relations")]: "def:map-relations",
    [area[1]]: area[0], [entry[2]]: entry[0], "03E15": "03E15", "46B20": "46B20", "Borel": null, "K sigma": null,
  };
  const { S } = boot(deployed(INDEX, TEXT));
  await S.load();
  const seen = (rs) => rs.map((r) => [r.type, r.id, r.score]);
  const before = Object.fromEntries(Object.keys(queries).map((q) => [q, seen(S.find(q))]));
  for (const [q, id] of Object.entries(queries)) if (id) assert.equal(before[q][0][1], id, q);
  await S.loadText();
  for (const [q, id] of Object.entries(queries)) {
    const after = S.find(q);
    if (id) assert.equal(after[0].id, id, q);
    // The text only adds results: those found without it keep their scores and order.
    assert.deepEqual(seen(after.filter((r) => !r.via)), before[q], q);
  }
});

test("the label of a page finds the page, then its statements, and no other page", async () => {
  const { S } = boot(deployed(INDEX, TEXT));
  await S.load();
  const [stem, label, title] = INDEX.entries.find((e) => e[1] === "18A05.1");
  assert.equal(title, "Categories, objects, and morphisms");
  for (const q of ["18A05.1", "18a05.1", "Page 18A05.1"]) {
    const [first, ...others] = S.find(q);
    assert.deepEqual([first.type, first.id, first.name], ["e", stem, label], q);
    if (!q.startsWith("Page")) assert.ok(others.length > 0, q);
    for (const r of others) assert.ok(r.type === "s" && r.name.includes(" 18A05.1."), `${q}: ${r.name}`);
  }
  // 54H05.1 is not the beginning of 54H05.10, nor Theorem 18A40.1.3 of Theorem 18A40.1.30.
  const [first] = S.find("Theorem 18A40.1.3");
  assert.deepEqual([first.type, first.name], ["s", "Theorem 18A40.1.3"]);
  const many = INDEX.entries.find((e) => String(e[1]).endsWith(".10"));
  const one = many[1].slice(0, -1);
  assert.ok(S.find(one).every((r) => r.type !== "e" || r.name === one), one);
});

test("the tags of a page find it: its code and keyword, its keyword, and its four characters", async () => {
  const { S } = boot(deployed(INDEX, TEXT));
  await S.load();
  const row = INDEX.entries.find((e) => e[0] === "05-combinatorics/24-triangle-removal-lemma");
  assert.deepEqual(row.slice(9), ["05C35+triangle-removal-lemma", "L06B"]);
  for (const q of ["05C35+triangle-removal-lemma", "05c35+Triangle-removal-lemma", "triangle-removal-lemma", "L06B"])
    assert.equal(S.find(q)[0].id, row[0], q);
});

test("the weights of a word found in a title, a name, a text or a proof are those of before", async () => {
  const { S } = boot(deployed(INDEX, TEXT));
  await S.loadText();
  const grades = { title: new Set(), text: new Set(), proof: new Set() };
  for (const q of ["compact", "group", "pointclasses", "ultrafilter", "measure", "borel"]) {
    for (const r of S.find(q)) {
      if (r.type !== "s" || r.num === q) continue;
      const g = Math.round((r.score - r.w + r.k.length * 0.02) * 100) / 100;
      grades[r.via || "title"].add(g);
    }
  }
  assert.deepEqual([...grades.text].sort(), [1, 1.5]);
  assert.deepEqual([...grades.proof].sort(), [0.5, 1]);
  for (const g of grades.title) assert.ok([1, 2, 3].includes(g), g);
});

/* Another build, consistent with itself: edit(index, text) changes it; the id changes too. */
function variant(edit) {
  const d = clone(INDEX), t = clone(TEXT);
  edit(d, t);
  t.id = "e".repeat(40) + t.id.slice(40);
  d.text = { file: `text-${t.id.slice(0, 16)}.json`, id: t.id, statements: t.statements.length, proofs: t.proofs.length };
  return { index: d, text: t };
}

test("a proof moved to another statement: its new statement in its own build, refused across builds", async () => {
  const k = TEXT.proofs.findIndex(([i]) => TEXT.labels[i] === "thm:cc-polish-subgroup-classification");
  const to = TEXT.labels.indexOf("def:map-relations");
  const moved = variant((d, t) => { t.proofs[k][0] = to; });
  const own = boot(deployed(moved.index, moved.text)).S;
  await own.loadText();
  const r = own.find("exact pointclasses").find((x) => x.id === "def:map-relations");
  assert.equal(r.via, "proof");
  for (const [meta, text] of [[INDEX, moved.text], [moved.index, TEXT]]) {
    const { S } = boot({ "index-v2.json": meta, [meta.text.file]: text });
    await assert.rejects(S.loadText(), /not used/);
  }
});

test("statements with the same text keep each its own", async () => {
  const same = variant((d, t) => { t.statements[1] = t.statements[0] = "Every zebroid is a quokkaform."; });
  const { S } = boot(deployed(same.index, same.text));
  await S.loadText();
  const found = [...S.find("zebroid quokkaform")].map((r) => r.id).sort();
  assert.deepEqual(found, [TEXT.labels[0], TEXT.labels[1]].sort());
  for (const r of S.find("zebroid")) assert.equal(r.st, "Every zebroid is a quokkaform.");
});

test("an insertion, a deletion and a reordering of equal length are each refused across builds", async () => {
  const builds = {
    insertion: variant((d, t) => {
      d.statements.splice(5, 0, ["thm:zz-new", "theorem", "0.0", "", "", 0, "", 0]);
      t.labels.splice(5, 0, "thm:zz-new"); t.statements.splice(5, 0, "New.");
      t.proofs = t.proofs.map(([i, x]) => [i + (i >= 5), x]);
    }),
    deletion: without(5),
    reordering: variant((d, t) => {
      [d.statements[3], d.statements[4]] = [d.statements[4], d.statements[3]];
      [t.labels[3], t.labels[4]] = [t.labels[4], t.labels[3]];
      [t.statements[3], t.statements[4]] = [t.statements[4], t.statements[3]];
      t.proofs = t.proofs.map(([i, x]) => [i === 3 ? 4 : i === 4 ? 3 : i, x]);
    }),
    "statement body": variant((d, t) => { t.statements[7] += " Moreover."; }),
    "proof body": variant((d, t) => { t.proofs[0][1] += " Moreover."; }),
  };
  for (const [what, b] of Object.entries(builds)) {
    for (const [meta, text] of [[INDEX, b.text], [b.index, TEXT]]) {
      const { S } = boot({ "index-v2.json": meta, [meta.text.file]: text });
      await assert.rejects(S.loadText(), /not used/, what);
      assert.ok(S.find("pointclasses").every((r) => !r.via), what);
    }
    const { S } = boot(deployed(b.index, b.text));
    await S.loadText();
    assert.equal(S.status().text, "ready", what);
  }
});

test("typing errors and questions find what they mean, and say so", async () => {
  const { S } = boot(deployed(INDEX, TEXT));
  const queries = { "hopkins levitzky": /Hopkins/, "wederburn artin": /Wedderburn/, "what is a polish group": /Polish group/i,
    "definition of amenabel group": /amenable/i, "krein millman": /Krein/ };
  for (const read of [() => S.load(), () => S.loadText()]) {
    await read();
    for (const [q, title] of Object.entries(queries)) {
      const rs = S.find(q);
      assert.ok(rs.slice(0, 5).some((r) => title.test(r.title)), `${q}: ${rs.slice(0, 5).map((r) => r.title).join("; ")}`);
    }
  }
  assert.equal(S.find("hopkins levitzky").query, "hopkins levitzki");
  assert.equal(S.find("what is a polish group")[0].kind, "definition");
  const start = Date.now();
  S.find("hopkkins levitzzky theorrem");
  assert.ok(Date.now() - start < 2000);
});

test("a query that finds something is never changed, and nonsense finds nothing", async () => {
  const { S } = boot(deployed(INDEX, TEXT));
  await S.loadText();
  for (const q of ["compact group", "Theorem 18A40.1.3", "hopkins levitzki", "banach", "exact pointclasses"]) assert.equal(S.find(q).query, undefined, q);
  for (const q of ["qqxyzzyqq", "9999999", "the", ""]) assert.equal(S.find(q).query, undefined, q);
  assert.equal(S.find("qqxyzzyqq").length, 0);
});

test("area links omit the graph and atlas until the first entry exists", () => {
  const { S } = boot({});
  const d = { areas: [["x", "Area", "90-XX", "x/"]], entries: [] };
  const views = () => Array.from(S.links({ type: "a", i: 0, d }), l => l[0]);
  d.entries.push(["intro", "", "", 0, "", "", "", "", 1], ["other", "", "", 1, "", "", "", "", 0]);
  assert.deepEqual(views(), ["read", "msc"]);
  d.entries.push(["first", "", "", 0, "", "", "", "", 0]);
  assert.deepEqual(views(), ["read", "graph", "msc", "atlas"]);
});
