"""Short 104 — 'In this town, every time you say something nice about something, it gets bigger.' Nan said lovely sprout; Mum told Dad she liked his nose, once; Mr Hale's nice pencil needs a crane; the baby next door is adorable, he's eight foot two. Max (10) is the rudest kid in town: everything he owns is tiny. Christmas Eve Nan gets a kitten. Everyone comes to see him: aww, so cute, who's a good boy. By teatime he's sat on the town hall. The mayor shouts 'nice kitty!' (don't say that). He's looking at the moon like it's a ball. The whole town turns round and looks at Max. 'Your breath stinks. Your tail's wonky. You're basically a fat sock.' He shrinks and shrinks, then he looks at Max; so when nobody's listening: 'you're alright, you.' Perfect size. Then the whole town cheers: well done Max, what a lovely boy. Oh no. He's forty foot tall. Quick, somebody say something horrible about my jumper. ~70s story."""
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
from v95 import classr

OUTFILE = 'Short 104 - Compliments Make Things Bigger.mp4'
HOOK = None
MUSIC = 'party'; BPM = 110; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1040; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'eight foot two.': '8 foot 2.', 'forty foot': '40 foot'}
HIGHLIGHT = ['adorable', 'alright', 'ball', 'bigger', 'boy', 'crane', 'cute', 'foot', 'hall', 'horrible', 'jumper', 'kitten', 'kitty', 'max', 'me', 'moon', 'nice', 'no', 'nose', 'once', 'pencil', 'perfect', 'rudest', 'smaller', 'sock', 'stinks', 'tiny', 'wonky']

MAX = dict(skin=SKIN2, shirt=hexc('2e9b4a'), sleeve=hexc('2e9b4a'), stripe=hexc('ff4fa0'), pants=hexc('3a3f52'), hair=(hexc('1a1210'), 'curly'), scale=.82, seed=1041)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
MAYOR = dict(skin=SKIN, shirt=hexc('7a1f2a'), sleeve=hexc('7a1f2a'), pants=hexc('22283a'), hair=(hexc('cccccc'), 'flat'), seed=1042, head_extra=lambda hd: [cyl(M(hd, T(0, 1.4, 0), S(2.0, .12, 2.0)), BLACK), cyl(M(hd, T(0, 1.9, 0), S(1.3, 1.0, 1.3)), BLACK)] + [ball(M(hd, T(.75 * math.sin(a), -.45 - .35 * math.cos(a), .62), S(.24)), hexc('f2c230'), .2) for a in [i * .45 - 1.35 for i in range(7)]])
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
FUR = hexc('f08a2c'); FUR2 = hexc('c8641a'); CRM = hexc('ffe6c4')

