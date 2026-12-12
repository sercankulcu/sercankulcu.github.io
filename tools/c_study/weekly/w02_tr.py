# -*- coding: utf-8 -*-
QUESTIONS = [
    dict(kind='mc', week=2, title='gcc -c Ne Üretir',
         q='<code>gcc -c era.c -o era.o</code> komutunu çalıştırıyorsunuz. <code>era.o</code> neyi içerir?',
         options=['Başlıkları yapıştırılmış, yorumları silinmiş önişlenmiş C kaynağı',
                  'Dizgi verisi ve bir çağrı komutu içeren birleştirici (assembly) metni',
                  'Nesne dosyasında makine kodu; kütüphane fonksiyonları çözülmemiş simgelerdir',
                  'printf\'in kütüphaneye zaten bağlandığı bitmiş bir çalıştırılabilir dosya'],
         ok=2,
         why='C: <code>-c</code> birleştirici aşamasından sonra durur. Sonuç, gerçek makine komutları içeren bir nesne dosyasıdır; çağırdığı ama tanımlamadığı fonksiyonlar tanımsız simge olarak görünür (<code>nm</code> çıktısında <code>U</code>). Bunları son aşamada bağlayıcı çözer. <code>-E</code> birinci seçeneği, <code>-S</code> ikincisini verir.'),

    dict(kind='mc', title='Aynı Dosya, İki Standart',
         q='<code>era.c</code> döngü değişkenini <code>for</code>\'un içinde bildiriyor. Bir arkadaşınızın dizüstü bilgisayarında derleniyor, sizinkinde ise <code>\'for\' loop initial declarations are only allowed in C99 or C11 mode</code> ile başarısız oluyor. En iyi çözüm hangisidir?',
         options=['Yazdığınız her dosyada <code>i</code>\'nin bildirimini döngünün üstüne taşımak',
                  'İkinizin de <code>-std=c17</code> vermesi; böylece standart bilerek seçilir',
                  'Derleyiciyi yeniden kurmak; doğru bir derleyici her geçerli C\'yi kabul eder',
                  'Komut satırına <code>-w</code> eklemek; böylece ileti bastırılmış olur'],
         ok=1,
         why='B: iki makine arasında kod değişmedi; değişen, her derleyicinin varsayılan olarak kullandığı dil standardıdır. <code>for</code> içinde bildirim C99 özelliğidir ve sizin derleyiciniz C89 kipinde çalışıyordu. Standardı <code>-std=</code> ile belirtmek sorunu ortadan kaldırır. Kodu yeniden yazmak da işe yarar ama yalnızca belirtiyi giderir; <code>-w</code> ise hataları değil uyarıları gizler.'),

    dict(kind='mc', title='gcc -S Geride Ne Bırakır',
         q='Hangi komut asıl derleyiciden sonra durur ve insanın okuyabileceği assembly kodunu bir dosyada bırakır?',
         options=['<code>gcc -E hello.c -o hello.i</code>',
                  '<code>gcc -S hello.c -o hello.s</code>',
                  '<code>gcc -c hello.c -o hello.o</code>',
                  '<code>gcc hello.o -o hello</code>'],
         ok=1,
         why='B: <code>-S</code> önişlemciyi ve asıl derleyiciyi çalıştırır ve assembly metni yazar. <code>-E</code> daha erken durur ve önişlenmiş C verir. <code>-c</code> assembler\'ı da çalıştırır ve ikili bir nesne dosyası verir. Son komut yalnızca bağlayıcıyı çalıştırır ve çalıştırılabilir dosyayı üretir.'),

    dict(kind='mc', title='Hangi Standart Ekledi',
         q='<code>//</code> yorumlarını, blok içinde her yerde bildirimi ve <code>long long</code> türünü hangi dil standardı getirmiştir?',
         options=['C89, ilk ANSI standardı',
                  'C99, 1999 gözden geçirmesi',
                  'C11, 2011 gözden geçirmesi',
                  'C17, 2018 gözden geçirmesi'],
         ok=1,
         why='B: üçü de C99 özelliğidir. C89 fonksiyon prototiplerini, <code>void</code> ve <code>const</code>\'u getirdi; C11 iş parçacıklarını, atomik türleri ve <code>_Static_assert</code>\'u ekledi; C17 hiçbir yeni özellik eklemedi, yalnızca C11\'deki kusurları düzeltti. Eski araç zincirlerinin C89 kipinde birçok güncel kodu reddetmesinin nedeni budur.'),

    dict(kind='output', title='Hangi Standarttayım',
         q='Program <code>-std=c17</code> ile derleniyor. Ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
#if __STDC_VERSION__ >= 201710L
    puts("C17 or later");
#elif __STDC_VERSION__ >= 199901L
    puts("C99 or C11");
#else
    puts("C89");
#endif
    printf("%ld\n", __STDC_VERSION__);
    return 0;
}''',
         answer='<pre>C17 or later\n201710</pre><p>Önceden tanımlı <code>__STDC_VERSION__</code> makrosu, derleyiciden istenen standardın yılını ve ayını tutar: C17 için <code>201710L</code>, C99 için <code>199901L</code>, C23 için <code>202311L</code>. Önişlemci bunu <code>#if</code> satırlarında sınar ve yalnızca bir <code>puts</code>\'u bırakır; diğer ikisi derleyiciye hiç ulaşmaz. Aynı dosya <code>-std=c99</code> ile "C99 or C11" ve 199901 yazardı.</p>'),

    dict(kind='output', title='Önişlemcinin Sildikleri',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    puts("one");
    /* puts("two"); */
    puts("three /* not a comment */");
    // puts("four");
    puts("five // still text");
    return 0;
}''',
         answer='<pre>one\nthree /* not a comment */\nfive // still text</pre><p>Önişlemci, kod derleyiciye ulaşmadan önce her yorumu bir boşlukla değiştirir; bu yüzden two ve four yazacak çağrılar ortadan kalkar. Bir dizgi sabitinin içinde ise <code>/*</code> ve <code>//</code> sıradan karakterlerdir: yorumlar yalnızca kodda tanınır, bu yüzden bu dizgiler olduğu gibi yazdırılır.</p>'),

    dict(kind='output', title='Makrolar Metindir',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

#define TIMES 3
#define GREETING "Hello"
#define TOTAL TIMES * 2

int main(void)
{
    printf("%s x%d\n", GREETING, TIMES);
    printf("TIMES\n");
    printf("%d\n", TOTAL + 1);
    printf("%d\n", 10 / TOTAL);
    return 0;
}''',
         answer='<pre>Hello x3\nTIMES\n7\n6</pre><p>Önişlemci, derlemeden önce her makro adını metniyle değiştirir. Dizgi sabitlerinin içindeki adlar değiştirilmez; bu yüzden <code>"TIMES\\n"</code> sözcüğün kendisini yazar. <code>TOTAL + 1</code>, <code>3 * 2 + 1</code> olur ve 7 verir. <code>10 / TOTAL</code> ise <code>10 / 3 * 2</code> metnine dönüşür; bu <code>(10 / 3) * 2</code> = 3 * 2 = 6 olarak gruplanır, 10 / 6 = 1 olarak değil. Önişlemci C\'den hiçbir şey anlamaz; <code>#define TOTAL (TIMES * 2)</code> yazılsaydı sonuç 1 olurdu.</p>'),

    dict(kind='classic', title='Unix\'in C ile Yazılması Neden Önemliydi',
         q='1973\'te Unix assembly dilinden C\'ye yeniden yazıldı. Bunun neden belirleyici bir olay olduğunu açıklayın ve bunu C\'nin bugün hâlâ tuhaf görünen bir özelliğiyle ilişkilendirin.',
         answer='<p>Assembly dili tek bir işlemci ailesine bağlıdır: assembly ile yazılmış bir işletim sistemini yeni bir makineye taşımak, onu yeniden yazmak demektir. Unix C ile yazıldıktan sonra taşımak için yeni makineye bir C derleyicisi yeterli oldu; işletim sisteminin kendisi yeniden derlenebiliyordu. Taşınabilirlik, elle yeniden yazmaktan değil dilden geliyordu.</p><p>C, 1970\'lerin başındaki küçük makineler için taşınabilir bir assembler olarak tasarlandı. Bu amaç birçok özelliği açıklar: sınır denetimi yoktur, çünkü zaman ve bellek harcar; dizgiler uzunluk saklamak yerine <code>\'\\0\'</code> ile biter; diziler işaretçilere çürür; standart bazı davranışları tanımsız bırakır, böylece derleyici her donanımda hızlı kod üretebilir.</p>'),

    dict(kind='classic', title='nm Çıktısını Okumak',
         q='<code>nm hello.o</code>, <code>T main</code> ve <code>U puts</code> yazıyor. İki satırı açıklayın, ikincisini hangi aşamanın çözdüğünü ve eksik sembol <code>sqrt</code> olsaydı ne eklemeniz gerektiğini söyleyin.',
         answer='<p><code>T main</code>, bu nesne dosyasının <code>main</code>\'i metin (kod) bölümünde tanımladığı anlamına gelir. <code>U puts</code> ise dosyanın <code>puts</code>\'u kullandığını ama gövdesini içermediğini, yani sembolün tanımsız olduğunu gösterir. GCC, satır sonuyla biten düz bir dizgiyi yazan <code>printf</code> çağrısını daha basit olan <code>puts</code>\'a çevirmiştir.</p><p>Dördüncü aşama olan bağlayıcı, her tanımsız sembolü diğer nesne dosyalarında ya da kütüphanelerde bir tanım bularak çözer. C standart kütüphanesini kendiliğinden arar, bu yüzden <code>puts</code> bulunur. Başka kütüphanelerdeki fonksiyonlar belirtilmelidir: Linux\'ta <code>sqrt</code> için bağlama komutuna <code>-lm</code> eklenir; yoksa derleme "undefined reference" hatasıyla biter.</p>'),

    dict(kind='classic', title='Kaybolan Döngü',
         q='0\'dan 4\'e kadar olan sayıları bir döngüyle toplayan <code>era.c</code>\'yi <code>-O2 -S</code> ile derliyorsunuz. Döngü assembly\'den kaybolmuş, yerine 10 sabiti gelmiş. Bu bir derleyici hatası mıdır? Derleyicinin neye izinli olduğunu ve bu serbestliğin tanımsız davranışı neden tehlikeli kıldığını açıklayın.',
         answer='<p>Hata değildir. Standart, derleyiciden programın yapısını harfiyen korumasını değil, gözlenebilir davranışını, burada yazdırılan metni, korumasını ister. Derleyici döngünün her zaman 10 ürettiğini kanıtlayabildiği için toplamı derleme zamanında hesaplayıp sabiti yazabilir. En iyileyen derleyicileri etkili kılan bu serbestliktir.</p><p>Aynı serbestlik tanımsız davranışla birleşince tehlikeli olur. Derleyici, tanımsız davranışın hiç oluşmadığını, örneğin işaretli bir toplamanın hiç taşmadığını varsayarak akıl yürütür. Program gerçekte taşarsa derleyici yanlış bir öncülden yola çıkmış olur; denetimleri kaldırabilir ya da kodu yeniden sıralayabilir. Bu yüzden program <code>-O0</code> ve <code>-O2</code> ile farklı davranabilir.</p>'),
]
