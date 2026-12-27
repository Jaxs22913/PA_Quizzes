#!/usr/bin/env python3
"""Put each exam's study guide and cram sheet at the top of that exam's list on the homepage.

    python3 tools/build_exam_guide_links.py           rewrite index.html
    python3 tools/build_exam_guide_links.py --check   exit 1 if index.html is out of date

Reads the cards on guides.html (.guide-subgroup[data-class][data-exam]): the first "Study Guide" card
and the first "Cram Sheet" card. Run it after adding or renaming a guide. Asked for by Jaxon 2026-12-27."""
import os, re, sys
from urllib.parse import unquote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROW = re.compile(r'\n[ \t]*<div class="exam-guides">.*?</div>', re.S)

ICON = {'guide': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
        'cram': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>'}
LINK = ('<a class="eg-link eg-%s" href="%s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>%s</a>')

def cards():
    g = open(os.path.join(ROOT, 'guides.html'), encoding='utf-8').read()
    out = {}
    for sub in re.split(r'(?=<div\b[^>]*class="guide-subgroup[" ])', g)[1:]:
        tag = sub[:sub.index('>')]
        c, e = re.search(r'data-class="([^"]+)"', tag), re.search(r'data-exam="(\d+)"', tag)
        if not (c and e): continue
        found = out.setdefault((c[1], e[1]), {})
        for a in re.finditer(r'<a class="guide-card[^"]*"[^>]*?href="([^"]+)".*?</a>', sub, re.S):
            badge = re.search(r'class="[\w-]*badge[^"]*">\s*([^<]+)<', a[0])
            kind = {'study guide': 'guide', 'cram sheet': 'cram'}.get(badge[1].strip().lower() if badge else '')
            if kind: found.setdefault(kind, a[1])
    return out

def build(s):
    have, n, links, bare = cards(), 0, 0, []
    s = ROW.sub('', s)
    out, cls, pos = [], None, 0
    for m in re.finditer(r'<div class="tab-panel[^>]*data-class="([^"]+)"|<details class="exam-section" data-examid="([^"]+)">\s*<summary>.*?</summary>', s, re.S):
        if m[1]: cls = m[1]; continue
        e = re.search(r'exam(\d+)$', m[2]); got = have.get((cls, e[1])) if e else None
        if not got:
            continue
        for href in got.values():
            if not href.startswith('http') and not os.path.exists(os.path.join(ROOT, unquote(href.split('?')[0].split('#')[0]))):
                sys.exit('missing file: ' + href)
        row = ''.join(LINK % (k, got[k], ICON[k], label) for k, label in (('guide', 'Study Guide'), ('cram', 'Cram Sheet')) if k in got)
        out += [s[pos:m.end()], '\n          <div class="exam-guides">' + row + '</div>']; pos = m.end()
        n += 1; links += len(got)
        if len(got) < 2: bare.append(m[2])
    return ''.join(out) + s[pos:], n, links, bare

if __name__ == '__main__':
    p = os.path.join(ROOT, 'index.html'); old = open(p, encoding='utf-8').read()
    new, n, links, bare = build(old)
    print('%d exams, %d links%s' % (n, links, ', only one of the two: ' + ', '.join(bare) if bare else ''))
    if not n: sys.exit('no exams matched: guides.html or index.html changed shape')
    if '--check' in sys.argv:
        if new != old: sys.exit('index.html is out of date: run python3 tools/build_exam_guide_links.py')
        print('up to date')
    else: open(p, 'w', encoding='utf-8').write(new)