def cat(m, t, mood='happy', look=(0, 0), paw=0.0, talk=0.0, tail=1.0, hp=0.0, hy=0.0, bow=True):
    """sitting cat at m, faces +z, ~4.4 tall, ~2.6 wide. paw 0..1 lifts the right paw"""
    o = [box(M(m, T(0, 1.15, -.35), S(2.3, 2.3, 2.2)), FUR, 0, .45), box(M(m, T(0, 1.5, .55), S(1.5, 1.7, .7)), CRM, 0, .25)]
    o += [box(M(m, T(0, .7 + i * .62, -1.42), S(1.7, .25, .12)), FUR2, 0, .04) for i in range(3)]
    for s in (-1, 1):
        o += [box(M(m, T(s * 1.0, .4, .35), S(.75, .8, 1.5)), FUR, 0, .2)]
        if s > 0 and paw > 0: g = M(m, T(1.25, 1.9, .6), Rz(-.75 * paw), Rx(-2.6 * paw)); o += [box(M(g, T(0, -.8, 0), S(.6, 1.8, .6)), FUR, 0, .15), box(M(g, T(0, -1.7, .05), S(.66, .45, .7)), CRM, 0, .15)]
        else: o += [box(M(m, T(s * .5, .85, .95), S(.58, 1.7, .6)), FUR, 0, .15), box(M(m, T(s * .5, .2, 1.1), S(.64, .42, .85)), CRM, 0, .15)]
    for i in range(6):
        a = .5 * math.sin(t * 2.6 + i * .5) * tail; o.append(box(M(m, T(1.15 + .28 * i + .1 * a, .5 + .42 * i + .05 * i * i * .5, -1.0 + a * .3), S(.5, .62, .5)), FUR if i % 2 == 0 else FUR2, 0, .14))
    h = M(m, T(0, 2.45, .25), Ry(hy), Rx(hp), T(0, .75, 0)); o.append(box(M(h, S(2.35, 1.8, 1.8)), FUR, 0, .4))
    fl = mood in ('sad', 'shock')
    for s in (-1, 1):
        e = M(h, T(s * .78, .85 if not fl else .72, 0), Rz(-s * (.25 if not fl else 1.0))); o += [box(M(e, T(0, .22, 0), Rz(math.pi / 4), S(.72, .72, .35)), FUR, 0, .05), box(M(e, T(0, .22, .16), Rz(math.pi / 4), S(.42, .42, .1)), hexc('ffb0b8'), 0, .02)]
        x = s * .68
        if mood == 'happy': o += [box(M(h, T(x + q * .13, .12, .93), Rz(-q * .65), S(.36, .1, .05)), BLACK, 0, 0) for q in (-1, 1)]
        else:
            r = .62 if mood in ('wide', 'sad') else .5
            o += [box(M(h, T(x, .12, .91), S(r, r + .06, .05)), WHITE if mood != 'wide' else hexc('d8f28a'), .25, 0), box(M(h, T(x + look[0] * .12, .1 + look[1] * .12, .95), S(r * .62, r * .78, .05)), BLACK, 0, 0), box(M(h, T(x + look[0] * .12 + .08, .22 + look[1] * .12, .985), S(.12, .13, .03)), WHITE, .4, 0)]
        if mood == 'sad': o.append(box(M(h, T(x, .58, .93), Rz(-.35 * s), S(.5, .09, .05)), FUR2, 0, 0))
        if mood == 'shock': o.append(box(M(h, T(x, .55, .93), S(.45, .09, .05)), FUR2, 0, 0))
        o += [box(M(h, T(s * 1.2, -.22 + q * .16, .88), Rz(s * q * .16), S(.75, .04, .04)), WHITE, .2, 0) for q in (-1, 0, 1)]
    o += [box(M(h, T(0, -.4, .95), S(.85, .5, .22)), CRM, 0, .1), box(M(h, T(0, -.16, 1.09), S(.28, .18, .08)), hexc('ff7f8a'), 0, .03)]
    op = talk * abs(math.sin(t * 13))
    o.append(box(M(h, T(0, -.45 - .06 * op, 1.08), S(.3 if op > .2 or mood in ('shock',) else .4, .07 + .22 * op + (.14 if mood == 'shock' else 0), .05)), (.3, .05, .06), 0, 0))
    o += [box(M(h, T(0, .72 - .0, .92), S(.16, .4, .03)), FUR2, 0, 0)] + [box(M(h, T(s * .32, .76, .92), S(.14, .28, .03)), FUR2, 0, 0) for s in (-1, 1)]
    if bow: o += [box(M(m, T(0, 2.25, .45), S(1.7, .22, 1.6)), hexc('d42a2a'), 0, .06)] + [box(M(m, T(s * .42, 2.12, 1.3), Rz(s * .35), S(.7, .5, .2)), hexc('d42a2a'), .05, .08) for s in (-1, 1)]
    return o
def street(t, n=20, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 20) if n else [])
def night(**k): return env(nightenv(), sun_col=(.7, .66, .82), amb_sky=(.56, .54, .68), **k)
def grow(sg, pts):
    """stepwise scale: pts=[(t,size)]"""
    v = pts[0][1]
    for (a, s0), (b, s1) in zip(pts, pts[1:]):
        k = min(1, max(0, (sg - b) / .06)); v = lerp(v, s1, eout(k)) if sg > b else v
    return v
def hall(x, z, t, lit=True):
    c = hexc('d8c49a'); o = [box(M(T(x, 5, z), S(18, 10, 9)), c, 0, .1), box(M(T(x, 10.4, z), S(19.5, 1, 10.4)), WHITE, 0, .15), box(M(T(x, 1.9, z + 4.55), S(2.6, 3.8, .15)), hexc('5a2f1f'), 0, .03)]
    o += [cyl(M(T(x + q, 5, z + 5.0), S(.9, 9.6, .9)), WHITE) for q in (-7.5, -4.5, 4.5, 7.5)] + [box(M(T(x + q, 5.6, z + 4.55), S(1.6, 2.8, .12)), (1, .86, .5), .8, .02) for q in (-6, -2.6, 2.6, 6)]
    return o + [box(M(T(x, 8.2, z + 4.7), S(6.4, 1.2, .2)), hexc('2f4f8f'), .05, .05)]

