QUESTIONS = [
    dict(kind='mc', week=9, title='Else Hangi If\'e Ait',
         q='Bu program parçası ne yazdırır?',
         code=r'''int a = 1, b = 0;
if (a > 0)
    if (b > 0)
        puts("both");
else
    puts("else");''',
         options=['Hiçbir şey, çünkü dış koşul doğrudur ve else ona aittir',
                  'both, çünkü iç koşul her şeyden önce sınanıp doğru bulunur',
                  'else, çünkü en yakın <code>if</code>\'e bağlanır; o da <code>b</code>\'yi sınar',
                  'Hiçbir şey; kod reddedilir, çünkü else yanlış girintilenmiştir'],
         ok=2,
         why='C: <code>else</code>, girinti ne düşündürürse düşündürsün eşleşmemiş en yakın <code>if</code>\'e bağlanır. Burada bu <code>if (b &gt; 0)</code>\'dır, o da yanlıştır; dolayısıyla "else" yazılır. İç <code>if</code>\'in çevresine küme parantezi koymak belirsizliği giderir.'),

    dict(kind='output', week=9, title='Break\'siz Switch',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

static void classify(char grade)
{
    switch (grade) {
    case 'A':
        puts("excellent");
    case 'B':
        puts("good");
        break;
    case 'C':
    case 'D':
        puts("pass");
        break;
    default:
        puts("other");
    }
}

int main(void)
{
    classify('A');
    classify('D');
    classify('B');
    classify('x');
    return 0;
}''',
         answer='<pre>excellent\ngood\npass\ngood\nother</pre><p>Bir <code>case</code> etiketi yalnızca bir atlama hedefidir. <code>classify(\'A\')</code>, <code>case \'A\'</code>\'dan girer, "excellent" yazar, <code>break</code> olmadığı için <code>case \'B\'</code>\'ye düşer ve <code>break</code>\'ten önce "good" yazar. <code>\'D\'</code>, gruplanmış etiketlerle işlemini <code>\'C\'</code> ile paylaşır, <code>\'B\'</code> yalnızca "good" yazar, geri kalan her şey <code>default</code>\'a ulaşır.</p>'),

    dict(kind='mc', title='Hangi Koşul Yanlış',
         q='C koşullar için bir mantıksal tür şartı koymaz. Bu <code>if</code> deyimlerinden hangisi gövdesini <em>çalıştırmaz</em>?',
         options=['<code>if (-1) { ... }</code>',
                  '<code>if (\'0\') { ... }</code>',
                  '<code>if (!5) { ... }</code>',
                  '<code>if (0.001) { ... }</code>'],
         ok=2,
         why='C: sıfır yanlış, sıfırdan farklı her değer doğrudur. <code>!5</code> 0\'dır, bu yüzden o gövde atlanır. -1 sıfırdan farklıdır; negatif olsa da doğrudur. <code>\'0\'</code> sıfır sayısı değil, 48 kodlu karakterdir; o da doğrudur. 0.001 tam olarak sıfır değildir, o yüzden o da doğrudur; bir <code>double</code>\'ı böyle sınamak, tam olarak sıfır olup olmadığını sormaktır.'),

    dict(kind='mc', title='Başıboş Noktalı Virgül',
         q='Bu kod parçası ne yazdırır?',
         code=r'''int x = -5;
if (x > 0);
{
    puts("positive");
}
puts("done");''',
         options=['Yalnızca "done", çünkü <code>x &gt; 0</code> koşulu yanlıştır',
                  'Önce "positive" sonra "done", çünkü blok her zaman çalışır',
                  'Hiçbir şey; ardından noktalı virgül gelen <code>if</code> reddedilir',
                  'Yalnızca "positive", çünkü blok sonraki satırın yerini alır'],
         ok=1,
         why='B: noktalı virgül boş bir deyimdir ve <code>if</code>\'in bütün gövdesi odur. Ardından gelen blok sıradan bir bloktur ve koşulsuz çalışır; böylece negatif bir sayı için "positive" yazılır. Kod geçerlidir; <code>-Wextra</code> "suggest braces around empty body" uyarısını verir. Bu bayrağın isteğe bağlı olmamasının nedenlerinden biri budur.'),

    dict(kind='mc', title='switch Neyi Kabul Eder',
         q='Bunlardan hangisi bir C <code>switch</code>\'inde geçerlidir?',
         options=['<code>price</code> bir <code>double</code> değişkenken <code>switch (price)</code>',
                  '<code>limit</code> bir <code>int</code> değişkeniyken <code>case limit:</code>',
                  'Bir dizgi üzerindeki <code>switch</code> içinde <code>case "yes":</code>',
                  'Ortak tek gövdeli <code>case \'a\': case \'e\':</code>'],
         ok=3,
         why='D: gruplanmış etiketler sıradan ve bilinçli bir düşüp geçmedir: yürütme iki etiketten birinden girer ve ortak deyimleri çalıştırır. Denetleyen ifade bir tam sayı türünde olmalıdır (<code>int</code>, <code>char</code>, bir numaralandırma); bu yüzden <code>double</code> ya da dizgi reddedilir. Her <code>case</code> etiketi derleme anında bilinen bir sabit ifade olmalıdır; bu yüzden değişken de reddedilir. Dizgiler bir <code>if</code> zincirinde <code>strcmp</code> ile karşılaştırılır.'),

    dict(kind='output', title='Aynı Zincir, İki Sırayla',
         q='İki zincir de bir sıcaklığı sıcak (30\'un üstü), ılık (10\'un üstü) ya da soğuk diye sınıflamak için yazılmış. Program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int temps[] = { 35, 20, 5 };
    for (int i = 0; i < 3; i++) {
        int t = temps[i];
        const char *a = "cold", *b = "cold";
        if (t > 10) {
            a = "mild";
        } else if (t > 30) {
            a = "hot";
        }
        if (t > 30) {
            b = "hot";
        } else if (t > 10) {
            b = "mild";
        }
        printf("%d %s %s\n", t, a, b);
    }
    return 0;
}''',
         answer='<pre>35 mild hot\n20 mild mild\n5 cold cold</pre><p>Bir <code>else if</code> zinciri koşullarını sırayla sınar ve en çok bir dalı çalıştırır. İlk zincirde önce <code>t &gt; 10</code> sınanır; bu yüzden 35 "mild" olarak yakalanır ve "hot" dalı hiçbir zaman çalışamaz: 30\'un üstündeki her değer 10\'un da üstündedir. İkinci zincir en belirli koşulu önce sınar; böylece her sonraki sınama öncekilerin başarısız olduğunu varsayabilir. Derleyici yanlış sıra için uyarı vermez; bunu yalnızca sınır değerlerindeki bir sınama bulur.</p>'),

    dict(kind='output', title='Doğruluk Değerleri ve Koşul İşleci',
         q='Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    int count = 0, status = 3;
    if (count) {
        puts("A");
    }
    if (!count) {
        puts("B");
    }
    if (-1) {
        puts("C");
    }
    if ((status = 0)) {
        puts("D");
    }
    printf("status=%d\n", status);
    for (int n = 1; n <= 2; n++) {
        printf("%d item%s\n", n, (n == 1) ? "" : "s");
    }
    int a = 4, b = 9;
    printf("%d\n", a > b ? a : b);
    return 0;
}''',
         answer='<pre>B\nC\nstatus=0\n1 item\n2 items\n9</pre><p><code>if (count)</code>, <code>if (count != 0)</code> demektir; bu yüzden A atlanır, B çalışır. -1 sıfırdan farklıdır, C çalışır. <code>(status = 0)</code> bir karşılaştırma değil, bir atamadır: 0 yazar ve koşul yazılan değer, yani 0 olur; D hiç çalışmaz ve eski durum değeri yok olur. (Fazladan ayraçlar derleyiciye atamanın bilerek yapıldığını söyler; onlar olmadan <code>-Wall</code> uyarır.) Koşul işleci bir ifadedir, bu yüzden bir fonksiyon çağrısının içinde durabilir: tek öge için boş eki, diğerlerinde "s" ekini seçer; <code>a &gt; b ? a : b</code> da büyük olan değeri verir.</p>'),

    dict(kind='classic', title='Unutulan Küme Parantezleri',
         q='Bu kod parçasındaki hatayı bulun, derleyicinin onu neden kabul ettiğini açıklayın ve bu hatayı ve iki klasik koşul tuzağını daha önleyen kuralı belirtin.',
         code=r'''if (error)
    log_error();
    return -1;''',
         answer='<p>C\'de girinti sözdiziminin parçası değildir. Küme parantezi yoksa <code>if</code>\'in gövdesi tam olarak tek bir deyimdir: <code>log_error();</code>. <code>return -1;</code>, <code>if</code>\'ten sonraki deyimdir ve her seferinde çalışır; fonksiyon hata olmadığında da başarısız döner. Kod tamamen geçerlidir, derleyicinin reddedecek bir şeyi yoktur (GCC\'nin <code>-Wmisleading-indentation</code> uyarısı düzeni fark edebilir). Apple\'ın "goto fail" hatasının biçimi budur.</p><p>Kural, tek bir deyim olsa bile her <code>if</code>, <code>else</code> ve döngü gövdesinde küme parantezi kullanmaktır:</p><pre>if (error) {\n    log_error();\n    return -1;\n}</pre><p>Bu, sarkan else sorununu da ortadan kaldırır (küme parantezleriyle bir <code>else</code>\'in hangi <code>if</code>\'e ait olduğu her zaman açıktır) ve <code>if (x &gt; 0);</code> sonrasındaki başıboş noktalı virgülü göze batırır. MISRA C ve CERT C kuralları bu yüzden küme parantezini zorunlu tutar; clang-format da bunu uygulatabilir.</p>'),

    dict(kind='classic', title='switch mi if mi?',
         q='Haftanın not programı, <code>grade_from_score</code> (puandan harf notu) için bir <code>if</code> zinciri, <code>describe</code> (harf notundan "excellent", "good", ...) için bir <code>switch</code> kullanıyor. Her yapının işine neden uyduğunu açıklayın ve bir numaralandırma üzerindeki <code>switch</code>\'in sunduğu, <code>if</code> zincirinin sunmadığı güvenlik denetimini adlandırın.',
         answer='<p><code>grade_from_score</code> aralıkları sınar: <code>score &gt;= 90</code>, <code>score &gt;= 80</code> ve devamı. Bir <code>switch</code> yalnızca tek bir tam sayı değerini sabit etiketlerle karşılaştırabilir; bu yüzden her olası puan için ayrı bir etiket gerekirdi. Zincir ayrıca sıraya dayanır: her sınama öncekilerin başarısız olduğu varsayılarak yazılmıştır; <code>score &gt;= 80</code> için üst sınır gerekmemesinin nedeni budur.</p><p><code>describe</code> küçük, kapalı bir ayrık değerler kümesini sonuçlara eşler; her dal farklı bir sabitle aynı türden bir iş yapar. <code>switch</code> tam olarak bu biçim için tasarlanmıştır; bir <code>if</code> zinciri olarak yazılsaydı <code>grade ==</code> beş kez tekrarlanırdı.</p><p>Bir <code>switch</code> bir numaralandırma üzerinde çalışıyor ve <code>default</code> etiketi yoksa <code>-Wswitch</code> (<code>-Wall</code>\'un parçası) <code>case</code>\'i olmayan her numaralandırma değeri için uyarır. Sonradan numaralandırmaya yeni bir değer eklemek, derleyicinin güncellenmesi gereken her <code>switch</code>\'i göstermesini sağlar. Bir <code>if</code> zinciri böyle bir denetim sunmaz. Atlama tablosu hızı gerekçesi nadiren belirleyicidir; açıklığa göre seçin.</p>'),

    dict(kind='classic', title='switch İçinde Bildirim ve Düşüp Geçme',
         q='Bu <code>switch</code>, <code>-std=c17</code> ile derlenmez; ayrıca case\'lerinden birinde sessizce derlenen ikinci bir sorun var. İkisini de bulup düzeltin.',
         code=r'''switch (n) {
case 1:
    int x = 5;
    printf("%d\n", x);
    break;
case 2:
    bonus += 10;
case 3:
    passed = true;
    break;
}''',
         answer='<p>C23\'ten önce bir etiketin ardından bir deyim gelmelidir; bildirim ise deyim değildir. Bu yüzden <code>case 1: int x = 5;</code> bir hatadır. Case gövdesini küme parantezine alın; bu, <code>x</code>\'in kapsamını da o case ile sınırlar.</p><p><code>case 2</code>\'de <code>break</code> yoktur; yürütme <code>case 3</code>\'e düşer ve <code>passed</code> değerini de ayarlar. Bir <code>case</code> etiketi yalnızca bir atlama hedefidir; yürütme bir <code>break</code>\'e ya da kapanan küme parantezine kadar sürer. Bu bir yanlışsa <code>break;</code> ekleyin. Bilerek yapılmışsa bunu okuyucu ve <code>-Wimplicit-fallthrough</code> için belirtin: C23\'te <code>[[fallthrough]];</code> ya da GCC\'nin de tanıdığı bir <code>/* fall through */</code> yorumu.</p><pre>switch (n) {\ncase 1: {\n    int x = 5;\n    printf("%d\\n", x);\n    break;\n}\ncase 2:\n    bonus += 10;\n    /* fall through */\ncase 3:\n    passed = true;\n    break;\n}</pre>'),
]
