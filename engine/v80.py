"""Short 80 — 'In this town, the Christmas tree picks the mayor: whoever the star falls on runs the town.' 2019: a traffic cone (best mayor we've ever had). 2023: Grandad (banned Mondays, lasted two days). Mr Hale sleeps under the tree every December, in a helmet. Kit (10) is the only one who doesn't want it. Christmas Eve the star wobbles: Nan has a fishing net, Mr Hale a ladder, the cone is running again. It bounces off the net, the ladder, the cone, and lands on Kit's head. Everyone shouts for a first law (no school, free chips, ban Mondays); Kit sees Mr Gill, who has eaten Christmas dinner on his own for six years. First law: nobody eats Christmas dinner on their own. One table, the whole town. Next year the star fell on the cone again. Fair enough. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import NAN
from v17 import HALE
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk, day_env, to_screen, HEAD
from lib4 import turkey, roasties, sprouts

OUTFILE = 'Short 80 - The Tree Picks the Mayor.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 96; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 800; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'one sprout.': '1 sprout.', 'twenty nineteen,': '2019,', 'twenty twenty-three,': '2023,', 'two days.': '2 days.', 'ten.': '10.', 'six years.': '6 years.'}
HIGHLIGHT = ['mayor.', 'star', 'cone.', 'mondays.', 'helmet.', 'kit.', 'wobble.', 'net.', 'ladder.', 'again.', 'head.', '10.', 'chips.',
             'alone.', 'own.', 'table.', 'town.', 'enough.', 'be?']

KIT = dict(skin=SKIN2, shirt=hexc('2e8b57'), sleeve=hexc('2e8b57'), pants=hexc('2b2f3a'), hair=(hexc('1a1a1a'), 'curly'), scale=0.8, seed=801,
           hat=('beanie', hexc('f2c94c')))
GILL = dict(skin=SKIN, shirt=hexc('5a5a6a'), sleeve=hexc('5a5a6a'), pants=hexc('3a3a44'), hair=(hexc('dddddd'), 'flat'), seed=802, glasses=hexc('333333'))
HALEH = dict(HALE, head_extra=lambda hd: [ball(M(hd, T(0, 1.3, 0), S(1.6, 1.0, 1.6)), hexc('f2c94c'), 0.05), box(M(hd, T(0, 1.0, 0), S(1.65, 0.12, 1.65)), hexc('d9a020'))])
NANX = dict(NAN, hat=('santa', hexc('d42a2a')))
GOLD = hexc('f2c94c')
TREE = (0.0, -9.0); TS = 1.6          # town tree position / scale
STAR_TOP = (TREE[0], 7.9 * TS, TREE[1])

# ---------- props ----------
def star_obj(x, y, z, s=1.0, spin=0.0):
    return [box(M(T(x, y, z), Rz(math.pi / 4 + spin), S(1.1 * s, 1.1 * s, 0.3 * s)), (1, .85, .2), 1.0),
            box(M(T(x, y, z), Rz(spin), S(1.1 * s, 1.1 * s, 0.3 * s)), (1, .85, .2), 1.0)]

def chain(m, y=3.0, r=1.05):
    return [ball(M(m, T(math.sin(a) * r, y - 0.5 * math.cos(a) ** 2 * 0 - 0.3 * (1 - abs(math.cos(a))), math.cos(a) * r * 0.55 + 0.05), S(0.2)), GOLD, 0.2)
            for a in [k * 0.4 - 1.2 for k in range(7)]] + [ball(M(m, T(0, y - 0.7, 0.6), S(0.45)), GOLD, 0.3)]

def cone(m, mayor=False, rosette=False):
    out = [box(M(m, T(0, 0.1, 0), S(2.0, 0.2, 2.0)), hexc('f27d2b'))]
    for i in range(6):
        r = 1.5 * (1 - i / 6.5) + 0.15
        col = WHITE if i == 3 else hexc('f27d2b')
        out.append(cyl(M(m, T(0, 0.45 + i * 0.5, 0), S(r, 0.52, r)), col, 0.05))
    if mayor:
        out += [ball(M(m, T(math.sin(a) * 0.62, 2.0 - 0.25 * abs(math.sin(a)), math.cos(a) * 0.62), S(0.18)), GOLD, 0.2) for a in [k * 0.35 - 1.05 for k in range(7)]]
        out.append(ball(M(m, T(0, 1.65, 0.7), S(0.4)), GOLD, 0.3))
    if rosette:
        out += [cyl(M(m, T(0.4, 1.6, 0.78), Rx(math.pi / 2), S(0.6, 0.05, 0.6)), hexc('2f7de0')), ball(M(m, T(0.4, 1.6, 0.82), S(0.25)), GOLD, 0.2)]
    return out

def net_prop(hand):
    return [box(M(hand, T(0, 1.6, 0.4), S(0.12, 4.0, 0.12)), hexc('8a6a4a')), cyl(M(hand, T(0, 3.7, 0.4), S(1.4, 0.1, 1.4)), hexc('2a8a4a'), 0.05)]

def ladder(m):
    out = [box(M(m, T(-0.6, 3.0, 0), S(0.15, 6.0, 0.15)), hexc('aaaaaa')), box(M(m, T(0.6, 3.0, 0), S(0.15, 6.0, 0.15)), hexc('aaaaaa'))]
    out += [box(M(m, T(0, 0.6 + k * 0.9, 0), S(1.2, 0.1, 0.12)), hexc('aaaaaa')) for k in range(6)]
    return out

def plate_prop(hand):
    return [cyl(M(hand, T(0, -0.2, 0.6), S(0.9, 0.06, 0.9)), WHITE), ball(M(hand, T(0, -0.1, 0.6), S(0.25)), hexc('5aa83e'))]

def paper_hat(hd):
    return [box(M(hd, T(0, 0.75, 0), S(1.2, 0.4, 1.2)), hexc('f2c94c'))]

def square(t, n=30, star=True):
    items = ground(hexc('f2f4f8'))
    for i, x in enumerate((-14, -5, 5, 14)):
        items += building(x, -20, 8, 9 + (i % 2) * 3, 6, hexc(['c9b8a6', 'b8a4c9', 'a6c9b8', 'c9a6a6'][i]), night=False, seed=i)
    items += tree_pine(TREE[0], TREE[1], TS, lights=True, t=t, star=False, snow=True)
    if star: items += star_obj(*STAR_TOP, s=TS)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def num_tag(cam, x, z, txt, s=1.0, dy=0.0, size=46, bg=(20, 20, 30), fg=(255, 210, 60)):
    sx, sy = to_screen(cam, (x, HEAD * s + 1.2 + dy, z))
    return (ui.label_tag(txt, bg=bg, fg=fg, size=size), sx, sy)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = square(t, 20, star=False)
    items += crowd(t, 5, 0, -2.5, spread=(5.0, 1.0), seed=80, dance=0, mood='shock', face_to=(0, -9))
    k = min(1, max(0, sg - 0.15) / 0.45)
    who = (1.0, 1.5)
    sy = lerp(STAR_TOP[1], HEAD + 0.6, ease(k)); sx = lerp(STAR_TOP[0], who[0], k); sz = lerp(STAR_TOP[2], who[1], k)
    items += star_obj(sx, sy, sz, s=TS if k < 1 else 0.8, spin=t * 3 if k < 1 else 0)
    items += character(M(T(who[0], 0, who[1]), Ry(0.2)), folk(3), dict(mouth='shock' if k >= 1 else 'flat', eyes='wide' if k >= 1 else 'open'), t)
    c = frame_cam([(-5, 0, 1.5), (5, 0, -9)], (0.0, 0.12, 1), fov=44, margin=1.0, height=13.0)
    ov = [tag('IN THIS TOWN')]
    if k >= 1: ov.append(st('THE TREE PICKS THE MAYOR', t, d * 0.6, bg=(200, 30, 40), size=60, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=0.4 if 0.6 < sg < 0.64 else 0, cap_y=1730)

def s_cone(t, d, G):
    sg = t / d
    items = square(t, 10)
    items += crowd(t, 4, 0, -5.0, spread=(6.0, 0.8), seed=81, dance=1.0, mood='grin', face_to=(0, 2))
    items += cone(M(T(0, 0, 1.0), S(1.3)), mayor=True)
    c = frame_cam([(-3, 0, 1.0), (3, 0, 1.0)], (0.0, 0.15, 1), fov=40, margin=1.3, height=5.0)
    ov = [tag('MAYOR, 2019 - 2022')]
    if sg > 0.45: ov.append(st('BEST MAYOR EVER', t, d * 0.45, bg=(46, 139, 58), size=90, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_grandad(t, d, G):
    sg = t / d
    items = square(t, 10)
    items += character(M(T(0, 0, 1.0), Ry(0.0)), GRANDAD, dict(mouth='grin' if sg < 0.7 else 'sad', eyes='happy' if sg < 0.7 else 'tired',
                       rarm=(2.8, -0.2) if sg < 0.7 else (0.3, -0.2)), t)
    items += chain(M(T(0, 0, 1.0)), y=3.9)
    c = frame_cam([(-2, 0, 1.0), (2, 0, 1.0)], (0.0, 0.15, 1), fov=38, margin=1.4, height=5.5)
    ov = [tag('MAYOR, 2023')]
    if sg > 0.3: ov.append(st('MONDAYS: BANNED', t, d * 0.3, size=90, y=1420))
    if sg > 0.7: ov.append(st('LASTED 2 DAYS', t, d * 0.7, bg=(30, 30, 40), size=80, y=1580, rot=4))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1760)

def s_hale(t, d, G):
    sg = t / d
    items = square(t, 20)
    items += character(M(T(1.0, 0, -3.6), Ry(-0.2)), HALEH, dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='open', eyes='closed',
                       hroll=0.25 + 0.05 * math.sin(t * 2), larm=(0.3, 0.3), rarm=(0.3, -0.3)), t)
    items += [box(M(T(1.0, 0.7, -2.6), Ry(-0.2), S(2.6, 1.4, 2.4)), hexc('4a5a8a'), 0, 0.3)]
    c = frame_cam([(-1.0, 0, -3.6), (3.0, 0, -3.6)], (0.0, 0.25, 1), fov=38, margin=1.35, height=5.0)
    ov = [tag('MR HALE, EVERY DECEMBER')]
    if sg > 0.5: ov.append(st('IN A HELMET', t, d * 0.5, bg=(242, 180, 30), size=100, y=1460))
    zz = [(ui.label_tag('Z' * (1 + int(t * 2) % 3), bg=(250, 250, 252), fg=(20, 20, 20), size=44), 700, 820)]
    return dict(items=items, cam=c, env=day_env(), ov=ov + zz, cap_y=1730)

def s_me(t, d, G):
    sg = t / d
    items = square(t, 10)
    items += crowd(t, 4, 0, -4.0, spread=(5.0, 0.8), seed=84, dance=0.8, mood='grin', face_to=(0, -9))
    items += character(M(T(0, 0, 1.2), Ry(0.0)), KIT, dict(mouth='flat', eyes='tired', larm=(0.4, 0.5), rarm=(0.4, -0.5)), t)
    c = frame_cam([(-2.2, 0, 1.2), (2.2, 0, 1.2)], (0.0, 0.15, 1), fov=38, margin=1.5, height=4.5)
    ov = [tag('KIT, 10')]
    if sg > 0.5: ov.append(st("DOESN'T WANT IT", t, d * 0.5, bg=(30, 30, 40), size=86, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_wobble(t, d, G):
    sg = t / d
    items = square(t, 30, star=False)
    w = math.sin(t * 9) * 0.35 * min(1, sg * 2)
    items += star_obj(STAR_TOP[0] + w * 0.6, STAR_TOP[1], STAR_TOP[2], s=TS, spin=w)
    c = dict(eye=(0, STAR_TOP[1] - 2.5, STAR_TOP[2] + 11), target=(0, STAR_TOP[1] - 1.0, STAR_TOP[2]), fov=42)
    ov = [tag('CHRISTMAS EVE')]
    if sg > 0.5: ov.append(st('*WOBBLE*', t, d * 0.5, bg=(242, 180, 30), size=110, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.2, cap_y=1720)

P_NAN = (-4.0, 0.5); P_HALE = (0.0, -0.5); P_CONE = (4.0, 0.5); P_KIT = (-1.9, 2.6)

def candidates(t, star_y=None, nan_up=True):
    items = character(M(T(P_NAN[0], 0, P_NAN[1]), Ry(0.3)), NANX, dict(mouth='grin', eyes='wide', rarm=(2.9, -0.1), rprop=net_prop if nan_up else None), t)
    items += ladder(M(T(P_HALE[0] + 1.3, 0, P_HALE[1] - 0.3)))
    items += character(M(T(P_HALE[0], 0, P_HALE[1]), Ry(0.0)), HALEH, dict(mouth='grin', eyes='wide', larm=(2.6, 0.2), rarm=(1.4, -0.5)), t)
    items += cone(M(T(P_CONE[0], 0, P_CONE[1]), Ry(-0.2)), rosette=True)
    return items

def s_ready(t, d, G):
    sg = t / d
    items = square(t, 20) + candidates(t)
    c = frame_cam([(P_NAN[0] - 1.5, 0, P_NAN[1]), (P_CONE[0] + 1.5, 0, P_CONE[1])], (0.0, 0.15, 1), fov=40, margin=1.05, height=7.0)
    ph = min(2, int(sg * 3.2))
    ov = [tag(["NAN: FISHING NET", "MR HALE: LADDER", "THE CONE: RUNNING AGAIN"][ph], size=50)]
    if ph == 2: ov.append(num_tag(c, P_CONE[0], P_CONE[1], 'VOTE CONE', s=0.55, size=40, bg=(47, 125, 224), fg=(255, 255, 255)))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1730)

def s_fall(t, d, G):
    sg = t / d
    items = square(t, 20, star=False) + candidates(t)
    # star path: tree top -> net -> ladder top -> cone top -> Kit's head
    pts = [STAR_TOP, (P_NAN[0] + 0.3, 7.6, P_NAN[1] + 0.4), (P_HALE[0] + 1.3, 6.4, P_HALE[1] - 0.3), (P_CONE[0], 3.6, P_CONE[1]), (P_KIT[0], HEAD * 0.8 + 0.6, P_KIT[1])]
    seg = [0.0, 0.3, 0.45, 0.6, 0.78]
    if sg >= seg[-1]:
        p = pts[-1]; spin = 0
    else:
        i = max(j for j in range(4) if seg[j] <= sg)
        u = (sg - seg[i]) / (seg[i + 1] - seg[i])
        a, b = pts[i], pts[i + 1]
        p = (lerp(a[0], b[0], u), lerp(a[1], b[1], u) + math.sin(u * math.pi) * (0 if i == 0 else 2.0), lerp(a[2], b[2], u)); spin = t * 8
    items += star_obj(*p, s=1.0 if sg < seg[-1] else 0.8, spin=spin)
    landed = sg >= seg[-1]
    items += character(M(T(P_KIT[0], 0, P_KIT[1]), Ry(-0.1)), KIT, dict(mouth='shock' if landed else 'flat', eyes='wide' if landed else 'open'), t)
    c = frame_cam([(P_NAN[0] - 1.5, 0, P_NAN[1]), (P_CONE[0] + 1.5, 0, P_CONE[1]), (P_KIT[0], 0, P_KIT[1])], (0.0, 0.2, 1), fov=42, margin=1.05, height=8.0)
    labs = ['IT FALLS', 'OFF THE NET', 'OFF THE LADDER', 'OFF THE CONE', 'ON MY HEAD']
    ov = [tag(labs[sum(1 for s_ in seg if sg >= s_) - 1])]
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=0.5 if landed and sg < seg[-1] + 0.05 else 0, cap_y=1760)

def s_mayor(t, d, G):
    sg = t / d
    items = square(t, 20)
    items += crowd(t, 5, 0, -3.5, spread=(5.0, 0.8), seed=88, dance=1.0, mood='grin', face_to=(0, 2))
    items += character(M(T(0, 0, 1.2), Ry(0.0)), KIT, dict(mouth='flat', eyes='open'), t)
    items += chain(M(T(0, 0, 1.2), S(0.8)), y=3.9) + star_obj(0, HEAD * 0.8 + 0.6, 1.2, s=0.7)
    c = frame_cam([(-2.2, 0, 1.2), (2.2, 0, 1.2)], (0.0, 0.15, 1), fov=38, margin=1.5, height=5.0)
    ov = [tag('THE NEW MAYOR')]
    if sg > 0.25: ov.append(st('AGE: 10', t, d * 0.25, bg=(200, 30, 40), size=110, y=1460))
    if sg > 0.5: ov.append(tag("NOT ALLOWED TO CROSS THE ROAD", 1570, dark=True, size=44))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1770)

def s_laws(t, d, G):
    sg = t / d
    items = square(t, 20)
    items += crowd(t, 6, 0, -2.5, spread=(5.0, 1.0), seed=89, dance=0.6, mood='open', face_to=(0, 4))
    c = frame_cam([(-5, 0, -2.5), (5, 0, -2.5)], (0.0, 0.15, 1), fov=40, margin=1.05, height=5.5)
    laws = ['NO SCHOOL!', 'FREE CHIPS!', 'BAN MONDAYS!']
    ov = [tag('FIRST LAW?')]
    for i, lw in enumerate(laws):
        t0 = d * (0.35 + 0.17 * i)
        if t >= t0:
            ov.append((ui.label_tag(lw, bg=(250, 250, 252), fg=(200, 30, 40), size=56), [300, 780, 540][i], [560, 700, 860][i], 1.0, pop(t, t0)))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1730)

def s_gill(t, d, G):
    sg = t / d
    items = ground(hexc('f2f4f8')) + snow(t, (0, 0, 0), 30, 30)
    items += building(0, -8, 12, 8, 5, hexc('a6a6b0'), night=False, seed=9)
    items += [box(M(T(0, 1.1, 0), S(4.0, 0.25, 1.3)), hexc('6b4430')), box(M(T(0, 2.0, -0.55), S(4.0, 1.4, 0.2)), hexc('6b4430'))]
    items += [box(M(T(sx, 0.5, 0), S(0.25, 1.0, 1.0)), hexc('333333')) for sx in (-1.7, 1.7)]
    items += character(M(T(0, 0.2, 0.0), Ry(0.0)), GILL, dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='sad', eyes='tired', rarm=(1.2, -0.2), rprop=plate_prop), t)
    c = frame_cam([(-2, 0, 0), (2, 0, 0)], (0.0, 0.18, 1), fov=36, margin=1.45, height=4.5)
    ov = [tag('MR GILL')]
    if sg > 0.45: ov.append(st('6 CHRISTMASES ALONE', t, d * 0.45, bg=(30, 30, 40), size=74, y=1460))
    return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=20), ov=ov, cap_y=1730)

def s_table(t, d, G):
    sg = t / d
    items = square(t, 20)
    for x in (-8, 0, 8):
        items += dining_table(x, -1.5, w=8, d=3)
        items += turkey(M(T(x, TABLE_Y, -1.5), S(0.6))) if x == 0 else roasties(M(T(x, TABLE_Y, -1.5), S(0.8)))
    items += crowd(t, 9, 0, -3.8, spread=(10.0, 0.4), seed=90, dance=0.5, mood='grin', face_to=(0, 6), hats=lambda r: ('santa', hexc('d42a2a')))
    items += character(M(T(-2.4, 0, 0.9), Ry(0.3)), dict(GILL, head_extra=paper_hat), dict(mouth='grin', eyes='happy', rarm=(2.6, -0.2)), t)
    items += character(M(T(1.8, 0, 1.0), Ry(-0.3)), KIT, dict(mouth='grin', eyes='happy'), t)
    items += chain(M(T(1.8, 0, 1.0), Ry(-0.3), S(0.8)), y=3.9)
    c = frame_cam([(-6, 0, -3.8), (6, 0, -3.8), (-2.4, 0, 0.9)], (0.0, 0.2, 1), fov=42, margin=0.95, height=6.0)
    ov = [tag('LAW NUMBER 1', size=54)]
    if sg > 0.15: ov.append(st('NOBODY EATS ALONE', t, d * 0.15, bg=(200, 30, 40), size=80, y=1440))
    if sg > 0.6: ov.append(tag('ONE TABLE. THE WHOLE TOWN.', 1580, dark=True, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1760)

TABLE_Y = 3.25

def s_end(t, d, G):
    sg = t / d
    k = min(1, sg / 0.3)
    items = square(t, 20, star=False)
    sy = lerp(9.0, 3.9, ease(k))
    items += star_obj(0.3, sy, 1.2, s=0.8, spin=0 if k >= 1 else t * 6)
    items += cone(M(T(0.3, 0, 1.2)), mayor=k >= 1)
    items += character(M(T(-2.6, 0, 1.6), Ry(0.5)), KIT, dict(mouth='smile', eyes='happy', larm=(0.6, 0.6), rarm=(0.6, -0.6)), t)
    c = frame_cam([(-2.6, 0, 1.6), (1.8, 0, 1.2)], (0.0, 0.15, 1), fov=38, margin=1.4, height=5.0)
    ov = [tag('NEXT YEAR')]
    if sg > 0.35: ov.append(st('FAIR ENOUGH', t, d * 0.35, bg=(46, 139, 58), size=96, y=1440))
    if sg > 0.6: ov.append(tag('WHAT WOULD YOUR FIRST LAW BE?', 1590, dark=True, size=44))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1760 if sg < 0.6 else 1250)

SHOTS = [
    dict(say="[drama] In this town, [flat] the Christmas tree picks the mayor. [n] Whoever the star falls on, runs the town.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.15, 'whoosh', 0.5), (d * 0.6, 'thud', 0.6), (d * 0.62, 'ding', 0.5)]),
    dict(say="[n] In twenty nineteen, it fell on a traffic cone. [flat] Best mayor we've ever had.", fn=s_cone, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'cheer', 0.5)]),
    dict(say="[n] In twenty twenty-three, it fell on Grandad. [flat] He banned Mondays. [n] He lasted two days.", fn=s_grandad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'pop', 0.5), (d * 0.7, 'sad_trombone', 0.35)]),
    dict(say="[n] Mr Hale sleeps under the tree every December. [flat] In a helmet. [n] Never been picked.", fn=s_hale, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] Me? I'm Kit. I'm ten. [flat] I'm the only one in town who doesn't want it.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.5, 'scratch', 0.5)]),
    dict(say="[drama] But this Christmas Eve, [n] the star starts to wobble.", fn=s_wobble, music=0.5, pad=0.2,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.5, 'buzz', 0.4)]),
    dict(say="[n] Nan's got a fishing net. [n] Mr Hale's got a ladder. [flat] The cone is running again.", fn=s_ready, music=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.32, 'pop', 0.4), (d * 0.64, 'ding', 0.5)]),
    dict(say="[up] It falls. [n] Off the net. Off the ladder. Off the cone. [flat] And onto my head.", fn=s_fall, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.3, 'pop', 0.5), (d * 0.45, 'pop', 0.5), (d * 0.6, 'pop', 0.5), (d * 0.78, 'thud', 0.8)]),
    dict(say="[n] I'm the mayor. [flat] I'm ten. [n] I'm not even allowed to cross the road on my own.", fn=s_mayor, music=0.9,
         sfx=lambda d, v: [(0.05, 'cheer', 0.5), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Everyone shouts what my first law should be. [up] No school. Free chips. [flat] Ban Mondays.", fn=s_laws, music=1.0,
         sfx=lambda d, v: [(d * (0.35 + 0.17 * i), 'pop', 0.5) for i in range(3)]),
    dict(say="[n] Then I see Mr Gill. [sad] He's eaten Christmas dinner on his own for six years. [flat] Just him and one sprout.", fn=s_gill, music=0.4,
         sfx=lambda d, v: [(d * 0.45, 'power_down', 0.3)]),
    dict(say="[n] So my first law is, [drama] nobody eats Christmas dinner on their own. [up] One table. The whole town.", fn=s_table, music=1.2,
         sfx=lambda d, v: [(d * 0.15, 'boom', 0.6), (d * 0.6, 'cheer', 0.6)]),
    dict(say="[n] Next year, the star fell on the cone again. [flat] Fair enough. [q] What would your first law be?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'thud', 0.6), (d * 0.35, 'ding', 0.5)]),
]
