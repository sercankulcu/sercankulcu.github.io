# "C ile Programlama" dersi, Ileri duzey (29-42. haftalar) calisma sorulari, Turkce surum.
# Kod ve program ciktilari Ingilizce surumle aynidir.

CODE_30 = r'''#include <stdio.h>
#include <stdlib.h>

static int cmp_int(const void *a, const void *b)
{
    int x = *(const int *)a;
    int y = *(const int *)b;
    return (x > y) - (x < y);
}

static int add(int a, int b) { return a + b; }
static int mul(int a, int b) { return a * b; }

typedef struct {
    const char *name;
    int (*fn)(int, int);
} Command;

int main(void)
{
    int v[] = { 30, -5, 12, 7, -20 };
    size_t n = sizeof v / sizeof v[0];
    qsort(v, n, sizeof v[0], cmp_int);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", v[i]);
    }
    printf("\n");

    int key = 12;
    int *hit = bsearch(&key, v, n, sizeof v[0], cmp_int);
    printf("index of 12: %td\n", hit - v);
    key = 8;
    printf("8 found: %d\n", bsearch(&key, v, n, sizeof v[0], cmp_int) != NULL);

    static const Command table[] = { { "add", add }, { "mul", mul } };
    for (size_t i = 0; i < 2; i++) {
        printf("%s(6, 7) = %d\n", table[i].name, table[i].fn(6, 7));
    }
    return 0;
}
'''

CODE_32 = r'''#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

static void push_front(Node **head, int value)
{
    Node *n = malloc(sizeof *n);
    if (n == NULL) exit(1);
    n->value = value;
    n->next = *head;
    *head = n;
}

static void remove_value(Node **head, int value)
{
    for (Node **link = head; *link != NULL; link = &(*link)->next) {
        if ((*link)->value == value) {
            Node *dead = *link;
            *link = dead->next;
            free(dead);
            return;
        }
    }
}

static void print_list(const Node *n)
{
    for (; n != NULL; n = n->next) {
        printf("%d ", n->value);
    }
    printf("\n");
}

int main(void)
{
    Node *head = NULL;
    push_front(&head, 30);
    push_front(&head, 20);
    push_front(&head, 20);
    push_front(&head, 10);
    print_list(head);
    remove_value(&head, 20);
    print_list(head);
    remove_value(&head, 10);
    print_list(head);
    remove_value(&head, 99);
    remove_value(&head, 30);
    print_list(head);
    printf("empty: %d\n", head == NULL);
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
'''

CODE_35 = r'''#include <stdio.h>

static int tests_run = 0, tests_failed = 0;

#define CHECK(cond) do {                          \
    tests_run++;                                  \
    if (!(cond)) {                                \
        tests_failed++;                           \
        printf("FAIL: %s\n", #cond);              \
    }                                             \
} while (0)

static int clamp(int x, int lo, int hi)
{
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

int main(void)
{
    CHECK(clamp(5, 0, 10) == 5);
    CHECK(clamp(-3, 0, 10) == 0);
    CHECK(clamp(10, 0, 10) == 9);
    if (tests_run > 2)
        CHECK(clamp(99, 0, 10) == 10);
    else
        CHECK(0);
    printf("%d run, %d failed\n", tests_run, tests_failed);
    return tests_failed != 0;
}
'''

CODE_36 = r'''#include <stdio.h>
#include <limits.h>

static int add_fits(int a, int b)
{
    if (b > 0 && a > INT_MAX - b) return 0;
    if (b < 0 && a < INT_MIN - b) return 0;
    return 1;
}

int main(void)
{
    printf("%d\n", add_fits(INT_MAX, 1));
    printf("%d\n", add_fits(INT_MAX, -1));
    printf("%d\n", add_fits(INT_MIN, -1));
    printf("%d\n", add_fits(INT_MIN, 1));
    printf("%d\n", add_fits(5, 6));

    unsigned int u = UINT_MAX;
    u = u + 1;
    printf("%u\n", u);
    return 0;
}
'''

