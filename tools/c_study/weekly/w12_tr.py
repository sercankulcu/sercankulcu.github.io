QUESTIONS = [
    dict(kind='classic', week=12, title='Aralık Dışı Dizi Erişimi',
         q='Bir program beş elemanlı bir dizide <code>values[10]</code>\'a yazdığında C ne yapar? Programın çökmemesi neden daha kötüdür ve böyle bir hatayı nasıl bulabilirsiniz?',
         answer='<p>Dizini hiçbir şey denetlemez. <code>values[i]</code>, <code>values + i * sizeof(element)</code> adresindeki nesne olarak tanımlanır; program o adreste ne varsa onu okur ya da yazar ve davranış tanımsızdır. Bellek düzenine bağlı olarak dolgu baytlarına (görünür etki yok), başka bir yerel değişkene (o değişken bir nedeni olmadan değişir), kayıtlı dönüş adresine (hatadan çok uzakta bir çökme) ya da eşlenmemiş bir sayfaya (hemen bir bölütleme hatası) denk gelebilir.</p><p>Sessiz durumlar tehlikeli olanlardır. Hep çöken bir hata aynı gün düzeltilir; komşu bir değişkeni sessizce bozan hata yıllarca saklanıp masum bir yerde ortaya çıkabilir. Birçok güvenlik açığının ardındaki kusur sınıfı da budur.</p><p>Araçları kullanın: <code>-Wall -Wextra -g -fsanitize=address</code> ile derleyin; AddressSanitizer tam satırı, diziyi ve erişimin kaymasını bildirir. Kodun kendisinde uzunluğu dizinin yanında tutun, yarı açık <code>[0, n)</code> aralığında <code>size_t</code> dizinler kullanın ve dışarıdan gelen bir dizini kullanmadan önce denetleyin.</p>'),

    dict(kind='mc', title='Eksik İlklendirici',
         q='Bir fonksiyonun içinde bildirilen <code>int partial[5] = { 1, 2 };</code> neyi tutar?',
         options=['1, 2, 0, 0, 0: anılmayan elemanlar sıfırlanır',
                  '1, 2 ve ardından üç çöp değer, her yerel değişkende olduğu gibi',
                  '1, 2, 1, 2, 1: liste diziyi doldurmak için tekrarlanır',
                  'Hiçbir şey; kod ilklendirici az olduğu için reddedilir'],
         ok=0,
         why='A: bir ilklendirici verildiğinde onun anmadığı her eleman sıfırlanır; bütün bir diziyi sıfırlamanın deyimi <code>= { 0 }</code> olmasının nedeni budur. Yalnızca hiç ilklendiricisi olmayan bir dizi çöp değer tutar. Eleman sayısından az ilklendirici geçerlidir; fazlası hatadır.'),

    dict(kind='mc', title='size_t ile Geriye Saymak',
         q='<code>n</code>, 0 olabilen bir <code>size_t</code>. Hangi döngü n-1\'den 0\'a kadar indisleri gezer ve her <code>n</code> için sonlanır?',
         options=['<code>for (size_t i = n - 1; i &gt;= 0; i--)</code>',
                  '<code>for (size_t i = n; i-- &gt; 0; )</code>',
                  '<code>for (size_t i = n; i &gt;= 0; i--)</code>',
                  '<code>for (size_t i = n - 1; i &gt; 0; i--)</code>'],
         ok=1,
         why='B: koşul o anki değeri 0 ile karşılaştırır, sonra azaltır; böylece gövde n-1\'den 0\'a kadar değerleri görür ve sınama 0\'ı gördüğünde döngüden çıkılır. Son azaltma <code>i</code>\'yi sarar, ama o değer hiç kullanılmaz. <code>n == 0</code> iken gövde hiç çalışmaz. İşaretsiz bir değer her zaman <code>&gt;= 0</code> olduğu için A ve C hiç bitmez; D ise 0 indisini atlar ve <code>n == 0</code> iken sarmış çok büyük bir değerden başlar.'),

    dict(kind='mc', title='İki Boyutlu Dizi Geçirmek',
         q='Bir programda <code>int grid[3][4];</code> var. Hangi fonksiyon bildirimi <code>grid</code>\'i alabilir?',
         options=['<code>void show(int g[][], size_t rows);</code>',
                  '<code>void show(int g[][4], size_t rows);</code>',
                  '<code>void show(int **g, size_t rows);</code>',
                  '<code>void show(int g[3][], size_t rows);</code>'],
         ok=1,
         why='B: ilki dışındaki bütün boyutlar verilmelidir, çünkü derleyici <code>g[r][c]</code>\'nin yerini (<code>r * 4 + c</code> kayması) hesaplamak için satır genişliğine gerek duyar. <code>int g[][4]</code>, <code>int (*g)[4]</code> ile, yani dörder int\'lik satırlara bir işaretçiyle aynı anlamdadır. A ve D sütun sayısını vermez, derlenmez. <code>int **</code> bir işaretçiye işaretçidir: iki boyutlu bir dizi işaretçi içermez, bu yüzden <code>grid</code>\'i ona geçirmek bir tür hatasıdır.'),

    dict(kind='mc', title='İki Diziyi Karşılaştırmak',
         q='<code>int a[3] = { 1, 2, 3 }, b[3] = { 1, 2, 3 };</code> varken <code>a == b</code> ne yapar?',
         options=['Dizilerin adreslerini karşılaştırır, bu yüzden yanlıştır',
                  'Elemanları tek tek karşılaştırır, bu yüzden sonuç doğrudur',
                  'Reddedilir, çünkü diziler == içinde kullanılamaz',
                  'Yalnızca iki dizi de const bildirilmişse doğrudur'],
         ok=0,
         why='A: bir ifadede her dizi adı ilk elemanına bir işaretçiye dönüşür; bu yüzden <code>==</code> iki adresi karşılaştırır. İki ayrı dizi hiçbir zaman aynı adresi paylaşmaz; içerikleri ne olursa olsun sonuç yanlıştır (derleyiciler çoğunlukla bunun hep yanlış olduğunu bildirir). İçerikleri eleman eleman bir döngüyle ya da <code>memcmp</code> ile karşılaştırın. Diziler <code>=</code> ile de atanamaz; eleman eleman ya da <code>memcpy</code> ile kopyalayın.'),

    dict(kind='output', title='İlklendiriciler ve Uzunluk',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int partial[5] = { 1, 2 };
    int sparse[8] = { [2] = 5, [6] = 9 };
    int sized[] = { 4, 8, 15, 16 };
    size_t n = sizeof sized / sizeof sized[0];
    for (size_t i = 0; i < 5; i++) {
        printf("%d ", partial[i]);
    }
    putchar('\n');
    for (size_t i = 0; i < 8; i++) {
        printf("%d", sparse[i]);
    }
    printf("\n%zu\n", n);
    return 0;
}''',
         answer='<pre>1 2 0 0 0 \n00500090\n4</pre><p>İlklendiricinin anmadığı elemanlar sıfır olur; hem eksik listede hem de elemanı doğrudan adlandıran <code>[2] = 5</code> gibi belirtilmiş ilklendiricilerde. <code>sized</code> için derleyici ilklendiricileri sayar ve uzunluğu 4 yapar; <code>sizeof sized / sizeof sized[0]</code> bunu geri bulur: toplam bayt sayısı bölü bir elemanın boyutu. <code>int</code> yerine <code>sized[0]</code> yazmak, eleman türü değişirse ifadeyi doğru tutar.</p>'),

    dict(kind='output', title='Satır Öncelikli Düzen',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int m[3][4] = {
        { 1, 2, 3, 4 },
        { 5, 6, 7, 8 },
        { 9, 10, 11, 12 }
    };
    const int *flat = &m[0][0];
    printf("%d %d %d\n", flat[5], flat[2 * 4 + 3], m[1][3]);
    for (size_t c = 0; c < 4; c++) {
        int col = 0;
        for (size_t r = 0; r < 3; r++) {
            col += m[r][c];
        }
        printf("%d ", col);
    }
    printf("\n%zu %zu\n", sizeof m / sizeof m[0],
           sizeof m[0] / sizeof m[0][0]);
    return 0;
}''',
         answer='<pre>6 12 8\n15 18 21 24 \n3 4</pre><p>İki boyutlu bir dizi, satırlar tam olarak art arda gelecek biçimde saklanır; bu yüzden <code>m[r][c]</code> başlangıçtan <code>r * 4 + c</code> kaymasındadır: 5. kayma 1. satırın 1. sütunudur (6), 11. kayma 2. satırın 3. sütunudur (12). Sütun toplamları her sütunda aşağı doğru yürür; bu doğrudur ama bellekte atlayarak ilerler; büyük bir matriste satırları dışta tutmak daha hızlıdır. <code>m</code> 3 satırlık bir dizidir, her satır <code>m[0]</code> da 4 int\'lik bir dizidir; iki <code>sizeof</code> bölmesi bunu gösterir.</p>'),

    dict(kind='output', title='Ters Çevir, Sonra Geriye Yürü',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static void reverse(int v[], size_t n)
{
    for (size_t i = 0; i < n / 2; i++) {
        int temp = v[i];
        v[i] = v[n - 1 - i];
        v[n - 1 - i] = temp;
    }
}

int main(void)
{
    int a[] = { 4, 8, 15, 16, 23 };
    size_t n = sizeof a / sizeof a[0];
    reverse(a, n);
    for (size_t i = 0; i < n; i++) {
        printf("%d ", a[i]);
    }
    putchar('\n');
    for (size_t i = n; i-- > 0; ) {
        printf("%d ", a[i]);
    }
    reverse(a, 2);
    printf("\n%d %d\n", a[0], a[1]);
    return 0;
}''',
         answer='<pre>23 16 15 8 4 \n4 8 15 16 23 \n16 23</pre><p><code>reverse</code> iki uçtan çiftleri değiş tokuş eder ve <code>n / 2</code>\'de durur: 5 eleman için 2 çift değiştirilir, ortadaki yerinde kalır. Fonksiyon çağıranın dizisini değiştirir, çünkü aldığı şey ilk elemanın adresidir (hafta 13 bunu açıklar). <code>i-- &gt; 0</code> biçimindeki geriye doğru döngü 4\'ten 0\'a kadar indisleri yazar ve ekranda ters çevirmeyi geri alır. <code>reverse(a, 2)</code> yalnızca ilk iki elemanla çalışır ve 23 ile 16\'yı değiştirir.</p>'),

    dict(kind='classic', title='İndisler İçin Neden size_t',
         q='Dizi indisleri ve uzunlukları için <code>size_t</code>\'nin <code>int</code>\'e neden tercih edildiğine üç neden verin ve beraberinde getirdiği tek tehlikeyi söyleyin.',
         answer='<p><strong>Negatif olamaz.</strong> <code>size_t</code> işaretsizdir; anlamsız bir negatif indis gösterilemez bile.</p><p><strong>Yeterince geniştir.</strong> Platformun desteklediği her nesnenin boyutunu tutması güvence altındadır; <code>int</code> ise çok büyük bir dizi için küçük kalabilir.</p><p><strong>Kütüphaneyle uyumludur.</strong> <code>sizeof</code> ve <code>strlen</code> <code>size_t</code> verir; bu yüzden bir indisi hesaplanmış bir uzunlukla karşılaştırmak işaretli ve işaretsiz değerleri karıştırmaz. Karıştırmak negatif bir <code>int</code>\'i çok büyük bir işaretsiz sayıya çevirir (hafta 7) ve <code>-Wsign-compare</code> uyarısını tetikler.</p><p>Tehlike, geriye saymak ve çıkarmaktır. <code>i &gt;= 0</code> her zaman doğrudur; bu yüzden <code>for (size_t i = n - 1; i &gt;= 0; i--)</code> hiç bitmez, <code>n</code> 0 iken de <code>n - 1</code> sarar. Geriye doğru döngüleri <code>for (size_t i = n; i-- &gt; 0; )</code> biçiminde yazın, çıkarmaları da <code>i + 1 &lt; n</code> örneğindeki gibi öbür tarafa taşıyın.</p>'),

    dict(kind='classic', title='Uygulamada Satır Öncelikli Düzen',
         q='Satır öncelikli düzeni açıklayın. Büyük bir matris üzerindeki döngü neden satırları dışta tutmalıdır, iki boyutlu bir dizi için fonksiyon parametresi neden sütun sayısını vermelidir ve birçok program iki boyutlu dizi parametresi yerine ne kullanır?',
         answer='<p>C iki boyutlu bir diziyi tek bir bitişik blok olarak, satırlar tam olarak art arda gelecek biçimde saklar. <code>int m[ROWS][COLS]</code> için <code>m[r][c]</code>, başlangıçtan <code>r * COLS + c</code> kaymasındadır.</p><p>Satırlar dışta, sütunlar içte olduğunda her adım bir sonraki adrese geçer; döngü belleği sırayla gezer ve önbellek sonraki elemanları bedavaya getirir. Sütunlar dışta olduğunda her adım bütün bir satır ileri atlar; büyük bir matriste aynı sonucu veren aynı iş birkaç kat daha uzun sürebilir (hafta 34 bunu ölçer).</p><p>Kayma formülü <code>COLS</code>\'a gerek duyar; bu yüzden parametre onu belirtmelidir: <code>void f(int m[][COLS], size_t rows)</code>. Yalnızca ilk boyut yazılmayabilir. Bu, sütun sayısını derleme anında sabitler; bu yüzden gerçek kodun çoğu bunun yerine elle indislenen tek boyutlu bir dizi kullanır, <code>m[r * cols + c]</code>, ve <code>rows</code> ile <code>cols</code>\'u sıradan parametreler olarak geçirir. Böylece çalışma anında her biçim çalışır; hafta 19 bu tür matrisleri dinamik olarak ayırır.</p>'),
]
