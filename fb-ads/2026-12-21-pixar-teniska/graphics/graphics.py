#!/usr/bin/env python3
"""Flat 2D motion graphics for shots 14 and 19 (cat torso explainer).

Rendered entirely by code: geometry with shapely, drawing with Pillow at 3x
supersampling, encoding with ffmpeg (H.264, yuv420p, 25 fps, no audio).

Needs: Pillow, numpy, shapely (pip install shapely), ffmpeg on PATH.

Usage:
  python3 graphics.py            # first frames, both clips, contact sheet
  python3 graphics.py stills     # a few test stills only
"""
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, SS = 1080, 1920, 25, 3
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def hx(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


C = {
    "bg": hx("0F2A33"),
    "body": hx("2E5562"),
    "arm": hx("38636F"),      # one step lighter than the body, so the arm reads in front
    "skin": hx("EAD9BC"),
    "gut": hx("8E4B3B"),
    "liver": hx("6A3226"),
    "vessel": hx("C8343C"),
    "dot": hx("F2A93B"),
    "tablet": hx("F4F1EA"),
    "pink": hx("F4A6C1"),
    "text": hx("EAD9BC"),
}

DOT_R = 7          # 14 px amber dots
VESSEL_R = 7       # 14 px blood vessel
SKIN_HALF = 3      # 6 px skin line

# ----------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def seg(t, a, b):
    return clamp((t - a) / (b - a))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_io(x):
    x = clamp(x)
    return 0.5 - 0.5 * math.cos(math.pi * x)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in(x):
    x = clamp(x)
    return x * x


def ease_out_back(x, s=1.70158):
    x = clamp(x) - 1
    return 1 + x * x * ((s + 1) * x + s)


def lerp(a, b, t):
    return a + (b - a) * t


def lerp2(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def bezier2(p0, p1, p2, t):
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
            u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1])


# ----------------------------------------------------------------- curves
def catmull(pts, closed=False, n=16):
    """Centripetal Catmull-Rom spline through pts."""
    P = [np.array(p, float) for p in pts]
    if closed:
        P = [P[-1]] + P + [P[0], P[1]]
    else:
        P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        t0 = 0.0
        t1 = t0 + max(np.linalg.norm(p1 - p0), 1e-6) ** 0.5
        t2 = t1 + max(np.linalg.norm(p2 - p1), 1e-6) ** 0.5
        t3 = t2 + max(np.linalg.norm(p3 - p2), 1e-6) ** 0.5
        for k in range(n):
            t = t1 + (t2 - t1) * k / n
            a1 = (t1 - t) / (t1 - t0) * p0 + (t - t0) / (t1 - t0) * p1
            a2 = (t2 - t) / (t2 - t1) * p1 + (t - t1) / (t2 - t1) * p2
            a3 = (t3 - t) / (t3 - t2) * p2 + (t - t2) / (t3 - t2) * p3
            b1 = (t2 - t) / (t2 - t0) * a1 + (t - t0) / (t2 - t0) * a2
            b2 = (t3 - t) / (t3 - t1) * a2 + (t - t1) / (t3 - t1) * a3
            out.append(tuple((t2 - t) / (t2 - t1) * b1 + (t - t1) / (t2 - t1) * b2))
    if not closed:
        out.append(tuple(P[-2]))
    return out


def ellipse(cx, cy, rx, ry):
    return affinity.translate(affinity.scale(Point(0, 0).buffer(1, 64), rx, ry, origin=(0, 0)), cx, cy)


def soft(poly, r):
    """Round convex and concave corners by r."""
    return poly.buffer(-r, join_style="round").buffer(2 * r, join_style="round").buffer(-r, join_style="round")


def capsule_chain(centers, radii):
    parts = []
    circles = [Point(c).buffer(r, 64) for c, r in zip(centers, radii)]
    for a, b in zip(circles[:-1], circles[1:]):
        parts.append(unary_union([a, b]).convex_hull)
    return unary_union(parts)


