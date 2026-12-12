# Programming with C, week 18 study questions (Turkish).
# The first 1 come unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='output',
        week=18,
        title='Aşağı ve Yukarı Çerçeveler',
        q='Bu program ne yazdırır?',
        code='#include <stdio.h>\n\nstatic void f(int n)\n{\n    if (n == 0) {\n        printf("base ");\n        return;\n    }\n    printf("%d ", n);\n    f(n - 1);\n    printf("%d ", n);\n}\n\nint main(void)\n{\n    f(3);\n    putchar(\'\\n\');\n    return 0;\n}\n',
        answer='<pre>3 2 1 base 1 2 3 \n</pre><p>İlk <code>printf</code> inerken çalışır; bu yüzden taban durumundan önce 3, 2, 1 yazdırır. Askıya alınmış her çerçeve kendi <code>n</code> değerini hâlâ tutar; yığın geri açılırken ikinci <code>printf</code> ters sırada çalışır ve 1, 2, 3 çıkar.</p>',
    ),

    dict(kind='mc', title='Eşitlikle Yazılmış Taban Durum',
         q='Bu fonksiyon <code>fact(0)</code> olarak çağrıldığında ne olur?',
         code=r'''long fact(int n)
{
    if (n == 1) {
        return 1;
    }
    return n * fact(n - 1);
}''',
         options=['-1, -2, ... diye yığın taşana kadar kendini çağırmayı sürdürür',
                  '1 döndürür, çünkü boş çarpım 1 olarak tanımlanmıştır',
                  '0 döndürür, çünkü ilk çarpma n = 0 ile yapılmaktadır',
                  'Derlenmez, çünkü n burada sıfır ya da negatif olabilir'],
         ok=0,
         why='A: Taban durum yalnızca tam olarak 1 değerinde durur. 0\'dan başlayınca her çağrı bu değerden biraz daha uzaklaşır; özyineleme hiç bitmez ve program yığın taşmasıyla sonlanır (bu tanımsız olduğu için başka bir şey de olabilir). Fonksiyonun işleyemediği bütün aralığı koruyun: <code>if (n &lt;= 1) return 1;</code>.'),

    dict(kind='mc', title='Hangisi Kuyruk Çağrısı',
         q='Hangi <code>return</code> deyimindeki özyinelemeli çağrı bir kuyruk çağrısıdır?',
         options=['<code>return n * fact(n - 1);</code>',
                  '<code>return fact_acc(n - 1, acc * n);</code>',
                  '<code>return 1 + count(list-&gt;next);</code>',
                  '<code>return fib(n - 1) + fib(n - 2);</code>'],
         ok=1,
         why='B: Çağrının sonucu doğrudan döndürülür ve sonrasında yapılacak bir şey kalmaz; bu yüzden derleyici o anki çerçeveyi yeniden kullanabilir. A ve C\'de çağrı döndükten sonra hâlâ bir çarpma ya da toplama yapılmalıdır; D\'de ise sonuçları toplanması gereken iki çağrı vardır. C\'nin bu iyileştirmeyi zorunlu kılmadığını unutmayın: GCC ve Clang bunu <code>-O2</code>\'de yapar, <code>-O0</code>\'da yapmaz.'),

    dict(kind='mc', title='Özyineleme Derinliğini Ne Sınırlar',
         q='Özyinelemeli bir fonksiyon, yığın taşmadan önce yaklaşık 150.000 düzeye iniyor. Sonra fonksiyona yerel bir <code>char buffer[1024];</code> ekleniyor. En büyük derinliğe ne olur ve neden?',
         options=['Birkaç bine kadar sert biçimde düşer: her çerçeve artık yaklaşık 1 KB büyüktür',
                  'Aynı kalır: sınır bayt sayısıyla değil, sabit bir çağrı sayısıyla belirlenir',
                  'Tam olarak 1024 düzey azalır: yeni dizinin her baytı için bir düzey eksilir',
                  'Artar, çünkü derleyici büyük yerel dizileri kendiliğinden heap\'e taşır'],
         ok=0,
         why='A: Derinlik sınırı kabaca yığın boyutunun çerçeve boyutuna bölümüdür. 8 MB\'lık bir yığında ve birkaç düzine baytlık çerçevelerde sınır yüz binlerdedir; her çerçeve 1 KB büyüyünce sınır yaklaşık 8.000\'e iner. Yığını tüketen, çağrı sayısı değil çerçeve boyutudur; C yerel değişkenleri hiçbir zaman kendiliğinden heap\'e taşımaz.'),

    dict(kind='mc', title='Saf Fibonacci Neden Yavaş',
         q='<code>fib(n) = fib(n - 1) + fib(n - 2)</code> doğrudan özyinelemeli bir fonksiyon olarak yazıldığında n = 40 için saniyeler sürüyor. Nedeni nedir?',
         options=['Aynı alt problemler tekrar tekrar hesaplanır; bu yüzden iş üstel büyür',
                  'Her fonksiyon çağrısı pahalıdır ve her özyineleme bir döngüden yavaştır',
                  'Özyineleme yaklaşık 40 düzey derindir ve bu, yığın sınırına çok yakındır',
                  'Değerler <code>long</code>\'u taşırır ve taşmanın işlenmesi zaman alır'],
         ok=0,
         why='A: Her çağrı iki yeni çağrı doğurur; yalnızca fib(10), fib(40)\'ın içinde bir milyondan fazla kez hesaplanır. Sonuçları bellekleme ile saklamak aynı özyinelemeli fonksiyonu doğrusal yapar; yani sorun özyinelemenin kendisi değildir. Derinlik yalnızca 40 civarındadır, her yığın sınırının çok altındadır ve fib(40) bir <code>long</code>\'a rahatça sığar.'),

    dict(kind='output', title='Saf Fibonacci\'de Çağrıları Saymak',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static long calls = 0;

static long fib(int n)
{
    calls++;
    if (n <= 1) {
        return n;
    }
    return fib(n - 1) + fib(n - 2);
}

int main(void)
{
    for (int n = 0; n <= 6; n += 2) {
        calls = 0;
        long r = fib(n);
        printf("fib(%d) = %ld, %ld calls\n", n, r, calls);
    }
    return 0;
}
''',
         answer='<pre>fib(0) = 0, 1 calls\nfib(2) = 1, 3 calls\nfib(4) = 3, 9 calls\nfib(6) = 8, 25 calls\n</pre><p>Çağrı sayısı calls(n) = 1 + calls(n - 1) + calls(n - 2) bağıntısını izler; n = 0 ve n = 1 için tek çağrı yapılır. Bu, 2·fib(n + 1) - 1 sonucunu verir. Sayı her adımda kabaca 1,6 kat büyür, yani Fibonacci sayılarının kendisiyle aynı hızda: n = 30 için bile yaklaşık 2,7 milyon çağrı yapılır.</p>'),

    dict(kind='output', title='Özyinelemeli İkili Aramayı İzlemek',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static int find(const int *a, int lo, int hi, int t, int d)
{
    if (lo > hi) {
        printf("depth %d: empty\n", d);
        return -1;
    }
    int mid = lo + (hi - lo) / 2;
    printf("depth %d: [%d..%d] mid %d\n", d, lo, hi, mid);
    if (a[mid] == t) return mid;
    if (a[mid] < t) return find(a, mid + 1, hi, t, d + 1);
    return find(a, lo, mid - 1, t, d + 1);
}

int main(void)
{
    int a[] = { 2, 5, 8, 12, 16, 23, 38 };
    printf("-> %d\n", find(a, 0, 6, 23, 0));
    printf("-> %d\n", find(a, 0, 6, 7, 0));
    return 0;
}
''',
         answer='<pre>depth 0: [0..6] mid 3\ndepth 1: [4..6] mid 5\n-&gt; 5\ndepth 0: [0..6] mid 3\ndepth 1: [0..2] mid 1\ndepth 2: [2..2] mid 2\ndepth 3: empty\n-&gt; -1\n</pre><p>Dıştaki her <code>printf</code>\'in argümanları önce değerlendirilir; bu yüzden izleme satırları sonuç satırından önce görünür. 23 için: a[3] = 12 küçük kalır, arama sağa kayar ve a[5] = 23 eşleşir. 7 için: 12 büyük, 5 küçük, 8 büyüktür ve aralık boşalır; bu taban durumdur. Her adım aralığı yarıya indirdiği için derinlik yaklaşık log2 n\'dir.</p>'),

    dict(kind='classic', title='Özyinelemeyle Yazın: Basamak Toplamı',
         q='<code>digit_sum(4096)</code> 19 olacak biçimde <code>int digit_sum(unsigned n)</code> fonksiyonunu özyinelemeli olarak yazın. Taban durumu ve kesin olarak azalan niceliği belirtin.',
         answer='<pre>int digit_sum(unsigned n)\n{\n    if (n &lt; 10) {\n        return (int)n;            /* base case: one digit */\n    }\n    return (int)(n % 10) + digit_sum(n / 10);\n}</pre><p>Taban durum tek basamaklı herhangi bir sayıdır; bu sayının basamak toplamı kendisidir. Özyinelemeli çağrı <code>n / 10</code> değerini alır; bu değer <code>n &gt;= 10</code> olduğu sürece <code>n</code>\'den kesin olarak küçüktür ve alttan 0 ile sınırlıdır; dolayısıyla özyineleme taban duruma ulaşmak zorundadır. Derinlik basamak sayısına eşittir, 32 bitlik bir <code>unsigned</code> için en fazla 10\'dur; yığın kullanımı sorun olmaz. <code>unsigned</code> kullanmak ayrıca kendi korumasını gerektirecek negatif girdileri de ortadan kaldırır.</p>'),

    dict(kind='classic', title='Özyineleme mi, Döngü mü',
         q='Her görev için özyineleme mi döngü mü kullanacağınızı ve nedenini söyleyin: (a) bir milyon düğümlü tek yönlü bağlı listedeki değerleri toplamak; (b) bir milyon düğümlü dengeli bir ikili ağacın her düğümünü ziyaret etmek; (c) Hanoi Kuleleri.',
         answer='<p>(a) Döngü. Yapı doğrusal bir dizidir; özyineleme her düğüm için bir yığın çerçevesi harcar. Bir milyon çerçeve yığını taşırabilir ve çağrı kuyruk konumunda yazılsa bile C kuyruk çağrısı iyileştirmesini garanti etmez.</p><p>(b) Özyineleme. Ağaç alt ağaçlar içerir; özyinelemeli sürüm veriyi yansıtır. Bir milyon düğümlü dengeli bir ağaç yalnızca 20 düzey kadar derindir ve neredeyse hiç yığın harcamaz.</p><p>(c) Özyineleme. Problem özyinelemeli olarak tanımlanır (n - 1 diski kenara taşı, en büyüğü taşı, n - 1 diski üstüne geri taşı), derinlik yalnızca n\'dir ve döngülü sürüm zor okunur.</p><p>Kural: veri ya da tanım özyinelemeliyse ve derinlik logaritmik ya da başka biçimde sınırlıysa özyineleme kullanın; doğrusal diziler için döngü kullanın.</p>'),

    dict(kind='classic', title='Fibonacci İçin İki Düzeltme',
         q='Fibonacci\'yi üstel yerine doğrusal yapmanın iki yolunu gösterin ve hangisini ürün koduna koyacağınızı nedeniyle söyleyin.',
         answer='<p>Bellekleme özyinelemeli yapıyı korur ama her sonucu hatırlar; her alt problem bir kez hesaplanır:</p><pre>long fib_memo(int n, long cache[])   /* cache zeroed, n + 1 slots */\n{\n    if (n &lt;= 1)        return n;\n    if (cache[n] != 0) return cache[n];\n    cache[n] = fib_memo(n - 1, cache) + fib_memo(n - 2, cache);\n    return cache[n];\n}</pre><p>Döngülü sürüm yalnızca son iki değeri tutar:</p><pre>long fib_iter(int n)\n{\n    long a = 0, b = 1;\n    for (int i = 0; i &lt; n; i++) {\n        long next = a + b;\n        a = b;\n        b = next;\n    }\n    return a;\n}</pre><p>İkisi de zamanda O(n)\'dir. Ürün koduna konacak olan döngülü sürümdür: O(1) ek bellek kullanır, boyutlandırılıp sıfırlanacak bir önbelleği yoktur ve n ile orantılı bir yığın derinliği gerektirmez. fib(30) için bellekleyen sürüm 59 çağrı yaparken saf sürüm yaklaşık 2,7 milyon çağrı yapar.</p>'),
]
