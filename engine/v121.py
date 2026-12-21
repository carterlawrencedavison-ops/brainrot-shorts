"""Short 121 — 'In this town, if you say back in my day, you actually go back.' Grandad said it on the bus: now everyone's on a horse. Mr Hale said it in assembly and came back with a perm. Nan says it every Friday on purpose (the chips were four pence). Teddy's ten; he tried it once and went back to Tuesday (it rained). Christmas Day, Grandad sees an old photo, says it, and doesn't come back. His dinner goes cold. Nobody can fetch him: you can only go to your own day. But Teddy knows all his stories (told four hundred times): 'back in... Grandad's day'. 1962, everything's brown, even the dinner. He isn't stuck; he's having Christmas dinner with his mum. 'Five more minutes.' 'Is he yours?' 'Yeah. He's mine.' She gives Teddy the biggest roast potato he's ever seen, fixes Grandad's collar: 'go on, they'll be waiting.' They waited. Grandad looks round the table: 'this is my day.' Then Nan comes back, with chips. ~70s story."""
import math, random, functools
from PIL import Image, ImageDraw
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
from v108 import tbl, dinner, potato
from lib4 import turkey

OUTFILE = 'Short 121 - Back In My Day.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1210; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen sixty two.': '1962.', 'Nineteen sixty two.': '1962.', 'four pence.': '4p.', 'Four hundred times.': '400 times.', "I'm ten.": "I'm 10."}
HIGHLIGHT = ['back', 'day', 'horse', 'perm', 'purpose', '4p', 'chips', 'teddy', 'tuesday', 'photo', 'cold', '400', '1962', 'brown', 'dinner', 'mum', 'mine', 'yours', 'potato', 'waited', 'waiting', 'this', 'stories']

TED = dict(skin=SKIN, shirt=hexc('ffb21f'), sleeve=hexc('ffb21f'), stripe=hexc('d4481f'), pants=hexc('2f4f8f'), hair=(hexc('7a3f1c'), 'curly'), scale=.82, seed=1211)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
def crown(c): return lambda hd: [box(M(hd, T(0, 1.5, 0), S(1.42, .3, 1.42)), hexc(c), .12, .02)] + [box(M(hd, T(x, 1.72, .68), Rz(.785), S(.3, .3, .06)), hexc(c), .12, 0) for x in (-.45, 0, .45)]
TEDC = dict(TED, head_extra=crown('35c8d8')); MUMC = dict(MUM0, head_extra=crown('f0b429')); DADC = dict(DAD0, head_extra=crown('3aa655')); GDC = dict(GD, head_extra=crown('d42a6a'))
# Grandad's mum, 1962: flowery pinny and headscarf
GMUM = dict(skin=SKIN, shirt=hexc('6f8f7a'), sleeve=hexc('6f8f7a'), pants=hexc('8a6a4a'), hair=(hexc('5a3418'), 'curly'), scale=.98, seed=1212,
            head_extra=lambda hd: [box(M(hd, T(0, -1.3, .56), S(1.6, 2.3, .06)), hexc('f2e2c0'), .05, .05)] + [ball(M(hd, T(x, y, .6), S(.26, .26, .08)), hexc('d4583a')) for x, y in ((-.5, -.6), (.45, -.9), (-.25, -1.4), (.5, -1.8), (-.5, -2.1))] + [box(M(hd, T(0, 1.18, .1), S(1.5, .26, 1.44)), hexc('d4583a'), 0, .06)])
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); Z = 3.4
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def poof(x, y, z, k, s=1.0):
    """cloud of smoke; k 0..1"""
    if not 0 < k < 1: return []
    r = random.Random(3); o = []
    for i in range(16):
        a = r.uniform(0, 6.28); e = eout(k) * 2.4 * s; o.append(ball(M(T(x + math.cos(a) * e * r.uniform(.3, 1), y + r.uniform(-2.2, 2.2) * s + k, z + .5 + math.sin(a) * .8), S(1.5 * s * (1 - k) ** .6 * r.uniform(.6, 1.1))), WHITE, .45))
    return o