# ----------------------------------------------------------------- layout
# All coordinates are final-frame pixels (1080 x 1920).
HEAD = Point(455, 408).buffer(112, 64)
MUZZLE = ellipse(362, 452, 56, 40)
EAR_A = Polygon([(382, 352), (458, 302), (398, 266)])
EAR_B = Polygon([(474, 304), (548, 364), (534, 268)])
EARS = [e.buffer(-9, join_style="mitre").buffer(9, join_style="round") for e in (EAR_A, EAR_B)]

TORSO_PTS = [(405, 500), (370, 546), (338, 614), (314, 712), (302, 840), (296, 960),
             (302, 1078), (334, 1168), (405, 1220), (505, 1234), (602, 1220), (670, 1170),
             (708, 1082), (720, 962), (714, 836), (694, 724), (656, 630), (602, 556),
             (548, 500), (480, 470)]
TORSO = Polygon(catmull(TORSO_PTS, closed=True, n=14))

ARM_C = [(366, 650), (294, 812), (278, 884), (276, 912)]
ARM_R = [46, 37, 33, 38]
ARM = capsule_chain(ARM_C, ARM_R)

BODY = unary_union([TORSO, ARM]).buffer(30, join_style="round").buffer(-30, join_style="round")
SIL = unary_union([BODY, HEAD, MUZZLE] + EARS)
SIL = SIL.buffer(14, join_style="round").buffer(-14, join_style="round")   # soft joins
SKIN_OUT = SIL.buffer(SKIN_HALF, join_style="round")
BODY_IN = SIL.buffer(-SKIN_HALF, join_style="round")
ARM_FILL = ARM.intersection(BODY_IN)

VESSEL_PTS = [(366, 1160), (334, 1070), (328, 960), (348, 880), (378, 810), (414, 756),
              (464, 714), (532, 690), (598, 694), (636, 714), (654, 744)]
VESSEL_LINE = LineString(catmull(VESSEL_PTS, n=24))
VESSEL_LEN = VESSEL_LINE.length
VESSEL_POLY = VESSEL_LINE.buffer(VESSEL_R, cap_style="round", quad_segs=16)

LIVER_PTS = [(492, 806), (530, 770), (586, 752), (632, 764), (656, 804), (644, 846),
             (604, 868), (552, 864), (516, 842)]
LIVER = soft(Polygon(catmull(LIVER_PTS, closed=True)), 8)
LIVER_C = (578, 810)

STOMACH = capsule_chain([(426, 910), (466, 946), (510, 950)], [42, 46, 32]).buffer(16).buffer(-16)
STOMACH_OUT = (450, 988)          # outlet at the bottom of the stomach

# coiled gut: centre line (first two points stay anchored at the stomach outlet)
GUT_PTS = [(450, 980), (440, 1012), (464, 1034), (540, 1028), (616, 1034), (646, 1055),
           (618, 1076), (540, 1072), (448, 1078), (420, 1100), (448, 1122), (540, 1118),
           (604, 1124), (628, 1144), (600, 1162), (540, 1160), (492, 1158)]
GUT_ANCHOR = 2
GUT_C = (528, 1102)
GUT_HW = 16.0

TABLET_START = (446, 826)
TABLET_REST = (462, 934)

# patch on the upper arm, just below the shoulder (shot 19)
PATCH_C = (334, 716)
PATCH_R = 26

# whole figure is drawn shifted by this much (leaves room for the overlay text)
OFFSET = (-30, 0)

# overlay text block centre (right of the neck, end of the vessel arc)
TEXT_C = (840, 540)
TEXT_SIZE = 80


# ----------------------------------------------------------------- drawing helpers
def S(p):
    return ((p[0] + OFFSET[0]) * SS, (p[1] + OFFSET[1]) * SS)


