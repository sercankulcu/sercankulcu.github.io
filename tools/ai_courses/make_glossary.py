# -*- coding: utf-8 -*-
"""Yapay Zeka ve Veri Dersleri Rehberi: terim sozlugu sayfalari.

Her dersin sunumundaki "Temel Kavramlar" tablosu (icerik/KOD.py ve icerik_en/KOD.py, ayni sirada)
sozlugun kaynagidir. Iki sayfa yazilir; sayfa duzeni, stili ve arama betigi Isletim Sistemleri
sozlugunden (files/os/Sozluk.html, Dictionary.html) alinir:

  files/ai_courses/Sozluk.html      Ingilizce terim -> Turkce karsilik + Turkce tanim (Turkce kitabin Ek A'si)
  files/ai_courses/Dictionary.html  Ingilizce terim -> Ingilizce tanim (Ingilizce kitabin Appendix A'si)

Kullanim:  python tools/ai_courses/make_glossary.py
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_decks as M  # noqa: E402
import dersler as D  # noqa: E402

# ilk sozcugu ozel ad olan terimler buyuk harfle kalir
OZEL = {"amdahl's", 'amdahl', 'nosql', "bayes'", 'bayesian', 'bayes', 'markov', 'nash', 'pareto', 'fourier', 'huffman', 'shannon',
        'hounsfield', 'kalman', 'turing', "little's", 'gauss', 'gaussian', 'mel', 'mapreduce', 'apriori',
        'monte', 'needleman-wunsch', 'kullback-leibler', 'boolean', 'shapley', 'phong', 'otsu', 'dijkstra',
        'euler', 'hebb', 'viterbi', 'lagrange', 'newton', 'hamming', 'bellman', 'q-learning', 'q-öğrenme',
        'kepler', 'sugeno', 'mamdani', 'gini', 'zipf', 'heaps', 'moore', "moore's", 'hadoop', 'spark', 'kafka', 'docker', 'kubernetes', 'cuda', 'opencl', 'tensorflow', 'pytorch', 'tinyml', 'blast', 'smith-waterman', 'chomsky', 'word2vec', 'bert', 'gpt', 'imagenet', 'mfcc', 'ndvi', 'roc', 'auc', 'iou', 'dice', 'sift', 'yolo', 'raft', 'paxos', 'nyquist', 'nyquist-shannon', 'harris', 'sobel', 'canny', 'pca', 'svd'}


def kucuk(t):
    """Terimin ilk harfini kucult (kisaltma ve ozel ad degilse)."""
    w = t.split()[0]
    if len(w) > 1 and not w[1].islower() or w.lower() in OZEL or w.lower().rstrip(',') in OZEL:
        return t
    if w[0] == 'İ':
        return 'i' + t[1:]
    if w[0] == 'I' and not M.EN:
        return 'ı' + t[1:]
    return t[0].lower() + t[1:]


def satirlar():
    out = []
    for d in D.DERSLER:
        kod, no = d[0], d[1]
        M.EN = False
        tr = M.icerik_yukle(kod)['kavramlar']
        ad_tr, dosya_tr = M.ad(kod), M.dosya(kod)
        M.EN = True
        en = M.icerik_yukle(kod)['kavramlar']
        ad_en, dosya_en = M.ad(kod), M.dosya(kod)
        M.EN = False
        assert len(tr) == len(en), kod
        for (t, td), (e, ed) in zip(tr, en):
            M.EN = True
            e2 = kucuk(e)
            M.EN = False
            out.append(dict(no=no, en=e2, tr=kucuk(t), td=td, ed=ed,
                            ad_tr=ad_tr, ad_en=ad_en,
                            not_tr='notlar/' + dosya_tr[:-5] + '_Ders_Notu.html',
                            not_en='notes/' + dosya_en[:-5] + '_Lecture_Notes.html'))
    out.sort(key=lambda r: (r['en'].lower(), r['no']))
    return out


def sayfa(sablon, en, rows):
    s = open(os.path.join(M.REPO, 'files', 'os', sablon), encoding='utf-8').read()
    fm_end = s.index('\n---', 4) + 4
    body = s[fm_end:]
    if en:
        title = 'Guide to AI and Data Courses: Dictionary of Terms'
        fm = ['---', 'layout: without-sidebar', 'title: "%s"' % title, 'permalink: /files/ai_courses/Dictionary.html',
              'excerpt: "The terms used in the Guide to AI and Data Courses, each with a short definition and the chapter '
              'that explains it."', 'lang: en', 'hreflang:', '  tr: /files/ai_courses/Sozluk.html',
              '  en: /files/ai_courses/Dictionary.html', 'resource: "Reference"', 'course:',
              '  name: "Guide to AI and Data Courses"', '  url: "/teaching/ai-courses/?lang=en"', '---']
        lead = ('The core concepts of every course in the guide, each with a short definition. The chapter column '
                'links to the lecture notes where the term is introduced. A term that two courses use with '
                'different emphasis appears once for each.')
        tbody = ''.join('      <tr data-ch="%d"><td lang="en">%s</td><td>%s</td><td><a href="%s">%d &middot; %s</a></td></tr>\n'
                        % (r['no'], r['en'], r['ed'], r['not_en'], r['no'], html.escape(r['ad_en'])) for r in rows)
        opts = [(d[1], M.EN_AD[d[0]][0]) for d in D.DERSLER]
    else:
        title = 'Yapay Zekâ ve Veri Dersleri Rehberi: Terim Sözlüğü'
        fm = ['---', 'layout: without-sidebar', 'title: "%s"' % title, 'permalink: /files/ai_courses/Sozluk.html',
              'excerpt: "Yapay Zekâ ve Veri Dersleri Rehberi\'nde geçen İngilizce terimler, kullanılan Türkçe karşılıkları, '
              'kısa tanımları ve terimin anlatıldığı bölüm."', 'lang: tr', 'hreflang:',
              '  tr: /files/ai_courses/Sozluk.html', '  en: /files/ai_courses/Dictionary.html', 'resource: "Reference"',
              'course:', '  name: "Yapay Zekâ ve Veri Dersleri Rehberi"', '  url: "/teaching/ai-courses/?lang=tr"', '---']
        lead = ('Rehberdeki her dersin temel kavramları: İngilizce terim, notlarda kullanılan Türkçe karşılığı ve kısa '
                'tanımı. Bölüm sütunu, terimin tanıtıldığı ders notuna bağlanır. İki dersin farklı vurguyla kullandığı '
                'bir terim, her ders için ayrı satırda yer alır.')
        tbody = ''.join('      <tr data-ch="%d"><td lang="en">%s</td><td>%s<span class="soz__def">%s</span></td>'
                        '<td><a href="%s">%d · %s</a></td></tr>\n'
                        % (r['no'], r['en'], r['tr'], r['td'], r['not_tr'], r['no'], html.escape(r['ad_tr'])) for r in rows)
        opts = [(d[1], d[3]) for d in D.DERSLER]
    body = re.sub(r'<h1 class="soz__title">.*?</h1>', '<h1 class="soz__title">%s</h1>' % title, body, count=1)
    body = re.sub(r'<p class="soz__lead">.*?</p>', '<p class="soz__lead">%s</p>' % lead, body, count=1, flags=re.S)
    first = re.search(r'<option value="">[^<]*</option>', body).group(0)
    sel = first + ''.join('<option value="%d">%d · %s</option>' % (n, n, html.escape(a)) for n, a in opts)
    body = re.sub(r'(<select id="soz-chapter"[^>]*>).*?(</select>)', lambda m: m.group(1) + sel + m.group(2),
                  body, count=1, flags=re.S)
    body = re.sub(r'(<tbody id="soz-body">\n).*?(    </tbody>)', lambda m: m.group(1) + tbody + m.group(2),
                  body, count=1, flags=re.S)
    s = '\n'.join(fm) + body
    M.denetle(sablon, s)
    p = os.path.join(M.FILES, 'Dictionary.html' if en else 'Sozluk.html')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    return p


def main():
    rows = satirlar()
    print(sayfa('Sozluk.html', False, rows))
    print(sayfa('Dictionary.html', True, rows))
    print(len(rows), 'terim')


if __name__ == '__main__':
    main()
