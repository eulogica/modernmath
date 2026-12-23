"""Make the longest MyST pages light enough to be read whole.

mystmd writes every formula of a page four times: as MathML and as the HTML that KaTeX
draws, in the page itself and again in the data that the theme reads once it has loaded.
In the entries with thousands of formulas that is most of the page, which reaches 30 MB.
Googlebot reads the first 2 MB of a page, uncompressed, and leaves out the rest
(https://developers.google.com/search/docs/crawling-indexing/googlebot), and a reader's
browser has to lay out all of it.

Run on the published folder after head_tags.py, this script rewrites each MyST page of
more than LIMIT bytes:

* each formula stays once as MathML, both in the page and in the data, with its TeX: in
  <annotation>, or in the page in the attribute data-tex, which is shorter. Browsers show
  MathML by themselves, so the page can be read without scripts;
* what a reader does not see goes from the page: the drawing of the icon that
  encyclopaedia.css hides on links within modernmath.com. The elements stay, since the
  theme takes over the elements it finds and does not compare their attributes;
* a script draws each formula with KaTeX, from its TeX, when it comes near the screen, so
  that the page looks as before. It must be the version of KaTeX that mystmd uses (KATEX):
  on 17 December 2026 it gave the same HTML as mystmd for each of the 33,735 different
  formulas of the site;
* the data for the theme are written with no more escapes than they need.

The other pages stay as mystmd wrote them. The content of a page that is still longer than
LIMIT is reported as a warning: such an entry has to be split to be read whole.

Usage (from myst/, as in .github/workflows/build.yml):
    python3 tools/light_pages.py SITE
"""

import json
import os
import re
import sys
from pathlib import Path

LIMIT = 2_000_000   # bytes: "2 MB" in the stricter reading
KATEX = "0.15.6"
INTEGRITY = "sha384-ljao5I1l+8KYFXG7LNEA7DyaFvuvSCmedUf6Y6JI7LJqiu8q5dEivP2nDdFH31V4"
DONE = "<!-- light_pages.py -->"
XMLNS = ' xmlns={q}http://www.w3.org/1998/Math/MathML{q}'
DATA = re.compile(r'(<script>window\.__reactRouterContext\.streamController\.enqueue\()'
                  r'("(?:[^"\\]|\\.)*")(\);?</script>)')
FORMULA = re.compile(r'<semantics>(.*?)<annotation encoding="application/x-tex">(.*?)</annotation></semantics>', re.S)
HIDDEN_ICON = re.compile(r'(<a\b[^>]*\bhref="https://modernmath\.com/[^>]*>(?:(?!</a>|<svg\b).)*)'
                         r'<svg\b[^>]*\bclass="link-icon"[^>]*>.*?</svg>', re.S)
SPAN = re.compile(r"<span\b|</span>")

# Draws the formulas near the screen, a few milliseconds at a time, also those that the
# theme adds later (the previews of links); all of them before the page is printed. The
# theme writes a displayed formula again, as MathML, when it starts or stops being wider
# than its box, and KaTeX and MathML differ in width: a formula that was drawn is drawn
# again at once, before the browser measures it, or the two would alternate without end.
DRAW = """<script>document.addEventListener("DOMContentLoaded",function(){
if(!window.katex||!window.IntersectionObserver)return;
var queue=[],busy=false,drawn=new WeakSet();
function box(m){return(m.closest(".katex-display")||m).parentNode}
function draw(m){var a=m.querySelector("annotation"),x=a?a.textContent:m.getAttribute("data-tex"),s=document.createElement("span"),k;
if(x===null||!m.isConnected||m.closest(".katex"))return;
try{s.innerHTML=katex.renderToString(x,{displayMode:m.getAttribute("display")==="block",throwOnError:false,strict:false})}
catch(e){return}
if(k=s.querySelector(".katex")){drawn.add(box(m));m.replaceWith(k)}}
function work(){var t=performance.now();while(queue.length&&performance.now()-t<8)draw(queue.shift());
if(queue.length)requestAnimationFrame(work);else busy=false}
var near=new IntersectionObserver(function(seen){seen.forEach(function(e){
if(e.isIntersecting){near.unobserve(e.target);queue.push(e.target)}});
if(queue.length&&!busy){busy=true;requestAnimationFrame(work)}},{rootMargin:"1500px 0px"});
function watch(n){if(n.nodeType!==1||n.closest(".katex"))return;
(n.localName==="math"?[n]:n.querySelectorAll("math")).forEach(function(m){if(!m.closest(".katex"))near.observe(m)})}
watch(document.body);
new MutationObserver(function(all){all.forEach(function(c){c.addedNodes.forEach(function(n){
if(n.nodeType===1&&drawn.has(c.target))(n.localName==="math"?[n]:n.querySelectorAll("math")).forEach(draw);
else watch(n)})})})
.observe(document.body,{childList:true,subtree:true});
addEventListener("beforeprint",function(){document.querySelectorAll("math").forEach(draw)})
})</script>"""
HEAD = (f'{DONE}<script defer src="https://cdn.jsdelivr.net/npm/katex@{KATEX}/dist/katex.min.js" '
        f'integrity="{INTEGRITY}" crossorigin="anonymous"></script>{DRAW}'
        "<style>:not(.katex-mathml)>math{font-size:1.15em}</style>")