def fill(draw, geom, color):
    if geom.is_empty:
        return
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    for p in polys:
        if p.geom_type != "Polygon":
            continue
        draw.polygon([S(c) for c in p.exterior.coords], fill=color)


def disc(draw, c, r, color):
    x, y = S(c)
    rr = r * SS
    draw.ellipse([x - rr, y - rr, x + rr, y + rr], fill=color)


def vessel_point(s):
    s = clamp(s, 0, VESSEL_LEN)
    p = VESSEL_LINE.interpolate(s)
    return (p.x, p.y)


def make_vignette():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    r = np.sqrt(nx * nx * 0.9 + ny * ny * 0.9)
    v = np.clip((r - 0.62) / (1.35 - 0.62), 0, 1)
    v = v * v * (3 - 2 * v)
    return (1.0 - 0.30 * v)[..., None]


VIGNETTE = make_vignette()


def static_base(shot):
    img = Image.new("RGB", (W * SS, H * SS), C["bg"])
    d = ImageDraw.Draw(img)
    fill(d, SKIN_OUT, C["skin"])
    fill(d, BODY_IN, C["body"])
    fill(d, ARM_FILL, C["arm"])
    fill(d, STOMACH, C["gut"])
    return img


# ----------------------------------------------------------------- gut
def gut_state(shot, t):
    """Return (sx, sy, half_width) of the gut at time t."""
    if shot != 14:
        return 1.0, 1.0, GUT_HW
    a = ease_io(seg(t, 1.0, 1.6))
    base = 1.0 + 0.11 * a
    w = 0.0
    if t > 1.0:
        k = t - 1.0
        w = 0.035 * math.sin(2 * math.pi * 2.6 * k) * math.exp(-2.2 * k)
    breathe = 0.005 * math.sin(2 * math.pi * 0.7 * max(0.0, t - 2.0)) * smooth(seg(t, 2.0, 2.6))
    sx = base + w + breathe
    sy = base - 0.8 * w + breathe
    hw = GUT_HW + 4.5 * a + 1.5 * w * 10
    return sx, sy, hw


def gut_path(sx, sy):
    pts = []
    for i, p in enumerate(GUT_PTS):
        if i < GUT_ANCHOR:
            pts.append(p)
        else:
            pts.append((GUT_C[0] + (p[0] - GUT_C[0]) * sx, GUT_C[1] + (p[1] - GUT_C[1]) * sy))
    return LineString(catmull(pts, n=14))


def path_frame(line, u):
    """Point and unit normal on line at normalised position u."""
    L = line.length
    s = clamp(u, 0, 1) * L
    p = line.interpolate(s)
    q = line.interpolate(min(L, s + 2.0))
    o = line.interpolate(max(0.0, s - 2.0))
    tx, ty = q.x - o.x, q.y - o.y
    n = math.hypot(tx, ty) or 1.0
    return (p.x, p.y), (-ty / n, tx / n)


# ----------------------------------------------------------------- shot 14 dots
rng = np.random.default_rng(14)
N14 = 40
U_START = 0.13                     # first part of the gut path is the stomach connector
GUT_DOTS = []
for i in range(N14):
    u = U_START + (0.985 - U_START) * (i + 0.5) / N14 + rng.uniform(-0.006, 0.006)
    GUT_DOTS.append({
        "u": u,
        "l": [-0.45, 0.1, 0.5, -0.15, 0.35, -0.5, 0.0, 0.45][i % 8] + rng.uniform(-0.08, 0.08),
        "drift": rng.uniform(-0.006, 0.006),
        "ph": rng.uniform(0, 2 * math.pi),
        "burst": (rng.uniform(-38, 38), rng.uniform(-26, 26)),
        "t0": 0.5 + 0.0085 * ((i * 17) % N14),
        "push": None,
        "liver": None,
    })

