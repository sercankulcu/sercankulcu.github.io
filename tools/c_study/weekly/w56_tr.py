# Hafta 56 çalışma soruları: Uzun Ömürlü C Kod Tabanlarının Bakımı.

QUESTIONS = [
    dict(kind='output',
         week=56,
         title='Ayrıştırıcı Davranışını Sabitlemek',
         q='Bu, notlardaki yenilenmiş <code>parse_record</code> fonksiyonudur; hatalı biçimli sayı için 0 döndürme eski davranışını korur. Program ne yazdırır?',
         code='#include <stdio.h>\n#include <string.h>\n#include <stdlib.h>\n#include <errno.h>\n#include <stdbool.h>\n\nstatic const char *skip_space(const char *s)\n{\n    while (*s == \' \' || *s == \'\\t\') s++;\n    return s;\n}\n\nstatic void trim_trailing(char *s)\n{\n    size_t n = strlen(s);\n    while (n > 0 && (s[n - 1] == \' \' || s[n - 1] == \'\\t\')) s[--n] = \'\\0\';\n}\n\nstatic bool parse_long(const char *text, long *out)\n{\n    if (text == NULL || *text == \'\\0\') return false;\n    errno = 0;\n    char *end;\n    long v = strtol(text, &end, 10);\n    if (end == text || errno == ERANGE) return false;\n    *out = v;\n    return true;\n}\n\nstatic bool parse_record(const char *line, char *out_name, size_t name_size,\n                         int *out_value)\n{\n    char work[256];\n    if ((size_t)snprintf(work, sizeof work, "%s", line) >= sizeof work) return false;\n    char *equals = strchr(work, \'=\');\n    if (equals == NULL) return false;\n    *equals = \'\\0\';\n    char *name = work;\n    while (*name == \' \' || *name == \'\\t\') name++;\n    trim_trailing(name);\n    if ((size_t)snprintf(out_name, name_size, "%s", name) >= name_size) return false;\n    const char *value_text = skip_space(equals + 1);\n    long v;\n    *out_value = parse_long(value_text, &v) ? (int)v : 0;\n    return true;\n}\n\nint main(void)\n{\n    const char *inputs[] = { "timeout = 30", "  name = 42  ", "noequals",\n                             "= 5", "empty =", "x = abc" };\n    for (size_t i = 0; i < sizeof inputs / sizeof inputs[0]; i++) {\n        char name[32] = { 0 };\n        int value = -999;\n        bool ok = parse_record(inputs[i], name, sizeof name, &value);\n        printf("\\"%s\\" -> %d \\"%s\\" %d\\n", inputs[i], ok ? 1 : 0, name, value);\n    }\n    return 0;\n}',
         answer='<pre>"timeout = 30" -&gt; 1 "timeout" 30\n"  name = 42  " -&gt; 1 "name" 42\n"noequals" -&gt; 0 "" -999\n"= 5" -&gt; 1 "" 5\n"empty =" -&gt; 1 "empty" 0\n"x = abc" -&gt; 1 "x" 0</pre><p>Eşittir işareti olmayan satır reddedilir ve iki çıktıya da dokunulmaz. Boş ad kabul edilir; boş ya da sayısal olmayan değer 0 olur ve bu, gerçek bir 0\'dan ayırt edilemez. Bunlar, bir davranış düzeltmesinden önce karakterizasyon testinin sabitlediği kuşkulu sonuçlardır.</p>'),

    dict(kind='classic',
         week=56,
         title='Yeniden Düzenlemeden Önce Karakterizasyon Testleri',
         q="Belirtimi olmayan, testsiz, 1990'lardan kalma bir C fonksiyonunu devraldınız. Karakterizasyon testi nedir, nasıl kurarsınız ve hata olduğuna inandığınız davranışı neden korursunuz?",
         answer='<p>Karakterizasyon testi, kodun olması gerekeni değil, şu anda yaptığını kaydeder. Fonksiyonu geniş bir girdi aralığıyla çağırın, çıktıları ne olursa olsun kaydedin ve kayıtları sınamalara çevirin. Bunları kapsam altında çalıştırın ve fonksiyon kapsanana dek durum ekleyin.</p><p>Yanlış davranış bilerek sabitlenir. Yeniden düzenleme sırasında bir test başarısız olursa nedenin yeniden düzenleme olduğunu bilirsiniz. Düzeltmeyi aynı adıma karıştırırsanız başarısız bir test hangi değişikliğin onu bozduğunu söyleyemez.</p><p>Yeniden düzenleme sonra küçük adımlarla ve her adımdan sonra testler çalıştırılarak sürer. Hata, eski davranışı kodlayan sınamaları tam olarak güncelleyen ayrı bir işlemede sonradan düzeltilir; böylece tek başına incelenip geri alınabilir.</p>'),

    dict(kind='mc', title='Boş Parametre Listesi',
         q=r'''Eski bir başlık dosyası <code>int process();</code> bildiriyor. C17 olarak derlendiğinde bu bildirim argümanlar hakkında ne söyler?''',
         options=[
             r'''process argüman almaz; tek argümanlı bir çağrı hatadır.''',
             r'''Argümanlar belirtilmemiştir ve çağrılar denetlenmez.''',
             r'''process, eski örtük varsayılan olan tek bir int alır.''',
             r'''process, ... ile bildirilmiş gibi değişken argümanlıdır.''',
         ], ok=1,
         why=r'''B: C23'ten önce, bir bildirimdeki boş parantezler "belirtilmemiş" demektir; her çağrı denetlenmeden derlenir ve argümanlar varsayılan yükseltmelere uğrar. "Argüman yok" diyen <code>int process(void)</code>'dir; C23 sonunda <code>()</code>'yi de aynı anlama getirir. Değişken argümanlı da değildir: böyle bir fonksiyon <code>...</code> içeren bir prototip ister.'''),

    dict(kind='mc', title='Hangi Adım Assembly\'yi Korur',
         q=r'''Saf bir fonksiyonu tek bir yeniden düzenleme adımından önce ve sonra <code>gcc -O2 -S</code> ile derleyip çıktıları karşılaştırıyorsunuz. Hangi adımda özdeş assembly beklersiniz?''',
         options=[
             r'''Bir bloğu başka bir dosyada static olmayan yeni bir fonksiyona çıkarmak.''',
             r'''Aynı dönüş değerlerini koruyarak atoi yerine strtol kullanmak.''',
             r'''K&amp;R biçimli tanımı aynı türlerle bir prototipe dönüştürmek.''',
             r'''Yeniden girilebilir olsun diye genel tamponu yerel bir diziye taşımak.''',
         ], ok=2,
         why=r'''C: K&amp;R biçimli tanımı prototipe dönüştürmek, yeniden adlandırmak, <code>const</code> eklemek ve bir sabite ad vermek makine kodunu değiştirmez; özdeş assembly davranışın değişmediğini kanıtlar. Başka dosyadaki bir fonksiyon bir çağrı ekler, <code>strtol</code> farklı bir kütüphane çağrısıdır, yerel tampon da sabit bir adreste değil yığında yaşar. Bu adımlar testlere muhtaçtır.'''),

    dict(kind='mc', title='Önce Hangi Borç Ödenir',
         q=r'''Bunlardan yalnızca birini düzeltecek vaktiniz var. Notlardaki akıl yürütme hangisini öne koyar?''',
         options=[
             r'''Sekiz yıldır kimsenin düzenlemediği, bilinen hatası olmayan 400 satırlık bir fonksiyon.''',
             r'''Bir ağ paketindeki alanın sabit boyutlu bir ayrıştırıcı tamponuna strcpy ile kopyalanması.''',
             r'''Kararlı ve iyi test edilmiş bir matematik kütüphanesine dağılmış eski register sözcükleri.''',
             r'''Gelecek ay silinmesi planlanan bir modüldeki tutarsız adlandırma.''',
         ], ok=1,
         why=r'''B: önce tehlike gelir; güvenilmeyen girdinin sınırsız kopyalanması, kodun geri kalanı temiz olsa bile bir bellek güvenliği açığıdır. Öbür üçü ya görünüşle ilgilidir ya da değişmeyen koddadır; orada bir düzeltme risk taşır ve hiçbir getirisi yoktur. Uzun fonksiyon, nasıl okunursa okunsun, öncelik değildir.'''),

    dict(kind='mc', title='Her Seferinde Bir Standart',
         q=r'''<code>-std=c89</code> ile derlenen bir kod tabanı her seferinde bir standart ilerletiliyor. Her adım neyi kaldırır?''',
         options=[
             r'''C99: K&amp;R tanımları; C11: örtük int; C23: <code>gets</code>.''',
             r'''C99: örtük int; C11: <code>gets</code>; C23: K&amp;R tanımları.''',
             r'''C99: <code>gets</code>; C11: K&amp;R tanımları; C23: örtük int.''',
             r'''C99: örtük int ve <code>gets</code>; C11: K&amp;R tanımları.''',
         ], ok=1,
         why=r'''B: C99 örtük int'i ve örtük fonksiyon bildirimlerini, C11 <code>gets</code>'i, C23 de K&amp;R tanımlarını kaldırdı ve <code>bool</code>, <code>true</code>, <code>false</code>'u anahtar sözcük yaptı. Her seferinde bir adım ilerlemek ve arada bütün test takımını çalıştırmak, her başarısızlığın bu değişikliklerden birine kadar izlenmesini sağlar.'''),

    dict(kind='output', title='atoi ile strtol',
         q=r'''Eski ayrıştırıcı <code>atoi</code>, yenilenmiş olan ise bitiş işaretçili <code>strtol</code> kullanıyor. Program her girdi için iki sonucu ve <code>strtol</code>'un kaç karakter tükettiğini yazdırıyor. Ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    const char *in[] = { "42", "  42  ", "42abc", "abc", "", "-7x" };
    for (int i = 0; i < 6; i++) {
        char *end;
        long v = strtol(in[i], &end, 10);
        printf("[%s] atoi=%d strtol=%ld used=%d\n", in[i],
               atoi(in[i]), v, (int)(end - in[i]));
    }
    return 0;
}''',
         answer=r'''<pre>[42] atoi=42 strtol=42 used=2
[  42  ] atoi=42 strtol=42 used=4
[42abc] atoi=42 strtol=42 used=2
[abc] atoi=0 strtol=0 used=0
[] atoi=0 strtol=0 used=0
[-7x] atoi=-7 strtol=-7 used=2</pre><p>İki fonksiyon da baştaki boşlukları atlar ve sayının parçası olmayan ilk karakterde durur; bu yüzden değerleri aynıdır. <code>strtol</code> ayrıca nerede durduğunu da söyler. "abc" ve boş dizgide hiçbir şey tüketilmez (used=0); yeni kod "sayı yok" ile "0"ı böyle ayırt eder, <code>atoi</code> ise ikisi için de 0 döndürür. "42abc" ikisince de 2 karakter tüketilerek kabul edilir; sondaki metni reddetmek için <code>*end</code>'in sonlandırıcı olduğunu denetlemek gerekir. Bütün girdiler aralık içindedir; bu yüzden <code>atoi</code> burada tanımlıdır.</p>'''),

    dict(kind='output', title='Sabitlenmiş Testler Fark Eder',
         q=r'''<code>CHECK</code> satırlarındaki beklenen değerler, eski <code>atoi</code> tabanlı ayrıştırıcıdan kaydedildi. Yeniden düzenleme sırasında bir geliştirici <code>new_parse</code>'ı hiç sayı yokken -1 döndürecek biçimde de değiştirdi. Test programı ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static int new_parse(const char *s)  /* the refactored parser */
{
    char *end;
    long v = strtol(s, &end, 10);
    return end == s ? -1 : (int)v;
}
static int checks, failures;
#define CHECK(in, want) do { checks++; int got = new_parse(in); \
    if (got != (want)) { failures++;                           \
        printf("FAIL \"%s\": got %d, pinned %d\n", in, got, want); } \
    } while (0)

int main(void)
{
    /* pinned from the legacy atoi version */
    CHECK("42", 42);
    CHECK("42abc", 42);
    CHECK("abc", 0);
    CHECK("", 0);
    printf("%d checks, %d failed\n", checks, failures);
    return 0;
}''',
         answer=r'''<pre>FAIL "abc": got -1, pinned 0
FAIL "": got -1, pinned 0
4 checks, 2 failed</pre><p>"42" ve "42abc" yine 42 verir. "abc" ve boş dizgi artık sabitlenmiş 0 yerine -1 verir ve testler bunu bildirir: bu bir davranış değişikliğidir. Değişiklik yeniden düzenlemeye karıştırıldığı için iki başarısızlık, yeniden düzenlemenin bir şeyi mi bozduğunu yoksa bilinçli düzeltmenin mi değiştirdiğini söyleyemez. Yeniden düzenleme boyunca <code>parse_record</code>'un TODO'suyla yaptığı gibi eski 0'ı koruyun, commit edin; değişikliği ise tam olarak bu iki sabitlenmiş sınamayı güncelleyen ayrı bir commit'te yapın.</p>'''),

    dict(kind='classic', title='K&R Biçimli Bir Fonksiyonu Okumak',
         q=r'''Bu fonksiyondaki eski yapıları, her birinin ne anlama geldiğini ve hangi standardın onu kaldırdığını ya da değiştirdiğini sayın. Sonra davranışını değiştirmeden modern sürümü yazın.''',
         code=r'''static count;

lookup(table, key)
char *table[];
char *key;
{
    register int i;
    for (i = 0; table[i]; i++)
        if (!strcmp(table[i], key)) { count++; return i; }
    return -1;
}''',
         answer=r'''<p><code>static count;</code> örtük int kullanır: <code>static int count;</code> demektir ve C99'dan beri geçersizdir. <code>lookup(table, key)</code>'in dönüş türü örtük int'tir ve K&amp;R biçimli bir tanımdır: parametre türleri ayrıca listelenir ve çağrılar bunlara göre denetlenmez; C23 bu tanımları kaldırır. <code>register</code> modern bir derleyicide hiçbir etki yapmaz. <code>key</code> üzerinden hiç yazılmaz; bu yüzden <code>const</code> olmalıdır.</p><pre>static int count;

int lookup(char *const table[], const char *key)
{
    for (int i = 0; table[i] != NULL; i++) {
        if (strcmp(table[i], key) == 0) {
            count++;
            return i;
        }
    }
    return -1;
}</pre><p>Tablo parametresi <code>const char *const table[]</code> değil <code>char *const table[]</code> olur: C, <code>char **</code>'ı <code>char *const *</code>'a örtük olarak dönüştürür ama <code>const char *const *</code>'a dönüştürmez; daha katı tür var olan çağıranları bozardı. Sayaç korunur, çünkü onu kaldırmak ayrı bir değişikliktir. Prototipi bir başlık dosyasına koyun, <code>-Wstrict-prototypes -Wold-style-definition</code> ile derleyin ve düzenlemeden önce davranışı karakterizasyon testleriyle sabitleyin.</p>'''),

    dict(kind='classic', title='Bir Geçiş Planı',
         q=r'''Bir ürün GCC 9 ve <code>-std=c89</code> ile derleniyor. GCC 14'e ve C17'ye taşınması gerekiyor. Adımları sıraya koyun ve her birinin neye karşı koruduğunu söyleyin.''',
         answer=r'''<p>1. Önce kodu teste alın: testi olmayan kısımlar için karakterizasyon testleri yazın ve önemli fonksiyonlar kapsanana kadar kapsam ölçümüyle çalıştırın. Bunlar olmadan sonraki hiçbir adım doğrulanamaz.</p><p>2. Test takımını eski derleyicide UBSan ve AddressSanitizer altında çalıştırın. Yeni bir derleyici farklı eniyileme yapar; bugün tesadüfen çalışan gizli tanımsız davranış bir "derleyici hatası" gibi ortaya çıkar. Bunu yalnızca tek bir şey değişmişken bulmak daha iyidir.</p><p>3. Standardı birer adım ilerletin: <code>c89</code>'dan <code>c99</code>'a (örtük int ve örtük bildirimler gider), oradan <code>c11</code>'e (<code>gets</code> gider), sonra <code>c17</code>'ye; her adımdan sonra bütün takımı çalıştırın ve <code>-Wstrict-prototypes -Wold-style-definition -Wmissing-prototypes</code> uyarılarını açın.</p><p>4. Derleyiciyi ayrı bir geçiş olarak değiştirin: ürünü derlediğiniz eniyileme düzeyinde, sanitizer'lar açıkken, ikinci görüş olarak clang ve <code>-fanalyzer</code> ile. Her adım kendi commit'idir; böylece bir başarısızlık bisect ile tek bir değişikliğe indirilebilir.</p>'''),
]
