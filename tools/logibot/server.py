#!/usr/bin/env python3
"""LogiBot on the web: a search page that LogiBot answers on, as a pilot or in public.

Serves:

  /logibot/        the page (page.html): the search of today as you type and, when asked,
                   the answer of LogiBot;
  /logibot/pictures/...  the pictures of LogiBot (pictures/);
  /logibot/privacy what is kept of a question, and for how long (privacy.html);
  /logibot/status  whether LogiBot can answer here, and if not, why;
  /logibot/ask     takes {"question", "conversation"} and gives the events of
                   agent.Conversation.ask, one JSON object a line, as they come;
  /search/...      the search of the site, built from the sources of this checkout.

Everything else is sent on to modernmath.com, so that the links of the results work.

The pilot (the default) is for this computer alone, at http://127.0.0.1:8770/logibot/ . It
stops asking LogiBot once this run has cost --limit dollars at list prices, and writes each
question to _site/logibot-pilot/questions.jsonl, with what LogiBot looked up and cited, the
time and the cost.

With --public https://ask.example.org it answers everybody at that address, with the limits and
the short memory of public.py. It still listens on this computer alone: a web server on the
same computer (online/Caddyfile) takes the visitors and gives their address in X-Forwarded-For.
--search names a folder made by "library.py build", and --data where the server keeps its
records. online/README.md says how to set all this up.

In both, only the page of the server itself can ask (own_page()), since each answer costs money.

Usage:
  python tools/logibot/server.py [--port 8770] [--limit 5]
  python tools/logibot/server.py --public https://ask.example.org --search <folder> --data <folder>
"""
import argparse
import base64
import gzip
import json
import re
import secrets
import string
import sys
import threading
import time
import traceback
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

import agent
import library as lib
import public

LIVE = "https://modernmath.com"
LONGEST = 1000        # characters of a question
CONVERSATIONS = 500   # kept at the same time
TYPES = {".js": "text/javascript", ".json": "application/json", ".html": "text/html"}
PRIVATE = {"sources.json"}   # for LogiBot, not for the page
RESTING = "LogiBot cannot answer at the moment."


class Pilot:
    """What the requests share: the library, the client, the conversations and the record.
    With a gate (public.Gate) and an origin, such as https://ask.example.org, it is public."""

    def __init__(self, library, limit, site=lib.SITE, connect=agent.connect, gate=None, origin=""):
        self.library, self.limit, self.site, self._connect = library, limit, Path(site), connect
        self.gate, self.origin = gate, origin
        self.host = urlsplit(origin).netloc
        self.lock = threading.Lock()
        self.connected = None
        self.conversations = {}    # id given to the page -> (Conversation, its lock, when it began)
        self.spent = 0.0

    def connect(self):
        """(client, ids) of agent.connect, asked for until it succeeds."""
        if self.connected is None:
            self.connected = self._connect()
        return self.connected

    def why_not(self):
        """Why LogiBot cannot answer here, or ""."""
        try:
            self.connect()
        except agent.NotReady as err:
            return RESTING if self.gate else str(err)
        return ""

    def conversation(self, name):
        """(id, conversation, its lock): the one named, or a new one. One that is about to be
        deleted at Anthropic (public.HOURS) is not gone on with."""
        with self.lock:
            talk, busy, began = self.conversations.get(name) or (None, None, None)
            if talk and public.now() - began < timedelta(hours=public.HOURS - 1):
                return name, talk, busy
        client, ids = self.connect()
        name = secrets.token_urlsafe(16)
        talk, busy = agent.Conversation(client, ids, self.library, self.host), threading.Lock()
        with self.lock:
            while len(self.conversations) >= CONVERSATIONS:
                self.conversations.pop(next(iter(self.conversations)))
            self.conversations[name] = (talk, busy, public.now())
        return name, talk, busy

    def ask(self, question, name, address=""):
        """The events of one question; the first gives the id of the conversation. address is
        that of the reader, for the gate."""
        if self.gate:
            why = self.gate.enter(address)
        else:
            why = "" if self.spent < self.limit else f"The pilot has reached its limit of ${self.limit:.2f} for this run of the server."
        if why:
            yield {"type": "error", "text": why}
            return
        cost = 0.0
        try:
            try:
                name, talk, busy = self.conversation(name)
            except agent.NotReady as err:
                yield {"type": "error", "text": RESTING if self.gate else str(err)}
                return
            if not busy.acquire(blocking=False):
                yield {"type": "error", "text": "LogiBot is still answering your last question."}
                return
            start, before, steps, last = time.monotonic(), talk.dollars, [], {}
            try:
                yield {"type": "conversation", "id": name}
                for event in talk.ask(question):
                    if event["type"] == "step":
                        steps.append(event["text"])
                    elif event["type"] in ("answer", "error"):
                        last = event
                    yield self.said(event)
            except Exception:   # a fault of the server: its traceback goes to the window of the server
                traceback.print_exc()
                last = {"type": "error", "ours": True, "text": "Something went wrong in the server. Its window shows what."}
                yield self.said(last)
            finally:
                busy.release()
                cost = talk.dollars - before
                if self.gate and talk.reached:
                    cost = max(cost, public.LEAST if last.get("type") == "answer" else public.RESERVE)
                self.record(dict(at=datetime.now(timezone.utc).isoformat(timespec="seconds"), question=question,
                                 steps=steps, cited=last.get("cited", []), lost=last.get("lost", []), gap=last.get("gap", False),
                                 answer="".join(p.get("text") or f"[[{p['cite']}]]" for p in last.get("parts", [])),
                                 error=last.get("text", "") if last.get("type") != "answer" else "",
                                 seconds=round(time.monotonic() - start, 1), dollars=round(cost, 4)))
        finally:
            with self.lock:
                self.spent += cost
            if self.gate:
                self.gate.leave(cost)

    def said(self, event):
        """The event as the reader sees it: in public, without the details of our own faults."""
        if not (self.gate and event.get("ours")):
            return event
        print("logibot: " + event["text"], file=sys.stderr, flush=True)
        return {"type": "error", "text": RESTING + " Try again later; the search below works as always."}

    def record(self, row):
        with self.lock:
            if self.gate:
                self.gate.record(row)
            else:
                with open(self.site / "questions.jsonl", "a", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps(row, ensure_ascii=False) + "\n")

    def forget(self):
        """Deletes what public.py says is too old, here and at Anthropic."""
        self.gate.forget()
        client, ids = self.connect()
        return public.forget_conversations(client, ids["agent"], self.host)


