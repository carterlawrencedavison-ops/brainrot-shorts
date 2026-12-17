"""Short 81 — 'Bouncy apple' trend (forks stuck in an apple, slam it down, it bounces), Christmas family edition. Grandad grabs an apple and four forks, slams it down: it bounces. Everyone wants a go: Dad's sprout bounces into Nan's tea; Mum's Christmas pudding goes straight through the ceiling. YOU CHOOSE the last go: A the turkey (bounces out of the window, next door's dog says thank you) or B the whole Christmas tree (presents everywhere, it's still going). Nan takes every fork in the house. 'Five minutes later,' loops into 'Grandad grabs an apple. And four forks.' ~28s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge, lounge_env, kitchen, dog
from v8 import chair
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v71 import room_env
from lib4 import turkey, pudding

OUTFILE = 'Short 81 - Bouncy Apple Christmas.mp4'
HOOK = None
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 810; HANDHELD = True; GRADE = True
CAP_FIX = {'four forks.': '4 forks.'}
HIGHLIGHT = ['apple.', 'forks.', 'bounces!', 'sprout.', 'tea.', 'pudding.', 'ceiling.', 'a,', 'b,', 'window.', 'you.', 'everywhere.', 'going.', 'fork', 'later,']

GRANX = dict(GRANDAD, hat=('santa', hexc('d42a2a')))
DADX = dict(DAD, shirt=hexc('2e8b57'))
TZ = -2.0
TABLE_Y = 3.25
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.1)

# ---------- props ----------
def forks(m, r=0.7, h=0.0, k=1.0):
    """four forks stuck diagonally into an object, tines down (legs)"""
    out = []
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2
        b = M(m, T(math.cos(a) * r, h, math.sin(a) * r), Ry(-a), Rz(-0.55))
        out.append(box(M(b, T(0, -0.55 * k, 0), S(0.1, 1.3 * k, 0.1)), hexc('c8ccd4'), 0.15, 0.02))
        out.append(box(M(b, T(0, -1.25 * k, 0), S(0.32, 0.25, 0.06)), hexc('c8ccd4'), 0.15, 0.02))
    return out

def apple(m, sq=0.0):
    return [ball(M(m, T(0, 0, 0), S(1.1 * (1 + sq * 0.3), 1.0 * (1 - sq * 0.35), 1.1 * (1 + sq * 0.3))), hexc('d42a2a'), 0.05),
            box(M(m, T(0, 0.55, 0), S(0.08, 0.3, 0.08)), hexc('5a3a1a')), box(M(m, T(0.15, 0.6, 0), Rz(-0.6), S(0.3, 0.06, 0.15)), hexc('3a8f3a'))]

def bounce(t, t0, period=0.5, amp=3.0, decay=0.0):
    """height of a bouncing object after t0 (abs-sine bounces)"""
    if t < t0: return 0.0, 0.0
    u = (t - t0) / period
    hgt = abs(math.sin(u * math.pi)) * amp * math.exp(-decay * u)
    sq = max(0.0, 1 - (u % 1) * 8) if u % 1 < 0.12 or u % 1 > 0.94 else 0.0
    return hgt, sq

def tea_cup(x, y, z, splash=0.0):
    out = [cyl(M(T(x, y + 0.35, z), S(0.7, 0.7, 0.7)), WHITE), cyl(M(T(x, y + 0.68, z), S(0.6, 0.05, 0.6)), hexc('8a5a30'))]
    if splash > 0:
        for k in range(6):
            a = k * math.pi / 3
            out.append(ball(M(T(x + math.cos(a) * splash * 1.2, y + 0.8 + splash * 1.5 * (1 - splash), z + math.sin(a) * splash * 1.2), S(0.25)), hexc('a87a50')))
    return out

def sprout(m):
    return [ball(M(m, T(0, 0, 0), S(0.55)), hexc('5aa83e'), 0.05)]

def dinner(t):
    items = kitchen(t) + dining_table(0, TZ, w=8, d=3)
    return items

# ---------- shots ----------
def s_open(t, d, G):
    sg = t / d
    items = dinner(t)
    ax, az = 1.9, TZ + 0.6
    nf = min(4, int(sg * 6))
    items += apple(M(T(ax, TABLE_Y + 1.45, az)))
    if nf: items += forks(M(T(ax, TABLE_Y + 1.45, az)), k=1.0)[:nf * 2]
    items += character(M(T(-1.2, 0, TZ - 2.0), Ry(0.35)), GRANX, dict(mouth='grin', eyes='happy', larm=(1.5, 0.3), rarm=(1.5, -0.3)), t)
    c = frame_cam([(-2.2, 0, TZ - 2.0), (2.2, 0, TZ - 2.0)], (0.0, 0.35, 1), fov=38, margin=1.25, height=6.0, lift=-0.4)
    ov = [tag('BOUNCY APPLE: CHRISTMAS EDITION', size=46)]
    if sg > 0.55: ov.append(st('4 FORKS', t, d * 0.55, bg=(200, 30, 40), size=110, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

def s_bounce(t, d, G):
    sg = t / d
    items = dinner(t)
    hgt, sq = bounce(t, d * 0.25, period=0.42, amp=3.2)
    slam = t < d * 0.25
    ay = TABLE_Y + 1.45 + (2.5 * (1 - t / (d * 0.25)) if slam else hgt)
    items += apple(M(T(1.9, ay, TZ + 0.6)), sq) + forks(M(T(1.9, ay, TZ + 0.6)))
    items += character(M(T(-1.2, 0, TZ - 2.0), Ry(0.35)), GRANX, dict(mouth='shock' if not slam else 'grin', eyes='wide', larm=(2.9, 0.4), rarm=(2.9, -0.4),
                       jump=0.25 * abs(math.sin(t * 7)) if not slam else 0), t)
    c = frame_cam([(-2.2, 0, TZ - 2.0), (2.2, 0, TZ - 2.0)], (0.0, 0.3, 1), fov=38, margin=1.15, height=7.0, lift=-0.2)
    ov = []
    if not slam: ov.append(st('IT BOUNCES!', t, d * 0.25, bg=(46, 139, 58), size=110, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, shake=0.6 if abs(t - d * 0.25) < 0.12 else 0, cap_y=1720)

def s_sprout(t, d, G):
    sg = t / d
    items = dinner(t)
    t0 = d * 0.42
    sx, sz = -1.0, TZ + 0.5; cx_, cz_ = 2.6, TZ - 0.2
    if t < t0:
        p = (sx, TABLE_Y + 1.0, sz)
    else:
        u = min(1, (t - t0) / (d * 0.3))
        p = (lerp(sx, cx_, u), TABLE_Y + 1.0 + math.sin(u * math.pi) * 3.5 - u * 0.3, lerp(sz, cz_, u))
    items += sprout(M(T(*p))) + forks(M(T(*p)), r=0.3, h=0.0, k=0.55)
    splash = max(0.0, min(1, (t - t0 - d * 0.3) / 0.4)) if t > t0 + d * 0.3 else 0
    items += tea_cup(cx_, TABLE_Y, cz_, splash)
    items += character(M(T(-2.0, 0, TZ - 2.0), Ry(0.3)), DADX, dict(mouth='grin', eyes='happy', rarm=(1.6, -0.2)), t)
    items += character(M(T(2.6, 0, TZ - 2.0), Ry(-0.3)), NAN, dict(mouth='shock' if splash > 0 else 'smile', eyes='wide' if splash > 0 else 'happy'), t)
    c = frame_cam([(-3.2, 0, TZ - 2.0), (3.8, 0, TZ - 2.0)], (0.0, 0.35, 1), fov=40, margin=1.1, height=6.0, lift=-0.4)
    ov = [tag("DAD'S GO: A SPROUT")]
    if splash > 0: ov.append(st("NAN'S TEA", t, t0 + d * 0.3, bg=(140, 90, 40), size=110, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

def s_pudding(t, d, G):
    sg = t / d
    items = dinner(t)
    t0 = d * 0.35
    u = max(0.0, (t - t0) / (d * 0.3))
    py = TABLE_Y + 0.1 + (u ** 1.6) * 14 if t > t0 else TABLE_Y + 0.1
    if py < 11.8:
        m = M(T(0, py, TZ + 0.4), S(0.9))
        items += pudding(m) + forks(M(m, T(0, 0.9, 0)), r=0.85, k=0.9)
    if u > 0.55:
        items += [box(M(T(0, 11.95, TZ + 0.4), S(2.4, 0.1, 2.4)), hexc('1a1a1a'))]
    items += character(M(T(0.0, 0, TZ - 2.2), Ry(0.0)), MUM, dict(mouth='shock' if u > 0.2 else 'grin', eyes='wide', hpitch=-0.5 if u > 0.2 else 0,
                       larm=(2.4, 0.4), rarm=(2.4, -0.4)), t)
    c = frame_cam([(-2.5, 0, TZ - 2.2), (2.5, 0, TZ - 2.2)], (0.0, 0.0, 1), fov=46, margin=1.0, height=10.5, lift=0.6)
    ov = [tag("MUM'S GO: THE PUDDING")]
    if u > 0.55: ov.append(st('THROUGH THE CEILING', t, t0 + d * 0.165, bg=(30, 30, 40), size=76, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, shake=0.5 if 0.55 < u < 0.7 else 0, cap_y=1720)

def s_choice(t, d, G):
    items = dinner(t) + turkey(M(T(0, TABLE_Y, TZ + 0.3), S(0.75)))
    items += character(M(T(-2.4, 0, TZ - 2.0), Ry(0.2)), GRANX, dict(mouth='grin', eyes='wide', rarm=(1.5, -0.3)), t)
    items += character(M(T(2.4, 0, TZ - 2.0), Ry(-0.2)), NAN, dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-3.4, 0, TZ - 2.0), (3.4, 0, TZ - 2.0)], (0.0, 0.35, 1), fov=40, margin=1.1, height=6.0, lift=-0.4)
    ov = [tag('LAST GO'), C.choice_ov(t, d, 'Bounce the...', 'The turkey', 'The Christmas tree', t_count=(d - 2.0) / d, step=0.45, y=1400)]
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1830)

def s_A(t, d, G):
    sg = t / d
    items = dinner(t) + [box(M(T(5.0, 6.5, -9.9), S(5.0, 3.6, 0.2)), (0.6, 0.8, 1.0), 0.4)]
    u = min(1, sg / 0.45)
    hgt, sq = bounce(t, 0.0, period=0.38, amp=2.0)
    if u < 1:
        p = (lerp(0, 5.0, u), TABLE_Y + 0.9 + hgt + u * 3.5, lerp(TZ + 0.3, -9.5, u))
        m = M(T(*p), S(0.75))
        items += turkey(M(m, T(0, -1.0, 0))) + forks(m, r=1.2, k=1.1)
    items += character(M(T(-2.4, 0, TZ - 2.0), Ry(0.6)), GRANX, dict(mouth='shock', eyes='wide', larm=(2.6, 0.4), rarm=(2.6, -0.4)), t)
    c = frame_cam([(-3.4, 0, TZ - 2.0), (5.5, 0, TZ - 2.0)], (0.0, 0.35, 1), fov=42, margin=1.1, height=8.0, lift=-0.2)
    ov = [C.banner_ov(t, 'A', 'The turkey')]
    if sg > 0.5:
        ov.append(st("NEXT DOOR'S DOG", t, d * 0.5, bg=(46, 139, 58), size=86, y=1360))
        ov.append(tag("'THANK YOU'", 1540, dark=True, size=60))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

def s_B(t, d, G):
    sg = t / d
    items = lounge(t, tree=False)
    hgt, sq = bounce(t, d * 0.1, period=0.55, amp=2.6)
    tr = tree_pine(0.0, -3.0, 0.75, lights=True, t=t)
    items += [_shift(it, hgt) for it in tr] + forks(M(T(0.0, hgt + 0.6, -3.0)), r=1.6, k=1.3)
    rng = random.Random(3)
    for k in range(7):
        a = rng.uniform(0, 2 * math.pi); sp = rng.uniform(2.5, 5.0)
        u = max(0.0, t - d * 0.15)
        gx = math.cos(a) * sp * u; gz = -3.0 + math.sin(a) * sp * u * 0.6 + u * 1.5
        gy = max(0.5, 1.0 + 6.0 * u - 9.0 * u * u)
        items += gift(M(T(gx, gy, gz), Ry(a + u * 4), S(0.9)), hexc(['d42a2a', '2f7de0', 'f2c94c', '3a8f3a', 'b05aff', 'ff8a3a', 'ffffff'][k]))
    items += character(M(T(3.8, 0, 0.8), Ry(-0.2)), DADX, dict(mouth='shock', eyes='wide', larm=(2.6, 0.5), rarm=(2.6, -0.5)), t)
    c = frame_cam([(-3.5, 0, -3.0), (5.0, 0, 0.8)], (0.0, 0.2, 1), fov=42, margin=1.1, height=9.0)
    ov = [C.banner_ov(t, 'B', 'The Christmas tree')]
    if sg > 0.35: ov.append(st('PRESENTS EVERYWHERE', t, d * 0.35, bg=(200, 30, 40), size=76, y=1360))
    if sg > 0.7: ov.append(tag("IT'S STILL GOING", 1540, dark=True, size=60))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def _shift(it, dy):
    """move one render item up by dy (items carry their model matrix as the first element)"""
    kind, m, *rest = it
    return (kind, M(T(0, dy, 0), m), *rest)

def s_end(t, d, G):
    sg = t / d
    items = dinner(t)
    items += [box(M(T(-2.0 + 0.25 * k, TABLE_Y + 0.15 + 0.12 * (k % 3), TZ + 0.4 + 0.2 * (k % 2)), Ry(k * 0.7), S(0.12, 0.08, 1.6)), hexc('c8ccd4'), 0.15) for k in range(14)]
    items += character(M(T(-2.4, 0, TZ - 2.0), Ry(0.3)), NAN, dict(mouth='flat', eyes='tired', larm=(1.3, 0.3), rarm=(1.3, -0.3)), t)
    look = sg > 0.6
    items += character(M(T(2.6, 0, TZ - 2.0), Ry(-0.3)), GRANX, dict(mouth='grin' if look else 'sad', eyes='happy' if look else 'tired', hyaw=-0.6 if look else 0,
                       rarm=(1.6, -0.2) if look else (0.3, -0.2), rprop=(lambda h: apple(M(h, T(0, -0.2, 0.5), S(0.7)))) if look else None), t)
    c = frame_cam([(-3.6, 0, TZ - 2.0), (3.8, 0, TZ - 2.0)], (0.0, 0.35, 1), fov=40, margin=1.1, height=6.0, lift=-0.4)
    ov = [tag("NAN: EVERY FORK. CONFISCATED.", size=46)]
    if look: ov.append(st('5 MINUTES LATER...', t, d * 0.6, bg=(30, 30, 40), size=64, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] Grandad grabs an apple. [n] And four forks.", fn=s_open, music=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4)] + [(d * (k + 1) / 6, 'snap', 0.4) for k in range(4)]),
    dict(say="[up] Slams it down. [hype] It bounces!", fn=s_bounce, music=1.1,
         sfx=lambda d, v: [(d * 0.25, 'thud', 0.8), (d * 0.25, 'boom', 0.4)] + [(d * 0.25 + 0.42 * k, 'pop', 0.4) for k in range(1, 5)]),
    dict(say="[n] Now everyone wants a go. [n] Dad tries a sprout. [flat] Straight into Nan's tea.", fn=s_sprout, music=1.0,
         sfx=lambda d, v: [(d * 0.42, 'thud', 0.5), (d * 0.72, 'pop', 0.6)]),
    dict(say="[n] Mum tries the Christmas pudding. [flat] Straight through the ceiling.", fn=s_pudding, music=1.0,
         sfx=lambda d, v: [(d * 0.35, 'thud', 0.6), (d * 0.4, 'whoosh', 0.5), (d * 0.55, 'boom', 0.6)]),
    dict(say="[q] Last go. You choose. [n] A, the turkey. B, the whole Christmas tree. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, the turkey bounces out of the window. [flat] Next door's dog says thank you.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'thud', 0.5), (d * 0.42, 'snap', 0.6), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] If you picked B, the tree bounces. [up] Presents everywhere. [flat] It's still going.", fn=s_B, music=1.2,
         sfx=lambda d, v: [(d * 0.1 + 0.55 * k, 'thud', 0.5) for k in range(8)] + [(d * 0.35, 'cheer', 0.4)]),
    dict(say="[n] Nan takes every fork in the house. [flat] Five minutes later,", fn=s_end, music=0.7, pad=0.0,
         sfx=lambda d, v: [(0.05, 'scratch', 0.4), (d * 0.6, 'whoosh', 0.4)]),
]
