"""Short 109 — 'In this town, every secret you keep turns into a pigeon.' It follows you around. Dad's got one in sunglasses (he won't say); the mayor's got four hundred (it's a hobby); Nan's is sixty years old with a walking stick, and Grandad keeps asking. Robin (10) has never had one: he tells everyone everything. Christmas Eve everybody's hiding presents, so it's pigeons everywhere and Santa has to park in the next town. Mum's pigeon is sat on an egg: he's getting a baby sister, don't tell anyone. His first ever pigeon, tiny. Nan asks what's new: bigger. Dad asks: bigger. By Christmas dinner it's the size of a horse in Grandad's chair; Robin eats eleven sprouts so he can't talk. Mum tells everyone; the pigeon takes off and takes the roof with it. They let him name the baby: Pigeon. Dad's still got his, though. ~65s story."""
import math, random, functools
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v19 import pop
from v21 import GRANDAD, GARY
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from lib4 import SANTA
from v108 import tbl

OUTFILE = 'Short 109 - Every Secret Is A Pigeon.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1090; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'four hundred.': '400.', 'sixty': '60', 'thirty nine.': '39.', 'forty three.': '43.', 'eleven': '11'}
HIGHLIGHT = ['secret', 'pigeon', 'pigeons', '400', '60', 'robin', 'everything', 'egg', 'sister', 'bigger', 'horse', 'sprouts', 'baby', 'roof', 'never', 'tiny', 'santa', 'hobby', 'name', '39', '43', 'anyone', '11']

ROB = dict(skin=SKIN, shirt=hexc('ff7a2a'), sleeve=hexc('ff7a2a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('b5521f'), 'spiky'), scale=.82, seed=1091)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
GOLD = hexc('e0a92e'); GREY = hexc('8b96ab'); DGREY = hexc('5d6780')
MAYOR = dict(skin=SKIN3, shirt=hexc('22283a'), sleeve=hexc('22283a'), tie=hexc('d42a2a'), pants=hexc('22283a'), hair=(hexc('111111'), 'flat'), seed=1092,
             head_extra=lambda hd: [box(M(hd, T(s * .55, -.75, .56), Rz(s * .35), S(.22, 1.5, .06)), GOLD, .25, .03) for s in (-1, 1)] + [cyl(M(hd, T(0, -1.5, .6), Rx(math.pi / 2), S(.7, .1, .7)), GOLD, .3), cyl(M(hd, T(0, 1.9, 0), S(1.1, 1.0, 1.1)), BLACK), cyl(M(hd, T(0, 1.42, 0), S(1.7, .12, 1.7)), BLACK)])
def pig(m, t, seed=0, flap=0.0, bob=1.0, shades=False, cap=False, stick=False, santa=False, col=None, look=0.0, happy=False, peck=0.0):
    """pigeon, ~1.9 tall, faces +z, feet at m's origin"""
    c = col or (GREY, hexc('9aa4b8'), hexc('a79a94'), hexc('7c879e'))[seed % 4]; w = DGREY
    q = t * 7 + seed * 1.7; f = bob * .07 * math.sin(q)
    o = [cyl(M(m, T(s * .24, .2, .05), S(.1, .4, .1)), hexc('f0707a')) for s in (-1, 1)] + [box(M(m, T(s * .24, .04, .16), S(.26, .08, .4)), hexc('f0707a'), 0, .03) for s in (-1, 1)]
    b = M(m, T(0, .85, 0), Rx(peck * .7))
    o += [ball(M(b, Rx(-.35), S(1.15, 1.05, 1.6)), c), ball(M(b, T(0, .08, .28), S(.98, 1.0, 1.0)), lerpv(c, WHITE, .35)), box(M(b, T(0, .12, -.95), Rx(.35), S(.6, .12, .8)), w, 0, .05)]
    for s in (-1, 1):
        if flap > 0: g = M(b, T(s * .5, .25, 0), Rz(s * (.2 + 1.1 * math.sin(t * 22 + seed)) * flap)); o += [box(M(g, T(s * .65, 0, 0), S(1.3, .12, .9)), w, 0, .06), box(M(g, T(s * .5, .02, -.2), S(1.0, .14, .14)), BLACK, 0, 0)]
        else: o += [ball(M(b, T(s * .52, .05, -.15), Rx(-.3), S(.24, .72, 1.3)), w), box(M(b, T(s * .62, .0, -.3), Rx(-.9), S(.08, .14, .55)), BLACK, 0, 0)]
    h = M(b, T(0, .62, .32 + f), Ry(look)); o += [cyl(M(h, T(0, -.05, 0), S(.56, .34, .56)), hexc('2fa77a'), .12), cyl(M(h, T(0, -.2, 0), S(.66, .18, .66)), hexc('9a4fc0'), .12)]
    h = M(h, T(0, .32, .04)); o += [ball(M(h, S(.74)), c), box(M(h, T(0, -.06, .44), Rx(.12), S(.2, .16, .34)), hexc('f2a93a'), 0, .04), box(M(h, T(0, .04, .36), S(.22, .12, .14)), WHITE, 0, .03)]
    for s in (-1, 1): o += [ball(M(h, T(s * .22, .12, .27), S(.24)), hexc('ff8a1f'), .15), ball(M(h, T(s * .25, .12, .36), S(.13 if not happy else .16)), BLACK)]
    if shades: o += [box(M(h, T(s * .2, .12, .38), S(.34, .24, .1)), BLACK, .05, .03) for s in (-1, 1)] + [box(M(h, T(0, .18, .4), S(.2, .07, .08)), BLACK), box(M(h, T(-.15, .18, .44), Rz(-.5), S(.05, .12, .02)), WHITE, .8, 0)]
    if cap: o += [cyl(M(h, T(0, .36, -.02), S(.84, .16, .84)), hexc('6b5a45')), box(M(h, T(0, .31, .42), S(.66, .07, .36)), hexc('4f4233'), 0, .03)]
    if santa: o += [cyl(M(h, T(0, .3, 0), S(.76, .16, .76)), WHITE), cyl(M(h, T(0, .5, 0), S(.5, .3, .5)), hexc('d42a2a')), ball(M(h, T(.1, .74, -.1), S(.22)), WHITE)]
    if stick: o += [cyl(M(m, T(.62, .62, .55), Rz(-.06), S(.1, 1.25, .1)), hexc('6b4423')), box(M(m, T(.52, 1.24, .55), S(.34, .1, .1)), hexc('6b4423'))]
    return o
def street(t, n=20, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 18) if n else [])
def night(**k): return env(nightenv(), sun_col=(.7, .66, .82), amb_sky=(.56, .54, .68), **k)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.04): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def puff(x, y, z, k): return [ball(M(T(x + math.cos(a) * 1.3 * k, y + math.sin(a) * 1.3 * k, z), S(.9 * (1 - k))), WHITE, .4) for a in [i * .9 for i in range(7)]] if 0 < k < 1 else []

