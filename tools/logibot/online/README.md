# LogiBot for everybody

How to put LogiBot on the web, at <https://ask.modernmath.com/logibot/>, and look after it there.
The site itself stays on GitHub Pages. LogiBot needs a small server of its own, because an answer
needs a key for Claude, and a key cannot be put in a page.

What the server does:

* it gives the search by words, and answers questions if it is allowed to, with the limits below;
* it fetches the pages of ModernMath from GitHub every night, so LogiBot knows a new page from the
  next day;
* it deletes old questions and conversations, as the [privacy notice](../privacy.html) says. Claude
  Opus 5.6 needs an organisation that lets Anthropic keep data for 30 days, so Anthropic has the
  questions for that long in any case; the notice says this too.

| Limit | Value | Where it is |
|---|---|---|
| Questions a day from one network address | 30 | `logibot.service`, `--per-address` |
| Spending a day, at list prices | $5 | `logibot.service`, `--per-day` |
| Spending a month, at list prices | $50 | `logibot.service`, `--per-month` |
| Questions a minute from one network address | 6 | `../public.py`, `PER_MINUTE` |
| Questions at the same time | 6 | `../public.py`, `AT_ONCE` |
| Spending of one conversation | $0.50 | `../agent.py`, `BUDGET` |
| Days that a question is kept on the server | 90 | `../public.py`, `RECORDS` |
| Hours until the server deletes a conversation at Anthropic | 24 | `../public.py`, `HOURS` |

A question costs about 5 cents, so $50 pay for about 1,000 questions a month. When a limit is
reached, LogiBot says so and the search by words goes on.

**The limits of the day and the month say which questions are let in. They are no limit of the bill.**

* Before a question goes to Anthropic, $0.50 are held for it, the limit of a whole conversation. It is
  let in only if they fit under both limits, together with all that was spent and all that is held
  for other questions. When it is answered, its cost takes the place of the $0.50. Days and months are
  those of UTC.
