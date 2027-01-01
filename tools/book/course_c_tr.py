# -*- coding: utf-8 -*-
"""C ile Programlama kitabi: 56 haftalik Turkce not -> 4 kisim, 56 bolum.

Ingilizce kitabin (course_c.py) donusturmesini kullanir; farklar: Turkce notlar (files/c/Hafta_NN_*.html),
Turkce etiketler, "hafta" -> "bolum" cevirisi, ekler On_Bilgiler, Onemli_Isimler ve Turkce terim sozlugu
(tools/c_tr/terimler.json). Ust bilgi Turkce harf icerdigi icin TTF yazi tipiyle basilir.
"""
import glob, html, io, json, os, re, sys

from common import SITE, strip_tags
import links
from hyphenate_tr import hyphenate_html
import course_c as EN
import notes_book

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'c_tr'))
from haftalar import HAFTALAR, DUZEYLER  # noqa: E402

TITLE = 'C ile Programlama'
FULL_TITLE = 'C ile Programlama: Yordamsal Düşünce ve Uygulama'
LANG = 'tr'
OUTPUT = 'c/C-ile-Programlama.pdf'
CSS_FILES = EN.CSS_FILES
FONT = notes_book.FONT
BODY_PT = EN.BODY_PT
META = {'/Author': 'Sercan Külcü',
        '/Subject': 'C programlama dilinin elli altı bölümlük eksiksiz dersi',
        '/Keywords': 'C, programlama, sistem programlama, gömülü, ders kitabı'}
LABELS = {'chapter': 'Bölüm', 'chapters': 'Bölüm', 'part': 'Kısım', 'appendices': 'Ekler',
          'title_page': 'Kapak', 'preface': 'Önsöz', 'contents': 'İçindekiler'}
TOC_SECTIONS = False
BOOKMARK_SECTIONS = False
part_number = EN.part_number
date_text = notes_book.date_text

PARTS = [(a, b, ad, alt) for a, b, ad, alt in DUZEYLER]

# "hafta" -> "bolum": Turkce ekleriyle birlikte (sozcuk siniri; kod ve adresler etkilenmez)
EKLER = ['', 'lar', 'ları', 'larda', 'lardan', 'lara', 'ların', 'nın', 'da', 'dan', 'ya', 'yı', 'ki', 'daki', 'dır',
         'sı', 'sında', 'sından', 'sına', 'sının', 'lık', 'lık', 'larının', 'larında']
KARSI = {'': '', 'lar': 'ler', 'ları': 'leri', 'larda': 'lerde', 'lardan': 'lerden', 'lara': 'lere', 'ların': 'lerin',
         'nın': 'ün', 'da': 'de', 'dan': 'den', 'ya': 'e', 'yı': 'ü', 'ki': 'deki', 'daki': 'deki', 'dır': 'dür',
         'sı': 'ü', 'sında': 'ünde', 'sından': 'ünden', 'sına': 'üne', 'sının': 'ünün', 'lık': 'lük',
         'larının': 'lerinin', 'larında': 'lerinde'}
HAFTA_RE = re.compile(r'\b([Hh])afta(%s)\b' % '|'.join(sorted(set(EKLER), key=len, reverse=True)))


def hafta_bolum(t):
    def f(m):
        return ('B' if m.group(1) == 'H' else 'b') + 'ölüm' + KARSI[m.group(2)]
    # yalniz metin: etiketlerin icine (href, id) dokunma
    return re.sub(r'>([^<]+)<', lambda m: '>' + HAFTA_RE.sub(f, m.group(1)) + '<', t)


def part_of(n):
    for a, b, ad, _ in DUZEYLER:
        if a <= n <= b:
            return ad


def _read(n):
    f = glob.glob(os.path.join(SITE, 'files', 'c', 'Hafta_%02d_*' % n))[0]
    body = io.open(f, encoding='utf-8').read().split('\n---', 2)[-1]
    body = EN.DS_GUARD_RE.sub('', body)
    return body, HAFTALAR[n][0]


def _transform(body, n, title):
    b = EN._transform(body, n, title)
    b = b.replace('<strong>Code for this chapter:</strong>', '<strong>Bu bölümün kodu:</strong>')
    b = b.replace('<p class="bk-part">%s &middot; Chapter %d</p>' % (EN.part_of(n), n),
                  '<p class="bk-part">%s &middot; Bölüm %d</p>' % (part_of(n), n))
    return hafta_bolum(b)


