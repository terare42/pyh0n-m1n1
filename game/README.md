# Bit & the Bugs

A small platform game that runs on [Pyh0n m1n1](../README.en.md), a language written with binary numbers and runs of the letter `x`. Three levels, original characters, art and sounds.

![Bit jumps towards a row of bricks while a red bug walks below](screenshot.png)

**Play:** Download `bit-and-the-bugs.exe` from the [Releases](https://github.com/terare42/pyh0n-m1n1/releases) page and double-click it. It is for 64-bit Windows, needs no installation and is unsigned, so Windows may show a warning the first time.

Like the rest of the project, the game is experimental.

## How to play

Reach the flag at the end of each level before the time runs out. Jump on bugs to squash them, but not on the spiky ones. Hit the boxes from below for bits and shields. Every 50 bits give an extra life.

| Key | Action |
|---|---|
| Left, Right or A, D | Move |
| Space, Up or W | Jump; hold it to jump higher |
| Enter | Start |
| P | Pause |
| M | Sound on, off |
| F11 | Full screen |

## How it works

All of the rules, levels and pictures are in `bit_and_the_bugs.p01`. The window around it knows nothing about the game: 60 times a second it sends the program one line saying which keys are down, and draws the commands the program prints before it asks for the next line.

The program is written in a small part of Python and translated, because Pyh0n m1n1 has no lists: an array becomes one variable per element, found with nested `IF`s.

| File | Purpose |
|---|---|
| `game.src.py` | The readable source of the game |
| `sprites.txt`, `levels/` | Pictures and levels, as text you can edit |
| `build.py` | Puts them together into `bit_and_the_bugs.py` |
| `bit_and_the_bugs.py` | Generated Python |
| `bit_and_the_bugs.p01` | Generated Pyh0n m1n1; this is what runs |

After a change, run these in the main folder of the project:

```
python game/build.py
pm1 py2pm1 game/bit_and_the_bugs.py -o game/bit_and_the_bugs.p01
pm1 play game/bit_and_the_bugs.p01
```

`trust inşa --yayın` puts the new `.p01` into `bit-and-the-bugs.exe`. The window itself is `src/oyun.trs` and `src/arayuz/oyun.js`.

## Make your own game

`pm1 play` opens any `.p01` program in the same window (Windows only). The program repeats two steps: read a line with `INPUT`, then `PRINT` the next picture.

The line is a number, the sum of the keys that are down: 1 left, 2 right, 4 jump, 8 Enter, 16 pause.

The screen is 416 x 240. `color` is a number you define with `COLOR`.

| Command | Meaning |
|---|---|
| `COLOR number #rrggbb` | Defines a color |
| `SPRITE id width height` | Defines a picture; the next `height` lines hold one hex digit (color 0 to 15) per pixel, `.` for none |
| `CLEAR color` | Fills the screen |
| `RECT x y width height color` | Draws a rectangle |
| `DRAW id x y flip` | Draws a picture; `flip` 1 mirrors it |
| `TEXT x y size color words` | Writes text |
| `NOTE frequency ms wave volume` | Plays a sound; wave 0 square, 1 triangle, 2 sawtooth, 3 noise; volume 0 to 100 |

A dot that you move with the arrow keys, ready for `pm1 py2pm1`:

```python
print("COLOR 0 #101428")
print("COLOR 1 #ffc040")
x = 200
while True:
    keys = int(input())
    if keys % 2 == 1:
        x -= 2
    if keys // 2 % 2 == 1:
        x += 2
    print("CLEAR 0")
    print("RECT", x, 112, 16, 16, 1)
```
