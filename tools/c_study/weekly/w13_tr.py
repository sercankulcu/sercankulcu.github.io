QUESTIONS = [
    dict(kind='classic', week=13, title='Dizi Çürümesi ve sizeof',
         q='<code>int values[]</code> parametreli bir fonksiyonun içinde <code>sizeof values</code> 8 bildirir (20 değil), yine de fonksiyon çağıranın dizisini değiştirebilir. Her iki olguyu dizi çürümesiyle açıklayın ve uzunluğun neden ayrıca geçirilmesi gerektiğini söyleyin.',
         answer='<p>Çoğu ifadede bir dizi adı, ilk elemanına bir işaretçiye çürür ve <code>values[i]</code>, <code>*(values + i)</code> olarak tanımlanır. Çürüme, <code>sizeof</code> ya da <code>&amp;</code> işlecinin işleni olduğunda gerçekleşmez; bu yüzden dizinin bildirildiği yerde <code>sizeof values</code> tam boyuttur (beş <code>int</code> için 20). C\'de dizi parametresi yoktur: <code>int values[]</code> diye yazılan bir parametre derleyici tarafından <code>int *values</code> biçimine çevrilir; dolayısıyla fonksiyon içinde <code>sizeof values</code> bir işaretçinin boyutudur, tipik olarak 8.</p><p>Fonksiyon çağıranın verisini değiştirebilir, çünkü kopyalanan şey işaretçidir: işaretçi hâlâ çağıranın belleğini gösterir, bu yüzden onun üzerinden yazmak asıl veriyi değiştirir. Değerle geçirme hiç bozulmadı; işaretçinin kendisi sadakatle kopyalandı.</p><p>Fonksiyon yalnızca bir adres aldığı için yanında uzunluk gelmez; bu yüzden uzunluk ayrı bir parametre olarak, tipik olarak bir <code>size_t n</code> ile geçirilmelidir.</p>'),

    dict(kind='mc', title='Yıldız Nereye Ait',
         q='<code>int* a, b;</code> bildiriminden sonra <code>a</code> ve <code>b</code>\'nin türleri nedir?',
         options=['İkisi de <code>int</code>\'e işaretçidir, yazılışın düşündürdüğü gibi',
                  '<code>a</code> <code>int</code>\'e bir işaretçi, <code>b</code> ise düz bir <code>int</code>\'tir',
                  '<code>a</code> düz bir <code>int</code>, <code>b</code> ise <code>int</code>\'e bir işaretçidir',
                  'Hiçbiri; bildirim boşluklar yüzünden reddedilir'],
         ok=1,
         why='B: yıldız türe değil, bildirilen ada aittir: satır <code>*a</code>\'nın bir <code>int</code> olduğunu ve <code>b</code>\'nin bir <code>int</code> olduğunu bildirir. Boşlukların anlamı yoktur. <code>int *a, *b;</code> yazmak, daha iyisi her satıra tek bildirim koymak, amacı görünür kılar; çoğu biçem kılavuzunun yıldızı ada bitiştirmesinin nedeni budur.'),

    dict(kind='mc', title='İşaretçinin Neden Bir Türü Var',
         q='Belirli bir makinede her adres aynı boyuttadır. Öyleyse C neden <code>int *</code> ile <code>char *</code>\'ı ayırır?',
         options=['Bir <code>int *</code> her makinede bir <code>char *</code>\'tan daha çok bayt kaplar',
                  'Tür, <code>*p</code>\'nin kaç bayt okuyacağını, <code>p + 1</code>\'in adımını söyler',
                  'printf içinde <code>%p</code> ile yalnızca <code>char *</code> yazdırılabilir',
                  'Tür, belleğe kimin yazabileceğini işletim sistemine söyler'],
         ok=1,
         why='B: adres tek başına kaç bayt okunacağını ya da baytların nasıl yorumlanacağını söylemez. Bir <code>int *</code> üzerinde <code>*p</code> bir <code>int</code> okur (tipik olarak dört bayt), bir <code>char *</code> üzerinde bir bayt. İşaretçi aritmetiği de eleman boyutuna göre ölçeklenir: bir <code>int *</code>\'a 1 eklemek onu <code>sizeof(int)</code> bayt ilerletir; <code>p[i]</code>\'yi çalıştıran budur. <code>%p</code> bir <code>void *</code> bekler; bu yüzden her işaretçi onun için <code>void *</code>\'a dönüştürülür.'),

    dict(kind='mc', title='void * ile Ne Yapılabilir',
         q='<code>int value = 42; void *anything = &amp;value;</code> sonrasında bunlardan hangisi doğru C\'dir?',
         options=['<code>printf("%d", *anything);</code> 42\'yi doğrudan okur',
                  '<code>int *back = anything;</code> ve ardından <code>*back</code>\'i okumak',
                  '<code>anything + 1</code> bellekteki bir sonraki <code>int</code>\'e geçer',
                  'Hiçbiri; <code>void *</code> bir int\'in adresini tutamaz'],
         ok=1,
         why='B: <code>void *</code>, türü bilerek kaldırılmış bir adrestir. C\'de her nesne işaretçisi ona ve ondan geri örtük olarak dönüşür; bu yüzden <code>int *back = anything;</code> doğrudur ve <code>*back</code> 42\'dir. <code>void *</code> üzerinden dolaylı erişim yapılamaz, çünkü derleyici orada ne olduğunu bilmez; standart C onun üzerinde aritmetik de tanımlamaz, çünkü eleman boyutu yoktur. Türü aklınızda tutmayı siz üstlenirsiniz.'),

    dict(kind='mc', title='NULL ve İlklendirilmemiş İşaretçi',
         q='Aşağıdaki iki dolaylı erişim de tanımsız davranıştır. Birincisi neden genellikle bulunması daha kolay hatadır?',
         code=r'''int *p = NULL;
*p = 1;          /* first  */

int *q;
*q = 1;          /* second */''',
         options=['Derleyici birincisini reddeder, çalışma anına hiç ulaşmaz',
                  'Sıfır sayfası eşlenmemiştir; birincisi hatada hemen durur',
                  'NULL\'u C kütüphanesi denetler ve açık bir ileti yazar',
                  'Birincisinin hiçbir şey yapmadığı tanımlıdır, zarar veremez'],
         ok=1,
         why='B: yaygın her işletim sisteminde sıfır adresindeki sayfa eşlenmemiştir; NULL işaretçi üzerinden yazmak programı hemen, hatalı satırda öldürür. <code>q</code> ise belleğinde ne çöp varsa onu tutar; o adres pekâlâ yazılabilir olabilir, program ilgisiz bir nesneyi bozar ve devam eder; belirti de nedenden çok uzakta ortaya çıkar. Her işaretçiyi gerçek bir adresle ya da NULL ile ilklendirin.'),

    dict(kind='output', title='İşaretçi Üzerinden Okumak ve Yazmak',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int count = 42;
    int *p = &count;
    printf("%d %d\n", count, *p);
    *p = 99;
    printf("%d\n", count);
    int other = 7;
    p = &other;
    *p += 1;
    printf("%d %d %d\n", count, other, *p);
    int *q = p;
    *q = *q * 10;
    printf("%d %d\n", other, p == q);
    return 0;
}''',
         answer='<pre>42 42\n99\n99 8 8\n80 1</pre><p><code>p</code> ve <code>count</code> farklı değişkenlerdir, ama <code>*p</code> ile <code>count</code> aynı nesnedir; bu yüzden <code>p</code> üzerinden 99 yazmak <code>count</code>\'u değiştirir. <code>p = &amp;other</code> ataması bir değeri değil, <code>p</code>\'nin gösterdiği nesneyi değiştirir; <code>count</code> 99 olarak kalır. İşaretçiyi <code>q</code>\'ya kopyalamak <code>other</code> için ikinci bir ad verir: <code>*q</code> 80 olur ve iki işaretçi aynı adresi tuttuğu için <code>p == q</code> 1\'dir.</p>'),

    dict(kind='output', title='Çalışan swap',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static void swap(int *a, int *b)
{
    int temp = *a;
    *a = *b;
    *b = temp;
}

int main(void)
{
    int x = 1, y = 2;
    swap(&x, &y);
    printf("x=%d y=%d\n", x, y);
    swap(&x, &x);
    printf("x=%d\n", x);
    int v[3] = { 7, 8, 9 };
    swap(&v[0], &v[2]);
    swap(v, v + 1);
    printf("%d %d %d\n", v[0], v[1], v[2]);
    return 0;
}''',
         answer='<pre>x=2 y=1\nx=2\n8 9 7</pre><p>Argümanlar yine kopyalanır, ama artık kopyalanan adreslerdir; bu yüzden <code>*a</code> ve <code>*b</code> çağıranın kendi değişkenleridir ve değiş tokuş onlara ulaşır. Bir değişkeni kendisiyle değiştirmek geçici değişkenle zararsızdır: iki işaretçi de <code>x</code>\'i gösterir ve x 2 olarak kalır. Dizi elemanlarının da adresleri vardır: ilk dizi değişiminden sonra <code>v</code> 9 8 7 olur; ardından <code>v</code> ve <code>v + 1</code> (<code>&amp;v[0]</code> ve <code>&amp;v[1]</code>\'e dönüşürler) 8 9 7 verir.</p>'),

    dict(kind='output', title='Dönüşme ve Diziyi Değiştiren Fonksiyon',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static void scale_all(int values[], size_t n, int factor)
{
    for (size_t i = 0; i < n; i++) {
        values[i] *= factor;
    }
}

int main(void)
{
    int values[5] = { 1, 2, 3, 4, 5 };
    size_t n = sizeof values / sizeof values[0];
    printf("%zu %d\n", n, sizeof values == 5 * sizeof(int));
    printf("%d %d %d\n", *values, *(values + 2), values[2]);
    scale_all(values, n, 10);
    scale_all(values + 3, 2, -1);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", values[i]);
    }
    putchar('\n');
    return 0;
}''',
         answer='<pre>5 1\n1 3 3\n10 20 30 -40 -50 </pre><p>Dizinin bildirildiği yerde <code>sizeof values</code> işaretçiye dönüşmez ve bütün diziyi, beş <code>int</code>\'i verir; bu yüzden uzunluk hesabı çalışır. Diğer ifadelerin çoğunda <code>values</code> ilk elemanına bir işaretçiye dönüşür; bu yüzden <code>*values</code>, <code>values[0]</code>\'dır, <code>*(values + 2)</code> de tanım gereği <code>values[2]</code>\'dir. <code>scale_all</code> çağıranın dizisine kopyalanmış bir işaretçi alır; yazdıkları özgün diziyi değiştirir. <code>values + 3</code> ve 2 uzunluğunu geçirmek ona yalnızca son iki elemanı verir.</p>'),

    dict(kind='classic', title='İşaretçinin Bozulduğu Üç Yol',
         q='Bu haftanın anlattığı, bir işaretçinin geçersiz olabileceği üç yolu adlandırıp açıklayın, her biri için kısa bir örnek verin ve bunların çoğunu önleyen üç alışkanlığı söyleyin.',
         answer='<p><strong>İlklendirilmemiş (başıboş).</strong> <code>int *p; *p = 42;</code> Hiç değer verilmemiş bir işaretçi, ilklendirilmemiş her değişken gibi çöp tutar; yazma rastgele bir adrese gider. Çöp bir <code>int</code> yanlış bir sayı verir; çöp bir işaretçi ise ilgisiz bir yerde belleği bozar.</p><p><strong>NULL.</strong> <code>int *p = NULL; *p = 42;</code> NULL "hiçbir şeyi göstermiyor" demektir ve olağan "sonuç yok" değeridir (<code>fopen</code>, <code>malloc</code>). Onun üzerinden dolaylı erişim de tanımsızdır, ama uygulamada program hemen durur, çünkü sıfır sayfası eşlenmemiştir.</p><p><strong>Sarkan.</strong> <code>int *make(void) { int local = 42; return &amp;local; }</code> Adres alındığında geçerliydi, ama çağıran onu kullandığında yığın çerçevesi yok olmuştur. GCC bu durum için uyarır; hafta 20\'deki heap sürümünü derleyici yakalayamaz.</p><p>Alışkanlıklar: her işaretçiyi bildirirken ilklendirin (gerçek bir adresle ya da NULL ile); gösterdiği şey yok olunca onu NULL yapın; ve haklı olarak NULL olabilecek her şeyi dolaylı erişimden önce NULL için denetleyin.</p>'),

    dict(kind='classic', title='scanf\'in İstediği &',
         q='Değerle geçirme ve işaretçilerle <code>scanf("%d", &amp;age)</code> çağrısının neden <code>&amp;</code> gerektirdiğini açıklayın. Yazılmazsa ne olur ve <code>swap(int *a, int *b)</code> çağrısında <code>&amp;</code>\'yi unutmak neden daha az tehlikelidir?',
         answer='<p>C her argümanı değerle geçirir; <code>scanf</code> yalnızca <code>age</code>\'in değerini alsaydı onu hiçbir zaman değiştiremezdi. <code>&amp;age</code> geçirmek bunun yerine adresi kopyalar; <code>scanf</code> o kopya üzerinden yazar ve yazma <code>age</code>\'in kendisine ulaşır. C\'de başvuruyla geçirme yoktur; yalnızca adreslere uygulanan değerle geçirme vardır.</p><p><code>&amp;</code> olmadan <code>scanf</code>, <code>age</code>\'in o anki değerini, yani ilklendirilmemiş bir tam sayıyı alır ve onu içine yazılacak bir adres sayar. Bu, bellekte rastgele bir yere yazar: temiz bir hata değil, bozulma ya da çökme.</p><p><code>swap(x, y)</code> için prototip parametrelerin <code>int *</code> olduğunu söyler; bu yüzden bir <code>int</code> geçirmek derleyicinin bildirdiği bir tür hatasıdır ("makes pointer from integer without a cast"). <code>scanf</code> ise değişken argümanlı bir fonksiyondur: bildirimi sonraki argümanların türleri hakkında hiçbir şey söylemez, bu yüzden dilin kendisi onları denetleyemez. Bunu yalnızca derleyicinin biçim denetimi (<code>-Wall</code> içindeki <code>-Wformat</code>) yakalar, o da yalnızca biçim dizgisi bir dizgi sabiti olduğunda.</p>'),
]
