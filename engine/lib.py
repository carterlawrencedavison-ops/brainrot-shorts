"""Blocky characters, props, sets for the meme shorts."""
import math, random
import numpy as np
from gl3d import T, S, Rx, Ry, Rz, M, hexc

def box(m, col, e=0.0, bevel=0.12):
    return ('box', m, col, e, bevel)
def ball(m, col, e=0.0):
    return ('ball', m, col, e, 0.0)
def cyl(m, col, e=0.0):
    return ('cyl', m, col, e, 0.0)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def eout(x):
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def lerp(a, b, t):
    return a + (b - a) * t
def lerpv(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(len(a)))

SKIN = hexc('f2c38b'); SKIN2 = hexc('c98b5a'); SKIN3 = hexc('8d5a3b'); YELLOW = hexc('f5cd30')
BLACK = (0.04, 0.04, 0.05); WHITE = (0.95, 0.95, 0.95)

# ---------------------------------------------------------------- character
def character(root, st, pose=None, t=0.0):
    """root: 4x4 at feet center, facing +z. st: style dict. pose: dict."""
    p = dict(pose or {})
    out = []
    skin = st.get('skin', YELLOW)
    shirt = st.get('shirt', hexc('2d7be0'))
    pants = st.get('pants', hexc('2f3a4a'))
    shoes = st.get('shoes', hexc('222222'))
    sc = st.get('scale', 1.0)
    root = M(root, S(sc))
    walk = p.get('walk', 0.0)          # amplitude 0..1
    ph = p.get('phase', t * 9.0)
    sw = math.sin(ph) * 0.75 * walk
    bob = abs(math.cos(ph)) * 0.12 * walk
    jy = p.get('jump', 0.0)
    lean = p.get('lean', 0.0)
    byaw = p.get('byaw', 0.0)
    body = M(root, T(0, bob + jy, 0), Ry(byaw))
    # legs (pivot at hip y=2)
    for side, ang in ((-1, sw + p.get('lleg', 0.0)), (1, -sw + p.get('rleg', 0.0))):
        lg = M(body, T(0.5 * side, 2.0, 0), Rx(ang))
        out.append(box(M(lg, T(0, -0.8, 0), S(0.98, 1.6, 0.98)), pants))
        out.append(box(M(lg, T(0, -1.8, 0.04), S(1.0, 0.4, 1.08)), shoes))
    torso = M(body, T(0, 2.0, 0), Rx(lean), Rz(p.get('roll', 0.0)))
    out.append(box(M(torso, T(0, 1.0, 0), S(2.0, 2.0, 1.0)), shirt))
    if st.get('stripe'):
        out.append(box(M(torso, T(0, 1.15, 0.505), S(2.0, 0.28, 0.02)), st['stripe'], 0, 0.0))
    if st.get('number') is not None:
        # simple 2-digit block number on chest: draw as small white bars (just a badge)
        out.append(box(M(torso, T(0, 1.05, 0.51), S(0.7, 0.7, 0.02)), st.get('numcol', WHITE), 0.2, 0.05))
    if st.get('chestface'):  # knitted-face jumper (face printed on the chest)
        cf = st['chestface']
        out.append(box(M(torso, T(0, 1.05, 0.51), S(1.2, 1.2, 0.02)), cf[0], 0, 0.05))
        for sx in (-0.25, 0.25):
            out.append(box(M(torso, T(sx, 1.25, 0.525), S(0.18, 0.2, 0.02)), (0.08, 0.06, 0.05)))
        out.append(box(M(torso, T(0, 0.78, 0.525), S(0.6, 0.1, 0.02)), (0.08, 0.06, 0.05)))
        out.append(box(M(torso, T(0, 1.62, 0.525), S(1.0, 0.18, 0.02)), cf[1]))
    if st.get('jacket'):
        out.append(box(M(torso, T(-0.6, 1.0, 0.51), S(0.7, 1.95, 0.04)), st['jacket'], 0, 0.06))
        out.append(box(M(torso, T(0.6, 1.0, 0.51), S(0.7, 1.95, 0.04)), st['jacket'], 0, 0.06))
    if st.get('tie'):
        out.append(box(M(torso, T(0, 1.2, 0.52), S(0.22, 1.2, 0.03)), st['tie'], 0, 0.03))
    # arms (pivot shoulder y=3.6)
    arm_col = st.get('sleeve', skin)
    for side, key in ((-1, 'larm'), (1, 'rarm')):
        a = p.get(key, None)
        if a is None:
            pitch = (-sw if side < 0 else sw); roll = 0.0
        else:
            pitch, roll = a
        am = M(torso, T(1.5 * side, 1.6, 0), Rx(-pitch), Rz(roll * side))
        if st.get('sleeve'):
            out.append(box(M(am, T(0, -0.55, 0), S(0.98, 1.1, 0.98)), st['sleeve']))
            out.append(box(M(am, T(0, -1.5, 0), S(0.94, 0.85, 0.94)), skin))
        else:
            out.append(box(M(am, T(0, -0.95, 0), S(0.98, 1.95, 0.98)), skin))
        if key == 'rarm':
            p['_rhand'] = M(am, T(0, -2.0, 0))
        else:
            p['_lhand'] = M(am, T(0, -2.0, 0))
    # head
    hd = M(torso, T(0, 2.0, 0), Ry(p.get('hyaw', 0.0)), Rx(p.get('hpitch', 0.0)), Rz(p.get('hroll', 0.0)))
    hs = 1.25
    out.append(box(M(hd, T(0, 0.62, 0), S(hs, hs, hs)), skin, 0, 0.18))
    out.append(box(M(hd, T(0, 0.05, 0), S(0.7, 0.2, 0.7)), skin, 0, 0.05))  # neck
    face(out, M(hd, T(0, 0.62, hs / 2)), p, t, st)
    hair = st.get('hair')
    if hair:
        hc, ht = hair
        if ht == 'flat':
            out.append(box(M(hd, T(0, 1.3, -0.05), S(1.35, 0.25, 1.38)), hc))
            out.append(box(M(hd, T(0, 0.9, -0.6), S(1.35, 0.9, 0.2)), hc))
        elif ht == 'spiky':
            out.append(box(M(hd, T(0, 1.3, 0), S(1.32, 0.22, 1.32)), hc))
            for i, (x, z) in enumerate(((-0.4, 0.3), (0.1, 0.35), (0.45, 0.1), (-0.2, -0.3), (0.3, -0.35))):
                out.append(box(M(hd, T(x, 1.45, z), Rz(0.3 * (i % 2 * 2 - 1)), S(0.35, 0.4, 0.35)), hc))
        elif ht == 'curly':
            for x in (-0.45, 0, 0.45):
                for z in (-0.45, 0, 0.45):
                    out.append(ball(M(hd, T(x, 1.33, z), S(0.62)), hc))
        elif ht == 'long':
            out.append(box(M(hd, T(0, 1.3, -0.05), S(1.38, 0.28, 1.4)), hc))
            out.append(box(M(hd, T(0, 0.35, -0.62), S(1.4, 1.8, 0.25)), hc))
            out.append(box(M(hd, T(-0.64, 0.6, -0.1), S(0.16, 1.3, 1.1)), hc))
            out.append(box(M(hd, T(0.64, 0.6, -0.1), S(0.16, 1.3, 1.1)), hc))
        elif ht == 'bun':
            out.append(box(M(hd, T(0, 1.3, -0.05), S(1.36, 0.26, 1.38)), hc))
            out.append(ball(M(hd, T(0, 1.6, -0.3), S(0.7)), hc))
    if st.get('beard'):
        bc = st['beard']
        out.append(box(M(hd, T(0, 0.12, hs / 2 + 0.08), S(1.15, 0.5, 0.18)), bc, 0, 0.08))
        out.append(box(M(hd, T(0, -0.22, hs / 2 + 0.02), S(0.9, 0.5, 0.3)), bc, 0, 0.1))
        out.append(box(M(hd, T(-0.55, 0.45, 0.25), S(0.18, 0.7, 0.7)), bc, 0, 0.05))
        out.append(box(M(hd, T(0.55, 0.45, 0.25), S(0.18, 0.7, 0.7)), bc, 0, 0.05))
    if st.get('head_extra'):
        out += st['head_extra'](hd)
    hat = st.get('hat')
    if hat:
        kind, hcol = hat[0], hat[1]
        if kind == 'cap':
            out.append(box(M(hd, T(0, 1.33, 0), S(1.36, 0.36, 1.36)), hcol))
            out.append(box(M(hd, T(0, 1.2, 0.85), S(1.2, 0.08, 0.6)), hcol))
        elif kind == 'backcap':
            out.append(box(M(hd, T(0, 1.33, 0), S(1.36, 0.36, 1.36)), hcol))
            out.append(box(M(hd, T(0, 1.2, -0.85), S(1.2, 0.08, 0.6)), hcol))
        elif kind == 'beanie':
            out.append(box(M(hd, T(0, 1.35, 0), S(1.38, 0.55, 1.38)), hcol, 0, 0.2))
            out.append(box(M(hd, T(0, 1.08, 0), S(1.42, 0.2, 1.42)), hat[2] if len(hat) > 2 else hcol))
        elif kind == 'santa':
            out.append(box(M(hd, T(0, 1.32, 0), S(1.42, 0.26, 1.42)), WHITE))
            out.append(box(M(hd, T(0, 1.65, -0.05), Rx(-0.25), S(1.1, 0.5, 1.1)), hcol))
            out.append(box(M(hd, T(0, 2.0, -0.25), Rx(-0.6), S(0.7, 0.5, 0.7)), hcol))
            out.append(ball(M(hd, T(0, 2.15, -0.6), S(0.45)), WHITE))
        elif kind == 'headband':
            out.append(box(M(hd, T(0, 1.1, 0), S(1.32, 0.2, 1.32)), hcol, 0, 0.03))
    if st.get('headphones'):
        hc = st['headphones']
        out.append(box(M(hd, T(0, 1.4, 0), S(1.5, 0.15, 0.3)), hc))
        for s in (-1, 1):
            out.append(box(M(hd, T(0.72 * s, 0.75, 0), S(0.25, 0.6, 0.55)), hc))
    if st.get('glasses'):
        gc = st['glasses']
        out.append(box(M(hd, T(0, 0.8, hs / 2 + 0.04), S(1.15, 0.32, 0.05)), gc, 0.0, 0.02))
    # hand props
    for key in ('rprop', 'lprop'):
        pr = p.get(key)
        if pr:
            hand = p['_rhand'] if key == 'rprop' else p['_lhand']
            out += pr(hand)
    return out

