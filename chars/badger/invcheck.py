#!/usr/bin/env python3
"""Compare the inventory just listed with the one saved before (see invcheck.tin).

invcheck.py <character> [raw], run from the 3kdb folder. raw reads the hidden listing.
Reads the end of the character's session log, writes what the client should say or keep to
logs/invcheck/<character>.tin, and saves what is carried now.
"""
import glob
import json
import os
import re
import sys
import time
from collections import Counter

OUT = os.path.join('logs', 'invcheck')
TAIL = 300000
ANSI = re.compile(r'\x1b\[[0-9;]*m|\r')
NORMAL = re.compile(r'^\s*#\s+Item\s*$')
SHOP = re.compile(r'^\s*#\s+Items\s+Sell Value')
NECRO = re.compile(r"^\S+'s .*Phylactery|^Wielded Weapon")
BURDEN = re.compile(r'^You are (lightly burdened|burdened|encumbered|heavily loaded|over taxed'
                    r'|collapsing under your load)')
ROW = re.compile(r'^\s{0,3}(\d+)\s+(?::\s*)?(\S.*)$')
ROLM = re.compile(r'^(rod of lordly might|dragonblade|psimace|acidslinger|venomclaw|photonsphere'
                  r'|holyscythe|glacialaxe|arclance|solarflail)\b')


def clean(name):
    """Item name without what changes by itself: state in brackets, article, full stop."""
    name = re.split(r'\s+[(\[{]|\s+-=', name)[0].strip(' .').lower()
    name = re.sub(r'^(a|an|the)\s+', '', name)
    return 'rolm' if ROLM.match(name) else name


def add(items, text, count, worn=False):
    text = re.sub(r'\s+', ' ', text).strip()
    kept = text.startswith('*')
    name = clean(text.lstrip('*'))
    if name and not name.startswith("you can '"):
        items['kept' if kept else 'loose'][name] += count
        if not kept:
            if re.search(r'\(held\b', text):
                items['held'][name] += count
            elif worn or re.search(r'\((worn|wielded)\b', text):
                items['worn'][name] += count


def read_table(lines, shop):
    """Normal and shop layout. None when the listing has no end yet."""
    items = {k: Counter() for k in ('kept', 'loose', 'worn', 'held')}
    cur = None
    for line in lines:
        coins = re.match(r'^\s*\d+ coins\b', line)
        end = coins or BURDEN.match(line) or (not line.strip() and cur)
        if end:
            if cur:
                add(items, *cur)
            return items
        if re.match(r'^\s*-+[\s-]*$', line):
            continue
        row = ROW.match(line)
        if row:
            if cur:
                add(items, *cur)
            text = row.group(2)
            if shop:
                if re.search(r'\bkeeping\s*$', text) and not text.startswith('*'):
                    text = '*' + text
                text = re.sub(r'\s+(keeping|[\d,]+)\s*$', '', text)
            # In a shop the number is the item's place in the list, each copy has its own line
            cur = (text, 1 if shop else int(row.group(1)))
        elif cur and re.match(r'^\s{3,}\S', line):
            cur = (cur[0] + ' ' + line.strip(), cur[1])
    return None


def read_necro(lines):
    """Necro layout: headings, slot - *item lines, wrapped names further in, then Encumberance."""
    items = {k: Counter() for k in ('kept', 'loose', 'worn', 'held')}
    cur, wield = None, False
    for line in lines:
        if line.startswith('Encumberance'):
            if cur:
                add(items, cur, 1, wield)
            return items
        if not line.strip():
            return None
        weapon = re.match(r'^Wielded Weapon(?::| -=)\s*(.*)$', line)
        slot = re.match(r'^\s{1,3}[a-z][a-z ]*?\s*- (\*?\S.*)$', line)
        plain = re.match(r'^ {1,3}(\*?\S.*)$', line)
        if weapon or slot or plain or not line.startswith(' '):
            if cur:
                add(items, cur, 1, wield)
            cur, wield = None, bool(weapon)
        if weapon:
            text = weapon.group(1)
            cur = None if 'nothing!' in text else text
        elif slot or plain:
            cur = (slot or plain).group(1)
            many = re.match(r'^(\*?)(\d+) (?:x )?(.*)$', cur)
            if many and int(many.group(2)) < 100:
                for _ in range(int(many.group(2)) - 1):
                    add(items, many.group(1) + many.group(3), 1)
                cur = many.group(1) + many.group(3)
        elif cur and line.startswith('    '):
            cur += ' ' + line.strip()
    return None


