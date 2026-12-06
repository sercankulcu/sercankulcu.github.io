"""Sunumdaki her slaytin metnini ve adimlarini duz metne dok (anlatim yazarlari icin)."""
import html
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
secs = re.split(r'(?=<section[^>]*data-title)', t)[1:]


def clean(s):
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<(br|/p|/li|/h\d|/pre|/div|/tr)[^>]*>', '\n', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = html.unescape(s)
    s = re.sub(r'[ \t]+', ' ', s)
    return re.sub(r'\n\s*\n+', '\n', s).strip()


out = []
for i, s in enumerate(secs, 1):
    s = s.split('</section>')[0]
    title = re.search(r'data-title="([^"]*)"', s).group(1)
    sets = s.count('class="ds-deck__steps"') + s.count('class="ds-deck__steps ')
    out.append('=' * 70 + '\nSLAYT %d: %s   (adim kumesi: %d)\n' % (i, html.unescape(title), sets))
    m = re.search(r'<div class="ds-deck__steps[\s"]', s)
    if not m:
        out.append(clean(s))
        continue
    out.append('[ADIMLARDAN ONCEKI ORTAK METIN]\n' + clean(s[:m.start()]))
    body = s[m.start():]
    steps = re.split(r'(?=<div class="ds-deck__step"[ >])', body)[1:]
    for k, st in enumerate(steps, 1):
        attrs = dict(re.findall(r'data-(line|vars|stack|out)="([^"]*)"', st.split('>')[0]))
        out.append('--- Adim %d  %s\n%s' % (k, html.unescape(str(attrs)) if attrs else '', clean('<div' + st[4:])))
open(dst, 'w', encoding='utf-8').write('\n'.join(out))
print(len(secs), 'slayt')
