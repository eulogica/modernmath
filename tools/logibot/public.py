#!/usr/bin/env python3
"""What LogiBot needs when anybody may ask it (server.py --public): limits, and forgetting.

Limits. A Gate lets a question in or says why not: so many a day from one network address, a
few at the same time, and so many dollars a day and a month, at list prices. Answers are switched
off unless the server is told that they may be paid for (server.py, SWITCH).

A question is let in only if what was spent, what is held for all others under way, and what one
conversation may cost (agent.HOLD) come to no more than the limits of the day and of the month.
That much is then held for it, in the file of ledger.py, before anything is sent to Anthropic;
its cost takes the place of that when it is over. One that never reached Anthropic costs nothing.
If it cost more than was held, or nobody can tell what it cost, LogiBot is paused until a person has
looked. So the limits say which questions are let in. They are no promise about the bill of
Anthropic: online/README.md, below its table of limits.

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
import re
import secrets
import sys
import threading
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import ledger
from agent import HOLD

PER_ADDRESS = 30    # questions a day from one network address: a university may share one
PER_MINUTE = 6      # questions a minute from one network address
AT_ONCE = 6         # questions being answered at the same time
PER_DAY = 5         # dollars, by UTC day
PER_MONTH = 50      # dollars, by UTC month
RECORDS = 90        # days that a question is kept on the server
HOURS = 24          # hours that a conversation is kept at Anthropic
DAY_FILE = re.compile(r"(\d{4}-\d\d-\d\d)\.jsonl")

# Why a question is not answered, in words for the reader.
RESTING = "LogiBot cannot answer at the moment."
BUSY = "LogiBot is busy with other readers. Try again in a moment."
FULL_DAY = "LogiBot has answered as many questions as it can today. It is back tomorrow; the search below works as always."
FULL_MONTH = "LogiBot has answered as many questions as it can this month. The search below works as always."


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


def tell(text):
    """A message for whoever runs the server, in its window or journal."""
    print("logibot: " + text, file=sys.stderr, flush=True)


class Gate:
    """Who may ask, how much it may cost, and what is remembered. folder is the data folder. With
    paid=False, nobody may ask; the server then gives the search alone."""

    def __init__(self, folder, per_address=PER_ADDRESS, per_day=PER_DAY, per_month=PER_MONTH, clock=now, paid=False):
        self.folder, self.clock, self.paid = Path(folder), clock, paid
        self.per_address, self.per_day, self.per_month = per_address, ledger.units(per_day), ledger.units(per_month)
        self.lock = threading.Lock()
        self.day, self.secret, self.asked = None, b"", {}
        self.under = {}    # ticket -> day, of the questions that are being answered
        self.ledger = ledger.Ledger(self.folder)
        self.broken = ""   # why this run of the server lets nobody in, if that could not be written down
        try:
            self.ledger.begin(self._today())
        except (OSError, ledger.Unusable) as err:   # the search goes on without LogiBot
            self.broken = str(err)

    def _today(self):
        return self.clock().date().isoformat()

    def closed(self):
        """Why LogiBot may answer nothing new, for whoever runs it; or ""."""
        if not self.paid:
            return "paid answers are switched off"
        try:
            return self.broken or "; ".join(self.ledger.read().closed(self._today()))
        except (OSError, ledger.Unusable) as err:
            return str(err)

    def enter(self, address):
        """(ticket, ""): the question may be answered, money is held for it, and leave() must follow.
        Or (None, why), in words for the reader."""
        with self.lock:
            time = self.clock()
            today = time.date().isoformat()
            if today != self.day:
                self.day, self.secret, self.asked = today, secrets.token_bytes(32), {}
            if not self.paid or self.broken:
                return None, RESTING
            who = hmac.new(self.secret, network(address).encode(), hashlib.sha256).digest()
            times, ticket = self.asked.get(who, []), None
            try:
                with self.ledger.change() as book:
                    why = self._too_much(book, today) or self._too_many(times, time)
                    if why:
                        return None, why
                    ticket = book.hold(today, HOLD)
            except (OSError, ledger.Unusable) as err:   # no money is held, so nothing may be spent
                tell(f"no question can be let in ({err})")
                self._take_back(ticket)
                return None, RESTING
            self.asked[who], self.under[ticket] = times + [time], today
            return ticket, ""

    def _take_back(self, ticket):
        """Gives up a ticket that may have come into the file although writing it failed."""
        try:
            if ticket:
                with self.ledger.change() as book:
                    if ticket in book.open:
                        book.settle(ticket, 0)   # nothing was sent for it
        except (OSError, ledger.Unusable) as err:
            self.broken = f"money is held for a question that was not let in, and this could not be undone ({err})"
            tell(f"LogiBot is paused: {self.broken}. online/README.md says what to do.")

    def _too_much(self, book, today):
        """Why there is no money for another question, or ""."""
        if book.closed(today):
            return RESTING
        limits = (today[:7], self.per_month, FULL_MONTH), (today, self.per_day, FULL_DAY)
        for start, most, why in limits:
            if book.spent(start) + HOLD > most:
                return why
        # What is held counts in full today and this month, also for a question of yesterday.
        if len(book.open) >= AT_ONCE or any(book.spent(start) + book.held() + HOLD > most for start, most, _ in limits):
            return BUSY
        return ""

    def _too_many(self, times, time):
        """Why this place on the network has to wait, or ""."""
        if len(times) >= self.per_address:
            return (f"LogiBot has answered {self.per_address} questions from your network today, the most it "
                    "answers for one place. It is back tomorrow; the search below works as always.")
        if sum(time - t < timedelta(minutes=1) for t in times) >= PER_MINUTE:
            return "That was a lot of questions in a minute. Wait a little before the next one."
        return ""

    def leave(self, ticket, bill):
        """The question is over, and has cost what the bill says (agent.Bill). Pauses LogiBot if that is
        more than was held for it, or not known, or cannot be written down. If somebody has settled the
        ticket in the meantime, it comes back with the whole cost, so that this is not overlooked."""
        why = ""
        if not bill.sure:
            why = f"nobody knows what a question has cost: {bill.why}"
        elif bill.cost > HOLD:
            why = f"a question has cost ${ledger.dollars(bill.cost)}, more than was held for it"
        with self.lock:
            day = self.under.pop(ticket, self._today())
            try:
                with self.ledger.change() as book:
                    if ticket not in book.open:
                        why = f"a question had no ticket any more when it was over, and has cost ${ledger.dollars(bill.cost)} in all"
                        if bill.cost:
                            book.open[ticket] = [day, bill.cost]
                    elif bill.sure:
                        book.settle(ticket, bill.cost)
                    else:
                        book.keep(ticket, bill.cost)
                    if why:
                        book.pause(self._today(), why)
            except Exception as err:   # the ticket stays in the file, and the next start finds it
                why = f"what a question has cost, ${ledger.dollars(bill.cost)}, could not be written down ({err})"
                try:
                    with self.ledger.change() as book:
                        book.pause(self._today(), why)
                except Exception:
                    self.broken = why
        if why:
            tell(f"LogiBot is paused: {why}. online/README.md says what to do.")

    def record(self, row):
        """Keeps a question, with the day and not the time, in the file of its day."""
        day = row["at"][:10]
        (self.folder / "questions").mkdir(exist_ok=True)
        with open(self.folder / "questions" / f"{day}.jsonl", "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({**row, "at": day}, ensure_ascii=False) + "\n")

    def forget(self):
        """Deletes the questions of more than RECORDS days ago."""
        first = self.clock().date() - timedelta(days=RECORDS)
        for f in (self.folder / "questions").glob("*.jsonl"):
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
