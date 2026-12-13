# Yeniden yazım denetimi: bir HTML notunda git HEAD sürümüne göre yalnız düzyazının değiştiğini doğrular.
# Kullanım (repo kökünden): python tools/review/check_structure.py files/<ders>/notes/<dosya>.html
"""Compare a rewritten English note with its original (git HEAD) version.

Usage: python check_structure.py <repo-relative path> [<repo-relative path> ...]
Run from the repository root. Exits non-zero if anything other than prose text changed.

Checks:
  1. Tag skeleton: the sequence of tags (name + id/class/href/src/data-* attributes) is identical.
  2. Protected blocks are byte-identical: <pre>, <script>, <style>, <svg>, <math>, <code>, <head>.
  3. Numbers: the multiset of numbers in the visible text is unchanged per <p>/<li>/<td>/<th>/<figcaption>.
  4. No forbidden patterns were introduced: {{  {%  :word:
  5. Reports the prose word ratio (new/old).
"""
import re
import subprocess
import sys
from collections import Counter

PROTECT = re.compile(r'<(pre|script|style|svg|math|code|head)\b[^>]*>.*?</\1>', re.S | re.I)
TAG = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9-]*)([^>]*)>')
KEEP_ATTR = re.compile(r'\b(id|class|href|src|data-[\w-]+|lang|colspan|rowspan)\s*=\s*("[^"]*"|\'[^\']*\')')
BLOCK = re.compile(r'<(p|li|td|th|figcaption|h[1-6]|dt|dd|summary|caption)\b[^>]*>(.*?)</\1>', re.S | re.I)
NUM = re.compile(r'(?<![\w.])\d+(?:[.,]\d+)*')
EMOJI = re.compile(r'(?<![\w/]):[a-z0-9_+-]+:(?!\w)')


def skeleton(s):
    s = PROTECT.sub(lambda m: '<' + m.group(1) + '/>', s)
    out = []
    for m in TAG.finditer(s):
        attrs = ' '.join(a + '=' + v for a, v in KEEP_ATTR.findall(m.group(3)))
        out.append(m.group(1) + m.group(2).lower() + (' ' + attrs if attrs else ''))
    return out


def text_of(h):
    h = PROTECT.sub(' ', h)
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', h).strip()


def blocks(s):
    body = s.split('<body', 1)[-1]
    return [(m.group(1).lower(), text_of(m.group(2))) for m in BLOCK.finditer(body)]


def check(path):
    old = subprocess.run(['git', 'show', 'HEAD:' + path], capture_output=True).stdout.decode('utf-8')
    new = open(path, encoding='utf-8').read()
    ok = True
    so, sn = skeleton(old), skeleton(new)
    if so != sn:
        ok = False
        for i, (a, b) in enumerate(zip(so, sn)):
            if a != b:
                print('  SKELETON differs at tag %d: %r -> %r' % (i, a, b))
                break
        if len(so) != len(sn):
            print('  SKELETON length %d -> %d' % (len(so), len(sn)))
    po, pn = [m.group(0) for m in PROTECT.finditer(old)], [m.group(0) for m in PROTECT.finditer(new)]
    if po != pn:
        ok = False
        bad = [i for i, (a, b) in enumerate(zip(po, pn)) if a != b]
        print('  PROTECTED blocks changed: count %d -> %d, first diff #%s' % (len(po), len(pn), bad[:3]))
    bo, bn = blocks(old), blocks(new)
    if len(bo) != len(bn):
        ok = False
        print('  TEXT BLOCK count %d -> %d' % (len(bo), len(bn)))
    else:
        for (ta, xa), (tb, xb) in zip(bo, bn):
            ca, cb = Counter(NUM.findall(xa)), Counter(NUM.findall(xb))
            if ca != cb:
                ok = False
                print('  NUMBERS differ in <%s>: %s | %s' % (ta, dict(ca - cb), dict(cb - ca)))
                print('     old: %s' % xa[:160])
                print('     new: %s' % xb[:160])
    for pat in ('{{', '{%'):
        if new.count(pat) > old.count(pat):
            ok = False
            print('  FORBIDDEN pattern added: %s' % pat)
    if len(EMOJI.findall(new)) > len(EMOJI.findall(old)):
        ok = False
        print('  FORBIDDEN :word: pattern added: %s' % (set(EMOJI.findall(new)) - set(EMOJI.findall(old))))
    wo = sum(len(x.split()) for _, x in bo)
    wn = sum(len(x.split()) for _, x in bn)
    changed = sum(1 for a, b in zip(bo, bn) if a[1] != b[1])
    print('%s %s  prose words %d -> %d (%.2f), blocks changed %d/%d' % ('OK ' if ok else 'FAIL', path, wo, wn, wn / max(wo, 1), changed, len(bo)))
    return ok


if __name__ == '__main__':
    results = [check(p) for p in sys.argv[1:]]
    sys.exit(0 if all(results) else 1)
