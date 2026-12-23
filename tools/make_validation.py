# -*- coding: utf-8 -*-
"""Her ders icin dogrulama raporu: files/<ders>/Dogrulama.html (TR) ve Validation.html (EN).

Sayfa iki kisimdan olusur:
  1. Uretilirken calisan otomatik denetimler: kod deposu CI durumu (GitHub API), check_site sonucu,
     TR/EN yapi esligi (not ve sunum ciftlerinde baslik/sekil/kod/tablo/slayt sayilari) ve ders
     sayfasindaki dis baglantilar.
  2. Tarihli kayitlar: daha once yapilmis denetimler (RECORDS). Bunlar yeniden calistirilmaz; yeni bir
     denetim yapildiginda RECORDS'a satir eklenir.

    python tools/make_validation.py            # butun dersler
    python tools/make_validation.py c os       # yalniz verilen dersler

Hakem degerlendirmesi, mufredat uyumu gibi yapilmamis denetimler sayfada yer almaz.
"""
import datetime
import glob
import io
import json
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
FILES = os.path.join(REPO, 'files')

# ders klasoru: (TR ad, EN ad, ders sayfasi md, kod depolari)
COURSES = {
    'agt': ('Algoritmik Oyun Kuramı', 'Algorithmic Game Theory', 'algorithmic-game-theory.md',
            ['algorithmic-game-theory-python', 'algorithmic-game-theory-python-en']),
    'data_structures': ('Veri Yapıları', 'Data Structures', 'data-structures.md',
                        ['data-structures-java', 'data-structures-java-en']),
    'java': ('Java ile Nesne Yönelimli Programlama', 'Object-Oriented Programming with Java', 'oop-with-java.md',
             ['object-oriented-programming-java', 'object-oriented-programming-java-en']),
    'computer': ('Bilgisayar ve Programlamaya Giriş', 'Computer Fundamentals and Introduction to Programming',
                 'computer-and-programming.md', ['computer-programming-java', 'computer-programming-java-en']),
    'algorithms': ('Algoritmalar', 'Algorithms', 'algorithms.md', ['algorithms-java', 'algorithms-java-en']),
    'advanced_algorithms': ('İleri Algoritmalar', 'Advanced Algorithms', 'advanced-algorithms.md',
                            ['advanced-algorithms-java', 'advanced-algorithms-java-en']),
    'os': ('İşletim Sistemleri', 'Operating Systems', 'operating-systems.md',
           ['operating-systems-labs', 'operating-systems-labs-en', 'operating-systems-java', 'operating-systems-java-en']),
    'dsa_c': ('C ile Veri Yapıları ve Algoritmalar', 'Data Structures and Algorithms with C',
              'data-structures-and-algorithms-with-c.md',
              ['data-structures-and-algorithms-c', 'data-structures-and-algorithms-c-en']),
    'microprocessors': ('Mikroişlemciler', 'Microprocessors', 'microprocessors.md',
                        ['microprocessors-8086', 'microprocessors-8086-en']),
    'ai_courses': ('Yapay Zekâ ve Veri Dersleri Rehberi', 'Guide to AI and Data Courses', 'ai-courses.md', []),
    'c': ('C ile Programlama', 'Programming with C', 'programming-with-c.md', ['programming-with-c']),
}

REVIEWED = ['agt', 'data_structures', 'java', 'computer', 'algorithms', 'os']
REVIEW_COUNTS = {  # bulgu, duzeltilen, reddedilen (2026-12-12/13 teknik incelemesi)
    'agt': (14, 12, 2), 'data_structures': (18, 18, 0), 'java': (44, 44, 0),
    'computer': (25, 24, 1), 'algorithms': (13, 13, 0), 'os': (16, 16, 0),
}
DECKS_REVIEWED = ['data_structures', 'agt', 'computer', 'algorithms', 'advanced_algorithms', 'os', 'java', 'dsa_c',
                  'microprocessors', 'c', 'ai_courses']  # 2026-12-23
