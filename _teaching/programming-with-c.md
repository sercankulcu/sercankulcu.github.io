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

## Başlangıç Kaynakları

* [C ile Programlamada Önemli İsimler (HTML)](/files/c/Onemli_Isimler.html)
* [C ile Programlama İçin Ön Bilgiler (HTML)](/files/c/On_Bilgiler.html)
* [Dersin Haritası (HTML)](/files/c/Ders_Haritasi.html)
* [Terim Sözlüğü (HTML)](/files/c/Sozluk.html)

---

## Kod Deposu

Ders notlarındaki her program bir depoda durur: her hafta için bir dizin, her dizinde bir Makefile ve bağlantısıyla geldiği haftaya geri götüren bir README vardır.

```bash
git clone https://github.com/sercankulcu/programming-with-c
cd programming-with-c
make week01
```

[💻 sercankulcu/programming-with-c](https://github.com/sercankulcu/programming-with-c)

Haftaların çoğu düz standart C'dir ve Linux, macOS ve Windows'ta aynı biçimde derlenir. 31, 39-41, 47 ve 48. haftalar, Windows'un aynı dersi verecek biçimde sunmadığı POSIX arayüzlerini kullanır; bunları, 1. haftada zaten kurulumu yapılan WSL altında çalıştırın. 49-55. haftalar ARM Cortex-M için çapraz derlenir ve QEMU altında çalışır; donanım gerektirmez.

---

## Ders Kaynakları

* **Başvuru kaynakları:** [cppreference — C](https://en.cppreference.com/w/c) · [Beej's Guide to C Programming](https://beej.us/guide/bgc/) · [comp.lang.c FAQ](https://c-faq.com/)
* **Standartlar:** [ISO/IEC JTC1/SC22/WG14 — C standartları komitesi](https://www.open-std.org/jtc1/sc22/wg14/)
* **Araçlar:** [GCC belgeleri](https://gcc.gnu.org/onlinedocs/) · [GDB belgeleri](https://sourceware.org/gdb/documentation/) · [Valgrind](https://valgrind.org/) · [Compiler Explorer](https://godbolt.org/)
* **Alıştırma:** [Learn-C.org](https://www.learn-c.org/) · [Exercism C parkuru](https://exercism.org/tracks/c)

---

## Çalışma Soruları

Her düzey için bir sunum; çoktan seçmeli, çıktı ve klasik sorular ile yanıtları bulunur. Çıktı sorularındaki her program derlenip çalıştırılmıştır.

* [Temel düzey (Hafta 1–14) çalışma soruları](/files/c/sunumlar/Kisim_1_Temel_Calisma_Sorulari.html)
* [Orta düzey (Hafta 15–28) çalışma soruları](/files/c/sunumlar/Kisim_2_Orta_Calisma_Sorulari.html)
* [İleri düzey (Hafta 29–42) çalışma soruları](/files/c/sunumlar/Kisim_3_Ileri_Calisma_Sorulari.html)
* [Profesyonel düzey (Hafta 43–56) çalışma soruları](/files/c/sunumlar/Kisim_4_Profesyonel_Calisma_Sorulari.html)

---

## Temel (Hafta 1-14)

### Hafta 1: Bilgisayarlar, Programlar ve C Araç Zinciri

Bir C programını yazmadan önce bilgisayarın onu nasıl çalıştırdığını bilmek gerekir. Bu hafta işlemci, bellek ve depolamanın bir programın yürütülmesindeki rolleriyle başlar; derleyici, yorumlayıcı ve birleştirici arasındaki fark açıklanır. Ardından bir derleyici kurulur, bir düzenleyici ya da tümleşik geliştirme ortamı hazırlanır ve ilk program yazılıp derlenerek çalıştırılır. Derleyici iletilerini okumak da baştan öğrenilir: çözümlü örnekte komut satırından derlenen ilk program bilerek bozulur ve derleyicinin tanıları tek tek okunup anlamlandırılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_01_Bilgisayarlar_ve_Arac_Zinciri.html) · [📖 Ders notu](/files/c/Hafta_01_Bilgisayarlar_ve_Arac_Zinciri.html) · [📝 Sorular](/files/c/sunumlar/Hafta_01_Bilgisayarlar_ve_Arac_Zinciri_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week01_computers_programs_and_the_c_toolchain)

---

### Hafta 2: Tarihçe, Standartlar ve Derleme Modeli

C, Unix ile birlikte doğmuş ve zaman içinde standartlarla biçimlenmiş bir dildir. Hafta BCPL ve B'den Unix'e uzanan kökenlerle, K&R C'den ANSI C'ye ve ISO standartlaşmasına geçişle başlar; C89, C99, C11, C17 ve C23'ün her birinin dile kattıkları özetlenir. Ardından önişleme, derleme, birleştirme ve bağlama evreleri ele alınır, bir standart seçmek ve `-std=`, `-Wall`, `-Wextra`, `-g` gibi bayrakları kullanmak gösterilir. Çözümlü örnekte tek bir kaynak dosya `-std=c89` ve `-std=c23` altında derlenir; önişlenmiş, birleştirilmiş ve bağlanmış çıktı her aşamada incelenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_02_Tarihce_Standartlar_ve_Derleme.html) · [📖 Ders notu](/files/c/Hafta_02_Tarihce_Standartlar_ve_Derleme.html) · [📝 Sorular](/files/c/sunumlar/Hafta_02_Tarihce_Standartlar_ve_Derleme_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week02_history_standards_and_the_compilation_model)

---

### Hafta 3: Program Yapısı, Üslup ve Temel Çıktı

Doğru çalışan bir program, başkalarının da okuyabileceği biçimde yazılmalıdır. Bu hafta `main` fonksiyonu, dönüş değeri, `EXIT_SUCCESS` ve `EXIT_FAILURE` ile `#include` yönergesi ve standart kütüphane tanıtılır. Deyimler, bloklar, noktalı virgüller ve küme parantezlerinin yanında açıklamalar, girinti, adlandırma ve biçimlendirmenin okunabilirliğe etkisi ele alınır; `printf` ile ilk çıktılar üretilir. Klasörler, dosyalar, Git depoları, commit'ler ve `.gitignore` ile temel bir iş akışı da kurulur. Çözümlü örnekte kötü biçimlendirilmiş bir program okunabilir hâle getirilir ve anlamlı bir ilk commit ile sürüm denetimi altına alınır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_03_Program_Yapisi_ve_Uslup.html) · [📖 Ders notu](/files/c/Hafta_03_Program_Yapisi_ve_Uslup.html) · [📝 Sorular](/files/c/sunumlar/Hafta_03_Program_Yapisi_ve_Uslup_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week03_program_structure_style_and_basic_output)

---

### Hafta 4: Verinin Gösterimi

Bellekteki her değer sonunda bir bit dizisidir ve C bu gösterime çok yakın çalışır. Hafta ikili, sekizli ve onaltılı sayı sistemleriyle, bit, bayt ve sözcük kavramlarıyla başlar. Ardından işaretli tamsayıların ikiye tümleyen gösterimi ve kayan noktalı sayıların IEEE 754 gösterimi ele alınır; karakter kodlaması ASCII tablosu üzerinden açıklanır. Çözümlü örnekte bir tamsayıyı ikili, sekizli ve onaltılı olarak yazdıran bir program yazılır; aynı program bir `float` değerinin ham baytlarını dökerek işaretini, üssünü ve mantisini gösterir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_04_Verinin_Gosterimi.html) · [📖 Ders notu](/files/c/Hafta_04_Verinin_Gosterimi.html) · [📝 Sorular](/files/c/sunumlar/Hafta_04_Verinin_Gosterimi_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week04_data_representation)

---

### Hafta 5: Değişkenler, Türler ve Sabitler

C'de her değişkenin bir türü vardır ve tür, değerin ne kadar yer kaplayacağını ve hangi aralıkta olabileceğini belirler. Bu hafta tanımlayıcılar, bildirimler ve ilk değer verme ile `int`, `char`, `float`, `double`, `_Bool` ve `<stdbool.h>` tanıtılır. `short`, `long`, `signed` ve `unsigned` tür değiştiricileri, `sizeof`, `size_t`, `<limits.h>` ve `<float.h>` ile birlikte işlenir; sabit değerler, kaçış dizileri, `const` ve `#define` de ele alınır. Çözümlü örnekteki program, çalıştığı makinedeki her temel türün boyutunu ve değer aralığını bildirir ve bunları standardın verdiği en düşük güvencelerle karşılaştırır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_05_Degiskenler_Turler_ve_Sabitler.html) · [📖 Ders notu](/files/c/Hafta_05_Degiskenler_Turler_ve_Sabitler.html) · [📝 Sorular](/files/c/sunumlar/Hafta_05_Degiskenler_Turler_ve_Sabitler_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week05_variables_types_and_constants)

---

### Hafta 6: İşleçler ve İfadeler

Programdaki hesaplamaların çoğu, işleçlerle kurulan ifadelerden oluşur. Hafta aritmetik, ilişkisel ve mantıksal işleçlerle başlar; atama ve bileşik atama, artırma ve azaltma ile virgül işleci ele alınır. Ardından öncelik, birleşme yönü ve parantez kullanımı işlenir; değerlendirme sırası, dizilim noktaları ve yan etkiler açıklanır. Çözümlü örnekte bir dizi ifadenin değeri önce kâğıt üzerinde kestirilir, sonra programla sınanır; bunlardan birinin değerlendirme sırası standart tarafından belirlenmediği için sonucu güvenilir değildir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_06_Islecler_ve_Ifadeler.html) · [📖 Ders notu](/files/c/Hafta_06_Islecler_ve_Ifadeler.html) · [📝 Sorular](/files/c/sunumlar/Hafta_06_Islecler_ve_Ifadeler_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week06_operators_and_expressions)

---

### Hafta 7: Tür Dönüşümleri

C, farklı türleri aynı ifadede karıştırdığınızda çoğu zaman sessizce dönüşüm yapar. Bu hafta örtük dönüşüm, tamsayı yükseltmesi ve olağan aritmetik dönüşümler açıklanır; tür dönüştürme işleciyle açık dönüşüm gösterilir. İşaretli ve işaretsiz türleri karıştırmanın tehlikeleri, tamsayı taşması, kesilme ve kayan noktalı duyarlık ele alınır. Kayan noktalı karşılaştırma, birikmiş hata ve `NaN` ile sonsuz gibi özel değerler de işlenir. Çözümlü örnekteki programda işaretli ile işaretsiz bir karşılaştırma döngüyü sonsuza dek döndürür, ondalık kesirlerin toplamı da eşitlik sınamasından geçemez; iki hatanın nedeni bulunur ve giderilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_07_Tur_Donusumleri.html) · [📖 Ders notu](/files/c/Hafta_07_Tur_Donusumleri.html) · [📝 Sorular](/files/c/sunumlar/Hafta_07_Tur_Donusumleri_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week07_type_conversions)

---

### Hafta 8: Biçimli Girdi ve Çıktı

Kullanıcıyla konuşan her program, girdinin hatalı gelebileceğini hesaba katmalıdır. Hafta `printf` biçim belirteçleri, genişlik, duyarlık ve bayraklarla başlar; ardından `scanf` ile kullanıcı girdisi okunur. Girdi tamponu sorunları ve hatadan toparlanma yolları açıklanır, `getchar` ve `putchar` ile karakter karakter girdi ve çıktı gösterilir. Kullanıcı girdisini doğrulamak ve girdi hatalarını açıkça bildirmek de işlenir. Çözümlü örnek, sayı okuyan, hatalı biçimli girdiyi reddeden, girdi tamponunu temizleyen ve bozuk veride asla sonsuz döngüye girmeyen etkileşimli bir istemdir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_08_Bicimli_Girdi_ve_Cikti.html) · [📖 Ders notu](/files/c/Hafta_08_Bicimli_Girdi_ve_Cikti.html) · [📝 Sorular](/files/c/sunumlar/Hafta_08_Bicimli_Girdi_ve_Cikti_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week08_formatted_input_and_output)

---

### Hafta 9: Koşul Deyimleri

Programın farklı durumlarda farklı davranması koşul deyimleriyle sağlanır. Bu hafta `if`, `else if` ve `else` ile iç içe ve zincirleme koşullar ele alınır; koşul (üçlü) işleci tanıtılır. `switch`, `case` ve `default` yapısı ile aşağı düşme davranışı açıklanır. Kısa devre değerlendirmesi ve koşullarda sık yapılan mantık hataları da işlenir. Çözümlü örnekte bir sınıflandırıcı iki kez yazılır, bir kez `if`/`else if` zinciriyle, bir kez de `switch` ile; her yaklaşımın artıları ve eksileri açıkça karşılaştırılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_09_Kosul_Deyimleri.html) · [📖 Ders notu](/files/c/Hafta_09_Kosul_Deyimleri.html) · [📝 Sorular](/files/c/sunumlar/Hafta_09_Kosul_Deyimleri_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week09_conditional_statements)

---

### Hafta 10: Döngüler ve Akış Denetimi

Tekrar, programların gücünün büyük bölümünü oluşturur; ama her döngünün doğru yerde durması gerekir. Hafta `for`, `while` ve `do-while` döngüleriyle başlar; döngü sayaçları, değişmezler ve sonlanma koşulları açıklanır. Ardından iç içe döngüler ile `break`, `continue` ve `goto` ele alınır. Sonsuz döngüler ve bir eksik ya da bir fazla hataları, en sık rastlanan döngü hataları olarak işlenir. Çözümlü örnekte bir asal eleği ve biçimlendirilmiş bir çarpım tablosu yazılır; her birinin döngü değişmezi açıkça belirtilir ve bütün sınır durumları sınanır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_10_Donguler_ve_Akis_Denetimi.html) · [📖 Ders notu](/files/c/Hafta_10_Donguler_ve_Akis_Denetimi.html) · [📝 Sorular](/files/c/sunumlar/Hafta_10_Donguler_ve_Akis_Denetimi_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week10_loops_and_flow_control)

---

### Hafta 11: Fonksiyonlar

Büyük bir problemi küçük ve adlandırılmış parçalara bölmek, programı anlaşılır kılmanın temel yoludur. Bu hafta fonksiyonların bildirimi, tanımı ve çağrısı ile parametreler, dönüş değerleri ve `void` anlatılır. Fonksiyon prototiplerinin nereye yazılacağı, değerle aktarma anlamı ve çağrı yığını açıklanır. Başarı ve başarısızlık davranışı belli, küçük ve tek amaçlı fonksiyonlar tasarlamak da işlenir. Çözümlü örnekte tek parça bir program adlandırılmış fonksiyonlara bölünür; sonunda çalışmayan bir yer değiştirme fonksiyonu yazılır ve bunun neden henüz çalışamayacağına ilk kez bakılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_11_Fonksiyonlar.html) · [📖 Ders notu](/files/c/Hafta_11_Fonksiyonlar.html) · [📝 Sorular](/files/c/sunumlar/Hafta_11_Fonksiyonlar_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week11_functions)

---

