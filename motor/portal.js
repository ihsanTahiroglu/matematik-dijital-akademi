// Ana sayfa (portal): portal.yaml metinleri + katalogdaki eğitimler.
// Eğitimler kurs.yaml'daki "grup" alanına göre bölümlere ayrılır (ör. "MARİFET Projesi").

import { yamlAyristir } from './yaml.js';
import { kacis, guvenliBaglanti } from './markdown.js';
import { $, katalogYukle, hataGoster } from './ortak.js';

const RENKLER = ['kirmizi', 'sari', 'mavi', 'pembe'];

async function portalYukle() {
  const yanit = await fetch('portal.yaml', { cache: 'no-cache' });
  if (!yanit.ok) throw new Error(`portal.yaml yüklenemedi (${yanit.status})`);
  return yamlAyristir(await yanit.text());
}

function metinleriYaz(p) {
  $('#ad').textContent = p.ad || '';
  $('#ust-ad').textContent = p.ad || '';
  $('#unvan').textContent = p.unvan || '';
  $('#slogan').textContent = p.slogan || '';
  $('#alt-slogan').textContent = p.alt_slogan || '';
  $('#roller').innerHTML = (p.roller || []).map((r, i) => `<li class="${RENKLER[i % 4]}">${kacis(r)}</li>`).join('');
  $('#hakkimda-metin').innerHTML = (p.hakkimda || []).map((m) => `<p>${kacis(m)}</p>`).join('');
  $('#oduller').innerHTML = (p.oduller || []).map((o) => `<li><b>${kacis(o.yil)}</b>${kacis(o.ad)}</li>`).join('') || '<li>—</li>';
  $('#materyaller-liste').innerHTML = (p.materyaller || []).map((m, i) => `
    <li class="${RENKLER[i % 4]}"><a href="${kacis(guvenliBaglanti(m.url))}" target="_blank" rel="noopener">
      <b>${kacis(m.ad)}</b><span>${kacis(m.aciklama || '')}</span><i aria-hidden="true">↗</i></a></li>`).join('');
  $('#baglantilar').innerHTML = (p.baglantilar || []).map((b) => `
    <li><a class="dugme cizgili" href="${kacis(guvenliBaglanti(b.url))}" target="_blank" rel="noopener">${kacis(b.ad)} ↗</a></li>`).join('');
  $('#yil').textContent = new Date().getFullYear();
}

function sureYaz(dk) {
  if (!dk) return '';
  const s = Math.floor(dk / 60), d = dk % 60;
  return s ? `${s} sa${d ? ` ${d} dk` : ''}` : `${d} dk`;
}

function kursKarti(kurs, sira) {
  const dersler = kurs.dersler || [];
  const toplam = dersler.reduce((t, d) => t + (Number(d.sure) || 0), 0);
  const moduller = [];
  dersler.forEach((d, i) => {
    const ad = d.modul || 'Dersler';
    let m = moduller.find((x) => x.ad === ad);
    if (!m) { m = { ad, dersler: [] }; moduller.push(m); }
    m.dersler.push({ ...d, no: i + 1 });
  });
  const onizle = (d) => `tahta.html?onizleme=${encodeURIComponent(kurs.id)}/${encodeURIComponent(d.id)}`;
  return `
    <article class="kurs ${RENKLER[sira % 4]}">
      <header>
        <p class="kurs-kisa">${kacis(kurs.kisa_ad || '')}</p>
        <h3>${kacis(kurs.ad)}</h3>
        ${kurs.aciklama ? `<p class="kurs-aciklama">${kacis(kurs.aciklama)}</p>` : ''}
        <p class="kurs-meta"><span>${dersler.length} ders</span>${toplam ? `<span>${sureYaz(toplam)}</span>` : ''}<span>${moduller.length} bölüm</span></p>
      </header>
      <div class="moduller">
        ${moduller.map((m, i) => `
          <details ${i === 0 && moduller.length < 3 ? 'open' : ''}>
            <summary><b>${kacis(m.ad)}</b><small>${m.dersler.length} ders</small></summary>
            <ol>
              ${m.dersler.map((d) => `
                <li><span class="ders-no">${d.no}</span><span class="ders-ad">${kacis(d.baslik || d.id)}${d.sure ? `<small>${d.sure} dk</small>` : ''}</span>
                  <a href="${onizle(d)}" target="_blank" rel="noopener">Tahtada önizle</a></li>`).join('')}
            </ol>
          </details>`).join('')}
      </div>
      <footer><a class="dugme ana" href="ders-merkezi.html#${encodeURIComponent(kurs.id)}">Ders Merkezi'nde başlat</a></footer>
    </article>`;
}

