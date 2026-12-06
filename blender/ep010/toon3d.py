"""Siphon Files 3D toon kit for Blender 4.2 (headless, CPU, Cycles).

Look: flat colours with a 2-tone toon shade computed in the material (normal . light direction -> constant ramp ->
emission), so no lights and very few samples are needed; thick ink outlines from Freestyle.
Characters: rigid parts hanging on a tree of empties (no skinning, robust in background mode):
  root > hips > spine > neck > head ;  spine > shoulder > elbow > wrist > fingers/thumb ;  hips > hip > knee > foot
Front of a character = -Y.  Poses are keyframed per frame with Character.pose(f, **params).
Mouth shapes follow Rhubarb Lip Sync (A-H, X) or an amplitude envelope.
"""
import json
import math
import os
import random

import bmesh
import bpy
from mathutils import Vector

D = math.radians
INK = "1B1A2E"
LIGHT_DIR = Vector((-0.45, -0.75, 0.55)).normalized()

# ---------------------------------------------------------------- characters (match the 2D puppets in toon.py)
CHARS = {
    "ben": dict(skin="F2A86A", top="22356B", trim="1A2B57", limb="111114", head=(0.62, 0.6, 0.62), height=1.0,
                hair=None, hair_col="111114", glasses=False, cap=None, extra="ribs", lashes=False),
    "grace": dict(skin="F7C9A3", top="FF70A6", trim="E0558C", limb="2B1E3C", head=(0.55, 0.54, 0.6), height=0.97,
                  hair="bob", hair_col="6A3FA0", glasses=False, cap=None, extra="necklace", lashes=True),
    "worker": dict(skin="D9A27A", top="0FA3B1", trim="0B8290", limb="1B1A2E", head=(0.57, 0.56, 0.6), height=0.98,
                   hair="short", hair_col="1B1A2E", glasses=True, cap=None, extra="lanyard", lashes=False),
    "guard": dict(skin="C98E68", top="3D4466", trim="2C3250", limb="1B1A2E", head=(0.6, 0.58, 0.57), height=1.04,
                  hair="short", hair_col="1B1A2E", glasses=False, cap="3D4466", extra="badge", lashes=False),
    "daughter": dict(skin="F2A86A", top="FFD23F", trim="E8B923", limb="1B1A2E", head=(0.55, 0.54, 0.57), height=0.82,
                     hair="ponytail", hair_col="7A3E1D", glasses=False, cap=None, extra=None, lashes=True),
}

# Rhubarb mouth shapes -> (width, height, teeth, tongue)
VISEME = {"A": (0.21, 0.018, 0, 0), "B": (0.23, 0.06, 1, 0), "C": (0.25, 0.1, 1, 0), "D": (0.25, 0.165, 1, 1),
          "E": (0.17, 0.12, 0, 0), "F": (0.11, 0.075, 0, 0), "G": (0.22, 0.05, 1, 0), "H": (0.23, 0.1, 1, 1),
          "X": (0.22, 0.026, 0, 0)}


def hx(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))


def lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def ss(a, b, f):
    u = min(1.0, max(0.0, (f - a) / max(1e-6, b - a)))
    return u * u * (3 - 2 * u)


def blend(f, keys):
    """keys [(frame, value or tuple)] -> smoothstep between neighbours"""
    if f <= keys[0][0]:
        return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f <= f1:
            u = ss(f0, f1, f)
            if isinstance(v0, tuple):
                return tuple(a + (b - a) * u for a, b in zip(v0, v1))
            return v0 + (v1 - v0) * u
    return keys[-1][1]


# ---------------------------------------------------------------- scene, materials
def scene(frames, bg="FFE3EC", fps=30):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, frames
    sc.render.fps = fps
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = int(os.environ.get("SB_SAMPLES", "16"))
    sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 0
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = int(os.environ.get("SB_RES", "100"))
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.filepath = os.environ.get("SB_OUT", "/tmp/sb/f_")
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*lin(hx(bg)), 1)
    sc.render.use_freestyle = True
    sc.render.line_thickness_mode = "ABSOLUTE"
    sc.render.line_thickness = 1.0
    fs = sc.view_layers[0].freestyle_settings
    fs.crease_angle = D(120)
    ls = fs.linesets[0] if fs.linesets else fs.linesets.new("ink")
    ls.select_by_visibility = True
    ls.select_by_edge_types = True
    ls.select_silhouette = True
    ls.select_border = True
    ls.select_crease = False
    if ls.linestyle is None:
        ls.linestyle = bpy.data.linestyles.new("ink")
    ls.linestyle.color = lin(hx(INK))
    ls.linestyle.thickness = 5.0 * sc.render.resolution_percentage / 100
    noink = bpy.data.collections.new("noink")
    sc.collection.children.link(noink)
    ls.select_by_collection = True
    ls.collection = noink
    ls.collection_negation = "EXCLUSIVE"
    return sc


