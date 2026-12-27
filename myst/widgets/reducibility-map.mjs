// The map of Borel reducibility (Figure fig:reducibility-map), interactively. Click a
// relation to see which relations of the map are Borel reducible to it, following the
// arrows down, and which it is Borel reducible to, following them up; the checkboxes
// hide the dashed arrows, whose strictness the entry does not assert, and the orange
// arrows, which rest on a preprint, together with the reductions that need them.
//
// Shown after the figure on both sites: by an anywidget directive that
// myst/tools/site_map.py adds on the MyST site, and by latex/tools/postprocess.py on
// the LaTeX site. It needs no data from the page. The positions, boxes and arrows are
// those of reducibility_map() in figures/make_borel_complexity.py; change both together.

const NS = "http://www.w3.org/2000/svg";
const W = 1000, H = 1040, BOX_H = 32;
// [id, x, y, box width, kind, label segments ("_" subscript, "^" superscript), name]
const NODES = [
  ["id1", 470, 1005, 60, "borel", ["id(1)"], "id(1)"],
  ["id2", 470, 955, 60, "borel", ["id(2)"], "id(2)"],
  ["id3", 470, 905, 60, "borel", ["id(3)"], "id(3)"],
  ["idN", 470, 855, 66, "borel", ["id(ℕ)"], "id(ℕ)"],
  ["id2N", 470, 800, 78, "borel", ["id(2", "^ℕ", ")"], "id(2^ℕ)"],
  ["Ew1", 950, 740, 62, "nonborel", ["E", "_ω₁"], "E_ω₁"],
  ["E0", 470, 740, 60, "borel", ["E", "_0"], "E₀"],
  ["E1", 70, 650, 60, "borel", ["E", "_1"], "E₁"],
  ["iso22", 160, 650, 60, "borel", ["≅", "_2", "^2"], "isomorphism of 2-local groups of rank 2"],
  ["iso23", 250, 650, 60, "borel", ["≅", "_2", "^3"], "isomorphism of 3-local groups of rank 2"],
  ["eqT", 440, 650, 60, "borel", ["≡", "_T"], "Turing equivalence"],
  ["min", 535, 650, 66, "borel", ["≅", "_min"], "conjugacy of minimal subshifts"],
  ["E0N", 660, 650, 60, "borel", ["E", "_0", "^ℕ"], "E₀^ℕ"],
  ["l1", 800, 650, 60, "borel", ["E", "_ℓ¹"], "E_ℓ¹"],
  ["iso2", 205, 590, 60, "borel", ["≅", "_2"], "isomorphism of torsion-free abelian groups of rank at most 2"],
  ["c0", 680, 590, 60, "borel", ["E", "_c₀"], "E_c₀"],
  ["l2", 800, 590, 60, "borel", ["E", "_ℓ²"], "E_ℓ²"],
  ["iso3", 205, 535, 60, "borel", ["≅", "_3"], "isomorphism of torsion-free abelian groups of rank at most 3"],
  ["Einf", 330, 480, 60, "borel", ["E", "_∞"], "E_∞"],
  ["QI", 200, 370, 64, "borel", ["∼", "_QI"], "quasi-isometry of finitely generated groups"],
  ["VI", 80, 425, 52, "borel", ["≈"], "virtual isomorphism of finitely generated groups"],
  ["EinfN", 520, 425, 66, "borel", ["E", "_∞", "^ℕ"], "E_∞^ℕ"],
  ["plus", 450, 370, 60, "borel", ["=", "^+"], "=⁺"],
  ["plus2", 450, 315, 60, "borel", ["=", "^2+"], "=²⁺"],
  ["CMS", 330, 315, 74, "open", ["≅", "_CMS"], "conjugacy of Cantor minimal systems"],
  ["meas", 820, 315, 60, "borel", ["≡", "_m"], "measure equivalence"],
  ["plus3", 450, 260, 60, "borel", ["=", "^3+"], "=³⁺"],
  ["graphs", 500, 205, 236, "nonborel", ["≅", "_graphs", " ∼ ≅", "_LO", " ∼ ≅", "_TFA"], "isomorphism of countable graphs, linear orders, and torsion-free abelian groups"],
  ["iso0", 520, 150, 58, "nonborel", ["≅", "_i", "^0"], "isometry of zero-dimensional Polish metric spaces"],
  ["Elinf", 120, 95, 66, "borel", ["E", "_ℓ∞"], "E_ℓ∞"],
  ["orb", 640, 95, 60, "nonborel", ["E", "_orb"], "E_orb"],
  ["Sig", 900, 40, 66, "nonborel", ["E", "_Σ¹₁"], "the complete analytic equivalence relation E_Σ¹₁"]
];
const EDGES = [
  ["id1", "id2", "s"],
  ["id2", "id3", "s"],
  ["id3", "idN", "s"],
  ["idN", "id2N", "s"],
  ["id2N", "E0", "s"],
  ["idN", "Ew1", "s"],
  ["Ew1", "Sig", "s"],
  ["E0", "iso22", "s"],
  ["E0", "iso23", "s"],
  ["iso22", "iso2", "s"],
  ["iso23", "iso2", "s"],
  ["iso2", "iso3", "s"],
  ["iso3", "Einf", "s"],
  ["E0", "eqT", "s"],
  ["eqT", "Einf", "n"],
  ["E0", "min", "n"],
  ["min", "Einf", "n"],
  ["E0", "E1", "s"],
  ["E1", "VI", "s"],
  ["Einf", "VI", "s"],
  ["VI", "Elinf", "s"],
  ["E0", "QI", "n"],
  ["QI", "Elinf", "n"],
  ["Einf", "QI", "p"],
  ["E1", "QI", "p"],
  ["VI", "QI", "p"],
  ["E0", "E0N", "s"],
  ["E0N", "c0", "s"],
  ["E0N", "EinfN", "n"],
  ["Einf", "EinfN", "s"],
  ["EinfN", "plus", "n"],
  ["plus", "plus2", "s"],
  ["plus2", "plus3", "s"],
  ["plus3", "graphs", "s"],
  ["plus", "meas", "n"],
  ["plus", "CMS", "n"],
  ["CMS", "graphs", "n"],
  ["E0", "l1", "s"],
  ["l1", "l2", "s"],
  ["l2", "orb", "s"],
  ["l2", "Elinf", "s"],
  ["c0", "orb", "s"],
  ["graphs", "iso0", "s"],
  ["iso0", "orb", "n"],
  ["orb", "Sig", "s"],
  ["Elinf", "Sig", "s"],
  ["meas", "Sig", "s"]
];

