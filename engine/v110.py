"""Short 110 — 'In this town, nobody ever takes the last one.' It's rude. There's a biscuit in the town hall from 1974 (people visit it); the bus always leaves with one empty seat and forty people walking behind it; Mum and Dad have been arguing since 2019 because nobody will have the last word. Lenny (10) is always the last one to get picked for football, so he never gets picked. Christmas Eve a new girl moves in, nobody's told her, and she eats the biscuit ('bit soft'). Last seat, last parking space, last roast potato (Nan has to sit down). The town chases her to the football pitch, where there's one left: him. 'I'll have him.' They lose nineteen nil, best day of his life. Now the bus is full and Mum finally had the last word: 'fine'. One mince pie left: half each. ~63s story."""
import math, random, functools
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v21 import GRANDAD, GARY
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from v103 import bus
from v108 import tbl, potato
from v109 import MAYOR

OUTFILE = 'Short 110 - Nobody Takes The Last One.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1100; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen seventy four.': '1974.', 'twenty nineteen.': '2019.', 'Forty': '40', 'nineteen nil.': '19-0.', 'Nineteen nil.': '19-0.'}
HIGHLIGHT = ['last', 'one', 'rude', 'biscuit', '1974', 'visit', 'empty', '40', '2019', 'word', 'lenny', 'picked', 'never', 'new', 'eats', 'soft', 'seat', 'space', 'potato', 'him', '190', '19-0', 'best', 'fine', 'half', 'each', 'dont']

LEN = dict(skin=SKIN2, shirt=hexc('35b26a'), sleeve=hexc('35b26a'), pants=hexc('2b2f3a'), hair=(hexc('1d1410'), 'curly'), scale=.8, seed=1101)
JO = dict(skin=SKIN, shirt=hexc('ff4f8a'), sleeve=hexc('ff4f8a'), stripe=WHITE, pants=hexc('3a5fb0'), shoes=WHITE, hair=(hexc('f0b43a'), 'long'), scale=.82, seed=1102, hat=('beanie', hexc('35c8d8'), WHITE))
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); GOLD = hexc('e0a92e')
def biscuit(m, s=1.0, bite=False, e=.0):
    """chocolate chip biscuit lying flat"""
    o = [cyl(M(m, S(1.5 * s, .26 * s, 1.5 * s)), hexc('d49a4a'), e), cyl(M(m, T(0, .05 * s, 0), S(1.3 * s, .26 * s, 1.3 * s)), hexc('e2ad5e'), e)]
    o += [ball(M(m, T(x * s, .18 * s, z * s), S(.22 * s, .14 * s, .22 * s)), hexc('4a2814')) for x, z in ((-.35, .2), (.1, -.4), (.35, .25), (-.1, .45), (-.4, -.25), (.05, .05), (.45, -.15))]
    return o
def stand(m): return [cyl(M(m, T(0, 1.2, 0), S(1.5, 2.4, 1.5)), WHITE, .05), cyl(M(m, T(0, 2.45, 0), S(2.2, .25, 2.2)), GOLD, .15), cyl(M(m, T(0, .15, 0), S(2.2, .3, 2.2)), GOLD, .15), cyl(M(m, T(0, 2.65, 0), S(1.9, .14, 1.9)), WHITE)]
def museum(t, bis=True, s=1.0):
    items = ground(hexc('8a6a52')) + [box(M(T(0, 12, -6), S(40, 34, .4)), hexc('3a5a78'), 0, 0), box(M(T(0, 1.2, -5.7), S(40, 2.4, .2)), hexc('e6dcc4'), 0, .03), box(M(T(0, .03, 0), S(5.0, .06, 14)), hexc('b02a34'), 0, 0)]
    items += [cyl(M(T(x, 6, -4.9), S(1.3, 12, 1.3)), hexc('ece4d4')) for x in (-5.2, 5.2)] + stand(M(T(0, 0, 0)))
    if bis: items += biscuit(M(T(0, 3.65, .1), Rx(1.15)), 1.3 * s, e=.14)
    return items
def ropes(z=1.6):
    return [cyl(M(T(x, 1.0, z), S(.2, 2.0, .2)), GOLD, .2) for x in (-2.6, 2.6)] + [ball(M(T(x, 2.1, z), S(.4)), GOLD, .2) for x in (-2.6, 2.6)] + [box(M(T(0, 1.55 - .0, z), S(5.2, .16, .16)), hexc('b02a34'), 0, .06)]
