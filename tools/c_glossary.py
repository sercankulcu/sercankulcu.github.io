# -*- coding: utf-8 -*-
"""Programming with C: Dictionary of Terms (files/c/Dictionary.html).

Terimler tools/c_glossary_terms.json dosyasindadir: [{"term", "week", "def"}], her hafta notunun
tanittigi kavramlar. Sayfa duzeni, stili ve arama betigi Isletim Sistemleri sozlugunden
(files/os/Dictionary.html) alinir. Kitap (tools/book/course_c.py) bu sayfayi Ek C olarak basar.

    python tools/c_glossary.py
"""
import glob
import html
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
C = os.path.join(REPO, 'files', 'c')


def weeks():
    out = {}
    for f in sorted(glob.glob(os.path.join(C, 'Week_*.html'))):
        n = int(os.path.basename(f)[5:7])
        s = io.open(f, encoding='utf-8').read()
        t = re.search(r'^title:\s*"Week \d+ — (.*?)"\s*$', s, re.M).group(1)
        out[n] = (os.path.basename(f), t)
    return out


def main():
    W = weeks()
    rows = json.load(io.open(os.path.join(HERE, 'c_glossary_terms.json'), encoding='utf-8'))
    rows.sort(key=lambda r: (r['term'].lstrip('#_-').lower(), r['week']))
    tpl = io.open(os.path.join(REPO, 'files', 'os', 'Dictionary.html'), encoding='utf-8').read()
    body = tpl[tpl.index('\n---', 4) + 4:]
    fm = ['---', 'layout: without-sidebar', 'title: "Programming with C: Dictionary of Terms"',
          'permalink: /files/c/Dictionary.html',
          'excerpt: "The terms used in the Programming with C lecture notes, each with a short definition and the '
          'week that explains it."', 'lang: en', 'og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg',
          'resource: "Reference"', 'course:', '  name: "Programming with C"', '  url: "/teaching/programming-with-c/"', '---']
    lead = ('The terms the lecture notes introduce, each with a short definition. The week column links to the '
            'notes where the term is explained. C names are written as they appear in code.')
    tbody = ''.join(
        '      <tr data-ch="%d"><td lang="en">%s</td><td>%s</td><td><a href="%s">%d &middot; %s</a></td></tr>\n'
        % (r['week'], html.escape(r['term']), html.escape(r['def']), W[r['week']][0], r['week'], html.escape(W[r['week']][1]))
        for r in rows)
    body = re.sub(r'<h1 class="soz__title">.*?</h1>', '<h1 class="soz__title">Programming with C: Dictionary of Terms</h1>',
                  body, count=1)
    body = re.sub(r'<p class="soz__lead">.*?</p>', '<p class="soz__lead">%s</p>' % lead, body, count=1, flags=re.S)
    first = '<option value="">All weeks</option>'
    sel = first + ''.join('<option value="%d">%d &middot; %s</option>' % (n, n, html.escape(t)) for n, (_, t) in sorted(W.items()))
    body = re.sub(r'(<select id="soz-chapter"[^>]*>).*?(</select>)', lambda m: m.group(1) + sel + m.group(2),
                  body, count=1, flags=re.S)
    body = body.replace('aria-label="Choose chapter"', 'aria-label="Choose week"')
    body = re.sub(r'<th>Chapter</th>', '<th>Week</th>', body)
    body = re.sub(r'(<tbody id="soz-body">\n).*?(    </tbody>)', lambda m: m.group(1) + tbody + m.group(2),
                  body, count=1, flags=re.S)
    body = body.replace('href="slides/deck/deck.css"', 'href="/files/os/slides/deck/deck.css"')
    s = '\n'.join(fm) + body
    for pat in (r'\{\{', r'\{%'):
        assert not re.search(pat, s), pat
    io.open(os.path.join(C, 'Dictionary.html'), 'w', encoding='utf-8', newline='\n').write(s)
    print('files/c/Dictionary.html', len(rows), 'terms')


if __name__ == '__main__':
    main()
