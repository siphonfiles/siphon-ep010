"""Ep. 010 line c5 in 3D (9.1 s): "His daughter asks why he seems distracted. Ben doesn't tell her. Grace has said
this is their little secret, until the profits are big enough to surprise everyone."
Ben on the sofa smiling at his phone; his daughter walks in, asks "Dad, you OK?"; he hides the phone behind his back
with a forced smile; the phone keeps glowing pink behind him; a little heart floats up from it.
Render: blender.yml mode=clip"""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toon3d as T  # noqa: E402
from toon3d import blend, D  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F = 274
sc = T.scene(F, bg="FFD6E0")
S = T.setcol()
T.room(S)
T.sofa(S, (0.0, 1.0, 0.0))
lamp = T.lamp(S, (-2.2, 1.6, 0.0))
T.window(S, (1.6, 2.88, 2.4))
T.plant(S, (2.9, 2.2, 0.0))
bpy.ops.mesh.primitive_circle_add(vertices=64, radius=2.2, fill_type="NGON")
rug = bpy.context.active_object
rug.scale = (1.3, 0.6, 1)
T._place(rug, T.flat("8ECAE6"), None, T.noink(), (0.4, -0.2, 0.004))
T.box("table", None, (0.3, -0.75, 0.32), (1.2, 0.55, 0.06), "8D5A3B", S, 0.02)
for sx in (-1, 1):
    for sy in (-1, 1):
        T.box(f"tleg{sx}{sy}", None, (0.3 + 0.5 * sx, -0.75 + 0.2 * sy, 0.15), (0.06, 0.06, 0.3), "6B4226", S, 0.0)
T.box("mug", None, (0.65, -0.72, 0.42), (0.12, 0.12, 0.15), "FFD23F", S, 0.02)

# Ben, sitting
ben = T.Character("ben", loc=(-0.35, 0.78, -0.33), turn=6)
pg = T.phone(ben.col, ben.J["wristR"], (0.0, -0.05, -0.2), "FF70A6", "bphone")
ben.J["wristR"].children[-1]  # noqa: B018  (phone parts parented to the right wrist)
kid = T.Character("daughter", loc=(3.4, 0.05, 0.0), turn=-90)
T.ground_shadow((3.4, 0.05), 0.45)

# heart that floats up from the hidden phone
heart = T.empty("heart", None, (-0.75, 1.2, 1.1), S)
T.ball("h1", heart, (-0.045, 0, 0.03), (0.06, 0.03, 0.06), "FF3D7F", S, 20)
T.ball("h2", heart, (0.045, 0, 0.03), (0.06, 0.03, 0.06), "FF3D7F", S, 20)
bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.085, depth=0.11)
c = bpy.context.active_object
c.rotation_euler = (math.pi, 0, 0)
T._place(c, T.toon("FF3D7F"), heart, S, (0, 0, -0.03))

# speech bubble "Dad, you OK?"
bub = T.empty("bubble", None, (2.2, 0.0, 2.75), S)
T.ball("bub", bub, (0, 0, 0), (0.95, 0.05, 0.38), "FFFFFF", S, 32)
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.12, depth=0.35)
tail = bpy.context.active_object
tail.rotation_euler = (0, D(-150), 0)
T._place(tail, T.flat("FFFFFF"), bub, S, (0.35, 0, -0.4))
txt = bpy.data.curves.new("btxt", "FONT")
txt.body = "Dad, you OK?"
fp = os.path.abspath(os.path.join(HERE, "..", "..", "fonts", "Fredoka.ttf"))
if os.path.exists(fp):
    txt.font = bpy.data.fonts.load(fp)
txt.align_x = "CENTER"
txt.align_y = "CENTER"
txt.size = 0.28
to = bpy.data.objects.new("btxt", txt)
T._place(to, T.flat("1B1A2E"), bub, T.noink(), (0, -0.07, 0), smooth=False)
to.rotation_euler = (D(90), 0, 0)

