"""Short 57 — Slow-motion circle-walk trend ('camera circles you in slow motion while chaos happens'): me walking through the big shop on Christmas Eve. Two dads, one turkey; trolley pile-up in the sprouts aisle; Nan crowd-surfing to the tills. YOU CHOOSE the last thing on Mum's list: the last turkey (both dads chase you, in slow motion) or the last box of crackers (the joke says 'go back for the milk'). Mum texts: you forgot the milk. ~30s loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
from lib4 import turkey, sprouts
import ui, choices as C
from v3 import NAN, DAD
from v19 import pop

OUTFILE = 'Short 57 - Slow Motion Christmas Eve Big Shop.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 80; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'northern'; SEED = 570; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['slow', 'motion.', 'turkey.', 'sprouts', 'nan,', 'tills.', 'a,', 'b,', 'crackers.', 'milk.', 'again.']

ME = dict(skin=SKIN, shirt=hexc('2f4f8f'), sleeve=hexc('2f4f8f'), pants=hexc('2b2f3a'), hair=(hexc('5c3317'), 'flat'), hat=('santa', hexc('d42a2a')), scale=0.85, seed=571)
DAD_A = dict(DAD, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), seed=572)
DAD_B = dict(skin=SKIN3, shirt=hexc('3a8f4a'), sleeve=hexc('3a8f4a'), pants=hexc('3a3f4a'), hair=(hexc('111111'), 'flat'), beard=hexc('111111'), seed=573)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']
SLOW = 0.3

def folk(i):
    rng = random.Random(500 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])), seed=510 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

# ---------- set ----------
def trolley(m):
    c = (0.7, 0.72, 0.75)
    out = [box(M(m, T(0, 2.2, 0), S(2.2, 1.6, 3.2)), c, 0.05, 0.05), box(M(m, T(0, 1.35, 0), S(2.0, 0.1, 3.0)), (0.5, 0.5, 0.52)),
           box(M(m, T(0, 3.3, -1.8), S(2.2, 0.15, 0.15)), hexc('d42a2a'))]
    for sx in (-0.9, 0.9):
        for sz in (-1.3, 1.3):
            out += [box(M(m, T(sx, 0.7, sz), S(0.1, 1.4, 0.1)), c), cyl(M(m, T(sx, 0.25, sz), Rz(math.pi / 2), S(0.5, 0.2, 0.5)), (0.1, 0.1, 0.1))]
    return out

def cracker_box(m):
    return [box(M(m, T(0, 0.5, 0), S(2.2, 1.0, 0.8)), hexc('c8283a'), 0.05, 0.1), box(M(m, T(0, 0.5, 0.41), S(1.8, 0.2, 0.02)), hexc('f2c94c'), 0.3)]

def cracker_hand(h):
    return cracker_box(M(h, T(0, 0.0, 0.6), S(0.7)))

def turkey_hand(h):
    return turkey(M(h, T(0.5, -0.9, 0.3), S(0.55)))

def shop(t):
    items = [box(M(T(0, -0.5, 0), S(70, 1, 70)), hexc('e8e8e2'))]
    for i in range(-30, 31, 3):
        items.append(box(M(T(i, 0.01, 0), S(0.05, 0.02, 70)), hexc('d0d0ca')))
    items.append(box(M(T(0, 9, -22), S(70, 18, 1)), hexc('f0f0ea')))
    rng = random.Random(3)
    cols = ['c8283a', '2e8b3a', 'f2c94c', '1e4fa0', 'f08a30', 'ffffff', '7a4fd0']
    for x in (-21, -14, 14, 21):
        for z0 in (-14, 6):
            items.append(box(M(T(x, 3.0, z0), S(2.4, 6.0, 10)), hexc('9aa0a8'), 0, 0.05))
            for lvl in range(3):
                for k in range(5):
                    items.append(box(M(T(x, 1.3 + lvl * 1.9, z0 - 4 + k * 2.0), S(2.6, 1.1, 1.6)), hexc(rng.choice(cols)), 0.05, 0.08))
    for x in (-9, 0, 9):
        items.append(box(M(T(x, 13.5, -4), S(6, 0.3, 1.2)), (1, 1, 0.95), 1.0, 0.02))
    items.append(box(M(T(0, 11, -21.3), S(16, 2.4, 0.2)), hexc('d42a2a'), 0.5, 0.05))
    for i in range(16):
        c = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)][(i + int(t * 2)) % 4]
        items.append(ball(M(T(-24 + i * 3.2, 13.0, -21.2), S(0.5)), c, 1.0))
    return items

def shop_env():
    return env(INDOOR, sun_col=(0.75, 0.74, 0.72), amb_sky=(0.62, 0.62, 0.64), amb_gnd=(0.4, 0.4, 0.4),
               lights=[((0, 12, 4), (1.0, 0.97, 0.9), 26), ((0, 12, -10), (1.0, 0.97, 0.9), 20)], shadow_center=(0, 2, 0), shadow_size=24)

def walker(t, x=0.0, z=2.0, yaw=0.0, pose=None):
    p = dict(mouth='flat', eyes='open', walk=0.8, phase=t * 9 * SLOW, hpitch=-0.05); p.update(pose or {})
    return character(M(T(x, 0, z), Ry(yaw)), ME, p, t)

def orbit_cam(t, center, r=10.0, h=2.2, ang0=0.0, speed=0.35, fov=42, th=3.0):
    r = max(r, 13.0); h = max(h, 3.6); th = max(th, 3.0); speed = min(speed, 0.14); ang0 = max(-0.45, min(0.45, ang0))
    return orbit(center, r, h, ang0 + t * speed, fov, th)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = shop(t) + walker(t, 0, 2.0)
    items += crowd(t * SLOW, 8, 0, -8, spread=(10, 3), seed=5, dance=0.6, mood='shock')
    items += trolley(M(T(-3.5, 0, -1.0), Ry(0.6 + t * 0.2), Rz(0.3)))
    c = orbit_cam(t, (0, 0, 2.0), r=lerp(12, 9, ease(sg)), ang0=-0.6, fov=40)
    ov = [tag('CHRISTMAS EVE'), tag('THE BIG SHOP', 430, dark=True)]
    if sg > 0.55: ov.append(st('SLOW MOTION', t, d * 0.55, bg=(30, 30, 40), size=110))
    return dict(items=items, cam=c, env=shop_env(), ov=ov, cap_y=1640)

def s_dads(t, d, G):
    sg = t / d
    pull = 0.4 * math.sin(t * 2.2 * SLOW * 4)
    items = shop(t) + walker(t, 0.0, -5.0)
    items += character(M(T(-2.4 + pull, 0, 0.0), Ry(math.pi / 2)), DAD_A, dict(mouth='open', eyes='wide', lean=-0.35, larm=(1.6, 0.0), rarm=(1.6, 0.0)), t)
    items += character(M(T(2.4 + pull, 0, 0.0), Ry(-math.pi / 2)), DAD_B, dict(mouth='open', eyes='wide', lean=-0.35, larm=(1.6, 0.0), rarm=(1.6, 0.0)), t)
    items += turkey(M(T(pull, 3.6, 0.0), S(0.8)))
    c = orbit_cam(t, (0, 0, 0.0), r=20, h=4.5, ang0=0.1, fov=44, th=3.0)
    ov = [tag('2 DADS'), tag('1 TURKEY', 430, dark=True)]
    return dict(items=items, cam=c, env=shop_env(), ov=ov, cap_y=1640)

def s_trolleys(t, d, G):
    sg = t / d
    items = shop(t) + walker(t, 0.0, -5.0)
    for i in range(4):
        a = i * 1.3 + t * 0.4
        items += trolley(M(T(-4 + i * 2.6, 1.0 + 0.8 * math.sin(i + t * 0.6), -1.5 + 0.4 * i), Ry(a), Rz(0.5 * math.sin(a))))
    rng = random.Random(8)
    for k in range(30):
        f = (t * 0.25 + k / 30) % 1
        items.append(ball(M(T(rng.uniform(-6, 6), 1 + 5 * math.sin(f * math.pi), rng.uniform(-3, 1)), S(0.35)), hexc('5a9a3a')))
    c = orbit_cam(t, (0, 0, -1.0), r=19, h=5.0, ang0=0.2, fov=46, th=2.8)
    ov = [tag('SPROUTS AISLE')]
    if sg > 0.35: ov.append(st('PILE-UP', t, d * 0.35, size=110))
    return dict(items=items, cam=c, env=shop_env(), ov=ov, cap_y=1640)

def s_nan(t, d, G):
    sg = t / d
    items = shop(t) + walker(t, 3.5, 5.0, yaw=-0.3)
    items += crowd(t * SLOW, 9, -2, -1, spread=(6, 3), seed=11, dance=0.4, mood='grin')
    nx = lerp(-4, 1.5, sg)
    items += character(M(T(nx - 3.0, 7.2, 1.0), Rz(-math.pi / 2 + 0.15)), NAN, dict(mouth='grin', eyes='happy', larm=(2.8, 0.6), rarm=(2.8, -0.6)), t)
    c = orbit_cam(t, (-1, 0, 0.0), r=19, h=7.0, ang0=0.0, fov=46, th=4.4)
    ov = [tag('NAN')]
    if sg > 0.3: ov.append(st('CROWD SURFING TO THE TILLS', t, d * 0.3, bg=(230, 160, 30), size=60))
    return dict(items=items, cam=c, env=shop_env(), ov=ov, cap_y=1640)

def s_choice(t, d, G):
    items = shop(t) + walker(t, 0, 2.0, pose=dict(walk=0.0, mouth='flat', eyes='look'))
    c = orbit_cam(t, (0, 0, 2.0), r=9, h=2.4, ang0=0.0, speed=0.15, fov=40)
    ov = [C.choice_ov(t, d, "Last thing on Mum's list", 'The last turkey', 'The last box of crackers', t_count=(d - 2.0) / d, step=0.45, y=1230)]
    return dict(items=items, cam=c, env=shop_env(), ov=ov, vig=0.4, cap_y=1800)

def s_A(t, d, G):
    sg = t / d
    items = shop(t)
    run = dict(walk=1.2, phase=t * 14 * SLOW)
    items += character(M(T(0, 0, 4.0), Ry(0.0)), ME, dict(run, mouth='shock', eyes='wide', rarm=(0.5, -0.3), rprop=turkey_hand), t)
    items += character(M(T(-2.2, 0, 0.4), Ry(0.15)), DAD_A, dict(run, mouth='open', eyes='wide', larm=(2.2, 0.2), rarm=(2.2, -0.2)), t)
    items += character(M(T(2.2, 0, 0.0), Ry(-0.15)), DAD_B, dict(run, mouth='open', eyes='wide', larm=(2.2, 0.2), rarm=(2.2, -0.2)), t)
    c = orbit_cam(t, (0, 0, 2.0), r=13, h=3.0, ang0=-0.4, fov=42, th=3.2)
    ov = [C.banner_ov(t, 'A', 'The last turkey')]
    if sg > 0.55: ov.append(st('STILL SLOW MOTION', t, d * 0.55, bg=(30, 30, 40), size=80))
    return dict(items=items, cam=c, env=shop_env(), ov=ov, cap_y=1640)

def s_B(t, d, G):
    sg = t / d
    items = shop(t)
    pulled = sg > 0.35
    items += character(M(T(-1.6, 0, 2.0), Ry(0.6)), ME, dict(mouth='grin' if not pulled else 'flat', eyes='happy' if not pulled else 'open', walk=0,
                       rarm=(1.6, -0.6), rprop=cracker_hand if not pulled else None), t)
    items += character(M(T(1.6, 0, 2.0), Ry(-0.6)), folk(3), dict(mouth='grin', eyes='happy', larm=(1.6, 0.6)), t)
    if pulled:
        items += [box(M(T(-0.2, 3.4, 2.4), Rz(0.6), S(1.2, 0.4, 0.4)), hexc('c8283a')), box(M(T(0.6, 3.6, 2.4), Rz(-0.5), S(1.2, 0.4, 0.4)), hexc('c8283a'))]
    c = orbit_cam(t, (0, 0, 2.0), r=10, h=2.6, ang0=0.2, fov=40, th=3.0)
    ov = [C.banner_ov(t, 'B', 'The last box of crackers')]
    if pulled: ov.append(st('JOKE: GO BACK FOR THE MILK', t, d * 0.45, bg=(30, 120, 200), size=58))
    return dict(items=items, cam=c, env=shop_env(), ov=ov, flash=0.5 * max(0, 1 - abs(sg - 0.35) / 0.04), cap_y=1640)

def s_loop(t, d, G):
    sg = t / d
    items = shop(t) + walker(t, 0, 2.0, pose=dict(walk=0.8 if sg > 0.5 else 0.0, rarm=(1.6, -0.3), rprop=lambda h: [box(M(h, T(0, 0.3, 0.5), S(0.7, 1.3, 0.12)), (0.1, 0.1, 0.12)), box(M(h, T(0, 0.3, 0.57), S(0.6, 1.1, 0.02)), (0.4, 0.7, 1.0), 0.8)]))
    items += crowd(t * SLOW, 8, 0, -8, spread=(10, 3), seed=5, dance=0.6, mood='shock')
    c = orbit_cam(t, (0, 0, 2.0), r=10, h=2.2, ang0=-0.9, fov=40)
    ov = [tag('NEW MESSAGE FROM MUM'), tag('"YOU FORGOT THE MILK"', 430, dark=True, size=52)]
    if sg > 0.55: ov.append(st('AGAIN.', t, d * 0.55, bg=(30, 30, 40), size=120))
    return dict(items=items, cam=c, env=shop_env(), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[drama] Me, walking through the big shop on Christmas Eve. [flat] In slow motion.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.55, 'boom', 0.6)]),
    dict(say="[n] Two dads. One turkey.", fn=s_dads, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] Trolley pile-up in the sprouts aisle.", fn=s_trolleys, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.35, 'boom', 0.6)]),
    dict(say="[up] Nan, crowd surfing to the tills.", fn=s_nan, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'cheer', 0.6)]),
    dict(say="[q] Last thing on Mum's list. [n] A, the last turkey. B, the last box of crackers. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, both dads are chasing you. [flat] In slow motion.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.55, 'boom', 0.5)]),
    dict(say="[n] If you picked B, you pull one in the queue. [flat] The joke says, go back for the milk.", fn=s_B, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.35, 'snap', 0.8), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Then Mum texts. You forgot the milk. [flat] So.", fn=s_loop, music=1.0, pad=0.0,
         sfx=lambda d, v: [(0.05, 'notif', 0.7), (d * 0.55, 'boom', 0.6)]),
]
