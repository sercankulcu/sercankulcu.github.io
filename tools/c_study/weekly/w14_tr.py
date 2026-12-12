QUESTIONS = [
    dict(kind='mc', week=14, title='strncpy ile Sınırlı Kopyalama',
         q='Bu kodun sorunu nedir?',
         code=r'''char dst[5];
strncpy(dst, "hello world", 5);
printf("%s\n", dst);''',
         options=['dst "hello" tutar ama sonlandırıcısı yoktur; printf sonunu aşıp okur',
                  '<code>dst</code> "hell" ve bir sonlandırıcı tutar; bir karakter ona kurban gider',
                  '<code>strncpy</code> hiç kopyalamaz ve dst burada değişmeden kalır',
                  'Kod derlenmez, çünkü kaynak diziden daha uzundur'],
         ok=0,
         why='A: kaynak en az <code>n</code> bayt uzunluğundaysa <code>strncpy</code> tam <code>n</code> karakter kopyalar ve sonlandırıcı yazmaz. Sonraki <code>%s</code> ya da <code>strlen</code> dizinin sonundan taşar. <code>snprintf(dst, sizeof dst, "%s", src)</code> her zaman sonlandırır.'),

    dict(kind='output', week=14, title='Uzunluk, Çakışma ve strtok',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <string.h>

int main(void)
{
    char buf[16] = "hello";
    printf("%zu %zu\n", strlen(buf), sizeof buf);

    char s[] = "abcdef";
    memmove(s + 2, s, 3);
    printf("%s\n", s);

    printf("%d\n", strcmp("abc", "abc") == 0);

    char t[] = "a,b";
    char *p = strtok(t, ",");
    printf("%s %s\n", p, t);

    const char *lit = "hello";
    char arr[] = "hello";
    arr[0] = 'J';
    printf("%s %s %zu %zu\n", lit, arr, strlen(arr), sizeof arr);
    return 0;
}''',
         answer='<pre>5 16\nababcf\n1\na a\nhello Jello 5 6</pre><p><code>strlen</code> sonlandırıcıdan önceki karakterleri sayar (5), <code>sizeof</code> ise bütün dizidir (16); <code>char arr[] = "hello"</code> için bunlar 5 ve 6\'dır. <code>memmove</code>, "abc"yi sanki bir geçici alan üzerinden geçiriyormuş gibi 2 ile 4 arasındaki konumlara kopyalar ve "ababcf" verir; çakışan bölgelerde <code>memcpy</code> tanımsız olurdu. <code>strcmp</code> eşit dizgiler için 0 döndürür, dolayısıyla karşılaştırma 1\'dir. <code>strtok</code> ilk virgülün üzerine bir sonlandırıcı yazar, bu yüzden <code>t</code>\'nin kendisi artık yalnızca "a" olarak okunur. <code>arr</code>\'i değiştirmek sorun değildir, çünkü o bir kopyadır; <code>lit</code>\'in arkasındaki sabit değişmeden kalır.</p>'),

    dict(kind='mc', title='Koşul İçinde strcmp',
         q='<code>a</code> ve <code>b</code> ikisi de <code>"cat"</code> tutarken bu kod ne yazdırır?',
         code=r'''if (strcmp(a, b)) {
    puts("same");
} else {
    puts("different");
}''',
         options=['"same", çünkü <code>strcmp</code> eşit dizgilerde doğrudur',
                  '"different", çünkü <code>strcmp</code> eşit dizgilerde 0 verir',
                  '"same", çünkü iki işaretçiyi karşılaştırır ve onlar eşittir',
                  'Hiçbir şey; <code>strcmp</code> koşul olarak kullanılamaz'],
         ok=1,
         why='B: <code>strcmp</code>, dizgilerin sırasına göre negatif bir değer, 0 ya da pozitif bir değer döndürür; 0 eşit demektir. Bu yüzden <code>if (strcmp(a, b))</code>, okunduğunun tersine, dizgiler <em>farklı</em> olduğunda doğrudur. Her zaman açıkça karşılaştırın: <code>strcmp(a, b) == 0</code>. <code>strcmp</code> adresleri değil, içerikleri karşılaştırır.'),

    dict(kind='mc', title='Dizgi Sabitine Yazmak',
         q='Bu kodda ne olur?',
         code=r'''char *p = "hello";
p[0] = 'H';''',
         options=['p artık "Hello" gösterir, çünkü sabit değiştirilmiştir',
                  'Tanımsız davranış; dizgi sabiti salt okunur bellektedir',
                  'Derleme hatası, çünkü dizgi sabiti her zaman <code>const</code>\'tur',
                  'İlk yazmada özel bir kopya yapılır, bu yüzden çalışır'],
         ok=1,
         why='B: <code>p</code>, derleyicinin salt okunur bir bölüme yerleştirdiği sabitin kendisinin adresini tutar; bu yüzden yazma tanımsızdır ve genellikle çökmeyle sonuçlanır. C (C23 bile) dizgi sabitlerini <code>const</code> yapmaz, bu yüzden kod derlenir. <code>char a[] = "hello";</code> değiştirilebilir bir kopya oluşturur; işaretçiyi <code>const char *p</code> olarak bildirmek de hatayı derleme hatasına çevirir.'),

    dict(kind='mc', title='int Dizisinde memset',
         q='32 bitlik <code>int</code> ile <code>int a[4]; memset(a, 1, sizeof a);</code> sonrasında <code>a[0]</code> nedir?',
         options=['1, çünkü her eleman 1 değerine ayarlanır',
                  '0x01010101, çünkü her bayt 1 yapılır',
                  '4, çünkü memset doldurduğu elemanları sayar',
                  'Tanımsız, çünkü memset yalnızca char dizisi doldurur'],
         ok=1,
         why='B: <code>memset</code> elemanları değil baytları ayarlar. Her <code>int</code>\'in dört baytının her biri 1 olur; dolayısıyla her eleman 0x01010101\'dir (16843009). <code>memset</code> bu yüzden 0 ve tek baytlık değerler için kullanışlıdır, ama bir <code>int</code> dizisini 1 ile doldurmak için değil; bunun için bir döngü kullanın. <code>memset</code> her nesnenin baytları üzerinde çalışır.'),

    dict(kind='output', title='Yakalanan Kesilme ve Arama',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <string.h>

static size_t my_strlen(const char *s)
{
    size_t n = 0;
    while (s[n] != '\0') {
        n++;
    }
    return n;
}

int main(void)
{
    char small[8];
    const char *word = "score";
    int needed = snprintf(small, sizeof small, "%s-%d", word, 1234);
    printf("%d \"%s\" %zu\n", needed, small, my_strlen(small));
    printf("%d %d\n", strcmp("abc", "abd") < 0, strcmp("b", "a") > 0);
    printf("%s\n", strchr("key=value", '=') + 1);
    printf("%s\n", strstr("the quick fox", "quick"));
    return 0;
}''',
         answer='<pre>10 "score-1" 7\n1 1\nvalue\nquick fox</pre><p><code>snprintf</code>, sonlandırıcı dahil en çok <code>sizeof small</code> bayt yazar; bu yüzden 7 karakter sığar ve dizgi her zaman sonlandırılır. Dönüş değeri yazmış <em>olacağı</em> uzunluktur, 10; kesilme bununla yakalanır: <code>needed &gt;= sizeof small</code>. <code>strcmp</code> ilk farklı karaktere göre sıralar: c, d\'den önce, b de a\'dan sonra gelir. <code>strchr</code>, <code>=</code> karakterine bir işaretçi döndürür, bir sonrası "value"dur; <code>strstr</code> özgün dizginin içine bir işaretçi döndürür, bu yüzden onu yazdırmak dizginin "quick"ten sonraki kısmını gösterir.</p>'),

    dict(kind='output', title='ctype ile Sözcük Saymak',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <ctype.h>
#include <stdbool.h>

int main(void)
{
    char text[] = "  r2 d2 and  c3po ";
    size_t words = 0, digits = 0;
    bool in_word = false;
    for (char *s = text; *s != '\0'; s++) {
        unsigned char c = (unsigned char)*s;
        if (isdigit(c)) {
            digits++;
        }
        if (isspace(c)) {
            in_word = false;
        } else if (!in_word) {
            in_word = true;
            words++;
        }
        *s = (char)toupper(c);
    }
    printf("%zu %zu [%s]\n", words, digits, text);
    return 0;
}''',
         answer='<pre>4 3 [  R2 D2 AND  C3PO ]</pre><p>Bir boşluktan (ya da baştan) sonra boşluk olmayan bir karakter geldiğinde bir sözcük başlar; bu yüzden art arda ve sondaki boşluklar fazladan sözcük oluşturmaz: r2, d2, and, c3po. Rakamlar 2, 2 ve 3\'tür. <code>toupper</code> yalnızca harfleri değiştirir, diğer her şeyi olduğu gibi döndürür; boşluklar ve rakamlar yerinde kalır. <code>unsigned char</code> dönüşümü önemlidir: <code>&lt;ctype.h&gt;</code> fonksiyonları negatif bir <code>char</code> için tanımsızdır; <code>char</code>\'ın işaretli olduğu yerde 127\'nin üstündeki bir bayt negatif olur.</p>'),

    dict(kind='classic', title='On Bir Bayt ve Döngüde strlen',
         q='On karakterlik bir tampon neden 11 elemanla bildirilmelidir? <code>for (size_t i = 0; i &lt; strlen(s); i++)</code> neden bir başarım hatasıdır? Döngüyü yeniden yazın.',
         answer='<p>Bir C dizgisi uzunluk kaydetmez: sonu, diğer her karakter gibi yer kaplayan bir <code>\'\\0\'</code> baytıyla işaretlenir. <code>strlen</code> ondan önceki karakterleri, <code>sizeof</code> bütün diziyi sayar; her tampon uzunluk + 1 bayt gerektirir. Yalnızca uzunluk kadar yer ayırmak yanlış bir cevap değil, bir tampon taşmasıdır: sonlandırıcı dizinin bir ötesine yazılır.</p><p>Aynı nedenle dizginin uzunluğu hiçbir yerde saklanmaz; <code>strlen</code> her çağrıda sonlandırıcıya kadar yürür ve bu, uzunlukla orantılı zaman alır. Döngü koşulunda çağırmak bunu her yinelemede yapar; O(n) olması gereken döngü O(n²) olur. Dizgi döngü içinde değişmiyorsa uzunluğu bir kez hesaplayın:</p><pre>size_t len = strlen(s);\nfor (size_t i = 0; i &lt; len; i++) {\n    /* ... */\n}</pre><p>Ya da doğrudan sonlandırıcıyı sınayın: <code>for (size_t i = 0; s[i] != \'\\0\'; i++)</code>.</p>'),

    dict(kind='classic', title='memcpy mi memmove mu',
         q='<code>memcpy</code> de <code>memmove</code> da n bayt kopyalar. Kütüphanede neden ikisi birden var ve <code>char buf[] = "abcdef";</code> üzerinde <code>memcpy(buf + 1, buf, 5)</code> çağrısında ne ters gider?',
         answer='<p><code>memcpy</code>, kaynak ile hedefin çakışmadığını varsayar. Bu varsayım ona en hızlı hangi sıra ise o sırayla, birkaç baytı birden ya da geriye doğru kopyalama serbestliği verir. <code>memmove</code> böyle bir varsayım yapmaz: yönü denetler ve sonuç, baytlar sanki geçici bir tampondan geçmiş gibi olacak biçimde kopyalar. Çok az daha yavaştır ve her zaman doğrudur.</p><p><code>memcpy(buf + 1, buf, 5)</code> çağrısında bölgeler çakışır, bu yüzden davranış tanımsızdır. Baştan sona basit bir kopyalama <code>buf[1]</code>\'i, üzerine <code>a</code> yazdıktan sonra okur; sonuç <code>"aaaaaa"</code> ya da başka bir şey olabilir, kütüphaneye ve en iyileme düzeyine göre değişir. <code>memmove(buf + 1, buf, 5)</code> istenen <code>"aabcde"</code> sonucunu verir.</p><p>Bölgeler çakışabildiğinde, örneğin aynı dizi içinde elemanları kaydırırken, ve emin olmadığınızda <code>memmove</code> kullanın. İki fonksiyon da sonlandırıcıya bakmaz; ikisi de açık bir bayt sayısı ister ve yalnızca karakterler için değil, her tür dizi için çalışır.</p>'),

    dict(kind='classic', title='Güvenli Dizgi Kopyalama',
         q='<code>src</code>\'yi <code>dst</code>\'ye kopyalayan, <code>dst</code>\'yi her zaman sonlandırılmış bırakan ve kopya kesildiyse <code>false</code> döndüren <code>bool copy_into(char *dst, size_t dst_size, const char *src)</code> fonksiyonunu yazın. <code>strcpy</code> ile <code>strncpy</code>\'nin neden uygun olmadığını açıklayın.',
         answer='<pre>static bool copy_into(char *dst, size_t dst_size, const char *src)\n{\n    int needed = snprintf(dst, dst_size, "%s", src);\n    return needed &gt;= 0 &amp;&amp; (size_t)needed &lt; dst_size;\n}</pre><p><code>snprintf</code>, sonlandırıcı dahil en çok <code>dst_size</code> bayt yazar ve (sıfır olmayan bir boyut için) her zaman sonlandırır. Yazmış <em>olacağı</em> karakter sayısını döndürür; bu yüzden <code>dst_size</code> ya da daha büyük bir değer kaynağın sığmadığı anlamına gelir. Negatif bir değer bir kodlama hatasını bildirir. Çağıranlar, sahip oldukları bir dizi için <code>sizeof buf</code> geçirir.</p><p><code>strcpy</code>\'nin hiçbir sınırı yoktur: uzun bir kaynak tamponu sessizce taşırır. <code>strncpy</code> sınırlı görünür, ama kaynak sınırı doldurduğunda sonlandırıcı yazmaz; bir sonraki <code>strlen</code> ya da <code>%s</code> dizinin sonunu aşar. Ayrıca kısa kopyaları sıfırlarla doldurur. Güvenlik için değil, sabit genişlikli kayıtlar için tasarlanmıştır. Kesilmeyi yok saymak da bir sorundur: yarıda kesilmiş bir dosya adı ya da komut bir güvenlik sorunudur; fonksiyonun bunu bildirmesinin nedeni budur.</p>'),
]
