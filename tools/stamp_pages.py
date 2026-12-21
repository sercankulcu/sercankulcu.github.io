# -*- coding: utf-8 -*-
"""Oyun ve uygulama sayfalarina last_modified_at yazar; sitemap.xml bu tarihi <lastmod> olarak verir.

    python tools/stamp_pages.py

Yalniz kaynak sayfalara yazar (make_game_pages.GROUPS, make_app_pages.GROUPS); make_tr_pages.py tarihi oteki dildeki
kopyaya tasir. Sira: make_app_pages.py, make_game_pages.py, stamp_pages.py, make_tr_pages.py, make_related.py.
Sayfa son commit'e gore degismisse bugunun tarihi, degismemisse eldeki tarih kalir; tarihi hic
yoksa dosyanin son commit tarihi yazilir. Tarih satirinin kendisi degisiklik sayilmaz.
"""
import datetime, io, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_app_pages as A
import make_game_pages as G

LINE = re.compile(r'^last_modified_at: (.*)\n', re.M)


def git(*args):
    r = subprocess.run(['git', *args], cwd=A.REPO, capture_output=True)
    return r.stdout.decode('utf-8') if r.returncode == 0 else ''


def main():
    urls = [game[1] for group in G.GROUPS for game in group[4]]
    urls += [url for group in A.GROUPS for _, url in group[5] if url.startswith('/apps/')]
    for url in urls:
        path = A.page_file(url)
        rel = os.path.relpath(path, A.REPO).replace(os.sep, '/')
        s = io.open(path, encoding='utf-8').read()
        head = git('show', 'HEAD:' + rel).replace('\r\n', '\n')
        stamp = LINE.search(s)
        if LINE.sub('', s, count=1) != LINE.sub('', head, count=1):
            day = datetime.date.today().isoformat()
        elif stamp:
            continue
        else:
            day = git('log', '-1', '--format=%cs', '--', rel).strip()
        # always right after permalink: make_game_pages.py appends its own keys at the end
        line = 'last_modified_at: %s\n' % day
        new = re.sub(r'^(permalink: .*\n)', lambda m: m.group(1) + line, LINE.sub('', s, count=1), count=1, flags=re.M)
        if new != s:
            io.open(path, 'w', encoding='utf-8', newline='').write(new)
            print('yazildi', rel)


if __name__ == '__main__':
    main()
