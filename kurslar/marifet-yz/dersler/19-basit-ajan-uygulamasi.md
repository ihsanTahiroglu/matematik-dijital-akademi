---
id: 19-basit-ajan-uygulamasi
modul: "M6 · Yapay Zekâ Ajanları ve İnsan Denetimli İş Akışları"
baslik: "Basit ajan uygulaması"
alt_baslik: "Eğitim veya Proje Yönetimine Yönelik Basit Ajan Uygulaması"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g3s4". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Her kursiyerin Antigravity ile yaptırdığı, tarayıcıda çalışan araç (klasörüyle birlikte), onaylanmış uygulama planı ve walkthrough özeti."
kazanimlar:
  - "Eğitim veya proje yönetimine yönelik bir aracı ajana yaptırmak için ölçütlü bir görev tanımı yazar."
  - "Ajanın uygulama planını inceleyip içerik ve sınır yorumlarıyla düzeltir; onaylamadan uygulamaya geçirmez."
  - "Ajanın ürettiği aracı tarayıcıda dener ve geri bildirimle yineleyerek geliştirir."
  - "Kişisel veri ve dış bağlantı sınırlarını görev tanımına yazar ve üründe kontrol eder."
akis:
  - sure: "0–5"
    ad: "Örnek seç"
    amac: "Dört hazır örnek: A) Proje Görev Panosu · B) Konu Tekrar Testi · C) Etkinlik Hazırlık Takvimi · D) Rubrikli Öz Değerlendirme. Herkes birini seçer; isteyen konuyu branşına uyarlar."
  - sure: "5–15"
    ad: "Görev tanımı ve plan"
    amac: "İstemdeki köşeli parantezleri doldur → Planning modunda yeni görev → uygulama planını oku → en az iki yorum (içerik + sınır) → onayla."
  - sure: "15–35"
    ad: "Ajan yapar, biz deneriz"
    amac: "Ajan dosyaları oluşturur (onay pencerelerini okuyarak yanıtla) → index.html’i tarayıcıda aç → en az üç geri bildirimle yinele → walkthrough’daki iddiaları sayfada doğrula."
  - sure: "35–45"
    ad: "Sınırları sına"
    amac: "Kişisel veri alanı var mı? Veri dışarı gidiyor mu? Sayfa yenilenince veri duruyor mu? Yazdırma çalışıyor mu? Ajandan dosyaları açıklamasını iste."
  - sure: "45–50"
    ad: "Galeri ve tartışma"
    amac: "3–4 gönüllü 1’er dakikada ürününü gösterir. Ajan hangi kararları verdi, hangilerini bize bıraktı?"
dosyalar:
  - ad: "Antigravity örnek klasörü: marifet-ajan (ZIP)"
    yol: "dosyalar/marifet-ajan.zip"
    aciklama: "Google Antigravity ile yapılan ajan uygulamaları için çalışma klasörü: 3 kurgusal bilim fuarı toplantı notu (Örnek 1:…"
  - ad: "Proje Ajanı (Apps Script kodu)"
    yol: "dosyalar/proje-ajani.gs"
    aciklama: "B planı (Antigravity çalışmazsa): Google E-Tablolar + Gemini API ile insan onaylı basit ajan: kişisel veri filtresi,…"
kapanis:
  - "Bugünkü ürününüz: Her kursiyerin Antigravity ile yaptırdığı, tarayıcıda çalışan araç (klasörüyle birlikte), onaylanmış uygulama planı ve walkthrough özeti."
  - "Eğitim veya proje yönetimine yönelik bir aracı ajana yaptırmak için ölçütlü bir görev tanımı yazar."
  - "Ajanın uygulama planını inceleyip içerik ve sınır yorumlarıyla düzeltir; onaylamadan uygulamaya geçirmez."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Her kursiyer Google Antigravity ile küçük bir eğitim veya proje yönetimi aracını ajana yaptırır: görev tanımı → uygulama planı → yorumla düzeltme → onay → ajan dosyaları oluşturur → tarayıcıda dene → geri bildirimle yinele. Dört hazır örnekten biri seçilir:…"
