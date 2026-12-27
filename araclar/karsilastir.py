"""Aynı programın beş yoldan aynı çıktıyı verdiğini denetler.
Kullanım: python karsilastir.py <pm1 yolu> <py ya da p01 dosyaları...>"""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
pm1, dosyalar = os.path.abspath(sys.argv[1]), sys.argv[2:]
ortam = dict(os.environ, PYTHONUTF8="1")
derle = "--derlemesiz" not in dosyalar
dosyalar = [d for d in dosyalar if d != "--derlemesiz"]
def kos(*k, girdi=b""):
    s = subprocess.run(k, input=girdi, capture_output=True, env=ortam, timeout=120)
    return s.returncode, s.stdout.replace(b"\r\n", b"\n"), s.stderr.decode("utf-8", "replace")

def denetle(d):
    """(geçti mi, ileti) döndürür."""
    gf = os.path.splitext(d)[0] + ".txt"
    g = open(gf, "rb").read() if os.path.exists(gf) else b""
    with tempfile.TemporaryDirectory() as k:
        p = lambda a: os.path.join(k, a)
        sonuc = {}
        def cevir(*a):
            r = kos(pm1, *a)
            if r[0]:
                raise RuntimeError(f"{a[0]}: {r[2].strip()[:400]}")
        try:
            if d.endswith(".py"):
                sonuc["python"] = kos(sys.executable, d, girdi=g)
                cevir("py2pm1", d, "-o", p("a.p01"))
            else:
                open(p("a.p01"), "wb").write(open(d, "rb").read())
            sonuc["run"] = kos(pm1, "run", p("a.p01"), girdi=g)
            if derle:
                cevir("build", p("a.p01"), "-o", p("a.exe"))
                sonuc["build"] = kos(p("a.exe"), girdi=g)
            cevir("pm12py", p("a.p01"), "-o", p("b.py"))
            sonuc["pm12py"] = kos(sys.executable, p("b.py"), girdi=g)
            r = kos(pm1, "py2pm1", p("b.py"), "-o", p("c.p01"))
            if r[0] == 0:
                sonuc["yeniden"] = kos(pm1, "run", p("c.p01"), girdi=g)
            elif "zyineleme" not in r[2] and "modüller" not in r[2]:  # özyinelemeli program geri çevrilemez
                raise RuntimeError("yeniden py2pm1: " + r[2].strip()[:400])
        except (RuntimeError, subprocess.TimeoutExpired) as h:
            return False, f"KALDI {d} {h}"
    ilk_ad, ilk = next(iter(sonuc.items()))
    fark = [a for a, s in sonuc.items() if (s[1], s[0] != 0) != (ilk[1], ilk[0] != 0)]
    if not fark:
        return True, f"GEÇTİ {d} ({', '.join(sonuc)}; çıkış {ilk[0]})"
    ileti = [f"KALDI {d} farklı: {fark}"]
    for a in fark:
        s = sonuc[a]
        for n, (x, y) in enumerate(zip(ilk[1].split(b"\n"), s[1].split(b"\n")), 1):
            if x != y:
                x, y = (v[:300].decode("utf-8", "replace") for v in (x, y))
                ileti.append(f"  satır {n}\n   {ilk_ad}: {x}\n   {a}: {y}")
                break
        ileti.append(f"   {a} çıkış {s[0]} {s[2].strip()[-300:]}")
    return False, "\n".join(ileti)


with ThreadPoolExecutor(min(6, os.cpu_count() or 1)) as havuz:
    sonuclar = list(havuz.map(denetle, dosyalar))
for _, ileti in sonuclar:
    print(ileti)
sys.exit(0 if all(gecti for gecti, _ in sonuclar) else 1)
