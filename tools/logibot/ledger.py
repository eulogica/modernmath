#!/usr/bin/env python3
"""The money of the public LogiBot: what was spent, what is held, and whether it is paused.

All of it is in one file, spent.json, in the data folder of the server:

  {"version": 2,
   "days":   {"2026-12-26": "1.2350"},                                  dollars spent, by UTC day
   "open":   {"<ticket>": {"day": "2026-12-26", "dollars": "0.5000"}},  held for questions under way
   "paused": ["2026-12-26: why"]}                                       empty if LogiBot may answer

A question gets a ticket, and its money is held, before anything is sent that may cost something.
When it is over, its cost takes the place of what was held, on the day on which it was let in. A
question whose cost cannot be known keeps its ticket, and pauses LogiBot. So does a ticket that a
new start of the server finds. Only a person ends a pause, with the commands below, after a look at
what Anthropic says was spent (online/README.md, "When it is paused").

Several programs may use the folder at once. Each change is made under a lock (spent.lock), from the
file as it then is; the new file is on the disk before it takes the place of the old one. Amounts
are whole numbers of 1/10000 dollar here, and text in the file, so that no sum is rounded. A file
that is missing, damaged or not understood is never taken for an empty one: nothing is spent then.

A ticket is a random number. Nothing here says who asked, what, or in which conversation. No day is
ever forgotten. The first program of LogiBot, whose spent.json was {"2026-12-26": 1.235}, cannot read
this file and does not start with it. So it should be: it would see neither tickets nor pause.

Usage, as the user to whom the folder belongs:
  ledger.py [--data FOLDER] status                         what was spent and is held
  ledger.py [--data FOLDER] pause WHY                      no new question from now on
  ledger.py [--data FOLDER] settle TICKET DOLLARS          what a question with a ticket has cost
  ledger.py [--data FOLDER] add DAY DOLLARS                more was spent on a day than is written here
  ledger.py [--data FOLDER] move DAY TO                    what stands on a day that has not come yet, because the
                                                           clock was wrong, was spent on another
  ledger.py [--data FOLDER] resume --today D --month D     ends a pause; the dollars are those that Anthropic
                                                           shows for today and for this month (UTC)
  ledger.py [--data FOLDER] new --today D --month D        a new file for one that is lost or damaged
They end with 0, or with 2 if nothing was done; status ends with 1 if LogiBot may answer nothing new.
"""
import argparse
import contextlib
import json
import os
import re
import secrets
import sys
import threading
import time
from datetime import date, datetime, timezone
from decimal import ROUND_CEILING, Decimal, InvalidOperation
from pathlib import Path

DOLLAR = 10_000     # units
CENT = 100          # units
WAIT = 10           # seconds to wait for another program that is changing the file
NAME, LOCK, NEW = "spent.json", "spent.lock", "spent.json.new"
LOG = "spent.log"   # what was done with the commands
DAY = re.compile(r"\d{4}-\d\d-\d\d", re.ASCII)
AMOUNT = re.compile(r"\d{1,9}\.\d{4}", re.ASCII)
TICKET = re.compile(r"[0-9a-f]{32}")


class Unusable(Exception):
    """The file, or a change of it, makes no sense; the text says why."""


def units(dollars):
    """An amount, such as "0.5", in units; what is less than a unit counts as one."""
    try:
        n = Decimal(str(dollars))
        if isinstance(dollars, bool) or not 0 <= n < 10**9:   # a comparison with NaN fails too
            raise ValueError
    except (InvalidOperation, ValueError):
        raise ValueError(f"not an amount of dollars: {dollars}") from None
    return int((n * DOLLAR).to_integral_value(ROUND_CEILING))


def exact(text):
    """An amount that somebody has typed. It needs a point, since 50 may be meant to be 50 cents, and
    what is written down is never taken back."""
    if "." not in text:
        raise argparse.ArgumentTypeError(f"give dollars and cents, such as 0.50, and not {text}")
    return units(text)


def dollars(n):
    """Units as text, such as "0.5000"."""
    return f"{n // DOLLAR}.{n % DOLLAR:04d}"


def a_day(text):
    if not (isinstance(text, str) and DAY.fullmatch(text)):
        raise ValueError(f"not a day: {text!r}")
    date.fromisoformat(text)
    return text