class File:
    """A file as it is sent, also compressed, with a mark by which a browser knows it again."""

    def __init__(self, body, kind, cache="no-cache", **headers):
        self.body, self.kind, self.zipped = body, kind, None
        self.headers = {"Cache-Control": cache, "ETag": f'"{sha256(body).hexdigest()[:20]}"', **headers}
        if not kind.startswith("image/"):
            self.zipped = gzip.compress(body, 6, mtime=0)
            self.headers["Vary"] = "Accept-Encoding"


def own_files(pilot):
    """address -> File, for all that the server gives itself."""
    files = {}
    for f in (pilot.site / "search").iterdir():
        if f.suffix in TYPES and f.name not in PRIVATE:
            lasting = f.name.startswith("text-")   # its name changes with its contents
            files["/search/" + f.name] = File(f.read_bytes(), TYPES[f.suffix], "public, max-age=31536000, immutable" if lasting else "no-cache")
    if "/search/index.html" in files:
        files["/search/"] = files["/search/index.html"]
    for f in (lib.HERE / "pictures").glob("*.webp"):
        files["/logibot/pictures/" + f.name] = File(f.read_bytes(), "image/webp")
    numbers = dict(records=public.RECORDS, hours=public.HOURS)
    for address, name in (("/logibot/", "page.html"), ("/logibot/privacy", "privacy.html")):
        text = (lib.HERE / name).read_text(encoding="utf-8")
        if name == "privacy.html":
            text = string.Template(text).substitute(numbers)
        # The page runs the scripts of this server and its own, and talks to this server only.
        own = " ".join(f"'sha256-{base64.b64encode(sha256(s.encode()).digest()).decode()}'"
                       for s in re.findall(r"<script>(.*?)</script>", text, re.S))
        files[address] = File(text.encode("utf-8"), "text/html", **{"Content-Security-Policy":
            f"default-src 'none'; script-src 'self' {own}; style-src 'unsafe-inline'; img-src 'self' data:; "
            "connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'"})
    return files


