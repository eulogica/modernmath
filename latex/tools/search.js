/* The search of ModernMath: one index for every part of the site.
 *
 * Written into the site as /search/search.js by latex/tools/search.py, with the index
 * (/search/index-v2.json) and the search page (/search/). Every view loads this script:
 * the MyST and LaTeX sites, the proof tree, the dependency graphs, the tree of
 * ModernMath (/msc/) and the atlas. It finds statements by title, tag, label, kind and
 * number, and by the words of their text and of their proofs; pages by title, label
 * and MSC2020 codes; areas; and the classes of MSC2020 by code and title. Every word of
 * the query must begin a word of the title or of the name of a result, or of the text of
 * a statement or of its proof, which weigh less; a statement found by its text shows the
 * words around the match. The text (/search/text-<id>.json, the file that the index
 * /search/index-v2.json names) is read once a query is typed, and used only if it is the
 * one of the index, from the same build (mismatch(); latex/tools/search.py says why).
 * Each result links to every view that shows it.
 *
 *   MMSearch.attach(input, options)  turns a search box into the search of ModernMath:
 *       options.here     the link to follow when a result is chosen: "read" (the page;
 *                        the default), "tree" (the proof tree), "graph" (the dependency
 *                        graph), "msc" (the tree of ModernMath) or "atlas";
 *       options.onPick   function(result): return true if the view shows it itself;
 *       options.onResults function(results): called with the results of each query
 *                        (again when the text of the statements has been read);
 *       options.target   "_top" to open other pages in the whole window (in a frame).
 *       options.into     the element that holds the results, under the box (in a dialog).
 *   MMSearch.open()  opens the search in a dialog: Ctrl K or Command K on every page and,
 *   on the MyST site, the search button of the theme, whose own search of the words of the
 *   pages can be reached from the dialog.
 *   A query that finds nothing as it is written, or only inside texts, is tried without its small words ("what is
 *   a Polish group"), and then with the words that ModernMath does not have replaced by the
 *   nearest that it has ("hopkins levitzky"): meant(); the results say which query it was.
 *   Any <form class="mm-search"> is attached on its own, with data-here for options.here;
 *   without the script, the form sends its query to the search page. The key "/" goes
 *   to the first search box of the page.
 *   MMSearch.load(), MMSearch.loadText(), MMSearch.find(query), MMSearch.links(result),
 *   MMSearch.html(result, {query}) and MMSearch.status() serve the search page.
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
     plain letters ("ℝ" is "r"), and numbers such as 18A05.1.3 kept whole. */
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
  const INDEX = "index-v2.json";
  let DATA = null, RECS = null, loading = null, TEXT = null, loadingText = null, textFailed = false;

  /* Each record keeps the index it comes from (d): its links are read there, even once a
     newer index has replaced it (loadText). */
  function records(d) {
    const out = [];
    d.areas.forEach((a, i) => {
      const [slug, title, code] = a;
      out.push({ type: "a", d, i, id: slug, msc: code, title, name: title, sub: `Area ${code} of MSC2020`, code: code.toLowerCase(),
        k: words(title), x: words(code).concat(["area"], words(slug)), w: 5, order: i });
    });
    d.entries.forEach((e, i) => {
      const [stem, label, title, area, primary, secondary, , , intro, tag, others] = e;
      if (intro) return;
      const tags = [tag].concat(String(others || "").split(" ")).filter(Boolean);
      const ar = d.areas[area];
      out.push({ type: "e", d, i, id: stem, num: String(label).toLowerCase(), title, name: String(label), sub: [ar ? ar[1] : "", primary].filter(Boolean).join(" · "),
        tags: tags.map((t) => t.toLowerCase()),
        k: words(title), x: ["page", String(label).toLowerCase()].concat(words(primary), words(secondary), words(tags.join(" "))), w: 4, order: 1000 + i });
    });
    d.statements.forEach((s, i) => {
      const [label, kind, num, title, tag, entry, flag, main] = s;
      const e = d.entries[entry] || [];
      out.push({ type: "s", d, i, id: label, title, name: `${KIND[kind] || kind} ${num}`, kind, num: num.toLowerCase(), tag: tag.toLowerCase(),
        label: label.toLowerCase(), flag, main,
        sub: e.length ? (e[8] ? (d.areas[e[3]] ? `Introduction to ${d.areas[e[3]][1]}` : "About ModernMath") : `Page ${e[1]}: ${e[2]}`) : "",
        k: words(title), x: [kind, ABBR[kind] || "", num.toLowerCase(), tag.toLowerCase()].concat(words(label)),
        w: 3 + (main ? 0.5 : 0) + (title ? 0.3 : 0), order: 10000 + i });
    });
    d.classes.forEach((c, i) => {
      const [code, title, rank, count] = c;
      out.push({ type: "c", d, i, id: code, title, name: code, code: code.toLowerCase(), count, rank,
        sub: (rank <= 3 ? `${RANK[rank]} of MSC2020` : "Class of MSC2020") + (count ? ` · ${count} page${count === 1 ? "" : "s"} under it` : ""),
        k: words(title), x: [code.toLowerCase()].concat(words(code)), w: count ? 2.5 : rank <= 3 ? 0.5 : 0, order: 100000 + i });
    });
    return out;
  }

  /* The index, as [data, records]; fresh: past the browser's cache (asked again of the
     server, which answers with the file of the latest deployment). */
  function readIndex(fresh) {
    return fetch(BASE + INDEX, fresh ? { cache: "no-cache" } : undefined).then((r) => {
      if (!r.ok) throw new Error("The index of the search could not be read (" + r.status + ").");
      return r.json();
    }).then((d) => [d, records(d)]);
  }

  function use([d, recs]) { DATA = d; RECS = recs; TEXT = null; return d; }

  function load() {
    if (loading) return loading;
    loading = readIndex(false).then(use);
    loading.catch(() => { loading = null; });
    return loading;
  }

  function unique(list) { return Array.from(new Set(list)); }

  const FORMAT = 2, FILE = /^text-[0-9a-f]{16}\.json$/, ID = /^[0-9a-f]{64}$/;   // as in search.py

  /* Why the text t is not the one of the index d, or "" if it is: the file and the id that
     the index gives, the same labels in the same order, every statement once, and every
     row well formed. Nothing of a text is used unless all of it passes. */
  function mismatch(t, d) {
    const x = d.text, st = d.statements, n = Array.isArray(st) ? st.length : -1;
    if (!x || typeof x.id !== "string" || !ID.test(x.id) || typeof x.file !== "string" || !FILE.test(x.file) ||
        x.file !== "text-" + x.id.slice(0, 16) + ".json") return "the index names no text";
    if (!t || typeof t !== "object" || t.id !== x.id || t.format !== FORMAT) return "the text is not the one of the index";
    const { labels, statements, proofs } = t;
    if (!Array.isArray(labels) || !Array.isArray(statements) || !Array.isArray(proofs) || labels.length !== n ||
        statements.length !== n || x.statements !== n || proofs.length !== x.proofs) return "the text does not have the rows of the index";
    const seen = new Set();
    for (let i = 0; i < n; i++) {
      const label = Array.isArray(st[i]) ? st[i][0] : null;
      if (typeof label !== "string" || labels[i] !== label || seen.has(label)) return `the label of statement ${i + 1} is not that of the index, or is not its own`;
      if (typeof statements[i] !== "string") return `the text of statement ${i + 1} is not a text`;
      seen.add(label);
    }
    for (const p of proofs) {
      if (!Array.isArray(p) || p.length !== 2 || !Number.isInteger(p[0]) || p[0] < 0 || p[0] >= n || typeof p[1] !== "string")
        return "a proof is not [number of a statement, text]";
    }
    return "";
  }

  /* The text that the index d names, checked against it; an error with stale set if the
     file is not there (404) or is another than the one the index names. */
  function readText(d) {
    const x = d.text || {};
    if (typeof x.file !== "string" || !FILE.test(x.file)) return Promise.reject(new Error("The index of the search names no text of the statements."));
    return fetch(BASE + x.file).then((r) => {
      if (!r.ok) {
        const err = new Error("The text of the statements could not be read (" + r.status + ").");
        err.stale = r.status === 404;
        throw err;
      }
      return r.json();
    }).then((t) => {
      const why = mismatch(t, d);
      if (!why) return t;
      const err = new Error("The text of the statements was not used: " + why + ".");
      err.stale = true;
      throw err;
    });
  }

  /* Gives each text of t to the statement of d with its label: the words of its text (tw)
     and of its proofs (pw), for matching, and the texts themselves (st, pt), for the words
     around a match. Every statement is found before any is given its text. */
  function give(t, d, recs) {
    const byLabel = new Map(recs.filter((r) => r.type === "s" && r.d === d).map((r) => [r.id, r]));
    const to = t.labels.map((label) => byLabel.get(label));
    if (to.some((r) => !r)) throw new Error("The text of the statements was not used: a label is not in the index.");
    const proofs = new Map();
    for (const [i, text] of t.proofs) (proofs.get(i) || proofs.set(i, []).get(i)).push(text);
    t.statements.forEach((text, i) => { to[i].st = text; to[i].tw = unique(words(text)); });
    for (const [i, texts] of proofs) { to[i].pt = texts; to[i].pw = unique(words(texts.join(" "))); }
    return { id: t.id, statements: t.statements, proofs };
  }

  /* The text of the statements and proofs, for the index in use. If the text it names is
     gone or is another, the index is older than the site (a page left open across a
     deployment, or the browser's cached copy): the index is read again from the server and,
     if it names another text, takes the place of the old one, with that text. Until then,
     and after any failure, the search uses the index alone; the next query tries again. */
  function loadText() {
    if (loadingText) return loadingText;
    loadingText = load().then((d) => readText(d).then((t) => [t, d], (err) => {
      if (!err.stale) throw err;
      return readIndex(true).then(([fresh, recs]) => {
        if (!fresh.text || !d.text || fresh.text.id === d.text.id) throw err;
        return readText(fresh).then((t) => {
          if (DATA === d) { use([fresh, recs]); loading = Promise.resolve(fresh); }
          return [t, fresh];
        });
      });
    })).then(([t, d]) => {
      if (DATA !== d) throw new Error("The index of the search changed while its text was read.");
      TEXT = give(t, d, RECS);
      textFailed = false;
      return TEXT;
    });
    loadingText.catch(() => { loadingText = null; textFailed = true; });
    return loadingText;
  }

  /* What is loaded: the index (its commit), and the text: "none", "loading", "ready" or
     "failed". */
  function status() {
    return { index: DATA ? DATA.commit || "" : null, text: TEXT ? "ready" : loadingText ? "loading" : textFailed ? "failed" : "none",
      id: TEXT ? TEXT.id : null };
  }

  // ------------------------------------------------------------------ matching
  /* How well one word of the query matches the words of a result: a whole word of the
     title 3, the beginning of one 2; a whole word of the name 2, the beginning of one 1.
     A single letter matches only a whole word, and a number only a whole number (5.2 is
     not 5.21), though it can begin an MSC2020 code or a tag (46 begins 46B20). The label of
     a page begins the numbers of its statements (18A05.1 begins 18A05.1.3) and no other
     label (18A05.10). */
  function begins(t, w) {
    if (!w.startsWith(t)) return false;
    if (!/[a-z]/.test(t)) return /[a-z]/.test(w);
    return t.includes(".") ? w[t.length] === "." : t.length > 1;
  }
  function grade(t, list, whole, part) {
    let best = 0;
    for (const w of list) {
      if (w === t) return whole;
      if (best < part && begins(t, w)) best = part;
    }
    return best;
  }

  const CODE = /^\d\d(?:-|[a-z](?:\d|x)?)$/;   // the beginning of an MSC2020 code: 46-, 46B, 46B2

  /* A word of the query found only in the text of a statement counts 1.5 whole and 1 as a
     beginning, and only in the text of its proof 1 and 0.5: below its title and name. */
  function score(r, ts, q, via) {
    let s = r.w;
    for (const t of ts) {
      let g = Math.max(grade(t, r.k, 3, 2), grade(t, r.x, 2, 1));
      if (!g && r.tw) {
        g = grade(t, r.tw, 1.5, 1);
        if (g) via.text = true;
        else if (r.pw) { g = grade(t, r.pw, 1, 0.5); if (g) via.proof = true; }
        if (g) (via.words || (via.words = [])).push(t);
      }
      if (!g) return 0;
      s += g;
    }
    if (r.tag && r.tag === q) s += 100;
    if (r.tags && r.tags.includes(q)) s += 100;
    if (r.label && r.label === q) s += 100;
    if (r.code && r.code === q) s += 100;
    else if (r.type === "c" && CODE.test(q) && r.code.startsWith(q)) s += 3 + (r.rank <= 3 ? (3 - r.rank) * 0.3 : 0);
    if (r.num && ts.includes(r.num)) s += 15;
    return s - r.k.length * 0.02;
  }

  // Words of a question that name nothing: dropped when the query finds nothing with them.
  const SMALL = new Set(("a an and are as at by can define defined definition do does explain for from give how in " +
    "into is it its mean meaning me of on or show tell that the there to was what whats when where which who why with").split(" "));

  /* How many letters have to be changed, added, dropped or exchanged with the next to turn
     a into b, or most + 1 if more than most. */
  function distance(a, b, most) {
    if (Math.abs(a.length - b.length) > most) return most + 1;
    let before = [], last = Array.from({ length: b.length + 1 }, (_, i) => i);
    for (let i = 1; i <= a.length; i++) {
      const row = [i];
      for (let k = 1; k <= b.length; k++) {
        row[k] = Math.min(last[k] + 1, row[k - 1] + 1, last[k - 1] + (a[i - 1] === b[k - 1] ? 0 : 1));
        if (i > 1 && k > 1 && a[i - 1] === b[k - 2] && a[i - 2] === b[k - 1]) row[k] = Math.min(row[k], before[k - 2] + 1);
      }
      if (Math.min(...row) > most) return most + 1;
      before = last;
      last = row;
    }
    return last[b.length];
  }

  /* The words of the titles and names, and of the texts once they are read, with the number
     of results that have each. */
  let VOCABULARY = null, vocabularyOf = null;
  function vocabulary() {
    const of = TEXT || RECS;
    if (vocabularyOf === of) return VOCABULARY;
    VOCABULARY = [new Map(), new Map()];
    for (const r of RECS) {
      for (const w of new Set(r.k.concat(r.x))) VOCABULARY[0].set(w, (VOCABULARY[0].get(w) || 0) + 1);
      for (const w of r.tw || []) VOCABULARY[1].set(w, (VOCABULARY[1].get(w) || 0) + 1);
    }
    vocabularyOf = of;
    return VOCABULARY;
  }

  /* The word of ModernMath nearest to a word that begins none of its words: one change away,
     or two if it has eight letters or more; a word of a title or a name before one that is
     only in a text, then the commonest. The word itself if it is known, short or has none. */
  function nearest(t) {
    if (t.length < 4 || /[0-9]/.test(t)) return t;
    const lists = vocabulary();
    for (const list of lists) for (const w of list.keys()) if (w.startsWith(t)) return t;
    const most = t.length < 8 ? 1 : 2;
    for (let d = 1; d <= most; d++) {
      for (const list of lists) {
        let best = null, times = 0;
        for (const [w, n] of list) if (n > times && w.length > 3 && distance(t, w, d) <= d) { best = w; times = n; }
        if (best) return best;
      }
    }
    return t;
  }

  /* The queries to try in place of one that finds nothing, as lists of words. */
  function meant(ts) {
    const few = ts.filter((t) => !SMALL.has(t)), out = [];
    if (few.length && few.length < ts.length) out.push(few);
    const near = (few.length ? few : ts).map(nearest);
    if (near.join(" ") !== (few.length ? few : ts).join(" ")) out.push(near);
    return out;
  }

  /* The results of a query, best first: [{...record, score}]. If it finds nothing as it is
     written, those of the first of meant() that finds something, with that query as .query.
     So too for a query with small words that are found only inside texts, since they are in
     most texts ("what is a Polish group"); a question puts the definitions first. */
  function find(query, limit) {
    if (!RECS) return [];
    const q = String(query || "").trim().toLowerCase();
    const ts = words(q);
    const asked = /^(what|define|definition|meaning)$/.test(ts[0]) && ts.length > 1;
    const out = matches(q, ts, limit);
    if (!ts.length || out.some((r) => !r.via) || (out.length && !ts.some((t) => SMALL.has(t)))) return out;
    for (const other of meant(ts)) {
      const found = matches(other.join(" "), other, limit, asked);
      if (found.length) { found.query = other.join(" "); return found; }
    }
    return out;
  }

  function matches(q, ts, limit, asked) {
    if (!ts.length) return [];
    const out = [];
    for (const r of RECS) {
      const via = {};
      const s = score(r, ts, q, via);
      if (s > 0) out.push([asked && r.kind === "definition" && r.title ? s + 2 : s, r, via]);
    }
    out.sort((a, b) => b[0] - a[0] || a[1].order - b[1].order);
    return out.slice(0, limit || out.length).map(([s, r, via]) =>
      Object.assign({ score: s, via: via.proof ? "proof" : via.text ? "text" : "", vw: via.words || [] }, r));
  }

  // ------------------------------------------------------------------ links
  function u(path) { return ROOT + path; }

  /* Every view that shows a result: [[key, text, address]], the page first. */
  function links(r) {
    const d = r.d || DATA, out = [];
    if (r.type === "a") {
      const [slug, , code, intro] = d.areas[r.i];
      out.push(["read", "Introduction", u(intro)]);
      // An area with only an introduction has no graph or atlas sector.
      const populated = d.entries.some(e => e[3] === r.i && !e[8]);
      if (populated) out.push(["graph", "Dependency graph", u(`depgraph/${slug}/`)]);
      out.push(["msc", "In the tree", u(`msc/${code}/`)]);
      if (populated) out.push(["atlas", "In the atlas", u(`atlas/#area=${encodeURIComponent(slug)}`)]);
    } else if (r.type === "e") {
      const [stem, , , area, primary, , slug, page, , tag] = d.entries[r.i];
      const ar = d.areas[area];
      out.push(["read", "Read", u(slug)]);
      if (page) out.push(["latex", "LaTeX version", u(`latex/${page}.html`)]);
      if (tag) out.push(["tag", `Tag ${tag}`, u(`latex/tag/${tag}.html`)]);
      if (ar) out.push(["graph", "Dependency graph", u(`depgraph/${ar[0]}/#entry=${encodeURIComponent(stem)}`)]);
      if (primary) out.push(["msc", "In the tree", u(`msc/${primary}/`)]);
      out.push(["atlas", "In the atlas", u(`atlas/#entry=${encodeURIComponent(stem)}`)]);
    } else if (r.type === "s") {
      const [label, , , , tag, entry] = d.statements[r.i];
      const e = d.entries[entry] || [];
      const ar = d.areas[e[3]];
      out.push(["read", "Read", u(`${e[6] || ""}#${label.replace(":", "-").toLowerCase()}`)]);
      if (tag) out.push(["latex", `Tag ${tag}`, u(`latex/tag/${tag}.html`)]);
      out.push(["tree", "Proof tree", u(`proof-tree/#tree=${encodeURIComponent(label)}`)]);
      if (tag) out.push(["explore", "Explore", u(`explore/#tag=${encodeURIComponent(tag)}`)]);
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

  /* The words of a text around a word that a word of the query begins: the first place of
     the rarest such word in the text ("Pettis" rather than "theorem"). */
  function snippet(text, ts) {
    const re = /[\p{L}\p{N}]+/gu;
    const seen = new Map();   // word of the query -> [times found, first match]
    let m;
    while ((m = re.exec(text))) {
      for (const w of words(m[0])) {
        for (const t of ts) {
          if (w === t || (t.length > 1 && w.startsWith(t))) {
            const e = seen.get(t);
            if (e) e[0]++; else seen.set(t, [1, m]);
          }
        }
      }
    }
    let hit = null, fewest = Infinity;
    for (const [n, first] of seen.values()) if (n < fewest) { fewest = n; hit = first; }
    if (!hit) return "";
    const a = Math.max(0, hit.index - 70), b = Math.min(text.length, hit.index + hit[0].length + 110);
    let pre = text.slice(a, hit.index), post = text.slice(hit.index + hit[0].length, b);
    if (a > 0) pre = "…" + pre.replace(/^\S*\s/, "");
    if (b < text.length) post = post.replace(/\s\S*$/, "") + "…";
    return esc(pre) + "<mark>" + esc(hit[0]) + "</mark>" + esc(post);
  }

  /* One result as HTML: its name and title, where it lies, the words around a match in its
     text (with opts.query), and links to every view. */
  function html(r, opts) {
    opts = opts || {};
    let snip = "";
    if (r.via && opts.query) {
      const text = (r.via === "text" ? r.st : (r.pt || []).join(" ")) || "";
      const found = snippet(text, r.vw && r.vw.length ? r.vw : words(opts.query));   // the words found there
      if (found) snip = `<span class="mm-s-snip">${r.via === "proof" ? "<i>In its proof:</i> " : ""}${found}</span>`;
    }
    const ls = links(r);
    const main = primary(r, opts.here);
    const type = r.type === "a" ? "Area" : r.type === "e" ? "Page" : r.type === "c" ? "MSC2020" : "";
    const flag = r.flag ? `<span class="mm-s-flag mm-s-${r.flag}" title="${esc(FLAG[r.flag])}"></span>` : "";
    const title = r.type === "e" || r.type === "a" || !r.title ? "" : ` <span class="${r.type === "s" ? "mm-s-title" : ""}">${esc(r.title)}</span>`;
    const name = r.type === "a" ? esc(r.title) : r.type === "e" ? `${esc(r.name)} ${esc(r.title)}` : `<b>${esc(r.name)}</b>${title}`;
    const tgt = opts.target ? ` target="${esc(opts.target)}"` : "";
    return `<a class="mm-s-main" href="${esc(main)}"${tgt} tabindex="-1">${type ? `<span class="mm-s-type">${type}</span>` : ""}${flag}${name}` +
      `${r.main ? ' <span class="mm-s-badge">main result</span>' : ""}<span class="mm-s-sub">${esc(r.sub)}</span>${snip}</a>` +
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
.mm-s-snip{display:block;font-size:12.5px;margin-top:2px}
.mm-s-snip mark{background:#fff0a0;color:inherit;border-radius:2px;padding:0 1px}
html.dark .mm-s-snip mark{background:#5c4d12}
.mm-s-links{display:flex;flex-wrap:wrap;gap:1px 12px;margin-top:3px;font-size:12.5px}
.mm-s-links a{color:var(--mm-s-link)!important;text-decoration:none;white-space:nowrap}
.mm-s-links a:hover{text-decoration:underline}
.mm-s-flag{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:0;border:1px solid}
.mm-s-c{background:#8fd07e;border-color:#2f7d1f}.mm-s-p{background:#d7ecd0;border-color:#5a9a45}.mm-s-o{background:#fae0c8;border-color:#c4661f}
.mm-s-note{padding:8px 12px;color:var(--mm-s-soft)}
.mm-s-all{display:block;padding:8px 12px;border-top:1px solid var(--mm-s-rule);color:var(--mm-s-link)!important;text-decoration:none}
.mm-s-dialog{width:min(44rem,calc(100vw - 24px));max-height:min(80vh,44rem);margin:8vh auto auto;padding:12px;box-sizing:border-box;
 border:1px solid #c3cad1;border-radius:10px;background:#fff;color:#1f2933;font:15px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif;overflow:auto}
.mm-s-dialog::backdrop{background:rgba(10,18,30,.45)}
.mm-s-form{display:flex;gap:8px;margin:0}
.mm-s-form input{flex:1;min-width:0;font:inherit;font-size:16px;padding:8px 10px;border:1px solid #c3cad1;border-radius:6px;background:transparent;color:inherit}
.mm-s-dialog button{font:inherit;font-size:13px;color:inherit;background:none;border:1px solid #c3cad1;border-radius:6px;padding:4px 10px;cursor:pointer}
.mm-s-words{margin-top:10px}
.mm-s-into .mm-s-pop{position:static;max-height:none;margin-top:10px;border:0;border-radius:0;box-shadow:none}
@media (prefers-color-scheme: dark){html:not(.light) .mm-s-dialog{background:#1b1f24;color:#dde3e8;border-color:#333b44}}
html.dark .mm-s-dialog{background:#1b1f24;color:#dde3e8;border-color:#333b44}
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
    if (input.form) input.form.addEventListener("submit", (event) => {
      event.preventDefault();
      const query = input.value.trim();
      const url = query ? BASE + "#q=" + encodeURIComponent(query) : BASE;
      if (opts.target === "_top" && window.top !== window) window.top.location.href = url;
      else location.href = url;
    });
    style();
    boxes.push(input);
    const id = "mm-s-" + ++count;
    const pop = document.createElement("div");
    pop.className = "mm-s-pop";
    pop.id = id;
    pop.hidden = true;
    pop.setAttribute("role", "listbox");
    (opts.into || document.body).appendChild(pop);
    input.setAttribute("role", "combobox");
    input.setAttribute("aria-autocomplete", "list");
    input.setAttribute("aria-controls", id);
    input.setAttribute("aria-expanded", "false");
    input.setAttribute("autocomplete", "off");
    if (!input.getAttribute("placeholder")) input.setAttribute("placeholder", "Search ModernMath");
    let results = [], active = -1;

    function place() {
      const b = input.getBoundingClientRect();
      if (opts.into) return;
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
    /* retry false: after a failure to read the text, the results without it, and no new
       attempt until the next query. */
    function show(retry) {
      const q = input.value.trim();
      if (!q) { results = []; if (opts.onResults) opts.onResults([]); close(); return; }
      if (!RECS) {
        pop.innerHTML = '<div class="mm-s-note">Loading the index…</div>';
        open();
        load().then(show, (err) => { pop.innerHTML = `<div class="mm-s-note">${esc(err.message)}</div>`; });
        return;
      }
      if (!TEXT && retry !== false) {
        const again = (r) => () => { if (input.value.trim() && focused() === input) show(r); };
        loadText().then(again(), again(false));
      }
      const all = find(q);
      results = all.slice(0, 12);
      if (opts.onResults) opts.onResults(all);
      const instead = all.query ? `<div class="mm-s-note">Results for “${esc(all.query)}”</div>` : "";
      const more = `<a class="mm-s-all" href="${esc(BASE + "#q=" + encodeURIComponent(q))}"${opts.target ? ` target="${esc(opts.target)}"` : ""}>` +
        (all.length > results.length ? `All ${all.length} results for “${esc(q)}”` : "Open the search page") + " →</a>";
      pop.innerHTML = results.length
        ? `${instead}<ul>${results.map((r, i) => `<li class="mm-s-item" role="option" id="${id}-${i}" data-i="${i}">${html(r, Object.assign({ query: all.query || q }, opts))}</li>`).join("")}</ul>${more}`
        : `<div class="mm-s-note">${TEXT || textFailed ? `Nothing in ModernMath matches “${esc(q)}”. The search finds statements by title, tag, label, number, or text, pages, areas, and classes of MSC2020.` : "Reading the text of the statements…"}</div>${more}`;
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
        else if (!RECS) location.href = BASE + "#q=" + encodeURIComponent(input.value.trim());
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
    input.addEventListener("blur", () => setTimeout(() => { if (focused() !== input) close(); }, 150));
    window.addEventListener("resize", () => { if (!pop.hidden) place(); });
    window.addEventListener("scroll", () => { if (!pop.hidden) place(); }, true);
    return { show, close };
  }

  /* The element with the focus, within shadow roots too: the box of the MyST front page lives
     in one, where document.activeElement is only the element that holds it. */
  function focused() {
    let a = document.activeElement;
    while (a && a.shadowRoot && a.shadowRoot.activeElement) a = a.shadowRoot.activeElement;
    return a;
  }

  function auto() {
    for (const form of document.querySelectorAll("form.mm-search")) {
      const input = form.querySelector("input[type=search], input[name=q]");
      if (input) attach(input, { here: form.dataset.here || "read", target: form.dataset.target || "" });
    }
  }
  // ------------------------------------------------------------------ the dialog
  let dialog = null, passing = false;

  /* The search button of the theme of the MyST site, which opens the theme's own search. */
  function themeButton() { return document.querySelector("button.myst-search-bar"); }

  function openDialog() {
    if (!dialog) {
      style();
      dialog = document.createElement("dialog");
      dialog.className = "mm-s-dialog";
      dialog.setAttribute("aria-label", "Search ModernMath");
      dialog.innerHTML = `<form class="mm-s-form" action="${esc(BASE)}" role="search"><input type="search" ` +
        `placeholder="A title, a tag, Theorem 18A40.1.3, a page, an area, 46B20…" aria-label="Search ModernMath: statements, pages, areas, and classes of MSC2020">` +
        `<button type="button" class="mm-s-close">Close</button></form><div class="mm-s-into"></div>` +
        (themeButton() ? `<button type="button" class="mm-s-words">Search the words of the pages instead</button>` : "");
      document.body.appendChild(dialog);
      const input = dialog.querySelector("input");
      const box = attach(input, { into: dialog.querySelector(".mm-s-into"), onPick: () => { dialog.close(); return false; } });
      dialog.addEventListener("click", (ev) => { if (ev.target === dialog) dialog.close(); });   // outside it
      dialog.addEventListener("close", box.close);
      dialog.querySelector(".mm-s-close").addEventListener("click", () => dialog.close());
      const other = dialog.querySelector(".mm-s-words");
      if (other) other.addEventListener("click", () => {
        dialog.close();
        passing = true;
        try { themeButton().click(); } finally { passing = false; }
      });
    }
    if (!dialog.open) dialog.showModal();
    const input = dialog.querySelector("input");
    input.focus();
    input.select();
  }

  // Before the theme of the MyST site sees them: on the window, on the way down.
  window.addEventListener("keydown", (ev) => {
    if (String(ev.key).toLowerCase() !== "k" || !(ev.ctrlKey || ev.metaKey) || ev.shiftKey || ev.altKey) return;
    ev.preventDefault();
    ev.stopImmediatePropagation();
    openDialog();
  }, true);
  window.addEventListener("click", (ev) => {
    if (passing || !ev.target.closest || !ev.target.closest("button.myst-search-bar")) return;
    ev.preventDefault();
    ev.stopImmediatePropagation();
    openDialog();
  }, true);

  document.addEventListener("keydown", (ev) => {
    if (ev.key !== "/" || ev.ctrlKey || ev.metaKey || ev.altKey || !boxes.length) return;
    const a = focused();
    if (a && (a.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName))) return;
    const box = boxes.find((b) => b.offsetParent !== null);
    if (box) { ev.preventDefault(); box.focus(); box.select(); }
  });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", auto);
  else auto();

  window.MMSearch = { attach, open: openDialog, load, loadText, find, links, html, words, status, base: BASE, root: ROOT, data: () => DATA };
})();
