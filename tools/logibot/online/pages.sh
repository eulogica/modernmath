#!/bin/bash
# Fetches the pages of ModernMath from GitHub and builds what LogiBot reads. logibot-pages.service
# runs it. LogiBot gets the new pages only if it can open them; otherwise it keeps the old ones.
set -euo pipefail
cd "$STATE_DIRECTORY"
python=/opt/logibot/venv/bin/python

if [ -d modernmath/.git ]; then
    git -C modernmath fetch --quiet --depth 1 origin main
    git -C modernmath reset --quiet --hard FETCH_HEAD
else
    rm -rf modernmath
    git clone --quiet --depth 1 --branch main https://github.com/eulogica/modernmath.git modernmath
fi
new="pages-$(git -C modernmath rev-parse --short=12 HEAD)"
if [ "$(readlink current || true)" = "$new" ]; then
    echo "No new pages."
    exit 0
fi
rm -rf "$new"
"$python" modernmath/tools/logibot/library.py build "$new"
"$python" /opt/logibot/app/server.py --check --search "$new"
ln -sfn "$new" next
mv -T next current
# The pages before these stay, to go back to.
ls -dt pages-* | tail -n +3 | xargs -r rm -rf --
