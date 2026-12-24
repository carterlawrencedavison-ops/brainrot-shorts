"""Short 150 — 'In this town, if you tell a lie, your trousers catch fire.' Job interviews have a fireman in the room, just in case; Dad says he loves Mum's Christmas jumper every year (every year, the trousers); Nan says she's sixty, her trousers have been on fire since 1998. Reggie (10) wears shorts all year, even in the snow, so nobody believes a word he says. Christmas Eve Santa lands in the town square and asks 'have you all been good this year?' Four hundred people shout yes: four hundred pairs of trousers on fire, the snow melts, the mayor says it wasn't him and his jacket goes too. Santa puts the list away: no presents for a town of liars. Then he asks Reggie, in his shorts. 'No. I put Dad's phone in the trifle. On purpose.' Nothing catches fire: first honest answer Santa's had in four hundred years, so the whole town gets its presents. Reggie's present: fireproof trousers. Dad's phone still smells of trifle, and Nan's still sixty. 'What lie would set your trousers on fire?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v19 import pop
from v64 import tag, st, day_env
from v85 import nightenv
from v109 import MAYOR
from v111 import FIRE
from v125 import flame
from v126 import sleigh, poof
from v132 import square, street
from v145 import fc, nt
from lib4 import SANTA

OUTFILE = 'Short 150 - Liar Liar Trousers On Fire.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1500; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'sixty.': '60.', 'nineteen ninety eight.': '1998.', 'Four hundred': '400', 'four hundred': '400'}
HIGHLIGHT = ['lie', 'trousers', 'fire', 'fireman', 'jumper', 'nan', 'sixty', 'reggie', 'shorts', 'snow', 'santa', 'good', 'yes', 'melts', 'mayor', 'jacket',
             'liars', 'no', 'phone', 'trifle', 'honest', 'fireproof']

MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
REG = dict(skin=SKIN2, shirt=hexc('2f8fd0'), sleeve=hexc('2f8fd0'), stripe=WHITE, pants=SKIN2, hair=(hexc('2a1a12'), 'curly'), scale=.8, seed=1501)
GUY = dict(skin=SKIN, shirt=hexc('3a3f4c'), sleeve=hexc('3a3f4c'), tie=hexc('2f6fd0'), pants=hexc('2b3040'), hair=(hexc('c09040'), 'flat'), seed=1502)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); RED = hexc('d42a2a')
SHIRTS = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b']
def folk(i):
    r = random.Random(1550 + i); h = r.choice([('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('888888', 'bun')])
    return dict(skin=r.choice([SKIN, SKIN2, SKIN3, YELLOW]), shirt=hexc(r.choice(SHIRTS)), pants=hexc(r.choice(['2f3a4a', '3a3a3a', '5a4a3a', '1e3a6e'])), hair=(hexc(h[0]), h[1]), seed=1550 + i, scale=r.uniform(.9, 1.02), hat=('santa', RED) if i % 4 == 0 else None)

def fire(root, sty, t, s=.6):
    m = M(root, S(sty.get('scale', 1.0)))
    return flame(M(m, T(-.5, .35, .45)), t, s) + flame(M(m, T(.5, .35, .45)), t + .3, s)
def lit(root, sty, pose, t, on=True, s=.6): return character(root, sty, pose, t) + (fire(root, sty, t, s) if on else [])
def shorts(root, sty, col=hexc('e8b830')):
    m = M(root, S(sty.get('scale', 1.0))); return [box(M(m, T(0, 1.55, 0), S(2.1, 1.0, 1.1)), col, 0, .08)]
def lroom(t): return lounge(t)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def hot(e, k=1.0): return dict(e, lights=list(e.get('lights', [])) + [((0, 2, 6), (1.4 * k, .6 * k, .15 * k), 14)]) if isinstance(e, dict) else e
def desk(x, z): return [box(M(T(x, 1.6, z), S(4.4, .25, 2.2)), hexc('6a4a2a'), 0, .05)] + [box(M(T(x + q * 1.9, .75, z), S(.25, 1.5, .25)), hexc('5a3a22')) for q in (-1, 1)]
def ext(h): return [cyl(M(h, T(0, -.4, .4), S(.55, 1.4, .55)), RED, .1), box(M(h, T(0, .4, .5), S(.3, .3, .5)), BLACK)]
def jumper_xmas(): return dict(MUM0, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), stripe=hexc('d42a2a'))
def crowd_rows(t, on, mood='grin', arms=True, n=(5, 4)):
    o = []
    for r in range(len(n)):
        for c in range(n[r]):
            x = (c - (n[r] - 1) / 2) * 2.6 + (r % 2) * .6; z = 3.0 - r * 3.0; s = folk(r * 10 + c)
            p = dict(mouth=mood, eyes='happy' if mood == 'grin' else 'wide', larm=(1.4, 1.1) if arms else (.1, .05), rarm=(1.4, 1.1) if arms else (.1, .05), jump=.25 * abs(math.sin(t * 6 + c + r)) if arms else 0)
            o += lit(M(T(x, 0, z), Ry(-.04 * x)), s, p, t, on, .7)
    return o

def s_hook(t, d, G):
    sg = t / d; b = sg > .5; items = lroom(t)
    items += lit(M(T(0, 0, 2.6)), DAD0, dict(DOWN, mouth='grin' if not b else 'shock', eyes='happy' if not b else 'wide'), t, b, .75)
    return dict(items=items, cam=fc(1.6, 2.6, sg, 40, 36, 4.6, .1), env=hot(lenv(), 1.0 if b else 0) if b else lenv(), ov=[st('TELL A LIE', t, .1, size=96, y=300, rot=-3)] + ([st('TROUSERS ON FIRE', t, d * .5, size=86, y=450, bg=(255, 120, 20))] if b else []), cap_y=1600)
def s_job(t, d, G):
    sg = t / d; b = sg > .6; items = lroom(t) + desk(0, -.2)
    items += lit(M(T(-1.2, 0, 2.6), Ry(.3)), GUY, dict(DOWN, mouth='smile', eyes='happy'), t, True, .6)
    items += character(M(T(2.0, 0, 2.2), Ry(-.4)), FIRE, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.4, .4), rprop=ext), t)
    return dict(items=items, cam=fc(2.6, 2.4, sg, 40, 36, 5.0, .1), env=hot(lenv(), .7), ov=[tag('JOB INTERVIEW', 300, size=96)] + ([st('JUST IN CASE', t, d * .6, size=86, y=460, bg=(40, 120, 220))] if b else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .3; items = lroom(t)
    items += lit(M(T(-1.4, 0, 2.6), Ry(.4)), DAD0, dict(DOWN, mouth='grin', eyes='happy', larm=(1.0, .5)), t, b, .7)
    items += character(M(T(1.6, 0, 2.6), Ry(-.4)), jumper_xmas(), dict(DOWN, mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(2.4, 2.6, sg, 40, 36, 4.8, .1), env=hot(lenv(), .8 if b else 0), ov=[tag('"I LOVE YOUR JUMPER"', 300, size=74)] + ([st('EVERY YEAR', t, d * .62, size=90, y=460)] if sg > .62 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = lroom(t) + lit(M(T(0, 0, 2.6)), NAN0, dict(DOWN, mouth='smile', eyes='happy'), t, True, .55 + .15 * math.sin(t * 2))
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 36, 4.4, .1), env=hot(lenv(), .7), ov=[tag('NAN, "60"', 300, size=100)] + ([st('ON FIRE SINCE 1998', t, d * .45, size=76, y=460)] if sg > .45 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t, False, 14) + character(M(T(0, 0, 2.4)), REG, dict(DOWN, mouth='flat', eyes=L), t) + shorts(M(T(0, 0, 2.4)), REG)
    return dict(items=items, cam=fc(1.3, 2.4, sg, 40, 35, 4.0, .1), env=day_env(), ov=[tag('REGGIE, 10', 300, size=100)] + ([st('SHORTS. ALL YEAR.', t, d * .45, size=80, y=460, bg=(40, 120, 220))] if sg > .45 else []), cap_y=1600)
def s_trust(t, d, G):
    sg = t / d; items = street(t, False, 14) + character(M(T(0, 0, 2.6)), REG, dict(DOWN, mouth='sad', eyes=L), t) + shorts(M(T(0, 0, 2.6)), REG)
    for i, x in enumerate((-3.6, 3.4)): items += character(M(T(x, 0, 1.4), Ry(-.35 * x / 3.5)), folk(i + 3), dict(DOWN, mouth='flat', eyes='tired', lean=.08), t)
    return dict(items=items, cam=fc(3.8, 2.0, sg, 40, 36, 4.6, .1), env=day_env(), ov=[st('NOBODY BELIEVES ME', t, .1, size=80, y=300, bg=(90, 90, 100))], cap_y=1600)
def santa_sq(t, mood='grin', p=None, x=0, z=1.0):
    pp = dict(mouth=mood, eyes='happy' if mood in ('grin', 'smile') else 'wide', larm=(.1, .05), rarm=(.1, .05)); pp.update(p or {})
    return character(M(T(x, 0, z)), SANTA, pp, t)
def s_land(t, d, G):
    sg = t / d; k = min(1, sg / .5); items = square(t, True, False) + sleigh(M(T(lerp(-16, 3, eout(k)), lerp(8, 0, eout(k)), -3.5)), t, n=1)
    if sg > .5: items += santa_sq(t, 'smile', dict(rarm=(2.0, .5)), -1.5, 1.6)
    return dict(items=items, cam=cam((0, 6.5, 22), (0, 4.2, -2), 44), env=nt(), ov=[st('CHRISTMAS EVE', t, .1, size=96, y=300, bg=(20, 20, 30))] + ([tag('ONE QUESTION', 460, size=90, dark=True)] if sg > .5 else []), cap_y=1600)
def s_ask(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = square(t, True, False) + santa_sq(t, 'open', dict(talk=1, rarm=(1.6, .5)), 0, 1.6)
        return dict(items=items, cam=fc(1.4, 1.6, sg, 40, 36, 5.0, .1), env=nt(), ov=[(ui.stamp('"HAVE YOU ALL BEEN GOOD?"', bg=(255, 255, 255), fg=(20, 20, 20), size=60, rot=0), 540, 320)], cap_y=1600)
    items = square(t, True, False) + crowd_rows(t, False)
    return dict(items=items, cam=cam((0, 8.5, 25), (0, 3.0, 0), 42), env=nt(), ov=[st('YES!', t, d * .5, size=150, y=320, bg=(40, 150, 80))], cap_y=1600, shake=.03)
def s_burn(t, d, G):
    sg = t / d; items = square(t, True, False) + crowd_rows(t, True, 'shock', False)
    return dict(items=items, cam=cam((0, 7.5, lerp(22, 19, ease(sg))), (0, 3.0, 0), 42), env=hot(nt(), 1.6), ov=[st('400 TROUSERS', t, .1, size=96, y=300, bg=(255, 120, 20))] + ([st('ON FIRE', t, d * .4, size=120, y=460)] if sg > .4 else []), cap_y=1600, shake=.04)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .55; items = square(t, True, False)
    items += lit(M(T(0, 0, 2.0)), MAYOR, dict(mouth='open', talk=1, eyes='wide', larm=(.6, .8), rarm=(.6, .8)), t, True, .7)
    if b: items += flame(M(T(-.9, 3.2, 2.5)), t, .6) + flame(M(T(.9, 3.4, 2.5)), t + .4, .6)
    return dict(items=items, cam=fc(1.8, 2.0, sg, 40, 36, 5.2, .1), env=hot(nt(), 1.3), ov=[tag('THE MAYOR', 300, size=96, dark=True)] + ([quote_ov("IT WASN'T ME", t, d * .15)] if sg > .15 else []) + ([st('NOW HIS JACKET', t, d * .55, size=86, y=600)] if b else []), cap_y=1600)
def quote_ov(txt, t, t0, y=460): return (ui.stamp('"' + txt + '"', bg=(255, 255, 255), fg=(20, 20, 20), size=64, rot=0), 540, y, 1.0, pop(t, t0))
def s_list(t, d, G):
    sg = t / d; scroll = lambda h: [box(M(h, T(0, -.3, .5), Rx(-.3), S(1.0, 1.6, .05)), hexc('fcf8ec'), .2, .02)]
    items = square(t, True, False) + santa_sq(t, 'sad', dict(eyes='tired', rarm=(1.2 - .8 * ease(sg), .3), rprop=scroll), 0, 1.6)
    return dict(items=items, cam=fc(1.4, 1.6, sg, 38, 35, 5.0, .1), env=nt(), ov=[st('NO PRESENTS', t, .1, size=100, y=300, bg=(20, 20, 30))] + ([tag('A TOWN OF LIARS', 460, size=80, dark=True)] if sg > .4 else []), cap_y=1600, vig=.35)
def s_look(t, d, G):
    sg = t / d; items = square(t, True, False) + santa_sq(t, 'smile', dict(hyaw=.3, rarm=(1.0, .4)), 1.6, 1.0)
    items += character(M(T(-1.6, 0, 2.4), Ry(.6)), REG, dict(DOWN, mouth='flat', eyes='wide'), t) + shorts(M(T(-1.6, 0, 2.4), Ry(.6)), REG)
    return dict(items=items, cam=fc(2.4, 1.8, sg, 40, 36, 5.0, .1), env=nt(), ov=[tag('IN MY SHORTS', 300, size=96, dark=True)] + ([quote_ov('HAVE YOU BEEN GOOD, REGGIE?', t, d * .5)] if sg > .5 else []), cap_y=1600)
def s_no(t, d, G):
    sg = t / d; b = sg > .55; items = square(t, True, False) + santa_sq(t, 'shock' if b else 'flat', dict(hyaw=.3), 1.6, 1.0)
    items += character(M(T(-1.6, 0, 2.4), Ry(.6)), REG, dict(mouth='open', talk=1, eyes=L, larm=(.1, .05), rarm=(.1, .05)), t) + shorts(M(T(-1.6, 0, 2.4), Ry(.6)), REG)
    return dict(items=items, cam=fc(2.4, 1.8, sg, 38, 34, 5.0, .1), env=nt(), ov=[st('NO.', t, .05, size=150, y=300, bg=(20, 20, 30))] + ([tag("DAD'S PHONE. IN THE TRIFLE.", 470, size=60, dark=True)] if b else []), cap_y=1600)
def s_honest(t, d, G):
    sg = t / d; items = square(t, True, False) + santa_sq(t, 'grin', dict(larm=(2.4, .5), rarm=(2.4, .5), jump=.3 * abs(math.sin(t * 6))), 1.6, 1.0)
    items += character(M(T(-1.6, 0, 2.4), Ry(.6)), REG, dict(DOWN, mouth='grin', eyes='happy'), t) + shorts(M(T(-1.6, 0, 2.4), Ry(.6)), REG)
    return dict(items=items, cam=fc(2.4, 1.8, sg, 40, 36, 5.0, .1), env=nt(), ov=[st('NO FIRE', t, .05, size=120, y=300, bg=(40, 150, 80))] + ([tag('FIRST HONEST ANSWER', 460, size=70, dark=True)] if sg > .4 else []), cap_y=1600)
def s_gift(t, d, G):
    sg = t / d; b = sg > .5; items = lroom(t) + [i for j, c in enumerate(('2e8b3a', '2f6fd0', 'd42a2a')) for i in gift(M(T(-3 + 3 * j, .7, 0)), hexc(c), s=1.4)]
    pz = M(T(0, 0, 2.6)); sty = dict(REG, pants=hexc('8a8f98')) if b else REG
    items += character(pz, sty, dict(mouth='grin', eyes='happy', larm=(2.2, .5) if b else (.1, .05), rarm=(2.2, .5) if b else (.1, .05)), t) + ([] if b else shorts(pz, REG)) + poof(0, 1.5, 2.6, (t - d * .45) / .5)
    return dict(items=items, cam=fc(1.6, 2.6, sg, 40, 36, 4.4, .1), env=lenv(), ov=[st('MY PRESENT', t, .05, size=100, y=300, bg=(200, 150, 30))] + ([st('FIREPROOF TROUSERS', t, d * .5, size=76, y=460, bg=(40, 120, 220))] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = lroom(t) + lit(M(T(-1.6, 0, 2.6), Ry(.4)), NAN0, dict(DOWN, mouth='smile', eyes='happy'), t, True, .55)
    phone = lambda h: [box(M(h, T(0, -.2, .5), S(.5, .9, .1)), hexc('1a1a1e'), .1, .05), box(M(h, T(0, .2, .55), S(.7, .3, .3)), hexc('f0d0e0'), .1, .1)]
    items += character(M(T(1.8, 0, 2.6), Ry(-.4)), DAD0, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.5, .4), rprop=phone), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 4.8, .1), env=hot(lenv(), .6), ov=[tag('NAN: STILL "60"', 300, size=90)] + ([tag('WHAT LIE WOULD SET YOURS ON FIRE?', 440, size=44, dark=True)] if sg > .45 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you tell a lie, [flat] your trousers catch fire.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .6))),
    dict(say="[n] Job interviews have a fireman in the room. [flat] Just in case.", fn=s_job, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.6, 'ding', .5))),
    dict(say="[n] Every year, Dad says he loves Mum's Christmas jumper. [flat] Every year, the trousers.", fn=s_dad, music=1.0, pad=.35, sfx=P((.3, 'whoosh', .6), (.62, 'thud', .5))),
    dict(say="[n] Nan says she's sixty. [flat] Her trousers have been on fire since nineteen ninety eight.", fn=s_nan, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.45, 'sad_trombone', .4))),
    dict(say="[up] Me? I'm Reggie. I'm ten. [flat] I wear shorts. All year. Even in the snow.", fn=s_me, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.45, 'thud', .4))),
    dict(say="[n] So nobody in town believes a word I say.", fn=s_trust, music=.8, pad=.35, sfx=P((.1, 'sad_trombone', .3),)),
    dict(say="[drama] But on Christmas Eve, Santa lands in the town square, [n] and asks one question.", fn=s_land, music=1.0, pad=.3, sfx=P((.02, 'riser', .4), (.45, 'boom', .5))),
    dict(say="[n] Have you all been good this year? [up] Four hundred people shout yes.", fn=s_ask, music=1.1, pad=.3, sfx=P((.5, 'cheer', .6),)),
    dict(say="[flat] Four hundred pairs of trousers. On fire.", fn=s_burn, music=1.1, pad=.4, sfx=P((.02, 'whoosh', .6), (.4, 'boom', .6))),
    dict(say="[n] The snow melts. The mayor says it wasn't him. [flat] Now his jacket's on fire too.", fn=s_mayor, music=1.0, pad=.35, sfx=P((.15, 'pop', .4), (.55, 'whoosh', .6))),
    dict(say="[sad] Santa puts his list away. [n] No presents. For a town of liars.", fn=s_list, music=.5, pad=.4, sfx=P((.02, 'power_down', .5),)),
    dict(say="[n] Then he looks at me. In my shorts. [q] Have you been good, Reggie?", fn=s_look, music=.4, pad=.4, sfx=P((.5, 'riser', .3),)),
    dict(say="[flat] No. [n] I put Dad's phone in the trifle. On purpose.", fn=s_no, music=.4, pad=.4, sfx=P((.05, 'thud', .6), (.55, 'scratch', .4))),
    dict(say="[up] Nothing catches fire. [n] First honest answer Santa's had in four hundred years. [up] So the whole town gets its presents.", fn=s_honest, music=1.1, pad=.3, sfx=P((.05, 'ding', .6), (.6, 'cheer', .5))),
    dict(say="[n] And my present? [flat] Fireproof trousers.", fn=s_gift, music=1.0, pad=.35, sfx=P((.45, 'pop', .8), (.5, 'ding', .5))),
    dict(say="[n] Dad's phone still smells of trifle. [flat] And Nan's still sixty. [q] What lie would set your trousers on fire?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.45, 'pop', .4))),
]
