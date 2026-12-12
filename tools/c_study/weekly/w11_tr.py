QUESTIONS = [
    dict(kind='classic', week=11, title='Değerle Geçirme ve Swap',
         q='Bir öğrenci iki parametresini geçici bir değişkenle değiştiren <code>void swap(int a, int b)</code> yazıyor ve <code>swap(x, y)</code> çağırıyor. Uyarısız derleniyor, ama <code>x</code> ile <code>y</code> değişmiyor. Nedenini, fonksiyonun bunun yerine neyi alması gerektiğini ve başarısız olabilen bir fonksiyonun bunu nasıl bildirmesi gerektiğini açıklayın.',
         answer='<p>C her argümanı değerle geçirir: <code>a</code> ve <code>b</code> parametreleri, <code>x</code> ile <code>y</code>\'nin kopyalarıyla ilklenen ayrı değişkenlerdir. Fonksiyon kopyaları değiş tokuş eder, sonra yığın çerçevesi atılır; çağıranın değişkenlerine hiç dokunulmaz. Bu bir kusur değil, bir güvencedir: bir fonksiyon kendisine verilen değişkenleri sessizce değiştiremez.</p><p>Çağıranın değişkenlerini değiştirmek için fonksiyonun onların adreslerini alması gerekir: <code>void swap(int *a, int *b)</code>, <code>swap(&amp;x, &amp;y)</code> olarak çağrılır ve gövdede <code>*a</code> ile <code>*b</code> kullanılır. Adresler yine kopyalanır, ama iki kopya da aynı nesnelere başvurur. <code>scanf</code>\'in <code>&amp;</code> istemesinin nedeni de budur.</p><p>C\'de istisna yoktur; bu yüzden başarısız olabilen bir fonksiyon bunu sonucuyla bildirir: geçerli aralığın dışında bir değer döndürür (örneğin "bulunamadı" için <code>n</code>), ya da <code>bool</code> gibi bir durum döndürüp asıl sonucu bir işaretçi aracılığıyla yazar, ya da işaretçi sonuçlarda <code>NULL</code> döndürür. Çağıran bunu denetlemelidir.</p>'),

    dict(kind='mc', title='Bildirim mi Tanım mı',
         q='<code>int add(int left, int right);</code> satırı için hangisi doğrudur?',
         options=['Bir tanımdır; derleyici fonksiyon gövdesini buradan kurar',
                  'Bir prototiptir; tekrarlanabilir, ama gövde bir kez yazılır',
                  'İki argümanlı ve sonucu atılan bir fonksiyon çağrısıdır',
                  'Geçersizdir, çünkü prototip parametrelerine ad veremez'],
         ok=1,
         why='B: bir bildirim (prototip) adı, dönüş türünü ve parametre türlerini belirtir ve noktalı virgülle biter; tanım bunlara gövdeyi ekler. Bir programda bir fonksiyonun birçok özdeş bildirimi olabilir, ama tam olarak bir tanımı olur; bildirimlerin sonradan başlık dosyalarına taşınmasının nedeni budur. Prototipte parametre adları isteğe bağlıdır ve yazılmaya değer, çünkü okuyucuya hangi argümanın hangisi olduğunu söyler.'),

    dict(kind='mc', title='C23 Öncesinde Boş Ayraçlar',
         q='Bir dosya <code>int f();</code> bildiriyor ve sonra <code>f(1, 2, 3)</code> çağırıyor. <code>-std=c17</code> ile derlenince çağrıda ne olur?',
         options=['Derleme hatası verir, çünkü <code>f</code> parametresiz bildirilmiştir',
                  'Denetimsiz derlenir; () "parametreler belirsiz" demektir',
                  'Bağlama hatası verir, çünkü çağrı bildirime uymamaktadır',
                  'Fazla argümanlar atılır ve <code>f</code> hiçbir argüman almaz'],
         ok=1,
         why='B: C23\'ten önce bir bildirimdeki boş ayraçlar "parametreler belirtilmemiştir" demektir; bu da derleyiciye çağrıda hiçbir şeyi denetlememesini söyler. Böylece prototiplerin var olma nedeni olan denetim kapanır. <code>int f(void);</code> yazın; üç argümanlı çağrı hata olur. C23 sonunda <code>()</code> biçimini <code>(void)</code> ile aynı anlama getirdi, ama açık biçim her yerde doğrudur.'),

    dict(kind='mc', title='Yerel Değişkenin Adresini Döndürmek',
         q='Bu fonksiyonun sorunu nedir?',
         code=r'''int *make(void)
{
    int local = 42;
    return &local;
}''',
         options=['Sorun yok; <code>local</code> program bitene kadar yaşar',
                  'Dönüşte çerçeve atılır, bu yüzden işaretçi sarkar',
                  'Derlenmez, çünkü yerel değişkenin adresi alınamaz',
                  'Sorun yok; derleyici <code>local</code>\'i heap\'e taşır'],
         ok=1,
         why='B: <code>local</code> fonksiyonun yığın çerçevesinde yaşar; fonksiyon dönünce bu çerçeve atılır ve bellek bundan sonra çağrılan fonksiyona ait olur. Adresi almak geçerlidir ve kod derlenir (GCC "function returns address of local variable" uyarısı verir), ama döndürülen işaretçiyi kullanmak tanımsız davranıştır. Değer henüz üzerine yazılmadığı için çoğunlukla çalışıyor gibi görünür; bu da hatayı bulmayı zorlaştırır. Değeri döndürün ya da belleği çağıranın sağlamasına izin verin.'),

    dict(kind='mc', title='Fonksiyonda static Ne Demek',
         q='<code>static int helper(int x) { ... }</code> içinde bu anahtar sözcük ne yapar?',
         options=['Fonksiyonun yerel değişkenlerini çağrılar arasında yaşatır',
                  '<code>helper</code> adını yalnızca bu kaynak dosyayla sınırlar',
                  'Derleyicinin fonksiyonu derleme anında hesaplamasını sağlar',
                  'Fonksiyonun kendini özyinelemeli çağırmasını yasaklar'],
         ok=1,
         why='B: bir fonksiyonda <code>static</code>, ada iç bağlantı verir; başka hiçbir kaynak dosya onu göremez ya da çağıramaz. Dosyanın dışa açık arayüzünün parçası olmayan her yardımcı fonksiyon için kullanın: bağlama anında ad çakışmalarını önler, derleyicinin daha serbestçe satır içine almasını sağlar ve amacı belgeler. İlk seçenek bir yerel değişken üzerindeki <code>static</code>\'i anlatır; bu aynı anahtar sözcüğün başka bir kullanımıdır.'),

    dict(kind='output', title='Ayrı Çerçevelerdeki Kopyalar',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static void swap(int a, int b)
{
    int temp = a;
    a = b;
    b = temp;
    printf("inside: a=%d b=%d\n", a, b);
}

static int doubled(int n)
{
    n = n * 2;
    return n;
}

int main(void)
{
    int x = 1, y = 2;
    swap(x, y);
    printf("after: x=%d y=%d\n", x, y);
    int v = 5;
    printf("v=%d w=%d\n", v, doubled(v));
    return 0;
}''',
         answer='<pre>inside: a=2 b=1\nafter: x=1 y=2\nv=5 w=10</pre><p>Değiş tokuş gerçekten olur, ama kopyalarda: <code>a</code> ve <code>b</code>, <code>swap</code>\'in çerçevesinde <code>x</code> ile <code>y</code>\'den ilklendirilen ayrı değişkenlerdir ve bu çerçeve dönüşte atılır. <code>doubled</code> da yalnızca kendi kopyası olan <code>n</code>\'yi değiştirir; çağıran yeni değeri görür, çünkü fonksiyon onu <em>döndürür</em>, <code>v</code> ise 5 kalır. Bir fonksiyonun bir değeri geri vermesinin olağan yolu onu döndürmektir.</p>'),

    dict(kind='output', title='Bir Durum ve Bir Çıktı Parametresi',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

static bool mean(const int v[], size_t n, double *out)
{
    if (n == 0) {
        return false;
    }
    int total = 0;
    for (size_t i = 0; i < n; i++) total += v[i];
    *out = (double)total / (double)n;
    return true;
}

int main(void)
{
    const int s[] = { 88, 92, 79, 95 };
    double m = -1.0;
    bool ok = mean(s, 4, &m);
    printf("%d %.2f\n", ok, m);
    m = -1.0;
    ok = mean(s, 0, &m);
    printf("%d %.2f\n", ok, m);
    return 0;
}''',
         answer='<pre>1 88.50\n0 -1.00</pre><p>Fonksiyon bir durum döndürür ve sonucu bir işaretçi aracılığıyla yazar; sonuç türünün her değeri geçerli olabildiğinde kullanılacak kural budur. Dört puanın toplamı 354, ortalaması 88.5\'tir; tür dönüşümü bölmeyi kayan noktalı yapar. Boş dizide fonksiyon sıfıra bölmek yerine reddeder, <code>false</code> döndürür (0 olarak yazılır) ve <code>m</code>\'ye dokunmaz; <code>m</code> hâlâ -1.00 tutar. Çağıran, <code>m</code>\'ye güvenmeden önce durumu denetlemelidir.</p>'),

    dict(kind='output', title='Yığına Konan ve Çıkarılan Çerçeveler',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static int sum(int a, int b)
{
    puts("    enter sum");
    int r = a + b;
    puts("    leave sum");
    return r;
}

static int average(int a, int b)
{
    puts("  enter average");
    int r = sum(a, b) / 2;
    puts("  leave average");
    return r;
}

int main(void)
{
    puts("enter main");
    int r = average(7, 10);
    printf("result %d\n", r);
    return 0;
}''',
         answer='<pre>enter main\n  enter average\n    enter sum\n    leave sum\n  leave average\nresult 8</pre><p>Her çağrı, çağıranınkinin üstüne yeni bir çerçeve koyar, her dönüş de onu kaldırır; bu yüzden çağrılar başladıkları sıranın tersiyle biter: <code>sum</code>, <code>average</code>\'dan önce çıkar, <code>average</code> da <code>main</code> yazdırmadan önce. <code>r</code> adlı üç değişken üç ayrı çerçevede yaşar ve birbirine karışmaz. 7 + 10 = 17\'dir, 2\'ye tam sayı bölmesi 8 verir.</p>'),

    dict(kind='classic', title='Prototipler Neden Önemli',
         q='Bir prototipin derleyiciye çağrı noktasında neyi yaptırdığını açıklayın. C89\'da <code>double result = square(3.0);</code>, kapsamda <code>square</code> için hiçbir bildirim yokken derlendiğinde ne yanlış gidiyordu ve modern bir derleyici bunun yerine ne yapar?',
         answer='<p>Prototip, fonksiyonun arayüzünü çağrıdan önce derleyiciye verir: parametrelerin sayısını ve türlerini, dönüş türünü. Böylece derleyici argüman sayısını denetleyebilir, her argümanı parametre türüne dönüştürebilir ve dönüş değerini doğru ele alabilir.</p><p>C89\'da bildirilmemiş bir fonksiyonu çağırmaya izin vardı: derleyici <code>int square()</code> varsayardı, yani parametreleri bilinmeyen ve <code>int</code> döndüren bir fonksiyon, ve hiçbir şeyi denetlemezdi. <code>double</code> argüman <code>double</code> olarak geçirilir ama fonksiyon onu ne bekliyorsa öyle okurdu; dönen <code>double</code> da bir <code>int</code> olarak okunurdu. Sonuç, hiçbir tanı iletisi olmadan anlamsız bir değerdi.</p><p>C99\'dan beri örtük bildirime izin yoktur ve modern derleyiciler <code>implicit declaration of function \'square\'</code> iletisini hata olarak bildirir. Çözüm, fonksiyonu ilk kullanıldığı yerin üstünde tanımlamak ya da dosyanın başında (daha sonra bir başlık dosyasında) bildirmek, boş parametre listesi için de denetimi kapatmamak üzere <code>(void)</code> yazmaktır.</p>'),

    dict(kind='classic', title='Uzun Bir main\'i Parçalara Ayırmak',
         q='Çalışan bir program sayıyı, ortalamayı, en yüksek ve en düşük puanı ve geçen puan sayısını hep <code>main</code> içinde hesaplıyor; toplamı denetim yapmadan <code>n</code>\'ye bölüyor. Onu fonksiyonlara nasıl ayıracağınızı anlatın ve bu ayırmanın üç somut yararını adlandırın.',
         answer='<p>Her işe, adında "ve" gerektirmeyen kendi fonksiyonunu verin: <code>sum</code>, <code>mean</code>, <code>maximum</code>, <code>minimum</code>, <code>count_at_least</code> ve çıktıyı düzenleyen <code>print_report</code>. Her biri <code>const int values[]</code> ve <code>size_t n</code> alır, dosyaya özgü bir yardımcı olduğu için <code>static</code> olarak işaretlenir; <code>main</code> de veriyi hazırlayıp <code>print_report</code> çağırmaya kadar küçülür.</p><p>Yararları:</p><ul><li><strong>Uç durumlar görünür olur.</strong> <code>mean</code>\'i ayrı bir fonksiyon olarak yazmak "<code>n</code> 0 ise ne olacak?" sorusunu sordurur ve cevap sözleşmesinin parçası olur, örneğin <code>bool mean(const int v[], size_t n, double *out)</code>.</li><li><strong>Her parça sınanabilir.</strong> <code>maximum</code>, programın geri kalanından bağımsız olarak tek elemanla, sıralı veriyle ya da eşit değerlerle çağrılabilir.</li><li><strong><code>const</code> uygulatılır.</strong> Dizisini yalnızca okuyan bir fonksiyon bunu söyler ve içinde yanlışlıkla yapılan bir yazma derleme hatasına dönüşür.</li></ul><p>Çıktının düzenini merak eden bir okuyucu da bütün programı aklında tutmak yerine yalnızca <code>print_report</code>\'u okuyabilir.</p>'),
]
