"""Short 75 — '£54 salad' trend: Mum saw the £54 salad online, so now our kitchen is a posh restaurant ('Chez Mum'). Dad orders the salad: one leaf, £54. Grandad orders a cuppa: £30, it's his own teabag. YOU CHOOSE when the bill comes: A Nan pays (in coins from 1974; Mum's still counting) or B run (into the living room; Mum's already there: 'table for four?'). Tomorrow's special? It's... the £54 salad. ~28s loop; the last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge, lounge_env, kitchen
from v8 import chair
from v21 import GRANDAD
from v19 import pop
from lib4 import notepad_hand, bowtie
from v64 import tag, st
from v71 import room_env

OUTFILE = 'Short 75 - The 54 Pound Salad at Mums.mp4'
HOOK = None
MUSIC = 'party'; BPM = 116; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 750; HANDHELD = True; GRADE = True
CAP_FIX = {'fifty four pound': '£54', 'Fifty four pounds.': '£54.', 'Thirty pounds.': '£30.', 'nineteen seventy four.': '1974.'}
HIGHLIGHT = ['£54', '£54.', 'restaurant.', 'leaf.', '£30.', 'teabag.', 'a,', 'b,', '1974.', 'counting.', 'run.', 'four?', 'special?']

WAITER = dict(MUM, shirt=WHITE, sleeve=hexc('1a1a20'), pants=hexc('1a1a20'), head_extra=bowtie, seed=751)
NANX = dict(NAN, shirt=hexc('8a3ab0'), sleeve=hexc('8a3ab0'))
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.1)
TZ = -3.0

def resto(t, bill=False):
    items = kitchen(t)
    items += [box(M(T(0, 3.2, TZ), S(8.4, 0.08, 3.2)), WHITE, 0, 0.0)] + dining_table(0, TZ, w=8, d=3)
    items += [cyl(M(T(0, 3.6, TZ), S(0.35, 0.8, 0.35)), (0.95, 0.92, 0.85)), ball(M(T(0, 4.2, TZ), S(0.18, 0.3, 0.18)), (1.0, 0.75, 0.3), 1.0)]
    for x in (-2.4, 2.4):
        items += chair(x, TZ - 2.2, 0.0)
        items += [cyl(M(T(x, 3.3, TZ - 0.5), S(1.3, 0.06, 1.3)), WHITE)]
    return items

def diners(t, dad=None, gd=None):
    out = character(M(T(-2.4, 0, TZ - 1.9), Ry(0.0)), DAD, dict(SIT, **(dad or dict(mouth='smile', eyes='open'))), t)
    out += character(M(T(2.4, 0, TZ - 1.9), Ry(0.0)), GRANDAD, dict(SIT, **(gd or dict(mouth='smile', eyes='open'))), t)
    return out

def waiter(t, x=5.6, z=TZ + 1.0, yaw=-0.9, **pose):
    p = dict(mouth='smile', eyes='happy', larm=(1.5, 0.3), lprop=notepad_hand); p.update(pose)
    return character(M(T(x, 0, z), Ry(yaw)), WAITER, p, t)

def leaf(x, z, s=1.0):
    return [ball(M(T(x, 3.45, z), Ry(0.6), S(0.5 * s, 0.05, 0.28 * s)), hexc('4caa3a'))]

def r_cam(k=0.0):
    return frame_cam([(-2.4, 0, TZ - 1.9), (2.4, 0, TZ - 1.9), (4.8, 0, TZ - 0.6)], (0.0, 0.4, 1), fov=36 - 3 * k, margin=1.0, height=5.0, lift=-0.4)

def chez():
    return (ui.label_tag('CHEZ MUM  *****', bg=(20, 20, 30), fg=(255, 210, 60), size=50), 540, 300)

def s_open(t, d, G):
    sg = t / d
    items = resto(t) + diners(t) + waiter(t, x=4.8, z=TZ - 0.6, yaw=-1.1)
    c = r_cam(ease(sg))
    ov = [st('THE £54 SALAD', t, 0.05, bg=(46, 139, 58), size=96, y=470)]
    if sg > 0.45: ov.append(chez())
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

def s_leaf(t, d, G):
    sg = t / d
    items = resto(t) + leaf(-2.4, TZ - 0.5) + diners(t, dad=dict(mouth='shock' if sg > 0.4 else 'smile', eyes='wide' if sg > 0.4 else 'open')) + waiter(t, x=-5.0, z=TZ - 1.0, yaw=1.1)
    c = frame_cam([(-2.4, 0, TZ - 1.9), (-5.0, 0, TZ - 1.0)], (0.15, 0.4, 1), fov=40, margin=1.1, height=5.0, lift=-0.4)
    ov = [chez()]
    if sg > 0.3: ov.append(st('1 LEAF', t, d * 0.3, size=110, y=1360))
    if sg > 0.6: ov.append(st('£54', t, d * 0.6, bg=(30, 30, 40), size=110, y=1540, rot=5))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1760)

def mug_prop(hand):
    return [cyl(M(hand, T(0, 0.1, 0.6), S(0.45, 0.6, 0.45)), WHITE), box(M(hand, T(0.45, 0.1, 0.6), S(0.15, 0.4, 0.1)), WHITE),
            box(M(hand, T(-0.1, 0.55, 0.7), S(0.04, 0.5, 0.04)), WHITE), box(M(hand, T(-0.1, 0.8, 0.72), S(0.2, 0.2, 0.03)), hexc('e8c040'))]

def s_tea(t, d, G):
    sg = t / d
    items = resto(t) + diners(t, gd=dict(mouth='flat', eyes='tired', rarm=(0.9, -0.3), rprop=mug_prop)) + waiter(t, x=5.0, z=TZ - 1.0, yaw=-1.1)
    c = frame_cam([(2.4, 0, TZ - 1.9), (5.0, 0, TZ - 1.0)], (-0.1, 0.4, 1), fov=40, margin=1.1, height=5.0, lift=-0.4)
    ov = [tag("GRANDAD'S CUPPA")]
    if sg > 0.3: ov.append(st('£30', t, d * 0.3, size=120, y=1340))
    if sg > 0.6: ov.append(tag('HIS OWN TEABAG', 1540, dark=True, size=54))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1760)

def bill_prop(hand):
    return [box(M(hand, T(0, 0.2, 0.6), S(0.9, 1.6, 0.05)), hexc('faf4e1')), box(M(hand, T(0, 0.75, 0.64), S(0.7, 0.12, 0.02)), hexc('d42a2a'))]

def s_choice(t, d, G):
    items = resto(t) + diners(t, dad=dict(mouth='shock', eyes='wide'), gd=dict(mouth='shock', eyes='wide')) + waiter(t, x=4.8, z=TZ - 0.6, yaw=-1.1, lprop=bill_prop, larm=(1.8, 0.2))
    c = frame_cam([(-2.4, 0, TZ - 1.9), (2.4, 0, TZ - 1.9), (4.8, 0, TZ - 0.6)], (0.0, 0.4, 1), fov=40, margin=1.02, height=5.0, lift=-0.4)
    ov = [tag('THE BILL'), C.choice_ov(t, d, 'The bill comes...', 'Nan pays', 'Run', t_count=(d - 2.0) / d, step=0.45, y=1400)]
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1830)

def coins(n, cx, cz, seed=7):
    rng = random.Random(seed); out = []
    for i in range(n):
        out.append(cyl(M(T(cx + rng.uniform(-1.6, 1.6), 3.3 + rng.uniform(0, 0.4), cz + rng.uniform(-1.0, 1.0)), Rx(rng.uniform(-0.3, 0.3)), S(0.28, 0.05, 0.28)),
                       [hexc('c98a3a'), hexc('d9d9d9'), hexc('e8c040')][i % 3], 0.15))
    return out

def s_A(t, d, G):
    sg = t / d
    items = resto(t) + coins(int(10 + 60 * min(1, sg * 1.5)), 0, TZ)
    items += character(M(T(-2.4, 0, TZ - 1.9), Ry(0.0)), NANX, dict(SIT, mouth='grin', eyes='happy', larm=(1.7, 0.2), rarm=(1.7, -0.2)), t)
    items += waiter(t, x=1.6, z=TZ - 1.4, yaw=-0.9, mouth='flat', eyes='tired', larm=(1.2, 0.3), rarm=(1.2 + 0.3 * math.sin(t * 9), -0.3), lprop=None)
    c = frame_cam([(-2.4, 0, TZ - 1.9), (1.6, 0, TZ - 1.4)], (0.0, 0.4, 1), fov=40, margin=1.1, height=5.0, lift=-0.4)
    ov = [C.banner_ov(t, 'A', 'Nan pays')]
    if sg > 0.25: ov.append(st('COINS FROM 1974', t, d * 0.25, bg=(230, 160, 30), size=80, y=1360))
    if sg > 0.6: ov.append(tag("MUM: STILL COUNTING", 1540, dark=True))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

def s_B(t, d, G):
    sg = t / d
    items = lounge(t) + dining_table(2.0, -5.0, w=5, d=3) + [box(M(T(2.0, 3.2, -5.0), S(5.4, 0.08, 3.4)), WHITE, 0, 0.0)]
    run = min(1.0, sg * 1.6)
    for k, (S_, x0) in enumerate([(DAD, -9.0), (GRANDAD, -10.5)]):
        x = lerp(x0, -2.5 - 1.6 * k, ease(run))
        items += character(M(T(x, 0, 1.0 + k * 1.2), Ry(math.pi / 2 - 0.5)), S_, dict(walk=1.0 if run < 1 else 0, mouth='shock' if sg > 0.55 else 'grin', eyes='wide', lean=0.3 if run < 1 else 0), t)
    items += waiter(t, x=2.4, z=-2.6, yaw=-0.5, mouth='grin', eyes='happy', rarm=(1.4, -0.9))
    c = frame_cam([(-4.0, 0, 2.2), (2.4, 0, -2.6)], (0.0, 0.22, 1), fov=42, margin=1.2, height=6.0)
    ov = [C.banner_ov(t, 'B', 'Run')]
    if sg > 0.55: ov.append(st("'TABLE FOR FOUR?'", t, d * 0.55, size=80, y=1400))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def board(m):
    return [box(M(m, T(0, 2.6, 0), S(3.0, 2.2, 0.2)), hexc('222a24')), box(M(m, T(0, 2.6, -0.12), S(3.3, 2.5, 0.1)), hexc('8a5a2b')),
            box(M(m, T(-0.9, 0.8, 0.2), Rz(0.2), S(0.15, 2.4, 0.15)), hexc('8a5a2b')), box(M(m, T(0.9, 0.8, 0.2), Rz(-0.2), S(0.15, 2.4, 0.15)), hexc('8a5a2b'))]

def s_end(t, d, G):
    G_ = 0
    sg = t / d
    items = resto(t) + board(M(T(-2.4, 0, TZ + 2.6), Ry(0.2))) + waiter(t, x=1.6, z=TZ + 2.4, yaw=-0.2, rarm=(1.6, 0.8), lprop=None)
    c = frame_cam([(-2.4, 0, TZ + 2.6), (1.6, 0, TZ + 2.4)], (0.0, 0.18, 1), fov=40, margin=1.4, height=5.8)
    ov = [tag("TOMORROW'S SPECIAL")]
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[flat] The fifty four pound salad. [n] Mum saw it online, [flat] and now our kitchen is a posh restaurant.", fn=s_open, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Dad orders the salad. [flat] It's one leaf. [n] Fifty four pounds.", fn=s_leaf, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'pop', 0.5), (d * 0.6, 'cash', 0.6)]),
    dict(say="[n] Grandad orders a cuppa. [flat] Thirty pounds. [n] It's his own teabag.", fn=s_tea, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'cash', 0.6), (d * 0.6, 'scratch', 0.4)]),
    dict(say="[q] Then the bill comes. You choose. [n] A, Nan pays. B, run. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, Nan pays in coins from nineteen seventy four. [flat] Mum's still counting.", fn=s_A, music=1.1,
         sfx=lambda d, v: [(0.05, 'cash', 0.5), (d * 0.25, 'ding', 0.4), (d * 0.6, 'pop', 0.4)]),
    dict(say="[n] If you picked B, we run into the living room. [flat] Mum's already there. [q] Table for four?", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.55, 'door', 0.5)]),
    dict(say="[n] And tomorrow's special? [flat] It's", fn=s_end, music=0.9, pad=0.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4)]),
]
