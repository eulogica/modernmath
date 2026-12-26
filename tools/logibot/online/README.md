# LogiBot for everybody

How to put LogiBot on the web, at <https://ask.modernmath.com/logibot/>, and look after it there.
The site itself stays on GitHub Pages. LogiBot needs a small server of its own, because an answer
needs a key for Claude, and a key cannot be put in a page.

What the server does:

* it answers questions, with the limits below;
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
reached, LogiBot says so and the search by words goes on. The questions under way at that moment are
still answered, so the spending can pass a limit by some cents, and by $3 at the very most (six
conversations of $0.50). The limit of the workspace at Anthropic (step 1) is there in case the
server itself is at fault.

The server costs about €6.70 a month (Hetzner CPX02 in Helsinki with an IPv4 address, VAT included,
December 2026).

## Set it up

These files must be on the branch `main` first: the server takes them from there.

1. **A workspace for LogiBot at Anthropic.** In the [Claude Console](https://platform.claude.com),
   make a workspace called LogiBot, and give it a monthly spend limit of $60. It cannot be the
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

   The last command asks for the API key of step 1, and ends by saying whether LogiBot answers.

6. **Try it.** Open <https://ask.modernmath.com/logibot/> and ask something. Read the
   [notice](https://ask.modernmath.com/logibot/privacy) once more. Only then link to LogiBot from
   ModernMath. The link goes on the search page, in `latex/tools/search.html`.

If the address is not `ask.modernmath.com`, change it in `logibot.service`, in `Caddyfile` and in
`latex/tools/search.html`; a test checks that they agree.

## Look after it

All commands run on the server (`ssh root@SERVER`).

| To | Do |
|---|---|
| see whether it runs | `systemctl status logibot` |
| read what went wrong | `journalctl -u logibot -n 50`, or `-u logibot-pages` for the nightly pages |
| see what it has spent this month | `cat /var/lib/logibot/spent.json` (dollars a day) |
| read the questions | `cat /var/lib/logibot/questions/*.jsonl`; `"gap": true` marks what ModernMath lacks |
| stop it at once | `systemctl disable --now logibot`; `systemctl enable --now logibot` starts it again |
| take it off the web, but go on deleting old questions and conversations | `systemctl disable --now caddy`; `systemctl enable --now caddy` puts it back, and so does `install.sh` |
| take it off the web for good | take the link out of `latex/tools/search.html` first, so that no reader finds a dead link |
| take new pages now | `systemctl start logibot-pages` |
| go back to the pages before | `cd /var/lib/logibot-pages`, `ls -d pages-*`, `ln -sfn pages-… current`, `systemctl restart logibot` |
| go back to the program before | `cd /opt/logibot`, `mv app app.bad`, `mv app.old app`, `systemctl restart logibot` |
| change the key | `rm /etc/logibot/anthropic-key`, then run `install.sh` again; delete the old key in the Console |
| delete the questions of a day | `rm /var/lib/logibot/questions/YYYY-MM-DD.jsonl` |

The pages come by themselves. The program does not, so that a change on GitHub alone cannot reach the
key. To bring the program or the limits up to date:

```sh
git -C /usr/local/src/modernmath pull
bash /usr/local/src/modernmath/tools/logibot/online/install.sh
```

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
