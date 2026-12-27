"use strict";
// ---- program ile konuşma ----
const bekleyen = new Map();
let sonNo = 0;
function iste(komut, veri = {}) {
  return new Promise((tamam, olmadi) => {
    const id = ++sonNo;
    bekleyen.set(id, { tamam, olmadi });
    window.ipc.postMessage(JSON.stringify({ ...veri, id, komut }));
  });
}
function bildir(komut, veri = {}) {
  window.ipc.postMessage(JSON.stringify({ ...veri, id: 0, komut }));
}
window.yanit = (id, oldu, veri) => {
  const b = bekleyen.get(id);
  bekleyen.delete(id);
  if (b) (oldu ? b.tamam : b.olmadi)(veri);
};
const dinleyen = {};
window.olay = (ad, veri) => dinleyen[ad]?.(veri);

const sec = (s, k = document) => k.querySelector(s);
const hepsi = (s, k = document) => [...k.querySelectorAll(s)];
function oge(ad, ozellik = {}, ...icerik) {
  const o = document.createElement(ad);
  for (const [a, d] of Object.entries(ozellik)) {
    if (a.startsWith("on")) o.addEventListener(a.slice(2), d);
    else if (d === true) o.setAttribute(a, "");
    else if (d !== false && d != null) o.setAttribute(a, d);
  }
  o.append(...icerik.filter((i) => i != null));
  return o;
}

// ---- simgeler (tek aile, 24'lük ızgara) ----
const YOLLAR = {
  yeni: "M14 3H6v18h12V7zM14 3v4h4M12 11v6M9 14h6",
  ac: "M3 19V5h6l2 3h9v3M3 19l3-8h16l-3 8z",
  klasor: "M3 5h6l2 3h10v11H3z",
  kaydet: "M5 3h12l4 4v14H3V3zM7 3v6h9V3M7 21v-7h10v7",
  geri: "M9 14L4 9l5-5M4 9h10a6 6 0 010 12h-3",
  ileri: "M15 14l5-5-5-5M20 9H10a6 6 0 000 12h3",
  calistir: "M7 4l13 8-13 8z",
  durdur: "M6 6h12v12H6z",
  derle: "M12 2l9 5v10l-9 5-9-5V7zM3 7l9 5 9-5M12 12v10",
  denetle: "M4 12l5 5L20 6",
  cevir: "M4 8h15M15 4l4 4-4 4M20 16H5M9 12l-4 4 4 4",
  ara: "M11 4a7 7 0 100 14 7 7 0 000-14zM16 16l5 5",
  kapat: "M6 6l12 12M18 6L6 18",
  dosya: "M14 3H6v18h12V7zM14 3v4h4",
  ok: "M9 6l6 6-6 6",
  hata: "M12 3a9 9 0 100 18 9 9 0 000-18zM9 9l6 6M15 9l-6 6",
  uyari: "M12 4L2 20h20zM12 10v5M12 17.5v.5",
  tamam: "M12 3a9 9 0 100 18 9 9 0 000-18zM8 12l3 3 5-6",
  kopyala: "M9 9h11v12H9zM5 15H4V3h11v2",
  yenile: "M20 11a8 8 0 10-2 6M20 5v6h-6",
  temizle: "M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14",
  yukari: "M6 15l6-6 6 6",
  asagi: "M6 9l6 6 6-6",
  gonder: "M4 12h15M13 6l6 6-6 6",
};
const SVG = "http://www.w3.org/2000/svg";
function ikon(ad) {
  const s = document.createElementNS(SVG, "svg");
  s.setAttribute("viewBox", "0 0 24 24");
  s.setAttribute("class", "ikon");
  s.setAttribute("aria-hidden", "true");
  const y = document.createElementNS(SVG, "path");
  y.setAttribute("d", YOLLAR[ad] || "");
  s.append(y);
  return s;
}
hepsi("[data-ikon]").forEach((o) => o.prepend(ikon(o.dataset.ikon)));

// ---- renklendirme ----
const kacir = (s) => s.replace(/[&<>]/g, (k) => (k === "&" ? "&amp;" : k === "<" ? "&lt;" : "&gt;"));
const P01 = /(\s+)|(x{3,})|(xx[01]{8}(?:x[01]{8})*xx)|(\*[-\d.]*\*|\d+x|\[[01]\])|([01]+)|([{}])|([./()])|([^\s])/g;
const PYTHON = new RegExp(
  String.raw`(\s+)|([fFrRbBuU]{0,2}(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|(#[^\n]*)|(\d[\w.]*)|([^\W\d][\p{L}\p{N}_]*|[\p{L}_][\p{L}\p{N}_]*)|(.)`, "gu");
