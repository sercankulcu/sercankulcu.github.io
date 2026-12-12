---
title: "Programming with C"
collection: teaching
type: "Undergraduate"
permalink: /teaching/programming-with-c/
venue: "Giresun University, Computer Engineering"
date: 2024-09-19
location: "Giresun, Turkey"
og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg
lang_toggle: true
course_language: [tr, en]
textbook:
  name: "Programming with C"
  url: /books/programming-with-c/
---

![procedural programming with c](/images/teaching/teaching-procedural-programming-c-thumb.webp){: .align-left width="200" height="150" loading="lazy" decoding="async" style="float: left; margin-right: 10px;"}
C is a general-purpose programming language widely used in systems programming, embedded software, operating systems, compilers, and performance-sensitive applications. It combines portable high-level constructs with low-level access to memory and hardware-related operations. C gives programmers substantial control over data representation, memory allocation, and program execution. This control can enable efficient software, but it also requires careful handling of memory, types, and undefined behavior.

This is a complete course in C, designed to take a reader from no prior programming experience to competent, independent, professional C development. It is organized as 56 weekly topics in four levels. **Basic** builds the language core, early programming habits, and the first command-line programs, ending with pointers and strings. **Intermediate** covers memory, aggregate data, files, error handling, modular design, and project workflow. **Advanced** covers libraries and tooling, data structures, performance, undefined behavior, portability, low-level systems interfaces, network programming, and concurrency. **Professional** covers working in existing codebases, collaboration and review, library distribution, language interoperability, scalable I/O, security testing, embedded and bare-metal development, and long-term maintenance. Each topic assumes only what earlier topics have already established.

Every week is anchored to a worked example that is built and explained in the lecture notes. The examples form a chain rather than a set of isolated exercises: the growable array of week 19 becomes the reusable module of week 28, the library of week 29, the installable package of week 45, and the target of a foreign-language binding in week 46; the socket server of week 40 becomes the event loop of week 47. The embedded material in weeks 49-55 targets an ARM Cortex-M image running under QEMU, so every example can be built and run without physical hardware.


<div data-lt="tr" lang="tr" markdown="1">

---

## Ders Kitabı

[📕 C ile Programlama: Yordamsal Düşünce ve Uygulama (PDF, 6,3 MB)](https://sercankulcu.github.io/courses-pdfs/c/C-ile-Programlama.pdf)

---

## Kod deposu

Ders notlarındaki her program bir depoda durur: her hafta için bir dizin, her dizinde bir Makefile ve bağlantısıyla geldiği haftaya geri götüren bir README vardır.

```bash
git clone https://github.com/sercankulcu/programming-with-c
cd programming-with-c
make week01
```

[💻 sercankulcu/programming-with-c](https://github.com/sercankulcu/programming-with-c)

Haftaların çoğu düz standart C'dir ve Linux, macOS ve Windows'ta aynı biçimde derlenir. 31, 39-41, 47 ve 48. haftalar, Windows'un aynı dersi verecek biçimde sunmadığı POSIX arayüzlerini kullanır; bunları, 1. haftada zaten kurulumu yapılan WSL altında çalıştırın. 49-55. haftalar ARM Cortex-M için çapraz derlenir ve QEMU altında çalışır; donanım gerektirmez.

---

## Ders kaynakları

- **başvuru kaynakları**
  [cppreference — C](https://en.cppreference.com/w/c) |
  [Beej's Guide to C Programming](https://beej.us/guide/bgc/) |
  [comp.lang.c FAQ](http://c-faq.com)

- **standartlar**
  [ISO/IEC JTC1/SC22/WG14 — C standartları komitesi](https://www.open-std.org/jtc1/sc22/wg14/)

- **araçlar**
  [GCC documentation](https://gcc.gnu.org/onlinedocs/) |
  [GDB documentation](https://sourceware.org/gdb/documentation/) |
  [Valgrind](https://valgrind.org) |
  [Compiler Explorer](https://godbolt.org)

- **alıştırma**
  [Learn-C.org](https://www.learn-c.org) |
  [Exercism C track](https://exercism.org/tracks/c)

---

## Ön Hazırlık

* Hazırlık için ön bilgiler [html](/files/c/On_Bilgiler.html)
* Alana yön veren isimler [html](/files/c/Onemli_Isimler.html)
* Notlarda geçen terimlerin sözlüğü [html](/files/c/Sozluk.html)

---

## Çalışma Soruları

Her düzey için bir sunum; çoktan seçmeli, çıktı ve klasik sorular ile yanıtları bulunur. Çıktı sorularındaki her program derlenip çalıştırılmıştır.

* Temel (hafta 1–14) [sunum](/files/c/sunumlar/Kisim_1_Temel_Calisma_Sorulari.html)
* Orta (hafta 15–28) [sunum](/files/c/sunumlar/Kisim_2_Orta_Calisma_Sorulari.html)
* İleri (hafta 29–42) [sunum](/files/c/sunumlar/Kisim_3_Ileri_Calisma_Sorulari.html)
* Profesyonel (hafta 43–56) [sunum](/files/c/sunumlar/Kisim_4_Profesyonel_Calisma_Sorulari.html)

---

## Temel (Hafta 1-14)

### Hafta 1: Bilgisayarlar, Programlar ve C Araç Zinciri
- Bilgisayar bir programı nasıl çalıştırır: işlemci, bellek ve depolama
- Derleyiciler, yorumlayıcılar ve birleştiriciler
- Bir derleyici kurmak ve bir düzenleyici ya da tümleşik geliştirme ortamı hazırlamak
- İlk programı yazmak, derlemek ve çalıştırmak
- Derleyici iletilerini okumak ve anlamak

**Çözümlü örnek:** komut satırından derlenip çalıştırılan ilk program; ardından derleyicinin tanılarını okuyup anlamak için bilerek bozulur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_01_Bilgisayarlar_ve_Arac_Zinciri.html) · [📖 Ders notu](/files/c/Hafta_01_Bilgisayarlar_ve_Arac_Zinciri.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week01_computers_programs_and_the_c_toolchain)

---

### Hafta 2: Tarihçe, Standartlar ve Derleme Modeli
- C'nin kökenleri: BCPL, B ve Unix
- K&R C, ANSI C ve ISO standartlaşması
- C89, C99, C11, C17 ve C23 ile her birinin getirdikleri
- Çeviri evreleri: önişleme, derleme, birleştirme ve bağlama
- Bir standart seçmek ve işe yarar bayraklar: `-std=`, `-Wall`, `-Wextra`, `-g`

**Çözümlü örnek:** `-std=c89` ve `-std=c23` altında derlenen tek bir kaynak dosya; her aşamada önişlenmiş, birleştirilmiş ve bağlanmış çıktı incelenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_02_Tarihce_Standartlar_ve_Derleme.html) · [📖 Ders notu](/files/c/Hafta_02_Tarihce_Standartlar_ve_Derleme.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week02_history_standards_and_the_compilation_model)

---

### Hafta 3: Program Yapısı, Üslup ve Temel Çıktı
- `main`, dönüş değeri, `EXIT_SUCCESS` ve `EXIT_FAILURE`
- `#include` ve standart kütüphane
- Deyimler, bloklar, noktalı virgüller ve küme parantezleri
- Açıklamalar, girinti, adlandırma, biçimlendirme ve okunabilirlik
- `printf` ile çıktı üretmek
- Temel kaynak kodu iş akışı: klasörler, dosyalar, Git depoları, commit'ler ve `.gitignore`

**Çözümlü örnek:** kötü biçimlendirilmiş bir program okunabilir hâle getirilir ve anlamlı bir ilk commit ile sürüm denetimi altına alınır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_03_Program_Yapisi_ve_Uslup.html) · [📖 Ders notu](/files/c/Hafta_03_Program_Yapisi_ve_Uslup.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week03_program_structure_style_and_basic_output)

---

### Hafta 4: Verinin Gösterimi
- İkili, sekizli ve onaltılı sayı sistemleri
- Bitler, baytlar ve sözcükler
- İşaretli tamsayıların ikiye tümleyen gösterimi
- Kayan noktalı sayıların IEEE 754 gösterimi
- Karakter kodlaması ve ASCII tablosu

**Çözümlü örnek:** bir tamsayıyı ikili, sekizli ve onaltılı olarak yazdıran, ayrıca bir `float` değerinin ham baytlarını dökerek işaretini, üssünü ve mantisini gösteren program.

[🖼️ Sunum](/files/c/sunumlar/Hafta_04_Verinin_Gosterimi.html) · [📖 Ders notu](/files/c/Hafta_04_Verinin_Gosterimi.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week04_data_representation)

---

### Hafta 5: Değişkenler, Türler ve Sabitler
- Tanımlayıcılar, bildirimler ve ilk değer verme
- `int`, `char`, `float`, `double`, `_Bool` ve `<stdbool.h>`
- Tür değiştiriciler: `short`, `long`, `signed`, `unsigned`
- `sizeof`, `size_t`, `<limits.h>` ve `<float.h>`
- Sabit değerler, kaçış dizileri, `const` ve `#define`

**Çözümlü örnek:** çalıştığı makinedeki her temel türün boyutunu ve değer aralığını bildiren, bunları standardın gerçekte verdiği en düşük güvencelerle karşılaştıran program.

[🖼️ Sunum](/files/c/sunumlar/Hafta_05_Degiskenler_Turler_ve_Sabitler.html) · [📖 Ders notu](/files/c/Hafta_05_Degiskenler_Turler_ve_Sabitler.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week05_variables_types_and_constants)

---

### Hafta 6: İşleçler ve İfadeler
- Aritmetik, ilişkisel ve mantıksal işleçler
- Atama ve bileşik atama
- Artırma, azaltma ve virgül işleci
- Öncelik, birleşme yönü ve parantez kullanımı
- Değerlendirme sırası, dizilim noktaları ve yan etkiler

**Çözümlü örnek:** değerleri önce kâğıt üzerinde kestirilip sonra programla sınanan bir ifade kümesi; bunlardan birinin değerlendirme sırasını standart belirlemez.

[🖼️ Sunum](/files/c/sunumlar/Hafta_06_Islecler_ve_Ifadeler.html) · [📖 Ders notu](/files/c/Hafta_06_Islecler_ve_Ifadeler.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week06_operators_and_expressions)

---

### Hafta 7: Tür Dönüşümleri
- Örtük dönüşüm ve tamsayı yükseltmesi
- Olağan aritmetik dönüşümler
- Tür dönüştürme işleciyle açık dönüşüm
- İşaretli ve işaretsiz türleri karıştırmak
- Tamsayı taşması, kesilme ve kayan noktalı duyarlık
- Kayan noktalı karşılaştırma, birikmiş hata ve özel değerler: `NaN` ve sonsuz

**Çözümlü örnek:** işaretli ile işaretsiz bir karşılaştırmanın sonsuza dek döndüğü ve ondalık kesirlerin toplamının eşitlik sınamasından geçemediği bir program; ikisinin de nedeni bulunur ve giderilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_07_Tur_Donusumleri.html) · [📖 Ders notu](/files/c/Hafta_07_Tur_Donusumleri.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week07_type_conversions)

---

### Hafta 8: Biçimli Girdi ve Çıktı
- `printf` biçim belirteçleri, genişlik, duyarlık ve bayraklar
- `scanf` ve kullanıcı girdisini okumak
- Girdi tamponu sorunları ve hatadan toparlanma
- `getchar` ve `putchar` ile karakter karakter girdi ve çıktı
- Kullanıcı girdisini doğrulamak ve girdi hatalarını açıkça bildirmek

**Çözümlü örnek:** sayı okuyan, hatalı biçimli girdiyi reddeden, girdi tamponunu temizleyen ve bozuk veride asla sonsuz döngüye girmeyen etkileşimli bir istem.

[🖼️ Sunum](/files/c/sunumlar/Hafta_08_Bicimli_Girdi_ve_Cikti.html) · [📖 Ders notu](/files/c/Hafta_08_Bicimli_Girdi_ve_Cikti.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week08_formatted_input_and_output)

---

### Hafta 9: Koşul Deyimleri
- `if`, `else if` ve `else`
- İç içe ve zincirleme koşullar
- Koşul (üçlü) işleci
- `switch`, `case`, `default` ve aşağı düşme
- Kısa devre değerlendirmesi ve yaygın mantık hataları

**Çözümlü örnek:** bir kez `if`/`else if` zinciriyle, bir kez de `switch` ile iki kez yazılan bir sınıflandırıcı; her birinin artıları ve eksileri açıkça ortaya konur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_09_Kosul_Deyimleri.html) · [📖 Ders notu](/files/c/Hafta_09_Kosul_Deyimleri.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week09_conditional_statements)

---

### Hafta 10: Döngüler ve Akış Denetimi
- `for`, `while` ve `do-while`
- Döngü sayaçları, değişmezler ve sonlanma koşulları
- İç içe döngüler
- `break`, `continue` ve `goto`
- Sonsuz döngüler ve bir eksik ya da bir fazla hataları

**Çözümlü örnek:** bir asal eleği ve biçimlendirilmiş bir çarpım tablosu; her birinin döngü değişmezi açıkça belirtilir ve bütün sınır durumları sınanır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_10_Donguler_ve_Akis_Denetimi.html) · [📖 Ders notu](/files/c/Hafta_10_Donguler_ve_Akis_Denetimi.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week10_loops_and_flow_control)

---

### Hafta 11: Fonksiyonlar
- Bildirim, tanım ve çağrı
- Parametreler, dönüş değerleri ve `void`
- Fonksiyon prototipleri ve yerleri
- Değerle aktarma anlamı ve çağrı yığını
- Başarı ve başarısızlık davranışı belli, küçük ve tek amaçlı fonksiyonlar tasarlamak

**Çözümlü örnek:** tek parça bir program adlandırılmış fonksiyonlara bölünür; sonunda çalışmayan bir yer değiştirme fonksiyonu ve bunun neden henüz çalışamayacağına ilk bakış gelir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_11_Fonksiyonlar.html) · [📖 Ders notu](/files/c/Hafta_11_Fonksiyonlar.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week11_functions)

---

### Hafta 12: Tek ve Çok Boyutlu Diziler
- Dizileri bildirmek, ilk değer vermek ve dolaşmak
- `size_t` ile indekslemek ve dizi sınırlarına uymak
- Sınır dışı erişim ve sonuçları
- İki boyutlu diziler ve satır öncelikli bellek düzeni
- Yaygın dizi algoritmaları: toplam, en küçük ve en büyük, ters çevirme, doğrusal arama

**Çözümlü örnek:** açık sınır denetimli bir matris devriği ve sınır dışı bir yazmanın tam olarak neyi bozduğunun gösterimi.

[🖼️ Sunum](/files/c/sunumlar/Hafta_12_Diziler.html) · [📖 Ders notu](/files/c/Hafta_12_Diziler.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week12_one_and_multi_dimensional_arrays)

---

### Hafta 13: İşaretçilere Giriş
- Bellek adresleri ve adres alma işleci
- İşaretçi bildirimi, ilk değer verme ve içeriğine erişim
- `NULL`, ilk değer verilmemiş ve başıboş işaretçiler
- İşaretçi türleri, `void *` ve tür güvenliği
- Diziden işaretçiye dönüşüm, dizileri fonksiyonlara aktarmak ve `sizeof`'un fonksiyon içinde neden değiştiği

**Çözümlü örnek:** 11. haftadaki başarısız yer değiştirme fonksiyonunun çalışır hâle getirilmesi; bir parametre üzerinde `sizeof` kullanmaktan doğan dizi uzunluğu hatasının bulunup açıklanması.

[🖼️ Sunum](/files/c/sunumlar/Hafta_13_Isaretcilere_Giris.html) · [📖 Ders notu](/files/c/Hafta_13_Isaretcilere_Giris.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week13_introduction_to_pointers)

---

### Hafta 14: Dizgiler ve Karakter İşleme
- Karakter dizileri, boş sonlandırıcı ve dizgi sabitleri
- `fgets` ve `puts` ile dizgi okumak ve yazdırmak; `gets` neden asla kullanılmamalıdır
- `<string.h>`: `strlen`, `strcpy`, `strncpy`, `strcmp`, `strcat`, `strchr`, `strstr`, `strtok`
- Blok bellek işlemleri: `memcpy`, `memmove`, `memset` ve `memcmp`
- `<ctype.h>` sınıflandırması, tampon boyutları, kesilme ve `snprintf` ile güvenli dizgi oluşturmak

**Çözümlü örnek:** uzunluk, kopyalama, karşılaştırma ve arama işlemlerinden oluşan küçük bir dizgi araç takımı önce elle yazılır, sonra kütüphane sürümleriyle değiştirilir; dizgi sabitine yazmanın yol açtığı çökme de gösterilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_14_Dizgiler_ve_Karakterler.html) · [📖 Ders notu](/files/c/Hafta_14_Dizgiler_ve_Karakterler.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week14_strings_and_character_handling)

---

## Orta (Hafta 15-28)

### Hafta 15: İşaretçi Aritmetiği ve Diziler
- İşaretçileri artırmak, azaltmak ve karşılaştırmak
- İşaretçi çıkarma ve `ptrdiff_t`
- Dizileri ve dizgileri işaretçilerle dolaşmak
- İşaretçiyi gösteren işaretçiler ve işaretçi dizileri
- İşaretçi tabanlı ve indeks tabanlı kalıplar

**Çözümlü örnek:** indeksle yazılmış bir dizi dolaşımı işaretçiyle yürümeye çevrilir; iki sürümün okunabilirliği ve ürettiği kod karşılaştırılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_15_Isaretci_Aritmetigi_ve_Diziler.html) · [📖 Ders notu](/files/c/Hafta_15_Isaretci_Aritmetigi_ve_Diziler.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week15_pointer_arithmetic_and_arrays)

---

### Hafta 16: Fonksiyon Parametresi Olarak İşaretçiler
- Başvuruyla aktarmayı taklit etmek
- Çağıranın değişkenlerini değiştirmek ve çıktı parametreleri
- `const` işaretçiler, `const` nesneye işaretçiler ve bir disiplin olarak `const` doğruluğu
- İşaretçileri güvenle döndürmek ve sarkan dönüşlerden kaçınmak
- Dizgileri ve çok boyutlu dizileri aktarmak
- Karmaşık bildirimleri okumak ve yazmak: sağ-sol kuralı ve `cdecl` aracı

**Çözümlü örnek:** bir durum kodu döndüren ve sonucunu bir çıktı parametresiyle yazan ayrıştırma fonksiyonu; ayrıca zor bir dizi bildirim, her seferinde bir niteleyici çözülerek okunur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_16_Parametre_Olarak_Isaretciler.html) · [📖 Ders notu](/files/c/Hafta_16_Parametre_Olarak_Isaretciler.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week16_pointers_as_function_parameters)

---

### Hafta 17: Kapsam, Yaşam Süresi ve Program Bellek Düzeni
- Blok, dosya ve fonksiyon kapsamı
- Otomatik ve statik depolama süresi
- Yerel değişkenler, genel değişkenler ve `static` yerel değişkenler
- Çalışan bir programın bellek düzeni: metin, rodata, veri, bss, yığın ve heap
- Çağrı yığını: çerçeveler, parametreler, yerel değişkenler ve dönüş adresleri
- Gölgeleme, ad çakışmaları ve genel durumun bedeli

**Çözümlü örnek:** bir yerel değişkenin, bir `static` değişkenin, bir genel değişkenin, bir dizgi sabitinin ve bir heap bloğunun adresini yazdıran program; tek bir çalıştırmada sürecin bütün bellek haritasını gösterir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_17_Kapsam_ve_Bellek_Duzeni.html) · [📖 Ders notu](/files/c/Hafta_17_Kapsam_ve_Bellek_Duzeni.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week17_scope_lifetime_and_program_memory_layout)

---

### Hafta 18: Özyineleme
- Temel durumlar ve özyinelemeli durumlar
- Çağrı yığınının davranışı ve yığın çerçeveleri
- Klasik örnekler: faktöriyel, Fibonacci, Hanoi Kuleleri ve ikili arama
- Özyineleme derinliği, yığın taşması ve kuyruk çağrıları
- Özyinelemeli ve yinelemeli çözümler

**Çözümlü örnek:** Hanoi Kuleleri ve özyinelemeli ikili arama bir hata ayıklayıcıda adım adım izlenir; 17. haftadaki yığın çerçevelerinin büyüyüp çözülüşü gözlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_18_Ozyineleme.html) · [📖 Ders notu](/files/c/Hafta_18_Ozyineleme.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week18_recursion)

