"""Writes _sass/vendor/_fa-keep.scss: the Font Awesome icon names whose glyph is in
the trimmed web fonts (assets/webfonts). assets/css/fontawesome.scss imports it, and
the icon loops in _sass/vendor/font-awesome (_icons.scss, brands.scss) emit a class
only for these names. Every name of a kept glyph is listed, aliases included
("search" and "magnifying-glass" are the same glyph).

Run again after adding glyphs to the fonts:  python tools/make_fa_subset.py
"""
import io
import os
import re

from fontTools.ttLib import TTFont

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VARS = os.path.join(REPO, '_sass', 'vendor', 'font-awesome', '_variables.scss')
FONTS = os.path.join(REPO, 'assets', 'webfonts')
OUT = os.path.join(REPO, '_sass', 'vendor', '_fa-keep.scss')


def codepoints(*names):
    cps = set()
    for name in names:
        cps |= set(TTFont(os.path.join(FONTS, name + '.woff2')).getBestCmap())
    return cps


def names_in(src, map_name, cps):
    start = src.index('$%s: (' % map_name)
    body = src[start:src.index('\n);', start)]
    var = dict((m.group(1), int(m.group(2), 16))
               for m in re.finditer(r'^\$fa-var-([\w-]+):\s*\\([0-9a-f]+);', src, re.M))
    keep = []
    for name, ref in re.findall(r'^\s*"([\w-]+)":\s*\$fa-var-([\w-]+),', body, re.M):
        if var.get(ref) in cps:
            keep.append(name)
    return keep


def scss_list(names):
    return '(\n' + ''.join('  "%s",\n' % n for n in names) + ')'


def main():
    src = io.open(VARS, encoding='utf-8').read()
    solid = names_in(src, 'fa-icons', codepoints('fa-solid-900', 'fa-regular-400'))
    brands = names_in(src, 'fa-brand-icons', codepoints('fa-brands-400'))
    out = ('// Written by tools/make_fa_subset.py: icon names whose glyph is in the trimmed\n'
           '// fonts. Only these get a class; edit the fonts, then run the tool again.\n'
           '$fa-keep-icons: %s;\n$fa-keep-brand-icons: %s;\n' % (scss_list(solid), scss_list(brands)))
    old = io.open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else None
    if old != out:
        io.open(OUT, 'w', encoding='utf-8', newline='\n').write(out)
        print('yazildi', os.path.relpath(OUT, REPO))
    print('%d solid/regular, %d brand names' % (len(solid), len(brands)))


if __name__ == '__main__':
    main()
