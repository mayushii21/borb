"""Builds every lever STL in this folder from the original lever's Choc parts (../../_archive_lever-keycaps/prints).
Usage: python build_levers.py [OUTDIR]     needs numpy, trimesh, manifold3d

Choc frame: z = 0 is the underside of the base's top plate (4.8 above the switch plate), stem top at rest z = +1.0.
MX frame: z = 0 is the top of the switch plate. In both, +x points at the middle thumb key and the thumb pushes toward -x.
Print layers: base 0.2 mm; paddle 0.2 first, then 0.1. The rest-stop heights below sit on that grid; keep them there."""
import os, sys
import numpy as np, trimesh, manifold3d as m3

HERE = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(HERE, '..', '..', '_archive_lever-keycaps', 'prints')

# ---- parameters (mm, base frame) ----
XH, ZH = 7.0, 2.5            # pin centre (author's: -2.0, 2.5); hole profile copied from the author's parts
XT = -1.7                    # heel far end (contact edge); stem narrow side spans x -2.25..3.25 or -3.25..2.25
ZS, PRELOAD = 1.0, 0.10      # stem top at rest (z0 = 4.8 seat); heel underside = ZS - PRELOAD at rest (on the layer grid)
HEEL_TOP = 2.2
HW = 4.3                     # heel half-width along the stem's long side (stem top is 10.3 long -> 8.6 contact, as KLP's pad)
TIP_R = 0.5                  # rounded heel tip
BODY_HW = 6.75               # paddle body half-width between the lugs (author: 6.65 vs lugs at 6.85)
LUG_Y0, LUG_Y1 = 6.95, 9.66  # base lugs (y extent, both sides)
LUG_X0, LUG_X1 = 5.3, 9.56
LUG_TOP = 4.0
WALL_CUT_Z_OUTER = 4.6       # wall wider than the body only above the lug tops (+0.6)
# rest stop next to the heel: ears (paddle) under a bar (base)
EAR_X0, EAR_X1 = -2.2, 0.5   # ears: heel top widened beside the stem (stem top |y| <= 5.15)
EAR_TOP = 2.8                # contact plane ear/bar: 1.9 above the heel bottom (0.1 paddle layers), 6.8 above the base bed (0.2 layers)
EAR_MID = 2.5                # ears between heel and pads: 0.3 below the contact plane (room for the bar to sag)
PAD_Y0 = 5.7                 # only the pads |y| >= PAD_Y0, next to the posts where the bar is stiff, touch the bar
EAR_Z0 = 1.8                 # ear underside, with a 45 deg chamfer (EAR_CH) at the far edge: >= 0.3 above the housing face (z -2.0)
EAR_CH = 0.6                 # even at the longest travel in the switch's spec (3.3 mm)
EAR_HW = 6.55                # window edge at |y| 6.85: 0.3 clearance > the paddle's 0.2 axial play between the lugs
POST_X0, POST_X1 = -5.0, -1.3  # wide (away from the wall's path) so a snag that pulls the wall backward can't snap the bar
RIB_X1, RIB_T = -3.6, 1.4      # rib along the bar's far edge: 1.4 high there, LEDGE_T elsewhere (the angled wall swings over it)
WEB_X0, WEB_TOP = -1.0, 3.4    # ears joined to the paddle's web from here (0.3 beside the bar), top 0.9 above the pin axis
POST_Y0, POST_Y1 = 6.85, 8.1 # posts stand on the top plate (solid for |y| > 6.85); inner face flush with the window edge
LEDGE_T = 0.6                # bar thickness above the contact plane (3 layers); one bar from post to post, a bridge held at
                             # both ends
RECESS = 0.4                 # base lowered under the barrel, so the barrel bottom is level with the heel bottom: the paddle
                             # stands flat on the print bed
                             # and still has 0.3 mm clearance over the base
BASE_HOLE = 1.0              # pin hole in the base lugs: 0.2 mm layers leave only 0.73 mm of a 0.9 hole; the pin is glued here anyway
FOOT = 0.2                   # first-layer relief (0.2 wide, 0.2 high) on the edges that must fit something, so a printer's first-layer
                             # bulge (elephant foot) can't tighten the fit on the switch or rub on the lugs
LEAN = {'15mm': (25.0, 5.0), 'angled17mm': (30.0, 7.0)}   # (degrees, from z): the thumb wall leans away from the middle key. The Dartyl's outer
                             # thumb keys tilt 25 deg toward the middle one, so upright walls close in over it (15 mm apart at the
                             # top) and a wide thumb on the middle key would push both levers. MX boards are flat: no lean there
