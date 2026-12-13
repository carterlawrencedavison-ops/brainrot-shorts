"""Short 45 — First to React Loses: Christmas dinner edition. ~30s trend loop, YOU CHOOSE; last line runs into the first."""
import math, random
from common import *
from lib2 import *
from lib4 import gravy, sprouts
import ui, choices as C
from v3 import lounge, lounge_env, dog
from v19 import pop
from v26 import SEATS, CAST, dinner, seat_cam, YOU

OUTFILE = 'Short 45 - First To React Loses Christmas Dinner.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 450; HANDHELD = True; GRADE = True
CAP_FIX = {'nineteen ninety': '1990', 'Nineteen ninety': '1990'}
HIGHLIGHT = ['react', 'loses.', 'loses', 'nothing.', 'blinked', 'gravy.', 'bang.', 'shop-bought.', 'chair.', 'gasps.', 'rematch.', 'ready?', 'a,', 'b,']

STONE = dict(mouth='flat', eyes='open')
ALL_STONE = {k: dict(STONE) for k in SEATS}

def wide_cam(k=0.0):
    return cam_lerp(((0.5, 14, 12.5), (0, 3.0, -1.4)), ((0.3, 12.5, 10.5), (0, 3.2, -1.8)), k, (46, 42))

def score_ov(txt='STILL IN: 6/6', col=(20, 20, 30)):
    return (ui.label_tag(txt, bg=col, fg=(255, 210, 60), size=52), 540, 1800)

def table_dog(t, x=-8.0, z=2.0, yaw=1.2):
    return dog(M(T(x, 0, z), Ry(yaw)), t, wag=0.0)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = dinner(t, ALL_STONE, pigs=3) + table_dog(t)
    ov = []
    if sg > 0.15: ov.append((ui.stamp('FIRST TO REACT LOSES', bg=(230, 40, 40), size=80), 540, 420, 1.0, pop(t, d * 0.15)))
    if sg > 0.6: ov.append((ui.label_tag('CHRISTMAS DINNER EDITION', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 560))
    return dict(items=items, cam=wide_cam(ease(sg)), env=lounge_env(t), ov=ov, flash=max(0, 1 - sg / 0.08) * 0.5)

def s_blink(t, d, G):
    sg = t / d
    part = 0 if sg < 0.33 else (1 if sg < 0.72 else 2)
    items = dinner(t, ALL_STONE, pigs=3) + table_dog(t, -7.5, 1.5, 0.8)
    if part == 0:
        c = seat_cam('nan', dist=6.5, side=0.6, fov=40); ov = [(ui.label_tag('NOBODY BLINKS', bg=(250, 250, 252), size=56), 540, 420)]
    elif part == 1:
        c = seat_cam('grandad', dist=6.0, side=-0.6, fov=38)
        ov = [(ui.label_tag('LAST BLINK: 1990', bg=(250, 250, 252), size=56), 540, 420)]
    else:
        c = dict(eye=(-3.2, 4.2, 5.5), target=(-7.5, 2.0, 1.5), fov=40)
        ov = [(ui.stamp('THE DOG IS IN', bg=(30, 120, 70), size=90), 540, 420, 1.0, pop(t, d * 0.72))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov + [score_ov()], cap_y=1640)

def s_tests(t, d, G):
    sg = t / d
    drop = sg < 0.5
    k = (sg / 0.5) if drop else (sg - 0.5) / 0.5
    poses = dict(ALL_STONE)
    poses['theo'] = dict(STONE, rarm=(1.4, -0.2))
    items = dinner(t, poses, pigs=3) + table_dog(t, -7.5, 1.5, 1.4)
    if drop:
        y = max(0.1, 3.4 - 12 * max(0, t - d * 0.12) ** 2)
        tip = min(1.6, max(0, t - d * 0.12) * 6)
        items += gravy(M(T(-0.9, y, 2.6), Rx(tip)))
        if y <= 0.2: items.append(cyl(M(T(-0.9, 0.06, 3.0), S(2.6, 0.05, 2.0)), hexc('6b3a1f')))
        c = dict(eye=(-3.0, 7.0, -3.5), target=(-2.0, 3.0, 3.2), fov=46)
        ov = [(ui.label_tag('TEST 1: GRAVY', bg=(250, 250, 252), size=56), 540, 420)]
        if sg > 0.32: ov.append((ui.stamp('NOTHING.', bg=(30, 30, 40), size=100), 540, 560, 1.0, pop(t, d * 0.32)))
        fl = 0
    else:
        bang = k > 0.25
        if not bang:
            for sx, k2 in ((-1, 'mum'), (1, 'grandad')):
                pass
        items += [cyl(M(T(-0.4 * (1 + (k if bang else 0) * 3), 3.9, -4.3 + 1.2), Rz(math.pi / 2), S(0.4, 1.4, 0.4)), hexc('d42a2a')),
                  cyl(M(T(0.4 * (1 + (k if bang else 0) * 3), 3.9, -4.3 + 1.2), Rz(math.pi / 2), S(0.4, 1.4, 0.4)), hexc('d4a62a'))]
        c = dict(eye=(0, 7.8, 6.0), target=(0, 4.2, -3.8), fov=48)
        ov = [(ui.label_tag('TEST 2: CRACKER', bg=(250, 250, 252), size=56), 540, 420)]
        if bang: ov.append((ui.stamp('BANG', bg=(230, 40, 40), size=110, rot=6), 540, 560, 1.0, pop(t, d * (0.5 + 0.125))))
        if k > 0.7: ov.append((ui.stamp('NOTHING.', bg=(30, 30, 40), size=100), 540, 720, 1.0, pop(t, d * (0.5 + 0.35))))
        fl = max(0, 1 - abs(k - 0.25) / 0.05) * 0.6
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov + [score_ov()], flash=fl, cap_y=1640, shake=0.012 if (not drop and 0.25 < k < 0.4) else 0)

