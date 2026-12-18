"""Write _data/search_links.json: the course PDFs and videos for the site search.

The search index (search.json) is built by Jekyll from pages and collection
documents. Course PDFs (books, chapter slide PDFs) and YouTube videos are not
pages; they are only links in _teaching/*.md. This script reads those links,
names each one after its course and the chapter heading it sits under, and
writes them as records that search.json appends:

    {"t": "Veri Yapıları · Bölüm 5: Bağlı Listeler", "u": "/courses-pdfs/...pdf", "k": "pdf"}

Chapter PDFs and videos carry no description (the result shows the kind);
the course books get "Ders kitabı, PDF (19 MB)" / "Course book, PDF (17 MB)".

Both the Turkish (data-lt="tr") and English (data-lt="en") halves of every
course page are read. Run from anywhere:

    python tools/make_search_data.py

The output is stable: a second run leaves the file untouched.
"""
import io
import json
import os
import re

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, '_teaching')
OUT = os.path.join(REPO, '_data', 'search_links.json')
SITE = 'https://sercankulcu.github.io'

LINK = re.compile(r'\[([^\]]*)\]\(([^)\s]+)\)')
LABEL = re.compile(r'^\s*[-*]\s+\*\*(.+?)\*\*\s+[—–-]')
SIZE = re.compile(r'\(PDF,\s*([^)]*)\)')
EMOJI = re.compile(r'^[^\w(]+', re.U)

BOOK = {'tr': 'Ders kitabı, PDF', 'en': 'Course book, PDF'}


def clean(s):
    s = re.sub(r'[*_`]', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def records(name):
    text = io.open(os.path.join(SRC, name), encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    fm = yaml.safe_load(m.group(1))
    body = text[m.end():]
    names = {'en': fm['title'],
             'tr': fm.get('title_tr') or (fm.get('textbook') or {}).get('name') or fm['title']}
    out = []
    lang, h2, h3 = 'en', '', ''
    for line in body.split('\n'):
        lt = re.search(r'data-lt="(\w+)"', line)
        if lt:
            lang, h2, h3 = lt.group(1), '', ''
            continue
        if line.startswith('## '):
            h2, h3 = clean(line[3:]), ''
            continue
        if line.startswith('### '):
            h3 = clean(line[4:])
            continue
        label = LABEL.match(line)
        label = clean(label.group(1)) if label else ''
        for text_, url in LINK.findall(line):
            low = url.lower()
            if low.endswith('.pdf'):
                kind = 'pdf'
            elif 'youtu.be/' in low or 'youtube.com/' in low:
                kind = 'video'
            else:
                continue
            if url.startswith(SITE + '/'):
                url = url[len(SITE):]
            course = names.get(lang, names['en'])
            words = EMOJI.sub('', clean(text_))
            if words.lower() in ('pdf', 'video') or not words:
                parts = [course] + [p for p in (h3 or h2, label) if p]
                title = ' · '.join(parts)
                desc = ''
            else:
                # a named document (the course book): use its own title
                size = SIZE.search(words)
                title = SIZE.sub('', words).replace(' — the course book', '').strip()
                desc = BOOK[lang] + (' (' + size.group(1) + ')' if size else '')
            rec = {'t': title, 'u': url, 'k': kind}
            if desc:
                rec['d'] = desc
            out.append(rec)
    return out


def main():
    seen, recs = set(), []
    for name in sorted(os.listdir(SRC)):
        if not name.endswith('.md'):
            continue
        for r in records(name):
            key = (r['t'], r['u'])
            if key not in seen:
                seen.add(key)
                recs.append(r)
    data = '[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in recs) + '\n]\n'
    old = io.open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else None
    kinds = {}
    for r in recs:
        kinds[r['k']] = kinds.get(r['k'], 0) + 1
    summary = ', '.join('%s %d' % kv for kv in sorted(kinds.items()))
    if old == data:
        print('search_links.json unchanged: %d records (%s)' % (len(recs), summary))
        return
    with io.open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(data)
    print('search_links.json written: %d records (%s)' % (len(recs), summary))


if __name__ == '__main__':
    main()
