# -*- coding: utf-8 -*-
"""Degisen sayfalari IndexNow ile arama motorlarina (Bing, Yandex, Seznam, Naver ...) bildirir.

    python tools/indexnow.py                  # son commit'te degisen sayfalar
    python tools/indexnow.py --since d8c2af0  # verilen commit'ten bu yana degisenler
    python tools/indexnow.py --pdfs           # + courses-pdfs deposunun son commit'i
    python tools/indexnow.py --days 7         # son 7 gunde degisenler, iki depo (haftalik is)
    python tools/indexnow.py --all            # iki site haritasindaki butun adresler
    python tools/indexnow.py --dry ...        # yalniz listeler, gondermez
    python tools/indexnow.py URL [URL ...]    # yalniz verilen adresler

Yayimlama bittikten sonra calistirin: arama motoru adresi hemen ziyaret eder.
Her degisiklikte calistirilmaz: .github/workflows/indexnow.yml pazartesi gunleri --days 7 ile calisir.
Anahtar, depo kokundeki <anahtar>.txt dosyasidir (icinde yalniz anahtar yazar).
Dosyadan adres: on bilgideki permalink; yoksa koleksiyonlarda /<koleksiyon>/<yol>/,
otekilerde dosyanin yolu. Yalniz canli site haritasinda bulunan adresler gonderilir;
boylece silinen, yonlendirilen ya da dizine kapali sayfalar bildirilmez.
"""
import io, json, os, re, subprocess, sys, urllib.request

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_REPO = os.environ.get('PDF_REPO') or os.path.join(os.path.dirname(REPO), 'courses-pdfs')
HOST = 'sercankulcu.github.io'
SITE = 'https://' + HOST
SITEMAPS = [SITE + '/sitemap.xml', SITE + '/courses-pdfs/sitemap.xml']
ENDPOINT = 'https://api.indexnow.org/indexnow'
COLLECTIONS = re.compile(r"^_([a-z_]+)/")


def key():
    keys = [f for f in os.listdir(REPO) if re.fullmatch(r'[0-9a-f]{32}\.txt', f)]
    if len(keys) != 1:
        sys.exit('depo kokunde tek bir IndexNow anahtar dosyasi bulunamadi: %s' % keys)
    k = io.open(os.path.join(REPO, keys[0]), encoding='utf-8').read().strip()
    assert k + '.txt' == keys[0], 'anahtar dosyasinin adi ile icerigi farkli'
    return k


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'indexnow-submit'})
    return urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')


def sitemap_urls():
    urls = set()
    for sm in SITEMAPS:
        try:
            urls |= set(re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', fetch(sm)))
        except Exception as e:
            print('site haritasi okunamadi:', sm, e)
    return urls


def rev_before(repo, days):
    """Verilen gunden once yapilan son commit; o kadar eski commit yoksa ilk commit'in ebeveyni yok
    sayilir ve bos agac kullanilir."""
    out = subprocess.run(['git', '-C', repo, 'rev-list', '-1', '--before=%d days ago' % days, 'HEAD'],
                         capture_output=True, text=True, encoding='utf-8').stdout.strip()
    return out or '4b825dc642cb6eb9a060e54bf8d69288fbee4904'


def changed(repo, since):
    out = subprocess.run(['git', '-C', repo, 'diff', '--name-only', '--diff-filter=AMR', since, 'HEAD'],
                         capture_output=True, text=True, encoding='utf-8')
    if out.returncode:
        sys.exit(out.stderr.strip())
    return [f for f in out.stdout.split('\n') if f]


def site_url(path):
    """Ana depodaki bir dosyanin yayimlanan adresi (bilinmiyorsa None)."""
    if path.startswith(('tools/', '_data/', '_includes/', '_layouts/', '_sass/', '.github/')):
        return None
    full = os.path.join(REPO, path)
    if path.endswith(('.md', '.html', '.markdown')):
        try:
            head = io.open(full, encoding='utf-8', errors='ignore').read(4000)
        except OSError:
            return None
        if head.startswith('---'):
            m = re.search(r'^permalink:\s*["\']?([^"\'\s]+)', head.split('\n---', 1)[0], re.M)
            if m:
                return SITE + m.group(1)
        m = COLLECTIONS.match(path)
        if m:
            return SITE + '/' + m.group(1) + '/' + os.path.splitext(path[m.end():])[0] + '/'
        if path.endswith('.md'):
            path = os.path.splitext(path)[0] + '.html'
    if path.startswith('_'):
        return None
    if path.endswith('index.html'):
        path = path[:-len('index.html')]
    return SITE + '/' + path


def submit(k, urls):
    body = json.dumps({'host': HOST, 'key': k, 'keyLocation': '%s/%s.txt' % (SITE, k),
                       'urlList': urls}).encode('utf-8')
    req = urllib.request.Request(ENDPOINT, data=body, method='POST',
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')


def main():
    args = sys.argv[1:]
    dry = '--dry' in args
    k = key()
    live = sitemap_urls()
    given = [a for a in args if a.startswith('http')]
    if given:
        urls = given
    elif '--all' in args:
        urls = sorted(live)
    else:
        days = int(args[args.index('--days') + 1]) if '--days' in args else 0
        if days:
            since, pdf_since = rev_before(REPO, days), rev_before(PDF_REPO, days)
        else:
            since = args[args.index('--since') + 1] if '--since' in args else 'HEAD~1'
            pdf_since = 'HEAD~1'
        urls = [site_url(p) for p in changed(REPO, since)]
        if '--pdfs' in args or days:
            urls += [SITE + '/courses-pdfs/' + p for p in changed(PDF_REPO, pdf_since)]
        cand = sorted(set(u for u in urls if u))
        urls = [u for u in cand if u in live]
        skipped = [u for u in cand if u not in live]
        if skipped:
            print('site haritasinda olmadigi icin atlandi: %d' % len(skipped))
            for u in skipped[:10]:
                print('   ', u)
    if not urls:
        print('bildirilecek adres yok')
        return
    print('bildirilecek adres: %d' % len(urls))
    for u in urls[:20]:
        print('   ', u)
    if len(urls) > 20:
        print('    ...')
    if dry:
        return
    for i in range(0, len(urls), 10000):
        status, text = submit(k, urls[i:i + 10000])
        print('IndexNow yaniti: %s %s' % (status, text[:200]))
        if status not in (200, 202):
            sys.exit(1)


if __name__ == '__main__':
    main()
