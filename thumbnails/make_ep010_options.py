"""Ep. 010 thumbnails, drawn in code with the same puppets (no generated images).
Usage: python3 thumbnails/make_ep010_options.py   -> thumbnails/ep010/ep010_thumb_{A,B,C}.png (1280x720)"""
import math, os, sys
import cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "graphics", "motion"))
from toon import *  # noqa
from scenes_pb1 import BEN, GRACE, WORKER  # noqa

OUT = os.path.join(HERE, "ep010")
MSG = "Hi David! Are we still on for golf on Saturday?"


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s)
    c.scale(1280 / 1920, 720 / 1080)
    return s, c


def big(c, lines, x, y, size, cols, align="left"):
    for i, (ln, col) in enumerate(zip(lines, cols)):
        text(c, ln, x, y + i * size * 1.02, size, col, 1, align, True, size * 0.12, INK)


def A():
    s, c = surface()
    sky(c, hx("FF5D8F"), hx("8338EC"))
    phone(c, 1440, 560, 1.35, 0.3, chat_screen([(0, "in", MSG)], 5, "+1 (555) 0247", GREY, False), 8)
    BEN.draw(c, dict(x=1060, ground=1160, scale=1.15, mouth="o", mouth_open=0.9, brow=1, look=(1, -0.3), sweat=1), 0.4)
    big(c, ["WRONG", "NUMBER?"], 80, 260, 190, [YELLOW, WHITE])
    rrect(c, 80, 560, 900, 150, 34)
    fill_line(c, RED, 8)
    text(c, "$7.2B CRYPTO SCAM", 530, 662, 80, WHITE)
    s.write_to_png(os.path.join(OUT, "ep010_thumb_A.png"))


def B():
    s, c = surface()
    sky(c, hx("FFD23F"), hx("FB8500"))
    phone(c, 640, 560, 1.4, 0.3, chat_screen([(0, "in", MSG)], 5, "+1 (555) 0247", GREY, False), -6)
    rrect(c, 980, 380, 760, 300, 40)
    fill_line(c, WHITE, 8)
    text(c, "DON'T", 1360, 500, 120, RED)
    text(c, "REPLY.", 1360, 630, 120, INK)
    big(c, ["CRYPTO SCAM"], 1360, 230, 110, [WHITE], "center")
    s.write_to_png(os.path.join(OUT, "ep010_thumb_B.png"))


def C():
    s, c = surface()
    for side, (a, b) in enumerate(((hx("FF70A6"), hx("FFC2D1")), (hx("2B2D42"), hx("4A4E69")))):
        c.save(); c.rectangle(side * 960, -10, 960, 1100); c.clip(); sky(c, a, b); c.restore()
    GRACE.draw(c, dict(x=480, ground=1120, scale=1.2, mouth="smile", mouth_open=0.5, rh=(110, -60)), 0.3)
    WORKER.draw(c, dict(x=1440, ground=1120, scale=1.2, mouth="frown", brow=-1, look=(-0.6, 0.3)), 0.6)
    for b in range(6):
        c.move_to(1000 + b * 160, 0); c.line_to(1000 + b * 160, 1080)
    rgb(c, hx("ADB5BD"), 0.8); c.set_line_width(18); c.stroke()
    text(c, "WHO'S REALLY", 960, 150, 120, WHITE, 1, "center", True, 14, INK)
    text(c, "TEXTING YOU?", 960, 280, 120, YELLOW, 1, "center", True, 14, INK)
    rrect(c, 560, 900, 800, 120, 30); fill_line(c, RED, 8)
    text(c, "CRYPTO SCAM", 960, 985, 80, WHITE)
    s.write_to_png(os.path.join(OUT, "ep010_thumb_C.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    A(); B(); C()
    print("ok")
