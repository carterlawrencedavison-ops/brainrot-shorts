"""Extra sets/props for shorts 4-6 + VHS post effect."""
import math, random
import numpy as np
from gl3d import T, S, Rx, Ry, Rz, M, hexc
from lib import *

# ---------------------------------------------------------------- space
def stars(n=260, r=220, seed=5, t=0.0):
    rng = random.Random(seed); out = []
    for i in range(n):
        th = rng.uniform(0, 2 * math.pi); ph = rng.uniform(-1, 1)
        x = r * math.cos(th) * math.sqrt(1 - ph * ph); y = r * ph; z = r * math.sin(th) * math.sqrt(1 - ph * ph)
        s = rng.uniform(0.5, 1.4) * (0.8 + 0.2 * math.sin(t * 3 + i))
        out.append(box(M(T(x, y, z), S(s)), (1, 1, 0.95), 1.0, 0))
    return out

def jupiter(c, R=40, spin=0.0):
    x, y, z = c
    out = [ball(M(T(x, y, z), Ry(spin), S(R * 2)), hexc('d9a066'), 0.35)]
    bands = [(-0.75, 'b07a4a'), (-0.5, 'e8c9a0'), (-0.3, 'a8643a'), (-0.1, 'f0d8b8'), (0.12, 'b8734a'), (0.32, 'e2bf92'), (0.52, '9c5a33'), (0.72, 'd8b088')]
    for fy, col in bands:
        yy = fy * R
        rr = math.sqrt(max(R * R - yy * yy, 1)) * 2 * 1.006
        out.append(cyl(M(T(x, y + yy, z), S(rr, R * 0.12, rr)), hexc(col), 0.35))
    # great red spot
    out.append(ball(M(T(x, y - 0.22 * R, z), Ry(spin + 0.6), T(0, 0, R * 0.985), S(R * 0.3, R * 0.16, R * 0.08)), hexc('c0502e'), 0.4))
    return out

def rocket(m, t=0.0, flame=True, col=WHITE):
    out = [cyl(M(m, T(0, 6, 0), S(4, 10, 4)), col),
           box(M(m, T(0, 12.5, 0), Ry(math.pi / 4), S(2.6, 3, 2.6)), hexc('d42a2a'), 0, 0.3),
           box(M(m, T(0, 14.4, 0), Ry(math.pi / 4), S(1.2, 1.2, 1.2)), hexc('d42a2a'), 0, 0.2),
           cyl(M(m, T(0, 8, 2.0), Rx(math.pi / 2), S(1.6, 0.2, 1.6)), hexc('4fa3e0'), 0.6)]
    for a in range(3):
        ang = a * 2 * math.pi / 3
        out.append(box(M(m, Ry(ang), T(0, 1.8, 2.3), S(0.4, 3.5, 2.0)), hexc('d42a2a')))
    if flame:
        f = 1 + 0.25 * math.sin(t * 40)
        out.append(box(M(m, T(0, -1.2 * f, 0), S(2.4, 2.6 * f, 2.4)), (1.0, 0.55, 0.1), 1.0, 0.2))
        out.append(box(M(m, T(0, -2.6 * f, 0), S(1.4, 2.4 * f, 1.4)), (1.0, 0.9, 0.3), 1.0, 0.2))
    return out

def key_shape(m, col=hexc('f2c94c')):
    return [box(M(m, T(0, 0.9, 0), S(1.2, 0.25, 0.2)), col, 0.25, 0.05),
            box(M(m, T(0, 1.9, 0), S(1.2, 0.25, 0.2)), col, 0.25, 0.05),
            box(M(m, T(-0.5, 1.4, 0), S(0.25, 1.2, 0.2)), col, 0.25, 0.05),
            box(M(m, T(0.5, 1.4, 0), S(0.25, 1.2, 0.2)), col, 0.25, 0.05),
            box(M(m, T(0, -0.4, 0), S(0.28, 2.5, 0.2)), col, 0.25, 0.05),
            box(M(m, T(0.3, -1.2, 0), S(0.4, 0.22, 0.2)), col, 0.25, 0.05),
            box(M(m, T(0.25, -0.75, 0), S(0.3, 0.2, 0.2)), col, 0.25, 0.05)]