# dots that try to get out through the gut wall during the puff and are pushed back
for k, (idx, side, te) in enumerate([(2, -1, 1.12), (9, 1, 1.22), (14, -1, 1.30), (20, 1, 1.38),
                                     (25, -1, 1.47), (31, 1, 1.55), (5, 1, 1.63), (36, -1, 1.70),
                                     (17, -1, 1.78), (28, 1, 1.86)]):
    GUT_DOTS[idx]["push"] = (side, te)

# dots that slip up into the liver (2.0-3.0); two of them make it out into the vessel
LIVER_GROUP = [(33, 2.00, False), (35, 2.12, True), (34, 2.24, False), (37, 2.36, False),
               (38, 2.48, False), (39, 2.60, True), (32, 2.70, False)]
for idx, ts, survive in LIVER_GROUP:
    GUT_DOTS[idx]["liver"] = (ts, survive)

GUT_EXIT = (652, 1040)            # leaves the gut at its upper right turn
LIVER_IN = (630, 850)             # enters the liver at its lower right
LIVER_SINK = (590, 810)
LIVER_TOP = (544, 772)            # survivors leave the liver at its upper left


def nearest_s(pt):
    return VESSEL_LINE.project(Point(pt))


ARC_ENTRY_S = nearest_s((536, 690))
ARC_SLOTS = [VESSEL_LEN - 8, VESSEL_LEN - 8 - 24]
SURVIVOR_TIMES = [(3.00, 3.55), (3.22, 3.78)]   # (leave liver top, arrive in slot)


def along_polyline(pts, f):
    lens = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts[:-1], pts[1:])]
    s = clamp(f) * sum(lens)
    for (a, b), L in zip(zip(pts[:-1], pts[1:]), lens):
        if s <= L or L == lens[-1] and (a, b) == (pts[-2], pts[-1]):
            return lerp2(a, b, s / L if L else 1.0)
        s -= L
    return pts[-1]


def gut_dot_pos(d, t, line, hw):
    u = d["u"] + d["drift"] * max(0.0, t - 1.0)
    l = d["l"] + 0.12 * math.sin(1.7 * t + d["ph"])
    if d["push"]:
        side, te = d["push"]
        out = ease_out(seg(t, te, te + 0.16))
        back = ease_out_back(seg(t, te + 0.16, te + 0.46), 2.2)
        target = side * 1.55
        l = l + (target - l) * out * (1 - back)
    p, n = path_frame(line, u)
    return (p[0] + n[0] * l * hw * 0.8, p[1] + n[1] * l * hw * 0.8)


def liver_pulse(t):
    s = 0.0
    for idx, ts, survive in LIVER_GROUP:
        if not survive:
            k = (t - (ts + 0.55)) / 0.3
            if 0 <= k <= 1:
                s += 0.05 * math.sin(math.pi * k)
    return 1.0 + s


def dots_shot14(t, line, hw):
    """Return list of (pos, radius) for amber dots at time t."""
    out = []
    for i, d in enumerate(GUT_DOTS):
        if t < d["t0"]:
            continue
        burst_pt = (TABLET_REST[0] + d["burst"][0], TABLET_REST[1] + d["burst"][1])
        tb = seg(t, d["t0"], d["t0"] + 0.10)
        tt = seg(t, d["t0"] + 0.10, d["t0"] + 0.52)
        if tt <= 0:
            p = lerp2(TABLET_REST, burst_pt, ease_out(tb))
            out.append((p, DOT_R * (0.4 + 0.6 * ease_out(tb))))
            continue
        target = gut_dot_pos(d, t, line, hw)
        if tt < 1:
            # out through the stomach outlet and the short connector, then into the coil
            p = along_polyline([burst_pt, STOMACH_OUT, (444, 1012), target], ease_io(tt))
            out.append((p, DOT_R))
            continue
        if d["liver"] is None:
            out.append((target, DOT_R))
            continue
        ts, survive = d["liver"]
        if t < ts:
            out.append((target, DOT_R))
            continue
        # gut -> exit at the upper right turn -> liver
        a = seg(t, ts, ts + 0.22)
        b = seg(t, ts + 0.22, ts + 0.55)
        if a < 1:
            start = gut_dot_pos(d, ts, line, hw)
            out.append((lerp2(start, GUT_EXIT, ease_io(a)), DOT_R))
            continue
        if b < 1:
            p = bezier2(GUT_EXIT, (676, 940), LIVER_IN, ease_io(b))
            out.append((p, DOT_R))
            continue
        if not survive:
            c = seg(t, ts + 0.55, ts + 0.85)
            if c >= 1:
                continue
            p = lerp2(LIVER_IN, LIVER_SINK, ease_out(c))
            out.append((p, DOT_R * (1 - ease_in(c))))
            continue
        # survivors are drawn by survivor_dots() from here on
    return out


