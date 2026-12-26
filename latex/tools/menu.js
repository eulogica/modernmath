// The menu of the LaTeX site: the tree of ModernMath in four levels, as in the menu of the
// MyST site (area, sub-area, subject of MSC2020, entry). latex/tools/menu.py writes the tree
// into the next line and puts this file in js/; every page holds the areas and the branch
// of its own entry, which this script completes with the rest of the tree.
const MENU = null;
(() => {
  const list = document.querySelector("nav.toc ul.mm-menu");
  if (!list || !MENU) return;
  const site = new URL("..", document.currentScript.src);  // the folder of the LaTeX site
  const current = list.dataset.current || "";
  // A tag page is open at the entry of its item, which is not the page itself.
  const here = location.pathname.split("/").pop() === current ? "page" : "true";
  const holds = n => (current && n.p === current) || (n.k || []).some(holds);
  const make = (tag, props, ...kids) => {
    const el = Object.assign(document.createElement(tag), props);
    el.append(...kids);
    return el;
  };

  function item(node) {
    const li = make("li", {}), row = make("div", {className: "row"});
    const href = node.p || (node.c && `../msc/${node.c}/`);
    li.append(row);
    if (href) {
      const a = make("a", {href: new URL(href, site).href, textContent: node.t});
      if (node.p === current && current) a.setAttribute("aria-current", here);
      row.append(a);
    }
    if (node.c && !node.k) li.classList.add("empty");
    if (!node.k) return li;
    li.classList.add("fold");
    // A subject, and most sub-areas, have no page of their own here: the whole line opens
    // them. An area, or a sub-area with a page in the tree, has a button beside its title.
    const button = make("button", {type: "button"});
    if (href) button.setAttribute("aria-label", `Contents of ${node.t}`);
    else button.append(make("span", {textContent: node.t}));
    row.append(button);
    let kids = null;
    const set = open => {
      if (open && !kids) li.append(kids = make("ul", {}, ...node.k.map(item)));
      if (kids) kids.hidden = !open;
      li.classList.toggle("open", open);
      button.setAttribute("aria-expanded", String(open));
    };
    button.addEventListener("click", () => set(!li.classList.contains("open")));
    set(holds(node));
    return li;
  }
  list.replaceChildren(...MENU.map(item));

  // Bring the entry of the page into view in the menu, without moving the page.
  const nav = list.closest("nav"), on = list.querySelector("[aria-current]");
  if (on && nav.scrollHeight > nav.clientHeight) {
    const a = on.getBoundingClientRect(), b = nav.getBoundingClientRect();
    if (a.bottom > b.bottom || a.top < b.top) nav.scrollTop += a.top - b.top - nav.clientHeight / 3;
  }
})();
