# -*- coding: utf-8 -*-
CODE_FLAG = r'''#include <stdio.h>
#include <signal.h>

static volatile sig_atomic_t stop = 0;

static void on_int(int sig) { (void)sig; stop = 1; }

int main(void)
{
    signal(SIGINT, on_int);
    int work = 0;
    while (!stop) {
        work++;
        if (work == 3) raise(SIGINT);
    }
    printf("stopped after %d steps\n", work);
    stop = 0;
    signal(SIGINT, on_int);
    raise(SIGINT);
    printf("stop = %d\n", (int)stop);
    return 0;
}
'''

CODE_WALL = r'''#include <stdio.h>

static long fake_write(const char *buf, size_t len)
{
    size_t n = len < 5 ? len : 5;
    printf("[%.*s]", (int)n, buf);
    return (long)n;
}

static int write_all(const char *buf, size_t len)
{
    while (len > 0) {
        long n = fake_write(buf, len);
        if (n < 0) return -1;
        buf += n;
        len -= (size_t)n;
    }
    return 0;
}

int main(void)
{
    if (write_all("hello, pipe!", 12) == 0) puts("\nall sent");
    return 0;
}
'''

CODE_EXIT = r'''#include <stdio.h>
#include <stdlib.h>

static void first(void)  { puts("handler 1"); }
static void second(void) { puts("handler 2"); }

static void finish(int quick)
{
    fflush(stdout);
    if (quick) _Exit(EXIT_SUCCESS);
    exit(EXIT_SUCCESS);
}

int main(void)
{
    atexit(first);
    atexit(second);
    puts("work done");
    finish(0);
}
'''

