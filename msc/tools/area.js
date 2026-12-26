// The controls of the pages of the areas, their sub-areas and their subjects (area_page() in
// msc/tools/pages.py): the theme, kept where the MyST pages keep it, the menu on narrow
// screens, the menu "Explore", and the button that unfolds every item of the list.
// Without this script the page can still be read whole.
const root = document.documentElement;
const $ = (s) => document.querySelector(s);

$(".theme").addEventListener("click", () => {
  const theme = root.classList.contains("dark") ? "light" : "dark";
  root.classList.remove("light", "dark");
  root.classList.add(theme);
  localStorage.setItem("myst:theme", theme);
});

const burger = $(".burger"), more = $("header.site .more");
function menu(open) {
  document.body.classList.toggle("menu-open", open);
  burger.setAttribute("aria-expanded", open);
}
burger.addEventListener("click", () => menu(burger.getAttribute("aria-expanded") !== "true"));
document.addEventListener("click", (ev) => {
  if (!ev.target.closest(".burger, .side")) menu(false);
  if (!more.contains(ev.target)) more.open = false;
});
document.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape") { menu(false); more.open = false; }
});

// Bring the line of the page into view in the menu, without moving the page.
const side = $(".side"), on = $(".side .on");
const inView = () => {
  const a = on.getBoundingClientRect(), b = side.getBoundingClientRect();
  if (b.height && (a.bottom > b.bottom || a.top < b.top)) side.scrollTop += a.top - b.top - b.height / 3;
};
if (on) { inView(); burger.addEventListener("click", inView); }

const fold = $(".fold"), subs = [...document.querySelectorAll("details.sub")];
if (fold) {
  const label = () => { fold.textContent = subs.every((d) => d.open) ? "Fold all" : "Unfold all"; };
  fold.hidden = false;
  fold.addEventListener("click", () => {
    const open = !subs.every((d) => d.open);
    for (const d of subs) d.open = open;
    label();
  });
  for (const d of subs) d.addEventListener("toggle", label);
}
