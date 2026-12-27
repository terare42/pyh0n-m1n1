"use strict";
const DIL_ADI = { py: "Python", p01: "Pyh0n m1n1" };
const karsi = (d) => (d === "py" ? "p01" : "py");
const ACIKLAMA = {
  PRINT: "yazdırır: değer", INPUT: "girdiden satır okur: hedef", SET: "değer yazar: hedef, değer", LOAD: "satırı kopyalar: hedef, kaynak",
  ADD: "toplar: hedef, a, b", SUB: "çıkarır: hedef, a, b", MUL: "çarpar: hedef, a, b", DIV: "böler: hedef, a, b", MOD: "kalan: hedef, a, b",
  EQ: "eşit mi: hedef, a, b", LT: "küçük mü: hedef, a, b", GT: "büyük mü: hedef, a, b", IF: "koşul doğruysa", ELSE: "değilse",
  WHILE: "koşul doğru oldukça", END: "bloğu kapatır", FUNC: "işlev tanımlar: kimlik", CALL: "işlevi çağırır: kimlik",
  RETURN: "işlevden döner: [değer]", CAT: "metin birleştirir: hedef, a, b", LEN: "uzunluk: hedef, kaynak", NOP: "hiçbir şey yapmaz",
  INT: "tamsayıya çevirir: hedef, kaynak", IDIV: "tamsayı böler: hedef, a, b",
};
const depo = {
  al: (a, y = null) => { try { return JSON.parse(localStorage.getItem(a)) ?? y; } catch { return y; } },
  koy: (a, d) => { try { localStorage.setItem(a, JSON.stringify(d)); } catch { /* yer yoksa ayar saklanmaz */ } },
};

const belgeler = [];
let etkin = null, bilgi = { komutlar: [], harfler: [], ornekler: [], surum: "" };
let durduruldu = false, calisiyor = false, derleniyor = false, adsiz = 0, klasor = null;
const durum = (y) => (sec("#durum").textContent = y);

// ---- belgeler ----
const kirliMi = (d) => d.duz.metin !== d.kayitli;
const ayniYol = (a, b) => !!a && !!b && a.toLowerCase() === b.toLowerCase();
function belgeAc({ yol = null, ad, metin }) {
  const eski = belgeler.find((d) => ayniYol(d.yol, yol));
  if (eski) { belgeSec(eski); return eski; }
  const bom = metin.startsWith("\uFEFF"), crlf = metin.includes("\r\n");
  const duzMetin = metin.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n");
  const d = { yol, ad, bom, crlf, kayitli: duzMetin, sorunlar: [], surum: 0 };
  d.duz = new Duzenleyici({ dil: uzantiDil(ad), metin: duzMetin, ad, degisti: () => degisti(d), imlec: (k) => d === etkin && imlecGoster(k) });
  d.duz.kok.hidden = true;
  sec("#govde").append(d.duz.kok);
  belgeler.push(d);
  belgeSec(d);
  d.duz.git(1, 1);
  return d;
}
function yeniBelge(dil = "p01", metin = "") {
  let ad;
  do ad = `adsiz${++adsiz}.${dil}`; while (belgeler.some((d) => d.ad === ad));
  return belgeAc({ ad, metin });
}
function belgeSec(d) {
  if (etkin) etkin.duz.kok.hidden = true;
  etkin = d;
  if (d) { d.duz.kok.hidden = false; d.duz.alan.focus(); d.duz.imlec(); }
  sec("#bos").hidden = !!d;
  sekmeleriCiz();
  gezginSec();
  sorunlariCiz();
  if (!sec("#bul").hidden) bulYenile();
  canliPlanla(0);
  if (!d) for (const s of ["#cozum", "#konum", "#dil"]) sec(s).textContent = "";
  else sec("#dil").textContent = DIL_ADI[d.duz.dil];
  tazele();
}
function degisti(d) {
  d.surum++;
  sekmeleriCiz();
  tazele();
  if (d !== etkin) return;
  if (!sec("#bul").hidden) bulYenile();
  canliPlanla(350);
}
function sekmeleriCiz() {
  const kutu = sec("#sekmeler"), odak = kutu.contains(document.activeElement) && document.activeElement.getAttribute("role") === "tab";
  kutu.replaceChildren(...belgeler.map((d) => {
    const kirli = kirliMi(d);
    return oge("div", { class: "sekme" + (d === etkin ? " etkin" : "") + (kirli ? " kirli" : ""), title: d.yol || d.ad, role: "presentation", onauxclick: (e) => e.button === 1 && belgeKapat(d) },
      oge("button", { role: "tab", type: "button", "aria-selected": String(d === etkin), tabindex: d === etkin ? 0 : -1, "aria-label": d.ad + (kirli ? ", kaydedilmedi" : ""), onclick: () => belgeSec(d) }, oge("span", {}, d.ad)),
      oge("button", { class: "kapat", type: "button", tabindex: -1, "aria-label": `${d.ad} dosyasını kapat`, title: "Kapat (Ctrl+W)", onclick: () => belgeKapat(d) }, ikon("kapat")));
  }));
  const s = sec(".sekme.etkin", kutu);
  s?.scrollIntoView({ block: "nearest", inline: "nearest" });
  if (odak) sec("[role=tab]", s || kutu)?.focus();
  const yazi = etkin ? etkin.yol || etkin.ad : "";
  sec("#baslik").textContent = yazi;
  sec("#baslik").title = yazi;
}
async function belgeKaydet(d, farkli = false) {
  const metin = d.duz.metin;
  const icerik = (d.bom ? "\uFEFF" : "") + (d.crlf ? metin.replace(/\n/g, "\r\n") : metin);
  try {
    const c = d.yol && !farkli
      ? await iste("kaydet", { yol: d.yol, metin: icerik })
      : await iste("farkli_kaydet", { metin: icerik, uzanti: d.duz.dil, ad: d.ad, yol: d.yol || klasor || "" });
    if (!c) return false;
    // Aynı dosya başka sekmede açıksa eski sekme artık diskteki içeriği göstermez; kaydedilmemiş sayılır.
    for (const b of belgeler) if (b !== d && ayniYol(b.yol, c.yol)) { b.yol = null; b.kayitli = null; }
    const yeniDil = uzantiDil(c.ad);
    Object.assign(d, { yol: c.yol, ad: c.ad, kayitli: metin });
    if (d.duz.dil !== yeniDil) { d.duz.dil = yeniDil; d.duz.ciz(); }
    durum(`Kaydedildi: ${c.yol}`);
    if (d === etkin) { sec("#dil").textContent = DIL_ADI[yeniDil]; canliPlanla(0); }
    sekmeleriCiz();
    tazele();
    if (klasor) gezginYenile();
    return true;
  } catch (h) { bildirimHata(h); return false; }
}
/** Kapatmak güvenliyse true. */
async function birakilabilir(d) {
  if (!kirliMi(d)) return true;
  belgeSec(d);
  const c = await sor("Değişiklikler kaydedilsin mi?", `${d.ad} dosyasında kaydedilmemiş değişiklik var.`, [["iptal", "Vazgeç"], ["birak", "Kaydetme"], ["kaydet", "Kaydet", true]]);
  return c === "birak" || (c === "kaydet" && belgeKaydet(d));
}
async function belgeKapat(d) {
  if (!d || soruAcik() || !(await birakilabilir(d))) return;
  const i = belgeler.indexOf(d);
  if (i < 0) return;
  belgeler.splice(i, 1);
  d.duz.kok.remove();
  if (d === etkin) { etkin = null; belgeSec(belgeler[Math.min(i, belgeler.length - 1)] || null); } else sekmeleriCiz();
}
const soruAcik = () => !!sec("dialog[open]");
let kapaniyor = false;
window.kapatmaIstendi = async () => {
  if (!belgeler.some(kirliMi)) return bildir("kapat");
  bildir("kapatma_goruldu");
  if (kapaniyor || soruAcik()) return;
  kapaniyor = true;
  for (const d of [...belgeler]) if (!(await birakilabilir(d))) { kapaniyor = false; return bildir("kapatma_goruldu"); }
  bildir("kapat");
};
function bildirimHata(h) {
  ciktiYaz("hata", `Hata: ${h.ileti ?? h}\n`);
  altAc("cikti");
  durum(h.ileti ?? String(h));
}
async function dosyaAc() {
  try { for (const d of await iste("ac")) belgeAc(d); } catch (h) { bildirimHata(h); }
}
async function yoldanAc(yol) {
  const acik = belgeler.find((d) => ayniYol(d.yol, yol));
  if (acik) return belgeSec(acik);
  try { belgeAc(await iste("oku", { yol })); } catch (h) { bildirimHata(h); }
}

