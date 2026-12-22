"""Short 129 — 'In this town, whatever's under your pillow when you fall asleep, you wake up as it. Until breakfast.' Dad fell asleep on the TV remote: we lost him down the sofa for two days. Nan sleeps on her purse every night: Grandad spends her every morning. Mr Hale fell asleep on his marking: he woke up as a test, and he failed. Wren (10) never puts anything under her pillow: every morning she's just her. Christmas Eve Santa lands in the garden; Mum gives him a mince pie, he gets comfy on the sofa, head on a cushion, eyes shut. He wakes up as a cushion. Eleven o'clock, nine thousand presents, nobody's getting anything. Grandad sleeps on Santa's hat: he's a hat. The mayor sleeps on the sleigh: he's a sleigh, and it won't fly. So Wren puts Santa under her pillow. She wakes up with a beard: she's Santa, until breakfast. Four hundred chimneys, back in bed at six fifty-nine. At breakfast she's her again, Santa's Santa, Dad's still down the sofa. Tonight she's sleeping on a puppy. 'What would you put under yours?' ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE, classroom, class_env
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_, house
from v108 import tbl
from v123 import bed, dg
from v126 import sleigh, roofs, sack, room_bed, BEDN
from lib4 import SANTA

OUTFILE = 'Short 129 - Under Your Pillow.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1290; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'two days': '2 days', 'Nine thousand': '9,000', 'nine thousand': '9,000', 'Four hundred': '400', 'six fifty nine': '6:59', "eleven o'clock": '11:00', "Eleven o'clock": '11:00'}
HIGHLIGHT = ['pillow', 'remote', 'sofa', 'purse', 'spends', 'test', 'failed', 'wren', 'me', 'santa', 'cushion', 'hat', 'sleigh', 'fly', 'beard', 'breakfast', '9,000', '400', '6:59', 'puppy', 'yours', 'nobody', 'mince', 'pie']

WREN = dict(skin=SKIN, shirt=hexc('9a4fe0'), sleeve=hexc('9a4fe0'), stripe=hexc('ffd23a'), pants=hexc('2b3f6a'), hair=(hexc('c0601c'), 'long'), scale=.84, seed=1291)
WSAN = dict(SANTA, scale=.9, seed=1292)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GD = dict(GRANDAD); HALE0 = dict(HALE)
MAYOR = dict(skin=SKIN2, shirt=hexc('2a2a3a'), sleeve=hexc('2a2a3a'), tie=hexc('d42a2a'), pants=hexc('22222c'), hair=(hexc('6a6a6a'), 'flat'), seed=1293)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); L = 'look'; SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)

def face(m, s=1.0, mood='flat', t=0.0, glasses=None, tash=None):
    """cartoon eyes and mouth on the +z face at m (object things that used to be people)"""
    m = M(m, S(s)); bl = abs(math.sin(t * 1.3)) > .985; o = []
    for q in (-1, 1):
        o += [ball(M(m, T(q * .36, .2, 0), S(.5, .6 if not bl else .08, .2)), WHITE, .2), ball(M(m, T(q * .34, .16, .08), S(.24, .3 if not bl else .04, .1)), BLACK)]
        if mood in ('angry', 'sad'): o.append(box(M(m, T(q * .36, .62, .05), Rz(q * (-.35 if mood == 'angry' else .35)), S(.5, .1, .06)), BLACK))
    if glasses: o += [box(M(m, T(q * .36, .2, .1), S(.66, .7, .04)), glasses, 0, .2) for q in (-1, 1)] * 0 + [box(M(m, T(0, .48, .12), S(1.5, .08, .04)), glasses), box(M(m, T(0, -.08, .12), S(1.5, .08, .04)), glasses)] + [box(M(m, T(q * .72, .2, .12), S(.08, .64, .04)), glasses) for q in (-1, 1)]
    if tash: o.append(box(M(m, T(0, -.22, .08), S(.7, .14, .06)), tash, 0, .05))
    if mood == 'grin': o += [box(M(m, T(0, -.42, .04), S(.7, .12, .05)), BLACK), box(M(m, T(q * .38, -.34, .04), Rz(q * .6), S(.2, .1, .05)), BLACK)] if False else [ball(M(m, T(0, -.42, .04), S(.62, .3, .06)), hexc('5a1a1a')), box(M(m, T(0, -.32, .07), S(.56, .1, .05)), WHITE)]
    elif mood == 'shock': o.append(ball(M(m, T(0, -.45, .04), S(.36, .44, .06)), hexc('3a1010')))
    elif mood == 'sad': o.append(box(M(m, T(0, -.45, .04), Rz(0), S(.5, .1, .05)), BLACK))
    else: o.append(box(M(m, T(0, -.42, .04), S(.45, .1, .05)), BLACK))
    return o
def remote(m, s=1.0, t=0.0, mood='flat'):
    m = M(m, S(s)); o = [box(M(m, T(0, 0, 0), S(1.2, 3.6, .5)), hexc('2a2c34'), .02, .2), ball(M(m, T(0, 1.4, .26), S(.32, .32, .08)), hexc('e8303a'), .4)]
    o += [box(M(m, T(x, y, .26), S(.24, .18, .06)), hexc('9aa0ac'), .05, .04) for x in (-.3, 0, .3) for y in (-1.1, -1.45)]
    return o + face(M(m, T(0, .4, .27)), .62, mood, t, glasses=hexc('222222'))
def purse(h, t=0.0, mood='flat'):
    m = M(h, T(0, -1.2, .7), S(1.0)); p = hexc('ff7ab0')
    return [box(M(m, T(0, 0, 0), S(2.4, 1.7, .9)), p, .03, .3), box(M(m, T(0, .95, 0), S(2.0, .2, .95)), hexc('ffd23a'), .3, .05), ball(M(m, T(-.25, 1.15, 0), S(.22)), hexc('ffd23a'), .3), ball(M(m, T(.25, 1.15, 0), S(.22)), hexc('ffd23a'), .3)] + face(M(m, T(0, -.05, .46)), .85, mood, t, glasses=hexc('8a6a2a'))
def test(m, s=1.0, t=0.0, mood='sad'):
    m = M(m, S(s)); o = [box(M(m, S(2.4, 3.2, .08)), hexc('f6f4ee'), .2, .02)] + [box(M(m, T(.15, .9 - i * .42, .05), S(1.6 if i % 2 else 1.2, .08, .02)), hexc('5a6a9a'), 0, 0) for i in range(2)]
    return o + face(M(m, T(0, -.7, .06)), .75, mood, t, glasses=hexc('222222'))
def cushion(m, s=1.0, t=0.0, mood='flat', santa=True):
    m = M(m, S(s)); r = hexc('d42a2a'); o = [box(M(m, S(2.6, 2.2, 1.0)), r, .03, .45)]
    if santa: o += [ball(M(m, T(0, -.55, .45), S(1.6, .9, .4)), WHITE, .12), cyl(M(m, T(0, 1.2, 0), S(1.35, .3, .7)), WHITE, .12), box(M(m, T(.3, 1.75, 0), Rz(-.5), S(1.2, .9, .6)), r, .03, .3), ball(M(m, T(.9, 2.05, 0), S(.4)), WHITE, .12)]
    return o + face(M(m, T(0, .25, .52)), .7, mood, t)
def shat(m, s=1.0, t=0.0, mood='flat'):
    m = M(m, S(s)); r = hexc('d42a2a'); return [cyl(M(m, T(0, .3, 0), S(2.4, .6, 2.4)), WHITE, .12), cyl(M(m, T(0, 1.3, 0), S(1.9, 1.6, 1.9)), r, .03), cyl(M(m, T(.2, 2.6, 0), Rz(-.3), S(1.2, 1.4, 1.2)), r, .03), ball(M(m, T(.9, 3.3, 0), S(.6)), WHITE, .12)] + face(M(m, T(0, 1.2, .97)), .8, mood, t, glasses=hexc('5a4a2a'), tash=hexc('e0e0e0'))
def pie(h): return [cyl(M(h, T(0, -.3, .3), S(.7, .3, .7)), hexc('d8a050'), .05), cyl(M(h, T(0, -.12, .3), S(.5, .08, .5)), hexc('6a2a1a'), .05)]
def garden(t, night=True):
    return ground(hexc('e8eef6')) + house(0, -6, 11, 7.2, 'a85a48', lit=night) + house(-13, -9, 6, 6, '6b7a8f', lit=night) + house(13, -9, 6, 6, 'a3866a', lit=night) + stars(90, 180, t=t) + snow(t, (0, 0, 0), 14, 18)
def pillow_lift(t, lift, x=0, z=.8): # pillow raised to show what's under it
    return [box(M(T(x, 1.75 + .9 * lift, z - 1.75 * 1.25), Rx(-.5 * lift), S(2.6, .55, 1.4)), hexc('f6f2ff'), 0, .2)]

def s_hook(t, d, G):
    sg = t / d; b = sg > .5; lift = ease((sg - .2) / .3)
    items = room_bed(t) + [box(M(T(0, 2.2, 1.8), S(3.4, .7, 3.4)), hexc('e0564a'), 0, .25)] + pillow_lift(t, lift)
    items += [box(M(T(0, 1.95, -1.0), S(2.0, .2, 1.0)), hexc('ffd23a'), .3, .05)] + ([ball(M(T(0, 2.4, -1.0), S(.5)), (1, .95, .6), .9)] if lift > .5 else [])
    return dict(items=items, cam=cam((0, 7.6, 9.6), (0, 2.6, -.2), 44), env=BEDN(t), ov=[st('YOU BECOME IT', t, d * .5, size=124, y=280)] if b else [tag("WHAT'S UNDER YOUR PILLOW?", 260, dark=True, size=58)], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = lounge_(t) + couch(0, .4, hexc('3f6fb5')) + remote(M(T(-.3 + .1 * math.sin(t * 3), 2.6, 1.6), Rz(.35), Rx(-.15)), .85, t, 'shock')
        return dict(items=items, cam=cam((0, 4.8, 12), (0, 2.4, 0), 36), env=cosy(t), ov=[tag('THIS IS DAD', 250, size=84)], cap_y=1600)
    items = lounge_(t) + couch(0, .4, hexc('3f6fb5')) + character(M(T(-1.8, 0, 2.6), Ry(.3)), MUM0, dict(mouth='flat', eyes=L, larm=(1.4, .4), rarm=(1.6, .1), lean=.4, hpitch=.3), t) + remote(M(T(.9, 1.6, 1.1), Rz(.3), Rx(-.4)), .7, t, 'sad')
    return dict(items=items, cam=fc(2.6, 1.2, sg, 40, 36, 7.4, .12), env=cosy(t), ov=[tag('LOST: 2 DAYS', 250, size=84)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .45
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + [(q, M(T(0, 0, 0), m), c, e, bb) for q, m, c, e, bb in shopfront(1.5, -7, hexc('5f8a6a'), hexc('d42a5a'))]
    items += character(M(T(-1.4, 0, .8), Ry(.3)), GD, dict(mouth='grin', eyes='happy' if b else L, larm=(.1, .05), rarm=(1.45, .2), rprop=lambda h: purse(h, t, 'sad' if b else 'flat'), walk=.6 if not b else 0), t)
    if b: items += [box(M(T(1.2, 1.5 + i * .55, 1.6), Ry(.3 * i), S(1.6, .5, 1.2)), hexc(('e8303a', '2f7de0', 'ffd23a', '4ad06a')[i % 4]), .05, .08) for i in range(int(min(4, (sg - .45) / .1)) + 1)]
    return dict(items=items, cam=fc(2.6, .8, sg, 40, 36, 6.8, .12), env=day_env(), ov=[tag('THIS IS NAN', 250, size=84)], cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; b = sg > .62
    items = classroom(t) + [box(M(T(0, 2.3, 1.2), S(4.4, .25, 2.6)), hexc('b98a5a'), 0, .04)] + [box(M(T(q * 2, 1.15, 1.2), S(.3, 2.3, .3)), hexc('8a6a4a')) for q in (-1, 1)]
    items += test(M(T(0, 4.0, 1.4), Rx(-.15), Rz(.04 * math.sin(t * 3))), 1.15, t, 'sad' if b else 'flat')
    return dict(items=items, cam=cam((0, 4.6, 9.5), (0, 3.9, 1.2), 36), env=class_env(t), ov=[tag('THIS IS MR HALE', 250, size=80)] + ([st('F', t, d * .62, size=220, y=1000, rot=-8)] if b else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = room_bed(t) + character(M(T(0, 2.0, -1.6)), WREN, dict(SIT, mouth='smile' if not b else 'flat', eyes=L, larm=(.1, .05), rarm=(1.6 + .3 * math.sin(t * 8), .3) if sg < .3 else (.75, -.1), hroll=0), t) + [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)]
    return dict(items=items, cam=cam((0, 6.4, lerp(13, 11.5, ease(sg))), (0, 4.2, -.8), 40), env=env(kenv()), ov=[tag('WREN, 10', 250, size=84)] if sg < .5 else [tag('UNDER MY PILLOW: NOTHING', 250, size=64)], cap_y=1600)
def s_land(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        k = ease(min(1, sg / .42)); items = garden(t) + sleigh(M(T(lerp(-16, -3.5, k), lerp(9, 0, k), 2.0), Rz(.25 * (1 - k))), t, lambda m: character(M(m, T(-.5, .9, 0), Ry(.6)), SANTA, dict(DOWN, mouth='grin', eyes='happy'), t), n=1)
        return dict(items=items, cam=cam((-2.0, 6.5, 24), (-2.0, 4.6, 0), 46), env=nt(), ov=[tag('CHRISTMAS EVE', 250, size=80)], cap_y=1600, shake=.1 if .4 < sg < .46 else 0)
    items = lounge_(t) + couch(1.0, -.3, hexc('3f6fb5')) + character(M(T(1.0, 1.95, -.1)), SANTA, dict(SIT, mouth='grin', eyes='happy', larm=(.4, .1), rarm=(.4, .1)), t) + character(M(T(-2.2, 0, 1.4), Ry(.5)), MUM0, dict(mouth='smile', eyes=L, larm=(.1, .05), rarm=(1.3, .3), rprop=pie, hyaw=.3), t)
    return dict(items=items, cam=fc(3.2, .6, sg, 41, 38, 7.6, .12), env=cosy(t), ov=[tag('1 MINCE PIE', 250, size=84)], cap_y=1600)
def s_comfy(t, d, G):
    sg = t / d; sl = sg > .55
    items = lounge_(t) + couch(0, -.3, hexc('3f6fb5')) + cushion(M(T(2.1, 2.6, -.1), Rz(-.25)), .75, t, 'flat', santa=False) + character(M(T(-.1, 1.95, .1), Rz(-.7 * ease((sg - .2) / .35)), T(.6, 0, 0)), SANTA, dict(SIT, mouth='smile' if not sl else 'flat', eyes='happy' if not sl else 'closed', larm=(.3, .1), rarm=(.3, .1)), t)
    return dict(items=items, cam=fc(2.6, .8, sg, 40, 36, 7.0, .12), env=cosy(t), ov=[(ui.label_tag('Z z z', bg=(20, 20, 30), fg=(255, 255, 255), size=90), 540, 300)] if sl else [], cap_y=1600)
def s_cushion(t, d, G):
    sg = t / d; b = sg > .35
    items = lounge_(t) + couch(0, -.3, hexc('3f6fb5')) + cushion(M(T(0, 2.9, .2), Rz(.05 * math.sin(t * 3))), 1.05, t, 'shock' if b else 'flat')
    return dict(items=items, cam=cam((0, 4.0, 9), (0, 3.2, 0), 38), env=cosy(t), ov=[st('SANTA', t, d * .35, size=150, y=280)] if b else [], cap_y=1600, shake=.08 if .35 < sg < .42 else 0)
def s_panic(t, d, G):
    sg = t / d
    sh = lambda i: dict(mouth='open' if abs(math.sin(t * 9 + i * 2)) > .4 else 'shock', eyes='wide', larm=(2.4 + .4 * math.sin(t * 9 + i), .3), rarm=(2.4 - .4 * math.sin(t * 9 + i), .3), jump=.3 * abs(math.sin(t * 8 + i)))
    items = snowy_street(t, night=True, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=True)] + snow(t, (0, 0, 0), 16, 18)
    for i, (x, z, s) in enumerate(((-3.0, .4, DAD0), (3.0, .4, NAN0), (-1.5, -2.4, folk(2)), (1.5, -2.4, MUM0), (-4.6, -2.6, folk(5)), (4.6, -2.6, folk(3)))): items += character(M(T(x, 0, z), Ry(-.06 * x)), s, sh(i), t)
    items += sack(M(T(0, 0, 1.4)), .9)
    return dict(items=items, cam=fc(3.4, .4, sg, 42, 39, 8.2, .12), env=nt(), ov=[(ui.label_tag('23:00', bg=(20, 20, 30), fg=(255, 90, 60), size=120), 540, 260)] + ([st('9,000 PRESENTS', t, d * .3, size=96, y=420)] if sg > .3 else []), cap_y=1600, shake=.04)
def s_tries(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        k = sg / .5; items = room_bed(t, z=.8) + [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)]
        items += shat(M(T(0, 1.9, -1.4)), .95, t, 'shock') if k > .45 else character(M(T(0, 2.0, -1.6)), GD, dict(SIT, mouth='smile', eyes='closed', larm=(.75, -.1), rarm=(.75, -.1)), t)
        return dict(items=items, cam=cam((0, 6.4, 12), (0, 3.9, -.8), 40), env=BEDN(t), ov=[tag('GRANDAD', 250, size=90)] + ([st('HAT', t, d * .5 * .45, size=150, y=420)] if k > .45 else []), cap_y=1600)
    k = (sg - .5) / .5
    items = garden(t) + sleigh(M(T(-3.0, .1, 1.5)), t, n=1) + face(M(T(-3.0, 1.75, 3.14)), 1.5, 'sad', t, glasses=None, tash=hexc('6a6a6a')) + [box(M(T(-3.0, 1.1, 3.14), S(.35, .9, .05)), hexc('d42a2a'), .1, .02)]
    return dict(items=items, cam=cam((-2.6, 5.0, 16), (-2.4, 2.8, 0), 42), env=nt(), ov=[tag('THE MAYOR', 250, size=90)] + ([st("WON'T FLY", t, d * .78, size=120, y=420)] if sg > .78 else []), cap_y=1600)
def s_idea(t, d, G):
    sg = t / d; b = sg > .45
    items = room_bed(t) + [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)]
    if not b: items += character(M(T(-2.3, 0, 2.4), Ry(.5)), WREN, dict(mouth='flat', eyes=L, larm=(1.3, -.4), rarm=(1.3, -.4), hyaw=.1), t) + cushion(M(T(-1.4, 3.0, 3.6), Ry(.5)), .6, t, 'flat')
    else: items += pillow_lift(t, 1 - ease((sg - .6) / .3)) + (cushion(M(T(0, 2.25, -1.2), Rx(-1.3)), .55, t, 'shock') if sg < .85 else []) + character(M(T(-2.3, 0, 1.4), Ry(.7)), WREN, dict(mouth='grin', eyes=L, larm=(1.0, .1), rarm=(1.0, .1), lean=.3), t)
    return dict(items=items, cam=cam((-1.2, 6.8, 14.5), (-1.0, 3.6, 0), 42), env=BEDN(t), ov=[], cap_y=1600)
def s_beard(t, d, G):
    sg = t / d; b = sg > .45
    items = room_bed(t) + [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)]
    if not b: items += character(M(T(0, 2.0, -1.6)), WSAN, dict(SIT, mouth='shock', eyes='wide', larm=(1.6, -.6), rarm=(1.6, -.6)), t)
    else: items = room_bed(t) + character(M(T(0, 0, 2.6)), WSAN, dict(mouth='grin', eyes='happy', larm=(2.6, .3), rarm=(2.6, .3), jump=.4 * abs(math.sin(t * 6))), t)
    return dict(items=items, cam=cam((0, 6.0, 12.5), (0, 4.4, 0), 40) if not b else fc(1.8, 2.6, sg, 40, 36, 7.2), env=BEDN(t) if not b else env(kenv()), ov=[st("I'M SANTA", t, d * .45, size=130, y=280)] if b else [], cap_y=1600)
def s_fly(t, d, G):
    sg = t / d; n = min(3, int(sg * 4))
    def ride(m): return character(M(m, T(0, 1.1, .4), Ry(.4)), WSAN, dict(mouth='grin', eyes='happy', larm=(.4, .1), rarm=(2.4, .3)), t) + sack(M(m, T(-2.0, 1.3, 0)), .5)
    items = stars(120, 180, t=t) + roofs(t, 15, -9.5, -13) + sleigh(M(T(-2.0, 2.6 + .3 * math.sin(t * 3), 0), Rz(.05 * math.sin(t * 2))), t, ride, n=1)
    c = cam((lerp(1.0, .2, sg), 5.8, lerp(17, 15, sg)), (-.7, 5.2, 0), 47)
    return dict(items=items, cam=c, env=nt(), ov=[(ui.label_tag('CHIMNEYS: %d' % int(min(400, 400 * sg / .55)), bg=(20, 20, 30), fg=(120, 255, 120), size=84), 540, 260)] if sg < .62 else [(ui.label_tag('06:59', bg=(20, 20, 30), fg=(255, 90, 60), size=130), 540, 260)], cap_y=1600)
def s_brekkie(t, d, G):
    sg = t / d; b = sg > .64; Z = 3.4
    if not b:
        bowl = lambda x: [cyl(M(T(x, 2.55, Z - .5), S(1.0, .4, 1.0)), WHITE, .1), cyl(M(T(x, 2.75, Z - .5), S(.85, .05, .85)), hexc('e8c060'), .05)]
        items = kitchen(t) + tbl(Z) + bowl(-1.5) + bowl(1.5) + character(M(T(-1.6, .8, Z - 2.3), Ry(.25)), WREN, dict(mouth='grin', eyes=L, larm=(.1, .05), rarm=(1.2, .4), hyaw=.4), t) + character(M(T(1.8, .8, Z - 2.4), Ry(-.25)), SANTA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.2, .3)), t)
        return dict(items=items, cam=fc(3.0, Z - 1, sg, 41, 38, 7.8, .14), env=kenv(), ov=[(ui.label_tag('07:00', bg=(20, 20, 30), fg=(255, 210, 60), size=110), 540, 260)], cap_y=1600)
    items = lounge_(t) + couch(0, .4, hexc('3f6fb5')) + remote(M(T(.4, 2.05, 1.0), Rz(.1), Rx(-.3)), .55, t, 'sad') + [box(M(T(-1.1, 2.3, 1.2), S(2.2, .6, 1.6)), hexc('3f6fb5'), 0, .2)]
    return dict(items=items, cam=cam((0, 4.0, 8.5), (0, 2.6, 0), 36), env=cosy(t), ov=[tag('STILL DAD', 250, size=90)], cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    items = room_bed(t) + [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)] + character(M(T(.9, 2.0, -1.4)), WREN, dict(SIT, mouth='grin' if sg < .45 else 'open', talk=1 if sg > .45 else 0, eyes=L, larm=(.75, -.1), rarm=(.75, -.1)), t)
    o, _ = dg(M(T(-.9, 2.3, -1.3), Ry(.2)), t, c=hexc('e0b070'), dk=hexc('8a5a2a'), mz=hexc('f6e6c8'), sit=True, s=.9, happy=True); items += o
    return dict(items=items, cam=cam((0, 6.4, 12), (0, 4.0, -.8), 40), env=BEDN(t), ov=[tag('TONIGHT: PUPPY', 250, size=84)] if sg < .45 else [tag("WHAT'S UNDER YOURS?", 260, dark=True, size=64)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whatever's under your pillow when you fall asleep, [flat] you wake up as it.", fn=s_hook, music=1.0, pad=.45, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .8))),
    dict(say="[n] Dad fell asleep on the TV remote. [flat] We lost him down the sofa for two days.", fn=s_dad, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.5, 'whoosh', .4))),
    dict(say="[n] Nan sleeps on her purse every night. [flat] Grandad spends her every morning.", fn=s_nan, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.5, 'cash', .7), (.7, 'cash', .5))),
    dict(say="[n] Mr Hale fell asleep on his marking. He woke up as a test. [flat] He failed.", fn=s_hale, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.62, 'buzz', .7))),
    dict(say="[up] Me? I'm Wren. I'm ten. [n] I never put anything under my pillow. [flat] Every morning, I'm just me.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.55, 'ding', .4))),
    dict(say="[drama] But on Christmas Eve, Santa lands in our garden. [n] Mum gives him a mince pie.", fn=s_land, music=.6, pad=.35, sfx=P((.02, 'whoosh', .6), (.4, 'thud', .9), (.5, 'door', .5))),
    dict(say="[n] He gets comfy. Head on a cushion. [flat] Eyes shut.", fn=s_comfy, music=.4, pad=.5, sfx=P((.55, 'huss', .4),)),
    dict(say="[drama] He wakes up, as a cushion.", fn=s_cushion, music=.2, pad=.7, sfx=P((.35, 'boom', 1.0),)),
    dict(say="[fast] It's eleven o'clock. Nine thousand presents. [n] Nobody's getting anything.", fn=s_panic, music=1.0, pad=.35, sfx=P((.02, 'riser', .4), (.3, 'boom', .6))),
    dict(say="[n] Grandad sleeps on Santa's hat. [flat] He's a hat. [n] The mayor sleeps on the sleigh. [flat] He's a sleigh. It won't fly.", fn=s_tries, music=.9, pad=.4, sfx=P((.22, 'pop', .6), (.5, 'whoosh', .4), (.78, 'sad_trombone', .5))),
    dict(say="[n] So I look at the cushion. [drama] And I put Santa under my pillow.", fn=s_idea, music=.5, pad=.5, sfx=P((.45, 'whoosh', .5), (.85, 'thud', .5))),
    dict(say="[up] I wake up with a beard. [hype] I'm Santa! Until breakfast.", fn=s_beard, music=1.1, pad=.35, sfx=P((.02, 'riser', .4), (.45, 'boom', .8), (.5, 'cheer', .4))),
    dict(say="[fast] Four hundred chimneys. Nine thousand presents. [n] Back in bed at six fifty nine.", fn=s_fly, music=1.2, pad=.35, sfx=P((.02, 'whoosh', .7), (.3, 'ding', .4), (.62, 'snap', .6))),
    dict(say="[n] At breakfast, I'm me again. [up] Santa's Santa. [flat] Dad's still down the sofa.", fn=s_brekkie, music=1.0, pad=.45, sfx=P((.02, 'ding', .5), (.64, 'pop', .5))),
    dict(say="[n] Tonight, I'm sleeping on a puppy. [q] What would you put under yours?", fn=s_end, music=1.0, pad=1.1, sfx=P((.02, 'pop', .5), (.45, 'ding', .4))),
]
