---
id: 13-orange-ile-veri-gorsellestirme
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "Orange ile veri görselleştirme"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g2s6". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "İris veri seti, tablo ve iki grafik içeren Orange iş akışı (.ows) + kendi iki bulgu cümleniz (biri “bu bir ilişkidir” kalıbıyla)."
kazanimlar:
  - "Orange’da widget’ları bağlayarak hazır bir veri setini yükler ve tabloda inceler."
  - "Feature Statistics ile veride boş ya da hatalı değer olup olmadığını kontrol eder."
  - "Dağılım ve saçılım grafikleriyle verideki örüntüleri görselleştirir ve yorumlar."
  - "Grafik bulgularında ilişki (korelasyon) ile neden-sonucu (nedensellik) ayırt eder."
akis:
  - sure: "0–8"
    ad: "Orange’ı tanı"
    amac: "Kutucuklar ve borular: Veri soldan sağa akar. Hazır veri: iris – 150 çiçek, 3 tür (setosa, versicolor, virginica), 4 ölçü (çanak ve taç yaprağın boyu ve eni, cm)."
  - sure: "8–18"
    ad: "Veriye bak"
    amac: "File (iris) → Data Table → Feature Statistics: Sütunlar ne anlatıyor? Boş ya da hatalı değer var mı? (Yok; bu veri temiz.)"
  - sure: "18–40"
    ad: "İki grafik"
    amac: "Distributions: “Taç yaprak boyları nerede toplanmış?” (Split by: iris) · Scatter Plot: “Taç yaprak boyu arttıkça eni de artıyor mu?” (Color: iris)"
  - sure: "40–50"
    ad: "Grafik okuma ve yorum"
    amac: "Her grafik için bir bulgu cümlesi. Dondurma–güneş gözlüğü örneği: Birlikte artmak, neden olmak değildir."
