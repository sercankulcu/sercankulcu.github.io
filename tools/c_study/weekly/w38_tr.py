# -*- coding: utf-8 -*-
CODE_38 = r'''#include <stdio.h>

struct point { int x, y; };

static inline int dist2(const struct point *p)
{
    return p->x * p->x + p->y * p->y;
}

int main(void)
{
    printf("%d\n", dist2(&(struct point){ 3, 4 }));

    int *a = (int[]){ 1, 2, 3 };
    a[1] = 20;
    printf("%d %d %d\n", a[0], a[1], a[2]);

    int total = 0;
    for (int i = 0; i < 3; i++) {
        struct point *p = &(struct point){ i, i + 1 };
        total += dist2(p);
    }
    printf("%d\n", total);
    return 0;
}
'''

CODE_MAX = r'''#include <stdio.h>

#define MAX_MACRO(a, b) ((a) > (b) ? (a) : (b))

static inline int max_int(int a, int b)
{
    return a > b ? a : b;
}

static int calls = 0;
static int f(int v) { calls++; return v; }

int main(void)
{
    int m = MAX_MACRO(f(3), f(5));
    printf("%d %d\n", m, calls);
    calls = 0;
    m = max_int(f(3), f(5));
    printf("%d %d\n", m, calls);
    return 0;
}
'''

