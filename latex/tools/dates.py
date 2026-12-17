#!/usr/bin/env python3
"""When the text of each entry last changed, read from the history of the repository.

The date of an entry is that of the newest commit that changed what its MyST file says:
commits that only moved or renumbered the file, or changed its front matter (the
description for search engines) or its spacing, do not count. It is shown at the foot of
the MyST page (myst/tools/source_links.py) and given to search engines and programs in the
head of the page (myst/tools/head_tags.py), in the sitemap (msc/tools/sitemap.py) and in
the Markdown copies and the statements file (copies.py).

It needs the whole history: the build workflow checks it out with `fetch-depth: 0`. In a
shallow clone there are no dates (whole_history), and the pages go without them.

Usage: python3 latex/tools/dates.py        lists the entries with their dates, newest first
"""
import functools
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

FRONT_MATTER = re.compile(r"\A---\n.*?\n---\n", re.S)


def git(*args, text=None):
    """The output of git on the repository, with its dates in UTC; None if git fails."""
    done = subprocess.run(["git", "-C", str(layout.ROOT), "-c", "core.quotePath=false", *args],
                          input=text, capture_output=True, env=dict(os.environ, TZ="UTC"))
    return done.stdout if done.returncode == 0 else None


def blobs(names):
    """The contents of the given objects, by their names."""
    out = git("cat-file", "--batch", text="".join(f"{n}\n" for n in names).encode()) or b""
    found, at = {}, 0
    while at < len(out):
        end = out.index(b"\n", at)
        name, _, size = out[at:end].split()
        found[name.decode()] = out[end + 1:end + 1 + int(size)].decode("utf-8")
        at = end + int(size) + 2
    return found


def says(text):
    """What a MyST file says: its text without the front matter and the spacing."""
    return " ".join(FRONT_MATTER.sub("", text.replace("\r\n", "\n")).split())


def changes():
    """The commits that touched the MyST files, newest first: their dates, and for each file
    its path before and after, with the names of both contents."""
    out = git("log", "--no-merges", "-M", "--raw", "--no-abbrev", "--date=short-local",
              "--format=@%cd", "--", "myst")
    commits = []
    for line in (out or b"").decode("utf-8").splitlines():
        if line.startswith("@"):
            commits.append((line[1:], []))
        elif line.startswith(":"):
            (*_, old, new, _), *paths = [line.split("\t")[0].split(), *line.split("\t")[1:]]
            commits[-1][1].append((paths[0], paths[-1], old, new))
    return commits


def whole_history():
    """Whether the history of this checkout goes back to its first commit. Whether git calls
    the repository shallow does not tell: the workflow fetches another branch with --depth=1."""
    first = git("rev-list", "--max-parents=0", "HEAD")
    cut = git("rev-parse", "--path-format=absolute", "--git-path", "shallow")
    if not first or not cut:
        return False
    cut = Path(cut.decode().strip())
    return not cut.is_file() or not set(first.split()) & set(cut.read_bytes().split())


@functools.lru_cache(maxsize=None)
def modified():
    """The date (YYYY-MM-DD) when the text of each MyST page last changed, by its path
    ("myst/46-functional-analysis/07-duality.md"); {} in a shallow clone."""
    if not whole_history():
        return {}
    path = {p.relative_to(layout.ROOT).as_posix(): None for p in layout.myst_pages()}
    path["myst/guide.md"] = None
    path = {p: p for p in path}        # each page, with its path at the commit being read
    steps = []                         # (date, page, old content, new content)
    for day, files in changes():
        now = {new: (old, a, b) for old, new, a, b in files}
        for page, at in path.items():
            if at in now:
                old, a, b = now[at]
                path[page] = old
                steps.append((day, page, a, b))
    text = {n: says(t) for n, t in blobs({n for _, _, *ab in steps for n in ab
                                          if set(n) != {"0"}}).items()}
    found = {}
    for day, page, a, b in steps:
        if page not in found and text.get(a) != text.get(b):
            found[page] = day
    return found


def written(day):
    """A date as the pages show it: 17 December 2026."""
    day = date.fromisoformat(day)
    return f"{day.day} {day:%B %Y}"


def main():
    found = modified()
    if not found:
        sys.exit("No dates: the history of the repository is not here (shallow clone)")
    for page, day in sorted(found.items(), key=lambda x: (x[1], x[0]), reverse=True):
        print(day, page)


if __name__ == "__main__":
    main()