def s_choice(t, d, G):
    items = dinner(t, ALL_STONE, pigs=3)
    ov = [C.choice_ov(t, d, 'How do you make Nan react?', "Say the sprouts are shop-bought", "Sit in Grandad's chair", t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=seat_cam('nan', dist=7.0, side=0.4, fov=42), env=lounge_env(t), ov=ov, vig=0.4, cap_y=1720)

def s_A(t, d, G):
    sg = t / d
    gasp = sg > 0.3
    poses = dict(ALL_STONE)
    poses['nan'] = dict(mouth='shock' if gasp else 'flat', eyes='wide' if gasp else 'open', larm=(2.5, 0.3) if gasp else (0, 0), rarm=(2.5, -0.3) if gasp else (0, 0))
    if sg > 0.6:
        for k in ('you', 'theo', 'mum', 'grandad', 'dad'):
            poses[k] = dict(mouth='grin', eyes='happy', larm=(2.6, 0.4), rarm=(2.6, -0.4))
    items = dinner(t, poses, pigs=3) + sprouts(M(T(0.5, 3.2, 1.4)))
    c = seat_cam('nan', dist=6.0, side=0.5, fov=38)
    ov = [C.banner_ov(t, 'A', 'Shop-bought sprouts')]
    if gasp: ov.append((ui.stamp('NAN LOSES', bg=(230, 40, 40), size=100), 540, 560, 1.0, pop(t, d * 0.3)))
    if sg > 0.65: ov.append((ui.label_tag('FIRST LOSS SINCE 1962', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 700))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660, shake=0.015 if 0.3 < sg < 0.4 else 0)

def s_B(t, d, G):
    sg = t / d
    poses = dict(ALL_STONE)
    sit = sg > 0.45
    skip = ('grandad', 'nan', 'theo')
    items = dinner(t, poses, pigs=3, skip=skip)
    gx, gz, gyaw = SEATS['grandad']
    # you in grandad's chair
    from v19 import SITC
    items += character(M(T(gx, 0, gz), Ry(gyaw)), YOU, dict(SITC, mouth='flat', eyes='open'), t)
    # grandad walks over and sits on you
    k = ease(min(1, sg / 0.45))
    if not sit:
        items += character(M(T(lerp(gx + 6, gx, k), 0, gz + 2.2), Ry(-math.pi / 2)), CAST['grandad'], dict(walk=1.0 - k, mouth='flat', eyes='open'), t)
    else:
        items += character(M(T(gx, 1.6, gz + 0.3), Ry(gyaw)), CAST['grandad'], dict(SITC, mouth='flat', eyes='open'), t)
    c = dict(eye=(gx + 4.0, 10.0, gz + 9.5), target=(gx + 1.2, 3.8, gz), fov=42)
    ov = [C.banner_ov(t, 'B', "Grandad's chair")]
    if sit: ov.append((ui.stamp('HE SAT ON YOU', bg=(30, 30, 40), size=96), 540, 560, 1.0, pop(t, d * 0.45)))
    if sg > 0.72: ov.append((ui.label_tag('STILL NO REACTION', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 1500))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.015 if 0.45 < sg < 0.55 else 0)

def s_loop(t, d, G):
    sg = t / d
    items = dinner(t, ALL_STONE, pigs=3) + table_dog(t)
    ov = [(ui.label_tag('BOXING DAY: REMATCH', bg=(20, 20, 30), fg=(255, 210, 60), size=58), 540, 420)]
    return dict(items=items, cam=wide_cam(1 - ease(sg)), env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[up] First to react loses. [drama] Christmas dinner edition.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(d * 0.15, 'boom', 0.7)]),
    dict(say="[flat] Nobody blinks. [n] Grandad hasn't blinked since nineteen ninety. [flat] Even the dog is in.", fn=s_blink, music=0.6,
         sfx=lambda d, v: [(d * 0.33, 'whoosh', 0.4), (d * 0.72, 'ding', 0.5)]),
    dict(say="[n] Theo drops the gravy. [flat] Nothing. [n] The cracker goes bang. [flat] Nothing.", fn=s_tests, music=0.8,
         sfx=lambda d, v: [(d * 0.28, 'thud', 0.7), (d * 0.62, 'boom', 0.9)]),
    dict(say="[q] How do you make Nan react? [n] A, say the sprouts are shop-bought. B, sit in Grandad's chair. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [drama] Nan gasps. [flat] Nan loses. [n] Nan has never lost anything.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.3, 'scratch', 0.7), (d * 0.6, 'cheer', 0.6)]),
    dict(say="[n] If you picked B, [flat] Grandad doesn't react. [up] He just sits on you. [flat] Still nothing.", fn=s_B, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.45, 'thud', 0.8)]),
    dict(say="[n] Boxing Day. Rematch. [q] Ready?", fn=s_loop, music=1.0, pad=0.0),
]
