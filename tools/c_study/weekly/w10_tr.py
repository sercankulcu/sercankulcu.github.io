QUESTIONS = [
    dict(kind='output', week=10, title='Break ve Continue ile İç İçe Döngüler',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    for (int i = 0; i < 4; i++) {
        if (i == 1) {
            continue;
        }
        for (int j = 0; j < 3; j++) {
            if (j == i) {
                break;
            }
            printf("%d%d ", i, j);
        }
    }
    putchar('\n');

    int k = 0;
    while (k < 6) {
        k++;
        if (k % 2 == 0) {
            continue;
        }
        printf("%d ", k);
    }
    putchar('\n');

    size_t n = 0;
    int runs = 0;
    for (size_t i = 0; i + 1 < n; i++) {
        runs++;
    }
    printf("runs = %d\n", runs);

    int m = 0;
    do {
        m += 3;
    } while (m < 0);
    printf("m = %d\n", m);
    return 0;
}''',
         answer='<pre>20 21 30 31 32 \n1 3 5 \nruns = 0\nm = 3</pre><p>İç içe döngüde <code>i == 0</code> iç döngüden hemen çıkar (j 0\'dır), <code>i == 1</code> <code>continue</code> ile atlanır, <code>i == 2</code> ve <code>i == 3</code> ise j\'yi 0\'dan <code>j == i</code> olmadan hemen öncesine kadar yazar. <code>while</code> döngüsünde artırma <code>continue</code>\'dan önce geldiği için yalnızca tek değerler yazılır. <code>n == 0</code> iken <code>i + 1 &lt; n</code> sınaması hemen yanlış olur; yani yarı açık biçem boş durumu kendiliğinden karşılar, oysa <code>i &lt; n - 1</code> sarardı. <code>do-while</code> gövdesi, koşulu baştan yanlış olsa bile bir kez çalışır.</p>'),

    dict(kind='classic', week=10, title='Döngü Değişmezleri ve Bir Eksik/Fazla Hatası',
         q='Döngü değişmezinin ne olduğunu belirtin. Bir "en büyüğü bul" döngüsünün neden <code>maximum = values[0]</code> ve <code>i = 1</code> ile başladığını, bu kodun neden boş bir dizi için yanlış olduğunu bir değişmezle açıklayın. Ardından yarı açık <code>[0, n)</code> aralığının sayaçlı bir döngüyü yazmanın tercih edilen yolu olmasının nedenini açıklayın.',
         answer='<p>Değişmez, döngü başlamadan önce doğru olan, her yinelemeden sonra doğru kalan ve dolayısıyla döngü bittiğinde de doğru olan bir ifadedir. En büyük değer döngüsünde bu şudur: <em>maximum, values[0..i-1] içindeki en büyük değerdir</em>. <code>maximum</code>\'u <code>values[0]</code> ile başlatmak, ilk yinelemeden önce tek elemanlı aralık için ifadeyi doğru kılar; döngünün 1 numaralı dizinden başlamasının nedeni budur. Gövde ifadeyi doğru tutar ve döngü <code>i == n</code> ile bittiğinde değişmez <code>maximum</code>\'un bütün dizinin en büyüğü olduğunu söyler. Değişmez uç durumu da ortaya çıkarır: <code>values[0]</code>\'ın var olduğunu varsayar, bu yüzden <code>n == 0</code> iken kod var olmayan bir elemanı okur ve döngüden önce bir koruma gerekir.</p><p><code>for (size_t i = 0; i &lt; n; i++)</code> biçiminde yineleme sayısı <code>n</code> olarak göze çarpar, boş aralık için özel bir duruma gerek kalmaz (sınama hemen yanlış olur) ve bitişik <code>[0, k)</code> ile <code>[k, n)</code> aralıkları boşluksuz ve çakışmasız birleşir. Kapalı biçim <code>i &lt;= n - 1</code> aritmetik gerektirir ve işaretsiz türde <code>n == 0</code> iken <code>n - 1</code> çok büyük bir değere sarar. Bir döngü bir eksik ya da fazla çalışıyorsa ilk elemanı, son elemanı ve sıfır elemanlı durumu denetleyin.</p>'),

    dict(kind='mc', title='Her Zaman Bir Kez Çalışan Döngü',
         q='Hangi döngü biçimi gövdesini en az bir kez çalıştırmayı güvence altına alır ve bu yüzden "sor, sonra cevabı denetle" işi için doğal biçimdir?',
         options=['<code>while</code>, çünkü gövde sınamanın hemen ardından gelir',
                  '<code>for</code>, çünkü ilklendirme kısmı her zaman çalışır',
                  '<code>do-while</code>, çünkü sınama gövdeden sonra gelir',
                  'Hiçbiri; her C döngüsü gövdesini tümüyle atlayabilir'],
         ok=2,
         why='C: <code>do-while</code> önce gövdeyi çalıştırır, koşulu sonra sınar (ve <code>while (koşul)</code> sonrasında noktalı virgül ister). <code>while</code> ve <code>for</code> önce sınar; koşul yanlışsa sıfır yineleme olur. <code>for</code>\'un ilklendirme kısmı gerçekten her zaman çalışır, ama o gövde değildir.'),

    dict(kind='mc', title='while Döngüsünde continue',
         q='<code>values</code> { 3, -1, 4 } değerlerini tutuyor ve <code>n</code> 3. Ne olur?',
         code=r'''size_t i = 0;
int total = 0;
while (i < n) {
    if (values[i] < 0) {
        continue;
    }
    total += values[i];
    i++;
}''',
         options=['3 ile 4\'ü toplar, -1\'i atlar ve total 7 olarak biter',
                  '-1\'e gelince sonsuza dek döner, çünkü i artık büyümez',
                  '-1\'i ve ondan sonraki elemanı atlar, total 3 olur',
                  'Derlenmez, çünkü continue bir for döngüsü ister'],
         ok=1,
         why='B: <code>continue</code>, gövdenin kalanını atlayıp bir sonraki sınamaya geçer. <code>while</code> döngüsünde artırma bu gövdenin parçasıdır; <code>values[1]</code> negatif olduğunda <code>i</code> 1\'de kalır ve aynı eleman sonsuza dek sınanır. <code>for</code> döngüsünde güncelleme kısmı <code>continue</code>\'da da çalışır; sayaç olan her yerde <code>for</code> kullanmanın güçlü bir nedeni budur.'),

    dict(kind='mc', title='Bitişik Çiftleri Güvenle Gezmek',
         q='Gövde <code>values[i]</code> ve <code>values[i + 1]</code> kullanıyor. <code>n</code> bir <code>size_t</code> ve 0 olabilir. Hangi döngü başlığı her <code>n</code> için doğrudur?',
         options=['<code>for (size_t i = 0; i &lt; n - 1; i++)</code>',
                  '<code>for (size_t i = 0; i + 1 &lt; n; i++)</code>',
                  '<code>for (size_t i = 1; i &lt;= n - 1; i++)</code>',
                  '<code>for (size_t i = 0; i &lt;= n; i++)</code>'],
         ok=1,
         why='B: <code>i + 1 &lt; n</code> iki indisi de [0, n) içinde tutar ve <code>n</code> 0 ya da 1 iken doğrudan yanlış olur. <code>n == 0</code> iken işaretsiz türde <code>n - 1</code> çok büyük bir değere sarar; bu yüzden birinci ve üçüncü başlık dizinin çok ötesine gider. Dördüncüsü boş olmayan bir dizide bile sonu aşar, çünkü <code>i == n</code> geçerli bir indis değildir.'),

    dict(kind='mc', title='İki Döngüden Birden Çıkmak',
         q='İç içe bir döngü bir ızgarada arama yapıyor ve hedefi bulunca tümüyle durmalı. İki döngüden çıkmanın genellikle en temiz yolu nedir?',
         options=['İç döngüde arka arkaya iki kez <code>break</code> yazmak',
                  'Döngüleri bir fonksiyona taşıyıp bulunca <code>return</code> etmek',
                  'Bütün kapsayan döngülerden çıkaran <code>continue</code>\'yu kullanmak',
                  'İç sayacı sınırının ötesine taşıyıp iki döngüyü de bitirmek'],
         ok=1,
         why='B: <code>return</code> bütün düzeylerden aynı anda çıkar; aramaya bir ad vermek (örneğin <code>contains</code>) zaten kodu çoğunlukla iyileştirir. <code>break</code> yalnızca en içteki döngüden çıkar, ikinci <code>break</code>\'e hiç ulaşılmaz. <code>continue</code> yalnızca en içteki döngünün sonraki yinelemesini başlatır. İç sayacı değiştirmek yalnızca iç döngüyü bitirir. Bir bayrak ya da döngülerin ardındaki bir etikete <code>goto</code> da çalışır, ama okunması daha zordur.'),

    dict(kind='output', title='Eleğin Eledikleri',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdbool.h>
#define LIMIT 30
int main(void)
{
    bool is_prime[LIMIT + 1];
    for (size_t i = 0; i <= LIMIT; i++) {
        is_prime[i] = i >= 2;
    }
    for (size_t p = 2; p * p <= LIMIT; p++) {
        if (!is_prime[p]) {
            continue;
        }
        printf("p=%zu ", p);
        for (size_t m = p * p; m <= LIMIT; m += p) {
            is_prime[m] = false;
        }
    }
    putchar('\n');
    for (size_t i = 0; i <= LIMIT; i++) {
        if (is_prime[i]) printf("%zu ", i);
    }
    putchar('\n');
    return 0;
}''',
         answer='<pre>p=2 p=3 p=5 \n2 3 5 7 11 13 17 19 23 29 </pre><p>Dış döngü <code>p * p &lt;= 30</code> olduğu sürece, yani p 2\'den 5\'e kadar çalışır. p = 4 zaten 2 tarafından elenmiştir; <code>continue</code> onu atlar ve eleme işini yalnızca 2, 3 ve 5 yapar. p = 5\'ten sonraki aday 6\'nın karesi 36 &gt; 30\'dur; 30\'a kadarki her bileşik sayının işlenmiş bir çarpanı vardır, elek tamamlanmıştır. Her iç döngü p * p\'den başlar, çünkü p\'nin daha küçük katlarının daha küçük bir çarpanı vardır ve onlar daha önce elenmiştir.</p>'),

    dict(kind='output', title='Nöbetçi Değerli Arama ve do-while',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static size_t find(const int v[], size_t n, int target)
{
    for (size_t i = 0; i < n; i++) {
        if (v[i] == target) {
            return i;
        }
    }
    return n;
}

int main(void)
{
    const int data[] = { 4, 8, 15, 16, 23, 42 };
    printf("%zu %zu %zu\n", find(data, 6, 15),
           find(data, 6, 99), find(data, 0, 4));
    int x = 100, steps = 0;
    do {
        x /= 3;
        steps++;
    } while (x != 0);
    printf("steps=%d\n", steps);
    return 0;
}''',
         answer='<pre>2 6 0\nsteps=5</pre><p><code>find</code> ilk eşleşmenin indisini, "bulunamadı" için de <code>n</code> döndürür: n, yarı açık [0, n) aralığının dışındadır, bu yüzden hiçbir zaman gerçek bir indisle karıştırılamaz. 15, 2 numaralı indistedir; 99 yoktur, sonuç 6\'dır; boş dizi de kendi <code>n</code> değeri olan 0\'ı döndürür. <code>do-while</code> gövdesi sınamasından önce çalışır ve burada x 0 olana kadar yinelenir: x sırasıyla 33, 11, 3, 1, 0 olur, beş adım.</p>'),

    dict(kind='classic', title='Sonlanma ve Kayan Noktalı Sayaç',
         q='Bir değişmez, döngü durursa doğru sonucu hesapladığını gösterir. Başka neyin gösterilmesi gerekir ve nasıl? Ardından bu döngünün neden hiç bitmeyebileceğini açıklayın ve onu yeniden yazın.',
         code=r'''for (double x = 0.0; x != 1.0; x += 0.1) {
    printf("%.1f\n", x);
}''',
         answer='<p>Sonlanma ayrı bir yükümlülüktür. Her yinelemede kesin olarak azalan ve bir sınırın altına inemeyen bir nicelik gösterin. <code>for (size_t i = 0; i &lt; n; i++)</code> içinde bu <code>n - i</code>\'dir; girdi okuyan bir döngüde kalan karakter sayısıdır. Böyle bir nicelik gösteremiyorsanız döngünün bittiğini göstermiş olmazsınız.</p><p>Burada nicelik <code>x</code> ile 1.0 arasındaki uzaklık olurdu; ama 0.1\'in tam bir ikili gösterimi yoktur, bu yüzden on toplamadan sonra <code>x</code> 1.0\'a çok yakındır ama ona eşit değildir. <code>x != 1.0</code> sınaması doğru kalır, <code>x</code> 1.0\'ı geçip gider ve döngü sonsuza kadar sürer. Bir tam sayıyla sayın ve kayan noktalı değeri ondan hesaplayın:</p><pre>for (int i = 0; i &lt; 10; i++) {\n    double x = i / 10.0;\n    printf("%.1f\\n", x);\n}</pre><p>Artık <code>10 - i</code> her seferinde bir azalır ve döngünün tam on kez çalıştığı açıkça görülür.</p>'),

    dict(kind='classic', title='goto Yasak mı?',
         q='Profesyonel C\'de <code>goto</code> yasak mıdır? Modern kodda yaşamını sürdüren iki kullanımı anlatın ve daha önemli olanının biçimini gösterin.',
         answer='<p>Hayır. C\'de artık <code>if</code>, döngüler ve fonksiyonlar olduğu için <code>goto</code>\'yu genel akış denetimi olarak kullanmak eskide kalmıştır; ama iki kalıp yerleşik uygulamadır.</p><p>Birincisi iç içe döngülerden çıkmaktır: <code>break</code> yalnızca bir düzeyden çıkar, döngülerin hemen ardındaki bir etikete <code>goto</code> ise hepsinden çıkar. Bir fonksiyon ayırıp <code>return</code> kullanmak genellikle daha temizdir; bu yüzden bu kullanım tercih edilen değil, kabul edilebilir olandır.</p><p>İkincisi, ve çok daha önemlisi, bir hata yolunda kaynakları geri bırakmaktır. C\'de yıkıcılar yoktur; birkaç kaynak edinen bir fonksiyon sonraki bir adım başarısız olunca o ana kadar tuttuklarını bırakmak zorundadır:</p><pre>FILE *in = fopen(path, "r");\nif (in == NULL) {\n    goto fail;\n}\nchar *buf = malloc(size);\nif (buf == NULL) {\n    goto close_in;\n}\n/* ... work ... */\nclose_in:\n    fclose(in);\nfail:\n    return NULL;</pre><p>Her başarısızlık, o ana kadar edinilmiş olanı tam olarak bırakan etikete atlar ve temizlik kodu bir kez yazılır. Bu kalıp Linux çekirdeğinde ve ciddi C kütüphanelerinde her yerdedir; hafta 27 onu düzgünce kurar.</p>'),
]
