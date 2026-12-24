"""Short 148 — 'In this town, whatever you leave out for Santa, Santa turns into. Just for your house.' Leave a carrot, you get a carrot with a beard; Mr Hale left a red pen, Santa marked his house four out of ten; Nan leaves a cup of tea, Santa sat down, did the crossword and missed Australia. Cleo (10) has never left anything out: she's not even sure he's real. Christmas Eve the mayor offers a trophy for the best thing left out, so everyone goes big: Dad's racing car (doesn't fit down the chimney), the mayor's fridge (stuck on the town hall, humming), next door's goose (honks at the reindeer, they fly off without him). By midnight Christmas is cancelled and Santa's a goose in Cleo's garden, crying: nobody's left him anything that's just him. She leaves the only thing she's got, a note: 'Dear Santa. Just be you.' Poof: beard, big red coat, himself for the first time in four hundred years. He does every house before sunrise and gives the goose back. Now everyone leaves a note, except Nan. 'What would Santa turn into at your house?' ~70s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import DAD, NAN, lounge, lounge_env
from v17 import HALE
from v19 import pop
from v64 import tag, st, day_env
from v85 import nightenv
from v94 import house
from v104 import hall
from v109 import MAYOR
from v126 import poof, bigroof, sleigh, deer
from v129 import face
from v145 import fc, nt, dark
from lib4 import SANTA, goose

OUTFILE = 'Short 148 - Santa Turns Into It.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 96; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1480; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'four out of ten.': '4/10.', "I'm ten.": "I'm 10.", 'four hundred years.': '400 years.'}
HIGHLIGHT = ['santa', 'turns', 'carrot', 'beard', 'pen', 'four', 'tea', 'crossword', 'australia', 'cleo', 'real', 'trophy', 'racing', 'car', 'chimney',
             'fridge', 'humming', 'goose', 'reindeer', 'cancelled', 'crying', 'note', 'you', 'poof', 'himself', 'nan']

CLEO = dict(skin=SKIN, shirt=hexc('e8b830'), sleeve=hexc('e8b830'), stripe=hexc('d42a2a'), pants=hexc('2b3a5a'), hair=(hexc('c0602a'), 'long'), scale=.8, seed=1481)
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); RED = hexc('d42a2a')

def sbits(m, s=1.0, mood='flat', t=0.0):
    """Santa face + beard + hat on the +z face at m"""
    m = M(m, S(s)); o = face(m, 1.0, mood, t)
    o += [box(M(m, T(0, -.85, .05), S(1.3, .9, .3)), WHITE, .1, .3), box(M(m, T(0, -.25, .12), S(.9, .18, .1)), WHITE, .1, .05)]
    o += [box(M(m, T(0, 1.0, -.3), S(1.5, .3, 1.1)), WHITE, .1, .1), box(M(m, T(0, 1.55, -.35), Rz(-.15), S(1.1, .9, .9)), RED, 0, .2), ball(M(m, T(.6, 2.0, -.35), S(.42)), WHITE, .2)]
    return o
def scarrot(m, t, mood='flat'):
    o = [box(M(m, T(0, .6 + i * .9, 0), S(1.0 + i * .35, .95, 1.0 + i * .35)), hexc('f07f1e'), 0, .2) for i in range(4)]
    o += [box(M(m, T(q * .35, 4.3, 0), Rz(q * .4), S(.3, 1.2, .3)), hexc('4fa83a')) for q in (-1, 0, 1)]
    return o + sbits(M(m, T(0, 2.6, 1.05)), .75, mood, t)
def spen(m, t, mood='flat'):
    o = [cyl(M(m, T(0, 2.4, 0), S(1.3, 4.2, 1.3)), RED, .05), cyl(M(m, T(0, .2, 0), S(.7, .6, .7)), hexc('f0d0a0')), cyl(M(m, T(0, -.1, 0), S(.25, .3, .25)), hexc('a01818'))]
    o += [cyl(M(m, T(0, 4.7, 0), S(1.4, .6, 1.4)), hexc('a01818')), box(M(m, T(.75, 4.0, 0), S(.2, 1.6, .3)), hexc('a01818'))]
    return o + sbits(M(m, T(0, 2.7, .68)), .7, mood, t)
def scup(m, t, mood='happy'):
    o = [cyl(M(m, T(0, 1.2, 0), S(2.6, 2.4, 2.6)), WHITE, .05), cyl(M(m, T(0, 2.35, 0), S(2.4, .1, 2.4)), hexc('a0703a')), cyl(M(m, T(0, .05, 0), S(3.6, .1, 3.6)), WHITE, .05)]
    o += [cyl(M(m, T(1.55, 1.3, 0), Rx(math.pi / 2), S(1.0, .3, 1.0)), WHITE, .05)]
    o += [box(M(m, T(0, 1.0, 1.45), Rx(-.3), S(2.0, 1.4, .05)), hexc('f4f4ee'), .1, 0)] + [box(M(m, T(-.6 + .3 * (i % 4), .7 + .3 * (i // 4), 1.5), Rx(-.3), S(.2, .2, .03)), BLACK) for i in range(8) if i % 3]
    return o + sbits(M(m, T(0, 2.1, 1.35)), .7, mood, t)
def scar(x, z, t, rot=0.0, mood='grin', y=0.0):
    o = [(k, M(T(0, y, 0), a)) + tuple(r) for k, a, *r in car(x, z, RED, rot)]
    b = M(T(x, y, z), Ry(rot)); return o + sbits(M(b, T(0, 2.5, 1.7)), .9, mood, t)
def sfridge(m, t, mood='sad'):
    o = [box(M(m, T(0, 2.6, 0), S(2.6, 5.2, 2.4)), hexc('eef2f6'), .05, .1), box(M(m, T(0, 3.6, 1.22), S(2.5, .06, .05)), hexc('b8c0c8')), box(M(m, T(1.0, 4.4, 1.25), S(.15, .9, .15)), hexc('9aa0a8')), box(M(m, T(1.0, 2.2, 1.25), S(.15, .9, .15)), hexc('9aa0a8'))]
    return o + sbits(M(m, T(-.2, 4.3, 1.25)), .75, mood, t)
def sgoose(root, t, run=0.0, mood=None, angry=False):
    o = goose(root, t, run, 0, angry)
    r = M(root, T(0, .15 * abs(math.sin(t * 12)) * run, 0)); nk = M(r, T(0, 1.9, .9), Rx(-.4 + (.7 if run > .5 else 0))); hd = M(nk, T(0, 1.9, .15))
    o += [box(M(hd, T(0, -.45, .2), S(.55, .45, .4)), WHITE, .1, .2), box(M(hd, T(0, .42, -.05), S(.7, .14, .8)), WHITE, .1, .05), box(M(hd, T(0, .75, -.05), Rz(-.2), S(.5, .55, .6)), RED, 0, .15), ball(M(hd, T(.3, 1.05, -.05), S(.24)), WHITE, .2)]
    if mood == 'cry': o += [box(M(hd, T(q * .32, -.1 - .3 * ((t * 1.5) % 1), .2), S(.06, .18, .06)), hexc('6ab8ff'), .4, 0) for q in (-1, 1)]
    return o
def tree(t): return tree_pine(-8, -6, 1.3, lights=True, t=t)
def lroom(t, plate=True):
    o = lounge(t) + [box(M(T(0, 1.2, 1.0), S(3.4, .25, 2.2)), hexc('6a4a2a'), 0, .05)] + [box(M(T(q * 1.4, .55, 1.0), S(.25, 1.1, .25)), hexc('5a3a22')) for q in (-1, 1)]
    return o
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def garden(t, night=True):
    o = ground(hexc('dfe6f0')) + house(0, -9, 10, 7, 'a85a48', lit=True) + [box(M(T(x, 1.0, -3), S(.3, 2.0, .3)), hexc('8a6a4a')) for x in range(-12, 13, 2)] + [box(M(T(0, 1.6, -3), S(26, .25, .2)), hexc('8a6a4a'))]
    return o + tree_pine(8, -5, .8, snow=True, star=False) + snow(t, (0, 0, 0), 14, 20) + stars(90, 180, t=t)
def genv(): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.62, .6, .74), lights=[((0, 5, 8), (1.2, 1.0, .9), 18)])

@functools.lru_cache(maxsize=4)
def note_img():
    im = Image.new('RGBA', (680, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 670, 510), 18, fill=(252, 248, 236, 255), outline=(200, 190, 170, 255), width=4)
    for y in range(130, 470, 70): d.line((50, y, 630, y), fill=(170, 200, 230, 255), width=3)
    d.text((340, 95), 'Dear Santa,', font=ui.font(70), fill=(200, 40, 40), anchor='mm')
    d.text((340, 230), 'just be', font=ui.font(96), fill=(30, 30, 40), anchor='mm'); d.text((340, 340), 'YOU.', font=ui.font(110), fill=(30, 30, 40), anchor='mm')
    d.text((560, 450), '- Cleo', font=ui.font(52), fill=(60, 60, 80), anchor='mm')
    return ui.drop_shadow(im.rotate(4, expand=True, resample=Image.BICUBIC))

def s_hook(t, d, G):
    sg = t / d; k = (t - d * .45) / .45; b = sg > .45
    items = lroom(t) + lib3_carrot(M(T(0, 1.35, 1.2), Rz(1.4)))
    items += (character(M(T(-1.5, 0, 2.6), Ry(.3)), SANTA, dict(DOWN, mouth='smile', eyes='happy'), t) if not b else scarrot(M(T(-1.5, 0, 2.6), Ry(.3)), t, 'shock')) + poof(-1.5, 2.8, 2.6, k)
    return dict(items=items, cam=fc(2.4, 2.0, sg, 40, 36, 5.6, .1), env=lenv(), ov=[st('WHATEVER YOU LEAVE OUT', t, .1, size=68, y=300, rot=-3)] + ([st('SANTA TURNS INTO', t, d * .45, size=80, y=450, bg=(40, 120, 220))] if b else []), cap_y=1600)
def lib3_carrot(m): return [box(M(m, S(.25, .9, .25)), hexc('f07f1e'), 0, .1), box(M(m, T(0, .55, 0), S(.3, .3, .15)), hexc('4fa83a'))]
def s_carrot(t, d, G):
    sg = t / d; items = lroom(t) + scarrot(M(T(0, 0, 2.4)), t, 'flat') + [i for j, c in enumerate(('2e8b3a', '2f6fd0')) for i in gift(M(T(2.4 + 1.2 * j, .7, 3.0)), hexc(c), s=1.3)]
    return dict(items=items, cam=fc(2.0, 2.4, sg, 40, 36, 5.4, .1), env=lenv(), ov=[tag('CARROT', 300, size=100)] + ([st('WITH A BEARD', t, d * .5, size=86, y=460)] if sg > .5 else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; b = sg > .45; items = lroom(t) + spen(M(T(1.2, 0, 2.4), Ry(-.25)), t, 'flat')
    items += character(M(T(-1.8, 0, 2.8), Ry(.4)), HALE, dict(DOWN, mouth='shock' if b else 'smile', eyes='wide' if b else 'happy'), t)
    ov = [tag("MR HALE: RED PEN", 300, size=84)] + ([(ui.stamp('4/10', bg=(250, 250, 250), fg=(210, 30, 30), size=150, rot=-8), 540, 520, 1.0, pop(t, d * .45))] if b else [])
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.4, .1), env=lenv(), ov=ov, cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; k = min(2, int(sg * 3)); items = lroom(t) + scup(M(T(1.2, 0, 2.4), Ry(-.25)), t, 'happy')
    items += character(M(T(-1.8, 0, 2.8), Ry(.4)), NAN0, dict(DOWN, mouth='smile' if k < 2 else 'shock', eyes='happy' if k < 2 else 'wide'), t)
    lab = ['CUP OF TEA', 'THE CROSSWORD', 'MISSED AUSTRALIA'][k]
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.0, .1), env=lenv(), ov=[tag("NAN", 300, size=100)] + [st(lab, t, k * d / 3, size=84, y=460, bg=(40, 120, 220) if k < 2 else (220, 40, 40))], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = lroom(t) + character(M(T(0, 0, 3.0)), CLEO, dict(DOWN, mouth='flat', eyes=L, larm=(.4, .5), rarm=(.4, .5)), t)
    return dict(items=items, cam=fc(1.4, 3.0, sg, 40, 35, 4.0, .1), env=lenv(), ov=[tag('CLEO, 10', 300, size=100)] + ([st('IS HE EVEN REAL?', t, d * .55, size=80, y=460, bg=(90, 90, 100))] if sg > .55 else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; items = ground(hexc('dfe6f0')) + hall(0, -9, t) + snow(t, (0, 0, 0), 14, 20)
    cup = lambda h: [cyl(M(h, T(0, .2, .5), S(.9, 1.0, .9)), hexc('e8b830'), .4), cyl(M(h, T(0, -.5, .5), S(.5, .6, .5)), hexc('e8b830'), .4)]
    items += character(M(T(0, 0, 1.6)), MAYOR, dict(mouth='open', talk=1, eyes='wide', larm=(.1, .05), rarm=(2.2, .4), rprop=cup), t)
    return dict(items=items, cam=fc(2.0, 1.6, sg, 40, 36, 6.4, .1), env=nt(), ov=[tag('THE MAYOR', 300, size=96, dark=True)] + ([st('BEST ONE WINS A TROPHY', t, d * .45, size=70, y=460, bg=(200, 150, 30))] if sg > .45 else []), cap_y=1600)
def s_car(t, d, G):
    sg = t / d; b = sg > .45
    if not b:
        items = garden(t) + car(1.6, 2.0, RED, -.5) + character(M(T(-2.4, 0, 3.2), Ry(.4)), DAD0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .5)), t)
        return dict(items=items, cam=fc(3.4, 2.6, sg, 40, 36, 5.0, .1), env=genv(), ov=[tag("DAD: A RACING CAR", 300, size=84, dark=True)], cap_y=1600)
    items = bigroof(t) + scar(4.0, -1.2, t, -.6, 'shock', y=3.4)
    return dict(items=items, cam=cam((-1, 9.5, 15), (2.5, 5.0, -2), 42), env=nt(), ov=[st("DOESN'T FIT", t, d * .45, size=96, y=300)], cap_y=1600, shake=.04 if sg < .55 else 0)
def s_fridge(t, d, G):
    sg = t / d; items = ground(hexc('dfe6f0')) + hall(0, -9, t) + snow(t, (0, 0, 0), 14, 20) + sfridge(M(T(0, 10.9, -8)), t, 'sad')
    return dict(items=items, cam=cam((0, 12.5, 20), (0, 12.6, -8), 40), env=nt(), ov=[tag('THE MAYOR: A FRIDGE', 300, size=80, dark=True)] + ([st('HUMMING', t, d * .55, size=96, y=460, bg=(40, 120, 220))] if sg > .55 else []), cap_y=1600, shake=.02)
def s_goose(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = bigroof(t) + sgoose(M(T(0, 3.4, 0), Ry(.6)), t, angry=True) + sleigh(M(T(-6, 3.4, -5.5)), t, n=2)
        return dict(items=items, cam=cam((-1, 8, 15), (-1, 4.8, -1), 44), env=nt(), ov=[tag('NEXT DOOR: A GOOSE', 300, size=84, dark=True)] + ([st('HONK', t, d * .25, size=120, y=470)] if sg > .25 else []), cap_y=1600)
    k = (sg - .5) / .5; items = bigroof(t) + sgoose(M(T(0, 3.4, 0), Ry(.6)), t, angry=False, mood='cry') + sleigh(M(T(lerp(-6, 14, k), 3.4 + 9 * k * k, -5.5)), t, n=2)
    return dict(items=items, cam=cam((-1, 8, 15), (-1, 4.8 + 2 * k, -1), 44), env=nt(), ov=[st('WITHOUT HIM', t, d * .5, size=96, y=300, bg=(90, 90, 100))], cap_y=1600)
def s_cancel(t, d, G):
    sg = t / d; items = garden(t) + sgoose(M(T(.4, 0, 2.0), Ry(-.2)), t, mood='cry')
    items += character(M(T(-2.4, 0, 2.8), Ry(.5)), CLEO, dict(DOWN, mouth='sad', eyes='wide'), t)
    return dict(items=items, cam=fc(2.2, 2.4, sg, 40, 36, 4.2, .1), env=genv(), ov=[st('CHRISTMAS: CANCELLED', t, .1, size=76, y=300, bg=(20, 20, 30))] + ([tag('SANTA. A GOOSE. CRYING.', 460, size=64, dark=True)] if sg > .5 else []), cap_y=1600, vig=.35)
def s_nobody(t, d, G):
    sg = t / d; items = garden(t) + sgoose(M(T(.6, 0, 2.2), Ry(-.4)), t, mood='cry')
    items += character(M(T(-1.6, 0, 2.4), Ry(.6)), CLEO, dict(DOWN, mouth='sad', eyes='tired', lean=.1), t)
    return dict(items=items, cam=fc(2.0, 2.3, sg, 38, 35, 4.2, .1), env=genv(), ov=[tag('JUST HIM', 300, size=96, dark=True)], cap_y=1600, vig=.45)
def s_note(t, d, G):
    sg = t / d; b = sg > .45
    paper = lambda h: [box(M(h, T(0, -.1, .5), Rx(-.3), S(1.3, 1.0, .05)), hexc('fcf8ec'), .2, .02)]
    items = garden(t) + sgoose(M(T(1.4, 0, 2.0), Ry(-.4)), t, mood='cry' if not b else None)
    items += character(M(T(-1.4, 0, 2.6), Ry(.5)), CLEO, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.4, .4), rprop=paper), t)
    return dict(items=items, cam=fc(2.2, 2.4, sg, 40, 36, 4.2, .1), env=genv(), ov=[tag('THE ONLY THING I HAVE', 300, size=66, dark=True)] + ([(note_img(), 540, 640, 1.0, .85 * pop(t, d * .45))] if b else []), cap_y=1600)
def s_poof(t, d, G):
    sg = t / d; k = (t - .15) / .5; b = t > .4
    items = garden(t) + poof(1.4, 2.6, 2.0, k, 1.3) + (sgoose(M(T(1.4, 0, 2.0), Ry(-.4)), t) if not b else character(M(T(1.4, 0, 2.0), Ry(-.4)), SANTA, dict(mouth='grin', eyes='happy', larm=(2.0, .6), rarm=(2.0, .6)), t))
    items += character(M(T(-1.6, 0, 2.6), Ry(.5)), CLEO, dict(DOWN, mouth='shock' if sg < .6 else 'grin', eyes='wide' if sg < .6 else 'happy'), t)
    return dict(items=items, cam=fc(2.4, 2.4, sg, 40, 36, 5.6, .1), env=genv(), ov=[st('POOF', t, .15, size=130, y=300)] + ([tag('HIMSELF FOR THE FIRST TIME', 460, size=58, dark=True)] if sg > .5 else []), cap_y=1600, flash=max(0, .5 - abs(t - .3)) * 1.5, flash_col=(1, 1, .95))
def s_fly(t, d, G):
    sg = t / d; b = sg > .55
    rid = lambda m: character(M(m, T(-.4, 1.0, .3), Ry(.35)), SANTA, dict(mouth='grin', eyes='happy', larm=(2.2, .5), rarm=(.6, .2)), t)
    rid2 = lambda m: rid(m) + goose(M(m, T(-2.6, 2.2, 0), Ry(.6)), t)
    from v126 import roofs
    items = roofs(t) + sleigh(M(T(-1.5, 0, 0), Ry(.25)), t, rid2 if b else rid, n=1) + stars(90, 180, t=t)
    return dict(items=items, cam=cam((1.5, 5.5, 31), (1.5, 3.0, 0), 44), env=nt(), ov=[st('EVERY HOUSE', t, .1, size=96, y=300, bg=(40, 150, 80))] + ([st('GOOSE: RETURNED', t, d * .55, size=80, y=440, bg=(200, 150, 30))] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = lroom(t) + [box(M(T(-.6, 1.36, 1.1), Rz(.1), S(1.2, .05, .9)), hexc('fcf8ec'), .2, .02)] + scup(M(T(1.0, 1.33, 1.0), S(.28)), t, 'happy')
    items += character(M(T(-2.6, 0, 2.8), Ry(.4)), NAN0, dict(DOWN, mouth='grin', eyes='happy'), t) + character(M(T(2.6, 0, 3.0), Ry(-.4)), CLEO, dict(DOWN, mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(3.0, 2.6, sg, 40, 36, 4.8, .1), env=lenv(), ov=[tag('EXCEPT NAN', 300, size=96)] + ([tag('WHAT WOULD SANTA BE AT YOURS?', 440, size=46, dark=True)] if sg > .45 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whatever you leave out for Santa, [flat] Santa turns into. Just for your house.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.45, 'pop', .8), (.5, 'boom', .5))),
    dict(say="[n] Leave out a carrot, [flat] you get a carrot. With a beard.", fn=s_carrot, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[n] Mr Hale left out a red pen. [flat] Santa marked his house four out of ten.", fn=s_hale, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.45, 'thud', .6))),
    dict(say="[n] Nan leaves a cup of tea. [flat] Santa sat down, did the crossword, and missed Australia.", fn=s_nan, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.67, 'sad_trombone', .4))),
    dict(say="[up] Me? I'm Cleo. I'm ten. [flat] I've never left anything out. I'm not even sure he's real.", fn=s_me, music=.9, pad=.4, sfx=P((.02, 'pop', .4), (.55, 'thud', .4))),
    dict(say="[drama] But this Christmas Eve, the mayor says the best thing left out wins a trophy. [n] So everyone goes big.", fn=s_mayor, music=1.0, pad=.3, sfx=P((.02, 'riser', .4), (.45, 'ding', .6))),
    dict(say="[fast] Dad leaves out a racing car. [flat] Santa's a racing car. He doesn't fit down the chimney.", fn=s_car, music=1.1, pad=.35, sfx=P((.02, 'whoosh', .4), (.45, 'pop', .6), (.5, 'thud', .7))),
    dict(say="[n] The mayor leaves out a fridge. [flat] Santa's stuck on the town hall. Humming.", fn=s_fridge, music=1.0, pad=.4, sfx=P((.02, 'pop', .5), (.55, 'buzz', .4))),
    dict(say="[n] Next door leave out a goose. [flat] Santa honks at the reindeer, and they fly off without him.", fn=s_goose, music=1.0, pad=.35, sfx=P((.25, 'huss', .4), (.5, 'whoosh', .6))),
    dict(say="[drama] By midnight, Christmas is cancelled. [sad] And Santa's a goose, in my garden, crying.", fn=s_cancel, music=.5, pad=.4, sfx=P((.02, 'power_down', .5), (.5, 'sad_trombone', .4))),
    dict(say="[whisper] Nobody's ever left out anything that's just him.", fn=s_nobody, music=.4, pad=.5, sfx=P((.1, 'riser', .2),)),
    dict(say="[n] So I leave out the only thing I've got. A note. [flat] It says, Dear Santa. Just be you.", fn=s_note, music=.5, pad=.4, sfx=P((.45, 'ding', .6),)),
    dict(say="[up] Poof. Beard. Big red coat. [n] First time he's been himself in four hundred years.", fn=s_poof, music=1.1, pad=.35, sfx=P((.15, 'pop', .9), (.2, 'boom', .6), (.5, 'cheer', .4))),
    dict(say="[n] He does every house before the sun comes up. [flat] He even gives the goose back.", fn=s_fly, music=1.1, pad=.35, sfx=P((.02, 'whoosh', .5), (.55, 'ding', .5))),
    dict(say="[n] Now everyone leaves out a note. [flat] Except Nan. [q] What would Santa turn into at your house?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.3, 'scratch', .4), (.5, 'pop', .4))),
]