def sprout(m): return [ball(M(m, T(0, .5, 0), S(1)), hexc('5fae3a')), ball(M(m, T(-.12, .52, .1), S(.92, .95, .92)), hexc('7cc850')), ball(M(m, T(.14, .5, .12), S(.86, .9, .9)), hexc('6aba44'))] + [cyl(M(m, T(0, .02, 0), S(.4, .16, .4)), hexc('d8e8a8'))]
def s_hook(t, d, G):
    sg = t / d; s = grow(sg, [(0, .7), (.3, 1.4), (.55, 2.6), (.8, 4.4)])
    items = kitchen(t) + dining_table(1.3, .2, 5.4, 3) + sprout(M(T(1.4, 3.15, .2), Rz(.03 * math.sin(t * 30) if s > 2 else 0), S(s)))
    items += character(M(T(-2.3, 0, 1.0), Ry(.45)), NAN0, dict(mouth='smile', talk=1 if sg < .75 else 0, eyes='happy' if sg < .7 else 'wide', hyaw=.1, larm=(.2, .1), rarm=(1.5 + .2 * math.sin(t * 8), -.1)), t)
    c = frame_cam([(-3.1, 0, .5), (3.4, 0, .5)], (0, .1, 1), fov=lerp(40, 41, sg), margin=1.04, height=9)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('IN THIS TOWN', 150)] + [bub(c, (-2.2, 5.3, 1), 'LOVELY|SPROUT', 'say', 72, t=t, t0=d * .2)] * (.2 < sg < .8) + [st('+ BIGGER', t, d * .82, bg=(46, 139, 58), size=110, y=330)] * (sg > .82), cap_y=1600)
def nosed(s): return lambda hd: [box(M(hd, T(0, .5, .62 + .55 * s), Rx(.12), S(.42 * s, .46 * s, 1.1 * s)), hexc('e8ae78'), 0, .12), ball(M(hd, T(0, .45, .62 + 1.1 * s), S(.6 * s)), hexc('f09a80'))]
def s_nose(t, d, G):
    sg = t / d; b = sg > .5; s = lerp(.45, 2.3, eout((sg - .5) / .1)) if b else .45
    items = kitchen(t) + character(M(T(1.1, 0, -.4), Ry(-.95)), dict(DAD0, head_extra=nosed(s)), dict(mouth='smile' if not b else 'flat', eyes='happy' if not b else 'tired', hyaw=.15, larm=(.1, .05), rarm=(.1, .05)), t)
    items += character(M(T(-2.3 - (.5 if b else 0), 0, .8), Ry(.6)), MUM0, dict(mouth='smile' if not b else 'shock', talk=0 if b else 1, eyes='happy' if not b else 'wide', rarm=(1.3, 0) if not b else (.5, .9), larm=(.2, .1)), t)
    c = frame_cam([(-3.1, 0, 0), (2.5, 0, 0)], (0, .08, 1), fov=40, margin=1.05, height=8)
    return dict(items=items, cam=c, env=kenv(), ov=[bub(c, (-2.2, 5.5, .8), 'NICE NOSE', 'say', 80)] if not b else [st('NEVER AGAIN', t, d * .7, size=100, y=290)] if sg > .7 else [], cap_y=1580, shake=.05 if b else 0)
def s_pencil(t, d, G):
    sg = t / d; b = sg > .5; k = eout((sg - .5) / .12) if b else 0
    items = classr(t) + character(M(T(-1.7, 0, .8), Ry(.25)), HALE0, dict(mouth='smile' if not b else 'flat', eyes='open' if not b else 'tired', rarm=(1.6, -.1) if not b else (.1, .05), larm=(.1, .05), hyaw=.1), t)
    s = lerp(.22, 1.5, k); by = lerp(3.3, 5.6 + .2 * math.sin(t * 2), k); m = M(T(lerp(-.1, 1.6, k), by, lerp(2.6, 0, k)), Rz(lerp(.2, .25 + .06 * math.sin(t * 2), k)), S(s))
    items += [cyl(M(m, S(1, 5, 1)), hexc('f2c230'), .05), cyl(M(m, T(0, 2.8, 0), S(1.04, .6, 1.04)), hexc('b8c0cc')), cyl(M(m, T(0, 3.35, 0), S(1, .6, 1)), hexc('ff8a9a'))] + [cyl(M(m, T(0, -2.6 - i * .22, 0), S(.95 - i * .22, .24, .95 - i * .22)), hexc('e8c898') if i < 3 else BLACK) for i in range(4)]
    if b: items += [cyl(M(T(1.6, 12.5, 0), S(.12, 8, .12)), BLACK), box(M(T(1.6, 8.6, 0), S(1.0, .7, .6)), hexc('ffb020'), .1, .08)]
    c = frame_cam([(-3.0, 0, 0), (3.2, 0, 0)], (0, .08, 1), fov=lerp(39, 41, k), margin=1.04, height=lerp(8, 11, k))
    return dict(items=items, cam=c, env=kenv(), ov=[bub(c, (-1.6, 5.8, .8), 'NICE PENCIL', 'say', 74)] if not b else [], cap_y=1600, shake=.05 if b else 0)
