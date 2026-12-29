"""Short 207 — 'Boom Clap' confetti pop fail (trend: lip-sync to Boom Clap and pop confetti on the beat, often a fail; virlo Dec 29 #12).
Every year Dad does the confetti at midnight; last year he popped it a minute early (nobody's forgiven him); this year he bought the biggest
confetti cannon in the shop, taller than Nan. Midnight: boom, clap. YOU CHOOSE where's Nan: A under the confetti (we found her in March) /
B on the roof (best view of the fireworks). 'Next year Dad's banned. He's already bought two.' Loops into 'Every year'. ~32s, original voice.
Chat batch 2026-12-29 for 30 Dec. Reusable: cannon(m, s, fire) confetti cannon, mound(t, cx, cz, r, h) confetti heap, popper(h) hand prop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, DAD, MUM, NAN
from v17 import pop
from v119 import confetti
from v169 import rocket, FCOL
from v96 import terrace
from v180 import clock_img
from v192 import KID, DADH, MUMH, NANH, GDH, nye_room, night_env, fam, fcam, wide_cam, cap

OUTFILE = 'Short 207 - Dads Confetti Cannon.mp4'
HOOK = None
MUSIC = 'party'; BPM = 128; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2070; HANDHELD = True; GRADE = True
CAP_FIX = {'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['confetti', 'early.', 'cannon', 'nan.', 'boom.', 'clap.', 'march.', 'roof.', 'banned.', 'two.']

PAPERC = [hexc('ff4a6a'), hexc('ffd84a'), hexc('4ab0ff'), hexc('6ad86a'), hexc('c86aff'), WHITE]

def popper(h):
    return [cyl(M(h, T(0, 0.0, 0.5), Rx(1.2), S(0.35, 1.1, 0.35)), hexc('d42a2a'), 0.2), cyl(M(h, T(0, 0.3, 1.0), Rx(1.2), S(0.4, 0.15, 0.4)), hexc('ffd84a'), 0.3)]

def cannon(m, s=1.0):
    o = [cyl(M(m, T(0, 3.2 * s, 0), Rx(-0.25), S(1.3 * s, 6.4 * s, 1.3 * s)), hexc('2a2a6a'), 0.3)]
    o += [cyl(M(m, T(0, (0.8 + i * 1.6) * s, -0.2 * i * s), Rx(-0.25), S(1.4 * s, 0.25 * s, 1.4 * s)), hexc('ffd84a'), 0.5) for i in range(4)]
    o += [box(M(m, T(0, 0.3 * s, 0), S(2.6 * s, 0.6 * s, 2.6 * s)), hexc('3a3a3a'), 0.2, 0.1)]
    return o

def mound(t, cx=0.0, cz=2.0, r=6.0, h=4.0, n=420, seed=9):
    rr = random.Random(seed); o = []
    for i in range(n):
        a = rr.uniform(0, 6.283); q = math.sqrt(rr.random())
        x = cx + math.cos(a) * r * q; z = cz + math.sin(a) * r * q * 0.7
        y = h * (1 - q * q) * rr.uniform(0.85, 1.0)
        o.append(box(M(T(x, y, z), Ry(rr.uniform(0, 3)), Rx(rr.uniform(-0.5, 0.5)), S(0.7, 0.08, 0.5)), PAPERC[i % 6], 0.2, 0))
    o.append(ball(M(T(cx, h * 0.45, cz), S(r * 0.95, h * 0.95, r * 0.66)), hexc('e86a8a'), 0.1))
    return o

def s1(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + fam(t, others=lambda i: dict(mouth='smile', eyes='happy'))
    items += character(M(T(4.4, 0, 3.0), Ry(-0.5)), DADH, dict(mouth='grin', eyes='happy', rarm=(1.9, 0.3), rprop=popper), t)
    ov = [(ui.label_tag('EVERY NEW YEAR', bg=(255, 255, 255), size=56), 540, 440)]
    if sg > 0.45: ov.append((ui.stamp('CONFETTI DAD', bg=(200, 35, 45), size=100), 540, 580, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    te = cap(G, 'early', d * 0.4)
    glare = lambda i: dict(mouth='flat', eyes='tired', hyaw=0.5)
    items = nye_room(t, nan_under=False) + fam(t, theo=glare(0), others=glare)
    items += confetti(t, te, (4.4, 4.0, 3.4), n=50, seed=3)
    ov = [(clock_img('23:59'), 540, 480), (ui.label_tag('LAST YEAR', bg=(255, 255, 255), size=56), 540, 640)]
    if sg > 0.7: ov.append((ui.stamp('NOT FORGIVEN', bg=(20, 20, 30), fg=(255, 210, 60), size=86), 540, 1350, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    tn = cap(G, 'nan', d * 0.7)
    items = nye_room(t, nan_under=False) + cannon(M(T(0.6, 0, 2.2)), 1.0)
    items += character(M(T(-1.6, 0, 3.0), Ry(0.3)), DADH, dict(mouth='grin', eyes='happy', larm=(2.4, 0.5), rarm=(1.2, 0.8)), t)
    items += character(M(T(3.0, 0, 3.2), Ry(-0.3)), NANH, dict(mouth='shock', eyes='wide', hpitch=-0.3), t)
    c = fcam([(-2.6, 0, 3.0), (4.0, 0, 3.2), (0.6, 0, 2.2)], 0.06, 0.15, 44, 1.15, 8.2)
    ov = [(ui.stamp('BIGGEST IN THE SHOP', bg=(60, 40, 140), size=80), 540, 440, 1.0, pop(t, d * 0.15))] if sg > 0.15 else []
    if t > tn - 0.05: ov.append((ui.label_tag('TALLER THAN NAN', bg=(255, 255, 255), size=58), 540, 570))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

def s4(t, d, G):
    sg = t / d
    tb = cap(G, 'boom', d * 0.35); tc = cap(G, 'clap', d * 0.7)
    yay = lambda i: dict(mouth='open', eyes='wide', larm=(2.2, 0.5), rarm=(2.2, 0.5))
    items = nye_room(t, nan_under=False) + fam(t, theo=yay(0), others=yay) + cannon(M(T(-3.0, 0, 3.6)), 1.0)
    items += confetti(t, tb, (-3.0, 6.8, 3.0), n=140, spread=1.8, seed=4, power=1.6)
    items += confetti(t, tc, (-3.0, 6.8, 3.0), n=140, spread=2.2, seed=5, power=1.8)
    fl = max(0, 0.8 - (t - tb) * 3) if t > tb else 0
    fl = max(fl, max(0, 0.8 - (t - tc) * 3) if t > tc else 0)
    ov = [(clock_img('00:00'), 540, 470)]
    if t > tb - 0.05: ov.append((ui.stamp('BOOM', bg=(200, 35, 45), size=140, rot=-8), 340, 1400, 1.0, pop(t, tb)))
    if t > tc - 0.05: ov.append((ui.stamp('CLAP', bg=(40, 120, 220), size=140, rot=8), 740, 1400, 1.0, pop(t, tc)))
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t, flash=fl), ov=ov, cap_y=1720, flash=fl * 0.7, shake=0.04 if fl > 0.1 else 0)

def s5(t, d, G):
    items = nye_room(t, nan_under=False) + mound(t, -1.0, 2.6, 7.5, 3.6)
    for x, st in ((3.6, DADH), (-5.4, MUMH)):
        items += character(M(T(x, 1.2, 4.8)), st, dict(mouth='shock', eyes='wide', jump=0.0), t)
    c = fcam([(-6.0, 0, 3.0), (5.0, 0, 3.0)], 0.1, 0.3, 48, 1.0, 7.0)
    ov = [C.choice_ov(t, d, "Where's Nan?", 'Under the confetti', 'On the roof')]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1720)

def s6(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + mound(t, -1.0, 2.6, 7.5, 3.6)
    items += character(M(T(-1.0, 0.95, 4.2)), NANH, dict(mouth='flat', eyes='open', rarm=(2.6, 0.2), larm=(0.2, 0.1)), t)
    c = fcam([(-3.2, 0, 4.2), (1.2, 0, 4.2)], 0.05, 0.2, 42, 1.25, 8.2)
    ov = [C.banner_ov(t, 'A', 'Under the confetti')]
    if sg > 0.45: ov.append((ui.stamp('FOUND: MARCH', bg=(200, 35, 45), size=100), 540, 520, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

def s7(t, d, G):
    items = terrace(t, 1, z=-2, lit=True)
    items += character(M(T(0.0, 8.75, -2.0)), NANH, dict(lleg=-1.5, rleg=-1.5, jump=-0.1, mouth='grin', eyes='happy', larm=(2.0, 0.4), rarm=(0.6, 0.3)), t)
    lights = []
    for i, (x, dt) in enumerate(((-5, 0.0), (0, 0.4), (5, 0.8), (-2.5, 1.2), (3, 1.6))):
        for k in range(3):
            it, li = rocket((x, 14.0, -9.0), t, dt + k * 1.7, FCOL[(i + k) % 5], h=5.0, r=3.6)
            items += it; lights += li
    c = dict(eye=(1.5, 12.0, 24.0), target=(0.0, 12.4, -2.0), fov=48)
    ov = [C.banner_ov(t, 'B', 'On the roof'), (ui.stamp('BEST VIEW', bg=(40, 160, 90), size=100), 540, 480, 1.0, pop(t, d * 0.4))] if t / d > 0.4 else [C.banner_ov(t, 'B', 'On the roof')]
    return dict(items=items, cam=c, env=env(NIGHT, lights=[((0, 12, 6), (1.0, 0.85, 0.6), 30)] + lights[:6], shadow_center=(0, 8, -2), shadow_size=24), ov=ov, cap_y=1640)

def s8(t, d, G):
    sg = t / d
    tt = cap(G, 'two', d * 0.75)
    items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), DADH, dict(mouth='grin', eyes='happy', larm=(1.0, 0.6), rarm=(1.0, 0.6)), t)
    if t > tt - 0.1: items += cannon(M(T(-2.6, 0, 2.8)), 0.8) + cannon(M(T(2.6, 0, 2.8)), 0.8)
    c = fcam([(-3.6, 0, 3.0), (3.6, 0, 3.0)], 0.05, 0.14, 44, 1.2, 8.6)
    ov = [(ui.stamp('BANNED', bg=(200, 35, 45), size=110), 540, 460, 1.0, pop(t, d * 0.15))] if sg > 0.15 else []
    if t > tt - 0.05: ov.append((ui.label_tag("HE'S BOUGHT TWO", bg=(255, 255, 255), size=60), 540, 600))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[n] Every year, Dad does the confetti at midnight.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Last year he popped it a minute early. [flat] Nobody's forgiven him.", fn=s2, sfx=lambda d, v: [(0.4 * d, 'pop', 0.7)]),
    dict(say="[n] This year he bought the biggest confetti cannon in the shop. [up] It's taller than Nan.", fn=s3, music=1.0),
    dict(say="[n] Midnight. [hype] Boom. Clap.", fn=s4, music=1.2, pad=0.6, sfx=lambda d, v: [(0.35 * d, 'boom', 1.0), (0.7 * d, 'boom', 1.0), (0.75 * d, 'cheer', 0.6)]),
    dict(say="[q] Where's Nan? A, under the confetti. Or B, on the roof? [n] Three, two, one.", fn=s5, pad=0.6, music=0.7),
    dict(say="[n] A. Under the confetti. [flat] We found her in March.", fn=s6, music=0.5),
    dict(say="[n] B. On the roof. [flat] She says it's the best view of the fireworks.", fn=s7, music=1.1, sfx=lambda d, v: [(0.2, 'boom', 0.6)]),
    dict(say="[n] Next year, Dad's banned. [flat] He's already bought two. [n] Because every year,", fn=s8, pad=0.2, music=1.0),
]
