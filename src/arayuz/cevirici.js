"use strict";
const DIL_ADI = { py: "Python", p01: "Pyh0n m1n1" };
const karsi = (d) => (d === "py" ? "p01" : "py");
let yon = "py", ornekler = [], dosya = null, sira = 0, bekle = 0, mesgul = false, yeniden = false, gecerli = false;

const kaynak = new Duzenleyici({ dil: "py", ad: "Çevrilecek kod", degisti: () => planla(300), imlec: (k) => (sec("#konum").textContent = `Satır ${k.satir}, sütun ${k.sutun}`) });
const sonuc = new Duzenleyici({ dil: "p01", ad: "Çeviri sonucu", saltOkunur: true });
sec("#kaynak").prepend(kaynak.kok);
sec("#sonuc").append(sonuc.kok);

const durum = (y) => (sec("#durum").textContent = y);
function gorunum() {
  sec(`input[value=${yon}]`).checked = true;
  kaynak.dil = yon;
  sonuc.dil = karsi(yon);
  sec("#kaynak-ad").textContent = DIL_ADI[yon] + (dosya ? ` — ${dosya.ad}` : "");
  sec("#sonuc-ad").textContent = DIL_ADI[karsi(yon)];
  sec("#bos").textContent = `${DIL_ADI[yon]} kodunu buraya yaz ya da yapıştır. .${yon} dosyasını sürükleyip bırakabilirsin.`;
  dugmeler();
}
function dugmeler() {
  const bos = !kaynak.metin.trim();
  sec("#bos").hidden = kaynak.metin !== "";
  sec("#temizle").disabled = kaynak.metin === "";
  for (const id of ["#kopyala", "#kaydet", "#degistir"]) sec(id).disabled = id === "#degistir" ? !gecerli && !bos : !gecerli;
}
function planla(sure = 0) {
  gecerli = false;
  sira++;
  sec("#sonuc").classList.add("eski");
  dugmeler();
  clearTimeout(bekle);
  bekle = setTimeout(cevir, sure);
}
async function cevir() {
  if (mesgul) { yeniden = true; return; }
  const no = sira, metin = kaynak.metin;
  const liste = sec("#sorunlar");
  if (!metin.trim()) {
    sonuc.yaz("");
    liste.hidden = true;
    sec("#sonuc").classList.remove("eski");
    durum("Hazır");
    return dugmeler();
  }
  mesgul = true;
  durum("Çevriliyor…");
  let sorunlar = [];
  try {
    const c = await iste(yon === "py" ? "py2pm1" : "pm12py", { metin });
    if (no === sira) {
      gecerli = true;
      sonuc.yaz(c.metin);
      sorunlar = c.uyarilar.map(uyariyiAyir);
      durum(sorunlar.length ? `Çevrildi, ${sorunlar.length} uyarı var` : "Çevrildi");
    }
  } catch (h) {
    if (no === sira) {
      sonuc.yaz("");
      sorunlar = [{ tur: "hata", ...h }];
      durum("Çevrilemedi: aşağıdaki hatayı düzelt");
    }
  }
  mesgul = false;
  if (yeniden) { yeniden = false; return cevir(); }
  if (no !== sira) return;
  sec("#sonuc").classList.remove("eski");
  kaynak.isaretle(sorunlar.filter((s) => s.tur === "hata").map((s) => s.satir));
  liste.replaceChildren(...sorunlar.map((s) => sorunSatiri({ ...s, git: (a, b) => kaynak.git(a, b) })));
  liste.hidden = !sorunlar.length;
  dugmeler();
}
function yukle(d) {
  dosya = d.yol ? d : null;
  yon = uzantiDil(d.ad);
  gorunum();
  kaynak.yaz(d.metin.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n"));
  kaynak.git(1, 1);
  planla();
}
function hataGoster(h) {
  const l = sec("#sorunlar");
  l.replaceChildren(sorunSatiri({ tur: "hata", ...h }));
  l.hidden = false;
}
async function ac() {
  try { const d = await iste("ac"); if (d[0]) yukle(d[0]); } catch (h) { hataGoster(h); }
}
async function kaydet() {
  if (!gecerli) return;
  const uzanti = karsi(yon);
  const ad = (dosya?.ad || "program").replace(/\.[^.]*$/, "") + "." + uzanti;
  try {
    const d = await iste("farkli_kaydet", { metin: sonuc.metin, uzanti, ad, yol: dosya?.yol || "" });
    if (d) durum(`Kaydedildi: ${d.yol}`);
  } catch (h) { hataGoster(h); }
}
hepsi("input[name=yon]").forEach((r) => r.addEventListener("change", () => { yon = r.value; dosya = null; gorunum(); kaynak.ciz(); planla(); }));
sec("#degistir").onclick = () => {
  const metin = sonuc.metin;
  yon = karsi(yon);
  dosya = null;
  gorunum();
  kaynak.yaz(metin);
  planla();
};
sec("#ornek").onclick = () => yukle(ornekler.find((o) => o.ad === (yon === "py" ? "asal.py" : "fizzbuzz.p01")));
sec("#ac").onclick = ac;
sec("#temizle").onclick = () => { dosya = null; kaynak.yaz(""); gorunum(); planla(); kaynak.alan.focus(); };
sec("#kopyala").onclick = () => durum(kopyala(sonuc.metin) ? "Panoya kopyalandı" : "Kopyalanamadı");
sec("#kaydet").onclick = kaydet;
addEventListener("keydown", (e) => {
  if (!e.ctrlKey || e.altKey) return;
  const t = e.key.toLowerCase();
  if (t === "o") { e.preventDefault(); ac(); }
  if (t === "s") { e.preventDefault(); kaydet(); }
});
dinleyen.dosya = yukle;
dinleyen.hata = hataGoster;
dinleyen.klasor = () => hataGoster({ ileti: "Klasör değil, .py ya da .p01 dosyası bırak." });
window.kapatmaIstendi = () => bildir("kapat");
gorunum();
iste("basla").then((b) => {
  ornekler = b.ornekler;
  if (b.dosya) yukle(b.dosya); else { planla(); kaynak.alan.focus(); }
  if (b.dosya_hatasi) hataGoster(b.dosya_hatasi);
});
