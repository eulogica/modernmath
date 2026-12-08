/* The search of ModernMath: one index for every part of the site.
 *
 * Written into the site as /search/search.js by latex/tools/search.py, with the index
 * (/search/index.json) and the search page (/search/). Every view loads this script:
 * the MyST and LaTeX sites, the proof tree, the dependency graphs, the tree of
 * ModernMath (/msc/) and the atlas. It finds statements by title, tag, label, kind and
 * number; entries by title, number and MSC2020 codes; areas; and the classes of MSC2020
 * by code and title. Every word of the query must begin a word of the title or of the
 * name of a result. Each result links to every view that shows it.
 *
 *   MMSearch.attach(input, options)  turns a search box into the search of ModernMath:
 *       options.here     the link to follow when a result is chosen: "read" (the page;
 *                        the default), "tree" (the proof tree), "graph" (the dependency
 *                        graph), "msc" (the tree of ModernMath) or "atlas";
 *       options.onPick   function(result): return true if the view shows it itself;
 *       options.onResults function(results): called with the results of each query;
 *       options.target   "_top" to open other pages in the whole window (in a frame).
 *   Any <form class="mm-search"> is attached on its own, with data-here for options.here;
 *   without the script, the form sends its query to the search page. The key "/" goes
 *   to the first search box of the page.
 *   MMSearch.load(), MMSearch.find(query), MMSearch.links(result), MMSearch.html(result)
 *   serve the search page.
 *
 * No library: the script works on every page, whatever else the page loads.
 */