const ANAHTAR = new Set("and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield True False None match case".split(" "));
const HAZIR = new Set("print input int str len range float bool abs min max sum list dict set tuple open sorted enumerate zip".split(" "));
function renklendir(metin, dil) {
  let c = "";
  const ekle = (sinif, s) => { c += sinif ? `<span class="t-${sinif}">${kacir(s)}</span>` : kacir(s); };
  if (dil === "p01") {
    for (const m of metin.matchAll(P01)) {
      const n = m.findIndex((d, i) => i > 0 && d !== undefined);
      ekle(["", "", "komut", "secici", "sayi", "bit", "blok", "imla", "yanlis"][n], m[0]);
    }
  } else {
    for (const m of metin.matchAll(PYTHON)) {
      if (m[2]) ekle("yazi", m[0]);
      else if (m[3]) ekle("yorum", m[0]);
      else if (m[4]) ekle("sayi", m[0]);
      else if (m[5]) ekle(ANAHTAR.has(m[0]) ? "anahtar" : HAZIR.has(m[0]) ? "komut" : "", m[0]);
      else ekle("", m[0]);
    }
  }
  return c;
}

// ---- düzenleyici ----
const RENK_SINIRI = 150_000;
class Duzenleyici {
  constructor({ dil, metin = "", saltOkunur = false, ad, degisti, imlec }) {
    this.dil = dil;
    this.degisti = degisti;
    this.imlecOynadi = imlec;
    this.sorunlar = new Set();
    this.numara = oge("pre");
    this.renk = oge("pre", { class: "renk", "aria-hidden": "true" });
    this.isaretler = oge("div");
    this.alan = oge("textarea", { spellcheck: "false", autocomplete: "off", autocapitalize: "off", wrap: "off", "aria-label": ad, readonly: saltOkunur });
    this.kok = oge("div", { class: "duzenleyici" },
      oge("div", { class: "numaralar", "aria-hidden": "true" }, this.numara),
      oge("div", { class: "alan" }, this.isaretler, this.renk, this.alan));
    this.alan.value = metin;
    this.gecmisiSil();
    // Tarayıcının geri alma geçmişi bütün sekmelerde ortaktır; her düzenleyici kendi geçmişini tutar.
    this.alan.addEventListener("beforeinput", (e) => {
      if (e.inputType === "historyUndo" || e.inputType === "historyRedo") {
        e.preventDefault();
        if (e.inputType === "historyUndo") this.geriAl(); else this.ileriAl();
      } else this.onceSecim = [this.alan.selectionStart, this.alan.selectionEnd];
    });
    this.alan.addEventListener("input", () => { this.hatirla(); this.guncelle(); });
    this.alan.addEventListener("scroll", () => this.kaydir());
    this.alan.addEventListener("keydown", (e) => this.tus(e));
    for (const o of ["keyup", "pointerup", "focus", "select"]) this.alan.addEventListener(o, () => this.imlec());
    this.ciz();
  }
  get metin() { return this.alan.value; }
  guncelle() { this.sorunlar.clear(); this.ciz(); this.degisti?.(); }
  gecmisiSil() { this.gecmis = []; this.gelecek = []; this.onceki = this.alan.value; }
  /** Değişen parçayı saklar; art arda yazılan harfler tek adımda geri alınır. */
  hatirla() {
    const a = this.onceki, b = this.alan.value;
    if (a === b) return;
    const kisa = Math.min(a.length, b.length);
    let bas = 0, son = 0;
    while (bas < kisa && a[bas] === b[bas]) bas++;
    while (son < kisa - bas && a[a.length - 1 - son] === b[b.length - 1 - son]) son++;
    const adim = { bas, eski: a.slice(bas, a.length - son), yeni: b.slice(bas, b.length - son), secim: this.onceSecim, an: Date.now() };
    const ust = this.gecmis.at(-1);
    this.onceki = b;
    this.gelecek = [];
    const surer = ust && !adim.eski && !ust.eski && adim.yeni.length === 1 && /\S/.test(adim.yeni)
      && ust.bas + ust.yeni.length === bas && adim.an - ust.an < 1500;
    if (surer) { ust.yeni += adim.yeni; ust.an = adim.an; return; }
    this.gecmis.push(adim);
    if (this.gecmis.length > 1000) this.gecmis.shift();
  }
  uygula(bas, cikan, giren, secim) {
    const m = this.alan.value;
    this.alan.value = this.onceki = m.slice(0, bas) + giren + m.slice(bas + cikan.length);
    this.alan.focus();
    this.alan.setSelectionRange(...secim);
    this.guncelle();
    this.gorunurYap();
    this.kaydir();
  }
  geriAl() {
    const a = this.gecmis.pop();
    if (!a) return;
    this.gelecek.push(a);
    this.uygula(a.bas, a.yeni, a.eski, a.secim || [a.bas, a.bas + a.eski.length]);
  }
  ileriAl() {
    const a = this.gelecek.pop();
    if (!a) return;
    this.gecmis.push({ ...a, an: 0 });
    this.uygula(a.bas, a.eski, a.yeni, [a.bas + a.yeni.length, a.bas + a.yeni.length]);
  }
  // Dışarıdan gelen metin; geri alma geçmişi sıfırlanır.
  yaz(metin) {
    const [ust, sol] = [this.alan.scrollTop, this.alan.scrollLeft];
    this.alan.value = metin;
    this.gecmisiSil();
    this.sorunlar.clear();
    this.ciz();
    this.alan.scrollTop = ust;
    this.alan.scrollLeft = sol;
    this.kaydir();
  }
  ekle(metin) {
    this.alan.focus();
    document.execCommand("insertText", false, metin);
  }
  tus(e) {
    if (this.alan.readOnly || e.altKey) return;
    if (e.ctrlKey) {
      const t = e.key.toLowerCase();
      if (t !== "z" && t !== "y") return;
      e.preventDefault();
      if (t === "y" || e.shiftKey) this.ileriAl(); else this.geriAl();
      return;
    }
    const a = this.alan;
    if (e.key === "Escape") { this.tabBirak = true; return; }
    if (e.key === "Tab" && !this.tabBirak) {
      e.preventDefault();
      const bas = a.value.lastIndexOf("\n", a.selectionStart - 1) + 1;
      const cok = a.value.slice(a.selectionStart, a.selectionEnd).includes("\n");
      if (!cok && !e.shiftKey) return this.ekle("    ");
      const son = a.selectionEnd;
      const blok = a.value.slice(bas, son);
      const yeni = e.shiftKey ? blok.replace(/^ {1,4}/gm, "") : blok.replace(/^/gm, "    ");
      if (yeni === blok) return;
      a.setSelectionRange(bas, son);
      this.ekle(yeni);
      if (cok) a.setSelectionRange(bas, bas + yeni.length);
    } else if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      const bas = a.value.lastIndexOf("\n", a.selectionStart - 1) + 1;
      const satir = a.value.slice(bas, a.selectionStart);
      const ic = /^[ \t]*/.exec(satir)[0];
      const acik = this.dil === "py" ? /:\s*$/.test(satir) : /\{\s*$/.test(satir);
      this.ekle("\n" + ic + (acik ? (this.dil === "py" ? "    " : "  ") : ""));
      this.gorunurYap();
    }
    this.tabBirak = false;
  }
  ciz() {
    const metin = this.alan.value;
    const buyuk = metin.length > RENK_SINIRI;
    this.kok.classList.toggle("duz", buyuk);
    this.renk.innerHTML = buyuk ? "" : renklendir(metin, this.dil) + "\n";
    this.satirSayisi = metin.split("\n").length;
    this.sonImlec = 0;
    this.imlec();
  }
  konum() {
    const once = this.alan.value.slice(0, this.alan.selectionDirection === "backward" ? this.alan.selectionStart : this.alan.selectionEnd);
    const bas = once.lastIndexOf("\n") + 1;
    let satir = 1;
    for (let i = once.indexOf("\n"); i >= 0; i = once.indexOf("\n", i + 1)) satir++;
    return { satir, sutun: [...once.slice(bas)].length + 1 };
  }
  imlec() {
    const k = this.konum();
    if (k.satir !== this.sonImlec) {
      this.sonImlec = k.satir;
      this.numaraCiz();
    }
    this.imlecOynadi?.(k);
  }
  numaraCiz() {
    let n = "";
    for (let i = 1; i <= this.satirSayisi; i++) {
      n += (this.sorunlar.has(i) ? `<i>${i}</i>` : i === this.sonImlec ? `<b>${i}</b>` : i) + "\n";
    }
    this.numara.innerHTML = n;
    const serit = (satir, sinif) => {
      const s = oge("div", { class: "isaret " + sinif });
      s.style.transform = `translateY(calc(${satir - 1} * var(--satir)))`;
      return s;
    };
    this.isaretler.replaceChildren(
      ...(this.alan.readOnly ? [] : [serit(this.sonImlec, "imlec")]),
      ...[...this.sorunlar].map((s) => serit(s, "sorunlu")));
  }
  isaretle(satirlar) {
    this.sorunlar = new Set(satirlar.filter((s) => s > 0));
    this.numaraCiz();
  }
  kaydir() {
    const { scrollTop: u, scrollLeft: s } = this.alan;
    this.renk.style.transform = `translate(${-s}px, ${-u}px)`;
    this.isaretler.style.transform = this.numara.style.transform = `translateY(${-u}px)`;
  }
  gorunurYap() {
    const { satir } = this.konum();
    const y = (satir - 1) * 21;
    if (y < this.alan.scrollTop) this.alan.scrollTop = y;
    else if (y + 50 > this.alan.scrollTop + this.alan.clientHeight) this.alan.scrollTop = y + 50 - this.alan.clientHeight;
  }
  git(satir, sutun = 1) {
    const metin = this.alan.value;
    let i = 0;
    for (let n = 1; n < satir; n++) {
      const s = metin.indexOf("\n", i);
      if (s < 0) break;
      i = s + 1;
    }
    let son = metin.indexOf("\n", i);
    if (son < 0) son = metin.length;
    const yer = i + [...metin.slice(i, son)].slice(0, Math.max(0, sutun - 1)).join("").length;
    this.alan.focus();
    this.alan.setSelectionRange(yer, yer);
    this.alan.scrollTop = Math.max(0, (satir - 1) * 21 - this.alan.clientHeight / 2);
    this.alan.scrollLeft = Math.max(0, (sutun - 40) * 8);
    this.kaydir();
    this.imlec();
  }
}