def menv(): return env(kenv(), shadow_center=(0, 2, 0), shadow_size=22)
def street(t, n=20, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 18) if n else [])
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.04): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)

def s_hook(t, d, G):
    sg = t / d; b = sg > .55; Zt = 3.2
    items = kitchen(t)
    for i, (x, s) in enumerate(((-2.9, MUM0), (0, GARY | dict(scale=1.0)), (2.9, NAN0))):
        items += character(M(T(x, .2, Zt - 2.2), Ry(-.1 * x)), s, dict(mouth='flat' if not b else ('sad', 'flat', 'sad')[i], eyes='look', look=(-x * .4, -1), hpitch=.12, larm=(.1, .05), rarm=(.1, .05) if not (i == 1 and .15 < sg < .5) else (1.45, -.2), sweat=True), t)
    items += tbl(Zt) + [cyl(M(T(0, 2.42, Zt + .1), S(3.0, .12, 3.0)), WHITE)] + biscuit(M(T(0, 2.75, Zt + .2), Rx(.6)), 1.05, e=.1)
    return dict(items=items, cam=fc(3.3, Zt - 1.2, sg, 41, 34, 8.2, .16), env=kenv(), ov=[tag('IN THIS TOWN', 170)] + ([st('NEVER THE LAST ONE', t, d * .58, size=84, y=330)] if b else []), cap_y=1600)
def s_1974(t, d, G):
    sg = t / d; b = sg > .62
    items = museum(t) + ropes()
    items += character(M(T(-3.0, 0, .2), Ry(.5)), folk(1), dict(DOWN, mouth='smile', eyes='open'), t) if not b else character(M(T(-3.0, 0, .2), Ry(.2)), folk(1), dict(mouth='grin', eyes='happy', larm=(2.7, .15), rarm=(.1, .03)), t)
    items += character(M(T(3.0, 0, .2), Ry(-.25)), folk(5), dict(mouth='open' if not b else 'grin', eyes='wide' if not b else 'happy', larm=(.1, .05), rarm=(.1, .05) if not b else (2.4, .2)), t)
    return dict(items=items, cam=fc(3.6, .6, sg, 41, 38, 8), env=menv(), ov=[(ui.label_tag('THE LAST BISCUIT, 1974', bg=(224, 169, 46), fg=(30, 20, 10), size=66), 540, 270)] + ([(ui.label_tag('★★★★★ "lovely"' if False else '"LOVELY DAY OUT"', bg=(255, 255, 255), fg=(20, 20, 20), size=58), 540, 400, 1.0, pop(t, d * .66))] if sg > .66 else []), cap_y=1580, flash=.5 * max(0, 1 - abs(sg - .66) / .03) if b else 0)
