# -*- coding: utf-8 -*-
"""Uygulama ve oyun sayfalarinin altindaki "Benzer araclar / Diger oyunlar" seridi.

    python tools/make_related.py

make_app_pages.py ve make_game_pages.py'deki GROUPS'tan _data/related_tools.yml yazar:
her sayfa icin ayni gruptan siradaki 4 sayfa (grup kucukse sonraki gruptan tamamlanir) ve
hub adresi. _includes/related-tools.html bu veriyi without-sidebar duzeninde icerigin altina
basar. Yeni uygulama ya da oyun eklendiginde hub betikleriyle birlikte bunu da calistirin.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_app_pages as A
import make_game_pages as G
import tr_pages as T
import en_pages as E

N = 4

# Turkish names shown in the strip when the interface is Turkish (each page's own Turkish h1)
TR_TITLES = {
    "/apps/cognitive-reasoning-test/": "Bilişsel Akıl Yürütme Testi",
    "/apps/document-scanner/": "Belge Tarayıcı",
    "/apps/favicon-generator/": "Favicon Oluşturucu",
    "/apps/fortune-teller/": "Mistik Fal Küresi",
    "/apps/image-background-remover/": "Arka Plan Silici",
    "/apps/image-color-palette/": "Görsel Renk Paleti",
    "/apps/image-compressor-resizer/": "Görsel Sıkıştırıcı ve Dönüştürücü",
    "/apps/image-metadata-viewer/": "Görsel Meta Verisi",
    "/apps/image-redactor/": "Görsel Karartıcı",
    "/apps/image-to-a4-pdf/": "Uzun Görseli A4'e Böl",
    "/apps/images-to-pdf/": "Görsellerden PDF",
    "/apps/image-to-text/": "Görselden Metin",
    "/apps/memory-test/": "Bellek Testi",
    "/apps/minimal-timer/": "Geri Sayım Sayacı",
    "/apps/word-document-diff/": "Word Karşılaştırma (PDF)",
    "/apps/password-generator/": "Şifre Üreteci",
    "/apps/pdf-compressor/": "PDF Sıkıştırıcı",
    "/apps/pdf-diff/": "PDF Karşılaştırma",
    "/apps/pdf-merger/": "PDF Birleştirici",
    "/apps/pdf-metadata-viewer/": "Belge Meta Verisi",
    "/apps/pdf-page-numbers/": "PDF Numara ve Filigran",
    "/apps/pdf-page-organizer/": "PDF Sayfa Düzenleyici",
    "/apps/pdf-review-integrity-scanner/": "Makalede Gizli Talimat Tarayıcı",
    "/apps/pdf-signer/": "PDF Doldur ve İmzala",
    "/apps/pdf-splitter/": "PDF Bölücü",
    "/apps/pdf-to-a4/": "PDF'yi A4'e Sığdır",
    "/apps/pdf-to-image/": "PDF'den Görsele",
    "/apps/personality-test/": "Kişilik Kelime Testi",
    "/apps/pomodoro-timer/": "Pomodoro Sayacı",
    "/apps/qr-code-generator/": "QR Kod Oluşturucu",
    "/apps/qr-code-reader/": "QR ve Barkod Okuyucu",
    "/apps/reaction-time-test/": "Tepki Süresi Testi",
    "/apps/signature-maker/": "İmza Oluşturucu",
    "/apps/tarot-reader/": "Tarot Falı",
    "/apps/unit-converter/": "Birim Dönüştürücü",
    "/game/basketball/": "Basketbol",
    "/game/bulls-and-cows/": "Boğa ve İnek",
    "/game/capital-city-quiz/": "Başkent Quiz",
    "/game/tea-terraces/": "Çay Yamacı",
    "/game/kilim-loom/": "Kilim Tezgâhı",
    "/game/nut-to-truck/": "Fındıktan Kamyona",
    "/game/little-boat/": "Küçük Tekne",
    "/game/melon-run/": "Karpuz Yolu",
    "/game/rc-car-race/": "Kumandalı Araba Yarışı",
    "/game/four-colours/": "Dört Renk",
    "/game/fifty-one-numbers/": "Elli Bir Sayı",
    "/game/peg-solitaire/": "Solo Test",
    "/game/toy-towers/": "Oyuncak Kuleler",
    "/game/junkyard-duel/": "Hurdalık Düellosu",
    "/game/hazelnut-clash/": "Fındık Kapışması",
    "/game/car-race/": "Araba Yarışı",
    "/game/retro-car-race/": "Retro Araba Yarışı",
    "/game/connect-four/": "Dört Taş",
    "/game/connections/": "Bağlantılar",
    "/game/fast-reflex/": "Hızlı Refleks",
    "/game/flag-quiz/": "Bayrak Quiz",
    "/game/math-master/": "Matematik Ustası",
    "/game/memory/": "Hafıza Oyunu",
    "/game/harvest-match/": "Hasat Zamanı",
    "/game/minesweeper/": "Mayın Tarlası",
    "/game/movie-quiz/": "Film Quiz",
    "/game/red-light-green-light/": "Kırmızı Işık, Yeşil Işık",
    "/game/tic-tac-toe/": "XOX",
    "/game/coin-flip/": "Yazı Tura",
}


def title(url):
    return A.read_meta(url)[0]


def en_ver(u):
    """English version of a page: the English copy of a Turkish game, else the page itself."""
    return E.en_url(u) or u


def tr_ver(u):
    """Turkish version: the /tr/ copy of an English page, else the page itself (Turkish games)."""
    return T.tr_url(u) or u


def en_title(u):
    return E.GAMES[u][1] if u in E.GAMES else title(u)


def tr_title(u):
    return title(u) if u in E.GAMES else TR_TITLES.get(u, title(u))


def groups():
    apps = [[(ico, url) for ico, url in g[5] if url.startswith('/')] for g in A.GROUPS]
    games = [[(ico, url) for ico, url, _, _ in g[4]] for g in G.GROUPS]
    return [('/apps/', apps), ('/games/', games)]


def build():
    out = {}
    for hub, gs in groups():
        gs = [g for g in gs if g]
        for gi, g in enumerate(gs):
            for i, (ico, url) in enumerate(g):
                picks = [g[(i + k) % len(g)] for k in range(1, len(g))][:N]
                j = gi
                while len(picks) < N:
                    j = (j + 1) % len(gs)
                    if j == gi:
                        break
                    picks += [x for x in gs[j] if x not in picks and x[1] != url][:N - len(picks)]
                tr_hub = T.TOOLS_HUB if hub == '/apps/' else T.GAMES_HUB
                # every page has an English and a Turkish version; each links to the versions in its own language
                en_page, tr_page = en_ver(url), tr_ver(url)
                out[en_page] = {'hub': hub, 'items': [[en_ver(u), ic, en_title(u), tr_title(u)] for ic, u in picks]}
                out[tr_page] = {'hub': tr_hub, 'items': [[tr_ver(u), ic, en_title(u), tr_title(u)] for ic, u in picks]}
    for group, ico, url, name, desc in T.TR_ONLY:  # only a Turkish page: links to its group, nothing links back
        g = [x for G_ in A.GROUPS if G_[1] == group for x in G_[5]] + [x for G_ in A.GROUPS if G_[1] != group for x in G_[5]]
        picks = [x for x in g if x[1].startswith('/')][:N]
        out[url] = {'hub': T.TOOLS_HUB, 'items': [[tr_ver(u), ic, en_title(u), tr_title(u)] for ic, u in picks]}
    lines = ['# make_related.py yazar; elle degistirmeyin.']
    for url in sorted(out):
        lines.append('%s:' % json.dumps(url))
        lines.append('  hub: %s' % json.dumps(out[url]['hub']))
        lines.append('  items:')
        for it in out[url]['items']:
            lines.append('    - %s' % json.dumps(it, ensure_ascii=False))
    text = '\n'.join(lines) + '\n'
    assert '{{' not in text and '{%' not in text
    path = os.path.join(A.REPO, '_data', 'related_tools.yml')
    old = io.open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text:
        io.open(path, 'w', encoding='utf-8', newline='\n').write(text)
        print('yazildi _data/related_tools.yml (%d sayfa)' % len(out))


if __name__ == '__main__':
    build()
