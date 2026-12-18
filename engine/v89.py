"""Short 89 — 'In this town, if you fall over, you respawn. In the town square.' Dad slips in the shower (town square, in a towel); the football team dives once, all eleven of them; Nan does it on purpose, it's quicker than the bus. Stan has never fallen over, so nobody knows where he'd respawn; his mum just says keep your hat on. Christmas Eve the whole town freezes: slip, respawn, slip again, 300 people in one pile. Santa lands on the roof, slips, gone, and he doesn't land in the square. Stan walks on ice like it's carpet, so he delivers every present. Last house is his own; a sprout on the doorstep. He respawns in the snow, next to Santa: 'you respawn where you were born.' His hat falls off: pointy ears. Home for Christmas dinner; Mum was going to tell him, when he got taller. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog, lounge, lounge_env
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from lib4 import SANTA, turkey
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv, sack

OUTFILE = 'Short 89 - Fall Over And You Respawn.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 108; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 890; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Three hundred': '300'}
HIGHLIGHT = ['over,', 'respawn.', 'respawn', 'square.', 'towel.', 'eleven', 'bus.', 'stan.', 'over.', 'hat', 'on.', 'ice.', 'again.', 'pile.', 'santa', 'gone.', 'me.', 'sprout.', 'born.', 'ears.', 'taller.']

BLUE = (0.25, 0.75, 1.0)
EARS = lambda hd: [box(M(hd, T(s * .74, .72, 0), Rz(-s * .5), S(.32, .55, .24)), SKIN, 0, .03) for s in (-1, 1)] + [box(M(hd, T(s * .95, 1.08, 0), Rz(-s * .55), S(.17, .42, .16)), SKIN, 0, .02) for s in (-1, 1)]
STAN = dict(skin=SKIN, shirt=hexc('3aa65a'), sleeve=hexc('3aa65a'), pants=hexc('3a3f5a'), stripe=WHITE, hair=(hexc('b5562a'), 'flat'), hat=('beanie', hexc('f2c230'), WHITE), scale=.8, seed=891)
STAN_EARS = dict(STAN, hat=None, head_extra=EARS)
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'])
TOWEL = dict(DAD, glasses=None, shirt=SKIN, sleeve=SKIN, pants=WHITE, shoes=SKIN)
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
MUM0 = dict(MUM, sleeve=MUM['shirt'])
FALL = Rx(-math.pi / 2)

def pad(x=0, z=0, t=0, r=8.0, k=1.0):
    g = .55 + .25 * math.sin(t * 5)
    out = [cyl(M(T(x, .12, z), S(r, .25, r)), hexc('5a6470')), cyl(M(T(x, .27, z), S(r * .9, .06, r * .9)), BLUE, g * k), cyl(M(T(x, .31, z), S(r * .68, .06, r * .68)), hexc('39424e'))]
    return out

def beam(x, z, k, w=2.6):
    """respawn light: rings rising, k 0..1"""
    out = []
    if not 0 <= k < 1: return out
    for i in range(5):
        y = (k * 9 + i * 1.5) % 7.5
        for j in range(10):
            a = j * .628 + k * 4 + i
            out.append(box(M(T(x + w * .62 * math.cos(a), y, z + w * .62 * math.sin(a)), Ry(-a), S(.14, .7, .14)), BLUE, 1.0, 0))
    return out

def square(t, night=False, n=20, r=8.0, z=0):
    items = snowy_street(t, night=night, with_party=False, z_road=-15) + pad(0, z, t, r)
    items += tree_pine(-8, -6, 1.1, lights=True, t=t, snow=True)
    items += [box(M(T(6.5, 5, -7), S(2.6, 10, 2.6)), hexc('a0785a'), 0, .05), cyl(M(T(6.5, 8.3, -5.65), Rx(math.pi / 2), S(2.0, .1, 2.0)), WHITE, .4), box(M(T(6.5, 10.9, -7), Ry(.785), S(2.6, 1.8, 2.6)), hexc('4a3a5a'))]
    if n: items += snow(t, (0, 0, 0), n, 25)
    return items

def slip(x, z, yaw, style, k, t, **pose):
    """k 0..1: feet fly forward, lands on back"""
    a = -1.5 * ease(min(1, k * 1.2)); y = .55 * ease(min(1, k * 1.2)) + 1.6 * math.sin(math.pi * min(1, k * 1.2))
    return character(M(T(x, y, z), Ry(yaw), Rx(a)), style, dict(dict(mouth='shock', eyes='wide', larm=(2.2, .8), rarm=(2.2, .8), lleg=-.6, rleg=-.2), **pose), t)

def s_hook(t, d, G):
    sg = t / d
    if sg < .42:
        k = max(0, (sg / .42 - .3) / .6)
        items = snowy_street(t, night=False, with_party=False, z_road=-14)
        items += [box(M(T(.5, .06, 2.0), Rz(.1), S(1.6, .12, .8)), hexc('f2d230'), 0, .05), box(M(T(.1, .1, 2.3), Ry(.8), S(1.2, .12, .5)), hexc('f2d230'), 0, .05)]
        if k < 1: items += slip(lerp(-.8, .4, min(1, k + .3)), 1.4, .9, folk(3), k, t) if k > 0 else character(M(T(-.9, 0, 1.4), Ry(.9)), folk(3), dict(walk=1, mouth='smile'), t)
        items += character(M(T(3.0, 0, -.8), Ry(-.4)), folk(5), dict(mouth='open' if k > 0 else 'smile', eyes='wide' if k > 0 else 'open'), t)
        items += beam(.3, 1.2, k - .55 if k > .55 else -1)
        c = frame_cam([(-2.4, 0, 1), (2.6, 0, 1)], (0.0, 0.1, 1), fov=40, margin=1.15, height=6.6)
        return dict(items=items, cam=c, env=day_env(), ov=[tag('IN THIS TOWN')], cap_y=1500, shake=.3 if .6 < k < .85 else 0)
    k = (sg - .42) / .58
    items = square(t) + beam(0, 0, k * 1.6)
    if k > .12: items += character(M(T(0, .3, 0)), folk(3), dict(mouth='flat', eyes='wide' if k < .5 else 'tired', larm=(.4, .9) if k > .4 else None, rarm=(.4, .9) if k > .4 else None), t)
    for x, i in ((-3.8, 1), (3.9, 8)): items += character(M(T(x, 0, 1.0), Ry(-.2 * x / 3)), folk(i), dict(mouth='smile', hyaw=-.4 * x / 4), t)
    c = frame_cam([(-3.6, 0, 0), (3.6, 0, 0)], (0.0, 0.14, 1), fov=40, margin=1.08, height=7.2)
    ov = [tag('FALL OVER =')] + ([st('RESPAWN', t, d * .5, bg=(30, 140, 230), size=140, y=1440)] if sg > .5 else [])
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1650, flash=.3 * max(0, 1 - k * 6), flash_col=(.6, .9, 1))

def s_dad(t, d, G):
    sg = t / d
    if sg < .4:
        items = room(floor=hexc('9ab8c8'), wall=hexc('cfe6ee'), wall2=hexc('bcd8e2'), w=20, d=18, h=20) + ground(hexc('9ab8c8'), y=-.04)
        items += [box(M(T(x, 7, -8.6), S(.1, 14, .1)), hexc('a8cbd8')) for x in range(-9, 10, 2)]
        items += [cyl(M(T(0, 9.2, -2), S(1.6, .3, 1.6)), hexc('c0c8d0')), box(M(T(0, 9.6, -5), S(.25, .25, 6)), hexc('c0c8d0')), box(M(T(0, .15, -.5), S(6, .3, 5)), WHITE)]
        for i in range(26): items.append(box(M(T(math.sin(i * 7) * .9, (9 - (t * 12 + i * 1.7) % 9), -2 + math.cos(i * 5) * .7), S(.07, .6, .07)), (.6, .85, 1), .5, 0))
        k = max(0, (sg / .4 - .5) / .5)
        items += slip(0, .6, .2, TOWEL, k, t) if k > 0 else character(M(T(0, .3, -.6), Ry(.1)), TOWEL, dict(mouth='open', eyes='happy', larm=(2.6, .2), rarm=(2.6, .2), roll=.1 * math.sin(t * 8)), t)
        c = frame_cam([(-1.8, 0, 0), (1.8, 0, 0)], (0.0, 0.12, 1), fov=40, margin=1.2, height=7.2)
        return dict(items=items, cam=c, env=env(INDOOR, sun_col=(.7, .7, .7), shadow_center=(0, 2, 0)), ov=[tag('DAD, IN THE SHOWER')], cap_y=1560)
    k = (sg - .4) / .6
    items = square(t) + beam(0, 0, k * 2)
    items += character(M(T(0, .3, 0)), TOWEL, dict(mouth='flat', eyes='wide', larm=(.5, -.5), rarm=(.5, -.5), hroll=.04 * math.sin(t * 32)), t)
    items += character(M(T(-3.6, 0, .4), Ry(.4)), NAN0, dict(mouth='grin', eyes='happy', rarm=(2.6 + .3 * math.sin(t * 9), .3)), t) + dog(M(T(3.2, 0, .8), Ry(-.5)), t)
    c = frame_cam([(-3.2, 0, 0), (3.2, 0, 0)], (0.0, 0.14, 1), fov=40, margin=1.08, height=6.8)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('TOWN SQUARE'), st('IN A TOWEL', t, d * .6, bg=(200, 30, 40), size=115, y=1440)], cap_y=1650, flash=.3 * max(0, 1 - k * 6), flash_col=(.6, .9, 1))

KIT = lambda i: dict(folk(i), shirt=hexc('d42a2a'), sleeve=WHITE, pants=WHITE, stripe=None, number=i + 1)
def s_foot(t, d, G):
    sg = t / d
    if sg < .4:
        items = ground(hexc('3f9a4a')) + [box(M(T(0, .02, z), S(40, .03, .2)), WHITE, 0, 0) for z in (-9, 3.5)]
        items += [cyl(M(T(x, 3.2, -9), S(.3, 6.4, .3)), WHITE) for x in (-5, 5)] + [box(M(T(0, 6.4, -9), S(10.3, .3, .3)), WHITE)]
        k = max(0, (sg / .4 - .35) / .5)
        for i, (x, z) in enumerate(((0, 2), (-3.2, -1.6), (3.2, -1.6), (0, -4))):
            items += slip(x, z, .5 - i * .3, KIT(i), k, t) if k > 0 else character(M(T(x, 0, z), Ry(.5 - i * .3)), KIT(i), dict(walk=1, mouth='open'), t)
        items += [ball(M(T(1.8, .6, 3), S(1.2)), WHITE)]
        c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0.0, 0.2, 1), fov=40, margin=1.08, height=6.5)
        return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 2, 0)), ov=[tag('OUR FOOTBALL TEAM')] + ([st('ONE DIVE', t, d * .2, bg=(200, 30, 40), size=110, y=1440)] if sg > .2 else []), cap_y=1650)
    k = (sg - .4) / .6
    items = square(t, r=11)
    for i in range(11):
        row = 0 if i < 4 else 1 if i < 8 else 2
        x = [-3, -1, 1, 3, -3, -1, 1, 3, -2, 0, 2][i] * 1.15
        if k > i * .04: items += character(M(T(x, .3 + row * .25, 1.6 - row * 2.2), Ry(-.05 * x)), KIT(i), dict(mouth=['flat', 'sad', 'shock'][i % 3], eyes='open', larm=(.3, .7) if i % 3 == 0 else None, rarm=(.3, .7) if i % 3 == 0 else None), t)
    c = frame_cam([(-3.8, 0, 1), (3.8, 0, 1)], (0.0, 0.2, 1), fov=40, margin=1.08, height=7.6)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('TOWN SQUARE'), st('ALL 11 OF THEM', t, d * .6, bg=(30, 140, 230), size=100, y=1440)], cap_y=1650, flash=.3 * max(0, 1 - k * 6), flash_col=(.6, .9, 1))

def s_nan(t, d, G):
    sg = t / d
    bag = lambda h: [box(M(h, T(0, -.3, .2), S(.5, .9, 1.2)), hexc('8a3ab0'))]
    if sg < .5:
        items = snowy_street(t, night=False, with_party=False, z_road=-14)
        items += [cyl(M(T(-3.0, 3.5, -1), S(.2, 7, .2)), hexc('888888')), box(M(T(-3.0, 6.6, -1), S(1.9, 1.4, .15)), hexc('d42a2a')), box(M(T(-3.0, 6.6, -.9), S(1.3, .3, .05)), WHITE)]
        k = max(0, (sg / .5 - .55) / .45)
        items += slip(.6, 1.4, .1, NAN0, k, t, mouth='smile', eyes='happy', rprop=bag) if k > 0 else character(M(T(.6, 0, 1.4), Ry(.05)), NAN0, dict(mouth='smile', eyes='open', rarm=(.2, .1), rprop=bag, larm=(1.5, .2)), t)
        c = frame_cam([(-3.0, 0, .5), (2.2, 0, 1)], (0.0, 0.1, 1), fov=40, margin=1.15, height=6.6)
        return dict(items=items, cam=c, env=day_env(), ov=[tag('NAN, ON PURPOSE')], cap_y=1560)
    k = (sg - .5) / .5
    items = square(t) + beam(0, 0, k * 1.5)
    items += character(M(T(0, .3, 0), Ry(.1)), NAN0, dict(mouth='grin', eyes='happy', rarm=(.2, .1), rprop=bag, larm=(2.6, .4)), t)
    c = frame_cam([(-2.6, 0, 0), (2.6, 0, 0)], (0.0, 0.14, 1), fov=40, margin=1.1, height=6.4)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('TOWN SQUARE, 1 SECOND LATER', size=50), st('BETTER THAN THE BUS', t, d * .6, bg=(46, 139, 58), size=82, y=1440)], cap_y=1650, flash=.3 * max(0, 1 - k * 6), flash_col=(.6, .9, 1))

def s_me(t, d, G):
    sg = t / d
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + snow(t, (0, 0, 0), 20, 25)
    items += character(M(T(0, 0, 2.6), Ry(.1)), STAN, dict(mouth='smile' if sg < .55 else 'flat', eyes='open', larm=(.3, .6) if sg > .6 else None, rarm=(.3, .6) if sg > .6 else None), t)
    c = frame_cam([(-1.4, 0, 2.6), (1.4, 0, 2.6)], (0.0, 0.08, 1), fov=38, margin=1.25, height=4.8)
    ov = [tag('STAN, 11'), st('FALLS: 0', t, d * .4, bg=(46, 139, 58), size=120, y=1440) if sg > .4 else tag('...', 1440)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1650)

def s_hat(t, d, G):
    sg = t / d
    items = snowy_street(t, night=False, with_party=False, z_road=-14)
    if sg < .5:
        items += character(M(T(0, 0, 2.6), Ry(.1)), STAN, dict(mouth='flat', eyes='look', rarm=(2.5, .3)), t)
        for i, (x, y) in enumerate(((-1.9, 5.4), (1.9, 5.8), (0, 6.8))): pass
        ov = [tag('RESPAWN POINT:'), st('UNKNOWN', t, d * .15, bg=(30, 30, 40), size=120, y=1440)]
    else:
        items += character(M(T(-.9, 0, 2.6), Ry(.3)), STAN, dict(mouth='flat', eyes='tired'), t)
        items += character(M(T(1.3, 0, 2.0), Ry(-.5)), MUM0, dict(mouth='grin', eyes='wide', larm=(1.75 + .08 * math.sin(t * 14), .15), sweat=True), t)
        ov = [tag('MUM'), st('"KEEP YOUR HAT ON"', t, d * .6, bg=(230, 120, 20), size=84, y=1440)]
    c = frame_cam([(-1.8, 0, 2.6), (1.8, 0, 2.4)], (0.0, 0.08, 1), fov=38, margin=1.15, height=5.4)
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1650)

ICE = hexc('a8dcf2')
def icy(t, n=15):
    return snowy_street(t, night=True, with_party=False, z_road=-15) + ground(ICE, y=.03) + snow(t, (0, 0, 0), n, 22)

def s_ice(t, d, G):
    sg = t / d
    items = icy(t)
    for i, (x, z, s, t0) in enumerate(((-2.6, 2.2, DAD0, .35), (.2, .4, dict(HALE, glasses=None), .48), (2.8, 2.0, folk(6), .6), (-1.2, -3.0, folk(2), .7), (3.4, -3.0, folk(7), .5))):
        k = (sg - t0) / .22
        if k < 0: items += character(M(T(x, 0, z), Ry(.2 * math.sin(i)), Rz(.12 * math.sin(t * 9 + i))), s, dict(mouth='shock', eyes='wide', larm=(1.2 + .6 * math.sin(t * 13 + i), .9), rarm=(1.2 - .6 * math.sin(t * 13 + i), .9)), t)
        elif k < 1.3: items += slip(x, z, .2 * math.sin(i), s, min(1, k), t)
        else: items += beam(x, z, (k - 1.3) * 2.2)
    c = frame_cam([(-3.4, 0, 1), (3.4, 0, 1)], (0.0, 0.16, 1), fov=40, margin=1.08, height=7.0)
    ov = [tag('CHRISTMAS EVE')] + ([st('THE WHOLE TOWN FREEZES', t, d * .4, bg=(30, 120, 200), size=72, y=1440)] if sg > .4 else [])
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1650)

def pile(t, n, seed=5):
    r = random.Random(seed); out = []; lay = [(9, 0.7, 3.4), (7, 1.9, 2.6), (5, 3.1, 1.8), (3, 4.3, 1.0), (1, 5.4, 0)]
    i = 0
    for cnt, y, rad in lay:
        for j in range(cnt):
            if i >= n: return out
            a = j * 2 * math.pi / cnt + y
            s = {0: DAD0, 4: dict(HALE, glasses=None), 9: GRANDAD | dict(glasses=None), 24: NAN0}.get(i, folk(i + 20))
            x, z = rad * math.sin(a), rad * .8 * math.cos(a)
            if i == 24: out += character(M(T(0, 5.2, 0), Ry(.1)), s, dict(mouth='grin', eyes='happy', lleg=-1.4, rleg=-1.4, jump=-1.0, larm=(2.5 + .3 * math.sin(t * 8), .4)), t)
            else: out += character(M(T(x * .7, y + .25 * math.sin(t * 5 + i) * .3, z * .8), Ry(a), Rx(1.35), Rz(r.uniform(-.4, .4)), T(0, -2.6, 0)), s, dict(mouth=r.choice(['shock', 'flat', 'sad']), eyes='wide', hpitch=-1.0, larm=(2 + .5 * math.sin(t * 7 + i), .5), rarm=(2 - .5 * math.sin(t * 7 + i), .5)), t)
            i += 1
    return out

def s_pile(t, d, G):
    sg = t / d
    items = square(t, night=True, r=11) + ground(ICE, y=.03) + pile(t, 25 if sg > .4 else int(4 + sg / .4 * 20))
    items += beam(0, 0, (t * 1.2) % 1, w=7)
    c = frame_cam([(-3.8, 0, 0), (3.8, 0, 0)], (0.0, 0.16, 1), fov=40, margin=1.12, height=10.5)
    ov = [tag('SLIP. RESPAWN. SLIP.', 250)] + ([st('300 PEOPLE, 1 PILE', t, d * .6, bg=(200, 30, 40), size=90, y=1440)] if sg > .6 else [])
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1650)

def roof(t):
    items = icy(t, 25) + [box(M(T(0, 2.2, -1), S(13, 4.4, 8)), hexc('b0705a'), 0, .05), box(M(T(0, 4.6, -1), S(14, .5, 9)), WHITE, 0, .1)]
    items += [box(M(T(x, 2.2, 3.05), S(2, 1.8, .1)), (1, .85, .5), .9, 0) for x in (-3.8, 3.8)] + [box(M(T(0, 1.6, 3.05), S(1.8, 3.2, .1)), hexc('2f7de0'))]
    items += [box(M(T(4.2, 6.2, -2.6), S(1.8, 3.4, 1.8)), hexc('8a4a3a')), box(M(T(4.2, 8.0, -2.6), S(2.1, .4, 2.1)), WHITE)]
    return items

def s_santa(t, d, G):
    sg = t / d
    items = roof(t)
    k = (sg - .36) / .22
    gone = sg > .62
    big = lambda x, z: [ball(M(T(x, 6.0, z), S(2.4, 2.6, 2.2)), hexc('8a5a30')), box(M(T(x, 7.3, z), S(.7, .5, .7)), hexc('6a4020'))]
    if k < 0: items += character(M(T(0, 4.85 + max(0, 4 - sg * 22), 1), Ry(.1)), SANTA, dict(mouth='grin', eyes='happy', larm=(2.5, .4)), t) + big(-2.6, .6)
    elif not gone:
        items += character(M(T(0, 4.85 + .55 * min(1, k) + 1.4 * math.sin(math.pi * min(1, k)), 1), Ry(.1), Rx(-1.5 * ease(min(1, k)))), SANTA, dict(mouth='shock', eyes='wide', larm=(2.2, .8), rarm=(2.2, .8)), t) + big(-2.6, .6)
    else:
        items += big(-2.6, .6) + [ball(M(T(.2, 5.2, 1.6), S(.8)), hexc('d42a2a'))]
        for i in range(12): items.append(box(M(T(math.sin(i * 3) * 1.6, 5.2 + ((t * 3 + i * .5) % 4), 1 + math.cos(i * 5)), S(.16)), BLUE, 1, 0))
    c = frame_cam([(-3.6, 4.6, 1), (3.6, 4.6, 1)], (0.0, 0.1, 1), fov=40, margin=1.15, height=6.6)
    ov = [tag('OUR ROOF')]
    if gone: ov.append(st('GONE', t, d * .62, bg=(200, 30, 40), size=150, y=1440))
    if sg > .82: ov.append(tag('NOT IN THE SQUARE EITHER', 1580, dark=True, size=50))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1730, shake=.25 if .5 < sg < .58 else 0)

def s_walk(t, d, G):
    sg = t / d
    items = icy(t)
    x = 0
    sty = dict(STAN)
    off = (t * 4) % 6
    for i in range(5): items += gift(M(T(-9 + i * 6 - off, 0.6, -3.5)), [hexc('d42a2a'), hexc('2e8b3a'), hexc('2f7de0')][i % 3], s=1.1)
    items += character(M(T(0, 0, 2.4), Ry(.55)), sty, dict(walk=.9, mouth='smile', eyes='open', larm=(.7, .5), lprop=sack), t)
    for i, xx in enumerate((-3.4, 3.6)):
        k = ((t * .8 + i * .5) % 1) * 1.3
        items += slip(xx, -1.4, 0, folk(40 + i), min(1, k), t)
    c = frame_cam([(-2.4, 0, 2), (2.4, 0, 2)], (0.0, 0.1, 1), fov=38, margin=1.15, height=5.6)
    ov = [tag('ME, ON ICE')] + ([(ui.stamp(f'HOUSES: {int(min(1, max(0, sg - .35) / .5) * 212)}', bg=(46, 139, 58), size=100, rot=-3), 540, 1440)] if sg > .35 else [])
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1650)

def doorstep(t):
    items = icy(t) + [box(M(T(0, 8, -5), S(16, 16, 4)), hexc('b0705a'), 0, .05), box(M(T(0, 3.3, -2.95), S(3.6, 6.6, .2)), hexc('2f7de0'), 0, .05), box(M(T(0, 7.0, -2.9), S(4.4, .4, .4)), WHITE)]
    items += [cyl(M(T(0, 4.6, -2.8), Rx(math.pi / 2), S(1.8, .2, 1.8)), hexc('2e8b3a')), box(M(T(0, 3.9, -2.65), S(.6, .4, .1)), hexc('d42a2a'))]
    items += [box(M(T(x, 4.4, -2.95), S(2.6, 3, .1)), (1, .85, .5), .9, 0) for x in (-5, 5)] + [box(M(T(0, .2, -1.2), S(5, .4, 3)), hexc('c8ccd4'))]
    return items

def sprout(x, y, z, s=1.0):
    return [ball(M(T(x, y, z), S(.9 * s)), hexc('6fbf3a'), .15), ball(M(T(x + .12 * s, y + .12 * s, z + .1 * s), S(.75 * s)), hexc('8ad04a'), .1)]

def s_sprout(t, d, G):
    sg = t / d
    if .38 < sg < .62:
        items = ground(hexc('c8ccd4')) + [box(M(T(0, 2, -5), S(14, 4, .2)), hexc('2f7de0'))] + sprout(0, .8, 0, 1.9)
        items += [ball(M(T(x, .02, z), S(.5, .1, .4)), WHITE) for x, z in ((-2, 1), (2, 0), (1, 2), (-1.4, -1.4))]
        return dict(items=items, cam=cam((0, 1.8, 6.2), (0, 1.1, 0), 36), env=nightenv(), ov=[tag('ON THE DOORSTEP:'), st('ONE SPROUT', t, d * .4, bg=(70, 150, 40), size=120, y=1440)], cap_y=1650, shake=.06)
    items = doorstep(t) + sprout(.3, .75, .1)
    k = (sg - .62) / .3
    if k < 0: items += character(M(T(lerp(-2.6, -.8, sg / .38), 0, 2.6), Ry(.7)), STAN, dict(walk=.8, mouth='smile', eyes='happy'), t)
    else:
        items += slip(.2, 1.6, .25, STAN, min(1, k), t)
        items += beam(.2, 1.2, (k - .75) if k > .75 else -1)
    c = frame_cam([(-2.4, 0, 1.6), (2.4, 0, 1.6)], (0.0, 0.1, 1), fov=40, margin=1.12, height=6.2)
    ov = [tag('LAST HOUSE: OURS')] if k < 0 else [tag('FALLS: 1', size=80)]
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1560, shake=.3 if .5 < k < .8 else 0)

def pole(t):
    items = ground(hexc('e6ecf6')) + stars() + snow(t, (0, 0, 0), 50, 22)
    items += [cyl(M(T(4.6, 3.5 + 0, -2), S(.9, 7, .9)), WHITE)] + [cyl(M(T(4.6, .8 + i * 1.4, -2), Rz(.25), S(.96, .6, .96)), hexc('d42a2a')) for i in range(5)] + [ball(M(T(4.6, 7.5, -2), S(1.5)), hexc('f2c94c'), .5)]
    items += [box(M(T(-6, 3, -9), S(8, 6, 6)), hexc('7a4a30')), box(M(T(-6, 6.6, -9), Rz(0), S(9, 1.2, 7)), WHITE, 0, .3)] + [box(M(T(x, 3, -5.9), S(1.6, 1.6, .1)), (1, .8, .4), 1, 0) for x in (-8, -4.4)]
    for i, (x, g) in enumerate(((-18, .2), (-6, .5), (8, .35), (20, .55))): items.append(box(M(T(x, 24, -70), Rz(.15 * math.sin(i + t * .5)), S(7, 22, .2)), (.15, .75, .5), g, 0))
    items += tree_pine(8.5, -7, 1.1, lights=True, t=t, snow=True)
    return items

def pole_env():
    return env(nightenv(), sun_col=(.6, .65, .9), amb_sky=(.5, .52, .66))

def s_pole(t, d, G):
    sg = t / d
    items = pole(t) + pad(-1.0, 1.6, t, 4.6)
    items += beam(-1.3, 1.8, sg * 2.2)
    if sg > .1: items += character(M(T(-1.3, .3, 1.8), Ry(.25)), STAN, dict(mouth='shock', eyes='wide', hyaw=.6 if sg > .55 else -.5 + sg), t)
    items += character(M(T(1.9, 0, .6), Ry(-.35)), SANTA, dict(mouth='smile' if sg > .5 else 'flat', eyes='open', larm=(.3, .3), rarm=(2.5 + .3 * math.sin(t * 8), .3) if sg > .55 else (.3, .3)), t)
    c = frame_cam([(-2.6, 0, 1), (3.0, 0, 1)], (0.0, 0.1, 1), fov=40, margin=1.1, height=6.8)
    ov = [tag('NOT THE SQUARE')] + ([st('THE NORTH POLE', t, d * .5, bg=(30, 120, 200), size=100, y=1440)] if sg > .5 else [])
    return dict(items=items, cam=c, env=pole_env(), ov=ov, cap_y=1650, flash=.4 * max(0, 1 - sg * 8), flash_col=(.6, .9, 1))

def s_born(t, d, G):
    sg = t / d
    items = pole(t)
    if sg < .48:
        items += character(M(T(0, 0, 1.6), Ry(-.2)), SANTA, dict(mouth='smile', talk=.9, eyes='happy', larm=(1.2, .3)), t)
        c = frame_cam([(-1.5, 0, 1.6), (1.5, 0, 1.6)], (0.0, 0.08, 1), fov=38, margin=1.4, height=7.4)
        ov = [tag('SANTA'), st('WHERE YOU WERE BORN', t, d * .22, bg=(200, 30, 40), size=78, y=1440) if sg > .22 else tag('"YOU RESPAWN..."', 1440)]
    else:
        k = (sg - .48) / .3
        hy = max(.35, 4.7 + .5 * math.sin(min(1, k) * 3.1) - 4.2 * max(0, k - .25) ** 1.5)
        items += character(M(T(0, 0, 2.4), Ry(.08)), STAN_EARS, dict(mouth='flat' if k < 1 else 'shock', eyes='wide', hpitch=0), t)
        items += [box(M(T(.2 + 1.5 * min(1, k), hy, 2.8), Rz(-k * 2 if k < 1 else -2), S(1.1, .45, 1.1)), hexc('f2c230'), 0, .15)]
        c = frame_cam([(-1.1, 0, 2.4), (1.1, 0, 2.4)], (0.0, 0.06, 1), fov=lerp(40, 35, min(1, k)), margin=1.1, height=4.8)
        ov = [tag('...OH.')] + ([st('THE EARS', t, d * .72, bg=(46, 139, 58), size=130, y=1440)] if sg > .72 else [])
    return dict(items=items, cam=c, env=pole_env(), ov=ov, cap_y=1650)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)] + [box(M(T(s * 16.5, 9, 0), S(5, 30, 24)), hexc('6e2626'), 0, 0) for s in (-1, 1)]
    late = sg > .5
    items += character(M(T(-1.2, 0, 2.6), Ry(.3 if not late else .1)), STAN_EARS, dict(mouth='flat', eyes='open' if not late else 'tired', hyaw=.3 if not late else 0, larm=(.3, .8) if not late else None, rarm=(.3, .8) if not late else None), t)
    items += character(M(T(1.5, 0, 1.8), Ry(-.35)), dict(MUM0, hat=('santa', hexc('d42a2a'))), dict(mouth='grin' if late else 'flat', eyes='wide' if not late else 'happy', sweat=True, rarm=(.9, .2) if late else None, larm=(1.0, .3) if late else None), t)
    if sg > .3: items += character(M(T(3.9, 0, -1.6), Ry(-.3)), DAD0, dict(mouth='flat', eyes='look'), t)
    c = frame_cam([(-2.2, 0, 2), (2.6, 0, 2)], (0.0, 0.1, 1), fov=38, margin=1.12, height=6.0)
    ov = [tag('HOME FOR CHRISTMAS DINNER', size=48)] + ([st('"WHEN YOU GOT TALLER"', t, d * .6, bg=(230, 120, 20), size=76, y=1440)] if sg > .6 else [])
    if sg > .78: ov.append(tag('WHERE WOULD YOU RESPAWN?', 1780, dark=True, size=48))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1630)

W = 'whoosh'
RS = lambda t: [(t, 'ding', .5), (t, W, .5)]
SHOTS = [
    dict(say="[drama] In this town, [flat] if you fall over, you respawn. In the town square.", fn=s_hook, music=.9, sfx=lambda d, v: [(.05, 'boom', .5), (d * .3, 'thud', .7)] + RS(d * .42)),
    dict(say="[n] Dad slipped in the shower. [flat] Town square. In a towel.", fn=s_dad, music=1.0, sfx=lambda d, v: [(d * .3, 'thud', .7)] + RS(d * .4)),
    dict(say="[n] Our football team dived once. [flat] All eleven of them.", fn=s_foot, music=1.0, sfx=lambda d, v: [(d * .3, 'thud', .7)] + RS(d * .4) + [(d * .5, 'sad_trombone', .3)]),
    dict(say="[n] Nan does it on purpose. [flat] It's quicker than the bus.", fn=s_nan, music=1.0, sfx=lambda d, v: [(d * .42, 'thud', .7)] + RS(d * .5) + [(d * .7, 'cheer', .3)]),
    dict(say="[n] Me? I'm Stan. I've never fallen over. [flat] Not once.", fn=s_me, music=.6, sfx=lambda d, v: [(d * .4, 'pop', .5)]),
    dict(say="[n] So nobody knows where I'd respawn. Mum just says, [fast] keep your hat on.", fn=s_hat, music=.6, sfx=lambda d, v: [(d * .15, 'pop', .4), (d * .6, 'scratch', .4)]),
    dict(say="[drama] But on Christmas Eve, [n] the whole town turns to ice.", fn=s_ice, music=.7, sfx=lambda d, v: [(.05, 'boom', .5), (d * .5, 'thud', .6), (d * .65, 'thud', .6), (d * .78, 'thud', .6)] + RS(d * .72)),
    dict(say="[n] They slip. They respawn. They slip again. [flat] By six o'clock, it's three hundred people in one pile.", fn=s_pile, music=1.0, sfx=lambda d, v: [(d * .08 * i, 'thud', .5) for i in range(1, 6)] + [(d * .6, 'pop', .6)]),
    dict(say="[up] Then Santa lands on our roof. He slips. [flat] He's gone. And he's not in the square.", fn=s_santa, music=.6, sfx=lambda d, v: [(d * .17, 'thud', .6), (d * .52, 'thud', .8)] + RS(d * .62)),
    dict(say="[n] Only one person in town can walk on ice. [flat] Me. [n] So I take the sack, and I do every house.", fn=s_walk, music=1.2, sfx=lambda d, v: [(.05, W, .4), (d * .35, 'cash', .4), (d * .85, 'ding', .5)]),
    dict(say="[n] The last house is ours. [flat] On the doorstep, there's one sprout. [drama] I slip.", fn=s_sprout, music=.4, pad=.5, sfx=lambda d, v: [(d * .38, 'boom', .5), (d * .62, W, .6), (d * .8, 'thud', .9)]),
    dict(say="[n] I don't land in the square. I land in the snow. [flat] Next to Santa.", fn=s_pole, music=.4, sfx=lambda d, v: RS(.05) + [(d * .5, 'pop', .5)]),
    dict(say="[n] You respawn where you were born, he says. Then my hat falls off. [flat] That explains the ears.", fn=s_born, music=.3, pad=.5, sfx=lambda d, v: [(d * .22, 'pop', .4), (d * .5, W, .4), (d * .72, 'boom', .6)]),
    dict(say="[n] I'm home for Christmas dinner. Mum says she was going to tell me. [flat] When I got taller.", fn=s_end, music=.9, pad=1.1, sfx=lambda d, v: [(.05, 'ding', .4), (d * .6, 'scratch', .4), (d * .85, 'pop', .3)]),
]