def s_bus(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t) + bus(0, -3.2, t, door=False)
    if not b:
        for i in range(6):
            x = -7 + i * 2.35
            if i != 2: items += character(M(T(x, 2.1, -.85), S(.62)), folk(i + 20), dict(DOWN, mouth='flat', eyes='open'), t) if False else [box(M(T(x, 5.1, -.82), S(1.0, 1.0, .12)), (SKIN, SKIN2, SKIN3)[i % 3], .2, .12), box(M(T(x, 5.62, -.8), S(1.1, .28, .16)), hexc(('111111', '5c3317', 'd9a441')[i % 3]), 0, .04)] + [box(M(T(x + s * .2, 5.15, -.74), S(.12, .2, .04)), BLACK) for s in (-1, 1)]
        c = cam((-2.3, 5.2, 13), (-2.3, 4.9, -3), 52)
        return dict(items=items, cam=c, env=day_env(), ov=[st('EMPTY', t, d * .2, size=130, y=300)] if sg > .2 else [], cap_y=1580)
    items = street(t) + bus(10.5 + 2.2 * sg, -3.2, t, door=False, wheel=t)
    for i in range(16):
        x = 1.6 - (i % 4) * 2.1 - (i // 4) * .5; z = 1.2 - (i // 4) * 2.3
        items += character(M(T(x, 0, z), Ry(1.0)), folk(i + 8), dict(walk=.9, phase=t * 10 + i, mouth='flat', eyes='tired', larm=(.3 * math.sin(t * 10 + i), .05), rarm=(-.3 * math.sin(t * 10 + i), .05)), t)
    return dict(items=items, cam=frame_cam([(-3.8, 0, 0), (3.4, 0, 0)], (.1, .25, 1), fov=40, margin=1.06, height=8), env=day_env(), ov=[], cap_y=1600)
def s_word(t, d, G):
    sg = t / d; b = sg > .5; n = int(t / .52) % 2
    BE = dict(DAD0, beard=hexc('3a2a1d')) if b else DAD0; ME = dict(MUM0, hair=(hexc('b8a898'), 'long')) if b else MUM0
    items = lounge_(t) + character(M(T(-1.8, 0, .6), Ry(.4)), BE, dict(mouth='open' if n == 0 else 'flat', talk=1 if n == 0 else 0, eyes='open' if n == 0 else 'tired', brows='angry', larm=(.1, .05), rarm=(.1, .03)), t) + character(M(T(1.8, 0, .6), Ry(-.4)), ME, dict(mouth='open' if n else 'flat', talk=1 if n else 0, eyes='open' if n else 'tired', brows='angry', larm=(.1, .03), rarm=(.1, .05)), t)
    c = fc(2.8, .6, sg, 40, 38, 8.2)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (-1.8 if n == 0 else 1.8, 5.5, .6), 'AND ANOTHER|THING!', 'say', 64), (ui.label_tag(('2019', '2021', '2023', '2026')[min(3, int(sg * 4))], bg=(20, 20, 30), fg=(255, 220, 60), size=96), 540, 250)], cap_y=1600)
def pitch(t, n=30):
    items = ground(hexc('6fae5a')) + snow(t, (0, 0, 0), n, 18) + [box(M(T(x, .03, 0), S(.22, .04, 40)), WHITE) for x in (-7, 7)] + [box(M(T(0, .03, -6), S(40, .04, .22)), WHITE)]
    items += [cyl(M(T(x, 3, -13), S(.3, 6, .3)), WHITE) for x in (-5, 5)] + [cyl(M(T(0, 6, -13), Rz(math.pi / 2), S(.3, 10, .3)), WHITE)] + [box(M(T(-5 + i, 3, -14), S(.05, 6, .05)), WHITE) for i in range(11)] + [box(M(T(0, i * .9 + .5, -14), S(10, .05, .05)), WHITE) for i in range(6)]
    return items + [i for x in (-17, -11, 11, 17) for i in tree_pine(x, -19, 1.6, snow=True)] + [box(M(T(0, 1.2, -17), S(60, 2.4, .3)), hexc('9a7a52'), 0, .05)]
def ball_f(m): return [ball(M(m, S(1.0)), WHITE)] + [ball(M(m, T(x, y, z), S(.3)), BLACK) for x, y, z in ((0, .2, .38), (.36, .1, .18), (-.36, .12, .18), (0, -.28, .33), (.2, .42, .0))]
def s_me(t, d, G):
    sg = t / d; b = sg > .42
    items = pitch(t)
    n = 5 if not b else max(0, 5 - int((sg - .42) / .09))
    for i, x in enumerate((-3.6, -2.2, 2.2, 3.6, 5.0)):
        if i < n: items += character(M(T(x, 0, -.8), Ry(0)), folk(i + 40, scale=.8), dict(DOWN, mouth='smile', eyes='open'), t)
    items += character(M(T(0, 0, .5)), LEN, dict(mouth='smile' if not b else 'flat', eyes='open' if sg < .8 else 'tired', larm=(.1, .05), rarm=(2.4 + .3 * math.sin(t * 9), .25) if sg < .3 else (.1, .05), look=(0, 0)), t)
    return dict(items=items, cam=fc(3.0 if not b else 2.6, 0, sg, 40, 37, 6.8), env=day_env(), ov=[tag('LENNY, 10', 250, size=76)] if not b else [(ui.label_tag(f'LEFT: {n + 1}', bg=(20, 20, 30), fg=(255, 220, 60), size=110), 540, 280)], cap_y=1600)
