# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=7, title='Tür Dönüşümü Nereye Konur',
         q='<code>int total = 7, count = 2;</code> iken hangi ifade 3.5 değerini verir?',
         options=['<code>(double)(total / count)</code>',
                  '<code>(double)total / count</code>',
                  '<code>(total / count) + 0.0</code>',
                  '<code>(int)(total / count) * 1.0</code>'],
         ok=1,
         why='B: tür dönüşümü önce <code>total</code>\'a uygulanır; böylece bölme double bölü int olur ve kayan noktayla yapılır. Diğer üçünde <code>total / count</code> 3.5\'i zaten 3\'e kırpmış bir tam sayı bölmesidir, sonradan genişletmek yalnızca 3.0 verir.'),

    dict(kind='output', week=7, title='Şaşırtan Dönüşümler',
         q='Bu program ne yazdırır? (Derleyici işaretli/işaretsiz karşılaştırma için uyarabilir; çıktı yine de tamamen tanımlıdır.)',
         code=r'''#include <stdio.h>

int main(void)
{
    int a = -1;
    unsigned b = 1;
    printf("%d\n", a < b);
    printf("%d\n", a < (int)b);

    char x = 100, y = 100;
    int sum = x + y;
    printf("%d\n", sum);

    printf("%d %d\n", (int)3.99, (int)-3.99);

    int total = 7, count = 2;
    printf("%.1f %.1f\n", (double)total / count, (double)(total / count));

    size_t n = 0;
    printf("%d\n", n - 1 > 5);
    return 0;
}''',
         answer='<pre>0\n1\n200\n3 -3\n3.5 3.0\n1</pre><p><code>a &lt; b</code> içinde <code>int</code> olan -1 işaretsize çevrilir ve çok büyük bir değer olur, bu yüzden sonuç 0\'dır; <code>b</code>\'yi <code>int</code>\'e dönüştürmek karşılaştırmayı işaretli yapar ve 1 verir. İki <code>char</code> değeri <code>int</code>\'e yükseltilir, dolayısıyla toplam 200\'dür. Bir <code>double</code> değeri <code>int</code>\'e dönüştürmek sıfıra doğru kırpar. <code>(double)total / count</code> 3.5 verir, ama <code>(double)(total / count)</code> zaten kırpılmış 3\'ü genişletir. Son olarak <code>n - 1</code> en büyük <code>size_t</code> değerine sarar ve bu 5\'ten büyüktür.</p>'),

    dict(kind='mc', title='Karakter Sabitinin Türü',
         q='C\'de <code>sizeof(\'A\')</code> nedir?',
         options=['1; <code>\'A\'</code> tek bir <code>char</code>\'dır',
                  '<code>sizeof(int)</code>; <code>\'A\'</code>\'nın türü <code>int</code>\'tir',
                  '2; sabit bir sonlandırıcı da saklar',
                  'Düz <code>char</code>\'ın işaretli olup olmadığına bağlıdır'],
         ok=1,
         why='B: C\'de <code>\'A\'</code> gibi bir karakter sabitinin türü <code>int</code>\'tir; bu yüzden boyutu bir <code>int</code>\'in boyutudur, tipik olarak 4. Bu, sabitin <code>char</code> olduğu C++\'tan farklıdır. <code>\'\\0\'</code> sonlandırıcısını yalnızca dizgi sabitleri taşır; <code>sizeof(char)</code> ise tanım gereği 1\'dir.'),

    dict(kind='mc', title='Verideki Bir NaN',
         q='Bir <code>double</code> dizisinde bir NaN var. <code>x</code> bu NaN, <code>y</code> 1.0 iken <code>x &lt; y</code>, <code>x &gt; y</code> ve <code>x == y</code> ne verir?',
         options=['1, 0 ve 0; NaN her sayıdan önce sıralanır',
                  '0, 1 ve 0; NaN sonsuz gibi davranır',
                  '0, 0 ve 0; NaN ile her karşılaştırma yanlıştır',
                  'Karşılaştırmalar tanımsızdır ve programı çökertebilir'],
         ok=2,
         why='C: NaN içeren her sıralama karşılaştırması ve <code>==</code> yanlıştır; yalnızca <code>!=</code> doğrudur. NaN kendisine bile eşit değildir; <code>x != x</code> sınamasının onu yakalamasının nedeni budur. Sıralama algoritması küçük, büyük ya da eşit durumlarından birinin geçerli olduğunu varsayar; bu yüzden tek bir NaN bütün sonucu bozabilir. Bu değerler <code>isnan</code> ile sınanıp önceden ayıklanmalıdır.'),

    dict(kind='mc', title='Her Zaman Doğru Olan Denetim',
         q='<code>strlen(s) - 1 &gt;= 0</code> koşulu, <code>s</code> boş dizgi olduğunda bile neden doğrudur?',
         options=['<code>strlen</code> sonlandırıcıyı da sayar, bu yüzden hiç 0 döndürmez',
                  'Sonuç <code>size_t</code> türündedir ve işaretsiz bir değer hiç negatif olmaz',
                  'Derleyici karşılaştırmadan önce -1\'i yukarı, 0\'a yuvarlar',
                  'Karşılaştırma <code>double</code> türünde yapılır, -1 de 0.0 olur'],
         ok=1,
         why='B: <code>strlen</code> işaretsiz bir tür olan <code>size_t</code> döndürür. Boş dizgi için 0 döndürür; işaretsiz aritmetikte <code>0 - 1</code> en büyük <code>size_t</code> değerine sarar ve bu değer elbette 0\'dan büyük ya da ona eşittir. Karşılaştırma her zaman doğrudur ve <code>-Wextra</code> bunu bildirebilir. Çıkarmak yerine sınama yeniden düzenlenmelidir, örneğin <code>strlen(s) &gt;= 1</code>.'),

    dict(kind='output', title='Olağan Aritmetik Dönüşümler',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <limits.h>

int main(void)
{
    int i = 3;
    double d = 2.0;
    printf("%d %g %g %d\n", i / 2, i / 2.0, i / d, (i + 1) / 2);
    printf("%g\n", 5 / 2 + 0.5);
    unsigned u = 0;
    printf("%d\n", u - 1 == UINT_MAX);
    printf("%d\n", (unsigned char)300);
    printf("%d %d\n", (int)2.5, (int)-2.5);
    short s = 1000;
    printf("%d\n", s * s);
    return 0;
}''',
         answer='<pre>1 1.5 1.5 2\n2.5\n1\n44\n2 -2\n1000000</pre><p>İki işlenen de tam sayıysa bölme tam sayı bölmesidir: 3 / 2, 1; 4 / 2, 2\'dir. İşlenenlerden biri <code>double</code> ise öteki ona dönüştürülür ve sonuç 1.5 olur. <code>5 / 2 + 0.5</code> ifadesinde önce tam sayı bölmesi yapılır (2); yalnızca toplama <code>double</code> türünde yapılır. İşaretsiz aritmetik sarar; bu yüzden <code>0u - 1</code>, <code>UINT_MAX</code>\'tır. 300\'ü <code>unsigned char</code>\'a dönüştürmek değeri 256\'ya göre kalanıyla, yani 44 olarak tutar. <code>double</code>\'dan <code>int</code>\'e dönüştürme sıfıra doğru keser. İki <code>short</code> işlenen çarpmadan önce <code>int</code>\'e yükseltilir; bu yüzden çarpım <code>short</code> aralığıyla sınırlı değildir.</p>'),

    dict(kind='output', title='Double Değerleri Karşılaştırmak',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static double abs_diff(double a, double b)
{
    return a > b ? a - b : b - a;
}

int main(void)
{
    double sum = 0.0;
    int cents = 0;
    for (int i = 0; i < 10; i++) {
        sum += 0.1;
        cents += 10;
    }
    printf("%d %.2f\n", sum == 1.0, sum);
    printf("%d\n", abs_diff(sum, 1.0) < 1e-9);
    printf("%d.%02d\n", cents / 100, cents % 100);
    double zero = 0.0;
    double nan_value = zero / zero;
    printf("%d %d\n", nan_value == nan_value, nan_value != nan_value);
    return 0;
}''',
         answer='<pre>0 1.00\n1\n1.00\n0 1</pre><p>0.1\'in tam bir ikili gösterimi yoktur ve on toplamanın her biri yuvarlama yapar; bu yüzden <code>sum</code> 1.0\'ın biraz altında kalır. <code>==</code> sınaması başarısız olur, ama <code>%.2f</code> değeri gösterim için 1.00\'a yuvarlar. 1.0\'dan fark 1e-9\'dan çok küçüktür; bu yüzden tolerans sınaması başarılı olur. Tam sayı kuruşlarla saymak kesindir; paranın küçük birimlerle saklanmasının nedeni budur. <code>0.0 / 0.0</code> NaN\'dır ve NaN kendisine eşit değildir.</p>'),

    dict(kind='classic', title='Hatayı Gizleyen Cast',
         q='<code>int</code>\'ten <code>short</code>\'a dönüşümle ilgili bir uyarı <code>short s = (short)reading;</code> yazılarak susturuluyor. Cast\'in gerçekte ne yaptığını ve bunun neden alarmı sökülmüş bir hata olduğunu açıklayın. Cast dürüst olacak biçimde yeniden yazın ve cast\'in doğru araç olduğu iki durum verin.',
         answer='<p>Cast değeri sığdırmaz; yalnızca derleyiciye yakınmamasını söyler. <code>reading</code>, <code>short</code> aralığının dışındaysa üst bitler atılır ve sonuç gerçekleştirime bağlıdır; 40000 değerindeki bir okuma sessizce negatif bir sayıya dönüşebilir. Soruna işaret edecek uyarı ortadan kalkmıştır, ama sorun yerinde durmaktadır.</p><p>Önce aralık denetlenmelidir; böylece cast yalnızca zaten doğrulanmış olanı söyler:</p><pre>if (reading &gt;= SHRT_MIN &amp;&amp; reading &lt;= SHRT_MAX) {\n    short s = (short)reading;\n    /* use s */\n} else {\n    /* report the out-of-range value */\n}</pre><p>Cast, <code>(double)total / count</code>\'ta olduğu gibi kayan noktalı bölmeyi zorlamak için; <code>printf("%f")</code>\'ten önce <code>(double)x</code> gibi, değişken argümanlı bir fonksiyonun beklediği türe uymak için; ve yukarıdaki gibi aralığı önceden denetlenmiş bir değeri dönüştürmek için doğrudur. Bir cast\'in neden doğru olduğu yüksek sesle söylenemiyorsa büyük olasılıkla bir hatayı gizliyordur.</p>'),

    dict(kind='classic', title='Bitmeyen Döngü',
         q='Bu döngü her karakteri bir sonrakiyle karşılaştırmak için yazılmış. Çoğu dizgide çalışıyor, ama boş dizgide (neredeyse) sonsuza dek sürüyor. Nedenini adım adım açıklayın ve iki ayrı yolla düzeltin.',
         code=r'''size_t length = strlen(text);
for (size_t i = 0; i < length - 1; i++) {
    if (text[i] == text[i + 1]) {
        count++;
    }
}''',
         answer='<p>Boş dizgide <code>length</code> 0\'dır. <code>length</code> ve 1, işaretsiz bir tür olan <code>size_t</code>\'ye dönüştürülür; bu yüzden <code>length - 1</code> -1 vermez: işaretsiz aritmetik sarar ve sonuç, 64 bitlik bir makinede yaklaşık 1,8e19 olan <code>SIZE_MAX</code>\'tır. <code>i &lt; SIZE_MAX</code> koşulu doğru kalır ve döngü dizginin sonunun çok ötesini okur.</p><p>1. çözüm: koşulu, hiçbir şey çıkarılmayacak biçimde yeniden düzenlemek: <code>for (size_t i = 0; i + 1 &lt; length; i++)</code>. Uzunluk 0 iken <code>1 &lt; 0</code> sınaması hemen yanlış olur.</p><p>2. çözüm: döngüyü korumak: özgün döngüyü <code>if (length &gt;= 2) { ... }</code> içine almak ya da dizini 1\'den başlatıp <code>i &lt; length</code> iken <code>text[i - 1]</code> ile <code>text[i]</code>\'yi karşılaştırmak. Genel kural: işaretsiz türlü ifadelerde çıkarmak yerine öteki tarafa ekleyin.</p>'),

    dict(kind='classic', title='Ölçeklenen Tolerans',
         q='<code>fabs(a - b) &lt; 1e-9</code> sınamasının iki double değeri karşılaştırmanın neden genel bir yolu olmadığını açıklayın. Toleransı değerlerle birlikte ölçeklenen bir <code>bool nearly_equal(double a, double b, double relative)</code> fonksiyonu yazın ve her adımı açıklayın.',
         answer='<p>Gösterilebilen komşu double değerler arasındaki aralık, sayıların büyüklüğüyle birlikte büyür. 1e15 dolayında bu aralık zaten 1e-9\'dan büyüktür; aynı hesabın iki farklı sonucu hiçbir zaman eşit çıkmaz. 1e-15 dolayında ise değerlerin kendisi 1e-9\'dan küçüktür; neredeyse her çift eşit çıkar. Sabit bir mutlak tolerans yalnızca 1 dolayındaki değerler için doğrudur.</p><pre>#include &lt;math.h&gt;\n#include &lt;float.h&gt;\n#include &lt;stdbool.h&gt;\n\nbool nearly_equal(double a, double b, double relative)\n{\n    double diff = fabs(a - b);\n    if (diff &lt;= DBL_EPSILON) {\n        return true;\n    }\n    double scale = fmax(fabs(a), fabs(b));\n    return diff &lt;= relative * scale;\n}</pre><p>İlk sınama eşit değerleri ve ikisi de sıfıra çok yakın olan değerleri karşılar; bu durumda göreli bir sınama başarısız olurdu. Aksi hâlde izin verilen fark, büyük olan mutlak değerin <code>relative</code> katıdır; böylece tolerans sayılarla birlikte büyür ve küçülür. <code>relative</code> soruna ilişkin bir karardır: birkaç işlemden sonra yaklaşık 1e-9, uzun bir birikimden sonra daha büyük. <code>-lm</code> ile bağlanmalıdır.</p>'),
]
