# -*- coding: utf-8 -*-
"""Python derslerinin terim sozlugu sayfalari (kitaplarin Ek A'si).

    PYTHONUTF8=1 python tools/make_py_glossary.py python       # Programming with Python
    PYTHONUTF8=1 python tools/make_py_glossary.py ds_python    # Data Structures with Python
    PYTHONUTF8=1 python tools/make_py_glossary.py alg_python   # Algorithms with Python

Kaynak: tools/<klasor>/sozluk/NN.json -> [{"en", "tr", "def_en", "tanim_tr"}]. Iki sayfa yazilir:
files/<ders>/Sozluk.html ve Dictionary.html; duzen, stil ve arama files/os sozlugunden gelir.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DERS = {  # files klasoru: (kaynak klasoru, TR ad, EN ad, permalink)
    'python': ('python_course', 'Python ile Programlama', 'Programming with Python', 'programming-with-python'),
    'ds_python': ('ds_python', 'Python ile Veri Yapıları', 'Data Structures with Python', 'data-structures-with-python'),
    'alg_python': ('alg_python', 'Python ile Algoritmalar', 'Algorithms with Python', 'algorithms-with-python'),
}
esc = lambda s: re.sub(r'`([^`]+)`', r'<code>\1</code>', html.escape(s, quote=False))


def notlar(ders, dil):
    """bolum no -> (not dosyasi, bolum adi)."""
    d = 'notlar' if dil == 'tr' else 'notes'; out = {}
    for f in sorted(os.listdir(os.path.join(REPO, 'files', ders, d))):
        m = re.match(r'(?:Bolum|Chapter)_(\d\d)_.*\.html$', f)
        if m:
            s = open(os.path.join(REPO, 'files', ders, d, f), encoding='utf-8').read()
            out[int(m[1])] = (d + '/' + f, re.sub(r'<[^>]+>', '', re.search(r'<h1>(?:Bölüm|Chapter) \d+: (.*?)</h1>', s)[1]))
    return out


def yaz(ders, dil, rows):
    kaynak, ad_tr, ad_en, sayfa = DERS[ders]; tr = dil == 'tr'; N = notlar(ders, dil); ad = ad_tr if tr else ad_en
    dosya = 'Sozluk.html' if tr else 'Dictionary.html'
    s = open(os.path.join(REPO, 'files', 'os', dosya), encoding='utf-8').read(); body = s[s.index('\n---', 4) + 4:]
    title = ad + (' Terim Sözlüğü' if tr else ': Dictionary of Terms')
    ozet = ('%s dersinin terim sözlüğü: İngilizce terimler, derste kullanılan Türkçe karşılıkları, kısa tanımları ve anlatıldıkları bölüm.' if tr else
            'The terms used in %s, each with a one-sentence definition and a link to the chapter that explains it.') % ad
    fm = ['---', 'layout: without-sidebar', 'title: "%s"' % title, 'permalink: /files/%s/%s' % (ders, dosya), 'excerpt: "%s"' % ozet, 'lang: ' + dil,
          'og_image: https://sercankulcu.github.io/images/og/%s.jpg' % sayfa, 'hreflang:', '  tr: /files/%s/Sozluk.html' % ders, '  en: /files/%s/Dictionary.html' % ders,
          'resource: "Reference"', 'course:', '  name: "%s"' % ad, '  url: "/teaching/%s/?lang=%s"' % (sayfa, dil), '---']
    lead = ('Notlarda ve sunumlarda geçen İngilizce terimler, derste kullanılan Türkçe karşılıkları ve kısa tanımları. Son sütun, terimin anlatıldığı ders notuna bağlanır.' if tr else
            'The terms used in the slides and the notes, each with a short definition. The last column links to the lecture notes that explain the term.')
    if tr:
        tb = ''.join('      <tr data-ch="%d"><td lang="en">%s</td><td>%s<span class="soz__def">%s</span></td><td><a href="%s">%d · %s</a></td></tr>\n'
                     % (n, esc(r['en']), esc(r['tr']), esc(r['tanim_tr']), N[n][0], n, N[n][1]) for n, r in rows)
    else:
        tb = ''.join('      <tr data-ch="%d"><td lang="en">%s</td><td>%s</td><td><a href="%s">%d &middot; %s</a></td></tr>\n'
                     % (n, esc(r['en']), esc(r['def_en']), N[n][0], n, N[n][1]) for n, r in rows)
    def sub(pat, new):
        nonlocal body
        body, k = re.subn(pat, new, body, count=1, flags=re.S); assert k, pat
    sub(r'<h1 class="soz__title">.*?</h1>', lambda m: '<h1 class="soz__title">%s</h1>' % title)
    sub(r'<p class="soz__lead">.*?</p>', lambda m: '<p class="soz__lead">%s</p>' % lead)
    first = re.search(r'<option value="">[^<]*</option>', body)[0]
    sub(r'(<select id="soz-chapter"[^>]*>).*?(</select>)', lambda m: m[1] + first + ''.join('<option value="%d">%d · %s</option>' % (n, n, N[n][1]) for n in sorted(N)) + m[2])
    sub(r'(<tbody id="soz-body">\n).*?(    </tbody>)', lambda m: m[1] + tb + m[2])
    sub(r'<p class="soz__foot">.*?</p>', lambda m: '<p class="soz__foot">%s: <a href="/teaching/%s/?lang=%s">%s</a> &middot; &copy; Sercan Külcü. %s</p>'
        % ('Ders sayfası' if tr else 'Course page', sayfa, dil, ad, 'Tüm hakları saklıdır.' if tr else 'All rights reserved.'))
    if not os.path.exists(os.path.join(REPO, 'files', ders, 'slides', 'deck', 'deck.css')):   # ortak deste stili Java dersinde
        body = body.replace('href="slides/deck/deck.css"', 'href="../%s/slides/deck/deck.css"' % {'ds_python': 'data_structures', 'alg_python': 'algorithms'}[ders])
    p = os.path.join(REPO, 'files', ders, dosya); open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(fm) + body); print(p)


def main(ders):
    rows, var = [], {}
    d = os.path.join(HERE, DERS[ders][0], 'sozluk')
    for f in sorted(os.listdir(d)):
        for r in json.load(open(os.path.join(d, f), encoding='utf-8')):
            k = r['en'].lower()
            if k in var: print('  yinelenen terim: %s (Bolum %s, %d)' % (r['en'], f[:2], var[k])); continue
            var[k] = int(f[:2]); rows.append((int(f[:2]), r))
    rows.sort(key=lambda x: re.sub(r'^[^a-z]+', '', x[1]['en'].lower()))
    for dil in ('tr', 'en'): yaz(ders, dil, rows)
    print(len(rows), 'terim')


if __name__ == '__main__':
    main(sys.argv[1])
