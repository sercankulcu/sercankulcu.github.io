# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=1, title='Bu Hatayı Hangi Araç Bildirir',
         q='Bir derleme <code>undefined reference to `printff`</code> ile bitiyor. İletide satır ve sütun yok, kaynağın altında da işaret yok. Bu iletiyi araç zincirinin hangi aşaması üretmiştir?',
         options=['Önişlemci, çünkü başlık dosyasını araya yapıştıramadı',
                  'Derleyicinin kendisi, çünkü bilinmeyen bir adı çözümledi',
                  'Bağlayıcı, çünkü çağrılan fonksiyonun tanımı bulunamadı',
                  'Birleştirici (assembler), çünkü komutu kodlayamadı'],
         ok=2,
         why='C: "undefined reference" bağlayıcının kullandığı dildir. Çağrı, dosya derlenirken kabul edildi; fonksiyonun gövdesinin hiçbir yerde olmadığı ancak bağlayıcı bütün nesne dosyalarını ve kütüphaneleri taradığında anlaşıldı. Derleyici hataları ise buna karşılık dosya, satır ve sütun taşır.'),

    dict(kind='mc', title='Önceden Derlenen Dil',
         q='Bir Python betiğiyle karşılaştırıldığında, bir C programının işlemciye nasıl ulaştığını hangi ifade doğru anlatır?',
         options=['C bir kez makine koduna çevrilir; çalıştırılabilir dosya çevirici olmadan çalışır',
                  'C, Python gibi, program her başladığında satır satır yeniden çevrilir',
                  'C kaynağını işlemci doğrudan okur; bu yüzden bir çeviri adımı gerekmez',
                  'C önce Python bayt koduna çevrilir, sonra Python yorumlayıcısında çalışır'],
         ok=0,
         why='A: derleyici bütün programı önceden, belirli bir işlemci ailesinin makine koduna çevirir ve tek başına çalışan bir çalıştırılabilir dosya yazar. Python\'ın olağan çalıştırılma biçimi olan yorumlayıcı ise çeviriyi program çalışırken, her seferinde yapar. İşlemci yalnızca makine kodunu anlar, kaynak metni hiçbir zaman okumaz.'),

    dict(kind='mc', title='Program Nereye Gitti',
         q='Boş bir dizinde <code>gcc hello.c</code> ve ardından <code>./hello</code> çalıştırıyorsunuz. Kabuk <code>No such file or directory</code> yanıtını veriyor. Neden?',
         options=['Derleme sessizce başarısız oldu, çünkü uyarı seçenekleri verilmedi',
                  '<code>-o hello</code> verilmediği için dosya <code>a.out</code> adıyla yazıldı',
                  'Çalıştırılabilir dosya bu dizine değil, derleyicinin yanına yazıldı',
                  'Program kaynak uzantısıyla, <code>./hello.c</code> olarak çalıştırılmalıdır'],
         ok=1,
         why='B: çıktı adı verilmediğinde derleyici, ilk Unix\'ten kalma <code>a.out</code> adlı dosyayı yazar; <code>./a.out</code> çalışırdı. Çıktıya <code>-o hello</code> ile açıkça ad verin. Başarısız bir derleme hata iletisi yazar, sessizce başarısız olmaz.'),

    dict(kind='mc', title='Uyarı Hata Değildir',
         q='<code>main</code>\'e <code>int x = 5;</code> ekliyor ve <code>x</code>\'i hiç kullanmıyorsunuz. <code>-Wall -Wextra</code> ile derleyici <code>warning: unused variable \'x\'</code> yazıyor. Derlemenin durumu nedir?',
         options=['Çalıştırılabilir dosya üretilmedi, çünkü her ileti derlemeyi durdurur',
                  'Dosya üretildi; derleyici koddan kuşkulanıyor ama onu kabul ediyor',
                  'Dosya üretildi, ama program o satıra geldiğinde çökecek',
                  'Ölü kod içerdiği için bağlayıcı <code>main</code>\'i programdan çıkaracak'],
         ok=1,
         why='B: uyarı, kodun geçerli C olduğu ve bir programın üretildiği, ama derleyicinin bunun büyük olasılıkla istenen şey olmadığını düşündüğü anlamına gelir. Hata ise hiçbir programın üretilmediğini gösterir. Kullanılmayan bir değişken yüzünden program çökmez; yine de her uyarıyı göründüğü gün düzeltmek iyi bir alışkanlıktır.'),

    dict(kind='output', title='Üç Çağrıdan Tek Satır',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("Hello, ");
    printf("world");
    printf("\n");
    printf("one\ntwo\n");
    printf("A\\n is %s\n", "one character");
    return 0;
}''',
         answer='<pre>Hello, world\none\ntwo\nA\\n is one character</pre><p><code>printf</code> kendisine verileni olduğu gibi yazar ve kendiliğinden satır sonu eklemez; bu yüzden ilk üç çağrı tek bir satır oluşturur. Bir dizgi sabitinin içinde <code>\\n</code> tek bir satır sonu karakteridir; <code>"one\\ntwo\\n"</code> bu nedenle iki satır yazar. <code>\\\\</code> kaçış dizisi tek bir ters eğik çizgidir; son satırda ters eğik çizgiden sonra n harfi görünür.</p>'),

    dict(kind='output', title='Karakter Saymak',
         q='<code>printf</code>, yazdığı karakter sayısını döndürür. Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int n = printf("Hello, world\n");
    printf("%d\n", n);
    n = printf("abc");
    printf("\n%d\n", n);
    return 0;
}''',
         answer='<pre>Hello, world\n13\nabc\n3</pre><p>"Hello, world" 12 karakterdir; <code>\\n</code> tek bir satır sonu karakteri olarak bir tane daha ekler, bu yüzden ilk çağrı 13 döndürür. İkinci çağrı satır sonu olmadan üç karakter yazar; sonraki <code>printf</code> önce o satırı bitirir, sonra 3 yazar.</p>'),

    dict(kind='output', title='return main\'i Bitirir',
         q='Bu program ne yazdırır? (<code>-Wall -Wextra</code> ile uyarısız derlenir.)',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("start\n");
    printf("working\n");
    return 0;
    printf("finished\n");
}''',
         answer='<pre>start\nworking</pre><p><code>return 0;</code> <code>main</code>\'i hemen bitirir ve işletim sistemine başarı anlamına gelen 0 değerini verir. Son <code>printf</code>\'e hiç ulaşılmaz. Deyimler <code>main</code>\'in başından başlayarak sırayla çalışır; <code>return</code>\'den sonraki hiçbir şey yürütülmez.</p>'),

    dict(kind='classic', title='Yanlış Satırdaki Hata',
         q='Bu program derlenmiyor ve GCC 6. satır için <code>error: expected \';\' before \'return\'</code> bildiriyor. Asıl yanlışı bulun, derleyicinin neden 6. satırı gösterdiğini açıklayın ve bu tür iletileri okumanın genel kuralını söyleyin.',
         code=r'''#include <stdio.h>