// ---- canlı çeviri ve denetim ----
const canli = new Duzenleyici({ dil: "py", ad: "Canlı çeviri sonucu", saltOkunur: true });
sec("#canli-govde").prepend(canli.kok);
let bekle = 0, mesgul = false, yeniden = false, canliGecerli = false;
function canliPlanla(sure) {
  canliGecerli = false;
  sec("#canli-govde").classList.add("eski");
  clearTimeout(bekle);
  bekle = setTimeout(cevir, sure);
  tazele();
}
function canliGoster(metin, not) {
  canli.yaz(metin);
  canli.kok.hidden = !!not;
  sec("#canli-not").hidden = !not;
  sec("#canli-not").textContent = not || "";
}
async function cevir() {
  clearTimeout(bekle);
  if (mesgul) { yeniden = true; return; }
  const d = etkin;
  if (!d) { sec("#canli-ad").textContent = "Canlı çeviri"; canliGoster("", "Bir dosya açınca karşılığı burada görünür."); return; }
  const dil = d.duz.dil, metin = d.duz.metin, surum = d.surum;
  const guncel = () => d === etkin && d.surum === surum && d.duz.dil === dil;
  sec("#canli-ad").textContent = `Canlı çeviri: ${DIL_ADI[karsi(dil)]}`;
  if (!metin.trim()) { d.sorunlar = []; canliGoster("", "Dosya boş. Yazdıkça karşılığı burada görünür."); sorunlariCiz(); return; }
  mesgul = true;
  try {
    const c = await iste(dil === "py" ? "py2pm1" : "pm12py", { metin });
    if (guncel()) {
      d.sorunlar = c.uyarilar.map(uyariyiAyir);
      canli.dil = karsi(dil);
      canliGoster(c.metin);
      canliGecerli = true;
    }
  } catch (h) {
    if (guncel()) {
      d.sorunlar = [{ ...h, tur: h.yalniz_ceviri ? "uyari" : "hata" }];
      canliGoster("", h.yalniz_ceviri ? `Program geçerli, ama ${DIL_ADI[karsi(dil)]} karşılığı üretilemedi: ${h.ileti}` : "Çeviri için önce hata listesindeki hatayı düzelt.");
    }
  }
  mesgul = false;
  if (yeniden || !guncel()) { yeniden = false; return cevir(); }
  sec("#canli-govde").classList.remove("eski");
  sorunlariCiz();
  tazele();
}
function sorunlariCiz() {
  const l = etkin?.sorunlar || [];
  etkin?.duz.isaretle(l.filter((s) => s.tur === "hata").map((s) => s.satir));
  sec("#s-sorunlar").textContent = l.length ? `Hata listesi (${l.length})` : "Hata listesi";
  sec("#sorunlar").replaceChildren(...(l.length
    ? l.map((s) => sorunSatiri({ ...s, git: (a, b) => etkin?.duz.git(a, b) }))
    : [oge("p", { class: "ipucu" }, etkin ? "Sorun bulunmadı." : "Açık dosya yok.")]));
}
async function denetle() {
  altAc("sorunlar");
  durum("Denetleniyor…");
  await cevir();
  while (mesgul) await new Promise((t) => setTimeout(t, 30));
  const h = etkin?.sorunlar.filter((s) => s.tur === "hata").length;
  const u = etkin?.sorunlar.length - h;
  durum(h ? `${h} hata bulundu` : u ? `Hata yok, ${u} uyarı var` : "Hata yok");
}

