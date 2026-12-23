# Üç dersteki değişiklikler (2026-12-23)

Türkçe dosyaların son yayımlanan sürümü ile çalışma kopyası arasındaki metin farkları. İngilizce dosyalarda aynı düzeltmeler yapıldı.


## Mikroişlemciler (87 değişiklik)

### Bolum 01 01 Giris Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … 64 bitlik dönemde Core 2 1,2–3 GHz aralığında çalışır. Birinci nesil Core i7 2,66–3,33 GHz, Core i5 2,4–3,6 GHz, Core i3 … | … 64 bitlik dönemde Core 2 1,2–3,33 GHz aralığında çalışır. Birinci nesil Core i7 2,66–3,33 GHz, Core i5 2,66–3,6 GHz, Core i3 … |
| … gösterdiği 010Bh adresindeki sözcüğü (0123h) bir bellek okuma yol döngüsüyle getirir ve işlemcinin içindeki … | … gösterdiği 010Bh adresindeki sözcüğü (0123h) bellekten okur ve işlemcinin içindeki … |
| Yaz. Sonuç ikinci bir yol döngüsüyle belleğe geri yazılır: sayi = 012Ah. | Yaz. Sonuç belleğe geri yazılır: sayi = 012Ah. 010Bh tek bir adres olduğu için okuma da yazma da ikişer yol döngüsü sürer; çift adreste birer döngü yeterdi. |
| … 1.1.19: 64 bitlik Intel mikroişlemcileri. Saat aralıkları birinci nesil masaüstü ve mobil modellere göredir. | … 1.1.19: 64 bitlik Intel mikroişlemcileri. Core i saat aralıkları birinci nesil masaüstü modellere göredir. |
| 1,2–3 GHz | 1,2–3,33 GHz |
| … komut + 32 KB veri), 2–4 MB paylaşımlı L2; sürümler: Duo, Quad, … | … komut + 32 KB veri), 2–6 MB paylaşımlı L2 (Duo); sürümler: Duo, Quad, … |
| 2,4–3,6 GHz | 2,66–3,6 GHz |
| 80386 (1985) Intel'in ilk 32 bitlik mikroişlemcisidir. Çoklu görevi (multitasking) … | 80386 (1985) x86 ailesinin ilk 32 bitlik işlemcisidir. Çoklu görevi (multitasking) … |
| Intel'in ilk çift çekirdekli masaüstü işlemcisi 2005'te çıkan Pentium D'dir. Bu işlemcide iki çekirdeğin L2 … | Intel'in ilk çift çekirdekli masaüstü işlemcileri 2005'te çıkan Pentium Extreme Edition 840 ve Pentium D'dir. Bu işlemcilerde iki çekirdeğin L2 … |

### Bolum 01 01 Giris (Sunum)

| Eski | Yeni |
|---|---|
| Core 2: 1,2 – 3 GHz | Core 2: 1,2 – 3,33 GHz |
| Core i5 (1. nesil): 2,4 – 3,6 GHz | Core i5 (1. nesil): 2,66 – 3,6 GHz |
| RISC-V (açık kaynak komut kümesi) | RISC-V (açık standart komut kümesi) |
| … BIU, 010Bh adresindeki sözcüğü (0123h) bir bellek okuma döngüsüyle geçici yazmaca getirir. | … BIU, 010Bh adresindeki sözcüğü (0123h) bellekten okuyup geçici yazmaca getirir. |
| 3 · Yaz: sonuç ikinci bir yol döngüsüyle belleğe geri yazılır: sayi = 012Ah. Bir komut = 2 bellek erişimi. | 3 · Yaz: sonuç belleğe geri yazılır: sayi = 012Ah. Bir komut = 2 bellek erişimi (adres tek olduğu için her biri 2 yol döngüsü). |
| 1,2 – 3 GHz | 1,2 – 3,33 GHz |
| 2,4 – 3,6 GHz | 2,66 – 3,6 GHz |
| Saat aralıkları 1. nesil masaüstü/mobil modellere göredir. | Core i saat aralıkları 1. nesil masaüstü modellere göredir. |
| Intel'in ilk 32 bitlik mikroişlemcisi. | x86 ailesinin ilk 32 bitlik işlemcisi. |
| Intel'in ilk çift çekirdekli masaüstü işlemcisi 2005'teki Pentium D'dir (çekirdeklerin … | Intel'in ilk çift çekirdekli masaüstü işlemcileri 2005'teki Pentium Extreme Edition 840 ve Pentium D'dir (çekirdeklerin … |

### Bolum 01 02 Sayi Sistemleri Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … çıkar. Tek bit değişimi, geçişlerin elektriksel gürültüye ve zamanlama farklarına karşı … | … çıkar. Tek bit değişimi, geçişlerin zamanlama farklarına karşı … |

### Bolum 01 02 Sayi Sistemleri (Sunum)

| Eski | Yeni |
|---|---|
| … dönüştürücüler ve Karnaugh haritalarında kullanılır; elektriksel gürültüye karşı dayanıklıdır. | … dönüştürücüler ve Karnaugh haritalarında kullanılır; geçiş anındaki okuma hatasını önler. |

### Bolum 02 01 8086 Mimarisi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … 64 bite büyüdü, saat hızları binlerce kat arttı. Yine … | … 64 bite büyüdü, saat hızları yaklaşık bin kat arttı. Yine … |
| … yüzlerce saat turu sürer. Ayrı önden getirme ve çözme birimleri 80286 ile ortaya çıktı; … | … yüzlerce saat turu sürer. Ayrı çözme birimi 80286, ayrı önden getirme birimi 80386 ile ortaya çıktı; … |

### Bolum 02 01 8086 Mimarisi (Sunum)

| Eski | Yeni |
|---|---|
| … (mikrokod ROM'u ile) yapılır. Ayrı önden getirme ve çözme birimleri 80286 ile ortaya çıkar. | … (mikrokod ROM'u ile) yapılır. Ayrı çözme birimi 80286, ayrı önden getirme birimi 80386 ile ortaya çıkar. |

### Bolum 02 02 8086 Yazmaclari Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … istasyonu gibi çalışır. Bu kuralın tek istisnası dizgi komutlarıdır. MOVSB bir baytı … | … istasyonu gibi çalışır. Bu kuralın istisnaları dizgi komutları ile bellek işlenenli PUSH ve POP'tur. MOVSB bir baytı … |
| … bayrak yazmacının tamamını yığına taşır. TF yalnız PUSHF/POPF ile değiştirilebilir. | … bayrak yazmacının tamamını yığına taşır. TF'yi doğrudan değiştiren komut yoktur; yığın üzerinden, POPF ile (ya da IRET'in yüklediği bayraklarla) değişir. |

### Bolum 03 01 Programlama Dilleri Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … çözmek için önce assembly dilleri (1950'ler), ardından FORTRAN (1957) … | … çözmek için önce assembly dilleri (1940'ların sonu), ardından FORTRAN (1957) … |
| … atama onu yaratır. C sürümünde 15 satır tutan iş … | … atama onu yaratır. C sürümünde 14 satır tutan iş … |
| Python, Ruby, PHP, Perl, … | Python, JavaScript, Ruby, PHP, Perl, … |
| Java, C#, JavaScript (V8) | Java, C# |
| C sürümü 15 satırdır ve her … | C sürümü 14 satırdır ve her … |

### Bolum 03 01 Programlama Dilleri (Sunum)

| Eski | Yeni |
|---|---|
| C'nin üst kümesi; … | Büyük ölçüde C'nin üst kümesi; … |
| C sürümünde 15 satır gereken iş … | C sürümünde 14 satır gereken iş … |

### Bolum 03 02 Assembly Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … satırlarda hata verir. emu8086 ise bu biçimleri kabul eder; derlenen kod öykünücüde çalışır, ama gerçek bir 8086'da işlemci bu baytları tanımaz. … | … satırlarda hata verir. emu8086 ise ikisini de kabul eder. SHL AX, 2'yi iki SHL AX, 1 olarak derler; PUSH 5 öykünücüde çalışır, ama gerçek bir 8086 bu baytları tanımaz. … |

### Bolum 03 02 Assembly (Sunum)

| Eski | Yeni |
|---|---|
| … geçerlidir. MASM 8086 için derlerken hata verir; emu8086 kabul eder, ama bu kod gerçek bir 8086'da … | … geçerlidir. MASM 8086 için derlerken ikisinde de hata verir. emu8086 ikisini de kabul eder: SHL AX, 2'yi iki SHL AX, 1 olarak derler; PUSH sabit ise gerçek bir 8086'da … |

### Bolum 04 02 Degiskenler Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … hatası değil, bir donanım kuralıdır. 8086'nın hiçbir veri taşıma komutu iki bellek işleneni almaz. Komut biçiminde yalnız bir ModR/M alanı vardır ve bu alan en çok bir bellek işleneni tanımlayabilir. Bellekten belleğe taşıma her zaman bir yazmaç üzerinden iki komutla yapılır. | … hatası değil, bir donanım kuralıdır. MOV iki bellek işleneni almaz. Komut biçiminde yalnız bir ModR/M alanı vardır ve bu alan en çok bir bellek işleneni tanımlayabilir. MOV ile bellekten belleğe taşıma bir yazmaç üzerinden iki komutla yapılır. Bir bloğu doğrudan taşıyan MOVSB ve MOVSW dizgi komutlarında adresler komutta yazılmaz, örtük olarak DS:SI ve ES:DI'dan alınır. |
| DOS satır girişi tamponu (AH = 0Ah) | PSP'deki komut satırı (80h: uzunluk, 81h'den sonra metin) |
| … bitlik bir yakın işaretçi, uzak DD dizi ise bağıl konum ve kesimden oluşan 32 bitlik bir uzak işaretçi tanımlar. | … bitlik bir yakın işaretçi, uzak DW dizi, 0 ise bağıl konum ve kesimden oluşan 32 bitlik bir uzak işaretçi için yer ayırır. .EXE programında bu uzak DD dizi diye yazılır ve kesimi yükleyici doldurur; .COM'da kesim sözcüğünü program çalışırken yazar. |
| … ; 010Fh, içi 010Bh uzak DD dizi ; bağıl konum … | … ; 010Fh, içi 010Bh uzak DW dizi, 0 ; bağıl konum … |
| … konum (0B 01), sonra kesim değeri. emu8086'nın yükleme kesiminde bu baytlar 0B 01 00 07'dir. | … konum (0B 01), sonra kesim için ayrılan sözcük (00 00). Program MOV uzak+2, DS komutunu çalıştırınca bu baytlar emu8086'nın yükleme kesiminde 0B 01 00 07 olur. |
| … tek seferde yüklenir. LDS SI, uzak düşük sözcüğü SI'ya, yüksek sözcüğü DS'ye yazar; LES DI, uzak aynı işi DI ve ES için yapar. uzak'ta 0B 01 00 07 baytları durduğuna göre LDS SI, uzak sonrası SI = 010Bh, … | … tek seferde yüklenir. LDS SI, DWORD PTR uzak düşük sözcüğü SI'ya, yüksek sözcüğü DS'ye yazar; LES DI, DWORD PTR uzak aynı işi DI ve ES için yapar. Kesim sözcüğü yazıldıktan sonra uzak'ta 0B 01 00 07 baytları durur; LDS komutundan sonra SI = 010Bh, … |
| Bellekten belleğe taşıma yoktur; değer bir … | Bellekten belleğe MOV yoktur; değer bir … |

### Bolum 04 02 Degiskenler (Sunum)

| Eski | Yeni |
|---|---|
| DOS satır girişi tamponu (AH = 0Ah) | PSP'deki komut satırı (80h: uzunluk, 81h: metin) |
| DD ile tanımlanan uzak işaretçi bağıl konum ve kesimi birlikte tutar; LDS SI, uzak ya da LES DI, uzak ile tek komutta yüklenir. | Uzak işaretçi bağıl konum ve kesimi birlikte tutar. .COM'da kesim ancak yüklemede belli olur: önce MOV uzak+2, DS, sonra LDS SI, DWORD PTR uzak. |

### Bolum 05 01 Kesmeler Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … kuran örnekleri bu yüzden tip 60h, 61h ve 90h'yi kullanır. Kullanılan bir tipin, … | … kuran örnekleri bu yüzden tip 60h ve 61h'yi kullanır. Bir örnekteki 90h ise IBM'in BASIC yorumlayıcısına ayırdığı 86h–F0h aralığındadır; BASIC çalışmadığı sürece boştur. Kullanılan bir tipin, … |
| … öneki hatırlar. REP ES: MOVSB gibi iki önekli bir komut kesilirse dönüşte kesim öneki kaybolur … | … öneki hatırlar. REP ES: MOVSB (F3 26 A4) gibi iki önekli bir komut kesilirse dönüşte yalnız komuta en yakın önek, yani ES: geçerli kalır. REP kaybolduğu için bir bayt daha kopyalanır ve kopyalama CX sıfırlanmadan biter. Önekler ES: REP sırasıyla yazılırsa bu kez kesim öneki kaybolur … |
| Tip seçimi. 90h, PC'de BIOS'un ve DOS'un kullanmadığı bir tiptir. Vektörü 90h × … | Tip seçimi. 90h'yi PC'de BIOS ve DOS kullanmaz; bu tip BASIC yorumlayıcısına ayrılan aralıktadır ve BASIC çalışmadığı sürece boştur. Vektörü 90h × … |

### Bolum 05 01 Kesmeler (Sunum)

| Eski | Yeni |
|---|---|
| … kalan CX kadar sürer. 8086 yalnızca bir öneki hatırlar: REP ES: MOVSB kesilirse ES: öneki kaybolur, bu yüzden böyle … | … kalan CX kadar sürer. 8086 dönüşte yalnızca komuta en yakın öneki hatırlar: REP ES: MOVSB (F3 26 A4) kesilirse REP kaybolur ve kopyalama yarım kalır; bu yüzden böyle … |

### Bolum 06 Aritmetik Mantik ve Kaydirma Komutlari Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … olamaz: ADD DS, AX geçersizdir; DS yalnız MOV, PUSH ve POP ile değiştirilir. | … olamaz: ADD DS, AX geçersizdir; DS'ye yeni değer MOV, POP ya da LDS ile yüklenir. |
| Bölümün sığıp sığmayacağı bölmeden önce kolayca sınanır. Bayt … | İşaretsiz bölmede (DIV) bölümün sığıp sığmayacağı önceden kolayca sınanır. Bayt … |
| … yazılır. emu8086 bu biçimi kabul eder, ama ürettiği kod gerçek bir 8086'da çalışmaz. 8086, CL'deki sayıyı … | … yazılır. emu8086 bu biçimi kabul eder ve tek komut yerine art arda 1'lik kaydırmalar üretir; MASM ise 8086 için derlerken hata verir. 8086, CL'deki sayıyı … |
| … clear tens byte of bcd xor ah, ah ; adjust result … | … clear tens byte of bcd (MOV keeps AF for AAA) mov ah, 0 ; adjust result … |
| xor ah, ah | mov ah, 0 |
| 32 E4 | B4 00 |
| ? | 0 |
| XOR AH, AH satırının amacı, AAA'nın AH'ye ekleyeceği eldeyi temiz bir onlar basamağına yazmaktır. Bu satır olmasaydı … | MOV AH, 0 satırının amacı, AAA'nın AH'ye ekleyeceği eldeyi temiz bir onlar basamağına yazmaktır. Burada XOR AH, AH kullanılmaz: XOR AF'yi bozar, oysa AAA, ADD'in kurduğu AF'ye bakar. 9 + 8 = 11h'de düşük nibble 1'dir ve düzeltme gerektiğini yalnız AF = 1 gösterir. Bu satır olmasaydı … |
| … 0 (bölme hatası) üretir. AX ve bayraklar değişmez; denetim kesme hizmetine … | … 0 (bölme hatası) üretir. AX değişmez, durum bayrakları tanımsızdır. İşlemci bayrakları, CS'yi ve IP'yi yığına iter ve denetim kesme hizmetine … |

### Bolum 06 Aritmetik Mantik ve Kaydirma Komutlari (Sunum)

| Eski | Yeni |
|---|---|
| … sığmaz → yine INT 0. Kural: sözcük bölmede DX … | … sığmaz → yine INT 0. Kural (işaretsiz DIV): sözcük bölmede DX … |
| … = 0: onlar basamağı temizlendi. AX = 000Eh. | … = 0: onlar basamağı temizlendi. MOV bayrakları değiştirmez; AAA, ADD'in kurduğu AF'yi görür. |
| … 1 sonucun negatif olduğunu, 7'nin −3'ün 10'a tümleyeni olduğunu söyler. | … 1 sonucun negatif olduğunu, 7'nin 3'ün 10'a tümleyeni (10 − 3) olduğunu söyler. |

### Bolum 07 Akis Kontrolu Ders Notu (Not)

| Eski | Yeni |
|---|---|
| 8086 JMP komutunun dört biçimini tanır. Hangisinin … | 8086 JMP komutunun altı biçimini tanır. Hangisinin … |
| — | dolaylı uzak, bellek (JMP DWORD PTR [BX]) ⏎ FF 2F ⏎ 2–4 ⏎ 1 MB\'ın her yeri ⏎ CS ve IP ⏎ 24 + EA |
| … yürütme 08000h fiziksel adresinden sürer. Bu, başka bir kesime geçmenin tek yoludur ve kesimler arası (intersegment) atlama diye anılır. | … yürütme 08000h fiziksel adresinden sürer. Başka bir kod kesimine yapılan bu atlamaya kesimler arası (intersegment) atlama denir. Uzak CALL, RETF, INT ve IRET de CS'yi değiştirir. |
| … kodunun son biti değiştirilerek bulunur. Klasik assembler'lar (örneğin 8086 kipindeki MASM) menzil dışı bir Jcc görünce “relative jump out of range” hatası verir ve dönüşümü programcıya bırakır. emu8086'nın assembler'ı ise aynı dönüşümü kendisi yapar ve bir … | … kodunun son biti değiştirilerek bulunur. Eski assembler'lar (örneğin MASM 5.1 ve öncesi) menzil dışı bir Jcc görünce “relative jump out of range” hatası verir ve dönüşümü programcıya bırakır. MASM 6 ve sonrası bu dönüşümü varsayılan olarak kendisi yapar. emu8086'nın assembler'ı da aynı dönüşümü yapar ve bir … |
| … sıfırı azaltır ve FFFFh yapar; dış döngü 5 yerine on binlerce kez döner. Çiftin yalnız birini … | … sıfırı azaltır ve FFFFh yapar; iç döngü CX'i her turda yeniden 0 yaptığı için dış döngü hiç bitmez. Çiftin yalnız birini … |

### Bolum 07 Akis Kontrolu (Sunum)

| Eski | Yeni |
|---|---|
| Hedef daha uzaktaysa assembler hata verir. Çözüm: koşulu ters çevirip … | Hedef daha uzaktaysa assembler ya hata verir ya da komutu dönüştürür. Dönüşüm: koşulu ters çevirip … |
| emu8086 bu dönüşümü kendisi yapar: menzil dışı Jcc'yi ters koşullu kısa atlama ve JMP çiftine çevirir; MASM gibi assembler'lar ise hata verir. | emu8086 ile MASM 6 ve sonrası bu dönüşümü kendisi yapar: menzil dışı Jcc'yi ters koşullu kısa atlama ve JMP çiftine çevirir; eski MASM sürümleri hata verir. |

### Bolum 08 01 Yigin (Sunum)

| Eski | Yeni |
|---|---|
| … bir yere atar. CS yalnızca RETF, IRET, uzak JMP/CALL ile birlikte değişir. | … bir yere atar. CS yalnızca IP ile birlikte değişir: INT, IRET, RETF, uzak JMP/CALL. |
| … yazmaç çifti ve kesim yazmaçları için çalışır. | … yazmaç çifti ve kesim yazmaçları (CS hariç) için çalışır. |

### Bolum 08 02 Prosedurler Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … onu FFFFh yapar ve döngü neredeyse hiç bitmez. Birinci … | … onu FFFFh yapar ve döngü hiç bitmez. Birinci … |

### Bolum 08 02 Prosedurler (Sunum)

| Eski | Yeni |
|---|---|
| … = 0 olur, LOOP onu FFFFh yapıp neredeyse sonsuz dönerdi. | … = 0 olur, LOOP onu her turda FFFFh yapar ve döngü hiç bitmezdi. |

### Bolum 09 01 Makrolar Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … yerde. Makro 900 bayt, prosedür yaklaşık 300 + 9 bayt tutar. Sıralamanın … | … yerde. Makro 900 bayt, prosedür 301 + 9 = 310 bayt tutar. Sıralamanın … |

### Bolum 09 01 Makrolar (Sunum)

| Eski | Yeni |
|---|---|
| … → makro 900 bayt, prosedür 300 + 9 bayt: açıkça prosedür. | … → makro 900 bayt, prosedür 301 + 9 = 310 bayt: açıkça prosedür. |

### Bolum 09 02 emu8086 inc Kutuphanesi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … girdiği sayıyı sayaç olarak kullanırdı. Kullanıcı 0 girerse LOOP CX'i FFFFh'ye indirir ve döngü 65.535 kez daha döner. | … girdiği sayıyı sayaç olarak kullanırdı. Her turda CX'e yeni girilen sayı yazılacağı için döngü üç turda bitmez; ancak kullanıcı 1 girdiğinde, yani LOOP CX'i 0 yapınca biterdi. |

### Bolum 10 01 8086 Pinleri Ders Notu (Not)

| Eski | Yeni |
|---|---|
| 8284A'ya 30 MHz'lik bir … | 8284A-1'e 30 MHz'lik bir … |

### Bolum 10 01 8086 Pinleri Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … = 1000 ns sürdü; READY iki Tw boyunca 0 kalsaydı 1200 ns. | … = 1000 ns sürdü; READY ilk Tw'de de 0 örneklenseydi ikinci bir Tw eklenir, döngü 1200 ns sürerdi. |
| 8284A saat üretecine 30 … | 8284A-1 saat üretecine 30 … |

### Bolum 10 02 Aygit Kontrolu Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … çağrıdan sonra AX'teki değere güvenmez. Gerçek PC'de bu hizmet zamanlayıcı yongasının kesmesiyle ölçülür ve süresi işlemcinin hızından bağımsızdır. … | … çağrıdan sonra AX'teki değere güvenmez. Bu hizmet AT ve sonraki PC'lerde vardır; ilk PC ve XT'de CF = 1 döner. Süre yaklaşık 976 µs'lik adımlarla ölçülür ve işlemcinin hızından bağımsızdır. … |
| … 0 ; tur sayacı next\_step: wait: in al, 7 test al, 10000000b jz wait mov al, [bx][si] … | … 0 ; tur sayacı next\_step: bekle: in al, 7 test al, 10000000b jz bekle mov al, [bx][si] … |
| wait: in al, 7 | bekle: in al, 7 |
| jz wait | jz bekle |
| wait: in al, 7 | bekle: in al, 7 |
| jz wait | jz bekle |
| … 4 ms gecikme mov cx, 1000 loop $ ret … | … 4 ms gecikme mov cx, 1122 loop $ ret … |

### Bolum 10 02 Aygit Kontrolu (Sunum)

| Eski | Yeni |
|---|---|
| BIOS işlevi INT 15h, AH … | BIOS işlevi (AT ve sonrası) INT 15h, AH … |
| next\_step: wait: in al, 7 test al, 10000000b jz wait mov al, [bx][si] … | next\_step: bekle: in al, 7 test al, 10000000b jz bekle mov al, [bx][si] … |
| … 10 ms gecikme mov cx, 2500 loop $ ret … | … 10 ms gecikme mov cx, 2806 loop $ ret … |

## C ile Programlama (574 değişiklik)

### Hafta 01 Bilgisayarlar ve Arac Zinciri (Not)

| Eski | Yeni |
|---|---|
| … önemlidir: bir yazmaç bir değer tutar ve kendine ait bir adı yoktur. C'de int count … | … önemlidir: bir yazmaç bir değer tutar, ama bellek adresi yoktur; C'deki değişken adı da yazmaca ait değildir. C'de int count … |
| … gcc -o hello hello.c dört ayrı programı sırayla çalıştırır ve her birinin … | … gcc -o hello hello.c dört aşamayı sırayla yürütür ve her birinin … |

### Hafta 01 Bilgisayarlar ve Arac Zinciri (Sunum)

| Eski | Yeni |
|---|---|
| … gözü. Bir yazmaç değer tutar, adı yoktur. int count … | … gözü. Bir yazmaç değer tutar, ama bellek adresi yoktur. int count … |
| Tek bir komut, dört ayrı programı sırayla çalıştırır. | Tek bir komut, dört aşamayı sırayla yürütür. |
| … Windows'ta dosya hello.exe olur ve hello.exe olarak çalıştırılır. | … Windows'ta dosya hello.exe olur ve .\hello.exe ile çalıştırılır. |
| … çevrimini yineler; yazmaçlar değer tutar, adları yoktur. | … çevrimini yineler; yazmaçlar değer tutar, bellek adresleri yoktur. |

### Hafta 02 Tarihce Standartlar ve Derleme (Not)

| Eski | Yeni |
|---|---|
| … sürücü program gibi davranır: dört ayrı programı sırayla çalıştırır ve ara dosyaları … | … sürücü program gibi davranır: dört aşamayı sırayla yürütür ve ara dosyaları … |
| … C, çıktısı assembly dilidir. Tür denetiminin, en iyilemenin ve tanıların tamamı bu aşamada yapılır. | … C, çıktısı assembly dilidir. Tür denetimi ve en iyileme bu aşamada yapılır; tanıların çoğu da buradan gelir. |
| … c17 aynı değildir. GCC'nin varsayılanı -std=gnu17'dir; bu, C17 artı GNU eklentileri demektir. Bu eklentilere dayanan kod sizde sorunsuz derlenir, başka bir derleyici kullanan birinde ise derlenmez. Standardı açıkça belirtilirse sorun ileride anlaşılması zor bir hata raporu olarak değil, bugün bir derleme hatası olarak görülür. | … c17 aynı değildir. GCC'nin varsayılanı GCC 14'e kadar -std=gnu17, GCC 15'ten itibaren -std=gnu23'tür; ikisi de ilgili standart artı GNU eklentileri demektir. Bu eklentilere dayanan kod sizde sorunsuz derlenir, başka bir derleyici kullanan birinde ise derlenmez. -std=c17 yalnızca standartla çelişen eklentileri (örneğin typeof) kapatır; öbür eklentiler için uyarıyı -pedantic verir. İkisi birlikte kullanılırsa sorun ileride anlaşılması zor bir hata raporu olarak değil, bugün derlemede görülür. |

### Hafta 02 Tarihce Standartlar ve Derleme (Sunum)

| Eski | Yeni |
|---|---|
| gcc -o hello hello.c dört ayrı programı sırayla çalıştırır ve ara dosyaları … | gcc -o hello hello.c dört aşamayı sırayla yürütür ve ara dosyaları … |
| Tür denetimi, en iyileme ve tanıların hepsi burada yapılır. | Tür denetimi ve en iyileme burada yapılır; tanıların çoğu da buradan gelir. |
| GCC varsayılanı-std=gnu17C17 artı GNU eklentileri. Bu eklentilere dayanan … | GCC varsayılanı-std=gnu17C17 artı GNU eklentileri; GCC 15'ten itibaren -std=gnu23. Bu eklentilere dayanan … |
| Bu ders-std=c17Standart C17. Eklentiye dayanan kod daha ilk derlemede uyarı ya da hata verir. | Bu ders-std=c17Standart C17. typeof gibi standartla çelişen eklentiler kapanır; öbür eklentiler için uyarıyı -pedantic verir. |
| Standardı açıkça belirtmek, ileride anlaşılması zor bir hata raporunu bugün görülen bir derleme hatasına çevirir. | Standart açıkça belirtilip -pedantic de eklenirse sorun ileride bir hata raporu olarak değil, bugün derlemede görülür. |

### Hafta 03 Program Yapisi ve Uslup (Not)

| Eski | Yeni |
|---|---|
| … printf("%d\n", 3.5) tanımsız davranıştır: printf kendisine geçirilen değerden int boyutunda bir parça okur ve anlamsız bir değer yazdırır; sonuç daha da … | … printf("%d\n", 3.5) tanımsız davranıştır: printf bir int bekler, değeri yanlış yerden okuyup anlamsız bir sayı yazdırabilir; sonuç daha da … |

### Hafta 03 Program Yapisi ve Uslup Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| Soru 8: main'deki Üç Kusur | Soru 8: main'deki Dört Kusur |
| … derleyicilerde derlenir ve adı yazdırır. Üç yanlışını bulun ve … | … derleyicilerde derlenir ve adı yazdırır. Dört yanlışını bulun ve … |
| — | 4. Açılan dosya hiç kapatılmaz; olağan yolda fclose(in) çağrılmalıdır. |

### Hafta 05 Degiskenler Turler ve Sabitler (Not)

