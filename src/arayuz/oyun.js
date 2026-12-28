"use strict";
// The console: sends the keys to the program once per tick and draws what it prints.
// It knows nothing about any game; all of the rules are in the .p01 program.

const WIDTH = 416, HEIGHT = 240, SCALE = 4, TICK = 1000 / 60;
const KEYS = {
  ArrowLeft: 1, KeyA: 1, ArrowRight: 2, KeyD: 2, ArrowUp: 4, KeyW: 4, Space: 4, Enter: 8, NumpadEnter: 8, KeyP: 16,
};
// 5x7 letters, one base-32 digit per row.
const FONT = {
  A: "ehhvhhh", B: "uhhuhhu", C: "ehggghe", D: "uhhhhhu", E: "vgguggv", F: "vgguggg", G: "ehgnhhf", H: "hhhvhhh",
  I: "e44444e", J: "72222ic", K: "hikokih", L: "ggggggv", M: "hrllhhh", N: "hhpljhh", O: "ehhhhhe", P: "uhhuggg",
  Q: "ehhhlid", R: "uhhukih", S: "fgge11u", T: "v444444", U: "hhhhhhe", V: "hhhhha4", W: "hhhllla", X: "hha4ahh",
  Y: "hhha444", Z: "v1248gv", 0: "ehjlphe", 1: "4c4444e", 2: "eh1248v", 3: "v2421he", 4: "26aiv22", 5: "vgu11he",
  6: "68guhhe", 7: "v124888", 8: "ehhehhe", 9: "ehhf12c", "&": "cik8lid", "-": "000v000", ":": "0cc0cc0",
  "!": "4444404", ".": "00000cc", "/": "01248g0", ",": "0000c48", "?": "eh12404", "'": "c480000", "+": "044v440",
  x: "00ha4ah", "(": "2488842", ")": "8422248",
};

const canvas = document.getElementById("screen");
const cover = document.getElementById("cover");
const view = canvas.getContext("2d", { alpha: false });
view.imageSmoothingEnabled = false;
view.scale(SCALE, SCALE);

const palette = [], sprites = new Map();
let pictures = new Map();
let held = 0, tapped = 0;
let waiting = true, active = true, over = false, owed = 0, last = 0;

// ---- drawing ----

function picture(id, flip) {
  const key = id + flip;
  if (pictures.has(key)) return pictures.get(key);
  const s = sprites.get(id);
  if (!s) return null;
  const c = new OffscreenCanvas(s.w, s.rows.length), p = c.getContext("2d");
  s.rows.forEach((row, y) => {
    for (let x = 0; x < row.length; x++) {
      if (row[x] === ".") continue;
      p.fillStyle = palette[parseInt(row[x], 16)] ?? "#f0f";
      p.fillRect(flip === "1" ? s.w - 1 - x : x, y, 1, 1);
    }
  });
  pictures.set(key, c);
  return c;
}

function write(text, x, y, size, color) {
  view.fillStyle = color;
  for (const letter of text) {
    const rows = FONT[letter] ?? FONT[letter.toUpperCase()] ?? "";
    for (let r = 0; r < rows.length; r++) {
      const bits = parseInt(rows[r], 32);
      for (let c = 0; c < 5; c++) if (bits & (16 >> c)) view.fillRect(x + c * size, y + r * size, size, size);
    }
    x += 6 * size;
  }
}

