#!/usr/bin/env python3
"""What LogiBot needs when anybody may ask it (server.py --public): limits, and forgetting.

Limits. A Gate lets a question in or says why not: so many a day from one network address, a
few at the same time, and so many dollars a day and a month, at list prices. What was spent is
kept in spent.json, so that a new start of the server forgets nothing. A question under way
counts as RESERVE dollars; so does one whose cost never became known, because the reader left.
One that did not reach Anthropic counts as nothing.

Forgetting. Network addresses are never written down: the Gate counts them in memory, turned
into codes by a secret that changes every day. The questions are kept without anything about who
asked, one file a day, and deleted after RECORDS days. The conversations at Anthropic are deleted
once they are HOURS hours old; what Anthropic must keep of them for 30 days, for this model, is out
of our reach. The privacy notice (privacy.html) says the same, with the
numbers of this file.
"""
import hashlib
import hmac
import ipaddress
import json
import os
import re
import secrets
import sys
import threading
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

PER_ADDRESS = 30    # questions a day from one network address: a university may share one
PER_MINUTE = 6      # questions a minute from one network address
AT_ONCE = 6         # questions being answered at the same time
PER_DAY = 5.0       # dollars
PER_MONTH = 50.0    # dollars
RESERVE = 0.10      # dollars for a question whose cost is not known, or not yet
LEAST = 0.005       # dollars: Anthropic gives whole cents, so less than half a cent shows as nothing
RECORDS = 90        # days that a question is kept on the server
HOURS = 24          # hours that a conversation is kept at Anthropic
DAY_FILE = re.compile(r"(\d{4}-\d\d-\d\d)\.jsonl")


def now():
    return datetime.now(timezone.utc)


def network(address):
    """What counts as one place: an IPv4 address, or the first half of an IPv6 address, since a
    single connection has all the addresses with the same first half."""
    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        return "unknown"
    ip = getattr(ip, "ipv4_mapped", None) or ip
    return str(ip) if ip.version == 4 else str(ipaddress.ip_network((ip, 64), strict=False))


class Gate:
    """Who may ask, how much it may cost, and what is remembered. folder is the data folder."""

    def __init__(self, folder, per_address=PER_ADDRESS, per_day=PER_DAY, per_month=PER_MONTH, clock=now):
        self.folder, self.clock = Path(folder), clock
        self.per_address, self.per_day, self.per_month = per_address, per_day, per_month
        self.lock = threading.Lock()
        self.running = 0
        self.day, self.secret, self.asked = None, b"", {}
        (self.folder / "questions").mkdir(parents=True, exist_ok=True)
        try:
            self.spent = {k: float(v) for k, v in json.loads(self._ledger.read_text(encoding="utf-8")).items()}
        except FileNotFoundError:
            self.spent = {}

    @property
    def _ledger(self):
        return self.folder / "spent.json"

    def enter(self, address):
        """Why this question cannot be answered now, in words for the reader; or "", and then
        leave() must follow."""
        with self.lock:
            time = self.clock()
            today = time.date().isoformat()
            if today != self.day:
                self.day, self.secret, self.asked = today, secrets.token_bytes(32), {}
            due = self.running * RESERVE
            if sum(v for k, v in self.spent.items() if k[:7] == today[:7]) + due >= self.per_month:
                return "LogiBot has answered as many questions as it can this month. The search below works as always."
            if self.spent.get(today, 0) + due >= self.per_day:
                return "LogiBot has answered as many questions as it can today. It is back tomorrow; the search below works as always."
            if self.running >= AT_ONCE:
                return "LogiBot is busy with other readers. Try again in a moment."
            who = hmac.new(self.secret, network(address).encode(), hashlib.sha256).digest()
            times = self.asked.get(who, [])
            if len(times) >= self.per_address:
                return (f"LogiBot has answered {self.per_address} questions from your network today, the most it "
                        "answers for one place. It is back tomorrow; the search below works as always.")
            if sum(time - t < timedelta(minutes=1) for t in times) >= PER_MINUTE:
                return "That was a lot of questions in a minute. Wait a little before the next one."
            self.asked[who] = times + [time]
            self.running += 1
            return ""

    def leave(self, dollars):
        """The question is over and has cost so much."""
        with self.lock:
            self.running -= 1
            today = self.clock().date().isoformat()
            self.spent[today] = round(self.spent.get(today, 0) + dollars, 4)
            kept = {k: v for k, v in self.spent.items() if k[:7] == today[:7]}
            new = self._ledger.with_suffix(".new")
            new.write_text(json.dumps(kept), encoding="utf-8")
            os.replace(new, self._ledger)
            self.spent = kept

    def record(self, row):
        """Keeps a question, with the day and not the time, in the file of its day."""
        day = row["at"][:10]
        with open(self.folder / "questions" / f"{day}.jsonl", "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({**row, "at": day}, ensure_ascii=False) + "\n")

    def forget(self):
        """Deletes the questions of more than RECORDS days ago."""
        first = self.clock().date() - timedelta(days=RECORDS)
        for f in (self.folder / "questions").iterdir():
            m = DAY_FILE.fullmatch(f.name)
            if m and date.fromisoformat(m.group(1)) < first:
                f.unlink()


def forget_conversations(client, agent_id, host, hours=HOURS):
    """Deletes at Anthropic the conversations that this server began more than so many hours ago,
    and gives their number. One that is still running is stopped, and deleted the next time."""
    old = [s for s in client.beta.sessions.list(agent_id=agent_id, include_archived=True, limit=100,
                                                created_at_lt=now() - timedelta(hours=hours))
           if (s.metadata or {}).get("host") == host]
    gone = 0
    for s in old:
        try:
            if s.status in ("running", "rescheduling"):
                client.beta.sessions.events.send(s.id, events=[{"type": "user.interrupt"}])
            else:
                client.beta.sessions.delete(s.id)
                gone += 1
        except Exception as err:   # the others can still go
            print(f"logibot: conversation {s.id} is not deleted yet ({type(err).__name__}: {err})", file=sys.stderr, flush=True)
    return gone