def key_swarm(t, center, n=40, spread=14, seed=2, scale=1.0, speed=1.0, angry=False):
    rng = random.Random(seed); out = []
    cx, cy, cz = center
    cols = [hexc('f2c94c'), hexc('c0c6cc'), hexc('d98c4a'), hexc('9aa3ad')]
    for i in range(n):
        a = rng.uniform(0, 6.28); r = rng.uniform(0.3, 1) * spread; h = rng.uniform(-0.6, 0.6) * spread
        w = rng.uniform(0.4, 1.2) * speed
        x = cx + math.cos(a + t * w) * r; z = cz + math.sin(a + t * w) * r; y = cy + h + math.sin(t * 2 + i) * 0.8
        sp = rng.uniform(1.5, 4)
        m = M(T(x, y, z), Ry(t * sp + i), Rz(t * sp * 0.7 + i), S(scale * rng.uniform(0.7, 1.3)))
        out += key_shape(m, rng.choice(cols))
        if angry:
            out.append(box(M(m, T(-0.22, 1.5, 0.12), Rz(0.5), S(0.3, 0.08, 0.05)), (0.9, 0.1, 0.1), 1.0, 0))
            out.append(box(M(m, T(0.22, 1.5, 0.12), Rz(-0.5), S(0.3, 0.08, 0.05)), (0.9, 0.1, 0.1), 1.0, 0))
    return out

def ship_interior(t, alarm=0.0):
    red = 0.5 + 0.5 * math.sin(t * 9) if alarm else 0
    items = [box(M(T(0, -0.5, 0), S(20, 1, 16)), hexc('5b6270'), 0, 0),
             box(M(T(0, 6, -8), S(20, 12, 0.6)), hexc('c7ccd4'), 0, 0.2),
             box(M(T(-10, 6, 0), S(0.6, 12, 16)), hexc('b9bec7'), 0, 0.2),
             box(M(T(10, 6, 0), S(0.6, 12, 16)), hexc('b9bec7'), 0, 0.2),
             box(M(T(0, 12, 0), S(20, 0.6, 16)), hexc('9aa0a8'), 0, 0.2)]
    # big window on back wall (shows space colour)
    items += [box(M(T(0, 6.5, -7.6), S(11, 5.5, 0.2)), (0.02, 0.02, 0.06), 0.9, 0),
              box(M(T(0, 6.5, -7.5), S(11.6, 0.4, 0.4)), hexc('7a808a')), box(M(T(0, 9.4, -7.5), S(11.6, 0.4, 0.4)), hexc('7a808a')),
              box(M(T(0, 3.6, -7.5), S(11.6, 0.4, 0.4)), hexc('7a808a'))]
    # consoles
    for x in (-6, 0, 6):
        items += [box(M(T(x, 1.4, -5.5), S(4.5, 2.8, 2)), hexc('3b4250'), 0, 0.15),
                  box(M(T(x, 2.9, -5.2), Rx(-0.5), S(4.2, 0.2, 1.6)), hexc('2a2f3a'))]
        for k in range(4):
            c = [(1, .2, .2), (.2, 1, .4), (1, .8, .2), (.3, .6, 1)][(k + int(t * 4)) % 4]
            items.append(box(M(T(x - 1.4 + k * 0.9, 3.05, -5.0), S(0.35, 0.1, 0.35)), c, 1.0, 0))
    items.append(box(M(T(0, 11.6, 0), S(4, 0.3, 1)), (1.0, 0.25 + 0.75 * (1 - red), 0.25 + 0.75 * (1 - red)), 1.0, 0))
    return items, red

def astro(base):
    st = dict(base)
    st.update(shirt=hexc('eef0f3'), sleeve=hexc('eef0f3'), pants=hexc('eef0f3'), shoes=hexc('8a8f99'), stripe=st.get('stripe', hexc('e8702a')))
    return st

def helmet(m_head_world):
    return []

def escape_pod(m, col=hexc('e8702a')):
    return [ball(M(m, S(5)), WHITE), cyl(M(m, S(5.1, 0.6, 5.1)), col),
            cyl(M(m, T(0, 0.8, 2.3), Rx(math.pi / 2), S(1.8, 0.3, 1.8)), hexc('4fa3e0'), 0.5)]

