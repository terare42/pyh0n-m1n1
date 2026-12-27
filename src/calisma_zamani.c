/* Pyh0n m1n1 çalışma zamanı. Kurallar deger.trs ile aynıdır. */
#include <math.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <windows.h>
#include <fcntl.h>
#include <io.h>
#else
#include <unistd.h>
#endif

#define EN_COK_CAGRI 5000

typedef struct { size_t sayac, boy; unsigned char b[1]; } Yazi;
enum { YOK, TAM, ONDALIK, YAZI };
typedef struct { int tur; union { int64_t t; double o; Yazi *y; } u; } Deger;

static long satir_no;
static int derinlik;
static unsigned char cikti[65536];
static size_t cikti_boy;
static int cikti_ekran, girdi_ekran;
#ifdef _WIN32
static UINT eski_sayfa;
#endif

static void bosalt(void) {
    if (cikti_boy) fwrite(cikti, 1, cikti_boy, stdout);
    cikti_boy = 0;
    fflush(stdout);
}

static void kapat(void) {
    bosalt();
#ifdef _WIN32
    if (eski_sayfa) SetConsoleOutputCP(eski_sayfa);
#endif
}

static void hata(const char *bicim, ...) {
    va_list a;
    bosalt();
    fprintf(stderr, "hata: sat\304\261r %ld: ", satir_no);
    va_start(a, bicim);
    vfprintf(stderr, bicim, a);
    va_end(a);
    fputc('\n', stderr);
    exit(1);
}
#define TASMA "tamsay\304\261 64 bite s\304\261\304\237m\304\261yor"
#define SIFIR "s\304\261f\304\261ra b\303\266lme"

static void baslat(void) {
#ifdef _WIN32
    _setmode(0, _O_BINARY);
    _setmode(1, _O_BINARY);
    cikti_ekran = _isatty(1);
    girdi_ekran = _isatty(0);
    if (cikti_ekran || _isatty(2)) {
        eski_sayfa = GetConsoleOutputCP();
        SetConsoleOutputCP(65001);
    }
#else
    cikti_ekran = isatty(1);
#endif
    atexit(kapat);
}

/* ---- karakterler ---- */

static unsigned coz(unsigned char b) {
    switch (b) {
    case 0xD0: return 0x11E;
    case 0xDD: return 0x130;
    case 0xDE: return 0x15E;
    case 0xF0: return 0x11F;
    case 0xFD: return 0x131;
    case 0xFE: return 0x15F;
    default: return b;
    }
}

static int kodla(unsigned k) {
    switch (k) {
    case 0x11E: return 0xD0;
    case 0x130: return 0xDD;
    case 0x15E: return 0xDE;
    case 0x11F: return 0xF0;
    case 0x131: return 0xFD;
    case 0x15F: return 0xFE;
    case 0xD0: case 0xDD: case 0xDE: case 0xF0: case 0xFD: case 0xFE: return -1;
    default: return k < 256 ? (int)k : -1;
    }
}

static int utf8_yaz(unsigned k, unsigned char *c) {
    if (k < 0x80) { c[0] = (unsigned char)k; return 1; }
    if (k < 0x800) {
        c[0] = (unsigned char)(0xC0 | k >> 6);
        c[1] = (unsigned char)(0x80 | (k & 63));
        return 2;
    }
    if (k < 0x10000) {
        c[0] = (unsigned char)(0xE0 | k >> 12);
        c[1] = (unsigned char)(0x80 | (k >> 6 & 63));
        c[2] = (unsigned char)(0x80 | (k & 63));
        return 3;
    }
    c[0] = (unsigned char)(0xF0 | k >> 18);
    c[1] = (unsigned char)(0x80 | (k >> 12 & 63));
    c[2] = (unsigned char)(0x80 | (k >> 6 & 63));
    c[3] = (unsigned char)(0x80 | (k & 63));
    return 4;
}