BABY = dict(skin=SKIN, shirt=hexc('8ac8ff'), sleeve=hexc('8ac8ff'), pants=WHITE, shoes=WHITE, scale=1.75, seed=1043, head_extra=lambda hd: [box(M(hd, T(.1, 1.4, .2), Rz(.4), S(.2, .5, .2)), hexc('2a1a12')), cyl(M(hd, T(0, .36, .72), Rx(math.pi / 2), S(.6, .14, .6)), hexc('2f7de0')), ball(M(hd, T(0, .36, .85), S(.28)), hexc('ffd23a'))])
def s_baby(t, d, G):
    sg = t / d
    items = street(t) + tree_pine(-8, -8, 1.0, snow=True) + character(M(T(1.2, 0, -.6), Ry(-.15)), BABY, dict(walk=.5, phase=t * 6, mouth='smile', eyes='happy' if sg < .6 else 'open', larm=(1.2 + .5 * math.sin(t * 6), .5), rarm=(1.2 - .5 * math.sin(t * 6), .5), hroll=.1 * math.sin(t * 3)), t)
    items += character(M(T(-2.3, 0, 1.6), Ry(.2)), folk(1, hair=(hexc('d9a441'), 'long'), scale=.9), dict(mouth='flat', eyes='tired', rarm=(1.7, .2), larm=(.1, .05)), t)
    c = frame_cam([(-3.2, 0, 0), (3.4, 0, 0)], (0, .06, 1), fov=lerp(40, 42, sg), margin=1.04, height=11.5)
    return dict(items=items, cam=c, env=day_env(), ov=[st('8 FOOT 2', t, d * .62, bg=(47, 125, 224), size=130, y=280)] if sg > .62 else [tag('AGE 1', 250, size=76)], cap_y=1600, shake=.07)
def bike(m, col):
    o = []
    for z in (-1.1, 1.1): o += [cyl(M(m, T(0, .75, z), Rz(math.pi / 2), S(1.5, .16, 1.5)), BLACK), cyl(M(m, T(0, .75, z), Rz(math.pi / 2), S(1.1, .18, 1.1)), hexc('c8d0dc'))]
    return o + [box(M(m, T(0, 1.4, 0), S(.18, .2, 2.0)), hexc(col)), box(M(m, T(0, 1.1, .6), Rx(-.7), S(.16, 1.4, .16)), hexc(col)), box(M(m, T(0, 1.75, -.6), S(.5, .18, .8)), BLACK, 0, .05), box(M(m, T(0, 1.8, 1.1), S(.12, 1.3, .12)), hexc(col)), box(M(m, T(0, 2.4, 1.1), S(1.5, .14, .14)), BLACK)]
def s_me(t, d, G):
    sg = t / d; b = sg > .62
    items = street(t)
    if not b: items += character(M(T(0, 0, 1.4)), MAX, dict(mouth='flat', eyes='open', brows='angry', larm=(1.45, -.5), rarm=(1.45, -.5)), t); c = frame_cam([(-1.9, 0, 1.4), (1.9, 0, 1.4)], (0, .07, 1), fov=lerp(39, 36, ease(sg)), margin=1.06, height=6.8)
    else:
        items += character(M(T(-1.4, 0, 1.0), Ry(.15)), MAX, dict(DOWN, mouth='flat', eyes='tired', hpitch=.2, hyaw=.2), t) + bike(M(T(.5, 0, 2.3), Ry(1.0), S(.36)), 'ff4fa0')
        items += [box(M(T(2.0, .3, 2.0), S(.55, .6, .4)), hexc('e8c34a'), 0, .03), box(M(T(2.0, .75, 2.0), S(.7, .3, .55)), hexc('c8563e'), 0, .03)]
        c = frame_cam([(-2.1, 0, 1.4), (2.1, 0, 1.4)], (0, .16, 1), fov=36, margin=1.04, height=6)
    return dict(items=items, cam=c, env=day_env(), ov=[st('RUDEST KID IN TOWN', t, d * .3, size=82, y=290)] if .3 < sg <= .62 else [tag('MY BIKE (AND MY HOUSE)', 260, size=58)] if b else [tag('MAX, 10', 250, size=76)], cap_y=1580)
