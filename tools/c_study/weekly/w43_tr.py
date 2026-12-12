# Hafta 43 çalışma soruları: Var Olan Bir Kod Tabanında Çalışmak.

QUESTIONS = [
    dict(kind='mc',
         week=43,
         title="Bisect'te Çıkış Kodu 125",
         q='<code>git bisect run ./check.sh</code> komutunu çalıştırıyorsunuz. Aralığın ortasındaki bir işlemede (commit) proje derlenmiyor bile ve betik 125 durum koduyla çıkıyor. Git bu işlemeye ne yapar?',
         options=['İşlemeyi kötü olarak kaydeder ve eski yarıyı arar, derlemeyi umursamaz.', 'İşlemeyi atlar ve komşu bir işlemeyi sınar.', "Bisect'i durdurur ve derleme hatasını size bildirir.", 'İşlemeyi iyi olarak kaydeder ve yeni yarıyı arar.'],
         ok=1,
         why="B: 125 çıkış kodu, <code>git bisect run</code>'a işlemenin sınanamayacağını söyler; işleme yargılanmak yerine atlanır. Bu kod olmasa derlenmeyen işleme suçlanır ve arama yanlış değişikliğe yakınsar."),

    dict(kind='mc', week=43, title='Metin Araması mı, Dil Sunucusu mu',
         q='200.000 satırlık bir C projesinde <code>count</code> adlı bir değişkene yapılan bütün gerçek başvuruları arıyorsunuz. <code>grep -rn count</code> dört yüz satır döndürüyor. Kısa ve kesin listeyi hangi araç verir, neden?',
         options=[
             'grep -w; çünkü tam sözcük araması yorumları ve dizgileri dışarıda bırakır.',
             'ctags; çünkü dizini bir sembolün kullanıldığı her yeri listeler.',
             'clangd; çünkü adları makrolar ve kapsamlar boyunca çözümler.',
             'git blame; çünkü eşleşen her satıra en son kimin dokunduğunu gösterir.',
         ], ok=2,
         why='C: clangd gibi bir dil sunucusu kodu gerçek derleme bayraklarıyla (<code>compile_commands.json</code> dosyasından) ayrıştırır; bu yüzden hangi <code>count</code>\'u kastettiğinizi bilir ve yalnızca ona yapılan bütün başvuruları bulur. <code>grep -w</code> yorumlarla, dizgilerle ve aynı adlı başka değişkenlerle yine eşleşir; ctags kullanımları değil tanımları bulur; <code>git blame</code> ise başka bir soruyu yanıtlar.'),

    dict(kind='mc', week=43, title='Bisect Kaç Derleme İster',
         q='Bir özellik v2.1\'de çalışıyor, v2.4\'te çalışmıyor; arada yaklaşık 400 işleme var. Her işleme derleniyorsa <code>git bisect</code> ilk kötü işlemeyi bulmak için yaklaşık kaç derleme yapar?',
         options=[
             'Yaklaşık 9; çünkü her sınama kalan aralığı yarıya indirir.',
             'Yaklaşık 20; çünkü emin olmak için her işleme iki kez sınanır.',
             'Yaklaşık 200; çünkü ortalamada işlemelerin yarısı sınanır.',
             'Yaklaşık 400; çünkü aralıktaki her işleme bir kez sınanır.',
         ], ok=0,
         why='A: bisect, işleme geçmişi üzerinde ikili aramadır. Her iyi ya da kötü kararı adayları yarıya indirir; bu yüzden 400 işleme için log2(400) kadar, yani 9\'dan biraz az sınama yeterlidir. Farkları okumaya üstünlüğü buradan gelir: dört yüz inceleme yerine dokuz derleme.'),

    dict(kind='mc', week=43, title='Gereksiz Görünen Denetim',
         q='Bir hatayı düzeltirken bir fonksiyonun başında <code>if (len == 0) return NULL;</code> satırını görüyorsunuz. Okuduğunuz her çağıran <code>len</code> değerini zaten denetliyor; koruma gereksiz görünüyor. Önce ne yapmalısınız?',
         options=[
             'Aynı işlemede silmek; çünkü ölü kod asıl mantığı gizler.',
             'Satır üzerinde git log -S çalıştırıp ekleyen işlemeyi ve nedenini bulmak.',
             'Bir assert\'e çevirmek; böylece belgelenir ve çalışma zamanında maliyeti olmaz.',
             'Bırakmak, ama muhtemelen gereksiz olduğunu söyleyen bir yorum eklemek.',
         ], ok=1,
         why='B: bu Chesterton\'ın çitidir. Tek satırlık bir korumanın işleme iletisi çoğu zaman düzelttiği hatayı belirtir ve <code>git log -S</code> o işlemeyi bulur. Silmek ya da (<code>NDEBUG</code> ile kaybolan) bir assert\'e çevirmek, korumanın neden orada olduğunu öğrenmeden onu kaldırır; ilgisiz bir temizlik zaten hata düzeltme işlemesine ait değildir.'),

    dict(kind='output', week=43, title='Elle İkili Arama',
         q='Bu program <code>git bisect</code>\'in yaptığı aramayı yapar. 0 numaralı işlemenin iyi, 15 numaralının kötü olduğu biliniyor; hata 11 numaralı işlemede girmiş. Program ne yazdırır?',
         code='#include <stdio.h>\n#include <stdbool.h>\n\nstatic bool is_bad(int commit) { return commit >= 11; }\n\nint main(void)\n{\n    int good = 0, bad = 15, steps = 0;\n    while (bad - good > 1) {\n        int mid = good + (bad - good) / 2;\n        bool b = is_bad(mid);\n        printf("test %d: %s\\n", mid, b ? "bad" : "good");\n        if (b) bad = mid; else good = mid;\n        steps++;\n    }\n    printf("first bad commit %d after %d tests\\n", bad, steps);\n    return 0;\n}',
         answer='<pre>test 7: good\ntest 11: bad\ntest 9: good\ntest 10: good\nfirst bad commit 11 after 4 tests</pre><p>Son iyi ile ilk kötü işleme arasındaki aralık her sınamada yarıya iner: 15, 8, 4, 2 ve sonunda 1 aday. On beş işleme için dört sınama yeter ve sayı aralığın yalnızca logaritmasıyla büyür. Arama, iyi ve kötü işlemeler komşu olunca biter; kötü olan, hatayı getiren işlemedir.</p>'),

    dict(kind='output', week=43, title='Temizlik Gibi Görünen Sınır',
         q='Çalışılmış örnekteki regresyon, <code>maximum</code> içindeki döngü sınırını <code>i &lt; n</code> yerine <code>i &lt;= n</code> yaptı. Bu program diziye dokunmadan yalnızca yinelemeleri sayar. <code>n = 3</code> için ne yazdırır?',
         code='#include <stdio.h>\n\nint main(void)\n{\n    const size_t n = 3;\n    size_t iters = 0, last = 0;\n    for (size_t i = 1; i < n; i++) { iters++; last = i; }\n    printf("i <  n: %zu iterations, last index %zu\\n", iters, last);\n    iters = 0;\n    for (size_t i = 1; i <= n; i++) { iters++; last = i; }\n    printf("i <= n: %zu iterations, last index %zu\\n", iters, last);\n    return 0;\n}',
         answer='<pre>i &lt;  n: 2 iterations, last index 2\ni &lt;= n: 3 iterations, last index 3</pre><p>Üç elemanlı bir dizinin indisleri 0, 1 ve 2\'dir. Değişen sınır, sonun bir eleman ötesindeki <code>v[3]</code>\'ü okuyan fazladan bir yineleme yapar. <code>maximum</code>\'un görünen çıktısı çoğu zaman yine doğrudur, çünkü dizinin ötesindeki int küçük bir değer taşır; bisect betiğinin bu işlemeyi yakalamak için AddressSanitizer\'a ihtiyaç duymasının nedeni budur.</p>'),

    dict(kind='output', week=43, title='grep Neden Fazla Döndürür',
         q='Bu program, <code>count</code> için düz bir metin aramasının bulacağı eşleşmeleri ve bunların tam sözcük olanlarını sayar. Ne yazdırır?',
         code='#include <stdio.h>\n#include <string.h>\n#include <ctype.h>\nstatic int is_w(char c)\n{\n    return isalnum((unsigned char)c) || c == \'_\';\n}\n\nint main(void)\n{\n    const char *lines[] = { "size_t count = 0;", "account_open(&a);",\n                            "/* count the records */", "counter++;",\n                            "return count;" };\n    int text = 0, word = 0;\n    for (int i = 0; i < 5; i++) {\n        const char *s = lines[i], *p = s;\n        while ((p = strstr(p, "count")) != NULL) {\n            text++;\n            if ((p == s || !is_w(p[-1])) && !is_w(p[5])) word++;\n            p += 5;\n        }\n    }\n    printf("text matches: %d, whole-word matches: %d\\n", text, word);\n    return 0;\n}',
         answer='<pre>text matches: 5, whole-word matches: 3</pre><p>Düz arama <code>account_open</code> ve <code>counter</code> ile de eşleşir. Sözcük sınırlı bir arama (<code>grep -rn "\\bcount\\b"</code>) bu ikisini eler, ama yorumun içindeki sözcüğü yine sayar. Değişkeni bir yorumdan, bir dizgiden ya da başka bir kapsamdaki aynı adlı değişkenden ancak derleyicinin gördüğünü bilen bir dil sunucusu ayırabilir.</p>'),

    dict(kind='classic', week=43, title='Bir Fonksiyonu Değiştirmeden Önce Dört Şey',
         q='Tanımadığınız bir fonksiyonu değiştirmeden önce, nadiren yazılı olan dört şeyi saptamalısınız. Bunları sayın, her birini nasıl bulacağınızı söyleyin ve neden bir değil üç çağrı noktası okuduğunuzu açıklayın.',
         answer='<p>(1) <b>Ön koşullar</b>, yani girişte neyin doğru olması gerektiği: çağrı noktalarını okuyun ve hepsinin çağrıdan önce neyi denetlediğine bakın. (2) <b>Son koşullar</b>, yani çağıranların neye güvendiği: sonucu denetlemeden ne yaptıklarına bakın. (3) <b>Sahiplik</b>, yani neyi kimin serbest bıraktığı: bir ayırmayı oluşturulmasından <code>free</code>\'ye kadar izleyin. (4) <b>Hata kuralı</b>, yani başarısızlığın nasıl iletildiği: dönüş türüne ve çağıranların neyi sınadığına bakın.</p><p>Tek bir çağrı noktası neyin mümkün olduğunu, üç çağrı noktası neyin olağan olduğunu gösterir. <code>n &gt; 0</code> gibi bir ön koşul, her çağıranın önce yaptığı bir denetim olarak görünür; üç örnek gerçek bir değişmezi tek bir çağıranın yerel alışkanlığından ayırır.</p>'),

    dict(kind='classic', week=43, title='Kötü İşlemeyi Geçiren Bisect Betiği',
         q='Çalışılmış örnekteki ilk <code>check.sh</code> programı derleyip <code>./stats 1 2 3 | grep -q "count 3 mean 2.00 max 3"</code> çalıştırıyordu. Bu betikle yapılan bisect, bir fazla dönen döngüyü getiren işlemeyi çoğu zaman bulamaz. Neden? Betiği nasıl düzeltirsiniz?',
         code=r'''#!/bin/sh
gcc -std=c17 -Wall -Wextra -o stats stats.c 2>/dev/null || exit 125
./stats 1 2 3 | grep -q "count 3 mean 2.00 max 3"''',
         answer='<p>Kusur, dizinin sonundan bir eleman ötesini okur. Araçlandırma olmadan bu okuma çoğunlukla küçük bir değer döndürür; <code>maximum</code> yine 3 yazdırır ve denetim işlemeyi iyi olarak bildirir. Bir bisect betiği ancak testi kadar iyidir: test kusuru göremiyorsa git yanlış işlemeye ya da hiçbir işlemeye yakınsamaz.</p><p>Çıktıyı denetlemenin yanında <code>-g -fsanitize=address</code> ile derleyin ve sanitizer bir şey bildirirse başarısız olun:</p><pre>gcc -std=c17 -Wall -Wextra -g -fsanitize=address -o stats stats.c \\\n    2&gt;/dev/null || exit 125\n./stats 1 2 3 2&gt;&amp;1 | grep -q "count 3 mean 2.00 max 3" || exit 1\n./stats 1 2 3 2&gt;&amp;1 | grep -q "AddressSanitizer" &amp;&amp; exit 1\nexit 0</pre><p>Artık denetim, görünen cevap doğru çıksa bile bellek hatasının kendisinde başarısız olur. Derlenmeyen işlemeler için <code>exit 125</code> kalmalıdır.</p>'),

    dict(kind='classic', week=43, title='Tek Karakter, Dört Ayartı',
         q='Regresyonun düzeltmesi tek karakterdir: <code>i &lt;= n</code> yeniden <code>i &lt; n</code> olur. Bu sırada <code>atoi</code> yerine <code>strtol</code> kullanılması gerektiğini, ön koşulun belgelenmediğini, bir ayırma hatasının sessizce geçtiğini ve yorumların gereksiz olduğunu fark ediyorsunuz. Bu işlemeye ne girer, ne başka yere gider ve işleme iletisi ne söylemelidir?',
         answer='<p>İşleme tek karakterlik düzeltmeyi ve bir regresyon testini (burada <code>check.sh</code> içindeki sanitizer derlemesini) içerir, başka hiçbir şeyi değil. Öbür dört iyileştirme gerçektir, ama her biri ayrı bir dalda, kendi incelemesi olan ayrı bir işlemeye gider.</p><p>Gerekçeler pratiktir: küçük bir değişiklik gerçekten incelenir, sonradan temiz biçimde bisect edilir ve geri alınır, bugün bir sürüm dalına taşınabilir. Araya bir temizlik katmak düzeltmeyi geciktirir, onu daha büyük bir farkın içinde gizler ve geri alma işleminin iyiyi kötüyle birlikte kaldırmasına yol açar.</p><p>İleti neyin değil, neden değiştiğini anlatır: hatayı hangi işlemenin nasıl getirdiğini (<code>i &lt;= n</code> sonun bir eleman ötesini okur), neden fark edilmediğini (yanlış değer çoğu zaman makul görünüyordu), düzeltmenin neyi geri getirdiğini (yarı açık sınırı) ve tekrarını neyin önlediğini (sanitizer denetimini).</p>'),
]
