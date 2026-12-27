#!/usr/bin/env python3
"""Serve the scripts, style sheets and fonts of other projects from modernmath.com itself.

The pages use a few libraries: MathJax and KaTeX for the formulas, d3 and dagre for the
drawings, and the style sheets that the theme of mystmd asks for. A page that loads them from a
public server (a CDN) stops working when that server does, and tells it the address of every
reader. So the build puts them on the site, at /libraries/<package>@<version>/, and no page
loads anything from another host. Links to other sites are not concerned: a browser opens
those only when the reader does.

    python3 latex/tools/libraries.py SITE           (after mystmd, before head_tags.py)
    python3 latex/tools/libraries.py --get SITE     (latex/build.sh)
    python3 latex/tools/libraries.py --check SITE   (once the whole site is built)

The first form takes the three steps below, the second only the first of them, and the third
only the last:

* get: each package of LIBRARIES comes from the npm registry, in the version given there, and is
  refused unless it has the hash given there. The files that the pages can ask for go to the
  site, with the licence of the package. A package that is already there is not fetched again;
* rewrite: the theme writes the addresses of its style sheets in every page, and again in its
  scripts, from which React writes them in the browser. Both get the address on the site;
* check: fail if a page, a style sheet or a script of the site loads something from another
  host (outside), or if a page asks for a file of a library that is not on the site (missing).
  It sees what the files say, and not an address that a script puts together as it runs:
  MathJax holds such addresses, for old browsers. It leaves out the scripts with which the theme
  runs notebooks (NOTEBOOKS), which ask other hosts for more: no page of ModernMath has code
  to run, and the theme fetches them only for a page that has.

To add a library or change a version: put it in LIBRARIES, with the hash that
`npm view <package>@<version> dist.integrity` prints, and write its address in the page as
/libraries/<package>@<version>/<file in the package>, or ../libraries/... where the page
gives its other addresses so, since such a page also works when it is opened as a file. When
mystmd comes with a new version of a style sheet, the check fails right after mystmd, and
names the address.
"""
import base64
import hashlib
import html
import io
import re
import shutil
import sys
import tarfile
import time
import urllib.request
from pathlib import Path
from typing import NamedTuple
from urllib.parse import urlsplit

FOLDER = "libraries"
REGISTRY = "https://registry.npmjs.org"
CDN = "https://cdn.jsdelivr.net/npm/"


class Library(NamedTuple):
    package: str
    version: str
    sha512: str       # `dist.integrity` in the npm registry, without "sha512-"
    files: tuple      # the files to publish; a name that ends in "/" is a folder
    elsewhere: tuple = ()   # its addresses on other servers than CDN

    @property
    def name(self):
        return f"{self.package}@{self.version}"


LIBRARIES = (
    # The formulas of the LaTeX site, the proof trees and /msc/. tex-svg.js fetches the rest
    # when a formula or a choice in the menu of MathJax needs it.
    Library("mathjax", "3.2.2",
            "Bt+SSVU8eBG27zChVewOicYs7Xsdt40qm4+UpHyX7k0/O9NliPc+x77k1/FEsPsjKPZGJvtRZM1vO+geW0OhGw==",
            ("LICENSE", "es5/tex-svg.js", "es5/a11y/", "es5/input/", "es5/output/", "es5/sre/", "es5/ui/")),
    # The formulas of the MyST pages: the style sheet that the theme asks for, and the script of
    # myst/tools/light_pages.py, in the version of mystmd (KATEX there).
    Library("katex", "0.15.2",
            "FfZ/f6f8bQdLmJ3McXDNTkKenQkoXkItpW0I9bsG2wgb+8JAY5bwpXFtI8ZVrg5hc1wo1X/UIhdkVMpok46tEQ==",
            ("LICENSE", "dist/katex.min.css", "dist/fonts/")),
    Library("katex", "0.15.6",
            "UpzJy4yrnqnhXvRPhjEuLA4lcPn6eRngixW7Q3TJErjg3Aw2PuLFBzTkdUb89UtumxjhHTqL3a5GDGETMSwgJA==",
            ("LICENSE", "dist/katex.min.js")),
    # The other style sheets that the theme asks for. The licence of Font Awesome is in its README.
    Library("font-awesome", "4.7.0",
            "U6kGnykA/6bFmg1M/oT9EkFeIYv7JlX3bozwQJWiiLz6L0w3F5vBVPxHlwyX/vtNq1ckcpRKOB9f2Qal/VtFpg==",
            ("README.md", "css/font-awesome.css", "fonts/"),
            ("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/",)),
    Library("jupyter-matplotlib", "0.11.3",
            "Xo29BQXvc9IsLrdC5t9ZBfUYE94/pNz/smLwGA3QhcGAI3ypPmQdYtRjhmDv4XSxrPsNvG+/+gI6uYekRmbMSw==",
            ("LICENSE", "css/mpl_widget.css")),
    # The drawings: the atlas, the tree of ModernMath, the dependency graphs.
    Library("d3", "7.9.0",
            "e1U46jVP+w7Iut8Jt8ri1YsPOvFpg46k+K8TpCb0P+zjCkjkPnV7WzfDJzMHy1LnA+wj5pLT1wjO901gLXeEhA==",
            ("LICENSE", "dist/d3.min.js")),
    Library("d3", "7.8.5",
            "JgoahDG51ncUfJu6wX/1vWQEqOflgXyl4MaHqlcSruTez7yhaRKR9i8VjjcQGeS2en/jnFivXuaIMnseMMt0XA==",
            ("LICENSE", "dist/d3.min.js")),
    Library("@dagrejs/dagre", "1.1.4",
            "QUTc54Cg/wvmlEUxB+uvoPVKFazM1H18kVHBQNmK2NbrDR5ihOCR6CXLnDSZzMcSQKJtabPUWridBOlJM3WkDg==",
            ("LICENSE", "dist/dagre.min.js")),
)