BIG = 100.0

WALL_Z0_ANGLED = 4.0          # angled 17 mm paddle: its thumb wall starts at z ~3.9 (below that is the author's hinge body)

# ---- MX: stem top above the switch plate at rest (mm). Tecsee: manufacturer's drawing. Akko publishes none: 9.9 measured in its product renders,
# 10.2 by the Cherry standard; 10.0 works for 9.8 to 10.2.
CROSS_TOP = {'akko': 10.0, 'tecsee': 6.81}
CHOC_PIN_Z = ZH
MX_HW = 1.9                    # heel half-width: stays inside the cross / stem-hole footprint
TUBE_IN, TUBE_OUT = 7.85, 8.8  # sleeve round the switch housing (15.6 mm collar), standing on the plate; glued to the housing
TAB_W, TAB_H = 2.5, 1.2        # notch at the bottom centre of each wall for the small tabs of MX housings
PIN_ABOVE_HEEL = ZH - (ZS - PRELOAD)      # 1.6, as the Choc lever
PIN_ABOVE_REST = ZH - ZS                     # 1.5: sleeve top (rest plane) below the pin, as the Choc top plate
LUG_ABOVE_PIN = LUG_TOP - ZH                 # 1.5
HEEL_TOP_REL = HEEL_TOP - ZH                 # -0.3: heel/ear top relative to the pin, as the Choc lever
MX_EAR_HW = 7.45                 # ears reach the bar between the sleeve walls (inner face 7.8)
EAR_H = EAR_TOP - (ZS - PRELOAD)           # 1.9: contact plane above the heel bottom, as the Choc lever
EAR_TOP_REL = EAR_H - PIN_ABOVE_HEEL               # 0.3
EAR_MID_REL = 0.0             # ears between heel and pads: 0.3 below the contact plane (bar sag)
MX_PAD_Y0 = 6.4                  # pads |y| >= MX_PAD_Y0 touch the bar
EAR_BOT_REL = -0.7            # the housing top at the longest Akko travel (3.6) even with the cross 0.3 low; ear underside
                              # 0.8 above the cross top at rest (Choc 0.7)
WEB_TOP_REL = WEB_TOP - ZH  # 0.9: top of the part joining the ears to the web, relative to the pin


def load(name):
    m = trimesh.load(os.path.join(ORIG, name), force='mesh', process=False)
    m.merge_vertices()
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))

def author(paddle):
    """Original Choc base and paddle, placed in the Choc frame."""
    return load('choc_v1_lever_base_right.stl'), \
        load(f'choc_v1_paddle_{paddle}_right_hinge_aligned.stl').translate([-2.0, -6.65, 2.595 - 0.093])

def save(man, path):
    mm = man.to_mesh()
    trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False).export(path)

def box(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def author_hole_profile():
    """Teardrop hinge hole of the author's paddle (x-z section at y = 0), as an x-z polygon centred on its circle."""
    _, pad = author('15mm')
    M = [[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]]         # (x, y, z) -> (x, z, -y)
    polys = [np.array(p) for p in pad.transform(M).slice(0.0).to_polygons()]
    hole = [p for p in polys if (p.max(0) - p.min(0)).max() < 2][0]
    return hole - np.array([-2.0, 2.5])                       # relative to the author's pin centre

def hole_prism(half_len, d=0.9):
    prof = author_hole_profile() * (d / 0.9) + np.array([XH, ZH])
    cs = m3.CrossSection([prof.tolist()], m3.FillRule.EvenOdd)
    h = m3.Manifold.extrude(cs, 2 * half_len)                  # along +z in (x, z') coords
    return h.rotate([90, 0, 0]).translate([0, half_len, 0])     # extrusion axis -> y, profile y -> z

def rot(man, a, zh=ZH):
    """Paddle turned a degrees about the pin; +a = wall top toward -x (pressing)."""
    return man.translate([-XH, 0, -zh]).rotate([0, -a, 0]).translate([XH, 0, zh])

def ear(y0, y1, top):
    """Ear piece between y0 and y1: x-z profile with the chamfered lower far edge."""
    prof = [[EAR_X0 + EAR_CH, EAR_Z0], [EAR_X1, EAR_Z0], [EAR_X1, top], [EAR_X0, top], [EAR_X0, min(EAR_Z0 + EAR_CH, top - 0.01)]]
    return m3.Manifold.extrude(m3.CrossSection([prof]), y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])