---
# Örnek seç

YAP: “Dört örnek” slaytını yansıtın; oylamayı açın.
NOT: 📌 Kod bilmek gerekmez, ama ajanın ne yaptığını sormak gerekir. Ajan her zaman haklı değildir: yanlış soru, hatalı tarih hesabı veya çalışmayan düğme üretebilir. Bu yüzden bir sonraki ders test dersidir. Anlamadığınız bir aracı öğrencilerinize sunmayın. · 📌 Veri sınırı: Araçlar sunucusuz, giriş sistemsiz ve öğrenci adı alanı olmadan yapılır; veriler yalnızca tarayıcıda (localStorage) tutulur. Ajan bir “veritabanı”, “giriş sayfası” veya bulut hizmeti önerirse reddedin. · 📌 Kota: Ücretsiz kullanımda kota dolabilir. Kotası dolan kursiyer kalan adımları eğitmenin yedek klasörüyle kendi bilgisayarında sürdürür; eğitmen her örneğin tamamlanmış hâlini yedekte tutar. · 📌 Komut onayları: Ajan yerel sunucu başlatmak, klasör oluşturmak veya dosya listelemek isteyebilir (zararsız). Paket kurulumu, silme ve internet bağlantısı içeren komutları reddedin. · 📌 Paylaşma: Ürün tek klasördür; zip’leyip Drive’da paylaşılabilir veya ileride Google Sites / GitHub Pages ile yayımlanabilir. Yayımlamadan önce kişisel veri, telif ve doğruluk kontrolü yapın; öğrencilerle kullanacaksanız YAZEK etik beyanını unutmayın. · 📌 B planı: Antigravity çalışmazsa Proje Ajanı e-tablosu (Apps Script + Gemini API) aynı insan onaylı akışı gösterir: kişisel veri filtresi → Gemini ile plan ve taslak → otomatik doğrulama → onay kutusu → Google Doküman → günlük. Kurulum: AI Studio’dan API anahtarı → yeni e-tablo → Uzantılar → Apps Script → kodu yapıştır → kaydet → e-tabloyu yenile → menüden Kurulum ve anahtarı kaydet.

## Ajana ne yaptıracağız?
ETİKET: DÖRT ÖRNEK

| Örnek | Ne işe yarar? |
|---|---|
| A · Görev Panosu | Görevleri “yapılacak, yapılıyor, bitti” sütunlarında gösterir |
| B · Konu Tekrar Testi | 10 soruluk, anında geri bildirimli test |
| C · Hazırlık Takvimi | Etkinlik tarihinden geriye haftalık plan |
| D · Öz Değerlendirme | Grubun kendini 4 ölçütle değerlendirmesi |

> **ORTAK KURALLAR** Öğrenci adı yok · veri yalnız tarayıcıda · önce plan ve onay.
SÖYLE: Bugün ajana gerçekten kullanabileceğiniz bir araç yaptıracağız. Dört örnek var: Proje görev panosu, önceki derste ürettiğimiz gorevler.csv’yi Kanban panoya çeviriyor. Konu tekrar testi, branşınızdan on soruluk bir test. Hazırlık takvimi, etkinlik tarihinden geriye haftalık plan çıkarıyor. Rubrikli öz değerlendirme ise proje gruplarının kendini değerlendirmesi için.

## Ajanınıza hangi aracı yaptıracaksınız?

```etkinlik
tur: oylama
soru: "Ajanınıza hangi aracı yaptıracaksınız?"
secenekler:
  - "A · Proje Görev Panosu"
  - "B · Konu Tekrar Testi"
  - "C · Etkinlik Hazırlık Takvimi"
  - "D · Rubrikli Öz Değerlendirme"
```

SÖYLE: Hepsinin ortak kuralları var: öğrenci adı yok, veriler yalnızca tarayıcıda, dış kütüphane ve internet yok, önce plan ve onay.

# Görev tanımı ve plan

SÖYLE: 2. bölüme geçiyoruz: Görev tanımı ve plan.

