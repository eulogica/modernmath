// The search box of ModernMath on the front page of the MyST site; the menu of every
// page links to the search page, /search/. The box loads /search/search.js, the search
// that every view of ModernMath shares (written by latex/tools/search.py); without it,
// the box opens the search page without sending the words to the host. myst/tools/site_map.py puts this widget
// where the line "% search-of-modernmath" stands in index.md.

const SITE = "https://modernmath.com";
const CSS = `
form.mm-search.mm-search-front{margin:.6rem 0 1.4rem;max-width:42rem}
form.mm-search.mm-search-front input{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:.55rem .8rem;
  border:1px solid #c3cad1;border-radius:8px;background:#fff;color:#1f2933}
html.dark form.mm-search.mm-search-front input{background:#1b1f24;color:#dde3e8;border-color:#3a434d}`;

export default {
  render({ el }) {
    const form = document.createElement("form");
    form.className = "mm-search mm-search-front";
    form.action = SITE + "/search/";
    form.setAttribute("role", "search");
    form.innerHTML = `<style>${CSS}</style><input type="search" ` +
      `placeholder="Search ModernMath: a title, a tag, Theorem 18A40.1.3, a page, an area, 46B20… (/)" ` +
      `aria-label="Search ModernMath: statements, pages, areas, and classes of MSC2020">`;
    el.appendChild(form);
    const input = form.querySelector("input");
    form.addEventListener("submit", (event) => {
      if (window.MMSearch && input.dataset.mmSearch) return;
      event.preventDefault();
      const query = input.value.trim();
      location.href = form.action + (query ? "#q=" + encodeURIComponent(query) : "");
    });
    if (window.MMSearch) { window.MMSearch.attach(input, {}); return; }
    if (!document.getElementById("mm-search-script")) {
      const s = document.createElement("script");
      s.id = "mm-search-script";
      s.src = "/search/search.js";
      document.head.appendChild(s);
    }
    document.getElementById("mm-search-script").addEventListener("load", () => window.MMSearch && window.MMSearch.attach(input, {}));
  },
};
