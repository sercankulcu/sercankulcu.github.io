# -*- coding: utf-8 -*-
"""Veri Yapilari (Turkce) bir bolumun videosunu bastan sona uretir.

    python tools/video/ds_bolum.py 03            # birlestir + denetle + shots + tts + compose + teslim + temizlik
    python tools/video/ds_bolum.py 03 --denetle  # yalniz anlatim parcalarini birlestir ve denetle

Girdi: tools/video/build/ds_chNN/parca_*.json (anlatim; bkz. anlatim_brifi.md) ve slaytlar.txt.
Cikti: Downloads/ds/Bolum_NN_<Ad>.mp4 ve .txt (YouTube basligi, aciklamasi, bolum isaretleri).
Anlatim tools/video/ds_chNN.json olarak saklanir; build/ds_chNN klasoru is bitince silinir.
"""
import glob
import html
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import make_video as m  # noqa: E402

SITE = 'https://sercankulcu.github.io'
BAD = ['→', '≠', '==', '<=', '>=', '<', '>', '//', '{', '}', '[', ']', '⌊', '⌋', 'Σ', '√', '×', '(', ')']
# Ders tanimlari. Bolum kimligi "03" (Veri Yapilari) ya da "agt:03"; "agt:02m" = Bolum 2 ek dersi (Minimaks).
COURSES = {
    'ds': dict(prefix='ds_ch', dir='files/data_structures/sunumlar', dest='ds', name='Veri Yapıları',
               page='/teaching/data-structures/', tags='#VeriYapıları #Java #Algoritmalar', special={}),
    'agt': dict(prefix='agt_ch', dir='files/agt/sunumlar', dest='agt', name='Algoritmik Oyun Kuramı',
                page='/teaching/algorithmic-game-theory/', tags='#OyunKuramı #AlgoritmikOyunKuramı #MekanizmaTasarımı',
                special={'02m': 'Bolum_02_Minimaks_ve_Budama.html'}),
    'os': dict(prefix='os_ch', dir='files/os/sunumlar', dest='os', name='İşletim Sistemleri',
               page='/teaching/operating-systems/', tags='#İşletimSistemleri #Linux #BilgisayarMühendisliği', special={}),
    'algo': dict(prefix='algo_ch', dir='files/algorithms/sunumlar', dest='algo', name='Algoritmalar',
                 page='/teaching/algorithms/', tags='#Algoritmalar #Java #BilgisayarMühendisliği', special={}),
    # bolum kimligi "01_01", "05" gibi; yalniz ders notu olan sunumlar
    'comp': dict(prefix='comp_ch', dir='files/computer/sunumlar', dest='comp', name='Bilgisayar ve Programlamaya Giriş',
                 page='/teaching/computer-and-introduction-to-programming/',
                 tags='#Bilgisayar #Programlama #Java', special={}),
    'java': dict(prefix='java_ch', dir='files/java/sunumlar', dest='java', name='Java ile Nesne Yönelimli Programlama',
                 page='/teaching/object-oriented-programming-with-java/',
                 tags='#Java #NesneYönelimliProgramlama #Programlama', special={}),
    'ileri': dict(prefix='ileri_ch', dir='files/advanced_algorithms/sunumlar', dest='ileri', name='İleri Algoritmalar',
                  page='/teaching/advanced-algorithms/', tags='#İleriAlgoritmalar #Algoritmalar #BilgisayarMühendisliği',
                  special={}),
    # bolum kimligi "01", "20"
    'dsac': dict(prefix='dsac_ch', dir='files/dsa_c/sunumlar', dest='dsac', name='C ile Veri Yapıları ve Algoritmalar',
                 page='/teaching/data-structures-and-algorithms-with-c/', tags='#VeriYapıları #C #Algoritmalar',
                 special={}),
    # bolum kimligi "01_01", "06" gibi
    'mikro': dict(prefix='mikro_ch', dir='files/microprocessors/sunumlar', dest='mikro', name='Mikroişlemciler',
                  page='/teaching/microprocessors/', tags='#Mikroişlemciler #8086 #Assembly', special={}),
    # Ingilizce surumler: Turkce anlatimin sunumundaki hreflang "en" sayfasi; ses en-US-AndrewNeural.
    # Bolum kimlikleri Turkce surumle ayni ("ds_en:03", "agt_en:02m", "mikro_en:01_01").
}
for _k, _name, _tags in [
        ('ds', 'Data Structures', '#DataStructures #Java #Algorithms'),
        ('agt', 'Algorithmic Game Theory', '#GameTheory #AlgorithmicGameTheory #MechanismDesign'),
        ('os', 'Operating Systems', '#OperatingSystems #Linux #ComputerEngineering'),
        ('algo', 'Algorithms', '#Algorithms #Java #ComputerEngineering'),
        ('comp', 'Computer Fundamentals and Introduction to Programming', '#Computers #Programming #Java'),
        ('java', 'Object-Oriented Programming with Java', '#Java #ObjectOrientedProgramming #Programming'),
        ('ileri', 'Advanced Algorithms', '#AdvancedAlgorithms #Algorithms #ComputerEngineering'),
        ('dsac', 'Data Structures and Algorithms with C', '#DataStructures #C #Algorithms'),
        ('mikro', 'Microprocessors', '#Microprocessors #8086 #Assembly')]:
    _tr = COURSES[_k]
    COURSES[_k + '_en'] = dict(prefix=_k + '_en_ch', dir=_tr['dir'].replace('/sunumlar', '/slides'), dest=_k + '_en',
                               lang='en', tr=_k, name=_name, page=_tr['page'] + '?lang=en', tags=_tags, special={})
