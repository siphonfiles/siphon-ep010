"""Short #1 for ep. 007 (vertical 1080x1920, ~29 s), built for the vertical feed.
Spoken hook in the first second ("Almost nobody in that hour chose to sell."), then the price fall,
the $2.36B liquidation counter and loans / funds / machines. Episode voice takes + own sound.
Usage: python3 shorts/make_short_ep007_a.py <voices_dir> <out.mp4> [still times...]"""
import math, os, subprocess, sys
import numpy as np
from scipy.io import wavfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "sound"))
import heist_tracks as HT  # noqa: E402
import sting_design as SD  # noqa: E402

VOICES, OUT = sys.argv[1], sys.argv[2]
W, H, FPS, SR = 1080, 1920, 30, 44100
BG, PANEL = (15, 16, 17), (24, 25, 27)
YEL, RED, INK, DIM = (242, 194, 48), (232, 72, 72), (242, 242, 240), (140, 140, 136)
BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
IMG = os.path.join(ROOT, "illustrations/ep007/img")

def voice(k):
    sr, a = wavfile.read(os.path.join(VOICES, k + ".wav"))
    a = a.astype(np.float64)
    if a.ndim > 1: a = a.mean(1)
    a /= 32768 if np.max(np.abs(a)) > 2 else 1
    if sr != SR:
        a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
    env = np.abs(a) > 0.004
    i0, i1 = np.argmax(env), len(a) - np.argmax(env[::-1])
    a = a[max(0, i0 - int(0.02 * SR)): min(len(a), i1 + int(0.08 * SR))].copy()
    f = int(0.04 * SR); a[-f:] *= np.linspace(1, 0, f)
    return a

SEQ = [
    ("t4", 0.15, [("ALMOST NOBODY CHOSE TO SELL.", ["NOBODY"])]),
    ("t5", 0.55, [("THEY WERE FORCED.", ["FORCED."])]),
    ("t1", 0.20, [("FRIDAY NIGHT. 4 DECEMBER.", []), ("BITCOIN NEAR $47,500.", ["$47,500."])]),
    ("t2", 0.35, [("35 MINUTES LATER", ["35", "MINUTES"]), ("UNDER $42,000.", ["$42,000."])]),
    ("t3", 0.25, [("IN ONE HOUR, MORE THAN $2 BILLION", ["$2", "BILLION"]), ("OF BETS WERE CLOSED.", ["CLOSED."]),
                  ("NOT BY THE PEOPLE", ["NOT"]), ("WHO MADE THEM.", [])]),
    ("t6", 0.30, [("BY LOANS.", ["LOANS."]), ("BY FUNDS.", ["FUNDS."]), ("BY MACHINES THAT SELL ON THEIR OWN", ["MACHINES"]),
                  ("WHEN A PRICE IS CROSSED.", ["CROSSED."])]),
]
END_DUR = 3.6
T, CAPS, t = {}, [], 0.12
vb = np.zeros(int(60 * SR))
for k, gap, chunks in SEQ:
    a = voice(k)
    vb[int(t * SR): int(t * SR) + len(a)] += a
    d = len(a) / SR; T[k] = (t, t + d)
    quiet = np.convolve((np.abs(a) < 0.006).astype(float), np.ones(int(0.12 * SR)) / int(0.12 * SR), "same") > 0.98
    pauses = [i / SR for i in range(0, len(a), 200) if quiet[i]]
    tot = sum(len(c[0]) for c in chunks); acc = 0; cuts = [0.0]
    for c in chunks[:-1]:
        acc += len(c[0]); g = d * acc / tot
        near = [p for p in pauses if abs(p - g) < 0.45]
        cuts.append(min(near, key=lambda p: abs(p - g)) if near else g)
    cuts.append(d + gap)
    for (txt, hi), c0, c1 in zip(chunks, cuts[:-1], cuts[1:]):
        CAPS.append((t + c0, t + c1, txt, hi))
    t += d + gap
END0 = t; TOTAL = END0 + END_DUR; N = int(TOTAL * SR)
vb = vb[:N]
CH6 = [c for c in CAPS if T["t6"][0] - 0.01 <= c[0] < T["t6"][1]]

music = HT.vault_run(TOTAL + 3)[:N]
duck = np.ones(N) * 0.15; duck[int(END0 * SR):] = 0.40
k_ = int(0.25 * SR); duck = np.convolve(duck, np.ones(k_) / k_, "same")
mix = vb + music * duck
def add(sig, at, g):
    i = int(at * SR); n = min(len(sig), N - i)
    if n > 0: mix[i:i + n] += sig[:n] * g
for at in (T["t5"][1] + 0.03, T["t2"][1] + 0.05, T["t3"][1] + 0.05, END0 + 0.05):
    add(SD.sub_hit(), at, 0.75)
