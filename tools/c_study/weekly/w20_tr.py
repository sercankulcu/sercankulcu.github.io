# Programming with C, week 20 study questions (Turkish).
# The first 1 come unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=20,
        title='Sanitizer Raporunu Okumak',
        q='AddressSanitizer <em>heap-buffer-overflow</em>, <em>WRITE of size 4</em> ve "0 bytes to the right of 40-byte region" bildiriyor; blok <code>malloc(10 * sizeof(int))</code> ile oluşturulmuş. En olası hata nedir?',
        options=["<code>a[10] = 0</code> gibi, on int'in sonuncusunun hemen ötesine yazma",
 'Bir sızıntı, çünkü blok ayrıldı ama çıkıştan önce hiç serbest bırakılmadı',
 "Çift serbest bırakma, çünkü aynı işaretçi free'ye iki kez verildi",
 'Serbest bırakıldıktan sonra kullanım, çünkü blok serbest bırakıldıktan sonra yazıldı'],
        ok=0,
        why='A: Erişim, 40 baytlık bloğun tam sonunda başlayan bir yazmadır; bu, 10 elemanlı dizinin 10. elemanıdır. Sızıntı çıkışta sızıntı olarak, çift serbest bırakma double-free olarak, serbest bırakıldıktan sonra kullanım ise heap-use-after-free olarak bildirilir; hata türü sınıfı adlandırır.',
    ),

    dict(kind='mc', title='Hata Sınıfını Adlandırın',
         q='Bu kod parçası hangi bellek hatası sınıfını içeriyor?',
         code=r'''char *p = malloc(100);
if (p == NULL) return;
strcpy(p, "header:body");
free(p + 7);''',
         options=['Geçersiz free: işaretçi bir bloğun başlangıcı değildir',
                  'Taşma: kopyalama bloğun sonunun ötesine yazar',
                  'Çifte free: aynı blok iki kez serbest bırakılır',
                  'Sızıntı: blok ayrılır ama hiç serbest bırakılmaz'],
         ok=0,
         why='A: Yalnızca <code>malloc</code>, <code>calloc</code> ya da <code>realloc</code>\'un döndürdüğü işaretçinin tam kendisi serbest bırakılabilir; <code>p + 7</code> bloğun içini gösterir ve bellek ayırıcı tipik olarak programı hemen durdurur. 12 baytlık dizgi 100 bayta rahatça sığar (B değil), yalnızca bir <code>free</code> vardır (C değil). Blok aslında hiç doğru biçimde bırakılmamış olsa da bu satırdaki hata geçersiz free\'dir. Asıl işaretçiyi saklayın ve bir kopyasını yürütün.'),

    dict(kind='mc', title='Valgrind\'in Kattığı',
         q='Valgrind hangi tür hatayı yakalar da AddressSanitizer yakalamaz?',
         options=['Sahip olunan bir bloğun içindeki ilklendirilmemiş belleğin okunması',
                  'malloc ile alınmış bir bloğun sonundan bir eleman ötesine yazılması',
                  'Blok serbest bırakıldıktan sonra bir işaretçi üzerinden okuma yapılması',
                  'Zaten serbest bırakılmış bir blok için free\'nin ikinci kez çağrılması'],
         ok=0,
         why='A: <code>malloc</code> ile alınmış belleği yazmadan okumak tanımsızdır, ama bellek meşru biçimde sahiplidir; AddressSanitizer\'ın işaretleyeceği bir şey yoktur (bunun için derleyici aracı MemorySanitizer\'dır). Valgrind değerlerin tanımlı olup olmadığını izler ve <code>--track-origins=yes</code> ile ilklendirilmemiş değerin nereden geldiğini bildirir. Taşma, serbest bıraktıktan sonra kullanma ve çifte free\'yi iki araç da yakalar.'),

    dict(kind='mc', title='free\'den Sonra NULL',
         q='<code>free(p); p = NULL;</code> alışkanlığı size ne kazandırır?',
         options=['Sonraki bir kullanım hemen çöker, sonraki bir free(p) ise zararsızdır',
                  'Blok, işletim sistemine o anda ve doğrudan geri verilmiş olur',
                  'Aynı bloğu gösteren diğer bütün işaretçiler de NULL olur',
                  'Bellek ayırıcı bloğu öncekinden daha çabuk yeniden kullanabilir'],
         ok=0,
         why='A: <code>p</code> üzerinden sonraki bir erişim, yeniden kullanılmış bir bloğu sessizce okumak yerine hatalı satırda başarısız olur; ikinci bir <code>free(p)</code> ise hiçbir şey yapmayan <code>free(NULL)</code> olur. İşaretçinin diğer kopyalarına ulaşmaz (C): onlar hâlâ sarkar; sahipliğin açık olması bu yüzden gerekir. Bellek ayırıcı üzerinde hiçbir etkisi yoktur.'),

    dict(kind='output', title='İşaretçiye İşaretçiyle Bırakmak',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

static void release(int **pp)
{
    free(*pp);
    *pp = NULL;
}

int main(void)
{
    int *a = malloc(3 * sizeof *a);
    if (a == NULL) return 1;
    a[0] = 1;
    release(&a);
    printf("%s\n", a == NULL ? "null" : "dangling");
    release(&a);
    free(NULL);
    puts("second release is harmless");
    return 0;
}
''',
         answer='<pre>null\nsecond release is harmless\n</pre><p><code>release</code>, çağıranın işaretçisinin adresini alır; bu sayede hem bloğu serbest bırakabilir hem de çağıranın değişkenini NULL yapabilir. İkinci çağrı bir null işaretçiyi serbest bırakır; standart bunun hiçbir şey yapmadığını tanımlar, dolayısıyla çifte free olacak işlem zararsız hâle gelir. Argümanlar değerle geçirildiği için düz bir <code>free(a)</code> <code>a</code>\'yı değiştiremezdi.</p>'),

    dict(kind='output', title='İşaretçi Değil İndeks Saklayın',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int *v = malloc(2 * sizeof *v);
    if (v == NULL) return 1;
    v[0] = 10;
    v[1] = 20;
    size_t keep = 1;              /* an index, not a pointer */
    int *bigger = realloc(v, 1000 * sizeof *v);
    if (bigger == NULL) { free(v); return 1; }
    v = bigger;
    for (size_t i = 2; i < 1000; i++)
        v[i] = (int)i;
    printf("%d %d %d\n", v[keep], v[999], v[0] + v[2]);
    free(v);
    return 0;
}
''',
         answer='<pre>20 999 12\n</pre><p><code>realloc</code> eski içeriği korur ama bloğu taşıyabilir; bu yüzden <code>v[1]</code>\'i gösteren saklanmış bir <code>int *</code> çağrıdan sonra sarkabilir. İndeks ise geçerli kalır, çünkü yeni taban adresine uygulanır. İki eski değer taşınmadan sağ çıkar, yeni elemanları döngü doldurur: 10 + 2 = 12.</p>'),

    dict(kind='classic', title='Hata Yolundaki Sızıntı',
         q='Bu fonksiyondaki sızıntıyı bulun ve fonksiyonu tek bir temizlik yoluyla yeniden yazın.',
         code=r'''bool load(const char *path)
{
    char *buffer = malloc(4096);
    if (buffer == NULL) return false;
    FILE *f = fopen(path, "r");
    if (f == NULL) return false;
    size_t n = fread(buffer, 1, 4096, f);
    if (n == 0) return false;
    process(buffer, n);
    fclose(f);
    free(buffer);
    return true;
}''',
         answer='<p>Ayırmadan sonraki iki erken dönüş de <code>free</code>\'yi atlar; <code>n == 0</code> dönüşü ayrıca dosyayı açık bırakır. Hata yollarındaki sızıntılar en yaygın türdür, çünkü test edilen yol mutlu yoldur.</p><pre>bool load(const char *path)\n{\n    bool ok = false;\n    FILE *f = NULL;\n    char *buffer = malloc(4096);\n    if (buffer == NULL) goto done;\n    f = fopen(path, "r");\n    if (f == NULL) goto done;\n    size_t n = fread(buffer, 1, 4096, f);\n    if (n == 0) goto done;\n    process(buffer, n);\n    ok = true;\ndone:\n    if (f != NULL) fclose(f);\n    free(buffer);              /* free(NULL) is fine */\n    return ok;\n}</pre><p>Artık her çıkış, o ana kadar edinilen her şeyi bırakan tek bir yerden geçer. 27. hafta buna goto ile temizlik kalıbı adını verir; iç içe <code>if</code> blokları da aynı sonuca daha fazla girintiyle ulaşır.</p>'),

    dict(kind='classic', title='İki Sahip, Tek Blok',
         q='Aşağıdaki program bir çifte free raporuyla sonlanıyor. Nedenini sahiplik açısından açıklayın ve iki düzeltme yolu verin.',
         code=r'''typedef struct { char *name; } Logger;

void logger_destroy(Logger *lg) { free(lg->name); }

char *name = malloc(16);
strcpy(name, "audit");
Logger lg = { .name = name };
/* ... */
logger_destroy(&lg);
free(name);''',
         answer='<p>İki ayrı kod parçası da bloğun sahibi olduğuna inanıyor: <code>logger_destroy</code> <code>lg.name</code>\'i serbest bırakıyor, çağıran da aynı adresi tutan <code>name</code>\'i serbest bırakıyor. İkinci <code>free</code> bellek ayırıcının kayıtlarını bozar; modern ayırıcılar bu basit durumu fark edip programı durdurur, daha ince durumlar ise heap\'i sessizce bozar.</p><p>Düzeltme 1: logger\'ın sahipliği aldığına karar verin. Bunu belgeleyin ("logger frees name"); işaretçiyi teslim ettikten sonra çağıran <code>name = NULL</code> yapar ve onu hiç serbest bırakmaz.</p><p>Düzeltme 2: logger kendi kopyasını oluşturur (<code>lg.name = malloc(strlen(name) + 1)</code> ve bir kopyalama); böylece her taraf kendi bloğunun sahibidir ve onu kendisi bırakır.</p><p>Her iki durumda da kural bir kez kararlaştırılıp arayüze yazılmalıdır. Bu, 19. haftanın sahiplik sorusudur; yanıtsız bırakıldığında çifte free onu ortaya çıkarır.</p>'),

    dict(kind='classic', title='Çökme Neden Başka Yerde',
         q='Bir program <code>parse_header</code> içinde bir heap bloğunun sonundan bir <code>int</code> öteye yazıyor, ama birkaç saniye sonra ilgisiz bir <code>malloc</code> çağrısının içinde çöküyor. Nedenini ve gerçek hatayı bulmak için ne yapacağınızı açıklayın.',
         answer='<p>Taşma makine düzeyinde geçerli bir işlemdir; gerçekleştiği anda hiçbir şey başarısız olmaz. Heap\'te bir bloğun hemen arkasındaki baytlar genellikle bellek ayırıcının bir sonraki bloğa ait üst verisidir (boyutu ve bağlantıları). Yazma bu üst veriyi sessizce bozar; hasar ancak daha sonraki bir <code>malloc</code> ya da <code>free</code> bu bağlantıları izlediğinde görünür. Geri izleme de suçsuz bir kodu gösterir.</p><p>Kodu okuyup <code>printf</code> eklemek bunu nadiren bulur. Programı <code>-fsanitize=address -g</code> ile yeniden derleyip aynı girdiyle çalıştırın: AddressSanitizer her erişimi denetler ve hatalı yazmanın kendisinde durur; heap-buffer-overflow, bloğa göre "0 bytes to the right of", yazmanın yapıldığı satırı ve bloğun ayrıldığı satırı bildirir. Yeniden derlemek olanaksızsa ikili dosyayı Valgrind altında çalıştırın.</p>'),

    dict(kind='classic', title='Serbest Bıraktıktan Sonra Kullanma Raporunu Okumak',
         q='AddressSanitizer aşağıdaki raporu yazdırıyor. Ne olmuştur ve <code>list.c</code>\'nin hangi satırlarına önce bakarsınız?',
         code=r'''ERROR: AddressSanitizer: heap-use-after-free
READ of size 4 at 0x602000000010 thread T0
    #0 in print_all list.c:58
0x602000000010 is located 0 bytes inside of 16-byte region
freed by thread T0 here:
    #0 in free
    #1 in remove_node list.c:41
previously allocated by thread T0 here:
    #0 in malloc
    #1 in add_node list.c:22''',
         answer='<p>Rapor dört parçada okunur. Hata türü, heap-use-after-free, sınıfı adlandırır. Erişim, READ of size 4, bir <code>int</code> okunduğunu söyler. Uzaklık, 16 baytlık bir bölgenin 0 bayt içi, küçük bir bloğun ilk üyesinin okunduğunu gösterir; örneğin bir liste düğümünün değeri. Üç yığın izi de vardır: 58. satırda kullanılmış, 41. satırda serbest bırakılmış, 22. satırda ayrılmış.</p><p>Yani <code>remove_node</code> 41. satırda bir düğümü serbest bırakmış, ama düğüme giden bir işaretçi erişilebilir kalmıştır (büyük olasılıkla önceki düğümün <code>next</code>\'i güncellenmemiş ya da <code>print_all</code> eski bir işaretçiyi tutmuştur); <code>print_all</code> de 58. satırda bu işaretçi üzerinden okuma yapmıştır. Önce 41. satıra bakın ve düğüme giden her bağlantının düğüm serbest bırakılmadan önce kaldırıldığını denetleyin. Serbest bırakılan işaretçiyi NULL yapmak bu tür bir hatayı hatalı satırda hemen çöken bir hataya dönüştürür.</p>'),
]