_MATS = {}


def toon(color, shade=0.74, glow=1.0):
    key = (color, shade, glow)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(f"t_{color}_{shade}_{glow}")
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    dot = nt.nodes.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = LIGHT_DIR
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*lin(tuple(x * shade for x in hx(color))), 1)
    ramp.color_ramp.elements[1].position = 0.12
    ramp.color_ramp.elements[1].color = (*lin(hx(color)), 1)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[1].default_value = glow
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(geo.outputs["Normal"], dot.inputs[0])
    nt.links.new(dot.outputs["Value"], ramp.inputs[0])
    nt.links.new(ramp.outputs["Color"], em.inputs[0])
    nt.links.new(em.outputs[0], out.inputs[0])
    _MATS[key] = m
    return m


def flat(color, glow=1.0):
    return toon(color, 1.0, glow)


def glow_mat(color, name):
    """an emission material whose strength can be keyframed (lamps, screens)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (*lin(hx(color)), 1)
    em.inputs[1].default_value = 1.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


# ---------------------------------------------------------------- primitives
def empty(name, parent=None, loc=(0, 0, 0), col=None):
    e = bpy.data.objects.new(name, None)
    (col or bpy.context.scene.collection).objects.link(e)
    e.parent = parent
    e.location = loc
    e.rotation_mode = "XYZ"
    return e


def _place(o, mat, parent, col, loc, smooth=True):
    for c in list(o.users_collection):
        c.objects.unlink(o)
    col.objects.link(o)
    if mat is not None:
        o.data.materials.append(mat)
    if smooth and o.type == "MESH":
        for p in o.data.polygons:
            p.use_smooth = True
    o.parent = parent
    o.location = loc
    return o


def ball(name, parent, loc, scale, color, col, seg=40, mat=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=max(12, seg // 2), radius=1.0)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    return _place(o, mat or toon(color), parent, col, loc)


def capsule(name, parent, a, b, r, color, col, ends=True, mat=None):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=r, depth=d.length)
    o = bpy.context.active_object
    o.name = name
    _place(o, mat or toon(color), parent, col, (a + b) / 2)
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    if ends:
        ball(name + "_a", parent, a, (r, r, r), color, col, 20, mat)
        ball(name + "_b", parent, b, (r, r, r), color, col, 20, mat)
    return o


def box(name, parent, loc, size, color, col, bevel=0.03, mat=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    o = bpy.context.active_object
    o.name = name
    o.scale = size
    _place(o, mat or toon(color), parent, col, loc, smooth=False)
    if bevel:
        bm = o.modifiers.new("bev", "BEVEL")
        bm.width = bevel
        bm.segments = 3
        bm.affect = "EDGES"
        bm.use_clamp_overlap = True
    return o


def torus(name, parent, loc, R, r, color, col, scale=(1, 1, 1), rot=(0, 0, 0), mat=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=48, minor_segments=12)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.rotation_euler = rot
    return _place(o, mat or toon(color), parent, col, loc)


def shell(name, parent, radii, keep, color, col, thick=0.035, loc=(0, 0, 0)):
    """a hair-like shell: a sphere with radii, keeping only vertices where keep(x, y, z) (unit coords) is True."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=56, v_segments=32, radius=1.0)
    dead = [v for v in bm.verts if not keep(v.co.x, v.co.y, v.co.z)]
    bmesh.ops.delete(bm, geom=dead, context="VERTS")
    for v in bm.verts:
        v.co = Vector((v.co.x * radii[0], v.co.y * radii[1], v.co.z * radii[2]))
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    _place(o, toon(color), parent, col, loc)
    so = o.modifiers.new("thick", "SOLIDIFY")
    so.thickness = thick
    so.offset = 1.0
    return o


