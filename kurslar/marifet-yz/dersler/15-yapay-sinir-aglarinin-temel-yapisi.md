---
id: 15-yapay-sinir-aglarinin-temel-yapisi
modul: "M5 · Derin Öğrenme, Yapay Sinir Ağları ve STEM"
baslik: "Yapay sinir ağlarının temel yapısı"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g2s8". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Simülasyon gözlemi: Tahminin hangi turda doğruya döndüğü ve hata değerinin nasıl azaldığı (Fikir Panosu)."
kazanimlar:
  - "Yapay zekâ, makine öğrenmesi ve derin öğrenme arasındaki ilişkiyi bir örnekle açıklar."
  - "Bir görüntü sınıflandırma modelinin eğitim aşamalarını (veri toplama, ağ kurma, katmanlarda özellik öğrenme) sıralar."
  - "Modelin tahmin et, karşılaştır, hatayı hesapla, ağırlıkları güncelle döngüsüyle öğrendiğini simülasyonda gözlemler."
  - "Temel kavramları (veri seti, etiket, epoch, kayıp, doğruluk, çıkarım vb.) eğitim döngüsündeki yerleriyle açıklar."
  - "Eğitim, doğrulama ve test verisinin görevini ayırt eder."
akis:
  - sure: "0–5"
    ad: "Üç kavram"
    amac: "Tahmin: Telefonun fotoğraflardaki yüzleri tanıması hangisine örnektir? Yapay zekâ ⊃ makine öğrenmesi ⊃ derin öğrenme."
  - sure: "5–10"
    ad: "Kedi mi, köpek mi?"
    amac: "Tahmin: Bilgisayar kediyi köpekten nasıl ayırır? Çocuk benzetmesi: etiketli örnekler → özellikler → yeni örnekte tahmin."
  - sure: "10–20"
    ad: "Model nasıl eğitilir?"
    amac: "Üç aşama: veri toplama (veri seti, etiket, sınıf) → yapay sinir ağı (girdi, gizli ve çıktı katmanları) → katmanlar ne öğreniyor (kenar → parça → karar)."
  - sure: "20–33"
    ad: "Hata yaparak öğrenme"
    amac: "Tahmin et → karşılaştır → hatayı hesapla → ağırlıkları güncelle. Herkes simülasyonda modeli tur tur eğitir; hata değerinin (loss) düşüşünü izler."
  - sure: "33–40"
    ad: "Temel kavramlar"
    amac: "12 kavram tek bir eğitim döngüsü üzerinde: veri seti, etiket, nöron, katman, ağırlık, eğitim, epoch, kayıp, doğruluk, öğrenme hızı, tahmin, çıkarım."
  - sure: "40–47"
    ad: "Eğitim ve test"
    amac: "2.000 fotoğraf: %80 eğitim (1.600), %10 doğrulama (200), %10 test (200). Başarı, modelin hiç görmediği fotoğraflarla ölçülür."
  - sure: "47–50"
    ad: "Toparlama"
    amac: "Dört cümlelik özet. Sonraki ders: Bir sinir ağını Colab’da kendimiz eğitiyoruz."
dosyalar:
  - ad: "Hata yaparak öğrenme (temsilî simülasyon)"
    yol: "dosyalar/sinir-agi-egitimi/index.html"
    aciklama: "Sinir ağlarına giriş dersi için: Kedi ya da köpek fotoğrafı seçilir, Modeli eğit (+1 Epoch) düğmesiyle model tur tur…"
