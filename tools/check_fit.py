# -*- coding: utf-8 -*-
"""Do the games fit the window? Checks the local game pages inside the live site's frame.

    python tools/check_fit.py                      # all games, laptop and wide sizes
    python tools/check_fit.py game/memory.html     # some pages
    python tools/check_fit.py --sizes 1366x657,390x700

Each page is loaded from the live site (menu, breadcrumb, site CSS), then its content is
replaced with the local file's body, so unpublished changes are measured in the real frame.
Reported: play elements (buttons, canvas, inputs, selects, boards) whose bottom edge is
below the window. Parts that are not needed to play (statistics, best times, notes) are
skipped through IGNORE. Copies in game/en and game/tr follow their source pages, so only
the sources are checked unless a copy is named.
"""
import glob, io, os, re, sys, urllib.request

from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://sercankulcu.github.io'
SIZES = [(1366, 657), (1536, 730), (1920, 950)]

# parts that may sit below the window (not needed to play); the same classes are used by
# the copies in game/en and game/tr, so one list serves every page
IGNORE = ', '.join([
    '.minesweeper-below',      # best times
    '.coinflip-block',         # recent flips, statistics, simulation
    '.fiveletters-actions',    # daily / free mode switch
    '.sixletters-actions',
])

PLAY = 'canvas, button, input, select, [role=grid], [class*=board], [class*=grid], [class*=keyboard], [class*=keypad]'

JS = """([vh, play, ignore]) => {
  const pc = document.querySelector('.page__content'); const out = [];
  for (const e of pc.querySelectorAll(play)) {
    if (e.closest('dialog, .tool-related, [hidden]')) continue;
    if (ignore && e.closest(ignore)) continue;
    const b = e.getBoundingClientRect(), cs = getComputedStyle(e);
    if (!b.width || !b.height || cs.visibility === 'hidden' || cs.display === 'none') continue;
    const bottom = Math.round(b.bottom + scrollY);
    if (bottom > vh + 1) out.push([(e.id || String(e.className) || e.tagName).slice(0, 30), bottom - vh]);
  }
  out.sort((a, b) => b[1] - a[1]);
  return out;
}"""


def permalink(path):
    t = io.open(os.path.join(REPO, path), encoding='utf-8').read()
    return re.search(r'^permalink:\s*"?([^"\n]+)', t, re.M).group(1).strip(), t.split('\n---', 1)[1]


def framed(url, body):
    live = urllib.request.urlopen(SITE + url).read().decode('utf-8')
    a = '<section class="page__content" itemprop="text">'
    i = live.index(a) + len(a)
    j = live.index('<nav class="tool-related"', i)
    return live[:i] + body + live[j:]


def serve(html):
    return lambda route: route.fulfill(body=html, content_type='text/html; charset=utf-8')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    sizes = SIZES
    if '--sizes' in sys.argv:
        sizes = [tuple(int(x) for x in s.split('x')) for s in sys.argv[sys.argv.index('--sizes') + 1].split(',')]
        args = [a for a in args if a != sys.argv[sys.argv.index('--sizes') + 1]]
    files = args or sorted(f.replace(os.sep, '/') for f in glob.glob(os.path.join(REPO, 'game', '*.html')))
    files = [os.path.relpath(f, REPO).replace(os.sep, '/') if os.path.isabs(f) else f for f in files]
    bad = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome')
        for path in files:
            url, body = permalink(path)
            html = framed(url, body)
            row = []
            for vw, vh in sizes:
                ctx = browser.new_context(viewport={'width': vw, 'height': vh})
                ctx.route(SITE + url, serve(html))
                pg = ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)[:80]))
                pg.goto(SITE + url, wait_until='load'); pg.wait_for_timeout(700)
                over = pg.evaluate(JS, [vh, PLAY, IGNORE])
                ctx.close()
                if over or errs:
                    bad += 1
                    row.append('%dx%d: %s%s' % (vw, vh, ', '.join('%s +%d' % (n, d) for n, d in over[:4]),
                                                (' ERR ' + errs[0]) if errs else ''))
            print('%-34s %s' % (url, ' | '.join(row) if row else 'ok'))
        browser.close()
    print('%d page/size combinations overflow' % bad)


if __name__ == '__main__':
    main()
