"""Ep. 006 (the AI-cryptography scare, Bitcoin under $42k, 2-5 Dec 2026) sound plan, same engine as ep. 001-005.
No Thomas on screen and no self-introduction in this episode (owner, 5 Dec 2026): the AI voice narrates; i1 and i2 (the Anthropic note) are not
used, the disclosure stays in the description;
and g10 is cut to "This is Siphon Files." (renders:audio/voice_ep006_g10.wav).

Usage: python3 sound/ep006/ep006_mix.py <voice_dir> <out.wav>   (writes <out>.timeline.json too)
"""
import json
import os
import sys

import numpy as np
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import episode_mix as EM  # noqa: E402
from sting_design import SR  # noqa: E402

V = lambda i, p=0.5: [("voice", i), ("pause", p)]
SECTION = 1.2
FADE = ("music", "fade:4.0", -2.8)

P = []
# ---------------- TEASER ----------------
P += [("level", "teaser"), ("music", "full"), ("pause", 1.2)]
P += [("voice", "t1"), ("hit",), ("pause", 0.9)]
P += [("voice", "t2"), ("hit",), ("pause", 0.9), ("card", 1.6)]          # $41,666
P += [("voice", "t3"), ("hit",), ("pause", 0.9)]
P += [("voice", "t4"), ("hit",), ("pause", 0.9)]
P += [("voice", "t5"), ("hit",), ("pause", 0.9)]
P += [("voice", "t6"), ("hit",), ("pause", 0.9)]
P += [("voice", "t7"), ("hit",), ("pause", 0.6)]
P += [("voice", "t8"), ("pause", 0.25), ("hit",), ("music", "fade")]
P += [("pause", 1.4), ("drop",), ("card", 4.6)]                          # title
# ---------------- INTRO (dry) ----------------
P += [("voice", "i3"), ("hit",), ("pause", SECTION + .4)]
# ---------------- ACT 1: EVERY TIME ----------------
P += [("card", 2.4), ("level", "narration"), ("music", "pulse@3")] \
    + V("a1", .6) + V("a2", .6) + V("a3", .6) + [("voice", "a4"), ("hit",), ("pause", .7)] + V("a5", .9) \
    + V("a6", .6) + V("a7", .5) + [("voice", "a8"), ("hit",), ("pause", .8)] \
    + V("a9", .6) + V("a10", .8) + V("a11", .7) + V("a12", .6) + V("a13", .9) \
    + [("voice", "a14")] + [FADE] + [("pause", .8)] + V("a15", .6) + V("a16", .9) \
    + V("a17", .7) + V("a18", .8) + [("voice", "a19"), ("hit",), ("pause", .7)] + V("a20", SECTION)
# ---------------- ACT 2: THE MATHS ----------------
P += [("hit",), ("card", 2.8), ("track", "memory_piano"), ("level", "feature"), ("music", "full@3")] \
    + V("b1", .6) + V("b2", .7) + V("b3", .6) + [("voice", "b4"), ("hit",), ("pause", .8)] \
    + V("b5", .7) + V("b6", .7) + V("b7", .7) + [("voice", "b8"), ("pause", .3), ("card", 2.4)] \
    + V("b9", .7) + [("voice", "b10")] + [FADE] + [("pause", .9)] + [("voice", "b11"), ("hit",), ("pause", SECTION)]
# ---------------- ACT 3: THE WARNING ----------------
P += [("hit",), ("card", 3.0), ("track", "heist"), ("level", "narration"), ("music", "drums@3")] \
    + V("c1", .6) + V("c2", .7) + [("voice", "c3"), ("pause", .3), ("card", 2.2)] + V("c4", .7) + V("c5", .7) \
    + V("c6", .7) + [("voice", "c7"), ("hit",), ("pause", .8)] + V("c8", .8) + [("voice", "c9")] + [FADE] \
    + [("pause", .9)] + [("voice", "c10"), ("hit",), ("pause", SECTION)]
# ---------------- ACT 4: THE SELL-OFF ----------------
P += [("card", 2.4), ("track", "vault_run"), ("level", "key"), ("music", "full@3")] \
    + V("d1", .7) + V("d2", .8) + V("d3", .5) + V("d4", .7) + [("voice", "d5"), ("hit",), ("pause", .9)] + V("d6", .8) \
    + V("d7", .6) + V("d8", .8) + V("d9", .7) + V("d10", .7) + [("voice", "d11")] + [FADE] + [("pause", .9)] \
    + V("d12", .8) + V("d13", SECTION)
# ---------------- ACT 5: FRIDAY ----------------
P += [("hit",), ("card", 3.0)] + V("e1", .7) + [("voice", "e2"), ("hit",), ("pause", .3), ("card", 2.0)] \
    + V("e3", .8) + V("e4", .6) + V("e4b", .8) + [("voice", "e5"), ("hit",), ("pause", .9)] + V("e6", SECTION)
# ---------------- ACT 6: THE FIX ----------------
P += [("card", 2.8), ("track", "memory_piano"), ("level", "feature"), ("music", "full@3")] \
    + V("f1", .7) + V("f2", .8) + V("f3", .8) + V("f4", .7) + V("f5", .8) + [("voice", "f6"), ("hit",), ("pause", .8)] \
    + V("f7", .8) + [("voice", "f8")] + [FADE] + [("pause", .9)] + V("f9", SECTION)
# ---------------- FINALE ----------------
P += [("hit",), ("card", 2.4), ("track", "heist"), ("level", "key"), ("music", "full@3")] \
    + V("g1", .9) + V("g2", .7) + V("g3", .8) + V("g4", .8) + V("g5", .9) + V("g6", .8) + V("g7", 1.0) \
    + V("g8", 1.2) + V("g9", 1.0) + V("g10", 1.2) + [("music", "fade"), ("pause", EM.END_FADE + 0.5)]

PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
