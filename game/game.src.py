# Bit & the Bugs - a small platform game that runs on Pyh0n m1n1.
#
# This is the readable source. game/build.py expands the "#array", "#sprites"
# and "#levels" lines and writes bit_and_the_bugs.py; pm1 py2pm1 turns that
# file into bit_and_the_bugs.p01, which is what actually runs.
#
# Pyh0n m1n1 has no lists, no graphics and no key events. So:
#   - an "#array name size" line becomes one variable per element plus
#     name_get(i) and name_set(i, value), which search with nested ifs;
#   - every frame the program reads one line (which keys are down) and prints
#     drawing commands. See game/README.md for the commands.
#
# Positions are whole numbers: 16 units = 1 pixel, 256 units = 1 tile.
# A level is 160 columns by 15 rows. A column is one number, 4 bits per tile.

#array col 160
#array ex 32
#array ey 32
#array ev 32
#array et 32
#array es 32
#array p16 15

# Tiles: 1 ground, 2 brick, 3 bit box, 4 empty box, 5 bit, 6 spikes, 7 goal,
# 8 bug, 9 spiky bug, 10 stone, 11 shield box, 12 flying bug, 13 plank,
# 14 spring, 15 checkpoint

LEVELS = 3
PW = 160
PH = 224

mode = 0        # 0 title, 1 intro, 2 playing, 3 dying, 4 cleared, 5 game over, 6 won
timer = 0
frame = 0
paused = 0
level = 1
lives = 3
score = 0
best = 0
bits = 0
clock = 0
px = 0
py = 0
vx = 0
vy = 0
face = 0
ground = 0
coyote = 0
buffer = 0
rising = 0
shield = 0
safe = 0
chain = 0
start_c = 2
start_r = 12
goal_c = 150
goal_r = 12
enemies = 0
cam = 0
k_left = 0
k_right = 0
k_jump = 0
k_start = 0
k_pause = 0
hit_jump = 0
hit_start = 0
hit_pause = 0
bump_c = 0
bump_r = 0
bump_t = 0
pop_x = 0
pop_y = 0
pop_t = 0
pop_kind = 0
beat = 0

#sprites
#levels

def note(freq, ms, wave, volume):
    print("NOTE", freq, ms, wave, volume)

def text(x, y, size, color, words):
    print("TEXT", x + size, y + size, size, 1, words)
    print("TEXT", x, y, size, color, words)

def center(y, size, color, words):
    text(208 - len(words) * 3 * size, y, size, color, words)

def tile(c, r):
    if c < 0 or c > 159:
        return 10
    if r < 0 or r > 14:
        return 0
    return col_get(c) // p16_get(r) % 16

def set_tile(c, r, t):
    old = tile(c, r)
    col_set(c, col_get(c) + (t - old) * p16_get(r))

def solid(t):
    return t > 0 and (t < 5 or t == 10 or t == 11)

def theme():
    if level == 1:
        print("COLOR 9 #b5713c")
        print("COLOR 10 #8a4f2a")
        print("COLOR 11 #7ed957")
        print("COLOR 12 #3f9b45")
        print("COLOR 15 #8fd3ff")
        print("COLOR 16 #a9e0c4")
        print("COLOR 17 #79c7a0")
        print("COLOR 18 #ffffff")
    elif level == 2:
        print("COLOR 9 #6b4a8c")
        print("COLOR 10 #4c3168")
        print("COLOR 11 #ff9f5a")
        print("COLOR 12 #c4623a")
        print("COLOR 15 #241a3d")
        print("COLOR 16 #352657")
        print("COLOR 17 #46336f")
        print("COLOR 18 #5a4488")
    else:
        print("COLOR 9 #4a6fa5")
        print("COLOR 10 #34507d")
        print("COLOR 11 #e8f1ff")
        print("COLOR 12 #a9c3e8")
        print("COLOR 15 #ff9e80")
        print("COLOR 16 #f57f86")
        print("COLOR 17 #c95d8b")
        print("COLOR 18 #ffd9c2")

