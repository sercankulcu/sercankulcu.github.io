# -*- coding: utf-8 -*-
ICERIK = dict(
    excerpt='Bölüm 23 sunumu, Robotik ve Robot Görüsü: kinematik, denetim, konum kestirimi, SLAM, yol planlama, tarihçe ve komşu dersler.',
    gundem=['Kinematik', 'Denetim', 'Konum kestirimi', 'Robot görüsü', 'Yol planlama', 'Komşu dersler'],
    tanim=('Robotik, fiziksel dünyayı algılayıp onda <b>hareket eden makineleri</b> tasarlamayı ve denetlemeyi inceler. '
           'Ders algılama, konum kestirimi, planlama ve denetimi gürültülü ölçümler ve gerçek zaman kısıtı altında '
           'birleştirir; robot görüsü bu döngünün gözüdür.'),
    tarihce=[
        ('1961', 'İlk endüstriyel robot Unimate, General Motors fabrikasında çalışmaya başlar.'),
        ('1966', 'SRI\'da Shakey projesi başlar: algılayıp plan kuran ilk gezgin robot; A* bu proje için geliştirilir.'),
        ('1986', 'Brooks katmanlı (subsumption) mimariyi önerir: plan yerine doğrudan algı-eylem davranışları.'),
        ('1997', 'Sojourner gezgini Mars Pathfinder göreviyle Mars yüzeyinde dolaşır.'),
        ('2002', 'Roomba robot süpürge satışa çıkar; gezgin robotlar evlere girer.'),
        ('2005', 'Stanford\'un Stanley aracı DARPA Grand Challenge çöl yarışını sürücüsüz tamamlayıp kazanır.'),
    ],
    kavramlar=[
        ('Serbestlik derecesi', 'Robotun bağımsız hareket edebildiği eksen sayısı.'),
        ('Koordinat çerçevesi', 'Dünya, robot, kamera; aralarında dönüşüm matrisleri.'),
        ('İleri kinematik', 'Eklem açılarından uç noktanın konumunu bulmak.'),
        ('Ters kinematik', 'İstenen uç konumu için gereken eklem açılarını bulmak.'),
        ('PID denetim', 'Hatayı orantı, integral ve türevle düzelten geri besleme.'),
        ('Konum kestirimi', 'Kalman ve parçacık süzgeciyle gürültülü ölçümden konum.'),
        ('SLAM', 'Haritayı çıkarırken aynı anda haritadaki konumu bulmak.'),
        ('Yol planlama', 'A* (ızgarada arama) ya da RRT (rastgele büyüyen ağaç) ile engelsiz yol bulmak.'),
    ],
    akis=[('Algıla', 'kamera, lidar,\nIMU'), ('Konum\nkestir', 'süzgeç,\nSLAM'), ('Planla', 'yol ve\nyörünge'),
          ('Denetle', 'PID, motor\nkomutları'), ('Eyle', 'tekerlek,\neklemler')],
    akis_ornek=('<b>Örnek:</b> Bir depo robotu lidar ve kamerayla çevresini tarar, haritadaki konumunu parçacık '
                'süzgeciyle kestirir, A* ile raflar arasında yol planlar ve tekerlek hızlarını PID ile ayarlar. Döngü '
                'saniyede onlarca kez döner; her turda ölçüm planı düzeltir.'),
    onkosul_ek=[
        ('Fizik (mekanik)', 'kuvvet, tork, hız ve ivme: robot dinamiğinin dili', None),
        ('Mikroişlemciler', 'algılayıcı okuma, motor sürme ve gerçek zamanlı yazılım', '/teaching/microprocessors/'),
        ('C ile Programlama', 'gömülü denetim yazılımı çoğunlukla C/C++ ile yazılır', '/teaching/programming-with-c/'),
    ],
    ayrisma=[
        ('BG', 'Bilgisayarlı görü sahnede ne olduğunu anlar; robot görüsü görüntüyü konum ve hareket kararına dönüştürür.'),
        ('YZ', 'YZ planlamayı soyut durumlarda yapar; robotik aynı planı sürekli, gürültülü ve fiziksel bir dünyada uygular.'),
        ('PO', 'Pekiştirmeli öğrenme denetimi deneme yanılmayla öğrenir; robotik çoğunlukla model ve denetim kuramıyla tasarlar.'),
        ('GYZ', 'Gömülü YZ modeli küçük cihaza sığdırır; robotik o cihazı algılayıcı ve motorlarla bir döngüye bağlar.'),
    ],
    uygulamalar=[
        ('Endüstriyel kollar', 'Kaynak, boyama, montaj hatları.'),
        ('Depo robotları', 'Raf taşıma ve sipariş toplama.'),
        ('Otonom araçlar', 'Algılama, konum kestirimi ve planlama.'),
        ('Cerrahi robotlar', 'Cerrahın hareketini hassaslaştırmak.'),
        ('Gezegen keşfi', 'Mars gezginlerinin kendi kendine sürüşü.'),
        ('Ev robotları', 'Robot süpürgeler, çim biçme robotları.'),
    ],
    araclar=['ROS 2', 'Gazebo', 'MoveIt', 'OpenCV', 'Point Cloud Library', 'Webots'],
    veriler=['KITTI', 'TUM RGB-D', 'EuRoC MAV', 'nuScenes', 'YCB nesne seti'],
    araclar_not='Robotikte çoğu deneme önce <b>simülasyonda</b> yapılır; gerçek robota geçişte sürtünme, gürültü ve gecikme yeni sorunlar doğurur.',
    yanilgilar=[
        ('Robotik yalnızca mekanik ve elektroniktir.', 'Bugünkü robotların zorluğu çoğunlukla yazılımdadır: algılama, konum kestirimi ve planlama.'),
        ('İyi bir plan robotu hedefe götürür.', 'Tekerlek kayar, ölçüm gürültülüdür; plan ancak sürekli geri beslemeyle tutar.'),
        ('Simülasyonda çalışan gerçekte de çalışır.', 'Simülasyon ile gerçek arasındaki fark (sim-to-real) robotikte ayrı bir araştırma konusudur.'),
        ('Robot görüsü bilgisayarlı görüyle aynıdır.', 'Robot görüsü derinliği, nesnenin konum ve yönelimini ve gerçek zamanı öne çıkarır; sonucu bir harekettir.'),
    ],
    meslekler=['Robotik yazılım mühendisi', 'Denetim mühendisi', 'Algılama mühendisi', 'Otonom sürüş mühendisi', 'Mekatronik mühendisi'],
    sonra=('Robotik, görüyü, öğrenmeyi ve denetimi tek bir fiziksel sistemde buluşturur. Buradan pekiştirmeli öğrenmeyle '
           'hareket öğrenmeye, sürü robotlarla çok etmenli sistemlere ya da gömülü YZ ile cihaz üzerinde çıkarıma '
           'geçilebilir.'),
    kaynaklar=[
        'Siegwart, Nourbakhsh ve Scaramuzza, <em>Introduction to Autonomous Mobile Robots</em>, 2. baskı, MIT Press, 2011.',
        'Thrun, Burgard ve Fox, <em>Probabilistic Robotics</em>, MIT Press, 2005.',
        'Lynch ve Park, <em>Modern Robotics: Mechanics, Planning, and Control</em>, Cambridge University Press, 2017.',
        'Corke, <em>Robotics, Vision and Control</em>, 2. baskı, Springer, 2017.',
    ],
    islenenler=[
        'Konum ve yönelim: döndürme matrisleri, çerçeveler',
        'İleri kinematik ve Denavit-Hartenberg gösterimi',
        'Ters kinematik ve Jakobyen',
        'Robot dinamiği: kuvvet, tork, hareket denklemleri',
        'Geri besleme denetimi: PID ve kararlılık',
        'Yörünge üretimi ve kol denetimi',
        'Gezgin robot kinematiği ve odometri',
        'Algılayıcılar: kamera, lidar, IMU (ivme ve dönü ölçer), enkoder',
        'Olasılıksal konum kestirimi: Kalman süzgeci',
        'Parçacık süzgeci ve Monte Carlo konumlama',
        'Haritalama ve SLAM',
        'Hareket planlama: A*, olasılıksal yol haritası, RRT',
    ],
    beceriler=['ROS 2 ile düğüm ve konu yazmak', 'Gazebo\'da robot simülasyonu', 'MoveIt ile kol hareketi planlamak',
               'PID kazançlarını ayarlamak', 'Kalman süzgeciyle algılayıcı birleştirmek', 'OpenCV ile robot görüsü'],
    hazirlik=[
        ('Bir 2B noktayı döndürme matrisiyle başka bir çerçeveye taşıyabiliyor musun?', '@DC'),
        ('Hız, ivme ve torku bir örnekle açıklayabiliyor musun?', 'Fizikteki mekanik: Newton yasaları ve dönme hareketi'),
        ('Gauss dağılımında ortalama ve varyansın anlamını açıklayabiliyor musun?', '@OI'),
        ('C++ ya da Python\'da sınıf yazıp bir döngüde algılayıcı verisi işleyebiliyor musun?', 'C ile Programlama, ardından Python\'da sınıflara kısa bir giriş'),
    ],
    riskler=[
        ('İnsanla aynı alanda çarpışma', 'Kol robotları büyük kuvvet uygular; işbirlikçi robotlarda hız ve kuvvet sınırı, acil durdurma ve güvenlik alanı tasarımın parçasıdır.'),
        ('Algılayıcı arızası ve aldatma', 'Kirlenen lidar, kör noktadaki kamera ya da taklit GPS sinyali robotu kendinden emin biçimde yanlış konuma götürür.'),
        ('Otonom kazada sorumluluk', 'Uber\'in deneme aracının 2018\'de Arizona\'da bir yayayı öldürmesi gibi kazalarda sorumluluğun üretici, işletmeci ve sürücü arasında nasıl bölüneceği tartışılır.'),
        ('Gözetim ve silahlanma', 'Kameralı gezgin robotlar ve dronlar özel alanı izlemeye açar; otonom silahlar ayrı bir uluslararası tartışma konusudur.'),
    ],
)
