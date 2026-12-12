# Study questions for "Programming with C", week 26 (Turkish edition).
# The first entries are copied unchanged from part2_tr.py.

QUESTIONS = [
    dict(
        kind='mc',
        week=26,
        title="fread'den Kısa Dönüş",
        q='Bir program <code>n = fread(buf, 32, 4, f);</code> çağırıyor ve <code>n == 3</code> alıyor. Bu size ne söyler?',
        options=['Üç bayt okundu, yani dosya neredeyse boş',
 'Çağrı tümüyle başarısız oldu ve tampondaki veri geçersiz',
 'Üç tam öğe okundu; dosya sonu ya da bir hata durdurdu',
 'İstenen verinin hepsi okundu ve 3 fazladan sonlandırıcıyı da sayar'],
        ok=2,
        why='C: <code>fread</code> bayt değil, aktarılan öğe sayısını döndürür. İstenen sayıdan küçük bir değer dosya sonu ya da hata demektir; ikisini ayırmak için sonrasında <code>feof</code> ve <code>ferror</code> kullanılır. Okunan üç öğe geçerlidir.',
    ),
    dict(
        kind='classic',
        week=26,
        title='Neden while feof Değil',
        q='<code>while (!feof(f)) { fgets(line, sizeof line, f); process(line); }</code> döngüsünün neden yanlış olduğunu açıklayın, doğru döngüyü gösterin ve sonradan neden bittiğini nasıl öğreneceğinizi söyleyin.',
        answer='<p><code>feof</code> önceki bir okumanın dosya sonuna ulaşıp ulaşmadığını bildirir; önceden tahmin edemez. Son iyi satırdan sonra bayrak hâlâ yanlıştır, bu yüzden döngü bir kez daha çalışır, <code>fgets</code> başarısız olur ve tamponu değiştirmeden bırakır, <code>process</code> eski veriyi işler (son satır iki kez).</p><p>Döngüyü okumanın dönüş değerine bağlayın: <code>while (fgets(line, sizeof line, f) != NULL) { process(line); }</code>.</p><p>Sonrasında <code>ferror(f)</code> sınayın: doğruysa döngüyü gerçek bir okuma hatası bitirmiştir (<code>perror</code> ile bildirin); değilse <code>feof(f)</code> doğrudur ve bu girdinin olağan sonudur.</p>',
    ),

    dict(kind='mc', title='Güncellemek İçin Dosya Açmak',
         q='Bir program var olan bir ikili dosyanın ortasındaki bir kaydı değiştirmeli ve geri kalanını korumalı. Bunu hangi kip yapar?',
         options=['<code>"wb+"</code>, çünkü dosyayı hem okuma hem de yazma için açar',
                  '<code>"ab"</code>, çünkü veriyi korur ve eski içeriğin ardına yazar',
                  '<code>"r+b"</code>, çünkü dosyanın var olmasını ister ve onu kırpmaz',
                  '<code>"wb"</code>, ardından değişecek kayda gitmek için bir fseek'],
         ok=2,
         why='C: <code>"r+"</code> var olan bir dosyayı uzunluğunu değiştirmeden okuma ve yazma için açar; böylece <code>fseek</code> ile kayda gidip üzerine yazabilirsiniz. <code>b</code> satır sonu çevirisini engeller. Her <code>"w"</code> kipi dosyayı açarken sıfır uzunluğa kırpar; A ve D veriyi yok eder. Ekleme kipinde ise konum ne olursa olsun her yazma dosyanın sonuna gider.'),

    dict(kind='mc', title='Yönlendirilince Değişen Sıra',
         q='Uçbirimde bir programın olağan çıktısı ve hata iletileri yazıldıkları sırayla görünüyor. <code>./prog &gt; out.txt 2&gt;&amp;1</code> çalıştırıldıktan sonra dosyada hatalar önce geliyor. Neden?',
         options=['Kabuk dosyayı yazmadan önce iki akışı adlarına göre sıralar',
                  'Yönlendirilen stdout tam tamponludur, stderr ise tamponsuzdur',
                  'Dosyaya yazmak uçbirim ekranına yazmaktan daha yavaştır',
                  'stderr\'in önceliği yüksektir, bu yüzden çekirdek onu önce yazar'],
         ok=1,
         why='B: Uçbirime giden <code>stdout</code> satır tamponludur ve her satır hemen görünür; bir dosyaya ya da boruya giderken tam tamponludur ve ancak tampon dolduğunda ya da program bittiğinde yazılır. <code>stderr</code> iki durumda da tamponsuzdur; iletileri, hâlâ tamponda bekleyen olağan çıktıdan önce dosyaya ulaşır. Sıranın önemli olduğu yerde <code>fflush(stdout)</code> çağırın.'),

    dict(kind='mc', title='fclose Neden Denetlenir',
         q='Bir program <code>fprintf</code> ile bir rapor yazıyor, her çağrı başarılı oluyor, ardından <code>fclose</code>\'un dönüş değerini yok sayıyor. Neyi kaçırabilir?',
         options=['Dosya adının geçersiz olduğunu; bunu fopen denetlemez',
                  'Hiçbir şeyi; fprintf başarılı olduysa veri zaten diskte',
                  'Son boşaltmanın başarısız olduğunu; dosya eksik ya da boş',
                  'Dosyanın son fprintf çağrısıyla zaten kapatılmış olduğunu'],
         ok=2,
         why='C: <code>fprintf</code> çoğu zaman yalnızca akışın tamponuna kopyalar; başarılı olması disk hakkında pek bir şey söylemez. <code>fclose</code> kalanı boşaltır ve bu yazma dolu bir diskte, kopmuş bir boruda ya da bir ağ dosya sisteminde başarısız olabilir. Sonucu yok sayılırsa program diske hiç ulaşmamış bir dosya için başarı bildirir. Geçersiz bir ad zaten <code>fopen</code>\'ı başarısız kılar.'),

    dict(kind='output', title='puts, fputs ve printf',
         q='Bu program ne yazdırır? (<code>n</code>\'nin değeri de yazdırılıyor.)',
         code=r'''#include <stdio.h>

int main(void)
{
    fputs("one", stdout);
    puts("two");
    fputs("three\n", stdout);
    putchar('[');
    int n = printf("four\n");
    printf("] n=%d\n", n);
    return 0;
}
''',
         answer='<pre>onetwo\nthree\n[four\n] n=5\n</pre><p><code>puts</code> dizginin ardına bir satır sonu ekler; <code>fputs</code> dizgiyi olduğu gibi yazar, bu yüzden "one" ile "two" aynı satıra düşer. <code>printf</code> yazdığı karakter sayısını döndürür: burada dört harf ve bir satır sonu, yani 5. Negatif bir değer hata anlamına gelirdi.</p>'),

    dict(kind='output', title='Sabit Boyutlu Kayıtlarda Konumlanmak',
         q='Program bir ikili dosyaya beş <code>int</code> kaydı yazıyor ve sonra geri okuyor. Ne yazdırır? (<code>sizeof(int)</code> yalnızca hesaplamalarda kullanıldığı için çıktı her platformda aynıdır.)',
         code=r'''#include <stdio.h>

int main(void)
{
    int data[5] = { 10, 20, 30, 40, 50 }, buf[4], one;
    FILE *f = fopen("q26.dat", "wb+");
    if (f == NULL) return 1;

    printf("%zu\n", fwrite(data, sizeof(int), 5, f));
    fseek(f, 0, SEEK_END);
    printf("%ld records\n", ftell(f) / (long)sizeof(int));
    fseek(f, 2 * (long)sizeof(int), SEEK_SET);
    if (fread(&one, sizeof one, 1, f) == 1)
        printf("record 2 = %d\n", one);
    fseek(f, 3 * (long)sizeof(int), SEEK_SET);
    size_t got = fread(buf, sizeof(int), 4, f);
    printf("asked 4, got %zu, eof=%d\n", got, feof(f) != 0);
    fclose(f);
    remove("q26.dat");
    return 0;
}
''',
         answer='<pre>5\n5 records\nrecord 2 = 30\nasked 4, got 2, eof=1\n</pre><p><code>fwrite</code> yazılan öğe sayısını döndürür: 5. Sona gidip konumu kayıt boyutuna bölmek kayıt sayısını verir. Her kayıt aynı boyutta olduğundan n numaralı kayıt <code>n * sizeof(int)</code> konumunda başlar; program 0 ve 1\'i okumadan doğrudan 2 numaralı kayda atlar. 3 numaralı kayıttan sonra yalnızca iki kayıt kalır; <code>fread</code> kısa bir sayı, 2 öğe döndürür ve dosya sonu göstergesi ayarlanır.</p>'),

    dict(kind='output', title='Sınırlı Bir Tarama Kümesi',
         q='<code>sscanf</code> doldurduğu alan sayısını döndürür. Bu program ne yazdırır?',
         code=r'''#include <stdio.h>

int main(void)
{
    const char *lines[] = { "1,Ada,95.5", "bad line",
                            "5,Linus,not-a-number",
                            "7,Bartholomew,80" };
    for (int i = 0; i < 4; i++) {
        int id = 0;
        char name[8] = "";
        double score = 0.0;
        int n = sscanf(lines[i], "%d,%7[^,],%lf", &id, name, &score);
        printf("%d: %d [%s] %.1f\n", n, id, name, score);
    }
    return 0;
}
''',
         answer='<pre>3: 1 [Ada] 95.5\n0: 0 [] 0.0\n2: 5 [Linus] 0.0\n2: 7 [Barthol] 0.0\n</pre><p><code>%7[^,]</code> virgül olmayan en çok yedi karakter okur; bu yüzden <code>name[8]</code>\'i asla taşıramaz. İyi bir satır üç alanı da doldurur. "bad line" bir sayıyla başlamadığı için hiçbir alan dolmaz. "not-a-number" için kimlik ve ad başarılı olur ama double başarısız olur; sonuç 2\'dir. "Bartholomew" yedi karakterde kesilir; sonraki girdi karakteri beklenen virgül değil "o" olduğundan puan da okunmaz. Dönüş değerini her zaman gereken alan sayısıyla karşılaştırın.</p>'),

    dict(kind='classic', title='Tamponlama ve Boşaltma',
         q='Üç tamponlama kipini, varsayılan olarak hangi akışın hangisini kullandığını sayın ve bir programın <code>fflush</code> çağırması gereken (ya da çağırmazsa çıktı kaybedeceği) iki durumu anlatın.',
         answer='<p><b>Tam tamponlu</b>: veri tampon dolduğunda yazılır; dosyalar için ve bir dosyaya ya da boruya yönlendirilen <code>stdout</code> için varsayılandır. <b>Satır tamponlu</b>: her satır sonunda yazılır; uçbirime bağlı <code>stdout</code>. <b>Tamponsuz</b>: hemen yazılır; <code>stderr</code>.</p><p>1. Satır sonu olmayan bir istem, <code>printf("Name: ");</code>, program girdi beklerken tamponda kalabilir ve kullanıcı hiçbir şey görmez; okumadan önce <code>fflush(stdout)</code> bunu çözer.</p><p>2. Program çökerse tamponda kalan her şey kaybolur; bölütleme hatasından önceki son <code>printf</code> hiç görünmeyebilir ve printf ile hata ayıklamayı yanıltır. Riskli bir adımdan önce boşaltın (ya da tanı iletilerini <code>stderr</code>\'e yazın). Benzer bir durum: başka bir sürecin borudan okuduğu çıktı, boşaltılmazsa ancak tampon dolunca ulaşır. <code>fflush(NULL)</code> bütün çıkış akışlarını boşaltır; <code>setvbuf</code> kipi değiştirir.</p>'),

    dict(kind='classic', title='Dosyada Ham Yapılar',
         q='Bir program kayıtlarını <code>fwrite(&amp;r, sizeof r, 1, f)</code> ile saklıyor; <code>Record</code> <code>{ int id; char name[32]; double score; }</code> biçiminde. Yazarın makinesinde çalışıyor. Dosya başka bir makinede ya da başka bir derleyiciyle okunduğunda neyin bozulabileceğini söyleyin ve bunun yerine ne yapılacağını anlatın. Bu biçimin iyi yaptığı şey nedir?',
         answer='<p>Baytlar standardın sabitlemediği üç kararı içerir: <code>int</code>\'in (ve bütün kaydın) boyutu, bayt sırası (küçük ya da büyük sonlu) ve derleyicinin <code>name</code> ile <code>score</code> arasına koyduğu, içeriği de belirtilmemiş dolgu. Başka bir mimari ya da derleyici bunların herhangi birinde farklı davranıp anlamsız veri okuyabilir.</p><p>Bunun yerine alan alan, tanımlı bir biçimde serileştirin: belirli bir sırayla bayt bayt yazılan sabit genişlikli tamsayılar (<code>uint32_t</code>), uzunluğu açıkça yazılan dizgiler, üzerinde anlaşılmış bir gösterimde kayan noktalı değerler ya da doğrudan CSV gibi bir metin biçimi.</p><p>Sabit boyutlu kayıtların gücü doğrudan erişimdir: n numaralı kayıt <code>n * sizeof(Record)</code> konumunda başlar; <code>fseek</code> öncesindeki hiçbir şeyi okumadan ona sabit zamanda ulaşır. Taşınabilir bir ikili biçim de her kayda kendi sabit boyutunu vererek bu özelliği koruyabilir.</p>'),
]
