#!/bin/bash
# Sets up posting to 3kpi (www.3kpi.icu) for the user running it. Run it from the 3kdb folder:
#
#   ./setup_3kpi.sh
#
# It makes your 3kpi outbox folder, installs python's requests if it's missing, asks for
# your 3kpi token, and adds the cron job that sends the outbox every minute.
# Safe to run again: anything already set up is left as it is.

set -u
cd "$(dirname "$(readlink -f "$0")")" || exit 1
ROOT="$(pwd)"
sysuser="$(id -un)"

# 3kdb doesn't post to 3kpi itself: captures wait in logs/<user>/3kpi/outbox, and
# scripts/3kpiOutbox.py sends them from cron every minute (see that script)
mkdir -p "logs/$sysuser/3kpi/outbox"
echo "3kpi: outbox is logs/$sysuser/3kpi/outbox"

if ! command -v python3 >/dev/null; then
    echo "3kpi: python3 is missing. Install it (sudo apt-get install python3) and run ./setup_3kpi.sh again"
    exit 1
fi
if ! python3 -c 'import requests' 2>/dev/null; then
    echo "3kpi: installing python3-requests"
    sudo apt-get -y install python3-requests
fi

# The token 3kpi gives you for posting. It stays in this folder (gitignored), readable only by you
if [ -s .3kpi_token ]; then
    echo "3kpi: token already in .3kpi_token"
else
    read -r -s -p "3kpi token (Enter to skip for now): " token
    echo
    if [ -n "$token" ]; then
        (umask 077; printf '%s\n' "$token" > .3kpi_token)
        echo "3kpi: token saved in .3kpi_token"
    else
        echo "3kpi: no token yet. Posts wait in the outbox until you add one (./setup_3kpi.sh)"
    fi
fi

# The cron job, for this folder. One line per 3kdb folder, so it isn't added twice
line="* * * * * cd '$ROOT' && python3 scripts/3kpiOutbox.py"
if crontab -l 2>/dev/null | grep -Fq "cd '$ROOT' && python3 scripts/3kpiOutbox.py"; then
    echo "3kpi: cron job already set up"
else
    (crontab -l 2>/dev/null; echo "$line") | crontab -
    echo "3kpi: cron job added, the outbox is sent every minute"
fi
