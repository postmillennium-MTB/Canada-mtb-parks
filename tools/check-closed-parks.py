#!/usr/bin/env python3
"""Fail if a closed park has gone missing from this guide.

Jon's rule (December 2026): closed parks stay on record. They must not drop out of the README
or the guide in a later edit. The same file lives in the USA and Canada guides.

    python3 -I tools/check-closed-parks.py

It reads the tables between CLOSED-PARKS:BEGIN and CLOSED-PARKS:END in README.md, the parks in
index.html, and every earlier version of both in the git history. It fails when:
  1. a park in "Closed or paused, still on the guide" has no card on the guide;
  2. the guide and that table disagree on which parks are closed;
  3. a park that was ever in these README tables is no longer in any of them;
  4. a park that ever had a card has no card now and no row in these tables.
So a park that reopens moves to "Reopened, renamed or removed", and so does a renamed one.
It runs on GitHub after every change (.github/workflows/closed-parks.yml) and needs the full
git history. Standard library only.
"""
import html
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BEGIN, END = '<!-- CLOSED-PARKS:BEGIN -->', '<!-- CLOSED-PARKS:END -->'
ON_GUIDE = 'Closed or paused, still on the guide'


def git(*args):
    r = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True)
    return r.stdout.decode('utf8', 'replace') if r.returncode == 0 else ''


def key(name):
    """Compare names without a trailing bracketed note, as the guide's own lookup does."""
    name = html.unescape(re.sub(r'<[^>]+>', '', name)).replace('\u2019', "'")
    return re.sub(r'\s*\([^)]*\)\s*$', '', name).strip()


def parks_on(page):
    """{name: is_closed} for the USA markup (.park-row) or the Canada PARKS array."""
    out = {}
    if 'class="park-name"' in page:
        for row in re.split(r'(?=<div class="park-row[ "])', page)[1:]:
            m = re.search(r'class="park-name"[^>]*>(.*?)</div>', row, re.S)
            if m:
                out[key(m[1])] = 'data-status="closed"' in row[:200]
    elif 'const PARKS' in page:
        for entry in re.split(r'(?=\{\s*id:\s*\d+,\s*province:)', page)[1:]:
            m = re.search(r'''name:\s*\{\s*en:\s*(?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)')''', entry)
            if m:
                badges = re.search(r'badges:\s*\[([^\]]*)\]', entry)
                out[key((m[1] or m[2]).replace('\\', ''))] = bool(badges and 'closed' in badges[1])
    return out


def tables(readme):
    """{table heading: {name: status}} from the marked block; None if the block is missing."""
    if BEGIN not in readme or END not in readme:
        return None
    out, head = {}, ''
    for line in readme.split(BEGIN, 1)[1].split(END, 1)[0].splitlines():
        if line.startswith('#'):
            head = line.lstrip('# ').strip()
        elif line.startswith('|'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if cells[0] != 'Park' and not set(cells[0]) <= set('-: '):
                out.setdefault(head, {})[key(cells[0].replace('**', ''))] = cells[2] if len(cells) > 2 else ''
    return out


def past(path, read):
    commits = git('log', '--format=%H', 'HEAD', '--', path).split()
    with ThreadPoolExecutor(8) as pool:
        return set().union(*pool.map(lambda c: read(git('show', f'{c}:{path}')), commits), set())


def main():
    problems = []
    parks = parks_on((ROOT / 'index.html').read_text(encoding='utf8'))
    lists = tables((ROOT / 'README.md').read_text(encoding='utf8'))
    if not parks:
        problems.append('No parks could be read from index.html.')
    if lists is None:
        sys.exit(f'FAIL: the closed parks block ({BEGIN} ... {END}) is missing from README.md.')
    if git('rev-parse', '--is-shallow-repository').strip() != 'false':
        sys.exit('FAIL: this check needs the full git history (git fetch --unshallow).')
    here = lists.get(ON_GUIDE, {})
    recorded = set().union(*lists.values(), set())

    for name, status in here.items():
        if name not in parks:
            problems.append(f'"{name}" is in the README\'s closed list but has no card in index.html.')
        elif status.lower().startswith('closed') != parks[name]:
            problems.append(f'"{name}": README says "{status}", but its card is '
                            f'{"marked" if parks[name] else "not marked"} closed.')
    for name, closed in parks.items():
        if closed and name not in here:
            problems.append(f'"{name}" is marked closed on the guide but is not in the README\'s closed list.')
    was_listed = past('README.md', lambda t: {n for v in (tables(t) or {}).values() for n in v})
    for name in sorted(was_listed - recorded):
        problems.append(f'"{name}" used to be in the README\'s closed parks tables and is gone. '
                        'Put it back, or move it to "Reopened, renamed or removed".')
    had_card = past('index.html', lambda t: set(parks_on(t)))
    for name in sorted(had_card - set(parks) - recorded):
        problems.append(f'"{name}" used to have a card and is gone. Restore the card, or record it in the README tables.')

    if problems:
        sys.exit('FAIL: closed parks check\n  - ' + '\n  - '.join(problems))
    print(f'OK: {len(recorded)} parks on record, {sum(parks.values())} marked closed on the guide, '
          f'{len(had_card)} names checked from the history.')


if __name__ == '__main__':
    main()
