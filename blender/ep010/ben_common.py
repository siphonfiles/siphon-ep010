"""Ben, the ep. 010 hero, as a 3D toon character for Blender (headless, CPU).
Flat 2-tone toon shading done in the material (normal . light direction -> constant ramp -> emission), so it needs no
lights and few samples; thick ink outlines from Freestyle. Rigid parts hang on a tree of empties (no skinning), so the
same rig poses robustly in background mode:  root > hips > spine > neck > head,  spine > shoulder > elbow > hand (L/R).
Front of the character = -Y (the camera looks along +Y)."""
import math
import os

import bpy
from mathutils import Vector

INK = "1B1A2E"
SKIN = "F2A86A"
TOP = "22356B"
LIMB = "111114"
WHITE = "FFFFFF"
LIGHT_DIR = Vector((-0.45, -0.75, 0.55)).normalized()


def hx(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))


def lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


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
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    # ink outlines
    sc.render.use_freestyle = True
    sc.render.line_thickness_mode = "ABSOLUTE"
    sc.render.line_thickness = 1.0
    vl = sc.view_layers[0]
    fs = vl.freestyle_settings
    fs.crease_angle = math.radians(120)
    ls = fs.linesets[0] if fs.linesets else fs.linesets.new("ink")
    ls.select_by_visibility = True
    ls.select_by_edge_types = True
    ls.select_silhouette = True
    ls.select_border = True
    ls.select_crease = False
    ls.select_by_collection = True
    if ls.linestyle is None:
        ls.linestyle = bpy.data.linestyles.new("ink")
    ls.linestyle.color = lin(hx(INK))
    ls.linestyle.thickness = 4.2 * sc.render.resolution_percentage / 100
    return sc


_MATS = {}


def toon(color, shade=0.74, name=None):
    """2-tone toon material: lit colour where normal faces LIGHT_DIR, darker tone elsewhere."""
    key = (color, shade)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name or f"toon_{color}")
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
    c = lin(hx(color))
    dark = tuple(x * shade for x in hx(color))
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*lin(dark), 1)
    ramp.color_ramp.elements[1].position = 0.12
    ramp.color_ramp.elements[1].color = (*c, 1)
    em = nt.nodes.new("ShaderNodeEmission")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(geo.outputs["Normal"], dot.inputs[0])
    nt.links.new(dot.outputs["Value"], ramp.inputs[0])
    nt.links.new(ramp.outputs["Color"], em.inputs[0])
    nt.links.new(em.outputs[0], out.inputs[0])
    _MATS[key] = m
    return m


def flat(color, name=None):
    return toon(color, 1.0, name)


def empty(name, parent=None, loc=(0, 0, 0), col=None):
    e = bpy.data.objects.new(name, None)
    (col or bpy.context.scene.collection).objects.link(e)
    if parent:
        e.parent = parent
    e.location = loc
    e.rotation_mode = "XYZ"
    return e


def _finish(obj, mat, parent, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    obj.data.materials.append(mat)
    for p in obj.data.polygons:
        p.use_smooth = True
    if parent:
        obj.parent = parent
    return obj


def ball(name, parent, loc, scale, color, col, seg=48, mat=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1.0)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    _finish(o, mat or toon(color), parent, col)
    o.location = loc
    return o


def capsule(name, parent, a, b, r, color, col):
    """cylinder with ball ends from point a to b (in the parent's space)."""
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=d.length)
    o = bpy.context.active_object
    o.name = name
    _finish(o, toon(color), parent, col)
    o.location = (a + b) / 2
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    ball(name + "_ea", parent, a, (r, r, r), color, col, 24)
    ball(name + "_eb", parent, b, (r, r, r), color, col, 24)
    return o