---

### Hafta 19: Dinamik Bellek Ayırma
- Heap ve yığın karşılaştırması
- `malloc`, `calloc`, `realloc` ve `free`
- Ayırma başarısızlıklarını denetlemek
- Büyüyebilen diziler ve dinamik ayrılmış iki boyutlu diziler
- Sahiplik, yaşam süresi, ayırma sözleşmeleri ve `init`/`destroy` çiftleri

**Çözümlü örnek:** kapasitesini `realloc` ile ikiye katlayan ve temiz biçimde serbest bırakılan büyüyebilen bir dizi; dersin geri kalanında sürekli dönülen veri yapısı budur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_19_Dinamik_Bellek_Ayirma.html) · [📖 Ders notu](/files/c/Hafta_19_Dinamik_Bellek_Ayirma.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week19_dynamic_memory_allocation)

---

### Hafta 20: Bellek Hataları ve Tanılanması
- Bellek sızıntıları
- Sarkan işaretçiler ve serbest bıraktıktan sonra kullanma
- Çift serbest bırakma ve geçersiz serbest bırakma
- Tampon taşmaları ve sınır dışı erişim
- Bellek hatalarını sanitizerler (sanitizer) ve Valgrind ile saptamak

**Çözümlü örnek:** bir sızıntı, bir serbest bıraktıktan sonra kullanma ve bir baytlık bir taşma ekilmiş 19. hafta dizisi; her biri farklı bir araçla bulunup düzeltilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_20_Bellek_Hatalari.html) · [📖 Ders notu](/files/c/Hafta_20_Bellek_Hatalari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week20_memory_errors_and_their_diagnosis)

---

### Hafta 21: Yapılar
- Bildirim, ilk değer verme ve atamalı ilk değer vericiler
- `.` ve `->` ile üyeye erişim
- İç içe yapılar ve yapı dizileri
- Yapıları parametre ve dönüş değeri olarak kullanmak
- Yapıya işaretçiler ve kendine gönderme yapan türler

**Çözümlü örnek:** bir kayıt dizisinde tutulan bir kayıt türü, hem değerle hem işaretçiyle aktarılır; her birinin kopyalama bedeli ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_21_Yapilar.html) · [📖 Ders notu](/files/c/Hafta_21_Yapilar.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week21_structures)

---

### Hafta 22: Birleşimler, Numaralandırmalar ve Tür Takma Adları
- Numaralandırılmış türler ve altta yatan gösterimleri
- `typedef` ile tür takma adları
- Birleşimler, ortak depolama ve etiketli birleşimler
- Yapı dolgusu ve `offsetof`
- Yapı, birleşim ve numaralandırma arasında seçim yapmak

**Çözümlü örnek:** tamsayı, double ya da dizgi tutabilen etiketli bir birleşim; ayrıca yapı üyelerinin sırasını değiştirmenin `sizeof` değerini nasıl etkilediğinin gösterimi.

[🖼️ Sunum](/files/c/sunumlar/Hafta_22_Birlesimler_ve_Numaralandirmalar.html) · [📖 Ders notu](/files/c/Hafta_22_Birlesimler_ve_Numaralandirmalar.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week22_unions_enumerations_and_type_aliases)

---

### Hafta 23: Program Argümanları ve Girdi
- `argc` ve `argv` ile program argümanları
- Dizgiden sayıya dönüşüm: `atoi`, `strtol`, `strtod` ve `endptr` argümanı
- Argümanları doğrulamak ve hatalı biçimli girdiyi reddetmek
- Girdiyi argümanlardan ya da `stdin`'den almak
- Kabuk boru hattında iyi bir arada çalışan programlar yazmak

**Çözümlü örnek:** parametrelerini argüman olarak alan, hepsini doğrulayan ve verisini standart girdiden okuyan bir sayısal süzgeç.

