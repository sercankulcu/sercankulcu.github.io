# -*- coding: utf-8 -*-
"""Kitap ici baglar: metindeki gondermeler, dizin ve bolum sonu QR kutusu.

Hepsi hecelemeden ONCE, duz metin uzerinde calisir (sozcuklerin icinde &shy; yokken).

  Linker    "Tablo 8.2", "Ornek 8.5", "Bolum 9", "8.5.1" gibi duz metin gondermeleri baga cevirir
  Index     sozluk terimlerinden sayfa numarali dizin; capalari metne yazar
  web_box   bolum sonunda simulator listesi ve QR kodlari
"""
import html, math, re

from common import strip_tags

TAG = re.compile(r'(<!--.*?-->|<[^>]+>)', re.S)
NAME = re.compile(r'</?\s*([a-zA-Z][\w:-]*)')
VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'wbr', 'source', 'col', 'area', 'base'}
# icindeki metne hic dokunulmayan ogeler
SKIP = {'a', 'pre', 'code', 'svg', 'script', 'style', 'sub', 'sup', 'kbd', 'math', 'title',
        'h1', 'h2', 'h3', 'h4', 'button'}
# her bolumde yinelenen kapanis kesimleri: icindekilerde yer almaz, dizine girmez
ROUTINE = {'sık yapılan hatalar', 'common mistakes', 'özet', 'kavram listesi', 'kendini dene', 'ileri okuma', 'kaynaklar', 'kaynakça',
           'summary', 'key concepts', 'key terms', 'concept list', 'list of concepts', 'check yourself',
           'self-check', 'test yourself', 'try it yourself', 'further reading', 'references', 'sources'}
CITED = {'ileri okuma', 'kaynaklar', 'kaynakça', 'further reading', 'references', 'sources'}


def lower(s):
    return s.replace('İ', 'i').replace('I', 'ı').lower()


def norm_title(s):
    return s.replace('İ', 'i').lower().strip()


def is_routine(title):
    return norm_title(title) in ROUTINE


def walk(parts):
    """(k, metin, yigin) uretir; yigin: [(ad, etiket, parca no)]."""
    stack = []
    for k, part in enumerate(parts):
        if k % 2 == 0:
            if part:
                yield k, part, stack
            continue
        if part.startswith('<!--'):
            continue
        m = NAME.match(part)
        if not m:
            continue
        name = m.group(1).lower()
        if part.startswith('</'):
            for j in range(len(stack) - 1, -1, -1):
                if stack[j][0] == name:
                    del stack[j:]
                    break
        elif not (part.endswith('/>') or name in VOID):
            stack.append((name, part, k))


def has_class(tag, *names):
    m = re.search(r'\bclass="([^"]*)"', tag)
    return bool(m and set(names) & set(m.group(1).split()))


# ------------------------------------------------------------------ gondermeler
KINDS = {'tr': ['Şekil', 'Tablo', 'Örnek', 'Tanım', 'Teorem', 'Algoritma', 'Lemma', 'Önerme', 'Sonuç', 'Kod'],
         'en': ['Figure', 'Table', 'Example', 'Definition', 'Theorem', 'Algorithm', 'Lemma', 'Proposition',
                'Corollary', 'Listing']}
CHAPTER = {'tr': r'(?<!\d )[Bb]ölüm', 'en': '[Cc]hapters?'}
SECTION = {'tr': r'[Kk]esim|[Bb]ölüm|§', 'en': r'[Ss]ections?|[Cc]hapter|§'}
# "... in Java (6. baski, 2014), Bolum 5": baska bir kitabin bolumu
CITE = re.compile(r'(\d{4}\)?|baskı\)?|ed\.\)?|edition\)?|</em>|[”"])[\s,;:(]*$'
                  # "Goodrich vd., Kesim 4.1" ve "..., Kesim 4.1 ve 4.3"
                  r'|(?:\bvd\.|\bet al\.|baskı|\d{4}\))[^.;]{0,40}$')


