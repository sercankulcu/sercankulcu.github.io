# art

Tarayıcıda çizilen döngüsel sahneler. Jekyll bu dosyayı yok sayar (`_config.yml` → `exclude`).
Dosya yolu ve adlandırma kuralları `game/` ve `apps/` ile aynıdır (`game/README.md`).

## İki dizi

| Yer | Vitrin | Nasıl çizilir |
|---|---|---|
| `*.html` (bu klasör) | `/art/` (`_pages/art.md`) | Her sahnenin kendi yazılımsal çizicisi; 320×180 tampon (`cold-store`, `dry-ageing`, `punched-cards`, `hard-disk`, `hagi`, `teletext`, `coffeehouse`, `bakery`, `dolmus-in-the-rain`, `tailors-shop`: 480×270), sabit palet (28–82 renk), çıktı büyütülürken pikseller keskin kalır. 3B kitaplık, resim ya da video yok. |
| `webgl/*.html` | `/art/webgl/` (`_pages/art-webgl.md`) | three.js (import map ile `cdn.jsdelivr.net`, sürüm 0.170.0), tam çözünürlük, fiziksel tabanlı malzemeler |

İki dizide de ortak kurallar:

- Her kare yalnız zamana bağlıdır ve sahne **48 saniyede** kesintisiz döner (bütün hareketler `t mod 48` ile hesaplanır).
- Ses varsayılan olarak kapalıdır, WebAudio ile anında üretilir; kayıtlı ses dosyası yoktur.
  Ses tercihi sekme açık kaldıkça sahneden sahneye taşınır (`sessionStorage`, `art-sound`). Previous ya da Next ile gelinen sahne
  0. saniyeden, vitrinden açılan sahne ise kart görselinin anından başlar.
- Sahnelerin çoğu, beklenen bir şeyin gelmediği bir yeri gösterir; hareketi ışık ve hava yapar.

## Ortak kodlar (`assets/js/`)

| Dosya | Kullanan |
|---|---|
| `art-kit.js` | Bütün piksel sahneler: palet indirgeme, çizim tamponu, ışık ve renk geçişleri, oynatıcı kabuğu (`A.mount`) |
| `art-car.js` | Cars dizisi: sayfadaki `CAR` çizimini açar; kapı, ayna, far, direksiyon ve tekerlek durumunu saate göre birleştirir; arabanın yerini, gölgesini ve yansımasını verir. Arabalar `tools/art_cars.py` ile çizilir (fotoğraf hatlarından); çizimi orada değiştirip betiği çalıştırın (`python tools/art_cars.py opel-astra`; araba başına yaklaşık 2 dakika), `CAR` satırını elle düzeltmeyin |
| `art-jet.js` | Aircraft dizisinin on jeti (Spitfire ve Tiger Moth kendi çizicisini taşır): sayfadaki `JET` satırı uçağın küçük 3B modelidir (hareketli kanatçıklar, kapaklar, füze ve bombalar); betik onu canlı çizer, altındaki araziyi/denizi/bulutu geçirir, füze, bomba, işaret fişeği, buhar, alev ve dumanı yapar. Manevralar her sayfada `story: function (t, P, K)` içindedir. Modeller `tools/art_jets.py` ile gerçek ölçülerinden kurulur; `JET` satırını elle düzeltmeyin. Harita kenarları birleşir, kamera 48 saniyede tam sayıda harita geçer (`move`); su dalgalarının katsayıları 0,25'in katı olmalı |
| `retro-kit.js` | Eski bilgisayar dizisi (Computers): Disk Check, Blue Screen, Installing, Printing, Copying, Dialling, Defragmenting |
| `gl-player.js` | Bütün WebGL sahneleri: oynatıcı kabuğu (`mount`) |
| `gl-cat.js` | WebGL sahnelerinde yürüyen kedi (`makeCat(THREE, tüy, göz)` → `group`, `pose(yol, hız, kuyruk, bakış)`): Snow Under a Lamp, Autumn Courtyard, Library at Night, Village Fountain |

## Dalí galerisi (`/art/dali/`)

Ayrı bir sayfa: `_pages/art-dali.html`. **Hareketsiz** piksel resimler, her biri bir salon; Previous / Next, ok tuşları,
P / N ve parmakla kaydırma ile gezilir, adresteki `#ad` salonu tutar.

