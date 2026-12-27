#!/usr/bin/env python3
"""The libraries that the pages load, served by modernmath.com itself.

A page that loads a file from another host gives that host the network address of its
reader. No page of ModernMath does (latex/tools/privacy.html tells readers so, and
check_site.py stops the build at a page that would): the libraries that draw the formulas
and the graphs are copied from npm into the site, at /vendor/<package>@<version>/, with the
paths of their packages.

    python3 latex/tools/libraries.py SITE           copies them into SITE/vendor/
    python3 latex/tools/libraries.py --theme SITE   and has the pages that mystmd built use them

LIBRARIES gives the version of each package, the checksum of its archive (the
dist.integrity of `npm view <package>@<version>`), and the files that the site needs. To
move to another version, change the version and the checksum here and the addresses in the
pages; for MathJax, see also mathjax_names.py, and for KaTeX, KATEX in light_pages.py. An
archive with another checksum stops the build. Each library is published with its licence.

The theme of the MyST site names its own style sheets, in the pages and in its scripts, which
write the head of the page again once it has loaded, so --theme changes the addresses in both.
Two of them style plots of Matplotlib, which ModernMath does not have: they are left empty. If a
new version of the theme loads something else from another host, --theme stops the build and
says what to add here.

The scripts of the theme that run notebooks (thebe-core.min.js) also name other hosts. They
ask them for something only when a reader starts a notebook, and ModernMath has none.
"""
import base64
import hashlib
import io
import re
import sys
import tarfile
import urllib.request
from pathlib import Path

REGISTRY = "https://registry.npmjs.org"
CDN = "https://cdn.jsdelivr.net/npm/"
VENDOR = "/vendor/"

# (package, version): (checksum, files). A file that ends in "/" is a folder.
LIBRARIES = {
    # The formulas of the LaTeX site, the proof trees and /msc/. Besides tex-svg.js: the packages
    # that it loads for some formulas, and what a reader can choose in the menu of a formula,
    # another way to draw it and the explorer with its spoken text.
    ("mathjax", "3.2.2"): (
        "sha512-Bt+SSVU8eBG27zChVewOicYs7Xsdt40qm4+UpHyX7k0/O9NliPc+x77k1/FEsPsjKPZGJvtRZM1vO+geW0OhGw==",
        ["LICENSE", "es5/tex-svg.js", "es5/input/tex/extensions/", "es5/input/mml.js", "es5/input/mml/", "es5/output/", "es5/a11y/", "es5/sre/"]),
    # The style sheet of the formulas of the MyST site, which the theme names.
    ("katex", "0.15.2"): (
        "sha512-FfZ/f6f8bQdLmJ3McXDNTkKenQkoXkItpW0I9bsG2wgb+8JAY5bwpXFtI8ZVrg5hc1wo1X/UIhdkVMpok46tEQ==",
        ["LICENSE", "dist/katex.min.css", "dist/fonts/"]),
    # Draws the formulas of its longest pages (light_pages.py).
    ("katex", "0.15.6"): (
        "sha512-UpzJy4yrnqnhXvRPhjEuLA4lcPn6eRngixW7Q3TJErjg3Aw2PuLFBzTkdUb89UtumxjhHTqL3a5GDGETMSwgJA==",
        ["LICENSE", "dist/katex.min.js"]),
    # The atlas and the tree of ModernMath.
    ("d3", "7.9.0"): (
        "sha512-e1U46jVP+w7Iut8Jt8ri1YsPOvFpg46k+K8TpCb0P+zjCkjkPnV7WzfDJzMHy1LnA+wj5pLT1wjO901gLXeEhA==",
        ["LICENSE", "dist/d3.min.js"]),
    # The dependency graphs.
    ("@dagrejs/dagre", "1.1.4"): (
        "sha512-QUTc54Cg/wvmlEUxB+uvoPVKFazM1H18kVHBQNmK2NbrDR5ihOCR6CXLnDSZzMcSQKJtabPUWridBOlJM3WkDg==",
        ["LICENSE", "dist/dagre.min.js"]),
}

