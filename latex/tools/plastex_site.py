#!/usr/bin/env python3
"""Run plasTeX for the website, without its work that grows with the square of the pages.

plasTeX's layout of a page (default-layout.jinja2) looks for the `document` environment by
walking the whole encyclopaedia, once for every page. There is one such environment, and it
does not change while the pages are written: here it is looked for once. The output is that of
the command `plastex`, whose arguments this takes.

build.sh also gives `--toc-depth=1`: the layout writes the table of contents in every page, and
postprocess.py puts the menu of the site in its place (menu.Menu.put), so the areas suffice.

In December 2026, with about 700 pages, these two things took nine tenths of the two seconds that
each page needed, and all pages took 25 minutes of the build.

Usage: python3 tools/plastex_site.py ARGUMENTS OF plastex
"""


def find_document_once(cls):
    """Let cls.getElementsByTagName("document") keep what it finds, for each document."""
    search = cls.getElementsByTagName

    def get_elements_by_tag_name(self, name):
        if name != "document":
            return search(self, name)
        if not getattr(self, "found_document", None):  # nothing is kept before it is there
            self.found_document = search(self, name)
        return self.found_document

    cls.getElementsByTagName = get_elements_by_tag_name


if __name__ == "__main__":
    import plasTeX
    from plasTeX.client import plastex
    find_document_once(plasTeX.TeXDocument)
    plastex()
