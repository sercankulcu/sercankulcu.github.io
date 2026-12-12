# Hafta 31 çalışma soruları: Komut Satırı Arayüzleri ve Ortam (Türkçe sürüm).
# Kod ve program çıktıları İngilizce sürümle aynıdır.

CODE_ATEXIT = r'''#include <stdio.h>
#include <stdlib.h>

static void first(void)  { puts("first handler"); }
static void second(void) { puts("second handler"); }

static void fail(const char *why)
{
    printf("fatal: %s\n", why);
    exit(EXIT_FAILURE);
}

int main(void)
{
    atexit(first);
    atexit(second);
    puts("working");
    fail("disk full");
    puts("never printed");
    return 0;
}
'''

CODE_PARSE = r'''#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
static int parse_long(const char *text, long *out)
{
    char *end;
    if (*text == '\0') return 0;
    errno = 0;
    long value = strtol(text, &end, 10);
    if (*end != '\0' || errno == ERANGE) return 0;
    *out = value;
    return 1;
}

int main(void)
{
    const char *in[] = { "42", "", "12abc", "-7", " 5",
                         "99999999999999999999" };
    for (int i = 0; i < 6; i++) {
        long v = 0;
        if (parse_long(in[i], &v)) printf("[%s] -> %ld\n", in[i], v);
        else printf("[%s] rejected\n", in[i]);
    }
    return 0;
}
'''