def face(out, f, p, t, st):
    """f: matrix at front face center of head (z outward)."""
    ex = p.get('eyes', 'open')
    blink = ((t * 0.7 + st.get('seed', 0) * 0.37) % 3.1) < 0.12 and ex == 'open'
    dz = 0.02
    gx, gy = p.get('look', (0.0, 0.0))
    for s in (-1, 1):
        x = 0.27 * s
        if ex == 'closed' or blink:
            out.append(box(M(f, T(x, 0.12, dz), S(0.26, 0.05, 0.04)), BLACK, 0, 0))
        elif ex == 'tired':
            out.append(box(M(f, T(x, 0.08, dz), S(0.24, 0.14, 0.04)), BLACK, 0, 0))
            out.append(box(M(f, T(x, 0.17, dz + 0.01), S(0.28, 0.06, 0.04)), st.get('skin', YELLOW), 0, 0))
        elif ex == 'wide':
            out.append(box(M(f, T(x, 0.13, dz), S(0.3, 0.38, 0.04)), WHITE, 0, 0))
            out.append(box(M(f, T(x + gx * 0.06, 0.12 + gy * 0.06, dz + 0.012), S(0.13, 0.15, 0.04)), BLACK, 0, 0))
        elif ex == 'happy':
            out.append(box(M(f, T(x - 0.06, 0.12, dz), Rz(0.6), S(0.16, 0.05, 0.04)), BLACK, 0, 0))
            out.append(box(M(f, T(x + 0.06, 0.12, dz), Rz(-0.6), S(0.16, 0.05, 0.04)), BLACK, 0, 0))
        else:
            out.append(box(M(f, T(x + gx * 0.04, 0.12 + gy * 0.04, dz), S(0.15, 0.27, 0.04)), BLACK, 0, 0))
            out.append(box(M(f, T(x + gx * 0.04 + 0.03, 0.19 + gy * 0.04, dz + 0.012), S(0.05, 0.06, 0.03)), WHITE, 0, 0))
    br = p.get('brows')
    if br:
        for s in (-1, 1):
            a = {'angry': 0.45, 'sad': -0.4, 'up': 0.0}[br] * s
            out.append(box(M(f, T(0.27 * s, 0.38 + (0.06 if br == 'up' else 0), dz), Rz(a), S(0.3, 0.06, 0.04)), BLACK, 0, 0))
    mo = p.get('mouth', 'smile')
    talk = p.get('talk', 0.0)
    if talk > 0:
        o = abs(math.sin(t * 17)) * talk
        if o > 0.25: mo = 'open'
    if mo == 'smile':
        out.append(box(M(f, T(0, -0.24, dz), S(0.36, 0.06, 0.04)), BLACK, 0, 0))
        out.append(box(M(f, T(-0.2, -0.2, dz), Rz(0.6), S(0.12, 0.06, 0.04)), BLACK, 0, 0))
        out.append(box(M(f, T(0.2, -0.2, dz), Rz(-0.6), S(0.12, 0.06, 0.04)), BLACK, 0, 0))
    elif mo == 'grin':
        out.append(box(M(f, T(0, -0.24, dz), S(0.5, 0.2, 0.04)), BLACK, 0, 0))
        out.append(box(M(f, T(0, -0.18, dz + 0.01), S(0.44, 0.06, 0.04)), WHITE, 0, 0))
    elif mo == 'flat':
        out.append(box(M(f, T(0, -0.24, dz), S(0.3, 0.05, 0.04)), BLACK, 0, 0))
    elif mo == 'open':
        out.append(box(M(f, T(0, -0.25, dz), S(0.3, 0.2, 0.04)), (0.25, 0.05, 0.05), 0, 0))
    elif mo == 'shock':
        out.append(box(M(f, T(0, -0.27, dz), S(0.22, 0.3, 0.04)), (0.2, 0.03, 0.03), 0, 0))
    elif mo == 'sad':
        out.append(box(M(f, T(0, -0.27, dz), S(0.3, 0.06, 0.04)), BLACK, 0, 0))
        out.append(box(M(f, T(-0.17, -0.31, dz), Rz(-0.6), S(0.12, 0.06, 0.04)), BLACK, 0, 0))
        out.append(box(M(f, T(0.17, -0.31, dz), Rz(0.6), S(0.12, 0.06, 0.04)), BLACK, 0, 0))
    elif mo == 'pant':
        o = 0.12 + 0.12 * abs(math.sin(t * 6))
        out.append(box(M(f, T(0, -0.25, dz), S(0.26, o, 0.04)), (0.25, 0.05, 0.05), 0, 0))
    if p.get('blush'):
        for s in (-1, 1):
            out.append(box(M(f, T(0.42 * s, -0.08, dz), S(0.18, 0.08, 0.03)), hexc('ff7f8a'), 0, 0))
    if p.get('sweat'):
        out.append(ball(M(f, T(0.55, 0.45 - (t * 0.8 % 0.6), 0.05), S(0.12, 0.18, 0.12)), hexc('7fd0ff'), 0.4))
    if p.get('tear'):
        for s in (-1, 1):
            out.append(box(M(f, T(0.27 * s, -0.1 - (t * 0.9 % 0.5), dz + 0.02), S(0.08, 0.18, 0.03)), hexc('6ec6ff'), 0.4, 0))