### Hafta 12: Tek ve Çok Boyutlu Diziler

Aynı türden çok sayıda değeri bir arada tutmanın en temel yolu dizilerdir. Hafta dizileri bildirmek, ilk değer vermek ve dolaşmakla başlar; `size_t` ile indeksleme ve dizi sınırlarına uyma vurgulanır. Sınır dışı erişimin sonuçları açıklanır, iki boyutlu diziler ve satır öncelikli bellek düzeni ele alınır. Toplam, en küçük ve en büyük, ters çevirme ve doğrusal arama gibi yaygın dizi algoritmaları da işlenir. Çözümlü örnekte açık sınır denetimli bir matris devriği yazılır ve sınır dışı bir yazmanın bellekte tam olarak neyi bozduğu gösterilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_12_Diziler.html) · [📖 Ders notu](/files/c/Hafta_12_Diziler.html) · [📝 Sorular](/files/c/sunumlar/Hafta_12_Diziler_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week12_one_and_multi_dimensional_arrays)

---

### Hafta 13: İşaretçilere Giriş

İşaretçiler, C'nin belleğe doğrudan erişmesini sağlayan ve dili diğerlerinden ayıran özelliktir. Bu hafta bellek adresleri ve adres alma işleciyle başlar; işaretçi bildirimi, ilk değer verme ve işaretçinin gösterdiği içeriğe erişim açıklanır. `NULL`, ilk değer verilmemiş ve başıboş işaretçiler, işaretçi türleri, `void *` ve tür güvenliği ele alınır. Diziden işaretçiye dönüşüm, dizilerin fonksiyonlara aktarılması ve `sizeof`'un fonksiyon içinde neden değiştiği de işlenir. Çözümlü örnekte 11. haftadaki başarısız yer değiştirme fonksiyonu çalışır hâle getirilir; bir parametre üzerinde `sizeof` kullanmaktan doğan dizi uzunluğu hatası da bulunup açıklanır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_13_Isaretcilere_Giris.html) · [📖 Ders notu](/files/c/Hafta_13_Isaretcilere_Giris.html) · [📝 Sorular](/files/c/sunumlar/Hafta_13_Isaretcilere_Giris_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week13_introduction_to_pointers)

---

### Hafta 14: Dizgiler ve Karakter İşleme

C'de dizgi ayrı bir tür değil, boş sonlandırıcıyla biten bir karakter dizisidir. Hafta karakter dizileri ve dizgi sabitleriyle başlar; `fgets` ve `puts` ile dizgi okuma ve yazdırma gösterilir, `gets` işlevinin neden asla kullanılmaması gerektiği açıklanır. Ardından `<string.h>` içindeki `strlen`, `strcpy`, `strncpy`, `strcmp`, `strcat`, `strchr`, `strstr`, `strtok` ile `memcpy`, `memmove`, `memset`, `memcmp` blok bellek işlemleri ele alınır; `<ctype.h>` sınıflandırması, tampon boyutları, kesilme ve `snprintf` ile güvenli dizgi oluşturma işlenir. Çözümlü örnekte elle yazılan küçük bir dizgi araç takımı kütüphane sürümleriyle değiştirilir ve dizgi sabitine yazmanın yol açtığı çökme gösterilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_14_Dizgiler_ve_Karakterler.html) · [📖 Ders notu](/files/c/Hafta_14_Dizgiler_ve_Karakterler.html) · [📝 Sorular](/files/c/sunumlar/Hafta_14_Dizgiler_ve_Karakterler_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week14_strings_and_character_handling)

---

## Orta (Hafta 15-28)

### Hafta 15: İşaretçi Aritmetiği ve Diziler

C'de bir dizinin adı çoğu yerde ilk öğesinin adresine dönüşür; bu yüzden diziler ve işaretçiler birlikte öğrenilir. Bu hafta işaretçileri artırma, azaltma ve karşılaştırma işlemleri, iki işaretçinin farkı ve bu farkın türü olan `ptrdiff_t` ele alınır. Dizileri ve dizgileri işaretçilerle dolaşmak, işaretçiyi gösteren işaretçiler ve işaretçi dizileri de konular arasındadır. İşaretçi tabanlı ve indeks tabanlı kalıplar yan yana konur. Çözümlü örnekte indeksle yazılmış bir dizi dolaşımı işaretçiyle yürümeye çevrilir ve iki sürüm hem okunabilirlik hem de üretilen kod bakımından karşılaştırılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_15_Isaretci_Aritmetigi_ve_Diziler.html) · [📖 Ders notu](/files/c/Hafta_15_Isaretci_Aritmetigi_ve_Diziler.html) · [📝 Sorular](/files/c/sunumlar/Hafta_15_Isaretci_Aritmetigi_ve_Diziler_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week15_pointer_arithmetic_and_arrays)

---

### Hafta 16: Fonksiyon Parametresi Olarak İşaretçiler

C argümanları değerle aktarır; çağıranın değişkenini değiştirmenin tek yolu ona bir işaretçi vermektir. Bu hafta başvuruyla aktarmanın işaretçilerle taklit edilmesi ve çıktı parametreleri incelenir. `const` işaretçiler ile `const` nesneye işaretçiler ayrılır, `const` doğruluğu bir disiplin olarak ele alınır. İşaretçileri sarkan dönüşlere düşmeden döndürmek, dizgileri ve çok boyutlu dizileri aktarmak da işlenir; karmaşık bildirimler sağ-sol kuralı ve `cdecl` aracıyla okunur. Çözümlü örnekte durum kodu döndürüp sonucunu çıktı parametresine yazan bir ayrıştırma fonksiyonu yazılır ve zor bildirimler her seferinde bir niteleyici çözülerek okunur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_16_Parametre_Olarak_Isaretciler.html) · [📖 Ders notu](/files/c/Hafta_16_Parametre_Olarak_Isaretciler.html) · [📝 Sorular](/files/c/sunumlar/Hafta_16_Parametre_Olarak_Isaretciler_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week16_pointers_as_function_parameters)

---

### Hafta 17: Kapsam, Yaşam Süresi ve Program Bellek Düzeni

Bir adın nerede görüldüğü ile nesnesinin ne kadar yaşadığı ayrı sorulardır. Bu hafta blok, dosya ve fonksiyon kapsamı ile otomatik ve statik depolama süresi ayrılır; yerel, genel ve `static` yerel değişkenler bu iki kavramla açıklanır. Ardından çalışan bir programın metin, rodata, veri, bss, yığın ve heap bölgeleri ile çağrı yığınındaki çerçeveler, parametreler ve dönüş adresleri ele alınır. Gölgeleme, ad çakışmaları ve genel durumun bedeli de tartışılır. Çözümlü örnekteki program bir yerel ve bir `static` değişkenin, bir genel değişkenin, bir dizgi sabitinin ve bir heap bloğunun adresini yazdırarak sürecin bellek haritasını tek çalıştırmada gösterir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_17_Kapsam_ve_Bellek_Duzeni.html) · [📖 Ders notu](/files/c/Hafta_17_Kapsam_ve_Bellek_Duzeni.html) · [📝 Sorular](/files/c/sunumlar/Hafta_17_Kapsam_ve_Bellek_Duzeni_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week17_scope_lifetime_and_program_memory_layout)

---

### Hafta 18: Özyineleme

Özyineleme, bir problemi aynı problemin daha küçük bir örneğine indirerek çözmektir. Her özyinelemeli fonksiyon bir temel durum ile bir özyinelemeli durumdan oluşur; bu hafta bu iki parça ve her çağrıda çağrı yığınında açılan çerçeveler incelenir. Faktöriyel, Fibonacci, Hanoi Kuleleri ve ikili arama klasik örnekler olarak çalışılır. Özyineleme derinliği, yığın taşması ve kuyruk çağrıları ele alınır; özyinelemeli ve yinelemeli çözümler karşılaştırılır. Çözümlü örnekte Hanoi Kuleleri ve özyinelemeli ikili arama bir hata ayıklayıcıda adım adım izlenir ve 17. haftada görülen yığın çerçevelerinin nasıl büyüyüp çözüldüğü gözlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_18_Ozyineleme.html) · [📖 Ders notu](/files/c/Hafta_18_Ozyineleme.html) · [📝 Sorular](/files/c/sunumlar/Hafta_18_Ozyineleme_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week18_recursion)

---

### Hafta 19: Dinamik Bellek Ayırma

Boyutu derleme sırasında bilinmeyen veriler için program belleği çalışırken istemek zorundadır. Bu hafta heap ile yığın karşılaştırılır ve `malloc`, `calloc`, `realloc` ve `free` fonksiyonları tanıtılır. Ayırma başarısızlıklarını denetlemek, büyüyebilen diziler ve dinamik ayrılmış iki boyutlu diziler ele alınır. Hangi kodun hangi bloğu serbest bırakacağını belirleyen sahiplik, yaşam süresi, ayırma sözleşmeleri ve `init`/`destroy` çiftleri de işlenir. Çözümlü örnekte kapasitesini `realloc` ile ikiye katlayan ve sonunda temiz biçimde serbest bırakılan büyüyebilen bir dizi yazılır; dersin geri kalanında sürekli dönülen veri yapısı budur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_19_Dinamik_Bellek_Ayirma.html) · [📖 Ders notu](/files/c/Hafta_19_Dinamik_Bellek_Ayirma.html) · [📝 Sorular](/files/c/sunumlar/Hafta_19_Dinamik_Bellek_Ayirma_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week19_dynamic_memory_allocation)

---

### Hafta 20: Bellek Hataları ve Tanılanması

Elle bellek yönetimi, derleyicinin çoğu zaman yakalayamadığı bir hata sınıfını beraberinde getirir. Bu hafta bu hataların başlıcaları sırayla incelenir: bellek sızıntıları, sarkan işaretçiler ve serbest bıraktıktan sonra kullanma, çift serbest bırakma ve geçersiz serbest bırakma, tampon taşmaları ve sınır dışı erişim. Her birinin belirtisi ve nedeni gösterildikten sonra bu hataların sanitizerler ve Valgrind ile nasıl saptandığı anlatılır. Çözümlü örnekte 19. haftanın dizisine bir sızıntı, bir serbest bıraktıktan sonra kullanma ve bir baytlık bir taşma eklenir; her hata farklı bir araçla bulunup düzeltilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_20_Bellek_Hatalari.html) · [📖 Ders notu](/files/c/Hafta_20_Bellek_Hatalari.html) · [📝 Sorular](/files/c/sunumlar/Hafta_20_Bellek_Hatalari_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week20_memory_errors_and_their_diagnosis)

---

### Hafta 21: Yapılar

Birbirine ait verileri tek bir ad altında toplamak, programları hem okunur hem de düzenli kılar. Bu hafta yapıların bildirimi, ilk değer verme ve atamalı ilk değer vericiler ile `.` ve `->` işleçleriyle üyeye erişim anlatılır. İç içe yapılar ve yapı dizileri, yapıların parametre ve dönüş değeri olarak kullanılması ele alınır. Yapıya işaretçiler ve bağlı listelerin temeli olan kendine gönderme yapan türler de işlenir. Çözümlü örnekte bir kayıt türü bir kayıt dizisinde tutulur, hem değerle hem işaretçiyle aktarılır ve her yolun kopyalama bedeli ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_21_Yapilar.html) · [📖 Ders notu](/files/c/Hafta_21_Yapilar.html) · [📝 Sorular](/files/c/sunumlar/Hafta_21_Yapilar_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week21_structures)

---

### Hafta 22: Birleşimler, Numaralandırmalar ve Tür Takma Adları

Yapılar dışında C, veriyi adlandırmak ve aynı belleği farklı biçimlerde kullanmak için birkaç araç daha sunar. Bu hafta numaralandırılmış türler ve altta yatan gösterimleri, `typedef` ile tür takma adları anlatılır. Birleşimler, ortak depolama ve hangi üyenin geçerli olduğunu bir etiketle izleyen etiketli birleşimler ele alınır. Yapı dolgusu ve `offsetof` ile üyelerin bellekteki yerleşimi incelenir; son olarak yapı, birleşim ve numaralandırma arasında nasıl seçim yapılacağı tartışılır. Çözümlü örnekte tamsayı, double ya da dizgi tutabilen etiketli bir birleşim yazılır ve yapı üyelerinin sırasını değiştirmenin `sizeof` değerini nasıl etkilediği gösterilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_22_Birlesimler_ve_Numaralandirmalar.html) · [📖 Ders notu](/files/c/Hafta_22_Birlesimler_ve_Numaralandirmalar.html) · [📝 Sorular](/files/c/sunumlar/Hafta_22_Birlesimler_ve_Numaralandirmalar_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week22_unions_enumerations_and_type_aliases)

---

### Hafta 23: Program Argümanları ve Girdi

Komut satırından çalışan bir program, kullanıcıdan gelen her değeri dışarıdan gelen ve güvenilmeyen veri olarak ele almalıdır. Bu hafta `argc` ve `argv` ile program argümanları ve `atoi`, `strtol`, `strtod` fonksiyonlarıyla dizgiden sayıya dönüşüm anlatılır; `endptr` argümanının neden önemli olduğu gösterilir. Argümanları doğrulamak ve hatalı biçimli girdiyi reddetmek, girdiyi argümanlardan ya da `stdin`'den almak ele alınır. Kabuk boru hattında başka programlarla iyi bir arada çalışan programlar yazmak da konular arasındadır. Çözümlü örnek, parametrelerini argüman olarak alan, hepsini doğrulayan ve verisini standart girdiden okuyan bir sayısal süzgeçtir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_23_Program_Argumanlari_ve_Girdi.html) · [📖 Ders notu](/files/c/Hafta_23_Program_Argumanlari_ve_Girdi.html) · [📝 Sorular](/files/c/sunumlar/Hafta_23_Program_Argumanlari_ve_Girdi_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week23_program_arguments_and_input)

---

### Hafta 24: Standart Kütüphanenin Araç Kutusu

Standart kütüphane küçüktür ama her C programcısının bilmesi gereken araçları içerir. Bu hafta `<math.h>` başlığındaki sayısal fonksiyonlar, `-lm` ile bağlama ve kayan noktalı tuzaklar ele alınır. `<time.h>` ile `time_t`, `struct tm`, zamanı biçimlendirme ve geçen süreyi ölçme anlatılır; `rand` ve `srand` ile sözde rastgele sayılar ve bunların sınırlılıkları incelenir. Standart kütüphanenin neyi sağlayıp neyi sağlamadığı, üçüncü taraf kütüphaneye ne zaman başvurulacağı ve kılavuz sayfaları, kütüphane belgeleri ile standardın kendi metninin nasıl okunacağı da işlenir. Çözümlü örnekteki program rastgele bir veri kümesi üretir, üzerinde istatistik hesaplar ve hesabın ne kadar sürdüğünü bildirir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_24_Standart_Kutuphane.html) · [📖 Ders notu](/files/c/Hafta_24_Standart_Kutuphane.html) · [📝 Sorular](/files/c/sunumlar/Hafta_24_Standart_Kutuphane_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week24_the_standard_library_toolbox)

