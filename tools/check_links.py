#!/usr/bin/env python3
"""Site-wide broken-link check.

Collects every link (href/src attributes, Markdown link targets, URL values in
front matter and _data) from the site's source files and checks them:

  internal  root-relative, relative or https://sercankulcu.github.io/... links are
            resolved against the set of real site addresses (permalinks, collection
            and post addresses, file paths, redirect_from entries, files of the
            sibling courses-pdfs repo). No network.
  external  every other http(s) link: HEAD, then GET if HEAD is refused; results are
            cached in tools/.linkcache.json (gitignored) for --max-age days.

Usage (from the repo root):
  python tools/check_links.py                     # internal only (default, fast)
  python tools/check_links.py --external          # internal + external
  python tools/check_links.py --external --report out.md
  python tools/check_links.py --internal-only     # same as the default
Exit code 1 when broken internal links are found.
"""

import argparse
import json
import os
import re
import sys
import threading
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import unquote, urljoin, urlsplit

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_ROOT = os.path.join(os.path.dirname(ROOT), 'courses-pdfs')
SITE = 'sercankulcu.github.io'
CACHE = os.path.join(ROOT, 'tools', '.linkcache.json')

COLLECTIONS = ['thoughts', 'fun', 'poems', 'memory', 'humanity', 'nature', 'pencils',
               'teoman', 'nejat-isler', 'teaching', 'publications']
SCAN_DIRS = ['_pages', '_posts', 'files', 'apps', 'game', 'art', 'posts',
             '_includes', '_layouts', '_data'] + ['_' + c for c in COLLECTIONS]
SCAN_EXT = ('.md', '.markdown', '.html', '.htm', '.yml', '.yaml', '.json')

# Sites that refuse automated requests: 401/403/429/999 from them is "unverifiable".
BOT_BLOCKERS = ('linkedin.com', 'scholar.google', 'researchgate.net', 'sciencedirect.com',
                'ieee.org', 'acm.org', 'x.com', 'twitter.com', 'facebook.com',
                'instagram.com', 'medium.com', 'elsevier.com', 'springer.com',
                'wiley.com', 'tandfonline.com', 'jstor.org', 'semanticscholar.org',
                'orcid.org', 'quora.com', 'reddit.com', 'tiktok.com', 'cloudflare.com',
                'udemy.com', 'coursera.org', 'amazon.', 'goodreads.com', 'imdb.com',
                'spotify.com', 'meta.com', 'wikipedia.org', 'wikimedia.org', 'whatsapp.com', 'stackoverflow.com', 'mdpi.com', 'nature.com',
                'sciencemag.org', 'science.org', 'wsj.com', 'nytimes.com', 'bloomberg.com')
# Wikimedia refuses browser look-alikes under load; it asks for a descriptive agent.
PLAIN_UA_HOSTS = ('wikipedia.org', 'wikimedia.org', 'wiktionary.org', 'wikidata.org')
PLAIN_UA = 'static-site-link-checker/1.0 (python-requests)'
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0 Safari/537.36')

ATTR_RE = re.compile(r'''(?<![\w-])(href|src|poster|data-src)\s*=\s*(?:"([^"]*)"|'([^']*)')''', re.I)
MD_LINK_RE = re.compile(r'!?\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*<?((?:[^()\s<>]|\([^()\s]*\))+)>?(?:\s+["\'(][^)]*)?\s*\)')
MD_REF_RE = re.compile(r'^[ \t]{0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s|$)', re.M)
MD_AUTO_RE = re.compile(r'<(https?://[^>\s]+)>')
FM_URL_RE = re.compile(r'''^[ \t]*(?:-[ \t]+)?([\w-]+):[ \t]*["']?((?:https?://|/)[^\s"']+)''', re.M)
JSON_URL_RE = re.compile(r'"((?:https?://|/)[^"\s]*)"')
LIQUID_PREFIX_RE = re.compile(r'\{\{\s*(?:site\.url|site\.baseurl|base_path)\s*\}\}')
LIQUID_FILTER_RE = re.compile(r'''\{\{\s*["']([^"']*)["']\s*\|\s*(?:relative_url|absolute_url)\s*\}\}''')
DYNAMIC = re.compile(r'''\{\{|\{%|\$\{|['"`<>]|\+\s*$|^\s*\+''')
FM_RE = re.compile(r'---[ \t]*\r?\n(.*?)^---[ \t]*(?:\r?\n|$)', re.S | re.M)
SKIP_SCHEMES = ('mailto:', 'tel:', 'javascript:', 'data:', 'blob:', 'about:', 'sms:', 'file:', 'geo:', 'whatsapp:')


