# -*- coding: utf-8 -*-
"""Programming with C: one study-question deck per level (files/c/slides/Part_N_<Level>_Study_Questions.html).

Questions live in tools/c_study/partN.py (QUESTIONS: kind mc / output / classic). The deck layout,
styles and the multiple-choice script are those of the other courses' study decks; the template is
files/algorithms/slides/Chapter_01_Introduction_Study_Questions.html and the assets are copies in
files/c/slides/deck/ (deck.css, deck.js, calisma.js).

    python tools/c_study/make_decks.py           # write the four decks
    python tools/c_study/make_decks.py --check   # also compile every output question and compare
"""
import glob
import html
import io
import os
import re
import runpy
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, 'files', 'c', 'slides')
TPL = os.path.join(REPO, 'files', 'algorithms', 'slides', 'Chapter_01_Introduction_Study_Questions.html')
LEVELS = [(1, 'Basic', 1, 14), (2, 'Intermediate', 15, 28), (3, 'Advanced', 29, 42), (4, 'Professional', 43, 56)]
KIND = {'mc': 'Multiple Choice', 'output': 'Output Question', 'classic': 'Classic Question'}
KW = ('auto break case char const continue default do double else enum extern float for goto if inline int long '
      'register restrict return short signed sizeof static struct switch typedef union unsigned void volatile while '
      '_Bool _Noreturn _Static_assert bool size_t NULL').split()


CSS = '''  .ds-deck .dsq-two > div > pre, .ds-deck .dsq-mc pre { max-height: 420px; overflow: auto; font-size: 11.5px; line-height: 1.38; }
  .ds-deck .dsq-mc .dsq-why { font-size: 13.5px; }
  .ds-deck .ds-deck__answers pre { max-height: 210px; overflow: auto; font-size: 12px; }
  .ds-deck .ds-deck__answers { max-height: 470px; overflow: auto; }
'''


def week_titles():
    out = {}
    for f in glob.glob(os.path.join(REPO, 'files', 'c', 'Week_*.html')):
        s = io.open(f, encoding='utf-8').read()
        n = int(os.path.basename(f)[5:7])
        out[n] = (os.path.basename(f), re.search(r'^title:\s*"Week \d+ — (.*?)"\s*$', s, re.M).group(1))
    return out


def code_html(src):
    """C kaynagi -> deste <pre> icerigi: kacis, yorumlar ve anahtar sozcukler isaretli."""
    out, i = [], 0
    tok = re.compile(r'(/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|\b[A-Za-z_]\w*\b|#\s*\w+)', re.S)
    for m in tok.finditer(src):
        out.append(html.escape(src[i:m.start()], quote=False))
        t = m.group(0)
        if t.startswith(('/*', '//')):
            out.append('<span class="cm">%s</span>' % html.escape(t, quote=False))
        elif t[0] in '"\'':
            out.append('<span class="st">%s</span>' % html.escape(t, quote=False))
        elif t in KW or t.startswith('#'):
            out.append('<span class="kw">%s</span>' % html.escape(t, quote=False))
        else:
            out.append(html.escape(t, quote=False))
        i = m.end()
    out.append(html.escape(src[i:], quote=False))
    return ''.join(out).rstrip('\n')


def slide(q, num, W):
    wk = q['week']
    sec = 'Week %d' % wk
    title = 'Question %d: %s' % (num, q['title'])
    head = ('        <section class="ds-deck__slide" data-title="%s" data-section="%s">\n'
            '          <p class="ds-deck__kicker">%s · Week %d: %s</p>\n          <h2>%s</h2>\n'
            % (html.escape(title), sec, KIND[q['kind']], wk, html.escape(W[wk][1]), html.escape(title)))
    code = q.get('code')
    pre = '<pre>%s</pre>' % code_html(code) if code else ''
    if q['kind'] == 'mc':
        opts = ''.join('<button type="button" class="dsq-opt"%s><b>%s)</b><span>%s</span></button>'
                       % (' data-ok' if i == q['ok'] else '', 'ABCD'[i], o) for i, o in enumerate(q['options']))
        body = '<div class="dsq-opts">%s</div><p class="dsq-why">%s</p>' % (opts, q['why'])
        if code:
            inner = ('          <div class="dsq-mc dsq-mc--one">\n            <div><p class="dsq-q">%s</p>%s</div>\n'
                     '            <div>%s</div>\n          </div>\n' % (q['q'], pre, body))
        else:
            inner = '          <div class="dsq-mc"><p class="dsq-q">%s</p>%s</div>\n' % (q['q'], body)
    else:
        inner = ('          <div class="ds-deck__two dsq-two%s">\n            <div>\n<p class="dsq-q">%s</p>%s\n            </div>\n'
                 '            <details class="ds-deck__answers">\n              <summary>Show answer</summary>\n%s\n'
                 '            </details>\n          </div>\n' % (' dsq-two--code' if code else '', q['q'], pre, q['answer']))
    return head + inner + '        </section>\n'


