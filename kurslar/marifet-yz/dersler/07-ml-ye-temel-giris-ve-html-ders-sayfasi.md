---
id: 07-ml-ye-temel-giris-ve-html-ders-sayfasi
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "ML’ye temel giriş ve HTML ders sayfası"
alt_baslik: "Problem Türleri ve Temel Veri Ön İşleme"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g2s3". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "GitHub Pages’te yayımlanan, Antigravity ile üretilip kursiyerce kontrol edilmiş “Makine Nasıl Öğrenir?” ders sayfası (kullaniciadi.github.io/ml-sayfam) ve telefonda kamerayla çalışan Akıllı Yaya Geçidi web sürümü (kullaniciadi.github.io/akilli-yaya-gecidi)."
kazanimlar:
  - "Yapay zekânın günlük hayattaki kullanımlarını örneklerle açıklar."
  - "Kural yazmak ile örneklerden öğrenmeyi karşılaştırır."
  - "Sınıflandırma, regresyon, kümeleme ve boyut azaltmayı “Hangisi? Kaç? Kimler benzer? Nasıl sadeleşir?” sorularıyla ve günlük örneklerle ayırt eder."
  - "Bir YZ ajanına (Antigravity) HTML ders sayfası ürettirir, içeriği kontrol eder ve GitHub Pages’te yayımlar."
  - "Spyder’da çalışan bir Python uygulamasının web sürümünü GitHub Pages’te ücretsiz yayımlar, telefonda dener ve kendi projesine uyarlar."
akis:
  - sure: "0–2"
    ad: "Yapay zekâ nedir?"
    amac: "Görüş oylaması: Yapay zekâ gerçekten “akıllı” mı? Günlük örnekler: gülümseyince çeken kamera, tabelayı çeviren kamera, satranç. Kısa tarih: Turing 1950, Cahit Arf 1959, Deep Blue 1997."
  - sure: "2–4"
    ad: "Kural mı, örnek mi?"
    amac: "Görüş oylaması: Spam filtresi nasıl karar verir? “Parlaksa metaldir.” kuralı parlak plastikte bozulur; makine öğrenmesinde kuralı model örneklerden çıkarır."
  - sure: "4–6"
    ad: "Hayatımızda ML"
    amac: "Yüz tanıma kilidi, spam filtresi, çeviri, öneriler. İç içe üç halka: yapay zekâ, makine öğrenmesi, derin öğrenme."
  - sure: "6–14"
    ad: "Dört problem türü"
    amac: "Tahmin: “Bu ev kaç lira eder?” sorusunun cevabı nasıl bir şeydir? Sınıflandırma (Hangisi?), regresyon (Kaç?), kümeleme (Kimler benzer?) ve boyut azaltma (Nasıl sadeleşir?): tanım, günlük örnekler, algoritma adları.…"
  - sure: "14–30"
    ad: "HTML ders sayfası (Antigravity)"
    amac: "Masaüstünde boş ml-sayfam klasörü → Antigravity → Open Folder → “ML ders sayfası” istemi → planı oku, onayla → index.html’yi tarayıcıda aç ve içeriği kontrol et → gerekirse “Düzeltme” istemi."
  - sure: "30–40"
    ad: "GitHub’da yayın"
    amac: "github.com/signup ile hesap → New repository: ml-sayfam (Public) → Add file → Upload files → index.html → Commit. Settings → Pages → main → Save → kullaniciadi.github.io/ml-sayfam adresini telefonda aç; Fikir Panosu’na…"
  - sure: "40–50"
    ad: "Spyder uygulamasını yayına al"
    amac: "Tahmin: akilli_trafik.py GitHub Pages’e yüklenirse çalışır mı? Pages Python çalıştırmaz; YZ ile dönüştürülmüş web sürümü (index.html) tarayıcıda çalışır. Adım 41–46: canlı örneği dene → yeni depo akilli-yaya-gecidi →…"
dosyalar:
  - ad: "Spyder projesi: adım adım kılavuz"
    yol: "dosyalar/spyder-proje/index.html"
    aciklama: "46 adım, 7 uygulama (numaralar slaytlarla aynı; her adımda kopyalanacak komut, doğru sonuç ve olmazsa ne yapılacağı):…"
  - ad: "Örnek ML ders sayfası (GitHub Pages için)"
    yol: "dosyalar/ml-sayfam/index.html"
    aciklama: "Antigravity ile üretilebilecek “Makine Nasıl Öğrenir?” sayfasının örneği: problem türleri, mini test ve Teachable…"
  - ad: "Akıllı Yaya Geçidi: web sürümü (GitHub Pages için)"
    yol: "dosyalar/akilli-yaya-gecidi/index.html"
    aciklama: "Spyder’daki akilli_trafik.py’nin tarayıcıda çalışan sürümü: açık avuç → talep sesi → 5 sn kırmızı → 30 sn yeşil. Model…"
  - ad: "Yazdırılabilir Kartlar ve Kanvaslar"
    yol: "araclar/kartlar.html"
    aciklama: "ML senaryo kartları, ajan senaryo kartları, STEM vaka kartları, etik vaka kartları, ML Problem Kanvası, Ajan Tasarım…"