| Eski | Yeni |
|---|---|
| … birçok yaygın sözcüğü zaten kullanır; index ya da time … | … birçok yaygın sözcüğü zaten kullanır; remove ya da time … |
| C değişkenleri kendiliğinden sıfırlamaz. … | C yerel değişkenleri kendiliğinden sıfırlamaz. … |
| … 3.14f yazmak onu float yapar. Modern işlemciler çift duyarlılıkla hesap yapmakta zorlanmaz. Bu yüzden float hız kazandırmaz, yalnızca bellek kazandırır; buna karşılık anlamlı … | … 3.14f yazmak onu float yapar. Tek tek hesaplarda float ile double arasında çoğunlukla belirgin bir hız farkı yoktur. float'ın yararı büyük dizilerde görülür: yarı kadar bellek kullanır ve vektör komutları bir seferde iki kat öğe işler; buna karşılık anlamlı … |
| … verir. Fonksiyon değil işleçtir ve derleme zamanında hesaplanır. | … verir. Fonksiyon değil işleçtir ve (C99'un değişken uzunluklu dizileri dışında) derleme zamanında hesaplanır. |
| … the standard actually guarantees --"); puts("char at least -127 … | … the standard actually guarantees --"); puts("signed char at least -127 … |
| types.c:52:5: warning: 'uninitialized' is … | types.c:50:5: warning: 'uninitialized' is … |

### Hafta 05 Degiskenler Turler ve Sabitler (Sunum)

| Eski | Yeni |
|---|---|
| ÇakışmaKütüphanenin kullandığı yaygın sözcüklerindex ya da time … | ÇakışmaKütüphanenin kullandığı yaygın sözcüklerremove ya da time … |
| … double'dır; 3.14f onu float yapar. Modern işlemciler çift duyarlılıkla hesap yapar; bu nedenle float hız değil bellek kazandırır ve anlamlı basamakların yarısını … | … double'dır; 3.14f onu float yapar. Tek tek hesaplarda hız farkı azdır; float büyük dizilerde bellek ve vektör komutlarında hız kazandırır, ama anlamlı basamakların yarısını … |
| … bildirir. Fonksiyon değil, işleçtir ve derleme zamanında hesaplanır. | … bildirir. Fonksiyon değil, işleçtir ve (C99'un değişken uzunluklu dizileri dışında) derleme zamanında hesaplanır. |
| … the standard actually guarantees -- char at least … | … the standard actually guarantees -- signed char at least … |

### Hafta 06 Islecler ve Ifadeler (Not)

| Eski | Yeni |
|---|---|
| Bu uyarıların hepsi … | GCC, 1 &lt;&lt; 2 + 3 satırı için de parantez önerir. Bu uyarıların hepsi … |

### Hafta 07 Tur Donusumleri (Not)

| Eski | Yeni |
|---|---|
| … farklıysa işaretli olan işaretsize dönüştürülür. | … farklıysa işaretli olan işaretsize dönüştürülür. İşaretli türün sırası daha yüksek olup işaretsiz türün bütün değerlerini tutamıyorsa da ortak tür işaretsizdir: -1L &lt; 1u, 64 bitlik Linux'ta 1, Windows'ta 0 verir. |
| … kurala uygun davranmıştır; hata programdadır. Derlemenin hiçbir uyarı vermeden bitmesi de bundandır. | … kurala uygun davranmıştır; hata programdadır. Kod geçerli C olduğu için derlenir; -Wextra ise bu karşılaştırma için uyarı verir. |
| void \*'ı türlü bir işaretçiye dönüştürmek için (30. hafta). | Bayt düzeyinde işaretçi aritmetiği için void \*'ı char \*'a dönüştürmek (30. hafta). |
| … çıkar. 10¹⁵ dolayındaki değerlerde ise hiçbir çift eşit … | … çıkar. 10¹⁵ dolayındaki değerlerde ise birbirinden farklı hiçbir çift eşit … |
| … = fabs(a - b); if (diff &lt;= DBL\_EPSILON) { /\* handles a == b and both near zero \*/ return true; } double scale = fmax(fabs(a), fabs(b)); return diff &lt;= relative … | … = fabs(a - b); if (a == b \|\| diff &lt;= DBL\_EPSILON) { /\* equal, or both near zero \*/ return true; } double scale = fmax(fabs(a), fabs(b)); return isfinite(diff) && diff &lt;= relative … |
| … 1e-9 dolayında bir değer uygundur. Uzun bir hesaplamada … | … 1e-9 dolayında bir değer uygundur. a == b sınaması iki eşit sonsuzu da kapsar; isfinite ise bir sonsuzun sonlu bir sayıya yakın çıkmasını önler. Uzun bir hesaplamada … |
| 8Çalışılmış örnek: uyarısız derlenen iki hata | 8Çalışılmış örnek: hata vermeden derlenen iki kusur |
| … = fabs(a - b); if (diff &lt;= DBL\_EPSILON) { return true; } double scale = fmax(fabs(a), fabs(b)); return diff &lt;= relative … | … = fabs(a - b); if (a == b \|\| diff &lt;= DBL\_EPSILON) { return true; } double scale = fmax(fabs(a), fabs(b)); return isfinite(diff) && diff &lt;= relative … |
| undefined reference to 'fabs' | undefined reference to 'lround' |
| NaN içeren her karşılaştırma yanlıştır; &lt;, > ve == için de durum aynıdır. Bu yüzden bir … | NaN ile yapılan &lt;, >, &lt;=, >= ve == karşılaştırmaları yanlıştır. Bu yüzden bir … |

### Hafta 07 Tur Donusumleri (Sunum)

| Eski | Yeni |
|---|---|
| … küçük olup olmadığını sorar. Yanıt hayırdır; kodun hiçbir uyarı olmadan derlenmesinin nedeni de budur. | … küçük olup olmadığını sorar. Yanıt hayırdır. Kod geçerli C olduğu için derlenir; -Wextra ise bu karşılaştırma için uyarı verir. |
| void \*'ı türlü bir işaretçiye dönüştürmek (30. hafta). | Bayt düzeyinde işaretçi aritmetiği için void \*'ı char \*'a dönüştürmek (30. hafta). |
| 10¹⁵ civarındaki değerlerHiçbir çift eşit çıkmaz: … | 10¹⁵ civarındaki değerlerBirbirinden farklı hiçbir çift eşit çıkmaz: … |
| Uyarısız Derlenen İki Hata · convert.c | Hata Vermeden Derlenen İki Kusur · convert.c |
| Uyarısız Derlenen İki Hata · convert.c | Hata Vermeden Derlenen İki Kusur · convert.c |
| Uyarısız Derlenen İki Hata · Adım adım … | Hata Vermeden Derlenen İki Kusur · Adım adım … |
| == bit örüntülerini karşılaştırır ve örüntüler farklıdır. | == iki değeri tam olarak karşılaştırır; saklanan değer 1.0 değildir. |
| Değişkenler panelinde 17 anlamlı basamak gösterilir; bu, herhangi iki … | Değişkenler panelinde virgülden sonra 20 basamak gösterilir; iki double'ı ayırt etmeye 17 anlamlı basamak yeter; bu, herhangi iki … |
| Uyarısız Derlenen İki Hata · convert.c | Hata Vermeden Derlenen İki Kusur · convert.c |
| Uyarısız Derlenen İki Hata | Hata Vermeden Derlenen İki Kusur |
| NaN içeren her karşılaştırma yanlıştır. Karşılaştırma fonksiyonu … | NaN ile yapılan &lt;, >, &lt;=, >= ve == karşılaştırmaları yanlıştır. Karşılaştırma fonksiyonu … |

### Hafta 07 Tur Donusumleri Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … 0 ve 0; NaN ile her karşılaştırma yanlıştırD)Karşılaştırmalar tanımsızdır ve … | … 0 ve 0; NaN ile &lt;, >, &lt;=, >= ve == karşılaştırmaları yanlıştırD)Karşılaştırmalar tanımsızdır ve … |
| İlk sınama eşit değerleri ve ikisi de sıfıra çok yakın olan değerleri karşılar; bu durumda göreli bir sınama başarısız olurdu. Aksi hâlde izin … | İlk sınama eşit değerleri (iki eşit sonsuz dâhil) ve ikisi de sıfıra çok yakın olan değerleri karşılar; bu durumda göreli bir sınama başarısız olurdu. isfinite, bir sonsuzun sonlu bir sayıya yakın çıkmasını önler. Aksi hâlde izin … |

### Hafta 08 Bicimli Girdi ve Cikti (Not)

| Eski | Yeni |
|---|---|
| %f/%e'den hangisi kısaysa o | üsse göre %f ya da %e biçimi; sondaki sıfırlar atılır |
| … davranıştır. printf("%d", 3.14) çağrısında printf, bir double değerin bitlerinden int boyutunda bir parçayı okur. printf("%s", 42) çağrısında … | … davranıştır. printf("%d", 3.14) çağrısında printf, int argümanın bulunması gereken yeri okur ve orada ne varsa onu basar. printf("%s", 42) çağrısında … |
| … bile, takılmamalı ve boşa dönmemelidir. | … bile, takılmamalı ve boşa dönmemelidir. Bir sınır kalır: int'e sığmayan bir sayıda scanf("%d") davranışı tanımsızdır; 23. haftadaki fgets ve strtol ikilisi bunu da yakalar. |
| … return false; } continue; } if (!discard\_line()) { /\* remove the trailing newline and anything after the number \*/ return false; } if (value &lt; … | … return false; } continue; } discard\_line(); /\* remove the trailing newline and anything after the number \*/ if (value &lt; … |
| … scanf hemen EOF döndürür ve yalnızca 0 değerine bakan bir döngü hiç … | … scanf hemen EOF döndürür ve sonuç 1 olmadıkça yeniden deneyen bir döngü hiç … |

### Hafta 08 Bicimli Girdi ve Cikti (Sunum)

| Eski | Yeni |
|---|---|
| %f ve %e'den kısa olanı | Üsse göre %f ya da %e biçimi; sondaki sıfırlar atılır |
| printf("%d", 3.14) çağrısında printf, bir double değerin bitlerinden int boyutunda bir parça okur. | printf("%d", 3.14) çağrısında printf, int argümanın bulunması gereken yeri okur ve orada ne varsa onu basar. |
| … takılmamalı ya da boşa dönmemelidir. | … takılmamalı ya da boşa dönmemelidir. Bir sınır kalır: int'e sığmayan bir sayıda scanf("%d") davranışı tanımsızdır; 23. haftadaki fgets ve strtol ikilisi bunu da yakalar. |
| … scanf hemen EOF döndürür ve yalnızca 0'ı denetleyen bir döngü hiç … | … scanf hemen EOF döndürür ve sonuç 1 olmadıkça yeniden deneyen bir döngü hiç … |
| Yalnızca 0'ı denetlemek | EOF'u ayrı ele almamak |
| … de derlenir, çünkü bunlar uyarıdır. -Wall olmadan hiçbir ileti alınmaz. | … de derlenir, çünkü bunlar uyarıdır. GCC bu iletileri yalnızca -Wall ile verir; Clang -Wall olmadan da verir. |

### Hafta 08 Bicimli Girdi ve Cikti Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … EOF) { return false; } if (!discard\_line()) { return false; } if (got == … | … EOF) { return false; } discard\_line(); if (got == … |

### Hafta 09 Kosul Deyimleri (Not)

| Eski | Yeni |
|---|---|
| … Bu geçerli C kodudur; hatayı yalnızca -Wall bildirir. 2003'te Linux çekirdeğine … | … Bu geçerli C kodudur; hatayı ancak derleyici uyarıları bildirir (GCC'de -Wall gerekir). 2003'te Linux çekirdeğine … |
| … fail" hatası da bu biçimdeydi. MISRA C ve CERT C kuralları dahil birçok üslup kılavuzu bu yüzden artık istisnasız küme parantezi ister. | … fail" hatası da bu biçimdeydi. Birçok üslup kılavuzu bu yüzden her zaman küme parantezi ister; MISRA C bunu zorunlu tutar, CERT C önerir. |

### Hafta 09 Kosul Deyimleri (Sunum)

| Eski | Yeni |
|---|---|
| Bu geçerli C kodudur; hatayı yalnızca -Wall bildirir. | Bu geçerli C kodudur; hatayı ancak derleyici uyarıları bildirir (GCC'de -Wall gerekir). |
| Atlanan Küme Parantezleri ve Üç Hatanın Çaresi | Atlanan Küme Parantezleri ve Çaresi |
| … fail” hatası bu biçimdeydi. MISRA C ve CERT C kurallarının istisnasız küme parantezi istemesinin nedeni de budur. | … fail” hatası bu biçimdeydi. MISRA C'nin küme parantezini zorunlu tutmasının, CERT C'nin de önermesinin nedeni budur. |
| switch'ten yalnızca break (ya da kapanış küme parantezi) çıkarır. 'A' değeri iki … | Yeni bir case etiketi switch'ten çıkarmaz; bunun için break (ya da return) gerekir. 'A' değeri iki … |
| Dört hatadan üçü ek bir çaba gerekmeden yakalanır. Dördüncüsü tümüyle geçerli C … | Hataların çoğu ek bir çaba gerekmeden yakalanır; kaçının yakalandığı derleyiciye bağlıdır. Sıralama hatası ise tümüyle geçerli C … |

### Hafta 09 Kosul Deyimleri Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| Bu switch, -std=c17 ile derlenmez; ayrıca case'lerinden birinde … | Bu switch geçerli C17 kodu değildir (-pedantic-errors ile derlenmez); ayrıca case'lerinden birinde … |
| … 1: int x = 5; bir hatadır. Case gövdesini küme … | … 1: int x = 5; geçerli değildir; yeni derleyiciler yalnızca uyarabilir. Case gövdesini küme … |

### Hafta 10 Donguler ve Akis Denetimi (Not)

| Eski | Yeni |
|---|---|
| … == NULL) goto close\_in; … close\_in: fclose(in); fail: … | … == NULL) goto close\_in; … fclose(in); return buf; /\* success \*/ close\_in: fclose(in); fail: … |

### Hafta 10 Donguler ve Akis Denetimi (Sunum)

| Eski | Yeni |
|---|---|
| … noktalı virgül zorunludur; yoksa derleyici sonraki deyimi döngünün parçası olarak okumaya çalışır. | … noktalı virgül zorunludur; yoksa derleyici sözdizimi hatası verir ve hatayı çoğu zaman sonraki satırda gösterir. |

### Hafta 10 Donguler ve Akis Denetimi Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … /\* ... work ... \*/ close\_in: fclose(in); fail: … | … /\* ... work ... \*/ fclose(in); return buf; /\* success: the caller frees buf \*/ close\_in: fclose(in); fail: … |

### Hafta 11 Fonksiyonlar (Not)

| Eski | Yeni |
|---|---|
| Argüman bir double olarak geçirilir ama bir int olarak okunur, dönüş değeri de bir int olarak yorumlanırdı. Sonuç anlamsızdır ve C89'da bunun için hiçbir tanı mesajı verilmezdi. C89'un getirdiği en büyük güvenlik iyileştirmesi bu sorunu gidermesidir; modern derleyiciler artık … | Derleyici fonksiyonun int döndürdüğünü varsayar, argümanı da denetlemezdi; dönen double, int olarak okunur ve sonuç anlamsız olurdu. Sonuç anlamsızdır ve C89'da bunun için hiçbir tanı mesajı verilmezdi. C89 bu denetimi mümkün kılan prototipleri getirdi, C99 da örtük bildirimi dilden çıkardı; modern derleyiciler artık … |
| Aşağıdaki program çalışıyor. Puanları okuyor, istatistik hesaplıyor ve … | Aşağıdaki program çalışıyor. Bir dizideki puanlardan istatistik hesaplıyor ve … |

### Hafta 11 Fonksiyonlar (Sunum)

| Eski | Yeni |
|---|---|
| Argüman double olarak geçirilir ama int olarak okunur, dönüş değeri de int olarak yorumlanırdı: C89'da hiçbir tanı mesajı olmadan anlamsız bir sonuç. | Derleyici fonksiyonun int döndürdüğünü varsayar, argümanı da denetlemezdi; dönen double, int olarak okunur ve sonuç anlamsız olurdu. C89'da hiçbir tanı mesajı verilmezdi. |

### Hafta 12 Diziler (Not)

| Eski | Yeni |
|---|---|
| Genellikle before ya da after'dan biri 0 olur; hangisi olacağı derleyicinin yığını nasıl düzenlediğine bağlıdır. Çalışma zamanında hata, uyarı ya da çökme görülmez. Program, baktığınız kodda adı hiç geçmeyen bir değişkeni sessizce bozmuştur. | before ya da after 0 olabilir, ya da görünürde hiçbir şey değişmeyebilir; bu, derleyicinin yığını nasıl düzenlediğine bağlıdır. Çalışma zamanında hata, uyarı ya da çökme görülmez. Program, baktığınız kodda adı hiç geçmeyen bir değişkeni sessizce bozmuş olabilir. |
| … of thread T0 at offset 52 in frame 'small' (line 112) &lt;== Memory access at offset 52 overflows this variable | … of thread T0 at offset 48 in frame 'small' (line 112) &lt;== Memory access at offset 48 overflows this variable |

### Hafta 12 Diziler (Sunum)

| Eski | Yeni |
|---|---|
| … 12 / 4 = 3. Geriye doğru dolaşmanın bedeli 5. haftadaki geri … | … 12 / 4 = 3. size\_t kullanmanın bedeli, 5. haftadaki geri … |
| Notta before ya da after'dan biri genellikle 0 olur; hangisi olacağı yığının düzenine bağlıdır. … | before ya da after 0 olabilir, ya da görünürde hiçbir şey değişmeyebilir; bu, yığının düzenine bağlıdır. … |

### Hafta 13 Isaretcilere Giris (Not)

| Eski | Yeni |
|---|---|
| — | 🕹️ İşaretçi ve Bellek Simülatörü adresleri, yığını ve heap'i kısa programlar üzerinde satır satır gösterir. |
| İkincisi işaretçiyi 5 numaralı … | İkincisi derlenmez; eski derleyiciler yalnızca uyarır ve işaretçiyi 5 numaralı … |

### Hafta 13 Isaretcilere Giris (Sunum)

| Eski | Yeni |
|---|---|
| İkincisi işaretçiyi 5 adresine … | İkincisi derlenmez; eski derleyiciler yalnızca uyarır ve işaretçiyi 5 adresine … |

### Hafta 14 Dizgiler ve Karakterler (Not)

| Eski | Yeni |
|---|---|
| … yapan yalnızca C++'tır); bu yüzden tek koruma const'ın programcı tarafından yazılmasıdır. | … yapan yalnızca C++'tır); bu yüzden dilin sunduğu tek koruma const'ın programcı tarafından yazılmasıdır (GCC ve Clang'da -Wwrite-strings de uyarır). |
| … harcanan bir iştir. Fonksiyon 1970'lerde sabit genişlikli veri tabanı alanları için tasarlanmıştır; güvenlik … | … harcanan bir iştir. Fonksiyon 1970'lerde dizin girdilerindeki dosya adları gibi sabit uzunluklu alanlar için tasarlanmıştır; güvenlik … |
| … en çok size bayt yazar, çıktıyı her zaman … | … en çok size bayt yazar, size sıfır değilse çıktıyı her zaman … |
| … --- a safe copy, which the library does not provide … | … --- a safe copy, which standard C does not provide … |

### Hafta 14 Dizgiler ve Karakterler (Sunum)

| Eski | Yeni |
|---|---|
| … nedenle const'ın programcı tarafından yazılması tek korumadır. | … nedenle const'ın programcı tarafından yazılması dilin sunduğu tek korumadır (GCC ve Clang'da -Wwrite-strings de uyarır). |
| … Fonksiyon 1970'lerde güvenlik için değil, sabit genişlikli veri tabanı alanları için tasarlanmıştır. | … Fonksiyon 1970'lerde güvenlik için değil, dizin girdilerindeki dosya adları gibi sabit uzunluklu alanlar için tasarlanmıştır. |
| … çok size bayt yazar ve çıktıyı her zaman … | … çok size bayt yazar ve size sıfır değilse çıktıyı her zaman … |
| Kütüphanede kesilmeyi bildiren güvenli bir kopyalama fonksiyonu yoktur; "%s" ile snprintf … | Standart C kütüphanesinde kesilmeyi bildiren güvenli bir kopyalama fonksiyonu yoktur (POSIX 2024'te strlcpy vardır); "%s" ile snprintf … |

### Hafta 14 Dizgiler ve Karakterler Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … bu yüzden onu yazdırmak dizginin "quick"ten sonraki kısmını gösterir. | … bu yüzden onu yazdırmak dizginin "quick" ile başlayan kısmını gösterir. |

### Hafta 15 Isaretci Aritmetigi ve Diziler (Not)

| Eski | Yeni |
|---|---|
| Herhangi iki işaretçi, NULL … | Uyumlu türden herhangi iki işaretçi, NULL … |
| … adres hesabı pahalıydı. Modern derleyiciler güç azaltma (strength reduction) uygular ve iki biçim için de aynı makine kodunu üretir. Bu, 2. haftada … | … adres hesabı pahalıydı. Modern derleyiciler iki biçim için de eşdeğer makine kodu üretir: eleman başına bir yükleme ve bir toplama. Bu, 2. haftada … |
| … total; } /\* Pointer style: identical machine code on any modern compiler. \*/ … | … total; } /\* Pointer style: equivalent machine code on a modern compiler. \*/ … |
| İndeks ve işaretçi biçiminin aynı derlendiğini doğrulamak | İndeks ve işaretçi biçiminin eşdeğer derlendiğini doğrulamak |
| gcc -std=c17 -O2 -S ptrmath.c -o ptrmath.s sed … | sed 's/^static long sum\_/long sum\_/' ptrmath.c > ptrmath\_ext.c gcc -std=c17 -O2 -S ptrmath\_ext.c -o ptrmath.s sed … |
| … ile x86-64 üzerinde iki gövde genellikle komut komut özdeştir. Derleyici ikisini de aynı döngü olarak tanır ve aynı kodu üretir. Bu yüzden hangisi … | … ile x86-64 üzerinde iki gövde çoğu zaman aynıdır. Clang ise indeksli döngüde ölçekli adresleme, öteki döngüde ilerleyen bir işaretçi kullanır; eleman başına yapılan iş yine aynıdır. Bu yüzden hangisi … |
| Daha az okunaklı kod, özdeş çıktı | Daha az okunaklı kod, aynı hız |
| Assembly çıktısını karşılaştırın; fark çıkmayacaktır. | Assembly çıktısını karşılaştırın; eleman başına yapılan iş aynıdır. |
| … beş yılda çıkmış derleyicilerde hayır. Güç azaltma, indeksli biçimi aynı adres aritmetiğine çevirir ve üretilen assembly genellikle özdeştir; bunu gcc -O2 … | … beş yılda çıkmış derleyicilerde hayır. Derleyici iki biçim için de eleman başına aynı işi yapan bir döngü üretir; bunu gcc -O2 … |

### Hafta 15 Isaretci Aritmetigi ve Diziler (Sunum)

| Eski | Yeni |
|---|---|
| Modern derleyiciler güç azaltma (strength reduction) uygular: her biri beş komut, eleman başına bir yükleme ve bir toplama. GCC x86-64 üzerinde genellikle komut komut özdeş gövdeler üretir. | Modern derleyicilerde iki döngü eşdeğerdir: her biri beş komut, eleman başına bir yükleme ve bir toplama. Clang indeksli döngüde ölçekli adresleme kullanır; GCC ise güç azaltma (strength reduction) ile çoğu zaman iki döngüyü aynı koda çevirir. |
| … gcc -std=c17 -O2 -S ptrmath.c. | … gcc -std=c17 -O2 -S ptrmath.c. Önce iki fonksiyondan static kaldırılmalıdır; yoksa main'in içine yerleştirilirler. |
| sum\_pointerİşaretçi biçimi; modern derleyicilerde aynı makine kodu. | sum\_pointerİşaretçi biçimi; modern derleyicilerde eşdeğer makine kodu. |
| … 4 at 0x7ffd... 'values' (line 64) | … 4 at 0x7ffd... 'values' (line 66) |
| … values - 1'i yalnızca oluşturur. Bunu hiçbir sanitizer bildirmez, çökme de … | … values - 1'i yalnızca oluşturur. Alışılmış sanitizer derlemesi (address, undefined) bunu bildirmez, çökme de … |
| … olduğuna inanmakDaha az okunaklı kod, özdeş çıktı. Assembly çıktısı karşılaştırılır; fark çıkmaz. | … olduğuna inanmakDaha az okunaklı kod, aynı hız. Assembly çıktısı karşılaştırılır; eleman başına yapılan iş aynıdır. |
| Tanımlı: == herhangi iki işaretçi … | Tanımlı: == uyumlu türden herhangi iki işaretçi … |
| İndeks ve işaretçi döngüleri aynı koda derlenir: varsayılan … | İndeks ve işaretçi döngüleri eşdeğer koda derlenir: varsayılan … |

### Hafta 16 Parametre Olarak Isaretciler (Not)

| Eski | Yeni |
|---|---|
| … input); return EXIT\_FAILURE; } /\* value is trustworthy only inside this branch \*/ | … input); return EXIT\_FAILURE; } /\* from here on, value has been written and may be used \*/ |
| Çıkış parametreleri girdilerden sonra, en sona konur. Standart kütüphane de böyle yapar ve okuyucular bunu bekler. | Tek bir değer döndüren çıkış parametreleri girdilerden sonra, en sona konur; frexp ve modf böyledir. Doldurulacak bir tampon ise snprintf ve strcpy'de olduğu gibi başa yazılır. |
| C bildirimleri okunmasıyla ünlüdür, çünkü sözdizimi yapıyı … | C bildirimlerini okumak zordur, çünkü sözdizimi yapıyı … |
| Program ASAN\_OPTIONS=detect\_stack\_use\_after\_return=1 ile sanitizer altında çalıştırılırsa (GCC bu denetimi varsayılan olarak kapalı tutar) hata kesin olarak … | GCC bu uyarıyı verdikten sonra yerel değişkenin adresi yerine NULL döndürür; program bu yüzden büyük olasılıkla bölütleme hatasıyla sonlanır. Program Clang ile -fsanitize=address kullanılarak derlenir ve ASAN\_OPTIONS=detect\_stack\_use\_after\_return=1 ile çalıştırılırsa (eski sürümlerde bu denetim varsayılan olarak kapalıdır) hata kesin olarak … |

### Hafta 16 Parametre Olarak Isaretciler (Sunum)

| Eski | Yeni |
|---|---|
| 1Çıktılar en sonaGirdilerden sonra gelir. Standart kütüphane de böyle yapar ve okuyucular bunu bekler. | 1Çıktılar en sonaTek bir değer döndüren çıkış parametreleri girdilerden sonra gelir; frexp ve modf böyledir. Doldurulacak tampon ise snprintf ve strcpy'de olduğu gibi başa yazılır. |
| ASAN\_OPTIONS=detect\_stack\_use\_after\_return=1 ./params ==1234==ERROR: AddressSanitizer: stack-use-after-return | clang -g -fsanitize=address -o broken broken.c ASAN\_OPTIONS=detect\_stack\_use\_after\_return=1 ./broken ==1234==ERROR: AddressSanitizer: stack-use-after-return |
| GCC bu denetimi varsayılan olarak kapalı tutar; seçenek onu açar. | Eski sürümlerde bu denetim varsayılan olarak kapalıdır; seçenek onu açar. GCC ile derlenen programda sonuç farklıdır: GCC uyarıyı verir ve yerel değişkenin adresi yerine NULL döndürür. |

### Hafta 16 Parametre Olarak Isaretciler Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … işaretçi alır. GCC uyarır (-Wreturn-local-addr); ilgili denetim açıldığında AddressSanitizer stack-use-after-return bildirir. | … işaretçi alır. GCC uyarır (-Wreturn-local-addr); Clang ile derlenen programda, ilgili denetim açıkken AddressSanitizer stack-use-after-return bildirir. |

### Hafta 17 Kapsam ve Bellek Duzeni (Not)

| Eski | Yeni |
|---|---|
| … birbirinden bağımsızdır, kolay test edilir, yapısı gereği iş parçacığı açısından güvenlidir ve hangi işlemlerin … | … birbirinden bağımsızdır, kolay test edilir, her iş parçacığı kendi örneğini kullandığında veri yarışı oluşmaz ve hangi işlemlerin … |
| … R ise salt okunur bölümdür. Her değişkenin 3. bölümdeki tabloda öngörülen bölgede durduğu görülür. | … R ise salt okunur bölümdür. Değişkenlerin 3. bölümdeki tabloda öngörülen bölgede durduğu görülür. Tek istisna message'dır: bir adres tuttuğu için yükleme sırasında doldurulur ve D harfiyle görünebilir; lookup ise R'dir. |
| … = (char)depth; printf("\rdepth %d", depth); recurse(depth + 1); … | … = (char)depth; printf("\rdepth %d", depth); fflush(stdout); recurse(depth + 1); … |
| … değeri bozar. Durumu açıkça geçirmek dördünü de ortadan kaldırır. | … değeri bozar. Durumu açıkça geçirmek ilk üçünü ortadan kaldırır; her iş parçacığı kendi örneğini kullanırsa dördüncüsünü de. |

### Hafta 17 Kapsam ve Bellek Duzeni (Sunum)

| Eski | Yeni |
|---|---|
| … örnekler bağımsızdır, tek başına test edilebilir, yapısı gereği iş parçacığı açısından güvenlidir. | … örnekler bağımsızdır, tek başına test edilebilir; her iş parçacığı kendi örneğini kullandığında veri yarışı oluşmaz. |
| Her değişken, altı bölge tablosunun öngördüğü yere yerleşir. | Değişkenler, altı bölge tablosunun öngördüğü yere yerleşir. Tek istisna message'dır: bir adres tuttuğu için yükleme sırasında doldurulur ve D harfiyle görünebilir; lookup ise R'dir. |

### Hafta 18 Ozyineleme (Not)