def deck(no, name, a, b, W, tpl):
    Q = runpy.run_path(os.path.join(HERE, 'part%d.py' % no))['QUESTIONS']
    Q = sorted(Q, key=lambda q: q['week'])
    fname = 'Part_%d_%s_Study_Questions.html' % (no, name)
    title = 'Part %d: %s — Study Questions' % (no, name)
    i = tpl.index('\n---', 4) + 4
    j = tpl.index('<div class="ds-deck__viewport" aria-live="polite">') + len('<div class="ds-deck__viewport" aria-live="polite">')
    k = tpl.index('      <div class="ds-deck__bar">')
    head = tpl[i:j].replace('Chapter 1: Introduction: Study Questions slides', html.escape(title) + ' slides')
    # C programlari uzun: kod kutusu slayti tasirmaz, kendi icinde kayar
    head = head.replace('</style>', CSS + '</style>', 1)
    fm = ['---', 'layout: without-sidebar', 'title: "%s"' % title,
          'permalink: /files/c/slides/%s' % fname,
          'excerpt: "Programming with C, %s level (weeks %d–%d): multiple-choice, output and classic questions with '
          'answers. Every output question was compiled and run."' % (name, a, b),
          'lang: en', 'seo_title: "%s · Programming with C"' % title,
          'og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg',
          'resource: "Practice questions"', 'course:', '  name: "Programming with C"',
          '  url: "/teaching/programming-with-c/"', '---']
    weeks = sorted({q['week'] for q in Q})
    agenda = ''.join('<span>%d · %s</span>' % (w, html.escape(W[w][1])) for w in weeks)
    S = ['\n        <section class="ds-deck__slide ds-deck__slide--title" data-title="%s" data-section="">\n'
         '          <h1>%s Study Questions</h1>\n'
         '          <div class="ds-deck__subtitle">Programming with C · Part %d · Weeks %d–%d</div>\n'
         '          <div class="ds-deck__agenda" aria-label="Weeks covered">%s</div>\n'
         '          <small>Sercan KÜLCÜ · Giresun University · Computer Engineering</small>\n        </section>\n'
         % (html.escape(title), name, no, a, b, agenda)]
    S += [slide(q, n, W) for n, q in enumerate(Q, 1)]
    tail = tpl[k:]
    s = '\n'.join(fm) + head + '\n' + ''.join(S) + '\n' + tail
    for pat in (r'\{\{', r'\{%'):
        assert not re.search(pat, s), (fname, pat)
    io.open(os.path.join(OUT, fname), 'w', encoding='utf-8', newline='\n').write(s)
    return fname, Q


TR_TPL = os.path.join(REPO, 'files', 'algorithms', 'sunumlar', 'Bolum_01_Giris_Calisma_Sorulari.html')
TR_OUT = os.path.join(REPO, 'files', 'c', 'sunumlar')
TR_DUZEY = {1: ('Temel', 'Temel'), 2: ('Orta', 'Orta'), 3: ('İleri', 'Ileri'), 4: ('Profesyonel', 'Profesyonel')}
TR_KIND = {'mc': 'Çoktan Seçmeli', 'output': 'Çıktı Sorusu', 'classic': 'Klasik Soru'}


