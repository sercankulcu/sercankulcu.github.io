# -*- coding: utf-8 -*-
CODE_HZ = r'''#include <stdio.h>
#include <stdint.h>

#define ONES  UINT32_C(0x01010101)
#define HIGHS UINT32_C(0x80808080)
#define HASZERO(x) (((x) - ONES) & ~(x) & HIGHS)

int main(void)
{
    uint32_t words[] = {
        0x41424344, 0x41004344, 0x80808080, 0x00FFFFFF
    };
    for (int i = 0; i < 4; i++) {
        uint32_t w = words[i];
        printf("%08lX -> %08lX\n", (unsigned long)w,
               (unsigned long)HASZERO(w));
    }
    return 0;
}
'''

CODE_GOTO = r'''#include <stdio.h>

static int run(int fail_at)
{
    int rc = -1;
    puts("open file");
    if (fail_at == 2) goto close_file;
    puts("alloc buffer");
    if (fail_at == 3) goto free_buffer;
    puts("work");
    rc = 0;
free_buffer:
    puts("free buffer");
close_file:
    puts("close file");
    return rc;
}

int main(void)
{
    printf("rc %d\n", run(0));
    printf("rc %d\n", run(2));
    return 0;
}
'''

CODE_CONST = r'''#include <stdio.h>
#include <stdint.h>
#include <limits.h>

int main(void)
{
    uint32_t ones32 = (uint32_t)-1 / UCHAR_MAX;
    uint64_t ones64 = (uint64_t)-1 / UCHAR_MAX;
    printf("%08lX\n", (unsigned long)ones32);
    printf("%08lX\n", (unsigned long)(ones32 * (UCHAR_MAX / 2 + 1)));
    printf("%016llX\n", (unsigned long long)ones64);
    unsigned char a = 200, b = 100;
    printf("%d\n", a + b);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='classic', week=42, title='Tanımsız Davranış Neden Var',
         q='C, işaretli tamsayı taşmasını sarmayı zorunlu kılmak yerine tanımsız bırakır. Mühendislik gerekçelerini verin ve bu kararın bedelini kimin ödediğini söyleyin.',
         answer='<p>Sarmayı zorunlu kılmanın iki bedeli olurdu. Taşmada tuzağa düşen ya da başka bir gösterim kullanan makineler her aritmetik işlemde ek komutlara ihtiyaç duyardı; eniyileyici de <code>i + 1 &gt; i</code> varsayımını yapamazdı, oysa döngü sayaçlarını yazmaçlarda tutmasını ve döngüleri vektörleştirmesini sağlayan şey budur.</p><p>Durumu tanımsız bırakmak her doğru programa azami hız ve taşınabilirlik verir; bedeli, gerçekten taşan ve hiçbir güvence alamayan nadir programa yükler. C\'nin baştan sona yaptığı pazarlık budur; doğru olup olmadığı hâlâ tartışılır, ama bu bir kaza değil, tutarlı bir karardır.</p>'),
    dict(kind='mc', week=42, title='Diziler Neden İşaretçiye Dönüşür',
         q='C, bir diziyi fonksiyona kopyalamak yerine neden ilk öğesini gösteren bir işaretçi olarak geçirir?',
         options=['Diziler her zaman heap\'te ayrılır, bu yüzden elde yalnızca bir adres vardır',
                  '1970\'lerin makinelerinde her çağrıda bütün diziyi kopyalamak çok pahalıydı',
                  'Önişlemci her dizi parametresini bir işaretçi olarak yeniden yazar',
                  'Bağlayıcı, değer olarak geçirilen bir diziyi çözümleyemez'],
         ok=1,
         why='B: 64 KB belleği olan bir PDP-11\'de her çağrı için bir diziyi kopyalamak karşılanamazdı; bir adres ise boyut ne olursa olsun tek bir sözcük tutar. Bedeli 13. haftada görüldü: fonksiyonun içinde <code>sizeof</code> işaretçinin boyutunu verir, uzunluk ayrıca geçirilmelidir ve fonksiyon çağıranın verisini değiştirebilir. Diziler her yerde bulunabilir; önişlemcinin ve bağlayıcının bunda payı yoktur.'),
    dict(kind='mc', week=42, title='Okumaya Nereden Başlamalı',
         q='musl libc, okunacak ilk kod tabanı olarak neden Linux çekirdeğinden daha iyidir?',
         options=['musl, kodu uyarısız derlenen tek C kütüphanesidir',
                  'Çekirdek C ile yazılmamıştır, bu yüzden C hakkında bir şey öğretmez',
                  'musl makro ya da bit hilesi kullanmaz, her satırı kolay okunur',
                  'Fonksiyonların ne yapacağını bilirsiniz, nasıl yaptığına odaklanırsınız'],
         ok=3,
         why='D: bir yıl boyunca <code>strlen</code>, <code>qsort</code> ve <code>printf</code> kullandıktan sonra belirtimleri kafanızdadır; bu yüzden bütün dikkatinizi gerçekleştirmeye verebilirsiniz. Çekirdekte alanı ve kodu aynı anda öğrenmek gerekir; yeni başlayanların vazgeçmesinin nedeni budur. Çekirdek C ile yazılmıştır, musl ise <code>strlen</code>\'inin gösterdiği gibi makro ve bit hileleri kullanır.'),
    dict(kind='mc', week=42, title='Büyük Bir Kod Tabanını Okumak',
         q='150.000 satırlık bir C projesini hızla anlamanız gerekiyor. Projeyi zaten derlediniz. En etkili sonraki adım nedir?',
         options=['Hiçbir şey kaçmasın diye bütün kaynak dosyaları alfabetik sırayla okumak',
                  'Çekirdek mantığı taşıdığı için en büyük kaynak dosyasından başlamak',
                  'Bir komut ya da istek seçip onun kod içindeki yolunu sonuna dek izlemek',
                  'Tasarımın nasıl başladığını görmek için önce en eski commit\'leri okumak'],
         ok=2,
         why='C: büyük bir kod tabanını baştan sona okumak akılda kalan bir şey üretmez. <code>grep</code>, bir dil sunucusu ve hata ayıklayıcıdaki geri izleme yardımıyla tek bir yürütme yolunu baştan sona izlemek, parçaların nasıl birleştiğini gösterir. Bir dosyanın boyutu önemi hakkında az şey söyler; geçmiş ise ilk harita için değil, "neden" sorusunu yanıtlamak için yararlıdır.'),
    dict(kind='mc', week=42, title='Kopyalanmaya Değmeyen Bir Kalıp',
         q='Eski C kodundaki aşağıdaki kalıplardan hangisi yeni koda <em>kopyalanmamalıdır</em>?',
         options=['Macar notasyonu; örneğin bir <code>int</code> işaretçisine <code>piCount</code> adını vermek',
                  'Kaynakları tek bir çıkış yolunda bırakan bir <code>goto cleanup</code> etiketi',
                  'Her genel adda <code>sqlite3_</code> gibi ortak bir önek kullanmak',
                  'Modülün dışa açmadığı her fonksiyonu <code>static</code> yapmak'],
         ok=0,
         why='A: Macar notasyonu, derleyicinin zaten bildiği türü adın içine kodlar ve tür değiştiğinde ad yanlış olur. Öteki üçü ödünç almaya değer: <code>goto cleanup</code> tek bir bırakma yolu sağlar, önek C\'de olmayan ad uzaylarının yerini tutar, <code>static</code> ise arayüzü küçük tutar ve en iyilemeye yardım eder.'),
    dict(kind='output', week=42, title='Bir Sözcükte Sıfır Baytı Bulmak',
         q='Bu, musl\'un <code>strlen</code> fonksiyonunun kalbindeki sınamadır; 32 bitlik sözcükler için yazılmıştır. Program ne yazdırır?',
         code=CODE_HZ,
         answer='<pre>41424344 -&gt; 00000000\n41004344 -&gt; 00800000\n80808080 -&gt; 00000000\n00FFFFFF -&gt; 80000000</pre><p>Sonuç, ancak sözcüğün bir baytı sıfır olduğunda sıfırdan farklıdır; bu örneklerde kurulan bit sıfır baytı işaret eder. Her bayttan 1 çıkarmak, sıfır bayttan ödünç alır ve onun üst bitini kurar; <code>~x</code>, yalnızca <code>x</code>\'te üst biti sıfır olan baytları tutar ve böylece üçüncü sözcükteki gibi <code>0x80</code> baytlarını eler; <code>HIGHS</code> ise bayt başına bir bit bırakır. Tek bir sınama böylece dört baytı birden denetler (64 bitlik sözcüklerle sekiz).</p>'),
    dict(kind='output', week=42, title='Tek Çıkış Yolu',
         q='Bu program ne yazdırır?',
         code=CODE_GOTO,
         answer='<pre>open file\nalloc buffer\nwork\nfree buffer\nclose file\nrc 0\nopen file\nclose file\nrc -1</pre><p>Etiketler, kaynakların alınış sırasının tersine dizilmiştir; bu yüzden bir atlama, o ana dek alınmış olanları tam olarak bırakır: başarıda kod bütün etiketlerin içinden geçer, 2. adımdaki bir başarısızlık ise tamponu atlayıp yalnızca dosyayı kapatır. <code>run</code>, <code>printf</code> <code>rc</code> satırını yazdırmadan önce kendi çıktısını bitirir, çünkü argümanlar çağrıdan önce değerlendirilir. Linux çekirdeğinde, SQLite\'ta ve daha birçok olgun C projesinde kullanılan <code>goto cleanup</code> üslubu budur.</p>'),
    dict(kind='output', week=42, title='Yazılmayan, Türetilen Sabitler',
         q='Bu program ne yazdırır?',
         code=CODE_CONST,
         answer='<pre>01010101\n80808080\n0101010101010101\n300</pre><p>Bir sözcüğün en büyük değeri 255\'e bölündüğünde, sözcük boyutu ne olursa olsun her baytta bir 1 elde edilir; 128 ile çarpmak bu 1\'i her baytın üst bitine taşır. musl, <code>ONES</code> ve <code>HIGHS</code> sabitlerini böyle bir kez yazar ve 32 bitlik de 64 bitlik de makinelerde doğru değerler elde eder. Son satır tam sayı terfisini gösterir: iki <code>unsigned char</code> işlenen de toplamadan önce <code>int</code>\'e dönüşür; bu kural bayt boyutunda aritmetiği olmayan donanımdan gelir. Bu yüzden toplam 44 değil, 300\'dür.</p>'),
    dict(kind='classic', week=42, title='musl strlen\'in Üç Döngüsü',
         q='musl\'un <code>strlen</code> fonksiyonunda üç döngü vardır: işaretçi hizalanana dek bayt bayt ilerleyen bir döngü, <code>HASZERO</code> ile sınayan bir sözcük döngüsü ve son bir bayt döngüsü. Her birinin neden gerektiğini açıklayın.',
         answer='<p><b>Birinci döngü.</b> Sözcük boyutunda bir yüklemeye yalnızca sözcük boyutunun katı olan bir adreste izin verilir: başka yerde tanımsız davranıştır, bazı makinelerde çöker, bazılarında yavaştır. Bu yüzden fonksiyon, işaretçi hizalanana dek en çok yedi adımda baytları tek tek denetler; dizgi orada biterse erkenden döner. Hizalı olmak, bir sözcük yüklemesinin sonraki sayfaya taşmaması, yani sonlandırıcının ötesinde bir hataya yol açmaması anlamına da gelir.</p><p><b>İkinci döngü.</b> Her adımda bütün bir sözcüğü okur ve <code>HASZERO</code> ile bütün baytlarını birden sıfıra karşı sınar; hız buradan gelir.</p><p><b>Üçüncü döngü.</b> Sözcük döngüsü sonlandırıcının kendisinde değil, onu içeren sözcükte durur; bu yüzden kısa bir bayt döngüsü kesin konumu bulur. Her döngü küçüktür, ama ilki çıkarılırsa fonksiyon tanımsız, üçüncüsü çıkarılırsa yanlış olur.</p>'),
    dict(kind='classic', week=42, title='Bir Yamadan Önce Altı Soru',
         q='Tanımadığınız bir C projesinde kodu değiştirmeden önce hangi altı geleneği öğrenmelisiniz ve her biri için kodun neresine bakarsınız?',
         answer='<p>1. <b>Hata bildirme</b>: başarısız olabilen fonksiyonların dönüş türlerine bakılır; bir <code>int</code> kodu mu, çıktı parametreli bir <code>bool</code> mu, yoksa <code>NULL</code> mu? 2. <b>Sahiplik</b>: neyi kim serbest bırakır; <code>_create</code>/<code>_destroy</code> çiftleri ya da çağıranın verdiği tamponlar aranır ve birkaç çağrı noktası incelenir. 3. <b>Adlandırma</b>: <code>sqlite3_</code> gibi önekler, snake_case, <code>_t</code> sonekleri. 4. <b>Temizlik</b>: tek çıkış yolunun projenin üslubu olup olmadığını görmek için <code>goto cleanup</code> ya da <code>goto fail</code> aranır. 5. <b>Bellek ayırma</b>: <code>malloc</code>\'un kayıt tutmak ya da hata enjekte etmek için <code>zmalloc</code> ya da <code>sqlite3_malloc</code> gibi sarmalanıp sarmalanmadığı. 6. <b>Genel arayüz</b>: kurulan başlıklar; geri kalan her şey içseldir.</p><p>C bunların hiçbirini sağlamaz; bu yüzden her proje kendi yanıtlarını geliştirir, genellikle tutarlı biçimde ve nadiren yazıya dökerek. Bunlara uyan bir yama projeye aitmiş gibi görünür; bunları yok sayan bir yama ise mantığı okunmadan üslup nedeniyle reddedilir.</p>'),
]