function frame(output) {
  const lines = output.split("\n");
  for (let i = 0; i < lines.length; i++) {
    const w = lines[i].split(" ");
    if (w[0] === "DRAW") {
      const p = picture(w[1], w[4]);
      if (p) view.drawImage(p, +w[2], +w[3]);
    } else if (w[0] === "RECT") {
      view.fillStyle = palette[w[5]] ?? "#f0f";
      view.fillRect(+w[1], +w[2], +w[3], +w[4]);
    } else if (w[0] === "TEXT") {
      write(w.slice(5).join(" "), +w[1], +w[2], +w[3], palette[w[4]] ?? "#f0f");
    } else if (w[0] === "CLEAR") {
      view.fillStyle = palette[w[1]] ?? "#000";
      view.fillRect(0, 0, WIDTH, HEIGHT);
    } else if (w[0] === "NOTE") {
      note(+w[1], +w[2], +w[3], +w[4]);
    } else if (w[0] === "COLOR") {
      if (palette[w[1]] !== w[2]) pictures = new Map();
      palette[w[1]] = w[2];
    } else if (w[0] === "SPRITE") {
      const height = Math.min(+w[3], 256);
      sprites.set(w[1], { w: Math.min(+w[2], 256), rows: lines.slice(i + 1, i + 1 + height) });
      pictures.delete(w[1] + "0");
      pictures.delete(w[1] + "1");
      i += height;
    }
  }
  waiting = false;
  if (owed >= TICK) tick();
}

function ended(reason) {
  over = true;
  show(reason ? "The program stopped.\n" + reason : "The program has ended.");
}

// ---- sound ----

let audio = null, master = null, hiss = null, muted = false;

function wake() {
  if (!audio) {
    audio = new AudioContext();
    master = audio.createGain();
    master.gain.value = muted ? 0 : 0.6;
    master.connect(audio.destination);
    hiss = audio.createBuffer(1, audio.sampleRate / 2, audio.sampleRate);
    const data = hiss.getChannelData(0);
    for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
  }
  if (audio.state === "suspended") audio.resume();
}

function note(frequency, ms, wave, volume) {
  if (!audio || muted || audio.state !== "running") return;
  const start = audio.currentTime + 0.005, end = start + Math.min(ms, 4000) / 1000;
  const gain = audio.createGain();
  gain.gain.setValueAtTime(Math.min(volume, 100) / 200, start);
  gain.gain.exponentialRampToValueAtTime(0.0005, end);
  gain.connect(master);
  let source;
  if (wave === 3) {
    source = audio.createBufferSource();
    source.buffer = hiss;
    source.loop = true;
  } else {
    source = audio.createOscillator();
    source.type = ["square", "triangle", "sawtooth"][wave] ?? "square";
    source.frequency.value = frequency;
  }
  source.connect(gain);
  source.onended = () => gain.disconnect();
  source.start(start);
  source.stop(end);
}

// ---- keys and time ----

function show(text) {
  cover.textContent = text;
  cover.hidden = !text;
}

function setActive(on) {
  held = tapped = owed = 0;
  active = on;
  if (over) return;
  show(on ? "" : "Click to continue");
  if (!on) audio?.suspend();
  else if (audio) wake();
}

addEventListener("keydown", (e) => {
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  const bit = KEYS[e.code];
  if (bit) {
    e.preventDefault();
    held |= bit;
    tapped |= bit;
    wake();
  } else if (e.repeat) {
    return;
  } else if (e.code === "KeyM") {
    muted = !muted;
    if (master) master.gain.value = muted ? 0 : 0.6;
  } else if (e.code === "F11") {
    e.preventDefault();
    window.ipc.postMessage("fullscreen");
  }
});
// Two keys can mean the same thing; letting go of one lets go of both, which is close enough for a game.
addEventListener("keyup", (e) => { held &= ~(KEYS[e.code] ?? 0); });
addEventListener("blur", () => setActive(false));
addEventListener("focus", () => setActive(true));
addEventListener("pointerdown", () => { if (!active) setActive(true); wake(); });

// One tick sends one line; the program answers with one picture. A tap shorter than a tick still counts.
function tick() {
  if (waiting || !active || over) return;
  owed -= TICK;
  waiting = true;
  window.ipc.postMessage(String(held | tapped));
  tapped = 0;
}

function loop(now) {
  // At most two ticks are owed, so a slow computer slows the game down instead of making it jump.
  owed = Math.min(owed + now - last, TICK * 2.5);
  last = now;
  if (owed >= TICK - 1) tick();
  requestAnimationFrame(loop);
}

requestAnimationFrame((now) => { last = now; loop(now); });
window.ipc.postMessage("ready");
