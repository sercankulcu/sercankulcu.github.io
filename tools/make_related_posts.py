# -*- coding: utf-8 -*-
"""Blog yazilari ve Thoughts denemeleri icin "Ilgili yazilar" verisi.

    python tools/make_related_posts.py

_posts/ ve _thoughts/ altindaki her sayfa icin icerige gore en yakin N sayfayi bulur ve
_data/related_posts.json dosyasina yazar: { "/sayfa/url/": [["/ilgili/url/", "Baslik", "2026-11-15"], ...] }.
_layouts/single.html bu veriyi sayfanin altinda "Ilgili yazilar" kutusu olarak basar.
Benzerlik: etiketler (agirlikli), baslik, ozet ve govde sozcuklerinden TF-IDF + kosinus.
Ayrica elle duzenlenen _data/post_course_links.json'dan (yazi -> ders bolumu) ters listeyi
_data/course_posts.json olarak yazar: ders sayfasi -> o derse baglanan yazilar.
Yeni yazi ya da deneme eklendiginde bu betigi yeniden calistirin.
"""
import collections
import io
import json
import math
import os
import re

import yaml

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = 4
ESIK = 0.06          # bunun altindaki benzerlikler gosterilmez
AGIRLIK = {'tag': 4.0, 'title': 3.0, 'excerpt': 2.0, 'body': 1.0}

STOP = set("""a an the and or but if then else of to in on at by for with from as is are was were be been being
it its this that these those there here we you he she they i me my our your their his her them us do does did
not no nor so than too very can could would should will shall may might must just also only into over under
about after before again more most some such what which who whom why how when where all any both each few other
same own up down out off once while during until because through between against among per via one two three
new first last like even much many get got make made use used using yet still ever every what's it's don't
""".split())


def kelimeler(metin):
    metin = re.sub(r'<[^>]+>|\{[%{].*?[%}]\}|\(http[^)]*\)|`[^`]*`', ' ', metin)
    return [w for w in re.findall(r"[a-zçğıöşü][a-zçğıöşü0-9'-]+", metin.lower())
            if len(w) > 2 and w not in STOP and not w.isdigit()]


def oku(klasor, tur):
    sayfalar = []
    for ad in sorted(os.listdir(os.path.join(KOK, klasor))):
        if not ad.endswith(('.md', '.html')):
            continue
        ham = io.open(os.path.join(KOK, klasor, ad), encoding='utf-8').read()
        m = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)$', ham, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        if fm.get('published') is False:
            continue
        govde = m.group(2)
        kok = os.path.splitext(ad)[0]
        if fm.get('permalink'):
            url = fm['permalink']
        elif tur == 'posts':
            y, a, _, slug = kok.split('-', 3)
            url = '/posts/%s/%s/%s/' % (y, a, slug)
        else:
            url = '/%s/%s/' % (tur, kok)
        tarih = str(fm.get('date') or kok[:10])[:10]
        sayfalar.append({
            'url': url, 'title': str(fm.get('title', kok)), 'date': tarih,
            'tag': [str(t).lower() for t in (fm.get('tags') or [])],
            'title_w': kelimeler(str(fm.get('title', ''))),
            'excerpt_w': kelimeler(str(fm.get('excerpt') or fm.get('description') or '')),
            'body_w': kelimeler(govde),
        })
    return sayfalar


def vektorler(sayfalar):
    terimler = []
    for s in sayfalar:
        c = collections.Counter()
        for t in s['tag']:
            c['#' + t] += AGIRLIK['tag']
        for w in s['title_w']:
            c[w] += AGIRLIK['title']
        for w in s['excerpt_w']:
            c[w] += AGIRLIK['excerpt']
        for w, k in collections.Counter(s['body_w']).items():
            c[w] += AGIRLIK['body'] * (1 + math.log(k))
        terimler.append(c)
    df = collections.Counter()
    for c in terimler:
        df.update(c.keys())
    n = len(terimler)
    vek = []
    for c in terimler:
        v = {t: x * math.log((1 + n) / (1 + df[t])) for t, x in c.items() if df[t] > 1}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        vek.append({t: x / norm for t, x in v.items()})
    return vek


def main():
    sayfalar = oku('_posts', 'posts') + oku('_thoughts', 'thoughts')
    vek = vektorler(sayfalar)
    ters = collections.defaultdict(list)
    for i, v in enumerate(vek):
        for t, x in v.items():
            ters[t].append((i, x))
    sonuc = {}
    for i, v in enumerate(vek):
        puan = collections.Counter()
        for t, x in v.items():
            for j, y in ters[t]:
                if j != i:
                    puan[j] += x * y
        secim = [(j, p) for j, p in puan.most_common(N) if p >= ESIK]
        if secim:
            sonuc[sayfalar[i]['url']] = [[sayfalar[j]['url'], sayfalar[j]['title'], sayfalar[j]['date']] for j, _ in secim]
    yol = os.path.join(KOK, '_data', 'related_posts.json')
    with io.open(yol, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(sonuc, f, ensure_ascii=False, indent=0, sort_keys=True)
        f.write('\n')
    print('%d sayfa, %d sayfaya ilgili yazi yazildi -> %s' % (len(sayfalar), len(sonuc), os.path.relpath(yol, KOK)))

    # ders sayfalari icin ters liste
    bag = os.path.join(KOK, '_data', 'post_course_links.json')
    if os.path.exists(bag):
        bilgi = {s['url']: s for s in sayfalar}
        ters_ders = collections.defaultdict(list)
        for url, linkler in json.load(io.open(bag, encoding='utf-8')).items():
            if url not in bilgi:
                print('  uyari: post_course_links.json icinde bilinmeyen yazi', url)
                continue
            for ders in sorted(set(l[2] for l in linkler)):
                ters_ders[ders].append([url, bilgi[url]['title'], bilgi[url]['date']])
        for ders in ters_ders:
            ters_ders[ders].sort(key=lambda x: x[2], reverse=True)
        yol2 = os.path.join(KOK, '_data', 'course_posts.json')
        with io.open(yol2, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(ters_ders, f, ensure_ascii=False, indent=0, sort_keys=True)
            f.write('\n')
        print('%d ders sayfasina yazi listesi yazildi -> %s' % (len(ters_ders), os.path.relpath(yol2, KOK)))


if __name__ == '__main__':
    main()
