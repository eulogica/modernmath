// The search box of today (latex/tools/search.js) on a list of queries, for evaluate.py:
// reads {site, queries} as JSON on standard input, and writes for each query the names of
// its first results (labels of statements, numbers of pages).
import { readFileSync } from "node:fs";
import { join } from "node:path";
import vm from "node:vm";

const { site, queries } = JSON.parse(readFileSync(0, "utf8"));
const folder = join(site, "search");
const read = (name) => readFileSync(join(folder, name), "utf8");
const fetch = async (url) => {
  const body = read(new URL(url).pathname.replace(/^\/search\//, ""));
  return { ok: true, status: 200, json: async () => JSON.parse(body) };
};
const document = { currentScript: { src: "https://mm.test/search/search.js" }, readyState: "complete",
  addEventListener() {}, querySelectorAll: () => [], head: { appendChild() {} }, body: { appendChild() {} } };
const window = { addEventListener() {}, document };
const context = vm.createContext({ window, document, location: { href: "https://mm.test/search/" }, fetch, URL, console });
vm.runInContext(read("search.js"), context);
await window.MMSearch.loadText();
const name = (r) => (r.type === "e" ? r.name : r.type === "a" ? r.msc : r.id);
process.stdout.write(JSON.stringify(queries.map((q) => window.MMSearch.find(q, 10).map(name))));
