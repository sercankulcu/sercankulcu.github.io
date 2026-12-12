# -*- coding: utf-8 -*-
CODE_FEED = r'''#include <stdio.h>
#include <string.h>

static char acc[64];
static size_t used = 0;

static void feed(const char *chunk)
{
    memcpy(acc + used, chunk, strlen(chunk));
    used += strlen(chunk);
    for (char *nl; (nl = memchr(acc, '\n', used)) != NULL; ) {
        printf("line: %.*s\n", (int)(nl - acc), acc);
        used -= (size_t)(nl - acc) + 1;
        memmove(acc, nl + 1, used);
    }
}

int main(void)
{
    feed("HEL");
    feed("LO\nWO");
    feed("RLD\nBY");
    printf("waiting: %zu bytes\n", used);
    return 0;
}
'''

CODE_PREFIX = r'''#include <stdio.h>

static void parse(const unsigned char *in, unsigned long avail)
{
    if (avail < 4) { puts("need header"); return; }
    unsigned long len = ((unsigned long)in[0] << 24)
        | ((unsigned long)in[1] << 16) | (in[2] << 8) | in[3];
    if (len > 64)
        printf("reject %lu\n", len);
    else if (avail - 4 < len)
        printf("need %lu more\n", len - (avail - 4));
    else
        printf("message: %.*s\n", (int)len, (const char *)in + 4);
}

int main(void)
{
    const unsigned char a[] = { 0, 0, 0, 5, 'h', 'e', 'l', 'l', 'o' };
    const unsigned char b[] = { 0, 0, 0, 9, 'p', 'a', 'r' };
    parse(a, sizeof a);
    parse(b, sizeof b);
    parse((const unsigned char[]){ 0, 1, 0, 0 }, 4);
    parse(a, 2);
    return 0;
}
'''

