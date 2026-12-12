# -*- coding: utf-8 -*-
QUESTIONS = [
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

    dict(kind='mc', title='Koşul İçinde Atama',
         q='<code>x</code> 2 iken <code>if (x = 5) puts("five");</code> ne yapar?',
         options=['Hiçbir şey yazdırmaz, çünkü 2, 5\'e eşit değildir',
                  '<code>x</code>\'e 5 atar ve her seferinde "five" yazdırır',
                  'Derlenmez, çünkü orada <code>=</code> kullanılamaz',
                  'Karşılaştırır, eşitse <code>x</code>\'e 5 atar'],
         ok=1,
         why='B: <code>=</code> atamadır ve atama, değeri atanan değer olan bir ifadedir. Koşul <code>x</code>\'e 5 yazar, sonra 5\'i sınar; 5 sıfırdan farklı olduğu için koşul her çalıştırmada doğrudur. Kod geçerlidir; <code>-Wall</code> "suggest parentheses around assignment used as truth value" uyarısını verir. Karşılaştırma işleci <code>==</code>\'dir.'),

    dict(kind='mc', title='Tek Sayı Sınaması',
         q='Hangi sınama, negatifler dahil her <code>int</code> değeri için <code>n</code>\'nin tek olduğunu doğru bildirir?',
         options=['<code>n % 2 == 1</code>',
                  '<code>n % 2 != 0</code>',
                  '<code>n / 2 == 1</code>',
                  '<code>n % 2 &gt; 0</code>'],
         ok=1,
         why='B: C\'de kalan, bölünenin işaretini alır; bu yüzden <code>-7 % 2</code> 1 değil -1\'dir. <code>== 1</code> ve <code>&gt; 0</code> sınamaları -7\'yi çift sayar. <code>!= 0</code> hem 1 hem -1 için doğrudur. <code>n / 2 == 1</code> ise yalnızca 2 ve 3 için doğrudur.'),

    dict(kind='mc', title='Tek İfadede İki Artırma',
         q='C standardı <code>int a = i++ + i++;</code> hakkında ne der?',
         options=['İyi tanımlıdır: <code>a</code> eski <code>i</code>\'nin iki katıdır, <code>i</code> 2 artar',
                  'Belirtilmemiştir: derleyicinin seçtiği, izin verilen iki sonuçtan biridir',
                  'Tanımsızdır: <code>i</code> arada sıra noktası olmadan iki kez değiştirilir',
                  'Derleme hatasıdır: aynı değişken bir ifadede iki kez geçemez'],
         ok=2,
         why='C: aynı nesneyi tek bir ifadede, arada bir sıra noktası olmadan iki kez değiştirmek tanımsız davranıştır. Standart izin verilen sonuçları sıralamaz; bütün gereklilikleri kaldırır, bu yüzden her çıktı olasıdır. <code>f() + g()</code>\'deki çağrı sırası gibi belirtilmemiş davranış daha hafif bir kategoridir. Çözüm, her deyimde tek bir yan etkidir. GCC <code>-Wsequence-point</code> ile uyarır.'),

    dict(kind='output', title='Öncelik ve Birleşme Yönü',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int a, b;
    a = b = 7;
    printf("%d %d\n", a, b);
    int x = 3 < 5;
    printf("%d\n", x);
    printf("%d %d %d\n", 2 + 3 * 4 - 1, 20 / 4 / 2, 20 / (4 / 2));
    printf("%d %d\n", 100 - 10 % 3, -10 % 3);
    printf("%d %d %d\n", !0, !5, !!5);
    return 0;
}''',
         answer='<pre>7 7\n1\n13 2 10\n99 -1\n1 0 1</pre><p>Atama sağdan sola gruplanır; <code>a = b = 7</code>, <code>a = (b = 7)</code> demektir. Atama karşılaştırmadan daha zayıf bağlanır; bu yüzden <code>x = 3 &lt; 5</code> karşılaştırmanın sonucu olan 1\'i saklar. <code>*</code>, <code>+</code> ve <code>-</code>\'den güçlü bağlanır: 2 + 12 - 1 = 13. <code>/</code> soldan sağa birleşir: <code>(20 / 4) / 2</code> 2\'dir, parantezli biçim ise 20 / 2 = 10 verir. <code>%</code>, <code>*</code> ile aynı önceliktedir; bu yüzden 100 - 1 = 99 olur. <code>-10 % 3</code> ise -1\'dir, çünkü kalan bölünenin işaretini alır. <code>!</code> sıfır için 1, diğer her değer için 0 verir.</p>'),

    dict(kind='output', title='Bileşik Atama Bir Kez Değerlendirir',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static int counter = 0;
static int next_index(void)
{
    return counter++;
}

int main(void)
{
    int arr[3] = {0};
    arr[next_index()] += 5;
    arr[next_index()] += 7;
    printf("%d %d %d counter=%d\n", arr[0], arr[1], arr[2], counter);
    int t = 10;
    t += 5;
    t *= 2;
    t %= 7;
    t -= 1;
    printf("%d\n", t);
    int k = 5;
    int m = k-- - 1;
    printf("%d %d\n", k, m);
    return 0;
}''',
         answer='<pre>5 7 0 counter=2\n1\n4 4</pre><p><code>arr[next_index()] += 5</code> ifadesinde sol işlenen bir kez değerlendirilir; bu yüzden her deyim <code>next_index</code>\'i tam bir kez çağırır: ilki 0, ikincisi 1 döndürür. Uzun biçimde <code>arr[next_index()] = arr[next_index()] + 5</code> yazılsaydı fonksiyon iki kez çağrılırdı. <code>t</code> sırasıyla 15, 30, 30 % 7 = 2 ve 1 olur. <code>k--</code> eski değer olan 5\'i verir; bu yüzden <code>m</code> 5 - 1 = 4 olur, ardından <code>k</code> da 4\'tür.</p>'),

    dict(kind='classic', title='Öncelik Değerlendirme Sırası Değildir',
         q='Öncelik ile değerlendirme sırası arasındaki farkı <code>f() + g() * h()</code> üzerinden açıklayın. Burada öncelik neyi garanti eder, ne derleyiciye bırakılır ve çağrı sırası önemliyse kod nasıl yazılmalıdır?',
         answer='<p>Öncelik gruplamayı, yani hangi işlenenin hangi işlece ait olduğunu belirler: ifade <code>f() + (g() * h())</code> anlamına gelir; <code>g</code> ile <code>h</code>\'nin sonuçlarının çarpımı <code>f</code>\'nin sonucuna eklenir. Değer bellidir.</p><p>Değerlendirme sırası ise her işlenenin ne zaman hesaplandığını belirler. C üç fonksiyonun hangi sırayla çağrılacağını söylemez; derleyici önce <code>h</code>\'yi, en son <code>f</code>\'yi çağırabilir ve başka bir en iyileme düzeyinde farklı bir sıra seçebilir. Bu belirtilmemiş davranıştır. Fonksiyonlar bir şey yazdırıyorsa, ortak bir değişkeni değiştiriyorsa ya da girdi okuyorsa programın davranışı değişebilir.</p><p>Sıra önemliyse ayrı deyimlerle açık hâle getirilmelidir, çünkü her <code>;</code> bir sıra noktasıdır:</p><pre>int a = f();\nint b = g();\nint c = h();\nint result = a + b * c;</pre><p>Bir ifadenin içinde sırayı belirleyenler yalnızca <code>&amp;&amp;</code>, <code>||</code>, <code>?:</code> ve virgül işlecidir.</p>'),

    dict(kind='classic', title='Koruma Önce Gelmelidir',
         q='<code>divisor</code> 0 olabiliyorsa bu iki koşuldan hangisi güvenlidir, neden? Onu güvenli kılan dil kuralını söyleyin ve aynı kalıbı <code>NULL</code> olabilen bir <code>p</code> işaretçisi için gösterin.',
         code=r'''if (total / divisor > 10 && divisor != 0) { ... }   /* A */
if (divisor != 0 && total / divisor > 10) { ... }   /* B */''',
         answer='<p>B güvenlidir, A değildir. <code>&amp;&amp;</code> önce sol işlenenini değerlendirir; sol işlenen yanlışsa sağ işlenen hiç değerlendirilmez. Bu kısa devre değerlendirme standardın zorunlu kıldığı bir kuraldır, bir en iyileme değildir. B\'de <code>divisor</code> 0 iken <code>divisor != 0</code> sınaması yanlıştır ve bölme hiç yapılmaz. A\'da ise önce bölme gelir; tanımsız davranış olan ve programı tipik olarak çökerten sıfıra tam sayı bölmesi, denetimden önce gerçekleşir.</p><p>Aynı kural işaretçileri korur: <code>if (p != NULL &amp;&amp; p-&gt;count &gt; 0)</code>, <code>p</code>\'yi yalnızca boş değilse izler. <code>||</code> ters yönde kısa devre yapar: sağ işleneni yalnızca sol işlenen yanlışsa çalışır.</p>'),

    dict(kind='classic', title='Tanımsız Davranış Olmadan Yeniden Yazmak',
         q='Aşağıdaki satırların her birinde tanımsız davranış var. Birinin nedenini açıklayın, sonra üçünü de amaçlanan anlam tanımlı olacak biçimde yeniden yazın: <code>i</code>\'nin artırmadan önceki ve sonraki değerini yazdırmak, eski <code>i</code>\'yi artırmadan önce <code>i</code> dizinine yazmak ve <code>i</code>\'nin art arda iki değerini toplamak.',
         code=r'''printf("%d %d\n", i++, i);
arr[i] = i++;
int a = i++ + i++;''',
         answer='<p><code>arr[i] = i++;</code> ifadesi hem <code>i</code>\'yi değiştirir (<code>i++</code>) hem de onu başka bir amaçla (dizin olarak) okur; ikisinin arasında bir sıra noktası yoktur. Standart böyle bir koda hiçbir gereklilik koymaz; dizin eski değer, yeni değer ya da başka herhangi bir şey olabilir. Diğer iki satırda da aynı sorun vardır; bir fonksiyon çağrısında argümanlar belirtilmemiş bir sırayla ve aralarında sıralama olmadan değerlendirilir.</p><p>Her yan etki kendi deyimine konmalıdır:</p><pre>int old = i;\ni++;\nprintf("%d %d\\n", old, i);\n\narr[i] = i;\ni++;\n\nint a = i;\ni++;\na += i;\ni++;</pre><p>Her <code>;</code> bir tam ifadeyi bitirir; böylece her okuma ve yazma tanımlı bir sırayla gerçekleşir. Derleyicinin ürettiği kod aynı hızdadır.</p>'),
]