[🖼️ Sunum](/files/c/sunumlar/Hafta_23_Program_Argumanlari_ve_Girdi.html) · [📖 Ders notu](/files/c/Hafta_23_Program_Argumanlari_ve_Girdi.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week23_program_arguments_and_input)

---

### Hafta 24: Standart Kütüphanenin Araç Kutusu
- `<math.h>`: sayısal fonksiyonlar, `-lm` ile bağlamak ve kayan noktalı tuzaklar
- `<time.h>`: `time_t`, `struct tm`, biçimlendirme ve geçen süreyi ölçmek
- Sözde rastgele sayılar: `rand`, `srand` ve sınırlılıkları
- Standart kütüphanenin neyi sağlayıp neyi sağlamadığı ve üçüncü taraf kütüphaneye ne zaman başvurulacağı
- Kılavuz sayfalarını, kütüphane belgelerini ve standardın kendi metnini okumak

**Çözümlü örnek:** rastgele bir veri kümesi üreten, üzerinde istatistik hesaplayan ve hesabın ne kadar sürdüğünü bildiren program.

[🖼️ Sunum](/files/c/sunumlar/Hafta_24_Standart_Kutuphane.html) · [📖 Ders notu](/files/c/Hafta_24_Standart_Kutuphane.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week24_the_standard_library_toolbox)

---

### Hafta 25: Bit Düzeyinde İşlemler
- Bit düzeyinde VE, VEYA, ÖZELVEYA ve DEĞİL
- Sola ve sağa kaydırmalar; aritmetik ve mantıksal kaydırma
- Bit maskeleri: bayrakları kurmak, silmek, tersine çevirmek ve sınamak
- Bit alanları ve taşınabilirlik sınırlılıkları
- Uygulamada kullanımları: izinler, paketleme ve sağlama toplamları

**Çözümlü örnek:** bir izin bayrağı sistemi ve bir bit sayma (popcount) yordamı; birkaç gerçekleştirim açıklık ve hız bakımından karşılaştırılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_25_Bit_Duzeyinde_Islemler.html) · [📖 Ders notu](/files/c/Hafta_25_Bit_Duzeyinde_Islemler.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week25_bit_level_operations)

---

### Hafta 26: Dosyalar ve Akışlar
- Akışlar, `FILE` türü, `fopen` kipleri ve `fclose`
- Metin ve ikili erişim; `fprintf`, `fscanf`, `fgets` ve `fputs`
- İkili kayıtlar için `fread` ve `fwrite`
- `fseek`, `ftell`, `rewind`, `fgetpos` ve `fsetpos` ile konumlandırma
- Akış durumu ve tamponlama: `feof`, `ferror`, `clearerr`, `fflush` ve `setvbuf`
- `stdin`, `stdout`, `stderr`, yönlendirme, geçici dosyalar ve taşınabilir dosya işleme tuzakları

**Çözümlü örnek:** sınırlayıcılı bir metin dosyasını satır satır okuyan bir program ve aynı veriyi sabit boyutlu ikili kayıtlar olarak saklayıp herhangi birine doğrudan atlayan ikinci bir program.

[🖼️ Sunum](/files/c/sunumlar/Hafta_26_Dosyalar_ve_Akislar.html) · [📖 Ders notu](/files/c/Hafta_26_Dosyalar_ve_Akislar.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week26_files_and_streams)

---

### Hafta 27: Hata Yönetimi Stratejileri
- Derleme zamanı, bağlama zamanı ve çalışma zamanı hataları
- Fonksiyon dönüş değerlerini tutarlı biçimde denetlemek
- `errno`, `perror` ve `strerror` ile hata bildirmek
- `assert` ve `_Static_assert` ile savlar
- `goto` kalıbıyla kaynak temizliği, hata bildirim gelenekleri ve API düzeyinde hata sözleşmeleri

**Çözümlü örnek:** 26. haftadaki dosya okuyucu tek bir hata sözleşmesi ve tek bir temizlik yolu etrafında yeniden yazılır; hiçbir hata yolunda bir tanıtıcı sızdırmaz.

[🖼️ Sunum](/files/c/sunumlar/Hafta_27_Hata_Yonetimi.html) · [📖 Ders notu](/files/c/Hafta_27_Hata_Yonetimi.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week27_error_handling_strategies)

---

### Hafta 28: Önişlemci ve Modüler Programlama
- Nesne benzeri ve fonksiyon benzeri makrolar; parantezleme ve çift değerlendirme
- `#` ile dizgiye çevirme, `##` ile belirteç yapıştırma, koşullu derleme ve önceden tanımlı makrolar
- Bildirimleri tanımlardan ayırmak; başlık ve kaynak dosyaları tasarlamak
- Include korumaları, `#pragma once`, `extern`, bağlantı türü ve çoklu tanım hataları
- `static` ve opak işaretçilerle bilgi gizleme
- Proje düzeni, genel ve özel başlıklar, API belgeleme ve sahiplik açıklamaları

**Çözümlü örnek:** 19. haftanın büyüyebilen dizisi, genel bir başlığı, gizli bir gerçekleştirimi ve önişlemcinin tümüyle kapatabildiği hata ayıklama günlüğü olan yeniden kullanılabilir bir modüle dönüştürülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_28_Onislemci_ve_Moduler_Programlama.html) · [📖 Ders notu](/files/c/Hafta_28_Onislemci_ve_Moduler_Programlama.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week28_the_preprocessor_and_modular_programming)

---

## İleri (Hafta 29-42)

### Hafta 29: Program ve Kütüphane Derlemek
- Birden çok çeviri birimini derlemek ve bağlamak
- Bir Makefile yazmak ve bakımını yapmak
- CMake ile proje yapılandırması
- `ar` ile statik kütüphaneler, paylaşımlı ve dinamik kütüphaneler
- Hata ayıklama ve yayın derlemeleri, sanitizer derlemeleri, test hedefleri ve uyarı profilleri
- Bağlama sırası, simge çözümleme ve `nm` ile `objdump` ile inceleme

**Çözümlü örnek:** 28. haftanın modülü hem statik hem paylaşımlı kütüphane olarak derlenir; önce bir Makefile, sonra eşdeğer bir CMake yapılandırması kullanılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_29_Program_ve_Kutuphane_Derleme.html) · [📖 Ders notu](/files/c/Hafta_29_Program_ve_Kutuphane_Derleme.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week29_building_programs_and_libraries)

---

### Hafta 30: Fonksiyon İşaretçileri, Geri Çağırma ve Genel Programlama
- Fonksiyon işaretçilerini bildirmek, atamak ve çağırmak
- Fonksiyonları argüman olarak aktarmak; özel karşılaştırıcılarla `qsort` ve `bsearch`
- Fonksiyon işaretçisi dizileri, dağıtım tabloları ve çok biçimli davranışı taklit etmek
- `void *` ile genel kapsayıcılar
- Değişken uzunluklu argüman listeleri: `va_list`, `va_start`, `va_arg`, `va_end` ve `printf` benzeri bir fonksiyon yazmak
- `_Generic` ile türe dayalı seçim ve makro tabanlı genel veri yapıları

**Çözümlü örnek:** 19. haftanın dizisi, `void *` ve bir karşılaştırma geri çağırması ile herhangi bir eleman türünü tutacak biçimde genelleştirilir, sonra `qsort` ile sıralanır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_30_Fonksiyon_Isaretcileri.html) · [📖 Ders notu](/files/c/Hafta_30_Fonksiyon_Isaretcileri.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week30_function_pointers_callbacks_and_generic_programming)

---

### Hafta 31: Komut Satırı Arayüzleri ve Ortam
- Komut satırı seçeneklerini elle ve `getopt` ile ayrıştırmak
- Program sonlandırma: `exit`, `_Exit` ve `atexit`
- `getenv` ve `setenv` ile ortam değişkenleri
- Argümanlar, dosyalar ve ortam değişkenleri yoluyla yapılandırma
- Betiklenebilir, sınanabilir arayüzler tasarlamak: çıkış durumu, `stdout` ve `stderr` ayrımı ve açık tanılar

**Çözümlü örnek:** kısa ve uzun seçenekleri, bir `--help` ekranı, dosya ve ortamdan katmanlanan yapılandırması ve bir kabuk betiğinin işleyebileceği çıkış kodları olan bir süzgeç aracı.

[🖼️ Sunum](/files/c/sunumlar/Hafta_31_Komut_Satiri_ve_Ortam.html) · [📖 Ders notu](/files/c/Hafta_31_Komut_Satiri_ve_Ortam.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week31_command_line_interfaces_and_the_environment)

---

### Hafta 32: Bağlı Veri Yapıları
- Kendine gönderme yapan yapılar ve düğüm ayırma
- Tek yönlü, çift yönlü ve dairesel bağlı listeler
- Yığınlar ve kuyruklar
- Ekleme, silme, dolaşma ve ters çevirme
- Liste işlemlerinin maliyeti ve bir listenin diziyi ne zaman geçtiği

**Çözümlü örnek:** tek bir düğüm türü üzerine kurulu çift yönlü bir liste ve bir kuyruk; ortaya ekleme için 19. haftanın dizisiyle başarım karşılaştırması yapılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_32_Bagli_Veri_Yapilari.html) · [📖 Ders notu](/files/c/Hafta_32_Bagli_Veri_Yapilari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week32_linked_data_structures)

---

### Hafta 33: Ağaçlar, Hash Tabloları ve Soyut Veri Türleri
- İkili ağaçlar ve ikili arama ağaçları
- Dolaşmalar ve özyinelemeli ağaç algoritmaları
- Özet fonksiyonları, çakışma çözümü ve hash tabloları
- Zaman ve uzay karmaşıklığı: büyük-O gösterimi ve uygulamadaki maliyet
- Opak bir tanıtıcı ve kararlı bir API sınırıyla soyut veri türü tasarlamak

**Çözümlü örnek:** bir hash tablosu ve bir ikili arama ağacı aynı opak arayüzün ardına konur; veri kümesi büyüdükçe arama maliyetleri birbirine karşı ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_33_Agaclar_ve_Hash_Tablolari.html) · [📖 Ders notu](/files/c/Hafta_33_Agaclar_ve_Hash_Tablolari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week33_trees_hash_tables_and_abstract_data_types)

---

### Hafta 34: Başarım ve Bellek Düzeni
- Bellek hiyerarşisi, önbellek davranışı ve erişim yerelliği
- Veri düzeni, yapı paketleme ve hız üzerindeki etkileri
- En iyileme düzeyleri ve derleyiciye ne zaman güvenilmesi gerektiği
- Derleyicinin ürettiği assembly'yi Compiler Explorer ve `objdump` ile okumak
- `perf`, `gprof` ve `callgrind` ile profil çıkarmak ve ölçüm yapmak
- Açıklık ile hız arasındaki ödünleşimler

**Çözümlü örnek:** önbelleğe düşman bir matris döngüsü yerellik gözetilerek yeniden yazılır; hız artışı ölçülür ve iki sürümün ürettiği assembly yan yana okunur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_34_Basarim_ve_Bellek_Duzeni.html) · [📖 Ders notu](/files/c/Hafta_34_Basarim_ve_Bellek_Duzeni.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week34_performance_and_memory_layout)

---

### Hafta 35: Hata Ayıklama, Test ve Analiz
- İlk savunma hattı olarak derleyici uyarıları
- GDB ile etkileşimli hata ayıklama: kesme noktaları, izleme noktaları ve geri izlemeler
- Statik çözümleme araçları
- C'de birim testi ve kod kapsamını ölçmek
- Bir hatayı en küçük yeniden üretilebilir duruma indirgemek
- Sürekli tümleştirme kavramları: otomatik derlemeler, testler, uyarılar ve sanitizer çalıştırmaları

**Çözümlü örnek:** 33. haftanın soyut veri türü için bir test takımı; sanitizerler altında çalıştırılır ve bir sürekli tümleştirme yapılandırmasında kapsam raporu üretir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_35_Hata_Ayiklama_ve_Test.html) · [📖 Ders notu](/files/c/Hafta_35_Hata_Ayiklama_ve_Test.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week35_debugging_testing_and_analysis)

---