def deck_tr(no, a, b, tpl):
    """Turkce deste: tools/c_study/partN_tr.py -> files/c/sunumlar/Kisim_N_<Duzey>_Calisma_Sorulari.html"""
    p = os.path.join(HERE, 'part%d_tr.py' % no)
    if not os.path.exists(p):
        return None
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'c_tr'))
    from haftalar import HAFTALAR
    W = {n: (None, t) for n, (t, _) in HAFTALAR.items()}
    ad, dosya_ad = TR_DUZEY[no]
    Q = sorted(runpy.run_path(p)['QUESTIONS'], key=lambda q: q['week'])
    fname = 'Kisim_%d_%s_Calisma_Sorulari.html' % (no, dosya_ad)
    en_name = 'Part_%d_%s_Study_Questions.html' % (no, LEVELS[no - 1][1])
    title = 'Kısım %d: %s — Çalışma Soruları' % (no, ad)
    i = tpl.index('\n---', 4) + 4
    j = tpl.index('<div class="ds-deck__viewport" aria-live="polite">') + len('<div class="ds-deck__viewport" aria-live="polite">')
    k = tpl.index('      <div class="ds-deck__bar">')
    head = re.sub(r'aria-label="[^"]*Çalışma Soruları sunumu"', 'aria-label="%s sunumu"' % html.escape(title), tpl[i:j], count=1)
    head = head.replace('</style>', CSS + '</style>', 1)
    fm = ['---', 'layout: without-sidebar', 'title: "%s"' % title, 'permalink: /files/c/sunumlar/%s' % fname,
          'excerpt: "C ile Programlama, %s düzeyi (hafta %d–%d): cevaplarıyla çoktan seçmeli, çıktı ve klasik sorular. '
          'Her çıktı sorusunun programı derlenip çalıştırıldı."' % (ad, a, b),
          'lang: tr', 'hreflang:', '  tr: /files/c/sunumlar/%s' % fname, '  en: /files/c/slides/%s' % en_name,
          'seo_title: "%s · C ile Programlama"' % title,
          'og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg',
          'resource: "Practice questions"', 'course:', '  name: "C ile Programlama"',
          '  url: "/teaching/programming-with-c/?lang=tr"', '---']
    weeks = sorted({q['week'] for q in Q})
    agenda = ''.join('<span>%d · %s</span>' % (w, html.escape(W[w][1])) for w in weeks)
    S = ['\n        <section class="ds-deck__slide ds-deck__slide--title" data-title="%s" data-section="">\n'
         '          <h1>%s Düzey Çalışma Soruları</h1>\n'
         '          <div class="ds-deck__subtitle">C ile Programlama · Kısım %d · Hafta %d–%d</div>\n'
         '          <div class="ds-deck__agenda" aria-label="Kapsanan haftalar">%s</div>\n'
         '          <small>Sercan KÜLCÜ · Giresun Üniversitesi · Bilgisayar Mühendisliği</small>\n        </section>\n'
         % (html.escape(title), ad, no, a, b, agenda)]
    for n, q in enumerate(Q, 1):
        s = slide(q, n, W)
        s = s.replace('data-title="Question %d: ' % n, 'data-title="Soru %d: ' % n)
        s = s.replace('<h2>Question %d: ' % n, '<h2>Soru %d: ' % n)
        s = s.replace('data-section="Week %d"' % q['week'], 'data-section="Hafta %d"' % q['week'])
        s = s.replace('%s · Week %d: ' % (KIND[q['kind']], q['week']), '%s · Hafta %d: ' % (TR_KIND[q['kind']], q['week']))
        s = s.replace('<summary>Show answer</summary>', '<summary>Cevabı göster</summary>')
        S.append(s)
    s = '\n'.join(fm) + head + '\n' + ''.join(S) + '\n' + tpl[k:]
    assert '{{' not in s and '{%' not in s, fname
    os.makedirs(TR_OUT, exist_ok=True)
    io.open(os.path.join(TR_OUT, fname), 'w', encoding='utf-8', newline='\n').write(s)
    # Ingilizce desteye karsilik
    pe = os.path.join(OUT, en_name)
    e = io.open(pe, encoding='utf-8').read()
    if 'hreflang:' not in e.split('\n---', 1)[0]:
        e = e.replace('\nlang: en\n', '\nlang: en\nhreflang:\n  tr: /files/c/sunumlar/%s\n  en: /files/c/slides/%s\n' % (fname, en_name), 1)
        io.open(pe, 'w', encoding='utf-8', newline='\n').write(e)
    return fname, Q