CODE_ADDR = r'''#include <stdio.h>
#include <stdint.h>

static void put_be(uint8_t *out, uint32_t v, int bytes)
{
    for (int i = 0; i < bytes; i++)
        out[i] = (uint8_t)(v >> (8 * (bytes - 1 - i)));
}

int main(void)
{
    uint32_t addr = (192u << 24) | (168u << 16) | (1u << 8) | 10u;
    uint8_t wire[6];
    put_be(wire, addr, 4);
    put_be(wire + 4, 8080, 2);
    printf("addr 0x%08lX\n", (unsigned long)addr);
    for (int i = 0; i < 6; i++) printf("%02X ", (unsigned)wire[i]);
    printf("\n%d.%d.%d.%d port %d\n", wire[0], wire[1], wire[2],
           wire[3], wire[4] << 8 | wire[5]);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=40, title='recv Sıfır Döndürürse',
         q='Bir TCP sunucusunda <code>recv(conn, buf, sizeof buf, 0)</code> çağrısı 0 döndürüyor. Bunun anlamı nedir?',
         options=['Karşı taraf sıfır uzunlukta bir ileti gönderdi ve bağlantı hâlâ açıktır.',
                  'Alma zaman aşımı süresi doldu ve çağrının hemen yinelenmesi gerekir.',
                  'Çağrı bir sinyalle kesildi, bu yüzden yeniden denenmelidir, başka bir şey yapılmaz.',
                  'Karşı taraf bağlantıyı düzgünce kapattı, artık veri gelmeyecek.'],
         ok=3,
         why='D: sıfır, akışın sonu demektir; karşı tarafın normal kapanışıdır. Hata ise negatif bir değer döndürür ve nedeni <code>errno</code> içindedir (<code>EINTR</code>, zaman aşımında <code>EAGAIN</code>, <code>ECONNRESET</code> vb.). TCP bayt akışı taşıdığı için boş ileti diye bir şey yoktur.'),
    dict(kind='classic', week=40, title='TCP Üzerinde İleti Sınırları',
         q='Bir istemci, 5 baytlık "HELLO" ve "WORLD" iletileriyle <code>send</code> işlevini iki kez çağırıyor. Sunucu, 100 baytlık bir tamponla <code>recv</code> işlevini bir kez çağırıyor. Ne alabilir ve bir protokol buna nasıl karşılık vermelidir?',
         answer='<p>On baytın hepsini birden, ilk iletinin yalnızca bir kısmını ya da bu ikisinin arasında herhangi bir şeyi alabilir; çünkü TCP bir bayt akışı iletir ve verinin nasıl gönderildiğine dair bir kayıt tutmaz. Bir <code>recv</code>, bir <code>send</code> demek değildir.</p><p>Protokol ileti sınırlarını kendisi işaretlemelidir; bir ayraç, sabit bir boyut ya da bir uzunluk öneki ile. Alıcı da eksiksiz bir ileti oluşana dek baytları biriktirmelidir. Uzunluk öneki <code>htonl</code> ve <code>ntohl</code> ile çevrilmeli ve karşı taraf kötü niyetli olabileceğinden, bellek ayrılmadan önce sınırlanmalıdır. Gönderme de döngü ister, çünkü <code>send</code> istenenden azını aktarabilir.</p>'),
    dict(kind='mc', week=40, title='Sunucuyu Yeniden Başlatmak',
         q='Bir sunucu durdurulup hemen yeniden başlatılıyor. Başka hiçbir program bağlantı noktasını kullanmadığı hâlde <code>bind</code> çağrısı artık <code>EADDRINUSE</code> ile başarısız oluyor. Bunu ne düzeltir?',
         options=['Bağlantı noktası önce ayrılsın diye <code>listen</code>\'ı <code>bind</code>\'dan önce çağırmak',
                  'Dinleyen sokette <code>bind</code>\'dan önce <code>SO_REUSEADDR</code> seçeneğini kurmak',
                  'Çekirdek bağlantı noktasını bıraksın diye dinleyen soketi iki kez kapatmak',
                  'Daha çok bağlantı noktası boşalsın diye <code>listen</code>\'a daha büyük bir backlog vermek'],
         ok=1,
         why='B: bir bağlantı kapandıktan sonra çekirdek, başıboş paketleri yakalamak için adresi iki dakikaya varan bir süre TIME_WAIT durumunda tutar; bu süre içinde aynı adrese <code>bind</code> başarısız olur. <code>bind</code>\'dan önce <code>setsockopt</code> ile kurulan <code>SO_REUSEADDR</code> yeniden bağlamaya izin verir. <code>listen</code> bağlanmış bir soket ister, iki kez kapatmak bir hatadır, backlog ise yalnızca bekleyen bağlantıları sınırlar.'),
    dict(kind='mc', week=40, title='Bir Kopuşla Ölen Sunucu',
         q='Sunucu yanıtını gönderirken bir istemci bağlantıyı kopardığında sunucu hiçbir ileti vermeden ortadan kayboluyor. En olası neden nedir?',
         options=['Çekirdek, bir karşı taraf koptuğunda sürecin bütün soketlerini kapatır',
                  '<code>send</code> sonsuza dek bloke oldu, sistem de takılan süreci öldürdü',
                  'Kapanmış bağlantıya yazmak, süreci sonlandıran <code>SIGPIPE</code> sinyalini doğurdu',
                  'İstemcinin kapatması sunucunun tamponunu serbest bıraktı ve sunucu çöktü'],
         ok=2,
         why='C: karşı tarafı kapanmış bir bağlantıya yazmak <code>SIGPIPE</code> doğurur ve bu sinyalin varsayılan eylemi süreci sessizce sonlandırmaktır. Başlangıçta <code>signal(SIGPIPE, SIG_IGN)</code> ile yok sayılmalı ya da <code>send</code>\'e <code>MSG_NOSIGNAL</code> verilmelidir; o zaman çağrı <code>EPIPE</code> ile başarısız olur ve sunucu yalnızca o bağlantıyı kapatabilir.'),
    dict(kind='mc', week=40, title='Sunucu Çağrılarının Sırası',
         q='Bir TCP sunucusu, ilk istemciyle konuşabilmeden önce çağrılarını hangi sırayla yapar?',
         options=['<code>socket</code>, <code>bind</code>, <code>listen</code>, <code>accept</code>',
                  '<code>socket</code>, <code>listen</code>, <code>bind</code>, <code>accept</code>',
                  '<code>socket</code>, <code>accept</code>, <code>bind</code>, <code>listen</code>',
                  '<code>socket</code>, <code>connect</code>, <code>listen</code>, <code>accept</code>'],
         ok=0,
         why='A: <code>socket</code> tanımlayıcıyı oluşturur, <code>bind</code> onu bir adrese ve bağlantı noktasına bağlar, <code>listen</code> onu edilgen olarak işaretler ve kuyruk uzunluğunu belirler, <code>accept</code> ise bir istemciyi bekler ve o bağlantı için <em>yeni</em> bir tanımlayıcı döndürür. <code>connect</code>\'i istemci çağırır.'),
    dict(kind='output', week=40, title='Bir Akıştan Satır Toplamak',
         q='<code>feed</code>, art arda üç <code>recv</code> çağrısının baytlarını alıyor. Bu program ne yazdırır?',
         code=CODE_FEED,
         answer='<pre>line: HELLO\nline: WORLD\nwaiting: 2 bytes</pre><p>Alıcı, bir parçayı ileti saymaz. Her parçayı bir biriktiriciye ekler ve bir satırı ancak satır sonu geldiğinde çıkarır. Tek başına "HEL" hiçbir şey vermez; ikinci parça <code>HELLO</code>\'yu, üçüncüsü <code>WORLD</code>\'ü tamamlar ve <code>BY</code> satır sonunu beklemek üzere kalır. Kalan baytlar ile tamponun başı örtüştüğü için <code>memmove</code> gerekir. Gerçek bir sunucu tampondan uzun bir satırı da reddeder.</p>'),
    dict(kind='output', week=40, title='Sınırı Olan Bir Uzunluk Öneki',
         q='Her ileti 4 baytlık, big-endian bir uzunlukla başlıyor. Bu program ne yazdırır?',
         code=CODE_PREFIX,
         answer='<pre>message: hello\nneed 6 more\nreject 65536\nneed header</pre><p>İlk tampon 5 baytlık eksiksiz bir ileti taşır. İkincisi 9 bayt bildirir ama yalnızca 3 bayt gelmiştir; alıcı 6 bayt daha beklemelidir. Üçüncüsü 0x00010000 = 65536 bayt bildirir; bu sınırın üstündedir ve herhangi bir bellek ayrılmadan <em>önce</em> reddedilir. Son çağrıda yalnızca 2 bayt vardır, eksiksiz bir başlık bile yoktur. <code>avail &lt; len + 4</code> yerine <code>avail - 4 &lt; len</code> yazmak, <code>len</code> çok büyük olduğunda taşmayı önler.</p>'),
    dict(kind='output', week=40, title='Ağ Sırasında Bir Adres',
         q='Bu program ne yazdırır?',
         code=CODE_ADDR,
         answer='<pre>addr 0xC0A8010A\nC0 A8 01 0A 1F 90 \n192.168.1.10 port 8080</pre><p>192, 168, 1 ve 10 sayıları 0xC0, 0xA8, 0x01 ve 0x0A eder; bu yüzden adresin sayı değeri <code>0xC0A8010A</code>\'dır. Ağ bayt sırası big-endian\'dır; en anlamlı bayt önce gider ve 8080 = 0x1F90 bağlantı noktası <code>1F 90</code> baytlarına dönüşür. Little-endian bir makinede <code>htonl</code> ve <code>htons</code> bunu üretir; baytları kaydırmayla yazmak her makinede aynı sonucu verir.</p>'),
    dict(kind='classic', week=40, title='Uzunluk Önekine Güvenmek',
         q='Bir sunucu istemciden 4 baytlık bir uzunluk okuyor, sonra <code>malloc(len)</code> çağırıyor ve <code>len</code> bayt okuyor. Bu neden tehlikelidir ve sunucu ne yapmalıdır?',
         answer='<p>Uzunluk karşı taraftan gelir; karşı taraf kötü niyetli ya da yalnızca bozuk olabilir. 4 GB\'a yakın bir değer, sunucunun her bağlantı için dev bir blok ayırmasına yol açar; bu, kolay bir hizmet engelleme saldırısıdır. Uzunluk daha sonra bir öğe boyutuyla çarpılırsa ya da sonlandırıcı için 1 eklenirse hesap sarabilir; ayrılan bellek küçük olur ve ardından gelen okuma onu taşar: saldırganın seçtiği bir heap tampon taşması.</p><p>Sunucu öneki <code>ntohl</code> ile çevirmeli (ya da kaydırmayla çözmeli), herhangi bir bellek ayırmadan <em>önce</em> protokolün üst sınırıyla karşılaştırmalı ve çok büyükse bağlantıyı kapatmalıdır. Her boyut hesabı taşmaya karşı denetlenmeli; okuma döngüsü tamponun sonunda değil, bildirilen uzunlukta durmalıdır.</p>'),
    dict(kind='classic', week=40, title='Kısa send\'i Yok Saymak',
         q='Bu sunucudaki yanıt, istemcide zaman zaman yarıda kesiliyor. Hatayı bulun ve onu düzelten bir <code>send_all</code> fonksiyonu yazın.',
         code=r'''send(conn, reply, reply_len, 0);''',
         answer='<p><code>send</code>, örneğin soket tamponu dolmak üzereyken istenenden az bayt aktarabilir; dönüş değeri kaç baytın alındığını söyler. Kod bunu yok sayar; bu yüzden yanıtın kalanı kaybolur. Hataları da yok sayar; üstelik bir sinyal çağrıyı <code>EINTR</code> ile kesebilir.</p><pre>int send_all(int fd, const char *buf, size_t len)\n{\n    while (len &gt; 0) {\n        ssize_t n = send(fd, buf, len, MSG_NOSIGNAL);\n        if (n &lt; 0) {\n            if (errno == EINTR) continue;\n            return -1;\n        }\n        buf += n;\n        len -= (size_t)n;\n    }\n    return 0;\n}</pre><p><code>MSG_NOSIGNAL</code>, kapanmış bir bağlantıya yazmayı sunucuyu öldürecek bir <code>SIGPIPE</code> yerine bir <code>EPIPE</code> hatasına çevirir. Çağıran sonucu denetler ve başarısızlıkta bağlantıyı kapatır.</p>'),
]
