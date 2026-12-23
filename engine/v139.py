"""Short 139 — 'In this town, you can only eat food that's the same colour as your jumper.' Dad wears brown (gravy every meal since 2009); Nan wears orange (carrots, she can see in the dark); Mr Hale wears pink (strawberry milkshake since 1999). Jude (10) only has his white school jumper: ten years of milk, rice and cauliflower, he's very pale. Christmas Eve Mum washes it with Dad's red socks: it comes out pink, first ever milkshake, Mr Hale cries. Then Grandad's Christmas jumper goes in too: now it's every colour. Christmas dinner, he's allowed all of it; the whole town comes to watch (Dad's never seen anyone have gravy AND carrots). His first ever sprout: 'I'd like my white jumper back, please.' He gives it to Grandad, who's been green (sprouts) since 1960: never been happier, cauliflower. 'What colour's your jumper? That's your tea now.' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE, classroom, class_env
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v88 import kitchen, kenv
from v108 import tbl
from lib4 import turkey

OUTFILE = 'Short 139 - Jumper Colour Food.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1390; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'two thousand and nine.': '2009.', 'nineteen ninety nine.': '1999.', "I'm ten.": "I'm 10.", 'ten years,': '10 years,', 'nineteen sixty.': '1960.'}
HIGHLIGHT = ['colour', 'jumper', 'brown', 'gravy', 'orange', 'carrots', 'dark', 'pink', 'milkshake', 'jude', 'white', 'milk', 'rice', 'cauliflower', 'pale',
             'wash', 'red', 'socks', 'cries', 'every', 'christmas', 'turkey', 'pigs', 'blankets', 'town', 'sprout', 'back', 'grandad', 'green', 'happier', 'tea']

PALE = lerpv(SKIN, (1, 1, 1), .35)
JUDE = dict(skin=PALE, shirt=hexc('f4f4f4'), sleeve=hexc('f4f4f4'), pants=hexc('4a4a58'), hair=(hexc('5a3a20'), 'curly'), scale=.82, seed=1391)
JPINK = dict(JUDE, shirt=hexc('ff8ac0'), sleeve=hexc('ff8ac0'))
JRAIN = dict(JUDE, skin=SKIN, shirt=hexc('d42a2a'), sleeve=hexc('3aa65a'), stripe=hexc('ffd23a'))
DADB = dict(DAD, glasses=None, shirt=hexc('7a4a24'), sleeve=hexc('7a4a24'))
NANO = dict(NAN, shirt=hexc('f08a24'), sleeve=hexc('f08a24'))
HALEP = dict(HALE, glasses=None, shirt=hexc('ff8ac0'), sleeve=hexc('ff8ac0'))
GDG = dict(GRANDAD, glasses=None, shirt=hexc('3a8a3a'), sleeve=hexc('3a8a3a'), tie=None)
GDW = dict(GDG, shirt=hexc('f4f4f4'), sleeve=hexc('f4f4f4'))
MUM0 = dict(MUM, sleeve=MUM['shirt'])
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); Z = 3.4
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def tcam(sg, w=2.4): return fc(w, Z - 1, sg, 40, 36, 7.8, .14)
def street(t, night=False):
    from v94 import house
    return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + snow(t, (0, 0, 0), 16, 18)

# props (hand props: h is the hand matrix)
def gboat(h): return [ball(M(h, T(0, .1, .45), S(.55, .35, .35)), WHITE, .3), ball(M(h, T(0, .25, .45), S(.48, .12, .3)), hexc('6a3a14'), .4)]
def carrot(h): return [cyl(M(h, T(0, .2, .45), Rx(-1.2), S(.16, .9, .16)), hexc('f08a24'), .2), box(M(h, T(0, .25, .0), S(.12, .3, .12)), hexc('3aa65a'))]
def shake(h): return [cyl(M(h, T(0, .2, .4), S(.36, .9, .36)), hexc('ffb0d4'), .3), cyl(M(h, T(.1, .9, .4), Rz(-.3), S(.05, .6, .05)), hexc('d42a2a'))]
def sprout(h): return [box(M(h, T(0, .3, .75), S(.06, 1.2, .06)), hexc('c0c4cc'), .6, 0), ball(M(h, T(0, 1.0, .75), S(.42)), hexc('4a9a3a'), .2)]
def cauli(h): return [ball(M(h, T(0, .2, .45), S(.5, .4, .45)), hexc('f6f2e4'), .1)] + [ball(M(h, T(.25 * math.cos(a), .35, .45 + .2 * math.sin(a)), S(.25)), hexc('f6f2e4'), .1) for a in range(5)]
FOODS = dict(white=[hexc('f6f2e4'), hexc('ffffff'), hexc('eeeeee')], all=[hexc('c98a4a'), hexc('6a3a14'), hexc('f08a24'), hexc('d46a5a'), hexc('4a9a3a'), hexc('ffd23a')])
def plate(x, z, kind='white', n=7):
    cs = FOODS[kind]; return [cyl(M(T(x, 2.42, z), S(1.4, .06, 1.4)), WHITE, .3)] + [ball(M(T(x - .4 + .4 * (i % 3), 2.6, z - .3 + .3 * (i // 3)), S(.26, .18, .24)), cs[i % len(cs)], .2) for i in range(n)]
def wm(m, t, cols):
    o = [box(M(m, T(0, 1.4, 0), S(2.6, 2.8, 2.2)), hexc('f0f0f0'), .2, .1), cyl(M(m, T(0, 1.3, 1.12), Rx(math.pi / 2), S(1.55, .08, 1.55)), hexc('9aa0aa'), .6), cyl(M(m, T(0, 1.3, 1.15), Rx(math.pi / 2), S(1.25, .06, 1.25)), hexc('2a3a5a'), .8)]
    o += [ball(M(m, T(.4 * math.cos(t * 9 + i * 2.1), 1.3 + .4 * math.sin(t * 9 + i * 2.1), 1.05), S(.36, .3, .1)), c, .2) for i, c in enumerate(cols)]
    return o + [box(M(m, T(.8, 2.6, 1.12), S(.6, .25, .05)), hexc('3a3a3a'))]
def tears(c, p, t):
    from v64 import to_screen
    x, y = to_screen(c, p); return [(ui.outlined_text('💧' if False else 'o', size=50, fill=(120, 190, 255), sw=4), int(x + q * 40), int(y + 60 + 120 * ((t * 1.6 + i * .5) % 1))) for i, q in enumerate((-1, 1))]

def s_hook(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(-2.6, 0, 1.4), Ry(.4)), DADB, dict(DOWN, mouth='smile', eyes='happy'), t) + character(M(T(0, 0, 1.8)), NANO, dict(DOWN, mouth='smile', eyes='happy'), t) + character(M(T(2.6, 0, 1.4), Ry(-.4)), HALEP, dict(DOWN, mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(3.4, 1.4, sg, 40, 37, 6.4, .1), env=day_env(), ov=[st('FOOD = JUMPER COLOUR', t, .1, size=66, y=300, rot=-3)], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d
    items = kitchen(t) + tbl(Z) + plate(0, Z, 'all', 0) + character(M(T(0, .8, Z - 2.3)), DADB, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .3), rprop=gboat), t)
    return dict(items=items, cam=tcam(sg, 2.0), env=kenv(), ov=[tag('DAD: BROWN', 300, size=90)] + ([st('GRAVY SINCE 2009', t, d * .45, size=74, y=470, bg=(120, 70, 30))] if sg > .45 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; dk = sg > .55
    items = kitchen(t) + character(M(T(0, 0, 1.6)), NANO, dict(mouth='grin', eyes='wide' if dk else 'happy', larm=(.1, .05), rarm=(1.4, .3), rprop=carrot), t)
    e = env(kenv(), sun_col=(.5, .5, .7), amb_sky=(.4, .4, .6), amb_gnd=(.22, .22, .3)) if dk else kenv()
    return dict(items=items, cam=fc(1.5, 1.6, sg, 40, 35, 5.6, .1), env=e, ov=[tag('NAN: ORANGE', 300, size=90)] + ([st('NIGHT VISION', t, d * .55, size=80, y=470, bg=(40, 150, 80))] if dk else []), cap_y=1600, vig=.6 if dk else 0)
def s_hale(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(0, 0, 1.6)), HALEP, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.4, .3), rprop=shake), t)
    return dict(items=items, cam=fc(1.5, 1.6, sg, 40, 35, 5.6, .1), env=day_env(), ov=[tag('MR HALE: PINK', 300, size=90)] + ([st('MILKSHAKE SINCE 1999', t, d * .5, size=68, y=470, bg=(220, 80, 150))] if sg > .5 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(0, 0, 1.6)), JUDE, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.3, 1.6, sg, 40, 35, 4.4, .1), env=day_env(), ov=[tag('JUDE, 10', 300, size=90)] + ([st('ONE JUMPER', t, d * .55, size=90, y=470, bg=(90, 90, 100))] if sg > .55 else []), cap_y=1600)
def s_white(t, d, G):
    sg = t / d
    items = kitchen(t) + tbl(Z) + plate(0, Z) + [cyl(M(T(1.8, 2.8, Z), S(.4, .8, .4)), WHITE, .3)] + character(M(T(0, .8, Z - 2.3)), JUDE, dict(DOWN, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=tcam(sg, 2.0), env=kenv(), ov=[tag('MILK. RICE. CAULIFLOWER.', 300, size=62)] + ([st('VERY PALE', t, d * .6, size=90, y=470, bg=(150, 150, 160))] if sg > .6 else []), cap_y=1600)
def s_wash(t, d, G):
    sg = t / d; cols = [hexc('f4f4f4'), hexc('d42a2a'), hexc('d42a2a')]
    items = kitchen(t) + wm(M(T(0, 0, 3.6)), t, cols) + character(M(T(-2.6, 0, 3.0), Ry(.5)), MUM0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.2, .4)), t)
    return dict(items=items, cam=fc(2.4, 3.4, sg, 40, 36, 5.6, .1), env=kenv(), ov=[tag('CHRISTMAS EVE', 300, size=84)] + ([st("+ DAD'S RED SOCKS", t, d * .55, size=72, y=470)] if sg > .55 else []), cap_y=1600)
def s_pink(t, d, G):
    sg = t / d; b = sg > .6
    items = street(t) + character(M(T(-1.6, 0, 1.8), Ry(.4)), JPINK, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .3), rprop=shake, jump=.3 * abs(math.sin(t * 7))), t)
    items += character(M(T(1.8, 0, 1.2), Ry(-.4)), HALEP, dict(DOWN, mouth='sad' if b else 'shock', eyes='closed' if b else 'wide'), t)
    c = fc(2.6, 1.5, sg, 40, 36, 5.6, .1)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('FIRST EVER MILKSHAKE', 300, size=74)] + (tears(c, (1.8, 4.9, 1.2), t) + [st('MR HALE: CRYING', t, d * .6, size=70, y=470, bg=(220, 80, 150))] if b else []), cap_y=1600)
def s_rain(t, d, G):
    sg = t / d
    if sg < .45:
        items = kitchen(t) + wm(M(T(0, 0, 3.6)), t * 1.6, [hexc('ff8ac0'), hexc('d42a2a'), hexc('3aa65a'), hexc('ffd23a')])
        return dict(items=items, cam=fc(1.6, 3.6, sg, 40, 36, 3.6, .1), env=kenv(), ov=[tag("+ GRANDAD'S CHRISTMAS JUMPER", 300, size=56)], cap_y=1600, shake=.03)
    items = street(t) + character(M(T(0, 0, 1.6)), JRAIN, dict(mouth='grin', eyes='happy', larm=(2.6, .5), rarm=(2.6, .5), jump=.4 * abs(math.sin(t * 6))), t)
    return dict(items=items, cam=fc(1.3, 1.6, sg, 40, 35, 4.6, .1), env=day_env(), ov=[st('EVERY COLOUR', t, d * .45, size=100, y=320, bg=(40, 150, 80))], cap_y=1600, flash=.5 if .45 < sg < .5 else 0)
def s_dinner(t, d, G):
    sg = t / d
    items = kitchen(t) + tbl(Z) + turkey(M(T(-1.9, 2.35, Z - .1), S(.8))) + plate(1.6, Z + .2, 'all', 9) + plate(-.2, Z + .5, 'all', 9)
    items += character(M(T(.4, .8, Z - 2.3)), JRAIN, dict(mouth='grin', eyes='happy', larm=(2.4, .4), rarm=(2.4, .4)), t)
    return dict(items=items, cam=tcam(sg, 2.6), env=kenv(), ov=[tag('CHRISTMAS DINNER', 300, size=84)] + ([st('ALL OF IT', t, d * .4, size=100, y=470, bg=(40, 150, 80))] if sg > .4 else []), cap_y=1600)
def s_town(t, d, G):
    sg = t / d; b = sg > .45
    if not b:
        items = street(t) + crowd(t, 14, 0, 0.0, spread=(10, 3), seed=7, dance=.0, face_to=(0, 20))
        return dict(items=items, cam=cam((0, 6.0, 21), (0, 3.2, 0), 44), env=day_env(), ov=[tag('THE WHOLE TOWN', 300, size=84)], cap_y=1600)
    items = kitchen(t) + tbl(Z) + plate(0, Z, 'all', 9) + character(M(T(0, .8, Z - 2.3)), DADB, dict(DOWN, mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=tcam(sg, 2.0), env=kenv(), ov=[st('GRAVY AND CARROTS?!', t, d * .45, size=78, y=320, bg=(120, 70, 30))], cap_y=1600, shake=.05 if sg < .6 else 0)
def s_sprout(t, d, G):
    sg = t / d; k = ease(sg)
    items = kitchen(t) + tbl(Z) + plate(1.6, Z + .2, 'all', 9) + character(M(T(0, .8, Z - 2.3)), JRAIN, dict(mouth='flat', eyes='wide', larm=(.1, .05), rarm=(.9, .3)), t) + [box(M(T(.9, lerp(3.4, 4.5, k) - .7, Z - 1.6), S(.07, 1.4, .07)), hexc('c0c4cc'), .6, 0), ball(M(T(.9, lerp(3.4, 4.5, k) + .1, Z - 1.6), S(.42)), hexc('4a9a3a'), .2)]
    return dict(items=items, cam=fc(1.4, Z - 1.6, sg, 40, 35, 5.8, .12), env=kenv(), ov=[tag('FIRST EVER SPROUT', 300, size=84)], cap_y=1600, vig=.4)
def s_back(t, d, G):
    sg = t / d
    items = kitchen(t) + tbl(Z) + plate(1.6, Z + .2, 'all', 9) + character(M(T(0, .8, Z - 2.3)), JRAIN, dict(DOWN, mouth='sad', eyes='tired', lean=.2), t)
    return dict(items=items, cam=fc(1.4, Z - 1.6, sg, 40, 34, 4.4, .12), env=kenv(), ov=[st('NOPE', t, d * .4, size=150, y=320)] if sg > .4 else [], cap_y=1600, shake=.04 if .4 < sg < .5 else 0)
def s_gd(t, d, G):
    sg = t / d; b = sg > .4
    items = kitchen(t) + tbl(Z) + (plate(0, Z, 'white') if b else plate(0, Z, 'all', 0)) + character(M(T(-.2, .8, Z - 2.3)), GDW if b else GDG, dict(mouth='grin' if b else 'flat', eyes='happy' if b else 'tired', larm=(.1, .05), rarm=(1.4, .3), rprop=cauli if b else sprout), t)
    return dict(items=items, cam=tcam(sg, 2.0), env=kenv(), ov=[tag('GRANDAD: GREEN SINCE 1960' if not b else 'GRANDAD: WHITE', 300, size=64)] + ([st('NEVER BEEN HAPPIER', t, d * .6, size=74, y=470, bg=(40, 150, 80))] if sg > .6 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    items = street(t)
    for x, s in ((-3.0, DADB), (-1.0, NANO), (1.0, JRAIN), (3.0, GDW)): items += character(M(T(x, 0, 1.6), Ry(-.12 * x)), s, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05), jump=.15 * abs(math.sin(t * 5 + x))), t)
    return dict(items=items, cam=fc(3.6, 1.6, sg, 40, 37, 5.4, .1), env=day_env(), ov=[tag("WHAT COLOUR'S YOURS?", 300, dark=True, size=72)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, you can only eat food that's the same colour as your jumper.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.3, 'boom', .7))),
    dict(say="[n] Dad wears brown. [flat] He's had gravy for every meal since two thousand and nine.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.45, 'ding', .5))),
    dict(say="[n] Nan wears orange. Carrots. [up] She can see in the dark.", fn=s_nan, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.55, 'power_down', .5))),
    dict(say="[n] Mr Hale wears pink. [flat] Strawberry milkshake. Since nineteen ninety nine.", fn=s_hale, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[up] Me? I'm Jude. I'm ten. [flat] I've only got one jumper. My white school one.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.55, 'thud', .5))),
    dict(say="[n] So for ten years, I've had milk, rice and cauliflower. [flat] I'm very pale.", fn=s_white, music=.9, pad=.4, sfx=P((.02, 'whoosh', .3), (.6, 'sad_trombone', .4))),
    dict(say="[drama] But on Christmas Eve, Mum puts my jumper in the wash. [n] With Dad's red socks.", fn=s_wash, music=1.0, pad=.3, sfx=P((.02, 'riser', .4), (.55, 'boom', .6))),
    dict(say="[up] It comes out pink. I have my first ever milkshake. [flat] Mr Hale cries.", fn=s_pink, music=1.1, pad=.35, sfx=P((.02, 'ding', .5), (.3, 'cheer', .4), (.6, 'sad_trombone', .4))),
    dict(say="[n] Then Grandad's Christmas jumper goes in too. [drama] Now mine's every colour.", fn=s_rain, music=1.1, pad=.35, sfx=P((.02, 'whoosh', .4), (.45, 'boom', .7), (.5, 'cheer', .5))),
    dict(say="[up] Christmas dinner. I'm allowed all of it. [fast] Turkey. Gravy. Carrots. Pigs in blankets.", fn=s_dinner, music=1.1, pad=.3, sfx=P((.02, 'pop', .4), (.4, 'ding', .5), (.6, 'pop', .4), (.8, 'pop', .4))),
    dict(say="[n] The whole town comes to watch. [flat] Dad's never seen anyone have gravy and carrots.", fn=s_town, music=1.0, pad=.35, sfx=P((.02, 'cheer', .4), (.45, 'boom', .6))),
    dict(say="[drama] Then I try my first ever sprout.", fn=s_sprout, music=.5, pad=.4, sfx=P((.02, 'riser', .5),)),
    dict(say="[flat] I'd like my white jumper back, please.", fn=s_back, music=.6, pad=.4, sfx=P((.3, 'sad_trombone', .5),)),
    dict(say="[n] So I give it to Grandad. He's been green since nineteen sixty. [up] He's never been happier.", fn=s_gd, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.4, 'ding', .5), (.6, 'cheer', .5))),
    dict(say="[q] What colour's your jumper? [n] That's your tea now.", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
]
