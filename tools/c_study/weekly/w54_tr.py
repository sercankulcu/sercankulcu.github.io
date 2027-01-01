# Hafta 54 çalışma soruları: Gerçek Zamanlı İşletim Sistemleri.

QUESTIONS = [
    dict(kind='mc',
         week=54,
         title='Semaforla Öncelik Evrilmesi',
         q='Düşük öncelikli bir görev, paylaşılan veriyi koruyan ikili bir semaforu tutuyor. Ardından yüksek öncelikli bir görev onda bekliyor ve hiç beklemeyen orta öncelikli bir görev hazır oluyor. Ne olur ve olağan çare nedir?',
         options=['Düşük görev yüksek önceliği devralır; böylece orta görev hiçbir şeyi geciktiremez.', 'Yüksek görev orta görevin arkasında sınırsız bekler; mutex kullanın.', 'Yüksek ve düşük görev kilitlenir; bunun yerine sayma semaforu kullanın.', 'Yüksek görev düşüğü keser ve semaforu yine de alır.'],
         ok=1,
         why="B: orta görev sahibi keser; böylece yüksek görev, kendisiyle ilgisi olmayan bir görevin arkasında bekler. İkili semaforun sahibi ve önceliği devralma yoktur. Mutex sahibini kaydeder ve önceliğini geçici olarak bekleyenin önceliğine yükseltir; bu da beklemeyi sınırlar. Mars Pathfinder'ı sıfırlatan olay budur."),

    dict(kind='classic',
         week=54,
         title='Süper Döngü mü RTOS mu',
         q="Bir aygıt dört fonksiyonlu tek bir süper döngü çalıştırıyor ve fonksiyonlardan biri 50 ms sürüyor. Bu tasarım ne zaman hâlâ doğrudur ve ne zaman RTOS'a geçmelisiniz? Geçişin bedelini söyleyin.",
         answer="<p>Süper döngü, her son tarih karşılandıkça doğrudur. Eş zamanlılık hatası ve görev başına yığın yoktur; küçük aygıtların çoğu için doğru tasarımdır. Kusuru yapısaldır: her görevin periyodu bütün görevlerin yürütme sürelerinin toplamıdır; bu yüzden 50 ms'lik bir işlem 10 ms'lik bir algılayıcı okumasını yaklaşık 54 ms'ye geciktirir ve tek tek fonksiyonları ayarlamak bunu çözmez.</p><p>Süper döngünün karşılayamadığı ölçülmüş bir son tarihi gösterebildiğinizde ve ne durum makinesi ne de kesme bunu çözebildiğinde RTOS'a geçin. Kesmeli bir zamanlayıcı algılayıcı görevini önce çalıştırır, yavaş işi boşluklarda yapar.</p><p>Bedel kabaca on on beş kilobayt flaş artı görev başına bir yığındır; ayrıca bellek koruması olmayan bir yongada her eş zamanlılık tehlikesi geri gelir: yarışlar, kilitlenme, öncelik terslemesi ve sessiz yığın taşması.</p>"),

    dict(kind='mc', title='Gerçek Zamanlı Ne Demek',
         q=r'''Bu sistemlerden hangisi notlardaki anlamıyla gerçek zamanlıdır?''',
         options=[
             r'''Çoğunlukla 1 ms'de yanıt veren, arada bir 50 ms süren sistem.''',
             r'''En kötü durum yükünde bile her seferinde 10 ms içinde yanıt veren sistem.''',
             r'''Denenen bütün tasarımlar arasında ortalama yanıtı en düşük olan sistem.''',
             r'''Ölçülen zamanlaması ne olursa olsun kesmeli bir RTOS çalıştıran sistem.''',
         ], ok=1,
         why=r'''B: gerçek zamanlı, hızlı değil öngörülebilir demektir; önemli olan yanıt süresi için verilen garantidir. A'nın ortalaması daha iyidir, ama 50 ms'den kısa her garantiyi bozar. Ölçüt ortalama değildir; RTOS çalıştırmak da bir sistemi gerçek zamanlı yapmaz, en kötü durum çözümlemesi yapar.'''),

    dict(kind='mc', title='Kayan Bir Periyot',
         q=r'''Bir görev her 10 ms'de bir örnek almalı. Döngüsü <code>read_sensors(); vTaskDelay(pdMS_TO_TICKS(10));</code> biçiminde ve <code>read_sensors</code> 2 ile 4 ms arası sürüyor. Periyoda ne olur ve çözüm nedir?''',
         options=[
             r'''Tam 10 ms kalır, çünkü gecikme tik cinsinden sayılır.''',
             r'''12–14 ms olur ve değişir; yerine vTaskDelayUntil kullanın.''',
             r'''İş ile gecikme örtüştüğü için 6–8 ms olur; kuyruk kullanın.''',
             r'''Biraz titreşimle 10 ms olur; görevin önceliğini artırın.''',
         ], ok=1,
         why=r'''B: <code>vTaskDelay</code> çağrıldığı andan itibaren sayar; bu yüzden periyot iş süresi artı 10 ms olur ve işe göre kayar. <code>vTaskDelayUntil</code> önceki uyanma zamanından sayar; iş periyoda sığdıkça periyot 10 ms kalır. İş ile gecikme hiç örtüşmez; daha yüksek öncelik de gecikmenin nasıl sayıldığını değiştirmez.'''),

    dict(kind='mc', title='Kesmeden Göndermek',
         q=r'''Bir UART kesme işleyicisi, aldığı her baytı bir FreeRTOS kuyruğuyla bir göreve iletmeli. İşleyicide hangi çağrı yer almalıdır?''',
         options=[
             r'''<code>xQueueSend(q, &amp;b, portMAX_DELAY)</code>; hiç bayt kaybolmaz.''',
             r'''<code>xQueueSend(q, &amp;b, 0)</code>; sıfır süre hiç bloklamaz.''',
             r'''<code>xQueueSendFromISR(q, &amp;b, &amp;woken)</code>; işleyiciler için.''',
             r'''<code>xSemaphoreTake(m, 0)</code>, ardından paylaşılan değişkene yazma.''',
         ], ok=2,
         why=r'''C: sıradan API fonksiyonları bloklayabilir ve görev bağlamı için yazılmıştır; kesme işleyicisinin içinde bloklamak sistemi kilitler. <code>FromISR</code> sürümü hiç bloklamaz ve daha yüksek öncelikli bir görevin hazır olup olmadığını <code>woken</code> ile bildirir; böylece işleyici çıkışta bağlam değişimi isteyebilir. Sıfır zaman aşımı görev düzeyindeki fonksiyonu işleyicide kullanılabilir kılmaz; mutex'in de sahibi bir görevdir, kesmede alınamaz.'''),

    dict(kind='output', title='Yavaş Görevi Bölmek',
         q=r'''Fonksiyon, bir geçişi dört görevin sürelerinin toplamı olan bir superloop'ta sensörün ne sıklıkla çalıştığını hesaplıyor. İkinci çağrı, durum makinesine dönüştürülmüş günlük yazmasını modelliyor: geçiş başına 5 tiklik iş, günlük kaydı başına 10 geçiş. Program ne yazdırır?''',
         code=r'''#include <stdio.h>

static void run(const char *name, const int cost[], int steps)
{
    int period = 0, runs = 0;
    for (int i = 0; i < 4; i++) period += cost[i];
    for (int t = 0; t < 2000; t += period) runs++;
    printf("%s: sensor every %d ticks (%d runs), log every %d\n",
           name, period, runs, period * steps);
}

int main(void)
{
    /* sensor, control, log, ui: ticks per pass of the loop */
    const int whole[] = { 2, 1, 50, 1 };
    const int split[] = { 2, 1, 5, 1 };  /* log in 10 steps of 5 */
    run("whole", whole, 1);
    run("split", split, 10);
    return 0;
}''',
         answer=r'''<pre>whole: sensor every 54 ticks (38 runs), log every 54
split: sensor every 9 ticks (223 runs), log every 90</pre><p>Tek parça hâlinde bir geçiş 2 + 1 + 50 + 1 = 54 tik sürer; sensör t = 0, 54, ..., 1998'de, yani 38 kez çalışır ve aralık 10 yerine 54 tiktir. Adımlara bölününce bir geçiş 9 tik sürer ve 223 çalışma elde edilir; bir günlük kaydı artık her 10 geçişte, yani her 90 tikte tamamlanır. Durum makinesi, RTOS olmadan günlük gecikmesini sensör gecikmesiyle takas eder; çizelgeleyici eklemeden önce ilk denenecek şey budur.</p>'''),

    dict(kind='output', title='vTaskDelay ile vTaskDelayUntil',
         q=r'''Periyodik bir görev, süreleri <code>work</code> dizisinde verilen bir iş yapıyor ve 10 tiklik bir periyot istiyor. İlk döngü işten sonra <code>vTaskDelay(10)</code>'u, ikincisi <code>vTaskDelayUntil</code>'i modelliyor. Program hangi uyanma zamanlarını yazdırır?''',
         code=r'''#include <stdio.h>

#define PERIOD 10

int main(void)
{
    const int work[] = { 2, 3, 1, 4, 2 };   /* ticks per run */
    int wake = 0;
    printf("vTaskDelay     :");
    for (int i = 0; i < 5; i++) {
        printf(" %d", wake);
        wake = wake + work[i] + PERIOD;      /* counts from now */
    }
    wake = 0;
    printf("\nvTaskDelayUntil:");
    for (int i = 0; i < 5; i++) {
        printf(" %d", wake);
        wake = wake + PERIOD;                /* from the last wake */
    }
    printf("\n");
    return 0;
}''',
         answer=r'''<pre>vTaskDelay     : 0 12 25 36 50
vTaskDelayUntil: 0 10 20 30 40</pre><p><code>vTaskDelay</code> ile her uyanma, öncekine iş süresi ve 10 eklenerek bulunur: 0 + 2 + 10 = 12, 12 + 3 + 10 = 25, sonra 36 ve 50. Periyot iş süresi artı 10'dur ve işe göre değişir. <code>vTaskDelayUntil</code> önceki uyanma zamanına 10 ekler; iş periyottan kısa olduğu sürece görev, iş ne kadar sürerse sürsün 0, 10, 20, 30 ve 40'ta uyanır.</p>'''),

    dict(kind='output', title='Kuyruk Veriyi Kopyalar',
         q=r'''Bir gönderici, döngüde tek bir <code>Reading</code> değişkenini dolduruyor ve onu iki yoldan iletiyor: bir kuyruk, RTOS kuyruğu gibi öğeyi kopyalıyor; öteki yalnızca adresini saklıyor. Program ne yazdırır?''',
         code=r'''#include <stdio.h>
#include <string.h>

typedef struct { int tick; int value; } Reading;

static Reading copies[3];        /* a queue that copies items */
static const Reading *ptrs[3];   /* a "queue" of pointers */

int main(void)
{
    Reading r;                   /* the sender reuses one buffer */
    for (int i = 0; i < 3; i++) {
        r.tick = i * 10;
        r.value = 100 + i;
        memcpy(&copies[i], &r, sizeof r);
        ptrs[i] = &r;
    }
    for (int i = 0; i < 3; i++)
        printf("copy %d/%d  pointer %d/%d\n", copies[i].tick,
               copies[i].value, ptrs[i]->tick, ptrs[i]->value);
    return 0;
}''',
         answer=r'''<pre>copy 0/100  pointer 20/102
copy 10/101  pointer 20/102
copy 20/102  pointer 20/102</pre><p>Kopyalar her okumanın gönderildiği andaki değerleri korur. Üç işaretçinin üçü de son değerleri, 20/102'yi tutan aynı <code>r</code> değişkenini gösterir. RTOS kuyruğu veriyi kopyalar; böylece sahiplik görevler arasında hiç el değiştirmez ve gönderici tamponunu hemen yeniden kullanabilir. İşaretçi kuyruğu ise nesnenin, alıcı işini bitirene kadar yaşamasını ve değişmemesini gerektirir; örneğin sahipliği işaretçiyle birlikte geçen bir havuz bloğu.</p>'''),

    dict(kind='classic', title='Öncelikleri ve Araçları Seçmek',
         q=r'''Bir aygıtın dört görevi var: motor denetimi (son tarih 1 ms, kendi kodlayıcısını okur), sensör örnekleme (10 ms), kullanıcı arayüzü (100 ms) ve flaşa günlük yazma (son tarihi yok). Sensör görevi okumaları günlük görevine iletiyor; bir UART kesmesi arayüz görevini uyandırmalı; arayüz ve motor görevi bir hedef değer yapısını paylaşıyor. Öncelikleri atayın ve üç bağlantının her biri için bir araç seçin.''',
         answer=r'''<p>Öncelikler önem sırasına göre değil son tarihe göre verilir (deadline-monotonic): en yüksek motor denetimi, ardından sensör örnekleme, sonra arayüz, en düşük de günlük. Günlüğün son tarihi yoktur; işini boşluklarda yapar.</p><p>Sensörden günlüğe: bir kuyruk. Her okumayı kopyalar, günlük görevi kuyrukta bloklanır ve beklerken hiçbir şey harcamaz; sensör sıfır zaman aşımıyla gönderir, böylece yavaş bir günlüğü hiç beklemez. UART kesmesinden arayüze: <code>xSemaphoreGiveFromISR</code> ile verilen ikili bir semafor; baytların kendisi iletilecekse <code>xQueueSendFromISR</code> ile doldurulan bir kuyruk. Paylaşılan hedef değer: ikili semafor değil mutex; arayüz onu tutarken öncelik kalıtımı motor görevinin beklemesini sınırlar. Kritik bölge yalnızca yapının kopyalanmasıdır.</p><p>Her görev bir şeyde bloklanır: motor ve sensör görevleri <code>vTaskDelayUntil</code>'de, günlük kuyruğunda, arayüz semaforunda.</p>'''),

    dict(kind='classic', title='Her Görev Bloklanmalıdır',
         q=r'''Bir geliştirici yüksek öncelikli bir görevi gösterildiği gibi yazıyor. Sistemin geri kalanına ne olduğunu açıklayın ve görevi yeniden yazın.''',
         code=r'''void uart_task(void *arg)
{
    (void)arg;
    for (;;) {
        if (uart_has_byte()) handle(uart_read_byte());
    }
}''',
         answer=r'''<p>Kesmeli bir çizelgeleyici her zaman hazır görevlerin en yüksek öncelikli olanını çalıştırır. Bu görev hiç bloklanmaz, dolayısıyla hep hazırdır: daha düşük öncelikli her görev açlıktan kalır ve hiç çalışamaz; işlemci de hiç uyuyamaz. Görevin yoklaması kendi zamanının tamamını da bir bayt gelip gelmediğini sormakla harcar.</p><p>Beklemeyi kesme yapsın. UART işleyicisi her baytı <code>xQueueSendFromISR</code> ile bir kuyruğa koyar, görev de kuyrukta bloklanır:</p><pre>void uart_task(void *arg)
{
    (void)arg;
    uint8_t b;
    for (;;) {
        if (xQueueReceive(rx_queue, &amp;b, portMAX_DELAY) == pdTRUE) {
            handle(b);
        }
    }
}</pre><p>Kuyruk boşken görev Blocked durumundadır ve hiç çevrim harcamaz; böylece düşük öncelikli görevler çalışır ve boşta görevi çekirdeği uyutabilir.</p>'''),
]
