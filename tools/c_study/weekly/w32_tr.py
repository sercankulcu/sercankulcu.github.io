# Hafta 32 çalışma soruları: Bağlı Veri Yapıları (Türkçe sürüm).
# Kod ve program çıktıları İngilizce sürümle aynıdır.

CODE_32 = r'''#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int value;
    struct Node *next;
} Node;

static void push_front(Node **head, int value)
{
    Node *n = malloc(sizeof *n);
    if (n == NULL) exit(1);
    n->value = value;
    n->next = *head;
    *head = n;
}

static void remove_value(Node **head, int value)
{
    for (Node **link = head; *link != NULL; link = &(*link)->next) {
        if ((*link)->value == value) {
            Node *dead = *link;
            *link = dead->next;
            free(dead);
            return;
        }
    }
}

static void print_list(const Node *n)
{
    for (; n != NULL; n = n->next) {
        printf("%d ", n->value);
    }
    printf("\n");
}

int main(void)
{
    Node *head = NULL;
    push_front(&head, 30);
    push_front(&head, 20);
    push_front(&head, 20);
    push_front(&head, 10);
    print_list(head);
    remove_value(&head, 20);
    print_list(head);
    remove_value(&head, 10);
    print_list(head);
    remove_value(&head, 99);
    remove_value(&head, 30);
    print_list(head);
    printf("empty: %d\n", head == NULL);
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
'''

CODE_REVERSE = r'''#include <stdio.h>

typedef struct Node { int value; struct Node *next; } Node;

static void show(const Node *n)
{
    for (; n != NULL; n = n->next) printf("%d ", n->value);
    putchar('\n');
}

int main(void)
{
    Node pool[4], *head = NULL, *prev = NULL;
    for (int i = 0; i < 4; i++) {        /* push_front, no malloc */
        pool[i].value = (i + 1) * 10;
        pool[i].next = head;  head = &pool[i];
    }
    show(head);
    while (head != NULL) {
        Node *next = head->next;
        head->next = prev;  prev = head;  head = next;
    }
    show(prev);
    return 0;
}
'''

CODE_RING = r'''#include <stdio.h>

typedef struct DNode { int value; struct DNode *prev, *next; } DNode;
static void insert_before(DNode *pos, DNode *n)
{
    n->prev = pos->prev;  n->next = pos;
    pos->prev->next = n;  pos->prev = n;
}
static void unlink_node(DNode *n)
{
    n->prev->next = n->next;  n->next->prev = n->prev;
}
int main(void)
{
    DNode s = { 0, &s, &s };                       /* the sentinel */
    DNode a = { 1, 0, 0 }, b = { 2, 0, 0 }, c = { 3, 0, 0 };
    insert_before(&s, &a);  insert_before(&s, &b);
    insert_before(&a, &c);  unlink_node(&b);
    for (DNode *p = s.next; p != &s; p = p->next)
        printf("%d ", p->value);
    for (DNode *p = s.prev; p != &s; p = p->prev)
        printf("<%d", p->value);
    putchar('\n');
    return 0;
}
'''