/* Bir kod noktası okur; bozuk UTF-8'de 0 döndürür. */
static int utf8_oku(const unsigned char *b, size_t n, unsigned *k) {
    static const unsigned en_az[5] = {0, 0, 0x80, 0x800, 0x10000};
    int boy, i;
    if (b[0] < 0x80) { *k = b[0]; return 1; }
    if (b[0] >= 0xC2 && b[0] < 0xE0) { boy = 2; *k = b[0] & 31u; }
    else if (b[0] >= 0xE0 && b[0] < 0xF0) { boy = 3; *k = b[0] & 15u; }
    else if (b[0] >= 0xF0 && b[0] < 0xF5) { boy = 4; *k = b[0] & 7u; }
    else return 0;
    if ((size_t)boy > n) return 0;
    for (i = 1; i < boy; i++) {
        if ((b[i] & 0xC0) != 0x80) return 0;
        *k = *k << 6 | (b[i] & 63u);
    }
    if (*k < en_az[boy] || *k > 0x10FFFF || (*k >= 0xD800 && *k < 0xE000)) return 0;
    return boy;
}

static void harf_yaz(unsigned char b) {
    if (cikti_boy + 4 > sizeof cikti) bosalt();
    cikti_boy += (size_t)utf8_yaz(coz(b), cikti + cikti_boy);
}

/* ---- değerler ---- */

static void *ayir(void *p, size_t n) {
    p = realloc(p, n);
    if (!p) hata("bellek yetmedi");
    return p;
}

static Yazi *yazi_ac(size_t boy) {
    Yazi *y = (Yazi *)ayir(NULL, sizeof(Yazi) + boy);
    y->sayac = 1;
    y->boy = boy;
    return y;
}

static Deger tam(int64_t n) { Deger d; d.tur = TAM; d.u.t = n; return d; }
static Deger ondalik(double n) { Deger d; d.tur = ONDALIK; d.u.o = n; return d; }
static Deger yazidan(Yazi *y) { Deger d; d.tur = YAZI; d.u.y = y; return d; }
static Deger metin(const unsigned char *b, size_t n) {
    Yazi *y = yazi_ac(n);
    memcpy(y->b, b, n);
    return yazidan(y);
}

static Deger al(Deger d) { if (d.tur == YAZI) d.u.y->sayac++; return d; }
static void birak(Deger d) { if (d.tur == YAZI && --d.u.y->sayac == 0) free(d.u.y); }
static Deger oku_slot(const Deger *s, const char *no) {
    if (s->tur == YOK) hata("sat\304\261r %s hen\303\274z tan\304\261mlanmad\304\261", no);
    return al(*s);
}
static void ata(Deger *s, Deger d) { Deger eski = *s; *s = d; birak(eski); }

/* Ikinin kuvvetlerinde en yakin aday geri okunamazken bir buyugu okunabilir. */
static int son_basamagi_artir(char *ham) {
    int i = (int)(strchr(ham, 'e') - ham) - 1;
    for (; i >= 0; i--) {
        if (ham[i] == '.') continue;
        if (ham[i] < '0' || ham[i] > '9') return 0;
        if (ham[i] < '9') { ham[i]++; return 1; }
        ham[i] = '0';
    }
    return 0;
}

static int ondalik_yaz(double n, char *c) {
    char ham[40], rakam[24];
    int p, us, eksi, adet, i, k = 0;
    if (n != n) return sprintf(c, "nan");
    if (n - n != 0) return sprintf(c, n > 0 ? "inf" : "-inf");
    if (n == 0) return sprintf(c, signbit(n) ? "-0.0" : "0.0");
    for (p = 0; p < 17; p++) {
        sprintf(ham, "%.*e", p, n);
        if (strtod(ham, NULL) == n || (son_basamagi_artir(ham) && strtod(ham, NULL) == n)) break;
    }
    eksi = ham[0] == '-';
    for (i = eksi, adet = 0; ham[i] != 'e'; i++)
        if (ham[i] != '.') rakam[adet++] = ham[i];
    us = atoi(ham + i + 1);
    if (eksi) c[k++] = '-';
    if (us < -4 || us >= 16) {
        c[k++] = rakam[0];
        if (adet > 1) {
            c[k++] = '.';
            for (i = 1; i < adet; i++) c[k++] = rakam[i];
        }
        return k + sprintf(c + k, "e%c%02d", us < 0 ? '-' : '+', abs(us));
    }
    if (us < 0) {
        c[k++] = '0';
        c[k++] = '.';
        for (i = -1; i > us; i--) c[k++] = '0';
        for (i = 0; i < adet; i++) c[k++] = rakam[i];
    } else {
        for (i = 0; i <= us || i < adet; i++) {
            if (i == us + 1) c[k++] = '.';
            c[k++] = i < adet ? rakam[i] : '0';
        }
        if (adet <= us + 1) { c[k++] = '.'; c[k++] = '0'; }
    }
    c[k] = 0;
    return k;
}