| Eski | Yeni |
|---|---|
| … = depth; if (depth &lt; 200000) { probe(depth + … | … = depth; if (depth &lt; 10000000) { probe(depth + … |
| … char padding[1024]; ekleyip yeniden deneyin. Derinlik kabaca yirmide bire iner. Yığının … | … char padding[1024]; ekleyip yeniden deneyin. probe'un çerçevesi çok küçük olduğu için derinlik kabaca otuzda bire iner. Yığının … |

### Hafta 18 Ozyineleme (Sunum)

| Eski | Yeni |
|---|---|
| … char padding[1024]; eklenip yeniden denenir: derinlik kabaca yirmide bire düşer. | … char padding[1024]; eklenip yeniden denenir: probe'un çerçevesi çok küçük olduğu için derinlik kabaca otuzda bire düşer. |

### Hafta 19 Dinamik Bellek Ayirma (Not)

| Eski | Yeni |
|---|---|
| … static depolama çoğu gereksinimi karşılar. Karşılayamadıkları üç durum vardır: | … static depolama çoğu gereksinimi karşılar. Yetersiz kaldıkları üç durum vardır: |
| … yüzünden 100 MB'lık bir tampon ancak heap'te tutulabilir. | … yüzünden 100 MB'lık bir tampon yığına sığmaz. Static bir dizi olabilir, ama o zaman belleği program bitene kadar elinde tutar; heap'teki blok iş bitince geri verilir. |

### Hafta 19 Dinamik Bellek Ayirma (Sunum)

| Eski | Yeni |
|---|---|
| … nedeniyle 100 MB'lık bir tampon ancak heap'te tutulabilir. | … nedeniyle 100 MB'lık bir tampon yığına sığmaz. Static bir dizi olabilir, ama o zaman belleği program bitene kadar elinde tutar; heap'teki blok iş bitince geri verilir. |
| … notundan alınmıştır: LeakSanitizer ve Valgrind Linux ve macOS'ta çalışır, bu slaytları doğrulamak için kullanılan Windows derleyicisinde çalışmaz. | … notundan alınmıştır: LeakSanitizer ve Valgrind Linux'ta çalışır, bu slaytları doğrulamak için kullanılan Windows derleyicisinde çalışmaz. macOS desteği sınırlıdır: LeakSanitizer ayrıca açılmalıdır, Valgrind ise yalnızca Intel işlemcili Mac'leri destekler. |

### Hafta 20 Bellek Hatalari (Not)

| Eski | Yeni |
|---|---|
| … bytes inside of 40-byte region ya da 4 bytes to the right of gibi ifadelerden bir birim kayması (off-by-one) hemen anlaşılır. | … bytes inside of 40-byte region bloğun başını gösterir; 0 bytes to the right of ifadesinden ise bir birim kayması (off-by-one) hemen anlaşılır. Yeni sürümler (LLVM 16, GCC 13 ve sonrası) to the right of yerine after yazar. |
| … birim kaymasını açıkça gösterir. Bunu, bellek ayırıcının üst verisini bozmuş olmasına rağmen finished yazıp başarıyla çıkan sanitizer'sız derlemeyle karşılaştırmak yararlıdır. | … birim kaymasını açıkça gösterir. Bunu, bloğun dışına yazmış olmasına rağmen finished yazıp başarıyla çıkan sanitizer'sız derlemeyle karşılaştırmak yararlıdır. 64 bit glibc'de bu yazma kullanılmayan baytlara denk gelir; başka bir boyutta bellek ayırıcının üst verisini bozabilirdi. |
| Yukarıdakilerin hepsi; hatalar yazıldıkları gün yakalanır | İlklendirilmemiş okumalar dışında yukarıdakilerin hepsi; hatalar ilk çalıştırmada yakalanır |
| Bir AddressSanitizer raporu "4 bytes to the right of a 32-byte region" diyorsa … | Bir AddressSanitizer raporu "0 bytes to the right of 32-byte region" diyorsa … |

### Hafta 20 Bellek Hatalari (Sunum)

| Eski | Yeni |
|---|---|
| … bytes inside of 40-byte region ya da 4 bytes to the right of gibi ifadeler bir birim kaymasını (off-by-one) hemen belli eder. | … bytes inside of 40-byte region bloğun başını gösterir; 0 bytes to the right of ise bir birim kaymasını (off-by-one) hemen belli eder. Yeni sürümler (LLVM 16, GCC 13 ve sonrası) to the right of yerine after yazar. |
| Sanitizer'sız derleme, bellek ayırıcının üst verisini bozmuş olmasına rağmen finished yazıp başarıyla çıkar. | Sanitizer'sız derleme, bloğun dışına yazmış olmasına rağmen finished yazıp başarıyla çıkar. 64 bit glibc'de bu yazma bloğun sonundaki kullanılmayan baytlara denk gelir; başka bir boyutta bellek ayırıcının üst verisini bozabilirdi. |
| Yukarıdakilerin hepsi; hatalar yazıldıkları gün saptanır | İlklendirilmemiş okumalar dışında yukarıdakilerin hepsi; hatalar ilk çalıştırmada saptanır |

### Hafta 22 Birlesimler ve Numaralandirmalar (Not)

| Eski | Yeni |
|---|---|
| … iki farklı biçimde yorumlamaya izin veren tek yapıdır; güçlüdür ama dikkatli … | … iki farklı biçimde yorumlamaya izin verir; güçlüdür ama dikkatli … |
| … boyutu en büyük üyesinin boyutu kadardır ve herhangi bir anda … | … boyutu en büyük üyesinin boyutu kadardır, gerekiyorsa hizalama için yukarı yuvarlanır; herhangi bir anda … |
| Yazılmamış bir üyeyi okumak belirtilmemiş bir değer verir; tür değiştirerek okuma (type punning) bu yolla yapılır. | Yazılmamış bir üyeyi okumak, saklanan baytları o üyenin türünde yeniden yorumlar; buna tür değiştirerek okuma (type punning) denir. |
| … son yazılan üye dışında bir üyeyi okumak belirtilmemiş davranıştır; gerçekleştirimler bunu genellikle baytların yeniden yorumlanması olarak tanımlar. Birleşimlerin bir değerin … | … son yazılan üye dışında bir üye okunduğunda, saklanan baytlar okunan üyenin türünde yeniden yorumlanır (C17 6.5.2.3). İki noktaya dikkat edilmelidir: baytlar o türde geçerli bir değer oluşturmayabilir ve son yazmanın kapsamadığı baytların değeri belirtilmemiştir. Birleşimlerin bir değerin … |
| variants.c:20:5: warning: enumeration value 'TOKEN\_STRING' not handled in switch [-Wswitch] variants.c:63:5: warning: enumeration value … | variants.c:21:5: warning: enumeration value 'TOKEN\_STRING' not handled in switch [-Wswitch] variants.c:64:5: warning: enumeration value … |
| Belirtilmemiş değer | Baytlar yanlış türde yorumlanır |
| Üyeleri küçükten büyüğe bildirmek | Küçük ve büyük üyeleri karışık sıralamak |
| … yoktur ve yanlış üyeyi okumak belirtilmemiş bir sonuç verir. Çağıranın bunu ayrıca … | … yoktur ve yanlış üyeyi okumak baytları yanlış türde yorumlar. Çağıranın bunu ayrıca … |

### Hafta 22 Birlesimler ve Numaralandirmalar (Sunum)

| Eski | Yeni |
|---|---|
| … iki farklı biçimde okunmasına izin veren tek yapıdır. | … iki farklı biçimde okunmasına izin verir. |
| … bütün üyeleri 0. uzaklıkta başlar. Boyutu en büyük üyesinin boyutudur. | … bütün üyeleri 0. uzaklıkta başlar. Boyutu, en büyük üyesinin boyutunun gerekiyorsa hizalama için yukarı yuvarlanmış hâlidir. |
| GeçerliTürü değiştirerek okumaBaşka bir üyeyi okumak belirtilmemiş davranıştır; gerçekleştirimler genellikle baytları yeniden yorumlar. Bu yüzden birleşimler, … | GeçerliTürü değiştirerek okumaBaşka bir üyeyi okumak, saklanan baytları o üyenin türünde yeniden yorumlar (C17 6.5.2.3). Bu yüzden birleşimler, … |
| Yazılmamış birleşim üyesini okumakBelirtilmemiş değer. Geçerli üye bir … | Yazılmamış birleşim üyesini okumakBaytlar yanlış türde yorumlanır. Geçerli üye bir … |
| Üyeleri küçükten büyüğe bildirmekBoşa giden yer, daha … | Küçük ve büyük üyeleri karışık sıralamakBoşa giden yer, daha … |
| … yoktur ve yanlış üyeyi okumak belirtilmemiş bir sonuç verir. Bir yapı içinde … | … yoktur ve yanlış üyeyi okumak baytları yanlış türde yorumlar. Bir yapı içinde … |
| … baytları paylaşır; boyutu en büyük üyesinin boyutudur. | … baytları paylaşır; boyutu en büyük üyesine göre belirlenir ve hizalama için yukarı yuvarlanır. |

### Hafta 22 Birlesimler ve Numaralandirmalar Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … yoktur. Farklı bir üyeyi okumak belirtilmemiş bir değer verir ve her çağıran … | … yoktur. Farklı bir üyeyi okumak saklanan baytları yanlış türde yorumlar ve her çağıran … |

### Hafta 23 Program Argumanlari ve Girdi (Not)

| Eski | Yeni |
|---|---|
| … olduğu garanti edilir; bu sayede saymak yerine işaretçiyle … | … olduğu garanti edilir; bu sayede argc en az 1 olduğunda saymak yerine işaretçiyle … |
| /\* two equivalent traversals \*/ for (int … | /\* two traversals, equivalent when argc >= 1 \*/ for (int … |

### Hafta 23 Program Argumanlari ve Girdi (Sunum)

| Eski | Yeni |
|---|---|
| Windows'ta argv[0], prog.exe'nin tam yoludur; diğer satırlar aynıdır. | Windows'ta argv[0] kabuğa bağlıdır: PowerShell prog.exe'nin tam yolunu, cmd ise adı yazıldığı biçimde geçirir. Diğer satırlar aynıdır. |
| … ve garanti edilen NULL'da durur. Sayıya gerek yoktur. | … ve garanti edilen NULL'da durur. argc >= 1 olmalıdır: argc 0 ise NULL olan öğe argv[0]'dır ve argv + 1 dizinin dışını gösterir. |

### Hafta 23 Program Argumanlari ve Girdi Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … Kütüphanede errno'yu temizleyen hiçbir şey yoktur; bir fonksiyon başarısızlıkta onu ayarlar, aksi hâlde dokunmaz. İlgisiz eski bir … | … Kütüphanede errno'yu temizleyen hiçbir şey yoktur: fonksiyonlar ona bir hata kodu yazabilir, ama hiçbiri onu yeniden 0 yapmaz. İlgisiz eski bir … |

### Hafta 24 Standart Kutuphane (Not)

| Eski | Yeni |
|---|---|
| … sıfırdan farklıysa atanır. Linux'taki glibc errno'ya değer atar; Windows'taki Microsoft C kütüphanesi atamaz, bu yüzden … | … sıfırdan farklıysa atanır. Linux'taki glibc ve Windows'taki Microsoft C kütüphanesi errno'ya değer atar; Clang ile mingw-w64 gibi bazı araç zincirleri atamaz, bu yüzden … |
| … \* x ise tek bir komuttur ve kesin sonuç verir. Ayrıca bazı gerçekleştirimlerde … | … \* x ise tek bir komuttur; double için sonucu doğru yuvarlanır, taşmayan tamsayılarda ise sonuç tamdır. Ayrıca bazı gerçekleştirimlerde … |
| … neredeyse hiç işlemci zamanı harcamaz. Duvar saati süresi … | … neredeyse hiç işlemci zamanı harcamaz. Windows'taki Microsoft kütüphanesi bir istisnadır: oradaki clock geçen duvar saati süresini döndürür. Duvar saati süresi … |
| … /\* 0 .. n-1, no bias \*/ { int … | … /\* 0 .. n-1, no bias; needs 1 &lt;= n &lt;= RAND\_MAX \*/ { int … |
| … WG14 sitesinden ücretsiz olarak indirilebilir; N3220 güncel C23 çalışma taslağıdır. Metin yoğundur ama … | … WG14 sitesinden ücretsiz olarak indirilebilir; N3220, yayımlanan C23 standardına (ISO/IEC 9899:2024) en yakın ücretsiz taslaktır. Metin yoğundur ama … |
| … uneven tail of the range. \*/ static int uniform(int n) { int limit = RAND\_MAX - (RAND\_MAX % n); int value; do { value = rand(); } while (value >= limit); return value % n; } static double mean\_of(const double \*v, size\_t n) { double total = 0.0; for (size\_t i = 0; i &lt; n; i++) { total += v[i]; } return total / (double)n; } static double stddev\_of(const double \*v, size\_t n, double mean) { double sum\_sq = 0.0; for (size\_t i = 0; i &lt; n; i++) { double d = v[i] - mean; sum\_sq += d \* d; } return sqrt(sum\_sq / (double)n); } int main(void) { /\* --- calendar time --- \*/ puts("==  | … uneven tail of the range. Needs 1 &lt;= n &lt;= RAND\_MAX. \*/ static int uniform(int n) { int limit = RAND\_MAX - (RAND\_MAX % n); int value; do { value = rand(); } while (value >= limit); return value % n; } static double mean\_of(const double \*v, size\_t n) { double total = 0.0; for (size\_t i = 0; i &lt; n; i++) { total += v[i]; } return total / (double)n; } static double stddev\_of(const double \*v, size\_t n, double mean) { double sum\_sq = 0.0; for (size\_t i = 0; i &lt; n; i++) { double d = v[i] - mean; sum\_sq += d \* d; } return sqrt(sum\_sq / (double)n); } int main(void) { /\* -- |
| Sıfıra yakın bir değer bildirir | Sıfıra yakın bir değer bildirir (Windows'ta geçen süreyi) |
| … sıfıra yakın bir değer bildirir. Geçen duvar saati … | … sıfıra yakın bir değer bildirir. Windows'ta ise yanıltma ters yöndedir: Microsoft'un clock fonksiyonu işlemci zamanını değil, geçen süreyi döndürür. Geçen duvar saati … |

### Hafta 24 Standart Kutuphane (Sunum)

| Eski | Yeni |
|---|---|
| … math\_errhandling makrosu söyler). Linux'taki glibc errno'yu atar; burada kullanılan Windows kütüphanesi atamaz. isnan ikisinde … | … math\_errhandling makrosu söyler). Linux'taki glibc ve Microsoft kütüphanesi errno'yu atar; burada kullanılan araç zinciri (Windows'ta Clang ve mingw-w64) atamaz. isnan ikisinde … |
| … ise tek bir komuttur ve kesin sonuç verir. | … ise tek bir komuttur ve sonucu doğru yuvarlanır. |
| … sıfıra yakın bir değer bildirir. | … sıfıra yakın bir değer bildirir. Windows'taki Microsoft kütüphanesi bir istisnadır: oradaki clock geçen duvar saati süresini döndürür. |
| Standart: taslaklar WG14'ten serbestçe edinilir; N3220 güncel C23 çalışma taslağıdır. 7. bölüm kütüphanedir; … | Standart: taslaklar WG14'ten serbestçe edinilir; N3220, yayımlanan C23'e (ISO/IEC 9899:2024) en yakın taslaktır. 7. bölüm kütüphanedir; … |
| … uyuşur (time'ın çözünürlüğü bir saniyedir). round, yarımları sıfırdan … | … uyuşur (time'ın çözünürlüğü bir saniyedir). Bu Windows çalıştırmasında clock zaten duvar saatini ölçtüğü için iki sayının uyuşması beklenir. round, yarımları sıfırdan … |
| … bir programı clock() ile ölçmek sıfıra yakın değer … | … bir programı clock() ile ölçmek Linux ve macOS'ta sıfıra yakın değer … |
| … olmuşken. clock yalnızca işlemci zamanını sayar. | … olmuşken. clock yalnızca işlemci zamanını sayar (Windows'ta ise geçen süreyi sayar). |
| clock işlemci zamanını ölçer; geçen süre için … | clock işlemci zamanını ölçer (Windows'ta geçen süreyi); geçen süre için … |

### Hafta 24 Standart Kutuphane Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| Bir program on saniye … | Linux'ta çalışan bir program on saniye … |
| … durmaz; program çalışmadığı sürece ilerlemez. | … durmaz; program çalışmadığı sürece ilerlemez. (Windows'taki Microsoft clock'u standarttan ayrılır ve geçen süreyi döndürür.) |
| … her kalan eşit olasılıkla çıkar. | … her kalan eşit olasılıkla çıkar. Fonksiyon için 1 ≤ n ≤ RAND\_MAX olmalıdır: daha büyük bir n'de limit 0 olur ve döngü hiç bitmez. |
| … bu programın harcadığı işlemci zamanını ölçer. | … bu programın harcadığı işlemci zamanını ölçer (Windows'ta geçen süreyi döndürür; orada GetProcessTimes gerekir). |

### Hafta 25 Bit Duzeyinde Islemler (Not)

| Eski | Yeni |
|---|---|
| … /\* ---------- counting set bits, three ways ---------- \*/ … | … /\* ---------- counting set bits, two ways ---------- \*/ … |
| … beklenmedik bir negatif sonuç verebilir. İşaretsiz türlerde bu sorunların hiçbiri yoktur. | … beklenmedik bir negatif sonuç verebilir. unsigned int ve daha geniş işaretsiz türlerde bu sorunların hiçbiri yoktur. uint8\_t gibi daha dar türler ise işlemden önce işaretli int'e yükseltilir; bu yüzden önce uint32\_t'ye dönüştürülmelidir. |

### Hafta 25 Bit Duzeyinde Islemler (Sunum)

| Eski | Yeni |
|---|---|
| … yukarı, 16–23. bitlere taşınır. Dönüştürme önce 8 bitlik değeri 32 bite genişletir. | … yukarı, 16–23. bitlere taşınır. Dönüştürme değeri önce 32 bitlik işaretsiz bir değer yapar; dönüştürme olmasaydı r, işaretli int'e yükseltilirdi. |
| … genişletilen negatif bir sonuç üretebilir. İşaretsiz türlerde bunların hiçbiri yoktur. | … genişletilen negatif bir sonuç üretebilir. unsigned int ve daha geniş işaretsiz türlerde bunların hiçbiri yoktur; uint8\_t ve uint16\_t ise önce işaretli int'e yükseltilir, bu yüzden dönüştürülmelidir. |

### Hafta 25 Bit Duzeyinde Islemler Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| Soru 4: v &amp; (v - 1) … | Soru 4: v & (v - 1) … |
| … çevresindeki aritmetikte işaretli taşma tanımsızdır. İşaretsiz türlerde bunların hiçbiri yoktur; genişlikten küçük her kaydırma ve her başa sarma tümüyle tanımlıdır. Bir değer bir … | … çevresindeki aritmetikte işaretli taşma tanımsızdır. unsigned int ve daha geniş işaretsiz türlerde bunların hiçbiri yoktur; genişlikten küçük her kaydırma ve her başa sarma tümüyle tanımlıdır. uint8\_t ve uint16\_t önce işaretli int'e yükseltilir, bu yüzden dönüştürülmelidir. Bir değer bir … |

### Hafta 26 Dosyalar ve Akislar (Not)

| Eski | Yeni |
|---|---|
| … olmayan her dosyada b kullanın. | … olmayan her dosyada b kullanın. + içeren kiplerde yazma ile okuma arasında geçiş yaparken araya bir fseek ya da rewind çağrısı girmelidir (yazmadan sonra fflush da yeterlidir); yoksa davranış tanımsızdır. |
| Konumlanarak yalnızca bir kayıt okunur. read\_record\_at(4, …) bütün dosyayı okumaz, yalnızca 48 bayta erişir. Milyon kayıtlı bir dosyada bu, mikrosaniye ile saniye arasındaki farktır. Sabit boyutlu kayıtların … | Konumlanarak yalnızca bir kayıt okunur. read\_record\_at(2, …) bütün dosyayı okumaz, yalnızca 48 bayt ister. Milyon kayıtlı bir dosyada son kayda bir milyon okumayla değil, tek konumlanma ve tek okumayla ulaşılır. Sabit boyutlu kayıtların … |

### Hafta 26 Dosyalar ve Akislar (Sunum)

| Eski | Yeni |
|---|---|
| … olmayan her şeyde b kullanılır. | … olmayan her şeyde b kullanılır. + içeren kiplerde yazmadan okumaya ya da okumadan yazmaya geçerken fseek veya rewind (yazmadan sonra fflush da olur) çağrılır; çağrılmazsa davranış tanımsızdır. |

### Hafta 27 Hata Yonetimi (Not)

| Eski | Yeni |
|---|---|
| Gereken çağrılardan önce 0 yapın. Aralık hatalarını yalnızca errno ile bildiren strtol ve matematik fonksiyonları için bu gereklidir. | Gereken çağrılardan önce 0 yapın. strtol için bu gereklidir; çünkü taşmada döndürdüğü LONG\_MAX geçerli bir sonuç da olabilir. errno'su sınanacak matematik fonksiyonları için de gereklidir (24. hafta: her kütüphane errno'ya değer atamaz). |
| if (fopen(path, "r") == NULL) { … | FILE \*f = fopen(path, "r"); if (f == NULL) { … |
| … yere gönderilebilir. Bunun bedeli şudur: strerror durağan bir tampona işaretçi döndürür ve bir sonraki çağrı bu tamponun üzerine yazar. | … yere gönderilebilir. Bunun bedeli şudur: döndürülen metin değiştirilemez ve sonraki bir strerror çağrısı onun üzerine yazabilir. |
| … goto cleanup\_all; cleanup\_all: free(buffer); cleanup\_out: … | … ok = true; /\* success falls through every label \*/ cleanup\_all: free(buffer); cleanup\_out: … |
| … #include &lt;string.h> #include &lt;errno.h> #include &lt;assert.h> #include &lt;stdbool.h> #define LINE\_MAX\_LEN 256 /\* ---------- the contract ---------- \*/ typedef enum { FC\_OK = 0, FC\_ERRNO, FC\_BAD\_FORMAT, FC\_TOO\_LONG, FC\_NO\_MEMORY } FcStatus; static const char \*fc\_status\_name(FcStatus s) { switch (s) { /\* no default: see week 22 \*/ case FC\_OK: return "ok"; case FC\_ERRNO: return "system error"; case FC\_BAD\_FORMAT: return "malformed input"; case FC\_TOO\_LONG: return "line too long"; case FC\_NO\_MEMORY: return "out of memory"; } return "unknown"; } /\* ---------- the  | … #include &lt;string.h> #include &lt;errno.h> #include &lt;limits.h> #include &lt;assert.h> #include &lt;stdbool.h> #define LINE\_MAX\_LEN 256 /\* ---------- the contract ---------- \*/ typedef enum { FC\_OK = 0, FC\_ERRNO, FC\_BAD\_FORMAT, FC\_TOO\_LONG, FC\_NO\_MEMORY } FcStatus; static const char \*fc\_status\_name(FcStatus s) { switch (s) { /\* no default: see week 22 \*/ case FC\_OK: return "ok"; case FC\_ERRNO: return "system error"; case FC\_BAD\_FORMAT: return "malformed input"; case FC\_TOO\_LONG: return "line too long"; case FC\_NO\_MEMORY: return "out of memory"; } return "unknown" |
| Her başarısızlık yolu denenir ve hiçbirinde … | Dört başarısız durum denenir ve hiçbirinde … |
| errors: errors.c:40: double\_numbers: Assertion `in\_path … | errors: errors.c:41: double\_numbers: Assertion `in\_path … |
| Şimdi -DNDEBUG ile yeniden derleyin; aynı çağrı bu kez fopen içinde bölütleme hatasıyla çöker. Doğrulama programı düzeltmemişti; … | Şimdi -DNDEBUG ile yeniden derleyin: null işaretçi fopen'a ulaşır ve bu tanımsız davranıştır. glibc'de fopen yalnızca başarısız olur ve errno'yu EFAULT yapar; fonksiyon FC\_ERRNO döndürür ve hata, sıradan bir sistem hatası (Bad address) gibi görünür. Doğrulama programı düzeltmemişti; … |

### Hafta 27 Hata Yonetimi (Sunum)

| Eski | Yeni |
|---|---|
| Başarısız olabilen her standart fonksiyon bunu bildirir; ancak gelenek fonksiyondan … | Başarısız olabilen standart fonksiyonların hemen hepsi bunu bildirir (atoi ve atof bildirmez: 23. hafta); ancak gelenek fonksiyondan … |
| 2Önce 0 yapılırAralık hatalarını yalnızca errno ile bildiren strtol ve matematik fonksiyonları için gereklidir. | 2Önce 0 yapılırLONG\_MAX geçerli bir sonuç da olabildiği için strtol'dan önce ve errno'su sınanacak matematik fonksiyonlarından önce gereklidir. |
| … da başka yere gönderilebilir. Bedeli: bir sonraki çağrının ezdiği durağan bir tampona işaret eder. | … da başka yere gönderilebilir. Bedeli: metin değiştirilemez ve sonraki bir çağrı onun üzerine yazabilir. |
| … != '\0' \|\| errno == ERANGE) { status = … | … != '\0' \|\| errno == ERANGE \|\| value > LONG\_MAX / 2 \|\| value &lt; LONG\_MIN / 2) { status = … |
| Programı Çalıştırmak: Her Başarısızlık Yolu Denenir | Programı Çalıştırmak: İki Başarı, Dört Başarısızlık |
| puts("== one contract, every failure path exercised =="); try\_case("normal input", … | puts("== one contract, several kinds of failure =="); try\_case("normal input", … |
| == one contract, every failure path exercised == normal input … | == one contract, several kinds of failure == normal input … |
| … ayırdıktan sonra başarısız olanlar dahil, hiçbir yol sızıntı yapmaz. | … ayırdıktan sonra başarısız olanlar dahil, bu çalışmaların hiçbiri sızıntı yapmaz. |
| Hiçbir yol sızdırmazHer başarısız durum farklı bir noktada durdu; tek temizlik bloğu her … | Hiçbir yol sızdırmazBir durum hiçbir kaynak edinmeden, üçü ise üç kaynağı da edindikten sonra başarısız oldu; aynı temizlik bloğu her … |
| -DNDEBUG ile yeniden derlenince aynı çağrı bu kez fopen içinde bölütleme hatasıyla çöker. Doğrulama, hatayı ortaya çıktığı sınırda belirgin kıldı. | -DNDEBUG ile yeniden derlenince null işaretçi fopen'a ulaşır; bu tanımsız davranıştır. glibc'de fopen yalnızca başarısız olur ve hata, sıradan bir sistem hatası (Bad address) gibi görünür. Doğrulama, hatayı ortaya çıktığı sınırda belirgin kılmıştı. |

### Hafta 28 Onislemci ve Moduler Programlama (Not)

| Eski | Yeni |
|---|---|
| … da bağlı bir yapıya geçilebilir. Bütün çağıranlar da kodlarında hiçbir değişiklik yapılmadan yeniden derlenir. | … da bağlı bir yapıya geçilebilir. Çağıranların kodunda hiçbir değişiklik gerekmez; yeniden derlenmeleri de gerekmez. |
| … return NULL; } a->data = malloc(initial\_capacity \* sizeof \*a->data); if (a->data == … | … return NULL; } a->data = calloc(initial\_capacity, sizeof \*a->data); /\* checks for overflow \*/ if (a->data == … |

### Hafta 28 Onislemci ve Moduler Programlama Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … nesne bir oluşturma fonksiyonuyla (çoğunlukla yığın bellekte) ayrılır, her erişim … | … nesne bir oluşturma fonksiyonuyla (çoğunlukla heap'te) ayrılır, her erişim … |

### Hafta 29 Program ve Kutuphane Derleme (Not)

| Eski | Yeni |
|---|---|
| … oluşur. Make bir hedefi yalnızca önkoşullarından biri hedeften daha yeniyse yeniden üretir. | … oluşur. Make bir hedefi yalnızca hedef yoksa ya da önkoşullarından biri hedeften daha yeniyse üretir. |
| … "Build with AddressSanitizer" OFF) if(ENABLE\_ASAN) target\_compile\_options(app PRIVATE -fsanitize=address,undefined) target\_link\_options(app PRIVATE -fsanitize=address,undefined) endif() | … "Build with AddressSanitizer" OFF) if(ENABLE\_ASAN) target\_compile\_options(intarray PUBLIC -fsanitize=address,undefined) target\_link\_options(intarray PUBLIC -fsanitize=address,undefined) endif() |
| … ve uzantıyı bağlayıcı kendisi ekler. -L. ise geçerli … | … ve uzantıyı bağlayıcı kendisi ekler. İki dosya da varsa bağlayıcı paylaşımlı kütüphaneyi seçer. -L. ise geçerli … |
| Ortaya çıkan çalıştırılabilir dosya kendi başına çalışır: kütüphanenin kodu dosyanın içindedir ve programı çalıştırmak için .a dosyasına artık gerek yoktur. | Kütüphanenin kodu artık çalıştırılabilir dosyanın içindedir ve programı çalıştırmak için .a dosyasına gerek yoktur. C kütüphanesinin kendisi ise -static ile bağlanmadıkça paylaşımlı kalır. |
| … adres bulunmamalıdır. Bu seçenek verilmezse bağlama, yer değiştirme (relocation) hatasıyla başarısız olur. | … adres bulunmamalıdır. Bu seçenek verilmezse bağlama genellikle yer değiştirme (relocation) hatasıyla başarısız olur. Hatanın çıkıp çıkmaması koda ve derleyicinin varsayılan ayarlarına bağlıdır; bu yüzden seçeneği unutmamak için hataya güvenilmemelidir. |
| … touch intarray.h && make make: 'app' is up to date. | … touch intarray.h && make make: Nothing to be done for 'all'. |
| gcc -std=c17 main.c … | rm -f libintarray.so # otherwise -lintarray would pick the shared library gcc -std=c17 main.c … |
| … main.o ise çağırdığı intarray\_\* fonksiyonlarını U olarak listeler; bağlayıcının bulması gereken semboller bunlardır. | … main.o ise çağırdığı intarray\_\* fonksiyonlarını ve printf gibi C kütüphanesi fonksiyonlarını U olarak listeler. İlk gruptakileri bu haftanın kütüphanesi, ötekileri C kütüphanesi sağlar. |
| Yayın derlemesi en küçük olanıdır ve doğrulamalar (assertion) koddan çıkarılmıştır. Hata ayıklama derlemesinde en iyileme yapılmaz; CFLAGS zaten -g içerdiği için üç derlemede de semboller bulunur. Sanitizer derlemesi, eklenen araçlandırma kodu yüzünden birkaç kat daha büyüktür. Üç yapılandırma adlandırılmış … | Yayın derlemesinde doğrulamalar (assertion) koddan çıkarılmıştır ve makine kodu genellikle en küçüktür; ama ls -l hata ayıklama bilgisini de saydığı için kod boyutu size app\_release app\_debug ile karşılaştırılmalıdır. Hata ayıklama derlemesinde en iyileme yapılmaz; CFLAGS zaten -g içerdiği için üç derlemede de semboller bulunur. Sanitizer derlemesi, eklenen araçlandırma kodu yüzünden birkaç kat daha büyüktür. Yapılandırma değiştirilirken make clean çalıştırılmalıdır; Make seçenekleri değil zamanları karşılaştırdığı için, yoksa eski seçeneklerle derlenmiş nesne dosyalarını yeniden kullanır. Ü |
| Bağlama zamanında yer değiştirme … | Çoğunlukla bağlama zamanında yer değiştirme … |
| … üzerinden erişir. Bu seçenek verilmezse bağlama, yer değiştirme hatasıyla … | … üzerinden erişir. Bu seçenek verilmezse bağlama genellikle yer değiştirme hatasıyla … |

### Hafta 29 Program ve Kutuphane Derleme (Sunum)

| Eski | Yeni |
|---|---|
| Make bir hedefi yalnızca önkoşullarından biri hedeften daha yeniyse yeniden üretir. | Make bir hedefi yalnızca hedef yoksa ya da önkoşullarından biri hedeften daha yeniyse üretir. |
| … ve uzantı bağlayıcı tarafından eklenir. -L. geçerli dizini … | … ve uzantı bağlayıcı tarafından eklenir. İkisi de varsa paylaşımlı kütüphane seçilir. -L. geçerli dizini … |
| Çalıştırılabilir dosya bağımsızdır: programı çalıştırmak için .a dosyası artık gerekmez. | Kütüphanenin kodu artık çalıştırılabilir dosyanın içindedir: programı çalıştırmak için .a dosyası gerekmez. C kütüphanesinin kendisi ise -static ile bağlanmadıkça paylaşımlı kalır. |
| … adres bulunmamalıdır. Bu seçenek kullanılmazsa bağlama, yer değiştirme (relocation) … | … adres bulunmamalıdır. Bu seçenek kullanılmazsa bağlama genellikle yer değiştirme (relocation) … |
| nm çıktısı ders notundakidir (Linux, x86-64, GNU … | nm çıktısı ders notundakidir ve kısaltılmıştır; tam listede öteki intarray\_\* fonksiyonları ve U free da vardır (Linux, x86-64, GNU … |
| … (Linux'ta GCC ve GNU ld). Clang ve zig cc ile kullanılan LLD bağlayıcısı sıraya bağlı değildir … | … (Linux'ta GCC ve GNU ld). zig cc ile (ve -fuse-ld=lld verildiğinde Clang ile) kullanılan LLD bağlayıcısı burada sıraya bağlı değildir … |
| 3main.o U listelerÇağırdığı intarray\_\* fonksiyonlarını: bağlayıcının karşılaması gereken küme. | 3main.o U listelerÇağırdığı intarray\_\* fonksiyonlarını (bunları kütüphane sağlar) ve printf gibi C kütüphanesi fonksiyonlarını. |
| releaseEn küçük-O2 -DNDEBUG: doğrulamalar (assertion) derleme dışıdır. | releaseAssertion yok-O2 -DNDEBUG: doğrulamalar (assertion) derleme dışıdır. Üç dosyada da hata ayıklama bilgisi bulunduğu için kod boyutu ls -l ile değil size ile karşılaştırılır. |
| Üç yapılandırma adlandırılmış hedefler olunca birinden ötekine tek sözcükle geçilir. Araçlandırılmış derlemenin istisna … | Üç yapılandırma adlandırılmış hedefler olunca make clean sonrasında birinden ötekine tek sözcükle geçilir. make clean gereklidir, çünkü Make seçenekleri değil zamanları karşılaştırır; yoksa eski seçeneklerle derlenmiş nesne dosyaları yeniden kullanılır. Araçlandırılmış derlemenin istisna … |
| Bağlamada yer değiştirme hatası | Çoğunlukla bağlamada yer değiştirme hatası |

### Hafta 29 Program ve Kutuphane Derleme Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| Araç: statik. Çalıştırılabilir dosya o zaman kendi kendine yeten tek bir dosyadır; başka bir makineye kopyalamak kolaydır ve çalışma zamanında hiçbir şeyin bulunması gerekmez. Tek bir program … | Araç: statik. Kütüphane o zaman çalıştırılabilir dosyanın içinde taşınır; başka bir makineye tek bir dosya kopyalanır ve çalışma zamanında bu kütüphanenin bulunması gerekmez. (C kütüphanesi, -static ile bağlanmadıkça yine paylaşımlıdır.) Tek bir program … |

### Hafta 30 Fonksiyon Isaretcileri (Not)

| Eski | Yeni |
|---|---|
| … aralarındaki dönüşüm iyi tanımlıdır. C++ tekli kalıtımı bu yöntemle gerçekler; Linux çekirdeğinin aygıt modeli de aynı biçimde çalışır. Mekanizma aynıdır, C'de yalnızca açıkça yazılması gerekir. | … aralarındaki dönüşüm iyi tanımlıdır. C++ derleyicileri de tekli kalıtımı genellikle bellekte böyle yerleştirir. Linux çekirdeğinin aygıt modeli de bir taban yapıyı (struct device) daha büyük yapıların içine koyar; ancak taban her zaman ilk üye olmadığı için dıştaki yapıya tür dönüşümüyle değil container\_of ile ulaşılır. |
| … yol açar ve bu hata hiçbir aşamada yakalanmaz. | … yol açar ve bu hata çalışma zamanında yakalanmaz. Yalnızca derleyici, biçim dizgisi sabitse uyarabilir (-Wall içindeki -Wformat). |
| … birini seçer, ötekileri atar. &lt;tgmath.h> türden bağımsız matematik işlevlerini bu yolla sunar. C'nin aşırı yüklemeye … | … birini seçer, ötekileri atar. &lt;tgmath.h> içindeki türden bağımsız matematik işlevleri bu yolla yazılabilir. C'nin aşırı yüklemeye … |
| … sentinel-terminated: "); print\_all("alpha", "beta", "gamma", NULL); log\_message("a wrapped printf, … | … sentinel-terminated: "); print\_all("alpha", "beta", "gamma", (char \*)NULL); log\_message("a wrapped printf, … |
| Sekiz baytlık değerin yalnızca dört baytını okur | Tanımsız davranış: argüman double türüne yükseltilmiştir |
| Bazı ABI'lerde tanımsız davranış | Tanımsız davranış; bazı platformlarda sorunsuz görünse de |

### Hafta 30 Fonksiyon Isaretcileri (Sunum)

| Eski | Yeni |
|---|---|
| C++ tekli kalıtımı bu yöntemle gerçekler, Linux çekirdeğinin aygıt modeli de aynı biçimde çalışır. Mekanizma aynıdır; C'de yalnızca açıkça yazılır. | C++ derleyicileri de tekli kalıtımı genellikle bellekte böyle yerleştirir. Linux çekirdeğinin aygıt modeli de bir taban yapıyı (struct device) daha büyük yapıların içine koyar; ancak taban her zaman ilk üye olmadığı için dıştaki yapıya tür dönüşümüyle değil container\_of ile ulaşılır. |
| … okunmasına yol açar ve bu hiçbir aşamada saptanamaz. | … okunmasına yol açar ve bu çalışma zamanında saptanamaz. Yalnızca derleyici, biçim dizgisi sabitse uyarabilir (-Wall içindeki -Wformat). |
| &lt;tgmath.h> türden bağımsız matematik işlevlerini bu yolla sunar; C'nin aşırı yüklemeye … | &lt;tgmath.h> içindeki türden bağımsız matematik işlevleri bu yolla yazılabilir; C'nin aşırı yüklemeye … |
| Sekiz baytlık değerin dört baytını okur | Tanımsız davranış: argüman double türüne yükseltilmiştir |

### Hafta 30 Fonksiyon Isaretcileri Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … bir void \*'ı dizinlemek (D) ise hiç izinli değildir. Eleman boyutu tanım … | … bir void \*'ı dizinlemek (D) de standart C değildir, çünkü elemanın türü void olurdu. Eleman boyutu tanım … |

### Hafta 31 Komut Satiri ve Ortam (Not)

| Eski | Yeni |
|---|---|
| Unix seçenek sözdizimi resmî bir standart değildir; ama her yerde tutarlı … | Kısa seçeneklerin sözdizimini POSIX (Utility Syntax Guidelines) tanımlar; uzun seçenekler ise bir GNU geleneğidir. İkisi de hemen her yerde tutarlı … |
| Hayır | Garanti edilmez (gerçekleştirime bağlı) |
| Hayır; SIGABRT üretir | Garanti edilmez (gerçekleştirime bağlı); SIGABRT üretir |
| … } fclose(in); } } if (out != stdout && fclose(out) != 0) { … | … } fclose(in); } } if ((out == stdout ? fflush(out) : fclose(out)) != 0) { … |

### Hafta 31 Komut Satiri ve Ortam (Sunum)

| Eski | Yeni |
|---|---|
| Unix seçenek sözdizimi resmî bir standart değildir, ama o kadar tutarlı uygulanır ki ondan ayrılan bir araç … | Kısa seçeneklerin sözdizimini POSIX (Utility Syntax Guidelines) tanımlar; uzun seçenekler bir GNU geleneğidir. İkisi de o kadar tutarlı uygulanır ki onlardan ayrılan bir araç … |
| Hayır | Garanti edilmez |
| Hayır; SIGABRT üretir | Garanti edilmez; SIGABRT üretir |
| 512 baytı aşan satır kesilir, kalanı atlanır … | 511 karakteri aşan satır line[512] dizisine sığmaz ve kesilir, kalanı atlanır … |

### Hafta 31 Komut Satiri ve Ortam Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … akışları boşaltır. \_Exit ve abort ikisini de atlar; ölümcül bir sinyal … | … akışları boşaltır. \_Exit ve abort işleyicileri atlar, akışları boşaltacakları da garanti edilmez; ölümcül bir sinyal … |

### Hafta 32 Bagli Veri Yapilari (Not)

| Eski | Yeni |
|---|---|
| … clock\_t t0 = clock(); long sum = 0; for (int pass = 0; pass &lt; 20; pass++) { for (const Node \*n = l.head; n != NULL; n = n->next) sum += n->value; } double secs = (double)(clock() - t0) / CLOCKS\_PER\_SEC; printf(" (list sum %ld)\n", sum); list\_destroy(&l); return secs; } static double time\_array\_traversal(void) { int \*a = malloc(N \* sizeof \*a); if (a == NULL) return -1.0; for (int i = 0; i &lt; N; i++) a[i] = i; clock\_t t0 = clock(); long sum = 0; for (int pass = 0; pass &lt; 20; pass++) { for (int i = 0; i &lt; N; i++) sum += a[i]; } double secs = (double)(clock() - t0) / CLOCKS | … clock\_t t0 = clock(); long long sum = 0; for (int pass = 0; pass &lt; 20; pass++) { for (const Node \*n = l.head; n != NULL; n = n->next) sum += n->value; } double secs = (double)(clock() - t0) / CLOCKS\_PER\_SEC; printf(" (list sum %lld)\n", sum); list\_destroy(&l); return secs; } static double time\_array\_traversal(void) { int \*a = malloc(N \* sizeof \*a); if (a == NULL) return -1.0; for (int i = 0; i &lt; N; i++) a[i] = i; clock\_t t0 = clock(); long long sum = 0; for (int pass = 0; pass &lt; 20; pass++) { for (int i = 0; i &lt; N; i++) sum += a[i]; } double secs = (double)(clock() - t |
| İki dolaşma da … | Yukarıdaki komut hata bulmak içindir: optimizasyon içermez ve AddressSanitizer her bellek erişimini yavaşlatır. Süreleri ölçmek için program gcc -std=c17 -O2 -o lists lists.c ile yeniden derlenmelidir. İki dolaşma da … |
| … memory leaks Direct leak of 64 byte(s) in 4 object(s) allocated from: … | … memory leaks Direct leak of 16 byte(s) in 1 object(s) allocated from: #1 0x... in list\_push\_back lists.c:51 Indirect leak of 48 byte(s) in 3 object(s) allocated from: … |

### Hafta 32 Bagli Veri Yapilari (Sunum)

| Eski | Yeni |
|---|---|
| … de O(n), aynı sayıda toplama. Fark bellek yerleşiminden gelir: bir önbellek satırı 16 tamsayı getirir. | … de O(n), aynı sayıda toplama. Farkın asıl nedeni bellek yerleşimidir: bir önbellek satırı 16 tamsayı getirir. -O2'de derleyici dizi döngüsünü ayrıca vektörleştirir; listede bunu yapamaz. |
| … çalıştırmadan alındı (zig cc, Windows). Windows'ta long 32 bittir ve toplam taşar; bu ölçümde sum long long yapıldı. Linux'ta long 64 bittir ve program olduğu gibi çalışır. | … çalıştırmadan alındı (zig cc, Windows). sum değişkeni long long türündedir; Windows'ta long yalnızca 32 bittir ve toplam orada taşardı. |

### Hafta 32 Bagli Veri Yapilari Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … birinci yerine ikinci düğümü serbest bırakır, sonunda da free(NULL) çağırır ve baş düğüm sızar. D ilk düğümü … | … birinci yerine ikinci düğümü serbest bırakır. Sonraki turda n->next değerini az önce serbest bıraktığı düğümden okur; baş düğüm ise hiç serbest bırakılmaz. D ilk düğümü … |

### Hafta 33 Agaclar ve Hash Tablolari (Not)

| Eski | Yeni |
|---|---|
| … bir karşılaştırma dizisine dönüşür ve her karşılaştırma kalan … | … bir karşılaştırma dizisine dönüşür ve dengeli bir ağaçta her karşılaştırma kalan … |
| … size\_t hash\_string(const char \*s) { size\_t h = 14695981039346656037u; /\* offset basis \*/ for (; \*s != '\0'; s++) { h ^= (unsigned char)\*s; h \*= 1099511628211u; /\* prime \*/ } return h; } | … size\_t hash\_string(const char \*s) { uint64\_t h = 14695981039346656037u; /\* offset basis; needs &lt;stdint.h> \*/ for (; \*s != '\0'; s++) { h ^= (unsigned char)\*s; h \*= 1099511628211u; /\* prime \*/ } return (size\_t)h; } |
| #include &lt;stdio.h> #include &lt;stdlib.h> #include &lt;string.h> #include &lt;stdbool.h> #include &lt;time.h> /\* ================= binary search tree ================= \*/ typedef struct TreeNode { int key; struct TreeNode \*left, \*right; } TreeNode; static bool tree\_insert(TreeNode \*\*link, int key) { while (\*link != NULL) { if (key &lt; (\*link)->key) link = &(\*link)->left; else if (key > (\*link)->key) link = &(\*link)->right; else return false; } TreeNode \*n = malloc(sizeof \*n); if (n == NULL) return false; n->key = key; n->left = n->right = NULL; \*link = n; return true; } stat | #include &lt;stdint.h> #include &lt;stdio.h> #include &lt;stdlib.h> #include &lt;string.h> #include &lt;stdbool.h> #include &lt;time.h> /\* ================= binary search tree ================= \*/ typedef struct TreeNode { int key; struct TreeNode \*left, \*right; } TreeNode; static bool tree\_insert(TreeNode \*\*link, int key) { while (\*link != NULL) { if (key &lt; (\*link)->key) link = &(\*link)->left; else if (key > (\*link)->key) link = &(\*link)->right; else return false; } TreeNode \*n = malloc(sizeof \*n); if (n == NULL) return false; n->key = key; n->left = n->right = NULL; \*link = |
| … ağaçlar bu yüzden geliştirilmiştir ve çoğu dilin standart kütüphanesi de bunlardan birini kullanır. | … ağaçlar bu yüzden geliştirilmiştir ve C++'taki std::map ile Java'daki TreeMap gibi sıralı kaplar da böyle bir ağaç kullanır. |
| FNV-1a ya da daha iyisi kullanılmalı, tohum rastgele seçilmelidir. | Güvenilir anahtarlar için FNV-1a yeterlidir; saldırganın seçebildiği anahtarlar için rastgele gizli anahtarlı SipHash kullanılmalıdır. |
| … değeridir ve kova sayısını değiştirmek neredeyse her anahtar için sonucu değiştirir. Girdiler eski … | … değeridir ve kova sayısını değiştirmek birçok anahtar için sonucu değiştirir; sayı ikiye katlandığında anahtarların yaklaşık yarısı yer değiştirir. Girdiler eski … |

### Hafta 33 Agaclar ve Hash Tablolari (Sunum)

| Eski | Yeni |
|---|---|
| … bu değişmeze dayanır. Değişmez korunduğunda arama, her adımda kalan adayları yarıya indiren bir karşılaştırma dizisine dönüşür. | … bu değişmeze dayanır. Değişmez korunduğunda arama bir karşılaştırma dizisine dönüşür; ağaç dengeliyse her adım kalan adayları yarıya indirir. |
| FNV-1a ya da daha iyisi; rastgele tohum. | Güvenilir anahtarlar için FNV-1a; saldırganın seçebildiği anahtarlar için rastgele gizli anahtarlı SipHash. |
| … bucket\_count değeridir; kova sayısı değişince neredeyse her anahtar için sonuç değişir. Yerinde bırakılan girdilere, … | … bucket\_count değeridir; kova sayısı değişince birçok anahtar için sonuç değişir (sayı ikiye katlandığında yaklaşık yarısı için). Yerinde bırakılan girdilere, … |
| … düğüm &lt; sağ değişmezini korur; arama her adımda … | … düğüm &lt; sağ değişmezini korur; dengeli bir ağaçta arama her adımda … |

### Hafta 33 Agaclar ve Hash Tablolari Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … bulunur. Kova sayısı değişince sonuç neredeyse her anahtar için değişir; eski kovasında bırakılan … | … bulunur. Kova sayısı değişince sonuç birçok anahtar için değişir (sayı ikiye katlandığında yaklaşık yarısı için); eski kovasında bırakılan … |

### Hafta 34 Basarim ve Bellek Duzeni (Not)

| Eski | Yeni |
|---|---|
| … -o perf.s && grep -A20 'sum\_to:' perf.s"); puts(" the loop may have become a closed-form multiplication"); return EXIT\_SUCCESS; } | … -o perf.s && grep -A20 '^sum\_to' perf.s"); puts(" the loop may have become a single constant"); return EXIT\_SUCCESS; } |
| Erişim başına sekiz yerine bir önbellek satırı kullanılır | Sekiz erişimde bir yerine her erişimde yeni bir önbellek satırı gerekir |
| Sütun öncelikli aşama hemen hemen aynı sayıda komut çalıştırır, ama önbellek ıskalama oranı satır öncelikli aşamadakinden bir büyüklük mertebesi yüksektir. Farkı bu açıklar ve bunu iki sayıdan görmek mümkündür. | perf stat çalıştırmanın tamamını sayar, aşamaları ayırmaz. İki aşamayı karşılaştırmak için main içindeki öteki çağrılar yorum satırı yapılır, program derlenir ve her aşama tek başına ölçülür. O zaman sütun öncelikli aşamanın hemen hemen aynı sayıda komut çalıştırdığı, ama önbellek ıskalama oranının satır öncelikli aşamadakinden çok daha yüksek olduğu görülür. Farkı bu açıklar. |
| … perf.c -o perf.s sed -n '/^sum\_to:/,/ret/p' perf.s | … perf.c -o perf.s sed -n '/^sum\_to/,/ret/p' perf.s # GCC may name it sum\_to.constprop.0 |
| GCC, sürümüne göre bu toplamayı tanıyıp kapalı biçim olan n(n+1)/2'yi üretebilir. Bu durumda yüz milyon yineleme yerine üç komut çalışır. Karşılaştırma … | Tek çağrı 100000000 değerini verdiği için derleyici toplamı bu argüman için hesaplayıp bir sabit döndürebilir. Bu durumda yüz milyon yineleme yerine iki komut çalışır. Karşılaştırma … |
| … perf.c -o perf0.s sed -n '/^sum\_to:/,/ret/p' perf0.s # a … | … perf.c -o perf0.s sed -n '/^sum\_to/,/ret/p' perf0.s # a … |
| … aldıkları örnek payına göre sıralar. Optimize edilecek olan … | … aldıkları örnek payına göre sıralar. -O2 ile bu programın küçük static fonksiyonları main içine açılır; onları adlarıyla görmek için bu deneyde program -O2 -g -fno-inline ile derlenmelidir. Optimize edilecek olan … |

### Hafta 34 Basarim ve Bellek Duzeni (Sunum)

| Eski | Yeni |
|---|---|
| Bu haftanın çözümlü örneği de bir platformda böyle bir hata içerir: çıktı slaytına bakın. | Bu haftanın çözümlü örneği de böyle bir hatadan kaçınır: toplam long long türündedir, çünkü Windows'ta 32 bitlik long taşardı (çıktı slaytına bakın). |
| … -masm=intel; assembler yönergeleri çıkarılmıştır. GCC sürüme bağlı olarak bunun yerine kapalı biçimi, n(n+1)/2'yi üretebilir. | … -masm=intel; assembler yönergeleri çıkarılmıştır. GCC 11–15 de aynı sabiti sum\_to.constprop.0 etiketi altında üretir. |
| … -o perf.s && grep -A20 'sum\_to:' perf.s the loop may have become a closed-form multiplication | … -o perf.s && grep -A20 '^sum\_to' perf.s the loop may have become a single constant |
| Sütun öncelikli aşama, hemen hemen aynı komut sayısında, satır öncelikli aşamadan bir büyüklük mertebesi daha yüksek ıskalama oranı gösterir. Farkın açıklaması iki sayıyla görülür. | perf stat çalıştırmanın tamamını sayar; bu yüzden her aşama, yalnızca onu çağıran bir derlemeyle ayrı ölçülür. Sütun öncelikli aşama, hemen hemen aynı komut sayısında, satır öncelikli aşamadan çok daha yüksek ıskalama oranı gösterir. |
| … fonksiyonları örnek paylarına göre sıralar. En üstteki girdi … | … fonksiyonları örnek paylarına göre sıralar. -O2'de bu küçük static fonksiyonlar main içine açılır; adlarıyla görmek için -g -fno-inline ile derlenir. En üstteki girdi … |

### Hafta 34 Basarim ve Bellek Duzeni Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … artan (monotonic) bir saat de ayarlanmaz, ölçümlerde CLOCK\_MONOTONIC kullanılmasının … | … artan (monotonic) bir saat de sistem saati ayarlandığında sıçramaz, ölçümlerde CLOCK\_MONOTONIC kullanılmasının … |
| Yavaş bir programda perf stat, döngü başına çok az … | Yavaş bir programda perf stat, çevrim başına çok az … |
| A: döngü başına az komut, işlemcinin döngülerinin çoğunu beklemekle geçirdiğini … | A: çevrim başına az komut, işlemcinin çevrimlerinin çoğunu beklemekle geçirdiğini … |
| … alanına ihtiyacı vardır. Getirilen her 64 baytlık satır bir puandan biraz fazlasını ve döngünün hiç okumadığı yaklaşık 40 baytı getirir. | … alanına ihtiyacı vardır. Getirilen her 48 baytlık kaydın 40 baytını döngü hiç okumaz; bu yüzden 64 baytlık bir satır bir puandan biraz fazlasını getirir. |

### Hafta 35 Hata Ayiklama ve Test (Not)

| Eski | Yeni |
|---|---|
| gcc --coverage -O0 -o tests tests.c lib.c ./tests gcov lib.c … | gcc --coverage -O0 -c tests.c lib.c gcc --coverage -o tests tests.o lib.o ./tests gcov lib.c … |
| Girdi ikiye bölünür. Başarısızlık sürüyorsa o yarı tutulur; sürmüyorsa öteki yarı tutulur. | Girdi ikiye bölünür ve iki yarı da denenir. Başarısız olan yarı tutulur. İkisi de tek başına başarısız olmuyorsa hata iki yarıdan da bir şey gerektiriyor demektir; bu durumda daha küçük parçalar çıkarılır. |
| … CFLAGS="-std=c17 -Wall -Wextra -g -O1 -fsanitize=address,undefined" - name: static … | … CFLAGS="-std=c17 -Wall -Wextra -g -O1 -fsanitize=address,undefined -fno-sanitize-recover=undefined" - name: static … |
| gcc -std=c17 --coverage -O0 -o tests\_cov tests.c ./tests\_cov gcov tests.c … | gcc -std=c17 --coverage -O0 -c tests.c gcc --coverage -o tests\_cov tests.o ./tests\_cov gcov tests.c … |
| ./tests # 45 checks, 4 failed gdb ./tests (gdb) break map\_remove (gdb) run (gdb) finish (gdb) … | gcc -std=c17 -g -O0 -o tests tests.c ./tests # 45 checks, 4 failed gdb ./tests (gdb) break map\_remove (gdb) run # first stop: test\_empty, key "absent" (gdb) continue # next stop: test\_collisions, key "k10" (gdb) finish (gdb) … |
| Çözümleyici bu kod için uyarı vermemelidir. map\_destroy içindeki free(e->key) satırı silinirse çözümleyici sızıntıyı, sonuca varırken izlediği yolla birlikte bildirir. Üstelik program bir … | Çözümleyici bu kodda uyarı verir: map\_create fonksiyonunun NULL döndürdüğü, testin ise m'yi kullanmayı sürdürdüğü yolları bildirir; çünkü CHECK hatayı yazar ama testi durdurmaz. m NULL olduğunda testten dönülürse bu bulgu ortadan kalkar. map\_destroy içindeki free(e->key) satırı silinirse çözümleyici sızıntıyı da, sonuca varırken izlediği yolla birlikte bildirebilir. Üstelik program bir … |

### Hafta 35 Hata Ayiklama ve Test (Sunum)

| Eski | Yeni |
|---|---|
| Girdi yarıya bölünür. Başarısızlık sürüyorsa başarısız yarı tutulur; sürmüyorsa öbür yarı tutulur. | Girdi yarıya bölünür ve iki yarı da denenir. Başarısız olan yarı tutulur; ikisi de tek başına başarısız olmuyorsa daha küçük parçalar çıkarılır. |
| … CFLAGS="-std=c17 -Wall -Wextra -g -O1 -fsanitize=address,undefined" - name: valgrind … | … CFLAGS="-std=c17 -Wall -Wextra -g -O1 -fsanitize=address,undefined -fno-sanitize-recover=undefined" - name: valgrind … |
| … -Wall -Wextra -c tests.c -o /dev/null uyarı vermez. map\_destroy içindeki free(e->key) silinirse sızıntıyı izlediği yolla birlikte bildirir; program bir kez … | … -Wall -Wextra -c tests.c -o /dev/null, map\_create NULL döndürdüğü hâlde testin m'yi kullandığı yolları bildirir: denetimler hatayı yazar ama testi durdurmaz. map\_destroy içindeki free(e->key) silinirse sızıntıyı da izlediği yolla birlikte bildirebilir; program bir kez … |
| … 000 / 222 ≈ 12. Her yarılama programın bir kez çalıştırılmasıdır. | … 000 / 222 ≈ 12. Yarılardan biri her seferinde tek başına başarısız oluyorsa her yarılama programın bir ya da iki kez çalıştırılması demektir. |

### Hafta 36 Tanimsiz Davranis ve Guvenli Kodlama (Not)

| Eski | Yeni |
|---|---|
| … çevresindeki kod için, ne de daha önce olmuş herhangi bir şey … | … çevresindeki kod için, ne de programın bundan sonra yapacağı herhangi bir şey … |
| … göre bir nesneye yalnızca uyumlu türden bir sol değer (lvalue) üzerinden erişilebilir; char her durumda geçerli bir istisnadır. Derleyici bu kurala … | … göre bir nesneye yalnızca uyumlu türden, bu türün işaretli ya da işaretsiz karşılığından veya bir karakter türünden bir sol değer (lvalue) üzerinden erişilebilir. Derleyici bu kurala … |
| … içinde, bu işaretçi üzerinden erişilen nesneye başka hiçbir işaretçiden … | … içinde, bu işaretçi üzerinden erişilen nesne değiştiriliyorsa ona başka hiçbir işaretçiden … |
| … her yinelemede değerleri yeniden yükler ve döngüyü vektörleştiremez. restrict eklenince döngü … | … her yinelemede değerleri yeniden yükler ya da döngüyü vektörleştirmeden önce çalışma zamanında bir örtüşme denetimi ekler. restrict eklenince döngü … |
| … gösterir. Bu tür hataları bulmanın uygulanabilir tek yolu UBSan'dır, çünkü başka hiçbir araç bunları bildirmez: program çökmez, … | … gösterir. Bu tür hataları bulmanın en pratik yolu UBSan'dır, çünkü olağan bir derleme hiçbir şey bildirmez: program çökmez, … |
| -Wformat-security, -Wall ya da -Wextra ile gelmez. 29. haftadaki uyarı … | GCC'de -Wformat-security, -Wall ya da -Wextra ile gelmez (Clang'de varsayılan olarak açıktır). 29. haftadaki uyarı … |
| … çevredeki kod için, ne de daha önce olmuş herhangi bir şey … | … çevredeki kod için, ne de programın bundan sonra yapacağı herhangi bir şey … |
| … bir nesneye yalnızca uyumlu bir tür üzerinden erişilebilir, tek istisna char'dır. Derleyici bu kurala … | … bir nesneye yalnızca uyumlu bir tür, bu türün işaretli ya da işaretsiz karşılığı veya bir karakter türü üzerinden erişilebilir. Derleyici bu kurala … |
| … içinde, o işaretçi üzerinden erişilen nesneye başka hiçbir işaretçi … | … içinde, o işaretçi üzerinden erişilen nesne değiştiriliyorsa ona başka hiçbir işaretçi … |

### Hafta 36 Tanimsiz Davranis ve Guvenli Kodlama (Sunum)

| Eski | Yeni |
|---|---|
| … ne çevresindeki koda, ne de daha önce olmuş herhangi bir şeye … | … ne çevresindeki koda, ne de programın bundan sonra yapacağı herhangi bir şeye … |
| Bir nesneye yalnızca uyumlu türden bir sol değer (lvalue) üzerinden erişilebilir; char her yerde geçerli istisnadır. | Bir nesneye yalnızca uyumlu türden, bu türün işaretli ya da işaretsiz karşılığından veya bir karakter türünden bir sol değer (lvalue) üzerinden erişilebilir. |
| … kapsamda, bu işaretçi üzerinden erişilen nesneye başka hiçbir işaretçiden … | … kapsamda, bu işaretçi üzerinden erişilen nesne değiştiriliyorsa ona başka hiçbir işaretçiden … |
| … a'yı değiştirebilir: her yinelemede yeniden yükleme, vektörleştirme yok. Varsa döngü vektörleştirilebilir. | … a'yı değiştirebilir: her yinelemede yeniden yükleme gerekir ya da vektörleştirmeden önce çalışma zamanında örtüşme denetimi yapılır. Varsa döngü vektörleştirilebilir. |
| Başka hiçbir araç bildirmediği için bu hata sınıfını bulmanın tek uygulanabilir yolu UBSan'dır. | Olağan bir derleme hiçbir şey bildirmediği için bu hata sınıfını bulmanın en pratik yolu UBSan'dır. |

### Hafta 36 Tanimsiz Davranis ve Guvenli Kodlama Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … Son satır 0'dır, çünkü işaretsiz aritmetik, genişliğin kuvvetini modül alan bir sarma olarak tanımlıdır. | … Son satır 0'dır, çünkü işaretsiz aritmetikte sonuç, N bitlik bir tür için 2^N modülüne göre sarar ve bu davranış tanımlıdır. |
| … bir biçim dizgisi için uyarır. Bu seçenek -Wall ya da -Wextra içinde yoktur; uyarı seçeneklerine ayrıca eklenmelidir. | … bir biçim dizgisi için uyarır. GCC'de bu seçenek -Wall ya da -Wextra içinde yoktur; uyarı seçeneklerine ayrıca eklenmelidir. Clang'de varsayılan olarak açıktır. |

### Hafta 37 Tasinabilirlik (Not)

| Eski | Yeni |
|---|---|
| En az 2 | En az 16 bit |
| En az 4 | En az 32 bit |
| x86'da işaretli, ARM'de işaretsiz | x86'da işaretli, ARM Linux'ta işaretsiz |
| Karakter saymak için devam … | Karakterleri (tam olarak kod noktalarını) saymak için devam … |
| … bu sayede hatalı okunmaz, reddedilir. Gerçek ikili biçimlerin hepsinde bulunur. | … bu sayede hatalı okunmaz, reddedilir. İkili dosya biçimlerinin çoğunda bulunur. |
| … grep -A1 'first 20 bytes' xxd -l 20 record.bin # for comparison with a raw struct dump | … grep -A1 'first 20 bytes' |
| x86'da işaretli, ARM'de işaretsiz | x86'da işaretli, ARM Linux'ta işaretsiz |
| UTF-8'i bir bayt sınırında kırpmak | UTF-8'i herhangi bir baytta kırpmak |

### Hafta 37 Tasinabilirlik (Sunum)

| Eski | Yeni |
|---|---|
| … yalın char içinde tutmakx86'da işaretli, ARM'de işaretsiz. Çözüm: uint8\_t. | … yalın char içinde tutmakx86'da işaretli, ARM Linux'ta işaretsiz. Çözüm: uint8\_t. |

### Hafta 37 Tasinabilirlik Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … biçimi tanımlar. Yanlış bir dosya, yarım kalmış bir indirme ya da bir … | … biçimi tanımlar. Yanlış bir dosya, örneğin bir resim ya da bir … |

### Hafta 38 Tur Niteleyicileri ve Modern C (Not)

| Eski | Yeni |
|---|---|
| … içinde, bu işaretçi üzerinden erişilen nesneye başka hiçbir yoldan … | … içinde, bu işaretçi üzerinden erişilen nesne değiştiriliyorsa ona başka hiçbir yoldan … |
| … yinelemede değeri saklayıp yeniden yüklemek zorundadır ve döngüyü vektörleştiremez. İkinci … | … yinelemede değeri saklayıp yeniden yüklemek zorundadır; çalışma zamanında bir örtüşme denetimi eklemedikçe döngüyü vektörleştiremez. İkinci … |
| … \*/ static jmp\_buf recovery; static void level\_three(int depth) { printf(" level three, depth %d\n", depth); if (depth > 2) { puts(" jumping back, skipping every frame between"); longjmp(recovery, depth); /\* no cleanup runs \*/ } } static void level\_two(int depth) { printf(" level two\n"); level\_three(depth); } static void level\_one(int depth) { printf(" level one\n"); level\_two(depth); } int main(void) { puts("== restrict: the same loop, two contracts =="); int \*a = malloc(N \* sizeof \*a); int \*b = malloc(N \* sizeof \*b); int \*dst = malloc(N \* sizeof \*dst); if (a == NULL \|\|  | … \*/ static jmp\_buf recovery; static int landed; /\* set just before the jump \*/ static void level\_three(int depth) { printf(" level three, depth %d\n", depth); if (depth > 2) { puts(" jumping back, skipping every frame between"); landed = depth; longjmp(recovery, depth); /\* no cleanup runs \*/ } } static void level\_two(int depth) { printf(" level two\n"); level\_three(depth); } static void level\_one(int depth) { printf(" level one\n"); level\_two(depth); } int main(void) { puts("== restrict: the same loop, two contracts =="); int \*a = malloc(N \* sizeof \*a); int \*b = malloc(N \* siz |
| add\_restrict(a, a, b, N); /\* dst and a are the same array \*/ | add\_restrict(a + 1, a, b, N - 1); /\* dst and a overlap \*/ |
| Bu kod hiçbir uyarı vermeden derlenir ve tanımsız davranış içerir. Sonuç doğru da çıkabilir, vektör genişliğine bağlı olarak yanlış da. Hiçbir araç bunu bildirmez; bu yüzden restrict … | Bu kod çoğunlukla uyarı vermeden derlenir ve tanımsız davranış içerir. Sonuç doğru da çıkabilir, vektör genişliğine bağlı olarak yanlış da. GCC'nin -Wall içindeki -Wrestrict uyarısı yalnızca basit durumları yakalar; bu yüzden restrict … |
| … bir değeri değiştirebilir. Bu yüzden her yinelemede yeniden yükleme yapılır ve her seferinde tek öğe işlenir. restrict bu olasılığı … | … bir değeri değiştirebilir. Bu yüzden ya her yinelemede yeniden yükleme yapılıp tek öğe işlenir ya da önce çalışma zamanında örtüşme denetlenir. restrict bu olasılığı … |
| Böylece dilin anlatımı bitti; tanıtılacak başka C söz dizimi kalmadı. 39. haftada programın … | Böylece C17 dilinin anlatımı neredeyse bitti; \_Atomic ile \_Thread\_local 41. haftada ele alınacak. 39. haftada programın … |

### Hafta 38 Tur Niteleyicileri ve Modern C (Sunum)

| Eski | Yeni |
|---|---|
| Meşru Kullanım Üç Durumla Sınırlıdır | Üç Meşru Kullanım |
| … içinde, bu işaretçi aracılığıyla erişilen nesneye başka hiçbir yoldan … | … içinde, bu işaretçi aracılığıyla erişilen nesne değiştiriliyorsa ona başka hiçbir yoldan … |
| add\_restrict(a, a, b, N); /\* dst and … | add\_restrict(a + 1, a, b, N - 1); /\* dst and … |
| Sessizce derlenir. Sonuç doğru olabilir ya da vektör genişliğine bağlı olarak yanlış olabilir. Hiçbir araç bunu bildirmez. | Çoğunlukla sessizce derlenir. Sonuç doğru olabilir ya da vektör genişliğine bağlı olarak yanlış olabilir. GCC'nin -Wrestrict uyarısı (-Wall içinde) yalnızca basit durumları yakalar. |
| … back, skipping every frame between"); longjmp(recovery, depth); /\* no cleanup runs \*/ } } static void level\_two(int depth) { printf(" level two\n"); level\_three(depth); } static void level\_one(int depth) { printf(" level one\n"); level\_two(depth); } int landed = setjmp(recovery); if (landed == 0) { puts(" first pass, … | … back, skipping every frame between"); landed = depth; longjmp(recovery, depth); /\* no cleanup runs \*/ } } static void level\_two(int depth) { printf(" level two\n"); level\_three(depth); } static void level\_one(int depth) { printf(" level one\n"); level\_two(depth); } if (setjmp(recovery) == 0) { landed = 0; puts(" first pass, … |
| … recovery içine kaydeder ve 0 döndürür: landed = 0. | … recovery içine kaydeder ve 0 döndürür. |
| Dilin anlatımı tamamlandı: tanıtılacak başka C söz dizimi kalmadı. | C17 dilinin anlatımı neredeyse tamamlandı; \_Atomic ile \_Thread\_local 41. haftada ele alınır. |

### Hafta 39 Surecler ve Sinyaller (Not)

| Eski | Yeni |
|---|---|
| … sistemiyle buluştuğu katmanı ele alıyoruz. Unix'in C ile yazılmasının nedeni bu arayüzdür ve bütün kabuklar … | … sistemiyle buluştuğu katmanı ele alıyoruz. Bu katman Unix'in sistem çağrısı arayüzüdür ve bütün kabuklar … |
| fork ve exec boyunca miras alınır | fork ile, FD\_CLOEXEC ayarlı değilse exec ile de miras alınır |
| … bir sokette kısa okuma olağandır; boru dolduğunda kısa yazma da olağandır. Tam miktarın aktarıldığını … | … bir sokette kısa okuma olağandır; engellemesiz bir boruda ya da bir sinyal çağrıyı kestiğinde kısa yazma da görülebilir. Tam miktarın aktarıldığını … |
| … aynı değişken değerleriyle devam eder. Onları birbirinden ayırmanın tek yolu dönüş değeridir. | … aynı değişken değerleriyle devam eder. Program onları dönüş değerinden ayırt eder. |
| İşleyicide yalnızca standardın sinyal-güvenli (async-signal-safe) olarak saydığı fonksiyonlar çağrılabilir: write, \_exit, signal, kill ve birkaç düzine daha. printf, malloc … | İşleyicide yalnızca POSIX'in sinyal-güvenli (async-signal-safe) olarak saydığı fonksiyonlar çağrılabilir: write, \_exit, signal, kill ve yüzden fazla fonksiyon daha. printf, malloc … |
| … olarak okunup yazılması garanti edilen tek tür olmasıdır. | … olarak okunup yazılması garanti edilen bir tamsayı türü olmasıdır. |
| … { perror("sigaction"); return EXIT\_FAILURE; } printf("parent pid %ld\n\n", … | … { perror("sigaction"); return EXIT\_FAILURE; } setvbuf(stdout, NULL, \_IOLBF, 0); /\* flush at every newline, even to a file \*/ printf("parent pid %ld\n\n", … |
| … çağrısı bin kez döngüde çalıştırılırsa süreç tablosunun dolduğu görülür. Uzun süre çalışan … | … çağrısı bin kez döngüde çalıştırılırsa geride bin zombi kalır; süreç sınırına ulaşılınca fork çağrısı da başarısız olur. Uzun süre çalışan … |
| … aynı bellek içeriğiyle devam eder; bu yüzden onları başka hiçbir şey ayırt etmez. Bu noktadan sonra … | … aynı bellek içeriğiyle devam eder; yalnızca süreç kimlikleri farklıdır. Bu noktadan sonra … |

### Hafta 39 Surecler ve Sinyaller (Sunum)

| Eski | Yeni |
|---|---|
| … da sokette olağandır; kısa yazma boru dolduğunda olağandır. | … da sokette olağandır; kısa yazma ise engellemesiz bir boruda ya da bir sinyal çağrıyı kestiğinde görülebilir. |
| İkisini ayıran tek şey dönüş değeridir: çocukta 0, ebeveynde … | Program ikisini dönüş değerinden ayırt eder: çocukta 0, ebeveynde … |
| SA\_RESTART: sinyalin kestiği sistem çağrıları yeniden başlatılır. | SA\_RESTART: sinyalin kestiği sistem çağrılarının çoğu yeniden başlatılır; nanosleep, poll ve select başlatılmaz. |
| … atomik okunup yazılması garanti edilen tek tür. | … atomik okunup yazılması garanti edilen bir tamsayı türü. |
| Yalnızca standardın sinyal-güvenli (async-signal-safe) saydığı fonksiyonlar çağrılabilir: write, \_exit, signal, kill ve birkaç düzine daha. printf, malloc, … | Yalnızca POSIX'in sinyal-güvenli (async-signal-safe) saydığı fonksiyonlar çağrılabilir: write, \_exit, signal, kill ve yüzden fazla fonksiyon daha. printf, malloc, … |
| … support implicit function declarations [-Wimplicit-function-declaration] minishell.c:196:9: error: call to … | … support implicit function declarations [-Wimplicit-function-declaration] minishell.c:206:9: error: call to … |
| … atomik okunup yazılması garanti edilen tek türdür. | … atomik okunup yazılması garanti edilen bir tamsayı türüdür. |

### Hafta 40 Ag Programlama (Not)

| Eski | Yeni |
|---|---|
| … perror \*/ return -1; } for (struct addrinfo \*ai = list; ai != NULL; ai = ai->ai\_next) { int fd = socket(ai->ai\_family, ai->ai\_socktype, ai->ai\_protocol); if (fd &lt; 0) continue; if (connect(fd, ai->ai\_addr, ai->ai\_addrlen) == 0) break; /\* success \*/ close(fd); } freeaddrinfo(list); /\* … | … perror \*/ return -1; } int fd = -1; for (struct addrinfo \*ai = list; ai != NULL; ai = ai->ai\_next) { fd = socket(ai->ai\_family, ai->ai\_socktype, ai->ai\_protocol); if (fd &lt; 0) continue; if (connect(fd, ai->ai\_addr, ai->ai\_addrlen) == 0) break; /\* success \*/ close(fd); fd = -1; } freeaddrinfo(list); /\* … |
| SO\_REUSEADDR uygulamada zorunlu sayılır. Bir sunucu çıktıktan sonra çekirdek adresi iki dakikaya kadar TIME\_WAIT durumunda tutar … | SO\_REUSEADDR uygulamada zorunlu sayılır. Bir bağlantıyı önce sunucu kapattıysa çekirdek, sunucu çıktıktan sonra da adresi bir süre (Linux'ta 60 saniye) TIME\_WAIT durumunda tutar … |
| Sınır içinde yanıt gelmedi | TCP vazgeçti: karşı uç yanıt vermedi |
| … yok sayılır. signal(SIGPIPE, SIG\_IGN) satırını kaldırın, nc ile bağlanın ve sunucu yanıt verirken istemciyi öldürün. Sunucu süreci sonlanır; yani bir istemci bağlantıyı doğru anda keserek hizmeti durdurabilir. | … yok sayılır. signal(SIGPIPE, SIG\_IGN) satırını ve send\_all içindeki MSG\_NOSIGNAL bayrağını kaldırın, nc ile bağlanın ve sunucu yanıt verirken istemciyi öldürün. O istemciye hizmet eden çocuk süreç sonlanır. fork kullanmayan bir sunucuda bütün hizmet dururdu; yani bir istemci bağlantıyı doğru anda keserek hizmeti durdurabilirdi. |
| SO\_REUSEADDR. Satırı kaldırıp sunucuyu durdurun ve hemen yeniden başlatın: iki dakikaya kadar bind: Address already … | SO\_REUSEADDR. Satırı kaldırın, bir oturumu quit ile bitirin (bağlantıyı önce sunucu kapatır), sonra sunucuyu durdurup hemen yeniden başlatın: Linux'ta yaklaşık bir dakika boyunca bind: Address already … |
| Çünkü bir bağlantı kapandıktan sonra çekirdek, geç kalan paketleri yakalamak için adresi iki dakikaya kadar TIME\_WAIT durumunda tutar. … | Çünkü bağlantıyı önce kapatan tarafta çekirdek, geç kalan paketleri yakalamak için adresi bir süre (Linux'ta 60 saniye) TIME\_WAIT durumunda tutar. … |

### Hafta 40 Ag Programlama (Sunum)

| Eski | Yeni |
|---|---|
| SO\_REUSEADDR uygulamada zorunludur. Sunucu çıktıktan sonra çekirdek adresi iki dakikaya kadar TIME\_WAIT durumunda tutar; … | SO\_REUSEADDR uygulamada zorunludur. Bir bağlantıyı önce sunucu kapattıysa çekirdek, sunucu çıktıktan sonra da adresi bir süre (Linux'ta 60 saniye) TIME\_WAIT durumunda tutar; … |
| accept'in EINTR ile dönmesi olağandır: bir çocuk bitince SIGCHLD gelir. | accept'in EINTR ile dönmesi olağandır: Ctrl-C onu keser ve döngü stop bayrağını görür. SIGCHLD sonrasında ise SA\_RESTART sayesinde kendiliğinden yeniden başlar. |
| 1SIGPIPE yok sayılırsignal(SIGPIPE, SIG\_IGN) kaldırılıp sunucu yanıt verirken nc istemcisi öldürülürse sunucu süreci sonlanır. | 1SIGPIPE yok sayılırsignal(SIGPIPE, SIG\_IGN) ve MSG\_NOSIGNAL kaldırılıp sunucu yanıt verirken nc istemcisi öldürülürse ona hizmet eden çocuk süreç sonlanır. fork kullanmayan bir sunucuda sunucunun kendisi sonlanırdı. |
| 3SO\_REUSEADDRSatır kaldırılıp sunucu durdurulur ve hemen yeniden başlatılırsa iki dakikaya kadar bind: Address already … | 3SO\_REUSEADDRSatır kaldırılıp bir oturum quit ile bitirilir (bağlantıyı önce sunucu kapatır), sunucu durdurulup hemen yeniden başlatılırsa Linux'ta yaklaşık bir dakika bind: Address already … |
| Kapanan bağlantının adresi iki dakikaya kadar TIME\_WAIT'te kalır ve … | Bağlantıyı önce kapatan tarafta adres bir süre (Linux'ta 60 saniye) TIME\_WAIT'te kalır ve … |

### Hafta 40 Ag Programlama Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| B: bir bağlantı kapandıktan sonra çekirdek, başıboş paketleri yakalamak için adresi iki dakikaya varan bir süre TIME\_WAIT durumunda tutar; … | B: bağlantıyı önce kapatan tarafta çekirdek, başıboş paketleri yakalamak için adresi bir süre (Linux'ta 60 saniye) TIME\_WAIT durumunda tutar; … |
| send, örneğin soket tamponu dolmak üzereyken istenenden az bayt … | send, örneğin tamponu dolmak üzere olan engellemesiz bir sokette ya da bir sinyal çağrıyı kestiğinde istenenden az bayt … |

### Hafta 41 Eszamanlilik (Not)

| Eski | Yeni |
|---|---|
| Hem C11 hem POSIX arayüzleriyle iş parçacığı oluşturmak ve beklemek (join). | POSIX arayüzüyle iş parçacığı oluşturmak ve beklemek (join), C11'deki karşılığı olan &lt;threads.h> başlığını tanımak. |
| … sadedir ama daha az gerçeklenmiştir: glibc'de yakın zamana kadar yoktu, macOS'ta hâlâ yok. … | … sadedir ama daha az gerçeklenmiştir: glibc'ye ancak 2018'de, 2.28 sürümüyle geldi; macOS'ta hâlâ yok. … |
| … dört iş parçacığıyla çalıştırıldığında sonuç 4.000.000 çıkmaz. counter++ … | … dört iş parçacığıyla çalıştırıldığında sonuç çoğunlukla 4.000.000 çıkmaz. counter++ … |
| rand\_r ya da iş parçacığı başına bir üreteç | İş parçacığı başına bir üreteç (POSIX.1-2024 rand\_r'yi kaldırdı) |
| gdb -p $(pgrep … | sudo gdb -p $(pgrep … |
| … Özgün sürümler (strtok, localtime, strerror) paylaşılan statik depolamayı gösteren işaretçiler döndürür; bu yüzden onları … | … Özgün sürümler (strtok, localtime, strerror) sonucu ya da konumu paylaşılan statik depolamada tutar; bu yüzden onları … |

### Hafta 41 Eszamanlilik (Sunum)

| Eski | Yeni |
|---|---|
| … ancak daha az yaygın gerçeklenmiştir: glibc'de yakın zamana kadar yoktu, macOS'ta hâlâ yoktur. | … ancak daha az yaygın gerçeklenmiştir: glibc'ye ancak 2018'de, 2.28 sürümüyle geldi; macOS'ta hâlâ yoktur. |
| … dört iş parçacığıyla çalıştırıldığında sonuç 4.000.000 çıkmaz. | … dört iş parçacığıyla çalıştırıldığında sonuç çoğunlukla 4.000.000 çıkmaz. |
| … da durumu çağıran verir. Asıllar paylaşılan statik depolamaya işaretçi döndürür; iki iş parçacığı … | … da durumu çağıran verir. Asıllar sonucu ya da konumu paylaşılan statik depolamada tutar; iki iş parçacığı … |

### Hafta 42 Usta Isi C Kodu (Not)

| Eski | Yeni |
|---|---|
| Her çağrıda bir diziyi kopyalamak çok pahalıydı. Adres geçirmek ise yalnızca bir sözcüğe mal oluyordu. | B dilinde dizi adı zaten bir adresti; C bu davranışı korudu. Her diziyi kopyalamak da pahalı olurdu; adres tek bir sözcüktür. |
| Uzunluk öneki her dizgiye bir bayt ekler ve uzunluğu sınırlar. PDP-11'de bayt yüklemek … | 8 ya da 9 bitlik bir uzunluk alanı dizgiyi sınırlar; sayaç tutmak da sonlandırıcı koymaktan zahmetliydi. PDP-11'de bayt yüklemek … |
| C'nin 16, 18 ve 36 bitlik … | C'nin 1973'ten başlayarak 16, 32 ve 36 bitlik … |
| Donanımda sözcükten küçük boyutlar için aritmetik yoktu. | PDP-11'de bayt toplama ve çıkarma komutu yoktu; ikisi de bütün sözcüklerle çalışır. |
| … bir dil bugün de üretimdeki her işletim sistemi çekirdeğinde kullanılıyorsa, bunun nedeni … | … bir dil bugün de üretimdeki işletim sistemi çekirdeklerinin çoğunda kullanılıyorsa, bunun nedeni … |
| … > i varsayımını yapamazdı. Oysa bir döngü sayacını yazmaçta tutmasını ve döngüyü vektörleştirmesini sağlayan bu varsayımdır. | … > i varsayımını yapamazdı. Oysa döngünün kaç kez döneceğini hesaplamasına, int sayacı 64 bite genişletmesine ve döngüyü vektörleştirmesine bu varsayım yardım eder. |
| Önekler (sqlite3\_, redis\_), snake\_case, türler için … | Önekler (sqlite3\_, lua\_), snake\_case, türler için … |
| Standart öncesinden kalmıştır; yalnızca uyumluluk için durur. | Standart öncesinden kalmıştır; K&R listeleri C23'te kaldırıldı. |
| … davranışlı koddan ayıran bu döngüdür. | … davranışlı koddan ayıran bu döngüdür. musl'un asıl kaynağında bir önlem daha vardır: sözcükler GCC'nin \_\_may\_alias\_\_ niteliğini taşıyan bir türle okunur, başka derleyicilerde düz bayt döngüsü kullanılır. Çünkü karakterleri düz bir size\_t \* ile okumak 36. haftadaki katı takma ad kuralını çiğner. |
| Çünkü 64 KB belleği … | Çünkü C'nin öncülü olan B'de dizi adı zaten bir adresti; ayrıca 64 KB belleği … |
| … i varsayımını yapmasını da engellerdi. Döngü sayaçlarını yazmaçlarda tutmayı ve vektörleştirmeyi mümkün kılan bu varsayımdır. Maliyeti … | … i varsayımını yapmasını da engellerdi. Döngünün kaç kez döneceğini hesaplamayı, int sayaçları genişletmeyi ve vektörleştirmeyi kolaylaştıran bu varsayımdır. Maliyeti … |

### Hafta 42 Usta Isi C Kodu (Sunum)

| Eski | Yeni |
|---|---|
| Çeşitlilik16, 18 ve 36 bitlik … | Çeşitlilik16, 32 ve 36 bitlik … |
| Her çağrıda bir diziyi kopyalamak çok pahalıydı. Bir adres geçirmek tek bir sözcüğe mal oluyordu. | B dilinde dizi adı zaten bir adresti; C bu davranışı korudu. Her diziyi kopyalamak da pahalı olurdu; adres tek bir sözcüktür. |
| Uzunluk öneki dizgi başına bir bayta mal olur ve uzunluğu sınırlar. PDP-11'de bayt yüklemesi … | 8 ya da 9 bitlik bir uzunluk alanı dizgiyi sınırlar; sayaç tutmak da sonlandırıcı koymaktan zahmetliydi. PDP-11'de bayt yüklemesi … |
| Donanımda sözcükten küçük boyutlarda aritmetik yoktu. | PDP-11'de bayt toplama ve çıkarma komutu yoktu; ikisi de bütün sözcüklerle çalışır. |
| … iyileyicii + 1 > i varsayılamazdıDöngü sayacını yazmaca taşımaya ve vektörleştirmeye izin veren şey bu varsayımdır. | … iyileyicii + 1 > i varsayılamazdıDöngünün kaç kez döneceğini hesaplamaya, int sayacı 64 bite genişletmeye ve vektörleştirmeye bu varsayım yardım eder. |
| Standart öncesidir; yalnızca uyumluluk için bulunur. | Standart öncesidir; K&R listeleri C23'te kaldırıldı. |
| git clone --depth 1 git://git.musl-libc.org/musl cd musl wc … | git clone --depth 1 git://git.musl-libc.org/musl && cd musl wc … |
| Gerçekleme kabaca budur (ders notundaki biçimiyle). Zaten tamamen bilinen … | Gerçekleme kabaca budur; asıl kod \_\_may\_alias\_\_ nitelikli bir sözcük türüyle okur, çünkü düz size\_t ile okumak katı takma ad kuralını çiğnerdi (36. hafta). Zaten tamamen bilinen … |

### Hafta 42 Usta Isi C Kodu Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … > i varsayımını yapamazdı, oysa döngü sayaçlarını yazmaçlarda tutmasını ve döngüleri vektörleştirmesini sağlayan şey budur. | … > i varsayımını yapamazdı, oysa döngünün kaç kez döneceğini hesaplamasına, int sayaçları 64 bite genişletmesine ve döngüleri vektörleştirmesine bu varsayım yardım eder. |
| … yüzden elde yalnızca bir adres vardırB)1970'lerin makinelerinde her çağrıda bütün diziyi kopyalamak çok pahalıydıC)Önişlemci her dizi … | … yüzden elde yalnızca bir adres vardırB)Önceki dil olan B'de de adres kullanılıyordu; kopyalamak da pahalıydıC)Önişlemci her dizi … |
| B: 64 KB belleği olan bir PDP-11'de her çağrı için bir diziyi kopyalamak karşılanamazdı; bir adres … | B: B dilinde dizi adı zaten bir adresin yerini tutuyordu ve C bu davranışı korudu. 64 KB belleği olan bir PDP-11'de her çağrı için bir diziyi kopyalamak da karşılanamazdı; bir adres … |

### Hafta 43 Var Olan Kod Tabani (Not)

| Eski | Yeni |
|---|---|
| … ön koşulu n > 0'dır; bunu ilk satırdaki v[0] … | … ön koşulu n > 0'dır; bu, ilk satırdaki v[0] … |
| git add stats.c git commit -q … | git add stats.c check.sh git commit -q … |

### Hafta 44 Ortak Gelistirme ve Kod Incelemesi (Not)

| Eski | Yeni |
|---|---|
| Alıcısının hemen üzerinde çalışmaya başlayabileceği bir hata raporu açabilirsiniz. | Kullanıcılara ne yapmaları gerektiğini söyleyen bir değişiklik günlüğü kaydı yazabilirsiniz. |
| … the old config first — doubles peak memory for a case that should be rare. Testing New test reloads with a syntax error and checks the old config is still served. Full suite passes under ASan and UBSan. Risk The swap is not atomic; a concurrent reader could observe either version. That was already true and is out of scope here (#1240). | … the old config first — adds a copy that can itself fail, for a case that should be rare. Testing New test reloads with a syntax error and checks the old config is still served. Full suite passes under ASan and UBSan. Risk The swap takes no lock: a concurrent reader may still use the old config after it is freed. Already true before; out of scope (#1240). |
| … yazım hatası yorumu ile bir kullanım sonrası serbest bırakma (use-after-free) yorumu aynı … | … yazım hatası yorumu ile bir serbest bırakıldıktan sonra kullanım (use-after-free) yorumu aynı … |
| … da sabitlerin sırasını değiştirmek gibi. Ayrıntılarını 45. haftada ele … | … da sabitlerin sırasını değiştirmek gibi. Ayrıntıları 45. haftada ele … |
| … log çıktısından kopyalanmaz, kullanıcılar için yazılır: | … log çıktısından kopyalanmaz, kullanıcılar için yazılır. Aşağıdaki son kayıt bazı kullanıcıların kodunu bozduğu için sürüm ana sürümdür (major): |
| ## 2.3.0 — 2026-09-20 ### … | ## 3.0.0 — 2026-09-20 ### … |
| … istediği kusur tam olarak bu. Ayrıştırma başarısız olursa global\_config serbest bırakılmış belleği gösterir ve bir sonraki istek o belleği okur. Yeni yapılandırmayı bir … | … istediği kusur tam olarak bu. Bir sonraki satır global\_config'e ilklendirilmemiş bir blok, malloc başarısız olursa da NULL atar; çalışan yapılandırma ise artık yoktur. Yeni yapılandırmayı bir … |
| #include "config.h" /\* Load a configuration file and install it as the active config. \* On failure the previous configuration remains installed and is \* unchanged. The caller does not own the result. \* Returns 0 on success, -1 on failure with errno set where possible. \*/ int config\_reload(const char \*path) { int status = -1; FILE \*f = NULL; char \*buf = NULL; Config \*fresh = NULL; f = fopen(path, "r"); if (f == NULL) { goto cleanup; } buf = malloc(CONFIG\_MAX + 1); if (buf == NULL) { goto cleanup; } size\_t n = fread(buf, 1, CONFIG\_MAX, f); if (ferror(f)) { goto cleanup; } buf[n] = ' | #include "config.h" #include &lt;limits.h> /\* Load a configuration file and install it as the active config. \* On failure the previous configuration remains installed and is \* unchanged. The caller does not own the result. \* Returns 0 on success, -1 on failure with errno set where possible. \*/ int config\_reload(const char \*path) { int status = -1; FILE \*f = NULL; char \*buf = NULL; Config \*fresh = NULL; f = fopen(path, "r"); if (f == NULL) { goto cleanup; } buf = malloc(CONFIG\_MAX + 1); if (buf == NULL) { goto cleanup; } size\_t n = fread(buf, 1, CONFIG\_MAX, f); if (ferror(f)) { got |

### Hafta 44 Ortak Gelistirme ve Kod Incelemesi (Sunum)

| Eski | Yeni |
|---|---|
| Hata raporu | Değişiklik günlüğü |
| Alıcısının doğrudan işe koyulabileceği bir hata raporu açmak. | Kullanıcılara ne yapmaları gerektiğini söyleyen bir değişiklik kaydı yazmak. |
| … and UBSan. Risk The swap is not atomic; a concurrent reader could observe either version. That was already true and is out of scope here (#1240). | … and UBSan. Risk The swap takes no lock: a concurrent reader may still use the old config after it is freed. Already true before; out of scope (#1240). |
| … the old config first — doubles peak memory for a case … | … the old config first — adds a copy that can itself fail, for a case … |
| Yeni bir fonksiyon eklendiği için bu bir MINOR sürümdür: 2.3.0. | Yeni fonksiyon tek başına MINOR olurdu; ama parse\_line() artık daha katı davranıp bazı kullanıcıları etkilediği için bu bir MAJOR sürümdür: 3.0.0. |
| … (!parse\_long(value, &v) \|\| v &lt; 0) { goto cleanup; … | … (!parse\_long(value, &v) \|\| v &lt; 0 \|\| v > INT\_MAX) { goto cleanup; … |

### Hafta 45 Kutuphane Paketleme (Not)

| Eski | Yeni |
|---|---|
| Bu dosya kuruluysa kütüphaneyi kullanan … | Kaynak ağacında bu dosyanın adı intarray.pc.in'dir ve kurulu dosyadaki somut değerlerin yerinde @prefix@, @libdir@, @includedir@ ve @VERSION@ bulunur; bunları aşağıdaki Makefile doldurur. Dosya kuruluysa kütüphaneyi kullanan … |
| make install DESTDIR=/tmp/stage prefix=/usr … | make clean && make install DESTDIR=/tmp/stage prefix=/usr … |
| mkdir -p /tmp/consumer && cd /tmp/consumer cat > app.c &lt;&lt;'EOF' #include &lt;intarray.h> #include &lt;stdio.h> int main(void) { printf("compiled against %d.%d.%d, running %s\n", INTARRAY\_VERSION\_MAJOR, INTARRAY\_VERSION\_MINOR, INTARRAY\_VERSION\_PATCH, intarray\_version\_string()); IntArray \*a = intarray\_create(4); if (a == NULL) return 1; for (int i = 0; i &lt; 10; i++) intarray\_push(a, i \* i); printf("count %zu\n", intarray\_count(a)); intarray\_destroy(a); return 0; } EOF export PKG\_CONFIG\_PATH=/tmp/stage/usr/lib/pkgconfig pkg-config --cflags --libs intarray gcc app.c $(pkg-co | make clean && make install prefix=/tmp/inst # a private prefix, no root needed mkdir -p /tmp/consumer && cd /tmp/consumer cat > app.c &lt;&lt;'EOF' #include &lt;intarray.h> #include &lt;stdio.h> int main(void) { printf("compiled against %d.%d.%d, running %s\n", INTARRAY\_VERSION\_MAJOR, INTARRAY\_VERSION\_MINOR, INTARRAY\_VERSION\_PATCH, intarray\_version\_string()); IntArray \*a = intarray\_create(4); if (a == NULL) return 1; for (int i = 0; i &lt; 10; i++) intarray\_push(a, i \* i); printf("count %zu\n", intarray\_count(a)); intarray\_destroy(a); return 0; } EOF export PKG\_CONFIG\_PATH=/tmp |
| make && make install DESTDIR=/tmp/stage prefix=/usr cd /tmp/consumer && LD\_LIBRARY\_PATH=/tmp/stage/usr/lib ./app | make && make install prefix=/tmp/inst cd /tmp/consumer && LD\_LIBRARY\_PATH=/tmp/inst/lib ./app |

### Hafta 45 Kutuphane Paketleme (Sunum)

| Eski | Yeni |
|---|---|
| export PKG\_CONFIG\_PATH=/tmp/stage/usr/lib/pkgconfig pkg-config --cflags --libs intarray gcc app.c $(pkg-config --cflags --libs intarray) -o app LD\_LIBRARY\_PATH=/tmp/stage/usr/lib ./app | make clean && make install prefix=/tmp/inst export PKG\_CONFIG\_PATH=/tmp/inst/lib/pkgconfig pkg-config --cflags --libs intarray gcc app.c $(pkg-config --cflags --libs intarray) -o app LD\_LIBRARY\_PATH=/tmp/inst/lib ./app |

### Hafta 46 ABI ve Diller Arasi Calisma (Not)

| Eski | Yeni |
|---|---|
| … ama pratikte iki olgu önemlidir: küçük bir yapı yazmaçlarla, büyük bir yapı ise gizli bir işaretçiyle geçirilir ve bu eşik … | … ama pratikte iki olgu önemlidir: en çok 16 baytlık bir yapı yazmaçlarla geçirilebilir, daha büyüğü yığına kopyalanır (Windows x64 kopyanın adresini geçirir) ve bu eşik … |
| … ctypes.CDLL(os.path.abspath("libmathlib.so")) # Declare every signature. ctypes assumes int otherwise, and a wrong # assumption about a double is silent corruption, not an error. lib.ml\_add.argtypes = [ctypes.c\_int, … | … ctypes.CDLL(os.path.abspath("libmathlib.so")) # Declare every signature. Without argtypes ctypes refuses a float; # without restype it reads a double result as an int, silently. lib.ml\_add.argtypes = [ctypes.c\_int, … |
| … nm -D libmangled.so \| grep ' T ' \| head -3 nm -D libmangled.so \| grep ' T ' \| head -3 \| c++filt | … nm -D libmangled.so \| grep ml\_add nm -D libmangled.so \| grep ml\_add \| c++filt |
| … yer alır. volatile, derleyicinin bu ifadeyi başka yere taşımasını ya da silmesini engeller. | … yer alır. volatile, derleyicinin bu deyimi silmesini engeller; deyimin yeri çevredeki koda göre yine de değişebilir. |
| … bits = \_\_builtin\_popcount(x); /\* week 25, in one instruction \*/ if (\_\_builtin\_add\_overflow(a, … | … bits = \_\_builtin\_popcount(x); /\* week 25; one instruction with -mpopcnt \*/ if (\_\_builtin\_add\_overflow(a, … |
| ctypes'ta argtypes bildirmemek | ctypes'ta restype bildirmemek |
| Double değerler sessizce int olarak geçirilir | double sonuç sessizce int olarak okunur |
| Çağrı süresince bir başvuru tutun. | C çağırabildiği sürece bir başvuru tutun. |

### Hafta 46 ABI ve Diller Arasi Calisma (Sunum)

| Eski | Yeni |
|---|---|
| Bunlar yazılmazsa ctypes her yerde int varsayar. Bir double o zaman yanlış yazmaçta taşınır (xmm0 yerine rax): hata değil, sessiz bozulma. | argtypes yazılmazsa Python float'ı geçirmek ArgumentError verir. restype yazılmazsa ctypes sonucu int sayar: double xmm0'dayken eax okunur ve hiçbir hata görünmez. |
| volatile, derleyicinin bu deyimi taşımasını ya da silmesini engeller. | volatile, derleyicinin bu deyimi silmesini engeller; deyimin yeri çevredeki koda göre yine de değişebilir. |
| Çağrı süresince bir başvuru tutmak | C çağırabildiği sürece bir başvuru tutmak |

### Hafta 47 Olay Gudumlu GC (Not)

| Eski | Yeni |
|---|---|
| … kadar okuyup boşaltmak; yoksa kalanı kaybolur | … kadar okuyup boşaltmak; yoksa kalanı bildirilmeden bekler |
| … ev = { .data.fd = c->fd, .events = EPOLLIN }; if (c->out\_used > c->out\_sent) { ev.events \|= EPOLLOUT; } epoll\_ctl(epfd, EPOLL\_CTL\_MOD, c->fd, &ev); } static void conn\_queue(Connection \*c, const char \*data, size\_t n) { if (c->out\_used + n > BUF\_SIZE) { /\* client not draining \*/ c->closing = true; return; } memcpy(c->out + c->out\_used, data, n); c->out\_used += n; } /\* Framing, exactly as in week 40: a stream has no message boundaries. \*/ static void conn\_process\_input(Connection \*c) { char \*start = c->in; char \*nl; while ((nl = memchr(start, '\n', (size\_t)(c->in + c->in | … ev = { .data.fd = c->fd }; ev.events = c->closing ? 0 : EPOLLIN; /\* closing: read no more \*/ if (c->out\_used > c->out\_sent) { ev.events \|= EPOLLOUT; } epoll\_ctl(epfd, EPOLL\_CTL\_MOD, c->fd, &ev); } static void conn\_queue(Connection \*c, const char \*data, size\_t n) { if (c->out\_used + n > BUF\_SIZE) { /\* client not draining \*/ c->closing = true; return; } memcpy(c->out + c->out\_used, data, n); c->out\_used += n; } /\* Framing, exactly as in week 40: a stream has no message boundaries. \*/ static void conn\_process\_input(Connection \*c) { char \*start = c->in; char \*nl; while ( |
| … yaklaşık 8 KB bellek kullanır. Bağlantı sayısı beş bine … | … yaklaşık 8 KB bellek kullanır. Sunucunun kabuğunda açık dosya sınırı yükseltilip (ulimit -n 10000; varsayılan çoğu zaman 1024'tür) bağlantı sayısı beş bine … |

### Hafta 47 Olay Gudumlu GC (Sunum)

| Eski | Yeni |
|---|---|
| … gelene kadar boşaltmak; yoksa gerisi kaybolur | … gelene kadar boşaltmak; yoksa gerisi bildirilmeden bekler |
| … ev = { .data.fd = c->fd, .events = EPOLLIN }; if (c->out\_used > … | … ev = { .data.fd = c->fd }; ev.events = c->closing ? 0 : EPOLLIN; /\* closing: read no more \*/ if (c->out\_used > … |
| … close \*/ c->closing = true; c->out\_used = c->out\_sent; /\* nothing left to deliver \*/ break; } … | … close \*/ c->closing = true; /\* queued replies still go out \*/ break; } … |
| … EINTR) continue; c->closing = true; return; } c->out\_used … | … EINTR) continue; c->closing = true; c->out\_used = c->out\_sent; /\* undeliverable: drop it \*/ return; } c->out\_used … |
| Bağlantı sayısı beş bine … | Sunucunun açık dosya sınırı önce yükseltilip (ulimit -n 10000) bağlantı sayısı beş bine … |
| Karşı taraf kapattı: closing kurulur, bekleyen çıktı atılır (out\_used = out\_sent) ve döngüden çıkılır. | Karşı taraf göndermeyi bitirdi: closing kurulur ve döngüden çıkılır. Tampondaki yanıtlar soket kapatılmadan önce gönderilir. |

### Hafta 48 Fuzzing ve Guvenlik Testi (Not)

| Eski | Yeni |
|---|---|
| clang -g -O1 -fsanitize=fuzzer,address,undefined \ -o fuzz\_parser fuzz\_parser.c … | clang -g -O1 -fsanitize=fuzzer,address,undefined \ -fno-sanitize-recover=undefined \ -o fuzz\_parser fuzz\_parser.c … |
| Sanitizer olmadan yapılan … | UBSan varsayılan olarak raporunu yazar ve programı sürdürür; -fno-sanitize-recover=undefined programı durdurur, böylece fuzzer bunu bir çökme olarak kaydeder. Sanitizer olmadan yapılan … |
| clang -g -O1 -fsanitize=fuzzer,address,undefined \ -o fuzz\_parser fuzz\_parser.c … | clang -g -O1 -fsanitize=fuzzer,address,undefined \ -fno-sanitize-recover=undefined \ -o fuzz\_parser fuzz\_parser.c … |
| … it BEFORE allocating \*/ } c->values = calloc((size\_t)n, … | … it BEFORE allocating \*/ } free(c->values); /\* the key may appear twice \*/ c->values = calloc((size\_t)n, … |

### Hafta 48 Fuzzing ve Guvenlik Testi (Sunum)

| Eski | Yeni |
|---|---|
| … taşma, hatalı kaydırmalar, hizasız erişim | … taşma, hatalı kaydırmalar, hizasız erişim (-fno-sanitize-recover ile) |

### Hafta 48 Fuzzing ve Guvenlik Testi Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| A)Bir sanitizer da etkinleştirilmedikçe kapsam yönlendirmesi kapalıdır.B)Yalnızca çökme, takılma ve iptaller gözlenir; taşma sessizce geçmiştir.C)Bellek ayıran bir fuzz hedefinin taşma bulmasına hiçbir zaman izin verilmez.D)Taşmanın bildirilmesi için tohum derleminin boş olması gerekir. | A)Bir sanitizer da etkinleştirilmedikçe kapsama güdümü kapalıdır.B)Yalnızca çökme, takılma ve iptaller gözlenir; taşma sessizce geçmiştir.C)Bellek ayıran bir fuzz hedefinin taşma bulmasına hiçbir zaman izin verilmez.D)Taşmanın bildirilmesi için başlangıç girdi kümesinin boş olması gerekir. |
| clang -g -O1 -fsanitize=fuzzer,address,undefined \ -o fuzz\_header fuzz\_header.c … | clang -g -O1 -fsanitize=fuzzer,address,undefined \ -fno-sanitize-recover=undefined \ -o fuzz\_header fuzz\_header.c … |

### Hafta 49 Gomulu C ve Capraz Derleme (Not)

| Eski | Yeni |
|---|---|
| … vardır. Tek adres uzayı kullanan Cortex-M bile flash'ı 0x08000000'a, RAM'i 0x20000000'a yerleştirir. Bu yüzden bir … | … vardır. Tek adres uzayı kullanan Cortex-M'de de flash ile RAM ayrı adreslerdedir; örneğin bir STM32'de flash 0x08000000'da, RAM 0x20000000'dadır. Bu yüzden bir … |
| … sizin yazmanız gereken \_write'ı çağıran ve sorunsuz bağlanan bir printf da vardır. İlk gömülü printf … | … sizin yazmanız gereken \_write'ı çağıran bir printf da vardır. \_write yoksa bağlama başarısız olur; --specs=nosys.specs ise boş bir taslak ekler. İlk gömülü printf … |
| … flash by the startup code. \*/ static uint32\_t boot\_marker = 0xDEADBEEF; /\* Zero-initialized: lives in .bss, cleared by the startup code. \*/ static uint32\_t counter; static uint8\_t buffer[256]; static … | … flash by the startup code. volatile, or the optimizer folds the value into the code. \*/ static volatile uint32\_t boot\_marker = 0xDEADBEEF; /\* Zero-initialized: lives in .bss, cleared by the startup code. \*/ static uint32\_t counter; static volatile uint8\_t buffer[256]; static … |
| … -O2 -Wall -Wextra -g \ -T firmware.ld -o … | … -O2 -Wall -Wextra -g \ -fno-tree-loop-distribute-patterns \ -T firmware.ld -o … |
| … için Ctrl-A, ardından X'e basın. | … için Ctrl-A, ardından X'e basın. -fno-tree-loop-distribute-patterns bayrağı gereklidir: GCC -O2 ile iki başlangıç döngüsünü memcpy ve memset çağrılarına dönüştürebilir, -nostdlib ile de bu fonksiyonları sağlayan bir kütüphane yoktur. |
| … dec hex filename 1284 4 264 1552 610 firmware.elf | … dec hex filename 1284 4 260 1548 60c firmware.elf |
| … 4 bayt ilklendirilmiş veri ve 264 bayt sıfırlanmış veri var. Bunu aynı programın ana makine için derlenmiş hâliyle karşılaştırın: barındırılan bir hello world programına megabaytlarca C kütüphanesi bağlanır. Buradaki imajın tamamı ise bu paragrafın HTML kodundan bile küçüktür. | … 4 bayt ilklendirilmiş veri ve 260 bayt sıfırlanmış veri var. Bunu aynı programın ana makine için derlenmiş hâliyle karşılaştırın: barındırılan bir hello world programına megabaytlarca C kütüphanesi bağlanır. Buradaki imajın tamamı ise yaklaşık 1,3 KB'dir. |
| … gelir; yani işletim sistemi yoktur. Bağımsız ortamı seçen de bu alandır: süreç yükleyicisi yoktur, sistem çağrısı yoktur ve barındırılan standart kütüphane güvence altında değildir. | … gelir; yani işletim sistemi yoktur. Süreç yükleyicisi ve sistem çağrısı da yoktur. Derleyiciyi bağımsız ortam kipine geçiren ise bu ad değil, -ffreestanding bayrağıdır. |
| Çünkü genellikle bellek yönetim birimi yoktur, dolayısıyla hataya yol açacak geçersiz bir adres de yoktur. Yazma işlemi başka … | Çünkü genellikle bellek yönetim birimi yoktur; işlemci yalnızca karşılığı olmayan bir adreste hata verir, başka bir şeye ait bellekte vermez. Yazma işlemi başka … |

### Hafta 49 Gomulu C ve Capraz Derleme (Sunum)

| Eski | Yeni |
|---|---|
| Bir Cortex-M tek adres uzayı kullanır, ama flash'ı 0x08000000'a, RAM'i 0x20000000'a yerleştirir. | Bir Cortex-M tek adres uzayı kullanır. Örneğin bir STM32'de flash 0x08000000'da, RAM 0x20000000'dadır. |
| … newlib ile gelir. Bu alt kümede bir printf da vardır; bağlanır, ama sizin sağlamanız gereken \_write'ı çağırır. | … newlib ile gelir. Bu alt kümedeki printf, sizin sağlamanız gereken \_write'ı çağırır; --specs=nosys.specs yalnızca boş bir taslak ekler. |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| … hemen ardındaki \_bss\_start'tan başlar. .bss 264 bayttır: 66 sözcük. | … hemen ardındaki \_bss\_start'tan başlar. .bss 260 bayttır: 65 sözcük. |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 66 geçişten sonra p, \_bss\_end'e (0x2000010C) eşittir: counter ve … | 65 geçişten sonra p, \_bss\_end'e (0x20000108) eşittir: counter ve … |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| 0x20000108 | 0x20000104 |
| .bss[65] | .bss[64] |
| main bir gün dönerse yürütme, flash'ta ardından ne geliyorsa oraya kaymak yerine burada durur. | main bir gün dönerse yürütme, hazırlanmamış bir adrese dönmek yerine burada durur. |
| … flash by the startup code. \*/ static uint32\_t boot\_marker = 0xDEADBEEF; /\* Zero-initialized: lives in .bss, cleared by the startup code. \*/ static uint32\_t counter; static uint8\_t buffer[256]; | … flash by the startup code. volatile, or the optimizer folds the value into the code. \*/ static volatile uint32\_t boot\_marker = 0xDEADBEEF; /\* Zero-initialized: lives in .bss, cleared by the startup code. \*/ static uint32\_t counter; static volatile uint8\_t buffer[256]; |
| -lgcc, derleyicinin çağırabileceği yardımcı fonksiyonları sağlar; örneğin bölme komutu olmayan yongalarda bölme. | -lgcc, bölme komutu olmayan yongalarda bölme gibi yardımcı fonksiyonları sağlar. -fno-tree-loop-distribute-patterns, GCC'nin başlangıç döngülerini burada bulunmayan memcpy ve memset çağrılarına dönüştürmesini engeller. |
| … sabit, 4 bayt ilklendirilmiş veri, 264 bayt sıfırlanmış veri. … | … sabit, 4 bayt ilklendirilmiş veri, 260 bayt sıfırlanmış veri. … |
| .text 0x00000000 2879 bytes .data 0x20000000 0 bytes .bss 0x20000000 4 bytes first 8 … | .text 0x00000000 3067 bytes .data 0x20000000 4 bytes .bss 0x20000004 260 bytes first 8 … |
| ELF başlıklarından okundu. Clang, boot\_marker ile buffer'a hiç yazılmadığını gördü ve onları sabite dönüştürdü; bu yüzden RAM'de yalnızca counter yer kaplar. | ELF başlıklarından okundu. .bss'de counter ile buffer vardır: 4 + 256 bayt. volatile olmasaydı Clang, boot\_marker ile buffer'a hiç yazılmadığını görüp onları sabite dönüştürür, RAM'de yalnızca counter yer kaplardı. |
| … bu fonksiyon \_write ile biter. UART'ı süren bir \_write sağlanmadıkça metin hiçbir yere gitmez. | … bu fonksiyon \_write ile biter. \_write yalnızca nosys.specs'in boş taslağıysa metin hiçbir yere gitmez; UART'ı süren bir \_write yazılmalıdır. |
| … + bss = 4 + 264 = 268 bayt. | … + bss = 4 + 260 = 264 bayt. |
| reset\_handler hiç hazırlanmamış bir adrese döner ve yürütme bellekte ardından ne geliyorsa oraya kayar. | reset\_handler'ı çağıran bir kod yoktur; LR hâlâ reset değeri olan 0xFFFFFFFF'i tutar. Dönüş oraya atlar ve işlemci hata verir; burada yürütme default\_handler'da biter. |
| MMU olmadığı için geçersiz adres de yoktur, hiçbir şey hataya yol açmaz. Yazma bir değişkene, … | MMU yoktur. İşlemci yalnızca karşılığı olmayan bir adreste hata verir; RAM ve çevre birimi yazmaçları her yazmayı kabul eder. Yazma bir değişkene, … |

### Hafta 49 Gomulu C ve Capraz Derleme Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … boot\_marker .data bölgesindedir; ilk değeri flaşta durur ve sıfırlama işleyicisi onu RAM'e kopyalar. counter imajda yer tutmayan .bss bölgesindedir: yalnızca boyutu kaydedilir ve sıfırlama işleyicisi o kadar RAM'i siler. RAM açılışta başlatılmaz. | … boot\_marker .data bölgesindedir; ilk değeri flash'ta durur ve reset işleyicisi onu RAM'e kopyalar. counter imajda yer tutmayan .bss bölgesindedir: yalnızca boyutu kaydedilir ve reset işleyicisi o kadar RAM'i sıfırlar. RAM açılışta ilklendirilmez. |
| … sistem çağrısı olmaması demektir; bu da bağımsız (freestanding) ortamı seçer. Araç zinciri yine … | … sistem çağrısı olmaması demektir; bu yüzden bağımsız (freestanding) ortam için, -ffreestanding ile derlenir. Araç zinciri yine … |
| … bir koruma birimi bulunur) ve adres uzayının tamamı gerçektir: flash, RAM ve çevre birimi yazmaçları. Başıboş bir yazma … | … bir koruma birimi bulunur) ve RAM ile çevre birimi yazmaçları her yazmaya açıktır; yalnızca karşılığı olmayan bir adres hataya yol açar. Başıboş bir yazma … |
| … main bir gün dönerse döngü, yürütmenin flash'ta ardından ne geliyorsa oraya kaymasını önler. | … main bir gün dönerse döngü, reset\_handler'ın hazırlanmamış bir adrese dönmesini önler. |

### Hafta 50 Donanim Yazmaclari (Not)

| Eski | Yeni |
|---|---|
| Bu biçim basittir ve satıcı başlıklarının çoğu bunu kullanır. Sakıncaları 28. haftada … | Bu biçim basittir ve eski satıcı başlıklarında sık görülür. Sakıncaları 28. haftada … |

### Hafta 50 Donanim Yazmaclari (Sunum)

| Eski | Yeni |
|---|---|
| Basittir ve satıcı başlıklarının çoğu bu biçimi kullanır. | Basittir ve eski satıcı başlıklarında sık görülür. |

### Hafta 50 Donanim Yazmaclari Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| Kılavuz, ICR yazmacının 4. bitinin bire yazınca temizlenen (write-one-to-clear) bir bit olduğunu ve aynı yazmacın öbür bitlerinin de böyle bayraklar … | Bir yonganın kılavuzu, ICR okununca bekleyen bayrakların döndüğünü, 4. bitin bire yazınca temizlenen (write-one-to-clear) bir bit olduğunu ve öbür bitlerin de böyle bayraklar … |

### Hafta 51 Kesmeler ve Gercek Zaman (Not)

| Eski | Yeni |
|---|---|
| Olay gelir. İşlemci yürüttüğü komutu yarıda kesemez, bu yüzden ilk maliyet o komutu bitirmektir. Bu süre çoğu komut için kısadır, ama bir bölme ya da çok yazmaçlı bir taşıma komutu için uzundur. | Olay gelir. İlk maliyet yürütülmekte olan komuttur; bu genellikle birkaç çevrimdir. Cortex-M3 en uzun komutları beklemez: bölmeyi ya da çok yazmaçlı taşımayı keser, sonra baştan başlatır ya da kaldığı yerden sürdürür. |
| 1–30 çevrim | birkaç çevrim |
| Kritik kodda uzun komutlardan kaçının | Çekirdek belirler |
| … } void uart0\_handler(void) { isr\_entries++; while ((UART0->FR & FR\_RXFE) == 0) { /\* drain the FIFO \*/ uint8\_t byte = (uint8\_t)(UART0->DR & 0xFFu); uint8\_t next = (uint8\_t)((rx\_head + 1u) % RX\_SIZE); if (next == rx\_tail) { rx\_dropped++; /\* buffer full \*/ } else { rx\_buf[rx\_head] = byte; rx\_head = next; /\* publish after the data \*/ } } UART0->ICR = ICR\_RXIC; /\* acknowledge, or we re-enter forever \*/ } /\* ---------- consumer side ---------- \*/ static bool rx\_get(uint8\_t \*out) { if (rx\_tail == rx\_head) return false; /\* empty \*/ \*out = rx\_buf[rx\_tail]; rx\_tail  | … } void uart0\_handler(void) { isr\_entries++; UART0->ICR = ICR\_RXIC; /\* acknowledge first, then drain \*/ while ((UART0->FR & FR\_RXFE) == 0) { /\* drain the FIFO \*/ uint8\_t byte = (uint8\_t)(UART0->DR & 0xFFu); uint8\_t next = (uint8\_t)((rx\_head + 1u) % RX\_SIZE); if (next == rx\_tail) { rx\_dropped++; /\* buffer full \*/ } else { rx\_buf[rx\_head] = byte; rx\_head = next; /\* publish after the data \*/ } } } /\* ---------- consumer side ---------- \*/ static bool rx\_get(uint8\_t \*out) { if (rx\_tail == rx\_head) return false; /\* empty \*/ \*out = rx\_buf[rx\_tail]; rx\_tail = (uin |
| UART0->ICR = ICR\_RXIC; satırını yoruma alıp programı yeniden çalıştırın. İlk bayt geldiği … | uart0\_handler içinde yalnızca isr\_entries++; satırını bırakıp programı yeniden çalıştırın. (Bu UART'ta yalnızca ICR satırını kaldırmak yetmez: baytı DR'den okumak da alma isteğini temizler.) İlk bayt geldiği … |
| printf 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaq' \ \| qemu-system-arm … | ( head -c 2000 /dev/zero \| tr '\0' a; sleep 1; printf q ) \ \| qemu-system-arm … |
| rx\_dropped sıfırdan farklı çıkar. Tampon 64 bayttır … | rx\_dropped sıfırdan farklı çıkar. q bir saniye sonra gönderilir; hemen gönderilse o da atılabilir ve program hiç bitmezdi. Tampon 64 bayttır … |

### Hafta 51 Kesmeler ve Gercek Zaman (Sunum)

| Eski | Yeni |
|---|---|
| Olay gelir. İşlemci yürütmekte olduğu komutu yarıda bırakamaz; ilk maliyet o komutu bitirmektir. Bir bölme ya da çok yazmaçlı bir taşıma için bu süre uzundur. | Olay gelir. İlk maliyet yürütülmekte olan komuttur; bu genellikle birkaç çevrimdir. Cortex-M3 en uzun komutları beklemez: bölmeyi ya da çok yazmaçlı taşımayı keser, sonra baştan başlatır ya da kaldığı yerden sürdürür. |
| Kritik kodda uzun komutlardan kaçınmak | Çekirdek belirler |
| void uart0\_handler(void) { isr\_entries++; while ((UART0->FR & FR\_RXFE) == 0) { /\* drain the FIFO \*/ uint8\_t byte = (uint8\_t)(UART0->DR & 0xFFu); uint8\_t next = (uint8\_t)((rx\_head + 1u) % RX\_SIZE); if (next == rx\_tail) { rx\_dropped++; /\* buffer full \*/ } else { rx\_buf[rx\_head] = byte; rx\_head = next; /\* publish after the data \*/ } } UART0->ICR = ICR\_RXIC; /\* acknowledge, or we re-enter forever \*/ } | void uart0\_handler(void) { isr\_entries++; UART0->ICR = ICR\_RXIC; /\* acknowledge first, then drain \*/ while ((UART0->FR & FR\_RXFE) == 0) { /\* drain the FIFO \*/ uint8\_t byte = (uint8\_t)(UART0->DR & 0xFFu); uint8\_t next = (uint8\_t)((rx\_head + 1u) % RX\_SIZE); if (next == rx\_tail) { rx\_dropped++; /\* buffer full \*/ } else { rx\_buf[rx\_head] = byte; rx\_head = next; /\* publish after the data \*/ } } } |
| Son satır kesmeyi onaylar. Kaynak temizlenmezse işleyici sonsuza dek yeniden girer. | İstek döngüden önce onaylanır; böylece döngü sırasında gelen bir bayt yeni bir istek oluşturur. |
| … çağrılır: UART'ta alma kesmesi (IM\_RXIM) açılır, bekleyenler temizlenir ve NVIC'te IRQ 5 etkinleştirilir. | … çağrılır: UART'ta alma kesmesi (IM\_RXIM) ile NVIC'te IRQ 5 açılır. FIFO kapalıdır; bu yüzden her bayt bir kesme oluşturur. |
| … tick "); put\_uint(tick\_count); puts\_raw("\n"); } if (tick\_count % 5000 == 0 && tick\_count > 0) { … | … tick "); put\_uint(tick\_count); puts\_raw("\n"); } uint32\_t now = tick\_count; /\* one read, two tests \*/ if (now % 5000 == 0 && now > 0) { … |
| UART0->ICR = ICR\_RXIC; yoruma alınmıştır. Bir bayt gelir … | uart0\_handler yalnızca isr\_entries++; satırına indirilmiştir: ne DR'yi okur ne de ICR'ye yazar. Bir bayt gelir … |
| printf 'aaaa…(72 a)…q' \ \| qemu-system-arm … | ( head -c 2000 /dev/zero \| tr '\0' a; sleep 1; printf q ) \ \| qemu-system-arm … |
| Bu komut 72 tane a ve bir q gönderir. Tampon 64 bayttır … | Bu komut 2000 tane a, bir saniye sonra da q gönderir; hemen gönderilse q'nun kendisi de atılabilirdi. Tampon 64 bayttır … |

### Hafta 51 Kesmeler ve Gercek Zaman Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … vektör tablosu girişi hâlâ sıfır duruyor.C)İşleyici, ICR'deki kaynağı silmeden geri dönüyor.D)İşleyicide \_\_attribute\_\_((interrupt)) işareti … | … vektör tablosu girişi hâlâ sıfır duruyor.C)İşleyici DR'yi okumadan ve ICR'ye yazmadan dönüyor.D)İşleyicide \_\_attribute\_\_((interrupt)) işareti … |
| … ve bu sonsuza dek sürer. Dönmeden önce silme bitini yazın (UART0->ICR = ICR\_RXIC;). Dolu bir tampon … | … ve bu sonsuza dek sürer. Bu UART'ta baytı okumak alma isteğini temizler; silme bitini yazmak da (UART0->ICR = ICR\_RXIC;) aynı işi görür. Dolu bir tampon … |
| İşlemci önce yürütmekte olduğu komutu bitirir (1–30 çevrim; bölme ya da çok yazmaçlı taşıma en uzunudur). Ardından donanım sekiz … | İşlemci önce yürütmekte olduğu komutu bitirir; bu genellikle birkaç çevrim sürer. Cortex-M3 bölmeyi ve çok yazmaçlı taşımayı ise keser, sonra baştan başlatır ya da kaldığı yerden sürdürür. Ardından donanım sekiz … |
| (1) Kesmeyi hiç onaylamıyor; bu yüzden sonsuza dek yeniden girilir. (2) printf işleyicide … | (1) Kesmeyi hiç onaylamıyor. Bu UART'ta FIFO'yu boşaltmak alma isteğini de temizler; ama başka kaynakların çoğunda işleyiciye sonsuza dek yeniden girilirdi. (2) printf işleyicide … |
| … tampona taşımalı, attıklarını saymalı ve kesmeyi onaylamalıdır: | … tampona taşımalı, attıklarını saymalı ve okumaya başlamadan önce kesmeyi onaylamalıdır: |
| void uart0\_handler(void) { while ((UART0->FR & FR\_RXFE) == 0) { uint8\_t byte = (uint8\_t)(UART0->DR & 0xFFu); uint8\_t next = (uint8\_t)((rx\_head + 1u) % RX\_SIZE); if (next == rx\_tail) { rx\_dropped++; /\* full: drop, never block \*/ } else { rx\_buf[rx\_head] = byte; rx\_head = next; /\* publish after the data \*/ } } UART0->ICR = ICR\_RXIC; /\* acknowledge \*/ } | void uart0\_handler(void) { UART0->ICR = ICR\_RXIC; /\* acknowledge first \*/ while ((UART0->FR & FR\_RXFE) == 0) { uint8\_t byte = (uint8\_t)(UART0->DR & 0xFFu); uint8\_t next = (uint8\_t)((rx\_head + 1u) % RX\_SIZE); if (next == rx\_tail) { rx\_dropped++; /\* full: drop, never block \*/ } else { rx\_buf[rx\_head] = byte; rx\_head = next; /\* publish after the data \*/ } } } |

### Hafta 52 Baglayici Betikleri (Not)

| Eski | Yeni |
|---|---|
| … baytlık scratch ile counter'ın toplamıdır. Bir .data değişkeni … | … baytlık scratch ile counter'ın toplamıdır. (Bu dökümlerde betiğin .stack için ayırdığı 4 KB gösterilmemiştir: size onu bss'e ekler, objdump -h ise ayrı bir bölüm olarak listeler.) Bir .data değişkeni … |
| \_\_attribute\_\_((section(".rodata"))) static const uint32\_t … | \_\_attribute\_\_((section(".rodata"), used)) static const uint32\_t … |

### Hafta 52 Baglayici Betikleri (Sunum)

| Eski | Yeni |
|---|---|
| … counter. Yalnızca RAM'de yer kaplar. | … counter. Yalnızca RAM'de yer kaplar. .stack'in ayırdığı 4 KB burada gösterilmemiştir; size onu da bss'e ekler. |

### Hafta 53 Kisitli Kaynaklarla Programlama (Not)

| Eski | Yeni |
|---|---|
| MISRA C, JPL'nin uçuş kuralları ve otomotiv ile tıp alanındaki standartların çoğu, ilk kurulumdan sonra dinamik bellek ayırmayı yasaklar. Bunun dört nedeni … | MISRA C dinamik bellek ayırmayı tümüyle, JPL'nin uçuş kuralları ise ilk kurulumdan sonra yasaklar; otomotiv ve tıp alanındaki birçok proje aynı kurallara uyar. Bunun dört nedeni … |
| … Block \*next; } Block; static uint8\_t pool\_storage[POOL\_BLOCKS \* POOL\_BLOCK\_SIZE]; … | … Block \*next; } Block; static \_Alignas(max\_align\_t) uint8\_t /\* used as Block: must be aligned \*/ pool\_storage[POOL\_BLOCKS \* POOL\_BLOCK\_SIZE]; … |
| … sistemlerde sık başvurulan bir yoldur: 256 girişli bir … | … sistemlerde sık başvurulan bir yoldur: 16 bitlik değerlerden oluşan 256 girişli bir … |
| for (;;) { if (work\_pending) { do\_work(); } else { \_\_asm\_\_ volatile ("wfi"); } /\* wait for interrupt \*/ } | for (;;) { \_\_asm\_\_ volatile ("cpsid i"); /\* no ISR between test and sleep \*/ if (!work\_pending) { \_\_asm\_\_ volatile ("wfi"); } /\* a pending IRQ still wakes it \*/ \_\_asm\_\_ volatile ("cpsie i"); /\* the ISR runs here \*/ if (work\_pending) { do\_work(); } } |
| … Block \*next; } Block; static uint8\_t pool\_storage[POOL\_BLOCKS \* POOL\_BLOCK\_SIZE]; … | … Block \*next; } Block; static \_Alignas(max\_align\_t) uint8\_t /\* used as Block: must be aligned \*/ pool\_storage[POOL\_BLOCKS \* POOL\_BLOCK\_SIZE]; … |

### Hafta 53 Kisitli Kaynaklarla Programlama (Sunum)

| Eski | Yeni |
|---|---|
| MISRA C, JPL'nin uçuş kuralları ve otomotiv ile tıp alanındaki çoğu standart, ilk kurulumdan sonra dinamik bellek ayırmayı yasaklar. 19. haftadaki masaüstü … | MISRA C dinamik bellek ayırmayı tümüyle, JPL'nin uçuş kuralları ise ilk kurulumdan sonra yasaklar; otomotiv ve tıp alanındaki birçok proje aynı kurallara uyar. 19. haftadaki masaüstü … |
| … Block \*next; } Block; static uint8\_t pool\_storage[POOL\_BLOCKS \* … | … Block \*next; } Block; static \_Alignas(max\_align\_t) uint8\_t pool\_storage[POOL\_BLOCKS \* … |
| Depolama tek bir statik bayt dizisidir: POOL\_BLOCK\_SIZE baytlık POOL\_BLOCKS blok. | Depolama, POOL\_BLOCKS bloktan oluşan tek bir statik bayt dizisidir. Baytlar Block olarak kullanıldığı için \_Alignas gerekir; POOL\_BLOCK\_SIZE bu hizanın katı olmalıdır. |
| Sabit | Bölme dışında sabit |
| … gömülü sistemlerde yaygın bir yöntemdir: 256 girişli bir … | … gömülü sistemlerde yaygın bir yöntemdir: 16 bitlik değerlerden oluşan 256 girişli bir … |
| … bir çıplak donanım programı: constrained.c. Hiçbir kütüphane kullanmaz. | … bir çıplak donanım programı: constrained.c. İçindeki tek kütüphane kodu, q16\_div'in çağırdığı libgcc 64 bit bölme yordamıdır. |

### Hafta 54 Gercek Zamanli Isletim Sistemleri (Not)

| Eski | Yeni |
|---|---|
| … sınırı yukarıdaki örnekte görülür. read\_sensors 2 ms'de bir değil, … | … sınırı yukarıdaki örnekte görülür. read\_sensors 10 ms'de bir değil, … |
| … en yüksek öncelikli olan çalışır. Varsayılan davranış budur ve "gerçek zamanlı" denince kastedilen de budur. | … en yüksek öncelikli olan çalışır. FreeRTOS'ta varsayılan budur; son tarihler önemliyse genellikle bu seçilir. |
| … 2000 ticks: sensor runs : 37 control runs : 37 log runs : 37 WORST sensor gap … | … 2000 ticks: sensor runs : 38 control runs : 38 log runs : 38 WORST sensor gap … |
| … yüz örnek istenmiş, ama otuz yedi örnek alınabilmiştir. En … | … yüz örnek istenmiş, ama otuz sekiz örnek alınabilmiştir. En … |
| … 2000 ticks: sensor runs : 199 control runs : 199 log runs : 38 WORST sensor gap … | … 2000 ticks: sensor runs : 201 control runs : 201 log runs : 40 WORST sensor gap … |
| 37 | 38 |
| 199 | 201 |
| 37 | 40 |
| … her seferinde tutturur. Günlük görevi de aynı miktarda iş yapar, yalnızca bunu boş kalan zamanlarda yapar. RTOS'un yararı budur, … | … her seferinde tutturur. Günlük görevi boş kalan zamanlarda çalışır. Sayısını okurken dikkat edin: busy\_wait geçen tikleri sayar, görevin kesildiği süre de buna girer. Gerçekten 50 ms işlemci süresi isteyen bir günlük yazması yaklaşık 28 kez biterdi, çünkü öteki görevler her 10 tikin 3'ünü kullanır. RTOS'un yararı budur, … |
| Mutex bir ikili semaforla değiştirilir ve hiç bloklanmayan orta … | Mutex bir ikili semaforla değiştirilir. Semaforun bir süre tutulması için log\_task'ta xSemaphoreGive(stats\_mutex) satırından hemen önce busy\_wait(3); çağrılır. Sonra neredeyse hiç bloklanmayan orta … |
| … bloklanır. Orta öncelikli ve işlemciyi hiç bırakmayan görev de günlük görevinin çalışmasını engeller. Ancak kod yazıldığı hâliyle sensor\_task semaforu 5 ms'lik bir zaman aşımıyla alır ve aralığı yalnızca alma başarılı olduğunda kaydeder. Bu yüzden bildirilen aralık 10 dolayında kalır. Aralığın 40'a ya da daha fazlasına çıktığını görmek için … | … bloklanır. Orta öncelikli ve işlemciyi neredeyse hiç bırakmayan görev de günlük görevinin çalışmasını engeller. Ancak kod yazıldığı hâliyle sensor\_task semaforu 5 ms'lik bir zaman aşımıyla alır ve aralığı yalnızca alma başarılı olduğunda kaydeder. Bu yüzden bildirilen aralık 10 dolayında kalır. Aralığın 30 dolayına çıktığını görmek için … |
| Eşzamanlılık hatası oluşamaz | Görevler arasında yarış olmaz, yalnızca kesmelerle olabilir |
| … çoğu superloop ile çıkar ve eşzamanlılık hatalarına kapalı olan tek tasarım budur. Superloop'un bir son … | … çoğu superloop ile çıkar ve görevleri birbiriyle yarışamaz; yalnızca kesmelere dikkat etmek gerekir. Superloop'un bir son … |

### Hafta 54 Gercek Zamanli Isletim Sistemleri (Sunum)

| Eski | Yeni |
|---|---|
| … en yüksek öncelikli olan çalışır. Varsayılan davranış budur ve “gerçek zamanlı” ifadesi bunu anlatır. | … en yüksek öncelikli olan çalışır. FreeRTOS'ta varsayılan budur; son tarihler önemliyse genellikle bu seçilir. |
| İki yüz örnek istenirken otuz yedi örnek ve 54 … | İki yüz örnek istenirken otuz sekiz örnek ve 54 … |
| 2000 / 54 ≈ 37 tur: QEMU 37 sensör çalışması ve … | Turlar 54 tikte bir başlar (0, 54, …, 1998): QEMU 38 sensör çalışması ve … |
| Günlük aynı işi boşluklarda yapar. Ders notundaki ölçüm: … | Günlük boşluklarda çalışır. busy\_wait kesildiği süreyi de sayar; gerçekten 50 ms işlemci süresi isteyen bir iş yaklaşık 28 kez biterdi. Ders notundaki ölçüm: … |
| … orta öncelikli bir görev eklenir. Sensör artık günlük … | … orta öncelikli bir görev eklenir. Semaforun bir süre tutulması için log\_task'ta xSemaphoreGive'den önce busy\_wait(3); çağrılır. Sensör artık günlük … |
| … kalır. portMAX\_DELAY ile alınırsa aralık 40'a ya da daha fazlasına çıkar. | … kalır. portMAX\_DELAY ile alınırsa aralık 30 dolayına çıkar. |

### Hafta 54 Gercek Zamanli Isletim Sistemleri Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … her son tarih karşılandıkça doğrudur. Eşzamanlılık hatası ve görev başına … | … her son tarih karşılandıkça doğrudur. Görevler arasında yarış (yalnızca kesmelerle olabilir) ve görev başına … |

### Hafta 55 Gomulu Hata Ayiklama (Not)

| Eski | Yeni |
|---|---|
| … only) (gdb) monitor reset halt (gdb) break main … | … only) (gdb) monitor reset halt # OpenOCD only (gdb) break main … |
| … bu etkinin ne kadar olduğudur. | … bu etkinin ne kadar olduğudur. Aşağıdaki süreler yaklaşık 200 MHz'lik bir çekirdek içindir; 12,5 MHz'de tek bir çevrim bile 80 ns sürer. |
| Birkaç yüz bayt | 256 olay için yaklaşık 2 KB RAM |
| … 256 naturally \*/ trace[i].tick = SYST\_CVR; /\* cycle-resolution timer \*/ trace[i].id = … | … 256 naturally \*/ trace[i].tick = DWT\_CYCCNT; /\* free-running cycle counter \*/ trace[i].id = … |
| Tamponun içeriği GDB'de print trace ile görülebilir ya da istendiğinde UART'tan dökülebilir. Değeri değiştirilen bir GPIO pini daha da ucuzdur ve osiloskop ya da mantık analizörüyle kesme gecikmesini doğrudan ölçmeyi sağlar: pin ISR girişinde kurulur, çıkışta silinir ve darbe genişliği okunur. | DWT\_CYCCNT, çekirdeğin 0xE0001004 adresindeki çevrim sayacıdır. Başlangıçta DEMCR'nin TRCENA ve DWT\_CTRL'nin CYCCNTENA bitleriyle bir kez açılır; QEMU onu modellemez. SYST\_CVR burada işe yaramaz, çünkü her tikte yeniden yüklenir. Tamponun içeriği GDB'de print trace ile görülebilir ya da istendiğinde UART'tan dökülebilir. Değeri değiştirilen bir GPIO pini daha da ucuzdur ve osiloskop ya da mantık analizörüyle kesme sürelerini doğrudan ölçmeyi sağlar. Pin ISR girişinde kurulur, çıkışta silinir: istekten yükselen kenara kadar geçen süre gecikmedir, darbenin genişliği ise ISR'de geçen süredir. |
| … static volatile uint32\_t tick\_count; void SysTick\_Handler(void) { tick\_count++; } … | … static volatile uint32\_t tick\_count; void systick\_handler(void) { tick\_count++; } … |
| … -mcpu=cortex-m3 -mthumb -ffreestanding -O2 -g --specs=nano.specs --specs=nosys.specs \ … | … -mcpu=cortex-m3 -mthumb -ffreestanding -O2 -g -nostartfiles --specs=nano.specs --specs=nosys.specs \ … |
| … (gdb) print p->line (gdb) watch p->used # who changes it, and when (gdb) print/x \*(UART\_Type \*)0x4000C000 | … (gdb) print p->line (gdb) watch -l p->used # who changes it, and when (gdb) x/xw 0x4000C018 # the UART flag register |

### Hafta 55 Gomulu Hata Ayiklama (Sunum)

| Eski | Yeni |
|---|---|
| … olan etkinin ne kadar olduğudur. | … olan etkinin ne kadar olduğudur. Aşağıdaki süreler yaklaşık 200 MHz'lik bir çekirdek içindir; 12,5 MHz'de tek bir çevrim bile 80 ns sürer. |
| Birkaç yüz bayt · Cortex-M3+ ve … | 256 olay için yaklaşık 2 KB · Cortex-M3+ ve … |
| … göze yazılır: yaklaşık 100 ns. | … göze yazılır: yaklaşık 100 ns. DWT\_CYCCNT (0xE0001004) başlangıçta bir kez açılmalıdır; QEMU onu modellemez. |
| watch p->used doluluk her değiştiğinde durur: onu kimin, ne zaman değiştirdiği görülür. | watch -l p->used adresi izler; bu yüzden protocol\_poll dönüp p kapsam dışına çıksa da çalışmayı sürdürür. |

### Hafta 56 Uzun Omurlu Kod Tabanlari (Not)

| Eski | Yeni |
|---|---|
| … "0" \*/ CHECK(legacy\_parse("") == 0); CHECK(legacy\_parse("99999999999") == -1); /\* whatever it actually returns \*/ | … "0" \*/ CHECK(legacy\_parse("") == 0); CHECK(legacy\_parse("2147483647") == 2147483647); /\* beyond INT\_MAX atoi is undefined \*/ |
| … new.s diff old.s new.s # identical means the behavior cannot have changed | … new.s diff old.s new.s # only the .file line may differ |
| gcc -w -o characterize characterize.c legacy.c && ./characterize > … | gcc -std=c89 -w -c legacy.c # implicit int is an error in newer standards gcc -w -o characterize characterize.c legacy.o && ./characterize > … |
| … the line does not parse. \*/ bool parse\_record(const … | … the line does not parse. If the name does not fit, returns false and out\_name holds the truncated name. \*/ bool parse\_record(const … |
| Sonuçta iki commit vardır. İlkinin davranışı koruduğu kanıtlanabilir ve hızla incelenebilir. İkincisi yalnızca tek … | Sonuçta iki commit vardır. İlki testlerle sabitlenen hiçbir davranışı değiştirmez, bu yüzden hızla incelenebilir. Eskiden tamponu taşıran, 256 karakter ve daha uzun satırlar ise artık reddedilir. İkincisi yalnızca tek … |
| … -S after.c -o after.s diff before.s after.s && echo "identical machine code" | … -S after.c -o after.s diff &lt;(grep -v '\.file' before.s) &lt;(grep -v '\.file' after.s) \ && echo "identical machine code" # bash |
| … c99 c11 c17 c23; do printf "%-5s " … | … c99 c11 c17 c23; do rm -f /tmp/t; printf "%-5s " … |
| … başarısız olur, çünkü örtük int kaldırılmıştır. C23'te K&R tanımları … | … başarısız olur, çünkü örtük int kaldırılmıştır (Clang ile GCC 14 ve sonrası hata, daha eski GCC yalnızca uyarı verir). C23'te K&R tanımları … |

### Hafta 56 Uzun Omurlu Kod Tabanlari (Sunum)

| Eski | Yeni |
|---|---|
| … değer yok, sayı olmayan değer, taşma, boş satır. | … değer yok, sayı olmayan değer, en büyük int, boş satır. |
| İlk commit'in davranışı koruduğu kanıtlanabilir; hızlıca incelenir. | İlk commit testlerle sabitlenen hiçbir davranışı değiştirmez; hızlıca incelenir. Eskiden tamponu taşıran, 256 karakter ve daha uzun satırlar artık reddedilir. |

### Hafta 56 Uzun Omurlu Kod Tabanlari Calisma Sorulari (Sunum)

| Eski | Yeni |
|---|---|
| … tam olarak güncelleyen ayrı bir işlemede sonradan düzeltilir; böylece … | … tam olarak güncelleyen ayrı bir commit'te sonradan düzeltilir; böylece … |
| … -Wstrict-prototypes -Wold-style-definition -Wmissing-prototypes uyarılarını açın. | … -Wstrict-prototypes -Wold-style-definition -Wmissing-prototypes uyarılarını açın. GCC 9 örtük int ve örtük bildirimler için yalnızca uyarır; bu yüzden -Werror=implicit-int -Werror=implicit-function-declaration ekleyin. GCC 14 ikisini de hata sayar. |

## Yapay Zekâ ve Veri Dersleri Rehberi (173 değişiklik)

### Bolum 01 Alanin Haritasi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … araçları (en çok makine öğrenmesini, optimizasyonu ve derin öğrenmeyi) ödünç alır ve ayrışma asıl olarak soruda, amaçta ve veride olur. Temel alma ilişkilerinin 21'inden 14'ü iki derse gider:Olasılık ve İstatistik'e yedi, … | … araçları (en çok makine öğrenmesini, veri madenciliğini ve doğal dil işlemeyi) ödünç alır ve ayrışma asıl olarak soruda, amaçta ve veride olur. Temel alma ilişkilerinin 21'inden 14'ü iki derse gider: Olasılık ve İstatistik'e yedi, … |
| … türüne göre dizelim ve her türden bir komşu seçelim. Dersin kendi gözünden … | … türüne göre dizelim ve her türdeki komşuları sayalım. Dersin kendi gözünden … |

### Bolum 01 Alanin Haritasi (Sunum)

| Eski | Yeni |
|---|---|
| Ders notu ve kitap | Ders kitabının yerini tutan metin |
| … başka derslerin çoğu bunlardan birine dayanır. | … başka derslerin çoğu bunlardan birine bağlıdır. |

### Bolum 02 Yapay Zeka Ders Notu (Not)

| Eski | Yeni |
|---|---|
| Dartmouth yaz okulu: "yapay zekâ" adı konur, alan kurulur. | Dartmouth yaz çalıştayı: alan, 1955'te önerilen "yapay zekâ" adıyla kurulur. |
| Uzman sistemler (MYCIN, XCON) ticarileşir; beklentiler karşılanmayınca … | XCON gibi uzman sistemler ticarileşir; beklentiler karşılanmayınca … |
| … fazla tahmin etmiyorsa (kabul edilebilir) A\* en ucuz … | … fazla tahmin etmiyorsa (kabul edilebilir) ve daha ucuz yolu bulunan düğüm yeniden açılıyorsa A\* en ucuz … |
| … onu aşmayan bir tahmindir. Izgarada hareket eden bir robot için … | … onu aşmayan bir tahmindir. Izgarada dört yöne birer kare ilerleyen bir robot için … |
| Önerme mantığı ve çözümleme ile çıkarım | Önerme mantığı ve çözülüm ile çıkarım |

### Bolum 02 Yapay Zeka (Sunum)

| Eski | Yeni |
|---|---|
| … sezgisel olarak kullanır; bu yüzden daha az kareye … | … sezgisel olarak kullanır; bu yüzden genellikle daha az kareye … |

### Bolum 03 Makine Ogrenmesi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … dL/dw. Adım büyüklüğü η öğrenme oranıdır. Türev pozitifse kayıp … | … dL/dw. Adım büyüklüğü η öğrenme hızıdır. Türev pozitifse kayıp … |
| … Başlangıçta w = 1, öğrenme oranı η = 0,1. | … Başlangıçta w = 1, öğrenme hızı η = 0,1. |
| Öğrenme oranını ne kadar büyük … | Öğrenme hızını ne kadar büyük … |

### Bolum 04 Yapay Sinir Aglari Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … fonksiyonunun doğrusal olmaması gerekir. Basamak fonksiyonu türevlenemez; bu yüzden gradyanla eğitilen ağlarda yumuşak fonksiyonlar kullanılır. Üç … | … fonksiyonunun doğrusal olmaması gerekir. Basamak fonksiyonunun türevi sıçrama noktası dışında hep 0'dır; bu yüzden gradyanla eğitilen ağlarda türevi bilgi taşıyan fonksiyonlar kullanılır. Üç … |
| … taşınan hata her sigmoid katmanında en çok 0,25 ile çarpıldığı için küçülür. Derin ağlarda … | … taşınan hata her sigmoid katmanında ağırlıkla ve en çok 0,25 olan bir türevle çarpılır; ağırlıklar büyük değilse küçülür. Derin ağlarda … |
| Geri yayılım örneğindeki ağda∂L/∂w2 ≈ −0,0861 ve … | Geri yayılım örneğindeki ağda ∂L/∂w2 ≈ −0,0861 ve … |

### Bolum 04 Yapay Sinir Aglari (Sunum)

| Eski | Yeni |
|---|---|
| Bir adım eğitBir tur10 turSıfırla | Bir adım eğitBir dönem10 dönemSıfırla |
| ● mandalina ● limon. Bir limonu turuncuların ortasına taşıyın: hiçbir doğru ayıramaz, … | ● mandalina ● limon. Mandalinaların ortasındaki bir meyvenin etiketini değiştirin: hiçbir doğru ayıramaz, … |
| … yazmadı: nöron her hatada ağırlıkları hatanın yönüne biraz kaydırdı. Tek … | … yazmadı: nöron her hatada ağırlıkları hatayı azaltacak yönde biraz kaydırdı. Tek … |

### Bolum 05 Derin Ogrenme Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … k + 2p)/s + 1 olur. Her çıktı değeri, … | … k + 2p)/s + 1 olur (bölme tam çıkmazsa aşağı yuvarlanır). Her çıktı değeri, … |
| … ≈ 2,65 olur (değerler temsilidir). ResNet'in 152 katmanı bu yüzden eğitilebilir. | … ≈ 2,65 olur (değerler temsilidir). Bu doğrudan yol, ResNet'in 152 katmanının eğitilebilmesinin nedenlerinden biridir. |
| Adam kullanınca öğrenme oranını ayarlamaya gerek kalmadığını sanmak. Yukarıdaki örnekte η = 2 alınırsa ilk adımda w = 1 − 2 = −1 olur: kayıp azalmaz, L = 1'de kalır. Adım büyüklüğü η ile sınırlıdır ve doğru ölçeği … | Adam kullanınca öğrenme hızını ayarlamaya gerek kalmadığını sanmak. Yukarıdaki örnekte η = 2 alınırsa ilk adımda w = 1 − 2 = −1 olur: kayıp azalmaz, L = 1'de kalır. Adım büyüklüğü çoğunlukla η dolayındadır ve doğru ölçeği … |
| … yararlı öğelerde toplanır: çeviride bir zamir kendi öznesine bakar. | … yararlı öğelerde toplanır: çeviride bir zamir, yerini tuttuğu ada bakar. |
| … konum kodlaması eklenir. Bu olmadan "köpek ısırdı adamı" ile "adam ısırdı köpeği" ayırt edilemez. | … konum kodlaması eklenir. Bu olmadan "yalnız Ayşe geldi" ile "Ayşe yalnız geldi" ayırt edilemez. |

### Bolum 06 Dogal Dil Isleme Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … yumuşatma biçimleri kitaptan kitaba değişir; sonuçların sırası aynı kalır.) | … yumuşatma biçimleri kitaptan kitaba değişir; tabanı değiştirmek sıralamayı etkilemez, yumuşatma etkileyebilir.) |
| … okurum" için olasılık 1/6'dan yaklaşık 0,0024'e, şaşkınlık 1,57'den 4,51'e … | … okurum" için olasılık 1/6'dan yaklaşık 0,0024'e iner, şaşkınlık 1,57'den 4,51'e … |
| Örnek 6.4: Üç sözcükten oluşan yorum sınıflandırıcısı | Örnek 6.4: Kısa yorumlar için duygu sınıflandırıcısı |
| Yumuşatma burada da gereklidir: "güzel" sözcüğünü olumsuz sınıfta hiç görmemiş olsaydık P(güzel \| olumsuz) = 0 olur ve içinde "güzel" geçen her yorum, ne yazılırsa yazılsın, olumsuz sınıf için sıfır puan alırdı. Uzun belgelerde birçok küçük olasılık çarpıldığı için taşma olmasın diye … | Yumuşatma burada da gereklidir: "güzel" sözcüğü olumsuz sınıfta hiç geçmediği için yumuşatma olmasaydı P(güzel \| olumsuz) = 0 olur ve içinde "güzel" geçen her yorum, ne yazılırsa yazılsın, olumsuz sınıf için sıfır puan alırdı. Uzun belgelerde birçok küçük olasılık çarpıldığı için alttan taşma olmasın diye … |
| Sözcük türü etiketleme ve gizli Markov modelleri | Sözcük türü etiketleme ve saklı Markov modelleri |

### Bolum 07 Pekistirmeli Ogrenme Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … bir Markov karar sürecinde Bellman iyileştirme denklemini elle birkaç … | … bir Markov karar sürecinde Bellman en iyilik denklemini elle birkaç … |
| Tanım 7.2 (Bellman iyileştirme denklemi (deterministik dünya)) | Tanım 7.2 (Bellman en iyilik denklemi (deterministik dünya)) |
| … tahmin arasındaki fark. α öğrenme oranıdır. | … tahmin arasındaki fark. α öğrenme hızıdır. |
| … güncellemede Q 0'dan 1,3'e çıktı, hedefe 8 uzaktaydı. Ayrıca öğrenme bittikten … | … güncellemede Q 0'dan 1,3'e çıktı, oysa doğru değer 8'di. Ayrıca öğrenme bittikten … |
| Değer fonksiyonu beklenen getiridir; Bellman iyileştirme denklemi V\*(s) = … | Değer fonksiyonu beklenen getiridir; Bellman en iyilik denklemi V\*(s) = … |

### Bolum 07 Pekistirmeli Ogrenme (Sunum)

| Eski | Yeni |
|---|---|
| … iyi değer ile günceller. Keşif yoksa yeni yollar bulunmaz, çoksa robot sık … | … iyi değer ile günceller. Keşif azsa daha iyi bir yol gözden kaçabilir, çoksa robot sık … |

### Bolum 08 Oruntu Tanima Ders Notu (Not)

| Eski | Yeni |
|---|---|
| Cover ve Hart, en yakın komşu kuralının hatasının Bayes hatasının … | Cover ve Hart, sınırsız örnekle en yakın komşu hatasının Bayes hatasının … |
| PCA ve LDA ile az ama ayırt edici öznitelik. | Daha az öznitelik: PCA varyansı korur, LDA sınıfları ayırır. |
| İzdüşüm. Birinci bileşendeki değerler (sx + sy)/√2: −2,83; −1,41; 0,71; … | İzdüşüm. Birinci bileşendeki değerler (dx + dy)/√2: −2,83; −1,41; 0,71; … |
| … rakam olduğuna karar verir ve yanlış okunan zarfları elle ayırmaya … | … rakam olduğuna karar verir ve okuyamadığı zarfları elle ayırmaya … |
| Doğrusal ayırtaçlar ve algılayıcı | Doğrusal ayırtaçlar ve algılayıcı (perceptron) |
| Bu notun 2. bölümündeki altı noktalık veri … | Örnek 8.2'deki altı noktalık veri … |

### Bolum 09 Bulanik Mantik Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … kavramının keskin bir sınırı yoktur; 26 °C biraz sıcak, 32 °C epey sıcak, … | … kavramının keskin bir sınırı yoktur; 28 °C biraz sıcak, 30 °C epey sıcak, … |
| … 0,5) = 0,5, 0 değildir. Bulanık kümelerde bu iki kural … | … 0,5) = 0,5, 0 değildir. En küçük ve en büyük işlemleriyle bu iki kural … |
| … sabit bir zi'dir ve çıktı, tetiklenme derecelerinin ağırlıklı ortalamasıdır: | … sabit bir zi'dir ve çıktı, bu sabitlerin tetiklenme dereceleriyle ağırlıklandırılmış ortalamasıdır: |
| … bir anda 80 puan sıçrar; kompresör sürekli açılıp kapanır. Bulanık denetleyicide girdi değişince çıktı da kademeli değişir. Bulanık denetim bu yüzden ev aletlerinde ve metroda tercih edilmiştir: bir PID denetleyicisi için gereken süreç modelini çıkarmadan, usta … | … bir anda 80 puan sıçrar; eşik çevresinde fan iki hız arasında gidip gelir. Bulanık denetleyicide girdi değişince çıktı da kademeli değişir. Bulanık denetim bu yüzden ev aletlerinde ve metroda tercih edilmiştir: sürecin matematiksel modelini çıkarmadan, usta … |
| Girdi ve terim sayısı arttıkça kural sayısı üstel büyür; atlanan … | Kural sayısı girdi sayısıyla üstel büyür; atlanan … |
| … sonuçlar sabit sayılardır ve çıktı tetiklenme derecelerinin ağırlıklı ortalamasıdır; hesap … | … sonuçlar sabit sayılardır ve çıktı bunların tetiklenme dereceleriyle ağırlıklı ortalamasıdır; hesap … |

### Bolum 10 Evrimsel ve Metasezgisel Optimizasyon Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … idi, popülasyon ortalaması 4,25. Çaprazlama iki ebeveynin iyi parçalarını bir araya getirdi; mutasyon ise popülasyonda eksik kalan bir biti geri kazandırabilir. Birkaç … | … idi, popülasyon ortalaması 4,25. Çaprazlama burada birleri yalnızca yeniden dağıttı (5 ve 6); artış mutasyondan geldi. Mutasyon, popülasyonda eksik kalan bir biti de geri kazandırabilir. Birkaç … |
| … sık aşılır; sıcaklık düştükçe arama bulunan en iyi çukura kilitlenir. Aynı Δ için … | … sık aşılır; sıcaklık düştükçe arama içinde bulunduğu çukura yerleşir. Aynı Δ için … |

### Bolum 10 Evrimsel ve Metasezgisel Optimizasyon (Sunum)

| Eski | Yeni |
|---|---|
| Evrimsel yöntem çözümü aramaz, yetiştirir: iyi turların parçalarını … | Evrimsel yöntem çözümü yetiştirerek arar: iyi turların parçalarını … |

### Bolum 11 Uzman Sistemler Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … bağlı olanları yeniden hesaplar. CLIPS ve Drools gibi kural motorları bunu kullanır. | … bağlı olanları yeniden hesaplar. CLIPS bunu, Drools ise ondan türeyen Phreak algoritmasını kullanır. |
| ağaç, çizge ve karma tablolar: kural ve olgu … | ağaç, çizge ve hash tabloları: kural ve olgu … |
| Karma tabloyu ve çizgeyi bir … | Hash tablosunu ve çizgeyi bir … |
| Veri Yapıları dersindeki karma tablo ve çizge | Veri Yapıları dersindeki hash tablosu ve çizge |

### Bolum 12 Olasiliksal Grafik Modeller Ders Notu (Not)

| Eski | Yeni |
|---|---|
| Kanıtın olasılığını suçluluğun olasılığı sanmak (savcı … | Suçsuz birinde o kanıtın çıkma olasılığını suçsuzluğun olasılığı sanmak (savcı … |
| … zekâya taşıyan kaynak eser; inanç yayılımının özgün anlatımı. | … zekâya taşıyan kaynak eser; inanç yayılımını ayrıntılı anlatır. |

### Bolum 13 Uretken Modeller Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … Ayırıcının düşük doğruluğu bu yüzden hata değil, eğitimin iyi gittiğinin işaretidir. Asıl sorun kararlılıktır: … | … Ayırıcının düşük doğruluğu bu yüzden tek başına hata değildir, eğitimin iyi gittiğini gösterebilir. Asıl sorun kararlılıktır: … |
| İnternetten toplanan LAION-5B gibi veri setleri eserleri sahiplerinin izni olmadan içerir; telif davaları sürüyor. | İnternetten toplanan LAION-5B gibi veri setleri, sahiplerinden izin alınmamış eserlere bağlantı verir; telif davaları sürüyor. |

### Bolum 14 Cok Etmenli Sistemler Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … and Macrobehavior (1978): bu notta kullanılan ayrışma modelinin özgün anlatımı. | … and Macrobehavior (1978): bu notta kullanılan, 1971 tarihli ayrışma modelini yazarının kendisi anlatır. |

### Bolum 14 Cok Etmenli Sistemler (Sunum)

| Eski | Yeni |
|---|---|
| … kendi maliyetine göre teklif verir. Robot eklemek merkezi planı bozmaz. | … kendi maliyetine göre teklif verir. Yeni robot eklemek için merkezî bir plan gerekmez. |

### Bolum 15 Aciklanabilir YZ ve Etik Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … Genel Veri Koruma Tüzüğü (GDPR) yürürlüğe girer; otomatik kararlara itiraz … | … Genel Veri Koruma Tüzüğü (GDPR) uygulanmaya başlar; otomatik kararlara itiraz … |
| … özniteliklerin başvurucunun değerinde sabitlendiği, kalanların veri ortalamasıyla doldurulduğu tahmindir. i özniteliğinin Shapley … | … özniteliklerin başvurucunun değerinde sabitlendiği, kalanların veriden alındığı tahminlerin ortalamasıdır. i özniteliğinin Shapley … |
| … hızla imkânsızlaşır; SHAP bu yüzden Shapley değerini ağaç modelleri gibi özel yapılar için akıllı yollarla ya da örnekleyerek yaklaşık hesaplar. Aynı nedenle sonucu "kesin" saymak yanlıştır. | … hızla imkânsızlaşır; SHAP bu yüzden ağaç modellerinde hızlı ve kesin bir algoritma kullanır, genel modellerde ise değerleri örnekleyerek yaklaşık hesaplar. Bu ikinci durumda sonuç bir kestirimdir. |
| … oranı (duyarlılık) eşit olmalı. Kalibrasyon (kesinlik eşitliği): "onay" denenlerin … | … oranı (duyarlılık) eşit olmalı. Kalibrasyon (burada karar düzeyindeki biçimi, kesinlik eşitliği): "onay" denenlerin … |
| … A'da bu oran yüzde 67. Bazı ülkelerin işe alım uygulamalarında bilinen "yüzde 80 … | … A'da bu oran yüzde 67. ABD işe alım uygulamalarından bilinen "yüzde 80 … |
| … onaylanma ihtimali, B'dekinin dört katı. Kusursuz tahmin (K = 1 ve YNO = 0) dışında bunları birden eşitlemek mümkün değildir. | … onaylanma ihtimali, B'dekinin dört katı. Bu üç oran ancak hiç yanlış onay yoksa (K = 1) birlikte eşitlenebilir. |
| … ortalama arasındaki farka eşittir, ama yaklaşık hesaplanır ve … | … ortalama arasındaki farka eşittir, ama çoğu zaman yaklaşık hesaplanır ve … |

### Bolum 15 Aciklanabilir YZ ve Etik (Sunum)

| Eski | Yeni |
|---|---|
| … iki gruba farklı davranıyor; birini sıfırlayınca öteki fark açılıyor. Ders, bu ölçümleri … | … iki gruba farklı davranıyor; birini kapatınca öteki fark kapanmıyor. Ders, bu ölçümleri … |

### Bolum 16 Sayisal Sinyal Isleme Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … (DZD) olması şu demektir: girdileri toplarsak çıktılar da toplanır, girdiyi kaydırırsak çıktı … | … (DZD) olması şu demektir: girdileri toplar ya da ölçeklersek çıktılar da toplanır ya da ölçeklenir, girdiyi kaydırırsak çıktı … |

### Bolum 17 Goruntu Isleme Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … yöntemini yayımlar; bugün de en çok kullanılan eşikleme. | … yöntemini yayımlar; bugün de en yaygın eşikleme yöntemlerindendir. |
| … çok 255 saklanabileceği için değer taşar ve görüntü bembeyaz olur. Çekirdek … | … çok 255 saklanabileceği için değer 255'te kırpılır ve bu bölge bembeyaz olur. Çekirdek … |
| … ve sonuç buna yaklaşmıştır. Dönüşüm hep artandır: koyu bir piksel … | … ve sonuç buna yaklaşmıştır. Dönüşüm hiç azalmaz: koyu bir piksel … |
| kenar, filtre, bölütleme | kenar, süzgeç, bölütleme |

### Bolum 18 Bilgisayarli Goru Ders Notu (Not)

| Eski | Yeni |
|---|---|
| CNN ve görüntü dönüştürücüleri (ViT). | CNN; görüntü dönüştürücüsü (ViT) evrişimsiz seçenektir. |
| … (X, Y, Z) ise (Z kameradan uzaklık, yani derinlik), … | … (X, Y, Z) ise (Z optik eksen boyunca uzaklık, yani derinlik), … |
| Tek bir görüntüden derinliği de kestirebileceğimizi sanmak. Yukarıdaki kamerada … | Tek bir görüntünün geometrisinden derinliğin hesaplanabileceğini sanmak. Yukarıdaki kamerada … |
| İnsan gözünün fark etmediği küçük bir çıkartma, … | İnsanın önemsemeyeceği küçük bir çıkartma, … |
| … etiketli görüntüye ihtiyaç duyar; COCO'da her nesne için kutu ve maske elle çizilmiştir. | … etiketli görüntüye ihtiyaç duyar; COCO'da nesnelerin maskeleri elle çizilmiştir. |

### Bolum 19 Konusma ve Ses Isleme Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … frekans fs / 2 kadardır. Daha yüksek bir frekans, fs … | … frekans fs / 2 kadardır. fs / 2 ile fs arasındaki bir frekans, fs … |
| … tanımada ya da duygu tanımada başka öznitelikler gerekir. Derin … | … tanımada ya da duygu tanımada ek öznitelikler gerekir. Derin … |
| Uçtan uca tanıma: CTC, dikkat, dönüştürücüler | Uçtan uca tanıma: CTC, dikkat, RNN-T |

### Bolum 20 Tibbi Goruntu Isleme Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … sızar. Bu durumda Dice = 2·6/(12 + 7) ≈ 0,63'e düşer. Tolerans görüntüye … | … sızar. Bu durumda Dice = 2·7/(12 + 7) ≈ 0,74'e düşer. Tolerans görüntüye … |
| BT ve MR çoğu zaman 3B'dir, piksel değerleri fiziksel anlam taşır (Hounsfield birimi). | BT ve MR çoğu zaman 3B'dir; BT değerleri fiziksel bir ölçümdür (Hounsfield birimi). |
| … HU değeri nedir? Katsayısı 0,12 olan madde (hava benzeri) için de hesaplayın. | … HU değeri nedir? Katsayısı 0,12 olan, hava içeren bir doku için de hesaplayın. |
| … (0,30 − 0,20)/0,20 = 500. İkinci madde için 1000 · … | … (0,30 − 0,20)/0,20 = 500. Hava içeren doku için 1000 · … |
| … yalnız 0,64 ile çarpmak sonucu yaklaşık 4 kat küçük verirdi. | … yalnız 0,64 ile çarpmak sonucu 2,5 kat küçük verirdi. |

### Bolum 21 Uzaktan Algilama Ders Notu (Not)

| Eski | Yeni |
|---|---|
| Nadar, bir balondan Paris'in fotoğrafını çeker: bilinen ilk hava fotoğrafı. | Nadar, Paris yakınında bir balondan bilinen ilk hava fotoğrafını çeker. |
| Piksel alanı. Kısa dalga kızılötesi bantlar 20 m çözünürlüktedir; … | Piksel alanı. Sentinel-2'nin başlıca kısa dalga kızılötesi bantları 20 m çözünürlüktedir; … |
| … kırmızı (K) ve yakın kızılötesi (YKÖ) bantlar var. NDVI … | … kırmızı (K) ve yakın kızılötesi (YKI) bantlar var. NDVI … |
| Uydu görüntüsü bol ve … | Orta çözünürlüklü uydu görüntüsü bol ve … |
| … Resource Perspective (2. baskı, 2007): düzeltmeleri, sınıflandırmayı ve doğruluk değerlendirmesini ayrıntılı işler. | … Resource Perspective (2. baskı, 2007): algılama sistemlerini ve bitki, su, toprak, kent uygulamalarını ayrıntılı işler. |

### Bolum 22 Bilgisayar Grafigi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| Yöntem 1980'den beri bilinir; yeni olan, onu … | Kökeni 1968'e, yinelemeli biçimi 1980'e uzanır; yeni olan, onu … |

### Bolum 23 Robotik Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … = 0). Hata her adımda ek+1 = (1 − Kp) ek ile çarpılır. | … = 0). Hata her adımda sabit bir çarpanla çarpılır: ek+1 = (1 − Kp) ek. |
| … değeri 1'den küçükse hata küçülür; kazanç Kp &lt; 2 bu modelde kararlılık sınırıdır. Kazancı artırmak hızlandırır, … | … değeri 1'den küçükse hata küçülür; bu modelde kararlılık koşulu 0 &lt; Kp &lt; 2 olur. Kazancı artırmak hızlandırır, … |
| … belirsizliği küçültür (4 → 0,8 → 0,64), her … | … belirsizliği küçültür (4 → 0,8 ve 1,8 → 0,64), her … |

### Bolum 24 Biyometrik Sistemler Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … ağın verdiği sayı vektörü (gömme), irisde ikili bir kod. … | … ağın verdiği sayı vektörü (gömme), iriste ikili bir kod. … |

### Bolum 25 Veri Madenciligi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … ilişki yoktur; 1'den küçükse ürünler birbirini dışlar. | … ilişki yoktur; 1'den küçükse ürünler birlikte beklenenden seyrek görülür. |
| karma tablo ve ağaç: FP-growth … | hash tablosu ve ağaç: FP-growth … |
| Karma tablonun ne zaman ağaçtan … | Hash tablosunun ne zaman ağaçtan … |
| Veri Yapıları dersi: karma tabloları ve ağaçlar | Veri Yapıları dersi: hash tabloları ve ağaçlar |

### Bolum 25 Veri Madenciligi (Sunum)

| Eski | Yeni |
|---|---|
| … civarındaysa kural boştur (Ekmek zaten neredeyse her sepette); işe yarayan kural … | … civarındaysa kural boştur (Ekmek zaten 14 sepetin 11’inde var); işe yarayan kural … |

### Bolum 26 Veri Bilimi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … IPython'dan ayrılır; kod, grafik ve metin aynı defterde birleşir. | … IPython'dan ayrılır; kod, grafik ve metni birleştiren defter birçok dile açılır. |
| Farkın tesadüf olup olmadığını sınamak. | Farkın tesadüfle açıklanıp açıklanamayacağını sınamak. |
| … değeri ve güven aralığı farkın tesadüf olup olmadığını söyler. Aynı fark küçük örneklemde anlamsız, büyükte anlamlı olabilir; kesin p değeri etkinin … | … değeri ve güven aralığı farkın tesadüfle açıklanıp açıklanamayacağını gösterir. Aynı fark küçük örneklemde anlamsız, büyükte anlamlı olabilir; küçük p değeri etkinin … |

### Bolum 27 Buyuk Veri Sistemleri Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … makinede ise durum değişir: her makinenin bir yılda bozulma ihtimali küçük olsa bile bin makineden birinin her gün … | … makinede ise durum değişir: her makine ortalama üç yılda bir bozulsa bile bin makineden yaklaşık birinin her gün … |
| … MapReduce'un açık kaynak karşılığı olarak ayrı bir Apache projesi olur. | … MapReduce'un açık kaynak karşılığı olarak Nutch'tan ayrılır. |
| … işini yürütün. Birleştirici olmadan ve olarak ağa kaç çift … | … işini yürütün. Birleştirici olmadan ve birleştiriciyle ağa kaç çift … |
| … 8, 11 olan olaylar, 5 saniyelik sıçrayan (tumbling) pencerelere ayrılıyor: [0,5), [5,10), [10,15). Her pencerede kaç olay vardır? Bir olay işleme sırasında 3 saniye gecikip olay zamanı 6 olan bir kayıt 9. saniyede gelirse sonuç … | … 8, 11 olan olaylar, 5 saniyelik, örtüşmeyen (tumbling) pencerelere ayrılıyor: [0,5), [5,10), [10,15). Her pencerede kaç olay vardır? Olay zamanı 6 olan kayıt 5 saniye gecikip 11. saniyede gelirse sonuç … |
| … İşleme zamanıyla pencerelemede ise kayıt 9. saniyede geldiği için başka bir pencereye yazılabilir. Akış sistemleri bu … | … İşleme zamanıyla pencerelemede ise kayıt 11. saniyede geldiği için [10,15) penceresine yazılır. Akış sistemleri bu … |

### Bolum 28 Bilgi Erisimi ve Oneri Sistemleri Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … numaralar eşitse belge sonuca eklenir. İki liste uzunlukları toplamı kadar adımda taranır, belge sayısından bağımsızdır. | … numaralar eşitse belge sonuca eklenir. Adım sayısı en çok iki listenin uzunlukları toplamı kadardır; koleksiyonun bütünü taranmaz. |
| … ilgili, 0 ilgisiz) sırayla 3, 2, 3, 0, 1 olsun. DCG = 3/1 + 2/1,585 + 3/2 + 0/2,322 + 1/2,585 ≈ 3 + 1,262 + 1,5 + 0 + 0,387 ≈ 6,15. Kusursuz sıra 3, 3, 2, 1, 0: 3 + 1,893 + 1 + 0,431 + 0 ≈ 6,32. NDCG ≈ 6,15 / 6,32 ≈ 0,97. | … ilgili, 0 ilgisiz) sırayla 3, 0, 2, 3, 0, getirilemeyen ilgili belgenin derecesi 1 olsun. DCG = 3/1 + 0/1,585 + 2/2 + 3/2,322 + 0/2,585 ≈ 3 + 0 + 1 + 1,292 + 0 ≈ 5,29. Kusursuz sıra 3, 3, 2, 1, 0: 3 + 1,893 + 1 + 0,431 + 0 ≈ 6,32. NDCG ≈ 5,29 / 6,32 ≈ 0,84. |
| … puan r = 4, öğrenme oranı η = 0,1 … | … puan r = 4, öğrenme hızı η = 0,1 … |
| binlerce | yüzlerce |
| karma tablosu, ağaçlar ve … | hash tablosu, ağaçlar ve … |
| Karma tablosunda aramanın neden … | Hash tablosunda aramanın neden … |

### Bolum 29 Zaman Serisi Analizi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| Ortalama mutlak hata. OMH = (4 + … | Ortalama mutlak hata. MAE = (4 + … |
| … 2, 4, 4, 2 verir, OMH = 3,2. Düzleştirme … | … 2, 4, 4, 2 verir, MAE = 3,2. Düzleştirme … |
| … ölçütü için de seçim vardır: OMH sade ve aykırı değerlere dayanıklıdır, kök ortalama kare hata (KOKH) büyük hataları daha … | … ölçütü için de seçim vardır: MAE sade ve aykırı değerlere dayanıklıdır, kök ortalama kare hata (RMSE) büyük hataları daha … |
| … 12,1. Tahmin 12,1. Düşük α iki gözlemin sıçramasına yavaş tepki verdi. | … 12,1. Tahmin 12,1. Düşük α ikinci gözlemdeki sıçramaya zayıf tepki verdi. |

### Bolum 30 Sosyal Ag Analizi Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … yol kısadır ama kümelenme düşüktür; düzenli bir halkada kümelenme yüksektir ama yol uzundur. Küçük dünya modeli … | … yol kısadır ama kümelenme düşüktür; herkesin yakın birkaç komşusuna bağlı olduğu düzenli bir halkada kümelenme yüksektir ama yol uzundur (yalnızca iki yanına bağlı halkada üçgen yoktur, kümelenme 0'dır). Küçük dünya modeli … |
| … ayrımıdır (0,357). C ile D'yi farklı gruplara koymak köprü bağlantısını … | … ayrımıdır (0,357). C ile D'yi aynı gruba koymak köprü bağlantısını … |

### Bolum 30 Sosyal Ag Analizi (Sunum)

| Eski | Yeni |
|---|---|
| … başlatmak onu birden çok topluluğa taşır; etkileyici seçimi böyle yapılır. | … başlatmak onu birden çok topluluğa taşıyabilir; etkileyici seçmenin bir yolu budur. |

### Bolum 31 Dogrusal Cebir Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … neredeyse aynı olan bir veri matrisinin ranki düşüktür ve bu matrisle … | … neredeyse aynı olan bir veri matrisi düşük ranklı olmaya çok yakındır ve bu matrisle … |
| … hangi birleşimi b'yi verir?" sorusudur. Veri hemen her zaman denklem sayısından fazladır ve … | … hangi birleşimi b'yi verir?" sorusudur. Denklem (veri) sayısı hemen her zaman bilinmeyen sayısından fazladır ve … |
| Çözüm. Belirleyici 42 − 36 … | Çözüm. Determinant 42 − 36 … |
| … her bileşeni λk ile çarpmaktır. En büyük özdeğere ait … | … her bileşeni λk ile çarpmaktır. Mutlak değerce en büyük özdeğere ait … |
| … boyut indirilir. Yüz tanımadaki özyüzler ve öneri sistemlerindeki matris ayrıştırma aynı hesaptır. | … boyut indirilir. Yüz tanımadaki özyüzler bu hesaptır; öneri sistemlerindeki matris ayrıştırma da aynı fikri yalnız bilinen puanlara uygular. |
| … ilk bileşen verinin yayılımını değil, ortalamaya olan uzaklığını yakalayabilir. | … ilk bileşen verinin yayılımını değil, başlangıç noktasına olan uzaklığını yakalayabilir. |
| … yenilerini üretmek (veri artırma) her pikseli bir 2×2 matrisle … | … yenilerini üretmek (veri artırma) her pikselin konumunu bir 2×2 matrisle … |
| NumPy'ın yayınlama (broadcasting) kuralı uyumsuz boyutları hata vermeden işler; sonuç yanlış ama … | NumPy'ın yayınlama (broadcasting) kuralı farklı boyutları çoğu kez hata vermeden birleştirir; sonuç yanlış ama … |

### Bolum 32 Olasilik ve Istatistik Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … çok dar bir bölgede kalır: ortalamanın %4'ten azı 4'ü … | … çok dar bir bölgede kalır: bu tür ortalamaların %4'ten azı 4'ü … |
| Merkezi limit kuramı, bağımsız ve aynı dağılımlı gözlemlerin ortalamasının, tek … | Merkezi limit kuramı, bağımsız, aynı dağılımlı ve varyansı sonlu gözlemlerin ortalamasının, tek … |
| Yüz karşılaştırmada 0,05 düzeyinde yaklaşık beş yanlış … | Gerçek etki yokken 0,05 düzeyinde yüz testte yaklaşık beş yanlış … |
| … ilinti üretir; nedensellik için deney gerekir. | … ilinti üretir; nedensellik için deney ya da nedensel çıkarım gerekir. |
| … 20 · 0,05 = 1. En az bir tanesi … | … 20 · 0,05 = 1. Testler bağımsız sayılırsa en az bir tanesi … |

### Bolum 33 Optimizasyon Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … küçükleyen ağırlıkları aramaktır; bu yüzden her öğrenme algoritmasının … | … küçükleyen ağırlıkları aramaktır; bu yüzden hemen her öğrenme algoritmasının … |
| … büyük ölçeklerde bile güvenle çözülür. Amaç konveks bir fonksiyonsa her yerel en … | … büyük ölçeklerde bile güvenle çözülür. En küçüklenen amaç ve olurlu bölge konveksse her yerel en … |
| … bir fonksiyonda bu, ikinci türevin (çok değişkenli durumda Hessian'ın) her yerde negatif olmaması demektir. Konveks bir … | … bir fonksiyonda bu, ikinci türevin hiçbir yerde negatif olmaması (çok değişkenli durumda Hessian'ın pozitif yarı tanımlı olması) demektir. Konveks bir … |
| … amaç ortalama kayıptır. Problem konveks değildir; bu yüzden küçük … | … amaç ortalama kayıptır. Problem konveks değildir, veri de büyüktür; bu yüzden küçük … |
| Eşitlik kısıtlı problemde Lagrange çarpanı, kısıtın gradyanla birlikte çözülen ek … | Eşitlik kısıtlı problemde Lagrange çarpanı, kısıtla birlikte çözülen ek … |
| … tam sayılı en iyi 220'dir; fark, yuvarlama sonucu 160'a (en iyiden … | … tam sayılı en iyi 220'dir; yuvarlama sonucu değer 160'a (en iyiden … |

### Bolum 34 Bilgi Kurami Ders Notu (Not)

| Eski | Yeni |
|---|---|
| "Yirmi soru" oyununda bir sayıyı, her … | "Yirmi soru" oyununda 1 ile 1 000 000 arasındaki bir sayıyı, her … |

### Bolum 35 MLOps Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … duyurur: deney takibi ve model kaydı. | … duyurur: deney takibi ve model paketleme. |
| … bir problemini kendin çözebilirsin: Bankanın sahtecilik modeli olağan dışı … | … bir problemini kendin çözebilirsin: Bankanın sahtekârlık modeli olağan dışı … |

### Bolum 35 MLOps (Sunum)

| Eski | Yeni |
|---|---|
| Bankanın sahtecilik modeli olağan dışı … | Bankanın sahtekârlık modeli olağan dışı … |
| … eğitim hattını kurar. Kayma, doğruluk düşmeden önce yakalanır. | … eğitim hattını kurar. Kayma, doğruluk iyice düşmeden yakalanır. |

### Bolum 36 Gomulu Yapay Zeka Ders Notu (Not)

| Eski | Yeni |
|---|---|
| Genel kural: çıkış kanalı sayısı Cç ve çekirdek boyutu k büyüdükçe işlem oranı 1/Cç + 1/k2 değerine yaklaşır; 3 × 3 çekirdekte yaklaşık 8-9 kat azalma. Verimli mimariler bu … | Genel kural: ayrılabilir evrişimin işlem sayısının standart evrişime oranı 1/Cç + 1/k2 kadardır (örnekte 1/32 + 1/9 ≈ 0,14); çıkış kanalı çoksa bu, 3 × 3 çekirdekte yaklaşık 8-9 kat azalma demektir. Verimli mimariler bu … |
| Araçlar: TensorFlow Lite, ONNX Runtime, ExecuTorch, … | Araçlar: TensorFlow Lite (LiteRT), ONNX Runtime, ExecuTorch, … |
| … × 3 çekirdekte yaklaşık yedi sekiz kat azaltır; ama … | … × 3 çekirdekte yaklaşık yedi ile dokuz kat azaltır; ama … |

### Bolum 36 Gomulu Yapay Zeka (Sunum)

| Eski | Yeni |
|---|---|
| TensorFlow LiteONNX RuntimeExecuTorchEdge ImpulseCMSIS-NNArduinoNVIDIA Jetson | TensorFlow Lite (LiteRT)ONNX RuntimeExecuTorchEdge ImpulseCMSIS-NNArduinoNVIDIA Jetson |

### Bolum 37 GPU ve Paralel Hesaplama Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … kaç iş parçacığı boşta kalır? 5. blokta threadIdx = 17 … | … kaç iş parçacığı boşta kalır? blockIdx = 5, threadIdx = 17 … |

### Bolum 37 GPU ve Paralel Hesaplama (Sunum)

| Eski | Yeni |
|---|---|
| … işi bağımsız parçalara bölmeyi öğretir: n sayının toplamı … | … işi bağımsız parçalara bölmeyi öğretir: yeterli iş parçacığıyla n sayının toplamı … |

### Bolum 38 Siber Guvenlikte Yapay Zeka Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … yanlış alarm oranı azaldı ve alarmlara güven iki katına çıktı. | … yanlış alarm oranı azaldı ve kesinlik beş katından fazla arttı. |
| … davranış seçebilir; yukarıdaki örnekte saatte 8'in altında kalan bir etkinlik hiç … | … davranış seçebilir; yukarıdaki örnekte saatte 8 birimi (800 bağlantı) aşmayan bir etkinlik hiç … |
| … ya da sistemini izinsiz taramak suçtur; deneyler yalnız yalıtılmış … | … ya da sistemini izinsiz taramak suç sayılabilir; deneyler yalnız yalıtılmış … |
| … eğitmek ve kaymayı izlemek. İkincisi saldırganın ya da ortamın değişmesi nedeniyle öznitelik dağılımının kayması; çare yine yenileme ve bağlamsal özniteliklerdir. | … eğitmek ve kaymayı izlemek. İkincisi verinin toplanma biçiminin değişmesi (yeni bir algılayıcı, farklı bir kayıt biçimi); çare, öznitelik çıkarmayı düzeltip olağan davranışı yeniden ölçmektir. |

### Bolum 39 Biyoenformatik Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … Genom Projesi tamamlanır; dizileme maliyeti hızla düşmeye başlar. | … Genom Projesi tamamlanır; dizileme maliyeti 2008'den sonra hızla düşer. |
| … ile birlikte verir: bu puana tesadüfen kaç kez … | … ile birlikte verir: bu puana ya da daha yükseğine tesadüfen kaç kez … |
| … bir genomu bütün olarak okuyamaz; yüzlerce harflik milyonlarca okuma üretir. Genomu bir yapboz gibi bu okumalardan kurmak gerekir. En yaygın yöntemin temeli k-mer'lerdir: uzunluğu k olan ardışık alt diziler. Uzunluğu L olan bir dizide L − k + 1 tane k-mer bulunur (aynı olanlar da sayılır). K-mer sayım tablosu karma tabloyla kolayca kurulur; ders … | … bir genomu bütün olarak okuyamaz; yaygın kısa okuma cihazları yüzlerce harflik milyonlarca okuma üretir. Genomu bir yapboz gibi bu okumalardan kurmak gerekir. En yaygın yöntemin temeli k-mer'lerdir: uzunluğu k olan ardışık alt diziler. Uzunluğu L olan bir dizide L − k + 1 tane k-mer bulunur (aynı olanlar da sayılır). K-mer sayım tablosu hash tablosuyla kolayca kurulur; ders … |
| … ve GC ikişer kez geçer. Tekrar k'dan uzunsa yolun hangi sırayla izleneceği k-mer'lerden anlaşılamaz. | … ve GC ikişer kez geçer. Tekrarın uzunluğu k − 1 ya da daha fazlaysa yolun hangi sırayla izleneceği k-mer'lerden anlaşılamayabilir. |
| … i gen ilan edilir. Bu, yanlış keşif oranını … | … i gen ilan edilir. Bu, testler bağımsızsa yanlış keşif oranını … |
| karma tablolar, ağaçlar ve çizgeler: … | hash tabloları, ağaçlar ve çizgeler: … |
| … tüm k uzunluklu alt dizileri karma tabloyla sayabiliyor musun? | … tüm k uzunluklu alt dizileri hash tablosuyla sayabiliyor musun? |
| Veri Yapıları dersindeki karma tablolar | Veri Yapıları dersindeki hash tabloları |

### Bolum 39 Biyoenformatik (Sunum)

| Eski | Yeni |
|---|---|
| Eşleşme +1 Uyumsuzluk −1 Boşluk −1 | Eşleşme +1 Uyuşmazlık −1 Boşluk −1 |

### Bolum 40 Karsilastirma ve Yol Haritalari Ders Notu (Not)

| Eski | Yeni |
|---|---|
| … cevaplarlar. Başta gelen dersler ardından gelenlerin ön koşuludur. | … cevaplarlar. Başta gelen dersler ardından gelenleri kolaylaştırır; asıl ön koşullar her dersin kendi bölümündedir. |

### Bolum 40 Karsilastirma ve Yol Haritalari (Sunum)

| Eski | Yeni |
|---|---|
| … yinelemeli ve dönüştürücü mimarilere geçer; bu ders bunların dayandığı temel … | … yinelemeli ve dönüştürücü mimarilere geçer; Yapay Sinir Ağları bunların dayandığı temel … |
| … öğrenme algoritmalarını genel olarak inceler; bu ders ölçümden sınıf kararına … | … öğrenme algoritmalarını genel olarak inceler; Örüntü Tanıma ölçümden sınıf kararına … |
| … takımıdır ve çoğunlukla tahmin yapar; bu ders o araçlarla veri … | … takımıdır ve çoğunlukla tahmin yapar; Üretken Modeller o araçlarla veri … |
| Veri madenciliği veride örüntü keşfeder; bu ders keşfi bir kullanıcının … | Veri madenciliği veride örüntü keşfeder; Bilgi Erişimi ve Öneri keşfi bir kullanıcının … |
| … kısmen doğru olmasına izin verir; bu ders bilgiyi temsil etmeyi … | … kısmen doğru olmasına izin verir; Uzman Sistemler bilgiyi temsil etmeyi … |
| … konvekslikle kanıtlanabilir en iyiye ulaşır; bu ders türevsiz, garantisiz ama … | … konvekslikle kanıtlanabilir en iyiye ulaşır; Evrimsel Optimizasyon türevsiz, garantisiz ama … |
| … veriyi ölçekli saklar ve işler; bu ders o veriyle eğitilen … | … veriyi ölçekli saklar ve işler; MLOps o veriyle eğitilen … |