def s_kitten(t, d, G):
    sg = t / d; k = eout((sg - .3) / .12)
    items = lounge_(t) + character(M(T(-1.5, 0, -.3), Ry(.2)), NAN0, dict(mouth='grin', eyes='happy', larm=(1.2, .3), rarm=(1.2, .3), jump=.2 * abs(math.sin(t * 8))), t)
    items += gift(M(T(1.5, 1.0, .8)), hexc('2f7de0'), s=2.0)[:3] + cat(M(T(1.5, lerp(.6, 2.0, k), .8), Ry(-.12), S(.5)), t, 'wide', talk=1 if sg > .6 else 0)
    if k < .05: items += [box(M(T(1.5, 2.1, .8), S(2.2, .3, 2.2)), hexc('d42a2a'), 0, .05)]
    c = frame_cam([(-2.7, 0, 0), (2.7, 0, 0)], (0, .1, 1), fov=lerp(40, 35, ease(sg)), margin=1.04, height=7.8)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('CHRISTMAS EVE', 240, size=66)] if sg < .62 else [(ui.label_tag('MEOW', size=110), 700, 380, 1.0, pop(t, d * .62))], cap_y=1580)
def s_aww(t, d, G):
    sg = t / d; s = grow(sg, [(0, .55), (.3, .85), (.55, 1.25), (.8, 1.9)])
    items = lounge_(t) + cat(M(T(0, 0, -1.6), S(s)), t, 'happy')
    for i, (x, z, f) in enumerate(((-3.1, .6, MUM0), (3.1, .6, GARY), (-3.2, -2.4, DAD0), (3.3, -2.4, GD))): items += character(M(T(x, 0, z), Ry(-.2 * x)), f, dict(mouth='open' if sg < .8 else 'shock', talk=1 if sg < .8 else 0, eyes='happy' if sg < .8 else 'wide', larm=(1.2, -.1 if x > 0 else .3), rarm=(1.2, .3 if x > 0 else -.1)), t)
    c = frame_cam([(-3.6, 0, 0), (3.6, 0, 0)], (0, .12, 1), fov=40, margin=1.04, height=9)
    i = 0 if sg < .3 else 1 if sg < .55 else 2
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, ((-2.9, 5.6, .6), (2.9, 5.6, .6), (-2.9, 5.6, .6))[i], ('AWW!', 'SO CUTE!', 'GOOD BOY!')[i], 'say', 92, dy=-330 if i == 2 else 0)], cap_y=1600, shake=.08 if sg > .8 else 0)
def s_hall(t, d, G):
    sg = t / d; k = ease(sg / .8)
    items = street(t, 40, True) + hall(0, -13, t) + cat(M(T(0, 10.9, -13), S(3.4)), t, 'happy', tail=1)
    for i, x in enumerate((-5.4, -2.6, 2.6, 5.4)): items += character(M(T(x, 0, -2 + (i % 2)), Ry(math.pi - .12 * x)), folk(i + 2), dict(larm=(2.7, .4), rarm=(2.7, .4), jump=.3 * abs(math.sin(t * 8 + i))), t)
    c = cam((0, lerp(4, 7.5, k), lerp(19, 29, k)), (0, lerp(7, 13.5, k), -13), 50)
    return dict(items=items, cam=c, env=night(shadow_size=60) if False else env(night(), shadow_size=64, shadow_center=(0, 8, -8)), ov=[tag('TEATIME', 1770, size=70)], cap_y=1620)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .62
    if not b:
        items = street(t, 30, True) + hall(0, -14, t) + character(M(T(.9, 0, 1.0), Ry(-.1)), MAYOR, dict(mouth='open', talk=1, eyes='wide', rarm=(2.6 + .3 * math.sin(t * 13), .3), larm=(2.6 - .3 * math.sin(t * 13), .3)), t) + character(M(T(-2.0, 0, .3), Ry(.25)), MAX, dict(DOWN, mouth='flat', eyes='tired', look=(1, 0)), t)
        c = frame_cam([(-2.9, 0, .5), (2.9, 0, .5)], (0, .08, 1), fov=40, margin=1.04, height=8.4); e = night()
        return dict(items=items, cam=c, env=e, ov=[bub(c, (.9, 7.2, 1), 'NICE KITTY!', 'say', 96)], cap_y=1600)
    s = lerp(3.4, 6.2, eout((sg - .66) / .12)) if sg > .66 else 3.4
    items = street(t, 40, True) + hall(0, -16, t) + cat(M(T(0, 10.9, -16), S(s)), t, 'wide', look=(0, 1)) + character(M(T(-1.6, 0, 13), Ry(math.pi)), MAYOR, dict(larm=(.2, .1), rarm=(.2, .1)), t) + character(M(T(1.6, 0, 13), Ry(math.pi)), MAX, dict(DOWN), t)
    c = cam((0, 9, lerp(24, 35, ease((sg - .64) / .2))), (0, lerp(14, 19.5, ease((sg - .64) / .2)), -14), 58)
    return dict(items=items, cam=c, env=env(night(), shadow_size=80, shadow_center=(0, 12, -8)), ov=[st("DON'T SAY THAT", t, d * .78, size=100, y=1300)] if sg > .78 else [], cap_y=1640, shake=.25)
