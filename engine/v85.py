"""Short 85 — 'In this town, if you see a queue, you have to join it. It's the law.' Dad's been in one since Tuesday (doesn't know what it's for); Nan and Grandad met in a queue, got married in it, never reached the front; bank robbers waited four hours, then the bank shut. Billie is the only one who asks 'what's this queue for?'. Christmas Eve two queues bump into each other: one queue, the whole town (and the dog) in it; Santa lands, sees it, joins the back. Billie walks past four hundred people looking for the front: there isn't one, it's a circle. Mr Hale: 'I stopped to tie my shoelace. On the ninth.' She stands on a box: 'queue for going home starts here'. Everyone home by midnight, Santa first. Christmas morning she bends down to tie her shoelace. Oh no. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from lib4 import SANTA
from v64 import tag, st, folk, day_env, bub

OUTFILE = 'Short 85 - You Have To Join The Queue.mp4'
HOOK = None
MUSIC = 'party'; BPM = 104; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 850; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'four hundred': '400', 'four hours.': '4 hours.', 'Six hours': '6 hours'}
HIGHLIGHT = ['queue,', 'queue', 'queue.', 'law.', 'tuesday.', 'front.', 'shut.', 'billie.', 'for?', 'ask.', 'town', 'dog\'s', 'santa', 'back.', 'circle.', 'shoelace.', 'ninth.', 'home', 'here.', 'midnight.', 'first.', 'no.']

BILLIE = dict(skin=SKIN2, shirt=hexc('f2c230'), sleeve=hexc('f2c230'), pants=hexc('2b3f6a'), hair=(hexc('2a1a12'), 'curly'), scale=0.8, seed=851)
DADC = dict(DAD, glasses=None, hat=('beanie', hexc('d42a2a')))
NAN0 = dict(NAN, glasses=None)
GRANDAD = dict(GRANDAD, glasses=None)
HALE = dict(HALE, glasses=None)
NANC = dict(NAN0, hat=('beanie', hexc('8a3ab0')))

def street(t, night=False, n=25):
    items = snowy_street(t, night=night, with_party=False, z_road=-14)
    if n: items += snow(t, (0, 0, 0), n, 25)
    return items

def nightenv():
    return env(NIGHT, sun_col=(0.5, 0.55, 0.8), amb_sky=(0.42, 0.44, 0.58), amb_gnd=(0.2, 0.2, 0.26),
               lights=[((-6, 8.5, 3), (1.1, 0.85, 0.5), 24), ((7, 8.5, 1), (1.1, 0.85, 0.5), 24)], shadow_center=(0, 2, 0), shadow_size=34)

def line(t, n, front=(0, 1.5), step=(-0.95, -2.6), yaw=0.3, seed=0, styles=None, pose=None):
    """queue receding from camera; person 0 at the front, facing the camera"""
    out = []
    for i in range(n):
        x = front[0] + step[0] * i; z = front[1] + step[1] * i
        s = (styles or {}).get(i, folk(seed + i))
        p = dict(mouth='flat', eyes='open', hroll=0.05 * math.sin(t * 1.3 + i * 2))
        if pose: p.update(pose(i) or {})
        out += character(M(T(x, 0, z), Ry(yaw)), s, p, t)
    return out

def line_cam(h=8.6, x=3.6, z=17, tx=-1.5, ty=3.2, tz=-2.5, fov=40):
    return dict(eye=(x, h, z), target=(tx, ty, tz), fov=fov)

def s_hook(t, d, G):
    sg = t / d
    items = street(t) + line(t, 7)
    # a new person walks past, stops, joins
    k = min(1, sg / 0.45)
    items += character(M(T(lerp(8, 3.4, k), 0, lerp(-3, 1.5, k)), Ry(-0.7 if k < 1 else -0.1)), folk(9), dict(walk=1.0 if k < 1 else 0, mouth='flat' if k < 1 else 'shock', eyes='wide' if k >= 1 else 'open'), t)
    c = line_cam(x=2.0, tx=-0.2)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.45: ov.append(st('SEE A QUEUE? JOIN IT.', t, d * 0.45, bg=(200, 30, 40), size=80, y=1440))
    if sg > 0.8: ov.append(tag("IT'S THE LAW", 1590, dark=True, size=54))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def flask(hand):
    return [cyl(M(hand, T(0, 0.1, 0.5), S(0.5, 1.0, 0.5)), hexc('2f7de0')), cyl(M(hand, T(0, 0.7, 0.5), S(0.4, 0.3, 0.4)), WHITE)]

def s_dad(t, d, G):
    sg = t / d
    items = street(t)
    beardy = dict(DADC, beard=hexc('5a4030'), glasses=None)
    items += line(t, 5, front=(0.6, 2.0), styles={0: beardy}, seed=20, pose=lambda i: dict(eyes='tired', rarm=(1.0, -0.1), rprop=flask) if i == 0 else None)
    c = frame_cam([(-1.0, 0, 2.0), (1.8, 0, 2.0)], (0.15, 0.2, 1), fov=38, margin=1.35, height=5.0)
    ov = [tag('DAD: IN A QUEUE SINCE TUESDAY', size=46)]
    if sg > 0.5: ov.append(st('FOR WHAT? NO IDEA', t, d * 0.5, bg=(30, 30, 40), size=86, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def bouquet(hand):
    out = [cyl(M(hand, T(0, 0.0, 0.5), S(0.35, 0.7, 0.35)), hexc('2e8b3a'))]
    for i in range(6):
        a = i * 1.05
        out.append(ball(M(hand, T(0.28 * math.cos(a), 0.5, 0.5 + 0.28 * math.sin(a)), S(0.36)), [hexc('e85d8a'), WHITE, hexc('f2c94c')][i % 3]))
    return out

def s_nan(t, d, G):
    sg = t / d
    items = street(t)
    wed = sg > 0.3
    veil = lambda hd: [box(M(hd, T(0, 1.45, -0.1), S(1.5, 0.15, 1.5)), WHITE, 0.1), box(M(hd, T(0, 0.5, -0.85), S(1.6, 2.2, 0.1)), WHITE, 0.1)]
    ns = dict(NAN, glasses=None, shirt=WHITE, pants=WHITE, sleeve=WHITE, head_extra=veil) if wed else NAN0
    items += character(M(T(-1.5, 0, 2.0), Ry(0.3)), ns, dict(mouth='grin', eyes='happy', rarm=(1.1, -0.2), rprop=bouquet if wed else None), t)
    items += character(M(T(1.5, 0, 2.0), Ry(-0.3)), dict(GRANDAD, glasses=None), dict(mouth='smile', eyes='happy'), t)
    items += line(t, 4, front=(-1.0, -1.6), step=(1.1, -2.2), seed=30, pose=lambda i: dict(mouth='smile'))
    if wed:
        rng = random.Random(3)
        for i in range(50):
            y = 9 - ((t * 2.5 + rng.uniform(0, 9)) % 9)
            items.append(box(M(T(rng.uniform(-5, 5), y, rng.uniform(0, 4)), Rz(t * 3 + i), S(0.18, 0.18, 0.03)), [hexc('e85d8a'), hexc('f2c94c'), WHITE][i % 3], 0.4, 0))
    c = frame_cam([(-1.8, 0, 2.0), (1.8, 0, 2.0)], (0.0, 0.12, 1), fov=38, margin=1.35, height=5.2)
    ov = [tag('NAN + GRANDAD, 1974')]
    if wed: ov.append(st('MARRIED IN THE QUEUE', t, d * 0.3, bg=(230, 90, 140), size=78, y=1440))
    if sg > 0.65: ov.append(tag('NEVER REACHED THE FRONT', 1590, dark=True, size=48))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def mask(hd):
    return [box(M(hd, T(0, 0.8, 0.64), S(1.3, 0.5, 0.06)), BLACK)] + [box(M(hd, T(0.27 * s, 0.76, 0.68), S(0.3, 0.26, 0.04)), WHITE) for s in (-1, 1)] + \
           [box(M(hd, T(0.27 * s, 0.74, 0.71), S(0.12, 0.14, 0.03)), BLACK) for s in (-1, 1)]

def swag(hand):
    return [ball(M(hand, T(0, -0.4, 0.3), S(1.4, 1.5, 1.2)), hexc('b08a5a')), box(M(hand, T(0, 0.4, 0.3), S(0.4, 0.3, 0.4)), hexc('8a6a3a'))]

def s_bank(t, d, G):
    sg = t / d
    items = ground(hexc('e6ebf2'))
    items += [box(M(T(0, 7, -6), S(18, 14, 3)), hexc('d8d0c0'))]
    items += [cyl(M(T(x, 4, -3.8), S(1.0, 8, 1.0)), WHITE) for x in (-6, -3, 3, 6)]
    items += [box(M(T(0, 8.4, -3.8), S(15, 1.2, 1.8)), WHITE), box(M(T(0, 2.8, -4.4), S(3, 5.6, 0.2)), hexc('5b3d29') if sg < 0.6 else hexc('3a3a44'))]
    rob = lambda i: dict(skin=[SKIN, SKIN3][i], shirt=hexc('222222'), sleeve=hexc('222222'), stripe=WHITE, pants=hexc('222222'), hat=('beanie', BLACK), head_extra=mask, seed=i)
    items += character(M(T(-1.5, 0, 2.2), Ry(0.2)), rob(0), dict(mouth='flat' if sg < 0.6 else 'sad', rarm=(0.4, 0.3), rprop=swag), t)
    items += character(M(T(1.6, 0, 0.8), Ry(-0.15)), rob(1), dict(mouth='flat' if sg < 0.6 else 'shock', larm=(0.3, 0.3) if sg < 0.6 else (2.4, 0.4)), t)
    c = frame_cam([(-2.2, 0, 2.2), (2.2, 0, 0.8)], (0.0, 0.1, 1), fov=40, margin=1.45, height=6.5, lift=0.6)
    ov = [(ui.label_tag('BANK', bg=(40, 90, 60), fg=(255, 255, 255), size=80), 540, 330)]
    if sg < 0.6: ov.append(tag('4 HOURS, VERY POLITE', 1440, dark=True, size=52))
    else: ov.append(st('BANK: CLOSED', t, d * 0.6, bg=(200, 30, 40), size=110, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def s_me(t, d, G):
    sg = t / d
    items = street(t)
    ask = sg > 0.45
    items += character(M(T(-1.6, 0, 3.2), Ry(0.35)), BILLIE, dict(mouth='open' if 0.4 < sg < 0.72 else 'flat', eyes='open', rarm=(2.6, -0.1) if ask else (0.2, 0)), t)
    items += line(t, 5, front=(1.5, 2.0), step=(0.5, -2.6), yaw=-0.2, seed=40, pose=lambda i: dict(mouth='shock', eyes='wide', hyaw=-0.5) if ask else None)
    c = frame_cam([(-2.0, 0, 3.2), (2.0, 0, 2.0)], (0.0, 0.15, 1), fov=38, margin=1.35, height=5.0)
    ov = [tag('BILLIE, 11')]
    if 0.4 < sg < 0.75: ov.append(bub(c, (-1.6, 4.4, 3.2), "WHAT'S THIS|QUEUE FOR?", 'say', size=46, t=t, t0=d * 0.4))
    if sg > 0.72: ov.append(st('ILLEGAL QUESTION', t, d * 0.72, bg=(200, 30, 40), size=90, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def s_merge(t, d, G):
    sg = t / d
    items = street(t, night=True) + tree_pine(0, -9, 1.5, lights=True, t=t, snow=True)
    k = ease(min(1, sg / 0.5))
    gap = lerp(5.5, 1.25, k)
    bump = sg > 0.5
    for s in (-1, 1):
        for i in range(6):
            x = s * (gap + i * 1.9); z = 1.5 - i * 1.7
            items += character(M(T(x, 0, z), Ry(-s * (1.0 if not bump else 0.45))), folk(50 + i + (s > 0) * 10),
                               dict(walk=0.6 if not bump else 0, mouth='shock' if bump and i < 2 else 'flat', eyes='wide' if bump and i < 2 else 'open'), t)
    c = dict(eye=(0, 8.5, 20), target=(0, 3.4, -1), fov=40)
    ov = [tag('CHRISTMAS EVE')]
    if bump: ov.append(st('1 QUEUE. WHOLE TOWN.', t, d * 0.55, bg=(200, 30, 40), size=82, y=1440))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, shake=0.4 if 0.5 < sg < 0.58 else 0, cap_y=1740)

def s_empty(t, d, G):
    sg = t / d
    if sg < 0.62:
        items = ground(hexc('dfe6f0')) + shopfront(-5, -8, hexc('8c5a4a'), hexc('d42a2a'), t, True) + shopfront(5, -8, hexc('6b7a8f'), hexc('2e8b3a'), t, True)
        r = random.Random(1); x = lerp(-5, 5, sg / 0.62)
        items += [ball(M(T(x, 0.8 + 0.3 * abs(math.sin(t * 5)), 1), Rz(-t * 4), S(1.6)), hexc('a8864a'))]
        items += [box(M(T(x, 0.8 + 0.3 * abs(math.sin(t * 5)), 1), Rz(-t * 4 + i), Rx(i), S(1.7, 0.1, 0.1)), hexc('7a5a2a')) for i in range(5)]
        items += snow(t, (0, 0, 0), 30, 20)
        c = dict(eye=(0, 6, 22), target=(0, 5, -4), fov=40)
        ov = [tag('SHOPS: EMPTY')] + ([tag('DINNER: NOT COOKED', 1440, dark=True, size=54)] if sg > 0.3 else [])
    else:
        items = street(t, night=True)
        items += line(t, 5, front=(-0.4, -1.4), step=(-0.9, -2.4), seed=70)
        items += dog(M(T(0.6, 0, 2.2), Ry(0.3), S(1.25)), t)
        c = frame_cam([(-1.0, 0, 2.2), (2.0, 0, 2.2)], (0.0, 0.15, 1), fov=38, margin=1.3, height=5.0)
        ov = [tag('ALSO IN THE QUEUE:'), st('THE DOG', t, d * 0.62, bg=(200, 120, 30), size=120, y=1440)]
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def sack(hand):
    return [ball(M(hand, T(0, -0.2, -0.3), S(2.0, 2.2, 1.8)), hexc('8a5a30'))]

def s_santa(t, d, G):
    sg = t / d
    items = street(t, night=True)
    join = sg > 0.62
    # the back of the queue: people seen side-on, santa steps in behind
    for i in range(3):
        items += character(M(T(-2.2 - i * 2.2, 0, 1.0 - i * 1.6), Ry(-0.7)), folk(80 + i), dict(mouth='flat', hyaw=0.5 if join and i == 0 else 0), t)
    if not join:
        y = max(0, 4 * (1 - sg / 0.25))
        items += character(M(T(3.0, y, 1.5), Ry(-0.5)), SANTA, dict(mouth='grin' if sg < 0.35 else 'shock', eyes='happy' if sg < 0.35 else 'wide', larm=(0.4, 0.2), rarm=(0.4, 0.3), rprop=sack), t)
    else:
        items += character(M(T(1.2, 0, 1.8), Ry(-0.25)), SANTA, dict(mouth='sad', eyes='tired', hpitch=0.15, rarm=(0.3, 0.3), rprop=sack), t)
    c = frame_cam([(-2.4, 0, 1.0), (3.2, 0, 1.5)], (0.0, 0.12, 1), fov=38, margin=1.15, height=6.6)
    ov = [tag('SANTA LANDS', 190)]
    if join: ov.append(st('JOINS THE BACK', t, d * 0.62, bg=(30, 30, 40), size=100, y=1440))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def s_walk(t, d, G):
    sg = t / d
    items = street(t, night=True, n=15)
    off = (t * 5) % 2.4
    for i in range(9):
        items += character(M(T(-9 + i * 2.4 - off, 0, -0.5), Ry(0.25)), folk(int(90 + i + (t * 5) // 2.4)), dict(mouth='flat', hyaw=0.2), t)
    items += character(M(T(0.0, 0, 2.6), Ry(1.0)), BILLIE, dict(walk=1.0, mouth='pant' if sg > 0.5 else 'flat', eyes='open'), t)
    c = frame_cam([(-2.2, 0, 2.6), (2.2, 0, 2.6)], (0.15, 0.12, 1), fov=38, margin=1.4, height=5.2)
    ov = [tag('6 HOURS TO CHRISTMAS')]
    n = int(400 * min(1, sg / 0.75))
    ov.append((ui.stamp(f'PASSED: {n}', bg=(30, 120, 200), size=90, rot=-3), 540, 1440))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def ring(t, n=24, R=8.5, pose=None, styles=None, cz=-2, spin=0.0):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n + spin
        x = R * math.sin(a); z = cz + R * math.cos(a)
        s = (styles or {}).get(i, folk(100 + i))
        p = dict(mouth='flat')
        if pose: p.update(pose(i) or {})
        out += character(M(T(x, 0, z), Ry(a + math.pi / 2)), s, p, t)
    return out

def s_circle(t, d, G):
    sg = t / d
    items = ground(hexc('dfe6f0')) + tree_pine(0, -2, 1.2, lights=True, t=t, snow=True)
    items += ring(t, styles={1: dict(SANTA), 4: NANC, 5: GRANDAD, 22: DADC, 20: MUM})
    items += character(M(T(0, 0, 10.2), Ry(0.2 if sg < 0.4 else math.pi)), BILLIE, dict(mouth='shock', eyes='wide', larm=(0.6, 1.2), rarm=(0.6, -1.2)), t)
    items += snow(t, (0, 0, 0), 30, 16)
    k = ease(min(1, sg / 0.5))
    c = dict(eye=(0, lerp(7, 34, k), lerp(19, 21, k)), target=(0, lerp(4, 0.5, k), lerp(8, -1.0, k)), fov=44)
    ov = [tag('THE FRONT OF THE QUEUE:', 170)]
    if sg > 0.5: ov.append(st("IT'S A CIRCLE", t, d * 0.5, bg=(200, 30, 40), size=110, y=300))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def s_hale(t, d, G):
    sg = t / d
    items = street(t, night=True, n=15)
    rev = sg > 0.48
    if not rev:
        items += character(M(T(0, 0, 3.4), Ry(0.2)), BILLIE, dict(mouth='open', eyes='open', larm=(1.2, 0.8), rarm=(1.2, -0.8)), t)
        sh = dict(larm=(0.9, 0.9), rarm=(0.9, -0.9), mouth='flat', eyes='open')
        for x, z, s in ((-2.6, 0.2, NANC), (0, -1.2, dict(SANTA)), (2.7, 0.2, DADC)):
            items += character(M(T(x, 0.12 * abs(math.sin(t * 4)), z)), s, sh, t)
        c = frame_cam([(-2.8, 0, 0.5), (2.8, 0, 0.5)], (0.0, 0.16, 1), fov=38, margin=1.15, height=6.0)
        ov = [tag("WHAT'S IT FOR?")] + ([st('NOBODY KNOWS', t, d * 0.3, bg=(30, 30, 40), size=100, y=1440)] if sg > 0.3 else [])
    else:
        items += line(t, 4, front=(1.6, -1.2), step=(1.0, -2.4), seed=130, yaw=-0.3, pose=lambda i: dict(mouth='shock', eyes='wide'))
        items += character(M(T(-0.4, 0, 2.0), Ry(0.15)), dict(HALE, glasses=None), dict(mouth='sad', eyes='tired', rarm=(2.9, -0.1), blush=True, sweat=True), t)
        c = frame_cam([(-1.6, 0, 2.0), (1.4, 0, 2.0)], (0.0, 0.1, 1), fov=38, margin=1.4, height=6.2)
        ov = [tag('MR HALE'), st('TIED HIS SHOELACE', t, d * 0.65, bg=(200, 30, 40), size=88, y=1440) if sg > 0.65 else tag('...', 1440)]
        if sg > 0.86: ov.append(tag('ON DECEMBER 9TH', 1590, dark=True, size=54))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def s_box(t, d, G):
    sg = t / d
    items = street(t, night=True, n=15)
    items += [box(M(T(0, 1.0, 1.5), S(2.6, 2.0, 2.4)), hexc('b08560'), 0, 0.1)]
    items += character(M(T(0, 2.0, 1.5)), BILLIE, dict(mouth='open', eyes='open' if sg < 0.4 else 'wide', larm=(1.8, 0.7) if sg > 0.4 else (0.3, 0.2), rarm=(2.9, -0.1) if sg > 0.4 else (0.3, -0.2)), t)
    for k, (x, z, s) in enumerate(((-3.0, -0.6, NANC), (3.1, -0.6, DADC), (-5.0, -3.5, folk(3)), (5.0, -3.5, folk(4)), (-2.2, -4.2, GRANDAD), (2.2, -4.2, MUM))):
        items += character(M(T(x, 0, z), Ry(-0.25 if x > 0 else 0.25)), s, dict(mouth='smile' if sg > 0.55 else 'flat', eyes='wide' if sg > 0.55 else 'open', hyaw=-0.4 if x > 0 else 0.4), t)
    c = frame_cam([(-3.2, 0, 0), (3.2, 0, 0)], (0.0, 0.08, 1), fov=38, margin=1.2, height=7.0)
    ov = [tag('ONE IDEA')]
    if sg > 0.45: ov.append(st('QUEUE FOR GOING HOME', t, d * 0.45, bg=(46, 139, 58), size=80, y=1440))
    if sg > 0.75: ov.append(tag('STARTS HERE', 1590, dark=True, size=56))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def s_best(t, d, G):
    sg = t / d
    items = street(t, night=True)
    if sg < 0.68:
        st_ = {0: NANC, 1: DADC, 2: MUM, 3: GRANDAD}
        items += line(t, 7, front=(0.8, 3.0 + t * 0.6), styles=st_, seed=140, pose=lambda i: dict(walk=0.7, mouth='grin', eyes='happy', larm=(2.8, 0.3) if i % 2 else None, rarm=(2.8, -0.3) if i % 2 == 0 else None))
        c = line_cam(h=7.5, x=2.5, z=19, tx=-0.8)
        ov = [tag('BEST QUEUE EVER'), st('10/10', t, d * 0.1, bg=(46, 139, 58), size=130, y=1440)]
    else:
        items += character(M(T(0.0, 0, 2.0), Ry(0.3)), SANTA, dict(walk=1.0, mouth='grin', eyes='happy', larm=(2.7, 0.3), rarm=(0.3, 0.3), rprop=sack), t)
        items += line(t, 4, front=(-1.4, -1.5), seed=150, pose=lambda i: dict(mouth='smile', walk=0.6))
        c = frame_cam([(-1.6, 0, 2.0), (1.6, 0, 2.0)], (0.0, 0.12, 1), fov=38, margin=1.4, height=6.0)
        ov = [tag('HOME BY MIDNIGHT'), st('SANTA WENT FIRST', t, d * 0.68, bg=(200, 30, 40), size=90, y=1440)]
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def s_end(t, d, G):
    sg = t / d
    items = street(t)
    tie = sg > 0.38; oh = sg > 0.74
    if not tie:
        p = dict(mouth='smile', eyes='happy', larm=(2.4, 0.4), rarm=(2.4, -0.4))
    elif not oh:
        p = dict(lean=0.75, lleg=-1.5, rleg=0.55, jump=-0.75, larm=(1.0, 0), rarm=(1.0, 0), hpitch=0.1, mouth='flat')
    else:
        p = dict(lean=0.35, lleg=-1.5, rleg=0.55, jump=-0.75, larm=(0.9, 0.2), rarm=(0.9, -0.2), hpitch=-0.3, mouth='shock', eyes='wide')
    items += character(M(T(0.8, 0, 3.0), Ry(0.2)), BILLIE, p, t)
    n = 0 if not tie else min(7, int((sg - 0.42) / 0.05) + 1) if sg > 0.42 else 0
    sty = {0: NAN0, 1: DADC, 2: dict(HALE), 3: MUM, 4: GRANDAD}
    if n: items += line(t, n, front=(-0.1, 0.0), step=(-1.0, -2.3), styles=sty, seed=160, pose=lambda i: dict(mouth='smile', eyes='open'))
    c = dict(eye=(3.0, 6.6, 15.5), target=(-0.6, 3.0, -1.0), fov=40)
    ov = [tag('CHRISTMAS MORNING')]
    if oh:
        ov.append(st('OH NO.', t, d * 0.74, bg=(200, 30, 40), size=140, y=1440))
        ov.append(tag("LONGEST QUEUE YOU'VE EVER BEEN IN?", 1600, dark=True, size=40))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1750)

SHOTS = [
    dict(say="[drama] In this town, [flat] if you see a queue, you have to join it. [n] It's the law.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.45, 'pop', 0.6)]),
    dict(say="[n] Dad's been in one since Tuesday. [flat] He doesn't know what it's for.", fn=s_dad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'pop', 0.5)]),
    dict(say="[n] Nan met Grandad in a queue. [up] They got married in it. [flat] They never reached the front.", fn=s_nan, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'cheer', 0.4), (d * 0.65, 'scratch', 0.4)]),
    dict(say="[n] Our bank robbers waited four hours. [flat] Then the bank shut.", fn=s_bank, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.6, 'door', 0.7)]),
    dict(say="[n] Me? I'm Billie. I'm the only one who asks, [q] what's this queue for? [flat] You're not supposed to ask.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.4, 'pop', 0.4), (d * 0.72, 'buzz', 0.4)]),
    dict(say="[drama] But on Christmas Eve, [n] two queues bump into each other. [flat] Now it's one queue, with the whole town in it.", fn=s_merge, music=0.6,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.5, 'thud', 0.8), (d * 0.55, 'boom', 0.4)]),
    dict(say="[n] The shops are empty. Nobody's cooking dinner. [flat] Even the dog's in it.", fn=s_empty, music=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.62, 'pop', 0.6)]),
    dict(say="[up] Then Santa lands. [n] He sees the queue. [sad] He joins the back.", fn=s_santa, music=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.25, 'thud', 0.6), (d * 0.62, 'sad_trombone', 0.35)]),
    dict(say="[n] Six hours to Christmas. So I walk past four hundred people, looking for the front.", fn=s_walk, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.7, 'riser', 0.4)]),
    dict(say="[drama] There isn't one. [flat] It's a circle.", fn=s_circle, music=0.3, pad=0.5,
         sfx=lambda d, v: [(0.05, 'power_down', 0.4), (d * 0.5, 'boom', 0.7)]),
    dict(say="[n] I ask what it's for. Nobody knows. [n] Then Mr Hale puts his hand up. [flat] I stopped to tie my shoelace. On the ninth.", fn=s_hale, music=0.4,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.4), (d * 0.48, 'whoosh', 0.3), (d * 0.65, 'scratch', 0.5)]),
    dict(say="[n] I've got one idea. I climb on a box. [hype] Queue for going home starts here!", fn=s_box, music=0.7,
         sfx=lambda d, v: [(d * 0.4, 'riser', 0.3), (d * 0.5, 'ding', 0.5)]),
    dict(say="[up] Best queue they've ever been in. [n] Everyone's home by midnight. [flat] Santa went first.", fn=s_best, music=1.1,
         sfx=lambda d, v: [(0.05, 'cheer', 0.6), (d * 0.68, 'ding', 0.5)]),
    dict(say="[n] Christmas morning, I go outside. I bend down to tie my shoelace. [flat] Oh no.", fn=s_end, music=0.8, pad=1.1,
         sfx=lambda d, v: [(0.05, 'ding', 0.4)] + [(d * (0.42 + 0.05 * i), 'pop', 0.4) for i in range(6)] + [(d * 0.74, 'scratch', 0.6)]),
]
