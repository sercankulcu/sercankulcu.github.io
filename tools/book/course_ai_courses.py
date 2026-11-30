# -*- coding: utf-8 -*-
"""Yapay Zeka ve Veri Dersleri Rehberi kitabi: 40 bolum, 40 ders notu + terim sozlugu eki.

Ders sayfasinda Bolum 1 "## Ders Haritası", Bolum 40 "## Kapanış" basligi altindadir (kisim
degildir). Kitapta Bolum 1 icindekilerin en ustunde, Kisim I'den once (obur kitaplardaki ders
haritasi gibi); Bolum 40 son kisim olarak "Kısım VII · Kapanış" adiyla gelir.
"""
import notes_book

PREFACE = '''
<p>Yapay zekâ ve veri alanında tek bir ders yoktur; makine öğrenmesinden bilgisayarlı
görüye, veri madenciliğinden bilgi kuramına kadar birbirine dayanan, birbiriyle örtüşen ve
çoğu zaman aynı yöntemleri farklı sorular için kullanan onlarca ders vardır. Bu kitap,
seçmeli derslerini belirlemeden önce alanı bütün olarak görmek isteyen öğrenciler için bir
haritadır. Giresun Üniversitesi Bilgisayar Mühendisliği Bölümü'ndeki Yapay Zekâ ve Veri
Dersleri Rehberi'nin notlarından oluşur.</p>

<p>Kitap otuz sekiz dersi altı kısımda toplar; yedinci kısım tek bölümlük kapanıştır. __PARTS__ İlk bölüm alanın haritasını,
dersler arasındaki ilişki türlerini ve karşılaştırma ölçütlerini tanıtır; son bölüm bütün
dersleri yan yana koyar, sık karıştırılan çiftleri ayırır ve ilgi alanına göre yol haritaları
önerir.</p>

<p>Her ders bölümü aynı düzeni izler. Bölüm dersin sorduğu soruyla, kısa tarihçesiyle ve temel
kavramlarıyla açılır. Ardından dersin üç çekirdek fikri, elle izlenebilecek kadar küçük
çözümlü örneklerle anlatılır; <em>Sık yapılan hata</em> kutuları en yaygın yanılgıları
gösterir. Sonra dersin nasıl işlendiği, ön koşulları, komşu derslerle örtüştüğü ve ayrıştığı
noktalar, uygulama alanları, riskleri ve araçları gelir. Bölüm bir özet, cevaplarıyla birlikte
<em>Kendini Dene</em> soruları ve kaynakçayla kapanır. Kitabın sonundaki terim sözlüğü, her
İngilizce terim için notlarda kullanılan Türkçe karşılığı ve kısa tanımını verir.</p>

<p>Bu kitap derslerin yerine geçmez: her bölüm bir dersin ilk haftasında öğrenilenleri ve o
dersin haritadaki yerini anlatır. Dersleri derinlemesine öğrenmek için her bölümün sonundaki
kaynaklara başvurulmalıdır. Her bölümün sunumu ve sunumdaki etkileşimli örnek ders
sayfasındadır.</p>
'''

notes_book.setup(
    globals(),
    folder='ai_courses',
    course_page='ai-courses.md',
    # Bolum 1 (alanin haritasi): icindekilerin en ustunde, Kisim I'den once
    intro=[('notlar/Bolum_01_Alanin_Haritasi_Ders_Notu.html', 'harita')],
    title='Yapay Zekâ ve Veri Dersleri Rehberi',
    subtitle='Alanın Haritası, Dersler ve Yol Haritaları',
    output='ai_courses/Yapay-Zeka-ve-Veri-Dersleri-Rehberi.pdf',     # courses-pdfs/ altinda
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'Yapay zekâ ve veri alanındaki otuz sekiz dersi tanıtan ders kitabı: '
                      'dersin sorusu, çekirdek kavramları, komşu derslerle ilişkisi ve yol haritaları',
          '/Keywords': 'yapay zekâ, makine öğrenmesi, veri bilimi, derin öğrenme, ders rehberi, ders kitabı'},
    preface=PREFACE,
    colophon='''<p>Sunumlar, sunumlardaki etkileşimli örnekler ve terim sözlüğü o sayfadadır.</p>''',
)

notes_book.add_closing_part(COURSE, 'Kapanış')    # noqa: F821  (setup() tanimlar)