# ---------------------------------------------------------------- props
def basketball(m):
    o = hexc('e86a1c')
    return [ball(M(m, S(1.0)), o, 0.22),
            cyl(M(m, S(1.02, 0.04, 1.02)), (0.1, 0.05, 0.03)),
            cyl(M(m, Rx(math.pi / 2), S(1.02, 0.04, 1.02)), (0.1, 0.05, 0.03)),
            cyl(M(m, Rz(math.pi / 2), S(1.02, 0.04, 1.02)), (0.1, 0.05, 0.03))]

def phone_prop(screen=(0.3, 0.6, 1.0)):
    def f(hand):
        return [box(M(hand, T(0, -0.1, 0.45), Rx(-1.2), S(0.6, 1.0, 0.1)), (0.08, 0.08, 0.1), 0, 0.05),
                box(M(hand, T(0, -0.1, 0.45), Rx(-1.2), T(0, 0, -0.06), S(0.52, 0.9, 0.02)), screen, 0.9, 0)]
    return f

def controller_prop(hand):
    return [box(M(hand, T(0.0, -0.1, 0.6), S(1.3, 0.3, 0.6)), (0.12, 0.12, 0.14), 0, 0.08)]

def item_prop(col, size=(0.8, 0.8, 0.8), e=0.0):
    def f(hand):
        return [box(M(hand, T(0, -0.2, 0.5), S(*size)), col, e)]
    return f