static Deger yaziya(Deger d) {
    char c[64];
    int n;
    if (d.tur == YAZI) return d;
    n = d.tur == TAM ? sprintf(c, "%lld", (long long)d.u.t) : ondalik_yaz(d.u.o, c);
    return metin((const unsigned char *)c, (size_t)n);
}

static void yaz(Deger d, int son) {
    size_t i;
    d = yaziya(d);
    for (i = 0; i < d.u.y->boy; i++) harf_yaz(d.u.y->b[i]);
    if (son) harf_yaz('\n');
    if (cikti_ekran) bosalt();
    birak(d);
}

static int dogru_mu(Deger d) {
    int s = d.tur == TAM ? d.u.t != 0 : d.tur == ONDALIK ? d.u.o != 0 : d.u.y->boy != 0;
    birak(d);
    return s;
}

#ifdef _WIN32
/* Ekrandan UTF-16 okur, UTF-8 olarak ekler. */
static unsigned char *ekrandan(size_t *boy) {
    unsigned char *b = NULL;
    size_t sig = 0, n = 0;
    wchar_t w;
    DWORD okunan;
    HANDLE h = GetStdHandle(STD_INPUT_HANDLE);
    for (;;) {
        unsigned k;
        if (!ReadConsoleW(h, &w, 1, &okunan, NULL) || !okunan) break;
        k = w;
        if (k == 26 && n == 0) {
            while (k != '\n' && ReadConsoleW(h, &w, 1, &okunan, NULL) && okunan) k = w;
            break;
        }
        if (k >= 0xD800 && k < 0xDC00 && ReadConsoleW(h, &w, 1, &okunan, NULL) && okunan)
            k = 0x10000 + ((k - 0xD800) << 10) + ((unsigned)w - 0xDC00);
        if (n + 4 > sig) b = (unsigned char *)ayir(b, sig = sig * 2 + 256);
        n += (size_t)utf8_yaz(k, b + n);
        if (k == '\n') break;
    }
    *boy = n;
    return b;
}
#endif

static Deger satir_oku(void) {
    unsigned char *b = NULL;
    size_t n = 0, i, sig = 0, m = 0;
    int c, gecerli = 1;
    unsigned k = 0, yok = 0;
    Yazi *y;
    bosalt();
#ifdef _WIN32
    if (girdi_ekran) b = ekrandan(&n);
    else
#endif
    while ((c = getchar()) != EOF) {
        if (n == sig) b = (unsigned char *)ayir(b, sig = sig * 2 + 256);
        b[n++] = (unsigned char)c;
        if (c == '\n') break;
    }
    if (n == 0) hata("girdi bitti");
    if (b[n - 1] == '\n') {
        n--;
        if (n && b[n - 1] == '\r') n--;
    }
    y = yazi_ac(n);
    for (i = 0; i < n;) {
        int adim = utf8_oku(b + i, n - i, &k);
        int kod;
        if (!adim) { gecerli = 0; break; }
        kod = kodla(k);
        if (kod < 0) { if (!yok) yok = k; }
        else y->b[m++] = (unsigned char)kod;
        i += (size_t)adim;
    }
    if (!gecerli) { memcpy(y->b, b, n); m = n; }
    else if (yok) {
        unsigned char u[5];
        u[utf8_yaz(yok, u)] = 0;
        hata("girdideki `%s` ISO-8859-9 tablosunda yok", (char *)u);
    }
    y->boy = m;
    free(b);
    return yazidan(y);
}

/* ---- sayılar ---- */

static void metin_hatasi(const char *ileti, Yazi *y) {
    char *c = (char *)ayir(NULL, y->boy * 2 + 1);
    size_t i, n = 0;
    for (i = 0; i < y->boy; i++) n += (size_t)utf8_yaz(coz(y->b[i]), (unsigned char *)c + n);
    c[n] = 0;
    hata("%s: '%s'", ileti, c);
}