def s_moon(t, d, G):
    sg = t / d; b = sg > .5
    items = ground(hexc('dfe6f0')) + stars(260) + snow(t, (0, 0, 0), 40, 30) + [ball(M(T(9.5, 33, -22), S(11)), (1, .97, .82), 1), ball(M(T(8.4, 34.6, -16.9), S(1.8)), (.88, .85, .7), .8), ball(M(T(11.3, 31.5, -17), S(1.3)), (.88, .85, .7), .8)]
    r = random.Random(4)
    for i in range(11): x = -20 + i * 4; items += [box(M(T(x, 1.8, -6 + (i % 3)), S(3.4, 3.6 + (i * 7) % 4, 3)), hexc(['8c5a4a', '6b7a8f', 'a3866a'][i % 3]), 0, .08), box(M(T(x, 1.6, -4.4 + (i % 3)), S(.8, .9, .1)), (1, .85, .5), .9, 0)]
    items += cat(M(T(-3.5, 0, -18), Ry(.22), S(6.4)), t, 'wide', look=(.9, 1), paw=1.0 + .12 * math.sin(t * 9) if b else .0, hp=-.28, hy=.25)
    c = cam((0, 11, 40), (1, 17.5, -16), lerp(50, 46, ease(sg)))
    return dict(items=items, cam=c, env=env(night(), shadow_size=90, shadow_center=(0, 14, -14)), ov=[], cap_y=1620, shake=.06)
def s_turn(t, d, G):
    sg = t / d; b = sg > .58
    if not b:
        items = street(t, 30, True)
        for i, (x, z, f) in enumerate(((0, 1, MAYOR), (-2.4, .4, NAN0), (2.4, .4, MUM0), (-1.3, -2.2, HALE0), (1.3, -2.2, GARY), (-3.8, -2.2, folk(3)), (3.8, -2.2, folk(6)))):
            k = ease((sg - .12 - i * .03) / .16); items += character(M(T(x, 1.1 if z < -1 else 0, z), Ry(math.pi * (1 - k))), f, dict(DOWN, mouth='flat', eyes='wide'), t)
        c = frame_cam([(-3.5, 0, 0), (3.5, 0, 0)], (0, .1, 1), fov=40, margin=1.04, height=8.6)
    else:
        items = street(t, 30, True) + character(M(T(0, 0, 1.4)), MAX, dict(DOWN, mouth='flat', eyes='open' if sg < .78 else 'wide', look=(0, 0)), t)
        c = frame_cam([(-1.7, 0, 1.4), (1.7, 0, 1.4)], (0, .07, 1), fov=lerp(39, 33, (sg - .58) / .42), margin=1.06, height=6.8)
    return dict(items=items, cam=c, env=night(), ov=[], cap_y=1580)
def mega(h): return [cyl(M(h, T(-.6, .35, .55), Rx(math.pi / 2), S(.5 + i * .2, .34, .5 + i * .2)), WHITE if i % 2 else hexc('d42a2a')) for i in range(0)]
def s_roast(t, d, G):
    sg = t / d; n = 0 if sg < .34 else 1 if sg < .62 else 2; s = grow(sg, [(0, 4.2), (.3, 3.0), (.58, 2.0), (.9, 1.2)])
    items = street(t, 30, True) + cat(M(T(1.7, 0, -8), Ry(-.2), S(s)), t, 'shock' if n < 2 else 'sad', look=(-.6, -1), tail=.3, hp=.18)
    items += character(M(T(-2.7, 0, 3.0), Ry(.45)), MAX, dict(mouth='open', talk=1, eyes='open', brows='angry', rarm=(1.7 + .2 * math.sin(t * 12), 0), larm=(.5, .5)), t)
    c = frame_cam([(-4.0, 0, 2), (3.2, 0, 2)], (0, .04, 1), fov=42, margin=1.04, height=12.5)
    return dict(items=items, cam=c, env=env(night(), shadow_size=50, shadow_center=(0, 6, -3)), ov=[st(('SMELLY BREATH', 'WONKY TAIL', 'FAT SOCK')[n], t, d * (0, .34, .62)[n], size=110, y=230)], cap_y=1600)
