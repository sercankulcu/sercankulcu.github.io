# Programming with C, week 21 study questions (Turkish).
# The first 1 come unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='output',
        week=21,
        title='Yapı Kopyası ve İşaretçi',
        q='Bu program ne yazdırır?',
        code='#include <stdio.h>\n\ntypedef struct {\n    int x;\n    int y;\n} Point;\n\nstatic void move_by_value(Point p)\n{\n    p.x += 10;\n}\n\nstatic void move_by_pointer(Point *p)\n{\n    p->x += 10;\n}\n\nint main(void)\n{\n    Point a = { .x = 1, .y = 2 };\n    Point b = a;\n\n    move_by_value(a);\n    printf("%d %d\\n", a.x, a.y);\n    move_by_pointer(&a);\n    b.y = 9;\n    printf("%d %d %d %d\\n", a.x, a.y, b.x, b.y);\n    return 0;\n}\n',
        answer="<pre>1 2\n11 2 1 9\n</pre><p>Bir yapıyı değerle geçirmek her üyeyi kopyalar; bu yüzden <code>move_by_value</code> yalnızca kendi kopyasını değiştirir. <code>move_by_pointer</code> çağıranın yapısını değiştirir. <code>Point b = a;</code> ataması bağımsız bir kopya oluşturur, dolayısıyla <code>b.y</code> değerini değiştirmek <code>a</code>'yı etkilemez.</p>",
    ),

    dict(kind='mc', title='Nokta mı, Ok mu',
         q='<code>top_left</code> üyesi bir <code>Point</code> olan <code>Rect r;</code> ve <code>Rect *rp = &amp;r;</code> verildiğinde, hangi ifade sol üst köşenin x koordinatını adlandırır?',
         options=['<code>rp-&gt;top_left.x</code>',
                  '<code>rp.top_left-&gt;x</code>',
                  '<code>*rp.top_left.x</code>',
                  '<code>rp-&gt;top_left-&gt;x</code>'],
         ok=0,
         why='A: <code>rp</code> bir işaretçidir, bu yüzden ilk adımda ok kullanılır; <code>top_left</code> ise işaretçi değil bir yapı nesnesidir, sonraki adımda nokta kullanılır. B iki işleci ters sırada kullanır, D bir nesneye ok uygular. C, <code>.</code> işleci <code>*</code>\'dan daha sıkı bağlandığı için <code>*(rp.top_left.x)</code> olarak ayrıştırılır; doğru yazılışı <code>(*rp).top_left.x</code> olurdu.'),

    dict(kind='mc', title='İlklendiricide Anılmayan Üyeler',
         q='<code>typedef struct { int x, y, z; } P3;</code> türünden bir değişken <code>P3 p = { .z = 5, .x = 1 };</code> ile ilklendiriliyor. <code>p.y</code> nedir?',
         options=['0, çünkü ilklendiricide adı geçmeyen üyeler sıfırlanır',
                  'Belirsiz, çünkü y\'ye hiçbir zaman bir değer verilmedi',
                  '5, çünkü konuma göre sıra .z = 5\'ten sonra devam eder',
                  '1, çünkü verilen son değer geri kalan üyelere kopyalanır'],
         ok=0,
         why='A: Bir nesnenin ilklendiricisi olduğunda, adı geçmeyen her üye sıfırla başlatılır; yerel bir değişken için bile. Belirtilmiş ilklendiricilerin sırası önemli değildir; üyelerin yeniden sıralanmasından etkilenmemelerinin nedeni de budur. Hiç ilklendiricisi olmayan yerel bir <code>P3</code> ise gerçekten çöp değer tutardı.'),

    dict(kind='mc', title='memcmp Neden Yanıltır',
         q='İki yapının bütün üyelerindeki değerler aynı, ama <code>memcmp(&amp;a, &amp;b, sizeof a)</code> farklı olduklarını bildiriyor. Açıklama nedir?',
         options=['memcmp içeriği belirtilmemiş olan dolgu baytlarını da karşılaştırır',
                  'memcmp iki yapının içeriğini değil, bellekteki adreslerini karşılaştırır',
                  'memcmp, dizgilerde strcmp\'nin yaptığı gibi ilk sıfır baytta durur',
                  'memcmp, küçük uçlu işlemcilerde üyeleri ters sırada okuyup karşılaştırır'],
         ok=0,
         why='A: Derleyici hizalama için üyelerin arasına dolgu ekleyebilir; bu baytlar bellekte önceden ne varsa onu tutar. <code>memcmp</code> dolgu dahil her baytı karşılaştırır. Önemli üyeleri karşılaştıran bir fonksiyon yazın. <code>memcmp</code> içeriği karşılaştırır (B değil), sıfır baytta durmaz (C değil) ve bayt sırası iki özdeş değerin eşit çıkıp çıkmayacağını değiştirmez (D değil).'),

    dict(kind='mc', title='Kendini İçeren Yapı',
         q='<code>struct Node { int value; struct Node next; };</code> neden reddedilir de <code>struct Node *next;</code> kabul edilir?',
         options=['Node içeren bir Node sonsuz büyüklükte olurdu; işaretçinin boyutu ise sabittir',
                  'Bir üye, kendisini içeren yapıyla aynı tür adını taşıyamaz ve reddedilir',
                  'Yapılar başka yapıları içeremez; yalnızca skalerleri ve işaretçileri içerir',
                  'Node etiketi henüz bildirilmemiştir; işaretçi biçimi onu önce bildirir'],
         ok=0,
         why='A: Bir yapının boyutu bütün üyelerinin boyutunu içerir; tam bir Node içeren bir Node bir başkasını da içerirdi ve bu sonsuza kadar sürerdi. Bir işaretçinin boyutu neyi gösterdiğinden bağımsız olarak bilinir; bu yüzden tür tamdır. Yapılar başka yapıları içerebilir (C yanlıştır) ve kendi tanımının içinde <code>struct Node</code> zaten eksik bir tür olarak bildirilmiştir; bu bir işaretçi için yeterlidir.'),

    dict(kind='output', title='Bir Yapı Dizisi',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

typedef struct {
    char name[8];
    int score;
} Student;

int main(void)
{
    Student s[3] = {
        { .name = "Ada", .score = 95 },
        { .name = "Ken", .score = 91 },
        { .score = 70 },
    };
    Student best = s[0];
    for (int i = 1; i < 3; i++)
        if (s[i].score > best.score)
            best = s[i];
    s[0].name[0] = 'E';
    printf("%s %d [%s]\n", best.name, best.score, s[2].name);
    printf("%s %zu\n", s[0].name, sizeof s / sizeof s[0]);
    return 0;
}
''',
         answer='<pre>Ada 95 []\nEda 3\n</pre><p>Hiçbir öğrenci 95\'i geçemez, bu yüzden <code>best</code> <code>s[0]</code>\'ın bir kopyası olarak kalır. <code>name</code> yapının içindeki bir dizi olduğu için atama metni de kopyalar; sonradan <code>s[0].name</code>\'i değiştirmek <code>best</code>\'i etkilemez. Üçüncü eleman yalnızca <code>score</code>\'u adlandırır; <code>name</code>\'i tamamen sıfır baytlardan oluşur, yani boş dizgidir. Dizi üç yapı tutar.</p>'),

    dict(kind='output', title='Yığındaki Düğümleri Bağlamak',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

int main(void)
{
    Node c = { .value = 3, .next = NULL };
    Node b = { .value = 2, .next = &c };
    Node a = { .value = 1, .next = &b };
    int sum = 0;
    for (const Node *n = &a; n != NULL; n = n->next) {
        printf("%d ", n->value);
        sum += n->value;
    }
    printf("| %d\n", sum);
    a.next = &c;
    b.value = 99;
    for (const Node *n = &a; n != NULL; n = n->next)
        printf("%d ", n->value);
    printf("| %d\n", a.next->value);
    return 0;
}
''',
         answer='<pre>1 2 3 | 6\n1 3 | 3\n</pre><p>Döngü standart liste dolaşmasıdır: ilk düğümden başla ve NULL olana kadar <code>next</code>\'i izle. <code>a.next</code>\'i <code>c</code>\'ye yöneltmek <code>b</code>\'yi zincirden çıkarır; bu yüzden <code>b</code>\'nin değerini değiştirmek ikinci dolaşmada görünmez. typedef adı henüz var olmadığı için tanımın içinde <code>struct Node</code> etiketi gereklidir.</p>'),

    dict(kind='classic', title='İki Yapıyı Karşılaştırmak',
         q='<code>typedef struct { int x; int y; } Point;</code> için <code>bool point_equal(const Point *a, const Point *b)</code> fonksiyonunu yazın ve ne <code>*a == *b</code>\'nin ne de <code>memcmp</code>\'nin neden iyi bir seçenek olmadığını açıklayın.',
         answer='<pre>bool point_equal(const Point *a, const Point *b)\n{\n    return a-&gt;x == b-&gt;x &amp;&amp; a-&gt;y == b-&gt;y;\n}</pre><p><code>*a == *b</code> derlenmez: C yapılar için atamayı tanımlar, karşılaştırmayı tanımlamaz. <code>memcmp(a, b, sizeof *a)</code> derlenir, ama derleyicinin hizalama için eklediği dolgu dahil her baytı karşılaştırır; dolgunun içeriği belirtilmemiştir ve üyeleri eşit olan iki yapı eşit olmayan çıkabilir. (<code>Point</code>\'te dolgu yoktur, ama fonksiyon buna güvenmemelidir; sonradan eklenen bir üye dolgu getirebilir.)</p><p>Açık bir fonksiyon, eşitliğin ne demek olduğuna karar vermenizi de sağlar; örneğin bir adı <code>strcmp</code> ile karşılaştırmak ya da önbelleğe alınmış bir alanı yok saymak. Fonksiyon yalnızca okuduğu için parametreler <code>const</code> işaretçidir.</p>'),

    dict(kind='classic', title='Değerle mi, İşaretçiyle mi',
         q='<code>Student</code> türünde 32 karakterlik bir ad ve iki <code>int</code> üye var. Yalnızca okuyan <code>student_print</code> ile kaydı değiştiren <code>student_add_attempt</code> için prototipler yazın ve her birini gerekçelendirin. Değerle geçirmek ne zaman daha iyi bir seçimdir?',
         answer='<pre>void student_print(const Student *s);\nvoid student_add_attempt(Student *s, int score);</pre><p><code>student_print</code> <code>const</code> bir işaretçi alır: her çağrıda 40 baytlık bir kopya oluşturulmaz ve <code>const</code> kaydın değiştirilmediğini belirtir (derleyici de bunu denetler). <code>student_add_attempt</code> çağıranın kaydını değiştirmelidir; bu yüzden const olmayan bir işaretçi gerekir. Kopya alsaydı değişiklik kopyada yapılıp atılırdı.</p><p>Değerle geçirmek, fonksiyonun yalnızca okuduğu iki üç skalerlik küçük yapılar için daha iyidir; örneğin <code>int manhattan(Point a, Point b)</code>. Yeni oluşturulmuş bir değeri döndürmek için de uygundur; örneğin <code>Point point_make(int x, int y)</code>: kopya ucuzdur ve yaşam süresi sorusu yoktur.</p>'),

    dict(kind='classic', title='Hatayı Bulun: *p.x',
         q='Bu fonksiyon derlenmiyor. Derleyicinin ifadeyi nasıl okuduğunu açıklayın ve alışılmış düzeltmeyi verin.',
         code=r'''void reset(Point *p)
{
    *p.x = 0;
    *p.y = 0;
}''',
         answer='<p>Üye işleci <code>.</code> tekli <code>*</code>\'dan daha sıkı bağlanır; bu yüzden <code>*p.x</code>, <code>*(p.x)</code> anlamına gelir: <code>.</code> bir yapıya değil bir işaretçiye, yani <code>p</code>\'ye uygulanır ve derleyici bunu reddeder (GCC <code>-&gt;</code> kullanmayı önerir).</p><p>Doğru yazılış <code>(*p).x</code>\'tir; ok işleci de kimse bunu yazmak zorunda kalmasın diye vardır:</p><pre>void reset(Point *p)\n{\n    p-&gt;x = 0;\n    p-&gt;y = 0;\n}</pre><p>Kural mekaniktir: yapı nesnesi için nokta, yapıyı gösteren işaretçi için ok. Bütün yapıyı ele alan bir seçenek de her üyeyi tek seferde sıfırlayan <code>*p = (Point){ 0 };</code> ifadesidir.</p>'),
]
