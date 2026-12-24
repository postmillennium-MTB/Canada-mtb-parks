#!/usr/bin/env python3
"""Check that the code shared by the four PMR park guides is still identical.

The four guides are separate single-file pages:
  USA          postmillennium-MTB/USA-bike-parks
  Canada       postmillennium-MTB/Canada-mtb-parks
  New Zealand  postmillennium-MTB/kiwi
  Europe       postmillennium-MTB/euro

Nothing is shared at runtime, so a few blocks are copied by hand into every
index.html. This script compares those copies and reports any that drifted:

  * the Mountain tab block between "MOUNTAIN TAB STYLES (shared)" and
    "END MOUNTAIN TAB STYLES" (the style grid and every chart but Classic)
  * its grid and chart styles, between "MOUNTAIN STYLE GRID CSS (shared)" and
    "END MOUNTAIN STYLE GRID CSS"
  * function renderPeakChart (the Classic peak chart)
  * the "Other bike parks:" flag row: its styles between "SISTER GUIDES ROW
    STYLES (shared)" and "END SISTER GUIDES ROW STYLES", and its markup between
    "SISTER GUIDES ROW (shared)" and "END SISTER GUIDES ROW -->"
  * this script itself (tools/check-shared.py)

Usage, from any one of the four repos:
  python3 -I tools/check-shared.py              compare with sibling folders next to this repo
  python3 -I tools/check-shared.py --github     compare with what is on GitHub (main branch)
  python3 -I tools/check-shared.py A B C D      compare these repo folders or index.html files

Exit code 0 when every copy matches, 1 when something drifted or is missing.
Standard library only; nothing here is part of the published page.
"""
import difflib
import os
import sys
import urllib.request

GUIDES = [
    ('USA', 'USA-bike-parks'),
    ('Canada', 'Canada-mtb-parks'),
    ('New Zealand', 'kiwi'),
    ('Europe', 'euro'),
]
RAW = 'https://raw.githubusercontent.com/postmillennium-MTB/{repo}/main/{path}'


def marked_block(text, start, end):
    """Lines from the line holding `start` to the line holding `end`, inclusive."""
    lines = text.split('\n')
    s = next((i for i, l in enumerate(lines) if start in l), None)
    if s is None:
        return None
    e = next((i for i in range(s + 1, len(lines)) if end in lines[i]), None)
    return None if e is None else lines[s:e + 1]


def function_block(text, name):
    """A top-level `function name(` up to its closing brace at column 0."""
    lines = text.split('\n')
    s = next((i for i, l in enumerate(lines) if l.startswith('function ' + name + '(')), None)
    if s is None:
        return None
    e = next((i for i in range(s + 1, len(lines)) if lines[i] == '}'), None)
    return None if e is None else lines[s:e + 1]


CHECKS = [
    ('Mountain tab block (style grid and charts)', 'index.html',
     lambda t: marked_block(t, 'MOUNTAIN TAB STYLES (shared)', 'END MOUNTAIN TAB STYLES')),
    ('Mountain style grid CSS', 'index.html',
     lambda t: marked_block(t, 'MOUNTAIN STYLE GRID CSS (shared)', 'END MOUNTAIN STYLE GRID CSS')),
    ('renderPeakChart (Classic chart)', 'index.html',
     lambda t: function_block(t, 'renderPeakChart')),
    ('"Other bike parks:" row styles', 'index.html',
     lambda t: marked_block(t, 'SISTER GUIDES ROW STYLES (shared)', 'END SISTER GUIDES ROW STYLES')),
    ('"Other bike parks:" row markup', 'index.html',
     lambda t: marked_block(t, 'SISTER GUIDES ROW (shared)', 'END SISTER GUIDES ROW -->')),
    ('tools/check-shared.py', 'tools/check-shared.py',
     lambda t: t.split('\n')),
]


def read_local(folder, path):
    p = os.path.join(folder, path)
    if not os.path.isfile(p):
        return None
    with open(p, encoding='utf-8') as f:
        return f.read()


def read_github(repo, path):
    try:
        with urllib.request.urlopen(RAW.format(repo=repo, path=path), timeout=60) as r:
            return r.read().decode('utf-8')
    except Exception as e:  # network or 404: report as missing
        print('  could not fetch {}/{}: {}'.format(repo, path, e))
        return None


def find_siblings():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    parent = os.path.dirname(here)
    names = {n.lower(): n for n in os.listdir(parent)}
    folders = []
    for label, repo in GUIDES:
        n = names.get(repo.lower())
        folders.append((label, os.path.join(parent, n) if n else None))
    return folders


def main(argv):
    if argv[:1] == ['--github']:
        sources = [(label, lambda path, repo=repo: read_github(repo, path)) for label, repo in GUIDES]
    elif argv:
        sources = []
        for a in argv:
            folder = os.path.dirname(a) if a.endswith('.html') else a
            sources.append((os.path.basename(os.path.abspath(folder)), lambda path, f=folder: read_local(f, path)))
    else:
        sources = []
        for label, folder in find_siblings():
            if folder is None:
                print('{}: no sibling folder found next to this repo (try --github)'.format(label))
                sources.append((label, lambda path: None))
            else:
                sources.append((label, lambda path, f=folder: read_local(f, path)))

    texts = {}
    drift = False
    for name, path, extract in CHECKS:
        copies = []
        for label, read in sources:
            key = (label, path)
            if key not in texts:
                texts[key] = read(path)
            t = texts[key]
            copies.append((label, extract(t) if t is not None else None))
        present = [(l, c) for l, c in copies if c is not None]
        missing = [l for l, c in copies if c is None]
        if missing:
            drift = True
            print('MISSING  {}: not found in {}'.format(name, ', '.join(missing)))
        if not present:
            continue
        ref_label, ref = present[0]
        differ = [(l, c) for l, c in present[1:] if c != ref]
        if not differ and not missing:
            print('OK       {} ({} lines, identical in all {})'.format(name, len(ref), len(present)))
            continue
        for l, c in differ:
            drift = True
            diff = list(difflib.unified_diff(ref, c, ref_label, l, lineterm='', n=1))
            print('DRIFT    {}: {} differs from {} ({} changed lines)'.format(
                name, l, ref_label, sum(1 for d in diff if d[:1] in '+-') - 2))
            for d in diff[:40]:
                print('         ' + d)
            if len(diff) > 40:
                print('         ...')
    if drift:
        print('\nCopy the newest version of each drifted block into all four guides (see "Sister guides" in README.md).')
    return 1 if drift else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