- Resimler `tools/art_dali/<ad>.py` ile çizilir (ortak takım `kit.py`; `python tools/art_dali/ciz.py <ad>`), çıktı `images/art/dali/<ad>.png`.
- Metinler `tools/art_dali/rooms/<ad>.json` içindedir; değişince `python tools/art_dali/make_rooms.py` sayfadaki salonları ve
  küçük resimleri yeniler. Salonları sayfada elle düzeltmeyin.
- Resimde **eserdeki nesneler ve yalnız onlar** bulunur; eserler telifli olduğu için (Dalí 1989'da öldü) yerleşim biraz değiştirilir,
  görsel indirilip izlenmez.

## Yeni sahne eklerken

1. **Dosya:** `art/<ad>.html` ya da `art/webgl/<ad>.html`; ad küçük harf, ASCII, tireli ve İngilizce,
   adres dosya yoluyla aynı (`permalink: /art/<ad>/`).
2. **Ön bilgi:** `layout: without-sidebar`, `title`, `description` (110–160 karakter), `permalink`,
   `header.image`, `excerpt`. Metinler İngilizce ve sayfalardaki İngiliz yazımıyla (`colours`).
3. **Önek:** Sayfanın CSS sınıfları ve JS kimlikleri başka sahnede kullanılmayan bir önek taşır
   (`kultabla-`, `bardak-`, `kahve-` gibi).
4. **Satır içi betik:** `//` yorum yok (`/* */` kullanılır), dosyanın hiçbir yerinde `{{` ya da `{%` yok,
   `:sözcük:` dizisi yok; bunlar canlı sayfayı bozar. Gölgelendiricide `#include <ad>` yerine
   `#include \x3cad>` yazılır: canlı sıkıştırma ` <col…` gibi başlangıçların önündeki boşluğu siler ve
   three.js satırı tanımaz. `check_site.py` bunu denetler.
5. **Kart görseli:**
   - Piksel: `images/art/<ad>.png`, 960×540; 320×180 kare 3 kat en yakın komşu ile büyütülür
     (yukarıdaki tabloda 480×270 yazan sahnelerin kartları 2 kat büyütülür).
     PNG asıl dosyadır (sahne sayfasının `header.image`'ı ve paylaşım görseli). `/art/` kartı
     `images/art/<ad>.webp`'yi yükler; onu `python tools/make_art_webp.py` PNG'den kayıpsız WebP olarak
     üretir (yarı boyut, pikseller birebir aynı). Betik güncel dosyalara dokunmaz.
   - WebGL: `images/art/webgl/<ad>.webp` (kart ve sayfa başlığı) ve `<ad>.png` (paylaşım görseli, `og_image`).
6. **Vitrine yerleştirme:**
   - `/art/` on üç başlıktan birine girer: Outside, Underwater, Rooms, Still lifes, Portraits, At the butcher's, Computers, Cars, Aircraft, Radar, Air defence, Tanks, Helicopters.
     Grubun içinde sahne saatine göre (sahnedeki saat satırı, ör. `04:10`) şafaktan gece dörde sıralanır.
     Uçaklar numara sırasındadır; numarasız pervaneli uçaklar (Spitfire, Tiger Moth) sondadır. Araba ve uçak sahnelerinin başlığı tam model adıdır (F-16 Fighting Falcon), saat başlığa yazılmaz.
   - `/art/webgl/` dört başlıktan oluşur (Outside, On and under water, Indoors, Space); her başlık kendi içinde saate göre sıralıdır.
7. **Previous / Next satırı:** Sayfaya boş `<nav class="art-nav"></nav>` konur;
   `python tools/make_art_nav.py` onu vitrindeki kart sırasından doldurur (baş ve son birbirine bağlıdır).
   Sıra ya da başlık değişince yeniden çalıştırılır; elle yazılmaz. P ve N tuşları aynı bağlantılara gider.
8. **Sahne metni:** Gezinme satırının altında `<div class="art-note">`, iki kısa paragraf, 55–105 kelime, İngilizce.
   İlk cümle merak uyandırır, resimde görüneni sıralamaz; gerçek bilgi kaynaktan doğrulanır, anı uydurulmaz.
   Sahnedeki bir ana götüren süre `<button class="art-at" type="button" data-t="31">0:31</button>` ile yazılır;
   sahnenin zamanlaması değişirse metindeki süre de değişir.
9. **Kırıntı yolu** otomatik: sahne sayfalarında başlıkla aynı hizada durur
   (`_includes/breadcrumbs.html`); `/art/webgl/` vitrininde gizlidir (`hide_breadcrumbs: true`).
10. **Denetim:** `python tools/check_site.py` 0 hata, 0 uyarı vermelidir.
