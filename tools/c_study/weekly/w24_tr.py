# Study questions for "Programming with C", week 24 (Turkish edition).
# The first entries are copied unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=24,
        title='Döngü İçinde Yeniden Tohumlama',
        q='Bu kodun tipik belirtisi nedir?',
        code='for (int i = 0; i < 5; i++) {\n    srand((unsigned)time(NULL));\n    printf("%d ", rand() % 6 + 1);\n}',
        options=['Aynı sayı beş kez yazdırılır: her çağrı diziyi baştan başlatır',
 'Sayılar düzenli olarak artar, çünkü time(NULL) her saniye bir artar',
 'Beş farklı sayı yazdırılır, çünkü her tohum yeni bir dizi verir',
 'Program çöker, çünkü srand her süreçte yalnızca bir kez çağrılabilir'],
        ok=0,
        why='A: <code>srand</code> üreteci tohumun belirlediği sabit bir duruma sıfırlar ve <code>time(NULL)</code> yalnızca saniyede bir değişir; bu yüzden bir saniye içinde her tur aynı diziyi başlatır ve ilk değerini alır. Tohumu yalnızca bir kez, program başında verin.',
    ),

    dict(kind='mc', title='sqrt İçin Tanımsız Başvuru',
         q='Linux\'ta <code>gcc -std=c17 prog.c -o prog</code>, <code>prog.c</code> <code>&lt;math.h&gt;</code> başlığını içe aldığı hâlde <code>undefined reference to `sqrt\'</code> hatasıyla duruyor. Eksik olan nedir?',
         options=['sqrt için bir prototip, çünkü başlık dosyanın içinde fazla geç içe alınmıştır',
                  'Matematik kütüphanesi: komut satırında kaynak dosyalardan sonra <code>-lm</code>',
                  '<code>-std=gnu17</code> seçeneği, çünkü katı C17 kipi sqrt bildirimini gizler',
                  'Argümanda double\'a dönüştürme, çünkü sqrt int türünde bir değeri reddeder'],
         ok=1,
         why='B: "undefined reference" bağlayıcıdan gelir. Başlık derleyiciye bildirimi verdi, bu yüzden çağrı derlendi; <code>sqrt</code>\'ın gövdesi ise ayrı bir matematik kütüphanesindedir ve bağlayıcı onu ancak <code>-lm</code> ile söylendiğinde arar. Eksik prototip ya da yanlış argüman türü, satır numarası olan bir derleyici iletisi olurdu, bağlayıcı hatası değil.'),

    dict(kind='mc', title='Bekleyen Bir Programı Ölçmek',
         q='Bir program on saniye boyunca bir ağ okumasında bekliyor ve neredeyse hiç hesap yapmıyor. Bu beklemenin çevresinde <code>(double)(clock() - start) / CLOCKS_PER_SEC</code> ne bildirir?',
         options=['Yaklaşık on saniye, yani bu arada geçen duvar saati süresini',
                  'Sıfıra yakın, çünkü clock yalnızca kullanılan işlemci zamanını ölçer',
                  'Negatif bir sayı, çünkü bekleme sırasında saat geriye doğru işler',
                  'Tam sıfır, çünkü clock program çıkana kadar durdurulmuştur'],
         ok=1,
         why='B: <code>clock</code> programın harcadığı işlemci zamanını ölçer ve bekleyen bir program neredeyse hiç işlemci zamanı harcamaz. Geçen süre için tam saniyelerde <code>time</code>/<code>difftime</code>, kesin aralıklar için POSIX <code>clock_gettime(CLOCK_MONOTONIC, …)</code> kullanılır. clock geriye işlemez ve durmaz; program çalışmadığı sürece ilerlemez.'),

    dict(kind='mc', title='Jeton İçin Rastgele Sayılar',
         q='Bir web hizmeti parola sıfırlama jetonlarını, bir kez <code>srand((unsigned)time(NULL))</code> ile tohumlanmış <code>rand()</code> ile üretiyor. Asıl sorun nedir?',
         options=['Tohum çok küçüktür; 64 bitlik bir tohum jetonları güvenli yapardı',
                  'Bir kez tohumlamak yanlıştır; her jetondan önce yeniden tohumlanmalıdır',
                  'Jetonlar tahmin edilebilir, çünkü rand güvenli bir üreteç değildir',
                  'rand() % n yanlıdır ve düzeltilmeye değer tek zayıflık budur'],
         ok=2,
         why='C: <code>rand</code> basit ve belirlenimci bir üreteçtir; tohumu (burada aşağı yukarı başlama zamanını) bilen ya da tahmin eden veya birkaç çıktıyı gören biri gerisini hesaplayabilir. Daha büyük bir tohum ya da daha sık tohumlama bunu değiştirmez; modülo yanlılığı bunun yanında önemsizdir. Jetonlar, anahtarlar ve parolalar için işletim sisteminin rastgele sayı kaynağı kullanılmalıdır.'),

    dict(kind='output', title='Yuvarlama Fonksiyonları',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <math.h>

int main(void)
{
    printf("%g %g %g\n", round(2.5), round(-2.5), trunc(-2.7));
    printf("%g %g\n", floor(-2.5), ceil(-2.5));
    printf("%g %g\n", fmod(7.5, 2.0), fmod(-7.5, 2.0));
    printf("%g %g\n", fabs(-3.25), hypot(3.0, 4.0));
    printf("%g\n", pow(2.0, 10.0));
    return 0;
}
''',
         answer='<pre>3 -3 -2\n-3 -2\n1.5 -1.5\n3.25 5\n1024\n</pre><p><code>round</code> yarımları sıfırdan uzağa yuvarlar: 2.5 için 3, -2.5 için -3 verir. <code>trunc</code> kesirli kısmı sıfıra doğru atar. <code>floor</code> aşağı, <code>ceil</code> yukarı yuvarlar; negatif sayılarda bu -3 ve -2 demektir. <code>fmod</code> kayan noktalı kalandır ve işaretini ilk işlenenden alır; <code>%</code> double üzerinde çalışmadığı için bu fonksiyon gerekir. <code>hypot(3, 4)</code> hipotenüstür, yani 5. Linux\'ta program <code>-lm</code> ile bağlanmalıdır.</p>'),

    dict(kind='output', title='Tekrarlanabilir Bir Dizi',
         q='<code>rand</code>\'ın döndürdüğü değerler kütüphaneden kütüphaneye değişir; bu yüzden program yalnızca karşılaştırmaları yazdırır. Ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static int uniform(int n)
{
    int limit = RAND_MAX - (RAND_MAX % n);
    int value;
    do value = rand(); while (value >= limit);
    return value % n;
}

int main(void)
{
    int a[5], b[5], same = 1, in_range = 1;
    srand(42);
    for (int i = 0; i < 5; i++) a[i] = uniform(6);
    srand(42);
    for (int i = 0; i < 5; i++) b[i] = uniform(6);
    for (int i = 0; i < 5; i++) {
        if (a[i] != b[i]) same = 0;
        if (a[i] < 0 || a[i] > 5) in_range = 0;
    }
    printf("same: %d, in range: %d\n", same, in_range);
    return 0;
}
''',
         answer='<pre>same: 1, in range: 1\n</pre><p><code>srand</code> üreteci tohumun belirlediği bir duruma getirir; bu yüzden iki kez 42 ile tohumlamak tam olarak aynı diziyi yeniden üretir. Rastgele veri kullanan bir test böyle tekrarlanabilir yapılır. <code>uniform</code>, bazı kalanları daha sık yapacak olan aralığın üstündeki değerleri reddeder; ardından <code>value % n</code> her zaman 0 ile n - 1 arasındadır.</p>'),

    dict(kind='output', title='struct tm Alanları',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <time.h>

int main(void)
{
    struct tm t = { 0 };
    char buf[32];

    t.tm_year = 125;          /* years since 1900 */
    t.tm_mon  = 2;            /* months since January */
    t.tm_mday = 9;
    t.tm_hour = 14;
    t.tm_min  = 5;
    printf("%d %d\n", t.tm_year, t.tm_mon);
    printf("%d-%02d-%02d\n", t.tm_year + 1900, t.tm_mon + 1,
           t.tm_mday);
    strftime(buf, sizeof buf, "%Y-%m-%d %H:%M", &t);
    printf("%s\n", buf);
    return 0;
}
''',
         answer='<pre>125 2\n2025-03-09\n2025-03-09 14:05\n</pre><p><code>tm_year</code> yılları 1900\'den, <code>tm_mon</code> ayları 0\'dan sayar; bu yüzden ham hâlleri 125 ve 2 olarak yazdırılır. Takvim değerleri için 1900 ve 1 eklenir. <code>strftime</code> bu dönüşümü kendisi yapar; sınırlı bir tamponla birlikte bir tarihi göstermek için biçimlendirmenin güvenli yoludur.</p>'),

    dict(kind='classic', title='Başlık ve Kütüphane',
         q='<code>#include &lt;math.h&gt;</code> neden <code>sqrt(x)</code>\'in derlenmesini sağlar, ama programın <code>-lm</code> olmadan bağlanmasını sağlamaz? Cevabınızı derleme aşamalarıyla ilişkilendirin.',
         answer='<p>Önişlemci başlığı kaynağın içine yapıştırır. Başlıkta yalnızca <code>double sqrt(double);</code> gibi bildirimler vardır; derleyici çağrıyı denetleyebilir ve <code>sqrt</code> adlı bir simgeyi çağıran bir komut üretir. Nesne dosyası bu simgeyi tanımsız olarak kaydeder.</p><p><code>sqrt</code>\'ın makine kodu bir tanımdır ve Linux\'ta ayrı bir matematik kütüphanesinde, <code>libm</code>\'de durur. Bağlayıcı tanımsız simgeleri yalnızca nesne dosyalarından ve aramasının söylendiği kütüphanelerden çözer; C kütüphanesi varsayılan olarak aranır, matematik kütüphanesi aranmaz. <code>-lm</code> yoksa <code>sqrt</code>\'ı tanımlayan bir şey bulunamaz ve bağlayıcı "undefined reference" bildirir. <code>-lm</code>\'i kaynak ya da nesne dosyalarından sonra yazın, çünkü bağlayıcı bir kütüphanede yalnızca o ana kadar eksik olduğu bilinen simgeleri arar.</p>'),

    dict(kind='classic', title='Modülo Yanlılığını Gidermek',
         q='<code>RAND_MAX + 1</code>, <code>n</code>\'nin katı değilken <code>rand() % n</code>\'nin neden yanlı olduğunu küçük bir örnekle açıklayın ve 0 ile n - 1 arasında yansız bir değer döndüren bir fonksiyon yazın.',
         answer='<p><code>rand</code>\'ın 0–9 arasında (on değer) döndürdüğünü ve n\'nin 4 olduğunu düşünün. 0–9\'un kalanları 0,1,2,3,0,1,2,3,0,1\'dir: 0 ve 1 sonuçları üç kez, 2 ve 3 yalnızca iki kez çıkar. Aralığın üstünde tam bir n\'lik blok dolduramayan değerler küçük kalanlara düşer. Gerçek <code>RAND_MAX</code> iki milyar civarında ve n küçükken yanlılık çok küçüktür; n büyükken öyle değildir.</p><pre>int uniform(int n)\n{\n    int limit = RAND_MAX - (RAND_MAX % n);\n    int value;\n    do {\n        value = rand();\n    } while (value &gt;= limit);\n    return value % n;\n}</pre><p><code>limit</code> ve üstündeki değerler reddedilip yeniden çekilir; böylece kabul edilen aralık tam sayıda n\'lik bloktan oluşur ve her kalan eşit olasılıkla çıkar.</p>'),

    dict(kind='classic', title='Doğru Saati Seçmek',
         q='Her iş için hangi olanağı kullanacağınızı ve nedenini söyleyin: (a) bir hesaplamanın kullandığı işlemci zamanı, (b) bir diski beklemeyi de içeren bir başarım ölçümünün süresi, (c) bir rapor başlığı için bugünün tarihi. Duvar saati (b) için neden kötü bir seçimdir?',
         answer='<p>(a) <code>CLOCKS_PER_SEC</code>\'e bölünmüş <code>clock()</code>: bu programın harcadığı işlemci zamanını ölçer.</p><p>(b) <code>clock_gettime(CLOCK_MONOTONIC, …)</code> (POSIX), tam saniyeler yetiyorsa <code>difftime</code> ile <code>time</code>. Bekleme süresi de sayılmalıdır; işlemci zamanı onu olduğundan az gösterir.</p><p>(c) <code>time(NULL)</code>, ardından <code>localtime</code> ve sınırlı bir tampona <code>strftime</code>. <code>localtime</code> bir sonraki çağrının üzerine yazdığı statik bir tampon döndürdüğü için <code>struct tm</code>\'i kopyalayın ya da <code>localtime_r</code> kullanın.</p><p>Duvar saati program çalışırken ayarlanabilir, örneğin sistem saatini eşitlediğinde; onunla ölçülen bir aralık ileri sıçrayabilir, hatta negatif çıkabilir. Monoton saat yalnızca ileri gider.</p>'),
]
