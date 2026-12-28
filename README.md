**Türkçe** | [English](README.en.md)

# Pyh0n m1n1

İkili sayılar ve `x` dizileriyle yazılan bir programlama dili. Derleyicisi, stüdyosu ve iki yönlü Python çeviricisi Türkçe Rust olan [TRust](https://github.com/terare42/TRust) ile yazıldı.

> **Bu proje tamamen deneyseldir.** Merak ve öğrenme için yapıldı. Gerçek işlerde, önemli verilerle ya da güvenlik gerektiren yerlerde kullanma. Dil, komutlar ve dosya biçimi haber verilmeden değişebilir; hatalar çıkabilir, destek sözü yoktur. Yalnız Windows 11'de denendi.

**İndir:** Hazır programlar [Releases](https://github.com/terare42/pyh0n-m1n1/releases) sayfasındadır. Programlar imzasızdır, bu yüzden Windows ilk açılışta uyarı gösterebilir.

**Yapay zekâya öğret:** [YAPAY_ZEKA.md](YAPAY_ZEKA.md) dili bir yapay zekâ modeline sıfırdan anlatır. Dosyayı sohbete yapıştır, sonra istediğin programı söyle.

## Programlar

**`pm1.exe` (Stüdyo):** Çift tıklayınca kod yazma penceresi açılır: dosya gezgini, sekmeler, renklendirme, hata listesi, canlı çeviri, çalıştırma ve EXE derleme. Bir `.p01` ya da `.py` dosyasını üstüne sürükleyip bırakabilirsin.

| Tuş | İş |
|---|---|
| F5, Shift+F5 | Çalıştır, durdur |
| F7 | Denetle |
| Ctrl+B | EXE derle |
| Ctrl+S, Ctrl+O, Ctrl+N | Kaydet, aç, yeni dosya |
| F1 | Komut listesi |

**`pm1-cevirici.exe` (Çevirici):** Python'u Pyh0n m1n1'e, Pyh0n m1n1'i Python'a çevirir. Sol tarafa yazarken sonuç sağda belirir.

**`bit-and-the-bugs.exe` (Oyun):** "Bit & the Bugs", üç bölümlü İngilizce bir platform oyunu. Kuralları, bölümleri ve resimleri bir Pyh0n m1n1 programı olarak çalışır. Kaynağı ve kendi oyununu yapma anlatımı (İngilizce) [game/](game/README.md) klasöründedir.

![Bit & the Bugs](game/screenshot.png)

Üçü de Windows 64 bit içindir ve kurulum istemez. Pencereler, Windows 11'de hazır gelen Microsoft Edge WebView2'yi kullanır. EXE derlemek ayrıca bir C derleyicisi ister.

## Komut satırı

```
pm1 studyo ornekler/merhaba.p01                    stüdyoda açar
pm1 run    ornekler/merhaba.p01                    doğrudan çalıştırır
pm1 build  ornekler/merhaba.p01 -o merhaba.exe     bağımsız program üretir
pm1 build  ornekler/merhaba.p01 --c -o merhaba.c   yalnız C kodunu yazar
pm1 py2pm1 ornekler/asal.py -o asal.p01            Python'dan çevirir
pm1 pm12py ornekler/fizzbuzz.p01 -o fizzbuzz.py    Python 3'e çevirir
pm1 play   game/bit_and_the_bugs.p01             oyun penceresinde çalıştırır (Windows)
```

`build` sırayla `gcc`, `clang`, `cc` ve Windows'ta Visual Studio C++ araçlarını arar.
`PM1_CC` ortam değişkeni belirli bir derleyiciyi seçer.

Programları TRust kaynağından derlemek (TRust ve Rust kurulu olmalı): `trust inşa --yayın`. Sınamalar: `trust sına`. Çıkan programlar: `hedef/cargo/release/` içindeki `pm1.exe`, `pm1-cevirici.exe` ve `bit-and-the-bugs.exe`. Linux ve macOS denenmedi; orada pencereler yoktur, yalnız komut satırı vardır.
Windows'ta klasör yolu çok uzunsa bağlayıcı `1104` hatası verir; projeyi `C:\pm1` gibi kısa bir yola koy.

Aynı programın Python, `run`, `build` ve çeviri yollarında aynı çıktıyı verdiğini denetlemek:

```
python araclar/karsilastir.py pm1.exe ornekler/asal.py ornekler/merhaba.p01
```

## Bir bakışta dil

```
01001101.01100101.01110010.01101000.01100001.01100010.01100001 /
{ xxx.xx00110010xx / }
```

İlk satır 2 numaralı veri satırıdır ("Merhaba"); `xxx` PRINT, `xx00110010xx` ise 2. satır demektir.
`{}` dışında `x` tekrar işlecidir (`3x101`), içinde komuttur.

| x | Komut | x | Komut | x | Komut |
|---|---|---|---|---|---|
| 3 | PRINT | 11 | MOD | 19 | FUNC |
| 4 | INPUT | 12 | EQ | 20 | CALL |
| 5 | SET | 13 | LT | 21 | RETURN |
| 6 | LOAD | 14 | GT | 22 | CAT |
| 7 | ADD | 15 | IF | 23 | LEN |
| 8 | SUB | 16 | ELSE | 24 | NOP |
| 9 | MUL | 17 | WHILE | 25 | INT (uzantı) |
| 10 | DIV | 18 | END | 26 | IDIV (uzantı) |

`INT hedef kaynak` tamsayıya çevirir, `IDIV hedef a b` aşağı yuvarlayarak böler. Şartnamede yoktular;
Python'un `int()` ve `//` işlemleri için eklendiler. Tablo yalnız `src/opkod.trs` içindedir.

## Şartnamenin açık bıraktığı yerlerde seçilen davranış

- Değer 64 bit tamsayı, ondalık ya da metindir. Tamsayı taşması hatadır, sessizce dönmez.
- `DIV` hep ondalık verir. `MOD` ve `IDIV` Python gibi aşağı yuvarlar.
- Aritmetikte sayıya benzeyen metin sayıya çevrilir, benzemeyen hata verir.
- Koşulda `0`, `0.0` ve boş metin yanlıştır. Metin olan "0" doğrudur.
- `PRINT` satır sonu ekler. Hedefi satır 1 olan `SET` gibi komutlar satır sonu eklemeden yazar.
- Kaynak olarak kullanılan satır 0, her okunuşta girdiden yeni bir satır alır.
- `CALL f` sonucu `f` kimliğinin satırına yazılır. Bütün satırlar geneldir, işlevlerin yerel belleği yoktur.
  Özyineleme çalışır, en çok 5000 derinliğe iner.
- `0x1 /` boş metin tutan bir veri satırıdır.
- 8'in katı olmayan veri satırı programda okunuyorsa hata, okunmuyorsa uyarıdır.
- `}` kapandıktan sonra gelen `/` yeni, boş bir veri satırı açar.
- Bloklar en çok 90 kat iç içe girer; bir programın açılmış verisi en çok 16 Mi bittir.

## py2pm1'in kabul ettiği Python

Sayı, metin ve mantıksal değerler; atama, takas, `+=` türü atamalar; `if/elif/else`, `while`,
`for ... in range(...)`, `break`, `continue`, `pass`; `def`, `return`, `global`, adlı argüman; f-string;
`and/or/not`, kıyas zinciri, koşullu ifade; `print(sep, end)`, `input`, `int`, `float`, `str`, `len`,
`bool`, `abs`, `min`, `max`.

Kabul edilmeyenler satır numaralı hata verir: liste, demet, sözlük, sınıf, `import`, `try`, `lambda`,
yöntem çağrısı (`s.upper()`), bit işleçleri, varsayılan parametre, `{x:.2f}` biçimi ve özyineleme.
Özyinelemeli bir `.p01` Python'a çevrilir ama geri çevrilemez.

Python'dan bilinen farklar:

- 64 biti aşan tamsayılar hata verir.
- Kod en çok 89 blok derine iner; her `elif` ve `continue` da bir blok sayılır.
- `int = 3` gibi örtülen yerleşik bir ad artık çağrılamaz; çeviri hata verir. İşlevler değer olarak kullanılamaz.
- `float("-0")` sonucu `0.0` olur. `float()` `"nan"`, `"inf"` ve 64 biti aşan tamsayı metnini kabul etmez.
- `range` sınırları 64 bitin ucuna dayanırsa taşma hatası çıkabilir.
- Atanmadan okunan yerel değişken, işlevin önceki çağrısından kalan değeri verebilir.
- 2^53'ten büyük tamsayılarla ondalık bölme ve kıyas son basamakta farklı çıkabilir.
- Tabloda (ISO-8859-9) olmayan karakter, örneğin emoji, hata verir.

## pm12py'nin sınırları

- Üretilen Python 64 bit taşmayı denetlemez: `pm1 run` taşma hatası verirken Python büyük sayıyı yazar.
- Python en çok 20 iç içe döngüye izin verir; daha derini çevrilmez, hata verir.
- UTF-8 olmayan ya da tabloda bulunmayan karakterli girdi ve çok derin özyineleme Python'da farklı sonuç verebilir.

## Kaynak

| Dosya | İş |
|---|---|
| `opkod.trs`, `harf_tablosu.trs` | Komut ve karakter tabloları |
| `cozumle.trs`, `program.trs` | `.p01` okuyucu ve program ağacı |
| `yorumla.trs`, `deger.trs` | `run` |
| `c_uret.trs`, `calisma_zamani.c`, `insa.trs` | `build` |
| `py_simge.trs`, `py_agac.trs`, `py2pm1.trs`, `p01_yazici.trs` | Python → Pyh0n m1n1 |
| `pm12py.trs` | Pyh0n m1n1 → Python |
| `pencere.trs`, `istek.trs`, `arayuz/` | Stüdyo ve çevirici pencereleri |
| `oyun.trs`, `arayuz/oyun.*`, `../game/` | Oyun penceresi ve oyun |
| `ana.trs`, `bin/` | Üç programın başlangıcı |
| `testler.trs` | Şartname sınamaları |

## Lisans

BSD 3-Clause. Ayrıntı [LICENSE](LICENSE) dosyasında. Hazır programlar başka açık kaynak kitaplıklar da içerir; onların lisansları [UCUNCU_TARAF_LISANSLARI.txt](UCUNCU_TARAF_LISANSLARI.txt) dosyasındadır.
