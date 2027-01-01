"""Regression tests for the explicit split-anchor manifest."""
import sys
import subprocess
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import layout
import legacy_pages
import statement_sources
PAGE = '<html><head><title>Old</title></head><body><p id="kept">x</p></body></html>'
NEW = '<html><head></head><body><p id="moved">m</p><p id="equation">e</p></body></html>'

class SplitPages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base = Path(self.tmp.name)
        self.root, self.site = base / "repo", base / "site"
        (self.root / "legacy").mkdir(parents=True)
        self.table = self.root / "legacy" / "split-pages.tsv"
        self.table.write_text("/area/old/\t/area/new/\tmoved\n/area/old/\t/area/new/\tequation\n"
                              "/latex/sec-old.html\t/latex/sec-new.html\tmoved\n", encoding="utf-8", newline="\n")
        for path, body in (("area/old/index.html", PAGE), ("latex/sec-old.html", PAGE),
                           ("area/new/index.html", NEW), ("latex/sec-new.html", NEW)):
            p = self.site / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(body, encoding="utf-8", newline="\n")

    def run_it(self):
        with mock.patch.object(legacy_pages, "ROOT", self.root):
            return legacy_pages.split_pages(self.site)

    def test_explicit_routes_body_unchanged_idempotence(self):
        self.assertEqual(self.run_it(), 2)
        text = (self.site / "area/old/index.html").read_text(encoding="utf-8")
        self.assertIn('"moved": "/area/new/"', text)
        self.assertIn('"equation": "/area/new/"', text)
        self.assertNotIn('"kept":', text)
        self.assertTrue(text.endswith('<body><p id="kept">x</p></body></html>'))
        self.assertEqual(self.run_it(), 0)
        self.assertEqual(text.count(legacy_pages.SPLIT_MARKER), 1)

    def test_script_destination_behavior(self):
        self.run_it()
        html = (self.site / "area/old/index.html").read_text(encoding="utf-8")
        script = re.search(r'<script id="mm-split-anchor-redirect">(.*?)</script>', html).group(1)
        # Execute the exact injected script, not a second implementation of it.
        driver = r"""
const vm = require('node:vm');
const assert = require('node:assert/strict');
const script = JSON.parse(process.argv[1]);
for (const [hash, query, present, event, expected] of [
    ['', '', [], 'DOMContentLoaded', null],
    ['#kept', '', ['kept'], 'DOMContentLoaded', null],
    ['#unknown', '', [], 'DOMContentLoaded', null],
    ['#%ZZ', '', [], 'DOMContentLoaded', null],
    ['#moved', '?q=1', [], 'DOMContentLoaded', '/area/new/?q=1#moved'],
    ['#m%6Fved', '', [], 'DOMContentLoaded', '/area/new/#m%6Fved'],
    ['#equation', '', [], 'hashchange', '/area/new/#equation'],
    ['#moved', '', ['moved'], 'DOMContentLoaded', null],
    ['#constructor', '', [], 'DOMContentLoaded', null],
]) {
    const listeners = {};
    let actual = null;
    const context = {
        document: {addEventListener: (e, f) => listeners[e] = f,
                   getElementById: id => present.includes(id) ? {} : null},
        window: {addEventListener: (e, f) => listeners[e] = f},
        location: {hash, search: query, replace: url => actual = url},
    };
    vm.runInNewContext(script, context);
    listeners[event]();
    assert.equal(actual, expected, hash);
}
"""
        subprocess.run(["node", "-e", driver, json.dumps(script)], check=True)

    def test_myst_spa_history_routes(self):
        # The script belongs on unrelated MyST pages as well as the old page:
        # the router can navigate from them without creating a new document.
        page = self.site / "unrelated/index.html"
        page.parent.mkdir()
        page.write_text(PAGE.replace("<head>", '<head><meta name="generator" content="mystmd">'), encoding="utf-8", newline="\n")
        self.run_it()
        self.assertIn(legacy_pages.SPA_ROUTE_TAG, page.read_text(encoding="utf-8"))
        self.run_it()
        self.assertEqual(page.read_text(encoding="utf-8").count(legacy_pages.SPA_ROUTE_TAG), 1)
        script = (self.site / legacy_pages.SPA_ROUTE_ASSET).read_text(encoding="utf-8")
        driver = r"""
const vm = require('node:vm');
const assert = require('node:assert/strict');
const script = JSON.parse(process.argv[1]);
for (const [url, event, expected] of [
    ['/area/old#m%6Fved?q', 'pushState', null],
    ['/area/old?x=1#m%6Fved', 'pushState', '/area/new/?x=1#m%6Fved'],
    ['/area/old/#equation', 'replaceState', '/area/new/#equation'],
    ['/area/old/#moved', 'popstate', '/area/new/#moved'],
    ['/area/old/#kept', 'pushState', null],
    ['/area/old/#unknown', 'pushState', null],
    ['/area/old/#%ZZ', 'pushState', null],
    ['/area/new/#moved', 'pushState', null],
    ['/other/#moved', 'pushState', null],
]) {
    const location = {pathname: '/unrelated/', search: '', hash: ''};
    let actual = null;
    location.replace = url => actual = url;
    function update(url) {
        const target = new URL(url, 'https://modernmath.com');
        Object.assign(location, {pathname: target.pathname, search: target.search, hash: target.hash});
    }
    const original = function (state, title, url) {
        update(url); return 42;
    };
    const history = {pushState:original, replaceState:original};
    const listeners = {};
    const context = {history, location, queueMicrotask:f=>f(), addEventListener:(e,f)=>listeners[e]=f};
    context.window = context;
    vm.runInNewContext(script, context);
    if (event === 'popstate') {
        update(url); listeners[event]();
    } else {
        assert.equal(history[event]({}, '', url), 42);
    }
    assert.equal(actual, expected, url);
}
"""
        subprocess.run(["node", "-e", driver, json.dumps(script)], check=True)

    def test_old_myst_page_navigates_once(self):
        # An old MyST page runs both scripts in one window. A change of fragment fires
        # popstate and hashchange, and the router's first replaceState can follow the
        # inline redirect: each must still lead to a single location.replace.
        page = self.site / "area/old/index.html"
        page.write_text(PAGE.replace("<head>", '<head><meta name="generator" content="mystmd">'), encoding="utf-8", newline="\n")
        self.run_it()
        html = page.read_text(encoding="utf-8")
        self.assertIn(legacy_pages.SPA_ROUTE_TAG, html)
        inline = re.search(r'<script id="mm-split-anchor-redirect">(.*?)</script>', html).group(1)
        shared = (self.site / legacy_pages.SPA_ROUTE_ASSET).read_text(encoding="utf-8")
        driver = r"""
const vm = require('node:vm');
const assert = require('node:assert/strict');
const [inline, shared] = JSON.parse(process.argv[1]);
function load(hash) {
    const listeners = {}, replaced = [];
    const on = (e, f) => (listeners[e] = listeners[e] || []).push(f);
    const location = {pathname: '/area/old/', search: '', hash, replace: url => replaced.push(url)};
    const original = function () { return undefined; };
    const window = {history: {pushState: original, replaceState: original}, location,
                    document: {addEventListener: on, getElementById: () => null},
                    queueMicrotask: f => f(), addEventListener: on};
    window.window = window;
    const context = vm.createContext(window);
    vm.runInContext(inline, context);
    vm.runInContext(shared, context);
    const fire = (e, event = {}) => (listeners[e] || []).forEach(f => f(event));
    return {window, location, replaced, fire};
}
// Assigning location.hash: popstate, then hashchange.
let page = load('');
page.location.hash = '#moved';
page.fire('popstate'); page.fire('hashchange');
assert.deepEqual(page.replaced, ['/area/new/#moved']);
// Direct load: the inline redirect, then the router's own replaceState before the new
// document arrives; an ordinary pageshow does not reopen the way.
page = load('#moved');
page.fire('DOMContentLoaded'); page.fire('pageshow', {persisted: false});
page.window.history.replaceState({idx: 0}, '');
assert.deepEqual(page.replaced, ['/area/new/#moved']);
// A page restored from the back/forward cache may navigate again.
page.fire('pageshow', {persisted: true});
page.window.history.pushState(null, '', '');
assert.deepEqual(page.replaced, ['/area/new/#moved', '/area/new/#moved']);
"""
        subprocess.run(["node", "-e", driver, json.dumps([inline, shared])], check=True)

    def test_myst_route_taken_before_the_shared_script_runs(self):
        # React Router starts from an async module script and may navigate before the
        # deferred shared script has wrapped history: the script must still follow the
        # address it finds when it runs, and only that one.
        self.run_it()
        script = (self.site / legacy_pages.SPA_ROUTE_ASSET).read_text(encoding="utf-8")
        driver = r"""
const vm = require('node:vm');
const assert = require('node:assert/strict');
const script = JSON.parse(process.argv[1]);
for (const [path, hash, expected] of [
    ['/area/old/', '#moved', ['/area/new/#moved']],
    ['/area/old/', '#kept', []],
    ['/area/old/', '', []],
    ['/unrelated/', '#moved', []],
]) {
    const replaced = [];
    const location = {pathname: path, search: '', hash, replace: url => replaced.push(url)};
    const original = function () { return undefined; };
    const context = {history: {pushState: original, replaceState: original}, location,
                     queueMicrotask: f => f(), addEventListener: () => {}};
    context.window = context;
    vm.runInNewContext(script, context);
    assert.deepEqual(replaced, expected, path + hash);
}
"""
        subprocess.run(["node", "-e", driver, json.dumps(script)], check=True)

    def test_proofs_alias_preserves_query_and_chooses_fragment_base(self):
        path = self.site / "alias.html"
        legacy_pages.forward(path, "/area/new/#intro", "/area/old/", "sec-proofs-old")
        script = re.search(r'<script>(.*?)</script>', path.read_text(encoding="utf-8")).group(1)
        driver = r"""
const vm = require('node:vm');
const assert = require('node:assert/strict');
const script = JSON.parse(process.argv[1]);
for (const [hash, expected] of [
    ['', 'https://modernmath.com/area/new/?q=1#intro'],
    ['#sec-proofs-old', 'https://modernmath.com/area/new/?q=1#intro'],
    ['#moved', 'https://modernmath.com/area/old/?q=1#moved'],
    ['#kept', 'https://modernmath.com/area/old/?q=1#kept'],
    ['#%ZZ', 'https://modernmath.com/area/old/?q=1#%ZZ']
]) {
    let result=null;
    vm.runInNewContext(script, {location:{hash,search:'?q=1',replace:v=>result=v}});
    assert.equal(result,expected);
}
"""
        subprocess.run(["node", "-e", driver, json.dumps(script)], check=True)

    def test_missing_target_and_retained_anchor_fail(self):
        self.table.write_text("/area/old/\t/area/new/\tunknown\n", encoding="utf-8", newline="\n")
        with self.assertRaisesRegex(ValueError, "unique"):
            self.run_it()
        self.table.write_text("/area/old/\t/area/new/\tkept\n", encoding="utf-8", newline="\n")
        with self.assertRaisesRegex(ValueError, "unique"):
            self.run_it()

    def test_duplicate_target_fails(self):
        p = self.site / "area/new/index.html"
        p.write_text(NEW.replace("</body>", '<p id="moved">duplicate</p></body>'), encoding="utf-8", newline="\n")
        with self.assertRaisesRegex(ValueError, "unique"):
            self.run_it()

    def test_a_work_below_show_all(self):
        """The page has anchors for the first 15 works of its Bibliography only; its data name all."""
        def lists(page, *keys):
            (self.site / f"area.{page}.json").write_text(
                json.dumps({"references": {"cite": {"order": keys, "data": {}}}}), encoding="utf-8")
        self.table.write_text("/area/old/\t/area/new/\tcite-Work\n", encoding="utf-8", newline="\n")
        lists("old", "Other")
        lists("new", "Other", "Work")
        self.assertEqual(self.run_it(), 1)
        self.assertIn('"cite-Work": "/area/new/"', (self.site / "area/old/index.html").read_text(encoding="utf-8"))
        for old, new in ((["Work"], ["Work"]), (["Other"], ["Other"]), ([], [])):
            lists("old", *old)
            lists("new", *new)
            with self.assertRaisesRegex(ValueError, "unique"):
                self.run_it()

    def test_missing_file_or_duplicate_rule_fails(self):
        self.table.write_text("/area/old/\t/area/gone/\tmoved\n", encoding="utf-8", newline="\n")
        with self.assertRaisesRegex(ValueError, "Missing split page"):
            self.run_it()
        rule = "/area/old/\t/area/new/\tmoved\n"
        self.table.write_text(rule * 2, encoding="utf-8", newline="\n")
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            self.run_it()