def old(e): return env(e, sun_col=(.95, .72, .42), amb_sky=(.64, .5, .34), amb_gnd=(.4, .3, .18))
def horse(m, t, L=6.4):
    c = hexc('8a5228'); d = hexc('3a2010')
    o = [box(M(m, T(0, 3.3, 0), S(L, 1.7, 1.5)), c, 0, .25)]
    for x in (-L / 2 + .5, L / 2 - .5):
        for q in (-.45, .45): o += [box(M(m, T(x, 1.4, q), Rz(.12 * math.sin(t * 5 + x + q * 4)), S(.5, 2.8, .5)), c, 0, .08), box(M(m, T(x, .2, q), S(.58, .4, .58)), d)]
    h = M(m, T(L / 2 + .3, 4.6, 0), Rz(-.45)); o += [box(M(h, S(1.0, 2.8, 1.0)), c, 0, .15), box(M(h, T(-.55, .2, 0), S(.3, 2.8, .4)), d)]
    f = M(m, T(L / 2 + 1.3, 6.0, 0), Rz(.05 * math.sin(t * 3))); o += [box(M(f, Rz(-.35), S(2.1, .95, .95)), c, 0, .15), box(M(f, T(.85, -.35, 0), S(.7, .7, 1.0)), hexc('c98f5e'), 0, .1), box(M(f, T(-.7, .75, .25), S(.25, .6, .25)), c), box(M(f, T(-.7, .75, -.25), S(.25, .6, .25)), c)]
    o += [ball(M(f, T(-.1, .2, .48), S(.34, .4, .12)), WHITE, .2), ball(M(f, T(-.05, .18, .55), S(.17, .22, .08)), BLACK)]
    return o + [box(M(m, T(-L / 2 - .3, 3.0, 0), Rz(-.35 + .1 * math.sin(t * 4)), S(.4, 2.2, .4)), d, 0, .1)]
def street(t, n=16): return snowy_street(t, night=False, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 18) if n else [])
def table_people(t, sty, z=Z):
    o = kitchen(t) + tbl(z) + turkey(M(T(0, 2.45, z - .1), S(.6)))
    for x in (-2.6, 2.6): o += dinner(M(T(x, 2.36, z + .2), S(.5)), .6, 3)
    for x, s, p in sty: o += character(M(T(x, .75, z - 2.2), Ry(-.06 * x)), s, dict(DOWN, **p), t)
    return o

def s_hook(t, d, G):
    sg = t / d; g = sg > .62; k = (sg - .62) / .3
    items = lounge_(t) + character(M(T(-2.6, 0, .3), Ry(.25)), MUM0, dict(DOWN, mouth='smile' if not g else 'shock', eyes='open' if not g else 'wide', hyaw=.35), t) + character(M(T(2.5, 0, .3), Ry(-.25)), TED, dict(DOWN, mouth='smile' if not g else 'flat', eyes='open' if not g else 'tired', hyaw=-.35), t)
    if not g: items += character(M(T(0, 0, .6)), GD, dict(mouth='open', talk=1 if sg > .28 else 0, eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    items += poof(0, 3.2, .6, k)
    c = fc(3.2, .4, sg, 41, 37, 8.2)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (0, 5.8, .6), 'BACK IN|MY DAY', 'say', 84)] * (.28 < sg < .62) + [st('GONE', t, d * .68, size=150, y=300)] * (sg > .68), cap_y=1600, flash=.5 * max(0, 1 - abs(sg - .62) / .04))
def s_horse(t, d, G):
    sg = t / d; b = sg > .5; X = -.9
    if not b:
        items = ground(hexc('3a3f4c')) + [box(M(T(0, 7, -3), S(30, 16, .3)), hexc('d42a2a'), 0, 0)] + [box(M(T(x, 6.4, -2.8), S(3.4, 2.6, .1)), (.7, .85, 1), .6, .05) for x in (-4, 0, 4)]
        for x in (-2.7, 0, 2.7): items += [box(M(T(x, 1.4, -.3), S(2.5, .8, 2.2)), hexc('2f5fb0'), 0, .15), box(M(T(x, 3.0, -1.5), S(2.5, 3.4, .5)), hexc('2f5fb0'), 0, .15)]
        for x, s, p in ((-2.7, folk(3), dict(mouth='flat', eyes='open')), (0, GD, dict(mouth='open', talk=1, eyes='happy')), (2.7, folk(4), dict(mouth='flat', eyes='open'))): items += character(M(T(x, 2.0, -.2)), s, dict(DOWN, lleg=-1.5, rleg=-1.5, jump=-1.5, **p), t)
        c = fc(3.3, 0, sg, 41, 39, 8, .14)
        return dict(items=items, cam=c, env=env(kenv()), ov=[bub(c, (0, 5.0, -.2), 'BACK IN|MY DAY', 'say', 80)] if sg > .15 else [], cap_y=1600)
    items = street(t) + horse(M(T(X, .1 * abs(math.sin(t * 5)), 0), S(.86)), t, 7.0)
    for i, (x, s) in enumerate(((-3.1, folk(4)), (-1.2, folk(3)), (.7, GD))): items += character(M(T(x, 2.15 + .1 * abs(math.sin(t * 5)), .15), S(.84)), s, dict(DOWN, lleg=-.5, rleg=-.5, mouth=('shock', 'flat', 'grin')[i], eyes=('wide', 'tired', 'happy')[i]), t)
    return dict(items=items, cam=cam((.2, 5.4, 21.0), (.2, 4.7, 0), 43), env=old(day_env()), ov=[(ui.label_tag('THE NUMBER 9', bg=(255, 255, 255), size=72), 540, 270)], cap_y=1600, flash=.6 * max(0, 1 - abs(sg - .52) / .05))
