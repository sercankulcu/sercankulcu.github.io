QUESTIONS = [
    dict(kind='mc', week=8, title='Hatalı Girdide scanf\'i Yeniden Denemek',
         q='Kullanıcı <code>abc</code> yazıp Enter\'a basıyor. Bu döngü ne yapar?',
         code=r'''int n;
while (scanf("%d", &n) != 1) {
    puts("again");
}''',
         options=['"again" yazar, sonra yeni bir girdi satırını bekler',
                  '"again" yazıp durur, çünkü <code>abc</code> girdi tamponunda kalır',
                  'Harfleri atlar, 1 döndürür ve <code>n</code>\'yi çöp değerle bırakır',
                  'Hiçbir şey yazmaz, çünkü <code>scanf</code> bir sayı gelene dek bekler'],
         ok=1,
         why='B: <code>%d</code>, sayının parçası olamayacak ilk karakterde durur ve onu okunmamış bırakır. <code>scanf</code> 0 döndürür, döngü yeniden dener, aynı <code>abc</code>\'ye rastlar ve tam hızla yine başarısız olur. Çözüm, yeniden denemeden önce satırın kalanını atmaktır (örneğin bir <code>getchar</code> döngüsüyle).'),

    dict(kind='output', week=8, title='printf Genişliği ve Duyarlığı',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("[%5d][%-5d][%05d][%+d]\n", 42, 42, 42, 42);
    printf("[%8.3f][%.2f][%.3s][%*d]\n", 3.14159, 3.14159, "abcdef", 6, 42);
    printf("%x %X %o %c %%\n", 255, 255, 8, 65);
    return 0;
}''',
         answer='<pre>[   42][42   ][00042][+42]\n[   3.142][3.14][abc][    42]\nff FF 10 A %</pre><p>Genişlik, alanı en az o boyuta tamamlar; <code>-</code> sola yaslar, <code>0</code> sıfırla doldurur, <code>+</code> işareti zorla yazar. <code>%f</code> üzerindeki duyarlık noktadan sonraki basamak sayısıdır (değer yuvarlanır), <code>%s</code> üzerinde ise en çok kaç karakter yazılacağıdır. <code>%*d</code> genişliği argüman listesinden alır (6). 255 onaltılıda ff, 8 sekizlide 10, 65 ise \'A\' karakteridir; <code>%%</code> tek bir yüzde işareti yazar.</p>'),

    dict(kind='mc', title='Atlanmış Gibi Görünen İstem',
         q='Kullanıcı <code>42</code> yazıp bir kez Enter\'a basıyor. <code>initial</code> içine ne girer?',
         code=r'''int age;
char initial;
scanf("%d", &age);
scanf("%c", &initial);''',
         options=['Kullanıcının yazacağı bir sonraki satırın ilk karakteri',
                  'İlk çağrının tamponda bıraktığı yeni satır karakteri',
                  '4 rakamı, çünkü <code>%c</code> satırı baştan yeniden okur',
                  'Hiçbir şey; çağrı 0 döndürür, <code>initial</code> boş kalır'],
         ok=1,
         why='B: <code>%d</code> yeni satır karakterinde durur ve onu girdi tamponunda bırakır. <code>%d</code>, <code>%f</code> ve <code>%s</code> baştaki boşlukları atlar, <code>%c</code> ise atlamaz; bu yüzden ikinci çağrı artakalan <code>\'\\n\'</code> karakterini hemen alır ve program hiç beklemez. Başında boşluk olan <code>" %c"</code> biçimi önce boşlukları atlar.'),

    dict(kind='mc', title='getchar Sonucunu char\'da Saklamak',
         q='Bu kopyalama döngüsünde yanlış olan nedir?',
         code=r'''char c;
while ((c = getchar()) != EOF) {
    putchar(c);
}''',
         options=['<code>c</code> her baytı EOF\'tan ayırt edemez, bitiş sınaması şaşabilir',
                  '<code>putchar</code> bir <code>int</code> ister, bu çağrı derlenmez',
                  'Fazladan ayraçlar karşılaştırmayı atamadan önce yaptırır',
                  'Yanlış bir şey yok; karakter okumak için doğru tür <code>char</code>\'dır'],
         ok=0,
         why='A: <code>getchar</code> bir <code>int</code> döndürür: olası her bayt değerini ve ayrıca negatif bir EOF değerini. Bir <code>char</code> bunların hepsini ayrı ayrı gösteremez. Düz <code>char</code>\'ın işaretsiz olduğu yerde EOF pozitif bir değere dönüşür ve döngü hiç bitmez; işaretli olduğu yerde 255 baytı EOF gibi görünür. Ayraçlar zararlı değil, gereklidir; <code>putchar</code> da yükseltilen <code>char</code> değerini kabul eder.'),

    dict(kind='mc', title='Boş Girdide scanf\'in Döndürdüğü',
         q='Bir program <code>scanf("%d", &amp;n)</code> çağırıyor ve <code>printf "" | ./prog</code> ile çalıştırılıyor; yani standart girdi boş. <code>scanf</code> ne döndürür?',
         options=['0, çünkü boş girdiden hiçbir öge dönüştürülemedi',
                  'EOF, negatif bir değer: girdi dönüşümden önce bitti',
                  '1, ve <code>n</code> sessizce varsayılan değer 0 olur',
                  'Dönmez; bir sayı gelene kadar beklemeyi sürdürür'],
         ok=1,
         why='B: <code>scanf</code> atadığı öge sayısını, girdi daha önce biterse EOF döndürür. Boş ya da tükenmiş yönlendirilmiş girdi 0 değil EOF verir. Yalnızca 0\'ı ele alan (ya da sonuç 1 olmadıkça dönen) bir yeniden deneme döngüsü girdi sonunda sonsuza kadar döner. Bu yüzden EOF ayrı bir durum olarak ele alınmalı ve her girdi programı boş girdiyle de sınanmalıdır.'),

    dict(kind='output', title='sscanf ile scanf\'in Dönüş Değeri',
         q='<code>sscanf</code>, <code>scanf</code> gibi çalışır ama bir dizgiden okur; böylece bu programın klavyeye ihtiyacı yoktur. Ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int a = 0, b = 0;
    int n1 = sscanf("42 17", "%d %d", &a, &b);
    printf("%d %d %d\n", n1, a, b);
    a = b = 0;
    int n2 = sscanf("42abc", "%d %d", &a, &b);
    printf("%d %d %d\n", n2, a, b);
    a = 0;
    int n3 = sscanf("abc", "%d", &a);
    printf("%d %d\n", n3, a);
    int n4 = sscanf("", "%d", &a);
    printf("%d\n", n4 == EOF);
    char c = 'x';
    int n5 = sscanf("7\nz", "%d%c", &a, &c);
    printf("%d %d %d\n", n5, a, c == '\n');
    return 0;
}''',
         answer='<pre>2 42 17\n1 42 0\n0 0\n1\n2 7 1</pre><p>Dönüş değeri gerçekten atanan ögeleri sayar. <code>"42abc"</code> ile ilk <code>%d</code> 42\'yi okur ve <code>a</code> harfinde durur; ikinci <code>%d</code>, <code>abc</code>\'yi dönüştüremez, bu yüzden sonuç 1\'dir ve <code>b</code> eski değerini korur. <code>"abc"</code> ile hiçbir şey dönüştürülmez: sonuç 0\'dır ve <code>a</code>\'ya dokunulmaz. Boş girdi herhangi bir dönüşümden önce biter, bu yüzden sonuç 0 değil EOF\'tur. Son olarak <code>%c</code> boşlukları atlamaz ve 7\'den sonra gelen yeni satır karakterini alır.</p>'),

    dict(kind='output', title='Başka Dönüşüm Belirtimleri',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("[%-6s|%6s]\n", "ab", "cd");
    printf("[%g][%g][%.3g]\n", 2.50, 100.0, 3.14159);
    printf("[%#x][%#o][%c]\n", 255, 8, 'A' + 2);
    float f = 1.5f;
    printf("[%f][%.1f][%6.2f]\n", f, f, -f);
    unsigned u = 4000000000u;
    printf("[%u][%zu]\n", u, sizeof(char));
    return 0;
}''',
         answer='<pre>[ab    |    cd]\n[2.5][100][3.14]\n[0xff][010][C]\n[1.500000][1.5][ -1.50]\n[4000000000][1]</pre><p><code>%-6s</code> altı sütunda sola, <code>%6s</code> sağa yaslar. <code>%g</code> sondaki sıfırları atar; <code>%.3g</code> içindeki duyarlık ondalık basamak sayısı değil, anlamlı basamak sayısıdır. <code>#</code> bayrağı <code>0x</code> ya da baştaki <code>0</code> önekini ekler. <code>\'A\' + 2</code> 67\'dir ve <code>%c</code> bunu C olarak yazar. <code>float</code> argüman <code>double</code>\'a yükseltilir, bu yüzden <code>%f</code> ikisi için de doğrudur; yalın <code>%f</code> altı ondalık basamak yazar. <code>%6.2f</code> içindeki 6 genişliğine eksi işareti de dahildir. <code>%u</code> bir <code>unsigned</code>, <code>%zu</code> bir <code>size_t</code> yazar.</p>'),

    dict(kind='classic', title='printf Argümanlarını Neden Denetleyemez',
         q='<code>printf("%d\\n", 3.14);</code> (bir uyarıyla) derlenir ve anlamsız bir sayı yazar. <code>printf</code>\'in bu hatayı neden kendisinin bulamadığını, kimin bulabileceğini ve <code>%f</code>\'in neden hem <code>float</code> hem <code>double</code> için doğru olduğunu açıklayın.',
         answer='<p><code>printf</code> değişken argümanlı bir fonksiyondur. Çalışma anında biçim dizgisini ve ek argümanların bir listesini alır, ama bunlarla birlikte hiçbir tür bilgisi gelmez; elindeki tek tanım biçim dizgisidir. <code>%d</code> ona bir <code>int</code> almasını söyler; o da bir <code>int</code> argümanın duracağı yerden int boyutunda bir parça okur, oysa çağıran bir <code>double</code> geçirmiştir. Davranış tanımsızdır: burada yanlış bir sayı, <code>%s</code> ile bir tam sayı geçirildiğinde ise genellikle çökme, çünkü tam sayı bir adres sanılır.</p><p>Biçim dizgisi derleyicinin görebildiği bir dizgi sabitiyse derleyici denetleyebilir. Bu, <code>-Wall</code> ile açılan <code>-Wformat</code> uyarısıdır: "format \'%d\' expects argument of type \'int\', but argument 2 has type \'double\'". Bunu bir hata gibi ele alın. Biçim çalışma anında oluşturuluyorsa bu uyarı yardım edemez.</p><p><code>float</code> için bir uzunluk değiştirici yoktur, çünkü değişken argümanlı bir fonksiyona geçirilen <code>float</code> kendiliğinden <code>double</code>\'a yükseltilir. Değer <code>printf</code>\'e ulaştığında her zaman bir <code>double</code>\'dır; bu yüzden <code>%f</code> ikisi için de doğrudur.</p>'),

    dict(kind='classic', title='Takılmayan Bir Girdi Döngüsü',
         q='Kullanıcı sıfırdan büyük bir tam sayı girene kadar <code>scanf</code> ile okuyan, değeri <code>out</code> üzerinden yazıp <code>true</code> döndüren <code>bool read_positive(int *out)</code> fonksiyonunu yazın. Girdi biterse <code>false</code> döndürmeli ve hatalı girdide asla boşa dönmemelidir. Her <code>scanf</code> çağrısında ayırt edilmesi gereken üç sonucu adlandırın.',
         answer='<pre>static bool discard_line(void)\n{\n    int c;\n    while ((c = getchar()) != \'\\n\') {\n        if (c == EOF) {\n            return false;\n        }\n    }\n    return true;\n}\n\nbool read_positive(int *out)\n{\n    for (;;) {\n        printf("positive number: ");\n        fflush(stdout);\n        int value;\n        int got = scanf("%d", &amp;value);\n        if (got == EOF) {\n            return false;\n        }\n        if (!discard_line()) {\n            return false;\n        }\n        if (got == 0) {\n            fprintf(stderr, "not a number\\n");\n        } else if (value &lt;= 0) {\n            fprintf(stderr, "%d is not positive\\n", value);\n        } else {\n            *out = value;\n            return true;\n        }\n    }\n}</pre><p>Üç sonuç şunlardır: EOF (girdi bitti: vazgeç ve <code>false</code> döndür), 0 (metin bir sayı değildi: hâlâ tampondadır, yeniden sormadan önce atılmalıdır, yoksa döngü boşa döner) ve 1 (bir sayı okundu, ama aralık dışında olabilir). Her denemeden sonra satırın kalanını atmak sondaki yeni satır karakterini ve <code>42abc</code> gibi artakalan metni de temizler. <code>fflush(stdout)</code> istemin program beklemeye geçmeden görünmesini sağlar; iletiler <code>stderr</code>\'e gider, böylece çıktı yönlendirildiğinde kaybolmaz. <code>abc</code>, <code>-5</code>, <code>42abc</code> ve <code>printf "" | ./prog</code> ile sınayın.</p>'),

    dict(kind='classic', title='Genişliksiz %s ve Profesyonellerin Yolu',
         q='<code>char name[10]; scanf("%s", name);</code> kodunun sorunu nedir? En küçük düzeltmeyi verin ve gerçek programlarda <code>scanf</code> yerine çoğunlukla kullanılan girdi okuma yolunu açıklayın.',
         answer='<p><code>%s</code>, dizinin ne kadar büyük olduğunu bilmeden bir boşluk karakterine rastlayana kadar yazar. 50 karakterlik bir sözcük, 10 baytlık diziye 50 bayt ve bir sonlandırıcı yazar: bir tampon taşması. Bu, C11\'in dilden çıkardığı <code>gets</code> ile aynı kusur sınıfıdır. (Ayrıca <code>name</code> için <code>&amp;</code> gerekmez; dizi zaten bir adrese dönüşür.)</p><p>En küçük düzeltme, sonlandırıcıya yer bırakmak için dizi boyutundan bir eksik genişlik vermektir: <code>scanf("%9s", name)</code>. Daha uzun girdi bu kez sonraki çağrı için tamponda kalır ve yine ele alınmalıdır.</p><p>Gerçek programlar çoğunlukla bütün satırı <code>fgets(buf, sizeof buf, stdin)</code> ile okur, sonra <code>strtol</code> ya da <code>sscanf</code> ile yorumlar. Bu, girdiyi almayı girdiyi yorumlamaktan ayırır: <code>fgets</code> sınırlıdır, tamponda öngörülemeyen hiçbir şey kalmaz ve bir ayrıştırma hatası herhangi bir kurtarma döngüsü olmadan bildirilebilir. Hafta 23 bu sürümü kurar.</p>'),
]