class CitationsOfSplitPages(unittest.TestCase):
    def test_no_work_is_forwarded_from_a_page_that_names_it(self):
        """The Bibliography of a page has each work that its text or the boxes under its statements
        name. If a work comes back to a page, its row in split-pages.tsv goes: split_pages() refuses
        it, but only after both sites are built."""
        site_map, page = statement_sources.site_map, {}
        for stem in layout.stems():
            area, _, name = stem.partition("/")
            page["/" + "/".join(re.sub(r"^\d+-", "", part) for part in (area, name)) + "/"] = stem
        named = {}
        for s in site_map.read(layout.LATEX)["statements"]:
            for _, row in statement_sources.rows(s["text"]):
                named.setdefault(s["file"], set()).update(p[1] for p in row if p[0] == "cite")
        checked = 0
        for line in (ROOT / "legacy" / "split-pages.tsv").read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or "\tcite-" not in line:
                continue
            old, _, anchor = line.split("\t")
            stem, key = page[old], anchor.removeprefix("cite-")
            text = (ROOT / "myst" / f"{stem}.md").read_text(encoding="utf-8")
            roles = re.findall(r"\{cite(?::\w+)?\}`([^`]*)`", text)
            self.assertNotIn(key, named.get(stem, set()) | {k.strip() for r in roles for k in re.split("[,;]", r)},
                             f"{old} names {key} again: delete its row in legacy/split-pages.tsv")
            checked += 1
        self.assertTrue(checked)


if __name__ == "__main__":
    unittest.main()
