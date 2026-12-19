"""Short 94 — 'In this town, the floor turns into lava. Every day at four o'clock.' Dad's always on the fridge (for safety); Mr Hale teaches maths from the top of a cupboard; the postman's on stilts. Bobby (11) can't jump, so every day at four Dad throws him onto the sofa. Christmas Eve the lava comes up and doesn't go back down: whole town on the roofs, Santa can't park, and the dog's floating down the road on a door. Only Bobby's close enough. He jumps. He misses. It's warm. A bit salty. It's soup. Nobody had ever checked: sixty four years of tomato soup. It's coming from Nan's house: 'I always make a bit extra.' Christmas dinner's soup, fishing rods with bread on. Now the floor's soup every day at four. On Fridays, it's custard. ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog, lounge
from v8 import chair
from v17 import HALE, kid_style
from v19 import pop, SITC
from v21 import GRANDAD
from lib4 import SANTA
from v64 import tag, st, folk, day_env, bub
from v68 import sleigh
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy

OUTFILE = 'Short 94 - The Floor Turns Into Lava.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 132; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 940; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'four': '4', 'Sixty four': '64', 'six': '6'}
HIGHLIGHT = ['lava.', 'lava', 'fridge.', 'safety.', 'cupboard.', 'stilts.', 'bobby.', 'jump.', 'me.', 'up.', 'down.', 'park.', 'dog.', 'door.', 'miss.', 'warm.', 'soup.', 'checked.', 'nan\'s', 'extra.', 'bowls.', 'custard.', '4']

LV = (1.0, .30, .04); LV2 = (1.0, .72, .12); LV3 = (.72, .12, .03)
CU = (1.0, .80, .22); CU2 = (1.0, .92, .55); CU3 = (.92, .66, .12)
BOBBY = dict(skin=SKIN2, shirt=hexc('22b07a'), sleeve=hexc('22b07a'), pants=hexc('2b3f6a'), stripe=WHITE, hair=(hexc('2a1a12'), 'spiky'), scale=.82, seed=941)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))
HANDS = dict(larm=(2.7, .3), rarm=(2.7, .3))

def lava(t, y=.35, w=60, d=60, z=0, n=26, cols=(LV, LV2, LV3), seed=3, area=(12, 12), glow=.75):
    r = random.Random(seed)
    o = [box(M(T(0, y - 1.5, z), S(w, 3, d)), cols[0], glow, 0)]
    for i in range(n):
        x = r.uniform(-area[0], area[0]) + .5 * math.sin(t * .7 + i); zz = z + r.uniform(-area[1], area[1]) + .5 * math.cos(t * .6 + i * 2)
        s = r.uniform(.8, 2.6)
        o.append(cyl(M(T(x, y + .03, zz), S(s, .08, s * .7)), cols[1 + i % 2], glow + .1 * (i % 2 == 0)))
    for i in range(n // 2):
        q = (t * .8 + r.random()) % 1; b = math.sin(q * math.pi) * r.uniform(.4, .9)
        o.append(ball(M(T(r.uniform(-area[0], area[0]), y + b * .25, z + r.uniform(-area[1], area[1])), S(b)), cols[1], glow))
    return o
def hot(e, y=2, k=1.0): return env(e, amb_gnd=(.62 * k, .28 * k, .12 * k), lights=[((-3, y, 4), (1.0 * k, .42 * k, .12 * k), 16), ((4, y, 2), (1.0 * k, .42 * k, .12 * k), 16)])
def lounge_(t): return lounge(t, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
def clock(txt, y=330): return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 90, 60), size=72), 540, y)

def s_hook(t, d, G):
    sg = t / d; on = sg > .5; k = eout((sg - .5) / .08)
    items = lounge_(t) + couch(0, -.6, hexc('3f6fb5'))
    who = ((-2.2, MUM0), (0, BOBBY), (2.2, GD))
    for i, (x, s) in enumerate(who):
        z = lerp(2.6, -.2, k); y = lerp(0, 1.95, k) + (1.6 * math.sin(math.pi * k) if 0 < k < 1 else 0)
        p = dict(mouth='smile', eyes='open') if not on else dict(HANDS, mouth='shock', eyes='wide', hroll=.06 * math.sin(t * 20 + i))
        items += character(M(T(x, y, z), Ry(-.06 * x)), s, p, t)
    if on: items += lava(t, lerp(-.6, .5, k), area=(6, 6), z=1)
    c = frame_cam([(-2.5, 0, 1), (2.5, 0, 1)], (0.0, 0.22, 1), fov=40, margin=1.08, height=7.2)
    ov = [tag('IN THIS TOWN', 200), clock('15:59' if not on else '16:00')]
    if on: ov.append(st('LAVA', t, d * .52, bg=(240, 70, 10), size=170, y=1500))
    return dict(items=items, cam=c, env=cosy(t) if not on else hot(cosy(t)), ov=ov, cap_y=1700 if on else 1560, shake=.16 if .5 < sg < .75 else 0, flash=.4 * max(0, 1 - (t - d * .5) * 6) if on else 0, flash_col=(1, .5, .2))

def fridge(x, z): return [box(M(T(x, 3.1, z), S(4.2, 6.2, 3.2)), hexc('e8edf2'), 0, .12), box(M(T(x, 4.1, z + 1.62), S(4.0, .08, .04)), hexc('8a929c'), 0, 0), box(M(T(x - 1.5, 3.0, z + 1.75), S(.18, 1.5, .2)), hexc('8a929c')), box(M(T(x - 1.5, 5.0, z + 1.75), S(.18, 1.1, .2)), hexc('8a929c')),
    box(M(T(x + .7, 5.2, z + 1.64), Rz(.1), S(.9, 1.1, .03)), hexc('ffe27a')), box(M(T(x + .3, 2.8, z + 1.64), Rz(-.12), S(1.0, .8, .03)), hexc('8ad0ff'))]
def chicken(h0):
    h = UP(h0); return [ball(M(h, T(0, .55, .1), S(.85, 1.0, .85)), hexc('c8823e')), cyl(M(h, T(0, 0, .1), S(.25, .7, .25)), WHITE)]
def s_dad(t, d, G, straw=False):
    sg = t / d
    items = kitchen(t) + lava(t, .45, area=(6, 5), z=2) + fridge(0, .4)
    items += character(M(T(0, 4.35, 1.2)), DAD0, dict(lleg=-1.45, rleg=-1.45, mouth='grin' if math.sin(t * 9) > 0 else 'flat', eyes='happy' if sg > .55 else 'open', rarm=(1.55, .35) if not straw else (.5, .3), rprop=chicken if not straw else None, larm=(.6, .25)), t)
    if straw: items += [cyl(M(T(.0, 4.72, 2.6), Rx(-.22), S(.2, 8.2, .2)), hexc('ff5aa5'), .3)] + [cyl(M(T(.0, 4.72, 2.6), Rx(-.22), T(0, -3.5 + i * 1.4, 0), S(.22, .6, .22)), WHITE, .3) for i in range(6)]
    c = frame_cam([(-2.1, 1.0, 1), (2.1, 1.0, 1)], (0.0, 0.06, 1), fov=40, margin=1.12, height=10.0)
    ov = [tag('DAD, EVERY DAY' if not straw else 'DAD, STILL', 180)]
    if straw:
        if sg > .55: ov.append(st("HE'S GOT A STRAW", t, d * .58, bg=(230, 60, 140), size=96, y=1480))
    elif sg > .6: ov.append(st("IT'S FOR SAFETY", t, d * .62, bg=(40, 120, 220), size=100, y=1480))
    return dict(items=items, cam=c, env=hot(kenv()), ov=ov, cap_y=1660)

def s_hale(t, d, G):
    sg = t / d; b = sg > .56
    if not b:
        items = room(floor=hexc('9a8a6a'), wall=hexc('d8e2c8'), wall2=hexc('c8d4b6'), w=26, d=20, h=22) + lava(t, .45, area=(7, 5), z=2)
        items += [box(M(T(-2.6, 7.6, -9.6), S(7, 4.4, .2)), hexc('2f5d46'), .1, .03)] + [box(M(T(-3.2 + i * .8, 8.2 - .5 * (i % 2), -9.45), S(.5, .12, .04)), WHITE, .3, 0) for i in range(4)]
        items += [box(M(T(1.6, 2.6, -1), S(3.4, 5.2, 2.4)), hexc('a06a38'), 0, .06), box(M(T(1.6, 2.6, .22), S(.1, 4.8, .04)), hexc('5a3a1c')), ] + [ball(M(T(1.6 + s * .35, 2.7, .3), S(.22)), hexc('e8b93a')) for s in (-1, 1)]
        items += character(M(T(1.6, 5.2, -.6), Ry(-.2)), HALE0, dict(mouth='open', talk=1, rarm=(.5, .2), larm=(2.2, .5), hroll=.05), t)
        for x, z, i in ((-2.6, .4, 1), (-.9, 2.6, 3)):
            items += [box(M(T(x, 2.0, z), S(1.9, .25, 1.6)), hexc('c8a070')), box(M(T(x, 1.0, z), S(1.6, 1.9, 1.2)), hexc('8a8a90'))]
            items += character(M(T(x, 2.12, z), Ry(.3)), kid_style(i), dict(mouth='flat', eyes='open', hpitch=-.2, hyaw=.3, rarm=(2.8, .1) if i == 3 else (.2, .1)), t)
        c = frame_cam([(-3.1, 0, 0), (3.1, 0, 0)], (-.04, 0.06, 1), fov=40, margin=1.1, height=10.2)
        return dict(items=items, cam=c, env=hot(kenv()), ov=[tag('MATHS', 180)], cap_y=1640)
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + lava(t, .45, area=(9, 9), w=140, d=80)
    sw = .22 * math.sin(t * 5)
    post = dict(skin=SKIN2, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('2b3f6a'), hair=(hexc('222222'), 'flat'), hat=('cap', hexc('2b3f6a')), seed=942)
    letter = lambda h0: [box(M(UP(h0), T(0, .4, .1), S(.95, .65, .06)), WHITE, .2, 0), box(M(UP(h0), T(.3, .55, .14), S(.18, .18, .03)), hexc('d42a2a'), .2, 0)]
    x = .5 * math.sin(t * 2)
    items += character(M(T(x, 4.6, 1), Rz(.05 * math.sin(t * 5))), post, dict(lleg=sw, rleg=-sw, mouth='flat', eyes='wide', rarm=(1.6, .3), rprop=letter, larm=(1.2, 1.0), sweat=True), t)
    items += [box(M(T(x + s * .5, 4.6, 1), Rx(-s * sw * .5), T(0, -2.3, 0), S(.34, 5.0, .34)), hexc('b07a3c')) for s in (-1, 1)]
    c = frame_cam([(-2.0, 0, 1), (2.0, 0, 1)], (0.0, 0.05, 1), fov=40, margin=1.08, height=12.2)
    return dict(items=items, cam=c, env=hot(day_env(), k=.8), ov=[tag('FIRST CLASS', 180)], cap_y=1640)

def s_me(t, d, G):
    sg = t / d
    items = lounge_(t)
    hop = .14 * abs(math.sin(t * 5)) if sg > .42 else 0
    items += character(M(T(0, hop, 1.8)), BOBBY, dict(mouth='smile' if sg < .42 else 'flat', eyes='open' if sg < .42 else 'closed' if hop > .07 else 'open', larm=(.3, .2) if sg < .42 else (2.3 if hop > .04 else .6, .4), rarm=(.3, .2) if sg < .42 else (2.3 if hop > .04 else .6, .4)), t)
    c = frame_cam([(-1.6, 0, 1.8), (1.6, 0, 1.8)], (0.0, 0.08, 1), fov=38, margin=1.2, height=5.6)
    ov = [tag('BOBBY, 11')]
    if sg > .45: ov.append(st('JUMP: 2 CM', t, d * .5, size=120, y=1440))
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1640)

def s_throw(t, d, G):
    sg = t / d; k = min(1, max(0, (sg - .42) / .3)); land = k >= 1
    items = lounge_(t) + couch(3.6, -.8, hexc('3f6fb5'), rot=-.35) + lava(t, .4, area=(7, 4), z=2)
    items += [box(M(T(-3.0, .9, .2), S(2.4, 1.8, 2.2)), hexc('6b4a33'), 0, .06)]
    items += character(M(T(-3.0, 1.8, .2), Ry(.9)), DAD0, dict(mouth='open' if k > 0 else 'flat', eyes='wide' if k > 0 else 'open', larm=(2.9, 0) if k == 0 else (1.5, .2), rarm=(2.9, 0) if k == 0 else (1.5, .2), lean=-.12 if k == 0 else .25), t)
    if k == 0: m = M(T(-3.0, 8.1, .1), Ry(math.pi / 2), Rx(math.pi / 2), T(0, -2, 0))
    elif not land: m = M(T(lerp(-2.4, 3.2, k), 6.4 + 2.2 * math.sin(math.pi * k) - 2.6 * k, .6), Rz(-k * 7.5), T(0, -2.2, 0))
    else: m = M(T(3.5, 1.9, -.1), Ry(-.35))
    items += character(m, BOBBY, dict(HANDS, mouth='shock', eyes='wide') if not land else dict(lleg=-1.5, rleg=-1.5, jump=-1.4, mouth='flat', eyes='tired', larm=(.4, .2), rarm=(.4, .2)), t)
    c = frame_cam([(-4.3, 0, .5), (4.5, 0, .5)], (0.0, 0.08, 1), fov=42, margin=1.04, height=9.4)
    ov = [clock('16:00')]
    if land: ov.append(st('THANKS, DAD', t, d * .74, bg=(46, 139, 58), size=110, y=1480))
    return dict(items=items, cam=c, env=hot(cosy(t)), ov=ov, cap_y=1660, shake=.1 if .72 < sg < .8 else 0)

# ---- rooftops
def house(x, z, w=5.6, h=6.0, col='a85a48', lit=True):
    o = [box(M(T(x, h / 2, z), S(w, h, 5)), hexc(col), 0, .05), box(M(T(x, h + .12, z), S(w + .5, .35, 5.4)), WHITE, 0, .1)]
    for dx in (-w * .25, w * .25): o.append(box(M(T(x + dx, h - 1.7, z + 2.52), S(1.2, 1.5, .08)), (1, .85, .5) if lit else (.3, .4, .5), .9 if lit else 0, 0))
    return o + [box(M(T(x + w * .33, h + 1.2, z - 1.6), S(1.0, 2.0, 1.0)), hexc('7a4436'), 0, .05), box(M(T(x, 1.4, z + 2.52), S(1.3, 2.8, .08)), hexc('2f5fa0'), 0, 0)]
def back(t, n=50):
    o = []
    for i, x in enumerate((-19, -11.5, 11.5, 19)): o += house(x, -9, 6, 6.5 + i % 2, ['8a6a5a', '7a8a9a', '9a7a5a', '6a7a5a'][i])
    return o + [box(M(T(x, 5, -30), S(9, 10 + (x * 7) % 5, 5)), hexc('2a3252'), 0, 0) for x in range(-40, 41, 10)] + snow(t, (0, 0, 0), n, 22)
def hnight(y): return hot(env(nightenv(), sun_col=(.6, .58, .75), amb_sky=(.48, .48, .62)), y, .85)
WARM = dict(hat=('santa', hexc('d42a2a')))

def s_rise(t, d, G):
    sg = t / d; y = lerp(.2, 3.9, ease(sg / .8))
    items = back(t) + house(-3.4, -1.5) + house(3.4, -1.5, col='6b7a8f') + lava(t, y, w=140, d=90, area=(9, 7), z=3)
    items += character(M(T(-3.9, 6.3, .3), Ry(.15)), dict(MUM0, **WARM), dict(HANDS, mouth='shock', eyes='wide', hpitch=.2) if sg > .5 else dict(mouth='flat', hpitch=.25, eyes='open'), t)
    items += character(M(T(-2.2, 6.3, .5), Ry(.1)), BOBBY, dict(mouth='flat', eyes='wide', hpitch=.25), t)
    items += character(M(T(3.4, 6.3, .3), Ry(-.15)), DAD0, dict(mouth='flat' if sg < .6 else 'shock', eyes='open' if sg < .6 else 'wide', rarm=(1.9, -.35), rprop=chicken, hpitch=.2), t)
    c = frame_cam([(-5.2, 0, 0), (5.0, 0, 0)], (0.0, 0.14, 1), fov=42, margin=1.06, height=12.0)
    ov = [tag('CHRISTMAS EVE', 180)]
    if sg > .62: ov.append(st("IT'S STILL GOING UP", t, d * .64, bg=(240, 70, 10), size=92, y=1520))
    return dict(items=items, cam=c, env=hnight(y + 2), ov=ov, cap_y=1690, shake=.05)

def s_roofs(t, d, G):
    sg = t / d; on = sg > .72; y = 4.0
    items = back(t) + house(0, -2, 10.5, 6, col='a85a48') + lava(t, y, w=140, d=90, area=(9, 7), z=4)
    ppl = [NAN0, GD, HALE0, folk(1), folk(3), folk(6)]
    for i, s in enumerate(ppl[1:]):
        x = -4.2 + i * 2.1; items += character(M(T(x, 6.3, -.4 - .9 * (i % 2)), Ry(-.05 * x)), dict(s, **WARM), dict(mouth='flat', eyes='open', hpitch=-.45 if on else .1, hyaw=-.1 * x * .5 if on else .3 * math.sin(t * 2 + i), larm=(.4, .2), rarm=(.4, .2)), t)
    sx = 2.2 * math.sin(t * 1.6)
    if on:
        sl = M(T(sx, 11.6 + .3 * math.sin(t * 3), -1.5), Ry(.3 * math.cos(t * 1.6)), S(.9))
        items += sleigh(sl) + character(M(sl, T(0, .7, 0)), SANTA, dict(SITC, mouth='flat', eyes='look', look=(math.sin(t * 5), -1), hpitch=.35, larm=(1.3, 0), rarm=(1.3, 0)), t)
    c = frame_cam([(-4.2, 3.4, 0), (4.2, 3.4, 0)], (0.0, 0.06, 1), fov=42, margin=1.02, height=13)
    ov = [tag('THE WHOLE TOWN', 180)] if not on else []
    if on: ov.append(st('NO PARKING', t, d * .76, size=130, y=1500))
    return dict(items=items, cam=c, env=hnight(y + 2), ov=ov, cap_y=1680)

def raft(x, y, z, t, yaw=.5):
    m = M(T(x, y + .12 + .08 * math.sin(t * 2.2), z), Ry(yaw), Rz(.05 * math.sin(t * 1.9)))
    return [box(M(m, S(3.0, .25, 5.6)), hexc('2f8f5a'), 0, .05), ball(M(m, T(1.1, .2, 1.6), S(.3)), hexc('e8b93a'), .2)] + [box(M(m, T(0, .15, zz), S(2.1, .06, 1.9)), hexc('247a4a'), 0, 0) for zz in (-1.35, 1.35)], m
def s_dog(t, d, G):
    sg = t / d; y = 1.0
    x = lerp(-2.2, 1.2, sg)
    items = back(t) + house(-5.5, -7) + house(5.5, -7, col='6b7a8f') + lava(t, y, w=140, d=90, area=(7, 6), z=1)
    r, m = raft(x, y, 1.2, t, yaw=.75); items += r + dog(M(m, T(0, .15, 0), S(1.45)), t, wag=1.5)
    c = frame_cam([(-3.0, y, 1.2), (3.0, y, 1.2)], (0.0, 0.2, 1), fov=38, margin=1.1, height=5.4, lift=.6)
    ov = [tag('THE DOG', 250)]
    if sg > .55: ov.append(st('ON A DOOR', t, d * .6, bg=(47, 143, 90), size=130, y=1440))
    return dict(items=items, cam=c, env=hnight(y + 3), ov=ov, cap_y=1640)

def s_jump(t, d, G):
    sg = t / d; j = min(1, max(0, (sg - .72) / .28)); y = 4.0
    items = back(t) + house(-3.6, -1.5, 5.6) + lava(t, y, w=140, d=90, area=(9, 7), z=3)
    r, m = raft(4.0 + .5 * sg, y, 1.4, t, yaw=.3); items += r + dog(M(m, T(0, .15, 0), Ry(-1.2), S(1.2)), t, wag=1.5)
    for x, s in ((-5.4, DAD0), (-4.0, MUM0)): items += character(M(T(x, 6.3, -1.2), Ry(.4)), dict(s, **WARM), dict(HANDS, mouth='shock', eyes='wide') if j > 0 else dict(mouth='flat', eyes='wide'), t)
    cr = ease((sg - .5) / .2) * (1 if j == 0 else 0)
    items += character(M(T(lerp(-1.9, .4, j), 6.3 + 1.3 * math.sin(math.pi * min(1, j * 1.2)) - .6 * j, .6), Ry(.75)), BOBBY, dict(mouth='flat' if j == 0 else 'shock', eyes='open' if j == 0 else 'wide', larm=(-.8 * cr, .2) if j == 0 else (2.8, .4), rarm=(-.8 * cr, .2) if j == 0 else (2.8, .4), lean=.3 * cr, hyaw=.2), t)
    c = frame_cam([(-5.4, 2.4, 0), (5.2, 2.4, 0)], (0.0, 0.1, 1), fov=lerp(42, 39, ease(sg)), margin=1.02, height=9.6)
    ov = [tag('ONLY ME', 220)] if j == 0 else [st('GERONIMO', t, d * .74, bg=(240, 70, 10), size=140, y=300)]
    return dict(items=items, cam=c, env=hnight(y + 2), ov=ov, cap_y=1640)

def s_miss(t, d, G):
    y = 1.0; k = eout(t / .5)
    items = back(t, 30) + house(-5.5, -7) + house(5.5, -7, col='6b7a8f') + lava(t, y, w=140, d=90, area=(7, 6), z=1)
    r, m = raft(2.9, y, .4, t, yaw=.3); items += r + dog(M(m, T(0, .15, 0), Ry(-.9), S(1.25)), t, wag=0)
    for i in range(3):
        q = min(1, t / d + i * .16) * 4.2
        n = 22
        items += [box(M(T(-1.2 + q * math.cos(a * 2 * math.pi / n), y + .06, 1.8 + q * .7 * math.sin(a * 2 * math.pi / n)), Ry(-a * 2 * math.pi / n), S(.2, .1, .9)), LV2, 1, 0) for a in range(n)]
    for i in range(14):
        a = i * 2.4; h = max(0, 5 * t * 1.6 - 9 * t * t * 1.2 + .4) if t < .9 else 0
        if h: items.append(ball(M(T(-1.2 + math.cos(a) * t * 3.2, y + h * (.6 + .4 * (i % 3)), 1.8 + math.sin(a) * t * 2), S(.45)), LV, .9))
    if t > d * .55: items += [ball(M(T(-1.2 + .25 * math.sin(i * 3), y + .1, 1.8 + .2 * i), S(.5 * abs(math.sin(t * 6 + i)))), LV2, 1) for i in range(3)]
    c = frame_cam([(-3.2, y, 1), (3.4, y, 1)], (0.0, 0.25, 1), fov=38, margin=1.06, height=5.0, lift=.4)
    return dict(items=items, cam=c, env=hnight(y + 3), ov=[st('MISSED', t, .25, size=150, y=360)], cap_y=1500, shake=.2 * (1 - k))

def drips(hd): return [ball(M(hd, T(x, 1.32, z), S(.55, .35, .55)), LV, .7) for x, z in ((-.4, .3), (.3, .35), (.1, -.2))] + [box(M(hd, T(x, .95, .64), S(.14, h, .05)), LV, .7, .02) for x, h in ((-.5, .6), (.5, .4))]
def s_soup(t, d, G):
    sg = t / d; y = 1.6
    items = back(t, 30) + house(-5.5, -8) + house(5.5, -8, col='6b7a8f') + lava(t, y, w=140, d=90, area=(6, 5), z=0)
    r, m = raft(2.7, y, -.9, t, yaw=.2); items += r + dog(M(m, T(0, .15, .2), Ry(-.7), S(1.2)), t, wag=1.6)
    lick = .42 < sg < .72
    items += character(M(T(-.7, lerp(-2.6, -.9, eout(t / .35)) + .06 * math.sin(t * 3), 2.0), Ry(.12)), dict(BOBBY, head_extra=drips), dict(mouth='shock' if sg < .2 else 'flat' if not lick else 'open', eyes='wide' if sg < .42 else 'look' if lick else 'tired', look=(.5, 1), larm=(1.5, .8), rarm=(2.35, -.4) if lick else (1.5, .8), hroll=.12 if lick else 0), t)
    c = frame_cam([(-2.2, y, 1.8), (2.4, y, 1.8)], (0.0, 0.14, 1), fov=36, margin=1.04, height=4.2, lift=.4)
    ov = [tag("I'M FINE?", 300)] if sg < .42 else [tag('NEEDS PEPPER', 300)] if sg < .74 else [st("IT'S SOUP", t, d * .75, bg=(220, 50, 20), size=170, y=340)]
    return dict(items=items, cam=c, env=hnight(y + 4), ov=ov, cap_y=1560)

def s_checked(t, d, G):
    sg = t / d; on = sg > .6; y = 4.0
    items = back(t) + house(0, -2, 10.5, 6) + lava(t, y, w=140, d=90, area=(9, 7), z=4)
    for i, s in enumerate((MUM0, DAD0, HALE0, GD, folk(3))):
        x = -4.2 + i * 2.1; items += character(M(T(x, 6.3, -.4 - .8 * (i % 2)), Ry(-.05 * x)), dict(s, **WARM), dict(mouth='flat', eyes='tired' if on else 'wide', hyaw=(.7 if i % 2 == 0 else -.7) if .25 < sg < .6 else 0, hpitch=.12 if on else 0, larm=(.2, .1) if i != 2 else (2.5, .35), rarm=(.2, .1)), t)
    c = frame_cam([(-4.2, 3.6, 0), (4.2, 3.6, 0)], (0.0, 0.04, 1), fov=lerp(42, 37, ease(sg)), margin=1.0, height=10.6)
    ov = [tag('TIMES CHECKED: 0', 200, dark=True)]
    if on: ov.append(st('TOMATO. SINCE 1962.', t, d * .64, bg=(220, 50, 20), size=92, y=1500))
    return dict(items=items, cam=c, env=hnight(y + 2), ov=ov, cap_y=1690)

def pan(x, z, t):
    o = [box(M(T(x, 1.7, z), S(4.6, 3.4, 3)), hexc('f2f4f6'), 0, .08), box(M(T(x, 1.5, z + 1.52), S(3.6, 2.0, .05)), (.08, .08, .1))]
    o += [cyl(M(T(x, 5.0, z), S(4.0, 3.2, 4.0)), hexc('8a96a8')), cyl(M(T(x, 6.62, z), S(4.15, .2, 4.15)), hexc('6a7688')), cyl(M(T(x, 6.74, z), S(3.8, .16, 3.8)), LV, .6)]
    o += [box(M(T(x + s * 2.3, 5.7, z), S(.7, .3, 1)), hexc('30343e')) for s in (-1, 1)]
    for i, (dx, h) in enumerate(((-1.4, 1.5), (-.75, 2.6), (0, 6.4), (.75, 1.3), (1.4, 2.2))): o.append(box(M(T(x + dx, 6.75 - h / 2, z + math.sqrt(4.4 - dx * dx) + .08), S(.5, h, .3)), LV, .65, .1))
    for i in range(5):
        q = (t * .9 + i * .2) % 1; o.append(ball(M(T(x - 1.2 + i * .6, 6.8 + q * 2.6, z), S(.5 + q * .6)), WHITE, .3) if q < .8 else ball(M(T(x, 6.6, z), S(.1)), LV))
    return o
def ladle(h0):
    h = UP(h0); return [box(M(h, T(0, .9, .1), S(.16, 2.2, .16)), hexc('b07a3c')), ball(M(h, T(0, 2.0, .1), S(.6)), hexc('8a5a2c'))]
def s_nan(t, d, G):
    sg = t / d; on = sg > .62
    items = kitchen(t) + lava(t, .9, area=(6, 5), z=2, n=18) + pan(1.7, -.6, t)
    ap = dict(NAN0, stripe=None, jacket=WHITE)
    items += character(M(T(-1.6, .7, .3), Ry(.5 if not on else .1)), ap, dict(mouth='smile', eyes='happy' if on else 'open', rarm=(1.9 + .2 * math.sin(t * 5), .1), rprop=ladle, larm=(.4, .2) if not on else (1.3, .7)), t)
    items += character(M(T(-3.3, -.2, 3.0), Ry(.9)), dict(BOBBY, head_extra=drips), dict(mouth='flat', eyes='wide' if not on else 'tired', hpitch=-.15), t)
    c = frame_cam([(-3.4, 0, 1), (3.6, 0, 1)], (0.0, 0.1, 1), fov=40, margin=1.02, height=8.6)
    ov = [tag("NAN'S HOUSE", 180)]
    if on: ov.append(bub(c, (-1.6, 5.9, .3), 'I ALWAYS MAKE|A BIT EXTRA', 'say', 60, t=t, t0=d * .62))
    return dict(items=items, cam=c, env=hot(kenv(), k=.7), ov=ov, cap_y=1640)

def bowl(h0):
    h = UP(h0); return [cyl(M(h, T(0, .1, .35), S(1.5, .5, 1.5)), WHITE), cyl(M(h, T(0, .37, .35), S(1.3, .06, 1.3)), LV, .6)]
def s_dinner(t, d, G):
    sg = t / d; y = 3.6
    items = back(t, 30) + house(0, -2, 10.5, 5.6) + lava(t, y, w=140, d=90, area=(9, 7), z=4)
    for i, s in enumerate((MUM0, GD, BOBBY, DAD0)):
        x = -4.2 + i * 1.95; dip = .8 + .5 * math.sin(t * 2.5 + i * 1.4)
        items += character(M(T(x, 4.35, .3)), dict(s, **WARM), dict(lleg=-1.4, rleg=-1.4, mouth='grin' if i % 2 else 'smile', eyes='happy', rarm=(1.5, 0), larm=(.4, .1), hyaw=.1 * math.sin(t + i)), t)
        hx = x + 1.2 * s.get('scale', 1); hy = 4.35 + 3.6 * s.get('scale', 1) + .1
        items += [box(M(T(hx, hy + .6, 3.4), Rx(-.35), S(.13, .13, 3.4)), hexc('b07a3c')), box(M(T(hx, (hy + 1.1 + y + dip) / 2, 5.0), S(.05, max(.2, hy + 1.1 - y - dip), .05)), WHITE, .3, 0), box(M(T(hx, y + dip - .2, 5.0), Rz(.2), S(.85, .85, .26)), hexc('d9a05a'), .05, .12), box(M(T(hx, y + dip - .2, 5.14), Rz(.2), S(.6, .6, .04)), hexc('f4dcae'), .1, .1)]
    items += character(M(T(3.9, 4.35, .3), Ry(-.1)), SANTA, dict(lleg=-1.4, rleg=-1.4, mouth='grin', eyes='happy', larm=(1.5, -.2), rarm=(1.5, -.2), rprop=bowl), t)
    n = int(min(4, max(0, (sg - .55) * 14)))
    items += [cyl(M(T(3.9 + .08 * math.sin(i * 2 + t * 4), 10.6 + i * .42, .2), S(1.5, .34, 1.5)), WHITE) for i in range(n)]
    c = frame_cam([(-4.4, 3.0, 2), (4.4, 3.0, 2)], (0.0, 0.1, 1), fov=42, margin=1.0, height=8.4)
    ov = [tag('CHRISTMAS DINNER', 220)]
    if sg > .6: ov.append(st('SANTA: 4 BOWLS', t, d * .64, size=110, y=1480))
    return dict(items=items, cam=c, env=hnight(y + 4), ov=ov, cap_y=1660)

def ring(m, c=hexc('ff5aa5')): return [ball(M(m, T(1.45 * math.cos(a * .524), 0, 1.15 * math.sin(a * .524)), S(.95)), c if a % 2 else WHITE, .1) for a in range(12)]
def s_end(t, d, G):
    sg = t / d; cu = sg > .62; y = 1.3
    cols = (CU, CU2, CU3) if cu else (LV, LV2, LV3)
    items = snowy_street(t, night=False, with_party=False, z_road=-18) + tree_pine(-6.5, -8, 1.0, lights=True, t=t, snow=True) + lava(t, y, w=140, d=90, area=(8, 6), cols=cols, glow=.55)
    for i, (x, z, s, yaw) in enumerate(((-2.7, .8, BOBBY, .15), (0, -.8, NAN0, 0), (2.8, .6, dict(DAD0, hat=('beanie', hexc('2f7de0'))), -.15))):
        b = .12 * math.sin(t * 3 + i * 2); yy = (-.5, .9, -.9)[i] + b
        items += character(M(T(x, yy, z), Ry(yaw)), s, dict(mouth='grin', eyes='happy', larm=(1.5 + .9 * abs(math.sin(t * 5 + i)), .7), rarm=(1.5 + .9 * abs(math.cos(t * 5 + i)), .7)) if i != 1 else dict(mouth='smile', eyes='happy', rarm=(2.0, .2), rprop=ladle, larm=(1.2, .6)), t)
        if i != 1: items += ring(M(T(x, y + .35 + b, z)), [hexc('ff5aa5'), 0, hexc('2f7de0')][i])
    r, m = raft(.2, y, 4.0, t, yaw=1.45); items += r + dog(M(m, T(0, .15, 0), Ry(-.9), S(.95)), t, wag=1.6)
    c = frame_cam([(-3.2, 0, .8), (3.2, 0, .8)], (0.0, 0.14, 1), fov=40, margin=1.06, height=6.4)
    ov = [clock('16:00', 240)]
    if cu: ov = [clock('FRIDAY, 16:00', 240), st('CUSTARD', t, d * .64, bg=(240, 180, 20), size=160, y=1440), tag('SOUP OR CUSTARD?', 1800, dark=True, size=54)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640, flash=.3 * max(0, 1 - (t - d * .62) * 6) if cu else 0)

SHOTS = [
    dict(say="[drama] In this town, the floor turns into lava. [flat] Every day at four o'clock.", fn=s_hook, music=.8, sfx=lambda d, v: [(.1, 'bong', .4), (d * .5, 'boom', .6), (d * .54, 'whoosh', .5)]),
    dict(say="[n] Dad's always on the fridge. [flat] He says it's for safety.", fn=s_dad, music=.9, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .62, 'pop', .5)]),
    dict(say="[n] Mr Hale teaches maths from the top of a cupboard. [flat] The postman's on stilts.", fn=s_hale, music=.9, sfx=lambda d, v: [(.05, 'snap', .4), (d * .56, 'whoosh', .5)]),
    dict(say="[n] Me? I'm Bobby. I'm the only one in town who can't jump. [flat] At all.", fn=s_me, music=.6, sfx=lambda d, v: [(.05, 'pop', .4), (d * .5, 'thud', .5), (d * .7, 'thud', .4)]),
    dict(say="[n] So every day at four, Dad throws me.", fn=s_throw, music=.9, pad=.45, sfx=lambda d, v: [(d * .42, 'whoosh', .9), (d * .72, 'thud', .9), (d * .76, 'pop', .5)]),
    dict(say="[drama] But on Christmas Eve, the lava comes up. [n] Past the sofa. Past the windows. [flat] And it doesn't go back down.", fn=s_rise, music=.4, sfx=lambda d, v: [(.1, 'riser', .6), (d * .64, 'boom', .5)]),
    dict(say="[up] By six o'clock, the whole town's on the roof. [n] Mr Hale's giving out homework. [flat] Santa can't park.", fn=s_roofs, music=.9, sfx=lambda d, v: [(.1, 'whoosh', .4), (d * .76, 'buzz', .6)]),
    dict(say="[drama] Then I see the dog. [n] He's floating down the road. [flat] On somebody's front door.", fn=s_dog, music=.6, sfx=lambda d, v: [(.1, 'ding', .4), (d * .6, 'pop', .6)]),
    dict(say="[n] Dad can't reach him. Nobody can. Only me. [drama] So I jump.", fn=s_jump, music=.5, pad=.4, sfx=lambda d, v: [(d * .3, 'riser', .5), (d * .72, 'whoosh', .9)]),
    dict(say="[flat] I miss.", fn=s_miss, music=0, pad=1.1, sfx=lambda d, v: [(.02, 'boom', .8), (.05, 'thud', .7)]),
    dict(say="[n] It's warm. [q] It's a bit salty? [flat] It's soup.", fn=s_soup, music=.15, pad=.5, sfx=lambda d, v: [(.02, 'whoosh', .5), (d * .75, 'ding', .7)]),
    dict(say="[n] Sixty four years. [flat] And nobody had ever checked.", fn=s_checked, music=.5, pad=.35, sfx=lambda d, v: [(d * .3, 'scratch', .4), (d * .64, 'sad_trombone', .3)]),
    dict(say="[n] So me and the dog follow it up the road, to Nan's house. [flat] She says, I always make a bit extra.", fn=s_nan, music=.8, sfx=lambda d, v: [(.05, 'door', .5), (d * .62, 'pop', .6)]),
    dict(say="[n] So Christmas dinner was soup. [up] Santa had four bowls.", fn=s_dinner, music=.9, sfx=lambda d, v: [(.1, 'ding', .4), (d * .64, 'cheer', .5)]),
    dict(say="[n] Dad's still on the fridge. [flat] He's got a straw.", fn=lambda t, d, G: s_dad(t, d, G, True), music=.9, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .58, 'pop', .6)]),
    dict(say="[n] Now in this town, the floor turns into soup. Every day at four. [flat] On Fridays, it's custard.", fn=s_end, music=1.0, pad=.8, sfx=lambda d, v: [(.1, 'bong', .35), (.2, 'cheer', .4), (d * .64, 'boom', .5)]),
]
