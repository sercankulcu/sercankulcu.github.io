# Hafta 33 çalışma soruları: Ağaçlar, Hash Tabloları ve Soyut Veri Türleri (Türkçe sürüm).
# Kod ve program çıktıları İngilizce sürümle aynıdır.

CODE_ORDERS = r'''#include <stdio.h>

typedef struct Tree { int key; struct Tree *left, *right; } Tree;
static Tree pool[8];                  /* nodes without malloc */
static int used = 0;

static void insert(Tree **link, int key)
{
    while (*link != NULL)
        link = key < (*link)->key ? &(*link)->left : &(*link)->right;
    pool[used].key = key;         /* children are already NULL */
    *link = &pool[used++];
}
static void pre(const Tree *n)
{ if (n) { printf("%d ", n->key); pre(n->left); pre(n->right); } }
static void post(const Tree *n)
{ if (n) { post(n->left); post(n->right); printf("%d ", n->key); } }
int main(void)
{
    Tree *root = NULL;
    int keys[] = { 50, 30, 70, 20, 40, 60, 45 };
    for (int i = 0; i < 7; i++) insert(&root, keys[i]);
    pre(root);  putchar('\n');  post(root);  putchar('\n');
    return 0;
}
'''

CODE_BUCKETS = r'''#include <stdio.h>

int main(void)
{
    unsigned keys[] = { 3, 11, 19, 6, 27 };
    unsigned sizes[] = { 8, 16 };
    for (int s = 0; s < 2; s++) {
        unsigned chain[16] = { 0 }, longest = 0;
        printf("%u buckets:", sizes[s]);
        for (int i = 0; i < 5; i++) {
            unsigned b = keys[i] % sizes[s];
            printf(" %u->%u", keys[i], b);
            if (++chain[b] > longest) longest = chain[b];
        }
        printf(", longest chain %u\n", longest);
    }
    return 0;
}
'''

