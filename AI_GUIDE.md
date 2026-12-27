[Türkçe](YAPAY_ZEKA.md) | **English**

# Pyh0n m1n1 guide for AI models

This file introduces Pyh0n m1n1 to an AI model that has never seen it. Paste the whole file into a chat or have the model read it, then ask for the program you want. The guide is sufficient on its own.

**The first thing to know:** This language is entirely experimental. It is most likely not in your training data. If you are unsure of a rule, do not make one up; check this file or try the code with `pm1 run`.

## 1. Program structure

A `.p01` file has two regions:

- **Outside `{ }`: data.** Lines written with `0` and `1`. Each line ends with `/`.
- **Inside `{ }`: commands.** The number of consecutive `x` letters selects the command. Each command ends with `/`.

Memory consists of numbered lines. There are no variable names, only line numbers.

| Line | Meaning |
|---|---|
| 0 | Input. Takes a new line every time it is read. Cannot be written. |
| 1 | Output. Can be written, cannot be read. |
| 2 and up | Memory. The first data line is 2, the second is 3. |

Spaces and newlines only separate. There is no way to write a comment; do not use `#` or `//`.

## 2. Data region

Text is encoded in ISO-8859-9 (Latin-5, Turkish), 8 bits per character. A `.` goes between characters for readability. "Hello":

```
01001000.01100101.01101100.01101100.01101111 /
```

- `3x101` is repetition: `101101101`. Groups repeat too: `3x(3x101)`. `3x3x1` is not allowed; parentheses are required.
- `0x1 /` is a line holding empty text.
- `/`, `{` and `}` cannot appear inside parentheses.
- A line that is read must have a bit count that is a multiple of 8.
- Characters outside ISO-8859-9 (such as emoji) cannot be written.

## 3. Command region

Parts are separated by `.` or a space: `command.target.source /`

| Form | Meaning |
|---|---|
| `*23*`, `*-5*`, `*3.14*` | Number |
| `xx00110010xx` | Line 2 |
| `xx00110001x00110010xx` | Line 12 |
| `0` | Input (line 0) |
| `1` | Output (line 1) |
| `[0]`, `[1]` | The actual values 0 and 1 |
| `01000001` | The text "A" (bits in a multiple of 8) |

**How to write a line number:** Put `xx` at the start and `xx` at the end. In between, each digit of the number is written as its ASCII character in 8 bits. Digits are separated by `x`. `0` = `00110000`, `1` = `00110001`, …, `9` = `00111001`.

## 4. Commands

`t` is the target line; `a` and `b` are a line, a number or text.

| x | Command | Parts | Action |
|---|---|---|---|
| 3 | PRINT | a | Prints, adds a newline |
| 4 | INPUT | t | Reads one line of input (text) |
| 5 | SET | t a | t = a |
| 6 | LOAD | t line | Copies a line; the source must be a line |
| 7 | ADD | t a b | t = a + b |
| 8 | SUB | t a b | t = a - b |
| 9 | MUL | t a b | t = a * b |
| 10 | DIV | t a b | t = a / b, always a decimal number |
| 11 | MOD | t a b | t = a mod b, like Python |
| 12 | EQ | t a b | 1 if equal, otherwise 0 |
| 13 | LT | t a b | a < b |
| 14 | GT | t a b | a > b |
| 15 | IF | a | Runs the block if a is true |
| 16 | ELSE | none | |
| 17 | WHILE | a | Loops while a is true |
| 18 | END | none | Closes an IF, WHILE or FUNC block |
| 19 | FUNC | id | Defines a function; the id is a line number |
| 20 | CALL | id | Calls the function; the result is written to the id's line |
| 21 | RETURN | a (optional) | Only inside FUNC |
| 22 | CAT | t a b | Joins text |
| 23 | LEN | t a | Length of the text |
| 24 | NOP | any number | Does nothing |
| 25 | INT | t a | Converts to an integer |
| 26 | IDIV | t a b | Divides and rounds down |

## 5. Examples

Every example was run with `pm1 run` and its output checked.

**Print Hello.** Output: `Hello`

```pm1
01001000.01100101.01101100.01101100.01101111 /
{
  xxx.xx00110010xx /
}
```

**Add the numbers 1 to 5.** Line 2 is the total, 3 the counter, 4 the condition. Output: `15`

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

**Odd or even.** For input `7` the output is `Odd`; for `8` it is `Even`.

```pm1
01000101.01110110.01100101.01101110 /
01001111.01100100.01100100 /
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

**A function that squares.** The function's id is 10, its input is line 2. Output: `49`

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

## 6. Most common mistakes

1. **Miscounting `x`.** `xxxxxxx` (7) adds, `xxxxxxxx` (8) subtracts. Recount every command after writing it.
2. **Not refreshing the condition in a loop.** WHILE reads the condition line; it does not compute it. Repeat the LT, GT or EQ command before END.
3. **Writing a number without asterisks.** Not `5` but `*5*`. A bare `0` is input, a bare `1` is output.
4. **Converting a line number to binary.** Line 12 is not `1100`; it is the 8-bit codes of the characters "1" and "2".
5. **Overwriting a data line.** With three data lines, 2, 3 and 4 are taken; start your variables at 5.
6. **Assuming local variables.** All lines are global; functions share the same memory.
7. **Defining FUNC inside a block.** Functions are defined only at the outermost level.
8. **Assuming the text "0" is false.** The number 0 is false, the text "0" is true. INPUT gives text; use INT when needed.
9. **Looking for "not" or "≤".** They do not exist. For `a <= b`, write `GT t a b`, then `EQ t t *0*`.

## 7. Recommended workflow

Writing bits by hand is error-prone. For a model that knows Python, the safest way is:

1. Write the program in simple Python (numbers, text, `if`, `while`, `for … in range`, `def`, `print`, `input`).
2. Translate it with `pm1 py2pm1 program.py -o program.p01`.
3. Run it with `pm1 run program.p01`.
4. To see the reverse, use `pm1 pm12py program.p01`.

Lists, dictionaries, classes, `import` and recursion are not translated. The full list is in [README.en.md](README.en.md).

If you must write by hand, generate the bits with these two functions:

```python
def text(s):
    return ".".join(f"{b:08b}" for b in s.encode("iso-8859-9"))

def line(n):
    return "xx" + "x".join(f"{ord(c):08b}" for c in str(n)) + "xx"
```

## 8. When giving code to the user

- Next to the code, say in plain text what each line holds; the language has no comments.
- If you did not run it, say "I did not run this". Do not make up the output.
