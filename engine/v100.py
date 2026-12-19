"""Short 100 — 'In this town, the houses get up and walk around at night.' Nan went to bed on Church Street and woke up in Blackpool; the postman's been chasing number nine since August; Mr Hale's house got clamped. Posy's (11) house has never moved, not once (Dad pushed it, tickled it, showed it a holiday brochure). Christmas Eve it snows and every house runs off somewhere warm: 400 people in pyjamas in an empty field, one man in the bath. Santa's got nine thousand presents and one chimney: Posy's. Four hundred people, one toilet. At midnight the floor goes crack; the house stands up for the first time ever, and underneath it there's an egg. It was never broken, it was keeping it warm. Crack: it's a bungalow. By morning every house has come back to see the baby. Nan's moved in already; it's just learnt to run. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog
from v17 import HALE
from v19 import pop
from v21 import GRANDAD, GARY
from lib4 import SANTA, goose
from v64 import tag, st, folk, day_env, bub
from v68 import sleigh
from v85 import nightenv
from v88 import POST, ROBE
from v90 import cosy
from v94 import lounge_

OUTFILE = 'Short 100 - The Houses Walk At Night.mp4'
HOOK = None
MUSIC = 'party'; BPM = 108; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1000; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'eleven': '11', 'number nine': 'number 9', 'Four hundred': '400', 'nine thousand': '9,000', 'one chimney': '1 chimney', 'One toilet': '1 toilet'}
HIGHLIGHT = ['houses', 'walk', 'night.', 'blackpool.', 'august.', 'clamped.', 'posy.', 'moved.', 'once.', 'brochure.', 'warm.', 'field.', 'bath.', 'chimney.', 'ours.', 'toilet.', 'crack.', 'up.', 'egg.', 'broken.', 'bungalow.', 'baby.', 'run.']

LEGC = hexc('f39a1e')
POSY = dict(skin=SKIN2, shirt=hexc('ff5a8a'), sleeve=hexc('ff5a8a'), pants=hexc('3a4a8a'), stripe=WHITE, hair=(hexc('2a1610'), 'curly'), scale=.84, seed=1001)
MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None)
PJ = [('8ab8ff', 'flat'), ('ffb0c8', 'long'), ('a0e0b0', 'curly'), ('ffe08a', 'bun'), ('c8a8f0', 'spiky')]
def pj(i, **k): return folk(i, shirt=hexc(PJ[i % 5][0]), sleeve=hexc(PJ[i % 5][0]), pants=hexc(PJ[i % 5][0]), stripe=WHITE, **k)
DADP = dict(ROBE)
UPARMS = dict(larm=(2.8, .3), rarm=(2.8, .3))
COLS = ['c8563e', '5f8fc0', 'e0b04a', '6aa86a', 'a878c8', 'd87a9a']

def wh(m, t, col='c8563e', leg=1.0, walk=0.0, eyes='open', mouth='flat', look=(0, 0), ph=0.0, snowy=True, lit=True, num=None, squash=0.0):
    """a house with legs, faces +z. leg 0 = sat on the ground, 1 = standing. ~5 wide, ~11 tall standing"""
    L = 3.2 * leg; a = t * 8 + ph; o = []; bob = .25 * abs(math.sin(a)) * walk
    c = hexc(col); dk = tuple(v * .62 for v in c); r = M(m, T(0, L + bob, 0), Rz(.05 * math.sin(a) * walk), S(1 + squash * .5, 1 - squash, 1))
    if leg > .05:
        for s in (-1, 1):
            g = M(m, T(1.3 * s, L + .3 + bob, 0), Rx(.75 * math.sin(a + (0 if s > 0 else math.pi)) * walk))
            o += [cyl(M(g, T(0, -L / 2, 0), S(.55, L, .55)), LEGC), box(M(g, T(0, -L - .05, .45), S(1.15, .4, 1.8)), LEGC, 0, .15)]
    o += [box(M(r, T(0, 2.6, 0), S(5.2, 5.2, 4)), c, 0, .06)]
    for s in (-1, 1): o += [box(M(r, T(1.5 * s, 6.1, 0), Rz(-.72 * s), S(4.1, .5, 4.7)), WHITE if snowy else dk, 0, .1)]
    o += [box(M(r, T(0, 5.5, 0), S(3.4, 1.3, 3.9)), c), box(M(r, T(0, 6.2, 0), S(1.6, 1.2, 3.8)), c), box(M(r, T(1.7, 7.0, -.8), S(.9, 2.2, .9)), dk, 0, .04), box(M(r, T(1.7, 8.15, -.8), S(1.1, .3, 1.1)), WHITE if snowy else dk)]
    for s in (-1, 1):
        x = 1.35 * s; y = 3.6
        o.append(box(M(r, T(x, y, 2.0), S(1.75, 1.75, .12)), WHITE, 0, .02))
        if eyes == 'closed': o += [box(M(r, T(x, y, 2.07), S(1.45, 1.45, .06)), dk, 0, 0), box(M(r, T(x, y - .25, 2.12), S(1.2, .14, .06)), BLACK, 0, 0)]
        elif eyes == 'happy': o += [box(M(r, T(x, y, 2.07), S(1.45, 1.45, .06)), (1, .88, .5), .8, 0)] + [box(M(r, T(x + q * .26, y, 2.13), Rz(-q * .7), S(.72, .17, .06)), BLACK, 0, 0) for q in (-1, 1)]
        else: o += [box(M(r, T(x, y, 2.07), S(1.45, 1.45, .06)), (1, .9, .58) if lit else (.75, .88, 1), .8 if lit else .2, 0), box(M(r, T(x + look[0] * .35, y + look[1] * .35, 2.13), S(.5, .6, .06) if eyes == 'open' else S(.32, .36, .06)), BLACK, 0, 0)]
    dh = 1.9 if mouth == 'flat' else 2.3
    o += [box(M(r, T(0, dh / 2, 2.02), S(1.3, dh, .12)), hexc('2f4f8f') if mouth == 'flat' else (.16, .05, .06), 0, .03)] + ([ball(M(r, T(.4, .95, 2.12), S(.18)), hexc('f2c230'), .3)] if mouth == 'flat' else [box(M(r, T(0, 2.1, 2.1), S(1.0, .28, .06)), WHITE, 0, 0)])
    if num: o += [ball(M(r, T(0, 2.45, 2.05), S(.1)), WHITE)]
    return o
def night(): return env(nightenv(), sun_col=(.66, .64, .84), amb_sky=(.52, .52, .68))
def field(t, n=40): return ground(hexc('e2e9f5')) + stars() + snow(t, (0, 0, 0), n, 18) + [ball(M(T(x, -6, -34), S(30, 16, 14)), hexc('c6d2ea')) for x in (-24, 2, 26)]
def rd(): return [box(M(T(0, .03, -1), S(120, .08, 9)), hexc('6a7080'), 0, 0)] + [box(M(T(i * 6 - 30, .09, -1), S(3, .03, .3)), (.95, .9, .5), .2, 0) for i in range(11)]
def moon(): return [ball(M(T(-11, 24, -48), S(7)), (1, .97, .8), 1)]

def s_hook(t, d, G):
    sg = t / d
    items = field(t, 30) + rd() + moon()
    for i, (x0, z, v) in enumerate(((-5.5, -2.6, 2.1), (4.2, -8.5, -1.7), (-1.5, -15, 2.0))):
        dr = 1 if v > 0 else -1
        items += wh(M(T(x0 + v * t, 0, z), Ry(dr * .75)), t, COLS[i], 1, 1, 'open', 'flat', (.6 * dr, 0), ph=i * 2)
    items += character(M(T(-4.6 + 1.6 * t, 0, 2.6), Ry(.9)), DADP, dict(walk=1, phase=t * 13, mouth='open', eyes='wide', rarm=(2.4, .2), larm=(1.4, .2)), t)
    c = frame_cam([(-4.0, 0, -1), (4.0, 0, -1)], (0, .1, 1), fov=42, margin=1.03, height=12)
    ov = [tag('IN THIS TOWN', 230)] + ([st('THE HOUSES WALK', t, d * .3, size=110, y=1460)] if sg > .3 else [])
    return dict(items=items, cam=c, env=night(), ov=ov, cap_y=1660)
def s_nan(t, d, G):
    sg = t / d; b = sg > .52
    if not b:
        items = field(t, 24) + wh(T(0, 0, -3), t, 'd87a9a', 0, 0, 'closed') + character(M(T(2.4, 0, 1.4), Ry(-.2)), NAN0, dict(mouth='smile', eyes='happy', rarm=(2.5 + .3 * math.sin(t * 10), .3), larm=(.2, .1)), t)
        for i in range(3): items += []
        return dict(items=items, cam=frame_cam([(-2.8, 0, 0), (3.2, 0, 0)], (0, .06, 1), fov=38, margin=1.06, height=8.6), env=night(), ov=[tag('CHURCH STREET, 9PM', 240)], cap_y=1600)
    items = ground(hexc('eed9a0')) + [box(M(T(0, .1, -24), S(200, .4, 34)), hexc('2f8fc8'), .1, 0)] + [box(M(T(0, .34, -8 - k * 4 + .5 * math.sin(t * 2 + k)), S(60, .1, .5)), WHITE, .2, 0) for k in range(4)]
    items += wh(M(T(-.9, 0, -3), Ry(.1)), t, 'd87a9a', 1, 0, 'happy', 'open', snowy=False, lit=False)
    items += [box(M(T(-.9 + s * 1.7, 9.9 - .15, -.4), S(.01)), WHITE) for s in (1,)] + goose(M(T(-3.4, 0, 1.6), Ry(.6), S(.75)), t)
    items += character(M(T(2.0, 0, 1.6), Ry(-.1)), dict(NAN0, shirt=hexc('ffc8dc'), sleeve=hexc('ffc8dc'), pants=hexc('ffc8dc')), dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.3, -.2), rprop=lambda h: [cyl(M(h, T(0, -.1, .5), Rx(math.pi / 2), S(.6, .7, .6)), WHITE)]), t)
    c = frame_cam([(-3.6, 0, 0), (3.2, 0, 0)], (0, .05, 1), fov=40, margin=1.04, height=11.5)
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 3, 0), shadow_size=24), ov=[st('BLACKPOOL', t, d * .56, bg=(30, 120, 210), size=140, y=250)], cap_y=1640, flash=.3 * max(0, 1 - (t - d * .52) * 7))
def s_post(t, d, G):
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + rd() + snow(t, (0, 0, 0), 14, 18)
    x = .35 * math.sin(t * 1.4)
    items += wh(M(T(2.5 + x, 0, -3.4), Ry(.7)), t, '5f8fc0', 1, 1, 'open', 'open', (-.8, 0))
    items += [cyl(M(T(2.5 + x + 1.6, 8.8 - 3.1 + 3.6, -1.6), S(.02)), WHITE)]
    items += character(M(T(-2.3, 0, 1.2), Ry(.55)), POST, dict(walk=1, phase=t * 15, mouth='pant', eyes='tired', sweat=True, rarm=(1.7, .1), larm=(1.2, .1), rprop=lambda h: [box(M(h, T(0, 0, .6), S(1.2, .8, 1.0)), hexc('c89a5a'), 0, .05), box(M(h, T(0, 0, .6), S(.2, .83, 1.03)), hexc('e8d0a0'))]), t)
    r = random.Random(3)
    items += [box(M(T(-3.6 - (t * 5 + i * 2.2) % 9 + 8, .3, 2.6 + i % 2), Ry(i), S(.9, .6, .7)), hexc('c89a5a'), 0, .05) for i in range(3)]
    c = frame_cam([(-3.4, 0, 0), (4.2, 0, 0)], (0, .06, 1), fov=40, margin=1.02, height=11.5)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('POSTMAN VS NUMBER 9', 240)] + ([st('DAY 127', t, d * .62, bg=(212, 42, 42), size=140, y=1450)] if t / d > .62 else []), cap_y=1650)
def s_hale(t, d, G):
    sg = t / d; b = sg > .5; j = .12 * math.sin(t * 16)
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + [box(M(T(0, .04, .9 + k * .5), S(60, .06, .22)), (1, .85, .1), .3, 0) for k in (0, 1)]
    items += wh(M(T(-1.3 + j * (1 if b else 0), 0, -2.2), Ry(.12)), t, 'e0b04a', 1, 0, 'small', 'flat', (0, -1))
    if b: items += [cyl(M(T(-2.55, 1.5, -2.0), Rx(math.pi / 2), S(1.9, .9, 1.9)), (1, .82, .05), .2), cyl(M(T(-2.55, 1.5, -1.95), Rx(math.pi / 2), S(1.0, 1.0, 1.0)), BLACK), box(M(T(-2.55, 2.6, -1.7), S(.5, 1.3, .5)), (1, .82, .05), .2)]
    items += character(M(T(2.3, 0, 1.0), Ry(-.25)), dict(HALE, glasses=None, shirt=hexc('a03a4a'), sleeve=hexc('a03a4a'), pants=hexc('c8c8d8')), dict(mouth='open' if not b else 'sad', eyes='wide' if not b else 'tired', larm=(2.3, .4) if not b else (.2, .1), rarm=(2.3, .4) if not b else (1.2, -.2), rprop=None if not b else lambda h: [box(M(h, T(0, 0, .4), Rx(-.9), S(.9, 1.2, .06)), (1, .9, .3), .2, 0)]), t)
    c = frame_cam([(-4.2, 0, 0), (3.4, 0, 0)], (0, .06, 1), fov=40, margin=1.02, height=11)
    return dict(items=items, cam=c, env=day_env(), ov=[st('CLAMPED', t, d * .56, bg=(230, 160, 0), size=150, y=240)] if sg > .56 else [tag("MR HALE'S HOUSE", 240)], cap_y=1650)

OUR = '6aa86a'
def s_me(t, d, G):
    sg = t / d; b = sg > .5
    items = field(t, 18)[:-3] + wh(T(0, 0, -3.4), t, OUR, 0, 0, 'closed')
    items += character(M(T(0 if not b else 2.2, 0, 2.0), Ry(0 if not b else -.15)), POSY, dict(mouth='smile' if not b else 'flat', eyes='open', larm=(.2, .1) if not b else (.5, .9), rarm=(.2, .1) if not b else (.5, .9)), t)
    if b: items += []
    c = frame_cam([(-2.8, 0, 0), (2.8, 0, 0)], (0, .07, 1), fov=lerp(40, 37, ease(sg)), margin=1.05, height=8.8)
    z = [bub(c, (1.9, 5.6, -1.4), 'Zzz', 'think', 80)] if b else []
    return dict(items=items, cam=c, env=day_env(), ov=[tag('POSY, 11', 240)] + z + ([st('STEPS: 0', t, d * .6, bg=(90, 96, 108), size=140, y=1450)] if sg > .6 else []), cap_y=1650)
def s_tried(t, d, G):
    sg = t / d; n = 0 if sg < .46 else 1 if sg < .68 else 2
    items = field(t, 14)[:-3] + wh(T(.6, 0, -3.0), t, OUR, 0, 0, 'closed' if n < 2 or sg < .86 else 'small', look=(-.8, -.6), squash=.02 * math.sin(t * 12) if n == 1 else 0)
    if n == 0: items += character(M(T(-3.0, 0, -.6 - 1.2), Ry(math.pi / 2 - .35)), DADP, dict(lean=.5, lleg=.6 * math.sin(t * 9), rleg=-.6 * math.sin(t * 9), larm=(1.7, 0), rarm=(1.7, 0), mouth='pant', eyes='closed', sweat=True, hyaw=-.7), t); tx = 'PUSH'
    elif n == 1: items += character(M(T(-1.7, 0, .6), Ry(.9)), DADP, dict(mouth='grin', eyes='happy', hyaw=-.5, rarm=(1.6 + .3 * math.sin(t * 22), .1), larm=(.3, .2), rprop=lambda h: [box(M(h, T(0, -.2, .9), Rx(.2), S(.5, .12, 2.0)), hexc('ff5ad0'), .2, .05)]), t); tx = 'TICKLE'
    else:
        def br(h): return [box(M(h, T(-.7, .1, .7), Rx(-.15), S(2.6, 1.9, .1)), (.2, .7, 1), .4, .02), box(M(h, T(-.7, -.45, .77), Rx(-.15), S(2.5, .7, .06)), hexc('f2dc9a'), .3, 0), ball(M(h, T(0, .6, .8), S(.5, .5, .1)), (1, .85, .2), .8), box(M(h, T(-1.4, .05, .82), S(.14, .9, .05)), hexc('8a5a2b')), ball(M(h, T(-1.4, .5, .82), S(1.0, .45, .1)), hexc('2f9f4a'))]
        items += character(M(T(-1.6, 0, 1.4), Ry(.15)), DADP, dict(mouth='grin', eyes='wide', hyaw=.3, rarm=(.85, -.15), larm=(2.2, .5), rprop=br), t); tx = 'BROCHURE'
    items += character(M(T(3.2, 0, 1.2), Ry(-.35)), POSY, dict(mouth='flat', eyes='tired', hyaw=-.3, larm=(1.1, -.55), rarm=(1.1, -.55)), t)
    c = frame_cam([(-3.6, 0, 0), (3.6, 0, 0)], (0, .07, 1), fov=40, margin=1.03, height=8.8)
    return dict(items=items, cam=c, env=day_env(), ov=[(ui.label_tag(tx + ': FAILED', bg=(20, 20, 30), fg=(255, 90, 80), size=64), 540, 240)], cap_y=1600)
def s_run(t, d, G):
    sg = t / d
    items = field(t * 2, 70) + [box(M(T(0, .03, 0), S(5, .06, 120)), hexc('b8c4dc'), 0, 0)]
    for i, (x, z0) in enumerate(((-2.8, -3), (2.8, -6), (-4.8, -11), (.4, -13), (5, -16), (-1.8, -21))):
        zz = z0 - 5.0 * t * (1 + .1 * i % 3) * .55
        items += wh(M(T(x * .9 + .2 * math.sin(t * 3 + i), 0, zz), Ry(math.pi + .55 * (1 if x < 0 else -1) * 0 + .0)), t, COLS[i], 1, 1.2, ph=i * 1.4)
    for i, x in enumerate((-3.4, 3.4)): items += character(M(T(x, 0, 5.2), Ry(math.pi - .75 * x / 3.4)), [DADP, pj(6)][i], dict(UPARMS, mouth='open', eyes='wide', hyaw=-.5 if x < 0 else .5), t)
    c = cam((0, 10.5, 19.5), (0, 4.4, -4), 46)
    return dict(items=items, cam=c, env=night(), ov=[tag('CHRISTMAS EVE', 230)] + ([st('GONE SOUTH', t, d * .62, bg=(30, 120, 210), size=130, y=1470)] if sg > .62 else []), cap_y=1660, shake=.08)
def s_field(t, d, G):
    sg = t / d; b = sg > .62
    items = field(t, 40)
    if not b:
        for i in range(11):
            x = (i % 4 - 1.5) * 2.2 + (.9 if i // 4 % 2 else 0); z = 1.6 - (i // 4) * 3
            items += character(M(T(x + .04 * math.sin(t * 40 + i), 0, z), Ry(-.06 * x)), pj(i, hat=('beanie', hexc(COLS[i % 6]))) if i % 3 == 0 else pj(i), dict(mouth=['sad', 'flat', 'shock'][i % 3], eyes=['tired', 'wide', 'open'][i % 3], larm=(1.1, -.5), rarm=(1.1, -.5)), t)
        c = frame_cam([(-4.0, 0, 0), (4.0, 0, 0)], (0, .28, 1), fov=40, margin=1.04, height=7)
        return dict(items=items, cam=c, env=night(), ov=[tag('THE TOWN', 260)], cap_y=1600)
    bt = M(T(0, 0, .5))
    items += [box(M(bt, T(0, 1.5, .0), S(5.4, 2.2, 3.0)), WHITE, 0, .4), box(M(bt, T(0, 2.5, 0), S(4.8, .3, 2.4)), hexc('a8dcf2'), .2, .1)] + [cyl(M(bt, T(s * 2, .3, 1), S(.4, .6, .4)), hexc('e8b93a'), .2) for s in (-1, 1)]
    items += [ball(M(bt, T(-1.8 + i * .6, 2.7 + .08 * math.sin(t * 3 + i), .75 - .5 * (i % 2)), S(.9)), (.97, .99, 1), .2) for i in range(7)]
    items += character(M(bt, T(-.3, .9, -.3), Ry(.1)), dict(GARY, shirt=GARY['skin'], sleeve=None, stripe=None, hat=('headband', hexc('ff8ab0'))), dict(mouth='flat', eyes='wide', larm=(.7, .9), rarm=(2.1, .4), rprop=lambda h: [cyl(M(h, T(0, -.2, .1), S(.16, 2.2, .16)), hexc('c8a070')), box(M(h, T(0, -1.3, .1), S(.6, .8, .4)), WHITE, 0, .1)]), t)
    items += [x for x in (ball(M(bt, T(1.9, 3.0, .4), S(.8, .6, .8)), (1, .85, .1), .2), ball(M(bt, T(2.0, 3.5, .5), S(.5)), (1, .85, .1), .2), box(M(bt, T(2.1, 3.45, .8), S(.3, .12, .3)), LEGC))]
    return dict(items=items, cam=frame_cam([(-2.8, 0, .5), (2.8, 0, .5)], (0, .12, 1), fov=lerp(40, 36, (sg - .62) / .38), margin=1.05, height=6.6), env=night(), ov=[], cap_y=1560)
def sack(h): return [ball(M(h, T(0, .4, -.3), S(2.2, 2.4, 2.0)), hexc('8a5a34'))]
def s_santa(t, d, G):
    sg = t / d; b = sg > .46
    items = field(t, 40)
    if not b:
        items += sleigh(M(T(2.0, 0, -2.4), Ry(-.25))) + character(M(T(-.8, 0, 1.4), Ry(.1)), SANTA, dict(mouth='open', talk=1, eyes='wide', larm=(.6, .9), rarm=(.6, .9), hyaw=.5 * math.sin(t * 3)), t)
        c = frame_cam([(-2.6, 0, .6), (3.0, 0, .6)], (0, .08, 1), fov=40, margin=1.06, height=8.4)
        return dict(items=items, cam=c, env=night(), ov=[bub(c, (-.8, 6.6, 1.4), "WHERE'S THE TOWN?", 'say', 72, t=t, t0=.1)], cap_y=1600)
    k = (sg - .46) / .54
    items += wh(T(0, 0, -6), t, OUR, 0, 0, 'closed') + [box(M(T(1.7, 9.1 + i * 1.1 + (t * .8 % 1.1), -6.8), S(.7 + .3 * i)), (.85, .87, .95), .2, .2) for i in range(3)]
    items += character(M(T(-3.1, 0, 1), Ry(2.6)), SANTA, dict(mouth='smile', rarm=(1.9, .3), larm=(.2, .1), hyaw=.4), t) + character(M(T(2.7, 0, 1.2), Ry(-.1)), POSY, dict(mouth='shock', eyes='wide', larm=(1.6, -.4), rarm=(1.6, -.4)), t)
    c = frame_cam([(-3.4, 0, -1), (3.4, 0, -1)], (0, .06, 1), fov=lerp(42, 37, ease(k)), margin=1.05, height=9.6)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 6, 1), (1, .8, .45), 16)]), ov=[st('1 CHIMNEY', t, d * .52, bg=(46, 139, 58), size=140, y=250)], cap_y=1640)
def s_ours(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t)
    if not b:
        items += couch(0, -2.6, hexc('3f6fb5'))
        for i in range(15):
            r = i // 5; x = (i % 5 - 2) * 1.9 + (.5 if r % 2 else 0)
            items += character(M(T(x, (0, 2.0, 4.6)[r], (1.6, -2.4, -4.6)[r]), Ry(-.05 * x)), SANTA if i == 12 else DADP if i == 2 else pj(i), dict(mouth=['grin', 'flat', 'open'][i % 3], eyes=['happy', 'tired', 'wide'][i % 3], larm=(.1, .0), rarm=(.1, .0), hroll=.08 * math.sin(t * 5 + i)), t)
        c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .12, 1), fov=40, margin=1.03, height=9.4)
        return dict(items=items, cam=c, env=cosy(t), ov=[tag('OUR HOUSE: 400 PEOPLE', 220)], cap_y=1620)
    items += [box(M(T(2.6, 3.4, -2.2), S(3.6, 6.8, .3)), WHITE, 0, .05), box(M(T(2.6, 5.4, -2.0), S(1.8, .9, .08)), hexc('2f7de0'), .3, .02)]
    items += [cyl(M(T(2.6, 5.4, -1.95), S(.01)), WHITE)]
    for i in range(6):
        w = math.sin(t * 12 + i * 1.3)
        items += character(M(T(2.5 - i * 1.35, .1 * abs(w), -.4 + i * .5), Ry(.5), Rz(.05 * w)), SANTA if i == 1 else pj(i + 3), dict(lleg=.2 * w, rleg=-.2 * w, mouth='sad' if i % 2 else 'flat', eyes='wide', hyaw=-.35, larm=(.55, -.5), rarm=(.55, -.5), sweat=True), t)
    c = frame_cam([(-3.6, 0, 1), (4.0, 0, 1)], (0, .1, 1), fov=40, margin=1.02, height=7.6)
    return dict(items=items, cam=c, env=cosy(t), ov=[(ui.label_tag('TOILET QUEUE: 399', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 250)], cap_y=1600)
def s_crack(t, d, G):
    sg = t / d; b = sg > .62
    items = lounge_(t)
    for i, (x, z, s) in enumerate(((-2.6, -.6, DADP), (2.6, -.6, MUM0), (-1.2, -2.6, GD), (1.3, -2.6, SANTA), (0, 1.2, POSY))):
        items += character(M(T(x, .25 * abs(math.sin(t * 14 + i)) if b else 0, z), Ry(-.05 * x)), s, dict(mouth='flat' if not b else 'shock', eyes='open' if not b else 'wide', look=(0, -1), hpitch=.1 if not b else .25, larm=(.2, .1) if not b else (1.2, .6), rarm=(.2, .1) if not b else (1.2, .6)), t)
    if b:
        r = random.Random(5)
        p = [(-4.5, 3.6)]
        for i in range(9): p.append((p[-1][0] + 1.0, 3.2 + r.uniform(-.6, .6)))
        for (x0, z0), (x1, z1) in zip(p, p[1:]): items.append(box(M(T((x0 + x1) / 2, .1, (z0 + z1) / 2), Ry(-math.atan2(z1 - z0, x1 - x0)), S(math.hypot(x1 - x0, z1 - z0) + .1, .06, .24)), (1, .8, .3), 1, 0))
    c = frame_cam([(-3.4, 0, 1), (3.4, 0, 1)], (0, .3, 1), fov=lerp(40, 36, sg), margin=1.05, height=6.6)
    return dict(items=items, cam=c, env=cosy(t), ov=[(ui.label_tag('00:00', bg=(20, 20, 30), fg=(255, 90, 60), size=84), 540, 250)] + ([st('CRACK', t, d * .64, size=180, y=1440)] if b else []), cap_y=1640, shake=.14 if b else 0)

def egg(m, crack=0, glow=.15): 
    o = [ball(M(m, T(0, 1.5, 0), S(2.5, 3.2, 2.5)), hexc('fff2d8'), glow)] + [ball(M(m, T(x, y, z), S(.5, .5, .14)), hexc('6aa86a'), .1) for x, y, z in ((-.6, 2.0, 1.02), (.65, 1.1, 1.08), (.2, 2.4, .95))]
    if crack:
        pts = [(-1.0, 1.75), (-.6, 1.4), (-.2, 1.8), (.2, 1.35), (.6, 1.75), (1.0, 1.4)]
        o += [box(M(m, T((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 1.2 - .35 * abs((a[0] + b[0]) / 2) ** 2), Rz(math.atan2(b[1] - a[1], b[0] - a[0])), S(.62, .11, .12)), (.25, .15, .1), 0, 0) for a, b in zip(pts, pts[1:])]
    return o
def straw(): return [box(M(T(1.9 * math.cos(i * .63) * (1 + .1 * (i % 3)), .25, 1.9 * math.sin(i * .63)), Ry(-i * .63 + 1.5), Rz(.2 * (i % 3 - 1)), S(1.9, .35, .6)), hexc('e0b84a'), .05, .15) for i in range(10)]
def genv(k=1): return env(night(), lights=[((0, 2.5, 3), (1.2 * k, .85 * k, .4 * k), 15)])
def at(m, its): return [(i[0], M(m, i[1])) + tuple(i[2:]) for i in its]
def s_stand(t, d, G):
    sg = t / d; k = ease((sg - .04) / .3); b = sg > .66; L = k * 1.25
    items = field(t, 40) + wh(T(0, 0, -3.2), t, OUR, L, 0, 'closed' if sg < .1 else 'open', 'flat', (0, -1) if sg > .5 else (0, 0))
    items += at(T(0, 0, -2.6), straw() + egg(T(0, .25, 0), 0, .45))
    for i, (x, z, s) in enumerate(((-3.8, 1.2, DADP), (3.8, 1.2, SANTA), (-2.6, 3.0, POSY), (2.8, 3.0, pj(3)))):
        if b and i == 3: continue
        if b and i == 2: x, z = -2.5, -.6
        items += character(M(T(x, 0, z), Ry(math.pi + (.95 if x > 0 else -.95))), s, dict(mouth='shock', eyes='wide', hpitch=-.3 if sg < .5 else .1, hyaw=.5 if x > 0 else -.5, larm=(.5, .25) if not b else (.1, .05), rarm=(.5, .25) if not b else (.1, .05)), t)
    if not b: c = frame_cam([(-3.8, 0, 0), (3.8, 0, 0)], (0, .07, 1), fov=42, margin=1.04, height=13.5)
    else: c = frame_cam([(-2.4, 0, -2), (2.4, 0, -2)], (0, .12, 1), fov=lerp(40, 35, ease((sg - .66) / .34)), margin=1.12, height=6.6)
    return dict(items=items, cam=c, env=genv(1.2), ov=[st('AN EGG', t, d * .86, bg=(240, 160, 20), size=170, y=250)] if sg > .86 else [st('IT STOOD UP', t, d * .3, size=130, y=230)] if .3 < sg < .62 else [], cap_y=1600, shake=.15 if sg < .34 else 0)
def s_warm(t, d, G):
    sg = t / d; k = ease((sg - .35) / .4)
    items = field(t, 30) + straw() + egg(T(0, .25, 0), 0, .5)
    items += wh(M(T(0, 2.4, -3.6), Rx(.32 * k + .1)), t, OUR, 0, 0, 'open' if sg < .55 else 'happy', 'flat', (0, -1)) + [cyl(M(T(s * 1.5, 1.4, -4), S(.6, 3.4, .6)), LEGC) for s in (-1, 1)] + [box(M(T(s * 1.5, .2, -3.4), S(1.2, .4, 1.8)), LEGC, 0, .15) for s in (-1, 1)]
    items += character(M(T(-2.5, 0, .9), Ry(.45)), POSY, dict(mouth='smile', eyes='wide' if sg < .5 else 'happy', hyaw=.15, hpitch=.05, larm=(.3, .1), rarm=(.3, .1)), t)
    c = frame_cam([(-3.2, 0, 0), (2.9, 0, 0)], (0, .07, 1), fov=lerp(41, 37, ease(sg)), margin=1.04, height=10.4)
    return dict(items=items, cam=c, env=genv(1.1), ov=[], cap_y=1560)
def baby(m, t, **k): return wh(M(m, S(.46)), t, '6ad08a', **k)
def s_hatch(t, d, G):
    sg = t / d; b = sg > .42
    items = field(t, 30) + straw()
    if not b: items += egg(M(T(0, .25, 0), Rz(.12 * math.sin(t * 30))), 1, .5)
    else:
        h = .5 * abs(math.sin(t * 7)); items += baby(T(0, .5 + h, 0), t, leg=.8, walk=.3, eyes='happy', mouth='open')
        for i in range(7):
            q = min(1, (t - d * .42) / .7); a = i * .9; items.append(box(M(T(math.cos(a) * (1 + 2.0 * q), .4 + 5 * q * (1 - q) + .1, 1.2 + math.sin(a) * 1.2 * q), Rz(a + q * 5), S(.8, .6, .12)), hexc('fff2d8'), .3, .05))
        items += [ball(M(T(0, 4.5, 0), S(.01)), WHITE)]
    for i, (x, z, s) in enumerate(((-2.5, -2.6, DADP), (2.4, -2.6, SANTA), (-3.1, .5, POSY), (3.1, .4, NAN0))):
        items += character(M(T(x, .35 * abs(math.sin(t * 9 + i)) if b else 0, z), Ry(-.16 * x)), s, dict(mouth='shock' if not b else 'grin', eyes='wide' if not b else 'happy', tear=b and i == 1, look=(-x, -1), hyaw=-.12 * x, larm=((2.7, .3) if b else (.6, .3)) if i != 3 else (.1, .05), rarm=((2.7, .3) if b else (.6, .3)) if i != 2 else (.1, .05)), t)
    c = frame_cam([(-3.7, 0, 0), (3.7, 0, 0)], (0, .1, 1), fov=40, margin=1.02, height=7.4)
    return dict(items=items, cam=c, env=genv(1.3), ov=[st("IT'S A BUNGALOW", t, d * .56, bg=(46, 139, 58), size=120, y=250)] if sg > .56 else [], cap_y=1560, flash=.6 * max(0, 1 - (t - d * .42) * 5) if b else 0, shake=.08 if not b else 0)
def s_morning(t, d, G):
    sg = t / d; items = ground(hexc('e8eef8')) + snow(t, (0, 0, 0), 24, 18) + at(T(0, 0, 1.4), straw() + baby(T(0, .4 + .25 * abs(math.sin(t * 6)), 0), t, leg=.6, eyes='happy', mouth='open'))
    k = ease(sg / .4)
    for i, (x, z) in enumerate(((-4.2, -5), (4.2, -5), (0, -8), (-7.2, -11), (7.2, -11), (-2.8, -15), (3.0, -15))):
        zz = z - 14 * (1 - min(1, k * 1.3)) * (.5 if i == 2 else 1); w = 1 if k < .75 else 0
        items += wh(M(T(x, 0, zz), Ry(-.07 * x)), t, OUR if i == 2 else COLS[(i * 2 + i // 3) % 6], 1, w, 'open' if w else 'happy', 'flat' if w else 'open', (-x * .1, -1), ph=i)
    for i, (x, s) in enumerate(((-3.0, POSY), (3.0, DADP))): items += character(M(T(x, 0, 2.6), Ry(-.15 * x)), s, dict(mouth='grin', eyes='happy', rarm=(.4, .1), larm=(.4, .1)), t)
    c = frame_cam([(-4.4, 0, -1), (4.4, 0, -1)], (0, .2, 1), fov=42, margin=1.02, height=12)
    return dict(items=items, cam=c, env=day_env(), ov=[bub(c, (0, 10.5, -5), 'AWWW', 'say', 120, t=t, t0=d * .6)] if sg > .6 else [tag('CHRISTMAS DAY', 230)], cap_y=1600)
def s_end(t, d, G):
    sg = t / d; b = sg > .42
    if not b:
        items = field(t, 18)[:-3] + wh(M(T(.3, 0, -1.6), S(.8)), t, '6ad08a', 0, 0, 'happy', 'open')
        items += character(M(T(-2.4, 0, 1.5), Ry(.2)), NAN0, dict(mouth='grin', eyes='happy', larm=(.2, .1), rarm=(2.5 + .3 * math.sin(t * 10), .3)), t) + [box(M(T(2.6, .7, 1.4), S(1.6, 1.3, .8)), hexc('8a4a2a'), 0, .1), box(M(T(2.6, 1.5, 1.4), S(.5, .3, .2)), BLACK), cyl(M(T(2.7, 2.1, 1.4), S(1.0, 1.0, 1.0)), hexc('d87a4a')), ball(M(T(2.7, 3.0, 1.4), S(1.4)), hexc('3a9a4a'))]
        return dict(items=items, cam=frame_cam([(-3.0, 0, 0), (3.2, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=7.8), env=day_env(), ov=[tag("NAN'S NEW HOUSE", 240)], cap_y=1600)
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + rd() + snow(t, (0, 0, 0), 14, 18)
    x = .6 * math.sin(t * 2); m = M(T(1.2 + x, 0, -1.4), Ry(.45), S(.8))
    items += wh(m, t * 1.6, '6ad08a', .8, 1.2, 'happy', 'open')
    items += character(M(m, T(-.2, 6.2 + .3 * abs(math.sin(t * 13)), .6)), NAN0, dict(UPARMS, mouth='shock', eyes='wide', hroll=.12 * math.sin(t * 12)), t)
    items += character(M(T(-2.8, 0, 2.4), Ry(.6)), POSY, dict(walk=1, phase=t * 15, mouth='grin', eyes='happy', rarm=(1.9, .2), larm=(1.2, .2)), t)
    c = frame_cam([(-3.6, 0, 0), (3.8, 0, 0)], (0, .07, 1), fov=40, margin=1.02, height=11.8)
    return dict(items=items, cam=c, env=day_env(), ov=[st('IT CAN RUN', t, d * .5, size=130, y=230)] * (sg > .5) + [tag('WHERE WOULD YOUR HOUSE GO?', 1790, dark=True, size=52)], cap_y=1620, shake=.05)

TH = lambda d, n=6, a=0.0, g=.35: [(a + i * .39, 'thud', g) for i in range(n) if a + i * .39 < d]
SHOTS = [
    dict(say="[drama] In this town, the houses get up, and walk around at night.", fn=s_hook, music=.8, sfx=lambda d, v: TH(d, 12) + [(d * .3, 'boom', .5)]),
    dict(say="[n] Nan went to bed on Church Street. [flat] She woke up in Blackpool.", fn=s_nan, music=.9, sfx=lambda d, v: [(d * .52, 'whoosh', .6), (d * .56, 'ding', .5)]),
    dict(say="[n] The postman's been chasing number nine, [flat] since August.", fn=s_post, music=1.0, sfx=lambda d, v: TH(d, 10, 0, .25) + [(d * .62, 'buzz', .4)]),
    dict(say="[n] And Mr Hale's house, [flat] got clamped.", fn=s_hale, music=.8, pad=.5, sfx=lambda d, v: [(d * .5, 'door', .8), (d * .56, 'sad_trombone', .3)]),
    dict(say="[n] Me? I'm Posy. I'm eleven. [flat] And our house has never moved. Not once.", fn=s_me, music=.6, sfx=lambda d, v: [(d * .6, 'power_down', .3)]),
    dict(say="[n] Dad tried everything. He pushed it. He tickled it. [flat] He showed it a holiday brochure.", fn=s_tried, music=.8, sfx=lambda d, v: [(d * .46, 'pop', .4), (d * .68, 'whoosh', .4)]),
    dict(say="[drama] Then it's Christmas Eve. It starts snowing. [fast] And every house in town runs off, somewhere warm.", fn=s_run, music=1.2, sfx=lambda d, v: TH(d, 16, .1, .5) + [(.1, 'whoosh', .6)]),
    dict(say="[n] Four hundred people in their pyjamas, in an empty field. [flat] One man was in the bath.", fn=s_field, music=.3, pad=.6, sfx=lambda d, v: [(d * .62, 'pop', .6)]),
    dict(say="[n] Santa's got nine thousand presents, [drama] and one chimney. [flat] Ours.", fn=s_santa, music=.6, sfx=lambda d, v: [(.05, 'ding', .4), (d * .52, 'boom', .5)]),
    dict(say="[up] So everyone came to ours. [n] Four hundred people. [flat] One toilet.", fn=s_ours, music=1.0, sfx=lambda d, v: [(.05, 'cheer', .5), (d * .5, 'buzz', .4)]),
    dict(say="[drama] And at midnight, the floor goes, [flat] crack.", fn=s_crack, music=.2, pad=.5, sfx=lambda d, v: [(.1, 'bong', .6), (d * .62, 'snap', 1.0), (d * .64, 'boom', .7)]),
    dict(say="[hype] And the whole house stands up! [n] First time ever. [drama] And underneath it, there's an egg.", fn=s_stand, music=.5, pad=.5, sfx=lambda d, v: [(.05, 'riser', .5), (d * .3, 'thud', .9), (d * .86, 'ding', .7)]),
    dict(say="[n] It was never broken. [sad] It was keeping it warm.", fn=s_warm, music=.35, pad=.8),
    dict(say="[fast] Then it hatches. [up] It's a bungalow!", fn=s_hatch, music=.8, pad=.6, sfx=lambda d, v: [(.1, 'snap', .7), (.4, 'snap', .7), (d * .42, 'pop', 1.0), (d * .5, 'cheer', .8)]),
    dict(say="[n] And by morning, every house was back. [up] They'd all come to see the baby.", fn=s_morning, music=.9, pad=.45, sfx=lambda d, v: TH(d * .35, 8, 0, .4) + [(d * .6, 'cheer', .4)]),
    dict(say="[n] Nan's moved in already. [flat] It's just learnt to run.", fn=s_end, music=1.2, pad=1.2, sfx=lambda d, v: [(d * .42, 'whoosh', .6)] + TH(d, 12, d * .45, .5)),
]
