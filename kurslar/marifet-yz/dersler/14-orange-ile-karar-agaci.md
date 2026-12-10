---
id: 14-orange-ile-karar-agaci
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "Orange ile karar ağacı"
alt_baslik: "Orange ile Karar Ağacı Uygulaması"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g2s7". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Piknik ve iris için karar ağaçları ile Predictions tablosu içeren Orange iş akışı (.ows) + yanlış tahminler üzerine kısa not."
kazanimlar:
  - "Karar ağacının “en çok eleyen soruyu önce sorma” mantığını açıklar."
  - "Orange’da Tree widget’ı ile model eğitir ve Tree Viewer ile ağacı yorumlar."
  - "Predictions ile tahminleri gerçek değerlerle karşılaştırır; hangi sınıfların karıştığını bulur."
  - "Sınıflandırma modellerinin okulda doğru ve yanlış kullanımlarını ayırt eder."
akis:
  - sure: "0–10"
    ad: "Fişsiz karar ağacı"
    amac: "“Aklımdaki hayvanı bul” oyunu gibi: Piknik tablosu (14 gün). “Tek soru sorabilsek hangisini sorardık?” Herkes kâğıda kendi ağacını çizer."
  - sure: "10–20"
    ad: "Orange’da piknik ağacı"
    amac: "File (piknik.csv) → Tree → Tree Viewer. Orange’ın ağacı kâğıttakiyle aynı mı? Hangi sütun hiç kullanılmadı?"
  - sure: "20–35"
    ad: "İris ağacı"
    amac: "File (iris) → Tree → Tree Viewer. Kök soru: taç yaprak boyu 1,9 cm’den kısa mı? Çanak yaprak ölçüleri neden üstte yok?"
  - sure: "35–45"
    ad: "Tahmin"
    amac: "Tree → Predictions; File → Predictions. Gerçek tür ile tahmin yan yana: 150 çiçekten 147’si doğru; yanlışlar versicolor ile virginica arasında."
  - sure: "45–50"
    ad: "Etik"
    amac: "Model öğrencileri etiketlerse ne olur? Çiçek türünü ayırmak doğru kullanım; öğrenci başarısını tahmin etmek değil. Karar her zaman öğretmendedir."
dosyalar:
  - ad: "Veri seti: Piknik kararı"
    yol: "dosyalar/piknik.csv"
    aciklama: "Karar ağacını elle ve Orange’da kurmak için klasik küçük veri seti (hava, sıcaklık, nem, rüzgâr → piknik)."
kapanis:
  - "Bugünkü ürününüz: Piknik ve iris için karar ağaçları ile Predictions tablosu içeren Orange iş akışı (.ows) + yanlış tahminler üzerine kısa not."
  - "Karar ağacının “en çok eleyen soruyu önce sorma” mantığını açıklar."
  - "Orange’da Tree widget’ı ile model eğitir ve Tree Viewer ile ağacı yorumlar."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Karar ağacı “Aklımdaki hayvanı bul” oyunu gibi çalışır: En çok eleyen soruyu önce sorar, cevaba göre dallanır. Önce kâğıt üzerinde 14 günlük “piknik” tablosuyla elle ağaç kurulur, sonra Orange’da aynı veriyle ve iris çiçekleriyle ağaç eğitilir. Predictions…"
---
# Fişsiz karar ağacı