kapanis:
  - "Bugünkü ürününüz: GitHub Pages’te yayımlanan, Antigravity ile üretilip kursiyerce kontrol edilmiş “Makine Nasıl Öğrenir?” ders sayfası (kullaniciadi.github.io/ml-sayfam) ve…"
  - "Yapay zekânın günlük hayattaki kullanımlarını örneklerle açıklar."
  - "Kural yazmak ile örneklerden öğrenmeyi karşılaştırır."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Yapay zekâ günlük örneklerle tanıtılır. Makine öğrenmesi tek fikirle anlatılır: Kural yazmıyoruz, örnek gösteriyoruz. Hayatımızdaki örnekler, iç içe üç halka (yapay zekâ, makine öğrenmesi, derin öğrenme), dört problem türü (sınıflandırma, regresyon,…"
---
# Yapay zekâ nedir?

SÖYLE: İlk bölümle başlıyoruz: Yapay zekâ nedir?.
NOT: 📌 Çizelgede: M4’ün ilk bloğu 15 dakikalık bir makine öğrenmesi girişiyle açılır (ML nedir, nasıl öğrenir, hayatımızda ML, YZ–ML–DL, öğrenme biçimleri). Bu dersin ilk 6 dakikası o girişin hatırlatmasıdır: Oylamalarla anlaşıldığını kontrol edip problem türlerine geçin. · 📌 Giriş tarihçesi: A. M. Turing, “Computing Machinery and Intelligence”, *Mind*, 1950 (“Makineler düşünebilir mi?”); Cahit Arf, “Makine Düşünebilir mi ve Nasıl Düşünebilir?”, Atatürk Üniversitesi 1958–1959 halk konferansları, Erzurum, 1959; IBM Deep Blue, Garri Kasparov’u Mayıs 1997’deki altı oyunluk maçta 3,5–2,5 yendi. · 📌 Kaynak kitap: MEB Mesleki ve Teknik Eğitim Genel Müdürlüğü, *Yapay Zekâ ve Makine Öğrenmesi 11-12 Ders Materyali* (Bilişim Teknolojileri Alanı; yazarlar M. Altun, M. Nacar, O. Çakar; ISBN 978-975-11-7116-0), 2. Öğrenme Birimi. Bu dersteki bazı örnek fikirleri (spam filtresi, öneri sistemleri) bu kitaptan uyarlanmıştır; metin kitaptan alınmamıştır. PDF (meslek.meb.gov.tr).pdf) · 📌 Araçları tek cümleyle anlatın: *GitHub* – dosyaların sürüm geçmişiyle saklandığı çevrim içi dosya dolabı; *GitHub Pages* – o dolaptaki index.html’yi herkesin açabileceği bir web adresinde yayımlar. *Antigravity* – istediğinizi planlayıp dosyaları kendisi yazan YZ ajanı; siz planı ve sonucu onaylarsınız. *HTML* – web sayfalarının dili; index.html tek dosyada yazı, biçim (CSS) ve etkileşimi (JavaScript) taşır. Teachable Machine kendi dersinde tanıtılır. · 📌 GitHub: Ücretsizdir; kullanım koşullarında 13 yaş alt sınırı vardır. Kullanıcı adı yayın adresinde görünür (kullaniciadi.github.io). Hesap güvenliği için GitHub ileride iki adımlı doğrulama (2FA) isteyebilir; telefona bir doğrulama uygulaması kurmak yeterlidir. · 📌 GitHub Pages: Ücretsiz planda yalnız Public depolarda çalışır; yani sayfa ve depodaki tüm dosyalar herkese açıktır. Öğrenci adı, fotoğrafı, not gibi kişisel veri koymayın. Ana dosyanın adı mutlaka index.html olmalıdır. İlk yayın 1–2 dakika sürer; sonraki güncellemeler de birkaç dakikada yansır (sayfayı yenileyin). · 📌 Antigravity hazırlığı: Kurulum yönetici izni ister; laboratuvar bilgisayarlarına kurstan önce kurulmalı ve kişisel Google hesabıyla (18+) bir kez giriş denenmelidir. Okul/kurum hesaplarında kapalı olabilir. Ayrıntılı ayarlar (onay seçenekleri, Planning modu) 3. gün ajan derslerinde işlenir; bu derste yalnız Request review açık olsun. · 📌 B planı: Antigravity açılmazsa “B planı: sohbet botuyla sayfa” istemini Gemini veya ChatGPT’de kullanın ya da örnek ders sayfasını indirip (tarayıcıda Ctrl+S, ad: index.html) GitHub’a yükleyin. Önemli olan yayın akışını yaşamaktır. · 📌 GitHub hesabı derse hazır gelsin: Bu derste iki yayın var (ders sayfası ve yaya geçidi). 1. gün sonunda kursiyerlerden GitHub hesabını açıp e-postayla doğrulamalarını isteyin; derste yaklaşık 8 dakika kazandırır. · 📌 Spyder’dan web’e: GitHub Pages yalnız HTML, CSS ve JavaScript dosyalarını sunar; Python kodunu çalıştırmaz. Bu yüzden akilli_trafik.py’nin web sürümü ayrı bir dosyadır (index.html): Kamera tarayıcı izniyle (getUserMedia), el tanıma MediaPipe’ın JavaScript sürümüyle, ışık ve sayaç HTML ile çalışır. Aynı akış korunur: açık avuç yarım saniye → talep sesi → 5 sn kırmızı → 30 sn yeşil. Kod hazır verilir; dönüştürmeyi katılımcı yapmaz. Diğer uygulamalar (Paint, piyano, yüz analizi) “Spyder uygulamasını web’e taşı” istemiyle aynı yoldan geçer. · 📌 Kamera ve gizlilik: Tarayıcı kamerayı yalnız https:// adreslerde açar; GitHub Pages adresi bu yüzden uygundur, dosyaya çift tıklayarak açmak uygun değildir. Model ve kütüphane ilk açılışta internetten (jsDelivr ve Google sunucusu) iner; kamera görüntüsü hiçbir yere gönderilmez ve kaydedilmez. Okul ağı bu adresleri engelliyorsa model yüklenmez: telefonun mobil verisiyle deneyin. · 📌 Sınır: Eğitim simülasyonudur; gerçek yaya geçidinde ya da güvenlik sisteminde kullanılmaz. Sekme arka plana alınınca tarayıcı zamanlayıcıları yavaşlatabilir. Uygulama, engelli bireyler için temassız kullanım fikrini okul projesine, sergiye ya da derse tek bir bağlantıyla taşımak içindir. · 📌 Zaman: Yayın adımları (42–45) yaklaşık 6 dakikadır. Süre yetmezse 46. adımı ve diğer uygulamaları dönüştürmeyi ders sonrasına bırakın; canlı örnek (Adım 41) herkesin telefonunda açılsın. · 📌 Doğrulama: Web sürümü Chromium’da sahte kamerayla denendi: Model yüklendi, “Sistem hazır” mesajı geldi; açık avuç senaryosunda talep, 5 sn kırmızı, 30 sn yeşil ve kırmızıya dönüş sırayla çalıştı; telefon genişliğinde yatay kaydırma yok. Gerçek el, ses ve gerçek bir GitHub Pages yayını cihazda denenmedi; ders öncesi bir kez telefonda deneyin. · 📌 Örnek bankası (soru sorulursa ya da yeni örnek gerekirse): 1) Spam e-posta → sınıflandırma · 2) Ev fiyatı tahmini → regresyon · 3) Müşterileri alışkanlıklarına göre gruplama → kümeleme · 4) Yaprak fotoğrafından hastalık tespiti → sınıflandırma · 5) Yarınki sıcaklık → regresyon · 6) Kitapları konu benzerliğine göre gruplama → kümeleme · 7) El yazısı rakam tanıma → sınıflandırma · 8) Okulun aylık elektrik tüketimi → regresyon · 9) Gruba uymayan şüpheli kart harcamasını fark etmek → kümeleme (anomali tespiti) · 10) Çiçeğin 4 ölçüsünü tek grafikte görmek → boyut azaltma. · 📌 Algoritmalar tek cümleyle (sorulursa; ezber beklenmez): *Karar ağacı* evet/hayır sorularıyla dallanır (Orange dersi). *Rastgele Orman*: çok sayıda karar ağacı oylar. *Gradyan Güçlendirme*: ağaçlar sırayla eklenir, her biri öncekinin hatasını düzeltir. *KNN*: yeni örneğe en çok benzeyen örneklerin çoğunluğuna bakar. *SVM*: iki sınıf arasına en geniş boşluklu sınırı çizer. *Lojistik Regresyon*: adına rağmen sınıflandırma yapar; bir sınıfa ait olma olasılığını hesaplar. *Doğrusal Regresyon*: noktalara en uygun düz çizgiyi çeker; *Ridge/Lasso* onun katsayıları küçülterek ezberlemeyi azaltan türleridir; *SVR* SVM’nin sayı tahmin eden türüdür. *K-Means*: K merkez seçer, her noktayı en yakın merkeze bağlar, merkezleri güncelleyerek tekrarlar. *Hiyerarşik kümeleme*: en benzer ikiliden başlayıp grupları adım adım birleştirir. *DBSCAN*: sık noktaları grup sayar, seyrek kalanları aykırı bırakır. *Spektral kümeleme*: benzerlik ağına bakar; halka gibi iç içe grupları da ayırabilir. *PCA*: sütunları verinin en çok değiştiği yönlerde birkaç yeni eksende özetler. *t-SNE* ve *Isomap*: birbirine yakın örnekleri 2 boyutlu grafikte de yakın tutar. · 📌 2 bloklu şubeler: Makine öğrenmesine 2 blok verilen şubelerde Spyder’ın 2. dersi (Akıllı Yaya Geçidi) işlenmez. “Spyder uygulamasını yayına al” aşamasında uygulamayı canlı örnekle tanıtın; Spyder sürümü kılavuzun 21–22. adımlarındadır. · 📌 Sık yanılgı: “Sınıflandırma ile kümeleme aynı şey.” Fark: sınıflandırmada sınıflar (etiketler) önceden bellidir; kümelemede veri kendi benzerliğine göre gruplanır.