def s_hook(t, d, G):
    sg = t / d; b = sg > .44; F = folk(3); H = folk(4)
    items = street(t)
    items += character(M(T(1.4, 0, .8), Ry(-.6 if not b else -.1)), F, dict(mouth='smile' if not b else 'shock', eyes='look' if not b else 'wide', talk=0 if b else .8, larm=(2.25, -.25) if not b else (.1, .03), rarm=(.1, .05), look=(0, 0) if not b else (-1, -1)), t)
    if not b: items += character(M(T(-1.1, 0, .9), Ry(.5)), H, dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(.1, .03)), t)
    else: items += puff(-1.1, 1.6, 1.1, (sg - .44) / .14) + pig(M(T(-1.1, 0, 1.2), Ry(.2), S(1.7 * eout((sg - .44) / .07))), t, flap=1 if sg < .56 else 0)
    if sg > .76: items += []
    return dict(items=items, cam=fc(2.5, .8, sg, 41, 37, 8.2), env=day_env(), ov=[tag('IN THIS TOWN', 170)] + ([st('1 SECRET = 1 PIGEON', t, d * .5, size=84, y=330)] if b else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .46
    items = kitchen(t) + character(M(T(-1.0, 0, 4.3), Ry(.1)), DAD0, dict(mouth='flat', eyes='open' if not b else 'look', look=(0, 0) if not b else (-1.4, .3), larm=(.1, .05), rarm=(.1, .05), sweat=b), t) + pig(M(T(1.5, 0, 4.6), Ry(-.15), S(1.75)), t, shades=True, bob=.4)
    return dict(items=items, cam=fc(2.4, 4.2, sg, 40, 36, 7.8), env=kenv(), ov=[st('NO COMMENT', t, d * .55, size=110, y=300)] if sg > .55 else [], cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .5; r = random.Random(4)
    items = street(t, 0) + character(M(T(0, 0, 1.2)), MAYOR, dict(mouth='grin', talk=1 if b else 0, eyes='happy' if b else 'open', larm=(.5, .9), rarm=(.5, .9) if not b else (2.4 + .2 * math.sin(t * 9), .4)), t)
    for i in range(54):
        x, z = r.uniform(-6, 6), r.uniform(-8, 3.2)
        if abs(x) < 1.6 and z > -.4: x += math.copysign(1.9, x)
        items += pig(M(T(x, 0, z), Ry(r.uniform(-.5, .5)), S(r.uniform(.8, 1.15))), t, i)
    items += pig(M(T(-1.9, 3.62, 1.2), S(.6)), t, 1) + pig(M(T(1.5, 4.0, 1.0), S(.6)), t, 2) if not b else pig(M(T(-1.9, 3.62, 1.2), S(.6)), t, 1)
    return dict(items=items, cam=fc(3.2, 0, sg, 42, 38, 8.4, .26), env=day_env(), ov=[st("IT'S A HOBBY", t, d * .62, size=104, y=270)] if sg > .62 else [tag('THE MAYOR', 250, size=76)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .6
    items = lounge_(t) + character(M(T(-2.0, 0, .2), Ry(.25)), GD, dict(mouth='flat' if not b else 'open', talk=1 if b else 0, eyes='open' if not b else 'wide', brows='angry' if b else None, larm=(.1, .05), rarm=(.1, .05) if not b else (1.5, -.3)), t)
    items += character(M(T(2.0, 0, .2), Ry(-.2)), NAN0, dict(mouth='smile', eyes='happy' if b else 'closed', larm=(.8, -.2), rarm=(.1, .05), hyaw=.0 if not b else .5), t) + pig(M(T(0, 0, 1.7), Ry(.1), S(1.35)), t, 2, cap=True, stick=True, bob=.3, col=hexc('b4b6be'))
    c = fc(2.9, .5, sg, 40, 37, 8)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (-2.0, 5.4, .2), 'WHO IS IT?', 'say', 70)] if b else [st('60 YEARS OLD', t, d * .25, size=100, y=290)] if sg > .25 else [], cap_y=1580)
def s_me(t, d, G):
    sg = t / d; b = sg > .52
    items = street(t)
    if not b: items += character(M(T(0, 0, 1.4)), ROB, dict(mouth='smile' if sg < .3 else 'grin', eyes='open', larm=(.1, .05) if sg < .22 else (.6, .9), rarm=(2.4 + .3 * math.sin(t * 9), .3) if sg < .22 else (.6, .9)), t); c = fc(1.9, 1.4, sg, 39, 36, 6.8)
    else:
        mega = lambda h: [cyl(M(h, T(0, .1, .5), Rx(math.pi / 2), S(.5, .9, .5)), hexc('e8202c'), .1), cyl(M(h, T(0, .1, 1.1), Rx(math.pi / 2), S(1.2, .4, 1.2)), WHITE, .1)]
        items += character(M(T(-1.5, 0, 1.6), Ry(.15)), ROB, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(2.7, .25), jump=.15 * abs(math.sin(t * 10))), t) + character(M(T(1.5, 0, .8), Ry(-.2)), MUM0, dict(mouth='shock', eyes='wide', brows='angry', larm=(.6, .5), rarm=(.6, .5)), t)
        c = fc(2.6, 1.2, sg, 40, 37, 7.8)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('ROBIN, 10', 250, size=76)] if sg < .24 else [(ui.label_tag('PIGEONS: 0', bg=(20, 20, 30), fg=(255, 220, 60), size=96), 540, 290, 1.0, pop(t, d * .24))] if not b else [bub(c, (-1.5, 4.5, 1.6), "SHE'S 43!", 'say', 84)] if sg > .74 else [], cap_y=1600, shake=.06 if sg > .74 else 0)
