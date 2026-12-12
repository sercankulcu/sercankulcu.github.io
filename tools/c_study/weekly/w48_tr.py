# Hafta 48 çalışma soruları: Fuzzing ve Güvenlik Testi.

QUESTIONS = [
    dict(kind='mc',
         week=48,
         title="Sanitizer'sız Fuzzing",
         q='Bir C ayrıştırıcısı için libFuzzer hedefi yalnızca <code>-fsanitize=fuzzer</code> ile derlenmiştir. Saatlerce çalışıyor ve hiçbir şey bildirmiyor; oysa ayrıştırıcının nadir kullanılan bir dalında heap taşması var. Bu neden olabilir?',
         options=['Bir sanitizer da etkinleştirilmedikçe kapsam yönlendirmesi kapalıdır.', 'Yalnızca çökme, takılma ve iptaller gözlenir; taşma sessizce geçmiştir.', 'Bellek ayıran bir fuzz hedefinin taşma bulmasına hiçbir zaman izin verilmez.', 'Taşmanın bildirilmesi için tohum derleminin boş olması gerekir.'],
         ok=1,
         why="B: bir fuzzer yalnızca çökme, takılma ve iptalleri gözler. C'deki çoğu bellek hatası bir komşuyu bozar ve programın normal biçimde bitmesine izin verir. AddressSanitizer ve UBSan bu sessiz kusurları anında hataya çevirir; yani girdiyi fuzzer, algılamayı sanitizer sağlar."),

    dict(kind='mc', week=48, title='Kapsama Güdümü Ne Yapar',
         q='Rastgele baytlar bir ayrıştırıcının ilk denetimini neredeyse hiç geçemez; oysa kapsama güdümlü bir fuzzer aynı ayrıştırıcının derinlerine dakikalar içinde ulaşır. Farkı yaratan nedir?',
         options=[
             'Ayrıştırıcının kaynağını okur ve biçim için bir dilbilgisi çıkarır.',
             'Olası her girdiyi en kısadan başlayarak sırayla dener.',
             'Yeni dallara ulaşan girdileri saklar ve onları değiştirmeyi sürdürür.',
             'Benzer biçimli projelerden toplanmış çökme girdilerini yeniden oynatır.',
         ], ok=2,
         why='C: hedef araçlandırılır; böylece fuzzer her girdinin hangi dallara ulaştığını görür. Yeni koda ulaşan girdi girdi kümesinde saklanır ve değiştirilir, öbürleri atılır. Her küçük adım işe yaramış bir adımın üzerine kurulur; fuzzer biçimi, kendisine söylenmeden öğrenir. Bütün girdileri sıralamak sonsuza dek sürer ve hiçbir kaynak okunmaz.'),

    dict(kind='mc', week=48, title='Rastgele Kipli Bir Hedef',
         q='Bir fuzz hedefi <code>srand(time(NULL))</code> çağırıyor ve her girdi için <code>rand()</code> ile üç ayrıştırma kipinden birini seçiyor. Ne ters gider?',
         options=[
             'libFuzzer, C kütüphanesini çağıran bir hedefi bağlamayı reddeder.',
             'Aynı girdi farklı davranabilir; bu yüzden çökmeler yeniden oynatılamaz.',
             'rand çağıran bir fonksiyonun içinde kapsama ölçülemez.',
             'Her yineleme tohumu sızdırır; bu yüzden sızıntı denetleyicisi hep tetiklenir.',
         ], ok=1,
         why='B: bir fuzz hedefi belirlenimci olmalıdır. libFuzzer <code>crash-&lt;hash&gt;</code> dosyasını yazdığında ve siz onu yeniden oynattığınızda başka bir kip seçilebilir ve çökme kaybolur; küçültme de çökmenin yeniden üretilmesine dayanır. Zamanı ve rastgeleliği hedeften çıkarın ya da her kip için ayrı bir hedef yazın; bu zaten daha iyidir.'),

    dict(kind='mc', week=48, title='Doğrulama Nerede Yapılır',
         q='Bir sunucu güvenilmeyen yapılandırma metnini ağdan okuyor. Tehdit modelleme bölümüne göre bu veri nerede doğrulanmalıdır?',
         options=[
             'Değeri kullanan her fonksiyonda; böylece hiçbir denetim kaçmaz.',
             'Yalnızca hata ayıklama derlemelerinde; doğrulama sürüm derlemesini yavaşlatır.',
             'Hiçbir yerde; sunucu AddressSanitizer ile derlendiği sürece.',
             'Bir kez, verinin güven sınırını geçtiği noktada.',
         ], ok=3,
         why='D: veri girdiği yerde tam olarak bir kez doğrulanır; sınırın içindeki kod verinin iyi biçimli olduğunu varsayabilir. Her yerde doğrulamak, bir denetimin yapılıp yapılmadığından kimsenin emin olmadığı bir kod üretir. Sanitizer\'lar sınama sırasında bellek hatalarını saptar; girdi doğrulaması değildir ve saldırganın karşısına sürüm derlemesi çıkar.'),

    dict(kind='output', week=48, title='Başa Saran Ayırma',
         q='Yerleştirilmiş 3. kusur, denetlenmemiş bir <code>atoi</code> sonucundan <code>n * sizeof *c-&gt;values</code> hesaplıyor. Bu program, çıktı her yerde aynı olsun diye aynı aritmetiği 32 bitlik işaretsiz türlerle yapar. Ne yazdırır?',
         code='#include <stdio.h>\n#include <stdint.h>\n#include <stdlib.h>\n\nint main(void)\n{\n    const char *inputs[] = { "4", "1073741825", "-1" };\n    for (int i = 0; i < 3; i++) {\n        uint32_t n = (uint32_t)atoi(inputs[i]);\n        uint32_t bytes = n * (uint32_t)sizeof(int32_t);\n        printf("values = %-10s n=%lu bytes=%lu\\n", inputs[i],\n               (unsigned long)n, (unsigned long)bytes);\n    }\n    return 0;\n}',
         answer='<pre>values = 4          n=4 bytes=16\nvalues = 1073741825 n=1073741825 bytes=4\nvalues = -1         n=4294967295 bytes=4294967292</pre><p>1073741825 kere 4, 2<sup>32</sup> + 4 eder ve 4\'e sarar: <code>malloc</code> 4 baytlık bir blokla başarılı olur, döngü de içine bir milyardan fazla eleman yazar. -1 en büyük değere dönüşür ve çarpım yine çok büyüktür. Bu, 36. haftadaki tamsayı taşmasından heap taşmasına giden zincirdir. Düzeltme <code>n</code>\'yi ayırmadan önce sınırlar ve çarpımı denetleyen <code>calloc</code>\'u kullanır.</p>'),

    dict(kind='output', week=48, title='atoi ve Denetimli Ayrıştırma',
         q='Yerleştirilmiş 1. kusur zaman aşımı için <code>atoi</code> kullanıyordu; düzeltilmiş ayrıştırıcı aralık denetimiyle <code>strtol</code> kullanır. Bu program ne yazdırır?',
         code='#include <stdio.h>\n#include <stdlib.h>\n#include <errno.h>\n\nstatic int parse_timeout(const char *s, long *out)\n{\n    char *end;\n    errno = 0;\n    long v = strtol(s, &end, 10);\n    if (end == s || *end != \'\\0\' || errno == ERANGE) return 0;\n    if (v < 0 || v > 3600) return 0;\n    *out = v;\n    return 1;\n}\n\nint main(void)\n{\n    const char *in[] = { "30", "abc", "30x", "-5", "99999" };\n    for (int i = 0; i < 5; i++) {\n        long v = 0;\n        printf("%-6s atoi=%-6d checked=%s\\n", in[i], atoi(in[i]),\n               parse_timeout(in[i], &v) ? "ok" : "rejected");\n    }\n    return 0;\n}',
         answer='<pre>30     atoi=30     checked=ok\nabc    atoi=0      checked=rejected\n30x    atoi=30     checked=rejected\n-5     atoi=-5     checked=rejected\n99999  atoi=99999  checked=rejected</pre><p><code>atoi</code> başarısızlığı bildiremez: "abc" 0, "30x" 30 olur ve hiçbir sorun belirtisi görünmez; sığan her değeri de kabul eder. Bunların hiçbiri çökmeye yol açmaz; bu yüzden sanitizer\'lı bir fuzzer onları göremez. Denetimli ayrıştırma dört kötü girdinin hepsini, yerlerine sessizce bir varsayılan koymak yerine reddeder.</p>'),

    dict(kind='output', week=48, title='Kırpmak Yerine Reddetmek',
         q='Düzeltilmiş ayrıştırıcı adı <code>snprintf</code> ile saklar ve sonuç sığmazsa reddeder. Burada tampon yalnızca 8 bayttır. Program ne yazdırır?',
         code='#include <stdio.h>\n\n#define MAX_NAME 8\n\nint main(void)\n{\n    const char *values[] = { "server", "averylongname", "" };\n    for (int i = 0; i < 3; i++) {\n        char name[MAX_NAME];\n        int n = snprintf(name, sizeof name, "%s", values[i]);\n        if (n < 0 || (size_t)n >= sizeof name)\n            printf("n=%2d rejected (truncated to \\"%s\\")\\n", n, name);\n        else\n            printf("n=%2d stored \\"%s\\"\\n", n, name);\n    }\n    return 0;\n}',
         answer='<pre>n= 6 stored "server"\nn=13 rejected (truncated to "averylo")\nn= 0 stored ""</pre><p><code>snprintf</code> tamponun ötesine hiç yazmaz ve tamponu her zaman sonlandırır; uzun addan yedi karakter ve bir sonlandırıcı kalır. Dönüş değeri yazmak istediği uzunluktur; 13, 8\'den küçük değildir, yani ad sığmamıştır. "averylo" değerini sessizce tutmak başka bir sunucuyla eşleşebilir; bu yüzden ayrıştırıcı, taşmaya yol açan <code>strcpy</code>\'nin aksine satırı reddeder.</p>'),

    dict(kind='classic', week=48, title='Fuzz Hedefini Yazın',
         q='Başarıda 0 döndüren ve <code>header_free(Header *)</code> ile bırakılan <code>out-&gt;fields</code> alanını ayıran <code>int header_parse(const uint8_t *data, size_t size, Header *out)</code> için bir libFuzzer hedefi yazın. Derleme komutunu verin ve iyi bir hedefin taşıması gereken özellikleri sayın.',
         answer='<pre>#include &lt;stdint.h&gt;\n#include &lt;stddef.h&gt;\n#include "header.h"\n\nint LLVMFuzzerTestOneInput(const uint8_t *data, size_t size)\n{\n    if (size &gt; 4096) return 0;          /* keep iterations fast */\n    Header h;\n    if (header_parse(data, size, &amp;h) == 0) {\n        header_free(&amp;h);               /* or the leak checker fires */\n    }\n    return 0;                           /* non-zero is reserved */\n}</pre><pre>clang -g -O1 -fsanitize=fuzzer,address,undefined \\\n      -o fuzz_header fuzz_header.c header.c\n./fuzz_header corpus/ -max_len=4096</pre><p>Hedef <b>belirlenimci</b> olmalıdır (zaman, rastgelelik, ağ ya da dosya yok), böylece bir çökme yeniden oynatılabilir; <b>hızlı</b> olmalıdır, saniyede binlerce çalıştırma için boyutu sınırlayın ve G/Ç\'den kaçının; <b>taşınan durumdan arınmış</b> olmalıdır, böylece bir girdi sonrakini etkilemez; ayırdığını da <b>serbest bırakmalıdır</b>. Tek bir giriş noktasını çalıştırır, <code>main</code> içermez ve sanitizer\'larla, <code>NDEBUG</code> olmadan derlenir; böylece onaylama hataları da bulgu sayılır.</p>'),

    dict(kind='classic', week=48, title='Fuzzer\'ın Göremediği',
         q='Üç düzeltmeden sonra fuzzer bütün gece ASan ve UBSan altında çalışıyor ve hiçbir şey bulmuyor. Oysa bir kullanıcı, özgün ayrıştırıcıda <code>timeout = abc</code> satırının sessizce 0 zaman aşımı verdiğini bildiriyor. Fuzzer bunu neden bulamadı ve bu tür mantık hatalarını nasıl bulunabilir hâle getirirsiniz?',
         answer='<p>Bir fuzzer yalnızca çökmeleri, takılmaları ve iptalleri gözler; sanitizer\'lar bu listeye bellek ve tanımsız davranış hatalarını ekler. <code>atoi("abc")</code>\'nin 0 döndürmesi bunların hiçbiri değildir: program makinenin kurallarına göre doğru çalışır ve yanlış bir cevap üretir. Fuzzing yanlış sonuçları değil, bellek güvenliği kusurlarını bulur.</p><p>Bir mantık hatasını bulunabilir yapmak için değişmezi bir iptale dönüştürün. Fuzz derlemesindeki <code>assert(c-&gt;timeout &gt;= 0 &amp;&amp; c-&gt;timeout &lt;= 3600);</code> gibi bir onaylama, aralık dışı değerleri bulgu yapar; hedefin <code>NDEBUG</code> olmadan derlenmesinin nedeni budur. Ama "abc" aralığın içindeki 0\'a dönüşür ve onaylama yine geçer: asıl düzeltme, varsayılana düşmek yerine reddeden ayrıştırıcıdır (bitiş işaretçisi ve aralık denetimiyle <code>strtol</code>). İki aracın da göremediğini bilinen kötü girdiler için yazılmış birim testleri karşılar.</p>'),

    dict(kind='classic', week=48, title='Çökme Dosyasından Regresyon Testine',
         q='libFuzzer 4000 baytlık bir girdi olan <code>crash-3f2a1b</code> dosyasını yazdı. Bu dosyadan kalıcı bir düzeltmeye giden adımları komutlarıyla anlatın ve saklanan girdinin neden düzeltmenin kendisinden daha değerli olduğunu açıklayın.',
         answer='<p>(1) <b>Yeniden üretin</b>: <code>./fuzz_parser crash-3f2a1b</code> yalnızca o girdiyi yeniden oynatır ve sanitizer raporunu yığın bilgisiyle yazdırır. (2) <b>Küçültün</b>: <code>./fuzz_parser -minimize_crash=1 -runs=100000 crash-3f2a1b</code>, çökme sürdüğü sürece baytları çıkarır; girdi çoğunlukla birkaç düzine bayta iner ve kusur girdinin kendisinden görülür (burada <code>name=</code> ve ardından 48 harf). (3) Nedeni <b>düzeltin</b>, örneğin sınırlı ve denetlenen bir <code>snprintf</code> ile. (4) Küçültülmüş girdiyi <b>saklayın</b>: <code>tests/regressions/</code> dizinine kopyalayın ve oradaki her dosyayı CI\'da <code>for f in tests/regressions/*; do ./fuzz_parser "$f" || exit 1; done</code> ile yeniden oynatın.</p><p>Saklanan girdi her derlemede milisaniyeler içinde oynatılır ve hatanın düzeltilmiş kaldığını kanıtlar. Bir düzeltme, sonraki bir yeniden düzenlemeyle kimse fark etmeden geri alınabilir; başarısız olan bir regresyon testi ise sessizce göz ardı edilemez. Test olmadan fuzzer bilinen bir hatayı yeniden keşfetmek için saatler harcar.</p>'),
]