def stops():
    """Base posts + the bar across them. Bar underside = pad top = EAR_TOP at rest."""
    s = []
    for sg in (1, -1):
        y0, y1 = sorted((sg * POST_Y0, sg * POST_Y1))
        s.append(box(POST_X0, POST_X1, y0, y1, 0.5, EAR_TOP + LEDGE_T))
    s.append(box(POST_X0, POST_X1, -POST_Y0 - 0.1, POST_Y0 + 0.1, EAR_TOP, EAR_TOP + LEDGE_T))
    s.append(box(POST_X0, RIB_X1, -POST_Y1, POST_Y1, EAR_TOP, EAR_TOP + RIB_T))
    return m3.Manifold.batch_boolean(s, m3.OpType.Add)

def lean(man, deg, z0):
    """Shears everything above z0 toward -x (away from the middle thumb key)."""
    t = np.tan(np.radians(deg))
    return (man ^ box(-BIG, BIG, -BIG, BIG, -BIG, z0)) + (man ^ box(-BIG, BIG, -BIG, BIG, z0, BIG)).transform([[1, 0, -t, t * z0], [0, 1, 0, 0], [0, 0, 1, 0]])

def upper(paddle='15mm'):
    """Paddle above the heel: thumb wall, web and barrel (no hinge hole, no heel). Shared with the MX lever
    (tools/mx_lever_fix.py), which only swaps the heel and the base."""
    _, pad_a = author('15mm')
    if paddle == '15mm':
        wall_in = pad_a ^ box(2.2, BIG, 0.0, BODY_HW, 3.5, BIG)
        wall_out = pad_a ^ box(-BIG, BIG, BODY_HW, BIG, WALL_CUT_Z_OUTER, BIG)
        half = wall_in + wall_out
        wall = half + half.mirror([0, 1, 0])
    elif paddle == 'angled17mm':
        # handed wall, kept as the author drew it (not symmetrised); one cut: between the lugs from z 3.5 (x >= 2.2, as the
        # 15 mm wall) or from the wall's own bottom (x < 2.2); over the lugs (|y| > BODY_HW) only above the lug tops + 0.6
        _, pad_g = author('angled17mm')
        keep = box(2.2, BIG, -BODY_HW, BODY_HW, 3.5, BIG) + box(-BIG, 2.2, -BODY_HW, BODY_HW, WALL_Z0_ANGLED, BIG) + \
            box(-BIG, BIG, BODY_HW, BIG, WALL_CUT_Z_OUTER, BIG) + box(-BIG, BIG, -BIG, -BODY_HW, WALL_CUT_Z_OUTER, BIG)
        wall = pad_g ^ keep
    else:
        raise ValueError(paddle)
    web = box(2.2, 6.2, -BODY_HW, BODY_HW, ZS - PRELOAD, 4.8)
    # barrel around the pin; its bottom is level with the heel bottom (flat on the print bed)
    barrel = box(5.5, 9.0, -BODY_HW, BODY_HW, ZS - PRELOAD, 3.9)
    foot = box(2.0, 10.0, 6.85 - 0.3 - FOOT, BIG, -BIG, ZS - PRELOAD + FOOT)     # 6.85 - 0.3: limit beside the Choc base's window (build)
    return wall + (web + barrel - foot - foot.mirror([0, 1, 0]))