# ---------------------------------------------------------------- bottles / home
def bottle(m, col=(0.55, 0.8, 1.0), cap=hexc('2f7de0'), label=hexc('ffffff')):
    return [cyl(M(m, T(0, 1.1, 0), S(0.9, 2.2, 0.9)), col, 0.25),
            cyl(M(m, T(0, 2.35, 0), S(0.55, 0.3, 0.55)), col, 0.25),
            cyl(M(m, T(0, 2.6, 0), S(0.42, 0.25, 0.42)), cap),
            cyl(M(m, T(0, 1.0, 0), S(0.92, 0.6, 0.92)), label, 0.2)]

def dining_table(x=0, z=0, w=8, d=5):
    return [box(M(T(x, 3.0, z), S(w, 0.35, d)), hexc('8a5a3a'), 0, 0.12)] + \
           [box(M(T(x + sx * (w / 2 - 0.5), 1.4, z + sz * (d / 2 - 0.5)), S(0.5, 2.8, 0.5)), hexc('6b4430')) for sx in (-1, 1) for sz in (-1, 1)]

def kungfu_pose(k=1.0, side=1):
    """crane-ish kung fu pose. k 0..1 blend."""
    return dict(larm=(1.6 * k, 1.3 * k) if side > 0 else (2.9 * k, -0.3 * k),
                rarm=(2.9 * k, -0.3 * k) if side > 0 else (1.6 * k, 1.3 * k),
                lleg=-1.3 * k if side > 0 else 0.15 * k, rleg=0.15 * k if side > 0 else -1.3 * k,
                brows='angry', mouth='open', lean=-0.1 * k)

# ---------------------------------------------------------------- gaming
def chest(m, open_=0.0, glow=(1.0, 0.85, 0.3)):
    out = [box(M(m, T(0, 0.8, 0), S(3, 1.6, 2)), hexc('8a5a2b'), 0, 0.15),
           box(M(m, T(0, 0.8, 1.01), S(3.05, 0.25, 0.05)), hexc('e8c34a'), 0.3, 0),
           box(M(m, T(0, 1.6, -1), Rx(-1.9 * open_), T(0, 0.35, 1), S(3.05, 0.7, 2.05)), hexc('9c6a35'), 0, 0.15),
           box(M(m, T(0, 1.2, 1.03), S(0.4, 0.5, 0.06)), hexc('e8c34a'), 0.5, 0)]
    if open_ > 0.3:
        out.append(box(M(m, T(0, 1.9, 0), S(2.4, 0.6 + open_ * 1.5, 1.4)), glow, 1.0 * open_, 0))
    return out

def token(m, spin=0.0):
    g = hexc('f5c518')
    return [cyl(M(m, Ry(spin), Rx(math.pi / 2), S(2.4, 0.35, 2.4)), g, 0.8),
            box(M(m, Ry(spin), T(0, 0.15, 0.2), S(0.9, 0.8, 0.05)), WHITE, 0.9, 0.0),
            box(M(m, Ry(spin), T(-0.2, 0.25, 0.23), S(0.2, 0.2, 0.05)), BLACK, 0, 0),
            box(M(m, Ry(spin), T(0.2, 0.25, 0.23), S(0.2, 0.2, 0.05)), BLACK, 0, 0),
            box(M(m, Ry(spin), T(0, -0.5, 0.2), Rz(0.7), S(1.6, 0.14, 0.05)), WHITE, 0.9, 0),
            box(M(m, Ry(spin), T(0, -0.5, 0.2), Rz(-0.7), S(1.6, 0.14, 0.05)), WHITE, 0.9, 0)]

