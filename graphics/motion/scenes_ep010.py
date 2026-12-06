"""Scene templates for ep. 010 (quantum computers explained, and Bitcoin). Flat 2D cartoon look:
thick black outlines, hard sticker shadows, bright flat fills, Fredoka type. Every design is used once.

toon_img        full-frame cartoon illustration: pop-in, slow push, optional keyword sticker and source pill
title_toon      the episode title with a spinning coin
narrator_card   "Thomas Archer, AI narrator" + "as of December 2026"
chapter_toon    chapter sticker (number, title); layout/colour vary per chapter
coin_question   one big spinning coin: HEADS? TAILS?
bits_row        a row of switches flipping 0/1
coin_spin       flat coin (heads OR tails) lifts and spins: qubit, superposition
doubling        1, 2, 3 coins -> 2, 4, 8; then 300 coins vs atoms in the universe
collapse        a spinning coin falls to a plain 0 or 1
memory_compare  laptop: every cell readable; quantum: one result, the rest gone
two_tricks      two numbered stickers: entanglement, interference
entangled       two linked coins carried apart; one lands, the other is known
waves           crest + crest = taller; crest + trough = flat
odds_bars       eight answers, equal odds; wrong ones cancel, the right one grows
honest_card     myth crossed out vs the honest version
pattern_card    a grid with a hidden pattern lighting up
scoreboard      laptop vs quantum, four rows revealed on their words
thermo          thermometer: room, outer space, the quantum chip
logical_group   wobbly physical qubits merge into one steady logical qubit
today_counts    as of Dec 2026: ~1,000 physical, <=~100 logical
headline_vs     5 minutes vs 10 septillion years, then the stamp: no practical use yet
key_street      private -> public is easy; the way back is blocked
gap_bars        needed vs today, logical and physical, log scale
fingerprint     the public key hidden behind a hash; shows up when you spend
exposed_bar     6-7M BTC (~1/3 of all coins), by source
race_timeline   NIST 2024, BIP-360 Feb 2026 (draft), Google 2029, ~7 years
question_card   the opening question, asked again
verdict         TODAY: NO / ONE DAY: POSSIBLY (with the two conditions)
still_spinning  the coin spinning over "December 2026"
end_toon        channel end card
"""
import math
import os

import cairo
from engine import (W, H, AMBER, INK, GREY, DIM, RED, HEAD, BG,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, text_width, wrap, rrect,
                    siphon_mark)

YEL = (1.0, 0.79, 0.24)
TEAL = (0.10, 0.71, 0.64)
SKY = (0.55, 0.80, 0.98)
PINK = (0.98, 0.60, 0.62)
WHITE = (1.0, 1.0, 1.0)
GREEN = (0.30, 0.74, 0.38)
NAVY = (0.15, 0.22, 0.42)
LW = 6.0
ILL_DIR = None


def back_out(x, s=1.7):
    x = clamp(x)
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def pop(t, at, dur=0.4):
    return back_out(prog(t, at, dur))


def sticker(ctx, x, y, w, h, fill, a=1.0, r=26, shadow=10, outline=LW):
    if a <= 0:
        return
    ctx.save()
    rrect(ctx, x + shadow, y + shadow, w, h, r)
    rgba(ctx, INK, a)
    ctx.fill()
    rrect(ctx, x, y, w, h, r)
    rgba(ctx, fill, a)
    ctx.fill_preserve()
    rgba(ctx, INK, a)
    ctx.set_line_width(outline)
    ctx.stroke()
    ctx.restore()