for f in range(1, F + 1):
    t = f / 30.0
    # ---- Ben
    hide = T.ss(108, 124, f)          # hand swings behind his back
    look_up = T.ss(96, 106, f)
    phone_arm = dict(sh=(-38, 18, 8), el=-105, wr=(0, D(0), 0), curl=0.85, thumb=0.6)
    hidden_arm = dict(sh=(32, 22, 0), el=-35, wr=(0, 0, 0), curl=0.85, thumb=0.6)
    ra = {k: (tuple(a + (b - a) * hide for a, b in zip(phone_arm[k], hidden_arm[k])) if isinstance(phone_arm[k], tuple)
              else phone_arm[k] + (hidden_arm[k] - phone_arm[k]) * hide) for k in phone_arm}
    ra["wr"] = tuple(D(x) if False else x for x in ra["wr"])
    giggle = 0.6 * math.sin(t * 9) * (1 - look_up) * T.ss(20, 40, f)
    ben.pose(f, legs={"L": (-88, 90), "R": (-88, 90)},
             head=(blend(f, [(1, 16), (96, 16), (106, -4), (180, -4), (200, 6)]) + giggle, 0,
                   blend(f, [(1, 0), (96, 0), (106, -22), (200, -22), (230, -8)])),
             look=(blend(f, [(1, 0.1), (96, 0.1), (106, 0.9), (190, 0.9), (210, -0.4), (274, -0.6)]),
                   blend(f, [(1, -0.7), (96, -0.7), (106, 0.0), (190, 0.0), (210, -0.2)])),
             blink=0.1 if (f % 97) in (0, 1, 2) else 1.0,
             brows=(blend(f, [(1, 0.15), (100, 0.15), (110, 0.6), (190, 0.6), (210, 0.2)]),) * 2,
             mouth=("C" if 30 < f < 80 and (f // 6) % 2 else "X") if f < 100 else ("B" if f < 200 else "X"),
             arms={"R": ra, "L": dict(sh=(-14, -18, 0), el=-60, wr=(0, 0, 0), curl=0.5,
                                       thumb=0.3)},
             lean=blend(f, [(1, 8), (100, 8), (112, -4), (274, -4)]), twist=blend(f, [(1, 0), (106, 0), (118, -18)]))
    # ---- daughter walks in from the right, stops, asks, tilts her head
    walk = 1 - T.ss(78, 92, f)
    x = blend(f, [(1, 3.4), (30, 3.4), (88, 1.55)])
    ph = (f - 30) * 0.42 if 30 < f < 92 else 0
    sw = math.sin(ph) * walk * (1 if 30 < f else 0)
    kid.pose(f, at=(x, 0.05, 0.0), turn=blend(f, [(1, -90), (80, -90), (96, -55)]),
             bob=abs(math.sin(ph)) * 0.04 * walk,
             legs={"L": (-28 * sw, 30 * max(0, sw)), "R": (28 * sw, 30 * max(0, -sw))},
             arms={"L": dict(sh=(22 * sw, -10, 0), el=-20, curl=0.4),
                   "R": dict(sh=blend(f, [(1, (-22 * sw, 10, 0)), (100, (-22 * sw, 10, 0)), (112, (-40, 50, 30))]),
                             el=blend(f, [(1, -20), (100, -20), (112, -120)]), curl=0.6)},
             head=(0, 0, blend(f, [(1, 0), (100, 0), (118, 12), (274, 12)])),
             look=(-0.6, 0.0), brows=(0.6, 0.6) if f > 95 else (0, 0), brow_tilt=-10 if f > 95 else 0,
             mouth=("CBEB"[(f // 5) % 4] if 98 <= f <= 124 else ("F" if f > 150 else "X")),
             blink=0.1 if f in (60, 61, 62, 160, 161, 162) else 1.0)
    # ---- bubble, heart, lamp
    bk = T.ss(96, 104, f) * (1 - T.ss(150, 158, f))
    T.key(bub, "scale", f, (max(0.001, bk), max(0.001, bk), max(0.001, bk)))
    hk = T.ss(190, 200, f)
    T.key(heart, "location", f, (-0.75 + 0.06 * math.sin(t * 3), 1.2, 1.1 + 0.8 * T.ss(190, 274, f)))
    T.key(heart, "scale", f, (max(0.001, hk * (1 + 0.15 * math.sin(t * 12))),) * 3)
    lv = 1.6 + 0.25 * math.sin(t * 2.1) - (0.9 if (f % 83) in (0, 1, 4) else 0.0)
    lamp.node_tree.nodes["Emission"].inputs[1].default_value = lv
    lamp.node_tree.nodes["Emission"].inputs[1].keyframe_insert("default_value", frame=f)
    pv = 1.2 + 0.8 * max(0.0, math.sin(t * 7)) * T.ss(160, 175, f)
    pg.node_tree.nodes["Emission"].inputs[1].default_value = pv
    pg.node_tree.nodes["Emission"].inputs[1].keyframe_insert("default_value", frame=f)

cam, tgt = T.camera((0, -7, 1.8), (0, 0.6, 1.4), lens=38)
for f in range(1, F + 1):
    u = T.ss(1, 95, f)
    w = T.ss(95, 130, f)
    z = T.ss(185, 274, f)
    px = blend(f, [(1, -0.9), (95, -0.6), (130, 1.0), (185, 1.0), (274, -1.6)])
    py = blend(f, [(1, -4.3), (95, -4.6), (130, -7.4), (185, -7.6), (274, -4.2)])
    pz = blend(f, [(1, 1.75), (95, 1.8), (130, 2.0), (185, 2.0), (274, 1.55)])
    T.key(cam, "location", f, (px + 0.03 * math.sin(f / 30 * 0.9), py, pz + 0.02 * math.sin(f / 30 * 0.7)))
    T.key(tgt, "location", f, (blend(f, [(1, -0.35), (95, -0.2), (130, 1.0), (185, 1.0), (274, -0.55)]), 0.7,
                               blend(f, [(1, 1.55), (95, 1.6), (130, 1.55), (185, 1.55), (274, 1.15)])))