def s_eve(t, d, G):
    sg = t / d; b = sg > .56; r = random.Random(8)
    if not b:
        items = street(t, 40, True)
        for i, x in enumerate((-2.9, 0, 2.9)):
            items += character(M(T(x, 0, .4 + .3 * (i % 2)), Ry(-.08 * x)), (DAD0, folk(7), GARY)[i], dict(mouth='flat', eyes='look', look=(1 if i % 2 else -1, 0), larm=(1.15, -.25), rarm=(1.15, -.25)), t) + gift(M(T(x, 2.6, 1.9 + .3 * (i % 2))), hexc(('d42a2a', '2f7de0', '3a8f4a')[i]), s=1.3)
        for i in range(18): items += pig(M(T(r.uniform(-5, 5), 0, r.uniform(2.0, 3.4)), Ry(r.uniform(-.6, .6)), S(.75)), t, i, santa=i % 3 == 0)
        return dict(items=items, cam=fc(3.7, .6, sg, 41, 39, 8.4, .12), env=night(), ov=[tag('CHRISTMAS EVE', 250, size=66)], cap_y=1600)
    # roof covered in pigeons, Santa above
    items = ground(hexc('dfe6f0')) + stars() + [box(M(T(0, 0, -1), S(13, 9, 8)), hexc('8c5a4a'), 0, .05), box(M(T(0, 4.7, -1), S(14, .7, 9)), hexc('eef2f8'), 0, .1), box(M(T(4.4, 6.2, -2), S(1.8, 3, 1.8)), hexc('a0523d'), 0, .05)]
    for i in range(44): items += pig(M(T(-5.8 + (i % 11) * 1.16, 5.05, 2.6 - (i // 11) * 1.6), Ry(r.uniform(-.4, .4)), S(.8)), t, i)
    y = 8.2 + .3 * math.sin(t * 4)
    items += [box(M(T(-.2, y, -.6), S(5.2, 1.5, 2.2)), hexc('c8202c'), .05, .3), box(M(T(-.2, y - 1.0, .3), S(6, .2, .2)), GOLD, .3, .05), ball(M(T(-2.0, y + 1.3, -1), S(2.0, 2.4, 1.8)), hexc('6b4423'))] + character(M(T(.8, y - 1.6, -.7), Ry(.1)), SANTA, dict(mouth='shock', eyes='wide', brows='sad', larm=(2.3, .5), rarm=(2.3, .5)), t)
    return dict(items=items, cam=cam((0, 11, 21), (0, 9.6, 0), 45), env=night(), ov=[st('NO PARKING', t, d * .68, size=120, y=230)] if sg > .68 else [], cap_y=1600)
def egg(m): return [ball(M(m, T(0, .42, 0), S(.7, .88, .7)), hexc('fff4dc'), .15)]
def nest(m): return [cyl(M(m, T(0, .15, 0), S(2.0, .3, 2.0)), hexc('a8763a')), cyl(M(m, T(0, .34, 0), S(1.5, .1, 1.5)), hexc('7a5226'))] + [box(M(m, T(math.sin(a) * .9, .3, math.cos(a) * .9), Ry(a + 1.2), Rz(.2), S(.9, .12, .12)), hexc('c89448')) for a in [i * .7 for i in range(9)]]
def s_egg(t, d, G):
    sg = t / d; b = sg > .58; u = ease((sg - .58) / .14)
    items = lounge_(t) + character(M(T(-1.9, 0, .9), Ry(.35)), ROB, dict(mouth='flat' if not b else 'shock', eyes='open' if not b else 'wide', larm=(.1, .05), rarm=(.1, .05), hpitch=.05), t)
    n = M(T(1.2, 0, 1.3)); items += nest(n) + egg(M(n, T(0, .3, 0))) + pig(M(n, T(0, .3 + 1.1 * u, -.15), Ry(-.3), S(1.6)), t, 1, flap=.6 if b else 0)
    return dict(items=items, cam=fc(2.5, 1.0, sg, 40, 35, 6.8), env=cosy(t), ov=[st('AN EGG?!', t, d * .7, size=124, y=300)] if sg > .7 else [tag("MUM'S PIGEON", 250, size=72)], cap_y=1600)
def s_tell(t, d, G):
    sg = t / d; b = sg > .42
    items = lounge_(t) + character(M(T(1.3, 0, .5), Ry(-.55 if sg < .85 else -.3)), MUM0, dict(mouth='smile', talk=.8 if sg < .85 else 0, eyes='happy', larm=(1.2, -.3) if sg < .6 else (2.2, -.25), rarm=(.1, .05), hroll=-.06), t)
    items += character(M(T(-1.1, 0, 1.2), Ry(.35 if not b else .05)), ROB, dict(mouth='smile' if not b else 'grin', eyes='open' if not b else 'wide', larm=(.1, .05) if not b else (2.2, .4), rarm=(.1, .03), jump=.15 * abs(math.sin(t * 9)) if .42 < sg < .7 else 0), t)
    c = fc(2.4, .8, sg, 39, 36, 7.8)
    return dict(items=items, cam=c, env=cosy(t), ov=[(ui.label_tag('BABY SISTER', bg=(255, 120, 170), fg=(255, 255, 255), size=100), 540, 280, 1.0, pop(t, d * .36))] if .36 < sg < .68 else [st('TELL NOBODY', t, d * .68, size=112, y=290)] if sg >= .68 else [], cap_y=1600)
def s_first(t, d, G):
    sg = t / d; k = eout((sg - .18) / .1)
    items = lounge_(t) + character(M(T(0, 0, .7)), ROB, dict(mouth='shock' if sg > .2 else 'flat', eyes='wide', look=(.5, -1), hpitch=.12, hyaw=.2, larm=(.1, .05), rarm=(.1, .05)), t) + puff(1.5, .8, 1.7, (sg - .18) / .2)
    if k > 0: items += pig(M(T(1.5, 0, 1.7), Ry(-.25), S(.62 * k)), t, happy=True)
    return dict(items=items, cam=fc(1.9, 1.0, sg, 38, 33, 6, .1), env=cosy(t), ov=[(ui.label_tag('PIGEONS: 1', bg=(20, 20, 30), fg=(255, 220, 60), size=96), 540, 290, 1.0, pop(t, d * .24))] if sg > .24 else [], cap_y=1560)
def grow_shot(t, d, who, s0, s1, line, rm, e, dz):
    sg = t / d; b = sg > .56; s = lerp(s0, s1, eout((sg - .56) / .08)) * (1 + .06 * math.sin(t * 30) * (b and sg < .75))
    items = rm(t) + character(M(T(-2.5, 0, dz - .3), Ry(.4)), who, dict(mouth='smile', talk=1 if sg < .5 else 0, eyes='open' if not b else 'wide', larm=(.1, .05), rarm=(.9, .1)), t)
    items += character(M(T(-.1, 0, dz + .7), Ry(-.15)), ROB, dict(DOWN, mouth='flat' if not b else 'shock', eyes='wide', sweat=True, look=(-1, 0) if not b else (1, .2)), t) + pig(M(T(2.1, 0, dz), Ry(-.25), S(s)), t, happy=True, flap=.5 if b and sg < .72 else 0)
    c = fc(3.1, dz, sg, 41, 38, 8)
    return dict(items=items, cam=c, env=e, ov=[bub(c, (-2.5, 5.3 if who is DAD0 else 5.0, dz), line, 'say', 66)] if sg < .56 else [st('BIGGER', t, d * .58, size=130, y=290)], cap_y=1600, shake=.12 if .56 < sg < .7 else 0)
def s_ask1(t, d, G): return grow_shot(t, d, NAN0, .62, 1.6, "WHAT'S NEW,|LOVE?", lounge_, cosy(t), .4)
def s_ask2(t, d, G): return grow_shot(t, d, DAD0, 1.6, 2.5, 'ANY NEWS,|MATE?', kitchen, kenv(), 4.4)
Z = 3.4
def table_fam(t, p=None, big=3.1, flap=0.0, py=0.0, rob=None, mum=None, roof=True):
    """Christmas dinner: pigeon at the back in Grandad's chair"""
    items = (kitchen(t) if roof else []) + pig(M(T(1.5, .6 + py, Z - 4.3), Ry(-.1), S(big)), t, happy=True, flap=flap, santa=True)
    items += character(M(T(-3.0, .4, Z - 2.1), Ry(.2)), MUM0, dict(dict(DOWN, mouth='smile', eyes='open'), **(mum or p or {})), t) + character(M(T(3.1, .4, Z - 2.1), Ry(-.2)), NAN0, dict(dict(DOWN, mouth='flat', eyes='open'), **(p or {})), t)
    items += character(M(T(-.6, .75, Z - 1.9)), ROB, dict(dict(DOWN, mouth='flat', eyes='wide', sweat=True), **(rob or {})), t) + tbl(Z) + turkey(M(T(1.5, 2.36, Z), S(.7))) + [cyl(M(T(-.6, 2.4, Z + .3), S(1.9, .1, 1.9)), WHITE)]
    return items
from lib4 import turkey
from v104 import sprout
def s_horse(t, d, G):
    sg = t / d; b = sg > .58
    items = table_fam(t, dict(hyaw=.0 if not b else 0, mouth='flat', eyes='open'))
    if b: items = table_fam(t, dict(mouth='flat', eyes='look', look=(0, 0)), mum=dict(hyaw=.6, eyes='wide'))
    return dict(items=items, cam=fc(3.4, Z - 1.5, sg, 43, 39, 10.6, .1), env=kenv(), ov=[st("SIZE: HORSE", t, d * .3, size=110, y=200)] if sg > .3 else [tag('CHRISTMAS DINNER', 200, size=62)], cap_y=1640)
PURP = dict(ROB, skin=hexc('a06ad0'))
def cheeks(hd): return [ball(M(hd, T(s * .62, .38, .35), S(.75, .7, .75)), hexc('a06ad0')) for s in (-1, 1)]
def s_hold(t, d, G):
    sg = t / d; n = int(min(11, max(0, (sg - .42) / .045)))
    s = PURP if sg > .2 else ROB
    if sg > .5: s = dict(PURP, head_extra=cheeks)
    q = .05 * math.sin(t * 40) * (sg > .2)
    items = kitchen(t) + pig(M(T(1.9, .3, Z - 3.4), Ry(-.2), S(2.6)), t, happy=True, santa=True) + character(M(T(q - .5, .75, Z - 1.8)), s, dict(mouth='flat', eyes='wide', sweat=True, larm=(.1, .05), rarm=(2.0, -.5) if sg > .42 and int(t * 8) % 2 else (1.4, -.2), rprop=(lambda h: sprout(M(h, T(0, -.2, .1), S(.6)))) if sg > .42 else None), t) + tbl(Z) + [cyl(M(T(-.5, 2.4, Z + .1), S(2.2, .1, 2.2)), WHITE)]
    r = random.Random(2)
    for i in range(11 - n): items += sprout(M(T(-.5 + r.uniform(-.7, .7), 2.4 + .3 * (i % 3), Z + .1 + r.uniform(-.6, .6)), S(.55)))
    return dict(items=items, cam=fc(2.1, Z - 1.5, sg, 38, 33, 7.6, .12), env=kenv(), ov=[(ui.label_tag(f'SPROUTS: {n}', bg=(20, 20, 30), fg=(140, 240, 90), size=100), 540, 250)] if sg > .42 else [], cap_y=1600, shake=.08)
def s_mum(t, d, G):
    sg = t / d; b = sg > .5
    sh = dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(.1, .05)) if b else dict(mouth='flat', eyes='open')
    items = table_fam(t, sh, mum=dict(mouth='open', talk=1 if sg < .8 else 0, eyes='happy', jump=.5 * ease(sg / .12), larm=(2.9, .08), rarm=(.1, .05), tear=True), rob=dict(mouth='pant', eyes='closed') if b else None)
    return dict(items=items, cam=fc(3.7, Z - 1.5, sg, 42, 40, 9.6, .1), env=kenv(), ov=[(ui.label_tag("WE'RE HAVING A BABY!", bg=(255, 120, 170), fg=(255, 255, 255), size=66), 540, 230, 1.0, pop(t, d * .2))] if sg > .2 else [], cap_y=1640)
def s_roof(t, d, G):
    sg = t / d; b = sg > .42; k = max(0, (sg - .3) / .7); y = 8 * k * k + 2.0 * ease(sg / .3)
    items = ground(hexc('dfe6f0')) + stars() + snow(t, (0, 0, 0), 60, 20)
    items += [box(M(T(0, 3, -4), S(11, 6, .4)), hexc('a85a48'), 0, .03)] + [box(M(T(s * 5.5, 3, -1), S(.4, 6, 6.4)), hexc('a85a48'), 0, .03) for s in (-1, 1)] + [box(M(T(0, 1.0, 2.2), S(11, 2.0, .4)), hexc('a85a48'), 0, .03)]
    for i, (x, s) in enumerate(((-3.6, MUM0), (-1.2, ROB), (1.2, DAD0), (3.5, NAN0))): items += character(M(T(x, .9, .8)), s, dict(mouth='shock' if i != 1 else 'grin', eyes='wide', hpitch=-.35, larm=(.1, .05), rarm=(2.8, .15) if i == 1 else (.1, .05)), t)
    items += pig(M(T(0, 4.6 + y, -1), Rx(.1), S(2.4)), t, flap=1, happy=True, santa=True)
    rf = M(T(0, 10.1 + y, -1), Rz(.06 * math.sin(t * 6))); items += [box(M(rf, T(s * 3.0, 0, 0), Rz(-s * .5), S(7.2, .6, 8)), hexc('7a3a30'), 0, .05) for s in (-1, 1)] + [box(M(rf, T(s * 3.0, .38, 0), Rz(-s * .5), S(7.0, .25, 8.2)), WHITE, .1, .05) for s in (-1, 1)] + [box(M(rf, T(3.2, 1.6, 0), S(1.2, 2.6, 1.2)), hexc('a0523d'))]
    c = cam((0, 8.6 + .25 * y, 25), (0, 7 + .5 * min(y, 10), 0), 46)
    return dict(items=items, cam=c, env=env(NIGHT, sun_dir=(-.3, -.5, -1), sun_col=(.8, .74, .8), amb_sky=(.6, .58, .7), amb_gnd=(.5, .46, .5)), ov=[st('THERE GOES THE ROOF', t, d * .62, size=80, y=1330)] if sg > .62 else [], cap_y=1640, shake=.2 if sg < .4 else .05)
def baby(m, t): return [ball(M(m, S(1.3, 1.0, 1.9)), hexc('ffb0cc')), ball(M(m, T(0, .2, .95), S(.85)), SKIN)] + [ball(M(m, T(s * .17, .3, 1.33), S(.11, .14, .08)), BLACK) for s in (-1, 1)] + [box(M(m, T(0, .08, 1.37), S(.2, .05, .04)), BLACK, 0, 0)]
def cot(m, t): # cradle facing camera with baby sat up
    o = [box(M(m, T(0, 1.2, 0), S(3.0, 1.4, 2.0)), WHITE, 0, .15), box(M(m, T(0, 1.95, 0), S(2.6, .3, 1.6)), hexc('ffb0cc'), 0, .1)]
    return o + character(M(m, T(0, 1.3, 0), S(.62)), dict(skin=SKIN, shirt=hexc('ffb0cc'), sleeve=hexc('ffb0cc'), pants=hexc('ffb0cc'), seed=1099, head_extra=lambda hd: [box(M(hd, T(0, 1.3, 0), S(.1, .4, .1)), hexc('b5521f')), box(M(hd, T(.1, 1.45, 0), Rz(-.7), S(.1, .35, .1)), hexc('b5521f'))]), dict(mouth='smile', eyes='wide', larm=(.9, .5), rarm=(.9 + .5 * math.sin(t * 8), .5)), t)
@functools.lru_cache(maxsize=2)
def nameplate():
    return ui.label_tag("HELLO, I'M PIGEON", bg=(255, 120, 170), fg=(255, 255, 255), size=84)
def s_name(t, d, G):
    sg = t / d; b = sg > .56
    items = lounge_(t) + character(M(T(-2.1, 0, .2), Ry(.2)), ROB, dict(mouth='smile' if not b else 'grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05) if not b else (2.7, .2)), t) + character(M(T(2.1, 0, -.2), Ry(-.2)), MUM0, dict(mouth='smile' if not b else 'flat', eyes='happy' if not b else 'tired', larm=(.1, .05), rarm=(.1, .05)), t) + cot(M(T(0, 0, 1.4)), t)
    return dict(items=items, cam=fc(2.8, .4, sg, 40, 35, 7.2), env=cosy(t), ov=[(nameplate(), 540, 290, 1.0, pop(t, d * .6))] if sg > .6 else [], cap_y=1600)
def s_end(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t) + character(M(T(-1.3, 0, .6), Ry(.1)), DAD0, dict(DOWN, mouth='flat' if not b else 'smile', eyes='look', look=(1.2, 0) if not b else (-1.2, 0), sweat=True), t) + pig(M(T(1.3, 0, 1.0), Ry(-.1), S(1.9)), t, shades=True, bob=.4, look=0 if not b else -.5)
    return dict(items=items, cam=fc(2.4, .8, sg, 39, 34, 7.6), env=cosy(t), ov=[tag('HOW MANY PIGEONS DO YOU HAVE?', 270, dark=True, size=44)] if sg > .5 else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every secret you keep, [flat] turns into a pigeon.", fn=s_hook, music=1.0, pad=.15, sfx=P((.02, 'boom', .4), (.44, 'pop', .8), (.5, 'huss', .3))),
    dict(say="[n] Dad's got one. [flat] He won't say what it's about.", fn=s_dad, music=1.0, pad=.1, sfx=P((.55, 'thud', .6))),
    dict(say="[n] The mayor's got four hundred. [flat] He says it's a hobby.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.62, 'ding', .5))),
    dict(say="[n] Nan's is sixty years old. [flat] Grandad keeps asking.", fn=s_nan, music=1.0, pad=.15, sfx=P((.25, 'pop', .5), (.6, 'snap', .4))),
    dict(say="[up] Me? I'm Robin. [n] I've never had one. [flat] I tell everyone, everything. [n] Mum says she's thirty nine. [flat] She's forty three.", fn=s_me, music=1.0, pad=.15, sfx=P((.02, 'whoosh', .4), (.24, 'pop', .5), (.74, 'boom', .6))),
    dict(say="[n] But Christmas Eve, everyone's hiding presents. [flat] So, pigeons. Santa had to park in the next town.", fn=s_eve, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.56, 'whoosh', .5), (.68, 'buzz', .5))),
    dict(say="[n] Then I saw Mum's pigeon. [drama] It was sat on an egg.", fn=s_egg, music=.6, pad=.3, sfx=P((.05, 'riser', .4), (.6, 'pop', .7))),
    dict(say="[whisper] You're getting a baby sister. [whisper] Don't tell anyone.", fn=s_tell, music=.4, pad=.2, sfx=P((.36, 'ding', .5), (.68, 'thud', .5))),
    dict(say="[n] And there it was. My first ever pigeon. [flat] It was tiny.", fn=s_first, music=.8, pad=.1, sfx=P((.18, 'pop', .8))),
    dict(say="[n] Then Nan asked what's new. [flat] It got bigger.", fn=s_ask1, music=1.0, pad=.1, sfx=P((.56, 'boom', .7), (.57, 'pop', .5))),
    dict(say="[n] Dad asked if there's any news. [flat] Bigger.", fn=s_ask2, music=1.0, pad=.25, sfx=P((.56, 'boom', .9), (.57, 'pop', .5))),
    dict(say="[n] By Christmas dinner, it's the size of a horse. [flat] It's in Grandad's chair. [n] Everyone's looking at me.", fn=s_horse, music=.9, pad=.1, sfx=P((.3, 'boom', .7))),
    dict(say="[drama] I hold my breath. I go purple. [fast] I eat eleven sprouts, so I can't talk.", fn=s_hold, music=.7, pad=.3, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d * (.44 + i * .045), 'pop', .35) for i in range(11)]),
    dict(say="[n] Then Mum stands up. [hype] We're having a baby!", fn=s_mum, music=.5, pad=.7, sfx=P((.22, 'ding', .5), (.5, 'cheer', .7))),
    dict(say="[n] And my pigeon flew away. [flat] It took the roof with it.", fn=s_roof, music=1.1, pad=.5, sfx=P((.02, 'whoosh', .7), (.3, 'boom', 1.0), (.62, 'thud', .5))),
    dict(say="[n] First secret I ever kept. So they let me pick the baby's name. [flat] She's called Pigeon.", fn=s_name, music=.8, pad=.3, sfx=P((.6, 'ding', .6))),
    dict(say="[n] Dad's still got his, though. [flat] How many have you got?", fn=s_end, music=.8, pad=.35, sfx=P((.5, 'pop', .4))),
]