### Hafta 36: Tanımsız Davranış ve Güvenli Kodlama
- Tanımsız davranış nedir ve derleyiciler onu nasıl kullanır
- Yaygın kaynaklar: taşma, ilk değer verilmemiş okumalar ve geçersiz işaretçiler
- Sıkı takma ad kuralı, tür oyunları ve `restrict`'in rolü
- Gerçekleştirime bağlı ve belirtilmemiş davranış
- Tampon taşmaları, biçim dizgisi açıkları ve tamsayı taşması zafiyetleri
- Savunmacı uygulamalar ve güvenli kodlama kılavuzları

**Çözümlü örnek:** tanımsız davranış yüzünden `-O0` ile doğru, `-O2` ile yanlış davranan bir program; bir sanitizeryle tanılanır ve düzeltilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_36_Tanimsiz_Davranis_ve_Guvenli_Kodlama.html) · [📖 Ders notu](/files/c/Hafta_36_Tanimsiz_Davranis_ve_Guvenli_Kodlama.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week36_undefined_behavior_and_secure_coding)

---

### Hafta 37: Taşınabilirlik ve Makine Modeli
- Tür boyutları ve `<stdint.h>` içindeki sabit genişlikli türler
- Bayt sıralaması ve bayt sırası dönüşümü
- `_Alignas` ve `_Alignof` ile hizalama ve paketlenmiş veri
- Platform, derleyici ve kütüphane farkları
- Karakter kodlaması: geniş karakterler, `<wchar.h>` ve UTF-8
- Taşınabilir serileştirme: ikili dosya biçimleri, dolgu ve sürümlü kayıtlar

**Çözümlü örnek:** bir makinede yazılan ikili kayıt biçimi, ters bayt sıralı ve farklı hizalama kurallı bir makinede doğru okunur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_37_Tasinabilirlik.html) · [📖 Ders notu](/files/c/Hafta_37_Tasinabilirlik.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week37_portability_and_the_machine_model)

---

### Hafta 38: Tür Niteleyicileri, Satır İçi Fonksiyonlar ve Modern C
- `volatile`, `restrict` ve `register`
- `inline` ve `static inline`
- Bileşik sabitler, ayrıca adsız yapılar ve birleşimler
- Değişken uzunluklu diziler ve ödünleşimleri
- `_Noreturn` ve `setjmp` ile `longjmp` ile yerel olmayan sıçramalar

**Çözümlü örnek:** `restrict` ile ve onsuz derlenen sık çalışan bir döngü, aradaki fark doğrudan üretilen assembly'den okunur; ayrıca bir bileşik sabit olarak kurulmuş bir arama tablosu.

[🖼️ Sunum](/files/c/sunumlar/Hafta_38_Tur_Niteleyicileri_ve_Modern_C.html) · [📖 Ders notu](/files/c/Hafta_38_Tur_Niteleyicileri_ve_Modern_C.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week38_type_qualifiers_inlining_and_modern_c)

---

### Hafta 39: Süreçler, Sinyaller ve Alt Düzey G/Ç
- Dosya tanımlayıcıları ve `open`, `read`, `write` ile `close` arayüzü
- `fork` ve `exec` ile süreç oluşturmak
- Alt süreçleri beklemek, çıkış durumu ve `system`
- Sinyaller, sinyal işleyicileri ve eşzamansız sinyal güvenliği
- Borular ve yönlendirme

**Çözümlü örnek:** çatallanan, bir komutu çalıştıran, iki komutu bir boruyla bağlayan ve geride zombi süreç bırakmadan bir kesmeyi işleyen minik bir kabuk.

[🖼️ Sunum](/files/c/sunumlar/Hafta_39_Surecler_ve_Sinyaller.html) · [📖 Ders notu](/files/c/Hafta_39_Surecler_ve_Sinyaller.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week39_processes_signals_and_low_level_i_o)

---

### Hafta 40: Soketlerle Ağ Programlama
- İstemci-sunucu modeli, TCP ve UDP karşılaştırması ve Berkeley soket API'si
- Adresler, portlar, `htons` ve `htonl` ile bayt sırası dönüşümü ve `getaddrinfo` ile ad çözümleme
- Bir TCP istemcisi yazmak: `socket`, `connect`, `send` ve `recv`
- Bir TCP sunucusu yazmak: `bind`, `listen`, `accept` ve her bağlantı için çatallanan bir alt süreçle istemcilere hizmet vermek
- İleti çerçeveleme, kısmi okuma ve yazmalar, zaman aşımları ve ağ hatalarını yönetmek

**Çözümlü örnek:** satır tabanlı bir TCP sunucusu ve ona uygun bir istemci, gerçek bir soket üzerinden konuşur; kısmi okuma ve yazmalar doğru biçimde ele alınır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_40_Ag_Programlama.html) · [📖 Ders notu](/files/c/Hafta_40_Ag_Programlama.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week40_network_programming_with_sockets)

---

### Hafta 41: Eşzamanlılık ve C Bellek Modeli
- C11 `<threads.h>` ve POSIX iş parçacıklarıyla iş parçacıkları
- Yarış koşulları, muteksler ve koşul değişkenleri
- `_Thread_local` ile iş parçacığına özgü depolama
- Atomikler, `<stdatomic.h>` ve C bellek modeli
- Standart kütüphanede yeniden girişlilik ve iş parçacığı güvenliği: `errno`, `strtok_r` ve `localtime_r`
- Kilitlenme, açlık ve eşzamanlı programlarda hata ayıklamak

**Çözümlü örnek:** bir muteks ve bir koşul değişkeniyle korunan üretici-tüketici boru hattı; gerçek bir veri yarışı önce bir iş parçacığı sanitizersiyle ortaya çıkarılır, sonra giderilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_41_Eszamanlilik.html) · [📖 Ders notu](/files/c/Hafta_41_Eszamanlilik.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week41_concurrency_and_the_c_memory_model)

---

### Hafta 42: Usta İşi C Kodunu Okumak
- C neden böyle görünür: dizi dönüşümü, boş sonlandırıcılı dizgiler ve bildirimin kullanımı taklit etmesi
- Tanımsız davranış neden vardır ve standart neyi bilerek gerçekleştirime bırakır
- Gerçek kod tabanlarını okumak: sqlite, musl, lua, redis ve git
- Tanıdık olmayan kodda ev üslubunu, hata geleneklerini ve sahiplik geleneklerini tanımak
- Ödünç almaya değer kalıpları çıkarmak ve almamak gerekenleri ayırt etmek

**Çözümlü örnek:** saygın bir açık kaynak C projesinden kendi içinde bütün bir modül baştan sona okunur; belleğin sahiplik kuralları yalnızca koddan yeniden kurulur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_42_Usta_Isi_C_Kodu.html) · [📖 Ders notu](/files/c/Hafta_42_Usta_Isi_C_Kodu.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week42_reading_excellent_c)

---

## Profesyonel (Hafta 43-56)

### Hafta 43: Var Olan Bir Kod Tabanında Çalışmak
- Tanıdık olmayan C kodunda `grep`, `ctags`, dil sunucuları ve çağrı çizgeleriyle yol bulmak
- Yazmadan önce okumak: giriş noktaları, veri akışı ve gizli değişmezler
- Kendi seçmediğiniz geleneklere, adlandırmaya ve hata yönetimi sözleşmelerine uymak
- `git bisect` ile bir gerilemenin yerini bulmak
- Kendi yazmadığınız koda en küçük, incelenebilir değişikliği yapmak

**Çözümlü örnek:** tanıdık olmayan bir açık kaynak C projesinde gerçek bir hatanın yeri bulunup giderilir; değişiklik, düzeltmenin elverdiği kadar küçük tutulur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_43_Var_Olan_Kod_Tabani.html) · [📖 Ders notu](/files/c/Hafta_43_Var_Olan_Kod_Tabani.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week43_working_in_an_existing_codebase)

---

### Hafta 44: Ortak Geliştirme ve Kod İncelemesi
- Dallanma, birleştirme, yeniden temellendirme ve çakışmaları çözmek
- Çekme istekleri ve inceleme iş akışı
- C kodunu bellek güvenliği, sahiplik ve tanımsız davranış açısından incelemek
- Commit düzeni, değişiklik günlükleri ve anlamsal sürümleme
- Hata raporları, yeniden üretme örnekleri ve gerileme testleri

**Çözümlü örnek:** bir gerileme testiyle çekme isteği olarak sunulan bir değişiklik ve başkasının C yamasına bir bellek güvenliği denetim listesine göre yazılmış bir inceleme.

[🖼️ Sunum](/files/c/sunumlar/Hafta_44_Ortak_Gelistirme_ve_Kod_Incelemesi.html) · [📖 Ders notu](/files/c/Hafta_44_Ortak_Gelistirme_ve_Kod_Incelemesi.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week44_collaborative_development_and_code_review)

---

### Hafta 45: C Kütüphanelerini Paketlemek ve Dağıtmak
- Kararlı bir genel API ve sürümleme politikası tasarlamak
- Paylaşımlı kütüphane sürümleme: `soname`, simge sürümleme ve ABI uyumluluğu
- Kurulum düzenleri, `pkg-config` ve bir kütüphaneyi başka bir projeden kullanmak
- Yayımlanan başlıklar için başlık temizliği: ad alanı, include'lar ve görünürlük
- Kullanımdan kaldırma, geçiş yolları ve geriye dönük uyumluluk

**Çözümlü örnek:** 29. haftanın kütüphanesine bir sürüm numarası, bir `pkg-config` dosyası ve bir kurulum hedefi verilir; sonra yalnızca genel başlığı gören ayrı bir projeden kullanılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_45_Kutuphane_Paketleme.html) · [📖 Ders notu](/files/c/Hafta_45_Kutuphane_Paketleme.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week45_packaging_and_distributing_c_libraries)

---

### Hafta 46: ABI ve Başka Dillerle Birlikte Çalışma
- Çağrı sözleşmeleri, yığın çerçeveleri ve platform ABI'si
- Ad bozma, `extern "C"` ve C ile C++'ı birlikte bağlamak
- Bir C API'sini Python'a `ctypes` ve CFFI ile, Rust'a ve Java'ya JNI ile açmak
- Bir dil sınırı boyunca yapıları, geri çağırmaları ve bellek sahipliğini aktarmak
- Satır içi assembly ve derleyici içkinleri

**Çözümlü örnek:** 45. haftanın kütüphanesi Python'dan ve C++'tan çağrılır; her ayırmanın sahipliği sınırda açıkça belirlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_46_ABI_ve_Diller_Arasi_Calisma.html) · [📖 Ders notu](/files/c/Hafta_46_ABI_ve_Diller_Arasi_Calisma.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week46_abi_and_interfacing_with_other_languages)

---

### Hafta 47: Olay Güdümlü ve Ölçeklenebilir G/Ç
- Bloklayan ve bloklamayan dosya tanımlayıcıları
- `select`, `poll` ve `epoll` ya da `kqueue` ile çoğullama
- Bir olay döngüsünü yapılandırmak
- Olay döngüsü içinde zamanlayıcılar ve sinyal işleme: `signalfd` ve kendi kendine boru hilesi
- İş parçacığı havuzları ve olay döngüleri, ayrıca C10K sorunu

**Çözümlü örnek:** 40. haftanın sunucusu, binlerce eşzamanlı bağlantıya hizmet veren tek iş parçacıklı bir olay döngüsü olarak yeniden yazılır; sonra çatallanan sürümle karşılaştırılarak ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_47_Olay_Gudumlu_GC.html) · [📖 Ders notu](/files/c/Hafta_47_Olay_Gudumlu_GC.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week47_event_driven_and_scalable_i_o)

---

### Hafta 48: Fuzzing ve Güvenlik Testi
- libFuzzer ve AFL++ ile kapsama güdümlü fuzzing
- Bir fuzz hedefi yazmak ve tohum derlemi oluşturmak
- Fuzzing'i sanitizerler ve savlarla birleştirmek
- Çökmeleri ayıklamak, girdileri küçültmek ve zafiyetleri bildirmek
- Tehdit modelleme ve C kodunun güvenlik incelemesini yürütmek

