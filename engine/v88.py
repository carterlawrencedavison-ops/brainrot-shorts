"""Short 88 — 'In this town, no door ever goes to the same place twice.' Dad went for a wee, he's in Norway; Mr Hale opened his classroom and it was a swimming pool; the postman's on the moon (parcels might be late). Tilly (10): every door she opens goes to her own kitchen (front door, dentist, fridge: kitchen). Christmas Eve nobody can get home: Nan's in Egypt, Santa tried a cat flap and he's in a car wash. Dad rings from Norway: 'every door I try is the wrong one.' Tilly opens the kitchen door and shouts 'dinner's ready!': they all walk in, 400 people, Santa covered in bubbles. Nan: a door only takes you home if somebody's waiting behind it, and Mum was always in that kitchen. Now everybody waits for somebody... except at the loo. Dad's back in Norway. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog
from v3 import kitchen as _kitchen
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from lib3 import fjord, sea, viking_hut
from lib4 import SANTA, turkey
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv

OUTFILE = 'Short 88 - Every Door Goes Somewhere Else.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 96; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 880; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Four hundred': '400'}
HIGHLIGHT = ['door', 'twice.', 'norway.', 'pool.', 'moon.', 'late.', 'tilly.', 'kitchen.', 'home.', 'egypt.', 'wash.', 'wrong', 'ready!', 'in.', 'bubbles.', 'waiting', 'waiting.', 'mum', 'loo.']

TILLY = dict(skin=SKIN3, shirt=hexc('ff7a3c'), sleeve=hexc('ff7a3c'), pants=hexc('3a4a7a'), stripe=WHITE, hair=(hexc('1a1210'), 'bun'), scale=0.8, seed=881)
ROBE = dict(DAD, glasses=None, shirt=hexc('3f78c8'), sleeve=hexc('3f78c8'), stripe=WHITE, pants=hexc('c8d4e8'))
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
MUM0 = dict(MUM, sleeve=MUM['shirt'])
HALE0 = dict(HALE, glasses=None)
POST = dict(skin=SKIN2, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('2b3f6a'), hair=(hexc('222222'), 'flat'), hat=('cap', hexc('2b3f6a')), seed=882)

def door(x, z, col, inside, yaw=0.0, open_=1.0, glow=0.6, h=6.4):
    """free-standing open door; `inside` = colour seen through it"""
    b = M(T(x, 0, z), Ry(yaw)); w = 3.6
    out = [box(M(b, T(s * (w / 2 + 0.2), h / 2, 0), S(0.45, h, 0.7)), WHITE) for s in (-1, 1)]
    out += [box(M(b, T(0, h + 0.2, 0), S(w + 0.85, 0.45, 0.7)), WHITE)]
    out += [box(M(b, T(0, h / 2, -0.15), S(w, h, 0.1)), inside, glow, 0)]
    lf = M(b, T(-w / 2, 0, 0.3), Ry(-1.9 * open_), T(w / 2, 0, 0))
    out += [box(M(lf, T(0, h / 2, 0), S(w, h, 0.25)), col, 0, 0.05), ball(M(lf, T(w / 2 - 0.4, h / 2, 0.25), S(0.4)), hexc('f2c94c'))]
    return out

def kitchen(t):
    return _kitchen(t) + ground(hexc('d9d4c8'), y=-0.04) + [box(M(T(0, 18, -10.2), S(60, 13, 0.4)), hexc('f0e2b6'), 0, 0)] + \
           [box(M(T(s * 14.5, 9, 0), S(5, 30, 24)), hexc('e6d6a6'), 0, 0) for s in (-1, 1)]

def moon_set():
    items = ground(hexc('a8a8b0')) + stars()
    r = random.Random(4)
    for i in range(16):
        items.append(cyl(M(T(r.uniform(-16, 16), 0.05, r.uniform(-22, 3)), S(r.uniform(1.5, 4), 0.1, r.uniform(1.5, 4))), hexc('85858e')))
    items += [ball(M(T(7, 17, -50), S(13)), hexc('2f7de0'), 0.5), ball(M(T(5, 19.5, -46), S(6, 4, 5)), hexc('3fa34d'), 0.4), ball(M(T(9.5, 14, -45), S(4, 4, 3)), hexc('3fa34d'), 0.4)]
    return items

def moon_env():
    return env(NIGHT, sky_top=(0, 0, 0.02), sky_bot=(0.02, 0.02, 0.06), sun_col=(0.9, 0.9, 0.95), amb_sky=(0.42, 0.42, 0.5), amb_gnd=(0.3, 0.3, 0.34), fog_d=0.0, shadow_center=(0, 2, 0), shadow_size=24)

def kenv():
    return env(INDOOR, sun_col=(0.65, 0.62, 0.55), amb_sky=(0.57, 0.55, 0.5), shadow_center=(0, 2, 2), shadow_size=20)

def s_hook(t, d, G):
    sg = t / d
    items = snowy_street(t, night=False, with_party=False, z_road=-14)
    k = int(min(5, sg * 6))
    cols = [(0.98, 0.8, 0.35), (0.1, 0.1, 0.25), (0.25, 0.7, 0.35), (0.2, 0.65, 0.95), (0.95, 0.4, 0.15), (0.8, 0.5, 0.95)]
    items += door(0, -1.2, hexc('d42a2a'), cols[k], glow=0.9, h=7)
    if k == 0: items += [ball(M(T(0.6, 5.2, -1.05), S(1.4, 1.4, 0.2)), (1, .95, .6), 1.0), box(M(T(0, 1.0, -1.05), S(3.5, 2.0, 0.1)), hexc('e8c880'))]
    if k == 1: items += [ball(M(T(0.5, 5, -1.05), S(1.6, 1.6, 0.2)), hexc('2f7de0'), .8), box(M(T(0, .9, -1.05), S(3.5, 1.8, .1)), hexc('a8a8b0'))]
    if k == 2: items += [box(M(T(x, 2.4, -1.05), Rz(x * .2), S(.4, 5, .1)), hexc('1d5a2a')) for x in (-1.2, -.2, 1.1)]
    if k == 3: items += [box(M(T(0, 1.6, -1.05), S(3.5, 3.2, .1)), hexc('1a5fa8')), box(M(T(.3, 3.6, -1.0), Rz(.785), S(1.1, 1.1, .1)), hexc('5a6670'))]
    if k >= 4: items += [box(M(T(0, 2.0, -1.05), Rz(.785), S(3.0, 3.0, .1)), hexc('4a2a20')), box(M(T(0, 3.9, -1.0), S(1.2, .6, .1)), (1, .6, .1), 1)]
    items += character(M(T(1.7, 0, 1.6), Ry(-0.15)), folk(4), dict(mouth='shock', eyes='wide', hroll=0.06 * math.sin(t * 6), larm=(1.7, .4), rarm=(1.7, .4)), t)
    items += character(M(T(-2.3, 0, 2.6), Ry(0.3)), folk(1), dict(mouth='flat', eyes='tired'), t)
    c = frame_cam([(-2.8, 0, 1), (2.8, 0, 1)], (0.0, 0.08, 1), fov=40, margin=1.15, height=7.2)
    ov = [tag('IN THIS TOWN', 210)]
    if sg > 0.45: ov.append(st('EVERY DOOR = RANDOM', t, d * 0.45, bg=(200, 30, 40), size=82, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1650)

def loo_roll(hand):
    return [cyl(M(hand, T(0, 0, 0.5), Rz(math.pi / 2), S(0.8, 0.8, 0.8)), WHITE), box(M(hand, T(0, -0.7, 0.85), S(0.7, 1.4, 0.04)), WHITE, 0, 0)]

def norway(t):
    items = fjord() + sea(t, y=-0.2) + ground(hexc('e6ecf4'), size=26, y=0.0)
    items += door(-3.6, -2.0, hexc('8ac0e8'), (0.45, 0.8, 0.72), yaw=0.2, glow=.5)
    items += snow(t, (0, 0, 0), 60, 22)
    return items

def s_norway(t, d, G):
    sg = t / d
    items = norway(t)
    items += character(M(T(0.9, 0, 1.6), Ry(0.05)), ROBE, dict(mouth='flat' if sg < 0.75 else 'shock', eyes='wide', hroll=0.04 * math.sin(t * 30), rarm=(0.9, 0.1), rprop=loo_roll, larm=(0.9, 0.4)), t)
    c = frame_cam([(-3.2, 0, 0), (2.0, 0, 1.6)], (0.0, 0.14, 1), fov=40, margin=1.05, height=6.6)
    ov = [tag('DAD WENT FOR A WEE')]
    if sg > 0.5: ov.append(st('HE\'S IN NORWAY', t, d * 0.5, bg=(30, 90, 200), size=100, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1650)

def s_pool(t, d, G):
    sg = t / d
    items = room(floor=hexc('2f9fd8'), wall=hexc('e8f4f8'), wall2=hexc('cfe6ee'), w=26, d=24, h=20) + ground(hexc('2f9fd8'), y=-.04)
    items += [box(M(T(x, 6, -11.6), S(0.12, 12, 0.1)), hexc('a8d4e4')) for x in range(-12, 13, 2)]
    items += door(-3.4, -4, hexc('2e8b3a'), (0.9, 0.85, 0.7), yaw=0.2)
    if sg < 0.45:
        items += character(M(T(0.7, 0, 1.5), Ry(0.1)), HALE0, dict(mouth='flat', eyes='open', walk=0.8, larm=(1.0, 0.1)), t)
    else:
        y = -2.3 + 0.15 * math.sin(t * 3)
        items += [box(M(T(0, 1.6 + 0.06 * math.sin(t * 4), 0), S(25, 0.12, 22)), hexc('45b4e8'), 0.15, 0)]
        items += character(M(T(0.7, y + 1.2, 1.5), Ry(0.1)), HALE0, dict(mouth='flat', eyes='tired', larm=(1.4, 0.9), rarm=(1.4, 0.9)), t)
        for i in range(6): items.append(box(M(T(-3.5 + i * 1.4, 1.75 + .06 * math.sin(t * 4 + i), 3.2 - (i % 3) * 1.6), Ry(i), S(0.9, 0.04, 1.2)), WHITE, 0, 0))
        items += [ball(M(T(3.2, 2.1 + .1 * math.sin(t * 4), 0), S(1.5)), hexc('f2c230'))]
    c = frame_cam([(-3.0, 0, 0), (3.0, 0, 1.5)], (0.0, 0.16, 1), fov=40, margin=1.1, height=6.8)
    ov = [tag('MATHS, 9AM')]
    if sg > 0.45: ov.append(st("IT'S A SWIMMING POOL", t, d * 0.45, bg=(30, 120, 200), size=82, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650, flash=0.2 if 0.43 < sg < 0.47 else 0)

def parcel_hand(h):
    return [box(M(h, T(-0.5, 0.2, 0.7), S(1.6, 1.2, 1.2)), hexc('b08560')), box(M(h, T(-0.5, 0.2, 0.7), S(0.3, 1.24, 1.24)), hexc('e8d8b0'))]

def s_moon(t, d, G):
    sg = t / d
    items = moon_set() + door(-3.4, -3, hexc('d42a2a'), (0.75, 0.85, 1.0), yaw=0.2)
    items += character(M(T(0.8, 0.6 + 0.6 * abs(math.sin(t * 1.6)), 1.5), Ry(0.05)), POST, dict(mouth='flat', eyes='tired' if sg > .5 else 'wide', larm=(0.5, 0.5), rarm=(0.75, 0.15), rprop=parcel_hand), t)
    for i in range(4): items += gift(M(T(3.4 - (i % 2) * 1.2, 0.8 + i * 0.8 + 0.4 * math.sin(t + i), -1.0 + i * .4), Rz(t * 0.5 + i), Rx(i)), [hexc('d42a2a'), hexc('2e8b3a'), hexc('2f7de0'), hexc('f2c230')][i], s=0.8)
    c = frame_cam([(-3.0, 0, 0), (3.0, 0, 1.5)], (0.0, 0.1, 1), fov=40, margin=1.1, height=7.4)
    ov = [tag('THE POSTMAN')]
    if sg > 0.55: ov.append(st('PARCELS MAY BE LATE', t, d * 0.55, bg=(30, 30, 60), size=82, y=1440))
    return dict(items=items, cam=c, env=moon_env(), ov=ov, cap_y=1650)

def kitchen_door(t, col=hexc('8ac0e8'), who=None, pose=None, mum=True, inside=(0.8, 0.88, 1.0), x=-3.7, z=1.0):
    items = kitchen(t) + door(x, z, col, inside, yaw=0.45)
    if mum: items += character(M(T(4.4, 0, 0.6), Ry(-0.4)), MUM0, dict(mouth='smile', eyes='happy', rarm=(1.0 + 0.2 * math.sin(t * 8), -0.2)), t)
    return items

def s_me(t, d, G):
    sg = t / d
    items = kitchen_door(t)
    items += character(M(T(0.2, 0, 3.6), Ry(0.1)), TILLY, dict(mouth='flat', eyes='open' if sg < .6 else 'tired', larm=(0.4, 1.0) if sg > .55 else None, rarm=(0.4, 1.0) if sg > .55 else None), t)
    c = frame_cam([(-2.8, 0, 2.4), (3.4, 0, 2.4)], (0.0, 0.12, 1), fov=38, margin=1.05, height=5.4)
    ov = [tag('TILLY, 10')]
    if sg > 0.6: ov.append(st('OUR KITCHEN. AGAIN.', t, d * 0.6, bg=(230, 120, 20), size=86, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650)

def s_montage(t, d, G):
    sg = t / d
    k = min(2, int(sg * 3)); lt = sg * 3 - k
    cols = [hexc('d42a2a'), WHITE, hexc('cfd4da')]
    names = ['FRONT DOOR', 'DENTIST', 'EVEN THE FRIDGE']
    items = kitchen_door(t, col=cols[k], inside=[(0.85, 0.9, 1.0), (0.6, 0.95, 0.9), (0.75, 0.9, 1.0)][k])
    coat = dict(TILLY, hat=('beanie', hexc('2f7de0'))) if k == 0 else dict(TILLY)
    items += character(M(T(lerp(-2.4, -0.4, min(1, lt * 2)), 0, 3.4), Ry(0.5 if lt < .5 else 0.1)), coat, dict(walk=0.8 if lt < .5 else 0, mouth='flat', eyes=['open', 'wide', 'tired'][k], hpitch=0.15 if lt > .6 else 0), t)
    c = frame_cam([(-3.0, 0, 2.4), (3.4, 0, 2.4)], (0.0, 0.12, 1), fov=38, margin=1.05, height=5.4)
    ov = [tag(names[k]), (ui.stamp('KITCHEN', bg=(230, 120, 20), size=120, rot=-4), 540, 1440, 1.0, pop(lt, 0.4))]
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650)

def s_mate(t, d, G):
    sg = t / d
    items = snowy_street(t, night=False, with_party=False, z_road=-14)
    def case(h):
        return [box(M(h, T(0, -.9, .1), S(.8, 1.7, 2.2)), hexc('8a5a30')), box(M(h, T(.42, -.7, .3), S(.04, .6, .7)), hexc('f2c230')), box(M(h, T(.42, -1.2, -.4), S(.04, .5, .6)), hexc('d42a5a'))]
    mate = dict(skin=SKIN, shirt=hexc('8a3ab0'), sleeve=hexc('8a3ab0'), pants=hexc('2b2f3a'), hair=(hexc('d9a441'), 'long'), scale=.84, seed=883, head_extra=lambda hd: [box(M(hd, T(s * .3, .78, .66), S(.5, .34, .06)), hexc('ff3a8a')) for s in (-1, 1)])
    items += character(M(T(-1.6, 0, 2.2), Ry(.25)), mate, dict(mouth='grin', larm=(.2, .25), lprop=case, rarm=(2.5, .4)), t)
    items += character(M(T(1.6, 0, 2.2), Ry(-.2)), TILLY, dict(mouth='flat', eyes='open' if sg < .6 else 'tired', hyaw=-.3 if sg < .6 else 0), t)
    c = frame_cam([(-2.2, 0, 2.2), (2.2, 0, 2.2)], (0.0, 0.1, 1), fov=38, margin=1.12, height=5.4)
    ov = [tag('PARIS  +  MARS  +  TUESDAY' if sg < .62 else 'ME: 1 KITCHEN', size=50)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1560)

def s_steps(t, d, G):
    sg = t / d
    items = kitchen(t) + door(-1.6, 0.6, hexc('8ac0e8'), (1.0, 0.85, 0.5), yaw=0.15, glow=.5 + .5 * ease(sg))
    items += character(M(T(1.9, 0, 3.2), Ry(-.75)), dict(TILLY, hat=('santa', hexc('d42a2a'))), dict(mouth='flat' if sg < .5 else 'open', eyes='wide', hpitch=-.05), t)
    k = max(0, (sg - .45) / .55)
    if k > 0:
        for i, (dx, dk) in enumerate(((0, 0), (-.9, .25), (.95, .35))):
            q = max(0, k - dk); 
            if q <= 0: continue
            h = 1.6 + 2.6 * q; y0 = .12 * abs(math.sin(t * 8 + i)); blk = (.22, .13, .08)
            items += [box(M(T(-1.6 + dx, y0 + h * .4, .62), Ry(.15), S(h * .3, h * .8, .06)), blk, 0, 0), box(M(T(-1.6 + dx, y0 + h * .93, .62), Ry(.15), S(h * .2, h * .22, .06)), blk, 0, 0)]
    c = frame_cam([(-2.9, 0, 1.5), (2.6, 0, 2.6)], (0.0, 0.1, 1), fov=lerp(38, 33, sg), margin=1.1, height=6.4)
    return dict(items=items, cam=c, env=env(kenv(), sun_col=(.45, .45, .5), amb_sky=(.42, .42, .5)), ov=[tag('...' if sg < .5 else 'FOOTSTEPS')], cap_y=1600)

def s_empty(t, d, G):
    sg = t / d
    items = kitchen(t) + door(-3.7, 1.0, hexc('8ac0e8'), (0.06, 0.08, 0.2), yaw=0.45)
    items += character(M(T(0.8, 0, 3.4), Ry(0.1)), dict(TILLY, hat=('santa', hexc('d42a2a'))), dict(mouth='sad', eyes='look', hyaw=-0.4 + 0.5 * math.sin(t * 1.5)), t)
    c = frame_cam([(-3.0, 0, 2.4), (3.4, 0, 2.4)], (0.0, 0.12, 1), fov=38, margin=1.05, height=5.6)
    ov = [tag('CHRISTMAS EVE')]
    if sg > 0.5: ov.append(st('NOBODY CAN GET HOME', t, d * 0.5, bg=(200, 30, 40), size=82, y=1440))
    return dict(items=items, cam=c, env=env(kenv(), sun_col=(.4, .42, .5), amb_sky=(.4, .4, .48)), ov=ov, cap_y=1650)

def handbag(h):
    return [box(M(h, T(0, -0.3, 0.2), S(0.5, 0.9, 1.2)), hexc('8a3ab0'))]

def pyramid(x, z, s):
    n = 9
    return [box(M(T(x, (i + .5) * s * .11, z), S(s * (1 - i / n), s * .11, s * (1 - i / n))), hexc('d9b060') if i % 2 else hexc('cfa450'), 0, 0) for i in range(n)]

def s_egypt(t, d, G):
    sg = t / d
    if sg < 0.42:
        items = ground(hexc('e8c880')) + pyramid(7, -30, 22) + pyramid(-12, -40, 26) + door(-3.4, -2, hexc('e85d8a'), (0.95, 0.9, 0.75), yaw=0.2)
        items += character(M(T(0.8, 0, 1.5), Ry(0.05)), NAN0, dict(mouth='grin', eyes='happy', rarm=(0.3, 0.2), rprop=handbag, larm=(2.6 + .2 * math.sin(t * 9), 0.3)), t)
        c = frame_cam([(-3.0, 0, 0), (2.4, 0, 1.5)], (0.0, 0.1, 1), fov=40, margin=1.1, height=6.8)
        ov = [tag('NAN'), st('EGYPT', t, d * .12, bg=(220, 150, 30), size=130, y=1440)]
        e = env(DAY, shadow_center=(0, 2, 0), shadow_size=24)
    else:
        lt = t - d * .42
        items = room(floor=hexc('5a6670'), wall=hexc('4a90c8'), wall2=hexc('3f7fb4'), w=22, d=20, h=20) + ground(hexc('5a6670'), y=-.04)
        for s in (-1, 1):
            items.append(cyl(M(T(4.2 * s, 5, -0.5), Ry(t * 6), S(2.6, 10, 2.6)), hexc('d42a2a')))
            for i in range(10):
                a = t * 6 + i * .628
                items.append(box(M(T(4.2 * s, 5, -0.5), Ry(a), T(1.5, 0, 0), S(.6, 10, .25)), [hexc('2f7de0'), hexc('d42a2a')][i % 2]))
        items += character(M(T(0, 0, 1.5), Ry(0.35 * math.sin(t * 9))), SANTA, dict(mouth='shock', eyes='wide', larm=(2.0, .7), rarm=(2.0, .7)), t)
        items += bubbles(t, 60)
        c = frame_cam([(-3.2, 0, 1), (3.2, 0, 1)], (0.0, 0.08, 1), fov=40, margin=1.15, height=7.0)
        ov = [tag('SANTA TRIED A CAT FLAP'), st('CAR WASH', t, d * .72, bg=(30, 120, 200), size=120, y=1440)]
        e = kenv()
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1650)

def bubbles(t, n, cx=0, cz=1.5, w=4.5):
    r = random.Random(9); out = []
    for i in range(n):
        y = (r.uniform(0, 9) + t * r.uniform(.4, 1.2)) % 9
        z = cz + r.uniform(-2.5, 1.2); x = cx + r.uniform(-w, w)
        if abs(x - cx) < 1.1 and 3.6 < y < 6.8 and z > cz: z = cz - 2
        out.append(ball(M(T(x, y, z), S(r.uniform(.25, .7))), (0.92, 0.97, 1.0), 0.35))
    return out

def phone(hand):
    return [box(M(hand, T(0, 0.15, 0.35), S(0.5, 0.95, 0.12)), (0.1, 0.1, 0.12), 0, 0.03)]

def s_call(t, d, G):
    sg = t / d
    if sg < 0.3:
        items = kitchen(t)
        items += character(M(T(0, 0, 3.4), Ry(0.2)), dict(TILLY, hat=('santa', hexc('d42a2a'))), dict(mouth='open', eyes='wide', rarm=(2.55, -0.12), rprop=phone), t)
        c = frame_cam([(-1.0, 0, 3.4), (1.0, 0, 3.4)], (0.0, 0.1, 1), fov=38, margin=1.25, height=4.8)
        return dict(items=items, cam=c, env=kenv(), ov=[tag('DAD CALLING...')], cap_y=1500)
    items = norway(t) + snow(t, (0, 0, 1), 40, 10, seed=8)
    items += character(M(T(0.6, 0, 2.2), Ry(0.0)), dict(ROBE, head_extra=lambda hd: [box(M(hd, T(0, 1.5, 0), S(1.3, .25, 1.3)), WHITE)]), dict(mouth='sad', eyes='tired', rarm=(2.55, -0.12), rprop=phone, larm=(0.5, 0.2), hroll=.03 * math.sin(t * 30)), t)
    c = frame_cam([(-1.6, 0, 2), (2.0, 0, 2.0)], (0.0, 0.1, 1), fov=38, margin=1.2, height=5.8)
    ov = [tag('STILL IN NORWAY')]
    if sg > .65: ov.append(tag('"I JUST WANT TO COME HOME"', 1440, dark=True, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_shout(t, d, G):
    sg = t / d
    sh = sg > 0.55
    items = kitchen(t) + door(-2.9, 1.2, hexc('8ac0e8'), (1.0, 0.85, 0.5) if sh else (0.06, 0.08, 0.2), yaw=0.5, open_=ease(min(1, sg / .4)), glow=1.0 if sh else .4)
    items += character(M(T(0.9, 0, 3.4), Ry(-0.45 if sh else -0.2)), dict(TILLY, hat=('santa', hexc('d42a2a'))), dict(mouth='open' if sh else 'flat', talk=1.0 if sh else 0, eyes='wide', larm=(2.0, 0.6) if sh else (1.3, .3), rarm=(2.0, 0.6) if sh else (.3, 0), hpitch=-.12 if sh else 0), t)
    c = frame_cam([(-3.0, 0, 2.4), (2.4, 0, 2.6)], (0.0, 0.1, 1), fov=38, margin=1.1, height=5.6)
    ov = [tag('THE KITCHEN DOOR')]
    if sh: ov.append(st("DINNER'S READY!", t, d * .55, bg=(200, 30, 40), size=110, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, shake=.25 if .55 < sg < .72 else 0, cap_y=1650)

def foam(hd):
    return [ball(M(hd, T(x, y, z), S(s)), WHITE, .25) for x, y, z, s in ((-.6, 1.5, .3, .8), (.5, 1.6, .3, .9), (0, 1.9, .2, .9), (-.8, .4, .2, .6), (.8, .5, .2, .6))]

def s_all(t, d, G):
    sg = t / d
    items = kitchen(t) + door(-4.6, -0.6, hexc('8ac0e8'), (1.0, 0.85, 0.5), yaw=0.5, glow=1.0)
    seq = [(-2.7, 2.6, ROBE, .06), (0.1, 3.0, NAN0, .16), (2.8, 2.6, POST, .26), (-1.3, 0.2, HALE0, .38), (1.5, 0.2, GRANDAD, .42), (4.0, 0.4, folk(3), .46), (-3.0, -1.8, folk(5), .5), (0.2, -2.2, folk(6), .5), (3.0, -2.0, folk(7), .54), (5.2, -1.6, folk(8), .56)]
    if sg < .66:
        for i, (x, z, s, t0) in enumerate(seq):
            if sg > t0:
                k = eout(min(1, (sg - t0) / .12))
                items += character(M(T(lerp(-4.4, x, k), 0, lerp(0.4, z, k)), Ry(.6 * (1 - k))), dict(s, glasses=None), dict(walk=1 - k, mouth='grin', eyes='happy', larm=(2.6, .3) if k == 1 and i % 2 else None), t)
        c = frame_cam([(-4.0, 0, 1.5), (4.0, 0, 1.5)], (0.0, 0.16, 1), fov=40, margin=1.02, height=7.0)
        ov = [tag('THEY ALL WALK IN')] + ([st('400 PEOPLE, 1 KITCHEN', t, d * .45, bg=(46, 139, 58), size=78, y=1440)] if sg > .45 else [])
    else:
        items += character(M(T(0, 0, 2.8), Ry(.1)), dict(SANTA, head_extra=foam), dict(mouth='flat', eyes='tired', larm=(.4, .5), rarm=(.4, .5)), t)
        items += bubbles(t, 25, cz=2.8, w=3.5)
        for x, z, s in ((-3.0, 0.4, NAN0), (3.2, .4, POST)): items += character(M(T(x, 0, z), Ry(-.2 * x / 3)), s, dict(mouth='grin', eyes='happy', hyaw=-.3 * x / 3), t)
        c = frame_cam([(-2.6, 0, 2.4), (2.6, 0, 2.4)], (0.0, 0.1, 1), fov=38, margin=1.12, height=6.8)
        ov = [tag('SANTA'), st('VERY CLEAN', t, d * .72, bg=(30, 120, 200), size=110, y=1440)]
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650)

def s_nan(t, d, G):
    sg = t / d
    items = kitchen(t) + door(-4.6, -1.2, hexc('8ac0e8'), (1.0, 0.85, 0.5), yaw=0.5, glow=.9)
    if sg < .62:
        items += character(M(T(-1.3, 0, 3.2), Ry(0.4)), NAN0, dict(mouth='smile', talk=.8, eyes='happy', larm=(.7, .3)), t)
        items += character(M(T(1.5, 0, 3.4), Ry(-0.35)), TILLY, dict(mouth='open', eyes='wide', hpitch=-.1), t)
        ov = [tag('NAN KNOWS WHY'), st("SOMEONE'S WAITING", t, d * .4, bg=(230, 90, 140), size=86, y=1440)]
    else:
        items += character(M(T(0.75, 0, 2.8), Ry(-0.35)), MUM0, dict(mouth='smile', eyes='happy', larm=(.75, .1), rarm=(1.2, .3)), t)
        items += character(M(T(-0.9, 0, 3.3), Ry(0.5)), TILLY, dict(mouth='smile', eyes='happy', rarm=(1.3, .5), larm=(.6, 0)), t)
        ov = [tag('MUM'), st('ALWAYS THERE', t, d * .66, bg=(230, 90, 140), size=110, y=1440)]
    c = frame_cam([(-1.9, 0, 3.2), (1.9, 0, 3.2)], (0.0, 0.1, 1), fov=38, margin=1.15, height=5.6)
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650)

def s_end(t, d, G):
    sg = t / d
    if sg < .55:
        items = snowy_street(t, night=True, with_party=False, z_road=-14) + snow(t, (0, 0, 0), 25, 20)
        items += door(-2.6, 0.2, hexc('d42a2a'), (1.0, .8, .45), yaw=.25, glow=1.0) + door(3.2, -1.2, hexc('2e8b3a'), (1.0, .8, .45), yaw=-.2, glow=1.0)
        items += character(M(T(-1.6, 0, 2.3), Ry(.2)), GRANDAD | dict(glasses=None), dict(mouth='smile', eyes='happy', rarm=(2.6 + .3 * math.sin(t * 8), .3)), t)
        items += character(M(T(2.0, 0, 1.4), Ry(-.2)), POST, dict(mouth='grin', eyes='happy', larm=(2.6 + .3 * math.sin(t * 8 + 1), .3)), t)
        c = frame_cam([(-3.6, 0, 1.5), (3.4, 0, 1.5)], (0.0, 0.1, 1), fov=40, margin=1.08, height=7.0)
        return dict(items=items, cam=c, env=nightenv(), ov=[tag("SOMEONE'S ALWAYS WAITING", size=50)], cap_y=1600)
    items = norway(t)
    items += character(M(T(0.9, 0, 1.9), Ry(0.05)), ROBE, dict(mouth='flat', eyes='tired', rarm=(0.9, 0.1), rprop=loo_roll), t)
    items += dog(M(T(3.0, 0, 1.6), Ry(-.4)), t)
    c = frame_cam([(-3.0, 0, 0), (2.6, 0, 1.6)], (0.0, 0.14, 1), fov=40, margin=1.05, height=6.4)
    ov = [tag('EXCEPT THE LOO'), st('NORWAY. AGAIN.', t, d * .7, bg=(30, 90, 200), size=86, y=1440)]
    if sg > .8: ov.append(tag('WHERE WOULD YOUR DOOR GO?', 1780, dark=True, size=48))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1630)

W = 'whoosh'
SHOTS = [
    dict(say="[drama] In this town, [flat] no door ever goes to the same place twice.", fn=s_hook, music=0.9, sfx=lambda d, v: [(0.05, 'boom', .5)] + [(d * i / 6, 'door', .5) for i in range(1, 6)]),
    dict(say="[n] Dad went for a wee. [flat] He's in Norway.", fn=s_norway, music=1.0, sfx=lambda d, v: [(0.05, 'door', .6), (d * .5, 'pop', .6)]),
    dict(say="[n] Mr Hale opened his classroom. [flat] It was a swimming pool.", fn=s_pool, music=1.0, sfx=lambda d, v: [(0.05, 'door', .6), (d * .45, W, .7), (d * .47, 'thud', .5)]),
    dict(say="[n] The postman's on the moon. [flat] Parcels might be late.", fn=s_moon, music=.9, sfx=lambda d, v: [(0.05, 'door', .6), (d * .55, 'power_down', .3)]),
    dict(say="[n] Me? I'm Tilly. Every door I open [flat] goes to our kitchen.", fn=s_me, music=.6, sfx=lambda d, v: [(0.05, 'door', .6), (d * .6, 'sad_trombone', .3)]),
    dict(say="[n] Front door? Kitchen. Dentist? Kitchen. [flat] Fridge? Kitchen.", fn=s_montage, music=.9, sfx=lambda d, v: [(d * (i / 3 + .13), 'pop', .6) for i in range(3)] + [(d * i / 3 + .04, 'door', .6) for i in range(3)]),
    dict(say="[n] My best mate's been to Paris, Mars, and Tuesday. [flat] I've been to the kitchen.", fn=s_mate, music=.9, sfx=lambda d, v: [(0.05, W, .4), (d * .62, 'scratch', .4)]),
    dict(say="[drama] But on Christmas Eve, [n] nobody can find their way home.", fn=s_empty, music=.4, sfx=lambda d, v: [(0.05, 'boom', .5), (d * .5, 'buzz', .4)]),
    dict(say="[n] Nan's in Egypt. [up] Santa tried a cat flap. [flat] He's in a car wash.", fn=s_egypt, music=.9, sfx=lambda d, v: [(0.05, 'door', .6), (d * .42, W, .6), (d * .72, 'pop', .6)]),
    dict(say="[n] Then Dad rings me. [sad] Every door I try is the wrong one. I just want to come home.", fn=s_call, music=.35, sfx=lambda d, v: [(0.02, 'notif', .6), (d * .3, W, .3)]),
    dict(say="[n] So I open our kitchen door. I wait. And I shout, [hype] dinner's ready!", fn=s_shout, music=.5, sfx=lambda d, v: [(0.1, 'door', .6), (d * .3, 'riser', .4), (d * .56, 'boom', .6)]),
    dict(say="[flat] Nothing. [drama] Then, footsteps.", fn=s_steps, music=.0, pad=.5, sfx=lambda d, v: [(d * (.5 + .1 * i), 'thud', .4 + .12 * i) for i in range(5)]),
    dict(say="[up] And they all walk in. [n] Dad. Nan. Four hundred people. [flat] And Santa, covered in bubbles.", fn=s_all, music=1.1, sfx=lambda d, v: [(0.05, 'cheer', .7), (d * .66, 'pop', .6), (d * .8, 'ding', .4)]),
    dict(say="[n] Nan says a door only takes you home, if somebody's waiting behind it. [sad] And Mum was always in that kitchen.", fn=s_nan, music=.5, sfx=lambda d, v: [(d * .62, 'ding', .5)]),
    dict(say="[n] So now there's always someone waiting. [flat] Except at the loo. Dad's back in Norway. [n] He's bringing fish.", fn=s_end, music=.8, pad=1.0, sfx=lambda d, v: [(0.05, 'ding', .4), (d * .55, 'door', .7), (d * .7, 'scratch', .5)]),
]
