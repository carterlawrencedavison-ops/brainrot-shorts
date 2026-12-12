"""Props for shorts 10-14: goose, food, chess, grotto, misc."""
import math, random
from gl3d import T, S, Rx, Ry, Rz, M, hexc
from lib import *

def goose(root, t, run=0.0, bow=0.0, angry=False):
    out = []
    r = M(root, T(0, 0.15 * abs(math.sin(t * 12)) * run, 0))
    out.append(box(M(r, T(0, 1.4, 0), S(1.3, 1.2, 2.2)), WHITE, 0, 0.35))
    out.append(box(M(r, T(0, 1.6, -1.2), Rx(0.5), S(1.1, 0.5, 0.8)), hexc('dcdcdc'), 0, 0.2))
    for s in (-1, 1):
        lg = M(r, T(0.35 * s, 0.8, 0), Rx(math.sin(t * 12 + s) * 0.6 * run))
        out.append(box(M(lg, T(0, -0.4, 0), S(0.16, 0.8, 0.16)), hexc('f08a1e')))
        out.append(box(M(lg, T(0, -0.78, 0.2), S(0.45, 0.08, 0.6)), hexc('f08a1e')))
        out.append(box(M(r, T(0.68 * s, 1.5, -0.1), Rz(-0.3 * s * (1 + run * math.sin(t * 15))), S(0.12, 0.8, 1.6)), hexc('eeeeee'), 0, 0.1))
    nk = M(r, T(0, 1.9, 0.9), Rx(-0.4 + 1.3 * bow + (0.7 if run > 0.5 else 0)))
    out.append(box(M(nk, T(0, 0.9, 0), S(0.45, 1.8, 0.45)), WHITE, 0, 0.1))
    hd = M(nk, T(0, 1.9, 0.15))
    out.append(box(M(hd, S(0.6, 0.6, 0.9)), WHITE, 0, 0.15))
    out.append(box(M(hd, T(0, -0.08, 0.7), S(0.35, 0.22, 0.6)), hexc('f08a1e')))
    for s in (-1, 1):
        out.append(box(M(hd, T(0.31 * s, 0.1, 0.15), S(0.04, 0.14, 0.14)), BLACK, 0, 0))
        if angry:
            out.append(box(M(hd, T(0.31 * s, 0.24, 0.15), Rx(0.6 * s), S(0.04, 0.06, 0.24)), BLACK, 0, 0))
    return out

def turkey(m, eaten=0.0):
    out = [cyl(M(m, T(0, 0.05, 0), S(3.2, 0.12, 3.2)), WHITE)]
    if eaten < 1:
        k = 1 - eaten
        out += [ball(M(m, T(0, 0.75 * k, 0), S(2.2 * k, 1.4 * k, 1.7 * k)), hexc('c8823e'), 0.05)]
        for s in (-1, 1):
            out += [ball(M(m, T(0.9 * s * k, 0.6 * k, 0.6), S(0.7 * k, 0.6 * k, 0.9 * k)), hexc('b8732f')),
                    box(M(m, T(1.05 * s * k, 0.6 * k, 1.1), S(0.15, 0.15, 0.4)), WHITE)]
    else:
        out += [box(M(m, T(0.3 * i - 0.5, 0.2, 0.2 * (i % 2)), Rz(i), S(0.5, 0.1, 0.1)), hexc('f2ead8')) for i in range(4)]  # bones
    return out

def sprouts(m, n=7):
    out = [cyl(M(m, T(0, 0.25, 0), S(2.2, 0.5, 2.2)), hexc('e8e8f0'))]
    rng = random.Random(3)
    for i in range(n):
        out.append(ball(M(m, T(rng.uniform(-0.6, 0.6), 0.6 + rng.uniform(0, 0.2), rng.uniform(-0.6, 0.6)), S(0.5)), hexc('5aa83e')))
    return out