# ---------------------------------------------------------------------------
# Site addresses

def read_config():
    with open(os.path.join(ROOT, '_config.yml'), encoding='utf-8') as f:
        return yaml.safe_load(f)


def front_matter(text):
    if not text.startswith('---'):
        return None
    m = FM_RE.match(text)
    if not m:
        return None
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        fm = None
    return fm if isinstance(fm, dict) else {}


def output_url(rel, fm):
    """Published address of a source file (rel uses forward slashes)."""
    if fm is not None and fm.get('permalink'):
        p = str(fm['permalink'])
        return p if p.startswith('/') else '/' + p
    parts = rel.split('/')
    top = parts[0]
    base, ext = os.path.splitext(rel)
    if top == '_posts':
        m = re.match(r'(\d{4})-(\d{2})-\d{2}-(.+)$', os.path.basename(base))
        if m:
            slug = (fm or {}).get('slug') or m.group(3)
            return '/posts/%s/%s/%s/' % (m.group(1), m.group(2), slug)
    if top.startswith('_') and top[1:] in COLLECTIONS:
        return '/%s/%s/' % (top[1:], '/'.join(parts[1:])[:-len(ext)] if ext else '/'.join(parts[1:]))
    if fm is None:
        return '/' + rel
    if ext in ('.md', '.markdown'):
        rel = base + '.html'
    elif ext in ('.scss', '.sass'):
        rel = base + '.css'
    if rel.endswith('index.html'):
        rel = rel[:-len('index.html')]
    return '/' + rel


def is_ignored(rel, exclude):
    for e in exclude:
        e = e.rstrip('/')
        if rel == e or rel.startswith(e + '/'):
            return True
    return False