def gift(m, col, rib=(0.95, 0.85, 0.2), s=1.0):
    return [box(M(m, S(s)), col),
            box(M(m, S(s * 1.02, s * 1.02, s * 0.18)), rib, 0.1, 0.02),
            box(M(m, S(s * 0.18, s * 1.02, s * 1.02)), rib, 0.1, 0.02),
            box(M(m, T(0, s * 0.55, 0), S(s * 0.4, s * 0.15, s * 0.4)), rib, 0.1)]

# ---------------------------------------------------------------- sets
def ground(col, size=400, y=0.0):
    return [box(M(T(0, y - 0.5, 0), S(size, 1, size)), col, 0, 0.0)]

def court(x=0, z=0, rot=0.0):
    out = []
    base = M(T(x, 0, z), Ry(rot))
    out.append(box(M(base, T(0, 0.02, 0), S(28, 0.1, 18)), hexc('2f6f8f'), 0, 0))
    out.append(box(M(base, T(0, 0.03, 0), S(22, 0.1, 14)), hexc('c95f35'), 0, 0))
    lc = (0.92, 0.92, 0.92)
    for zz in (-7, 7):
        out.append(box(M(base, T(0, 0.09, zz), S(22, 0.02, 0.2)), lc, 0.2, 0))
    for xx in (-11, 11, 0):
        out.append(box(M(base, T(xx, 0.09, 0), S(0.2, 0.02, 14)), lc, 0.2, 0))
    for s in (-1, 1):
        out += hoop(M(base, T(12.8 * s, 0, 0), Ry(-s * math.pi / 2)))
    return out