def key(obj, path, f, value):
    setattr(obj, path, value)
    obj.keyframe_insert(data_path=path, frame=f)


# ---------------------------------------------------------------- character
class Character:
    def __init__(self, name, loc=(0, 0, 0), turn=0.0, scale=None, **over):
        spec = dict(CHARS[name])
        spec.update(over)
        self.name, self.spec = name, spec
        self.col = col = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(col)
        h = spec["height"] if scale is None else scale
        self.root = root = empty(f"{name}_root", None, loc, col)
        root.rotation_euler = (0, 0, D(turn))
        root.scale = (h, h, h)
        self.J = J = {"root": root}
        skin, top, limb = spec["skin"], spec["top"], spec["limb"]
        J["hips"] = hips = empty(f"{name}_hips", root, (0, 0, 0.95), col)
        # legs: hip > knee > foot
        for s, n in ((1, "L"), (-1, "R")):
            hp = empty(f"{name}_hip{n}", hips, (0.17 * s, 0, 0), col)
            capsule(f"{name}_thigh{n}", hp, (0, 0, 0), (0, 0, -0.44), 0.075, limb, col)
            kn = empty(f"{name}_knee{n}", hp, (0, 0, -0.44), col)
            capsule(f"{name}_shin{n}", kn, (0, 0, 0), (0, 0, -0.42), 0.072, limb, col)
            ft = empty(f"{name}_foot{n}", kn, (0, 0, -0.42), col)
            ball(f"{name}_shoe{n}", ft, (0.015 * s, -0.08, -0.04), (0.15, 0.23, 0.1), limb, col, 32)
            J[f"hip{n}"], J[f"knee{n}"], J[f"foot{n}"] = hp, kn, ft
        J["spine"] = spine = empty(f"{name}_spine", hips, (0, 0, 0.05), col)
        ball(f"{name}_body", spine, (0, 0, 0.42), (0.44, 0.33, 0.52), top, col, 48)
        torus(f"{name}_collar", spine, (0, 0, 0.9), 0.2, 0.05, spec["trim"], col)
        torus(f"{name}_hem", spine, (0, 0, 0.07), 0.37, 0.045, spec["trim"], col, (1, 0.8, 1))
        self._extra(spine, spec, col)
        # head
        J["neck"] = neck = empty(f"{name}_neck", spine, (0, 0, 0.88), col)
        rx, ry, rz = spec["head"]
        self.hr = (rx, ry, rz)
        J["head"] = head = empty(f"{name}_head", neck, (0, 0, rz - 0.04), col)
        ball(f"{name}_skull", head, (0, 0, 0), (rx, ry, rz), skin, col, 64)

        def surf(ux, uz, out=0.0):
            """point on the face surface at normalised (x, z), pushed out by `out`."""
            yy = math.sqrt(max(0.0, 1 - ux * ux - uz * uz))
            return Vector((ux * rx, -(yy * ry + out), uz * rz))

        self.eyes, self.pupils, self.brows, self.lids = [], [], [], []
        for s, n in ((1, "L"), (-1, "R")):
            ec = surf(0.33 * s, 0.17, -0.05)
            eye = empty(f"{name}_eye{n}", head, ec, col)
            ball(f"{name}_white{n}", eye, (0, 0, 0), (0.16 * rx / 0.62, 0.08, 0.21 * rz / 0.62), "FFFFFF", col, 32)
            pup = empty(f"{name}_pupil{n}", eye, (0, -0.07, 0), col)
            ball(f"{name}_iris{n}", pup, (0, 0, 0), (0.07, 0.03, 0.09), "111114", col, 24, mat=flat("111114"))
            ball(f"{name}_glint{n}", pup, (0.022 * s, -0.025, 0.03), (0.017, 0.01, 0.017), "FFFFFF", col, 12,
                 mat=flat("FFFFFF"))
            if spec["lashes"]:
                for j, dx in enumerate((-0.07, 0.0, 0.07)):
                    capsule(f"{name}_lash{n}{j}", eye, (dx * s, -0.07, 0.19), (dx * 1.3 * s, -0.09, 0.235), 0.011,
                            "111114", col, ends=False, mat=flat("111114"))
            bc = surf(0.33 * s, 0.53, 0.0)
            brow = empty(f"{name}_brow{n}", head, bc, col)
            capsule(f"{name}_browbar{n}", brow, (-0.1, 0, 0), (0.1, 0, 0), 0.04, spec["hair_col"] if spec["hair"]
                    else "111114", col)
            self.eyes.append(eye)
            self.pupils.append(pup)
            self.brows.append(brow)
        self.brow_rest = [b.location.copy() for b in self.brows]
        mc = surf(0.0, -0.36, -0.035)
        J["mouth"] = mouth = empty(f"{name}_mouth", head, mc, col)
        mouth.rotation_euler = (D(-24), 0, 0)
        ball(f"{name}_hole", mouth, (0, 0, 0), (1, 0.25, 1), "5A1018", col, 32, mat=flat("5A1018"))
        ball(f"{name}_tongue", mouth, (0, -0.03, -0.5), (0.55, 0.2, 0.35), "E8505B", col, 20, mat=flat("E8505B"))
        J["teeth"] = teeth = empty(f"{name}_teethE", head, mc + Vector((0, -0.03, 0)), col)
        teeth.rotation_euler = (D(-24), 0, 0)
        box(f"{name}_teeth", teeth, (0, 0, 0), (1.0, 0.25, 1.0), "FFFFFF", noink(), 0.0, mat=flat("FFFFFF"))
        self._hair(head, spec, col)
        if spec["glasses"]:
            for s in (1, -1):
                ec = surf(0.33 * s, 0.17, 0.03)
                torus(f"{name}_lens{s}", head, ec, 0.15 * rx / 0.62, 0.018, "111114", col, (1, 1, 1.05), (D(90), 0, 0),
                      mat=flat("111114"))
            capsule(f"{name}_bridge", head, surf(0.12, 0.2, 0.03), surf(-0.12, 0.2, 0.03), 0.014, "111114", col,
                    ends=False, mat=flat("111114"))
        if spec["cap"]:
            capb = shell(f"{name}_capdome", head, (rx * 1.05, ry * 1.05, rz * 1.05), lambda x, y, z: z > 0.32,
                         spec["cap"], col, 0.03)
            box(f"{name}_visor", head, (0, -ry * 0.95, rz * 0.4), (rx * 1.1, 0.42, 0.04), "2C3250", col, 0.02)
            ball(f"{name}_capbadge", head, (0, -ry * 0.98, rz * 0.62), (0.07, 0.02, 0.06), "FFD23F", col, 16,
                 mat=flat("FFD23F"))
        # arms: shoulder > elbow > wrist > (palm, fingers, thumb)
        self.fingers = {}
        for s, n in ((1, "L"), (-1, "R")):
            sh = empty(f"{name}_shoulder{n}", spine, (0.36 * s, 0, 0.78), col)
            capsule(f"{name}_upper{n}", sh, (0, 0, 0), (0, 0, -0.42), 0.062, limb, col)
            el = empty(f"{name}_elbow{n}", sh, (0, 0, -0.42), col)
            capsule(f"{name}_fore{n}", el, (0, 0, 0), (0, 0, -0.36), 0.058, limb, col)
            wr = empty(f"{name}_wrist{n}", el, (0, 0, -0.38), col)
            ball(f"{name}_palm{n}", wr, (0, 0, -0.07), (0.065, 0.1, 0.1), limb, col, 28)
            fl = []
            for j, fy in enumerate((-0.06, 0.0, 0.06)):
                fe = empty(f"{name}_fing{n}{j}", wr, (0.0, fy, -0.15), col)
                capsule(f"{name}_finger{n}{j}", fe, (0, 0, 0), (0, 0, -0.1), 0.032, limb, col)
                fl.append(fe)
            th = empty(f"{name}_thumb{n}", wr, (-0.03 * s, -0.08, -0.05), col)
            capsule(f"{name}_thumbc{n}", th, (0, 0, 0), (0, -0.07, -0.06), 0.03, limb, col)
            self.fingers[n] = (fl, th)
            J[f"shoulder{n}"], J[f"elbow{n}"], J[f"wrist{n}"] = sh, el, wr
        self.rng = random.Random(hash(name) & 0xFFFF)

    # -------------------------------------------------- accessories
    def _extra(self, spine, spec, col):
        e = spec["extra"]
        n = self.name
        if e == "necklace":
            torus(f"{n}_neck_chain", spine, (0, -0.06, 0.8), 0.22, 0.012, "F2C14E", col, (1, 0.9, 1), (D(18), 0, 0),
                  mat=flat("F2C14E"))
            ball(f"{n}_pendant", spine, (0, -0.31, 0.66), (0.045, 0.025, 0.045), "F2C14E", col, 16)
        elif e == "lanyard":
            for s in (1, -1):
                capsule(f"{n}_strap{s}", spine, (0.14 * s, -0.24, 0.84), (0.03 * s, -0.34, 0.5), 0.014, "E83F4B", col,
                        ends=False, mat=flat("E83F4B"))
            box(f"{n}_card", spine, (0, -0.35, 0.42), (0.15, 0.02, 0.2), "FFFFFF", col, 0.01)
            box(f"{n}_cardline", spine, (0, -0.362, 0.45), (0.1, 0.01, 0.025), "8E9AAF", col, 0.0, mat=flat("8E9AAF"))
        elif e == "badge":
            ball(f"{n}_badge", spine, (0.18, -0.31, 0.62), (0.06, 0.02, 0.06), "FFD23F", col, 16)
            box(f"{n}_belt", spine, (0, 0, 0.1), (0.8, 0.62, 0.06), "1B1A2E", col, 0.02)

    def _hair(self, head, spec, col):
        rx, ry, rz = self.hr
        h, c, n = spec["hair"], spec["hair_col"], self.name
        R = (rx * 1.06, ry * 1.06, rz * 1.06)
        if h == "bob":
            shell(f"{n}_hair", head, R, lambda x, y, z: (z > -0.55 and not (y < -0.35 and z < 0.42)) and
                  not (y < -0.1 and z < -0.05 and abs(x) < 0.75), c, col, 0.05)
            shell(f"{n}_fringe", head, (rx * 1.08, ry * 1.08, rz * 1.08),
                  lambda x, y, z: y < -0.3 and 0.38 < z < 0.75 and x > -0.55, c, col, 0.04)
        elif h == "short":
            shell(f"{n}_hair", head, R, lambda x, y, z: z > 0.12 and not (y < -0.55 and z < 0.55), c, col, 0.05)
        elif h == "ponytail":
            shell(f"{n}_hair", head, R, lambda x, y, z: z > -0.2 and not (y < -0.3 and z < 0.5), c, col, 0.05)
            ball(f"{n}_bun", head, (0, ry * 0.95, rz * 0.35), (0.14, 0.12, 0.14), c, col, 24)
            ball(f"{n}_tail", head, (0, ry * 1.12, -rz * 0.05), (0.12, 0.12, 0.3), c, col, 24)
            torus(f"{n}_tie", head, (0, ry * 1.0, rz * 0.3), 0.06, 0.025, "FF70A6", col, (1, 1, 1), (D(70), 0, 0))

    # -------------------------------------------------- posing
    def pose(self, f, turn=None, at=None, bob=0.0, lean=0.0, twist=0.0, head=(0, 0, 0), look=(0, 0), blink=1.0,
             brows=(0.0, 0.0), brow_tilt=0.0, mouth="X", mouth_env=None, arms=None, legs=None, breathe=True):
        """arms: {'L': dict(sh=(x,y,z), el=x, wr=(x,y,z), curl=0..1, thumb=0..1)}, legs: {'L': (hip_x, knee_x)}"""
        J, t = self.J, f / 30.0
        if turn is not None:
            key(J["root"], "rotation_euler", f, (0, 0, D(turn)))
        if at is not None:
            key(J["root"], "location", f, at)
        key(J["hips"], "location", f, (0, 0, 0.95 + bob + (0.008 * math.sin(t * 2.6) if breathe else 0)))
        key(J["spine"], "rotation_euler", f, (D(lean), 0, D(twist)))
        key(J["spine"], "scale", f, (1, 1, 1 + (0.012 * math.sin(t * 2.6) if breathe else 0)))
        key(J["head"], "rotation_euler", f, (D(head[0]), D(head[1]), D(head[2])))
        for p in self.pupils:
            key(p, "location", f, (look[0] * 0.045, -0.07, look[1] * 0.06))
        for e in self.eyes:
            key(e, "scale", f, (1, 1, max(0.06, blink)))
        for i, b in enumerate(self.brows):
            s = 1 if i == 0 else -1
            r = self.brow_rest[i]
            key(b, "location", f, (r.x, r.y, r.z + brows[i] * 0.09))
            key(b, "rotation_euler", f, (0, D(brow_tilt * s), 0))
        if mouth_env is not None:
            e = mouth_env
            w, hh, te, to = 0.24 - 0.06 * e, 0.026 + 0.15 * e, 1 if e > 0.35 else 0, 0
        else:
            w, hh, te, to = VISEME.get(mouth, VISEME["X"])
        k = self.hr[0] / 0.62
        key(J["mouth"], "scale", f, (w * k, 0.4, max(0.03, hh) * k))
        key(J["teeth"], "scale", f, (w * k * 0.8 if te else 0.001, 0.02, (0.025 if te else 0.001) * k))
        key(J["teeth"], "location", f, J["mouth"].location + Vector((0, -0.075, hh * k * 0.62)))
        arms = arms or {}
        for n, s in (("L", 1), ("R", -1)):
            a = dict(sh=(0, -8 * s, 0), el=-10, wr=(0, 0, 0), curl=0.35, thumb=0.2)
            a.update(arms.get(n, {}))
            key(J[f"shoulder{n}"], "rotation_euler", f, tuple(D(x) for x in a["sh"]))
            key(J[f"elbow{n}"], "rotation_euler", f, (D(a["el"]), 0, 0))
            key(J[f"wrist{n}"], "rotation_euler", f, tuple(D(x) for x in a["wr"]))
            fl, th = self.fingers[n]
            curl = a["curl"]
            for j, fe in enumerate(fl):
                c = curl[j] if isinstance(curl, (tuple, list)) else curl
                key(fe, "rotation_euler", f, (0, D(-95 * c * s), 0))
            key(th, "rotation_euler", f, (D(-40 * a["thumb"]), 0, 0))
        legs = legs or {}
        for n in ("L", "R"):
            hxv, kxv = legs.get(n, (0, 0))
            key(J[f"hip{n}"], "rotation_euler", f, (D(hxv), 0, 0))
            key(J[f"knee{n}"], "rotation_euler", f, (D(kxv), 0, 0))
            key(J[f"foot{n}"], "rotation_euler", f, (D(-hxv - kxv) if (hxv or kxv) else 0, 0, 0))