def survivor_dots(t):
    out = []
    surv = [(idx, ts) for idx, ts, s in LIVER_GROUP if s]
    for k, (idx, ts) in enumerate(surv):
        t_in = ts + 0.55
        t_leave, t_arrive = SURVIVOR_TIMES[k]
        if t < t_in:
            continue
        if t < t_leave:
            # slow passage through the liver, bottom right to top left
            c = ease_io(seg(t, t_in, t_leave))
            p = bezier2(LIVER_IN, (590, 812), LIVER_TOP, c)
            out.append((p, DOT_R))
            continue
        hop_end = t_leave + 0.16
        if t < hop_end:
            c = ease_io(seg(t, t_leave, hop_end))
            p = lerp2(LIVER_TOP, vessel_point(ARC_ENTRY_S), c)
            out.append((p, DOT_R))
            continue
        c = ease_io(seg(t, hop_end, t_arrive))
        s = lerp(ARC_ENTRY_S, ARC_SLOTS[k], c)
        out.append((vessel_point(s), DOT_R))
    return out


def tablet_state(t):
    """Return (pos, angle_deg, scale, alpha)."""
    if t < 0.34:
        f = ease_in(t / 0.34)
        y = lerp(TABLET_START[1], TABLET_REST[1], f)
        x = lerp(TABLET_START[0], TABLET_REST[0], f)
        return (x, y), lerp(-18, 6, f), 1.0, 1.0
    if t < 0.5:
        k = (t - 0.34) / 0.16
        y = TABLET_REST[1] - 16 * math.sin(math.pi * k)
        return (TABLET_REST[0], y), 6 - 6 * k, 1.0, 1.0
    if t < 0.58:
        k = (t - 0.5) / 0.08
        # a quick pop: swells a little, then shrinks away as the dots burst out
        sc = 1.0 + 0.25 * math.sin(math.pi * min(1.0, k * 1.6)) if k < 0.4 else 1.1 * (1 - (k - 0.4) / 0.6)
        return TABLET_REST, 0.0, max(sc, 0.0), 1.0
    return TABLET_REST, 0.0, 0.0, 0.0


def tablet_poly(pos, ang, sc):
    e = ellipse(0, 0, 27 * sc, 16 * sc)
    e = affinity.rotate(e, ang, origin=(0, 0))
    return affinity.translate(e, pos[0], pos[1])


# ----------------------------------------------------------------- shot 19 dots
ENTRY_S = None


def build_stream():
    global ENTRY_S
    ENTRY_S = nearest_s((396, 778))
    spacing = 22.0
    up = []
    s = VESSEL_LEN - 8
    while s > ENTRY_S + spacing * 0.75:
        up.append(s)
        s -= spacing
    down = []
    s = 8.0
    while s < ENTRY_S - spacing * 0.75:
        down.append(s)
        s += spacing
    # interleave so that both branches finish at the same time
    slots = []
    iu = idn = 0
    while iu < len(up) or idn < len(down):
        fu = iu / max(1, len(up))
        fd = idn / max(1, len(down))
        if idn >= len(down) or (iu < len(up) and fu <= fd):
            slots.append(up[iu]); iu += 1
        else:
            slots.append(down[idn]); idn += 1
    slots.append(ENTRY_S)   # last one sits right at the entry point
    return slots


