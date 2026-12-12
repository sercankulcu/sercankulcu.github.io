# Hafta 29 çalışma soruları: Program ve Kütüphane Derleme (Türkçe sürüm).
# Kod ve program çıktıları İngilizce sürümle aynıdır.

CODE_BUILD = r'''#include <stdio.h>

#ifndef LEVEL
#define LEVEL 1
#endif

int main(void)
{
#ifdef DEBUG
    puts("debug build");
#endif
#ifndef NDEBUG
    puts("assertions on");
#else
    puts("assertions off");
#endif
    printf("level %d\n", LEVEL);
    return 0;
}
'''

CODE_STATIC = r'''#include <stdio.h>

static int calls = 0;            /* internal linkage: nm shows b */

static int next_id(void)         /* internal linkage: nm shows t */
{
    static int id = 100;         /* initialized once, kept */
    calls++;
    return id++;
}

int main(void)
{
    int a = next_id();
    int b = next_id();
    int c = next_id();
    printf("%d %d %d\n", a, b, c);
    printf("calls = %d\n", calls);
    return 0;
}
'''

QUESTIONS = [
    dict(kind='mc', week=29, title='nm Çıktısını Okumak',
         q='<code>nm helpers.o</code> komutu, <code>grow</code> fonksiyonunu <code>t</code> harfiyle, <code>stack_create</code> fonksiyonunu ise <code>T</code> harfiyle listeliyor. Bu fark size ne söyler?',
         options=['İkisi de bu dosyada tanımlıdır, ancak <code>grow</code> <code>static</code> olduğu için başka dosyalarca görülmez.',
                  'İkisi de bu dosyada tanımlıdır, ancak <code>grow</code> hâlâ tanımsızdır ve başka bir nesne dosyasından sağlanmalıdır.',
                  '<code>grow</code> fonksiyonu veri bölümünde, <code>stack_create</code> fonksiyonu ise metin bölümünde yer alır.',
                  '<code>grow</code> fonksiyonu kütüphaneden dışarı aktarılır, <code>stack_create</code> ise dosyaya özel kalır.'],
         ok=0,
         why='A: iki harf de simgenin bu nesne dosyasının metin bölümünde tanımlı olduğunu gösterir. Büyük harf dış bağlantıyı, küçük harf ise <code>static</code>\'in ürettiği iç bağlantıyı belirtir. Tanımsız bir simge <code>U</code> ile gösterilirdi.'),
    dict(kind='mc', week=29, title='Kütüphane Nesnelerden Sonra',
         q='<code>libintarray.a</code> bu fonksiyonu içerdiği hâlde <code>gcc -lintarray main.c -o app</code> komutu "undefined reference to <code>intarray_create</code>" hatasıyla düşüyor. Çözüm nedir?',
         options=['Kütüphane her adrese yüklenebilsin diye <code>-fPIC</code> eklemek.',
                  'Kütüphaneyi kaynağın arkasına almak: <code>gcc main.c -lintarray -o app</code>.',
                  'Arşivin adını, <code>lib</code> öneki ile başlamayacak biçimde yeniden adlandırmak.',
                  'Bağlayıcı zaten geçerli dizine baktığı için <code>-L.</code> seçeneğini kaldırmak.'],
         ok=1,
         why='B: bağlayıcı argümanlarını soldan sağa okur ve bir kütüphaneden yalnızca o ana dek tanımsız olduğu bilinen simgeleri karşılayan üyeleri alır. Kütüphane başa konursa <code>main.c</code> henüz bir şey istemeden incelenir ve hiçbir şey çıkarılmaz. Kütüphaneler, onları kullanan dosyalardan sonra gelir.'),
    dict(kind='mc', title='Eksik Ayırıcı',
         q="<code>make</code> çalıştırılınca hemen 4. satırı göstererek <code>*** missing separator. Stop.</code> hatası veriyor. 4. satır, bir kuralın altındaki komuttur. En olası neden nedir?",
         options=['Komut boşluklarla girintilenmiştir; Make ise orada bir sekme karakteri ister.',
                  'Kuralın <code>.PHONY</code> satırı yoktur; bu yüzden Make hedefi gerçek bir dosya sanar.',
                  'O satırda kullanılan değişkene <code>:=</code> gerekirken <code>=</code> ile değer verilmiştir.',
                  '<code>-MMD -MP</code> hiç eklenmediği için başlık bağımlılık dosyaları eksiktir.'],
         ok=0,
         why="A: bir komut (recipe) satırı gerçek bir sekme karakteriyle başlamalıdır. Boşluklar çoğu düzenleyicide sekmeyle aynı görünür; bu yüzden bu, Make'in en sık görülen hatasıdır. Eksik bir <code>.PHONY</code> ya da özyinelemeli <code>=</code> davranışı değiştirir ama ayrıştırmayı bozmaz; eksik <code>.d</code> dosyalarını da <code>-include</code> sessizce geçer."),
    dict(kind='mc', title='Başlık Değişince Hiçbir Şey Derlenmiyor',
         q="Bir projenin Makefile'ı her <code>.c</code> dosyasını bir kalıp kuralıyla derliyor. <code>intarray.h</code> içindeki bir yapıya alan eklendikten sonra <code>make</code>, <code>'app' is up to date.</code> yanıtını veriyor. Eksik olan nedir?",
         options=['Her derlemeden önce eski nesne dosyalarını silen bir <code>clean</code> hedefi.',
                  'Başlıklar için <code>-MMD -MP</code> bayrakları ve bir <code>-include $(DEPS)</code> satırı.',
                  'Her kaynak dosya paralel olarak yeniden derlensin diye <code>-j8</code> seçeneği.',
                  'Make, all adlı bir dosya aramasın diye bir <code>.PHONY: all</code> satırı.'],
         ok=1,
         why="B: üretilmiş bağımlılık dosyaları olmadan Make yalnızca <code>main.o</code>'nun <code>main.c</code>'ye bağlı olduğunu bilir. <code>-MMD -MP</code>, derleyicinin dâhil edilen her başlığı listeleyen bir <code>.d</code> dosyası yazmasını sağlar; <code>-include $(DEPS)</code> de bunları kural olarak ekler. Bunlar yoksa yapının eski ve yeni düzeniyle derlenmiş nesneler birbirine bağlanır; sonuç bir derleme hatası değil, bellek bozulmasıdır. <code>make clean</code> sorunu yalnızca bir sonraki düzenlemeye kadar gizler."),
    dict(kind='output', title='Hangi Yapılandırma Derlendi?',
         q="Makefile'da <code>-DDEBUG</code> ekleyen bir <code>debug</code> hedefi ve <code>-DNDEBUG</code> ekleyen bir <code>release</code> hedefi var. Bu dosya düz <code>make</code> ile derleniyor; yani iki makro da tanımlı değil ve <code>LEVEL</code> komut satırında verilmiyor. Program ne yazdırır?",
         code=CODE_BUILD,
         answer="<pre>assertions on\nlevel 1</pre><p><code>DEBUG</code> tanımlı olmadığı için ilk <code>puts</code> önişlemci tarafından çıkarılır. <code>NDEBUG</code> da tanımlı değildir; bu yüzden <code>#ifndef</code> dalı kalır. <code>assert</code>'ün varsayılan derlemede etkin kalmasının nedeni de budur. <code>LEVEL</code> yedek değeri olan 1'i alır; komut satırındaki bir <code>-DLEVEL=3</code> bu değerin yerine geçerdi.</p>"),
    dict(kind='output', title='static Neyi Gizler',
         q='Bu program ne yazdırır? (Yorumlar, <code>nm</code> komutunun bu adları nasıl listeleyeceğini söylüyor.)',
         code=CODE_STATIC,
         answer="<pre>100 101 102\ncalls = 3</pre><p><code>static</code> yerel değişken <code>id</code> yalnızca bir kez ilk değerini alır ve çağrılar arasında değerini korur; bu yüzden üç çağrı 100, 101 ve 102 döndürür, <code>calls</code> da çağrıları sayar. <code>calls</code> ve <code>next_id</code> iç bağlantılıdır: <code>nm</code> onları küçük harflerle gösterir ve başka bir çeviri birimi onları <code>extern</code> olarak bildirse bile bunlara bağlanamaz.</p>"),
    dict(kind='classic', title='Otomatik Değişkenleri Açmak',
         q="Bu Makefile'da <code>OBJS</code> değeri <code>main.o intarray.o</code>, <code>TARGET</code> değeri <code>app</code>'tir. Make'in önce <code>intarray.o</code>'yu, sonra <code>app</code>'i derlemek için çalıştırdığı iki komutu, bütün değişkenler açılmış olarak yazın.",
         code=r'''CC     := gcc
CFLAGS := -std=c17 -Wall -Wextra -g

$(TARGET): $(OBJS)
	$(CC) $^ -o $@

%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@''',
         answer="<pre>gcc -std=c17 -Wall -Wextra -g -c intarray.c -o intarray.o\ngcc main.o intarray.o -o app</pre><p><code>$@</code> hedeftir, <code>$&lt;</code> ilk önkoşuldur, <code>$^</code> ise bütün önkoşulların listesidir. Kalıp kuralında <code>%</code>, <code>intarray</code> ile eşleşir; bu yüzden hedef <code>intarray.o</code>, ilk önkoşul da <code>intarray.c</code> olur. Bağlama kuralında her nesne dosyası bir önkoşuldur; bu yüzden <code>$^</code> ikisine birden açılır.</p>"),
    dict(kind='classic', title='Statik mi, Paylaşımlı mı?',
         q='Bir ekip bir komut satırı aracı dağıtıyor; ayrıca aynı sunucudaki kırk programın kullandığı bir kütüphanesi var. Her biri için kütüphaneyi statik olarak mı, paylaşımlı kütüphane olarak mı bağlarsınız? Nedenlerini verin.',
         answer="<p><b>Araç:</b> statik. Çalıştırılabilir dosya o zaman kendi kendine yeten tek bir dosyadır; başka bir makineye kopyalamak kolaydır ve çalışma zamanında hiçbir şeyin bulunması gerekmez. Tek bir program için daha büyük boyutun önemi yoktur.</p><p><b>Kırk programın kullandığı kütüphane:</b> paylaşımlı. Kodunun tek kopyası bütün süreçlere eşlenir, programlar küçülür ve bir hata düzeltmesi her programı yeniden bağlamadan, tek bir <code>.so</code> dosyasını değiştirerek kırk programa birden ulaşır. Bedeli, programlar başlarken kütüphanenin bulunabilir olması gerekmesi ve dinamik bağlamanın başlangıçta biraz zaman almasıdır.</p>"),
    dict(kind='classic', title='Paylaşımlı Kütüphanede İki Hata',
         q='Bir öğrenci paylaşımlı bir kütüphane derliyor ve sırayla iki hatayla karşılaşıyor. Önce <code>libintarray.so</code>\'nun bağlanması bir yer değiştirme (relocation) hatasıyla düşüyor. Bunu düzelttikten sonra <code>./app</code>, <code>cannot open shared object file</code> hatası veriyor. İki hatayı açıklayın ve düzeltmelerini verin.',
         answer="<p>Yer değiştirme hatası, <code>intarray.c</code>'nin <code>-fPIC</code> olmadan derlendiğini gösterir. Paylaşımlı bir kütüphane her süreçte farklı bir adrese yüklenebilir; bu yüzden kodunda mutlak adres bulunmamalıdır. Konumdan bağımsız kod her şeye program sayacına göreli olarak ya da bir tablo üzerinden ulaşır. Düzeltme: <code>gcc -fPIC -c intarray.c</code>, ardından <code>gcc -shared intarray.o -o libintarray.so</code>.</p><p>İkinci hata bağlayıcıdan değil, çalışma zamanında yükleyiciden gelir: yükleyici yalnızca standart dizinlere bakar, kütüphanenin derlendiği dizine bakmaz. Geliştirme sırasında <code>LD_LIBRARY_PATH=. ./app</code> geçerli dizini aramaya ekler; gerçek kullanımda kütüphane kurulur ya da çalıştırılabilir dosyaya bir arama yolu gömülür (45. hafta).</p>"),
    dict(kind='classic', title='Uyarıları Ölümcül Yapmak',
         q='Bir proje neden sonunda <code>-Werror</code> ile derlenmelidir ve bu bayrağın yeri neden her geliştiricinin günlük derlemesi değil de sürekli tümleştirme (CI) derlemesidir?',
         answer="<p>Kimsenin düzeltmediği bir uyarı gürültüye dönüşür, gürültü de bir sonraki gerçek uyarıyı gizler. Herhangi bir uyarıda derlemeyi başarısız saymak, uyarı sayısını güvenilir biçimde sıfırda tutan tek düzenektir.</p><p>Ne var ki geliştirme sırasında yarım kalmış bir değişiklikte bir süre kullanılmayan bir değişken ya da parametre bulunabilir. Günlük derleme <code>-Werror</code> kullansaydı böyle yarım işler çalıştırılamazdı bile. <code>-Werror</code>'u CI yapılandırmasına koymak (35. hafta), birleştirilen her değişikliğin uyarısız olmasını sağlar; geliştiriciler de hızlı ve hoşgörülü bir yerel derlemeyle çalışmayı sürdürür.</p>"),
]
