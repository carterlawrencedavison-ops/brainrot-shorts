"""Short 96 — Film star interview clip trend ('everybody's talking about the big film', obsessed with something nobody else cares about). Grandad's doing the press interviews. About the bins. Christmas Day's a Friday, so collection day moves to Saturday. The whole street's watching which one he puts out, then they copy him. YOU CHOOSE: A the red bin (twelve houses copied him; it was blue) / B the blue bin (the lorry stops, crowd goes wild, he's signing bins). Then Nan asks, 'did you do the food one?' There's going to be a sequel. 'And,' loops into 'everybody's talking about the big film.' ~32s loop."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, dog
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kenv

OUTFILE = 'Short 96 - Grandad Film Star Bins.mp4'
HOOK = None
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 964; HANDHELD = True; GRADE = True
CAP_FIX = {'twelve houses': '12 houses'}
HIGHLIGHT = ['the big film.', 'big film.', 'the bins.', 'bins.', 'saturday.', 'copy him.', 'a,', 'b,', 'blue.', 'the food one?', 'a sequel.', 'bins.', 'red bin.', 'blue bin.']

GD = GRANDAD | dict(glasses=None)
STAR = dict(GD, shirt=WHITE, sleeve=hexc('1a1c26'), jacket=hexc('1a1c26'), tie=hexc('1a1c26'), pants=hexc('1a1c26'))
SHADES = dict(STAR, glasses=hexc('101014'))
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
PRESS = dict(skin=SKIN3, shirt=hexc('ff5a8a'), sleeve=hexc('ff5a8a'), pants=hexc('2b2f3a'), hair=(hexc('1a1210'), 'long'), seed=965)
BLUE = hexc('2f7de0'); REDB = hexc('d8343c'); GREEN = hexc('2f9a4a'); BLACKB = hexc('33363f'); BROWN = hexc('7a4a26')
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))
def mic(h0): h = UP(h0); return [cyl(M(h, T(0, .25, .1), S(.22, 1.0, .22)), BLACK), ball(M(h, T(0, .9, .1), S(.5)), hexc('555a66')), box(M(h, T(0, .5, .1), S(.5, .35, .5)), hexc('d42a2a'), .2, .03)]

def wbin(m, col, s=1.0, lid=0.0):
    dk = tuple(c * .72 for c in col); m = M(m, S(s))
    o = [box(M(m, T(0, 1.75, 0), S(1.9, 3.0, 1.8)), col, 0, .12), box(M(m, T(0, 3.15, .05), S(2.15, .3, 2.1)), dk, 0, .08), box(M(m, T(0, 3.3, -1.0), Rx(-1.4 * lid), T(0, .1, 1.05), S(2.2, .28, 2.25)), col, 0, .1), cyl(M(m, T(0, 3.1, -1.2), Rz(math.pi / 2), S(.25, 1.7, .25)), dk)]
    return o + [cyl(M(m, T(.95 * k, .42, -.7), Rz(math.pi / 2), S(.85, .3, .85)), BLACK) for k in (-1, 1)] + [box(M(m, T(0, 2.0, .92), S(.9, .9, .04)), WHITE, .1, .04)]

@functools.lru_cache(maxsize=4)
def poster():
    w, h = 400, 130
    im = ui.outlined_text('BIN DAY', size=80, sw=6, shadow=False, fill=(255, 220, 80)); return im

def press(t, zoom=0):
    items = ground(hexc('2a2030')) + [box(M(T(0, 8, -4.4), S(40, 30, .4)), hexc('241a36'), 0, 0)]
    items += [box(M(T(0, 6.2, -4.0), S(7.4, 9.6, .2)), hexc('0e1c38'), .1, .04), box(M(T(0, 6.2, -4.1), S(7.9, 10.1, .15)), hexc('e8b93a'), .3, .04)]
    for i in range(9): a = -1.2 + i * .3; items.append(box(M(T(0, 4.6, -3.85), Rz(a), T(0, 2.7, 0), S(.34, 3.4, .02)), (1, .72, .2), .45, 0))
    return items
def chr_(x, z, yaw):
    b = M(T(x, 0, z), Ry(yaw)); return [box(M(b, T(0, 1.15, 0), S(2.4, .35, 2.3)), hexc('c8323a'), 0, .08), box(M(b, T(0, 2.9, -1.05), S(2.4, 3.2, .35)), hexc('c8323a'), 0, .1), cyl(M(b, T(0, .5, 0), S(.4, 1.0, .4)), hexc('999999'))]
SITC = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def penv(): return env(INDOOR, sun_col=(.85, .78, .7), amb_sky=(.46, .42, .5), amb_gnd=(.28, .24, .28), shadow_center=(0, 2, 0), shadow_size=18, lights=[((-5, 7, 6), (.9, .7, .5), 18)])

def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = ground(hexc('b02030')) + [box(M(T(0, 8, -6), S(50, 30, .4)), hexc('14182a'), 0, 0)]
        for s in (-1, 1):
            for j in range(3): items += character(M(T(s * (3.4 + .5 * j), 0, 1.2 - 2.6 * j), Ry(-.9 * s)), folk(j * 2 + (s > 0)), dict(mouth='open', eyes='wide', larm=(1.5, -.2), rarm=(1.5, -.2), rprop=lambda h: [box(M(h, T(-.3, .15, .4), S(1.0, .7, .6)), BLACK, 0, .05)] + ([ball(M(h, T(-.3, .5, .9), S(1.3)), WHITE, 1)] if (int(t * 2.5) + j + (s > 0)) % 3 == 0 else [])), t)
        items += [box(M(T(x, 9.5, -5.7), S(.5, .5, .2)), (1, .85, .4), 1, 0) for x in range(-8, 9, 2)]
        items += character(M(T(0, 0, lerp(-2.5, .8, sg * 2)), Ry(.05)), SHADES, dict(walk=.7, mouth='smile', eyes='open', rarm=(2.5, .4 + .25 * math.sin(t * 10)), larm=(.3, .2)), t)
        c = frame_cam([(-3.0, 0, 0), (3.0, 0, 0)], (0.0, 0.08, 1), fov=38, margin=1.06, height=7.2)
        return dict(items=items, cam=c, env=penv(), ov=[st('WORLD PREMIERE', t, .1, bg=(200, 150, 20), size=110, y=300)], cap_y=1500, flash=0)
    items = press(t) + wbin(M(T(0, 2.9, -2.9)), BLUE, 1.15) + chr_(0, .6, 0)
    items += character(M(T(0, 0, .6)), STAR, dict(SITC, mouth='open', talk=.8, eyes='open', brows='angry', larm=(.9, .35), rarm=(1.3 + .3 * math.sin(t * 9), .3), hpitch=.05), t)
    c = frame_cam([(-2.3, 0, 1), (2.3, 0, 1)], (0.0, 0.05, 1), fov=lerp(40, 36, (sg - .5) * 2), margin=1.06, height=8.2)
    return dict(items=items, cam=c, env=penv(), ov=[(poster(), 540, 235), st('THE BINS', t, d * .72, bg=(47, 125, 224), size=150, y=1450)] if sg > .72 else [(poster(), 540, 235)], cap_y=1640, flash=.5 * max(0, 1 - (t - d * .5) * 7))

def s_moves(t, d, G):
    sg = t / d; on = sg > .42
    items = press(t) + wbin(M(T(2.0, 2.9, -3.0)), BLUE, .9) + wbin(M(T(-2.0, 2.9, -3.0)), REDB, .9) + chr_(.9, .2, -.3)
    items += character(M(T(.9, 0, .2), Ry(-.3)), STAR, dict(SITC, mouth='flat' if sg < .42 else 'open', talk=1 if on else 0, eyes='open', brows='angry', larm=(.9, -.2) if not on else (1.5, .5), rarm=(.9, -.2) if not on else (2.1, .4), hpitch=.04), t)
    if not on: items += character(M(T(-2.0, 0, 1.2), Ry(.75)), PRESS, dict(mouth='open', talk=1, eyes='wide', rarm=(1.0, .05), rprop=mic, larm=(.3, .1)), t)
    c = frame_cam([(-2.6, 0, 1), (2.2, 0, 1)], (0.0, 0.07, 1), fov=38, margin=1.08, height=7.4) if not on else frame_cam([(-.5, 0, .2), (2.3, 0, .2)], (-.2, 0.05, 1), fov=lerp(36, 30, (sg - .42) / .58), margin=1.1, height=6.6, lift=.4)
    ov = [tag('INTERVIEW 46 OF 50', 240)] if not on else []
    if on: ov = [st('SATURDAY', t, d * .74, size=160, y=1450)] if sg > .74 else [tag('GRANDAD, 78', 1450)]
    return dict(items=items, cam=c, env=penv(), ov=ov, cap_y=1640, flash=.3 * max(0, 1 - (t - d * .42) * 8) if on else 0, shake=.12 if .74 < sg < .88 else 0)

def terrace(t, n=3, z=-5, lit=True):
    o = ground(hexc('dfe6f0')) + [box(M(T(0, .02, 6), S(120, .05, 7)), hexc('5a6070'), 0, 0)]
    cols = ['a85a48', '8a6a5a', '6b7a8f', '9a7a5a', '7a5a6a']
    for i in range(-n, n + 1):
        x = i * 5.4; o += [box(M(T(x, 4.5, z), S(5.3, 9, 5)), hexc(cols[i % 5]), 0, .03), box(M(T(x, 9.2, z), S(5.5, .5, 5.4)), WHITE, 0, .08), box(M(T(x - 1.3, 1.9, z + 2.55), S(1.6, 3.6, .1)), hexc(['2f5fa0', 'c8323a', '2f8f5a'][i % 3]), 0, .03)]
        for wx, wy in ((1.2, 2.6), (1.2, 6.4), (-1.3, 6.4)): o += [box(M(T(x + wx, wy, z + 2.55), S(1.9, 2.1, .08)), WHITE), box(M(T(x + wx, wy, z + 2.6), S(1.6, 1.8, .08)), (1, .85, .5) if lit else (.3, .4, .5), .75 if lit else 0, 0)]
    return o
def s_copy(t, d, G):
    sg = t / d; on = sg > .55
    items = terrace(t, 2) + snow(t, (0, 0, 2), 30, 12)
    for i, x in enumerate((-5.4, 0, 5.4)):
        for wx, wy, j in ((1.2, 2.6, 0), (1.2, 6.4, 1), (-1.3, 6.4, 2)):
            if x + wx < -5 or x + wx > 5.5: continue
            items += character(M(T(x + wx, wy - 4.0 * .55, -2.15), S(.55)), folk(i * 3 + j), dict(mouth='flat', eyes='wide', look=(math.sin(t * 2) if not on else 0, -1), larm=(2.0, -.1), rarm=(2.0, -.1), lprop=(lambda h: [cyl(M(h, T(.5, .1, .3), S(.5, .9, .5)), BLACK), cyl(M(h, T(1.1, .1, .3), S(.5, .9, .5)), BLACK)]) if j == 1 else None), t)
    gx = lerp(-2.6, .4, ease(sg / .5))
    robe = dict(GD, shirt=hexc('8a2a3a'), sleeve=hexc('8a2a3a'), tie=None, pants=hexc('c8d4e8'))
    items += wbin(M(T(gx + 2.1, 0, 2.6), Rz(0), Ry(.4)), hexc('8a8f99'), .95)
    items += character(M(T(gx, 0, 2.2), Ry(.9 if not on else .2)), robe, dict(walk=.7 if not on else 0, mouth='flat', eyes='open' if not on else 'look', look=(-1, 0), rarm=(1.2, .1), larm=(1.2, .1) if not on else (.2, .1)), t)
    c = frame_cam([(-3.3, 0, 0), (3.6, 0, 0)], (0.0, 0.1, 1), fov=40, margin=1.08, height=9.4)
    ov = [tag('FRIDAY, 9PM', 200)]
    if on: ov.append(st('THE WHOLE STREET', t, d * .6, bg=(60, 70, 110), size=104, y=1480))
    return dict(items=items, cam=c, env=env(nightenv(), sun_col=(.62, .6, .75), amb_sky=(.5, .5, .62)), ov=ov, cap_y=1660)

def s_choice(t, d, G):
    items = terrace(t, 2) + wbin(M(T(-1.9, 0, 1.6), Ry(.15)), REDB, 1.0) + wbin(M(T(1.9, 0, 1.6), Ry(-.15)), BLUE, 1.0)
    items += character(M(T(0, 0, .2)), STAR, dict(mouth='flat', eyes='look', look=(math.sin(t * 4), 0), hyaw=.4 * math.sin(t * 4), larm=(.7, .6), rarm=(.7, .6), sweat=True), t)
    c = frame_cam([(-2.6, 0, 1), (2.6, 0, 1)], (0.0, 0.12, 1), fov=38, margin=1.5, height=5.4, lift=-2.6)
    return dict(items=items, cam=c, env=env(nightenv(), sun_col=(.68, .66, .8), amb_sky=(.54, .54, .64)), ov=[C.choice_ov(t, d, 'Which bin is it?', 'The red bin', 'The blue bin', t_count=(d - 2.0) / d, step=.45, y=1400)], cap_y=330)

def lorry(x, z, t):
    g = hexc('e8ecf0'); o = [box(M(T(x, 4.2, z), S(10, 5.6, 4)), hexc('e8832a'), 0, .12), box(M(T(x + 6.6, 3.5, z), S(3.2, 4.6, 4)), g, 0, .2), box(M(T(x + 7.2, 4.5, z + 2.02), S(1.7, 1.6, .06)), (.4, .6, .8), .3, .02), box(M(T(x, 4.6, z + 2.03), S(6, 1.6, .05)), WHITE, .1, .02)]
    o += [ball(M(T(x + 6.6 + k * .9, 6.0, z), S(.6)), (1, .6, .1), 1.0 if int(t * 6 + k) % 2 else .2) for k in (-1, 1)]
    return o + [cyl(M(T(x + k, 1.0, z + 1.9), Rx(math.pi / 2), S(2.0, .6, 2.0)), BLACK) for k in (-3.4, 0, 6.4)]
def s_A(t, d, G):
    sg = t / d; on = sg > .58
    items = terrace(t, 2, lit=False)
    for i, x in enumerate((-4.2, -1.4, 1.4, 4.2)):
        items += wbin(M(T(x, (0 if not on else 0), 1.4), Ry(.1 * math.sin(i * 3))), REDB, .85)
        items += character(M(T(x, 0, -.6), Ry(-.03 * x)), STAR if i == 1 else folk(i), dict(mouth='smile' if not on else 'shock' if i != 1 else 'flat', eyes='happy' if not on else 'wide', hyaw=lerp(-.7, .7, sg) if on else 0, larm=(.4, .1) if not on else (1.0, -.1), rarm=(.4, .1) if not on else (1.0, -.1)), t)
    if on: items += lorry(lerp(-16, 34, (sg - .56) / .26), 6.4, t) if sg < .82 else []
    c = frame_cam([(-4.4, 0, 0), (4.4, 0, 0)], (0.0, 0.14, 1), fov=40, margin=1.02, height=8.0)
    ov = [C.banner_ov(t, 'A', 'The red bin', y=250)]
    ov.append(st('12 RED BINS', t, d * .15, bg=(216, 52, 60), size=120, y=1440) if not on else st('IT WAS BLUE', t, d * .6, bg=(47, 125, 224), size=130, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640, shake=.1 if on else 0)

def marker(h0): h = UP(h0); return [cyl(M(h, T(0, .4, .1), S(.25, 1.2, .25)), BLACK), cyl(M(h, T(0, 1.05, .1), S(.14, .25, .14)), hexc('d42a2a'))]
def s_B(t, d, G):
    sg = t / d; on = sg > .56
    items = terrace(t, 2, lit=False)
    items += wbin(M(T(0, 0, 1.9)), BLUE, .95, lid=0)
    items += character(M(T(0, .4, -.3)), SHADES, dict(mouth='grin', eyes='happy', larm=(2.6, .35) if not on else (.6, .4), rarm=(2.6, .35) if not on else (1.25 + .15 * math.sin(t * 16), -.2), rprop=marker if on else None, hpitch=.18 if on else 0), t)
    if on: items += [box(M(T(-.35 + i * .16, 1.95 + .22 * math.sin(i * 2.2), 2.86), Rz(.9 * (-1) ** i), S(.36, .07, .03)), hexc('d42a2a'), .2, 0) for i in range(int(min(6, (sg - .56) * 24)))]
    vest = dict(shirt=hexc('ff8a1a'), sleeve=hexc('ff8a1a'), stripe=(.9, 1, .3), hat=('cap', hexc('ff8a1a')))
    for i, (x, z) in enumerate(((-3.1, 1.0), (3.1, 1.0), (-3.9, -1.6), (3.9, -1.6))):
        out = (2.7 + .2 * math.sin(t * 10 + i), .3); inn = (.5, .1)
        items += character(M(T(x, .45 * abs(math.sin(t * 8 + i)), z), Ry(-.16 * x)), dict(folk(i), **(vest if i < 2 else {})), dict(mouth='open', eyes='happy' if i % 2 else 'wide', larm=out if x < 0 else inn, rarm=out if x > 0 else inn), t)
    r = random.Random(4)
    for i in range(30): items.append(box(M(T(r.uniform(-5, 5), 10 - (t * r.uniform(2, 4) + r.uniform(0, 10)) % 10, r.uniform(-2, 3)), Rz(t * 3 + i), Ry(t * 2 + i), S(.28, .28, .04)), hexc(['ff5a8a', 'ffd84a', '4ab8ff', '5adc7a'][i % 4]), .4, 0))
    c = frame_cam([(-3.6, 0, 0), (3.6, 0, 0)], (0.0, 0.12, 1), fov=40, margin=1.02, height=7.6)
    ov = [C.banner_ov(t, 'B', 'The blue bin', y=250)]
    ov.append(st('CROWD GOES WILD', t, d * .15, bg=(47, 125, 224), size=104, y=1440) if not on else st('SIGNED BIN: £400', t, d * .6, bg=(200, 150, 20), size=104, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_end(t, d, G):
    sg = t / d; on = sg > .42
    items = press(t) + wbin(M(T(0, 2.9, -2.9)), BROWN, .8 if on else .01) + chr_(1.1, .2, -.15)
    items += character(M(T(1.1, 0, .2), Ry(-.15)), STAR, dict(SITC, mouth='smile' if not on else 'shock', eyes='happy' if not on else 'wide', larm=(.6, .3), rarm=(.6, .3), hyaw=-.35 if not on else 0, sweat=on), t)
    items += character(M(T(-1.8, 0, .9), Ry(.5 if not on else .1)), NAN0, dict(mouth='open' if not on else 'flat', talk=1 if not on else 0, eyes='open' if not on else 'tired', larm=(1.2, -.35), rarm=(1.2, -.35)), t)
    c = frame_cam([(-2.5, 0, .8), (2.5, 0, .8)], (0.0, 0.06, 1), fov=lerp(40, 34, ease(sg)), margin=1.06, height=7.2)
    ov = [tag('DID YOU DO THE FOOD ONE?', 240, size=50)] if not on else [(poster(), 540, 235), st('PART 2: FOOD WASTE', t, d * .58, bg=(122, 74, 38), size=92, y=1450)] if sg > .58 else []
    if sg > .58: ov.append(tag('A OR B? BE HONEST', 1810, dark=True, size=50))
    return dict(items=items, cam=c, env=penv(), ov=ov, cap_y=1640, shake=.14 if .42 < sg < .55 else 0)

SHOTS = [
    dict(say="[up] Everybody's talking about the big film. [flat] Grandad's talking about the bins.", fn=s_hook, music=.8, pad=.1, sfx=lambda d, v: [(.02, 'cheer', .5)] + [(.1 + i * .3, 'snap', .5) for i in range(5)] + [(d * .5, 'scratch', .5), (d * .72, 'boom', .4)]),
    dict(say="[n] They ask him, what can fans expect? [drama] It's Christmas. Collection day moves to Saturday.", fn=s_moves, music=.4, pad=.25, sfx=lambda d, v: [(d * .42, 'riser', .5), (d * .74, 'boom', .7)]),
    dict(say="[n] The whole street's watching. [flat] Whatever bin he puts out, they copy him.", fn=s_copy, music=.7, sfx=lambda d, v: [(.05, 'whoosh', .3), (d * .6, 'pop', .5)]),
    dict(say="[drama] So which one is it? You choose. [n] A, the red bin. B, the blue bin. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.9 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, twelve houses copied him. [flat] It was blue.", fn=s_A, music=.9, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .58, 'buzz', .6), (d * .62, 'sad_trombone', .35)]),
    dict(say="[n] If you picked B, [hype] the lorry stops! [flat] He's signing bins.", fn=s_B, music=1.1, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .2, 'cheer', .9), (d * .6, 'cash', .5)]),
    dict(say="[n] Then Nan says, did you do the food one? [drama] There's going to be a sequel. [n] And,", fn=s_end, music=.5, pad=.0, sfx=lambda d, v: [(d * .42, 'scratch', .5), (d * .58, 'boom', .6)]),
]