kapanis:
  - "Bugünkü ürününüz: İris veri seti, tablo ve iki grafik içeren Orange iş akışı (.ows) + kendi iki bulgu cümleniz (biri “bu bir ilişkidir” kalıbıyla)."
  - "Orange’da widget’ları bağlayarak hazır bir veri setini yükler ve tabloda inceler."
  - "Feature Statistics ile veride boş ya da hatalı değer olup olmadığını kontrol eder."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Orange, kod yazmadan kutucukları (widget) borularla bağlayarak çalışır: Veri soldan sağa akar. Orange’ın hazır iris veri seti kullanılır: 150 çiçek, 3 tür, 4 ölçü. Önce tabloya bakılır, sonra iki grafikle verinin resmi çekilir: dağılım (değerler nerede…"
---
# Orange’ı tanı

YAP: Orange’ı açıp boş kanvası yansıtın.
NOT: 📌 Basit örnekler: *Dağılım* – sınıftaki ayakkabı numaraları: Çoğu 38–40 arasında toplanır. *Saçılım grafiği* – her nokta bir çiçek: Taç yaprak uzadıkça genişliyor mu? *Korelasyon ≠ nedensellik* – yazın hem dondurma hem güneş gözlüğü satışı artar; biri diğerine neden olmaz, ikisinin ortak nedeni sıcak havadır. · 📌 İris veri seti: İstatistik ve makine öğrenmesi derslerinde en çok kullanılan klasik veri setidir (R. A. Fisher, 1936; ölçümler Edgar Anderson’a aittir). Üç iris türünden 50’şer çiçeğin çanak yaprak (sepal) ve taç yaprak (petal) boyu ve eni santimetre olarak ölçülmüştür. Kişisel veri içermez, boş değer yoktur; bu yüzden temizlemeye gerek kalmadan grafiklere geçilir. · 📌 Beklenen bulgular: Setosa’nın taç yaprakları çok kısadır (1–1,9 cm) ve grafikte ayrı durur; versicolor ile virginica birbirine yakındır, bir kısmı üst üste biner. Taç yaprak boyu arttıkça eni de artar (güçlü ilişki). · 📌 Orange arayüzü İngilizcedir. Widget adlarını tahtaya Türkçe karşılıklarıyla yazın: File (Dosya), Data Table (Veri tablosu), Feature Statistics (Özellik istatistikleri), Distributions (Dağılım), Scatter Plot (Saçılım grafiği). · 📌 Hızlı kursiyerler için ek görev: File’daki listeden titanic.tab ya da zoo.tab veri setini açıp aynı iki grafiği çizmek. · 📌 Orange açılmazsa B planı: Eğitmen ekranından adımları yansıtın; kursiyerler grafikleri birlikte yorumlar ve bulgu cümlelerini yazar.

## Kutucuklar ve borular
ETİKET: ORANGE
- Kod yazmadan **kutucukları** (widget) borularla bağlarız.
- Veri, borudan akan su gibi **soldan sağa** akar.
- Hazır veri: **iris** çiçekleri; 150 çiçek, 3 tür, 4 ölçü.
> **SÖZLÜK** File: Dosya · Data Table: Tablo · Distributions: Dağılım · Scatter Plot: Saçılım grafiği
GÖRSEL: gorsel/orange-akis.svg | Kutucuklar ve borular
SÖYLE: Orange’da kod yazmıyoruz; kutucukları borularla birbirine bağlıyoruz. Veri, borudan akan su gibi soldan sağa akıyor: önce dosya, sonra tablo, sonra grafik.
SÖYLE: Orange’ın içinde hazır gelen bir veri setiyle çalışacağız: iris çiçekleri. 150 çiçek, 3 tür, her çiçekte 4 ölçü.

# Veriye bak

SÖYLE: 2. bölüme geçiyoruz: Veriye bak.

## Önce tabloya bakalım
ETİKET: VERİYE BAK

| Sütun | Anlamı |
|---|---|
| sepal length / width | Çanak yaprağın boyu / eni (cm) |
| petal length / width | Taç yaprağın boyu / eni (cm) |
| iris | Tür: setosa, versicolor, virginica |

> **KONTROL** Feature Statistics: Boş ya da hatalı değer var mı? Bu veri temiz.
GÖRSEL: gorsel/iris-olculer.svg | Çanak yaprak ve taç yaprak
SÖYLE: File kutucuğunu sürükleyin, çift tıklayın: iris.tab zaten seçili gelir. Sonra Data Table’ı bağlayın.
SÖYLE: Sütunlara bakalım: Çanak yaprağın boyu ve eni, taç yaprağın boyu ve eni, santimetre olarak. Son sütun türü söylüyor: setosa, versicolor, virginica.
SÖYLE: Feature Statistics’i bağlayın: Boş ya da olamayacak bir değer var mı? Yok; bu veri temiz. Gerçek hayatta önce hep buna bakarız.

# İki grafik

SÖYLE: 3. bölüme geçiyoruz: İki grafik.

## Hangi grafik hangi soruyu cevaplar?
ETİKET: İKİ GRAFİK

| Grafik | Sorduğu soru |
|---|---|
| Distributions (dağılım) | Değerler nerede toplanmış? |
| Scatter Plot (saçılım) | İki ölçü birlikte artıyor mu? |

> **BULGU** Setosa’nın taç yaprakları çok küçük; öteki iki tür birbirine yakın.
GÖRSEL: gorsel/iris-grafik.svg | Taç yaprak boyu ve eni
SÖYLE: Şimdi verinin resmini çekiyoruz. İki grafik, iki soru.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Orange Data Mining](https://orangedatamining.com): Görsel programlama (widget) ile veri analizi ve makine öğrenmesi. Bilgisayara kurulur (Windows/macOS/Linux).…
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
SOR: Birinci grafik, Distributions. Sınıftaki ayakkabı numaralarını düşünün: Çoğu 38 ile 40 arasında toplanır. Burada taç yaprak boyuna bakıyoruz ve türlere göre ayırıyoruz: Değerler nerede toplanmış?

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. Orange’ı açın → **New**. Soldaki **Data** grubundan **File** widget’ını kanvasa sürükleyin ve çift tıklayın. Açılır listede `iris.tab` seçili olmalı; değilse listeden seçin ya da **Browse documentation datasets** düğmesiyle bulun.
2. File’a **Data Table** bağlayın: 150 satır, 4 ölçü sütunu ve `iris` (tür) sütunu. Tür sütunu Orange’da zaten **hedef** (target) olarak işaretlidir.
3. File’a **Feature Statistics** bağlayın. **Missing** (boş), **Min** (en küçük) ve **Max** (en büyük) sütunlarına bakın: Boş ya da olamayacak bir değer var mı?
4. **Grafik 1** – File → **Distributions**: değişken `petal length`, **Split by** = `iris`. Soru: Hangi türün taç yaprakları ötekilerden belirgin biçimde kısa?
> **Ürün** İris veri seti, tablo ve iki grafik içeren Orange iş akışı (.ows) + kendi iki bulgu cümleniz (biri “bu bir ilişkidir” kalıbıyla).
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. **Grafik 2** – File → **Scatter Plot**: X = `petal length`, Y = `petal width`, **Color** = `iris`. Soru: Noktalar sağa doğru yukarı çıkıyor mu? Hangi iki tür birbirine yakın?
2. Her grafik için bir bulgu cümlesi yazın; birini “Grafikte … görülüyor; bu bir ilişkidir, neden olduğunu göstermez.” kalıbıyla yazın.
3. İş akışını kaydedin: **File → Save As** → `adiniz.ows` (karar ağacı dersinde devam edilecek).
SOR: İkinci grafik, Scatter Plot. Her nokta bir çiçek. Yatayda taç yaprak boyu, dikeyde eni; renk türü gösteriyor. Boy arttıkça en de artıyor mu?

## İstem: Grafiği yorumla
ARAÇ: ChatGPT / Gemini

```istem
Orange’da iris veri setiyle bir saçılım grafiği çizdim: X = taç yaprak boyu, Y = taç yaprak eni, renkler türü gösteriyor. Setosa noktaları sol altta ayrı bir grup; versicolor ve virginica sağ üstte birbirine yakın. Bu grafikten çıkarılabilecek 3 bulguyu ve çıkarılamayacak 2 yargıyı yaz; grafiği öğrencilere okuturken sorulacak 3 soru öner.
```

SÖYLE: Bulgu: Setosa’nın taç yaprakları çok küçük, grafikte ayrı duruyor. Öteki iki tür birbirine yakın.

## İstem: Korelasyon mu, nedensellik mi?
ARAÇ: ChatGPT / Gemini

```istem
Yazın dondurma ve güneş gözlüğü satışlarının birlikte arttığını gösteren bir grafik var. Bu grafikten hangi sonucu çıkarabilirim, hangisini çıkaramam? İlişki (korelasyon) ile neden-sonuç (nedensellik) farkını öğretmenlere 2 günlük hayat örneğiyle, kısa ve sade açıkla.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Veri setini öğrencilerle kullan
ARAÇ: ChatGPT / Gemini

```istem
[Lise] öğrencileriyle Orange kullanarak 2 ders saatlik bir veri görselleştirme etkinliği planla. Kişisel veri içermeyen, açık bir veri seti öner (ör. hava durumu, enerji tüketimi, nüfus) ve öğrencilerin grafiklerle cevaplayacağı 5 araştırma sorusu yaz.
```

YAP: Sırayla dolaşın; herkese her grafikte bir bulgu cümlesi yazdırın.

## Grafiklerinizde hangi tür ötekilerden ayrı duruyor?

```etkinlik
tur: yoklama
soru: "Grafiklerinizde hangi tür ötekilerden ayrı duruyor?"
etiket: VAKA
secenekler:
  - "setosa"
  - "versicolor"
  - "virginica"
  - "Hiçbiri; üçü iç içe"
dogru: 1
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

# Grafik okuma ve yorum

SÖYLE: 4. bölüme geçiyoruz: Grafik okuma ve yorum.

## Yazın dondurma ve güneş gözlüğü satışları birlikte artıyor. Bu bir neden-sonuç ilişkisi…

```etkinlik
tur: yoklama
soru: "Yazın dondurma ve güneş gözlüğü satışları birlikte artıyor. Bu bir neden-sonuç ilişkisi midir?"
etiket: VAKA
secenekler:
  - "Evet, biri ötekine neden olur"
  - "Hayır, yalnız bir ilişkidir (korelasyon)"
  - "Grafikten anlaşılamaz"
dogru: 2
```

SOR: Yazın hem dondurma satışı artar hem güneş gözlüğü satışı. Dondurma güneş gözlüğü mü sattırıyor?
YAP: Kısa tartışma.

## Birlikte artmak, neden olmak değildir
ETİKET: YORUM
- Yazın dondurma satışı da artar, güneş gözlüğü satışı da.
- Dondurma gözlük sattırmaz; ortak nedeni **sıcak hava**dır.
- Grafikte birlikte artmak bir **ilişkidir**, neden-sonuç değildir.
> **BULGU CÜMLESİ** “Grafikte … görülüyor; bu bir ilişkidir, neden olduğunu göstermez.”
GÖRSEL: gorsel/korelasyon-nedensellik.svg | Korelasyon ve nedensellik
SÖYLE: Hayır; ikisinin ortak nedeni sıcak hava. Grafikte birlikte artmak bir ilişkidir, neden-sonuç değildir.
SÖYLE: Bulgu cümlenizi şöyle kurun: “Grafikte … görülüyor; bu bir ilişkidir, neden olduğunu göstermez.”

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: İş akışınızı kaydedin; bir sonraki derste aynı çiçeklerle karar ağacı kuracağız.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- Feature Statistics’te neye bakarız?
- İris saçılım grafiğinde hangi tür ötekilerden ayrı durur?
- Yazın dondurma ve güneş gözlüğü satışları birlikte artıyor. Biri diğerine mi neden oluyor?
SOR: Feature Statistics’te neye bakarız?
CEVAP: Her sütunun özetine: Boş (Missing) değer var mı, en küçük ve en büyük değerler mantıklı mı?
SOR: İris saçılım grafiğinde hangi tür ötekilerden ayrı durur?
CEVAP: Setosa; taç yaprakları çok küçük olduğu için sol altta ayrı bir grup oluşturur.
SOR: Yazın dondurma ve güneş gözlüğü satışları birlikte artıyor. Biri diğerine mi neden oluyor?
CEVAP: Hayır; bu bir ilişkidir (korelasyon). İkisinin ortak nedeni sıcak havadır.