EN = lambda: C.get('lang') == 'en'


def note_of(deck):
    """Sunumun ders notu yolu (Turkce notlar/..._Ders_Notu, Ingilizce notes/..._Lecture_Notes)."""
    d = deck.replace('\\', '/')
    if '/slides/' in d:
        return d.replace('/slides/', '/notes/').replace('.html', '_Lecture_Notes.html')
    return d.replace('/sunumlar/', '/notlar/').replace('.html', '_Ders_Notu.html')
C = COURSES['ds']
DEST = os.path.join(os.path.expanduser('~'), 'Downloads', C['dest'])


def use(course):
    global C, DEST
    C = COURSES[course]
    DEST = os.path.join(os.path.expanduser('~'), 'Downloads', C['dest'])


def deck_path(nn):
    if C.get('tr'):
        # Turkce anlatimin sunumu -> on bilgideki hreflang en
        tr = json.load(open(os.path.join(HERE, '%s%s.json' % (COURSES[C['tr']]['prefix'], nn)), encoding='utf-8'))['deck']
        fm = open(os.path.join(REPO, tr), encoding='utf-8').read().split('---', 2)[1]
        return os.path.join(REPO, re.search(r'^\s+en:\s*/(\S+)', fm, re.M).group(1))
    if nn in C['special']:
        return os.path.join(REPO, C['dir'], C['special'][nn])
    # ana sunum: ders notu olan (oyun ve simulator sayfalari degil)
    pat = ('Chapter_%s_*.html' if EN() else 'Bolum_%s_*.html') % nn
    c = [f for f in glob.glob(os.path.join(REPO, C['dir'], pat))
         if 'Simulatoru' not in f and 'Calisma_Sorulari' not in f and 'Study_Questions' not in f
         and (C['dest'] == 'ds' or os.path.exists(note_of(f)))]
    assert len(c) == 1, c
    return c[0]


def front(path):
    t = open(path, encoding='utf-8').read()
    fm = t.split('---', 2)[1]
    get = lambda k: (re.search(r'^%s:\s*"?(.*?)"?\s*$' % k, fm, re.M) or [None, ''])[1]
    return get('title'), get('excerpt')