PERM = lambda hd: [ball(M(hd, T(math.sin(a) * .85, .95 + math.cos(a) * .85, -.15 + .1 * (i % 2)), S(.95)), hexc('5a3418')) for i, a in enumerate([-2.0 + k * .5 for k in range(9)])] + [ball(M(hd, T(x, 1.6, .25), S(.8)), hexc('5a3418')) for x in (-.5, 0, .5)]
def s_perm(t, d, G):
    sg = t / d; b = sg > .56; k = (sg - .42) / .22
    items = room(floor=hexc('b88a5a'), wall=hexc('e6d6a8'), wall2=hexc('d8c898'), w=30, d=22, h=14) + ground(hexc('b88a5a'), y=-.04) + [box(M(T(0, 7, -10.4), S(13, 11, .3)), hexc('8a2a3a'), 0, 0), box(M(T(0, 18, -10.6), S(60, 12, .4)), hexc('e6d6a8'), 0, 0)]
    if not .42 < sg < .54: items += character(M(T(0, .4, 0)), dict(HALE0, hair=None, head_extra=PERM, shirt=hexc('e8843a'), sleeve=hexc('e8843a')) if b or sg >= .54 else HALE0, dict(mouth='flat' if b else 'open', talk=0 if b else 1, eyes='open', larm=(.1, .05), rarm=(1.5, .3) if not b else (.1, .05)), t)
    items += poof(0, 3.6, 0, k) + [box(M(T(0, 1.4, 1.4), S(1.9, 2.8, .7)), hexc('6b4430'), 0, .06), box(M(T(0, 2.9, 1.4), Rx(.3), S(2.2, .18, 1.2)), hexc('7a5038'), 0, .04)]
    return dict(items=items, cam=fc(2.4, 0, sg, 41, 35, 8.2), env=env(kenv()), ov=[st('1986', t, d * .62, bg=(232, 100, 30), size=140, y=270)] if sg > .62 else [tag('ASSEMBLY', 250, size=66)] if sg < .4 else [], cap_y=1600)
def chips(m, s=1.0):
    return [box(M(m, T(0, .5 * s, 0), S(1.5 * s, 1.0 * s, .9 * s)), hexc('f4f1e4'), .05, .06), box(M(m, T(0, .45 * s, .47 * s), S(1.2 * s, .5 * s, .04)), hexc('c8c4b4'), 0, 0)] + [box(M(m, T((-.55 + i * .18) * s, (1.15 + .12 * (i % 3)) * s, (.12 * (i % 2)) * s), Rz(.18 * math.sin(i * 2.3)), S(.16 * s, .75 * s, .16 * s)), hexc('f7c744'), .12, .02) for i in range(7)]
def s_nan(t, d, G):
    sg = t / d; b = sg > .55
    items = ground(hexc('b8a888')) + [box(M(T(0, 6, -4.5), S(16, 12, 3)), hexc('5a7a8a'), 0, .1), box(M(T(0, 8.6, -2.9), S(9.5, 1.9, .3)), hexc('f2ead0'), .3, .06), box(M(T(0, 4.6, -2.95), S(8.5, 4.6, .1)), (1, .86, .55), .75, .02), box(M(T(0, 2.0, -2.4), S(9.2, .5, 1.4)), hexc('f2ead0'), 0, .06)]
    items += character(M(T(-1.6, .2, -2.95), S(.85)), folk(1, shirt=WHITE, sleeve=WHITE), dict(DOWN, mouth='smile', eyes='open'), t) if False else []
    items += character(M(T(0, 0, .8)), dict(NAN0, scale=1.0), dict(mouth='grin', eyes='happy' if b else 'open', larm=(1.35, .12), rarm=(1.35, .12), lprop=lambda h: chips(M(h, Rx(1.35), T(0, .35, .15)), .95), rprop=lambda h: chips(M(h, Rx(1.35), T(0, .35, .15)), .95)), t)
    c = fc(2.7, .8, sg, 40, 37, 8.4)
    return dict(items=items, cam=c, env=old(day_env()), ov=[(ui.label_tag('CHIPS 4p', bg=(20, 20, 30), fg=(255, 220, 60), size=110), 540, 280)], cap_y=1600)
