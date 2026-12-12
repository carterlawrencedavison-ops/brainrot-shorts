"""Short 38 — He fell into the Christmas tree... and found a secret world. ~32s, loops back to 'putting the star on the tree'."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, DAD
from v17 import LEO
from v19 import pop

OUTFILE = 'Short 38 - Secret World Inside the Christmas Tree.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 108; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 380; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['tree.', 'world.', 'star.', 'king', 'king.', 'star', 'fell.', 'houses.', 'tinsel.', 'a,', 'b,', 'stay', 'dad.']

KID = dict(LEO, scale=1.0)
def crown(hd):
    g = (1.0, 0.8, 0.15)
    out = [box(M(hd, T(0, 1.3, 0), S(1.45, 0.3, 1.45)), g, 0.3, 0.03)]
    for x in (-0.55, 0, 0.55):
        out.append(box(M(hd, T(x, 1.6, 0.62), S(0.3, 0.45, 0.1)), g, 0.3, 0.02))
    out.append(ball(M(hd, T(0, 1.35, 0.75), S(0.22)), (0.9, 0.1, 0.2), 0.6))
    return out
KING = dict(KID, head_extra=crown)
LOCAL_COLS = [hexc('c8283a'), hexc('2e8b3a'), hexc('3a6ea5'), hexc('e0a020'), hexc('8a3fb0')]
def local(i):
    c = LOCAL_COLS[i % 5]
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=c, sleeve=c, stripe=WHITE, pants=hexc('2e3a2a'),
                hat=('santa', LOCAL_COLS[(i + 2) % 5]), scale=0.62, seed=380 + i)

STAR = (1, .85, .2)
def star_item(m, s=1.0):
    return [box(M(m, Rz(math.pi / 4), S(0.8 * s, 0.8 * s, 0.25 * s)), STAR, 1.0, 0.02),
            box(M(m, S(0.4 * s, 1.25 * s, 0.22 * s)), STAR, 1.0, 0.02), box(M(m, S(1.25 * s, 0.4 * s, 0.22 * s)), STAR, 1.0, 0.02)]

# ---------- living room ----------
TREE = (-2.2, -4.6); TS = 1.05
STOOL = (1.2, -2.0)
ROOM_PTS = [(TREE[0] - 2.0, 0, TREE[1]), (TREE[0] + 1.0, 0, TREE[1]), (STOOL[0] + 1.0, 0, STOOL[1] + 0.8)]
def stool(x, z, tip=0.0):
    m = M(T(x, 0, z), Rz(tip))
    return [box(M(m, T(0, 1.6, 0), S(2.0, 0.3, 2.0)), hexc('7a5a3a'))] + \
           [box(M(m, T(sx * 0.8, 0.75, sz * 0.8), S(0.25, 1.5, 0.25)), hexc('5b3d29')) for sx in (-1, 1) for sz in (-1, 1)]

def room_items(t, star_top=False):
    items = lounge(t, tree=False) + tree_pine(TREE[0], TREE[1], TS, lights=True, t=t, star=star_top)
    items += gift(M(T(TREE[0] + 3.2, 0, TREE[1] + 2.2), Ry(0.4)), hexc('2e8b3a')) + gift(M(T(TREE[0] + 2.0, 0, TREE[1] + 3.2), Ry(-0.3)), hexc('c8283a'), s=0.7)
    return items

def s_hook(t, d, G):
    sg = t / d
    wob = math.sin(t * 7) * 0.12 * min(1, sg * 2)
    items = room_items(t) + stool(*STOOL)
    items += character(M(T(STOOL[0], 1.75, STOOL[1]), Ry(-2.2), Rz(wob)), KID,
                       dict(rarm=(2.9, 0.1), larm=(1.2, -0.6), mouth='flat', eyes='open', lean=-0.15,
                            rprop=lambda h: star_item(M(h, T(0, -0.6, 0)), 0.9)), t)
    c = frame_cam(ROOM_PTS, (0.45, 0.25, 1), fov=46, margin=1.2 - 0.12 * ease(sg), height=9.0)
    return dict(items=items, cam=c, env=lounge_env(t))

def s_fall(t, d, G):
    sg = t / d
    k = min(1, max(0, (sg - 0.15) / 0.45))
    items = room_items(t) + stool(*STOOL, tip=0.6 * k)
    pos = lerpv((STOOL[0], 1.75, STOOL[1]), (TREE[0], 3.0, TREE[1]), ease(k))
    items += character(M(T(*pos), Ry(-2.2), Rx(-1.3 * k)), KID,
                       dict(rarm=(2.9, 0.5), larm=(2.9, -0.5), mouth='shock', eyes='wide', lleg=0.6 * k, rleg=-0.4 * k), t)
    push = max(0, (sg - 0.5) / 0.5)
    c0 = frame_cam(ROOM_PTS, (0.45, 0.25, 1), fov=46, margin=1.08, height=9.0)
    c = cam_lerp((c0['eye'], c0['target']), ((TREE[0] + 1.4, 4.4, TREE[1] + 4.6), (TREE[0], 4.2, TREE[1])), ease(push), (46, 60))
    fl = max(0, (sg - 0.82) / 0.18)
    ov = []
    if 0.2 < sg < 0.8: ov.append((ui.stamp('NOOO', bg=(200, 35, 45), size=110), 540, 520, 1.0, pop(t, d * 0.2)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=fl, flash_col=(40, 120, 50), shake=0.03 if 0.4 < sg < 0.6 else 0)

# ---------- the world inside ----------
def world_env(t):
    L = [((-9, 10, -14), (1.4, 0.3, 0.3), 26), ((10, 12, -20), (0.3, 0.5, 1.5), 28), ((0, 14, 4), (1.3, 1.0, 0.4), 30), ((-14, 6, 2), (0.3, 1.2, 0.4), 22)]
    return env(INDOOR, sky_top=(0.01, 0.06, 0.03), sky_bot=(0.04, 0.16, 0.08), sun_col=(0.35, 0.38, 0.3), sun_dir=(-0.2, -1, -0.3),
               amb_sky=(0.42, 0.55, 0.45), amb_gnd=(0.16, 0.22, 0.14), lights=L, shadow_center=(0, 0, -4), shadow_size=30)

def bauble_house(x, y, z, r, col, t, seed=0):
    out = [ball(M(T(x, y + r, z), S(r)), col, 0.08)]
    out += [cyl(M(T(x, y + 2 * r + 0.3, z), S(r * 0.35, 0.6, r * 0.35)), (0.8, 0.7, 0.3), 0.2),
            box(M(T(x, y + 0.9, z + r * 0.96), S(1.0, 1.8, 0.2)), hexc('5b3d29'))]
    rng = random.Random(seed)
    for i in range(3):
        a = -0.7 + i * 0.7
        out.append(box(M(T(x + math.sin(a) * r * 0.93, y + r * (1.05 + 0.25 * (i % 2)), z + math.cos(a) * r * 0.93), Ry(a), S(0.8, 0.8, 0.2)),
                       (1.0, 0.85, 0.45), 1.0 if rng.random() < 0.9 else 0.2))
    return out

def needles(x, z, n, seed, y0=0.0, spread=3.0, h=3.0):
    rng = random.Random(seed); out = []
    for i in range(n):
        a = rng.uniform(-0.7, 0.7); b = rng.uniform(-0.7, 0.7)
        out.append(box(M(T(x + rng.uniform(-spread, spread), y0 + h / 2, z + rng.uniform(-spread, spread)), Rz(a), Rx(b), S(0.3, h * rng.uniform(0.6, 1.3), 0.3)), hexc('1f7a3a'), 0, 0.05))
    return out

def tinsel_river(t, z0=2.5, z1=-40, x=6.0):
    out = [box(M(T(x, 0.05, (z0 + z1) / 2), S(5.0, 0.1, z0 - z1)), (0.55, 0.5, 0.35), 0.25, 0)]
    for i in range(70):
        z = z0 - ((i * 0.62 + t * 3.5) % (z0 - z1))
        xx = x + math.sin(i * 1.7 + t * 2) * 2.0
        col = (1, .85, .3) if i % 3 else (0.85, 0.85, 0.95)
        out.append(box(M(T(xx, 0.18, z), Ry(i * 0.8 + t), S(0.9, 0.06, 0.18)), col, 0.9, 0))
    return out

def world(t):
    items = [box(M(T(0, -0.25, -15), S(80, 0.5, 70)), hexc('17512a'), 0, 0)]       # branch floor
    items += tinsel_river(t)
    items += bauble_house(-6.5, 0, -7, 3.2, hexc('c8283a'), t, 1) + bauble_house(-2.5, 0, -18, 4.5, hexc('3a6ea5'), t, 2)
    items += bauble_house(13, 0, -16, 3.8, hexc('e0a020'), t, 3) + bauble_house(-14, 0, -14, 3.0, hexc('8a3fb0'), t, 4)
    items += needles(-11, -3, 14, 5) + needles(12, -6, 12, 6) + needles(0, -28, 20, 7, h=5) + needles(-20, -24, 16, 8, h=5)
    cols = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)]
    for i, (x, y, z) in enumerate(((-9, 10, -14), (10, 12, -20), (0, 14, 4), (-14, 6, 2), (5, 9, -8), (-3, 11, -26))):   # fairy-light suns
        items.append(ball(M(T(x, y + 0.3 * math.sin(t * 2 + i), z), S(1.3)), cols[i % 4], 1.0))
        items.append(box(M(T(x, y + 4, z), S(0.15, 6, 0.15)), (0.1, 0.25, 0.12)))
    items += [box(M(T(0, 22, -15), Rz(0.3), S(80, 2.5, 3)), hexc('1f6a34'), 0, 0.3), box(M(T(0, 26, -30), Rz(-0.2), S(80, 3, 4)), hexc('1a5c2d'), 0, 0.3)]
    return items

LOCALS = [(-4.0, 1.8), (-2.4, 3.2), (2.6, 2.6), (4.0, 1.0), (-5.6, 0.0), (1.0, 4.2)]
def locals_(t, mood='open', cheer=0.0, face_x=0.0, face_z=6.0):
    out = []
    for i, (x, z) in enumerate(LOCALS):
        yaw = math.atan2(face_x - x, face_z - z)
        jp = cheer * abs(math.sin(t * 7 + i)) * 0.6
        arms = dict(larm=(2.8, 0.3), rarm=(2.8, -0.3)) if cheer else {}
        out += character(M(T(x, jp, z), Ry(yaw)), local(i), dict(mouth='grin' if cheer else 'open', eyes=mood, **arms), t)
    return out

def s_world(t, d, G):
    sg = t / d
    items = world(t)
    items += character(M(T(0, 0, 2.0), Ry(0.25)), KID, dict(mouth='shock', eyes='wide', hyaw=0.6 * math.sin(t * 1.5), larm=(0.5, 0.4), rarm=(0.5, -0.4)), t)
    c = cam_lerp(((2.0, 5.0, 15.5), (0, 4.6, -2.0)), ((3.0, 9.5, 21.0), (0, 6.0, -14)), ease(sg), (50, 56))
    ov = []
    if sg > 0.55: ov.append((ui.stamp('A SECRET WORLD', bg=(40, 140, 70), size=96), 540, 520, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=world_env(t), ov=ov, flash=max(0, 1 - t / 0.35), flash_col=(40, 120, 50))

def s_locals(t, d, G):
    sg = t / d
    items = world(t) + locals_(t, 'open', 0.0, 0, -1.5)
    items += character(M(T(0, 0, -1.5), Ry(0.0)), KID, dict(mouth='flat', eyes='wide'), t)
    c = frame_cam([(-5.6, 0, 0), (4.0, 0, 1.0), (0, 0, -1.5), (1.0, 0, 4.2)], (0.0, 0.35, 1), fov=46, margin=1.25, height=4.5)
    ov = []
    if sg > 0.5: ov.append((ui.label_tag('THEY LIVE IN THE BAUBLES', bg=(250, 250, 252), fg=(20, 20, 20), size=56), 540, 500))
    return dict(items=items, cam=c, env=world_env(t), ov=ov)

def s_choice(t, d, G):
    items = world(t) + locals_(t, 'open', 0.0, 0, -1.5)
    items += character(M(T(0, 0, -1.5), Ry(0.0)), KID, dict(mouth='flat', eyes='open', hyaw=0.4 * math.sin(t * 2)), t)
    c = frame_cam([(-5.6, 0, 0), (4.0, 0, 1.0), (0, 0, -1.5)], (0.2, 0.35, 1), fov=46, margin=1.3, height=4.5)
    ov = [C.choice_ov(t, d, 'Trapped in the tree. Do you...', 'Stay forever', 'Climb back out')]
    return dict(items=items, cam=c, env=world_env(t), ov=ov, cap_y=1720)

def s_stay(t, d, G):
    sg = t / d
    crowned = sg > 0.35
    items = world(t) + locals_(t, 'happy', 1.0 if crowned else 0.0, 0, -1.5)
    items += character(M(T(0, 0, -1.5), Ry(0.0)), KING if crowned else KID,
                       dict(mouth='grin', eyes='happy', larm=(2.8, 0.3), rarm=(2.8, -0.3)) if crowned else dict(mouth='open', eyes='wide'), t)
    if not crowned:
        y = 12 - 7 * ease(sg / 0.35)
        items += crown(M(T(0, y, -1.5), S(1.0)))
    c = frame_cam([(0, 0, -1.5), (-2.4, 0, 3.2), (2.6, 0, 2.6)], (0.1, 0.3, 1), fov=42, margin=1.5, height=4.5)
    ov = [C.banner_ov(t, 'A', 'You stayed')]
    if crowned: ov.append((ui.stamp('KING OF THE TREE', bg=(224, 160, 32), fg=(20, 20, 30), size=96), 540, 540, 1.0, pop(t, d * 0.35)))
    return dict(items=items, cam=c, env=world_env(t), ov=ov)

def s_out(t, d, G):
    sg = t / d
    items = room_items(t) + stool(STOOL[0] + 1.6, STOOL[1] + 1.6, 1.57)
    pk = min(1, sg / 0.4)
    items += character(M(T(TREE[0] + 1.0 + 1.0 * ease(pk), 2.2 * (1 - ease(pk)), TREE[1] + 2.4), Ry(0.6)), KID,
                       dict(mouth='flat', eyes='open', larm=(1.6, 0.2), rarm=(0.3, 0)), t)
    items += [box(M(T(TREE[0] + 1.2 + 0.4 * i, 0.15, TREE[1] + 3.0 + 0.3 * i), Rz(i), S(0.15, 0.6, 0.15)), hexc('1f7a3a')) for i in range(5)]
    c = frame_cam(ROOM_PTS + [(TREE[0] + 2.0, 0, TREE[1] + 2.4)], (0.45, 0.25, 1), fov=46, margin=1.05, height=9.0)
    ov = [C.banner_ov(t, 'B', 'You climbed out')]
    if sg > 0.45: ov.append((ui.stamp('COVERED IN NEEDLES', bg=(40, 140, 70), size=84), 540, 540, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s_loop(t, d, G):
    sg = t / d
    items = room_items(t) + stool(*STOOL)
    items += star_item(M(T(STOOL[0] + 1.4, 0.3, STOOL[1] + 1.6), Rx(-math.pi / 2)), 1.0) if sg < 0.45 else []
    if sg >= 0.45:
        items += character(M(T(STOOL[0], 1.75, STOOL[1]), Ry(-2.2)), DAD, dict(rarm=(2.9, 0.1), larm=(1.2, -0.6), mouth='flat', eyes='open',
                           rprop=lambda h: star_item(M(h, T(0, -0.6, 0)), 0.9)), t)
    else:
        items += character(M(T(STOOL[0] + 4.0 - 2.0 * sg, 0, STOOL[1] + 3.0), Ry(-2.0)), DAD, dict(walk=0.8, mouth='flat'), t)
    c = frame_cam(ROOM_PTS, (0.45, 0.25, 1), fov=46, margin=1.2, height=9.0)
    ov = []
    if sg < 0.45: ov.append((ui.label_tag('THE STAR IS STILL NOT ON', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 500))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[drama] He was only putting the star on the tree.", fn=s_hook, music=0.8),
    dict(say="[fast] Then he fell. [hype] Into the tree.", fn=s_fall, music=1.0, pad=0.7, sfx=lambda d, v: [(d * 0.2, 'whoosh', 0.7), (d * 0.85, 'boom', 0.7)]),
    dict(say="[up] And inside, there's a whole world. [n] Baubles the size of houses. A river of tinsel.", fn=s_world, music=1.0),
    dict(say="[n] Tiny people live in the baubles, [up] and they'd been waiting years for someone to fall in.", fn=s_locals, music=0.9),
    dict(say="[q] Do you stay, or climb out? [n] Three, two, one.", fn=s_choice, music=0.9, pad=0.6, sfx=lambda d, v: [(0, 'pop', 0.5)]),
    dict(say="[n] A, you stay. [hype] They make you king of the tree.", fn=s_stay, music=1.1, sfx=lambda d, v: [(d * 0.35, 'cheer', 0.6)]),
    dict(say="[n] B, you climb out, [flat] covered in pine needles.", fn=s_out, music=0.9),
    dict(say="[n] Either way, the star's still on the floor. [flat] So now Dad's trying.", fn=s_loop, music=0.8, pad=0.0),
]
