"""Short 167 — '$54 lobster salad' trend (the viral overpriced Ivy salad: parodies of a posh menu with silly prices), Boxing Day leftovers edition: my little brother turns the kitchen into a posh restaurant. Tonight's special: the fifty four pound salad (one leaf, from under the turkey). Dad's turkey sandwich, fifty four pounds (mostly stuffing); Nan's gravy (it's a jelly now, eating it with a fork); Grandad's cheese board (one Babybel, he's thrilled). YOU CHOOSE dessert: A the trifle (in the fridge since Christmas Eve: it moved) / B the mystery tub at the back of the fridge (Nan says soup; it's the pudding from 2019, still on fire). Mum brings the bill: two hundred and sixteen pounds. Dad can't pay, so now he works here: 'Go on, Dad,' loops into 'Welcome to Boxing Day at our house.' ~32s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v145 import fc
from v164 import kitchen_tbl
from v159 import sandwich
from v163 import turkey, pudding
from lib4 import bowtie

OUTFILE = 'Short 167 - Boxing Day 54 Pound Salad.mp4'
HOOK = None
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1670; HANDHELD = True; GRADE = True
CAP_FIX = {'fifty four pound salad.': '£54 salad.', 'Fifty four pounds.': '£54.', 'twenty nineteen.': '2019.', 'Two hundred and sixteen pounds.': '£216.', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['boxing', 'day', '£54', 'salad.', 'leaf.', 'turkey.', 'sandwich.', 'stuffing.', 'gravy.', 'jelly', 'fork.', 'cheese', 'babybel.', 'thrilled.', 'trifle.', 'moved.',
             'tub.', 'soup.', 'pudding', '2019.', 'fire.', 'bill.', '£216.', 'works', 'dad.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None, shirt=hexc('8a6a4a'), sleeve=hexc('8a6a4a'))
BRO = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, pants=hexc('1e1e24'), hair=(hexc('3a2414'), 'flat'), head_extra=bowtie, scale=.7, seed=1671)
DADW = dict(DAD0, shirt=WHITE, sleeve=WHITE, head_extra=bowtie)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.3)
GOLD = (230, 180, 40); RED = (212, 42, 42); BLUE = (40, 120, 220); GREEN = (40, 150, 80)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def price(t, t0, y=440, txt='£54'): return st(txt, t, t0, size=150, y=y, rot=3, bg=GOLD)

# ---------- props ----------
def plate(x, y, z, s=1.0): return [cyl(M(T(x, y, z), S(1.5 * s, .1, 1.5 * s)), WHITE, .2)]
def leaf(x, y, z): return [ball(M(T(x, y + .1, z), Ry(.6), S(.55, .06, .3)), hexc('5fae3a'), .2)]
def plate_hand(h): return [cyl(M(h, T(0, -.15, .7), S(1.4, .08, 1.4)), WHITE, .2), ball(M(h, T(0, -.05, .7), Ry(.6), S(.5, .06, .28)), hexc('5fae3a'), .2)]
def jelly(x, y, z, t): w = 1 + .08 * math.sin(t * 18); return plate(x, y, z) + [box(M(T(x, y + .45, z), S(.9 * w, .8 / w, .9 * w)), hexc('6a3a18'), .6, .12)]
def fork(h): return [box(M(h, T(0, -.1, .5), Rx(-.6), S(.08, .08, .9)), hexc('c0c4cc'), .6, 0)]
def babybel(x, y, z): return plate(x, y, z) + [cyl(M(T(x, y + .22, z), S(.45, .3, .45)), hexc('d42a2a'), .5)]
def trifle(x, y, z, s=1.0):
    o = [cyl(M(T(x, y + .5 * s, z), S(1.0 * s, 1.0 * s, 1.0 * s)), (.85, .9, 1.0), .7)]
    for k, c in enumerate(('d8423a', 'f2e2b0', 'f8f4ec')): o += [cyl(M(T(x, y + (.25 + .32 * k) * s, z), S(.92 * s, .3 * s, .92 * s)), hexc(c), .2)]
    return o + [ball(M(T(x, y + 1.05 * s, z), S(.25 * s)), hexc('d42a2a'), .5)]
def tub(x, y, z, t, fire=False):
    o = [box(M(T(x, y + .45, z), S(1.3, .9, 1.0)), hexc('f0f0f0'), .3, .1), box(M(T(x, y + .45, z + .51), S(.8, .4, .02)), hexc('f0e070'), 0, 0)]
    if fire: o += pudding(x, y + .9, z, .45) + [ball(M(T(x + .3 * math.sin(i * 2.1), y + 2.2 + .25 * abs(math.sin(t * 9 + i)) + .2 * i, z), S(.5 - .1 * i)), (1, .5 + .1 * i, .1), 1.0) for i in range(4)]
    return o
def tcam(x, dz, sg, back=8.5, fov=36): return cam((x, 7.4, dz + back - 1.5 * ease(sg)), (x, 5.2, dz), fov)
def table(t): return lounge(t) + kitchen_tbl()
def diner(x, sty, pose, t, z=2.0): return character(M(T(x, 0, z)), sty, dict(SIT, **pose), t)
def bill_hand(h): return [box(M(h, T(0, -.9, .5), S(.9, 1.9, .04)), WHITE, 0, .01), box(M(h, T(0, -1.6, .53), S(.6, .14, .02)), hexc('d42a2a'), 0, 0)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = table(t) + character(M(T(0, 0, 5.4)), BRO, P_(mouth='grin', eyes='happy', larm=(1.5, .3), lprop=plate_hand), t)
    ov = [st('WELCOME TO', t, .02, size=90, y=280, rot=-3, bg=BLUE), st('BOXING DAY', t, .1, size=120, y=410, rot=2, bg=RED)] + ([price(t, d * .6, 560, '£54 SALAD')] if sg > .6 else [])
    return dict(items=items, cam=fc(1.4, 5.4, sg, 40, 34, 3.4, .1), env=lenv(), ov=ov, cap_y=1600)
def s_leaf(t, d, G):
    sg = t / d; items = table(t) + plate(0, 3.05, 4.2) + leaf(0, 3.1, 4.2)
    return dict(items=items, cam=frame_cam([(-.8, 3.05, 4.2), (.8, 3.05, 4.2)], (0, .6, 1), fov=lerp(36, 28, ease(sg)), margin=1.2, height=.8), env=lenv(), ov=[st('ONE LEAF', t, .05, size=130, y=300, bg=GREEN)] + ([tag('FROM UNDER THE TURKEY', 450, size=70)] if sg > .45 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = table(t) + diner(0, DAD0, P_(mouth='flat', eyes='open', rarm=(1.3, .2), rprop=sandwich), t)
    return dict(items=items, cam=tcam(0, 2.0, sg, 15), env=lenv(), ov=[tag('TURKEY SANDWICH', 300, size=86), price(t, .15)] + ([st('MOSTLY STUFFING', t, d * .55, size=84, y=600, bg=(120, 70, 30))] if sg > .55 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = table(t) + jelly(1.5, 3.05, 3.9, t) + diner(0, NAN0, P_(mouth='smile', eyes='happy', rarm=(1.2, .1), rprop=fork), t)
    return dict(items=items, cam=tcam(0, 2.0, sg, 15), env=lenv(), ov=[tag("NAN'S GRAVY", 300, size=90), price(t, .1)] + ([st("IT'S A JELLY NOW", t, d * .45, size=84, y=600, bg=(120, 70, 30))] if sg > .45 else []), cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; items = table(t) + babybel(1.4, 3.05, 3.9) + diner(0, GRAN, P_(mouth='grin', eyes='happy', larm=(1.6, .4), rarm=(1.6, .4) if sg > .5 else (.1, .05)), t)
    return dict(items=items, cam=tcam(0, 2.0, sg, 15), env=lenv(), ov=[tag('CHEESE BOARD', 300, size=90), price(t, .1)] + ([st('ONE BABYBEL', t, d * .45, size=96, y=600, bg=RED)] if sg > .45 else []), cap_y=1600)
def s_choice(t, d, G):
    items = table(t) + character(M(T(0, 0, 5.4)), BRO, P_(mouth='grin', eyes='happy', larm=(1.3, .3), rarm=(1.3, .3)), t)
    return dict(items=items, cam=fc(1.4, 5.4, 0, 40, 40, 3.2), env=lenv(), ov=[C.choice_ov(t, d, 'Dessert?', 'The trifle', 'The mystery tub', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; x = lerp(-1.0, 3.6, ease(max(0, (sg - .45) / .55)))
    items = table(t) + trifle(x, 3.05, 3.8, 1.1) + diner(-2.0, DAD0, P_(mouth='shock', eyes='wide', hyaw=-.4 if sg > .45 else 0), t) + diner(1.4, NAN0, P_(mouth='shock', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)) if sg > .45 else P_(mouth='smile'), t)
    return dict(items=items, cam=tcam(.6, 2.0, sg, 19), env=lenv(), ov=[C.banner_ov(t, 'A', 'The trifle', y=140), tag('FRIDGE SINCE XMAS EVE', 440, size=64)] + ([st('IT MOVED', t, d * .55, size=130, y=590, bg=RED)] if sg > .55 else []), cap_y=1600, shake=.06 if sg > .5 else 0)
def s_B(t, d, G):
    sg = t / d; f = sg > .5
    items = table(t) + tub(0, 3.05, 3.8, t, fire=f) + diner(-2.0, NAN0, P_(mouth='smile' if not f else 'shock', eyes='happy' if not f else 'wide'), t) + diner(2.0, GRAN, P_(mouth='flat' if not f else 'shock', eyes='open' if not f else 'wide'), t)
    ov = [C.banner_ov(t, 'B', 'The mystery tub', y=140)] + ([tag("NAN: IT'S SOUP", 440, size=80)] if not f else [st('PUDDING FROM 2019', t, d * .5, size=76, y=440, bg=(90, 50, 30)), st('STILL ON FIRE', t, d * .7, size=96, y=590, bg=RED)] if sg > .7 else [st('PUDDING FROM 2019', t, d * .5, size=76, y=440, bg=(90, 50, 30))])
    return dict(items=items, cam=tcam(0, 2.0, sg, 19), env=lenv(), ov=ov, cap_y=1600, flash=.3 if abs(sg - .5) < .03 else 0, flash_col=(1, .6, .2))
def s_bill(t, d, G):
    sg = t / d; items = table(t) + character(M(T(2.0, 0, 5.0), Ry(-.5)), MUM0, P_(mouth='smile', eyes='happy', rarm=(1.5, .2), rprop=bill_hand), t) + diner(-1.4, DAD0, P_(mouth='shock' if sg > .45 else 'flat', eyes='wide'), t)
    return dict(items=items, cam=frame_cam([(-2.2, 0, 2.0), (2.8, 0, 5.0)], (0, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.05, height=5.0), env=lenv(), ov=[tag('THE BILL', 300, size=100)] + ([price(t, d * .45, 450, '£216')] if sg > .45 else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; items = table(t) + character(M(T(0, 0, 5.4)), DADW, P_(mouth='flat', eyes='tired', larm=(1.5, .3), lprop=plate_hand), t)
    return dict(items=items, cam=fc(1.4, 5.4, sg, 40, 33, 4.4, .1), env=lenv(), ov=[tag('NOW DAD WORKS HERE', 300, size=80)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[up] Welcome to Boxing Day at our house. [n] Tonight's special: the fifty four pound salad.", fn=s_hook, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.6, 'cash', .5))),
    dict(say="[flat] It's one leaf. From under the turkey.", fn=s_leaf, music=.7, pad=.1, sfx=P((.05, 'ding', .4),)),
    dict(say="[n] Dad's turkey sandwich. Fifty four pounds. [flat] Mostly stuffing.", fn=s_dad, music=1.0, pad=.1, sfx=P((.2, 'cash', .5), (.6, 'scratch', .4))),
    dict(say="[n] Nan's gravy. [flat] It's a jelly now. She's using a fork.", fn=s_nan, music=1.0, pad=.1, sfx=P((.1, 'cash', .5), (.5, 'pop', .4))),
    dict(say="[n] Grandad's cheese board. [up] One Babybel. He's thrilled.", fn=s_gran, music=1.0, pad=.15, sfx=P((.1, 'cash', .5), (.5, 'cheer', .3))),
    dict(say="[n] You choose dessert. A, the trifle. B, the mystery tub. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A. It's been in the fridge since Christmas Eve. [drama] It moved.", fn=s_A, music=1.0, pad=.1, sfx=P((.5, 'whoosh', .5), (.6, 'boom', .4))),
    dict(say="[n] B. Nan says it's soup. [drama] It's the pudding from twenty nineteen. Still on fire.", fn=s_B, music=1.0, pad=.1, sfx=P((.5, 'boom', .5), (.72, 'huss', .4))),
    dict(say="[n] Then Mum brings the bill. [drama] Two hundred and sixteen pounds.", fn=s_bill, music=.8, pad=.1, sfx=P((.45, 'cash', .6), (.6, 'sad_trombone', .3))),
    dict(say="[flat] Dad can't pay. So now he works here. [fast] Go on, Dad.", fn=s_loop, music=1.0, pad=.0, sfx=P((.6, 'ding', .4),)),
]
