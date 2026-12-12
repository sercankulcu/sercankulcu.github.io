# Hafta 55 çalışma soruları: Gömülü Sistemlerde Hata Ayıklama ve Test.

QUESTIONS = [
    dict(kind='mc',
         week=55,
         title='Yazılım Neden Hal Alır',
         q='<code>protocol_poll(Protocol *p)</code> baytları okur ve yanıtları yalnızca bir <code>Hal</code> yapısında saklanan fonksiyon işaretçileriyle yazar; yazmaç erişimi ayrı bir aygıt dosyasındadır. Asıl yarar nedir?',
         options=['Fonksiyon işaretçisiyle çağrı, doğrudan yazmaç erişiminden hızlıdır.', "Derleyici artık yazmaç tanımlarından volatile'ı çıkarabilir.", "Mantık, sahte Hal ile sanitizer'lar ve fuzzer altında ana bilgisayarda çalışır.", "Cortex-M ABI'si, çevre birimlerine fonksiyon işaretçisiyle erişilmesini şart koşar."],
         ok=2,
         why="C: donanım bir sınırın ardına alınınca protokol mantığı sıradan C olur. Sahte bir Hal girdiyi senaryolar, çıktıyı yakalar ve zamanı denetler; böylece sınamalar, sanitizer'lar ve fuzzing ana bilgisayarda çalışır. Yalnızca ince sürücü katmanı için simülatör ya da aygıt gerekir."),

    dict(kind='mc', title='printf\'in Gizlediği Hata',
         q=r'''Bir kesme işleyicisindeki zamanlama hatası, onu izlemek için UART üzerinden bir <code>printf</code> eklenir eklenmez kayboluyor. <code>printf</code>'in yerine ne kullanılmalıdır?''',
         options=[
             r'''Semihosting; böylece metin hata ayıklayıcı konsolunda görünür.''',
             r'''İşleyicide bir kesme noktası; değişkenler doğrudan incelenir.''',
             r'''RAM'de bir izleme tamponu ya da osiloskopla izlenen bir GPIO pini.''',
             r'''Daha yüksek bir UART hızı; böylece her ileti daha kısa sürer.''',
         ], ok=2,
         why=r'''C: bir UART iletisi yaklaşık bir milisaniye sürer; bu çoğu zaman incelenen olaydan uzundur ve gözlemek zamanlamayı hatayı gizleyecek kadar değiştirir. RAM'deki izleme tamponu olay başına yaklaşık 100 ns, durumu değiştirilen bir pin yaklaşık 5 ns sürer. Semihosting de yaklaşık bir milisaniye sürer ve çekirdeği durdurur; kesme noktası çevre birimleri çalışırken çekirdeği durdurur; daha hızlı bir UART ise bedeli yine çok yüksek bırakır.'''),

    dict(kind='mc', title='Yedinci Kesme Noktası',
         q=r'''Bir Cortex-M'de flaştaki kodda SWD üzerinden hata ayıklıyorsunuz ve yedi fonksiyona kesme noktası koyuyorsunuz. Devam ettiğinizde GDB bir kesme noktasını ekleyemediğini bildiriyor. Neden?''',
         options=[
             r'''Flaştaki kod donanım karşılaştırıcıları ister ve yaklaşık altı tane vardır.''',
             r'''SWD'nin yalnızca iki teli vardır; bir duruşa az kesme noktası sığar.''',
             r'''GDB, her hedefte program başına en çok altı kesme noktasına izin verir.''',
             r'''Altıdan sonraki her kesme noktası için flaşın silinip yazılması gerekir.''',
         ], ok=0,
         why=r'''A: yazılım kesme noktası bir komutun yerine başka bir komut yazar; flaştaki kod buna izin vermez. Bu yüzden hata ayıklayıcı, hata ayıklama biriminin karşılaştırıcılarını kullanır: Cortex-M'de genellikle kesme noktaları için altı, izleme noktaları için dört tane. Artık gerekmeyenleri silin. GDB'nin kendisinde böyle bir sınır yoktur; tel sayısının da bununla ilgisi yoktur.'''),

    dict(kind='mc', title='Durdu, Ama Her Şey Durmadı',
         q=r'''UART alma işleyicisinin içine bir kesme noktası koyuyor, bir dakika durumu inceliyor ve devam ediyorsunuz. Aygıt şimdi bir alma taşması bildiriyor ve kısa süre sonra sıfırlanıyor. Ne oldu?''',
         options=[
             r'''Kesme noktası işleyiciyi değiştirdi; değişiklik flaşta kaldı.''',
             r'''Çekirdek dururken çevre birimleri ve watchdog çalışmayı sürdürdü.''',
             r'''GDB, her duruşta olduğu gibi kesme noktasında UART'ı kapattı.''',
             r'''Kesme noktasından devam etmek Cortex-M'yi her zaman sıfırlar.''',
         ], ok=1,
         why=r'''B: durdurmak yalnızca çekirdeği durdurur. Baytlar gelmeyi sürdürdü ve FIFO'yu taşırdı; watchdog beslenmedi ve aygıtı sıfırladı. Devam eden sistem, normal çalışmada hiç oluşmayan bir durumdadır. Kesme düzeyindeki kod için sistemi bozmayan seçenek izlemedir.'''),

    dict(kind='output', title='İki Okumaya Bölünmüş Satır',
         q=r'''Protokol mantığı baytları yalnızca bir fonksiyon işaretçisiyle okuyor; UART'ın yerine bir sahte katman senaryolu girdi veriyor. İlk yoklama "hel", ikincisi "lo\nok\n" alıyor. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdbool.h>
static const char *input;            /* the fake: scripted bytes */
static int pos, used, lines;
static char line[16];
static bool fake_read(char *out)     /* stands in for the UART */
{
    if (input[pos] == '\0') return false;
    *out = input[pos++];
    return true;
}
static void poll(bool (*read)(char *))
{
    char b;
    while (read(&b)) {
        if (b != '\n') { line[used++] = b; continue; }
        line[used] = '\0';
        used = 0;
        printf("%d:%s\n", ++lines, line);
    }
}

int main(void)
{
    input = "hel";                 poll(fake_read);
    printf("after poll 1: %d line(s)\n", lines);
    input = "lo\nok\n"; pos = 0;   poll(fake_read);
    return 0;
}''',
         answer=r'''<pre>after poll 1: 0 line(s)
1:hello
2:ok</pre><p>İlk yoklama h, e ve l'yi saklar ve sahte katmanda bayt kalmayınca döner; satır sonu gelmediği için hiçbir satır tamamlanmaz. İkinci yoklama l ile o'yu ekler, satır sonunu görür ve "1:hello" yazdırır, sonra "ok"u toplar. İki UART okumasına bölünen bir satır aygıtta kesin zamanlamaya bağlıdır; sahte katmanla iki atamadır ve test her seferinde aynı sonucu verir.</p>'''),

    dict(kind='output', title='İzleme Tamponunu Okumak',
         q=r'''Dört olaylık bir izleme tamponu, saymayı hiç bırakmayan bir sayaçla indisleniyor; yuva, sayacın 4'e göre kalanıdır. Altı olay (100'den 600'e kadar tiklerde 1'den 6'ya kimlikler) kaydediliyor. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#define TRACE_SIZE 4                 /* a power of two */
typedef struct { uint32_t tick; uint16_t id; } TraceEvent;
static TraceEvent trace[TRACE_SIZE];
static uint8_t trace_index;          /* counts every event */
static void trace_log(uint32_t tick, uint16_t id)
{
    uint8_t i = trace_index++ % TRACE_SIZE;
    trace[i] = (TraceEvent){ tick, id };
}

int main(void)
{
    for (uint16_t e = 1; e <= 6; e++) trace_log(e * 100u, e);
    printf("slots:");
    for (int i = 0; i < TRACE_SIZE; i++)
        printf(" %u", (unsigned)trace[i].id);
    printf("\noldest first:");
    for (int k = 0; k < TRACE_SIZE; k++) {
        TraceEvent *t = &trace[(trace_index + k) % TRACE_SIZE];
        printf(" %u@%lu", (unsigned)t->id, (unsigned long)t->tick);
    }
    printf("\n");
    return 0;
}''',
         answer=r'''<pre>slots: 5 6 3 4
oldest first: 3@300 4@400 5@500 6@600</pre><p>k. olay (k - 1) % 4 yuvasına gider: 1–4 arası olaylar 0–3 yuvalarını doldurur, sonra 5 ve 6, 0 ile 1. yuvaların üzerine yazar. <code>trace_index</code> artık 6'dır; yazılacak sonraki yuva 6 % 4 = 2'dir ve en eski olay oradadır. Oradan okumak 3, 4, 5, 6 sırasını verir. Tampon her zaman en yeni geçmişi tutar; bir çökmeden sonra okunmak istenen de budur.</p>'''),

    dict(kind='output', title='Zamanı Test Belirler',
         q=r'''Bu, protokoldeki zaman aşımı denetimidir; tikleri test sağlıyor. Yarım bir satır 100. tikte gelmiş; test ardından <code>when</code> dizisindeki zamanlarda yokluyor. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#define TIMEOUT_TICKS 1000u
static uint32_t fake_now;            /* the test sets the time */
static uint32_t last_byte_tick;
static unsigned used;

static const char *poll(void)
{
    if (used > 0 && fake_now - last_byte_tick > TIMEOUT_TICKS) {
        used = 0;                    /* drop the partial line */
        return "TIMEOUT";
    }
    return "OK";
}

int main(void)
{
    last_byte_tick = 100; used = 7;  /* "partial" arrived at 100 */
    const uint32_t when[] = { 600, 1100, 1101, 5000 };
    for (int i = 0; i < 4; i++) {
        fake_now = when[i];
        printf("t=%lu %s\n", (unsigned long)fake_now, poll());
    }
    return 0;
}''',
         answer=r'''<pre>t=600 OK
t=1100 OK
t=1101 TIMEOUT
t=5000 OK</pre><p>600'de satır 500 tiktir sessizdir: OK. 1100'de fark tam 1000'dir ve 1000'den büyük değildir: yine OK. 1101'de sınama doğru olur; yarım satır atılır ve sonuç TIMEOUT'tur. 5000'de <code>used</code> zaten 0'dır, zaman aşımına uğrayacak bir şey yoktur. Sahte saatle 1100 ile 1101 arasındaki sınır tam olarak ve hemen sınanır; donanımda bir saniye beklemeniz gerekir ve o tiki asla tam yakalayamazsınız.</p>'''),

    dict(kind='classic', title='Bu Fonksiyonu Test Edilebilir Yapın',
         q=r'''Bu fonksiyon mantığı yazmaç erişimiyle karıştırıyor. Mantık ana bilgisayarda çalışabilsin diye onu bir Hal ile bölün ve sahte katmanlı bir host testi yazın.''',
         code=r'''void handle_input(void)
{
    while ((UART0_FR & (1u << 4)) == 0) {          /* RXFE */
        char c = (char)(UART0_DR & 0xFFu);
        if (c == '?') {
            for (const char *s = "ready\n"; *s; s++) {
                while (UART0_FR & (1u << 5)) { }   /* TXFF */
                UART0_DR = (uint32_t)*s;
            }
        }
    }
}''',
         answer=r'''<p>Mantığın yalnızca "varsa bir bayt oku" ve "bir bayt yaz" işlemlerine ihtiyacı var; Hal bunlardan oluşur. Yazmaçlara yalnızca aygıt dosyası dokunur.</p><pre>typedef struct {
    bool (*uart_read)(void *ctx, uint8_t *out);
    void (*uart_write)(void *ctx, uint8_t byte);
    void *ctx;
} Hal;

void handle_input(const Hal *h)              /* logic.c */
{
    uint8_t c;
    while (h-&gt;uart_read(h-&gt;ctx, &amp;c)) {
        if (c == '?') {
            for (const char *s = "ready\n"; *s; s++)
                h-&gt;uart_write(h-&gt;ctx, (uint8_t)*s);
        }
    }
}

/* test_logic.c: the fake reads a string and records output */
static void test_two_queries(void)
{
    Fake f; Hal hal;
    fake_init(&amp;f, "x?y?", &amp;hal);
    handle_input(&amp;hal);
    CHECK(strcmp(f.output, "ready\nready\n") == 0);
}</pre><p>Aygıtta <code>dev_read</code> RXFE'yi sınar ve <code>DR</code>'yi bir kez okur; <code>dev_write</code> TXFF'yi bekler ve <code>DR</code>'ye yazar: çıkarılan yazmaç kodunun tam kendisi. Mantık artık ana bilgisayarda sanitizer'larla derlenir; aynı sahte katmanla bir fuzzer da onu sürebilir.</p>'''),

    dict(kind='classic', title='Sahte Katman Neyi Modellemeli',
         q=r'''Bir ekibin sahte Hal'i her okumada tam bir komut döndürüyor ve girdisi hiç bitmiyor. Bütün host testleri geçiyor, ama aygıt sahada başarısız oluyor. Sahte katman neyi modellemeli, hangi testleri eklerdiniz?''',
         answer=r'''<p>Sahte katman yalnızca sorunsuz yolu değil, gerçek aygıtın zor davranışlarını da üretmelidir: hiçbir şey döndürmeyen okumalar, birkaç yoklamaya bölünerek gelen veri, tek patlamada gelen birkaç satır, keyfî miktarlarda ilerleyen zaman ve taşma gibi hata durumları.</p><p>Eklenecek testler: iki yoklamaya bölünmüş bir satır; veri bulamayan bir yoklama; ardından sessizlik gelen yarım bir satır, zaman aşımı sınırında ve bir tik sonrasında denetlenir; tam en büyük uzunlukta ve bir bayt daha uzun bir satır, bir eksik-bir fazla hatasını yakalamak için UBSan altında; tek patlamada üç satır; ve aynı sahte katmandan rastgele baytlar geçiren bir fuzzer. Her zaman bütün bir iletiyi teslim eden sahte katman, aygıtın hiç üretmediği bir durumu sınar.</p>'''),

    dict(kind='classic', title='Ürün Yazılımı CI\'ında Üç Kapı',
         q=r'''Notlardaki ürün yazılımı CI hattının üç kapısını anlatın. Her biri için neyi yakaladığını ve neyi yakalayamadığını söyleyin.''',
         answer=r'''<p>(1) Mantığın AddressSanitizer ve UBSan altında, kapsam ölçümü ve bir fuzz derlemiyle çalışan host testleri. Bellek hatalarını ve mantık hatalarını dosya ve satırıyla yakalar. Sürücülerdeki, başlangıç kodundaki ya da gerçek zamanlamaya bağlı hataları yakalayamaz.</p><p>(2) Gerçek imajın QEMU gibi bir simülatör altında, senaryolu girdiyle çalıştırılması ve çıktının bir betikle denetlenmesi. Başlangıç kodunu, bağlayıcı betiğini ve sürücüleri benzetilmiş çevre birimlerine karşı çalıştırır. Simülatör çevrim düzeyinde doğru olmadığı için elektriksel davranışı ve kesin zamanlamayı gösteremez.</p><p>(3) Flash ve RAM bütçesine karşı bir boyut denetimi. İmaj artık sığmadığında bunu yonga programlanırken değil, derlemede başarısız olarak bildirir. Davranış hakkında hiçbir şey söylemez. Üçünün de dışında kalan (zamanlama, elektriksel etkiler) donanımda osiloskop ya da mantık çözümleyicisiyle sınanır.</p>'''),
]