def pigs_blankets(m, n=8, left=None):
    left = n if left is None else left
    out = [cyl(M(m, T(0, 0.05, 0), S(2.6, 0.1, 2.6)), WHITE)]
    for i in range(left):
        a = 2 * math.pi * i / n
        out += [cyl(M(m, T(math.cos(a) * 0.75, 0.25, math.sin(a) * 0.75), Ry(-a), Rz(math.pi / 2), S(0.35, 0.8, 0.35)), hexc('b0553a')),
                box(M(m, T(math.cos(a) * 0.75, 0.32, math.sin(a) * 0.75), Ry(-a), S(0.3, 0.3, 0.5)), hexc('d9a86a'))]
    return out

def roasties(m):
    out = [cyl(M(m, T(0, 0.05, 0), S(2.4, 0.1, 2.4)), WHITE)]
    for i in range(6):
        out.append(box(M(m, T(-0.6 + (i % 3) * 0.6, 0.3, -0.3 + (i // 3) * 0.6), Ry(i), S(0.5, 0.4, 0.45)), hexc('e2a74a'), 0, 0.2))
    return out

def gravy(m):
    return [box(M(m, T(0, 0.45, 0), S(0.9, 0.7, 0.6)), WHITE, 0, 0.2), box(M(m, T(0, 0.82, 0), S(0.8, 0.05, 0.5)), hexc('6b3a1f'))]

def pudding(m, flame=False, t=0.0):
    out = [cyl(M(m, T(0, 0.05, 0), S(2.4, 0.1, 2.4)), WHITE), ball(M(m, T(0, 0.75, 0), S(1.8, 1.4, 1.8)), hexc('4a2a1a')),
           ball(M(m, T(0, 1.25, 0), S(1.4, 0.5, 1.4)), hexc('f5f0e6')),
           box(M(m, T(0.15, 1.55, 0), Rz(0.5), S(0.5, 0.08, 0.25)), hexc('2e8b3a')), ball(M(m, T(-0.05, 1.6, 0), S(0.18)), hexc('d42a2a'))]
    if flame:
        out.append(box(M(m, T(0, 1.8 + 0.1 * math.sin(t * 20), 0), S(0.8, 0.8, 0.8)), (0.4, 0.6, 1.0), 1.0, 0.2))
    return out

def plate(m, food=None):
    out = [cyl(M(m, S(1.6, 0.08, 1.6)), WHITE)]
    return out

def notepad_hand(h):
    return [box(M(h, T(0, -0.15, 0.5), Rx(-1.0), S(0.8, 1.0, 0.08)), hexc('faf4e1')), box(M(h, T(0, -0.15, 0.5), Rx(-1.0), T(0, 0.45, 0.05), S(0.82, 0.12, 0.08)), hexc('d42a2a'))]

def bowtie(hd):
    return [box(M(hd, T(-0.16, -0.08, 0.7), Rz(0.4), S(0.28, 0.2, 0.08)), hexc('d42a2a')), box(M(hd, T(0.16, -0.08, 0.7), Rz(-0.4), S(0.28, 0.2, 0.08)), hexc('d42a2a'))]

# ---------------------------------------------------------------- chess
LIGHT = hexc('f0d9b5'); DARK = hexc('8a5a3a')
def chessboard(m, sq=0.5):
    out = [box(M(m, T(0, -0.08, 0), S(sq * 8.6, 0.16, sq * 8.6)), hexc('5b3a22'))]
    for i in range(8):
        for j in range(8):
            out.append(box(M(m, T((i - 3.5) * sq, 0.01, (j - 3.5) * sq), S(sq, 0.04, sq)), LIGHT if (i + j) % 2 == 0 else DARK, 0.05, 0))
    return out

def piece(m, kind, white=True, s=1.0):
    c = hexc('f4f1ea') if white else hexc('2a2a30')
    h = {'p': 0.45, 'r': 0.6, 'n': 0.65, 'b': 0.7, 'q': 0.85, 'k': 0.95}[kind] * s
    out = [cyl(M(m, T(0, 0.06 * s, 0), S(0.36 * s, 0.12 * s, 0.36 * s)), c), cyl(M(m, T(0, h / 2, 0), S(0.22 * s, h, 0.22 * s)), c)]
    if kind == 'p': out.append(ball(M(m, T(0, h + 0.05 * s, 0), S(0.26 * s)), c))
    if kind == 'r': out.append(box(M(m, T(0, h, 0), S(0.3 * s, 0.14 * s, 0.3 * s)), c))
    if kind == 'n': out.append(box(M(m, T(0, h, 0.06 * s), Rx(-0.4), S(0.18 * s, 0.32 * s, 0.34 * s)), c))
    if kind == 'b': out.append(ball(M(m, T(0, h + 0.06 * s, 0), S(0.2 * s, 0.3 * s, 0.2 * s)), c))
    if kind == 'q': out += [ball(M(m, T(0, h + 0.05 * s, 0), S(0.3 * s)), c), ball(M(m, T(0, h + 0.22 * s, 0), S(0.1 * s)), hexc('d4af37'), 0.3)]
    if kind == 'k': out += [box(M(m, T(0, h + 0.15 * s, 0), S(0.06 * s, 0.3 * s, 0.06 * s)), c), box(M(m, T(0, h + 0.2 * s, 0), S(0.2 * s, 0.06 * s, 0.06 * s)), c)]
    return out

START = ['rnbqkbnr', 'pppppppp']
def chess_setup(m, sq=0.5, moves=None, scatter=None, t=0.0):
    """moves: dict {(file, rank): (file2, rank2, progress)}; scatter: time since board flip (pieces fly)."""
    out = []
    rng = random.Random(9)
    pcs = []
    for f in range(8):
        pcs.append((f, 0, START[0][f], True)); pcs.append((f, 1, 'p', True))
        pcs.append((f, 7, START[0][f], False)); pcs.append((f, 6, 'p', False))
    for f, r, k, w in pcs:
        x, z = (f - 3.5) * sq, (3.5 - r) * sq
        yy = 0.03
        if moves and (f, r) in moves:
            f2, r2, pr = moves[(f, r)]
            x = lerp(x, (f2 - 3.5) * sq, pr); z = lerp(z, (3.5 - r2) * sq, pr); yy += 0.6 * math.sin(math.pi * pr) * sq
        rot = M()
        if scatter is not None and scatter > 0:
            vx, vy, vz = rng.uniform(-3, 3), rng.uniform(2, 5), rng.uniform(1, 4)
            tt = scatter
            x += vx * tt; z += vz * tt; yy = max(-3.0, yy + vy * tt - 9 * tt * tt)
            rot = M(Rx(rng.uniform(3, 9) * tt), Rz(rng.uniform(3, 9) * tt))
        out += piece(M(m, T(x, yy, z), rot), k, w, sq * 1.6)
    return out

# ---------------------------------------------------------------- misc
def grotto(x, z, t):
    out = [box(M(T(x, 3, z - 2), S(10, 6, 0.5)), hexc('f5f5f5'), 0.1, 0.3),
           box(M(T(x, 6.4, z - 1), S(11, 0.8, 3)), hexc('d42a2a'), 0.1, 0.2),
           box(M(T(x, 1.0, z), S(3.5, 2, 2.4)), hexc('d42a2a'), 0, 0.2)]          # throne
    out += tree_pine(x - 4, z - 0.5, 0.6, lights=True, t=t, star=True)
    out += tree_pine(x + 4, z - 0.5, 0.6, lights=True, t=t, star=True)
    return out

SANTA = dict(skin=SKIN, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('d42a2a'), shoes=hexc('111111'), stripe=WHITE,
             beard=WHITE, hat=('santa', hexc('d42a2a')), scale=1.15, seed=77)

def circle_walk(t, center, r=1.6, speed=1.6, phase=0.0):
    a = t * speed + phase
    x = center[0] + math.cos(a) * r; z = center[2] + math.sin(a) * r
    yaw = math.atan2(-math.sin(a), math.cos(a))  # tangent heading (counter-clockwise)
    return M(T(x, 0, z), Ry(yaw + math.pi)), a

def dab_pose():
    return dict(larm=(1.6, -0.9), rarm=(1.9, 1.3), hpitch=0.6, hyaw=-0.6, mouth='grin')

def bottle_flip(m, k):
    """k 0..1 flip arc, lands upright at k=1."""
    from lib2 import bottle
    y = 3.2 * math.sin(math.pi * min(k, 1))
    return bottle(M(m, T(0, y, 0), T(0, 1.1, 0), Rx(2 * math.pi * min(k, 1)), T(0, -1.1, 0), S(0.55)))