CAPA = lambda **k: folk(1, shirt=hexc('e8303a'), sleeve=hexc('e8303a'), scale=.88, skin=SKIN3, **k); CAPB = lambda **k: folk(2, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), scale=.88, skin=SKIN, hair=(hexc('d9a441'), 'flat'), **k)
def s_caps(t, d, G):
    sg = t / d; n = int(t / .5) % 2
    items = pitch(t) + character(M(T(0, 0, -.6)), LEN, dict(DOWN, mouth='flat', eyes='tired', hyaw=.45 * (1 if n else -1)), t)
    items += character(M(T(-2.4, 0, .6), Ry(.3)), CAPA(), dict(mouth='open' if n == 0 else 'smile', talk=1 if n == 0 else 0, eyes='open', larm=(.1, .05), rarm=(1.3, .1) if n == 0 else (.1, .05)), t) + character(M(T(2.4, 0, .6), Ry(-.3)), CAPB(), dict(mouth='open' if n else 'smile', talk=1 if n else 0, eyes='open', rarm=(.1, .05), larm=(1.3, .1) if n else (.1, .05)), t)
    c = fc(3.2, .4, sg, 40, 38, 7.4)
    return dict(items=items, cam=c, env=day_env(), ov=[bub(c, (-2.4 if n == 0 else 2.4, 4.9, .6), 'YOU HAVE HIM' if n == 0 else 'NO, YOU|HAVE HIM', 'say', 66)], cap_y=1600)
def s_new(t, d, G):
    sg = t / d; b = sg > .56
    items = street(t, 40, True) + [box(M(T(3.9, 3.4, -5), S(9, 5.6, 4)), hexc('f2f2f2'), 0, .1), box(M(T(-2.2, 2.4, -5), S(3.4, 3.6, 4)), hexc('f28a1f'), 0, .2), box(M(T(-2.4, 3.2, -2.95), S(2.2, 1.4, .1)), hexc('2a3348'), .1)] + [cyl(M(T(x, .9, -3), Rx(math.pi / 2), S(1.8, .6, 1.8)), BLACK) for x in (-2.2, 2.6, 6.2)]
    items += [box(M(T(2.4, .8, .2), S(1.8, 1.6, 1.6)), hexc('c79a5e'), 0, .04), box(M(T(2.5, 2.2, .1), S(1.4, 1.2, 1.3)), hexc('b88a4e'), 0, .04)]
    items += character(M(T(lerp(-1.6, -.3, ease(sg / .4)), 0, 1.0)), JO, dict(mouth='grin' if not b else 'smile', eyes='open', walk=.7 if sg < .4 else 0, phase=t * 9, larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 9), .25) if sg > .4 else (.2, .05)), t)
    return dict(items=items, cam=fc(2.6, .6, sg, 40, 37, 7.2), env=env(nightenv(), sun_col=(.7, .66, .82), amb_sky=(.56, .54, .68)), ov=[tag('CHRISTMAS EVE', 250, size=66)] if not b else [st("DOESN'T KNOW", t, d * .6, size=100, y=290)] if sg > .6 else [], cap_y=1600)
def bis_hand(h): return biscuit(M(h, T(0, .0, .35), Rx(1.3)), .95, e=.1)
def s_eat(t, d, G):
    sg = t / d; b = sg > .5
    items = museum(t, bis=sg < .3) + character(M(T(0, 0, 1.9) if b else T(-2.0, 0, .9), Ry(.0 if b else .45)), JO, dict(mouth='open' if sg < .62 else 'grin', talk=1 if b else 0, eyes='open' if sg < .4 else 'happy', larm=(.1, .05), rarm=(1.7, -.35) if sg < .3 else (1.6, .25) if sg < .5 else (2.05, -.5) if int(t * 5) % 2 else (1.6, -.4), rprop=bis_hand if .3 <= sg < .8 else None), t)
    if b: items += [box(M(T(.5 * math.sin(i * 2.3) * 1.4, 3.4 - ((t * 3 + i * .37) % 1) * 3, 2.7), S(.16)), hexc('d49a4a')) for i in range(10)]
    return dict(items=items, cam=fc(2.5 if not b else 2.0, .9, sg, 40, 36, 7.4), env=menv(), ov=[st('CRUNCH', t, d * .54, bg=(190, 120, 40), size=140, y=290)] if sg > .54 else [], cap_y=1580)