/* 1: sayı, 0: sayı değil, -1: 64 bite sığmıyor */
static int sayi_oku(const Yazi *y, Deger *d) {
    size_t i = 0, n = y->boy, bas, adet = 0, once;
    int tam_mi = 1;
    char *c;
#define BOSLUK(b) ((b) == ' ' || ((b) >= 9 && (b) <= 13))
#define RAKAMLAR while (i < n && y->b[i] >= '0' && y->b[i] <= '9') i++
    while (n && BOSLUK(y->b[n - 1])) n--;
    while (i < n && BOSLUK(y->b[i])) i++;
    if (i == n) return 0;
    bas = i;
    if (y->b[i] == '+' || y->b[i] == '-') i++;
    once = i; RAKAMLAR; adet = i - once;
    if (i < n && y->b[i] == '.') {
        tam_mi = 0;
        i++;
        once = i; RAKAMLAR; adet += i - once;
    }
    if (!adet) return 0;
    if (i < n && (y->b[i] == 'e' || y->b[i] == 'E')) {
        tam_mi = 0;
        i++;
        if (i < n && (y->b[i] == '+' || y->b[i] == '-')) i++;
        once = i; RAKAMLAR;
        if (i == once) return 0;
    }
    if (i != n) return 0;
    if (tam_mi) {
        int eksi = y->b[bas] == '-';
        uint64_t v = 0, sinir = (uint64_t)INT64_MAX + (uint64_t)eksi;
        for (i = bas + (y->b[bas] == '-' || y->b[bas] == '+'); i < n; i++) {
            unsigned r = y->b[i] - '0';
            if (v > (sinir - r) / 10) return -1;
            v = v * 10 + r;
        }
        *d = tam(eksi ? (v ? -(int64_t)(v - 1) - 1 : 0) : (int64_t)v);
        return 1;
    }
    c = (char *)ayir(NULL, n - bas + 1);
    memcpy(c, y->b + bas, n - bas);
    c[n - bas] = 0;
    *d = ondalik(strtod(c, NULL));
    free(c);
    return 1;
}

static Deger sayiya(Deger d) {
    Deger s;
    int r;
    if (d.tur != YAZI) return d;
    r = sayi_oku(d.u.y, &s);
    if (r < 0) hata(TASMA);
    if (!r) metin_hatasi("metin say\304\261ya \303\247evrilemiyor", d.u.y);
    birak(d);
    return s;
}

/* İkisini de sayı yapar; biri ondalıksa ikisi de ondalık olur. Tamsa 1 döndürür. */
static int esle(Deger *a, Deger *b) {
    *a = sayiya(*a);
    *b = sayiya(*b);
    if (a->tur == TAM && b->tur == TAM) return 1;
    if (a->tur == TAM) *a = ondalik((double)a->u.t);
    if (b->tur == TAM) *b = ondalik((double)b->u.t);
    return 0;
}

static Deger arti(Deger a, Deger b) {
    if (!esle(&a, &b)) return ondalik(a.u.o + b.u.o);
    if (b.u.t > 0 ? a.u.t > INT64_MAX - b.u.t : a.u.t < INT64_MIN - b.u.t) hata(TASMA);
    return tam(a.u.t + b.u.t);
}

static Deger eksi(Deger a, Deger b) {
    if (!esle(&a, &b)) return ondalik(a.u.o - b.u.o);
    if (b.u.t < 0 ? a.u.t > INT64_MAX + b.u.t : a.u.t < INT64_MIN + b.u.t) hata(TASMA);
    return tam(a.u.t - b.u.t);
}

static Deger carpi(Deger a, Deger b) {
    int64_t x, y;
    if (!esle(&a, &b)) return ondalik(a.u.o * b.u.o);
    x = a.u.t;
    y = b.u.t;
    if (x && y && (x > 0 ? (y > 0 ? x > INT64_MAX / y : y < INT64_MIN / x)
                         : (y > 0 ? x < INT64_MIN / y : y < INT64_MAX / x)))
        hata(TASMA);
    return tam(x * y);
}

static Deger bolu(Deger a, Deger b) {
    if (esle(&a, &b)) {
        a = ondalik((double)a.u.t);
        b = ondalik((double)b.u.t);
    }
    if (b.u.o == 0) hata(SIFIR);
    return ondalik(a.u.o / b.u.o);
}

