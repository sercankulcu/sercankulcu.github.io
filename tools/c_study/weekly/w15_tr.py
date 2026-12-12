# Programming with C, week 15 study questions (Turkish).
# The first 2 come unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=15,
        title='İşaretçilerle Geriye Döngü',
        q='Bir programcı bir diziyi aşağıdaki döngüyle sondan başa doğru dolaşıyor. Bu döngüde ne yanlış?',
        code='for (const int *q = values + n - 1; q >= values; q--) {\n    printf("%d ", *q);\n}',
        options=['Son azaltma values - 1 üretir, yani dizinin öncesini gösteren bir işaretçi: tanımsız davranış',
 'Döngünün ilk turunda dizinin sonundan bir eleman ötesini okur ve sınırı aşar',
 'Aynı dizideki işaretçiler &gt;= işleciyle karşılaştırılamaz, yalnızca == ile karşılaştırılabilir',
 'values[0] elemanına hiç uğramaz, çünkü koşul q değeri values olur olmaz döngüyü durdurur'],
        ok=0,
        why="A: İlk elemandan önceki adresi gösteren bir işaretçi oluşturmak, hiç içeriğine erişilmese bile tanımsız davranıştır. Güvenli biçim <code>q = values + n; while (q &gt; values) { q--; ... }</code> şeklindedir. B yanlıştır (okunan ilk eleman values[n-1]'dir), C yanlıştır (aynı dizi içinde &lt; ve &gt;= kullanılabilir) ve D yanlıştır (values[0] ziyaret edilir).",
    ),

    dict(
        kind='output',
        week=15,
        title='İşaretçi Çıkarma ve Adımlar',
        q='Bu program ne yazdırır?',
        code='#include <stdio.h>\n#include <stddef.h>\n\nint main(void)\n{\n    int v[6] = { 5, 10, 15, 20, 25, 30 };\n    int *p = v + 1;\n    int *q = v + 5;\n    ptrdiff_t d = q - p;\n\n    printf("%td\\n", d);\n    printf("%d %d\\n", *(p + 2), p[3]);\n    p += 2;\n    printf("%d %td\\n", *p, p - v);\n    const int *r = v + 6;\n    while (r > v) {\n        r--;\n        printf("%d ", *r);\n    }\n    putchar(\'\\n\');\n    return 0;\n}\n',
        answer="<pre>4\n20 25\n20 3\n30 25 20 15 10 5 \n</pre><p>İşaretçi çıkarma bayt değil eleman sayar, bu yüzden q - p değeri 4'tür. <code>p[3]</code> ifadesi <code>*(p + 3)</code> demektir ve v[4]'e karşılık gelir. <code>p += 2</code> işleminden sonra işaretçi v[3]'tedir; değer 20, v'ye uzaklık ise 3'tür. Geri sayım döngüsü dizinin öncesinde bir adres oluşturmaz.</p>",
    ),

    dict(kind='mc', title='Bir Adımın Anlamı',
         q='<code>double d[4];</code>, <code>double *p = d;</code> ve <code>char *c = (char *)d;</code> verildiğinde <code>p + 1</code> ve <code>c + 1</code> için hangi ifade doğrudur?',
         options=['p + 1, d\'den sizeof(double) bayt ileridedir; c + 1 ise yalnızca bir bayt ileride',
                  'İkisi de d\'den tam bir bayt ileridedir, çünkü adresler tek tek baytları sayar',
                  'İkisi de d\'den sizeof(double) bayt ileridedir, çünkü aynı diziyi gösterirler',
                  'p + 1 geçerlidir, ama c bir char dizisini göstermediği için c + 1 tanımsızdır'],
         ok=0,
         why='A: İşaretçi aritmetiği gösterilen türün elemanlarını sayar; adımın büyüklüğünü işaretçinin türü belirler. <code>double *</code> <code>sizeof(double)</code> kadar, <code>char *</code> ise tanım gereği 1 bayt ilerler. B ölçeklemeyi görmezden gelir, C nesneyle işaretçi türünü karıştırır. D yanlıştır: her nesneye <code>char *</code> üzerinden bakılabilir; bayt uzaklıkları da tam olarak böyle ölçülür.'),

    dict(kind='mc', title='Oluşturulamayan İşaretçi',
         q='<code>int a[5];</code> ve <code>int *p = a;</code> için hangi ifade, değeri belleği okumak için hiç kullanılmasa bile tanımsız davranıştır?',
         options=['<code>p + 5</code>, a[4]\'ün hemen arkasındaki konumu gösteren işaretçi',
                  '<code>p + 6</code>, a[4]\'ün iki konum ötesini gösteren bir işaretçi',
                  '<code>&amp;a[4] - p</code>, a[0] ile a[4] arasındaki eleman uzaklığı',
                  '<code>p + 5 == a + 5</code>, iki bitiş işaretçisinin karşılaştırması'],
         ok=1,
         why='B: Aritmetik yalnızca dizinin içinde ve son elemanın bir ötesinde tanımlıdır. <code>p + 5</code> bu son elemanın bir ötesini gösteren işaretçidir: oluşturulabilir ve karşılaştırılabilir, ama içeriğine erişilemez. <code>p + 6</code> bu sınırın dışındadır ve yalnızca hesaplanması bile tanımsızdır. C aynı dizi içinde sıradan bir çıkarmadır (sonuç 4), D ise iki geçerli işaretçiyi karşılaştırır.'),

    dict(kind='mc', title='Beş Elemanlı Diziye İşaretçi',
         q='Hangi bildirim <code>a</code>\'yı beş <code>int</code>\'lik bir diziyi gösteren tek bir işaretçi yapar?',
         options=['<code>int *a[5];</code>',
                  '<code>int (*a)[5];</code>',
                  '<code>int *(a[5]);</code>',
                  '<code>int (a*)[5];</code>'],
         ok=1,
         why='B: Köşeli parantez yıldızdan daha sıkı bağlanır; <code>a</code>\'nın önce işaretçi olması için parantez gerekir, ardından <code>[5]</code> neyi gösterdiğini söyler. A ile C aynı türdür: beş <code>int *</code>\'lik bir dizi. D geçerli bir sözdizimi bile değildir.'),

    dict(kind='output', title='Dizgide İşaretçiyle Yürümek',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stddef.h>

static size_t count_char(const char *s, char c)
{
    size_t n = 0;
    for (; *s != '\0'; s++) {
        if (*s == c)
            n++;
    }
    return n;
}

int main(void)
{
    const char *text = "banana split";
    const char *p = text;
    while (*p != ' ') {
        p++;
    }
    printf("%td [%s]\n", p - text, p + 1);
    printf("%zu\n", count_char(text, 'a'));
    printf("%c%c\n", *(text + 2), 3[text]);
    return 0;
}
''',
         answer='<pre>6 [split]\n3\nna\n</pre><p>Döngü <code>p</code> boşluğun üzerindeyken durur; bu konum başlangıçtan altı karakter ileridedir ve <code>p + 1</code> "split" dizgisidir. <code>count_char</code> işaretçinin kendi kopyasını ilerletir, bu yüzden çağırandaki <code>text</code> değişmez; "banana" içinde üç tane a vardır. <code>*(text + 2)</code> ifadesi <code>text[2]</code> demektir; <code>3[text]</code> ise <code>*(3 + text)</code>, yani <code>text[3]</code> ile aynıdır. İndeksleme toplama olarak tanımlandığı için geçerlidir, ama asla böyle yazılmamalıdır.</p>'),

    dict(kind='output', title='İşaretçi Dizileri ve İşaretçiye İşaretçi',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <string.h>

int main(void)
{
    const char *names[] = { "Ada", "Dennis", "Ken" };
    const char **pp = names;
    size_t n = sizeof names / sizeof names[0];

    printf("%zu\n", n);
    pp++;
    printf("%s %c\n", *pp, **pp);
    printf("%c\n", (*pp)[3]);
    printf("%zu\n", strlen(pp[1]));

    int value = 7;
    int *p = &value;
    int **q = &p;
    **q += 5;
    printf("%d\n", value);
    return 0;
}
''',
         answer='<pre>3\nDennis D\nn\n3\n12\n</pre><p><code>names</code> üç işaretçi tutar; dizgilerin uzunluğu ne olursa olsun sayı 3\'tür. <code>pp++</code> işleminden sonra <code>*pp</code> "Dennis"i gösteren işaretçi, <code>**pp</code> ise onun ilk karakteridir. <code>(*pp)[3]</code> "Dennis"in dördüncü karakteridir; <code>pp[1]</code> dizinin sonraki elemanı olan "Ken"dir. <code>**q</code> iki işaretçiyi izleyerek <code>value</code>\'ya ulaşır; toplama onu 12 yapar.</p>'),

    dict(kind='classic', title='Sınırların İçinde Kalan Ters Döngü',
         q='Elemanları sondan başa doğru bir işaretçiyle yazdıran ve <code>values</code>\'tan önceki bir adresi hiç oluşturmayan <code>void print_backwards(const int *values, size_t n)</code> fonksiyonunu yazın. <code>for (q = values + n - 1; q &gt;= values; q--)</code> döngüsünün çoğu zaman çalışmasına rağmen neden yanlış olduğunu açıklayın.',
         code=r'''void print_backwards(const int *values, size_t n);''',
         answer='<pre>void print_backwards(const int *values, size_t n)\n{\n    const int *q = values + n;      /* one past the end: legal */\n    while (q &gt; values) {\n        q--;\n        printf("%d ", *q);\n    }\n    putchar(\'\\n\');\n}</pre><p>İşaretçi, oluşturulması geçerli olan son elemanın bir ötesinden başlar. Yalnızca hâlâ <code>values</code>\'tan büyük olduğu sınandıktan sonra azaltılır; bu yüzden aldığı en küçük adres <code>values</code>\'un kendisidir.</p><p>Akla ilk gelen döngü doğru elemanları okur, ama son <code>q--</code> işlemi sınama başarısız olmadan önce <code>values - 1</code> adresini hesaplar. Bir dizinin başlangıcından önceki bir işaretçiyi oluşturmak, içeriğine hiç erişilmese bile tanımsız davranıştır. Sanitizer bunu bildirmez, sıradan makineler de çökmez; bu yüzden kuralın test ederek değil, bilerek uygulanması gerekir. (Fonksiyon <code>n == 0</code> durumunu da doğru işler: döngü gövdesi hiç çalışmaz.)</p>'),

    dict(kind='classic', title='ptrdiff_t Neden İşaretli',
         q='Aynı <code>int</code> dizisini gösteren iki işaretçi için <code>end - start</code> ne verir, türü nedir ve bu tür neden <code>size_t</code> değil de işaretli bir türdür? Nasıl yazdırılır?',
         answer='<p>İki işaretçi arasındaki bayt sayısını değil, eleman sayısını verir: 4 baytlık <code>int</code> kullanan bir makinede adresler 12 bayt farklı olsa da <code>&amp;v[4] - &amp;v[1]</code> ifadesinin sonucu 3\'tür.</p><p>Türü <code>&lt;stddef.h&gt;</code> başlığındaki <code>ptrdiff_t</code>\'dir. İşaretlidir, çünkü fark negatif olabilir (<code>start - end</code> -3\'tür) ve işaretsiz <code>size_t</code> bunu gösteremez. <code>%td</code> ile yazdırılır; <code>%d</code> 64 bitlik sistemlerde biçim uyumsuzluğudur.</p><p>Çıkarma yalnızca iki işaretçi de aynı diziyi (ya da son elemanın bir ötesini) gösterdiğinde tanımlıdır. İki ayrı nesneyi gösteren işaretçileri çıkarmak tanımsızdır.</p>'),

    dict(kind='classic', title='Hatayı Bulun: Yürütülen İşaretçi',
         q='Bu fonksiyon bir dizginin büyük harfli kopyasını oluşturuyor. Doğru metni yazdırıyor, ama program <code>free</code> satırında sonlanıyor ya da heap\'i bozuyor. Hatayı bulun ve düzeltin.',
         code=r'''void shout(const char *msg)
{
    char *s = malloc(strlen(msg) + 1);
    if (s == NULL) return;
    strcpy(s, msg);
    while (*s != '\0') {
        *s = (char)toupper((unsigned char)*s);
        s++;
    }
    printf("%s\n", s - strlen(msg));
    free(s);
}''',
         answer='<p>Döngü <code>s</code>\'nin kendisini ilerletir; <code>free(s)</code> çalıştığında <code>s</code> bloğun başını değil, sonlandırıcıyı gösterir. <code>free</code>\'ye yalnızca <code>malloc</code>\'un döndürdüğü işaretçinin tam kendisi verilebilir; başka her şey geçersiz free\'dir. <code>printf</code> yalnızca başlangıcı çıkarma yaparak yeniden hesapladığı için doğru çalışır.</p><p>Asıl işaretçiyi saklayın ve bir kopyasını yürütün:</p><pre>char *s = malloc(strlen(msg) + 1);\nif (s == NULL) return;\nstrcpy(s, msg);\nfor (char *q = s; *q != \'\\0\'; q++) {\n    *q = (char)toupper((unsigned char)*q);\n}\nprintf("%s\\n", s);\nfree(s);</pre><p><code>toupper</code>\'dan önceki <code>unsigned char</code> dönüşümü zaten doğrudur ve kalmalıdır: <code>&lt;ctype.h&gt;</code> fonksiyonlarına negatif bir <code>char</code> vermek tanımsızdır.</p>'),
]
