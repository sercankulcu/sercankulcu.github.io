# Study questions for "Programming with C", week 22 (Turkish edition).
# The first entries are copied unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=22,
        title="Enum Switch'inde Default",
        q='Bir numaralandırma türü üzerindeki <code>switch</code> deyimine <code>default</code> etiketi eklemek neden çoğunlukla hatadır?',
        options=["Yeni eklenen bir numaralandırıcının case'i yoksa derleyici artık uyarmaz",
 "Default etiketi bir çalışma zamanı denetimi ekler ve her switch'i yavaşlatır",
 "Standart, numaralandırma üzerindeki switch'te default etiketini yasaklar",
 'Eşleşen bir case etiketi olsa bile default etiketi seçilirdi'],
        ok=0,
        why="A: <code>default</code> yoksa <code>-Wswitch</code> case'i bulunmayan her numaralandırıcıyı listeler; böylece sonradan bir değer eklendiğinde güncellenecek her yer görünür. Default etiketi bu denetimi susturur. Etiket geçerlidir, sözü edilecek bir çalışma zamanı maliyeti yoktur ve yalnızca hiçbir case eşleşmediğinde seçilir. Aralık dışı değeri bunun yerine switch'ten sonra ele alın.",
    ),
    dict(
        kind='classic',
        week=22,
        title='Etiketli Birleşim Tasarımı',
        q='Çıplak bir <code>union</code> bir arayüzde neden hemen her zaman yanlıştır ve etiketli birleşim bunu nasıl çözer? Bildirimi taslak olarak yazın ve bir değerin güvenle nasıl okunduğunu söyleyin.',
        answer="<p>Birleşim üyelerini aynı alanda saklar ve içinde en son hangi üyenin yazıldığını tutan hiçbir şey yoktur. Farklı bir üyeyi okumak belirtilmemiş bir değer verir ve her çağıran etkin üyeyi elle izlemek zorunda kalır.</p><p>Etiketli birleşim, bir yapının içinde birleşimi bir numaralandırmayla eşler: <code>typedef struct { ValueKind kind; union { int as_int; double as_double; char as_text[24]; } data; } Value;</code>; burada <code>ValueKind</code> değerleri <code>VAL_INT</code>, <code>VAL_DOUBLE</code>, <code>VAL_TEXT</code>'tir.</p><p>Her erişim, yalnızca etiketin adlandırdığı üyeyi okuyan bir <code>switch (v-&gt;kind)</code> üzerinden yapılır. Switch <code>default</code> olmadan bir numaralandırma üzerinde olduğundan, yeni bir tür eklendiğinde derleyici her noktada uyarır.</p>",
    ),

    dict(kind='mc', title='const ve İşaretçi typedef\'i',
         q='<code>typedef int *IntPtr;</code> verildiğinde, <code>const IntPtr p = &amp;x;</code> bildirimindeki <code>p</code> nedir?',
         options=['const int\'e işaretçidir; bu yüzden <code>*p = 1</code> reddedilir',
                  'int\'e sabit işaretçidir; bu yüzden <code>p = &amp;y</code> reddedilir',
                  '<code>x</code>\'in adresini sayı olarak tutan bir const int\'tir',
                  'Hem gösterdiği değer hem de adresi sabit olan bir işaretçidir'],
         ok=1,
         why='B: typedef metin değiştirme değildir. <code>const</code> takma adın tamamına uygulanır ve takma ad "int\'e işaretçi" olduğundan salt okunur olan işaretçinin kendisidir; <code>*p = 1</code> hâlâ geçerlidir. Okurların çoğu A\'yı bekler; <code>*</code>\'ı bir typedef\'in ardına gizlemekten bu yüzden kaçınılır. Gösterilen değeri sabit yapan bir şey olmadığından D de yanlıştır.'),

    dict(kind='mc', title='Birleşimin Boyutu',
         q='<code>union U { int i; double d; char s[16]; };</code> için C standardı <code>sizeof(union U)</code> hakkında neyi garanti eder?',
         options=['Bir yapıda olduğu gibi üye boyutlarının toplamına eşittir',
                  'Bildirilen ilk üyenin boyutuna eşittir, diğerleri sayılmaz',
                  'En az en büyük üye kadardır, hizalama için yukarı yuvarlanır',
                  'Her zaman tam olarak 16\'dır, yani char dizisinin boyutudur'],
         ok=2,
         why='C: Birleşimin bütün üyeleri 0 konumunda başlar ve aynı alanı paylaşır; bu yüzden birleşim en büyük üyesini alacak kadar büyük olmalıdır. Derleyici, birleşimlerden oluşan bir dizide her üye doğru hizalansın diye sona dolgu ekleyebilir. A bir yapıyı anlatır; B ve D birleşimi üyelerinden biriyle karıştırır. Tipik bir platformda sonuç 16\'dır, ama garanti edilen "en az" olmasıdır.'),

    dict(kind='mc', title='Eşit Üyeler, Farklı Baytlar',
         q='<code>struct Wasteful { char a; double b; char c; }</code> türünden iki değişkenin <code>a</code>, <code>b</code> ve <code>c</code> üyeleri eşit, ama <code>memcmp(&amp;p1, &amp;p2, sizeof p1)</code> 0 vermiyor. Neden?',
         options=['<code>memcmp</code> içeriği belirtilmemiş dolgu baytlarını da karşılaştırır',
                  '<code>memcmp</code> bayt bayt okuduğu double değerleri doğru karşılaştıramaz',
                  'İki yapı farklı adreslerde durur ve memcmp de bu adresleri karşılaştırır',
                  'char üyeler bir değişkende işaretli, ötekinde işaretsiz olarak saklanır'],
         ok=0,
         why='A: Derleyici <code>b</code>\'yi hizalamak için <code>a</code>\'dan ve <code>c</code>\'den sonra adsız dolgu baytları koyar ve bu baytların ne tuttuğu tanımlı değildir; <code>= {0}</code> bile bunu garanti etmez. <code>memcmp</code> dolgu dâhil her baytı karşılaştırır. Bunun yerine üyeleri tek tek karşılaştırın. memcmp adresleri değil içeriği karşılaştırır; char\'ın işaretliliği de bir değişkenin değil türün özelliğidir.'),

    dict(kind='output', title='Numaralandırıcı Değerleri',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

typedef enum { RED, GREEN, BLUE, COLOR_COUNT } Color;
typedef enum { A, B = 5, C, D = 2, E } Letter;
typedef enum {
    PERM_READ  = 1 << 0,
    PERM_WRITE = 1 << 1,
    PERM_EXEC  = 1 << 2
} Permission;

int main(void)
{
    printf("%d %d\n", BLUE, COLOR_COUNT);
    printf("%d %d %d %d %d\n", A, B, C, D, E);
    unsigned p = PERM_READ | PERM_EXEC;
    printf("%u %d\n", p, (p & PERM_WRITE) != 0);
    return 0;
}
''',
         answer='<pre>2 3\n0 5 6 2 3\n5 0\n</pre><p>Numaralandırıcılar 0\'dan başlar ve her biri öncekinden bir fazladır; bu yüzden <code>BLUE</code> 2\'dir ve son girdi olan <code>COLOR_COUNT</code> renkleri sayar. Açık bir değer saymayı yeniden başlatır: <code>B = 5</code>\'ten sonra gelen <code>C</code> 6, <code>D = 2</code>\'den sonra gelen <code>E</code> 3\'tür; değerler tekrar edebilir ya da azalabilir. Bayrak numaralandırıcıları ikinin kuvvetleridir; READ | EXEC 1 + 4 = 5 olur ve WRITE biti temizdir.</p>'),

    dict(kind='output', title='Şekillerden Etiketli Birleşim',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

typedef enum { SQUARE, RECT, TRIANGLE } Kind;
typedef struct { Kind kind;
    union { double side; struct { double w, h; } r; } u; } Shape;

static double area(const Shape *s)
{
    switch (s->kind) {
    case SQUARE:   return s->u.side * s->u.side;
    case RECT:     return s->u.r.w * s->u.r.h;
    case TRIANGLE: return 0.5 * s->u.r.w * s->u.r.h;
    }
    return -1.0;
}

int main(void)
{
    Shape s[3] = { [0].kind = SQUARE, [0].u.side = 3.0,
        [1].kind = RECT, [1].u.r.w = 2.0, [1].u.r.h = 4.5,
        [2].kind = TRIANGLE, [2].u.r.w = 6.0, [2].u.r.h = 5.0 };
    for (int i = 0; i < 3; i++)
        printf("%d: %.1f\n", (int)s[i].kind, area(&s[i]));
    return 0;
}
''',
         answer='<pre>0: 9.0\n1: 9.0\n2: 15.0\n</pre><p>Her öğe bir şekil saklar ve etiket birleşimin hangi üyesinin geçerli olduğunu söyler. <code>area</code> yalnızca etiketin adlandırdığı üyeyi okur: 3 × 3 = 9, 2 × 4,5 = 9 ve 0,5 × 6 × 5 = 15. switch\'te <code>default</code> yoktur; dördüncü bir tür eklenirse derleyici burada uyarır. Sondaki <code>return -1.0</code> yalnızca aralık dışı bir etiket için çalışır.</p>'),

    dict(kind='output', title='Birleşim ve Yapı Boyutu',
         q='Bu program ne yazdırır? (Bütün üyeler <code>char</code> dizisidir, dolayısıyla dolguya gerek yoktur.)',
         code=r'''#include <stdio.h>
#include <string.h>
#include <stddef.h>

union U  { char small[3]; char big[7]; };
struct S { char small[3]; char big[7]; };

int main(void)
{
    union U u;
    struct S s;

    printf("%zu %zu %zu\n", sizeof u, sizeof s,
           offsetof(struct S, big));
    strcpy(u.big, "abcdef");
    printf("%.3s\n", u.small);
    strcpy(s.big, "abcdef");
    memcpy(s.small, "xyz", 3);
    printf("%.3s %s\n", s.small, s.big);
    return 0;
}
''',
         answer='<pre>7 10 3\nabc\nxyz abcdef\n</pre><p>Birleşim en büyük üyesi kadar, yani 7 bayttır; çünkü iki dizi de 0 konumunda başlar. Yapı üyelerini art arda yerleştirir: 3 + 7 = 10 ve <code>big</code> 3 konumundadır. Bu yüzden <code>u.big</code>\'e yazmak <code>u.small</code> üzerinden görülen baytları da değiştirir ve artık "abc" görünür. Yapıda iki üye ayrıdır; birine yazmak ötekini etkilemez.</p>'),

    dict(kind='classic', title='Dolguyu Azaltmak İçin Yeniden Sıralama',
         q='Tipik bir 64 bit platformda (<code>double</code> 8\'e, <code>int</code> 4\'e hizalı) <code>struct Rec { char tag; double value; char flag; int id; };</code> 24 bayt tutar. Her üyenin konumunu verin, yer kazanmak için üyeleri yeniden sıralayın ve yeni boyutu söyleyin.',
         answer='<p>Bildirildiği hâliyle: <code>tag</code> 0\'da, ardından <code>value</code> 8\'de dursun diye 7 bayt dolgu; <code>flag</code> 16\'da, 3 bayt dolgu, <code>id</code> 20\'de; toplam 24. Üyelerin kendisi yalnızca 1 + 8 + 1 + 4 = 14 bayt ister.</p><p>Üyeleri büyükten küçüğe bildirin: <code>struct Rec { double value; int id; char tag; char flag; };</code>. Şimdi <code>value</code> 0\'da, <code>id</code> 8\'de, <code>tag</code> 12\'de, <code>flag</code> 13\'tedir; sondaki 2 bayt dolgu boyutu 8\'in katı olan 16\'ya getirir, böylece diziler hizalı kalır.</p><p>Kayıt başına sekiz bayt, bir milyonluk dizide sekiz megabayt eder. Kesin sayılar platforma bağlı olduğundan elle hesaplamak yerine <code>sizeof</code> ve <code>offsetof</code> ile doğrulayın.</p>'),

    dict(kind='classic', title='Enum Kapalı Bir Küme Değildir',
         q='Bir program bir dosyadan durum numarası okuyup bir <code>State</code> değişkeninde saklıyor (<code>STATE_IDLE</code> … <code>STATE_STOPPED</code>, değerler 0–3). <code>-Wswitch</code> uyarısı burada neden yeterli koruma değildir? Açığı kapatan <code>bool state_from_int(int v, State *out)</code> fonksiyonunu yazın.',
         code=r'''typedef enum {
    STATE_IDLE, STATE_RUNNING, STATE_PAUSED, STATE_STOPPED
} State;''',
         answer='<p>Numaralandırma türü, gerçeklemenin seçtiği bir tamsayı türüdür; bu türden bir değişken o türün her değerini tutabilir: <code>(State)99</code> derlenir. Uyarı, adı konmuş her numaralandırıcının bir case\'i olup olmadığını denetler; dışarıdan gelen değerler hakkında bir şey söylemez. 99 üzerindeki bir switch hiçbir case ile eşleşmez ve switch\'ten sonraki koda geçer.</p><pre>bool state_from_int(int v, State *out)\n{\n    if (v &lt; STATE_IDLE || v &gt; STATE_STOPPED) {\n        return false;\n    }\n    *out = (State)v;\n    return true;\n}</pre><p>Doğrulamayı sayının programa girdiği sınırda yapın; içeride her switch <code>default</code> olmadan yazılabilir ve derleyici denetimi korunur. Sınama değerlerin ardışık olmasına dayanır; değilse her değeri açıkça denetleyin.</p>'),
]
