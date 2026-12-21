"""Short 127 — 'In this town, if you point at something, it's yours.' Dad pointed at a wasp: now it lives with us. Mr Hale gave someone directions: he owns the train station. The baby next door points at everything: she's our landlord. Otis is ten and has never pointed at anything (Mum says it's rude). Christmas Eve a man gets off the train, pointing with both hands: the shop, the school, every turkey, Nan's slippers (she was in them). Then he gives everyone mittens, because you can't point in mittens. Nobody gave Otis any: he's never pointed, why would they? He walks up to the man's big house: four hundred crackers and nobody to pull one with. The whole town shouts 'get the shop!'. Otis points at him. 'Me? Nobody's ever pointed at me before.' He's mine now, so he has to come to ours for Christmas, and everything he's got comes with him. By pudding he'd given it all back; Nan let him keep the slippers. Then he took the baby's mittens off. She pointed at Otis. He lives at number nine now. ~68s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_, house
from v104 import hall
from v108 import tbl, dinner
from v124 import baby
from lib4 import turkey

OUTFILE = 'Short 127 - Point At It.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 100; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1270; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'Four hundred': '400', 'four hundred': '400', 'number nine': 'number 9'}
HIGHLIGHT = ['point', 'pointed', 'points', 'pointing', 'yours', 'wasp', 'station', 'landlord', 'otis', 'rude', 'both', 'hands', 'shop', 'school', 'turkey', 'slippers', 'mittens', '400', 'crackers', 'nobody', 'him', 'me', 'mine', 'back', '9', 'first']

OTIS = dict(skin=SKIN3, shirt=hexc('ff8a1f'), sleeve=hexc('ff8a1f'), stripe=hexc('ffe27a'), pants=hexc('2b3f6a'), hair=(hexc('1a1210'), 'curly'), scale=.84, seed=1271)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
def tophat(hd): return [cyl(M(hd, T(0, 1.34, 0), S(2.1, .16, 2.1)), hexc('1c1c26'), .03), cyl(M(hd, T(0, 2.0, 0), S(1.35, 1.3, 1.35)), hexc('1c1c26'), .03), cyl(M(hd, T(0, 1.56, 0), S(1.4, .28, 1.4)), hexc('8a3ad0'), .15), box(M(hd, T(0, .3, .72), S(.75, .14, .1)), hexc('4a3a2a')), box(M(hd, T(-.42, .4, .72), Rz(-.7), S(.32, .12, .1)), hexc('4a3a2a')), box(M(hd, T(.42, .4, .72), Rz(.7), S(.32, .12, .1)), hexc('4a3a2a'))]
MAN = dict(skin=SKIN, shirt=hexc('4a2a6a'), sleeve=hexc('4a2a6a'), tie=hexc('ffd23a'), pants=hexc('22222c'), hair=(hexc('4a3a2a'), 'flat'), head_extra=tophat, scale=1.1, seed=1272)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); L = 'look'
def fing(c=SKIN, l=1.0): return lambda h: [box(M(h, T(0, -.1 - l * .4, .22), S(.26, l, .26)), c, .04, .06)]
def mit(c): # mitten over the hand
    k = hexc(c); return lambda h: [ball(M(h, T(0, .0, 0), S(1.35, 1.45, 1.35)), k, .06), ball(M(h, T(.62, .3, .25), S(.6, .75, .6)), k, .06), cyl(M(h, T(0, .62, 0), S(1.15, .3, 1.15)), WHITE, .1)]
def mitts(c, **p): return dict(p, rprop=mit(c), lprop=mit(c))
MC = ('d42a2a', '2f7de0', '3a8f4a', 'e8a020', '7a4fd0', 'e0508a')
def babyp(m, mood, t, s, la, ra, **k):
    """baby with pointing fingers; la/ra = (raise, spread) or None"""
    o = baby(m, mood, t, s=s, larm=la or (.4, .2), rarm=ra or (.4, .2), **k); m = M(m, S(s))
    for q, a in ((-1, la), (1, ra)):
        if a: o.append(box(M(m, T(q * .85, 1.05, .1), Rx(-a[0]), Rz(q * a[1]), T(0, -1.5, 0), S(.24, .8, .24)), SKIN, .04, .06))
    return o
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def street(t, n=16, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + (snow(t, (0, 0, 0), n, 18) if n else [])
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def sold(t, t0, txt='MINE', y=270, size=150, bg=(40, 150, 80)): return [st(txt, t, t0, bg=bg, size=size, y=y)] if t > t0 else []
def wasp(m, t, s=1.0):
    m = M(m, S(s), T(0, .12 * math.sin(t * 9), 0)); y = hexc('ffc81f'); o = [ball(M(m, T(0, 0, -.1), S(1.5, 1.4, 2.4)), y, .08)] + [cyl(M(m, T(0, 0, z), Rx(1.571), S(w, .26, w)), BLACK) for z, w in ((-.75, 1.22), (-.15, 1.5), (.45, 1.34))]
    o += [ball(M(m, T(0, .15, 1.25), S(1.25)), y, .08), box(M(m, T(0, 0, -1.45), Rx(1.571), S(.16, .7, .16)), BLACK)]
    for q in (-1, 1):
        o += [ball(M(m, T(q * .28, .3, 1.78), S(.42, .5, .25)), WHITE, .2), ball(M(m, T(q * .26, .28, 1.9), S(.18, .24, .12)), BLACK), box(M(m, T(q * .28, .62, 1.82), Rz(q * -.4), S(.46, .11, .1)), BLACK), box(M(m, T(q * .3, .95, 1.3), Rz(q * -.35), S(.08, .7, .08)), BLACK), ball(M(m, T(q * 1.1, .75, -.1), Rz(q * (.5 + .55 * math.sin(t * 60))), S(1.9, .12, .95)), (.85, .93, 1), .4)]
    return o + [box(M(m, T(0, -.12, 1.86), S(.34, .07, .06)), BLACK)]
def cracker(m, s=1.0, c='d42a2a', c2='ffd23a'):
    m = M(m, S(s)); return [cyl(M(m, Rz(1.571), S(.8, 1.7, .8)), hexc(c), .08), cyl(M(m, Rz(1.571), S(.84, .4, .84)), hexc(c2), .2)] + [cyl(M(m, T(q * 1.45, 0, 0), Rz(1.571), S(.8, .7, .8)), hexc(c), .08) for q in (-1, 1)] + [cyl(M(m, T(q * .98, 0, 0), Rz(1.571), S(.4, .4, .4)), hexc(c2), .2) for q in (-1, 1)]
def slipper(m, s=1.0): return [box(M(m, T(0, .2 * s, 0), S(1.1 * s, .4 * s, 1.8 * s)), hexc('ff7ab0'), .05, .12), ball(M(m, T(0, .45 * s, .45 * s), S(1.1 * s, .8 * s, 1.0 * s)), hexc('ff7ab0'), .05), ball(M(m, T(0, .85 * s, .6 * s), S(.5 * s)), WHITE, .15)]

def s_hook(t, d, G):
    sg = t / d; b = sg > .56; fly = ease((sg - .56) / .14)
    items = street(t) + car(2.6, -4.6, hexc('e8203a'), rot=-.5) + character(M(T(-1.6, 0, 1.0), Ry(.35)), folk(1), dict(mouth='smile' if not b else 'grin', eyes=L if not b else 'happy', larm=(.1, .05), rarm=(lerp(.1, 1.55, ease((sg - .25) / .15)), .12), rprop=fing(SKIN2, 1.0), hyaw=.25), t)
    if b: items += [box(M(T(2.3, 3.75, -3.4), Ry(-.5), S(4.4, .45, .1)), hexc('d42a2a'), .15, 0), ball(M(T(2.3, 4.3, -3.6), S(1.5, 1.0, .8)), hexc('d42a2a'), .15)] * 0 + [box(M(T(2.3 + q * .6, 4.2, -3.5), Rz(q * .5), S(1.1, .7, .3)), hexc('d42a2a'), .15, .1) for q in (-1, 1)]
    return dict(items=items, cam=fc(3.2, 0, sg, 42, 38, 7.8, .1), env=day_env(), ov=sold(t, d * .56, 'YOURS'), cap_y=1600)
def s_wasp(t, d, G):
    sg = t / d; b = sg > .54; Z = 3.4
    if not b:
        items = ground(hexc('7fc05a')) + [i for j, x in enumerate((-7, 0, 7)) for i in house(x, -13, 6.4, 6.4, ('a85a48', '6b7a8f', 'a3866a')[j], lit=False)] + character(M(T(-1.5, 0, .4), Ry(.3)), DAD0, dict(mouth='open', talk=.8, eyes='wide', larm=(.1, .05), rarm=(1.8, .25), rprop=fing(), hyaw=.35), t) + wasp(M(T(1.7, 4.8, 1.0), Ry(-.35)), t, .85)
        return dict(items=items, cam=fc(2.8, .4, sg, 41, 38, 7.6, .1), env=env(DAY, shadow_center=(0, 2, 0), shadow_size=30), ov=[tag('LAST SUMMER', 250, size=76)], cap_y=1600)
    items = kitchen(t) + tbl(Z) + dinner(M(T(-1.4, 2.36, Z), S(.75)), .7, 3) + dinner(M(T(1.5, 2.36, Z), S(.75)), .7, 5) + character(M(T(-1.6, .8, Z - 2.3), Ry(.2)), DAD0, dict(DOWN, mouth='flat', eyes=L, hyaw=.4), t)
    items += wasp(M(T(1.5, 5.0, Z - 1.6), Ry(-.15)), t, 1.15) + [box(M(T(1.5, 3.7, Z - .6), S(1.1, 1.0, .06)), WHITE, .1, 0)]
    return dict(items=items, cam=fc(2.7, Z - 1, sg, 40, 37, 7.8, .14), env=kenv(), ov=[tag('TERRY', 250, size=90)], cap_y=1600)
def station(t):
    o = ground(hexc('b8bcc6')) + [box(M(T(0, 5.4, -8), S(20, 10.8, 5)), hexc('a85a48'), 0, .05), box(M(T(0, 11.2, -7.6), S(22, .9, 7)), WHITE, .05, .15), box(M(T(0, 7.9, -5.3), S(11, 1.6, .3)), hexc('1f3f8a'), .1, .06), cyl(M(T(0, 13.2, -6), Rx(1.571), S(3.4, .5, 3.4)), hexc('2a2a34')), cyl(M(T(0, 13.2, -5.7), Rx(1.571), S(2.9, .1, 2.9)), WHITE, .4), box(M(T(0, 13.7, -5.6), S(.2, 1.1, .1)), BLACK), box(M(T(.4, 13.2, -5.6), S(.9, .2, .1)), BLACK)]
    for x in (-6.6, -3.0, 3.0, 6.6): o += [box(M(T(x, 3.4, -5.4), S(2.2, 4.6, .2)), (1, .86, .5), .7, .05)]
    return o + [box(M(T(0, 2.7, -5.4), S(2.6, 5.4, .2)), hexc('2f3a5a'), 0, .03)] + [box(M(T(x * 1.3, 7.9, -5.1), S(.8, .9, .1)), WHITE, .4, .02) for x in (-3, -2, -1, 0, 1, 2, 3)]
def s_hale(t, d, G):
    sg = t / d; b = sg > .56
    items = station(t) + character(M(T(-1.5, 0, .4), Ry(.15)), HALE0, dict(mouth='open' if not b else 'flat', talk=.8 if not b else 0, eyes=L if not b else 'wide', larm=(1.7, .55), lprop=fing(SKIN2), rarm=(.1, .05), hyaw=-.3 if not b else 0) if not b else dict(DOWN, mouth='flat', eyes='wide'), t)
    items += character(M(T(1.6, 0, .4), Ry(-.3)), folk(2), dict(DOWN, mouth='smile' if not b else 'shock', eyes=L if not b else 'wide', hyaw=-.2), t)
    return dict(items=items, cam=cam((0, 5.2, lerp(15.5, 14, sg)), (0, 4.9, -1), 44), env=day_env(), ov=sold(t, d * .58, 'HIS NOW', size=130), cap_y=1600)
def s_baby(t, d, G):
    sg = t / d; b = sg > .62; al = int(t * 2.4) % 2
    items = lounge_(t) if b else street(t)
    if not b:
        items += [box(M(T(0, 1.4, .4), S(2.6, 2.4, 1.8)), hexc('ff9ac0'), 0, .25)] + babyp(M(T(0, 2.5, .8)), 'calm', t, 1.1, (1.3, 1.25) if al else None, (1.3, 1.25) if not al else None, mouth='grin', eyes='happy')
        items += [(q, M(T(0, 0, 0), m), c, e, bb) for q, m, c, e, bb in shopfront(-9, -13, hexc('6b7a8f'), hexc('e8a020')) + shopfront(9, -13, hexc('a85a48'), hexc('2f7de0')) + shopfront(0, -13, hexc('5f8a6a'), hexc('d42a5a'))]
        ov = [(ui.stamp('MINE', bg=(40, 150, 80), size=84, rot=a), x, y, 1.0, pop(t, d * p)) for x, y, a, p in ((210, 420, -8, .15), (860, 360, 7, .28), (300, 230, 5, .4), (800, 560, -5, .5)) if sg > p]
        return dict(items=items, cam=cam((0, 5.0, 14.5), (0, 4.4, 0), 42), env=day_env(), ov=ov, cap_y=1600)
    items += baby(M(T(-1.6, 2.2, .9), Ry(.3)), 'hmm', t, s=1.25, rarm=(1.5, .2), brows='angry') + [box(M(T(-1.6, 1.1, .6), S(2.4, 2.2, 1.8)), hexc('5b3d29'), 0, .1)] + character(M(T(1.7, 0, .4), Ry(-.35)), DAD0, dict(mouth='sad', eyes='wide', brows='sad', larm=(1.2, -.1), rarm=(1.2, .1), rprop=lambda h: [box(M(h, T(-.6, 0, .5), Rx(-.5), S(1.7, .1, 1.0)), hexc('7ad08a'), .15, .02)]), t)
    c = fc(2.8, .5, sg, 40, 38, 7.4)
    return dict(items=items, cam=c, env=cosy(t), ov=[(ui.label_tag('RENT DAY', bg=(20, 20, 30), fg=(255, 210, 60), size=90), 540, 250)], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .52
    items = room(floor=hexc('c8b89a'), wall=hexc('cfd8de'), wall2=hexc('c2ccd4'), w=24, d=18, h=12) + ground(hexc('c8b89a'), y=-.04) + [box(M(T(0, 18, -9.2), S(60, 13, .4)), hexc('cfd8de'), 0, 0)]
    if not b: items += character(M(T(0, 0, .8)), OTIS, dict(mouth='open', talk=1, eyes=L, larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 10), .2) if sg < .3 else (.1, .05)), t)
    else: items += character(M(T(-1.5, 0, .8), Ry(.3)), OTIS, dict(DOWN, mouth='flat', eyes=L, hyaw=.3), t) + character(M(T(1.7, 0, .3), Ry(-.35)), MUM0, dict(mouth='open', talk=.9, eyes=L, larm=(.6, -.7), rarm=(2.3 + .12 * math.sin(t * 12), -.2), rprop=lambda h: [box(M(h, T(0, -.4, 0), S(.26, .8, .26)), MUM['skin'], .04, .05)]), t)
    return dict(items=items, cam=fc(1.8 if not b else 2.8, .7, sg, 40, 36, 6.8 if not b else 7.4), env=env(kenv()), ov=[tag('OTIS, 10', 250, size=84)] if sg < .4 else [tag('STUFF I OWN: 0', 250, size=76)], cap_y=1600)
def train(x, z):
    r = hexc('2a7a5a'); return [box(M(T(x, 3.8, z), S(26, 6, 5)), r, .03, .2), box(M(T(x, 7.0, z), S(26.4, .6, 5.4)), hexc('d8dce4'), .05, .1), box(M(T(x, 2.6, z + 2.55), S(26, .5, .1)), hexc('ffd23a'), .2, 0)] + [box(M(T(x + q, 5.0, z + 2.55), S(2.6, 2.0, .1)), (1, .88, .55), .8, .06) for q in (-10.5, -7, -3.6, 3.6, 7, 10.5)] + [box(M(T(x, 3.6, z + 2.56), S(2.8, 5.2, .1)), (.16, .14, .2), .1, .02)]
def s_man(t, d, G):
    sg = t / d; b = sg > .56; k = ease(sg / .4)
    items = ground(hexc('c4c8d2')) + train(0, -5.2) + snow(t, (0, 0, 0), 18, 18) + [box(M(T(0, .06, -1.6), S(40, .1, .4)), hexc('ffd23a'), .1, 0)]
    a = 1.5 if b else .1
    items += character(M(T(0, 0, lerp(-2.0, .8, k))), MAN, dict(walk=.6 if sg < .4 else 0, mouth='flat' if not b else 'grin', eyes=L, larm=(a, .5 if b else .05), rarm=(a, .5 if b else .05), rprop=fing(l=1.5) if b else None, lprop=fing(l=1.5) if b else None, brows='angry' if b else None), t)
    return dict(items=items, cam=cam((0, 4.2, 16 if not b else 18.5), (0, 4.4, 0), 42), env=nt(sky_bot=(.2, .22, .4)), ov=[tag('CHRISTMAS EVE', 250, size=76)] if not b else [st('BOTH HANDS', t, d * .58, size=120, y=250)], cap_y=1600)
def s_spree(t, d, G):
    sg = t / d; n = 0 if sg < .17 else 1 if sg < .33 else 2 if sg < .52 else 3
    a = lambda w: dict(mouth='grin', eyes=L, brows='angry', larm=(1.55, .1) if w else (.1, .05), rarm=(1.55, .1) if not w else (.1, .05), rprop=fing(l=1.5), lprop=fing(l=1.5))
    man = lambda x, z, y, w=0: character(M(T(x, 0, z), Ry(y)), MAN, a(w), t)
    if n == 0: items = street(t) + shopfront(2.0, -8, hexc('5f8a6a'), hexc('d42a5a')) + man(-2.0, 1.2, .5); e = day_env(); c = cam((0, 5.4, 15.5), (0, 4.9, 0), 44)
    elif n == 1:
        items = street(t) + hall(0, -14, t) + man(2.0, 1.2, -.5, 1); e = day_env(); c = cam((0, 5.4, 15.5), (0, 4.9, 0), 44)
    elif n == 2:
        items = kitchen(t) + tbl(3.4) + turkey(M(T(1.2, 2.4, 3.4), S(1.25))) + man(-1.9, 1.6, .5) + character(M(T(2.0, .8, .4), Ry(-.2)), DAD0, dict(mouth='shock', eyes='wide', larm=(2.4, .3), rarm=(2.4, .3)), t); e = kenv(); c = fc(3.0, 2.4, .5, 41, 38, 8.4, .14)
    else:
        k = (sg - .52) / .48; got = k > .55; items = lounge_(t) + character(M(T(-1.7, 0, .7), Ry(.2)), dict(NAN0, shoes=hexc('ff7ab0') if not got else SKIN), dict(mouth='flat' if not got else 'shock', eyes='wide', larm=(.1, .05), rarm=(.1, .05), hyaw=.3), t)
        items += character(M(T(1.9, 0, .4), Ry(-.35)), MAN, a(1) if not got else dict(a(1), eyes='happy'), t)
        items += (slipper(M(T(-2.2, 0, 1.6), Ry(.2)), 1.0) + slipper(M(T(-1.1, 0, 1.65), Ry(.2)), 1.0)) if not got else [i for q in (.3, 1.2) for i in slipper(M(T(1.4 + q, 0, 1.9), Ry(-.2)), 1.0)]
        e = cosy(t); c = fc(3.1, .7, .5, 41, 38, 7.8)
    tx = ('THE SHOP', 'THE SCHOOL', 'EVERY TURKEY', "NAN'S SLIPPERS")[n]; t0 = (0, .17, .33, .52)[n]
    return dict(items=items, cam=c, env=e, ov=[st(tx, t, d * t0 + .05, size=104, y=250)], cap_y=1600)
def crowdm(t, xs, z=0, bare=(), pose=None):
    o = []
    for i, (x, dz, s) in enumerate(xs): o += character(M(T(x, 0, z + dz), Ry(-.06 * x)), s, mitts(MC[i % 6], **dict(dict(mouth='flat', eyes=L, larm=(.35, .25), rarm=(.35, .25)), **(pose(i) if pose else {}))), t)
    return o
def s_mitt(t, d, G):
    sg = t / d; b = sg > .5; up = 1.35 if b else .35
    items = street(t, 24) + crowdm(t, ((-3.1, .4, NAN0), (0, .2, DAD0), (3.1, .4, HALE0), (-1.7, -2.4, folk(2)), (1.7, -2.4, folk(4)), (-4.6, -2.6, folk(5)), (4.6, -2.6, GD)), pose=lambda i: dict(larm=(up + .15 * math.sin(t * 6 + i), .1), rarm=(up - .15 * math.sin(t * 6 + i), .1), mouth='sad' if b else 'flat', hpitch=.15 if b else 0))
    items += [box(M(T(0, 1.0, 2.6), S(1.7, 1.6, 1.1)), hexc('ff9ac0'), 0, .2)] + [(q, m, c, e, bb) for q, m, c, e, bb in baby(M(T(0, 1.75, 2.8)), 'cry' if b else 'hmm', t, s=.72, larm=(1.2, .9), rarm=(1.2, .9))] + [ball(M(T(q * 1.15, 2.35, 3.6), S(.85)), hexc('d42a2a'), .06) for q in (-1, 1)]
    return dict(items=items, cam=fc(3.4, .4, sg, 42, 39, 8, .13), env=day_env(), ov=[tag('EVERYONE GETS MITTENS', 250, size=66)] if not b else [st("CAN'T POINT", t, d * .56, size=120, y=250)] if sg > .56 else [], cap_y=1600)
def s_none(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 20) + character(M(T(0, 0, 1.0)), OTIS, dict(mouth='flat' if sg < .8 else 'smile', eyes=L, larm=(1.25, .1) if b else (.1, .05), rarm=(1.25, .1) if b else (.1, .05), look=(0, -1) if b and sg < .75 else (0, 0), rprop=fing(SKIN3, .7) if b and sg > .7 else None), t)
    items += crowdm(t, ((-3.4, -3.4, NAN0), (3.4, -3.4, DAD0), (-6, -4, HALE0), (6, -4, MUM0)))
    return dict(items=items, cam=fc(2.0, 1.0, sg, 40, 34, 6.8, .12), env=day_env(), ov=[tag('NO MITTENS', 250, size=84)] if b else [], cap_y=1600)
def mansion(t):
    w = hexc('4a3a6a'); o = room(floor=hexc('6a5a7a'), wall=w, wall2=hexc('42335f'), w=30, d=24, h=16) + ground(hexc('6a5a7a'), y=-.04) + [box(M(T(0, 22, -12.2), S(70, 13, .4)), w, 0, 0)] + [box(M(T(0, .05, 0), S(9, .06, 24)), hexc('8a2a4a'), .02, 0)]
    for x in (-9.5, 9.5): o += [cyl(M(T(x, 7, -8), S(1.8, 14, 1.8)), WHITE, .05), box(M(T(x * .52, 7.6, -11.7), S(3.4, 6, .2)), (.16, .2, .42), .7, .03)]
    return o
def pile(cx, cz, n=46, w=2.6, seed=5):
    r = random.Random(seed); o = []
    for i in range(n):
        h = (i / n) ** 1.4; a = r.uniform(0, 6.28); q = w * (1 - .8 * h) * math.sqrt(r.random()); o += cracker(M(T(cx + q * math.cos(a), .4 + 4.4 * h, cz + q * math.sin(a) * .7), Ry(r.uniform(0, 3)), Rz(r.uniform(-.3, .3))), .72, ('d42a2a', '2f9a4a', '2f6fd0', 'e8a020')[i % 4], ('ffd23a', 'ffffff')[i % 2])
    return o
def s_house(t, d, G):
    sg = t / d; b = sg > .5; Z = 1.4
    if not b:
        items = mansion(t) + pile(-4.6, -3.2) + pile(4.8, -3.6, seed=8) + [box(M(T(0, 2.1, Z), S(6.4, .3, 2.4)), hexc('5a3a24'), 0, .08), box(M(T(0, 1.0, Z + .2), S(.8, 2, .8)), hexc('4a2f1c'))] + cracker(M(T(1.6, 2.6, Z + .3), Ry(.2)), .8) + character(M(T(0, .8, Z - 2.1)), MAN, dict(DOWN, mouth='flat', eyes=L, look=(.4, -.4)), t)
        return dict(items=items, cam=cam((0, 6.2, lerp(17, 14.5, sg * 2)), (0, 4.4, 0), 44), env=env(kenv(), sun_col=(.55, .5, .62), amb_sky=(.5, .47, .6)), ov=[tag('400 CRACKERS', 250, size=90)], cap_y=1600)
    k = (sg - .5) / .5; w = .06 * math.sin(t * 22) if k < .6 else 0
    items = mansion(t) + pile(-5.6, -4.6) + pile(5.8, -4.8, seed=8) + character(M(T(0, 0, .8)), MAN, dict(mouth='flat' if k < .6 else 'sad', eyes=L if k < .6 else 'tired', brows='sad', larm=(1.42 + w, -.12), rarm=(1.42 - w, -.12)), t) + cracker(M(T(w * 3, 3.75, 3.3)), .85)
    return dict(items=items, cam=fc(2.2, .8, k, 40, 35, 7.8), env=env(kenv(), sun_col=(.55, .5, .62), amb_sky=(.5, .47, .6)), ov=[], cap_y=1600)
def s_shout(t, d, G):
    sg = t / d; b = sg > .6
    if not b:
        sh = lambda i: dict(mouth='open' if abs(math.sin(t * 9 + i * 2)) > .4 else 'shock', eyes='wide', larm=(2.4 + .4 * math.sin(t * 9 + i), .3), rarm=(2.4 - .4 * math.sin(t * 9 + i), .3), jump=.3 * abs(math.sin(t * 8 + i)))
        items = street(t, 16, True) + crowdm(t, ((-2.9, .4, DAD0), (0, .7, NAN0), (2.9, .4, HALE0), (-1.6, -2.4, folk(2)), (1.6, -2.4, MUM0), (-4.6, -2.6, folk(5)), (4.6, -2.6, GD)), pose=sh)
        c = fc(3.4, .4, sg, 42, 39, 8.4, .12); i = min(2, int(sg / .2)); P_ = ((-2.6, 5.6, .4), (0, 5.9, .7), (2.6, 5.7, .4))[i]
        return dict(items=items, cam=c, env=nt(), ov=[bub(c, P_, ('GET THE|SHOP!', 'GET THE|SCHOOL!', 'GET THE|TURKEYS!')[i], 'say', 88)], cap_y=1600, shake=.04)
    k = (sg - .6) / .4
    items = mansion(t) + pile(5.8, -4.6, seed=8) + character(M(T(-.5, 0, .6), Ry(.75)), OTIS, dict(mouth='flat', eyes=L, hyaw=-.3, larm=(.1, .05), rarm=(lerp(.1, 1.62, ease(k / .35)), .1), rprop=fing(SKIN3, 1.0)), t)
    return dict(items=items, cam=fc(1.9, .6, k, 40, 34, 6.6, .02), env=env(kenv(), sun_col=(.6, .55, .62), amb_sky=(.5, .47, .58)), ov=[], cap_y=1600)
def s_him(t, d, G):
    sg = t / d; b = sg > .3; items = mansion(t) + pile(-5.6, -4.8) + character(M(T(0, 0, .8)), MAN, dict(mouth='open' if (sg < .24 or .36 < sg < .92) else 'flat', talk=.7 if (sg < .24 or .36 < sg < .92) else 0, eyes='wide', brows='sad', larm=(.1, .05), rarm=(1.3, -.6) if not b else (.1, .05), tear=sg > .6), t)
    c = fc(1.6, .8, sg, 39, 33, 11)
    return dict(items=items, cam=c, env=env(kenv(), sun_col=(.6, .55, .62), amb_sky=(.5, .47, .58)), ov=[bub(c, (0, 8.2, .8), 'ME?', 'say', 120)] if sg < .3 else [], cap_y=1600)
def s_mine(t, d, G):
    sg = t / d; b = sg > .52
    items = street(t, 24, True)
    if not b: items += character(M(T(-1.7, 0, .8), Ry(.15)), OTIS, dict(mouth='open' if sg > .1 else 'smile', talk=1, eyes=L, larm=(.1, .05), rarm=(.6, .5)), t) + character(M(T(1.5, 0, .4), Ry(-.15)), MAN, dict(mouth='smile', eyes='wide', larm=(.6, .3), rarm=(.1, .05), hyaw=-.3), t)
    else:
        w = 1; items += character(M(T(-2.3, 0, 2.0), Ry(.3)), OTIS, dict(walk=w, mouth='grin', eyes=L), t) + character(M(T(.7, 0, 1.4), Ry(.3)), MAN, dict(walk=w, mouth='grin', eyes='happy'), t)
        items += turkey(M(T(3.4, .3 + .3 * abs(math.sin(t * 8)), -.8), S(1.2))) + turkey(M(T(-3.2, .3 + .3 * abs(math.sin(t * 8 + 1)), -2.6), S(1.2))) + [(q, M(T(.3, .3 * abs(math.sin(t * 6)), -9), S(.62), Rz(.04 * math.sin(t * 6)), m), c, e, bb) for q, m, c, e, bb in shopfront(-5.4, 0, hexc('5f8a6a'), hexc('d42a5a'), night=True) + shopfront(5.4, 0, hexc('a85a48'), hexc('2f7de0'), night=True)]
    c = fc(2.9 if not b else 3.4, .8, sg, 41, 38, 8.2, .1)
    return dict(items=items, cam=c, env=nt(), ov=sold(t, d * .08, 'MINE') if not b else [tag('EVERYTHING COMES TOO', 250, size=62)], cap_y=1600)
HATS = lambda c: lambda hd: [box(M(hd, T(0, 1.45, 0), S(1.42, .3, 1.42)), hexc(c), .15, .02)] + [box(M(hd, T(x, 1.72, z), Rz(.785), S(.32, .32, .06)), hexc(c), .15, 0) for z in (.68,) for x in (-.5, 0, .5)]
def crow(s, c): return dict(s, hat=None, head_extra=HATS(c))
def s_table(t, d, G):
    sg = t / d; b = sg > .62; Z = 3.4
    if not b:
        k = sg / .62; pulled = k > .45; g = .25 if not pulled else .9
        items = kitchen(t) + tbl(Z) + turkey(M(T(0, 2.4, Z), S(1.0))) + character(M(T(-1.6, .8, Z - 2.1), Ry(.3)), crow(OTIS, 'e8a020') if pulled else OTIS, dict(mouth='grin', eyes=L if not pulled else 'happy', larm=(.1, .05), rarm=(1.75, .25)), t) + character(M(T(1.7, .5, Z - 2.3), Ry(-.25)), dict(MAN, head_extra=lambda hd: tophat(hd)[-3:] + HATS('d42a2a')(hd)) if pulled else MAN, dict(mouth='grin' if pulled else 'smile', eyes='happy' if pulled else 'wide', larm=(1.6, .15), rarm=(.1, .05)), t)
        for x, s, i in ((-4.2, NAN0, 0), (4.4, DAD0, 1), (0, MUM0, 2)): items += character(M(T(x, .6, Z - 4.8)), crow(s, MC[i]), dict(DOWN, mouth='grin', eyes='happy'), t)
        if not pulled: items += cracker(M(T(.05, 4.5, Z - .6)), .8)
        else:
            r = random.Random(4); u = (k - .45) / .55; items += [box(M(T(.05 + r.uniform(-3, 3) * min(1, u * 2.5), 4.8 + r.uniform(-1, 2.6) * min(1, u * 2.5) - 2.2 * u * u, Z - .6 + r.uniform(0, 1.2)), Rz(r.uniform(0, 3) + t * 4), S(.24, .24, .05)), hexc(r.choice(('ffd23a', 'd42a2a', '35b0ff', '4ad06a'))), .3, 0) for _ in range(40)]
        return dict(items=items, cam=fc(3.0, Z - 1, sg, 41, 38, 8.2, .16), env=kenv(), ov=[st('BANG', t, d * .62 * .45, bg=(40, 150, 80), size=150, y=250)] if pulled else [], cap_y=1600)
    items = lounge_(t) + couch(0, .2, hexc('3f6fb5')) + character(M(T(0, 1.8, .6)), dict(MAN, shoes=hexc('ff7ab0')), dict(lleg=-1.5, rleg=-1.5, jump=-1.55, mouth='grin', eyes='happy', larm=(.4, .1), rarm=(.4, .1)), t)
    items += [i for q in (-.62, .62) for i in slipper(M(T(q, 2.2 + .1 * math.sin(t * 7 + q * 4), 3.2), Rx(-.95)), 1.25)]
    return dict(items=items, cam=fc(2.2, 1.0, sg, 40, 36, 7.4, .12), env=cosy(t), ov=[tag('HE KEPT THE SLIPPERS', 250, size=68)], cap_y=1600)
def s_babypt(t, d, G):
    sg = t / d; b = sg > .52
    if not b:
        items = lounge_(t) + [box(M(T(-.9, 1.1, .8), S(2.3, 2.2, 1.8)), hexc('5b3d29'), 0, .1)] + babyp(M(T(-.9, 2.2, 1.1)), 'calm', t, 1.15, None if sg < .3 else (1.7 + .3 * math.sin(t * 9), .9), None if sg < .3 else (1.7 - .3 * math.sin(t * 9), .9), mouth='flat' if sg < .3 else 'grin') + character(M(T(2.5, 0, -.4), Ry(-.35)), MAN, dict(mouth='smile', eyes=L, larm=(1.3, .3), rarm=(.1, .05), lprop=mit('d42a2a')), t)
        return dict(items=items, cam=cam((.5, 5.4, 17), (.5, 4.4, 0), 42), env=cosy(t), ov=[tag('MITTENS OFF', 250, size=84)] if sg > .25 else [], cap_y=1600)
    k = (sg - .52) / .48
    items = lounge_(t) + babyp(M(T(-1.9, 2.2, .9), Ry(.2)), 'calm', t, 1.15, None, (1.35, 1.0), hyaw=.35) + [box(M(T(-1.9, 1.1, .6), S(2.3, 2.2, 1.8)), hexc('5b3d29'), 0, .1)] + character(M(T(1.7, 0, .7), Ry(-.2)), OTIS, dict(DOWN, mouth='flat' if k < .3 else 'shock', eyes='wide', look=(-.7, 0)), t)
    return dict(items=items, cam=fc(2.8, .7, k, 40, 36, 7.0), env=cosy(t), ov=sold(t, d * (.52 + .48 * .3), 'HERS', size=170, bg=(230, 60, 140)), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; b = sg > .46
    items = ground(hexc('eef2f8')) + snow(t, (0, 0, 0), 16, 16) + [(q, m, c, e, bb) for q, m, c, e, bb in house(0, -4.5, 11, 8.4, 'c86a8a')] + [box(M(T(0, 2.9, -1.85), S(3.0, 5.8, .2)), hexc('ff9ac0'), .05, .04), box(M(T(0, 4.6, -1.7), S(1.0, 1.0, .1)), hexc('ffd23a'), .2, .02)]
    items += character(M(T(-1.4, 0, .8), Ry(-.55)), OTIS, dict(mouth='open' if .5 < sg < .85 else 'flat', talk=1 if .5 < sg < .85 else 0, eyes=L if b else 'tired', larm=(.1, .05), rarm=(1.5, .1) if b else (.1, .05), rprop=fing(SKIN3, 1.0) if b else None), t) + baby(M(T(1.9, 1.2, .8), Ry(-.2)), 'happy', t, s=1.0) + [box(M(T(2.0, .55, .8), S(1.9, 1.1, 1.5)), hexc('ff9ac0'), 0, .15)]
    return dict(items=items, cam=fc(2.8, .6, sg, 40, 36, 7.4, .1), env=day_env(), ov=[tag('NUMBER 9', 250, size=84)] if not b else [tag('WHAT WOULD YOU POINT AT?', 260, dark=True, size=58)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you point at something, [flat] it's yours.", fn=s_hook, music=1.0, pad=.5, sfx=P((.02, 'whoosh', .4), (.56, 'cash', .8))),
    dict(say="[n] Dad pointed at a wasp. [flat] Now it lives with us.", fn=s_wasp, music=1.0, pad=.35, sfx=P((.02, 'buzz', .35), (.54, 'ding', .5), (.6, 'buzz', .2))),
    dict(say="[n] Mr Hale gave someone directions. [flat] He owns the train station.", fn=s_hale, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.58, 'cash', .7))),
    dict(say="[n] The baby next door points at everything. [flat] She's our landlord.", fn=s_baby, music=1.0, pad=.4, sfx=P((.15, 'pop', .5), (.28, 'pop', .5), (.4, 'pop', .5), (.5, 'pop', .5), (.63, 'cash', .7))),
    dict(say="[up] Me? I'm Otis. I'm ten. [n] I've never pointed at anything. [flat] My mum says it's rude.", fn=s_me, music=.95, pad=.35, sfx=P((.02, 'pop', .4), (.52, 'whoosh', .4))),
    dict(say="[drama] But on Christmas Eve, a man gets off the train. [n] And he's pointing, with both hands.", fn=s_man, music=.5, pad=.4, sfx=P((.02, 'huss', .5), (.56, 'boom', .9))),
    dict(say="[fast] The shop. The school. Every single turkey. [n] He got Nan's slippers. [flat] She was in them.", fn=s_spree, music=1.1, pad=.35, sfx=P((.02, 'cash', .5), (.18, 'cash', .5), (.34, 'cash', .5), (.52, 'whoosh', .4), (.78, 'pop', .7))),
    dict(say="[n] Then he gives everyone mittens. [flat] Because you can't point, in mittens.", fn=s_mitt, music=.8, pad=.35, sfx=P((.02, 'pop', .4), (.56, 'power_down', .6))),
    dict(say="[n] Nobody gave me any. [flat] I've never pointed. Why would they?", fn=s_none, music=.6, pad=.5, sfx=P((.45, 'ding', .5), (.7, 'riser', .4))),
    dict(say="[n] So I go up to his house. He's got four hundred crackers. [sad] And nobody to pull one with.", fn=s_house, music=.4, pad=.6, sfx=P((.02, 'door', .8),)),
    dict(say="[fast] Everyone's shouting, get the shop! Get the school! Get the turkeys! [drama] So I point. At him.", fn=s_shout, music=.8, pad=.6, sfx=P((.02, 'cheer', .4), (.6, 'boom', .7), (.75, 'ding', .5))),
    dict(say="[whisper] He goes, me? [sad] Nobody's ever pointed at me before.", fn=s_him, music=.35, pad=.7, sfx=P()),
    dict(say="[n] He's mine now. So he has to come to ours for Christmas. [up] And everything he's got, comes with him.", fn=s_mine, music=.9, pad=.35, sfx=P((.08, 'cash', .8), (.53, 'whoosh', .5), (.7, 'thud', .4), (.85, 'thud', .4))),
    dict(say="[n] He'd given it all back by pudding. [flat] Nan let him keep the slippers.", fn=s_table, music=1.0, pad=.45, sfx=P((.28, 'snap', 1.0), (.3, 'cheer', .5), (.63, 'pop', .4))),
    dict(say="[n] Then he took the baby's mittens off. [flat] She pointed at me.", fn=s_babypt, music=.8, pad=.5, sfx=P((.25, 'pop', .5), (.52, 'riser', .3), (.67, 'cash', .9))),
    dict(say="[flat] I live at number nine now. [up] So. What would you point at first?", fn=s_end, music=1.0, pad=1.1, sfx=P((.02, 'door', .5), (.46, 'pop', .5))),
]
