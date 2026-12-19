"""Short 95 — 'In this town, the kids go to work, and the grown-ups go to school.' The mayor's six (he's banned broccoli); the bus driver's a baby (he's actually really good); Dad's in Year Four and he's got detention, again. Martha (10) hasn't had a day off since she was six. Christmas Eve is Dad's school nativity: he's sheep number two, he's got one line, he's been practising 'Baa' for six weeks (3AM). 'Are you coming?' 'I'm really busy, Dad.' Four o'clock, the big meeting's about biscuits; across town the curtain goes up and every chair's empty, all the kids are at work. In her lunchbox there's a note from Dad: 'Front row. I saved you a seat. Just in case.' Meeting's over; the baby drives; the doors open, every kid in town. Sheep number two sees her and forgets his line: 'Moo!' Best nativity ever. He got detention for it, so she sat with him. ~80s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog, office
from v8 import chair
from v17 import HALE
from v19 import pop, SITC
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv

OUTFILE = 'Short 95 - Kids Go To Work Grown Ups Go To School.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 96; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 950; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Year Four': 'Year 4', 'ten.': '10.', 'number two': 'number 2', 'six weeks': '6 weeks', 'four minutes': '4 minutes'}
HIGHLIGHT = ['work,', 'school.', 'broccoli.', 'baby.', 'detention.', 'martha.', 'sheep', 'baa!', 'baa.', 'busy,', 'biscuits.', 'empty.', 'seat.', 'over!', 'moo!', 'line.', 'note', 'him.']

NAVY = hexc('1f3a7a'); GOLD = hexc('e8b93a'); RED = hexc('b8202c')
MARTHA = dict(skin=SKIN3, shirt=WHITE, sleeve=hexc('3a3f52'), jacket=hexc('3a3f52'), tie=hexc('d42a2a'), pants=hexc('3a3f52'), hair=(hexc('1a1210'), 'bun'), scale=.82, seed=951)
UNI = dict(shirt=hexc('2458b8'), sleeve=hexc('2458b8'), tie=GOLD, pants=hexc('6a7080'), glasses=None)
DADU = dict(DAD, **UNI); DAD0 = dict(DAD, glasses=None)
MUMU = dict(MUM, **UNI); NANU = dict(NAN, **UNI); GDU = GRANDAD | UNI; HALEU = dict(HALE, **UNI)
KIDH = [('111111', 'flat'), ('d9a441', 'long'), ('5c3317', 'curly'), ('8a3a1a', 'spiky'), ('2a1a12', 'bun'), ('d9a441', 'spiky')]
def wk(i, **k):
    c = hexc(['3a3f52', '5a3a4a', '2f5a50', '4a4a5c', '6a4a30', '30405a'][i % 6]); h = KIDH[i % 6]
    return dict(dict(skin=[SKIN, SKIN2, SKIN3][(i + 1) % 3], shirt=WHITE, sleeve=c, jacket=c, tie=hexc(['2f7de0', 'd42a2a', '3aa65a', 'e0a030'][i % 4]), pants=c, hair=(hexc(h[0]), h[1]), scale=.74 + .05 * (i % 2), seed=960 + i), **k)
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))
def case(h): return [box(M(h, T(0, -.75, 0), S(.4, 1.15, 1.7)), hexc('7a4a26'), 0, .06), box(M(h, T(0, -.1, 0), S(.2, .2, .6)), hexc('3a2412'))]
def pack(hd): return [box(M(hd, T(0, -1.1, -.95), S(1.7, 1.9, .8)), hexc('ff7a2a'), 0, .15), box(M(hd, T(0, -1.5, -1.4), S(1.2, .8, .25)), hexc('ffa04a'), 0, .08)]
def capp(hd): return pack(hd) + [box(M(hd, T(0, 1.38, 0), S(1.4, .4, 1.4)), NAVY, 0, .12), box(M(hd, T(0, 1.24, .9), S(1.1, .08, .55)), NAVY), box(M(hd, T(0, 1.42, .71), S(.35, .3, .03)), GOLD, .2, 0)]
def lolly(h0): h = UP(h0); return [cyl(M(h, T(0, .35, .1), S(.12, 1.2, .12)), WHITE), cyl(M(h, T(0, 1.2, .1), Rx(math.pi / 2), S(1.0, .18, 1.0)), hexc('ff4a8a'), .2), cyl(M(h, T(0, 1.2, .1), Rx(math.pi / 2), S(.5, .2, .5)), WHITE, .2)]
def sheepy(hd):
    w = (.96, .95, .92)
    o = [ball(M(hd, T(x, 1.25 + .12 * (z == 0), z), S(.75)), w, .05) for x in (-.5, 0, .5) for z in (-.5, 0, .45)] + [ball(M(hd, T(s * .72, y, -.2), S(.5, .6, .8)), w, .05) for s in (-1, 1) for y in (.95, .5)]
    o += [box(M(hd, T(s * 1.02, .85, 0), Rz(-.5 * s), S(.75, .3, .22)), hexc('3a3236'), 0, .08) for s in (-1, 1)]
    return o + [ball(M(hd, T(x, y, z), S(.95)), w, .05) for x in (-.7, 0, .7) for y in (-.55, -1.15, -1.75) for z in (.38, -.5)]
SHEEP = dict(DAD, glasses=None, shirt=(.96, .95, .92), sleeve=(.96, .95, .92), pants=hexc('3a3236'), shoes=BLACK, head_extra=sheepy, hair=None)
def badge(t, d, at): return (ui.label_tag('SHEEP 2', bg=(250, 250, 252), fg=(20, 20, 20), size=54), 540, at)
def street(t, n=18): return snowy_street(t, night=False, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 22) if n else [])

def s_hook(t, d, G):
    sg = t / d; b = sg > .48
    items = street(t) + tree_pine(-7.5, -6, 1.1, lights=True, t=t, snow=True)
    if not b:
        for i, (x, z) in enumerate(((-2.3, 1.4), (0, 2.0), (2.3, 1.2))):
            items += character(M(T(x, 0, z), Ry(.12)), [wk(1), MARTHA, wk(3)][i], dict(walk=.8, phase=t * 9 + i, mouth='flat', eyes='tired' if i != 1 else 'open', larm=(1.35, -.25) if i == 0 else None, lprop=phone_prop() if i == 0 else None, rprop=case), t)
        return dict(items=items, cam=frame_cam([(-2.5, 0, 1.5), (2.5, 0, 1.5)], (0.0, 0.08, 1), fov=38, margin=1.1, height=5.6), env=day_env(), ov=[tag('IN THIS TOWN', 260), st('OFF TO WORK', t, .5, bg=(40, 60, 100), size=110, y=1440)], cap_y=1640)
    for i, (x, s) in enumerate(((-2.6, dict(NANU, head_extra=capp)), (0, dict(DADU, head_extra=capp)), (2.6, dict(GDU, head_extra=capp)))):
        items += character(M(T(x, .18 * abs(math.sin(t * 8 + i)), 1.2)), s, dict(walk=.5, phase=t * 9 + i, mouth='grin', eyes='happy', larm=(.25, .55), rarm=(.25, .55) if i != 2 else (1.5, .6), rprop=lolly if i == 2 else None), t)
    return dict(items=items, cam=frame_cam([(-2.9, 0, 1.2), (2.9, 0, 1.2)], (0.0, 0.08, 1), fov=38, margin=1.08, height=7.0), env=day_env(), ov=[tag('IN THIS TOWN', 220), st('OFF TO SCHOOL', t, d * .56, bg=(36, 88, 184), size=110, y=1440)], cap_y=1640, flash=.4 * max(0, 1 - (t - d * .48) * 7))

def broc(m): return [cyl(M(m, T(0, .3, 0), S(.35, .9, .35)), hexc('8ac060'))] + [ball(M(m, T(x, y, z), S(.7)), hexc('2f8f3a')) for x, y, z in ((-.35, .85, 0), (.35, .85, 0), (0, 1.15, 0), (0, .85, .35))]
def s_mayor(t, d, G):
    sg = t / d; on = sg > .5
    items = street(t) + [box(M(T(0, .5, 0), S(6, 1, 3)), hexc('b02a35'), 0, .05), box(M(T(0, 1.8, 1.0), S(2.2, 1.8, .8)), hexc('8a5a30'), 0, .06), box(M(T(0, 1.9, 1.43), S(1.2, .9, .05)), GOLD, .2, .02), cyl(M(T(.35, 2.95, 1.1), Rx(.3), S(.1, .7, .1)), BLACK), ball(M(T(.35, 3.3, 1.2), S(.28)), hexc('333333'))]
    chain = lambda hd: [ball(M(hd, T(x, y, .62), S(.3)), GOLD, .4) for x, y in ((-.8, -.15), (-.6, -.55), (-.3, -.85), (0, -1.0), (.3, -.85), (.6, -.55), (.8, -.15))] + [box(M(hd, T(0, 1.4, 0), S(1.9, .14, 1.9)), BLACK), box(M(hd, T(0, 1.9, 0), S(1.2, 1.0, 1.2)), BLACK, 0, .04), box(M(hd, T(0, 1.55, 0), S(1.24, .22, 1.24)), RED)]
    items += character(M(T(0, 1.0, -.1)), dict(wk(0), shirt=RED, sleeve=RED, jacket=None, tie=None, hair=(hexc('d9a441'), 'flat'), head_extra=chain), dict(mouth='open', talk=1, eyes='open', brows='angry' if on else None, larm=(2.5 + .3 * math.sin(t * 14), .2) if on else (.6, .3), rarm=(.8, .2)), t)
    for s in (-1, 1): items += character(M(T(3.0 * s, 0, 1.6), Ry(-.5 * s)), [folk(2), folk(5)][s > 0], dict(mouth='flat' if not on else 'grin', eyes='open' if not on else 'happy', larm=(2.6, .3) if on and s < 0 else (.2, .1), rarm=(2.6, .3) if on and s > 0 else (.2, .1)), t)
    c = frame_cam([(-3.2, 0, 1), (3.2, 0, 1)], (0.0, 0.05, 1), fov=38, margin=1.04, height=7.2)
    ov = [tag('THE MAYOR, 6', 220)]
    if on:
        ov.append(st('BROCCOLI: BANNED', t, d * .55, size=104, y=1440)); k = eout((sg - .5) / .1)
        items += broc(M(T(0, 7.0 + (1 - k) * 2, .2), S(1.5 * k))) + [box(M(T(0, 8.2, 1.1), Rz(.785 * s), S(3.6 * k, .3, .1)), (1, .1, .1), .6, 0) for s in (-1, 1)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def busfront(x, z, t, inside):
    r = hexc('d42a2a')
    o = [box(M(T(x, 4.4, z - 3), S(7.0, 7.4, 5)), r, 0, .15), box(M(T(x, 5.0, z - .45), S(6.0, 3.6, .1)), hexc('2a3348'), .15, 0)]
    o += [box(M(T(x, 2.0, z + .3), S(7.0, 2.7, 1.8)), r, 0, .12), box(M(T(x, 7.6, z + .2), S(7.0, 1.5, 1.7)), r, 0, .12), box(M(T(x, 7.6, z + 1.08), S(4.6, .95, .05)), BLACK, 0, 0)]
    o += [box(M(T(x + s * 3.3, 5.0, z + .3), S(.4, 4.2, 1.6)), r, 0, .05) for s in (-1, 1)] + [cyl(M(T(x + s * 2.5, 1.9, z + 1.22), Rx(math.pi / 2), S(1.0, .1, 1.0)), (1, 1, .8), .9) for s in (-1, 1)]
    o += [box(M(T(x, 1.2, z + 1.24), S(4.0, .25, .1)), hexc('dddddd'))] + [box(M(T(x + s * 2.6, .6, z), S(1.0, 1.3, 1.8)), BLACK) for s in (-1, 1)]
    o += [cyl(M(T(x + 1.2, 3.75, z + .7), Rx(1.0), S(1.9, .16, 1.9)), hexc('20242c')), cyl(M(T(x + 1.2, 3.82, z + .75), Rx(1.0), S(1.4, .17, 1.4)), hexc('6a7080'))]
    return o + inside
BABY = dict(skin=SKIN, shirt=hexc('8ac8ff'), sleeve=hexc('8ac8ff'), pants=WHITE, scale=.72, seed=970, head_extra=lambda hd: [box(M(hd, T(0, 1.34, 0), S(1.4, .4, 1.4)), NAVY, 0, .12), box(M(hd, T(0, 1.2, .85), S(1.2, .08, .6)), BLACK), cyl(M(hd, T(0, .32, .72), Rx(math.pi / 2), S(.5, .12, .5)), hexc('ff8ab0'), .1), ball(M(hd, T(0, .32, .85), S(.28)), hexc('ffd84a'), .1)])
def s_bus(t, d, G):
    sg = t / d; w = .05 * math.sin(t * 12)
    items = street(t)
    ins = character(M(T(1.2, 2.5 + w, -.1), Ry(-.08)), BABY, dict(mouth='flat', eyes='open', look=(math.sin(t * 2), 0), larm=(1.35, -.15), rarm=(1.35, -.15), hroll=.06 * math.sin(t * 3)), t)
    ins += character(M(T(-1.7, 1.0 + w, -.2), Ry(.2)), dict(NANU), dict(mouth='smile' if sg > .55 else 'flat', eyes='wide' if sg < .55 else 'happy', hyaw=.35), t)
    items += busfront(0, 0, t, ins)
    c = frame_cam([(-3.2, 0, 1), (3.2, 0, 1)], (0.0, 0.03, 1), fov=38, margin=1.04, height=8.6)
    ov = [(ui.label_tag('24 SCHOOL', bg=(10, 10, 12), fg=(255, 190, 40), size=58), 540, 470), tag('THE BUS DRIVER, 1', 250)]
    if sg > .6: ov.append(st('5 STARS', t, d * .63, bg=(240, 170, 20), size=130, y=1480))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1660)

def classr(t, extra=()):
    items = room(floor=hexc('9a8a6a'), wall=hexc('d8e2c8'), wall2=hexc('c8d4b6'), w=28, d=18, h=26) + ground(hexc('9a8a6a'), y=-.04)
    items += [box(M(T(0, 8.4, -8.5), S(12, 5.4, .2)), hexc('2f5d46'), .1, .03), box(M(T(0, 8.4, -8.6), S(12.6, 6.0, .15)), hexc('8a5a30'))]
    for i, c in enumerate(['e85d5d', '5d8ae8', 'e8c35d', '5dc88a']): items.append(box(M(T(-8.2 + (i > 1) * 14 + (i % 2) * 2.4, 4.0, -8.5), S(1.8, 2.2, .1)), hexc(c), .1, .02))
    return items
def desk(x, z, w=3.0): return [box(M(T(x, 2.75, z), S(w, .25, 1.7)), hexc('c8a070'))] + [box(M(T(x + s * (w / 2 - .2), 1.35, z), S(.2, 2.6, 1.4)), hexc('8a8a90')) for s in (-1, 1)]
def chalk(txt, size, y, x=540): return (ui.outlined_text(txt, size=size, sw=2, shadow=False, maxw=900), x, y)
def s_dad(t, d, G):
    sg = t / d; on = sg > .52
    items = classr(t) + chair(-.9, .2, 0) + desk(-.9, 2.0)
    items += character(M(T(-.9, 0, .2)), DADU, dict(SITC, mouth='smile' if not on else 'sad', eyes='open' if not on else 'tired', larm=(1.2, -.2), rarm=(1.2, -.2), hroll=0 if not on else .12), t)
    if not on: items += [box(M(T(-.9, 3.1, 2.0), Rx(-.5), S(.8, .12, 1.2)), (.1, .1, .12)), box(M(T(-.9, 3.2, 1.95), Rx(-.5), S(.7, .04, 1.05)), (.4, .8, 1), .9, 0)]
    items += character(M(T(2.6, 0, 2.2), Ry(-.55)), dict(wk(1), glasses=None), dict(mouth='flat' if not on else 'open', talk=1 if on else 0, brows='angry', eyes='open', rarm=(1.5, -.3) if on else (.9, -.6), larm=(.9, -.6), hyaw=-.1), t)
    c = frame_cam([(-2.4, 0, 1.5), (3.0, 0, 1.5)], (0.0, 0.1, 1), fov=38, margin=1.06, height=7.2)
    ov = [tag('DAD, YEAR 4', 240)]
    if on: ov.append(st('DETENTION', t, d * .55, size=130, y=1440))
    if sg > .82: ov.append(tag('AGAIN', 1580, dark=True, size=56))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1690)

def off(t): return office(t) + ground(hexc('7a8290'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('d9dde3'), 0, 0)]
def s_me(t, d, G):
    sg = t / d
    items = off(t) + [box(M(T(0, 2.4, 2.6), S(6.4, .25, 2.4)), hexc('b08560'), 0, .04), box(M(T(0, 1.2, 3.6), S(6.0, 2.3, .15)), hexc('8f6a48'))]
    items += [box(M(T(-2.1, 2.55 + i * .16, 2.7), Ry(.2 * math.sin(i * 3)), S(1.3, .13, 1.6)), WHITE if i % 2 else hexc('e4e8ee'), 0, 0) for i in range(int(5 + sg * 17))]
    items += [cyl(M(T(1.9, 2.95, 2.9), S(.7, .9, .7)), hexc('ff8ab0')), box(M(T(2.3, 2.95, 2.9), S(.2, .5, .12)), hexc('ff8ab0'))]
    ear = lambda h: [box(M(h, T(0, .15, .35), S(.5, .95, .12)), (.1, .1, .12), 0, .03)]
    items += character(M(T(0, .75, .9)), MARTHA, dict(mouth='open', talk=1, eyes='open' if sg < .6 else 'tired', rarm=(2.55, -.12), rprop=ear, larm=(1.2 + .3 * math.sin(t * 13), -.1), hroll=.08), t)
    c = frame_cam([(-2.3, 0, 2), (2.3, 0, 2)], (0.0, 0.08, 1), fov=38, margin=1.12, height=6.0)
    ov = [tag('MARTHA, 10')]
    if sg > .5: ov.append(st('DAYS OFF: 0', t, d * .55, bg=(40, 60, 100), size=120, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640)

def s_sheep(t, d, G):
    sg = t / d; on = sg > .5; k = eout((sg - .5) / .1)
    items = kitchen(t)
    items += character(M(T(lerp(5.5, .9, k) if on else 9, .2 * abs(math.sin(t * 7)) if on else 0, 1.2), Ry(-.15)), SHEEP, dict(mouth='grin', eyes='happy', larm=(1.5, 1.0), rarm=(1.5, 1.0)), t)
    items += character(M(T(-2.1 if on else -.2, 0, 2.2), Ry(.35 if on else 0)), MARTHA, dict(mouth='flat', eyes='open' if not on else 'wide', hyaw=.3 if on else 0, larm=(1.35, -.1), lprop=phone_prop(), hpitch=.1 if not on else -.1), t)
    c = frame_cam([(-2.7, 0, 1.6), (2.7, 0, 1.6)], (0.0, 0.1, 1), fov=38, margin=1.08, height=6.8)
    ov = [tag('CHRISTMAS EVE', 240)]
    if on: ov.append(st('SHEEP NUMBER 2', t, d * .58, bg=(46, 139, 58), size=110, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640, flash=0)

def s_baa(t, d, G):
    sg = t / d; on = sg > .74
    items = room(floor=hexc('6a5a7a'), wall=hexc('5a6a9a'), wall2=hexc('52628f'), w=24, d=18, h=22) + ground(hexc('6a5a7a'), y=-.04)
    items += [box(M(T(-1.6, .9, 1.4), S(4.0, 1.8, 5.6)), hexc('6b4a33'), 0, .1), box(M(T(-1.6, 1.95, 2.2), S(4.2, .6, 4.4)), hexc('e85d8a'), 0, .25), box(M(T(-1.6, 3.2, -1.5), S(4.2, 4.2, .4)), hexc('6b4a33'), 0, .1), box(M(T(-1.6, 3.4, -1.1), Rx(-.2), S(2.8, 1.6, .6)), WHITE, 0, .25)]
    items += [box(M(T(4.4, 8.4, -8.6), S(4, 4.2, .1)), hexc('1a2452'), .6, 0), ball(M(T(4.9, 9.2, -8.5), S(1.3, 1.3, .1)), (1, 1, .85), 1)]
    items += character(M(T(-1.6, .9, -.2)), dict(MARTHA, jacket=None, tie=None, shirt=hexc('8ad0c0'), sleeve=hexc('8ad0c0')), dict(mouth='flat', eyes='tired', hyaw=.35 if on else .1, lleg=-1.5, rleg=-1.5, larm=(2.6, -.1) if on else (1.0, 0), rarm=(2.6, -.1) if on else (1.0, 0)), t)
    items += character(M(T(2.0, .35 * abs(math.sin(t * 6)) if on else 0, .8), Ry(-.35)), SHEEP, dict(mouth='open' if on else 'flat', eyes='wide' if on else 'closed', hpitch=-.2 if on else .1, larm=(1.5, 1.0) if on else (1.3, -.5), rarm=(1.5, 1.0) if on else (1.3, -.5)), t)
    c = frame_cam([(-3.2, 0, .8), (3.2, 0, .8)], (0.0, 0.12, 1), fov=38, margin=1.04, height=7.2)
    ov = [(ui.label_tag('3:00 AM', bg=(20, 20, 30), fg=(255, 90, 60), size=72), 540, 250)]
    if on: ov.append(bub(c, (2.0, 5.9, .8), 'BAA!', 'say', 110, t=t, t0=d * .74))
    return dict(items=items, cam=c, env=env(kenv(), sun_col=(.46, .5, .75), amb_sky=(.46, .48, .68)), ov=ov, cap_y=1560, shake=.08 if on else 0)

def s_busy(t, d, G):
    sg = t / d; b = sg > .64
    items = kitchen(t)
    items += character(M(T(1.5, 0, .9), Ry(-.4)), SHEEP, dict(mouth='smile' if sg < .4 else 'flat' if not b else 'smile', eyes='open' if sg < .4 else 'tired' if not b else 'open', brows='up' if sg < .4 else 'sad', hpitch=.12 if sg > .4 else 0, larm=(.5, -.25) if sg < .4 else (.1, 0), rarm=(.5, -.25) if sg < .4 else (.1, 0) if not b else (1.5, .3)), t)
    items += character(M(T(-1.7, 0, 2.4), Ry(.1 if sg < .64 else -.5)), MARTHA, dict(mouth='flat', eyes='open' if sg < .4 else 'tired', hyaw=.4 if sg < .4 else 0, hpitch=.12, larm=(1.35, -.1), lprop=phone_prop(), rprop=case), t)
    c = frame_cam([(-2.5, 0, 1.6), (2.7, 0, 1.6)], (0.0, 0.1, 1), fov=lerp(38, 35, ease(sg)), margin=1.06, height=6.6)
    ov = [tag('TONIGHT, 4PM')] if sg < .36 else [bub(c, (-1.7, 4.3, 2.4), "I'M REALLY BUSY", 'say', 58, t=t, t0=d * .36)] if not b else [bub(c, (1.5, 5.8, .9), "THAT'S OKAY", 'say', 58, t=t, t0=d * .64)]
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1600)

def bisc(m, s=1): return [cyl(M(m, Rx(math.pi / 2), S(1.8 * s, .25, 1.8 * s)), hexc('d9a05a'))] + [ball(M(m, T(.45 * s * math.cos(i * 1.6), .45 * s * math.sin(i * 1.6), .13), S(.22 * s)), hexc('4a2a1a')) for i in range(5)]
def board(t, acts, extra=()):
    items = off(t) + [box(M(T(0, 2.45, .4), S(5.4, .3, 7.4)), hexc('7a5236'), 0, .06), box(M(T(0, 1.2, .4), S(3.6, 2.2, 5.8)), hexc('5c3d28'))]
    for i, (x, z) in enumerate(((-3.5, -1.6), (3.5, -1.6), (-3.5, 1.2), (3.5, 1.2))): items += character(M(T(x, .7, z), Ry(-math.copysign(1.05, x))), wk(i), dict(acts(i)), t)
    return items
def s_meeting(t, d, G):
    sg = t / d; on = sg > .5
    items = board(t, lambda i: dict(mouth='flat', eyes='open' if not on else 'look', look=(0, 1), hyaw=math.copysign(.5, 1 if i % 2 else -1) if on else 0, rarm=(2.1, -.35) if i == 2 and on else (1.2, -.1), larm=(1.2, -.1)))
    items += [box(M(T(0, 6.6, -5.2), S(5.4, 3.8, .2)), WHITE, .2, .03)]
    if on: items += bisc(M(T(-1.2, 6.7, -5.0), S(1.1))) + [box(M(T(.6 + i * .7, 5.5 + h / 2, -5.0), S(.45, h, .08)), hexc(c), .2, 0) for i, (h, c) in enumerate(((.8, '2f7de0'), (1.5, 'e0a030'), (2.2, 'd42a2a')))]
    items += character(M(T(0, 1.3, -3.6)), MARTHA, dict(mouth='flat', eyes='open' if not on else 'tired', larm=(1.0, -.4), rarm=(1.0, -.4)), t)
    c = frame_cam([(-4.1, 0, 0), (4.1, 0, 0)], (0.0, 0.32, 1), fov=40, margin=1.02, height=7.0)
    ov = [(ui.label_tag('16:00', bg=(20, 20, 30), fg=(255, 90, 60), size=72), 540, 250)]
    if on: ov.append(st('AGENDA: BISCUITS', t, d * .55, bg=(176, 110, 50), size=100, y=1440))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640)

SY = 1.6
def hall(t, k=1.0):
    items = ground(hexc('a87a4c')) + [box(M(T(0, 12, -7.6), S(40, 26, .5)), hexc('26355e'), 0, 0), box(M(T(0, SY / 2, -3.6), S(15, SY, 7.4)), hexc('8a5a36'), 0, .05), box(M(T(0, SY - .12, .12), S(15, .3, .12)), GOLD, .2, 0)]
    for s in (-1, 1):
        for i in range(5): items.append(box(M(T(s * (lerp(.6, 4.9, k) + i * lerp(1.1, .55, k)), 6.6, -.3 - .15 * (i % 2)), S(1.15, 10.2, .4)), RED if i % 2 else hexc('9a1822'), 0, .15))
    items += [box(M(T(0, 11.6, -.1), S(16, 1.8, .6)), hexc('9a1822'), 0, .1), box(M(T(0, 10.7, .25), S(16, .2, .1)), GOLD, .3, 0)]
    r = random.Random(5)
    items += [box(M(T(r.uniform(-5, 5), r.uniform(7, 10.4), -7.2), Rz(.785), S(.3)), (1, .9, .5), 1, 0) for _ in range(12)] + [box(M(T(2.6, 9.4, -7.1), Rz(.785 * j), S(1.1, 1.1, .1)), (1, .85, .3), 1, 0) for j in (0, 1)]
    return items
def halo(hd): return [cyl(M(hd, T(0, 1.95, 0), S(1.5, .12, 1.5)), (1, .85, .3), .9)] + [box(M(hd, T(s * 1.5, -.9, -.7), Rz(-.35 * s), S(1.6, 2.3, .15)), WHITE, .3, .08) for s in (-1, 1)]
def starh(hd): return [box(M(hd, T(0, .62, -.1), Rz(.4 * j), S(2.2, 2.2, .5)), (1, .85, .2), .5, .05) for j in range(4)]
def players(t, dp, hy=0.0, extra=None, spot=False):
    o = character(M(T(-3.1, SY, -2.6), Ry(.15)), dict(NAN, glasses=None, shirt=WHITE, sleeve=WHITE, pants=WHITE, head_extra=halo), dict(dict(mouth='flat', eyes='open', larm=(1.2, -.4), rarm=(1.2, -.4), hyaw=hy), **(extra or {})), t)
    o += character(M(T(3.1, SY, -2.6), Ry(-.15)), dict(HALE, glasses=None, shirt=(1, .8, .2), sleeve=(1, .8, .2), pants=(1, .8, .2), head_extra=starh, hair=None), dict(dict(mouth='flat', eyes='tired', larm=(1.5, 1.1), rarm=(1.5, 1.1), hyaw=-hy), **(extra or {})), t)
    return o + character(M(T(0, SY, -1.6)), SHEEP, dp, t)
def henv(t): return env(INDOOR, sun_col=(.6, .56, .5), amb_sky=(.46, .44, .5), amb_gnd=(.3, .26, .24), lights=[((0, 9, 3), (1.0, .85, .6), 16)], shadow_center=(0, 2, 0), shadow_size=24)
def rows(zs=(3.4, 6.0)): return [p for z in zs for x in (-4.2, -1.4, 1.4, 4.2) for p in chair(x, z, math.pi)]
def s_empty(t, d, G):
    sg = t / d; k = ease(sg / .3); late = sg > .5
    items = hall(t, k) + rows()
    if k > .2: items += players(t, dict(mouth='smile' if not late else 'sad', eyes='open' if not late else 'tired', brows=None if not late else 'sad', hyaw=.22 * math.sin(t * 2.4) if sg > .3 else 0, larm=(.3, .2), rarm=(2.3, -.5) if .3 < sg < .5 else (.3, .2), hpitch=.1), hy=.2)
    if sg > .3: items += [box(M(T(1.4, 2.9, 3.2), S(1.5, .8, .06)), WHITE, .3, 0)]
    c = cam((0, lerp(9.0, 8.0, sg), 21), (0, 4.4, 0), 40)
    ov = [tag('SCHOOL HALL', 200)]
    if late: ov.append(st('AUDIENCE: 0', t, d * .52, bg=(60, 70, 100), size=120, y=1480))
    return dict(items=items, cam=c, env=henv(t), ov=ov, cap_y=1670)

@functools.lru_cache(maxsize=4)
def note():
    w, h = 820, 620; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(255, 244, 178, 255), outline=(210, 180, 90, 255), width=5)
    for y in range(130, h - 30, 92): dr.line((40, y, w - 40, y), fill=(170, 200, 230, 255), width=4)
    for i, l in enumerate(('Front row.', 'I saved you a seat.', 'Just in case.', 'Love, Sheep 2')): dr.text((60, 48 + i * 124), l, font=ui.font(66, 2), fill=(40, 50, 110))
    return ui.drop_shadow(im.rotate(-3, expand=True, resample=Image.BICUBIC))
def s_note(t, d, G):
    sg = t / d; on = sg > .26
    items = board(t, lambda i: dict(mouth='flat', eyes='tired', rarm=(1.2, -.1), larm=(1.2, -.1)))
    items += [box(M(T(0, 2.95, -1.2), S(1.9, .8, 1.2)), hexc('ff7a2a'), 0, .1), box(M(T(0, 3.7, -1.75), Rx(-.3), S(1.9, 1.1, .12)), hexc('ffa04a'), 0, .05)]
    items += character(M(T(0, 1.3, -3.0)), MARTHA, dict(mouth='flat' if sg < .5 else 'sad', eyes='open' if sg < .5 else 'tired', tear=sg > .62, brows='sad' if sg > .5 else None, larm=(1.3, -.35), rarm=(1.3, -.35), hpitch=.18), t)
    c = cam((0, 8.2, lerp(11, 9.2, ease(sg))), (0, 5.4, -3), 44)
    ov = [tag('LUNCHBOX', 250)] if not on else [(note(), 540, 430, 1.0, pop(t, d * .26) * .92)]
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1500)

def s_over(t, d, G):
    sg = t / d; on = sg > .52
    act = lambda i: dict(mouth='flat', eyes='wide', hyaw=0, rarm=(1.2, -.1), larm=(1.2, -.1)) if not on else dict(mouth='grin', eyes='happy', rarm=(2.7, .3), larm=(2.7, .3), jump=.5 * abs(math.sin(t * 8 + i)))
    items = board(t, act)
    k = ease(sg / .3)
    items += character(M(T(0, lerp(1.3, 2.6, k), lerp(-2.6, -.6, k))), MARTHA, dict(mouth='flat' if not on else 'open', talk=1 if on else 0, eyes='open' if not on else 'wide', brows='angry', larm=(.3, .2) if not on else (2.8, .4), rarm=(.3, .2) if not on else (2.8, .4)), t)
    if on:
        r = random.Random(9)
        items += [box(M(T(r.uniform(-4, 4), 11 - ((t - d * .52) * r.uniform(2, 5) + r.uniform(0, 5)) % 9, r.uniform(-3, 3)), Ry(t * 3 + i), Rx(t * 2 + i), S(.8, .04, 1.1)), WHITE, .2, 0) for i in range(26)]
    c = frame_cam([(-4.0, 0, 0), (4.0, 0, 0)], (0.0, 0.2, 1), fov=40, margin=1.02, height=8.6)
    ov = [] if not on else [st("MEETING'S OVER", t, d * .54, size=120, y=1450)]
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650, shake=.14 if .52 < sg < .75 else 0)

def s_drive(t, d, G):
    sg = t / d; bob = .14 * math.sin(t * 22); X = t * 26
    items = ground(hexc('e6ecf5')) + [box(M(T(0, .02, 0), S(200, .05, 11)), hexc('6a7080'), 0, 0)]
    for i in range(14): items.append(box(M(T((i * 7 - X) % 98 - 49, .08, 3.6), S(3.2, .04, .35)), (1, .9, .3), .3, 0))
    for i in range(9):
        x = (i * 13 - X * .8) % 117 - 58; items += [box(M(T(x, 4.5, -14), S(9, 9 + i % 3 * 2, 6)), hexc(['8c5a4a', '6b7a8f', 'a3866a'][i % 3]), 0, .05), box(M(T(x, 9.2 + i % 3, -14), S(9.4, .5, 6.4)), WHITE)]
    r = hexc('d42a2a'); B = M(T(0, bob, 0), Rz(.03 * math.sin(t * 11)))
    items += [box(M(B, T(0, 2.5, 0), S(11, 2.9, 4.4)), r, 0, .15), box(M(B, T(0, 7.4, 0), S(11, .9, 4.4)), r, 0, .12), box(M(B, T(0, 5.4, -1.9), S(10.6, 3.6, .3)), hexc('3a4660'), .1, 0)] + [box(M(B, T(x, 5.4, 1.95), S(.35, 3.4, .35)), r) for x in (-5.3, -1.8, 1.8, 5.3)]
    for x in (-3.4, 3.4): items += [cyl(M(T(x, 1.0, 2.1), Rx(math.pi / 2), S(2.0, .5, 2.0)), BLACK), box(M(T(x, 1.0, 2.4), Rz(-t * 20), S(1.2, .25, .05)), WHITE)]
    items += character(M(B, T(3.6, 3.2, .6), Ry(.75)), BABY, dict(mouth='flat', eyes='open', brows='angry', larm=(1.35, -.1), rarm=(1.35, -.1)), t)
    items += character(M(B, T(.7, 2.7, .8), Ry(.25)), MARTHA, dict(mouth='open', eyes='wide', larm=(2.7, .3), rarm=(2.7, .3) if sg > .5 else (1.5, .2)), t)
    items += character(M(B, T(-1.0, 2.7, .5), Ry(.2)), wk(1), dict(mouth='shock', eyes='wide', larm=(2.6, .3), rarm=(2.6, .3)), t) + character(M(B, T(-3.6, 2.7, .7), Ry(.2)), wk(3), dict(mouth='grin', eyes='happy', larm=(2.6, .3), rarm=(2.6, .3)), t)
    c = frame_cam([(-4.6, 0, 1), (4.8, 0, 1)], (0.12, 0.06, 1), fov=40, margin=1.0, height=8)
    ov = [tag('9 STOPS AWAY', 380)]
    if sg > .5: ov.append(st('4 MINUTES', t, d * .54, bg=(240, 170, 20), size=130, y=1420))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1620, shake=.1)

def s_doors(t, d, G):
    sg = t / d; k = ease((sg - .05) / .25); b = sg > .66
    if b:
        items = hall(t, 1) + players(t, dict(mouth='shock' if sg < .82 else 'grin', eyes='wide' if sg < .82 else 'happy', tear=sg > .8, larm=(.6, .4), rarm=(.6, .4)), hy=.1, extra=dict(mouth='shock', eyes='wide'))
        c = frame_cam([(-1.5, SY, -1.6), (1.5, SY, -1.6)], (0.0, 0.05, 1), fov=lerp(38, 33, (sg - .66) / .34), margin=1.1, height=5.6)
        return dict(items=items, cam=c, env=henv(t), ov=[tag('SHEEP 2', 270)], cap_y=1560)
    items = ground(hexc('a87a4c')) + [box(M(T(s * 11.4, 7, -3), S(16, 18, .5)), hexc('e6dcc0'), 0, 0) for s in (-1, 1)] + [box(M(T(0, 13, -3), S(8, 8, .5)), hexc('e6dcc0'), 0, 0), box(M(T(0, 8, -22), S(60, 40, .3)), (.78, .88, 1), .7, 0)]
    for s in (-1, 1): items.append(box(M(T(s * 3.4, 4.4, -3), Ry(s * 1.75 * k), T(-s * 1.7, 0, 0), S(3.4, 8.8, .35)), hexc('2f6fb0'), 0, .06))
    for i, (x, z) in enumerate(((-2.0, -4.6), (2.0, -4.6), (-1.0, -6.4), (1.0, -6.4), (-2.6, -8.2), (0, -8.2), (2.6, -8.2))):
        items += character(M(T(x, 0, z + 1.6 * k)), wk(i), dict(mouth='grin', eyes='happy' if i % 2 else 'open', larm=(.3, .2), rarm=(2.7 + .2 * math.sin(t * 9 + i), .2) if i % 2 else (.3, .2), jump=.15 * abs(math.sin(t * 7 + i))), t)
    items += character(M(T(0, 0, -3.6 + 2.6 * k)), MARTHA, dict(mouth='pant', eyes='wide', larm=(.3, .25), rarm=(.3, .25), sweat=True), t)
    c = frame_cam([(-2.7, 0, -2), (2.7, 0, -2)], (0.0, 0.12, 1), fov=40, margin=1.08, height=7.4)
    ov = [st('EVERY KID IN TOWN', t, d * .3, bg=(46, 139, 58), size=100, y=1440)] if sg > .3 else []
    return dict(items=items, cam=c, env=env(kenv(), sun_col=(.8, .78, .75)), ov=ov, cap_y=1640, flash=.35 * max(0, 1 - t * 4))

def s_moo(t, d, G):
    sg = t / d; on = sg > .70
    items = hall(t, 1)
    items += players(t, dict(mouth='flat' if not on else 'open', eyes='wide' if not on else 'happy', look=(math.sin(t * 5), 0), sweat=not on, larm=(.2, .1) if not on else (2.5, .6), rarm=(.2, .1) if not on else (2.5, .6), jump=.5 * abs(math.sin(t * 8)) if on else 0), hy=.5, extra=dict(mouth='flat', eyes='wide') if on else None)
    c = frame_cam([(-3.4, SY, -2), (3.4, SY, -2)], (0.0, 0.06, 1), fov=lerp(40, 35, ease(sg / .7)) if not on else 40, margin=1.0, height=7.0)
    ov = [tag("HIS ONE LINE", 250)] if not on else [bub(c, (0, SY + 6.0, -1.6), 'MOO!', 'say', 150, t=t, t0=d * .70)]
    return dict(items=items, cam=c, env=henv(t), ov=ov, cap_y=1560, shake=.14 if on else 0)

def s_clap(t, d, G):
    items = ground(hexc('a87a4c')) + [box(M(T(0, 9, -11), S(40, 20, .5)), hexc('e6dcc0'), 0, 0)]
    cl = .25 * abs(math.sin(t * 14))
    for i, (x, z) in enumerate(((-2.7, -.3), (2.7, -.3), (-3.6, -3.4), (-1.2, -3.4), (1.2, -3.4), (3.6, -3.4))):
        s = wk(i) if i != 1 else BABY
        items += character(M(T(x, (.6 if z < -1 else 0) + .3 * abs(math.sin(t * 7 + i)), z)), s, dict(mouth='grin', eyes='happy', larm=(1.5, -.1 - cl), rarm=(1.5, -.1 - cl)), t)
    items += character(M(T(0, .55 * abs(math.sin(t * 7)), .9)), MARTHA, dict(mouth='grin', eyes='happy', tear=True, larm=(2.7, .3), rarm=(2.7, .3)), t)
    c = frame_cam([(-3.1, 0, 0), (3.1, 0, 0)], (0.0, 0.14, 1), fov=40, margin=1.06, height=7.0)
    return dict(items=items, cam=c, env=env(kenv(), sun_col=(.75, .7, .62)), ov=[st('BEST NATIVITY EVER', t, .2, bg=(46, 139, 58), size=100, y=1440)], cap_y=1640)

def s_end(t, d, G):
    sg = t / d; b = sg > .5
    items = classr(t) + chair(-1.6, 0, 0) + desk(-1.6, 1.8, 2.8) + chair(1.7, 0, 0) + desk(1.7, 1.8, 2.8)
    items += character(M(T(-1.6, 0, 0), Ry(.1)), SHEEP, dict(SITC, mouth='flat' if not b else 'smile', eyes='open' if not b else 'happy', rarm=(1.15 + .1 * math.sin(t * 12), -.2), larm=(1.15, -.1), hpitch=.1, hyaw=.3 if b else 0), t)
    if b: items += character(M(T(1.7, .45, 0), Ry(-.1)), MARTHA, dict(SITC, mouth='smile', eyes='happy', hyaw=-.3, larm=(1.3, -.1), rarm=(1.3, -.1)), t)
    items += [box(M(T(x, 2.92, 1.9), Ry(.1), S(1.1, .04, .9)), WHITE, .1, 0) for x in (-1.6, 1.7)]
    c = frame_cam([(-2.9, 0, 1), (2.9, 0, 1)], (0.0, 0.08, 1), fov=38, margin=1.08, height=8.4)
    ov = [chalk('I am a sheep. I say baa.', 54, 330), chalk('I am a sheep. I say baa.', 54, 415), chalk('I am a sheep. I say moo.', 54, 500)]
    if not b: ov.append(st('DETENTION', t, d * .2, size=130, y=1450))
    else: ov.append(tag("WHAT'S YOUR JOB IN THIS TOWN?", 1810, dark=True, size=46)); 
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650)

SHOTS = [
    dict(say="[drama] In this town, the kids go to work, [flat] and the grown-ups go to school.", fn=s_hook, music=.8, sfx=lambda d, v: [(.1, 'notif', .5), (d * .48, 'whoosh', .6), (d * .56, 'pop', .5)]),
    dict(say="[n] The mayor's six. [flat] He's banned broccoli.", fn=s_mayor, music=.9, sfx=lambda d, v: [(.1, 'ding', .4), (d * .55, 'cheer', .5)]),
    dict(say="[n] The bus driver's a baby. [flat] He's actually really good.", fn=s_bus, music=.9, sfx=lambda d, v: [(.05, 'whoosh', .5), (d * .63, 'ding', .5)]),
    dict(say="[n] Dad's in Year Four. He's got detention. [flat] Again.", fn=s_dad, music=.8, sfx=lambda d, v: [(.1, 'notif', .4), (d * .55, 'buzz', .5), (d * .82, 'pop', .5)]),
    dict(say="[n] Me? I'm Martha. I'm ten. [flat] I haven't had a day off since I was six.", fn=s_me, music=.6, sfx=lambda d, v: [(d * .1 * i, 'thud', .25) for i in range(1, 8)]),
    dict(say="[n] On Christmas Eve, it's Dad's school nativity. [up] He's sheep number two.", fn=s_sheep, music=.8, sfx=lambda d, v: [(d * .5, 'whoosh', .5), (d * .58, 'ding', .6)]),
    dict(say="[n] He's only got one line. He's been practising for six weeks. [hype] Baa!", fn=s_baa, music=.5, pad=.35, sfx=lambda d, v: [(.1, 'snap', .3), (d * .74, 'boom', .5)]),
    dict(say="[q] He says, are you coming? [flat] I'm really busy, Dad. [sad] He says, that's okay.", fn=s_busy, music=.25, pad=.6, sfx=lambda d, v: [(d * .36, 'pop', .3)]),
    dict(say="[n] Four o'clock. The big meeting. [flat] It's about biscuits.", fn=s_meeting, music=.7, sfx=lambda d, v: [(.05, 'bong', .4), (d * .55, 'pop', .5)]),
    dict(say="[drama] Across town, the curtain goes up. [n] Every single chair's empty. [flat] All the kids are at work.", fn=s_empty, music=.2, pad=.6, sfx=lambda d, v: [(.1, 'whoosh', .4), (d * .52, 'power_down', .3)]),
    dict(say="[n] I open my lunchbox, and there's a note. [sad] Front row. I saved you a seat. Just in case.", fn=s_note, music=.2, pad=.9, sfx=lambda d, v: [(.1, 'snap', .4), (d * .26, 'pop', .3)]),
    dict(say="[drama] So I stand on the table. [hype] Meeting's over!", fn=s_over, music=.5, pad=.4, sfx=lambda d, v: [(.1, 'thud', .5), (d * .1, 'riser', .5), (d * .54, 'cheer', .8)]),
    dict(say="[up] Everybody gets on the bus. [flat] The baby does it in four minutes.", fn=s_drive, music=1.1, sfx=lambda d, v: [(.05, 'whoosh', .8), (d * .5, 'whoosh', .7), (d * .54, 'ding', .5)]),
    dict(say="[drama] The doors open. [n] It's every kid in town. [flat] And sheep number two sees me.", fn=s_doors, music=.3, pad=.5, sfx=lambda d, v: [(.05, 'door', .9), (d * .3, 'pop', .4)]),
    dict(say="[n] And he's so happy, he forgets his line. [hype] Moo!", fn=s_moo, music=.1, pad=.7, sfx=lambda d, v: [(d * .70, 'boom', .6)]),
    dict(say="[up] It was the best nativity ever.", fn=s_clap, music=1.1, sfx=lambda d, v: [(.05, 'cheer', .9)]),
    dict(say="[n] He got detention for it. [flat] So I sat with him.", fn=s_end, music=.6, pad=1.0, sfx=lambda d, v: [(.1, 'buzz', .4), (d * .52, 'ding', .5)]),
]
