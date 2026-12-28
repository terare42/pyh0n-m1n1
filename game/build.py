"""Builds the game.

    python game/build.py            writes bit_and_the_bugs.py
    pm1 py2pm1 game/bit_and_the_bugs.py -o game/bit_and_the_bugs.p01
    pm1 play game/bit_and_the_bugs.p01
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TILES = {".": 0, "#": 1, "B": 2, "?": 3, "e": 4, "o": 5, "^": 6, "F": 7, "b": 8,
         "s": 9, "=": 10, "H": 11, "v": 12, "-": 13, "j": 14, "C": 15}


def tree(low, high, leaf, depth):
    """Nested ifs that find the right variable in log2(n) steps."""
    pad = "    " * depth
    if high - low == 1:
        return [pad + line for line in leaf(low)]
    mid = (low + high) // 2
    return ([f"{pad}if i < {mid}:"] + tree(low, mid, leaf, depth + 1)
            + [f"{pad}else:"] + tree(mid, high, leaf, depth + 1))


def array(name, size):
    out = [f"{name}_{i} = 0" for i in range(size)]
    out += ["", f"def {name}_get(i):"]
    out += tree(0, size, lambda i: [f"return {name}_{i}"], 1)
    names = ", ".join(f"{name}_{i}" for i in range(size))
    out += ["", f"def {name}_set(i, value):", f"    global {names}"]
    out += tree(0, size, lambda i: [f"{name}_{i} = value"], 1)
    return out + [""]


def sprites():
    colors, order, pictures, current = [], [], {}, None
    text = (HERE / "sprites.txt").read_text(encoding="utf-8")
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.startswith("# "):
            continue
        word = line.split()
        if word[0] == "color":
            colors.append(f"COLOR {word[1]} {word[2]}")
        elif word[0] == "sprite":
            current = word[1]
            order.append(current)
            if word[2] == "from":
                old = pictures[word[3]]
                pictures[current] = {**old, "rows": old["rows"][:int(word[5])]}
            else:
                pictures[current] = {"w": int(word[2]), "h": int(word[3]),
                                     "mirror": word[-1] == "mirror", "rows": []}
        else:
            p = pictures[current]
            row = line + line[::-1] if p["mirror"] else line
            if len(row) != p["w"] or set(row) - set(".123456789abcde"):
                sys.exit(f"sprites.txt:{number}: bad row {line!r}")
            p["rows"].append(row)
    out = ["def define_sprites():"]
    out += [f'    print("{c}")' for c in colors]
    for name in order:
        p = pictures[name]
        if len(p["rows"]) != p["h"]:
            sys.exit(f"sprites.txt: sprite {name} has {len(p['rows'])} rows, not {p['h']}")
        out.append(f'    print("SPRITE {name} {p["w"]} {p["h"]}")')
        out += [f'    print("{row}")' for row in p["rows"]]
    return out + [""]


def read_level(number):
    path = HERE / "levels" / f"{number}.txt"
    rows = [r for r in path.read_text(encoding="utf-8").splitlines() if r]
    if len(rows) != 15 or any(len(r) != 160 for r in rows):
        sys.exit(f"{path.name}: a level needs 15 rows of 160 characters")
    text = "".join(rows)
    if set(text) - set(TILES) or text.count("F") != 1:
        sys.exit(f"{path.name}: unknown character, or not exactly one F")
    if sum(text.count(m) for m in "bsv") > 32:
        sys.exit(f"{path.name}: more than 32 enemies")
    return [sum(TILES[rows[r][c]] * 16 ** r for r in range(15)) for c in range(160)]


def levels():
    out = ["def load_columns(number):",
           "    global " + ", ".join(f"col_{c}" for c in range(160))]
    for number, word in ((1, "if number == 1:"), (2, "elif number == 2:"), (3, "else:")):
        out.append("    " + word)
        out += [f"        col_{c} = {v}" for c, v in enumerate(read_level(number))]
    return out + [""]


def build():
    out = []
    for line in (HERE / "game.src.py").read_text(encoding="utf-8").splitlines():
        word = line.split()
        if line.startswith("#array "):
            out += array(word[1], int(word[2]))
        elif line == "#sprites":
            out += sprites()
        elif line == "#levels":
            out += levels()
        else:
            out.append(line)
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = HERE / "bit_and_the_bugs.py"
    target.write_text(build(), encoding="utf-8", newline="\n")
    print(f"wrote {target.name}")