---

### Hafta 25: Bit Düzeyinde İşlemler

Donanıma yakın programlarda veri çoğu zaman tek tek bitler düzeyinde işlenir. Bu hafta bit düzeyinde VE, VEYA, ÖZELVEYA ve DEĞİL işlemleri ile sola ve sağa kaydırmalar anlatılır; aritmetik ve mantıksal kaydırma arasındaki fark gösterilir. Bit maskeleriyle bayrakları kurmak, silmek, tersine çevirmek ve sınamak ele alınır. Bit alanları ve taşınabilirlik sınırlılıkları incelendikten sonra izinler, paketleme ve sağlama toplamları gibi uygulamadaki kullanımlara geçilir. Çözümlü örnekte bir izin bayrağı sistemi ve bir bit sayma (popcount) yordamı yazılır; yordamın birkaç gerçekleştirimi açıklık ve hız bakımından karşılaştırılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_25_Bit_Duzeyinde_Islemler.html) · [📖 Ders notu](/files/c/Hafta_25_Bit_Duzeyinde_Islemler.html) · [📝 Sorular](/files/c/sunumlar/Hafta_25_Bit_Duzeyinde_Islemler_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week25_bit_level_operations)

---

### Hafta 26: Dosyalar ve Akışlar

Program bittikten sonra da kalması gereken veriler dosyalara yazılır; C dosyalara akışlar üzerinden erişir. Bu hafta `FILE` türü, `fopen` kipleri ve `fclose` ile başlanır; metin ve ikili erişim `fprintf`, `fscanf`, `fgets`, `fputs` ile ayrılır. İkili kayıtlar için `fread` ve `fwrite`, konumlandırma için `fseek`, `ftell`, `rewind`, `fgetpos` ve `fsetpos` anlatılır. Akış durumu ve tamponlama `feof`, `ferror`, `clearerr`, `fflush` ve `setvbuf` ile; standart akışlar, yönlendirme, geçici dosyalar ve taşınabilirlik tuzakları ile birlikte incelenir. Çözümlü örnekte bir program sınırlayıcılı bir metin dosyasını satır satır okur, ikincisi aynı veriyi sabit boyutlu ikili kayıtlar olarak saklayıp herhangi birine doğrudan atlar.

[🖼️ Sunum](/files/c/sunumlar/Hafta_26_Dosyalar_ve_Akislar.html) · [📖 Ders notu](/files/c/Hafta_26_Dosyalar_ve_Akislar.html) · [📝 Sorular](/files/c/sunumlar/Hafta_26_Dosyalar_ve_Akislar_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week26_files_and_streams)

---

### Hafta 27: Hata Yönetimi Stratejileri

Sağlam bir program, işlerin ters gittiği durumlar için de önceden tasarlanmış bir yol izler. Bu hafta derleme zamanı, bağlama zamanı ve çalışma zamanı hataları ayrılır ve fonksiyon dönüş değerlerinin tutarlı biçimde denetlenmesi ele alınır. `errno`, `perror` ve `strerror` ile hata bildirmek, `assert` ve `_Static_assert` ile savlar anlatılır. `goto` kalıbıyla kaynak temizliği, hata bildirim gelenekleri ve API düzeyinde hata sözleşmeleri de işlenir. Çözümlü örnekte 26. haftadaki dosya okuyucu tek bir hata sözleşmesi ve tek bir temizlik yolu etrafında yeniden yazılır; böylece hiçbir hata yolunda bir tanıtıcı sızdırmaz.

[🖼️ Sunum](/files/c/sunumlar/Hafta_27_Hata_Yonetimi.html) · [📖 Ders notu](/files/c/Hafta_27_Hata_Yonetimi.html) · [📝 Sorular](/files/c/sunumlar/Hafta_27_Hata_Yonetimi_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week27_error_handling_strategies)

---

### Hafta 28: Önişlemci ve Modüler Programlama

Programlar büyüdükçe kaynağı derlemeden önce düzenleyen önişlemciye ve kodu ayrı dosyalara bölmeye ihtiyaç duyulur. Bu hafta nesne benzeri ve fonksiyon benzeri makrolar, parantezleme ve çift değerlendirme, `#` ile dizgiye çevirme, `##` ile belirteç yapıştırma, koşullu derleme ve önceden tanımlı makrolar anlatılır. Ardından bildirimler tanımlardan ayrılır; başlık ve kaynak dosyaları, include korumaları, `#pragma once`, `extern`, bağlantı türü ve çoklu tanım hataları ele alınır. `static` ve opak işaretçilerle bilgi gizleme, proje düzeni, genel ve özel başlıklar, API belgeleme ve sahiplik açıklamaları da işlenir. Çözümlü örnekte 19. haftanın büyüyebilen dizisi; genel bir başlığı, gizli bir gerçekleştirimi ve önişlemcinin tümüyle kapatabildiği hata ayıklama günlüğü olan yeniden kullanılabilir bir modüle dönüştürülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_28_Onislemci_ve_Moduler_Programlama.html) · [📖 Ders notu](/files/c/Hafta_28_Onislemci_ve_Moduler_Programlama.html) · [📝 Sorular](/files/c/sunumlar/Hafta_28_Onislemci_ve_Moduler_Programlama_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week28_the_preprocessor_and_modular_programming)

---

## İleri (Hafta 29-42)

### Hafta 29: Program ve Kütüphane Derlemek

Birden çok dosyadan oluşan bir C programı, ancak derleme ve bağlama adımları düzenli biçimde kurulduğunda yönetilebilir. Bu hafta birden çok çeviri birimini derleyip bağlamakla başlanır, ardından bir Makefile yazılır, bakımı yapılır ve aynı proje CMake ile yapılandırılır. `ar` ile statik kütüphaneler, paylaşımlı ve dinamik kütüphanelerle karşılaştırılır; hata ayıklama, yayın ve sanitizer derlemeleri, test hedefleri ve uyarı profilleri tanıtılır. Bağlama sırası ve simge çözümlemesi `nm` ile `objdump` kullanılarak incelenir. Çözümlü örnekte 28. haftanın modülü hem statik hem paylaşımlı kütüphane olarak, önce bir Makefile, sonra eşdeğer bir CMake yapılandırmasıyla derlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_29_Program_ve_Kutuphane_Derleme.html) · [📖 Ders notu](/files/c/Hafta_29_Program_ve_Kutuphane_Derleme.html) · [📝 Sorular](/files/c/sunumlar/Hafta_29_Program_ve_Kutuphane_Derleme_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week29_building_programs_and_libraries)

---

### Hafta 30: Fonksiyon İşaretçileri, Geri Çağırma ve Genel Programlama

C'de fonksiyonlar da bir adrese sahiptir ve bu adres bir değişkende saklanıp başka bir fonksiyona aktarılabilir. Bu hafta fonksiyon işaretçilerini bildirmek, atamak ve çağırmak, fonksiyonları argüman olarak aktarmak ve özel karşılaştırıcılarla `qsort` ile `bsearch` kullanmak ele alınır. Fonksiyon işaretçisi dizileri, dağıtım tabloları ve çok biçimli davranışı taklit etmek gösterilir; `void *` ile genel kapsayıcılar kurulur. `va_list`, `va_start`, `va_arg` ve `va_end` ile `printf` benzeri bir fonksiyon yazılır, `_Generic` ile türe dayalı seçim ve makro tabanlı genel veri yapıları işlenir. Çözümlü örnekte 19. haftanın dizisi `void *` ve bir karşılaştırma geri çağırmasıyla her eleman türünü tutacak biçimde genelleştirilir, sonra `qsort` ile sıralanır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_30_Fonksiyon_Isaretcileri.html) · [📖 Ders notu](/files/c/Hafta_30_Fonksiyon_Isaretcileri.html) · [📝 Sorular](/files/c/sunumlar/Hafta_30_Fonksiyon_Isaretcileri_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week30_function_pointers_callbacks_and_generic_programming)

---

### Hafta 31: Komut Satırı Arayüzleri ve Ortam

Komut satırından çalışan bir program, kullanıcıyla ve başka programlarla argümanlar, ortam değişkenleri ve çıkış durumu üzerinden konuşur. Bu hafta komut satırı seçenekleri önce elle, sonra `getopt` ile ayrıştırılır; programı `exit`, `_Exit` ve `atexit` ile sonlandırmanın farkları açıklanır. `getenv` ve `setenv` ile ortam değişkenleri okunup yazılır, yapılandırmanın argümanlar, dosyalar ve ortam değişkenleri yoluyla nasıl verileceği gösterilir. Betiklenebilir ve sınanabilir arayüz tasarımında çıkış durumu, `stdout` ile `stderr` ayrımı ve açık tanılar üzerinde durulur. Çözümlü örnek, kısa ve uzun seçenekleri, bir `--help` ekranı, dosya ve ortamdan katmanlanan yapılandırması ve bir kabuk betiğinin kullanabileceği çıkış kodları olan bir süzgeç aracıdır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_31_Komut_Satiri_ve_Ortam.html) · [📖 Ders notu](/files/c/Hafta_31_Komut_Satiri_ve_Ortam.html) · [📝 Sorular](/files/c/sunumlar/Hafta_31_Komut_Satiri_ve_Ortam_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week31_command_line_interfaces_and_the_environment)

---

### Hafta 32: Bağlı Veri Yapıları

Diziler bitişik bellek ister; bağlı yapılar ise her elemanı ayrı ayırıp işaretçilerle birbirine bağlar. Bu hafta kendine gönderme yapan yapılar ve düğüm ayırma ile başlanır, tek yönlü, çift yönlü ve dairesel bağlı listeler kurulur. Aynı düğümler üzerinde yığınlar ve kuyruklar gerçekleştirilir; ekleme, silme, dolaşma ve ters çevirme işlemleri yazılır. Liste işlemlerinin maliyeti tartışılır ve bir listenin diziyi hangi durumlarda geçtiği gösterilir. Çözümlü örnekte tek bir düğüm türü üzerine çift yönlü bir liste ve bir kuyruk kurulur, ortaya ekleme için 19. haftanın dizisiyle başarım karşılaştırması yapılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_32_Bagli_Veri_Yapilari.html) · [📖 Ders notu](/files/c/Hafta_32_Bagli_Veri_Yapilari.html) · [📝 Sorular](/files/c/sunumlar/Hafta_32_Bagli_Veri_Yapilari_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week32_linked_data_structures)

---

### Hafta 33: Ağaçlar, Hash Tabloları ve Soyut Veri Türleri

Büyük veri kümelerinde hızlı arama, verinin doğru bir yapıda tutulmasına bağlıdır. Bu hafta ikili ağaçlar ve ikili arama ağaçları, dolaşmalar ve özyinelemeli ağaç algoritmalarıyla birlikte işlenir. Özet fonksiyonları, çakışma çözümü ve hash tabloları anlatılır; zaman ve uzay karmaşıklığı büyük-O gösterimi ve uygulamadaki maliyet açısından değerlendirilir. Son kısımda opak bir tanıtıcı ve kararlı bir API sınırıyla soyut veri türü tasarlamak ele alınır. Çözümlü örnekte bir hash tablosu ve bir ikili arama ağacı aynı opak arayüzün ardına konur, veri kümesi büyüdükçe arama maliyetleri birbirine karşı ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_33_Agaclar_ve_Hash_Tablolari.html) · [📖 Ders notu](/files/c/Hafta_33_Agaclar_ve_Hash_Tablolari.html) · [📝 Sorular](/files/c/sunumlar/Hafta_33_Agaclar_ve_Hash_Tablolari_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week33_trees_hash_tables_and_abstract_data_types)

---

### Hafta 34: Başarım ve Bellek Düzeni

Bir programın hızını çoğu zaman işlem sayısından çok verinin bellekte nasıl dizildiği belirler. Bu hafta bellek hiyerarşisi, önbellek davranışı ve erişim yerelliği açıklanır; veri düzeninin ve yapı paketlemenin hıza etkisi incelenir. En iyileme düzeyleri ve derleyiciye ne zaman güvenilmesi gerektiği tartışılır, derleyicinin ürettiği assembly Compiler Explorer ve `objdump` ile okunur. `perf`, `gprof` ve `callgrind` ile profil çıkarılır ve ölçüm yapılır; açıklık ile hız arasındaki ödünleşimler değerlendirilir. Çözümlü örnekte önbelleğe düşman bir matris döngüsü yerellik gözetilerek yeniden yazılır, hız artışı ölçülür ve iki sürümün assembly'si yan yana okunur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_34_Basarim_ve_Bellek_Duzeni.html) · [📖 Ders notu](/files/c/Hafta_34_Basarim_ve_Bellek_Duzeni.html) · [📝 Sorular](/files/c/sunumlar/Hafta_34_Basarim_ve_Bellek_Duzeni_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week34_performance_and_memory_layout)

---

### Hafta 35: Hata Ayıklama, Test ve Analiz

Hataları erken ve sistemli biçimde yakalamak, C'de doğru program yazmanın ayrılmaz bir parçasıdır. Bu hafta ilk savunma hattı olarak derleyici uyarılarıyla başlanır, ardından GDB ile kesme noktaları, izleme noktaları ve geri izlemeler kullanılarak etkileşimli hata ayıklama yapılır. Statik çözümleme araçları tanıtılır; C'de birim testi yazmak ve kod kapsamını ölçmek gösterilir. Bir hatayı en küçük yeniden üretilebilir duruma indirgemek ve otomatik derlemeler, testler, uyarılar ve sanitizer çalıştırmalarıyla sürekli tümleştirme kavramları da işlenir. Çözümlü örnekte 33. haftanın soyut veri türü için bir test takımı yazılır; takım sanitizerler altında çalışır ve bir sürekli tümleştirme yapılandırmasında kapsam raporu üretir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_35_Hata_Ayiklama_ve_Test.html) · [📖 Ders notu](/files/c/Hafta_35_Hata_Ayiklama_ve_Test.html) · [📝 Sorular](/files/c/sunumlar/Hafta_35_Hata_Ayiklama_ve_Test_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week35_debugging_testing_and_analysis)

---

### Hafta 36: Tanımsız Davranış ve Güvenli Kodlama

C standardı bazı işlemlere hiçbir anlam vermez ve derleyiciler en iyileme yaparken bu boşluğu kullanır. Bu hafta tanımsız davranışın ne olduğu ve derleyicilerin onu nasıl kullandığı açıklanır; taşma, ilk değer verilmemiş okumalar ve geçersiz işaretçiler gibi yaygın kaynaklar incelenir. Sıkı takma ad kuralı, tür oyunları ve `restrict`'in rolü ile gerçekleştirime bağlı ve belirtilmemiş davranış ayrımı işlenir. Tampon taşmaları, biçim dizgisi açıkları ve tamsayı taşması zafiyetleri ele alınır, savunmacı uygulamalar ve güvenli kodlama kılavuzlarıyla tamamlanır. Çözümlü örnekte `-O0` ile doğru, `-O2` ile yanlış çalışan bir program bir sanitizerle tanılanır ve düzeltilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_36_Tanimsiz_Davranis_ve_Guvenli_Kodlama.html) · [📖 Ders notu](/files/c/Hafta_36_Tanimsiz_Davranis_ve_Guvenli_Kodlama.html) · [📝 Sorular](/files/c/sunumlar/Hafta_36_Tanimsiz_Davranis_ve_Guvenli_Kodlama_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week36_undefined_behavior_and_secure_coding)