def build(paddle='15mm'):
    """paddle '15mm' (symmetric, one part for every lever key) or 'angled17mm' (handed; returns the right-hand version,
    the left-hand one is paddle.mirror([0, 1, 0]))."""
    kind = paddle
    base_a, _ = author('15mm')
    # --- base: author's clip rings + plate, new lugs with the pin hole, rest-stop posts + ledges
    rings = base_a ^ box(-BIG, BIG, -BIG, BIG, -BIG, 1.0)
    lugs = box(LUG_X0, LUG_X1, LUG_Y0, LUG_Y1, 0.5, LUG_TOP) + box(LUG_X0, LUG_X1, -LUG_Y1, -LUG_Y0, 0.5, LUG_TOP)
    lugs = lugs ^ box(-BIG, BIG, -BIG, BIG, 0.0, BIG)          # merge into the plate (plate is solid at |y| > 6.85)
    recess = box(6.0, LUG_X1 + 1, -LUG_Y0 - 0.1, LUG_Y0 + 0.1, 1.0 - RECESS, 1.0 + 1)    # 0.1 under the lugs, which fill it again: no coincident faces
    foot = box(-6.75 - FOOT, 6.75 + FOOT, -6.85 - FOOT, 6.85 + FOOT, -5.0, -4.0 + FOOT)     # ring opening 13.5 x 13.7
    base = ((rings - recess - foot) + lugs + stops()) - hole_prism(LUG_Y1 + 1, BASE_HOLE)
    z_heel = ZS - PRELOAD
    heel = box(XT + TIP_R, 6.2, -HW, HW, z_heel, HEEL_TOP) + \
        m3.Manifold.cylinder(2 * HW, TIP_R, TIP_R, 48).rotate([90, 0, 0]).translate([XT + TIP_R, HW, z_heel + TIP_R]) + \
        box(XT, 6.2, -HW, HW, z_heel + TIP_R, HEEL_TOP)
    ears = ear(-EAR_HW, -HW + 0.2, EAR_MID) + ear(HW - 0.2, EAR_HW, EAR_MID) + ear(-EAR_HW, -PAD_Y0, EAR_TOP) + \
        ear(PAD_Y0, EAR_HW, EAR_TOP) + box(XT, EAR_X1, -HW, HW, EAR_Z0, HEEL_TOP) + box(WEB_X0, 3.0, -EAR_HW, EAR_HW, EAR_Z0, WEB_TOP)
    paddle = (upper(paddle) + heel + ears) - hole_prism(BODY_HW + 1)
    # clearance: carve away whatever the plate edge next to the pin (x >= 6.75, z <= 1.0) would sweep through while the
    # paddle turns 0.5..35 deg (0.1 mm extra), so the paddle can turn far past the switch's bottom-out angle
    zone = box(6.65, LUG_X1 + 1, -6.9, 6.9, -5.0, 1.0 - RECESS + 0.15)
    # and the plate's window sides (|y| 6.85): anything that passes below the plate top keeps 0.3 from them, more than the
    # 0.2 the paddle can slide along the pin before its barrel meets a lug, so only the barrel ends ever bear sideways
    zone = zone + box(-BIG, BIG, 6.85 - 0.3, BIG, -5.0, 1.1) + box(-BIG, BIG, -BIG, -(6.85 - 0.3), -5.0, 1.1)
    sweep = m3.Manifold.batch_boolean([rot(zone, -a) for a in np.arange(0.0, 35.01, 0.5)], m3.OpType.Add)
    return base, lean(paddle - sweep, *LEAN[kind])

def geom(sw):
    ct = CROSS_TOP[sw]
    bar = round((ct - PRELOAD + EAR_H) / 0.2) * 0.2     # bar underside on the base's 0.2 mm layer grid
    zH = bar - EAR_H                                    # heel at rest: Akko 9.90, Tecsee 6.70 (press 0.11)
    ZH = zH + PIN_ABOVE_HEEL
    return dict(ZH=ZH, zH=zH, ZS=ZH - PIN_ABOVE_REST, TOPB=ZH + LUG_ABOVE_PIN, dz=ZH - CHOC_PIN_Z)

def mx_base(sw):
    g = geom(sw)
    ZH, ZS, TOPB = g['ZH'], g['ZS'], g['TOPB']
    tube = box(-TUBE_OUT, TUBE_OUT, -TUBE_OUT, TUBE_OUT, 0.0, ZS) - box(-TUBE_IN, TUBE_IN, -TUBE_IN, TUBE_IN, -1, ZS + 1) - \
        box(-TUBE_IN - FOOT, TUBE_IN + FOOT, -TUBE_IN - FOOT, TUBE_IN + FOOT, -1, FOOT) - \
        box(6.0, TUBE_OUT + 1, -LUG_Y0 - 0.1, LUG_Y0 + 0.1, ZS - RECESS, ZS + 1) - \
        box(-TAB_W / 2, TAB_W / 2, -TUBE_OUT - 1, TUBE_OUT + 1, -1, TAB_H) - box(-TUBE_OUT - 1, TUBE_OUT + 1, -TAB_W / 2, TAB_W / 2, -1, TAB_H)
    # (recess under the barrel, as on the Choc base; tab notches)
    parts = [tube]
    for sg in (1, -1):
        y0, y1 = sorted((sg * TUBE_IN, sg * TUBE_OUT))
        g0, g1 = sorted((sg * LUG_Y0, sg * TUBE_OUT))
        parts.append(box(LUG_X0, TUBE_OUT, g0, g1, ZS - 0.6, TOPB))     # lug, inner face at 6.95 as on the Choc base (0.2 axial play)
        parts.append(box(POST_X0, POST_X1, y0, y1, ZS - 0.6, ZH + EAR_TOP_REL + LEDGE_T))    # post
    parts.append(box(POST_X0, POST_X1, -TUBE_IN - 0.1, TUBE_IN + 0.1, ZH + EAR_TOP_REL, ZH + EAR_TOP_REL + LEDGE_T))    # bar
    parts.append(box(POST_X0, RIB_X1, -TUBE_OUT, TUBE_OUT, ZH + EAR_TOP_REL, ZH + EAR_TOP_REL + RIB_T))    # rib
    return m3.Manifold.batch_boolean(parts, m3.OpType.Add) - hole_prism(TUBE_OUT + 1, BASE_HOLE).translate([0, 0, g['dz']]), g