int main(void)
{
    printf("Hello, world\n")
    return 0;
}''',
         answer='<p>5. satırın sonunda, <code>printf</code> çağrısından sonra noktalı virgül eksiktir. Derleyici çağrıyı okudu, noktalı virgül bulamadı ve okumayı sürdürdü; ancak 6. satırdaki <code>return</code>\'e geldiğinde bir şeylerin yanlış olduğundan emin olabildi. İleti, derleyicinin metni artık anlamlandıramadığı yeri gösterir; bu yer çoğu zaman asıl yanlışın bir belirteç ilerisidir.</p><p>Kurallar: önce dosya, satır ve sütunu, sonra ardından gelen sözcüğü (<code>error</code>, <code>warning</code> ya da <code>note</code>) okuyun; işaret imine, sonra bir üst satıra bakın; yalnızca ilk hatayı düzeltip yeniden derleyin, çünkü sonraki iletiler çoğu zaman ilk hatadan kaynaklanır.</p>'),

    dict(kind='classic', title='sqrt Bildirilmiş Ama Bulunamıyor',
         q='Bir program <code>&lt;math.h&gt;</code>\'i ekliyor ve <code>sqrt</code>\'i çağırıyor. Derleniyor, ama derleme <code>undefined reference to `sqrt\'</code> ile bitiyor. Başlık dosyasının ne yaptığını, neyin eksik olduğunu ve nasıl düzeltileceğini açıklayın.',
         answer='<p>Başlık dosyası yalnızca <code>sqrt</code>\'in bildirimini içerir: adını, dönüş türünü ve parametre türlerini. Derleme aşaması için bu yeterliydi; derleyici çağrıyı denetledi ve nesne dosyasında çözülmemiş bir başvuru bıraktı. Fonksiyonun gövdesi matematik kütüphanesindedir ve bağlayıcı yalnızca kendisine söylenen kütüphanelerde arama yapar. "undefined reference" (tanımsız başvuru), bağlayıcının hiçbir tanım bulamadığını bildirmesidir.</p><p>Çözüm, bağlama sırasında kütüphaneyi belirtmektir: <code>gcc -Wall -Wextra -o prog prog.c -lm</code>. Bildirim (başlık dosyasında) ile tanım (bir kütüphanede ya da başka bir nesne dosyasında) arasındaki ayrıma 28. haftada dönülür.</p>'),

    dict(kind='classic', title='Etkisi Olmayan Değişiklik',
         q='<code>hello.c</code>\'deki bir hatayı düzeltiyor, <code>./hello</code>\'yu çalıştırıyorsunuz ve eski yanlış çıktı yine görünüyor. İki olası neden ve bunu önleyen alışkanlığı söyleyin. Ardından, çalışan bir programın ne olduğundan yola çıkarak, kaynağı düzenlemenin yeniden derleme olmadan programı neden değiştiremeyeceğini açıklayın.',
         answer='<p>Olası nedenler: kaydettikten sonra yeniden derlemediniz; başka bir dosyayı (örneğin <code>hello2.c</code>) derlediniz ya da çalıştırılabilir dosyayı <code>a.out</code> gibi başka bir adla yazdınız; ya da başka bir dizindeki programı çalıştırıyorsunuz. Önleyen alışkanlık, açık bir komutla derleyip hemen çalıştırmaktır: <code>gcc -Wall -Wextra -g -o hello hello.c &amp;&amp; ./hello</code>. Böylece çalışan program tam olarak az önce derlenen programdır.</p><p>Kaynak dosya, depolamadaki bir metinden ibarettir. Çalışan şey çalıştırılabilir dosyadır: derleyicinin derleme anında kaynaktan ürettiği makine kodu. İşletim sistemi bu dosyayı belleğe kopyalar ve işlemciyi ilk komutuna yöneltir. Derleyici yeniden çalışana kadar çalıştırılabilir dosya, kaynakta artık ne yazarsa yazsın, eski komutları içerir.</p>'),
]
