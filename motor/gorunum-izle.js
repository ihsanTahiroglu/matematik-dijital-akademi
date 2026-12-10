// İZLEME görünümü (yönetici). Tahtadaki slaytı canlı ve SALT OKUNUR gösterir.
// - Bağlantı katılımcı bağlantısıyla aynı biçimdedir (izle.html#o=…&a=…&k=…&d=…); özel anahtar yoktur.
// - Hiçbir şey yayımlamaz: durum değiştiremez, yanıt göndermez, yanıt kopyası paylaşmaz.
// - Yan panel: ders durumu, slayt no, aşama, geçen süre, plana göre konum, etkinlikteki yanıt sayısı.

import { $, kacis, kursYukle, dersYukle, temaUygula, hataGoster, baglantiRozeti } from './ortak.js';
import { oturumOku, sayfaBaglantisi } from './baglanti.js';
import { CanliKanal, ilkDurum } from './canli.js';
import { slaytHtml } from './slayt-cizici.js';
import { sonucHtml } from './etkinlik-cizici.js';
import { YanitDeposu } from './yanit-deposu.js';
import { sigdir, tuvaliOlcekle } from './sigdir.js';
import { kriptoVarMi } from './kripto.js';

const tuval = $('#tuval');
const sahne = $('#sahne');
const ortam = { kurs: null, ders: null, deste: [], durum: null, depo: null, gosterilen: -1, katilimciBaglantisi: '' };

async function basla() {
  if (!kriptoVarMi()) return hataGoster(tuval, 'Güvenli bağlantı gerekli', 'Sayfayı https:// ile açın.');
  const oturum = oturumOku();
  if (!oturum) return hataGoster(tuval, 'İzleme bağlantısı eksik', 'Eğitmenden "İzleme bağlantısı"nı yeniden isteyin.');
  ortam.katilimciBaglantisi = sayfaBaglantisi('katilimci.html', oturum);
  ortam.kurs = await kursYukle(oturum.kurs);
  temaUygula(ortam.kurs);
  ({ ders: ortam.ders, deste: ortam.deste } = await dersYukle(ortam.kurs, oturum.ders));
  document.title = `İzleme · ${ortam.ders.baslik}`;
  $('#kurs-adi').textContent = ortam.kurs.ad || '';
  $('#ders-adi').textContent = ortam.ders.baslik;
  ortam.durum = ilkDurum(oturum);
  ortam.depo = new YanitDeposu(`cdm-izle-${oturum.odaSirri.slice(0, 12)}`);
  // Özel anahtar verilmez: kanal yalnız dinler.
  const kanal = new CanliKanal(oturum, null);
  kanal
    .on('durum', (durum) => { ortam.durum = durum; ciz(); })
    .on('yanit', (yanit) => { if (ortam.depo.ekle(yanit)) etkinlikGuncelle(); })
    .on('yanitlar', (harita) => { if (ortam.depo.birlestir(harita)) etkinlikGuncelle(); })
    .on('baglanti', (b) => {
      const r = baglantiRozeti(b);
      $('#baglanti-rozeti').className = `rozet ${r.sinif}`;
      $('#baglanti-rozeti').textContent = r.yazi;
    });
  await kanal.baslat();
  asamaListesiCiz();
  ciz();
  setInterval(panelGuncelle, 15000);
}

function ciz() {
  const no = Math.min(Math.max(ortam.durum.slayt | 0, 0), ortam.deste.length - 1);
  if (no !== ortam.gosterilen) {
    ortam.gosterilen = no;
    tuval.innerHTML = slaytHtml(ortam.deste[no], {
      kurs: ortam.kurs, ders: ortam.ders, toplam: ortam.deste.length, katilimciBaglantisi: ortam.katilimciBaglantisi,
    });
    olcekle();
  }
  etkinlikGuncelle();
  sigdir(tuval);
  panelGuncelle();
}

function etkinlikGuncelle() {
  const slayt = ortam.deste[ortam.gosterilen];
  if (!slayt || !slayt.etkinlik) { $('#yanit-sayisi').textContent = '—'; return; }
  const kayit = (ortam.durum.etkinlikler || {})[slayt.etkinlik.id] || {};
  const ozet = ortam.depo.ozet(slayt.etkinlik, kayit);
  const alan = tuval.querySelector('.etkinlik-alani');
  if (alan) alan.innerHTML = sonucHtml(slayt.etkinlik, ozet, kayit);
  const sayac = tuval.querySelector('.sayac');
  if (sayac) sayac.textContent = String(ozet.toplam);
  $('#yanit-sayisi').textContent = `${ozet.toplam} yanıt`;
}

function dakika(ms) { return Math.max(0, Math.floor(ms / 60000)); }
function aralikSonu(sure) { const m = String(sure).match(/(\d+)\s*\D+\s*(\d+)/); return m ? Number(m[2]) : null; }

function panelGuncelle() {
  const d = ortam.durum, slayt = ortam.deste[ortam.gosterilen];
  if (!slayt) return;
  $('#ders-durumu').textContent = d.bitti ? 'Ders bitti' : d.basladi ? 'Ders sürüyor' : 'Henüz başlamadı';
  $('#ders-durumu').className = d.basladi && !d.bitti ? 'canli' : '';
  $('#slayt-no').textContent = `${ortam.gosterilen + 1} / ${ortam.deste.length}`;
  const asama = slayt.asama != null ? ortam.ders.asamalar[slayt.asama] : null;
  $('#asama-adi').textContent = asama ? `${asama.sira + 1}. ${asama.ad}` : 'Açılış';
  const gecen = d.basladi && d.baslamaZamani ? dakika(Date.now() - d.baslamaZamani) : null;
  $('#gecen-sure').textContent = gecen == null ? '—' : `${gecen} / ${ortam.ders.sure} dk`;
  const son = asama ? aralikSonu(asama.sure) : null;
  let plan = '—';
  if (gecen != null && son != null) plan = gecen > son + 3 ? `Geride (${gecen - son} dk)` : 'Zamanında';
  $('#plan-durumu').textContent = plan;
  $('#plan-durumu').className = plan.startsWith('Geride') ? 'geride' : '';
  document.querySelectorAll('#asama-listesi li').forEach((li, i) => {
    li.classList.toggle('simdi', asama && i === asama.sira);
    li.classList.toggle('gecti', asama && i < asama.sira);
  });
}

function asamaListesiCiz() {
  $('#asama-listesi').innerHTML = ortam.ders.asamalar.map((a) =>
    `<li><span>${kacis(a.ad)}</span><small>${kacis(a.sure)} dk</small></li>`).join('');
}

function olcekle() { tuvaliOlcekle(tuval, sahne); }
window.addEventListener('resize', olcekle);
olcekle();

basla().catch((hata) => {
  console.error(hata);
  hataGoster(tuval, 'İzleme başlatılamadı', hata.message);
});