def content_size(page):
    """The bytes of a page before the data of the theme: its head and all that it shows."""
    return len(page[:page.index("window.__reactRouterContext.streamController.enqueue(")].encode())


def only_mathml(text, quote='"'):
    """The text with each formula of KaTeX cut down to its MathML. quote is how the text
    writes a quotation mark: escaped, inside the strings of JSON."""
    start = f"<span class={quote}katex{quote}><span class={quote}katex-mathml{quote}>"
    out, done = [], 0
    while True:
        at = text.find(start, done)
        if at < 0:
            return "".join(out) + text[done:]
        end = text.index("</math>", at) + len("</math>")
        out += [text[done:at], text[at + len(start):end].replace(XMLNS.format(q=quote), "", 1)]
        depth = 2   # the two spans of start; the HTML of KaTeX is inside the first
        for tag in SPAN.finditer(text, end):
            depth += 1 if tag.group() == "<span" else -1
            if depth == 0:
                done = tag.end()
                break
        else:
            raise ValueError("A formula of KaTeX does not end")


def trimmed(body):
    """The content of a page, its formulas already MathML, without what nobody sees."""
    def formula(m):
        inner, tex = m.groups()
        # A row inside <math> is implied, and separators need no mark.
        if inner.startswith("<mrow>"):   # KaTeX writes one element, so this row is all of it
            inner = inner[len("<mrow>"):-len("</mrow>")]
        return f'{inner.replace(' separator="true"', "")}</math>', tex.replace('"', "&quot;")

    out, done = [], 0
    for m in FORMULA.finditer(body):
        start = body.rindex("<math", done, m.start())
        inner, tex = formula(m)
        out += [body[done:start], body[start:m.start() - 1], f' data-tex="{tex}">', inner]
        done = m.end() + len("</math>")
    body = "".join(out) + body[done:]
    return HIDDEN_ICON.sub(r'\1<svg class="link-icon"><path></path></svg>', body)


def js_string(text):
    """A string of JavaScript for an inline script, with no more escapes than it needs."""
    text = json.dumps(text, ensure_ascii=False)[1:-1].replace('\\"', '"').replace("'", "\\'")
    text = text.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    # What could end the script, or start a comment in it.
    return "'" + re.sub(r"<(?=!--|/?script)", r"\\u003c", text, flags=re.I) + "'"


def lighten(page):
    """The page with its formulas as MathML, and the script that draws them."""
    data = DATA.search(page)
    if not data or DONE in page:
        return page
    head, body = page[:data.start()].split("</head>", 1)
    text = only_mathml(json.loads(data.group(2)), '\\"')
    return (head + HEAD + "</head>" + trimmed(only_mathml(body)) + data.group(1) + js_string(text)
            + data.group(3) + page[data.end():])


def main():
    site = Path(sys.argv[1]).resolve()
    before = after = done = 0
    for path in sorted(site.rglob("index.html")):
        if path.stat().st_size <= LIMIT:
            continue
        page = path.read_text(encoding="utf-8")
        light = lighten(page)
        if light == page:
            continue
        path.write_text(light, encoding="utf-8", newline="\n")
        done += 1
        before += len(page.encode())
        after += len(light.encode())
        content = content_size(light)
        if content > LIMIT:
            # GitHub shows a line that begins so as a warning of the build.
            print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else ''}/{path.parent.relative_to(site).as_posix()}/: the content is still "
                  f"{content / 1e6:.2f} MB, of which search engines read the first 2: split this "
                  "entry by topic (CONTRIBUTING.md)")
    print(f"Lightened {done} long MyST pages: {before / 1e6:.0f} MB to {after / 1e6:.0f} MB")


if __name__ == "__main__":
    main()