def hoop(m):
    out = [box(M(m, T(0, 4.5, -0.6), S(0.4, 9, 0.4)), (0.3, 0.3, 0.32)),
           box(M(m, T(0, 9.2, 0.2), S(4.2, 2.6, 0.2)), (0.95, 0.95, 0.97)),
           box(M(m, T(0, 9.0, 0.32), S(1.6, 1.2, 0.04)), (0.85, 0.2, 0.15), 0, 0.03)]
    for i in range(12):
        a = 2 * math.pi * i / 12
        out.append(box(M(m, T(math.cos(a) * 0.75, 8.2, 1.2 + math.sin(a) * 0.75), Ry(-a), S(0.1, 0.1, 0.45)), hexc('ff5a1f'), 0.1, 0))
        out.append(box(M(m, T(math.cos(a) * 0.6, 7.7, 1.2 + math.sin(a) * 0.6), Ry(-a), S(0.04, 0.9, 0.04)), WHITE, 0.2, 0))
    return out

def building(x, z, w, h, d, col, night=False, seed=0, win_col=(1.0, 0.85, 0.5), rot=0.0, door=True):
    rng = random.Random(seed)
    base = M(T(x, 0, z), Ry(rot))
    out = [box(M(base, T(0, h / 2, 0), S(w, h, d)), col, 0, 0.25)]
    out.append(box(M(base, T(0, h + 0.2, 0), S(w + 0.4, 0.4, d + 0.4)), tuple(c * 0.7 for c in col)))
    nx = max(1, int(w / 3)); ny = max(1, int((h - 2) / 3.2))
    for i in range(nx):
        for j in range(ny):
            wx = -w / 2 + (i + 0.5) * w / nx
            wy = 3.2 + j * 3.2
            if wy > h - 1: continue
            lit = night and rng.random() < 0.55
            c = win_col if lit else (0.35, 0.5, 0.6) if not night else (0.08, 0.1, 0.16)
            out.append(box(M(base, T(wx, wy, d / 2 + 0.03), S(1.4, 1.8, 0.1)), c, 0.95 if lit else 0.15, 0.04))
    if door:
        out.append(box(M(base, T(0, 1.3, d / 2 + 0.04), S(1.8, 2.6, 0.1)), (0.35, 0.22, 0.15)))
    return out

def streetlight(x, z, night=True, rot=0.0):
    base = M(T(x, 0, z), Ry(rot))
    out = [box(M(base, T(0, 4.5, 0), S(0.3, 9, 0.3)), (0.2, 0.2, 0.22)),
           box(M(base, T(0, 9, 0.8), S(0.3, 0.3, 1.9)), (0.2, 0.2, 0.22)),
           box(M(base, T(0, 8.8, 1.6), S(0.8, 0.25, 0.8)), (1.0, 0.85, 0.55), 1.0 if night else 0.2)]
    return out

