# Ders videosu anlatım metni brifi

Bir ders videosu için Türkçe anlatım metni yazıyorsun. Video, İşletim Sistemleri dersinin bir bölüm sunumunu slayt slayt gösterecek; sentez ses (Microsoft edge-tts, tr-TR-AhmetNeural) metni okuyacak. Adımlı slaytlarda her adım ayrı görüntüdür ve kendi metniyle okunur.

## Girdiler (repo kökü C:\Users\Sercan\Documents\GitHub\sercankulcu.github.io)
- `tools/video/build/os_chNN/slaytlar.txt` — sunumun her slaytı: başlık, metin; adımlı slaytlarda her adımın notu ve data-line (vurgulanan kod satırı), data-vars (değişkenler), data-stack, data-out (çıktı).
- `files/os/notlar/Bolum_NN_*_Ders_Notu.html` — bölümün ders notu (büyük HTML; Grep/Read ile ilgili kesimleri bul). Açıklamaları bu nota dayandır; slaytta olmayan ama notta olan bir iki açıklayıcı cümle eklenebilir.

## Çıktı
`tools/video/build/os_chNN/parca_K.json` dosyaları: K = 1, 2, 3 … her biri en çok 20 slayt, sırayla. Her dosya bir JSON dizisi, slayt başına bir öğe:
- Adımsız slayt: `{"slide": 3, "text": "..."}`
- Adımlı slayt ("adim kumesi: 1"): `{"slide": 8, "steps": ["...", "...", ...]}` — `steps` uzunluğu o slayttaki "--- Adim k" sayısına TAM eşit. İlk adımın metni slaytı kısaca tanıtır (ne izlenecek), sonra ilk adımı anlatır.

Bütün slaytlar (1'den sona) eksiksiz ve sırayla yer almalı.

## Üslup
- Yazar adını, üniversiteyi ya da "ben" diye anlatıcıyı söyleme ("Sunum ... tarafından hazırlandı", "Ben ..." yok); başlık slaytı yalnız dersi ve bölümü tanıtır.
- Düz, açıklayıcı ders kitabı Türkçesi; konuşma diline uygun ama retorik, vurgulu, "çarpıcı" cümle yok; çeviri kokan yapı yok. Öğretmen sınıfta sakin anlatıyormuş gibi. "En ilginç", "harika", "sihirli" gibi süsler yok.
- Adımsız slaytlar içeriğe göre 40–130 kelime. Başlık slaytı ve "Son" kısa.
- Adım metinleri 1–2 cümle, çoğunlukla 8–30 kelime: ekranda ne değişti, neden; değerleri ve karşılaştırmaları söyle.
- "Alıştırmalar", "Kontrol Soruları", "Kendini Dene" gibi slaytlarda soruları çözme; ne istendiğini kısaca söyle, önce kendileri denesin.
- "Kaynaklar": yazar ve eser adlarını say, kısa.
- "Son": kısa, abartısız kapanış. Sonraki bölümün adını slaytta yazdığı gibi söyle.
- Etkileşimli simülasyon slaytları (slaytlar.txt'de düğmeler, giriş kutuları görünür): videoda yalnız başlangıç ekranı görünür. Ne simüle edildiğini ve ekranda neler olduğunu kısaca anlat, sunum sayfasında denemeye yönlendir; tıklama sonuçlarını anlatma.

## Ses motoru için yazım
- Sembol yok: → ≠ == <= >= < > // {} [] ; × gibi. "NULL" yerine "boş işaretçi"; "true/false" yerine "doğru/yanlış".
- Kod ve sistem çağrısı adlarını doğal oku: fork, exec, waitpid, pthread_create → "p thread create", mmap → "m map", malloc → "malloc". Kodu satır satır harfiyen okuma; ne yaptığını anlat.
- Birimler sözle: 4 KiB → "4 kibibayt" ya da "4 kilobayt", ms → "milisaniye", µs → "mikrosaniye", ns → "nanosaniye", GB → "gigabayt". Onaltılı sayıları "onaltılı 1A" gibi oku ya da sözle anlat.
- Ondalık sayılar virgülle (0,5). Rakam kullanılabilir. Parantez kullanma. Formülleri sözle anlat.
- Türkçe karakterleri doğru yaz.

## Terimler
- Slaytta geçen terimleri aynen kullan: "senkronizasyon" (bu dersin terimi; "eş zamanlama" deme), "süreç", "iş parçacığı", "kilitlenme", "çizelgeleme", "bağlam değişimi", "sayfa hatası", "kritik bölge", "semafor", "veri yolu", "çekirdek", "kullanıcı alanı".
- Bu derste "yığın" = stack; heap için "heap" ya da "yığın bellek" değil, slayt nasıl diyorsa öyle.
- Kısaltmalar okunuşa göre ek alır: CPU'nun, İS'nin (işletim sistemi diye açabilirsin), TLB'de, DMA'nın, RAID'in, FCFS'te.

## Doğrulama
Bitirince Python ile denetle: her parca JSON olarak açılıyor; slayt numaraları 1..son eksiksiz ve sırayla; adımlı slaytlarda len(steps) slaytlar.txt'deki adım sayısına eşit; metinlerde yukarıdaki semboller yok. Python betiğini Bash heredoc ile değil, Write aracıyla scratch dosyasına yazıp çalıştır (heredoc Türkçe karakterleri bozabiliyor).

Son mesajında yalnız: yazdığın dosyalar, toplam kelime sayısı, denetimin sonucu.
