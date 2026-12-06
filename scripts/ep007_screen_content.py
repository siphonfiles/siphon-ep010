"""Draw content on the blank laptop screen in t1_clock_night_desk (owner rule: no blank screen).
Original kept as <name>_blank.jpg; re-running starts from it. Usage: python3 scripts/ep007_screen_content.py"""
import os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = os.path.join(ROOT, "illustrations", "ep007", "img")
FB = os.path.join(ROOT, "fonts", "NotoSansMono-Bold.ttf")
FR = os.path.join(ROOT, "fonts", "NotoSansMono-Regular.ttf")
YEL = (242, 194, 48); INK = (228, 226, 220); GREY = (120, 124, 130); RED = (255, 77, 61)


def f(s, b=True):
    return ImageFont.truetype(FB if b else FR, s)


def coeffs(dst, src):
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(A, float), np.array(b, float)).tolist()


def chart(w, h):
    im = Image.new("RGB", (w, h), (16, 18, 22)); d = ImageDraw.Draw(im)
    d.text((w * 0.05, h * 0.09), "BTC / USD", font=f(int(h * 0.07)), fill=GREY, anchor="lm")
    d.text((w * 0.05, h * 0.21), "47,512", font=f(int(h * 0.15)), fill=INK, anchor="lm")
    d.text((w * 0.95, h * 0.21), "-4.8%", font=f(int(h * 0.09)), fill=RED, anchor="rm")
    rnd = random.Random(7); pts = []; y = 0.38
    for i in range(60):
        y += rnd.uniform(-0.012, 0.018); pts.append((w * (0.05 + 0.9 * i / 59), h * min(0.86, y)))
    for k in range(5):
        yy = h * (0.36 + 0.13 * k); d.line((w * 0.05, yy, w * 0.95, yy), fill=(34, 36, 40), width=2)
    d.line(pts, fill=YEL, width=max(3, h // 90))
    d.text((w * 0.05, h * 0.94), "FRI 4 DEC · NIGHT · ILLUSTRATIVE", font=f(int(h * 0.05), False), fill=GREY, anchor="lm")
    return im


def main():
    name = "t1_clock_night_desk"
    src = os.path.join(IMG, name + ".jpg"); blank = os.path.join(IMG, name + "_blank.jpg")
    if not os.path.exists(blank):
        Image.open(src).save(blank, quality=95)
    base = Image.open(blank).convert("RGB"); W, H = base.size
    quad = [(741, 595), (958, 595), (984, 740), (755, 743)]
    cw, ch = 640, 440
    flat = chart(cw, ch)
    warped = flat.transform((W, H), Image.PERSPECTIVE, coeffs(quad, [(0, 0), (cw, 0), (cw, ch), (0, ch)]), Image.BICUBIC)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(quad, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    # dim to the room's light so it glows softly rather than pasting flat
    warped = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), warped, 0.78)
    out = Image.composite(warped, base, mask)
    out.save(src, quality=95); print("ok", name)


if __name__ == "__main__":
    main()