class Linker:
    def __init__(self, lang):
        self.lang = lang
        kinds = '|'.join(KINDS[lang])
        self.label = re.compile(r'\s*(%s)\s+(\d+(?:\.\d+)+)' % kinds)
        self.ref = re.compile(
            r'\b(?P<kind>%s)[ \u00a0](?P<num>\d+(?:\.\d+)+)(?![\d.]*\d)'
            r'|\b(?P<ch>%s)[ \u00a0](?P<c1>\d+(?:\.\d+)*)(?:(?P<sep>–|-| ve | and |, )(?P<c2>\d+(?:\.\d+)*))?(?![\d%%]| of )'
            r'|(?<![\d.])(?P<ord>\d+)\.[ \u00a0]bölüm'
            r'|(?P<pre>(?:%s)[ \u00a0])(?P<s2>\d+\.\d+)(?![\d.]*\d)'
            r'|(?<![\d.,\w/-])(?P<s3>\d+\.\d+\.\d+(?:\.\d+)?)(?![\d.]*\d)'
            % (kinds, CHAPTER[lang], SECTION[lang]))
        self.targets = {}          # ('Tablo', '8.2') -> kimlik
        self.sections = {}         # '8.5.1' -> kimlik
        self.chapters = {}         # '9' ya da '4.2' -> kimlik
        self.count = 0

    def collect(self, page):
        """Etiketli ogelerin (sekil, tablo, kutu) ve basliklarin kimliklerini toplar; kimligi
        olmayan ogeye kimlik ekler. Yeni sayfayi dondurur."""
        for m in re.finditer(r'<h[2-4][^>]*\bid="([^"]+)"[^>]*>\s*<span class="nt-num">([\d.]+)</span>', page):
            self.sections.setdefault(m.group(2), m.group(1))
        parts = TAG.split(page)
        seen = set()
        for k, text, stack in walk(parts):
            at = next((s for s in reversed(stack) if s[0] in ('figcaption', 'caption')
                       or has_class(s[1], 'nt-box__title')), None)
            if not at or at[2] in seen or not text.strip():
                continue
            seen.add(at[2])
            m = self.label.match(text)
            if not m:
                continue
            i = stack.index(at)
            box = next((s for s in reversed(stack[:i]) if s[0] == 'figure'
                        or has_class(s[1], 'nt-tablewrap', 'nt-box', 'nt-fig')), at)
            tag = parts[box[2]]
            idm = re.search(r'\bid="([^"]+)"', tag)
            if idm:
                uid = idm.group(1)
            else:
                uid = 'rf-%d-%s' % (KINDS[self.lang].index(m.group(1)), m.group(2).replace('.', '-'))
                parts[box[2]] = re.sub(r'^<(\w+)', r'<\1 id="%s"' % uid, tag, count=1)
            self.targets.setdefault((m.group(1), m.group(2)), uid)
        return ''.join(parts)

    def _a(self, uid, text):
        self.count += 1
        return '<a class="bk-ref" href="#%s">%s</a>' % (uid, text)

    def _sub(self, m, before, here):
        if m.group('kind'):
            uid = self.targets.get((m.group('kind'), m.group('num')))
            return self._a(uid, m.group(0)) if uid else m.group(0)
        if m.group('ch'):
            if CITE.search(before):
                return m.group(0)
            a = self.chapters.get(m.group('c1')) or self.sections.get(m.group('c1'))
            if not a or a == here:
                return m.group(0)
            out = self._a(a, '%s %s' % (m.group('ch'), m.group('c1')))
            if m.group('c2'):
                b = self.chapters.get(m.group('c2')) or self.sections.get(m.group('c2'))
                out += m.group('sep') + (self._a(b, m.group('c2')) if b else m.group('c2'))
            return out
        if m.group('ord'):
            a = self.chapters.get(m.group('ord'))
            return self._a(a, m.group(0)) if a and a != here and not CITE.search(before) else m.group(0)
        if m.group('s2'):
            uid = self.sections.get(m.group('s2'))
            return m.group('pre') + self._a(uid, m.group('s2')) \
                if uid and not CITE.search(before) else m.group(0)
        uid = self.sections.get(m.group('s3'))
        return self._a(uid, m.group(0)) if uid and not CITE.search(before) else m.group(0)

    def link(self, page, here):
        parts = TAG.split(page)
        out = list(parts)
        cited, head = False, None
        for k, text, stack in walk(parts):
            h = next((s for s in stack if s[0] == 'h2'), None)
            if h:                                   # kesim basligi: kaynakca kesimlerinde bag kurma
                if head != h[2]:
                    head, buf = h[2], ''
                if not has_class(stack[-1][1], 'nt-num'):
                    buf += text
                cited = norm_title(buf) in CITED
                continue
            if cited or any(s[0] in SKIP for s in stack):
                continue
            if any(has_class(s[1], 'nt-refs', 'nt-kicker', 'nt-box__title', 'nt-num', 'bk-code-note',
                             'bk-web', 'm') for s in stack):
                continue
            # alt yazinin kendi etiketi ("Sekil 8.2:") bag olmaz
            skip = 0
            if any(s[0] in ('figcaption', 'caption') for s in stack):
                m = self.label.match(text)
                skip = m.end() if m else 0
            prev = ''.join(parts[max(0, k - 2):k])
            out[k] = text[:skip] + self.ref.sub(
                lambda m: self._sub(m, prev + text[:m.start()], here), text[skip:])
        return ''.join(out)


