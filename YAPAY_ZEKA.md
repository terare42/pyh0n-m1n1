**Türkçe** | [English](AI_GUIDE.md)

# Yapay zekâ için Pyh0n m1n1 rehberi

Bu dosya, Pyh0n m1n1 dilini hiç görmemiş bir yapay zekâ modeline tanıtır. Dosyanın tamamını sohbete yapıştır ya da modele okut, sonra istediğin programı söyle. Rehber tek başına yeterlidir.

**Bilmen gereken ilk şey:** Bu dil tamamen deneyseldir. Eğitim verinde büyük olasılıkla yoktur. Bir kuraldan emin değilsen uydurma; bu dosyaya bak ya da kodu `pm1 run` ile dene.

## 1. Programın yapısı

`.p01` dosyasında iki bölge vardır:

- **`{ }` dışı: veri.** `0` ve `1` ile yazılmış satırlar. Her satır `/` ile biter.
- **`{ }` içi: komutlar.** Komutu, art arda gelen `x` sayısı belirler. Her komut `/` ile biter.

Bellek, numaralı satırlardan oluşur. Değişken adı yoktur, satır numarası vardır.

| Satır | Anlamı |
|---|---|
| 0 | Girdi. Her okunuşta yeni bir satır alır. Yazılamaz. |
| 1 | Çıktı. Yazılır, okunamaz. |
| 2 ve sonrası | Bellek. İlk veri satırı 2, ikincisi 3 olur. |

Boşluk ve satır sonu yalnız ayırır. Yorum yazmanın bir yolu yoktur; `#` ve `//` kullanma.

## 2. Veri bölgesi

Metin, her karakteri 8 bit olacak biçimde ISO-8859-9 (Latin-5, Türkçe) ile yazılır. Karakterlerin arasına okunurluk için `.` konur. "Merhaba":

```
01001101.01100101.01110010.01101000.01100001.01100010.01100001 /
```

- `3x101` tekrardır: `101101101`. Gruplar da tekrarlanır: `3x(3x101)`. `3x3x1` yazılmaz, parantez gerekir.
- `0x1 /` boş metin tutan bir satırdır.
- Parantezin içinde `/`, `{` ya da `}` olmaz.
- Okunan bir satırın bit sayısı 8'in katı olmalıdır.
- ISO-8859-9'da olmayan karakter (emoji gibi) yazılamaz.

## 3. Komut bölgesi

Parçalar `.` ya da boşlukla ayrılır: `komut.hedef.kaynak /`

