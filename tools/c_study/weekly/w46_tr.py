# Hafta 46 çalışma soruları: ABI ve Diller Arası Çalışma.

QUESTIONS = [
    dict(kind='output',
         week=46,
         title='Bağlamlı Bir Geri Çağırma',
         q='C kodu, yabancı çağıranlar için önerilen kalıp olan <code>void *</code> bağlamlı bir ziyaretçi geri çağırma fonksiyonu sunuyor. Bu program ne yazdırır?',
         code='#include <stdio.h>\n#include <stddef.h>\n\ntypedef int (*Visitor)(double value, void *context);\n\ntypedef struct {\n    double total;\n    int    seen;\n} Acc;\n\nstatic int add_until_negative(double value, void *context)\n{\n    Acc *a = context;\n    if (value < 0.0) return 1;\n    a->total += value;\n    a->seen++;\n    return 0;\n}\n\nstatic void each(const double *values, size_t count, Visitor visit, void *context)\n{\n    for (size_t i = 0; i < count; i++) {\n        if (visit(values[i], context) != 0) break;\n    }\n}\n\nint main(void)\n{\n    const double data[] = { 1.5, 2.5, 4.0, -1.0, 8.0 };\n    Acc acc = { 0.0, 0 };\n    each(data, 5, add_until_negative, &acc);\n    printf("seen=%d total=%.1f\\n", acc.seen, acc.total);\n    return 0;\n}',
         answer='<pre>seen=3 total=8.0</pre><p>Ziyaretçinin sıfırdan farklı bir değer döndürmesi yinelemeyi durdurur; bu yüzden 1.5, 2.5 ve 4.0 toplanır, negatif değerden sonraki 8.0 ise hiç ziyaret edilmez. Bütün durum, genel değişken olmadan açık bağlam işaretçisiyle taşınır.</p>'),

    dict(kind='mc', week=46, title='Eksik Koruma',
         q='Bir C++ programı <code>mathlib.h</code>\'yi içeriyor ve <code>-lmathlib</code> ile bağlanıyor; ama bağlama <code>ml_add(int, int)</code> için tanımsız başvuru hatasıyla başarısız oluyor. <code>nm -D libmathlib.so</code> ise <code>ml_add</code>\'i listeliyor. Neden nedir?',
         options=[
             'Kütüphane -fPIC olmadan derlenmiştir; bu yüzden sembolleri gizlidir.',
             'C++, argümanlarını değerle alan bir C fonksiyonunu çağıramaz.',
             'Başlıkta extern "C" yoktur; C++ bozulmuş (mangled) bir ad arar.',
             'C++ programları C kütüphanesini önce dlopen ile yüklemelidir.',
         ], ok=2,
         why='C: C bağlanımı olmadan C++ derleyicisi parametre türlerini sembolün içine kodlar ve bağlayıcıdan <code>_Z6ml_addii</code> adını ister; C kütüphanesi bu adı dışa aktarmaz. Başlıktaki <code>#ifdef __cplusplus extern "C" { ... }</code> koruması tek bir başlığın iki dile de hizmet etmesini sağlar. Argüman geçirme ya da <code>-fPIC</code> ile bir ilgisi yoktur.'),

    dict(kind='mc', week=46, title='Argümanlar Nereye Gider',
         q='x86-64 Linux\'ta (System V ABI), <code>(const double *, double *, size_t, double)</code> olarak bildirilmiş <code>ml_scale(in, out, count, factor)</code> çağrısında çağıran dört argümanı nereye koyar?',
         options=[
             'Dördünü de yığına, sağdan sola doğru iterek.',
             'in, out, count, factor sırasıyla rdi, rsi, rdx ve rcx\'e.',
             'in, out, count sırasıyla rcx, rdx, r8\'e; factor xmm3\'e.',
             'in, out, count sırasıyla rdi, rsi, rdx\'e; factor xmm0\'a.',
         ], ok=3,
         why='D: System V ilk altı tamsayı ve işaretçi argümanını rdi, rsi, rdx, rcx, r8, r9 yazmaçlarında, ilk sekiz kayan noktalı argümanı xmm0–xmm7\'de geçirir; her sınıf ayrı sayılır. C seçeneği, yazmaçları konuma göre atayan Windows x64 kuralıdır; birine göre derlenmiş bir kütüphanenin öbürüyle bağlanamamasının nedeni bu farktır.'),

    dict(kind='mc', week=46, title='restype Verilmemiş ctypes',
         q='Bir Python betiği kütüphaneyi ctypes ile yüklüyor ve <code>lib.ml_mean(data, 5, None)</code> çağırıyor, ama <code>lib.ml_mean.restype</code> değerini hiç ayarlamıyor. Ne olur?',
         options=[
             'Dönüş türü bilinmediği için ctypes bir istisna fırlatır.',
             'ctypes int varsayar; double sonuç sessizce yanlış çıkar.',
             'ctypes hata ayıklama bilgisini okur ve double türünü bulur.',
             'Çalışır; çünkü bir Python sayısı zaten double\'a dönüştürülür.',
         ], ok=1,
         why='B: ctypes C prototipini göremez; bu yüzden her fonksiyonun int döndürdüğünü varsayar. x86-64\'te bir double xmm0 ile döner, ctypes ise rax\'i okur; betik hiçbir hata vermeden anlamsız bir tamsayı yazdırır. Çalışılmış örneğin her fonksiyon için <code>argtypes</code> ve <code>restype</code> bildirmesinin nedeni budur.'),

    dict(kind='mc', week=46, title='Taşmayı Doğru Denetlemek',
         q='İşaretli <code>int</code> taşmasını sınamak için <code>if (__builtin_add_overflow(a, b, &amp;sum))</code> yazmak, neden <code>a + b</code> hesaplayıp toplamın negatife düşüp düşmediğine bakmaktan daha iyidir?',
         options=[
             'Toplamayı tanımsız davranış olmadan yapar; en iyileyici onu silemez.',
             'İçeride 128 bitlik toplama kullandığı için her zaman daha hızlıdır.',
             'İşaretsiz türlerdeki taşmayı da yakalar; öbür denetim yakalayamaz.',
             'Çağırana yanlış bir toplam döndürmek yerine çalışma zamanında tuzağa düşer.',
         ], ok=0,
         why='A: işaretli taşma tanımsızdır; bu yüzden derleyici <code>a + b</code>\'nin hiç taşmadığını varsayıp sonradan yapılan denetimi silebilir. Yerleşik fonksiyon toplamayı yapar ve taşmayı, tanımsız işlemi hiç çalıştırmadan bildirir; tuzağa düşmez, bir bayrak döndürür. C23 aynı fikri <code>&lt;stdckdint.h&gt;</code> ile standartlaştırır.'),

    dict(kind='output', week=46, title='Çağıranın Sağladığı Tampon',
         q='Yabancı çağıranlar için notlar, statik veriye işaretçi döndürmek yerine çağıranın sağladığı tamponu önerir. Bu fonksiyon sığanı kopyalar ve <code>snprintf</code> gibi gereken uzunluğu döndürür. Program ne yazdırır?',
         code='#include <stdio.h>\n#include <string.h>\n\nstatic size_t ml_describe(int code, char *buf, size_t size)\n{\n    const char *text = code == 0 ? "ok" : "empty input";\n    size_t len = strlen(text);\n    if (size > 0) {\n        size_t n = len < size - 1 ? len : size - 1;\n        memcpy(buf, text, n);\n        buf[n] = \'\\0\';\n    }\n    return len;\n}\n\nint main(void)\n{\n    char small[6], big[32];\n    size_t need = ml_describe(2, small, sizeof small);\n    printf("need %zu, got \\"%s\\"\\n", need, small);\n    need = ml_describe(2, big, sizeof big);\n    printf("need %zu, got \\"%s\\"\\n", need, big);\n    printf("need %zu\\n", ml_describe(0, NULL, 0));\n    return 0;\n}',
         answer='<pre>need 11, got "empty"\nneed 11, got "empty input"\nneed 2</pre><p>Altı baytlık tampon beş karakter ve sonlandırıcıyı alır; dönüş değeri çağırana 11 karakterin (ve sonlandırıcı için bir baytın) gerektiğini söyler. Boyut 0 ve NULL ile çağırmak yalnızca bir boyut sorgusudur. Bellek baştan sona çağıranındır; hiçbir dil C\'nin ayırdığı bir şeyi serbest bırakmak zorunda kalmaz ve iş parçacıkları arasında hiçbir şey paylaşılmaz.</p>'),

    dict(kind='output', week=46, title='Sınırda __builtin_add_overflow',
         q='Bu program ne yazdırır? (Çıktının int genişliğine bağlı olmaması için program <code>INT_MAX</code>\'e olan uzaklıkları yazdırır.)',
         code='#include <stdio.h>\n#include <limits.h>\n\nint main(void)\n{\n    const int b[] = { 1, 2, -5 };\n    for (int i = 0; i < 3; i++) {\n        int sum;\n        if (__builtin_add_overflow(INT_MAX - 1, b[i], &sum))\n            printf("INT_MAX - 1 + %d: overflow\\n", b[i]);\n        else\n            printf("INT_MAX - 1 + %d = INT_MAX - %d\\n",\n                   b[i], INT_MAX - sum);\n    }\n    return 0;\n}',
         answer='<pre>INT_MAX - 1 + 1 = INT_MAX - 0\nINT_MAX - 1 + 2: overflow\nINT_MAX - 1 + -5 = INT_MAX - 6</pre><p>Yerleşik fonksiyon, matematiksel sonuç <code>sum</code>\'a sığmadığında ve yalnızca o zaman doğru döndürür; bu durumda program başa sarmış değeri hiç kullanmaz. Toplamanın kendisi tanımsız davranış olmadan yapılır; bu yüzden sonradan yazılan <code>a + b &lt; a</code> denetiminin aksine en iyileyicinin varsayıp silebileceği bir şey yoktur.</p>'),

    dict(kind='classic', week=46, title='Çağrısından Uzun Yaşayan Bir Geri Çağırma',
         q='ctypes betiğinde geri çağırmanın satır içinde oluşturulduğu <code>lib.ml_each(data, 5, VISITOR(on_value), None)</code> çağrısı çalışıyor. Başka bir C kütüphanesi ise geri çağırmayı <code>set_logger(VISITOR(log_fn))</code> ile saklayıp sonra çağırıyor; bu program rastgele çöküyor. Nedenini açıklayın ve düzeltmeyi verin.',
         answer='<p><code>VISITOR(log_fn)</code>, bir Python nesnesinin sahip olduğu küçük bir çalıştırılabilir kod parçası oluşturur. Bir çağrı sürerken ctypes argümanlarını canlı tutar; bu yüzden <code>ml_each</code> güvenlidir. <code>set_logger</code> döndükten sonra geçici nesneye hiçbir başvuru kalmaz, çöp toplayıcı onu serbest bırakır ve C, serbest bırakılmış belleğe işaret eden ham bir fonksiyon işaretçisi tutar. Bir sonraki günlük çağrısı oraya atlar: 13. haftadaki sarkan işaretçi, bu kez bir dil sınırının öbür yanında.</p><p>C geri çağırabildiği sürece bir başvuru tutun; örneğin modül düzeyinde <code>logger = VISITOR(log_fn)</code> ya da kaydın sahibi olan nesnenin bir özniteliği olarak. Başvuruyu ancak açık bir kayıt silme çağrısından sonra bırakın. Böyle çağıranlar için tasarlanan bir C API\'si bu ömrü kayıt ve kayıt silme fonksiyonlarıyla açık hâle getirmelidir.</p>'),

    dict(kind='classic', week=46, title='Bu API\'yi Yabancı Dillere Uygun Yapın',
         q='Bu başlığı C\'den kullanmak rahattır. Her bildirimin Python ya da Rust\'tan çağrılmasının neden zor olduğunu açıklayın ve yerine bir öneri getirin.',
         code='typedef struct { double x, y; } Point;\n\nPoint       centroid(Point pts[], int n);\nint         log_msg(const char *fmt, ...);\nconst char *last_error(void);\n#define     AREA(w, h) ((w) * (h))',
         answer='<p><b>Değerle geçirilen yapı</b> (döndürülen ve bir dizide yer alan <code>Point</code>): her bağlayıcı katman düzeni, dolguyu ve küçük yapıların döndürülmesine ilişkin ABI kuralını tam olarak kopyalamak zorundadır; her değişiklik onları sessizce bozar. Çıktı işaretçileri alın, <code>int centroid(const double *xs, const double *ys, size_t n, double *cx, double *cy)</code>, ya da opak bir tanıtıcı kullanın.</p><p><b>Değişken sayıda argüman alan</b> <code>log_msg</code>: çoğu FFI böyle fonksiyonları taşınabilir biçimde çağıramaz. <code>log_text(const char *msg)</code> sunun, biçimlendirmeyi çağırana bırakın.</p><p><b>Statik veriye işaretçi</b> döndüren <code>last_error</code>: ömrü belirsizdir ve iş parçacığı güvenli değildir. Bir durum kodu döndürün ve çağıranın sağladığı tamponla çalışan <code>size_t error_text(int code, char *buf, size_t size)</code> fonksiyonunu sunun.</p><p><b>Fonksiyon benzeri makro</b> <code>AREA</code>: kütüphanede hiç var olmaz, bu yüzden başka bir dil onu göremez. Gerçek, dışa aktarılan bir fonksiyon yapın.</p><p>Kural dar, opak ve açık bir yüzeydir: tanıtıcılar, dizi ve eleman sayısı, açık dönüş kodları ve bellek ayıran her fonksiyon için bir serbest bırakma fonksiyonu.</p>'),

    dict(kind='classic', week=46, title='Sınırı Geçen Belleği Kim Serbest Bırakır',
         q='<code>ml_make_range</code>, Python\'a ya da Rust\'a <code>malloc</code> ile ayrılmış bir dizi döndürür. Kütüphane, çağıranın <code>free()</code> çağırmasına izin vermek yerine neden <code>ml_free</code>\'yi de dışa aktarır? Sorunu önleyen iki sahiplik kalıbını anlatın.',
         answer='<p>Çağıranın bellek ayırıcısı kütüphanenin ayırıcısı olmayabilir. Windows\'ta bir kütüphane ile onu kullanan program, her birinin kendi heap\'i olan farklı C çalışma zamanlarına bağlanmış olabilir; birinden gelen bloğu öbürünün <code>free</code>\'sine vermek iki heap\'i de bozar. Rust ve Python\'un da kendi ayırıcıları vardır. <code>ml_free</code>\'yi dışa aktarmak ayırmayı ve serbest bırakmayı aynı çalışma zamanında tutar; çağıran bloğu hangi ayırıcının ürettiğini bilmek zorunda kalmaz.</p><p><b>C ayırır, C serbest bırakır</b>: bellek ayıran her fonksiyonun eşleşen bir bırakma fonksiyonu vardır (<code>ml_make_range</code> ve <code>ml_free</code>, <code>ml_acc_create</code> ve <code>ml_acc_destroy</code>) ve belgeler hangisinin kullanılacağını söyler. <b>Çağıran ayırır, çağıran serbest bırakır</b>: fonksiyon, <code>ml_scale</code> gibi bir tampon ve boyutunu alır; böylece sınırdan hiçbir sahiplik geçmez. Çağıran boyutu önceden bilebildiğinde ikincisi daha basit ve daha güvenlidir.</p>'),
]
