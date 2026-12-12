# Hafta 53 çalışma soruları: Kısıtlı Kaynaklarla Programlama.

QUESTIONS = [
    dict(kind='output',
         week=53,
         title='Q16.16 Sabit Noktalı Aritmetik',
         q='Bu program, notlardaki Q16.16 biçimini kullanıyor ve çarpmada 64 bitlik bir ara değer kullanıyor. Ne yazdırır? Son satıra dikkat edin.',
         code='#include <stdio.h>\n#include <stdint.h>\n\ntypedef int32_t q16_t;\n#define Q16_SHIFT 16\n#define INT_TO_Q16(n) ((q16_t)((n) * (1 << Q16_SHIFT)))\n\nstatic q16_t q16_mul(q16_t a, q16_t b)\n{\n    return (q16_t)(((int64_t)a * b) >> Q16_SHIFT);\n}\n\nstatic q16_t q16_div(q16_t a, q16_t b)\n{\n    return (q16_t)((((int64_t)a) << Q16_SHIFT) / b);\n}\n\nstatic void show(const char *label, q16_t q)\n{\n    unsigned whole = (unsigned)(q >> Q16_SHIFT);\n    unsigned frac  = ((unsigned)(q & 0xFFFF) * 1000u) >> Q16_SHIFT;\n    printf("%-6s raw=%ld  %u.%03u\\n", label, (long)q, whole, frac);\n}\n\nint main(void)\n{\n    q16_t a = INT_TO_Q16(3);\n    q16_t b = q16_div(INT_TO_Q16(1), INT_TO_Q16(4));\n    q16_t c = q16_div(INT_TO_Q16(1), INT_TO_Q16(10));\n    show("a", a);\n    show("b", b);\n    show("a*b", q16_mul(a, b));\n    show("a/b", q16_div(a, b));\n    show("1/10", c);\n    return 0;\n}',
         answer="<pre>a      raw=196608  3.000\nb      raw=16384  0.250\na*b    raw=49152  0.750\na/b    raw=786432  12.000\n1/10   raw=6553  0.099</pre><p>3.0, 3 * 65536; 0.25 ise 16384'tür. Ham değerlerin çarpımı Q32.32 bir sayıdır; bu yüzden 64 bitlik ara değerin 16 bit sağa kaydırılması 0.75 olan 49152'yi verir. Onda bir gösterilemez: 65536 / 10, 6553'e kırpılır ve 0.099 olarak yazdırılır. Buradaki bütün değerler negatif olmadığından sağa kaydırmalar tanımlıdır.</p>"),

    dict(kind='classic',
         week=53,
         title='malloc Yerine Havuzlar',
         q="Gömülü kodlama standartları başlatmadan sonra <code>malloc</code>'ı neden yasaklar ve sabit bloklu bir havuz sorunu nasıl çözer? Havuz size neye mal olur?",
         answer="<p>Belirleyici neden parçalanmadır: aylarca çalışan, değişen boyutlarda ayırıp serbest bırakan bir aygıtta boş bellek kullanılamayacak kadar küçük parçalara bölünür ve onu yeniden başlatan kimse yoktur. Genel amaçlı bir ayırıcının ayırma süresi de sınırsızdır; bu son tarihleri bozar ve başarısızlığın bildirileceği bir yer yoktur. Genel bir heap'in tükenmeyeceğini kanıtlamak olanaksızdır.</p><p>Sabit bloklu havuz her bloğu aynı boyutta tutar ve boş listeyi boş blokların içinde saklar; böylece her boş blok her isteği karşılar. Ayırma ve serbest bırakma birkaç işaretçi atamasıdır; süreleri aynıdır, arama ya da birleştirme yoktur ve parçalanma olamaz. Tek başarısızlık dürüst tükenmedir: <code>pool_alloc</code> NULL döndürür.</p><p>Bedeli esnekliktir: değişken boyutlu nesneler için boyut sınıfı başına bir havuz gerekir, yedek bloklar boşa giden bellektir ve bir kesme ayırabiliyorsa havuza kritik bölge gerekir.</p>"),

    dict(kind='mc', title='Q16.16\'ya Ne Sığar',
         q=r'''Bir Q16.16 değeri, işaret dahil 16 tamsayı biti ve 16 kesir biti olan bir <code>int32_t</code>'dir. Bu değerlerden hangisi gösterilemez?''',
         options=[
             r'''-1.5''',
             r'''1/65536''',
             r'''40000.0''',
             r'''32767.5''',
         ], ok=2,
         why=r'''C: tamsayı kısmı işaret dahil 16 bittir; aralık -32768'den 32768'in hemen altına kadardır. 40000 bu aralığın dışındadır; notlardaki <code>200 * 200</code>'ün uyarısız taşması bu yüzdendir. 32767.5, 0x7FFF8000'dır ve hâlâ sığar; -1.5 sıradan bir negatif değerdir; 1/65536 tam bir adımdır, yani biçimin duyarlığıdır.'''),

    dict(kind='mc', title='Watchdog Nerede Beslenir',
         q=r'''Bir aygıt, yazılımı yararlı iş yapmayı bıraktığında kendini sıfırlamalıdır. Kod watchdog'u nerede beslemelidir?''',
         options=[
             r'''SysTick işleyicisinde; böylece main ne yaparsa yapsın zamanında beslenir.''',
             r'''Ana döngüde ve yalnızca asıl iş tamamlandıktan sonra.''',
             r'''Hard fault işleyicisinde; böylece bir çökme hiç sıfırlamaya yol açmaz.''',
             r'''Başlangıçta bir kez, donanımın izin verdiği en uzun süreyle.''',
         ], ok=1,
         why=r'''B: watchdog yararlı işin durduğunu saptamak için vardır; bu yüzden işi yapan yoldan, iş bittikten sonra beslenmelidir. Ana döngü kilitlenmişken bir zamanlayıcı kesmesi tetiklenmeyi sürdürür; aygıt canlı görünür ama hiçbir şey yapmaz. Hata işleyicisinden beslemek watchdog'un amacı olan kurtarmayı engeller; bir kez beslemek ise ne olursa olsun süre dolunca sıfırlama demektir.'''),

    dict(kind='mc', title='--gc-sections Neden Yardım İster',
         q=r'''Bir derleme <code>-Wl,--gc-sections</code> ile ama <code>-ffunction-sections -fdata-sections</code> olmadan bağlanıyor. <code>util.c</code>'deki yirmi fonksiyondan yalnızca biri çağrılıyor. Bu fonksiyonlardan hangileri imaja girer?''',
         options=[
             r'''Yalnızca çağrılan; bağlayıcı öbür on dokuzunu atar.''',
             r'''Yirmisi de, çünkü util.o'nun bütün .text'i tek bir bölümdür.''',
             r'''Hiçbiri, çünkü iki bayrak takımı her zaman birlikte kullanılmalıdır.''',
             r'''Yalnızca çağrılan, ama util.c'nin verisi RAM'de kalır.''',
         ], ok=1,
         why=r'''B: bağlayıcı bölümleri bütün olarak atar, hiçbir zaman parçalarını atmaz. Derleyici bayrakları olmadan her nesne dosyasının tek bir .text bölümü vardır; bir fonksiyonu çağırmak hepsini tutar. <code>-ffunction-sections</code> her fonksiyonu ayrı bir bölüme koyar, böylece kullanılmayanlar atılabilir; <code>-fdata-sections</code> aynısını veri için yapar.'''),

    dict(kind='mc', title='Boşta Döngüsünde wfi',
         q=r'''Kesmeyle çalışan bir aygıt, boşta döngüsünü <code>while (!work_pending) { }</code> yerine iş olmadığında <code>wfi</code> çalıştıracak biçimde değiştiriyor. Bu ne kazandırır?''',
         options=[
             r'''Kesmeler daha erken alınır, çünkü wfi gecikmelerini kısaltır.''',
             r'''Çekirdek tam akım harcamak yerine bir kesme gelene kadar uyur.''',
             r'''Çekirdek sonraki kesmeyi beklerken watchdog duraklatılır.''',
             r'''Beklerken kesmeler maskelenir; böylece orada yarış oluşamaz.''',
         ], ok=1,
         why=r'''B: <code>wfi</code> çekirdeği bir kesme gelene kadar durdurur; meşgul bekleme ise hiçbir şey yapmadan tam akım çeker. Pille çalışan bir aygıtta bu, haftalarla yıllar arasındaki farktır. Kesmeleri hızlandırmaz (uyanmak biraz zaman alır), watchdog'u duraklatmaz ve kesmeleri maskelemez: onu uyandıran şey zaten bir kesmedir.'''),

    dict(kind='output', title='Boş Liste Bir Yığındır',
         q=r'''Bu, notlardaki dört bloklu sabit bloklu havuzdur; <code>id</code> bir bloğun indisini, NULL için -1 yazdırır. <code>main</code>'in başındaki döngü boş listeyi kurmak için 0'dan 3'e kadar blokları serbest bırakır. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#define BLOCKS 4
typedef union Block { union Block *next; char data[32]; } Block;
static Block pool[BLOCKS];
static Block *head;                 /* the free list */

static void pool_free(Block *b) { b->next = head; head = b; }
static Block *pool_alloc(void)
{
    Block *b = head;
    if (b != NULL) head = b->next;
    return b;
}
static int id(const Block *b) { return b ? (int)(b - pool) : -1; }

int main(void)
{
    for (int i = 0; i < BLOCKS; i++) pool_free(&pool[i]);
    Block *a = pool_alloc(), *b = pool_alloc(), *c = pool_alloc();
    printf("a=%d b=%d c=%d\n", id(a), id(b), id(c));
    pool_free(b);
    Block *d = pool_alloc(), *e = pool_alloc(), *f = pool_alloc();
    printf("d=%d e=%d f=%d\n", id(d), id(e), id(f));
    return 0;
}''',
         answer=r'''<pre>a=3 b=2 c=1
d=2 e=0 f=-1</pre><p>Her <code>pool_free</code> listenin başına ekler; bu yüzden döngüden sonra baş 3. bloktur ve ayırma sırasıyla 3, 2 ve 1'i döndürür. <code>b</code>'yi serbest bırakmak 2. bloğu yeniden en üste koyar; <code>d</code> yine 2'yi alır. <code>e</code> son boş bloğu, 0'ı alır; <code>f</code> listeyi boş bulur ve NULL alır. Bağlantı boş bloğun kendi içinde durur (union); bu yüzden liste fazladan bellek harcamaz ve her işlem arama içermeyen iki işaretçi atamasıdır.</p>'''),

    dict(kind='output', title='Kayan Nokta Olmadan Q16.16 Yazdırmak',
         q=r'''<code>put_q16</code>, notlardaki gibi yalnızca tamsayı aritmetiğiyle bir Q16.16 değerini üç ondalıkla yazdırıyor. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

typedef int32_t q16_t;               /* Q16.16 */

static void put_q16(q16_t q)
{
    if (q < 0) { putchar('-'); q = -q; }
    unsigned frac = ((unsigned)(q & 0xFFFF) * 1000u) >> 16;
    printf("%ld.%03u\n", (long)(q >> 16), frac);
}

int main(void)
{
    const q16_t v[] = { 163840, -98304, 3277, 655, 65535 };
    for (int i = 0; i < 5; i++) {
        printf("%7ld -> ", (long)v[i]);
        put_q16(v[i]);
    }
    return 0;
}''',
         answer=r'''<pre> 163840 -&gt; 2.500
 -98304 -&gt; -1.500
   3277 -&gt; 0.050
    655 -&gt; 0.009
  65535 -&gt; 0.999</pre><p>163840, 2 &times; 65536 + 32768'dir; yani 2.500. -98304 için önce işaret yazdırılır, 98304 de 1.5'tir. 3277 &times; 1000 / 65536 = 50.003; kesir 050 olur. 655 için sonuç 9.99'dur ve 9'a kırpılır; baştaki sıfırları <code>%03u</code> sağlar, o olmasa 0.009, 0.9 olarak yazılırdı. 65535, 999.98 verir ve 0.999'a kırpılır: dönüşüm hiçbir zaman yukarı yuvarlamaz.</p>'''),

    dict(kind='classic', title='Sabit Nokta mı Kayan Nokta mı',
         q=r'''FPU'su olmayan bir Cortex-M3, 0 ile 500 arasındaki sensör okumaları üzerinde saniyede 1000 kez bir PID denetim adımı çalıştırıyor. Sabit nokta ya da kayan nokta için gerekçe gösterin, bir Q biçimi seçin ve neyi denetlemeniz gerektiğini söyleyin.''',
         answer=r'''<p>Sabit nokta. FPU yokken her <code>float</code> işlemi yaklaşık yüz çevrimlik bir yazılımsal kayan nokta kütüphanesi çağrısıdır; kütüphane flaşa iki ila altı kilobayt ekler ve zamanlaması işlenenlere göre değişir. Q16.16 çarpması birkaç çevrimdir, zamanlaması sabittir ve kütüphane gerektirmez.</p><p>Aralık bilindiği için Q16.16 uygundur: 500'e kadar değerler 32768'in çok altında kalır ve duyarlık her yerde 1/65536'dır. Çarpma 64 bitlik ara değeri kullanmalıdır, <code>((int64_t)a * b) &gt;&gt; 16</code>; yoksa yaklaşık 0,5'lik çarpımlarda bile taşar.</p><p>Denetlenecekler: her adımda büyüyen ve sınırlanmazsa aralığın dışına çıkabilen integral terimi (anti-windup); 32767'yi aşabilecek her çarpım; ve kullanılan en küçük kazanç için 1/65536'nın yeterince ince olup olmadığı. Aralık önceden bilinmiyorsa ya da yongada FPU varsa kayan nokta daha iyi seçimdir.</p>'''),

    dict(kind='classic', title='Sıfırlamadan Sağ Çıkan Çökme Günlüğü',
         q=r'''Sahadaki bir aygıt zaman zaman bir hard fault'tan sonra sıfırlanıyor ve ona kimse hata ayıklayıcı bağlayamıyor. Hata işleyicisi neyi kaydetmeli, kaydı nerede tutmalı; başlangıç kodu ile bağlayıcı betiği nasıl işbirliği yapmalıdır?''',
         answer=r'''<p>Bir hata oluştuğunda işlemci sekiz yazmacı yığına iter. İşleyici bir sihirli sayı, hatanın oluştuğu PC'yi (<code>frame[6]</code>), LR'yi (<code>frame[5]</code>) ve PSR'yi (<code>frame[7]</code>) kaydeder, bir sayacı artırır ve aygıtı sıfırlar.</p><p>Kayıt, sıfırlamadan sağ çıkan bir RAM bölgesinde durmalıdır: başlangıç kodunun sildiği .bss'te değil, flaştan kopyalamanın üzerine yazdığı .data'da da değil. Bağlayıcı betiği ona ayrı bir NOLOAD bölümü verir; başlangıç döngüleri de o aralığı atlar.</p><p>Sonraki açılışta program sihirli sayıya bakar. Sayı oradaysa PC'yi UART'tan ya da günlüğe bildirir ve sihirli sayıyı siler. Harita dosyasında ya da <code>addr2line</code> ile aranan PC çoğunlukla hatalı fonksiyonu gösterir. (Notların belirttiği gibi, yığın işaretçisini güvenilir biçimde okumak gerçek kodda küçük bir naked assembly parçası gerektirir.)</p>'''),
]