def place_player():
    global px, py, vx, vy, face, ground, coyote, buffer, rising, safe, chain, cam
    px = start_c * 256 + 48
    py = start_r * 256 + 32
    vx = 0
    vy = 0
    face = 0
    ground = 1
    coyote = 0
    buffer = 0
    rising = 0
    safe = 0
    chain = 0
    move_camera()

# Unpacks the level and turns enemy tiles into enemies.
def open_level():
    global enemies, goal_c, goal_r, clock, bump_t, pop_t
    load_columns(level)
    enemies = 0
    bump_t = 0
    pop_t = 0
    clock = 200 * 60
    for c in range(160):
        v = col_get(c)
        r = 0
        while v > 0:
            t = v % 16
            v = v // 16
            if t == 7:
                goal_c = c
                goal_r = r
            elif t == 8 or t == 9 or t == 12:
                set_tile(c, r, 0)
                ex_set(enemies, c * 256)
                ey_set(enemies, r * 256)
                es_set(enemies, 0)
                if t == 8:
                    et_set(enemies, 1)
                    ev_set(enemies, -9)
                elif t == 9:
                    et_set(enemies, 2)
                    ev_set(enemies, -7)
                else:
                    et_set(enemies, 3)
                    ev_set(enemies, 10)
                enemies += 1
            r += 1

def begin_level():
    global mode, timer, start_c, start_r, shield
    start_c = 2
    start_r = 12
    shield = 0
    theme()
    open_level()
    place_player()
    mode = 1
    timer = 110

def move_camera():
    global cam
    cam = px // 16 - 180
    if cam < 0:
        cam = 0
    if cam > 2144:
        cam = 2144

def die():
    global mode, timer, vy, vx, lives, shield
    mode = 3
    timer = 100
    vx = 0
    vy = -80
    shield = 0
    lives -= 1
    note(330, 120, 0, 25)
    note(110, 400, 2, 20)

def hurt():
    global shield, safe
    if safe > 0:
        return 0
    if shield == 1:
        shield = 0
        safe = 100
        note(180, 200, 2, 25)
    else:
        die()
    return 0

def pop(kind, x, y):
    global pop_kind, pop_x, pop_y, pop_t
    pop_kind = kind
    pop_x = x
    pop_y = y
    pop_t = 24

def add_bit():
    global bits, score, lives
    bits += 1
    score += 100
    note(988, 60, 0, 14)
    note(1319, 160, 0, 10)
    if bits >= 50:
        bits -= 50
        lives += 1
        note(784, 500, 1, 30)

def bump(c, r):
    global bump_c, bump_r, bump_t, shield, score
    t = tile(c, r)
    note(140, 70, 0, 18)
    if t == 2:
        set_tile(c, r, 0)
        score += 10
        pop(2, c * 16, r * 16)
        note(90, 140, 3, 25)
    elif t == 3:
        set_tile(c, r, 4)
        add_bit()
        pop(1, c * 16, r * 16 - 16)
    elif t == 11:
        set_tile(c, r, 4)
        shield = 1
        score += 500
        pop(3, c * 16, r * 16 - 16)
        note(523, 90, 1, 30)
        note(1047, 350, 1, 25)
    if t != 2:
        bump_c = c
        bump_r = r
        bump_t = 8

def move_x():
    global px, vx
    px += vx
    r1 = py // 256
    r2 = (py + PH - 1) // 256
    if vx > 0:
        c = (px + PW - 1) // 256
        if solid(tile(c, r1)) or solid(tile(c, r2)):
            px = c * 256 - PW
            vx = 0
    elif vx < 0:
        c = px // 256
        if solid(tile(c, r1)) or solid(tile(c, r2)):
            px = c * 256 + 256
            vx = 0