# Get

def fetch(url, attempts=4):
    """What stands at an address, asked for again when the network fails."""
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(url, timeout=60) as answer:
                return answer.read()
        except OSError as error:
            if attempt == attempts:
                sys.exit(f"{url}: {error}")
            time.sleep(5 * attempt)


def published(library, archive):
    """The files of a package that go to the site, by their path in the package. archive is the
    package as the npm registry gives it, a .tgz file."""
    if base64.b64encode(hashlib.sha512(archive).digest()).decode() != library.sha512:
        sys.exit(f"{library.name}: the package from {REGISTRY} does not have the hash in {Path(__file__).name}")
    found = {}
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as package:
        for member in package:
            path = member.name.partition("/")[2]   # below the one folder of the package
            if member.isfile() and ".." not in path.split("/") and any(
                    path == wanted or wanted.endswith("/") and path.startswith(wanted)
                    for wanted in library.files):
                found[path] = package.extractfile(member).read()
    for wanted in library.files:
        if not any(path.startswith(wanted) for path in found):
            sys.exit(f"{library.name}: the package has no {wanted}")
    return found


def get(site, libraries=LIBRARIES, fetch=fetch):
    """Put the libraries on the site; the number of those that were not there yet."""
    new = 0
    for library in libraries:
        folder = site / FOLDER / library.name
        if folder.is_dir():
            continue
        base = library.package.rpartition("/")[2]
        files = published(library, fetch(f"{REGISTRY}/{library.package}/-/{base}-{library.version}.tgz"))
        # Under another name until it is complete, so that a build that stops leaves no half of it.
        partial = folder.with_name(folder.name + ".partial")
        shutil.rmtree(partial, ignore_errors=True)
        for path, content in files.items():
            (partial / path).parent.mkdir(parents=True, exist_ok=True)
            (partial / path).write_bytes(content)
        partial.rename(folder)
        new += 1
    return new


# Rewrite

def addresses(libraries=LIBRARIES):
    """The address on the site of each address of a library elsewhere."""
    return {old: f"/{FOLDER}/{library.name}/" for library in libraries
            for old in (f"{CDN}{library.name}/", *library.elsewhere)}


def rewrite(site, libraries=LIBRARIES):
    """Have the pages and the scripts of mystmd ask the site for the libraries; the number of
    files changed. The files stay the same to the byte, so their `integrity` still holds."""
    here = {old.encode(): new.encode() for old, new in addresses(libraries).items()}
    changed = 0
    for path in files_of(site, "html", "js"):
        text = path.read_bytes()
        new = text
        for old, address in here.items():
            new = new.replace(old, address)
        if new != text:
            path.write_bytes(new)
            changed += 1
    return changed


# Check

SELF = {"modernmath.com", "www.modernmath.com"}
NOTEBOOKS = "thebe-core.min.js"   # how the names of the scripts for notebooks end
DATA = "streamController.enqueue("   # in the script that holds the text of a MyST page as data
SCRIPT = re.compile(r"(<script\b[^>]*>)(.*?)</script\s*>", re.S | re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)
ATTRIBUTE = re.compile(r"""([\w:-]+)\s*=\s*("[^"]*"|'[^']*'|[^\s"'>]+)""")
# The attributes from which a browser loads something as it opens the page. <link> is apart.
LOADS = {"script": ("src",), "img": ("src", "srcset"), "source": ("src", "srcset"), "iframe": ("src",),
         "frame": ("src",), "embed": ("src",), "object": ("data",), "video": ("src", "poster"),
         "audio": ("src",), "track": ("src",), "input": ("src",), "body": ("background",),
         "image": ("href", "xlink:href"), "use": ("href", "xlink:href")}
