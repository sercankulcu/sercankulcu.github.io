# Hafta 35 çalışma soruları: Hata Ayıklama, Test ve Analiz (Türkçe sürüm).
# Kod ve program çıktıları İngilizce sürümle aynıdır.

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

CODE_REDUCE = r'''#include <stdio.h>
#include <string.h>

/* The "bug": the program fails when an 'x' comes before a 'y'. */
static int fails(const char *s)
{
    const char *x = strchr(s, 'x');
    return x != NULL && strchr(x, 'y') != NULL;
}

int main(void)
{
    char in[] = "abxcdyxef";
    int tests = 0;
    for (size_t i = 0; in[i] != '\0'; ) {
        char trial[sizeof in];
        memcpy(trial, in, i);
        strcpy(trial + i, in + i + 1);      /* drop character i */
        tests++;
        if (fails(trial)) strcpy(in, trial); /* keep the smaller */
        else i++;
    }
    printf("reduced to \"%s\" after %d tests\n", in, tests);
    return 0;
}
'''

CODE_CHECKEQ = r'''#include <stdio.h>

static int run = 0, failed = 0;

#define CHECK_EQ(actual, expected) do {                     \
    int a_ = (actual), e_ = (expected);  run++;             \
    if (a_ != e_) {                                         \
        failed++;                                           \
        printf("FAIL %s was %d, expected %d\n", #actual, a_, e_); \
    }                                                       \
} while (0)
static int max3(int a, int b, int c)
{
    int m = a > b ? a : b;
    return m > c ? m : b;                       /* bug */
}

int main(void)
{
    CHECK_EQ(max3(3, 2, 1), 3);
    CHECK_EQ(max3(1, 2, 3), 3);
    CHECK_EQ(max3(2, 1, 0), 2);
    printf("%d run, %d failed\n", run, failed);
    return failed != 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=35, title='İş Başında Bir Test Makrosu',
         q='Bu program ne yazdırır?',
         code=CODE_35,
         answer='<pre>FAIL: clamp(10, 0, 10) == 9\n4 run, 1 failed</pre><p>Makro, başarısız olan koşulu <code>#cond</code> ile metne çevirir; böylece rapor, sınanan ifadeyi yazıldığı gibi gösterir. Gövdeyi <code>do { ... } while (0)</code> içine almak, <code>CHECK(...);</code> çağrısının <code>else</code>\'in önünde güvenle durmasını sağlar. Birinci, ikinci ve dördüncü denetim geçer; üçüncüsü başarısız olur, çünkü <code>clamp</code> 9 değil 10 döndürür.</p>'),
    dict(kind='mc', title='Bu Değişkeni Kim Değiştirdi?',
         q="<code>total</code> değişkeni ilk değerini aldıktan sonra doğru, ama ileride bir şekilde 0 oluyor ve programın hangi bölümünün ona yazdığını bilmiyorsunuz. Suçluyu en doğrudan hangi GDB aracı bulur?",
         options=["<code>main</code>'e bir kesme noktası koyup değer değişene dek <code>next</code> ile ilerlemek.",
                  "Onu değiştiren komutta duran bir izleme noktası (watchpoint): <code>watch total</code>.",
                  "Değişkeni kullanan her fonksiyonu listeleyen <code>backtrace</code> komutu.",
                  "Her yerel değişkenin en son nereye yazıldığını gösteren <code>info locals</code> komutu."],
         ok=1,
         why="B: izleme noktası, değişkeni değiştiren komut hangisiyse orada durur; eski ve yeni değeri ve çağrı yığınını gösterir. Yazmanın nerede olduğunu bilmeniz gerekmez. <code>next</code> ile ilerlemek ilke olarak işe yarar ama binlerce adım sürebilir; <code>backtrace</code> geçmişi değil o anki çağrı zincirini, <code>info locals</code> da yalnızca o anki değerleri gösterir."),
    dict(kind='mc', title='Optimize Edilip Kaldırılmış',
         q="Hata ayıklarken GDB değişkenler için sürekli <code>&lt;optimized out&gt;</code> yazıyor ve <code>next</code> satırlar arasında ileri geri atlıyor. Neyi değiştirmelisiniz?",
         options=["Derleyici bütün değişkenleri tutsun diye <code>-Wall -Wextra</code> eklemek.",
                  "Programı, eksik hata ayıklama bilgisini geri getiren Valgrind altında çalıştırmak.",
                  "Makine kodu kaynağı satır satır izlesin diye <code>-O0 -g</code> ile yeniden derlemek.",
                  "GDB her değişkeni izlesin diye <code>next</code> yerine <code>step</code> kullanmak."],
         ok=2,
         why="C: program optimizasyonla derlenmiştir; optimizasyon değişkenleri yazmaçlarda tutar ya da kaldırır, satırları birleştirip yeniden sıralar ve fonksiyonları satır içine alır. <code>-g</code> ile <code>-O0</code>'da her kaynak satırı kendi komutlarına karşılık gelir ve her değişkenin bellekte bir yeri vardır. Uyarılar kod üretimini etkilemez; <code>step</code> de <code>next</code>'ten yalnızca çağrıların içine girmesiyle ayrılır."),
    dict(kind='mc', title='Tam Kapsam',
         q="Bir test takımı bir kütüphanede %100 satır kapsamına ulaşıyor. Bu neyi kanıtlar?",
         options=["Her satırın en az bir kez çalıştığını; herhangi bir sonucun denetlendiğini değil.",
                  "Kütüphanenin, çağıranların ulaşabileceği hiçbir girdide hata içermediğini.",
                  "Kütüphanedeki dalların her birleşiminin çalıştırılmış olduğunu.",
                  "Sonraki bir değişiklik hata getirdiğinde testlerin mutlaka başarısız olacağını."],
         ok=0,
         why="A: kapsam yalnızca hangi satırların çalıştığını kaydeder. Her fonksiyonu çağıran ama hiçbir şeyi denetlemeyen bir takım %100'e ulaşır ve hiçbir hata bulmaz; iyi testler bile satır kapsamının saymadığı girdi değerlerini ve dal birleşimlerini (C) kaçırabilir. Düşük kapsam kesin bir uyarıdır; yüksek kapsam ise kalitenin kanıtı değildir."),
    dict(kind='mc', title='Hiç Kapanmayan Bir Kapı',
         q="CI işi <code>valgrind --leak-check=full ./tests</code> çalıştırıyor; test programı <code>FAIL</code> satırları yazıyor ama her zaman <code>return 0;</code> ile bitiyor. Bellek sızdıran ve iki testi bozan bir değişiklik yeşil bir derlemeyle birleştiriliyor. Neden?",
         options=["Valgrind, <code>-g</code> ile derlenmiş programlardaki sızıntıları algılayamaz.",
                  "CI sistemleri standart çıktıyı yok sayar, yalnızca standart hataya bakar.",
                  "Sızıntılar yalnızca program <code>-fsanitize=address</code> ile derlenince bildirilir.",
                  "İki araç da 0 ile çıktı; CI bir adımı yalnızca çıkış durumuna göre değerlendirir."],
         ok=3,
         why="D: Valgrind bulgularını yazar ama <code>--error-exitcode=1</code> verilmedikçe başarıyla çıkar; her zaman 0 döndüren bir test programı da <code>make</code>, betikler ve CI için görünmezdir. Bir test takımı herhangi bir şey başarısız olunca sıfırdan farklı döndürmeli, her araç da adımı başarısız sayacak biçimde ayarlanmalıdır; yoksa kapı, kimsenin okumadığı bir rapordan ibarettir."),
    dict(kind='output', title='Başarısız Bir Girdiyi Küçültmek',
         q="<code>fails</code> fonksiyonu, belirli girdilerde çöken bir programın yerini tutuyor. Döngü her seferinde bir karakteri çıkarmayı dener ve girdi hâlâ başarısız oluyorsa her çıkarmayı korur. Program ne yazdırır?",
         code=CODE_REDUCE,
         answer="<pre>reduced to \"xy\" after 9 tests</pre><p><code>a</code>, <code>b</code>, <code>c</code>, <code>d</code>, ikinci <code>x</code>, <code>e</code> ve <code>f</code> çıkarılınca hata sürer; bu çıkarmalar korunur. İlk <code>x</code>'i ya da <code>y</code>'yi çıkarmak ise testi geçirir; döngü bunların ötesine geçer. Yedi korunan ve iki reddedilen çıkarma 9 test eder. İki karakterlik sonuç, hatayı neyin tetiklediğini hemen söyler; dokuz karakterlik (ya da dokuz megabaytlık) bir girdi bunu söylemez. creduce gibi araçlar aynı fikri otomatikleştirir; genellikle teker teker karakter çıkarmak yerine yarıya bölerler.</p>"),
    dict(kind='output', title='Değerleri Gösteren Bir Test',
         q='Bu program ne yazdırır?',
         code=CODE_CHECKEQ,
         answer="<pre>FAIL max3(1, 2, 3) was 2, expected 3\n3 run, 1 failed</pre><p><code>max3</code>, en büyük değer <code>c</code> olduğunda <code>c</code> yerine <code>b</code>'yi döndürür. Birinci ve üçüncü denetim, en büyük değer son argüman olmadığı için rastlantıyla geçer; hatayı yalnızca ikincisi ortaya çıkarır. Testlerin cevabın her konumunu kapsaması bu yüzden gerekir. <code>#actual</code>, sınanan ifadeyi metne çevirir; iki değeri birden yazdırmak da neyin ters gittiğini hemen gösterir. Program 1 döndürür; bu yüzden <code>make test</code> ya da CI başarısız olurdu.</p>"),
    dict(kind='classic', title='Bir GDB Oturumu',
         q="<code>report.c</code>, toplamları başlangıçtan sonra hiç sıfırlanmaması gereken genel bir <code>int total</code> değişkeninde biriktiriyor, ama son rapor 0 gösteriyor. Onu 0 yapan satırı bulmak ve programın oraya nasıl geldiğini görmek için kullanacağınız GDB komutlarını yazın; programın nasıl derlenmesi gerektiğini de söyleyin.",
         answer="<pre>gcc -std=c17 -Wall -Wextra -g -O0 report.c -o report\ngdb ./report\n(gdb) break main\n(gdb) run\n(gdb) watch total\n(gdb) continue          # repeat until New value = 0\n(gdb) backtrace\n(gdb) frame 1\n(gdb) info locals</pre><p>Kaynak satırları ve adlar için <code>-g</code> ile, <code>total</code> gerçekten bellekte yaşasın ve satırlar yeniden sıralanmasın diye <code>-O0</code> ile derleyin. İzleme noktası her yazmada durur ve eski ile yeni değeri gösterir; yeni değer 0 olunca <code>backtrace</code> çağrı zincirini gösterir, <code>frame</code> ve <code>info locals</code> da çağıranları incelemenizi sağlar. Koşullu biçimi, <code>watch total if total == 0</code>, ilgisiz değişiklikleri atlar.</p>"),
    dict(kind='classic', title='Neyi Test Etmeli',
         q="En büyük elemanı <code>*out</code>'a yazan ve boş dizide <code>false</code> döndüren <code>bool find_max(const int *a, size_t n, int *out)</code> için yazacağınız test durumlarını listeleyin. Her birinin neden orada olduğunu söyleyin.",
         answer="<p><b>Boş dizi</b> (<code>n == 0</code>): <code>false</code> döndürmeli ve <code>*out</code>'a dokunmamalıdır; birer kayma hatalarının yaşadığı yer sıfır elemandır.</p><p><b>Tek eleman:</b> en az iki eleman varsayan döngüler burada bozulur.</p><p><b>En büyük değer başta, ortada ve sonda:</b> her konum farklı bir yolu çalıştırır; bir adım erken duran döngü sonuncuyu kaçırır.</p><p><b>Bütün değerler negatif:</b> en büyüğü <code>a[0]</code> yerine 0'dan başlatan bir gerçekleştirmeyi yakalar.</p><p><b>En büyük değerin yinelenmesi ve <code>INT_MIN</code> ya da <code>INT_MAX</code>:</b> türün sınırları.</p><p>Fonksiyonda bulunmuş her hata da kendi regresyon testini alır; böylece fark edilmeden geri dönemez.</p>"),
    dict(kind='classic', title='Seyrek Yolu Zorlamak',
         q="Zincirlemeli bir hash tablosunun testleri tabloyu <code>map_create(1)</code> ile, yani tek kovayla oluşturuyor ve anahtarları bir zincirin ilk, orta ve son konumundan çıkarıyor. İki seçim de neden bilinçlidir?",
         answer="<p>Olağan bir kova sayısıyla çakışmalar yalnızca rastlantıyla olur; bu yüzden put, get ve remove içindeki zincir yürüyen kod küçük bir testte hiç çalışmayabilir ya da başka bir platformda farklı çalışabilir. Tek kova her anahtarı aynı zincire koyar; böylece çakışma işleme her seferinde bilerek test edilir.</p><p>Bir zincirin başından, ortasından ve sonundan çıkarmak, bağlı liste kodunda üç farklı durumu kapsar: kova işaretçisinin kendisini güncellemek, bir düğümün çevresinden yeniden bağlamak ve zinciri sonlandırmak. Yalnızca bir konumu test etmek fonksiyonun yalnızca üçte birini test etmektir. Genel ders: bir kod yolu şansa bağlıysa girdiyi onu kesinleştirecek biçimde düzenleyin.</p>"),
]
