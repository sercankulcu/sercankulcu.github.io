# -*- coding: utf-8 -*-
"""Yapay Zeka ve Veri Dersleri Rehberi: ders notlari.

Her ders icin not icerigi tools/ai_courses/notlar/KOD.py (Turkce) ve notlar_en/KOD.py (Ingilizce)
dosyasindaki NOT sozlugunden gelir; tarihce, kavramlar, iliskiler, uygulamalar gibi ortak parcalar
sunumlarin kaynagindan (icerik/, dersler.py, profiller.py) alinir, boylece not ile sunum tutarli kalir.

Kullanim:  python tools/ai_courses/make_notes.py [KOD ...]

NOT sozlugu:
  excerpt   : sayfa ozeti (tek cumle)
  lead      : basliktaki giris paragrafi
  ciktilar  : [(baslik, metin)] ogrenme ciktilari
  giris     : [blok] "Ders hangi soruyu sorar?" kesiminin govdesi (tanimdan sonra)
  cekirdek  : [dict(baslik=..., govde=[blok])] dersin 2-3 cekirdek kavrami, cozumlu ornekle
  ozet      : [madde]
  sorular   : [(soru, cevap)] Kendini Dene
  ileri     : [madde] ileri okuma (istege bagli)
Bolum 1 ve 40 icin notlar/ACILIS.py ve notlar/KAPANIS.py: excerpt, lead, ciktilar, bolumler=[dict(baslik, govde)],
ozet, sorular, ileri (ders profili ve iliski tablolari kullanilmaz).
Blok: duz metin -> paragraf; ('h3', baslik); ('tanim', ad, html); ('ornek', baslik, html);
      ('hata', html); ('tablo', [basliklar], [[hucre]]); ('html', ham html)
"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_decks as M  # noqa: E402
import dersler as D  # noqa: E402

T = lambda tr, en: M.T(tr, en)  # noqa: E731


def not_yukle(kod):
    kl = 'notlar_en' if M.EN else 'notlar'
    p = os.path.join(HERE, kl, kod + '.py')
    if not os.path.exists(p):
        return None
    spec = importlib.util.spec_from_file_location(kl + '_' + kod, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.NOT


def not_klasor():
    return T('notlar', 'notes')


def not_dosya(deck_f):
    return deck_f[:-5] + T('_Ders_Notu.html', '_Lecture_Notes.html')


def slug(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = ''.join({'ç': 'c', 'Ç': 'c', 'ğ': 'g', 'Ğ': 'g', 'ı': 'i', 'İ': 'i', 'ö': 'o', 'Ö': 'o', 'ş': 's', 'Ş': 's',
                 'ü': 'u', 'Ü': 'u'}.get(c, c) for c in t)
    import unicodedata
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


BLOK = re.compile(r'<(p|ul|ol|div|table|figure|blockquote|h[1-6]|dl|pre)[\s>]')


class Yazici:
    def __init__(self, no):
        self.no = no
        self.k = 0
        self.m = 0
        self.toc = []
        self.out = []
        self.sayac = {'tanim': 0, 'ornek': 0, 'sekil': 0}

    def h2(self, baslik):
        self.k += 1
        self.m = 0
        i = 's%d' % self.k
        self.toc.append([i, '%d.%d' % (self.no, self.k), baslik, []])
        self.out.append('<h2 class="nt-pb" id="%s"><span class="nt-num">%d.%d</span>%s</h2>\n' % (i, self.no, self.k, baslik))

    def h3(self, baslik):
        self.m += 1
        i = 's%d-%d' % (self.k, self.m)
        num = '%d.%d.%d' % (self.no, self.k, self.m)
        self.toc[-1][3].append((i, num, baslik))
        self.out.append('<h3 id="%s"><span class="nt-num">%s</span>%s</h3>\n' % (i, num, baslik))

    def p(self, s):
        self.out.append(s + '\n' if BLOK.match(s.lstrip()) else '<p>%s</p>\n' % s)

    def blok(self, b):
        if isinstance(b, str):
            return self.p(b)
        tur = b[0]
        if tur == 'h3':
            self.h3(b[1])
        elif tur == 'tanim':
            self.sayac['tanim'] += 1
            self.out.append('<div class="nt-box nt-box--tanim">\n  <span class="nt-box__title">%s %d.%d (%s)</span>\n  %s\n</div>\n'
                            % (T('Tanım', 'Definition'), self.no, self.sayac['tanim'], b[1], self._p(b[2])))
        elif tur == 'ornek':
            self.sayac['ornek'] += 1
            self.out.append('<div class="nt-box nt-box--ornek">\n  <span class="nt-box__title">%s %d.%d: %s</span>\n  %s\n</div>\n'
                            % (T('Örnek', 'Example'), self.no, self.sayac['ornek'], b[1], self._p(b[2])))
        elif tur == 'hata':
            self.out.append('<div class="nt-box nt-box--hata">\n  <span class="nt-box__title">%s</span>\n  %s\n</div>\n'
                            % (T('Sık yapılan hata', 'Common mistake'), self._p(b[1])))
        elif tur == 'tablo':
            self.tablo(b[1], b[2])
        elif tur == 'sekil':
            self.sekil(b[1], b[2])
        elif tur == 'html':
            self.out.append(b[1] + '\n')
        else:
            raise SystemExit('bilinmeyen blok: %r' % (b,))

    @staticmethod
    def _p(s):
        return s if BLOK.match(s.lstrip()) else '<p>%s</p>' % s

    def tablo(self, bas, satirlar, cls=''):
        h = ''.join(('<th>%s</th>' % x) if x.strip() else '<td></td>' for x in bas)
        r = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in s) for s in satirlar)
        self.out.append('<div class="nt-tablewrap">\n<table class="nt-table%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>\n</div>\n'
                        % (cls, h, r))

    def sekil(self, svg, alt):
        self.sayac['sekil'] += 1
        self.out.append('<figure class="nt-fig" style="--w:720px">\n%s\n<figcaption>%s %d.%d: %s</figcaption>\n</figure>\n'
                        % (svg, T('Şekil', 'Figure'), self.no, self.sayac['sekil'], alt))


def ders_notu(kod, C, N):
    d = D.KOD[kod]
    no, adi = d[1], M.ad(kod)
    deck_f = M.dosya(kod)
    deck = '../%s/%s' % (T('sunumlar', 'slides'), deck_f)
    W = Yazici(no)

    # 1 soru
    W.h2(T('Ders hangi soruyu sorar?', 'What question does the course ask?'))
    W.out.append('<blockquote><p><strong>%s</strong></p></blockquote>\n' % M.soru(kod))
    W.p(C['tanim'])
    for b in N.get('giris', []):
        W.blok(b)
    W.h3(T('Bir bakışta', 'At a glance'))
    W.tablo([T('Ölçüt', 'Criterion'), adi], [[et, M.profil(kod)[1][al]] for al, et in M.alanlar()])

    # 2 tarihce
    W.h2(T('Kısa tarihçe', 'A short history'))
    W.tablo([T('Yıl', 'Year'), T('Gelişme', 'Milestone')], [[y, t] for y, t in C['tarihce']])
    for b in N.get('tarihce', []):
        W.blok(b)

    # 3 kavramlar
    W.h2(T('Temel kavramlar', 'Core concepts'))
    W.p(T('Dersin geri kalanı aşağıdaki kavramların üzerine kurulur. Sonraki kesimler bunların en önemlilerini örnekle açar.',
          'The rest of the course is built on the concepts below. The following sections work through the most important ones with examples.'))
    W.tablo([T('Kavram', 'Concept'), T('Anlamı', 'Meaning')], [['<strong>%s</strong>' % b, t] for b, t in C['kavramlar']])

    # 4.. cekirdek
    for c in N['cekirdek']:
        W.h2(c['baslik'])
        for b in c['govde']:
            W.blok(b)

    # ders nasil islenir
    W.h2(T('Ders nasıl işlenir?', 'How is the course taught?'))
    W.h3(T('Tipik iş akışı', 'A typical workflow'))
    W.sekil(M.svg_akis(C['akis']), T('%s projesinde tipik iş akışı', 'A typical workflow in %s') % adi)
    W.p(re.sub(r'^<b>[^<]*</b>\s*', '', C['akis_ornek']))
    if C.get('islenenler'):
        W.h3(T('Dönem boyunca işlenen konular', 'Topics over the semester'))
        W.out.append('<ol>\n%s</ol>\n' % ''.join('  <li>%s</li>\n' % x for x in C['islenenler']))
        W.p(T('Bu, tipik bir dönemin akışıdır; sıra ve kapsam üniversiteden üniversiteye değişir.',
              'This is a typical semester; the order and coverage vary between universities.'))
        W.h3(T('Kazandırdığı beceriler', 'Skills you will gain'))
        W.out.append('<ul class="nt-concepts">\n%s</ul>\n' % ''.join('  <li>%s</li>\n' % x for x in C['beceriler']))
    if C.get('demo'):
        W.h3(T('Kendin dene', 'Try it yourself'))
        dn = T('Dene', 'Try It') + ': ' + C['demo']['baslik']
        W.p(T('Sunumdaki <a href="%s#%s">%s</a> slaytında bu dersin tipik bir problemini kendin çözebilirsin: %s',
              'The <a href="%s#%s">%s</a> slide in the presentation lets you solve a typical problem of this course yourself: %s')
            % (deck, slug(dn), dn, re.sub(r'<[^>]+>', '', C['demo']['problem'])))

    # konum
    W.h2(T('Bu derse hazır mısın?', 'Are you ready for this course?'))
    W.h3(T('Ön koşullar', 'Prerequisites'))
    rows = []
    for r in M.iliski_listesi(kod):
        k, t = r[0], r[1]
        if t in ('temel', 'alt', 'uygulama') and any(a == kod and b == k for a, tt, b, _ in D.ILISKILER if tt == t):
            rows.append([M.link(k), r[3]])
    for ad_, neden, url in C.get('onkosul_ek', []):
        rows.append([('<a href="%s">%s</a>' % (url, ad_)) if url else ad_, neden])
    W.tablo([T('Ders', 'Course'), T('Neden gerekir', 'Why it is needed')], rows)
    if C.get('hazirlik'):
        W.h3(T('Kendine sor', 'Ask yourself'))
        W.p(T('"Hayır" dediğin her soru için sağdaki sütun nereden başlayacağını gösterir. Çoğuna "evet" diyebiliyorsan derse hazırsın.',
              'For every "no", the right-hand column shows where to start. If you can say "yes" to most of them, you are ready.'))
        W.tablo([T('Soru', 'Question'), T('Hayırsa önce', 'If not, start with')],
                [[q, re.sub(r'@([A-Z]+)', lambda m: M.link(m.group(1)), h)] for q, h in C['hazirlik']])

    W.h2(T('Komşu dersler', 'Neighboring courses'))
    W.sekil(M.svg_komsular(kod) + M.legend(), T('%s dersinin komşuları ve ilişki türleri', 'Neighbors of %s and the kind of relation') % adi)
    W.h3(T('Örtüştüğü dersler', 'Where it overlaps'))
    W.tablo([T('İlişki', 'Relation'), T('Ders', 'Course'), T('Ortak konu', 'Shared ground')],
            [[M.tur_ad(r[1]), r[2], r[3]] for r in M.iliski_listesi(kod)])
    W.h3(T('Ayrıştığı noktalar', 'Where it differs'))
    W.out.append('<ul>\n%s</ul>\n' % ''.join('  <li><strong>%s:</strong> %s</li>\n' % (M.link(k), s) for k, s in C['ayrisma']))

    # uygulama
    W.h2(T('Uygulamada', 'In practice'))
    W.h3(T('Uygulama alanları', 'Applications'))
    W.tablo([T('Alan', 'Area'), T('Ne yapılır?', 'What is done')], [[b, t] for b, t in C['uygulamalar']])
    if C.get('riskler'):
        W.h3(T('Riskler ve etik', 'Risks and ethics'))
        W.tablo([T('Risk', 'Risk'), T('Açıklama', 'Explanation')], [[b, t] for b, t in C['riskler']])
        if kod != 'AYE':
            W.p(T('Bu konuların ayrıntılı tartışması %s dersindedir.', 'These issues are discussed in depth in %s.') % M.link('AYE'))
    W.h3(T('Araçlar ve örnek veriler', 'Tools and datasets'))
    W.p('<strong>%s:</strong> %s.' % (T('Araçlar', 'Tools'), ', '.join(C['araclar'])))
    W.p('<strong>%s:</strong> %s.' % (C.get('veri_baslik', T('Tanınmış veri setleri', 'Well-known datasets')), ', '.join(C['veriler'])))
    if C.get('araclar_not'):
        W.p(C['araclar_not'])

    W.h2(T('Sık karıştırılanlar', 'Common misconceptions'))
    for a, b in C['yanilgilar']:
        W.blok(('hata', '<p><em>%s</em></p><p>%s</p>' % (a, b)))

    W.h2(T('Özet', 'Summary'))
    W.out.append('<ul>\n%s</ul>\n' % ''.join('  <li>%s</li>\n' % x for x in N['ozet']))

    W.h2(T('Kendini Dene', 'Test Yourself'))
    W.out.append('<ol class="nt-quiz">\n%s</ol>\n' % ''.join(
        '  <li>\n    <p>%s</p>\n    <details><summary>%s</summary>\n      %s\n    </details>\n  </li>\n'
        % (q, T('Cevap', 'Answer'), Yazici._p(a)) for q, a in N['sorular']))

    W.h2(T('Bu dersten sonra', 'After this course'))
    W.p(C['sonra'])
    ileri = []
    for a, t, b, _ in D.ILISKILER:
        if b == kod and t in ('temel', 'alt', 'uygulama') and a not in ileri:
            ileri.append(a)
    ileri.sort(key=lambda k: D.KOD[k][1])
    if ileri:
        W.p('<strong>%s:</strong> %s.' % (T('Bu dersi temel alan ya da genişleten dersler', 'Courses that build on or extend this one'),
                                          ', '.join(M.link(k) for k in ileri)))
    W.p('<strong>%s:</strong> %s.' % (T('İlgili meslekler', 'Related careers'), ', '.join(C['meslekler'])))

    if N.get('ileri'):
        W.h2(T('İleri okuma', 'Further reading'))
        W.out.append('<ul>\n%s</ul>\n' % ''.join('  <li>%s</li>\n' % x for x in N['ileri']))
    W.h2(T('Kaynaklar', 'References'))
    W.out.append('<ol class="nt-refs">\n%s</ol>\n' % ''.join('  <li>%s</li>\n' % x for x in C['kaynaklar']))

    tr_deck, en_deck = iki_dil(kod)
    return sayfa(no, adi, N, W, deck_f, tr_deck, en_deck)


def sayfa(no, adi, N, W, deck_f, tr_deck, en_deck):
    deck = '../%s/%s' % (T('sunumlar', 'slides'), deck_f)
    pdf = 'https://sercankulcu.github.io/courses-pdfs/ai_courses/pdf/%s.pdf' % deck_f[:-5]
    title = '%s: %s' % (M.bolum(no), adi)
    links = [('<a href="%s">%s</a>' % (deck, T('Sunum', 'Slides'))), '<a href="%s">%s</a>' % (pdf, T('Sunum (PDF)', 'Slides (PDF)')),
             '<a href="%s?lang=%s">%s</a>' % (M.DERS_URL, T('tr', 'en'), T('Ders sayfası', 'Course page'))]
    toc = ''.join('    <li><a href="#%s">%s %s</a>%s</li>\n' % (
        i, n, b, ('\n      <ol>\n%s      </ol>\n    ' % ''.join('        <li><a href="#%s">%s %s</a></li>\n' % x for x in alt)) if alt else '')
        for i, n, b, alt in W.toc)
    govde = [
        '<article class="ds-notes" id="ds-notes" lang="%s">' % T('tr', 'en'),
        '<header class="nt-head">',
        '  <p class="nt-kicker">%s · %s</p>' % (M.ders_adi(), T('Ders Notu', 'Lecture Notes')),
        '  <h1>%s</h1>' % title,
        '  <p class="nt-lead">%s</p>' % N['lead'],
        '  <ul class="nt-links" aria-label="%s">\n%s\n  </ul>' % (T('İlgili bağlantılar', 'Related links'),
                                                                  '\n'.join('    <li>%s</li>' % x for x in links)),
        '</header>', '',
        '<section class="nt-goals" aria-labelledby="ciktilar">',
        '  <h2 id="ciktilar">%s</h2>' % T('Öğrenme çıktıları', 'Learning outcomes'),
        '  <dl>\n%s  </dl>' % ''.join('    <dt>%s</dt>\n    <dd>%s</dd>\n' % x for x in N['ciktilar']),
        '</section>', '',
        '<nav class="nt-toc" aria-labelledby="icindekiler">',
        '  <h2 id="icindekiler">%s</h2>' % T('İçindekiler', 'Contents'),
        '  <ol>\n%s  </ol>' % toc, '</nav>', '',
        ''.join(W.out),
        '<p class="nt-foot">%s: %s</p>' % (T('İlgili sayfalar', 'Related pages'), ' · '.join(links)),
        '</article>']
    body = '\n'.join(govde)
    body = baglantilari_duzelt(body)

    tr_url = '/files/ai_courses/notlar/' + tr_deck[:-5] + '_Ders_Notu.html'
    en_url = '/files/ai_courses/notes/' + en_deck[:-5] + '_Lecture_Notes.html'
    fm = ['---', 'layout: without-sidebar', 'title: "%s — %s"' % (title, T('Ders Notu', 'Lecture Notes')),
          'permalink: %s' % T(tr_url, en_url), 'excerpt: "%s"' % N['excerpt'].replace('"', "'"), 'lang: %s' % T('tr', 'en'),
          'hreflang:', '  tr: %s' % tr_url, '  en: %s' % en_url,
          'seo_title: "%s · %s"' % (title, T('Yapay Zekâ ve Veri Dersleri Ders Notu', 'AI and Data Courses Lecture Notes')),
          'resource: "Lecture notes"', 'course:', '  name: "%s"' % M.ders_adi(),
          '  url: "%s?lang=%s"' % (M.DERS_URL, T('tr', 'en')), '---', '']
    s = '\n'.join(fm) + '\n' + M.guard() + '\n\n<link rel="stylesheet" href="../notlar/notlar.css">\n' + CSS + '\n\n' + body + '\n\n' + YAZDIR + '\n'
    fname = not_dosya(deck_f)
    M.denetle(fname, s)
    p = os.path.join(M.FILES, not_klasor(), fname)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    return p


CSS = """<style>
.ds-notes .ai-legend { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 16px; margin-top: 6px; font-size: 13.5px; color: var(--ds-muted); }
.ds-notes .ai-legend i { display: inline-block; width: 26px; margin-right: 6px; vertical-align: middle; border-top: 3px solid; }
.ds-notes .ai-node rect { fill: var(--ds-bg); stroke: var(--ds-border); stroke-width: 1.5; }
.ds-notes .ai-node:hover rect { stroke: var(--ds-link); }
.ds-notes .ai-center rect { fill: color-mix(in srgb, var(--ds-accent) 14%, var(--ds-bg)); stroke: var(--ds-accent); stroke-width: 2; }
.ds-notes blockquote strong { font-size: 1.1em; }
</style>"""


YAZDIR = """<script>
(function () {
  /* yazdirirken Kendini Dene cevaplari acik gorunsun; sonra eski haline donsun */
  var kapali = [];
  window.addEventListener("beforeprint", function () {
    kapali = Array.prototype.filter.call(document.querySelectorAll(".ds-notes details"), function (d) { return !d.open; });
    kapali.forEach(function (d) { d.open = true; });
  });
  window.addEventListener("afterprint", function () {
    kapali.forEach(function (d) { d.open = false; });
    kapali = [];
  });
})();
</script>
<script>
(function () {
  /* tables, code blocks and figures that scroll get a tab stop, so they can be scrolled with the keyboard */
  function mark() {
    Array.prototype.forEach.call(document.querySelectorAll(".ds-notes .nt-tablewrap, .ds-notes pre, .ds-notes .nt-fig__box"), function (e) {
      if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1) { e.tabIndex = 0; }
      else if (e.getAttribute("tabindex") === "0") { e.removeAttribute("tabindex"); }
    });
  }
  window.addEventListener("load", mark);
  window.addEventListener("resize", mark);
})();
</script>"""


OZEL = {'ACILIS': (D.ACILIS, M.EN_ACILIS), 'KAPANIS': (D.KAPANIS, M.EN_KAPANIS)}


def ozel_notu(kod, N):
    """Bolum 1 (ACILIS) ve Bolum 40 (KAPANIS): ders profili yok; govde tamamen N['bolumler']'den gelir."""
    (no, ad_tr, _), (ad_en, _) = OZEL[kod]
    W = Yazici(no)
    for c in N['bolumler']:
        W.h2(c['baslik'])
        for b in c['govde']:
            W.blok(b)
    W.h2(T('Özet', 'Summary'))
    W.out.append('<ul>\n%s</ul>\n' % ''.join('  <li>%s</li>\n' % x for x in N['ozet']))
    W.h2(T('Kendini Dene', 'Test Yourself'))
    W.out.append('<ol class="nt-quiz">\n%s</ol>\n' % ''.join(
        '  <li>\n    <p>%s</p>\n    <details><summary>%s</summary>\n      %s\n    </details>\n  </li>\n'
        % (q, T('Cevap', 'Answer'), Yazici._p(a)) for q, a in N['sorular']))
    if N.get('ileri'):
        W.h2(T('İleri okuma', 'Further reading'))
        W.out.append('<ul>\n%s</ul>\n' % ''.join('  <li>%s</li>\n' % x for x in N['ileri']))
    dil = M.EN
    M.EN = False
    tr_deck = M.dosya_no(no)
    M.EN = True
    en_deck = M.dosya_no(no)
    M.EN = dil
    return sayfa(no, T(ad_tr, ad_en), N, W, M.dosya_no(no), tr_deck, en_deck)