CODE_37 = r'''#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
#include <string.h>

int main(void)
{
    uint32_t v = 0x12345678u;
    uint8_t b[4];
    b[0] = (uint8_t)(v >> 24);
    b[1] = (uint8_t)(v >> 16);
    b[2] = (uint8_t)(v >> 8);
    b[3] = (uint8_t)v;
    for (int i = 0; i < 4; i++) {
        printf("%02X ", (unsigned)b[i]);
    }
    printf("\n");

    uint32_t back = ((uint32_t)b[0] << 24) | ((uint32_t)b[1] << 16)
                  | ((uint32_t)b[2] << 8)  |  (uint32_t)b[3];
    printf("%" PRIu32 "\n", back);

    const char *s = "h\xC3\xA9llo";
    size_t chars = 0;
    for (const unsigned char *p = (const unsigned char *)s; *p != '\0'; p++) {
        if ((*p & 0xC0) != 0x80) chars++;
    }
    printf("bytes=%zu chars=%zu\n", strlen(s), chars);
    return 0;
}
'''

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

QUESTIONS = [
    dict(kind='mc', week=29, title='nm Çıktısını Okumak',
         q='<code>nm helpers.o</code> komutu, <code>grow</code> fonksiyonunu <code>t</code> harfiyle, <code>stack_create</code> fonksiyonunu ise <code>T</code> harfiyle listeliyor. Bu fark size ne söyler?',
         options=['İkisi de bu dosyada tanımlıdır, ancak <code>grow</code> <code>static</code> olduğu için başka dosyalarca görülmez.',
                  'İkisi de bu dosyada tanımlıdır, ancak <code>grow</code> hâlâ tanımsızdır ve başka bir nesne dosyasından sağlanmalıdır.',
                  '<code>grow</code> fonksiyonu veri bölümünde, <code>stack_create</code> fonksiyonu ise metin bölümünde yer alır.',
                  '<code>grow</code> fonksiyonu kütüphaneden dışarı aktarılır, <code>stack_create</code> ise dosyaya özel kalır.'],
         ok=0,
         why='A: iki harf de simgenin bu nesne dosyasının metin bölümünde tanımlı olduğunu gösterir. Büyük harf dış bağlantıyı, küçük harf ise <code>static</code>\'in ürettiği iç bağlantıyı belirtir. Tanımsız bir simge <code>U</code> ile gösterilirdi.'),
    dict(kind='mc', week=29, title='Kütüphane Nesnelerden Sonra',
         q='<code>libintarray.a</code> bu fonksiyonu içerdiği hâlde <code>gcc -lintarray main.c -o app</code> komutu "undefined reference to <code>intarray_create</code>" hatasıyla düşüyor. Çözüm nedir?',
         options=['Kütüphane her adrese yüklenebilsin diye <code>-fPIC</code> eklemek.',
                  'Kütüphaneyi kaynağın arkasına almak: <code>gcc main.c -lintarray -o app</code>.',
                  'Arşivin adını, <code>lib</code> öneki ile başlamayacak biçimde yeniden adlandırmak.',
                  'Bağlayıcı zaten geçerli dizine baktığı için <code>-L.</code> seçeneğini kaldırmak.'],
         ok=1,
         why='B: bağlayıcı bağımsız değişkenlerini soldan sağa okur ve bir kütüphaneden yalnızca o ana dek tanımsız olduğu bilinen simgeleri karşılayan üyeleri alır. Kütüphane başa konursa <code>main.c</code> henüz bir şey istemeden incelenir ve hiçbir şey çıkarılmaz. Kütüphaneler, onları kullanan dosyalardan sonra gelir.'),
    dict(kind='output', week=30, title='Sıralama ve Çağrı Dağıtımı',
         q='Bu program ne yazdırır?',
         code=CODE_30,
         answer='<pre>-20 -5 7 12 30 \nindex of 12: 3\n8 found: 0\nadd(6, 7) = 13\nmul(6, 7) = 42</pre><p><code>qsort</code> diziyi karşılaştırıcıyla sıralar; <code>bsearch</code> de dizi artık aynı karşılaştırıcıya göre sıralı olduğu için çalışır. Tablo her satırda bir fonksiyon işaretçisi tutar, bu yüzden <code>table[i].fn(6, 7)</code> önce <code>add</code>, sonra <code>mul</code> fonksiyonunu çağırır. İlk satır bir boşlukla biter, çünkü her sayının ardından bir boşluk yazdırılır.</p>'),
    dict(kind='mc', week=30, title='Değişken Sayıda Bağımsız Değişkende Terfi',
         q='<code>f(2, 1.5f, 2.5f)</code> biçiminde çağrılan değişken bağımsız değişkenli bir fonksiyonun içinde, iki float bağımsız değişken nasıl okunmalıdır?',
         options=['<code>va_arg(args, float)</code> ile, çünkü çağıranın yazdığı tür budur.',
                  '<code>va_arg(args, double)</code> ile, çünkü <code>...</code> içindeki float, double\'a terfi eder.',
                  '<code>va_arg(args, int)</code> ile, çünkü sayı bağımsız değişkeni gerisinin türünü belirler.',
                  '<code>va_arg(args, long double)</code> ile, çünkü hep en geniş kayan noktalı tür kullanılır.'],
         ok=1,
         why='B: değişken bölümdeki bağımsız değişkenler varsayılan terfilerden geçer; bu yüzden bir <code>float</code>, <code>double</code> olarak gelir (<code>int</code>\'ten dar olan her şey de <code>int</code> olarak gelir). <code>va_arg</code>\'dan <code>float</code> istemek her zaman yanlıştır ve çalışma zamanında verdiğiniz türü hiçbir şey denetlemez.'),
    dict(kind='mc', week=31, title='Programdan Çıkış Yolları',
         q='Bir program, geçici bir dosyayı silen bir temizlik fonksiyonunu <code>atexit</code> ile kaydediyor. Hangi durumda dosya yine de silinir?',
         options=['Program, bir yardımcı fonksiyonun derinliklerinden <code>_Exit(1)</code> çağırır.',
                  'Program, bozuk veri algıladıktan sonra <code>abort()</code> çağırır.',
                  'Program, bir yardımcı fonksiyonun derinliklerinden <code>exit(1)</code> çağırır.',
                  'Program, işin ortasında bir bellek erişim ihlaliyle öldürülür.'],
         ok=2,
         why='C: <code>exit</code> (tıpkı <code>main</code>\'den dönmek gibi) kayıtlı işleyicileri çalıştırır ve akışları boşaltır. <code>_Exit</code> ve <code>abort</code> ikisini de atlar; ölümcül bir sinyal ise işleyicilere hiç ulaşmaz. Bu yüzden her koşulda yapılması gereken temizlik tek başına <code>atexit</code>\'e güvenemez.'),
    dict(kind='output', week=32, title='İşaretçiye İşaretçiyle Silme',
         q='Bu program ne yazdırır?',
         code=CODE_32,
         answer='<pre>10 20 20 30 \n10 20 30 \n20 30 \n20 \nempty: 0</pre><p>İlk <code>remove_value(&amp;head, 20)</code> yalnızca 20 değerini tutan ilk düğümü siler, çünkü fonksiyon tek silmeden sonra döner. 10\'u silmek, özel bir durum gerekmeden çağıranın <code>head</code> değişkenini <code>link</code> üzerinden değiştirir; 99\'u silmek hiçbir şeyi değiştirmez. Liste ikinci 20 ile sona erer, bu yüzden boş değildir.</p>'),
    dict(kind='mc', week=33, title='Sıralı Girdi ve Ağaçlar',
         q='Sıradan bir ikili arama ağacına 1, 2, 3, ..., 1000 anahtarları bu sırayla eklenir. Ortaya çıkan ağacın biçimi nedir ve bir arama neye mal olur?',
         options=['Yüksekliği yaklaşık 10 olan dengeli bir ağaç; bu yüzden arama O(log n) adım sürer.',
                  'Yüksekliği 1000 olan bir zincir, çünkü her anahtar öncekinin sağ çocuğu olur.',
                  'Biçimi, anahtarlar için seçilen sağlama (hash) fonksiyonuna bağlı olan bir ağaç.',
                  'Yüksekliği 1000 olan bir zincir, ama arama yine de O(log n) kalır.'],
         ok=1,
         why='B: her yeni anahtar öncekilerin hepsinden büyüktür; bu yüzden son düğümün sağına gider ve ağaç bağlı listeye dönüşür. Arama O(n) olur. Sıradan bir ağacın en kötü durum güvencesi yoktur; AVL ve kırmızı-siyah gibi kendini dengeleyen türler dönüşümlerle bu güvenceyi geri getirir.'),
    dict(kind='classic', week=33, title='Sağlama Tablosunu Büyütmek',
         q='Zincirlemeli bir sağlama tablosu, yük çarpanı yaklaşık 0,75\'i geçince kova sayısını ikiye katlıyor. Mevcut her kaydın neden yeniden sağlanması gerekir ve ekleme neden hâlâ amortize O(1)\'dir?',
         answer='<p>Bir kaydın kovası <code>hash(key) % bucket_count</code> ile bulunur. Kova sayısı değişince sonuç neredeyse her anahtar için değişir; eski kovasında bırakılan bir kayda, arama şimdi hangi dizini hesaplıyorsa orada ulaşılamaz. Bu yüzden büyütmenin maliyeti O(n)\'dir.</p><p>Sayı her seferinde iki katına çıktığı için bu pahalı adım seyrek yaşanır: n eklemedeki bütün yeniden boyutlandırmaların toplam işi n ile orantılıdır. Eklemelere yayıldığında her biri ortalamada O(1)\'e mal olur; büyüyen dizide de durum aynıdır.</p>'),
    dict(kind='mc', week=34, title='Döngü Sırası ve Önbellek Satırları',
         q='Bir program büyük bir <code>int m[ROWS][COLS]</code> dizisinin her elemanını iki kez topluyor: bir kez satır dizini dış döngüdeyken, bir kez de sütun dizini dış döngüdeyken. İkisi de aynı toplamı verir. Hangi ifade doğrudur?',
         options=['İki döngünün maliyeti aynıdır, çünkü toplama sayısı ve büyük O aynıdır.',
                  'Sütun dış döngülü olan daha hızlıdır, çünkü derleyici onu vektörleştirilmiş bir döngüye çevirir.',
                  'Satır dış döngülü olan daha hızlıdır, çünkü belleği sırayla okur ve önbellek satırını kullanır.',
                  'Satır dış döngülü olan daha hızlıdır, çünkü ötekinden daha az toplama işlemi yapar.'],
         ok=2,
         why='C: C dizileri satır satır saklar ve donanım yaklaşık 64 baytlık önbellek satırlarının tamamını getirir. Satır dış döngülü olan, getirilen her satırdaki bütün int\'leri kullanır ve önceden getirici (prefetcher) de yardımcı olur; sütun dış döngülü olan ise her adımda bir satır boyu atlar. İşlem sayısı aynıdır, ama önbellek ıskalama sayısı aynı değildir.'),
    dict(kind='output', week=35, title='İş Başında Bir Test Makrosu',
         q='Bu program ne yazdırır?',
         code=CODE_35,
         answer='<pre>FAIL: clamp(10, 0, 10) == 9\n4 run, 1 failed</pre><p>Makro, başarısız olan koşulu <code>#cond</code> ile metne çevirir; böylece rapor, sınanan ifadeyi yazıldığı gibi gösterir. Gövdeyi <code>do { ... } while (0)</code> içine almak, <code>CHECK(...);</code> çağrısının <code>else</code>\'in önünde güvenle durmasını sağlar. Birinci, ikinci ve dördüncü denetim geçer; üçüncüsü başarısız olur, çünkü <code>clamp</code> 9 değil 10 döndürür.</p>'),
    dict(kind='output', week=36, title='Toplamadan Önce Denetlemek',
         q='Bu program ne yazdırır? (<code>INT_MAX</code> ve <code>INT_MIN</code>, <code>int</code> türünün en büyük ve en küçük değerleridir.)',
         code=CODE_36,
         answer='<pre>0\n1\n0\n1\n1\n0</pre><p><code>add_fits</code>, hiçbir toplama yapılmadan önce işlenenleri sınırlara karşı sınar; bu yüzden işaretli taşma hiç oluşmaz. <code>INT_MAX + 1</code> ve <code>INT_MIN + (-1)</code> reddedilir (0), öteki toplamlar sığar (1). Son satır <code>0</code>\'dır, çünkü işaretsiz aritmetik, genişliğin kuvvetini modül alan bir sarma olarak tanımlıdır.</p>'),
    dict(kind='mc', week=36, title='Eniyileyicinin Sildiği Denetim',
         q='Bir fonksiyon, <code>int</code> toplamı <code>a + b</code>\'nin taştığını anlamak için <code>if (a + b &lt; a) return ERROR;</code> içeriyor ve <code>b</code>\'nin negatif olmadığı biliniyor. Eniyileyen bir derleyici bunu neden silebilir?',
         options=['İşaretli taşma tanımsızdır; derleyici taşmanın olmadığını varsayıp sınamayı daima yanlış sayabilir.',
                  'İşaretli taşma gerçekleşime bağlıdır, derleyici sardığını belgelediği için sınama gereksizdir.',
                  'İki <code>int</code> değerin karşılaştırması belirtilmemiş olduğundan derleyici sonucu seçebilir.',
                  '<code>a + b</code> ifadesi <code>unsigned</code>\'a terfi eder, bu yüzden asla <code>a</code>\'dan küçük olamaz.'],
         ok=0,
         why='A: işaretli bir toplamanın taşması tanımsız davranıştır; bu yüzden derleyici bunun hiç olmayacağı gibi düşünür. Negatif olmayan <code>b</code> için toplam hiçbir zaman <code>a</code>\'dan küçük olmaz ve dal ölü koda dönüşür. Denetim işlemden önce yapılmalıdır; örneğin <code>a</code> ile <code>INT_MAX - b</code> karşılaştırılarak.'),
    dict(kind='output', week=37, title='Baytlar ve Karakterler',
         q='Bu program ne yazdırır? (<code>\\xC3\\xA9</code> kaçışı, vurgulu e harfinin UTF-8 kodlamasıdır.)',
         code=CODE_37,
         answer='<pre>12 34 56 78 \n305419896\nbytes=6 chars=5</pre><p>Kaydırmalar değerin kendisi üzerinde çalışır, bellek gösterimi üzerinde değil; bu yüzden baytlar her makinede en anlamlı bayt önce olacak biçimde çıkar ve çözücü 0x12345678 = 305419896 değerini yeniden kurar. Vurgulu e iki bayt tuttuğu için <code>strlen</code> 6 der; yalnızca devam baytı (<code>10xxxxxx</code>) olmayan baytları saymak 5 karakter verir.</p>'),
    dict(kind='mc', week=37, title='64 Bitlik Tür Seçmek',
         q='Bir program, birkaç gigabayta varan dosya boyutlarını <code>long</code> içinde saklıyor ve Linux\'ta doğru çalışıyor. Bir meslektaşınız onu 64 bitlik Windows için derlemek istiyor. Sorun ve çözüm nedir?',
         options=['Windows\'ta <code>long</code> 4 bayttır; <code>&lt;stdint.h&gt;</code>\'taki <code>int64_t</code> kullanılmalıdır.',
                  'Windows\'ta <code>long</code> her zaman işaretlidir; bu yüzden değişken <code>unsigned long</code> bildirilmelidir.',
                  'Windows tamsayıları büyük uçlu saklar; bu yüzden her değer kullanılmadan önce <code>htonl</code> ile çevrilmelidir.',
                  '<code>long</code> türü iki sistemde de 8 bayttır, bu yüzden hiçbir değişiklik gerekmez.'],
         ok=0,
         why='A: standart <code>long</code> için yalnızca 32 biti güvence eder. LP64\'te (Linux, macOS) 8 bayt, LLP64\'te (64 bitlik Windows) ise 4 bayttır. <code>int64_t</code> gereken genişliği tam olarak belirtir; yazdırmak için <code>&lt;inttypes.h&gt;</code>\'taki <code>PRId64</code> kullanılır.'),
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
    dict(kind='mc', week=39, title='Sessiz Boru Okuyucusu',
         q='Bir ebeveyn süreç boru oluşturup çatallanıyor; çocuk süreç, dosya sonuna dek borudan okuyor. Ebeveyn verisini yazıyor, sonra çocuğu bekliyor, ama çocuk hiç bitmiyor. En olası neden nedir?',
         options=['Çocuk, okuduktan sonra <code>_exit</code> yerine <code>exit</code> çağırmalıydı.',
                  'Boru tamponu doludur, çünkü bir boru aynı anda en çok bir bayt tutabilir.',
                  'Ebeveyn yazma ucunu hâlâ açık tutuyor, okuyucu dosya sonunu hiç görmüyor.',
                  'Çocuk, okuyabilmek için önce ebeveyn üzerinde <code>waitpid</code> çağırmalıdır.'],
         ok=2,
         why='C: okuyucu, dosya sonunu ancak yazma ucunun bütün kopyaları, ebeveynin kendi kopyası da dâhil, kapandığında görür. Her süreç kullanmadığı boru uçlarını kapatmalıdır; bu yüzden ebeveyn beklemeye geçmeden önce yazma ucunu kapatmalıdır.'),
    dict(kind='mc', week=40, title='recv Sıfır Döndürürse',
         q='Bir TCP sunucusunda <code>recv(conn, buf, sizeof buf, 0)</code> çağrısı 0 döndürüyor. Bunun anlamı nedir?',
         options=['Karşı taraf sıfır uzunlukta bir ileti gönderdi ve bağlantı hâlâ açıktır.',
                  'Alma zaman aşımı süresi doldu ve çağrının hemen yinelenmesi gerekir.',
                  'Çağrı bir sinyalle kesildi, bu yüzden yeniden denenmelidir, başka bir şey yapılmaz.',
                  'Karşı taraf bağlantıyı düzgünce kapattı, artık veri gelmeyecek.'],
         ok=3,
         why='D: sıfır, akışın sonu demektir; karşı tarafın normal kapanışıdır. Hata ise negatif bir değer döndürür ve nedeni <code>errno</code> içindedir (<code>EINTR</code>, zaman aşımında <code>EAGAIN</code>, <code>ECONNRESET</code> vb.). TCP bayt akışı taşıdığı için boş ileti diye bir şey yoktur.'),
    dict(kind='classic', week=40, title='TCP Üzerinde İleti Sınırları',
         q='Bir istemci, 5 baytlık "HELLO" ve "WORLD" iletileriyle <code>send</code> işlevini iki kez çağırıyor. Sunucu, 100 baytlık bir tamponla <code>recv</code> işlevini bir kez çağırıyor. Ne alabilir ve bir protokol buna nasıl karşılık vermelidir?',
         answer='<p>On baytın hepsini birden, ilk iletinin yalnızca bir kısmını ya da bu ikisinin arasında herhangi bir şeyi alabilir; çünkü TCP bir bayt akışı iletir ve verinin nasıl gönderildiğine dair bir kayıt tutmaz. Bir <code>recv</code>, bir <code>send</code> demek değildir.</p><p>Protokol ileti sınırlarını kendisi işaretlemelidir; bir ayraç, sabit bir boyut ya da bir uzunluk öneki ile. Alıcı da eksiksiz bir ileti oluşana dek baytları biriktirmelidir. Uzunluk öneki <code>htonl</code> ve <code>ntohl</code> ile çevrilmeli ve karşı taraf kötü niyetli olabileceğinden, bellek ayrılmadan önce sınırlanmalıdır. Gönderme de döngü ister, çünkü <code>send</code> istenenden azını aktarabilir.</p>'),
    dict(kind='mc', week=41, title='Bir Koşulu Beklemek',
         q='<code>pthread_cond_wait</code> neden bir <code>if</code> içinde değil de, yüklemi yeniden sınayan bir <code>while</code> döngüsü içinde çağrılmalıdır?',
         options=['Çağrı koşul doğru olmadan uyanabilir; öğeyi başka iş parçacığı önce alabilir.',
                  'Muteks çağrıdan önce bırakılmadıkça çağrı hemen geri döner ve bekleme yapmaz.',
                  'Döngü muteksi kilitli tutar, bir <code>if</code> deyimi ise onu bırakırdı.',
                  'Sinyalleri sayan şey bu döngüdür, böylece sinyallerin hiçbiri kaybolmaz.'],
         ok=0,
         why='A: sahte uyanmalara izin verilir ve sinyal ile bekleyenin muteksi yeniden alması arasında başka bir iş parçacığı beklenen şeyi tüketebilir. Her uyanmadan sonra yüklemi yeniden sınamak tek doğru kalıptır; <code>if</code> ise nadiren ve yük altında ortaya çıkan bir hata üretir.'),
    dict(kind='classic', week=41, title='Veri Yarışı Neden Tanımsızdır',
         q='İki iş parçacığı, paylaşılan bir <code>int</code> üzerinde hiçbir eşzamanlama olmadan <code>counter++</code> çalıştırıyor. Standardın bunu sonucun yalnızca yanlış bir sayı olması diye değil de neden tanımsız davranış diye adlandırdığını açıklayın.',
         answer='<p>Artırma üç adımdır (yükle, topla, sakla); bu yüzden iç içe geçen iki iş parçacığı bir güncellemeyi kaybedebilir. Bu tek başına yalnızca yanlış bir değer verirdi. Ama standart daha da ileri gider: eşzamanlama olmadan, en az biri yazan iki iş parçacığının bir nesneye erişmesi bir veri yarışıdır ve veri yarışı, programdan bütün gereksinimleri geri çeker.</p><p>Bu nedenle derleyici değişkeni bir yazmaçta tutabilir, erişimleri yeniden sıralayabilir ya da hiçbir yarış olmadığı varsayımıyla eniyileme yapabilir. Hangi iç içe geçmenin olduğunu sormak, dilin vermediği bir güvenceyi baştan varsaymaktır. Çözüm bir muteks ya da <code>&lt;stdatomic.h&gt;</code>\'taki bir atomik türdür; <code>volatile</code> yardımcı olmaz.</p>'),
    dict(kind='classic', week=42, title='Tanımsız Davranış Neden Var',
         q='C, işaretli tamsayı taşmasını sarmayı zorunlu kılmak yerine tanımsız bırakır. Mühendislik gerekçelerini verin ve bu kararın bedelini kimin ödediğini söyleyin.',
         answer='<p>Sarmayı zorunlu kılmanın iki bedeli olurdu. Taşmada tuzağa düşen ya da başka bir gösterim kullanan makineler her aritmetik işlemde ek komutlara ihtiyaç duyardı; eniyileyici de <code>i + 1 &gt; i</code> varsayımını yapamazdı, oysa döngü sayaçlarını yazmaçlarda tutmasını ve döngüleri vektörleştirmesini sağlayan şey budur.</p><p>Durumu tanımsız bırakmak her doğru programa azami hız ve taşınabilirlik verir; bedeli, gerçekten taşan ve hiçbir güvence alamayan nadir programa yükler. C\'nin baştan sona yaptığı pazarlık budur; doğru olup olmadığı hâlâ tartışılır, ama bu bir kaza değil, tutarlı bir karardır.</p>'),
]
