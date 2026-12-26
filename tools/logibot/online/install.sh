#!/bin/bash
# Sets LogiBot up on a server of its own with Ubuntu, or brings its program up to date there. Run it
# as root, from a checkout of ModernMath with online/claude-lock.json in it (see README.md):
#
#   bash tools/logibot/online/install.sh
#
# It leaves alone what was spent (/var/lib/logibot), and whether LogiBot may spend anything
# (/etc/systemd/system/logibot.service.d). On a new server, LogiBot may not: there is only the search.
set -euo pipefail
cd "$(dirname "$0")/.."
[ "$(id -u)" = 0 ] || { echo "Run this as root."; exit 1; }
[ -s online/claude-lock.json ] || { echo "online/claude-lock.json is missing. README.md, step 2, makes it."; exit 1; }
address=$(sed -n 's|.*--public https://\([^ ]*\).*|\1|p' online/logibot.service)

echo "1. The programs that LogiBot needs"
export DEBIAN_FRONTEND=noninteractive
if [ ! -s /etc/apt/sources.list.d/caddy-stable.list ]; then   # the Caddy of Ubuntu is old
    apt-get install -yq curl gpg >/dev/null
    curl -1sSLf https://dl.cloudsmith.io/public/caddy/stable/gpg.key |
        gpg --dearmor --yes -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
    curl -1sSLf https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt -o /etc/apt/sources.list.d/caddy-stable.list
fi
apt-get update -q >/dev/null
apt-get install -yq git python3-venv caddy ufw unattended-upgrades >/dev/null

echo "2. A closed door for everything but the web and the administrator"
for port in 22/tcp 80/tcp 443/tcp 443/udp; do ufw allow "$port" >/dev/null; done
ufw --force enable >/dev/null
if [ -s /root/.ssh/authorized_keys ]; then   # otherwise a password may be the only way in
    printf 'PasswordAuthentication no\nKbdInteractiveAuthentication no\n' > /etc/ssh/sshd_config.d/10-keys-only.conf
    systemctl try-reload-or-restart ssh   # Ubuntu starts it only when somebody connects
fi
if [ -z "$(swapon --noheadings)" ]; then   # building the pages must not stop LogiBot for want of memory
    fallocate -l 1G /swapfile && chmod 600 /swapfile && mkswap -q /swapfile && swapon /swapfile
    echo "/swapfile none swap sw 0 0" >> /etc/fstab
fi

echo "3. LogiBot"
for user in logibot logibot-pages; do
    id "$user" >/dev/null 2>&1 || useradd --system --no-create-home --shell /usr/sbin/nologin "$user"
done
install -d -m 755 /opt/logibot
install -d -m 700 /etc/logibot
[ -x /opt/logibot/venv/bin/pip ] || python3 -m venv /opt/logibot/venv
/opt/logibot/venv/bin/pip install --quiet --disable-pip-version-check -r requirements.txt
rm -rf /opt/logibot/app.new
cp -r . /opt/logibot/app.new
chmod -R u=rwX,go=rX /opt/logibot/app.new
rm -rf /opt/logibot/app.old
[ ! -d /opt/logibot/app ] || mv /opt/logibot/app /opt/logibot/app.old
mv /opt/logibot/app.new /opt/logibot/app
if [ ! -s /etc/logibot/anthropic-key ]; then
    read -rsp "   Paste the API key of LogiBot's workspace and press Enter (it is not shown): " key
    echo
    [ -n "$key" ] || { echo "No key, so LogiBot cannot start. Run this again."; exit 1; }
    (umask 077; printf '%s\n' "$key" > /etc/logibot/anthropic-key)
    unset key
fi

echo "4. The pages of ModernMath (a minute or two)"
caddy validate --config online/Caddyfile --adapter caddyfile >/dev/null 2>&1 ||
    { caddy validate --config online/Caddyfile --adapter caddyfile; exit 1; }
cp online/logibot.service online/logibot-pages.service online/logibot-pages.timer /etc/systemd/system/
cp online/Caddyfile /etc/caddy/Caddyfile
systemctl daemon-reload
systemctl start logibot-pages.service
systemctl enable --quiet --now logibot-pages.timer
systemctl enable --quiet logibot.service
echo "   LogiBot finishes the questions under way before it starts again: up to six minutes."
systemctl restart logibot.service
systemctl reload-or-restart caddy

echo "5. Does it answer?"
for _ in $(seq 30); do
    if status=$(curl -sf -m 5 -H "Host: $address" http://127.0.0.1:8770/logibot/status); then
        echo "   $status"
        case $status in
            *'"ready": true'*) echo "LogiBot answers questions, and spends money for them." ;;
            *) echo "The search works. LogiBot itself does not answer, and spends nothing. The reason is in"
               echo "journalctl -u logibot -n 5, and README.md says what to do (Let LogiBot answer; When it is paused)." ;;
        esac
        echo "LogiBot is at https://$address/logibot/ once that address leads to this server."
        exit 0
    fi
    sleep 2
done
echo "LogiBot has not started. The reason is at the end of: journalctl -u logibot -n 50"
exit 1