def visemes(name, fps=30):
    """Rhubarb cues -> function(frame_from_line_start) -> letter"""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visemes", f"{name}.json")
    cues = json.load(open(p))["mouthCues"]

    def at(fr):
        t = fr / fps
        for c in cues:
            if c["start"] <= t < c["end"]:
                return c["value"]
        return "X"
    return at


# ---------------------------------------------------------------- set pieces
def setcol(name="set"):
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def noink():
    return bpy.data.collections["noink"]


def room(col, wall="FFD6E0", floor="E9A46A", depth=6.0, width=14.0):
    box("wall", None, (0, depth / 2, 3.5), (width, 0.2, 7.0), wall, noink(), 0.0, mat=flat(wall))
    box("floor", None, (0, 0, -0.05), (width, depth + 4, 0.1), floor, noink(), 0.0, mat=flat(floor))
    # floor boards
    for i in range(-6, 7):
        box(f"board{i}", None, (i * 1.1, 0, 0.002), (0.02, depth + 4, 0.004), "D4884E", noink(), 0.0,
            mat=flat("D4884E"))
    # skirting
    box("skirt", None, (0, depth / 2 - 0.12, 0.12), (width, 0.06, 0.24), "FFFFFF", col, 0.0)
    # wallpaper stripes
    for i in range(-14, 15):
        box(f"stripe{i}", None, (i * 0.5, depth / 2 - 0.11, 3.5), (0.12, 0.01, 7.0), "FFC6D3", noink(), 0.0,
            mat=flat("FFC6D3"))


