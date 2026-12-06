"""The ep. 010 cast in 3D: Grace, the worker, Ben, the guard, Ben's daughter.
Frames: 1 = front, 2 = three-quarter, 3 = the other side from behind. Render: blender.yml mode=stills frames=1,2,3"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toon3d as T  # noqa: E402

sc = T.scene(3, bg="FFE8C2")
xs = (-3.2, -1.6, 0.0, 1.6, 3.0)
names = ("grace", "worker", "ben", "guard", "daughter")
poses = {
    "grace": dict(arms={"R": dict(sh=(-20, 30, 0), el=-95, wr=(0, 0, 0), curl=0.1, thumb=0.0)}, mouth="C",
                  head=(0, 6, -8), brows=(0.3, 0.3)),
    "worker": dict(mouth="A", brows=(-0.2, -0.2), brow_tilt=-8, look=(0, -0.3), head=(8, 0, 0)),
    "ben": dict(arms={"L": dict(sh=(-10, -38, 0), el=-20, curl=0.1)}, mouth="D", brows=(0.5, 0.5)),
    "guard": dict(arms={"L": dict(sh=(-25, -25, 0), el=-110, curl=0.9), "R": dict(sh=(-25, 25, 0), el=-110, curl=0.9)},
                  mouth="X", brows=(-0.3, -0.3), brow_tilt=10),
    "daughter": dict(arms={"R": dict(sh=(-150, 10, 0), el=-20, curl=0.0, thumb=0.0)}, mouth="E", brows=(0.6, 0.6),
                     look=(0.3, 0.3)),
}
for x, n in zip(xs, names):
    c = T.Character(n, loc=(x, 0, 0), turn=-8 if x < 0 else 8)
    T.ground_shadow((x, 0), 0.55)
    for f in (1, 2, 3):
        c.pose(f, breathe=False, **poses[n])
cam, tgt = T.camera((0, -11.5, 2.2), (0, 0, 1.45), lens=40)
for f, ang in ((1, 0), (2, -38), (3, 150)):
    a = math.radians(ang)
    T.key(cam, "location", f, (11.5 * math.sin(a), -11.5 * math.cos(a), 2.2))
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "CONSTANT"
