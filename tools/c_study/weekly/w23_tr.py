# Study questions for "Programming with C", week 23 (Turkish edition).
# The first entries are copied unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=23,
        title="argv'nin Sonu",
        q='<code>main(int argc, char *argv[])</code> biçimindeki bir program <code>./prog 7</code> ile başlatılıyor. C standardı hangi ifadeyi garanti eder?',
        options=['<code>argv[1]</code> "7" metnini gösterir ve <code>argv[2]</code> tanımsız bir işaretçidir',
 '<code>argv[argc]</code> null işaretçidir; bu yüzden bir döngü ilk null girdide durabilir',
 '<code>argv[0]</code> her zaman kullanıcının program adından sonra yazdığı ilk argümandır',
 "Kabuk dönüştürmeyi bitirdikten sonra <code>argv[1]</code> tamsayı 7'yi tutar"],
        ok=1,
        why="B: <code>argv[argc]</code> null işaretçidir ve bu, <code>for (char **p = argv + 1; *p; p++)</code> yazmaya izin verir. A'da son argümandan sonraki işaretçi tanımsız değil, bu null işaretçidir. C yanlıştır, çünkü argv[0] programın çağrıldığı adıdır; D yanlıştır, çünkü her argüman bir dizgi olarak gelir.",
    ),
    dict(
        kind='output',
        week=23,
        title='strtol ve Bitiş İşaretçisi',
        q='Bu program ne yazdırır?',
        code='#include <stdio.h>\n#include <stdlib.h>\n#include <stddef.h>\n\nint main(void)\n{\n    const char *s;\n    char *end;\n    long v;\n\n    s = "12abc";\n    v = strtol(s, &end, 10);\n    printf("%ld [%s] %td\\n", v, end, end - s);\n\n    s = "abc";\n    v = strtol(s, &end, 10);\n    printf("%ld %d\\n", v, end == s);\n\n    s = "  -7";\n    v = strtol(s, &end, 10);\n    printf("%ld %d\\n", v, *end == \'\\0\');\n    return 0;\n}\n',
        answer='<pre>12 [abc] 2\n0 1\n-7 1\n</pre><p>"12abc" için dönüştürme ilk rakam olmayan karakterde durur; bu yüzden <code>end</code> "abc"yi gösterir, yani iki karakter ilerdedir. "abc" için hiçbir şey dönüştürülmez: sonuç 0\'dır ama <code>end == s</code> bunun bir sayı olmadığını ortaya koyar. "  -7" içinde baştaki boşluk ve işaret kabul edilir ve <code>end</code> sonlandırıcıya ulaşır. <code>atoi</code>\'nin çöpe attığı bilgi tam olarak budur.</p>',
    ),

    dict(kind='mc', title='Önce errno\'yu Sıfırlamak',
         q='Tam <code>strtol</code> kalıbında <code>errno = 0;</code> neden çağrıdan hemen önce yazılır?',
         options=['<code>strtol</code>, metin için hangi tabanı kullanacağına errno\'ya bakarak karar verir',
                  'Kütüphane fonksiyonları errno\'yu yalnızca ayarlar; eski bir ERANGE hâlâ orada olabilir',
                  'Bu satır olmadan <code>strtol</code> kendisine verilen her girdi için 0 döndürür',
                  'Bitiş işaretçisini sıfırlar; yoksa işaretçi eski değerini korumaya devam ederdi'],
         ok=1,
         why='B: Kütüphanede <code>errno</code>\'yu temizleyen hiçbir şey yoktur; bir fonksiyon başarısızlıkta onu ayarlar, aksi hâlde dokunmaz. İlgisiz eski bir hatadan kalan değer, başarılı bir dönüştürmeyi taşma gibi gösterir. errno\'nun taban seçimiyle ilgisi yoktur (A), dönüş değeri ona bağlı değildir (C) ve bitiş işaretçisine her çağrıda yazılır (D).'),

    dict(kind='mc', title='strtoul ve Eksi İşareti',
         q='<code>strtoul("-1", &amp;end, 10)</code> ne yapar?',
         options=['Başarısız olur: işaret bir rakam olmadığından <code>end</code> başlangıca eşittir',
                  'Başarısız olur ve <code>errno</code> ERANGE olur, çünkü -1 işaretsiz değildir',
                  'Başarılı olur ve eksiye çevrilmiş değer olan <code>ULONG_MAX</code>\'ı döndürür',
                  'Başarılı olur ve 1 döndürür, çünkü işaret karakteri atlanıp yok sayılır'],
         ok=2,
         why='C: <code>strtoul</code> isteğe bağlı bir işareti kabul eder, rakamları dönüştürür ve sonucu işaretsiz aritmetikte eksiye çevirir; böylece -1 hiçbir hata olmadan <code>ULONG_MAX</code> olur ve <code>end</code> sonlandırıcıyı gösterir. Olağan kalıptaki her denetim geçer. Bu yüzden işaretsiz değer ayrıştıran kod, baştaki <code>-</code> işaretini kendisi reddetmelidir.'),

    dict(kind='mc', title='stdout\'ta Dostça Bir İleti',
         q='Bir süzgeç sonuçlarını <code>stdout</code>\'a yazıyor, ardından <code>printf("Processing complete!\\n");</code> çağırıyor. Bu son satırdaki sorun nedir?',
         options=['Sorun yoktur; bir özet satırı kullanıcıya yardım eder, zarar vermez',
                  'Borudaki bir sonraki aracın okuduğu verinin bir parçası olur',
                  'Programın çıkış durumunu sıfırdan farklı bir değere çevirir',
                  'Kaybolur, çünkü main dönmeden önce stdout boşaltılmaz'],
         ok=1,
         why='B: <code>stdout</code> başka bir programın okuduğu kanaldır; <code>prog | next</code> içinde ileti <code>next</code>\'e bir kayıt daha olarak ulaşır. İlerleme ve özet iletileri, çıktı yönlendirildiğinde de uçbirimde kalan <code>stderr</code>\'e yazılır. printf çıkış durumunu değiştirmez ve tamponlu çıktı olağan sonlanmada boşaltılır.'),

    dict(kind='output', title='Tamsayıları Doğrulamak',
         q='<code>parse_int</code>, ders notundaki tam kalıbın kısa yazılmış hâlidir. Bu program ne yazdırır? (Son dizgi, <code>long</code> 32 ya da 64 bit olsun, 32 bitlik bir <code>int</code> için fazla büyüktür.)',
         code=r'''#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>

static int parse_int(const char *text, int *out)
{
    char *end;
    errno = 0;
    long v = strtol(text, &end, 10);
    if (end == text || *end != '\0' || errno == ERANGE
        || v < INT_MIN || v > INT_MAX) return 0;
    *out = (int)v;
    return 1;
}

int main(void)
{
    const char *in[] = { "42", "", "12abc", " -7", "99999999999" };
    for (int i = 0; i < 5; i++) {
        int v = -1, ok = parse_int(in[i], &v);
        printf("[%s] %s %d\n", in[i], ok ? "ok " : "bad", v);
    }
    return 0;
}
''',
         answer='<pre>[42] ok  42\n[] bad -1\n[12abc] bad -1\n[ -7] ok  -7\n[99999999999] bad -1\n</pre><p>Boş dizgide hiçbir şey dönüştürülmez, dolayısıyla <code>end == text</code> olur. "12abc" için <code>end</code> harfte kalır, yani sondaki çöp reddedilir. Baştaki boşluk ve işaret kabul edilir; bu yüzden " -7" geçerlidir. Son değer ya <code>long</code>\'u taşırır (ERANGE) ya da <code>int</code> aralık denetimine takılır. Başarısızlıkta <code>*out</code>\'a hiç yazılmaz, bu yüzden <code>v</code> -1 olarak kalır.</p>'),

    dict(kind='output', title='Bir argv Dizisini Dolaşmak',
         q='Aşağıdaki dizi, <code>./prog -v data.txt "two words"</code> için sistemin <code>main</code>\'e verdiği yapının aynısıdır. Program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <string.h>

static void show(int argc, char *argv[])
{
    printf("argc=%d name=%s\n", argc, argv[0]);
    for (char **p = argv + 1; *p != NULL; p++) {
        if (strcmp(*p, "-v") == 0)
            puts("  option -v");
        else
            printf("  arg '%s' (%zu chars)\n", *p, strlen(*p));
    }
    printf("argv[argc] is %s\n", argv[argc] == NULL ? "NULL" : "?");
}

int main(void)
{
    char *args[] = { "./prog", "-v", "data.txt", "two words", NULL };
    show(4, args);
    return 0;
}
''',
         answer='<pre>argc=4 name=./prog\n  option -v\n  arg \'data.txt\' (8 chars)\n  arg \'two words\' (9 chars)\nargv[argc] is NULL\n</pre><p>Sayıma program adı da girer; dört dizgi <code>argc</code>\'yi 4 yapar ve gerçek argümanlar <code>argv[1]</code>\'den başlar. İşaretçi döngüsü son argümandan sonra her zaman gelen null girdide durur; <code>argv[argc]</code>\'nin NULL olmasının nedeni de budur. Tırnakları kabuk zaten kaldırmıştır; bu yüzden "two words" dokuz karakterlik tek bir argümandır.</p>'),

    dict(kind='classic', title='Aralıklı Bir Sayı Ayrıştırıcısı',
         q='Yalnızca 1 ile 65535 arasında, önünde ve ardında başka bir şey olmayan ondalık bir tamsayıyı kabul eden ve başarısızlıkta <code>*out</code>\'a dokunmayan <code>bool parse_port(const char *text, int *out)</code> fonksiyonunu yazın. Her denetimin hangi kötü girdiyi reddettiğini söyleyin.',
         answer='<pre>bool parse_port(const char *text, int *out)\n{\n    if (text == NULL || *text == \'\\0\') {\n        return false;                 /* empty */\n    }\n    errno = 0;\n    char *end;\n    long v = strtol(text, &amp;end, 10);\n    if (end == text)      return false;   /* no digits        */\n    if (*end != \'\\0\')     return false;   /* trailing rubbish */\n    if (errno == ERANGE)  return false;   /* beyond long      */\n    if (v &lt; 1 || v &gt; 65535) return false; /* outside the range */\n    *out = (int)v;\n    return true;\n}</pre><p>Aralık denetimi negatif sayıları ve sıfırı da reddeder. Baştaki boşluk ya da <code>+</code> işareti de reddedilecekse önce <code>isdigit((unsigned char)text[0])</code> sınanmalıdır, çünkü <code>strtol</code> ikisini de kabul eder. <code>*out</code>\'a yalnızca son satırda yazmak, çağıranın değişkenini her başarısızlık yolunda olduğu gibi bırakır.</p>'),

    dict(kind='classic', title='Tampondan Uzun Bir Satır',
         q='Bir döngü <code>char line[256]</code> içine <code>fgets(line, sizeof line, stdin)</code> ile okuyor. Bir girdi satırı 300 karakterse ne olur, bunu nasıl saptarsınız ve satırın geri kalanıyla ne yapmalısınız?',
         answer='<p><code>fgets</code> en çok 255 karakter ve bir sonlandırıcı saklar; ilk çağrı satır sonu olmadan ilk 255 karakteri döndürür, sonraki çağrı kalan 45 karakteri ayrı bir satırmış gibi döndürür. Tek bir girdi satırı sessizce iki kayda dönüşür; iki parça da geçerliyse (uzun bir rakam dizisi, bir yapılandırma değeri) program yanlış veriyi kabul eder.</p><p>Bunu eksik satır sonundan anlarsınız: <code>if (strchr(line, \'\\n\') == NULL &amp;&amp; !feof(stdin))</code> satırın sığmadığını gösterir (<code>feof</code> sınaması satır sonu olmayan son satıra izin verir). Sonra durumu bildirin ve kalanı boşaltın: <code>int c; while ((c = getchar()) != \'\\n\' &amp;&amp; c != EOF) { }</code>; kaydın yarısını işlemek yerine onu atlayın.</p>'),

    dict(kind='classic', title='Kurallara Uyan Bir Komut Satırı Aracı',
         q='Bir Unix süzgecinin bir boru hattında çalışabilmesi için uyması gereken kuralları sıralayın ve her biri bozulduğunda bir betikte ne ters gittiğini söyleyin.',
         answer='<p><b>Sonuçlar stdout\'a, tanı iletileri stderr\'e.</b> Yoksa <code>prog &gt; out.txt</code> hataları dosyanın içine gizler ve borudaki bir sonraki araç hata metnini veri olarak okur.</p><p><b>Başarıda 0, başarısızlıkta sıfırdan farklı çıkış durumu.</b> <code>prog &amp;&amp; next</code>, <code>if</code> ve <code>$?</code> buna dayanır; her zaman 0 döndüren bir program her başarısızlığı başarı gibi gösterir.</p><p><b>Dosya adı verilmediğinde standart girdiden okumak.</b> Böylece <code>cat data | prog</code> ve <code>other | prog</code> geçici dosya gerekmeden çalışır.</p><p><b>Başarıda fazladan bir şey yazmamak.</b> "done" satırı bir sonraki aracın girdisinde bir kayıt olur. Hata iletileri de <code>argv[0]</code> ile başlamalıdır; uzun bir boru hattında kullanıcı hangi programın yakındığını ancak böyle görür.</p>'),
]