// ---- çalıştırma ----
const cikti = sec("#cikti");
let ciktiBoyu = 0;
function ciktiYaz(sinif, metin) {
  const altta = cikti.scrollHeight - cikti.scrollTop - cikti.clientHeight < 40;
  if (metin.length > 200_000) metin = metin.slice(-200_000);
  const son = cikti.lastElementChild;
  if (son && son.className === sinif && son.textContent.length < 4000) son.append(metin);
  else cikti.append(oge("span", { class: sinif }, metin));
  ciktiBoyu += metin.length;
  while (ciktiBoyu > 200_000 && cikti.childElementCount > 1) {
    ciktiBoyu -= cikti.firstElementChild.textContent.length;
    cikti.firstElementChild.remove();
  }
  if (altta) cikti.scrollTop = cikti.scrollHeight;
}
function satirBasi() { return !cikti.textContent || cikti.textContent.endsWith("\n") ? "" : "\n"; }
function ciktiTemizle() { cikti.replaceChildren(); ciktiBoyu = 0; }
async function calistir() {
  const d = etkin;
  if (!d || calisiyor) return;
  calisiyor = true;
  durduruldu = false;
  ciktiTemizle();
  ciktiYaz("bilgi", `${d.ad} çalışıyor\n`);
  altAc("cikti");
  sec("#girdi").hidden = false;
  girdiAc(true);
  durum(`${d.ad} çalışıyor`);
  tazele();
  try { await iste("calistir", { metin: d.duz.metin, ad: d.ad, dil: d.duz.dil }); }
  catch (h) {
    programBitti();
    const s = { ...h, tur: "hata" };
    ciktiYaz("hata", `Hata: ${h.satir ? `satır ${h.satir}: ` : ""}${h.ileti}\n`);
    durum("Çalıştırılamadı");
    if (d === etkin && h.satir) { d.sorunlar = [s]; sorunlariCiz(); altAc("sorunlar"); }
  }
}
function programBitti() {
  const odakta = sec("#girdi").contains(document.activeElement);
  calisiyor = false;
  sec("#girdi").hidden = true;
  sec("#girdi-yazi").value = "";
  if (odakta) etkin?.duz.alan.focus();
  tazele();
}
function girdiAc(acik) { for (const o of hepsi("#girdi input, #girdi button")) o.disabled = !acik; }
dinleyen.cikti = ({ hata, metin }) => { ciktiYaz(hata ? "hata" : "yazi", metin); bildir("alindi"); };
dinleyen.bitti = ({ kod }) => {
  const yazi = kod === 0 ? "Program bitti" : durduruldu || kod == null ? "Program durduruldu" : `Program ${kod} koduyla bitti`;
  ciktiYaz("bilgi", `${satirBasi()}${yazi}\n`);
  durum(yazi);
  programBitti();
};
sec("#girdi").onsubmit = (e) => {
  e.preventDefault();
  const k = sec("#girdi-yazi");
  bildir("girdi", { metin: k.value + "\n" });
  ciktiYaz("girdi", k.value + "\n");
  k.value = "";
};
sec("#girdi-bitir").onclick = () => { bildir("girdi_sonu"); girdiAc(false); ciktiYaz("bilgi", `${satirBasi()}Girdi bitirildi\n`); };
async function derle() {
  const d = etkin;
  if (!d || derleniyor) return;
  derleniyor = true;
  tazele();
  try {
    const c = await iste("derle", { metin: d.duz.metin, ad: d.ad, dil: d.duz.dil, yol: d.yol || klasor || "" });
    if (c) { ciktiYaz("bilgi", `${satirBasi()}Hazır: ${c.yol}\nDerleyici: ${c.derleyici}\n`); altAc("cikti"); durum(`Derlendi: ${c.yol}`); } else durum("Derleme iptal edildi");
  } catch (h) {
    bildirimHata(h.satir ? { ...h, ileti: `satır ${h.satir}: ${h.ileti}` } : h);
    durum("Derlenemedi");
  }
  derleniyor = false;
  tazele();
}
dinleyen.derleniyor = ({ yol }) => { durum("Derleniyor…"); ciktiYaz("bilgi", `${satirBasi()}Derleniyor: ${yol}\n`); altAc("cikti"); };
dinleyen.dosya = belgeAc;
dinleyen.hata = bildirimHata;
dinleyen.klasor = ({ yol }) => klasorKoy(yol);

