#!/usr/bin/env python3
"""Isolated #635 browser benchmark. Never deploys, never reads credentials.

All documents and their resources are mirrored from the public origin into two
loopback-only HTTP servers. Compression/cache policy is identical for both
variants. Browser transfers and timings describe this controlled local mirror,
not the public site's actual visitor performance.
"""
import argparse
import gzip
import hashlib
import json
import re
import statistics
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from shared_hydration import experiment

ORIGIN = "https://modernmath.com"
ROUTES = {
    "/group-theory/profinite-groups/": "profinite.html",
    "/group-theory/automorphism-groups/": "automorphism.html",
    "/topological-groups/subgroups-quotients-products/": "quotients.html",
    "/general-topology/sequence-spaces/": "topology-sequence.html",
    "/functional-analysis/classical-sequence-spaces/": "classical-sequence.html",
}
PAGES = list(ROUTES)
ASSET = re.compile(r"^/(?:_assets/|_public/|libraries/|search/|images/|__mm_experiment__/)|\.(?:js|css|data|json|svg|png|webp|jpe?g|ico|woff2?|ttf|otf)$", re.I)

class SameHostRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        u = urlsplit(newurl)
        if u.scheme != "https" or u.netloc != "modernmath.com":
            raise ValueError("cross-origin redirect refused")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

OPENER = urllib.request.build_opener(SameHostRedirect())

def public_get(path):
    if not path.startswith("/") or path.startswith("//") or ".." in path.split("/"):
        raise ValueError("invalid public path")
    req = urllib.request.Request(ORIGIN + path, headers={
        "Accept-Encoding": "identity", "Cache-Control": "no-cache",
        "User-Agent": "ModernMath research benchmark (public snapshots)"
    })
    with OPENER.open(req, timeout=30) as response:
        if response.status != 200 or urlsplit(response.url).netloc != "modernmath.com":
            raise ValueError("unexpected origin/status")
        data = response.read(40_000_001)
        if len(data) > 40_000_000:
            raise ValueError("resource exceeds benchmark bound")
        return data, response.headers.get("Content-Type", "application/octet-stream")

class Mirror(ThreadingHTTPServer):
    daemon_threads = True
    def __init__(self, root, cache, lock):
        self.root = root
        self.cache = cache
        self.lock = lock
        self.failed = set()
        self.asset_locks = {}
        self.deny_shared = False
        super().__init__(("127.0.0.1", 0), Handler)

    @property
    def base(self):
        return f"http://127.0.0.1:{self.server_port}"

class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        path = urlsplit(self.path).path
        if path + "/" in ROUTES:
            self.send_response(308)
            self.send_header("Location", path + "/")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        try:
            if path in ROUTES:
                data = (self.server.root / ROUTES[path]).read_bytes()
                mime, policy = "text/html; charset=utf-8", "no-cache"
            elif path.startswith("/__mm_experiment__/"):
                if self.server.deny_shared:
                    self.send_error(404, "Intentional missing experiment asset")
                    return
                if not re.fullmatch(r"/__mm_experiment__/shared-[0-9a-f]{64}\.js", path):
                    raise ValueError("bad experiment path")
                data = (self.server.root / path.lstrip("/")).read_bytes()
                mime, policy = "application/javascript", "public, max-age=31536000, immutable"
            elif ASSET.search(path) and not path.startswith("//") and ".." not in path.split("/"):
                # Shared upstream byte cache, separate browser-cache origins.
                key = self.path
                with self.server.lock:
                    asset_lock = self.server.asset_locks.setdefault(key,threading.Lock())
                with asset_lock:
                    if key not in self.server.cache:
                        self.server.cache[key] = public_get(key)
                    data, mime = self.server.cache[key]
                if path.endswith(".js"): mime = "application/javascript"
                if path.endswith(".data"): mime = "text/x-script"
                policy = "public, max-age=86400"
            else:
                raise ValueError("unrecognised route")
        except Exception as exc:
            self.server.failed.add((path, str(exc)[:150]))
            self.send_error(404)
            return
        compress = "gzip" in self.headers.get("Accept-Encoding", "") and (
            mime.startswith("text/") or "javascript" in mime or "json" in mime
        )
        if compress:
            data = gzip.compress(data, compresslevel=6, mtime=0)
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", policy)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Vary", "Accept-Encoding")
        if compress:
            self.send_header("Content-Encoding", "gzip")
        self.end_headers()
        try: self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError): pass

    def log_message(self, *args): pass

