QUESTIONS = [
    dict(kind='mc', week=1, title='Bu Hatayı Hangi Araç Bildirir',
         q='Bir derleme <code>undefined reference to `printff`</code> ile bitiyor. İletide satır ve sütun yok, kaynağın altında da işaret yok. Bu iletiyi araç zincirinin hangi aşaması üretmiştir?',
         options=['Önişlemci, çünkü başlık dosyasını araya yapıştıramadı',
                  'Derleyicinin kendisi, çünkü bilinmeyen bir adı çözümledi',
                  'Bağlayıcı, çünkü çağrılan fonksiyonun tanımı bulunamadı',
                  'Birleştirici (assembler), çünkü komutu kodlayamadı'],
         ok=2,
         why='C: "undefined reference" bağlayıcının kullandığı dildir. Çağrı, dosya derlenirken kabul edildi; fonksiyonun gövdesinin hiçbir yerde olmadığı ancak bağlayıcı bütün nesne dosyalarını ve kütüphaneleri taradığında anlaşıldı. Derleyici hataları ise buna karşılık dosya, satır ve sütun taşır.'),

    dict(kind='mc', week=2, title='gcc -c Ne Üretir',
         q='<code>gcc -c era.c -o era.o</code> komutunu çalıştırıyorsunuz. <code>era.o</code> neyi içerir?',
         options=['Başlıkları yapıştırılmış, yorumları silinmiş önişlenmiş C kaynağı',
                  'Dizgi verisi ve bir çağrı komutu içeren birleştirici (assembly) metni',
                  'Nesne dosyasında makine kodu; kütüphane fonksiyonları çözülmemiş simgelerdir',
                  'printf\'in kütüphaneye zaten bağlandığı bitmiş bir çalıştırılabilir dosya'],
         ok=2,
         why='C: <code>-c</code> birleştirici aşamasından sonra durur. Sonuç, gerçek makine komutları içeren bir nesne dosyasıdır; çağırdığı ama tanımlamadığı fonksiyonlar tanımsız simge olarak görünür (<code>nm</code> çıktısında <code>U</code>). Bunları son aşamada bağlayıcı çözer. <code>-E</code> birinci seçeneği, <code>-S</code> ikincisini verir.'),

    dict(kind='mc', week=3, title='main\'den Başarısızlık Bildirmek',
         q='Bir program girdi dosyasını açamıyor ve <code>stderr</code>\'e bir ileti yazıyor. <code>./prog &amp;&amp; next_step</code> çalıştıran bir kabuk betiğinin doğru davranması için <code>main</code> ne yapmalı?',
         options=['0 döndürmeli, çünkü ileti kullanıcıya neyin ters gittiğini zaten söyledi',
                  '<code>EXIT_FAILURE</code> döndürmeli; kabuğun sınayabileceği sıfırdan farklı bir durum',
                  '<code>EXIT_SUCCESS</code> döndürmeli, çünkü program kendi başına sonuna kadar çalıştı',
                  '<code>void main(void)</code> bildirmeli, böylece hiçbir durum bildirilmez'],
         ok=1,
         why='B: <code>main</code>\'den dönen değer çıkış durumudur; <code>&amp;&amp;</code>, <code>||</code> ve <code>$?</code> buna göre dallanır. Sıfır başarı, diğer her değer başarısızlık demektir. Hep 0 döndüren bir program çevresindeki bütün betikleri bozar. <code>void main()</code> standart C değildir.'),

    dict(kind='mc', week=4, title='INT_MAX\'in İşaretli Taşması',
         q='32 bitlik ikiye tümleyen <code>int</code> kullanan bir makinede, C standardı <code>INT_MAX + 1</code> ifadesinin çalışma zamanında hesaplanması hakkında ne der?',
         options=['Sonuç, bit örüntüsünün gösterdiği gibi <code>INT_MIN</code>\'e sarar',
                  'Sonuç <code>INT_MAX</code>\'te doyar ve başka bir şey değişmez',
                  'Sonuç gerçekleşime bağlıdır ve derleyici bunu belgelemek zorundadır',
                  'Davranış tanımsızdır; eniyileyici bunun hiç olmadığını varsayabilir'],
         ok=3,
         why='D: işaretli taşma tanımsız davranıştır, sarma değil. Yalnızca işaretsiz aritmetiğin saracağı tanımlıdır. Derleyici işaretli taşmanın hiç olmadığını varsayabildiği için ona dayanan bir sınır denetimini silebilir ve program <code>-O0</code> ile <code>-O2</code>\'de farklı davranabilir.'),

    dict(kind='mc', week=5, title='Hiç Bitmeyen Geri Sayım',
         q='Bu döngünün nesi yanlış?',
         code=r'''size_t n = 3;
for (size_t i = n - 1; i >= 0; i--) {
    printf("%zu ", i);
}''',
         options=['Yanlış bir şey yok; 2 1 0 yazar ve düzgünce durur',
                  'Derlenmez, çünkü size_t türü eksiltme işlecini kabul etmez',
                  '3 2 1 yazar, çünkü başlangıç değeri burada bir eksik verilmiştir',
                  'İşaretsizde <code>i &gt;= 0</code> hep doğrudur, döngü hiç bitmez'],
         ok=3,
         why='D: <code>size_t</code> işaretsizdir, yani her değer en az 0\'dır. <code>i</code> 0 iken <code>i--</code> en büyük <code>size_t</code> değerine sarar ve döngü sürer. Yukarı doğru sayın, işaretli bir tür kullanın ya da koşulu yeniden kurun; örneğin <code>for (size_t i = n; i-- &gt; 0; )</code>.'),

    dict(kind='mc', week=6, title='Yanlış Öncelikli Maske Sınaması',
         q='Bu parça ne yazdırır ve neden?',
         code=r'''int flags = 0x08;
int mask  = 0x04;
if (flags & mask == 0) {
    puts("clear");
} else {
    puts("set");
}''',
         options=['clear, çünkü <code>flags</code>\'in 2 numaralı biti kurulu değil',
                  'set, çünkü <code>flags &amp; (mask == 0)</code> diye çözümlenir ve bu 0\'dır',
                  'Derlenmez, çünkü <code>&amp;</code> ile <code>==</code> birleştirilemez',
                  'Davranış tanımsızdır, çünkü işlenenler parantez içine alınmamıştır'],
         ok=1,
         why='B: bit düzeyindeki işleçler <code>==</code>\'den daha gevşek bağlanır. Yani önce <code>mask == 0</code> hesaplanıp 0 verir, sonra <code>flags &amp; 0</code> 0 olur, bu da yanlıştır ve else dalı "set" yazar. Amaçlanan sınama için parantez gerekir: <code>(flags &amp; mask) == 0</code>. Kod geçerlidir; yalnızca <code>-Wparentheses</code> uyarır.'),

    dict(kind='mc', week=7, title='Tür Dönüşümü Nereye Konur',
         q='<code>int total = 7, count = 2;</code> iken hangi ifade 3.5 değerini verir?',
         options=['<code>(double)(total / count)</code>',
                  '<code>(double)total / count</code>',
                  '<code>(total / count) + 0.0</code>',
                  '<code>(int)(total / count) * 1.0</code>'],
         ok=1,
         why='B: tür dönüşümü önce <code>total</code>\'a uygulanır; böylece bölme double bölü int olur ve kayan noktayla yapılır. Diğer üçünde <code>total / count</code> 3.5\'i zaten 3\'e kırpmış bir tam sayı bölmesidir, sonradan genişletmek yalnızca 3.0 verir.'),

    dict(kind='mc', week=8, title='Hatalı Girdide scanf\'i Yeniden Denemek',
         q='Kullanıcı <code>abc</code> yazıp Enter\'a basıyor. Bu döngü ne yapar?',
         code=r'''int n;
while (scanf("%d", &n) != 1) {
    puts("again");
}''',
         options=['"again" yazar, sonra yeni bir girdi satırını bekler',
                  '"again" yazıp durur, çünkü <code>abc</code> girdi tamponunda kalır',
                  'Harfleri atlar, 1 döndürür ve <code>n</code>\'yi çöp değerle bırakır',
                  'Hiçbir şey yazmaz, çünkü <code>scanf</code> bir sayı gelene dek bekler'],
         ok=1,
         why='B: <code>%d</code>, sayının parçası olamayacak ilk karakterde durur ve onu okunmamış bırakır. <code>scanf</code> 0 döndürür, döngü yeniden dener, aynı <code>abc</code>\'ye rastlar ve tam hızla yine başarısız olur. Çözüm, yeniden denemeden önce satırın kalanını atmaktır (örneğin bir <code>getchar</code> döngüsüyle).'),

    dict(kind='mc', week=9, title='Else Hangi If\'e Ait',
         q='Bu program parçası ne yazdırır?',
         code=r'''int a = 1, b = 0;
if (a > 0)
    if (b > 0)
        puts("both");
else
    puts("else");''',
         options=['Hiçbir şey, çünkü dış koşul doğrudur ve else ona aittir',
                  'both, çünkü iç koşul her şeyden önce sınanıp doğru bulunur',
                  'else, çünkü en yakın <code>if</code>\'e bağlanır; o da <code>b</code>\'yi sınar',
                  'Hiçbir şey; kod reddedilir, çünkü else yanlış girintilenmiştir'],
         ok=2,
         why='C: <code>else</code>, girinti ne düşündürürse düşündürsün eşleşmemiş en yakın <code>if</code>\'e bağlanır. Burada bu <code>if (b &gt; 0)</code>\'dır, o da yanlıştır; dolayısıyla "else" yazılır. İç <code>if</code>\'in çevresine küme parantezi koymak belirsizliği giderir.'),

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

    dict(kind='output', week=6, title='Bölme, Artırma, Kısa Devre',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static int trace(char c, int value)
{
    putchar(c);
    return value;
}

int main(void)
{
    printf("%d %d %d %d\n", 7 / 2, -7 / 2, 7 % 2, -7 % 2);
    printf("%d %d\n", 2 + 3 * 4, 10 - 4 - 3);
    printf("%g\n", 7 / 2 * 2.0);
    int i = 5;
    int a = i++;
    int b = ++i;
    printf("%d %d %d\n", a, b, i);
    if (trace('A', 0) && trace('B', 1)) {
        putchar('X');
    }
    if (trace('C', 1) || trace('D', 1)) {
        putchar('Y');
    }
    putchar('\n');
    return 0;
}''',
         answer='<pre>3 -3 1 -1\n14 3\n6\n5 7 7\nACY</pre><p>Tam sayı bölmesi sıfıra doğru kırpar ve kalan bölünenin işaretini alır; bu yüzden <code>-7 / 2</code> -3, <code>-7 % 2</code> -1 olur. <code>7 / 2 * 2.0</code>, <code>(7 / 2) * 2.0</code> = 3 * 2.0 = 6 demektir. Sonek artırma eski değeri verir (a = 5), önek artırma yeni değeri (b = 7). İlk <code>if</code> A\'yı yazar ve B\'yi atlar, çünkü <code>&amp;&amp;</code> 0\'da kısa devre yapar; ikincisi C\'yi yazar ve D\'yi atlar, çünkü <code>||</code> 1\'de durur, ardından Y yazılır.</p>'),

    dict(kind='output', week=7, title='Şaşırtan Dönüşümler',
         q='Bu program ne yazdırır? (Derleyici işaretli/işaretsiz karşılaştırma için uyarabilir; çıktı yine de tamamen tanımlıdır.)',
         code=r'''#include <stdio.h>

int main(void)
{
    int a = -1;
    unsigned b = 1;
    printf("%d\n", a < b);
    printf("%d\n", a < (int)b);

    char x = 100, y = 100;
    int sum = x + y;
    printf("%d\n", sum);

    printf("%d %d\n", (int)3.99, (int)-3.99);

    int total = 7, count = 2;
    printf("%.1f %.1f\n", (double)total / count, (double)(total / count));

    size_t n = 0;
    printf("%d\n", n - 1 > 5);
    return 0;
}''',
         answer='<pre>0\n1\n200\n3 -3\n3.5 3.0\n1</pre><p><code>a &lt; b</code> içinde <code>int</code> olan -1 işaretsize çevrilir ve çok büyük bir değer olur, bu yüzden sonuç 0\'dır; <code>b</code>\'yi <code>int</code>\'e dönüştürmek karşılaştırmayı işaretli yapar ve 1 verir. İki <code>char</code> değeri <code>int</code>\'e yükseltilir, dolayısıyla toplam 200\'dür. Bir <code>double</code> değeri <code>int</code>\'e dönüştürmek sıfıra doğru kırpar. <code>(double)total / count</code> 3.5 verir, ama <code>(double)(total / count)</code> zaten kırpılmış 3\'ü genişletir. Son olarak <code>n - 1</code> en büyük <code>size_t</code> değerine sarar ve bu 5\'ten büyüktür.</p>'),

    dict(kind='output', week=8, title='printf Genişliği ve Duyarlığı',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("[%5d][%-5d][%05d][%+d]\n", 42, 42, 42, 42);
    printf("[%8.3f][%.2f][%.3s][%*d]\n", 3.14159, 3.14159, "abcdef", 6, 42);
    printf("%x %X %o %c %%\n", 255, 255, 8, 65);
    return 0;
}''',
         answer='<pre>[   42][42   ][00042][+42]\n[   3.142][3.14][abc][    42]\nff FF 10 A %</pre><p>Genişlik, alanı en az o boyuta tamamlar; <code>-</code> sola yaslar, <code>0</code> sıfırla doldurur, <code>+</code> işareti zorla yazar. <code>%f</code> üzerindeki duyarlık noktadan sonraki basamak sayısıdır (değer yuvarlanır), <code>%s</code> üzerinde ise en çok kaç karakter yazılacağıdır. <code>%*d</code> genişliği bağımsız değişken listesinden alır (6). 255 onaltılıda ff, 8 sekizlide 10, 65 ise \'A\' karakteridir; <code>%%</code> tek bir yüzde işareti yazar.</p>'),

    dict(kind='output', week=9, title='Break\'siz Switch',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static void classify(char grade)
{
    switch (grade) {
    case 'A':
        puts("excellent");
    case 'B':
        puts("good");
        break;
    case 'C':
    case 'D':
        puts("pass");
        break;
    default:
        puts("other");
    }
}

int main(void)
{
    classify('A');
    classify('D');
    classify('B');
    classify('x');
    return 0;
}''',
         answer='<pre>excellent\ngood\npass\ngood\nother</pre><p>Bir <code>case</code> etiketi yalnızca bir atlama hedefidir. <code>classify(\'A\')</code>, <code>case \'A\'</code>\'dan girer, "excellent" yazar, <code>break</code> olmadığı için <code>case \'B\'</code>\'ye düşer ve <code>break</code>\'ten önce "good" yazar. <code>\'D\'</code>, gruplanmış etiketlerle işlemini <code>\'C\'</code> ile paylaşır, <code>\'B\'</code> yalnızca "good" yazar, geri kalan her şey <code>default</code>\'a ulaşır.</p>'),

    dict(kind='output', week=10, title='Break ve Continue ile İç İçe Döngüler',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    for (int i = 0; i < 4; i++) {
        if (i == 1) {
            continue;
        }
        for (int j = 0; j < 3; j++) {
            if (j == i) {
                break;
            }
            printf("%d%d ", i, j);
        }
    }
    putchar('\n');

    int k = 0;
    while (k < 6) {
        k++;
        if (k % 2 == 0) {
            continue;
        }
        printf("%d ", k);
    }
    putchar('\n');

    size_t n = 0;
    int runs = 0;
    for (size_t i = 0; i + 1 < n; i++) {
        runs++;
    }
    printf("runs = %d\n", runs);

    int m = 0;
    do {
        m += 3;
    } while (m < 0);
    printf("m = %d\n", m);
    return 0;
}''',
         answer='<pre>20 21 30 31 32 \n1 3 5 \nruns = 0\nm = 3</pre><p>İç içe döngüde <code>i == 0</code> iç döngüden hemen çıkar (j 0\'dır), <code>i == 1</code> <code>continue</code> ile atlanır, <code>i == 2</code> ve <code>i == 3</code> ise j\'yi 0\'dan <code>j == i</code> olmadan hemen öncesine kadar yazar. <code>while</code> döngüsünde artırma <code>continue</code>\'dan önce geldiği için yalnızca tek değerler yazılır. <code>n == 0</code> iken <code>i + 1 &lt; n</code> sınaması hemen yanlış olur; yani yarı açık biçem boş durumu kendiliğinden karşılar, oysa <code>i &lt; n - 1</code> sarardı. <code>do-while</code> gövdesi, koşulu baştan yanlış olsa bile bir kez çalışır.</p>'),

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

    dict(kind='classic', week=10, title='Döngü Değişmezleri ve Bir Eksik/Fazla Hatası',
         q='Döngü değişmezinin ne olduğunu belirtin. Bir "en büyüğü bul" döngüsünün neden <code>maximum = values[0]</code> ve <code>i = 1</code> ile başladığını, bu kodun neden boş bir dizi için yanlış olduğunu bir değişmezle açıklayın. Ardından yarı açık <code>[0, n)</code> aralığının sayaçlı bir döngüyü yazmanın tercih edilen yolu olmasının nedenini açıklayın.',
         answer='<p>Değişmez, döngü başlamadan önce doğru olan, her yinelemeden sonra doğru kalan ve dolayısıyla döngü bittiğinde de doğru olan bir ifadedir. En büyük değer döngüsünde bu şudur: <em>maximum, values[0..i-1] içindeki en büyük değerdir</em>. <code>maximum</code>\'u <code>values[0]</code> ile başlatmak, ilk yinelemeden önce tek elemanlı aralık için ifadeyi doğru kılar; döngünün 1 numaralı dizinden başlamasının nedeni budur. Gövde ifadeyi doğru tutar ve döngü <code>i == n</code> ile bittiğinde değişmez <code>maximum</code>\'un bütün dizinin en büyüğü olduğunu söyler. Değişmez uç durumu da ortaya çıkarır: <code>values[0]</code>\'ın var olduğunu varsayar, bu yüzden <code>n == 0</code> iken kod var olmayan bir elemanı okur ve döngüden önce bir koruma gerekir.</p><p><code>for (size_t i = 0; i &lt; n; i++)</code> biçiminde yineleme sayısı <code>n</code> olarak göze çarpar, boş aralık için özel bir duruma gerek kalmaz (sınama hemen yanlış olur) ve bitişik <code>[0, k)</code> ile <code>[k, n)</code> aralıkları boşluksuz ve çakışmasız birleşir. Kapalı biçim <code>i &lt;= n - 1</code> aritmetik gerektirir ve işaretsiz türde <code>n == 0</code> iken <code>n - 1</code> çok büyük bir değere sarar. Bir döngü bir eksik ya da fazla çalışıyorsa ilk elemanı, son elemanı ve sıfır elemanlı durumu denetleyin.</p>'),

    dict(kind='classic', week=11, title='Değerle Geçirme ve Swap',
         q='Bir öğrenci iki parametresini geçici bir değişkenle değiştiren <code>void swap(int a, int b)</code> yazıyor ve <code>swap(x, y)</code> çağırıyor. Uyarısız derleniyor, ama <code>x</code> ile <code>y</code> değişmiyor. Nedenini, fonksiyonun bunun yerine neyi alması gerektiğini ve başarısız olabilen bir fonksiyonun bunu nasıl bildirmesi gerektiğini açıklayın.',
         answer='<p>C her bağımsız değişkeni değerle geçirir: <code>a</code> ve <code>b</code> parametreleri, <code>x</code> ile <code>y</code>\'nin kopyalarıyla ilklenen ayrı değişkenlerdir. Fonksiyon kopyaları değiş tokuş eder, sonra yığın çerçevesi atılır; çağıranın değişkenlerine hiç dokunulmaz. Bu bir kusur değil, bir güvencedir: bir fonksiyon kendisine verilen değişkenleri sessizce değiştiremez.</p><p>Çağıranın değişkenlerini değiştirmek için fonksiyonun onların adreslerini alması gerekir: <code>void swap(int *a, int *b)</code>, <code>swap(&amp;x, &amp;y)</code> olarak çağrılır ve gövdede <code>*a</code> ile <code>*b</code> kullanılır. Adresler yine kopyalanır, ama iki kopya da aynı nesnelere başvurur. <code>scanf</code>\'in <code>&amp;</code> istemesinin nedeni de budur.</p><p>C\'de istisna yoktur; bu yüzden başarısız olabilen bir fonksiyon bunu sonucuyla bildirir: geçerli aralığın dışında bir değer döndürür (örneğin "bulunamadı" için <code>n</code>), ya da <code>bool</code> gibi bir durum döndürüp asıl sonucu bir işaretçi aracılığıyla yazar, ya da işaretçi sonuçlarda <code>NULL</code> döndürür. Çağıran bunu denetlemelidir.</p>'),

    dict(kind='classic', week=12, title='Aralık Dışı Dizi Erişimi',
         q='Bir program beş elemanlı bir dizide <code>values[10]</code>\'a yazdığında C ne yapar? Programın çökmemesi neden daha kötüdür ve böyle bir hatayı nasıl bulabilirsiniz?',
         answer='<p>Dizini hiçbir şey denetlemez. <code>values[i]</code>, <code>values + i * sizeof(element)</code> adresindeki nesne olarak tanımlanır; program o adreste ne varsa onu okur ya da yazar ve davranış tanımsızdır. Bellek düzenine bağlı olarak dolgu baytlarına (görünür etki yok), başka bir yerel değişkene (o değişken bir nedeni olmadan değişir), kayıtlı dönüş adresine (hatadan çok uzakta bir çökme) ya da eşlenmemiş bir sayfaya (hemen bir bölütleme hatası) denk gelebilir.</p><p>Sessiz durumlar tehlikeli olanlardır. Hep çöken bir hata aynı gün düzeltilir; komşu bir değişkeni sessizce bozan hata yıllarca saklanıp masum bir yerde ortaya çıkabilir. Birçok güvenlik açığının ardındaki kusur sınıfı da budur.</p><p>Araçları kullanın: <code>-Wall -Wextra -g -fsanitize=address</code> ile derleyin; AddressSanitizer tam satırı, diziyi ve erişimin kaymasını bildirir. Kodun kendisinde uzunluğu dizinin yanında tutun, yarı açık <code>[0, n)</code> aralığında <code>size_t</code> dizinler kullanın ve dışarıdan gelen bir dizini kullanmadan önce denetleyin.</p>'),

    dict(kind='classic', week=13, title='Dizi Çürümesi ve sizeof',
         q='<code>int values[]</code> parametreli bir fonksiyonun içinde <code>sizeof values</code> 8 bildirir (20 değil), yine de fonksiyon çağıranın dizisini değiştirebilir. Her iki olguyu dizi çürümesiyle açıklayın ve uzunluğun neden ayrıca geçirilmesi gerektiğini söyleyin.',
         answer='<p>Çoğu ifadede bir dizi adı, ilk elemanına bir işaretçiye çürür ve <code>values[i]</code>, <code>*(values + i)</code> olarak tanımlanır. Çürüme, <code>sizeof</code> ya da <code>&amp;</code> işlecinin işleni olduğunda gerçekleşmez; bu yüzden dizinin bildirildiği yerde <code>sizeof values</code> tam boyuttur (beş <code>int</code> için 20). C\'de dizi parametresi yoktur: <code>int values[]</code> diye yazılan bir parametre derleyici tarafından <code>int *values</code> biçimine çevrilir; dolayısıyla fonksiyon içinde <code>sizeof values</code> bir işaretçinin boyutudur, tipik olarak 8.</p><p>Fonksiyon çağıranın verisini değiştirebilir, çünkü kopyalanan şey işaretçidir: işaretçi hâlâ çağıranın belleğini gösterir, bu yüzden onun üzerinden yazmak asıl veriyi değiştirir. Değerle geçirme hiç bozulmadı; işaretçinin kendisi sadakatle kopyalandı.</p><p>Fonksiyon yalnızca bir adres aldığı için yanında uzunluk gelmez; bu yüzden uzunluk ayrı bir parametre olarak, tipik olarak bir <code>size_t n</code> ile geçirilmelidir.</p>'),
]