// ---- gezgin ----
const acikDallar = new Set();
async function klasorSec() { try { const y = await iste("klasor_sec"); if (y) klasorKoy(y); } catch (h) { bildirimHata(h); } }
function klasorKoy(yol) { klasor = yol; acikDallar.clear(); depo.koy("klasor", yol); solAc("gezgin"); gezginYenile(); }
function klasorKapat() { klasor = null; depo.koy("klasor", null); gezginYenile(); }
function dosyaDali(o, kat, ac) {
  return oge("button", { type: "button", class: "dal", title: o.yol || o.ad, "data-yol": o.yol, style: `--kat:${kat}`, onclick: ac }, ikon("dosya"), oge("span", {}, o.ad));
}
async function dallar(yol, kat) {
  const { ogeler, kesildi } = await iste("listele", { yol });
  const cikan = [];
  for (const o of ogeler) {
    if (!o.klasor) { cikan.push(dosyaDali(o, kat, () => yoldanAc(o.yol))); continue; }
    const alt = oge("div", {});
    const doldur = async () => {
      try { alt.replaceChildren(...await dallar(o.yol, kat + 1)); } catch (h) { alt.replaceChildren(oge("p", { class: "ipucu" }, h.ileti)); }
    };
    const acik = acikDallar.has(o.yol);
    const ok = ikon("ok");
    ok.classList.add("ok-ikon");
    const dugme = oge("button", { type: "button", class: "dal", title: o.yol, "aria-expanded": String(acik), style: `--kat:${kat}`, onclick: async () => {
      if (acikDallar.delete(o.yol)) { dugme.setAttribute("aria-expanded", "false"); alt.replaceChildren(); return; }
      acikDallar.add(o.yol);
      dugme.setAttribute("aria-expanded", "true");
      await doldur();
      gezginSec();
    } }, ok, ikon("klasor"), oge("span", {}, o.ad));
    if (acik) await doldur();
    cikan.push(dugme, alt);
  }
  if (!ogeler.length) cikan.push(oge("p", { class: "ipucu" }, "Bu klasörde .p01 ya da .py dosyası yok."));
  if (kesildi) cikan.push(oge("p", { class: "ipucu" }, "Klasör çok kalabalık; ilk bölümü gösteriliyor."));
  return cikan;
}
let gezginNo = 0;
async function gezginYenile() {
  const no = ++gezginNo;
  const parcalar = [];
  if (klasor) {
    const kucuk = (ad, ik, yap) => { const b = oge("button", { type: "button", class: "dugme", "aria-label": ad, title: ad, onclick: yap }); b.append(ikon(ik)); return b; };
    parcalar.push(oge("div", { class: "bolum" }, oge("span", { title: klasor }, klasor.split(/[\\/]/).filter(Boolean).at(-1) || klasor), kucuk("Yenile", "yenile", gezginYenile), kucuk("Klasörü kapat", "kapat", klasorKapat)));
    try { parcalar.push(...await dallar(klasor, 0)); } catch (h) { parcalar.push(oge("p", { class: "ipucu" }, h.ileti)); }
  } else {
    const b = oge("button", { type: "button", class: "dugme cerceve", onclick: klasorSec }, ikon("klasor"), "Klasör aç");
    parcalar.push(oge("div", { class: "ipucu" }, "Dosyalarını burada görmek için bir klasör aç.", oge("br"), b));
  }
  if (no !== gezginNo) return;
  parcalar.push(oge("div", { class: "bolum" }, oge("span", {}, "Örnekler")), ...bilgi.ornekler.map((o) => dosyaDali(o, 0, () => ornekAc(o))));
  sec("#gezgin").replaceChildren(...parcalar);
  gezginSec();
}
function ornekAc(o) {
  const acik = belgeler.find((d) => d.ornek === o.ad && !d.yol);
  if (acik) return belgeSec(acik);
  belgeAc({ ad: o.ad, metin: o.metin }).ornek = o.ad;
}
function gezginSec() { for (const b of hepsi("#gezgin [data-yol]")) b.classList.toggle("secili", ayniYol(b.dataset.yol, etkin?.yol)); }
function komutlariCiz() {
  sec("#komutlar").replaceChildren(oge("p", { class: "ipucu" }, "Tıklayınca imlecin yerine eklenir. Sayı, komuttaki x adedidir."), ...bilgi.komutlar.map((k) =>
    oge("button", { type: "button", class: "komut", onclick: () => etkin?.duz.ekle("x".repeat(k.adet) + (k.en_az ? "." : " /")) },
      oge("span", { class: "adet" }, String(k.adet)), oge("span", { class: "kod" }, k.ad), oge("span", { class: "ne" }, ACIKLAMA[k.ad] || ""))));
}

