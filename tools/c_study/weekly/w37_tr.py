# -*- coding: utf-8 -*-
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

CODE_CUT = r'''#include <stdio.h>
#include <string.h>

static size_t safe_cut(const char *s, size_t max)
{
    size_t len = strlen(s);
    if (len <= max) return len;
    size_t cut = max;
    while (cut > 0 && ((unsigned char)s[cut] & 0xC0) == 0x80)
        cut--;
    return cut;
}

int main(void)
{
    const char *s = "t\xC3\xBC" "rk\xC3\xA7" "e";
    printf("bytes %zu\n", strlen(s));
    size_t limits[] = { 1, 2, 3, 6, 7 };
    for (int i = 0; i < 5; i++)
        printf("%zu -> %zu\n", limits[i], safe_cut(s, limits[i]));
    return 0;
}
'''

CODE_LE = r'''#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>

static void store_le32(uint8_t *out, uint32_t v)
{
    for (int i = 0; i < 4; i++)
        out[i] = (uint8_t)(v >> (8 * i));
}

static uint32_t load_be32(const uint8_t *in)
{
    return ((uint32_t)in[0] << 24) | ((uint32_t)in[1] << 16)
         | ((uint32_t)in[2] << 8) | (uint32_t)in[3];
}

int main(void)
{
    uint8_t b[4];
    store_le32(b, 0x12345678u);
    for (int i = 0; i < 4; i++) printf("%02X ", (unsigned)b[i]);
    printf("\n%08" PRIX32 "\n", load_be32(b));
    return 0;
}
'''

