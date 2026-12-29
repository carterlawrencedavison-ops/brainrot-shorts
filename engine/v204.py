"""Short 204 — 'Our dog is NOT fat, he's on a diet' (trend: pet 'on a diet' meme, virlo Dec 29 #2 fresh).
Since Christmas he's eaten the turkey, Nan's slipper and a present; the vet says lose five kilos, he ate the scales.
YOU CHOOSE: A hide all the food (he found it, and next door's) / B take him to the gym (Dad lost five kilos, the dog had a nap).
Loop: 'His diet is everything. Because our dog is not fat...' ~32s, original voice. Chat batch 2026-12-29 for 30 Dec.
Reusable: chub(t, x, z, ...) chubby sitting dog with belly, treadmill(x, z, t), scales(m, broken), slipper(m), food_pile(m)."""
import math, random
from common import *
from lib2 import *
from lib4 import turkey
from lib import gift
import ui, choices as C
from v3 import lounge, lounge_env, DAD, MUM, NAN
from v17 import pop
from v123 import dg, SPOT
from v192 import cap

OUTFILE = 'Short 204 - Our Dog Is On A Diet.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2040; HANDHELD = True; GRADE = True
CAP_FIX = {'five kilos': '5 kilos', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['diet.', 'diet', 'fat.', 'turkey.', 'slipper.', 'scales.', 'gym.', 'everything.', 'nap.']

DOG = (0.0, 2.2)

def chub(t, x=DOG[0], z=DOG[1], yaw=0.0, s=1.55, sleep=False, chew=False, grump=False):
    m = M(T(x, 0, z), Ry(yaw))
    it = dg(m, t, **SPOT, sit=True, happy=(not grump and not sleep) or (chew and math.sin(t * 14) > 0), grump=grump and not chew, s=s,
            eyes='closed' if sleep else 'open', hp=0.12 * math.sin(t * 14) if chew else 0)[0]
    # the belly: one big round tum in front, wobbling
    w = 1.0 + 0.04 * math.sin(t * 7)
    it.append(ball(M(m, T(0, 1.2 * s, 0.35 * s), S(1.75 * s * w, 1.45 * s, 1.55 * s)), SPOT['c'], 0.05))
    it.append(ball(M(m, T(0, 1.15 * s, 0.95 * s), S(1.1 * s, 0.95 * s, 0.6 * s)), hexc('f2ece0'), 0.05))
    return it

def slipper(m):
    return [box(M(m, S(0.7, 0.35, 1.5)), hexc('d06a9a'), 0.05, 0.12), ball(M(m, T(0, 0.25, 0.5), S(0.5, 0.3, 0.4)), WHITE, 0.1)]

def scales(m, broken=False):
    o = [box(M(m, S(1.8, 0.3, 1.8)), hexc('e8e8ee'), 0.3, 0.08), box(M(m, T(0, 0.17, 0.55), S(0.8, 0.04, 0.4)), hexc('203040'), 0.4, 0)]
    if broken: o = [box(M(m, T(q * 0.5, 0, 0), Rz(q * 0.5), S(0.8, 0.3, 1.8)), hexc('e8e8ee'), 0.3, 0.08) for q in (-1, 1)]
    return o

def treadmill(x, z, t, on=True):
    o = [box(M(T(x, 0.35, z), S(2.6, 0.5, 5.0)), hexc('2a2a30'), 0.2, 0.08), box(M(T(x, 0.62, z), S(2.2, 0.06, 4.6)), hexc('101014'), 0.1, 0)]
    o += [box(M(T(x + q * 1.2, 2.2, z - 2.2), S(0.18, 3.6, 0.18)), hexc('9a9aa8'), 0.4) for q in (-1, 1)]
    o += [box(M(T(x, 4.0, z - 2.3), Rx(-0.4), S(2.6, 0.9, 0.3)), hexc('2a2a30'), 0.2, 0.06),
          box(M(T(x, 4.05, z - 2.12), Rx(-0.4), S(1.6, 0.5, 0.04)), (0.2, 0.9, 0.4) if on else (0.1, 0.1, 0.1), 1.0 if on else 0)]
    return o

def food_pile(m, t):
    r = random.Random(4); o = turkey(M(m, T(-0.9, 0.0, 0.4), S(0.8)))
    for i in range(10):
        col = (hexc('d42a2a'), hexc('ffd23a'), hexc('3a6ee0'), hexc('c88a3a'))[i % 4]
        o.append(box(M(m, T(r.uniform(-1.8, 1.8), 0.3 + 0.35 * (i % 3), r.uniform(-1.0, 0.6)), Ry(r.uniform(0, 3)), S(0.7, 0.6, 0.5)), col, 0.1, 0.08))
    o += gift(M(m, T(1.5, 0, -0.6), S(0.9)), hexc('2e8b3a'))
    return o

def day_env(t, warm=1.0):
    return lounge_env(t, warm)

def dog_cam(t, d, z=DOG[1], x=DOG[0], fov0=44, fov1=40):
    return frame_cam([(x - 1.9, 0, z), (x + 1.9, 0, z)], (0.0, 0.16, 1), fov=lerp(fov0, fov1, ease(t / d)), margin=1.2, height=6.4)

def s1(t, d, G):
    sg = t / d
    td = cap(G, 'diet', d * 0.65)
    items = lounge(t) + couch(0.0, -2.0, hexc('3a4a6a')) + chub(t, chew=sg < 0.4)
    ov = [(ui.label_tag('THIS IS BISCUIT', bg=(255, 255, 255), size=58), 540, 470)]
    if t > td - 0.05: ov.append((ui.stamp('ON A DIET', bg=(40, 160, 90), size=110), 540, 620, 1.0, pop(t, td)))
    elif sg > 0.25: ov.append((ui.stamp('NOT FAT', bg=(200, 35, 45), size=110, rot=5), 540, 620, 1.0, pop(t, d * 0.25)))
    return dict(items=items, cam=dog_cam(t, d), env=day_env(t), ov=ov, cap_y=1640)

def s2(t, d, G):
    tt = cap(G, 'turkey', d * 0.3); ts = cap(G, 'slipper', d * 0.55); tp = cap(G, 'presents', d * 0.8)
    items = lounge(t) + chub(t, chew=True)
    ov = [(ui.label_tag("SINCE CHRISTMAS HE'S EATEN:", bg=(20, 20, 30), fg=(255, 210, 60), size=52), 540, 440)]
    for i, (tx, lab) in enumerate(((tt, 'THE TURKEY'), (ts, "NAN'S SLIPPER"), (tp, 'A PRESENT'))):
        if t > tx - 0.05: ov.append((ui.stamp(lab, bg=(200, 35, 45), size=70, rot=(-4, 3, -2)[i]), 540, 560 + i * 120, 1.0, pop(t, tx)))
    if t > tt - 0.05 and t < ts: items += turkey(M(T(1.6, 0, 3.4), S(0.8)), eaten=min(1, (t - tt) * 0.6))
    if t > ts - 0.05: items += slipper(M(T(0.2, 2.3, 4.0), Ry(0.4 + 0.3 * math.sin(t * 9))))
    return dict(items=items, cam=dog_cam(t, d, fov0=46, fov1=42), env=day_env(t), ov=ov, cap_y=1640)

def s3(t, d, G):
    sg = t / d
    tsc = cap(G, 'scales', d * 0.75)
    items = lounge(t) + chub(t, chew=t > tsc, grump=t < tsc)
    items += scales(M(T(2.6, 0.15, 3.0)), broken=t > tsc)
    items += character(M(T(-3.2, 0, 1.8), Ry(0.5)), dict(DAD, shirt=hexc('e8eef2'), sleeve=hexc('e8eef2')), dict(mouth='open', talk=0.7, eyes='open', rarm=(1.2, 0.3)), t)
    c = frame_cam([(-3.6, 0, 1.8), (3.2, 0, 3.0)], (0.0, 0.16, 1), fov=44, margin=1.15, height=6.6)
    ov = [(ui.label_tag('THE VET: LOSE 5 KILOS', bg=(255, 255, 255), size=56), 540, 470)]
    if t > tsc - 0.05: ov.append((ui.stamp('HE ATE THE SCALES', bg=(200, 35, 45), size=84), 540, 620, 1.0, pop(t, tsc)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1640)

def s4(t, d, G):
    items = lounge(t) + chub(t, grump=True)
    items += character(M(T(-3.0, 0, 1.0), Ry(0.4)), MUM, dict(mouth='flat', eyes='open', larm=(0.9, 0.3), rarm=(0.9, 0.3)), t)
    items += character(M(T(3.0, 0, 1.0), Ry(-0.4)), DAD, dict(mouth='open', eyes='wide', larm=(0.4, 0.1), rarm=(0.4, 0.1)), t)
    c = frame_cam([(-3.4, 0, 1.0), (3.4, 0, 1.0), (0, 0, 2.2)], (0.0, 0.18, 1), fov=46, margin=1.1, height=6.0)
    ov = [C.choice_ov(t, d, 'How do we get him on a diet?', 'Hide all the food', 'Take him to the gym')]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1720)

def s5(t, d, G):
    sg = t / d
    tn = cap(G, 'next', d * 0.6)
    items = lounge(t) + chub(t, chew=True) + food_pile(M(T(0.0, 0, 4.2)), t)
    ov = [C.banner_ov(t, 'A', 'You hid all the food')]
    ov.append((ui.stamp('HE FOUND IT', bg=(200, 35, 45), size=90), 540, 560, 1.0, pop(t, d * 0.3)) if sg > 0.3 else None)
    if t > tn - 0.05: ov.append((ui.label_tag("AND NEXT DOOR'S", bg=(255, 255, 255), size=60), 540, 690))
    ov = [o for o in ov if o]
    c = frame_cam([(-2.4, 0, 2.2), (2.4, 0, 4.4)], (0.0, 0.2, 1), fov=44, margin=1.2, height=6.6)
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1640)