// ---- küçük parçalar ----
function sorunSatiri({ tur, ileti, satir = 0, sutun = 0, git }) {
  const yer = satir ? `Satır ${satir}` + (sutun ? `, sütun ${sutun}` : "") : "";
  return oge("button", { class: "sorun " + tur, type: "button", onclick: () => satir && git?.(satir, sutun || 1) },
    ikon(tur === "hata" ? "hata" : "uyari"),
    oge("span", { class: "soz" }, (tur === "hata" ? "Hata: " : "Uyarı: ") + ileti),
    yer ? oge("span", { class: "yer" }, yer) : null);
}
function uyariyiAyir(u) {
  const m = /^satır (\d+): ([\s\S]*)$/.exec(u);
  return m ? { tur: "uyari", satir: +m[1], ileti: m[2] } : { tur: "uyari", ileti: u };
}
function kopyala(metin) {
  const odak = document.activeElement;
  const gecici = oge("textarea", { "aria-hidden": "true", style: "position:fixed;left:-99px" });
  gecici.value = metin;
  document.body.append(gecici);
  gecici.select();
  const oldu = document.execCommand("copy");
  gecici.remove();
  odak?.focus?.();
  return oldu;
}
/** Seçenekler: [[değer, yazı, ana mı]]. Esc boş döndürür. */
function sor(baslik, aciklama, secenekler) {
  return new Promise((tamam) => {
    const k = oge("dialog", { "aria-labelledby": "soru-baslik" },
      oge("h2", { id: "soru-baslik" }, baslik), oge("p", {}, aciklama),
      oge("div", { class: "secenekler" }, ...secenekler.map(([deger, yazi, ana]) =>
        oge("button", { type: "button", class: "dugme " + (ana ? "ana" : "cerceve"), autofocus: !!ana, onclick: () => k.close(deger) }, yazi))));
    k.addEventListener("close", () => { k.remove(); tamam(k.returnValue); });
    document.body.append(k);
    k.showModal();
  });
}
const uzantiDil = (ad) => (/\.py$/i.test(ad) ? "py" : "p01");
// Tarayıcı sayfayı yenilemesin ya da bırakılan dosyaya gitmesin.
addEventListener("keydown", (e) => {
  if (e.key === "F5" || (e.ctrlKey && /^[rpgjuRPGJU]$/.test(e.key))) e.preventDefault();
});
for (const o of ["dragover", "drop"]) addEventListener(o, (e) => { if (e.dataTransfer?.types.includes("Files")) e.preventDefault(); });