QUESTIONS = [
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
    dict(kind='mc', week=37, title='int64_t Yazdırmak',
         q='Hangi çağrı, <code>int64_t</code> türündeki <code>v</code> değerini her platformda doğru yazdırır?',
         options=['<code>printf("%ld\\n", v);</code>',
                  '<code>printf("%" PRId64 "\\n", v);</code>',
                  '<code>printf("%d\\n", (int)v);</code>',
                  '<code>printf("%zu\\n", v);</code>'],
         ok=1,
         why='B: <code>&lt;inttypes.h&gt;</code>\'taki <code>PRId64</code>, bu platform için doğru dönüşüme, <code>"ld"</code> ya da <code>"lld"</code>\'ye açılır; yan yana duran dizgi sabitleri derleme sırasında birleşir. A yalnızca <code>int64_t</code>\'nin <code>long</code> olduğu yerde doğrudur; 64 bitlik Windows\'ta bu doğru değildir. C üst bitleri atar. D, <code>size_t</code> için olan dönüşümü kullanır; bu, bazı sistemlerde başka genişlikte işaretsiz bir türdür.'),
    dict(kind='mc', week=37, title='UTF-8 İçinde Eğik Çizgi Aramak',
         q='Bir dosya yolu UTF-8 olarak saklanıyor ve ş, ğ gibi Türkçe harfler içeriyor. <code>strchr(path, \'/\')</code> neden yine yalnızca eğik çizgileri bulur?',
         options=['C kütüphanesi iki karakteri karşılaştırmadan önce UTF-8 metni her zaman kendi içinde çözer',
                  'Türkçe harfler, ASCII harfleri gibi UTF-8\'de tek bir bayt yer kaplar',
                  'Çok baytlı bir UTF-8 dizisinin her baytı 0x80 ya da büyüktür, hiçbiri 0x2F olamaz',
                  'C11\'de <code>char</code> 32 bit olduğu için <code>strchr</code> bütün kod noktalarını karşılaştırır'],
         ok=2,
         why='C: UTF-8\'de çok baytlı bir karakterin öncü baytının da devam baytlarının da en üst biti 1\'dir; bu yüzden ş ya da ğ harfinin hiçbir baytı bir ASCII karakteriyle karışmaz. UTF-8 metin üzerinde bayt düzeyinde arama, bölme ve karşılaştırma bu sayede çalışmayı sürdürür. <code>strchr</code> kodlamalardan habersizdir, Türkçe harfler iki bayt tutar ve <code>char</code> tanım gereği bir bayttır.'),
    dict(kind='mc', week=37, title='Tampondan Tam Sayı Okumak',
         q='Bir ayrıştırıcı, bir <code>uint8_t</code> tamponunun 1. konumundan başlayan 32 bitlik bir tam sayıyı ana makinenin bayt sırasıyla okumalıdır. Hangi kod her mimaride doğrudur?',
         options=['<code>uint32_t v = *(uint32_t *)(buf + 1);</code>',
                  '<code>uint32_t v = (uint32_t)buf[1];</code>',
                  '<code>uint32_t v = *(uint32_t *)buf + 1;</code>',
                  '<code>uint32_t v; memcpy(&amp;v, buf + 1, sizeof v);</code>'],
         ok=3,
         why='D: <code>memcpy</code> her adreste çalışır ve bayt düzeyinde bir erişimdir; bu yüzden ne hizalama ne de katı takma ad sorunu vardır. Donanımın hizasız yüklemeye izin verdiği yerde tek bir komuta derlenir. A, hizasız bir <code>uint32_t</code> işaretçisi üzerinden okur; bu bazı mimarilerde çöker ve her yerde takma ad kuralını çiğner. B yalnızca bir bayt okur. C, 0. konumdan okuyup değere 1 ekler.'),
    dict(kind='output', week=37, title='UTF-8\'i Güvenle Kesmek',
         q='Bu program ne yazdırır? Dizgi, UTF-8 ile yazılmış "türkçe" sözcüğüdür; ü <code>C3 BC</code>, ç ise <code>C3 A7</code> baytlarıdır. (Sabit, <code>\\xA7</code> kaçışı <code>e</code> harfini yutmasın diye bölünmüştür.)',
         code=CODE_CUT,
         answer='<pre>bytes 8\n1 -&gt; 1\n2 -&gt; 1\n3 -&gt; 3\n6 -&gt; 5\n7 -&gt; 7</pre><p>Altı harf sekiz bayt tutar: <code>t C3 BC r k C3 A7 e</code>. <code>safe_cut</code>, kesme noktasından hemen sonraki bayta bakar; bu bayt bir devam baytı (<code>10xxxxxx</code>) olduğu sürece kesme noktasını geri çeker. 2 sınırı <code>C3</code> ile <code>BC</code> arasında biterdi, bu yüzden yalnızca <code>t</code> kalır; 6 sınırı ç harfini bölerdi, bu yüzden kesme 5\'e geri çekilir. 1, 3 ve 7 sınırları zaten bir karakter sınırında biter.</p>'),
    dict(kind='output', week=37, title='Little-Endian Baytlar, Big-Endian Okuma',
         q='Bu program ne yazdırır?',
         code=CODE_LE,
         answer='<pre>78 56 34 12 \n78563412</pre><p><code>store_le32</code>, değer üzerinde kaydırmayla çalıştığı için ana makinenin bayt sırası ne olursa olsun en az anlamlı baytı önce yazar. Aynı baytları big-endian olarak okumak ilk baytı en anlamlı bayt sayar; bu yüzden değer, baytları ters dönmüş olarak geri gelir: <code>0x78563412</code>. Bir biçimin yazıcısı ile okuyucusu bayt sırasında anlaşamadığında olan tam olarak budur.</p>'),
    dict(kind='classic', week=37, title='Ham Yapı Neden Dosya Biçimi Değildir',
         q='Bir program kayıtlarını aşağıdaki satırla kaydediyor ve aynı biçimde <code>fread</code> ile geri okuyor. Geliştiricinin makinesinde çalışıyor. Dosyaya tam olarak ne yazılır, bu dosyayı makineler arasında alışverişe neden uygunsuz kılar? Kayıt nasıl yazılmalıdır?',
         code=r'''fwrite(&rec, sizeof rec, 1, f);''',
         answer='<p>Çağrı yapının bellekteki görüntüsünü yazar; bu yüzden dosyada biçime değil, bu derlemeye ait üç şey bulunur: bu derleyicinin alanlar arasına koyduğu dolgu (ve içeriği), bu makinenin bayt sırası ve bu platformdaki tür boyutları (<code>long</code> Windows\'ta 4, Linux\'ta 8 bayttır). Bunlardan birinde farklı olan bir makine yanlış değerler okur. Daha kötüsü, boyutları aynı ama bayt sırası ters olan bir makine dosyayı hiçbir hata vermeden okur ve yanlış sayılar elde eder.</p><p>Çözüm, açıkça tanımlanmış bir aktarım biçimidir: sabit konumlarda sabit genişlikli alanlar, her biri <code>store_be32</code> gibi kaydırmaya dayalı fonksiyonlarla bir bayt tamponuna kodlanır; başa bir sihirli sayı ve bir sürüm konur. Okuyucu alanları tek tek çözer ve sihirli sayı ile sürümü denetler. Böylece kayıt her makinede aynı baytlardan oluşur.</p>'),
    dict(kind='classic', week=37, title='Sihirli Sayı ve Sürüm',
         q='İyi tasarlanmış bir ikili biçim neden bir sihirli sayı ve bir sürüm alanıyla başlar? Okuyucu bunlarla ne yapmalıdır?',
         answer='<p>Sihirli sayı, <code>"CREC"</code> gibi birkaç sabit bayttır ve biçimi tanımlar. Yanlış bir dosya, yarım kalmış bir indirme ya da bir metin dosyası verilen okuyucu yanlış sihirli sayıyı görür ve dosyayı reddeder; rastgele baytları kayıt olarak yorumlamaz.</p><p>Sürüm alanı, biçimin değişebilmesini sağlar. Daha yeni bir yazıcı bir alan eklediğinde ya da yerini değiştirdiğinde, eski bir okuyucu tanımadığı bir sürüm görür ve veriyi açık bir iletiyle reddeder; veriyi eski düzenle çözüp sessizce yanlış değerler üretmez. Akla yatkın görünen yanlış bir değer, bir hatadan çok daha kötüdür.</p><p>İki alan da ancak <em>denetlenirse</em> işe yarar: okuyucu, başka hiçbir şeyi çözmeden önce sihirli sayıyı <code>memcmp</code> ile karşılaştırır ve sürümü sınar.</p>'),
    dict(kind='classic', week=37, title='Big-Endian 16 Bitlik Erişim Fonksiyonları Yazmak',
         q='<code>void store_be16(uint8_t *out, uint16_t v)</code> ve <code>uint16_t load_be16(const uint8_t *in)</code> fonksiyonlarını yazın. Bu fonksiyonların ana makinenin bayt sırasını neden sınaması gerekmediğini açıklayın.',
         answer='<pre>void store_be16(uint8_t *out, uint16_t v)\n{\n    out[0] = (uint8_t)(v &gt;&gt; 8);\n    out[1] = (uint8_t)v;\n}\n\nuint16_t load_be16(const uint8_t *in)\n{\n    return (uint16_t)(((uint16_t)in[0] &lt;&lt; 8) | in[1]);\n}</pre><p>Kaydırma ve maskeleme, <code>v</code>\'nin bellekte nasıl saklandığı üzerinde değil, sayısal değeri üzerinde çalışır. <code>v &gt;&gt; 8</code> her makinede sayının üst baytıdır; bu yüzden onu önce yazmak her zaman big-endian çıktı üretir. Okuyan fonksiyon da değeri aynı yolla yeniden kurar. <code>v</code>\'nin baytlarını <code>memcpy</code> ile kopyalayan bir sürüm ise ana makinenin bayt sırasını ortaya çıkarır ve <code>htons</code> gibi bir dönüşüme ihtiyaç duyar.</p>'),
]