QUESTIONS = [
    dict(kind='output', week=32, title='İşaretçiye İşaretçiyle Silme',
         q='Bu program ne yazdırır?',
         code=CODE_32,
         answer='<pre>10 20 20 30 \n10 20 30 \n20 30 \n20 \nempty: 0</pre><p>İlk <code>remove_value(&amp;head, 20)</code> yalnızca 20 değerini tutan ilk düğümü siler, çünkü fonksiyon tek silmeden sonra döner. 10\'u silmek, özel bir durum gerekmeden çağıranın <code>head</code> değişkenini <code>link</code> üzerinden değiştirir; 99\'u silmek hiçbir şeyi değiştirmez. Liste ikinci 20 ile sona erer, bu yüzden boş değildir.</p>'),
    dict(kind='mc', title='Değişmeyen Baş',
         q="Bir fonksiyon <code>void push_front(Node *head, int value)</code> olarak bildirilmiş. Bir düğüm ayırıyor, onu <code>head</code>'in önüne bağlıyor ve <code>head = node;</code> atamasını yapıyor. <code>push_front(list, 5);</code> çağrısından sonra çağıranın listesinde 5 yok. Neden?",
         options=["Yeni düğüm fonksiyonun içinde ayrıldığı için fonksiyon dönünce serbest bırakılır.",
                  "Fonksiyon, çağıranın işaretçisinin bir kopyasını aldı; yalnızca kopya değişti.",
                  "<code>void</code> bir fonksiyon bellek ayıramayacağı için düğümü döndürmelidir.",
                  "Yeni düğümün <code>next</code> alanı <code>NULL</code> yapılmadığı için liste erken biter."],
         ok=1,
         why="B: argümanlar değerle geçirilir; <code>head</code> yerel bir kopyadır ve ona yapılan atama çağırana ulaşmaz (düğüm de sızar). Fonksiyon <code>Node **head</code> almalı ve <code>*head = node;</code> yazmalıdır. A yanlıştır, çünkü <code>malloc</code> belleği serbest bırakılana dek yaşar; D yanlıştır, çünkü yeni düğümün <code>next</code> alanı <code>NULL</code> değil, eski başı göstermelidir."),
    dict(kind='mc', title='Bir Listeyi Serbest Bırakmak',
         q="Tek bağlı bir listenin her düğümünü hangi döngü doğru biçimde serbest bırakır?",
         options=['<code>while (n) { free(n); n = n-&gt;next; }</code>',
                  '<code>while (n) { n = n-&gt;next; free(n); }</code>',
                  '<code>while (n) { Node *t = n-&gt;next; free(n); n = t; }</code>',
                  '<code>while (n-&gt;next) { free(n-&gt;next); n = n-&gt;next; }</code>'],
         ok=2,
         why="C: ardıl düğüm, düğüm serbest bırakılmadan önce saklanır. A, <code>free(n)</code>'den sonra <code>n-&gt;next</code>'i okur; bu bir serbest bırakma sonrası kullanımdır ve bellek henüz yeniden kullanılmadığı için çoğu zaman çalışıyor gibi görünür. B önce ilerler; bu yüzden birinci yerine ikinci düğümü serbest bırakır, sonunda da <code>free(NULL)</code> çağırır ve baş düğüm sızar. D ilk düğümü hiç serbest bırakmaz ve serbest bırakılmış belleği okur."),
    dict(kind='mc', title='Kuyruk İşaretçisi Olmayan Bir Kuyruk',
         q="Bir kuyruk, yalnızca <code>head</code> işaretçisi tutan tek bağlı bir liste üzerine kurulmuş. Ekleme sona, çıkarma baştan yapılıyor. İki işlem neye mal olur?",
         options=["İkisi de O(1)'dir, çünkü bağlı liste elemanlarını hiç taşımaz.",
                  "Ekleme O(1), çıkarma O(n)'dir, çünkü baş düğüm aranmalıdır.",
                  "Ekleme O(n), çıkarma O(1)'dir, çünkü her ekleme sona kadar yürür.",
                  "İkisi de O(n)'dir, çünkü her işlem bütün düğümleri dolaşmalıdır."],
         ok=2,
         why="C: baş düğümü çıkarmak için yalnızca baş işaretçisi yeter, ama son düğümü bulmak bütün listeyi yürümeyi gerektirir. Bir <code>tail</code> işaretçisi tutmak eklemeyi de O(1) yapar; doğru yapılması gereken ayrıntı, son düğüm çıkarılınca <code>tail</code>'i yeniden <code>NULL</code> yapmaktır."),
    dict(kind='mc', title='Ortaya Ekleme, Dürüstçe',
         q="Bağlı bir listenin ortasına ekleme, bir dizinin ortasına eklemeden gerçekten ne zaman daha ucuzdur?",
         options=["Her zaman, çünkü listeye ekleme O(1), diziye ekleme O(n)'dir.",
                  "Yalnızca liste çift bağlıysa, çünkü tek bağlı listede arama gerekir.",
                  "Yalnızca büyük elemanlarda, çünkü liste sakladığı elemanları hiç kopyalamaz.",
                  "Yalnızca düğümün gireceği yerin işaretçisi zaten elinizdeyse."],
         ok=3,
         why="D: bağlantıyı kurmak O(1)'dir; ama konumun önce bulunması gerekiyorsa arama iki yapıda da O(n)'dir ve dizi, bitişik ve önbellek dostu olduğu için genellikle kazanır. A'daki ders kitabı iddiası, işaretçinin zaten elde olduğunu sessizce varsayar. Tek bağlı bir liste de bilinen bir düğümün arkasına O(1)'de ekleme yapabilir."),
    dict(kind='output', title='Yerinde Ters Çevirmek',
         q='Bu program ne yazdırır?',
         code=CODE_REVERSE,
         answer="<pre>40 30 20 10 \n10 20 30 40 </pre><p>İlk döngü her düğümü listenin önüne koyar; bu yüzden liste tersten kurulur: 40 30 20 10. Ardından döngü üç işaretçiyle her <code>next</code> işaretçisini ters çevirir: listenin geri kalanını saklar, geçerli düğümü bir öncekine yöneltir ve ilerler. Döngü bitince <code>prev</code> yeni baştır. Hiçbir düğüm ayrılmaz, taşınmaz ya da kopyalanmaz; yalnızca bağlantılar değişir.</p>"),
    dict(kind='output', title='Bekçili Bir Halka',
         q="<code>s</code> bir bekçi düğümdür: halkayı kapatan kalıcı bir sahte düğüm. Bu program ne yazdırır?",
         code=CODE_RING,
         answer="<pre>3 1 &lt;1&lt;3</pre><p>Bekçinin önüne eklemek sona eklemektir; bu yüzden halkada 1, 2 bulunur. <code>c</code>'yi <code>a</code>'nın önüne eklemek sırayı 3, 1, 2 yapar; <code>b</code>'yi çıkarmak 3, 1 bırakır. İleri yürüyüş bekçiden başlayıp <code>next</code> ile yine bekçiye döner, geri yürüyüş <code>prev</code>'i izler. Ne <code>insert_before</code> ne de <code>unlink_node</code> ilk ya da son düğüm için bir sınama gerektirir: bekçi sayesinde her gerçek düğümün her zaman iki komşusu vardır.</p>"),
    dict(kind='classic', title='Çıkarma ve Kuyruk Sonu',
         q="Bir kuyruk, bir <code>Queue</code> yapısında <code>Node *head</code>, <code>Node *tail</code> ve <code>size_t count</code> tutuyor. Öndeki değeri çıkaran, onu <code>*out</code>'a yazan ve kuyruk boşsa <code>false</code> döndüren <code>bool queue_dequeue(Queue *q, int *out)</code> fonksiyonunu yazın.",
         answer="<pre>bool queue_dequeue(Queue *q, int *out)\n{\n    Node *front = q-&gt;head;\n    if (front == NULL) return false;\n    *out = front-&gt;value;\n    q-&gt;head = front-&gt;next;\n    if (q-&gt;head == NULL) q-&gt;tail = NULL;   /* became empty */\n    free(front);\n    q-&gt;count--;\n    return true;\n}</pre><p>Değer okunur ve baş ilerletilir; düğüm ancak bundan sonra serbest bırakılır. Unutulması kolay satır <code>tail</code>'i temizleyen satırdır: o olmasa, bir sonraki ekleme <code>tail-&gt;next</code>'i az önce serbest bırakılan düğümün içine yazardı.</p>"),
    dict(kind='classic', title='Aynı Karmaşıklık, Farklı Hız',
         q="Bağlı bir listede saklanan 200 000 int'i toplamak, onları bir dizide toplamaktan birkaç kat uzun sürüyor; oysa iki döngü de O(n)'dir ve aynı toplamaları yapar. Farkı, her elemanın bellek maliyetiyle birlikte açıklayın.",
         answer="<p>Bellek yaklaşık 64 baytlık önbellek satırları hâlinde getirilir. Dizi bitişiktir; bir getirme on altı int getirir ve sıralı düzeni tanıyan önden getirme (prefetching) donanımı sonraki satırları gerekmeden önce getirir. Liste düğümleri ise belleğe dağılmış ayrı ayırmalardır; <code>next</code> işaretçilerini izlemek önden getirmeyi işe yaramaz kılar ve neredeyse her adım yüzlerce döngüye mal olan bir önbellek ıskalaması olabilir.</p><p>Bellek de aynı şeyi söyler: dizi eleman başına 4 bayt kullanır; her liste düğümü ise int'i, bir işaretçiyi ve dolguyu (genellikle 16 bayt) ve buna ek olarak yaklaşık 16 baytlık ayırıcı kaydını tutar. Aynı veri için yaklaşık sekiz kat bellek, önbellek satırı başına da daha az yararlı bayt demektir.</p>"),
    dict(kind='classic', title='Bekçi Dalları Neden Kaldırır',
         q="Sıradan bir çift bağlı listeden bir düğüm çıkarmak iki <code>if</code> deyimi gerektirir; dairesel ve bekçi düğümlü bir listede hiç gerektirmez. Nedenini açıklayın ve bekçinin bedelini söyleyin.",
         answer="<p>Sıradan bir listede ilk düğümün öncülü, son düğümün ardılı yoktur; bu yüzden çıkarma işlemi <code>node-&gt;prev</code> ve <code>node-&gt;next</code>'in <code>NULL</code> olup olmadığına bakmalı ve gerekirse onların yerine <code>head</code> ya da <code>tail</code>'i güncellemelidir. Bekçi, <code>next</code>'i ilk gerçek düğümü, <code>prev</code>'i son gerçek düğümü gösteren kalıcı bir sahte düğümdür; halka onun üzerinden kapanır. Bu yüzden her gerçek düğümün her zaman gerçek bir öncülü ve ardılı vardır ve çıkarma yalnızca şudur:</p><pre>node-&gt;prev-&gt;next = node-&gt;next;\nnode-&gt;next-&gt;prev = node-&gt;prev;</pre><p>Boş liste, kendini gösteren bekçidir. Bedeli liste başına fazladan bir düğümdür; Linux çekirdeğindeki <code>list_head</code> tam olarak bu tasarımı kullanır.</p>"),
]