CODE_ARGS = r'''#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void)
{
    char *args[] = { "tool", "-v", "-n", "3", "--", "-x.txt",
                     "b.txt", NULL };
    int count = 7, verbose = 0, n = 1, i = 1;
    for (; i < count && args[i][0] == '-'; i++) {
        if (strcmp(args[i], "--") == 0) { i++; break; }
        if (strcmp(args[i], "-v") == 0) verbose = 1;
        else if (strcmp(args[i], "-n") == 0 && i + 1 < count)
            n = atoi(args[++i]);
        else printf("unknown option %s\n", args[i]);
    }
    printf("verbose=%d n=%d\n", verbose, n);
    for (; i < count; i++) printf("operand %s\n", args[i]);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=31, title='Programdan Çıkış Yolları',
         q='Bir program, geçici bir dosyayı silen bir temizlik fonksiyonunu <code>atexit</code> ile kaydediyor. Hangi durumda dosya yine de silinir?',
         options=['Program, bir yardımcı fonksiyonun derinliklerinden <code>_Exit(1)</code> çağırır.',
                  'Program, bozuk veri algıladıktan sonra <code>abort()</code> çağırır.',
                  'Program, bir yardımcı fonksiyonun derinliklerinden <code>exit(1)</code> çağırır.',
                  'Program, işin ortasında bir bellek erişim ihlaliyle öldürülür.'],
         ok=2,
         why='C: <code>exit</code> (tıpkı <code>main</code>\'den dönmek gibi) kayıtlı işleyicileri çalıştırır ve akışları boşaltır. <code>_Exit</code> ve <code>abort</code> ikisini de atlar; ölümcül bir sinyal ise işleyicilere hiç ulaşmaz. Bu yüzden her koşulda yapılması gereken temizlik tek başına <code>atexit</code>\'e güvenemez.'),
    dict(kind='mc', title='Adı Tireyle Başlayan Bir Dosya',
         q="Bir kullanıcı, kurallara uygun yazılmış bir süzgeci <code>-report.txt</code> adlı bir dosya üzerinde çalıştırmak istiyor. Hangi komut çalışır?",
         options=["<code>./filter -report.txt</code>, çünkü getopt dosya adlarının <code>.txt</code> ile bittiğini bilir.",
                  "<code>./filter -- -report.txt</code>, çünkü <code>--</code> seçenekleri sonlandırır.",
                  "<code>./filter - -report.txt</code>, çünkü <code>-</code> bir sonraki sözcüğü dosya olarak işaretler.",
                  "<code>./filter -o -report.txt</code>, çünkü <code>-o</code> bir sonraki sözcüğü değer olarak alır."],
         ok=1,
         why="B: <code>--</code>'den sonraki her argüman, tireyle başlasa bile bir işlenendir; getopt da <code>optind</code>'i onu gösterecek biçimde bırakır. A, <code>-r</code>, <code>-e</code> ve benzeri seçenekler olarak ayrıştırılırdı. Tek başına <code>-</code> geleneksel olarak standart girdi anlamına gelir; <code>-o</code> ise bir girdiyi değil, çıktı dosyasını adlandırır. <code>./-report.txt</code> yolu da işe yarardı."),
    dict(kind='mc', title='Hangi Katman Kazanır?',
         q="Süzgeç önekini bir yapılandırma dosyasından, <code>FILTER_PREFIX</code> ortam değişkeninden ve <code>-p</code> seçeneğinden okuyor. Kullanıcı <code>FILTER_PREFIX='env: ' ./filter -p 'flag: '</code> komutunu çalıştırıyor; dosyada da <code>prefix = file:</code> yazıyor. Hangi önek kullanılır?",
         options=["<code>file:</code>, çünkü yapılandırma dosyası kalıcı bir tercihi kaydeder.",
                  "<code>env: </code>, çünkü ortam, seçeneklerden sonra okunur.",
                  "<code>flag: </code>, çünkü komut satırı en özel katmandır.",
                  "Hiçbiri; ayarlar çeliştiği için program bir hatayla durmalıdır."],
         ok=2,
         why="C: katmanlar varsayılanlar, dosya, ortam, komut satırı sırasıyla uygulanır ve her biri öncekini geçersiz kılar. En özel kaynak kazanır; böylece bir bayrak, ne dosyayı ne de oturumu değiştirmeden tek bir çalıştırmayı değiştirir. Katmanların çelişmesi hata değil, olağan durumdur; bir <code>--show-config</code> seçeneği kullanıcının hangi katmanın kazandığını görmesine yardım eder."),
    dict(kind='mc', title='256 Çıkış Durumu',
         q="Bir program, özel bir başarısızlığı bildirmek için <code>exit(256)</code> ile sona eriyor. Bir kabuk betiği <code>$?</code> içinde hangi durumu görür?",
         options=["256, çünkü <code>exit</code> <code>int</code> argümanının tamamını üst sürece iletir.",
                  "1, çünkü sıfır olmayan her argüman genel başarısızlık koduna çevrilir.",
                  "255, çünkü büyük değerler kabuğun gösterebileceği en büyük duruma kırpılır.",
                  "0, çünkü çıkış durumunun yalnızca düşük sekiz biti üst sürece ulaşır."],
         ok=3,
         why="D: üst süreç yalnızca düşük sekiz biti alır; 256 ikili tabanda 1 0000 0000 olduğu için betik 0, yani başarı görür. Başarısızlık sessizce başarı olarak bildirilir. Çıkış kodlarını 0 ile 125 arasında tutun; 128'in üstündeki değerler geleneksel olarak sürecin bir sinyalle öldürüldüğü anlamına gelir."),
    dict(kind='output', title='Derinden Çıkmak',
         q='Bu program ne yazdırır?',
         code=CODE_ATEXIT,
         answer="<pre>working\nfatal: disk full\nsecond handler\nfirst handler</pre><p><code>fail</code> içinden çağrılan <code>exit</code> programı hemen bitirir; bu yüzden <code>main</code>'deki son <code>puts</code> hiç çalışmaz. Süreç sona ermeden önce <code>exit</code>, kayıtlı işleyicileri kayıt sırasının tersiyle çağırır, ardından akışları boşaltır; bu yüzden işleyicilerin çıktısı yine görünür. Çıkış durumu 1'dir.</p>"),
    dict(kind='output', title='Bir Sayıyı Doğrulamak',
         q='Bu program ne yazdırır? (5\'ten önceki boşluğa dikkat edin.)',
         code=CODE_PARSE,
         answer="<pre>[42] -&gt; 42\n[] rejected\n[12abc] rejected\n[-7] -&gt; -7\n[ 5] -&gt; 5\n[99999999999999999999] rejected</pre><p><code>strtol</code>, sayıya ait olamayacak ilk karakterde durur ve onun konumunu <code>end</code> içine yazar; <code>*end == '\\0'</code> koşulu <code>abc</code> gibi sondaki fazlalıkları reddeder. Baştaki boşlukları atlar; bu yüzden <code>\" 5\"</code> kabul edilir. Yirmi basamaklı sayı hiçbir <code>long</code>'a sığmaz; <code>strtol</code> <code>errno</code>'yu <code>ERANGE</code> yapar ve değer sessizce kırpılmak yerine reddedilir.</p>"),
    dict(kind='output', title='Elle Yazılmış Bir Seçenek Döngüsü',
         q='<code>args</code> dizisi <code>argv</code>\'nin yerini tutuyor. Bu program ne yazdırır?',
         code=CODE_ARGS,
         answer="<pre>verbose=1 n=3\noperand -x.txt\noperand b.txt</pre><p>Döngü <code>-v</code>'yi, ardından <code>-n</code>'yi değeri 3 ile birlikte tüketir (<code>++i</code> değerin üzerinden atlar). <code>--</code>'ye gelince ayırıcının ötesine geçer ve durur; bu yüzden <code>-x.txt</code> tireyle başlasa da işlenen sayılır. İkinci döngü aynı <code>i</code>'den devam eder; <code>optind</code>'den başlayan bir işlenen döngüsü de böyle yapardı.</p>"),
    dict(kind='classic', title='Yardım ve Hatalar Nereye Gider',
         q="Bir araç, kullanım metnini hem <code>--help</code> için hem de bilinmeyen bir seçenekten sonra <code>stderr</code>'e yazıyor ve iki durumda da 1 durumuyla çıkıyor. Bunun nesi yanlıştır, araç bunun yerine ne yapmalıdır?",
         answer="<p><code>--help</code> için kullanım metni, kullanıcının istediği şeydir: programın çıktısıdır, bu yüzden bir sayfalayıcıya ya da <code>grep</code>'e aktarılabileceği <code>stdout</code>'a gider; istek başarılı olduğu için durum da 0 olmalıdır.</p><p>Bilinmeyen bir seçenekten sonra kullanıcının istediği hiçbir şey üretilmemiştir; ileti ve kullanım metni birer tanı iletisidir. <code>stderr</code>'e giderler; böylece çıktı yönlendirildiğinde görünür kalır ve bir iş hattına karışmazlar. Durum sıfırdan farklı olmalıdır; gelenekte 2 hatalı kullanım demektir ve bir betiğin kullanım hatasını çalışma zamanı hatasından (1) ayırmasını sağlar.</p>"),
    dict(kind='classic', title='getenv Kullanımındaki Sorunları Bulun',
         q="Kullanıcının yapılandırma dosyasının yolunu kuran bu fonksiyondaki üç sorunu bulun.",
         code=r'''char config_path[64];