// ---- durum çubuğu: imlecin altındaki simge ----
const blokta = (once) => once.lastIndexOf("{") > once.lastIndexOf("}");
const baytlar = (b) => b.match(/[01]{8}/g).map((s) => parseInt(s, 2));
function cozumle(d) {
  if (d.duz.dil !== "p01") return "";
  const metin = d.duz.metin, yer = d.duz.alan.selectionStart, once = metin.slice(0, yer);
  const bas = once.lastIndexOf("\n") + 1;
  let son = metin.indexOf("\n", yer);
  if (son < 0) son = metin.length;
  const satir = metin.slice(bas, son);
  let bulunan = null;
  for (const m of satir.matchAll(P01)) {
    if (bas + m.index > yer) break;
    if (bas + m.index + m[0].length >= yer && !m[1] && !m[7]) bulunan = m;
  }
  const kod = blokta(once);
  if (!kod && !/[(]/.test(once)) {
    // {} dışındaki her / bir veri satırını kapatır; ilk veri satırı 2 numaradır.
    const no = once.replace(/\{[^}]*\}/g, "").split("/").length + 1;
    const veri = satir.split("/")[0].match(/[01]+/g)?.join("") || "";
    const yazi = !/[x(*]/.test(satir) && veri && veri.length % 8 === 0 ? baytlar(veri).map((b) => bilgi.harfler[b] ?? "?").join("") : "";
    return satir.trim() && !/^\s*[{}]/.test(satir) ? `Veri satırı ${no}` + (yazi ? `: "${yazi.length > 60 ? yazi.slice(0, 60) + "…" : yazi}"` : "") : "";
  }
  if (!bulunan) return "";
  if (bulunan[2]) {
    const k = bilgi.komutlar.find((t) => t.adet === bulunan[2].length);
    return k ? `${bulunan[2].length} x: ${k.ad}, ${ACIKLAMA[k.ad] || ""}` : `${bulunan[2].length} x: böyle bir komut yok`;
  }
  if (bulunan[3]) return `Seçici: satır ${String.fromCharCode(...baytlar(bulunan[3]))}`;
  if (bulunan[4]) return bulunan[4][0] === "*" ? `Sayı: ${bulunan[4].slice(1, -1)}` : "";
  if (bulunan[5]) return bulunan[5].length % 8 ? "" : `Metin: "${baytlar(bulunan[5]).map((b) => bilgi.harfler[b] ?? "?").join("")}"`;
  return "";
}
function imlecGoster(k) {
  sec("#konum").textContent = `Satır ${k.satir}, sütun ${k.sutun}`;
  sec("#cozum").textContent = etkin.duz.metin.length < RENK_SINIRI ? cozumle(etkin) : "";
}

// ---- arama ----
let bulunanlar = [], bulYeri = -1;
const kucult = (s) => s.toLocaleLowerCase("tr");
function bulAc() {
  if (!etkin) return;
  const a = etkin.duz.alan, s = a.value.slice(a.selectionStart, a.selectionEnd);
  sec("#bul").hidden = false;
  if (s && !s.includes("\n")) sec("#bul-yazi").value = s;
  sec("#bul-yazi").focus();
  sec("#bul-yazi").select();
  bulYenile();
}
function bulKapat() { sec("#bul").hidden = true; bulIsaret(null); etkin?.duz.alan.focus(); }
function bulYenile() {
  bulunanlar = [];
  bulYeri = -1;
  bulIsaret(null);
  const q = sec("#bul-yazi").value;
  if (etkin && q) {
    let m = kucult(etkin.duz.metin), a = kucult(q);
    if (m.length !== etkin.duz.metin.length) { m = etkin.duz.metin; a = q; }
    for (let i = m.indexOf(a); i >= 0 && bulunanlar.length < 10_000; i = m.indexOf(a, i + a.length)) bulunanlar.push(i);
  }
  sec("#bul-sayi").textContent = !q ? "" : bulunanlar.length ? `${bulunanlar.length} sonuç` : "Sonuç yok";
  for (const b of ["#bul-once", "#bul-sonra"]) sec(b).disabled = !bulunanlar.length;
}
function bulIsaret(yer) {
  for (const o of hepsi(".bulunan")) o.remove();
  if (yer == null) return;
  const m = etkin.duz.metin, bas = m.lastIndexOf("\n", yer - 1) + 1, uz = sec("#bul-yazi").value.length;
  const satir = m.slice(0, yer).split("\n").length;
  // Boyu tek harf genişliğinden değil renklendirilmiş metinden ölçülür; sekme ve geniş harf kaymaz.
  const olcu = oge("pre", { style: "position:absolute;visibility:hidden;margin:0;font:inherit;tab-size:inherit;white-space:pre;width:max-content;padding:0" });
  etkin.duz.renk.parentElement.append(olcu);
  const en = (s) => { olcu.textContent = s; return olcu.getBoundingClientRect().width; };
  const sol = en(m.slice(bas, yer)), gen = en(m.slice(bas, yer + uz)) - sol;
  olcu.remove();
  const sol0 = parseFloat(getComputedStyle(etkin.duz.alan).paddingLeft), ust0 = parseFloat(getComputedStyle(etkin.duz.alan).paddingTop);
  const i = oge("div", { class: "bulunan" });
  Object.assign(i.style, { top: "0", left: `${sol0 + sol}px`, width: `${gen}px`, transform: `translateY(${ust0 + (satir - 1) * 21}px)` });
  // Renk katmanı kaydırmayla birlikte hareket eder.
  etkin.duz.renk.append(i);
}
function bulGit(yon) {
  if (!bulunanlar.length) return;
  if (bulYeri < 0) {
    const s = etkin.duz.alan.selectionStart, i = bulunanlar.findIndex((b) => b >= s);
    bulYeri = yon > 0 ? (i < 0 ? 0 : i) : (i < 0 ? bulunanlar.length : i) - 1;
    if (bulYeri < 0) bulYeri = bulunanlar.length - 1;
  } else bulYeri = (bulYeri + yon + bulunanlar.length) % bulunanlar.length;
  const yer = bulunanlar[bulYeri], once = etkin.duz.metin.slice(0, yer), odak = document.activeElement;
  etkin.duz.git(once.split("\n").length, [...once.slice(once.lastIndexOf("\n") + 1)].length + 1);
  etkin.duz.alan.setSelectionRange(yer, yer + sec("#bul-yazi").value.length);
  if (sec("#bul").contains(odak)) odak.focus();
  bulIsaret(yer);
  sec("#bul-sayi").textContent = `${bulYeri + 1} / ${bulunanlar.length}`;
}
sec("#bul-yazi").addEventListener("input", () => { bulYenile(); if (bulunanlar.length) bulGit(1); });
sec("#bul").onsubmit = (e) => e.preventDefault();
sec("#bul").addEventListener("keydown", (e) => {
  if (e.key === "Escape") { e.preventDefault(); bulKapat(); }
  if (e.key === "Enter" && e.target.id === "bul-yazi") { e.preventDefault(); bulGit(e.shiftKey ? -1 : 1); }
});
sec("#bul-once").onclick = () => bulGit(-1);
sec("#bul-sonra").onclick = () => bulGit(1);
sec("#bul-kapat").onclick = bulKapat;

// ---- paneller ----
const paneller = { sol: ["#alan", "solsuz"], sag: ["#ust", "sagsiz"], alt: ["#orta", "altsiz"] };
const panelAcik = (p) => !sec(paneller[p][0]).classList.contains(paneller[p][1]);
function panel(p, acik) {
  sec(paneller[p][0]).classList.toggle(paneller[p][1], !acik);
  sec({ sol: "#sol", sag: "#canli", alt: "#altpanel" }[p]).inert = !acik;
  sec(`#b-${p}`).style.visibility = acik ? "" : "hidden";
  sec(`#b-${p}`).tabIndex = acik ? 0 : -1;
  depo.koy("panel-" + p, acik);
  tazele();
}
function sekmecik(ad, secili) {
  for (const b of hepsi("[role=tab]", sec(ad))) {
    const bu = b.id === "s-" + secili;
    b.setAttribute("aria-selected", String(bu));
    b.tabIndex = bu ? 0 : -1;
    sec("#" + b.getAttribute("aria-controls")).hidden = !bu;
  }
}
function altAc(s) { if (!panelAcik("alt")) panel("alt", true); sekmecik("#altpanel .sekmecik", s); }
function solAc(s) { if (!panelAcik("sol")) panel("sol", true); sekmecik("#sol .sekmecik", s); }
for (const b of hepsi("#altpanel [role=tab]")) b.onclick = () => altAc(b.id.slice(2));
for (const b of hepsi("#sol [role=tab]")) b.onclick = () => solAc(b.id.slice(2));
for (const l of hepsi("[role=tablist]")) l.addEventListener("keydown", (e) => {
  const s = hepsi("[role=tab]", l), i = s.indexOf(document.activeElement);
  const y = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: s.length - 1 }[e.key];
  if (i < 0 || y === undefined) return;
  e.preventDefault();
  const no = (y + s.length) % s.length;
  s[no].click();
  hepsi("[role=tab]", l)[no].focus();
});
const boyut = {
  sol: { kok: "#alan", olc: () => sec("#sol").offsetWidth, sinir: () => [160, innerWidth * 0.5], yon: 1, eksen: "clientX" },
  sag: { kok: "#ust", olc: () => sec("#canli").offsetWidth, sinir: () => [180, sec("#ust").offsetWidth - 200], yon: -1, eksen: "clientX" },
  alt: { kok: "#orta", olc: () => sec("#altpanel").offsetHeight, sinir: () => [80, sec("#orta").offsetHeight - 120], yon: -1, eksen: "clientY" },
};
for (const [ad, b] of Object.entries(boyut)) {
  const ayrac = sec("#b-" + ad);
  const koy = (n, sakla = true) => {
    const [az, cok] = b.sinir();
    n = Math.round(Math.max(az, Math.min(cok, n)));
    sec(b.kok).style.setProperty("--" + ad, n + "px");
    ayrac.setAttribute("aria-valuenow", n);
    if (sakla) depo.koy("boyut-" + ad, n);
  };
  b.koy = koy;
  ayrac.addEventListener("pointerdown", (e) => {
    const ilk = e[b.eksen], n = b.olc();
    ayrac.setPointerCapture(e.pointerId);
    ayrac.classList.add("tutuldu");
    const oyna = (o) => koy(n + (o[b.eksen] - ilk) * b.yon);
    const birak = () => { ayrac.classList.remove("tutuldu"); ayrac.removeEventListener("pointermove", oyna); };
    ayrac.addEventListener("pointermove", oyna);
    ayrac.addEventListener("lostpointercapture", birak, { once: true });
  });
  ayrac.addEventListener("keydown", (e) => {
    const y = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (!y) return;
    e.preventDefault();
    koy(b.olc() + y * b.yon * 16);
  });
}

