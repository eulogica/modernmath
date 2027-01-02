"use strict";
// Build the two incidence lists once. Every traversal works on declared pairs.
function graphIndex(data) {
  if (data.format !== 2) throw Error("Unsupported graph version");
  const before = new Map(),
    after = new Map(),
    evidence = new Map(),
    routes = new Map(),
    byPage = new Map();
  for (const [t, node] of Object.entries(data.nodes)) {
    before.set(t, []);
    after.set(t, []);
    if (!byPage.has(node.page)) byPage.set(node.page, []);
    byPage.get(node.page).push(t);
    if (node.page >= 0) evidence.set(t + "/S", node);
  }
  for (const p of data.proofs) {
    const key = p.target + "/P" + p.index;
    if (
      !before.has(p.target) ||
      !Number.isSafeInteger(p.index) ||
      p.index < 1 ||
      !Number.isSafeInteger(p.route) ||
      p.route < 1 ||
      evidence.has(key)
    )
      throw Error("Invalid proof grouping for " + key);
    evidence.set(key, p);
    if (!routes.has(p.target)) routes.set(p.target, new Map());
    const groups = routes.get(p.target);
    if (!groups.has(p.route)) groups.set(p.route, []);
    groups.get(p.route).push(p);
  }
  for (const edge of data.edges) {
    for (const role of edge[2]) {
      if (role !== "S" && !evidence.has(edge[1] + "/" + role))
        throw Error("Missing proof record for " + edge[1] + "/" + role);
    }
    before.get(edge[1]).push(edge);
    after.get(edge[0]).push(edge);
  }
  // Only complete routes may be selected. Old P1/P2 URLs refer to individual
  // blocks and must never drop the other components of the same proof.
  function selection(target, role) {
    if (role === "S" || role === "P") return role;
    const groups = routes.get(target);
    if (groups?.size > 1 && /^R[1-9]\d*$/.test(role) && groups.has(+role.slice(1))) return role;
    return "all";
  }
  // A route includes the statement and every component assigned to the route.
  // Further prerequisites contribute the union of their own recorded routes.
  function includes(t, r, role, target) {
    if (role === "S" || role === "P") return r[0] === role;
    if (role === "all" || t !== target || r === "S") return true;
    return role === "R" + evidence.get(t + "/" + r).route;
  }
  function accept([, t, roles], role, target) {
    return role === "all" || roles.some((r) => includes(t, r, role, target));
  }
  function reach(t, forward, role = "all", known = new Set()) {
    role = selection(t, role);
    const distance = new Map([[t, 0]]),
      q = [t];
    for (const u of q) {
      if (u !== t && known.has(u)) continue;
      for (const e of (forward ? after : before).get(u)) {
        const v = e[forward ? 1 : 0];
        if (!distance.has(v) && accept(e, role, t)) {
          distance.set(v, distance.get(u) + 1);
          q.push(v);
        }
      }
    }
    distance.delete(t);
    return distance;
  }
  function path(start, end, role = "all", skipDirect = false) {
    if (!after.has(start) || !before.has(end)) return null;
    role = selection(end, role);
    const q = [start],
      prev = new Map([[start, null]]);
    for (const u of q) {
      if (u === end) {
        const route = [];
        for (let v = u; v !== start; v = prev.get(v)[0]) route.push(prev.get(v));
        return route.reverse();
      }
      for (const e of after.get(u)) {
        if (prev.has(e[1]) || !accept(e, role, end)) continue;
        if (skipDirect && u === start && e[1] === end) continue;
        prev.set(e[1], e);
        q.push(e[1]);
      }
    }
    return null;
  }
  // Citations and correspondences are evidence about a statement. Never
  // traverse them or count them as prerequisite or impact edges.
  function byTarget(records = []) {
    const index = new Map();
    for (const r of records) {
      if (!index.has(r.target)) index.set(r.target, []);
      index.get(r.target).push(r);
    }
    return index;
  }
  return {
    before,
    after,
    evidence,
    byPage,
    routes,
    selection,
    includes,
    reach,
    path,
    accept,
    external: byTarget(data.externalResults),
    formal: byTarget(data.formalLinks),
  };
}
if (typeof module !== "undefined") module.exports = { graphIndex };

