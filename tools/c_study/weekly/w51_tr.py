# Hafta 51 çalışma soruları: Kesmeler ve Gerçek Zamanlı Davranış.

QUESTIONS = [
    dict(kind='mc',
         week=51,
         title='Yırtılmış 64 Bitlik Okuma',
         q='32 bitlik bir çekirdekte bir kesme işleyicisi (ISR) aşağıdaki sayacı her milisaniye artırıyor. Ana kod, kesmeler açıkken <code>uint64_t now = micros;</code> çalıştırıyor. Ne ters gidebilir?',
         code='static volatile uint64_t micros;',
         options=['volatile olmadığı için derleyici yüklemeyi döngü dışına çekebilir.', "ISR'nin 64 bit genişliğinde bir değişkene yazmasına izin verilmez.", 'Okuma iki yüklemedir; arada gelen kesme karışık değer verir.', 'Hiçbir şey, çünkü volatile değişkene her erişimi atomik yapar.'],
         ok=2,
         why='C: volatile yalnızca her erişimin gerçekten belleğe dokunmasını zorlar. Atomiklik vermez ve 32 bitlik çekirdekte 64 bitlik okuma iki komuttur. Değişkeni kritik bölge içinde okuyun ya da atomik bir tür kullanın.'),

    dict(kind='output',
         week=51,
         title='Halka Arabellek Bir Eksik Tutar',
         q="Bu tek üreticili, tek tüketicili halka tamponun 8 yuvası var ve head tail'e eşit olunca boş sayıyor. Program ne yazdırır?",
         code='#include <stdio.h>\n#include <stdint.h>\n#include <stdbool.h>\n\n#define RING_SIZE 8\n\nstatic uint8_t data[RING_SIZE];\nstatic uint8_t head, tail;\n\nstatic bool push(uint8_t v)\n{\n    uint8_t next = (uint8_t)((head + 1u) % RING_SIZE);\n    if (next == tail) return false;\n    data[head] = v;\n    head = next;\n    return true;\n}\n\nstatic bool pop(uint8_t *out)\n{\n    if (tail == head) return false;\n    *out = data[tail];\n    tail = (uint8_t)((tail + 1u) % RING_SIZE);\n    return true;\n}\n\nint main(void)\n{\n    int accepted = 0;\n    for (uint8_t v = 1; v <= 10; v++) {\n        if (push(v)) accepted++;\n    }\n    printf("accepted %d of 10\\n", accepted);\n\n    uint8_t x;\n    for (int i = 0; i < 3 && pop(&x); i++) printf("%d ", x);\n    printf("\\n");\n\n    for (uint8_t v = 11; v <= 14; v++) {\n        printf("push %d: %s\\n", v, push(v) ? "ok" : "refused");\n    }\n    while (pop(&x)) printf("%d ", x);\n    printf("\\n");\n    return 0;\n}',
         answer="<pre>accepted 7 of 10\n1 2 3 \npush 11: ok\npush 12: ok\npush 13: ok\npush 14: refused\n4 5 6 7 11 12 13 </pre><p>Arabellek dolu ile boşu ayırt etmek için bir yuvayı boş tutmalıdır; bu yüzden 8 yuva 7 değer alır. Üç pop'tan sonra üç değerlik yer açılır, dolayısıyla 14 geri çevrilir. İndeksler modülo ile döner ve en eski değerler önce çıkar. Her satır, son sayıdan sonra bir boşlukla biter.</p>"),

    dict(kind='mc', title='Hangi Kesme Araya Girer',
         q=r'''Bir Cortex-M'de UART kesmesinin önceliği 0x40, zamanlayıcı kesmesininki 0x80'dir. Zamanlayıcı işleyicisi çalışırken UART kesmesi geliyor. Ne olur?''',
         options=[
             r'''UART işleyicisi zamanlayıcı işleyicisini hemen keser.''',
             r'''UART işleyicisi, zamanlayıcı işleyicisi dönene kadar bekler.''',
             r'''İki işleyici, ikisi de bitene kadar dönüşümlü çalışır.''',
             r'''Bir işleyici etkin olduğu için UART kesmesi kaybolur.''',
         ], ok=0,
         why=r'''A: Cortex-M'de küçük sayı yüksek öncelik demektir; 0x40, 0x80'den önceliklidir ve UART işleyicisi zamanlayıcı işleyicisinin içine yuvalanır. Büyük sayı yüksek öncelik anlamına gelseydi B doğru olurdu; çoğu kişinin ilk tahmini de budur. Henüz alınamayan bir kesme kaybolmaz: çalışabileceği ana kadar bekler (pending).'''),

    dict(kind='mc', title='Çökmesiz Bir Takılma',
         q=r'''UART alma kesmesi etkinleştirildikten sonra aygıt ilk bayt geldiği anda donuyor. Bir izleme noktası <code>isr_entries</code>'in saniyede milyonlarca arttığını gösteriyor ve <code>main</code> bir daha hiç çalışmıyor. En olası neden nedir?''',
         options=[
             r'''Halka tampon dolu olduğu için işleyici her yeni baytı atıyor.''',
             r'''UART kesmesinin vektör tablosu girişi hâlâ sıfır duruyor.''',
             r'''İşleyici, <code>ICR</code>'deki kaynağı silmeden geri dönüyor.''',
             r'''İşleyicide <code>__attribute__((interrupt))</code> işareti eksik.''',
         ], ok=2,
         why=r'''C: çevre birimi, olay onaylanana kadar isteğini etkin tutar; bu yüzden işleyici döner dönmez yeniden girilir ve bu sonsuza dek sürer. Dönmeden önce silme bitini yazın (<code>UART0-&gt;ICR = ICR_RXIC;</code>). Dolu bir tampon bayt kaybettirir, ama döngü yine çalışır. Sıfır bir vektör girişi 0 adresine atlar ve hard fault oluşur; işleyiciye hiç girilmezdi. Cortex-M işleyicileri sıradan C fonksiyonlarıdır ve bir özniteliğe gerek duymaz.'''),

    dict(kind='mc', title='Kesmeleri Yeniden Açmak',
         q=r'''Hem <code>main</code>'den hem de işleyicilerin içinden çağrılan bir yardımcı fonksiyon, paylaşılan bir sayacı aşağıdaki gibi koruyor. Bunda yanlış olan nedir?''',
         code=r'''__asm__ volatile ("cpsid i" ::: "memory");   /* disable */
shared_counter++;
__asm__ volatile ("cpsie i" ::: "memory");   /* enable */''',
         options=[
             r'''Bir işleyicinin içinden çağrılınca kesmeleri orada açar.''',
             r'''Bellek bildirimi, derleyicinin artırmayı dışarı taşımasına izin verir.''',
             r'''cpsid yalnızca çağıranınkinden düşük öncelikli kesmeleri maskeler.''',
             r'''Kesmeleri kapatmak 32 bitlik bir sayacı hiçbir durumda korumaz.''',
         ], ok=0,
         why=r'''A: açma koşulsuzdur. Yardımcı çağrıldığında kesmeler zaten kapalıysa, örneğin başka bir kritik bölgenin içinde, onları o kodun ortasında açar. Girişte PRIMASK'ı kaydedin ve yalnızca daha önce açıksa yeniden açın; <code>enter_critical</code> ile <code>exit_critical</code> bunu yapar. Derleyicinin erişimleri sınırın öbür yanına taşımasını engelleyen şey <code>"memory"</code> bildirimidir; <code>cpsid i</code> de ayarlanabilir bütün kesmeleri maskeler.'''),

    dict(kind='output', title='İşleyicide Sıçrama Giderme',
         q=r'''Sıçrayan (bounce) bir düğme, <code>edges</code> dizisindeki kenarları üretiyor; zamanlar tik cinsindendir. İşleyici, son kabul edilen kenardan sonraki 20 tik içinde gelen her kenarı yok sayıyor. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

#define DEBOUNCE_TICKS 20u

static uint32_t last_press;
static unsigned button_events;

static void gpio_isr(uint32_t now)     /* one call per edge */
{
    if (now - last_press >= DEBOUNCE_TICKS) {
        last_press = now;
        button_events++;
        printf("press at %u\n", (unsigned)now);
    }
}

int main(void)
{
    const uint32_t edges[] = { 100, 101, 103, 108, 130,
                               131, 135, 170, 190, 191 };
    for (int i = 0; i < 10; i++) gpio_isr(edges[i]);
    printf("%u events from 10 edges\n", button_events);
    return 0;
}''',
         answer=r'''<pre>press at 100
press at 130
press at 170
press at 190
4 events from 10 edges</pre><p>100'deki kenar <code>last_press</code>'ten (0) 100 tik sonradır; kabul edilir. 101, 103 ve 108 pencerenin içindedir. 130, 100'den 30 tik sonradır ve kabul edilir; 131 ile 135 yok sayılır. 170, 130'dan 40 tik sonradır. 190, 170'ten tam 20 tik sonradır ve sınama <code>&gt;=</code> olduğu için sayılır; 191 yok sayılır. On kenar dört olaya dönüşür.</p>'''),

    dict(kind='output', title='Taşma Boyunca Geçen Süre',
         q=r'''32 bitlik bir tik sayacı 0xFFFFFFFF'ten sonra 0'a döner. Program, "<code>start</code>'tan beri 20 tik geçti mi?" sorusunu sormanın iki yolunu karşılaştırıyor. Ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>

#define WAIT 20u

static bool by_sub(uint32_t now, uint32_t start)
{
    return now - start >= WAIT;
}
static bool by_add(uint32_t now, uint32_t start)
{
    return now >= start + WAIT;
}

int main(void)
{
    const uint32_t start[] = { 100u, 0xFFFFFFF0u, 0xFFFFFFE0u };
    const uint32_t now[]   = { 125u, 0xFFFFFFFAu, 0x00000005u };
    for (int i = 0; i < 3; i++)
        printf("%08lX %08lX sub=%d add=%d\n", (unsigned long)start[i],
               (unsigned long)now[i], by_sub(now[i], start[i]),
               by_add(now[i], start[i]));
    return 0;
}''',
         answer=r'''<pre>00000064 0000007D sub=1 add=1
FFFFFFF0 FFFFFFFA sub=0 add=1
FFFFFFE0 00000005 sub=1 add=0</pre><p>İşaretsiz çıkarma 2<sup>32</sup> modülünde tanımlıdır; bu yüzden <code>now - start</code> taşma olsa bile gerçek uzaklığı verir: 25, 10 ve 0x25 = 37 tik. Öbür biçimde <code>start + WAIT</code>'in kendisi taşabilir: start 0xFFFFFFF0 iken toplam 4 olur; 0xFFFFFFFA &gt;= 4 de yalnızca 10 tik sonra "geçti" der. start 0xFFFFFFE0 iken 0xFFFFFFF4 toplamı taşmaz, ama <code>now</code> taşmıştır; 37 tik sonra yanıt "henüz değil" olur. Sıçrama giderme işleyicisinin yaptığı gibi her zaman <code>now - start</code> karşılaştırılmalıdır.</p>'''),

    dict(kind='classic', title='Olaydan İşleyiciye',
         q=r'''Bir çevre birimi kesme isteği oluşturduğu andan işleyicinin ilk komutu çalışana kadar Cortex-M işlemcinin ne yaptığını anlatın. Gecikmenin hangi parçaları sabittir, hangileri programcının elindedir?''',
         answer=r'''<p>İşlemci önce yürütmekte olduğu komutu bitirir (1–30 çevrim; bölme ya da çok yazmaçlı taşıma en uzunudur). Ardından donanım sekiz yazmacı yığına iter, işleyicinin adresini vektör tablosundan alır ve oraya dallanır; bu yaklaşık 12 çevrimdir. İşleyici sıradan bir C fonksiyonudur; döndüğünde yazmaçları donanım geri yükler.</p><p>Bundan önce iki gecikme daha olabilir. Daha yüksek ya da eşit öncelikli bir işleyici çalışıyorsa yeni kesme onun bitmesini bekler. Kod bir kritik bölgede kesmeleri kapatmışsa her kesme bölgenin bitmesini bekler.</p><p>Donanım girişi sabittir, komutu bitirmek de sınırlıdır. Öbür işleyicileri ve kritik bölgeleri bekleme ise programcı onları kısa tutmadıkça sınırsızdır. Gerçek zamanlı tasarımda ölçüt ortalama değil en kötü durumdur; bu yüzden işleyiciler en azını yapar (baytı oku, bayrağı ayarla, işi kuyruğa koy) ve kritik bölgeler bir avuç komuttan oluşur.</p>'''),

    dict(kind='classic', title='Bu İşleyiciyi Düzeltin',
         q=r'''Bu UART alma işleyicisindeki sorunları sayın ve işleyiciyi notların önerdiği biçimde yeniden yazın.''',
         code=r'''void uart0_handler(void)
{
    char line[64];
    size_t n = 0;
    while ((UART0->FR & FR_RXFE) == 0)
        line[n++] = (char)(UART0->DR & 0xFFu);
    line[n] = '\0';
    printf("got %s\n", line);
    handle_command(line);
}''',
         answer=r'''<p>(1) Kesmeyi hiç onaylamıyor; bu yüzden sonsuza dek yeniden girilir. (2) <code>printf</code> işleyicide güvenli değildir: yeniden girilebilir değildir ve UART üzerinden milisaniyeler sürer; sinyal işleyicilerindeki kuralın aynısı. (3) Komutu işleyicinin içinde işlemek onu uzatır ve öbür bütün kesmeleri geciktirir. (4) <code>line[n++]</code> sınırsızdır; uzun bir veri patlaması diziyi taşırır. Ayrıca iki kesmeye bölünerek gelen bir komut parça parça işlenir.</p><p>İşleyici yalnızca baytları tek üreticili, tek tüketicili bir halka tampona taşımalı, attıklarını saymalı ve kesmeyi onaylamalıdır:</p><pre>void uart0_handler(void)
{
    while ((UART0-&gt;FR &amp; FR_RXFE) == 0) {
        uint8_t byte = (uint8_t)(UART0-&gt;DR &amp; 0xFFu);
        uint8_t next = (uint8_t)((rx_head + 1u) % RX_SIZE);
        if (next == rx_tail) {
            rx_dropped++;                 /* full: drop, never block */
        } else {
            rx_buf[rx_head] = byte;
            rx_head = next;               /* publish after the data */
        }
    }
    UART0-&gt;ICR = ICR_RXIC;                /* acknowledge */
}</pre><p>Ana döngü baytları <code>rx_get</code> ile alır, sınır denetimiyle bir satırda toplar ve satır sonu gelince <code>handle_command</code>'ı çağırır.</p>'''),

    dict(kind='classic', title='Yoklama mı Kesme mi',
         q=r'''Her durum için yoklamayı ya da kesmeyi seçin ve nedenini söyleyin. (a) Başka işi olmayan bir döngü, bir sıcaklık sensörünü her 100 ms'de okuyor. (b) Pille çalışan bir aygıttaki acil durdurma düğmesine belki yılda bir basılıyor. (c) Ana döngü bir denetim algoritması çalıştırırken bir UART 115200 baud hızında bayt patlamaları alıyor.''',
         answer=r'''<p>(a) Yoklama. Olay düzenli ve öngörülebilirdir; sensörü bilinen bir hızda okuyan döngüde eş zamanlılık ve paylaşılan durum yoktur, zamanlama belirlenimcidir. Kesme boşuna karmaşıklık getirirdi.</p><p>(b) Kesme. Olay seyrek ve acildir; olaylar arasında çekirdek pili korumak için <code>wfi</code> ile uyumalıdır. Yoklama döngüsü bir yıl boyunca tam akım çekerdi. İşleyici düğmenin sıçramasını gidermeli ve kaynağı onaylamalıdır.</p><p>(c) Halka tamponu dolduran bir kesme. 115200 baud'da yaklaşık her 87 µs'de bir bayt gelir (bayt başına 10 bit) ve donanım FIFO'su yalnızca birkaç bayt tutar; UART'a her denetim adımında bir kez bakan döngü veri kaybeder. İşleyici FIFO'yu tampona boşaltır; ana döngü baytları vakti olduğunda alır.</p>'''),
]