OBSERVE = """() => {
  window.__mmLcp = null;
  window.__mmLongTasks = 0;
  try { new PerformanceObserver(l=>{window.__mmLcp=l.getEntries().at(-1)?.startTime})
    .observe({type:'largest-contentful-paint', buffered:true}); } catch(e){}
  try { new PerformanceObserver(l=>{window.__mmLongTasks+=l.getEntries().length})
    .observe({type:'longtask', buffered:true}); } catch(e){}
}"""

def snapshot(page):
    r = page.evaluate("""() => {
      const a=document.querySelector('article');
      const n=performance.getEntriesByType('navigation')[0];
      const rs=performance.getEntriesByType('resource');
      const totals=rs.reduce((s,r)=>s+r.transferSize,n?.transferSize||0);
      return {heading:document.querySelector('h1')?.textContent||null,
        canonical:document.querySelector('link[rel=canonical]')?.getAttribute('href'),
        description:document.querySelector('meta[name=description]')?.content,
        article:a?.textContent||null, labels:[...a?.querySelectorAll('[id]')||[]].map(x=>x.id),
        math:a?.querySelectorAll('math').length||0,
        details:a?.querySelectorAll('details').length||0,
        duration:n?.duration||null, transferred:totals,
        document_transfer:n?.transferSize||0,
        shared:rs.filter(r=>r.name.includes('/__mm_experiment__/')).map(r=>({
          transfer:r.transferSize, encoded:r.encodedBodySize, duration:r.duration})),
        lcp:window.__mmLcp??null, long_tasks:window.__mmLongTasks??null
      };
    }""")
    if r["article"] is not None:
        r["article_sha256"] = hashlib.sha256(r.pop("article").encode()).hexdigest()
    else:
        r.pop("article")
        r["article_sha256"] = None
    r["labels_sha256"] = hashlib.sha256(json.dumps(r.pop("labels")).encode()).hexdigest()
    return r

def visit(page, url):
    response = page.goto(url, wait_until="load", timeout=60000)
    if response is None or response.status != 200:
        raise RuntimeError(f"document did not return 200: {url}")
    page.locator("article h1").wait_for(timeout=10000)
    page.wait_for_timeout(1400)
    return snapshot(page)

def interaction(page):
    out = {}
    proof = page.locator("article details.myst-proof").first
    if proof.count():
        try:
            summary = proof.locator("summary").first
            before = proof.evaluate("el=>el.open")
            summary.click(timeout=6000)
            out["proof_toggle"] = proof.evaluate("el=>el.open") != before
            summary.click(timeout=6000)
        except Exception as exc:
            out["proof_toggle"] = False
            out["proof_error"] = str(exc)[:150]
    else:
        out["proof_toggle"] = None
    search = page.locator("button.myst-search-bar").first
    try:
        search.click(timeout=6000)
        page.wait_for_timeout(500)
        inputs = page.locator("input:visible")
        out["search_input"] = inputs.count() > 0
        out["search_query_visible_result"] = None
        if inputs.count() == 1:
            inputs.first.fill("profinite group")
            page.wait_for_timeout(1600)
            dialog = page.get_by_role("dialog").filter(has=inputs.first)
            if dialog.count() == 1:
                out["search_query_visible_result"] = dialog.locator(
                    'a[href*="/group-theory/profinite-groups"]:visible').count() > 0
        page.keyboard.press("Escape")
    except Exception as exc:
        out["search_input"] = False
        out["search_error"] = str(exc)[:150]
    return out

