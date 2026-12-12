# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=4, title='INT_MAX\'in İşaretli Taşması',
         q='32 bitlik ikiye tümleyen <code>int</code> kullanan bir makinede, C standardı <code>INT_MAX + 1</code> ifadesinin çalışma zamanında hesaplanması hakkında ne der?',
         options=['Sonuç, bit örüntüsünün gösterdiği gibi <code>INT_MIN</code>\'e sarar',
                  'Sonuç <code>INT_MAX</code>\'te doyar ve başka bir şey değişmez',
                  'Sonuç gerçekleşime bağlıdır ve derleyici bunu belgelemek zorundadır',
                  'Davranış tanımsızdır; eniyileyici bunun hiç olmadığını varsayabilir'],
         ok=3,
         why='D: işaretli taşma tanımsız davranıştır, sarma değil. Yalnızca işaretsiz aritmetiğin saracağı tanımlıdır. Derleyici işaretli taşmanın hiç olmadığını varsayabildiği için ona dayanan bir sınır denetimini silebilir ve program <code>-O0</code> ile <code>-O2</code>\'de farklı davranabilir.'),

    dict(kind='mc', title='Dört Bitlik Bir Örüntüyü Okumak',
         q='4 bitlik ikiye tümleyen gösterimde basamak değerleri -8, 4, 2 ve 1\'dir. <code>1011</code> örüntüsü hangi değeri gösterir?',
         options=['11; bitler işaretsiz bir sayı olarak okunur',
                  '-3; en üst bit işarettir ve 011 üçtür',
                  '-5; -8 + 2 + 1 eksi beş eder',
                  '-4; bitler ters çevrilir ve bir şey eklenmez'],
         ok=2,
         why='C: ikiye tümleyende en anlamlı bit negatif bir ağırlık taşır; bu yüzden 1011, -8 + 0 + 2 + 1 = -5\'tir. Sağlaması: 5, 0101\'dir; her bit ters çevrilince 1010, bir eklenince 1011 elde edilir. En üst biti yalnızca işaret saymak işaret-büyüklük gösterimidir ve -3 verir; bütün bitleri işaretsiz okumak 11 verir.'),

    dict(kind='mc', title='Baştaki Sıfır',
         q='<code>int minutes = 08;</code> bildirimine ne olur?',
         options=['Derlenir ve <code>minutes</code> 8 değerini tutar',
                  'Derlenir ve <code>minutes</code> 10 değerini tutar',
                  'Derlenmez; 8 sekizlik bir basamak değildir',
                  'Bir uyarıyla derlenir ve değer 0 olur'],
         ok=2,
         why='C: C\'de 0 ile başlayan bir tam sayı sabiti sekizliktir ve sekizlik basamaklar 0\'dan 7\'ye kadardır; bu yüzden <code>08</code> geçerli bir sabit değildir ve derleyici onu reddeder. Sekizlikte geçerli bir basamakla yanlış sessiz kalır: <code>012</code> derlenir ve on anlamına gelir. Onluk sabitler sıfırla doldurulmamalıdır.'),

    dict(kind='mc', title='Düz char İşaretli mi',
         q='Bir program 200 bayt değerini düz bir <code>char</code>\'da saklıyor ve sonra <code>if (c &gt; 127)</code> sınamasını yapıyor. Bu kod x86 Linux\'ta ve ARM Linux\'ta neden farklı davranır?',
         options=['Düz <code>char</code>\'ın işaretli olup olmadığı gerçekleştirime bağlıdır',
                  'ARM işaret-büyüklük, x86 ise ikiye tümleyen gösterimini kullanır',
                  'ARM\'de <code>char</code> 16 bit genişliktedir, bu yüzden 200 her zaman sığar',
                  'x86, 200\'ü bir <code>char</code>\'a yazarken 127\'ye indirir'],
         ok=0,
         why='A: düz <code>char</code> x86 Linux\'ta işaretlidir; 200 negatif bir değere dönüşür ve sınama yanlış olur. ARM Linux\'ta ise işaretsizdir; değer 200 olarak kalır ve sınama doğru olur. İkisi de 8 bitlik bayt ve ikiye tümleyen kullanır. Bayt değerleri için <code>unsigned char</code> kullanılmalı, düz <code>char</code> metne bırakılmalıdır.'),

    dict(kind='output', title='Bir Sayıyı Yazmanın Dört Yolu',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("%d %d %d\n", 012, 0x1F, 0x3A);
    printf("%o %X %x\n", 64u, 255u, 3054u);
    printf("%d\n", 0x10 + 010 + 10);
    printf("%#x %#o\n", 255u, 8u);
    return 0;
}''',
         answer='<pre>10 31 58\n100 FF bee\n34\n0xff 010</pre><p>Baştaki <code>0</code> sekizlik demektir; <code>012</code>, 8 + 2 = 10\'dur. <code>0x1F</code>, 16 + 15 = 31; <code>0x3A</code>, 48 + 10 = 58\'dir. <code>%o</code>, <code>%X</code> ve <code>%x</code> aynı değerleri sekizlik, büyük harfli onaltılık ve küçük harfli onaltılık olarak yazar: 64 sekizlikte 100\'dür, 3054 ise <code>bee</code>\'dir. Üçüncü satır 16, 8 ve 10\'u toplar. <code>#</code> bayrağı tabanı gösteren öneki ekler.</p>'),

    dict(kind='output', title='Karakterler Sayıdır',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("%d %d %d\n", 'A', 'a', '0');
    printf("%c %d %d %c\n", 'A' + 1, '7' - '0', 'a' - 'A', 'q' - 32);
    unsigned char u = 255;
    u = u + 1;
    printf("%d\n", u);
    unsigned char n = (unsigned char)-13;
    printf("%d\n", n);
    return 0;
}''',
         answer='<pre>65 97 48\nB 7 32 Q\n0\n243</pre><p>Bir karakter sabiti küçük bir tam sayıdır: ASCII\'de <code>\'A\'</code> 65, <code>\'a\'</code> 97, <code>\'0\'</code> 48\'dir. Bu yüzden <code>\'A\' + 1</code> 66\'dır ve <code>%c</code> ile B olarak yazılır; <code>\'7\' - \'0\'</code> rakamın değeri olan 7\'yi verir; büyük ve küçük harfler arasında 32 fark vardır, bu yüzden <code>\'q\' - 32</code> Q\'dur. İşaretsiz aritmetik sarar: 256, 8 bite sığmaz ve 0 olur. -13\'ü <code>unsigned char</code>\'a dönüştürmek 256 - 13 = 243 verir; bunun bitleri -13\'ün ikiye tümleyen örüntüsüdür.</p>'),

    dict(kind='output', title='Sekiz Bitte İkiye Tümleyen',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static void bits8(unsigned char v)
{
    for (int bit = 7; bit >= 0; bit--) {
        putchar(((v >> bit) & 1) ? '1' : '0');
    }
    putchar('\n');
}

int main(void)
{
    bits8(13);
    bits8((unsigned char)-13);
    bits8(0x3A);
    bits8((unsigned char)-1);
    return 0;
}''',
         answer='<pre>00001101\n11110011\n00111010\n11111111</pre><p>13, 8 + 4 + 1\'dir. -13 için 00001101\'in her biti ters çevrilir (11110010) ve bir eklenir: 11110011. Bir onaltılık basamak tam dört bittir; bu yüzden <code>0x3A</code>, 0011\'in ardından 1010\'dur. İkiye tümleyende -1\'in bütün bitleri 1\'dir. Fonksiyon, her biti 0. konuma kaydırıp maskeleyerek önce en anlamlı biti yazar.</p>'),

    dict(kind='classic', title='Neden Onaltılık',
         q='Sistem programcılarının neden 200 yerine <code>0xC8</code> yazdığını açıklayın. <code>0xC8</code>\'i ikiliye ve onluğa çevirin; onluk 45\'i de art arda bölme yöntemiyle ikiliye çevirin.',
         answer='<p>On altı, ikinin dördüncü kuvvetidir; bu yüzden bir onaltılık basamak tam dört bittir ve bir bayt her zaman tam iki onaltılık basamaktır. Onaltılık bir sabit, bir bakışta bit örüntüsü olarak okunabilir; onluk sayıların bitlerle böyle bir hizası yoktur.</p><p><code>0xC8</code>: C, 1100; 8, 1000\'dir; bayt 1100 1000 olur. Onlukta 12 * 16 + 8 = 200\'dür.</p><p>45 ikiye art arda bölünür: 45 / 2 = 22 k1, 22 / 2 = 11 k0, 11 / 2 = 5 k1, 5 / 2 = 2 k1, 2 / 2 = 1 k0, 1 / 2 = 0 k1. Kalanlar sondan başa okunursa 101101 elde edilir; bu 32 + 8 + 4 + 1 = 45\'tir.</p>'),

    dict(kind='classic', title='İkiye Tümleyende İşaret Değiştirmek',
         q='6 ve -6\'yı, işaret değiştirme kuralını göstererek 8 bitlik ikiye tümleyen örüntüleri olarak yazın. Ardından ikiye tümleyeni işaret-büyüklük gösterimine üstün kılan iki özelliği söyleyin ve <code>INT_MAX + 1</code> işleminin neden yine de <code>INT_MIN</code> vereceğine güvenilemeyeceğini açıklayın.',
         answer='<p>6, 0000 0110\'dur. Her bit ters çevrilir: 1111 1001; bir eklenir: 1111 1010. Basamak değerleriyle sağlaması: -128 + 64 + 32 + 16 + 8 + 2 = -6.</p><p>İkiye tümleyende tek bir sıfır vardır; işaret-büyüklük gösteriminde ise iki sıfır vardır (0000 0000 ve 1000 0000). Ayrıca toplama ve çıkarma, işaretli ve işaretsiz değerler için aynı toplayıcı devresiyle, işaretlere göre özel bir durum olmadan yapılır. Seçimi daha basit donanım belirledi; C23\'ten bu yana standardın izin verdiği tek gösterim ikiye tümleyendir.</p><p><code>INT_MAX + 1</code>\'in bit örüntüsü <code>INT_MIN</code> olurdu, ama C\'de işaretli taşma tanımsız davranıştır. Derleyici bunun hiç olmadığını varsayıp buna göre en iyileme yapabilir; bu yüzden sonuç en iyileme düzeyiyle değişebilir. Sarması tanımlı olan yalnızca işaretsiz aritmetiktir.</p>'),

    dict(kind='classic', title='0.1 + 0.2 Neden 0.3 Değil',
         q='<code>0.1 + 0.2 == 0.3</code> yanlış sonucunu verir. Bunu ikili gösterimle açıklayın, bunun C\'nin bir kusuru olup olmadığını söyleyin ve iki <code>double</code> değerin bunun yerine nasıl karşılaştırılması gerektiğini belirtin. NaN\'ın bir karşılaştırmadaki özelliği nedir?',
         answer='<p>Onda bir ikili sistemde 0.000110011001100... biçiminde sonsuza dek yinelenir; tıpkı üçte birin onlukta 0.333... olması gibi. Bir <code>double</code> kesir için 52 bit tutar; bu yüzden 0.1, 0.2 ve 0.3\'ün her biri gösterilebilen en yakın değer olarak saklanır. 0.1 ile 0.2\'nin yuvarlama hataları birbirini götürmez ve toplamları, saklanan 0.3\'ten biraz farklı bir değerdir (yeterli basamakla yazdırıldığında 0.30000000000000004).</p><p>Bu C\'nin bir kusuru değildir: IEEE 754 double kullanan her dil aynı biçimde davranır. <code>==</code> yerine bir toleransla karşılaştırılmalıdır, örneğin <code>fabs(a - b) &lt; tolerance</code>; değerlerle birlikte ölçeklenen bir toleransın nasıl seçileceği 7. haftada gösterilir.</p><p><code>0.0 / 0.0</code> gibi bir işlemin sonucu olan NaN hiçbir şeye, kendisine bile eşit değildir; bu yüzden <code>x != x</code> ancak ve ancak <code>x</code> NaN olduğunda doğrudur.</p>'),
]
