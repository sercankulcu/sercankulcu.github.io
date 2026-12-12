# Study questions for "Programming with C", week 27 (Turkish edition).
# The first entries are copied unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=27,
        title='Assert mi Gerçek Denetim mi',
        q='Bu koşullardan hangisi bir <code>assert</code> değil, sürüm derlemesinde de kalan gerçek bir çalışma zamanı denetimine aittir?',
        options=['Başlık yasaklamasına rağmen çağıranın NULL geçirmesi',
 "Bir iç değişmez: count hiçbir zaman capacity'yi aşmaz",
 'Kullanıcının yazdığı bir yol için fopen sonucu',
 'Kendi döngünüzün dizi boyutunun altında tuttuğu bir indis'],
        ok=2,
        why="C: Eksik dosya dünyanın meşru bir durumudur, hata değildir; ayrıca assert'ler <code>NDEBUG</code> altında kaybolur, bu yüzden sürüm derlemesi NULL bir akışla sessizce sürerdi. A, B ve D kod doğruysa imkânsız olması gereken programcı hataları ya da değişmezlerdir; <code>assert</code> bunları belgeler.",
    ),
    dict(
        kind='classic',
        week=27,
        title='goto ile Temizlik Kalıbı',
        q='Bir fonksiyon bir girdi dosyası açıyor, bir çıktı dosyası açıyor ve bir tampon ayırıyor; her adım başarısız olabilir. Her yolda tam olarak edinilenleri serbest bırakan <code>goto cleanup</code> yapısını anlatın ve neden her erken dönüşte ayrı ayrı serbest bırakmaktan daha iyi olduğunu söyleyin.',
        answer='<p>Her kaynağı en üstte, boş bir değerle başlatarak bildirin (<code>FILE *in = NULL, *out = NULL; char *buffer = NULL; bool ok = false;</code>). Her birini sırayla edinin ve başarısızlıkta bildirip <code>goto cleanup;</code> yapın. Son adımdan sonra <code>ok = true;</code> yazın ve her şeyi serbest bırakan tek bir <code>cleanup:</code> bloğuna düşün: <code>free(buffer);</code> (NULL için güvenlidir), <code>if (out != NULL) fclose(out);</code>, <code>if (in != NULL) fclose(in);</code>, ardından <code>return ok;</code>. Yazılan dosyada <code>fclose</code> sonucunu denetleyin, çünkü son boşaltma başarısız olabilir.</p><p>Her erken dönüşte ayrı serbest bırakma olduğunda, her yeni kaynak her dala eklenmelidir ve hata yolları en az sınanan yollardır; sonunda bir dal serbest bırakmayı unutur. Tek çıkış doğruluğu yapısal kılar: bir kaynak eklemek tek bir edinme ve tek bir serbest bırakma demektir.</p>',
    ),

    dict(kind='mc', title='Yalnızca errno\'yu Sınamak',
         q='Bu denetimde yanlış olan nedir?',
         code=r'''errno = 0;
FILE *f = fopen(path, "r");
if (errno != 0) {
    perror(path);
    return false;
}''',
         options=['Hiçbir şey; önce errno\'yu sıfırlamak sınamayı tamamen güvenilir yapar',
                  'fopen başarılı olsa da errno ayarlanabilir; önce f == NULL sınanmalı',
                  'perror errno\'yu temizler, bu yüzden ileti her zaman "Success" olur',
                  'fopen errno\'yu hiç ayarlamaz, bu yüzden sınama burada hiç doğru olmaz'],
         ok=1,
         why='B: <code>errno</code> yalnızca bir fonksiyon başarısızlığını dönüş değeriyle bildirdikten sonra anlamlıdır. Başarılı bir çağrı da içinde sıfırdan farklı bir değer bırakabilir (örneğin başarısız olup yeniden denenen bir iç adımdan); bu kod düzgün açılmış bir dosyayı reddedip akışı sızdırabilir. Önce <code>f == NULL</code> sınanır, errno ancak ondan sonra okunur. POSIX sistemlerinde <code>fopen</code> başarısızlıkta errno\'yu ayarlar ve perror onu temizlemez.'),

    dict(kind='mc', title='errno Ne Zaman Saklanır',
         q='Aşağıdaki kod başka bir şey yapmadan önce <code>errno</code>\'yu neden <code>saved</code> içine kopyalıyor?',
         code=r'''if (fopen(path, "r") == NULL) {
    int saved = errno;
    fprintf(stderr, "opening %s: %s\n", path, strerror(saved));
    return saved;
}''',
         options=['Çünkü errno\'yu art arda iki kez okumak tanımsız davranıştır',
                  'Çünkü strerror argüman olarak yalnızca yerel bir değişken kabul eder',
                  'Çünkü sonraki herhangi bir kütüphane çağrısı, fprintf bile, onu ezebilir',
                  'Çünkü if başladığında errno kendiliğinden 0\'a sıfırlanır'],
         ok=2,
         why='C: <code>errno</code> paylaşılan tek bir konumdur ve sorunu bildiren <code>fprintf</code> dâhil her kütüphane çağrısının onu değiştirmesine izin vardır. Kod dönene kadar errno ilgisiz bir olayı anlatıyor olabilir. Hemen kopyalamak nedeni korur. errno\'yu okumak zararsızdır, strerror her int\'i kabul eder ve errno\'yu kendiliğinden sıfırlayan bir şey yoktur.'),

    dict(kind='mc', title='static_assert Neyi Denetler',
         q='<code>static_assert(sizeof(Record) == 48, "Record layout changed");</code> hakkında hangi ifade doğrudur?',
         options=['Program başlarken, main çağrılmadan önce denetlenir',
                  'Derleme zamanında denetlenir ve NDEBUG onu kapatamaz',
                  'Sıradan bir assert gibi yayın derlemelerinden çıkarılır',
                  'Her Record oluşturulduğunda koşulu çalışma zamanında denetler'],
         ok=1,
         why='B: <code>static_assert</code> derleyici tarafından değerlendirilir; sabit ifade yanlışsa derleme iletiyle birlikte durur. Çalışma zamanında hiçbir maliyeti yoktur ve <code>NDEBUG</code> onu etkilemez; bu yüzden boyutlar, hizalamalar ve numaralandırma sayıları hakkındaki varsayımlar için doğru araçtır. C23\'ten önce anahtar sözcük <code>_Static_assert</code>\'tir; static_assert adını <code>&lt;assert.h&gt;</code> sağlar.'),

    dict(kind='output', title='Tek Durum, Dokunulmamış Çıktı',
         q='Ayrıştırıcı bir modül hata sözleşmesine uyuyor: bir durum döndürüyor ve başarısızlıkta çıkış parametresine yazmıyor. Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdlib.h>
typedef enum { ST_OK = 0, ST_BAD_FORMAT, ST_RANGE } Status;
static const char *const NAMES[] = { "ok", "bad format", "range" };

static Status parse_percent(const char *t, int *out)
{
    char *end;
    long v = strtol(t, &end, 10);
    if (end == t || *end != '\0') return ST_BAD_FORMAT;
    if (v < 0 || v > 100) return ST_RANGE;
    *out = (int)v;
    return ST_OK;
}

int main(void)
{
    const char *in[] = { "42", "", "4x", "250", "100" };
    for (int i = 0; i < 5; i++) {
        int v = -1;
        Status s = parse_percent(in[i], &v);
        printf("[%s] %s v=%d\n", in[i], NAMES[s], v);
    }
    return 0;
}
''',
         answer='<pre>[42] ok v=42\n[] bad format v=-1\n[4x] bad format v=-1\n[250] range v=-1\n[100] ok v=100\n</pre><p>Başarı 0\'dır ve her başarısızlığın kendi adlı değeri vardır; çağıran <code>if (s != ST_OK)</code> yazabilir ve nedenleri yine de ayırt edebilir. Boş dizgi ve "4x" biçim sınamasından geçemez; 250 dönüştürülür ama aralık sınamasına takılır. <code>*out</code>\'a yalnızca başarı yolunda yazıldığından her başarısız durumda <code>v</code> -1 olarak kalır; çağıran yarım kalmış bir sonucu değer sanamaz.</p>'),

    dict(kind='output', title='Bayat Bir errno',
         q='Bu program ne yazdırır? (Uzun rakam dizgileri her platformda <code>long</code> aralığının dışındadır.)',
         code=r'''#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>

int main(void)
{
    long v;

    errno = 0;
    v = strtol("99999999999999999999", NULL, 10);
    printf("%d %d\n", errno == ERANGE, v == LONG_MAX);
    v = strtol("5", NULL, 10);
    printf("%ld %d\n", v, errno == ERANGE);
    errno = 0;
    v = strtol("-99999999999999999999", NULL, 10);
    printf("%d %d\n", errno == ERANGE, v == LONG_MIN);
    errno = 0;
    v = strtol("5", NULL, 10);
    printf("%ld %d\n", v, errno == ERANGE);
    return 0;
}
''',
         answer='<pre>1 1\n5 1\n1 1\n5 0\n</pre><p>Taşan bir dönüştürme <code>LONG_MAX</code> (negatif sayı için <code>LONG_MIN</code>) döndürür ve <code>errno</code>\'yu ERANGE yapar. İkinci çağrı başarılıdır, ama errno\'yu temizleyen bir şey yoktur; eski ERANGE hâlâ oradadır ve bir denetim "5" için yanlışlıkla taşma bildirirdi. Son blokta olduğu gibi errno\'yu çağrıdan hemen önce sıfırlamak doğru sonucu verir.</p>'),

    dict(kind='output', title='assert İçinde İş',
         q='Bu dosya, bir yayın derlemesinin <code>-DNDEBUG</code> ile yaptığı gibi, <code>&lt;assert.h&gt;</code>\'ı içe almadan önce <code>NDEBUG</code> tanımlıyor. Ne yazdırır?',
         code=r'''#define NDEBUG
#include <assert.h>
#include <stdio.h>

static int pushes = 0;

static int push(int value)
{
    pushes++;
    return value >= 0;
}

int main(void)
{
    assert(push(1));             /* wrong: work inside assert */
    int ok = push(2);            /* right: work outside */
    assert(ok);
    assert(1 + 1 == 3);          /* would abort in a debug build */
    printf("pushes = %d, ok = %d\n", pushes, ok);
    return 0;
}
''',
         answer='<pre>pushes = 1, ok = 1\n</pre><p><code>NDEBUG</code> tanımlıyken her <code>assert(...)</code> hiçbir şeye açılır; ifade hiç değerlendirilmez. İlk <code>push</code> sessizce kaybolur, yanlış olan doğrulama bile programı durdurmaz. Yalnızca doğrulamanın dışında yazılan çağrı çalışır. Hata ayıklama derlemesinde bu program üçüncü doğrulamada dururdu. Bir doğrulamanın içine asla yan etkili bir ifade koymayın; yoksa yayın ve hata ayıklama derlemeleri farklı işler yapar.</p>'),

    dict(kind='classic', title='Dört Tür Hata',
         q='Ders notundaki dört hata türünü ve her birinin aracını sayın. Sonra sınıflandırın: (a) <code>malloc</code> NULL döndürür, (b) "s NULL olmamalı" diye belgelenmiş bir fonksiyon NULL alır, (c) <code>undefined reference to `sqrt\'</code>, (d) kullanıcı sayı beklenen yere "abc" yazar.',
         answer='<p><b>Derleme zamanı</b> hataları (sözdizimi, tür uyuşmazlığı) ve <b>bağlama zamanı</b> hataları (eksik tanımlar) kodda ya da derleme komutunda düzeltilir. Çalışma zamanında bir <b>programcı hatası</b> bozulmuş bir önkoşul ya da değişmezdir: bir hatadır, belgelenir ve <code>assert</code> ile yakalanır. Bir <b>ortam hatası</b> ise dünyanın meşru bir durumudur (eksik dosya, dolu disk, kötü girdi): gerçek bir denetim ve döndürülen bir durumla ele alınır; ne yapılacağına çağıran karar verir.</p><p>(a) ortam: denetleyin ve bildirin, asla assert kullanmayın. (b) programcı hatası: <code>assert(s != NULL)</code>; hata çağırandadır. (c) bağlama zamanı: <code>-lm</code> ekleyin. (d) ortam: <code>strtol</code> ile doğrulayıp kullanıcıya bildirin; yayın derlemesi de kötü girdiyi reddetmelidir.</p>'),

    dict(kind='classic', title='Hata Yönetimi Hatalarını Bulun',
         q='Bu fonksiyondaki hata yönetimi yanlışlarını sıralayın ve düzeltilmiş yapıyı taslak olarak verin.',
         code=r'''bool read_config(const char *path, Config *out)
{
    FILE *f = fopen(path, "r");
    assert(f != NULL);
    out->count = 0;
    char line[128];
    while (fgets(line, sizeof line, f) != NULL) {
        if (!parse_entry(line, &out->items[out->count])) {
            fprintf(stderr, "bad line: %s\n", strerror(errno));
            return false;
        }
        out->count++;
    }
    fclose(f);
    return true;
}''',
         answer='<p>1. <code>fopen</code> için <code>assert</code>: eksik dosya bir ortam hatasıdır ve <code>NDEBUG</code> altında denetim kaybolur, geriye NULL bir akış kalır. 2. <code>out</code> başarı bilinmeden değiştirilir; çağıran bir başarısızlıktan sonra yarı dolu bir sonuç görür. 3. Erken <code>return false</code> <code>f</code>\'yi sızdırır. 4. Ayrıştırma bir sistem çağrısı olmadığından ayrıştırma hatasından sonraki <code>strerror(errno)</code> bayat ya da anlamsız bir errno bildirir. 5. Döngüden sonra <code>ferror(f)</code> denetlenmez; bir okuma hatası olağan bir son gibi görünür. 6. <code>count</code>\'un <code>items</code> kapasitesini aşmasını engelleyen bir şey yoktur.</p><p>Düzeltilmiş yapı: yerel bir <code>Config tmp</code> doldurun; <code>f = fopen(...)</code>, NULL ise errno\'yu saklayın, bildirin ve <code>goto cleanup</code>; döngüde kapasiteyi ve ayrıştırma sonucunu denetleyip satır numarasını bildirin, sonra <code>goto cleanup</code>; döngüden sonra <code>if (ferror(f)) goto cleanup;</code>; ardından <code>*out = tmp; ok = true;</code>; tek bir <code>cleanup:</code> bloğu <code>f</code> NULL değilse onu kapatır ve <code>ok</code> döndürür.</p>'),
]