def check_outputs(allq):
    """Her cikti sorusunu derleyip calistirir; cevaptaki <pre> ile karsilastirir."""
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        for no, q in allq:
            if q['kind'] != 'output':
                continue
            src = os.path.join(d, 'q.c')
            io.open(src, 'w', encoding='utf-8', newline='\n').write(q['code'])
            exe = os.path.join(d, 'q.exe')
            r = subprocess.run([sys.executable, '-m', 'ziglang', 'cc', '-std=c17', '-Wall', '-Wextra', '-o', exe, src],
                               capture_output=True, text=True)
            if r.returncode:
                print('DERLENMEDI part%d week %d %s\n%s' % (no, q['week'], q['title'], r.stderr[-600:]))
                bad += 1
                continue
            got = subprocess.run([exe], capture_output=True, text=True, cwd=d).stdout.replace('\r\n', '\n')
            m = re.search(r'<pre>(.*?)</pre>', q['answer'], re.S)
            want = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))) if m else None
            if want is None or got.rstrip('\n') != want.rstrip('\n'):
                print('FARKLI part%d week %d %s\n--- beklenen\n%s\n--- cikti\n%s' % (no, q['week'], q['title'], want, got))
                bad += 1
    print('cikti sorulari denetlendi; sorunlu: %d' % bad)


WEEKLY = os.path.join(HERE, 'weekly')


def tr_week_files():
    out = {}
    for f in glob.glob(os.path.join(REPO, 'files', 'c', 'Hafta_*.html')):
        s = io.open(f, encoding='utf-8').read()
        n = int(os.path.basename(f)[6:8])
        t = re.search(r'^title:\s*"Hafta \d+ — (.*?)"\s*$', s, re.M).group(1)
        out[n] = (os.path.basename(f), t)
    return out