## Plana iki yorum
ETİKET: PLAN
- Planı baştan sona okuyun.
- **İçerik yorumu**: “Sorular 7. sınıf düzeyinde olsun.”
- **Sınır yorumu**: “Öğrenci adı alanı olmasın.”
> **NEDEN?** Planda düzeltmek, bitmiş işi düzeltmekten çok daha kolaydır.
GÖRSEL: gorsel/plana-yorum.svg | Plana iki yorum
SÖYLE: Seçtiğiniz örneğin istemindeki köşeli parantezleri doldurun ve Planning modunda yeni bir görev olarak gönderin.
SÖYLE: Plan geldiğinde iki yorum yazın: biri içerikle ilgili, biri sınırlarla ilgili. Planda düzeltmek, yazılmış kodu düzeltmekten çok daha kolaydır. Plan güncellenince onaylayın.

# Ajan yapar, biz deneriz

YAP: Bir kursiyerin ekranını yansıtıp onay pencerelerini birlikte okuyun.

## Dene → geri bildir → tekrar dene
ETİKET: DENE VE SÖYLE
- Sayfayı açın ve bir öğretmen gibi kullanın.
- Her seferinde **tek** geri bildirim gönderin.
- Ajan “yaptım” dediğinde sayfada kendiniz bakın.
> **TEK CÜMLE** Küçük adım, sık kontrol.
GÖRSEL: gorsel/dene-geri-bildir.svg | Dene → geri bildir → tekrar dene
SÖYLE: Ajan dosyaları oluşturuyor. Yerel bir sunucu başlatmak isteyebilir; bu zararsız. Paket kurmak isterse reddedin ve “dış kütüphane kullanma” deyin.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Google Antigravity](https://antigravity.google): Google’ın ajan öncelikli geliştirme platformu; 2.0 sürümü (Mayıs 2026) Windows, macOS ve Linux için masaüstü…
- [Google Gemini](https://gemini.google.com): Google’ın sohbet botu. Görsel üretme/düzenleme, Canvas (web sayfası, infografik), Derin Araştırma ve…
YAP: Herkesin araçlara girdiğini ve bağlantıları açtığını kontrol edin.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. Dört örnekten birini seçin (A Proje Görev Panosu · B Konu Tekrar Testi · C Etkinlik Hazırlık Takvimi · D Rubrikli Öz Değerlendirme) isterseniz “Görev tanımı şablonu” ile konuyu branşınıza uyarlayın.
2. Antigravity’de `marifet-ajan` klasörü açıkken **yeni bir görev** başlatın (Planning). Seçtiğiniz örneğin istemini köşeli parantezleri doldurarak gönderin.
3. Uygulama planını okuyun. En az **iki yorum** yazın: biri içerikle (ör. “sorular 7. sınıf düzeyinde olsun”), biri sınırlarla (ör. “öğrenci adı alanı olmasın”). Plan güncellenince onaylayın.
4. Ajan dosyaları oluştururken onay pencerelerini okuyarak yanıtlayın. Yerel bir sunucu başlatmak (ör. `python -m http.server`) zararsızdır; paket kurmak isterse reddedip “dış kütüphane kullanma” deyin.
5. Bitince oluşan klasördeki `index.html`’i tarayıcıda açın (çift tıklayın veya ajanın verdiği yerel adresi kullanın). Aracı bir öğretmen gibi kullanın.
> **Ürün** Her kursiyerin Antigravity ile yaptırdığı, tarayıcıda çalışan araç (klasörüyle birlikte), onaylanmış uygulama planı ve walkthrough özeti.
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. “Geri bildirim örnekleri”nden en az üçünü **ayrı ayrı** gönderin; her değişiklikten sonra sayfayı yenileyip deneyin. Küçük düzeltmelerde Fast modu yeterlidir.
2. Ajanın **walkthrough** (yapılanların özeti) artifact’ını okuyun; söylediklerini sayfada tek tek doğrulayın.
3. “Ajandan açıklama iste” istemiyle hangi dosyada ne olduğunu, verilerin nerede tutulduğunu ve dışarıya bağlantı olup olmadığını öğrenin.
4. Galeri: 3–4 gönüllü 1’er dakikada ürününü gösterir ve şu soruyu yanıtlar: Ajan hangi kararları verdi, hangilerini bize bıraktı?
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## Çalışma metni
ETİKET: MATERYAL
- **Ajanın bileşenleri bu uygulamada:** *Model* = Antigravity’de seçili Gemini modeli · *Talimat* = görev tanımınız ve plan yorumlarınız · *Araçlar* = dosya oluşturma/düzenleme, terminal, tarayıcı · *İnsan onayı* = plan onayı ve komut onayları · *Bellek/iz* = görev listesi, uygulama planı, walkthrough.
SÖYLE: index.html’i açın ve aracı bir öğretmen gibi kullanın. Sonra geri bildirim verin; ama her seferinde tek bir şey: yazıyı büyüt, renkleri değiştir, telefonda düzgün görünsün. Her değişiklikten sonra sayfayı yenileyip deneyin.

## İstem: Görev tanımı şablonu
ARAÇ: Antigravity – Agent Manager (Planning)

```istem
HEDEF: [Kim için, hangi sorunu çözen bir araç?]
BAĞLAM: [Okul türü, sınıf düzeyi, proje]
GİRDİ: [Kullanılacak dosya veya bilgiler]
ÇIKTI: Tek klasörde çalışan, Türkçe arayüzlü bir web sayfası ([klasör]/index.html). [Ekranlar ve özellikler]
SINIRLAR:
- Kişisel veri istemesin; öğrenci adı/numarası alanı olmasın.
- Veriler yalnızca bu tarayıcıda (localStorage) tutulsun; hiçbir sunucuya veri gönderilmesin.
- Dış kütüphane, internet bağlantısı ve paket kurulumu kullanma.
- Var olan dosyaları silme.
ONAY: Önce uygulama planı hazırla ve onayımı bekle.
BİTTİ ÖLÇÜTÜ: [Tarayıcıda açılıyor ve şu işler çalışıyor: …]
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Örnek A – Proje Görev Panosu
ARAÇ: Antigravity – Agent Manager (Planning)

```istem
HEDEF: Bilim fuarı ekibi için bir proje görev panosu (Kanban).
GİRDİ: Bu klasördeki gorevler.csv (önceki derste oluşturduk).
ÇIKTI: pano/index.html – üç sütun: Yapılacak, Yapılıyor, Bitti. Kartlar sürükle-bırak ile taşınabilsin. Kartta görev, sorumlu rol ve son tarih görünsün; son tarihi geçmiş veya DOĞRULANACAK olan kartlar renkle işaretlensin. "CSV içe aktar", "CSV dışa aktar" ve "Yazdır" düğmeleri olsun.
SINIRLAR: Kişi adı alanı olmasın; veriler yalnızca tarayıcıda (localStorage) kalsın, hiçbir yere gönderilmesin; dış kütüphane kullanma; var olan dosyaları silme.
ONAY: Önce uygulama planı hazırla ve onayımı bekle.
BİTTİ ÖLÇÜTÜ: gorevler.csv içe aktarılınca bütün görevler doğru sütunda; bir kart taşınınca sayfa yenilense de yerinde kalıyor.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Örnek B – Konu Tekrar Testi
ARAÇ: Antigravity – Agent Manager (Planning)

```istem
HEDEF: [7. sınıf] öğrencileri için [Fen Bilimleri – Fotosentez] konu tekrar testi.
ÇIKTI: test/index.html – 10 çoktan seçmeli soru (4 seçenek). Sorular ayrı bir sorular.json dosyasında olsun ki öğretmen kolayca değiştirebilsin. Öğrenci bir seçeneği seçince doğru/yanlış ve kısa bir açıklama görsün; sonda puan ve yanlış yaptığı soruların listesi çıksın. "Yeniden başla" düğmesi olsun.
SINIRLAR: Öğrenci adı veya numarası istenmesin; sonuçlar hiçbir yere kaydedilmesin ve gönderilmesin; dış kütüphane kullanma. Soruları [kazanım] ile sınırla; her doğru cevabı açıklamada gerekçelendir.
ONAY: Önce uygulama planını ve 10 sorunun listesini göster, onayımı bekle.
BİTTİ ÖLÇÜTÜ: 10 soru sırayla çalışıyor, puan doğru hesaplanıyor, sorular.json değişince test de değişiyor.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Soruların ve cevap anahtarının doğruluğunu branş öğretmeni olarak siz kontrol edin; ajan yanlış soru veya yanlış cevap yazabilir.

## İstem: Örnek C – Etkinlik Hazırlık Takvimi
ARAÇ: Antigravity – Agent Manager (Planning)

```istem
HEDEF: Okul etkinlikleri için geriye doğru hazırlık takvimi oluşturucu.
ÇIKTI: takvim/index.html – Kullanıcı etkinlik adını, etkinlik tarihini ve hazırlık süresini (hafta) girer; sayfa etkinlik tarihinden geriye doğru haftalık görev planı tablosu çıkarır (hafta, tarih aralığı, görevler, sorumlu rol). Görev şablonu düzenlenebilsin (ör. "Duyuru hazırla", "Malzeme listesi", "Veli izin formu", "Prova"). Kullanıcı bir haftayı "tatil" diye işaretleyebilsin. "Yazdır" ve "CSV dışa aktar" düğmeleri olsun.
SINIRLAR: Kişi adı yok; veriler yalnızca tarayıcıda; dış kütüphane yok; var olan dosyaları silme.
ONAY: Önce uygulama planı hazırla ve onayımı bekle.
BİTTİ ÖLÇÜTÜ: 15.04.2027 tarihi ve 8 hafta girilince 8 satırlık, tarihleri doğru bir tablo çıkıyor.
```

SÖYLE: Walkthrough’u okuyun: Ajan “şunu yaptım” diyor. Gerçekten yapmış mı? Tek tek kontrol edin.
NOT: Tarih hesabını bir hafta için elle kontrol edin; ajan hafta başlangıcını veya tatilleri yanlış hesaplayabilir.

## İstem: Örnek D – Rubrikli Öz Değerlendirme
ARAÇ: Antigravity – Agent Manager (Planning)

```istem
HEDEF: Proje gruplarının kendi çalışmalarını rubrikle değerlendirmesi.
ÇIKTI: rubrik/index.html – 4 ölçüt ([Problem tanımı, Yöntem, İş birliği, Sunum]) ve 4 düzey (Başlangıç, Gelişen, Yeterli, İleri). Her düzeyin açıklaması görünsün. Grup seçimlerini yapınca toplam puan, en güçlü ölçüt ve gelişim için 2 öneri çıksın. Sonuç yazdırılabilsin. Rubrik metinleri ayrı bir rubrik.json dosyasında olsun.
SINIRLAR: Grup adı serbest metin olabilir ama öğrenci adı istenmesin; hiçbir veri kaydedilmesin veya gönderilmesin; dış kütüphane yok.
ONAY: Önce uygulama planını ve rubrik metinlerini göster, onayımı bekle.
BİTTİ ÖLÇÜTÜ: Bütün seçimler yapılınca puan doğru; öneriler seçilen düzeylere uygun.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Geri bildirim örnekleri (yineleme)
ARAÇ: Antigravity – aynı konuşma (Fast)

```istem
Yazı boyutunu büyüt; sayfa etkileşimli tahtada da rahat okunsun.

Renkleri okul renklerine çevir: [lacivert ve turuncu].

Telefonda da düzgün görünsün (dar ekranda sütunlar alt alta).

Yazdırınca düğmeler görünmesin, yalnız içerik çıksın.

Boş bir form gönderilirse anlaşılır bir Türkçe uyarı göster.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Her geri bildirimi ayrı mesaj olarak gönderin; her seferinde sayfayı yenileyip deneyin.

## İstem: Ajandan açıklama iste
ARAÇ: Antigravity – aynı konuşma

```istem
Bu klasörde oluşturduğun dosyaları kod bilmeyen bir öğretmene açıkla: Her dosya ne işe yarıyor? Veriler nerede saklanıyor? İnternete herhangi bir bağlantı veya veri gönderimi var mı? Öğretmenin değiştirebileceği yerler (sorular, rubrik, görev şablonu) hangi dosyada? En fazla 8 madde yaz; hiçbir dosyayı değiştirme.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Görev tanımında “dış kütüphane kullanma” yazıyor; ajan “npm install …” komutu için onay…

```etkinlik
tur: yoklama
soru: "Görev tanımında “dış kütüphane kullanma” yazıyor; ajan “npm install …” komutu için onay istiyor. Ne yaparsınız?"
etiket: VAKA
secenekler:
  - "Onaylarım"
  - "Reddeder, kuralı hatırlatırım"
  - "“Always proceed”e geçerim"
  - "Klasörü silerim"
  - "Bilgisayarı yeniden başlatırım"
dogru: 2
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

# Sınırları sına

SÖYLE: 4. bölüme geçiyoruz: Sınırları sına.

## Aracı sınayın
ETİKET: SINIRLAR

| Soru | Nasıl bakarım? |
|---|---|
| Kişisel veri istiyor mu? | Formdaki alanlara bakın |
| Veri dışarı gidiyor mu? | Ajana sorun |
| Yenileyince veri duruyor mu? | Bir şey ekleyip sayfayı yenileyin |

> **AKILDA TUT** Anlamadığınız bir aracı öğrencilerinize vermeyin.
GÖRSEL: gorsel/araci-sina.svg | Aracı öğrenciye vermeden önce
SOR: Şimdi aracınızı sınayın: Kişisel veri istiyor mu? Veri dışarı gidiyor mu? Ajana sorun: “İnternete bir bağlantı ya da veri gönderimi var mı?” Bir şey ekleyip sayfayı yenileyin; veri duruyor mu?
SÖYLE: “Ajandan açıklama iste” istemini de gönderin: Hangi dosyada ne var, siz neyi nereden değiştirebilirsiniz? Anlamadığınız bir aracı öğrencilerinize sunmayın.

# Galeri ve tartışma

YAP: Galeri: 3–4 gönüllü, birer dakika.

## Ajan hangi kararı kendisi verdi, hangisini size bıraktı?

```etkinlik
tur: pano
soru: "Ajan hangi kararı kendisi verdi, hangisini size bıraktı?"
```

SOR: Gönüllüler ürününü göstersin ve şu soruyu yanıtlasın: Ajan hangi kararları kendisi verdi, hangilerini size sordu, hangisini ona bırakmamalıydınız?

## Ajan neye karar verdi, neye vermedi?
ETİKET: TARTIŞMA
- Hangi kararları ajan kendisi verdi?
- Hangilerini size sordu?
- Hangi kararı ona bırakmamalıydınız?
> **AKILDA TUT** Ajan yapar, insan karar verir.
GÖRSEL: gorsel/karar-kimde.svg | Ajan yapar, insan karar verir
SÖYLE: Bir sonraki derste bu araçları test edeceğiz. Çünkü ajan yapar; ama karar ve sorumluluk bizde.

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
- Uygulama planına yorum yazmak neden önemlidir?
- Ajanın yaptığı bir aracı öğrencilerle kullanmadan önce ne yapılmalı?
- Bu uygulamada insan onayı hangi noktalardadır?
SOR: Uygulama planına yorum yazmak neden önemlidir?
CEVAP: Ajan işe başlamadan yanlış anlamalar düzeltilir; insan kararı planı şekillendirir, sonradan düzeltme maliyeti azalır.
SOR: Ajanın yaptığı bir aracı öğrencilerle kullanmadan önce ne yapılmalı?
CEVAP: Tarayıcıda denenmeli, kişisel veri ve dış bağlantı kontrol edilmeli, ne yaptığı anlaşılmalı ve test planından geçirilmeli.
SOR: Bu uygulamada insan onayı hangi noktalardadır?
CEVAP: Uygulama planının onayı ve terminal komutları/dosya işlemleri için onay pencereleri; aracı kullanma ve yayımlama kararı da insandadır.