TAG = re.compile(rf"""<({"|".join(LOADS)}|link)\b((?:"[^"]*"|'[^']*'|[^'">])*)>""", re.I)
LINKS = {"stylesheet", "icon", "apple-touch-icon", "mask-icon", "manifest", "preload", "modulepreload",
         "prefetch", "prerender", "preconnect", "dns-prefetch"}
# In a style sheet, in <style> or in an attribute, where a quotation mark can stand as &quot;.
IN_STYLE = re.compile(r"""(?:\burl\(\s*(?:["']|&quot;|&#39;)?|@import\s+["'])\s*"""
                      r"""((?:https?:)?//(?:(?!&quot;|&#39;)[^"')\s])+)""", re.I)
# A module, a request, or a style sheet that a script writes in the page.
IN_SCRIPT = re.compile(r"""(?:\bfrom\s*|\bimport\s*\(?\s*|\b(?:fetch|importScripts)\(\s*|"""
                       r"""\brel:\s*["'`]stylesheet["'`],\s*href:\s*)["'`]((?:https?:)?//[^"'`\s]+)""")


def elsewhere(url):
    """Whether an address is on another host."""
    try:
        host = urlsplit(url.strip()).hostname
    except ValueError:
        return True
    return host is not None and host not in SELF


def markup(text):
    """A page without what its scripts and comments say."""
    return COMMENT.sub("", SCRIPT.sub(r"\1</script>", text))


def outside(text, kind="html"):
    """What a page (or a style sheet, "css", or a script, "js") loads from another host."""
    if kind != "html":
        return [u for u in (IN_STYLE if kind == "css" else IN_SCRIPT).findall(text) if elsewhere(u)]
    found = [u for _, script in SCRIPT.findall(text) if DATA not in script[:100] for u in IN_SCRIPT.findall(script)]
    text = markup(text)
    found += IN_STYLE.findall(text)
    for tag, attributes in TAG.findall(text):
        if "//" not in attributes:
            continue
        value = {name.lower(): html.unescape(v.strip("\"'")) for name, v in ATTRIBUTE.findall(attributes)}
        names = LOADS.get(tag.lower(), ())
        if tag.lower() == "link" and LINKS & set(value.get("rel", "").lower().split()):
            names = ("href", "imagesrcset")
        for name in names:
            each = value.get(name, "")
            found += [part.split()[0] for part in each.split(",") if part.strip()] if "srcset" in name else [each]
    return [u for u in found if elsewhere(u)]


ASKED = re.compile(r"""\b(?:src|href)\s*=\s*["']((?:/|(?:\.\./)+)""" + FOLDER + r"""/[^"'?#]+)""")


def missing(text, page, site):
    """The files of the libraries that a page asks for and the site does not have."""
    return [address for address in ASKED.findall(markup(text))
            if not (site / address.lstrip("/") if address.startswith("/") else page.parent / address).is_file()]


def files_of(site, *kinds):
    """The files of the site of these kinds, without the libraries themselves."""
    return [path for kind in kinds for path in sorted(site.rglob(f"*.{kind}"))
            if path.relative_to(site).parts[0] != FOLDER]


def check(site):
    """Stop with a report if the site loads anything from another host, or asks for a library
    that it does not have; the number of files read."""
    files = [path for path in files_of(site, "html", "css", "js") if not path.name.endswith(NOTEBOOKS)]
    found = {}
    for path in files:
        text, kind = path.read_text(encoding="utf-8", errors="replace"), path.suffix[1:]
        for url in outside(text, kind) + (missing(text, path, site) if kind == "html" else []):
            found.setdefault(url, set()).add(path.relative_to(site).as_posix())
    if found:
        print("The site loads files from other hosts, or files of libraries that it does not have:")
        for url, where in sorted(found.items()):
            print(f"  {url}\n    in {min(where)}" + (f" and {len(where) - 1} more files" if len(where) > 1 else ""))
        print("Put a script, a style sheet or a font in LIBRARIES of latex/tools/libraries.py, whose first "
              "lines say how, and a picture in the repository.")
        sys.exit(1)
    return len(files)


def main(argv):
    options = [a for a in argv if a.startswith("-")]
    if len(argv) != 1 + len(options) or options not in ([], ["--get"], ["--check"]):
        sys.exit(__doc__)
    site = Path(argv[-1]).resolve()
    if options != ["--check"]:
        print(f"Added {get(site)} of the {len(LIBRARIES)} libraries to /{FOLDER}/")
    if not options:
        print(f"Changed the addresses of the libraries in {rewrite(site)} files")
    if options != ["--get"]:
        print(f"The {check(site)} pages, style sheets and scripts of {site} load nothing from another host")


if __name__ == "__main__":
    main(sys.argv[1:])
