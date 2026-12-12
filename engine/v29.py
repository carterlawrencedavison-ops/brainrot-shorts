"""Short 29 — 'In this town everyone gets a sweater on December 3rd'... except Kev. Nan knits him one with his own face on it."""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v3 import lounge, lounge_env, NAN
from v21 import GRANDAD
from v19 import pop

OUTFILE = 'Short 29 - The December 3rd Sweater.mp4'
HOOK = 'IN THIS TOWN EVERYONE GETS A SWEATER…'
HOOK_BG = (190, 40, 50)
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'happy'; SEED = 290; HANDHELD = True; GRADE = True
CAP_FIX = {'Eighty three': '83', 'December third': 'December 3rd', 'Forty': '40', 'Sixty': '60', 'A hundred': '100', 'a thousand': '1000'}
HIGHLIGHT = ['kev.', 'kev', 'face', 'face.', 'sweater', 'proud,', 'coat?', 'aura', 'breaks.', 'school.', 'grandad.', 'it.', 'a,', 'b,', 'yours.']

GREY = dict(skin=SKIN, shirt=hexc('8a8f99'), sleeve=hexc('8a8f99'), pants=hexc('3a3f4a'), hair=(hexc('5c3317'), 'spiky'), seed=291)
KEV = dict(GREY, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), chestface=(SKIN, hexc('5c3317')))
KEV_COAT = dict(GREY, jacket=hexc('2b3a5a'), shirt=hexc('2b3a5a'), sleeve=hexc('2b3a5a'))
SWEATERS = ['c8283a', '2e8b3a', '1e4fa0', 'e0a030', 'b5413a', '3a8f4a', '7a2b3a', 'f0f0f0']

def townsfolk(t, n=10, face=False, z0=1.5, walk=True, seed=3, spread=11, faceto=None):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        col = hexc(SWEATERS[i % len(SWEATERS)])
        st = dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=col, sleeve=col, stripe=WHITE if not face else None, pants=hexc(rng.choice(['2f3a4a', '3a3a3a', '5a4a3a'])),
                  hat=('beanie', hexc(SWEATERS[(i + 3) % len(SWEATERS)])) if i % 2 else None,
                  hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', '8a3a1a'])), rng.choice(['flat', 'spiky', 'curly', 'long'])), seed=40 + i,
                  scale=rng.uniform(0.85, 1.05))
        if face: st['chestface'] = (SKIN, hexc('5c3317'))
        x = -spread + (2 * spread) * (i + 0.5) / n + rng.uniform(-0.8, 0.8)
        z = z0 + rng.uniform(-1.5, 1.5)
        dirn = 1 if i % 2 else -1
        if walk:
            x = ((x + dirn * t * 1.4 + 30) % 60) - 30
        yaw = (math.pi / 2 * dirn) if walk else (math.atan2(faceto[0] - x, faceto[1] - z) if faceto else rng.uniform(-0.5, 0.5))
        p = dict(walk=t * 2.2 + i if walk else 0, mouth='grin' if face else 'smile', eyes='happy' if face else 'open',
                 larm=(2.5, 0.3) if (face and i % 3 == 0) else (0.2, 0))
        out += character(M(T(x, 0, z), Ry(yaw)), st, p, t)
    return out

def street(t):
    return snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 120, 34)

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)

