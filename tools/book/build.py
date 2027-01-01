# -*- coding: utf-8 -*-
"""Dersin notlarindan tek bir kitap HTML'i uretir: build/<ders>/book.html.

Dersin kendisi course_<ders>.py icindedir ve load() su yapiyi dondurur:

  front       on kisim HTML'i; __TOC__ ve __DATE__ yer tutuculariyla
  parts       [{id, num, name, sub, chapters: [bolum no, ...]}]
  chapters    [{id, num, title, header, html, sections: [{id, num, title}]}]
              html kendi <section id="<id>"> sarmalayicisini tasir
  intro       [{id, title, header, html}]  istege bagli: Kisim I'den once gelen sayfalar
              (or. AGT ders haritasi); icindekilerin en ustunde listelenir
  appendices  [{id, label, title, header, html}]
  tail        govdenin sonuna eklenen HTML (or. sekilleri cizen betik)

Bu betik kisim sayfalarini ve icindekileri kurar. Icindekilerdeki her satir
hedefine bag verir; Chrome bu baglar icin PDF'e adlandirilmis hedef yazar ve
finalize.py sayfa numaralarini oradan okur. Yapinin kendisi book.json'a gider.
"""
import datetime, html, io, os, sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import common
from links import is_routine

C = common.course()
OUT = common.build_dir(C)
L = C.LABELS
book = C.load()
chap = {c['num']: c for c in book['chapters']}
print('  %d bolum, %d kisim, %d ek okundu' %
      (len(chap), len(book['parts']), len(book['appendices'])))

CSS = '\n'.join(io.open(os.path.join(common.HERE, f) if not os.path.isabs(f) else f,
                        encoding='utf-8').read() for f in C.CSS_FILES)


def page_span(dest):
    return '<span class="p" data-dest="%s">&nbsp;</span>' % dest


def toc_row(cls, n, title, dest):
    return ('<li class="%s"><span class="n">%s</span><span class="t"><a href="#%s">%s</a></span>%s</li>'
            % (cls, n, dest, html.escape(title), page_span(dest)))


toc = []
for u in book.get('intro', []):
    toc.append(toc_row('bk-toc-ch bk-toc-intro', '', u['title'], u['id']))
for p in book['parts']:
    sub = (' <em>%s</em>' % p['sub']) if p.get('sub') else ''
    label = C.toc_part(p) if hasattr(C, 'toc_part') else p['name']
    toc.append('<li class="bk-toc-part"><span><a href="#%s">%s</a></span>%s</li>'
               % (p['id'], label, sub))
    for n in p['chapters']:
        c = chap[n]
        toc.append(toc_row('bk-toc-ch', n, c['title'], c['id']))
        if C.TOC_SECTIONS:
            # her bolumde yinelenen "Ozet", "Kaynaklar" gibi kesimler yalnizca yer imlerinde
            # kalir; Chrome hedef yazsin diye gorunmeyen bir bag birakilir
            hid = [s['id'] for s in c['sections'] if is_routine(s['title'])]
            for s in c['sections']:
                if s['id'] not in hid:
                    toc.append(toc_row('bk-toc-sec', s['num'], s['title'], s['id']))
            toc.extend('<li style="display:none"><a href="#%s"></a></li>' % h for h in hid)
if book['appendices']:
    toc.append('<li class="bk-toc-part"><span>%s</span></li>' % L['appendices'])
    for a in book['appendices']:
        # icindekilerde yalniz harf ("Appendix A" sutuna sigmiyordu; baslik zaten "Ekler")
        toc.append(toc_row('bk-toc-ch', (a['label'].split() or [''])[-1], a['title'], a['id']))

front = book['front'].replace('__TOC__', '\n'.join(toc)) \
                     .replace('__DATE__', C.date_text(datetime.date.today()))


def cover_image():
    """Dersin gorseli (tools/images/teaching_originals) beyaz zeminde JPEG olarak; yoksa None.
    Hangi gorselin hangi kitaba ait oldugu make_pdf_pages.ART tablosundan gelir. JPEG, Chrome'un
    PDF'e oldugu gibi gommesi icin: saydam PNG/WebP sikistirilmamis buyuk bir akisa donusuyor."""
    sys.path.insert(0, os.path.dirname(common.HERE))
    import make_pdf_pages
    art = make_pdf_pages.ART.get(C.OUTPUT)
    if not art:
        return None
    src = os.path.join(os.path.dirname(common.HERE), 'images', 'teaching_originals', art[0])
    if not os.path.exists(src):
        return None
    from PIL import Image
    im = Image.open(src).convert('RGBA')
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
    bg.alpha_composite(im)
    dst = os.path.join(OUT, 'cover.jpg')
    bg.convert('RGB').save(dst, quality=88, optimize=True)
    return 'file:///' + dst.replace('\\', '/')


cover = cover_image()
if cover:
    front = front.replace('<section class="bk-title">',
                          '<section class="bk-title bk-has-cover">\n  <img class="bk-cover" src="%s" alt="">' % cover, 1)

body = [u['html'] for u in book.get('intro', [])]
for p in book['parts']:
    nums = p['chapters']
    rng = '%s %s&ndash;%s' % (L['chapters'], nums[0], nums[-1]) if len(nums) > 1 \
        else '%s %s' % (L['chapter'], nums[0])
    sub = ('<p class="bk-part-sub">%s</p>' % p['sub']) if p.get('sub') else ''
    body.append('<section class="bk-part-page" id="%s"><p class="bk-part-kicker">%s %s</p>'
                '<h1>%s</h1>%s<p class="bk-part-range">%s</p></section>'
                % (p['id'], L['part'], C.part_number(p['num']), p['name'], sub, rng))
    body.extend(chap[n]['html'] for n in nums)
body.extend(a['html'] for a in book['appendices'])

doc = '''<!doctype html><html lang="%s"><head><meta charset="utf-8">
<title>%s &mdash; Sercan K&uuml;lc&uuml;</title>
<style>%s</style></head><body>%s%s%s</body></html>''' % (
    C.LANG, html.escape(C.TITLE), CSS, front, '\n'.join(body), book.get('tail', ''))

io.open(os.path.join(OUT, 'book.html'), 'w', encoding='utf-8', newline='\n').write(doc)

# finalize.py ve overlay.py icin yapi (HTML'siz)
common.write_json(C, 'book.json', {
    'parts': [{k: p[k] for k in ('id', 'num', 'name', 'chapters')} for p in book['parts']],
    'chapters': [{k: c[k] for k in ('id', 'num', 'title', 'header', 'sections')}
                 for c in book['chapters']],
    'appendices': [{k: a[k] for k in ('id', 'label', 'title', 'header')}
                   for a in book['appendices']],
    'intro': [{k: u[k] for k in ('id', 'title', 'header')} for u in book.get('intro', [])],
})
print('  book.html: %.1f MB' % (len(doc) / 1048576))
