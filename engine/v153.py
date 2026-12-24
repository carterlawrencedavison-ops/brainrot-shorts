"""Short 153 — 'In this town, whatever you get for Christmas, you wear it on your head. For a whole year.' Dad got a toaster (breakfast is wherever he is); Nan got a goldfish bowl (the fish has been to Spain, twice); Mr Hale got a lamp (the only teacher who can see the back row). Ivy (10): Grandad got her a drum kit, every nod is a crash, Mum asks if she wants pudding: crash, pudding everywhere. This year she writes to Santa for one thing: a hat. Grandad says genius; by tea time the whole town has asked for a hat. Christmas Eve the North Pole runs out of hats, so Santa reads the letters again, very quickly. Christmas morning: Dad a mat, the mayor a rat, Grandad a bat (hasn't slept since). Ivy: something small in a box, moving: a cat, Biscuit. Keeps her ears warm, and when she nods, she purrs. Mum asks about pudding: purr. 'What would you NOT want on your head for a year?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v104 import cat
from v109 import MAYOR
from v132 import square, note
from v145 import fc, nt, street
from v126 import poof
from lib4 import SANTA

OUTFILE = 'Short 153 - Christmas Presents On Your Head.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1530; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'Four hundred': '400', 'four hundred': '400'}
HIGHLIGHT = ['head', 'year.', 'year', 'toaster', 'goldfish', 'spain.', 'lamp', 'ivy', 'drum', 'crash.', 'pudding', 'hat.', 'hat', 'genius', 'mat.', 'rat.', 'bat.',
             'cat.', 'biscuit', 'purrs.', 'purr.', 'santa', 'nod', 'nod.']

MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); RED = hexc('d42a2a')
SILVER = hexc('c4cad4')

def toaster(t, pop_k=0.0):
    def f(hd):
        o = [box(M(hd, T(0, 1.85, 0), S(1.6, 1.0, 1.0)), SILVER, .3, .2), box(M(hd, T(.85, 1.7, 0), S(.12, .3, .2)), BLACK)]
        o += [box(M(hd, T(x, 2.15 + .7 * pop_k, 0), S(.5, .7, .14)), hexc('d8a050'), 0, .08) for x in (-.35, .35)]
        return o
    return f
def bowl(t):
    def f(hd):
        fx = .35 * math.sin(t * 2.2)
        return [cyl(M(hd, T(0, 1.4, 0), S(1.2, .12, 1.2)), hexc('9ad0f0'), .2), ball(M(hd, T(0, 2.35, 0), S(1.7, 1.45, 1.7)), hexc('8fcff5'), .35),
                ball(M(hd, T(fx, 2.2, .72), S(.38, .28, .2)), hexc('ff8c1a'), .3), box(M(hd, T(fx - .35, 2.2, .7), Rz(.785), S(.22, .22, .08)), hexc('ff8c1a'), .3)]
    return f
def lamp(on=True):
    def f(hd):
        return [cyl(M(hd, T(0, 1.45, 0), S(.8, .14, .8)), hexc('3a3a3a')), cyl(M(hd, T(0, 2.1, 0), S(.12, 1.2, .12)), hexc('3a3a3a')),
                cyl(M(hd, T(0, 2.9, 0), S(1.2, .7, 1.2)), hexc('f6e6b0'), .9 if on else .1), ball(M(hd, T(0, 2.6, 0), S(.3)), (1, .95, .7), 1.0 if on else .1)]
    return f
def drums(t, hit=0.0):
    def f(hd):
        o = [cyl(M(hd, T(0, 1.8, 0), S(1.5, .9, 1.5)), RED, .15), cyl(M(hd, T(0, 2.27, 0), S(1.4, .05, 1.4)), WHITE, .1),
             cyl(M(hd, T(1.1, 2.4, 0), S(.06, 1.4, .06)), SILVER, .3), cyl(M(hd, T(1.1, 3.1, 0), Rz(.15 + .25 * hit), S(1.1, .05, 1.1)), hexc('e8c040'), .4 + .5 * hit)]
        return o
    return f
def doormat():
    return lambda hd: [box(M(hd, T(0, 1.5, 0), Rx(.08), S(2.8, .3, 1.9)), hexc('3a2a1a'), 0, .03), box(M(hd, T(0, 1.58, 0), Rx(.08), S(2.4, .3, 1.5)), hexc('b08a50'), 0, .03)]
def rat(t):
    def f(hd0):
        hd = M(hd0, T(0, 1.3, 0), S(1.7), T(0, -1.3, 0))
        g = hexc('8a8a90'); pk = hexc('f0a0b0')
        o = [ball(M(hd, T(0, 1.7, 0), S(.8, .5, .5)), g, .05), ball(M(hd, T(0, 1.8, .45), S(.35)), g, .05)]
        o += [ball(M(hd, T(q * .2, 2.05, .45), S(.16)), pk) for q in (-1, 1)] + [ball(M(hd, T(q * .12, 1.88, .76), S(.06)), BLACK) for q in (-1, 1)]
        return o + [cyl(M(hd, T(0, 1.65, -.7), Rx(1.2 + .3 * math.sin(t * 5)), S(.05, .9, .05)), pk)]
    return f
def bat(t):
    def f(hd):
        w = .6 * math.sin(t * 14); k = hexc('2a2a30')
        o = [ball(M(hd, T(0, 2.0, 0), S(.45, .55, .4)), k)] + [ball(M(hd, T(q * .18, 2.15, .36), S(.08)), hexc('ffd23a'), .9) for q in (-1, 1)]
        return o + [box(M(hd, T(q * .4, 2.05, 0), Rz(q * w), T(q * .55, 0, 0), S(1.1, .5, .06)), k) for q in (-1, 1)]
    return f
def headcat(t, mood='happy'):
    return lambda hd: cat(M(hd, T(0, 1.3, -.1), S(.36)), t, mood, tail=1.0)
def withx(sty, fx): return dict(sty, head_extra=fx)

IVY = dict(skin=SKIN, shirt=hexc('7a3fb8'), sleeve=hexc('7a3fb8'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('c0702a'), 'long'), scale=.8, seed=1531)
def DAD1(t, k=0.0): return withx(dict(DAD, glasses=None, sleeve=DAD['shirt']), toaster(t, k))
def NAN1(t): return withx(NAN0, bowl(t))
def HALE1(on=True): return withx(HALE, lamp(on))
def IVYD(t, hit=0.0): return withx(IVY, drums(t, hit))
SHIRTS = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b']
def folk(i):
    r = random.Random(1560 + i); h = r.choice([('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('888888', 'bun')])
    return dict(skin=r.choice([SKIN, SKIN2, SKIN3, YELLOW]), shirt=hexc(r.choice(SHIRTS)), pants=hexc(r.choice(['2f3a4a', '3a3a3a', '5a4a3a', '1e3a6e'])), hair=(hexc(h[0]), h[1]), seed=1560 + i, scale=r.uniform(.9, 1.02))
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def bowlx(h): return [cyl(M(h, T(0, -.3, .5), S(.7, .4, .7)), WHITE, .1), cyl(M(h, T(0, -.1, .5), S(.6, .06, .6)), hexc('8a4a2a'))]
def letter(h): return note(h)
def headnod(t, on=True): return .25 * max(0, math.sin(t * 7)) if on else 0
def nod_hit(t): return max(0, math.sin(t * 7)) ** 4

def s_hook(t, d, G):
    sg = t / d; items = street(t, False, 10)
    for x, s in ((-3.0, DAD1(t)), (0, IVYD(t)), (3.0, NAN1(t))): items += character(M(T(x, 0, 2.4), Ry(-.08 * x)), s, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(3.0, 2.4, sg, 40, 36, 5.6, .1), env=day_env(), ov=[st('WEAR IT ON YOUR HEAD', t, .1, size=80, y=290, rot=-3)] + ([st('FOR 1 YEAR', t, d * .5, size=100, y=430, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; k = min(1, max(0, (sg - .55) / .12)); k = k * (1 - max(0, (sg - .8) / .2))
    items = street(t, False, 10) + character(M(T(0, 0, 2.6)), DAD1(t, k), dict(mouth='grin' if k > .2 else 'smile', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.5, 2.6, sg, 40, 36, 6.0, .1), env=day_env(), ov=[tag('DAD: A TOASTER', 300, size=92)] + ([st('BREAKFAST ANYWHERE', t, d * .55, size=76, y=450, bg=(200, 150, 30))] if sg > .55 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), NAN1(t), dict(DOWN, mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(1.5, 2.6, sg, 40, 36, 6.0, .1), env=lenv(), ov=[tag('NAN: A GOLDFISH BOWL', 300, size=80)] + ([st('BEEN TO SPAIN. TWICE.', t, d * .5, size=72, y=450, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; items = street(t, True, 8) + character(M(T(0, 0, 2.6)), HALE1(), dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.5, 2.6, sg, 40, 36, 6.6, .1), env=nt(), ov=[tag('MR HALE: A LAMP', 300, size=90, dark=True)] + ([st('SEES THE BACK ROW', t, d * .5, size=76, y=450)] if sg > .5 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; hit = nod_hit(t) if sg > .55 else 0
    items = lounge(t) + character(M(T(0, 0, 2.4)), IVYD(t, hit), dict(DOWN, mouth='flat', eyes=L, hpitch=.25 * hit), t)
    return dict(items=items, cam=fc(1.3, 2.4, sg, 40, 35, 5.0, .1), env=lenv(), ov=[tag('IVY, 10', 300, size=100)] + ([st('DRUM KIT', t, d * .3, size=96, y=450, bg=(200, 40, 40))] if sg > .3 else []) + ([st('CRASH', t, d * .7, size=110, y=600, bg=(230, 190, 40), rot=6)] if sg > .7 else []), cap_y=1600, shake=.04 * hit)
def s_pud(t, d, G):
    sg = t / d; b = sg > .45; hit = nod_hit(t * 1.4) if b else 0
    items = lounge(t) + character(M(T(1.5, 0, 2.6), Ry(-.4)), IVYD(t, hit), dict(DOWN, mouth='shock' if b else 'flat', eyes='wide' if b else L, hpitch=.25 * hit), t)
    items += character(M(T(-1.7, 0, 2.6), Ry(.4)), MUM0, dict(mouth='shock' if sg > .7 else 'smile', eyes='wide' if sg > .7 else 'happy', larm=(.1, .05), rarm=(1.3, .4), rprop=bowlx if sg < .7 else None), t)
    if sg > .7: items += [ball(M(T(lerp(-1.2, 2.0, i / 7), 1.0 + 3.5 * ((sg - .7) * 3.3) * math.sin(i * 1.7) ** 2, 3.4), S(.35)), hexc('8a4a2a')) for i in range(8)]
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.6, .1), env=lenv(), ov=[tag('"PUDDING, IVY?"', 300, size=90)] + ([st('PUDDING EVERYWHERE', t, d * .7, size=74, y=450, bg=(140, 80, 40))] if sg > .7 else []), cap_y=1600, shake=.04 * hit)
def s_plan(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), IVYD(t), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.5, .35), rprop=letter), t)
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 35, 5.0, .1), env=lenv(), ov=[st('THE PLAN', t, .05, size=100, y=300, bg=(40, 150, 80))] + ([(ui.stamp('"DEAR SANTA. A HAT. JUST A HAT."', bg=(255, 252, 235), fg=(20, 20, 20), size=54, rot=0), 540, 450, 1.0, pop(t, d * .45))] if sg > .45 else []), cap_y=1600)
def s_town(t, d, G):
    sg = t / d; b = sg > .4; items = street(t, False, 10)
    if not b:
        items += character(M(T(-1.5, 0, 2.6), Ry(.4)), IVYD(t), dict(DOWN, mouth='smile', eyes='happy'), t)
        items += character(M(T(1.7, 0, 2.6), Ry(-.4)), GRAN, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.0, .5)), t)
        return dict(items=items, cam=fc(2.5, 2.6, sg / .4, 40, 37, 5.6, .1), env=day_env(), ov=[tag('GRANDAD: "GENIUS"', 300, size=86)], cap_y=1600)
    for r, n in enumerate((5, 4)):
        for c in range(n):
            x = (c - (n - 1) / 2) * 2.6 + (r % 2) * .6; z = 3.0 - r * 3.0
            items += character(M(T(x, 0, z), Ry(-.04 * x)), folk(r * 10 + c), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, 1.1), rprop=letter, jump=.2 * abs(math.sin(t * 6 + c + r))), t)
    return dict(items=items, cam=cam((0, 8.0, 24), (0, 3.2, 0), 42), env=day_env(), ov=[st('THE WHOLE TOWN', t, d * .4, size=90, y=300, bg=(40, 120, 220))] + ([tag('"A HAT PLEASE"', 450, size=90)] if sg > .6 else []), cap_y=1600)
def s_out(t, d, G):
    sg = t / d; b = sg > .5; items = square(t, True, False)
    items += character(M(T(0, 0, 1.8)), SANTA, dict(mouth='shock' if not b else 'open', eyes='wide', talk=1 if b else 0, larm=(.1, .05) if b else (1.6, .8), rarm=(1.5, .35) if b else (1.6, .8), rprop=letter if b else None), t)
    items += [i for j in range(10) for i in letter(M(T(math.sin(j * 2.3) * 3.2, .1, 2.8 + math.cos(j * 1.7)), Rx(1.4), Rz(j)))]
    return dict(items=items, cam=fc(1.8, 1.8, sg, 40, 36, 6.0, .1), env=nt(), ov=[st('NO HATS LEFT', t, .05, size=100, y=300, bg=(20, 20, 30))] + ([tag('READ THEM AGAIN. FAST.', 450, size=72, dark=True)] if b else []), cap_y=1600, shake=.02 if b else 0)
def s_mat(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), withx(dict(DAD, glasses=None, sleeve=DAD['shirt']), doormat()), dict(DOWN, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fc(1.6, 2.6, sg, 40, 36, 5.6, .1), env=lenv(), ov=[st('CHRISTMAS MORNING', t, .05, size=84, y=300, bg=(40, 150, 80))] + ([st('DAD: A MAT', t, d * .5, size=100, y=450, bg=(140, 100, 60))] if sg > .45 else []), cap_y=1600)
def s_rat(t, d, G):
    sg = t / d; b = sg > .42; items = street(t, False, 10)
    if not b:
        items += character(M(T(0, 0, 2.6)), withx(MAYOR, rat(t)), dict(DOWN, mouth='shock', eyes='wide'), t)
        return dict(items=items, cam=fc(1.5, 2.6, sg / .42, 40, 37, 5.6, .1), env=day_env(), ov=[st('THE MAYOR: A RAT', t, .05, size=84, y=300, bg=(90, 90, 100))], cap_y=1600)
    items += character(M(T(0, 0, 2.6)), withx(GRAN, bat(t)), dict(DOWN, mouth='flat', eyes='wide'), t)
    return dict(items=items, cam=fc(1.5, 2.6, (sg - .42) / .58, 40, 36, 5.6, .1), env=day_env(), ov=[st('GRANDAD: A BAT', t, d * .42, size=88, y=300, bg=(20, 20, 30))] + ([tag("HASN'T SLEPT SINCE", 450, size=80, dark=True)] if sg > .7 else []), cap_y=1600)
def s_box(t, d, G):
    sg = t / d; wob = .15 * math.sin(t * 18) * (1 if sg > .4 else 0)
    items = lounge(t) + character(M(T(0, 0, 3.0)), IVY, dict(mouth='open' if sg > .4 else 'smile', eyes='wide' if sg > .4 else 'happy', larm=(.1, .05), rarm=(.1, .05)), t)
    items += gift(M(T(0, .6, 5.2), Rz(wob), Rx(wob * .5)), hexc('2f6fd0'), s=.9)
    return dict(items=items, cam=fc(1.4, 3.6, sg, 40, 36, 5.0, .1), env=lenv(), ov=[tag('AND ME?', 300, size=100)] + ([st("IT'S MOVING", t, d * .4, size=96, y=450)] if sg > .4 else []), cap_y=1600)
def s_cat(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), withx(IVY, headcat(t)), dict(mouth='grin', eyes='happy', larm=(2.2, .5), rarm=(2.2, .5)), t) + poof(0, 4.8, 2.6, sg / .3)
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 36, 5.6, .1), env=lenv(), ov=[st('A CAT', t, .1, size=140, y=300, bg=(255, 140, 40))] + ([tag('HER NAME IS BISCUIT', 460, size=80)] if sg > .45 else []), cap_y=1600)
def s_purr(t, d, G):
    sg = t / d; nod = .25 * max(0, math.sin(t * 6)) if sg > .5 else 0
    items = lounge(t) + character(M(T(1.5, 0, 2.6), Ry(-.4)), withx(IVY, headcat(t, 'happy')), dict(DOWN, mouth='smile', eyes='happy', hpitch=nod), t)
    items += character(M(T(-1.7, 0, 2.6), Ry(.4)), MUM0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.3, .4), rprop=bowlx), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.6, .1), env=lenv(), ov=[tag('EARS: WARM', 300, size=96)] + ([st('PURR', t, d * .55, size=120, y=450, bg=(255, 140, 180), rot=5)] if sg > .55 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = street(t, False, 10)
    for x, s in ((-3.8, withx(dict(DAD, glasses=None, sleeve=DAD['shirt']), doormat())), (-1.3, withx(IVY, headcat(t))), (1.3, NAN1(t)), (3.8, withx(GRAN, bat(t)))):
        items += character(M(T(x, 0, 2.4), Ry(-.07 * x)), s, dict(DOWN, mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(4.0, 2.4, sg, 40, 37, 5.0, .1), env=day_env(), ov=[tag("WHAT WOULD YOU NOT WANT", 280, size=58, dark=True), tag("ON YOUR HEAD FOR A YEAR?", 370, size=58, dark=True)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whatever you get for Christmas, [flat] you wear it on your head. For a whole year.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .6))),
    dict(say="[n] Last year, Dad got a toaster. [flat] Breakfast is wherever he is.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.56, 'ding', .6))),
    dict(say="[n] Nan got a goldfish bowl. [flat] The fish has been to Spain. Twice.", fn=s_nan, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .4))),
    dict(say="[n] Mr Hale got a lamp. [flat] He's the only teacher who can see the back row.", fn=s_hale, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'power_down', .3))),
    dict(say="[up] Me? I'm Ivy. I'm ten. [n] Grandad got me a drum kit. [flat] Every time I nod. Crash.", fn=s_me, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.3, 'thud', .4), (.72, 'snap', .8), (.74, 'boom', .5))),
    dict(say="[n] Mum asks if I want pudding. I nod. [flat] Crash. Pudding everywhere.", fn=s_pud, music=.9, pad=.35, sfx=P((.48, 'snap', .8), (.5, 'boom', .5), (.72, 'thud', .5))),
    dict(say="[drama] But this year, I've got a plan. [n] I've written to Santa for one thing. [flat] A hat. Just a hat.", fn=s_plan, music=.8, pad=.35, sfx=P((.02, 'riser', .3), (.5, 'ding', .5))),
    dict(say="[n] Grandad says I'm a genius. [up] By tea time, the whole town has asked Santa for a hat.", fn=s_town, music=1.0, pad=.3, sfx=P((.05, 'ding', .4), (.42, 'whoosh', .5), (.6, 'cheer', .5))),
    dict(say="[drama] On Christmas Eve, the North Pole runs out of hats. [n] So Santa reads the letters again. [flat] Very quickly.", fn=s_out, music=.7, pad=.35, sfx=P((.02, 'power_down', .5), (.55, 'whoosh', .6))),
    dict(say="[n] Christmas morning. Dad opens his. [flat] A mat.", fn=s_mat, music=1.0, pad=.35, sfx=P((.02, 'riser', .3), (.5, 'thud', .6))),
    dict(say="[n] The mayor got a rat. [flat] Grandad got a bat. He hasn't slept since.", fn=s_rat, music=1.0, pad=.35, sfx=P((.05, 'scratch', .4), (.44, 'whoosh', .6), (.72, 'sad_trombone', .3))),
    dict(say="[n] And me? Something small. In a box. [whisper] It's moving.", fn=s_box, music=.5, pad=.4, sfx=P((.4, 'thud', .3), (.6, 'thud', .3))),
    dict(say="[up] A cat. [n] Her name's Biscuit.", fn=s_cat, music=1.1, pad=.3, sfx=P((.02, 'pop', .8), (.05, 'cheer', .4))),
    dict(say="[n] She keeps my ears warm. And Mum asks if I want pudding. I nod. [flat] Purr.", fn=s_purr, music=1.0, pad=.35, sfx=P((.02, 'ding', .3), (.6, 'pop', .4))),
    dict(say="[q] So what would you not want on your head for a year?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5),)),
]