class Book:
    """What the file says: days (day -> units), open (ticket -> [day, units]) and paused (reasons)."""

    def __init__(self, days=(), open=(), paused=()):
        self.days, self.open, self.paused = dict(days), dict(open), list(paused)

    # -------------------------------------------------------------- the file
    @classmethod
    def read(cls, raw):
        """(book, whether the first program of LogiBot wrote it), from the bytes of the file."""
        def once(pairs):
            found = dict(pairs)
            if len(found) < len(pairs):
                raise ValueError("a name stands twice")
            return found

        def no(text):
            raise ValueError(f"{text} is not a number")
        try:
            data = json.loads(raw.decode("utf-8"), object_pairs_hook=once, parse_float=Decimal, parse_constant=no)
            if not isinstance(data, dict):
                raise ValueError("it is no table")
            if "version" not in data:   # {"2026-12-26": 1.235}, in dollars
                if any(not isinstance(v, (int, Decimal)) for v in data.values()):
                    raise ValueError("an amount is not a number")
                return cls({a_day(k): units(v) for k, v in data.items()}), True
            if type(data["version"]) is not int or data["version"] != 2:
                raise ValueError(f"version {data['version']!r} is unknown")
            if set(data) != {"version", "days", "open", "paused"}:
                raise ValueError("its parts are not those of version 2")

            def amount(text):
                if not (isinstance(text, str) and AMOUNT.fullmatch(text)):
                    raise ValueError(f"not an amount: {text!r}")
                return units(text)
            tickets = {}
            for name, one in data["open"].items():
                if not TICKET.fullmatch(name) or set(one) != {"day", "dollars"}:
                    raise ValueError("a ticket is not understood")
                tickets[name] = [a_day(one["day"]), amount(one["dollars"])]
            if not (isinstance(data["paused"], list) and all(isinstance(why, str) and why for why in data["paused"])):
                raise ValueError("the reasons of the pause are not understood")
            return cls({a_day(k): amount(v) for k, v in data["days"].items()}, tickets, data["paused"]), False
        except (ValueError, TypeError, AttributeError, RecursionError) as err:
            raise Unusable(f"{NAME} is damaged ({err})") from None

    def write(self):
        return (json.dumps({
            "version": 2, "days": {k: dollars(v) for k, v in sorted(self.days.items())},
            "open": {k: {"day": day, "dollars": dollars(n)} for k, (day, n) in self.open.items()},
            "paused": self.paused}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")

    # -------------------------------------------------------------- sums
    def spent(self, start):
        """What was spent on a day (2026-12-26) or in a month (2026-12)."""
        return sum(n for day, n in self.days.items() if day.startswith(start))

    def held(self):
        """What is held for all questions with a ticket, whatever their day."""
        return sum(n for _, n in self.open.values())

    def closed(self, today):
        """Why LogiBot may answer nothing new: the reasons of the pause, and a day that has not come yet."""
        last = max([*self.days, *(day for day, _ in self.open.values())], default="")
        return [*self.paused, *([f"{NAME} has a day that has not come yet, {last}: the clock of this computer is wrong, or was"]
                                if last > today else [])]

    # -------------------------------------------------------------- changes
    def hold(self, day, n):
        """A ticket for a question of this day, with so much held for it."""
        ticket = secrets.token_hex(16)
        self.open[ticket] = [a_day(day), n]
        return ticket

    def settle(self, ticket, n):
        """The question with this ticket is over and has cost so much. This can be said once."""
        if ticket not in self.open:
            raise Unusable("a question was to be settled that has no ticket, or no longer")
        day, _ = self.open.pop(ticket)
        self.add(day, n)

    def keep(self, ticket, n):
        """It is not known what the question has cost: at least n is held, until a person settles it."""
        if ticket not in self.open:
            raise Unusable("a question of unknown cost has no ticket, or no longer")
        self.open[ticket][1] = max(self.open[ticket][1], n)

    def add(self, day, n):
        if n < 0:
            raise Unusable("what was spent cannot become less")
        self.days[a_day(day)] = self.days.get(day, 0) + n

    def move(self, day, to):
        """What was written down for a day belongs to another."""
        if day not in self.days and all(day != d for d, _ in self.open.values()):
            raise Unusable(f"nothing is written down for {day}")
        if day in self.days:
            self.add(to, self.days.pop(day))
        for one in self.open.values():
            one[0] = to if one[0] == day else one[0]

    def pause(self, day, why):
        """LogiBot answers nothing new until a person ends the pause. One reason stands there once."""
        if not any(old.split(": ", 1)[-1] == why for old in self.paused):
            self.paused.append(f"{day}: {why}")


class Ledger:
    """The file of a folder, and the lock under which it is changed."""

    def __init__(self, folder):
        self.folder = Path(folder)
        self.path = self.folder / NAME
        self._mine = threading.RLock()   # among the threads of this program; the file is for the others
        self._have = False               # whether the thread with _mine has the lock on the file too

    # -------------------------------------------------------------- reading and changing
    def read(self):
        """The book as it is now. It cannot be changed through this; change() is for that."""
        with self._locked() if os.name == "nt" else contextlib.nullcontext():   # Windows replaces no file that is open
            book, old = Book.read(self._raw())
        if old:
            raise Unusable(f"{NAME} is that of the first program: LogiBot takes it over when it starts")
        return book

    @contextlib.contextmanager
    def change(self):
        """The book, to be changed. It is written when the block ends, unless by an exception, and
        only then has the change happened: what may cost money comes after this block."""
        with self._locked():
            raw = self._raw()
            book, old = Book.read(raw)
            if old:
                raise Unusable(f"{NAME} is that of the first program: LogiBot takes it over when it starts")
            yield book
            new = book.write()
            if new != raw:
                self._write(new)

    def begin(self, day):
        """For the start of the server: makes the file of a new folder, and takes over that of the
        first program. Pauses LogiBot if an earlier run has left questions with a ticket."""
        self.folder.mkdir(parents=True, exist_ok=True)
        with self._locked():
            try:
                raw = self._raw()
            except FileNotFoundError:
                if any(f.name not in (LOCK, NEW) for f in self.folder.iterdir()):
                    raise Unusable(f"{NAME} is missing from a folder that has been in use") from None
                return self._write(Book().write())
            book, old = Book.read(raw)
            if old:
                self._put_by("spent.before", raw)
                book.pause(day, "the first program kept no record of the questions under way, so some may be missing here")
                self._write(book.write())
            elif book.open:
                with self.change() as book:
                    book.pause(day, "questions of an earlier run were left without a cost")

    def renew(self, book):
        """Puts a book in the place of a file that is lost or damaged. The damaged one is kept."""
        with self._locked():
            try:
                raw = self._raw()
            except FileNotFoundError:
                raw = None
            if raw is not None:
                try:
                    Book.read(raw)
                except Unusable:
                    self._put_by("spent.damaged", raw)
                else:
                    raise Unusable(f"{NAME} is there and can be read, so it stays")
            self._write(book.write())

    # -------------------------------------------------------------- the disk
    def _raw(self):
        return self.path.read_bytes()

    def _write(self, raw, name=NAME):
        """The new file is on the disk, whole, before it has the name; and then the name is, too."""
        new = self.folder / NEW
        with open(_patiently(os.open, new, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_BINARY", 0), 0o600), "wb") as f:
            f.write(raw)
            f.flush()
            os.fsync(f.fileno())
        _patiently(os.replace, new, self.folder / name)
        if os.name != "nt":   # Windows gives no access to a folder in this way
            folder = os.open(self.folder, os.O_RDONLY)
            try:
                os.fsync(folder)
            finally:
                os.close(folder)

    def _put_by(self, name, raw):
        """Keeps a copy of a file that is about to be replaced, under a name that is still free."""
        n = 1
        while (copy := self.folder / f"{name}-{n}.json").exists():
            if copy.read_bytes() == raw:
                return
            n += 1
        self._write(raw, copy.name)

    @contextlib.contextmanager
    def _locked(self):
        """Nobody else changes the file meanwhile, neither here nor in another program."""
        if not self._mine.acquire(timeout=WAIT):
            raise TimeoutError(f"{NAME} is being changed for too long")
        try:
            if self._have:
                yield
                return
            fd = os.open(self.folder / LOCK, os.O_RDWR | os.O_CREAT, 0o600)
            try:
                end = time.monotonic() + WAIT
                while not _lock(fd):
                    if time.monotonic() > end:
                        raise TimeoutError(f"another program holds {LOCK}")
                    time.sleep(0.01)
                self._have = True
                try:
                    yield
                finally:
                    self._have = False
                    _unlock(fd)
            finally:
                os.close(fd)
        finally:
            self._mine.release()


def _patiently(do, *args):
    """On Windows, a virus scanner may have a new file open for a moment, and meanwhile nothing can be
    done with it. Nothing has happened then, so it can be tried again."""
    end = time.monotonic() + 2
    while True:
        try:
            return do(*args)
        except PermissionError:
            if os.name != "nt" or time.monotonic() > end:
                raise
            time.sleep(0.01)


try:
    import fcntl

    def _lock(fd):
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except BlockingIOError:
            return False

    def _unlock(fd):
        fcntl.flock(fd, fcntl.LOCK_UN)
except ImportError:   # Windows
    import msvcrt

    def _lock(fd):
        try:
            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            return True
        except PermissionError:
            return False

    def _unlock(fd):
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)


# ------------------------------------------------------------------ the commands
def show(book, today):
    print(f"Spent today ({today}, UTC): ${dollars(book.spent(today))}")
    print(f"Spent this month:          ${dollars(book.spent(today[:7]))}")
    print(f"Held for {len(book.open)} questions:      ${dollars(book.held())}")
    for ticket, (day, n) in book.open.items():
        print(f"  {ticket}  let in on {day}, ${dollars(n)} held")
    why = book.closed(today)
    print("PAUSED:" if why else "Not paused.", *why, sep="\n  ")


def main(argv=None, clock=lambda: datetime.now(timezone.utc)):
    parser = argparse.ArgumentParser(description="The money of the public LogiBot. online/README.md says when to use this.")
    parser.add_argument("--data", type=Path, default=Path("/var/lib/logibot"), help="the data folder of the server")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="what was spent and is held, and whether LogiBot is paused")
    commands.add_parser("pause", help="no new question from now on").add_argument("why")
    one = commands.add_parser("settle", help="says what a question with a ticket has cost")
    one.add_argument("ticket")
    one.add_argument("dollars", type=exact)
    one = commands.add_parser("add", help="adds what was spent on a day and is not written here")
    one.add_argument("day", type=a_day)
    one.add_argument("dollars", type=exact)
    one = commands.add_parser("move", help="what stands on a day that has not come yet was spent on another")
    one.add_argument("day", type=a_day)
    one.add_argument("to", type=a_day)
    for name, what in (("resume", "ends a pause"), ("new", "makes a new file for one that is lost or damaged")):
        one = commands.add_parser(name, help=what)
        one.add_argument("--today", type=units, required=True, help="dollars that Anthropic shows for today (UTC)")
        one.add_argument("--month", type=units, required=True, help="dollars that Anthropic shows for this month (UTC)")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    ledger, moment = Ledger(args.data), clock()
    today = moment.date().isoformat()
    try:
        if args.command == "status":
            book = ledger.read()
            show(book, today)
            return 1 if book.closed(today) else 0
        owner = args.data.stat().st_uid
        if hasattr(os, "geteuid") and os.geteuid() != owner:   # LogiBot could not read what another user writes
            raise Unusable("this belongs to another user: put “runuser -u logibot --” before the command")
        if args.command in ("resume", "new") and args.month < args.today:
            raise Unusable("this month cannot have cost less than today")
        if args.command == "new":
            book = Book()
            book.add(today, args.today)
            if args.month > args.today:
                if today.endswith("-01"):
                    raise Unusable("on the first of the month, both amounts are the same")
                book.add(today[:8] + "01", args.month - args.today)
            book.pause(today, "the file was made anew")
            ledger.renew(book)
        else:
            with ledger.change() as book:
                if args.command == "pause":
                    book.pause(today, args.why)
                elif args.command == "settle":
                    book.settle(args.ticket, args.dollars)
                elif args.command == "add":
                    if args.day > today:
                        raise Unusable("this day has not come yet")
                    book.add(args.day, args.dollars)
                elif args.command == "move":
                    if not args.to <= today < args.day:
                        raise Unusable("this is only for a day that has not come yet, and only to one that has")
                    book.move(args.day, args.to)
                else:
                    if book.open:
                        raise Unusable(f"{len(book.open)} questions have a ticket still: settle them first")
                    if book.closed(today) != book.paused:
                        raise Unusable(book.closed(today)[-1] + ". Move what stands there first")
                    for what, shown, here in (("today", args.today, book.spent(today)), ("this month", args.month, book.spent(today[:7]))):
                        if here < shown:
                            raise Unusable(f"Anthropic shows ${dollars(shown)} for {what}, and only ${dollars(here)} are written "
                                           f"here: add ${dollars(shown - here)} to the days on which it was spent first")
                    book.paused, was = [], book.paused
        said = [getattr(args, k) for k in ("ticket", "day", "to") if hasattr(args, k)]
        said += [dollars(getattr(args, k)) for k in ("dollars", "today", "month") if hasattr(args, k)]
        said += [args.why] if args.command == "pause" else was if args.command == "resume" else []
        try:
            with open(args.data / LOG, "a", encoding="utf-8", newline="\n") as f:
                f.write(" ".join(" ".join([moment.strftime("%Y-%m-%dT%H:%MZ"), args.command, *said]).split()) + "\n")
        except OSError as err:   # nobody should do again what was done
            print(f"ledger: this was done, but it is not in {LOG} ({err})", file=sys.stderr)
        show(ledger.read(), today)
        if args.command == "resume":
            print("Ended:", *was, sep="\n  ")
        return 0
    except (OSError, Unusable) as err:
        print(f"ledger: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
