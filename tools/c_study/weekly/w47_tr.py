# Hafta 47 çalışma soruları: Olay Güdümlü ve Ölçeklenebilir G/Ç.

QUESTIONS = [
    dict(kind='mc',
         week=47,
         title="Yüzde 100'de Boşta Duran Sunucu",
         q='Tek iş parçacıklı bir <code>epoll</code> sunucusu, bağlı ve boşta tek bir istemciyle bir çekirdeği yüzde 100 kullanıyor. Her istemci soketi <code>EPOLLIN | EPOLLOUT</code> ile kaydedilmiş ve kayıt hiç değiştirilmemiş. En olası neden nedir?',
         options=['Soket neredeyse hep yazılabilir olduğundan epoll_wait hemen döner.', "Kenar tetiklemeli kip açıktır ve döngü EAGAIN'e kadar okumamıştır.", 'epoll_wait kayıtlı her tanımlayıcıyı tarar; bu, çağrı başına O(n) maliyetlidir.', 'recv EAGAIN döndürmüş ve döngü bunu ölümcül hata saymıştır.'],
         ok=0,
         why='A: gönderim arabelleğinde yeri olan bir soket neredeyse her zaman yazılabilirdir; bu yüzden <code>epoll_wait</code> hep hemen döner ve döngü boşuna döner. Yazılabilirliği yalnızca bekleyen çıktı varken isteyin. Boşaltılmamış kenar tetiklemeli bir soket bağlantıyı takılı bırakır, boşa döndürmez; epoll da O(n) değil, O(hazır) maliyetlidir.'),

    dict(kind='output',
         week=47,
         title='Akıştan Satır Ayırmak',
         q='Akışta ileti sınırı yoktur; bu yüzden olay döngülü sunucu okumalar arasında artan baytları tutar. Bu program ne yazdırır?',
         code='#include <stdio.h>\n#include <string.h>\n\n#define BUF_SIZE 16\n\nstatic char   in[BUF_SIZE];\nstatic size_t in_used;\n\nstatic void feed(const char *chunk)\n{\n    size_t n = strlen(chunk);\n    memcpy(in + in_used, chunk, n);\n    in_used += n;\n\n    char *start = in;\n    char *nl;\n    while ((nl = memchr(start, \'\\n\', (size_t)(in + in_used - start))) != NULL) {\n        printf("line: %.*s\\n", (int)(nl - start), start);\n        start = nl + 1;\n    }\n    size_t leftover = (size_t)(in + in_used - start);\n    memmove(in, start, leftover);\n    in_used = leftover;\n    printf("kept %zu byte(s)\\n", in_used);\n}\n\nint main(void)\n{\n    feed("ab");\n    feed("c\\nde");\n    feed("f\\ng");\n    feed("\\n");\n    return 0;\n}',
         answer='<pre>kept 2 byte(s)\nline: abc\nkept 2 byte(s)\nline: def\nkept 1 byte(s)\nline: g\nkept 0 byte(s)</pre><p>Bir satır parça parça gelebilir; bu yüzden eksik veri arabellekte kalır ve her okumadan sonra öne taşınır. "abc" ancak ikinci parça satır sonunu getirince, "g" ise ancak son parça getirince tamamlanır.</p>'),

    dict(kind='mc', week=47, title='recv EAGAIN Döndürdü',
         q='Olay döngüsünde, engellemesiz bir istemci soketindeki <code>recv</code> çağrısı -1 döndürüyor ve <code>errno</code> değeri <code>EAGAIN</code>. İşleyici ne yapmalıdır?',
         options=[
             'Bağlantıyı kapatmalıdır; çünkü recv bir hata bildirmiştir.',
             'Veri gelene kadar recv\'i bir döngü içinde hemen yeniden çağırmalıdır.',
             'Döngüye dönüp epoll soketi hazır bildirene kadar beklemelidir.',
             'Soketi yeniden engelleyen kipe alıp recv\'i bir kez daha çağırmalıdır.',
         ], ok=2,
         why='C: engellemesiz bir tanımlayıcıda <code>EAGAIN</code> başarısızlık değil, "şu an bir şey yok" demektir. İşleyici <code>epoll_wait</code>\'e döner; veri geldiğinde epoll soketi bildirir. Kapatmak sağlıklı bir istemciyi düşürür (yeni başlayanların en sık hatası), sıkı bir yeniden deneme döngüsü işlemciyi boşa harcar, engelleyen kip ise öbür bütün bağlantıları durdurur.'),

    dict(kind='mc', week=47, title="EPOLLET Altında Tek recv",
         q='Bir soket <code>EPOLLIN | EPOLLET</code> ile kaydedilmiş. 10.000 bayt geliyor; işleyici 4096 baytlık bir tamponla <code>recv</code>\'i bir kez çağırıp döngüye dönüyor. Kalan baytlara ne olur?',
         options=[
             'Sokette kalırlar ve daha fazla veri gelene kadar yeni bir olay gelmez.',
             'epoll_wait soketi hemen yeniden bildirir; bu yüzden sonra okunurlar.',
             'Çekirdek, tampona sığmayan baytları atar.',
             'recv, çağıran hepsine yetecek bir tampon verene kadar bekler.',
         ], ok=0,
         why='A: kenar tetiklemeli kip bir durumu değil bir geçişi bildirir: veri geldiğinde size bir kez haber verilir. Okunmayan baytlar başka bir bildirim olmadan sokette bekler ve bağlantı takılmış gibi görünür. EPOLLET altında <code>EAGAIN</code> gelene kadar döngüyle okuyun. B seçeneği varsayılan seviye tetiklemeli kipi anlatır.'),

    dict(kind='mc', week=47, title='İşleyici Neden Tek Bayt Yazar',
         q='Çalışılmış örnekte <code>SIGINT</code> işleyicisi <code>wake[1]</code>\'e yalnızca bir bayt yazıyor, döngü de <code>wake[0]</code>\'ı izliyor. Kapanış neden bu yolla yapılır?',
         options=[
             'Bir işleyici, sinyal tamamen işlenene kadar dönemez.',
             'write sinyal güvenlidir; döngü de olayı sıradan biçimde işler.',
             'epoll\'un sinyaller için izleyebildiği tek tanımlayıcı borudur.',
             'Bayt, çekirdeğin kesilen epoll_wait çağrısını yeniden başlatmasını sağlar.',
         ], ok=1,
         why='B: bir sinyal işleyicisi yalnızca async-signal-safe fonksiyonları çağırabilir ve <code>write</code> bunlardan biridir. Kendine boru (self-pipe) yöntemi sinyali sıradan bir okunabilirlik olayına dönüştürür; böylece kapanış işi (bağlantıları kapatmak, istatistikleri yazdırmak) döngüde, kütüphanenin tamamı kullanılabilirken yapılır. Linux\'taki <code>signalfd</code> aynı işi borusuz yapar; yani tek yol boru değildir.'),

    dict(kind='output', week=47, title="recv'in Beş Durumu",
         q='Bu program, engellemesiz bir <code>recv</code> sonucunu beş duruma ayıran sınıflandırmayı bir dizi taklit sonuca uygular. Ne yazdırır?',
         code='#include <stdio.h>\n\nenum err { NONE, AGAIN, INTR, RESET };\n\nstatic const char *action(long n, enum err e)\n{\n    if (n > 0) return "got data, read again";\n    if (n == 0) return "peer closed, close";\n    if (e == AGAIN) return "not ready, back to loop";\n    if (e == INTR) return "interrupted, retry";\n    return "real error, close";\n}\n\nint main(void)\n{\n    const long n[] = { 120, -1, 40, -1, 0, -1 };\n    const enum err e[] = { NONE, INTR, NONE, AGAIN, NONE, RESET };\n    for (int i = 0; i < 6; i++)\n        printf("recv=%ld: %s\\n", n[i], action(n[i], e[i]));\n    return 0;\n}',
         answer='<pre>recv=120: got data, read again\nrecv=-1: interrupted, retry\nrecv=40: got data, read again\nrecv=-1: not ready, back to loop\nrecv=0: peer closed, close\nrecv=-1: real error, close</pre><p>Pozitif sonuç veridir ve işleyici yeniden okur, çünkü bekleyen veri olabilir. Sıfır, karşı tarafın düzenli kapanışıdır. -1 sonucu <code>errno</code>\'ya göre üç farklı anlam taşır: <code>EAGAIN</code> (ya da <code>EWOULDBLOCK</code>) boşaltmanın olağan sonudur, <code>EINTR</code> yeniden denenir, yalnızca geri kalanlar gerçek hatadır.</p>'),

    dict(kind='output', week=47, title='Yazılabilirlik İstemek',
         q='Bu program notlardaki kuralı izler: <code>EPOLLOUT</code> yalnızca bekleyen çıktı varken istenir ve tamponun alabileceğinden fazlası kuyruğa konmaz. Program ne yazdırır?',
         code='#include <stdio.h>\n\n#define BUF_SIZE 8\nstatic size_t out_used, out_sent;\n\nstatic void show(const char *what)\n{\n    printf("%-8s used=%zu sent=%zu interest=%s\\n", what, out_used,\n           out_sent, out_used > out_sent ? "IN|OUT" : "IN");\n}\n\nint main(void)\n{\n    show("start");\n    out_used += 6;   show("queue 6");\n    out_sent += 4;   show("send 4");\n    out_sent += 2;   show("send 2");\n    if (out_sent == out_used) out_used = out_sent = 0;\n    show("drained");\n    size_t n = 9;\n    printf("queue %zu: %s\\n", n,\n           out_used + n > BUF_SIZE ? "too much, close" : "ok");\n    return 0;\n}',
         answer='<pre>start    used=0 sent=0 interest=IN\nqueue 6  used=6 sent=0 interest=IN|OUT\nsend 4   used=6 sent=4 interest=IN|OUT\nsend 2   used=6 sent=6 interest=IN\ndrained  used=0 sent=0 interest=IN\nqueue 9: too much, close</pre><p>Yazılabilirlik yalnızca <code>out_used &gt; out_sent</code> iken istenir; kısmi bir gönderim bu isteği sürdürür, tampon boşaldığı anda istek kaldırılır. Böylece boşta bir bağlantı <code>epoll_wait</code>\'in boşuna dönmesine yol açmaz. Tam boşaltmadan sonra iki sayaç da sıfıra döner. Sığmayan bir yanıt, istemcinin okumadığı anlamına gelir; sunucu sınırsız tamponlamak yerine bağlantıyı kapatır.</p>'),

    dict(kind='classic', week=47, title='Yerel Değişkenler Nereye Gitti',
         q='Engelleyen, bağlantı başına bir iş parçacığı kullanan bir sunucu, bir bağlantının ilerlemesini yerel değişkenlerde tutar. Olay döngüsü bunu neden yapamaz, onların yerini ne alır ve model karşılığında ne kazanır?',
         answer='<p>Engelleyen bir işleyici <code>recv</code> içinde bekler; bu yüzden yarısı okunmuş satırı ve protokoldeki konumu tutan yığın çerçevesi okumalar arasında yaşamaya devam eder. Olay döngüsü ise bir olayı işleyip <code>epoll_wait</code>\'e döner; aynı bağlantının bir sonraki olayı yüzlerce başka olaydan sonra gelebilir ve yığın çerçevesi artık yoktur.</p><p>Bu yüzden her bağlantının açık bir durum nesnesi olmalıdır: tanımlayıcı, doluluk düzeyiyle bir girdi tamponu, kullanılan ve gönderilen sayaçlarıyla bir çıktı tamponu, protokol durumu (başlık okunuyor, gövde okunuyor, yazılıyor gibi bir enum), bir kapanış bayrağı ve boşta kalma zaman aşımı için son etkinlik zamanı. Bir deyimler dizisi, bu alanlar üzerinde çalışan bir durum makinesine dönüşür.</p><p>Karşılığında tek bir iş parçacığı, her biri birkaç yüz bayttan birkaç kilobayta kadar yer tutan binlerce bağlantıya hizmet eder; bağlantı başına yığın, bağlam geçişi ve kilit gerekmez.</p>'),

    dict(kind='classic', week=47, title='Olay Döngüsü mü, İş Parçacığı Havuzu mu',
         q='Olay döngüsü ne zaman doğru tasarımdır, iş parçacığı havuzu ne zaman daha iyidir? nginx ya da Redis gibi gerçek sunucular ikisini nasıl birleştirir?',
         answer='<p>Olay döngüsü, her biri az iş gerektiren çok sayıda bağlantıya uygundur: vekil sunucular, sohbet ya da önbellek gibi G/Ç ağırlıklı sunucular. Kilit gerektirmez ve bağlantı başına az bellek harcar; ama tek bir iş parçacığıdır, yani tek bir çekirdek kullanır ve tek bir engelleyen çağrı (eşzamanlı bir DNS sorgusu, bir disk okuması, yavaş bir özetleme) bütün bağlantıları durdurur.</p><p>İş parçacığı havuzu, ağır ya da kaçınılmaz biçimde engelleyen işleri olan daha az sayıda bağlantıya uygundur: işlemci ağırlıklı hesaplama, disk G/Ç\'si, parola özetleme, eşzamanlı çalışan bir dış kütüphane. Bütün çekirdekleri kullanır ve kodu düz bir akış olarak bırakır; bedeli kilitler ve iş parçacığı başına yığınlardır.</p><p>Gerçek sunucular ikisini birleştirir: her biri kendi bağlantılarına sahip, çekirdek başına bir olay döngüsü ve gerçekten engelleyen işler için ayrı bir havuz; havuzun sonuçları döngüye olay olarak geri döner.</p>'),

    dict(kind='classic', week=47, title='Kaybolan Veda',
         q='Bir öğrenci <code>conn_process_input</code> içindeki "quit" işleyişini aşağıdaki gibi değiştiriyor. İstemciler artık çoğu zaman "bye" yanıtını alamıyor ve sunucu ara sıra çöküyor. İki sorunu da açıklayın ve düzeltmeyi verin.',
         code='if (len == 4 && memcmp(start, "quit", 4) == 0) {\n    conn_queue(c, "bye\\n", 4);\n    conn_close(c);              /* done with this client */\n    return;\n}',
         answer='<p><b>Kaybolan yanıt.</b> <code>conn_queue</code> "bye" iletisini yalnızca çıktı tamponuna kopyalar; ileti daha sonra, soket yazılabilir olduğunda gönderilir. Hemen kapatmak tamponu atar; son yanıt kaybolur.</p><p><b>Çökme.</b> <code>conn_close</code>, <code>c</code>\'yi serbest bırakır, ama çağıranlar onu kullanmayı sürdürür: <code>conn_readable</code>, <code>conn_process_input</code> döndükten sonra <code>c-&gt;closing</code>\'i sınar, ana döngü de ardından aynı işaretçiyle <code>conn_writable</code> ve <code>conn_update_interest</code>\'i çağırır. Bu, serbest bırakıldıktan sonra kullanımdır.</p><p><b>Düzeltme</b> notlardakidir: bağlantıyı işaretleyin, çıktı boşaldıktan sonra döngü kapatsın.</p><pre>if (len == 4 &amp;&amp; memcmp(start, "quit", 4) == 0) {\n    conn_queue(c, "bye\\n", 4);\n    c-&gt;closing = true;\n    break;\n}\n/* in the loop: */\nif (c-&gt;closing &amp;&amp; c-&gt;out_sent &gt;= c-&gt;out_used) conn_close(c);</pre><p>Bağlantıları yalnızca tek bir yer kapatır; bu da o yinelemede <code>c</code>\'nin son kullanımından sonradır. <code>conn_close</code> da tanımlayıcıyı serbest bırakmadan önce epoll\'dan çıkarır.</p>'),
]
