# Study questions for "Programming with C", week 25 (Turkish edition).
# The first entries are copied unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='output',
        week=25,
        title='Bayraklar ve Öncelik',
        q='Bu program ne yazdırır?',
        code='#include <stdio.h>\n\n#define FLAG_READ  (1u << 0)\n#define FLAG_WRITE (1u << 1)\n#define FLAG_EXEC  (1u << 2)\n\nint main(void)\n{\n    unsigned flags = 0;\n\n    flags |= FLAG_READ | FLAG_EXEC;\n    printf("%u\\n", flags);\n    flags ^= FLAG_READ;\n    flags &= ~FLAG_EXEC;\n    flags |= FLAG_WRITE;\n    printf("%u\\n", flags);\n    printf("%d\\n", (flags & FLAG_WRITE) != 0);\n    printf("%d\\n", (flags & (FLAG_READ | FLAG_WRITE)) == (FLAG_READ | FLAG_WRITE));\n    printf("%u\\n", flags & FLAG_WRITE == 0);\n    return 0;\n}\n',
        answer='<pre>5\n2\n1\n0\n0\n</pre><p>Ayarlama 0101 = 5 verir. READ\'i tersleyince 0100, EXEC\'i temizleyince 0000, WRITE\'ı ayarlayınca 0010 = 2 olur. WRITE ayarlıdır (1). Tüm maskeyle karşılaştırmak "hepsi" sınamasıdır ve READ eksiktir (0). Son satır <code>flags &amp; (FLAG_WRITE == 0)</code>, yani <code>flags &amp; 0</code> olarak ayrışır; bit ayarlı olsa da bu her zaman 0\'dır; karşılaştırma için parantez gerekir.</p>',
    ),

    dict(kind='mc', title='Bit Düzeyinde mi Mantıksal mı VE',
         q='<code>1 &amp; 2</code> ve <code>1 &amp;&amp; 2</code> ifadelerinin değerleri nedir?',
         options=['İkisi de 1\'dir, çünkü iki işlenen de sıfırdan farklıdır',
                  '<code>1 &amp; 2</code> 0\'dır ve <code>1 &amp;&amp; 2</code> 1\'dir',
                  '<code>1 &amp; 2</code> 3\'tür ve <code>1 &amp;&amp; 2</code> 1\'dir',
                  'İkisi de 0\'dır, çünkü 1 ile 2\'nin ortak bir 1 biti yoktur'],
         ok=1,
         why='B: <code>&amp;</code> her bit üzerinde çalışır: 01 VE 10, 00\'dır; sonuç 0 olur. <code>&amp;&amp;</code> her işleneni doğru ya da yanlış olarak ele alır ve 0 ya da 1 üretir; ikisi de sıfırdan farklı olduğu için sonuç 1\'dir. C, VE ile VEYA\'yı karıştırır (1 | 2, 3\'tür). İki işleci karıştırmak hiçbir uyarı vermeden derlenir; bu yüzden sık görülen bir hatadır.'),

    dict(kind='mc', title='32 Bit Kaydırmak',
         q='<code>uint32_t x = 1;</code> C standardı <code>x &lt;&lt; 32</code> hakkında ne der?',
         options=['Sonuç 0\'dır, çünkü bütün bitler değerin dışına kaydırılmıştır',
                  'Sonuç 1\'dir, çünkü kaydırma sayısı tür genişliğine göre mod alınır',
                  'Davranış tanımsızdır, çünkü kaydırma sayısı tür genişliğine eşittir',
                  'Sonuç 64 bitlik 4294967296 değeridir, çünkü tür genişletilir'],
         ok=2,
         why='C: (Yükseltilmiş) türün genişliği kadar ya da daha fazla kaydırmak tanımsız davranıştır. x86\'da donanım kaydırma sayısının yalnızca düşük beş bitini kullanır; bu yüzden çoğu zaman 1 görülür ve B akla yatkın gelir, ama bunun bir garantisi yoktur ve eniyileyici bunun hiç olmadığını varsayabilir. <code>uint32_t</code> 64 bite genişletilmez. Kaydırma sayısını denetleyin.'),

    dict(kind='mc', title='v &amp; (v - 1) Ne Yapar',
         q='<code>unsigned v = 0x58;</code> (ikili 0101 1000) için <code>v &amp; (v - 1)</code> nedir?',
         options=['0x50, yani en düşük 1 biti silinmiş değer',
                  '0x57, yani düşük bitlerinin hepsi 1 yapılmış değer',
                  '0x08, yani tek başına ayrılmış en düşük 1 biti',
                  '0x00, çünkü v ile v - 1\'in hiç ortak biti olmaz'],
         ok=0,
         why='A: v - 1, 0101 0111\'dir: en düşük 1 biti (3. bit) 0 olur, altındaki her bit 1 olur, üstteki bitler aynı kalır. v ile VE işlemi yalnızca üstteki bitleri bırakır: 0101 0000 = 0x50. 0x57 v - 1\'in kendisidir; en düşük biti ayırmak ise <code>v &amp; -v</code> ile yapılır. Kernighan\'ın bit sayma yöntemi bu adımı her 1 biti için bir kez yineler.'),

    dict(kind='mc', title='Paket Başlığı İçin Bit Alanları',
         q='Bir ağ paketinin başlığını doğrudan baytlarından okumak için neden bit alanlı bir yapı kullanılmamalıdır?',
         options=['Bit alanları yalnızca düz <code>int</code> türüyle bildirilebilir',
                  'Bir bit alanını okumak kaydırma ve maskeden çok daha yavaştır',
                  'Alanların sırası ve yerleşimi standartta sabitlenmemiştir',
                  'Bir bit alanı dört bitten geniş bir değeri tutamaz'],
         ok=2,
         why='C: Alanların bir birimin düşük ucundan mı yüksek ucundan mı yerleştirileceği, bir alanın iki birime taşabilip taşamayacağı ve birimin hizalaması standartta gerçeklemeye bırakılmıştır; iki derleyici aynı bildirimi farklı yerleştirebilir. Dış bir biçim açık kaydırma ve maskeler ister. Bit alanları <code>unsigned</code> ile bildirilmelidir (A tersini söyler), hız asıl sorun değildir ve bir alan dört bitten çok daha geniş olabilir.'),

    dict(kind='output', title='Bir Rengi Paketlemek',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdint.h>

int main(void)
{
    uint8_t r = 255, g = 128, b = 64;
    uint32_t rgb = ((uint32_t)r << 16) | ((uint32_t)g << 8) | b;

    printf("%06X\n", (unsigned)rgb);
    printf("%u %u %u\n", (unsigned)((rgb >> 16) & 0xFF),
           (unsigned)((rgb >> 8) & 0xFF), (unsigned)(rgb & 0xFF));
    printf("%X\n", (unsigned)(rgb >> 8));
    rgb &= ~(uint32_t)0xFF00;
    rgb |= (uint32_t)0x11 << 8;
    printf("%06X\n", (unsigned)rgb);
    return 0;
}
''',
         answer='<pre>FF8040\n255 128 64\nFF80\nFF1140\n</pre><p>Her bileşen kendi baytına kaydırılır ve üçü VEYA ile birleştirilir. Açarken alan aşağı kaydırılır ve üstündeki her şey maskeyle atılır. Maske olmadan <code>rgb &gt;&gt; 8</code> yeşilin üstünde kırmızı bitleri de taşır (FF80). Yeşil alanı değiştirmek için önce bitleri ters çevrilmiş bir maskeyle silinir, sonra yeni değer aynı konuma VEYA ile yazılır.</p>'),

    dict(kind='output', title='Bitleri Saymak ve Maskelemek',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static int popcount(unsigned v)
{
    int count = 0;
    while (v != 0) {
        v &= v - 1;          /* clears the lowest set bit */
        count++;
    }
    return count;
}

int main(void)
{
    printf("%d %d %d\n", popcount(0xF0u), popcount(0x8001u),
           popcount(0xFFFFu));
    printf("%X %X\n", (1u << 5) - 1, 0xABCDu & ((1u << 8) - 1));
    unsigned f = 0x6u, m = 0x3u;
    printf("%d %d\n", (f & m) != 0, (f & m) == m);
    return 0;
}
''',
         answer='<pre>4 2 16\n1F CD\n1 0\n</pre><p><code>v &amp;= v - 1</code> her geçişte bir 1 bitini siler; döngü her 1 biti için bir kez döner: 0xF0 için dört, 0x8001 için ise en yüksek biti 15. bit olduğu hâlde yalnızca iki kez. <code>(1u &lt;&lt; n) - 1</code> düşük n bitin maskesidir: beş bit için 0x1F; 0xFF ile VE işlemi düşük baytı, 0xCD\'yi bırakır. 0110 &amp; 0011, 0010\'dır: sıfırdan farklıdır, yani iki bitten "herhangi biri" ayarlıdır; ama maskeye eşit değildir, yani "hepsi" ayarlı değildir.</p>'),

    dict(kind='classic', title='Dört Bit Yardımcısı',
         q='<code>uint32_t</code> üzerinde dört küçük fonksiyon yazın: <code>bit_set</code>, <code>bit_clear</code>, <code>bit_toggle</code> (her biri yeni değeri döndürür) ve <code>bit_test</code> (<code>bool</code> döndürür); her biri bir bit numarası <code>n</code> alsın. <code>n</code> için ne doğru olmalıdır?',
         answer='<pre>uint32_t bit_set(uint32_t x, unsigned n)    { return x |  (UINT32_C(1) &lt;&lt; n); }\nuint32_t bit_clear(uint32_t x, unsigned n)  { return x &amp; ~(UINT32_C(1) &lt;&lt; n); }\nuint32_t bit_toggle(uint32_t x, unsigned n) { return x ^  (UINT32_C(1) &lt;&lt; n); }\nbool     bit_test(uint32_t x, unsigned n)   { return (x &gt;&gt; n) &amp; 1u; }</pre><p>1 ile VEYA biti 1\'e zorlar, ters çevrilmiş maskeyle VE onu 0\'a zorlar, XOR onu tersler; biti aşağı kaydırıp 1 ile maskelemek onu sınar. <code>n</code> 32\'den küçük olmalıdır: genişlik kadar ya da daha fazla kaydırmak tanımsızdır; güvenilmeyen bir sayı geçiren çağıran onu denetlemelidir ya da fonksiyonlar <code>assert(n &lt; 32)</code> kullanabilir. Maske 32 bitlik işaretsiz türde kurulur; düz <code>1 &lt;&lt; n</code> işaretli bir <code>int</code>\'tir ve 31. bitte taşar.</p>'),

    dict(kind='classic', title='Dar Bir Maskeyle Silmek',
         q='<code>#define MASK 0x10u</code> ile <code>uint64_t x = 0xFFFFFFFFFFFFFFFF; x &amp;= ~MASK;</code> işlemi <code>x</code>\'i 0xFFFFFFFFFFFFFFEF yerine 0x00000000FFFFFFEF yapıyor. Nedenini açıklayın ve düzeltin.',
         answer='<p><code>MASK</code> bir <code>unsigned int</code>\'tir, yaygın platformlarda 32 bittir; bu yüzden <code>~MASK</code> 32 bitte hesaplanır: 0xFFFFFFEF. Ancak bundan sonra VE işlemi için <code>uint64_t</code>\'ye dönüştürülür ve dönüşüm üstteki 32 biti sıfırla doldurur. Bu sıfırlarla VE işlemi <code>x</code>\'in üst yarısının tamamını siler.</p><p>Maskeyi ters çevirmeden önce değerin türünde kurun: <code>x &amp;= ~(uint64_t)MASK;</code> ya da maskeyi <code>UINT64_C(0x10)</code> ile tanımlayın. Aynı tuzak değişkenden dar her maskede ortaya çıkar; maskeleri değişkenin türünde yazın.</p>'),

    dict(kind='classic', title='Bitler İçin Neden unsigned',
         q='Aritmetik ve mantıksal sağa kaydırma arasındaki fark nedir ve C <code>-16 &gt;&gt; 2</code> hakkında ne der? Bit işlemlerinin neden işaretsiz türlerde yapılması gerektiğinin üç nedenini verin.',
         answer='<p>Mantıksal sağa kaydırma boşalan yüksek bitleri sıfırla doldurur; aritmetik kaydırma ise oraya işaret bitini kopyalar, böylece negatif bir sayı negatif kalır (-16 &gt;&gt; 2, -4 verir). Negatif işaretli bir değer için C seçimi gerçeklemeye bırakır; <code>-16 &gt;&gt; 2</code> gerçekleme tanımlıdır. Yaygın derleyiciler -4 verir, ama taşınabilir kod buna dayanamaz.</p><p>Üç neden: negatif bir değeri sağa kaydırmak gerçekleme tanımlıdır; negatif bir değeri sola kaydırmak ya da bir 1\'i işaret bitine veya ötesine taşıyan sola kaydırma tanımsızdır; bitlerin çevresindeki aritmetikte işaretli taşma tanımsızdır. İşaretsiz türlerde bunların hiçbiri yoktur; genişlikten küçük her kaydırma ve her başa sarma tümüyle tanımlıdır. Bir değer bir bit dizisi olarak ele alınıyorsa işaretliliğin anlamı yoktur; <code>unsigned</code> ya da <code>uint32_t</code> kullanın.</p>'),
]
