# Hafta 49 çalışma soruları: Gömülü C ve Çapraz Derleme.

QUESTIONS = [
    dict(kind='mc',
         week=49,
         title='Genel Değişkenler İmajda Nerede Durur',
         q='Çıplak donanımlı bir Cortex-M hedefinde bir program aşağıdaki iki genel değişkeni tanımlıyor. Yazılım imajı ve başlangıç koduyla ilgili hangi ifade doğrudur?',
         code='static uint32_t boot_marker = 0xDEADBEEF;\nstatic uint32_t counter;',
         options=["İki ilk değer de flaşta saklanır; başlangıç kodu yalnızca RAM'e kopyalar.", "Hiçbiri flaşta saklanmaz, çünkü donanım RAM'i açılışta başlatır.", "counter'ın değeri de flaşta saklanır, çünkü sıfırın kaydedilmesi gerekir.", 'boot_marker flaşta saklanıp kopyalanır; counter silinir.'],
         ok=3,
         why="D: <code>boot_marker</code> .data bölgesindedir; ilk değeri flaşta durur ve sıfırlama işleyicisi onu RAM'e kopyalar. <code>counter</code> imajda yer tutmayan .bss bölgesindedir: yalnızca boyutu kaydedilir ve sıfırlama işleyicisi o kadar RAM'i siler. RAM açılışta başlatılmaz."),

    dict(kind='mc', week=49, title="Üçlüdeki none",
         q='<code>arm-none-eabi-gcc</code> çapraz derleyici adının ortadaki parçası <code>none</code> ne söyler?',
         options=[
             'C kütüphanesi bağlanmaz; yani -nostdlib her zaman varsayılır.',
             'Kayan nokta birimi yoktur; kayan noktalı hesaplar taklit edilir.',
             'İşletim sistemi yoktur: üretici/OS alanıdır, çıplak donanım demektir.',
             'Varsayılan olarak en iyileme yapılmaz; her derleme -O0 gibi davranır.',
         ], ok=2,
         why='C: bir hedef üçlüsü mimariyi (arm), üreticiyi ya da işletim sistemini (none, yani çıplak donanım) ve ABI\'yi (eabi, gömülü ABI) adlandırır. İşletim sisteminin olmaması, süreç yükleyicisi ve sistem çağrısı olmaması demektir; bu da bağımsız (freestanding) ortamı seçer. Araç zinciri yine bir C kütüphanesiyle (newlib) gelir; üçlü FPU ya da en iyileme hakkında bir şey söylemez.'),

    dict(kind='mc', week=49, title='printf Bağlanıyor ama Bir Şey Yazdırmıyor',
         q='İlk çıplak donanım programı <code>printf("hello\\n")</code> çağırıyor. Program, <code>arm-none-eabi-gcc</code> ile gelen newlib ile derlenip bağlanıyor, ama UART\'ta hiçbir şey görünmüyor. Olağan neden nedir?',
         options=[
             'newlib\'in printf\'i _write ile biter; onu programın sağlaması gerekir.',
             'Bağımsız ortam derleyicisi printf çağrılarını sessizce siler.',
             'printf çıktısı cihaz yeniden başlatılana kadar flash\'ta tutulur.',
             'UART yazmacı volatile bildirilmeden printf çalışamaz.',
         ], ok=0,
         why='A: newlib biçimlendirmeyi sağlar, ama son adım, yani baytları bir yere yazmak, yalnızca sizin donanımınız için yazabileceğiniz <code>_write</code> çağrısıdır. Bir taslakla (ya da hiçbir şey yapmayan bir varsayılanla) program sorunsuz bağlanır ve çıktı kaybolur. Baytları UART\'a gönderen bir <code>_write</code> sağlayın ya da çalışılmış örnekteki gibi küçük çıktı yardımcıları yazın.'),

    dict(kind='mc', week=49, title="main'in Tek Sayılı Adresi",
         q='QEMU altında çalışılmış örnek <code>main</code> için <code>code address : 0x000000C1</code> yazdırıyor. Bu çekirdekte bir komut adresi tek sayı olamaz. Tek sayılı değer ne anlama gelir?',
         options=[
             'Bağlayıcı main\'i yanlış hizalamıştır; çağrılınca donanım hatası oluşur.',
             '0. bit bir Thumb fonksiyonunu işaretler; kodun kendisi 0x000000C0\'da başlar.',
             'Bu yongada flash bayt adreslidir; tek sayılı kod adresleri olağandır.',
             'QEMU, programın yazdırdığı her konuk adresine bir ekler.',
         ], ok=1,
         why='B: Cortex-M\'de bir fonksiyon işaretçisinin en düşük biti, çekirdeğin çalıştırdığı tek komut kümesi olan Thumb\'ı seçer; bu yüzden her fonksiyon işaretçisi tek sayıdır ve komut, hemen altındaki çift adrestedir. Vektör tablosundaki reset işleyicisi girdisinin tek sayı olmasının nedeni de aynı kuraldır. Bu ayrıntı C\'den görünmez, çıktıda ise hemen görünür.'),

    dict(kind='output', week=49, title='printf Olmadan Çıktı',
         q='Bunlar, UART yerine <code>putchar</code> kullanan, çalışılmış örnekteki <code>uart_put_hex</code> ve <code>uart_put_uint</code> fonksiyonlarıdır. Program ne yazdırır?',
         code='#include <stdio.h>\n#include <stdint.h>\n\nstatic void put_hex(uint32_t v)\n{\n    fputs("0x", stdout);\n    for (int shift = 28; shift >= 0; shift -= 4)\n        putchar("0123456789ABCDEF"[(v >> shift) & 0xFu]);\n}\n\nstatic void put_uint(uint32_t v)\n{\n    char tmp[11]; int i = 0;\n    if (v == 0) { putchar(\'0\'); return; }\n    while (v > 0) { tmp[i++] = (char)(\'0\' + v % 10); v /= 10; }\n    while (i > 0) putchar(tmp[--i]);\n}\n\nint main(void)\n{\n    put_hex(0xDEADBEEFu); putchar(\' \'); put_hex(255); putchar(\'\\n\');\n    put_uint(0); putchar(\' \'); put_uint(4096); putchar(\' \');\n    put_uint(4294967295u); putchar(\'\\n\');\n    return 0;\n}',
         answer='<pre>0xDEADBEEF 0x000000FF\n0 4096 4294967295</pre><p><code>put_hex</code>, en üstten başlayıp her seferinde dört bit alarak her zaman sekiz basamak yazdırır. <code>put_uint</code> onluk basamakları en düşük basamaktan başlayarak bir tampona üretir ve ters sırada yazdırır; her <code>uint32_t</code> için on basamak yeter. Sıfır için ayrı bir durum gerekir, çünkü döngü hiçbir şey yazdırmazdı. Küçük bir hedefte bu tür yardımcılar, boyutunun küçük bir kesriyle <code>printf</code>\'in yerini alır.</p>'),

    dict(kind='output', week=49, title='Benzetilmiş Başlangıç Kodu',
         q='Bu program reset işleyicisini, açılışta çöp değer (<code>AAAAAAAA</code>) taşıyan ve RAM\'i temsil eden bir dizi üzerinde taklit eder. 0 ve 1 numaralı sözcükler ilk değerleri flash\'ta duran .data, 2–4 numaralı sözcükler .bss bölgesidir. Program ne yazdırır?',
         code='#include <stdio.h>\n#include <stdint.h>\n\nstatic const uint32_t data_load[2] = { 0xDEADBEEFu, 42u }; /* flash */\nstatic uint32_t ram[5] = { 0xAAAAAAAAu, 0xAAAAAAAAu, 0xAAAAAAAAu,\n                           0xAAAAAAAAu, 0xAAAAAAAAu };\n\nstatic void reset(int copy_data, int zero_bss)\n{\n    if (copy_data)\n        for (int i = 0; i < 2; i++) ram[i] = data_load[i];\n    if (zero_bss)\n        for (int i = 2; i < 5; i++) ram[i] = 0;\n    for (int i = 0; i < 5; i++)\n        printf("%s%08lX", i ? " " : "", (unsigned long)ram[i]);\n    printf("\\n");\n}\n\nint main(void)\n{\n    reset(0, 1);           /* someone deleted the copy loop */\n    reset(1, 1);\n    return 0;\n}',
         answer='<pre>AAAAAAAA AAAAAAAA 00000000 00000000 00000000\nDEADBEEF 0000002A 00000000 00000000 00000000</pre><p>Kopyalama döngüsü olmadan ilklendirilmiş global değişkenler RAM\'de ne varsa onu taşır, sıfırlananlar ise doğru görünür. İki döngü de çalışınca <code>boot_marker</code> 0xDEADBEEF değerini flash\'tan alır, 42 de 0000002A olarak görünür. Flash\'ta yalnızca .data\'nın değerleri saklanmalıdır; .bss için başlangıç kodunun bilmesi gereken yalnızca başlangıç ve bitiş adresleridir.</p>'),

    dict(kind='output', week=49, title='İmajın İlk Sekiz Baytı',
         q='<code>firmware.bin</code> dosyasının ilk iki sözcüğü, küçük sonlu (little-endian) biçimde saklanan başlangıç yığın işaretçisi ve reset işleyicisinin adresidir. Bu program onları <code>xxd</code>\'nin göstereceği gibi bayt bayt yazar. Ne yazdırır?',
         code='#include <stdio.h>\n#include <stdint.h>\n\nint main(void)\n{\n    const uint32_t vectors[2] = { 0x20010000u, 0x000000C1u };\n    for (int w = 0; w < 2; w++)\n        for (int b = 0; b < 4; b++)\n            printf("%s%02X", (w || b) ? " " : "",\n                   (unsigned)((vectors[w] >> (8 * b)) & 0xFFu));\n    printf("\\n");\n    printf("sp=%08lX handler=%08lX thumb=%lu\\n",\n           (unsigned long)vectors[0],\n           (unsigned long)(vectors[1] & ~1u),\n           (unsigned long)(vectors[1] & 1u));\n    return 0;\n}',
         answer='<pre>00 00 01 20 C1 00 00 00\nsp=20010000 handler=000000C0 thumb=1</pre><p>Küçük sonlu düzen en anlamsız baytı öne koyar; bu yüzden 0x20000000\'daki 64 KB RAM\'in tepesi olan 0x20010000, <code>00 00 01 20</code> olarak görünür. İşlemci reset sırasında onu SP\'ye yükler ve sonra, en düşük biti Thumb kodunu işaretleyen ikinci sözcüğe atlar. Program baytları kaydırmalarla oluşturduğu için çıktısı ana makinenin bayt sırasına bağlı değildir.</p>'),

    dict(kind='classic', week=49, title='Bağımsız ve Barındırılan Ortam',
         q='Bağımsız (freestanding) bir C gerçeklemesi neyi güvence altına alır, neyi almaz? Bu, <code>&lt;stdint.h&gt;</code>\'yi bir mikrodenetleyicide masaüstündekinden neden daha önemli kılar?',
         answer='<p>Bağımsız bir gerçekleme dilin kendisini ve işletim sistemi gerektirmeyen küçük bir başlık kümesini güvence altına alır: <code>&lt;stddef.h&gt;</code>, <code>&lt;stdint.h&gt;</code>, <code>&lt;limits.h&gt;</code>, <code>&lt;stdbool.h&gt;</code>, <code>&lt;stdarg.h&gt;</code>, <code>&lt;float.h&gt;</code> ve birkaç tane daha. <code>printf</code>\'i, <code>malloc</code>\'u, dosya G/Ç\'sini, hatta <code>main</code>\'in giriş noktası olmasını güvence altına almaz: giriş noktası gerçeklemeye bağlıdır ve bir Cortex-M\'de sizin yazdığınız reset işleyicisidir.</p><p>Barındırılan (hosted) bir gerçekleme <code>main</code>\'i sizin için çağırır ve kütüphanenin tamamını sağlar. arm-none-eabi gibi araç zincirleri, kütüphanenin bir kısmını dolduran newlib ile gelir; ama dış dünyaya ihtiyaç duyan her şeyi (<code>_write</code>, <code>_sbrk</code>) sizin sağlamanız gerekir.</p><p><code>&lt;stdint.h&gt;</code> daha önemlidir, çünkü küçük bir yongada <code>int</code> gerçekten 16 bit olabilir; yazmaç düzenlerinin ve protokollerin ise kesin genişlikleri vardır. <code>uint32_t</code> ve <code>uint8_t</code> her hedefte tam olarak ne kastedildiğini söyler.</p>'),

    dict(kind='classic', week=49, title='MMU Olmadan Başıboş Bir İşaretçi',
         q='Masaüstünde başıboş bir işaretçi üzerinden yazmak çoğunlukla bir bellek bölütleme hatasıyla biter. Aynı hatanın bir mikrodenetleyicide neden daha tehlikeli olduğunu ve buna karşı ne yapabileceğinizi açıklayın.',
         answer='<p>Masaüstünde bir bellek yönetim birimi (MMU) vardır: sürecin adres uzayına eşlenmemiş bir adres, hatayı yapan komutta hemen bir hataya yol açar. Tipik bir mikrodenetleyicide MMU yoktur (en çok küçük, isteğe bağlı bir koruma birimi bulunur) ve adres uzayının tamamı gerçektir: flash, RAM ve çevre birimi yazmaçları. Başıboş bir yazma başka bir değişkenin, yığının ya da bir çevre birimi yazmacının üzerine düşer ve program çalışmayı sürdürür. Belirti daha sonra ve başka bir yerde, belki yeniden yapılandırılmış bir bacak ya da bozulmuş bir dönüş adresi olarak ortaya çıkar.</p><p>Savunmalar: her işaretçiyi denetlenmemiş sayın ve indislerin aralıkta olduğunu kanıtlanabilir tutun; dinamik bellek ayırmadan kaçının; taşınabilir mantığı cihaza ulaşmadan önce ana makinede AddressSanitizer ve bir fuzzer altında çalıştırın; varsa MPU\'yu etkinleştirin, örneğin yığının dibini erişilemez bir koruma bölgesi yapın; yazma olduğu anda yakalamak için izleme noktaları (watchpoint) olan bir hata ayıklayıcı kullanın.</p>'),

    dict(kind='classic', week=49, title="RAM'de Yaşar, Flash'ta Saklanır",
         q='Bağlayıcı betiğindeki <code>.data : { ... } &gt; RAM AT&gt; FLASH</code> satırını, başlangıç kodunun <code>_data_load</code>, <code>_data_start</code> ve <code>_data_end</code> sembollerini nasıl kullandığını ve <code>reset_handler</code>\'ın neden <code>for (;;) { }</code> ile bittiğini açıklayın.',
         answer='<p><code>.data</code>\'nın iki adresi vardır. Çalışma zamanı adresi (<code>&gt; RAM</code>) değişkenlerin yaşadığı ve kodun onlara başvurduğu yerdir; yükleme adresi (<code>AT&gt; FLASH</code>) ise bağlayıcının ilk değerleri imajda sakladığı yerdir, çünkü RAM açılışta boştur. <code>_data_load = LOADADDR(.data)</code> flash\'taki kopyayı, <code>_data_start</code> ve <code>_data_end</code> RAM aralığını işaretler.</p><p>Bunlar adresi olan ama depolaması olmayan bağlayıcı sembolleridir; bu yüzden C onların adreslerini kullanır:</p><pre>uint32_t *src = &amp;_data_load;\nfor (uint32_t *dst = &amp;_data_start; dst &lt; &amp;_data_end; )\n    *dst++ = *src++;</pre><p>Ardından .bss aynı biçimde silinir; global değişken kullanan C kodu ancak ikisinden sonra çalışabilir. <code>main</code> bir işletim sistemi tarafından değil, reset işleyicisi tarafından çağrılır; dönebileceği bir yer yoktur. <code>main</code> bir gün dönerse döngü, yürütmenin flash\'ta ardından ne geliyorsa oraya kaymasını önler.</p>'),
]