def merge(nn):
    b = os.path.join(HERE, 'build', C['prefix'] + nn)
    segs = []
    for f in sorted(glob.glob(os.path.join(b, 'parca_*.json')), key=lambda x: int(re.search(r'parca_(\d+)', x).group(1))):
        segs += json.load(open(f, encoding='utf-8'))
    saved = os.path.join(HERE, '%s%s.json' % (C['prefix'], nn))
    if not segs and os.path.exists(saved):            # yeniden uretim: parcalar silinmis, kayitli anlatimi kullan
        segs = json.load(open(saved, encoding='utf-8'))['segments']
    # bit dizileri (01000001) ses motorunda sayi gibi okunur: rakam rakam yaz
    # "a köşeli dört" gibi dizi erisimi okunuslari: "a dizisinin dört numaralı öğesi"
    zero, one = ('zero', 'one') if EN() else ('sıfır', 'bir')
    spell = lambda mo: ' '.join(zero if c == '0' else one for c in mo.group(0))

    def no_author(t):
        # ilk slaytta yazar/universite cumlesi okunmaz ("Sunum Sercan Külcü tarafından hazırlandı", "Ben Sercan Külcü",
        # "Giresun Üniversitesi"); slaytta yazili kalir. Sunumun icindeki ornek "Giresun"lara dokunulmaz.
        return ' '.join(c for c in re.split(r'(?<=[.!?])\s+', t)
                        if not re.search(r'Sercan K[üÜ]lc[üÜ]|Giresun Üniversitesi|Giresun University', c, re.I))
    if segs:
        if 'text' in segs[0]:
            segs[0]['text'] = no_author(segs[0]['text'])
        else:
            segs[0]['steps'] = [no_author(t) for t in segs[0]['steps']]

    def norm(t):
        t = re.sub(r'(?<![\d,.])[01]{4,}(?![\d,.])', spell, t)
        if EN():
            return t
        # "1 den", "3 ten" gibi kesme isaretsiz ekler
        # (de/da/te/ta yok: "4 de yazdırılmaz" gibi baglaclarla karisir)
        t = re.sub(r"(\d) (e|a|ye|ya|den|dan|ten|tan|in|ın|un|ün|nin|nın|i|ı|u|ü|e kadar)\b(?! d[ae]\b)", r"\1'\2", t)
        # "lastRet i", "A yı" gibi kod adlarindan kopuk ekler
        t = re.sub(r"\b([A-Z]\w*|[a-z]+[A-Z]\w*|[a-z]) (yı|yi|yu|yü|ı|i|u|ü|ya|ye|nın|nin|nun|nün|ın|in|un|ün|dan|den|tan|ten)\b(?! d[ae]\b)",
                   r"\1'\2", t)
        idx = r'(\d+|sıfır|bir|iki|üç|dört|beş|altı|yedi|sekiz|dokuz|on|i|j|k|n|m|t|mid|lo|hi|orta|son)'
        t = re.sub(r"\b(\w+) köşeli (?:parantez )?" + idx + r"\b( elemanı| öğesi)?",
                   lambda mo: '%s dizisinin %s numaralı %s' % (mo.group(1), mo.group(2), (mo.group(3) or ' öğesi').strip()), t)
        return t
    for s in segs:
        if 'text' in s:
            s['text'] = norm(s['text'])
        else:
            s['steps'] = [norm(t) for t in s['steps']]
    sl = os.path.join(b, 'slaytlar.txt')
    txt = open(sl, encoding='utf-8').read() if os.path.exists(sl) else ''
    blocks = re.split(r'={70}\nSLAYT (\d+):', txt)[1:]
    want = {int(n): len(re.findall(r'^--- Adim \d+', body, flags=re.M)) for n, body in zip(blocks[::2], blocks[1::2])}
    errs = []
    if txt and [s['slide'] for s in segs] != sorted(want):
        errs.append('slayt sirasi/eksik: %s' % [s['slide'] for s in segs])
    for s in segs:
        k = len(s.get('steps', []))
        if txt and k != want.get(s['slide'], -1):
            errs.append('slayt %d: %d adim, sunumda %s' % (s['slide'], k, want.get(s['slide'])))
        for t in ([s['text']] if 'text' in s else s['steps']):
            if not t.strip():
                errs.append('slayt %d: bos metin' % s['slide'])
            hit = [c for c in BAD if c in t]
            if hit:
                errs.append('slayt %d: sembol %s' % (s['slide'], hit))
    deck = os.path.relpath(deck_path(nn), REPO).replace(os.sep, '/')
    cfg = {'deck': deck, 'voice': 'en-US-AndrewNeural' if EN() else 'tr-TR-AhmetNeural', 'avatar': False, 'segments': segs}
    path = os.path.join(HERE, '%s%s.json' % (C['prefix'], nn))
    json.dump(cfg, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    words = sum(len(t.split()) for s in segs for t in ([s['text']] if 'text' in s else s['steps']))
    print('%s%s: %d slayt, %d parca, %d kelime' % (C['prefix'], nn, len(segs), len(m.items(cfg)), words))
    for e in errs:
        print('  HATA', e)
    return path, cfg, errs


def hms(t):
    t = int(t)
    return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)