def rain(t, n=70):
    r = random.Random(8); return [box(M(T(r.uniform(-7, 7), 11 - ((t * 15 + r.uniform(0, 11)) % 11), r.uniform(-5, 4)), S(.05, .7, .05)), (.6, .75, .95), .4, 0) for _ in range(n)]
def s_me(t, d, G):
    sg = t / d; b = sg > .56
    if not b:
        items = lounge_(t) + character(M(T(0, 0, .8)), TED, dict(mouth='grin' if sg < .36 else 'open', talk=1 if sg > .4 else 0, eyes='open', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 10), .2) if sg < .3 else (.1, .05)), t)
        return dict(items=items, cam=fc(2.0, .8, sg, 40, 36, 6.6), env=cosy(t), ov=[tag('TEDDY, 10', 250, size=76)], cap_y=1600)
    items = ground(hexc('8a93a0')) + [box(M(T(0, 6, -9), S(40, 13, .5)), hexc('6b7280'), 0, 0)] + [box(M(T(x, 5, -8.6), S(2.6, 3, .1)), hexc('9ab0c4'), .2, .03) for x in (-6, 0, 6)] + rain(t) + [cyl(M(T(x, .02, z), S(s, .04, s * .7)), hexc('b8c4d2'), .1) for x, z, s in ((-2, 2, 2.4), (1.6, 1.0, 3.0))]
    items += character(M(T(0, 0, .8)), TED, dict(DOWN, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fc(2.0, .8, sg, 40, 36, 6.6), env=env(WINTER_DAY, sun_col=(.5, .52, .58), amb_sky=(.5, .54, .62), sky_top=(.4, .45, .52), sky_bot=(.6, .64, .7)), ov=[st('LAST TUESDAY', t, d * .6, bg=(70, 90, 120), size=110, y=270)] if sg > .6 else [], cap_y=1600, flash=.5 * max(0, 1 - abs(sg - .57) / .03))
def frame3(m, s=1.0):
    """old brown photo of a woman and a boy in a gold frame"""
    o = [box(M(m, S(3.0 * s, 3.6 * s, .2 * s)), hexc('c79a3a'), .1, .06), box(M(m, T(0, 0, .1 * s), S(2.5 * s, 3.1 * s, .06 * s)), hexc('e2c896'), .15, 0)]
    for x, h, c in ((-.45, .2, '7a5a3a'), (.6, -.45, '8a6a48')):
        o += [box(M(m, T(x * s, (h - .6) * s, .16 * s), S(.95 * s if x < 0 else .7 * s, 1.3 * s, .04)), hexc(c), .05, 0), box(M(m, T(x * s, (h + .45) * s, .17 * s), S(.62 * s, .62 * s, .05)), hexc('d8b080'), .1, .03), box(M(m, T(x * s, (h + .8) * s, .18 * s), S(.7 * s, .24 * s, .06)), hexc('4a3018'))]
        o += [box(M(m, T((x + q) * s, (h + .48) * s, .21 * s), S(.08 * s, .13 * s, .03)), BLACK) for q in (-.14, .14)] + [box(M(m, T(x * s, (h + .26) * s, .21 * s), S(.26 * s, .06 * s, .03)), BLACK)]
    return o
def s_photo(t, d, G):
    sg = t / d; g = sg > .66; k = (sg - .66) / .26
    items = lounge_(t)
    if not g: items += character(M(T(-.9, 0, .6), Ry(.15)), GDC, dict(mouth='smile' if sg < .45 else 'open', talk=1 if .45 < sg else 0, eyes='open' if sg < .3 else 'happy', larm=(.1, .05), rarm=(1.35, .15), hyaw=.25, rprop=lambda h: frame3(M(h, Rx(1.35), T(.35, .75, .35), Ry(-.2)), .62)), t)
    else: items += frame3(M(T(.6, .35, 1.4), Rx(-1.2)), .62)
    items += poof(-.9, 3.2, .6, k)
    c = fc(2.4, .6, sg, 40, 35, 7.8)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('CHRISTMAS DAY', 250, size=70)] if sg < .42 else [bub(c, (-.9, 6.4, .6), 'BACK IN|MY DAY', 'say', 80)] if not g else [], cap_y=1600, flash=.5 * max(0, 1 - abs(sg - .66) / .03))
