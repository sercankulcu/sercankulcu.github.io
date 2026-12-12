# Hafta 34 çalışma soruları: Başarım ve Bellek Düzeni (Türkçe sürüm).
# Kod ve program çıktıları İngilizce sürümle aynıdır.

CODE_LINES = r'''#include <stdio.h>

#define ROWS 4
#define COLS 16
#define LINE 64           /* bytes per cache line */
#define ELEM 4            /* bytes per element */
static int fetches = 0;
static long last = -1;    /* the one line this "cache" holds */
static void touch(int r, int c)
{
    long line = (long)(r * COLS + c) * ELEM / LINE;
    if (line != last) { fetches++; last = line; }
}

int main(void)
{
    for (int r = 0; r < ROWS; r++)
        for (int c = 0; c < COLS; c++) touch(r, c);
    printf("row-outer:    %d fetches\n", fetches);
    fetches = 0;  last = -1;
    for (int c = 0; c < COLS; c++)
        for (int r = 0; r < ROWS; r++) touch(r, c);
    printf("column-outer: %d fetches\n", fetches);
    return 0;
}
'''

CODE_AMDAHL = r'''#include <stdio.h>

/* overall speed-up when a fraction `part` of the run time
   is made `speedup` times faster */
static double amdahl(double part, double speedup)
{
    return 1.0 / ((1.0 - part) + part / speedup);
}

int main(void)
{
    printf("%.2f\n", amdahl(0.05, 2.0));
    printf("%.2f\n", amdahl(0.80, 2.0));
    printf("%.2f\n", amdahl(0.80, 4.0));
    printf("%.2f\n", amdahl(0.80, 1e9));
    return 0;
}
'''