def tree_pine(x, z, s=1.0, lights=False, t=0.0, star=True, snow=False):
    out = [box(M(T(x, 0.8 * s, z), S(0.8 * s, 1.6 * s, 0.8 * s)), (0.4, 0.25, 0.12))]
    g = hexc('1f7a3a')
    for i, (w, y) in enumerate(((5, 2.2), (4.0, 3.6), (3.0, 4.9), (1.9, 6.0), (1.0, 6.9))):
        out.append(box(M(T(x, y * s, z), Ry(0.4 * i), S(w * s, 1.3 * s, w * s)), g, 0, 0.2))
        if snow:
            out.append(box(M(T(x, (y + 0.68) * s, z), Ry(0.4 * i), S(w * 0.8 * s, 0.12 * s, w * 0.8 * s)), WHITE))
        if lights:
            n = int(w * 2)
            for k in range(n):
                a = 2 * math.pi * k / n + i
                cols = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)]
                c = cols[(k + i + int(t * 3)) % 4]
                out.append(ball(M(T(x + math.cos(a) * w * .52 * s, (y - 0.4) * s, z + math.sin(a) * w * .52 * s), S(0.32 * s)), c, 1.0))
    if star:
        out.append(box(M(T(x, 7.9 * s, z), Rz(math.pi / 4), S(0.8 * s, 0.8 * s, 0.25 * s)), (1, .85, .2), 1.0))
    return out

def snow(t, center=(0, 0, 0), n=160, area=40, seed=3, hgt=25):
    rng = random.Random(seed)
    out = []
    cx, cy, cz = center
    for i in range(n):
        x0 = rng.uniform(-area, area); z0 = rng.uniform(-area, area); sp = rng.uniform(1.2, 2.5)
        y = hgt - ((t * sp + rng.uniform(0, hgt)) % hgt)
        x = x0 + math.sin(t * 0.8 + i) * 0.6
        s = rng.uniform(0.12, 0.25)
        out.append(box(M(T(cx + x, cy + y, cz + z0), S(s)), (0.97, 0.97, 1.0), 0.6, 0))
    return out

def room(floor=hexc('b78653'), wall=hexc('e8dcc8'), wall2=None, w=24, d=20, h=11):
    wall2 = wall2 or wall
    out = [box(M(T(0, -0.5, 0), S(w, 1, d)), floor, 0, 0.0),
           box(M(T(0, h / 2, -d / 2), S(w, h, 0.5)), wall, 0, 0.0),
           box(M(T(-w / 2, h / 2, 0), S(0.5, h, d)), wall2, 0, 0.0),
           box(M(T(w / 2, h / 2, 0), S(0.5, h, d)), wall2, 0, 0.0),
           box(M(T(0, 0.3, -d / 2 + 0.3), S(w, 0.6, 0.2)), (0.95, 0.95, 0.92))]
    # floor planks
    for i in range(-int(w / 2), int(w / 2), 2):
        out.append(box(M(T(i + 1, 0.005, 0), S(0.06, 0.02, d)), tuple(c * 0.8 for c in floor), 0, 0))
    return out

def couch(x, z, col=hexc('5a6b8c'), rot=0.0):
    b = M(T(x, 0, z), Ry(rot))
    return [box(M(b, T(0, 0.8, 0), S(7, 1.6, 3)), col, 0, 0.3),
            box(M(b, T(0, 2.2, -1.2), S(7, 2.4, 0.8)), col, 0, 0.3),
            box(M(b, T(-3.3, 1.6, 0), S(0.8, 1.6, 3)), col, 0, 0.3),
            box(M(b, T(3.3, 1.6, 0), S(0.8, 1.6, 3)), col, 0, 0.3),
            box(M(b, T(-1.6, 1.75, 0.2), S(3.0, 0.4, 2.5)), tuple(min(1, c * 1.12) for c in col), 0, 0.2),
            box(M(b, T(1.6, 1.75, 0.2), S(3.0, 0.4, 2.5)), tuple(min(1, c * 1.12) for c in col), 0, 0.2)]

def tv(x, y, z, screen_col=(0.2, 0.4, 0.9), w=8, h=4.5, glow=0.9, rot=0.0):
    b = M(T(x, y, z), Ry(rot))
    return [box(M(b, S(w + 0.4, h + 0.4, 0.4)), (0.05, 0.05, 0.06), 0, 0.1),
            box(M(b, T(0, 0, 0.21), S(w, h, 0.02)), screen_col, glow, 0)]

def tv_stand(x, z, w=9):
    return [box(M(T(x, 1.0, z), S(w, 2, 2)), hexc('3b2a20'), 0, 0.15)]