CODE_JMP = r'''#include <stdio.h>
#include <setjmp.h>

static jmp_buf env;
static int code;

static void dive(int depth)
{
    printf("depth %d\n", depth);
    if (depth == 3) { code = depth * 10; longjmp(env, 1); }
    dive(depth + 1);
    printf("leaving %d\n", depth);
}

int main(void)
{
    volatile int passes = 0;
    if (setjmp(env) == 0) {
        passes++;
        dive(1);
    } else {
        printf("jumped back, code %d, passes %d\n", code, ++passes);
    }
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=38, title='Bileşik Sabitler',
         q='Bu program ne yazdırır?',
         code=CODE_38,
         answer='<pre>25\n1 20 3\n19</pre><p>Bileşik sabit (compound literal) adsız bir nesnedir. <code>(struct point){ 3, 4 }</code> 9 + 16 = 25 verir ve <code>(int[]){ 1, 2, 3 }</code> değiştirilebilir bir dizidir; bu yüzden <code>a[1] = 20</code> geçerlidir. Bir blok içindeki bileşik sabit o bloğun sonuna dek yaşar; bu nedenle her döngü turunun kendi noktası vardır: 1 + 5 + 13 = 19.</p>'),
    dict(kind='mc', week=38, title='volatile Neyi Güvence Eder',
         q='İki iş parçacığı, <code>volatile int counter</code> olarak bildirilmiş bir genel değişken üzerinde <code>counter++</code> çalıştırıyor. <code>volatile</code> bu program için ne yapar?',
         options=['Artırmayı bölünmez yapar, böylece iki iş parçacığı arasında hiçbir güncelleme kaybolmaz.',
                  'Her erişimin belleğe ulaşmasını zorlar, ama artırma hâlâ bir veri yarışı olarak kalır.',
                  'Artırmayı aynı iş parçacığının bütün öteki bellek işlemlerinden önceye sıralar.',
                  'Değişkenin iş parçacığına özgü olduğunu söyler, böylece her iş parçacığının kendi kopyası olur.'],
         ok=1,
         why='B: <code>volatile</code> yalnızca her okuma ve yazmanın gerçekten, program sırasıyla yapılmasını güvence eder. Bölünmezlik vermez, öteki değişkenlere göre sıralama da vermez; artırma yine yükle, topla, sakla adımlarından oluşur. <code>&lt;stdatomic.h&gt;</code> ya da bir muteks kullanın.'),
    dict(kind='mc', week=38, title='Başlıkta Yalın inline',
         q='Bir başlık, <code>static</code> olmadan <code>inline int max_int(int a, int b) { return a &gt; b ? a : b; }</code> tanımlıyor. <code>-O0</code> ile derlenen program <code>undefined reference to `max_int\'</code> hatasıyla bağlanamıyor. Neden?',
         options=['Bir <code>inline</code> fonksiyon başlıkta değil, yalnızca bir <code>.c</code> dosyasında tanımlanabilir',
                  'Başlığı içeren her dosya <code>max_int</code>\'i tanımlar, bağlayıcı da bütün kopyaları atar',
                  'Yalın <code>inline</code> dış tanım vermez; satır içine açılmayan bir çağrı ise bunu ister',
                  '<code>inline</code>, C derleyicilerinin kabul edip yok saydığı bir C++ özelliğidir'],
         ok=2,
         why='C: C\'de yalın bir <code>inline</code> tanımı yalnızca satır içi bir tanımdır, dış tanım değildir. <code>-O0</code>\'da derleyici çağrıyı satır içine açmaz ve dışarıdaki bir <code>max_int</code>\'e çağrı üretir; bunu sağlayan hiçbir çeviri birimi yoktur. <code>static inline</code> her dosyaya iç bağlantılı kendi kopyasını verir; hem eksik sembol hem de çoklu tanım sorunu ortadan kalkar. B şıkkı tam tersi hatayı anlatır; <code>inline</code> ise C99\'dan beri standart C\'dir.'),
    dict(kind='mc', week=38, title='Boyutunu Ağın Belirlediği Dizi',
         q='Bir sunucu fonksiyonu <code>int buffer[count];</code> ile başlıyor; <code>count</code> bir istemciden okunmuş. Asıl tehlike nedir?',
         options=['Dizi her çağrıda sıfırlanır, bu da sayı büyükken zaman kaybettirir',
                  'Değişken uzunluklu dizi heap\'te durur; çağıran serbest bırakmazsa sızar',
                  'Derleyici sayıyı ikinin kuvvetine yuvarlar; yazmalar sonun ötesine geçer',
                  'Büyük bir sayı yığını taşırır; program bunu algılayamaz ve ele alamaz'],
         ok=3,
         why='D: değişken uzunluklu dizi yığında ayrılır ve sınanabilecek bir hata değeri yoktur. On milyonluk bir sayı yığını aşar ve süreç ölümcül bir sinyalle sonlanır; yani herhangi bir istemci sunucuyu çökertebilir. <code>malloc</code> ise başarısızlıkta <code>NULL</code> döndürür ve bu denetlenebilir. VLA\'lar ilklenmez, heap\'te durmaz ve yuvarlanmaz.'),
    dict(kind='mc', week=38, title='volatile\'ın Doğru Bir Kullanımı',
         q='Aşağıdakilerden hangisi <code>volatile</code>\'ın doğru bir kullanımıdır?',
         options=['İki iş parçacığının aynı anda artırdığı bir sayaç',
                  'Bir sinyal işleyicisinin kurduğu <code>sig_atomic_t</code> bayrağı',
                  'Derleyici önbellekte tutsun diye büyük bir dizi',
                  '<code>-O2</code>\'de döngü hızlansın diye bir döngü değişkeni'],
         ok=1,
         why='B: bir sinyal işleyicisiyle paylaşılan bayrak <code>volatile sig_atomic_t</code> olmalıdır; yoksa ana döngü değeri bir yazmaçta tutup değişikliği hiç görmeyebilir. Öteki geçerli kullanımlar bellek eşlemeli donanım yazmaçları ve <code>setjmp</code> ile <code>longjmp</code> arasında değiştirilen yerel değişkenlerdir. <code>volatile</code> paylaşılan bir sayacı atomik yapmaz, önbellek hakkında hiçbir şey söylemez ve döngüyü hızlandırmaz, yavaşlatır.'),
    dict(kind='output', week=38, title='Makro mu static inline mı',
         q='Bu program ne yazdırır?',
         code=CODE_MAX,
         answer='<pre>5 3\n5 2</pre><p>Makro metin olarak yapıştırılır: <code>((f(3)) &gt; (f(5)) ? (f(3)) : (f(5)))</code>. Karşılaştırma için iki argüman da değerlendirilir, büyük olan da sonuç olarak bir kez daha değerlendirilir; bu yüzden <code>f</code> üç kez çalışır. <code>static inline</code> fonksiyon ise her fonksiyon çağrısı gibi her argümanı tam bir kez değerlendirir; derleyici onu yine de satır içine açabilir. İki çağrının sırası belirtilmemiştir, ama sayısı belirlidir.</p>'),
    dict(kind='output', week=38, title='Özyinelemeden Dışarı Atlamak',
         q='Bu program ne yazdırır?',
         code=CODE_JMP,
         answer='<pre>depth 1\ndepth 2\ndepth 3\njumped back, code 30, passes 2</pre><p><code>setjmp</code> ilk seferde 0 döndürür, bu yüzden <code>main</code> özyinelemeyi başlatır. 3. derinlikte <code>longjmp</code>, denetimi ikinci kez <code>setjmp</code> çağrısına, bu sefer 1 değeriyle döndürür ve üç <code>dive</code> çerçevesi atılır: hiçbir "leaving" satırı yazdırılmaz. <code>passes</code>, <code>setjmp</code> ile <code>longjmp</code> arasında değiştiği için <code>volatile</code> olmalıdır; böylece güvenilir biçimde 2 değerini taşır.</p>'),
    dict(kind='classic', week=38, title='Bileşik Sabit Değer Döndürmek',
         q='Bu fonksiyondaki hatayı bulun ve iki doğru seçenek verin.',
         code=r'''int *default_limits(void)
{
    return (int[]){ 10, 20, 30 };
}''',
         answer='<p>Bir fonksiyonun içindeki bileşik sabit değer otomatik ömürlüdür: yerel bir dizi gibi, kapsayan bloğun sonuna dek yaşar. Fonksiyon onun adresini döndürür; bu yüzden çağıran sarkan bir işaretçi alır ve onun üzerinden okumak tanımsız davranıştır. Bir sonraki çağrı yığının o bölümünün üzerine yazana dek çalışıyormuş gibi bile görünebilir.</p><p>Seçenekler: veriyi statik yapmak, <code>static const int limits[] = { 10, 20, 30 }; return limits;</code> (ve dönüş türünü <code>const int *</code> yapmak); belleği çağıranın vermesi, <code>void default_limits(int out[3])</code>; ya da değerleri bir yapıya koyup yapıyı değer olarak döndürmek. <code>malloc</code> ile ayırmak da çalışır, ama o zaman bloğu çağıranın serbest bırakması gerekir.</p>'),
    dict(kind='classic', week=38, title='Hiç Bitmeyen Döngü',
         q='Bir sinyal işleyicisi <code>ready = 1</code> yapıyor, <code>main</code> de aşağıdaki döngüyle bekliyor. <code>-O0</code> ile çalışıyor; <code>-O2</code> ile hiç bitmiyor. Nedenini açıklayın ve düzeltin. <code>ready</code>\'yi ikinci bir <em>iş parçacığı</em> kursaydı aynı düzeltme doğru olur muydu?',
         code=r'''static int ready = 0;