---

### Hafta 37: Taşınabilirlik ve Makine Modeli

Bir makinede doğru çalışan C kodu, tür boyutları, bayt sırası ya da hizalama farklı olan başka bir makinede bozulabilir. Bu hafta tür boyutları ve `<stdint.h>` içindeki sabit genişlikli türler, bayt sıralaması ve bayt sırası dönüşümü işlenir. `_Alignas` ve `_Alignof` ile hizalama ve paketlenmiş veri gösterilir; platform, derleyici ve kütüphane farkları tartışılır. Karakter kodlaması konusunda geniş karakterler, `<wchar.h>` ve UTF-8 ele alınır. Son kısımda ikili dosya biçimleri, dolgu ve sürümlü kayıtlarla taşınabilir serileştirme anlatılır; çözümlü örnekte bir makinede yazılan ikili kayıt biçimi, ters bayt sıralı ve farklı hizalama kurallı bir makinede doğru okunur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_37_Tasinabilirlik.html) · [📖 Ders notu](/files/c/Hafta_37_Tasinabilirlik.html) · [📝 Sorular](/files/c/sunumlar/Hafta_37_Tasinabilirlik_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week37_portability_and_the_machine_model)

---

### Hafta 38: Tür Niteleyicileri, Satır İçi Fonksiyonlar ve Modern C

Tür niteleyicileri ve yeni dil olanakları, derleyiciye kod hakkında ek bilgi vererek hem anlamı hem üretilen kodu etkiler. Bu hafta `volatile`, `restrict` ve `register` niteleyicileri ile `inline` ve `static inline` fonksiyonlar işlenir. Bileşik sabitler, adsız yapılar ve birleşimler tanıtılır; değişken uzunluklu diziler ödünleşimleriyle birlikte değerlendirilir. `_Noreturn` ile `setjmp` ve `longjmp` kullanılan yerel olmayan sıçramalar da ele alınır. Çözümlü örnekte sık çalışan bir döngü `restrict` ile ve onsuz derlenir, aradaki fark doğrudan üretilen assembly'den okunur; ayrıca bir bileşik sabit olarak kurulmuş bir arama tablosu gösterilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_38_Tur_Niteleyicileri_ve_Modern_C.html) · [📖 Ders notu](/files/c/Hafta_38_Tur_Niteleyicileri_ve_Modern_C.html) · [📝 Sorular](/files/c/sunumlar/Hafta_38_Tur_Niteleyicileri_ve_Modern_C_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week38_type_qualifiers_inlining_and_modern_c)

---

### Hafta 39: Süreçler, Sinyaller ve Alt Düzey G/Ç

Standart kütüphanenin altında, işletim sisteminin dosyaları ve süreçleri yöneten sistem çağrıları bulunur. Bu hafta dosya tanımlayıcıları ve `open`, `read`, `write` ile `close` arayüzü işlenir, ardından `fork` ve `exec` ile süreç oluşturulur. Alt süreçleri beklemek, çıkış durumunu okumak ve `system` fonksiyonu açıklanır. Sinyaller, sinyal işleyicileri ve eşzamansız sinyal güvenliği ele alınır; borular ve yönlendirmeyle hafta tamamlanır. Çözümlü örnek, çatallanan, bir komutu çalıştıran, iki komutu bir boruyla bağlayan ve geride zombi süreç bırakmadan bir kesmeyi işleyen minik bir kabuktur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_39_Surecler_ve_Sinyaller.html) · [📖 Ders notu](/files/c/Hafta_39_Surecler_ve_Sinyaller.html) · [📝 Sorular](/files/c/sunumlar/Hafta_39_Surecler_ve_Sinyaller_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week39_processes_signals_and_low_level_i_o)

---

### Hafta 40: Soketlerle Ağ Programlama

Ağ programları soketleri bir dosya gibi okuyup yazar. Bu hafta istemci-sunucu modeli, TCP ile UDP'nin karşılaştırılması ve Berkeley soket API'si tanıtılır; adresler, portlar, `htons` ve `htonl` ile bayt sırası dönüşümü ve `getaddrinfo` ile ad çözümleme açıklanır. `socket`, `connect`, `send` ve `recv` ile bir TCP istemcisi, `bind`, `listen` ve `accept` ile her bağlantı için bir alt süreç çatallayan bir TCP sunucusu yazılır. İleti çerçeveleme, kısmi okuma ve yazmalar, zaman aşımları ve ağ hatalarının yönetimi de işlenir. Çözümlü örnekte satır tabanlı bir TCP sunucusu ve ona uygun bir istemci gerçek bir soket üzerinden konuşur, kısmi okuma ve yazmalar doğru biçimde ele alınır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_40_Ag_Programlama.html) · [📖 Ders notu](/files/c/Hafta_40_Ag_Programlama.html) · [📝 Sorular](/files/c/sunumlar/Hafta_40_Ag_Programlama_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week40_network_programming_with_sockets)

---

### Hafta 41: Eşzamanlılık ve C Bellek Modeli

Birden çok iş parçacığı aynı belleği paylaştığında, erişimlerin sırası açıkça düzenlenmezse sonuç öngörülemez hale gelir. Bu hafta C11 `<threads.h>` ve POSIX iş parçacıklarıyla iş parçacıkları oluşturulur; yarış koşulları, muteksler ve koşul değişkenleri işlenir. `_Thread_local` ile iş parçacığına özgü depolama, atomikler, `<stdatomic.h>` ve C bellek modeli açıklanır. Standart kütüphanede yeniden girişlilik ve iş parçacığı güvenliği `errno`, `strtok_r` ve `localtime_r` üzerinden gösterilir; kilitlenme, açlık ve eşzamanlı programlarda hata ayıklama da ele alınır. Çözümlü örnekte bir muteks ve bir koşul değişkeniyle korunan üretici-tüketici boru hattında gerçek bir veri yarışı önce bir iş parçacığı sanitizersiyle ortaya çıkarılır, sonra giderilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_41_Eszamanlilik.html) · [📖 Ders notu](/files/c/Hafta_41_Eszamanlilik.html) · [📝 Sorular](/files/c/sunumlar/Hafta_41_Eszamanlilik_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week41_concurrency_and_the_c_memory_model)

---

### Hafta 42: Usta İşi C Kodunu Okumak

İyi C yazmayı öğrenmenin bir yolu, deneyimli programcıların yazdığı kodu dikkatle okumaktır. Bu hafta C'nin neden böyle göründüğü dizi dönüşümü, boş sonlandırıcılı dizgiler ve bildirimin kullanımı taklit etmesi üzerinden açıklanır; tanımsız davranışın neden var olduğu ve standardın neyi bilerek gerçekleştirime bıraktığı tartışılır. Ardından sqlite, musl, lua, redis ve git gibi gerçek kod tabanları okunur. Tanıdık olmayan kodda ev üslubunu, hata geleneklerini ve sahiplik geleneklerini tanımak, ödünç almaya değer kalıpları çıkarmak ve alınmaması gerekenleri ayırt etmek üzerinde durulur. Çözümlü örnekte saygın bir açık kaynak C projesinden kendi içinde bütün bir modül baştan sona okunur ve belleğin sahiplik kuralları yalnızca koddan yeniden kurulur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_42_Usta_Isi_C_Kodu.html) · [📖 Ders notu](/files/c/Hafta_42_Usta_Isi_C_Kodu.html) · [📝 Sorular](/files/c/sunumlar/Hafta_42_Usta_Isi_C_Kodu_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week42_reading_excellent_c)

---

## Profesyonel (Hafta 43-56)

### Hafta 43: Var Olan Bir Kod Tabanında Çalışmak

Bir programcının işinin büyük bölümü, başkalarının yazdığı kodu anlamak ve değiştirmektir. Bu hafta tanıdık olmayan C kodunda `grep`, `ctags`, dil sunucuları ve çağrı çizgeleriyle yol bulmak işlenir. Yazmadan önce okuma alışkanlığı kazandırmak için giriş noktaları, veri akışı ve gizli değişmezler incelenir; kendi seçmediğiniz geleneklere, adlandırmaya ve hata yönetimi sözleşmelerine uymanın gereği vurgulanır. Ardından `git bisect` ile bir gerilemenin yeri bulunur ve en küçük, incelenebilir değişiklik ilkesi ele alınır. Çözümlü örnekte tanıdık olmayan bir açık kaynak C projesinde gerçek bir hata bulunup giderilir; değişiklik, düzeltmenin elverdiği kadar küçük tutulur.

[🖼️ Sunum](/files/c/sunumlar/Hafta_43_Var_Olan_Kod_Tabani.html) · [📖 Ders notu](/files/c/Hafta_43_Var_Olan_Kod_Tabani.html) · [📝 Sorular](/files/c/sunumlar/Hafta_43_Var_Olan_Kod_Tabani_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week43_working_in_an_existing_codebase)

---

### Hafta 44: Ortak Geliştirme ve Kod İncelemesi

Yazılım çoğunlukla ekiplerce geliştirilir ve kod, birleştirilmeden önce başkalarının gözünden geçer. Hafta dallanma, birleştirme, yeniden temellendirme ve çakışmaları çözmekle başlar; çekme istekleri ve inceleme iş akışıyla sürer. C kodunu bellek güvenliği, sahiplik ve tanımsız davranış açısından incelemek ayrıca ele alınır. Commit düzeni, değişiklik günlükleri ve anlamsal sürümleme ile hata raporları, yeniden üretme örnekleri ve gerileme testleri de işlenir. Çözümlü örnekte bir değişiklik gerileme testiyle birlikte çekme isteği olarak sunulur ve başkasının C yamasına bellek güvenliği denetim listesine göre bir inceleme yazılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_44_Ortak_Gelistirme_ve_Kod_Incelemesi.html) · [📖 Ders notu](/files/c/Hafta_44_Ortak_Gelistirme_ve_Kod_Incelemesi.html) · [📝 Sorular](/files/c/sunumlar/Hafta_44_Ortak_Gelistirme_ve_Kod_Incelemesi_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week44_collaborative_development_and_code_review)

---

### Hafta 45: C Kütüphanelerini Paketlemek ve Dağıtmak

Başkalarının kullanacağı bir kütüphane, kodun kendisi kadar arayüzünün kararlılığıyla da değerlendirilir. Bu hafta kararlı bir genel API ve sürümleme politikası tasarlamak, `soname` ve simge sürümleme ile ABI uyumluluğu işlenir. Kurulum düzenleri, `pkg-config` ve bir kütüphaneyi başka bir projeden kullanmak gösterilir; yayımlanan başlıklar için ad alanı, include'lar ve görünürlük açısından başlık temizliği ele alınır. Kullanımdan kaldırma, geçiş yolları ve geriye dönük uyumluluk haftayı tamamlar. Çözümlü örnekte 29. haftanın kütüphanesine sürüm numarası, `pkg-config` dosyası ve kurulum hedefi verilir, sonra yalnızca genel başlığı gören ayrı bir projeden kullanılır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_45_Kutuphane_Paketleme.html) · [📖 Ders notu](/files/c/Hafta_45_Kutuphane_Paketleme.html) · [📝 Sorular](/files/c/sunumlar/Hafta_45_Kutuphane_Paketleme_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week45_packaging_and_distributing_c_libraries)

---

### Hafta 46: ABI ve Başka Dillerle Birlikte Çalışma

C, pek çok dilin ortak buluşma noktasıdır; bunu mümkün kılan, platformun ABI'si denen ikili düzeydeki anlaşmadır. Hafta çağrı sözleşmeleri, yığın çerçeveleri ve platform ABI'siyle başlar. Ad bozma, `extern "C"` ve C ile C++'ı birlikte bağlamak işlendikten sonra bir C API'si Python'a `ctypes` ve CFFI ile, Rust'a ve Java'ya JNI ile açılır. Bir dil sınırı boyunca yapıları, geri çağırmaları ve bellek sahipliğini aktarmak ile satır içi assembly ve derleyici içkinleri de ele alınır. Çözümlü örnekte 45. haftanın kütüphanesi Python'dan ve C++'tan çağrılır; her ayırmanın sahipliği sınırda açıkça belirlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_46_ABI_ve_Diller_Arasi_Calisma.html) · [📖 Ders notu](/files/c/Hafta_46_ABI_ve_Diller_Arasi_Calisma.html) · [📝 Sorular](/files/c/sunumlar/Hafta_46_ABI_ve_Diller_Arasi_Calisma_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week46_abi_and_interfacing_with_other_languages)

---

### Hafta 47: Olay Güdümlü ve Ölçeklenebilir G/Ç

Binlerce bağlantıya aynı anda hizmet veren bir sunucu, her bağlantı için ayrı bir süreç ya da iş parçacığı açamaz. Bu hafta bloklayan ve bloklamayan dosya tanımlayıcıları karşılaştırılır, ardından `select`, `poll` ve `epoll` ya da `kqueue` ile çoğullama işlenir. Bir olay döngüsünün nasıl yapılandırılacağı, olay döngüsü içinde zamanlayıcılar ve `signalfd` ile kendi kendine boru hilesi kullanılarak sinyal işleme gösterilir. İş parçacığı havuzları ile olay döngüleri karşılaştırılır ve C10K sorunu tartışılır. Çözümlü örnekte 40. haftanın sunucusu tek iş parçacıklı bir olay döngüsü olarak yeniden yazılır ve çatallanan sürümle karşılaştırılarak ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_47_Olay_Gudumlu_GC.html) · [📖 Ders notu](/files/c/Hafta_47_Olay_Gudumlu_GC.html) · [📝 Sorular](/files/c/sunumlar/Hafta_47_Olay_Gudumlu_GC_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week47_event_driven_and_scalable_i_o)

---

### Hafta 48: Fuzzing ve Güvenlik Testi

Elle yazılan testler programcının aklına gelen durumları sınar; fuzzing ise aklına gelmeyenleri bulur. Hafta libFuzzer ve AFL++ ile kapsama güdümlü fuzzing'i tanıtır, bir fuzz hedefi yazmayı ve tohum derlemi oluşturmayı gösterir. Fuzzing'in sanitizerler ve savlarla birleştirilmesi, çökmeleri ayıklamak, girdileri küçültmek ve zafiyetleri bildirmek işlenir. Son olarak tehdit modelleme ve C kodunun güvenlik incelemesinin nasıl yürütüleceği ele alınır. Çözümlü örnekte 23. haftanın girdi ayrıştırıcısı için yazılan bir fuzz hedefi bir çökme üretene dek çalıştırılır; başarısız girdi küçültülür ve hata giderilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_48_Fuzzing_ve_Guvenlik_Testi.html) · [📖 Ders notu](/files/c/Hafta_48_Fuzzing_ve_Guvenlik_Testi.html) · [📝 Sorular](/files/c/sunumlar/Hafta_48_Fuzzing_ve_Guvenlik_Testi_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week48_fuzzing_and_security_testing)