def lamp(x, z, on=True, col=(1.0, 0.85, 0.6)):
    return [box(M(T(x, 2.5, z), S(0.25, 5, 0.25)), (0.2, 0.2, 0.2)),
            box(M(T(x, 5.3, z), S(1.4, 1.2, 1.4)), col, 0.9 if on else 0.1, 0.1),
            box(M(T(x, 0.1, z), S(1.2, 0.2, 1.2)), (0.2, 0.2, 0.2))]

def party_house(x, z, t, night=True, w=14, h=10, col=hexc('c9b8a6')):
    out = building(x, z, w, h, 10, col, night=False, seed=5, door=True)
    cols = [(1, .1, .6), (.1, .8, 1), (.8, .2, 1), (1, .8, .1), (.2, 1, .4)]
    for i, wx in enumerate((-4, 4)):
        for j, wy in enumerate((3.2, 6.6)):
            c = cols[(int(t * 4) + i + j * 2) % len(cols)]
            out.append(box(M(T(x + wx, wy, z + 5.05), S(2.6, 2.2, 0.1)), c, 1.0, 0.03))
    # string lights
    for k in range(14):
        c = cols[(k + int(t * 6)) % len(cols)]
        out.append(ball(M(T(x - w / 2 + k * w / 13, h - 0.6 - 0.4 * math.sin(k / 13 * math.pi), z + 5.3), S(0.35)), c, 1.0))
    return out

def party_lights(t, x, z, h=8):
    cols = [(1, .1, .6), (.1, .8, 1), (.8, .2, 1), (1, .8, .1)]
    L = []
    for i in range(3):
        c = cols[(int(t * 4) + i) % 4]
        L.append(((x + math.sin(t * 2 + i * 2) * 5, h, z + math.cos(t * 1.7 + i) * 4), tuple(v * 1.4 for v in c), 16))
    return L

