"""Ben test clip (5 s): thinks, looks up, raises a palm and asks "Could I try it?" (mouth driven by the voice
envelope b4_env.json, audio starts at frame 45), raises his brows, blinks, then a hand to the chin.
The camera orbits from a 3/4 view toward the front while pushing in. Render: blender.yml mode=clip."""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ben_common as B  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F = 150
A0 = 45
ENV = json.load(open(os.path.join(HERE, "b4_env.json")))["env"]
sc = B.scene(F, bg="CDEBFF")
R = B.build()
B.ground_shadow().data.materials[0] = B.flat("B5D5EE")


def ss(a, b, f):
    u = min(1.0, max(0.0, (f - a) / max(1e-6, b - a)))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def blend(f, keys):
    """keys: [(frame, value)], smoothstep between them"""
    if f <= keys[0][0]:
        return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f <= f1:
            u = ss(f0, f1, f)
            return tuple(lerp(a, b, u) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, u)
    return keys[-1][1]


D = math.radians
for f in range(1, F + 1):
    t = f / 30.0
    # breathing + sway
    B.k(R["spine"], "scale", f, (1, 1, 1 + 0.012 * math.sin(t * 2.6)))
    B.k(R["root"], "rotation_euler", f, (0, 0, D(2.5 * math.sin(t * 0.9))))
    B.k(R["hips"], "location", f, (0, 0, 0.95 + 0.01 * math.sin(t * 2.6)))
    # head: down-left thinking -> up to camera -> tilt, thinking
    hx, hz, hy = blend(f, [(1, (12, 14, 6)), (30, (12, 14, 6)), (44, (-4, 0, 0)), (100, (-4, 0, 0)), (118, (-8, -10, -9)),
                           (150, (-8, -12, -9))])
    B.k(R["head"], "rotation_euler", f, (D(hx), D(hy), D(hz)))
    # eyes look
    px, pz = blend(f, [(1, (-0.03, -0.04)), (30, (-0.03, -0.04)), (42, (0, 0)), (100, (0, 0)), (114, (0.035, 0.05)),
                       (150, (0.035, 0.05))])
    for p in R["pupils"]:
        B.k(p, "location", f, (px, -0.06, pz))
    blink = 1.0
    for b0 in (20, 92, 128):
        if b0 <= f < b0 + 5:
            blink = [0.5, 0.1, 0.1, 0.5, 0.9][f - b0]
    for e in R["eyes"]:
        B.k(e, "scale", f, (1, 1, blink))
    # brows: low (thinking) -> up (question) -> one raised (thinking)
    bl = blend(f, [(1, -0.02), (30, -0.02), (44, 0.06), (90, 0.06), (110, 0.0), (150, 0.0)])
    br = blend(f, [(1, -0.02), (30, -0.02), (44, 0.06), (90, 0.06), (110, 0.07), (150, 0.07)])
    B.k(R["brows"][0], "location", f, (0.18, -0.42, 0.33 + bl))
    B.k(R["brows"][1], "location", f, (-0.18, -0.42, 0.33 + br))
    B.k(R["brows"][0], "rotation_euler", f, (0, D(blend(f, [(1, 10), (30, 10), (44, -6), (150, -6)])), 0))
    B.k(R["brows"][1], "rotation_euler", f, (0, D(blend(f, [(1, -10), (30, -10), (44, 6), (150, 6)])), 0))
    # mouth from the voice envelope
    i = f - A0
    e = ENV[i] if 0 <= i < len(ENV) else 0.0
    e = max(e, ENV[i - 1] * 0.6 if 1 <= i < len(ENV) + 1 else 0.0)
    rest = blend(f, [(1, 0.022), (40, 0.022), (44, 0.03), (100, 0.03), (110, 0.02), (150, 0.02)])
    B.k(R["mouth"], "scale", f, (0.17 - 0.035 * e, 0.1, rest + 0.12 * e))
    # right arm: down -> palm up in front ("could I?") -> hand to chin
    rs = blend(f, [(1, (0, 14, 0)), (28, (0, 14, 0)), (44, (-55, 22, -10)), (96, (-58, 22, -10)), (116, (-62, -12, 22)),
                   (150, (-64, -12, 22))])
    re = blend(f, [(1, (-10, 0, 0)), (28, (-10, 0, 0)), (44, (-62, 0, 0)), (96, (-64, 0, 0)), (116, (-128, 0, 0)),
                   (150, (-130, 0, 0))])
    rh = blend(f, [(1, (0, 0, 0)), (28, (0, 0, 0)), (44, (0, D(-60), 0)), (96, (0, D(-60), 0)), (116, (0, 0, 0)),
                   (150, (0, 0, 0))])
    B.k(R["shoulderR"], "rotation_euler", f, tuple(D(x) for x in rs))
    B.k(R["elbowR"], "rotation_euler", f, tuple(D(x) for x in re))
    B.k(R["handR"], "rotation_euler", f, rh)
    # left arm: relaxed, a small open gesture while asking
    ls = blend(f, [(1, (0, -12, 0)), (36, (0, -12, 0)), (50, (-18, -30, 0)), (92, (-18, -30, 0)), (110, (0, -10, 0)),
                   (150, (0, -10, 0))])
    le = blend(f, [(1, (-8, 0, 0)), (36, (-8, 0, 0)), (50, (-40, 0, 0)), (92, (-40, 0, 0)), (110, (-10, 0, 0)),
                   (150, (-10, 0, 0))])
    B.k(R["shoulderL"], "rotation_euler", f, tuple(D(x) for x in ls))
    B.k(R["elbowL"], "rotation_euler", f, tuple(D(x) for x in le))

cam, tgt = B.camera((0, -8, 1.9), (0, 0, 1.6), lens=50)
for f in range(1, F + 1):
    u = ss(1, F, f)
    ang = D(lerp(-28, 6, u))
    dist = lerp(7.6, 5.4, u)
    B.k(cam, "location", f, (dist * math.sin(ang), -dist * math.cos(ang), lerp(1.95, 2.25, u)))
    B.k(tgt, "location", f, (0, 0, lerp(1.55, 2.05, u)))