// Bend points of the arrows that would otherwise cross a box (MAP_ROUTES in the script).
const ROUTES = { "l2>Elinf": [[730, 140]], "E0>QI": [[360, 695]] };

function el(tag, attrs, parent) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (parent) parent.appendChild(e);
  return e;
}

function label(parent, x, y, segs, fill) {
  const t = el("text", { x, y, "text-anchor": "middle", "font-size": 17, fill }, parent);
  for (const s of segs) {
    const sp = el("tspan", {}, t);
    if (s[0] === "_" || s[0] === "^") {
      sp.setAttribute("baseline-shift", s[0] === "_" ? "sub" : "super");
      sp.setAttribute("font-size", 12);
      sp.textContent = s.slice(1);
    } else {
      if (s === "E") sp.setAttribute("font-style", "italic");
      sp.textContent = s;
    }
  }
  return t;
}

function render({ el: host }) {
  const root = host.attachShadow ? host.attachShadow({ mode: "open" }) : host;
  root.innerHTML = `
    <style>
      :host { display: block; }
      .box { font-family: inherit; font-size: 15px; line-height: 1.45; color: var(--ink);
             border: 1px solid var(--rule); border-radius: 6px; padding: .6em .9em .8em;
             background: var(--bg); max-width: 760px; margin: 0 auto; box-sizing: border-box; }
      .box.light { --ink: #25303b; --soft: #5d6873; --rule: #d9dde0; --bg: #fafbfc;
                   --borel: #dbe6f7; --borel-edge: #2f63b8; --non: #eceef0; --open: #ffffff;
                   --pre: #c4661f; --down: #2f63b8; --up: #c4661f; --faint: #c9ced3; }
      .box.dark  { --ink: #dde3e8; --soft: #a8b2bb; --rule: #3a4550; --bg: #1c2127;
                   --borel: #253246; --borel-edge: #7fa8ea; --non: #2a3038; --open: #1c2127;
                   --pre: #f0a060; --down: #7fa8ea; --up: #f0a060; --faint: #3f4852; }
      .head { color: var(--soft); font-size: 14px; margin-bottom: .2em; }
      svg { width: 100%; height: auto; display: block; user-select: none; }
      g.node { cursor: pointer; }
      g.node:focus { outline: none; }
      g.node:focus rect { stroke-width: 3; }
      .row { display: flex; gap: 1.2em; align-items: center; margin-top: .3em; flex-wrap: wrap;
             font-size: 14px; color: var(--soft); }
      label { cursor: pointer; }
      button { font: inherit; font-size: 14px; color: var(--ink); background: var(--bg);
               border: 1px solid var(--rule); border-radius: 4px; padding: .1em .5em; cursor: pointer; }
      .out { color: var(--soft); font-size: 14px; min-height: 3em; margin-top: .4em; }
    </style>
    <div class="box light">
      <div class="head">Interactive version: click a relation to mark, in blue, the relations of the
        map that are Borel reducible to it and, in orange, those it is Borel reducible to.</div>
      <div class="row">
        <label><input type="checkbox" id="pre" checked> arrows resting on a preprint</label>
        <label><input type="checkbox" id="dash" checked> dashed arrows</label>
        <button id="clear" type="button">Clear</button>
      </div>
      <svg viewBox="0 0 ${W} ${H}" role="group" aria-label="A map of Borel reducibility"></svg>
      <div class="out" aria-live="polite"></div>
    </div>`;
  const box = root.querySelector(".box");
  const svg = root.querySelector("svg");
  const out = root.querySelector(".out");
  const pre = root.querySelector("#pre"), dash = root.querySelector("#dash");
  const colour = (name) => getComputedStyle(box).getPropertyValue(name).trim();
  const byId = Object.fromEntries(NODES.map((n) => [n[0], n]));
  let picked = null;

  function edges() {
    return EDGES.filter(([, , st]) => (st !== "p" || pre.checked) && (st !== "n" || dash.checked));
  }
  function closure(start, forward) {
    const seen = new Set([start]), stack = [start], es = edges();
    while (stack.length) {
      const v = stack.pop();
      for (const [a, b] of es) {
        const [from, to] = forward ? [a, b] : [b, a];
        if (from === v && !seen.has(to)) { seen.add(to); stack.push(to); }
      }
    }
    seen.delete(start);
    return seen;
  }
  function clip(a, b) {
    const [, x1, y1, w1] = byId[a], [, x2, y2, w2] = byId[b];
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
    const c = (w) => Math.min(ux ? (w / 2) / Math.abs(ux) : 1e9, uy ? (BOX_H / 2) / Math.abs(uy) : 1e9) + 3;
    return [x1 + ux * c(w1), y1 + uy * c(w1), x2 - ux * (c(w2) + 1), y2 - uy * (c(w2) + 1)];
  }
  function cut(k, p, q, extra) {
    const w = byId[k][3], dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy);
    const ux = dx / L, uy = dy / L;
    const c = Math.min(ux ? (w / 2) / Math.abs(ux) : 1e9, uy ? (BOX_H / 2) / Math.abs(uy) : 1e9) + 3 + extra;
    return [p[0] + ux * c, p[1] + uy * c];
  }

  function update() {
    svg.textContent = "";
    const ink = colour("--ink"), faint = colour("--faint"), preC = colour("--pre");
    const defs = el("defs", {}, svg);
    for (const [id, c] of [["a-ink", ink], ["a-pre", preC], ["a-faint", faint]]) {
      const m = el("marker", { id, viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7,
                               orient: "auto-start-reverse" }, defs);
      el("path", { d: "M0,0 L10,5 L0,10 z", fill: c }, m);
    }
    const down = picked ? closure(picked, false) : null, up = picked ? closure(picked, true) : null;
    const lit = (k) => !picked || k === picked || down.has(k) || up.has(k);
    for (const [a, b, st] of edges()) {
      const on = !picked || ((a === picked || down.has(a)) && (b === picked || down.has(b))) ||
                 ((a === picked || up.has(a)) && (b === picked || up.has(b)));
      const c = !on ? faint : st === "p" ? preC : ink;
      const style = { stroke: c, "stroke-width": st === "p" ? 1.6 : 1.3,
                      "stroke-dasharray": st === "n" ? "5 4" : "none",
                      "marker-end": `url(#${!on ? "a-faint" : st === "p" ? "a-pre" : "a-ink"})` };
      const via = ROUTES[`${a}>${b}`];
      if (via) {
        const pa = [byId[a][1], byId[a][2]], pb = [byId[b][1], byId[b][2]];
        const pts = [cut(a, pa, via[0], 0), ...via, cut(b, pb, via[via.length - 1], 1)];
        el("polyline", { points: pts.map(([x, y]) => `${x},${y}`).join(" "), fill: "none", ...style }, svg);
        continue;
      }
      const [x1, y1, x2, y2] = clip(a, b);
      el("line", { x1, y1, x2, y2, ...style }, svg);
    }
    for (const [k, x, y, w, kind, segs, name] of NODES) {
      const g = el("g", { class: "node", tabindex: 0, role: "button", "aria-label": name }, svg);
      const fill = colour(kind === "borel" ? "--borel" : kind === "open" ? "--open" : "--non");
      let stroke = kind === "borel" ? colour("--borel-edge") : colour("--soft"), sw = 1.2;
      if (picked && k === picked) { stroke = ink; sw = 3; }
      else if (picked && down.has(k)) { stroke = colour("--down"); sw = 2.6; }
      else if (picked && up.has(k)) { stroke = colour("--up"); sw = 2.6; }
      el("rect", { x: x - w / 2, y: y - BOX_H / 2, width: w, height: BOX_H, rx: 7, fill, stroke,
                   "stroke-width": sw, opacity: lit(k) ? 1 : 0.35 }, g);
      const t = label(g, x, y + 6, segs, ink);
      if (!lit(k)) t.setAttribute("opacity", 0.35);
      const choose = () => { picked = picked === k ? null : k; update(); };
      g.addEventListener("click", choose);
      g.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); choose(); } });
    }
    if (!picked) {
      out.textContent = "No relation selected.";
    } else {
      const n = byId[picked][6], d = down.size, u = up.size;
      out.textContent = `${d} relation${d === 1 ? " is" : "s are"} shown Borel reducible to ${n}, ` +
        `and ${n} is shown Borel reducible to ${u} relation${u === 1 ? "" : "s"}` +
        (pre.checked ? "" : ", without the results of the preprint") + ".";
    }
  }
  pre.addEventListener("change", update);
  dash.addEventListener("change", update);
  root.querySelector("#clear").addEventListener("click", () => { picked = null; update(); });
  function theme() {
    const dark = document.documentElement.classList.contains("dark");
    box.classList.toggle("dark", dark); box.classList.toggle("light", !dark);
    update();
  }
  new MutationObserver(theme).observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  theme();
}

export default { render };