def crowd(t, n, cx, cz, spread=(10, 6), seed=1, dance=1.0, face_to=None, mood='smile', hats=None, area_fn=None):
    rng = random.Random(seed)
    out = []
    shirts = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b', 'eeeeee', '444a55']
    skins = [YELLOW, SKIN, SKIN2, SKIN3]
    hairs = [None, ('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('222222', 'bun')]
    for i in range(n):
        x = cx + rng.uniform(-spread[0], spread[0]); z = cz + rng.uniform(-spread[1], spread[1])
        if area_fn: x, z = area_fn(i, rng)
        h = rng.choice(hairs)
        st = dict(shirt=hexc(rng.choice(shirts)), pants=hexc(rng.choice(['2f3a4a', '3a3a3a', '5a4a3a', '1e3a6e'])),
                  skin=rng.choice(skins), hair=(hexc(h[0]), h[1]) if h else None, seed=i, scale=rng.uniform(0.92, 1.05))
        if hats: st['hat'] = hats(rng)
        ph = rng.uniform(0, 6)
        yaw = rng.uniform(-0.5, 0.5)
        if face_to is not None:
            yaw = math.atan2(face_to[0] - x, face_to[1] - z) + rng.uniform(-0.2, 0.2)
        pose = {}
        if dance > 0:
            b = abs(math.sin(t * 6 + ph)) * 0.7 * dance
            arm = 2.6 + math.sin(t * 6 + ph) * 0.4 if (i % 3 == 0) else 0.3 + abs(math.sin(t * 6 + ph)) * 1.2
            pose = dict(jump=b, larm=(arm * dance, 0.2), rarm=(arm * dance, 0.2), mouth=mood, hroll=math.sin(t * 3 + ph) * 0.15 * dance)
        else:
            pose = dict(mouth=mood)
        out += character(M(T(x, 0, z), Ry(yaw)), st, pose, t + ph)
    return out

def road(z=0, len_=300, w=10, snowy=False):
    out = [box(M(T(0, 0.01, z), S(len_, 0.05, w)), (0.18, 0.18, 0.2) if not snowy else (0.55, 0.57, 0.62), 0, 0)]
    for i in range(-int(len_ / 2), int(len_ / 2), 6):
        out.append(box(M(T(i, 0.05, z), S(3, 0.02, 0.3)), (0.9, 0.85, 0.3), 0.2, 0))
    for s in (-1, 1):
        out.append(box(M(T(0, 0.2, z + s * (w / 2 + 1.5)), S(len_, 0.4, 3)), (0.65, 0.65, 0.68) if not snowy else WHITE, 0, 0.05))
    return out

def car(x, z, col, rot=0.0, roof=True):
    b = M(T(x, 0, z), Ry(rot))
    out = [box(M(b, T(0, 1.2, 0), S(4.2, 1.4, 8)), col, 0, 0.3)]
    if roof:
        out += [box(M(b, T(0, 2.5, -0.5), S(3.8, 1.3, 4.2)), col, 0, 0.3),
           box(M(b, T(0, 2.5, 1.62), S(3.5, 1.05, 0.05)), (0.3, 0.45, 0.6), 0.2, 0)]
    else:
        out += [box(M(b, T(0, 2.3, 1.6), Rx(-0.4), S(3.6, 1.0, 0.08)), (0.5, 0.65, 0.8), 0.3, 0)]
    for sx in (-1, 1):
        for sz in (-1, 1):
            out.append(cyl(M(b, T(sx * 2.0, 0.75, sz * 2.6), Rz(math.pi / 2), S(1.5, 0.6, 1.5)), (0.08, 0.08, 0.08)))
    for sx in (-1, 1):
        out.append(box(M(b, T(sx * 1.4, 1.4, 4.02), S(0.8, 0.4, 0.05)), (1, 1, .85), 0.9, 0))
    return out

def gym(t, crowd_n=40, cheer=0.0, seed=4, mood='smile'):
    out = [box(M(T(0, -0.5, 0), S(80, 1, 60)), hexc('d9a066'), 0, 0)]
    for i in range(-40, 40, 2):
        out.append(box(M(T(i, 0.005, 0), S(0.05, 0.02, 60)), hexc('b8834f'), 0, 0))
    out.append(box(M(T(0, 0.02, 0), S(28, 0.03, 16)), hexc('e3ad72'), 0, 0))
    lc = (0.95, 0.95, 0.95)
    for zz in (-8, 8):
        out.append(box(M(T(0, 0.05, zz), S(28, 0.02, 0.22)), lc, 0.2, 0))
    for xx in (-14, 14, 0):
        out.append(box(M(T(xx, 0.05, 0), S(0.22, 0.02, 16)), lc, 0.2, 0))
    for s in (-1, 1):
        out += hoop(M(T(15.5 * s, 0, 0), Ry(-s * math.pi / 2)))
    # back wall + bleachers
    out.append(box(M(T(0, 12, -26), S(80, 24, 1)), hexc('2a3d66'), 0, 0))
    out.append(box(M(T(-40, 12, 0), S(1, 24, 60)), hexc('2a3d66'), 0, 0))
    out.append(box(M(T(40, 12, 0), S(1, 24, 60)), hexc('2a3d66'), 0, 0))
    for r in range(4):
        out.append(box(M(T(0, 0.75 + r * 1.5, -14 - r * 2.2), S(50, 1.5 + r * 3, 2.2)), hexc('8a8f99'), 0, 0.1))
    def area(i, rng):
        r = i % 4
        return rng.uniform(-23, 23), -14 - r * 2.2
    rng = random.Random(seed)
    shirts = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b', 'eeeeee']
    for i in range(crowd_n):
        r = i % 4
        x = -23 + (i // 4) * (46 / max(1, crowd_n // 4)) + rng.uniform(-0.5, 0.5)
        z = -14 - r * 2.2
        y = 1.5 + r * 3
        st = dict(shirt=hexc(rng.choice(shirts)), skin=rng.choice([YELLOW, SKIN, SKIN2, SKIN3]), seed=i)
        ph = rng.uniform(0, 6)
        jumpy = cheer * abs(math.sin(t * 7 + ph)) * 0.8
        arms = 2.7 if cheer > 0.3 else 0.2
        out += character(M(T(x, y, z)), st, dict(jump=jumpy, larm=(arms, 0.3), rarm=(arms, 0.3), mouth=mood if cheer < 0.3 else 'open'), t + ph)
    # banners
    out.append(box(M(T(0, 17, -25.4), S(20, 3, 0.2)), hexc('e64c4c'), 0.2, 0.05))
    return out

def shopfront(x, z, col, sign_col, t=0.0, night=False):
    out = [box(M(T(x, 6, z), S(9.6, 12, 4)), col, 0, 0.2),
           box(M(T(x, 3.0, z + 2.05), S(7.0, 3.8, 0.1)), (0.6, 0.8, 0.9), 0.3, 0.02),
           box(M(T(x, 7.0, z + 2.3), S(8.5, 1.4, 0.5)), sign_col, 0.6, 0.05),
           box(M(T(x, 9.8, z + 2.05), S(2, 2, 0.1)), (0.2, 0.3, 0.4) if not night else (1, .85, .5), 0.2 if not night else 0.9, 0.02)]
    return out
