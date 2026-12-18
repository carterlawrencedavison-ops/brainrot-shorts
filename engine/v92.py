"""Short 92 — 'In this town, every text you send gets shouted out loud. By a man called Clive.' Dad's toilet roll text: the whole town knows. Jess dumps Kyle at the bus stop: Clive has to do the crying face. Nan sends one by accident: 'G!'. Lottie (12) has never sent a text. Christmas Eve, Clive opens his mouth and nothing comes out: nobody gets a message, forty people bring sprouts, nobody brings the turkey, Dad's stuck at the station with a pigeon. The doctor: nothing wrong with his throat. Clive shows Lottie his phone: forty years of shouting everyone's messages, nobody's ever sent him one. So she writes her first ever text. He stands up: 'DEAR CLIVE! ARE YOU COMING TO OURS FOR CHRISTMAS?' He texts back, so he has to shout that too: 'YES PLEASE!' Now everybody texts him: nine hundred on Christmas Day. One was from Nan: 'G!'. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog, lounge, bedroom
from v8 import chair
from v19 import pop, SITC
from v21 import GRANDAD
from lib4 import turkey, sprouts
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy

OUTFILE = 'Short 92 - Every Text Gets Shouted.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 920; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Forty people': '40 people', 'Forty years': '40 years', 'Nine hundred': '900'}
HIGHLIGHT = ['text', 'shouted', 'clive.', 'clive!', 'roll.', 'face.', 'g.', 'g!', 'lottie.', 'nothing', 'sprouts.', 'turkey.', 'pigeon.', 'one.', 'send.', 'christmas?', 'yes,', 'please!', 'knows.', '900']

RED = hexc('b8202c'); GOLD = hexc('e8b93a')
LOTTIE = dict(skin=SKIN3, shirt=hexc('3ac0b0'), sleeve=hexc('3ac0b0'), pants=hexc('4a3a7a'), stripe=hexc('ffd84a'), hair=(hexc('1a1210'), 'long'), scale=.84, seed=921)
LS = dict(LOTTIE, hat=('santa', hexc('d42a2a')))
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
MUM0 = dict(MUM, sleeve=MUM['shirt'])
DAD0 = dict(DAD, glasses=None)

def tricorn(hd):
    k = hexc('20222c')
    o = [box(M(hd, T(0, 1.55, 0), S(1.3, .6, 1.3)), k, 0, .1), box(M(hd, T(0, 1.34, 0), S(2.1, .16, 1.9)), k, 0, .03)]
    o += [box(M(hd, T(s * .85, 1.6, .1), Rz(-.5 * s), S(.14, .7, 1.9)), k, 0, .03) for s in (-1, 1)] + [box(M(hd, T(0, 1.42, .97), S(2.1, .14, .05)), GOLD, .15, 0), ball(M(hd, T(0, 1.6, .7), S(.3)), GOLD, .2)]
    return o + [box(M(hd, T(s * .68, .5, -.1), S(.2, .9, .8)), WHITE) for s in (-1, 1)]
CLIVE = dict(skin=SKIN, shirt=RED, sleeve=RED, jacket=hexc('8a1420'), pants=WHITE, shoes=hexc('1a1a1a'), tie=WHITE, hair=(WHITE, 'flat'), head_extra=tricorn, scale=1.04, seed=922)

def mega_head(hd, hat=True):
    m = M(hd, T(.12, .36, .62), Ry(.85))
    return tricorn(hd) + [cyl(M(m, T(0, 0, .1 + i * .26), Rx(math.pi / 2), S(.38 + .2 * i, .28, .38 + .2 * i)), WHITE if i < 4 else hexc('d42a2a')) for i in range(5)]
CLM = dict(CLIVE, head_extra=mega_head)
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))
def phone(h0):
    h = UP(h0); return [box(M(h, T(0, .25, .1), S(.75, 1.25, .12)), hexc('15171f'), 0, .04), box(M(h, T(0, .25, .03), S(.65, 1.1, .03)), (.5, .8, 1), .9, 0)]
def phone_back(h0): return phone(h0) + [ball(M(UP(h0), T(-.2, .65, .18), S(.16)), hexc('6a7080'))]
def megaphone(h0):
    h = UP(h0); return [cyl(M(h, T(0, .35, .1 + i * .28), Rx(math.pi / 2), S(.45 + .22 * i, .3, .45 + .22 * i)), WHITE if i < 4 else hexc('d42a2a'), 0) for i in range(5)]
def crate(x, z, w=2.8): return [box(M(T(x, .6, z), S(w, 1.2, 2.2)), hexc('a06a38')), box(M(T(x, .6, z + 1.12), S(w + .05, .2, .04)), hexc('6a4422')), box(M(T(x, 1.0, z + 1.12), S(w + .05, .12, .04)), hexc('6a4422'))]

def square(t, n=18, night=False):
    items = snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 22) if n else [])
    return items + tree_pine(-8.5, -6, 1.15, lights=True, t=t, snow=True)

def shout(t, **k): return dict(dict(mouth='open', talk=1.0, eyes='wide', hpitch=-.12, larm=(1.5, .9), rarm=(2.2, .1)), **k)
def sb(cam, head, txt, t, t0, size=58, **k): return bub(cam, head, txt, 'say', size, t=t, t0=t0, **k)

def s_hook(t, d, G):
    sg = t / d; on = sg > .45
    items = square(t) + crate(0, .4)
    items += character(M(T(0, 1.2, .4)), CLM if on else CLIVE, shout(t) if on else dict(mouth='flat', eyes='open', larm=(.3, .2), rarm=(.6, .1), rprop=megaphone), t)
    items += character(M(T(-2.5, 0, 2.2), Ry(.5)), folk(4), dict(mouth='smile' if not on else 'shock', eyes='open' if not on else 'wide', rarm=(1.3, -.1), rprop=phone, hpitch=.1 if not on else 0), t)
    items += character(M(T(2.8, 0, 1.8), Ry(-.5)), folk(6), dict(mouth='flat', eyes='tired', larm=(2.75, -.1) if on else (.2, .1), rarm=(2.75, -.1) if on else (.2, .1)), t)
    c = frame_cam([(-3, 0, 1.4), (3, 0, 1.4)], (0.0, 0.04, 1), fov=40, margin=1.1, height=8.2)
    ov = [tag('IN THIS TOWN', 180)]
    if on: ov.append(sb(c, (0, 7.5, .4), 'I THINK I LEFT|THE OVEN ON', t, d * .45, 56))
    if sg > .75: ov.append(st('HI, CLIVE', t, d * .78, bg=(184, 32, 44), size=110, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1680, shake=.06 if on and sg < .7 else 0)

def s_dad(t, d, G):
    sg = t / d; on = sg > .36
    items = square(t)
    for i, (x, z) in enumerate(((-4.6, -3), (-1.6, -3.6), (4.4, -3.2))): items += character(M(T(x, 0, z), Ry(-.1 * x)), folk(i + 1), dict(mouth='flat' if not on else 'grin', eyes='open' if not on else 'happy', rarm=(1.5, .4) if on else None), t)
    items += character(M(T(1.9, 0, .6), Ry(-.25)), CLM if on else CLIVE, shout(t) if on else dict(mouth='flat', rarm=(.6, .1), rprop=megaphone), t)
    items += character(M(T(-1.5, 0, 2.0), Ry(.2)), DAD0, dict(mouth='smile' if not on else 'flat', eyes='open' if not on else 'tired', rarm=(1.3, -.1), rprop=phone, blush=on), t)
    c = frame_cam([(-2.6, 0, 1.4), (2.8, 0, 1.4)], (0.0, 0.08, 1), fov=38, margin=1.08, height=7.0)
    ov = [tag('DAD', 180)]
    if on: ov.append(sb(c, (1.9, 6.4, .6), "WE'RE OUT OF|TOILET ROLL!", t, d * .36, 60))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1560, shake=.06 if .36 < sg < .6 else 0)

def cryhead(hd):
    y = hexc('ffd02a')
    o = [ball(M(hd, T(0, .65, .1), S(2.3)), y, .2)]
    for s in (-1, 1):
        o += [ball(M(hd, T(.42 * s, .85, 1.08), S(.26, .34, .2)), hexc('5a3210')), box(M(hd, T(.46 * s, 1.2, 1.0), Rz(-.35 * s), S(.4, .09, .12)), hexc('5a3210')), ball(M(hd, T(.5 * s, .3, 1.1), S(.3, .55, .25)), hexc('4ab8ff'), .4)]
    return o + [cyl(M(hd, T(0, .2, 1.1), Rx(math.pi / 2), S(.5, .12, .34)), hexc('5a3210')), ] + tricorn(M(hd, T(0, .3, 0)))

def s_dump(t, d, G):
    sg = t / d; on = sg > .52
    items = square(t)
    items += [box(M(T(0, 7.4, -2.2), S(10, .35, 4)), hexc('3a6ab0')), box(M(T(0, 3.8, -4), S(9.6, 6.8, .1)), (.75, .88, .95), .2, 0)] + [cyl(M(T(x, 3.7, -3.8), S(.25, 7.4, .25)), hexc('556')if False else hexc('555a66')) for x in (-4.8, 4.8)]
    items += character(M(T(-2.9, 0, 1.6), Ry(.4)), dict(folk(1), hair=(hexc('d9a441'), 'long'), shirt=hexc('e85d8a'), sleeve=hexc('e85d8a')), dict(mouth='flat', eyes='open', rarm=(1.3, -.1), rprop=phone), t)
    items += character(M(T(2.9, 0, 1.6), Ry(-.4)), dict(folk(3), hair=(hexc('3a2a1a'), 'spiky')), dict(mouth='sad', eyes='tired', tear=True, larm=(.1, 0), rarm=(.1, 0), hpitch=.15), t)
    if on: items += character(M(T(0, 0, .4)), dict(CLIVE, head_extra=cryhead, hair=None), dict(mouth='flat', larm=(1.7, .8), rarm=(1.7, .8), hroll=.12 * math.sin(t * 9)), t)
    else: items += character(M(T(0, 0, .4)), CLM, shout(t), t)
    c = frame_cam([(-3.1, 0, 1), (3.1, 0, 1)], (0.0, 0.08, 1), fov=40, margin=1.06, height=7.0)
    ov = [tag('BUS STOP', 180)]
    if not on: ov.append(sb(c, (0, 6.3, .4), "IT'S NOT YOU, KYLE", t, d * .1, 56))
    else: ov.append(st('SAD FACE', t, d * .55, bg=(40, 120, 220), size=130, y=1430))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1650)

def s_g(t, d, G):
    sg = t / d; on = sg > .72
    items = square(t) + crate(1.9, -.2, 2.6)
    items += character(M(T(1.9, 1.2, -.2), Ry(-.15)), CLM if on else CLIVE, shout(t, jump=.3 * abs(math.sin(t * 9))) if on else dict(mouth='flat', eyes='look', rarm=(1.2, .1), rprop=megaphone, larm=(.3, .1)), t)
    items += character(M(T(-1.4, 0, 2.2), Ry(.15)), NAN0, dict(mouth='flat' if not on else 'smile', eyes='tired' if not on else 'happy', larm=(1.55, -.15), lprop=phone, rarm=(1.5, -.45) if not on else (.4, .3), hpitch=.12 if not on else 0), t)
    c = frame_cam([(-2.4, 0, 1.4), (2.8, 0, 1.4)], (0.0, 0.08, 1), fov=38, margin=1.1, height=8.0)
    ov = [tag("NAN'S TEXT", 180)]
    if on: ov = [sb(c, (1.6, 7.6, -.2), 'G!', t, d * .72, 150)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600, shake=.12 if on else 0)

def s_me(t, d, G):
    sg = t / d; peek = sg > .52
    items = bedroom(FT(t)) + ground(hexc('a0784f'), y=-.04) + [box(M(T(0, 18, -10.2), S(60, 13, .4)), hexc('bcd3e8'), 0, 0)]
    if peek:
        k = eout((sg - .52) / .12)
        items += character(M(T(4.4, lerp(-1.6, 2.4, k), -9.4)), CLIVE, dict(mouth='grin', eyes='wide', rarm=(2.4, .4), larm=(1.4, -.2)), t)
        items += [box(M(T(4.4, 2.3, -8.7), S(6.6, 3.9, .3)), hexc('bcd3e8'), 0, 0), box(M(T(4.4, 4.3, -8.6), S(6.8, .35, .6)), WHITE)]
    items += character(M(T(-1.3, 0, 1.6), Ry(.15)), LOTTIE, dict(mouth='flat' if not peek else 'sad', eyes='open' if not peek else 'tired', rarm=(1.35, -.1), rprop=phone, larm=(.4, .2), hpitch=.08), t)
    c = frame_cam([(-2.6, 0, 1.2), (2.6, 0, 1.2)], (-.05, 0.1, 1), fov=40, margin=1.12, height=6.4)
    ov = [tag('LOTTIE, 12'), tag('TEXTS SENT: 0', 450, dark=True, size=46)]
    if peek: ov.append(st("CLIVE'S READY", t, d * .68, bg=(184, 32, 44), size=100, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1660)
def FT(t): return t

def s_silent(t, d, G):
    sg = t / d; on = sg > .5
    items = square(t, 60, night=True) + crate(0, .4)
    items += character(M(T(0, 1.2, .4)), CLIVE, dict(mouth='flat' if sg < .38 else 'shock', eyes='open' if not on else 'wide', rarm=(.6, .15), rprop=megaphone, larm=(.4, .2) if not on else (2.2, -.35), hpitch=-.1 if on else 0), t)
    for x, i, y in ((-3.0, 4, .5), (3.0, 6, -.5)): items += character(M(T(x, 0, 1.4), Ry(y * 1.6)), folk(i, hat=('santa', hexc('d42a2a'))), dict(mouth='smile' if not on else 'flat', eyes='open' if not on else 'look', rarm=(1.3, -.1), rprop=phone), t)
    c = frame_cam([(-2.9, 0, 1), (2.9, 0, 1)], (0.0, 0.05, 1), fov=lerp(40, 32, ease(sg)), margin=1.12, height=8.2, lift=0)
    ov = [tag('CHRISTMAS EVE', 180)]
    if on: ov.append(sb(c, (0, 7.3, .4), '. . .', t, d * .52, 90))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1600)

def s_sprouts(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
    for i, (x, s) in enumerate(((-2.9, MUM0), (0, GRANDAD | dict(glasses=None)), (2.9, folk(4)))):
        items += character(M(T(x, 0, -1.3), Ry(-.08 * x)), dict(s, hat=('santa', hexc('d42a2a'))), dict(mouth='flat', eyes='open' if sg < .5 else 'tired', hyaw=.4 * math.sin(t * 2 + i) if sg > .55 else 0, larm=(1.2, .0), rarm=(1.2, .0)), t)
    items += dining_table(0, 2.2, 9.5, 4.4)
    n = int(min(8, 1 + sg * 14))
    for i in range(n): items += sprouts(M(T(-3.3 + (i % 4) * 2.2, 3.2, 1.2 + (i // 4) * 1.9), S(.85)), 7)
    c = cam((0, 9.6, 21), (0, 4.4, 0), 40)
    ov = [tag('CHRISTMAS DINNER')]
    if sg > .3: ov.append(st('SPROUTS: 40', t, d * .3, bg=(46, 139, 58), size=100, y=1330))
    if sg > .66: ov.append(st('TURKEYS: 0', t, d * .68, size=100, y=1500))
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1690)

def pigeon(m, t):
    g = hexc('8a94a8')
    b = M(m, T(0, .08 * abs(math.sin(t * 5)), 0))
    hd = M(b, T(0, 1.75, .55 + .1 * math.sin(t * 10)))
    o = [ball(M(b, T(0, 1.0, 0), S(1.1, 1.1, 1.7)), g), cyl(M(b, T(0, 1.45, .45), S(.55, .7, .55)), hexc('4a8a7a')), ball(M(hd, S(.72)), g), box(M(hd, T(0, -.02, .42), S(.16, .14, .3)), hexc('f0a040'))]
    o += [ball(M(hd, T(.3 * s, .08, .18), S(.18)), hexc('ff8a3a')) for s in (-1, 1)] + [box(M(m, T(.2 * s, .22, .1), S(.1, .5, .1)), hexc('e0607a')) for s in (-1, 1)] + [box(M(b, T(0, .95, -1.0), Rx(.2), S(.7, .12, .9)), hexc('5a6478'))]
    return o + [box(M(hd, T(0, .36, 0), S(.6, .12, .6)), WHITE), box(M(hd, T(0, .52, 0), S(.42, .3, .42)), hexc('d42a2a')), ball(M(hd, T(0, .74, 0), S(.2)), WHITE)]

def s_train(t, d, G):
    sg = t / d
    items = ground(hexc('dfe6f0')) + [box(M(T(0, .5, -1), S(40, 1, 9)), hexc('b8b4ac')), box(M(T(0, 1.02, 3.2), S(40, .06, .5)), hexc('f2c230'), .1, 0), box(M(T(0, 6, -6), S(40, 11, .5)), hexc('a85a48'))]
    items += [box(M(T(0, 8.2, -5.6), S(7.5, 1.6, .2)), hexc('1e3a8a')), box(M(T(0, 8.2, -5.5), S(7.0, 1.2, .1)), WHITE, .2, 0)] + snow(t, (0, 0, 2), 70, 14)
    items += [box(M(T(0, 2.75, -.4), S(6.4, .3, 1.8)), hexc('2e6b4a')), box(M(T(0, 4.0, -1.2), S(6.4, 1.4, .25)), hexc('2e6b4a'))] + [box(M(T(x, 1.9, -.4), S(.3, 1.6, 1.5)), hexc('333333')) for x in (-2.7, 2.7)]
    sn = lambda hd: [box(M(hd, T(0, 1.55, 0), S(1.3, .35, 1.3)), WHITE)]
    items += character(M(T(-1.2, .9, .1), Ry(.15)), dict(DAD0, head_extra=sn), dict(lleg=-1.5, rleg=-1.5, mouth='flat' if sg < .5 else 'smile', eyes='tired' if sg < .5 else 'happy', hyaw=0 if sg < .5 else .45, larm=(.5, .1), rarm=(.6, .1) if sg < .5 else (1.5, .5)), t)
    items += pigeon(M(T(1.4, 2.9, -.1), Ry(-.5), S(1.25)), t)
    c = frame_cam([(-2.5, .9, 0), (2.4, .9, 0)], (0.0, 0.06, 1), fov=38, margin=1.12, height=6.4)
    ov = [tag('TRAIN STATION', 180)] + [(ui.label_tag('WAITING: 6 HOURS', bg=(30, 58, 138), fg=(255, 255, 255), size=58), 540, 480)]
    if sg > .52: ov.append(st('BEST MATES', t, d * .6, bg=(46, 139, 58), size=110, y=1480))
    return dict(items=items, cam=c, env=env(day_env(), sun_col=(.7, .68, .75)), ov=ov, cap_y=1690)

def s_doc(t, d, G):
    sg = t / d
    items = room(floor=hexc('dfe8ea'), wall=hexc('bfe0dc'), wall2=hexc('aed2ce'), w=24, d=18, h=20) + ground(hexc('dfe8ea'), y=-.04)
    items += [box(M(T(-4, 7.5, -8.6), S(3.6, 5, .1)), WHITE, .2, .02), box(M(T(4, 8, -8.6), S(2.8, .9, .1)), hexc('d42a2a')), box(M(T(4, 8, -8.6), S(.9, 2.8, .1)), hexc('d42a2a'))]
    items += [box(M(T(-4, 9 - i * .9, -8.5), S(2.4 - i * .5 if i < 4 else .5, .4, .05)), (.1, .1, .1), 0, 0) for i in range(4)]
    items += chair(-1.3, .8, .25) + character(M(T(-1.3, 0, .8), Ry(.25)), CLIVE, dict(SITC, mouth='shock', eyes='wide', larm=(.4, .2), rarm=(.4, .2), hpitch=-.15), t)
    doc = dict(skin=SKIN3, shirt=WHITE, sleeve=WHITE, jacket=hexc('e4ecf0'), tie=hexc('2f7de0'), pants=hexc('3a4a6a'), hair=(hexc('1a1210'), 'bun'), seed=925)
    torch = lambda h0: (lambda h: [cyl(M(h, T(0, .2, .3), Rx(math.pi / 2), S(.3, 1.0, .3)), hexc('30343e')), ball(M(h, T(0, .2, .85), S(.4)), (1, 1, .7), 1.0)])(UP(h0))
    items += character(M(T(1.9, 0, 1.0), Ry(-.75 if sg < .55 else -.1)), doc, dict(mouth='flat', eyes='open' if sg < .55 else 'look', lean=.12 if sg < .55 else 0, rarm=(1.5, -.2) if sg < .55 else (.5, .8), rprop=torch, larm=(.5, .2)), t)
    c = frame_cam([(-2.5, 0, 1), (2.7, 0, 1)], (0.0, 0.1, 1), fov=38, margin=1.08, height=6.6)
    ov = [tag('DOCTOR')]
    if sg > .55: ov.append(st('NOTHING WRONG WITH IT', t, d * .58, bg=(30, 140, 130), size=80, y=1480))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1690)

def bench(x=0, z=.6, w=6.4): return [box(M(T(x, 1.75, z), S(w, .3, 1.8)), hexc('8a5a30')), box(M(T(x, 3.1, z - .9), S(w, 1.4, .25)), hexc('8a5a30'))] + [box(M(T(x + s * (w / 2 - .5), .85, z), S(.3, 1.7, 1.5)), hexc('333333')) for s in (-1, 1)]
SB = dict(lleg=-1.5, rleg=-1.5)

def nightsq(t): return square(t, 70, night=True) + streetlight(5.2, -2.5, True, rot=0)
def warm(): return env(nightenv(), sun_col=(.56, .54, .68), amb_sky=(.46, .46, .58), lights=[((2, 7, 5), (1.0, .75, .42), 20)])

def s_phone(t, d, G):
    sg = t / d
    items = nightsq(t) + bench()
    items += character(M(T(1.5, -.1, 1.0), Ry(-.15)), CLIVE, dict(SB, mouth='sad', eyes='tired', larm=(1.25, -.1), lprop=phone, rarm=(.4, .1), hyaw=-.2), t)
    items += character(M(T(-1.4, .1, 1.0), Ry(.2)), LS, dict(SB, mouth='flat' if sg < .6 else 'sad', eyes='open', hyaw=.3, hpitch=.08, larm=(.4, .1), rarm=(.4, .1)), t)
    c = frame_cam([(-2.3, 0, 1), (2.3, 0, 1)], (0.0, 0.08, 1), fov=lerp(40, 35, ease(sg)), margin=1.12, height=6.4)
    ov = [tag("CLIVE'S PHONE")] if sg < .34 else [(ui.label_tag('SHOUTED: 1,204,511', bg=(250, 250, 252), fg=(20, 20, 20), size=52), 540, 300)]
    if sg > .72: ov.append(st('RECEIVED: 0', t, d * .74, size=110, y=1440))
    return dict(items=items, cam=c, env=warm(), ov=ov, cap_y=1660)

MSG = 'Dear Clive. Are you coming to ours for Christmas?'
def s_type(t, d, G):
    sg = t / d; sent = sg > .74
    items = nightsq(t) + bench()
    items += character(M(T(-.2, .1, 1.0), Ry(.05)), LS, dict(SB, mouth='flat' if not sent else 'shock', eyes='open' if not sent else 'wide', rarm=(1.45, -.35), rprop=phone, larm=(1.45, -.3), hpitch=.1, sweat=True), t)
    c = frame_cam([(-1.5, 0, 1), (1.5, 0, 1)], (0.0, 0.06, 1), fov=38, margin=1.3, height=5.6, lift=1.0)
    n = int(len(MSG) * min(1, sg / .6))
    txt = MSG[:max(1, n)]
    ov = [(ui.phone_chat('Clive', 'r§' + txt), 540, 400, 1.0, pop(t, 0))]
    if sent: ov.append(st('SENT', t, d * .74, bg=(40, 130, 250), size=150, y=1440))
    return dict(items=items, cam=c, env=warm(), ov=ov, cap_y=1660)

def s_dear(t, d, G):
    sg = t / d; up = sg > .42; k = ease((sg - .36) / .1)
    items = nightsq(t) + crate(.4, .2)
    items += character(M(T(.4, lerp(0, 1.2, k), lerp(2.0, .2, k))), CLM if up else CLIVE, shout(t, lprop=phone, larm=(1.3, .1)) if up else dict(mouth='flat' if sg < .2 else 'shock', eyes='open' if sg < .1 else 'wide', larm=(1.3, -.1), lprop=phone, hpitch=.1), t)
    items += character(M(T(-2.7, 0, 2.2), Ry(.45)), LS, dict(mouth='grin' if up else 'flat', eyes='happy' if up else 'wide', larm=(2.6, .3) if up else (.3, .1), rarm=(2.6, .3) if up else (.3, .1), jump=.4 * abs(math.sin(t * 7)) if up else 0), t)
    c = frame_cam([(-3.3, 0, 1.4), (2.8, 0, 1.4)], (0.0, 0.04, 1), fov=40, margin=1.1, height=8.2)
    ov = [tag('BZZT', 180)] if not up else [sb(c, (.4, 7.5, .2), 'DEAR CLIVE!|ARE YOU COMING TO OURS|FOR CHRISTMAS?', t, d * .42, 54)]
    if sg > .8: ov.append(st("HE'S BACK", t, d * .82, bg=(184, 32, 44), size=120, y=1450))
    return dict(items=items, cam=c, env=warm(), ov=ov, cap_y=1670, shake=.12 if up and sg < .75 else 0)

def s_yes(t, d, G):
    sg = t / d; up = sg > .68
    items = nightsq(t) + crate(1.2, .2)
    items += character(M(T(1.2, 1.2, .2), Ry(-.1)), CLM if up else CLIVE, shout(t, jump=.5 * abs(math.sin(t * 8)), mouth='open', eyes='happy', tear=True) if up else dict(mouth='smile', eyes='happy', larm=(1.4, -.3), lprop=phone, rarm=(1.4, -.4), hpitch=.12, tear=True), t)
    items += character(M(T(-2.3, 0, 2.2), Ry(.35)), LS, dict(mouth='smile' if not up else 'grin', eyes='open' if not up else 'happy', hyaw=.2, larm=(2.6, .3) if up else (.3, .1), rarm=(.4, .2)), t)
    c = frame_cam([(-2.7, 0, 1.4), (2.8, 0, 1.4)], (0.0, 0.04, 1), fov=40, margin=1.08, height=8.2)
    ov = [tag('CLIVE IS TYPING...', 180)] if not up else [sb(c, (1.2, 7.9, .2), 'YES PLEASE!', t, d * .68, 90)]
    return dict(items=items, cam=c, env=warm(), ov=ov, cap_y=1600, shake=.12 if up else 0)

def s_end(t, d, G):
    sg = t / d; g = sg > .80
    items = lounge(t, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
    items += character(M(T(.1, 0, -1.2)), CLM if g else CLIVE, shout(t, jump=.25 * abs(math.sin(t * 10))) if g else dict(mouth='grin', eyes='happy', larm=(1.5, -.1), lprop=phone, rarm=(1.2, .1), hroll=.05 * math.sin(t * 6)), t)
    items += character(M(T(-2.9, 0, -.9), Ry(.2)), LS, dict(mouth='grin', eyes='happy', larm=(1.1, .1), rarm=(1.1, .1)), t)
    items += character(M(T(3.0, 0, -.9), Ry(-.2)), dict(NAN0, hat=('santa', hexc('d42a2a'))), dict(mouth='smile', eyes='tired' if sg < .62 else 'happy', larm=(1.5, -.05), lprop=phone, rarm=(1.4, -.4) if sg > .55 else (.5, .1), hpitch=.1 if not g else 0), t)
    items += dining_table(0, 2.4, 9.5, 3.8) + turkey(M(T(0, 3.2, 2.3), S(1.0))) + sprouts(M(T(-3.0, 3.2, 2.4), S(.8)), 7) + sprouts(M(T(3.0, 3.2, 2.4), S(.8)), 7)
    c = cam((0, 8.6, 20.5), (0, 4.9, 0), 40)
    ov = []
    if not g:
        ov = [(ui.label_tag("CLIVE'S TEXTS: %d" % int(900 * min(1, sg / .4)), bg=(250, 250, 252), fg=(20, 20, 20), size=60), 540, 330)]
        if sg > .58: ov.append(tag('1 NEW TEXT: NAN', 1440, dark=True, size=56))
    else:
        ov = [sb(c, (.1, 6.0, -1.2), 'G!', t, d * .80, 150), tag('WHAT WAS YOUR LAST TEXT?', 1800, dark=True, size=50)]
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1620, shake=.1 if g else 0)

SHOTS = [
    dict(say="[drama] In this town, every text you send gets shouted out loud. [flat] By a man called Clive.", fn=s_hook, music=.8, sfx=lambda d, v: [(.1, 'notif', .6), (d * .45, 'boom', .4), (d * .78, 'pop', .5)]),
    dict(say="[n] Dad texted Mum, we're out of toilet roll. [flat] The whole town knows.", fn=s_dad, music=.9, sfx=lambda d, v: [(.05, 'notif', .6), (d * .36, 'pop', .6)]),
    dict(say="[n] Jess dumped Kyle at the bus stop. [flat] Clive had to do the crying face.", fn=s_dump, music=.8, sfx=lambda d, v: [(.05, 'notif', .6), (d * .55, 'sad_trombone', .35)]),
    dict(say="[n] Nan sent one by accident. It was just the letter G. [hype] G!", fn=s_g, music=.9, pad=.5, sfx=lambda d, v: [(.3, 'notif', .6), (d * .72, 'boom', .5)]),
    dict(say="[n] Me? I'm Lottie. I've never sent a text. [flat] Not one. He's always ready.", fn=s_me, music=.6, sfx=lambda d, v: [(.05, 'whoosh', .3), (d * .53, 'pop', .6), (d * .68, 'ding', .4)]),
    dict(say="[drama] But on Christmas Eve, Clive opens his mouth, [flat] and nothing comes out.", fn=s_silent, music=.25, pad=.8, sfx=lambda d, v: [(.1, 'notif', .5), (d * .52, 'power_down', .4)]),
    dict(say="[up] Nobody gets a single message. [n] Forty people bring sprouts. [flat] Nobody brings the turkey.", fn=s_sprouts, music=.9, sfx=lambda d, v: [(d * .07 * i + .1, 'thud', .35) for i in range(7)] + [(d * .68, 'buzz', .5)]),
    dict(say="[n] Dad's been stuck at the train station since lunch. [flat] His best mate's a pigeon.", fn=s_train, music=.7, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .6, 'pop', .5)]),
    dict(say="[n] The doctor looks down his throat. [flat] There's nothing wrong with it.", fn=s_doc, music=.6, sfx=lambda d, v: [(.1, 'snap', .5), (d * .58, 'pop', .5)]),
    dict(say="[n] Then Clive shows me his phone. [sad] Forty years of shouting everybody's messages. [flat] And nobody's ever sent him one.", fn=s_phone, music=.35, pad=.7, sfx=lambda d, v: [(d * .74, 'boom', .35)]),
    dict(say="[n] So I write my first ever text. [drama] And I press send.", fn=s_type, music=.3, pad=.7, sfx=lambda d, v: [(.15 + i * .14, 'snap', .22) for i in range(int(d * .6 / .14))] + [(d * .74, 'whoosh', .7)]),
    dict(say="[flat] Bzzz. He reads it. He stands up. [hype] Dear Clive! Are you coming to ours for Christmas?", fn=s_dear, music=.5, pad=.5, sfx=lambda d, v: [(.05, 'buzz', .9), (d * .42, 'boom', .5), (d * .82, 'cheer', .5)]),
    dict(say="[n] Then he texts back. [flat] So he has to shout that as well. [hype] Yes please!", fn=s_yes, music=.8, pad=.5, sfx=lambda d, v: [(.1 + i * .16, 'snap', .2) for i in range(8)] + [(d * .6, 'notif', .5), (d * .68, 'cheer', .6)]),
    dict(say="[n] Now the whole town texts him. Nine hundred on Christmas Day. [flat] One was from Nan. [hype] G!", fn=s_end, music=1.0, pad=.9, sfx=lambda d, v: [(.2 + i * .3, 'notif', .3) for i in range(6)] + [(d * .62, 'notif', .6), (d * .80, 'boom', .6)]),
]