FRONT = '''
<section class="bk-title">
  <p class="bk-kicker">Ders kitabı</p>
  <h1>C ile Programlama</h1>
  <p class="bk-sub">Yordamsal Düşünce ve Uygulama</p>
  <p class="bk-author">Sercan K&uuml;lc&uuml;</p>
  <p class="bk-aff">Giresun Üniversitesi &middot; Bilgisayar Mühendisliği Bölümü</p>
</section>

<section class="bk-colophon">
  <p>C ile Programlama</p>
  <p>Sercan K&uuml;lc&uuml;<br>Giresun Üniversitesi, Bilgisayar Mühendisliği Bölümü<br>Giresun, Türkiye</p>
  <p>Bu kitap, şu adreste yayımlanan ders notlarının basılı hâlidir:<br>
     <span class="u">sercankulcu.github.io/teaching/programming-with-c/</span></p>
  <p>Kitaptaki programlar <span class="u">github.com/sercankulcu/programming-with-c</span> deposunda yer alır.</p>
  <p>&copy; Sercan K&uuml;lc&uuml;. Tüm hakları saklıdır.</p>
  <p class="bk-ver">Notların __DATE__ tarihli hâlinden üretilmiştir.</p>
</section>

<section class="bk-preface">
  <h1>Önsöz</h1>
  <p>C; sistem programlama, gömülü yazılım, işletim sistemleri ve derleyiciler gibi alanlarda yaygın
  olarak kullanılan, genel amaçlı bir programlama dilidir. Bu kitap, daha önce programlama deneyimi
  olmayan bir okurun C ile kendi başına program geliştirebilecek düzeye gelmesini amaçlar. Kitap,
  Giresun Üniversitesi Bilgisayar Mühendisliği Bölümü'nde verilen C ile Programlama dersinin
  notlarından oluşur ve elli altı bölümü dersteki sırayla izler.</p>

  <p>Kitap dört kısımdır. <strong>Temel</strong> kısımda dilin temel yapıları, ilk komut satırı
  programları, işaretçiler ve dizgiler anlatılır. <strong>Orta</strong> kısım bellek yönetimini, yapıları,
  dosyaları, hata yönetimini ve modüler tasarımı ele alır. <strong>İleri</strong> kısımda kütüphaneler ve
  derleme araçları, veri yapıları, başarım, tanımsız davranış, taşınabilirlik, sistem arayüzleri, ağ
  programlama ve eşzamanlılık işlenir. <strong>Profesyonel</strong> kısım ise var olan bir kod tabanında
  çalışmayı, kod incelemesini, kütüphane dağıtımını, başka dillerle birlikte çalışmayı, ölçeklenebilir
  G/Ç'yi, güvenlik testini, gömülü sistem programlamayı ve uzun süreli bakımı konu alır.</p>

  <p>Her bölüm, yalnızca önceki bölümlerde anlatılan konulara dayanır ve adım adım geliştirilen bir
  çözümlü örnek üzerine kuruludur. Örnekler birbirini izler: 19. bölümde yazılan büyüyebilen dizi
  28. bölümde bir modüle, 29. bölümde bir kütüphaneye ve 45. bölümde kurulabilir bir pakete dönüşür;
  46. bölümde de başka bir dilden çağrılır. 40. bölümdeki soket sunucusu 47. bölümde bir olay
  döngüsüne taşınır. Gömülü sistem bölümlerindeki örnekler QEMU üzerinde çalışan bir ARM Cortex-M
  sistemi için yazılmıştır; bu sayede donanım gerekmeden derlenip çalıştırılabilir.</p>

  <p>Her bölüm, cevaplarıyla birlikte kısa bir soru dizisiyle sona erer. Bu sorular, bölümdeki
  konuların anlaşılıp anlaşılmadığını sınamaya yardımcı olur.</p>

  <p>Kitaptaki programlar, derse eşlik eden <span class="u">github.com/sercankulcu/programming-with-c</span>
  deposunda her bölüm için ayrı bir klasörde yer alır. Programlar her değişiklikte Linux, macOS ve
  Windows üzerinde derlenerek sınanır. Bazı listeler, sık yapılan bir hatayı göstermek amacıyla bilerek
  hatalı yazılmıştır; metin bu durumu her seferinde belirtir. Program kodları, depoyla aynı kalması için
  İngilizcedir. Kitabın sonundaki terim sözlüğü, her İngilizce terim için notlarda kullanılan Türkçe
  karşılığı ve kısa tanımını verir.</p>

  <p class="bk-sig">Sercan K&uuml;lc&uuml;<br>Giresun</p>
</section>

<section class="bk-toc">
  <h1>İçindekiler</h1>
  <ul>__TOC__</ul>
</section>
'''


