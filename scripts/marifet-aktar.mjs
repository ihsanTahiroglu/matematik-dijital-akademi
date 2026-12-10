#!/usr/bin/env node
// MARİFET eğitmen sitesinin JS verisinden (data/*.js) bu motorun Markdown ders dosyalarını üretir.
// Kullanım: node scripts/marifet-aktar.mjs <marifet-klasörü> <hedef-kurs-klasörü> <ders-kimlikleri,virgüllü>
// Örnek:    node scripts/marifet-aktar.mjs ../marifetprojesi kurslar/marifet-yz g1s1,x_m1,y_m2a
// Görselleri (assets/gorsel → gorsel/) ve derslerle ilgili dosyaları (dosyalar/) da kopyalar.
// Üretilen dosyalar düzenlenebilir; betik yeniden çalışırsa ÜZERİNE YAZAR.

import { readFile, writeFile, mkdir, cp, access } from 'node:fs/promises';
import { join, dirname } from 'node:path';
import vm from 'node:vm';

const [kaynak, hedef, kimlikMetni] = process.argv.slice(2);
if (!kaynak || !hedef || !kimlikMetni) {
  console.error('Kullanım: node scripts/marifet-aktar.mjs <marifet-klasörü> <hedef-kurs-klasörü> <ders-kimlikleri>');
  process.exit(1);
}
const VERI = ['kurs', 'katilimci', 'araclar', 'gun1', 'gun2', 'gun3', 'gun4', 'gun5', 'ekdersler',
  'icerik1', 'icerik2', 'icerik3', 'icerik4', 'icerik5', 'icerik-ek', 'etkinlik',
  'konusma1', 'konusma2', 'konusma3', 'konusma4', 'konusma5', 'konusma-ek'];
const pencere = {};
const baglam = vm.createContext({ window: pencere });
for (const ad of VERI) {
  try { vm.runInContext(await readFile(join(kaynak, 'data', ad + '.js'), 'utf8'), baglam); } catch (e) { console.warn(`UYARI ${ad}.js okunamadı: ${e.message}`); }
}
const K = pencere.KURS;
const DERSLER = {};
(K.gunler || []).forEach((g) => g.saatler.forEach((s) => { DERSLER[s.id] = s; }));
(K.ekDersler || []).forEach((s) => { DERSLER[s.id] = s; });
const MODUL = Object.fromEntries((K.moduller || []).map((m) => [m.kod || m.id, m.ad || m.baslik]));

