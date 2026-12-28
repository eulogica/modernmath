"""What the page of a subject shows under each of its pages, folded: the first sentences of
the page, and its theorems that have a name, or, where none has, its definitions, each with
the link to it (page() in pages.py). Everything is read off the sources, so that a
highlight says what its page says: the sentences from the MyST file, with their maths in TeX,
and the statements from the LaTeX one (latex/tools/site_map.py). A page whose first sentence
refers to another page or statement has nothing that can be shown alone: its `description`,
in the front matter of the MyST file, stands in for its opening."""

import functools
import html
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "latex" / "tools"), str(REPO / "myst" / "tools")]
import head_tags  # noqa: E402  (myst/tools/head_tags.py: the opening of a page)
import layout  # noqa: E402
import site_map  # noqa: E402

LONG = 260      # characters after which no further sentence is taken
SHORT = 120     # an opening shorter than this goes on into what the page contains
LEAST = 80      # an opening that has no more than this gives way to the description of the page
CONTENTS = re.compile(r"(?:This|The) (?:page|entry)\b|It (?:then|also)\b|The (?:first|last|next)\b[^,.]*\b(?:part|section|page)s?\b")
MATHS = re.compile(r"\$\$.+?\$\$|\$[^$]+\$")
STARRED = re.compile(r"(?<![\w*])([A-Z]{1,3})\*(?=\W|$)")   # C*-algebra, W*-algebra, JB*-triple: no emphasis
LINK = re.compile(r"\[([^\]]+)\]\((?:#|https?://)[^)\s]*\)")


def inline(text):
    """A sentence of a MyST page as HTML, with its maths for MathJax and its emphasis. An error
    for any other markup, which the reader would see."""
    kept = []   # the maths and the characters written with a backslash, which hold no markup

    def keep(shown):
        kept.append(shown)
        return f"\ue000{len(kept) - 1}\ue001"

    def maths(m):
        s = m.group()
        return keep(r"\[" + html.escape(s[2:-2].strip()) + r"\]" if s.startswith("$$")
                    else r"\(" + html.escape(s[1:-1]) + r"\)")
    out = MATHS.sub(maths, text)
    out = STARRED.sub(lambda m: m.group(1) + keep("*"), out)
    out = html.escape(re.sub(r"\\([^\w\s])", lambda m: keep(html.escape(m.group(1), quote=False)), out), quote=False)
    out = re.sub(r"(?<![\w*])\*(?=\S)([^*]+?)(?<=\S)\*(?![\w*])", r"<em>\1</em>", out)
    if re.search(r"[`$*]|\]\(", out):
        raise ValueError(f"markup that the page of a subject cannot show: {text}")
    return re.sub("\ue000(\\d+)\ue001", lambda m: kept[int(m.group(1))], out)


def title_html(s):
    """The name of a statement (site_map.read) as HTML, with its maths for MathJax."""
    maths = []

    def keep(m):
        maths.append(r"\(" + html.escape(m.group()[1:-1]) + r"\)")
        return f"\ue000{len(maths) - 1}\ue001"
    text = html.escape(site_map.plain(MATHS.sub(keep, site_map.optional_arg(s["text"], 0))), quote=False)
    return re.sub("\ue000(\\d+)\ue001", lambda m: maths[int(m.group(1))], text)


def opening(text):
    """The first sentences of a page, up to those that say what it contains, as HTML: without
    its references in brackets, and with the text of its links."""
    found = ""
    for sentence in head_tags.opening_sentences(text):
        sentence = LINK.sub(r"\1", head_tags.ASIDE.sub("", sentence))
        if re.search(head_tags.REFERENCE, sentence) or len(found) >= LONG:
            break
        if len(found) >= SHORT and CONTENTS.match(sentence):
            break
        found = f"{found} {sentence}".strip()
    return inline(found)


@functools.cache
def named_statements():
    """The theorems and the definitions with a name, by page and kind: [(title, anchor), ...],
    the titles as HTML."""
    found = {}
    for s in site_map.read(REPO / "latex")["statements"]:
        if s["title"] and s["kind"] in ("theorem", "definition"):
            found.setdefault(s["file"], {}).setdefault(s["kind"], []).append(
                (title_html(s), layout.myst_id(s["label"])))
    return found


def description(text):
    """The `description` in the front matter of a page, as HTML, or nothing."""
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return html.escape((yaml.safe_load(front.group(1)) or {}).get("description") or "", quote=False) if front else ""


def highlight(stem):
    """The highlight of a page: its opening, or its description if the opening cannot stand
    alone, and the kind and the list of its statements."""
    kinds = named_statements().get(stem, {})
    kind = "theorem" if "theorem" in kinds else "definition"
    source = (REPO / layout.myst_rel(stem)).read_text(encoding="utf-8")
    shown = opening(source)
    if len(shown) <= LEAST:
        shown = description(source) or shown
    return shown, kind, kinds.get(kind, [])