// ---- komutlar, menüler, araç çubuğu ----
const belgeVar = () => !!etkin;
const KOMUT = {
  yeni: { ad: "Yeni Pyh0n m1n1 dosyası", tus: "Ctrl+N", ikon: "yeni", yap: () => yeniBelge("p01") },
  yeniPy: { ad: "Yeni Python dosyası", tus: "Ctrl+Shift+N", yap: () => yeniBelge("py") },
  ac: { ad: "Dosya aç…", tus: "Ctrl+O", ikon: "ac", yap: dosyaAc },
  klasor: { ad: "Klasör aç…", tus: "Ctrl+Shift+O", ikon: "klasor", yap: klasorSec },
  kaydet: { ad: "Kaydet", tus: "Ctrl+S", ikon: "kaydet", yap: () => belgeKaydet(etkin), olur: belgeVar },
  farkli: { ad: "Farklı kaydet…", tus: "Ctrl+Shift+S", yap: () => belgeKaydet(etkin, true), olur: belgeVar },
  kapat: { ad: "Sekmeyi kapat", tus: "Ctrl+W", yap: () => belgeKapat(etkin), olur: belgeVar },
  cik: { ad: "Çıkış", tus: "Alt+F4", yerel: true, yap: () => window.kapatmaIstendi() },
  geri: { ad: "Geri al", tus: "Ctrl+Z", yerel: true, ikon: "geri", yap: () => etkin.duz.geriAl(), olur: () => !!etkin?.duz.gecmis.length },
  ileri: { ad: "Yinele", tus: "Ctrl+Y", yerel: true, ikon: "ileri", yap: () => etkin.duz.ileriAl(), olur: () => !!etkin?.duz.gelecek.length },
  tumu: { ad: "Tümünü seç", tus: "Ctrl+A", yerel: true, yap: () => { etkin.duz.alan.focus(); etkin.duz.alan.select(); }, olur: belgeVar },
  bul: { ad: "Bul", tus: "Ctrl+F", ikon: "ara", yap: bulAc, olur: belgeVar },
  calistir: { ad: "Çalıştır", tus: "F5", ikon: "calistir", yap: calistir, olur: () => !!etkin && !calisiyor },
  durdur: { ad: "Durdur", tus: "Shift+F5", ikon: "durdur", yap: () => { durduruldu = true; bildir("durdur"); }, olur: () => calisiyor },
  denetle: { ad: "Denetle", tus: "F7", ikon: "denetle", yap: denetle, olur: belgeVar },
  derle: { ad: "EXE derle", tus: "Ctrl+B", ikon: "derle", yap: derle, olur: () => !!etkin && !derleniyor },
  sekmede: { ad: "Çeviriyi yeni sekmede aç", ikon: "cevir", yap: () => yeniBelge(canli.dil, canli.metin), olur: () => canliGecerli },
  solPanel: { ad: "Yan panel", tus: "Ctrl+1", secim: () => panelAcik("sol"), yap: () => panel("sol", !panelAcik("sol")) },
  canliPanel: { ad: "Canlı çeviri", tus: "Ctrl+2", ikon: "cevir", secim: () => panelAcik("sag"), yap: () => panel("sag", !panelAcik("sag")) },
  altPanel: { ad: "Alt panel", tus: "Ctrl+3", secim: () => panelAcik("alt"), yap: () => panel("alt", !panelAcik("alt")) },
  komutlar: { ad: "Komut listesi", tus: "F1", yap: () => solAc("komutlar") },
  hakkinda: { ad: "Hakkında", yap: () => sor("Pyh0n m1n1 Stüdyo", `Sürüm ${bilgi.surum}. Pyh0n m1n1 ve Python dosyalarını yazar, çalıştırır, çevirir ve exe olarak derler.`, [["", "Kapat", true]]) },
};
const MENU = [
  ["Dosya", ["yeni", "yeniPy", "-", "ac", "klasor", "-", "kaydet", "farkli", "-", "kapat", "cik"]],
  ["Düzenle", ["geri", "ileri", "-", "tumu", "bul"]],
  ["Çalıştır", ["calistir", "durdur", "-", "denetle", "derle", "sekmede"]],
  ["Görünüm", ["solPanel", "canliPanel", "altPanel"]],
  ["Yardım", ["komutlar", "hakkinda"]],
];
const yapilir = (k) => !k.olur || k.olur();
function yap(k) { if (!soruAcik() && yapilir(k)) k.yap(); }
let acikMenu = null;
function menuKapat(odak = false) {
  if (!acikMenu) return;
  sec(".acilan", acikMenu).remove();
  const b = sec("button", acikMenu);
  b.setAttribute("aria-expanded", "false");
  acikMenu = null;
  if (odak) b.focus();
}
function menuAc(kok, adlar) {
  menuKapat();
  acikMenu = kok;
  sec("button", kok).setAttribute("aria-expanded", "true");
  kok.append(oge("div", { class: "acilan", role: "menu" }, ...adlar.map((a) => {
    if (a === "-") return oge("hr", { role: "separator" });
    const k = KOMUT[a], s = k.secim?.();
    return oge("button", { type: "button", role: k.secim ? "menuitemcheckbox" : "menuitem", "aria-checked": k.secim ? String(s) : null, tabindex: -1, disabled: !yapilir(k),
      onclick: () => { menuKapat(); etkin?.duz.alan.focus(); yap(k); } }, k.secim ? (s ? ikon("denetle") : null) : k.ikon ? ikon(k.ikon) : null, oge("span", { class: "ad" }, k.ad), k.tus ? oge("kbd", {}, k.tus) : null);
  })));
  sec(".acilan button:not(:disabled)", kok)?.focus();
}
sec("#menu").prepend(...MENU.map(([ad, adlar], i) => {
  const kok = oge("div", { class: "menu-kok", role: "none" });
  kok.append(oge("button", { type: "button", role: "menuitem", "aria-haspopup": "menu", "aria-expanded": "false", tabindex: i ? -1 : 0,
    onclick: () => (acikMenu === kok ? menuKapat(true) : menuAc(kok, adlar)), onpointerenter: () => acikMenu && acikMenu !== kok && menuAc(kok, adlar) }, ad));
  kok.adlar = adlar;
  return kok;
}));
sec("#menu").addEventListener("keydown", (e) => {
  const kokler = hepsi(".menu-kok"), i = kokler.findIndex((k) => k.contains(document.activeElement));
  if (i < 0) return;
  if (e.key === "Escape") { e.preventDefault(); if (acikMenu) menuKapat(true); else etkin?.duz.alan.focus(); return; }
  if (e.key === "Tab") { menuKapat(); return; }
  if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
    e.preventDefault();
    const y = kokler[(i + (e.key === "ArrowRight" ? 1 : -1) + kokler.length) % kokler.length];
    if (acikMenu) menuAc(y, y.adlar); else sec("button", y).focus();
    return;
  }
  if (!["ArrowDown", "ArrowUp", "Home", "End"].includes(e.key)) return;
  e.preventDefault();
  if (!acikMenu) return menuAc(kokler[i], kokler[i].adlar);
  const o = hepsi(".acilan button:not(:disabled)"), n = o.indexOf(document.activeElement);
  o[{ ArrowDown: (n + 1) % o.length, ArrowUp: (n - 1 + o.length) % o.length, Home: 0, End: o.length - 1 }[e.key]]?.focus();
});
addEventListener("pointerdown", (e) => { if (acikMenu && !acikMenu.contains(e.target)) menuKapat(); });
addEventListener("blur", () => menuKapat());

