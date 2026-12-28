[Türkçe](README.md) | **English**

# Pyh0n m1n1

A programming language written with binary numbers and runs of the letter `x`. Its compiler, studio and two-way Python translator are written in [TRust](https://github.com/terare42/TRust), which is Rust with Turkish keywords.

> **This project is entirely experimental.** It was made out of curiosity and for learning. Do not use it for real work, with important data, or anywhere security matters. The language, the commands and the file format can change without notice; expect bugs, and no support is promised. It has only been tried on Windows 11.

**Download:** Ready-made programs are on the [Releases](https://github.com/terare42/pyh0n-m1n1/releases) page. They are unsigned, so Windows may show a warning the first time you open them. The game is in English; the other windows and the error messages are in Turkish for now.

**Teach it to an AI:** [AI_GUIDE.md](AI_GUIDE.md) explains the language to an AI model from scratch. Paste the file into a chat, then ask for the program you want.

## Programs

**`pm1.exe` (Studio):** Double-click it to open a code editor with a file explorer, tabs, syntax colouring, an error list, live translation, a run button and EXE building. You can drag a `.p01` or `.py` file onto it.

| Key | Action |
|---|---|
| F5, Shift+F5 | Run, stop |
| F7 | Check |
| Ctrl+B | Build an EXE |
| Ctrl+S, Ctrl+O, Ctrl+N | Save, open, new file |
| F1 | Command list |

**`pm1-cevirici.exe` (Translator):** Translates Python to Pyh0n m1n1 and Pyh0n m1n1 to Python. The result appears on the right as you type on the left.

**`bit-and-the-bugs.exe` (Game):** "Bit & the Bugs", a three-level platform game. All of its rules, levels and pictures run as a Pyh0n m1n1 program. Its source, and how to make your own game, are in [game/](game/README.md).

![Bit & the Bugs](game/screenshot.png)

All three are for 64-bit Windows and need no installation. The windows use Microsoft Edge WebView2, which comes with Windows 11. Building an EXE also needs a C compiler.

## Command line

```
pm1 studyo ornekler/merhaba.p01                    opens it in the studio
pm1 run    ornekler/merhaba.p01                    runs it directly
pm1 build  ornekler/merhaba.p01 -o merhaba.exe     builds a standalone program
pm1 build  ornekler/merhaba.p01 --c -o merhaba.c   writes only the C code
pm1 py2pm1 ornekler/asal.py -o asal.p01            translates from Python
pm1 pm12py ornekler/fizzbuzz.p01 -o fizzbuzz.py    translates to Python 3
pm1 play   game/bit_and_the_bugs.p01             plays it in a game window (Windows)
```

`build` looks for `gcc`, `clang`, `cc` and, on Windows, the Visual Studio C++ tools, in that order.
The `PM1_CC` environment variable selects a specific compiler.

To build the programs from the TRust source (TRust and Rust must be installed): `trust inşa --yayın`. Tests: `trust sına`. The results are `pm1.exe`, `pm1-cevirici.exe` and `bit-and-the-bugs.exe` in `hedef/cargo/release/`. Linux and macOS have not been tried; there are no windows there, only the command line.
On Windows, the linker fails with error `1104` if the folder path is too long; put the project in a short path such as `C:\pm1`.

To check that a program gives the same output through Python, `run`, `build` and translation:

```
python araclar/karsilastir.py pm1.exe ornekler/asal.py ornekler/merhaba.p01
```

## The language at a glance

```
01001000.01100101.01101100.01101100.01101111 /
{ xxx.xx00110010xx / }
```

The first line is data line number 2 ("Hello"); `xxx` means PRINT and `xx00110010xx` means line 2.
Outside `{}`, `x` is the repeat operator (`3x101`); inside, it is a command.

| x | Command | x | Command | x | Command |
|---|---|---|---|---|---|
| 3 | PRINT | 11 | MOD | 19 | FUNC |
| 4 | INPUT | 12 | EQ | 20 | CALL |
| 5 | SET | 13 | LT | 21 | RETURN |
| 6 | LOAD | 14 | GT | 22 | CAT |
| 7 | ADD | 15 | IF | 23 | LEN |
| 8 | SUB | 16 | ELSE | 24 | NOP |
| 9 | MUL | 17 | WHILE | 25 | INT (extension) |
| 10 | DIV | 18 | END | 26 | IDIV (extension) |

`INT target source` converts to an integer; `IDIV target a b` divides and rounds down. They were not in the specification and were added for Python's `int()` and `//`. The table lives only in `src/opkod.trs`.

## Choices made where the specification was silent

- A value is a 64-bit integer, a decimal number or text. Integer overflow is an error; it never wraps silently.
- `DIV` always gives a decimal number. `MOD` and `IDIV` round down, like Python.
- In arithmetic, text that looks like a number is converted; other text is an error.
- In a condition, `0`, `0.0` and empty text are false. The text "0" is true.
- `PRINT` adds a newline. Commands such as `SET` whose target is line 1 write without a newline.
- Line 0 used as a source takes a new line of input every time it is read.
- `CALL f` writes its result to the line whose number is `f`. All lines are global; functions have no local memory. Recursion works, up to a depth of 5000.
- `0x1 /` is a data line holding empty text.
- A data line whose length is not a multiple of 8 is an error if the program reads it and a warning if not.
- A `/` after the closing `}` opens a new, empty data line.
- Blocks nest up to 90 deep; a program's expanded data can be at most 16 Mi bits.

## The Python that py2pm1 accepts

Numbers, text and booleans; assignment, swapping, `+=`-style assignment; `if/elif/else`, `while`, `for ... in range(...)`, `break`, `continue`, `pass`; `def`, `return`, `global`, keyword arguments; f-strings; `and/or/not`, chained comparisons, conditional expressions; `print(sep, end)`, `input`, `int`, `float`, `str`, `len`, `bool`, `abs`, `min`, `max`.

Anything else gives an error with a line number: lists, tuples, dictionaries, classes, `import`, `try`, `lambda`, method calls (`s.upper()`), bitwise operators, default parameters, `{x:.2f}` formatting and recursion. A recursive `.p01` can be translated to Python but not back again.

Known differences from Python:

- Integers beyond 64 bits are an error.
- Code can nest at most 89 blocks deep; every `elif` and `continue` counts as a block too.
- A built-in name that has been shadowed, as in `int = 3`, can no longer be called; translation fails. Functions cannot be used as values.
- `float("-0")` gives `0.0`. `float()` does not accept `"nan"`, `"inf"` or integer text beyond 64 bits.
- An overflow error can occur when `range` bounds are at the edge of 64 bits.
- A local variable read before assignment may hold the value left by the function's previous call.
- Decimal division and comparison with integers above 2^53 can differ in the last digit.
- A character missing from the table (ISO-8859-9), such as an emoji, is an error.

## Limits of pm12py

- The generated Python does not check for 64-bit overflow: where `pm1 run` reports an error, Python prints the large number.
- Python allows at most 20 nested loops; anything deeper is not translated and gives an error.
- Input that is not UTF-8 or has characters missing from the table, and very deep recursion, can behave differently in Python.

## Source

| File | Purpose |
|---|---|
| `opkod.trs`, `harf_tablosu.trs` | Command and character tables |
| `cozumle.trs`, `program.trs` | `.p01` reader and program tree |
| `yorumla.trs`, `deger.trs` | `run` |
| `c_uret.trs`, `calisma_zamani.c`, `insa.trs` | `build` |
| `py_simge.trs`, `py_agac.trs`, `py2pm1.trs`, `p01_yazici.trs` | Python → Pyh0n m1n1 |
| `pm12py.trs` | Pyh0n m1n1 → Python |
| `pencere.trs`, `istek.trs`, `arayuz/` | Studio and translator windows |
| `oyun.trs`, `arayuz/oyun.*`, `../game/` | Game window and the game |
| `ana.trs`, `bin/` | Entry points of the three programs |
| `testler.trs` | Specification tests |

## License

BSD 3-Clause; see [LICENSE](LICENSE). The ready-made programs also contain other open source libraries, whose licenses are in [UCUNCU_TARAF_LISANSLARI.txt](UCUNCU_TARAF_LISANSLARI.txt).
