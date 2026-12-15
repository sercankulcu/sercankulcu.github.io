# -*- coding: utf-8 -*-
"""Derleme makalesinin PDF'i: files/research/Research_Review_2025_2026.html -> A4 PDF.

    python tools/make_review_pdf.py

Sayfa, make_slide_pdf.py gibi canli sitenin sayfa duzeninin (tema, MathJax) icine yerlestirilir ve
yerel dosyalardan basilir; henuz yayimlanmamis degisiklikler de girer. Cikti:
courses-pdfs/papers/Research-Review-2025-2026.pdf (courses-pdfs bu deponun yaninda klonlu olmali).
Chrome ya da Edge ve playwright, pypdf gerekir.
"""
import io, os, re, sys, urllib.parse, urllib.request

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PDF_REPO = os.path.join(os.path.dirname(REPO), 'courses-pdfs')
SITE = 'https://sercankulcu.github.io'
PAGE = 'files/research/Research_Review_2025_2026.html'
OUT = os.path.join(PDF_REPO, 'papers', 'Research-Review-2025-2026.pdf')
TITLE = 'Small Targets, Noisy Sensors, Honest Numbers: What I Learned from My Applied Deep Learning Studies (2025-2026)'
AUTHOR = 'Sercan Külcü'
TYPES = {'.css': 'text/css', '.js': 'application/javascript', '.svg': 'image/svg+xml',
         '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.html': 'text/html'}


def shell():
    """Yayimdaki bir notun sayfa duzeni: icerik oncesi ve sonrasi."""
    html = urllib.request.urlopen(SITE + '/files/os/notes/Chapter_01_Introduction_Lecture_Notes.html',
                                  timeout=30).read().decode('utf-8')
    html = re.sub(r'''((?:href|src)=["'])/(?!/)''', lambda m: m.group(1) + SITE + '/', html)
    a = re.search(r'<section class="page__content"[^>]*>', html)
    b = html.rfind('</section><footer class="page__meta">')
    if not a or b < a.end():
        sys.exit('Sayfa duzeni okunamadi')
    return html[:a.end()], html[b:]


def body():
    s = io.open(os.path.join(REPO, PAGE), encoding='utf-8').read()
    s = s.split('\n---\n', 1)[1]                                   # on bilgi
    s = re.sub(r'<!-- ds-guard:begin -->.*?<!-- ds-guard:end -->', '', s, flags=re.S)
    return re.sub(r'''((?:href|src)=["'])/(?!/)''', lambda m: m.group(1) + SITE + '/', s)


def main():
    from playwright.sync_api import sync_playwright
    head, tail = shell()
    page_html = head + body() + tail
    page_url = SITE + '/' + PAGE

    def handle(route):
        path = urllib.parse.urlsplit(route.request.url).path.lstrip('/')
        if path == PAGE:
            return route.fulfill(status=200, body=page_html, headers={'Content-Type': 'text/html; charset=utf-8'})
        local = os.path.join(REPO, path)
        if os.path.isfile(local):
            ctype = TYPES.get(os.path.splitext(local)[1], 'application/octet-stream')
            return route.fulfill(status=200, body=open(local, 'rb').read(), headers={'Content-Type': ctype})
        return route.continue_()

    with sync_playwright() as p:
        browser = None
        for channel in ('chrome', 'msedge', None):
            try:
                browser = p.chromium.launch(channel=channel) if channel else p.chromium.launch()
                break
            except Exception:
                continue
        if browser is None:
            sys.exit('Chrome ya da Edge bulunamadi')
        ctx = browser.new_context()
        ctx.route(SITE + '/**', handle)
        page = ctx.new_page()
        page.goto(page_url, wait_until='networkidle')
        page.emulate_media(media='print')
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        page.pdf(path=OUT, format='A4', print_background=True, display_header_footer=True,
                 header_template='<span></span>',
                 footer_template='<div style="width:100%;font:8pt Georgia,serif;color:#666;text-align:center">'
                                 '<span class="pageNumber"></span> / <span class="totalPages"></span></div>',
                 margin={'top': '18mm', 'bottom': '18mm', 'left': '17mm', 'right': '17mm'})
        browser.close()

    from pypdf import PdfReader, PdfWriter
    w = PdfWriter(clone_from=OUT)
    w.add_metadata({'/Title': TITLE, '/Author': AUTHOR, '/Subject': 'Review of 2025-2026 applied deep learning studies'})
    with open(OUT, 'wb') as f:
        w.write(f)
    print('yazildi', OUT, len(PdfReader(OUT).pages), 'sayfa')


if __name__ == '__main__':
    main()