YAP: Piknik tablosunu dağıtın.
NOT: 📌 Basit örnekler: *Karar ağacı* – “Aklımdaki hayvanı bul” oyunu: “Uçar mı?” gibi en çok eleyen soru önce sorulur. *Kök, dal, yaprak* – ilk soru, cevaplar, son karar. · 📌 Piknik ağacının beklenen yapısı: Kök = hava. Bulutlu → evet. Güneşli → nem (yüksek → hayır, normal → evet). Yağmurlu → rüzgâr (var → hayır, yok → evet). Sıcaklık sütunu ağaçta yer almaz – “her özellik işe yaramaz” mesajı. · 📌 Piknik verisinde Tree ayarları değişir (Induce binary tree kapalı, Min. number of instances in leaves = 1, Do not split subsets smaller than = 2); çünkü varsayılan ayarlar 14 satırlık küçük veride bölme yapmaz. İris için varsayılan ayarlar kullanılır. · 📌 İris ağacı (eğitmen için referans; Orange 3.41, Tree varsayılan ayarları): Kök petal length ≤ 1.9 → 50 setosa. Ardından petal width ≤ 1.7: 54 çiçeğin 49’u versicolor; öteki 46 çiçeğin 45’i virginica. Ağaç birkaç küçük dal daha açar. Predictions’ta 150 çiçekten 147’si doğru (CA ≈ 0,98); 3 yanlışın hepsi versicolor ile virginica arasındadır. · 📌 Bu başarı, modelin eğitimde gördüğü çiçeklerle ölçüldü; yeni çiçeklerde biraz düşük olabilir. Teachable Machine dersindeki “hiç görmediği el hareketleriyle sınav” fikrinin aynısıdır. · 📌 Etik: Çiçek türünü ayırmak doğru kullanımdır; öğrencinin başarısını ya da davranışını tahmin edip etiketlemek değildir. Etiketlenen öğrenci kendini o etikete göre görebilir; yanlış tahminin bedelini gerçek bir öğrenci öder. Karar her zaman öğretmendedir.

## Pikniğe gidilip gidilmeyeceğini en iyi ayıran ilk soru sizce hangisi?

```etkinlik
tur: oylama
soru: "Pikniğe gidilip gidilmeyeceğini en iyi ayıran ilk soru sizce hangisi?"
secenekler:
  - "Hava"
  - "Sıcaklık"
  - "Nem"
  - "Rüzgâr"
```

SÖYLE: “Aklımdaki hayvanı bul” oyununu bilirsiniz. İlk soruyu akıllıca seçersiniz: “Uçar mı?” Bir soruda hayvanların yarısını elersiniz. Karar ağacı tam olarak böyle çalışır.
SOR: On dört gün var; her gün pikniğe gidilip gidilmediği yazıyor. Tek bir soru sorma hakkınız olsa hangisini sorardınız? Hava mı, sıcaklık mı, nem mi, rüzgâr mı?
NOT: Orange’ın ağacında kök “hava” çıkar; sıcaklık ağaçta yer almaz.

## “Aklımdaki hayvanı bul” oyunu
ETİKET: KARAR AĞACI
- Önce **en çok eleyen** soruyu sorarız: “Uçar mı?”
- En üstteki soru **kök**, cevaplar **dallar**, en uçtaki kararlar **yapraklar**.
- Her ipucu işe yaramaz; bazı sütunlar ağaçta hiç yer almaz.
> **PİKNİK AĞACI** Kök: Hava. Bulutlu → git. Güneşli → nem. Yağmurlu → rüzgâr. Sıcaklık ağaçta yok.
GÖRSEL: gorsel/karar-agaci.svg | Kök, dallar ve yapraklar
SÖYLE: Kâğıda bir ağaç çizin: ilk soru en üstte, cevaplara göre dallar, en uçta karar.

# Orange’da piknik ağacı

SÖYLE: Şimdi aynı veriyi Orange’a verin: File, Tree, Tree Viewer. Veri küçük olduğu için Tree ayarlarını ekrandaki gibi değiştirin.
SÖYLE: Orange’ın ağacı sizin kâğıttaki ağacınızla aynı mı? Hangi sütun ağaçta hiç yok? Demek ki her ipucu işe yaramıyor.

# İris ağacı

SÖYLE: 3. bölüme geçiyoruz: İris ağacı.

