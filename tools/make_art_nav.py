"""Art sahnelerinin altindaki Previous / All / Next satirini vitrindeki kart sirasindan yazar.

  python tools/make_art_nav.py           sahneleri gunceller
  python tools/make_art_nav.py --check   yalniz bakar; eski kalan sayfa varsa 1 ile cikar

Sira tek yerde durur: _pages/art.md (piksel) ve _pages/art-webgl.md (WebGL) icindeki kartlar.
Yeni sahnede sayfaya bos bir <nav class="art-nav"></nav> koymak yeter.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERIES = (("_pages/art.md", "/art/", "All art"), ("_pages/art-webgl.md", "/art/webgl/", "All WebGL studies"))
CARD = re.compile(r'<h2 class="collection-year"[^>]*>([^<]+?)\s*<span|class="art-card" href="([^"]+)"|class="art-title">([^<]+)<')
NAV = re.compile(r'<nav class="art-nav".*?</nav>', re.S)


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return f.read()


def scenes(page):
    out, group, url = [], "", ""
    for m in CARD.finditer(read(page)):
        if m[1]:
            group = m[1]
        elif m[2]:
            url = m[2]
        else:
            out.append((url, m[3], group))
    return out


def nav(items, i, hub, hub_name):
    url, _, group = items[i]
    prev, nxt = items[i - 1], items[(i + 1) % len(items)]
    same = [x[0] for x in items if x[2] == group]
    return "\n".join((
        '<nav class="art-nav" aria-label="Scenes">',
        f'    <a class="art-prev" rel="prev" href="{prev[0]}"><small>← Previous</small> <span>{prev[1]}</span></a>',
        f'    <a class="art-all" href="{hub}"><small>{group} · {same.index(url) + 1} / {len(same)}</small> <span>{hub_name}</span></a>',
        f'    <a class="art-next" rel="next" href="{nxt[0]}"><small>Next →</small> <span>{nxt[1]}</span></a>',
        '  </nav>'))


def main():
    check, old = "--check" in sys.argv, []
    for page, hub, hub_name in SERIES:
        items = scenes(page)
        for i, (url, _, _) in enumerate(items):
            path = url.strip("/") + ".html"
            text = read(path)
            if len(NAV.findall(text)) != 1:
                sys.exit(f"{path}: tek bir <nav class=\"art-nav\"> olmali")
            line = nav(items, i, hub, hub_name).replace("\n", "\r\n" if "\r\n" in text else "\n")
            new = NAV.sub(lambda _: line, text)
            if new != text:
                old.append(path)
                if not check:
                    with open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="") as f:
                        f.write(new)
    if old:
        print(f"{len(old)} sahne " + ("eski" if check else "guncellendi"))
        print("\n".join("  " + p for p in old[:10]))
    else:
        print("Art navigation up to date")
    return 1 if check and old else 0


if __name__ == "__main__":
    sys.exit(main())