CODE_DEPTH = r'''#include <stdio.h>

typedef struct Tree { int key; struct Tree *left, *right; } Tree;
static int insert(Tree **link, Tree *n)      /* returns the depth */
{
    int key = n->key, depth = 1;
    for (; *link != NULL; depth++)
        link = key < (*link)->key ? &(*link)->left : &(*link)->right;
    *link = n;
    return depth;
}

int main(void)
{
    int sorted[] = { 1, 2, 3, 4, 5, 6, 7 };
    int mixed[] = { 4, 2, 6, 1, 3, 5, 7 };
    Tree a[7] = { 0 }, b[7] = { 0 }, *ra = NULL, *rb = NULL;
    for (int i = 0; i < 7; i++) {
        a[i].key = sorted[i];
        b[i].key = mixed[i];
        printf("%d/%d ", insert(&ra, &a[i]), insert(&rb, &b[i]));
    }
    putchar('\n');
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=33, title='Sıralı Girdi ve Ağaçlar',
         q='Sıradan bir ikili arama ağacına 1, 2, 3, ..., 1000 anahtarları bu sırayla eklenir. Ortaya çıkan ağacın biçimi nedir ve bir arama neye mal olur?',
         options=['Yüksekliği yaklaşık 10 olan dengeli bir ağaç; bu yüzden arama O(log n) adım sürer.',
                  'Yüksekliği 1000 olan bir zincir, çünkü her anahtar öncekinin sağ çocuğu olur.',
                  'Biçimi, anahtarlar için seçilen sağlama (hash) fonksiyonuna bağlı olan bir ağaç.',
                  'Yüksekliği 1000 olan bir zincir, ama arama yine de O(log n) kalır.'],
         ok=1,
         why='B: her yeni anahtar öncekilerin hepsinden büyüktür; bu yüzden son düğümün sağına gider ve ağaç bağlı listeye dönüşür. Arama O(n) olur. Sıradan bir ağacın en kötü durum güvencesi yoktur; AVL ve kırmızı-siyah gibi kendini dengeleyen türler dönüşümlerle bu güvenceyi geri getirir.'),
    dict(kind='classic', week=33, title='Sağlama Tablosunu Büyütmek',
         q='Zincirlemeli bir hash tablosu, yük çarpanı yaklaşık 0,75\'i geçince kova sayısını ikiye katlıyor. Mevcut her kaydın neden yeniden sağlanması gerekir ve ekleme neden hâlâ amortize O(1)\'dir?',
         answer='<p>Bir kaydın kovası <code>hash(key) % bucket_count</code> ile bulunur. Kova sayısı değişince sonuç neredeyse her anahtar için değişir; eski kovasında bırakılan bir kayda, arama şimdi hangi dizini hesaplıyorsa orada ulaşılamaz. Bu yüzden büyütmenin maliyeti O(n)\'dir.</p><p>Sayı her seferinde iki katına çıktığı için bu pahalı adım seyrek yaşanır: n eklemedeki bütün yeniden boyutlandırmaların toplam işi n ile orantılıdır. Eklemelere yayıldığında her biri ortalamada O(1)\'e mal olur; büyüyen dizide de durum aynıdır.</p>'),
    dict(kind='mc', title='Bir Ağacı Serbest Bırakmak',
         q="Bir fonksiyon, bir ikili arama ağacının her düğümünü özyinelemeli olarak serbest bırakıyor. Düğümleri hangi sırayla ziyaret etmelidir?",
         options=["Ara sıralı: sol alt ağaç, düğüm, sağ alt ağaç; böylece düğümler sıralı biçimde bırakılır.",
                  "Ön sıralı: düğüm, sol alt ağaç, sağ alt ağaç; böylece önce kök bırakılır.",
                  "Ardıl sıralı: sol alt ağaç, sağ alt ağaç, düğüm; böylece önce çocuklar bırakılır.",
                  "Her sıra olur, çünkü <code>free</code> alt ağaçları da serbest bırakır."],
         ok=2,
         why="C: bir düğüm, çocuklarının tek işaretçilerini tutar. Onu önce serbest bırakmak (ön sıralı dolaşımda ya da sağ çocuk için ara sıralı dolaşımda) daha sonra <code>n-&gt;left</code> ya da <code>n-&gt;right</code>'ı serbest bırakılmış bellekten okumak, yani serbest bırakma sonrası kullanım, ya da alt ağaçları sızıntı olarak kaybetmek demektir. <code>free</code> yalnızca kendisine verilen bloğu bırakır; bu yüzden D yanlıştır."),
    dict(kind='mc', title='Ödünç Alınmış Anahtar',
         q="Bir hash tablosunun <code>map_put</code> fonksiyonu dizgiyi kopyalamadan <code>e-&gt;key = key;</code> atamasını yapıyor. Çağıran, tabloyu bir döngüde <code>snprintf(buf, sizeof buf, \"key%03d\", i); map_put(m, buf, i);</code> ile dolduruyor. Ne olur?",
         options=["Hiçbir sorun çıkmaz, çünkü her çağrı <code>buf</code> dizgisini değerle geçirir.",
                  "Her kayıt aynı tamponu gösterir; saklanan bütün anahtarlar son anahtara dönüşür.",
                  "Derleyici çağrıyı reddeder, çünkü <code>buf</code> bir <code>const char *</code> değildir.",
                  "Yalnızca ilk kayıt saklanır, çünkü sonraki anahtarlar işaretçi olarak eşittir."],
         ok=1,
         why="B: C, karakterlerin bir kopyasını değil dizinin adresini geçirir; bu yüzden her kayıt aynı işaretçiyi saklar ve <code>buf</code>'ta o an ne varsa onu görür. <code>buf</code>'ın ömrü bitince de işaretçiler sarkık kalır. Tablo anahtarı kopyalamalı (<code>strlen(key) + 1</code> bayt ayırıp <code>memcpy</code> ile), kopyayı da <code>map_remove</code> ve <code>map_destroy</code> içinde serbest bırakmalıdır. Bir <code>char *</code>, itirazsız <code>const char *</code>'a dönüşür."),
    dict(kind='mc', title='O(1) Ne Zaman O(n) Olur',
         q="Bir web hizmeti, istek parametrelerini basit ve herkesçe bilinen bir hash fonksiyonu kullanan bir hash tablosunda saklıyor. Bir saldırgan, aynı hash değerini verecek biçimde seçilmiş binlerce parametre adı gönderiyor. Ne olur ve olağan savunma nedir?",
         options=["Her arama uzun tek bir zinciri yürür ve O(n)'e mal olur; rastgele tohumlu bir hash bunu önler.",
                  "Tablo zincirler yeniden kısalana dek büyür; aramalar ortalamada O(1) kalır.",
                  "Tablo yinelenen hash değerlerini algılayıp reddeder; bir şey yapmak gerekmez.",
                  "Zincir sıralı tutulduğu için aramalar O(log n) olur; daha büyük bir tablo bunu çözer."],
         ok=0,
         why="A: bütün anahtarlar tek bir kovaya düşerse her arama ve her ekleme n uzunluğunda bir zinciri yürür; n ekleme O(n kare)'ye mal olur, bu da bir hizmet engellemesidir. Büyümek işe yaramaz (B), çünkü eşit hash değerleri kova sayısı ne olursa olsun bir arada kalır. Savunma, saldırganın kestiremeyeceği bir hash'tir: örneğin başlangıçta rastgele bir tohumla kullanılan SipHash."),
    dict(kind='output', title='Ön Sıralı ve Ardıl Sıralı',
         q='Bu program ne yazdırır?',
         code=CODE_ORDERS,
         answer="<pre>50 30 20 40 45 70 60 \n20 45 40 30 60 70 50 </pre><p>Ağacın kökünde 50, altında 30 ve 70 vardır; 30'un altında 20 ve 40, 70'in solunda 60 bulunur; 45 de 40'ın sağ çocuğudur. Ön sıralı dolaşım bir düğümü alt ağaçlarından önce ziyaret eder; bu yüzden kök başta gelir. Ardıl sıralı dolaşım onu iki alt ağaçtan sonra ziyaret eder; bu yüzden her çocuk ebeveyninden önce yazılır ve kök en sona kalır: bir ağacın güvenle serbest bırakılabileceği sıra budur. Ekleme <code>Tree **link</code> deyimini kullanır; bu yüzden boş ağaç için özel bir durum gerekmez.</p>"),
    dict(kind='output', title='Kovaları İkiye Katlamak',
         q="Bir tablo, anahtarın kovasını <code>key % bucket_count</code> ile seçiyor. Bu program ne yazdırır?",
         code=CODE_BUCKETS,
         answer="<pre>8 buckets: 3-&gt;3 11-&gt;3 19-&gt;3 6-&gt;6 27-&gt;3, longest chain 4\n16 buckets: 3-&gt;3 11-&gt;11 19-&gt;3 6-&gt;6 27-&gt;11, longest chain 2</pre><p>8 kovayla 3, 11, 19 ve 27 arasındaki farklar 8'in katlarıdır; bu yüzden dördü de 3. kovaya düşer. 16 kovaya çıkınca 11 ile 27'nin dizini değişir ve bu kayıtlar taşınmalıdır: bir tablo büyüyünce her kaydın yeniden hash'lenmesinin nedeni budur. Bir anahtar ya yerinde kalır ya da tam eski kova sayısı kadar kayar. Örnek, zayıf bir hash'in neden tehlikeli olduğunu da gösterir: düzenli bir örüntüsü olan anahtarların hepsi tek bir zincire düşebilir.</p>"),
    dict(kind='output', title='Ekleme Sırası ve Derinlik',
         q="<code>insert</code>, yeni düğümün yerleştirildiği derinliği döndürür (kökün derinliği 1'dir). İki ağaç aynı yedi anahtarı farklı sıralarla alıyor. Bu program ne yazdırır?",
         code=CODE_DEPTH,
         answer="<pre>1/1 2/2 3/2 4/3 5/3 6/3 7/3 </pre><p>Sıralı girdide her anahtar öncekilerin hepsinden büyüktür; bu yüzden en derin düğümün sağına gider. Derinlikler 1, 2, 3, ..., 7 diye büyür ve ağaç, aranması bağlı liste kadar yavaş bir zincire dönüşür. Ortadaki anahtarı önce eklemek, aynı anahtarlar için yüksekliği 3 olan tam dengeli bir ağaç verir. Tek bir <code>printf</code> içindeki iki çağrı herhangi bir sırayla çalışabilir, ama farklı ağaçlar üzerinde çalıştıkları için çıktı buna bağlı değildir.</p>"),
    dict(kind='classic', title='Bir Aralığı Saymak',
         q="Bir ikili arama ağacının <code>lo</code> ile <code>hi</code> arasındaki (ikisi de dâhil) anahtarlarının sayısını döndüren özyinelemeli <code>int count_range(const TreeNode *n, int lo, int hi)</code> fonksiyonunu yazın. Fonksiyon, böyle anahtar içeremeyecek alt ağaçlara girmemelidir.",
         answer="<pre>int count_range(const TreeNode *n, int lo, int hi)\n{\n    if (n == NULL) return 0;\n    if (n-&gt;key &lt; lo) return count_range(n-&gt;right, lo, hi);\n    if (n-&gt;key &gt; hi) return count_range(n-&gt;left, lo, hi);\n    return 1 + count_range(n-&gt;left, lo, hi)\n             + count_range(n-&gt;right, lo, hi);\n}</pre><p>Budamayı arama ağacının değişmezi yapar: bir düğümün anahtarı <code>lo</code>'dan küçükse sol alt ağacındaki her şey daha da küçüktür; bu yüzden yalnızca sağ alt ağaç katkı verebilir. <code>hi</code>'den büyük anahtarlar için de durum simetriktir. Yalnızca aralığın içindeki düğümler iki yanı da dolaşır. Bunun gibi aralık sorguları, hiçbir sıra tutmayan bir hash tablosu yerine ağaç seçmenin bir nedenidir.</p>"),
    dict(kind='classic', title='Yapıyı Seçmek',
         q="Her durum için bir dizi, bir ikili arama ağacı ya da bir hash tablosu seçin ve seçiminizi gerekçelendirin: (a) yalnızca bir sözcüğün 100 000 sözcüklük bir sözlükte olup olmadığını soran bir yazım denetleyicisi; (b) iki tarih arasındaki bütün randevuları listelemesi gereken bir takvim; (c) birkaç kez numarayla ya da adla aranan on iki ay adı.",
         answer="<p>(a) Hash tablosu. Tek soru tam anahtarla üyeliktir; hash tablosu bunu ortalamada O(1)'de yanıtlar ve sıraya hiç gerek yoktur.</p><p>(b) Dengeli bir arama ağacı (veri seyrek değişiyorsa sıralı bir dizi). Sorgu bir aralıktır; ağaç başlangıcı O(log n)'de bulur, sonra randevuları sırayla yürür. Hash tablosu tarihleri dağıtır ve her kaydı incelemek zorunda kalırdı.</p><p>(c) Düz bir dizi. On iki elemanda, bitişik bellek üzerinde doğrusal tarama iki yapıyı da geçer: büyük O sabitleri gizler; hash hesabı ya da işaretçi kovalamak on iki karşılaştırmadan pahalıdır.</p>"),
]