def weekly_deck(wk, W, WT, tpl_en, tpl_tr):
    """Haftalik desteler: weekly/wNN.py -> slides/Week_NN_<Name>_Study_Questions.html,
    weekly/wNN_tr.py -> sunumlar/Hafta_NN_<Ad>_Calisma_Sorulari.html"""
    res = []
    en_note, en_title = W[wk]
    tr_note, tr_title = WT[wk]
    en_name = en_note.replace('.html', '_Study_Questions.html')
    tr_name = tr_note.replace('.html', '_Calisma_Sorulari.html')
    for lang in ('en', 'tr'):
        p = os.path.join(WEEKLY, 'w%02d%s.py' % (wk, '' if lang == 'en' else '_tr'))
        if not os.path.exists(p):
            continue
        Q = runpy.run_path(p)['QUESTIONS']
        for q in Q:
            q['week'] = wk
        tpl = tpl_en if lang == 'en' else tpl_tr
        i = tpl.index('\n---', 4) + 4
        j = tpl.index('<div class="ds-deck__viewport" aria-live="polite">') + len('<div class="ds-deck__viewport" aria-live="polite">')
        k = tpl.index('      <div class="ds-deck__bar">')
        if lang == 'en':
            fname, title = en_name, 'Week %d: %s — Study Questions' % (wk, en_title)
            head = tpl[i:j].replace('Chapter 1: Introduction: Study Questions slides', html.escape(title) + ' slides')
            fm = ['---', 'layout: without-sidebar', 'title: "%s"' % title, 'permalink: /files/c/slides/%s' % fname,
                  'excerpt: "Programming with C, Week %d study questions (%s): multiple-choice, output and classic '
                  'questions with answers. Every output question was compiled and run."' % (wk, en_title),
                  'lang: en', 'hreflang:', '  tr: /files/c/sunumlar/%s' % tr_name, '  en: /files/c/slides/%s' % fname,
                  'seo_title: "%s · Programming with C"' % title,
                  'og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg',
                  'resource: "Practice questions"', 'course:', '  name: "Programming with C"',
                  '  url: "/teaching/programming-with-c/?lang=en"', '---']
            S = ['\n        <section class="ds-deck__slide ds-deck__slide--title" data-title="%s" data-section="">\n'
                 '          <h1>Week %d: Study Questions</h1>\n'
                 '          <div class="ds-deck__subtitle">Programming with C · %s</div>\n'
                 '          <small>Sercan KÜLCÜ · Giresun University · Computer Engineering</small>\n        </section>\n'
                 % (html.escape(title), wk, html.escape(en_title))]
            S += [slide(q, n, {wk: (None, en_title)}) for n, q in enumerate(Q, 1)]
            out_dir = OUT
        else:
            fname, title = tr_name, 'Hafta %d: %s — Çalışma Soruları' % (wk, tr_title)
            head = re.sub(r'aria-label="[^"]*Çalışma Soruları sunumu"', 'aria-label="%s sunumu"' % html.escape(title), tpl[i:j], count=1)
            fm = ['---', 'layout: without-sidebar', 'title: "%s"' % title, 'permalink: /files/c/sunumlar/%s' % fname,
                  'excerpt: "C ile Programlama, Hafta %d çalışma soruları (%s): cevaplarıyla çoktan seçmeli, çıktı ve '
                  'klasik sorular. Her çıktı sorusunun programı derlenip çalıştırıldı."' % (wk, tr_title),
                  'lang: tr', 'hreflang:', '  tr: /files/c/sunumlar/%s' % fname, '  en: /files/c/slides/%s' % en_name,
                  'seo_title: "%s · C ile Programlama"' % title,
                  'og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg',
                  'resource: "Practice questions"', 'course:', '  name: "C ile Programlama"',
                  '  url: "/teaching/programming-with-c/?lang=tr"', '---']
            S = ['\n        <section class="ds-deck__slide ds-deck__slide--title" data-title="%s" data-section="">\n'
                 '          <h1>Hafta %d: Çalışma Soruları</h1>\n'
                 '          <div class="ds-deck__subtitle">C ile Programlama · %s</div>\n'
                 '          <small>Sercan KÜLCÜ · Giresun Üniversitesi · Bilgisayar Mühendisliği</small>\n        </section>\n'
                 % (html.escape(title), wk, html.escape(tr_title))]
            for n, q in enumerate(Q, 1):
                s = slide(q, n, {wk: (None, tr_title)})
                s = s.replace('data-title="Question %d: ' % n, 'data-title="Soru %d: ' % n)
                s = s.replace('<h2>Question %d: ' % n, '<h2>Soru %d: ' % n)
                s = s.replace('data-section="Week %d"' % wk, 'data-section="Hafta %d"' % wk)
                s = s.replace('%s · Week %d: ' % (KIND[q['kind']], wk), '%s · Hafta %d: ' % (TR_KIND[q['kind']], wk))
                s = s.replace('<summary>Show answer</summary>', '<summary>Cevabı göster</summary>')
                S.append(s)
            out_dir = TR_OUT
        head = head.replace('</style>', CSS + '</style>', 1)
        s = '\n'.join(fm) + head + '\n' + ''.join(S) + '\n' + tpl[k:]
        assert '{{' not in s and '{%' not in s, fname
        io.open(os.path.join(out_dir, fname), 'w', encoding='utf-8', newline='\n').write(s)
        res.append((fname, Q))
    return res


def main_weekly(weeks):
    W = week_titles()
    WT = tr_week_files()
    tpl_en = io.open(TPL, encoding='utf-8').read()
    tpl_tr = io.open(TR_TPL, encoding='utf-8').read()
    allq = []
    for wk in weeks:
        for fname, Q in weekly_deck(wk, W, WT, tpl_en, tpl_tr):
            print(fname, len(Q))
            allq += [(wk, q) for q in Q]
    if '--check' in sys.argv:
        check_outputs(allq)


def main():
    if '--weekly' in sys.argv:
        rest = [a for a in sys.argv[sys.argv.index('--weekly') + 1:] if a.isdigit()]
        weeks = [int(a) for a in rest] or sorted(int(os.path.basename(f)[1:3]) for f in glob.glob(os.path.join(WEEKLY, 'w[0-9][0-9].py')))
        return main_weekly(weeks)
    W = week_titles()
    tpl = io.open(TPL, encoding='utf-8').read()
    allq = []
    for no, name, a, b in LEVELS:
        f, Q = deck(no, name, a, b, W, tpl)
        allq += [(no, q) for q in Q]
        print(f, len(Q))
        r = deck_tr(no, a, b, io.open(TR_TPL, encoding='utf-8').read())
        if r:
            allq += [(no, q) for q in r[1]]
            print(r[0], len(r[1]))
    if '--check' in sys.argv:
        check_outputs(allq)


if __name__ == '__main__':
    main()
