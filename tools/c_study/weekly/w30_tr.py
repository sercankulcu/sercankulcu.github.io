# Hafta 30 çalışma soruları: Fonksiyon İşaretçileri, Geri Çağırmalar ve Genel Programlama (Türkçe sürüm).
# Kod ve program çıktıları İngilizce sürümle aynıdır.

CODE_30 = r'''#include <stdio.h>
#include <stdlib.h>

static int cmp_int(const void *a, const void *b)
{
    int x = *(const int *)a;
    int y = *(const int *)b;
    return (x > y) - (x < y);
}

static int add(int a, int b) { return a + b; }
static int mul(int a, int b) { return a * b; }

typedef struct {
    const char *name;
    int (*fn)(int, int);
} Command;

int main(void)
{
    int v[] = { 30, -5, 12, 7, -20 };
    size_t n = sizeof v / sizeof v[0];
    qsort(v, n, sizeof v[0], cmp_int);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", v[i]);
    }
    printf("\n");

    int key = 12;
    int *hit = bsearch(&key, v, n, sizeof v[0], cmp_int);
    printf("index of 12: %td\n", hit - v);
    key = 8;
    printf("8 found: %d\n", bsearch(&key, v, n, sizeof v[0], cmp_int) != NULL);

    static const Command table[] = { { "add", add }, { "mul", mul } };
    for (size_t i = 0; i < 2; i++) {
        printf("%s(6, 7) = %d\n", table[i].name, table[i].fn(6, 7));
    }
    return 0;
}
'''

CODE_SHAPES = r'''#include <stdio.h>

typedef struct Shape {
    const char *name;
    int (*area)(const struct Shape *);
} Shape;
typedef struct { Shape base; int w, h; } Rect;
typedef struct { Shape base; int side; } Square;

static int rect_area(const Shape *s)
{ const Rect *r = (const Rect *)s; return r->w * r->h; }
static int square_area(const Shape *s)
{ const Square *q = (const Square *)s; return q->side * q->side; }

int main(void)
{
    Rect r = { { "rect", rect_area }, 3, 4 };
    Square q = { { "square", square_area }, 5 };
    Shape *all[] = { &q.base, (Shape *)&r, &q.base };
    for (int i = 0; i < 3; i++)
        printf("%s %d\n", all[i]->name, all[i]->area(all[i]));
    return 0;
}
'''