def s_wait(t, d, G):
    sg = t / d; b = sg > .55; h = 0 if sg < .28 else 1 if sg < .55 else 2
    if not b:
        items = table_people(t, ((-2.7, MUMC, dict(mouth='flat', eyes='open', hyaw=.5)), (2.7, DADC, dict(mouth='flat', eyes='open', hyaw=-.5))))
        items += [box(M(T(0, 3.6, Z - 2.6), S(2.2, 3.6, .3)), hexc('7a4a2a'), 0, .1)]
        return dict(items=items, cam=fc(3.3, Z - 1, sg, 41, 38, 8, .14), env=kenv(), ov=[(ui.label_tag(('1 HOUR', '2 HOURS')[h], bg=(20, 20, 30), fg=(255, 90, 60), size=110), 540, 270)], cap_y=1600)
    items = kitchen(t) + tbl(Z) + [box(M(T(0, 3.6, Z - 2.6), S(2.4, 4.2, .3)), hexc('7a4a2a'), 0, .1)] + dinner(M(T(0, 2.36, Z), S(.8)), .7, 3)
    items += character(M(T(-2.0, .75, Z - 2.4), Ry(.35)), TEDC, dict(DOWN, mouth='sad', eyes='open', brows='sad', hyaw=.3), t)
    return dict(items=items, cam=cam((0, 6.0, Z + 10.5), (-.4, 3.9, Z - 1), lerp(44, 40, sg)), env=env(kenv(), amb_sky=(.48, .5, .58)), ov=[(ui.label_tag("GRANDAD'S", bg=(212, 42, 106), fg=(255, 255, 255), size=70), 540, 300)], cap_y=1600)
def s_rule(t, d, G):
    sg = t / d; b = sg > .56
    if not b:
        items = lounge_(t) + character(M(T(-1.6, 0, .5), Ry(.2)), MUMC, dict(mouth='sad', eyes='open', brows='sad', larm=(.1, .05), rarm=(.1, .03)), t) + character(M(T(1.6, 0, .5), Ry(-.2)), DADC, dict(mouth='flat', eyes='open', brows='sad', larm=(.9, .5), rarm=(.9, .5)), t)
        return dict(items=items, cam=fc(2.8, .5, sg, 40, 38, 8), env=cosy(t), ov=[st('YOUR OWN DAY ONLY', t, d * .3, size=84, y=260)] if sg > .3 else [], cap_y=1600)
    items = lounge_(t) + couch(0, -.4, hexc('3f6fb5')) + character(M(T(-1.6, 1.95, -.1), Ry(.2)), GD, dict(lleg=-1.5, rleg=-1.5, jump=-1.4, mouth='open', talk=1, eyes='happy', larm=(1.4 + .5 * math.sin(t * 8), .4), rarm=(.4, .05), hyaw=.3), t) + character(M(T(1.6, 1.95, -.1), Ry(-.1)), TED, dict(lleg=-1.5, rleg=-1.5, jump=-1.4, mouth='smile', eyes='open', hyaw=-.35, larm=(.4, .05), rarm=(.4, .05)), t)
    n = min(400, int(1 + (sg - .56) / .3 * 400))
    return dict(items=items, cam=fc(2.8, 0, sg, 40, 36, 7.0), env=old(cosy(t)), ov=[(ui.label_tag(f'SAME STORY x {n}', bg=(255, 255, 255), size=76), 540, 270)], cap_y=1600)
def s_say(t, d, G):
    sg = t / d; g = sg > .82; k = (sg - .82) / .18
    items = lounge_(t) + poof(0, 2.8, 1, k, .9)
    if not g: items += character(M(T(0, 0, 1.0)), TEDC, dict(DOWN, mouth='flat' if sg < .4 else 'open', talk=1 if sg > .42 else 0, eyes='closed'), t)
    c = cam((0, 4.6, lerp(10.5, 8.0, ease(sg))), (0, 4.0, 1), 40)
    return dict(items=items, cam=c, env=env(cosy(t), amb_sky=(.44, .42, .44)), ov=[bub(c, (0, 5.7, 1), "BACK IN...|GRANDAD'S DAY", 'say', 70)] if .5 < sg < .82 else [], cap_y=1600, flash=.7 * max(0, 1 - abs(sg - .84) / .05), shake=.05 * sg)
def k62(t):
    """small brown 1962 kitchen"""
    w = hexc('ab9470'); o = room(floor=hexc('6a4e38'), wall=w, wall2=hexc('98835f'), w=20, d=16, h=11) + ground(hexc('6a4e38'), y=-.04) + [box(M(T(0, 17, -8.2), S(50, 14, .4)), w, 0, 0)]
    for i in range(-6, 7): 
        for j in range(5): o.append(ball(M(T(i * 1.5 + .75 * (j % 2), 4.4 + j * 1.5, -7.72), S(.55, .55, .06)), hexc('8a6f48')))
    o += [box(M(T(-6.2, 1.9, -5.8), S(3.4, 3.8, 3.0)), hexc('e6dcc0'), 0, .1), box(M(T(-6.2, 1.8, -4.27), S(2.5, 1.8, .06)), hexc('3a2a1c'), 0, .03), box(M(T(6.2, 1.7, -6), S(4.5, 3.4, 2.4)), hexc('6b4424'), 0, .06)]
    o += [box(M(T(6.2, 4.3, -5.9), S(2.6, 1.8, 1.4)), hexc('5a3418'), 0, .1), box(M(T(5.9, 4.3, -5.17), S(1.5, 1.2, .06)), hexc('d8c08a'), .3, .03)]
    return o + tree_pine(-7.2, -3.0, .0001)
