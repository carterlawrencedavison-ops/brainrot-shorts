"""Short 130 — 'In this town, snow only falls on people who've been good.' The vicar's been good for eighty years: he's basically a snowman. Dad ate the advent calendar: he only gets it on one shoulder. Mr Hale gave a detention on Christmas Day: he's never even seen snow. Jojo (11) has never had one flake; the town thinks he's secretly evil, even the dog keeps an eye on him. Christmas Eve Santa checks the list by looking at who's covered in snow: everyone's white, Mr Hale's dry, and Jojo. Naughty list, red pen; Mr Hale high-fives him. Then Nan says 'Santa? Look up.' Two metres of snow, on Jojo's umbrella: he walks Nan to the shops every day so she doesn't get cold (it's been there the whole video). Santa crosses him off: top of the good list, gold pen. Then Nan shuts the umbrella: all two metres, on him. Best day ever. Mr Hale's bought an umbrella. 'Would you be a snowman, or bone dry?' ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v94 import house
from v102 import sheet
from v123 import dg
from lib4 import SANTA

OUTFILE = 'Short 130 - Snow Falls On Good People.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 96; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1300; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm eleven.": "I'm 11.", 'eighty years': '80 years', 'Two metres': '2 metres', 'two metres': '2 metres'}
HIGHLIGHT = ['snow', 'good', 'snowman', 'shoulder', 'advent', 'detention', 'jojo', 'flake', 'evil', 'dog', 'santa', 'list', 'naughty', 'red', 'gold', 'dry', 'up', 'umbrella', 'nan', 'cold', '2', 'metres', 'me', 'best', 'hale']

JOJO = dict(skin=SKIN3, shirt=hexc('2fae6a'), sleeve=hexc('2fae6a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('1a1210'), 'curly'), scale=.84, seed=1301)
NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); HALE0 = dict(HALE)
VIC = dict(skin=SKIN, shirt=hexc('1c1c24'), sleeve=hexc('1c1c24'), tie=WHITE, pants=hexc('1c1c24'), hair=(hexc('e8e8e8'), 'flat'), seed=1302)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); L = 'look'
SN = hexc('f4f8ff')
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def street(t, n=26, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + (snow(t, (0, 0, 0), n, 18) if n else [])
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def cap(x, z, s=1.0, amt=1.0, left=True, right=True, yaw=0.0):
    """snow sitting on someone's head and shoulders (world space)"""
    m = M(T(x, 0, z), Ry(yaw), S(s)); o = [ball(M(m, T(0, 4.85 + .25 * amt, 0), S(1.6 * amt + .2, .7 * amt, 1.6 * amt + .2)), SN, .12)]
    for q, on in ((-1, left), (1, right)):
        if on: o.append(ball(M(m, T(q * 1.0, 3.45 + .2 * amt, 0), S(1.0 * amt + .1, .55 * amt, 1.0 * amt + .1)), SN, .12))
    return o
def brol(h, pile=2.2, col='e8303a', shut=0.0):
    """open umbrella held up (hand frame: -y runs away from the hand), pile = snow on top"""
    c = hexc(col); o = [box(M(h, T(0, -1.6, .2), S(.16, 3.2, .16)), hexc('5a4030'), .05, .03)]
    w = lerp(5.2, .8, shut); o += [ball(M(h, T(0, -3.25, .2), S(w, .9, w)), c, .06), ball(M(h, T(0, -3.6, .2), S(.35)), c, .1)]
    if pile > 0: o += [ball(M(h, T(0, -3.6 - pile * .5, .2), S(4.6, pile * 1.25, 4.6)), SN, .12), ball(M(h, T(.3, -3.6 - pile * 1.05, .2), S(2.4, pile * .7, 2.4)), SN, .12)]
    return o
