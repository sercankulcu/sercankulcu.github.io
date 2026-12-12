# -*- coding: utf-8 -*-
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

QUESTIONS = [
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
    dict(kind='mc', week=36, title='Hangi Kategori',
         q='Aşağıdakilerden hangisi belirtilmemiş ya da tanımsız değil, <em>gerçekleme tanımlı</em> davranıştır?',
         options=['Tek bir fonksiyon çağrısındaki argümanların değerlendirilme sırası',
                  'Düz <code>char</code> türünün işaretli mi işaretsiz mi olduğu',
                  'Bir <code>uint32_t</code> değeri 32 bit konum sola kaydırmak',
                  'İçine hiçbir değer yazılmamış yerel bir <code>int</code>\'i okumak'],
         ok=1,
         why='B: düz <code>char</code>\'ın işaretli olup olmadığını her gerçekleme kendisi seçer ve belgeler; bu yüzden belgeden öğrenilip o platform için ona güvenilebilir. Argümanların değerlendirilme sırası belirtilmemiştir: birkaç sıraya izin verilir ve hangisinin kullanıldığı hiçbir yerde kaydedilmez. Tam genişlik kadar kaydırmak ve ilkellenmemiş bir yereli okumak ise tanımsızdır: standart programa hiçbir gereksinim koymaz.'),
    dict(kind='mc', week=36, title='Bir float\'ın Bitlerini Okumak',
         q='Hangi deyim, <code>float f</code>\'nin bit örüntüsünü <code>uint32_t u</code>\'ya standardın tanımladığı bir yolla kopyalar?',
         options=['<code>u = (uint32_t)f;</code>',
                  '<code>u = *(uint32_t *)&amp;f;</code>',
                  '<code>u = *(uint32_t *)(void *)&amp;f;</code>',
                  '<code>memcpy(&amp;u, &amp;f, sizeof u);</code>'],
         ok=3,
         why='D: <code>memcpy</code> baytları kopyalar ve herhangi bir nesneye bayt olarak erişmek her zaman serbesttir; derleyiciler bu küçük kopyayı tek bir yazmaç taşımasına çevirir. B ve C şıkları bir <code>float</code>\'ı <code>uint32_t</code> türünde bir sol değer üzerinden okur; bu, katı takma ad kuralını çiğner. Araya <code>void *</code> koymak bir şey değiştirmez. A şıkkı bitleri yeniden yorumlamaz, <em>değeri</em> dönüştürür: 1.5 değeri 1 olur.'),
    dict(kind='mc', week=36, title='Aynı Dizinin İçinde Kopyalamak',
         q='Bir programcı, <code>char buf[64]</code> içindeki dizginin ilk karakterini atmak için <code>memcpy(buf, buf + 1, strlen(buf));</code> yazıyor. Bu çağrının sorunu nedir?',
         options=['Sorun yoktur; <code>memcpy</code> soldan sağa kopyaladığı için örtüşme zararsızdır',
                  'Kaynak ve hedef aynı dizi olduğu için çağrı derlenmez',
                  'Bölgeler örtüşür; oysa <code>memcpy</code>, <code>restrict</code> ile örtüşmeyeceklerini vaat eder',
                  'Sondaki null bayt kopyalanmaz, bu yüzden sonuç artık bir dizgi değildir'],
         ok=2,
         why='C: <code>memcpy</code>\'nin parametreleri <code>restrict</code> nitelemelidir; bu yüzden örtüşen bölgeler, hiçbir tanılama iletisi vermeyen tanımsız davranıştır. Bir gerçekleme herhangi bir sırayla ya da bloklar hâlinde kopyalayabilir. Örtüşen kopyalar için doğru fonksiyon <code>memmove</code>\'dur. D şıkkı yanlıştır: kaynakta <code>strlen(buf) - 1</code> karakter ve null bayt, yani tam <code>strlen(buf)</code> bayt vardır.'),
    dict(kind='output', week=36, title='Sarmış Bir Boyutu Reddetmek',
         q='Bu program ne yazdırır? (32 bitlik ve 64 bitlik <code>size_t</code> ile aynı çıktıyı verir.)',
         code=r'''#include <stdio.h>
#include <stdint.h>

static int mul_fits(size_t count, size_t size)
{
    return size == 0 || count <= SIZE_MAX / size;
}

int main(void)
{
    size_t huge = SIZE_MAX / 48 + 2;
    printf("%d\n", mul_fits(10, 48));
    printf("%d\n", mul_fits(huge, 48));
    printf("%d\n", mul_fits(SIZE_MAX, 1));
    printf("%d\n", mul_fits(SIZE_MAX / 2 + 1, 2));
    printf("%zu\n", huge * 48);
    return 0;
}
''',
         answer='<pre>1\n0\n1\n0\n80</pre><p><code>mul_fits</code> çarpmak yerine böler; bu yüzden sınamanın kendisi hiçbir zaman taşmaz. <code>huge</code>, sığan en büyük sayıdan iki fazladır; <code>SIZE_MAX / 2 + 1</code> ile 2\'nin çarpımı da <code>SIZE_MAX</code>\'tan tam bir fazladır; ikisi de reddedilir. Son satır, denetimsiz bir <code>malloc(count * size)</code> çağrısının ne alacağını gösterir: çarpım 80 bayta sarar, yani çok büyük bir sayı için küçücük bir tampon. İşaretsiz sarma tanımlı olduğu için program bu değeri yazdırabilir.</p>'),
    dict(kind='output', week=36, title='Kuralı Çiğnemeden Bitler',
         q='Bu program ne yazdırır? (Olağan IEEE 754 32 bitlik <code>float</code> varsayılsın.)',
         code=r'''#include <stdio.h>
#include <stdint.h>
#include <string.h>

static uint32_t bits_of(float f)
{
    uint32_t u;
    memcpy(&u, &f, sizeof u);
    return u;
}

int main(void)
{
    union { float f; uint32_t u; } conv = { .f = -2.0f };
    printf("%08X\n", (unsigned)bits_of(1.0f));
    printf("%08X\n", (unsigned)conv.u);
    uint32_t one = 1;
    unsigned shift = 32;
    if (shift < 32) printf("%08X\n", (unsigned)(one << shift));
    else puts("refused");
    shift = 31;
    if (shift < 32) printf("%08X\n", (unsigned)(one << shift));
    return 0;
}
''',
         answer='<pre>3F800000\nC0000000\nrefused\n80000000</pre><p>1.0\'ın işaret biti 0, üssü 127 ve kesir kısmı boştur; bu <code>0x3F800000</code> eder. -2.0\'ın işaret biti 1, üssü 128\'dir; bu da <code>0xC0000000</code> eder. İki okuma da tanımlıdır: <code>memcpy</code> bayt kopyalar ve C\'de bir birleşimin öteki üyesini okumaya izin verilir. 32 bitlik bir değeri 32 kaydırmak tanımsız olurdu, bu yüzden koruma onu reddeder; 31 kaydırmak ise sorunsuzdur.</p>'),
    dict(kind='classic', week=36, title='Erişimden Sonra Gelen Null Denetimi',
         q='Bu fonksiyon, null işaretçi için -1 döndürmek üzere yazıldı. <code>-O0</code> ile yapılan sınamalarda bir sorun görülmedi. Optimize eden bir derleyicinin bu fonksiyona ne yapabileceğini açıklayın ve fonksiyonu düzeltin.',
         code=r'''int first_or_default(const int *p)
{
    int value = *p;
    if (p == NULL) {
        return -1;
    }
    return value;
}''',
         answer='<p>İşaretçinin içeriğine, sınanmadan önce erişiliyor. Null bir işaretçinin içeriğine erişmek tanımsızdır; bu yüzden derleyici, doğru bir programın ilk satıra hiçbir zaman <code>p == NULL</code> ile gelmeyeceğini varsayabilir. Buradan sınamanın her zaman yanlış olduğu sonucunu çıkarır ve dalı siler. <code>-O2</code>\'de null bir argüman, kaynak onu ele alıyor gibi görünse de programı çökertir ya da sıfır adresinde ne varsa onu okur. 2009\'daki Linux çekirdeği hatası tam olarak bu biçimdeydi.</p><p>Sınama önce yapılmalıdır:</p><pre>int first_or_default(const int *p)\n{\n    if (p == NULL) {\n        return -1;\n    }\n    return *p;\n}</pre><p>Genel kural şudur: işlemden önce ön koşullar denetlenir; böylece işlemin tanımlı olduğu kanıtlanır. Tanımsız işlemden sonra konan bir denetim, tam da gerektiği anda silinebilir.</p>'),
    dict(kind='classic', week=36, title='Açığı Olan Bir Günlük Fonksiyonu',
         q='Bir sunucu, istemcilerden gelen metni aşağıdaki fonksiyonla günlüğe yazıyor. Bir istemci ona ne yaptırabilir ve sorun nasıl düzeltilir? Sorunu hangi derleyici seçeneği bildirir?',
         code=r'''void log_message(const char *user_text)
{
    printf(user_text);
    putchar('\n');
}''',
         answer='<p>Biçim dizgisini istemci belirliyor. Metinde <code>%s</code> ya da <code>%x</code> varsa <code>printf</code>, hiç geçirilmemiş argümanları okur; bu da yığının içeriğini sızdırır ya da programı çökertir. Metinde <code>%n</code> varsa <code>printf</code>, o ana dek yazdırılan karakter sayısını yığından alınan bir adrese yazar; bu, seçilen bir belleğe yazmaya dönüştürülebilir. Biçim dizgisi zafiyeti 1990\'lardan beri uzaktan kod çalıştırmanın bir yoludur.</p><p>Çözüm, metni biçim olarak değil, veri olarak geçirmektir: <code>printf("%s\\n", user_text);</code> ya da <code>puts(user_text);</code>. Böylece <code>%n</code> yalnızca iki karakter olur.</p><p><code>-Wformat-security</code>, argümansız ve sabit olmayan bir biçim dizgisi için uyarır. Bu seçenek <code>-Wall</code> ya da <code>-Wextra</code> içinde yoktur; uyarı seçeneklerine ayrıca eklenmelidir.</p>'),
    dict(kind='classic', week=36, title='Fazla Küçük Ayrılan Bellek',
         q='Bu koddaki güvenlik hatasını bulun, bir saldırganın onu nasıl kullandığını açıklayın ve iki düzeltme yolu verin. <code>count</code> bir ağ paketinden gelir ve <code>sizeof(Record)</code> 48\'dir.',
         code=r'''Record *r = malloc(count * sizeof(Record));
if (r == NULL) {
    return -1;
}
for (size_t i = 0; i < count; i++) {
    r[i] = read_record(conn);
}''',
         answer='<p><code>count * sizeof(Record)</code> çarpımı <code>size_t</code> içinde hesaplanır ve <code>SIZE_MAX</code>\'tan büyük olduğunda sarar. Saldırgan, <code>SIZE_MAX / 48</code>\'in biraz üstünde bir sayı gönderir; çarpım birkaç düzine bayta sarar, <code>malloc</code> başarılı olur ve null denetimi geçilir. Döngü ise kayıtları bu küçük bloğun sonunun çok ötesine, içeriğini saldırganın seçtiği verilerle yazar: tam sayı taşması, heap üzerinde bir tampon taşmasına dönüşmüştür.</p><p>1. çözüm: çarpmadan önce sayıyı reddetmek, <code>if (count &gt; SIZE_MAX / sizeof(Record)) return -1;</code>. 2. çözüm: belleği <code>calloc(count, sizeof(Record))</code> ile ayırmak; bu fonksiyon iki çarpanı ayrı alır ve çarpım sığmıyorsa <code>NULL</code> döndürmek zorundadır. Uygulamada bir protokol, herhangi bir bellek ayırmadan önce <code>count</code>\'u makul bir üst sınırla da sınırlamalıdır.</p>'),
]