STREAM_SLOTS = build_stream()
N19 = len(STREAM_SLOTS)
EMIT_T0, EMIT_T1 = 0.40, 3.70
VEL = 170.0     # px per second, same speed through the skin and along the vessel
DECEL = 14.0    # px over which a dot slows down into its place
ACCEL = 24.0    # px over which the three resting dots get going


def travel(tau, dist, accel):
    """Distance covered tau seconds after starting: optional ease-in, cruise, ease-out."""
    if tau <= 0:
        return 0.0
    v = VEL
    da = min(accel, dist / 2) if accel else 0.0
    dd = min(DECEL, (dist - da) / 2)
    ta = 2 * da / v
    if tau < ta:
        return da * (tau / ta) ** 2
    tc = (dist - da - dd) / v
    if tau < ta + tc:
        return da + v * (tau - ta)
    k = tau - ta - tc
    td = 2 * dd / v if dd > 0 else 0.0
    if k >= td:
        return dist
    return da + (dist - da - dd) + v * k - v * v * k * k / (4 * dd)


def stream_dots(t):
    entry = vessel_point(ENTRY_S)
    out = []
    # the first three dots sit just under the patch at the start
    ux, uy = entry[0] - PATCH_C[0], entry[1] - PATCH_C[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    rest = [(PATCH_C[0] + ux * r, PATCH_C[1] + uy * r) for r in (PATCH_R + 44, PATCH_R + 27, PATCH_R + 10)]
    for i, slot in enumerate(STREAM_SLOTS):
        te = EMIT_T0 + (EMIT_T1 - EMIT_T0) * i / max(1, N19 - 1)
        start = rest[i] if i < 3 else PATCH_C
        hop = math.hypot(entry[0] - start[0], entry[1] - start[1])
        along = abs(slot - ENTRY_S)
        s = travel(t - te, hop + along, ACCEL if i < 3 else 0.0)
        if s < hop:
            p = lerp2(start, entry, s / hop)
        else:
            sign = 1 if slot >= ENTRY_S else -1
            p = vessel_point(ENTRY_S + sign * (s - hop))
        out.append((p, DOT_R))
    # dots still hidden under the patch are drawn too; the patch covers them
    return out


def patch_scale(t):
    if t >= 0.4:
        return 1.0
    k = t / 0.4
    # starts slightly lifted/large, presses down past rest, settles
    return 1.0 + 0.16 * math.cos(math.pi * k * 1.5) * (1 - k) ** 1.2 if k < 1 else 1.0


# ----------------------------------------------------------------- text
_text_cache = {}


def text_layer(lines):
    key = tuple(lines)
    if key in _text_cache:
        return _text_cache[key]
    up = 2
    font = ImageFont.truetype(FONT, TEXT_SIZE * up)
    asc, desc = font.getmetrics()
    line_h = int(TEXT_SIZE * 1.12 * up)
    widths = [font.getbbox(s)[2] for s in lines]
    w = max(widths) + 40 * up
    h = line_h * (len(lines) - 1) + asc + desc + 40 * up
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y = 20 * up
    for s, sw in zip(lines, widths):
        d.text(((w - sw) / 2, y), s, font=font, fill=C["text"] + (255,))
        y += line_h
    # crop to ink, keep a margin
    bb = img.getbbox()
    img = img.crop((bb[0] - 8, bb[1] - 8, bb[2] + 8, bb[3] + 8))
    _text_cache[key] = img
    return img


def draw_text(frame, lines, t, t_pop):
    if t < t_pop:
        return frame
    k = seg(t, t_pop, t_pop + 0.32)
    sc = 0.55 + 0.45 * ease_out_back(k, 2.4)
    alpha = smooth(seg(t, t_pop, t_pop + 0.12))
    layer = text_layer(lines)
    w = max(1, int(layer.width * sc / 2))
    h = max(1, int(layer.height * sc / 2))
    lay = layer.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        a = lay.getchannel("A").point(lambda v: int(v * alpha))
        lay.putalpha(a)
    frame.paste(lay, (int(TEXT_C[0] - w / 2), int(TEXT_C[1] - h / 2)), lay)
    return frame


# ----------------------------------------------------------------- frame
BASES = {}


def render(shot, t):
    if shot not in BASES:
        BASES[shot] = static_base(shot)
    img = BASES[shot].copy()
    d = ImageDraw.Draw(img)

    # liver
    lv = LIVER
    if shot == 14:
        ps = liver_pulse(t)
        if ps != 1.0:
            lv = affinity.scale(LIVER, ps, ps, origin=LIVER_C)
    fill(d, lv, C["liver"])

    # gut
    sx, sy, hw = gut_state(shot, t)
    line = gut_path(sx, sy)
    fill(d, line.buffer(hw, cap_style="round", join_style="round", quad_segs=12), C["gut"])

    # blood vessel
    fill(d, VESSEL_POLY, C["vessel"])

    if shot == 14:
        pos, ang, sc, al = tablet_state(t)
        dots = dots_shot14(t, line, hw) + survivor_dots(t)
        for p, r in dots:
            if r > 0.3:
                disc(d, p, r, C["dot"])
        if al > 0 and sc > 0.05:
            fill(d, tablet_poly(pos, ang, sc), C["tablet"])
    else:
        for p, r in stream_dots(t):
            disc(d, p, r, C["dot"])
        ps = patch_scale(t)
        disc(d, PATCH_C, PATCH_R * ps, C["pink"])

    small = img.reduce(SS)
    arr = np.asarray(small).astype(np.float32) * VIGNETTE
    frame = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8), "RGB")

    if shot == 14:
        frame = draw_text(frame, ["<1%"], t, 3.6)
    else:
        frame = draw_text(frame, ["през", "кожата"], t, 2.2)
    return frame