# ------------------------------------------------------------------ dizin
SOFT = {'k': '[kğ]', 'ç': '[çc]', 'p': '[pb]', 't': '[td]'}
# ad cekim ekleri: -ler, -i/-si, -de/-den, -in, -e, -le, -ki, -dir ("bit" -> "bitler", ama "bitir" degil)
SUFFIX = (r"['’]?(?:l[ae]r)?(?:s?[ıiuü])?(?:n?[dt][ae]n?|n?[ıiuü]n|[yn]?[ıiuüae]|y?l[ae])?"
          r"(?:ki)?(?:[dt][ıiuü]r)?")
TR_ORDER = {c: i for i, c in enumerate('abcçdefgğhıijklmnoöpqrsştuüvwxyz')}


def sort_key(s):
    return [TR_ORDER.get(ch, 99 if ch.isalpha() else -1) for ch in lower(s) if ch.isalnum() or ch == ' ']


class Index:
    """terms: [(bolum no, baslik sozcugu, yabanci karsilik ya da '')]."""
    MAX = 6

    def __init__(self, terms, lang):
        self.lang = lang
        self.low = lower if lang == 'tr' else str.lower
        self.terms, seen = [], set()
        for ch, head, other in terms:
            head = re.sub(r'\s*\(.*?\)', '', html.unescape(head)).strip()
            other = re.sub(r'\s*\(.*?\)', '', html.unescape(other)).strip()
            for h in ([head] if ',' not in head else [x.strip() for x in head.split(',')][:1]):
                key = self.low(h)
                if len(h) < 2 or key in seen:
                    continue
                seen.add(key)
                self.terms.append({'ch': ch, 'head': h, 'other': other if self.low(other) != key else '',
                                   'hits': [], 're': self._regex(h), 'oth': self.low(other)})
        self.n = 0
        # "bagli" ile "bagli liste" ayni yerde geciyorsa yer uzun terimindir
        for t in self.terms:
            k = self.low(t['head'])
            t['longer'] = [o['re'] for o in self.terms if o is not t and k[:-1] in self.low(o['head'])
                           and len(o['head']) > len(t['head'])]

    def _find(self, term, t):
        for m in term['re'].finditer(t):
            if not any(x.start() <= m.start() and m.end() <= x.end() and x.end() - x.start() > m.end() - m.start()
                       for r in term['longer'] for x in r.finditer(t)):
                return m
        return None

    def _regex(self, h):
        w = self.low(h)
        if self.lang == 'tr':
            body = re.escape(w[:-1]) + SOFT.get(w[-1], re.escape(w[-1])) + SUFFIX
        else:
            body = re.escape(w) + r"(?:e?s)?"
        return re.compile(r'(?<![\w-])' + body.replace(r'\ ', r'\s+') + r'(?![\w-])')

    def scan(self, page, chapter):
        """Terimin tanimlandigi yerleri (kalin/italik yazildigi ya da baslikta gectigi) bulur;
        hicbiri yoksa sozlukteki bolumunde ilk gectigi yeri alir."""
        parts = TAG.split(page)
        out = list(parts)
        marks = {}                                  # parca no -> [(konum, kimlik)]
        skip, head, buf = False, None, ''
        plain = {}
        got = set()
        for k, text, stack in walk(parts):
            names = [s[0] for s in stack]
            h = next((s for s in stack if s[0] in ('h2', 'h3')), None)
            if h and h[0] == 'h2':
                if head != h[2]:
                    head, buf = h[2], ''
                if not has_class(stack[-1][1], 'nt-num'):
                    buf += text
                skip = is_routine(buf)
            if skip or not text.strip() or any(
                    n in ('svg', 'pre', 'script', 'style', 'header', 'title') for n in names):
                continue
            if any(has_class(s[1], 'nt-num', 'nt-concepts', 'nt-goals', 'bk-web', 'nt-box__title') for s in stack):
                continue
            t = self.low(text)
            emph = any(n in ('strong', 'b', 'em', 'i') for n in names) or 'lang="en"' in stack[-1][1]
            for j, term in enumerate(self.terms):
                if j in got:
                    continue
                if h or emph:
                    m = self._find(term, t)
                    # cok kisa terim ("bit", "bas") baslikta rastlantiyla gecebilir
                    strong = m and ((h and len(term['head']) > 4)
                                    or m.end() - m.start() >= .6 * len(t.strip()))
                    if not m and emph and term['oth'] and t.strip(' ()') == term['oth']:
                        pos, strong = 0, True
                    elif m:
                        pos = m.start()
                    else:
                        continue
                    if strong:
                        got.add(j)
                        self._hit(term, chapter, k, pos, marks)
                        continue
                if term['ch'] == chapter and j not in plain:
                    m = self._find(term, t)
                    if m:
                        plain[j] = (k, m.start())
        for j, (k, pos) in plain.items():
            if j not in got:
                self._hit(self.terms[j], chapter, k, pos, marks)
        for k, hits in marks.items():
            s = out[k]
            for pos, uid in sorted(hits, reverse=True):
                s = s[:pos] + '<span id="%s"></span>' % uid + s[pos:]
            out[k] = s
        return ''.join(out)

    def _hit(self, term, chapter, k, pos, marks):
        self.n += 1
        uid = 'ix-%d' % self.n
        term['hits'].append((chapter != term['ch'], uid))
        marks.setdefault(k, []).append((pos, uid))

    def html(self, title, lead, kicker=''):
        rows = sorted((t for t in self.terms if t['hits']), key=lambda t: sort_key(t['head']))
        out, cur = [], None
        for t in rows:
            letter = re.sub(r'^[\W_]+', '', t['head'])[:1]           # ".COM" C harfinde
            letter = ('İ' if letter in 'iİ' else 'I' if letter == 'ı' else letter.upper()) \
                if self.lang == 'tr' else letter.upper()
            letter = letter if letter.isalpha() else '#'
            if letter != cur:
                out.append('<h3 class="bk-gloss-l">%s</h3>' % letter)
                cur = letter
            # once terimin kendi bolumundeki yer; basilirken sayfa sirasina gore yazilir
            hits = sorted(h for h in t['hits'])[:self.MAX]
            hits.sort(key=lambda h: int(h[1][3:]))
            pages = ''.join('<a href="#%s"><span class="p" data-dest="%s">&nbsp;</span></a>' % (u, u)
                            for _, u in hits)
            other = (' <span class="bk-ix-en" lang="%s">%s</span>' % ('en' if self.lang == 'tr' else 'tr',
                     html.escape(t['other']))) if t['other'] else ''
            out.append('<p class="bk-ix">%s%s <span class="bk-ix-p">%s</span></p>'
                       % (html.escape(t['head']), other, pages))
        k = '<p class="nt-kicker">%s</p>' % kicker if kicker else ''
        return ('<section class="bk-chapter bk-appendix" id="dizin">\n<article class="ds-notes" lang="%s">\n'
                '<header class="nt-head">%s<h1>%s</h1><p class="nt-lead">%s</p></header>\n'
                '<div class="bk-gloss bk-index">%s</div>\n</article></section>'
                % (self.lang, k, title, lead, '\n'.join(out)), len(rows))