**Çözümlü örnek:** 23. haftanın girdi ayrıştırıcısı için bir fuzz hedefi, bir çökme üretene dek çalıştırılır; başarısız girdi küçültülür ve hata giderilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_48_Fuzzing_ve_Guvenlik_Testi.html) · [📖 Ders notu](/files/c/Hafta_48_Fuzzing_ve_Guvenlik_Testi.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week48_fuzzing_and_security_testing)

---

### Hafta 49: Gömülü C ve Çapraz Derleme
- Mikrodenetleyici mimarisi: flash, SRAM ve çevre birimleri
- Çapraz derleyiciler, hedef üçlüleri ve `arm-none-eabi-gcc` ile araç zinciri kurulumu
- Serbest durumlu ve barındırılan ortamlar, tam bir standart kütüphane olmadan yaşamak
- Başlangıç kodu, sıfırlama vektörü ve `main`'e nasıl varıldığı
- Çıplak metal bir imaj derlemek ve fiziksel donanıma gerek kalmadan QEMU altında çalıştırmak

**Çözümlü örnek:** bir ARM Cortex-M hedefi için çapraz derlenen, `qemu-system-arm` altında çalıştırılan ve sıfırlama vektöründen `main`'in ilk satırına kadar izlenen yanıp sönen LED programı.

[🖼️ Sunum](/files/c/sunumlar/Hafta_49_Gomulu_C_ve_Capraz_Derleme.html) · [📖 Ders notu](/files/c/Hafta_49_Gomulu_C_ve_Capraz_Derleme.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week49_embedded_c_and_cross_compilation)

---

### Hafta 50: Belleğe Eşlemli G/Ç ve Donanım Yazmaçları
- Öykünülen makinenin bellek haritası ve çevre birimi yazmaç blokları
- Donanım yazmaçları neden `volatile` ister ve aksi hâlde derleyici ne yapabilir
- Bit maskeleri, bit alanları ve yazmaç tanım yapılarıyla yazmaç erişimi
- Basit GPIO, zamanlayıcı ve UART sürücüleri yazmak
- Bir veri sayfasını ve bir başvuru kılavuzunu okumak

**Çözümlü örnek:** öykünülen makinenin donanım yazmaçlarına doğrudan yazılmış bir UART sürücüsü ve `volatile` kaldırılır kaldırılmaz aynı sürücünün bozulması.

[🖼️ Sunum](/files/c/sunumlar/Hafta_50_Donanim_Yazmaclari.html) · [📖 Ders notu](/files/c/Hafta_50_Donanim_Yazmaclari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week50_memory_mapped_i_o_and_hardware_registers)

---

### Hafta 51: Kesmeler ve Gerçek Zamanlı Davranış
- Kesme vektör tablosu ve kesme hizmet yordamları
- Öncelikler, iç içe geçme ve kesme gecikmesi
- Bir kesme hizmet yordamı ile ana kod arasında veri paylaşmak: `volatile`, atomikler ve kritik bölgeler
- Yoklama ve kesme karşılaştırması, girdi sıçrama giderme
- Yanıt süresini benzetim çevrimleriyle ölçmek ve sınırlamak

**Çözümlü örnek:** önce yoklamayla, sonra kesmeyle gerçekleştirilen bir düğme işleyicisi; her birinin yanıt gecikmesi benzetim çevrimleriyle ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_51_Kesmeler_ve_Gercek_Zaman.html) · [📖 Ders notu](/files/c/Hafta_51_Kesmeler_ve_Gercek_Zaman.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week51_interrupts_and_real_time_behavior)

---

### Hafta 52: Bağlayıcı Betikleri ve Ürün Yazılımında Bellek Düzeni
- Bölümler: `.text`, `.rodata`, `.data` ve `.bss`
- Bağlayıcı betikleri ve kod ile veriyi belirli bellek bölgelerine yerleştirmek
- Başlangıç dizisi: `.data`'yı kopyalamak ve `.bss`'yi sıfırlamak
- Yığın ve heap yerleşimi, yığın taşmasını saptamak
- `size`, `objdump` ve harita dosyalarıyla bir imajı incelemek

**Çözümlü örnek:** bir ürün yazılımı imajı bölüm bölüm ayrıştırılır, harita dosyası okunur ve bir değişken bilerek farklı bir bellek bölgesine taşınır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_52_Baglayici_Betikleri.html) · [📖 Ders notu](/files/c/Hafta_52_Baglayici_Betikleri.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week52_linker_scripts_and_firmware_memory_layout)

---

### Hafta 53: Kısıtlı Kaynaklarla Programlama
- `malloc` olmadan programlamak: statik ayırma, bellek havuzları ve halka tamponlar
- Sabit noktalı aritmetik ve kayan noktadan kaçınmak
- Arama tabloları, kod boyutu ve `-Os` ile yer için en iyileme
- Güç yönetimi ve düşük güç kipleri
- Bekçi zamanlayıcıları, voltaj düşüşü algılama ve hata işleyicileri

**Çözümlü örnek:** hiç heap kullanmadan çalışan sabit boyutlu bir bellek havuzu ve sabit noktalı bir süzgeç; her tasarım seçiminin kod boyutu bedeli ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_53_Kisitli_Kaynaklarla_Programlama.html) · [📖 Ders notu](/files/c/Hafta_53_Kisitli_Kaynaklarla_Programlama.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week53_constrained_resource_programming)

---

### Hafta 54: Gerçek Zamanlı İşletim Sistemleri
- Çıplak metal süper döngü ve bir gerçek zamanlı işletim sistemi (RTOS)
- Görevler, zamanlama ilkeleri ve öncelikler
- Bir RTOS'ta kuyruklar, semaforlar ve muteksler
- Öncelik terslenmesi ve ondan nasıl kaçınılacağı
- Süper döngü, RTOS ve olay güdümlü tasarım arasında seçim yapmak

**Çözümlü örnek:** aynı cihaz yazılımı önce bir süper döngü olarak, sonra bir dizi FreeRTOS görevi olarak yazılır; ikisi de `qemu-system-arm` altında çalıştırılır ve zamanlama davranışları karşılaştırılır. Depo süper döngü sürümünü doğrudan derler; FreeRTOS sürümü için notlarda anlatıldığı gibi ayrıca indirilmesi gereken FreeRTOS çekirdeği gerekir, çünkü depoya dahil değildir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_54_Gercek_Zamanli_Isletim_Sistemleri.html) · [📖 Ders notu](/files/c/Hafta_54_Gercek_Zamanli_Isletim_Sistemleri.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week54_real_time_operating_systems)

---

### Hafta 55: Gömülü Sistemlerde Hata Ayıklama ve Test
- Simülatörün gdb sunucusuna bağlanan GDB ile çalışan bir imajda kaynak düzeyinde hata ayıklamak
- Kısıtlı hedeflerde izleme: semihosting, günlükleme ve izleme tamponları
- Ürün yazılımını ana makinede sınanabilir kılan donanım soyutlama katmanları
- Ana makinede birim testleri ve simülatör döngü içinde testi
- Simülatör izlemesi ve komut sayımı ile zamanlamayı ve çevre birimi trafiğini gözlemlemek

**Çözümlü örnek:** 50. haftanın sürücüsü bir donanım soyutlama katmanının ardına alınır, ana makinede birim testinden geçirilir ve sonra simülatörün içinde GDB altında adım adım izlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_55_Gomulu_Hata_Ayiklama.html) · [📖 Ders notu](/files/c/Hafta_55_Gomulu_Hata_Ayiklama.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week55_embedded_debugging_and_testing)

---

### Hafta 56: Uzun Ömürlü C Kod Tabanlarının Bakımı
- Eski ve K&R dönemi kodu okumak ve güncellemek
- Yeniden düzenlemeden önce karakterizasyon testleri yazmak
- Gözlemlenebilir davranışı değiştirmeden adım adım yeniden düzenlemek
- C standartları, derleyiciler ve platformlar arasında geçiş yapmak
- Teknik borcu, kullanımdan kaldırmayı ve uzun vadeli desteği yönetmek

**Çözümlü örnek:** eski bir C kodu karakterizasyon testlerinin altına alınır, sonra yeniden düzenlenip modern bir standarda taşınır; davranışın hiç değişmediğini testler kanıtlar.

[🖼️ Sunum](/files/c/sunumlar/Hafta_56_Uzun_Omurlu_Kod_Tabanlari.html) · [📖 Ders notu](/files/c/Hafta_56_Uzun_Omurlu_Kod_Tabanlari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week56_maintaining_long_lived_c_codebases)

</div>

<div data-lt="en" lang="en" markdown="1">

---

## Textbook