## Sizce yapay zekâ gerçekten “akıllı” mı?

```etkinlik
tur: oylama
soru: "Sizce yapay zekâ gerçekten “akıllı” mı?"
secenekler:
  - "Evet, insan gibi anlıyor ve düşünüyor"
  - "Hayır, çok hızlı örüntü bulan bir sistem"
  - "Bazı işlerde insandan iyi, bazılarında çok zayıf"
  - "Emin değilim"
```

SOR: Önce bir oylama: Sizce yapay zekâ gerçekten “akıllı” mı?
SÖYLE: Sonuçlara bakalım. Yapay zekâ; görme, anlama ve karar verme gibi işleri yapan sistemlerin genel adı. Telefonunuz gülümsediğinizde fotoğrafı kendisi çekiyor; çeviri uygulaması kameraya tuttuğunuz tabelayı anında çeviriyor; satranç programı en iyi hamleyi seçiyor.
NOT: YZ örüntüyü çok hızlı bulur; satrançta insanı geçer ama ne yaptığını insan gibi anlamaz.

## Yapay zekâ ne yapar?
ETİKET: YAPAY ZEKÂ

| İş | Bugün YZ ne yapıyor? |
|---|---|
| Görme | Gülümsediğinizde fotoğrafı kendisi çeker |
| Anlama | Kameraya tutulan tabelayı çevirir |
| Karar verme | Satrançta en iyi hamleyi seçer |

> **TARTIŞMA** YZ örüntüyü çok hızlı bulur; ama ne yaptığını insan gibi anlamaz.
GÖRSEL: gorsel/yz-zaman-cizelgesi.svg | Makineler düşünebilir mi?
SÖYLE: Soru yeni değil. Alan Turing 1950’de “Makineler düşünebilir mi?” diye sordu. Cahit Arf 1959’da Erzurum’da aynı soruyu tartıştı. 1997’de Deep Blue dünya satranç şampiyonu Kasparov’u yendi.
SÖYLE: YZ örüntüyü çok hızlı bulur ama ne yaptığını bizim gibi anlamaz. Bugünkü YZ’nin çoğu kuralla değil, örneklerden öğrenerek çalışıyor; buna makine öğrenmesi diyoruz.

# Kural mı, örnek mi?

SÖYLE: Modülün örneğiyle deneyelim: Bir kamera atıkları kâğıt, plastik ve metal diye ayıracak. Bir kural yazın: “Parlaksa metaldir.” gibi.

## Sizce e-posta kutunuzdaki spam filtresi nasıl karar veriyor?

```etkinlik
tur: oylama
soru: "Sizce e-posta kutunuzdaki spam filtresi nasıl karar veriyor?"
secenekler:
  - "Bir programcının yazdığı kurallarla"
  - "Etiketli milyonlarca e-postadan öğrenen bir modelle"
  - "İkisinin birlikte kullanılmasıyla"
  - "Emin değilim"
```

SOR: Şimdi bir oylama daha: Sizce e-posta kutunuzdaki spam filtresi nasıl karar veriyor?
SÖYLE: Sonuçlara bakalım. Spamcı “kazandınız” yerine “k@zandınız” yazınca kural boşa çıkıyor; model ise milyonlarca örnekten bu hileleri de öğreniyor.
NOT: Günümüz filtreleri ağırlıkla makine öğrenmesi kullanır; bilinen zararlı adresleri engellemek gibi kesin kurallar yanında çalışır.

## Kural mı yazarız, örnek mi gösteririz?
ETİKET: MAKİNE ÖĞRENMESİ

| Klasik program | Makine öğrenmesi |
|---|---|
| İnsan kuralı yazar: “Parlaksa metaldir.” | Modele etiketli atık fotoğrafları gösterilir. |
| Parlak plastik gelince kural bozulur. | Kuralı model örneklerden çıkarır. |

> **TEK CÜMLE** Kural yazmıyoruz, örnek gösteriyoruz.
GÖRSEL: gorsel/ml-kural-ornek.svg | Kuralı kim yazıyor?
YAP: Parlak plastik ambalajı ve boyalı (mat) metal kutuyu gösterin.
SÖYLE: Kural “parlaksa metaldir” diyordu; bu parlak ambalaj plastik, bu mat kutu metal. Kural bozuldu. Makine öğrenmesinde kural yazmıyoruz, örnek gösteriyoruz; kuralı model çıkarıyor.

# Hayatımızda ML

SÖYLE: 3. bölüme geçiyoruz: Hayatımızda ML.

## Her gün kullandığımız makine öğrenmesi
ETİKET: HAYATIMIZDA ML

| Uygulama | Ne yapar? |
|---|---|
| Yüz tanıma kilidi | Yüzünüzü tanır, telefonu açar |
| Spam filtresi | İstenmeyen e-postayı ayırır |
| Çeviri | Cümleyi başka dile çevirir |
| Öneriler | Beğenebileceğiniz videoyu önerir |

> **ORTAK NOKTA** Hepsi kuralla değil, örneklerden öğrenerek çalışır.
GÖRSEL: gorsel/hayatimizda-ml.svg | Her gün kullandığımız ML
SÖYLE: Makine öğrenmesini her gün kullanıyoruz: Telefonu yüzünüzle açıyorsanız, e-postanız spamı ayırıyorsa, çeviri cümlenizi çeviriyorsa, size beğenebileceğiniz bir video öneriliyorsa; arkasında örneklerden öğrenmiş bir model var.

## İç içe üç halka
ETİKET: HATIRLATMA
- **Yapay zekâ**: En geniş halka.
- **Makine öğrenmesi**: Örneklerden öğrenen YZ.
- **Derin öğrenme**: Çok katmanlı sinir ağlarıyla öğrenen ML.
> **AKILDA TUT** Her makine öğrenmesi yapay zekâdır; her yapay zekâ makine öğrenmesi değildir.
GÖRSEL: gorsel/yz-halkalar.svg | Her halka bir öncekinin içindedir
SÖYLE: Dün gördüğümüz üç halkayı hatırlayalım: En geniş halka yapay zekâ. İçinde örneklerden öğrenen makine öğrenmesi. En içte çok katmanlı ağlarla öğrenen derin öğrenme.