---

### Hafta 49: Gömülü C ve Çapraz Derleme

Gömülü sistemlerde program, işletim sistemi olmayan küçük bir mikrodenetleyicide doğrudan çalışır. Bu hafta mikrodenetleyici mimarisi, yani flash, SRAM ve çevre birimleri tanıtılır. Çapraz derleyiciler, hedef üçlüleri ve `arm-none-eabi-gcc` ile araç zinciri kurulumu işlenir; serbest durumlu ve barındırılan ortamlar karşılaştırılarak tam bir standart kütüphane olmadan nasıl çalışılacağı gösterilir. Başlangıç kodu, sıfırlama vektörü ve `main`'e nasıl varıldığı açıklanır, çıplak metal bir imaj derlenip fiziksel donanım gerekmeden QEMU altında çalıştırılır. Çözümlü örnekte ARM Cortex-M için çapraz derlenen bir LED yakıp söndürme programı `qemu-system-arm` altında çalıştırılır ve sıfırlama vektöründen `main`'in ilk satırına kadar izlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_49_Gomulu_C_ve_Capraz_Derleme.html) · [📖 Ders notu](/files/c/Hafta_49_Gomulu_C_ve_Capraz_Derleme.html) · [📝 Sorular](/files/c/sunumlar/Hafta_49_Gomulu_C_ve_Capraz_Derleme_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week49_embedded_c_and_cross_compilation)

---

### Hafta 50: Belleğe Eşlemli G/Ç ve Donanım Yazmaçları

Bir mikrodenetleyicide donanımı yönetmek, belirli bellek adreslerine okuyup yazmak demektir. Hafta öykünülen makinenin bellek haritası ve çevre birimi yazmaç bloklarıyla başlar. Donanım yazmaçlarının neden `volatile` gerektirdiği ve bu niteleyici olmadan derleyicinin neler yapabileceği açıklanır. Bit maskeleri, bit alanları ve yazmaç tanım yapılarıyla yazmaç erişimi işlenir; basit GPIO, zamanlayıcı ve UART sürücüleri yazılır, bir veri sayfası ile bir başvuru kılavuzunun nasıl okunacağı gösterilir. Çözümlü örnekte öykünülen makinenin yazmaçlarına doğrudan yazılan bir UART sürücüsü geliştirilir ve `volatile` kaldırılır kaldırılmaz aynı sürücünün bozulduğu görülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_50_Donanim_Yazmaclari.html) · [📖 Ders notu](/files/c/Hafta_50_Donanim_Yazmaclari.html) · [📝 Sorular](/files/c/sunumlar/Hafta_50_Donanim_Yazmaclari_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week50_memory_mapped_i_o_and_hardware_registers)

---

### Hafta 51: Kesmeler ve Gerçek Zamanlı Davranış

Gömülü bir sistem dış olaylara zamanında yanıt vermek zorundadır ve bunun temel aracı kesmelerdir. Bu hafta kesme vektör tablosu ve kesme hizmet yordamları tanıtılır; öncelikler, iç içe geçme ve kesme gecikmesi işlenir. Bir kesme hizmet yordamı ile ana kod arasında veri paylaşırken `volatile`, atomikler ve kritik bölgelerin rolü açıklanır. Yoklama ile kesme karşılaştırılır, girdi sıçrama giderme gösterilir ve yanıt süresinin benzetim çevrimleriyle ölçülüp sınırlanması ele alınır. Çözümlü örnekte bir düğme işleyicisi önce yoklamayla, sonra kesmeyle gerçekleştirilir; her birinin yanıt gecikmesi benzetim çevrimleriyle ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_51_Kesmeler_ve_Gercek_Zaman.html) · [📖 Ders notu](/files/c/Hafta_51_Kesmeler_ve_Gercek_Zaman.html) · [📝 Sorular](/files/c/sunumlar/Hafta_51_Kesmeler_ve_Gercek_Zaman_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week51_interrupts_and_real_time_behavior)

---

### Hafta 52: Bağlayıcı Betikleri ve Ürün Yazılımında Bellek Düzeni

Ürün yazılımında kodun ve verinin bellekte nereye düşeceğine derleyici değil, bağlayıcı karar verir. Hafta `.text`, `.rodata`, `.data` ve `.bss` bölümleriyle başlar. Bağlayıcı betikleriyle kodu ve veriyi belirli bellek bölgelerine yerleştirmek, ardından `.data`'yı kopyalayan ve `.bss`'yi sıfırlayan başlangıç dizisi işlenir. Yığın ve heap yerleşimi ile yığın taşmasını saptamak ele alınır; bir imajın `size`, `objdump` ve harita dosyalarıyla nasıl inceleneceği gösterilir. Çözümlü örnekte bir ürün yazılımı imajı bölüm bölüm ayrıştırılır, harita dosyası okunur ve bir değişken bilerek farklı bir bellek bölgesine taşınır.

[🖼️ Sunum](/files/c/sunumlar/Hafta_52_Baglayici_Betikleri.html) · [📖 Ders notu](/files/c/Hafta_52_Baglayici_Betikleri.html) · [📝 Sorular](/files/c/sunumlar/Hafta_52_Baglayici_Betikleri_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week52_linker_scripts_and_firmware_memory_layout)

---

### Hafta 53: Kısıtlı Kaynaklarla Programlama

Birkaç kilobayt bellekle çalışan bir cihazda masaüstünde sıradan sayılan pek çok alışkanlık kullanılamaz. Bu hafta `malloc` olmadan programlamak için statik ayırma, bellek havuzları ve halka tamponlar işlenir. Sabit noktalı aritmetikle kayan noktadan kaçınmak, arama tabloları, kod boyutu ve `-Os` ile yer için en iyileme ele alınır. Güç yönetimi ve düşük güç kipleri ile bekçi zamanlayıcıları, voltaj düşüşü algılama ve hata işleyicileri de tanıtılır. Çözümlü örnekte hiç heap kullanmadan çalışan sabit boyutlu bir bellek havuzu ve sabit noktalı bir süzgeç yazılır; her tasarım seçiminin kod boyutu bedeli ölçülür.

[🖼️ Sunum](/files/c/sunumlar/Hafta_53_Kisitli_Kaynaklarla_Programlama.html) · [📖 Ders notu](/files/c/Hafta_53_Kisitli_Kaynaklarla_Programlama.html) · [📝 Sorular](/files/c/sunumlar/Hafta_53_Kisitli_Kaynaklarla_Programlama_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week53_constrained_resource_programming)

---

### Hafta 54: Gerçek Zamanlı İşletim Sistemleri

Bir cihazın aynı anda birkaç işi zamanında yürütmesi gerektiğinde programın yapısı önem kazanır. Hafta çıplak metal süper döngüyü bir gerçek zamanlı işletim sistemiyle (RTOS) karşılaştırarak başlar. Görevler, zamanlama ilkeleri ve öncelikler ile bir RTOS'ta kuyruklar, semaforlar ve muteksler işlenir. Öncelik terslenmesi ve ondan kaçınma yolları açıklanır; süper döngü, RTOS ve olay güdümlü tasarım arasında nasıl seçim yapılacağı tartışılır. Çözümlü örnekte aynı cihaz yazılımı önce süper döngü, sonra bir dizi FreeRTOS görevi olarak yazılır; ikisi de `qemu-system-arm` altında çalıştırılıp zamanlama davranışları karşılaştırılır. FreeRTOS çekirdeği depoya dahil değildir, notlarda anlatıldığı gibi ayrıca indirilir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_54_Gercek_Zamanli_Isletim_Sistemleri.html) · [📖 Ders notu](/files/c/Hafta_54_Gercek_Zamanli_Isletim_Sistemleri.html) · [📝 Sorular](/files/c/sunumlar/Hafta_54_Gercek_Zamanli_Isletim_Sistemleri_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week54_real_time_operating_systems)

---

### Hafta 55: Gömülü Sistemlerde Hata Ayıklama ve Test

Gömülü kodda hata ayıklamak zordur, çünkü program ekranı ve klavyesi olmayan bir hedefte çalışır. Bu hafta simülatörün gdb sunucusuna bağlanan GDB ile çalışan bir imajda kaynak düzeyinde hata ayıklama işlenir. Kısıtlı hedeflerde semihosting, günlükleme ve izleme tamponlarıyla izleme yapmak, ürün yazılımını ana makinede sınanabilir kılan donanım soyutlama katmanları ele alınır. Ana makinede birim testleri ile simülatör döngü içinde testi, simülatör izlemesi ve komut sayımıyla zamanlamayı ve çevre birimi trafiğini gözlemlemek de gösterilir. Çözümlü örnekte 50. haftanın sürücüsü bir donanım soyutlama katmanının ardına alınır, ana makinede birim testinden geçirilir ve simülatörde GDB altında adım adım izlenir.

[🖼️ Sunum](/files/c/sunumlar/Hafta_55_Gomulu_Hata_Ayiklama.html) · [📖 Ders notu](/files/c/Hafta_55_Gomulu_Hata_Ayiklama.html) · [📝 Sorular](/files/c/sunumlar/Hafta_55_Gomulu_Hata_Ayiklama_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week55_embedded_debugging_and_testing)

---

### Hafta 56: Uzun Ömürlü C Kod Tabanlarının Bakımı

C ile yazılmış pek çok program onlarca yıldır kullanılıyor ve bakımı yeni kod yazmaktan farklı beceriler istiyor. Bu son hafta eski ve K&R dönemi kodu okumak ve güncellemekle başlar. Yeniden düzenlemeden önce karakterizasyon testleri yazmak ve gözlemlenebilir davranışı değiştirmeden adım adım yeniden düzenlemek işlenir. C standartları, derleyiciler ve platformlar arasında geçiş yapmak ile teknik borcu, kullanımdan kaldırmayı ve uzun vadeli desteği yönetmek de ele alınır. Çözümlü örnekte eski bir C kodu karakterizasyon testlerinin altına alınır, sonra yeniden düzenlenip modern bir standarda taşınır; davranışın hiç değişmediğini testler kanıtlar.