# ------------------------------------------------------------------ bolum sonu kutusu
def qr(url):
    import segno
    return segno.make(url, error='m', micro=False).svg_inline(scale=1, border=0, omitsize=True,
                                                             svgclass='bk-qr-svg', lineclass=None)


def web_box(lang, page_url, sims, code):
    """Bolumun sitedeki sayfasi ve kodu: QR kod, kisa adres ve simulatorlerin adlari."""
    tr = lang == 'tr'
    cells = ['<div class="bk-qr"><a href="%s" title="%s">%s</a><p><strong>%s</strong><br>%s</p></div>' % (
        page_url, 'Bölümün sayfası' if tr else 'Chapter page', qr(page_url),
        'Bölümün sayfası' if tr else 'Chapter page',
        'Sunum, çalışma soruları ve araçlar' if tr else 'Slides, study questions and tools')]
    if code:
        u = 'https://' + code[1]
        cells.append('<div class="bk-qr"><a href="%s" title="%s">%s</a><p><strong>%s</strong><br>%s</p></div>' % (
            u, 'Bölümün kodu' if tr else 'Chapter code', qr(u), 'Bölümün kodu' if tr else 'Chapter code',
            'Örnek programlar GitHub’da' if tr else 'Example programs on GitHub'))
    lst = ''
    if sims:
        lst = '<p class="bk-web-s"><strong>%s</strong> %s</p>' % (
            'Tarayıcıda denenebilecekler:' if tr else 'To try in the browser:',
            ' &middot; '.join('<a href="%s">%s</a>' % x for x in sims))
    return ('<aside class="bk-web"><p class="bk-web-t">%s</p><div class="bk-web-q">%s</div>%s</aside>'
            % ('Bu bölüm sitede' if tr else 'This chapter online', ''.join(cells), lst))