def gamer_room(t, screen_col=(0.3, 0.5, 1.0), night=True, mess=0.0):
    items = room(floor=hexc('4a4f5e'), wall=hexc('2e3350'), wall2=hexc('283048'), w=24, d=20, h=12)
    items += [box(M(T(0, 2.6, -6.5), S(10, 0.3, 4)), hexc('1e1e24')),
              box(M(T(-4.6, 1.3, -6.5), S(0.4, 2.6, 3.6)), hexc('1e1e24')), box(M(T(4.6, 1.3, -6.5), S(0.4, 2.6, 3.6)), hexc('1e1e24')),
              box(M(T(0, 5.2, -7.6), S(7, 4, 0.3)), (0.05, 0.05, 0.06)), box(M(T(0, 5.2, -7.42), S(6.6, 3.6, 0.04)), screen_col, 0.95, 0),
              box(M(T(0, 3.1, -7.6), S(0.5, 1.0, 0.4)), (0.05, 0.05, 0.06))]
    # LED strip
    for i in range(12):
        c = [(1, .1, .6), (.2, .5, 1), (.6, .2, 1)][(i + int(t * 2)) % 3]
        items.append(box(M(T(-11 + i * 2, 11.5, -9.6), S(2, 0.2, 0.2)), c, 1.0, 0))
    # bed
    items += [box(M(T(8, 1.0, 3), S(6, 2, 9)), hexc('2a2f3a')), box(M(T(8, 2.2, 3.5), S(5.6, 0.5, 7.6)), hexc('3f6fb5'), 0, 0.3)]
    # energy drink cans / mess
    rng = random.Random(4)
    for i in range(int(mess * 14)):
        items.append(cyl(M(T(rng.uniform(-6, 6), 0.45, rng.uniform(-3, 5)), Rz(rng.choice([0, 1.57])), S(0.5, 0.9, 0.5)),
                         hexc(rng.choice(['3fbf5f', 'e64c4c', '4ca3e6'])), 0.1))
    return items

def gamer_chair(x, z, rot=0.0):
    b = M(T(x, 0, z), Ry(rot))
    return [box(M(b, T(0, 1.0, 0), S(0.5, 2, 0.5)), hexc('222222')),
            box(M(b, T(0, 2.0, 0), S(3.2, 0.5, 3.0)), hexc('d42a2a'), 0, 0.2),
            box(M(b, T(0, 3.3, -1.4), S(3.0, 2.6, 0.5)), hexc('d42a2a'), 0, 0.2),
            box(M(b, T(0, 3.3, -1.12), S(1.1, 2.0, 0.1)), hexc('222222'))]

def snowy_garden(t):
    items = ground(hexc('eef2f8'))
    items += building(0, -14, 18, 10, 10, hexc('b56f5a'), seed=2)
    items += [box(M(T(x, 1.2, -4), S(0.3, 2.4, 0.3)), hexc('8a6a4a')) for x in range(-14, 15, 2)]
    items += [box(M(T(0, 2.0, -4), S(30, 0.3, 0.2)), hexc('8a6a4a')), box(M(T(0, 1.0, -4), S(30, 0.3, 0.2)), hexc('8a6a4a'))]
    items += tree_pine(10, -8, 0.8, snow=True, star=False)
    items += snow(t, (0, 0, 0), 150, 30)
    return items

# ---------------------------------------------------------------- post FX
_SCAN = None
def vhs(frame, t, k=1.0, seed=0):
    global _SCAN
    H, W = frame.shape[:2]
    f = frame.astype(np.float32)
    # chroma shift
    s = int(4 * k) + 1
    f[:, s:, 0] = f[:, :-s, 0]
    f[:, :-s, 2] = f[:, s:, 2]
    # desaturate + warm
    g = f.mean(axis=2, keepdims=True)
    f = f * 0.75 + g * 0.25
    f[..., 0] *= 1.04; f[..., 2] *= 0.94
    if _SCAN is None or _SCAN.shape[0] != H:
        _SCAN = (1 - 0.12 * ((np.arange(H) % 4) < 2)).astype(np.float32)[:, None, None]
    f *= _SCAN
    rng = np.random.default_rng(int(t * 30) + seed)
    f += rng.normal(0, 7 * k, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)[:H, :W]
    # rolling tracking band
    y0 = int((t * 260) % (H + 200)) - 100
    if 0 <= y0 < H - 40:
        band = slice(y0, y0 + 40)
        f[band] = np.roll(f[band], int(12 * k), axis=1) * 1.08
    frame[:] = np.clip(f, 0, 255).astype(np.uint8)
