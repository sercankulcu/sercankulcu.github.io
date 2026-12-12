# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=5, title='Hiç Bitmeyen Geri Sayım',
         q='Bu döngünün nesi yanlış?',
         code=r'''size_t n = 3;
for (size_t i = n - 1; i >= 0; i--) {
    printf("%zu ", i);
}''',
         options=['Yanlış bir şey yok; 2 1 0 yazar ve düzgünce durur',
                  'Derlenmez, çünkü size_t türü eksiltme işlecini kabul etmez',
                  '3 2 1 yazar, çünkü başlangıç değeri burada bir eksik verilmiştir',
                  'İşaretsizde <code>i &gt;= 0</code> hep doğrudur, döngü hiç bitmez'],
         ok=3,
         why='D: <code>size_t</code> işaretsizdir, yani her değer en az 0\'dır. <code>i</code> 0 iken <code>i--</code> en büyük <code>size_t</code> değerine sarar ve döngü sürer. Yukarı doğru sayın, işaretli bir tür kullanın ya da koşulu yeniden kurun; örneğin <code>for (size_t i = n; i-- &gt; 0; )</code>.'),

    dict(kind='mc', title='İlklendirilmemiş Yerel Değişken Ne Tutar',
         q='Bir fonksiyon <code>int count;</code> bildiriyor ve ona hiçbir şey atamadan değerini yazdırıyor. C standardı ne der?',
         options=['<code>count</code>, her değişken gibi, kesinlikle 0 değerindedir',
                  '<code>count</code>\'u okumak tanımsızdır; bellekte ne varsa onu tutar',
                  '<code>count</code>, her çalıştırmada değişen rastgele bir sayı tutar',
                  '<code>count</code> ilklendirilmeden program hiç derlenmez'],
         ok=1,
         why='B: C yerel değişkenleri sıfırlamaz. Baytlar o bellek bölgesinin daha önceki kullanımından kalmadır ve onları okumak tanımsız davranıştır. Değer yararlı bir anlamda rastgele de değildir: geliştirme sırasında çoğu zaman rastlantıyla 0 olur ve hatanın gizlenmesinin nedeni budur. Derleyici uyarabilir ama kodu kabul etmek zorundadır. Her değişken bildirildiği yerde ilklendirilmelidir.'),

    dict(kind='mc', title='Bir Boyutu Yazdırmak',
         q='Hangi çağrı <code>sizeof(double)</code> sonucunu her platformda doğru yazdırır?',
         options=['<code>printf("%d\\n", sizeof(double));</code>',
                  '<code>printf("%u\\n", sizeof(double));</code>',
                  '<code>printf("%zu\\n", sizeof(double));</code>',
                  '<code>printf("%f\\n", sizeof(double));</code>'],
         ok=2,
         why='C: <code>sizeof</code> bir <code>size_t</code> değeri verir; bu, 64 bitlik bir makinede tipik olarak 64 bit olan işaretsiz bir türdür ve belirteci <code>%zu</code>\'dur. <code>%d</code> ve <code>%u</code> 32 bitlik bir <code>int</code> ya da <code>unsigned</code> bekler; bu yüzden biçim uyuşmazlığıdır ve tanımsız davranıştır. <code>%f</code> ise bir <code>double</code> bekler.'),

    dict(kind='mc', title='Kullanılabilecek Geçerli Bir Ad',
         q='Bunlardan hangisi geçerli bir tanımlayıcıdır ve kendi değişkeniniz için güvenle de seçilebilir?',
         options=['<code>2nd_student</code>',
                  '<code>student-count</code>',
                  '<code>student_count</code>',
                  '<code>_Student_count</code>'],
         ok=2,
         why='C: adlar harf, rakam ve alt çizgi içerebilir ve rakamla başlayamaz; bu yüzden <code>2nd_student</code> geçersizdir. <code>student-count</code> tek bir ad değil, iki adın farkıdır. <code>_Student_count</code> sözdizimi bakımından geçerlidir, ama alt çizgi ve büyük harfle başlayan adlar gerçekleştirime ayrılmıştır; bu tür adlar uydurulmamalıdır.'),

    dict(kind='output', title='Bir Sabit Değerin Türü',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("%d %g\n", 1 / 2, 1.0 / 2);
    printf("%d %d\n", 7 / 2, 7 % 2);
    printf("%g %g\n", 1 / 2 * 4.0, 4.0 * 1 / 2);
    printf("%d %d\n", 052, 0x2A);
    printf("%c%c\n", '\x41', 66);
    return 0;
}''',
         answer='<pre>0 0.5\n3 1\n0 2\n42 42\nAB</pre><p>Aritmetiği sabit değerin türü belirler. <code>1 / 2</code> iki <code>int</code>\'i böler ve 0\'a keser; <code>1.0</code> bir <code>double</code>\'dır, bu yüzden <code>1.0 / 2</code> 0.5 verir. <code>1 / 2 * 4.0</code> ifadesinde önce tam sayı bölmesi yapılır ve 0 verir, çarpım da 0 olur; <code>4.0 * 1 / 2</code> ifadesinde sol kısım zaten <code>double</code>\'dır ve sonuç 2\'dir. <code>052</code> (sekizlik) ve <code>0x2A</code> (onaltılık) ikisi de 42\'dir. <code>\'\\x41\'</code>, kodu 0x41 olan karakterdir, yani A; <code>%c</code> ile yazılan 66 ise B\'dir.</p>'),

    dict(kind='output', title='#define Yalnızca Metindir',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

#define HALF 1/2
#define SQUARE(x) x*x

int main(void)
{
    double x = HALF;
    printf("%g\n", x);
    printf("%d %d\n", SQUARE(5), SQUARE(2+3));
    const double half = 0.5;
    printf("%g\n", half * 10);
    enum { MAX_ITEMS = 4 };
    int items[MAX_ITEMS] = {0};
    printf("%zu\n", sizeof items / sizeof items[0]);
    return 0;
}''',
         answer='<pre>0\n25 11\n5\n4</pre><p>Önişlemci metin yapıştırır. <code>double x = HALF;</code>, <code>double x = 1/2;</code> olur; bu, <code>double</code>\'a dönüşümden önce 0 veren bir tam sayı bölmesidir. <code>SQUARE(2+3)</code>, <code>2+3*2+3</code> olur; sonuç 25 değil 11\'dir. <code>const double</code> gerçek bir türe sahiptir, bu yüzden <code>half * 10</code> 5\'tir. <code>enum</code> sabiti derleme zamanında bilinen bir tam sayıdır ve dizi boyutu olarak kullanılabilir; dizinin 4 elemanı vardır.</p>'),

    dict(kind='output', title='Boyutlar ve Doğruluk Değerleri',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdbool.h>
#include <limits.h>

int main(void)
{
    printf("%zu %zu %zu\n", sizeof(char), sizeof "text", sizeof "");
    bool b = 5;
    bool z = 0;
    printf("%d %d %d\n", b, z, true + true);
    printf("%d %d\n", CHAR_BIT, 10 > 3);
    int count = 7;
    if (count) {
        puts("count is non-zero");
    }
    return 0;
}''',
         answer='<pre>1 5 1\n1 0 2\n8 1\ncount is non-zero</pre><p><code>sizeof(char)</code> tanım gereği 1\'dir. Bir dizgi sabiti, sondaki <code>\'\\0\'</code> karakterini de içeren bir dizidir; bu yüzden <code>"text"</code> 5 bayt, <code>""</code> 1 bayt yer kaplar. Sıfır olmayan her değer <code>bool</code>\'a dönüştürüldüğünde 1 olur. <code>true</code> 1\'dir; bu yüzden <code>true + true</code>, <code>int</code> türünde 2\'dir. <code>CHAR_BIT</code> karşılaşacağınız her makinede 8\'dir ve bir karşılaştırma doğru için 1 verir. Bir koşulda sıfır olmayan her değer doğru sayılır.</p>'),

    dict(kind='classic', title='#define, const ya da enum',
         q='<code>#define MAX_STUDENTS 100</code>, <code>const int max_students = 100;</code> ve <code>enum { MAX_STUDENTS = 100 };</code> tanımlarını karşılaştırın. Her biri için bir türü olup olmadığını, kapsama uyup uymadığını ve sıradan bir dizinin boyutu olarak kullanılıp kullanılamayacağını söyleyin. Vergi oranı gibi tek bir <code>double</code> sabit için hangisini seçerdiniz, neden?',
         answer='<p><code>#define</code>, önişlemcinin yaptığı metin değiştirmedir: türü, belleği ve kapsamı yoktur (tanımdan dosyanın sonuna kadar görünür), hata ayıklayıcıda görünmez ve dizi boyutları ile <code>#if</code> koşulları dahil her yerde kullanılabilir.</p><p><code>const int</code>, gerçek ve salt okunur bir nesnedir: derleyicinin denetlediği bir türü vardır, kapsama uyar ve hata ayıklayıcıda görünür. C\'de sabit ifade sayılmaz; bu yüzden sıradan bir dizinin boyutu ancak C99 değişken uzunluklu dizisi olarak olabilir.</p><p><code>enum</code> sabiti adlandırılmış bir <code>int</code>\'tir: tam sayı olarak tür denetimine girer, kapsama uyar, bellek harcamaz ve dizi boyutu olarak kullanılabilir. Tam sayı olmayan bir değer tutamaz.</p><p>Vergi oranı için <code>const double tax_rate = 0.18;</code> kullanılmalıdır: <code>enum</code> 0.18\'i tutamaz, makro ise türü ve kapsamı yitirir. Birbiriyle ilişkili tam sayı sabitlerinden oluşan bir aile için <code>enum</code> uygundur.</p>'),

    dict(kind='classic', title='Çalıştırmadan Çalıştırmaya Değişen Toplam',
         q='Bu fonksiyon, makineye ve en iyileme düzeyine bağlı olarak bazen doğru toplamı, bazen anlamsız bir değer döndürüyor. Hatayı bulun, fark edilmesinin neden zor olduğunu açıklayın ve düzeltin.',
         code=r'''int sum_scores(const int scores[], int n)
{
    int total;
    for (int i = 0; i < n; i++) {
        total += scores[i];
    }
    return total;
}''',
         answer='<p><code>total</code> hiç ilklendirilmemiştir. C yerel değişkenleri sıfırlamaz; bu yüzden ilk <code>+=</code> o konumda ne bayt varsa onu okur ve bu tanımsız davranıştır. Geliştirme sırasında bu baytlar çoğu zaman rastlantıyla 0 olur ve fonksiyon doğru görünür; daha sonra başka bir makinede ya da ilgisiz bir değişiklikten sonra önceki bir çağrıdan kalan değerler ortaya çıkar ve toplam, kimsenin yeniden üretemediği biçimde yanlış olur.</p><p>Çözüm, bildirim noktasında ilklendirmektir: <code>int total = 0;</code>. <code>-Wall -Wextra</code> ile (çözümlemeye yardım eden en iyilemeyle birlikte) derlemek çoğu zaman <code>total</code>\'ın ilklendirilmeden kullanıldığını bildirir; kalan durumları yakalayan temizleyiciler (sanitizer) 20. haftada gösterilir.</p>'),

    dict(kind='classic', title='Standardın Gerçekte Garanti Ettiği',
         q='Dizüstü bilgisayarınızda <code>int</code> 4 bayt, <code>long</code> 8 bayttır. Bu boyutlara dayanan kodun neden taşınabilir olmadığını açıklayın: standart <code>int</code> ve <code>long</code> için gerçekte neyi garanti eder, <code>long</code> uygulamada nerede farklılaşır ve bir program kendi sınırlarını nasıl öğrenebilir?',
         answer='<p>Standart kesin boyutları değil, en küçük aralıkları garanti eder. <code>int</code> en az -32767 ile 32767 arasını (16 bit), <code>long</code> en az yaklaşık artı eksi 2,1 milyarı (32 bit), <code>long long</code> en az 64 biti tutmalıdır. 4 baytlık <code>int</code> yaygın durumdur, bir söz değildir.</p><p>Asıl tuzak <code>long</code>\'dur: 64 bitlik Linux ve macOS\'ta 8 bayt, 64 bitlik Windows\'ta ise 4 bayttır. Bu yüzden 2^31\'den büyük bir değeri <code>long</code>\'da saklayan kod bir sistemde çalışır, ötekinde taşar. 64 bit gerektiğinde <code>long long</code> ya da <code>&lt;stdint.h&gt;</code>\'deki <code>int64_t</code> (37. hafta) kullanılmalıdır.</p><p>Program bunu sorabilir: <code>&lt;limits.h&gt;</code>; <code>INT_MIN</code>, <code>INT_MAX</code>, <code>LONG_MAX</code>, <code>CHAR_BIT</code> gibi sabitleri, <code>&lt;float.h&gt;</code> ise <code>DBL_DIG</code> ve <code>DBL_EPSILON</code>\'u tanımlar; <code>sizeof</code> (<code>%zu</code> ile yazdırılır) her türün bayt cinsinden boyutunu verir.</p>'),
]