function explorer(data, offline) {
  const { nodes: N, pages: P, edges: E } = data,
    $ = (id) => document.getElementById(id);
  const g = graphIndex(data),
    known = new Set(),
    home = offline ? "https://modernmath.com/" : "../";
  const labels = new Map(Object.values(N).map((n) => [n.label, n.tag]));
  const pilot = data.scope === "pilot";
  let tag,
    view,
    role,
    inputOffset = 0,
    userOffset = 0,
    impactOffset = 0,
    chosenStart = "",
    pageLimit = 12,
    subject = "",
    secondary = true;
  const h = (s) =>
    String(s)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
  const title = (t) => h(N[t].name) + (N[t].titleGiven ? "" : "*");
  const code = (r) => (!r.includes("S") ? "P" : r.length === 1 ? "S" : "B");
  function what(t, r) {
    if (r === "S") return "Statement";
    const p = g.evidence.get(t + "/" + r);
    const groups = g.routes.get(t),
      parts = groups.get(p.route);
    if (groups.size === 1 && parts.length === 1) return "Proof";
    return [
      groups.size > 1 ? "Route " + p.route : "",
      parts.length > 1 ? "Part " + (parts.indexOf(p) + 1) : "",
    ]
      .filter(Boolean)
      .join(" · ");
  }
  const pick = (t) => `<button class="pill" data-go="${t}">${t} · ${title(t)}</button>`;
  const link = (url, label) =>
    `<a target="_blank" rel="noopener noreferrer" href="${h(url)}">${h(label)} ↗</a>`;
  const evidence = (t, r) => {
    const n = g.evidence.get(t + "/" + r);
    return link(P[n.page].source + "#L" + n.line, what(t, r) + " · L" + n.line);
  };
  function related(t) {
    const external = g.external.get(t) || [],
      formal = g.formal.get(t) || [];
    if (!external.length && !formal.length) return "";
    return `<details id="evidence"><summary>External results (${external.length}) · Formal correspondences (${formal.length})</summary>
      <p>These records are separate from the declared graph. See the ${link(N[t].href, "tag page")} for the bibliography, coverage and review status.</p>
      ${
        external.length
          ? `<h3>External results</h3><ul>${external
              .map(({ index, key, locator }) => {
                const r = index === 0 ? "S" : "P" + index;
                return `<li>${h(key)} · ${h(locator)} · ${evidence(t, r)}</li>`;
              })
              .join("")}</ul>`
          : ""
      }
      ${
        formal.length
          ? `<h3>Formal correspondences</h3><ul>${formal
              .map(
                ({ source, decls, match, note }) => `<li>${h(source)} · <code>${decls.map(h).join(", ")}</code> · ${h(match)}${decls.length > 1 ? " (jointly)" : ""}${note ? " · " + h(note) : ""}</li>`,
              )
              .join("")}</ul>`
          : ""
      }
    </details>`;
  }
  function go(t, v = view, r = role) {
    if (!Object.hasOwn(N, t)) return;
    const hash = "#tag=" + t + "&view=" + v + "&role=" + r;
    if (location.hash === hash) render();
    else location.hash = hash;
  }
  function node(t, r, root = false, consumer = tag) {
    const type = root ? "div" : "button";
    return `<${type} class="node ${root ? "root" : ""}" ${root ? 'id="root"' : `data-go="${t}" data-edge="${code(r)}"`}>
      <span class="meta"><span class="tag">${t}</span>${root ? "" : `<em class="role${code(r)}">${r.map((v) => what(consumer, v)).join(" + ")}</em>`}</span>
      <strong>${title(t)}</strong>${N[t].page < 0 ? '<span class="small">Boundary reference</span>' : ""}</${type}>`;
  }
  function draw() {
    if (!$("lines") || innerWidth <= 760) return;
    let svg = $("lines"),
      box = $("flow").getBoundingClientRect(),
      rt = $("root").getBoundingClientRect();
    svg.setAttribute("width", box.width);
    svg.setAttribute("height", box.height);
    let s = "<defs>";
    let cs = { S: "#086e64", P: "#785196", B: "#945010" };
    for (let k of Object.keys(cs))
      s +=
        '<marker id="a' +
        k +
        '" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="' +
        cs[k] +
        '"/></marker>';
    s += "</defs>";
    document.querySelectorAll("[data-edge]").forEach((n) => {
      let a = n.getBoundingClientRect(),
        k = n.dataset.edge;
      let left = a.left < rt.left,
        f = left ? a : rt,
        g = left ? rt : a,
        x = f.right - box.left,
        y = f.top + f.height / 2 - box.top,
        u = g.left - box.left - 3,
        v = g.top + g.height / 2 - box.top;
      let d =
        "M" +
        x +
        "," +
        y +
        " C" +
        (x + (u - x) * 0.48) +
        "," +
        y +
        " " +
        (u - (u - x) * 0.48) +
        "," +
        v +
        " " +
        u +
        "," +
        v;
      s +=
        '<path d="' +
        d +
        '" fill="none" stroke="' +
        cs[k] +
        '" stroke-width="' +
        (k === "B" ? 3.6 : 2) +
        '" stroke-dasharray="' +
        (k === "P" ? "5 3" : "none") +
        '" marker-end="url(#a' +
        k +
        ')"/>';
      if (k === "B") s += '<path d="' + d + '" fill="none" stroke="white" stroke-width="1.4"/>';
    });
    svg.innerHTML = s;
  }
  function filterNote() {
    if (role === "S" || role === "P")
      return `Partial view. Only ${role === "S" ? "statement" : "proof"} uses are followed at every step. Choose all direct links for the full list.`;
    if (role.startsWith("R"))
      return `Route ${role.slice(1)} includes the statement and all parts of this route. Further prerequisites include all recorded routes.`;
    const groups = g.routes.get(tag);
    if (groups?.size > 1)
      return `This view combines ${groups.size} alternative proof routes. Choose a single route under Dependencies to narrow the reading list.`;
    if (groups?.get(1)?.length > 1)
      return `One proof in ${groups.get(1).length} complementary parts. The complete result needs every part.`;
    return "";
  }
  function components() {
    if (N[tag].proofCount < 2 || role === "S") return "";
    const groups = g.routes.get(tag);
    const box = (p) => {
      const key = "P" + p.index;
      const inputs = g.before.get(tag).filter(([, , roles]) => roles.includes(key));
      return `<article class="tile" data-component="${p.index}">
        <div class="small">${evidence(tag, key)}</div>
        ${p.title ? `<h3>${h(p.title)}</h3>` : ""}
        <div class="routebox">${inputs.map(([t]) => pick(t)).join("") || "No declared input for this part."}</div>
      </article>`;
    };
    return `<div id="components">${[...groups]
      .map(([route, parts]) => {
        if (role.startsWith("R") && role !== "R" + route) return "";
        const heading = groups.size > 1 ? "Route " + route : "Proof";
        return `<div class="parts"><h3>${heading} · ${parts.length > 1 ? "all " + parts.length + " parts required" : "one part"}</h3>
        <div class="grid">${parts.map(box).join("")}</div></div>`;
      })
      .join("")}</div>`;
  }
  // Bound the number of SVG paths and buttons even for very large collections.
  function pager(kind, offset, count, size) {
    if (count <= size) return "";
    const end = Math.min(offset + size, count);
    return `<div class="pager" data-list="${kind}">
      <button class="bare" data-offset="${offset - size}" ${offset ? "" : "disabled"}>Previous</button>
      <span class="small">${offset + 1}–${end} of ${count}</span>
      <button class="bare" data-offset="${end}" ${end === count ? "disabled" : ""}>Next</button>
    </div>`;
  }
  function displayedRoles(t, roles) {
    return roles.filter((r) => g.includes(t, r, role, tag));
  }
  function flow() {
    const allowed = (e) => g.accept(e, role, tag);
    const ins = g.before.get(tag).filter(allowed),
      outs = g.after.get(tag).filter(allowed);
    const hidden = g.before.get(tag).length + g.after.get(tag).length - ins.length - outs.length;
    const col = (name, arr, i, z) => {
      const offset = i ? userOffset : inputOffset;
      const cards = arr
        .slice(offset, offset + 6)
        .map((e) => node(e[i], displayedRoles(e[1], e[2]), false, e[1]))
        .join("");
      return `<div class="col"><div class="cap">${name} · ${arr.length}</div>
        <div class="stack">${cards || `<div class="zero">${z}</div>`}
        ${pager(i ? "users" : "inputs", offset, arr.length, 6)}</div></div>`;
    };
    const note = filterNote();
    $("content").innerHTML =
      '<section class="panel"><div class="bar"><div class="legend"><span><i class="key"></i>Statement</span><span><i class="key pr"></i>Proof</span><span><i class="key bo"></i>Both</span></div><label class="small">Show <select id="filter"><option value="all">All direct links</option><option value="S">In statement</option><option value="P">In proof</option></select></label></div>' +
      (note ? `<p class="note">${note}</p>` : "") +
      '<div id="flow"><svg id="lines" aria-hidden="true"></svg>' +
      col("Prerequisites", ins, 0, N[tag].page < 0 ? "Outside this selection." : "No matching input here.") +
      '<div class="col"><div class="cap">Selected statement</div><div class="stack">' +
      node(tag, [], true) +
      "</div></div>" +
      col("Used by", outs, 1, "No matching use on these pages.") +
      '</div><p class="small">Arrows point from a prerequisite to the result using it. Select a neighbouring card to move the focus. Roles follow the current filter. ' +
      (hidden ? hidden + " links filtered out." : "") +
      "</p>" +
      components() +
      '</section><section class="panel" id="route"><h2>Why is this needed?</h2><p class="small">Find a shortest directed path to ' +
      tag +
      ' with the selected filter. Open a role to inspect the source.</p><form id="pathform" class="routebox"><label for="start" class="small">From tag</label><input id="start" required maxlength="4" minlength="4"><button class="bare pathgo">Trace path</button></form><div id="answer" aria-live="polite"></div></section>';
    const groups = g.routes.get(tag);
    if (groups?.size > 1)
      for (const route of groups.keys())
        $("filter").add(new Option("Statement and route " + route, "R" + route));
    $("filter").value = role;
    $("filter").onchange = (e) => go(tag, view, e.target.value);
    $("start").value = chosenStart || (tag === "93IN" ? "93G3" : tag === "93KG" ? "93IM" : ins[0]?.[0] || "");
    $("pathform").onsubmit = (e) => {
      e.preventDefault();
      chosenStart = $("start").value.trim().toUpperCase();
      trace();
    };
    if ($("start").value) trace();
    requestAnimationFrame(draw);
  }
  const area = (t) => (N[t].page < 0 ? "Boundary reference" : h(P[N[t].page].short));
  function read() {
    const full = g.reach(tag, false, role),
      remain = g.reach(tag, false, role, known);
    let rows = data.order.filter((t) => remain.has(t));
    let open = rows.filter((t) => !known.has(t)),
      boundary = open.filter((t) => N[t].page < 0);
    $("content").innerHTML =
      '<section class="panel"><div class="bar"><h2>Before ' +
      tag +
      '</h2><button id="reset" class="bare">Reset known items</button><button class="bare" id="print">Print list</button></div><p class="note"><b>' +
      open.length +
      " left</b> of " +
      full.size +
      " distinct prerequisites in this view. " +
      boundary.length +
      ' open boundary references. Marking a result known collapses its prerequisites unless another route needs them.</p><p class="hint">One possible order from the declared dependencies. ' +
      (filterNote() || "Includes all recorded proof inputs.") +
      ' Shared results appear once. Reading choices last until you close or reload this file.</p><div class="rows">' +
      rows
        .map(
          (t, i) =>
            '<div class="row ' +
            (known.has(t) ? "done" : "") +
            '"><span class="tag">' +
            t +
            '</span><button class="link" data-go="' +
            t +
            '">' +
            title(t) +
            ' <span class="small"> · ' +
            area(t) +
            '</span></button><label class="small"><input type="checkbox" data-known="' +
            t +
            '" ' +
            (known.has(t) ? "checked" : "") +
            "> Known</label></div>",
        )
        .join("") +
      '</div><p class="hint">' +
      (N[tag].page < 0
        ? "This item lies outside the seven source pages. Its inputs are unknown here."
        : "Then read " + tag + " · " + title(tag) + ".") +
      "</p></section>";
    $("print").onclick = () => window.print();
    $("reset").onclick = () => {
      known.clear();
      read();
    };
    document.querySelectorAll("[data-known]").forEach(
      (box) =>
        (box.onchange = () => {
          let t = box.dataset.known;
          box.checked ? known.add(t) : known.delete(t);
          read();
          document.querySelector('[data-known="' + t + '"]')?.focus({ preventScroll: true });
        }),
    );
  }

  function trace() {
    const t = $("start").value.trim().toUpperCase(),
      path = g.path(t, tag, role);
    const second = path?.length === 1 && g.path(t, tag, role, true);
    function route(edges, name) {
      return `<div class="routebox"><b class="small">${name}</b>${pick(t)}${edges
        .map(
          ([, b, roles]) =>
            `<span>→ ${displayedRoles(b, roles)
              .map((r) => evidence(b, r))
              .join(" + ")} →</span>${pick(b)}`,
        )
        .join("")}</div>`;
    }
    $("answer").innerHTML = !path
      ? '<p class="hint">' +
        (!Object.hasOwn(N, t)
          ? "Unknown tag in this collection."
          : role !== "all" && g.path(t, tag)
            ? "The filter hides every path. Choose all direct links to see one."
            : "No directed path in this collection.") +
        "</p>"
      : !path.length
        ? '<p class="hint">This is already the selected tag.</p>'
        : route(path, path.length === 1 ? "Direct" : "Shortest") +
          (second ? route(second, "Another route") : "");
  }
  function impact() {
    const users = g.reach(tag, true),
      all = [...users];
    const pageCount = new Set(all.map(([t]) => N[t].page)).size;
    const direct = g.after.get(tag).length;
    $("content").innerHTML = `<section class="panel"><div class="bar"><h2>What uses ${tag}?</h2>
       <span class="small">${direct} direct · ${users.size - direct} indirect only · ${pageCount} pages</span></div>
       <p class="note">These ${users.size} statements are candidates for rechecking. Distance counts links along a shortest path.
       This view includes all declared uses across areas, proof parts and alternative routes, regardless of the filter under Dependencies.</p>
       ${users.size > 20 ? '<div class="routebox"><label for="find-user">Find a user</label><input id="find-user" type="search" placeholder="Tag, title or MSC code"></div>' : ""}
       <div id="users"></div></section>`;
    const search = $("find-user");
    function list() {
      const q = search?.value.trim().toLowerCase();
      const rows = q ? all.filter(([t]) => matches(t, q)) : all;
      $("users").innerHTML = `${!rows.length && q ? "<p>No users match this search.</p>" : ""}
       ${rows
         .slice(impactOffset, impactOffset + 20)
         .map(
           ([t, d]) => `<div class="row"><b class="tag">${t}</b>
       <button class="link" data-go="${t}">${title(t)} <span class="small">· ${area(t)}</span></button>
       <button class="bare" data-trace="${t}">Trace ${d === 1 ? "direct use" : d + " steps"}</button></div>`,
         )
         .join("")}
       ${pager("impact", impactOffset, rows.length, 20)}`;
    }
    if (search)
      search.oninput = () => {
        impactOffset = 0;
        list();
      };
    $("users").onclick = (e) => {
      const b = e.target.closest("[data-offset]");
      if (!b) return;
      e.stopPropagation();
      impactOffset = +b.dataset.offset;
      list();
      $("users").querySelector(".link")?.focus();
    };
    list();
  }
  function map() {
    const codes = new Set(P.flatMap((p) => [p.msc, ...p.secondary]));
    const pages = P.map((p, i) => [p, i]).filter(
      ([p]) => !subject || p.msc === subject || (secondary && p.secondary.includes(subject)),
    );
    $("content").innerHTML =
      `<section class="panel"><div class="bar"><h2>Browse by subject</h2><div class="flex">
      <label>MSC <select id="subject"><option value="">All</option>${[...codes]
        .sort()
        .map((c) => `<option>${h(c)}</option>`)
        .join("")}</select></label>
      <label><input type="checkbox" id="secondary" ${secondary ? "checked" : ""}> Include secondary</label></div></div>
      <p class="small">${pages.length} pages · Select a tag to read its dependencies. Blue squares mark definitions, ochre marks remarks and examples.</p>
      <div class="grid">${pages
        .slice(0, pageLimit)
        .map(
          ([p, i]) => `<article class="tile ${N[tag].page === i ? "active" : ""}">
        <div class="cap">${h(p.code)} · ${g.byPage.get(i)?.length || 0} statements</div>
        <h3>${link(p.url, p.title)}</h3><div class="small">${p.secondary.length ? "Also " + h(p.secondary.join(", ")) : ""}</div>
        <div class="dots">${(g.byPage.get(i) || [])
          .map(
            (
              t,
            ) => `<button class="dot ${t === tag ? "sel" : N[t].kind === "definition" ? "d" : ["remark", "example"].includes(N[t].kind) ? "r" : ""}"
          title="${title(t)}" aria-label="${t} · ${title(t)}" data-go="${t}">${t}</button>`,
          )
          .join("")}</div></article>`,
        )
        .join("")}</div>
      ${pages.length > pageLimit ? `<button class="bare" data-more>Show more · ${pages.length - pageLimit} pages hidden</button>` : ""}</section>`;
    $("subject").value = subject;
    $("subject").onchange = (e) => {
      subject = e.target.value;
      pageLimit = 12;
      map();
      $("subject").focus();
    };
    $("secondary").onchange = (e) => {
      secondary = e.target.checked;
      pageLimit = 12;
      map();
      $("secondary").focus();
    };
  }
  function render() {
    const args = new URLSearchParams(location.hash.slice(1)),
      id = (args.get("tag") || "").toUpperCase();
    const old = tag;
    tag = Object.hasOwn(N, id) ? id : "93IN";
    if (old !== tag) subject = P[N[tag].page]?.msc || "";
    view = ["read", "impact", "map"].includes(args.get("view")) ? args.get("view") : "links";
    const r = args.get("role");
    role = g.selection(tag, r);
    userOffset = inputOffset = impactOffset = 0;
    pageLimit = 12;
    const n = N[tag],
      p = P[n.page],
      label = encodeURIComponent(n.label);
    document.title = tag + " · " + n.name + " | ModernMath";
    const message =
      id && id !== tag
        ? "Unknown tag in this collection. Showing 93IN."
        : !p
          ? "Only incoming references to this outside item are included. Its own prerequisites are unknown here."
          : tag === "H0CH"
            ? "The geometric assertion and the remaining assertions are proved separately. Both parts contribute to the reading order."
            : tag === "93IN"
              ? "93G3 appears directly in the proof and also reaches 93IN through 93IM. Trace both routes below."
              : tag === "5014"
                ? "1008 and 5004 appear in both the statement and its proof. Each pair carries two roles."
                : tag === "93KG"
                  ? "For the scope of a Lean correspondence and its review status, inspect the evidence on the tag page."
                  : g.before.get(tag).length +
                    " direct prerequisites and " +
                    g.after.get(tag).length +
                    " direct users in this collection.";
    $("head").innerHTML = `<section><div class="type"><b class="tag">${tag}</b> ${h(n.kind)} ${h(n.num)}</div>
      <h1 tabindex="-1">${title(tag)}</h1><p class="small">${area(tag)}</p></section>
      <aside class="observation"><span class="cap">${pilot ? "Seven-page pilot" : "Declared dependencies"}</span>${message}</aside>`;
    $("links").innerHTML = [
      link(n.href, "Tag page"),
      ...(p
        ? [
            link(p.url, "Article"),
            link(p.source + "#L" + n.line, "Source"),
            link(home + "atlas/#s=" + label, "Atlas"),
            link(home + "depgraph/" + n.area + "/#s=" + label, "Dependency graph"),
            link(home + "proof-tree/#tree=" + label, "Proof tree"),
          ]
        : []),
    ].join("");
    $("related").innerHTML = related(tag);
    document.querySelectorAll("[data-view]").forEach((b) => {
      b.classList.toggle("chosen", view === b.dataset.view);
      b.setAttribute("aria-pressed", view === b.dataset.view);
    });
    document
      .querySelectorAll(".sample button")
      .forEach((b) => b.classList.toggle("on", tag === b.dataset.go));
    ({ links: flow, read, impact, map })[view]();
    if (old && old !== tag) document.querySelector("h1").focus({ preventScroll: true });
  }
  function choose(t, from = "") {
    $("results").innerHTML = "";
    $("q").value = "";
    chosenStart = from;
    go(t, "links", "all");
    window.scrollTo(0, 0);
  }
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-go],[data-view],[data-trace],[data-more],[data-offset]");
    if (b) {
      const d = b.dataset;
      if (d.go) choose(d.go);
      else if (d.trace) choose(d.trace, tag);
      else if (d.view) go(tag, d.view);
      else if (d.offset !== undefined) {
        const kind = b.parentElement.dataset.list;
        if (kind === "inputs") inputOffset = +d.offset;
        else userOffset = +d.offset;
        flow();
        document.querySelector(`[data-list="${kind}"]`).closest(".stack").querySelector("button")?.focus();
      } else {
        pageLimit += 24;
        map();
      }
    }
    if (!e.target.closest(".search")) $("results").innerHTML = "";
  });
  const searchTerms = new Map();
  function matches(t, q) {
    const n = N[t],
      p = P[n.page];
    if (!searchTerms.has(t))
      searchTerms.set(
        t,
        [n.name, t, n.label, n.num, p?.title, p?.msc, ...(p?.secondary || [])].join(" ").toLowerCase(),
      );
    return searchTerms.get(t).includes(q);
  }
  if (!offline && window.MMSearch) {
    window.MMSearch.attach($("q"), {
      here: "explore",
      onPick: (r) => {
        if (r.type !== "s" || !labels.has(r.id)) return false;
        choose(labels.get(r.id));
        return true;
      },
    });
  } else {
    $("q").oninput = () => {
      const q = $("q").value.trim().toLowerCase();
      const exact = q.toUpperCase();
      const arr = Object.hasOwn(N, exact) ? [N[exact]] : [];
      if (q)
        for (const t of data.order) {
          if (t !== exact && matches(t, q)) arr.push(N[t]);
          if (arr.length === 16) break;
        }
      $("results").innerHTML = !q
        ? ""
        : arr
            .map((n) => `<button data-go="${n.tag}"><b class="tag">${n.tag}</b> · ${title(n.tag)}</button>`)
            .join("") || "<p>No matches in this collection.</p>";
    };
    $("q").onkeydown = (e) => {
      if (e.key === "Enter") $("results").querySelector("button")?.click();
      if (e.key === "Escape") $("results").innerHTML = "";
    };
  }
  if (Object.hasOwn(N, "H0CH"))
    document
      .querySelector(".sample")
      .insertAdjacentHTML("beforeend", '<button data-go="H0CH">H0CH · Proof parts</button>');
  const outside = Object.values(N).filter((n) => n.page < 0).length;
  $("summary").textContent =
    `${data.order.length - outside} statements · ${P.length} pages · ${E.length} declared pairs${outside ? " · " + outside + " boundary references" : ""}`;
  $("revision").innerHTML = link(
    "https://github.com/eulogica/modernmath/tree/" + data.commit,
    "Source " + data.commit.slice(0, 8),
  );
  if (!offline && !pilot)
    $("downloads").innerHTML = [
      link("../data/graph-v2.json", "JSON"),
      link("../data/graph-v2.sqlite", "SQLite"),
      link("../data/statements-v2.zip", "Obsidian collection"),
      link("../privacy/", "Privacy"),
    ].join(" · ");
  window.addEventListener("resize", draw);
  window.addEventListener("hashchange", render);
  render();
}
