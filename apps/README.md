# apps

Sitedeki tarayıcı araçları. Jekyll bu dosyayı yok sayar (`_config.yml` → `exclude`).
Klasör düzeni ve adlandırma kuralları `game/` ile aynıdır; ayrıntılar `game/README.md` içinde.

## Klasörler

| Yer | İçerik | Elle düzenlenir mi? |
|---|---|---|
| `*.html` (bu klasör) | Araçların **kaynak** sayfaları; hepsi İngilizce yazıldı | Evet |
| `tr/` | Bütün araçların Türkçe **kopyaları** (`tools/make_tr_pages.py` yazar) | Hayır |
| `assets/<sayfa>/` | Bir aracın resim, ses ve veri dosyaları; klasör adı araç sayfasının dosya adıyla aynı | Evet |

Bir aracı değiştirmek için kaynağını düzenleyin, sonra:

```
python tools/make_tr_pages.py
python tools/make_app_pages.py
```

İkinci betik `/apps/` ve `/apps/tr/` vitrin sayfalarını yeniden yazar. İki betik de ikinci kez
çalıştırıldığında hiçbir dosya yazmamalıdır.

## assets/

| Klasör | Kullanan araç |
|---|---|
| `password-generator/` | Şifre Oluşturucu: parola cümleleri için EFF kelime listesi |
| `tarot-reader/` | Tarot: 22 kart ve arka yüz; sayfa `-thumb` kopyaları gösterir, büyükler orijinaldir |
| `mantra/` | Mantra: simge ve fon müziği (`-64k.mp3`, sıkıştırılmış sürüm) |

## Adresler

Dosya yolu adresle aynıdır (`apps/pdf-merger.html` → `/apps/pdf-merger/`). Yayındaki adresler
değiştirilmez; Tarot'un eski `/apps/tarot/tarot-reader/` adresi gibi zorunlu bir taşımada eski adres
`redirect_from` ile yeni adrese yönlendirilir; yeni araçlar küçük harf, ASCII ve tireli İngilizce adla eklenir, Türkçe kopyaların
adı Türkçedir (`pdf-birlestir`).