[🖼️ Sunum](/files/c/sunumlar/Hafta_56_Uzun_Omurlu_Kod_Tabanlari.html) · [📖 Ders notu](/files/c/Hafta_56_Uzun_Omurlu_Kod_Tabanlari.html) · [📝 Sorular](/files/c/sunumlar/Hafta_56_Uzun_Omurlu_Kod_Tabanlari_Calisma_Sorulari.html) · [💻 Kod (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week56_maintaining_long_lived_c_codebases)

</div>

<div data-lt="en" lang="en" markdown="1">

---

## Textbook

[📕 Programming with C: Procedural Thinking and Practice (PDF, 6.0 MB)](https://sercankulcu.github.io/courses-pdfs/c/Programming-with-C.pdf)

---

## Getting Started

* [Important People in Programming with C (HTML)](/files/c/C_Procedural_Programming_Important_People.html)
* [Prerequisites for Programming with C (HTML)](/files/c/C_Procedural_Programming_Prerequisites.html)
* [Course Map (HTML)](/files/c/Course_Map.html)
* [Dictionary of Terms (HTML)](/files/c/Dictionary.html)

---

## Code Repository

Every program in the lecture notes lives in a repository, one directory per week, each with a Makefile and a README that links back to the week it came from.

```bash
git clone https://github.com/sercankulcu/programming-with-c
cd programming-with-c
make week01
```

[💻 sercankulcu/programming-with-c](https://github.com/sercankulcu/programming-with-c)

Most weeks are plain standard C and build the same way on Linux, macOS and Windows. Weeks 31, 39-41, 47 and 48 use POSIX interfaces that Windows does not provide in a form that would teach the same lesson, so run those under WSL — which week 1 already sets up. Weeks 49-55 cross-compile for ARM Cortex-M and run under QEMU, so they need no hardware.

---

## Course Resources

* **References:** [cppreference — C](https://en.cppreference.com/w/c) · [Beej's Guide to C Programming](https://beej.us/guide/bgc/) · [comp.lang.c FAQ](https://c-faq.com/)
* **Standards:** [ISO/IEC JTC1/SC22/WG14 — the C standards committee](https://www.open-std.org/jtc1/sc22/wg14/)
* **Tools:** [GCC documentation](https://gcc.gnu.org/onlinedocs/) · [GDB documentation](https://sourceware.org/gdb/documentation/) · [Valgrind](https://valgrind.org/) · [Compiler Explorer](https://godbolt.org/)
* **Practice:** [Learn-C.org](https://www.learn-c.org/) · [Exercism C track](https://exercism.org/tracks/c)

---

## Study Questions

One deck per level, with multiple-choice, output and classic questions and their answers. Every program in an output question was compiled and run.

* [Basic level (Weeks 1–14) study questions](/files/c/slides/Part_1_Basic_Study_Questions.html)
* [Intermediate level (Weeks 15–28) study questions](/files/c/slides/Part_2_Intermediate_Study_Questions.html)
* [Advanced level (Weeks 29–42) study questions](/files/c/slides/Part_3_Advanced_Study_Questions.html)
* [Professional level (Weeks 43–56) study questions](/files/c/slides/Part_4_Professional_Study_Questions.html)

---

## Basic (Weeks 1-14)

### Week 1: Computers, Programs, and the C Toolchain

Before writing C, it helps to know how a computer actually runs a program. The week begins with the roles of the processor, memory, and storage during execution, and explains how compilers, interpreters, and assemblers differ. It then covers installing a compiler, setting up an editor or IDE, and writing, compiling, and running a first program. Reading compiler messages is treated as a skill from the start: in the worked example, a first program compiled and run from the command line is broken on purpose so that the compiler's diagnostics can be read and understood.

[🖼️ Slides](/files/c/slides/Week_01_Computers_and_Toolchain.html) · [📖 Notes](/files/c/Week_01_Computers_and_Toolchain.html) · [📝 Questions](/files/c/slides/Week_01_Computers_and_Toolchain_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week01_computers_programs_and_the_c_toolchain)

---

### Week 2: History, Standards, and the Compilation Model

C grew up alongside Unix and has been shaped by a series of standards ever since. The week traces its origins through BCPL and B, follows the path from K&R C to ANSI C and ISO standardization, and summarizes what C89, C99, C11, C17, and C23 each added. It then covers the translation phases of preprocessing, compilation, assembly, and linking, and selecting a standard with flags such as `-std=`, `-Wall`, `-Wextra`, and `-g`. The worked example compiles one source file under `-std=c89` and `-std=c23` and inspects the preprocessed, assembled, and linked output at each stage.

[🖼️ Slides](/files/c/slides/Week_02_History_Standards_and_Compilation.html) · [📖 Notes](/files/c/Week_02_History_Standards_and_Compilation.html) · [📝 Questions](/files/c/slides/Week_02_History_Standards_and_Compilation_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week02_history_standards_and_the_compilation_model)

---

### Week 3: Program Structure, Style, and Basic Output

A program that works should also be easy for others to read. The week introduces `main`, its return value, `EXIT_SUCCESS` and `EXIT_FAILURE`, together with `#include` and the standard library. Statements, blocks, semicolons, and braces are covered alongside comments, indentation, naming, and formatting, and first output is produced with `printf`. A basic source-code workflow is also set up with folders, files, Git repositories, commits, and `.gitignore`. The worked example takes a badly formatted program, rewrites it for readability, and places it under version control with a meaningful first commit.

[🖼️ Slides](/files/c/slides/Week_03_Program_Structure_and_Style.html) · [📖 Notes](/files/c/Week_03_Program_Structure_and_Style.html) · [📝 Questions](/files/c/slides/Week_03_Program_Structure_and_Style_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week03_program_structure_style_and_basic_output)

---

### Week 4: Data Representation

Every value in memory is ultimately a pattern of bits, and C works very close to that representation. The week starts with the binary, octal, and hexadecimal number systems and with bits, bytes, and words. It then explains the two's complement representation of signed integers and the IEEE 754 representation of floating-point numbers, and introduces character encoding through the ASCII table. The worked example is a program that prints an integer in binary, octal, and hexadecimal and dumps the raw bytes of a `float` to expose its sign, exponent, and mantissa.

[🖼️ Slides](/files/c/slides/Week_04_Data_Representation.html) · [📖 Notes](/files/c/Week_04_Data_Representation.html) · [📝 Questions](/files/c/slides/Week_04_Data_Representation_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week04_data_representation)

---

### Week 5: Variables, Types, and Constants

Every variable in C has a type, and the type decides how much storage a value takes and what range it can hold. The week covers identifiers, declarations, and initialization, and introduces `int`, `char`, `float`, `double`, `_Bool`, and `<stdbool.h>`. The modifiers `short`, `long`, `signed`, and `unsigned` are treated with `sizeof`, `size_t`, `<limits.h>`, and `<float.h>`, followed by literals, escape sequences, `const`, and `#define`. The worked example reports the size and value range of every basic type on the host machine and compares them with the minimum guarantees the standard makes.

[🖼️ Slides](/files/c/slides/Week_05_Variables_Types_and_Constants.html) · [📖 Notes](/files/c/Week_05_Variables_Types_and_Constants.html) · [📝 Questions](/files/c/slides/Week_05_Variables_Types_and_Constants_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week05_variables_types_and_constants)

---

### Week 6: Operators and Expressions

Most computation in a program is carried out by expressions built from operators. The week starts with arithmetic, relational, and logical operators, then covers assignment and compound assignment, increment and decrement, and the comma operator. Precedence, associativity, and parenthesization come next, followed by evaluation order, sequence points, and side effects. In the worked example, the values of a set of expressions are predicted on paper and then checked against the program, including one expression whose evaluation order the standard does not fix.

[🖼️ Slides](/files/c/slides/Week_06_Operators_and_Expressions.html) · [📖 Notes](/files/c/Week_06_Operators_and_Expressions.html) · [📝 Questions](/files/c/slides/Week_06_Operators_and_Expressions_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week06_operators_and_expressions)

---

### Week 7: Type Conversions

When types are mixed in an expression, C often converts values silently. The week explains implicit conversion, integer promotion, and the usual arithmetic conversions, and shows explicit conversion with casts. It then looks at the hazards of mixing signed and unsigned types, along with integer overflow, truncation, and floating-point precision. Floating-point comparison, accumulated error, and the special values `NaN` and infinity complete the topic. The worked example is a program in which a signed-unsigned comparison loops forever and a sum of decimal fractions fails an equality test; both faults are diagnosed and repaired.

[🖼️ Slides](/files/c/slides/Week_07_Type_Conversions.html) · [📖 Notes](/files/c/Week_07_Type_Conversions.html) · [📝 Questions](/files/c/slides/Week_07_Type_Conversions_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week07_type_conversions)

---

### Week 8: Formatted Input and Output

Any program that talks to a user has to expect input that is wrong. The week opens with `printf` format specifiers, width, precision, and flags, and then reads user input with `scanf`. Input buffer problems and ways to recover from errors are explained, and character-at-a-time input and output is shown with `getchar` and `putchar`. Validating user input and reporting input errors clearly are covered as well. The worked example is an interactive prompt that reads numbers, rejects malformed input, clears the input buffer, and never spins forever on bad data.

[🖼️ Slides](/files/c/slides/Week_08_Input_and_Output.html) · [📖 Notes](/files/c/Week_08_Input_and_Output.html) · [📝 Questions](/files/c/slides/Week_08_Input_and_Output_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week08_formatted_input_and_output)

---

### Week 9: Conditional Statements

Conditional statements let a program behave differently in different situations. The week covers `if`, `else if`, and `else`, nested and chained conditions, and the conditional (ternary) operator. It then explains `switch`, `case`, and `default`, including fall-through. Short-circuit evaluation and the logic errors that commonly appear in conditions are also discussed. In the worked example, a classifier is written twice, once as an `if`/`else if` chain and once as a `switch`, and the trade-offs of each approach are made explicit.

[🖼️ Slides](/files/c/slides/Week_09_Conditional_Statements.html) · [📖 Notes](/files/c/Week_09_Conditional_Statements.html) · [📝 Questions](/files/c/slides/Week_09_Conditional_Statements_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week09_conditional_statements)

---

### Week 10: Loops and Flow Control

Repetition gives programs much of their power, but every loop must stop in the right place. The week begins with `for`, `while`, and `do-while`, and explains loop counters, invariants, and termination conditions. Nested loops follow, together with `break`, `continue`, and `goto`. Infinite loops and off-by-one errors are treated as the most common loop mistakes. The worked example builds a prime sieve and a formatted multiplication table, stating the loop invariant of each explicitly and checking every boundary case.

[🖼️ Slides](/files/c/slides/Week_10_Loops_and_Flow_Control.html) · [📖 Notes](/files/c/Week_10_Loops_and_Flow_Control.html) · [📝 Questions](/files/c/slides/Week_10_Loops_and_Flow_Control_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week10_loops_and_flow_control)

---

### Week 11: Functions

Splitting a large problem into small, named pieces is the main way to keep a program understandable. The week covers declaring, defining, and calling functions, along with parameters, return values, and `void`. It explains function prototypes and where to place them, pass-by-value semantics, and the call stack. Designing small, single-purpose functions with clear success and failure behavior is discussed as well. In the worked example, a monolithic program is decomposed into named functions, ending with a swap function that fails and a first look at why it cannot work yet.

[🖼️ Slides](/files/c/slides/Week_11_Functions.html) · [📖 Notes](/files/c/Week_11_Functions.html) · [📝 Questions](/files/c/slides/Week_11_Functions_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week11_functions)

---

### Week 12: One- and Multi-Dimensional Arrays

Arrays are the most basic way to keep many values of the same type together. The week starts with declaring, initializing, and traversing arrays, with emphasis on indexing with `size_t` and respecting array bounds. It explains the consequences of out-of-range access and introduces two-dimensional arrays and their row-major memory layout. Common array algorithms such as sum, minimum and maximum, reversal, and linear search are also covered. The worked example is a matrix transpose with explicit bounds checking, together with a demonstration of exactly what an out-of-range write corrupts.

[🖼️ Slides](/files/c/slides/Week_12_Arrays.html) · [📖 Notes](/files/c/Week_12_Arrays.html) · [📝 Questions](/files/c/slides/Week_12_Arrays_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week12_one_and_multi_dimensional_arrays)

---

### Week 13: Introduction to Pointers

Pointers give C direct access to memory and are the feature that most sets the language apart. The week starts with memory addresses and the address-of operator, then covers pointer declaration, initialization, and dereferencing. It discusses `NULL`, uninitialized, and wild pointers, along with pointer types, `void *`, and type safety. Array-to-pointer decay, passing arrays to functions, and why `sizeof` changes inside them are explained as well. In the worked example, the failed swap function from week 11 is made to work, and an array-length bug caused by `sizeof` on a parameter is found and explained.

[🖼️ Slides](/files/c/slides/Week_13_Introduction_to_Pointers.html) · [📖 Notes](/files/c/Week_13_Introduction_to_Pointers.html) · [📝 Questions](/files/c/slides/Week_13_Introduction_to_Pointers_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week13_introduction_to_pointers)

---

### Week 14: Strings and Character Handling

In C a string is not a separate type but an array of characters ending in a null terminator. The week covers character arrays and string literals, reading and printing strings with `fgets` and `puts`, and why `gets` must never be used. It then works through `<string.h>` (`strlen`, `strcpy`, `strncpy`, `strcmp`, `strcat`, `strchr`, `strstr`, `strtok`), the block operations `memcpy`, `memmove`, `memset`, and `memcmp`, `<ctype.h>` classification, buffer sizes, truncation, and safe string building with `snprintf`. The worked example replaces a hand-written string toolkit with the library versions and shows the crash caused by writing to a string literal.

[🖼️ Slides](/files/c/slides/Week_14_Strings_and_Character_Handling.html) · [📖 Notes](/files/c/Week_14_Strings_and_Character_Handling.html) · [📝 Questions](/files/c/slides/Week_14_Strings_and_Character_Handling_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week14_strings_and_character_handling)

---

## Intermediate (Weeks 15-28)

### Week 15: Pointer Arithmetic and Arrays

In C an array name becomes the address of its first element in most expressions, so arrays and pointers are best learned together. The week covers incrementing, decrementing and comparing pointers, and pointer subtraction with its result type `ptrdiff_t`. It traverses arrays and strings with pointers and introduces pointers to pointers and arrays of pointers, setting pointer-based and index-based idioms side by side. The worked example rewrites an array traversal from indexing to pointer walking and compares the readability and generated code of both versions.

[🖼️ Slides](/files/c/slides/Week_15_Pointer_Arithmetic_and_Arrays.html) · [📖 Notes](/files/c/Week_15_Pointer_Arithmetic_and_Arrays.html) · [📝 Questions](/files/c/slides/Week_15_Pointer_Arithmetic_and_Arrays_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week15_pointer_arithmetic_and_arrays)

---

### Week 16: Pointers as Function Parameters

C passes every argument by value, so a function can change a caller's variable only through a pointer to it. The week shows how pointers emulate pass-by-reference and how output parameters work. It separates `const` pointers from pointers to `const` and treats `const` correctness as a discipline. Returning pointers without dangling returns and passing strings and multidimensional arrays come next, and complex declarations are decoded with the right-left rule and the `cdecl` tool. The worked example is a parse function that returns a status code and writes its result through an output parameter, plus hairy declarations decoded one qualifier at a time.

[🖼️ Slides](/files/c/slides/Week_16_Pointers_as_Parameters.html) · [📖 Notes](/files/c/Week_16_Pointers_as_Parameters.html) · [📝 Questions](/files/c/slides/Week_16_Pointers_as_Parameters_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week16_pointers_as_function_parameters)

---

### Week 17: Scope, Lifetime, and Program Memory Layout

Where a name can be seen and how long its object lives are two separate questions. The week distinguishes block, file and function scope from automatic and static storage duration, and uses both ideas to explain locals, globals and `static` locals. It maps a running program into text, rodata, data, bss, stack and heap, and follows the call stack with its frames, parameters and return addresses. Shadowing, name conflicts and the cost of global state close the topic. The worked example prints the addresses of a local, a `static`, a global, a string literal and a heap block, showing the whole memory map of the process in one run.

[🖼️ Slides](/files/c/slides/Week_17_Scope_and_Program_Memory_Layout.html) · [📖 Notes](/files/c/Week_17_Scope_and_Program_Memory_Layout.html) · [📝 Questions](/files/c/slides/Week_17_Scope_and_Program_Memory_Layout_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week17_scope_lifetime_and_program_memory_layout)

---

### Week 18: Recursion

Recursion solves a problem by reducing it to a smaller instance of the same problem. The week studies base cases and recursive cases, together with the stack frames each call pushes onto the call stack. Factorial, Fibonacci, the Towers of Hanoi and binary search serve as classic examples. Recursion depth, stack overflow and tail calls are discussed, and recursive solutions are compared with iterative ones. In the worked example the Towers of Hanoi and a recursive binary search are stepped through in a debugger, watching the stack frames from week 17 grow and unwind.

[🖼️ Slides](/files/c/slides/Week_18_Recursion.html) · [📖 Notes](/files/c/Week_18_Recursion.html) · [📝 Questions](/files/c/slides/Week_18_Recursion_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week18_recursion)

---

### Week 19: Dynamic Memory Allocation

Data whose size is unknown at compile time has to be requested while the program runs. The week compares the heap with the stack and introduces `malloc`, `calloc`, `realloc` and `free`. It covers checking allocation failures, growable arrays and dynamically allocated two-dimensional arrays. Ownership, lifetime, allocation conventions and `init`/`destroy` pairs settle which code frees which block. The worked example builds a growable array that doubles its capacity with `realloc` and frees cleanly; it is the data structure the rest of the course keeps coming back to.

[🖼️ Slides](/files/c/slides/Week_19_Dynamic_Memory_Allocation.html) · [📖 Notes](/files/c/Week_19_Dynamic_Memory_Allocation.html) · [📝 Questions](/files/c/slides/Week_19_Dynamic_Memory_Allocation_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week19_dynamic_memory_allocation)

---

### Week 20: Memory Errors and Their Diagnosis

Manual memory management brings a class of bugs that the compiler usually cannot catch. The week goes through the main ones in turn: memory leaks, dangling pointers and use-after-free, double free and invalid free, and buffer overruns with out-of-bounds access. After the symptoms and causes of each are shown, it explains how sanitizers and Valgrind detect them. In the worked example the growable array from week 19 is seeded with a leak, a use-after-free and a one-byte overrun, and each bug is found and fixed with a different tool.

[🖼️ Slides](/files/c/slides/Week_20_Memory_Errors.html) · [📖 Notes](/files/c/Week_20_Memory_Errors.html) · [📝 Questions](/files/c/slides/Week_20_Memory_Errors_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week20_memory_errors_and_their_diagnosis)

---

### Week 21: Structures

Grouping related data under a single name makes programs both easier to read and easier to organize. The week covers declaring structures, initializing them, designated initializers, and member access with `.` and `->`. It moves on to nested structures, arrays of structures, and structures used as parameters and return values. Pointers to structures and self-referential types, the basis of linked data structures, complete the topic. The worked example keeps a record type in an array of records, passes it both by value and by pointer, and measures the copying cost of each approach.

[🖼️ Slides](/files/c/slides/Week_21_Structures.html) · [📖 Notes](/files/c/Week_21_Structures.html) · [📝 Questions](/files/c/slides/Week_21_Structures_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week21_structures)

---

### Week 22: Unions, Enumerations, and Type Aliases

Beyond structures, C offers more tools for naming data and for reusing the same memory in different ways. The week covers enumerated types and their underlying representation, and type aliases with `typedef`. It explains unions, shared storage, and tagged unions that record which member is valid. Structure padding and `offsetof` show how members are laid out in memory, and the week ends with choosing between a structure, a union and an enumeration. The worked example is a tagged union holding an integer, a double or a string, plus a demonstration of how reordering struct members changes `sizeof`.

[🖼️ Slides](/files/c/slides/Week_22_Unions_Enums_and_Typedef.html) · [📖 Notes](/files/c/Week_22_Unions_Enums_and_Typedef.html) · [📝 Questions](/files/c/slides/Week_22_Unions_Enums_and_Typedef_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week22_unions_enumerations_and_type_aliases)

---

### Week 23: Program Arguments and Input

A command-line program has to treat every value it receives from outside as untrusted. The week covers program arguments through `argc` and `argv`, and string-to-number conversion with `atoi`, `strtol` and `strtod`, showing why the `endptr` argument matters. It deals with validating arguments, rejecting malformed input, and taking input from arguments versus `stdin`. Writing programs that compose well in a shell pipeline is also discussed. The worked example is a numeric filter that takes its parameters as arguments, validates every one of them and reads its data from standard input.

[🖼️ Slides](/files/c/slides/Week_23_Program_Arguments_and_Input.html) · [📖 Notes](/files/c/Week_23_Program_Arguments_and_Input.html) · [📝 Questions](/files/c/slides/Week_23_Program_Arguments_and_Input_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week23_program_arguments_and_input)

---

### Week 24: The Standard Library Toolbox

The C standard library is small, but it holds tools every C programmer is expected to know. The week starts with the numeric functions of `<math.h>`, linking with `-lm`, and floating-point pitfalls, then covers `time_t`, `struct tm`, formatting and elapsed time in `<time.h>`. Pseudo-random numbers from `rand` and `srand` are shown with their limitations. The week also asks what the library does not provide, when to reach for a third-party library, and how to read manual pages, documentation and the standard itself. The worked example generates a random data set, computes statistics over it and reports how long that took.

[🖼️ Slides](/files/c/slides/Week_24_Standard_Library_Toolbox.html) · [📖 Notes](/files/c/Week_24_Standard_Library_Toolbox.html) · [📝 Questions](/files/c/slides/Week_24_Standard_Library_Toolbox_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week24_the_standard_library_toolbox)

---

### Week 25: Bit-Level Operations

Programs that work close to the hardware often handle data one bit at a time. The week covers the bitwise AND, OR, XOR and NOT operators and left and right shifts, including the difference between arithmetic and logical shifts. Bit masks are used to set, clear, toggle and test flags. After bit-fields and their portability limitations, the week turns to practical uses such as permissions, packing and checksums. The worked example builds a permission-flag system and a population-count routine, and compares several implementations of the routine for clarity and for speed.

[🖼️ Slides](/files/c/slides/Week_25_Bit_Level_Operations.html) · [📖 Notes](/files/c/Week_25_Bit_Level_Operations.html) · [📝 Questions](/files/c/slides/Week_25_Bit_Level_Operations_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week25_bit_level_operations)

---

### Week 26: Files and Streams

Data that must outlive the program is written to files, and C reaches files through streams. The week begins with the `FILE` type, `fopen` modes and `fclose`, then contrasts text and binary access with `fprintf`, `fscanf`, `fgets` and `fputs`. It covers `fread` and `fwrite` for binary records and positioning with `fseek`, `ftell`, `rewind`, `fgetpos` and `fsetpos`. Stream state and buffering are examined through `feof`, `ferror`, `clearerr`, `fflush` and `setvbuf`, along with the standard streams, redirection, temporary files and portability pitfalls. The worked example reads a delimited text file line by line, and a second program stores the same data as fixed-size binary records and seeks straight to any one.

[🖼️ Slides](/files/c/slides/Week_26_Files_and_Streams.html) · [📖 Notes](/files/c/Week_26_Files_and_Streams.html) · [📝 Questions](/files/c/slides/Week_26_Files_and_Streams_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week26_files_and_streams)

---

### Week 27: Error Handling Strategies

A robust program follows a planned path when things go wrong, not only when they go right. The week separates compile-time, link-time and runtime errors and stresses checking function return values consistently. It covers error reporting with `errno`, `perror` and `strerror`, and assertions with `assert` and `_Static_assert`. Resource cleanup with the `goto` idiom, error-reporting conventions and API-level error contracts complete the picture. The worked example rewrites the file reader from week 26 around a single error contract with one cleanup path, so that no failure route leaks a handle.

[🖼️ Slides](/files/c/slides/Week_27_Error_Handling.html) · [📖 Notes](/files/c/Week_27_Error_Handling.html) · [📝 Questions](/files/c/slides/Week_27_Error_Handling_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week27_error_handling_strategies)

---

### Week 28: The Preprocessor and Modular Programming

As programs grow, they need the preprocessor to shape the source and a way to split code across files. The week covers object-like and function-like macros, parenthesization and double evaluation, stringification with `#`, token pasting with `##`, conditional compilation and predefined macros. It then separates declarations from definitions and treats header design, include guards, `#pragma once`, `extern`, linkage and multiple-definition errors. Information hiding with `static` and opaque pointers, project layout, public versus private headers, API documentation and ownership comments follow. The worked example turns the week 19 growable array into a reusable module with a public header, a hidden implementation and debug logging the preprocessor can switch off.

[🖼️ Slides](/files/c/slides/Week_28_Preprocessor_and_Modular_Programming.html) · [📖 Notes](/files/c/Week_28_Preprocessor_and_Modular_Programming.html) · [📝 Questions](/files/c/slides/Week_28_Preprocessor_and_Modular_Programming_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week28_the_preprocessor_and_modular_programming)

---

## Advanced (Weeks 29-42)

### Week 29: Building Programs and Libraries

A C program split across many files stays manageable only when its build is organized. The week starts with compiling and linking multiple translation units, then moves to writing and maintaining a Makefile and configuring the same project with CMake. Static libraries made with `ar` are compared with shared and dynamic libraries, and debug, release and sanitizer builds, test targets and warning profiles are introduced. Linking order and symbol resolution are examined with `nm` and `objdump`. The worked example builds the week 28 module as both a static and a shared library, first with a Makefile and then with an equivalent CMake configuration.

[🖼️ Slides](/files/c/slides/Week_29_Building_and_Libraries.html) · [📖 Notes](/files/c/Week_29_Building_and_Libraries.html) · [📝 Questions](/files/c/slides/Week_29_Building_and_Libraries_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week29_building_programs_and_libraries)

---

### Week 30: Function Pointers, Callbacks, and Generic Programming

In C a function has an address that can be stored and passed around. The week covers declaring, assigning and calling function pointers, passing functions as arguments, and using `qsort` and `bsearch` with custom comparators. Arrays of function pointers give dispatch tables and simulated polymorphism, and `void *` gives generic containers. Variable argument lists with `va_list`, `va_start`, `va_arg` and `va_end` are used to write a `printf`-like function, and `_Generic` and macros provide type-based selection and generic data structures. The worked example generalizes the week 19 array to any element type through `void *` and a comparison callback, then sorts it with `qsort`.

[🖼️ Slides](/files/c/slides/Week_30_Function_Pointers_and_Generic_Programming.html) · [📖 Notes](/files/c/Week_30_Function_Pointers_and_Generic_Programming.html) · [📝 Questions](/files/c/slides/Week_30_Function_Pointers_and_Generic_Programming_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week30_function_pointers_callbacks_and_generic_programming)

---

### Week 31: Command-Line Interfaces and the Environment

A command-line program talks to people and other programs through its arguments, environment and exit status. The week parses command-line options first by hand and then with `getopt`, and explains how `exit`, `_Exit` and `atexit` end a program. Environment variables are read and set with `getenv` and `setenv`, and configuration is taken from arguments, files and environment variables. Designing scriptable, testable interfaces brings in exit status, the split between `stdout` and `stderr`, and clear diagnostics. The worked example is a filter tool with short and long options, a `--help` screen, configuration layered from file and environment, and exit codes a shell script can act on.

[🖼️ Slides](/files/c/slides/Week_31_Command_Line_Interfaces_and_Environment.html) · [📖 Notes](/files/c/Week_31_Command_Line_Interfaces_and_Environment.html) · [📝 Questions](/files/c/slides/Week_31_Command_Line_Interfaces_and_Environment_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week31_command_line_interfaces_and_the_environment)

---

### Week 32: Linked Data Structures

An array needs one contiguous block of memory, while a linked structure allocates each element separately and joins them with pointers. The week begins with self-referential structures and node allocation, then builds singly, doubly and circular linked lists. Stacks and queues are implemented on the same nodes, along with insertion, deletion, traversal and reversal. The cost of list operations is discussed, together with the cases in which a list beats an array. The worked example builds a doubly linked list and a queue on one node type and benchmarks them against the week 19 array for insertion in the middle.

[🖼️ Slides](/files/c/slides/Week_32_Linked_Data_Structures.html) · [📖 Notes](/files/c/Week_32_Linked_Data_Structures.html) · [📝 Questions](/files/c/slides/Week_32_Linked_Data_Structures_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week32_linked_data_structures)

---

### Week 33: Trees, Hash Tables, and Abstract Data Types

Fast lookup in a large data set depends on keeping the data in the right structure. The week covers binary trees and binary search trees together with traversals and recursive tree algorithms. Hash functions, collision handling and hash tables follow, and time and space complexity are discussed through big-O notation and practical cost. The last part designs an abstract data type with an opaque handle and a stable API boundary. In the worked example a hash table and a binary search tree sit behind the same opaque interface, and their lookup costs are measured against each other as the data set grows.

[🖼️ Slides](/files/c/slides/Week_33_Trees_Hash_Tables_and_ADTs.html) · [📖 Notes](/files/c/Week_33_Trees_Hash_Tables_and_ADTs.html) · [📝 Questions](/files/c/slides/Week_33_Trees_Hash_Tables_and_ADTs_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week33_trees_hash_tables_and_abstract_data_types)

---

### Week 34: Performance and Memory Layout

A program's speed often depends more on its memory layout than on its operation count. The week explains the memory hierarchy, cache behavior and locality of reference, and examines how data layout and structure packing affect speed. Optimization levels and when to trust the compiler are discussed, and the generated assembly is read with Compiler Explorer and `objdump`. Profiling and measurement use `perf`, `gprof` and `callgrind`, and the trade-offs between clarity and speed are weighed. In the worked example a cache-hostile matrix loop is rewritten for locality, the speedup is measured, and the assembly of both versions is read side by side.

[🖼️ Slides](/files/c/slides/Week_34_Performance_and_Memory_Layout.html) · [📖 Notes](/files/c/Week_34_Performance_and_Memory_Layout.html) · [📝 Questions](/files/c/slides/Week_34_Performance_and_Memory_Layout_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week34_performance_and_memory_layout)

---

### Week 35: Debugging, Testing, and Analysis

Catching defects early and systematically is part of writing correct C. The week starts with compiler warnings as the first line of defense and then moves to interactive debugging with GDB, using breakpoints, watchpoints and backtraces. Static analysis tools are introduced, followed by unit testing in C and measuring code coverage. Reducing a failure to a minimal reproducible case is practiced, and continuous integration concepts cover automated builds, tests, warnings and sanitizer runs. The worked example is a test suite for the week 33 abstract data type, run under sanitizers with coverage reporting in a continuous integration configuration.

[🖼️ Slides](/files/c/slides/Week_35_Debugging_and_Testing.html) · [📖 Notes](/files/c/Week_35_Debugging_and_Testing.html) · [📝 Questions](/files/c/slides/Week_35_Debugging_and_Testing_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week35_debugging_testing_and_analysis)

---

### Week 36: Undefined Behavior and Secure Coding

The C standard gives no meaning to certain operations, and compilers rely on that gap when they optimize. The week explains what undefined behavior is and how compilers exploit it, and looks at common sources such as overflow, uninitialized reads and invalid pointers. Strict aliasing, type punning and the role of `restrict` are covered, along with implementation-defined and unspecified behavior. Buffer overflows, format-string flaws and integer-overflow vulnerabilities lead to defensive practices and secure-coding guidelines. The worked example is a program that behaves correctly at `-O0` and incorrectly at `-O2` because of undefined behavior, diagnosed with a sanitizer and then corrected.

[🖼️ Slides](/files/c/slides/Week_36_Undefined_Behavior_and_Secure_Coding.html) · [📖 Notes](/files/c/Week_36_Undefined_Behavior_and_Secure_Coding.html) · [📝 Questions](/files/c/slides/Week_36_Undefined_Behavior_and_Secure_Coding_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week36_undefined_behavior_and_secure_coding)

---

### Week 37: Portability and the Machine Model

C code that works on one machine can fail on another whose type sizes, byte order or alignment differ. The week covers type sizes and the fixed-width types in `<stdint.h>`, endianness and byte-order conversion, and alignment with `_Alignas` and `_Alignof` together with packed data. Platform, compiler and library differences are discussed, and character encoding is treated through wide characters, `<wchar.h>` and UTF-8. The last part turns to portable serialization with binary file formats, padding and versioned records. In the worked example a binary record format written on one machine is read back correctly on a machine with the opposite byte order and different alignment rules.

[🖼️ Slides](/files/c/slides/Week_37_Portability_and_Machine_Model.html) · [📖 Notes](/files/c/Week_37_Portability_and_Machine_Model.html) · [📝 Questions](/files/c/slides/Week_37_Portability_and_Machine_Model_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week37_portability_and_the_machine_model)

---

### Week 38: Type Qualifiers, Inlining, and Modern C

Type qualifiers and newer language features give the compiler extra information about the code, which changes both its meaning and the code that is generated. The week covers the qualifiers `volatile`, `restrict` and `register`, and `inline` and `static inline` functions. Compound literals and anonymous structures and unions are introduced, and variable-length arrays are discussed together with their trade-offs. `_Noreturn` and non-local jumps with `setjmp` and `longjmp` complete the list. The worked example compiles a hot loop with and without `restrict` and reads the difference straight from the generated assembly, and builds a lookup table as a compound literal.

[🖼️ Slides](/files/c/slides/Week_38_Type_Qualifiers_and_Modern_C.html) · [📖 Notes](/files/c/Week_38_Type_Qualifiers_and_Modern_C.html) · [📝 Questions](/files/c/slides/Week_38_Type_Qualifiers_and_Modern_C_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week38_type_qualifiers_inlining_and_modern_c)

---

### Week 39: Processes, Signals, and Low-Level I/O

Beneath the standard library lie the system calls through which the operating system manages files and processes. The week covers file descriptors and the `open`, `read`, `write` and `close` interface, then creates processes with `fork` and `exec`. Waiting on child processes, reading the exit status and the `system` function are explained. Signals, signal handlers and async-signal safety follow, and pipes and redirection complete the week. The worked example is a miniature shell that forks, executes a command, connects two commands with a pipe, and handles an interrupt without leaving zombies behind.

[🖼️ Slides](/files/c/slides/Week_39_Processes_Signals_and_Low_Level_IO.html) · [📖 Notes](/files/c/Week_39_Processes_Signals_and_Low_Level_IO.html) · [📝 Questions](/files/c/slides/Week_39_Processes_Signals_and_Low_Level_IO_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week39_processes_signals_and_low_level_i_o)

---

### Week 40: Network Programming with Sockets

Programs that talk over a network read and write sockets much as they would files. The week introduces the client-server model, TCP versus UDP and the Berkeley socket API, then explains addresses, ports, byte-order conversion with `htons` and `htonl`, and name resolution with `getaddrinfo`. A TCP client is written with `socket`, `connect`, `send` and `recv`, and a TCP server with `bind`, `listen` and `accept`, forking a child for each connection. Message framing, partial reads and writes, timeouts and network error handling are also covered. In the worked example a line-based TCP server and a matching client talk over a real socket, with partial reads and writes handled correctly.

[🖼️ Slides](/files/c/slides/Week_40_Network_Programming_with_Sockets.html) · [📖 Notes](/files/c/Week_40_Network_Programming_with_Sockets.html) · [📝 Questions](/files/c/slides/Week_40_Network_Programming_with_Sockets_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week40_network_programming_with_sockets)

---

### Week 41: Concurrency and the C Memory Model

When several threads share the same memory, the result becomes unpredictable unless the order of their accesses is controlled. The week creates threads with C11 `<threads.h>` and POSIX threads and covers race conditions, mutexes and condition variables. Thread-local storage with `_Thread_local`, atomics, `<stdatomic.h>` and the C memory model are explained. Reentrancy and thread safety in the standard library are shown through `errno`, `strtok_r` and `localtime_r`, and deadlock, starvation and debugging concurrent programs are discussed. The worked example is a producer-consumer pipeline guarded by a mutex and a condition variable, in which a real data race is first exposed by a thread sanitizer and then eliminated.

[🖼️ Slides](/files/c/slides/Week_41_Concurrency_and_Memory_Model.html) · [📖 Notes](/files/c/Week_41_Concurrency_and_Memory_Model.html) · [📝 Questions](/files/c/slides/Week_41_Concurrency_and_Memory_Model_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week41_concurrency_and_the_c_memory_model)

---

### Week 42: Reading Excellent C

Good C is learned partly by reading code written by experienced programmers. The week explains why C looks the way it does through array decay, null-terminated strings and declaration-mimics-use, and discusses why undefined behavior exists and what the standard deliberately leaves to the implementation. Real codebases are then read: sqlite, musl, lua, redis and git. The week practices recognizing house style, error conventions and ownership conventions in unfamiliar code, and on extracting idioms worth borrowing while recognizing ones that should not be. The worked example reads one self-contained module from a well-regarded open-source C project end to end and reconstructs its memory-ownership rules from the code alone.

[🖼️ Slides](/files/c/slides/Week_42_Reading_Excellent_C.html) · [📖 Notes](/files/c/Week_42_Reading_Excellent_C.html) · [📝 Questions](/files/c/slides/Week_42_Reading_Excellent_C_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week42_reading_excellent_c)

---

## Professional (Weeks 43-56)

### Week 43: Working in an Existing Codebase

Most of a programmer's work is reading and changing code that someone else wrote. The week shows how to navigate unfamiliar C with `grep`, `ctags`, language servers, and call graphs, and how to read before writing by tracing entry points, data flow, and hidden invariants. It stresses following the conventions, naming, and error-handling contracts already in place, then uses `git bisect` to locate a regression. The worked example finds and fixes a real defect in an unfamiliar open-source C project, keeping the change as small and reviewable as the fix allows.

[🖼️ Slides](/files/c/slides/Week_43_Working_in_an_Existing_Codebase.html) · [📖 Notes](/files/c/Week_43_Working_in_an_Existing_Codebase.html) · [📝 Questions](/files/c/slides/Week_43_Working_in_an_Existing_Codebase_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week43_working_in_an_existing_codebase)

---

### Week 44: Collaborative Development and Code Review

Software is usually built by teams, and code passes through other people's hands before it is merged. This week covers branching, merging, rebasing, and resolving conflicts, then pull requests and the review workflow, with attention to reviewing C for memory safety, ownership, and undefined behavior. Commit hygiene, changelogs, and semantic versioning follow, along with issue reports, reproduction cases, and regression tests. In the worked example a change is submitted as a pull request with a regression test, and someone else's C patch is reviewed against a memory-safety checklist.

[🖼️ Slides](/files/c/slides/Week_44_Collaborative_Development_and_Code_Review.html) · [📖 Notes](/files/c/Week_44_Collaborative_Development_and_Code_Review.html) · [📝 Questions](/files/c/slides/Week_44_Collaborative_Development_and_Code_Review_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week44_collaborative_development_and_code_review)

---

### Week 45: Packaging and Distributing C Libraries

A shared library is judged as much by its interface as by its code. The week covers designing a stable public API and versioning policy, then `soname`, symbol versioning, and ABI compatibility. It explains installation layouts, `pkg-config`, and using a library from another project, plus header hygiene for published headers: namespacing, includes, and visibility. Deprecation, migration paths, and backward compatibility close the topic. In the worked example the week 29 library gets a version number, a `pkg-config` file, and an install target, then is used from a separate project that sees only the public header.

[🖼️ Slides](/files/c/slides/Week_45_Packaging_and_Distributing_Libraries.html) · [📖 Notes](/files/c/Week_45_Packaging_and_Distributing_Libraries.html) · [📝 Questions](/files/c/slides/Week_45_Packaging_and_Distributing_Libraries_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week45_packaging_and_distributing_c_libraries)

---

### Week 46: ABI and Interfacing with Other Languages

C is a meeting point for many languages, made possible by the platform ABI. The week begins with calling conventions, stack frames, and the ABI, then name mangling, `extern "C"`, and linking C with C++. It exposes a C API to Python with `ctypes` and CFFI, to Rust, and to Java with JNI, and shows how to pass structures, callbacks, and memory ownership across the boundary. Inline assembly and compiler intrinsics are also covered. In the worked example the week 45 library is called from Python and C++, with ownership of every allocation made explicit.

[🖼️ Slides](/files/c/slides/Week_46_ABI_and_Language_Interoperability.html) · [📖 Notes](/files/c/Week_46_ABI_and_Language_Interoperability.html) · [📝 Questions](/files/c/slides/Week_46_ABI_and_Language_Interoperability_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week46_abi_and_interfacing_with_other_languages)

---

### Week 47: Event-Driven and Scalable I/O

A server that handles thousands of connections cannot afford a separate process or thread for each one. The week compares blocking and non-blocking file descriptors, then introduces multiplexing with `select`, `poll`, and `epoll` or `kqueue`. It shows how to structure an event loop and handle timers and signals inside it with `signalfd` and the self-pipe trick. Thread pools are weighed against event loops in light of the C10K problem. In the worked example the week 40 server is rewritten as a single-threaded event loop serving thousands of connections and measured against the forking version.

[🖼️ Slides](/files/c/slides/Week_47_Event_Driven_and_Scalable_IO.html) · [📖 Notes](/files/c/Week_47_Event_Driven_and_Scalable_IO.html) · [📝 Questions](/files/c/slides/Week_47_Event_Driven_and_Scalable_IO_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week47_event_driven_and_scalable_i_o)

---

### Week 48: Fuzzing and Security Testing

Hand-written tests check the cases a programmer thinks of; fuzzing finds the ones nobody thought of. The week introduces coverage-guided fuzzing with libFuzzer and AFL++ and shows how to write a fuzz target and build a seed corpus. It covers combining fuzzing with sanitizers and assertions, triaging crashes, minimizing inputs, and reporting vulnerabilities, and ends with threat modeling and the security review of C code. In the worked example a fuzz target for the week 23 input parser runs until it crashes; the failing input is then minimized and the defect fixed.

[🖼️ Slides](/files/c/slides/Week_48_Fuzzing_and_Security_Testing.html) · [📖 Notes](/files/c/Week_48_Fuzzing_and_Security_Testing.html) · [📝 Questions](/files/c/slides/Week_48_Fuzzing_and_Security_Testing_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week48_fuzzing_and_security_testing)

---

### Week 49: Embedded C and Cross-Compilation

In embedded systems a program runs directly on a small microcontroller with no operating system. The week introduces microcontroller architecture (flash, SRAM, and peripherals), cross-compilers, target triples, and toolchain setup with `arm-none-eabi-gcc`. It contrasts freestanding and hosted environments, explains startup code, the reset vector, and how `main` is reached, and builds a bare-metal image that runs under QEMU without physical hardware. The worked example is a blinking-LED program cross-compiled for an ARM Cortex-M target, run under `qemu-system-arm`, and traced from the reset vector to the first line of `main`.

[🖼️ Slides](/files/c/slides/Week_49_Embedded_C_and_Cross_Compilation.html) · [📖 Notes](/files/c/Week_49_Embedded_C_and_Cross_Compilation.html) · [📝 Questions](/files/c/slides/Week_49_Embedded_C_and_Cross_Compilation_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week49_embedded_c_and_cross_compilation)

---

### Week 50: Memory-Mapped I/O and Hardware Registers

Controlling hardware on a microcontroller comes down to reading and writing particular memory addresses. The week starts with the memory map and peripheral register blocks of the emulated machine, then explains why hardware registers require `volatile` and what the compiler may do without it. Register access with bit masks, bit-fields, and register-description structures follows, along with simple GPIO, timer, and UART drivers and how to read a datasheet and reference manual. The worked example is a UART driver written directly against the emulated machine's registers, which breaks as soon as `volatile` is removed.

[🖼️ Slides](/files/c/slides/Week_50_Memory_Mapped_IO_and_Registers.html) · [📖 Notes](/files/c/Week_50_Memory_Mapped_IO_and_Registers.html) · [📝 Questions](/files/c/slides/Week_50_Memory_Mapped_IO_and_Registers_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week50_memory_mapped_i_o_and_hardware_registers)

---

### Week 51: Interrupts and Real-Time Behavior

An embedded system must react to outside events in time, and interrupts make this possible. The week introduces the interrupt vector table and interrupt service routines, then priorities, nesting, and interrupt latency. It explains how to share data between an ISR and main code with `volatile`, atomics, and critical sections. Polling is compared with interrupts, debouncing is shown, and response time is measured and bounded in simulated cycles. In the worked example a button handler is built first by polling and then by interrupt, and the latency of each is measured in simulated cycles.

[🖼️ Slides](/files/c/slides/Week_51_Interrupts_and_Real_Time_Behavior.html) · [📖 Notes](/files/c/Week_51_Interrupts_and_Real_Time_Behavior.html) · [📝 Questions](/files/c/slides/Week_51_Interrupts_and_Real_Time_Behavior_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week51_interrupts_and_real_time_behavior)

---

### Week 52: Linker Scripts and Firmware Memory Layout

In firmware, the linker decides where code and data end up in memory. The week begins with the sections `.text`, `.rodata`, `.data`, and `.bss`, and shows how linker scripts place code and data in specific memory regions. It explains the startup sequence that copies `.data` and zeroes `.bss`, stack and heap placement, detecting stack overflow, and inspecting an image with `size`, `objdump`, and map files. In the worked example a firmware image is taken apart section by section, its map file is read, and a variable is deliberately moved to another memory region.

[🖼️ Slides](/files/c/slides/Week_52_Linker_Scripts_and_Firmware_Layout.html) · [📖 Notes](/files/c/Week_52_Linker_Scripts_and_Firmware_Layout.html) · [📝 Questions](/files/c/slides/Week_52_Linker_Scripts_and_Firmware_Layout_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week52_linker_scripts_and_firmware_memory_layout)

---

### Week 53: Constrained-Resource Programming

On a device with a few kilobytes of memory, many habits that are normal on a desktop no longer work. The week covers programming without `malloc` through static allocation, memory pools, and ring buffers, then fixed-point arithmetic in place of floating point, lookup tables, code size, and optimizing for space with `-Os`. Power management and low-power modes are introduced, as are watchdog timers, brown-out detection, and fault handlers. The worked example builds a fixed-size memory pool and a fixed-point filter that use no heap at all, measuring the code-size cost of each design choice.

[🖼️ Slides](/files/c/slides/Week_53_Constrained_Resource_Programming.html) · [📖 Notes](/files/c/Week_53_Constrained_Resource_Programming.html) · [📝 Questions](/files/c/slides/Week_53_Constrained_Resource_Programming_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week53_constrained_resource_programming)

---

### Week 54: Real-Time Operating Systems

When a device must carry out several jobs on time, the structure of the program starts to matter. The week compares the bare-metal superloop with an RTOS, then covers tasks, scheduling policies, priorities, and RTOS queues, semaphores, and mutexes. It explains priority inversion and how to avoid it, and how to choose between a superloop, an RTOS, and an event-driven design. In the worked example the same firmware is written as a superloop and as FreeRTOS tasks, both run under `qemu-system-arm` and compared for timing; the FreeRTOS kernel is fetched separately, as the notes describe.

[🖼️ Slides](/files/c/slides/Week_54_Real_Time_Operating_Systems.html) · [📖 Notes](/files/c/Week_54_Real_Time_Operating_Systems.html) · [📝 Questions](/files/c/slides/Week_54_Real_Time_Operating_Systems_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week54_real_time_operating_systems)

---

### Week 55: Embedded Debugging and Testing

Embedded code is hard to debug: it runs on a target without a screen or keyboard. The week covers source-level debugging with GDB attached to the simulator's gdb server, and tracing through semihosting, logging, and trace buffers. It shows how hardware abstraction layers make firmware testable on a host, combining host-side unit tests with simulator-in-the-loop testing, and how simulator tracing and instruction counting reveal timing and peripheral traffic. In the worked example the week 50 driver is placed behind a hardware abstraction layer, unit-tested on the host, and stepped through in the simulator under GDB.

[🖼️ Slides](/files/c/slides/Week_55_Embedded_Debugging_and_Testing.html) · [📖 Notes](/files/c/Week_55_Embedded_Debugging_and_Testing.html) · [📝 Questions](/files/c/slides/Week_55_Embedded_Debugging_and_Testing_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week55_embedded_debugging_and_testing)

---

### Week 56: Maintaining Long-Lived C Codebases

Many C programs have run for decades, and maintaining them takes different skills from writing new code. This final week starts with reading and modernizing legacy and K&R-era code. It then covers writing characterization tests before refactoring and refactoring incrementally without changing observable behavior. Migrating between C standards, compilers, and platforms is discussed, together with managing technical debt, deprecation, and long-term support. In the worked example a piece of legacy C is brought under characterization tests, then refactored and migrated to a modern standard, with the tests proving that its behavior never changed.

[🖼️ Slides](/files/c/slides/Week_56_Maintaining_Long_Lived_Codebases.html) · [📖 Notes](/files/c/Week_56_Maintaining_Long_Lived_Codebases.html) · [📝 Questions](/files/c/slides/Week_56_Maintaining_Long_Lived_Codebases_Study_Questions.html) · [💻 Code (C)](https://github.com/sercankulcu/programming-with-c/tree/main/week56_maintaining_long_lived_c_codebases)

</div>