def build_addresses(cfg):
    """Return (address set, {source rel: output url})."""
    exclude = [str(e) for e in cfg.get('exclude') or []] + ['tools', '.git', '_site', 'node_modules', 'local']
    include = set(str(i) for i in cfg.get('include') or [])
    addrs = set()
    page_url = {}
    n_posts = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        reld = os.path.relpath(dirpath, ROOT).replace('\\', '/')
        reld = '' if reld == '.' else reld
        dirnames[:] = [d for d in dirnames if d not in ('.git', 'node_modules', '_site', 'tools')]
        for fn in filenames:
            rel = (reld + '/' + fn) if reld else fn
            if is_ignored(rel, exclude):
                continue
            parts = rel.split('/')
            top = parts[0]
            special = top in ('_posts', '_pages') or (top.startswith('_') and top[1:] in COLLECTIONS)
            hidden = any(p[:1] in '._#' for p in parts) and not special and top not in include
            if top == '_pages' and any(p[:1] in '._#' for p in parts[1:]):
                hidden = True
            if hidden:
                continue
            path = os.path.join(dirpath, fn)
            ext = os.path.splitext(fn)[1].lower()
            fm = None
            if ext in ('.md', '.markdown', '.html', '.htm', '.xml', '.json', '.txt', '.scss', '.css', '.js', '.webmanifest'):
                try:
                    with open(path, encoding='utf-8') as f:
                        head = f.read(20000)
                except (UnicodeDecodeError, OSError):
                    head = ''
                if head.startswith('---'):
                    try:
                        with open(path, encoding='utf-8') as f:
                            fm = front_matter(f.read())
                    except (UnicodeDecodeError, OSError):
                        fm = None
            if special and fm is None and top != '_pages' and ext in ('.md', '.html'):
                fm = {}
            url = output_url(rel, fm)
            page_url[rel] = url
            addrs.add(url)
            if top == '_posts':
                n_posts += 1
            if fm:
                rf = fm.get('redirect_from') or []
                if isinstance(rf, str):
                    rf = [rf]
                for r in rf:
                    r = str(r)
                    addrs.add(r if r.startswith('/') else '/' + r)
    # Generated by Jekyll and plugins
    addrs.update({'/feed.xml', '/sitemap.xml', '/robots.txt', '/'})
    for c in ((cfg.get('feed') or {}).get('collections') or []):
        addrs.add('/feed/%s.xml' % c)
    for i in range(2, n_posts // int(cfg.get('paginate') or 20) + 2):
        addrs.add('/posts/page%d/' % i)
    return addrs, page_url


def pdf_addresses():
    out = set()
    if not os.path.isdir(PDF_ROOT):
        return None
    for dirpath, dirnames, filenames in os.walk(PDF_ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        reld = os.path.relpath(dirpath, PDF_ROOT).replace('\\', '/')
        reld = '' if reld == '.' else reld + '/'
        for fn in filenames:
            p = '/courses-pdfs/' + reld + fn
            out.add(p)
            if fn == 'index.html':
                out.add(p[:-len('index.html')])
    return out


def exists(path, addrs, pdfs):
    if path.startswith('/courses-pdfs/') or path == '/courses-pdfs':
        if pdfs is None:
            return True
        pool = pdfs
    else:
        pool = addrs
    cands = {path}
    if path.endswith('/'):
        cands.add(path + 'index.html')  # GitHub Pages does not serve /x/ from x.html
    else:
        cands |= {path + '/', path + '.html'}
        if path.endswith('/index.html'):
            cands.add(path[:-len('index.html')])
        if path.endswith('.html'):
            cands.add(path[:-5])  # permalink /x is written as x.html; /x/ is not
    return any(c in pool for c in cands)


# ---------------------------------------------------------------------------
# Link extraction

def blank(m):
    return re.sub(r'[^\n]', ' ', m.group(0))


def strip_code(text, md):
    """Blank out code, comments and raw blocks, keeping line numbers."""
    if md:
        text = re.sub(r'^\[[^\]\n]*\]:[ \t]*#.*$', blank, text, flags=re.M)  # [//]: # (comment)
        text = re.sub(r'^([ \t]*)(```|~~~).*?^\1\2[^\n]*$', blank, text, flags=re.M | re.S)
        text = re.sub(r'(`+)[^\n]*?\1', blank, text)
    text = re.sub(r'<!--.*?-->', blank, text, flags=re.S)
    text = re.sub(r'\{%\s*raw\s*%\}.*?\{%\s*endraw\s*%\}', blank, text, flags=re.S)
    text = re.sub(r'\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}', blank, text, flags=re.S)
    # inline scripts build markup in strings; their contents are not links of this page
    text = re.sub(r'(<script\b[^>]*>)(.*?)(</script\s*>)',
                  lambda m: m.group(1) + re.sub(r'[^\n]', ' ', m.group(2)) + m.group(3), text, flags=re.S | re.I)
    text = re.sub(r'<(pre|code|textarea|xmp)\b[^>]*>.*?</\1\s*>', blank, text, flags=re.S | re.I)
    return text


def clean_target(raw):
    t = raw.strip()
    t = LIQUID_FILTER_RE.sub(lambda m: m.group(1), t)
    t = LIQUID_PREFIX_RE.sub('', t)
    t = t.replace('&amp;', '&')
    return t


def extract(rel, text):
    """Yield (line, raw target) pairs for one source file."""
    ext = os.path.splitext(rel)[1].lower()
    out = []

    def add(pos, val):
        out.append((text.count('\n', 0, pos) + 1, val))

    fm_end = 0
    if text.startswith('---'):
        m = FM_RE.match(text)
        if m:
            fm_end = m.end()
            for u in FM_URL_RE.finditer(m.group(1)):
                if u.group(1) in ('permalink', 'redirect_from', 'redirect_to'):
                    continue
                add(m.start(1) + u.start(2), u.group(2))
            # list items under redirect_from are addresses, not links: skip them
            for u in re.finditer(r'''^[ \t]*-[ \t]+["']?((?:https?://|/)[^\s"']+)''', m.group(1), re.M):
                before = m.group(1)[:u.start()]
                key = re.findall(r'^([\w-]+):', before, re.M)
                if key and key[-1] in ('redirect_from',):
                    continue
                add(m.start(1) + u.start(1), u.group(1))
    if ext in ('.yml', '.yaml'):
        for u in FM_URL_RE.finditer(text):
            add(u.start(2), u.group(2))
        for u in re.finditer(r'''^[ \t]*-[ \t]+["']?((?:https?://|/)[^\s"']+)''', text, re.M):
            add(u.start(1), u.group(1))
        return out
    if ext == '.json':
        for u in JSON_URL_RE.finditer(text):
            add(u.start(1), u.group(1))
        return out
    md = ext in ('.md', '.markdown')
    body = re.sub(r'[^\n]', ' ', text[:fm_end]) + text[fm_end:]
    body = strip_code(body, md)
    for m in ATTR_RE.finditer(body):
        v = m.group(2) if m.group(2) is not None else m.group(3)
        add(m.start(), v)
    if md:
        for m in MD_LINK_RE.finditer(body):
            add(m.start(1), m.group(1))
        for m in MD_REF_RE.finditer(body):
            add(m.start(1), m.group(1))
        for m in MD_AUTO_RE.finditer(body):
            add(m.start(1), m.group(1))
    return out


def classify(raw, base_url):
    """Return ('skip'|'dynamic'|'internal'|'external', value)."""
    t = clean_target(raw)
    if not t or t.startswith('#') or t.lower().startswith(SKIP_SCHEMES):
        return 'skip', t
    if DYNAMIC.search(t):
        return 'dynamic', t
    if t.startswith('//'):
        t = 'https:' + t
    low = t.lower()
    if low.startswith(('http://', 'https://')):
        sp = urlsplit(t)
        host = (sp.hostname or '').lower()
        if host in (SITE, 'www.' + SITE):
            return 'internal', unquote(sp.path or '/')
        if not host or '.' not in host or host in ('localhost', '127.0.0.1', 'example.com') \
                or host.endswith(('.example.com', '.localhost', '.test')):
            return 'skip', t
        return 'external', t.split('#')[0]
    if re.match(r'^[a-z][a-z0-9+.-]*:', low):
        return 'skip', t
    resolved = urljoin('https://' + SITE + base_url, t)
    return 'internal', unquote(urlsplit(resolved).path or '/')


# ---------------------------------------------------------------------------
# External checks

def load_cache():
    try:
        with open(CACHE, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_cache(cache):
    tmp = CACHE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(cache, f, ensure_ascii=False, indent=0, sort_keys=True)
    os.replace(tmp, CACHE)


_host_locks = defaultdict(lambda: threading.Semaphore(3))
_host_guard = threading.Lock()


def use_system_certificates():
    """Verify TLS with the operating system's certificate store when truststore is
    installed (on this Windows machine the bundled store fails with 'unable to get
    local issuer certificate' for nearly every site)."""
    try:
        import truststore
        truststore.inject_into_ssl()
    except ImportError:
        pass


def check_external(url, timeout):
    import requests
    host = (urlsplit(url).hostname or '').lower()
    with _host_guard:
        sem = _host_locks[host]
    headers = {'User-Agent': PLAIN_UA if host.endswith(PLAIN_UA_HOSTS) else UA, 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
               'Accept-Language': 'en-US,en;q=0.9,tr;q=0.8'}
    res = {'checked': time.time()}
    with sem:
        try:
            r = requests.head(url, headers=headers, timeout=timeout, allow_redirects=True)
            if r.status_code >= 400:
                r.close()
                r = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True, stream=True)
            res['status'] = r.status_code
            res['final'] = r.url
            res['permanent'] = any(h.status_code in (301, 308) for h in r.history)
            if r.headers.get('cf-mitigated') or 'cloudflare' in r.headers.get('server', '').lower() \
                    and r.status_code in (403, 503):
                res['bot_wall'] = True
            r.close()
        except requests.exceptions.SSLError as e:
            res['error'] = 'SSL: ' + str(e)[:160]
        except requests.exceptions.ConnectionError as e:
            s = str(e)
            if re.search(r'getaddrinfo|Name or service not known|NameResolution|nodename nor servname|No address', s):
                res['error'] = 'DNS'
            else:
                res['error'] = 'connection: ' + s[:160]
        except requests.exceptions.Timeout:
            res['error'] = 'timeout'
        except requests.exceptions.RequestException as e:
            res['error'] = type(e).__name__ + ': ' + str(e)[:160]
    return res


def norm_for_compare(u):
    sp = urlsplit(u)
    host = (sp.hostname or '').lower()
    if host.startswith('www.'):
        host = host[4:]
    path = sp.path.rstrip('/') or ''
    path = re.sub(r'/(index\.html?|index\.php)$', '', path)
    return host, path.lower(), sp.query


def blocker(url):
    host = (urlsplit(url).hostname or '').lower()
    return any(b in host for b in BOT_BLOCKERS)


def section_redirect(url, final):
    """A deep link redirected to a home or section page: the article is probably gone."""
    a = [x for x in urlsplit(url).path.split('/') if x]
    b = [x for x in urlsplit(final).path.split('/') if x]
    while a and (a[-1] == 'amp' or a[-1].startswith('index.')):
        a = a[:-1]  # retired AMP copy or index file: the page itself may still be there
    if not a:
        return False
    if not b or re.search(r'/(category|tag|topics?)/', urlsplit(final).path):
        return True
    if len(b) >= len(a):
        return False
    words = lambda seg: set(w for w in re.split(r'[-_.%\s]+', unquote(seg).lower()) if w and w not in ('html', 'htm', 'pdf'))
    old, new = words(a[-1]), words(b[-1])
    return not old or len(old & new) < len(old) / 2  # the new address is not about the same article


def external_group(url, r):
    if 'error' in r:
        if r['error'] == 'DNS':
            return 'broken'
        if blocker(url):
            return 'unverifiable'
        return 'error'
    st = r['status']
    if r.get('bot_wall'):
        return 'unverifiable'
    if st in (404, 410):
        return 'broken'
    if st in (401, 403, 429, 999, 451) or (blocker(url) and st >= 400):
        return 'unverifiable' if blocker(url) or st in (429, 999) else 'forbidden'
    if st >= 400:
        return 'error'
    final = r.get('final') or url
    wall = r'challenge|captcha|/cdn-cgi/'
    if r.get('bot_wall') or re.search(wall, final, re.I) and not re.search(wall, url, re.I):
        return 'unverifiable'
    host = (urlsplit(url).hostname or '').lower()
    if r.get('permanent') and host not in ('doi.org', 'dx.doi.org', 'hdl.handle.net') \
            and norm_for_compare(url) != norm_for_compare(final):
        return 'gone' if section_redirect(url, final) else 'moved'
    return 'ok'


# ---------------------------------------------------------------------------

def source_files():
    for d in SCAN_DIRS:
        top = os.path.join(ROOT, d)
        for dirpath, dirnames, filenames in os.walk(top):
            dirnames[:] = [x for x in dirnames if x not in ('node_modules', '.git')]
            for fn in filenames:
                if fn.lower().endswith(SCAN_EXT):
                    yield os.path.relpath(os.path.join(dirpath, fn), ROOT).replace('\\', '/')
    for fn in os.listdir(ROOT):
        if fn.lower().endswith(('.md', '.html')) and os.path.isfile(os.path.join(ROOT, fn)):
            yield fn


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--internal-only', action='store_true', help='check internal links only (default)')
    ap.add_argument('--external', action='store_true', help='also check external links over the network')
    ap.add_argument('--report', help='write a Markdown report to this path')
    ap.add_argument('--max-age', type=float, default=7, help='days a cached external result stays valid (default 7)')
    ap.add_argument('--refresh', action='store_true', help='ignore the cache')
    ap.add_argument('--workers', type=int, default=16)
    ap.add_argument('--timeout', type=float, default=15)
    a = ap.parse_args()
    do_ext = a.external and not a.internal_only

    cfg = read_config()
    addrs, page_url = build_addresses(cfg)
    pdfs = pdf_addresses()

    internal_broken = []          # (file, line, raw, resolved)
    externals = defaultdict(list)  # url -> [(file, line)]
    n_int = n_dyn = 0
    for rel in sorted(set(source_files())):
        try:
            with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
                text = f.read()
        except (UnicodeDecodeError, OSError):
            continue
        base = page_url.get(rel) or '/' + rel
        layout_like = rel.startswith(('_includes/', '_layouts/', '_data/'))
        for line, raw in extract(rel, text):
            kind, val = classify(raw, base)
            if kind == 'dynamic':
                n_dyn += 1
            elif kind == 'internal':
                if layout_like and not raw.strip().startswith(('/', 'http', '{{')):
                    continue  # relative links in includes depend on the including page
                n_int += 1
                if not exists(val, addrs, pdfs):
                    internal_broken.append((rel, line, raw.strip(), val))
            elif kind == 'external':
                externals[val].append((rel, line))

    groups = defaultdict(list)
    results = {}
    if do_ext:
        use_system_certificates()
        cache = {} if a.refresh else load_cache()
        now = time.time()
        todo = [u for u in externals if not (u in cache and now - cache[u].get('checked', 0) < a.max_age * 86400)]
        print('external: %d unique URLs, %d to fetch' % (len(externals), len(todo)), file=sys.stderr)
        done = 0
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            for u, r in zip(todo, ex.map(lambda u: check_external(u, a.timeout), todo)):
                cache[u] = r
                done += 1
                if done % 200 == 0:
                    print('  %d/%d' % (done, len(todo)), file=sys.stderr)
                    save_cache(cache)
        # second, slower pass for answers that are often caused by request bursts
        retry = [u for u in todo if 'error' in cache[u] and cache[u]['error'] != 'DNS'
                 or cache[u].get('status') in (400, 403, 429, 500, 502, 503, 504)]
        print('retrying %d URLs one at a time' % len(retry), file=sys.stderr)
        for u in retry:
            time.sleep(1)
            r = check_external(u, a.timeout * 2)
            if 'error' not in r and r['status'] < 400 or 'error' in cache[u]:
                cache[u] = r
        save_cache(cache)
        for u in externals:
            results[u] = cache[u]
            groups[external_group(u, cache[u])].append(u)

    # ------------------------------------------------------------------ report
    L = []
    L.append('# Link check report')
    L.append('')
    L.append('Generated %s by `tools/check_links.py`%s.' % (time.strftime('%Y-%m-%d %H:%M'),
             ' --external' if do_ext else ''))
    L.append('')
    n_ext_refs = sum(len(v) for v in externals.values())
    L.append('- Internal links checked: %d (dynamic/Liquid-built links skipped: %d)' % (n_int, n_dyn))
    L.append('- External links: %d references to %d unique URLs%s' % (
        n_ext_refs, len(externals), '' if do_ext else ' (not checked; use --external)'))
    L.append('- Broken internal: %d' % len(internal_broken))
    if do_ext:
        for g, label in (('broken', 'Broken external (404/410/DNS)'),
                         ('gone', 'Redirected to a home/section page (article probably gone)'),
                         ('moved', 'Moved permanently elsewhere'),
                         ('error', 'Other errors (5xx, timeout, connection)'),
                         ('forbidden', 'Refused (401/403, site not on the bot-blocker list)'),
                         ('unverifiable', 'Unverifiable (bot-blocking sites)'), ('ok', 'OK')):
            L.append('- %s: %d URLs' % (label, len(groups[g])))
    L.append('')
    L.append('## Broken internal links')
    L.append('')
    if not internal_broken:
        L.append('None.')
    for rel, line, raw, val in internal_broken:
        L.append('- `%s:%d` `%s`%s' % (rel, line, raw, '' if raw == val else ' -> `%s`' % val))
    L.append('')
    if do_ext:
        def section(g, title, extra):
            L.append('## ' + title)
            L.append('')
            if not groups[g]:
                L.append('None.')
            for u in sorted(groups[g]):
                r = results[u]
                st = r.get('error') or r.get('status')
                L.append('- %s — %s%s' % (u, st, extra(u, r)))
                for rel, line in externals[u]:
                    L.append('  - `%s:%d`' % (rel, line))
            L.append('')
        section('broken', 'Broken external links (404/410/DNS)', lambda u, r: '')
        section('gone', 'Redirected to a home or section page (article probably gone)', lambda u, r: ' -> ' + r['final'])
        section('moved', 'Redirected permanently to a different place', lambda u, r: ' -> ' + r['final'])
        section('error', 'Other errors (5xx, timeout, connection; may be temporary)', lambda u, r: '')
        section('forbidden', 'Refused with 401/403 (probably bot blocking)', lambda u, r: '')
        section('unverifiable', 'Unverifiable (sites that block bots)', lambda u, r: '')
    text = '\n'.join(L) + '\n'
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as f:
            f.write(text)
        print('report: ' + a.report, file=sys.stderr)
    else:
        sys.stdout.reconfigure(encoding='utf-8')
        print(text)
    return 1 if internal_broken else 0


if __name__ == '__main__':
    sys.exit(main())
