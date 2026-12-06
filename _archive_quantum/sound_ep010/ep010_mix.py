"""Ep. 010 (quantum computers explained, and Bitcoin) sound plan. Flat-cartoon explainer, Thomas's voice only.
A light curious bed (curious_pluck) runs low under the explanations, like the reference explainer channels;
spy_wire under the Bitcoin part, memory_piano for the close. Every stop is a slow fade (house rule).
Usage: python3 sound/ep010/ep010_mix.py <voice_dir> <out.wav>   (writes <out>.timeline.json too)"""
import json, os, sys
import numpy as np
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import episode_mix as EM  # noqa: E402
from sting_design import SR  # noqa: E402

EM.MUSIC_DB["bed"] = -17          # long explanation stretches: present, never in the way
V = lambda i, p=0.45: [("voice", i), ("pause", p)]
H = lambda i, p=0.8: [("voice", i), ("hit",), ("pause", p)]
SEC = 1.0
FADE = ("music", "fade:3.5", -2.2)

def chapter(track, lvl="bed", card=2.2):
    return [("card", card), ("track", track), ("level", lvl), ("music", "full@2.5")]

P = []
# COLD OPEN
P += [("level", "teaser"), ("track", "curious_pluck"), ("music", "full@1.5"), ("pause", 1.0)]
P += V("c1", .9) + V("c2", .6) + V("c3", .7) + H("c4", .8) + V("c5", .6)
P += [("music", "fade:2.5")] + [("pause", .8), ("drop",), ("card", 4.0)]          # title
P += V("c6", SEC)
# MYTH
P += chapter("curious_pluck") + V("m1", .4) + V("m2", .5) + V("m3", .6) + V("m4", .6) + V("m5", SEC)
# BITS
P += chapter("curious_pluck") + V("b1") + V("b2") + V("b3") + V("b4", .6) + V("b5", SEC)
# QUBITS
P += chapter("curious_pluck") + V("q1", .6) + V("q2") + V("q3") + H("q4", .8) + V("q5", .4) + [FADE] + V("q6", SEC)
# MEASUREMENT
P += chapter("curious_pluck") + V("l1", .6) + V("l2") + V("l3") + V("l4") + V("l5", SEC)
# ENTANGLEMENT
P += chapter("curious_pluck") + V("e1", .5) + V("e2") + V("e3") + V("e4", SEC)
# INTERFERENCE
P += chapter("curious_pluck") + V("i1", .5) + V("i2") + V("i3") + V("i4", .6) + H("i5", .7) + V("i6", SEC)
# SCOREBOARD
P += chapter("curious_pluck") + V("s1", .4) + V("s2", .6) + V("s3", .6) + V("s4", .6) + [("voice", "s5")] + [FADE] \
    + [("pause", .7)] + H("s6", SEC)
# HARDWARE
P += chapter("curious_pluck") + V("h1", .5) + V("h2") + V("h3", .6) + V("h4") + V("h5") + H("h6", .7) + V("h7", .5) \
    + V("h8", SEC)
# BITCOIN'S WALL
P += [("hit",)] + chapter("spy_wire", "narration", 2.6) + V("w1", .5) + V("w2") + V("w3", .6) + H("w4", .7) + V("w5", .6) \
    + V("w6", .6) + [("voice", "w7")] + [FADE] + [("pause", SEC)]
# EXPOSED COINS
P += chapter("spy_wire") + V("x1", .5) + V("x2") + V("x3", .6) + V("x4") + H("x5", .7) + V("x6", SEC)
# THE RACE
P += chapter("curious_pluck") + V("r1", .5) + V("r2") + V("r3") + V("r4", .6) + V("r5", .6) + [("voice", "r6")] + [FADE] \
    + [("pause", SEC)]
# CLOSE
P += [("card", 1.6), ("track", "memory_piano"), ("level", "feature"), ("music", "full@3")] \
    + V("z1", .8) + V("z2", .7) + V("z3", .9) + V("z4", .9) + V("z5", 1.1) + V("z6", 1.0) \
    + [("music", "fade"), ("pause", EM.END_FADE + 0.5)]
PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
