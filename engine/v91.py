"""Short 91 — 'In this town, when the bell rings, everybody freezes. For one minute.' Barber's customer has half a haircut; the goalie had a whole minute to think and still dived the wrong way; Dad always freezes mid sneeze. Rafi (11) doesn't freeze, nobody knows (he puts Mr Hale's wig on the dog). But somebody always nicks one of his chips; he blames the seagull (Nan's behind the tree). Christmas Eve: the bell rings and doesn't stop. Every chocolate in the shop, 40-0 in a snowball fight, then it's really quiet, and Mum froze mid hug, so he stands in it. Three hundred steps up the bell tower: it's Nan, feet up, cup of tea, eating his chip. She doesn't freeze either; she's been ringing it for forty years (nine grandkids, she just wanted a sit down). Santa's stuck over the bakery. She lets go of the rope and Dad finally sneezes. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog, lounge, lounge_env
from v8 import chair
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from v19 import SITC
from lib4 import SANTA
from v64 import tag, st, folk, day_env
from v85 import nightenv
from v88 import kitchen, kenv

OUTFILE = 'Short 91 - The Bell That Freezes Everyone.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 910; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Three hundred': '300', 'forty': '40', 'nine': '9'}
HIGHLIGHT = ['bell', 'freezes.', 'look.', 'wrong', 'way.', 'sneeze.', 'sneezes.', 'rafi.', 'freeze.', 'dog.', 'chips.', 'chip.', 'seagull.', 'stop.', 'quiet.', 'hug.', 'nan.', 'it.', 'down.', 'bakery.', 'missing,', 'else']

RAFI = dict(skin=SKIN2, shirt=hexc('f2b81e'), sleeve=hexc('f2b81e'), pants=hexc('2b3f6a'), stripe=hexc('d4452a'), hair=(hexc('1c1412'), 'curly'), scale=.84, seed=911)
RS = dict(RAFI, hat=('santa', hexc('d42a2a')), hair=(hexc('1c1412'), 'flat'))
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
MUM0 = dict(MUM, sleeve=MUM['shirt'])
DAD0 = dict(DAD, glasses=None)
HALE0 = dict(HALE, glasses=None, hair=None)
STONE = hexc('8a8694'); STONE2 = hexc('6f6b7a')
WIG = hexc('c8642a')
FT = .6   # frozen clock (no blink)

def ice(e): return env(e, sun_col=(.42, .55, .82), amb_sky=(.44, .56, .8), amb_gnd=(.28, .34, .46))
def clock(v, y=330): return (ui.stamp(v, bg=(40, 120, 220), size=70, rot=0), 540, y)

def bell(m, s=1.0):
    g = hexc('d9a032')
    return [cyl(M(m, T(0, 1.5 * s, 0), S(1.3 * s, 1.0 * s, 1.3 * s)), g, .12), cyl(M(m, T(0, .8 * s, 0), S(1.9 * s, 1.0 * s, 1.9 * s)), g, .12), cyl(M(m, T(0, .15 * s, 0), S(2.6 * s, .5 * s, 2.6 * s)), g, .12), ball(M(m, T(0, -.2 * s, 0), S(.6 * s)), hexc('5a4420')), ball(M(m, T(0, 2.1 * s, 0), S(.7 * s)), g)]

def tower(x, z, sw=0.0, s=1.0):
    b = M(T(x, 0, z), S(s))
    out = [box(M(b, T(0, 7, 0), S(6, 14, 6)), STONE, 0, .1)] + [box(M(b, T(a, 17.5, c), S(1, 7, 1)), STONE) for a in (-2.5, 2.5) for c in (-2.5, 2.5)]
    out += [box(M(b, T(0, 14.2, 0), S(6.8, .5, 6.8)), STONE2), box(M(b, T(0, 21.2, 0), S(6.8, .6, 6.8)), STONE2), box(M(b, T(0, 22.2, 0), Ry(.785), S(6, 1.6, 6)), hexc('3a4a6a')), box(M(b, T(0, 23.6, 0), Ry(.785), S(3.6, 1.6, 3.6)), hexc('3a4a6a')), box(M(b, T(0, 25, 0), S(1.2, 2, 1.2)), hexc('3a4a6a'))]
    out += [box(M(b, T(0, y, 3.03), S(1.2, 2.2, .1)), (.95, .8, .4), .5, 0) for y in (6, 11)]
    return out + bell(M(b, T(0, 19.8, 0), Rz(sw), T(0, -3.1, 0)), 1.25)

def swing(t): return .55 * math.sin(t * 5)

def town(t, n=20):
    return snowy_street(t, night=False, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 22) if n else [])

UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .3, -.1))
def mug(h0):
    h = UP(h0); return [cyl(M(h, T(0, -.15, .45), S(.7, .8, .7)), hexc('e8f0ff')), cyl(M(h, T(0, .26, .45), S(.58, .04, .58)), hexc('7a4a24'))]
def chips(n=9):
    def f(h):
        m = M(h, T(0, -.1, .55), Rx(math.pi / 2 - .5))
        out = [box(M(m, T(0, 0, 0), S(1.1, .9, .7)), WHITE, 0, .05), box(M(m, T(0, 0, .36), S(1.12, .3, .03)), hexc('d42a2a'), 0, 0)]
        r = random.Random(3)
        return out + [box(M(m, T(-.4 + (i % 5) * .2, .62 + r.uniform(0, .25), -.15 + (i // 5) * .3), Rz(r.uniform(-.25, .25)), S(.15, .8, .15)), hexc('ffcf3a'), .15, 0) for i in range(n)]
    return f
def one_chip(h): return [box(M(h, T(0, -.2, .5), Rx(.9), S(.2, 1.1, .2)), hexc('ffcf3a'), .2, 0)]

def gull(m, flap=0.0):
    o = [box(M(m, S(1.0, .85, 1.7)), WHITE, 0, .3), box(M(m, T(0, .55, 1.0), S(.75, .75, .75)), WHITE, 0, .2), box(M(m, T(0, .45, 1.55), S(.25, .22, .6)), hexc('f2a020'))]
    for s in (-1, 1):
        o += [box(M(m, T(.4 * s, .2, 0), Rz((.5 + flap) * s), T(1.0 * s, 0, 0), S(2.0, .14, .9)), hexc('b8c0cc')), ball(M(m, T(.36 * s, .68, 1.2), S(.2)), BLACK)]
    return o

def s_hook(t, d, G):
    B = d * .36; f = t > B; ft = min(t, B) + .0
    tt = ft if not f else B
    items = town(tt) + tower(5.2, -11, swing(t) if f else 0, .62)
    items += character(M(T(-3.3, 0, .8), Ry(.35)), folk(1), dict(walk=1, phase=5.2 if f else t * 9, mouth='grin', larm=(1.4, .2), lprop=mug), 1.0)
    items += character(M(T(3.1, 0, .6), Ry(-.25)), folk(4), dict(jump=1.5 if f else 1.5 * abs(math.sin(t * 5)), larm=(2.7, .4), rarm=(2.7, .4), lleg=.6, rleg=-.7, mouth='open', eyes='happy'), 1.0)
    k = min(1, t / B) if not f else 1
    items += character(M(T(0, .3 + .5 * k, 3.0), Ry(.15), Rx(.75 * k)), folk(2, scale=.95), dict(larm=(2.4, .6), rarm=(2.4, .6), lleg=.7 * k, rleg=-.4 * k, mouth='shock', eyes='wide'), 1.0)
    items += dog(M(T(-.3, .5, -1.2), Ry(1.2)), tt, wag=0 if f else 1)
    c = frame_cam([(-3.5, 0, 1.4), (3.5, 0, 1.4)], (0.0, 0.02, 1), fov=42, margin=1.06, height=8.4)
    ov = [tag('IN THIS TOWN', 210)]
    if f: ov += [st('EVERYBODY FREEZES', t, d * .6, bg=(40, 120, 220), size=86, y=1480)]
    return dict(items=items, cam=c, env=ice(day_env()) if f else day_env(), ov=ov, cap_y=1690, flash=.45 * max(0, 1 - (t - B) * 5) if f else 0, shake=.12 if B < t < B + .25 else 0)

def halfhair(hd):
    c = hexc('2a1a10')
    return [box(M(hd, T(.36, 1.55, 0), S(.7, 1.0, 1.36)), c), box(M(hd, T(.74, .7, -.1), S(.3, 1.5, 1.2)), c)]

def s_barber(t, d, G):
    sg = t / d; f = sg < .62
    items = room(floor=hexc('c8ccd4'), wall=hexc('9ad0c8'), wall2=hexc('86bdb4'), w=24, d=18, h=20) + ground(hexc('c8ccd4'), y=-.04)
    items += [box(M(T(0, 6.2, -8.6), S(9, 5, .2)), (.8, .92, 1), .3, .03), box(M(T(0, 6.2, -8.7), S(9.6, 5.6, .15)), WHITE)] + [cyl(M(T(-7, 6, -8), S(.9, 4, .9)), [WHITE, hexc('d42a2a')][0])] + [cyl(M(T(-7, 4.4 + i * .9, -8), S(.95, .4, .95)), hexc('d42a2a') if i % 2 else hexc('2f5fc0')) for i in range(4)]
    items += [cyl(M(T(-.9, .7, 1.2), S(.8, 1.4, .8)), hexc('888888')), box(M(T(-.9, 1.6, 1.2), S(2.6, .5, 2.2)), hexc('b02a3a')), box(M(T(-.9, 3.1, .2), S(2.6, 3.2, .45)), hexc('b02a3a'))]
    cust = dict(folk(0), hair=None, head_extra=halfhair, shirt=WHITE, sleeve=WHITE, seed=3)
    items += character(M(T(-.9, 0, 1.3), Ry(.08)), cust, dict(SITC, mouth='flat', eyes='open' if not f else 'closed', hyaw=0 if f else -.25 + .5 * ease((sg - .62) / .3)), FT)
    sc = lambda h: [box(M(h, T(0, -.1, .7), Ry(a), S(.12, .12, 1.1)), hexc('d8dde6')) for a in (-.25, .25)]
    items += character(M(T(1.7, 0, 1.0), Ry(-.55)), dict(folk(5), scale=1.05), dict(mouth='smile' if f else 'shock', eyes='open' if f else 'wide', rarm=(1.45, -.3), rprop=sc, larm=(1.2, 0)), FT)
    c = frame_cam([(-1.9, 0, 1.2), (2.3, 0, 1.2)], (0.0, 0.08, 1), fov=38, margin=1.1, height=6.4)
    ov = [clock('FROZEN  0:%02d' % int(60 - 59 * sg / .62)) if f else tag("IT'S A LOOK")]
    return dict(items=items, cam=c, env=ice(kenv()) if f else kenv(), ov=ov, cap_y=1580)

def s_goal(t, d, G):
    sg = t / d; f = sg < .6; k = 0 if f else eout(min(1, (sg - .6) / .16))
    items = ground(hexc('4a9a4a')) + [box(M(T(0, 12, -22), S(60, 5, 1)), hexc('3a4a6a'), 0, 0)]
    r = random.Random(2)
    items += [box(M(T(-20 + i * 1.3, 4 + (i % 3) * 1.6, -14 - (i % 3)), S(1.1, 1.8, 1)), hexc(['d42a2a', 'f2c230', '2f7de0', 'eeeeee'][r.randrange(4)]), 0, .2) for i in range(32)]
    items += [box(M(T(0, 3.2, -11), S(60, 1.6, .3)), WHITE, .1, 0)]
    items += [box(M(T(s * 5.2, 3.6, -3), S(.35, 7.2, .35)), WHITE, .1) for s in (-1, 1)] + [box(M(T(0, 7.2, -3), S(10.75, .35, .35)), WHITE, .1)]
    items += [box(M(T(-5 + i * 1.0, 3.6, -5), S(.05, 7.2, .05)), (.85, .9, .95), .1, 0) for i in range(11)] + [box(M(T(0, i * 1.0, -5), S(10, .05, .05)), (.85, .9, .95), .1, 0) for i in range(1, 8)]
    keeper = dict(folk(3), shirt=hexc('3adf6a'), sleeve=hexc('3adf6a'), pants=hexc('1a3a2a'), hair=(hexc('3a2a1a'), 'flat'))
    g = lambda h: [box(M(h, S(1.2, 1.0, 1.2)), hexc('ff7a2a'))]
    items += character(M(T(1.6 * k, .1 + 2.2 * k, -1.6), Rz(1.35 * k)), keeper, dict(mouth='flat' if f else 'open', eyes='look' if f else 'wide', look=(math.sin(t * 4), 0) if f else (0, 0), larm=(.9, .8) if f else (2.9, .1), rarm=(.9, .8) if f else (2.9, .1), rprop=g, lprop=g), FT)
    bx, by, bz = (1.5 + 2.2 * k, 2.6 + 1.4 * k, 1.4 - 5.6 * k)
    items += [ball(M(T(bx, by, bz), S(1.15)), WHITE, .1)] + [ball(M(T(bx + a, by + b, bz + .4), S(.42, .42, .42)), BLACK) for a, b in ((0, 0), (.36, .3), (-.36, .28), (.05, -.42))]
    c = frame_cam([(-3.6, 0, -1), (3.6, 0, -1)], (0.0, 0.1, 1), fov=40, margin=1.08, height=7.4)
    ov = [clock('FROZEN  0:%02d' % int(60 - 59 * sg / .6))] if f else [tag('CUP FINAL'), st('WRONG WAY', t, d * .74, size=110, y=1480)]
    return dict(items=items, cam=c, env=ice(env(DAY, shadow_center=(0, 2, 0), shadow_size=24)) if f else env(DAY, shadow_center=(0, 2, 0), shadow_size=24), ov=ov, cap_y=1690)

def kit(t, sg=0, after=False):
    """kitchen with Dad in front, family behind"""
    items = kitchen(FT)
    return items

def sneeze_face(**k): return dict(dict(mouth='open', eyes='closed', hpitch=-.38, larm=(1.9, -.25), rarm=(.5, .9), brows='angry'), **k)

def s_sneeze(t, d, G):
    sg = t / d
    items = kitchen(FT)
    items += character(M(T(0, 0, 3.0), Ry(.05)), DAD0, sneeze_face(), FT)
    items += character(M(T(-2.9, 0, 1.0), Ry(.6)), MUM0, dict(mouth='shock', eyes='wide', larm=(2.4, .3), rarm=(2.4, .3), lean=-.25), FT)
    items += character(M(T(2.9, 0, 1.2), Ry(-.6)), GRANDAD | dict(glasses=None), dict(mouth='shock', eyes='wide', rarm=(2.2, .2), larm=(1.6, .1), rprop=mug, lean=-.2), FT)
    z = lerp(1.2, .78, ease(sg))
    c = frame_cam([(-2.6, 0, 2.4), (2.6, 0, 2.4)], (0.0, 0.05, 1), fov=38 * z, margin=1.1, height=6.2, lift=.0)
    return dict(items=items, cam=c, env=ice(kenv()), ov=[clock('FROZEN  0:%02d' % int(58 - 40 * sg)), st("AH... AH...", t, d * .35, bg=(60, 60, 80), size=100, y=1480)], cap_y=1690)

def frozen_folk():
    out = character(M(T(-2.6, 0, -.6), Ry(.4)), folk(2), dict(walk=1, phase=5.0, mouth='open', larm=(1.5, .2), lprop=mug), FT)
    out += character(M(T(2.8, 0, -.8), Ry(-.3)), folk(7), dict(mouth='grin', eyes='happy', rarm=(2.7, .3)), FT)
    out += character(M(T(.2, .8, -3.6), Ry(.2)), folk(5), dict(jump=.8, larm=(2.6, .5), rarm=(2.6, .5), mouth='open'), FT)
    return out

def s_me(t, d, G):
    sg = t / d
    items = town(FT, 30) + tower(9, -13, swing(t), .7) + frozen_folk()
    items += character(M(T(0, 0, 2.2), Ry(.5 * math.sin(t * 2) if sg > .55 else .05)), RAFI, dict(mouth='smile' if sg < .55 else 'flat', eyes='open' if sg < .6 else 'look', look=(math.sin(t * 3), 0), larm=(.3, .2), rarm=(2.4 + .3 * math.sin(t * 9), .35) if sg < .5 else (.3, .2)), t)
    c = frame_cam([(-2.6, 0, 1), (2.6, 0, 1)], (0.0, 0.08, 1), fov=38, margin=1.05, height=5.6)
    ov = [tag('RAFI, 11')]
    if sg > .6: ov.append(st('NOBODY KNOWS', t, d * .62, bg=(20, 24, 40), size=100, y=1480))
    return dict(items=items, cam=c, env=ice(day_env()), ov=ov, cap_y=1690)

def wig(m, s=1.0): return [ball(M(m, T(x * s, y * s, z * s), S(.75 * s)), WIG) for x in (-.45, 0, .45) for z in (-.4, .1, .45) for y in (.1,)] + [box(M(m, T(0, -.1 * s, -.5 * s), S(1.4 * s, .9 * s, .3 * s)), WIG)]

def s_wig(t, d, G):
    sg = t / d; on = sg > .55
    items = town(FT, 20)
    items += character(M(T(-1.9, 0, 1.0), Ry(.3)), dict(HALE0, head_extra=(None if on else (lambda hd: wig(M(hd, T(.15, 1.3, 0), Rz(-.3)))))), dict(mouth='flat', eyes='open', larm=(.9, .1), rarm=(1.9, .3), brows='sad'), FT)
    items += dog(M(T(2.3, 0, 2.0), Ry(-.35), S(1.15)), FT, wag=0)
    if on: items += wig(M(T(2.3, 0, 2.0), Ry(-.35), S(1.15), T(0, 2.75, 1.35)), .95)
    items += character(M(T(.2, 0, 2.4 if on else 1.7), Ry(-.7 if not on else .5)), RAFI, dict(mouth='smile' if not on else 'grin', eyes='happy' if on else 'open', larm=(2.6, .3) if not on else (.4, .2), rarm=(2.6, .2) if not on else (1.2, .2)), t)
    c = frame_cam([(-2.6, 0, 1.5), (3.0, 0, 1.5)], (0.0, 0.1, 1), fov=38, margin=1.06, height=6.0)
    ov = [clock('FROZEN  0:%02d' % int(55 - 50 * sg))]
    if on: ov.append(st('SUITS HIM', t, d * .7, bg=(46, 139, 58), size=110, y=1480))
    return dict(items=items, cam=c, env=ice(day_env()), ov=ov, cap_y=1690)

def s_chips(t, d, G):
    sg = t / d; gone = sg > .45
    items = town(FT, 24)
    items += [box(M(T(0, 1.75, .6), S(7, .3, 1.8)), hexc('8a5a30')), box(M(T(0, 3.1, -.3), S(7, 1.4, .25)), hexc('8a5a30'))] + [box(M(T(x, .85, .6), S(.3, 1.7, 1.5)), hexc('333333')) for x in (-3, 3)]
    items += character(M(T(-.8, .05, 1.0), Ry(.12)), RAFI, dict(lleg=-1.5, rleg=-1.5, mouth='smile' if not gone else 'flat', eyes='open' if not gone else 'tired', hyaw=0 if sg < .62 else .55, rarm=(1.0, -.1), rprop=chips(10 if not gone else 8), larm=(.4, .2)), t)
    items += gull(M(T(2.3, 4.7, 1.2), Ry(-.7), S(.9)))
    items += tree_pine(-5.2, -4.2, 1.0, lights=False, snow=True, star=False)
    items += character(M(T(-3.1, 0, -5.0), Ry(.35), Rz(-.12)), NAN0, dict(mouth='grin', eyes='look', rarm=(2.0, .1), rprop=one_chip), FT)
    c = frame_cam([(-2.9, 0, .8), (2.9, 0, .8)], (0.0, 0.1, 1), fov=38, margin=1.06, height=6.4)
    ov = [tag('CHIPS: 10' if not gone else 'CHIPS: 9')]
    if sg > .68: ov.append(st('SUSPICIOUS', t, d * .7, size=110, y=1480))
    return dict(items=items, cam=c, env=ice(day_env()), ov=ov, cap_y=1690)

def hats(i): return dict(hat=('santa', hexc('d42a2a')))

def s_stuck(t, d, G):
    sg = t / d
    items = snowy_street(FT, night=True, with_party=False, z_road=-14) + snow(FT, (0, 0, 0), 40, 22) + tower(3.6, -9, swing(t), .62)
    items += character(M(T(-2.8, 0, .4), Ry(.4)), folk(2, **hats(0)), dict(walk=1, phase=5.0, mouth='open', larm=(1.5, .2)), FT)
    items += character(M(T(3.0, .5, 0), Ry(-.4)), folk(6, **hats(0)), dict(jump=.5, larm=(2.7, .4), rarm=(2.7, .4), mouth='grin', eyes='happy'), FT)
    items += character(M(T(0, 0, 2.6), Ry(.15)), RS, dict(mouth='flat' if sg < .6 else 'shock', eyes='look' if sg < .6 else 'wide', hyaw=.3, larm=(.3, .2), rarm=(.3, .2)), t)
    c = frame_cam([(-2.8, 0, 1.6), (2.8, 0, 1.6)], (0.0, 0.0, 1), fov=42, margin=1.1, height=8.2)
    ov = [tag('CHRISTMAS EVE', 210), clock('FROZEN  %d:%02d' % (int(1 + sg * 9), int(t * 47) % 60), 1480)]
    return dict(items=items, cam=c, env=env(nightenv(), amb_sky=(.4, .5, .74)), ov=ov, cap_y=1690, shake=.05)

def s_choc(t, d, G):
    sg = t / d
    items = room(floor=hexc('b78653'), wall=hexc('e08aa0'), wall2=hexc('c8748a'), w=24, d=18, h=20) + ground(hexc('b78653'), y=-.04)
    r = random.Random(5)
    for j in range(3):
        items += [box(M(T(0, 4 + j * 2.4, -8), S(18, .25, 1.6)), WHITE)] + [box(M(T(-8 + i * 1.4, 4.7 + j * 2.4, -8), S(.9, 1.1, .8)), hexc(['d42a2a', '7a3ab0', 'f2c230', '2f7de0', '4a2a1a'][r.randrange(5)])) for i in range(12)]
    items += [box(M(T(r.uniform(-4, 4), .12 + r.uniform(0, 1.0) * (1 if k < 40 else 0), r.uniform(-1, 1.2)), Ry(r.uniform(0, 6)), Rz(r.uniform(-.4, .4)), S(.8, .15, .5)), hexc(['d42a2a', '7a3ab0', 'f2c230', '2f7de0', 'e8e8f0'][k % 5]), .05, 0) for k in range(90)]
    items += character(M(T(3.6, 0, -1.6), Ry(-.4)), folk(7), dict(mouth='smile', rarm=(1.4, .1), larm=(.5, .2)), FT)
    sm = lambda hd: [box(M(hd, T(x, y, .64), S(a, b, .04)), hexc('4a2412'), 0, .02) for x, y, a, b in ((-.3, .28, .35, .2), (.32, .22, .3, .25), (0, .12, .5, .15))]
    bar = lambda h: [box(M(h, T(0, 0, .5), Rx(.5), S(.7, 1.2, .18)), hexc('4a2412')), box(M(h, T(0, -.4, .45), Rx(.5), S(.74, .6, .24)), hexc('7a3ab0'))]
    items += character(M(T(-.6, 0, 2.0), Ry(.1)), dict(RS, head_extra=sm), dict(mouth='grin', eyes='happy' if sg < .75 else 'tired', rarm=(1.9, -.05), larm=(1.5, .25), rprop=bar, lprop=bar), t)
    c = frame_cam([(-2.6, 0, 1.6), (2.8, 0, 1.6)], (0.0, 0.1, 1), fov=38, margin=1.1, height=5.8)
    return dict(items=items, cam=c, env=ice(kenv()) | dict(amb_sky=(.52, .56, .7)), ov=[clock('FROZEN  10:00'), st('BEST DAY EVER', t, d * .5, bg=(230, 120, 20), size=92, y=1480)], cap_y=1690)

def s_snowball(t, d, G):
    sg = t / d
    items = town(FT, 0)
    blob = lambda hd: [ball(M(hd, T(0, .65, .65), S(.95, .9, .5)), WHITE, .2), ball(M(hd, T(.3, .9, .7), S(.5)), WHITE, .2)]
    for i in range(12):
        x = -5 + (i % 4) * 3.3 + (i // 4) * .5; z = -1.5 - (i // 4) * 2.6
        hit = i / 12 < sg * 1.5
        items += character(M(T(x, 0, z), Ry(-.05 * x)), dict(folk(i), head_extra=blob if hit else None), dict(larm=(.5 + (i % 3), .2), rarm=(2.4 - (i % 2), .2), mouth='grin'), FT)
    k = (t * 3) % 1
    sb = lambda h: [ball(M(h, T(0, -.1, .2), S(.75)), WHITE, .2)]
    items += character(M(T(0, 0, 2.8), Ry(.1)), RS, dict(mouth='grin', eyes='happy', larm=(2.7, .35), rarm=(2.7 + .2 * math.sin(t * 9), .35), rprop=sb, lprop=sb, jump=.5 * abs(math.sin(t * 6))), t)
    c = frame_cam([(-2.9, 0, 1.5), (2.9, 0, 1.5)], (0.0, 0.16, 1), fov=40, margin=1.15, height=6.6)
    return dict(items=items, cam=c, env=ice(day_env()), ov=[clock('FROZEN  1:00:00'), st('ME 40 - 0 TOWN', t, d * .45, bg=(46, 139, 58), size=96, y=1480)], cap_y=1690)

def s_hug(t, d, G):
    sg = t / d; k = ease((sg - .58) / .22)
    items = lounge(FT, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
    items += character(M(T(1.1, 0, 1.2), Ry(-.55)), dict(MUM0, hat=('santa', hexc('d42a2a'))), dict(mouth='smile', eyes='happy', larm=(1.35, .25), rarm=(1.35, .25), lean=.06), FT)
    x, z = lerp(-2.1, -.15, k), lerp(2.4, 2.7, k)
    items += character(M(T(x, 0, z), Ry(lerp(.5, .25, k))), dict(RAFI, hat=None), dict(mouth='sad' if k < 1 else 'smile', eyes='tired' if k < 1 else 'closed', walk=.5 if 0 < k < 1 else 0, larm=(.2, .1), rarm=(.2, .1), hroll=-.18 * k), t)
    c = frame_cam([(-2.2, 0, 1.8), (2.2, 0, 1.8)], (0.0, 0.08, 1), fov=lerp(38, 32, ease(sg)), margin=1.12, height=6.0)
    return dict(items=items, cam=c, env=env(lounge_env(FT, .8), sun_col=(.4, .48, .62), amb_sky=(.42, .48, .62)), ov=[clock('FROZEN  2:00:00')], cap_y=1600)

def s_climb(t, d, G):
    sg = t / d
    items = [box(M(T(0, 10, -5), S(16, 40, .5)), STONE2, 0, 0)] + [box(M(T(-8 + (j % 2) * .9 + i * 1.8, 1 + j * 1.2, -4.7), S(1.6, 1.0, .12)), STONE, 0, .08) for i in range(10) for j in range(16)]
    off = t * 1.5
    for i in range(-4, 14): items.append(box(M(T(-6 + i * 1.1 - (off % 1.1), i * .7 - (off % 1.1) * .636 - 2.0, 0), S(1.15, .7, 4)), hexc('a5a0b0'), 0, .04))
    gl = [((2.5, 8, 2), (1.3, .95, .5), 14)]
    items += [box(M(T(2.6, 7.6, -4.5), S(1.2, 2.4, .1)), (.3, .4, .7), .6, 0)]
    items += character(M(T(0, 1.9, .9), Ry(.95)), RS, dict(walk=.9, mouth='pant', eyes='tired' if sg < .7 else 'wide', sweat=True, hpitch=-.1), t)
    c = cam((1.8, 5.2, 12), (0, 4.6, 0), 38)
    ov = [tag('STEP %d' % min(300, int(sg / .6 * 300)))]
    if sg > .72: ov.append(st("SOMEBODY'S UP THERE", t, d * .74, bg=(20, 24, 40), size=80, y=1480))
    return dict(items=items, cam=c, env=env(NIGHT, sun_col=(.5, .5, .62), amb_sky=(.42, .42, .55), amb_gnd=(.25, .24, .3), lights=gl, shadow_center=(0, 4, 0), shadow_size=16), ov=ov, cap_y=1690)

def belfry(t, sw):
    items = [box(M(T(0, -.5, 0), S(16, 1, 14)), hexc('7a5a3a'), 0, 0)] + [box(M(T(0, 1.3, -6), S(16, 2.6, .6)), STONE, 0, 0)] + [box(M(T(x, 7, -6), S(1.5, 14, 1)), STONE) for x in (-7, -2.4, 2.4, 7)] + [box(M(T(0, 11.5, -6), S(16, 2, .9)), STONE2)]
    items += [box(M(T(x, 5, -2), S(1, 24, 9)), STONE2, 0, 0) for x in (-8, 8)]
    items += snow(FT, (0, 0, -25), 70, 16, hgt=22) + stars()
    items += bell(M(T(0, 11.6, -2.6), Rz(sw), T(0, -3.0, 0)), 1.25)
    items += [cyl(M(T(2.9, 6.5, .6), S(.14, 9, .14)), hexc('d8c090'))]
    return items

def belenv(): return env(NIGHT, sun_col=(.62, .56, .5), amb_sky=(.46, .45, .55), amb_gnd=(.3, .27, .26), lights=[((-3, 6, 4), (1.1, .8, .45), 18)], shadow_center=(0, 2, 0), shadow_size=18)

def nan_seat(t, x=.3, pose=None):
    items = chair(x, 1.0, 0) + [box(M(T(x, .45, 2.7), S(1.8, .9, 1.0)), hexc('b02a3a'), 0, .2)]
    slip = dict(NAN0, shoes=hexc('f2a0c0'))
    return items + character(M(T(x, 0, 1.0), Ry(0)), slip, dict(SITC, **(pose or {})), t)

def s_nan(t, d, G):
    sg = t / d
    items = belfry(t, swing(t))
    chew = sg > .72
    items += nan_seat(t, .4, dict(mouth='open' if chew and math.sin(t * 18) > 0 else 'smile', eyes='happy' if sg < .3 or chew else 'open', larm=(1.0, .25), lprop=mug, rarm=(1.1, .2) if sg < .62 else (2.35, -.35), rprop=one_chip))
    items += [box(M(T(-2.5, 1.4, .8), S(1.6, 2.8, 1.6)), hexc('8a5a30')), cyl(M(T(-2.5, 3.3, .8), S(1.0, .9, 1.0)), hexc('5a8ae0')), cyl(M(T(-1.9, 3.2, .8), Rz(1.0), S(.2, .7, .2)), hexc('5a8ae0'))]
    c = frame_cam([(-1.7, 0, 1.8), (2.2, 0, 1.8)], (0.0, 0.14, 1), fov=lerp(42, 37, eout(t / .5)), margin=1.08, height=5.8)
    ov = [tag("IT'S NAN")]
    if sg > .62: ov.append(st('MY CHIP', t, d * .72, size=120, y=1480))
    return dict(items=items, cam=c, env=belenv(), ov=ov, cap_y=1690)

def s_talk(t, d, G):
    sg = t / d
    items = belfry(t, swing(t))
    items += nan_seat(t, 1.5, dict(mouth='smile', talk=.8 if sg < .8 else 0, eyes='open' if sg < .62 else 'tired', larm=(1.0, .25), lprop=mug, rarm=(1.1, .3), hyaw=-.35))
    items += character(M(T(-1.9, 0, 2.4), Ry(.4)), RS, dict(mouth='shock' if sg < .35 else 'flat', eyes='wide' if sg < .6 else 'open', hyaw=.25, larm=(.5, .4), rarm=(.5, .4)), t)
    c = frame_cam([(-2.5, 0, 1.8), (2.4, 0, 1.8)], (0.0, 0.12, 1), fov=38, margin=1.08, height=6.2)
    if sg < .42: ov = [tag("SHE DOESN'T FREEZE EITHER", size=50)]
    elif sg < .62: ov = [tag('40 YEARS')]
    else: ov = [tag('GRANDKIDS: 9'), st('NAN NEEDS A SIT DOWN', t, d * .74, bg=(230, 90, 140), size=78, y=1480)]
    return dict(items=items, cam=c, env=belenv(), ov=ov, cap_y=1690)

def s_santa(t, d, G):
    sg = t / d
    if sg < .56:
        items = belfry(t, swing(t))
        bis = lambda h: [cyl(M(h, T(0, -.1, .5), Rx(math.pi / 2), S(.8, .15, .8)), hexc('c8843a'), .1)]
        items += nan_seat(t, 1.5, dict(mouth='smile', eyes='happy', larm=(1.0, .25), lprop=mug, rarm=(1.7, .0), rprop=bis, hyaw=-.15))
        items += chair(-1.5, 1.0, 0) + character(M(T(-1.5, 0, 1.0)), RS, dict(SITC, mouth='grin', eyes='happy', rarm=(1.6, .1), rprop=bis, larm=(.5, .2), hyaw=.15), t)
        c = frame_cam([(-2.4, 0, 1.4), (2.4, 0, 1.4)], (0.0, 0.12, 1), fov=38, margin=1.08, height=6.2)
        return dict(items=items, cam=c, env=belenv(), ov=[tag('BISCUIT BREAK')], cap_y=1600)
    items = snowy_street(FT, night=True, with_party=False, z_road=-14) + snow(FT, (0, 0, 0), 70, 18)
    items += building(0, -9, 12, 6.0, 8, hexc('c98a5a'), night=True, seed=4) + [box(M(T(0, 5.0, -4.7), S(8, 1.5, .3)), hexc('5a2a1a')), box(M(T(0, 6.5, -9), S(12.6, .5, 8.6)), WHITE)] + [cyl(M(T(x, 5.0, -4.5), Rx(1.57), S(1.0, .2, 1.0)), hexc('e8b060'), .3) for x in (-2.5, 0, 2.5)]
    y = 8.3
    sl = M(T(.4, y, -1.5), Ry(-.5), Rx(-.2))
    items += [box(M(sl, T(0, .5, 0), S(3.6, 2.0, 4.6)), hexc('7a1420'), 0, .2), box(M(sl, T(0, 1.2, -2.1), S(3.4, 2.4, .5)), hexc('b01e2a'), 0, .2)] + [box(M(sl, T(s * 1.5, -1.0, .2), S(.25, .25, 5.6)), hexc('e8c040'), .15) for s in (-1, 1)] + [ball(M(sl, T(0, 1.9, -1.4), S(2.6, 2.6, 1.6)), hexc('8a5a30'))]
    items += character(M(sl, T(0, .1, .5), Ry(.3)), SANTA, dict(mouth='open', eyes='wide', rarm=(2.7, .4), larm=(1.2, .2)), FT)
    items += [g for i in range(3) for g in gift(M(T(-3.0 + i * 2.6, 5.6 - i * .5, .4), Rz(i + .4), Rx(i)), [hexc('2e8b3a'), hexc('2f7de0'), hexc('f2c230')][i], s=.9)]
    c = cam((0, 7.8, 25.5), (0, 8.0, -2), 40)
    return dict(items=items, cam=c, env=env(nightenv(), amb_sky=(.44, .52, .74)), ov=[tag('MEANWHILE', 150), st('STUCK', t, d * .7, bg=(40, 120, 220), size=140, y=1480)], cap_y=1690)

def s_achoo(t, d, G):
    sg = t / d
    if sg < .42:
        items = belfry(t, swing(t) * (1 - ease(sg / .3)))
        up = ease(sg / .3)
        items += nan_seat(t, .4, dict(mouth='smile', eyes='tired' if sg < .2 else 'open', larm=(1.0, .25), lprop=mug, rarm=(1.9, .35) if sg < .2 else (1.2, .7), hpitch=-.05))
        c = frame_cam([(-2.4, 0, 1.8), (2.8, 0, 1.8)], (0.0, 0.14, 1), fov=38, margin=1.1, height=6.4)
        return dict(items=items, cam=c, env=belenv(), ov=[tag('NAN LETS GO')], cap_y=1600)
    lt = t - d * .42; B = d * .30; f = lt < B; k = 0 if f else eout((lt - B) / .5)
    items = kitchen(t)
    items += character(M(T(0, 0, 2.6), Ry(.05)), dict(DAD0, hat=None), sneeze_face() if f else dict(mouth='open', eyes='closed', lean=.35, hpitch=.15, larm=(.6, .9), rarm=(.6, .9)), FT if f else t)
    for s, st_, x in ((-1, MUM0, -2.9), (1, GRANDAD | dict(glasses=None), 2.9)):
        items += character(M(T(x * (1 + .12 * k), .5 * math.sin(k * 3.1), 1.0 - 1.6 * k), Ry(-.6 * s), Rx(-.5 * k)), st_, dict(mouth='shock', eyes='wide', larm=(2.4, .4 + .4 * k), rarm=(2.4, .4 + .4 * k), lleg=-.6 * k, rleg=-.3 * k), FT)
    if not f:
        r = random.Random(1)
        for i in range(34):
            q = min(1.0, (lt - B) * r.uniform(1.0, 2.4)); a = r.uniform(-1.1, 1.1)
            items.append(ball(M(T(math.sin(a) * 4.6 * q, 4.1 + r.uniform(-2.2, 2.4) * q, 3.6 + 3.0 * q), S(.18 + .28 * q)), (.85, .95, 1), .4))
        items += [x for i in range(5) for x in [box(M(T((i - 2) * 1.5, 5.4 + 2.8 * k + i % 2, 1.5 - k), Rz(i + k * 4), S(.8, .1, .8)), WHITE)]]
    c = frame_cam([(-2.8, 0, 2), (2.8, 0, 2)], (0.0, 0.06, 1), fov=38, margin=1.1, height=6.4)
    ov = [tag('3 HOURS LATER')] if f else [tag('3 HOURS LATER'), st('ACHOO!', t, d * .42 + B, size=170, y=1480)]
    return dict(items=items, cam=c, env=ice(kenv()) if f else kenv(), ov=ov, cap_y=1690, shake=.35 * (1 - k) if not f else 0, flash=.3 * (1 - k) if not f else 0)

def s_end(t, d, G):
    sg = t / d
    items = town(FT, 24) + tower(8.5, -13, swing(t), .7)
    items += [box(M(T(0, 1.75, .6), S(7, .3, 1.8)), hexc('8a5a30')), box(M(T(0, 3.1, -.3), S(7, 1.4, .25)), hexc('8a5a30'))] + [box(M(T(x, .85, .6), S(.3, 1.7, 1.5)), hexc('333333')) for x in (-3, 3)]
    items += character(M(T(-1.7, -.2, 1.0), Ry(.1)), folk(1), dict(lleg=-1.5, rleg=-1.5, mouth='open', eyes='happy', rarm=(1.0, 0), rprop=chips(10 if sg < .5 else 8), larm=(.4, .2)), FT)
    k = ease((sg - .25) / .25)
    items += character(M(T(1.5, -.15, 1.0), Ry(-.12)), NAN0, dict(lleg=-1.5, rleg=-1.5, mouth='smile' if sg < .7 else 'grin', eyes='look' if sg < .5 else 'happy', look=(-1, 0), larm=(1.35, -.45) if .22 < sg < .55 else (1.9, -.2) if sg >= .55 else (.3, .1), lprop=one_chip if sg > .5 else None, rarm=(.4, .2), hyaw=-.45 if sg < .6 else 0), t)
    c = frame_cam([(-2.7, 0, .8), (2.7, 0, .8)], (0.0, 0.1, 1), fov=38, margin=1.08, height=6.0)
    ov = [clock('FROZEN  0:%02d' % int(50 - 45 * sg))]
    if sg > .72: ov += [st('THAT WAS NAN', t, d * .74, bg=(230, 90, 140), size=104, y=1440), tag('COUNT YOUR CHIPS', 1800, dark=True, size=50)]
    return dict(items=items, cam=c, env=ice(day_env()), ov=ov, cap_y=1640)

B = 'bong'
SHOTS = [
    dict(say="[drama] In this town, when the bell rings, [flat] everybody freezes. For one minute.", fn=s_hook, music=.6, sfx=lambda d, v: [(d * .36, B, 1.0), (d * .6, 'pop', .4)]),
    dict(say="[n] The barber froze mid haircut. [flat] It's a look.", fn=s_barber, music=.9, sfx=lambda d, v: [(.02, B, .35), (d * .62, 'snap', .5)]),
    dict(say="[n] The goalie had a whole minute to think about it. [flat] He still dived the wrong way.", fn=s_goal, music=1.0, sfx=lambda d, v: [(.02, B, .35), (d * .6, 'whoosh', .7), (d * .72, 'cheer', .5)]),
    dict(say="[n] And Dad always freezes mid sneeze. [flat] It's a long minute.", fn=s_sneeze, music=.7, sfx=lambda d, v: [(.02, B, .35)]),
    dict(say="[n] Me? I'm Rafi. [flat] I don't freeze. Nobody knows.", fn=s_me, music=.6, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .62, 'pop', .5)]),
    dict(say="[n] So I get one free minute. I fix Mr Hale's wig. [flat] Then I put it on the dog.", fn=s_wig, music=1.0, sfx=lambda d, v: [(d * .55, 'whoosh', .5), (d * .7, 'pop', .5)]),
    dict(say="[n] The weird thing is, somebody always nicks one of my chips. [flat] I blame the seagull.", fn=s_chips, music=.8, sfx=lambda d, v: [(d * .45, 'snap', .6), (d * .7, 'buzz', .3)]),
    dict(say="[drama] But on Christmas Eve, the bell rings, [flat] and it doesn't stop.", fn=s_stuck, music=.3, pad=.5, sfx=lambda d, v: [(.1 + i * .75, B, .6) for i in range(int(d / .75))]),
    dict(say="[up] Ten minutes. I eat every chocolate in the shop.", fn=s_choc, music=1.1, sfx=lambda d, v: [(.05, 'pop', .5), (d * .5, 'ding', .5)]),
    dict(say="[up] One hour. I win a snowball fight, against the whole town.", fn=s_snowball, music=1.1, sfx=lambda d, v: [(.1 + i * .3, 'thud', .4) for i in range(6)] + [(d * .45, 'cheer', .4)]),
    dict(say="[flat] Two hours. [sad] It's really quiet. Mum froze mid hug. [n] So I stand in it.", fn=s_hug, music=.22, pad=.7),
    dict(say="[n] So I climb the bell tower. Three hundred steps. [drama] And there's somebody up there.", fn=s_climb, music=.4, sfx=lambda d, v: [(.1 + i * .33, 'thud', .3) for i in range(int(d * .65 / .33))] + [(d * .72, 'boom', .5)]),
    dict(say="[flat] It's Nan. [n] Feet up. Cup of tea. [flat] Eating my chip.", fn=s_nan, music=.9, sfx=lambda d, v: [(.03, 'scratch', .5), (.1, B, .4), (d * .72, 'pop', .6)]),
    dict(say="[n] She doesn't freeze either. She's been ringing it for forty years. [flat] She's got nine grandkids. She just wanted a sit down.", fn=s_talk, music=.6, sfx=lambda d, v: [(d * .42, 'ding', .4), (d * .74, 'pop', .5)]),
    dict(say="[n] So we have a biscuit, and watch the snow. [flat] Santa's stuck over the bakery.", fn=s_santa, music=.8, sfx=lambda d, v: [(.05, 'snap', .4), (d * .56, 'whoosh', .5), (d * .7, 'pop', .5)]),
    dict(say="[n] Then she lets go of the rope. [up] And Dad finally sneezes.", fn=s_achoo, music=.5, pad=.9, sfx=lambda d, v: [(.1, B, .5), (d * .42 + d * .15, 'riser', .3), (d * .72, 'boom', .9), (d * .72, 'huss', .9)]),
    dict(say="[n] So if a bell rings in your town, and a chip goes missing, [flat] that was my nan.", fn=s_end, music=.8, pad=.9, sfx=lambda d, v: [(.05, B, .6), (d * .5, 'snap', .6), (d * .74, 'ding', .5)]),
]