(function () {
  "use strict";
  if (window.MMSearch) return;

  const SCRIPT = (document.currentScript && document.currentScript.src) || new URL("/search/search.js", location.href).href;
  const BASE = new URL(".", SCRIPT).href;      // .../search/
  const ROOT = new URL("../", BASE).href;      // the site's root

  const KIND = { definition: "Definition", theorem: "Theorem", proposition: "Proposition", corollary: "Corollary",
    lemma: "Lemma", conjecture: "Conjecture", example: "Example", remark: "Remark" };
  const ABBR = { definition: "def", theorem: "thm", proposition: "prop", corollary: "cor", lemma: "lem",
    conjecture: "conj", example: "ex", remark: "rem" };
  const RANK = ["Root", "Area", "Sub-area", "Subject"];
  const FLAG = { c: "certified", p: "published", o: "only in preprints" };
  const SPECIAL = { "ℓ": " ell ", "∞": " infty ", "∂": " partial ", "ℵ": " aleph ", "∇": " nabla " };
  const GREEK = { "α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon", "ϵ": "epsilon", "ζ": "zeta",
    "η": "eta", "θ": "theta", "ϑ": "theta", "ι": "iota", "κ": "kappa", "λ": "lambda", "μ": "mu", "ν": "nu", "ξ": "xi",
    "ο": "omicron", "π": "pi", "ϖ": "pi", "ρ": "rho", "ϱ": "rho", "σ": "sigma", "ς": "sigma", "τ": "tau", "υ": "upsilon",
    "φ": "phi", "ϕ": "phi", "χ": "chi", "ψ": "psi", "ω": "omega", "Γ": "gamma", "Δ": "delta", "Θ": "theta",
    "Λ": "lambda", "Ξ": "xi", "Π": "pi", "Σ": "sigma", "Υ": "upsilon", "Φ": "phi", "Ψ": "psi", "Ω": "omega" };
  const WRAPPERS = /\\(?:mathbb|mathcal|mathrm|mathfrak|mathbf|mathsf|mathit|mathscr|operatorname|text|textup|textrm|textit|textbf|emph|boldsymbol|underline|overline|left|right|big|Big)\b/g;

  /* The words of a text, as the search compares them: no accents, lower case, Greek
     letters and a few symbols spelt out ("σ" and "\sigma" are "sigma"), maths letters as
     plain letters ("ℝ" is "r"), and numbers such as 5.2 kept whole. */
  function words(s) {
    s = String(s || "").replace(WRAPPERS, " ").replace(/[ℓ∞∂ℵ∇]/g, (c) => SPECIAL[c]);
    s = s.normalize("NFKD").replace(/[̀-ͯ]/g, "");
    s = s.replace(/[Ͱ-Ͽ]/g, (c) => (GREEK[c] ? " " + GREEK[c] + " " : " "));
    return s.toLowerCase().match(/[a-z0-9]+(?:\.[0-9]+)*/g) || [];
  }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  // ------------------------------------------------------------------ the index
  let DATA = null, RECS = null, loading = null;

  function records(d) {
    const out = [];
    d.areas.forEach((a, i) => {
      const [slug, title, code] = a;
      out.push({ type: "a", i, id: slug, msc: code, title, name: title, sub: `Area ${code} of MSC2020`, code: code.toLowerCase(),
        k: words(title), x: words(code).concat(["area"], words(slug)), w: 5, order: i });
    });
    d.entries.forEach((e, i) => {
      const [stem, n, title, area, primary, secondary, , , intro, proofs] = e;
      if (intro) return;
      const ar = d.areas[area];
      out.push({ type: "e", i, id: stem, n, title, name: `§${n}`, sub: [proofs ? "Proofs entry" : "", ar ? ar[1] : "", primary].filter(Boolean).join(" · "),
        k: words(title), x: ["entry", String(n)].concat(words(primary), words(secondary)), w: proofs ? 3.5 : 4, order: 1000 + n });
    });
    d.statements.forEach((s, i) => {
      const [label, kind, num, title, tag, entry, flag, main] = s;
      const e = d.entries[entry] || [];
      out.push({ type: "s", i, id: label, title, name: `${KIND[kind] || kind} ${num}`, kind, num, tag: tag.toLowerCase(),
        label: label.toLowerCase(), flag, main,
        sub: e.length ? (e[8] ? (d.areas[e[3]] ? `Introduction to ${d.areas[e[3]][1]}` : "About ModernMath") : `§${e[1]} ${e[2]}`) : "",
        k: words(title), x: [kind, ABBR[kind] || "", num, tag.toLowerCase()].concat(words(label)),
        w: 3 + (main ? 0.5 : 0) + (title ? 0.3 : 0), order: 10000 + i });
    });
    d.classes.forEach((c, i) => {
      const [code, title, rank, count] = c;
      out.push({ type: "c", i, id: code, title, name: code, code: code.toLowerCase(), count, rank,
        sub: (rank <= 3 ? `${RANK[rank]} of MSC2020` : "Class of MSC2020") + (count ? ` · ${count} entr${count === 1 ? "y" : "ies"} under it` : ""),
        k: words(title), x: [code.toLowerCase()].concat(words(code)), w: count ? 2.5 : rank <= 3 ? 0.5 : 0, order: 100000 + i });
    });
    return out;
  }

  function load() {
    if (loading) return loading;
    loading = fetch(BASE + "index.json").then((r) => {
      if (!r.ok) throw new Error("The index of the search could not be read (" + r.status + ").");
      return r.json();
    }).then((d) => { DATA = d; RECS = records(d); return d; });
    loading.catch(() => { loading = null; });
    return loading;
  }

  // ------------------------------------------------------------------ matching
  /* How well one word of the query matches the words of a result: a whole word of the
     title 3, the beginning of one 2; a whole word of the name 2, the beginning of one 1.
     A single letter matches only a whole word, and a number only a whole number (5.2 is
     not 5.21), though it can begin an MSC2020 code or a tag (46 begins 46B20). */
  function grade(t, list, whole, part) {
    let best = 0;
    const letters = /[a-z]/.test(t);
    for (const w of list) {
      if (w === t) return whole;
      if (best < part && w.startsWith(t) && (letters ? t.length > 1 : /[a-z]/.test(w))) best = part;
    }
    return best;
  }

  const CODE = /^\d\d(?:-|[a-z](?:\d|x)?)$/;   // the beginning of an MSC2020 code: 46-, 46B, 46B2

  function score(r, ts, q) {
    let s = r.w;
    for (const t of ts) {
      const g = Math.max(grade(t, r.k, 3, 2), grade(t, r.x, 2, 1));
      if (!g) return 0;
      s += g;
    }
    if (r.tag && r.tag === q) s += 100;
    if (r.label && r.label === q) s += 100;
    if (r.code && r.code === q) s += 100;
    else if (r.type === "c" && CODE.test(q) && r.code.startsWith(q)) s += 3 + (r.rank <= 3 ? (3 - r.rank) * 0.3 : 0);
    if (r.num && ts.includes(r.num)) s += 15;
    return s - r.k.length * 0.02;
  }

  /* The results of a query, best first: [{...record, score}]. */
  function find(query, limit) {
    if (!RECS) return [];
    const q = String(query || "").trim().toLowerCase();
    const ts = words(q);
    if (!ts.length) return [];
    const out = [];
    for (const r of RECS) {
      const s = score(r, ts, q);
      if (s > 0) out.push([s, r]);
    }
    out.sort((a, b) => b[0] - a[0] || a[1].order - b[1].order);
    return out.slice(0, limit || out.length).map(([s, r]) => Object.assign({ score: s }, r));
  }

  // ------------------------------------------------------------------ links
  function u(path) { return ROOT + path; }

  /* Every view that shows a result: [[key, text, address]], the page first. */
  function links(r) {
    const d = DATA, out = [];
    if (r.type === "a") {
      const [slug, , code, intro] = d.areas[r.i];
      out.push(["read", "Introduction", u(intro)]);
      out.push(["graph", "Dependency graph", u(`depgraph/${slug}/`)]);
      out.push(["msc", "In the tree", u(`msc/${code}/`)]);
      out.push(["atlas", "In the atlas", u(`atlas/#area=${encodeURIComponent(slug)}`)]);
    } else if (r.type === "e") {
      const [stem, , , area, primary, , slug, page] = d.entries[r.i];
      const ar = d.areas[area];
      out.push(["read", "Read", u(slug)]);
      if (page) out.push(["latex", "LaTeX version", u(`latex/${page}.html`)]);
      if (ar) out.push(["graph", "Dependency graph", u(`depgraph/${ar[0]}/#entry=${encodeURIComponent(stem)}`)]);
      if (primary) out.push(["msc", "In the tree", u(`msc/${primary}/`)]);
      out.push(["atlas", "In the atlas", u(`atlas/#entry=${encodeURIComponent(stem)}`)]);
    } else if (r.type === "s") {
      const [label, , , , tag, entry] = d.statements[r.i];
      const e = d.entries[entry] || [];
      const ar = d.areas[e[3]];
      out.push(["read", "Read", u(`${e[6] || ""}#${label.replace(":", "-")}`)]);
      if (tag) out.push(["latex", `Tag ${tag}`, u(`latex/tag/${tag}.html`)]);
      out.push(["tree", "Proof tree", u(`proof-tree/#tree=${encodeURIComponent(label)}`)]);
      if (ar && !e[8]) {
        out.push(["graph", "Dependency graph", u(`depgraph/${ar[0]}/#s=${encodeURIComponent(label)}`)]);
        if (e[4]) out.push(["msc", "In the tree", u(`msc/${e[4]}/`)]);
        out.push(["atlas", "In the atlas", u(`atlas/#s=${encodeURIComponent(label)}`)]);
      }
    } else if (r.type === "c") {
      out.push(["msc", "In the tree", u(`msc/${r.id}/`)]);
      if (r.count) out.push(["atlas", "In the atlas", u(`atlas/#msc=${encodeURIComponent(r.id)}`)]);
    }
    return out;
  }

  function primary(r, here) {
    const ls = links(r);
    return (ls.find((l) => l[0] === here) || ls[0] || [null, null, ROOT])[2];
  }

  /* One result as HTML: its name and title, where it lies, and links to every view. */
  function html(r, opts) {
    opts = opts || {};
    const ls = links(r);
    const main = primary(r, opts.here);
    const type = r.type === "a" ? "Area" : r.type === "e" ? "Entry" : r.type === "c" ? "MSC2020" : "";
    const flag = r.flag ? `<span class="mm-s-flag mm-s-${r.flag}" title="${esc(FLAG[r.flag])}"></span>` : "";
    const title = r.type === "e" || r.type === "a" || !r.title ? "" : ` <span class="${r.type === "s" ? "mm-s-title" : ""}">${esc(r.title)}</span>`;
    const name = r.type === "a" ? esc(r.title) : r.type === "e" ? `${esc(r.name)} ${esc(r.title)}` : `<b>${esc(r.name)}</b>${title}`;
    const tgt = opts.target ? ` target="${esc(opts.target)}"` : "";
    return `<a class="mm-s-main" href="${esc(main)}"${tgt} tabindex="-1">${type ? `<span class="mm-s-type">${type}</span>` : ""}${flag}${name}` +
      `${r.main ? ' <span class="mm-s-badge">main result</span>' : ""}<span class="mm-s-sub">${esc(r.sub)}</span></a>` +
      `<span class="mm-s-links">${ls.map(([, t, h]) => `<a href="${esc(h)}"${tgt} tabindex="-1">${esc(t)}</a>`).join("")}</span>`;
  }

  // ------------------------------------------------------------------ the box
  const CSS = `
.mm-s-pop{position:absolute;z-index:2147483000;max-height:min(70vh,34rem);overflow:auto;box-sizing:border-box;
 background:var(--mm-s-bg);color:var(--mm-s-ink);border:1px solid var(--mm-s-rule);border-radius:8px;
 box-shadow:0 8px 28px rgba(0,0,0,.18);font:14px/1.35 system-ui,-apple-system,"Segoe UI",sans-serif;text-align:left;
 --mm-s-bg:#fff;--mm-s-ink:#1f2933;--mm-s-soft:#5b6875;--mm-s-rule:#d6dbe0;--mm-s-hi:#eef3fb;--mm-s-link:#1f5fbf}
@media (prefers-color-scheme: dark){html:not(.light) .mm-s-pop{--mm-s-bg:#1b1f24;--mm-s-ink:#dde3e8;--mm-s-soft:#9aa7b3;--mm-s-rule:#333b44;--mm-s-hi:#24303d;--mm-s-link:#7fa8ea}}
html.dark .mm-s-pop{--mm-s-bg:#1b1f24;--mm-s-ink:#dde3e8;--mm-s-soft:#9aa7b3;--mm-s-rule:#333b44;--mm-s-hi:#24303d;--mm-s-link:#7fa8ea}
.mm-s-pop[hidden]{display:none}
.mm-s-pop ul{list-style:none;margin:0;padding:4px}
.mm-s-item{padding:6px 8px;border-radius:6px;cursor:pointer}
.mm-s-item.on{background:var(--mm-s-hi)}
.mm-s-main{display:block;color:inherit!important;text-decoration:none!important}
.mm-s-type{display:inline-block;font-size:11px;text-transform:uppercase;letter-spacing:.04em;color:var(--mm-s-soft);border:1px solid var(--mm-s-rule);border-radius:4px;padding:0 4px;margin-right:6px;vertical-align:1px}
.mm-s-title{font-style:italic}
.mm-s-badge{font-size:11px;color:var(--mm-s-soft);border:1px solid var(--mm-s-rule);border-radius:9px;padding:0 6px;margin-left:4px}
.mm-s-sub{display:block;font-size:12.5px;color:var(--mm-s-soft);margin-top:1px}
.mm-s-links{display:flex;flex-wrap:wrap;gap:1px 12px;margin-top:3px;font-size:12.5px}
.mm-s-links a{color:var(--mm-s-link)!important;text-decoration:none;white-space:nowrap}
.mm-s-links a:hover{text-decoration:underline}
.mm-s-flag{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:0;border:1px solid}
.mm-s-c{background:#8fd07e;border-color:#2f7d1f}.mm-s-p{background:#d7ecd0;border-color:#5a9a45}.mm-s-o{background:#fae0c8;border-color:#c4661f}
.mm-s-note{padding:8px 12px;color:var(--mm-s-soft)}
.mm-s-all{display:block;padding:8px 12px;border-top:1px solid var(--mm-s-rule);color:var(--mm-s-link)!important;text-decoration:none}
form.mm-search{margin:0}
form.mm-search input{box-sizing:border-box;width:100%;font:inherit;font-size:14px;padding:5px 8px;border:1px solid #c3cad1;border-radius:6px;background:Canvas;color:CanvasText}
`;
  let styled = false;
  function style() {
    if (styled) return;
    styled = true;
    const el = document.createElement("style");
    el.textContent = CSS;
    document.head.appendChild(el);
  }

  let count = 0;
  const boxes = [];

  function attach(input, opts) {
    if (!input || input.dataset.mmSearch) return;
    opts = opts || {};
    input.dataset.mmSearch = "1";
    style();
    boxes.push(input);
    const id = "mm-s-" + ++count;
    const pop = document.createElement("div");
    pop.className = "mm-s-pop";
    pop.id = id;
    pop.hidden = true;
    pop.setAttribute("role", "listbox");
    document.body.appendChild(pop);
    input.setAttribute("role", "combobox");
    input.setAttribute("aria-autocomplete", "list");
    input.setAttribute("aria-controls", id);
    input.setAttribute("aria-expanded", "false");
    input.setAttribute("autocomplete", "off");
    if (!input.getAttribute("placeholder")) input.setAttribute("placeholder", "Search ModernMath");
    let results = [], active = -1;

    function place() {
      const b = input.getBoundingClientRect();
      const w = Math.min(Math.max(b.width, 360), document.documentElement.clientWidth - 16);
      let left = b.left + window.scrollX;
      left = Math.max(8 + window.scrollX, Math.min(left, window.scrollX + document.documentElement.clientWidth - w - 8));
      pop.style.width = w + "px";
      pop.style.left = left + "px";
      pop.style.top = b.bottom + window.scrollY + 4 + "px";
    }
    function open() { place(); pop.hidden = false; input.setAttribute("aria-expanded", "true"); }
    function close() { pop.hidden = true; input.setAttribute("aria-expanded", "false"); active = -1; input.removeAttribute("aria-activedescendant"); }
    function mark(i) {
      const items = pop.querySelectorAll(".mm-s-item");
      items.forEach((li, j) => li.classList.toggle("on", j === i));
      active = i;
      if (items[i]) { input.setAttribute("aria-activedescendant", items[i].id); items[i].scrollIntoView({ block: "nearest" }); }
    }
    function go(r, url) {
      if (opts.onPick && opts.onPick(r)) { close(); return; }
      url = url || primary(r, opts.here);
      close();
      if (opts.target === "_top" && window.top !== window) window.top.location.href = url;
      else location.href = url;
    }
    function show() {
      const q = input.value.trim();
      if (!q) { results = []; if (opts.onResults) opts.onResults([]); close(); return; }
      if (!RECS) {
        pop.innerHTML = '<div class="mm-s-note">Loading the index…</div>';
        open();
        load().then(show, (err) => { pop.innerHTML = `<div class="mm-s-note">${esc(err.message)}</div>`; });
        return;
      }
      const all = find(q);
      results = all.slice(0, 12);
      if (opts.onResults) opts.onResults(all);
      const more = `<a class="mm-s-all" href="${esc(BASE + "?q=" + encodeURIComponent(q))}"${opts.target ? ` target="${esc(opts.target)}"` : ""}>` +
        (all.length > results.length ? `All ${all.length} results for “${esc(q)}”` : "Open the search page") + " →</a>";
      pop.innerHTML = results.length
        ? `<ul>${results.map((r, i) => `<li class="mm-s-item" role="option" id="${id}-${i}" data-i="${i}">${html(r, opts)}</li>`).join("")}</ul>${more}`
        : `<div class="mm-s-note">Nothing in ModernMath matches “${esc(q)}”. The search finds statements by title, tag, label or number, entries, areas and classes of MSC2020.</div>${more}`;
      open();
      mark(results.length ? 0 : -1);
    }
    input.addEventListener("input", show);
    input.addEventListener("focus", () => { load().catch(() => {}); if (input.value.trim()) show(); });
    input.addEventListener("keydown", (ev) => {
      if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
        if (pop.hidden) { show(); return; }
        ev.preventDefault();
        const n = results.length;
        if (n) mark((active + (ev.key === "ArrowDown" ? 1 : n - 1)) % n);
      } else if (ev.key === "Enter") {
        if (!input.value.trim()) return;
        ev.preventDefault();
        if (results[active]) go(results[active]);
        else if (!RECS) location.href = BASE + "?q=" + encodeURIComponent(input.value.trim());
      } else if (ev.key === "Escape") {
        if (!pop.hidden) { ev.preventDefault(); ev.stopPropagation(); close(); }
      }
    });
    pop.addEventListener("mousedown", (ev) => ev.preventDefault());   // keep the focus in the box
    pop.addEventListener("click", (ev) => {
      const li = ev.target.closest(".mm-s-item");
      if (!li) return;
      const r = results[+li.dataset.i];
      const a = ev.target.closest("a");
      if (ev.ctrlKey || ev.metaKey || ev.shiftKey || ev.button === 1) return;   // a new tab: let the link work
      ev.preventDefault();
      go(r, a && !a.classList.contains("mm-s-main") ? a.href : null);
    });
    pop.addEventListener("mousemove", (ev) => {
      const li = ev.target.closest(".mm-s-item");
      if (li && +li.dataset.i !== active) mark(+li.dataset.i);
    });
    input.addEventListener("blur", () => setTimeout(() => { if (document.activeElement !== input) close(); }, 150));
    window.addEventListener("resize", () => { if (!pop.hidden) place(); });
    window.addEventListener("scroll", () => { if (!pop.hidden) place(); }, true);
    return { show, close };
  }

  function auto() {
    for (const form of document.querySelectorAll("form.mm-search")) {
      const input = form.querySelector("input[type=search], input[name=q]");
      if (input) attach(input, { here: form.dataset.here || "read", target: form.dataset.target || "" });
    }
  }
  document.addEventListener("keydown", (ev) => {
    if (ev.key !== "/" || ev.ctrlKey || ev.metaKey || ev.altKey || !boxes.length) return;
    const a = document.activeElement;
    if (a && (a.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName))) return;
    const box = boxes.find((b) => b.offsetParent !== null);
    if (box) { ev.preventDefault(); box.focus(); box.select(); }
  });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", auto);
  else auto();

  window.MMSearch = { attach, load, find, links, html, words, base: BASE, root: ROOT, data: () => DATA };
})();