def e62(): return env(INDOOR, sun_col=(.72, .62, .48), amb_sky=(.58, .52, .43), amb_gnd=(.34, .28, .22), shadow_center=(0, 2, 1), shadow_size=20)
def t62(z): return [box(M(T(0, 2.1, z), S(6.4, .3, 2.6)), hexc('6b4424'), 0, .1), box(M(T(0, 2.29, z), S(6.5, .08, 2.7)), hexc('e8d4a4'), 0, .02), box(M(T(0, 1.16, z + 1.36), S(6.5, 2.3, .05)), hexc('e8d4a4'), 0, 0)] + [box(M(T(-2.7 + i * .9, 1.16, z + 1.4), S(.28, 2.3, .03)), hexc('b5803c'), 0, 0) for i in range(7)]
def brownd(m, s=1.0): return [cyl(M(m, T(0, .06, 0), S(2.6 * s, .12, 2.6 * s)), hexc('efe4c8'))] + [ball(M(m, T(x * s, .3 * s, z * s), S(.75 * s, .6 * s, .7 * s)), hexc(c)) for x, z, c in ((-.5, -.3, 'a87434'), (.3, -.5, '8a5a28'), (.6, .2, '9a682e'), (-.1, .3, '7a4a20'), (-.6, .4, 'b5803c'))]
def s_62(t, d, G):
    sg = t / d; b = sg > .7
    if b:
        items = k62(t) + t62(Z) + brownd(M(T(0, 2.36, Z), Rx(.25)), 1.5)
        return dict(items=items, cam=cam((0, 6.4, Z + 6.8), (0, 2.7, Z), 40), env=e62(), ov=[(ui.label_tag('DINNER (BROWN)', bg=(255, 255, 255), size=72), 540, 330)], cap_y=1500)
    k = sg / .3
    items = k62(t) + poof(0, 2.8, 1.2, k, .9) + (character(M(T(0, 0, 1.2)), TEDC, dict(DOWN, mouth='shock' if sg < .45 else 'flat', eyes='wide', hyaw=.5 * math.sin(t * 3)), t) if sg > .06 else [])
    return dict(items=items, cam=fc(2.4, 1.2, sg, 42, 38, 7.4), env=e62(), ov=[st('1962', t, d * .2, bg=(150, 92, 36), size=170, y=290)] if sg > .2 else [], cap_y=1600, flash=.7 * max(0, 1 - sg / .1))
def two(t, gp, mp, food=True): 
    o = k62(t) + t62(Z) + character(M(T(-1.5, .7, Z - 2.1), Ry(.16)), GDC, dict(DOWN, **gp), t) + character(M(T(1.5, .7, Z - 2.1), Ry(-.16)), GMUM, dict(DOWN, **mp), t)
    return o + (brownd(M(T(-1.5, 2.36, Z + .2)), .8) + brownd(M(T(1.5, 2.36, Z + .2)), .8) if food else [])
def s_there(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = k62(t) + t62(Z) + character(M(T(0, .7, Z - 2.1)), GDC, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, -.1), rprop=lambda h: [box(M(h, T(0, 0, .5), S(.1, .1, 1.0)), hexc('c8d0dc'), .2, 0)] + potato(M(h, T(0, .1, 1.0)), .6)), t) + brownd(M(T(0, 2.36, Z + .2)), .9)
        return dict(items=items, cam=fc(2.0, Z - 1, sg, 40, 37, 7.4, .14), env=e62(), ov=[], cap_y=1600)
    items = two(t, dict(mouth='grin', eyes='happy', hyaw=.35), dict(mouth='smile', eyes='happy', hyaw=-.35))
    return dict(items=items, cam=fc(2.8, Z - 1, sg, 40, 35, 7.8, .14), env=e62(), ov=[(ui.label_tag('HIS MUM', bg=(255, 255, 255), size=86), 540, 270, 1.0, pop(t, d * .74))] if sg > .74 else [], cap_y=1600)