def s_stop(t, d, G):
    sg = t / d; b = sg > .52; k = ease((sg - .28) / .14)
    items = museum(t, bis=False)
    if not b:
        for i, (x, z, s) in enumerate(((-3.0, .2, NAN0), (3.0, .2, HALE0))): items += character(M(T(x, 0, z), Ry(-.1 * x)), s, dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(.1, .05)), t)
        items += character(M(T(2.5 * k, 1.5 * k, 2.2), Rz(1.5 * k)), MAYOR, dict(mouth='shock', eyes='wide' if sg < .35 else 'closed', larm=(.3, .5), rarm=(.3, .5)), t)
        return dict(items=items, cam=fc(3.3, .6, sg, 41, 39, 8.2, .16), env=menv(), ov=[st('MAYOR: DOWN', t, d * .36, size=96, y=290)] if sg > .36 else [], cap_y=1600, shake=.15 if .4 < sg < .48 else 0)
    items += character(M(T(0, 0, 1.6)), JO, dict(mouth='flat' if sg < .6 else 'open', talk=.7 if sg < .92 else 0, eyes='tired', larm=(.1, .05), rarm=(.9, .5), head_=0), t)
    c = fc(2.0, 1.4, sg, 38, 35, 6.6)
    return dict(items=items, cam=c, env=menv(), ov=[bub(c, (0, 5.0, 1.6), 'BIT SOFT', 'say', 96)] if sg > .6 else [], cap_y=1560)
def s_spree(t, d, G):
    sg = t / d; n = 0 if sg < .31 else 1 if sg < .5 else 2
    if n == 0:
        sk = lambda x, s, p, z=-.2: character(M(T(x, 2.0, z)), s, dict(lleg=-1.5, rleg=-1.5, jump=-1.5, **p), t)
        items = ground(hexc('3a3f4c')) + [box(M(T(0, 7, -3), S(30, 16, .3)), hexc('d42a2a'), 0, 0)] + [box(M(T(x, 6.4, -2.8), S(3.4, 2.6, .1)), (.7, .85, 1), .6, .05) for x in (-4, 0, 4)]
        for x in (-2.7, 0, 2.7): items += [box(M(T(x, 1.4, -.3), S(2.5, .8, 2.2)), hexc('2f5fb0'), 0, .15), box(M(T(x, 3.0, -1.5), S(2.5, 3.4, .5)), hexc('2f5fb0'), 0, .15)]
        items += sk(-2.7, folk(3), dict(DOWN, mouth='shock', eyes='wide', hyaw=.5)) + sk(2.7, folk(4), dict(DOWN, mouth='shock', eyes='wide', hyaw=-.5)) + sk(0, JO, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), 0)
        return dict(items=items, cam=fc(3.3, 0, sg, 41, 40, 8, .14), env=menv(), ov=[st('LAST SEAT', t, .12, size=120, y=290)], cap_y=1600)
    if n == 1:
        k = ease((sg - .31) / .1)
        items = ground(hexc('6a707c')) + [box(M(T(x, .03, 0), S(.2, .05, 8)), WHITE) for x in (-2.0, 2.0)] + car(-5.2, -1.4, hexc('2f7de0'), rot=math.pi / 2) + car(5.2, -1.4, hexc('e0a030'), rot=math.pi / 2) + [box(M(T(0, 6, -12), S(60, 12, .4)), hexc('8c5a4a'), 0, 0)]
        y = .0; z = lerp(6, .4, k) if k < 1 else .4
        items += [box(M(T(0, .55, z + .2), S(.8, .16, 2.6)), hexc('ff4f8a'), .1, .05), cyl(M(T(0, 2.0, z + 1.4), S(.14, 3.0, .14)), hexc('c8d0dc')), box(M(T(0, 3.4, z + 1.4), S(1.9, .16, .16)), BLACK)] + [cyl(M(T(0, .35, z + q), Rz(math.pi / 2), S(.6, .25, .6)), BLACK) for q in (-.9, 1.4)]
        items += character(M(T(0, .63, z)), JO, dict(mouth='grin', eyes='happy', larm=(1.35, -.1), rarm=(1.35, -.1)), t)
        return dict(items=items, cam=fc(3.0, 0, sg, 41, 40, 8, .2), env=day_env(), ov=[st('LAST PARKING SPACE', t, d * .34, size=80, y=290)], cap_y=1600)
    Zt = 3.4; q = sg > .72
    fork = lambda h: [cyl(M(h, T(0, .1, .5), Rx(math.pi / 2), S(.1, 1.0, .1)), hexc('c8d0dc'), .2)] + potato(M(h, T(0, .15, 1.1)), .9)
    items = kitchen(t) + character(M(T(-1.5, .7, Zt - 1.9), Ry(.15)), JO, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.9, .0), rprop=fork), t) + tbl(Zt) + [cyl(M(T(-.2, 2.42, Zt), S(2.6, .12, 2.6)), WHITE)]
    items += character(M(T(1.9, 0 if not q else -1.2, Zt - 2.0), Ry(-.2)), NAN0, dict(mouth='shock', eyes='wide' if not q else 'closed', larm=(.1, .05), rarm=(1.7, -.5)), t)
    return dict(items=items, cam=fc(2.9, Zt - 1, sg, 40, 38, 8, .13), env=kenv(), ov=[st('LAST ROAST POTATO', t, d * .53, size=84, y=290)], cap_y=1600)