CODE_MINIMUM = r'''#include <stdio.h>

int main(void)
{
    /* five timings of the same function, in milliseconds */
    double t[] = { 131.0, 118.0, 122.0, 240.0, 119.0 };
    double min = t[0], sum = 0.0;
    for (int i = 0; i < 5; i++) {
        sum += t[i];
        if (t[i] < min) min = t[i];
    }
    printf("mean %.1f ms\n", sum / 5);
    printf("min  %.1f ms\n", min);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=34, title='Döngü Sırası ve Önbellek Satırları',
         q='Bir program büyük bir <code>int m[ROWS][COLS]</code> dizisinin her elemanını iki kez topluyor: bir kez satır dizini dış döngüdeyken, bir kez de sütun dizini dış döngüdeyken. İkisi de aynı toplamı verir. Hangi ifade doğrudur?',
         options=['İki döngünün maliyeti aynıdır, çünkü toplama sayısı ve büyük O aynıdır.',
                  'Sütun dış döngülü olan daha hızlıdır, çünkü derleyici onu vektörleştirilmiş bir döngüye çevirir.',
                  'Satır dış döngülü olan daha hızlıdır, çünkü belleği sırayla okur ve önbellek satırını kullanır.',
                  'Satır dış döngülü olan daha hızlıdır, çünkü ötekinden daha az toplama işlemi yapar.'],
         ok=2,
         why='C: C dizileri satır satır saklar ve donanım yaklaşık 64 baytlık önbellek satırlarının tamamını getirir. Satır dış döngülü olan, getirilen her satırdaki bütün int\'leri kullanır ve önceden getirici (prefetcher) de yardımcı olur; sütun dış döngülü olan ise her adımda bir satır boyu atlar. İşlem sayısı aynıdır, ama önbellek ıskalama sayısı aynı değildir.'),
    dict(kind='mc', title='Hangi Derleme Ölçülmeli',
         q="Bir öğrenci bir fonksiyonun iki sürümünü varsayılan hata ayıklama derlemesinde (<code>-O0 -g</code>) ölçüyor ve B sürümünü %30 daha hızlı buluyor. Bu sonucun sorunu nedir?",
         options=["Hiçbiri; iki sürüm arasındaki göreli fark her düzeyde aynıdır.",
                  "<code>-g</code> bayrağı, önce çalışan sürümü yavaşlatan zamanlama kodu ekler.",
                  "Darboğazları <code>-O2</code> derlemesininkilerden farklı olan optimize edilmemiş kodu ölçer.",
                  "Hata ayıklama derlemeleri daha hızlıdır; kazanç <code>-O2</code>'de daha büyük olur."],
         ok=2,
         why="C: <code>-O0</code>'da her değişken bellekte yaşar; hiçbir şey satır içine alınmaz ya da vektörleştirilmez. Bu yüzden kod genellikle üç ile on kat yavaştır ve zamanını başka yerlerde harcar. Orada işe yarayan bir değişiklik <code>-O2</code>'de kaybolabilir ya da tersine dönebilir. <code>-g</code> yalnızca hata ayıklama bilgisi ekler, üretilen komutları değiştirmez; ölçümlerin yeri sürüm (release) yapılandırmasıdır."),
    dict(kind='mc', title='Hiç Zaman Almayan Bir Döngü',
         q="Bir ölçüm programı büyük bir diziyi zamanlanan bir döngüde topluyor, ama toplam daha sonra hiç kullanılmıyor. <code>-O2</code>'de 0.0000 s bildiriyor. En olası açıklama nedir?",
         options=["Döngü vektörleştirildi; bu da onu ölçülemeyecek kadar hızlı yaptı.",
                  "Sonuç kullanılmadığı için derleyici döngünün tamamını sildi.",
                  "Döngü çalışırken sistem saati ayarladı.",
                  "Dizi L1 önbelleğine sığdı; bu yüzden bellek erişimleri zaman almadı."],
         ok=1,
         why="B: optimizasyon, sonucu gözlenebilir bir etki bırakmayan her hesaplamayı kaldırabilir. Toplamı yazdırmak ya da bir <code>volatile</code> değişkende saklamak işi korur. Vektörleştirme ve sıcak bir önbellek döngüyü hızlandırır ama bedava yapmaz; tekdüze artan (monotonic) bir saat de ayarlanmaz, ölçümlerde <code>CLOCK_MONOTONIC</code> kullanılmasının nedeni budur."),
    dict(kind='mc', title='perf stat Okumak',
         q="Yavaş bir programda <code>perf stat</code>, döngü başına çok az komut ve yüksek bir önbellek ıskalama oranı gösteriyor. Bu ne tür bir soruna işaret eder ve mantıklı bir sonraki adım nedir?",
         options=["Bir bellek sorunu: en sıcak koddaki veri düzenine ve erişim sırasına bakmak.",
                  "Bir hesaplama sorunu: aritmetiği daha ucuz işlemlerle değiştirmek.",
                  "Bir derleyici sorunu: her şeyi <code>-O3 -march=native</code> ile yeniden derlemek.",
                  "Bir disk sorunu: girdi dosyalarını daha hızlı bir SSD'ye taşımak."],
         ok=0,
         why="A: döngü başına az komut, işlemcinin döngülerinin çoğunu beklemekle geçirdiğini gösterir; ıskalama sayısı da neyi beklediğini söyler: belleği. Çözüm yerelliktir: döngü sırası, dizilerin yapısı, daha az işaretçi kovalama; yerleri <code>perf record</code> ile bulunur. Aritmetikle sınırlı olmayan bir programa daha ucuz aritmetik yardım etmez; <code>-march=native</code> ise başka işlemcilerde çalışmayabilecek ikili dosyalar üretir."),
    dict(kind='output', title='Satır Getirmelerini Saymak',
         q="Bu program, tek bir 64 baytlık satır tutan küçük bir önbellek modeller ve 4 baytlık elemanlardan oluşan 4 x 16'lık bir matris iki farklı sırayla dolaşılınca kaç satır getirilmesi gerektiğini sayar. Program ne yazdırır?",
         code=CODE_LINES,
         answer="<pre>row-outer:    4 fetches\ncolumn-outer: 64 fetches</pre><p>Bir satır, 4 baytlık 16 elemandır; yani tam bir 64 baytlık önbellek satırı. Satır satır dolaşmak getirilen her satırı 16 kez kullanır; bu yüzden 64 erişim yalnızca 4 getirme gerektirir. Sütun sütun dolaşmak her adımda bir satır boyu atlar; bu yüzden her erişim bir öncekinden farklı bir satıra düşer: aynı 64 toplama için 64 getirme. Gerçek bir önbellek birden çok satır tutar, ama büyük bir matriste satırlar artık sığmaz ve etki aynıdır.</p>"),
    dict(kind='output', title='Amdahl Yasası',
         q='Bu program ne yazdırır?',
         code=CODE_AMDAHL,
         answer="<pre>1.03\n1.67\n2.50\n5.00</pre><p>Çalışma süresinin %5'ini iki kat hızlandırmak toplamda yalnızca %2,5 kazandırır. %80 hızlandırıldığında dokunulmayan %20 hızla baskın olur: o %80'i neredeyse bedava yapmak bile (son satır) hiçbir zaman 1 / 0,2 = 5 kattan fazlasını veremez. Optimizasyon emeğinin profilleyicinin en üstteki girdisine harcanmasının nedeni budur.</p>"),
    dict(kind='output', title='Ortalama mı, En Küçük mü?',
         q='Bu program ne yazdırır?',
         code=CODE_MINIMUM,
         answer="<pre>mean 146.0 ms\nmin  118.0 ms</pre><p>Toplam 730'dur; bu yüzden ortalama 146.0 çıkar. Ortalamayı, makinedeki başka bir etkinlik yüzünden bozulan 240 ms'lik tek bir çalıştırma yukarı çeker. Gürültü bir çalıştırmayı yalnızca yavaşlatabilir, kodun izin verdiğinden hızlı yapamaz; bu yüzden en küçük değer (118 ms) gerçek maliyete en yakın çalıştırmadır ve tekrarlar arasında çok daha kararlıdır. Ölçümlerin tekrarlanıp en küçüğünün bildirilmesinin nedeni budur.</p>"),
    dict(kind='classic', title='Kayıtlardan Sütunlara',
         q="Bir döngü iki milyon kaydın tek bir alanını topluyor: <code>typedef struct { int id; char name[32]; double score; } Record;</code> ve <code>for (i...) total += r[i].score;</code>. Bellek bant genişliğini neden boşa harcadığını açıklayın, dizilerin yapısı (structure of arrays) sürümünü gösterin ve bu değişikliğin ne zaman yapılmaya değer olduğunu söyleyin.",
         answer="<p>Her kayıt yaklaşık 48 bayttır, ama döngünün yalnızca 8 baytlık <code>score</code> alanına ihtiyacı vardır. Getirilen her 64 baytlık satır bir puandan biraz fazlasını ve döngünün hiç okumadığı yaklaşık 40 baytı getirir.</p><pre>typedef struct {\n    int    *id;\n    char  (*name)[32];\n    double *score;\n} Columns;\n\nfor (size_t i = 0; i &lt; n; i++) total += c.score[i];</pre><p>Artık puanlar bitişiktir; her satır sekiz puan taşır ve döngü tam olarak kullandığı veri üzerinde sıralı ilerler. Tipik kazanç iki ile dört kattır. Bu düzenin okunması ve bakımı daha zordur (bir kayıt birkaç diziye dağılır); bu yüzden yalnızca, profilleyicinin gösterdiği gibi, çok sayıda büyük kaydın birkaç alanını okuyan sıcak bir döngü için değer.</p>"),
    dict(kind='classic', title="-O0'da Doğru, -O2'de Yanlış",
         q="Bir program hata ayıklama derlemesinde doğru, <code>-O2</code> ile yapılan sürüm derlemesinde yanlış sonuçlar veriyor. Bir arkadaşınız bunun bir derleyici hatası olması gerektiğini söylüyor. Çok daha olası neden nedir, onu nasıl bulursunuz?",
         answer="<p>Çok daha olası olanı, programın tanımsız davranış içermesidir: işaretli bir taşma, katı takma ad (strict aliasing) kuralının çiğnenmesi, sınır dışı bir erişim ya da ilk değeri verilmemiş bir okuma. Optimizasyon, bunların hiçbirinin olmadığını varsaymaya ve bu varsayımdan yola çıkmaya yetkilidir; örneğin \"olanaksız\" olduğunu kanıtlayabildiği bir taşma denetimini kaldırabilir. <code>-O0</code>'da kod rastlantıyla bekleneni yapar ve hata gizli kalır.</p><p>Bulmak için: <code>-fsanitize=address,undefined</code> ile derleyip başarısız durumu çalıştırın, daha çok uyarıyı açın (<code>-Wall -Wextra</code>, belki <code>-fanalyzer</code>) ve gerekirse <code>-O1</code> ile <code>-O2</code>'yi karşılaştırın ya da başarısız girdiyi hatalı satır apaçık olana dek küçültün. Gerçek derleyici hataları vardır ama seyrektir; olağan açıklama dilin kurallarıdır.</p>"),
    dict(kind='classic', title='Assembly Kodunda Neye Bakılır',
         q="Derleyicinin küçük bir yardımcı fonksiyonla ve bir toplama döngüsüyle umduğunuzu yapıp yapmadığını görmek için bir dosyayı <code>gcc -O2 -S</code> ile derliyorsunuz. Çıktıda bakabileceğiniz dört şeyi ve her birinin size ne söylediğini yazın.",
         answer="<p>1. <b>Yardımcıya hiç <code>call</code> yoksa:</b> fonksiyon satır içine alınmıştır; çağrı maliyeti ortadan kalkmış ve optimizasyon onun içini görebilir olmuştur.</p><p>2. <b>Aritmetik yazdığınız yerde sabit bir <code>mov</code> varsa:</b> değer derleme zamanında hesaplanmıştır.</p><p>3. <b><code>addpd</code>, <code>addps</code> ya da <code>vpaddd</code> gibi paketli komutlar varsa:</b> döngü vektörleştirilmiştir ve her komut birkaç eleman işler.</p><p>4. <b>Döngü gövdesi birkaç kez yinelenmişse:</b> döngü açılmıştır (unrolling).</p><p>Her değişkenin her işlemin çevresinde yüklenip saklandığı <code>-O0</code> çıktısıyla karşılaştırmak, optimizasyonun ne kadar şey değiştirdiğini gösterir. Compiler Explorer kaynağı ve assembly kodunu yan yana gösterir; bu da eşleşmeyi kolayca görmeyi sağlar.</p>"),
]
