# Programming with C, week 17 study questions (Turkish).
# The first 1 come unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=17,
        title='Sıfırlanmış Genel Dizinin Boyutu',
        q='Bir program, ilk değer verilmeden <code>int table[2500000];</code> dizisini dosya kapsamında bildiriyor; yine de çalıştırılabilir dosyası yalnızca birkaç kilobayt. Neden?',
        options=['Dizi .data bölümüne konur ve bağlayıcı uzun sıfır bayt dizisini sıkıştırır',
 'Dizi .rodata bölümüne konur, çünkü her bayt sabittir ve paylaşılabilir',
 '.bss bölümüne girer: yalnızca boyutu kayıtlıdır, yükleyici sıfırlar',
 'Dizi başlangıçta heap üzerinde ayrılır, bu yüzden dosyada hiçbir şeyi saklanmaz'],
        ok=2,
        why="C: Sıfırla başlatılan statik nesneler .bss bölümünde yaşar. Çalıştırılabilir dosyada yalnızca toplam boyut kayıtlıdır; yükleyici <code>main</code> çalışmadan önce o kadar belleği ayırır ve temizler. .data içeriği saklamak zorunda kalırdı, .rodata salt okunur veriler içindir ve statik nesneler heap'ten alınmaz.",
    ),

    dict(kind='mc', title='Blok Kapsamı, Bütün Çalışma Boyunca Ömür',
         q='Hangi tür değişkenin kapsamı blok kapsamı, depolama süresi ise statiktir?',
         options=['Bir fonksiyon gövdesinin içinde bildirilen <code>static</code> değişken',
                  'Dosya kapsamında, fonksiyonların dışında bildirilen <code>static</code> değişken',
                  'Bir fonksiyon gövdesinin başında bildirilen sıradan yerel değişken',
                  'Her çağrının kendi çerçevesinde yaşayan bir fonksiyon parametresi'],
         ok=0,
         why='A: static bir yerel değişkene yalnızca kendi bloğunun içinden ad verilebilir; yine de bütün çalışma boyunca var olur ve değerini çağrılar arasında korur. Kapsam ile süre birbirinden bağımsızdır ve bunun standart örneği budur. B dosya kapsamındadır (orada static bağlantıyı kısıtlar); C ve D ise otomatik süreye sahiptir: çağrı dönünce yok olurlar.'),

    dict(kind='mc', title='Hangi Değişkenler Sıfırdan Başlar',
         q='Aşağıdaki kodda <code>f</code>\'ye ilk girildiğinde hangi değişkenlerin sıfır olması garantidir?',
         code=r'''int g;

void f(void)
{
    int a;
    static int b;
    /* ... */
}''',
         options=['Yalnızca <code>g</code> ve <code>b</code>, yani statik süreli iki nesne',
                  'Üçü de, çünkü C ilk değeri olmayan her değişkeni sıfırlar',
                  'Yalnızca <code>g</code>, çünkü sıfırlanan tek şey dosya kapsamıdır',
                  'Yalnızca <code>a</code> ve <code>b</code>, yani fonksiyon içindekiler'],
         ok=0,
         why='A: Statik depolama süresine sahip her nesne, ister dosya kapsamında ister static yerel olsun, <code>main</code> çalışmadan önce sıfırla başlatılır (.bss bölümünde yaşar). <code>a</code> otomatiktir: yığın göstergesi kaydırılarak oluşturulur ve önceki çağrıdan ne kaldıysa onu tutar; ona değer atanmadan okumak tanımsızdır.'),

    dict(kind='mc', title='Dizgi Sabitine Yazmak',
         q='<code>char *s = "hello"; s[0] = \'H\';</code> derlenir, sonra tipik bir Linux sisteminde çöker. Neden?',
         options=['Sabit .rodata bölümündedir ve donanım bu bölümü salt okunur işaretler',
                  'Sabit yığındadır ve ait olduğu çerçeve çoktan yığından çıkarılmıştır',
                  'Sabit heap\'tedir ve satırın işi bittiğinde serbest bırakılmıştır',
                  'Sabit .bss bölümündedir ve orası yalnızca sıfır değerli verilere ayrılır'],
         ok=0,
         why='A: Dizgi sabitleri salt okunur veri bölümünde saklanır; bellek yönetim birimi yazmayı reddeder ve süreç ölümcül bir sinyal alır. C açısından bir dizgi sabitini değiştirmek tanımsız davranıştır; işaretçiyi <code>const char *</code> bildirmek bu yanlışı derleme hatasına çevirir. Yazılabilir bir kopya gerekiyorsa dizi kullanın: <code>char s[] = "hello";</code>.'),

    dict(kind='output', title='Static Yerel Değişken Değerini Korur',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static int next_id(void)
{
    static int id = 100;
    return id++;
}

static int fresh(void)
{
    int n = 100;
    return n++;
}

int main(void)
{
    for (int i = 0; i < 3; i++) {
        int a = next_id();
        int b = fresh();
        printf("%d %d\n", a, b);
    }
    return 0;
}
''',
         answer='<pre>100 100\n101 100\n102 100\n</pre><p><code>id</code>, <code>main</code>\'den önce bir kez başlatılır ve çağrılar arasında yaşamaya devam eder; her çağrı o anki değeri döndürür ve onu bir artırılmış bırakır. <code>n</code> otomatiktir: her çağrıda yeniden oluşturulup 100 yapılır ve artırma, çerçeve yığından çıkarılınca kaybolur.</p>'),

    dict(kind='output', title='İç İçe Bloklarda Gölgeleme',
         q='Bu program ne yazdırır? (<code>-Wshadow</code> eklenmedikçe uyarı vermeden derlenir.)',
         code=r'''#include <stdio.h>

int count = 1;

static void show(void)
{
    printf("%d\n", count);
}

int main(void)
{
    int count = 2;
    printf("%d\n", count);
    {
        int count = 3;
        count++;
        printf("%d\n", count);
    }
    count += 10;
    printf("%d\n", count);
    show();
    return 0;
}
''',
         answer='<pre>2\n4\n12\n1\n</pre><p>Her iç bildirim, bloğunun geri kalanında dıştakini gizler. En içteki <code>count</code> 4 olur ve kapanan süslü parantezde yok olur; <code>main</code>\'in <code>count</code>\'una hiç dokunulmamıştır, bu yüzden 10 eklenince 12 olur. <code>show</code>, <code>main</code>\'in dışındadır ve yalnızca hâlâ 1 olan dosya kapsamındaki değişkeni görür. <code>-Wshadow</code>, <code>-Wall</code> ya da <code>-Wextra</code>\'nın parçası değildir; bu tür kazalar istenmedikçe bildirilmez.</p>'),

    dict(kind='output', title='Static Nesneler Sıfırdan Başlar',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int table[5];
static double ratio;

static int bump(void)
{
    static int calls;
    return ++calls;
}

int main(void)
{
    static char name[8];
    table[2] = 7;
    printf("%d %d %d\n", table[0], table[2], table[4]);
    printf("%.1f [%s]\n", ratio, name);
    bump();
    bump();
    printf("%d\n", bump());
    return 0;
}
''',
         answer='<pre>0 7 0\n0.0 []\n3\n</pre><p>Buradaki her nesnenin depolama süresi statiktir; bu yüzden ilk değer verilmeden sıfırdan başlar: dokunulmayan dizi elemanları 0, <code>double</code> 0.0\'dır, static <code>char</code> dizisi ise tamamen sıfır baytlardan oluşur, yani boş dizgidir. <code>calls</code> 0\'dan başlar ve değerini korur; üçüncü çağrı 3 döndürür. Otomatik bir dizi ya da sayaç bunun yerine çöp değer tutardı.</p>'),

    dict(kind='classic', title='static\'in İki Anlamı',
         q='<code>static</code> anahtar sözcüğü dosya kapsamında ve bir fonksiyonun içinde farklı anlamlar taşır. İkisini de birer örnekle açıklayın ve static yerel değişkenin bir bedelini söyleyin.',
         answer='<p>Bir fonksiyonun içinde <code>static</code> depolama süresini değiştirir: <code>static int calls = 0;</code> blok kapsamındadır, ama bütün çalışma boyunca yaşar, <code>main</code>\'den önce bir kez başlatılır ve değerini çağrılar arasında korur. Tek bir fonksiyona özel bir sayaç ya da önbellek için uygundur.</p><p>Dosya kapsamında her değişken zaten statik sürelidir; orada <code>static</code> bağlantıyı değiştirir: <code>static int helper_count;</code> ya da <code>static void helper(void)</code> başka bir <code>.c</code> dosyasından kullanılamaz. C bir modülün iç ayrıntılarını böyle gizler (28. hafta).</p><p>Static yerel değişkenin bedeli, fonksiyonun artık yeniden girişli olmamasıdır: iç içe çağrılar ve iş parçacıkları tek bir değişkeni paylaşır. <code>strtok</code> bu sorunun standart kütüphanedeki örneğidir.</p>'),

    dict(kind='classic', title='Büyük Yerel Dizi',
         q='Bu fonksiyon çağrılır çağrılmaz hiçbir ileti vermeden bölütleme hatasıyla çöküyor. Nedenini, denetlenecek bir hatanın neden olmadığını açıklayın ve iki düzeltme önerin.',
         code=r'''void analyse(void)
{
    int samples[4000000];
    samples[0] = 1;
    /* ... */
}''',
         answer='<p><code>samples</code> yereldir, yani yığın çerçevesinde yaşar. Dört milyon <code>int</code> yaklaşık 16 MB eder; bu, yığının tamamından büyüktür (Linux\'ta tipik olarak 8 MB, Windows\'ta 1 MB). Çerçeve yığının sonunu aşıp eşlenmemiş bir koruma sayfasına taşar ve işletim sistemi ölümcül bir sinyal gönderir.</p><p>Denetlenecek bir şey yoktur, çünkü çerçeve oluşturmak yalnızca yığın göstergesini kaydırmaktır: NULL döndürebilecek bir ayırma çağrısı yoktur. AddressSanitizer bunu stack-overflow olarak bildirir, ama dil size hiçbir hata kodu vermez.</p><p>Düzeltmeler: diziyi <code>malloc(4000000 * sizeof *samples)</code> ile heap\'te ayırın, sonucu denetleyin ve serbest bırakın; ya da bütün çalışma için tek bir örnek yetiyorsa ve fonksiyonun yeniden girişli olması gerekmiyorsa onu <code>static</code> yaparak .bss\'e taşıyın. Büyük veriler varsayılan olarak heap\'e aittir.</p>'),

    dict(kind='classic', title='Genel Durumdan Parametreye',
         q='Bu üç fonksiyonu genel bir değişkeni paylaşmayacak biçimde yeniden yazın ve özgün tasarımın iki somut bedelini söyleyin.',
         code=r'''int total = 0;
void add(int n)   { total += n; }
void reset(void)  { total = 0; }
int  report(void) { return total; }''',
         answer='<pre>typedef struct { int total; } Accumulator;\n\nvoid add(Accumulator *a, int n)   { a-&gt;total += n; }\nvoid reset(Accumulator *a)        { a-&gt;total = 0; }\nint  report(const Accumulator *a) { return a-&gt;total; }</pre><p>Durum artık açıkça geçirilir. Her çağıran gerektiği kadar bağımsız toplayıcı oluşturabilir; <code>report</code>\'taki <code>const</code> da yalnızca okuduğunu belirtir.</p><p>Genel değişkenli sürümün bedelleri (herhangi ikisi): programdaki her <code>add</code> ve <code>reset</code> çağrısı izlenmeden <code>report</code> anlaşılamaz; testler paylaşılan durumu sıfırlamak zorundadır ve paralel çalışamaz; yalnızca tek bir toplam olabilir, dolayısıyla kod iki ayrı toplam için yeniden kullanılamaz; iki iş parçacığı <code>add</code>\'i aynı anda çağırırsa değer bozulur.</p>'),
]