def finish_plain(chapters, appendices, terms, lang, pages, code, title, lead, hy=lambda s: s):
    """C kitaplari (notes_book kalibi disinda): gondermeler, dizin ve QR kutusu.
    pages: bolum no -> sitedeki sayfa. Dizini ek olarak dondurur."""
    ln, ix = Linker(lang), Index(terms, lang)
    ln.chapters = {str(c['num']): c['id'] for c in chapters}
    for c in chapters:
        b = ln.link(ix.scan(c['html'], c['num']), c['id'])
        i = b.rindex('</section>')
        c['html'] = hy(b[:i] + web_box(lang, pages[c['num']], [], ('', code)) + '\n' + b[i:])
    for a in appendices:
        a['html'] = hy(ln.link(a['html'], a['id']))
    page, n = ix.html(title, lead)
    print('  %d gonderme baglandi, dizinde %d terim' % (ln.count, n))
    return {'id': 'dizin', 'label': '', 'title': title, 'header': title, 'html': page}


# ------------------------------------------------------------------ tablolar
def keep_tables(page, limit=16):
    """Kisa tablolara nt-keep sinifi: sayfa sonunda bolunmez, butun olarak sonraki sayfaya gecer."""
    def one(m):
        rows = re.findall(r'<tr\b.*?</tr>', m.group(0), re.S)
        lines = 0
        for r in rows:
            cells = [len(strip_tags(c)) for c in re.findall(r'<t[dh]\b.*?</t[dh]>', r, re.S)]
            per = 105 / max(1, len(cells))
            lines += max([1] + [math.ceil(c / per) for c in cells])
        return m.group(0).replace('nt-tablewrap', 'nt-tablewrap nt-keep', 1) if lines <= limit else m.group(0)
    return re.sub(r'<div class="nt-tablewrap[^>]*>.*?</table>', one, page, flags=re.S)