def ttext(ctx, s, x, y, size=80, fill=WHITE, a=1.0, align="center", stroke=10, face=None):
    """Cartoon text: thick black outline under a flat fill."""
    if a <= 0:
        return 0
    ctx.save()
    ctx.select_font_face(face or HEAD, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    ctx.move_to(x0, y)
    ctx.text_path(s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(ctx, INK, a)
    ctx.set_line_width(stroke)
    ctx.stroke_preserve()
    rgba(ctx, fill, a)
    ctx.fill()
    ctx.restore()
    return w


def power(ctx, base, exp, x, y, size, col, a):
    """base with a raised exponent, centred on x (Fredoka has no superscript digits)."""
    w = text_width(ctx, base, HEAD, size) + 4 + text_width(ctx, exp, HEAD, size * 0.55)
    x0 = x - w / 2
    x0 += text(ctx, base, x0, y, col, a, face=HEAD, size=size, bold=True)
    text(ctx, exp, x0 + 4, y - size * 0.45, col, a, face=HEAD, size=size * 0.55, bold=True)


def ptext(ctx, s, x, y, size=40, col=INK, a=1.0, align="center"):
    w = text(ctx, s, x, y, col, a, align=align, face=HEAD, size=size, bold=True)
    ctx.new_path()
    return w


def scaled(ctx, cx, cy, k):
    ctx.translate(cx, cy)
    ctx.scale(k, k)
    ctx.translate(-cx, -cy)


def src_pill(ctx, s, a=1.0, x=60, y=H - 92):
    if not s or a <= 0:
        return
    ctx.save()
    ctx.select_font_face(HEAD, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(24)
    w = ctx.text_extents(s).x_advance + 36
    rrect(ctx, x, y, w, 46, 23)
    rgba(ctx, WHITE, 0.92 * a)
    ctx.fill_preserve()
    rgba(ctx, INK, 0.85 * a)
    ctx.set_line_width(3)
    ctx.stroke()
    ptext(ctx, s, x + 18, y + 32, 24, GREY, a, "left")
    ctx.restore()


def coin(ctx, cx, cy, r, phase=0.0, a=1.0, face=None, fill=YEL, outline=LW):
    """A gold coin seen edge-on as it spins: width = |cos(phase)|. face: letter shown when it faces us."""
    sx = math.cos(phase)
    ctx.new_path()
    ctx.save()
    ctx.translate(cx, cy)
    ctx.save()
    ctx.scale(max(abs(sx), 0.06), 1)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.restore()
    rgba(ctx, fill, a)
    ctx.fill_preserve()
    rgba(ctx, INK, a)
    ctx.set_line_width(outline)
    ctx.stroke()
    if abs(sx) > 0.35:
        ctx.save()
        ctx.scale(abs(sx), 1)
        ctx.arc(0, 0, r * 0.74, 0, 2 * math.pi)
        ctx.restore()
        rgba(ctx, (0.93, 0.62, 0.10), a)
        ctx.set_line_width(outline * 0.6)
        ctx.stroke()
        if face:
            ctx.save()
            ctx.scale(abs(sx), 1)
            ttext(ctx, face, 0, r * 0.32, size=r * 0.9, fill=(0.93, 0.62, 0.10), a=a, stroke=0)
            ctx.restore()
    ctx.restore()


def blur_lines(ctx, cx, cy, r, a):
    """Little motion marks around a spinning coin."""
    rgba(ctx, INK, a)
    ctx.set_line_width(5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        ctx.move_to(cx + k * (r + 26), cy - r * 0.5)
        ctx.line_to(cx + k * (r + 46), cy - r * 0.6)
        ctx.move_to(cx + k * (r + 30), cy)
        ctx.line_to(cx + k * (r + 56), cy)
        ctx.move_to(cx + k * (r + 26), cy + r * 0.5)
        ctx.line_to(cx + k * (r + 46), cy + r * 0.6)
    ctx.stroke()


def cross(ctx, cx, cy, s, a, col=RED, lw=14):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for c, w in ((INK, lw + 8), (col, lw)):
        rgba(ctx, c, a)
        ctx.set_line_width(w)
        ctx.move_to(cx - s, cy - s)
        ctx.line_to(cx + s, cy + s)
        ctx.move_to(cx + s, cy - s)
        ctx.line_to(cx - s, cy + s)
        ctx.stroke()


def tick(ctx, cx, cy, s, a, col=GREEN, lw=14):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for c, w in ((INK, lw + 8), (col, lw)):
        rgba(ctx, c, a)
        ctx.set_line_width(w)
        ctx.move_to(cx - s, cy)
        ctx.line_to(cx - s * 0.3, cy + s * 0.7)
        ctx.line_to(cx + s, cy - s * 0.8)
        ctx.stroke()


def arrow(ctx, x0, y0, x1, y1, a, col=INK, lw=12, head=34):
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rgba(ctx, col, a)
    ctx.set_line_width(lw)
    ctx.move_to(x0, y0)
    ctx.line_to(x1 - head * 0.6 * math.cos(ang), y1 - head * 0.6 * math.sin(ang))
    ctx.stroke()
    ctx.move_to(x1, y1)
    ctx.line_to(x1 - head * math.cos(ang - 0.5), y1 - head * math.sin(ang - 0.5))
    ctx.line_to(x1 - head * math.cos(ang + 0.5), y1 - head * math.sin(ang + 0.5))
    ctx.close_path()
    ctx.fill()


def laptop(ctx, cx, cy, s, a, screen=SKY):
    w, h = 300 * s, 190 * s
    sticker(ctx, cx - w / 2, cy - h, w, h, (0.75, 0.78, 0.82), a, r=18 * s, shadow=0)
    rrect(ctx, cx - w / 2 + 16 * s, cy - h + 16 * s, w - 32 * s, h - 32 * s, 8 * s)
    rgba(ctx, screen, a)
    ctx.fill()
    sticker(ctx, cx - w * 0.62, cy, w * 1.24, 26 * s, (0.62, 0.65, 0.70), a, r=10 * s, shadow=0)


def qbox(ctx, cx, cy, s, a):
    """The quantum computer as a cartoon: a gold tiered chandelier."""
    for k, (w, y) in enumerate(((220, -150), (180, -95), (140, -45), (100, 0))):
        sticker(ctx, cx - w * s / 2, cy + y * s, w * s, 40 * s, YEL, a, r=12 * s, shadow=0, outline=5)
    rgba(ctx, INK, a)
    ctx.set_line_width(5)
    ctx.move_to(cx, cy - 150 * s)
    ctx.line_to(cx, cy - 210 * s)
    ctx.stroke()


# =========================================================================================================
_IMG = {}


def _img(name):
    if name not in _IMG:
        path = os.path.join(ILL_DIR, name + ".jpg")
        try:
            from PIL import Image
            im = Image.open(path).convert("RGB").resize((W + 160, int((W + 160) * 9 / 16)), Image.LANCZOS)
            import numpy as np
            arr = np.asarray(im)
            bgra = np.empty((im.height, im.width, 4), np.uint8)
            bgra[..., 0], bgra[..., 1], bgra[..., 2], bgra[..., 3] = arr[..., 2], arr[..., 1], arr[..., 0], 255
            buf = bytearray(bgra.tobytes())
            surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, im.width, im.height)
            _IMG[name] = (surf, buf)
        except Exception:
            _IMG[name] = None
    return _IMG[name][0] if _IMG[name] else None


def toon_img(ctx, t, d, name, move="in", tag=None, tag_col=YEL, source=None, tag_at=0.35):
    surf = _img(name)
    a = fade_io(t, d, 0.12, 0.12)
    if surf is None:
        ptext(ctx, f"[{name}]", W / 2, H / 2, 40, RED, a)
        return
    u = ease_in_out(clamp(t / max(d, 0.1)))
    k_in = 1.0 + 0.035 * (1 - pop(t, 0, 0.45))
    zoom = {"in": 1.0 + 0.06 * u, "out": 1.06 - 0.06 * u}.get(move, 1.03)
    dx = {"left": 60 * (0.5 - u), "right": -60 * (0.5 - u)}.get(move, 0)
    sw, sh = surf.get_width(), surf.get_height()
    ctx.save()
    ctx.translate(W / 2 + dx, H / 2 + 4 * math.sin(t * 1.6))
    ctx.scale(zoom * k_in * W / (sw - 160), zoom * k_in * W / (sw - 160))
    ctx.translate(-sw / 2, -sh / 2)
    ctx.set_source_surface(surf, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(a)
    ctx.restore()
    if tag:
        k = pop(t, tag_at, 0.4)
        if k > 0:
            ctx.save()
            ctx.select_font_face(HEAD, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            ctx.set_font_size(58)
            w = ctx.text_extents(tag).x_advance + 70
            cx, cy = W / 2, H - 150
            scaled(ctx, cx, cy, k)
            ctx.translate(cx, cy)
            ctx.rotate(-0.025)
            ctx.translate(-cx, -cy)
            sticker(ctx, cx - w / 2, cy - 55, w, 100, tag_col, a)
            ptext(ctx, tag, cx, cy + 20, 58, INK, a)
            ctx.restore()
    src_pill(ctx, source, a * prog(t, 0.5, 0.4))


def title_toon(ctx, t, d, title="QUANTUM COMPUTERS", sub="…and your Bitcoin"):
    a = fade_io(t, d, 0.2, 0.4)
    coin(ctx, W / 2, 300, 110, t * 5.0, a * pop(t, 0.0, 0.5), face="?")
    blur_lines(ctx, W / 2, 300, 110, a * 0.6)
    k = pop(t, 0.35, 0.5)
    ctx.save()
    scaled(ctx, W / 2, 600, k)
    ttext(ctx, title, W / 2, 620, 130, AMBER, a, stroke=16)
    ctx.restore()
    k2 = pop(t, 0.9, 0.45)
    if k2 > 0:
        ctx.save()
        scaled(ctx, W / 2, 760, k2)
        w = text_width(ctx, sub, HEAD, 60) + 80
        sticker(ctx, W / 2 - w / 2, 705, w, 100, TEAL, a)
        ptext(ctx, sub, W / 2, 775, 60, WHITE, a)
        ctx.restore()
    ptext(ctx, "SIPHON FILES · EXPLAINED", W / 2, 960, 30, GREY, a * prog(t, 1.3, 0.5))


def narrator_card(ctx, t, d):
    a = fade_io(t, d, 0.2, 0.3)
    k = pop(t, 0.0, 0.45)
    ctx.save()
    scaled(ctx, W / 2, 460, k)
    sticker(ctx, 460, 320, 1000, 260, WHITE, a, r=40, shadow=14)
    # a little speech bubble = the voice
    sticker(ctx, 520, 370, 160, 120, AMBER, a, r=50, shadow=0)
    ctx.move_to(560, 480)
    ctx.line_to(540, 530)
    ctx.line_to(610, 486)
    rgba(ctx, AMBER, a)
    ctx.fill_preserve()
    rgba(ctx, INK, a)
    ctx.set_line_width(LW)
    ctx.stroke()
    for i, hh in enumerate((26, 48, 34)):
        rgba(ctx, WHITE, a)
        rrect(ctx, 565 + i * 26, 430 - hh / 2, 14, hh, 7)
        ctx.fill()
    ptext(ctx, "THOMAS ARCHER", 720, 445, 72, INK, a, "left")
    ptext(ctx, "AI NARRATOR · VOICE ONLY", 722, 510, 34, GREY, a, "left")
    ctx.restore()
    k2 = pop(t, max(d * 0.45, 1.2), 0.45)
    if k2 > 0:
        ctx.save()
        scaled(ctx, W / 2, 720, k2)
        ctx.translate(W / 2, 720)
        ctx.rotate(0.03)
        ctx.translate(-W / 2, -720)
        sticker(ctx, 610, 660, 700, 110, YEL, a)
        ptext(ctx, "AS OF DECEMBER 2026", W / 2, 735, 52, INK, a)
        ctx.restore()


CH_STYLE = [(TEAL, "left"), (AMBER, "right"), (SKY, "center"), (PINK, "left"), (YEL, "right"), (GREEN, "center"),
            (NAVY, "left"), (RED, "right"), (TEAL, "center"), (AMBER, "left"), (SKY, "right"), (PINK, "center")]


def chapter_toon(ctx, t, d, n, title, kicker=None):
    col, lay = CH_STYLE[(n - 1) % len(CH_STYLE)]
    a = fade_io(t, d, 0.15, 0.25)
    slide = ease_out(prog(t, 0, 0.45))
    # coloured band
    ctx.save()
    bx = {"left": -W * (1 - slide), "right": W * (1 - slide), "center": 0}[lay]
    by = 0 if lay != "center" else H * (1 - slide)
    rgba(ctx, col, a)
    ctx.rectangle(bx, 300 + by, W, 480)
    ctx.fill()
    rgba(ctx, INK, a)
    ctx.set_line_width(LW)
    ctx.move_to(bx, 300 + by)
    ctx.line_to(bx + W, 300 + by)
    ctx.move_to(bx, 780 + by)
    ctx.line_to(bx + W, 780 + by)
    ctx.stroke()
    ctx.restore()
    fill = WHITE if col in (NAVY, RED, TEAL, GREEN) else INK
    cx = {"left": 380, "right": W - 380, "center": W / 2}[lay]
    k = pop(t, 0.25, 0.45)
    ctx.save()
    if lay == "center":
        scaled(ctx, W / 2, 440, k)
        coin(ctx, W / 2, 440, 90, t * 4, a, face=str(n))
        ttext(ctx, title, W / 2, 680, 110, WHITE, a, stroke=14)
    else:
        scaled(ctx, cx, 540, k)
        coin(ctx, cx, 540, 130, t * 4, a, face=str(n))
        tx = 640 if lay == "left" else W - 640
        al = "left" if lay == "left" else "right"
        ttext(ctx, title, tx, 590, 120, WHITE, a, align=al, stroke=14)
        if kicker:
            ptext(ctx, kicker, tx, 680, 36, fill, a * prog(t, 0.6, 0.4), al)
    ctx.restore()


def coin_question(ctx, t, d):
    a = fade_io(t, d, 0.2, 0.25)
    cy = 470 - 40 * abs(math.sin(t * 1.3))
    coin(ctx, W / 2, cy, 190, t * 6.5, a * pop(t, 0, 0.4))
    blur_lines(ctx, W / 2, cy, 190, a * 0.7)
    for k, (s, x, col) in enumerate((("HEADS?", 430, TEAL), ("TAILS?", W - 430, PINK))):
        kk = pop(t, 0.5 + 0.4 * k, 0.4)
        if kk > 0:
            ctx.save()
            scaled(ctx, x, 480, kk)
            ttext(ctx, s, x, 500, 96, col, a, stroke=12)
            ctx.restore()
    rgba(ctx, INK, a * 0.15)
    ctx.save()
    ctx.translate(W / 2, 860)
    ctx.scale(1, 0.18)
    ctx.arc(0, 0, 170, 0, 2 * math.pi)
    ctx.restore()
    ctx.fill()


def bits_row(ctx, t, d, at2=None):
    a = fade_io(t, d, 0.2, 0.25)
    n = 10
    x0 = W / 2 - n * 150 / 2 + 15
    speed = 1.2 if at2 is None or t < at2 else 9.0
    for i in range(n):
        k = pop(t, 0.06 * i, 0.35)
        if k <= 0:
            continue
        on = int((t * speed + i * 0.37 + (i * i) % 3 * 0.21) % 2) == 1
        cx = x0 + i * 150 + 60
        ctx.save()
        scaled(ctx, cx, 450, k)
        sticker(ctx, cx - 50, 330, 100, 220, WHITE, a, r=24, shadow=8)
        ky = 360 if on else 450
        sticker(ctx, cx - 34, ky, 68, 70, GREEN if on else (0.8, 0.8, 0.8), a, r=16, shadow=0, outline=5)
        ptext(ctx, "1" if on else "0", cx, 640, 74, INK, a)
        ctx.restore()
    ptext(ctx, "OFF = 0     ON = 1     ONE SWITCH = ONE BIT", W / 2, 820, 46, INK, a * prog(t, 0.7, 0.4))
    if at2 is not None:
        kk = pop(t, at2, 0.4)
        if kk > 0:
            ctx.save()
            scaled(ctx, W / 2, 930, kk)
            sticker(ctx, W / 2 - 420, 885, 840, 90, YEL, a)
            ptext(ctx, "BILLIONS OF FLIPS A SECOND", W / 2, 948, 46, INK, a)
            ctx.restore()


def coin_spin(ctx, t, d, spin_at=1.0, blend_at=None):
    a = fade_io(t, d, 0.2, 0.3)
    lift = ease_in_out(prog(t, spin_at - 0.4, 0.6))
    cy = 620 - 220 * lift
    spinning = t >= spin_at
    ph = (t - spin_at) * 7 if spinning else 0.0
    face = None if spinning else ("H" if int(t * 1.4) % 2 == 0 else "T")
    coin(ctx, W / 2, cy, 170, ph, a, face=face)
    if spinning:
        blur_lines(ctx, W / 2, cy, 170, a * 0.7)
    lbl = "BIT: HEADS OR TAILS" if not spinning else "QUBIT: THE SPINNING COIN"
    ttext(ctx, lbl, W / 2, 870, 80, TEAL if spinning else WHITE, a, stroke=12)
    if blend_at is not None:
        kk = pop(t, blend_at, 0.4)
        if kk > 0:
            for k, (s, x, col) in enumerate((("HEADS", 470, TEAL), ("TAILS", W - 470, PINK))):
                ctx.save()
                scaled(ctx, x, 380, kk)
                sticker(ctx, x - 150, 330, 300, 100, col, a)
                ptext(ctx, s + " %", x, 400, 50, INK, a)
                ctx.restore()
            ptext(ctx, "A BLEND OF BOTH = SUPERPOSITION", W / 2, 980, 44, INK, a * prog(t, blend_at + 0.5, 0.4))


def doubling(ctx, t, d, at=(0.3, 1.6, 2.9), big_at=None, source=None):
    a = fade_io(t, d, 0.2, 0.3)
    cols = [(1, "2"), (2, "4"), (3, "8")]
    for k, (n, out) in enumerate(cols):
        kk = pop(t, at[k], 0.4)
        if kk <= 0:
            continue
        cx = 360 + k * 420
        ctx.save()
        scaled(ctx, cx, 420, kk)
        sticker(ctx, cx - 170, 220, 340, 420, WHITE, a, r=30)
        for i in range(n):
            coin(ctx, cx - (n - 1) * 55 + i * 110, 360, 48, t * 6 + i, a)
        ptext(ctx, f"{n} COIN{'S' if n > 1 else ''}", cx, 480, 40, GREY, a)
        ptext(ctx, out, cx, 600, 110, AMBER, a)
        ctx.restore()
    if big_at is not None:
        kk = pop(t, big_at, 0.45)
        if kk > 0:
            ctx.save()
            scaled(ctx, 1640, 430, kk)
            sticker(ctx, 1450, 200, 380, 480, YEL, a, r=30)
            ptext(ctx, "300 COINS", 1640, 290, 48, INK, a)
            power(ctx, "2", "300", 1640, 410, 100, INK, a)
            power(ctx, "~10", "90", 1640, 520, 70, RED, a)
            power(ctx, "atoms: ~10", "80", 1640, 620, 40, GREY, a)
            ctx.restore()
    ptext(ctx, "EVERY COIN YOU ADD DOUBLES IT", W / 2, 820, 54, INK, a * prog(t, at[1] + 0.3, 0.4))
    src_pill(ctx, source, a)


def collapse(ctx, t, d, fall_at=0.8):
    a = fade_io(t, d, 0.2, 0.3)
    falling = t >= fall_at
    u = ease_in_out(prog(t, fall_at, 0.5))
    cy = 380 + 300 * u
    if not falling:
        coin(ctx, W / 2, cy, 160, t * 7, a)
        blur_lines(ctx, W / 2, cy, 160, a * 0.7)
        ttext(ctx, "LOOK…", W / 2, 900, 90, YEL, a, stroke=12)
    else:
        sq = 1 - 0.75 * u
        ctx.save()
        ctx.translate(W / 2, cy)
        ctx.scale(1, max(sq, 0.25))
        ctx.translate(-W / 2, -cy)
        coin(ctx, W / 2, cy, 160, 0, a)
        ctx.restore()
        kk = pop(t, fall_at + 0.45, 0.45)
        if kk > 0:
            for k, (s, x) in enumerate((("0", 600), ("1", W - 600))):
                lit = k == 1
                ctx.save()
                scaled(ctx, x, 420, kk)
                sticker(ctx, x - 110, 300, 220, 220, GREEN if lit else WHITE, a * (1 if lit else 0.5))
                ptext(ctx, s, x, 460, 140, INK, a * (1 if lit else 0.5))
                ctx.restore()
            ttext(ctx, "THE BLEND IS GONE", W / 2, 920, 84, PINK, a * prog(t, fall_at + 0.8, 0.4), stroke=12)


def memory_compare(ctx, t, d, at2=1.6):
    a = fade_io(t, d, 0.2, 0.3)
    k = pop(t, 0, 0.4)
    ctx.save()
    scaled(ctx, 500, 500, k)
    laptop(ctx, 500, 560, 1.9, a, screen=WHITE)
    for r in range(4):
        for c in range(6):
            col = [TEAL, YEL, PINK, SKY][(r + c) % 4]
            rgba(ctx, col, a)
            rrect(ctx, 263 + c * 80, 250 + r * 62, 66, 48, 8)
            ctx.fill()
    ptext(ctx, "YOUR LAPTOP", 500, 720, 50, INK, a)
    ptext(ctx, "reads everything, any time", 500, 780, 36, GREY, a)
    ctx.restore()
    k2 = pop(t, at2, 0.4)
    if k2 > 0:
        ctx.save()
        scaled(ctx, 1420, 500, k2)
        sticker(ctx, 1190, 220, 460, 380, WHITE, a, r=30)
        for r in range(4):
            for c in range(6):
                one = (r, c) == (2, 3)
                rgba(ctx, AMBER if one else (0.85, 0.85, 0.85), a * (1 if one else 0.35))
                rrect(ctx, 1213 + c * 70, 250 + r * 82, 56, 60, 8)
                ctx.fill()
        ptext(ctx, "QUANTUM", 1420, 720, 50, INK, a)
        ptext(ctx, "one result, the rest is lost", 1420, 780, 36, GREY, a)
        ctx.restore()


def two_tricks(ctx, t, d):
    a = fade_io(t, d, 0.2, 0.3)
    ttext(ctx, "TWO MORE TRICKS", W / 2, 270, 100, YEL, a * pop(t, 0, 0.4), stroke=14)
    for k, (s, col, x) in enumerate((("ENTANGLEMENT", TEAL, 560), ("INTERFERENCE", PINK, W - 560))):
        kk = pop(t, 0.6 + 0.5 * k, 0.45)
        if kk <= 0:
            continue
        ctx.save()
        scaled(ctx, x, 560, kk)
        ctx.translate(x, 560)
        ctx.rotate(-0.04 if k == 0 else 0.04)
        ctx.translate(-x, -560)
        sticker(ctx, x - 330, 430, 660, 260, col, a, r=36, shadow=14)
        coin(ctx, x - 230, 560, 60, 0, a, face=str(k + 1))
        ptext(ctx, s, x + 60, 580, 56, INK if col != TEAL else WHITE, a)
        ctx.restore()


def entangled(ctx, t, d, land_at=2.5):
    a = fade_io(t, d, 0.2, 0.3)
    sep = ease_in_out(prog(t, 0.4, 1.6))
    x1, x2 = W / 2 - 160 - 450 * sep, W / 2 + 160 + 450 * sep
    cy = 470
    landed = t >= land_at
    # the link
    rgba(ctx, TEAL, a)
    ctx.set_line_width(10)
    ctx.set_dash([24, 16], -t * 60)
    ctx.move_to(x1, cy)
    for i in range(1, 41):
        x = x1 + (x2 - x1) * i / 40
        ctx.line_to(x, cy + 26 * math.sin(i * 0.9 + t * 5))
    ctx.stroke()
    ctx.set_dash([])
    coin(ctx, x1, cy, 120, 0 if landed else t * 7, a, face="H" if landed else None)
    k2 = pop(t, land_at + 0.6, 0.4)
    coin(ctx, x2, cy, 120, 0 if k2 > 0 else t * 7 + 1, a, face="T" if k2 > 0 else None)
    if not landed:
        blur_lines(ctx, x1, cy, 120, a * 0.6)
    if k2 <= 0:
        blur_lines(ctx, x2, cy, 120, a * 0.6)
    if landed:
        ptext(ctx, "LANDS HEADS", x1, 690, 48, INK, a * prog(t, land_at, 0.3))
    if k2 > 0:
        ctx.save()
        scaled(ctx, x2, 680, k2)
        ptext(ctx, "…SO YOU KNOW THIS ONE", x2, 690, 48, RED, a)
        ctx.restore()
    ttext(ctx, "ENTANGLED", W / 2, 920, 90, TEAL, a * pop(t, 0.2, 0.4), stroke=12)


def _wave(ctx, x0, x1, y, amp, ph, a, col, lw=10, wl=260):
    rgba(ctx, col, a)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(0, 121):
        x = x0 + (x1 - x0) * i / 120
        yy = y - amp * math.sin(2 * math.pi * (x - x0) / wl + ph)
        (ctx.move_to if i == 0 else ctx.line_to)(x, yy)
    ctx.stroke()


def waves(ctx, t, d, at2=2.0):
    a = fade_io(t, d, 0.2, 0.3)
    ph = t * 2.4
    k1 = pop(t, 0, 0.4)
    sticker(ctx, 120, 120, 1680, 380, WHITE, a * clamp(k1 * 2), r=30)
    _wave(ctx, 200, 900, 300, 50, ph, a * 0.7, TEAL, 8)
    _wave(ctx, 200, 900, 300, 50, ph, a * 0.7, SKY, 8)
    ptext(ctx, "+", 980, 320, 80, INK, a)
    _wave(ctx, 1080, 1720, 300, 100 * ease_out(prog(t, 0.6, 0.6)), ph, a, TEAL, 12)
    ptext(ctx, "CREST + CREST = TALLER", W / 2, 470, 44, INK, a * prog(t, 0.6, 0.4))
    k2 = pop(t, at2, 0.4)
    if k2 > 0:
        sticker(ctx, 120, 560, 1680, 380, WHITE, a * clamp(k2 * 2), r=30)
        _wave(ctx, 200, 900, 740, 50, ph, a * 0.7, TEAL, 8)
        _wave(ctx, 200, 900, 740, 50, ph + math.pi, a * 0.7, PINK, 8)
        ptext(ctx, "+", 980, 760, 80, INK, a)
        _wave(ctx, 1080, 1720, 740, 50 * (1 - ease_out(prog(t, at2 + 0.6, 0.8))), ph, a, PINK, 12)
        ptext(ctx, "CREST + TROUGH = FLAT", W / 2, 910, 44, INK, a * prog(t, at2 + 0.6, 0.4))


def odds_bars(ctx, t, d, cancel_at=1.2):
    a = fade_io(t, d, 0.2, 0.3)
    labels = "ABCDEFGH"
    right = 5
    u = ease_in_out(prog(t, cancel_at, 2.0))
    base = 640
    for i, ch in enumerate(labels):
        kk = pop(t, 0.05 * i, 0.35)
        if kk <= 0:
            continue
        h0 = 120
        h = h0 * (1 - u) + (520 if i == right else 14) * u
        x = 300 + i * 175
        ctx.save()
        scaled(ctx, x + 60, base, kk)
        sticker(ctx, x, base - h, 120, h, GREEN if (i == right and u > 0.3) else SKY, a, r=16, shadow=8)
        ptext(ctx, ch, x + 60, base + 70, 54, INK, a)
        ctx.restore()
    ptext(ctx, "CHANCE OF EACH ANSWER", W / 2, 140, 44, GREY, a)
    ttext(ctx, "WRONG ANSWERS CANCEL · THE RIGHT ONE ADDS UP", W / 2, 900, 64, YEL, a * prog(t, cancel_at + 0.4, 0.4),
          stroke=10)


def honest_card(ctx, t, d, at2=1.4):
    a = fade_io(t, d, 0.2, 0.3)
    k = pop(t, 0, 0.4)
    ctx.save()
    scaled(ctx, W / 2, 330, k)
    sticker(ctx, 320, 230, 1280, 200, WHITE, a * 0.8)
    ptext(ctx, "Tries every answer at once", W / 2, 355, 66, GREY, a)
    ctx.restore()
    if t > 0.6:
        rgba(ctx, RED, a * ease_out(prog(t, 0.6, 0.4)))
        ctx.set_line_width(14)
        ctx.move_to(380, 335)
        ctx.line_to(380 + 1160 * ease_out(prog(t, 0.6, 0.4)), 335)
        ctx.stroke()
    k2 = pop(t, at2, 0.45)
    if k2 > 0:
        ctx.save()
        scaled(ctx, W / 2, 640, k2)
        ctx.translate(W / 2, 640)
        ctx.rotate(-0.02)
        ctx.translate(-W / 2, -640)
        sticker(ctx, 260, 520, 1400, 240, GREEN, a, r=36, shadow=14)
        ptext(ctx, "Arranges the odds so the right one wins", W / 2, 660, 64, WHITE, a)
        ctx.restore()
        tick(ctx, 250, 520, 50, a * k2)


def pattern_card(ctx, t, d):
    a = fade_io(t, d, 0.2, 0.3)
    n = 9
    reveal = ease_in_out(prog(t, 1.0, 1.2))
    for r in range(5):
        for c in range(n):
            hid = (c + r * 2) % 4 == 0
            x, y = 520 + c * 100, 220 + r * 100
            kk = pop(t, 0.02 * (r * n + c), 0.3)
            if kk <= 0:
                continue
            col = AMBER if (hid and reveal > 0.2) else WHITE
            ctx.save()
            scaled(ctx, x + 40, y + 40, kk * (1 + 0.15 * reveal * hid))
            sticker(ctx, x, y, 80, 80, col, a, r=14, shadow=5, outline=4)
            ctx.restore()
    ttext(ctx, "ONLY PROBLEMS WITH A HIDDEN PATTERN", W / 2, 860, 70, TEAL, a * prog(t, 0.6, 0.4), stroke=10)


def scoreboard(ctx, t, d, rows, source=None):
    """rows: [(at, task, winner 'L'|'Q'|'Q~', note)]"""
    a = fade_io(t, d, 0.2, 0.3)
    k = pop(t, 0, 0.4)
    ctx.save()
    scaled(ctx, W / 2, 200, k)
    sticker(ctx, 240, 120, 1440, 120, YEL, a, r=30)
    ptext(ctx, "LAPTOP", 1240, 200, 48, INK, a)
    ptext(ctx, "QUANTUM", 1500, 200, 48, INK, a)
    ptext(ctx, "THE SCOREBOARD", 300, 200, 48, INK, a, "left")
    ctx.restore()
    for i, (at, task, win, note) in enumerate(rows):
        kk = pop(t, at, 0.4)
        if kk <= 0:
            continue
        y = 290 + i * 165
        ctx.save()
        scaled(ctx, W / 2, y + 60, kk)
        sticker(ctx, 240, y, 1440, 130, WHITE, a, r=24, shadow=8)
        ptext(ctx, task, 290, y + 62, 44, INK, a, "left")
        if note:
            ptext(ctx, note, 290, y + 108, 30, GREY, a, "left")
        if win == "L":
            tick(ctx, 1240, y + 65, 30, a, lw=10)
            cross(ctx, 1500, y + 65, 24, a, lw=8)
        elif win == "Q~":
            tick(ctx, 1500, y + 65, 20, a, lw=8)
            ptext(ctx, "a little", 1560, y + 75, 28, GREY, a, "left")
        else:
            cross(ctx, 1240, y + 65, 24, a, lw=8)
            tick(ctx, 1500, y + 65, 30, a, col=GREEN if win == "Q" else RED, lw=10)
        ctx.restore()
    src_pill(ctx, source, a)


def thermo(ctx, t, d, marks):
    """marks: [(at, label, kelvin, colour)] on a log scale down to 0.01 K."""
    a = fade_io(t, d, 0.2, 0.3)
    x, y0, y1 = 700, 160, 900
    k = pop(t, 0, 0.4)
    ctx.save()
    scaled(ctx, x, 540, k)
    sticker(ctx, x - 50, y0, 100, y1 - y0, WHITE, a, r=50)
    ctx.new_path()
    ctx.arc(x, y1 + 30, 80, 0, 2 * math.pi)
    rgba(ctx, SKY, a)
    ctx.fill_preserve()
    rgba(ctx, INK, a)
    ctx.set_line_width(LW)
    ctx.stroke()
    ctx.restore()

    def ky(kel):
        lo, hi = math.log10(0.01), math.log10(300)
        return y1 - 20 - (math.log10(kel) - lo) / (hi - lo) * (y1 - y0 - 60)
    for i, (at, label, kel, col) in enumerate(marks):
        kk = pop(t, at, 0.4)
        if kk <= 0:
            continue
        yy = ky(kel)
        ctx.save()
        scaled(ctx, x + 90, yy, kk)
        rgba(ctx, INK, a)
        ctx.set_line_width(6)
        ctx.move_to(x + 50, yy)
        ctx.line_to(x + 110, yy)
        ctx.stroke()
        w = text_width(ctx, label, HEAD, 44) + 60
        sticker(ctx, x + 120, yy - 44, w, 88, col, a, r=24, shadow=8)
        ptext(ctx, label, x + 150, yy + 15, 44, INK, a, "left")
        ctx.restore()
    ptext(ctx, "TEMPERATURE · KELVIN · LOG SCALE", 1820, 1010, 28, GREY, a, "right")


def logical_group(ctx, t, d, merge_at=1.2):
    a = fade_io(t, d, 0.2, 0.3)
    u = ease_in_out(prog(t, merge_at, 1.2))
    pts = [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
    cx, cy = 620, 500
    for i, (px, py) in enumerate(pts):
        kk = pop(t, 0.05 * i, 0.3)
        if kk <= 0:
            continue
        jit = (1 - u) * 14
        x = cx + px * 140 * (1 - u) + jit * math.sin(t * 9 + i)
        y = cy + py * 140 * (1 - u) + jit * math.cos(t * 8 + i * 2)
        coin(ctx, x, y, 50 * kk * (1 - 0.5 * u), t * 8 + i, a * (1 - 0.8 * u), fill=SKY)
    if u > 0.6:
        kk = pop(t, merge_at + 0.9, 0.45)
        coin(ctx, cx, cy, 160 * kk, 0, a, face="1", fill=GREEN)
    arrow(ctx, 900, 500, 1080, 500, a * prog(t, merge_at, 0.4))
    ptext(ctx, "MANY FRAGILE", 1150, 440, 56, GREY, a * prog(t, 0.4, 0.3), "left")
    ptext(ctx, "PHYSICAL QUBITS", 1150, 505, 56, INK, a * prog(t, 0.4, 0.3), "left")
    kk = pop(t, merge_at + 0.8, 0.4)
    if kk > 0:
        ctx.save()
        scaled(ctx, 1400, 640, kk)
        sticker(ctx, 1140, 580, 560, 110, GREEN, a)
        ptext(ctx, "ONE LOGICAL QUBIT", 1420, 652, 50, WHITE, a)
        ctx.restore()


def today_counts(ctx, t, d, source=None):
    a = fade_io(t, d, 0.2, 0.3)
    ptext(ctx, "AS OF DECEMBER 2026 · THE BEST MACHINES", W / 2, 200, 44, GREY, a)
    for k, (num, lab, col, x, at) in enumerate((("~1,000", "PHYSICAL QUBITS", SKY, 560, 0.3),
                                                 ("UP TO ~100", "LOGICAL QUBITS", GREEN, W - 560, 1.4))):
        kk = pop(t, at, 0.45)
        if kk <= 0:
            continue
        ctx.save()
        scaled(ctx, x, 560, kk)
        sticker(ctx, x - 360, 330, 720, 440, col, a, r=40, shadow=16)
        ttext(ctx, num, x, 580, 170 if len(num) < 8 else 120, WHITE, a, stroke=16)
        ptext(ctx, lab, x, 700, 52, INK, a)
        ctx.restore()
    src_pill(ctx, source, a)


def headline_vs(ctx, t, d, stamp_at=None, source=None):
    a = fade_io(t, d, 0.2, 0.3)
    for k, (big, small, col, x, at) in enumerate((("5 MIN", "GOOGLE'S WILLOW CHIP", YEL, 500, 0.0),
                                                  ("10^25 YEARS", "A SUPERCOMPUTER", SKY, W - 500, 0.5))):
        kk = pop(t, at, 0.45)
        if kk <= 0:
            continue
        ctx.save()
        scaled(ctx, x, 480, kk)
        sticker(ctx, x - 380, 280, 760, 380, col, a, r=36, shadow=14)
        if "^" in big:
            b_, e_ = big.split("^")
            e_, rest = e_.split(" ", 1)
            w1 = text_width(ctx, b_, HEAD, 120) + text_width(ctx, e_, HEAD, 64) + text_width(ctx, " " + rest, HEAD, 120)
            x1 = x - w1 / 2
            x1 += ttext(ctx, b_, x1, 500, 120, WHITE, a, "left", stroke=14)
            x1 += ttext(ctx, e_, x1 + 4, 440, 64, WHITE, a, "left", stroke=10) + 4
            ttext(ctx, " " + rest, x1, 500, 120, WHITE, a, "left", stroke=14)
        else:
            ttext(ctx, big, x, 500, 130, WHITE, a, stroke=14)
        ptext(ctx, small, x, 600, 44, INK, a)
        ctx.restore()
    ttext(ctx, "VS", W / 2, 500, 90, RED, a * pop(t, 0.3, 0.3), stroke=12)
    ptext(ctx, "RANDOM CIRCUIT SAMPLING · A BENCHMARK", W / 2, 780, 40, GREY, a * prog(t, 1.0, 0.4))
    if stamp_at is not None:
        kk = pop(t, stamp_at, 0.35)
        if kk > 0:
            ctx.save()
            scaled(ctx, W / 2, 900, 1 + 0.6 * (1 - kk))
            ctx.translate(W / 2, 900)
            ctx.rotate(-0.05)
            ctx.translate(-W / 2, -900)
            rrect(ctx, W / 2 - 520, 840, 1040, 120, 20)
            rgba(ctx, WHITE, a)
            ctx.fill_preserve()
            rgba(ctx, RED, a)
            ctx.set_line_width(10)
            ctx.stroke()
            ptext(ctx, "NO PRACTICAL USE YET · GOOGLE", W / 2, 920, 52, RED, a)
            ctx.restore()
    src_pill(ctx, source, a, y=40)


def key_icon(ctx, cx, cy, s, a, col):
    ctx.new_path()
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    ctx.arc(-60, 0, 46, 0, 2 * math.pi)
    rrect(ctx, -20, -16, 130, 32, 8)
    rrect(ctx, 70, 10, 22, 34, 4)
    rrect(ctx, 40, 10, 18, 26, 4)
    rgba(ctx, col, a)
    ctx.fill_preserve()
    rgba(ctx, INK, a)
    ctx.set_line_width(LW / s)
    ctx.stroke()
    ctx.arc(-60, 0, 16, 0, 2 * math.pi)
    rgba(ctx, WHITE, a)
    ctx.fill()
    ctx.restore()


def key_street(ctx, t, d, back_at=2.0):
    a = fade_io(t, d, 0.2, 0.3)
    for k, (lab, col, x) in enumerate((("PRIVATE KEY", PINK, 420), ("PUBLIC KEY", SKY, W - 420))):
        kk = pop(t, 0.2 * k, 0.4)
        if kk <= 0:
            continue
        ctx.save()
        scaled(ctx, x, 380, kk)
        key_icon(ctx, x, 360, 1.3, a, col)
        ptext(ctx, lab, x, 500, 50, INK, a)
        ctx.restore()
    q = ease_out(prog(t, 0.6, 0.6))
    if q > 0:
        arrow(ctx, 640, 340, 640 + 640 * q, 340, a, GREEN, 16, 44)
        ptext(ctx, "EASY", W / 2, 300, 48, GREEN, a * q)
    kk = pop(t, back_at, 0.4)
    if kk > 0:
        arrow(ctx, W - 640, 640, 640, 640, a * kk, RED, 16, 44)
        cross(ctx, W / 2, 640, 50, a * kk)
        ctx.save()
        scaled(ctx, W / 2, 840, kk)
        sticker(ctx, 260, 770, 1400, 140, WHITE, a)
        ptext(ctx, "Going back: longer than the age of the universe", W / 2, 860, 50, INK, a)
        ctx.restore()


def gap_bars(ctx, t, d, today_at, shrink_at=None, source=None):
    """Log-scale bars: what Google's March 2026 estimate needs vs what exists today."""
    a = fade_io(t, d, 0.2, 0.3)
    lo, hi = 1, 6

    def L(v):
        return (math.log10(v) - lo + 1) / (hi - lo + 1)
    full = 1100
    x0 = 560
    ptext(ctx, "QUBITS NEEDED TO BREAK A BITCOIN KEY (GOOGLE, MARCH 2026) VS TODAY", W / 2, 150, 34, GREY, a)
    rows = [("LOGICAL", 1200, 100, "~1,200", "~100", 300),
            ("PHYSICAL", 500_000, 1000, "under 500,000", "~1,000", 640)]
    for i, (lab, need, now, ns, nows, y) in enumerate(rows):
        kk = pop(t, 0.3 + 0.4 * i, 0.4)
        if kk <= 0:
            continue
        ptext(ctx, lab, x0 - 40, y + 90, 50, INK, a, "right")
        q = ease_out(prog(t, 0.3 + 0.4 * i, 0.8))
        sticker(ctx, x0, y, full * L(need) * q, 90, RED, a, r=20, shadow=8)
        ptext(ctx, "NEEDED: " + ns, x0 + 24, y + 62, 40, WHITE, a * q, "left")
        q2 = ease_out(prog(t, today_at + 0.3 * i, 0.8))
        if q2 > 0:
            sticker(ctx, x0, y + 120, full * L(now) * q2, 90, GREEN, a, r=20, shadow=8)
            ptext(ctx, "TODAY: " + nows, x0 + full * L(now) * q2 + 24, y + 182, 40, INK, a * q2, "left")
    ptext(ctx, "each step on the bar = 10×", W - 120, 1000, 28, GREY, a, "right")
    if shrink_at is not None:
        kk = pop(t, shrink_at, 0.45)
        if kk > 0:
            ctx.save()
            scaled(ctx, 1500, 250, kk)
            ctx.translate(1500, 250)
            ctx.rotate(0.04)
            ctx.translate(-1500, -250)
            sticker(ctx, 1110, 195, 780, 110, YEL, a)
            ptext(ctx, "~20× FEWER PHYSICAL QUBITS", 1500, 268, 44, INK, a)
            ctx.restore()
    src_pill(ctx, source, a)


def fingerprint(ctx, t, d, at2=1.6):
    a = fade_io(t, d, 0.2, 0.3)
    k = pop(t, 0, 0.4)
    ctx.save()
    scaled(ctx, 460, 460, k)
    key_icon(ctx, 460, 460, 1.4, a, SKY)
    ptext(ctx, "YOUR PUBLIC KEY", 460, 620, 44, INK, a)
    ctx.restore()
    q = ease_out(prog(t, 0.6, 0.6))
    arrow(ctx, 700, 460, 700 + 360 * q, 460, a * (q > 0), INK, 12, 36)
    kk = pop(t, 1.0, 0.4)
    if kk > 0:
        ctx.save()
        scaled(ctx, 1420, 460, kk)
        sticker(ctx, 1170, 260, 500, 400, YEL, a, r=40)
        rgba(ctx, INK, a)
        ctx.set_line_width(8)
        for r in range(30, 150, 24):
            ctx.arc(1420, 470, r, math.pi * 1.1, math.pi * 1.9 + 0.3 * math.sin(r))
            ctx.stroke()
        ptext(ctx, "HASH", 1420, 620, 52, INK, a)
        ctx.restore()
    kk = pop(t, at2, 0.4)
    if kk > 0:
        ctx.save()
        scaled(ctx, W / 2, 860, kk)
        sticker(ctx, 300, 790, 1320, 130, WHITE, a)
        ptext(ctx, "Quantum computers can't usefully reverse it", W / 2, 875, 50, INK, a)
        ctx.restore()


def exposed_bar(ctx, t, d, source=None):
    a = fade_io(t, d, 0.2, 0.3)
    x0, y, full = 200, 420, 1520
    k = pop(t, 0, 0.4)
    ptext(ctx, "ALL BITCOIN IN EXISTENCE", x0, y - 40, 44, GREY, a * k, "left")
    sticker(ctx, x0, y, full * clamp(k), 180, WHITE, a, r=30)
    q = ease_out(prog(t, 0.8, 1.0))
    if q > 0:
        sticker(ctx, x0, y, full * 0.333 * q, 180, RED, a, r=30, shadow=0)
        ttext(ctx, "~1/3", x0 + full * 0.166, y + 118, 90, WHITE, a * q, stroke=12)
    kk = pop(t, 1.5, 0.45)
    if kk > 0:
        ctx.save()
        scaled(ctx, W / 2, 790, kk)
        sticker(ctx, 360, 700, 1200, 180, YEL, a, r=36, shadow=14)
        ttext(ctx, "6-7 MILLION BTC", W / 2, 790, 90, WHITE, a, stroke=12)
        ptext(ctx, "public key already visible on the blockchain", W / 2, 855, 36, INK, a)
        ctx.restore()
    src_pill(ctx, source, a)


def race_timeline(ctx, t, d, points, source=None):
    """points: [(at, x_frac, top, bottom, colour)]"""
    a = fade_io(t, d, 0.2, 0.3)
    x0, x1, y = 160, W - 160, 560
    q = ease_out(prog(t, 0, 0.8))
    rgba(ctx, INK, a)
    ctx.set_line_width(14)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y)
    ctx.line_to(x0 + (x1 - x0) * q, y)
    ctx.stroke()
    for i, (at, xf, top, bot, col) in enumerate(points):
        kk = pop(t, at, 0.45)
        if kk <= 0:
            continue
        x = x0 + (x1 - x0) * xf
        up = i % 2 == 0
        ctx.save()
        scaled(ctx, x, y, kk)
        coin(ctx, x, y, 34, 0, a, fill=col)
        cy = y - 200 if up else y + 70
        w = max(text_width(ctx, top, HEAD, 50), text_width(ctx, bot, HEAD, 32)) + 60
        sticker(ctx, x - w / 2, cy, w, 140, col, a, r=24, shadow=8)
        ptext(ctx, top, x, cy + 60, 50, INK, a)
        ptext(ctx, bot, x, cy + 108, 32, INK, a)
        ctx.restore()
    src_pill(ctx, source, a)


def question_card(ctx, t, d):
    a = fade_io(t, d, 0.2, 0.3)
    k = pop(t, 0, 0.45)
    ctx.save()
    scaled(ctx, W / 2, 520, k)
    for i, ln in enumerate(("CAN A QUANTUM COMPUTER", "STEAL YOUR BITCOIN?")):
        ttext(ctx, ln, W / 2, 470 + i * 150, 110, YEL if i else WHITE, a, stroke=14)
    ctx.restore()


def verdict(ctx, t, d, at2):
    a = fade_io(t, d, 0.2, 0.3)
    rows = [(0.0, "TODAY", "NO", GREEN, "No machine is anywhere near big enough"),
            (at2, "ONE DAY", "POSSIBLY", AMBER, "Only exposed coins · only if Bitcoin doesn't upgrade in time")]
    for i, (at, when, ans, col, note) in enumerate(rows):
        kk = pop(t, at, 0.45)
        if kk <= 0:
            continue
        y = 220 + i * 380
        ctx.save()
        scaled(ctx, W / 2, y + 140, kk)
        sticker(ctx, 200, y, 1520, 300, WHITE, a, r=36, shadow=14)
        ptext(ctx, when, 260, y + 100, 56, GREY, a, "left")
        ttext(ctx, ans, 260, y + 215, 120, col, a, "left", stroke=14)
        ptext(ctx, note, 260, y + 272, 34, INK, a, "left")
        ctx.restore()


def still_spinning(ctx, t, d):
    a = fade_io(t, d, 0.2, 0.4)
    cy = 420 + 18 * math.sin(t * 1.5)
    coin(ctx, W / 2, cy, 200, t * 5, a, face="B")
    blur_lines(ctx, W / 2, cy, 200, a * 0.6)
    kk = pop(t, 0.6, 0.45)
    if kk > 0:
        ctx.save()
        scaled(ctx, W / 2, 800, kk)
        sticker(ctx, W / 2 - 400, 740, 800, 120, TEAL, a)
        ptext(ctx, "STILL SPINNING", W / 2, 822, 64, WHITE, a)
        ctx.restore()
    ptext(ctx, "AS OF DECEMBER 2026", W / 2, 960, 34, GREY, a * prog(t, 1.0, 0.4))


def end_toon(ctx, t, d, note="Sources in the description"):
    a = ease_in_out(prog(t, 0, 0.8))
    siphon_mark(ctx, 960, 330, 0.26, a)
    ttext(ctx, "SIPHON FILES", 960, 590, 100, AMBER, a, stroke=12)
    ptext(ctx, "Follow the money. It always leaves a trail.", 960, 680, 44, INK, a * prog(t, 0.6, 0.6))
    ptext(ctx, note, 960, 930, 30, GREY, a * prog(t, 1.0, 0.6))


def ttext_card(ctx, t, d, line):
    a = fade_io(t, d, 0.2, 0.3)
    k = pop(t, 0, 0.4)
    ctx.save()
    scaled(ctx, W / 2, 540, k)
    ttext(ctx, line, W / 2, 570, 100, AMBER, a, stroke=14)
    ctx.restore()