def s_mine(t, d, G):
    sg = t / d
    if sg < .3:
        items = two(t, dict(mouth='open', talk=1, eyes='open'), dict(mouth='smile', eyes='open')); c = fc(2.8, Z - 1, sg, 40, 38, 7.8, .14)
        return dict(items=items, cam=c, env=e62(), ov=[bub(c, (-1.5, 6.3, Z - 2.1), '5 MORE|MINUTES', 'say', 72)] if sg > .1 else [], cap_y=1600)
    if sg < .66:
        items = k62(t) + character(M(T(0, 0, .8)), GMUM, dict(mouth='open' if sg > .48 else 'smile', talk=1 if sg > .48 else 0, eyes='open', look=(-.2, -.6), larm=(.1, .05), rarm=(.1, .05)), t); c = fc(2.0, .8, sg, 40, 35, 7.0)
        return dict(items=items, cam=c, env=e62(), ov=[bub(c, (0, 5.9, .8), 'IS HE YOURS?', 'say', 84)] if sg > .48 else [], cap_y=1600)
    items = k62(t) + character(M(T(0, 0, .8)), TEDC, dict(mouth='open' if sg < .93 else 'smile', talk=.8 if sg < .93 else 0, eyes='open', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.6, .8, sg, 38, 33, 6.4), env=e62(), ov=[st("HE'S MINE", t, d * .84, bg=(40, 150, 80), size=120, y=270)] if sg > .84 else [], cap_y=1600)
def s_go(t, d, G):
    sg = t / d; n = 0 if sg < .4 else 1
    if n == 0:
        items = k62(t) + t62(Z) + character(M(T(-2.1, 1.1, Z - 2.1), Ry(.2)), TEDC, dict(DOWN, mouth='shock', eyes='wide'), t) + character(M(T(2.0, .7, Z - 2.1), Ry(-.15)), GMUM, dict(mouth='grin', eyes='happy', larm=(1.2, .1), rarm=(.1, .05)), t)
        y = lerp(5.6, 3.6, eout(sg / .12)); items += [ball(M(T(0, y, Z + .3), S(2.9, 2.0, 2.2)), hexc('e0a23c'), .1), ball(M(T(-.4, y + .42, Z + .7), S(1.5, 1.0, 1.4)), hexc('f0bc58'), .1), cyl(M(T(0, 2.4, Z + .3), S(2.6, .1, 2.4)), WHITE)]
        return dict(items=items, cam=fc(3.0, Z - 1, sg, 41, 38, 8, .13), env=e62(), ov=[], cap_y=1600, shake=.12 if .1 < sg < .16 else 0)
    f = sg < .62
    items = k62(t) + character(M(T(-1.0, 0, .8), Ry(.55)), GDC, dict(mouth='sad' if not f else 'smile', eyes='open', brows='sad' if not f else None, tear=sg > .72, larm=(.1, .05), rarm=(.1, .03), hyaw=-.15), t) + character(M(T(1.25, 0, .8), Ry(-.55)), GMUM, dict(mouth='smile' if f else 'open', talk=0 if f or sg > .94 else .8, eyes='happy' if f else 'open', larm=(1.5 + .08 * math.sin(t * 9), .1) if f else (.1, .05), rarm=(.1, .05), hyaw=.15), t)
    c = fc(2.3, .8, sg, 40, 35, 7.4)
    return dict(items=items, cam=c, env=e62(), ov=[bub(c, (1.25, 6.1, .8), 'GO ON THEN', 'say', 84)] if sg > .66 else [], cap_y=1600)
def s_back(t, d, G):
    sg = t / d; b = sg > .42
    if not b:
        k = sg / .14
        items = table_people(t, ((-2.7, MUMC, dict(mouth='grin', eyes='happy', hyaw=.4)), (2.7, DADC, dict(mouth='grin', eyes='happy', hyaw=-.4)), (-.75, TEDC, dict(mouth='grin', eyes='happy')), (.85, GDC, dict(mouth='smile', eyes='open')))) + poof(0, 4.4, Z - 2, k, 1.0)
        return dict(items=items, cam=fc(3.4, Z - 1, sg, 41, 39, 8, .14), env=kenv(), ov=[st('THEY WAITED', t, d * .2, bg=(40, 150, 80), size=104, y=260)] if sg > .2 else [], cap_y=1600, flash=.5 * max(0, 1 - sg / .06))
    q = sg > .72
    items = table_people(t, ((-1.5, TEDC, dict(mouth='smile', eyes='open' if not q else 'happy', hyaw=.35)), (.9, GDC, dict(mouth='smile' if not q or sg > .95 else 'open', talk=.8 if q and sg < .95 else 0, eyes='open' if q else 'look', look=(math.sin(t * 2.4), 0), hyaw=.0 if q else .5 * math.sin(t * 2.4), tear=q))))
    c = fc(2.6, Z - 1, sg, 39, 33, 7.6, .14)
    return dict(items=items, cam=c, env=kenv(), ov=[bub(c, (.9, 6.7, Z - 2.1), 'THIS IS|MY DAY', 'say', 92)] if q else [], cap_y=1600)