CODE_GENERIC = r'''#include <stdio.h>
#include <stdarg.h>

#define type_name(x) _Generic((x), \
    int: "int", double: "double",  \
    char: "char", default: "other")
static int sum_all(int count, ...)
{
    va_list args;
    va_start(args, count);
    int total = 0;
    for (int i = 0; i < count; i++) total += va_arg(args, int);
    va_end(args);
    return total;
}

int main(void)
{
    char c = 'a';
    printf("%s %s %s\n", type_name('a'), type_name(c),
           type_name(c + 1));
    printf("%s %s\n", type_name(1.5f), type_name(2.0));
    printf("%d %d\n", sum_all(3, 10, 20, 30), sum_all(2, 10, 20, 30));
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=30, title='Sıralama ve Çağrı Dağıtımı',
         q='Bu program ne yazdırır?',
         code=CODE_30,
         answer='<pre>-20 -5 7 12 30 \nindex of 12: 3\n8 found: 0\nadd(6, 7) = 13\nmul(6, 7) = 42</pre><p><code>qsort</code> diziyi karşılaştırıcıyla sıralar; <code>bsearch</code> de dizi artık aynı karşılaştırıcıya göre sıralı olduğu için çalışır. Tablo her satırda bir fonksiyon işaretçisi tutar, bu yüzden <code>table[i].fn(6, 7)</code> önce <code>add</code>, sonra <code>mul</code> fonksiyonunu çağırır. İlk satır bir boşlukla biter, çünkü her sayının ardından bir boşluk yazdırılır.</p>'),
    dict(kind='mc', week=30, title='Değişken Sayıda Bağımsız Değişkende Terfi',
         q='<code>f(2, 1.5f, 2.5f)</code> biçiminde çağrılan değişken argümanlı bir fonksiyonun içinde, iki float argüman nasıl okunmalıdır?',
         options=['<code>va_arg(args, float)</code> ile, çünkü çağıranın yazdığı tür budur.',
                  '<code>va_arg(args, double)</code> ile, çünkü <code>...</code> içindeki float, double\'a terfi eder.',
                  '<code>va_arg(args, int)</code> ile, çünkü sayı argümanı gerisinin türünü belirler.',
                  '<code>va_arg(args, long double)</code> ile, çünkü hep en geniş kayan noktalı tür kullanılır.'],
         ok=1,
         why='B: değişken bölümdeki argümanlar varsayılan terfilerden geçer; bu yüzden bir <code>float</code>, <code>double</code> olarak gelir (<code>int</code>\'ten dar olan her şey de <code>int</code> olarak gelir). <code>va_arg</code>\'dan <code>float</code> istemek her zaman yanlıştır ve çalışma zamanında verdiğiniz türü hiçbir şey denetlemez.'),
    dict(kind='mc', title='Bildirimi Okumak',
         q='Hangi bildirim <code>op</code>\'u, <code>int add(int a, int b)</code> fonksiyonunun adresini tutabilen bir değişken yapar?',
         options=['<code>int *op(int, int);</code>',
                  '<code>int (*op)(int, int);</code>',
                  '<code>int (op*)(int, int);</code>',
                  '<code>int *(op)(int, int);</code>'],
         ok=1,
         why="B: sağ-sol kuralına göre parantezler <code>op</code>'un önce bir işaretçi olarak okunmasını zorlar; ardından iki int alan ve int döndüren bir fonksiyon gelir. A, <code>int *</code> döndüren <code>op</code> adlı bir <i>fonksiyon</i> bildirir; D gereksiz parantezlerle aynı şeydir; C ise geçerli bir sözdizimi değildir."),
    dict(kind='mc', title='Ders Kitabı Karşılaştırıcısı',
         q='<code>qsort</code> için bir karşılaştırıcı <code>return *(const int *)a - *(const int *)b;</code> biçiminde yazılmış. Ne ters gidebilir?',
         options=['Hiçbir şey; <code>qsort</code> negatif, sıfır ya da pozitif her sonucu kabul eder.',
                  'Dizi azalan sırada sıralanır, çünkü işlenenler yanlış sırayla alınmıştır.',
                  '<code>INT_MAX</code> ve <code>-1</code> gibi değerlerde çıkarma işlemi taşar.',
                  '<code>qsort</code>\'a verilemez, çünkü tam olarak -1, 0 ya da 1 döndürmez.'],
         ok=2,
         why="C: <code>INT_MAX - (-1)</code> işaretli int'i taşırır ve bu tanımsız davranıştır; uygulamada değer başa sarar ve işaret yanlış çıkar, bu yüzden sıralama diziyi sessizce yanlış dizer. A bir tuzaktır: <code>qsort</code> her işareti kabul eder, ama yalnızca işaret doğruysa. <code>(x &gt; y) - (x &lt; y)</code> aynı üç yönlü cevabı taşabilecek bir aritmetik yapmadan verir."),
    dict(kind='mc', title='Genel Bir Kapta Bayt Aritmetiği',
         q='Genel bir vektör, elemanlarını her biri <code>element_size</code> bayt olmak üzere <code>void *data</code> içinde saklıyor. Taşınabilir C\'de <code>i</code>. elemanın adresini hangi ifade verir?',
         options=['<code>v-&gt;data + i * v-&gt;element_size</code>',
                  '<code>(char *)v-&gt;data + i * v-&gt;element_size</code>',
                  '<code>(int *)v-&gt;data + i * v-&gt;element_size</code>',
                  '<code>&amp;v-&gt;data[i * v-&gt;element_size]</code>'],
         ok=1,
         why="B: <code>void *</code> üzerinde aritmetik standart C değildir, çünkü gösterdiği şeyin boyutu bilinmez; GCC buna yalnızca bir eklenti olarak izin verir (A), bir <code>void *</code>'ı dizinlemek (D) ise hiç izinli değildir. Eleman boyutu tanım gereği 1 olan <code>char *</code>'a çevirmek, kaymanın bayt cinsinden sayılmasını sağlar. C, <code>sizeof(int)</code> ile ölçekler; bu yüzden kayma dört kat fazla olur."),
    dict(kind='output', title='Elle Yazılmış Sanal Metotlar',
         q='Bu program ne yazdırır?',
         code=CODE_SHAPES,
         answer="<pre>square 25\nrect 12\nsquare 25</pre><p>Her nesne, <code>Shape</code> tabanında kendi alan fonksiyonunun işaretçisini taşır; bu yüzden aynı <code>all[i]-&gt;area(all[i])</code> çağrısı <code>square_area</code> ya da <code>rect_area</code> fonksiyonunu çalıştırır. <code>base</code> ilk üye olduğu için <code>&amp;q.base</code> ve <code>(Shape *)&amp;r</code> nesnenin tamamının adresidir; fonksiyonun içinde <code>Square *</code> ya da <code>Rect *</code> türüne geri çevirmek de iyi tanımlıdır.</p>"),
    dict(kind='output', title='Derleme Zamanında Seçilen Türler',
         q='Bu program ne yazdırır?',
         code=CODE_GENERIC,
         answer="<pre>int char int\nother double\n60 30</pre><p>C'de <code>'a'</code> gibi bir karakter sabitinin türü <code>int</code>'tir; bu yüzden <code>int</code> dalını seçer. <code>c</code> değişkeni bir <code>char</code>'dır, ama <code>c + 1</code> ifadesi <code>int</code>'e yükseltilir. <code>1.5f</code> bir <code>float</code>'tır ve onun için bir dal yoktur; bu yüzden <code>default</code> kullanılır. <code>sum_all</code>, sayı argümanının söylediği kadar argüman okur: sayı 2 olunca üçüncü argüman hiç okunmaz ve sonuç 30 olur.</p>"),
    dict(kind='classic', title='İki Anahtarlı Bir Karşılaştırıcı',
         q='<code>typedef struct { char name[16]; int score; } Student;</code> türünden bir diziyi puana göre büyükten küçüğe, eşit puanlarda da ada göre alfabetik sıraya dizen bir <code>qsort</code> karşılaştırıcısı yazın.',
         answer="<pre>static int cmp_student(const void *a, const void *b)\n{\n    const Student *x = a, *y = b;\n    if (x-&gt;score != y-&gt;score) {\n        return (y-&gt;score &gt; x-&gt;score) - (y-&gt;score &lt; x-&gt;score);\n    }\n    return strcmp(x-&gt;name, y-&gt;name);\n}</pre><p><code>const void *</code> parametreler <code>const Student *</code> türüne çevrilir; C'de bunun için tür dönüştürme gerekmez. <code>y</code>'yi <code>x</code> ile karşılaştırmak sırayı tersine çevirir ve azalan puan sırasını verir; karşılaştırma biçimi de çıkarmanın aksine taşamaz. Yalnızca puanlar eşitken <code>strcmp</code> karar verir; böylece eşitlik adlara göre artan sırayla bozulur.</p>"),
    dict(kind='classic', title='bsearch Çevresinde İki Hata',
         q='Aşağıdaki kod 42\'nin dizide olup olmadığını bildirmek için yazılmış. İki hatayı bulun ve düzeltin.',
         code=r'''int values[] = { 90, 42, 7, 15 };