def s_small(t, d, G):
    sg = t / d; b = sg > .46; s = grow(sg, [(0, 1.0), (.1, .7), (.3, .42)])
    items = street(t, 60, True) + cat(M(T(0, 0, 1.6), S(s)), t, 'sad', look=(0, .7), tail=.1, hp=-.12 if b else 0)
    c = frame_cam([(-lerp(1.7, .12, ease(sg / .75)), 0, 1.6), (lerp(1.7, .12, ease(sg / .75)), 0, 1.6)], (0, .2, 1), fov=34, margin=1.0, height=lerp(5, 2.2, ease(sg / .75)))
    return dict(items=items, cam=c, env=night(), ov=[], cap_y=1500)
def s_alright(t, d, G):
    sg = t / d; b = sg > .74; s = lerp(.42, .72, eout((sg - .74) / .08)) if b else .42
    items = street(t, 60, True) + cat(M(T(1.0, 0, 1.5), Ry(-.35), S(s)), t, 'happy' if b else 'wide', look=(-.7, .7), hy=-.2)
    items += character(M(T(-.9, 0, 1.0), Ry(.5)), MAX, dict(mouth='smile' if b else 'flat', talk=1 if .45 < sg < .72 else 0, eyes='open' if .3 < sg else 'look', look=(1, -1) if sg > .3 else (math.sin(t * 7), 0), hyaw=.25 if sg > .3 else .5 * math.sin(t * 5), hpitch=.22 if sg > .3 else 0, lean=.12, rarm=(.9, 0), larm=(.1, .05)), t)
    c = frame_cam([(-1.8, 0, 1.2), (1.8, 0, 1.2)], (0, .12, 1), fov=lerp(38, 34, ease(sg)), margin=1.05, height=6)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 6, 6), (1.0, .75, .42), 14)]), ov=[bub(c, (-.8, 4.6, 1), "YOU'RE ALRIGHT, YOU", 'say', 62)] if .42 < sg <= .74 else [st('PERFECT SIZE', t, d * .78, bg=(46, 139, 58), size=110, y=290)] if sg > .78 else [], cap_y=1580, flash=.3 * max(0, 1 - (t - d * .74) * 5) if b else 0, flash_col=(255, 225, 140))
def s_cheer(t, d, G):
    sg = t / d; s = grow(sg, [(0, 1.0), (.34, 1.5), (.62, 2.2)]); b = sg > .76
    items = street(t, 40, True) + character(M(T(0, 0, -.6), S(s)), MAX, dict(mouth='smile' if sg < .34 else 'flat' if not b else 'shock', eyes='happy' if sg < .34 else 'wide', look=(0, -1), larm=(.1, .05) if not b else (.6, .9), rarm=(.1, .05) if not b else (.6, .9)), t)
    for i, (x, z, f) in enumerate(((-2.9, 1.4, NAN0), (2.9, 1.4, MAYOR), (-3.9, -2.0, MUM0), (3.9, -2.0, HALE0))): items += character(M(T(x, 0, z), Ry(-.22 * x)), f, dict(mouth='open', talk=1, eyes='happy', larm=(2.7, .3), rarm=(2.7, .3), jump=.4 * abs(math.sin(t * 8 + i))), t)
    c = frame_cam([(-3.7, 0, 0), (3.7, 0, 0)], (0, .06, 1), fov=lerp(40, 42, sg), margin=1.04, height=11.5)
    return dict(items=items, cam=c, env=night(), ov=[bub(c, (-2.8, 6.2, 1.4), 'WELL DONE MAX!', 'say', 66)] if sg < .34 else [bub(c, (2.8, 7.4, 1.4), 'LOVELY BOY!', 'say', 74)] if sg < .76 else [st('OH NO', t, d * .78, size=170, y=250)], cap_y=1620, shake=.1 if b else 0)