def last_inventory(lines):
    """The newest complete listing. A filtered one (ii unkept) is never taken."""
    for i in range(len(lines) - 1, -1, -1):
        line = lines[i]
        kind = ('normal' if NORMAL.match(line) else 'shop' if SHOP.match(line)
                else 'necro' if NECRO.match(line) else None)
        if not kind:
            continue
        if kind == 'necro' and i and 'Phylactery' in lines[i - 1]:
            continue
        if any(re.match(r'^(ii|i\d?) \S', x) for x in lines[max(0, i - 3):i]):
            return None, None
        rest = lines[i:i + 400] if kind == 'necro' else lines[i + 1:i + 400]
        got = read_necro(rest) if kind == 'necro' else read_table(rest, kind == 'shop')
        # Only the newest listing counts, never an older one when it is filtered or cut off
        if got and sum(got['kept'].values()) + sum(got['loose'].values()) >= 5:
            return kind, got
        return None, None
    return None, None


def safe(text):
    """Only plain characters go into the file the client reads."""
    return re.sub(r"[^A-Za-z0-9 ',.:-]", '', text)


def log_lines(char):
    logs = glob.glob(os.path.join('logs', '*', 'sessions', char + '_*.log'))
    if not logs:
        return []
    with open(max(logs, key=os.path.getmtime), 'rb') as handle:
        handle.seek(0, os.SEEK_END)
        handle.seek(max(0, handle.tell() - TAIL))
        text = handle.read().decode('utf-8', 'replace')
    return [re.sub(r'^TIMESTAMP: [\d:]+ \| ?', '', ANSI.sub('', x)) for x in text.split('\n')]


def compare(old, now):
    gone, unkept, new = [], [], []
    for name, n in old['kept'].items():
        have, free = now['kept'][name], now['loose'][name]
        if have + free < n:
            gone.append(f'{n - have - free}x {name}')
        # The enchanted coffin never shows a *, kept or not
        if have < n and free and name != 'enchanted coffin':
            unkept.append(f'{min(free, n - have)}x {name}')
    for name, n in now['kept'].items():
        if n > old['kept'].get(name, 0):
            new.append(f'{n - old["kept"].get(name, 0)}x {name}')
    return gone, unkept, new


def write(path, text):
    with open(path + '.new', 'w') as handle:
        handle.write(text)
    os.replace(path + '.new', path)


def main():
    char = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    result = os.path.join(OUT, char + '.tin')
    write(result, '#NOP -- nothing to say;\n')
    if sys.argv[2:] == ['raw']:
        # The hidden check: only the item lines and the coins line, without the header
        try:
            # The game can split its text after a carriage return. Only a newline ends a line here,
            # or that return would look like the blank line at the end of the listing.
            with open(os.path.join(OUT, char + '.raw'), errors='replace', newline='\n') as handle:
                now = read_table([ANSI.sub('', x).rstrip('\n') for x in handle], False)
        except OSError:
            now = None
    else:
        now = last_inventory(log_lines(char))[1]
    # A full listing always has something kept, i unkept never does
    if not now or not now['kept']:
        return
    save = os.path.join(OUT, char + '.json')
    old = None
    if os.path.exists(save):
        with open(save) as handle:
            old = json.load(handle)
    say = ['#NOP -- made by the inventory check;']
    if old:
        gone, unkept, new = compare(old, now)
        if gone:
            say.append(f'#list ic_out add {{{{not on you any more since {old["time"]}: '
                       f'{safe(", ".join(gone))}}}}};')
        if unkept:
            say.append(f'#list ic_out add {{{{lost its keep: {safe(", ".join(unkept))}}}}};')
        if gone or unkept or new:
            with open(os.path.join(OUT, char + '_history.txt'), 'a') as handle:
                handle.write(f'{time.strftime("%F %T")} gone: {", ".join(gone) or "-"}'
                             f' | lost its keep: {", ".join(unkept) or "-"}'
                             f' | new: {", ".join(new) or "-"}\n')
    if now['worn']:
        say.append('#list ic_keep add {{all equip}};')
    for name in now['held']:
        word = re.split(r' (?:of|that|with|from) ', name)[0].split()[-1]
        say.append(f'#list ic_keep add {{{{{safe(word)}}}}};')
    write(save, json.dumps({'time': time.strftime('%F %T'), 'kept': now['kept'],
                            'loose': now['loose']}, indent=1))
    write(result, '\n'.join(say) + '\n')


if __name__ == '__main__':
    main()
