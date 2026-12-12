# Hafta 50 çalışma soruları: Bellek Eşlemeli G/Ç ve Donanım Yazmaçları.

QUESTIONS = [
    dict(kind='mc',
         week=50,
         title='Bire Yazınca Temizlenen Bayrağı Silmek',
         q='Kılavuz, <code>ICR</code> yazmacının 4. bitinin bire yazınca temizlenen (write-one-to-clear) bir bit olduğunu ve aynı yazmacın öbür bitlerinin de böyle bayraklar olduğunu söylüyor. Bir meslektaşınız yalnızca o kesmeyi onaylamak için aşağıdaki satırı yazıyor. Bunda ne yanlış?',
         code='UART0->ICR |= ICR_RXIC;   /* ICR_RXIC is bit 4 */',
         options=['|= işleci volatile bir yazmaç nesnesinde kullanılamaz.', 'Bekleyen her bayrağı okur; geri yazmak hepsini temizler.', '4. bite sıfır yazar, dolayısıyla bayrak hiçbir zaman temizlenmez.', 'Yanlış bir şey yok, çünkü oku-değiştir-yaz diğer bitleri korur.'],
         ok=1,
         why='B: bire yazınca temizlenen bir yazmaçta okuma bekleyen her bayrağı döndürür; o değeri geri yazmak her birine bir 1 yazar. Doğru kod yalnızca istediğiniz biti yazar: <code>UART0-&gt;ICR = ICR_RXIC;</code>. Diğerlerini koru mantığı bu yazmaçlarda tersine işler.'),

    dict(kind='mc', title='Yalnızca -O2\'de Takılan Döngü',
         q=r'''Bir sürücü bayrak yazmacını aşağıdaki makroyla yokluyor. <code>-O0</code> ile hata ayıklama derlemesi çalışıyor; <code>-O2</code> ile yayın derlemesi ise gönderme FIFO'su ilk kez dolduğunda takılıyor. Neden?''',
         code=r'''#define UART_FR (*(uint32_t *)0x4000C018)
while (UART_FR & (1u << 5)) { }   /* wait while TXFF */''',
         options=[
             r'''-O2'de döngü, veri yazmacına yapılan sonraki yazmanın arkasına taşınır.''',
             r'''Yük boş döngünün dışına taşınır ve bayat bir kopya sınanır.''',
             r'''-O2'de tamsayıdan işaretçiye dönüşüm tanımsız sayılıp atılır.''',
             r'''Donanım 5. biti, eniyilenmiş döngünün göremeyeceği hızda siler.''',
         ], ok=1,
         why=r'''B: <code>volatile</code> olmadığında derleyici, boş döngü gövdesinde nesneyi değiştiren hiçbir şey olmadığını varsayabilir; yazmacı bir kez okur ve işlemci yazmacındaki kopyayı sonsuza dek sınar. <code>-O0</code>'da her erişim zaten belleğe gittiği için hata görünmez. Çözüm <code>*(volatile uint32_t *)</code> yazmaktır. Sorun yeniden sıralama değildir; bit gerçekten silinseydi gerçek bir okuma bunu görürdü.'''),

    dict(kind='mc', title='Bir Eksik Ayrılmış Sözcük',
         q=r'''Bir UART için yazmaç bindirmesinde <code>RSR</code> (ofset 0x004) ile <code>FR</code> (ofset 0x018) arasındaki boşluk <code>[4]</code> yerine <code>uint32_t reserved0[3];</code> olarak bildirilmiş. Ne olur?''',
         options=[
             r'''Derleyici eksik sözcüğü kendisi ekler; ofsetler doğru kalır.''',
             r'''Yalnızca FR yanlış olur; dolgu, sonraki üyeleri yeniden hizalar.''',
             r'''FR ve boşluktan sonraki her yazmaç 4 bayt aşağıda adreslenir.''',
             r'''Program derlenmez, çünkü yapının boyutu artık yanlıştır.''',
         ], ok=2,
         why=r'''C: derleyici üyeleri art arda yerleştirir ve donanım haritasından haberi yoktur; kısa bir boşluk <code>FR</code>'yi 0x014'e, sonraki her yazmacı da aynı 4 bayt kadar kaydırır ve hiçbir uyarı çıkmaz. <code>uint32_t</code> üyeler arasına dolgu konmaz; <code>static_assert(offsetof(UART_Type, FR) == 0x18, "FR")</code> yazmadıkça boyutu da denetleyen bir şey yoktur.'''),

    dict(kind='mc', title='volatile Aygıt İçin Yeterli mi',
         q=r'''Bir kılavuz, denetim yazmacına yapılan yazmanın veri yazmacına yapılacak sonraki erişimden önce tamamlanması gerektiğini söylüyor. İki yazmaç da <code>volatile</code> bildirilmiş. Yazma tamponu olan bir çekirdekte başka ne gerekebilir?''',
         options=[
             r'''Hiçbir şey; volatile erişimleri işlemcinin içinde de sıraya koyar.''',
             r'''İki erişim arasında <code>__DSB()</code> gibi bir bellek bariyeri.''',
             r'''Üyelerin yanında yapıyı gösteren işaretçiyi de volatile yapmak.''',
             r'''Derleyici iki erişimi yeniden sıralamasın diye -O0 ile derlemek.''',
         ], ok=1,
         why=r'''B: <code>volatile</code> yalnızca derleyiciyi kısıtlar: her erişim kaynaktaki sırayla üretilir. İşlemci yazmayı yine de tamponlayabilir ya da geciktirebilir. Kılavuzun tamamlanmış bir yazma istediği yerde ayrıca bir bariyer komutu gerekir. volatile bir işaretçi yeni bir şey katmaz; <code>-O0</code> da yalnızca derleyiciyi etkiler.'''),

    dict(kind='output', title='Oku-Değiştir-Yaz ile Atama',
         q=r'''Satır denetim yazmacı birkaç alan tutar. Program yazmacın bir okunuşunu ve sözcük uzunluğu ile FIFO etkinleştirme bitini ayarlamanın iki yolunu modelliyor. Ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

#define WLEN_MASK (3u << 5)
#define WLEN_8    (3u << 5)
#define FEN       (1u << 4)

int main(void)
{
    uint32_t lcrh = 0x4Bu;              /* value read from LCRH */
    uint32_t rmw = lcrh;
    rmw &= ~WLEN_MASK;                  /* clear the field */
    rmw |= WLEN_8 | FEN;                /* set the new value */
    uint32_t assigned = WLEN_8 | FEN;   /* plain assignment */
    printf("before   0x%02X\n", (unsigned)lcrh);
    printf("rmw      0x%02X\n", (unsigned)rmw);
    printf("assigned 0x%02X\n", (unsigned)assigned);
    printf("lost     0x%02X\n", (unsigned)(rmw & ~assigned));
    return 0;
}''',
         answer=r'''<pre>before   0x4B
rmw      0x7B
assigned 0x70
lost     0x0B</pre><p>0x4B, 0100 1011'dir; yani 0, 1, 3 ve 6. bitler birdir. WLEN alanını (5. ve 6. bitler, maske 0x60) silmek 0x0B bırakır; <code>WLEN_8 | FEN</code> (0x70) eklemek 0x7B verir. Düz atama 0x70 yazar ve başka alanlara ait 0, 1 ve 3. bitleri siler: "lost" satırındaki 0x0B budur. Tek bir alan bu yüzden oku-değiştir-yaz ile değiştirilir.</p>'''),

    dict(kind='output', title='Bindirmeyi offsetof ile Denetlemek',
         q=r'''İki yazmaç bindirmesi yalnızca <code>RSR</code>'den sonraki ayrılmış dizide ayrılıyor. Program ne yazdırır? (<code>%#x</code> on altılı bir sayıyı <code>0x</code> önekiyle yazdırır.)''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#define OFF(T, m) ((unsigned)offsetof(T, m))
typedef struct {
    volatile uint32_t DR, RSR;
    uint32_t reserved0[4];          /* 0x008-0x014 */
    volatile uint32_t FR;           /* 0x018 */
    uint32_t reserved1;             /* 0x01C */
    volatile uint32_t ILPR, IBRD;   /* 0x020, 0x024 */
} Good;
typedef struct {
    volatile uint32_t DR, RSR;
    uint32_t reserved0[3];          /* one word short */
    volatile uint32_t FR;
    uint32_t reserved1;
    volatile uint32_t ILPR, IBRD;
} Bad;

int main(void)
{
    printf("good FR=%#x IBRD=%#x\n", OFF(Good, FR), OFF(Good, IBRD));
    printf("bad  FR=%#x IBRD=%#x\n", OFF(Bad, FR), OFF(Bad, IBRD));
    return 0;
}''',
         answer=r'''<pre>good FR=0x18 IBRD=0x24
bad  FR=0x14 IBRD=0x20</pre><p><code>Good</code>'da DR 0'da, RSR 4'tedir; dört ayrılmış sözcük 0x08–0x14 aralığını kaplar, böylece FR kılavuzdaki gibi 0x18'de, IBRD de 0x24'tedir. Bir ayrılmış sözcük eksik olunca FR 0x14'e düşer ve sonraki her yazmaç 4 bayt aşağı kayar. İki sürüm de uyarı vermez; her ofset için yazılan bir <code>static_assert</code> bu denetimi derleyicinin her derlemede yaptığı bir işe çevirir.</p>'''),

    dict(kind='output', title='Baytı Çıkaran Okuma',
         q=r'''<code>read_dr</code> bir UART veri yazmacını modelliyor: her okuma alma FIFO'sundan bir bayt çıkarır, FIFO boşken -1 döndürür. Program ne yazdırır?''',
         code=r'''#include <stdio.h>

static const char fifo[] = "ABCDEF";   /* bytes waiting */
static int pos;

static int read_dr(void)               /* each read pops a byte */
{
    return fifo[pos] ? fifo[pos++] : -1;
}

int main(void)
{
    int c;
    printf("buggy:");
    while (read_dr() != -1) {
        c = read_dr();
        printf(" %c", c);
    }
    pos = 0;                           /* refill the FIFO */
    printf("\nfixed:");
    while ((c = read_dr()) != -1) printf(" %c", c);
    printf("\n");
    return 0;
}''',
         answer=r'''<pre>buggy: B D F
fixed: A B C D E F</pre><p>Hatalı döngüde koşul bir bayt okuyup atar, gövde ise sonrakini okur. A, C ve E sınamada tüketildiği için yalnızca B, D ve F yazdırılır; yedinci okuma FIFO'yu boş bulur ve döngü biter. Düzeltilmiş döngü bir kez okuyup değeri bir değişkene koyar ve onu kullanır. Yazmaç okumasının yan etkisi olabilir; bu yüzden "gereksiz" görünen bir okuma gereksiz değildir.</p>'''),

    dict(kind='classic', title='Yazmaç Tablosundan C Koduna',
         q=r'''Kılavuz şunu söylüyor: <code>UARTFR</code>, 0x4000C000'daki UART'ın 0x018 ofsetindedir; 7. bit TXFE, 5. bit TXFF, 4. bit RXFE, 3. bit BUSY'dir ve hepsi salt okunurdur. Yazmaç ve bitleri için makro tanımlarını ve <code>bool uart_tx_full(void)</code> fonksiyonunu yazın. Her parçayı neyin doğru kıldığını söyleyin.''',
         answer=r'''<pre>#define UART0_BASE 0x4000C000u
#define UART_FR (*(volatile uint32_t *)(UART0_BASE + 0x018u))
#define FR_BUSY (1u &lt;&lt; 3)
#define FR_RXFE (1u &lt;&lt; 4)
#define FR_TXFF (1u &lt;&lt; 5)
#define FR_TXFE (1u &lt;&lt; 7)

bool uart_tx_full(void)
{
    return (UART_FR &amp; FR_TXFF) != 0;
}</pre><p>Adres, kılavuzdaki gibi taban artı ofsettir. İşaretçi türü <code>volatile uint32_t *</code>'dır: yazmaç 32 bit genişliğindedir ve program yazmadan değişir; bu yüzden kaynaktaki her okuma gerçekten yapılmalıdır. Bit maskeleri işaretsiz sabitlerdir (<code>1u</code>); 31. bite kaydırma bile tanımlıdır. Fonksiyon yalnızca okur; FR salt okunur olduğundan ona yazmak en iyi durumda yok sayılır. Yapı bindirmesi biçiminde aynı yazmaç <code>FR</code> üyesidir ve <code>static_assert(offsetof(UART_Type, FR) == 0x18, "FR")</code> yerinin doğru olduğunu kanıtlar.</p>'''),

    dict(kind='classic', title='Bu Sürücüyü İnceleyin',
         q=r'''Aşağıdaki bindirmenin bütün üyeleri <code>volatile</code>'dır. Bu sürücü kodundaki üç kusuru bulun ve düzeltilmiş sürümü verin.''',
         code=r'''void uart_init(void)
{
    UART0->CTL  = CTL_UARTEN | CTL_TXE | CTL_RXE;
    UART0->IBRD = 10;
    UART0->FBRD = 54;
    UART0->LCRH = LCRH_WLEN_8;
}

bool uart_getc(char *out)
{
    if ((UART0->DR & 0xFFu) == 0) return false;
    *out = (char)(UART0->DR & 0xFFu);
    return true;
}''',
         answer=r'''<p>(1) UART önce etkinleştirilip sonra yapılandırılıyor; bu yüzden bir süre eski ayarlarla çalışır. Devre dışı bırakın, yapılandırın, en son etkinleştirin. (2) <code>LCRH</code>'ye atama yapılıyor; bu, öbür bütün alanlara ve ayrılmış bitlere sıfır yazar. Tek alanı oku-değiştir-yaz ile değiştirin. (3) <code>uart_getc</code>, <code>DR</code>'yi iki kez okuyor. İlk okuma FIFO'dan zaten bir bayt çıkarır; böylece her iki bayttan biri kaybolur ve alınan sıfır baytı "veri yok" sayılır. Bunun yerine RXFE bayrağını sınayın ve <code>DR</code>'yi bir kez okuyun.</p><pre>void uart_init(void)
{
    UART0-&gt;CTL = 0;                       /* disable */
    UART0-&gt;IBRD = 10;
    UART0-&gt;FBRD = 54;
    uint32_t v = UART0-&gt;LCRH;
    v &amp;= ~LCRH_WLEN_MASK;
    v |= LCRH_WLEN_8;
    UART0-&gt;LCRH = v;
    UART0-&gt;CTL = CTL_UARTEN | CTL_TXE | CTL_RXE;   /* enable last */
}

bool uart_getc(char *out)
{
    if (UART0-&gt;FR &amp; FR_RXFE) return false;     /* FIFO empty */
    *out = (char)(UART0-&gt;DR &amp; 0xFFu);        /* one read */
    return true;
}</pre>'''),

    dict(kind='classic', title='Makrolar mı Yapı Bindirmesi mi',
         q=r'''Notlardaki iki yazmaç tanımlama biçimini karşılaştırın. Yapı bindirmesinin iki üstünlüğünü ve getirdiği bir riski verin; <code>volatile</code>'ın nereye yazıldığını söyleyin.''',
         answer=r'''<p>Makro biçiminde her yazmaç <code>(*(volatile uint32_t *)(BASE + 0x018))</code> gibi bir ifadedir. Basittir ve birçok üretici başlık dosyası bunu kullanır; ama makronun türü ve kapsamı yoktur, hata ayıklayıcı da onu gösteremez.</p><p>Yapı bindirmesi bütün çevre birimini, üyeleri adres sırasıyla yazmaçlar olan bir tür olarak tanımlar; taban adresi işaretçiye dönüştüren tek bir makro eklenir. Üstünlükleri: erişimler tür denetiminden geçer, bir çevre biriminin yazmaçları bir arada durur, birden çok örnek (UART0, UART1) aynı türü paylaşır ve GDB çevre birimini adlı bir yapı olarak yazdırır (<code>print/x *UART0</code>).</p><p>Risk yerleşimdedir: ayrılmış üyeler donanım haritasındaki her boşluğu aynen kurmalıdır. Tek bir yanlış boşluk sonraki bütün yazmaçları sessizce kaydırır; bu yüzden her ofseti <code>offsetof</code> ve <code>static_assert</code> ile denetleyin. <code>volatile</code> her üyeye yazılır (gösterilen türe yazmak da işe yarardı); üyelere yazmak, her birinin donanım olduğunu belgeler.</p>'''),
]