# Style sheets of the theme for plots of Matplotlib, and what stands in their place: nothing, each
# with a name of its own, since the theme leaves out a style sheet that it has already.
UNUSED = {
    CDN + "jupyter-matplotlib@0.11.3/css/mpl_widget.css": "data:text/css,/*mpl_widget*/",
    "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.css": "data:text/css,/*font-awesome*/",
}
# A style sheet in a script of the theme: {rel:`stylesheet`,href:`https://...`
IN_SCRIPT = re.compile(r"""rel:\s*[`"']stylesheet[`"'],\s*href:\s*[`"'](https?://[^`"']+)""")


def archive(package, version):
    """The archive of a package, from npm."""
    name = package.split("/")[-1]
    with urllib.request.urlopen(f"{REGISTRY}/{package}/-/{name}-{version}.tgz", timeout=120) as answer:
        return answer.read()


def checksum(data):
    return "sha512-" + base64.b64encode(hashlib.sha512(data).digest()).decode()


def wanted(path, files):
    """Whether a file of an archive belongs to the site. Of the fonts, browsers take WOFF2."""
    if path.endswith((".ttf", ".woff")) and "/fonts/" in path and "woff-v2" not in path:
        return False
    return any(path.startswith(f) if f.endswith("/") else path == f for f in files)


def copy(site, fetch=archive):
    """Writes the libraries into site/vendor/, those that are not there yet, and gives the number
    of files."""
    count = 0
    for (package, version), (expected, files) in LIBRARIES.items():
        folder = site / VENDOR.strip("/") / f"{package}@{version}"
        if folder.exists():
            continue
        data = fetch(package, version)
        if checksum(data) != expected:
            sys.exit(f"{package}@{version} from {REGISTRY} is not the archive of LIBRARIES: its checksum is {checksum(data)}")
        found = set()
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
            for member in tar:
                path = member.name.partition("/")[2]   # without "package/"
                if not member.isfile() or ".." in path.split("/") or not wanted(path, files):
                    continue
                target = folder / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(tar.extractfile(member).read())
                found.add(path)
        missing = [f for f in files if not any(p.startswith(f) for p in found)]
        if missing:
            sys.exit(f"{package}@{version} has no {', '.join(missing)}")
        count += len(found)
    return count


def own(text):
    """A page or a script of the theme, with the addresses of this site for the libraries."""
    for (package, version) in LIBRARIES:
        text = text.replace(f"{CDN}{package}@{version}/", f"{VENDOR}{package}@{version}/")
    for address, instead in UNUSED.items():
        text = text.replace(address, instead)
    return text


def theme(site):
    """Has the pages that mystmd built, and the scripts of its theme, load the libraries from this
    site. Gives the number of files changed."""
    count, elsewhere = 0, set()
    for path in [*sorted(site.rglob("*.html")), *sorted((site / "_assets").glob("*.js"))]:
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".html" and 'content="mystmd"' not in text[:text.find("</head>")]:
            continue
        new = own(text)
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            count += 1
        if path.suffix == ".js":
            elsewhere.update(IN_SCRIPT.findall(new))
        else:
            elsewhere.update(re.findall(r'<link rel="stylesheet" href="(https?://[^"]+)"', new[:new.find("</head>")]))
    if elsewhere:
        sys.exit("The theme of the MyST site loads from other hosts, which would then know the network addresses of "
                 "the readers: " + ", ".join(sorted(elsewhere)) + ". Add these files to LIBRARIES in "
                 "latex/tools/libraries.py, or to UNUSED if ModernMath does not need them.")
    return count


def main(argv):
    themed = argv[:1] == ["--theme"]
    if len(argv) != 1 + themed:
        sys.exit(__doc__)
    site = Path(argv[-1]).resolve()
    print(f"Copied {copy(site)} files of {len(LIBRARIES)} libraries into {VENDOR}")
    if themed:
        print(f"{theme(site)} pages and scripts of the MyST site load them from there")


if __name__ == "__main__":
    main(sys.argv[1:])