static Deger tam_bol(Deger a, Deger b, int bolum_mu) {
    double kalan, bolum, asagi;
    if (esle(&a, &b)) {
        int64_t k, ekle;
        if (b.u.t == 0) hata(SIFIR);
        if (b.u.t == -1) {
            if (!bolum_mu) return tam(0);
            if (a.u.t == INT64_MIN) hata(TASMA);
            return tam(-a.u.t);
        }
        k = a.u.t % b.u.t;
        ekle = k != 0 && (k < 0) != (b.u.t < 0);
        return tam(bolum_mu ? a.u.t / b.u.t - ekle : k + (ekle ? b.u.t : 0));
    }
    if (b.u.o == 0) hata(SIFIR);
    kalan = fmod(a.u.o, b.u.o);
    bolum = (a.u.o - kalan) / b.u.o;
    if (kalan != 0) {
        if ((b.u.o < 0) != (kalan < 0)) { kalan += b.u.o; bolum -= 1; }
    } else kalan = copysign(0.0, b.u.o);
    if (!bolum_mu) return ondalik(kalan);
    if (bolum != 0) {
        asagi = floor(bolum);
        return ondalik(bolum - asagi > 0.5 ? asagi + 1 : asagi);
    }
    return ondalik(copysign(0.0, a.u.o / b.u.o));
}
static Deger kalan(Deger a, Deger b) { return tam_bol(a, b, 0); }
static Deger tam_bolu(Deger a, Deger b) { return tam_bol(a, b, 1); }

/* -1, 0, 1; NaN varsa 2 */
static int sirala(Deger a, Deger b) {
    if (a.tur == YAZI && b.tur == YAZI) {
        size_t i, x = a.u.y->boy, y = b.u.y->boy;
        int s = x < y ? -1 : x > y;
        for (i = 0; i < x && i < y; i++) {
            unsigned p = coz(a.u.y->b[i]), q = coz(b.u.y->b[i]);
            if (p != q) { s = p < q ? -1 : 1; break; }
        }
        birak(a);
        birak(b);
        return s;
    }
    if (esle(&a, &b)) return a.u.t < b.u.t ? -1 : a.u.t > b.u.t;
    return a.u.o < b.u.o ? -1 : a.u.o > b.u.o ? 1 : a.u.o == b.u.o ? 0 : 2;
}

static Deger es(Deger a, Deger b) {
    Deger s;
    /* Sayıya benzemeyen metin hiçbir sayıya eşit değildir. */
    if ((a.tur == YAZI) != (b.tur == YAZI) && sayi_oku(a.tur == YAZI ? a.u.y : b.u.y, &s) != 1) {
        birak(a);
        birak(b);
        return tam(0);
    }
    return tam(sirala(a, b) == 0);
}
static Deger kucuk(Deger a, Deger b) { return tam(sirala(a, b) == -1); }
static Deger buyuk(Deger a, Deger b) { return tam(sirala(a, b) == 1); }

static Deger yapistir(Deger a, Deger b) {
    Yazi *y;
    a = yaziya(a);
    b = yaziya(b);
    y = yazi_ac(a.u.y->boy + b.u.y->boy);
    memcpy(y->b, a.u.y->b, a.u.y->boy);
    memcpy(y->b + a.u.y->boy, b.u.y->b, b.u.y->boy);
    birak(a);
    birak(b);
    return yazidan(y);
}

static Deger boy(Deger d) {
    int64_t n;
    d = yaziya(d);
    n = (int64_t)d.u.y->boy;
    birak(d);
    return tam(n);
}

static Deger tamsayi(Deger d) {
    Deger s;
    if (d.tur == YAZI && sayi_oku(d.u.y, &s) == 1 && s.tur == ONDALIK)
        metin_hatasi("metin tamsay\304\261 de\304\237il", d.u.y);
    d = sayiya(d);
    if (d.tur == TAM) return d;
    if (!(d.u.o >= -9223372036854775808.0 && d.u.o < 9223372036854775808.0)) hata(TASMA);
    return tam((int64_t)d.u.o);
}

static void cagri_gir(void) {
    if (derinlik >= EN_COK_CAGRI) hata("\303\247ok derin \303\247a\304\237r\304\261 (en \303\247ok %d)", EN_COK_CAGRI);
    derinlik++;
}

/* ---- program ---- */
