# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=3, title='main\'den Başarısızlık Bildirmek',
         q='Bir program girdi dosyasını açamıyor ve <code>stderr</code>\'e bir ileti yazıyor. <code>./prog &amp;&amp; next_step</code> çalıştıran bir kabuk betiğinin doğru davranması için <code>main</code> ne yapmalı?',
         options=['0 döndürmeli, çünkü ileti kullanıcıya neyin ters gittiğini zaten söyledi',
                  '<code>EXIT_FAILURE</code> döndürmeli; kabuğun sınayabileceği sıfırdan farklı bir durum',
                  '<code>EXIT_SUCCESS</code> döndürmeli, çünkü program kendi başına sonuna kadar çalıştı',
                  '<code>void main(void)</code> bildirmeli, böylece hiçbir durum bildirilmez'],
         ok=1,
         why='B: <code>main</code>\'den dönen değer çıkış durumudur; <code>&amp;&amp;</code>, <code>||</code> ve <code>$?</code> buna göre dallanır. Sıfır başarı, diğer her değer başarısızlık demektir. Hep 0 döndüren bir program çevresindeki bütün betikleri bozar. <code>void main()</code> standart C değildir.'),

    dict(kind='mc', title='Fazladan Noktalı Virgül',
         q='<code>x</code> -3 iken bu kod parçası ne yazdırır?',
         code=r'''if (x > 0);
{
    puts("positive");
}
puts("done");''',
         options=['Yalnızca "done"; koşul yanlış olduğu için blok atlanır',
                  'Önce "positive", sonra "done"; <code>if</code> boş bir deyimi denetler',
                  'Hiçbir şey; derleyici koşuldan sonraki noktalı virgülü reddeder',
                  'Yalnızca "positive"; ikinci <code>puts</code> <code>if</code>\'e aittir'],
         ok=1,
         why='B: koşuldan sonraki noktalı virgül boş bir deyimdir ve <code>if</code>\'in denetlediği tek şey bu boş deyimdir. Ardından gelen küme parantezleri her zaman çalışan sıradan bir blok oluşturur. Kod geçerlidir; en fazla <code>-Wempty-body</code> gibi bir uyarı durumu gösterir.'),

    dict(kind='mc', title='Açılı Ayraç mı, Tırnak mı',
         q='<code>#include &lt;stdio.h&gt;</code> ile <code>#include "grid.h"</code> arasındaki fark nedir?',
         options=['Açılı ayraç sistem dizinlerinde arar; tırnak önce kaynak dosyanın yanına bakar',
                  'Açılı ayraç bütün kütüphaneyi ekler; tırnak yalnızca bildirimleri ekler',
                  'Açılı ayraç C sözdizimidir; tırnak, başka derleyicilerin reddettiği bir GNU eklentisidir',
                  'Açılı ayraç dosyayı bir kez ekler; tırnak her kullanımda yeniden ekler'],
         ok=0,
         why='A: iki biçim de bir başlık dosyasının metnini o noktaya yapıştırır. Fark, önişlemcinin nereye baktığıdır: <code>&lt;...&gt;</code> sistem başlık dizinlerinde arar, <code>"..."</code> ise önce kaynak dosyanın bulunduğu dizine, sonra sistem dizinlerine bakar. Hangi biçim kullanılırsa kullanılsın, başlık dosyaları kütüphane gövdelerini değil bildirimleri içerir.'),

    dict(kind='mc', title='Yararlı Yorum',
         q='Kodun bir sonraki okuyucusu için en yararlı yorum hangisidir?',
         options=['<code>count = count + 1; /* add one to count */</code>',
                  '<code>count = count + 1; /* increment the variable */</code>',
                  '<code>count = count + 1; /* first byte is lost, so retry */</code>',
                  '<code>count = count + 1; /* count is an int variable */</code>'],
         ok=2,
         why='C: yorum nedenini söylemelidir, çünkü kod ne yaptığını zaten söyler. Diğer üçü yalnızca deyimi yineler; bu bakım yükünü ikiye katlar ve kod değiştiğinde yorum onunla çelişmeye başlar. Üçüncüsü ise koddan görülemeyen bir gerekçeyi kayda geçirir.'),

    dict(kind='output', title='Dönüşüm Belirteçleri',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int count = 42;
    double ratio = 0.5;
    char grade = 'A';
    printf("count = %d\n", count);
    printf("ratio = %f\n", ratio);
    printf("grade = %c\n", grade);
    printf("%d items at %f each\n", 3, 1.25);
    printf("100%% done, say \"%s\"\n", "hi");
    return 0;
}''',
         answer='<pre>count = 42\nratio = 0.500000\ngrade = A\n3 items at 1.250000 each\n100% done, say "hi"</pre><p>Her <code>%</code> dönüşümü sıradaki argümanı alır. <code>%f</code> varsayılan olarak ondalık noktadan sonra altı basamak yazar. <code>%c</code> karakterin kodunu değil kendisini yazar. <code>%%</code> tek bir yüzde işareti yazar; <code>\\"</code> ise dizginin içine bir çift tırnak koyar.</p>'),

    dict(kind='output', title='Blok Bir Kapsam Oluşturur',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int value = 1;
    {
        int value = 2;
        printf("inner %d\n", value);
    }
    printf("outer %d\n", value);
    {
        int extra = value + 10;
        printf("extra %d\n", extra);
    }
    return 0;
}''',
         answer='<pre>inner 2\nouter 1\nextra 11</pre><p>Bir blok yeni bir kapsam oluşturur. İçteki <code>value</code> ayrı bir değişkendir ve dıştakini yalnızca kendi küme parantezleri içinde gizler; blok bittiğinde artık yoktur ve değeri hâlâ 1 olan dıştaki <code>value</code> yeniden görünür. <code>extra</code> da yalnızca ikinci bloğun içinde vardır. Bir adı bu biçimde yeniden kullanmak geçerlidir, ama kodu okumayı zorlaştırır.</p>'),

    dict(kind='output', title='Okunmaz Program',
         q='Bu, haftanın çözümlü örneğinin "önceki" sürümüdür ve uyarısız derlenir. Ne yazdırır?',
         code=r'''#include <stdio.h>
int main(void){int a=5,b=3,c;c=a*b;printf("%d\n",c);
int d=0;for(int i=1;i<=c;i++){d+=i;}printf("%d\n",d);return 0;}''',
         answer='<pre>15\n120</pre><p><code>c</code>, 5 * 3 = 15\'tir; 5\'e 3\'lük bir ızgaradaki hücre sayısıdır. Döngü 1 + 2 + ... + 15 toplamını hesaplar: 15 * 16 / 2 = 120. Derleyici bu yerleşimi sorunsuz kabul eder, ama okuyucu iki sayının ne anlama geldiğini kendisi çıkarmak zorunda kalır; yeniden yazılmış sürüm bunlara <code>cell_count</code> ve <code>running_total</code> adlarını verir ve çıktısını etiketler.</p>'),

    dict(kind='classic', title='main\'deki Üç Kusur',
         q='Aşağıdaki program bazı derleyicilerde derlenir ve adı yazdırır. Üç yanlışını bulun ve düzeltilmiş kodu verin.',
         code=r'''#include <stdio.h>

void main(void)
{
    FILE *in = fopen("names.txt", "r");
    if (in == NULL) {
        printf("cannot open names.txt\n");
        return;
    }
    char name[] = "Ada";
    printf(name);
}''',
         answer='<p>1. <code>void main</code> standart C değildir. Taşınabilir biçimler <code>int main(void)</code> ve <code>int main(int argc, char *argv[])</code>\'dir.</p><p>2. Başarısızlık durumunda program bir başarısızlık durumu bildirmez; onu çalıştıran betik başarı görür. Bu yol iletiyi <code>stderr</code>\'e yazmalı ve <code>return EXIT_FAILURE;</code> ile dönmeli, olağan yol da <code>EXIT_SUCCESS</code> döndürmelidir (ikisi de <code>&lt;stdlib.h&gt;</code>\'dedir).</p><p>3. <code>printf(name)</code> veriyi biçim dizgisi olarak kullanır. Metin bir gün <code>%</code> içerirse <code>printf</code> hiç verilmemiş argümanları okur. <code>printf("%s\\n", name)</code> yazılmalıdır.</p><pre>int main(void)\n{\n    FILE *in = fopen("names.txt", "r");\n    if (in == NULL) {\n        fprintf(stderr, "cannot open names.txt\\n");\n        return EXIT_FAILURE;\n    }\n    char name[] = "Ada";\n    printf("%s\\n", name);\n    fclose(in);\n    return EXIT_SUCCESS;\n}</pre>'),

    dict(kind='classic', title='Depoya Ne Girer',
         q='Ders için bir Git deposu açıyorsunuz. <code>a.out</code> ve <code>.o</code> dosyalarının neden işlenmemesi gerektiğini açıklayın, bir C projesi için kısa bir <code>.gitignore</code> yazın ve iyi ile kötü birer commit iletisi örneği verin.',
         answer='<p>Derleme ürünleri türetilmiş veridir: derleme onları kaynaktan her zaman yeniden üretebilir. Bunları depoya eklemek depoyu büyütür, her yeniden derlemeyi bir değişiklik gibi gösterir ve birleştirilemeyen ikili dosyalarda çakışmalara yol açar. Çıktılar değil, girdiler izlenmelidir.</p><pre>*.o\n*.a\n*.so\n*.exe\na.out\n/build/\n.vscode/</pre><p>Bu dosya ilk commit\'ten önce oluşturulmalıdır. İyi bir commit iletisi tek bir değişikliği emir kipinde anlatır, örneğin <code>Fix off-by-one in row count</code>. <code>updated main.c</code> kötü bir iletidir: bir dosyayı adlandırır ama neyin neden değiştiğini söylemez. Her biri tek bir fikir içeren küçük commit\'ler geçmişi okunur kılar ve kötü bir değişikliği bulmayı kolaylaştırır.</p>'),

    dict(kind='classic', title='Biçimlendirme Neden Gerekli',
         q='Derleyici boşlukları yok sayar; bu yüzden tek satırlık <code>int main(void){printf("ready\\n");return 0;}</code> doğru bir programdır. Kodu yine de özenle biçimlendirmek ve adlandırmak için iki neden verin ve bir ekibin üslup tartışmasından nasıl kaçındığını söyleyin.',
         answer='<p>Birincisi, kodun okuyucusu derleyici değil insanlardır. Kod yazıldığından çok daha fazla okunur; çoğu zaman başka biri ya da aylar sonra siz okursunuz. <code>c</code> yerine <code>cell_count</code> gibi bir ad, değerin ne anlama geldiğini söyler. İkincisi, sıkışık biçim hataları gizler: yanlış yerdeki bir küme parantezi ya da fazladan bir noktalı virgül uzun bir satırda gözden kaçar, girintili kodda ise hemen görünür.</p><p>Bir ekip üslubu bir kez, bir araçla belirler. Projenin kökündeki bir <code>.clang-format</code> dosyası ve her dosyada çalıştırılan <code>clang-format -i</code> bütün kodu aynı biçime getirir; kimse küme parantezlerinin yeri üzerine zaman harcamaz. Yerleşimi araç halleder; adları seçmek, her satıra bir deyim yazmak ve nedenini açıklayan yorumlar yazmak yine insanlara kalır.</p>'),
]