def handler(pilot):
    files = own_files(pilot)

    class Handler(BaseHTTPRequestHandler):
        server_version, sys_version = "LogiBot", ""
        timeout = 60   # seconds that a visitor may keep the server waiting

        def log_message(self, *args):   # questions are recorded by the pilot, pages not at all
            pass

        def send(self, status, body=b"", kind="text/plain", headers=()):
            body = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(status)
            self.send_header("Content-Type", kind if kind.startswith("image/") else f"{kind}; charset=utf-8")
            if status != 304:
                self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
            for k, v in {"Cache-Control": "no-cache", **dict(headers)}.items():
                self.send_header(k, v)
            try:
                self.end_headers()
                self.wfile.write(body)
            except ConnectionError:   # the reader has gone
                self.close_connection = True

        def send_file(self, file):
            if self.headers.get("If-None-Match") == file.headers["ETag"]:
                return self.send(304, b"", file.kind, file.headers)
            if file.zipped and "gzip" in self.headers.get("Accept-Encoding", ""):
                return self.send(200, file.zipped, file.kind, {**file.headers, "Content-Encoding": "gzip"})
            return self.send(200, file.body, file.kind, file.headers)

        def own_page(self):
            """Whether a request comes from the page of this server: a page elsewhere on the web
            must not be able to ask questions that cost money, nor read the answers."""
            origin = self.headers.get("Origin")
            if pilot.origin:
                return self.headers.get("Host") == pilot.host and origin in (
                    (pilot.origin,) if self.command == "POST" else (None, pilot.origin))
            port = self.server.server_address[1]
            here = {f"127.0.0.1:{port}", f"localhost:{port}"}
            return self.headers.get("Host") in here and (origin is None or origin in {f"http://{h}" for h in here})

        def address(self):
            """The reader's network address: in public, as the web server in front gives it, last
            in the list, after anything that the reader may have put there."""
            return (self.headers.get("X-Forwarded-For") or self.client_address[0]).split(",")[-1].strip()

        def do_GET(self):
            if not self.own_page():
                return self.send(403, "This server answers only its own page.")
            path = urlsplit(self.path).path
            if path in ("/", "/logibot"):
                return self.send(302, headers={"Location": "/logibot/"})
            if path in files:
                return self.send_file(files[path])
            if path == "/logibot/status":
                why = pilot.why_not()
                return self.send(200, json.dumps(dict(ready=not why, why=why, commit=pilot.library.commit, public=bool(pilot.gate))),
                                 "application/json")
            if path.startswith(("/search/", "/logibot/")):
                return self.send(404, "Not found.")
            path = "/" + self.path.lstrip("/\\")   # never an address of another host
            return self.send(302, headers={"Location": LIVE + path})

        def do_POST(self):
            # The body is read before any answer. If the server closes a connection with some of it
            # unread, or before it has come, the connection is reset and the answer can be lost.
            size = self.headers.get("Content-Length", "")
            size = int(size) if size.isdecimal() else 0
            body = self.rfile.read(min(size, 1_000_000))
            if not self.own_page() or self.headers.get_content_type() != "application/json":
                return self.send(403, "This server answers only its own page.")
            if self.path != "/logibot/ask":
                return self.send(404, "Not found.")
            try:
                given = json.loads(body) if 0 < size <= 20000 else None
                question, name = given["question"].strip(), given.get("conversation")
            except (ValueError, TypeError, KeyError, AttributeError):
                return self.send(400, "Send a question.")
            if not 0 < len(question) <= LONGEST:
                return self.send(400, f"A question has between 1 and {LONGEST} characters.")
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            events = pilot.ask(question, name if isinstance(name, str) else None, self.address())
            try:
                for event in events:
                    self.wfile.write(json.dumps(event, ensure_ascii=False).encode("utf-8") + b"\n")
                    self.wfile.flush()
            except (ConnectionError, TimeoutError):   # the reader has closed the page or asked something else
                pass
            finally:
                events.close()
    return Handler


def keep_forgetting(pilot, every=3600):
    """Forgets what is too old, now and every hour."""
    while True:
        try:
            pilot.forget()
        except Exception as err:   # the next hour is another chance
            print(f"logibot: old conversations are not deleted yet ({type(err).__name__}: {err})", file=sys.stderr, flush=True)
        time.sleep(every)


def main(argv=None):
    parser = argparse.ArgumentParser(description="LogiBot on the web, as a pilot on this computer only or in public.")
    parser.add_argument("--port", type=int, default=8770)
    parser.add_argument("--limit", type=float, default=5.0, help="pilot: dollars that this run may cost, at list prices")
    parser.add_argument("--public", metavar="ORIGIN", help="answer everybody, at this address (https://ask.example.org)")
    parser.add_argument("--search", type=Path, help="public: the folder made by library.py build")
    parser.add_argument("--check", action="store_true", help="only see whether the folder of --search can be served")
    parser.add_argument("--data", type=Path, help="public: the folder for the records of the server")
    parser.add_argument("--per-address", type=int, default=public.PER_ADDRESS, help="public: questions a day from one network address")
    parser.add_argument("--per-day", type=float, default=public.PER_DAY, help="public: dollars a day")
    parser.add_argument("--per-month", type=float, default=public.PER_MONTH, help="public: dollars a month")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if args.check:
        pilot = Pilot(lib.Library.open(args.search), 0, args.search)
        if not pilot.library.rows or "/search/search.js" not in own_files(pilot):
            sys.exit(f"logibot: {args.search} cannot be served")
        print(f"{len(pilot.library.rows)} statements, commit {pilot.library.commit}")
        return
    if args.public:
        origin = args.public.rstrip("/")
        if not re.fullmatch(r"https://[a-z0-9.-]+(:\d+)?|http://(localhost|127\.0\.0\.1):\d+", origin):
            parser.error("--public takes an address such as https://ask.example.org")
        if not (args.search and args.data):
            parser.error("--public needs --search and --data")
        gate = public.Gate(args.data, args.per_address, args.per_day, args.per_month)
        pilot = Pilot(lib.Library.open(args.search), 0, args.search, gate=gate, origin=origin)
        pilot.connect()   # without an agent there is nothing to serve
        where, limits = origin, f"at most ${args.per_day:.2f} a day and ${args.per_month:.2f} a month"
    else:
        pilot = Pilot(lib.ready(), args.limit)
        where, limits = f"http://127.0.0.1:{args.port}", f"limit ${args.limit:.2f}"
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler(pilot))
    if args.public:
        threading.Thread(target=keep_forgetting, args=(pilot,), daemon=True).start()
    why = pilot.why_not()
    print(f"LogiBot: {where}/logibot/ ({len(pilot.library.rows)} statements, commit {pilot.library.commit}, {limits})", flush=True)
    if why:
        print(why + " Until then the page shows the search alone.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
