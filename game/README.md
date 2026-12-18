# game

Sitedeki tarayıcı oyunları. Jekyll bu dosyayı yok sayar (`_config.yml` → `exclude`).
Aynı kurallar `apps/` için de geçerlidir (`apps/README.md`).

## Klasörler

| Yer | İçerik | Elle düzenlenir mi? |
|---|---|---|
| `*.html` (bu klasör) | 32 oyunun **kaynak** sayfası. Her oyun ilk hangi dilde yazıldıysa o dilde: 17'si İngilizce, 15'i Türkçe (ön bilgideki `lang:`). | Evet |
| `tr/` | İngilizce yazılan 17 oyunun Türkçe **kopyası** | Hayır |
| `en/` | Türkçe yazılan 15 oyunun İngilizce **kopyası** | Hayır |
| `assets/<sayfa>/` | Bir oyunun resim, ses ve veri dosyaları; klasör adı oyun sayfasının dosya adıyla aynı | Evet |
| `assets/words/` | Birden çok oyunun paylaştığı kelime listeleri | Evet |

Kopyaları `tools/make_tr_pages.py` yazar; her kopyanın ön bilgisinde kaynağı yazılıdır.
Bir oyunu değiştirmek için kaynağını düzenleyin, sonra:

```
python tools/make_tr_pages.py
```

Betik ikinci kez çalıştırıldığında hiçbir dosya yazmamalıdır.

## Adlandırma kuralları

1. **Dosya yolu = adres.** `game/hangman.html` → `/game/hangman/`, `game/tr/dort-tas.html` →
   `/game/tr/dort-tas/`. Ön bilgideki `permalink` bu kuralı izler.
2. **Yayındaki adresler değiştirilmez.** Oyunlar Google'dan ziyaretçi alır; adres değişirse
   sıralama sıfırlanır. Bu yüzden eski adlar (`connectfour`, `fastreflex`, `yazitura`,
   `turkiye-cografya-quiz`) olduğu gibi kalır.
3. **Yeni sayfalarda ad:** küçük harf, yalnız ASCII, sözcükler arasında tire (`connect-four`).
   Kaynak sayfanın adı İngilizcedir (Türkçe yazılan oyunlarda da: `hangman`); Türkçe kopyanın
   adı Türkçe (`dort-tas`), İngilizce kopyanınki İngilizcedir (`five-letters`).
4. **Yardımcı dosyalar** sayfanın yanına değil `assets/<sayfa adı>/` altına konur. Sayfa ile
   aynı adlı bir klasör (`game/hangman/`) sayfanın adresiyle çakışır, kullanılmaz.
5. **Dosya adları** da küçük harf ve tireli olur; içeriği söyler (`correct-answer.mp3`,
   `words-five-letters.json`), sürüm ya da tarih taşımaz.
6. **Küçük kopyalar** `-thumb` ekiyle adlandırılır (`bugatti-thumb.webp`); sayfa küçük kopyayı
   kullanır, orijinal aynı klasörde saklanır. Sıkıştırılmış ses gibi türevler de ekle ayrılır
   (`-64k.mp3`).
7. **Kullanılmayan dosya** tutulmaz; yalnız küçültülmüş kopyası kullanılan orijinal görseller saklanır.

## assets/

| Klasör | Kullanan oyun |
|---|---|
| `car-race/` | Araba Yarışı: sayfa `-thumb` dosyalarını kullanır, büyük dosyalar orijinallerdir |
| `fastreflex/` | Hızlı Refleks: hayvan resimleri (`/game/assets/fastreflex/${ad}.webp`) |
| `yazitura/` | Yazı Tura: `coin-yazi.svg`, `coin-tura.svg`; eski fotoğraflar orijinal olarak saklanır |
| `hangman/` | Adam Asmaca: yedi çizim ve kelime listesi |
| `millionaire/` | Milyoner: Türkçe ve İngilizce sorular, doğru ve yanlış cevap sesleri |
| `words/` | Boggle, Tek Kelime, Kelime Arısı, Beş Harf, Altı Harf kelime listeleri |

## Denetim

- `python tools/check_site.py`: kopyaların güncel olduğunu da denetler.
- `python tools/check_fit.py`: oyunların dizüstü ve geniş ekranda kaydırmadan sığdığını ölçer.
