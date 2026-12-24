# game

Sitedeki tarayıcı oyunları. Jekyll bu dosyayı yok sayar (`_config.yml` → `exclude`).
Aynı kurallar `apps/` için de geçerlidir (`apps/README.md`).

## Klasörler

İngilizce sayfaların hepsi bu klasörde, Türkçe sayfaların hepsi `tr/` altındadır. Her oyunun
iki sayfası vardır: ilk hangi dilde yazıldıysa o dildeki **kaynak** ve öbür dildeki **kopya**.

| Yer | İçerik | Elle düzenlenir mi? |
|---|---|---|
| `*.html` (bu klasör) | İngilizce yazılan 19 oyunun **kaynağı** ve Türkçe yazılan 15 oyunun İngilizce **kopyası** | Kaynaklar evet, kopyalar hayır |
| `tr/*.html` | Türkçe yazılan 15 oyunun **kaynağı** ve İngilizce yazılan 19 oyunun Türkçe **kopyası** | Kaynaklar evet, kopyalar hayır |
| `assets/<sayfa>/` | Bir oyunun resim, ses ve veri dosyaları; klasör adı oyunun İngilizce sayfasının dosya adıyla aynı | Evet |
| `assets/words/` | Birden çok oyunun paylaştığı kelime listeleri | Evet |

Kopyaları `tools/make_tr_pages.py` yazar; her kopyanın ön bilgisinin ilk satırı kaynağını söyler
(`# tools/make_tr_pages.py writes this copy of game/tr/adam-asmaca.html …`). Türkçe kopyaların
adları `tools/tr_pages.py`'de, İngilizce kopyalarınki `tools/en_pages.py`'dedir.
Bir oyunu değiştirmek için kaynağını düzenleyin, sonra:

```
python tools/make_tr_pages.py
```

Betik ikinci kez çalıştırıldığında hiçbir dosya yazmamalıdır.

## Adlandırma kuralları

1. **Dosya yolu = adres.** `game/hangman.html` → `/game/hangman/`, `game/tr/adam-asmaca.html` →
   `/game/tr/adam-asmaca/`. Ön bilgideki `permalink` bu kuralı izler.
2. **Dil adresten belli olur.** İngilizce sayfa `/game/<ad>/`, Türkçe sayfa `/game/tr/<ad>/`
   adresindedir; sayfada dil düğmesi yoktur. Ön bilgide İngilizce sayfa `lang: en`, Türkçe sayfa
   `lang: tr` taşır; kopyalarda `ui_lang` arayüzü o dilde açar. İki sayfa birbirini `hreflang` ile gösterir.
3. **Ad:** küçük harf, yalnız ASCII, gerekirse sözcükler arasında tire. İngilizce sayfanın adı
   İngilizce (`connect-four`, `hangman`), Türkçe sayfanınki Türkçedir (`dort-tas`, `adam-asmaca`).
4. **Yayındaki adres değişirse eski adres yönlendirilir.** Eski adres, içeriği taşıyan sayfanın ön
   bilgisine `redirect_from` ile yazılır (aşağıdaki liste). Başka bir sayfanın adresi olan eski adres
   yönlendirilemez; yönlendirme o sayfanın adresiyle çakışır.
5. **Yardımcı dosyalar** sayfanın yanına değil `assets/<İngilizce sayfanın adı>/` altına konur. Sayfa ile
   aynı adlı bir klasör (`game/hangman/`) sayfanın adresiyle çakışır, kullanılmaz.
6. **Dosya adları** da küçük harf ve tireli olur; içeriği söyler (`correct-answer.mp3`,
   `words-five-letters.json`), sürüm ya da tarih taşımaz.
7. **Küçük kopyalar** `-thumb` ekiyle adlandırılır (`bugatti-thumb.webp`); sayfa küçük kopyayı
   kullanır, orijinal aynı klasörde saklanır. Sıkıştırılmış ses gibi türevler de ekle ayrılır
   (`-64k.mp3`).
8. **Kullanılmayan dosya** tutulmaz; yalnız küçültülmüş kopyası kullanılan orijinal görseller saklanır.
9. **Paylaşım kartları** (`images/games/<ad>.jpg`) eski sayfa adlarını taşır (`connectfour.jpg`,
   `yazitura.jpg`); adları `tools/make_game_pages.py` içindeki `GROUPS`'ta yazılıdır, değiştirilmez.

## Yönlendirmeler (2026-12 taşıması)

Aralık 2026'da İngilizce sayfalar bu klasöre, Türkçe sayfalar `tr/` altına toplandı; `en/` kaldırıldı.

- Adı değişen İngilizce kaynaklar: `/game/connectfour/` → `/game/connect-four/`, `fastreflex` →
  `fast-reflex`, `flagquiz` → `flag-quiz`, `mathmaster` → `math-master`, `squid` →
  `red-light-green-light`, `tictactoe` → `tic-tac-toe`, `yazitura` → `coin-flip`.
- İngilizce kopyalar `/game/en/<ad>/` adresinden `/game/<ad>/` adresine geçti; yönlendirmeyi
  `tools/make_tr_pages.py` her kopyaya kendisi yazar (`tools/en_pages.py` → `OLD_PREFIX`).
- Türkçe kaynaklar `/game/<eski ad>/` adresinden `/game/tr/<Türkçe ad>/` adresine geçti:
  `fiveletters` → `bes-harf`, `flappy-bird` → `floppy-kus`, `oneword` → `bir-kelime`,
  `sixletters` → `alti-harf`, `spellbee` → `kelime-petegi`, `turkiye-cografya-quiz` →
  `tr/turkiye-cografya-quiz`, `wish-solitaire` → `dilek-tut`.
- Sekiz oyunda eski Türkçe adres artık İngilizce sayfanın adresidir, yönlendirme yoktur; Türkçe
  sayfa `hreflang` ile bulunur: `battleship` (`tr/amiral-batti`), `boggle` (`tr/harf-avi`),
  `emoji-quiz` (`tr/emoji-quiz`), `hangman` (`tr/adam-asmaca`), `millionaire` (`tr/milyoner`),
  `pixar-color-millionaire` (`tr/pixar-renk-milyoneri`), `sliding-puzzle` (`tr/kaydirmali-bulmaca`),
  `strands` (`tr/tema-avi`).

## assets/

| Klasör | Kullanan oyun |
|---|---|
| `car-race/` | Artık hiçbir oyun kullanmıyor: Araba Yarışı arabaları ve engelleri sayfada kodla çizer (`PICTURES`); buradakiler eski resimlerin orijinalleridir |
| `fast-reflex/` | Fast Reflex: hayvan resimleri (`/game/assets/fast-reflex/${ad}.webp`) |
| `coin-flip/` | Coin Flip: `coin-yazi.svg`, `coin-tura.svg`; eski fotoğraflar orijinal olarak saklanır |
| `hangman/` | Adam Asmaca (`tr/adam-asmaca.html`): kelime listesi (çizim sayfadaki SVG) |
| `millionaire/` | Milyoner (`tr/milyoner.html`): Türkçe ve İngilizce sorular, doğru ve yanlış cevap sesleri |
| `words/` | Harf Avı, Bir Kelime, Kelime Peteği, Beş Harf, Altı Harf kelime listeleri |

## Denetim

- `python tools/check_site.py`: kopyaların güncel olduğunu da denetler.
- `python tools/check_fit.py`: kaynak sayfaların dizüstü ve geniş ekranda kaydırmadan sığdığını ölçer.