/* in main */
while (ready == 0) {
}''',
         answer='<p>Döngünün gövdesinde <code>ready</code>\'yi değiştiren hiçbir şey yoktur ve derleyici arada çalışan işleyiciyi göremez. Bu yüzden <code>-O2</code>\'de <code>ready</code>\'yi döngüden önce bir kez yükler ve döngü sonsuz olur. Sinyal işleyicisi için düzeltme <code>static volatile sig_atomic_t ready = 0;</code> bildirimidir: <code>volatile</code> her turda gerçek bir yüklemeyi zorlar, <code>sig_atomic_t</code> ise bir sinyal araya girse de güvenle okunup yazılabilen türdür.</p><p>İkinci bir iş parçacığı için düzeltme <code>volatile</code> değildir. İki iş parçacığının senkronizasyonsuz erişimi <code>volatile</code> ile de bir veri yarışıdır; <code>volatile</code>, <code>ready</code>\'nin haber verdiği veriye göre bir sıralama da sağlamaz. <code>&lt;stdatomic.h&gt;</code>\'taki <code>atomic_int</code> ya da daha iyisi, bir mutex ile bir koşul değişkeni kullanılmalıdır; böylece bekleyen iş parçacığı boşuna dönmek yerine uyur.</p>'),
    dict(kind='classic', week=38, title='longjmp\'ın Atladıkları',
         q='Aşağıdaki kodda <code>parse_all</code>, ayrıştırıcının derinliklerinden <code>longjmp(on_error, 1)</code> çağırabiliyor. Çağırdığında ne bozulur, bunun yerine ne kullanırdınız?',
         code=r'''if (setjmp(on_error) == 0) {
    FILE *f = fopen(path, "r");
    char *buf = malloc(4096);
    parse_all(f, buf);
    free(buf);
    fclose(f);
} else {
    fprintf(stderr, "parse error\n");
}''',
         answer='<p><code>longjmp</code>, <code>setjmp</code>\'in kaydettiği durumu geri yükler ve aradaki bütün çerçeveleri, oralarda hiçbir kod çalıştırmadan atar. C\'de yıkıcılar yoktur; bu yüzden <code>parse_all</code>\'dan sonraki <code>free</code> ve <code>fclose</code> atlanır: tampon sızar ve dosya açık kalır. Her ayrıştırma hatası yeniden sızdırır. Üstelik <code>f</code> ve <code>buf</code> ilk dalın yerel değişkenleridir; temizlik için <code>else</code> dalından onlara ulaşılamaz. Atlamadan sonra okunması gereken bir yerel değişken, <code>setjmp</code>\'ten önce dışarıda bildirilmeli ve arada değiştiriliyorsa <code>volatile</code> olmalıdır.</p><p>Daha iyi araç, 27. haftadaki hata sözleşmesidir: her ayrıştırma fonksiyonu bir durum döndürür, her çağıran onu denetleyip yukarı iletir ve en üst düzey kaynakları tek bir <code>goto cleanup</code> yolunda bırakır. <code>setjmp</code>/<code>longjmp</code> ancak iki nokta arasında hiçbir kaynak tutulmuyorsa düşünülmeye değer.</p>'),
]
