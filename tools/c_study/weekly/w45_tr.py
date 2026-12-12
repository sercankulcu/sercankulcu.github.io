# Hafta 45 çalışma soruları: C Kütüphanelerini Paketlemek ve Dağıtmak.

QUESTIONS = [
    dict(kind='mc',
         week=45,
         title='Sessiz Bir ABI Kırılması',
         q="<code>libfoo.so.2</code> paylaşılan kütüphanesi bir genel başlık dosyasıyla gelir. Bu başlıkta hangi değişiklik, var olan her programın derlenmesini sürdürürken zaten derlenmiş programların ABI'sini kırar?",
         options=['Başlığın sonuna bir fonksiyon daha bildirmek.', 'Dışa aktarılan bir fonksiyonu yeniden adlandırıp başlığı uyarlamak.', 'Başlıkta tanımlı bir yapının ortasına bir üye eklemek.', 'Var olan dışa aktarılmış bir fonksiyona yeni bir parametre eklemek.'],
         ok=2,
         why="C: eski başlıkla derlenmiş çağıranlar görünür yapının eski boyutunu ve ofsetlerini kullanır; bu yüzden yeni üye onların yanlış baytları okuyup yazmasına yol açar, kaynakları ise yine derlenir. Yeni bir fonksiyon güvenlidir; yeniden adlandırma ve yeni parametre ise API'yi de kırar, dolayısıyla derleyici bunu bildirir."),

    dict(kind='mc', week=45, title='Yükleyicinin Aradığı Ad',
         q='Kütüphane <code>libintarray.so</code>, <code>libintarray.so.2</code> ve <code>libintarray.so.2.3.0</code> olarak kurulmuştur. Önceden derlenmiş bir program başlarken dinamik yükleyici hangi adı arar?',
         options=[
             'libintarray.so; -lintarray bayrağının çözüldüğü ad',
             'libintarray.so.2; programın içine kaydedilmiş soname',
             'libintarray.so.2.3.0; tam sürümü taşıyan gerçek dosya',
             'libintarray.a; programın ilk bağlandığı arşiv dosyası',
         ], ok=1,
         why='B: bağlayıcı, <code>-Wl,-soname</code> ile belirlenen soname\'i bağladığı her programın içine kopyalar ve yükleyici tam olarak bu adı arar. Ad yalnızca ana sürümü taşıdığından, var olan programlar için 2.4.0 sürümü 2.3.0\'ın yerini alır, 3.0.0 ise onun yanına kurulur. Sürümsüz ad yalnızca derleme zamanında kullanılır.'),

    dict(kind='mc', week=45, title="ABI'yi Koruyan Bir Değişiklik",
         q="Yayımlanmış bir paylaşılan kütüphanede yapılan aşağıdaki değişikliklerden hangisi hem API'yi hem ABI'yi uyumlu tutar?",
         options=[
             'Genel bir enum\'un ortasına yeni bir sabit eklemek.',
             'Başlıkta tanımlı bir yapının iki üyesinin yerini değiştirmek.',
             'Dışa aktarılan bir fonksiyonun parametresini int\'ten long\'a çevirmek.',
             'Başlığın opak tuttuğu bir yapıya yeni bir üye eklemek.',
         ], ok=3,
         why='D: opak bir türü kullananlar tanımını hiç görmez; bu yüzden onu ayırmaz ve üye ofseti hesaplamaz. Bunu yalnızca kütüphanenin yeniden derlenen kendi kodu yapar. Öbür üç değişiklikte kaynak (neredeyse) değişmeden derlenir, ama derlenmiş programlar bozulur: eklenen sabitten sonrakilerin değeri kayar, üyelerin yeri değişir, argüman farklı bir boyutta geçirilir.'),

    dict(kind='mc', week=45, title='Dışa Aktarılmış Bir Yardımcı',
         q='<code>-fvisibility=hidden</code> eklenmeden önce <code>nm -D --defined-only</code>, iç yardımcı fonksiyon <code>grow_storage</code>\'ı kütüphanenin sembolleri arasında listeliyor. Bu neden bir sorundur?',
         options=[
             'Dinamik yükleyici belgelenmemiş sembolleri olan kütüphaneyi reddeder.',
             'Kullanıcılar ona bağımlı hâle gelebilir; kaldırmak ABI\'yi kırar.',
             'Genel başlıkta tanımlanan sürüm makrolarıyla çakışır.',
             'pkg-config onu Libs satırına ekler; tüketiciler onu iki kez bağlar.',
         ], ok=1,
         why='B: dışa aktarılan her sembole, belgelenmiş olsun olmasın, bir program bağlanabilir. Bir program bunu yaptığında yardımcıyı yeniden adlandırmak ya da kaldırmak o programı bozar. Varsayılan olarak gizlemek ve genel fonksiyonları işaretlemek (ya da <code>local: *;</code> içeren bir sürüm betiği) dışa aktarılan kümeyi belgelenen kümeye eşit tutar.'),

    dict(kind='output', week=45, title="Ortaya Eklenen Bir enum Sabiti",
         q="Eski bir program, bir renk enum'unun 1. sürümüyle derlenmiş ve değeri int olarak geçiriyor. 2. sürüm yeni rengi ortaya, 3. sürüm ise sona ekliyor. Bu program ne yazdırır?",
         code='#include <stdio.h>\n\nenum color_v1 { V1_RED, V1_GREEN, V1_BLUE };\n\nstatic const char *v2_names[] = { "red", "yellow", "green", "blue" };\nstatic const char *v3_names[] = { "red", "green", "blue", "yellow" };\n\nint main(void)\n{\n    int sent = V1_BLUE;          /* compiled into the old program */\n    printf("old program sends %d\\n", sent);\n    printf("v2 library reads %s\\n", v2_names[sent]);\n    printf("v3 library reads %s\\n", v3_names[sent]);\n    return 0;\n}',
         answer='<pre>old program sends 2\nv2 library reads green\nv3 library reads blue</pre><p>Bir enum sabiti, derleme zamanında çağıranın içine gömülen bir tamsayıdır. Ortaya bir sabit eklemek sonraki bütün değerleri kaydırır; eski programın mavi anlamındaki 2\'si artık yeşil demektir. Kaynak yine derlenir, ama ikili dosya yanlış çalışır. Sona eklemek var olan değerlere dokunmaz; yeni sabitlerin sona eklenmesinin nedeni budur.</p>'),

    dict(kind='output', week=45, title='Görünür Bir Yapıya Eklenen Üye',
         q='Aşağıdaki yapı başlıkta görünürdü ve kütüphane 2. sürümde <code>generation</code> üyesini araya ekledi. Eski bir program <code>count</code>\'u hâlâ derlendiği ofsetten okuyor. Bu program ne yazdırır?',
         code='#include <stdio.h>\n#include <stddef.h>\n#include <stdint.h>\n#include <string.h>\n\ntypedef struct { int32_t first, count, capacity; } V1;\ntypedef struct { int32_t first, generation, count, capacity; } V2;\n\nint main(void)\n{\n    printf("v1: size %zu, count at %zu\\n",\n           sizeof(V1), offsetof(V1, count));\n    printf("v2: size %zu, count at %zu\\n",\n           sizeof(V2), offsetof(V2, count));\n    V2 obj = { 100, 7, 3, 8 };       /* made by the new library */\n    int32_t seen;\n    memcpy(&seen, (char *)&obj + offsetof(V1, count), sizeof seen);\n    printf("old program reads count = %ld\\n", (long)seen);\n    return 0;\n}',
         answer='<pre>v1: size 12, count at 4\nv2: size 16, count at 8\nold program reads count = 7</pre><p>Eski ikili dosyanın içine 4 ofseti ve 12 boyutu derlenmiştir. Değişiklikten sonra 4 ofsetinde <code>generation</code> durur; program 3 yerine 7 okur, kendi ayırdığı her nesne de kütüphane için 4 bayt küçük kalır. Hiçbir şey yeniden derlenmediği için hiçbir uyarı çıkmaz. Opak bir türde çağıranın elinde bu sayılar hiç bulunmaz.</p>'),

    dict(kind='output', week=45, title='Derlendiği Sürüm, Çalıştığı Sürüm',
         q='Bir program derlendiği sürüm makrolarını saklıyor ve bunları, çalışma zamanı erişim fonksiyonunun yüklü kütüphane için bildirdiği sürümle karşılaştırıyor. Ne yazdırır?',
         code='#include <stdio.h>\n#include <stdbool.h>\n\n/* from the header the program was compiled against: 2.3 */\n#define BUILT_MAJOR 2\n#define BUILT_MINOR 3\n\nstatic bool usable(int major, int minor)\n{\n    return major == BUILT_MAJOR && minor >= BUILT_MINOR;\n}\n\nint main(void)\n{\n    const int lib[][2] = { { 2, 3 }, { 2, 5 }, { 2, 1 }, { 3, 0 } };\n    for (int i = 0; i < 4; i++) {\n        int ma = lib[i][0], mi = lib[i][1];\n        printf("loaded %d.%d: %s\\n", ma, mi,\n               usable(ma, mi) ? "ok" : "refuse");\n    }\n    return 0;\n}',
         answer='<pre>loaded 2.3: ok\nloaded 2.5: ok\nloaded 2.1: refuse\nloaded 3.0: refuse</pre><p>Daha yeni bir ara sürüm yalnızca ekleme yapar; bu yüzden 2.5, 2.3 ile derlenmiş bir programa hizmet eder. Daha eski bir ara sürümde programın kullandığı fonksiyonlar bulunmayabilir; farklı bir ana sürüm ise tanımı gereği uyumsuzdur (soname\'i farklı olduğundan yükleyici onu normalde seçmez de). Makro neyle derlediğinizi, erişim fonksiyonu neyin yüklendiğini söyler; ikisi birden yoksa bu dağıtım sorunu fark edilemez.</p>'),

    dict(kind='classic', week=45, title='Bir Genel Başlığı İncelemek',
         q='Bu başlık <code>libstack</code> kütüphanesinin genel arayüzü olarak kurulmak üzere. Sorunları sayın; her biri için ileride neye mal olacağını ve nasıl düzeltileceğini söyleyin.',
         code='#ifndef STACK_H\n#define STACK_H\n#include <stdio.h>\n\ntypedef struct { int *items; size_t top, cap; } Stack;\n\nStack *create(size_t cap);\nvoid   push(Stack *s, int v);\nstatic inline int peek(const Stack *s) { return s->items[s->top - 1]; }\n#endif',
         answer='<p>(1) <b>Yapı görünür.</b> Çağıranlar boyutunu ve ofsetlerini içlerine derler; bu yüzden her üye değişikliği bir ABI kırılması ve bir ana sürüm demektir. <code>typedef struct Stack Stack;</code> bildirin, tanımı .c dosyasında tutun.</p><p>(2) <b>Öneksiz adlar.</b> C\'de ad alanı olmadığından <code>create</code> ve <code>push</code> başka kütüphanelerle çakışır. <code>stack_create</code>, <code>stack_push</code> kullanın.</p><p>(3) <b>static inline bir tanım.</b> <code>peek</code> yapının düzeniyle birlikte her çağıranın içine derlenir; ABI\'nin parçası olur ve kütüphaneyi güncelleyerek düzeltilemez. Sıradan, dışa aktarılan bir fonksiyon yapın.</p><p>(4) <b>Yanlış include.</b> <code>&lt;stdio.h&gt;</code> gerekmez ve her kullanıcıya dayatılır; <code>size_t</code> için ise <code>&lt;stddef.h&gt;</code> gerekir.</p><p>(5) <b>Eksikler:</b> C++ çağıranlar için <code>extern "C"</code> koruması, sürüm makroları ve çalışma zamanı sürüm fonksiyonu, bir yok etme fonksiyonu yok; <code>push</code> da bir ayırma hatasını bildiremiyor.</p>'),

    dict(kind='classic', week=45, title='Bir Fonksiyonu Emekliye Ayırmak',
         q='<code>intarray_create(size_t)</code> fonksiyonunun yerini <code>intarray_create_ex(size_t, unsigned flags)</code> alacak. Eski fonksiyonu kimseyi bozmadan kaldıran adımları anlatın ve derleyicinin kullanıcılarını nasıl uyaracağını gösterin.',
         answer='<p>(1) <code>intarray_create_ex</code>\'i ekleyin; iki fonksiyon da çalışır, hiçbir şey bozulmaz (bir MINOR sürüm). (2) Eskisini kullanımdan kaldırılmış (deprecated) olarak işaretleyin; her kullanıcı yerine geçecek fonksiyonu belirten bir uyarı alır. (3) Değişiklik günlüğüne hangi sürümde kaldırılacağını yazın. (4) En az bir ana sürüm döngüsü bekleyin. (5) Fonksiyonu yeni bir soname ile çıkan bir MAJOR sürümde kaldırın ve bunu açıkça duyurun.</p><pre>#if defined(__GNUC__) || defined(__clang__)\n#  define INTARRAY_DEPRECATED(msg) __attribute__((deprecated(msg)))\n#elif defined(_MSC_VER)\n#  define INTARRAY_DEPRECATED(msg) __declspec(deprecated(msg))\n#else\n#  define INTARRAY_DEPRECATED(msg)\n#endif\n\nINTARRAY_DEPRECATED("use intarray_create_ex() instead")\nIntArray *intarray_create(size_t capacity);</pre><p>C23 bunu <code>[[deprecated("...")]]</code> biçiminde yazar. Eski fonksiyonu değiştirmek yerine yeni bir giriş noktası eklemek, uzun ömürlü C kütüphanelerinde <code>_ex</code> ve <code>2</code> soneklerinin bu kadar yaygın olmasının nedenidir: öbür seçenek, yeniden derleyemeyeceğiniz programları bozmaktır.</p>'),

    dict(kind='classic', week=45, title='DESTDIR ve pkg-config',
         q='Bir kütüphanenin <code>install</code> hedefi neden <code>DESTDIR</code>\'a uymalıdır? Bir <code>.pc</code> dosyası sunmak kullanıcılarına ne kazandırır ve <code>Libs.private</code> eksik olduğunda ne ters gider?',
         answer='<p>Paketleyiciler kurulumu derleme makinesine yapmaz. <code>make install DESTDIR=/tmp/stage prefix=/usr</code> çalıştırırlar; bu komut her dosyayı geçici kök dizinin altına yerleştirmelidir, ardından bu ağaç arşivlenir. Ne olursa olsun gerçek önek dizinine yazan bir kurulum paketlenemez ve hiç dokunmaması gereken bir sistemde dosyaların üzerine yazabilir.</p><p>Bir <code>.pc</code> dosyası, tüketicilerin include ve kütüphane yollarını elle yazmak yerine <code>gcc app.c $(pkg-config --cflags --libs intarray)</code> yazmasını sağlar; derleme betikleri de <code>--modversion</code> ya da <code>--atleast-version</code> ile sürümü denetleyebilir. <code>Requires:</code> alanı, bağımlı olduğunuz kütüphanelerin bayraklarını da getirir.</p><p><code>Libs.private:</code>, yalnızca statik bağlamada gereken <code>-lm</code> ya da <code>-lpthread</code> gibi kütüphaneleri listeler. Paylaşılan bir kütüphane bu bağımlılıkları kendisi kaydeder, statik bir arşiv kaydetmez; bu alan yoksa statik bağlama tanımsız başvuru hatalarıyla başarısız olur.</p>'),
]