/* ---------- metin dönüşümleri ---------- */
const VARLIK = { amp: '&', lt: '<', gt: '>', quot: '"', nbsp: ' ', '#39': "'", apos: "'" };
function yolDuzelt(y) { return String(y).replace(/^assets\/gorsel\//, 'gorsel/'); }
function satirIci(h) {
  return String(h || '')
    .replace(/<br\s*\/?>/gi, ' ')
    .replace(/<a [^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi, (m, u, t) => `[${duz(t)}](${yolDuzelt(u)})`)
    .replace(/<(strong|b)>([\s\S]*?)<\/\1>/gi, '**$2**')
    .replace(/<(em|i)>([\s\S]*?)<\/\1>/gi, '*$2*')
    .replace(/<code>([\s\S]*?)<\/code>/gi, '`$1`')
    .replace(/<[^>]+>/g, '')
    .replace(/&(amp|lt|gt|quot|nbsp|#39|apos);/g, (m, v) => VARLIK[v])
    .replace(/\s+/g, ' ').trim();
}
function duz(h) { return satirIci(h).replace(/\*\*|`/g, '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1'); }
function kisalt(t, n) { t = duz(t); return t.length > n ? t.slice(0, n - 1).replace(/\s+\S*$/, '') + '…' : t; }
// YAML metni: tırnaklar tipografik olur (yaml.js yorum ayıklayıcısı kaçışlı tırnakla şaşırmasın).
function q(t) { return '"' + String(t).replace(/"/g, '”').replace(/\\/g, '/').replace(/\s+/g, ' ').trim() + '"'; }
function hucre(t) { return satirIci(t).replace(/\|/g, '/'); }
function sluga(t) {
  const h = { ç: 'c', ğ: 'g', ı: 'i', ö: 'o', ş: 's', ü: 'u', â: 'a', î: 'i', û: 'u' };
  return duz(t).toLocaleLowerCase('tr').replace(/[çğıöşüâîû]/g, (c) => h[c]).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40).replace(/-$/, '');
}
function aralik(t) { const m = String(t).match(/(\d+)\D+(\d+)/); return m ? [+m[1], +m[2]] : [0, 0]; }
// Çok satırlı HTML (çalışma metni) → Markdown satırları
function blokMd(h) {
  return String(h || '').replace(/<li[^>]*>/gi, '\n- ').replace(/<\/(p|div|h\d|li|ul|ol)>|<br\s*\/?>/gi, '\n').replace(/<(p|div|h\d)[^>]*>/gi, '\n')
    .split('\n').map((s) => s.startsWith('- ') ? '- ' + satirIci(s.slice(2)) : satirIci(s)).filter((s) => s && s !== '-');
}
function kilavuzSatiri(l) {
  const t = satirIci(l.replace(/^▸\s*/, ''));
  if (/^▸/.test(l)) return 'YAP: ' + t;
  if (/\?\s*$/.test(t)) return 'SOR: ' + t;
  return 'SÖYLE: ' + t;
}

/* ---------- MARİFET yardımcıları (referans sitedeki seçim kurallarıyla aynı) ---------- */
function katD(s) { return ((K.katilimci || {}).dersler || {})[s.id] || {}; }
function istemCoz(p) { if (p && p.ref) { const d = DERSLER[p.ref[0]]; return d && d.istemler ? istemCoz(d.istemler[p.ref[1]]) : null; } return p; }
function istemler(s) {
  const gizli = katD(s).gizliIstem || [];
  return (s.istemler || []).map((p, i) => (gizli.includes(i) ? null : Object.assign({}, istemCoz(p) || {}, p.a != null ? { a: p.a } : {})))
    .filter((p) => p && (p.metin || p.adim || p.kodlar));
}
function etkinlikler(s) {
  return ((K.etkinlik || {})[s.id] || []).map((e) => {
    if (!e.ref) return e;
    const k = ((K.etkinlik || {})[e.ref[0]] || [])[e.ref[1]];
    return k ? Object.assign({}, k, { a: e.a, yer: e.yer }) : null;
  }).filter(Boolean);
}
function dersDosyalari(s) {
  const ids = [s.id].concat(s.kaynak || []);
  return (K.dosyalar || []).filter((d) => !d.egitmen && (d.ilgili || []).some((x) => ids.includes(x)));
}
function araclar(s) { return (s.araclar || []).map((k) => (K.araclar || {})[k]).filter(Boolean); }

/* ---------- slayt üreticileri (her biri satır dizisi döndürür) ---------- */
const OS = { mac: 'macOS', win: 'Windows' };
function icerikSlayti(c) {
  const o = [`## ${duz(c.b)}`];
  if (c.e) o.push(`ETİKET: ${duz(c.e)}`);
  (c.m || []).forEach((m) => o.push('- ' + satirIci(m)));
  if (c.t && c.t.length) {
    o.push('', '| ' + c.t[0].map(hucre).join(' | ') + ' |', '|' + c.t[0].map(() => '---').join('|') + '|');
    c.t.slice(1).forEach((r) => o.push('| ' + r.map(hucre).join(' | ') + ' |'));
    o.push('');
  }
  if (c.k) o.push(`> **${duz(c.k[0])}** ${satirIci(c.k[1])}`);
  if (c.g) {
    if (/\.html([?#]|$)/.test(c.g[0])) o.push(`- Etkileşimli: [${duz(c.g[1] || 'aç')}](${yolDuzelt(c.g[0])})`);
    else o.push(`GÖRSEL: ${yolDuzelt(c.g[0])} | ${duz(c.g[1] || '')}`);
  }
  if (c.n) o.push(`KAYNAK: ${duz(c.n)}`);
  return { tur: 'icerik', satirlar: o };
}
function etkinlikSlayti(e) {
  const tur = { test: 'yoklama', oylama: 'oylama', kelime: 'kelime', pano: 'pano', olcek: 'olcek' }[e.tur];
  if (!tur) return null;
  const o = [`## ${kisalt(e.soru, 90)}`, '', '```etkinlik', `tur: ${tur}`, `soru: ${q(duz(e.soru))}`];
  if (e.tur === 'test') o.push(`etiket: VAKA`);
  if (tur === 'oylama' || tur === 'yoklama') {
    const sec = (e.sec || []).slice(0, 6);
    o.push('secenekler:'); sec.forEach((x) => o.push('  - ' + q(duz(x))));
    if (tur === 'yoklama') o.push(`dogru: ${Math.min((e.dogru || 0) + 1, sec.length)}`);
  }
  if (tur === 'kelime') o.push('en_fazla: 3');
  if (tur === 'olcek' && e.sec && e.sec.length === 5 && /\D/.test(e.sec[0] + e.sec[4])) {
    o.push(`alt: ${q(duz(e.sec[0]).replace(/^1\s*·\s*/, ''))}`, `ust: ${q(duz(e.sec[4]).replace(/^5\s*·\s*/, ''))}`);
  }
  o.push('```', '');
  return { tur: 'etkinlik', satirlar: o, not: e.ipucu ? duz(e.ipucu) : '' };
}
function istemSlayti(p) {
  const kod = !!(p.kod || p.dosya);
  const o = [`## ${kod ? 'Kod' : 'İstem'}: ${duz(p.baslik || 'hazır istem')}`];
  if (p.arac) o.push(`ARAÇ: ${duz(p.arac)}`);
  if (p.dosya) o.push(`- Dosya: [${p.dosya.split('/').pop()}](${yolDuzelt(p.dosya)})`);
  o.push('', '```istem', String(p.metin).replace(/```/g, "'''"), '```', '');
  return { tur: 'istem', satirlar: o, not: p.not ? duz(p.not) : '' };
}
function adimSlayti(p) {
  const o = [`## Adım ${p.adim}: ${duz(p.baslik)}`, `ETİKET: ADIM ${p.adim}${p.yer ? ' · ' + duz(p.yer).toLocaleUpperCase('tr') : ''}`];
  (p.yap || []).forEach((y, i) => {
    const [os, t] = Array.isArray(y) ? y : ['', y];
    o.push(`${i + 1}. ${os ? `**${OS[os]}:** ` : ''}${satirIci(t)}`);
  });
  if (p.g && !/\.html/.test(p.g[0])) o.push(`GÖRSEL: ${yolDuzelt(p.g[0])} | ${duz(p.g[1] || '')}`);
  if (p.dosya) o.push(`- Dosya: [${p.dosya.split('/').pop()}](${yolDuzelt(p.dosya)})`);
  if (p.sonuc) o.push(`> **Doğru sonuç** ${satirIci(p.sonuc)}`);
  const kod = (p.kodlar || []).map((k) => (Array.isArray(k) ? (k[0] ? `# ${OS[k[0]] || k[0]}\n` : '') + k[1] : k)).join('\n\n') || p.metin || '';
  if (kod) o.push('', '```istem', String(kod).replace(/```/g, "'''"), '```', '');
  return { tur: 'adim', satirlar: o, not: p.hata ? 'Olmazsa: ' + duz(p.hata) : '' };
}

/* ---------- ders → Markdown ---------- */
function dersMd(s, dosyaListesi) {
  const konus = (K.konusma || {})[s.id] || [];
  const ad = []; const asamalar = (s.akis || []).map((r, i) => {
    let a = duz(r[1]) || `Aşama ${i + 1}`; while (ad.includes(a)) a += ' (devam)'; ad.push(a);
    const [b, e] = aralik(r[0]); return { ad: a, sure: `${b}–${e}`, b, e, amac: kisalt(r[2] || '', 220) };
  });
  const sure = asamalar.length ? asamalar[asamalar.length - 1].e : (s.dk || 45);
  let uyg = 0, enUzun = -1;
  asamalar.forEach((x, i) => { if (i > 0 && x.e - x.b > enUzun) { enUzun = x.e - x.b; uyg = i; } });
  const tumIcerik = K.icerik || {};
  const icerik = (tumIcerik[s.id] || []).map((c) => {
    if (!c.ref) return c;
    const kay = (tumIcerik[c.ref[0]] || [])[c.ref[1]];
    return kay ? Object.assign({}, kay, { a: c.a }) : null;
  }).filter(Boolean);
  const etk = etkinlikler(s), ist = istemler(s), son = asamalar.length - 1;
  const adm = katD(s).adimlar || s.adimlar || [];

  const govde = [];
  asamalar.forEach((x, i) => {
    const sl = [];
    const etkEkle = (yer) => etk.filter((e) => Math.min(e.a || 0, son) === i && ((e.yer === 'son') === (yer === 'son')))
      .forEach((e) => { const y = etkinlikSlayti(e); if (y) sl.push(y); });
    const istemEkle = () => ist.filter((p) => (p.a == null ? i === uyg : Math.min(p.a, son) === i))
      .forEach((p) => sl.push(p.adim ? adimSlayti(p) : istemSlayti(p)));
    etkEkle('bas');
    icerik.filter((c) => (c.a || 0) === i || (i === son && (c.a || 0) > son)).forEach((c) => sl.push(icerikSlayti(c)));
    if (i === uyg) {
      const ar = araclar(s);
      const dis = (DIS_BAGLANTI[s.id] || []).map((d) => `- [${duz(d.ad)}](${d.yol}): ${kisalt(d.aciklama || '', 110)}`);
      if (ar.length || dis.length) sl.push({ tur: 'icerik', satirlar: ['## Bu derste kullanacaklarımız', 'ETİKET: ARAÇLAR VE KAYNAKLAR', ...ar.map((a) => `- [${duz(a.ad)}](${a.url}): ${kisalt(a.aciklama || '', 110)}`), ...dis] });
      const boy = Math.ceil(adm.length / Math.max(1, Math.ceil(adm.length / 5)));
      for (let k = 0; k < adm.length; k += boy) {
        const o = [`## Uygulama: yapacaklarımız${adm.length > boy ? ` (${k / boy + 1}/${Math.ceil(adm.length / boy)})` : ''}`, 'ETİKET: BİREYSEL UYGULAMA'];
        adm.slice(k, k + boy).forEach((a, j) => o.push(`${j + 1}. ${satirIci(a)}`));
        if (k === 0 && s.urun) o.push(`> **Ürün** ${satirIci(s.urun)}`);
        sl.push({ tur: 'uygulama', satirlar: o });
      }
      const ek = katD(s).ek || s.ek;
      if (ek) sl.push({ tur: 'icerik', satirlar: ['## Çalışma metni', 'ETİKET: MATERYAL', ...blokMd(ek).map((l) => (l.startsWith('- ') ? l : '- ' + l)).slice(0, 14)] });
    }
    istemEkle();
    etkEkle('son');
    if (i === son) {
      sl.push(etkinlikSlayti({ tur: 'olcek', soru: 'Bu dersi ne kadar anladınız?', sec: ['1 · Hiç', '2', '3', '4', '5 · Tamamen'] }));
      if ((s.sorular || []).length) sl.push({ tur: 'sorular', satirlar: ['## Kendinizi yoklayın', 'ETİKET: DERS SONU SORULARI', ...s.sorular.map((r) => '- ' + satirIci(r[0]))],
        kilavuz: s.sorular.flatMap((r) => [`SOR: ${duz(r[0])}`, `CEVAP: ${duz(r[1] || '')}`]) });
    }

    // Konuşma metni: baştaki eylemler aşama girişine, kalanı sırayla hedef slaytlara (etkinlikte en fazla 2 satır).
    const satir = (konus[i] || []).slice();
    let on = 0; while (on < satir.length && /^▸/.test(satir[on])) on++;
    const asamaKilavuz = satir.slice(0, on).map(kilavuzSatiri);
    const hedefler = sl.filter((y) => ['icerik', 'etkinlik', 'uygulama', 'istem'].includes(y.tur));
    const kalan = satir.slice(on);
    if (!hedefler.length) asamaKilavuz.push(...kalan.map(kilavuzSatiri));
    else {
      kalan.forEach((l, j) => {
        let k = Math.min(hedefler.length - 1, Math.floor(j * hedefler.length / kalan.length));
        while (hedefler[k].tur === 'etkinlik' && (hedefler[k].kilavuz || []).length >= 2 && k > 0) k--;
        const h = hedefler[k];
        if (h.tur === 'etkinlik' && (h.kilavuz || []).length >= 2) { asamaKilavuz.push(kilavuzSatiri(l)); return; }
        (h.kilavuz = h.kilavuz || []).push(kilavuzSatiri(l));
      });
    }
    const notlar = i === 0 ? (s.notlar || []).map((n) => '📌 ' + duz(n)) : [];
    govde.push(`# ${x.ad}`, '', ...(asamaKilavuz.length ? asamaKilavuz : [`SÖYLE: ${(i ? `${i + 1}. bölüme geçiyoruz: ` : 'İlk bölümle başlıyoruz: ') + x.ad}.`]));
    if (notlar.length) govde.push('NOT: ' + notlar.join(' · '));
    govde.push('');
    sl.forEach((y) => {
      govde.push(...y.satirlar);
      if (y.kilavuz && y.kilavuz.length) govde.push(...y.kilavuz);
      else if (y.tur === 'etkinlik') govde.push('YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.');
      else if (y.tur === 'istem' || y.tur === 'adim') govde.push('YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.');
      else if (y.tur === 'uygulama') govde.push('YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.');
      else if (y.satirlar[1] === 'ETİKET: ARAÇLAR VE KAYNAKLAR') govde.push('YAP: Herkesin araçlara girdiğini ve bağlantıları açtığını kontrol edin.');
      else govde.push('YAP: Tahtadaki maddeleri kısaca açıklayın; her birine branştan bir örnek isteyin.');
      if (y.not) govde.push('NOT: ' + y.not);
      govde.push('');
    });
  });

  const kisa = duz(s.kisa || s.baslik);
  const on = ['---', `id: ${dersKimligi(s)}`, `modul: ${q(`${s.modul} · ${MODUL[s.modul] || ''}`)}`, `baslik: ${q(kisa)}`];
  if (duz(s.baslik).toLocaleLowerCase('tr') !== kisa.toLocaleLowerCase('tr')) on.push(`alt_baslik: ${q(kisalt(s.baslik, 140))}`);
  on.push(`sure: ${sure}`, `# Kaynak: MARİFET eğitmen sitesi, ders "${s.id}". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.`);
  if (s.urun) on.push(`urun: ${q(duz(s.urun))}`);
  if ((s.kazanimlar || []).length) { on.push('kazanimlar:'); s.kazanimlar.forEach((k) => on.push('  - ' + q(duz(k)))); }
  on.push('akis:'); asamalar.forEach((x) => on.push(`  - sure: ${q(x.sure)}`, `    ad: ${q(x.ad)}`, `    amac: ${q(x.amac || x.ad)}`));
  if (dosyaListesi.length) { on.push('dosyalar:'); dosyaListesi.forEach((d) => on.push(`  - ad: ${q(duz(d.ad))}`, `    yol: ${q(d.yol)}`, `    aciklama: ${q(kisalt(d.aciklama || d.tur || '', 120))}`)); }
  on.push('kapanis:', `  - ${q('Bugünkü ürününüz: ' + kisalt(s.urun || kisa, 160))}`);
  (s.kazanimlar || []).slice(0, 2).forEach((k) => on.push('  - ' + q(kisalt(k, 140))));
  on.push('otomatik_kilavuz:', '  kapak:', `    - ${q('SÖYLE: ' + kisalt(s.ozet || kisa, 260))}`, '---', '');
  return on.join('\n') + govde.join('\n').replace(/\n{3,}/g, '\n\n');
}
const KIMLIK = {};
const DIS_BAGLANTI = {};
function dersKimligi(s) { return KIMLIK[s.id]; }

/* ---------- çalıştır ---------- */
const kimlikler = kimlikMetni.split(',').map((x) => x.trim()).filter(Boolean);
await mkdir(join(hedef, 'dersler'), { recursive: true });
await mkdir(join(hedef, 'gorsel'), { recursive: true });
const ozet = [];
for (const [n, id] of kimlikler.entries()) {
  const s = DERSLER[id];
  if (!s) { console.error(`HATA ders yok: ${id}`); continue; }
  KIMLIK[id] = `${String(n + 1).padStart(2, '0')}-${sluga(s.kisa || s.baslik)}`;
  const tum = dersDosyalari(s);
  const dosyalar = tum.filter((d) => !/^https?:/.test(d.yol));
  DIS_BAGLANTI[id] = tum.filter((d) => /^https?:/.test(d.yol));
  // Görsel ve dosya kopyaları (yalnız derste geçenler)
  const md = dersMd(s, dosyalar.map((d) => ({ ...d, yol: d.yol })));
  const gerekli = new Set([...md.matchAll(/(gorsel\/[\w.-]+\.(?:svg|png|jpe?g))/g)].map((m) => m[1]));
  for (const g of gerekli) await cp(join(kaynak, 'assets', g), join(hedef, g)).catch(() => console.warn(`UYARI görsel yok: ${g}`));
  const dosyaYollari = new Set([...dosyalar.map((d) => d.yol), ...[...md.matchAll(/\((dosyalar\/[^)\s]+)\)/g)].map((m) => m[1])]);
  for (const y of dosyaYollari) {
    const kok = y.split('/').length > 2 ? y.split('/').slice(0, 2).join('/') : y; // klasörlü dosya: tüm klasörü al
    try { await access(join(kaynak, kok)); await mkdir(dirname(join(hedef, kok)), { recursive: true }); await cp(join(kaynak, kok), join(hedef, kok), { recursive: true }); }
    catch { console.warn(`UYARI dosya yok: ${y}`); }
  }
  await writeFile(join(hedef, 'dersler', KIMLIK[id] + '.md'), md);
  ozet.push({ id: KIMLIK[id], dosya: `dersler/${KIMLIK[id]}.md`, baslik: duz(s.kisa || s.baslik), modul: s.modul });
  console.log(`YAZILDI ${KIMLIK[id]}.md  (${id})`);
}
await writeFile(join(hedef, 'aktarilan-dersler.json'), JSON.stringify(ozet, null, 2));
