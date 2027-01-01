# -*- coding: utf-8 -*-
CODE_TOK = r'''#include <stdio.h>
#include <string.h>

int main(void)
{
    char text[] = "a,b;c,d;e";
    for (char *g = strtok(text, ";"); g != NULL;
         g = strtok(NULL, ";")) {
        printf("group:");
        for (char *t = strtok(g, ","); t != NULL;
             t = strtok(NULL, ","))
            printf(" %s", t);
        printf("\n");
    }
    puts("done");
    return 0;
}
'''

CODE_ATOM = r'''#include <stdio.h>
#include <stdatomic.h>
#include <stdbool.h>

int main(void)
{
    atomic_int n = 5;
    int old = atomic_fetch_add(&n, 3);
    printf("%d %d\n", old, atomic_load(&n));
    int expected = 5;
    bool ok = atomic_compare_exchange_strong(&n, &expected, 100);
    printf("%d %d %d\n", ok, expected, atomic_load(&n));
    ok = atomic_compare_exchange_strong(&n, &expected, 100);
    printf("%d %d %d\n", ok, expected, atomic_load(&n));
    return 0;
}
'''

CODE_STATIC = r'''#include <stdio.h>

static const char *name_static(int n)
{
    static char buf[16];
    snprintf(buf, sizeof buf, "item-%d", n);
    return buf;
}

static const char *name_r(int n, char *buf, size_t size)
{
    snprintf(buf, size, "item-%d", n);
    return buf;
}

int main(void)
{
    const char *a = name_static(1);
    const char *b = name_static(2);
    printf("%s %s\n", a, b);
    char x[16], y[16];
    printf("%s %s\n", name_r(1, x, sizeof x), name_r(2, y, sizeof y));
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=41, title='Bir Koşulu Beklemek',
         q='<code>pthread_cond_wait</code> neden bir <code>if</code> içinde değil de, yüklemi yeniden sınayan bir <code>while</code> döngüsü içinde çağrılmalıdır?',
         options=['Çağrı koşul doğru olmadan uyanabilir; öğeyi başka iş parçacığı önce alabilir.',
                  'Muteks çağrıdan önce bırakılmadıkça çağrı hemen geri döner ve bekleme yapmaz.',
                  'Döngü muteksi kilitli tutar, bir <code>if</code> deyimi ise onu bırakırdı.',
                  'Sinyalleri sayan şey bu döngüdür, böylece sinyallerin hiçbiri kaybolmaz.'],
         ok=0,
         why='A: sahte uyanmalara izin verilir ve sinyal ile bekleyenin muteksi yeniden alması arasında başka bir iş parçacığı beklenen şeyi tüketebilir. Her uyanmadan sonra yüklemi yeniden sınamak tek doğru kalıptır; <code>if</code> ise nadiren ve yük altında ortaya çıkan bir hata üretir.'),
    dict(kind='classic', week=41, title='Veri Yarışı Neden Tanımsızdır',
         q='İki iş parçacığı, paylaşılan bir <code>int</code> üzerinde hiçbir senkronizasyon olmadan <code>counter++</code> çalıştırıyor. Standardın bunu sonucun yalnızca yanlış bir sayı olması diye değil de neden tanımsız davranış diye adlandırdığını açıklayın.',
         answer='<p>Artırma üç adımdır (yükle, topla, sakla); bu yüzden iç içe geçen iki iş parçacığı bir güncellemeyi kaybedebilir. Bu tek başına yalnızca yanlış bir değer verirdi. Ama standart daha da ileri gider: senkronizasyon olmadan, en az biri yazan iki iş parçacığının bir nesneye erişmesi bir veri yarışıdır ve veri yarışı, programdan bütün gereksinimleri geri çeker.</p><p>Bu nedenle derleyici değişkeni bir yazmaçta tutabilir, erişimleri yeniden sıralayabilir ya da hiçbir yarış olmadığı varsayımıyla eniyileme yapabilir. Hangi iç içe geçmenin olduğunu sormak, dilin vermediği bir güvenceyi baştan varsaymaktır. Çözüm bir muteks ya da <code>&lt;stdatomic.h&gt;</code>\'taki bir atomik türdür; <code>volatile</code> yardımcı olmaz.</p>'),
    dict(kind='mc', week=41, title='İki Kilit, İki Sıra',
         q='1. iş parçacığı önce A, sonra B mutex\'ini kilitliyor; 2. iş parçacığı önce B, sonra A\'yı kilitliyor. Ara sıra iki iş parçacığı da kalıcı olarak duruyor. Güvenilir çözüm nedir?',
         options=['Durumlarını görsünler diye iki mutex\'i de <code>volatile</code> bildirmek',
                  'Gerçekten tutulduğundan emin olmak için her mutex\'i iki kez kilitlemek',
                  'Her iş parçacığının mutex\'leri tek ve sabit bir genel sırayla almasını sağlamak',
                  'İki mutex\'in yerine paylaşılan tek bir koşul değişkeni kullanmak'],
         ok=2,
         why='C: bu bir kilitlenmedir: her iş parçacığı bir mutex\'i tutar ve ötekini bekler; bekleme çizgesinde bir döngü oluşur. Bütün iş parçacıkları mutex\'leri sıralayıp her zaman artan sırayla kilitlerse döngü oluşamaz. <code>volatile</code>\'ın kilitlerle ilgisi yoktur; olağan bir mutex\'i iki kez kilitlemek iş parçacığını kendisiyle kilitler; koşul değişkeni ise her zaman bir mutex ister.'),
    dict(kind='mc', week=41, title='İş Parçacığına &i Geçirmek',
         q='Bir program işçilerini <code>for (int i = 0; i &lt; 4; i++) pthread_create(&amp;t[i], NULL, worker, &amp;i);</code> ile başlatıyor; her işçi <code>*(int *)arg</code> değerini yazdırıyor. Çıktıda sık sık aynı sayı yineleniyor ya da 4 görünüyor. Neden?',
         options=['<code>pthread_create</code>, <code>int</code>\'i kopyalar ama ancak iş parçacığı başladıktan sonra',
                  'Her iş parçacığı, döngünün sürekli değiştirdiği tek bir değişkenin adresini alır',
                  'İş parçacıkları ters sırayla çalışır, bu yüzden her biri sonraki turu görür',
                  'Bir <code>int</code> iş parçacığına geçirilemeyecek kadar küçüktür, üst bitleri kaybolur'],
         ok=1,
         why='B: <code>pthread_create</code> değeri değil, işaretçiyi geçirir. Dört iş parçacığı da <code>&amp;i</code>\'yi paylaşır ve bir iş parçacığı onu okuduğunda döngü ilerlemiş ya da bitmiş olabilir (döngüden sonra <code>i</code> artık yoktur bile). Her iş parçacığının kendi nesnesi olmalıdır; örneğin iş parçacıkları birleştirilene dek yaşayan bir <code>int ids[4]</code> dizisinin bir öğesi.'),
    dict(kind='mc', week=41, title='_Thread_local Ne Sağlar',
         q='<code>static _Thread_local int depth;</code> bildirimi çok iş parçacıklı bir programa ne sağlar?',
         options=['Bütün iş parçacıklarının paylaştığı tek bir kopya; her erişimi atomiktir',
                  'Her iş parçacığının yığınında, fonksiyon dönünce kaybolan bir kopya',
                  'Yalnızca ana iş parçacığının yazabildiği, ötekilerin okuyabildiği bir değişken',
                  'Her iş parçacığının kendi <code>depth</code> kopyası olur, kilit gerekmez'],
         ok=3,
         why='D: iş parçacığı ömrü, her iş parçacığının iş parçacığı başlarken oluşturulan ve bitince yok edilen kendi örneğini alması demektir. Başka hiçbir iş parçacığı ona ulaşamadığı için senkronize edilecek bir şey yoktur. Özyineleme derinliği ya da hata kodu gibi iş parçacığına özgü durumlar için yararlıdır (<code>errno</code>\'nun kendisi de iş parçacığına özgüdür). Atomik bir paylaşım değildir ve yığında durmaz.'),
    dict(kind='output', week=41, title='İç İçe strtok',
         q='Bu program ne yazdırır?',
         code=CODE_TOK,
         answer='<pre>group: a b\ndone</pre><p><code>strtok</code>, konumunu gizli tek bir statik değişkende tutar. İç döngünün <code>strtok(g, ",")</code> çağrısı, dış döngünün kaydettiği konumun yerine kendi konumunu koyar. İç döngü <code>"a,b"</code>\'nin sonuna geldiğinde (oradaki <code>;</code> zaten null bayta çevrilmişti) kaydedilen konum o sondadır; bu yüzden dıştaki <code>strtok(NULL, ";")</code> de <code>NULL</code> döndürür ve <code>c,d</code> ile <code>e</code> grupları hiç görülmez. <code>strtok</code>\'un iş parçacıklarında güvensiz olmasının nedeni de bu paylaşılan durumdur; <code>strtok_r</code> konumu bir argüman olarak alır.</p>'),
    dict(kind='output', week=41, title='Atomik İşlemler',
         q='Bu program ne yazdırır? (Tek iş parçacıklıdır; yalnızca her işlemin ne döndürdüğünü gösterir.)',
         code=CODE_ATOM,
         answer='<pre>5 8\n0 8 8\n1 8 100</pre><p><code>atomic_fetch_add</code>, toplamayı bölünmez tek bir adımda yapar ve <em>eski</em> değeri döndürür. <code>atomic_compare_exchange_strong</code>, yeni değeri yalnızca nesne hâlâ <code>expected</code>\'a eşitse yazar. İlk seferde nesne 5 değil 8 tutar; değiş tokuş başarısız olur ve geçerli değer olan 8 <code>expected</code>\'a yazılır. Bu yüzden ikinci deneme başarılı olur. Bu yeniden deneme kalıbı, kilitsiz güncellemelerin temelidir.</p>'),
    dict(kind='output', week=41, title='Statik Tamponlu Bir Fonksiyon',
         q='Bu program ne yazdırır?',
         code=CODE_STATIC,
         answer='<pre>item-2 item-2\nitem-1 item-2</pre><p><code>name_static</code> her seferinde aynı statik tamponu döndürür; bu yüzden ikinci çağrı, ilk işaretçinin gösterdiği metnin üzerine yazar. Tek iş parçacığında bile bu şaşırtıcı bir sonuç verir; iki iş parçacığı onu aynı anda çağırırsa bir veri yarışı olur. <code>name_r</code> yeniden girişlidir: belleği çağıran verir, fonksiyon kendine ait bir durum tutmaz. <code>localtime_r</code> ve <code>strtok_r</code> gibi <code>_r</code> sürümlerinin yaptığı budur.</p>'),
    dict(kind='classic', week=41, title='Kilidi Tutarak Dönmek',
         q='Birkaç saatlik yükten sonra bir hesaba dokunan her iş parçacığı takılıp kalıyor. Hatayı bulun ve düzeltin.',
         code=r'''int account_withdraw(Account *a, long amount)
{
    pthread_mutex_lock(&a->lock);
    if (a->balance < amount)
        return -1;
    a->balance -= amount;
    pthread_mutex_unlock(&a->lock);
    return 0;
}''',
         answer='<p>Erken <code>return -1</code>, fonksiyondan mutex hâlâ kilitliyken çıkar. Bu hesap için <code>pthread_mutex_lock</code> çağıran bir sonraki iş parçacığı sonsuza dek bekler. Bu yalnızca bir para çekme reddedildiğinde olur; hatanın geç ve yük altında ortaya çıkmasının nedeni budur.</p><pre>int account_withdraw(Account *a, long amount)\n{\n    int result = 0;\n    pthread_mutex_lock(&amp;a-&gt;lock);\n    if (a-&gt;balance &lt; amount) {\n        result = -1;\n    } else {\n        a-&gt;balance -= amount;\n    }\n    pthread_mutex_unlock(&amp;a-&gt;lock);\n    return result;\n}</pre><p>Tek bir çıkış yolu, kilidi açmayı unutmayı olanaksız kılar; daha uzun fonksiyonlarda aynısı <code>goto unlock</code> ile yapılır. Kilitleme ile kilit açma arasındaki her yol, hata yolları da dâhil, denetlenmelidir.</p>'),
    dict(kind='classic', week=41, title='Sınırlı Bir Kuyruktan Almak',
         q='Bir kuyrukta <code>items[CAP]</code>, <code>head</code>, <code>count</code>, <code>lock</code> adlı bir mutex ile <code>not_empty</code> ve <code>not_full</code> koşul değişkenleri var. Kuyruk boşken bekleyen <code>int queue_pop(Queue *q)</code> fonksiyonunu yazın ve her adımı açıklayın.',
         answer='<pre>int queue_pop(Queue *q)\n{\n    pthread_mutex_lock(&amp;q-&gt;lock);\n    while (q-&gt;count == 0) {\n        pthread_cond_wait(&amp;q-&gt;not_empty, &amp;q-&gt;lock);\n    }\n    int v = q-&gt;items[q-&gt;head];\n    q-&gt;head = (q-&gt;head + 1) % CAP;\n    q-&gt;count--;\n    pthread_cond_signal(&amp;q-&gt;not_full);\n    pthread_mutex_unlock(&amp;q-&gt;lock);\n    return v;\n}</pre><p>Mutex, üreticilerin de değiştirdiği <code>items</code>, <code>head</code> ve <code>count</code> alanlarını korur. <code>pthread_cond_wait</code>, iş parçacığı uyurken mutex\'i bırakır ve dönmeden önce yeniden alır; böylece bu arada bir üretici öğe ekleyebilir. Sınama <code>if</code> değil, <code>while</code>\'dır; çünkü uyanma sahte olabilir ya da öğeyi başka bir tüketici önce alabilir. Fonksiyon bir öğe çıkardıktan sonra <code>not_full</code>\'a sinyal verir; böylece yer bekleyen bir üretici uyanır.</p>'),
]
