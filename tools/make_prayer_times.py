# -*- coding: utf-8 -*-
"""Takvim Yapragi: Diyanet'in il il yillik vakit tablosundan (Excel) assets/js/vakit-2027/<il>.js uretir.

    python tools/make_prayer_times.py "C:/.../Namaz Vakitleri 2027"

Klasorde <IL ADI>.xlsx dosyalari durur (namazvakitleri.diyanet.gov.tr, il sayfasi, Excel dugmesi).
Her vakit iki harftir: dakika = 40 * ALF[a] + ALF[b]; gun basina alti vakit, yil basina 365 gun.
Yazmadan once 81 il, 365 gun, tarih sirasi, vakitlerin artan sirasi, gunden gune sicrama ve
butun illerde ayni Hicri tarih denetlenir.
"""
import datetime
import os
import re
import sys

import openpyxl

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALF = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmn'
AY = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
YIL = 2027
BUYUK = str.maketrans({'i': 'İ', 'ı': 'I', 'â': 'A'})
SADE = str.maketrans('çğıöşüâ', 'cgiosua')


def sehirler():
    s = open(os.path.join(REPO, 'assets/js/takvim-yapragi.js'), encoding='utf-8').read()
    return [x.split(' ')[0] for x in re.search(r"var SEHIR = '(.*?)'", s).group(1).split(',')]


def dosya_adi(il):
    return il.replace('İ', 'i').replace('I', 'ı').lower().translate(SADE)


def oku(yol):
    satir = [r for r in openpyxl.load_workbook(yol).active.iter_rows(values_only=True) if r[2] and re.match(r'\d\d:\d\d', str(r[2]))]
    assert len(satir) == 365, (yol, len(satir))
    gun, onceki, vakit, hicri = datetime.date(YIL, 1, 1), None, [], []
    for r in satir:
        assert str(r[0]).startswith('%02d %s %d' % (gun.day, AY[gun.month - 1], YIL)), (yol, r[0], gun)
        d = [int(x[:2]) * 60 + int(x[3:5]) for x in map(str, r[2:8])]
        assert d == sorted(d) and len(set(d)) == 6, (yol, r)
        assert onceki is None or all(abs(a - b) <= 5 for a, b in zip(d, onceki)), (yol, r, onceki)
        onceki = d
        vakit += d
        hicri.append(r[1])
        gun += datetime.timedelta(1)
    return vakit, hicri


def main(klasor):
    iller, ortak, cikti = sehirler(), None, {}
    assert len(iller) == 81
    for il in iller:
        v, h = oku(os.path.join(klasor, il.translate(BUYUK).upper() + '.xlsx'))
        assert ortak in (None, h), il
        ortak = h
        cikti[il] = "window.VAKIT=window.VAKIT||{};VAKIT['%s']='%s';\n" % (il, ''.join(ALF[d // 40] + ALF[d % 40] for d in v))
    assert len(set(x.split("']=")[1] for x in cikti.values())) == 81, 'iki ilin tablosu ayni'
    hedef = os.path.join(REPO, 'assets/js/vakit-%d' % YIL)
    os.makedirs(hedef, exist_ok=True)
    for il, m in cikti.items():
        with open(os.path.join(hedef, dosya_adi(il) + '.js'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(m)
    print('81 il yazildi:', hedef)
    return ortak


if __name__ == '__main__':
    main(sys.argv[1])