# Dört problem türü

SÖYLE: 4. bölüme geçiyoruz: Dört problem türü.

## Sizce “Bu ev kaç lira eder?” sorusunun cevabı nasıl bir şeydir?

```etkinlik
tur: yoklama
soru: "Sizce “Bu ev kaç lira eder?” sorusunun cevabı nasıl bir şeydir?"
etiket: VAKA
secenekler:
  - "Bir sınıf: ucuz ya da pahalı"
  - "Bir sayı: örneğin 4,1 milyon TL"
  - "Bir grup: benzer evler"
  - "Sadeleşmiş bir tablo"
dogru: 2
```

SOR: Önce bir tahmin: Sizce “Bu ev kaç lira eder?” sorusunun cevabı nasıl bir şeydir?
SÖYLE: Sonuçlara bakalım. Cevap bir sayı. Makine öğrenmesi dört tür soruya cevap verir; tahtadaki dört kart bunlar. İlk ikisinde doğru cevabı bilinen, yani etiketli örnekler var; son ikisinde etiket yok.

## Dört soru, dört problem türü
ETİKET: PROBLEM TÜRLERİ

| Soru | Tür | Basit örnek |
|---|---|---|
| Hangisi? | Sınıflandırma | Bu e-posta spam mı? |
| Kaç? | Regresyon | Bu ev kaç lira eder? |
| Kimler benzer? | Kümeleme | Alışverişi benzer müşteriler |
| Nasıl sadeleşir? | Boyut azaltma | Çiçeğin 4 ölçüsünü tek grafikte görmek |

> **ETİKET** İlk ikisinde doğru cevaplar (etiketler) bellidir; son ikisinde etiket yoktur.
GÖRSEL: gorsel/ml-dort-tur.svg | Dört problem türü
SÖYLE: Birincisi sınıflandırma, İngilizcesi classification: “Hangisi?” sorusu. Cevap bir sınıftır: Bu e-posta spam mı, normal mi? Fotoğrafta kedi mi var? Bu abone aboneliğini bırakacak mı? Karar ağacı, rastgele orman ve en yakın komşular bu işte kullanılan algoritmalardan.

## Kategorik tahmin: “Hangisi?”
ETİKET: SINIFLANDIRMA · CLASSIFICATION
- **Ne yapar?** Cevabı bir sınıftır: evet/hayır, spam/normal, kâğıt/plastik.
- **Nerede?** Spam filtresi · görüntü tanıma (fotoğrafta kedi mi var?) · müşteri kaybı (abone aboneliği bırakır mı?)
- **Örnek yöntem:** Karar ağacı: Evet/hayır soruları sora sora ayırır (Orange’da kuracağız).
> **ATÖLYEDE** Teachable Machine’de atığı, Orange’da çiçeği sınıflandıracağız.
GÖRSEL: gorsel/tur-siniflandirma.svg | Sınıflandırma: Hangisi?
SÖYLE: İkincisi regresyon: “Kaç?” sorusu. Cevap bir sayıdır: Bu ev kaç lira eder? Kantin yarın kaç tost satar? En bilineni doğrusal regresyon: Noktalara en uygun çizgiyi çeker, yeni değeri bu çizgiden okur. Grafikte 140 metrekarelik evin fiyatını böyle okuyoruz.

## Sayısal tahmin: “Kaç?”
ETİKET: REGRESYON · REGRESSION
- **Ne yapar?** Cevabı bir sayıdır: fiyat, sıcaklık, adet.
- **Nerede?** Ev fiyatı · hisse senedi fiyatı · talep tahmini (kantin yarın kaç tost satar?)
- **Örnek yöntem:** Doğrusal regresyon (aşağıda).
> **DOĞRUSAL REGRESYON** Noktalara en uygun çizgiyi çeker; yeni değeri bu çizgiden okur.
GÖRSEL: gorsel/tur-regresyon.svg | Regresyon: Kaç?
SÖYLE: Üçüncüsü kümeleme: “Kimler benzer?” sorusu. Burada etiket yok. Model, alışverişi birbirine benzeyen müşterileri kendisi gruplar; grupların adını sonra insan koyar. Hiçbir gruba uymayan şüpheli bir kart harcaması da böyle fark edilir; buna anomali tespiti denir. En bilinen algoritma K-Means.

## Etiketsiz gruplama: “Kimler benzer?”
ETİKET: KÜMELEME · CLUSTERING
- **Ne yapar?** Etiket yoktur; model benzer olanları kendisi gruplar.
- **Nerede?** Müşteri grupları (segmentasyon) · pazar analizi · anomali tespiti (gruba uymayan şüpheli kart harcaması)
- **Örnek yöntem:** K-ortalamalar (K-Means): Veriyi istenen sayıda gruba ayırır.
> **FARKI** Sınıflandırmada grupların adı baştan bellidir; kümelemede grupları model bulur, adını insan koyar.
GÖRSEL: gorsel/tur-kumeleme.svg | Kümeleme: Kimler benzer?
SÖYLE: Dördüncüsü boyut azaltma: Çok sütunlu veriyi az sütuna indirir. İris çiçeğinin dört ölçüsü var; dört sütunu tek grafikte çizemeyiz. PCA bu dört sütunu iki eksene indiriyor ve üç tür yine ayrı görünüyor. Karnedeki notların tek ortalamaya inmesi de böyle: Ayrıntı azalır, genel tablo görünür.
SÖYLE: Algoritma adlarını ezberlemek gerekmiyor; önemli olan sorunun türünü tanımak. Atölyede sınıflandırma yapacağız: Teachable Machine’de elde kaç parmak açık olduğunu tahmin edeceğiz, Orange’da çiçekleri ayıracağız. Sayı tahmini olsa da her sayı bir etiket olduğu için bu da sınıflandırma.

## Veriyi sadeleştirme ve görselleştirme
ETİKET: BOYUT AZALTMA · DIMENSIONALITY REDUCTION
- **Ne yapar?** Çok sütunlu veriyi az sütuna indirir; önemli bilgiyi korur.
- **Nerede?** Veri görselleştirme (iris’in 4 ölçüsü tek grafikte) · özellik çıkarımı · gürültü azaltma (fotoğraftaki karıncalanma)
- **Örnek yöntem:** Temel Bileşen Analizi (PCA): Çok ölçüyü iki eksene sığdırır.
> **GÜNLÜK ÖRNEK** Karnedeki notlar tek ortalamaya iner: Ayrıntı azalır, genel tablo görünür.
GÖRSEL: gorsel/tur-boyut-azaltma.svg | Boyut azaltma: Nasıl sadeleşir?
SÖYLE: Son kural: Veri olmadan model olmaz. Boş hücreler ya da “günde 30 saat uyku” gibi olamayacak değerler varsa model yanlış öğrenir. Çöp veri, çöp model.

