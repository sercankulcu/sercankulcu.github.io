# Programming with C, week 19 study questions (Turkish).
# The first 1 come unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='classic',
        week=19,
        title='Bloğu Güvenle Büyütmek',
        q='Büyüyebilen bir dizi <code>values = realloc(values, new_count * sizeof *values);</code> ile genişletiliyor. Ne ters gidebilir, doğru nasıl yazılır ve eski bloğun içini gösteren diğer işaretçiler konusunda neyi akılda tutmalısınız?',
        answer='<p><code>realloc</code> başarısız olursa NULL döndürür ama asıl bloğu ayrılmış hâlde bırakır. Sonucu doğrudan <code>values</code> değişkenine atamak, o bloğu gösteren tek işaretçinin üzerine yazar; blok artık serbest bırakılamaz. Bu, tam da bellek kıt olduğu anda ortaya çıkan bir sızıntıdır ve ardından null işaretçi erişimi gelir.</p><p>Geçici bir değişkenle yazın: <code>int *bigger = realloc(values, new_count * sizeof *values); if (bigger == NULL) { /* values hâlâ geçerli: serbest bırakın ya da hata bildirin */ } else { values = bigger; }</code>.</p><p>Ayrıca <code>realloc</code> bloğu taşıyabilir. Eski bloğun içini gösteren her diğer işaretçi (örneğin tek bir elemanı gösteren işaretçi) bu durumda sarkan işaretçi olur; bu yüzden bunların yeni taban adresinden yeniden hesaplanması gerekir.</p>',
    ),

    dict(kind='mc', title='Türü İzleyen Boyut',
         q='<code>p</code> bugün <code>int *p;</code> olarak bildirilmiş, ileride <code>long *p;</code> olabilir. Hangi ayırma hiç düzenlenmeden doğru kalır?',
         options=['<code>p = malloc(n * sizeof *p);</code>',
                  '<code>p = malloc(n * sizeof(int));</code>',
                  '<code>p = malloc(n * sizeof p);</code>',
                  '<code>p = (int *)malloc(n);</code>'],
         ok=0,
         why='A: <code>sizeof *p</code>, <code>p</code>\'nin gösterdiği şeyin boyutudur; bu yüzden bildirimi kendiliğinden izler. <code>void *</code> örtük olarak dönüştüğü için tür dönüşümü de gerekmez. B tür değişince eskir. C bir elemanın değil, işaretçinin boyutudur. D <code>n</code> eleman yerine <code>n</code> bayt ayırır ve tür dönüşümünün de değiştirilmesi gerekir.'),

    dict(kind='mc', title='calloc Neden İki Parametre Alır',
         q='Belleği sıfırlamanın dışında <code>calloc(count, size)</code>, <code>malloc(count * size)</code>\'un yapamadığı neyi yapar?',
         options=['count × size çarpımının taştığını fark eder ve onun yerine NULL döndürür',
                  'Bloğu hizalı olsun diye bir bellek sayfasının tamamına kadar yuvarlar',
                  'Çağıran fonksiyon döndüğünde bloğu kendiliğinden serbest bırakır',
                  'Bloğu heap\'ten daha hızlı olan yığından ayırır ve zaman kazandırır'],
         ok=0,
         why='A: <code>malloc(count * size)</code> içinde çarpım çağrıdan önce <code>size_t</code> türünde hesaplanır; taşarsa program büyük sandığı küçük bir blok alır. <code>count</code> girdiden geliyorsa bu klasik bir taşma açığıdır. <code>calloc</code> çarpanları ayrı alır ve güvenle başarısız olur. Hizalamayı, yaşam süresini ya da bloğun nereden geldiğini değiştirmez.'),

    dict(kind='mc', title='free(NULL) Ne Yapar',
         q='C standardı <code>free(NULL)</code> hakkında ne söyler?',
         options=['Hiçbir şey yapmadığı tanımlıdır; free\'den önce NULL denetimi gerekmez',
                  'Tanımsız davranıştır; her çağrının bir denetimle korunması gerekir',
                  'Çağıranın denetleyip bildirmesi gereken bir hata kodu döndürür',
                  'Çifte free\'de olduğu gibi programı hemen sonlandırır ve durdurur'],
         ok=0,
         why='A: <code>free</code>\'ye null işaretçi vermek açıkça izin verilmiştir ve hiçbir etkisi yoktur. Temizlik kodunun her işaretçiyi koruma olmadan serbest bırakabilmesi ve serbest bıraktıktan sonra işaretçiyi NULL yapmanın sonraki kazara bir ikinci <code>free</code>\'yi zararsız hâle getirmesi bu yüzdendir. <code>free</code> <code>void</code> döndürür; hata kodu yoktur.'),

    dict(kind='mc', title='Satır İşaretçili Matrisi Serbest Bırakmak',
         q='Bir matris <code>rows</code> tane satır işaretçisinden oluşan bir dizi olarak ayrılmış; her satırın kendi <code>malloc</code> çağrısı var. Matrisi tamamen bırakmak için kaç <code>free</code> çağrısı gerekir?',
         options=['rows + 1: önce her satır, sonra satır işaretçileri dizisi',
                  'Tam olarak 1: işaretçi dizisini bırakmak satırları da bırakır',
                  'rows: her satıra bir tane; işaretçi dizisi onlarla birlikte gider',
                  'cols + 1: her sütuna bir tane, sonra satır işaretçileri dizisi'],
         ok=0,
         why='A: rows + 1 ayırma yapılmıştır; bu yüzden rows + 1 free gerekir ve satırlar, adreslerini tutan diziden önce bırakılmalıdır. Yalnızca işaretçi dizisini bırakmak (B) her satırı sızdırır. Bu hesap, <code>m[r * cols + c]</code> ile indekslenen tek bir düz bloğu tercih etmenin nedenlerinden biridir: bir ayırma, bir free.'),

    dict(kind='output', title='Kapasiteyi İki Katına Çıkarmak',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    size_t cap = 1, count = 0, grows = 0;
    int *data = malloc(cap * sizeof *data);
    if (data == NULL) return 1;
    for (int v = 1; v <= 10; v++) {
        if (count == cap) {
            int *bigger = realloc(data, 2 * cap * sizeof *data);
            if (bigger == NULL) { free(data); return 1; }
            data = bigger;
            cap *= 2;
            grows++;
            printf("grow to %zu\n", cap);
        }
        data[count++] = v * v;
    }
    printf("%zu %zu %zu %d\n", count, cap, grows, data[9]);
    free(data);
    return 0;
}
''',
         answer='<pre>grow to 2\ngrow to 4\ngrow to 8\ngrow to 16\n10 16 4 100\n</pre><p>Dizi yalnızca dolduğunda büyür: 2., 3., 5. ve 9. eklemeden önce. On ekleme dört yeniden ayırmaya mal olur ve kopyalama toplamı 1 + 2 + 4 + 8 = 15 elemandır; bu, son eleman sayısının iki katından azdır. Amortize sabit zamanda ekleme budur. Sonuç önce geçici bir değişkene alınır; böylece başarısız bir <code>realloc</code> bile <code>data</code>\'yı geçerli ve serbest bırakılabilir durumda bırakırdı.</p>'),

    dict(kind='output', title='calloc ve Fazladan Bayt',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *duplicate(const char *s)    /* caller frees */
{
    char *copy = malloc(strlen(s) + 1);
    if (copy != NULL)
        memcpy(copy, s, strlen(s) + 1);
    return copy;
}

int main(void)
{
    int *z = calloc(4, sizeof *z);
    char *d = duplicate("heap");
    if (z == NULL || d == NULL) { free(z); free(d); return 1; }
    z[1] = 5;
    d[0] = 'H';
    printf("%d %d %d %d\n", z[0], z[1], z[2], z[3]);
    printf("%s %zu\n", d, strlen(d));
    free(z);
    free(d);
    return 0;
}
''',
         answer='<pre>0 5 0 0\nHeap 4\n</pre><p><code>calloc</code> sıfırla doldurulmuş bellek döndürür; dokunulmayan elemanlar 0\'dır. <code>malloc</code> ile bunları okumak tanımsız olurdu. <code>duplicate</code>, sonlandırıcı da sığsın diye <code>strlen(s) + 1</code> bayt ayırır ve yorumu sahiplik kuralını belirtir: serbest bırakan çağırandır. Kopya dizgi sabitinden bağımsızdır, bu yüzden değiştirilebilir. Hata yolu iki işaretçiyi de güvenle serbest bırakır, çünkü <code>free(NULL)</code> hiçbir şey yapmaz.</p>'),

    dict(kind='output', title='Düz Bir Matris',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    size_t rows = 3, cols = 4;
    int *m = malloc(rows * cols * sizeof *m);
    if (m == NULL) return 1;
    for (size_t r = 0; r < rows; r++)
        for (size_t c = 0; c < cols; c++)
            m[r * cols + c] = (int)(10 * r + c);
    printf("%d %d\n", m[1 * cols + 2], m[2 * cols + 3]);
    printf("%d\n", m[5]);
    int sum = 0;
    for (size_t i = 0; i < rows * cols; i++)
        sum += m[i];
    printf("%d\n", sum);
    free(m);
    return 0;
}
''',
         answer='<pre>12 23\n11\n138\n</pre><p>(r, c) elemanı <code>r * cols + c</code> indeksinde saklanır ve 10r + c değerini tutar; (1, 2) 12, (2, 3) ise 23\'tür. 5 indeksi 1 * 4 + 1, yani 1. satır 1. sütundur ve 11 değerini tutar. Blok bitişik olduğu için tek bir dizi gibi de dolaşılabilir: satır toplamları 6, 46 ve 86\'dır, genel toplam 138\'dir. Bir <code>malloc</code>, bir <code>free</code>.</p>'),

    dict(kind='classic', title='Arayüzde Sahiplik',
         q='Bir fonksiyon sınırını geçen belleği kimin serbest bırakacağına ilişkin üç kullanışlı kuralı her biri için bir prototiple anlatın. İçinde birden çok ayırmaya sahip olan bir tür için hangisini seçerdiniz?',
         answer='<p>1. Döndürülen ayırmanın sahibi çağırandır: <code>char *duplicate_string(const char *s); /* caller frees */</code>. Basittir, ama yükümlülük yalnızca yorumda yaşar.</p><p>2. Depolama alanını çağıran sağlar, hiçbir şey ayrılmaz: <code>bool copy_into(char *dst, size_t dst_size, const char *src);</code>. Sızıntı yapamaz; yığın, static ya da heap tamponlarıyla çalışır.</p><p>3. Eşleştirilmiş oluşturma ve yok etme: <code>Buffer *buffer_create(size_t capacity);</code> ve <code>void buffer_destroy(Buffer *b);</code>. Bunları çift olarak adlandırmak yükümlülüğü her çağrı noktasında görünür kılar.</p><p>İçinde birden çok ayırma olan bir tür için üçüncüsü: <code>buffer_destroy</code> içerideki her şeyi doğru sırada bırakır ve çağıran tek bir çağrı yapar. Her durumda kural yazılmalıdır; söylenmemiş bir kural ya sızıntıya ya da çifte free\'ye yol açar.</p>'),

    dict(kind='classic', title='Neden İki Katına Çıkarılır',
         q='Büyüyebilen bir dizi sabit bir miktarla (örneğin 10 eleman) ya da kapasitesini iki katına çıkararak büyüyebilir. İki durumda n eklemenin toplam kopyalama maliyetini karşılaştırın.',
         answer='<p>İki katına çıkarmada kopyalama yalnızca dizi dolduğunda yapılır ve her kopyalama bir öncekinin iki katı büyüklüktedir. n ekleme boyunca kopyalanan toplam en fazla n + n/2 + n/4 + ... olur; bu 2n\'den azdır, dolayısıyla ekleme başına ortalama maliyet sabittir: amortize O(1).</p><p>10\'luk sabit artışta kopyalama her 10 eklemede bir yapılır ve o ana kadarki her şeyi kopyalar: 10 + 20 + 30 + ... + n, yani yaklaşık n²/20. Bu, ekleme başına ortalama O(n), toplamda O(n²) demektir; bir milyon eleman için iki milyon yerine kabaca elli milyar eleman kopyası.</p><p>İki katına çıkarmanın bedeli kullanılmayan kapasitedir; bu en fazla bloğun yarısı kadardır ve neredeyse her zaman iyi bir takastır.</p>'),
]
