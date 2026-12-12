# Study questions for "Programming with C", week 28 (Turkish edition).
# The first entries are copied unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=28,
        title='Başlıkta Tanımlanan Değişken',
        q='<code>config.h</code> doğru bir include bekçisiyle <code>int verbose = 0;</code> içeriyor ve iki .c dosyası onu içe alıyor. Ne olur?',
        options=['Bağlayıcı, her dosyada tanımlı olan verbose için birden çok tanım bildirir',
 'Derleyici yeniden tanım hatası verir, çünkü bekçi dosyalar arasında işlemez',
 'Program bağlanır ve iki dosya kendi özel verbose değişkenini kullanır',
 'Program bağlanır ve extern varsayıldığından dosyalar tek verbose paylaşır'],
        ok=0,
        why='A: Bekçi yalnızca tek bir çeviri birimi içinde ikinci içe almayı engeller. Her .c dosyası dış bağlantılı bir ad için kendi tanımını alır, bu yüzden bağlayıcı iki tane bulur. Çözüm, başlıkta <code>extern int verbose;</code> ve tek bir .c dosyasında tek tanım olan <code>int verbose = 0;</code> yazmaktır. Static özel kopyalar verirdi, ama bu bildirim static değildir.',
    ),
    dict(
        kind='output',
        week=28,
        title='Makro Tuzakları',
        q='Bu program ne yazdırır?',
        code='#include <stdio.h>\n\n#define SQUARE_BAD(x) x * x\n#define SQUARE(x) ((x) * (x))\n#define MAX(a, b) ((a) > (b) ? (a) : (b))\n#define STR(x) #x\n\nint main(void)\n{\n    int i = 5;\n    int j = 3;\n    int m;\n\n    printf("%d %d\\n", SQUARE_BAD(2 + 3), SQUARE(2 + 3));\n    m = MAX(i++, j);\n    printf("%d %d\\n", m, i);\n    printf("%s\\n", STR(SQUARE(2 + 3)));\n    return 0;\n}\n',
        answer="<pre>11 25\n6 7\nSQUARE(2 + 3)\n</pre><p><code>SQUARE_BAD(2 + 3)</code> ifadesi <code>2 + 3 * 2 + 3</code> olarak açılır ve 11 verir; parantezli sürüm 25 verir. <code>MAX(i++, j)</code> ilk argümanını iki kez değerlendirir: karşılaştırma 5'i görür ve i'yi 6 yapar, seçilen dal 6 verir ve i'yi 7 yapar. <code>#</code> işleci argümanını açmadan dizgiye çevirir.</p>",
    ),

    dict(kind='mc', title='Yardımcı Fonksiyonda static',
         q='<code>intarray.c</code> içinde yardımcı fonksiyon <code>static bool grow(IntArray *a)</code> olarak bildirilmiş. Buradaki <code>static</code> ne yapar?',
         options=['Fonksiyonu programın bütün çalışması boyunca bellekte tutar',
                  'Ada iç bağlantı verir, böylece başka dosyalar onu çağıramaz',
                  'Derleyicinin bu dosyadaki her grow çağrısını satır içine almasını sağlar',
                  'grow\'un yerel değişkenlerinin değerini çağrılar arasında korur'],
         ok=1,
         why='B: Dosya kapsamında <code>static</code> iç bağlantı demektir: ad yalnızca bu çeviri biriminde görünür. Başka bir dosya bağlama zamanında çakışma olmadan kendi <code>grow</code>\'unu tanımlayabilir, okur bunun bir gerçekleme ayrıntısı olduğunu bilir ve derleyici bütün çağıranları bildiği için daha iyi eniyileme yapabilir. Bütün fonksiyonlar çalışma boyunca vardır (A); satır içine alma derleyicinin seçimidir (C); D, anahtar sözcüğün başka bir kullanımı olan <code>static</code> yerel değişkeni anlatır.'),

    dict(kind='mc', title='Kimsenin Derlemediği Dal',
         q='Bir projede büyük bir <code>#ifdef _WIN32 … #else … #endif</code> bloğu var ve proje yalnızca Linux\'ta derleniyor. Risk nedir?',
         options=['Windows dalı Linux yürütülebilir dosyasını gereğinden büyük yapar',
                  'Önişlemci dosyayı reddeder, çünkü _WIN32 tanımlı değildir',
                  'Windows dalındaki hatalar görülmez; o dal hiç derlenmez',
                  'İki dal da derlenir, bu yüzden program her şeyi iki kez tanımlar'],
         ok=2,
         why='C: Önişlemci seçilmeyen dalı derleyici dosyayı görmeden önce siler; Windows kodundaki bir sözdizimi hatası, eskimiş bir fonksiyon çağrısı ya da tür uyuşmazlığı ancak biri Windows\'ta derlediğinde bildirilir. Seçilmeyen metin yürütülebilir dosyaya girmez (A), <code>#ifdef</code> içinde tanımsız bir makro yalnızca yanlış sayılır (B) ve yalnızca tek dal derlenir (D). Koşullu bölgeleri küçük tutun.'),

    dict(kind='mc', title='Makroda Noktalı Virgül',
         q='Bir başlıkta <code>#define LIMIT 10;</code> var. Hangi kullanım derlenmez?',
         options=['<code>int table[LIMIT];</code>, çünkü <code>int table[10;];</code> olur',
                  '<code>int n = LIMIT</code>, çünkü satırın kendi noktalı virgülü yoktur',
                  '<code>return LIMIT;</code>, çünkü return bir makro adı kullanamaz',
                  '<code>printf("LIMIT\\n");</code>, çünkü makro dizginin içinde de değiştirilir'],
         ok=0,
         why='A: Yerine konan metin, noktalı virgül dâhil addan sonraki her şeydir; dizi boyutu <code>10;</code> olur. B rastlantı eseri derlenir, çünkü eksik noktalı virgülü makro sağlar; C <code>return 10;;</code> olur, fazladan boş bir deyim, bu da geçerlidir. Makrolar dizgi sabitlerinin içinde hiçbir zaman değiştirilmez; D LIMIT sözcüğünü yazdırır. Çözüm <code>#define LIMIT 10</code> ya da daha iyisi bir <code>const</code> veya <code>enum</code> sabitidir.'),

    dict(kind='output', title='Dizgiye Çevirme, Yapıştırma ve Önceden Tanımlı Adlar',
         q='Program <code>-std=c17</code> ile derleniyor. Ne yazdırır?',
         code=r'''#include <stdio.h>

#define STR(x) #x
#define CAT(a, b) a ## b
#define SHOW(e) printf("%s = %d\n", #e, (e))

int main(void)
{
    int width = 4, height = 3;
    int CAT(are, a) = width * height;

    SHOW(width + height * 2);
    SHOW(area);
    printf("%s\n", STR(CAT(x, y)));
    printf("%s %ld\n", __func__, (long)__STDC_VERSION__);
    return 0;
}
''',
         answer='<pre>width + height * 2 = 10\narea = 12\nCAT(x, y)\nmain 201710\n</pre><p><code>#e</code> argüman metnini bir dizgi sabitine çevirir; böylece <code>SHOW</code> değerlendirdiği ifadeyi de yazdırır. TRACE makrosunun fikri budur. <code>##</code> iki simgeyi tek simgede birleştirir; <code>CAT(are, a)</code> <code>area</code> adlı bir değişken bildirir. <code>#</code>\'in argümanı önce makro açılımından geçmez; bu yüzden <code>STR(CAT(x, y))</code> "CAT(x, y)" metnini verir. <code>__func__</code> içinde bulunulan fonksiyonun adıdır; <code>__STDC_VERSION__</code> C17 için 201710L\'dir.</p>'),

    dict(kind='output', title='Koşullu Derleme ve do-while(0)',
         q='<code>DEBUG</code> tanımlı değil. Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

#define LEVEL 2
#define RESET(a, b) a = 0; b = 0
#define RESET_OK(a, b) do { a = 0; b = 0; } while (0)

int main(void)
{
#if LEVEL >= 2
    puts("verbose");
#elif LEVEL == 1
    puts("normal");
#endif
#ifdef DEBUG
    puts("debug build");
#endif
    int x = 5, y = 7, flag = 0;
    if (flag) RESET(x, y);
    printf("%d %d\n", x, y);
    x = 5, y = 7;
    if (flag) RESET_OK(x, y);
    printf("%d %d\n", x, y);
    return 0;
}
''',
         answer='<pre>verbose\n5 0\n5 7\n</pre><p><code>#if</code> tamsayı ifadesini önişleme sırasında değerlendirir ve yalnızca ilk doğru dalı bırakır; makro tanımlı olmadığından <code>#ifdef DEBUG</code> bloğu silinir (<code>-DDEBUG</code> seçeneği onu eklerdi). <code>RESET</code> iki deyime açılır ve <code>if</code> yalnızca ilkini denetler; bu yüzden <code>b = 0</code> her zaman çalışır ve <code>y</code> 0 olur. Gövdeyi <code>do { … } while (0)</code> içine almak onu, olağan noktalı virgülü de gerektiren tek bir deyim yapar.</p>'),

    dict(kind='classic', title='Dosyalar Arasında Paylaşılan Değişken',
         q='Birkaç kaynak dosya program genelindeki tek bir <code>verbose</code> ayarını okuyup yazmalı ve <code>void set_verbose(int level)</code> fonksiyonunu çağırmalı. <code>config.h</code> ve <code>config.c</code> dosyalarını doğru biçimde yazın ve her satırın ne sağladığını söyleyin.',
         answer='<pre>/* config.h */\n#ifndef CONFIG_H\n#define CONFIG_H\n\nextern int verbose;            /* declaration: it exists somewhere */\nvoid set_verbose(int level);   /* declaration of the function      */\n\n#endif /* CONFIG_H */\n\n/* config.c */\n#include "config.h"\n\nint verbose = 0;               /* the one definition */\n\nstatic int clamp(int v)        /* helper: internal linkage */\n{\n    return v &lt; 0 ? 0 : v &gt; 3 ? 3 : v;\n}\n\nvoid set_verbose(int level)\n{\n    verbose = clamp(level);\n}</pre><p>Dâhil etme koruması aynı çeviri birimi içinde ikinci içe almayı engeller. Başlık değişkeni <code>extern</code> ile yalnızca <em>bildirir</em>; onu içe alan her dosya aynı nesneye başvurur. Tek bir kaynak dosya onu <em>tanımlar</em>; bağlayıcı her dosya için bir tanım yerine tek bir tanım bulur. <code>config.c</code> kendi başlığını içe alır; böylece derleyici bildirimlerle tanımların uyuştuğunu denetler. Yardımcı fonksiyon arayüzün parçası olmadığı için <code>static</code>\'tir.</p>'),

    dict(kind='classic', title='Opak Bir Yığın Tasarlamak',
         q='Düzeni çağıranlardan tümüyle gizlenmiş bir <code>int</code> yığınının başlık dosyasını yazın. Sonra bir çağıranın artık neyi yapamadığını, kütüphane yazarının ne kazandığını ve bunun bedelini söyleyin.',
         answer='<pre>/* stack.h */\n#ifndef STACK_H\n#define STACK_H\n#include &lt;stdbool.h&gt;\n#include &lt;stddef.h&gt;\n\ntypedef struct Stack Stack;          /* incomplete type */\n\nStack *stack_create(void);           /* NULL on failure */\nvoid   stack_destroy(Stack *s);      /* NULL is allowed */\nbool   stack_push(Stack *s, int value);\nbool   stack_pop(Stack *s, int *out);\nsize_t stack_size(const Stack *s);\n\n#endif</pre><p><code>struct Stack { … };</code> tanımı yalnızca <code>stack.c</code> içinde bulunur. Bir çağıran <code>Stack *</code> tutup aktarabilir, ama bir <code>Stack</code> değişkeni bildiremez, ona <code>sizeof</code> uygulayamaz ve bir üyesine erişemez; eksik bir tür üzerinde bunlar derleme hatasıdır.</p><p>Kazanç: yazar gösterimi (dizi, bağlı liste, ek alanlar) çağıranları bozmadan, hatta yeniden derletmeden değiştirebilir ve değişmezler dışarıdan bozulamaz. Bedel: her nesne bir oluşturma fonksiyonuyla (çoğunlukla yığın bellekte) ayrılır, her erişim dosyalar arasında satır içine alınamayan bir fonksiyon çağrısıdır ve çağıranlar <code>stack_destroy</code> çağırmayı unutmamalıdır.</p>'),

    dict(kind='classic', title='Makro mu Satır İçi Fonksiyon mu',
         q='<code>#define MAX(a, b) ((a) &gt; (b) ? (a) : (b))</code> makrosunu <code>int</code> için bir fonksiyonla değiştirin. Fonksiyonun makronun hangi sorununu giderdiğini, hangisini parantezlerin zaten çözdüğünü ve makronun yapıp fonksiyonun yapamadığı şeyi açıklayın.',
         answer='<pre>static inline int max_int(int a, int b)\n{\n    return a &gt; b ? a : b;\n}</pre><p>Birkaç dosya gerekiyorsa onu bir başlığa koyun; <code>static inline</code> her dosyanın çoklu tanım hatası olmadan kendi kopyasına sahip olmasını sağlar ve derleyici onu <code>-O2</code>\'de satır içine alabilir, yani maliyeti yoktur.</p><p>Parantezler <b>işleç önceliğini</b> zaten çözer: <code>MAX(x, y) + 1</code> ve <code>a &amp; b</code> gibi argümanlar doğru gruplanır. <b>Çifte değerlendirmeyi</b> ise çözemezler: seçilen argüman açılımda iki kez geçer; <code>MAX(i++, j)</code> büyük olduğunda <code>i</code>\'yi iki kez artırır, <code>MAX(f(), g())</code> fonksiyonlardan birini iki kez çağırır. Fonksiyon her argümanı tam bir kez değerlendirir ve parametrelerinin türleri denetlenir.</p><p>Kaybedilen şey genelliktir: makro <code>int</code>, <code>double</code> ve işaretçiler için aynı biçimde çalışır; fonksiyon ise her tür için ayrı bir sürüm ister (ya da aralarından seçmek için C11\'deki <code>_Generic</code>).</p>'),
]
