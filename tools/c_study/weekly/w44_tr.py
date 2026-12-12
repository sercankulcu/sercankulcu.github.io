# Hafta 44 çalışma soruları: Ortak Geliştirme ve Kod İncelemesi.

QUESTIONS = [
    dict(kind='output',
         week=44,
         title='Ters Çevrilmiş strcmp',
         q='Bir gözden geçiren, hatalı bir koşulu amaçlanan koşulla karşılaştırdı. Bu program ne yazdırır?',
         code='#include <stdio.h>\n#include <string.h>\n\nint main(void)\n{\n    const char *keys[] = { "timeout", "name", "retries" };\n    for (int i = 0; i < 3; i++) {\n        int buggy = strcmp(keys[i], "timeout") ? 1 : 0;\n        int fixed = strcmp(keys[i], "timeout") == 0 ? 1 : 0;\n        printf("%-8s buggy=%d fixed=%d\\n", keys[i], buggy, fixed);\n    }\n    return 0;\n}',
         answer='<pre>timeout  buggy=0 fixed=1\nname     buggy=1 fixed=0\nretries  buggy=1 fixed=0</pre><p><code>strcmp</code> dizgiler eşit olunca 0 döndürür; bu yüzden yalın koşul "timeout" dışındaki her anahtar için doğrudur. İncelenen yamada bu, öbür her anahtarın zaman aşımını ayarlamasına yol açtı. Derleyici bunun için uyarı veremez.</p>'),

    dict(kind='classic',
         week=44,
         title='Yalnızca Yeşil Satırları İncelemek',
         q='Bir çekme isteği (pull request) çoğunlukla eklemelerden oluşuyor, ama "temizlik" diyerek <code>if (len &gt;= sizeof buf) return -1;</code> satırını da siliyor. Bir C diff\'inde yalnızca eklenen satırları incelemek neden risklidir? Bellek güvenliği denetim listesinden üç denetim ve her birinin yakaladığı kusuru belirtin.',
         answer='<p>Kod silmek de tıpkı kod eklemek gibi kusur getirebilir ve göz eklemelere çekilir. Silinen bir sınır denetimi, <code>free</code> çağrısı ya da NULL koruması eklenen yarıda iz bırakmaz; yalnızca silinen satırlarda görünür. Kırmızı yarıyı yeşil kadar dikkatle okuyun ve silinen korumanın hangi hatayı giderdiğini görmek için <code>git log -S</code> çalıştırın.</p><p>Listeden üç denetim: (1) her ayırma NULL için denetlenir; bu, başarısızlıkta null işaretçi erişimini yakalar; (2) her arabellek yazımı sınırlıdır ve sonlandırıcıya yer bırakır; bu, <code>strcpy</code> ya da sınırsız bir <code>%s</code> kaynaklı yığın ve heap taşmalarını yakalar; (3) erken dönüşler dahil her yol, ayırdığını serbest bırakır; bu, sızıntıları ve temizlik etiketiyle çift serbest bırakmayı yakalar.</p>'),

    dict(kind='mc', week=44, title='Birleştirme mi, Rebase mi',
         q='Bu hafta <code>git merge</code> ile <code>git rebase</code> arasında seçim için hangi kuralı önerir?',
         options=[
             'Birleştirmeden önce her dalı rebase etmek; geçmiş hep doğrusal kalır.',
             'Yalnızca kendi gönderilmemiş işinizi birleştirmek; paylaşılanı rebase etmek.',
             'Yalnızca kendi gönderilmemiş işinizi rebase etmek; başkalarının çektiğini birleştirmek.',
             'Hiç rebase etmemek; çünkü rebase yeniden oynattığı işlemeleri kaybeder.',
         ], ok=2,
         why='C: rebase işlemeleri yeniden oynatır ve onlara yeni kimlikler verir. Kendi gönderilmemiş dalınızda bu yalnızca geçmişi düzenler; ama başkasının çektiği bir dalda onların elindeki geçmişi yeniden yazar ve bir sonraki çekme işlemi yinelenen işlemeler ya da çakışmalar getirir. Rebase işleme kaybetmez; B seçeneği ise kuralı tersine çevirir.'),

    dict(kind='mc', week=44, title='Denetim Listesinde Bir realloc',
         q='Bir yama bir tamponu aşağıdaki gibi büyütüyor. İnceleme listesi ilk satırı işaretliyor. Kusur nedir?',
         code='buf = realloc(buf, new_size);\nif (buf == NULL) return -1;',
         options=[
             'realloc bloğu taşıyabilir; bu yüzden önce eski buf serbest bırakılmalıdır.',
             'Başarısızlıkta eski blok ayrılmış kalır, ama ona giden tek işaretçi kaybolur.',
             'Yeni boyut eskisinden büyükse realloc hiçbir zaman başarısız olmaz.',
             'Yeni boyut eskisinin katı olmalıdır; yoksa realloc başarısız olur.',
         ], ok=1,
         why='B: <code>realloc</code> başarısız olunca NULL döndürür ve özgün bloğa dokunmaz. Sonucu doğrudan <code>buf</code>\'a atamak o bloğa giden tek işaretçinin üzerine yazar; blok sızar ve veri kaybolur. Sonucu geçici bir değişkene atayın, denetleyin, sonra <code>buf</code>\'ı değiştirin. Eski bloğu kendiniz serbest bırakmak ise realloc başarılı olduğunda çift serbest bırakma olur.'),

    dict(kind='mc', week=44, title='Bir Sonraki Sürüm Numarası',
         q='Bir kütüphane 2.3.1 sürümünde. Bir sonraki sürüm yeni bir <code>config_reload()</code> fonksiyonu ekliyor ve bir bellek sızıntısını düzeltiyor; var olan hiçbir fonksiyon, tür ya da yapı değişmiyor. Anlamsal sürümlemeye göre yeni sürüm ne olmalıdır?',
         options=[
             '2.3.2; çünkü daha önce var olan hiçbir şey değişmedi.',
             '2.4.0; çünkü geriye dönük uyumlu yeni bir işlev eklendi.',
             '3.0.0; çünkü bir fonksiyon eklemek kütüphane arayüzünü değiştirir.',
             '2.4.1; çünkü hem yeni bir özellik hem bir hata düzeltmesi var.',
         ], ok=1,
         why='B: var olan kullanıcıları çalışır durumda bırakan yeni işlev bir MINOR artışıdır ve PATCH numarası 0\'a döner. Hata düzeltmesi de bu sürüme katılır. Yalnızca PATCH artırmak, sürümü denetleyen kullanıcılardan yeni fonksiyonu gizler; MAJOR ise tüketicilerin kodunu değiştirmeye zorlayan ya da derlenmiş programları bozan değişiklikler içindir.'),

    dict(kind='mc', week=44, title='İki Bulguyu Etiketlemek',
         q='Bir yamayı incelerken <code>buf</code>\'ın bir hata yolunda sızdığını ve snake_case kullanan bir dosyada yeni bir değişkenin camelCase ile adlandırıldığını görüyorsunuz. İki yorum nasıl etiketlenmelidir?',
         options=[
             'İkisi de nit; çünkü hiçbiri programı hemen çökertmez.',
             'Sızıntı için suggestion, adlandırma biçemi için blocking.',
             'İkisi de question; hangisinin önemli olduğuna yazar karar versin.',
             'Sızıntı için blocking, adlandırma biçemi için nit.',
         ], ok=3,
         why='D: sızıntı bir kusurdur ve birleştirmeden önce düzeltilmelidir; biçem uyuşmazlığı küçük bir konudur ve yazar katılmıyorsa göz ardı edebilir. Etiket olmadan iki yorum aynı görünür ve yazar hangisinin birleştirmeyi engellediğini tahmin etmek zorunda kalır. question, bulduğunuz bir kusur için değil, anlamadığınız bir şey için kullanılır.'),

    dict(kind='output', week=44, title='sscanf Ne Döndürür',
         q='Gözden geçirilmiş <code>config_reload</code>, <code>sscanf(line, "%31s = %63s", ...)</code> çağrısının 2 döndürdüğünü denetler, döndürmezse satırı atlar. Bu program ne yazdırır?',
         code='#include <stdio.h>\n\nint main(void)\n{\n    const char *lines[] = { "timeout = 30", "name=server",\n                            "# comment", "", "retries = 3 x" };\n    for (int i = 0; i < 5; i++) {\n        char key[32] = "-", value[64] = "-";\n        int r = sscanf(lines[i], "%31s = %63s", key, value);\n        printf("%d key=%s value=%s\\n", r, key, value);\n    }\n    return 0;\n}',
         answer='<pre>2 key=timeout value=30\n1 key=name=server value=-\n1 key=# value=-\n-1 key=- value=-\n2 key=retries value=3</pre><p><code>%s</code> yalnızca boşlukta durur; bu yüzden <code>name=server</code> tek bir anahtar olur ve biçimdeki <code>=</code> eşleşecek bir şey bulamaz. <code>#</code> anahtar olarak okunur, ardından <code>c</code> karakteri <code>=</code> ile eşleşmez. Boş satırda girdi ilk dönüşümden önce biter; sonuç EOF (-1) olur. Değerden sonraki fazla metin hiç okunmaz. Bu durumları yalnızca dönüş değeri ayırt eder; dönüş değerini yok sayan özgün yamanın ilklenmemiş tamponlar kullanmasının nedeni budur.</p>'),

    dict(kind='output', week=44, title='Tek Temizlik Etiketi',
         q='Bu fonksiyon, gözden geçirilmiş <code>config_reload</code>\'daki tek çıkışlı kalıbı izler. <code>fail_at</code>, birinci ya da ikinci adımdan sonra bir başarısızlığı taklit eder. Program ne yazdırır?',
         code='#include <stdio.h>\n#include <stdlib.h>\n\nstatic int load(int fail_at)\n{\n    int status = -1;\n    char *a = NULL, *b = NULL;\n    a = malloc(16);\n    if (a == NULL || fail_at == 1) goto cleanup;\n    b = malloc(16);\n    if (b == NULL || fail_at == 2) goto cleanup;\n    status = 0;\ncleanup:\n    printf("fail_at=%d a=%s b=%s status=%d\\n", fail_at,\n           a ? "set" : "NULL", b ? "set" : "NULL", status);\n    free(b);\n    free(a);\n    return status;\n}\n\nint main(void)\n{\n    for (int f = 0; f <= 2; f++) load(f);\n    return 0;\n}',
         answer='<pre>fail_at=0 a=set b=set status=0\nfail_at=1 a=set b=NULL status=-1\nfail_at=2 a=set b=set status=-1</pre><p>Her işaretçi NULL ile başlar ve her çıkış aynı etiketten geçer; bu yüzden ne ayrıldıysa her yolda serbest bırakılır. Hiç ayrılmamış bir işaretçi hâlâ NULL\'dır ve <code>free(NULL)</code> hiçbir şey yapmaz. Sonradan eklenen yeni bir başarısızlık denetimi bir <code>free</code>\'yi unutamaz; incelemenin özgün yamada bulduğu sızıntı tam olarak buydu.</p>'),

    dict(kind='classic', week=44, title='Bu Fonksiyonu İnceleyin',
         q='Aşağıdaki fonksiyonu bellek güvenliği denetim listesine göre inceleyin. Her bulguyu satırı, sonucu ve bir düzeltmeyi belirten etiketli bir inceleme yorumu olarak yazın.',
         code='/* Join two strings. */\nchar *join(const char *a, const char *b)\n{\n    char *out = malloc(strlen(a) + strlen(b));\n    strcpy(out, a);\n    strcat(out, b);\n    return out;\n}',
         answer='<p><b>blocking</b>, satır 4: ayrılan alanda sonlandırıcıya yer yok. <code>strcat</code>, <code>strlen(a) + strlen(b) + 1</code> bayt yazar; yani bloğun sonundan bir bayt öteye: bir heap taşması. <code>len_a + len_b + 1</code> bayt ayırın.</p><p><b>blocking</b>, satır 4: <code>malloc</code> denetlenmiyor. Ayırma başarısız olursa <code>strcpy</code> NULL üzerinden yazar. Bunun yerine çağırana NULL döndürün.</p><p><b>suggestion</b>, satır 5 ve 6: boyut düzeltildiğinde <code>strcpy</code> ve <code>strcat</code> burada güvenlidir; ama liste bunları işaretler ve <code>strcat</code>, <code>out</code>\'u baştan yeniden tarar. Uzunluklar zaten hesaplanmışken iki <code>memcpy</code> çağrısı hem açıkça sınırlıdır hem daha hızlıdır.</p><p><b>nit</b>, satır 1: yorum fonksiyonun ne yaptığını söylüyor; önemli olan ise sahiplik. Sonucu çağıranın <code>free</code> ile serbest bırakması gerektiğini ve NULL\'ın bellek yetmediği anlamına geldiğini yazın.</p>'),

    dict(kind='classic', week=44, title='İnceleyicinin İşine Yarayan Bir Açıklama',
         q='Bir pull request\'in başlığı, açıklaması ve farkı vardır. Bir C hata düzeltmesinin açıklaması hangi dört bölümü içermelidir ve inceleyiciler neden en çok Risk bölümüne değer verir? İsteğin tamamı neden yaklaşık 400 satırın altında kalmalıdır?',
         answer='<p><b>Ne</b>: kusur ve sonucu (eski yapılandırma, yenisi doğrulanmadan serbest bırakılıyordu; bozuk bir dosya sarkan bir işaretçi bırakıyordu). <b>Neden bu düzeltme</b>: seçilen yol ve reddedilen seçenek, gerekçesiyle. <b>Sınama</b>: yeni regresyon testi ve çalıştırılan test takımı, örneğin ASan ve UBSan altında. <b>Risk</b>: bu değişikliğin neyi düzeltmediği ve nedeni; örneğin zaten var olan ve kendi kaydı açılmış bir yarış durumu.</p><p>Risk bölümü, inceleyicinin bilinen bir sınırlamayı yeniden keşfetmekle zaman harcamasını önler ve yazarın uç durumları düşündüğünü gösterir. Yazarların en sık atladığı bölüm de budur.</p><p>Boyut önemlidir, çünkü bir inceleyici birkaç yüz satırı aklında tutup bir listeye göre denetleyebilir. 2000 satırlık bir istek okunmadan onaylanır. İstek başına tek bir mantıksal değişiklik, değişikliğin geri alınmasını ve bir sürüm dalına taşınmasını da kolay tutar.</p>'),
]