def iki_dil(kod):
    dil = M.EN
    M.EN = False
    tr = M.dosya(kod)
    M.EN = True
    en = M.dosya(kod)
    M.EN = dil
    return tr, en


def baglantilari_duzelt(body):
    """Sunum klasorune gore yazilmis gorece baglantilar (Bolum_NN_X.html) notta komsu nota ya da sunuma gitsin."""
    kl = 'notlar_en' if M.EN else 'notlar'
    notlu = {M.dosya(k) for k in D.KOD if os.path.exists(os.path.join(HERE, kl, k + '.py'))}
    notlu |= {M.dosya_no(v[0][0]) for k, v in OZEL.items() if os.path.exists(os.path.join(HERE, kl, k + '.py'))}

    def f(m):
        h = m.group(1)
        if h in notlu:
            return 'href="%s"' % not_dosya(h)
        return 'href="../%s/%s"' % (T('sunumlar', 'slides'), h)
    return re.sub(r'href="((?:Bolum|Chapter)_\d\d_[^"/#]*\.html)"', f, body)


def main():
    istek = sys.argv[1:]
    for dil in (False, True):
        M.EN = dil
        os.makedirs(os.path.join(M.FILES, not_klasor()), exist_ok=True)
        for kod in ('ACILIS', 'KAPANIS'):
            if (not istek or kod in istek) and not_yukle(kod) is not None:
                print(ozel_notu(kod, not_yukle(kod)))
        for d in D.DERSLER:
            kod = d[0]
            if istek and kod not in istek:
                continue
            N = not_yukle(kod)
            if N is None:
                continue
            C = M.icerik_yukle(kod)
            print(ders_notu(kod, C, N))
    M.EN = False


if __name__ == '__main__':
    main()