## Veri olmadan model olmaz
ETİKET: VERİ
- **Eksik veri**: Boş kalan hücreler.
- **Hatalı veri**: “Günde 30 saat uyku” gibi olamayacak değerler.
- **Ön işleme**: Modeli eğitmeden önce veriyi temizlemek.
> **KURAL** Çöp veri, çöp model.
GÖRSEL: gorsel/veri-temizleme.svg | Kirli veri, temiz veri
SOR: Son bir soru: Kütüphanede etiketsiz binlerce kitap var; model benzer kitapları kendisi gruplayacak. Sizce bu hangi tür?

## Kütüphanede etiketsiz binlerce kitap var; model benzer kitapları kendisi gruplayacak. Bu…

```etkinlik
tur: yoklama
soru: "Kütüphanede etiketsiz binlerce kitap var; model benzer kitapları kendisi gruplayacak. Bu hangi problem türü?"
etiket: VAKA
secenekler:
  - "Sınıflandırma"
  - "Regresyon"
  - "Kümeleme"
  - "Boyut azaltma"
dogru: 3
```

YAP: Cevaplar gelince doğruyu gösterin: Kümeleme; etiket yok, grupları model buluyor.

# HTML ders sayfası (Antigravity)

SÖYLE: 5. bölüme geçiyoruz: HTML ders sayfası (Antigravity).

## Tek dosyalık ders sayfası: index.html
ETİKET: HTML
- **HTML** web sayfalarının dilidir; tarayıcı bu dosyayı açar.
- Kod yazmıyoruz: İstediğimizi **Antigravity**’ye anlatıyoruz, dosyayı o yazıyor.
- Biz içeriği kontrol ediyoruz.
> **NEDEN HTML?** Kurulum gerekmez; telefonda ve akıllı tahtada açılır.
GÖRSEL: gorsel/html-uc-katman.svg | Tek dosya, tek sayfa
SÖYLE: Şimdi doğrudan uygulamaya geçiyoruz: Bu öğrendiklerimizi anlatan bir HTML ders sayfası üreteceğiz. HTML web sayfalarının dili; tek bir index.html dosyası telefonda da akıllı tahtada da açılır.
SÖYLE: Kod yazmayacağız. Antigravity, Google’ın yapay zekâ ajanı: Ona ne istediğimizi yazıyoruz, o önce bir plan çıkarıyor, biz onaylayınca dosyayı kendisi yazıyor.