def run_browser(mirrors, repeat):
    from playwright.sync_api import sync_playwright
    result, diagnostics, nojs, ui = [], [], [], []
    missing_asset = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=[
            "--disable-dev-shm-usage",
            "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1, EXCLUDE localhost",
        ])
        try:
            # Warm the shared *server* asset cache, not the measured contexts.
            for name, mirror in mirrors.items():
                ctx = browser.new_context()
                try:
                    pg = ctx.new_page()
                    for path in PAGES[:3]:
                        visit(pg, mirror.base + path)
                finally:
                    ctx.close()
            for i in range(repeat):
                order = list(mirrors) if i % 2 == 0 else list(reversed(mirrors))
                for name in order:
                    mirror = mirrors[name]
                    ctx = browser.new_context(service_workers="block")
                    ctx.add_init_script("("+OBSERVE+")()")
                    pg = ctx.new_page()
                    errors, failures = [], []
                    pg.on("pageerror", lambda exc: errors.append(str(exc)[:300]))
                    pg.on("requestfailed", lambda req: failures.append(
                        [urlsplit(req.url).path, req.failure]))
                    try:
                        for number, path in enumerate(PAGES[:3]):
                            r = visit(pg, mirror.base+path)
                            r.update(variant=name, repeat=i, visit=number, path=path)
                            result.append(r)
                            diagnostics.append({"variant":name,"repeat":i,"path":path,
                                                "page_errors":errors[:], "request_failures":failures[:]})
                            errors.clear(); failures.clear()
                    finally:
                        ctx.close()
            for name, mirror in mirrors.items():
                ctx = browser.new_context()
                try:
                    pg = ctx.new_page()
                    visit(pg, mirror.base+PAGES[0]+"#thm-profinite-characterisation")
                    out = interaction(pg)
                    out.update(variant=name, direct_anchor=pg.locator("#thm-profinite-characterisation").count()==1)
                    # Existing cross-page reference, using the theme's normal navigation.
                    link = pg.locator('article a.hover-link[href^="/topological-groups/subgroups-quotients-products#"]').first
                    try:
                        link.hover(timeout=6000)
                        preview = pg.get_by_role("complementary").filter(has_text="(Inverse limits)").filter(has_text="Definition")
                        try:
                            preview.first.wait_for(state="visible",timeout=5000)
                            preview_text = preview.first.inner_text()
                            out["hover_preview_observed"] = "inverse system" in preview_text.lower()
                            out["hover_preview_text_sha256"] = hashlib.sha256(preview_text.encode()).hexdigest()
                        except Exception as exc:
                            out["hover_preview_observed"] = False
                            out["hover_preview_error"] = str(exc)[:200]
                        before = pg.evaluate("performance.timeOrigin")
                        link.click(timeout=6000)
                        pg.wait_for_url("**/topological-groups/subgroups-quotients-products**",timeout=12000)
                        pg.wait_for_timeout(1200)
                        out["navigation_heading"] = pg.locator("article h1").text_content(timeout=6000)
                        out["client_side_navigation"] = pg.evaluate("performance.timeOrigin") == before
                    except Exception as exc:
                        out["navigation_error"] = str(exc)[:200]
                    ui.append(out)
                finally: ctx.close()
                ctx = browser.new_context(java_script_enabled=False)
                try:
                    pg = ctx.new_page()
                    pg.goto(mirror.base+PAGES[0],wait_until="load",timeout=60000)
                    # Locator extraction works with document script disabled.
                    nojs.append({"variant":name,
                        "heading":pg.locator("article h1").text_content(),
                        "article_sha256":hashlib.sha256(pg.locator("article").text_content().encode()).hexdigest(),
                        "math":pg.locator("article math").count()})
                finally: ctx.close()
            # Deliberate failure of the synchronously loaded shared asset, on
            # the loopback candidate only. A fresh context avoids a cache hit.
            mirror = mirrors["experimental"]
            mirror.deny_shared = True
            ctx = browser.new_context(service_workers="block")
            pg = ctx.new_page()
            errors, failures, shared_status = [], [], []
            pg.on("pageerror", lambda exc: errors.append(str(exc)[:300]))
            pg.on("requestfailed", lambda req: failures.append([urlsplit(req.url).path, req.failure]))
            pg.on("response", lambda res: shared_status.append(res.status) if "/__mm_experiment__/" in res.url else None)
            try:
                try:
                    missing_asset["snapshot"] = visit(pg,mirror.base+PAGES[0])
                    missing_asset["heading_visible"] = pg.locator("article h1").is_visible()
                    missing_asset["anchor_present"] = pg.locator("#thm-profinite-characterisation").count() == 1
                except Exception as exc:
                    missing_asset["visit_error"] = str(exc)[:300]
                missing_asset.update(page_errors=errors, request_failures=failures,shared_response_status=shared_status)
            finally:
                ctx.close()
                mirror.deny_shared = False
        finally:
            browser.close()
    return result, diagnostics, nojs, ui, missing_asset

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--repeat",type=int, default=3, choices=range(1,6))
    parser.add_argument("--snapshots",type=Path, help="Use exact named local snapshots (no production writes)")
    parser.add_argument("--prepare-only",action="store_true",help="Perform static preparation without browser")
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    original=args.out/"original"; original.mkdir()
    paths=[original/name for name in ROUTES.values()]
    for route,name in ROUTES.items():
        data=(args.snapshots/name).read_bytes() if args.snapshots else public_get(route)[0]
        if ('<link rel="canonical" href="'+ORIGIN+route+'"').encode() not in data:
            raise ValueError("unexpected canonical at "+route)
        (original/name).write_bytes(data)
    experimental=args.out/"experimental"
    data=experiment(paths,experimental)
    result={"model":data,"scope":"local mirror, not public web vitals", "browser_executed":False}
    report=args.out/"browser-benchmark.json"
    report.write_text(json.dumps(result,indent=2)+"\n")
    if args.prepare_only:
        print(json.dumps(result,indent=2));return
    cache, lock = {}, threading.Lock()
    mirrors={"original":Mirror(original,cache,lock),"experimental":Mirror(experimental,cache,lock)}
    threads=[threading.Thread(target=m.serve_forever,daemon=True) for m in mirrors.values()]
    for t in threads:t.start()
    try:
        rows, diagnostics, nojs, ui, missing_asset=run_browser(mirrors,args.repeat)
        result.update(browser_executed=True,rows=rows,diagnostics=diagnostics,nojs=nojs,ui=ui,missing_asset=missing_asset)
        fields=("heading","canonical","description","article_sha256","labels_sha256","math","details")
        parity=[]
        for i in range(args.repeat):
            for n,path in enumerate(PAGES[:3]):
                pair=[r for r in rows if r["repeat"]==i and r["visit"]==n]
                diff=[f for f in fields if len(pair)!=2 or pair[0][f]!=pair[1][f]]
                parity.append({"repeat":i,"path":path,"differences":diff})
        summary={}
        for name in mirrors:
            summary[name]={}
            for n,label in enumerate(("cold","warm1","warm2")):
                selected=[r for r in rows if r["visit"]==n and r["variant"]==name]
                summary[name][label]={f:statistics.median([r[f] for r in selected if r[f] is not None])
                                       if any(r[f] is not None for r in selected) else None
                                       for f in ("transferred","document_transfer","duration","lcp","long_tasks")}
        result.update(parity=parity,summary=summary,mirror_failures={k:sorted(v.failed) for k,v in mirrors.items()})
        # The harness is an evidence collection tool; do not equate its exit status with release approval.
        result["core_parity"]=all(not p["differences"] for p in parity)
        result["nojs_parity"]=len(nojs)==2 and all(nojs[0][f]==nojs[1][f] for f in ("heading","article_sha256","math"))
        result["warm_cache_observed"]=all(
            bool(r["shared"]) and all(s["transfer"]==0 for s in r["shared"])
            for r in rows if r["variant"]=="experimental" and r["visit"]>0)
        report.write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps({k:result[k] for k in ("summary","core_parity","nojs_parity","warm_cache_observed","ui","mirror_failures","missing_asset")},indent=2))
    finally:
        for m in mirrors.values():m.shutdown();m.server_close()

if __name__=="__main__":main()