def nan_knit(t, tired=False, done=0.0):
    needles = lambda h: [box(M(h, T(0.15, -0.2, 0.6), Rz(0.4 + 0.3 * math.sin(t * 14)), S(0.06, 1.2, 0.06)), (0.75, 0.75, 0.8)),
                         box(M(h, T(-0.1, -0.35, 0.5), S(0.7 + 0.6 * done, 0.12 + 0.6 * done, 0.15)), hexc('c8283a'), 0, 0.3)]
    return character(M(T(-1.6, 0, 1.4), Ry(0.3)), NAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='tired' if tired else 'open',
                     rarm=(1.3 + 0.15 * math.sin(t * 14), -0.3), larm=(1.3, 0.3), rprop=needles, hpitch=0.25), t)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    kev_in = sg > 0.6
    items = street(t) + townsfolk(t)
    if kev_in:
        items += character(M(T(0, 0, 4.5)), GREY, dict(mouth='sad', eyes='tired', brows='sad', hpitch=0.3), t)
        c = frame_cam([(0, 0, 4.5)], (0.2, 0.25, 1), fov=40, margin=1.5)
    else:
        c = cam_lerp(((0, 7, 22), (0, 4, 0)), ((2, 6.6, 20), (1, 4.2, 0)), sg / 0.6, (48, 46))
    ov = [(ui.label_tag('DECEMBER 3RD', bg=(190, 40, 50), fg=(255, 255, 255), size=60), 540, 560)] if not kev_in else \
         [(ui.stamp('EXCEPT KEV', bg=(60, 60, 70), size=100), 540, 520, 1.0, pop(t, d * 0.6))]
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(-1.6, 0, 1.4), Ry(0.3)), NAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='shock' if sg > 0.45 else 'smile',
                       eyes='wide' if sg > 0.45 else 'open', larm=(2.6, 0.5) if sg > 0.45 else (0.4, 0), rarm=(2.6, -0.5) if sg > 0.45 else (0.4, 0)), t)
    c = frame_cam([(-1.6, 0, 1.4)], (0.3, 0.3, 1), fov=42, margin=1.6)
    ov = [(ui.stamp('NAN FORGOT', bg=(190, 40, 50), size=100), 540, 520, 1.0, pop(t, d * 0.55))] if sg > 0.55 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    if sg < 0.55:
        items = lounge(t) + couch(0, 1, hexc('56607a')) + nan_knit(t, tired=sg > 0.3, done=sg / 0.55)
        c = frame_cam([(-1.6, 0, 1.4)], (0.4, 0.25, 1), fov=40, margin=1.4)
        ov = [(ui.label_tag('3:00 AM', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 420)]
        e = lounge_env(t, warm=0.5)
    else:
        items = lounge(t) + character(M(T(0, 0, 3)), KEV, dict(mouth='flat', eyes='wide', larm=(0.3, 0.1), rarm=(0.3, -0.1)), t)
        k = ease((sg - 0.55) / 0.45)
        c = dict(eye=(0, lerp(4.8, 5.2, k), lerp(11, 15, k)), target=(0, lerp(3.4, 3.9, k), 3), fov=40)
        ov = [(ui.stamp('IT\'S HIS FACE', bg=(190, 40, 50), size=96), 540, 470, 1.0, pop(t, d * 0.7))] if sg > 0.7 else []
        e = lounge_env(t)
    return dict(items=items, cam=c, env=e, ov=ov)

def s4(t, d, G):
    items = lounge(t) + character(M(T(0, 0, 3)), KEV, dict(mouth='flat', eyes='wide', sweat=True), t)
    c = frame_cam([(0, 0, 3)], (0.2, 0.2, 1), fov=42, margin=1.5)
    ov = [C.choice_ov(t, d, 'Nan knitted your face on it. Do you...', 'Wear it proud', 'Hide it under your coat', t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.45, cap_y=1720)

def s5(t, d, G):
    sg = t / d
    items = street(t) + townsfolk(t, n=8, walk=False, faceto=(0, 4), seed=5, z0=-1)
    items += character(M(T(lerp(-4, 4, sg), 0, 4), Ry(math.pi / 2 - 0.4)), KEV, dict(walk=t * 2.4, mouth='grin', eyes='happy', larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)
    if sg > 0.6:
        items += character(M(T(7, 0, 6), Ry(-1.2)), NAN, dict(mouth='grin', eyes='closed', tear=True, larm=(2.6, 0.4), rarm=(2.6, -0.4)), t)
    c = frame_cam([(lerp(-4, 4, sg), 0, 4), (6, 0, 6)], (0.15, 0.2, 1), fov=46, margin=1.25)
    ov = [C.banner_ov(t, 'A', 'You wore it proud')]
    if sg > 0.3: ov.append((ui.label_tag(f'AURA  +{int(1000 * ease(min(1, (sg - 0.3) / 0.25))):,}', bg=(60, 160, 90), fg=(255, 255, 255), size=62), 540, 520))
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    broke = sg > 0.5
    st = KEV if broke else KEV_COAT
    items = street(t) + townsfolk(t, n=8, walk=False, faceto=(0, 4), seed=6, z0=-1)
    items += character(M(T(0, 0, 4)), st, dict(mouth='shock' if broke else 'flat', eyes='wide', brows='up' if broke else None, sweat=broke,
                       larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)
    if broke:
        for i in range(2):
            items.append(box(M(T(-0.9 + i * 1.8 + (1 if i else -1) * 0.8 * ease(min(1, (sg - 0.5) / 0.1)), 3.3, 4.6), S(0.6, 2.0, 0.1)), hexc('2b3a5a')))
    c = frame_cam([(0, 0, 4)], (0.1, 0.2, 1), fov=42, margin=1.6)
    ov = [C.banner_ov(t, 'B', 'You hid it under your coat')]
    if broke: ov.append((ui.stamp('ZIP: BROKEN', bg=(30, 30, 40), size=100), 540, 520, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, shake=0.02 if 0.5 < sg < 0.6 else 0)

def s7(t, d, G):
    sg = t / d
    items = street(t) + townsfolk(t, n=12, face=sg > 0.4, walk=True, seed=7)
    items += character(M(T(0, 0, 5)), KEV, dict(mouth='grin', eyes='happy', larm=(2.6, 0.3), rarm=(2.6, -0.3)), t)
    c = cam_lerp(((0, 7, 22), (0, 4.2, 2)), ((0, 8, 24), (0, 4.4, 2)), sg, (46, 50))
    ov = [(ui.label_tag('BY FRIDAY…', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.4: ov.append((ui.stamp('THE WHOLE TOWN WANTS ONE', bg=(190, 40, 50), size=70), 540, 560, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a')) + nan_knit(t, done=(t * 0.7) % 1)
    gd_needles = lambda h: [box(M(h, T(0.15, -0.2, 0.6), Rz(0.4 + 0.3 * math.sin(t * 16)), S(0.06, 1.2, 0.06)), (0.75, 0.75, 0.8))]
    items += character(M(T(1.6, 0, 1.6), Ry(-0.3)), GRANDAD, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='tired',
                       rarm=(1.3 + 0.15 * math.sin(t * 16), -0.3), larm=(1.3, 0.3), rprop=gd_needles, hpitch=0.25), t)
    for i in range(int(min(1, sg * 1.3) * 18)):
        x = -6 + (i % 6) * 2.4; y = 0.4 + (i // 6) * 0.5
        items.append(box(M(T(x, y, 6.5), S(1.8, 0.4, 1.4)), hexc(SWEATERS[i % len(SWEATERS)]), 0, 0.2))
    c = frame_cam([(-1.6, 0, 1.4), (1.6, 0, 1.6), (0, 0, 6.5)], (0.1, 0.3, 1), fov=46, margin=1.15)
    orders = [40, 60, 100][min(2, int(sg * 3.3))]
    ov = [(ui.label_tag(f'ORDERS: {orders}', bg=(60, 160, 90), fg=(255, 255, 255), size=64), 540, 420)]
    if sg > 0.75: ov.append((ui.stamp('GRANDAD: HIRED', bg=(30, 30, 40), size=86), 540, 560, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    items = street(t) + townsfolk(t, n=12, face=True, walk=False, faceto=(0, 14), seed=9, z0=0, spread=9)
    items += character(M(T(0, 0, 5)), KEV, dict(mouth='grin', eyes='happy', larm=(2.6, 0.3), rarm=(2.6, -0.3), jump=0.4 * abs(math.sin(t * 5))), t)
    c = cam_lerp(((0, 5, 18), (0, 4.4, 2)), ((0, 9, 22), (0, 4.0, 1)), sg, (48, 52))
    ov = [(ui.label_tag('DECEMBER 3RD · NEXT YEAR', bg=(190, 40, 50), fg=(255, 255, 255), size=56), 540, 420)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s10(t, d, G):
    items = lounge(t) + character(M(T(0, 0, 3)), KEV, dict(mouth='grin', eyes='happy'), t)
    c = frame_cam([(0, 0, 3)], (0.2, 0.25, 1), fov=42, margin=1.6)
    ov = [(C.choice_card('Wear it proud or hide it? Comment below', 'Wear it proud', 'Hide it under your coat', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[up] In this town, everyone gets a sweater on December third. [n] Red ones. Green ones. Ones with reindeer on. [drama] Everyone, except Kev.", fn=s1,
         sfx=lambda d, v: [(d * 0.6, 'boom', 0.7)]),
    dict(say="[n] Kev's nan forgot. [flat] Nan never forgets. [q] But Nan forgot. [n] Eighty three years, and she's never missed one.", fn=s2, music=0.5,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.5)]),
    dict(say="[n] So she stays up all night. [fast] Knit, knit, knit. [up] By morning, it's ready. [drama] It's a giant knitted picture of Kev's own face.", fn=s3,
         music=0.7, sfx=lambda d, v: [(d * 0.55, 'whoosh', 0.5), (d * 0.7, 'boom', 0.8)]),
    dict(say="[q] So, do you wear it proud, [up] or hide it under your coat? [n] Choose wisely. [fast] Three, two, one.", fn=s4, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [up] you walk down the high street with your own face on your chest. [hype] Aura plus a thousand. [up] People ask for selfies. [n] Nan cries happy tears.", fn=s5,
         music=0.9, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.3, 'ding', 0.6)]),
    dict(say="[n] If you picked B, [flat] you zip your coat right up to your chin. [n] Then the zip breaks. [drama] In front of the whole school.", fn=s6,
         music=0.6, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'boom', 0.8)]),
    dict(say="[n] Kev picks A. [up] And by Friday, [hype] the whole town wants one. [n] There's a queue outside Nan's house.", fn=s7, music=1.1,
         sfx=lambda d, v: [(d * 0.4, 'cheer', 0.6)]),
    dict(say="[n] Nan's taking orders. [fast] Forty sweaters. Sixty. A hundred. [flat] She's had to hire Grandad.", fn=s8, music=1.0,
         sfx=lambda d, v: [(d * k / 3.3, 'cash', 0.4) for k in range(1, 3)] + [(d * 0.75, 'boom', 0.5)]),
    dict(say="[n] Now, in this town, everyone gets a sweater on December third. [up] And every single one, [hype] has Kev's face on it. [flat] Even the mayor's.", fn=s9, music=1.2,
         sfx=[(0.3, 'riser', 0.4)]),
    dict(say="[q] Wear it proud, or hide it? [n] Comment A or B. [flat] Nan's already knitting yours.", fn=s10, pad=1.5, music=1.0),
]