def s_chase(t, d, G):
    sg = t / d; b = sg > .56
    if not b:
        items = street(t, 40)
        for i in range(12): items += character(M(T(-4.2 + (i % 5) * 2.1 + (i // 5) * .6, 0, -2.6 - (i // 5) * 2.2), Ry(0)), (GARY, MUM0, MAYOR, DAD0, HALE0)[i] if i < 5 else folk(i + 3), dict(walk=1.3, phase=t * 16 + i, mouth='open', eyes='wide', brows='angry'), t)
        items += character(M(T(0, 0, 1.8)), JO, dict(walk=1.2, phase=t * 17, mouth='grin', eyes='happy'), t)
        return dict(items=items, cam=fc(3.5, 0, sg, 41, 41, 8.6, .16), env=day_env(), ov=[], cap_y=1600, shake=.15)
    items = pitch(t) + character(M(T(0, 0, .6)), LEN, dict(DOWN, mouth='flat', eyes='open'), t) + character(M(T(-3.0, 0, -.8), Ry(.3)), CAPA(), dict(DOWN, mouth='flat', eyes='open'), t) + character(M(T(3.0, 0, -.8), Ry(-.3)), CAPB(), dict(DOWN, mouth='flat', eyes='open'), t)
    return dict(items=items, cam=fc(3.2, 0, sg, 40, 36, 7), env=day_env(), ov=[(ui.label_tag('LEFT: 1', bg=(20, 20, 30), fg=(255, 220, 60), size=110), 540, 280, 1.0, pop(t, d * .62))] if sg > .62 else [], cap_y=1600)
def s_him(t, d, G):
    sg = t / d; b = sg > .6
    items = pitch(t)
    if not b:
        for i in range(5): items += character(M(T(-4.2 + i * 2.1, .9, -3.0)), (NAN0, GARY, MAYOR, MUM0, DAD0)[i], dict(mouth='open', talk=1 if .3 < sg else 0, eyes='wide', larm=(.1, .05), rarm=(.1, .05), jump=.35 * abs(math.sin(t * 10 + i)) if sg > .3 else 0), t)
    k = ease((sg - .6) / .08)
    items += character(M(T(-1.35, 0, .6), Ry(.3 if b else .45)), JO, dict(mouth='smile' if not b else 'open', talk=1 if .62 < sg < .9 else 0, eyes='open', hyaw=.2, larm=(.1, .05), rarm=(1.5 * k + .1, .02)), t)
    items += character(M(T(1.35, 0, .4), Ry(-.2)), LEN, dict(DOWN, mouth='flat' if sg < .72 else 'open', eyes='open' if sg < .7 else 'wide', tear=sg > .85), t)
    c = fc(2.9 if not b else 2.2, 0.2, sg, 40, 36, 8 if not b else 6.8)
    return dict(items=items, cam=c, env=day_env(), ov=[st("DON'T!", t, d * .32, size=150, y=270)] if .32 < sg < .6 else [bub(c, (-1.35, 4.8, .6), "I'LL HAVE HIM", 'say', 80)] if b else [], cap_y=1600, shake=.1 if .32 < sg < .6 else 0)
def s_nil(t, d, G):
    sg = t / d; b = sg > .5
    items = pitch(t)
    if not b:
        k = (sg / .5); y = 1.0
        items += character(M(T(-.4, 0, 1.0), Ry(.25)), LEN, dict(mouth='shock', eyes='wide', rleg=-1.2 * math.sin(min(1, k * 2) * math.pi), larm=(.6, .9), rarm=(.6, .9), jump=.2 * math.sin(min(1, k * 2) * math.pi)), t) + ball_f(M(T(1.3, .5, 1.6)))
        items += character(M(T(-3.0, 0, -2.4), Ry(.2)), CAPB(), dict(DOWN, mouth='flat', eyes='tired'), t)
        return dict(items=items, cam=fc(2.6, .6, sg, 40, 38, 6.8), env=day_env(), ov=[st('MISSED IT', t, d * .2, size=120, y=290)] if sg > .2 else [], cap_y=1600)
    items += character(M(T(-1.2, 0, .6), Ry(.1)), JO, dict(mouth='grin', eyes='happy', larm=(2.8, .1), rarm=(.1, .05), jump=.4 * abs(math.sin(t * 8))), t) + character(M(T(1.2, 0, .6), Ry(-.1)), LEN, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.8, .1), jump=.4 * abs(math.sin(t * 8 + 1))), t) + character(M(T(0, 0, -2.6)), CAPA(), dict(DOWN, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fc(2.4, .4, sg, 40, 36, 7.4), env=day_env(), ov=[(ui.label_tag('THEM 19 - 0 US', bg=(20, 20, 30), fg=(255, 220, 60), size=92), 540, 280)], cap_y=1600)
def s_now(t, d, G):
    sg = t / d; b = sg > .34
    if not b:
        items = street(t) + bus(0, -3.2, t, door=False)
        for i in range(6):
            x = -7 + i * 2.35; items += [box(M(T(x, 5.1, -.82), S(1.0, 1.0, .12)), (SKIN, SKIN2, SKIN3)[i % 3], .2, .12), box(M(T(x, 5.62, -.8), S(1.1, .28, .16)), hexc(('111111', '5c3317', 'd9a441')[i % 3]), 0, .04), box(M(T(x, 4.85, -.74), S(.4, .14, .04)), BLACK)] + [box(M(T(x + s * .2, 5.2, -.74), S(.12, .2, .04)), BLACK) for s in (-1, 1)]
        return dict(items=items, cam=cam((-2.3, 5.2, 13), (-2.3, 4.9, -3), 52), env=day_env(), ov=[st('FULL', t, d * .08, bg=(40, 170, 80), size=140, y=300)] if sg > .08 else [], cap_y=1580)
    q = sg > .74
    items = lounge_(t) + character(M(T(1.5, 0, .9), Ry(-.2)), MUM0, dict(mouth='flat' if not q else 'open', talk=.6 if q and sg < .92 else 0, eyes='open' if not q else 'closed', larm=(.1, .03), rarm=(.1, .05)), t) + character(M(T(-1.7, 0, .3), Ry(.3)), dict(DAD0, beard=hexc('3a2a1d')), dict(DOWN, mouth='flat' if not q else 'shock', eyes='open' if not q else 'wide'), t)
    c = fc(2.6, .6, sg, 40, 36, 8)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (1.5, 5.6, .9), 'FINE.', 'say', 120)] if q else [], cap_y=1600)
