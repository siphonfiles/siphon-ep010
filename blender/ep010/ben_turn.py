"""Ben turnaround: 8 frames, the character turns 45 degrees per frame (front, 3/4, side, back ...).
Render: blender.yml mode=stills frames=1,2,3,4,5,6,7,8"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ben_common as B  # noqa: E402

sc = B.scene(8)
R = B.build()
B.ground_shadow()
# a friendly rest pose: arms slightly out, one hand waving low
for s, n in ((1, "L"), (-1, "R")):
    R[f"shoulder{n}"].rotation_euler = (0, math.radians(-14 * s), 0)
    R[f"elbow{n}"].rotation_euler = (math.radians(-12), 0, 0)
R["head"].rotation_euler = (0, math.radians(4), 0)
R["mouth"].scale = (0.17, 0.1, 0.05)
for i in range(8):
    B.k(R["root"], "rotation_euler", i + 1, (0, 0, math.radians(-45 * i)))
for fc in R["root"].animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "CONSTANT"
B.camera((0, -8.2, 1.9), (0, 0, 1.55), lens=45)
