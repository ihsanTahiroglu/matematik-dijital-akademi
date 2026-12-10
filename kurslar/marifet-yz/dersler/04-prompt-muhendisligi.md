---
id: 04-prompt-muhendisligi
modul: "M2 · Yapay Zekâ Okuryazarlığı, Araç Seçimi ve Prompt Mühendisliği"
baslik: "Prompt mühendisliği"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g1s4". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Kişisel istem kütüphanesi (en az 5 istem; başlık, tür, araç, not ile), “deyimler” örneğinde sekiz istem türünün çıktıları ve bir döngü tasarım kartı."
kazanimlar:
  - "5S modelinin beş adımını bir öğretim görevine uygular."
  - "İsteminde rol, ton, kısıtlama ve çıktı formatı ögelerini bilinçli kullanır."
  - "Sıfır örnek, rol, bağlam, çıktı formatı, örnekli (few-shot), zincirleme düşünme (adım adım), negatif ve tersine (YZ’ye soru sordurma) istem türlerini uygular."
  - "Bir görevi hedef, kontrol ölçütü ve durma koşulu olan bir YZ döngüsü (loop) olarak tasarlar; son onayı insanda tutar."
  - "Zayıf bir istemi iyileştirir ve kişisel istem kütüphanesine kaydeder."
akis:
  - sure: "0–7"
    ad: "Dil ve istem"
    amac: "Görüş oylaması: Cevabın kalitesini en çok ne belirler? Dil becerisi ile istem kalitesi ilişkisi; “Fotosentez hakkında bir şey yaz” ile 5S istemi yan yana çalıştırılır."
  - sure: "7–14"
    ad: "5S ve 8 istem türü"
    amac: "5S modeli; sekiz istem türü: sıfır örnek, rol, bağlam, çıktı formatı, örnekli (few-shot), zincirleme düşünme, negatif, tersine."
  - sure: "14–32"
    ad: "İstem türleri atölyesi"
    amac: "Herkes “deyimler” örneğiyle sekiz istem türünü sırayla kendisi çalıştırır, çıktıları karşılaştırır ve en az bir çıktıyı geri bildirimle iyileştirir."
  - sure: "32–44"
    ad: "Döngü (loop): istemden iş akışına"
    amac: "Görüş oylaması; tek istem ile döngü farkı, döngünün beş parçası (hedef, üret, kontrol ölçütü, düzelt, durma koşulu); kodlama, ölçme, yazma ve bilimsel keşif (Discovery Loop) örnekleri; “Kendini düzelten soru” döngüsü…"
  - sure: "44–50"
    ad: "İstem kütüphanesi"
    amac: "En iyi 3–5 istem ve döngü tasarım kartı kaydedilir: Başlık · Tür · İstem · Araç · Not; meta-istemle kontrol."
