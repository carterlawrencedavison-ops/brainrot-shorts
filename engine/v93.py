"""Short 93 — 'Same person btw' trend (two clips of one person who could not be more different), family edition. Mum shouting at me / Mum answering the phone. Grandad on the stairs / Grandad when the buffet opens. The dog with a burglar / the dog with a leaf (same dog). YOU CHOOSE the Dad: A Dad with the heating (twelve degrees, Nan's wearing the curtains) / B Dad in the middle aisle (went in for milk, bought a kayak, no milk). Same person. Mum sees the kayak, 'and,' loops into 'this is Mum, shouting at me.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, dog, lounge
from v19 import pop
from v21 import GRANDAD
from lib4 import turkey, sprouts, roasties
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy

OUTFILE = 'Short 93 - Same Person Btw.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.11
EXPRESSIVE = True; VOICE = 'northern'; SEED = 930; HANDHELD = True; GRADE = True
CAP_FIX = {'twelve': '12'}
HIGHLIGHT = ['shouting at me.', 'the phone.', 'same person,', 'same person.', 'same dog.', 'the stairs.', 'buffet opens.', 'burglar.', 'a leaf.', 'a,', 'b,', 'the curtains.', 'a kayak.', 'no milk.', 'the kayak.']

ME = dict(skin=SKIN, shirt=hexc('ff8a2a'), sleeve=hexc('ff8a2a'), pants=hexc('2b3a5a'), stripe=WHITE, hair=(hexc('5c3317'), 'spiky'), scale=.8, seed=931)
MUM0 = dict(MUM, sleeve=MUM['shirt'])
DAD0 = dict(DAD, glasses=None)
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
GD = GRANDAD | dict(glasses=None)
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))

def lounge_(t): return lounge(t, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
def same(t, t0, txt='SAME PERSON BTW'): return st(txt, t, t0, bg=(20, 24, 34), size=92, y=1440)
def cut(t, t0): return .5 * max(0, 1 - (t - t0) * 7) if t > t0 else 0
def phone_ear(h): return [box(M(h, T(0, .15, .35), S(.5, .95, .12)), (.1, .1, .12), 0, .03)]

def steam(m, t):
    out = []
    for s in (-1, 1):
        for i in range(3):
            a = (t * 2.2 + i / 3) % 1
            out.append(ball(M(m, T(s * (.8 + a * 1.4), .9 + a * .7, 0), S(.22 + .4 * a)), WHITE, .4))
    return out

def mum_shout(t):
    red = dict(MUM0, skin=hexc('f0705a'), head_extra=lambda hd: steam(hd, t))
    items = character(M(T(.9, 0, 1.4), Ry(-.35)), red, dict(mouth='open', talk=1, eyes='wide', brows='angry', larm=(1.5 + .5 * math.sin(t * 16), .3), rarm=(2.5 + .3 * math.sin(t * 19), .2), lean=.12), t)
    return items + character(M(T(-1.7, 0, 2.2), Ry(.35)), ME, dict(mouth='sad', eyes='closed', lean=-.22, larm=(.3, .2), rarm=(.3, .2)), t)

def s_mum(t, d, G):
    a, b = d * .37, d * .74
    items = kitchen(t)
    if t < a:
        items += mum_shout(t)
        c = frame_cam([(-2.1, 0, 1.8), (2.1, 0, 1.8)], (0.0, 0.08, 1), fov=38, margin=1.1, height=6.4)
        return dict(items=items, cam=c, env=env(kenv(), amb_sky=(.66, .46, .42)), ov=[tag('MUM, 4:00PM'), st('SHOUTING', t, .12, size=120, y=1440)], shake=.14, cap_y=1640)
    items += character(M(T(0, 0, 2.0), Ry(.15 + .12 * math.sin(t * 3))), MUM0, dict(mouth='grin', eyes='happy', rarm=(2.55, -.12), rprop=phone_ear, larm=(.9, .9), hroll=.16, lleg=0), t)
    for i in range(9):
        q = i * .7 + t * .8
        items.append(box(M(T(2.6 * math.cos(q), 3.6 + 2.2 * math.sin(q * 1.3 + i), .4), Rz(.785 + t), S(.26)), (1, .85, .4), 1, 0))
    c = frame_cam([(-1.7, 0, 2), (1.7, 0, 2)], (0.0, 0.08, 1), fov=38, margin=1.12, height=6.2)
    ov = [tag('MUM, 4:00PM AND 1 SECOND', size=50)]
    if t < b: ov.append(st('HELLOOOO?', t, a + .1, bg=(230, 90, 140), size=130, y=1440))
    else: ov.append(same(t, b))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640, flash=cut(t, a))

def s_grandad(t, d, G):
    a, b = d * .36, d * .80
    if t < a:
        items = room(floor=hexc('8a6a4a'), wall=hexc('d8ccb0'), wall2=hexc('ccbf9f'), w=24, d=18, h=20) + ground(hexc('8a6a4a'), y=-.04)
        for i in range(9): items.append(box(M(T(-2.4 + i * 1.25, .35 + i * .7, -.2), S(1.3, .7 + i * 1.4, 4.2)), hexc('a0302f') if i % 2 else hexc('8f2a2a'), 0, .03))
        items += [cyl(M(T(2.4, 6.6, -2.2), Rz(-1.06), S(.22, 11, .22)), hexc('6b4a33'))]
        items += character(M(T(-1.1, .75, .7), Ry(.7)), GD, dict(mouth='open', eyes='tired', lean=.3, lleg=-.7, rarm=(1.5, .3), larm=(.4, -.1), hroll=.05 * math.sin(t * 20), sweat=True), t)
        c = frame_cam([(-2.6, 0, .6), (2.2, 0, .6)], (-.05, 0.1, 1), fov=38, margin=1.12, height=7.6)
        return dict(items=items, cam=c, env=kenv(), ov=[tag('GRANDAD, STAIRS'), st('STEP 2 OF 14', t, .15, bg=(90, 90, 110), size=96, y=1440)], cap_y=1640)
    items = room(floor=hexc('7a2b3a'), wall=hexc('e8d8b0'), wall2=hexc('dcc898'), w=30, d=20, h=20) + ground(hexc('7a2b3a'), y=-.04)
    items += [box(M(T(0, 1.6, -3.2), S(14, 3.2, 2.6)), WHITE, 0, .05), box(M(T(0, 3.0, -1.88), S(14, .4, .05)), hexc('d4a017'))]
    items += turkey(M(T(0, 3.2, -3.2), S(.95))) + sprouts(M(T(-3.2, 3.2, -3.2), S(.9))) + roasties(M(T(3.2, 3.2, -3.2)))
    run = math.sin(t * 22)
    pl = lambda h0: (lambda h: [cyl(M(h, T(0, .1, .5), S(1.7, .12, 1.7)), WHITE)] + [ball(M(h, T(r * .35, .35 + .33 * k, .5 + q * .3), S(.55)), [hexc('c8823e'), hexc('4a9a3a'), hexc('d9a94a')][(k + r) % 3]) for k in range(4) for r, q in ((-1, 0), (1, 1), (0, -1))])(UP(h0))
    x = .35 * math.sin(t * 7)
    for s, i in ((-1, 2), (1, 6)): items += character(M(T(3.1 * s, .25, -.2), Rz(-.5 * s), Ry(-.4 * s)), folk(i), dict(mouth='shock', eyes='wide', larm=(2.5, .5), rarm=(2.5, .5), lleg=-.5), t)
    items += character(M(T(x, .25 * abs(run), 2.0), Ry(.1 * run)), GD, dict(walk=1.0, phase=t * 22, mouth='grin', eyes='wide', lean=.15, larm=(1.35, .1), rarm=(1.35, .1), lprop=pl, rprop=pl), t)
    c = frame_cam([(-2.8, 0, 1), (2.8, 0, 1)], (0.0, 0.1, 1), fov=40, margin=1.06, height=7.0)
    ov = [tag('GRANDAD, BUFFET')] + ([st('40 MPH', t, a + .15, size=150, y=1440)] if t < b else [same(t, b)])
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640, flash=cut(t, a), shake=.07)

def s_dog(t, d, G):
    a, b = d * .40, d * .78
    if t < a:
        items = lounge_(t)
        def mask(hd): return [box(M(hd, T(0, .8, .03), S(1.3, .4, 1.28)), (.07, .07, .09), 0, .02)] + [box(M(hd, T(s * .27, .78, .68), S(.24, .2, .04)), WHITE, .2, 0) for s in (-1, 1)] + [box(M(hd, T(s * .27, .78, .71), S(.1, .12, .04)), BLACK, 0, 0) for s in (-1, 1)]
        def stripes(h): return []
        bur = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, pants=hexc('1a1a22'), shoes=BLACK, hat=('beanie', hexc('16161c')), head_extra=mask, seed=933)
        root = M(T(1.3, 0, .8), Ry(-.2))
        sack = lambda h: [ball(M(h, T(.5, -.4, -.3), S(2.2, 2.4, 1.8)), hexc('b89a6a')), cyl(M(h, T(.2, .7, -.1), S(.6, .6, .6)), hexc('8a7048'))]
        items += character(root, bur, dict(mouth='smile', eyes='open', larm=(1.0, -.1), rarm=(.4, .5), rprop=sack), t)
        items += [box(M(root, T(0, y, .52), S(2.02, .26, .04)), BLACK, 0, 0) for y in (2.4, 2.95, 3.5)]
        items += dog(M(T(-1.1, 0, 2.2), Ry(.75), Rz(.1 * math.sin(t * 12)), S(1.25)), t, wag=2.2)
        for i in range(4):
            q = (t * .9 + i / 4) % 1
            items += [ball(M(T(-1.6 + i * .5 + s * .13, 4.1 + q * 2, 2.6), S(.3 * (1 - q * .5))), hexc('ff4a6a'), .4) for s in (-1, 1)] + [box(M(T(-1.6 + i * .5, 3.95 + q * 2, 2.6), Rz(.785), S(.27 * (1 - q * .5))), hexc('ff4a6a'), .4, 0)]
        c = frame_cam([(-2.3, 0, 1.4), (2.7, 0, 1.4)], (0.0, 0.1, 1), fov=38, margin=1.1, height=6.4)
        return dict(items=items, cam=c, env=env(cosy(t), sun_col=(.45, .48, .62), amb_sky=(.44, .46, .6)), ov=[tag('THE DOG, 1 BURGLAR'), st('NEW BEST FRIEND', t, .15, bg=(230, 90, 140), size=88, y=1440)], cap_y=1640)
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + snow(t, (0, 0, 0), 15, 22)
    g = hexc('d9772a')
    fl = 1.5 + .5 * math.sin(t * 3)
    lf = M(T(2.0 + .3 * math.sin(t * 2.4), fl, 2.0), Rz(.6 + .5 * math.sin(t * 3)), Ry(t * 1.5))
    items += [box(M(lf, Rz(.785), S(.75, .75, .07)), g, .2, 0), box(M(lf, T(0, -.6, 0), S(.08, .5, .05)), hexc('7a4020'), 0, 0)]
    bark = abs(math.sin(t * 14))
    items += dog(M(T(-.9, .45 * bark, 1.8), Ry(.75), Rx(-.22 * bark), S(1.4)), t, mood='angry', wag=0)
    for i in range(3): items.append(box(M(T(.75 + .3 * i, 3.6 + (i - 1) * .55, 2.9), Rz((i - 1) * .4), S(.6 * bark + .1, .12, .1)), hexc('ff3a2a'), .6, 0))
    c = frame_cam([(-2.4, 0, 1.8), (2.5, 0, 1.8)], (0.0, 0.1, 1), fov=38, margin=1.02, height=5.6)
    ov = [tag('THE DOG, 1 LEAF')] + ([st('WOOF WOOF WOOF', t, a + .1, size=96, y=1440)] if t < b else [same(t, b, 'SAME DOG BTW')])
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640, shake=.13, flash=cut(t, a))

def s_choice(t, d, G):
    items = kitchen(t)
    items += character(M(T(0, 0, 0)), DAD0, dict(mouth='smile', eyes='look', look=(math.sin(t * 4), 0), larm=(.5, .5), rarm=(.5, .5)), t)
    c = frame_cam([(-2.0, 0, 0), (2.0, 0, 0)], (0.0, 0.12, 1), fov=38, margin=1.75, height=4.8, lift=-2.6)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('NOW DAD', 260), C.choice_ov(t, d, 'Which Dad do you get?', 'Dad with the heating', 'Dad in the middle aisle', t_count=(d - 2.0) / d, step=.45, y=1400)], cap_y=420)

def s_A(t, d, G):
    sg = t / d
    items = lounge_(t)
    items += [cyl(M(T(-1.2, 5.2, -2.4), Rx(math.pi / 2), S(2.4, .35, 2.4)), WHITE), cyl(M(T(-1.2, 5.2, -2.2), Rx(math.pi / 2), S(1.9, .1, 1.9)), hexc('3a9ae0'), .3), box(M(T(-1.2, 5.2, -2.1), Rz(2.2 - 2.0 * ease(sg / .4)), T(0, .45, 0), S(.16, .9, .08)), hexc('d42a2a'), .2, 0)] if False else []
    items += character(M(T(-1.8, 0, 1.6), Ry(.3)), dict(DAD0, hat=('beanie', hexc('2f5fc0'))), dict(mouth='grin', eyes='happy', larm=(1.5, .9), rarm=(2.6, .2)), t)
    cur = hexc('3a7a5a')
    cape = lambda hd: [box(M(hd, T(0, 1.42, -.05), S(1.6, .22, 1.7)), cur), box(M(hd, T(0, -.6, -.75), S(2.7, 4.0, .25)), cur)] + [box(M(hd, T(s * 1.0, -1.3, .35), S(.75, 3.4, .5)), cur) for s in (-1, 1)] + [box(M(hd, T(s * .74, .4, -.1), S(.2, 2.0, 1.3)), cur) for s in (-1, 1)] + [cyl(M(hd, T(0, 1.6, -.4), Rz(math.pi / 2), S(.16, 4.2, .16)), hexc('d4a017'), .1)] + [ball(M(hd, T(s * 2.1, 1.6, -.4), S(.4)), hexc('d4a017'), .1) for s in (-1, 1)]
    items += character(M(T(1.5, 0, 1.6), Ry(-.15)), dict(NAN0, head_extra=cape), dict(mouth='flat', eyes='tired', larm=(1.2, -.5), rarm=(1.2, -.5), hroll=.04 * math.sin(t * 34)), t)
    c = frame_cam([(-2.5, 0, 1.6), (2.6, 0, 1.6)], (0.0, 0.1, 1), fov=38, margin=1.08, height=6.8)
    ov = [C.banner_ov(t, 'A', 'Dad with the heating')]
    if sg < .6: ov.append(st('12 DEGREES', t, d * .3, bg=(40, 120, 220), size=120, y=1440) if sg > .3 else tag('20 DEGREES', 1440))
    else: ov.append(st("IT'S CURTAINS FOR NAN", t, d * .62, bg=(46, 120, 80), size=78, y=1440))
    return dict(items=items, cam=c, env=env(cosy(t), sun_col=(.45, .55, .75), amb_sky=(.44, .52, .68)), ov=ov, cap_y=1640)

def kayak(m):
    o = hexc('ff7a1a')
    return [ball(M(m, S(1.5, 1.2, 10.5)), o, .05), ball(M(m, T(0, .22, 0), S(1.1, 1.1, 8.6)), hexc('ffb02a'), .05), ball(M(m, T(0, .6, 0), S(.95, .5, 2.4)), (.08, .08, .1)), box(M(m, T(.0, .66, 2.7), S(.7, .06, .5)), WHITE)]

def s_B(t, d, G):
    sg = t / d
    items = room(floor=hexc('d8dce0'), wall=hexc('eef0f2'), wall2=hexc('e2e6ea'), w=30, d=26, h=22) + ground(hexc('d8dce0'), y=-.04)
    r = random.Random(8)
    for s in (-1, 1):
        for j in range(4): items += [box(M(T(s * 6.2, 1.2 + j * 2.0, -4), S(2.4, .2, 15)), hexc('8a929c'))] + [box(M(T(s * 6.0, 1.9 + j * 2.0, -10 + i * 1.5), S(1.6, 1.2, 1.1)), hexc(['d42a2a', '2f7de0', 'f2c230', '3aa65a', '7a3ab0', 'ff8a2a'][r.randrange(6)])) for i in range(9)]
    got = sg > .45
    items += character(M(T(0, 0, 1.4), Ry(.06)), DAD0, dict(mouth='smile' if not got else 'grin', eyes='open' if not got else 'happy', larm=(.4, .2) if not got else (2.95, .25), rarm=(1.5, .3) if not got else (2.95, .25), walk=.5 if not got else 0), t)
    if got:
        k = eout((sg - .45) / .1)
        items += kayak(M(T(0, lerp(9, 6.75, k), 1.4), Ry(1.15), Rz(.04 * math.sin(t * 5)), S(.82)))
    c = frame_cam([(-3.0, 0, 1), (3.0, 0, 1)], (0.0, 0.06, 1), fov=40, margin=1.1, height=8.0)
    ov = [C.banner_ov(t, 'B', 'Dad in the middle aisle', y=250)]
    if not got: ov.append((ui.label_tag('LIST: MILK', bg=(250, 250, 252), fg=(20, 20, 20), size=70), 540, 1440))
    elif sg < .76: ov.append(st('A KAYAK', t, d * .47, bg=(230, 110, 20), size=140, y=1440))
    else: ov.append(st('MILK: 0', t, d * .77, size=140, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650)

def s_end(t, d, G):
    sg = t / d; sees = sg > .42
    items = kitchen(t) + kayak(M(T(-.2, 7.3, -1.2), Ry(1.35), Rz(.05), S(.95)))
    items += character(M(T(-2.2, 0, 1.2), Ry(.35)), DAD0, dict(mouth='grin', eyes='happy' if not sees else 'wide', larm=(2.4, .6), rarm=(.6, .3), sweat=sees), t)
    items += character(M(T(1.9, 0, .8), Ry(-.35)), dict(MUM0, skin=SKIN if sg < .7 else hexc('f0705a'), head_extra=(lambda hd: steam(hd, t)) if sg > .7 else None), dict(mouth='smile' if not sees else 'flat', eyes='happy' if not sees else 'wide', brows='angry' if sees else None, hyaw=-.1, rarm=(2.55, -.12) if not sees else (.2, .1), rprop=phone_ear if not sees else None, larm=(.2, .1)), t)
    items += character(M(T(0, 0, 3.0), Ry(-.1)), ME, dict(mouth='flat', eyes='look' if not sees else 'wide', look=(1, 0), larm=(.2, .1), rarm=(.2, .1) if not sees else (2.2, .5)), t)
    c = frame_cam([(-2.7, 0, 1.4), (2.7, 0, 1.4)], (0.0, 0.1, 1), fov=lerp(40, 36, ease(sg)), margin=1.06, height=8.2)
    ov = [same(t, .1)] if not sees else [st('UH OH', t, d * .5, size=150, y=1440), tag('WHICH ONE IS YOUR DAD? A OR B', 1800, dark=True, size=46)]
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[n] This is Mum, shouting at me. [up] This is Mum, answering the phone. [flat] Same person, by the way.", fn=s_mum, music=.8, pad=.15, sfx=lambda d, v: [(.03, 'boom', .5), (d * .37, 'ding', .6), (d * .74, 'pop', .6)]),
    dict(say="[n] This is Grandad, on the stairs. [up] This is Grandad, when the buffet opens. [flat] Same person.", fn=s_grandad, music=1.0, pad=.15, sfx=lambda d, v: [(.15, 'door', .4), (d * .36, 'whoosh', .8), (d * .8, 'pop', .6)]),
    dict(say="[n] This is the dog, with a burglar. [up] This is the dog, with a leaf. [flat] Same dog.", fn=s_dog, music=1.0, pad=.15, sfx=lambda d, v: [(.1, 'ding', .4), (d * .4, 'boom', .5), (d * .78, 'pop', .6)]),
    dict(say="[drama] Now Dad. You choose. [n] A, Dad with the heating. B, Dad in the middle aisle. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.9 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, he's turned it down to twelve. [flat] Nan's wearing the curtains.", fn=s_A, music=.9, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .3, 'power_down', .3), (d * .62, 'pop', .6)]),
    dict(say="[n] If you picked B, he went in for milk. [up] He's bought a kayak. [flat] And no milk.", fn=s_B, music=1.0, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .45, 'cheer', .4), (d * .47, 'cash', .5), (d * .77, 'pop', .6)]),
    dict(say="[flat] Same person, by the way. [n] Then Mum sees the kayak. [drama] And,", fn=s_end, music=.6, pad=.0, sfx=lambda d, v: [(.1, 'pop', .6), (d * .42, 'scratch', .5), (d * .5, 'boom', .4)]),
]