def sofa(col, loc, col_main="FF6B8B", w=2.6):
    x, y, z = loc
    box("sofa_seat", None, (x, y, z + 0.3), (w, 1.0, 0.3), col_main, col, 0.08)
    box("sofa_back", None, (x, y + 0.42, z + 0.8), (w, 0.28, 0.85), col_main, col, 0.1)
    for s in (1, -1):
        box(f"sofa_arm{s}", None, (x + s * (w / 2 + 0.1), y, z + 0.55), (0.3, 1.0, 0.65), "F0557A", col, 0.1)
        box(f"sofa_leg{s}", None, (x + s * (w / 2 - 0.1), y - 0.35, z + 0.06), (0.1, 0.1, 0.12), "6B4226", col, 0.01)
    for s in (-0.6, 0.6):
        box(f"cushion{s}", None, (x + s, y + 0.18, z + 0.85), (0.7, 0.2, 0.55), "FFD23F", col, 0.12)


def lamp(col, loc, name="lamp"):
    x, y, z = loc
    capsule(f"{name}_pole", None, (x, y, z), (x, y, z + 1.9), 0.035, "2B2D42", col)
    ball(f"{name}_base", None, (x, y, z + 0.03), (0.32, 0.32, 0.05), "2B2D42", col)
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.42, radius2=0.25, depth=0.45)
    o = bpy.context.active_object
    o.name = f"{name}_shade"
    gm = glow_mat("FFE08A", f"{name}_glow")
    _place(o, gm, None, col, (x, y, z + 2.05), smooth=False)
    return gm