SHOTS = {14: 138, 19: 125}   # frames: 5.52 s and 5.0 s at 25 fps


def encode(shot):
    n = SHOTS[shot]
    out = os.path.join(HERE, f"s{shot}-graphic.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264",
           "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(n):
        fr = render(shot, f / FPS)
        if f == 0:
            fr.save(os.path.join(HERE, f"s{shot}-first.png"))
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()
    return out


def contact_sheet():
    times = {14: [0.36, 0.88, 1.60, 2.72, 4.20], 19: [0.00, 1.20, 2.40, 3.40, 4.80]}
    tw, th = 300, 533
    pad, lab = 16, 34
    sheet = Image.new("RGB", (pad + 5 * (tw + pad), 2 * (th + lab + pad) + pad), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(FONT, 22)
    for row, shot in enumerate((14, 19)):
        for col, t in enumerate(times[shot]):
            fr = render(shot, t).resize((tw, th), Image.LANCZOS)
            x = pad + col * (tw + pad)
            y = pad + row * (th + lab + pad)
            d.text((x, y), f"s{shot}  {t:.2f}s", font=font, fill=(235, 235, 235))
            sheet.paste(fr, (x, y + lab))
    sheet.save(os.path.join(HERE, "contact.jpg"), quality=92)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "stills":
        for shot, ts in ((14, [0.0, 0.8, 1.6, 2.7, 4.0]), (19, [0.0, 2.0, 4.8])):
            for t in ts:
                render(shot, t).save(os.path.join(HERE, f"test_s{shot}_{t:.2f}.png"))
    else:
        for shot in (14, 19):
            print("encoding", encode(shot))
        contact_sheet()
        print("done")
