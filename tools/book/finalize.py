# -*- coding: utf-8 -*-
"""book.html -> Chrome ile iki baski; ikincisinde icindekiler gercek sayfa numaralariyla, bolumler sag sayfada.

Sayfa numaralari PDF metninden degil, Chrome'un yazdigi adlandirilmis hedeflerden
okunur: icindekilerdeki her satir hedefine bag verdigi icin her bolumun, kismin ve
alt bolumun basladigi sayfa PDF'te kayitlidir. Cikti: raw2.pdf ve pages.json.
"""
import io, os, re, sys, subprocess

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import common

C = common.course()
OUTDIR = common.build_dir(C)
HTML = os.path.join(OUTDIR, 'book.html')


def render(out):
    if os.path.exists(out):
        os.remove(out)
    subprocess.run([common.CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + out, 'file:///' + HTML.replace('\\', '/')],
                   capture_output=True)
    if not os.path.exists(out):
        sys.exit('Chrome PDF uretmedi: %s' % out)
    return out


def analyse(pdf, book):
    dests, n = common.dest_pages(pdf)
    want = [p['id'] for p in book['parts']] + [c['id'] for c in book['chapters']] + \
           [a['id'] for a in book['appendices']] + [u['id'] for u in book.get('intro', [])]
    missing = [w for w in want if w not in dests]
    if missing:
        sys.exit('PDF hedefi bulunamadi: %s' % ', '.join(missing[:10]))
    first_body = min(dests[w] for w in want)
    return dests, n, first_body


def body_points(pdf):
    """Govde yazisinin baskidaki boyu (en cok harf tasiyan punto, kod disinda)."""
    import collections, pymupdf
    d, size = pymupdf.open(pdf), collections.Counter()
    for i in range(len(d) // 10, len(d), max(1, len(d) // 40)):
        for b in d[i].get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if 'Consolas' not in s['font']:
                        size[round(s['size'], 1)] += len(s['text'])
    return size.most_common(1)[0][0]


def right_pages(doc, dests, book):
    """Kisim, bolum ve ekler sag sayfada baslasin diye gereken bos sayfalari ekler.

    Chrome "break-before: right" kuralini uygulamiyor. Birimlerin hepsi zaten yeni sayfada
    basladigi icin eklenen bos sayfa akisi bozmaz; yalnizca sonrakileri bir kaydirir.
    Dondurur: (yeni HTML, kaydirilmis hedefler, bos sayfalarin indeksleri)."""
    units = [x['id'] for k in ('intro', 'parts', 'chapters', 'appendices') for x in book.get(k, [])]
    units.sort(key=lambda u: dests[u])
    blanks, at = [], []                      # at: (ilk baskidaki sayfa, o sayfadan once eklenen)
    for u in units:
        if (dests[u] + len(blanks)) % 2:     # 0 tabanli cift indeks = sag sayfa
            m = re.search(r'<section [^>]*\bid="%s"' % re.escape(u), doc)
            doc = doc[:m.start()] + '<div class="bk-blank">&nbsp;</div>\n' + doc[m.start():]
            blanks.append(dests[u] + len(blanks))
            at.append(dests[u])
    return doc, {k: p + sum(1 for a in at if a <= p) for k, p in dests.items()}, blanks


def front_pages(pdf, first_body):
    """On kisimdaki onsoz ve icindekiler sayfalari (yer imleri icin)."""
    from pypdf import PdfReader
    r = PdfReader(pdf)
    found = {}
    for i in range(first_body):
        t = (r.pages[i].extract_text() or '').strip()
        for key in ('preface', 'contents'):
            if key not in found and L.get(key) and t.startswith(L[key]):
                found[key] = i
    return found


L = C.LABELS

if __name__ == '__main__':
    book = common.read_json(C, 'book.json')

    print('  1/3 ilk baski...')
    raw = render(os.path.join(OUTDIR, 'raw1.pdf'))
    dests, n, first_body = analyse(raw, book)
    print('      %d sayfa, %d hedef, govde s%d' % (n, len(dests), first_body + 1))

    want, got = getattr(C, 'BODY_PT', None), body_points(raw)
    if want and abs(got - want) > .15:
        sys.exit('govde %.1f pt olmali, %.1f pt basildi: sutundan genis bir oge Chrome\'a butun '
                 'kitabi kucultturuyor' % (want, got))

    doc = io.open(HTML, encoding='utf-8').read()
    doc, dests, blanks = right_pages(doc, dests, book)
    first_body = min(dests[x['id']] for k in ('intro', 'parts', 'chapters', 'appendices')
                     for x in book.get(k, []))
    print('      %d bos sayfa eklendi (bolumler sagda baslar)' % len(blanks))

    def fill(m):
        pg = dests.get(m.group(1))
        return '<span class="p" data-dest="%s">%s</span>' % (
            m.group(1), (pg - first_body + 1) if pg is not None else '')
    doc = re.sub(r'<span class="p" data-dest="([^"]+)">.*?</span>', fill, doc)

    def same_page(m):                        # dizinde ayni sayfaya dusen gecisler bir kez yazilir
        seen, out = set(), []
        for a in re.findall(r'<a .*?</a>', m.group(1), re.S):
            num = common.strip_tags(a)
            if num and num not in seen:
                seen.add(num)
                out.append(a)
        return '<span class="bk-ix-p">%s</span>' % ', '.join(out)
    doc = re.sub(r'<span class="bk-ix-p">((?:<a .*?</a>)*)</span>(?=</p>)', same_page, doc, flags=re.S)
    io.open(HTML, 'w', encoding='utf-8', newline='\n').write(doc)

    print('  2/3 ikinci baski...')
    raw2 = render(os.path.join(OUTDIR, 'raw2.pdf'))
    dests2, n2, first_body2 = analyse(raw2, book)
    moved = [k for k in dests if k in dests2 and dests2.get(k, -1) - first_body2 != dests[k] - first_body]
    if moved:
        # numaralar sayfa akisini degistirmez; degistirirse icindekiler yanlis olur
        sys.exit('ikinci baskida %d hedef kaydi (or. %s); icindekiler tutarsiz' %
                 (len(moved), moved[:5]))

    print('  3/3 sayfa haritasi')
    common.write_json(C, 'pages.json', {'pages': n2, 'first_body': first_body2, 'blanks': blanks,
                                        'dests': dests2,
                                        'front': front_pages(raw2, first_body2)})
    print('  hazir: raw2.pdf, %d sayfa (bindirmeyi overlay.py yapar)' % n2)