| Yazım | Anlamı |
|---|---|
| `*23*`, `*-5*`, `*3.14*` | Sayı |
| `xx00110010xx` | 2. satır |
| `xx00110001x00110010xx` | 12. satır |
| `0` | Girdi (satır 0) |
| `1` | Çıktı (satır 1) |
| `[0]`, `[1]` | Gerçek 0 ve 1 değeri |
| `01000001` | Metin "A" (8'in katı bit) |

**Satır numarası nasıl yazılır:** Başa `xx`, sona `xx` koy. Arada numaranın her rakamı, ASCII karakteri olarak 8 bittir. Rakamlar `x` ile ayrılır. `0` = `00110000`, `1` = `00110001`, …, `9` = `00111001`.

## 4. Komutlar

`h` hedef satır, `a` ve `b` ise satır, sayı ya da metindir.

| x | Komut | Parçalar | İş |
|---|---|---|---|
| 3 | PRINT | a | Yazar, satır sonu ekler |
| 4 | INPUT | h | Girdiden bir satır okur (metin) |
| 5 | SET | h a | h = a |
| 6 | LOAD | h satır | Satırı kopyalar; kaynak satır olmalı |
| 7 | ADD | h a b | h = a + b |
| 8 | SUB | h a b | h = a - b |
| 9 | MUL | h a b | h = a * b |
| 10 | DIV | h a b | h = a / b, sonuç hep ondalık |
| 11 | MOD | h a b | h = a mod b, Python gibi |
| 12 | EQ | h a b | Eşitse 1, değilse 0 |
| 13 | LT | h a b | a < b |
| 14 | GT | h a b | a > b |
| 15 | IF | a | a doğruysa blok çalışır |
| 16 | ELSE | yok | |
| 17 | WHILE | a | a doğru oldukça döner |
| 18 | END | yok | IF, WHILE ve FUNC bloğunu kapatır |
| 19 | FUNC | kimlik | İşlev tanımlar; kimlik bir satır numarasıdır |
| 20 | CALL | kimlik | İşlevi çağırır; sonuç kimliğin satırına yazılır |
| 21 | RETURN | a (isteğe bağlı) | Yalnız FUNC içinde |
| 22 | CAT | h a b | Metinleri birleştirir |
| 23 | LEN | h a | Metnin uzunluğu |
| 24 | NOP | istediğin kadar | Bir şey yapmaz |
| 25 | INT | h a | Tamsayıya çevirir |
| 26 | IDIV | h a b | Aşağı yuvarlayarak böler |

## 5. Örnekler

Her örnek `pm1 run` ile çalıştırılıp çıktısı doğrulandı.

**Merhaba yazdırmak.** Çıktı: `Merhaba`

```pm1
01001101.01100101.01110010.01101000.01100001.01100010.01100001 /
{
  xxx.xx00110010xx /
}
```

**1'den 5'e kadar toplamak.** Satır 2 toplam, 3 sayaç, 4 koşul. Çıktı: `15`

```pm1
{
  xxxxx.xx00110010xx.*0* /
  xxxxx.xx00110011xx.*1* /
  xxxxxxxxxxxxx.xx00110100xx.xx00110011xx.*6* /
  xxxxxxxxxxxxxxxxx.xx00110100xx /
    xxxxxxx.xx00110010xx.xx00110010xx.xx00110011xx /
    xxxxxxx.xx00110011xx.xx00110011xx.*1* /
    xxxxxxxxxxxxx.xx00110100xx.xx00110011xx.*6* /
  xxxxxxxxxxxxxxxxxx /
  xxx.xx00110010xx /
}
```

**Tek mi çift mi.** Girdi `7` ise çıktı `Tek`, `8` ise `Çift`.

```pm1
11000111.01101001.01100110.01110100 /
01010100.01100101.01101011 /
{
  xxxx.xx00110100xx /
  xxxxxxxxxxxxxxxxxxxxxxxxx.xx00110100xx.xx00110100xx /
  xxxxxxxxxxx.xx00110101xx.xx00110100xx.*2* /
  xxxxxxxxxxxx.xx00110110xx.xx00110101xx.*0* /
  xxxxxxxxxxxxxxx.xx00110110xx /
    xxx.xx00110010xx /
  xxxxxxxxxxxxxxxx /
    xxx.xx00110011xx /
  xxxxxxxxxxxxxxxxxx /
}
```

**İşlev: kare almak.** İşlevin kimliği 10, girdisi satır 2. Çıktı: `49`

```pm1
{
  xxxxxxxxxxxxxxxxxxx.xx00110001x00110000xx /
    xxxxxxxxx.xx00110011xx.xx00110010xx.xx00110010xx /
    xxxxxxxxxxxxxxxxxxxxx.xx00110011xx /
  xxxxxxxxxxxxxxxxxx /
  xxxxx.xx00110010xx.*7* /
  xxxxxxxxxxxxxxxxxxxx.xx00110001x00110000xx /
  xxx.xx00110001x00110000xx /
}
```

## 6. En sık yapılan hatalar

1. **`x` sayısını yanlış saymak.** `xxxxxxx` (7) toplar, `xxxxxxxx` (8) çıkarır. Yazdıktan sonra her komutu yeniden say.
2. **Koşulu döngüde yenilememek.** WHILE koşul satırını okur, hesaplamaz. LT, GT ya da EQ komutunu END'den önce yinele.
3. **Sayıyı yıldızsız yazmak.** `5` değil `*5*`. Yalın `0` girdi, yalın `1` çıktıdır.
4. **Satır numarasını ikilik sayıya çevirmek.** 12. satır `1100` değildir; "1" ve "2" karakterlerinin 8 bitlik kodlarıdır.
5. **Veri satırının üstüne yazmak.** Üç veri satırın varsa 2, 3 ve 4 doludur; değişkenlere 5'ten başla.
6. **Yerel değişken sanmak.** Bütün satırlar geneldir, işlevler aynı belleği paylaşır.
7. **FUNC'ı blok içinde tanımlamak.** İşlevler yalnız en dış düzeyde tanımlanır.
8. **"0" metnini yanlış sanmak.** Sayı olan 0 yanlıştır, metin olan "0" doğrudur. INPUT metin verir; gerekirse INT kullan.
9. **Karşılaştırmada "değil", "≤" aramak.** Yoktur. `a <= b` için önce `GT h a b`, sonra `EQ h h *0*` yaz.

## 7. Önerilen çalışma yolu

Bitleri elle yazmak hataya açıktır. Python bilen bir model için en güvenli yol şudur:

1. Programı basit Python ile yaz (sayı, metin, `if`, `while`, `for … in range`, `def`, `print`, `input`).
2. `pm1 py2pm1 program.py -o program.p01` ile çevir.
3. `pm1 run program.p01` ile çalıştır.
4. Tersini görmek için `pm1 pm12py program.p01` kullan.

Liste, sözlük, sınıf, `import` ve özyineleme çevrilmez. Tam liste [README.md](README.md) dosyasındadır.

Elle yazman gerekiyorsa bitleri şu iki işlevle üret:

```python
def metin(yazi):
    return ".".join(f"{b:08b}" for b in yazi.encode("iso-8859-9"))

def satir(n):
    return "xx" + "x".join(f"{ord(c):08b}" for c in str(n)) + "xx"
```

## 8. Kullanıcıya kod verirken

- Kodun yanına hangi satırın ne tuttuğunu düz metinle yaz; dilde yorum yoktur.
- Çalıştırmadıysan "çalıştırmadım" de. Çıktıyı uydurma.
