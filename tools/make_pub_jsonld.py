# -*- coding: utf-8 -*-
"""Yayınlar sayfasının yapılandırılmış verisi (JSON-LD) — _pages/publications.md içindeki künyelerden.

    python tools/make_pub_jsonld.py

Her kaydın "How to cite" künyesinden yazarlar, yıl, başlık, dergi/bildiri kitabı ve bağlantı okunur;
ön bilgideki json_ld alanına bir ItemList yazılır (makaleler ScholarlyArticle, tez Thesis, kitaplar Book).
Yayın ekleyince ya da künye değişince yeniden çalıştırın; değişiklik yoksa dosyaya dokunmaz.
"""
import io
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(REPO, '_pages', 'publications.md')
SITE = 'https://sercankulcu.github.io'
ME = {'@type': 'Person', 'name': 'Sercan Külcü', 'sameAs': 'https://orcid.org/0000-0002-4871-709X'}
TR = re.compile('[çğıöşüâÇĞİÖŞÜ]')


def authors(s):
    out = []
    for fam, ini in re.findall(r'(?:&\s*)?([^,&()]+?),\s*((?:[A-ZÇĞİÖŞÜ]\.\s?)+)', s):
        fam = fam.strip()
        if fam in ('Külcü', 'Kulcu'):
            out.append(ME)
        else:
            out.append({'@type': 'Person', 'name': '%s %s' % (ini.strip(), fam)})
    return out


def entry(section, block):
    title = re.search(r'publication-title">\d{4} - ([^<]+)<', block).group(1).strip()
    cite = re.search(r'\*\*How to cite:\*\* (.+)', block).group(1)
    m = re.match(r'(.+?)\s*\((\d{4})\)\.\s*(.*)', cite)
    who, year, rest = m.group(1), m.group(2), m.group(3)
    it = {'name': title, 'datePublished': year, 'author': authors(who)}
    doi = re.search(r'\]\((https://doi\.org/[^)]+)\)', block)
    url = re.search(r'(https://sercankulcu\.github\.io/\S+?)\.?$', cite)
    venue = re.search(r'\*([^*]+)\*', rest)
    if section in ('Journal Articles', 'Conference Proceedings'):
        it['@type'] = 'ScholarlyArticle'
        if venue:
            v = venue.group(1).split(',')[0].strip() if section == 'Journal Articles' else venue.group(1).strip()
            it['isPartOf'] = {'@type': 'Periodical' if section == 'Journal Articles' else 'Book', 'name': v}
    elif section == 'Theses':
        it['@type'] = 'Thesis'
        inst = re.search(r'thesis, ([^\]]+)\]', rest)
        if inst:
            it['sourceOrganization'] = {'@type': 'Organization', 'name': inst.group(1)}
    elif section == 'Books':
        it['@type'] = 'Book'
        it['inLanguage'] = 'tr' if TR.search(title) else 'en'
        pages = re.search(r'(\d+) pages', rest)
        if pages:
            it['numberOfPages'] = int(pages.group(1))
    else:
        it['@type'] = 'ScholarlyArticle'
    if doi:
        it['url'] = doi.group(1)
        it['sameAs'] = doi.group(1)
    elif url:
        it['url'] = url.group(1)
    return it


def main():
    s = io.open(PATH, encoding='utf-8').read()
    _, fm, body = s.split('---', 2)
    items = []
    for section, text in re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', body, re.M | re.S):
        for block in re.split(r'\n---\n', text):
            if 'publication-title' in block:
                items.append(entry(section.strip(), block))
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Publications by Sercan Külcü',
          'numberOfItems': len(items),
          'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': it} for i, it in enumerate(items)]}
    line = 'json_ld: ' + json.dumps(json.dumps(ld, ensure_ascii=False), ensure_ascii=False)
    fm2 = re.sub(r'^json_ld: .*\n', '', fm, flags=re.M).rstrip('\n') + '\n' + line + '\n'
    new = '---' + fm2 + '---' + body
    assert '{{' not in line and '{%' not in line
    if new != s:
        io.open(PATH, 'w', encoding='utf-8', newline='\n').write(new)
        print('yazildi _pages/publications.md', len(items), 'kayit')
    else:
        print('degisiklik yok')


if __name__ == '__main__':
    main()