def move_y():
    global py, vy, ground, coyote, rising, chain
    feet = py + PH
    py += vy
    c1 = px // 256
    c2 = (px + PW - 1) // 256
    ground = 0
    if vy < 0:
        r = py // 256
        a = solid(tile(c1, r))
        b = solid(tile(c2, r))
        if a or b:
            py = r * 256 + 256
            vy = 0
            rising = 0
            c = (px + PW // 2) // 256
            if not solid(tile(c, r)):
                if a:
                    c = c1
                else:
                    c = c2
            bump(c, r)
    else:
        r = (py + PH - 1) // 256
        a = tile(c1, r)
        b = tile(c2, r)
        if solid(a) or solid(b) or (feet <= r * 256 and (a == 13 or b == 13)):
            py = r * 256 - PH
            vy = 0
            ground = 1
            chain = 0
            coyote = 6

def touch(c, r):
    global start_c, start_r, score, vy, rising, chain, ground, coyote
    t = tile(c, r)
    if t == 5:
        set_tile(c, r, 0)
        add_bit()
    elif t == 6:
        if py + PH > r * 256 + 128:
            hurt()
    elif t == 14 and vy >= 0:
        vy = -110
        rising = 2
        chain = 0
        ground = 0
        coyote = 0
        note(400, 60, 1, 30)
        note(800, 200, 1, 25)
    elif t == 15 and start_c != c:
        start_c = c
        start_r = r
        score += 200
        note(659, 100, 1, 30)
        note(880, 300, 1, 25)

def move_player():
    global vx, vy, face, buffer, coyote, rising, safe
    push = k_right - k_left
    if push != 0:
        vx += push * 2
        if vx * push < 0:
            vx += push * 2
        if vx > 32:
            vx = 32
        if vx < -32:
            vx = -32
        face = 0
        if push < 0:
            face = 1
    elif vx > 2:
        vx -= 3
        if vx < 0:
            vx = 0
    elif vx < -2:
        vx += 3
        if vx > 0:
            vx = 0
    else:
        vx = 0
    if hit_jump:
        buffer = 7
    if buffer > 0 and coyote > 0:
        vy = -80
        rising = 1
        buffer = 0
        coyote = 0
        note(260, 70, 0, 16)
        note(520, 110, 1, 22)
    if buffer > 0:
        buffer -= 1
    if coyote > 0:
        coyote -= 1
    if vy >= 0:
        rising = 0
    if rising == 2 or (rising == 1 and k_jump == 1):
        vy += 3
    else:
        vy += 7
    if vy > 72:
        vy = 72
    if safe > 0:
        safe -= 1
    move_x()
    move_y()
    c1 = px // 256
    c2 = (px + PW - 1) // 256
    r1 = py // 256
    r2 = (py + PH - 1) // 256
    touch(c1, r1)
    if c2 != c1:
        touch(c2, r1)
    if r2 != r1:
        touch(c1, r2)
        if c2 != c1:
            touch(c2, r2)

def move_enemies():
    global vy, score, chain, rising
    for i in range(enemies):
        t = et_get(i)
        x = ex_get(i)
        far = x // 16 - cam
        if t > 0 and far > -80 and far < 480:
            y = ey_get(i)
            v = ev_get(i)
            s = es_get(i) + 1
            if t == 4:
                if s > 25:
                    et_set(i, 0)
            elif t == 3:
                y += v
                if s >= 90:
                    s = 0
                    ev_set(i, 0 - v)
                ey_set(i, y)
            else:
                x += v
                r = y // 256
                if v > 0:
                    c = (x + 255) // 256
                else:
                    c = x // 256
                under = tile(c, r + 1)
                if solid(tile(c, r)) or not (solid(under) or under == 13):
                    x -= v
                    ev_set(i, 0 - v)
                ex_set(i, x)
            es_set(i, s)
            if t < 4 and mode == 2 and px + PW > x + 24 and px < x + 232 and py + PH > y + 64 and py < y + 240:
                if t != 2 and vy > 0 and py + PH < y + 190:
                    et_set(i, 4)
                    es_set(i, 0)
                    chain += 1
                    score += 100 * chain
                    vy = -48
                    rising = 0
                    if k_jump:
                        vy = -76
                        rising = 1
                    note(200, 60, 3, 25)
                    note(300 + 90 * chain, 120, 0, 18)
                else:
                    hurt()

def play():
    global clock, mode, timer, score
    move_player()
    if mode == 2:
        move_enemies()
    move_camera()
    clock -= 1
    if mode == 2:
        if py > 3840:
            die()
        elif clock <= 0:
            die()
        elif px // 256 >= goal_c:
            mode = 4
            timer = 200
            score += 1000 + clock // 60 * 10
            note(523, 150, 0, 20)
            note(784, 700, 1, 30)

# ---------------------------------------------------------------- drawing

def draw_background():
    print("CLEAR 15")
    if level == 2:
        shift = cam // 6
        for i in range(24):
            x = (i * 67 - shift) % 440 - 12
            print("RECT", x, i * 53 % 190 + 14, 2, 2, 18)
    else:
        shift = cam // 8 + frame // 12
        for i in range(5):
            x = (i * 97 - shift) % 485 - 48
            y = 34 + i * 37 % 60
            print("RECT", x + 8, y, 22, 6, 18)
            print("RECT", x, y + 6, 42, 7, 18)
    shift = cam // 4
    for i in range(5):
        x = (i * 120 - shift) % 600 - 130
        h = 60 + i * 41 % 50
        for s in range(5):
            print("RECT", x + s * 11, 208 - h * (s + 1) // 5, 118 - s * 22, h, 16)
    shift = cam // 2
    for i in range(7):
        x = (i * 90 - shift) % 630 - 100
        h = 24 + i * 29 % 30
        for s in range(4):
            print("RECT", x + s * 9, 208 - h * (s + 1) // 4, 88 - s * 18, h, 17)
    print("RECT 0 200 416 40 17")

def draw_tiles():
    first = cam // 16
    for k in range(27):
        c = first + k
        if c < 160:
            x = c * 16 - cam
            v = col_get(c)
            r = 0
            above = 0
            while v > 0:
                t = v % 16
                v = v // 16
                y = r * 16
                if t == 1:
                    if above == 1:
                        print("DRAW 41", x, y, 0)
                    else:
                        print("DRAW 40", x, y, 0)
                elif t == 5:
                    if (frame // 10 + c) % 4 == 0:
                        print("DRAW 21", x, y, 0)
                    else:
                        print("DRAW 20", x, y, 0)
                elif t == 7:
                    print("RECT", x + 6, y - 64, 4, 80, 13)
                    print("RECT", x + 6, y - 64, 1, 80, 2)
                    print("DRAW", 24 + frame // 14 % 2, x + 10, y - 64, 0)
                    print("DRAW 47", x, y, 0)
                elif t == 15:
                    if c == start_c:
                        print("DRAW 23", x, y, 0)
                    else:
                        print("DRAW 22", x, y, 0)
                elif t > 0:
                    if bump_t > 0 and c == bump_c and r == bump_r:
                        y -= bump_t // 2
                    if t == 11:
                        t = 3
                    print("DRAW", 40 + t, x, y, 0)
                above = t
                r += 1

def draw_enemies():
    for i in range(enemies):
        t = et_get(i)
        x = ex_get(i) // 16 - cam
        if t > 0 and x > -16 and x < 416:
            y = ey_get(i) // 16
            turn = 0
            if ev_get(i) < 0:
                turn = 1
            step = frame // 8 % 2
            if t == 1:
                print("DRAW", 30 + step, x, y, turn)
            elif t == 2:
                print("DRAW", 32 + step, x, y, turn)
            elif t == 3:
                turn = 0
                if px // 16 - cam < x:
                    turn = 1
                print("DRAW", 34 + frame // 4 % 2, x, y, turn)
            else:
                print("DRAW 36", x, y, 0)

def draw_player():
    if safe // 4 % 2 == 0:
        x = px // 16 - cam - 3
        y = py // 16 - 2
        pose = 1
        if mode == 3:
            pose = 5
        elif ground == 0:
            pose = 4
        elif vx != 0:
            pose = 2 + frame // 5 % 2
        print("DRAW", pose, x, y, face)
        if shield == 1:
            print("DRAW 6", x, y, frame // 8 % 2)

def draw_pop():
    global pop_t
    if pop_t > 0:
        x = pop_x - cam
        d = 24 - pop_t
        if pop_kind == 1:
            print("DRAW 20", x, pop_y - d, 0)
        elif pop_kind == 3:
            print("DRAW 26", x, pop_y - d, 0)
        else:
            y = pop_y - 14 + d * d // 6
            print("RECT", x - d, y, 6, 6, 6)
            print("RECT", x + 10 + d, y, 6, 6, 6)
            print("RECT", x - d // 2, y + 8, 5, 5, 5)
            print("RECT", x + 10 + d // 2, y + 8, 5, 5, 5)
        pop_t -= 1

def pad(n, size):
    s = str(n)
    while len(s) < size:
        s = "0" + s
    return s

def draw_status():
    text(8, 6, 1, 2, "SCORE")
    text(8, 16, 1, 2, pad(score, 6))
    print("DRAW 20 96 7 0")
    text(114, 12, 1, 2, "x" + pad(bits, 2))
    text(196, 6, 1, 2, "LEVEL")
    text(202, 16, 1, 2, f"{level}-{LEVELS}")
    print("DRAW 27 284 7 0")
    text(302, 12, 1, 2, f"x{lives}")
    text(384, 6, 1, 2, "TIME")
    shade = 2
    if clock < 1800 and clock // 30 % 2 == 0:
        shade = 7
    text(387, 16, 1, shade, pad((clock + 59) // 60, 3))

def draw_world():
    draw_background()
    draw_tiles()
    draw_enemies()
    draw_player()
    draw_pop()

def draw_title():
    draw_background()
    draw_tiles()
    draw_enemies()
    print("RECT 66 139 284 28 1")
    print("RECT 72 34 272 62 1")
    print("RECT 74 36 268 58 14")
    center(44, 3, 5, "BIT & THE BUGS")
    center(76, 1, 2, "A PLATFORM GAME WRITTEN IN PYH0N M1N1")
    if frame // 30 % 2 == 0:
        center(116, 2, 2, "PRESS ENTER")
    center(144, 1, 2, "ARROWS OR A/D: MOVE    SPACE, UP OR W: JUMP")
    center(156, 1, 2, "P: PAUSE    M: SOUND    F11: FULL SCREEN")
    if best > 0:
        center(12, 1, 2, "BEST SCORE " + pad(best, 6))

# ----------------------------------------------------------------- music

def pitch(n):
    if n < 5:
        if n < 3:
            if n == 1:
                return 262
            return 294
        if n == 3:
            return 330
        return 392
    if n < 7:
        if n == 5:
            return 440
        return 523
    if n == 7:
        return 587
    if n == 8:
        return 659
    return 784

# Every digit is one note, 0 is a rest. A number holds one bar.
def tune(bar):
    if level == 2:
        if bar == 0:
            return 1030503010305030
        if bar == 1:
            return 2040604020406040
        if bar == 2:
            return 1030503060504030
        return 2040203010000000
    if bar == 0:
        return 3045064050403020
    if bar == 1:
        return 1030405043020000
    if bar == 2:
        return 6070806050604030
    return 5040302031010000

def music():
    global beat
    speed = 8
    if level == 2:
        speed = 9
    if frame % speed == 0:
        step = beat % 16
        n = tune(beat // 16 % 4)
        for i in range(15 - step):
            n = n // 10
        n = n % 10
        if n > 0:
            note(pitch(n), 130, 1, 14)
        if step % 4 == 0:
            low = 131
            if beat // 16 % 2 == 1:
                low = 98
            if step == 8:
                low = low * 3 // 2
            note(low, 160, 1, 18)
        beat += 1

# ------------------------------------------------------------- main loop

def read_keys():
    global k_left, k_right, k_jump, k_start, k_pause, hit_jump, hit_start, hit_pause
    keys = int(input())
    k_left = keys % 2
    k_right = keys // 2 % 2
    now = keys // 4 % 2
    hit_jump = now > k_jump
    k_jump = now
    now = keys // 8 % 2
    hit_start = now > k_start
    k_start = now
    now = keys // 16 % 2
    hit_pause = now > k_pause
    k_pause = now

def show_title():
    global mode, level, timer, cam
    mode = 0
    level = 1
    timer = 0
    theme()
    open_level()
    cam = 0

def next_life():
    global mode, timer, best
    if lives > 0:
        open_level()
        place_player()
        mode = 2
    else:
        mode = 5
        timer = 0
        if score > best:
            best = score
        note(196, 300, 1, 30)
        note(98, 900, 1, 30)

def step_title():
    global cam, score, lives, bits, level
    cam = frame // 2 % 2000
    move_enemies()
    draw_title()
    music()
    if hit_start or hit_jump:
        score = 0
        lives = 3
        bits = 0
        level = 1
        begin_level()

def step_intro():
    global mode, timer
    print("CLEAR 1")
    center(84, 2, 5, f"LEVEL {level}")
    if level == 1:
        center(110, 1, 2, "GREEN CIRCUIT")
    elif level == 2:
        center(110, 1, 2, "COPPER CAVES")
    else:
        center(110, 1, 2, "SUNSET SERVER")
    print("DRAW 1 186 136 0")
    text(206, 141, 1, 2, f"x {lives}")
    timer -= 1
    if timer <= 0 or (timer < 90 and (hit_start or hit_jump)):
        mode = 2

def step_play():
    global paused, bump_t
    if hit_pause:
        paused = 1 - paused
        note(440, 80, 1, 25)
    if paused == 0:
        play()
        music()
        if bump_t > 0:
            bump_t -= 1
    draw_world()
    draw_status()
    if paused == 1:
        print("RECT 138 92 140 44 1")
        center(100, 2, 5, "PAUSED")
        center(122, 1, 2, "PRESS P TO CONTINUE")

def step_dying():
    global timer, py, vy
    timer -= 1
    if timer < 85:
        py += vy
        vy += 4
    draw_world()
    draw_status()
    if timer <= 0:
        next_life()

def step_cleared():
    global timer, level, mode, best, px, vx, py, ground, shield
    timer -= 1
    vx = 0
    if timer > 60:
        py += 32
        ground = 1
        if py + PH > goal_r * 256 + 256:
            py = goal_r * 256 + 256 - PH
            vx = 16
            px += 16
    draw_world()
    draw_status()
    center(70, 2, 5, "LEVEL CLEAR!")
    center(92, 1, 2, f"TIME BONUS {clock // 60 * 10}")
    if timer == 170:
        note(1047, 500, 1, 28)
    if timer <= 0:
        if level < LEVELS:
            level += 1
            begin_level()
        else:
            mode = 6
            if score > best:
                best = score

def step_over():
    global timer
    timer += 1
    print("CLEAR 1")
    if mode == 5:
        center(80, 3, 7, "GAME OVER")
        print("DRAW 5 200 112 0")
    else:
        center(60, 3, 5, "YOU DID IT!")
        center(92, 1, 2, "EVERY BUG IN THE SYSTEM HAS BEEN FIXED.")
        center(104, 1, 2, "FOR NOW.")
        print("DRAW", 1 + timer // 20 % 2 * 3, 200, 118 - timer // 20 % 2 * 6, 0)
    center(146, 1, 2, "SCORE " + pad(score, 6))
    if timer > 60 and timer // 30 % 2 == 0:
        center(170, 1, 2, "PRESS ENTER")
    if timer > 60 and (hit_start or hit_jump):
        show_title()

power = 1
for i in range(15):
    p16_set(i, power)
    power = power * 16
define_sprites()
show_title()
while True:
    read_keys()
    frame += 1
    if mode == 0:
        step_title()
    elif mode == 1:
        step_intro()
    elif mode == 2:
        step_play()
    elif mode == 3:
        step_dying()
    elif mode == 4:
        step_cleared()
    else:
        step_over()
