# game

Sitedeki tarayıcı oyunları. Jekyll bu dosyayı yok sayar (`_config.yml` → `exclude`).

## Klasörler

| Yer | İçerik | Elle düzenlenir mi? |
|---|---|---|
| `*.html` (bu klasör) | 32 oyunun **kaynak** sayfası. Her oyun ilk hangi dilde yazıldıysa o dilde: 17'si İngilizce, 15'i Türkçe (ön bilgideki `lang:`). | Evet |
| `tr/` | İngilizce yazılan 17 oyunun Türkçe **kopyası** | Hayır |
| `en/` | Türkçe yazılan 15 oyunun İngilizce **kopyası** | Hayır |
| `assets/` | Oyunların resim, ses, kelime listesi ve soru dosyaları; her oyunun kendi alt klasöründe | Evet |

Kopyaları `tools/make_tr_pages.py` yazar; her kopyanın ön bilgisinde kaynağı yazılıdır.
Bir oyunu değiştirmek için kaynağını düzenleyin, sonra:

```
python tools/make_tr_pages.py
```

Betik ikinci kez çalıştırıldığında hiçbir dosya yazmamalıdır.

## Adresler

Sayfanın adresi dosyanın yerinden değil, ön bilgideki `permalink` satırından gelir.
Kaynak sayfalar `/game/<ad>/` adresindedir; kopyalar `/game/tr/<ad>/` ya da
`/game/en/<ad>/` adresindedir. Bu adresler Google'da dizinli olduğu için değiştirilmez.

## assets/

| Klasör | Kullanan oyun |
|---|---|
| `car-race/` | Araba Yarışı: sayfa `-thumb` dosyalarını kullanır, büyük dosyalar orijinallerdir |
| `fast-reflex/` | Hızlı Refleks: hayvan resimleri (`/game/assets/fast-reflex/${ad}.webp`) |
| `coin/` | Yazı Tura: `coin-yazi.svg`, `coin-tura.svg`; eski fotoğraflar orijinal olarak saklanır |
| `hangman/` | Adam Asmaca: yedi çizim ve kelime listesi |
| `millionaire/` | Milyoner: Türkçe ve İngilizce sorular, doğru ve yanlış cevap sesleri |
| `words/` | Boggle, Tek Kelime, Kelime Arısı, Beş Harf, Altı Harf kelime listeleri |

## Denetim

- `python tools/check_site.py`: kopyaların güncel olduğunu da denetler.
- `python tools/check_fit.py`: oyunların dizüstü ve geniş ekranda kaydırmadan sığdığını ölçer.
