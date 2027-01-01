# -*- coding: utf-8 -*-
ICERIK = dict(
    excerpt='Bölüm 37 sunumu, GPU Programlama ve Paralel Hesaplama: iş parçacığı modeli, bellek hiyerarşisi, paralel desenler, hızlanma, tarihçe ve komşu dersler.',
    gundem=['CPU ve GPU', 'İş parçacığı modeli', 'Bellek hiyerarşisi', 'Paralel desenler', 'Başarım ölçümü', 'Komşu dersler'],
    tanim=('GPU programlama, aynı işlemi binlerce veri öğesine aynı anda uygulayan <b>veri paralel</b> hesaplamayı '
           'inceler. Ders CUDA gibi bir model üzerinden iş parçacıklarını düzenlemeyi, bellek hiyerarşisini verimli '
           'kullanmayı ve hızlanmayı ölçmeyi öğretir; derin öğrenmeyi pratikte mümkün kılan da bu donanımdır.'),
    tarihce=[
        ('1966', 'Flynn bilgisayarları komut ve veri akışının tek ya da çok olmasına göre dörde ayırır: SISD, SIMD, MISD, MIMD.'),
        ('1967', 'Amdahl, sıralı kalan kısmın paralel hızlanmayı sınırladığını gösterir (Amdahl yasası).'),
        ('1999', 'NVIDIA GeForce 256, "GPU" adıyla piyasaya çıkar.'),
        ('2007', 'NVIDIA CUDA\'yı yayımlar: GPU, C benzeri bir dille genel amaçlı programlanabilir olur.'),
        ('2012', 'AlexNet iki GPU üzerinde eğitilip ImageNet\'i kazanır; GPU derin öğrenmenin motoru olur.'),
        ('2017', 'Volta mimarisi tensör çekirdeklerini getirir: matris çarpımına özel donanım birimleri.'),
    ],
    kavramlar=[
        ('SIMT ve warp', '32 iş parçacığı aynı komutu birlikte yürütür.'),
        ('İş parçacığı düzeni', 'Izgara (grid), blok ve iş parçacığı hiyerarşisi.'),
        ('Bellek hiyerarşisi', 'Yazmaç, paylaşılan bellek, global bellek.'),
        ('Birleşik erişim', 'Komşu iş parçacıkları komşu adreslere erişmeli.'),
        ('Eşzamanlama', 'Bariyer ve atomik işlemlerle yarış durumunu önlemek.'),
        ('Amdahl yasası', 'Sıralı kalan kısım hızlanmanın üst sınırını koyar.'),
        ('Doluluk', 'GPU\'yu meşgul tutacak sayıda iş parçacığı hazır bulundurmak.'),
        ('Paralel desenler', 'Map (öğe öğe), indirgeme (tek sonuç), önek toplamı, stencil (komşular).'),
    ],
    akis=[('Paralellik\nbul', 'veri paralel\ndöngüler'), ('Veriyi\naktar', 'CPU → GPU\nbelleği'),
          ('Çekirdeği\nbaşlat', 'ızgara, blok,\niş parçacığı'), ('Sonucu\ngetir', 'GPU → CPU'),
          ('Ölç ve\niyileştir', 'profil,\nbellek erişimi')],
    akis_ornek=('<b>Örnek:</b> İki milyon öğeli iki vektörü toplamak için her öğeye bir iş parçacığı atanır: '
                'diziler GPU belleğine kopyalanır, 256 iş parçacıklı bloklarla çekirdek (kernel) başlatılır ve sonuç geri alınır. '
                'Ölçüm çoğu zaman sürenin hesapta değil, veri kopyalamada geçtiğini gösterir.'),
    onkosul_ek=[
        ('C ile Programlama', 'işaretçiler, diziler ve bellek ayırma: CUDA C\'nin temeli', '/teaching/programming-with-c/'),
        ('İşletim Sistemleri', 'iş parçacıkları, eşzamanlama ve yarış durumu', '/teaching/operating-systems/'),
        ('Mikroişlemciler', 'yazmaç, önbellek ve bellek hiyerarşisi', '/teaching/microprocessors/'),
    ],
    ayrisma=[
        ('DO', 'Derin öğrenme GPU\'yu hazır kütüphanelerle kullanır; bu ders o kütüphanelerin altındaki programları yazar ve bellek erişimini düzenler.'),
        ('BV', 'Büyük veri sistemleri işi çok sayıda makineye dağıtır; bu ders tek bir cihazdaki binlerce çekirdeği verimli kullanır.'),
        ('BGR', 'Bilgisayar grafiği GPU\'yu gölgelendiricilerle görüntü çizmek için programlar; bu ders onu genel amaçlı hesap için kullanır.'),
        ('GYZ', 'Gömülü YZ az güçle yetinmeyi öğretir; bu ders büyük hızlandırıcılardan en yüksek başarımı almayı öğretir.'),
    ],
    uygulamalar=[
        ('Derin öğrenme', 'Matris çarpımı ve evrişim tensör çekirdeklerinde.'),
        ('Bilimsel simülasyon', 'Akışkanlar, iklim ve moleküler dinamik.'),
        ('Görüntü ve video', 'Gerçek zamanlı süzgeçler, kodlama ve çözme.'),
        ('Finans', 'Monte Carlo ile risk ve fiyatlama hesabı.'),
        ('Biyoenformatik', 'Dizi hizalama ve protein yapısı hesapları.'),
        ('Veri analitiği', 'GPU üzerinde tablo ve veri tabanı işlemleri.'),
    ],
    araclar=['CUDA', 'OpenCL', 'OpenMP', 'MPI', 'Numba', 'CuPy', 'NVIDIA Nsight'],
    veri_baslik='Klasik örnek problemler',
    veriler=['Vektör toplama', 'Matris çarpımı', 'Paralel indirgeme', 'Önek toplamı (tarama)', 'Histogram', 'N-cisim simülasyonu'],
    araclar_not='Ölçüt <b>hızlanmadır</b>: aynı problemin sıralı CPU sürümü ile paralel GPU sürümü aynı girdide karşılaştırılır.',
    yanilgilar=[
        ('GPU her programı hızlandırır.', 'Yalnız çok sayıda bağımsız ve benzer işlem içeren kısımlar hızlanır; dallanan ve sıralı kısımlar hızlanmaz.'),
        ('Çekirdek sayısı iki katına çıkınca süre yarıya iner.', 'Amdahl yasası: sıralı kalan kısım, elde edilebilecek hızlanmanın üst sınırını belirler.'),
        ('En pahalı iş hesaptır.', 'Çoğu GPU programında darboğaz bellek bant genişliği ve CPU ile GPU arasındaki veri aktarımıdır.'),
        ('Paralel programlama yalnız derin öğrenme içindir.', 'Simülasyon, grafik ve bilimsel hesap GPU\'yu derin öğrenmeden önce de kullanıyordu.'),
    ],
    meslekler=['GPU yazılım mühendisi', 'Yüksek başarımlı hesaplama (HPC) uzmanı', 'MÖ altyapı mühendisi',
               'Oyun ve grafik motoru geliştiricisi', 'Bilimsel hesaplama araştırmacısı'],
    sonra=('GPU programlama, derin öğrenmenin ve grafiğin altındaki motoru açar. Buradan dağıtık eğitim, derleyiciler '
           've hızlandırıcı tasarımı gibi sistem konularına ya da büyük veri sistemleri ve gömülü YZ gibi rehberdeki '
           'komşu derslere geçilebilir.'),
    kaynaklar=[
        'Kirk, Hwu ve El Hajj, <em>Programming Massively Parallel Processors</em>, 4. baskı, Morgan Kaufmann, 2022.',
        'Sanders ve Kandrot, <em>CUDA by Example</em>, Addison-Wesley, 2010.',
        'Hennessy ve Patterson, <em>Computer Architecture: A Quantitative Approach</em>, 6. baskı, Morgan Kaufmann, 2017.',
        'Amdahl, "Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities", <em>AFIPS Conference Proceedings</em> 30, 1967.',
    ],
    islenenler=[
        'Paralel mimariler: Flynn sınıflaması, CPU ve GPU',
        'CUDA modeli: ızgara, blok ve iş parçacığı',
        'Bellek hiyerarşisi ve CPU-GPU veri aktarımı',
        'Birleşik erişim ve paylaşılan bellek',
        'Warp yürütmesi, dallanma ayrışması, doluluk',
        'Eşzamanlama, atomik işlemler ve yarış durumu',
        'Paralel desenler: indirgeme ve önek toplamı',
        'Stencil, histogram ve seyrek matris işlemleri',
        'Döşemeli matris çarpımı ve tensör çekirdekleri',
        'Akışlar, asenkron kopyalama ve çoklu GPU',
        'Profil çıkarma: Nsight ve roofline modeli',
        'CPU\'da OpenMP, kümelerde MPI',
    ],
    beceriler=['CUDA C çekirdeği yazmak', 'Nsight ile darboğaz bulmak', 'Python\'da Numba ve CuPy', 'OpenMP ile CPU paralelliği', 'hızlanmayı doğru ölçmek'],
    hazirlik=[
        ('C\'de işaretçi ve malloc ile dinamik bir diziyi yönetebiliyor musun?', 'C ile Programlama dersi'),
        ('Aynı değişkene yazan iki iş parçacığında yarışı açıklayabiliyor musun?', 'İşletim sistemlerindeki iş parçacığı ve eşzamanlama'),
        ('Önbellek ile ana bellek arasındaki hız farkını açıklayabiliyor musun?', 'Mikroişlemciler ya da bilgisayar mimarisi dersi'),
        ('İki matrisin çarpımını iç içe döngülerle yazabiliyor musun?', '@DC'),
    ],
    riskler=[
        ('Şişirilmiş hızlanma', 'Veri aktarımını dışarıda bırakmak ya da zayıf bir CPU sürümüyle kıyaslamak, hızlanmayı olduğundan büyük gösterir.'),
        ('Sessiz yarış hataları', 'Eşzamanlaması eksik bir çekirdek çoğu çalıştırmada doğru, bazen yanlış sonuç verir; hata zor yakalanır.'),
        ('Kayan nokta farkları', 'Paralel toplamada işlem sırası değişir; sonuçlar CPU\'dakinden ve çalıştırmadan çalıştırmaya biraz farklı çıkar.'),
        ('Enerji ve maliyet', 'Büyük modelleri eğiten GPU kümeleri çok elektrik tüketir; verimsiz kod bu bedeli boşuna büyütür.'),
    ],
)
