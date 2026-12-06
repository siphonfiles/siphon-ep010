"""Ep. 010 thumbnails v2: Z-Image flat-cartoon backgrounds (renders:illustrations/run-4) + text drawn in code."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
F = "fonts/Fredoka.ttf"
def font(sz, w=700):
    f = ImageFont.truetype(F, sz)
    try: f.set_variation_by_axes([w, 100])
    except Exception:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
YEL, RED, INK, WHITE = (255, 214, 64), (232, 52, 70), (28, 18, 40), (255, 255, 255)
def big(d, xy, txt, sz, fill=YEL, st=14):
    d.text(xy, txt, font=font(sz), fill=fill, stroke_width=st, stroke_fill=INK)
def band(im, xy, txt, sz, ang=-3):
    f = font(sz); d0 = ImageDraw.Draw(im); l, t, r, b = d0.textbbox((0, 0), txt, font=f)
    w, h = r - l + 56, b - t + 40
    layer = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle((10, 10, w + 8, h + 8), 18, fill=RED, outline=INK, width=8)
    d.text((10 + 28 - l, 10 + 18 - t), txt, font=f, fill=WHITE)
    layer = layer.rotate(ang, expand=True, resample=Image.BICUBIC); im.paste(layer, xy, layer)
def bubble(im, box, lines, sz, ang=0):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle((4, 4, w - 4, h - 4), 26, fill=(226, 232, 240), outline=INK, width=5)
    f = font(sz, 600); y = 20
    for ln in lines:
        d.text((24, y), ln, font=f, fill=INK); y += int(sz * 1.2)
    layer = layer.rotate(ang, expand=True, resample=Image.BICUBIC); im.paste(layer, (x0, y0), layer)
def shade(im, box, a=150):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle(box, fill=(20, 12, 34, a))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(40)))
def load(n): return Image.open(f"{SRC}/{n}.png").convert("RGBA").resize((1280, 720), Image.LANCZOS)

a = load("th_a_hand_phone_bars")
bubble(a, (238, 150, 520, 300), ["Hi David! Golf", "on Saturday?"], 34, ang=8)
shade(a, (560, 420, 1280, 720), 190); d = ImageDraw.Draw(a)
big(d, (600, 392), "DON'T", 150); big(d, (600, 530), "REPLY.", 150)
band(a, (640, 40), "$7.2B SCAM", 64)
a.convert("RGB").save(f"{OUT}/ep010_thumb_v2_A.jpg", quality=93)

b = load("th_b_split_sofa_compound"); d = ImageDraw.Draw(b)
big(d, (40, 6), "DON'T REPLY.", 150)
band(b, (860, 170), "$7.2B SCAM", 58, ang=4)
b.convert("RGB").save(f"{OUT}/ep010_thumb_v2_B.jpg", quality=93)

c = load("th_c_big_phone_shadow")
cov = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(cov).rounded_rectangle((632, 120, 850, 300), 30, fill=(252, 250, 226, 255)); c.alpha_composite(cov)
bubble(c, (630, 130, 852, 262), ["Hi David!", "Golf on", "Saturday?"], 30)
d = ImageDraw.Draw(c)
big(d, (40, 40), "DON'T", 170); big(d, (40, 200), "REPLY.", 170)
band(c, (40, 400), "$7.2B SCAM", 64)
c.convert("RGB").save(f"{OUT}/ep010_thumb_v2_C.jpg", quality=93)