## Orange çiçekleri nasıl ayırdı?
ETİKET: İRİS AĞACI
- File (iris) → **Tree** → **Tree Viewer**.
- Kök soru: Taç yaprak boyu 1,9 cm’den kısa mı? Evet → setosa.
- Sonra: Taç yaprak eni 1,7 cm’den dar mı? → versicolor ya da virginica.
> **SORU** Çanak yaprak ölçüleri neden ağacın üst sıralarında yok?
GÖRSEL: gorsel/iris-agaci.svg | İris karar ağacı
SÖYLE: Şimdi iris çiçeklerine dönün. File’dan sonra Tree, sonra Tree Viewer ekleyin; ayarlara dokunmayın.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Orange Data Mining](https://orangedatamining.com): Görsel programlama (widget) ile veri analizi ve makine öğrenmesi. Bilgisayara kurulur (Windows/macOS/Linux).…
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
- [Kaynak kitap: Yapay Zekâ ve Makine Öğrenmesi 11-12 (MEB)](https://meslek.meb.gov.tr/upload/dersmateryali/pdf/YAPAY%20ZEK%C3%82%20VE%20MAK%C4%B0NE%20%C3%96%C4%9ERENMES%C4%B0%2011-12%20(Bili%C5%9Fim%20Teknolojileri).pdf): MEB Mesleki ve Teknik Eğitim Genel Müdürlüğü ders materyali (Bilişim Teknolojileri). 2. Öğrenme Birimi:…
SÖYLE: En üstteki soruya bakın: Taç yaprak boyu 1,9 santimetreden kısa mı? Evet ise setosa. Tek soruda 50 çiçek ayrıldı.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. **Piknik:** yeni kanvas → File → `piknik.csv` → `piknik` sütununun Role’ü **target** → Apply.
2. File → **Tree** (Model grubu). Veri çok küçük olduğu için Tree ayarlarında: **Induce binary tree** işaretini kaldırın; **Min. number of instances in leaves** = 1; **Do not split subsets smaller than** = 2 → Apply.
3. Tree → **Tree Viewer**. En üstteki soru (kök) hangi değişken? Kâğıttaki ağacınızla aynı mı?
4. **İris:** Önceki dersin .ows dosyasını açın → File (iris) → **Tree** (ayarlara dokunmayın) → **Tree Viewer**.
> **Ürün** Piknik ve iris için karar ağaçları ile Predictions tablosu içeren Orange iş akışı (.ows) + yanlış tahminler üzerine kısa not.
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. Tree Viewer’da en üstteki soru (kök) hangi ölçü? İkinci soru hangisi? Çanak yaprak (sepal) ölçüleri ağacın neresinde?
2. **Predictions:** Tree → **Predictions**; File’ı da Predictions’a bağlayın. Tabloda gerçek tür (`iris`) ile tahmin yan yana görünür; alttaki **CA** değeri doğru tahmin oranıdır.
3. Yanlış tahminleri bulun: Sütun başlığına tıklayarak sıralayın. Hangi türler karışmış? Setosa hiç karıştı mı?
4. Tartışın: Aynı yöntemle öğrencilerin başarısını tahmin eden bir model kurulsa ne olur?
SÖYLE: İkinci soru: Taç yaprak eni 1,7 santimetreden dar mı? Dar olanların çoğu versicolor, geniş olanların çoğu virginica.

## İstem: Karar ağacını sade dille açıkla
ARAÇ: ChatGPT / Gemini

```istem
Orange’da iris veri setiyle bir karar ağacı eğittim. Tree Viewer’da kök soru "petal length ≤ 1.9" (evet → setosa), ikinci soru "petal width ≤ 1.7" (evet → çoğu versicolor, hayır → çoğu virginica). Bu ağacın nasıl karar verdiğini öğretmenlere 5 sade cümleyle açıkla; çanak yaprak ölçülerinin neden üstte olmadığını da yorumla.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Yanlışları yorumla
ARAÇ: ChatGPT / Gemini

```istem
Karar ağacım 150 iris çiçeğinden 147’sini doğru tahmin etti. Yanlışların hepsi versicolor ile virginica arasında; setosa hiç karışmadı. Bunun nedenini sade dille açıkla ve modeli iyileştirmek için veri açısından 2 öneri ver.
```

SÖYLE: Çanak yaprak ölçüleri neden üstte yok? Çünkü türleri taç yaprak kadar iyi ayırmıyorlar. Her ipucu işe yaramaz.

## İstem: Etik tartışma
ARAÇ: ChatGPT / Gemini

```istem
Okulda öğrencilerin çalışma alışkanlıklarından "Destek Gerekli" tahmini yapan bir model kullanılması önerildi. KVKK, MEB YZ etik ilkeleri (insan merkezlilik, şeffaflık, hesap verebilirlik, ayrımcılık yasağı) ve etiketlemenin öğrenci üzerindeki etkisi açısından 3 risk ve her biri için bir önlem yaz. Nihai kararın kimde olması gerektiğini belirt.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

# Tahmin

SÖYLE: 4. bölüme geçiyoruz: Tahmin.

## Sizce iris modelinde hangi türler birbirine karışır?

```etkinlik
tur: yoklama
soru: "Sizce iris modelinde hangi türler birbirine karışır?"
etiket: VAKA
secenekler:
  - "setosa ile versicolor"
  - "versicolor ile virginica"
  - "setosa ile virginica"
  - "Hiçbiri karışmaz"
dogru: 2
```

SÖYLE: Şimdi modelin cevaplarına bakalım. Tree’yi Predictions’a bağlayın, File’ı da Predictions’a bağlayın.
SÖYLE: Gerçek tür ile tahmin yan yana duruyor. 150 çiçekten 147’si doğru.

## Kaç doğru değil; hangileri yanlış?
ETİKET: TAHMİN
- Tree → **Predictions**; File → Predictions.
- Gerçek tür ile tahmin yan yana: 150 çiçekten 147’si doğru.
- Yanlışların hepsi versicolor ile virginica arasında; setosa hiç karışmadı.
> **NEDEN?** Birbirine benzeyen türler karışır; onlar için daha çok ve çeşitli örnek gerekir.
GÖRSEL: gorsel/orange-agac-akisi.svg | Orange’da karar ağacı akışı
SÖYLE: Kaç doğru değil, hangileri yanlış? Üç yanlışın hepsi versicolor ile virginica arasında; setosa hiç karışmadı.
SÖYLE: Neden? Birbirine benzeyen türler karışır. Onlar için daha çok ve çeşitli örnek gerekir; Teachable Machine’de gördüğümüzün aynısı.

# Etik

SÖYLE: 5. bölüme geçiyoruz: Etik.

## Aynı yöntemle öğrencileri “başarılı / destek gerekli” diye etiketleyen bir model kurulsa…

```etkinlik
tur: oylama
soru: "Aynı yöntemle öğrencileri “başarılı / destek gerekli” diye etiketleyen bir model kurulsa kullanılmalı mı?"
secenekler:
  - "Evet"
  - "Hayır"
  - "Yalnız öğretmen kararına destek olarak"
```

SOR: Son soru: Böyle bir model okulumuzda öğrencileri etiketlese ne olur?
YAP: 2–3 görüş alın.

## Model öğrencileri etiketlerse?
ETİKET: ETİK
- Etiketlenen öğrenci kendini o etikete göre görebilir.
- Yanlış tahminin bedelini gerçek bir öğrenci öder.
- **Karar her zaman öğretmendedir**; model yalnız yardımcıdır.
> **SINIR** Çiçek türünü ayırmak doğru kullanım; öğrenci başarısını tahmin etmek değil.
GÖRSEL: gorsel/etiket-etkisi.svg | Model öğrenciyi etiketlerse
SÖYLE: Etiketlenen öğrenci kendini o etikete göre görebilir. Yanlış tahminin bedelini gerçek bir öğrenci öder.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: Çiçek türünü ayırmak doğru kullanım; öğrenci başarısını tahmin etmek değil. Karar her zaman öğretmendedir, model yalnız yardımcıdır.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- Piknik ağacında kök düğüm hangi değişkendir ve neden?
- İris ağacının kök sorusu nedir?
- İris modelinde hangi türler karıştı, neden?
SOR: Piknik ağacında kök düğüm hangi değişkendir ve neden?
CEVAP: Hava; günleri en iyi ayıran, “Aklımdaki hayvanı bul” oyunundaki en akıllı ilk sorudur.
SOR: İris ağacının kök sorusu nedir?
CEVAP: Taç yaprak boyu 1,9 cm’den kısa mı? Evet ise çiçek setosadır.
SOR: İris modelinde hangi türler karıştı, neden?
CEVAP: Versicolor ile virginica; ölçüleri birbirine çok yakındır. Setosa ayrı durduğu için hiç karışmadı.