PROOFREAD = ['agt', 'data_structures', 'java', 'computer', 'algorithms', 'advanced_algorithms', 'os', 'dsa_c',
             'microprocessors']
NATIVE_EN = ['algorithms', 'java', 'os', 'agt', 'computer', 'microprocessors', 'advanced_algorithms', 'dsa_c',
             'ai_courses']


def records(c):
    """Tarihli kayitlar: (tarih, TR baslik, TR sonuc, EN baslik, EN sonuc)."""
    r = []
    if c in PROOFREAD:
        r.append(('2026-11-13', 'Türkçe kitabın tam dil okuması',
                  'Bütün Türkçe notlar baştan sona okundu; dil, üslup ve terim düzeltmeleri uygulandı.',
                  'Full language read of the Turkish book',
                  'All Turkish notes were read end to end; language, style and terminology fixes were applied.'))
    if c in REVIEWED:
        n, f, x = REVIEW_COUNTS[c]
        r.append(('2026-12-12/13', 'Teknik inceleme (yapay zekâ destekli)',
                  'Notlar bilimsel doğruluk, karmaşıklık, kod, kaynak ve tutarlılık açısından incelendi; kod örnekleri '
                  'JDK 21 ile derlenip çalıştırıldı, çözümlü örnekler yeniden hesaplandı. %d bulgu: %d düzeltildi, %d '
                  'reddedildi. Şüpheli bulgular birincil kaynakla (makale, resmî belge, standart, kitabın ilgili '
                  'sayfası) doğrulandı.' % (n, f, x),
                  'Technical review (AI-assisted)',
                  'The notes were reviewed for scientific accuracy, complexity, code, references and consistency; code '
                  'examples were compiled and run with JDK 21 and worked examples recomputed. %d findings: %d fixed, '
                  '%d rejected. Uncertain findings were checked against primary sources (papers, official '
                  'documentation, standards, the relevant book pages).' % (n, f, x)))
    if c in NATIVE_EN:
        r.append(('2026-12-12/13', 'İngilizce notların doğal dil düzeltmesi',
                  'İngilizce notların düzyazısı çeviri izlerinden arındırıldı; her dosyada yalnız düzyazının '
                  'değiştiği (başlık, şekil, kod, sayı ve bağlantıların aynen kaldığı) betikle doğrulandı.',
                  'Natural-English revision of the English notes',
                  'The prose of the English notes was revised to remove traces of translation; a script confirmed '
                  'for every file that only prose changed (headings, figures, code, numbers and links unchanged).'))
    if c == 'data_structures':
        r.append(('2026-11-14', 'İngilizce sürümün yazımı',
                  'İngilizce notlar ve sunumlar doğal İngilizceyle ayrı olarak yazıldı.',
                  'English edition', 'The English notes and slides were written separately in natural English.'))
    if c == 'c':
        r += [
            ('2026-12-12', 'Haftalık sunumların denetimi',
             '112 deste (56 hafta × 2 dil): TR/EN slayt sayıları eşit, koruma bloğu aynı, kırık bağlantı ve betik '
             'hatası yok.',
             'Audit of the weekly slide decks',
             '112 decks (56 weeks × 2 languages): equal TR/EN slide counts, identical guard block, no broken links '
             'or script errors.'),
            ('2026-12-12', 'Çalışma sorularının çıktı denetimi',
             '56 haftanın çalışma sorularındaki her çıktı sorusu derlenip çalıştırıldı ve çıktı cevapla '
             'karşılaştırıldı: sorunlu soru 0.',
             'Output check of the study questions',
             'Every output question in the 56 weekly study decks was compiled, run and compared with its answer: '
             '0 problems.'),
            ('2026-12-12', 'Not ve kod deposu düzeltmeleri',
             'Sunumlar yazılırken bulunan 16 not/kod sorunu düzeltildi; kod deposu CI\'da GCC ve Clang ile '
             'doğrulandı.',
             'Note and code-repository fixes',
             '16 note/code issues found while writing the decks were fixed; the code repository was verified in CI '
             'with GCC and Clang.'),
            ('2026-12-13', 'Türkçe notların doğal dil düzeltmesi',
             '56 Türkçe notun düzyazısı çeviri izlerinden arındırıldı; yalnız düzyazının değiştiği betikle, kod '
             'bloklarının İngilizce notla aynı kaldığı dersin kendi denetimiyle doğrulandı.',
             'Natural-Turkish revision of the Turkish notes',
             'The prose of the 56 Turkish notes was revised; a script confirmed that only prose changed, and the '
             'course\'s own check confirmed that code blocks still match the English notes.'),
        ]
    if c in DECKS_REVIEWED:
        r.append(('2026-12-23', 'Sunum ve çalışma sorusu incelemesi (yapay zekâ destekli)',
                  'Türkçe sunumlar ve çalışma soruları baştan sona okundu; hesaplar ve izler yeniden yapıldı. '
                  'Doğrulanan bulgular Türkçe ve İngilizce sunumlarda, notlarda ve sorularda düzeltildi. '
                  'Simülatörler telefon düzeni ve erişilebilirlik açısından denetlendi.',
                  'Review of the slides and study questions (AI-assisted)',
                  'The Turkish slides and study questions were read end to end, and calculations and traces were '
                  'redone. Confirmed findings were fixed in the Turkish and English slides, notes and questions. '
                  'The simulators were checked for phone layout and accessibility.'))
    if c == 'ai_courses':
        r.append(('2026-12-13', 'Üreteç tutarlılığı',
                  'Notlar ve sunumlar kaynaktan yeniden üretildiğinde mevcut dosyalarla birebir aynı çıktığı '
                  'doğrulandı.',
                  'Generator consistency',
                  'Regenerating the notes and slides from their sources was confirmed to reproduce the published '
                  'files exactly.'))
    return r