def s_end(t, d, G):
    sg = t / d; b = sg > .42
    items = street(t, 40, True)
    for i in range(9): x = -16 + i * 4; items += [box(M(T(x, 1.6, 2 + (i % 2) * 1.5), S(3.2, 3.2, 2.6)), hexc(['8c5a4a', '6b7a8f', 'a3866a', '9a6d7d'][i % 4]), 0, .08), box(M(T(x, 3.4, 2 + (i % 2) * 1.5), S(3.5, .4, 2.9)), WHITE, 0, .1), box(M(T(x, 1.5, 3.4 + (i % 2) * 1.5), S(.8, .9, .1)), (1, .85, .5), .9, 0)]
    items += character(M(T(0, 0, -4), S(5.6)), MAX, dict(mouth='flat' if not b else 'open', talk=1 if b else 0, eyes='wide', look=(0, -.6), larm=(.1, .05) if not b else (.35, .75), rarm=(.1, .05) if not b else (.35, .75)), t)
    items += cat(M(T(4.6, 18.5, -4), Ry(-.1), S(1.0)), t, 'happy')
    c = cam((0, 10, 33), (0, lerp(13, 14.2, ease(sg)), -4), lerp(57, 54, ease(sg)))
    return dict(items=items, cam=c, env=env(night(), shadow_size=70, shadow_center=(0, 10, -4), amb_sky=(.62, .58, .7)), ov=[tag('ROAST MY JUMPER (PLEASE)', 150, dark=True, size=56)] if b else [st('40 FOOT', t, d * .2, size=130, y=1290)] if sg > .2 else [], cap_y=1640)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[drama] In this town, every time you say something nice about something, it gets bigger.", fn=s_hook, music=.8, sfx=P((.3, 'pop', .6), (.55, 'pop', .7), (.8, 'boom', .6))),
    dict(say="[n] Mum told Dad she liked his nose. [flat] Once.", fn=s_nose, music=1.0, pad=.5, sfx=P((.5, 'boom', .7))),
    dict(say="[n] I told my teacher, nice pencil. [flat] Now he needs a crane.", fn=s_pencil, music=1.0, sfx=P((.5, 'boom', .6), (.6, 'beep', .3), (.75, 'beep', .3))),
    dict(say="[n] And the baby next door is adorable. [flat] He's eight foot two.", fn=s_baby, music=1.0, pad=.3, sfx=P((.15, 'thud', .6), (.35, 'thud', .6), (.62, 'boom', .6))),
    dict(say="[n] Me? I'm Max. The rudest kid in town. [flat] So everything I've got is tiny.", fn=s_me, music=.7, pad=.3, sfx=P((.3, 'buzz', .4), (.62, 'pop', .5))),
    dict(say="[drama] Then, on Christmas Eve, [n] Nan gets a kitten.", fn=s_kitten, music=.6, pad=.6, sfx=P((.3, 'pop', .6), (.62, 'ding', .5))),
    dict(say="[up] Everyone comes round. Aww! So cute! Who's a good boy!", fn=s_aww, music=1.1, sfx=P((.3, 'pop', .6), (.55, 'pop', .7), (.8, 'boom', .7))),
    dict(say="[flat] By teatime, he's sat on the town hall.", fn=s_hall, music=.8, pad=.6, sfx=P((.05, 'thud', .7), (.5, 'riser', .3))),
    dict(say="[n] So the mayor starts shouting. [hype] Nice kitty! Nice kitty! [flat] Don't say that.", fn=s_mayor, music=1.1, pad=.4, sfx=P((.1, 'buzz', .3), (.66, 'boom', .9))),
    dict(say="[drama] Now he's looking at the moon. [whisper] Like it's a ball.", fn=s_moon, music=.2, pad=.9, sfx=P((.05, 'bong', .3), (.5, 'riser', .5))),
    dict(say="[n] And the whole town turns round, and looks, [flat] at me.", fn=s_turn, music=.2, pad=.7, sfx=P((.15, 'whoosh', .5), (.6, 'boom', .5))),
    dict(say="[punch] Oi! Your breath stinks! [n] Your tail's wonky! [flat] And you're basically a fat sock.", fn=s_roast, music=1.0, pad=.4, sfx=P((.3, 'power_down', .4), (.58, 'power_down', .4), (.9, 'pop', .6))),
    dict(say="[n] He gets smaller, and smaller. [sad] And then he looks at me.", fn=s_small, music=.15, pad=.9, sfx=P((.1, 'pop', .4), (.3, 'pop', .4))),
    dict(say="[n] So I checked nobody was listening. [whisper] You're alright, you. [n] And he was the perfect size.", fn=s_alright, music=.3, pad=.5, sfx=P((.74, 'ding', .8))),
    dict(say="[up] And the whole town cheered! Well done, Max! What a lovely boy! [flat] Oh no.", fn=s_cheer, music=1.0, pad=.5, sfx=P((.02, 'cheer', .5), (.34, 'pop', .6), (.62, 'pop', .7), (.78, 'boom', .9))),
    dict(say="[flat] So now I'm forty foot tall. [fast] Quick. Somebody say something horrible about my jumper.", fn=s_end, music=.9, pad=1.0, sfx=P((.02, 'thud', .8), (.45, 'ding', .5))),
]