mix[-int(0.5 * SR):] *= np.linspace(1, 0, int(0.5 * SR))
mix /= np.max(np.abs(mix)) + 1e-9
wavfile.write("/tmp/s7_mix.wav", SR, (mix * 0.9 * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/s7_mix.wav", "-af",
                "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "/tmp/s7_audio.wav"], check=True)

# ---------------- picture ----------------
ease = lambda x: 0.0 if x <= 0 else 1.0 if x >= 1 else 1 - (1 - x) ** 3
mixc = lambda a, b, k: tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

PW, PH, PY = 1080, 760, 300
def load_panel(name, fx=0.5):
    im = Image.open(os.path.join(IMG, name)).convert("RGB")
    s = (PH * 1.12) / im.height
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return ImageEnhance.Brightness(im).enhance(1.12), fx
PANELS = {"hook": load_panel("b5_rope_cut.jpg"), "clock": load_panel("t1_clock_night_desk.jpg", 0.45),
          "dom": load_panel("t3_dominoes_falling.jpg"), "press": load_panel("t6_hydraulic_press.jpg")}
def panel_for(t):
    if t < T["t1"][0]: return "hook", 0.0, T["t1"][0]
    if t < T["t3"][0]: return "clock", T["t1"][0], T["t3"][0]
    if t < T["t6"][0]: return "dom", T["t3"][0], T["t6"][0]
    return "press", T["t6"][0], END0

def illus(im, t):
    key, a, b = panel_for(t)
    src, fx = PANELS[key]
    k = (t - a) / max(0.1, b - a)
    z = 1.0 + 0.08 * k
    cw, ch = int(PW / z * src.height / (PH * 1.12) * 1.12 * (PH * 1.12) / src.height), int(PH / z)
    cw = int(PW / z); ch = int(PH / z)
    cx = int((src.width - cw) * fx + (src.width - cw) * 0.04 * (k - 0.5))
    cy = int((src.height - ch) / 2)
    crop = src.crop((max(0, cx), cy, max(0, cx) + cw, cy + ch)).resize((PW, PH), Image.BILINEAR)
    fade = ease((t - a) / 0.25) if a > 0 else 1.0
    if fade < 1: crop = Image.blend(Image.new("RGB", crop.size, BG), crop, fade)
    im.paste(crop, (0, PY))
    g = Image.new("L", (1, 220)); [g.putpixel((0, y), int(255 * (y / 219) ** 1.4)) for y in range(220)]
    im.paste(Image.new("RGB", (PW, 220), BG), (0, PY + PH - 220), g.resize((PW, 220)))
    g2 = Image.new("L", (1, 120)); [g2.putpixel((0, y), int(255 * (1 - y / 119) ** 1.4)) for y in range(120)]
    im.paste(Image.new("RGB", (PW, 120), BG), (0, PY), g2.resize((PW, 120)))

PRICE0, PRICE1 = 47500, 41700
rng = np.random.default_rng(7)
WALK = np.cumsum(rng.normal(0, 1, 200)); WALK -= np.linspace(WALK[0], WALK[-1], 200)
def price_at(u):                                   # u in 0..1 across the 35 min, ILLUSTRATIVE path
    base = PRICE0 + (PRICE1 - PRICE0) * (u ** 0.85)
    return base + WALK[min(199, int(u * 199))] * 90 * math.sin(math.pi * u)

def caption(im, text, hi, age):
    d = ImageDraw.Draw(im); f = F(BOLD, 70)
    words = text.split(); lines, cur = [], []
    for w in words:
        if cur and d.textlength(" ".join(cur + [w]), font=f) > 940: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    lh, pop = 88, min(1.0, age / 0.1)
    y0 = 1480 - len(lines) * lh // 2
    for i, ln in enumerate(lines):
        ws = [d.textlength(w, font=f) for w in ln]; sp = d.textlength(" ", font=f)
        x = W / 2 - (sum(ws) + sp * (len(ln) - 1)) / 2; y = y0 + i * lh + (1 - pop) * 12
        for w, wd in zip(ln, ws):
            d.text((x, y), w, font=f, fill=YEL if w in hi else INK, stroke_width=7, stroke_fill=(0, 0, 0))
            x += wd + sp

def data_panel(d, t):
    y0 = 1090
    if t < T["t1"][0]:                                   # hook: result first
        a = ease(t / 0.3)
        d.text((W / 2, y0 + 20), "BITCOIN", font=F(SEMI, 40), fill=mixc(BG, DIM, a), anchor="mm")
        d.text((W / 2, y0 + 120), "−12% IN 35 MIN", font=F(ANTON, 130), fill=mixc(BG, RED, a), anchor="mm")
        return "SOURCE: COINDESK · BITSTAMP / COINBASE DATA"
    if t < T["t3"][0]:
        a1, b1 = T["t2"]
        u = 0.0 if t < a1 else min(1.0, (t - a1) / (b1 - a1 - 0.3))
        p = price_at(u); col = mixc(INK, RED, ease(u * 3))
        d.text((W / 2, y0 + 30), f"${p:,.0f}", font=F(ANTON, 150), fill=col, anchor="mm")
        x0, x1, yt, yb = 120, 960, y0 + 130, y0 + 230
        pts = [(x0 + (x1 - x0) * s / 120, yt + (yb - yt) * (PRICE0 - price_at(s / 120)) / (PRICE0 - PRICE1 + 600))
               for s in range(0, int(120 * u) + 1)]
        if len(pts) > 1: d.line(pts, fill=RED, width=6)
        mins = int(35 * u)
        d.text((x1, yb + 30), f"+{mins} MIN", font=F(MONO, 34), fill=DIM, anchor="rm")
        d.text((x0, yb + 30), "PATH ILLUSTRATIVE", font=F(SEMI, 22), fill=(90, 90, 86), anchor="lm")
        return "SOURCE: COINDESK · BITSTAMP / COINBASE DATA"
    if t < T["t6"][0]:
        a, b = T["t3"]
        v = 2.36 * ease((t - a) / (b - a - 1.5))
        d.text((W / 2, y0 + 0), "LIQUIDATED IN ONE HOUR", font=F(SEMI, 38), fill=DIM, anchor="mm")
        d.text((W / 2, y0 + 120), f"${v:.2f}B", font=F(ANTON, 170), fill=YEL, anchor="mm")
        n = int(448 * ease((t - a) / (b - a - 1.5)))
        d.text((W / 2, y0 + 235), f"{n},000 TRADERS", font=F(MONO, 40), fill=INK, anchor="mm")
        return "SOURCE: COINGLASS, 4–5 DEC 2026"
    names = ["LOANS", "FUNDS", "MACHINES"]
    for i, nm in enumerate(names):
        on = len(CH6) > i and t >= CH6[i][0]
        k = ease((t - CH6[i][0]) / 0.25) if len(CH6) > i else 0
        x = 60 + i * 330; w = 300
        d.rounded_rectangle([x, y0 + 40, x + w, y0 + 200], radius=26, fill=mixc(PANEL, YEL, 0.9 * k) if on else PANEL,
                            outline=mixc((50, 50, 50), YEL, k), width=4)
        d.text((x + w / 2, y0 + 120), nm, font=F(ANTON, 72 if nm != "MACHINES" else 62),
               fill=mixc(DIM, (15, 15, 15), k), anchor="mm")
    return "LOANS · ETF OUTFLOWS · LIQUIDATION ENGINES"

def frame(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 48):                              # liquidation lines in the background
        d.line([(0, y), (W, y)], fill=(19, 20, 21))
    illus(im, t); d = ImageDraw.Draw(im)
    s = "BITCOIN CRASH  ·  4 DEC 2026"; f = F(SEMI, 32); tw = d.textlength(s, font=f)
    d.rounded_rectangle([W / 2 - tw / 2 - 26, 200, W / 2 + tw / 2 + 26, 260], radius=30, fill=(8, 8, 9), outline=(70, 60, 20), width=2)
    d.text((W / 2, 230), s, font=f, fill=YEL, anchor="mm")
    src = data_panel(d, t)
    d.text((W / 2, 1745), src, font=F(SEMI, 24), fill=(110, 110, 104), anchor="mm")
    for a, b, txt, hi in CAPS:
        if a <= t < b: caption(im, txt, hi, t - a)
    return im

def end_card(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); a = ease((t - END0) / 0.35)
    c = lambda col: mixc(BG, col, a)
    d.text((W / 2, 600), "WHO WAS", font=F(ANTON, 140), fill=c(INK), anchor="mm")
    d.text((W / 2, 760), "FORCED", font=F(ANTON, 200), fill=c(YEL), anchor="mm")
    d.text((W / 2, 920), "TO SELL?", font=F(ANTON, 140), fill=c(INK), anchor="mm")
    b = ease((t - END0 - 0.8) / 0.4); cb = lambda col: mixc(BG, col, b)
    d.text((W / 2, 1120), "Trump Media · Strategy · Metaplanet", font=F(SEMI, 44), fill=cb(INK), anchor="mm")
    d.text((W / 2, 1185), "the ETFs · the influencers", font=F(SEMI, 44), fill=cb(INK), anchor="mm")
    d.text((W / 2, 1360), "FULL INVESTIGATION  ↓", font=F(ANTON, 76), fill=cb(YEL), anchor="mm")
    d.text((W / 2, 1440), "linked below  ·  data as of 5 Dec 2026", font=F(SEMI, 34), fill=cb(DIM), anchor="mm")
    return im

if len(sys.argv) > 3:
    os.makedirs("/tmp/short7", exist_ok=True)
    for s in sys.argv[3:]:
        tt = float(s); (end_card(tt) if tt >= END0 else frame(tt)).save(f"/tmp/short7/still_{tt:05.2f}.png")
    print({k: (round(a, 2), round(b, 2)) for k, (a, b) in T.items()}, "END0", round(END0, 2), "TOTAL", round(TOTAL, 2)); sys.exit()

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                        "-r", str(FPS), "-i", "-", "-i", "/tmp/s7_audio.wav", "-c:v", "libx264", "-preset", "medium",
                        "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for i in range(int(TOTAL * FPS)):
    tt = i / FPS
    enc.stdin.write((end_card(tt) if tt >= END0 else frame(tt)).tobytes())
enc.stdin.close(); enc.wait()
print("ok", OUT, round(TOTAL, 2))
