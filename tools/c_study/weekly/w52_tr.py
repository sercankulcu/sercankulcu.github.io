# Hafta 52 çalışma soruları: Bağlayıcı Betikleri ve Ürün Yazılımı Bellek Yerleşimi.

QUESTIONS = [
    dict(kind='mc',
         week=52,
         title='Bağlayıcı Sembolünü Okumak',
         q='Bir bağlayıcı betiği <code>_data_start = .;</code> tanımlıyor. C kodu sembolü gösterildiği gibi bildirip kullanıyor. İkinci satır ne yapar?',
         code='extern uint32_t _data_start;\nuint32_t v = _data_start;',
         options=["v'ye .data'nın başladığı adresi atar.", 'Sembolün depolaması olmadığı için bağlama sırasında hata verir.', "Depolamasız sembolün değeri olmadığından v'yi sıfır yapar.", "v'ye adresin kendisini değil, o adreste saklanan sözcüğü atar."],
         ok=3,
         why='D: bağlayıcı yalnızca bir adres kaydeder; bu yüzden bildirim, o adreste duran bir değişkeni tanımlar. Onu okumak oradaki baytları okumaktır. Adresi almak için <code>&amp;_data_start</code> yazın ya da sembolü dizi olarak bildirin; böylece ad zaten adresin kendisi olur.'),

    dict(kind='mc', title='Hangi Değişken Hem Flash Hem RAM Harcar',
         q=r'''Dosya kapsamındaki bu dört tanımdan hangisi hem flash imajında hem de RAM'de yer kaplar?''',
         code=r'''static const uint32_t table[16] = { 1, 2, 3 };
static uint8_t  scratch[1024];
static uint32_t marker  = 0xA5A5A5A5u;
static uint32_t counter = 0;''',
         options=[
             r'''<code>table</code>, çünkü ilk değer listesi RAM'e kopyalanır.''',
             r'''<code>scratch</code>, çünkü iki bölgede de 1024 bayt ayrılır.''',
             r'''<code>marker</code>; değeri flaşta saklanır ve RAM'e kopyalanır.''',
             r'''<code>counter</code>, çünkü açıkça yazılan sıfır imajda saklanır.''',
         ], ok=2,
         why=r'''C: <code>marker</code> .data bölümündedir: ilk değeri flaşta (LMA) saklanır ve sıfırlama işleyicisi onu RAM'deki değişkene (VMA) kopyalar. <code>table</code> const olduğundan flaştaki .rodata'da kalır ve RAM harcamaz. <code>scratch</code> ile açık sıfırına rağmen <code>counter</code> .bss'e gider: yalnızca boyut kaydedilir ve başlangıç kodu o RAM'i siler.'''),

    dict(kind='mc', title='AT> FLASH Ne Söyler',
         q=r'''Bağlayıcı betiğinde .data çıktı bölümü <code>} &gt; RAM AT&gt; FLASH</code> ile bitiyor. Bu satır ne söyler?''',
         options=[
             r'''Bölüm RAM'de adreslenir, baytları ise flaşta saklanır.''',
             r'''Bölüm RAM'de saklanır ve açılışta flaştan yürütülür.''',
             r'''Bölüm sığarsa RAM'e, sığmazsa flaşa yerleştirilir.''',
             r'''Bağlayıcı, main'den önce bölümü flaştan RAM'e kopyalar.''',
         ], ok=0,
         why=r'''A: <code>&gt; RAM</code> VMA'yı, yani kodun değişkenler için kullandığı adresi belirler; <code>AT&gt; FLASH</code> ise LMA'yı, yani ilk değerlerin imajda saklandığı yeri. Bağlayıcı çalışma zamanında hiçbir şey kopyalamaz; bunu sıfırlama işleyicisi <code>_data_load</code>, <code>_data_start</code> ve <code>_data_end</code> ile yapar. Yedek bir yer de yoktur: bölgesine sığmayan bir bölüm bağlama hatasıdır.'''),

    dict(kind='mc', title='size Çıktısını Okumak',
         q=r'''<code>arm-none-eabi-size</code> bir imaj için <code>text 1632</code>, <code>data 8</code> ve <code>bss 1028</code> bildiriyor. Bu bölümler ne kadar flash ve ne kadar RAM kullanır (yığın sayılmadan)?''',
         options=[
             r'''Flash 1632 bayt, RAM 1036 bayt.''',
             r'''Flash 1640 bayt, RAM 1036 bayt.''',
             r'''Flash 1640 bayt, RAM 1028 bayt.''',
             r'''Flash 2668 bayt, RAM 8 bayt.''',
         ], ok=1,
         why=r'''B: .data iki kez sayılır. İlk değerleri flaşta saklanır (1632 + 8 = 1640), değişkenler ise RAM'de yaşar (8 + 1028 = 1036). .bss hiç flash harcamaz. 2668, üç sayının düz toplamı olan <code>dec</code> sütunudur ve bu iki değerden hiçbiri değildir.'''),

    dict(kind='output', title='Sıfırlama İşleyicisinin Benzetimi',
         q=r'''Bu program sıfırlama işleyicisini, açılıştaki RAM'i temsil eden bir dizi üzerinde modelliyor (her sözcük 0xEEEEEEEE). <code>ram[0..1]</code> .data, <code>ram[2..4]</code> .bss, <code>ram[5]</code> ise yığına aittir. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>

static const uint32_t flash_init[] = { 0xA5A5A5A5u, 42u };  /* LMA */
static uint32_t ram[6] = { 0xEEEEEEEEu, 0xEEEEEEEEu, 0xEEEEEEEEu,
                           0xEEEEEEEEu, 0xEEEEEEEEu, 0xEEEEEEEEu };

int main(void)
{
    uint32_t *data_start = &ram[0], *data_end = &ram[2];
    uint32_t *bss_start = &ram[2], *bss_end = &ram[5];
    const uint32_t *src = flash_init;
    for (uint32_t *p = data_start; p < data_end; p++) *p = *src++;
    for (uint32_t *p = bss_start; p < bss_end; p++) *p = 0;
    for (int i = 0; i < 6; i++)
        printf("ram[%d] = 0x%08lX\n", i, (unsigned long)ram[i]);
    printf(".data %d words, .bss %d words\n",
           (int)(data_end - data_start), (int)(bss_end - bss_start));
    return 0;
}''',
         answer=r'''<pre>ram[0] = 0xA5A5A5A5
ram[1] = 0x0000002A
ram[2] = 0x00000000
ram[3] = 0x00000000
ram[4] = 0x00000000
ram[5] = 0xEEEEEEEE
.data 2 words, .bss 3 words</pre><p>İlk döngü ilk değerleri <code>flash_init</code>'ten (LMA) .data'ya (VMA) kopyalar: 0xA5A5A5A5 ve 0x2A olan 42. İkinci döngü .bss'i siler. <code>ram[5]</code> iki aralığın da dışındadır ve tıpkı yığın gibi içinde ne varsa onu korur. Boyutlar, gerçek başlangıç kodundaki <code>_data_end - _data_start</code> gibi, <code>uint32_t</code> öğesi cinsinden işaretçi farklarıdır.</p>'''),

    dict(kind='output', title='İmajın Yerleşimi',
         q=r'''<code>align</code>, bir adresi bağlayıcı betiğindeki <code>ALIGN(n)</code> gibi yukarı yuvarlıyor. 0x65A baytlık bir .text, 6 baytlık .data, 0x403 baytlık .bss ve 8'e hizalı 4 KB'lık bir yığınla program ne yazdırır?''',
         code=r'''#include <stdio.h>

typedef unsigned long addr_t;

static addr_t align(addr_t a, addr_t n)    /* like ALIGN(n) */
{
    return (a + n - 1) & ~(n - 1);
}

int main(void)
{
    addr_t etext = align(0x00000000ul + 0x65Aul, 4); /* .text size */
    addr_t data = 0x20000000ul;
    addr_t edata = align(data + 0x6ul, 4);           /* .data size */
    addr_t ebss = align(edata + 0x403ul, 4);         /* .bss size */
    addr_t stack = align(ebss, 8);
    printf(".text  %08lX..%08lX\n", 0ul, etext);
    printf(".data  %08lX..%08lX  LMA %08lX\n", data, edata, etext);
    printf(".bss   %08lX..%08lX\n", edata, ebss);
    printf("stack  %08lX..%08lX\n", stack, stack + 0x1000ul);
    printf("flash  %lu bytes\n", etext + (edata - data));
    return 0;
}''',
         answer=r'''<pre>.text  00000000..0000065C
.data  20000000..20000008  LMA 0000065C
.bss   20000008..2000040C
stack  20000410..20001410
flash  1636 bytes</pre><p>.text 0x65A'da biter ve 0x65C'ye yuvarlanır. .data'nın ilk değerleri orada saklanır (LMA); bölümün kendisi ise RAM'de 0x20000000'da başlar ve yukarı yuvarlanan 6 bayt 0x20000008'de biter. Ardından .bss gelir: 0x20000008 + 0x403 = 0x2000040B, yuvarlanınca 0x2000040C. Yığın 8 bayt hizası ister; bu yüzden 0x20000410'da başlar ve 0x1000 sonra biter. Flash, .text'i ve .data değerlerinin 8 baytını tutar: 0x65C + 8 = 1628 + 8 = 1636.</p>'''),

    dict(kind='output', title='Boyanmış Yığın Unutmaz',
         q=r'''Yığın, bir örüntüyle boyanmış 16 sözcük olarak modellenmiştir ve <code>stack[15]</code>'ten aşağı doğru büyür. Her çağrı kullandığı sözcüklerin üzerine yazar; <code>used_bytes</code> ise alttan yukarı doğru ilk değişmiş sözcüğü arar. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdint.h>
#define WORDS 16
#define PAINT 0xC0DEC0DEu
static uint32_t stack[WORDS];        /* stack[0] is the bottom */

static void call_using(int words)    /* the stack grows down */
{
    for (int i = WORDS - words; i < WORDS; i++) stack[i] = 0;
}
static unsigned used_bytes(void)
{
    int i = 0;
    while (i < WORDS && stack[i] == PAINT) i++;
    return (unsigned)(WORDS - i) * 4u;
}

int main(void)
{
    for (int i = 0; i < WORDS; i++) stack[i] = PAINT;
    call_using(3); printf("3 words : %u bytes\n", used_bytes());
    call_using(7); printf("7 words : %u bytes\n", used_bytes());
    call_using(2); printf("2 words : %u bytes\n", used_bytes());
    return 0;
}''',
         answer=r'''<pre>3 words : 12 bytes
7 words : 28 bytes
2 words : 28 bytes</pre><p>3 sözcük isteyen çağrı <code>stack[13..15]</code>'i değiştirir: 12 bayt. 7 sözcük isteyen çağrı <code>stack[9..15]</code>'i değiştirir: 28 bayt. Son çağrı yalnızca 2 sözcük kullanır, ama daha derindeki sözcükleri yeniden boyayan yoktur; ölçüm 28'de kalır. Boyama en yüksek doluluk işaretini, yani yığının şimdiye kadar indiği en derin noktayı ölçer; en kötü durum iş yükü çalıştırıldıktan sonra yığını boyutlandırmak için gereken sayı tam da budur.</p>'''),

    dict(kind='classic', title='Her Betiğin Gerektirdiği İki Satır',
         q=r'''Bir ürün yazılımı bağlayıcı betiğinde şu satırların her biri olmasa ne ters gider, açıklayın: (a) <code>--gc-sections</code> ile bağlanan bir derlemede <code>KEEP(*(.vectors))</code>; (b) <code>ASSERT(_stack_top &lt;= ORIGIN(RAM) + LENGTH(RAM), "RAM overflow")</code>.''',
         answer=r'''<p>(a) Vektör tablosuna hiçbir C kodu başvurmaz; işlemci onu doğrudan 0 adresinden okur. Bu yüzden bölüm çöp toplama, kullanılmayan bir bölüm görür ve onu atar. İmaj hatasız bağlanır, aygıt ise açılmaz. <code>KEEP</code> atılmasını yasaklar; tablo ayrıca .text'in başında olmalıdır, yoksa işlemci yanlış başlangıç yığın işaretçisini okur.</p><p>(b) Denetim olmadan, kalan RAM'e sığmayacak kadar büyük bir yığın ancak çalışma zamanında, .bss'in içine büyüyüp değişkenleri sessizce değiştirdiğinde fark edilir. <code>ASSERT</code> ise bağlamayı başarısız kılar: aygıt değil derleme bozulur. Yığın ayrı bir bölüm olduğunda GNU ld de bölge taşmasını bildirir; denetim en çok, yığının tepesi RAM'in sonu gibi yalnızca bir sembol olduğunda önemlidir, çünkü bunu başka hiçbir şey denetlemez.</p>'''),

    dict(kind='classic', title='objdump Çıktısında LMA ve VMA',
         q=r'''<code>objdump -h</code> şu satırları yazdırıyor. Her birini açıklayın ve bağlayıcı sembolleri dizi olarak bildirilmiş biçimde .data ile .bss'i geçerli kılan sıfırlama işleyicisi kodunu yazın.''',
         code=r'''Idx Name   Size      VMA       LMA
  0 .text  00000660  00000000  00000000
  1 .data  00000008  20000000  00000660
  2 .bss   00000404  20000008  20000008''',
         answer=r'''<p>.text'in VMA'sı ve LMA'sı eşittir: kod saklandığı yerden, doğrudan flaştan çalışır. .data RAM'de 0x20000000'da adreslenir, ama 8 baytlık ilk değerleri flaşta, .text'in hemen ardından 0x660'ta saklanır; çünkü açılışta RAM boştur. .bss RAM'de .data'dan sonra başlar; NOLOAD olduğu için dosyada ondan hiçbir şey saklanmaz ve LMA'sı yalnızca VMA'sına eşittir.</p><pre>extern uint32_t _data_start[], _data_end[], _data_load[];
extern uint32_t _bss_start[], _bss_end[];
int main(void);

void reset_handler(void)
{
    const uint32_t *src = _data_load;
    uint32_t *dst = _data_start;
    while (dst &lt; _data_end) *dst++ = *src++;   /* LMA -&gt; VMA */
    for (dst = _bss_start; dst &lt; _bss_end; dst++) *dst = 0;
    main();
    for (;;) { }
}</pre><p>Dizi olarak bildirilen her sembolün adı zaten adresinin kendisidir; <code>&amp;</code> gerekmez ve değerin yanlışlıkla okunması olanaksızdır.</p>'''),

    dict(kind='classic', title='Yığını Tahmin Etmeyin, Ölçün',
         q=r'''Bir meslektaşınız yığını "önceki projede öyleydi" diye 1 KB yapıyor. Yığın boyutunun kanıta dayanarak nasıl belirleneceğini anlatın; taşmaya karşı iki savunmayı daha bedelleriyle birlikte sayın.''',
         answer=r'''<p>Sıfırlama işleyicisinin başında bütün yığın bölgesini bilinen bir örüntüyle doldurun, en kötü durum iş yükünü çalıştırın (en derin çağrı zincirleri, her kesme olabildiğince iç içe), sonra alttan başlayarak örüntüsü bozulmuş ilk sözcüğü arayın. Oradan tepeye kadar olan uzaklık en yüksek doluluk işaretidir. Bir pay ekleyip boyutu belirleyin ve bölgelerin sığdığı her derlemede denetlensin diye bağlayıcı <code>ASSERT</code>'ini koruyun.</p><p>Kanarya: yığının dibinde bilinen değerli bir sözcük, belli aralıklarla denetlenir. Bedeli neredeyse yoktur, ama taşmayı ancak olduktan sonra fark eder. Yığının hemen altında erişime kapalı bir MPU bölgesi: taşma olduğu anda bir hataya (fault) dönüşür; bedeli MPU'yu yapılandırmak ve bölgelerinden birini harcamaktır. Cortex-M'de varsayılan olarak koruma sayfası yoktur; bunlar olmadan taşma sessizce .bss'e akar.</p>'''),
]