* One question can still cost more than $0.50. Anthropic looks at the limit of a conversation
  [between two requests to the model](https://platform.claude.com/docs/en/managed-agents/budgets), so the
  request that passes it is finished and paid for. As a rule this is a matter of cents. But nothing
  that we can set limits a single request, and the largest that the model allows would cost
  several dollars. Up to six questions can do this at the same moment.
* LogiBot then writes down the whole cost and [pauses](#when-it-is-paused). So it does whenever it
  cannot find out what a question has cost.
* After three minutes the reader is told that it took too long. The answer then has another minute to
  come to its end or to its next lookup, where its cost is known. Only if it does not is it stopped in
  the middle. Nobody says what that costs, so LogiBot pauses.
* The costs are those that Anthropic gives for each conversation, at list prices and without taxes.

The limit of the workspace at Anthropic (step 1) is there in case the server itself is at fault. So it
must not be higher than the $50 that you mean to spend: with $60, a fault could cost $60. Anthropic does
not say how fast that limit acts, or what becomes of the requests under way, so it is no exact
limit either.

The server costs about €6.70 a month (Hetzner CPX02 in Helsinki with an IPv4 address, VAT included,
December 2026).

## Set it up

These files must be on the branch `main` first: the server takes them from there.

1. **A workspace for LogiBot at Anthropic.** In the [Claude Console](https://platform.claude.com),
   make a workspace called LogiBot, and give it a monthly spend limit of $50, or less. It cannot be the
   workspace "Default": a limit there may not count what agents use. In the new workspace, make an
   API key called "LogiBot server", and keep it for step 5. Do not send it to anybody.

2. **LogiBot in that workspace.** On your own computer, sign in to the new workspace and create
   the agent there. The first `apply` only shows what would be made:

   ```sh
   cd tools/logibot
   ant auth login --profile logibot      # choose the workspace LogiBot
   ant apply --profile logibot --dry-run --lock-file online/claude-lock.json agents/logibot/agent.md agents/logibot/environment.yaml
   ant apply --profile logibot --lock-file online/claude-lock.json agents/logibot/agent.md agents/logibot/environment.yaml
   ant profile activate default
   ```

   This writes `online/claude-lock.json`, which has ids and no secret. Git ignores it.

3. **The server.** At [Hetzner](https://console.hetzner.com), order a server CPX02 in Helsinki with
   Ubuntu 26.04, an IPv4 address and your SSH key. Accept Hetzner's agreement on data processing
   (Account, Data processing agreement) if you have not done so for another server. Do not put
   LogiBot on the server of another site: `install.sh` replaces the settings of the web server.
   Leave Hetzner's backups off, or the notice about deletion is not true.

4. **The address.** At GoDaddy, which manages the domain modernmath.com, add an `A` record for `ask` with
   the IPv4 address of the server, and an `AAAA` record with its IPv6 address. The records of the
   site itself stay as they are.

5. **LogiBot on the server.** With the address of the server in place of `SERVER`:

   ```sh
   ssh root@SERVER "git clone --depth 1 https://github.com/eulogica/modernmath.git /usr/local/src/modernmath"
   scp online/claude-lock.json root@SERVER:/usr/local/src/modernmath/tools/logibot/online/
   ssh -t root@SERVER bash /usr/local/src/modernmath/tools/logibot/online/install.sh
   ```

   The last command asks for the API key of step 1, and ends by saying whether the search works.
   LogiBot does not answer yet, and spends nothing. The key is needed all the same, to delete old
   conversations.

6. **Try it.** Open <https://ask.modernmath.com/logibot/> and search for something. Then
   [let LogiBot answer](#let-logibot-answer), if you want to pay for that, and ask something. Read the
   [notice](https://ask.modernmath.com/logibot/privacy) once more. Only then link to LogiBot from
   ModernMath. The link goes on the search page, in `latex/tools/search.html`.

If the address is not `ask.modernmath.com`, change it in `logibot.service`, in `Caddyfile` and in
`latex/tools/search.html`; a test checks that they agree.

## Let LogiBot answer

LogiBot spends money only if the server is told so in a file of its own, which no installation makes or
changes. All commands from here on run on the server (`ssh root@SERVER`).

1. See in the Console that the workspace has a limit, and that it is not more than $50 a month.
2. See that LogiBot is not paused, and that what was spent is right:

   ```sh
   runuser -u logibot -- python3 /opt/logibot/app/ledger.py status
   ```

3. Switch it on:

   ```sh
   mkdir -p /etc/systemd/system/logibot.service.d
   printf '[Service]\nEnvironment=LOGIBOT_ENABLE_PAID=1\n' > /etc/systemd/system/logibot.service.d/paid.conf
   systemctl daemon-reload
   systemctl restart logibot
   journalctl -u logibot -n 5
   ```

To switch it off again, delete `paid.conf` and run the last three commands. The search goes on.

## Look after it

| To | Do |
|---|---|
| see whether it runs | `systemctl status logibot` |
| read what went wrong | `journalctl -u logibot -n 50`, or `-u logibot-pages` for the nightly pages |
| see what it has spent, what is held and whether it is paused | `runuser -u logibot -- python3 /opt/logibot/app/ledger.py status`, which ends with 1 if it is paused. If it is not, and LogiBot still does not answer, `journalctl -u logibot` says why |
| stop the spending at once, and keep the search | `runuser -u logibot -- python3 /opt/logibot/app/ledger.py pause "why"`; the questions under way are still answered |
| read the questions | `cat /var/lib/logibot/questions/*.jsonl`; `"gap": true` marks what ModernMath lacks |
| take it off the web with the search, but go on deleting old questions and conversations | `systemctl disable --now caddy`; `systemctl enable --now caddy` puts it back, and so does `install.sh` |
| take it off the web for good | take the link out of `latex/tools/search.html` first, so that no reader finds a dead link |
| take new pages now | `systemctl start logibot-pages` |
| go back to the pages before | `cd /var/lib/logibot-pages`, `ls -d pages-*`, `ln -sfn pages-… current`, `systemctl restart logibot` |
| go back to the program before | see [below](#go-back-to-the-program-before) |
| change the key | `rm /etc/logibot/anthropic-key`, then run `install.sh` again; delete the old key in the Console |
| delete the questions of a day | `rm /var/lib/logibot/questions/YYYY-MM-DD.jsonl` |

Look at the `status` once a day while LogiBot answers. Once a week, compare it with the
[Cost](https://platform.claude.com/spending/cost) page of the Console, for the workspace LogiBot. If
Anthropic shows more, pause LogiBot, and go on as in the next section.

## When it is paused

LogiBot pauses itself when

* a question has cost more than the $0.50 that were held for it;
* nobody knows what a question has cost, since a connection broke, Anthropic did not say it, or the
  answer had to be stopped in the middle;
* a cost could not be written down;
* the server starts and finds a question without a cost, because it was killed or lost its power;
* the file of the first program is taken over (see "Bring the program up to date").

No new day, new month or new start ends the pause; only you do. Until then the search goes on, and
what was held stays held.

1. **See why.** `ledger.py status` gives the reasons, and a ticket for each question whose cost is not
   known: a random number, with the day and the dollars that are held. `journalctl -u logibot` says more.
2. **See what Anthropic says.** The [Sessions](https://platform.claude.com/sessions) page of the workspace
   shows the cost of each conversation. Look there on the same day, since LogiBot deletes
   conversations after 24 hours. If one is still running, wait until it is not: a ticket that is
   settled too early comes back with the whole cost, and then you settle it with what is missing. The
   [Cost](https://platform.claude.com/spending/cost) page has the sum of each day (UTC), but only
   once the day is over, and the last day can lack something for a while. So if you are not sure, wait
   until tomorrow.
3. **Find the cause** if a question has cost more than $0.50, or if it happens again. Do not go on
   before you understand it.
4. **Write down what the questions have cost,** one ticket at a time, in dollars and cents: 50 cents are
   `0.50`. Look twice, since this cannot be taken back. If you cannot tell, take the dollars that are
   held, or more if Anthropic shows more:

   ```sh
   runuser -u logibot -- python3 /opt/logibot/app/ledger.py settle TICKET DOLLARS
   ```

5. **End the pause,** with the dollars that Anthropic shows for today and for this month (UTC). If less
   is written here, the command says so and does nothing. Then `add` what is missing, on the day on
   which it was spent. More than Anthropic shows does no harm.

   ```sh
   runuser -u logibot -- python3 /opt/logibot/app/ledger.py add YYYY-MM-DD DOLLARS
   runuser -u logibot -- python3 /opt/logibot/app/ledger.py resume --today DOLLARS --month DOLLARS
   ```

   It prints the reasons that it ends. Read them, since one may be new. LogiBot answers again from the
   next question on. If it does not, `systemctl restart logibot`.

If the clock of the server was ahead, `status` names a day that has not come yet, and LogiBot answers
nothing until it is put right. When the clock is right again, say on which day the money was spent:

```sh
runuser -u logibot -- python3 /opt/logibot/app/ledger.py move WRONG-DAY RIGHT-DAY
```

`spent.log`, beside `spent.json`, keeps what you did. Do not edit, delete or replace `spent.json`: LogiBot
does not take a missing or damaged file for an empty one, and pauses. If the file is lost or
damaged, `ledger.py new --today DOLLARS --month DOLLARS` makes one from what Anthropic shows. It keeps the
damaged one beside it and begins with a pause.

## Bring the program up to date

The pages come by themselves. The program does not, so that a change on GitHub alone cannot reach the
key. To bring the program or the limits up to date:

```sh
runuser -u logibot -- python3 /opt/logibot/app/ledger.py status     # not with the first program, which has no ledger.py
cp -p /var/lib/logibot/spent.json /root/spent-$(date -u +%F).json
git -C /usr/local/src/modernmath pull
bash /usr/local/src/modernmath/tools/logibot/online/install.sh
runuser -u logibot -- python3 /opt/logibot/app/ledger.py status     # the same as before
```

`install.sh` changes nothing in `/var/lib/logibot`. If LogiBot was allowed to answer, it still is, and
if it was paused, it still is. It also starts Caddy, so a LogiBot that you have taken off the web is
on the web again: run `systemctl disable --now caddy` after it if you do not want that.

The first program of LogiBot (until December 2026) wrote only dollars into `spent.json`. The new one keeps
those, leaves a copy in `spent.before-1.json` and pauses, because the first one did not write down which
questions were under way. Compare the days with the Cost page, as in "When it is paused".

### Go back to the program before

If something is wrong with the spending, do not go back: pause LogiBot, or delete `paid.conf`. If the
program itself is at fault:

```sh
runuser -u logibot -- python3 /opt/logibot/app/ledger.py pause "going back"
cd /opt/logibot && mv app app.bad && mv app.old app
systemctl restart logibot
```

The first program cannot be gone back to in this way. It lets in more than the limits allow, and knows
nothing of `paid.conf`, tickets or pauses, so the new `spent.json` stops it from starting, and the search
with it. Do not give it an old `spent.json` to make it start. Put `app.bad` back instead, without
`paid.conf`.

### Other changes

After a change to `agents/logibot/agent.md`, run the second `apply` of step 2 as well. Ubuntu installs
its security updates by itself. For Caddy, run `apt update && apt upgrade` once a month.

## How it is kept safe

* The key is readable by the administrator alone; systemd hands it to LogiBot when it starts. The
  agent, the page and the nightly program never have it.
* LogiBot listens on the server itself, and Caddy passes visitors on to it. It answers only its own
  page, so that another site cannot spend your money through its visitors' browsers.
* The agent can search and read ModernMath, and nothing else: no files, no commands, no web.
* Network addresses are never written down (`public.py`), and Caddy leaves them out of its messages.
  Hetzner may keep technical logs of its own.