# --- otomatik denetimler -------------------------------------------------------------------------

CI_CACHE = os.path.join(HERE, 'review', 'ci_cache.json')


def ci_status(repo):
    """Son CI calismasi (sonuc, commit, tarih). API'ye ulasilamazsa onbellekteki son okuma kullanilir."""
    cache = json.load(io.open(CI_CACHE, encoding='utf-8')) if os.path.exists(CI_CACHE) else {}
    url = 'https://api.github.com/repos/sercankulcu/%s/actions/runs?per_page=1&branch=main' % repo
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'course-validation', 'Accept': 'application/vnd.github+json'})
        with urllib.request.urlopen(req, timeout=20) as r:
            d = json.load(r)
        runs = d.get('workflow_runs') or []
        if not runs:
            return None
        x = runs[0]
        st = [x['conclusion'] or x['status'], x['head_sha'][:7], x['updated_at'][:10]]
        cache[repo] = st
        json.dump(cache, io.open(CI_CACHE, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        return tuple(st)
    except Exception:  # noqa: BLE001
        return tuple(cache[repo]) if repo in cache else ('unknown', '', '')


def site_check(c):
    r = subprocess.run([sys.executable, os.path.join(HERE, 'check_site.py'), c], capture_output=True, text=True,
                       encoding='utf-8', cwd=REPO)
    out = r.stdout + r.stderr
    m = re.search(r'(\d+) dosya denetlendi', out)
    e = re.search(r'(\d+) hata, (\d+) uyari', out)
    return (int(m.group(1)) if m else 0, int(e.group(1)) if e else -1, int(e.group(2)) if e else -1)


NUMKEY = re.compile(r'(?:Bolum|Chapter|Hafta|Week)_(\d+)(?:_(\d+))?')


def key(f):
    m = NUMKEY.search(os.path.basename(f))
    return (int(m.group(1)), int(m.group(2) or 0)) if m else None


def shape(path, deck):
    s = io.open(path, encoding='utf-8').read()
    if deck:
        return (len(re.findall(r'class="ds-deck__slide[ "]', s)),)
    body = s.split('<body', 1)[-1]
    return tuple(len(re.findall(p, body)) for p in (r'<h2\b', r'<h3\b', r'<figure\b', r'<pre\b', r'<table\b'))


def en_twin(path):
    """Turkce dosyanin on bilgisindeki hreflang en: yolundan Ingilizce ikizini bulur."""
    head = io.open(path, encoding='utf-8').read(3000)
    m = re.search(r'\n\s+en:\s*(/files/\S+?\.html)', head)
    return os.path.join(REPO, m.group(1).lstrip('/').replace('/', os.sep)) if m else None


def pairs(c):
    d = os.path.join(FILES, c)
    if c == 'c':
        notes = glob.glob(os.path.join(d, 'Hafta_*.html'))
    else:
        notes = glob.glob(os.path.join(d, 'notlar', '*.html'))
    decks = glob.glob(os.path.join(d, 'sunumlar', '*.html'))
    out = []
    for fs, deck in ((notes, False), (decks, True)):
        for a in sorted(fs):
            b = en_twin(a)
            out.append((deck, os.path.basename(a), a, b if b and os.path.exists(b) else None))
    return out


def parity(c):
    n_ok = n = 0
    bad = []
    for deck, k, a, b in pairs(c):
        n += 1
        if not b:
            bad.append((k, 'İngilizce karşılık yok', 'no English counterpart'))
            continue
        sa, sb = shape(a, deck), shape(b, deck)
        if sa == sb:
            n_ok += 1
        else:
            bad.append((os.path.basename(a), str(sa), str(sb)))
    return n, n_ok, bad


def ext_links(md):
    s = io.open(os.path.join(REPO, '_teaching', md), encoding='utf-8').read()
    us = sorted(set(u for u in re.findall(r'\]\((https?://[^)\s]+)\)', s)
                    if not re.search(r'sercankulcu\.github\.io|youtu|github\.com/sercankulcu', u)))
    ok = 0
    for u in us:
        try:
            r = subprocess.run(['curl', '-s', '--ssl-no-revoke', '-L', '-o', os.devnull, '-w', '%{http_code}', '-m',
                                '25', '-A', 'Mozilla/5.0', u], capture_output=True, text=True)
            ok += r.stdout.strip()[:1] in ('2', '3')
        except Exception:  # noqa: BLE001
            pass
    return len(us), ok


# --- sayfa --------------------------------------------------------------------------------------

def guard():
    s = io.open(os.path.join(FILES, 'algorithms', 'Ders_Haritasi.html'), encoding='utf-8').read()
    return s[s.index('<!-- ds-guard:begin -->'):s.index('<!-- ds-guard:end -->') + len('<!-- ds-guard:end -->')]


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def page(c, lang, data, head_sha, today):
    tr = lang == 'tr'
    name_tr, name_en, md, repos = COURSES[c]
    name = name_tr if tr else name_en
    css = 'notlar/notlar.css' if os.path.exists(os.path.join(FILES, c, 'notlar', 'notlar.css')) \
        else '/files/data_structures/notlar/notlar.css'
    me, other = ('Dogrulama.html', 'Validation.html') if tr else ('Validation.html', 'Dogrulama.html')
    permalink = '/files/%s/%s' % (c, me)
    t = (lambda a, b: a if tr else b)
    cover = {'c': 'programming-with-c'}.get(c)
    fm = ['---', 'layout: without-sidebar',
          'title: "%s: %s"' % (name, t('Doğrulama Raporu', 'Validation Report')),
          'permalink: %s' % permalink,
          'excerpt: "%s"' % t('%s dersinin doğrulama raporu: kod deposu CI, site denetimi, iki dilli yapı eşliği ve tarihli inceleme kayıtları.' % name,
                              'Validation report for the %s course: code repository CI, site checks, bilingual parity and dated review records.' % name),
          'lang: %s' % lang, 'hreflang:', '  tr: /files/%s/Dogrulama.html' % c, '  en: /files/%s/Validation.html' % c,
          'resource: "Reference"', 'course:', '  name: "%s"' % name,
          '  url: "/teaching/%s/?lang=%s"' % (md[:-3] if md != 'oop-with-java.md' and md != 'computer-and-programming.md'
                                              else {'oop-with-java.md': 'object-oriented-programming-with-java',
                                                    'computer-and-programming.md': 'computer-and-introduction-to-programming'}[md], lang),
          '---', '']
    if cover:
        fm.insert(fm.index('resource: "Reference"'), 'og_image: https://sercankulcu.github.io/courses-pdfs/covers/%s.jpg' % cover)
    h = []
    h.append('<link rel="stylesheet" href="%s">' % css)
    h.append('')
    h.append('<article class="ds-notes" id="ds-notes" lang="%s">' % lang)
    h.append('<header class="nt-head">')
    h.append('  <p class="nt-kicker">%s</p>' % esc(name))
    h.append('  <h1>%s</h1>' % t('Doğrulama Raporu', 'Validation Report'))
    h.append('  <p class="nt-lead">%s</p>' % t(
        'Bu sayfa, dersin içeriği üzerinde çalışan otomatik denetimlerin sonuçlarını ve daha önce yapılmış '
        'denetimlerin tarihli kayıtlarını listeler. Sayfa <code>tools/make_validation.py</code> betiğiyle üretilir; '
        'yapılmamış bir denetim burada yer almaz.',
        'This page lists the results of the automated checks run on the course content and dated records of '
        'checks done earlier. It is generated by the script <code>tools/make_validation.py</code>; a check that '
        'has not been done does not appear here.'))
    h.append('</header>')
    h.append('')
    h.append('<p>%s <a href="https://github.com/sercankulcu/sercankulcu.github.io/commit/%s"><code>%s</code></a> · %s %s</p>'
             % (t('Denetlenen sürüm:', 'Checked version:'), head_sha, head_sha, t('Üretim tarihi:', 'Generated:'), today))
    # otomatik
    h.append('<h2 id="otomatik">%s</h2>' % t('Otomatik denetimler', 'Automated checks'))
    h.append('<div class="nt-tablewrap"><table class="nt-table nt-table--wide">')
    h.append('<thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>'
             % (t('Denetim', 'Check'), t('Ne yapar', 'What it does'), t('Sonuç', 'Result')))
    ok_mark, bad_mark = '✅', '❌'
    for repo, st in data['ci']:
        if st is None:
            continue
        concl, sha, date = st
        good = concl == 'success'
        h.append('<tr><td>%s <a href="https://github.com/sercankulcu/%s">%s</a></td><td>%s</td><td>%s %s · <code>%s</code> · %s</td></tr>'
                 % (t('Kod deposu CI:', 'Code repository CI:'), repo, repo,
                    t('Her örnek program derlenir, çalıştırılır ve çıktısı dosyadaki beklenen çıktıyla karşılaştırılır (GitHub Actions).',
                      'Every example program is compiled, run and its output compared with the expected output in the file (GitHub Actions).'),
                    ok_mark if good else bad_mark, t('başarılı', 'passed') if good else esc(concl), sha, date))
    nf, ne_, nw = data['site']
    h.append('<tr><td>%s</td><td>%s</td><td>%s %s</td></tr>' % (
        t('Site bütünlüğü', 'Site integrity'),
        t('Dersin bütün dosyalarında kırık bağlantı, PDF bağlantısı, betik hatası, koruma bloğu ve çoktan seçmeli şık dengesi denetlenir (<code>check_site.py</code>).',
          'All course files are checked for broken links, PDF links, script errors, the guard block and multiple-choice option balance (<code>check_site.py</code>).'),
        ok_mark if ne_ == 0 and nw == 0 else bad_mark,
        t('%d dosya, %d hata, %d uyarı' % (nf, ne_, nw), '%d files, %d errors, %d warnings' % (nf, ne_, nw))))
    n, nok, bad = data['parity']
    h.append('<tr><td>%s</td><td>%s</td><td>%s %s</td></tr>' % (
        t('İki dil yapı eşliği', 'Bilingual structure parity'),
        t('Her Türkçe–İngilizce not çiftinde başlık, şekil, kod bloğu ve tablo sayıları; her sunum çiftinde slayt sayısı karşılaştırılır.',
          'For every Turkish–English note pair the numbers of headings, figures, code blocks and tables are compared; for every slide-deck pair the number of slides.'),
        ok_mark if nok == n else bad_mark,
        t('eşit çift: %d / %d' % (nok, n), '%d of %d pairs match' % (nok, n))))
    if data['links'][0]:
        tot, ok = data['links']
        h.append('<tr><td>%s</td><td>%s</td><td>%s %s</td></tr>' % (
            t('Dış kaynak bağlantıları', 'External resource links'),
            t('Ders sayfasındaki dış kaynak bağlantıları açılıyor mu.', 'Whether the external resource links on the course page open.'),
            ok_mark if ok == tot else bad_mark, t('açılan: %d / %d' % (ok, tot), '%d of %d links open' % (ok, tot))))
    h.append('</tbody></table></div>')
    if bad:
        h.append('<p>%s</p><ul>' % t('Eşleşmeyen çiftler:', 'Pairs that do not match:'))
        for k, a, b in bad[:20]:
            h.append('<li><code>%s</code>: %s / %s</li>' % (esc(str(k)), esc(a), esc(b)))
        h.append('</ul>')
    # kayitlar
    rec = records(c)
    if rec:
        h.append('<h2 id="kayitlar">%s</h2>' % t('Tarihli kayıtlar', 'Dated records'))
        h.append('<p>%s</p>' % t('Aşağıdaki denetimler daha önce yapılmıştır ve sayfa üretilirken yeniden çalıştırılmaz.',
                                 'The checks below were done earlier and are not re-run when the page is generated.'))
        h.append('<div class="nt-tablewrap"><table class="nt-table nt-table--wide">')
        h.append('<thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>'
                 % (t('Tarih', 'Date'), t('Denetim', 'Check'), t('Sonuç', 'Result')))
        for d, ttr, rtr, ten, ren in rec:
            h.append('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (d, esc(ttr if tr else ten), esc(rtr if tr else ren)))
        h.append('</tbody></table></div>')
    h.append('<p>%s</p>' % t('Bu sayfada hakem değerlendirmesi ya da müfredat uyumu gibi yapılmamış denetimler yer almaz.',
                             'Checks that have not been done, such as peer review or curriculum alignment, are not listed on this page.'))
    h.append('</article>')
    return '\n'.join(fm) + '\n' + guard() + '\n\n' + '\n'.join(h) + '\n'


def main():
    want = sys.argv[1:] or list(COURSES)
    head_sha = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True, cwd=REPO).stdout.strip()
    today = datetime.date.today().isoformat()
    for c in want:
        name_tr, name_en, md, repos = COURSES[c]
        data = {'ci': [(r, ci_status(r)) for r in repos], 'site': site_check(c), 'parity': parity(c),
                'links': ext_links(md)}
        for lang, fn in (('tr', 'Dogrulama.html'), ('en', 'Validation.html')):
            io.open(os.path.join(FILES, c, fn), 'w', encoding='utf-8', newline='\n').write(page(c, lang, data, head_sha, today))
        print(c, 'ci', [x[1][0] if x[1] else None for x in data['ci']], 'site', data['site'], 'parity', data['parity'][:2],
              'links', data['links'])


if __name__ == '__main__':
    main()