kapanis:
  - "Bugünkü ürününüz: Simülasyon gözlemi: Tahminin hangi turda doğruya döndüğü ve hata değerinin nasıl azaldığı (Fikir Panosu)."
  - "Yapay zekâ, makine öğrenmesi ve derin öğrenme arasındaki ilişkiyi bir örnekle açıklar."
  - "Bir görüntü sınıflandırma modelinin eğitim aşamalarını (veri toplama, ağ kurma, katmanlarda özellik öğrenme) sıralar."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Yapay zekâ, makine öğrenmesi ve derin öğrenme arasındaki ilişkiyle başlanır. Bilgisayarın kediyi köpekten nasıl ayırdığı, bir çocuğun etiketli örneklerden öğrenmesine benzetilerek anlatılır. Model eğitiminin üç aşaması (veri toplama, yapay sinir ağı,…"
---
# Üç kavram

YAP: Tahmin sorusunu açın; sonuçları yorumlamadan “Üç kavram” görseline geçin.
NOT: 📌 Temel seviye: Terimleri ezberletmeyin; her birini eğitim döngüsündeki yeriyle tek cümlede açıklayın. Geri yayılım, gradyan, aktivasyon fonksiyonu gibi ayrıntılara girmeyin; “hatasına bakıp ağırlıkları biraz düzeltir” yeterlidir. · 📌 Çocuk benzetmesi yalnızca başlangıç içindir: Yapay sinir ağı beyinden esinlenmiştir, beynin kopyası değildir. Ağ “anlamaz”; fotoğraftaki örüntüleri sayılarla yakalar. · 📌 Simülasyon temsilîdir: Tek bir fotoğraf ve önceden belirlenmiş bir kural kullanır; gerçek model eğitimi değildir. Gerçek eğitimde binlerce fotoğraf birlikte kullanılır ve sonuç her çalıştırmada biraz değişir. · 📌 Simülasyonda hata değeri önce hızlı, sonra yavaş azalır: Düzeltme hatanın büyüklüğüyle orantılıdır; hata küçüldükçe adım da küçülür. Öğrenme hızı (learning rate) bu adımın büyüklüğünü belirler. Tahmin 1. turda KEDİ’ye döner (%51). · 📌 “Katmanlar ne öğreniyor?” görseli evrişimli sinir ağlarının (CNN) sadeleştirilmiş gösterimidir: İlk katmanlar kenar ve çizgileri, ileri katmanlar kulak, göz gibi karmaşık özellikleri yakalar. Gerçek katmanlar ileride CNN Explainer ile incelenecek. · 📌 Veri seti uyarısı: Fotoğraflar tek tip olursa (ör. bütün köpekler parkta, bütün kediler evde çekilmişse) model hayvanı değil arka planı öğrenebilir. Etiketi yanlış fotoğraf da modele yanlış bilgi öğretir. · 📌 Simülasyon tarayıcıda çalışır; hesap ve kurulum gerekmez, telefonda da açılır. Açılmazsa slayttaki simülasyonu eğitmen ekranından birlikte izleyin.

## Sizce telefonun fotoğraflardaki yüzleri tanıması hangisine örnektir?

```etkinlik
tur: yoklama
soru: "Sizce telefonun fotoğraflardaki yüzleri tanıması hangisine örnektir?"
etiket: VAKA
secenekler:
  - "Yalnız yapay zekâ"
  - "Yalnız makine öğrenmesi"
  - "Yalnız derin öğrenme"
  - "Üçüne birden"
dogru: 4
```

SÖYLE: Üç kavram sık karıştırılıyor. Yapay zekâ en geniş halka: makinelerin zekâ gerektiren görevleri yapması. Kurallarla satranç oynayan bir program da yapay zekâdır.
SÖYLE: Makine öğrenmesi bunun içinde: Bilgisayar kuralı bizden almaz, verilerden öğrenir. Derin öğrenme en içte: Çok katmanlı yapay sinir ağlarıyla öğrenme.

## Yapay zekâ, makine öğrenmesi, derin öğrenme
ETİKET: ÜÇ KAVRAM

| Kavram | Tanım |
|---|---|
| Yapay zekâ | Makinelerin zekâ gerektiren görevleri gerçekleştirmesi |
| Makine öğrenmesi | Bilgisayarın verilerden öğrenmesi |
| Derin öğrenme | Bilgisayarın çok katmanlı yapay sinir ağlarıyla öğrenmesi |

> **AKILDA TUT** Her derin öğrenme uygulaması makine öğrenmesidir; her makine öğrenmesi uygulaması derin öğrenme değildir.
GÖRSEL: gorsel/sa-uc-kavram.svg | İç içe üç kavram
SÖYLE: Yani yüz tanıma üçüne birden örnektir. Her derin öğrenme uygulaması makine öğrenmesidir; ama her makine öğrenmesi uygulaması derin öğrenme değildir.

# Kedi mi, köpek mi?

YAP: Tahmin sorusunu açın, sonra görsele geçin.

## Sizce bilgisayar bir fotoğraftaki hayvanın kedi mi köpek mi olduğunu nasıl ayırt eder?

```etkinlik
tur: yoklama
soru: "Sizce bilgisayar bir fotoğraftaki hayvanın kedi mi köpek mi olduğunu nasıl ayırt eder?"
etiket: VAKA
secenekler:
  - "Programcının yazdığı kurallarla"
  - "Etiketli çok sayıda örnekten öğrenerek"
  - "İnternette aynı fotoğrafı arayarak"
  - "Fotoğrafın dosya adına bakarak"
dogru: 2
```

SÖYLE: Hiç kedi görmemiş bir çocuk düşünün. Ona farklı kediler gösterip “Bunlar kedi.” diyoruz; sonra köpekleri gösterip “Bunlar köpek.” diyoruz.
SÖYLE: Çocuk zamanla sivri kulağı, bıyığı, uzun burnu fark ediyor. Hiç görmediği bir hayvanla karşılaşınca bu özelliklerden tahmin ediyor.

## Bilgisayar kediyi köpekten nasıl ayırır?
ETİKET: KEDİ Mİ, KÖPEK Mİ?
- Hiç kedi görmemiş bir çocuğa farklı kediler gösterip “Bunlar kedi.” deriz; sonra köpekleri gösteririz.
- Çocuk zamanla kulak, burun, bıyık gibi **özellikleri** fark eder.
- Yeni bir hayvan gördüğünde öğrendiği özelliklerden **tahmin** eder.
> **BENZETME** Yapay sinir ağının öğrenmesi buna benzetilebilir: Kural yazılmaz, etiketli örneklerden öğrenilir.
GÖRSEL: gorsel/sa-cocuk-ogrenir.svg | Etiketli örneklerden öğrenme
SÖYLE: Yapay sinir ağının öğrenmesi buna benzetilebilir: Kimse “kulağı sivriyse kedidir” diye kural yazmaz; ağ etiketli örneklerden öğrenir. Ama unutmayalım: Ağ beyinden esinlenmiştir, beynin kopyası değildir.

# Model nasıl eğitilir?

SÖYLE: 3. bölüme geçiyoruz: Model nasıl eğitilir?.

## Önce veri: 1.000 kedi, 1.000 köpek
ETİKET: AŞAMA 1 · VERİ TOPLAMA

| Terim | Türkçesi | Anlamı |
|---|---|---|
| Dataset | Veri seti | Öğrenilecek fotoğrafların tamamı |
| Label | Etiket | Her fotoğrafın doğru cevabı |
| Class | Sınıf | Ayırt edilecek gruplar: kedi, köpek |

> **DİKKAT** Etiketi yanlış fotoğraf, modele yanlış bilgi öğretir.
GÖRSEL: gorsel/sa-veri-seti.svg | Etiketli veri seti
SÖYLE: Bir kedi–köpek modelini üç aşamada eğitiriz. Birinci aşama veri toplama: Örneğin 1.000 kedi ve 1.000 köpek fotoğrafı topluyor, her fotoğrafın hangi sınıfa ait olduğunu yazıyoruz.
SÖYLE: Fotoğrafların tamamına veri seti, her fotoğrafa yazılan doğru cevaba etiket, kedi ve köpek gruplarına sınıf diyoruz.

## Üç bölüm: girdi, gizli, çıktı
ETİKET: AŞAMA 2 · YAPAY SİNİR AĞI

| Katman | Görevi |
|---|---|
| Input Layer (girdi) | Veriyi alır |
| Hidden Layers (gizli) | Veriyi işler, özellik öğrenir |
| Output Layer (çıktı) | Tahmin sonucunu üretir |

> **ŞEKİLDE** Her yuvarlak bir yapay nöronu, her çizgi ağırlığı olan bir bağlantıyı temsil eder.
GÖRSEL: gorsel/sa-ag-yapisi.svg | Girdi, gizli ve çıktı katmanları
YAP: “Yapay sinir ağı” görseline geçin.
SÖYLE: İkinci aşama ağı kurmak. Girdi katmanı veriyi alır, gizli katmanlar veriyi işler ve özellik öğrenir, çıktı katmanı tahmini üretir. Şekildeki her yuvarlak bir yapay nöron, her çizgi ağırlığı olan bir bağlantı.

## Katmanlar ne öğreniyor?
ETİKET: AŞAMA 3 · KATMANLAR
- **Girdi:** Orijinal fotoğraf.
- **İlk katmanlar:** Kenar ve çizgiler.
- **İleri katmanlar:** Kulak, göz, bıyık gibi karmaşık özellikler.
- **Çıktı:** Sınıflandırma: KEDİ.
> **NOT** CNN mantığının sadeleştirilmiş gösterimi. Bu katmanları ileride CNN Explainer ile gerçekten inceleyeceğiz.
GÖRSEL: gorsel/sa-katmanlar.svg | Kenarlardan karara
YAP: “Katmanlar” görseline geçin.
SÖYLE: Üçüncü aşamada katmanların ne öğrendiğine bakalım: İlk katmanlar kenar ve çizgileri, ileri katmanlar kulak, göz, bıyık gibi parçaları yakalar; en sonda karar: KEDİ. Bu, sadeleştirilmiş bir gösterim; ileride CNN Explainer ile gerçek katmanlara bakacağız.

## Veri setindeki bütün köpek fotoğrafları parkta, bütün kedi fotoğrafları evde çekilmiş.…

```etkinlik
tur: yoklama
soru: "Veri setindeki bütün köpek fotoğrafları parkta, bütün kedi fotoğrafları evde çekilmiş. Model neyi öğrenebilir?"
etiket: VAKA
secenekler:
  - "Hayvanı değil, arka planı (çim mi, ev mi)"
  - "Kedi ile köpeği kusursuz ayırmayı"
  - "Hiçbir şey öğrenemez"
  - "Yalnız fotoğrafların boyutunu"
dogru: 1
```

YAP: Son soruyu açın: Bütün köpekler parkta, bütün kediler evde çekilmişse model neyi öğrenir?

# Hata yaparak öğrenme

YAP: Tahmin sorusunu açın, sonra “Hata yaparak öğrenme” görseline geçin.

## Sizce model bir kedi fotoğrafına “köpek %75” dediğinde eğitimde ne olur?

```etkinlik
tur: yoklama
soru: "Sizce model bir kedi fotoğrafına “köpek %75” dediğinde eğitimde ne olur?"
etiket: VAKA
secenekler:
  - "Hata hesaplanır, ağırlıklar biraz düzeltilir"
  - "Model o fotoğrafı siler"
  - "Model baştan kurulur"
  - "Hiçbir şey değişmez"
dogru: 1
```

SÖYLE: Model ilk turda kedi fotoğrafına “köpek yüzde 75” diyor. Tahmin gerçek etiketle karşılaştırılıyor: kedi. Hata hesaplanıyor: Loss 1,39. Sonra bağlantı ağırlıkları biraz güncelleniyor.

## Model nasıl düzelir?
ETİKET: HATA YAPARAK ÖĞRENME
- Model **tahmin** yapar: “Köpek %75.”
- Tahmin **gerçek etiketle** karşılaştırılır: KEDİ.
- **Hata** hesaplanır: Loss = 1,39.
- Bağlantı **ağırlıkları** biraz güncellenir; sonraki turda tahmin iyileşir.
> **EĞİTİM (TRAINING)** Bu döngünün tur tur tekrarına eğitim denir.
GÖRSEL: gorsel/sa-hata-ogrenme.svg | Her turda tahmin, karşılaştırma, hata, güncelleme
SÖYLE: Bir sonraki turda kedi olasılığı yüzde 51’e çıkıyor, hata 0,68’e iniyor. Bu döngünün tur tur tekrarına eğitim diyoruz.

## Modeli siz eğitin
ETİKET: SİMÜLASYON
- Etkileşimli: [Hata yaparak öğrenme simülasyonu](dosyalar/sinir-agi-egitimi/index.html)
YAP: Simülasyon slaytına geçin; katılımcılar sayfayı kendi cihazında açsın. 5 tur eğitip etiketi KÖPEK yaparak yeniden denesinler.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. [Hata yaparak öğrenme simülasyonu](dosyalar/sinir-agi-egitimi/index.html) sayfasını açın. Gerçek etiket: **KEDİ**.
2. **Epoch 0**’da modelin tahminine ve **Loss** değerine bakın: Tahmin doğru mu?
3. **Modeli eğit (+1 Epoch)** düğmesine 5 kez basın. Her turda dört adımın sırayla yandığını izleyin.
> **Ürün** Simülasyon gözlemi: Tahminin hangi turda doğruya döndüğü ve hata değerinin nasıl azaldığı (Fikir Panosu).
SÖYLE: Grafiğe bakın: Hata önce hızlı, sonra yavaş azalıyor. Çünkü düzeltme, hatanın büyüklüğüyle orantılı; hata küçüldükçe adım da küçülüyor.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. Tahmin hangi turda KEDİ’ye döndü? Loss her turda aynı miktarda mı azalıyor?
2. Gerçek etiketi **KÖPEK** yapın, modeli yeniden eğitin ve grafiği karşılaştırın.
3. Gözleminizi tek cümleyle Fikir Panosu’na yazın.
SÖYLE: Bu bir temsilî simülasyon; gerçek eğitimde binlerce fotoğraf birlikte kullanılır.

## Simülasyonda ne gözlemlediniz? (tek cümle)

```etkinlik
tur: pano
soru: "Simülasyonda ne gözlemlediniz? (tek cümle)"
```

YAP: Panoyu açın; birkaç gözlemi birlikte okuyun.
NOT: Tahmin hangi turda doğruya döndü, hata değeri nasıl azaldı? Birkaç gözlemi birlikte okuyun.

# Temel kavramlar

SÖYLE: 5. bölüme geçiyoruz: Temel kavramlar.

## Kavramlar tek bir döngüde
ETİKET: TEMEL KAVRAMLAR
- **Eğitimden önce:** veri seti, etiket.
- **Eğitim sırasında:** tahmin, kayıp, ağırlık güncelleme; her tam geçiş bir epoch.
- **Eğitimden sonra:** doğruluk ölçülür; model yeni fotoğrafta çıkarım yapar.
> **AKILDA TUT** Öğrenme hızı, ağırlıkların her turda ne kadar değişeceğini belirler.
GÖRSEL: gorsel/sa-kavram-haritasi.svg | Eğitim döngüsü ve 12 kavram
SÖYLE: Şimdi kavramları tek bir resimde toplayalım. Eğitimden önce veri seti ve etiketler var. Ağ nöronlardan, nöronlar katmanlardan oluşuyor; bağlantıların etkisine ağırlık diyoruz.

## Veri ve ağ
ETİKET: TEMEL KAVRAMLAR · 1

| İngilizce | Türkçe | Görevi |
|---|---|---|
| Dataset | Veri seti | Öğrenilecek veriler |
| Label | Etiket | Doğru cevap |
| Neuron | Nöron | Hesaplama birimi |
| Layer | Katman | Nöronların oluşturduğu yapı |
| Weight | Ağırlık | Bağlantının etkisi |
| Training | Eğitim | Öğrenme süreci |

SÖYLE: Eğitim sırasında model tahmin yapıyor, kayıp hesaplanıyor ve ağırlıklar düzeltiliyor. Düzeltme adımının büyüklüğüne öğrenme hızı, eğitim verilerinden bir tam geçişe epoch diyoruz.

## Eğitim ve sonuç
ETİKET: TEMEL KAVRAMLAR · 2

| İngilizce | Türkçe | Görevi |
|---|---|---|
| Epoch | Eğitim turu | Eğitim verilerinden bir tam geçiş |
| Loss | Kayıp | Hatanın ölçüsü |
| Accuracy | Doğruluk | Doğru tahminlerin oranı |
| Learning Rate | Öğrenme hızı | Ağırlık güncelleme adımının büyüklüğü |
| Prediction | Tahmin | Modelin ürettiği sonuç |
| Inference | Çıkarım | Eğitilmiş modelin yeni veriyi işlemesi |

SÖYLE: Eğitimden sonra doğruluk, yani doğru tahminlerin oranı ölçülüyor. Eğitilmiş modelin yeni bir fotoğrafı işlemesine de çıkarım diyoruz.

## İstem: Kavramları branşına uyarla
ARAÇ: ChatGPT / Gemini

```istem
Yapay zekâ, makine öğrenmesi ve derin öğrenme arasındaki farkı [branşınız] dersinden birer örnekle, lise öğrencisinin anlayacağı üç kısa cümleyle açıkla. Derin öğrenme örneğinde veri setinin, etiketin ve modelin tahmininin ne olduğunu da yaz.
```

YAP: İki tabloyu kısaca gösterin; ezberletmeyin. Ardından son soruyu açın.

## Modelin test doğruluğu (accuracy) %90. 200 test fotoğrafından kaçını doğru tahmin…

```etkinlik
tur: yoklama
soru: "Modelin test doğruluğu (accuracy) %90. 200 test fotoğrafından kaçını doğru tahmin etmiştir?"
etiket: VAKA
secenekler:
  - "180"
  - "90"
  - "20"
  - "200"
dogru: 1
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

# Eğitim ve test

YAP: Tahmin sorusunu açın, sonra görsele geçin.

## Sizce bir modelin başarısını hangi fotoğraflarla ölçmeliyiz?

```etkinlik
tur: yoklama
soru: "Sizce bir modelin başarısını hangi fotoğraflarla ölçmeliyiz?"
etiket: VAKA
secenekler:
  - "Modelin hiç görmediği fotoğraflarla"
  - "Eğitimde kullandığı fotoğraflarla"
  - "En net fotoğraflarla"
  - "Fark etmez"
dogru: 1
```

SÖYLE: 2.000 fotoğrafı üçe ayırıyoruz. Model 1.600 fotoğrafla öğreniyor. 200 fotoğrafla eğitim ayarlarını değerlendiriyoruz. Son 200 fotoğrafı ise bağımsız başarı ölçümü için saklıyoruz.

## 2.000 fotoğraf üçe ayrılır
ETİKET: EĞİTİM VE TEST

| Bölüm | Oran | Fotoğraf | Görevi |
|---|---|---|---|
| Eğitim | %80 | 1.600 | Model öğrenir |
| Doğrulama | %10 | 200 | Eğitim ayarları değerlendirilir |
| Test | %10 | 200 | Bağımsız başarı ölçümü |

> **BENZETME** Öğrenci ders çalışır, sonra daha önce görmediği sorularla sınava girer.
GÖRSEL: gorsel/sa-veri-bolme.svg | %80 eğitim, %10 doğrulama, %10 test
SÖYLE: Tıpkı öğrencinin ders çalışması ve daha önce görmediği sorularla sınava girmesi gibi. Model test fotoğraflarını eğitimde hiç görmüyor.

## Bir model eğitimde %99, testte %80 başarı gösteriyor. En olası açıklama hangisi?

```etkinlik
tur: yoklama
soru: "Bir model eğitimde %99, testte %80 başarı gösteriyor. En olası açıklama hangisi?"
etiket: VAKA
secenekler:
  - "Model eğitim fotoğraflarını ezberlemiş; yeni fotoğraflarda zayıf"
  - "Test fotoğrafları eğitimdekilerden kolay"
  - "Model her durumda güvenilir"
  - "Doğrulama verisine gerek yokmuş"
dogru: 1
```

SÖYLE: Eğitimde yüzde 99, testte yüzde 80 başarı varsa model öğrenmemiş, ezberlemiştir.

# Toparlama

SÖYLE: 7. bölüme geçiyoruz: Toparlama.

## Dört cümlede sinir ağı
ETİKET: SONUÇ
- Derin öğrenme, makine öğrenmesinin; makine öğrenmesi yapay zekânın alt alanıdır.
- Model, etiketli örneklerden özellikleri kendisi öğrenir.
- Her turda tahmin eder, hatasını ölçer, ağırlıklarını biraz düzeltir.
- Gerçek başarı, hiç görülmemiş test fotoğraflarıyla ölçülür.
> **SONRAKİ DERS** Bir sinir ağını Colab’da kendimiz eğitiyoruz.
GÖRSEL: gorsel/sa-hata-ogrenme.svg | Hata yaparak öğrenme
SÖYLE: Dört cümleyle özetleyelim: Derin öğrenme makine öğrenmesinin, makine öğrenmesi de yapay zekânın alt alanıdır. Model, etiketli örneklerden özellikleri kendisi öğrenir.
SÖYLE: Her turda tahmin eder, hatasını ölçer, ağırlıklarını biraz düzeltir. Gerçek başarı, hiç görülmemiş test fotoğraflarıyla ölçülür.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: Sonraki derste bir sinir ağını Colab’da kendimiz eğiteceğiz.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- Telefonun fotoğraflardaki yüzleri tanıması neden aynı anda yapay zekâ, makine öğrenmesi ve derin öğrenme örneğidir?
- Model bir kedi fotoğrafına “köpek %75” diyor. Eğitimde bundan sonra ne olur?
- Bir model eğitimde %99, testte %80 başarı gösteriyorsa ne olmuştur?
- Başarıyı neden eğitimde kullanılmayan test fotoğraflarıyla ölçeriz?
SOR: Telefonun fotoğraflardaki yüzleri tanıması neden aynı anda yapay zekâ, makine öğrenmesi ve derin öğrenme örneğidir?
CEVAP: Derin öğrenme makine öğrenmesinin, makine öğrenmesi de yapay zekânın alt alanıdır; yüz tanıma çok katmanlı ağlarla verilerden öğrenir.
SOR: Model bir kedi fotoğrafına “köpek %75” diyor. Eğitimde bundan sonra ne olur?
CEVAP: Tahmin gerçek etiketle karşılaştırılır, hata (loss) hesaplanır, ağırlıklar biraz güncellenir; sonraki turda kedi olasılığı artar.
SOR: Bir model eğitimde %99, testte %80 başarı gösteriyorsa ne olmuştur?
CEVAP: Model eğitim fotoğraflarını ezberlemiş; hiç görmediği fotoğraflarda zayıf kalıyor.
SOR: Başarıyı neden eğitimde kullanılmayan test fotoğraflarıyla ölçeriz?
CEVAP: Görülen sorularla yapılan sınav gerçek öğrenmeyi göstermez; hiç görülmemiş fotoğraflar bağımsız bir ölçüm sağlar.