size_t n = sizeof values / sizeof values[0];
int key = 42;
int *found = bsearch(key, values, n, sizeof values[0], compare_int);''',
         answer="<p>Birincisi, anahtar değer olarak geçirilmiştir. <code>bsearch</code>, anahtarın adresini <code>const void *</code> alan karşılaştırıcıya iletir; bu yüzden çağrı <code>bsearch(&amp;key, ...)</code> olmalıdır. Yazıldığı hâliyle ya derlenmez ya da 42'yi bir adres gibi kullanır.</p><p>İkincisi, dizi sıralı değildir. İkili arama yalnızca aynı karşılaştırıcıyla sıralanmış bir dizide çalışır; bu yüzden önce <code>qsort(values, n, sizeof values[0], compare_int);</code> çağrılmalıdır. Sıralı olmayan bir dizide <code>bsearch</code> çökmez, sessizce yanlış cevap verir; bu daha kötüdür.</p>"),
    dict(kind='classic', title='void * Neye Mal Olur',
         q='<code>vector_init(&amp;ints, sizeof(int), 4)</code> ile oluşturulmuş bir vektöre bir <code>double</code> veriliyor: <code>double w = 3.14; vector_push(&amp;ints, &amp;w);</code> Kod uyarısız derleniyor. Ne olur, derleyici neden itiraz etmez ve seçenek olan tasarım nedir?',
         answer="<p><code>vector_push</code> bir <code>const void *</code> alır; her nesne işaretçisi buna sessizce dönüşür ve fonksiyon double'ın içinden <code>element_size</code> bayt, yani bir int boyu kopyalar. Vektörde artık bir double'ın bit düzeninin bir parçasından oluşmuş bir int vardır: yanlış veri, hiçbir tanı iletisi yok.</p><p>Derleyici itiraz edemez, çünkü işaretçi <code>void *</code>'a dönüştüğünde eleman türü silinmiştir; tür denetiminin olmaması, her tür için tek bir gerçekleştirmenin bedelidir. Seçenek, her eleman türü için ayrı, türü belli bir kap üreten bir makrodur: derleyici o zaman her eklemeyi denetler; bedeli okunması zor makrolar ve yinelenen koddur.</p>"),
]