kapanis:
  - "Bugünkü ürününüz: Kişisel istem kütüphanesi (en az 5 istem; başlık, tür, araç, not ile), “deyimler” örneğinde sekiz istem türünün çıktıları ve bir döngü tasarım kartı."
  - "5S modelinin beş adımını bir öğretim görevine uygular."
  - "İsteminde rol, ton, kısıtlama ve çıktı formatı ögelerini bilinçli kullanır."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Dil becerisinin istem kalitesine etkisi tartışılır; zayıf ve güçlü istem canlı karşılaştırılır. 5S modeli (Sahneyi kur, Spesifik ol, Sade dil, Sonucu yapılandır, Sürekli geri bildirim) ve sekiz istem türü (sıfır örnek, rol, bağlam, çıktı formatı, örnekli,…"
---
# Dil ve istem

SÖYLE: İlk bölümle başlıyoruz: Dil ve istem.
NOT: 📌 5S modeli, eğitim alanında yaygın kullanılan “5S Framework”ün (Set the scene, Be specific, Simplify language, Structure output, Share feedback) Türkçe uyarlamasıdır. Kursun resmî kazanımındaki “rol, ton, kısıtlama, çıktı formatı” ögeleri 5S içinde yer alır: rol → Sahne, kısıtlama → Spesifik, ton → Sade dil, format → Sonuç. · 📌 İyi istem tek seferde yazılmaz; asıl beceri yinelemedir. Kursiyerlere “ilk çıktı taslaktır” cümlesini ezberletin. · 📌 Uzun sohbetlerde model önceki talimatları “unutabilir”; önemli kuralları yeni istemde tekrar edin veya yeni sohbet açın. · 📌 Kişisel veriler istemlere asla yazılmaz: “28 öğrencim var” yazılabilir; isim, numara, sağlık bilgisi yazılmaz. · 📌 Yaygın hata: “Bana harika bir plan yaz” gibi değer sözcükleri. Bunun yerine ölçülebilir ölçüt verin (süre, kelime sayısı, başlıklar). · 📌 Sekiz istem türü, kazanımdaki “rol, ton, kısıtlama, çıktı formatı” ögelerini ve ileri teknikleri (örnekli, adım adım, ters istem) kapsar. Gerçek kullanımda türler birleştirilir. · 📌 Deyimlerin anlamları: etekleri zil çalmak (çok sevinmek), göz kulak olmak (korumak, gözetmek), kulak asmamak (önemsememek), ağzı kulaklarına varmak (çok sevinmek). Çıktılardaki anlamları TDK Güncel Türkçe Sözlük’ten kontrol edin. · 📌 Dil ve YZ slaytının kaynakları: Zhao, D. (2025). Education and Information Technologies, 30, 8055–8086 · Moorhouse, B. L. ve Wong, K. M. (2025). Generative Artificial Intelligence and Language Teaching, Cambridge Elements · UNESCO, Artificial intelligence in education · meb.gov.tr, DİLİM tanıtım haberi (16.06.2026). · 📌 Döngü (loop) ve döngü mühendisliği: YZ’nin tek seferlik komut yerine üret → kontrol et → düzelt → dur akışında çalışması. Kaynaklar: IBM Think, “What is loop engineering?” · Machine Learning Mastery, “An Introduction to Loop Engineering” (2026). · 📌 Kendi kendini düzeltmenin sınırı: Dış geri bildirim (test, cevap anahtarı, rubrik) olmadan dil modelleri akıl yürütme hatalarını çoğu zaman kendileri bulamaz (Huang ve ark., 2024, “Large Language Models Cannot Self-Correct Reasoning Yet”, ICLR). Bu yüzden döngüye ölçülebilir ölçüt ve insan onayı konur. · 📌 Discovery Loop: Jeff Dean ve eski Google araştırmacılarının kurduğu girişim; 2 Aralık 2026’da 1,2 milyar dolarlık tohum yatırımını duyurdu (öncü yatırımcılar Radical Ventures ve Khosla Ventures). Kaynaklar: Axios ve TechCrunch, 02.12.2026. “5.000’den fazla otomatik iyileştirme turu” şirketin kendi beyanıdır.

## Sizce YZ’den aldığınız cevabın kalitesini en çok ne belirler?

```etkinlik
tur: oylama
soru: "Sizce YZ’den aldığınız cevabın kalitesini en çok ne belirler?"
secenekler:
  - "Kullandığım YZ aracı"
  - "İstemi yazarken dili ne kadar açık ve ayrıntılı kullandığım"
  - "İstemi İngilizce yazmam"
  - "Ücretli sürüm kullanmam"
```

SOR: Önce bir oylama: Sizce yapay zekâdan aldığınız cevabın kalitesini en çok ne belirler?
SÖYLE: Sonuçlara bakalım. Araç farkı elbette var; ama asıl fark yazanın dilinden geliyor. Yapay zekâyla tek iletişim aracımız dil. Ne kadar açık, doğru ve ayrıntılı yazarsak o kadar iyi cevap alıyoruz.
NOT: Araç farkı vardır; ama aynı araçta bile zayıf ve güçlü istem arasındaki fark çok büyüktür. Az sonra canlı göreceğiz.

## Dilini iyi kullanan, YZ’yi iyi kullanır
ETİKET: DİL VE YZ
- Dil modeliyle tek iletişim aracımız **dildir**: Ne kadar açık, doğru ve ayrıntılı yazarsak çıktı o kadar iyi olur.
- Belirsiz sözcük belirsiz cevap getirir: “güzel bir etkinlik” yerine “15 dakikalık, 4’erli grup, kavram yanılgısına odaklı etkinlik”.
- YZ destekli araçların yazma ve konuşma becerilerine etkisi araştırmaların gündeminde (Zhao, 2025; Moorhouse ve Wong, 2025; UNESCO).
- Bakan Yusuf Tekin, MEB’in YZ destekli yabancı dil platformu **DİLİM**’in tanıtımında (16 Haziran 2026) yabancı dilden önce **ana dilde sağlam bir zemin** gerektiğini vurguladı.
> **SINIFTA** Öğrencinin istem yazması aynı zamanda bir yazma etkinliğidir: amaç, hedef kitle, açıklık ve ayrıntı.
SÖYLE: Bu konu araştırmaların da gündeminde. Bakanımız Yusuf Tekin de DİLİM platformunun tanıtımında ana dilde sağlam bir zeminin önemini vurguladı. Dil becerisi bugün aynı zamanda bir yapay zekâ becerisi.
YAP: Aynı araçta önce zayıf istemi, sonra 5S istemini canlı çalıştırın.

## Değişen YZ değil, sorma biçimimiz
ETİKET: AYNI KONU, İKİ İSTEM

| Zayıf istem | Güçlü istem |
|---|---|
| “Fotosentez hakkında bir şey yaz.” | “Sen 6. sınıf fen bilimleri öğretmenisin. Fotosentezi 40 dakikalık derste anlatacağım. Günlük hayattan iki örnekle, 12 yaş düzeyinde, en fazla 200 kelimelik bir giriş metni ve sonunda 3 düşünme sorusu yaz. Başlıklar kullan.” |
| Sonuç: genel bir ansiklopedi metni | Sonuç: sınıfa hazır, düzeyine uygun bir metin |

SÖYLE: Önce şunu yazıyorum: “Fotosentez hakkında bir şey yaz.” Bakın, genel bir ansiklopedi metni geldi. Sınıfta işime yarar mı? Pek değil.
SÖYLE: Şimdi aynı konuyu farklı soruyorum: kim olduğunu, hangi sınıf olduğunu, kaç dakika olduğunu, nasıl bir çıktı istediğimi söylüyorum. Aradaki farkı görüyor musunuz? Değişen yapay zekâ değil, bizim sorma biçimimiz.

# 5S ve 8 istem türü

YAP: 5S kartını yansıtın ve sürekli görünür bırakın.

## 5S modeli
ETİKET: İSTEM YAZMA

| Adım | Ne yaparız? | Örnek ifade |
|---|---|---|
| 1. Sahneyi kur | Rol, bağlam, hedef kitle | “Sen 9. sınıf tarih öğretmenisin…” |
| 2. Spesifik ol | Konu, düzey, süre, kısıtlar | “40 dakika, 28 öğrenci, en fazla 150 kelime” |
| 3. Sade dil | Açık, tek anlamlı ifade; ton | “Samimi ama resmî bir dil kullan” |
| 4. Sonucu yapılandır | Biçim: tablo, başlık, uzunluk | “Dakika / Etkinlik / Materyal tablosu ver” |
| 5. Sürekli geri bildirim | Çıktıyı iyileştirerek yinele | “2. etkinliği daha kısa ve oyunlu yap” |

> **AKILDA TUT** İlk çıktı taslaktır.
GÖRSEL: gorsel/istem-5s.svg | 5S: beş adımda istem
SÖYLE: İyi bir istemin beş adımı var, kısaca 5S diyoruz. Bir: Sahneyi kur, yani rol ve bağlam ver. İki: Spesifik ol; konu, düzey, süre ve kısıtları yaz. Üç: Sade dil kullan ve tonu belirt. Dört: Sonucu yapılandır; tablo mu, başlıklar mı, kaç kelime? Beş: Sürekli geri bildirim ver, ilk çıktı taslaktır.
SÖYLE: Şimdi istem türlerine bakalım. Sekiz tür var ve hepsini aynı örnekle deneyeceğiz: deyimler.

## Aynı konu, sekiz farklı soru biçimi
ETİKET: 8 İSTEM TÜRÜ

| Tür | Ne yaparız? | Örnek ifade |
|---|---|---|
| 1. Sıfır örnek | Örneksiz, doğrudan sorarız | “… deyimini açıkla.” |
| 2. Rol (persona) | YZ’ye bir kimlik veririz | “Sen deneyimli bir Türkçe öğretmenisin…” |
| 3. Bağlam | Sınıfı, düzeyi, durumu anlatırız | “28 öğrenci, 3’ü Türkçeyi yeni öğreniyor…” |
| 4. Çıktı formatı | Biçimi belirleriz | “Tablo: Deyim / Anlamı / Örnek cümle” |
| 5. Örnekli (few-shot) | Örnek verip aynısını isteriz | “Bu örnek biçimde 4 soru yaz.” |
| 6. Zincirleme düşünme | Adım adım akıl yürüttürürüz | “Adım adım düşün: 1)… 2)… 3)…” |
| 7. Negatif | Ne istemediğimizi yazarız | “Sözlük tanımı verme, 60 kelimeyi geçme.” |
| 8. Tersine | Önce YZ bize soru sorar | “Yazmadan önce bana soru sor.” |