def pie(m, half=0): 
    c = hexc('d9a04e'); o = [cyl(M(m, T(0, .25, 0), S(1.5, .5, 1.5)), c), cyl(M(m, T(0, .52, 0), S(1.6, .14, 1.6)), hexc('ecc07a'))] + [box(M(m, T(0, .62, 0), Ry(.785 * j), S(.75, .08, .2)), hexc('fbe3ae'), .1, 0) for j in range(4)]
    return o
def halfpie(h): return [box(M(h, T(0, .05, .45), S(.65, .5, .95)), hexc('d9a04e'), 0, .12), box(M(h, T(0, .33, .45), S(.7, .12, 1.0)), hexc('ecc07a'), 0, .05), box(M(h, T(-.3, .05, .45), S(.08, .36, .75)), hexc('5a2a1a'))]
def s_end(t, d, G):
    sg = t / d; b = sg > .56; Zt = 3.4
    items = kitchen(t) + character(M(T(-1.5, .8, Zt - 1.9), Ry(.15)), JO, dict(mouth='flat' if not b else 'grin', eyes='look' if not b else 'happy', look=(.8, -1), hpitch=.1 if not b else 0, rarm=(.1, .03), larm=(.1, .05) if not b else (1.6, .1), lprop=halfpie if b else None), t) + character(M(T(1.5, .8, Zt - 1.9), Ry(-.15)), LEN, dict(mouth='flat' if not b else 'grin', eyes='look' if not b else 'happy', look=(-.8, -1), hpitch=.1 if not b else 0, larm=(.1, .03), rarm=(.1, .05) if not b else (1.6, .1), rprop=halfpie if b else None), t)
    items += tbl(Zt) + [cyl(M(T(0, 2.42, Zt + .1), S(2.8, .12, 2.8)), WHITE)] + (pie(M(T(0, 2.5, Zt + .2), Rx(.25), S(1.1))) if not b else [])
    return dict(items=items, cam=fc(2.7, Zt - 1, sg, 39, 35, 7.6, .16), env=kenv(), ov=[tag('WOULD YOU TAKE THE LAST ONE?', 270, dark=True, size=48)] if b else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, nobody ever takes the last one. [flat] It's rude.", fn=s_hook, music=1.0, pad=.15, sfx=P((.02, 'boom', .4), (.58, 'thud', .7))),
    dict(say="[n] There's one biscuit left from nineteen seventy four. [flat] People visit it.", fn=s_1974, music=1.0, pad=.15, sfx=P((.05, 'ding', .4), (.66, 'snap', .7))),
    dict(say="[n] The bus always leaves with one empty seat. [flat] Forty people walk behind it.", fn=s_bus, music=1.0, pad=.15, sfx=P((.2, 'pop', .6), (.45, 'whoosh', .4))),
    dict(say="[n] Mum and Dad have been arguing since twenty nineteen. [flat] Nobody will have the last word.", fn=s_word, music=.9, pad=.15, sfx=P((.25, 'snap', .4), (.5, 'snap', .4), (.75, 'snap', .4))),
    dict(say="[up] Me? I'm Lenny. [n] I'm always the last one to get picked. [flat] So I never get picked.", fn=s_me, music=.9, pad=.1, sfx=lambda d, v: [(.05, 'whoosh', .4)] + [(d * (.51 + .09 * i), 'pop', .4) for i in range(5)]),
    dict(say="[n] Every Saturday. [flat] No no, you have him. No, you have him.", fn=s_caps, music=.8, pad=.2, sfx=P((.02, 'whoosh', .3))),
    dict(say="[n] But Christmas Eve, a new girl moves in. [flat] And nobody's told her.", fn=s_new, music=1.0, pad=.1, sfx=P((.02, 'door', .5), (.6, 'thud', .5))),
    dict(say="[drama] She walks into the town hall, and she eats the biscuit.", fn=s_eat, music=.5, pad=.3, sfx=P((.05, 'riser', .5), (.54, 'snap', .8), (.64, 'snap', .6), (.75, 'snap', .5))),
    dict(say="[n] The mayor fainted. [flat] She goes, it's a bit soft.", fn=s_stop, music=.3, pad=.4, sfx=P((.02, 'power_down', .5), (.41, 'boom', .7))),
    dict(say="[fast] Then she takes the last seat. The last parking space. The last roast potato. [flat] Nan had to sit down.", fn=s_spree, music=1.1, pad=.1, sfx=P((.01, 'pop', .6), (.31, 'whoosh', .6), (.52, 'pop', .6), (.74, 'thud', .6))),
    dict(say="[n] The whole town chased her to the football pitch. [flat] And there's one left. Me.", fn=s_chase, music=1.1, pad=.2, sfx=P((.02, 'whoosh', .6), (.56, 'power_down', .4), (.62, 'pop', .5))),
    dict(say="[n] She looks at me. [hype] Everyone shouts, don't! [drama] And she goes, I'll have him.", fn=s_him, music=.4, pad=.9, sfx=P((.32, 'boom', .6), (.64, 'ding', .5))),
    dict(say="[n] I was terrible. We lost nineteen nil. [up] Best day of my life.", fn=s_nil, music=1.1, pad=.2, sfx=P((.2, 'thud', .6), (.52, 'cheer', .7))),
    dict(say="[n] Now the bus is full. And Mum finally had the last word. [flat] It was, fine.", fn=s_now, music=.9, pad=.8, sfx=P((.08, 'ding', .5), (.76, 'boom', .6))),
    dict(say="[n] There's one mince pie left. We both look at it. [flat] Half each.", fn=s_end, music=.8, pad=1.0, sfx=P((.56, 'snap', .6), (.62, 'pop', .4))),
]
