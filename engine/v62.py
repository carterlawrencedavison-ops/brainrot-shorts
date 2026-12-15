"""Short 62 — 'In this town, when you lose something, it walks back to you. On little legs.' Car keys cross the road (the lollipop lady helps); Grandad's false teeth walked back from Spain in four months, with a tan; the TV remote is always home before kick-off. Mia: nothing she loses ever comes back (three gloves, one scarf, a hamster called Kevin). Christmas Eve at Grandad's she loses the present she made him. Christmas morning, Grandad gets nothing from her; she says sorry. A knock at the back door, hundreds of little legs: every glove, scarf and pen she ever lost, and Kevin carrying the present. They'd been living in Grandad's shed for three years: they thought it was her house. It sort of is. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, bedroom, dog, DAD, MUM
from v19 import pop
from v21 import GRANDAD

OUTFILE = 'Short 62 - Lost Things Walk Back.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 620; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Three gloves.': '3 gloves.', 'One scarf.': '1 scarf.', 'Eleven pens.': '11 pens.', 'four months.': '4 months.', 'three years.': '3 years.'}
HIGHLIGHT = ['legs.', 'legs', 'walks', 'mia.', 'kevin.', 'kevin', 'present', 'sorry.', 'nothing.', 'tan.', 'shed.', 'home.', 'is.', 'staying.', 'spain.']

MIA = dict(skin=SKIN3, shirt=hexc('e04a6a'), sleeve=hexc('e04a6a'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'long'), scale=0.8, seed=621)
LOLLY = dict(skin=SKIN, shirt=hexc('e8f03a'), sleeve=hexc('e8f03a'), stripe=hexc('d0d0d0'), pants=hexc('2b2f3a'), hair=(hexc('cccccc'), 'bun'), hat=('cap', hexc('f0f0f0')), seed=622)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i):
    rng = random.Random(2600 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])), seed=2610 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

# ---------- walking things ----------
def legs(m, t, h=0.9, w=0.35, ph=0.0, speed=10.0):
    """two little legs + shoes under an object; m is at ground level"""
    out = []
    for s in (-1, 1):
        a = math.sin(t * speed + ph + (0 if s < 0 else math.pi)) * 0.6
        lg = M(m, T(w * s, h, 0), Rx(a))
        out.append(box(M(lg, T(0, -h / 2, 0), S(0.14, h, 0.14)), hexc('222222'), 0, 0.02))
        out.append(box(M(lg, T(0, -h + 0.06, 0.12), S(0.3, 0.14, 0.42)), hexc('f0f0f0'), 0, 0.05))
    return out

def eyes(m, y, z, s=1.0):
    out = []
    for sx in (-1, 1):
        out.append(box(M(m, T(0.18 * sx * s, y, z), S(0.2 * s, 0.24 * s, 0.04)), WHITE, 0, 0))
        out.append(box(M(m, T(0.18 * sx * s, y - 0.02, z + 0.02), S(0.09 * s, 0.12 * s, 0.04)), BLACK, 0, 0))
    return out

def walker(kind, x, z, yaw, t, s=1.0, ph=0.0, carry=None):
    """a lost thing walking home. kind: keys teeth remote glove scarf pen hamster gift"""
    m = M(T(x, 0.12 * abs(math.sin(t * 10 + ph)), z), Ry(yaw), S(s))
    out = legs(m, t, ph=ph)
    b = M(m, T(0, 0.9, 0))
    if kind == 'keys':
        out += key_shape(M(b, T(0, 0.7, 0), Rz(math.pi / 2), S(0.9)))
        out += eyes(b, 1.3, 0.2)
    elif kind == 'teeth':
        out += [box(M(b, T(0, 0.45, 0), S(1.4, 0.35, 0.9)), hexc('e07a8a'), 0, 0.15), box(M(b, T(0, 0.85, 0), S(1.4, 0.35, 0.9)), hexc('e07a8a'), 0, 0.15)]
        for i in range(5):
            out += [box(M(b, T(-0.5 + i * 0.25, 0.65, 0.42), S(0.2, 0.3, 0.1)), hexc('f8f4e8'), 0, 0.03)]
        out += eyes(b, 1.25, 0.3)
        out += [box(M(b, T(0.9, 0.2, 0), S(0.6, 0.5, 0.3)), hexc('3a6ec8'))]  # little suitcase
    elif kind == 'remote':
        out += [box(M(b, T(0, 0.9, 0), S(0.6, 1.8, 0.3)), hexc('222222'), 0, 0.1), box(M(b, T(0, 1.5, 0.16), S(0.2, 0.2, 0.04)), (0.9, 0.1, 0.1), 0.8, 0)]
        out += eyes(b, 1.1, 0.17)
    elif kind == 'glove':
        col = carry or hexc('c8283a')
        out += [box(M(b, T(0, 0.7, 0), S(1.0, 1.2, 0.4)), col, 0, 0.15)] + [box(M(b, T(-0.36 + i * 0.24, 1.55, 0), S(0.2, 0.6, 0.3)), col, 0, 0.08) for i in range(4)]
        out += [box(M(b, T(0.6, 0.8, 0), Rz(-0.5), S(0.22, 0.5, 0.3)), col, 0, 0.08)] + eyes(b, 0.9, 0.22)
    elif kind == 'scarf':
        out += [box(M(b, T(0, 1.0, 0), S(0.7, 2.0, 0.25)), hexc('2e8b3a'), 0, 0.1)] + [box(M(b, T(0, 0.3 + i * 0.5, 0.13), S(0.72, 0.15, 0.04)), WHITE, 0, 0) for i in range(4)]
        out += eyes(b, 1.6, 0.14)
    elif kind == 'pen':
        out += [cyl(M(b, T(0, 0.9, 0), S(0.22, 1.8, 0.22)), carry or hexc('1e4fa0')), cyl(M(b, T(0, 1.9, 0), S(0.22, 0.2, 0.22)), hexc('222222'))]
        out += eyes(b, 1.3, 0.13, 0.6)
    elif kind == 'gift':
        out += gift(M(b, T(0, 0.0, 0)), hexc('c8283a'), s=0.9) + eyes(b, 0.6, 0.47)
    return out

def hamster(x, z, yaw, t, carry=True, s=1.0):
    m = M(T(x, 0.1 * abs(math.sin(t * 14)), z), Ry(yaw), S(s))
    out = [ball(M(m, T(0, 0.75, 0), S(1.0, 0.8, 1.3)), hexc('e0a050')), ball(M(m, T(0, 0.65, 0.45), S(0.7, 0.55, 0.6)), hexc('f6ead8'))]
    out += [ball(M(m, T(0.35 * s, 1.35, 0.5), S(0.28, 0.28, 0.12)), hexc('e8a0a0')) for s in (-1, 1)]
    out += [box(M(m, T(0.2 * s, 1.0, 1.08), S(0.12, 0.14, 0.04)), BLACK, 0, 0) for s in (-1, 1)] + [ball(M(m, T(0, 0.86, 1.16), S(0.12)), hexc('e07a8a'))]
    for s in (-1, 1):
        out += [box(M(m, T(0.35 * s, 0.15, 0.35 + 0.2 * math.sin(t * 14 + s)), S(0.2, 0.2, 0.3)), hexc('e8a0a0'))]
    if carry:
        out += gift(M(m, T(0, 1.45, 0), S(0.9)), hexc('c8283a'))
    return out

def lolly_hand(h):
    return [cyl(M(h, T(0, 1.2, 0.3), S(0.15, 3.0, 0.15)), hexc('dddddd')), cyl(M(h, T(0, 3.0, 0.3), Rx(math.pi / 2), S(1.4, 0.1, 1.4)), WHITE),
            cyl(M(h, T(0, 3.0, 0.38), Rx(math.pi / 2), S(1.1, 0.1, 1.1)), hexc('d42a2a'))]

# ---------- sets ----------
def street(t, n=50):
    items = snowy_street(t, night=False, with_party=False, z_road=-10)
    items += tree_pine(-9, -2, 1.0, lights=True, t=t, snow=True)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def day_env(lights=()):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30, lights=list(lights))

def shed(x, z):
    return [box(M(T(x, 3.0, z), S(7, 6, 5)), hexc('7a5a3a'), 0, 0.1), box(M(T(x, 6.4, z), Rz(0.0), S(7.6, 0.6, 5.6)), hexc('4a3a2a')),
            box(M(T(x, 2.2, z + 2.52), S(2.4, 4.4, 0.1)), hexc('5a4028'))]

def garden_env():
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t)
    k = min(1, sg / 0.8)
    items += walker('keys', lerp(-5, -1.0, k), 2.0, math.pi / 2, t, 1.7)
    items += character(M(T(2.0, 0, 1.0), Ry(-0.9)), folk(1), dict(mouth='grin' if sg > 0.6 else 'flat', eyes='happy' if sg > 0.6 else 'open', larm=(1.2, 0.2)), t)
    c = frame_cam([(-3, 0, 2.0), (2.0, 0, 1.0)], (0.0, 0.1, 1), fov=40, margin=1.2, height=6.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.45: ov.append(st('LOST THINGS WALK HOME', t, d * 0.45, bg=(30, 120, 200), size=72))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_cross(t, d, G):
    sg = t / d
    items = street(t, 40)
    k = ease(min(1, sg / 0.9))
    for i in range(3):
        items += walker('keys', lerp(6, -3, k) + i * 2.2, -9.5 + (i % 2) * 0.8, -math.pi / 2, t, 1.4, ph=i)
    items += character(M(T(-1.0, 0, -8.5), Ry(0.3)), LOLLY, dict(mouth='smile', eyes='open', rarm=(1.2, -0.2), rprop=lolly_hand, larm=(2.0, 1.2)), t)
    c = frame_cam([(-1.0, 0, -8.5), (5, 0, -9.5), (-3, 0, -9.5)], (0.0, 0.12, 1), fov=42, margin=1.25, height=7.5)
    ov = [tag('CAR KEYS')]
    if sg > 0.5: ov.append(st('THE LOLLIPOP LADY HELPS', t, d * 0.5, bg=(230, 160, 30), size=64))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_teeth(t, d, G):
    sg = t / d
    items = street(t, 30)
    k = ease(min(1, sg / 0.6))
    items += walker('teeth', lerp(-6, -1.5, k), 1.5, math.pi / 2 if k < 1 else 0.6, t, 1.6)
    items += character(M(T(2.0, 0, 0.5), Ry(-0.8)), GRANDAD, dict(mouth='open' if sg < 0.6 else 'grin', eyes='wide' if sg < 0.6 else 'happy', larm=(2.4, 0.8) if sg > 0.6 else (0, 0)), t)
    c = frame_cam([(-3.5, 0, 1.5), (2.0, 0, 0.5)], (0.0, 0.12, 1), fov=40, margin=1.35, height=6.0)
    ov = [tag("GRANDAD'S FALSE TEETH"), tag('WALKED BACK FROM SPAIN', 430, dark=True, size=50)]
    if sg > 0.7: ov.append(st('THEY HAVE A TAN', t, d * 0.7, bg=(230, 120, 40), size=90))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_remote(t, d, G):
    sg = t / d
    items = lounge(t) + couch(-1.5, -4.5)
    k = ease(min(1, sg / 0.7))
    items += walker('remote', lerp(7, 2.5, k), 1.5, -math.pi / 2 + 0.6 * k, t, 1.7)
    items += character(M(T(-2.5, 0, -1.5), Ry(math.pi), Rx(0.0)), DAD, dict(lean=0.9, larm=(1.6, 0.3), rarm=(1.6, -0.3), mouth='flat', eyes='open', hyaw=0.0), t)
    c = frame_cam([(-2.5, 0, -1.5), (2.5, 0, 1.5), (6, 0, 1.5)], (0.15, 0.15, 1), fov=42, margin=1.2, height=6.0)
    ov = [tag('THE TV REMOTE'), tag('HOME BEFORE KICK OFF', 430, dark=True)]
    if sg > 0.6: ov.append(st('DAD STILL CHECKS THE SOFA', t, d * 0.6, size=60))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = bedroom(t)
    items += character(M(T(1.5, 0, -1.0), Ry(-0.2)), MIA, dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(1.5, 0, -1.0)], (0.1, 0.12, 1), fov=40, margin=1.8, height=5.5)
    ov = [tag('MIA, 11'), st('NEVER CAME BACK:', t, 0.1, bg=(30, 30, 40), size=64, y=1130, rot=0)]
    for i, (t0, l) in enumerate([(0.35, '3 GLOVES'), (0.5, '1 SCARF'), (0.68, 'KEVIN (HAMSTER)')]):
        if sg > t0: ov.append(tag(l, 1240 + i * 95, dark=True, size=52))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_lose(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(0.5, 0, 0.0), Ry(0.0)), MIA, dict(mouth='shock' if sg > 0.45 else 'smile', eyes='wide' if sg > 0.45 else 'happy',
                                                            larm=(2.6, 0.9) if sg > 0.45 else (0, 0), rarm=(2.6, -0.9) if sg > 0.45 else (0, 0)), t)
    c = frame_cam([(0.5, 0, 0.0), (-3.5, 0, -3)], (0.15, 0.12, 1), fov=42, margin=1.3, height=6.0)
    ov = [tag("CHRISTMAS EVE AT GRANDAD'S")]
    if sg > 0.45: ov.append(st("LOST: GRANDAD'S PRESENT", t, d * 0.45, size=66))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_search(t, d, G):
    sg = t / d
    items = lounge(t) + couch(-1.0, -4.5)
    if sg < 0.6:
        items += character(M(T(-1.0, 0, -2.0), Ry(math.pi)), MIA, dict(lean=1.1, larm=(1.5, 0.3), rarm=(1.5, -0.3), mouth='flat', eyes='open'), t)
        lab = 'UNDER THE SOFA' if sg < 0.3 else 'BEHIND THE TREE'
    else:
        items += character(M(T(0.0, 0, 0.5), Ry(-0.6)), MIA, dict(mouth='flat', eyes='open', hpitch=0.4, larm=(1.0, 0.4)), t)
        items += dog(M(T(2.5, 0, 2.0), Ry(-0.4)), t, mood='happy', wag=2.0)
        lab = 'IN THE DOG'
    c = frame_cam([(-1.0, 0, -2.0), (2.5, 0, 2.0)], (0.15, 0.15, 1), fov=42, margin=1.3, height=6.0)
    ov = [tag(lab)]
    if sg > 0.82: ov.append(st('NOTHING', t, d * 0.82, bg=(30, 30, 40), size=120))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_morning(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(-0.9, 0, -3.0), Ry(0.0)), GRANDAD, dict(lleg=-1.5, rleg=-1.5, jump=-0.7, mouth='smile', eyes='open', larm=(0.8, 0.3), rarm=(0.8, -0.3)), t)
    sad = sg > 0.4
    items += character(M(T(2.0, 0, -0.5), Ry(-0.7)), MIA, dict(mouth='sad' if sad else 'flat', eyes='open', hpitch=0.35 if sad else 0.0), t)
    for i, x in enumerate((-4.5, 4.8)):
        items += gift(M(T(x, 0, 0.5)), hexc(SHIRTS[i + 2]))
    c = frame_cam([(-0.9, 0, -3.0), (2.0, 0, -0.5)], (0.05, 0.12, 1), fov=40, margin=1.3, height=6.0)
    ov = [tag('CHRISTMAS MORNING')]
    if sad: ov.append(tag('FROM ME: NOTHING', 430, dark=True))
    if sg > 0.78: ov.append(st('SORRY GRANDAD', t, d * 0.78, bg=(60, 80, 160), size=90))
    return dict(items=items, cam=c, env=lounge_env(t, 0.8), ov=ov, cap_y=1600)

def garden(t, n=30):
    items = ground(hexc('eef2f8'))
    items += building(4, -16, 18, 10, 8, hexc('b56f5a'), seed=2)
    items += tree_pine(11, -6, 0.8, snow=True, star=False)
    items += shed(-6, -9)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

KINDS = ['glove', 'scarf', 'glove', 'pen', 'glove', 'pen', 'pen', 'scarf', 'pen', 'glove']
def horde(t, k, n=10, x0=-6, z0=-5.5, x1=2.0, z1=3.0):
    out = []
    rng = random.Random(3)
    for i in range(n):
        ox, oz = rng.uniform(-2.4, 2.4), rng.uniform(-1.5, 1.5) - i * 0.5
        kk = min(1, max(0, k * 1.3 - i * 0.03))
        x, z = lerp(x0, x1, kk) + ox, lerp(z0, z1, kk) + oz
        yaw = math.atan2(x1 - x0, z1 - z0)
        out += walker(KINDS[i % len(KINDS)], x, z, yaw, t, 0.8, ph=i * 0.7, carry=hexc(SHIRTS[i % 8]))
    return out

def s_knock(t, d, G):
    sg = t / d
    items = garden(t)
    items += horde(t, ease(min(1, sg / 0.9)) * 0.6)
    items += character(M(T(4.5, 0, 1.0), Ry(-1.0)), MIA, dict(mouth='shock' if sg > 0.4 else 'flat', eyes='wide' if sg > 0.4 else 'open'), t)
    c = frame_cam([(-5, 0, -3), (4.5, 0, 1.0), (0, 0, 0)], (0.6, 0.2, 1), fov=46, margin=1.1, height=6.0)
    ov = [tag('KNOCK KNOCK')]
    if sg > 0.45: ov.append(st('HUNDREDS OF LITTLE LEGS', t, d * 0.45, size=64))
    return dict(items=items, cam=c, env=garden_env(), ov=ov, cap_y=1600)

def s_parade(t, d, G):
    sg = t / d
    items = garden(t, 20)
    items += horde(t, 0.6 + 0.4 * ease(min(1, sg / 0.8)), x1=0.0, z1=2.0)
    kev = sg > 0.55
    if kev:
        kk = ease(min(1, (sg - 0.55) / 0.4))
        items += hamster(lerp(-2.0, 0.8, kk), lerp(2.0, 6.0, kk), 0.4, t, s=1.4)
    c = dict(eye=(2.0, 3.8, 10.5), target=(-0.8, 1.5, 1.0), fov=46)
    ov = []
    for i, (t0, l) in enumerate([(0.05, '3 GLOVES'), (0.18, '1 SCARF'), (0.32, '11 PENS')]):
        if sg > t0: ov.append(tag(l, 330 + i * 95, dark=i > 0, size=52))
    if kev: ov.append(st('KEVIN', t, d * 0.55, bg=(230, 160, 30), size=130, y=1440))
    return dict(items=items, cam=c, env=garden_env(), ov=ov, cap_y=1600)

def s_twist(t, d, G):
    sg = t / d
    items = garden(t, 20)
    items += [box(M(T(-6, 2.2, -6.44), S(2.4, 4.4, 0.1)), (1.0, 0.85, 0.5), 0.6)]  # shed door open, glowing
    items += hamster(-2.5, -3.0, 0.2, t, carry=False)
    for i in range(4):
        items += walker(KINDS[i], -6.5 + i * 1.4, -4.5, 0.0, t * 0.3, 0.7, ph=i, carry=hexc(SHIRTS[i]))
    items += character(M(T(1.5, 0, 0.5), Ry(-0.6)), MIA, dict(mouth='open' if sg < 0.6 else 'smile', eyes='wide' if sg < 0.6 else 'happy'), t)
    items += character(M(T(3.8, 0, -1.0), Ry(-0.9)), GRANDAD, dict(mouth='grin', eyes='happy', larm=(1.2, 0.6)), t)
    c = frame_cam([(-6, 0, -6.5), (1.5, 0, 0.5), (3.8, 0, -1.0)], (0.35, 0.15, 1), fov=44, margin=1.05, height=7.0)
    ov = [tag("GRANDAD'S SHED"), tag('3 YEARS', 430, dark=True)]
    if sg > 0.55: ov.append(st('THEY THOUGHT IT WAS MY HOUSE', t, d * 0.55, bg=(60, 80, 160), size=56))
    return dict(items=items, cam=c, env=garden_env(), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(-0.9, 0, -3.0), Ry(0.0)), GRANDAD, dict(lleg=-1.5, rleg=-1.5, jump=-0.7, mouth='grin', eyes='happy',
                                                                  larm=(1.6, 0.2), rarm=(1.6, -0.2), rprop=lambda h: gift(M(h, T(0.8, 0.3, 0.6), S(0.6)), hexc('c8283a'))), t)
    items += character(M(T(1.9, 0, -0.8), Ry(-0.6)), MIA, dict(mouth='grin', eyes='happy'), t)
    items += hamster(3.6, 1.2, -0.4, t, carry=False, s=1.3)
    c = frame_cam([(-0.9, 0, -3.0), (1.9, 0, -0.8), (3.6, 0, 1.2)], (0.05, 0.12, 1), fov=40, margin=1.25, height=6.0)
    ov = [tag('GRANDAD LOVES IT'), tag("KEVIN'S STAYING", 430, dark=True)]
    if sg > 0.5: ov.append(st('WHAT WOULD YOU WANT BACK?', t, d * 0.5, size=58))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, when you lose something, it walks back to you. [flat] On little legs.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.45, 'pop', 0.5)]),
    dict(say="[n] Car keys cross the road on their own. [flat] The lollipop lady helps.", fn=s_cross, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] Grandad's false teeth walked back from Spain. [flat] Took them four months. [n] They've got a tan.", fn=s_teeth, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.7, 'pop', 0.5)]),
    dict(say="[n] The TV remote is always home before kick off. [flat] Dad still checks the sofa.", fn=s_remote, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.6, 'thud', 0.5)]),
    dict(say="[n] Me? I'm Mia. [flat] Nothing I lose ever comes back. [n] Three gloves. One scarf. [flat] A hamster called Kevin.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'pop', 0.4), (d * 0.5, 'pop', 0.4), (d * 0.68, 'sad_trombone', 0.4)]),
    dict(say="[drama] But one day, it's Christmas Eve at Grandad's. [n] And I lose the present I made him.", fn=s_lose, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'boom', 0.6)]),
    dict(say="[n] I look everywhere. Under the sofa. Behind the tree. [flat] In the dog. [n] Nothing.", fn=s_search, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.3), (d * 0.3, 'whoosh', 0.3), (d * 0.6, 'whoosh', 0.3), (d * 0.82, 'thud', 0.5)]),
    dict(say="[n] Christmas morning. Grandad opens his presents. Socks from Mum. A calendar from Dad. [sad] Nothing from me. [n] I say sorry.", fn=s_morning, music=0.4,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.78, 'sad_trombone', 0.3)]),
    dict(say="[n] Then there's a knock at the back door. [drama] And the sound of hundreds of little legs.", fn=s_knock, music=0.8,
         sfx=lambda d, v: [(0.05, 'door', 0.6), (d * 0.45, 'riser', 0.5)]),
    dict(say="[up] Three gloves. One scarf. Eleven pens. [hype] And Kevin. Carrying the present.", fn=s_parade, music=1.2,
         sfx=lambda d, v: [(d * 0.05, 'pop', 0.4), (d * 0.18, 'pop', 0.4), (d * 0.32, 'pop', 0.4), (d * 0.55, 'cheer', 0.6)]),
    dict(say="[n] They'd been living in Grandad's shed. [flat] For three years. [n] They thought it was my house. [sad] It sort of is.", fn=s_twist, music=0.6,
         sfx=lambda d, v: [(0.05, 'door', 0.4), (d * 0.55, 'ding', 0.4)]),
    dict(say="[n] Grandad loves the present. [flat] Kevin's staying. [q] In this town, what would you want to walk back to you? [flat] Tell me.", fn=s_end, music=0.9, pad=1.0,
         sfx=lambda d, v: [(0.05, 'cheer', 0.4), (d * 0.5, 'pop', 0.5)]),
]