void find_config(void)
{
    char *home = getenv("HOME");
    strcpy(config_path, home);
    strcat(config_path, "/.toolrc");
}''',
         answer="<p>1. <code>HOME</code> tanımlı değilse <code>getenv</code> <code>NULL</code> döndürür ve <code>strcpy</code> bir boş işaretçiye erişir. Bir yedek değer ya da bir hata gerekir.</p><p>2. Değer kullanıcının denetimindedir ve uzunluğu denetlenmez: uzun bir <code>HOME</code>, 64 baytlık diziyi taşırır. Ortam değerleri, tıpkı <code>argv</code> gibi güvenilmeyen girdidir.</p><p>3. Kırpılmış ya da başarısız bir yol hiç bildirilmez. Daha güvenli bir sürüm:</p><pre>const char *home = getenv(\"HOME\");\nif (home == NULL) home = \".\";\nint n = snprintf(config_path, sizeof config_path,\n                 \"%s/.toolrc\", home);\nif (n &lt; 0 || (size_t)n &gt;= sizeof config_path) {\n    return false;              /* path too long: report it */\n}</pre><p>(<code>getenv</code>'den gelen işaretçi sonrası için saklanacak olsaydı kopyalanması da gerekirdi, çünkü sonraki bir <code>setenv</code> onu geçersiz kılabilir.)</p>"),
    dict(kind='classic', title='Kütüphane İçinde exit',
         q="Bir ayrıştırma kütüphanesi bozuk bir satırla karşılaşınca <code>exit(1)</code> çağırıyor. Bu neden kötü bir tasarımdır, kütüphane bunun yerine ne yapmalıdır?",
         answer="<p>Bir başarısızlığın ne anlama geldiğini yalnızca program bilir. Kütüphaneyi kullanan bir metin düzenleyici bir ileti gösterip kullanıcının dosyayı düzeltmesine izin vermek isteyebilir; bir sunucu tek bir isteği reddedip çalışmayı sürdürmek isteyebilir. <code>exit</code> bu kararı çağırandan alır ve bütün süreci bitirir; <code>atexit</code> ile kaydedilmemiş her temizliği, örneğin kaydedilmemiş bir belgeyi ya da açık bir işlemi atlar.</p><p>Kütüphane bir durum döndürmeli (bir hata kodu ya da <code>false</code> ile birlikte satır numarası gibi ayrıntılar) ve kararı çağırana bırakmalıdır. Programı bitirmeye yalnızca programın bütününü bilen <code>main</code> karar vermelidir.</p>"),
]