## Ajan yazar, siz onaylarsınız
ETİKET: ANTIGRAVITY
- Masaüstünde boş `ml-sayfam` klasörü → Antigravity → **Open Folder**.
- “**ML ders sayfası**” istemini yapıştırın.
- Ajan önce **plan** gösterir: Okuyun, onaylayın.
- `index.html`’yi tarayıcıda açıp kontrol edin.
> **İNSAN DÖNGÜDE** Onay ayarı “Request review”: Ajan her adımda size sorar.
GÖRSEL: gorsel/html-yayin-akisi.svg | İstemden yayına
YAP: Antigravity’yi açıp ekranınızı yansıtın.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Google Antigravity](https://antigravity.google): Google’ın ajan öncelikli geliştirme platformu; 2.0 sürümü (Mayıs 2026) Windows, macOS ve Linux için masaüstü…
- [GitHub + GitHub Pages](https://github.com): Dosyaları sürüm geçmişiyle saklayan “depo” (repository) hizmeti. GitHub Pages depodaki index.html’yi…
- [Kaynak kitap: Yapay Zekâ ve Makine Öğrenmesi 11-12 (MEB)](https://meslek.meb.gov.tr/upload/dersmateryali/pdf/YAPAY%20ZEK%C3%82%20VE%20MAK%C4%B0NE%20%C3%96%C4%9ERENMES%C4%B0%2011-12%20(Bili%C5%9Fim%20Teknolojileri).pdf): MEB Mesleki ve Teknik Eğitim Genel Müdürlüğü ders materyali (Bilişim Teknolojileri). 2. Öğrenme Birimi:…
SÖYLE: Masaüstünde boş bir ml-sayfam klasörü oluşturun. Antigravity’yi açın, Open Folder ile bu klasörü seçin. Onay ayarı Request review olsun: ajan her adımda bize soracak.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. Masaüstünde boş bir `ml-sayfam` klasörü oluşturun. Antigravity’yi açın (kişisel Google hesabı) → **Open Folder** → bu klasörü seçin. Onay ayarı **Request review** olsun.
2. Agent Manager’da “**ML ders sayfası**” istemini yapıştırın. Ajan önce **plan** gösterecek: Okuyun, eksik varsa yorum yazın, sonra onaylayın.
3. Oluşan `index.html`’yi tarayıcıda açın (klasörde çift tıklayın). Bilgiler doğru mu, Türkçe yazım temiz mi, mini test çalışıyor mu? Hata varsa “**Düzeltme**” istemiyle düzelttirin.
4. [github.com/signup](https://github.com/signup) → e-posta, parola ve **kullanıcı adı** girin (adres olarak görünecek; kısa ve kurumsal seçin) → e-postanıza gelen kodla doğrulayın.
5. Sağ üstteki **+** → **New repository** → *Repository name*: `ml-sayfam` → **Public** → **README** eklemeyi açın → **Create repository**.
> **Ürün** GitHub Pages’te yayımlanan, Antigravity ile üretilip kursiyerce kontrol edilmiş “Makine Nasıl Öğrenir?” ders sayfası (kullaniciadi.github.io/ml-sayfam) ve telefonda kamerayla çalışan Akıllı Yaya Geçidi web sürümü (kullaniciadi.github.io/akilli-yaya-gecidi).
SÖYLE: “ML ders sayfası” istemini kopyalayıp Agent Manager’a yapıştırın. İstemin sonunda “önce planı göster” diyoruz.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. Depoda **Add file → Upload files** → `index.html`’yi sürükleyin → **Commit changes**.
2. **Settings → Pages** → *Source*: **Deploy from a branch** → *Branch*: **main**, **/(root)** → **Save**. 1–2 dakika sonra sayfanın üstünde adres görünür: `https://kullaniciadi.github.io/ml-sayfam/`
3. Adresi telefonunuzda açın ve **Fikir Panosu**’na ekleyin. Teachable Machine modelinizi de bu sayfaya ekleyeceksiniz.
4. Adım 41–46 · Spyder’daki Akıllı Yaya Geçidi’nin web sürümünü ayrı bir depoda (`akilli-yaya-gecidi`) yayımlayın; telefonda kamerayla deneyin, proje adını değiştirin.
YAP: Ajanın planını birlikte okuyun; bir yorum yazıp onaylayın.

## İstem: ML ders sayfası
ARAÇ: Antigravity – Agent Manager (Planning)

```istem
GÖREV: Bu klasörde öğretmenler için tek dosyalık bir ders sayfası oluştur: index.html (CSS ve JavaScript aynı dosyada).

İÇERİK:
1) Başlık: "Makine Nasıl Öğrenir?" ve iki cümlelik giriş.
2) "Kural mı, örnek mi?": Geleneksel programlama ile makine öğrenmesini yan yana iki kartta, atık ayrıştırma örneğiyle karşılaştır (kural: “Parlaksa metaldir.”; bozan örnek: parlak plastik ambalaj).
3) "Dört soru, dört problem türü": Sınıflandırma (Hangisi?), regresyon (Kaç?), kümeleme (Kimler benzer?) ve boyut azaltma (Nasıl sadeleşir?) için birer kart; her kartta tek cümlelik tanım ve günlük hayattan birer örnek.
4) 3 soruluk mini test: Seçenek tıklanınca doğru/yanlış geri bildirimi versin.
5) "Modelim" başlıklı boş bir bölüm bırak; içine yalnızca "Teachable Machine modelim yakında burada." yaz.

KURALLAR:
- Türkçe yazım kurallarına uy; bilgiler doğru ve sade olsun.
- Telefonda da düzgün görünsün; dış kütüphane kullanma.
- Kişisel veri, gerçek öğrenci adı veya fotoğraf kullanma.
- Altbilgi: "Bu sayfa yapay zekâ desteğiyle hazırlandı ve öğretmen tarafından kontrol edildi."

ÖNCE: Uygulama planını göster ve onayımı bekle.
```

SÖYLE: Plan geldi. Okuyalım: Bölümler istediğimiz gibi mi? Eksik varsa yorum yazıyoruz, uygunsa onaylıyoruz. Karar sizde.

## İstem: Düzeltme
ARAÇ: Antigravity – Agent Manager

```istem
index.html’de şu değişiklikleri yap: [ör. "Regresyon kartındaki örneği ‘okulun aylık elektrik tüketimi’ yap", "Mini testin 2. sorusunu spam filtresi hakkında yap", "Renkleri daha koyu yap"]. Başka bir şeyi değiştirme; bittiğinde neyi değiştirdiğini maddeler hâlinde yaz.
```

SÖYLE: index.html oluştu. Klasörde çift tıklayıp tarayıcıda açın. Bilgiler doğru mu, yazım temiz mi, mini test çalışıyor mu? Yapay zekâ üretti ama sorumluluk bizde.

## İstem: Sayfayı denetlet
ARAÇ: Antigravity – Agent Manager

```istem
index.html’yi baştan sona oku ve denetle: (1) Bilgi hatası var mı? (2) Türkçe yazım/noktalama hatası var mı? (3) Mini testin doğru cevapları gerçekten doğru mu? (4) Telefon genişliğinde taşan bir öğe var mı? Bulduklarını tablo hâlinde listele; düzeltmeden önce onayımı iste.
```

SÖYLE: Değiştirmek istediğiniz bir şey varsa “Düzeltme” istemiyle ajana söyleyin: Yalnız istediğiniz yeri değiştirmesini, sonra neyi değiştirdiğini listelemesini istiyoruz.

## İstem: B planı: sohbet botuyla sayfa
ARAÇ: Gemini / ChatGPT

```istem
Öğretmenler için tek dosyalık bir HTML ders sayfası yaz (CSS ve JavaScript aynı dosyada, dış kütüphane yok). Başlık "Makine Nasıl Öğrenir?". Bölümler: kural mı örnek mi (atık ayrıştırma örneği), sınıflandırma/regresyon/kümeleme/boyut azaltma kartları, tıklanınca geri bildirim veren 3 soruluk mini test, boş bir "Modelim" bölümü. Türkçe, telefonda düzgün görünsün, kişisel veri olmasın. Yalnızca kodu ver.
```

SÖYLE: Antigravity açılmayan arkadaşlar B planı istemini Gemini ya da ChatGPT’de kullanabilir; kodu Not Defteri’ne yapıştırıp index.html adıyla kaydedin. Ya da örnek sayfayı indirin.
NOT: Kodu Not Defteri’ne yapıştırın → Farklı Kaydet → Kayıt türü: Tüm dosyalar → ad: index.html → Kodlama: UTF-8.

# GitHub’da yayın

SÖYLE: 6. bölüme geçiyoruz: GitHub’da yayın.

## Hesap ve depo
ETİKET: GITHUB
- **github.com/signup** → e-posta, parola, kullanıcı adı.
- Sağ üstte **+ → New repository** → ad: `ml-sayfam`
- **Public** seçin → **Create repository**.
> **PUBLIC = HERKESE AÇIK** Depoya öğrenci adı, fotoğraf, not koymayın.
GÖRSEL: gorsel/github-depo.svg | GitHub: hesap ve depo
SÖYLE: Sayfamız hazır; şimdi herkesin açabileceği bir adreste yayımlayacağız. Bunun için GitHub kullanıyoruz: dosyalarımızı geçmişiyle saklayan çevrim içi bir dosya dolabı. İçindeki GitHub Pages, o dolaptaki sayfayı web adresinde yayımlıyor.
YAP: github.com/signup adresini yansıtın.
SÖYLE: GitHub’a kayıt olun: e-posta, parola ve kullanıcı adı. Kullanıcı adınız yayın adresinizde görünecek; kısa ve kurumsal bir ad seçin. E-postanıza gelen doğrulama kodunu girin.

## Sayfanızı yayına alın
ETİKET: GITHUB PAGES
- **Add file → Upload files** → `index.html` → **Commit**.
- **Settings → Pages** → **main** → **Save**.
- 1–2 dakika sonra adresiniz görünür; telefonda açın.
> **ADRESİNİZ** `kullaniciadi.github.io/ml-sayfam`
GÖRSEL: gorsel/github-pages.svg | GitHub Pages ile yayın
SÖYLE: Sağ üstteki artı işaretine tıklayın, New repository. Adı ml-sayfam olsun. Public seçili kalsın, README eklemeyi açın ve Create repository deyin.
SÖYLE: Public, herkese açık demek. Ücretsiz yayın yalnız böyle çalışıyor; bu yüzden depoya hiçbir zaman öğrenci adı ya da fotoğrafı koymuyoruz.
SÖYLE: Deponuzda Add file, Upload files. index.html dosyasını sürükleyin ve Commit changes deyin. Dosyanın adı mutlaka index.html olmalı.
SÖYLE: Tebrikler, yapay zekâyla ürettiğiniz ve kendiniz kontrol ettiğiniz ilk sayfanız yayında. Adresi Fikir Panosu’na ekleyin. Teachable Machine modelinizi de bu sayfaya ekleyeceğiz.

## Yayımladığınız sayfanın adresi (kullaniciadi.github.io/ml-sayfam)

```etkinlik
tur: pano
soru: "Yayımladığınız sayfanın adresi (kullaniciadi.github.io/ml-sayfam)"
```

SÖYLE: Settings, sonra soldan Pages. Deploy from a branch seçin, dal olarak main ve kök klasörü seçip Save deyin. Bir iki dakika bekleyin; sayfanın üstünde adresiniz görünecek: kullanıcı adınız nokta github nokta io eğik çizgi ml-sayfam.
YAP: Birkaç kursiyerin sayfasını telefonda açıp herkese gösterin.

# Spyder uygulamasını yayına al

SÖYLE: 7. bölüme geçiyoruz: Spyder uygulamasını yayına al.

## Sizce Spyder’da çalışan akilli_trafik.py dosyasını GitHub Pages’e yüklersek ne olur?

```etkinlik
tur: yoklama
soru: "Sizce Spyder’da çalışan akilli_trafik.py dosyasını GitHub Pages’e yüklersek ne olur?"
etiket: VAKA
secenekler:
  - "Uygulama web adresinde çalışır, kamera açılır"
  - "Dosya yalnız metin olarak görünür ya da iner; uygulama çalışmaz"
  - "GitHub dosyayı kendiliğinden web sürümüne çevirir"
  - "Yalnız Python kurulu telefonlarda çalışır"
dogru: 2
```

SOR: Spyder projemizdeki Akıllı Yaya Geçidi açık avuçla yeşil ışık yakıyor. Şimdi bir tahmin: Sizce akilli_trafik.py dosyasını GitHub Pages’e yüklersek ne olur?
SÖYLE: Sonuçlara bakalım. Uygulama çalışmaz. GitHub Pages yalnız web sayfası dosyalarını sunar; Python kodunu çalıştırmaz. Spyder sürümü, Python kurulu bilgisayarda kalır.

## Uygulamanız herkesin telefonunda çalışsın
ETİKET: SPYDER’DAN WEB’E
- Spyder sürümü yalnız Python kurulu bilgisayarda çalışır.
- GitHub Pages Python çalıştırmaz; web sürümü (`index.html`) tarayıcıda çalışır.
- Kodu yapay zekâ dönüştürdü; akış aynı: açık avuç → 5 sn → 30 sn yeşil.
- Kurulum yok: telefon, tablet, akıllı tahta.
> **GİZLİLİK** Model tarayıcıda çalışır; kamera görüntüsü hiçbir sunucuya gönderilmez.
GÖRSEL: gorsel/spyder-web-yayin.svg | Spyder sürümü → web sürümü → yayında
SÖYLE: Bu yüzden uygulamanın bir de web sürümü var: tek bir index.html dosyası. Python kodunu yapay zekâya verdik, tarayıcıda çalışan sürüme dönüştürdü. Akış aynı: açık avuç, talep sesi, 5 saniye kırmızı, 30 saniye yeşil.
SÖYLE: Önemli bir nokta: Model tarayıcının içinde çalışıyor. Kamera görüntüsü hiçbir sunucuya gitmiyor, kaydedilmiyor.

## Dört adımda yayında
ETİKET: YAYINA AL
- **Yeni depo**: `akilli-yaya-gecidi` · Public
- **Add file → Create new file** → `index.html` → yapıştır → Commit
- **Settings → Pages** → main · /(root) → Save
- `https://` adresi → **Kamerayı Başlat** → İzin ver
> **PROJE FİKRİ** Her uygulama ayrı depo, ayrı adres: Paint, piyano ve yüz analizi de aynı yoldan yayımlanır.
GÖRSEL: gorsel/yaya-web-adimlar.svg | Depo, index.html, Pages, telefon
YAP: Canlı örneği (dosyalar/akilli-yaya-gecidi) yansıtın; açık avuçla ışığı yeşile çevirin.
SÖYLE: Önce canlı örneği kendi telefonunuzda ya da bilgisayarınızda açın. Kamerayı Başlat deyin, izin verin, açık avucunuzu gösterin.

## Adım 41: Web sürümünü deneyin
ETİKET: ADIM 41 · TARAYICI (BİLGİSAYAR YA DA TELEFON)
1. Spyder’daki `akilli_trafik.py` yalnız Python kurulu bilgisayarda çalışır. Web sürümü tek bir `index.html` dosyasıdır; Python kodu yapay zekâyla dönüştürüldü.
2. [Canlı örneği açın](dosyalar/akilli-yaya-gecidi/) → **Kamerayı Başlat** → tarayıcı sorunca **İzin ver**.
3. Açık avucunuzu kameraya gösterip yarım saniye tutun.
> **Doğru sonuç** Elde yeşil noktalar ve “Talebiniz alındı” sesi; 5 saniye kırmızı, ardından 30 saniye yeşil ışık ve geri sayım.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: İlk açılışta model birkaç saniyede yüklenir. Kamera açılmıyorsa Spyder’da açık kalan kamera uygulamasını Q ile kapatın.

## Adım 42: Yeni depo açın
ETİKET: ADIM 42 · GİTHUB (TARAYICI)
1. [github.com/new](https://github.com/new) adresini açın (GitHub hesabınızla giriş yapmış olun).
2. *Repository name*: `akilli-yaya-gecidi` · *Description*: Yapay zekâ destekli erişilebilir yaya geçidi simülasyonu.
3. **Public** → **Add README** açık → **Create repository**.
> **Doğru sonuç** Depo sayfası açılır; dosya listesinde yalnız `README.md` var.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Ad kullanılıyorsa sonuna sayı ekleyin (ör. akilli-yaya-gecidi-2); yayın adresi de bu adla oluşur.

## Adım 43: index.html dosyasını ekleyin
ETİKET: ADIM 43 · GİTHUB · DEPO SAYFASI
1. Aşağıdaki kodu **Tamamını kopyala** ile alın.
2. Depoda **Add file → Create new file** → dosya adı: `index.html` → kodu büyük alana yapıştırın.
3. **Commit changes…** → *Commit directly to the main branch* → **Commit changes**.
- Dosya: [index.html](dosyalar/akilli-yaya-gecidi/index.html)
> **Doğru sonuç** **Code** sekmesinde iki dosya: `README.md` ve `index.html`.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: index.html ana klasörde olmalı, adı index.html.txt olmamalı. Kod eksik yapıştıysa Dosyayı indir → depoda Add file → Upload files.

## Adım 44: GitHub Pages’i açın
ETİKET: ADIM 44 · GİTHUB · SETTİNGS → PAGES
1. Depoda **Settings** → sol menüde **Pages**.
2. *Source*: **Deploy from a branch** → *Branch*: **main**, **/(root)** → **Save**.
3. 1–2 dakika bekleyip sayfayı yenileyin.
> **Doğru sonuç** Üstte yayın adresi ve **Visit site**: `https://kullaniciadi.github.io/akilli-yaya-gecidi/`
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Adres görünmüyorsa Actions sekmesinde *pages build and deployment* işinin yeşil tik almasını bekleyin. Kırmızı çarpıda index.html’nin adını ve yerini kontrol edin.

## Adım 45: Telefonda açın ve deneyin
ETİKET: ADIM 45 · TELEFON YA DA BİLGİSAYAR TARAYICISI
1. Adresi `https://` ile açın; telefonda bağlantıyı doğrudan Chrome ya da Safari’de açın.
2. **Kamerayı Başlat** → **İzin ver** → açık avuç (yarım saniye).
3. Süre bitince elinizi indirip yeniden gösterin; **Kamerayı Kapat** ile bitirin.
> **Doğru sonuç** Talep sesi → 5 saniye kırmızı → 30 saniye yeşil ve geri sayım → yeniden kırmızı. Aynı adres telefonda da çalışır.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Kamera açılmıyorsa: Adres https:// ile mi başlıyor, site için kamera izni verildi mi? Mesajlaşma uygulamalarının içindeki tarayıcı kamerayı engelleyebilir. Ses yoksa ses düzeyini açın; ışıklar yine çalışır.

## Adım 46: Kendi projenize uyarlayın
ETİKET: ADIM 46 · GİTHUB · İNDEX.HTML → KALEM
1. Depoda `index.html` → sağ üstte kalem (**Edit this file**).
2. 41. satırdaki `Yapay Zekâ Destekli Erişilebilirlik Projesi` yazısını kendi proje adınızla değiştirin.
3. **Commit changes** → 1–2 dakika sonra adresi yenileyin.
> **Doğru sonuç** Yayındaki sayfada yeni proje adı görünür.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Eski hâli görünüyorsa sayfayı yeniden yükleyin. Kişi adı, fotoğraf ya da öğrenci bilgisi yazmayın: Depo herkese açıktır.

## İstem: Spyder uygulamasını web’e taşı
ARAÇ: ChatGPT / Gemini

```istem
Sana verdiğim Python uygulamasını (OpenCV ve MediaPipe ile çalışıyor) tarayıcıda çalışan bir web uygulamasına dönüştür: [UYGULAMA: ör. sanal_paint.py / sanal_piyano.py / yuz_ifade_analizi.py].

İSTEKLER:
- HTML, CSS ve JavaScript ile tek bir index.html dosyası yaz.
- El, yüz ya da vücut tanıma için MediaPipe Tasks Vision’ın JavaScript sürümünü kullan; model tarayıcıda çalışsın.
- Kamera için getUserMedia, çizim için Canvas, ses gerekiyorsa Web Audio ya da SpeechSynthesis kullan.
- Python sürümündeki işlevleri, süreleri ve eşikleri koru.
- Kamerayı Başlat / Kapat düğmeleri, Türkçe hata mesajları ve telefonda düzgün görünüm olsun.
- Kamera görüntüsünü hiçbir sunucuya gönderme, kaydetme. Ücretli API, gizli anahtar ya da sunucu kullanma; GitHub Pages’te çalışsın.
- Sayfaya “Eğitim amaçlı simülasyondur.” notu ekle.

ÇIKTI: Önce index.html’nin tam kodu; sonra Python sürümünden farklı olan noktaları 3 maddede açıkla.

[PYTHON KODUNUN TAMAMI]
```

SÖYLE: Şimdi kendi adresinizi alalım. Az önce yaptığımızın aynısı, dört adım: yeni depo, index.html, Pages ayarı, telefonda açmak. Deponun adı akilli-yaya-gecidi.
SÖYLE: Bu kez dosyayı yüklemiyoruz: Add file, Create new file diyoruz, adını index.html yazıyoruz ve katılımcı sayfanızdaki kodu Tamamını kopyala ile alıp yapıştırıyoruz. Sonra Commit.
NOT: Gelen kodu yeni bir depoda index.html olarak yayımlayın (Adım 42–45). İlk denemede çalışmazsa “Yayın sorununu çöz” istemini kullanın.

## İstem: Yayın sorununu çöz
ARAÇ: ChatGPT / Gemini

```istem
GitHub Pages’te yayımladığım tek dosyalık (index.html) bir kamera uygulaması var.
Sorun: [404 veriyor / kamera açılmıyor / model yüklenmiyor / el algılanmıyor].
Cihaz ve tarayıcı: [ör. Android telefon, Chrome].
Tarayıcı konsolundaki hata (varsa): [HATA METNİ]

Olası nedenleri en olasıdan başlayarak sırala. Her biri için GitHub’da ya da tarayıcıda hangi menüye tıklayacağımı adım adım yaz. Kod değişikliği önerirsen yalnız değişen satırları ver.
```

SÖYLE: Settings, Pages, main, Save. Bir iki dakika sonra adresiniz hazır: kullanıcı adınız nokta github nokta io eğik çizgi akilli-yaya-gecidi.
YAP: Bir kursiyerin adresini telefonda açıp kamerayla birlikte deneyin.

## Spyder projesindeki uygulamalardan hangisini web’e taşıyıp hangi derste ya da projede…

```etkinlik
tur: pano
soru: "Spyder projesindeki uygulamalardan hangisini web’e taşıyıp hangi derste ya da projede kullanırdınız?"
```

SÖYLE: Telefonda açarken bağlantıyı doğrudan tarayıcıda açın; mesajlaşma uygulamalarının içindeki tarayıcı kamerayı engelleyebilir. Adres https ile başlamalı.
SÖYLE: Zamanı kalan, index.html’de proje adını kendi projesinin adıyla değiştirsin. Paint, piyano ya da yüz analizi için “Spyder uygulamasını web’e taşı” istemi hazır: Python kodunu yapıştırıyorsunuz, web sürümü geliyor.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: Bu bir eğitim simülasyonu; gerçek trafikte kullanılmaz. Ama engelli bireyler için temassız kullanım fikrini okul projesine, sergiye ya da derse artık tek bir bağlantıyla taşıyabilirsiniz.
SOR: Son soru panoda: Spyder projesindeki uygulamalardan hangisini web’e taşıyıp hangi derste ya da projede kullanırdınız?

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- Dört problem türünü hangi sorularla ayırt edersiniz?
- Kümeleme ile sınıflandırmanın farkı nedir?
- Makine öğrenmesinde kuralı kim çıkarır?
- YZ ajanının ürettiği sayfayı yayımlamadan önce neyi kontrol edersiniz?
- Spyder’da çalışan akilli_trafik.py neden doğrudan GitHub Pages’te yayımlanamaz?
SOR: Dört problem türünü hangi sorularla ayırt edersiniz?
CEVAP: “Hangisi?” sınıflandırma (spam mı?), “Kaç?” regresyon (ev kaç lira?), “Kimler benzer?” kümeleme (benzer müşteriler), “Nasıl sadeleşir?” boyut azaltma (4 ölçüyü tek grafikte görmek).
SOR: Kümeleme ile sınıflandırmanın farkı nedir?
CEVAP: Sınıflandırmada grupların adı (etiket) baştan bellidir; kümelemede etiket yoktur, grupları model bulur.
SOR: Makine öğrenmesinde kuralı kim çıkarır?
CEVAP: Model; kendisine gösterilen etiketli örneklerden çıkarır. İnsan kural yazmaz, iyi örnek seçer.
SOR: YZ ajanının ürettiği sayfayı yayımlamadan önce neyi kontrol edersiniz?
CEVAP: Bilgilerin doğruluğunu, Türkçe yazımı, etkileşimlerin (mini test) çalışmasını ve kişisel veri bulunmadığını; çünkü Pages sayfası herkese açıktır.
SOR: Spyder’da çalışan akilli_trafik.py neden doğrudan GitHub Pages’te yayımlanamaz?
CEVAP: Pages yalnız HTML, CSS ve JavaScript dosyalarını sunar, Python kodunu çalıştırmaz. Uygulamanın tarayıcıda çalışan bir web sürümü (index.html) gerekir.