def youtube(nn, cfg, out, base, course=None, page=None, tags=None, dest=None):
    dest, course, page, tags = dest or DEST, course or C['name'], page or C['page'], tags or C['tags']
    title, excerpt = front(os.path.join(REPO, cfg['deck']))
    its = m.items(cfg)
    titles = re.findall(r'<section[^>]*?data-title="([^"]*)"', open(os.path.join(REPO, cfg['deck']), encoding='utf-8').read())
    marks, t = [], 0.0
    gs, gl = cfg.get('gap_step', 0.35), cfg.get('gap_slide', 0.8)
    for i, it in enumerate(its):
        if not marks or marks[-1][1] != it['slide']:
            marks.append([t, it['slide']])
        t += m.wav_len(os.path.join(out, 'seg_%03d.wav' % i)) + (gl if it['last'] else gs)
    # YouTube: ilk isaret 0:00, her bolum en az 10 sn; kisa slayt bir oncekiyle birlesir
    keep = []
    for k, (start, slide) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else t
        if keep and end - start < 10:
            continue
        keep.append((start, html.unescape(titles[slide - 1])))
    deck_url = SITE + '/' + cfg['deck']
    note = note_of(cfg['deck'])
    quiz = cfg['deck'].replace('.html', '_Study_Questions.html' if EN() else '_Calisma_Sorulari.html')
    L = (dict(title='TITLE', desc='DESCRIPTION', deck='Slides: ', note='Lecture notes: ', quiz='Study questions: ',
              page='Course page: ', how='The narration was written from the lecture notes and read by a synthetic voice.',
              ch='Chapters', le=' less than or equal to ', ge=' greater than or equal to ', lt=' less than ',
              gt=' greater than ')
         if EN() else
         dict(title='BAŞLIK', desc='AÇIKLAMA', deck='Sunum: ', note='Ders notu: ', quiz='Çalışma soruları: ',
              page='Ders sayfası: ', how='Anlatım, ders notlarından hazırlanan metnin sentez sesle okunmasıyla üretilmiştir.',
              ch='Bölümler', le=' küçük eşit ', ge=' büyük eşit ', lt=' küçük ', gt=' büyük '))
    lines = [L['title'], course + ' · ' + html.unescape(title), '', L['desc'],
             html.unescape(excerpt), '',
             L['deck'] + deck_url]
    if os.path.exists(os.path.join(REPO, note)):
        lines.append(L['note'] + SITE + '/' + note)
    if os.path.exists(os.path.join(REPO, quiz)):
        lines.append(L['quiz'] + SITE + '/' + quiz)
    lines += [L['page'] + SITE + page, '', L['how'], '', L['ch']]
    # YouTube aciklamasinda < ve > kabul edilmez
    yt = lambda n: n.replace('<=', L['le']).replace('>=', L['ge']).replace('<', L['lt']).replace('>', L['gt']).replace('  ', ' ')
    lines += ['%s %s' % (hms(s), yt(n)) for s, n in keep]
    lines += ['', tags]
    open(os.path.join(dest, base + '.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    return len(keep)


def run(nn):
    path, cfg, errs = merge(nn)
    if errs:
        sys.exit('anlatim hatali, durdu')
    out = os.path.join(HERE, 'build', C['prefix'] + nn)
    m.shots(cfg, out)
    m.tts(cfg, out)
    n = len(m.items(cfg))
    miss = [i for i in range(n) if not os.path.exists(os.path.join(out, 'seg_%03d.mp3' % i))
            or not os.path.exists(os.path.join(out, 'img_%03d.png' % i))]
    if miss:
        sys.exit('eksik parca: %s' % miss[:10])
    m.compose(cfg, out)
    os.makedirs(DEST, exist_ok=True)
    base = os.path.splitext(os.path.basename(cfg['deck']))[0]
    mp4 = os.path.join(out, 'video.mp4')
    total = m.dur(mp4)
    if abs(total - m.wav_len(os.path.join(out, 'narration.wav'))) > 1.0:
        sys.exit('video ve ses suresi tutmuyor')
    k = youtube(nn, cfg, out, base)
    shutil.copy(mp4, os.path.join(DEST, base + '.mp4'))
    print('teslim: %s.mp4 (%s, %.0f MB), %d bolum isareti' % (base, hms(total), os.path.getsize(mp4) / 1e6, k))
    shutil.rmtree(out)
    print('silindi: build/' + C['prefix'] + nn)


if __name__ == '__main__':
    arg = sys.argv[1]
    if ':' in arg:
        course, arg = arg.split(':')
        use(course)
    nn = arg if not arg.isdigit() else arg.zfill(2)
    if '--denetle' in sys.argv:
        merge(nn)
    else:
        run(nn)