QUESTIONS = [
    dict(kind='mc', week=39, title='Sessiz Boru Okuyucusu',
         q='Bir ebeveyn süreç boru oluşturup çatallanıyor; çocuk süreç, dosya sonuna dek borudan okuyor. Ebeveyn verisini yazıyor, sonra çocuğu bekliyor, ama çocuk hiç bitmiyor. En olası neden nedir?',
         options=['Çocuk, okuduktan sonra <code>_exit</code> yerine <code>exit</code> çağırmalıydı.',
                  'Boru tamponu doludur, çünkü bir boru aynı anda en çok bir bayt tutabilir.',
                  'Ebeveyn yazma ucunu hâlâ açık tutuyor, okuyucu dosya sonunu hiç görmüyor.',
                  'Çocuk, okuyabilmek için önce ebeveyn üzerinde <code>waitpid</code> çağırmalıdır.'],
         ok=2,
         why='C: okuyucu, dosya sonunu ancak yazma ucunun bütün kopyaları, ebeveynin kendi kopyası da dâhil, kapandığında görür. Her süreç kullanmadığı boru uçlarını kapatmalıdır; bu yüzden ebeveyn beklemeye geçmeden önce yazma ucunu kapatmalıdır.'),
    dict(kind='mc', week=39, title='Ebeveyn mi Çocuk mu',
         q='<code>pid_t pid = fork();</code> başarılı olduktan sonra kod, iki süreçten hangisinde çalıştığını nasıl anlar?',
         options=['<code>pid</code> çocukta ebeveynin süreç kimliği, ebeveynde ise 0\'dır',
                  '<code>pid</code> çocukta 0, ebeveynde ise çocuğun süreç kimliğidir',
                  '<code>getpid()</code>, çocuk <code>exec</code> çağırana dek çocukta 0 döndürür',
                  '<code>fork</code>\'tan yalnızca ebeveyn döner; çocuk <code>main</code>\'den yeniden başlar'],
         ok=1,
         why='B: iki süreç de aynı komuttan, belleğin özdeş kopyalarıyla devam eder; bu yüzden tek fark dönüş değeridir: çocukta 0, ebeveynde yeni çocuğun kimliği, çocuk oluşturulamadıysa negatif bir değer. Çocuk ebeveynini <code>getppid()</code> ile bulabilir; kendi <code>getpid()</code> değeri hiçbir zaman 0 değildir.'),
    dict(kind='mc', week=39, title='Sunucunun Altındaki Zombiler',
         q='Her istek için bir çocuk süreç çatallayan, uzun süre çalışan bir sunucunun altında <code>ps</code>, <code>Z</code> (defunct) durumunda çok sayıda süreç gösteriyor. Nedeni nedir?',
         options=['Çocuklar sonlandı, ama sunucu çıkış durumlarını <code>waitpid</code> ile hiç toplamadı',
                  'Çocuklar bir döngüde takılı kaldı ve artık hiçbir sinyale yanıt vermiyor',
                  'Sunucu sonlandı; bu yüzden çocukların durumlarını bildirecek bir ebeveyni kalmadı',
                  'Çocuklar <code>exit</code> yerine <code>_exit</code> çağırdı ve temizliği atladı'],
         ok=0,
         why='A: zombi, sonlanmış ama çıkış durumu toplanmamış bir çocuktur; ebeveyn <code>wait</code> ya da <code>waitpid</code> çağırana dek çekirdek onun süreç tablosu girdisini tutar. Çözüm her çocuğu toplamaktır; örneğin bir döngü içinde <code>waitpid(-1, &amp;st, WNOHANG)</code> ile ya da <code>SIGCHLD</code>\'yi <code>SIG_IGN</code> yaparak. Ebeveyni ölmüş çocukları init sahiplenir ve toplar; bu yüzden C şıkkı zombi üretmez.'),
    dict(kind='mc', week=39, title='Sinyal İşleyicisinin İçinde',
         q='Bir <code>SIGINT</code> işleyicisinin içinde aşağıdakilerden hangisini yapmak güvenlidir?',
         options=['Hangi sinyalin geldiğini bildirmek için <code>printf</code> çağırmak',
                  'Geçerli durumun bir kopyasını saklamak için <code>malloc</code> çağırmak',
                  'Programın paylaşılan verisini koruyan mutex\'i kilitlemek',
                  'Bir <code>volatile sig_atomic_t</code> bayrağı kurup geri dönmek'],
         ok=3,
         why='D: işleyici programı her yerde kesebilir; <code>printf</code> ya da <code>malloc</code> çalışırken, iç durumları yarı güncellenmişken bile. Onları yeniden çağırmak bu durumu bozar ya da kilitlenmeye yol açar. Kesilen kodun zaten tuttuğu bir mutex\'i kilitlemek de kilitlenmeye yol açar. Yalnızca sinyal-güvenli fonksiyonlar çağrılabilir; güvenli kalıp bir bayrak kurmak ve asıl işi ana döngüde yapmaktır.'),
    dict(kind='output', week=39, title='Bayrak Kalıbı',
         q='Bu program ne yazdırır? (<code>signal</code> ve <code>raise</code> standart C\'nin parçasıdır.)',
         code=CODE_FLAG,
         answer='<pre>stopped after 3 steps\nstop = 1</pre><p><code>raise</code>, sinyali geri dönmeden önce teslim eder; bu yüzden işleyici üçüncü adımda çalışır ve yalnızca bayrağı kurar. Döngü bayrağı bir sonraki sınamasında görür ve biter. İşleyici hiçbir şey yazdırmaz; güvenli yöntem budur. İşleyici ikinci <code>raise</code>\'dan önce yeniden kurulur, çünkü <code>signal</code> ile bazı sistemler bir teslimden sonra eylemi varsayılana döndürür; <code>sigaction</code> bu farkı ortadan kaldırır.</p>'),
    dict(kind='output', week=39, title='Her Şeyi Yazmak',
         q='<code>fake_write</code>, her çağrıda en çok 5 bayt kabul eden bir boruya yapılan <code>write</code> çağrısını taklit ediyor. Bu program ne yazdırır?',
         code=CODE_WALL,
         answer='<pre>[hello][, pip][e!]\nall sent</pre><p>Kısa yazma bir hata değildir: çağrı ne kadarını kabul ettiğini bildirir; çağıranın işaretçiyi ilerletip kalanı yeniden denemesi gerekir. On iki bayt üç çağrıda, 5 + 5 + 2 olarak gider. <code>write</code>\'ı bir kez çağırıp dönüş değerini yok sayan bir program, borularda ve soketlerde sessizce veri kaybeder. Gerçek bir <code>write_all</code>, çağrı <code>EINTR</code> ile başarısız olduğunda da yeniden dener.</p>'),
    dict(kind='output', week=39, title='exit ve _Exit',
         q='Bu program ne yazdırır? <code>main</code> bunun yerine <code>finish(1)</code> çağırsaydı ne yazdırırdı?',
         code=CODE_EXIT,
         answer='<pre>work done\nhandler 2\nhandler 1</pre><p><code>exit</code>, <code>atexit</code> ile kaydedilen fonksiyonları kayıt sırasının tersiyle çalıştırır, sonra akışları boşaltıp kapatır. <code>finish(1)</code> ile yalnızca <code>work done</code> görünür: <code>_Exit</code> (ve POSIX\'teki <code>_exit</code>) süreci işleyicileri çalıştırmadan hemen sonlandırır. <code>exec</code> işlemi başarısız olan bir çocuğun <code>_exit</code> çağırmasının nedeni budur: ebeveynin işleyicilerinin ve tamponlarının kopyalarına sahiptir; onları ikinci kez çalıştırmak etkilerini yineler.</p>'),
    dict(kind='classic', week=39, title='İki Kez Yazdırılan Metin',
         q='<code>./prog &gt; out.txt</code> olarak çalıştırılan bu program <code>start end</code> satırını iki kez yazıyor. <code>start</code>, <code>fork</code>\'tan önce yazdırıldığı hâlde neden iki kez görünür? Düzeltin.',
         code=r'''printf("start ");
fork();
printf("end\n");''',
         answer='<p><code>printf</code> dosyaya hemen yazmaz; <code>"start "</code> metnini sürecin içindeki stdio tamponuna koyar. Çıktı bir dosyaya gidiyorsa tampon yalnızca dolduğunda ya da çıkışta boşaltılır (uçbirimde bile onu boşaltacak bir satır sonu yoktur). <code>fork</code> tampon da dâhil sürecin bütün belleğini kopyalar; bu yüzden iki süreç de <code>"start "</code> metnini tutar, ikisi de <code>"end\\n"</code> ekler ve ikisi de çıkışta tamponu boşaltır.</p><p>Çözüm, çatallanmadan önce tamponu boşaltmaktır: <code>fork()</code>\'tan hemen önce <code>fflush(stdout);</code>. Çatallanan her program önce akışlarını boşaltmalıdır; tamponu atan <code>exec</code> için de aynısı geçerlidir.</p>'),
    dict(kind='classic', week=39, title='ls > out.txt Komutunu Çalıştırmak',
         q='Bir kabuğun <code>ls -l &gt; out.txt</code> komutu için çalıştırdığı kodu yazın: <code>ls</code>\'i standart çıktısı dosyaya gidecek biçimde başlatın ve onu bekleyin. Hataları denetleyin.',
         answer='<pre>pid_t pid = fork();\nif (pid &lt; 0) { perror("fork"); return -1; }\nif (pid == 0) {\n    int fd = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\n    if (fd &lt; 0) { perror("open"); _exit(127); }\n    if (dup2(fd, STDOUT_FILENO) &lt; 0) { perror("dup2"); _exit(127); }\n    close(fd);\n    char *argv[] = { "ls", "-l", NULL };\n    execvp("ls", argv);\n    perror("execvp");\n    _exit(127);\n}\nint status;\nif (waitpid(pid, &amp;status, 0) &lt; 0) { perror("waitpid"); return -1; }</pre><p>Yönlendirme çocukta, <code>fork</code> ile <code>exec</code> arasında yapılır; böylece kabuğun kendi çıktısı etkilenmez. <code>dup2</code>, 1 numaralı tanımlayıcının dosyayı göstermesini sağlar; artık gerekmeyen özgün tanımlayıcı kapatılır. <code>exec</code> açık tanımlayıcıları korur; bu yüzden <code>ls</code> farkında olmadan dosyaya yazar. <code>exec</code> geri dönerse başarısız olmuştur ve çocuk <code>_exit</code> ile sonlanır. Ebeveyn çocuğu <code>waitpid</code> ile toplar; böylece geride zombi kalmaz.</p>'),
    dict(kind='classic', week=39, title='Çocuk Neden _exit Kullanır',
         q='Başarısız bir <code>execvp</code> çağrısından sonra çocuk süreç <code>exit(127)</code> değil, <code>_exit(127)</code> çağırıyor. <code>exit</code> ile ne bozulurdu?',
         answer='<p><code>fork</code>\'tan sonra çocuk, ebeveyndeki her şeyin bir kopyasına sahiptir: yazılmamış stdio tamponlarının ve <code>atexit</code> işleyicileri listesinin. <code>exit</code> bu tamponları boşaltır ve bu işleyicileri çalıştırır; böylece ebeveynin yazdırıp henüz boşaltmadığı metin iki kez yazılır: bir kez çocuk, daha sonra bir kez de ebeveyn tarafından. Geçici dosyaları silen, günlüğe bir satır yazan ya da bir bağlantıya veda iletisi gönderen işleyiciler de iki kez çalışır.</p><p><code>_exit</code> süreci hemen sonlandırır ve bunların hiçbirini yapmaz. 127 durumu, kabuktaki "komut bulunamadı" geleneğidir; böylece ebeveyn, başarısız bir <code>exec</code>\'i komutun kendi başarısızlığından ayırt edebilir.</p>'),
]