def mx_build(sw, paddle='15mm'):
    """paddle '15mm' or 'angled17mm' (right-hand; left = mirror([0, 1, 0])). Returns base, paddle, geometry."""
    base, g = mx_base(sw)
    ZH, zH, ZS, dz = g['ZH'], g['zH'], g['ZS'], g['dz']
    top = ZH + HEEL_TOP_REL
    heel = box(XT + TIP_R, 6.2, -MX_HW, MX_HW, zH, top) + \
        m3.Manifold.cylinder(2 * MX_HW, TIP_R, TIP_R, 48).rotate([90, 0, 0]).translate([XT + TIP_R, MX_HW, zH + TIP_R]) + \
        box(XT, 6.2, -MX_HW, MX_HW, zH + TIP_R, top)
    e0, e1 = EAR_X0, EAR_X1
    ears = box(e0, e1, -MX_EAR_HW, MX_EAR_HW, ZH + EAR_BOT_REL, ZH + EAR_MID_REL) - box(-BIG, BIG, -MX_HW, MX_HW, ZH + HEEL_TOP_REL, BIG) + \
        box(e0, e1, MX_PAD_Y0, MX_EAR_HW, ZH + EAR_BOT_REL, ZH + EAR_TOP_REL) + box(e0, e1, -MX_EAR_HW, -MX_PAD_Y0, ZH + EAR_BOT_REL, ZH + EAR_TOP_REL) + \
        box(WEB_X0, 3.0, -MX_EAR_HW, MX_EAR_HW, ZH + EAR_BOT_REL, ZH + WEB_TOP_REL)     # joins the ears to the web
    pad = (upper(paddle).translate([0, 0, dz]) + heel + ears) - hole_prism(BODY_HW + 1).translate([0, 0, dz])
    # carve whatever the base sweeps through while the paddle turns 0.25..32 deg (relative motion = base turned by -a)
    sweep = m3.Manifold.batch_boolean([rot(base, -a, ZH) for a in np.arange(0.25, 32.01, 0.25)], m3.OpType.Add)
    carved = pad - sweep
    g['carved'] = pad.volume() - carved.volume()
    return base, carved, g

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..')
    for d in ('dartyl-choc', 'mx'):
        os.makedirs(os.path.join(out, d), exist_ok=True)
    flip = lambda m: m.mirror([0, 1, 0])
    base, flat = build()
    ang = build('angled17mm')[1]
    for n, m in (('base', base), ('paddle_15mm', flat), ('paddle_angled17mm_right', ang), ('paddle_angled17mm_left', flip(ang))):
        save(m, os.path.join(out, 'dartyl-choc', f'choc_lever_{n}.stl'))
    for sw, label in (('akko', 'akko_penguin'), ('tecsee', 'tecsee_medium')):
        save(mx_base(sw)[0], os.path.join(out, 'mx', f'mx_lever_base_{label}.stl'))
    _, flat, g = mx_build('akko')
    ang = mx_build('akko', 'angled17mm')[1].translate([0, 0, -g['zH']])
    for n, m in (('15mm', flat.translate([0, 0, -g['zH']])), ('angled17mm_right', ang), ('angled17mm_left', flip(ang))):
        save(m, os.path.join(out, 'mx', f'mx_lever_paddle_{n}.stl'))