const ARAC = ["yeni", "ac", "klasor", "kaydet", "-", "geri", "ileri", "-", "calistir!", "durdur", "-", "denetle+", "derle+", ">", "canliPanel+"];
sec("#araclar").append(...ARAC.map((a) => {
  if (a === "-") return oge("span", { class: "ayrac" });
  if (a === ">") return oge("span", { class: "sag" });
  const ad = a.replace(/[!+]$/, ""), k = KOMUT[ad], yazili = ad !== a, ipucu = k.ad.replace("…", "") + (k.tus ? ` (${k.tus})` : "");
  return oge("button", { type: "button", class: "dugme" + (a.endsWith("!") ? " ana" : ""), "data-komut": ad, title: ipucu, "aria-label": yazili ? null : k.ad.replace("…", ""),
    onpointerdown: (e) => e.preventDefault(), onclick: () => yap(k) }, ikon(k.ikon), yazili ? k.ad : null);
}));
function tazele() {
  for (const b of hepsi("[data-komut]")) {
    const k = KOMUT[b.dataset.komut];
    b.disabled = !yapilir(k);
    if (k.secim) b.setAttribute("aria-pressed", String(k.secim()));
  }
  for (const b of ["#canli-kopyala", "#canli-ac"]) sec(b).disabled = !canliGecerli;
  for (const b of hepsi(".komut")) b.disabled = etkin?.duz.dil !== "p01";
}
sec("#canli-kopyala").onclick = () => durum(kopyala(canli.metin) ? "Panoya kopyalandı" : "Kopyalanamadı");
sec("#canli-ac").onclick = () => yap(KOMUT.sekmede);
sec("#cikti-temizle").onclick = ciktiTemizle;
sec("#bos").append(...["yeni", "yeniPy", "ac", "klasor"].map((a) => oge("button", { type: "button", class: "dugme cerceve", onclick: () => yap(KOMUT[a]) }, ikon(KOMUT[a].ikon || "yeni"), KOMUT[a].ad)));