UMB = lambda pile=2.2, **k: dict(rarm=(2.9, -.32), rprop=lambda h: brol(h, pile, **k))
def jojo(m, t, pile=2.2, **p): return character(m, JOJO, dict(dict(mouth='flat', eyes=L, larm=(.1, .05)), **UMB(pile), **p), t)
def bigsnow(x, z, s=1.0): return [ball(M(T(x, 1.7 * s, z), S(3.6 * s, 3.8 * s, 3.0 * s)), SN, .12), ball(M(T(x, 3.6 * s, z - .1), S(2.6 * s, 1.0 * s, 2.2 * s)), SN, .12)]
def clip(h, col='d42a2a'): return [box(M(h, T(0, -.4, .6), Rx(-1.2), S(1.4, 1.8, .12)), hexc('a07040'), .05, .05)] + [box(M(h, T(0, -.4 + .55, .6 + .2), Rx(-1.2), S(1.2, 1.5, .05)), WHITE, .2, 0)]
def calendar(h): return [box(M(h, T(0, -.3, .5), S(1.6, 2.0, .3)), hexc('d42a2a'), .05, .05)] + [box(M(h, T(-.5 + .5 * (i % 3), .2 - .45 * (i // 3) - .3, .67), S(.34, .34, .04)), hexc('2a1a10'), 0, 0) for i in range(9)]

def s_hook(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 30) + character(M(T(-2.6, 0, .4), Ry(.25)), folk(1), dict(DOWN, mouth='grin', eyes='happy'), t) + cap(-2.6, .4, 1.0, 1.0, yaw=.25) + character(M(T(2.6, 0, .4), Ry(-.25)), folk(3), dict(DOWN, mouth='smile', eyes='happy'), t) + cap(2.6, .4, 1.0, .8, yaw=-.25)
    items += character(M(T(0, 0, -1.6)), MUM0, dict(DOWN, mouth='smile', eyes=L), t) + cap(0, -1.6, 1.0, .9)
    return dict(items=items, cam=fc(3.6, .2, sg, 42, 38, 8.0, .1), env=day_env(), ov=[st('GOOD = SNOW', t, d * .45, size=130, y=280)] if b else [], cap_y=1600)
def s_vicar(t, d, G):
    sg = t / d
    items = street(t, 30) + [(q, m, c, e, bb) for q, m, c, e, bb in character(M(T(0, 0, .8)), VIC, dict(DOWN, mouth='smile', eyes='happy' if sg > .5 else L), t)] + bigsnow(0, .8, 1.0) + cap(0, .8, 1.0, 1.6) + [box(M(T(.0, 3.1, 2.3), Rx(1.571), S(.3, .9, .3)), hexc('ff8a1f'), .1, .05)] * 0
    items += [box(M(T(q * 2.2, 2.6, 1.0), Rz(q * -.6), S(.16, 2.2, .16)), hexc('5a3a20')) for q in (-1, 1)]
    return dict(items=items, cam=fc(2.2, .8, sg, 40, 36, 6.8), env=day_env(), ov=[tag('THE VICAR', 250, size=90)] + ([tag('GOOD FOR 80 YEARS', 380, dark=True, size=62)] if sg > .3 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d
    items = street(t, 30) + character(M(T(0, 0, .8)), DAD0, dict(mouth='flat' if sg < .5 else 'sad', eyes=L, larm=(.1, .05), rarm=(1.3, .2), rprop=calendar, hyaw=-.4 if sg > .5 else 0), t) + cap(0, .8, 1.0, .9, left=False, right=True) * 0 + [ball(M(T(-1.0, 3.6, .8), S(1.0, .55, 1.0)), SN, .12)]
    return dict(items=items, cam=fc(2.0, .8, sg, 40, 36, 6.4), env=day_env(), ov=[tag('ATE THE ADVENT CALENDAR', 250, size=62)], cap_y=1600)
def s_hale(t, d, G):
    sg = t / d
    items = street(t, 30) + character(M(T(0, 0, .8)), HALE0, dict(DOWN, mouth='flat', eyes=L, brows='angry'), t)
    for x, z, s, i in ((-3.4, -1.2, folk(2), 0), (3.4, -1.2, folk(4), 1), (-1.8, -3.6, NAN0, 2), (1.8, -3.6, folk(5), 3)): items += character(M(T(x, 0, z), Ry(-.08 * x)), s, dict(DOWN, mouth='smile', eyes='happy'), t) + cap(x, z, s.get('scale', 1.0), .9, yaw=-.08 * x)
    return dict(items=items, cam=fc(3.4, .2, sg, 41, 38, 7.6, .1), env=day_env(), ov=[tag('MR HALE', 250, size=90)] + ([st('BONE DRY', t, d * .45, size=120, y=400)] if sg > .45 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d
    items = street(t, 30) + jojo(M(T(0, 0, 1.2)), t, mouth='open' if sg < .5 else 'sad', talk=.9 if sg < .5 else 0)
    return dict(items=items, cam=cam((0, 3.8, 11), (0, 3.3, 1.2), 36), env=day_env(), ov=[tag('JOJO, 11', 250, size=84)] if sg < .45 else [tag('FLAKES: 0', 250, dark=True, size=84)], cap_y=1600)
def s_evil(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = street(t, 30)
        for x, z, s in ((-3.0, .4, folk(2)), (0, -.6, MUM0), (3.0, .4, folk(5)), (-1.6, -2.8, NAN0), (1.6, -2.8, folk(1))): items += character(M(T(x, 0, z), Ry(-.08 * x)), s, dict(DOWN, mouth='flat', eyes='tired', brows='angry'), t) + cap(x, z, s.get('scale', 1.0), .8, yaw=-.08 * x)
        return dict(items=items, cam=fc(3.4, -.4, sg, 41, 38, 7.6, .1), env=day_env(), ov=[(ui.label_tag('SECRETLY EVIL?', bg=(200, 30, 40), fg=(255, 255, 255), size=84), 540, 260)], cap_y=1600)
    o, _ = dg(M(T(0, 0, .8)), t, c=hexc('3a3a3a'), dk=hexc('1a1a1a'), mz=hexc('6a6a6a'), sit=True, grump=True, eyes='tired', s=1.6, hy=.25 * math.sin(t * 1.5))
    return dict(items=street(t, 30) + o, cam=cam((0, 4.6, 14), (0, 3.4, .8), 36), env=day_env(), ov=[tag('THE DOG', 250, size=90)], cap_y=1600)
def crowd_snow(t, hale=True, z0=-2.2):
    o = []
    for i, (x, z, s) in enumerate(((-3.6, z0, folk(2)), (3.6, z0, folk(5)), (-1.8, z0 - 2.2, NAN0 | dict(seed=99, shirt=hexc('5a8ad0'), sleeve=hexc('5a8ad0'))), (1.8, z0 - 2.2, DAD0), (-5.2, z0 - 2.6, folk(1)), (5.2, z0 - 2.6, MUM0))): o += character(M(T(x, 0, z), Ry(-.06 * x)), s, dict(DOWN, mouth='smile', eyes='happy' if i % 2 else L), t) + cap(x, z, s.get('scale', 1.0), 1.0, yaw=-.06 * x)
    return o
def s_santa(t, d, G):
    sg = t / d
    items = street(t, 24, True) + crowd_snow(t) + character(M(T(0, 0, 1.6), Ry(math.pi * (0 if sg < .5 else 1) + .0)), SANTA, dict(mouth='flat', eyes=L, larm=(1.3, .2), rarm=(.1, .05), lprop=clip, hyaw=.5 * math.sin(t * 1.5)), t)
    return dict(items=items, cam=fc(3.6, .2, sg, 42, 39, 8.0, .1), env=nt(), ov=[tag('CHRISTMAS EVE', 250, size=80)] + ([st('SNOW CHECK', t, d * .5, size=120, y=400)] if sg > .5 else []), cap_y=1600)
def s_dry(t, d, G):
    sg = t / d; n = 0 if sg < .35 else 1 if sg < .62 else 2
    if n == 0: items = street(t, 24, True) + crowd_snow(t, z0=.6); c = fc(4.4, -.6, sg, 42, 39, 8, .1)
    elif n == 1: items = street(t, 24, True) + character(M(T(0, 0, .8)), HALE0, dict(DOWN, mouth='flat', eyes=L, brows='angry'), t); c = fc(1.8, .8, sg, 40, 36, 6.4)
    else: items = street(t, 24, True) + jojo(M(T(0, 0, 1.2)), t, mouth='flat'); c = cam((0, 3.8, 11), (0, 3.3, 1.2), 36)
    return dict(items=items, cam=c, env=nt(), ov=[st(('WHITE', 'DRY', 'DRY')[n], t, d * (0, .35, .62)[n] + .05, size=140, y=290, bg=((60, 140, 230), (230, 40, 40), (230, 40, 40))[n])], cap_y=1600)
def s_naughty(t, d, G):
    sg = t / d; b = sg > .62
    items = street(t, 24, True) + character(M(T(-2.4, 0, .6), Ry(.4)), SANTA, dict(mouth='flat', eyes=L, brows='angry', larm=(1.3, .2), rarm=(1.1 + .15 * math.sin(t * 14), -.2), lprop=clip), t)
    items += jojo(M(T(.9, 0, 1.0), Ry(-.3)), t, mouth='sad') if True else []
    if b: items += character(M(T(3.4, 0, .2), Ry(-.5)), HALE0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.6, -.3)), t)
    return dict(items=items, cam=fc(3.6, .6, sg, 40, 37, 6.6, .1), env=nt(), ov=[(ui.label_tag('NAUGHTY: JOJO', bg=(255, 255, 255), fg=(220, 30, 40), size=88), 540, 260)] + ([st('HIGH FIVE', t, d * .64, size=110, y=420, bg=(40, 40, 50))] if b else []), cap_y=1600)
def s_look(t, d, G):
    sg = t / d
    items = street(t, 24, True) + character(M(T(-2.2, 0, .9), Ry(.25)), dict(NAN0, scale=.92), dict(mouth='open' if sg < .7 else 'smile', talk=.8, eyes=L, larm=(.1, .05), rarm=(2.5, .1)), t) + character(M(T(2.2, 0, .6), Ry(-.4)), SANTA, dict(DOWN, mouth='flat', eyes=L, rprop=clip, rarm=(1.2, .2), hpitch=-.3 * ease((sg - .5) / .4)), t)
    c = fc(3.0, .8, sg, 40, 37, 7.0, .1)
    return dict(items=items, cam=c, env=nt(), ov=[bub(c, (-2.2, 5.0, .9), 'SANTA?|LOOK UP.', 'say', 80)] if sg > .15 else [], cap_y=1600)
def s_reveal(t, d, G):
    sg = t / d; k = ease(min(1, sg / .55))
    items = street(t, 24, True) + jojo(M(T(.4, 0, 1.0)), t, pile=2.4, eyes='wide', hpitch=-.3) + character(M(T(-1.5, 0, .9), Ry(.2)), NAN0, dict(DOWN, mouth='smile', eyes='happy'), t)
    c = cam((0, lerp(3.4, 9.0, k), lerp(9.5, 15.5, k)), (0, lerp(3.2, 8.2, k), 1.0), 40)
    return dict(items=items, cam=c, env=nt(), ov=[st('2 METRES', t, d * .6, size=150, y=300)] if sg > .6 else [], cap_y=1600, shake=.06 if .55 < sg < .62 else 0)
def s_shops(t, d, G):
    sg = t / d; x = lerp(-1.5, 1.5, sg)
    items = street(t, 30) + jojo(M(T(x + 1.3, 0, 1.2)), t, pile=lerp(.6, 2.2, sg), walk=.7, mouth='smile') + character(M(T(x - 1.0, 0, 1.0), Ry(1.2)), NAN0, dict(DOWN, walk=.7, mouth='smile', eyes='happy', hyaw=-.8), t)
    items += [(q, M(T(0, 0, 0), m), c, e, bb) for q, m, c, e, bb in shopfront(0, -7, hexc('5f8a6a'), hexc('d42a5a'))]
    return dict(items=items, cam=cam((0, 6.5, 17), (0, 5.0, 0), 44), env=day_env(), ov=[tag('EVERY DAY', 250, size=90)] + ([tag('SO NAN STAYS WARM', 370, dark=True, size=64)] if sg > .45 else []), cap_y=1600)
def s_gold(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 24, True) + character(M(T(-1.6, 0, .9), Ry(.3)), SANTA, dict(mouth='grin', eyes='happy', larm=(1.3, .2), rarm=(1.1 + .15 * math.sin(t * 14), -.2), lprop=clip, hyaw=.3), t) + jojo(M(T(1.7, 0, 1.0), Ry(-.3)), t, mouth='grin' if b else 'shock', eyes='wide')
    return dict(items=items, cam=fc(3.0, .8, sg, 40, 37, 6.8, .1), env=nt(), ov=[(ui.label_tag('NAUGHTY: JOJO', bg=(255, 255, 255), fg=(220, 30, 40), size=88), 540, 260)] if not b else [(ui.label_tag('GOOD LIST #1: JOJO', bg=(255, 210, 60), fg=(40, 30, 10), size=80), 540, 260, 1.0, pop(t, d * .45))], cap_y=1600)
def s_shut(t, d, G):
    sg = t / d; k = ease(min(1, max(0, (sg - .1) / .25)))
    items = street(t, 24, True) + character(M(T(-1.8, 0, 1.0), Ry(.3)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .6) if sg < .4 else (.1, .05)), t)
    if sg < .35: items += jojo(M(T(.9, 0, 1.0)), t, pile=2.4 * (1 - k), mouth='shock', eyes='wide')
    else: items += character(M(T(.9, 0, 1.0)), JOJO, dict(DOWN, mouth='grin', eyes='happy'), t) + bigsnow(.9, 1.4, .62) + cap(.9, 1.0, .84, 1.1) + [ball(M(T(.9 + q * 1.8, 1.0, 2.4), S(2.4, 1.6, 2.0)), SN, .12) for q in (-1, 1)]
    return dict(items=items, cam=fc(2.8, 1.0, sg, 40, 36, 7.2, .1), env=nt(), ov=[st('BEST DAY EVER', t, d * .7, size=110, y=300, bg=(40, 150, 80))] if sg > .7 else [], cap_y=1600, shake=.1 if .33 < sg < .4 else 0)
def s_end(t, d, G):
    sg = t / d
    items = street(t, 30) + character(M(T(-1.8, 0, .8), Ry(.3)), HALE0, dict(mouth='flat', eyes=L, brows='angry', larm=(.1, .05), rarm=(2.85, .15), rprop=lambda h: brol(h, 0, col='2a2a34')), t) + character(M(T(1.8, 0, 1.0), Ry(-.3)), JOJO, dict(DOWN, mouth='grin', eyes='happy'), t) + cap(1.8, 1.0, .84, 1.2, yaw=-.3)
    return dict(items=items, cam=fc(3.0, .8, sg, 41, 38, 8.6, .1), env=day_env(), ov=[tag("MR HALE'S NEW UMBRELLA", 250, size=64)] if sg < .4 else [tag('SNOWMAN OR BONE DRY?', 260, dark=True, size=64)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, snow only falls on people who've been good.", fn=s_hook, music=1.0, pad=.45, sfx=P((.02, 'whoosh', .4), (.45, 'boom', .8))),
    dict(say="[n] The vicar's been good for eighty years. [flat] He's basically a snowman.", fn=s_vicar, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.6, 'ding', .5))),
    dict(say="[n] Dad ate the advent calendar. [flat] He only gets it on one shoulder.", fn=s_dad, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.5, 'pop', .6))),
    dict(say="[n] Mr Hale gave a detention on Christmas Day. [flat] He's never even seen snow.", fn=s_hale, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.45, 'buzz', .6))),
    dict(say="[up] Me? I'm Jojo. I'm eleven. [sad] Not one flake. Ever.", fn=s_me, music=.9, pad=.45, sfx=P((.02, 'pop', .4), (.5, 'sad_trombone', .4))),
    dict(say="[n] Everyone says I must be secretly evil. [flat] Even the dog keeps an eye on me.", fn=s_evil, music=.9, pad=.4, sfx=P((.02, 'huss', .3), (.5, 'whoosh', .4))),
    dict(say="[drama] But on Christmas Eve, Santa comes to check the list. [n] He just looks at who's covered in snow.", fn=s_santa, music=.6, pad=.35, sfx=P((.02, 'riser', .4), (.5, 'ding', .5))),
    dict(say="[n] Everyone's white. Mr Hale's dry. [flat] And me.", fn=s_dry, music=.5, pad=.5, sfx=P((.02, 'pop', .4), (.35, 'pop', .4), (.62, 'thud', .6))),
    dict(say="[drama] Santa puts me on the naughty list. In red pen. [flat] Mr Hale high-fives me.", fn=s_naughty, music=.6, pad=.45, sfx=P((.1, 'scratch', .5), (.64, 'snap', .8))),
    dict(say="[n] Then Nan goes, [whisper] Santa? Look up.", fn=s_look, music=.3, pad=.6, sfx=P((.5, 'riser', .5),)),
    dict(say="[drama] Two metres of snow. [n] On my umbrella.", fn=s_reveal, music=1.0, pad=.6, sfx=P((.05, 'whoosh', .6), (.6, 'boom', 1.0))),
    dict(say="[n] I walk Nan to the shops every day. [flat] So she doesn't get cold.", fn=s_shops, music=.7, pad=.45, sfx=P((.02, 'door', .4),)),
    dict(say="[n] Santa crosses me off. [up] Top of the good list. In gold pen.", fn=s_gold, music=1.0, pad=.4, sfx=P((.1, 'scratch', .5), (.45, 'ding', .8), (.5, 'cheer', .4))),
    dict(say="[n] Then Nan shuts the umbrella. [flat] All two metres. On me. [up] Best day ever.", fn=s_shut, music=1.1, pad=.4, sfx=P((.1, 'whoosh', .5), (.35, 'thud', 1.0), (.7, 'cheer', .5))),
    dict(say="[flat] Mr Hale's bought an umbrella. [q] Would you be a snowman, or bone dry?", fn=s_end, music=1.0, pad=1.1, sfx=P((.02, 'pop', .5), (.4, 'ding', .4))),
]