> **BİRLEŞTİRİN** İyi bir istem çoğu zaman rol + bağlam + çıktı formatı + negatif kuralları birlikte içerir.
SÖYLE: Sıfır örnek: hiç örnek vermeden doğrudan sormak. Rol: yapay zekâya bir kimlik vermek. Bağlam: sınıfı, düzeyi, önceki dersi anlatmak. Çıktı formatı: tablo mu, madde mi, kaç kelime, açıkça söylemek.
SÖYLE: Örnekli istem: bir örnek verip “bunun gibi yaz” demek. Zincirleme düşünme: “adım adım düşün” deyip adımları vermek. Negatif: ne istemediğimizi yazmak. Tersine: cevap yerine önce yapay zekânın bize soru sormasını istemek.

# İstem türleri atölyesi

SÖYLE: 3. bölüme geçiyoruz: İstem türleri atölyesi.

## Rol, ton, kısıtlama ve çıktı formatı 5S’te nerede?
ETİKET: RESMÎ KAZANIM

| Kazanımdaki öge | 5S’teki yeri |
|---|---|
| Rol | 1. Sahneyi kur |
| Kısıtlama | 2. Spesifik ol |
| Ton | 3. Sade dil |
| Çıktı formatı | 4. Sonucu yapılandır |

> **KİŞİSEL VERİ** “28 öğrencim var” yazılabilir; öğrenci adı, numarası, sağlık bilgisi yazılmaz.
SÖYLE: Şimdi atölye zamanı. Sekiz istem türünü sırayla kendiniz çalıştıracaksınız; hepsi katılımcı sayfanızda hazır. Köşeli parantezleri branşınıza göre değiştirebilirsiniz.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
- [Google Gemini](https://gemini.google.com): Google’ın sohbet botu. Görsel üretme/düzenleme, Canvas (web sayfası, infografik), Derin Araştırma ve…
- [Microsoft Copilot](https://copilot.microsoft.com): Microsoft’un sohbet botu; web kaynaklı yanıtlar ve görsel üretimi. Edge tarayıcısına entegre.
YAP: Herkesin araçlara girdiğini ve bağlantıları açtığını kontrol edin.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. “Zayıf istem” ile “5S ders planı” istemini aynı araçta çalıştırın; iki çıktının farkını not edin.
2. **Sıfır örnek:** Deyimi örneksiz, doğrudan sorun; çıktıyı saklayın.
3. **Rol:** Aynı deyimi “deneyimli Türkçe öğretmeni” rolüyle sorun; iki çıktıyı karşılaştırın.
4. **Bağlam:** Sınıf düzeyi, öğrenci sayısı ve önceki dersi ekleyip etkinlik isteyin.
5. **Çıktı formatı:** Deyimleri tablo olarak isteyin.
> **Ürün** Kişisel **istem kütüphanesi** (en az 5 istem; başlık, tür, araç, not ile), “deyimler” örneğinde sekiz istem türünün çıktıları ve bir **döngü tasarım kartı**.
SOR: Sıfır örnekle başlayın, sonra aynı deyimi rol vererek sorun. İki cevabı yan yana koyun: Ne değişti?

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. **Örnekli (few-shot):** Örnek soruyla yeni sorular üretin; doğru cevapları ve çeldiricileri kontrol edin.
2. **Zincirleme düşünme:** Bir öğrenci hatasını adım adım çözümletin.
3. **Negatif:** “Şunu yapma” kurallarını ekleyin; her kurala uyulmuş mu, sayın.
4. **Tersine:** YZ’nin önce size soru sormasını isteyin; cevaplarınızla etkinliği yazdırın.
5. Bir çıktıyı “Geri bildirimle yineleme” ile iki tur iyileştirin; en iyi istemlerinizi “Meta-istem” ile kontrol edip kütüphanenize kaydedin.
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## İstem: Zayıf istem (karşılaştırma için)
ARAÇ: Tüm araçlar

```istem
Fotosentez hakkında bir şey yaz.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: 5S ders planı istemi
ARAÇ: ChatGPT / Gemini

```istem
[Sahneyi kur] Sen, Türkiye Yüzyılı Maarif Modeli’ni bilen deneyimli bir ortaokul fen bilimleri öğretmenisin. 6. sınıf öğrencileriyle çalışıyorum; sınıfımda 28 öğrenci var, 3’ü Türkçeyi yeni öğreniyor.
[Spesifik ol] "[Fotosentez]" konusunda 40 dakikalık bir ders planı hazırla. Öğrenciler ders sonunda fotosentezin girdi ve çıktılarını açıklayabilmeli. Laboratuvar yok; yalnızca sınıf malzemeleri kullanılabilir.
[Sade dil] Öğrenci yönergelerini kısa ve 11–12 yaşa uygun cümlelerle yaz.
[Sonucu yapılandır] Çıktıyı şu başlıklarla ver: Kazanım | Giriş (5 dk) | Etkinlik (25 dk) | Değerlendirme (10 dk) | Farklılaştırma önerisi. Toplam 300 kelimeyi geçme.
[Sürekli geri bildirim] Planı yazmadan önce eksik bilgi için bana en fazla 2 soru sor.
```

YAP: Dolaşırken en sık hatayı yakalayın: “harika”, “güzel” gibi ölçülemeyen sıfatlar. Bunun yerine süre, kelime sayısı, başlık istemelerini söyleyin.

## İstem: 1. Sıfır örnek (zero-shot)
ARAÇ: ChatGPT / Gemini

```istem
"[Etekleri zil çalmak]" deyiminin anlamını açıkla.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Örnek, rol veya bağlam yok. Çıktıyı saklayın; sonraki türlerle karşılaştıracağız.

## İstem: 2. Rol tabanlı (persona)
ARAÇ: ChatGPT / Gemini

```istem
Sen 20 yıllık deneyimli bir [Türkçe öğretmeni]sin. "[Etekleri zil çalmak]" deyimini [6. sınıf] öğrencilerine, onların gündelik hayatından bir örnekle açıkla.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Rol; dilin düzeyini, tonu ve örneklerin türünü değiştirir. Sıfır örnek çıktısıyla karşılaştırın.

## İstem: 3. Bağlamlı (context)
ARAÇ: ChatGPT / Gemini

```istem
Bağlam: [6. sınıf] Türkçe dersindeyim. Sınıfta [28] öğrenci var, [3]’ü Türkçeyi yeni öğreniyor. Geçen derste deyimin tanımını işledik; bugün öğrencilerin deyimleri günlük konuşmada fark etmesini istiyorum. Ders [40] dakika.
Görev: Bu bağlama uygun, [10] dakikalık bir giriş etkinliği öner.
```

SÖYLE: Örnekli istemle ürettiğiniz soruların doğru cevaplarını ve çeldiricilerini mutlaka kendiniz kontrol edin.
NOT: Bağlam ne kadar somutsa öneri o kadar sınıfa uygun olur. Öğrenci adı yazmayın.

## İstem: 4. Çıktı formatlı
ARAÇ: ChatGPT / Gemini

```istem
Duygu bildiren [5] deyimi tablo olarak ver. Sütunlar: Deyim | Anlamı | Örnek cümle | Hangi duygu? Tablonun dışında açıklama yazma.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Biçimi siz belirleyin: tablo, madde, kelime sınırı, başlıklar.

## İstem: 5. Örnekli (few-shot)
ARAÇ: ChatGPT / Gemini

```istem
Aşağıdaki örnekle aynı biçimde [4] deyim için çoktan seçmeli soru yaz. Çeldiriciler deyimin kelime anlamından (gerçek anlamından) gelsin.

ÖRNEK:
Deyim: Ağzı kulaklarına varmak
Soru: Takımı şampiyon olunca Ali’nin ağzı kulaklarına vardı. Ali nasıl hissediyordu?
A) Üzgün  B) Çok sevinçli  C) Kızgın  D) Yorgun
Doğru cevap: B
```

SÖYLE: Negatif istemde kurallara uyulmuş mu, tek tek sayın: kelime sayısı, yasak kelime.
NOT: Bir iyi örnek, uzun açıklamadan daha etkilidir. Doğru cevapları ve çeldiricileri kendiniz kontrol edin.

## İstem: 6. Zincirleme düşünme (CoT)
ARAÇ: ChatGPT / Gemini

```istem
Bir [6. sınıf] öğrencisi "[göz kulak olmak]" deyimini "gözü iyi görmek, kulağı iyi duymak" diye açıkladı. Adım adım düşün:
1) Deyimin gerçek anlamını yaz.
2) Öğrencinin hangi kelimeleri tek tek, kelime anlamıyla yorumladığını göster.
3) Bu hatanın arkasındaki kavram yanılgısını adlandır.
4) Öğrencinin doğru anlama kendisinin ulaşmasını sağlayacak 2 soru öner.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Adımları siz verdiğinizde model akıl yürütmesini görünür kılar; her adımı ayrı ayrı kontrol edebilirsiniz.

## İstem: 7. Negatif istem
ARAÇ: ChatGPT / Gemini

```istem
"[Kulak asmamak]" deyimini [2. sınıf] öğrencisine açıkla.
Kurallar:
- Sözlük tanımı verme.
- "Mecaz" kelimesini kullanma.
- 60 kelimeyi geçme.
- Azar, ceza gibi olumsuz örnekler kullanma.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Ne istemediğinizi açıkça yazmak çıktıyı daraltır. Her kurala uyulmuş mu, tek tek kontrol edin.

## İstem: 8. Tersine (reverse)
ARAÇ: ChatGPT / Gemini

```istem
Öğrencilerim için deyimlerle ilgili bir sınıf etkinliği hazırlamak istiyorum. Etkinliği hemen yazma. Önce iyi bir etkinlik için ihtiyaç duyduğun bilgileri bana tek tek sor (sınıf düzeyi, süre, amaç, materyal…). Bütün cevaplarımı aldıktan sonra etkinliği yaz.
```

SÖYLE: Hatırlatma: “28 öğrencim var” yazabilirsiniz; öğrencinin adını yazamazsınız.
NOT: Diğer kullanım: Beğendiğiniz bir çıktıyı verip “Bu metni üretmek için nasıl bir istem yazılmalı?” diye sorun; çıkan istemi kütüphanenize ekleyin.

## İstem: Geri bildirimle yineleme
ARAÇ: Aynı sohbette

```istem
Etkinlik bölümü çok öğretmen merkezli oldu. Öğrencilerin 4’erli gruplarla çalıştığı, keşfe dayalı bir etkinlikle değiştir. Türkçeyi yeni öğrenen öğrenciler için görsel destek öner. Diğer bölümleri değiştirme.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Meta-istem: istemimi değerlendir
ARAÇ: ChatGPT / Gemini

```istem
Aşağıdaki istemimi 5S modeline göre (Sahneyi kur, Spesifik ol, Sade dil, Sonucu yapılandır, Sürekli geri bildirim) değerlendir. Hangi ögeler eksik veya zayıf? Ardından iyileştirilmiş bir sürüm yaz.
İstemim: "[İSTEMİNİZİ BURAYA YAPIŞTIRIN]"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

# Döngü (loop): istemden iş akışına

SÖYLE: 4. bölüme geçiyoruz: Döngü (loop): istemden iş akışına.

## Sizce YZ’ye “kendi çıktını kontrol et ve gerekirse düzelt” dediğimizde çıktı iyileşir mi?

```etkinlik
tur: oylama
soru: "Sizce YZ’ye “kendi çıktını kontrol et ve gerekirse düzelt” dediğimizde çıktı iyileşir mi?"
secenekler:
  - "Evet, her zaman iyileşir"
  - "Çoğu zaman; ama açık bir ölçüt verirsek"
  - "Hayır, aynı hataları tekrarlar"
  - "Emin değilim"
```

SOR: Bir oylama daha: Sizce yapay zekâya “kendi çıktını kontrol et ve gerekirse düzelt” dersek çıktı iyileşir mi?
SÖYLE: Sonuçlara bakalım. Açık ve ölçülebilir bir ölçüt verirsek çoğu zaman iyileşir; ölçüt yoksa düzeltme yüzeysel kalabilir. Çünkü yapay zekâ kendi hatasını her zaman göremez.
NOT: Açık, ölçülebilir bir ölçüt ya da dış bir kontrol (cevap anahtarı, test, rubrik, öğretmen) varsa çoğu zaman iyileşir. Ölçüt yoksa düzeltme yüzeysel kalabilir; YZ kendi hatasını her zaman göremez.

## Tek istemden döngüye
ETİKET: DÖNGÜ (LOOP)
- Tek istemde YZ bir kez cevap verir; kontrol ve düzeltme bize kalır.
- **Döngüde** YZ çıktısını bir ölçüte göre kontrol eder, gerekirse düzeltir ve ölçüt sağlanana kadar tekrarlar.
- Bu iş akışını tasarlamaya **döngü mühendisliği** (loop engineering) denir.
> **TANIM** Döngü: YZ’nin tek seferlik komut yerine kendi kendini çalıştıran, çıktısını kontrol eden ve gerekirse tekrarlayan bir iş akışında çalışmasıdır.
GÖRSEL: gorsel/dongu-tek-vs.svg | Tek istem ve döngü
SÖYLE: Şimdiye kadar tek istem yazdık: bir kez soruyoruz, bir kez cevap geliyor, kontrol bize kalıyor. Döngüde ise yapay zekâ üretir, çıktısını kontrol eder, gerekirse düzeltir ve ölçüt sağlanana kadar tekrarlar. Bu iş akışını tasarlamaya döngü mühendisliği, İngilizcesiyle loop engineering diyoruz.

## Hedef, üret, kontrol et, düzelt, dur
ETİKET: DÖNGÜNÜN PARÇALARI
- **Kontrol ölçütü** ölçülebilir olmalı: “güzel olsun” değil, “tek doğru cevap olsun, 60 kelimeyi geçmesin”.
- **Durma koşulu** iki türlü yazılır: ölçüt sağlanınca ya da en fazla 3 tur sonunda.
- Her turda neyin değiştiğini tablo olarak istemek döngüyü görünür kılar.
> **DİKKAT** YZ kendi hatasını her zaman göremez; cevap anahtarı, test, rubrik ya da öğretmen gibi dış bir kontrol döngüyü güçlendirir.
GÖRSEL: gorsel/dongu-parcalar.svg | Döngünün beş parçası
SÖYLE: Bir döngünün beş parçası var: hedef, üret, kontrol ölçütü, düzelt ve durma koşulu. En çok unutulan son ikisi. Durma koşulu yazmazsak döngü ya hiç bitmez ya da ilk turda “oldu” der.

## İstem → bağlam → çalışma ortamı → döngü
ETİKET: KATMANLAR
- **İstem** tek talimatı iyileştirir; **bağlam** modelin bilmesi gerekenleri ekler.
- **Çalışma ortamı** (harness) YZ’ye araç, dosya, test ve hafıza verir.
- **Döngü** hepsini hedef, ölçüt ve durma koşuluyla tekrar tekrar çalıştırır.
> **2026** “Döngü mühendisliği” terimi 2026 ortasında yaygınlaştı; en bilinen örneği, testler geçene kadar kodu düzelten kodlama ajanlarıdır.
GÖRSEL: gorsel/dongu-katmanlar.svg | İstemden döngüye katmanlar
SÖYLE: Katmanları düşünelim: İstem tek talimat. Bağlam, modelin bilmesi gerekenler. Çalışma ortamı, yapay zekânın kullanabildiği araçlar, dosyalar ve testler. Döngü de hepsini hedef ve ölçütle tekrar tekrar çalıştırmak.

## Dört alanda döngü
ETİKET: DÖNGÜ ÖRNEKLERİ

| Döngü | Kontrol ölçütü | Son onay |
|---|---|---|
| Kodlama ajanı | Testler | Geliştirici |
| Ölçme sorusu | Cevap anahtarı | Öğretmen |
| Yazma geri bildirimi | Rubrik | Öğretmen (notu o verir) |
| Bilimsel keşif | Deney sonucu | Araştırmacı |

> **SINIFTA** “Taslak → geri bildirim → düzeltme” zaten bildiğimiz süreç yazma döngüsüdür; YZ bu döngüye yalnızca hız katar.
GÖRSEL: gorsel/dongu-ornekler.svg | Dört döngü örneği
SÖYLE: Örneklere bakalım. Kodlama ajanı kodu yazar, testleri çalıştırır, hatayı düzeltir ve testler geçince durur. Ölçme sorusunda yapay zekâ soruyu kendisi çözer, cevap anahtarıyla karşılaştırır. Yazma geri bildiriminde öğrenci taslağını rubriğe göre düzeltir; notu yine öğretmen verir.

## Discovery Loop: araştırmayı döngüye sokmak
ETİKET: KEŞİF DÖNGÜSÜ
- Bilimsel yöntem zaten bir döngüdür: deney öner → çalıştır → sonucu incele → yeniden dene.
- **Discovery Loop**: Jeff Dean ve eski Google araştırmacılarının kurduğu girişim; 2 Aralık 2026’da 1,2 milyar dolarlık tohum yatırım aldığını duyurdu.
- Hedef: bu döngüyü YZ ile otomatikleştirmek; önce makine öğrenmesi araştırması, sonra bilim ve mühendislik.
> **ELEŞTİREL BAKIŞ** Ürün henüz açıklanmadı; “5.000’den fazla otomatik tur” şirketin kendi beyanıdır. Haberi kaynağıyla ve temkinle okuyun.
GÖRSEL: gorsel/kesif-dongusu.svg | Keşif döngüsü
SÖYLE: Bilimsel yöntem de bir döngü: deney öner, çalıştır, sonucu incele, yeniden dene. Aralık 2026’da duyurulan Discovery Loop girişimi bu keşif döngüsünü yapay zekâyla otomatikleştirmeyi hedefliyor; Jeff Dean ve eski Google araştırmacıları kurdu, 1,2 milyar dolar yatırım aldı. Ama ürün henüz açıklanmadı; rakamları temkinle okuyalım.
SÖYLE: En önemli kural: “Bitti” kararını yapay zekâya bırakmıyoruz. Tur sınırı koyuyoruz, son onayı öğretmen veriyor; öğrenci notu ya da kişisel verisi döngüye girmiyor.

## “Bitti” kararını YZ’ye bırakmayın
ETİKET: İNSAN DÖNGÜDE
- **Tur sınırı koyun**: “En fazla 3 tur” yazmazsanız döngü gereksiz uzar.
- **Son onay öğretmende**: YZ’nin “bütün ölçütler sağlandı” demesi doğrulama değildir; çıktıyı kendiniz kontrol edin.
- **Karar YZ’ye bırakılmaz**: Öğrenci notu ya da kişisel verisi döngüye girmez.
> **KURAL** Döngü hızlandırır; sorumluluk yine öğretmendedir.
GÖRSEL: gorsel/insan-dongude.svg | İnsan döngüde
YAP: “Döngü 1: Kendini düzelten soru” istemini ekranda canlı çalıştırın; tur tablosunu birlikte okuyun.

## İstem: Döngü 1: Kendini düzelten soru
ARAÇ: ChatGPT / Gemini

```istem
Görev: [6. sınıf] öğrencileri için "[deyimler]" konusunda [3] çoktan seçmeli soru yaz.
Bu görevi bir döngü olarak yürüt:
1) ÜRET: Soruları yaz.
2) KONTROL ET: Her soruyu şu ölçütlere göre 1–4 puanla: (a) tek doğru cevap var, (b) çeldiriciler mantıklı ama yanlış, (c) dil sınıf düzeyine uygun.
3) DÜZELT: Herhangi bir ölçütten 4 almayan soruyu gerekçesiyle yeniden yaz.
4) TEKRAR ET: Bütün sorular her ölçütten 4 alana kadar ya da en fazla 3 tur devam et.
Her turu tabloda göster: Tur | Soru | Puanlar | Ne değişti? En sonda soruların son hâlini ve cevap anahtarını ver.
```

SÖYLE: Şimdi siz deneyin: Kendini düzelten soru istemini çalıştırın ve tur tablosuna bakın. Hangi soru neden düzeltildi? Puanlara güvenmeyin, cevap anahtarını kendiniz kontrol edin.
NOT: Tabloda “Ne değişti?” sütunu boş kalıyorsa döngü gerçekten düzeltme yapmıyor demektir; ölçütleri daha somut yazın.

## İstem: Döngü 2: Yazar ve eleştirmen
ARAÇ: ChatGPT / Gemini

```istem
İki rol üstlen: YAZAR ve ELEŞTİRMEN.
YAZAR: "[Kulak asmamak]" deyimini [4. sınıf] öğrencisine 80 kelimeyi geçmeden, günlük hayattan bir örnekle açıkla.
ELEŞTİRMEN: Metni şu ölçütlere göre "geçti / kaldı" diye değerlendir: anlam doğru mu, örnek yaşa uygun mu, 80 kelime sınırına uyulmuş mu, deyimin mecaz anlamı açık mı?
"Kaldı" alan her ölçüt için YAZAR metni düzeltsin. Bütün ölçütler "geçti" olunca ya da en fazla 3 turda dur. Her turda eleştirmenin notlarını göster.
```

SÖYLE: Yazar ve eleştirmen isteminde yapay zekâ iki rol üstleniyor. Ölçütleri siz yazdığınız için kontrolü de siz yapabiliyorsunuz.
NOT: Eleştirmenin “geçti” dediği kelime sınırını kendiniz sayın; deyimin anlamını TDK Güncel Türkçe Sözlük’ten doğrulayın.

## İstem: Döngü tasarım kartı
ARAÇ: ChatGPT / Gemini

```istem
Aşağıdaki görevi bir YZ döngüsü olarak tasarlamama yardım et: "[Haftalık tekrar testi sorularını hazırlamak]".
Şu tabloyu doldur: Hedef | Her turda YZ ne yapar? | Kontrol ölçütü (ölçülebilir) | Durma koşulu | İnsan onayı nerede? | Riskler
Kurallar: Öğrenci kişisel verisi kullanma. Not verme ve karar verme işini YZ’ye bırakma. En fazla 3 tur öner.
```

SOR: Son olarak döngü tasarım kartını branşınızda tekrar eden bir işe uyarlayın: Hedef ne, ölçüt ne, durma koşulu ne, insan onayı nerede?
NOT: Köşeli parantezdeki görevi değiştirin: ödev geri bildirimi, yazılı sorusu hazırlama, ders planı kontrolü gibi.

# İstem kütüphanesi

SÖYLE: 5. bölüme geçiyoruz: İstem kütüphanesi.

## En iyi isteminiz (tür + istem)

```etkinlik
tur: pano
soru: "En iyi isteminiz (tür + istem)"
```

SÖYLE: En iyi üç istemini kaydetmeyen kalmasın. Google Dokümanlar, Keep veya Fikir Panosu; hangisini kullanırsanız. Başlık, istem türü, istem ve araç bilgisini yazın. Döngü tasarım kartınızı da ekleyin.

## İyi istemleri biriktirin
ETİKET: İSTEM KÜTÜPHANESİ
- En iyi 3–5 isteminizi Google Dokümanlar, Keep veya Fikir Panosu’na kaydedin.
- Her kayıt için: **Başlık · Amaç · İstem · Araç · Not**.
- Köşeli parantezli yer tutucular bırakın: [sınıf], [konu], [süre]. Böylece istem her derste yeniden kullanılır.
- **Meta-istem**: Kaydetmeden önce isteminizi YZ’ye değerlendirtin: “Bu istemi 5S’e göre iyileştir.”
> **NEDEN?** Kendi ilinizde eğitim verirken en çok işinize yarayacak kaynak bu kütüphane olacak.
SÖYLE: Kaydetmeden önce meta-istemle isteminizi yapay zekâya değerlendirtin. Bu kütüphane, ilinizde vereceğiniz eğitimde en çok işinize yarayacak şey olacak. Öğleden sonra görsellerle devam ediyoruz.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- 5S modelinin adımları nelerdir?
- Sıfır örnek ile örnekli (few-shot) istem arasındaki fark nedir?
- Zincirleme düşünme istemi neden işe yarar?
- “Tersine” istem hangi durumda işe yarar?
- Bir YZ döngüsüne neden durma koşulu ve dış kontrol koyarız?
SOR: 5S modelinin adımları nelerdir?
CEVAP: Sahneyi kur, Spesifik ol, Sade dil kullan, Sonucu yapılandır, Sürekli geri bildirim ver.
SOR: Sıfır örnek ile örnekli (few-shot) istem arasındaki fark nedir?
CEVAP: Sıfır örnekte örnek verilmez; örnekli istemde istenen biçimi gösteren bir veya birkaç örnek verilir, çıktılar daha tutarlı olur.
SOR: Zincirleme düşünme istemi neden işe yarar?
CEVAP: Modelin akıl yürütme adımlarını görünür kılar; her adımı ayrı ayrı kontrol edip hatanın nerede olduğunu görebiliriz.
SOR: “Tersine” istem hangi durumda işe yarar?
CEVAP: Ne vermeniz gerektiğinden emin olmadığınızda; YZ’nin eksik bilgileri size sormasını sağlayarak istemi tamamlar.
SOR: Bir YZ döngüsüne neden durma koşulu ve dış kontrol koyarız?
CEVAP: Durma koşulu yoksa döngü ya gereksiz uzar ya da ilk turda “oldu” der. YZ kendi hatasını her zaman göremediği için cevap anahtarı, test, rubrik veya öğretmen onayı gerekir.