[📕 Programming with C: Procedural Thinking and Practice (PDF, 6.0 MB)](https://sercankulcu.github.io/courses-pdfs/c/Programming-with-C.pdf)

---

## Code repository

Every program in the lecture notes lives in a repository, one directory per week, each with a Makefile and a README that links back to the week it came from.

```bash
git clone https://github.com/sercankulcu/programming-with-c
cd programming-with-c
make week01
```

[💻 sercankulcu/programming-with-c](https://github.com/sercankulcu/programming-with-c)

Most weeks are plain standard C and build the same way on Linux, macOS and Windows. Weeks 31, 39-41, 47 and 48 use POSIX interfaces that Windows does not provide in a form that would teach the same lesson, so run those under WSL — which week 1 already sets up. Weeks 49-55 cross-compile for ARM Cortex-M and run under QEMU, so they need no hardware.

---

## Course resources  

- **references**  
  [cppreference — C](https://en.cppreference.com/w/c) | 
  [Beej's Guide to C Programming](https://beej.us/guide/bgc/) | 
  [comp.lang.c FAQ](http://c-faq.com)

- **standards**  
  [ISO/IEC JTC1/SC22/WG14 — the C standards committee](https://www.open-std.org/jtc1/sc22/wg14/)

- **tools**  
  [GCC documentation](https://gcc.gnu.org/onlinedocs/) | 
  [GDB documentation](https://sourceware.org/gdb/documentation/) | 
  [Valgrind](https://valgrind.org) | 
  [Compiler Explorer](https://godbolt.org)

- **practice**  
  [Learn-C.org](https://www.learn-c.org) | 
  [Exercism C track](https://exercism.org/tracks/c)

---

## Preliminary Materials

* Prerequisites for preparation [html](/files/c/C_Procedural_Programming_Prerequisites.html)
* Key figures who have shaped the field [html](/files/c/C_Procedural_Programming_Important_People.html)
* Dictionary of terms used in the notes [html](/files/c/Dictionary.html)

---

## Study Questions

One deck per level, with multiple-choice, output and classic questions and their answers. Every program in an output question was compiled and run.

* Basic (weeks 1–14) [slides](/files/c/slides/Part_1_Basic_Study_Questions.html)
* Intermediate (weeks 15–28) [slides](/files/c/slides/Part_2_Intermediate_Study_Questions.html)
* Advanced (weeks 29–42) [slides](/files/c/slides/Part_3_Advanced_Study_Questions.html)
* Professional (weeks 43–56) [slides](/files/c/slides/Part_4_Professional_Study_Questions.html)

---

## Basic (Weeks 1-14)

### Week 1: Computers, Programs, and the C Toolchain
- How a computer executes a program: processor, memory, and storage
- Compilers, interpreters, and assemblers
- Installing a compiler and setting up an editor or IDE
- Writing, compiling, and running a first program
- Reading and understanding compiler messages

**Worked example:** a first program compiled and run from the command line, then broken on purpose so the compiler's diagnostics can be read and understood.

[🖼️ Slides](/files/c/slides/Week_01_Computers_and_Toolchain.html) · [📖 Notes](/files/c/Week_01_Computers_and_Toolchain.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week01_computers_programs_and_the_c_toolchain)

---

### Week 2: History, Standards, and the Compilation Model
- Origins of C: BCPL, B, and Unix
- K&R C, ANSI C, and ISO standardization
- C89, C99, C11, C17, and C23, and what each added
- Translation phases: preprocessing, compilation, assembly, and linking
- Selecting a standard and useful flags: `-std=`, `-Wall`, `-Wextra`, `-g`

**Worked example:** one source file compiled under `-std=c89` and `-std=c23`, with the preprocessed, assembled, and linked output inspected at each stage.

[🖼️ Slides](/files/c/slides/Week_02_History_Standards_and_Compilation.html) · [📖 Notes](/files/c/Week_02_History_Standards_and_Compilation.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week02_history_standards_and_the_compilation_model)

---

### Week 3: Program Structure, Style, and Basic Output
- `main`, its return value, `EXIT_SUCCESS`, and `EXIT_FAILURE`
- `#include` and the standard library
- Statements, blocks, semicolons, and braces
- Comments, indentation, naming, formatting, and readability
- Producing output with `printf`
- Basic source-code workflow: folders, files, Git repositories, commits, and `.gitignore`

**Worked example:** a badly formatted program rewritten for readability and placed under version control with a meaningful first commit.

[🖼️ Slides](/files/c/slides/Week_03_Program_Structure_and_Style.html) · [📖 Notes](/files/c/Week_03_Program_Structure_and_Style.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week03_program_structure_style_and_basic_output)

---

### Week 4: Data Representation
- Binary, octal, and hexadecimal number systems
- Bits, bytes, and words
- Two's complement representation of signed integers
- IEEE 754 representation of floating-point numbers
- Character encoding and the ASCII table

**Worked example:** a program that prints an integer in binary, octal, and hexadecimal, and dumps the raw bytes of a `float` to expose its sign, exponent, and mantissa.

[🖼️ Slides](/files/c/slides/Week_04_Data_Representation.html) · [📖 Notes](/files/c/Week_04_Data_Representation.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week04_data_representation)

---

### Week 5: Variables, Types, and Constants
- Identifiers, declarations, and initialization
- `int`, `char`, `float`, `double`, `_Bool`, and `<stdbool.h>`
- Type modifiers: `short`, `long`, `signed`, `unsigned`
- `sizeof`, `size_t`, `<limits.h>`, and `<float.h>`
- Literals, escape sequences, `const`, and `#define`

**Worked example:** a program that reports the size and value range of every basic type on the host machine, compared with the minimum guarantees the standard actually makes.

[🖼️ Slides](/files/c/slides/Week_05_Variables_Types_and_Constants.html) · [📖 Notes](/files/c/Week_05_Variables_Types_and_Constants.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week05_variables_types_and_constants)

---

### Week 6: Operators and Expressions
- Arithmetic, relational, and logical operators
- Assignment and compound assignment
- Increment, decrement, and the comma operator
- Precedence, associativity, and parenthesization
- Evaluation order, sequence points, and side effects

**Worked example:** a set of expressions whose values are predicted on paper and then checked against the program, including one whose evaluation order the standard does not fix.

[🖼️ Slides](/files/c/slides/Week_06_Operators_and_Expressions.html) · [📖 Notes](/files/c/Week_06_Operators_and_Expressions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week06_operators_and_expressions)

---

### Week 7: Type Conversions
- Implicit conversion and integer promotion
- The usual arithmetic conversions
- Explicit conversion with casts
- Mixing signed and unsigned types
- Integer overflow, truncation, and floating-point precision
- Floating-point comparison, accumulated error, and the special values `NaN` and infinity

**Worked example:** a program in which a signed-unsigned comparison loops forever and a sum of decimal fractions fails an equality test, with both diagnosed and repaired.

[🖼️ Slides](/files/c/slides/Week_07_Type_Conversions.html) · [📖 Notes](/files/c/Week_07_Type_Conversions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week07_type_conversions)

---

### Week 8: Formatted Input and Output
- `printf` format specifiers, width, precision, and flags
- `scanf` and reading user input
- Input buffer problems and error recovery
- Character-at-a-time input and output with `getchar` and `putchar`
- Validating user input and reporting input errors clearly

**Worked example:** an interactive prompt that reads numbers, rejects malformed input, clears the input buffer, and never spins forever on bad data.

[🖼️ Slides](/files/c/slides/Week_08_Input_and_Output.html) · [📖 Notes](/files/c/Week_08_Input_and_Output.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week08_formatted_input_and_output)

---

### Week 9: Conditional Statements
- `if`, `else if`, and `else`
- Nested and chained conditions
- The conditional (ternary) operator
- `switch`, `case`, `default`, and fall-through
- Short-circuit evaluation and common logic errors

**Worked example:** a classifier written twice, once as an `if`/`else if` chain and once as a `switch`, with the trade-offs of each made explicit.

[🖼️ Slides](/files/c/slides/Week_09_Conditional_Statements.html) · [📖 Notes](/files/c/Week_09_Conditional_Statements.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week09_conditional_statements)

---

### Week 10: Loops and Flow Control
- `for`, `while`, and `do-while`
- Loop counters, invariants, and termination conditions
- Nested loops
- `break`, `continue`, and `goto`
- Infinite loops and off-by-one errors

**Worked example:** a prime sieve and a formatted multiplication table, with the loop invariant of each stated explicitly and every boundary case checked.

[🖼️ Slides](/files/c/slides/Week_10_Loops_and_Flow_Control.html) · [📖 Notes](/files/c/Week_10_Loops_and_Flow_Control.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week10_loops_and_flow_control)

---

### Week 11: Functions
- Declaration, definition, and calling
- Parameters, return values, and `void`
- Function prototypes and their placement
- Pass-by-value semantics and the call stack
- Designing small, single-purpose functions with clear success and failure behavior

**Worked example:** a monolithic program decomposed into named functions, ending with a swap function that fails and a first look at why it cannot work yet.

[🖼️ Slides](/files/c/slides/Week_11_Functions.html) · [📖 Notes](/files/c/Week_11_Functions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week11_functions)

---

### Week 12: One- and Multi-Dimensional Arrays
- Declaring, initializing, and traversing arrays
- Indexing with `size_t` and respecting array bounds
- Out-of-range access and its consequences
- Two-dimensional arrays and row-major memory layout
- Common array algorithms: sum, minimum and maximum, reversal, linear search

**Worked example:** a matrix transpose with explicit bounds checking, and a demonstration of exactly what an out-of-range write corrupts.

[🖼️ Slides](/files/c/slides/Week_12_Arrays.html) · [📖 Notes](/files/c/Week_12_Arrays.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week12_one_and_multi_dimensional_arrays)

---

### Week 13: Introduction to Pointers
- Memory addresses and the address-of operator
- Pointer declaration, initialization, and dereferencing
- `NULL`, uninitialized, and wild pointers
- Pointer types, `void *`, and type safety
- Array-to-pointer decay, passing arrays to functions, and why `sizeof` changes inside them

**Worked example:** the failed swap function from week 11 made to work, plus an array-length bug caused by `sizeof` on a parameter, found and explained.

[🖼️ Slides](/files/c/slides/Week_13_Introduction_to_Pointers.html) · [📖 Notes](/files/c/Week_13_Introduction_to_Pointers.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week13_introduction_to_pointers)

---

### Week 14: Strings and Character Handling
- Character arrays, the null terminator, and string literals
- Reading and printing strings with `fgets` and `puts`, and why `gets` must never be used
- `<string.h>`: `strlen`, `strcpy`, `strncpy`, `strcmp`, `strcat`, `strchr`, `strstr`, `strtok`
- Block memory operations: `memcpy`, `memmove`, `memset`, and `memcmp`
- `<ctype.h>` classification, buffer sizes, truncation, and safe string building with `snprintf`

**Worked example:** a small string toolkit — length, copy, compare, search — written by hand and then replaced with the library versions, including the crash that follows from writing to a string literal.

[🖼️ Slides](/files/c/slides/Week_14_Strings_and_Character_Handling.html) · [📖 Notes](/files/c/Week_14_Strings_and_Character_Handling.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week14_strings_and_character_handling)

---

## Intermediate (Weeks 15-28)

### Week 15: Pointer Arithmetic and Arrays
- Incrementing, decrementing, and comparing pointers
- Pointer subtraction and `ptrdiff_t`
- Traversing arrays and strings with pointers
- Pointers to pointers and arrays of pointers
- Pointer-based versus index-based idioms

**Worked example:** an array traversal rewritten from indexing to pointer walking, with the readability and the generated code of both versions compared.

[🖼️ Slides](/files/c/slides/Week_15_Pointer_Arithmetic_and_Arrays.html) · [📖 Notes](/files/c/Week_15_Pointer_Arithmetic_and_Arrays.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week15_pointer_arithmetic_and_arrays)

---

### Week 16: Pointers as Function Parameters
- Emulating pass-by-reference
- Modifying caller variables and output parameters
- `const` pointers, pointers to `const`, and `const` correctness as a discipline
- Returning pointers safely and avoiding dangling returns
- Passing strings and multidimensional arrays
- Reading and writing complex declarations: the right-left rule and the `cdecl` tool

**Worked example:** a parse function that returns a status code and writes its result through an output parameter, plus a set of hairy declarations decoded one qualifier at a time.

[🖼️ Slides](/files/c/slides/Week_16_Pointers_as_Parameters.html) · [📖 Notes](/files/c/Week_16_Pointers_as_Parameters.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week16_pointers_as_function_parameters)

---

### Week 17: Scope, Lifetime, and Program Memory Layout
- Block, file, and function scope
- Automatic and static storage duration
- Local variables, global variables, and `static` locals
- The memory layout of a running program: text, rodata, data, bss, stack, and heap
- The call stack: frames, parameters, locals, and return addresses
- Shadowing, name conflicts, and the cost of global state

**Worked example:** a program that prints the address of a local, a `static`, a global, a string literal, and a heap block, revealing the whole memory map of the process in a single run.

[🖼️ Slides](/files/c/slides/Week_17_Scope_and_Program_Memory_Layout.html) · [📖 Notes](/files/c/Week_17_Scope_and_Program_Memory_Layout.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week17_scope_lifetime_and_program_memory_layout)

---

### Week 18: Recursion
- Base cases and recursive cases
- Call stack behavior and stack frames
- Classic examples: factorial, Fibonacci, Towers of Hanoi, and binary search
- Recursion depth, stack overflow, and tail calls
- Recursive versus iterative solutions

**Worked example:** Towers of Hanoi and a recursive binary search stepped through in a debugger, watching the stack frames from week 17 grow and unwind.

[🖼️ Slides](/files/c/slides/Week_18_Recursion.html) · [📖 Notes](/files/c/Week_18_Recursion.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week18_recursion)

---

### Week 19: Dynamic Memory Allocation
- The heap versus the stack
- `malloc`, `calloc`, `realloc`, and `free`
- Checking allocation failures
- Growable arrays and dynamically allocated two-dimensional arrays
- Ownership, lifetime, allocation conventions, and `init`/`destroy` pairs

**Worked example:** a growable array that doubles its capacity with `realloc` and frees cleanly — the data structure the rest of the course keeps coming back to.

[🖼️ Slides](/files/c/slides/Week_19_Dynamic_Memory_Allocation.html) · [📖 Notes](/files/c/Week_19_Dynamic_Memory_Allocation.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week19_dynamic_memory_allocation)

---

### Week 20: Memory Errors and Their Diagnosis
- Memory leaks
- Dangling pointers and use-after-free
- Double free and invalid free
- Buffer overruns and out-of-bounds access
- Detecting memory errors with sanitizers and Valgrind

**Worked example:** the week 19 array seeded with a leak, a use-after-free, and a one-byte overrun, each found and fixed with a different tool.

[🖼️ Slides](/files/c/slides/Week_20_Memory_Errors.html) · [📖 Notes](/files/c/Week_20_Memory_Errors.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week20_memory_errors_and_their_diagnosis)

---

### Week 21: Structures
- Declaration, initialization, and designated initializers
- Member access with `.` and `->`
- Nested structures and arrays of structures
- Structures as parameters and return values
- Pointers to structures and self-referential types

**Worked example:** a record type held in an array of records, passed both by value and by pointer, with the copying cost of each measured.

[🖼️ Slides](/files/c/slides/Week_21_Structures.html) · [📖 Notes](/files/c/Week_21_Structures.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week21_structures)

---

### Week 22: Unions, Enumerations, and Type Aliases
- Enumerated types and their underlying representation
- Type aliases with `typedef`
- Unions, shared storage, and tagged unions
- Structure padding and `offsetof`
- Choosing between a structure, a union, and an enumeration

**Worked example:** a tagged union that holds an integer, a double, or a string, and a demonstration of how reordering struct members changes `sizeof`.

[🖼️ Slides](/files/c/slides/Week_22_Unions_Enums_and_Typedef.html) · [📖 Notes](/files/c/Week_22_Unions_Enums_and_Typedef.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week22_unions_enumerations_and_type_aliases)

---

### Week 23: Program Arguments and Input
- Program arguments with `argc` and `argv`
- String-to-number conversion: `atoi`, `strtol`, `strtod`, and the `endptr` argument
- Validating arguments and rejecting malformed input
- Taking input from arguments versus from `stdin`
- Writing programs that compose well in a shell pipeline

**Worked example:** a numeric filter that takes its parameters as arguments, validates every one of them, and reads its data from standard input.

[🖼️ Slides](/files/c/slides/Week_23_Program_Arguments_and_Input.html) · [📖 Notes](/files/c/Week_23_Program_Arguments_and_Input.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week23_program_arguments_and_input)

---

### Week 24: The Standard Library Toolbox
- `<math.h>`: numeric functions, linking with `-lm`, and floating-point pitfalls
- `<time.h>`: `time_t`, `struct tm`, formatting, and measuring elapsed time
- Pseudo-random numbers: `rand`, `srand`, and their limitations
- What the standard library does and does not provide, and when to reach for a third-party library
- Reading manual pages, library documentation, and the text of the standard itself

**Worked example:** a program that generates a random data set, computes statistics over it, and reports how long the computation took.

[🖼️ Slides](/files/c/slides/Week_24_Standard_Library_Toolbox.html) · [📖 Notes](/files/c/Week_24_Standard_Library_Toolbox.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week24_the_standard_library_toolbox)

---

### Week 25: Bit-Level Operations
- Bitwise AND, OR, XOR, and NOT
- Left and right shifts; arithmetic versus logical shift
- Bit masks: setting, clearing, toggling, and testing flags
- Bit-fields and their portability limitations
- Practical uses: permissions, packing, and checksums

**Worked example:** a permission-flag system and a population-count routine, with several implementations compared for clarity and for speed.

[🖼️ Slides](/files/c/slides/Week_25_Bit_Level_Operations.html) · [📖 Notes](/files/c/Week_25_Bit_Level_Operations.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week25_bit_level_operations)

---

### Week 26: Files and Streams
- Streams, the `FILE` type, `fopen` modes, and `fclose`
- Text versus binary access; `fprintf`, `fscanf`, `fgets`, and `fputs`
- `fread` and `fwrite` for binary records
- Positioning with `fseek`, `ftell`, `rewind`, `fgetpos`, and `fsetpos`
- Stream state and buffering: `feof`, `ferror`, `clearerr`, `fflush`, and `setvbuf`
- `stdin`, `stdout`, `stderr`, redirection, temporary files, and portable file-processing pitfalls

**Worked example:** a program that reads a delimited text file line by line, and a second that stores the same data as fixed-size binary records and seeks directly to any one of them.

[🖼️ Slides](/files/c/slides/Week_26_Files_and_Streams.html) · [📖 Notes](/files/c/Week_26_Files_and_Streams.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week26_files_and_streams)

---

### Week 27: Error Handling Strategies
- Compile-time, link-time, and runtime errors
- Checking function return values consistently
- Error reporting with `errno`, `perror`, and `strerror`
- Assertions with `assert` and `_Static_assert`
- Resource cleanup with the `goto` idiom, error-reporting conventions, and API-level error contracts

**Worked example:** the file reader from week 26 rewritten around a single error contract with one cleanup path, leaking no handle on any failure route.

[🖼️ Slides](/files/c/slides/Week_27_Error_Handling.html) · [📖 Notes](/files/c/Week_27_Error_Handling.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week27_error_handling_strategies)

---

### Week 28: The Preprocessor and Modular Programming
- Object-like and function-like macros; parenthesization and double evaluation
- Stringification with `#`, token pasting with `##`, conditional compilation, and predefined macros
- Separating declarations from definitions; designing header and source files
- Include guards, `#pragma once`, `extern`, linkage, and multiple-definition errors
- Information hiding with `static` and opaque pointers
- Project layout, public versus private headers, API documentation, and ownership comments

**Worked example:** the growable array of week 19 turned into a reusable module with a public header, a hidden implementation, and debug logging the preprocessor can switch off entirely.

[🖼️ Slides](/files/c/slides/Week_28_Preprocessor_and_Modular_Programming.html) · [📖 Notes](/files/c/Week_28_Preprocessor_and_Modular_Programming.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week28_the_preprocessor_and_modular_programming)

---

## Advanced (Weeks 29-42)

### Week 29: Building Programs and Libraries
- Compiling and linking multiple translation units
- Writing and maintaining a Makefile
- Project configuration with CMake
- Static libraries with `ar`, and shared and dynamic libraries
- Debug and release builds, sanitizer builds, test targets, and warning profiles
- Linking order, symbol resolution, and inspection with `nm` and `objdump`

**Worked example:** the week 28 module built as both a static and a shared library, driven first by a Makefile and then by an equivalent CMake configuration.

[🖼️ Slides](/files/c/slides/Week_29_Building_and_Libraries.html) · [📖 Notes](/files/c/Week_29_Building_and_Libraries.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week29_building_programs_and_libraries)

---

### Week 30: Function Pointers, Callbacks, and Generic Programming
- Declaring, assigning, and calling function pointers
- Passing functions as arguments; `qsort` and `bsearch` with custom comparators
- Arrays of function pointers, dispatch tables, and simulating polymorphic behavior
- Generic containers with `void *`
- Variable argument lists: `va_list`, `va_start`, `va_arg`, `va_end`, and writing a `printf`-like function
- Type-based selection with `_Generic` and macro-based generic data structures

**Worked example:** the week 19 array generalized to hold any element type through `void *` and a comparison callback, then sorted with `qsort`.

[🖼️ Slides](/files/c/slides/Week_30_Function_Pointers_and_Generic_Programming.html) · [📖 Notes](/files/c/Week_30_Function_Pointers_and_Generic_Programming.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week30_function_pointers_callbacks_and_generic_programming)

---

### Week 31: Command-Line Interfaces and the Environment
- Parsing command-line options by hand and with `getopt`
- Program termination: `exit`, `_Exit`, and `atexit`
- Environment variables with `getenv` and `setenv`
- Configuration through arguments, files, and environment variables
- Designing scriptable, testable interfaces: exit status, `stdout` versus `stderr`, and clear diagnostics

**Worked example:** a filter tool with short and long options, a `--help` screen, configuration layered from file and environment, and exit codes a shell script can act on.

[🖼️ Slides](/files/c/slides/Week_31_Command_Line_Interfaces_and_Environment.html) · [📖 Notes](/files/c/Week_31_Command_Line_Interfaces_and_Environment.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week31_command_line_interfaces_and_the_environment)

---

### Week 32: Linked Data Structures
- Self-referential structures and node allocation
- Singly, doubly, and circular linked lists
- Stacks and queues
- Insertion, deletion, traversal, and reversal
- The cost of list operations and when a list beats an array

**Worked example:** a doubly linked list and a queue built on one node type, benchmarked against the week 19 array for insertion in the middle.

[🖼️ Slides](/files/c/slides/Week_32_Linked_Data_Structures.html) · [📖 Notes](/files/c/Week_32_Linked_Data_Structures.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week32_linked_data_structures)

---

### Week 33: Trees, Hash Tables, and Abstract Data Types
- Binary trees and binary search trees
- Traversals and recursive tree algorithms
- Hash functions, collision handling, and hash tables
- Time and space complexity: big-O notation and practical cost
- Designing an abstract data type with an opaque handle and a stable API boundary

**Worked example:** a hash table and a binary search tree placed behind the same opaque interface, with lookup cost measured against each other as the data set grows.

[🖼️ Slides](/files/c/slides/Week_33_Trees_Hash_Tables_and_ADTs.html) · [📖 Notes](/files/c/Week_33_Trees_Hash_Tables_and_ADTs.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week33_trees_hash_tables_and_abstract_data_types)

---

### Week 34: Performance and Memory Layout
- The memory hierarchy, cache behavior, and locality of reference
- Data layout, structure packing, and their effect on speed
- Optimization levels and when to trust the compiler
- Reading the compiler's generated assembly with Compiler Explorer and `objdump`
- Profiling and measurement with `perf`, `gprof`, and `callgrind`
- Trade-offs between clarity and speed

**Worked example:** a cache-hostile matrix loop rewritten for locality, with the speedup measured and the generated assembly of both versions read side by side.

[🖼️ Slides](/files/c/slides/Week_34_Performance_and_Memory_Layout.html) · [📖 Notes](/files/c/Week_34_Performance_and_Memory_Layout.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week34_performance_and_memory_layout)

---

### Week 35: Debugging, Testing, and Analysis
- Compiler warnings as the first line of defense
- Interactive debugging with GDB: breakpoints, watchpoints, and backtraces
- Static analysis tools
- Unit testing in C and measuring code coverage
- Reducing a failure to a minimal reproducible case
- Continuous integration concepts: automated builds, tests, warnings, and sanitizer runs

**Worked example:** a test suite for the week 33 abstract data type, run under sanitizers with coverage reporting in a continuous integration configuration.

[🖼️ Slides](/files/c/slides/Week_35_Debugging_and_Testing.html) · [📖 Notes](/files/c/Week_35_Debugging_and_Testing.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week35_debugging_testing_and_analysis)

---

### Week 36: Undefined Behavior and Secure Coding
- What undefined behavior is and how compilers exploit it
- Common sources: overflow, uninitialized reads, and invalid pointers
- Strict aliasing, type punning, and the role of `restrict`
- Implementation-defined and unspecified behavior
- Buffer overflows, format-string flaws, and integer-overflow vulnerabilities
- Defensive practices and secure-coding guidelines

**Worked example:** a program that behaves correctly at `-O0` and incorrectly at `-O2` because of undefined behavior, diagnosed with a sanitizer and then corrected.

[🖼️ Slides](/files/c/slides/Week_36_Undefined_Behavior_and_Secure_Coding.html) · [📖 Notes](/files/c/Week_36_Undefined_Behavior_and_Secure_Coding.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week36_undefined_behavior_and_secure_coding)

---

### Week 37: Portability and the Machine Model
- Type sizes and fixed-width types in `<stdint.h>`
- Endianness and byte-order conversion
- Alignment with `_Alignas` and `_Alignof`, and packed data
- Platform, compiler, and library differences
- Character encoding: wide characters, `<wchar.h>`, and UTF-8
- Portable serialization: binary file formats, padding, and versioned records

**Worked example:** a binary record format written on one machine and read back correctly on a machine with the opposite byte order and different alignment rules.

[🖼️ Slides](/files/c/slides/Week_37_Portability_and_Machine_Model.html) · [📖 Notes](/files/c/Week_37_Portability_and_Machine_Model.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week37_portability_and_the_machine_model)

---

### Week 38: Type Qualifiers, Inlining, and Modern C
- `volatile`, `restrict`, and `register`
- `inline` and `static inline`
- Compound literals, and anonymous structures and unions
- Variable-length arrays and their trade-offs
- `_Noreturn` and non-local jumps with `setjmp` and `longjmp`

**Worked example:** a hot loop compiled with and without `restrict`, the difference read straight from the generated assembly, and a lookup table built as a compound literal.

[🖼️ Slides](/files/c/slides/Week_38_Type_Qualifiers_and_Modern_C.html) · [📖 Notes](/files/c/Week_38_Type_Qualifiers_and_Modern_C.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week38_type_qualifiers_inlining_and_modern_c)

---

### Week 39: Processes, Signals, and Low-Level I/O
- File descriptors and the `open`, `read`, `write`, and `close` interface
- Creating processes with `fork` and `exec`
- Waiting on child processes, exit status, and `system`
- Signals, signal handlers, and async-signal safety
- Pipes and redirection

**Worked example:** a miniature shell that forks, executes a command, connects two commands with a pipe, and handles an interrupt without leaving zombies behind.

[🖼️ Slides](/files/c/slides/Week_39_Processes_Signals_and_Low_Level_IO.html) · [📖 Notes](/files/c/Week_39_Processes_Signals_and_Low_Level_IO.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week39_processes_signals_and_low_level_i_o)

---

### Week 40: Network Programming with Sockets
- The client–server model, TCP versus UDP, and the Berkeley socket API
- Addresses, ports, byte-order conversion with `htons` and `htonl`, and name resolution with `getaddrinfo`
- Writing a TCP client: `socket`, `connect`, `send`, and `recv`
- Writing a TCP server: `bind`, `listen`, `accept`, and serving clients with a forked child per connection
- Message framing, partial reads and writes, timeouts, and network error handling

**Worked example:** a line-based TCP server and a matching client talking to each other over a real socket, with partial reads and writes handled correctly.

[🖼️ Slides](/files/c/slides/Week_40_Network_Programming_with_Sockets.html) · [📖 Notes](/files/c/Week_40_Network_Programming_with_Sockets.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week40_network_programming_with_sockets)

---

### Week 41: Concurrency and the C Memory Model
- Threads with C11 `<threads.h>` and POSIX threads
- Race conditions, mutexes, and condition variables
- Thread-local storage with `_Thread_local`
- Atomics, `<stdatomic.h>`, and the C memory model
- Reentrancy and thread safety in the standard library: `errno`, `strtok_r`, and `localtime_r`
- Deadlock, starvation, and debugging concurrent programs

**Worked example:** a producer–consumer pipeline guarded by a mutex and a condition variable, with a real data race first exposed by a thread sanitizer and then eliminated.

[🖼️ Slides](/files/c/slides/Week_41_Concurrency_and_Memory_Model.html) · [📖 Notes](/files/c/Week_41_Concurrency_and_Memory_Model.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week41_concurrency_and_the_c_memory_model)

---

### Week 42: Reading Excellent C
- Why C looks the way it does: array decay, null-terminated strings, and declaration-mimics-use
- Why undefined behavior exists, and what the standard deliberately leaves to the implementation
- Reading real codebases: sqlite, musl, lua, redis, and git
- Recognizing house style, error conventions, and ownership conventions in unfamiliar code
- Extracting idioms worth borrowing, and recognizing ones that should not be

**Worked example:** one self-contained module from a well-regarded open-source C project read end to end, with its memory-ownership rules reconstructed from the code alone.

[🖼️ Slides](/files/c/slides/Week_42_Reading_Excellent_C.html) · [📖 Notes](/files/c/Week_42_Reading_Excellent_C.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week42_reading_excellent_c)

---

## Professional (Weeks 43-56)

### Week 43: Working in an Existing Codebase
- Navigating unfamiliar C with `grep`, `ctags`, language servers, and call graphs
- Reading before writing: entry points, data flow, and hidden invariants
- Following conventions, naming, and error-handling contracts you did not choose
- Locating a regression with `git bisect`
- Making a minimal, reviewable change to code you did not write

**Worked example:** a real defect located and fixed in an unfamiliar open-source C project, with the change kept as small as the fix allows.

[🖼️ Slides](/files/c/slides/Week_43_Working_in_an_Existing_Codebase.html) · [📖 Notes](/files/c/Week_43_Working_in_an_Existing_Codebase.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week43_working_in_an_existing_codebase)

---

### Week 44: Collaborative Development and Code Review
- Branching, merging, rebasing, and resolving conflicts
- Pull requests and the review workflow
- Reviewing C for memory safety, ownership, and undefined behavior
- Commit hygiene, changelogs, and semantic versioning
- Issue reports, reproduction cases, and regression tests

**Worked example:** a change submitted as a pull request with a regression test, and a review written on someone else's C patch against a memory-safety checklist.

[🖼️ Slides](/files/c/slides/Week_44_Collaborative_Development_and_Code_Review.html) · [📖 Notes](/files/c/Week_44_Collaborative_Development_and_Code_Review.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week44_collaborative_development_and_code_review)

---

### Week 45: Packaging and Distributing C Libraries
- Designing a stable public API and a versioning policy
- Shared library versioning: `soname`, symbol versioning, and ABI compatibility
- Installation layouts, `pkg-config`, and consuming a library from another project
- Header hygiene for published headers: namespacing, includes, and visibility
- Deprecation, migration paths, and backward compatibility

**Worked example:** the week 29 library given a version number, a `pkg-config` file, and an install target, then consumed from a separate project that sees only the public header.

[🖼️ Slides](/files/c/slides/Week_45_Packaging_and_Distributing_Libraries.html) · [📖 Notes](/files/c/Week_45_Packaging_and_Distributing_Libraries.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week45_packaging_and_distributing_c_libraries)

---

### Week 46: ABI and Interfacing with Other Languages
- Calling conventions, stack frames, and the platform ABI
- Name mangling, `extern "C"`, and linking C with C++
- Exposing a C API to Python with `ctypes` and CFFI, to Rust, and to Java with JNI
- Passing structures, callbacks, and memory ownership across a language boundary
- Inline assembly and compiler intrinsics

**Worked example:** the week 45 library called from Python and from C++, with ownership of every allocation made explicit at the boundary.

[🖼️ Slides](/files/c/slides/Week_46_ABI_and_Language_Interoperability.html) · [📖 Notes](/files/c/Week_46_ABI_and_Language_Interoperability.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week46_abi_and_interfacing_with_other_languages)

---

### Week 47: Event-Driven and Scalable I/O
- Blocking versus non-blocking file descriptors
- Multiplexing with `select`, `poll`, and `epoll` or `kqueue`
- Structuring an event loop
- Timers and signal handling inside an event loop: `signalfd` and the self-pipe trick
- Thread pools versus event loops, and the C10K problem

**Worked example:** the week 40 server rewritten as a single-threaded event loop serving thousands of simultaneous connections, then measured against the forking version.

[🖼️ Slides](/files/c/slides/Week_47_Event_Driven_and_Scalable_IO.html) · [📖 Notes](/files/c/Week_47_Event_Driven_and_Scalable_IO.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week47_event_driven_and_scalable_i_o)

---

### Week 48: Fuzzing and Security Testing
- Coverage-guided fuzzing with libFuzzer and AFL++
- Writing a fuzz target and building a seed corpus
- Combining fuzzing with sanitizers and assertions
- Triaging crashes, minimizing inputs, and reporting vulnerabilities
- Threat modeling and conducting a security review of C code

**Worked example:** a fuzz target for the input parser of week 23, run until it produces a crash, with the failing input minimized and the defect fixed.

[🖼️ Slides](/files/c/slides/Week_48_Fuzzing_and_Security_Testing.html) · [📖 Notes](/files/c/Week_48_Fuzzing_and_Security_Testing.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week48_fuzzing_and_security_testing)

---

### Week 49: Embedded C and Cross-Compilation
- Microcontroller architecture: flash, SRAM, and peripherals
- Cross-compilers, target triples, and toolchain setup with `arm-none-eabi-gcc`
- Freestanding versus hosted environments, and life without a full standard library
- Startup code, the reset vector, and how `main` is reached
- Building a bare-metal image and running it under QEMU, with no physical hardware required

**Worked example:** a blinking-LED program cross-compiled for an ARM Cortex-M target, run under `qemu-system-arm`, and traced from the reset vector to the first line of `main`.

[🖼️ Slides](/files/c/slides/Week_49_Embedded_C_and_Cross_Compilation.html) · [📖 Notes](/files/c/Week_49_Embedded_C_and_Cross_Compilation.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week49_embedded_c_and_cross_compilation)

---

### Week 50: Memory-Mapped I/O and Hardware Registers
- The memory map and peripheral register blocks of the emulated machine
- Why hardware registers require `volatile` and what the compiler may otherwise do
- Register access with bit masks, bit-fields, and register-description structures
- Writing simple GPIO, timer, and UART drivers
- Reading a datasheet and a reference manual

**Worked example:** a UART driver written directly against the emulated machine's hardware registers, and the same driver breaking as soon as `volatile` is removed.

[🖼️ Slides](/files/c/slides/Week_50_Memory_Mapped_IO_and_Registers.html) · [📖 Notes](/files/c/Week_50_Memory_Mapped_IO_and_Registers.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week50_memory_mapped_i_o_and_hardware_registers)

---

### Week 51: Interrupts and Real-Time Behavior
- The interrupt vector table and interrupt service routines
- Priorities, nesting, and interrupt latency
- Sharing data between an ISR and main code: `volatile`, atomics, and critical sections
- Polling versus interrupts, and input debouncing
- Measuring and bounding response time in simulated cycles

**Worked example:** a button handler implemented first by polling and then by interrupt, with the response latency of each measured in simulated cycles.

[🖼️ Slides](/files/c/slides/Week_51_Interrupts_and_Real_Time_Behavior.html) · [📖 Notes](/files/c/Week_51_Interrupts_and_Real_Time_Behavior.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week51_interrupts_and_real_time_behavior)

---

### Week 52: Linker Scripts and Firmware Memory Layout
- Sections: `.text`, `.rodata`, `.data`, and `.bss`
- Linker scripts and placing code and data in specific memory regions
- The startup sequence: copying `.data` and zeroing `.bss`
- Stack and heap placement, and detecting stack overflow
- Inspecting an image with `size`, `objdump`, and map files

**Worked example:** a firmware image taken apart section by section, its map file read, and a variable deliberately relocated into a different memory region.

[🖼️ Slides](/files/c/slides/Week_52_Linker_Scripts_and_Firmware_Layout.html) · [📖 Notes](/files/c/Week_52_Linker_Scripts_and_Firmware_Layout.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week52_linker_scripts_and_firmware_memory_layout)

---

### Week 53: Constrained-Resource Programming
- Programming without `malloc`: static allocation, memory pools, and ring buffers
- Fixed-point arithmetic and avoiding floating point
- Lookup tables, code size, and optimizing for space with `-Os`
- Power management and low-power modes
- Watchdog timers, brown-out detection, and fault handlers

**Worked example:** a fixed-size memory pool and a fixed-point filter running with no heap at all, with the code-size cost of each design choice measured.

[🖼️ Slides](/files/c/slides/Week_53_Constrained_Resource_Programming.html) · [📖 Notes](/files/c/Week_53_Constrained_Resource_Programming.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week53_constrained_resource_programming)

---

### Week 54: Real-Time Operating Systems
- The bare-metal superloop versus an RTOS
- Tasks, scheduling policies, and priorities
- Queues, semaphores, and mutexes in an RTOS
- Priority inversion and how to avoid it
- Choosing between a superloop, an RTOS, and an event-driven design

**Worked example:** the same device firmware written first as a superloop and then as a set of FreeRTOS tasks, both run under `qemu-system-arm`, with the timing behavior of both compared. The repository builds the superloop version directly; the FreeRTOS version needs the FreeRTOS kernel, which is not included and is fetched separately as the notes describe.

[🖼️ Slides](/files/c/slides/Week_54_Real_Time_Operating_Systems.html) · [📖 Notes](/files/c/Week_54_Real_Time_Operating_Systems.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week54_real_time_operating_systems)

---

### Week 55: Embedded Debugging and Testing
- Source-level debugging of a running image with GDB attached to the simulator's gdb server
- Tracing on constrained targets: semihosting, logging, and trace buffers
- Hardware abstraction layers that make firmware testable on a host
- Host-side unit tests and simulator-in-the-loop testing
- Observing timing and peripheral traffic with simulator tracing and instruction counting

**Worked example:** the week 50 driver refactored behind a hardware abstraction layer, unit-tested on the host, and then stepped through inside the simulator under GDB.

[🖼️ Slides](/files/c/slides/Week_55_Embedded_Debugging_and_Testing.html) · [📖 Notes](/files/c/Week_55_Embedded_Debugging_and_Testing.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week55_embedded_debugging_and_testing)

---

### Week 56: Maintaining Long-Lived C Codebases
- Reading and modernizing legacy and K&R-era code
- Writing characterization tests before refactoring
- Refactoring incrementally without changing observable behavior
- Migrating between C standards, compilers, and platforms
- Managing technical debt, deprecation, and long-term support

**Worked example:** a piece of legacy C brought under characterization tests, then refactored and migrated to a modern standard with the tests proving the behavior never changed.

[🖼️ Slides](/files/c/slides/Week_56_Maintaining_Long_Lived_Codebases.html) · [📖 Notes](/files/c/Week_56_Maintaining_Long_Lived_Codebases.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week56_maintaining_long_lived_c_codebases)

</div>