function egitimleriYaz(kurslar, p) {
  const gruplar = [];
  kurslar.forEach((k) => {
    const ad = k.grup || 'Diğer eğitimler';
    let g = gruplar.find((x) => x.ad === ad);
    if (!g) { g = { ad, kurslar: [] }; gruplar.push(g); }
    g.kurslar.push(k);
  });
  let sira = 0;
  $('#kurs-gruplari').innerHTML = gruplar.map((g) => `
    <div class="kurs-grubu">
      <h3 class="grup-baslik">${kacis(g.ad)}</h3>
      <div class="kurs-izgara">${g.kurslar.map((k) => kursKarti(k, sira++)).join('')}</div>
    </div>`).join('') || '<p>Henüz eğitim yok.</p>';

  const dersSayisi = kurslar.reduce((t, k) => t + (k.dersler || []).length, 0);
  const dakika = kurslar.reduce((t, k) => t + (k.dersler || []).reduce((u, d) => u + (Number(d.sure) || 0), 0), 0);
  const sayaclar = [
    [kurslar.length, 'Eğitim'],
    [dersSayisi, 'Canlı ders'],
    [Math.round(dakika / 60), 'Saatlik içerik'],
    [(p.materyaller || []).length, 'Etkileşimli materyal'],
  ];
  $('#sayaclar').innerHTML = sayaclar.map(([n, ad], i) => `<li class="${RENKLER[i % 4]}"><b>${n}</b><span>${ad}</span></li>`).join('');
}

// Gömülü sunum: tahta önizlemesini iframe'de açar; aynı kökenden olduğu için cdmTahta kancasıyla gezinir.
function oynaticiKur(kurslar) {
  const sec = $('#sunum-sec'), cerceve = $('#sunum-cerceve');
  const secenekler = [];
  kurslar.forEach((k) => (k.dersler || []).forEach((d, i) => secenekler.push({ deger: `${k.id}/${d.id}`, ad: `${k.kisa_ad || k.ad} · ${i + 1}. ${d.baslik || d.id}` })));
  if (!secenekler.length) { $('#sunum').hidden = true; return; }
  sec.innerHTML = secenekler.map((o) => `<option value="${kacis(o.deger)}">${kacis(o.ad)}</option>`).join('');
  const varsayilan = secenekler.find((o) => /prompt/.test(o.deger)) || secenekler[0];
  sec.value = varsayilan.deger;
  let no = 0;
  const tahta = () => cerceve.contentWindow && cerceve.contentWindow.cdmTahta;
  const sayacYaz = () => { const t = tahta(); $('#sunum-sayac').textContent = t ? `${no + 1} / ${t.slaytSayisi()}` : ''; };
  const ac = () => {
    no = 0;
    const adres = `tahta.html?onizleme=${encodeURIComponent(sec.value.split('/')[0])}/${encodeURIComponent(sec.value.split('/')[1])}`;
    cerceve.src = adres;
    $('#sunum-yeni').href = adres;
    $('#sunum-sayac').textContent = '';
  };
  const git = (fark) => {
    const t = tahta();
    if (!t || !t.slaytSayisi()) return;
    no = Math.min(Math.max(no + fark, 0), t.slaytSayisi() - 1);
    t.goster(no);
    sayacYaz();
  };
  cerceve.addEventListener('load', () => {
    const bekle = setInterval(() => { const t = tahta(); if (t && t.slaytSayisi()) { clearInterval(bekle); sayacYaz(); } }, 200);
    setTimeout(() => clearInterval(bekle), 8000);
  });
  sec.addEventListener('change', ac);
  $('#sunum-ileri').addEventListener('click', () => git(1));
  $('#sunum-geri').addEventListener('click', () => git(-1));
  $('.oynatici').addEventListener('keydown', (o) => {
    if (o.target === sec) return;
    if (o.key === 'ArrowRight') { git(1); o.preventDefault(); }
    if (o.key === 'ArrowLeft') { git(-1); o.preventDefault(); }
  });
  ac();
}

async function basla() {
  const p = await portalYukle().catch((e) => { console.error(e); return {}; });
  metinleriYaz(p);
  try { const kurslar = await katalogYukle(); egitimleriYaz(kurslar, p); oynaticiKur(kurslar); }
  catch (hata) { console.error(hata); hataGoster($('#kurs-gruplari'), 'Eğitimler yüklenemedi', hata.message); }
}

basla();
