# Programming with C, week 16 study questions (Turkish).
# The first 1 come unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=16,
        title='Hangi İfade Derlenir',
        q='Aşağıdaki bildirimler verildiğinde ifadelerden yalnızca biri hatasız derlenir. Hangisi?',
        code='char buf[8] = "abc";\nconst char *p = buf;\nchar * const q = buf;',
        options=["p[0] = 'X';", "q[0] = 'X';", 'q = buf + 1;', 'p = q; q = p;'],
        ok=1,
        why="B: <code>q</code>, yazılabilir karakterleri gösteren sabit bir işaretçidir; bu yüzden onun üzerinden yazmak sorun değildir. A derlenmez, çünkü <code>p</code> const karakterleri gösterir. C derlenmez, çünkü <code>q</code> işaretçisinin kendisi const'tur. D ikinci yarısında hata verir: <code>q = p</code> const bir işaretçiye atama yapar (ayrıca hedefin const niteliğini de düşürür).",
    ),

    dict(kind='mc', title='Her Değer Geçerli Olduğunda',
         q='Bir fonksiyon bir sıcaklık listesinin ortalamasını hesaplıyor. -1 ve 0 da dahil her <code>int</code> olası bir ortalamadır; boş liste ise hatadır. Hangi arayüz hatayı dürüstçe bildirir?',
         options=['<code>bool average(const int *v, size_t n, int *out);</code>',
                  '<code>int average(const int *v, size_t n); /* -1 = error */</code>',
                  '<code>int average(int *v, size_t n); /* 0 if n is zero */</code>',
                  '<code>int *average(const int *v, size_t n); /* local */</code>'],
         ok=0,
         why='A: Her değer geçerli bir sonuç olduğunda hiçbir değer hata bekçisi olarak kullanılamaz; bu yüzden başarı ayrı döndürülür, sonuç ise bir çıktı parametresiyle verilir. B ve C gerçek ortalama da olabilen bekçi değerler seçer (C ayrıca gereksiz yere <code>const</code>\'u bırakır). D yerel bir değişkenin adresini döndürür; bu adres fonksiyon döner dönmez sarkar.'),

    dict(kind='mc', title='Zor Bir Bildirimi Okumak',
         q='Sağ-sol kuralını kullanarak <code>char *(*f[3])(int);</code> bildirimindeki <code>f</code>\'nin ne olduğunu söyleyin.',
         options=['int alıp char * döndüren fonksiyonları gösteren 3 işaretçilik bir dizi',
                  'int alıp char * döndüren 3 fonksiyonluk bir diziyi gösteren bir işaretçi',
                  'int alıp 3 tane char * içeren bir diziyi gösteren işaretçi döndüren fonksiyon',
                  'Her biri int alıp char işaretçisi döndüren 3 fonksiyondan oluşan bir dizi'],
         ok=0,
         why='A: <code>f</code>\'den başlanır; sağda <code>[3]</code> vardır (3 elemanlı dizi). Parantez kapandığı için sola gidilir ve <code>*</code> okunur (işaretçilerden oluşan). Parantezin dışında sağa gidilir ve <code>(int)</code> okunur (int alan fonksiyonlar). Son olarak sola gidilir ve <code>char *</code> okunur (char işaretçisi döndüren). D C\'de olanaksızdır: fonksiyon dizileri yoktur, yalnızca fonksiyon işaretçisi dizileri vardır.'),

    dict(kind='mc', title='Güvensiz Döndürülen İşaretçi',
         q='Dört fonksiyonun her biri bir <code>char *</code> ya da <code>const char *</code> döndürüyor. Hangi işaretçiyi çağrıdan sonra kullanmak her zaman yanlıştır?',
         options=['Fonksiyondaki yerel <code>char buf[32]</code> dizisinin, yani <code>buf</code>\'ın adresi',
                  'Fonksiyonda yazılmış <code>"ok"</code> dizgi sabitinin adresi, yani sabitin kendisi',
                  'Çağıranın boyutuyla birlikte fonksiyona verdiği <code>dst</code> tampon işaretçisi',
                  '<code>malloc</code>\'un döndürdüğü ve "çağıran serbest bırakır" diye belgelenen işaretçi'],
         ok=0,
         why='A: Yerel dizi fonksiyonun yığın çerçevesinde yaşar; çerçeve dönüşte atılır ve çağıran sarkan bir işaretçi alır. Baytların üzerine hemen yazılmadığı için çoğu zaman çalışıyor gibi görünür. Dizgi sabitinin depolama süresi statiktir (B), çağıran kendi tamponunun zaten sahibidir (C) ve bir heap bloğu biri onu serbest bırakana kadar yaşar (D).'),

    dict(kind='output', title='Durum Dönüşü Çıktıya Dokunmaz',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

static bool safe_div(int a, int b, int *out)
{
    if (b == 0) {
        return false;
    }
    *out = a / b;
    return true;
}

int main(void)
{
    int r = -1;
    bool ok = safe_div(17, 5, &r);
    printf("%d %d\n", ok, r);
    ok = safe_div(4, 0, &r);
    printf("%d %d\n", ok, r);
    ok = safe_div(-9, 2, &r);
    printf("%d %d\n", ok, r);
    return 0;
}
''',
         answer='<pre>1 3\n0 3\n1 -4\n</pre><p>İlk çağrı başarılı olur ve 17 / 5 = 3 değerini yazar. İkinci çağrı başarısız olur; fonksiyon <code>*out</code>\'a yalnızca başarı yolunda yazdığı için <code>r</code> önceki değeri olan 3\'ü korur, ama çağıran bu değere zaten güvenmemelidir. Tamsayı bölmesi sıfıra doğru keser; bu yüzden -9 / 2 sonucu -4\'tür. <code>printf</code>\'e verilen <code>bool</code> <code>int</code>\'e yükseltilir ve 1 ya da 0 olarak yazılır.</p>'),

    dict(kind='output', title='İki Çıktı Parametresi',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdbool.h>

static bool min_max(const int *v, size_t n, int *lo, int *hi)
{
    if (n == 0)
        return false;
    *lo = *hi = v[0];
    for (size_t i = 1; i < n; i++) {
        if (v[i] < *lo) *lo = v[i];
        if (v[i] > *hi) *hi = v[i];
    }
    return true;
}

int main(void)
{
    int data[] = { 4, -2, 9, 0, 7 };
    int lo = 100, hi = 100;
    bool ok = min_max(data, 5, &lo, &hi);
    printf("%d %d %d\n", ok, lo, hi);
    ok = min_max(data + 2, 2, &lo, &hi);
    printf("%d %d %d\n", ok, lo, hi);
    return 0;
}
''',
         answer='<pre>1 -2 9\n1 0 9\n</pre><p>Bütün dizide en küçük ve en büyük değerler -2 ile 9\'dur. <code>data + 2</code> ile 2 sayısı { 9, 0 } alt dizisini verir; sonuç 0 ve 9\'dur. Bir işaretçi ile bir eleman sayısı, bir dizinin herhangi bir dilimini tanımlar. Fonksiyon <code>v</code>\'yi yalnızca okuduğu için <code>const int *</code> alır ve iki sonucu iki çıktı parametresiyle yazar. İki çıktı uygundur; üçüncüsü sonuçların bir yapı olarak döndürülmesi gerektiğini düşündürür. Sayı 0 verilseydi fonksiyon false döndürür ve <code>lo</code> ile <code>hi</code>\'ye dokunmazdı.</p>'),

    dict(kind='output', title='Bir Satırı Gösteren İşaretçi',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static int sum_row(int (*grid)[3], int row)
{
    int s = 0;
    for (int c = 0; c < 3; c++) {
        s += grid[row][c];
    }
    return s;
}

int main(void)
{
    int m[2][3] = { { 1, 2, 3 }, { 4, 5, 6 } };
    int (*r)[3] = m;
    printf("%d %d\n", r[1][2], (*r)[1]);
    printf("%zu\n", sizeof *r / sizeof (*r)[0]);
    printf("%d %d\n", sum_row(m, 0), sum_row(m, 1));
    r++;
    printf("%d\n", **r);
    return 0;
}
''',
         answer='<pre>6 2\n3\n6 15\n4\n</pre><p><code>r</code>, üç <code>int</code>\'lik bir diziyi gösteren işaretçidir; <code>m</code> de tam olarak buna dönüşür. Bu yüzden <code>r[1][2]</code> <code>m[1][2]</code>, <code>(*r)[1]</code> ise <code>m[0][1]</code>\'dir. <code>*r</code> bir satırın tamamıdır; boyutu bir elemanın boyutuna bölünürse 3 çıkar. <code>int (*grid)[3]</code> parametresi, genişliği sabit iki boyutlu bir dizinin geçirilme biçimidir. <code>r++</code> bir satırın tamamını atlar; bu yüzden <code>**r</code> <code>m[1][0]</code>\'dır.</p>'),

    dict(kind='classic', title='Sözleşme Olarak const',
         q='Bir fonksiyonun yalnızca okuduğu her işaretçi parametresi neden <code>const</code> bildirilmelidir? Elinde <code>const char *</code> olan bir çağıranın <code>size_t count_vowels(char *s);</code> biçiminde bildirilmiş bir fonksiyonu çağırması gerektiğinde ne olduğunu anlatın.',
         answer='<p><code>const</code>, verinin hangi yönde aktığını imzada belirtir ve derleyici bunu denetler: <code>const T *</code> parametresi üzerinden yazmak, her derlemede yeniden denetlenen bir derleme hatasıdır. "Değiştirmez" diyen bir yorum ise denetlenmez ve zamanla eskir.</p><p>Güvence çağıranlara da yayılmalıdır. Elinde <code>const char *</code> olan bir çağıran bunu bir tanı iletisi almadan <code>count_vowels(char *)</code>\'a veremez, çünkü bu söz sessizce düşmüş olurdu. Çağıran ya kendi kodunda <code>const</code>\'tan vazgeçmek ya da onu tür dönüşümüyle atmak zorunda kalır. Nesne gerçekten salt okunursa (örneğin bir dizgi sabitiyse) <code>const</code>\'u kaldıran dönüşüm gerçek bir hatayı gizler; nesneye yazmak tanımsızdır.</p><p>Düzeltme çağrılan fonksiyondadır: <code>size_t count_vowels(const char *s);</code>. <code>const</code>\'u baştan eklemek ucuzdur; sonradan eklemek ise zincirin yukarısındaki her çağıranı değiştirmek demektir.</p>'),

    dict(kind='classic', title='Sarkan Dönüşü Düzeltin',
         q='Bu fonksiyon bir selamlama metni döndürüyor. Yanlışın ne olduğunu açıklayın ve fonksiyonu, depolama alanını çağıran sağlayacak biçimde yeniden yazın.',
         code=r'''char *make_greeting(const char *name)
{
    char buf[64];
    snprintf(buf, sizeof buf, "Hello, %s!", name);
    return buf;
}''',
         answer='<p><code>buf</code> yerel bir dizidir; fonksiyonun yığın çerçevesinde yaşar ve fonksiyon dönünce yok olur. Çağıran, bir sonraki çağrının yeniden kullanacağı belleği gösteren sarkan bir işaretçi alır. GCC uyarır (<code>-Wreturn-local-addr</code>); ilgili denetim açıldığında AddressSanitizer stack-use-after-return bildirir.</p><pre>/* Writes the greeting into dst. Returns false if it did not fit. */\nbool make_greeting(char *dst, size_t dst_size, const char *name)\n{\n    int n = snprintf(dst, dst_size, "Hello, %s!", name);\n    return n &gt;= 0 &amp;&amp; (size_t)n &lt; dst_size;\n}</pre><p>Tampon artık boyutuyla birlikte gelir, kırpılma bildirilir ve hiçbir şey ayrılmadığı için sızıntı da olamaz. Düzeltmenin yalnızca gövdeyi değil, arayüzü değiştirdiğine dikkat edin: yaşam süresi bir arayüz sorusudur.</p>'),

    dict(kind='classic', title='atoi Neden Yetmez',
         q='<code>atoi</code>\'nin girdisi hakkında size söyleyemeyeceği üç şeyi sayın ve bir bitiş işaretçisi ile <code>errno</code> kullanan <code>strtol</code>\'un her birini nasıl yakaladığını gösterin.',
         answer='<p><code>atoi("abc")</code> 0 döndürür; bu, <code>atoi("0")</code> ile aynıdır, dolayısıyla "hiç rakam yok" durumu sıfırdan ayırt edilemez. Sondaki çöpü görmezden gelir; <code>"12abc"</code> sessizce 12 olur. Taşmayı da bildiremez; aralık dışı girdi tanımsızdır.</p><pre>errno = 0;\nchar *end = NULL;\nlong v = strtol(text, &amp;end, 10);\nif (end == text)     /* no digits at all */\nif (*end != \'\\0\')    /* trailing rubbish */\nif (errno == ERANGE) /* outside long */</pre><p><code>end</code> de bir çıktı parametresidir: <code>strtol</code> nerede durduğunu buraya yazar. <code>int</code>\'e daraltmadan önce <code>INT_MIN</code> ve <code>INT_MAX</code> ile bir aralık denetimi daha gerekir. Bunlar <code>bool parse_int(const char *text, int *out)</code> içine konursa sonuç yalnızca her denetim geçtiğinde yazılır.</p>'),
]