def s6(t, d, G):
    sg = t / d
    tn = cap(G, 'nap', d * 0.75)
    items = lounge(t, tree=False) + treadmill(-2.2, 0.8, t)
    run = dict(walk=t * 3.2, mouth='open', eyes='tired', sweat=1.0, larm=(0.5, 0.2), rarm=(0.5, 0.2))
    skinny = dict(DAD, scale=0.92) if sg > 0.5 else DAD
    items += character(M(T(-2.2, 0.65, 1.2)), skinny, run, t)
    items += chub(t, x=2.6, z=1.6, yaw=-0.3, sleep=True)
    zz = [(ui.label_tag('Z z z', bg=(255, 255, 255), size=56), 760 + int(16 * math.sin(t * 2)), 820)] if t > tn - 0.3 else []
    c = frame_cam([(-3.6, 0, 1.0), (4.2, 0, 1.6)], (0.15, 0.16, 1), fov=46, margin=1.1, height=6.4)
    ov = [C.banner_ov(t, 'B', 'You took him to the gym')]
    if sg > 0.3: ov.append((ui.stamp('DAD: -5 KG', bg=(40, 160, 90), size=86), 540, 560, 1.0, pop(t, d * 0.3)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov + zz, cap_y=1640)

def s7(t, d, G):
    sg = t / d
    te = cap(G, 'everything', d * 0.5)
    items = lounge(t) + couch(0.0, -2.0, hexc('3a4a6a')) + chub(t, chew=True) + food_pile(M(T(0.0, 0, 4.4)), t)
    ov = [(ui.label_tag('STILL ON A DIET', bg=(255, 255, 255), size=58), 540, 470)]
    if t > te - 0.05: ov.append((ui.stamp('HIS DIET: EVERYTHING', bg=(200, 35, 45), size=80), 540, 610, 1.0, pop(t, te)))
    return dict(items=items, cam=dog_cam(t, d, fov0=40, fov1=46), env=day_env(t), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[n] Our dog is not fat. [flat] He's on a diet.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Since Christmas he's eaten: the turkey. [flat] Nan's slipper. And one of the presents.", fn=s2,
         sfx=lambda d, v: [(0.3 * d, 'pop', 0.5), (0.55 * d, 'pop', 0.5), (0.8 * d, 'pop', 0.5)]),
    dict(say="[n] The vet said he needs to lose five kilos. [flat] He ate the scales.", fn=s3, sfx=lambda d, v: [(0.78 * d, 'snap', 0.6)]),
    dict(say="[q] How do we get him on a diet? A, hide all the food. Or B, take him to the gym. [n] Three, two, one.", fn=s4, pad=0.6, music=0.8),
    dict(say="[n] A. We hid all the food. [flat] He found it. He found next door's too.", fn=s5, music=0.5),
    dict(say="[n] B. The gym. [up] Dad lost five kilos. [flat] The dog had a nap.", fn=s6, music=1.0),
    dict(say="[n] So he's still on a diet. [flat] His diet is everything. [n] Because our dog", fn=s7, pad=0.2, music=1.0),
]