def s_end(t, d, G):
    sg = t / d; b = sg > .3; k = sg / .3
    items = lounge_(t) + poof(0, 3, .8, max(.01, k), 1.0)
    if sg > .06: items += character(M(T(0, 0, .8)), dict(NAN0, scale=1.0), dict(mouth='grin', eyes='happy', larm=(1.35, .12), rarm=(1.35, .12), lprop=lambda h: chips(M(h, Rx(1.35), T(0, .35, .15)), 1.0), rprop=lambda h: chips(M(h, Rx(1.35), T(0, .35, .15)), 1.0)), t)
    return dict(items=items, cam=fc(2.7, .8, sg, 40, 35, 8), env=cosy(t), ov=[tag('WHICH DAY WOULD YOU GO BACK TO?', 270, dark=True, size=43)] if sg > .45 else [], cap_y=1600, flash=.5 * max(0, 1 - sg / .08))

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you say, back in my day, [flat] you actually go back.", fn=s_hook, music=1.0, pad=.25, sfx=P((.02, 'whoosh', .4), (.62, 'boom', .6))),
    dict(say="[n] Grandad said it on the bus. [flat] Now everyone's on a horse.", fn=s_horse, music=1.0, pad=.2, sfx=P((.02, 'pop', .4), (.5, 'whoosh', .6))),
    dict(say="[n] Mr Hale said it in assembly. [flat] He came back with a perm.", fn=s_perm, music=1.0, pad=.25, sfx=P((.42, 'whoosh', .6), (.62, 'ding', .5))),
    dict(say="[n] Nan says it every Friday, on purpose. [flat] The chips were four pence.", fn=s_nan, music=1.0, pad=.15, sfx=P((.02, 'whoosh', .4), (.7, 'cash', .5))),
    dict(say="[up] Me? I'm Teddy. [n] I'm ten. I tried it once. [flat] I went back to Tuesday. It rained.", fn=s_me, music=.9, pad=.25, sfx=P((.02, 'whoosh', .4), (.56, 'whoosh', .6), (.62, 'sad_trombone', .4))),
    dict(say="[n] But Christmas Day, Grandad sees an old photo. [flat] Back in my day. [drama] And he doesn't come back.", fn=s_photo, music=.7, pad=.3, sfx=P((.02, 'ding', .4), (.65, 'whoosh', .7), (.85, 'power_down', .5))),
    dict(say="[n] One hour. Two hours. [sad] His dinner's gone cold.", fn=s_wait, music=.5, pad=.35, sfx=P((.03, 'snap', .4), (.28, 'snap', .4))),
    dict(say="[n] Nobody can fetch him. You can only go to your own day. [flat] But I know all his stories. He's told me four hundred times.", fn=s_rule, music=.8, pad=.2, sfx=P((.3, 'thud', .5), (.56, 'pop', .5))),
    dict(say="[drama] So I shut my eyes. Back in, Grandad's day.", fn=s_say, music=.3, pad=.5, sfx=P((.1, 'riser', .6), (.82, 'boom', .8))),
    dict(say="[n] Nineteen sixty two. [flat] Everything's brown. Even the dinner.", fn=s_62, music=.8, pad=.25, sfx=P((.02, 'whoosh', .5), (.2, 'pop', .5), (.7, 'thud', .5))),
    dict(say="[n] And there he is. He isn't stuck. [drama] He's having Christmas dinner, with his mum.", fn=s_there, music=.5, pad=.7, sfx=P((.74, 'ding', .4),)),
    dict(say="[n] He goes, five more minutes. She looks at me. [q] Is he yours? [n] I go, yeah. He's mine.", fn=s_mine, music=.5, pad=.5, sfx=P((.1, 'pop', .4), (.48, 'pop', .4), (.84, 'ding', .5))),
    dict(say="[n] She gives me the biggest roast potato I've ever seen. Fixes his collar. [sad] And she goes, go on. They'll be waiting.", fn=s_go, music=.5, pad=.5, sfx=P((.1, 'thud', .8),)),
    dict(say="[n] And they were. Nobody had touched a thing. Grandad looks round the table. [drama] He goes, this is my day.", fn=s_back, music=.6, pad=.8, sfx=P((.01, 'whoosh', .6), (.2, 'pop', .4), (.74, 'ding', .4))),
    dict(say="[n] Then Nan came back. [flat] With chips.", fn=s_end, music=1.0, pad=1.4, sfx=P((.02, 'whoosh', .6), (.3, 'ding', .5))),
]
