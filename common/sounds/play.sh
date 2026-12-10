#!/bin/sh
# Plays one of the 3kdb sounds in this folder with the first sound player it finds.
# Usage: sh common/sounds/play.sh <name>     plays <name>.wav (tell, chat or bot)
#        sh common/sounds/play.sh --check    prints the player it would use, or none
# The sound toggles in common/sounds.tin call it. With no player it exits 3, and a tell rings the bell instead.

dir=$(cd "$(dirname "$0")" && pwd)

find_player() {
    for p in ffplay paplay pw-play aplay afplay; do
        if command -v "$p" >/dev/null 2>&1; then
            echo "$p"
            return
        fi
    done
    # Windows Subsystem for Linux: Windows plays it through PowerShell
    if command -v powershell.exe >/dev/null 2>&1 && command -v wslpath >/dev/null 2>&1; then
        echo "powershell.exe"
        return
    fi
    echo "none"
}

player=$(find_player)

if [ "$1" = "--check" ]; then
    echo "$player"
    exit 0
fi

file="$dir/$1.wav"
[ -f "$file" ] || exit 2

case "$player" in
    ffplay) ffplay -nodisp -autoexit -loglevel quiet "$file" ;;
    paplay) paplay "$file" ;;
    pw-play) pw-play "$file" ;;
    aplay) aplay -q "$file" ;;
    afplay) afplay "$file" ;;
    powershell.exe)
        winfile=$(wslpath -w "$file")
        powershell.exe -NoProfile -NonInteractive -Command "(New-Object Media.SoundPlayer '$winfile').PlaySync()"
        ;;
    *) exit 3 ;;
esac