def _sozluk(uid, label):
    rows = json.load(io.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                          'c_tr', 'terimler.json'), encoding='utf-8'))
    rows.sort(key=lambda r: (r['term'].lstrip('#_-.').lower(), r['week']))
    out, cur = [], None
    for r in rows:
        k = r['term'].lstrip('#_-.')[:1].upper()
        k = k if k.isalpha() else '#'
        if k != cur:
            out.append('<h3 class="bk-gl-l">%s</h3>' % k)
            cur = k
        tr = '' if r['tr'] == r['term'] else ' &rarr; %s' % html.escape(r['tr'])
        out.append('<p class="bk-gl"><strong lang="en">%s</strong>%s <span class="bk-gl-ch">%d</span><br>%s</p>'
                   % (html.escape(r['term']), tr, r['week'], html.escape(r['tr_def'])))
    style = ('<style>.bk-gl{margin:0 0 .45em;break-inside:avoid;font-size:.92em;line-height:1.35}'
             '.bk-gl-ch{color:#777;font-size:.85em}.bk-gl-l{margin:.9em 0 .3em;font-size:1.05em}'
             '.bk-gl-cols{column-count:2;column-gap:1.6em}</style>')
    lead = ('<p>Bölümlerin tanıttığı İngilizce terimler, notlarda kullanılan Türkçe karşılıkları ve tek cümlelik '
            'tanımları. Terimden sonraki sayı, terimin anlatıldığı bölümdür. Aranabilir hâli '
            '<span class="u">sercankulcu.github.io/files/c/Sozluk.html</span> adresindedir.</p>')
    page = ('<section class="bk-chapter bk-extra" id="%s">\n<p class="bk-part">%s</p>\n<h1>Terim Sözlüğü</h1>\n'
            '%s%s<div class="bk-gl-cols">%s</div>\n</section>' % (uid, label, style, lead, '\n'.join(out)))
    return {'id': uid, 'label': label, 'title': 'Terim Sözlüğü', 'header': 'Terim Sözlüğü', 'html': page}


def load():
    chapters = []
    for n in range(1, 57):
        body, title = _read(n)
        chapters.append({'id': 'ch%d' % n, 'num': n, 'title': title, 'header': title,
                         'html': _transform(body, n, title), 'sections': []})
    parts = [{'id': 'part%d' % (k + 1), 'num': k + 1, 'name': name, 'sub': sub, 'chapters': list(range(a, b + 1))}
             for k, (a, b, name, sub) in enumerate(PARTS)]
    apps = [EN._appendix('On_Bilgiler.html', 'app-prereq', 'Ek A'),
            EN._appendix('Onemli_Isimler.html', 'app-people', 'Ek B'),
            _sozluk('app-dict', 'Ek C')]
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    rows = json.load(io.open(os.path.join(here, 'c_tr', 'terimler.json'), encoding='utf-8'))
    pages = {n: 'https://sercankulcu.github.io/files/c/' + os.path.basename(
        glob.glob(os.path.join(SITE, 'files', 'c', 'Hafta_%02d_*' % n))[0]) for n in range(1, 57)}
    apps.append(links.finish_plain(chapters, apps, [(r['week'], r['tr'], r['term']) for r in rows], LANG, pages,
                                   'github.com/sercankulcu/programming-with-c',
                                   'Dizin', 'Terimlerin tanımlandığı ya da ayrıntılı anlatıldığı sayfalar.', hy=hyphenate_html))
    return {'front': FRONT, 'parts': parts, 'chapters': chapters,
            'appendices': apps,
            'tail': ''}
