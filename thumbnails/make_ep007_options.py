"""Ep. 007 thumbnail options, 1280x720, Anton, from the episode illustrations (+ Thomas cut-outs from ep. 006).
Usage: python3 thumbnails/make_ep007_options.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = os.path.join(ROOT, "illustrations", "ep007", "img"); OUT = os.path.join(ROOT, "thumbnails", "ep007")
CUT = os.path.join(ROOT, "presenter", "thumb", "cut"); os.makedirs(OUT, exist_ok=True)
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
W, H = 1280, 720
YEL, RED, WHITE = (242, 194, 48), (235, 45, 40), (255, 255, 255)
f = lambda s: ImageFont.truetype(ANTON, s)
def bg(name, dark=0.8, flip=False, crop=None):
    im = Image.open(f"{IMG}/{name}.jpg").convert("RGB")
    if crop: im = im.crop(crop)
    im = im.resize((W, H), Image.LANCZOS)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(dark)).enhance(1.15).convert("RGBA")
def shade(c, side="left", a=200):
    g = Image.new("L", (W, 1));
    for x in range(W):
        t = x / W if side == "left" else 1 - x / W
        g.putpixel((x, 0), int(a * max(0, 1 - t * 1.6)))
    m = g.resize((W, H)); dark = Image.new("RGBA", (W, H), (0, 0, 0, 255)); dark.putalpha(m); c.alpha_composite(dark)
def text(d, xy, s, size, fill, stroke=8):
    d.text(xy, s, font=f(size), fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
def tag(d, x, y, s, size, bgc, fg=WHITE, pad=14):
    l, t, r, b = d.textbbox((x, y), s, font=f(size)); d.rectangle((l - pad, t - pad // 2, r + pad, b + pad // 2), fill=bgc); d.text((x, y), s, font=f(size), fill=fg)
def thomas(name, h, flip=False):
    im = Image.open(f"{CUT}/thomas_{name}_cut.png").convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox())
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
def glow(c, fg, xy):
    sh = Image.new("RGBA", fg.size, (0, 0, 0, 0)); sh.putalpha(fg.getchannel("A").point(lambda a: min(200, a)))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)), (xy[0] - 6, xy[1] + 6)); c.alpha_composite(fg, xy)

# A: hydraulic press, FORCED TO SELL
c = bg("t6_hydraulic_press", 0.85); shade(c, "left"); d = ImageDraw.Draw(c)
text(d, (44, 40), "BITCOIN", 96, WHITE, 6)
text(d, (38, 140), "FORCED", 200, YEL, 10)
text(d, (44, 375), "TO SELL", 130, WHITE, 8)
tag(d, 60, 585, "$7 BILLION LIQUIDATED", 54, RED)
c.convert("RGB").save(f"{OUT}/ep007_thumb_A_press_forced.jpg", quality=92)

# B: falling dominoes, NOBODY CHOSE
c = bg("t3_dominoes_falling", 0.8, flip=True); shade(c, "left", 220); d = ImageDraw.Draw(c)
text(d, (44, 50), "NOBODY", 170, WHITE, 9)
text(d, (44, 250), "CHOSE", 170, YEL, 9)
text(d, (44, 450), "TO SELL", 120, WHITE, 8)
tag(d, 60, 620, "BITCOIN UNDER $42K", 48, RED)
c.convert("RGB").save(f"{OUT}/ep007_thumb_B_dominoes_nobody_chose.jpg", quality=92)

# C: Thomas (skeptic, flipped) + tow-truck hook, WHO SOLD?
c = bg("c6_tow_truck", 0.7); shade(c, "left", 230)
t = thomas("skeptic", 700, flip=True); glow(c, t, (W - t.width + 30, H - t.height + 10)); d = ImageDraw.Draw(c)
text(d, (40, 40), "WHO", 190, WHITE, 10)
text(d, (40, 250), "SOLD", 190, YEL, 10)
text(d, (44, 460), "BITCOIN?", 120, WHITE, 8)
tag(d, 470, 95, "MARGIN CALL", 50, RED)
c.convert("RGB").save(f"{OUT}/ep007_thumb_C_thomas_who_sold.jpg", quality=92)

# D: cut rope + Thomas stunned, THE FORCED SELLERS
c = bg("b5_rope_cut", 0.75); shade(c, "left", 230)
t = thomas("stunned", 690); glow(c, t, (W - t.width + 40, H - t.height + 10)); d = ImageDraw.Draw(c)
text(d, (40, 30), "BITCOIN", 100, WHITE, 6)
text(d, (36, 135), "CRASH", 200, RED, 10)
text(d, (44, 380), "WASN'T A", 92, WHITE, 7)
text(d, (44, 480), "CHOICE", 130, YEL, 8)
c.convert("RGB").save(f"{OUT}/ep007_thumb_D_thomas_not_a_choice.jpg", quality=92)
print("ok")