const KISAYOL = new Map(Object.values(KOMUT).filter((k) => k.tus && !k.yerel).map((k) => [k.tus.toLowerCase(), k]));
addEventListener("keydown", (e) => {
  if (soruAcik() || e.altKey) return;
  if (e.ctrlKey && e.key === "Tab" && belgeler.length) {
    e.preventDefault();
    const n = belgeler.length;
    return belgeSec(belgeler[(belgeler.indexOf(etkin) + (e.shiftKey ? -1 : 1) + n) % n]);
  }
  if (e.key === "F3") { e.preventDefault(); return bulGit(e.shiftKey ? -1 : 1); }
  const k = KISAYOL.get((e.ctrlKey ? "ctrl+" : "") + (e.shiftKey ? "shift+" : "") + e.key.toLowerCase());
  if (!k) return;
  e.preventDefault();
  if (!e.repeat) { menuKapat(); yap(k); }
});

// ---- açılış ----
for (const p of Object.keys(paneller)) if (depo.al("panel-" + p, true) === false) panel(p, false);
function boyutlariKoy() { for (const [ad, b] of Object.entries(boyut)) { const n = depo.al("boyut-" + ad); if (typeof n === "number") b.koy(n, false); } }
boyutlariKoy();
addEventListener("resize", boyutlariKoy);
sorunlariCiz();
tazele();
iste("basla").then((b) => {
  bilgi = b;
  klasor = depo.al("klasor");
  komutlariCiz();
  gezginYenile();
  if (b.dosya) belgeAc(b.dosya);
  else if (!b.dosya_hatasi) ornekAc(b.ornekler[0]);
  if (b.dosya_hatasi) { belgeSec(null); bildirimHata(b.dosya_hatasi); }
});
