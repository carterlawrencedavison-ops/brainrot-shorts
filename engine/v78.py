"""Short 78 — 'My moon, my man' couple-montage trend, but it's Dad and his air fryer. Black Friday: love at first sight. Their first dance: in the kitchen, at 2AM. The Christmas card photo: Mum's not in it, the air fryer is. YOU CHOOSE how the Christmas turkey gets cooked: A Mum's oven (the air fryer beeps all through dinner; Dad says it's crying) or B the air fryer (the turkey doesn't fit, legs out the top, fire alarm; 'best turkey ever'). Mum: 'it's me or the air fryer.' Dad looks at Mum, looks at the air fryer, and whispers... 'my moon, my man'. ~28s loop; the last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge, lounge_env, kitchen
from v8 import chair
from v19 import pop
from lib4 import turkey
from v64 import tag, st
from v71 import room_env

OUTFILE = 'Short 78 - My Moon My Man My Air Fryer.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 780; HANDHELD = True; GRADE = True
CAP_FIX = {'two AM.': '2AM.'}
HIGHLIGHT = ['moon.', 'man.', 'fryer.', 'sight.', '2am.', 'is.', 'a,', 'b,', 'crying.', 'top.', 'alarm.', 'ever.', 'whispers,']

DADX = dict(DAD, shirt=hexc('c8283a'))
TZ = -2.0
TABLE_Y = 3.25

def fryer(m, beep=0.0, legs=False, smoke=0.0, t=0.0):
    out = [box(M(m, T(0, 1.0, 0), S(1.7, 2.0, 1.7)), hexc('1e1f24'), 0, 0.3),
           box(M(m, T(0, 0.55, 0.86), S(1.4, 0.9, 0.05)), hexc('2c2e35'), 0, 0.05),
           box(M(m, T(0, 0.6, 1.0), S(0.7, 0.18, 0.25)), hexc('111214')),
           box(M(m, T(0, 1.65, 0.86), S(0.7, 0.35, 0.04)), (0.2, 0.9, 1.0) if beep < 0.5 else (1.0, 0.25, 0.2), 1.0, 0)]
    if legs:
        for s in (-1, 1):
            out += [ball(M(m, T(0.35 * s, 2.3, 0), Rz(0.4 * s), S(0.45, 0.8, 0.45)), hexc('b8732f')),
                    box(M(m, T(0.6 * s, 2.95, 0), Rz(0.4 * s), S(0.15, 0.5, 0.15)), WHITE)]
    if smoke > 0:
        for k in range(5):
            ph = (t * 0.6 + k * 0.2) % 1.0
            out.append(ball(M(m, T(0.3 * math.sin(k * 2 + t), 2.6 + ph * 3.0, 0), S((0.5 + ph) * smoke)), (0.35, 0.35, 0.38)))
    return out

def fryer_prop(hand):
    return fryer(M(hand, T(0, -0.6, 0.9), S(0.75)))

def fryer_box_prop(hand):
    return [box(M(hand, T(0, -0.2, 0.9), S(1.8, 2.0, 1.8)), hexc('e8d8b0')), box(M(hand, T(0, 0.0, 1.81), S(1.2, 1.2, 0.03)), hexc('1e1f24'))]

def hearts(t, n=6, y0=1300):
    out = []
    for k in range(n):
        ph = (t * 0.5 + k / n) % 1.0
        x = 540 + math.sin(k * 2.3 + t) * 330
        out.append((ui.label_tag('<3', bg=(230, 60, 110), fg=(255, 255, 255), size=40), x, y0 - ph * 900, max(0.0, 1 - ph)))
    return out

def dinner(t):
    items = kitchen(t) + dining_table(0, TZ, w=8, d=3)
    for x in (-2.4, 2.4):
        items += chair(x, TZ - 2.2, 0.0)
    return items

SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.1)

# ---------- shots ----------
def s_open(t, d, G):
    sg = t / d
    items = kitchen(t) + dining_table(0, TZ, w=6, d=3) + fryer(M(T(1.2, TABLE_Y, TZ), Ry(-0.3)))
    items += character(M(T(-1.3, 0, TZ + 0.3), Ry(0.6)), DADX, dict(mouth='smile', eyes='happy', rarm=(0.9, -0.3), hyaw=0.3, hroll=0.15), t)
    c = frame_cam([(-2.3, 0, TZ + 0.3), (2.0, 0, TZ)], (0.0, 0.15, 1), fov=38, margin=1.3, height=6.0)
    c = dict(c, fov=c['fov'] - 3 * ease(sg))
    ov = [tag('MY MOON. MY MAN.')]
    if sg > 0.55: ov.append(st('MY AIR FRYER', t, d * 0.55, bg=(230, 60, 110), size=100, y=1440))
    return dict(items=items, cam=c, env=room_env(t, 1.2), ov=ov, cap_y=1720)

def s_friday(t, d, G):
    sg = t / d
    items = ground(hexc('eef2f8')) + shopfront(0, -8.0, hexc('1a1a20'), hexc('f2c94c'), t)
    items += crowd(t, 4, 0, -4.5, spread=(6, 1.0), seed=78, dance=1.2, mood='shock', area_fn=lambda i, r: ([-5.5, -3.2, 3.2, 5.5][i], -4.5))
    items += character(M(T(0, 0, 0.5), Ry(0.0)), DADX, dict(mouth='grin', eyes='happy', rarm=(0.7, -0.1), larm=(0.7, 0.1), rprop=fryer_box_prop), t)
    c = frame_cam([(-4, 0, 0.5), (4, 0, 0.5)], (0.0, 0.15, 1), fov=38, margin=1.1, height=6.0)
    ov = [tag('BLACK FRIDAY')]
    if sg > 0.45: ov.append(st('LOVE AT FIRST SIGHT', t, d * 0.45, bg=(230, 60, 110), size=80, y=1440))
    return dict(items=items, cam=c, env=day_env() if False else env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30), ov=ov, cap_y=1720)

def s_dance(t, d, G):
    sg = t / d
    items = kitchen(t)
    a = t * 1.2
    items += character(M(T(0, 0, 0.5), Ry(math.sin(a) * 0.6)), DADX, dict(mouth='smile', eyes='closed', rarm=(1.4, -0.1), larm=(1.4, 0.1), rprop=fryer_prop,
                       jump=0.1 * abs(math.sin(t * 3)), hroll=math.sin(a) * 0.15), t)
    c = frame_cam([(-1.5, 0, 0.5), (1.5, 0, 0.5)], (0.2, 0.15, 1), fov=38, margin=1.4, height=6.0)
    ov = [tag('FIRST DANCE')]
    if sg > 0.55: ov.append(st('2AM', t, d * 0.55, bg=(30, 30, 40), size=120, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t, 0.45), ov=ov, cap_y=1720)

def s_photo(t, d, G):
    sg = t / d
    items = lounge(t) + [box(M(T(1.2, 1.2, 0.2), S(1.6, 2.4, 1.6)), hexc('6b4a33'))] + fryer(M(T(1.2, 2.4, 0.2), Ry(0.0)))
    items += character(M(T(-1.3, 0, 0.4), Ry(0.25)), DADX, dict(mouth='grin', eyes='happy', rarm=(1.2, -0.9), hat=None), t)
    items += character(M(T(5.2, 0, -1.5), Ry(-0.7)), MUM, dict(mouth='flat', eyes='tired', larm=(0.4, 0.2)), t)
    c = frame_cam([(-1.3, 0, 0.4), (1.2, 0, 0.2), (5.2, 0, -1.5)], (0.0, 0.15, 1), fov=40, margin=1.1, height=5.5)
    ov = [(ui.label_tag('MERRY CHRISTMAS FROM US 2', bg=(200, 30, 40), fg=(255, 255, 255), size=50), 540, 330)]
    fl = 0.9 if 0.2 < sg < 0.26 else 0
    if sg > 0.55: ov.append(st("MUM'S NOT IN IT", t, d * 0.55, bg=(30, 30, 40), size=84, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=fl, cap_y=1720)

def s_choice(t, d, G):
    items = dinner(t) + fryer(M(T(3.0, TABLE_Y, TZ + 0.3), Ry(-0.3), S(0.8))) + turkey(M(T(0, TABLE_Y, TZ), S(0.7)))
    items += character(M(T(-2.4, 0, TZ - 1.9), Ry(0.0)), DADX, dict(SIT, mouth='shock', eyes='wide'), t)
    items += character(M(T(2.4, 0, TZ - 1.9), Ry(0.0)), MUM, dict(SIT, mouth='flat', eyes='open'), t)
    c = frame_cam([(-3.4, 0, TZ - 1.9), (3.4, 0, TZ - 1.9)], (0.0, 0.8, 1), fov=40, margin=1.15, height=6.0, lift=-0.6)
    ov = [tag('CHRISTMAS DINNER'), C.choice_ov(t, d, 'Cook the turkey in...', "Mum's oven", 'The air fryer', t_count=(d - 2.0) / d, step=0.45, y=1400)]
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1830)

def s_A(t, d, G):
    sg = t / d
    beep = (t * 3) % 1.0
    items = dinner(t) + turkey(M(T(0, TABLE_Y, TZ), S(0.7)), eaten=min(0.5, sg)) + fryer(M(T(3.0, TABLE_Y, TZ + 0.3), Ry(-0.3), S(0.8)), beep=beep)
    items += character(M(T(-2.4, 0, TZ - 1.9), Ry(0.5)), DADX, dict(SIT, mouth='sad', eyes='tired', hyaw=-0.5), t)
    items += character(M(T(2.4, 0, TZ - 1.9), Ry(0.0)), MUM, dict(SIT, mouth='grin', eyes='happy'), t)
    c = frame_cam([(-3.4, 0, TZ - 1.9), (3.4, 0, TZ - 1.9)], (0.0, 0.8, 1), fov=40, margin=1.15, height=6.0, lift=-0.6)
    ov = [C.banner_ov(t, 'A', "Mum's oven")]
    if sg > 0.25: ov.append(st('BEEP BEEP BEEP', t, d * 0.25, bg=(230, 60, 40), size=84, y=1360))
    if sg > 0.6: ov.append(tag("DAD: 'IT'S CRYING'", 1540, dark=True))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

def s_B(t, d, G):
    sg = t / d
    alarm = sg > 0.5
    items = kitchen(t) + dining_table(0, TZ, w=6, d=3) + fryer(M(T(1.0, TABLE_Y, TZ), Ry(-0.2)), legs=True, smoke=min(1, max(0, sg - 0.3) * 2.5), t=t)
    items += character(M(T(-1.8, 0, TZ + 0.6), Ry(0.5)), DADX, dict(mouth='grin', eyes='happy', larm=(2.8, 0.5), rarm=(2.8, 0.5),
                       jump=0.3 * abs(math.sin(t * 6)) if sg > 0.75 else 0), t)
    c = frame_cam([(-1.8, 0, TZ + 0.6), (1.0, 0, TZ)], (0.0, 0.15, 1), fov=38, margin=1.35, height=6.5)
    ov = [C.banner_ov(t, 'B', 'The air fryer')]
    if sg > 0.3: ov.append(st('LEGS OUT THE TOP', t, d * 0.3, bg=(230, 160, 30), size=80, y=1360))
    if sg > 0.75: ov.append(tag("'BEST TURKEY EVER'", 1540, dark=True))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, flash=0.35 * (int(t * 4) % 2) if alarm else 0, flash_col=(255, 40, 40), cap_y=1720)

def s_end(t, d, G):
    sg = t / d
    items = kitchen(t) + dining_table(0, TZ, w=6, d=3) + fryer(M(T(1.6, TABLE_Y, TZ), Ry(-0.3)))
    look = -0.7 if sg < 0.45 else 0.7
    items += character(M(T(-0.6, 0, TZ + 1.4), Ry(0.0)), DADX, dict(mouth='flat', eyes='open', hyaw=look if sg < 0.8 else 0.7), t)
    items += character(M(T(-4.4, 0, TZ + 0.2), Ry(0.6)), MUM, dict(mouth='open', eyes='open', larm=(0.6, 0.3), rarm=(0.6, -0.3)), t)
    c = frame_cam([(-4.4, 0, TZ + 0.2), (2.4, 0, TZ)], (0.0, 0.15, 1), fov=38, margin=1.1, height=6.0)
    ov = [tag("MUM: 'ME OR THE AIR FRYER'", size=48)]
    if sg > 0.8: ov.append(tag('HE WHISPERS...', 1540, dark=True))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] My moon. [n] My man. [flat] My air fryer.", fn=s_open, music=1.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.55, 'pop', 0.5)]),
    dict(say="[n] Black Friday. [flat] Love at first sight.", fn=s_friday, music=1.0,
         sfx=lambda d, v: [(0.05, 'cash', 0.5), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Their first dance. [flat] In the kitchen. At two AM.", fn=s_dance, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'pop', 0.5)]),
    dict(say="[n] The Christmas card. [flat] Mum's not in it. [n] The air fryer is.", fn=s_photo, music=1.0,
         sfx=lambda d, v: [(d * 0.2, 'snap', 0.6), (d * 0.55, 'scratch', 0.5)]),
    dict(say="[q] Then Christmas dinner. You choose. [n] A, Mum's oven. B, the air fryer. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, the air fryer beeps all through dinner. [flat] Dad says it's crying.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(d * 0.25 + i * 0.33, 'notif', 0.3) for i in range(6)]),
    dict(say="[n] If you picked B, the turkey doesn't fit. [flat] Legs out the top. [up] Fire alarm. [n] Best turkey ever.", fn=s_B, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'pop', 0.5), (d * 0.5, 'buzz', 0.6), (d * 0.75, 'cheer', 0.5)]),
    dict(say="[n] Mum says, it's me or the air fryer. [flat] Dad looks at Mum. [n] Looks at the air fryer. [whisper] And whispers,", fn=s_end, music=0.6, pad=0.0,
         sfx=lambda d, v: [(0.05, 'thud', 0.5), (d * 0.45, 'whoosh', 0.3)]),
]
