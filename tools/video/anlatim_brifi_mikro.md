# Ders videosu anlatım metni brifi

Bir ders videosu için Türkçe anlatım metni yazıyorsun. Video, Mikroişlemciler dersinin bir bölüm sunumunu slayt slayt gösterecek; sentez ses (Microsoft edge-tts, tr-TR-AhmetNeural) metni okuyacak. Adımlı slaytlarda her adım ayrı görüntüdür ve kendi metniyle okunur.

## Girdiler (repo kökü C:\Users\Sercan\Documents\GitHub\sercankulcu.github.io)
- `tools/video/build/mikro_chNN/slaytlar.txt` — sunumun her slaytı: başlık, metin; adımlı slaytlarda her adımın notu ve data-line (vurgulanan kod satırı), data-vars (değişkenler), data-stack (çağrı yığını), data-out (çıktı).
- `files/microprocessors/notlar/Bolum_NN_*_Ders_Notu.html` — bölümün ders notu (büyük HTML; Grep/Read ile ilgili kesimleri bul). Açıklamaları bu nota dayandır; slaytta olmayan ama notta olan bir iki açıklayıcı cümle eklenebilir.

## Çıktı
`tools/video/build/mikro_chNN/parca_K.json` dosyaları: K = 1, 2, 3 … her biri en çok 20 slayt, sırayla. Her dosya bir JSON dizisi, slayt başına bir öğe:
- Adımsız slayt: `{"slide": 3, "text": "..."}`
- Adımlı slayt ("adim kumesi: 1"): `{"slide": 8, "steps": ["...", "...", ...]}` — `steps` uzunluğu o slayttaki "--- Adim k" sayısına TAM eşit. İlk adımın metni slaytı kısaca tanıtır (ne izlenecek), sonra ilk adımı anlatır.

Bütün slaytlar (1'den sona) eksiksiz ve sırayla yer almalı.

## Üslup
- Yazar adını, üniversiteyi ya da "ben" diye anlatıcıyı söyleme ("Sunum ... tarafından hazırlandı", "Ben ..." yok); başlık slaytı yalnız dersi ve bölümü tanıtır.
- Düz, açıklayıcı ders kitabı Türkçesi; konuşma diline uygun ama retorik, vurgulu, "çarpıcı" cümle yok; çeviri kokan yapı yok. Öğretmen sınıfta sakin anlatıyormuş gibi. "En ilginç", "harika", "sihirli" gibi süsler yok.
- Adımsız slaytlar içeriğe göre 40–130 kelime. Başlık slaytı ve "Son" kısa.
- Adım metinleri 1–2 cümle, çoğunlukla 8–30 kelime: ekranda ne değişti, neden; değişken değerlerini ve karşılaştırmaları söyle.
- "Örnek Problemler", "Alıştırmalar", "Kendini Dene" gibi slaytlarda soruları çözme; ne istendiğini kısaca söyle, önce kendileri denesin.
- "Kaynaklar": yazar ve eser adlarını say, kısa.
- "Son": kısa, abartısız kapanış. Sonraki bölümün adını slaytta yazdığı gibi söyle.
- Etkileşimli simülasyon slaytları (slaytlar.txt'de düğmeler, giriş kutuları görünür): videoda yalnız başlangıç ekranı görünür. Ne simüle edildiğini ve ekranda neler olduğunu kısaca anlat, sunum sayfasında denemeye yönlendir; tıklama sonuçlarını anlatma.

## Ses motoru için yazım
- Sembol yok: → ≠ == <= >= < > // {} [] ; ⌊ ⌋ Σ √ × gibi. "null" yerine "boş"; "true/false" yerine "doğru/yanlış".
- Kod adlarını ayrık ve doğal oku: solCocuk → "sol çocuk", ekleBasa → "başa ekle" ya da "ekle başa metodu", ArrayList → "ArrayList" kalabilir. Kodu satır satır harfiyen okuma; ne yaptığını anlat.
- Karmaşıklık: O(1) → "sabit zamanda" ya da "1 mertebesinde", O(n) → "n mertebesinde", O(log n) → "log n mertebesinde", O(n²) → "n kare mertebesinde".
- Ondalık sayılar virgülle (0,5). Rakam kullanılabilir. Parantez kullanma. Formülleri sözle anlat.
- Türkçe karakterleri doğru yaz.

## Terimler
- Ders 8086 mimarisi ve emu8086 ile assembly. Slaytta geçen Türkçe terimleri aynen kullan: "yazmaç", "bayrak", "kesme", "yığın" (stack), "bellek gözü".
- Yazmaç adlarını harf harf ayır: AX → "A X", AL → "A L", SP → "S P", CS → "C S"; yazmaç sözcüğüyle: "A X yazmacı".
- On altılık sayılar: 0FFh ya da 0xFF → "on altılık F F"; 21h → "on altılık 21". İkilik sayıları rakam rakam yazabilirsin (birleştirme betiği 0/1 dizilerini "sıfır bir" diye açar).
- Komut adları büyük harfle kalabilir ama okunuşu doğal olsun: MOV → "MOV komutu", INT 21h → "on altılık 21 numaralı kesme". Köşeli parantezle bellek erişimini sözle anlat: "B X'in gösterdiği bellek gözü".
- Bayraklar: ZF → "sıfır bayrağı", CF → "elde bayrağı" (slaytta adı neyse onu kullan).

## Doğrulama
Bitirince Python ile denetle: her parca JSON olarak açılıyor; slayt numaraları 1..son eksiksiz ve sırayla; adımlı slaytlarda len(steps) slaytlar.txt'deki adım sayısına eşit; metinlerde yukarıdaki semboller yok. Python betiğini Bash heredoc ile değil, Write aracıyla scratch dosyasına yazıp çalıştır (heredoc Türkçe karakterleri bozabiliyor).

Son mesajında yalnız: yazdığın dosyalar, toplam kelime sayısı, denetimin sonucu.