def build(col_name="ben"):
    """Returns a dict of the rig's empties and face parts."""
    col = bpy.data.collections.new(col_name)
    bpy.context.scene.collection.children.link(col)
    R = {}
    R["root"] = root = empty("root")
    R["hips"] = hips = empty("hips", root, (0, 0, 0.95))
    # legs + shoes
    for s, n in ((1, "L"), (-1, "R")):
        leg = empty(f"leg{n}", hips, (0.17 * s, 0, 0))
        R[f"leg{n}"] = leg
        capsule(f"thigh{n}", leg, (0, 0, 0), (0, 0, -0.8), 0.075, LIMB, col)
        ball(f"shoe{n}", leg, (0.02 * s, -0.08, -0.86), (0.15, 0.23, 0.1), LIMB, col)
    R["spine"] = spine = empty("spine", hips, (0, 0, 0.05))
    ball("sweater", spine, (0, 0, 0.42), (0.44, 0.33, 0.52), TOP, col)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.2, minor_radius=0.05, major_segments=48, minor_segments=12)
    t = bpy.context.active_object
    t.name = "collar"
    _finish(t, toon("1A2B57"), spine, col)
    t.location = (0, 0, 0.9)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.37, minor_radius=0.045, major_segments=48, minor_segments=12)
    t = bpy.context.active_object
    t.name = "hem"
    _finish(t, toon("1A2B57"), spine, col)
    t.location = (0, 0, 0.07)
    t.scale = (1.0, 0.8, 1.0)
    # head
    R["neck"] = neck = empty("neck", spine, (0, 0, 0.88))
    R["head"] = head = empty("head", neck, (0, 0, 0.5))
    ball("skull", head, (0, 0, 0), (0.52, 0.5, 0.52), SKIN, col, 64)
    R["eyes"] = []
    R["pupils"] = []
    R["brows"] = []
    for s, n in ((1, "L"), (-1, "R")):
        eye = empty(f"eye{n}", head, (0.17 * s, -0.43, 0.08))
        ball(f"eyewhite{n}", eye, (0, 0, 0), (0.13, 0.07, 0.17), WHITE, col)
        pup = empty(f"pupil{n}", eye, (0, -0.06, 0))
        ball(f"pupilball{n}", pup, (0, 0, 0), (0.055, 0.03, 0.07), "111114", col, 24, mat=flat("111114"))
        ball(f"glint{n}", pup, (0.022 * s, -0.022, 0.03), (0.016, 0.01, 0.016), WHITE, col, 16, mat=flat(WHITE))
        brow = empty(f"brow{n}", head, (0.18 * s, -0.42, 0.33))
        capsule(f"browbar{n}", brow, (-0.08, 0, 0), (0.08, 0, 0), 0.032, LIMB, col)
        R["eyes"].append(eye)
        R["pupils"].append(pup)
        R["brows"].append(brow)
    R["mouth"] = mouth = empty("mouth", head, (0, -0.47, -0.2))
    mouth.rotation_euler = (math.radians(-22), 0, 0)
    ball("mouthhole", mouth, (0, 0, 0), (1, 0.25, 1), "5A1018", col, 32, mat=flat("5A1018"))
    ball("tongue", mouth, (0, -0.02, -0.45), (0.55, 0.2, 0.35), "E8505B", col, 24, mat=flat("E8505B"))
    mouth.scale = (0.17, 0.1, 0.03)
    # arms: shoulder > elbow > hand, rest pose hanging down
    for s, n in ((1, "L"), (-1, "R")):
        sh = empty(f"shoulder{n}", spine, (0.36 * s, 0, 0.78))
        capsule(f"upper{n}", sh, (0, 0, 0), (0, 0, -0.42), 0.062, LIMB, col)
        el = empty(f"elbow{n}", sh, (0, 0, -0.42))
        capsule(f"fore{n}", el, (0, 0, 0), (0, 0, -0.38), 0.058, LIMB, col)
        hd = empty(f"hand{n}", el, (0, 0, -0.42))
        ball(f"mitt{n}", hd, (0, 0, 0), (0.12, 0.1, 0.13), LIMB, col)
        ball(f"thumb{n}", hd, (-0.08 * s, -0.06, 0.05), (0.055, 0.05, 0.07), LIMB, col, 24)
        R[f"shoulder{n}"], R[f"elbow{n}"], R[f"hand{n}"] = sh, el, hd
    vl = bpy.context.scene.view_layers[0]
    vl.freestyle_settings.linesets[0].collection = col
    return R


def ground_shadow(r=0.75):
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=r, fill_type="NGON")
    o = bpy.context.active_object
    o.name = "shadow"
    o.scale = (1, 0.55, 1)
    o.location = (0, 0, 0.002)
    o.data.materials.append(flat("E9B9C9"))
    return o


def camera(loc, target, lens=50):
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


def k(obj, path, f, value):
    setattr(obj, path, value)
    obj.keyframe_insert(data_path=path, frame=f)
