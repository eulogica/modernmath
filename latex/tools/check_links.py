#!/usr/bin/env python3
"""Fail if a link of the built site leads nowhere.

Reads every page of the assembled site (MyST at /, the LaTeX version at /latex/, the
proof trees at /proof-tree/ and the forwarding pages of the former wikis), as it will
be served at https://modernmath.com, and checks every internal link: the page it
leads to must exist and, if the link has a #fragment, the page must have an element
with that id. Links to modernmath.com itself count as internal. Fragments with "="
(the state of the interactive proof tree, as in #tree=...) are not anchors and are
not checked. External links are only counted.

Usage: python3 latex/tools/check_links.py SITE    (the folder the workflow publishes)
"""
import collections
import re
import sys
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = Path(sys.argv[1]).resolve()
SELF = ("https://modernmath.com", "http://modernmath.com", "https://www.modernmath.com")
ATTR = re.compile(r'''(?:href|src)\s*=\s*(["'])(.*?)\1''', re.I)
SCRIPT = re.compile(r"<script\b.*?</script>", re.S | re.I)
IDS = re.compile(r'''\b(?:id|name)\s*=\s*(["'])(.*?)\1''', re.I)

ids_cache = {}


def ids_of(path):
    if path not in ids_cache:
        try:
            ids_cache[path] = {m.group(2) for m in IDS.finditer(path.read_text(encoding="utf-8", errors="replace"))}
        except Exception:
            ids_cache[path] = set()
    return ids_cache[path]


def resolve(urlpath, base):
    """The file that serves urlpath (absolute, or relative to the file base)."""
    # The assembled site does not change during this check. An absolute URL
    # has the same target on every page. Relative ones share a parent directory.
    return cached_target(urlpath, None if urlpath.startswith("/") else base.parent)


@lru_cache(maxsize=65536)
def cached_target(urlpath, directory):
    if directory is None:
        p = SITE / unquote(urlpath.lstrip("/"))
    else:
        p = (directory / unquote(urlpath)).resolve()
    try:
        p.relative_to(SITE)
    except ValueError:
        return None, "outside the site"
    for cand in (p, p / "index.html", Path(str(p) + ".html")):
        if cand.is_file():
            return cand, None
    return None, "missing"


broken = collections.defaultdict(list)
anchors = collections.defaultdict(list)
external = collections.Counter()
pages = list(SITE.rglob("*.html"))
checked = 0
for page in pages:
    # Links in the markup only: scripts (the tag lookup, the data of the MyST pages) are left out.
    text = SCRIPT.sub("", page.read_text(encoding="utf-8", errors="replace"))
    for m in ATTR.finditer(text):
        url = m.group(2).strip()
        if not url or url.startswith(("mailto:", "javascript:", "data:", "tel:", "{", "$")):
            continue
        for s in SELF:
            if url.startswith(s):
                url = url[len(s):] or "/"
                break
        parts = urlsplit(url)
        if parts.scheme or url.startswith("//"):
            external[parts.netloc] += 1
            continue
        checked += 1
        target = page if not parts.path else None
        if parts.path:
            target, why = resolve(parts.path, page)
            if target is None:
                broken[(parts.path if parts.path.startswith("/") else str((page.parent / parts.path)))].append(str(page.relative_to(SITE)))
                continue
        frag = unquote(parts.fragment)
        if frag and "=" not in frag and target.suffix == ".html" and frag not in ids_of(target):
            anchors[(str(target.relative_to(SITE)), frag)].append(str(page.relative_to(SITE)))

print(f"{len(pages)} pages, {checked} internal links checked")
print(f"{len(broken)} missing targets")
for t, srcs in sorted(broken.items(), key=lambda kv: -len(kv[1]))[:40]:
    print(f"  MISSING {t}  <- {len(srcs)} links, e.g. {srcs[0]}")
print(f"{len(anchors)} missing anchors")
by_target = collections.Counter(t for t, f in anchors)
for t, n in by_target.most_common(15):
    print(f"  {n:4} anchors missing in {t}")
for (t, f), srcs in list(anchors.items())[:25]:
    print(f"  ANCHOR {t}#{f}  <- {srcs[0]}")
print("external links by domain:", ", ".join(f"{d} ({n})" for d, n in external.most_common(25)))
if broken or anchors:
    sys.exit(1)