def window(col, loc, w=1.8, h=1.5, sky="7EC8FF"):
    x, y, z = loc
    box("win_glass", None, (x, y, z), (w, 0.05, h), sky, col, 0.0, mat=flat(sky))
    box("win_frame_t", None, (x, y - 0.03, z + h / 2), (w + 0.16, 0.08, 0.1), "FFFFFF", col, 0.01)
    box("win_frame_b", None, (x, y - 0.03, z - h / 2), (w + 0.16, 0.08, 0.1), "FFFFFF", col, 0.01)
    box("win_frame_l", None, (x - w / 2, y - 0.03, z), (0.1, 0.08, h), "FFFFFF", col, 0.01)
    box("win_frame_r", None, (x + w / 2, y - 0.03, z), (0.1, 0.08, h), "FFFFFF", col, 0.01)
    box("win_frame_m", None, (x, y - 0.03, z), (0.07, 0.08, h), "FFFFFF", col, 0.01)
    for i in range(3):
        ball(f"win_cloud{i}", None, (x - 0.5 + i * 0.35, y - 0.01, z + 0.35 - (i % 2) * 0.15), (0.22, 0.01, 0.1),
             "FFFFFF", noink(), 16, mat=flat("FFFFFF"))


def plant(col, loc):
    x, y, z = loc
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.24, depth=0.45)
    o = bpy.context.active_object
    o.name = "pot"
    _place(o, toon("E76F51"), None, col, (x, y, z + 0.22), smooth=False)
    for i in range(7):
        a = i / 7 * 2 * math.pi
        ball(f"leaf{i}", None, (x + 0.22 * math.cos(a), y + 0.22 * math.sin(a), z + 0.75 + 0.15 * (i % 3)),
             (0.12, 0.12, 0.32), "3DDC97", col, 20)


def phone(col, parent, loc=(0, 0, 0), screen="FF70A6", name="phone"):
    box(f"{name}_body", parent, loc, (0.1, 0.02, 0.19), "2B2D42", col, 0.01)
    gm = glow_mat(screen, f"{name}_screen")
    box(f"{name}_scr", parent, (loc[0], loc[1] - 0.012, loc[2]), (0.085, 0.004, 0.165), screen, col, 0.0, mat=gm)
    return gm


def ground_shadow(loc, r=0.75):
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=r, fill_type="NGON")
    o = bpy.context.active_object
    o.name = "shadow"
    o.scale = (1, 0.55, 1)
    _place(o, flat("C98E5E"), None, noink(), (loc[0], loc[1], 0.006))
    return o


def camera(loc, target, lens=40):
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.scene.collection.objects.link(cam)
    cam.data.lens = lens
    cam.location = loc
    tgt = bpy.data.objects.new("target", None)
    bpy.context.scene.collection.objects.link(tgt)
    tgt.location = target
    c = cam.constraints.new("TRACK_TO")
    c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    bpy.context.scene.camera = cam
    return cam, tgt
