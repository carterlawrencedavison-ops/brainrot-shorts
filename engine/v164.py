"""Short 164 — 'What's your wish for 2027?' trend (on-screen question, then a beat-drop cut to the dream), family Christmas night edition, dream vs real life. Dad: a sports car (real life: the one from his cracker). Nan: to be famous (real life: famous at bingo). Grandad: a beach holiday (real life: a paddling pool, in the snow). YOU CHOOSE my wish: A Christmas every day (Mum's cooked three hundred turkeys, she's not happy) / B no more school (so Mr Hale moved in: maths at breakfast). Mum's wish: everyone in bed by six. It's 5:59. 'So, quick,' loops into 'What's your wish for 2027?' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v145 import fc
from v163 import turkey

OUTFILE = 'Short 164 - Whats Your Wish For 2027.mp4'
HOOK = None
MUSIC = 'party'; BPM = 124; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1640; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty twenty seven?': '2027?', 'three hundred turkeys.': '300 turkeys.', 'by six.': 'by 6.', "five fifty nine.": '5:59.', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['wish', '2027?', 'sports', 'car.', 'cracker.', 'famous.', 'bingo.', 'beach', 'holiday.', 'paddling', 'snow.', 'christmas', 'day.', 'turkeys.', 'school.', 'hale', 'breakfast.', 'bed', '5:59.', 'quick,']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None, shirt=hexc('5a6a8a'), sleeve=hexc('5a6a8a'))
ME = dict(skin=SKIN, shirt=hexc('2bb5a5'), sleeve=hexc('2bb5a5'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('d9a441'), 'spiky'), scale=.8, seed=1641)
SHADES = lambda hd: [box(M(hd, T(q * .38, .15, .74), S(.6, .34, .06)), BLACK, .3, .05) for q in (-1, 1)] + [box(M(hd, T(0, .22, .74), S(1.4, .08, .06)), BLACK)]
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
GOLD = (255, 205, 60); BLUE = (40, 120, 220)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def denv(): return env(DAY, sky_top=(.95, .55, .75), sky_bot=(1.0, .85, .55), sun_col=(1.1, .95, .8), fog=(1.0, .85, .7), shadow_center=(0, 2, 0), shadow_size=30)
def dream(): return (ui.stamp('THE DREAM', bg=(255, 90, 170), size=70, rot=-3), 540, 300)
def real(t): return st('REAL LIFE', t, 0, bg=(20, 20, 30), size=76, y=300, rot=-3)

# ---------- props ----------
def cash(t, n=24):
    r = random.Random(2); o = []
    for i in range(n):
        x = r.uniform(-7, 7); z = r.uniform(-3, 4); y = 12 - ((t * r.uniform(2, 4) + r.uniform(0, 12)) % 12)
        o.append(box(M(T(x, y, z), Ry(t * 2 + i), Rx(.6 * math.sin(t * 3 + i)), S(1.0, .04, .5)), hexc('5aa83e'), .1, .02))
    return o
def sports(x, z, t, s=1.0):
    m = M(T(x, 0, z), Ry(1.57), S(s)); red = hexc('e0202a')
    o = [box(M(m, T(0, .9, 0), S(3.6, .9, 7.6)), red, .5, .4), box(M(m, T(0, 1.5, -.6), S(3.2, .7, 2.6)), red, .5, .3), box(M(m, T(0, 1.6, .9), Rx(-.5), S(3.0, .05, 1.2)), hexc('a8d8ff'), .6, 0)]
    o += [box(M(m, T(0, 1.9, -3.5), S(3.6, .12, .8)), BLACK, .3, .05)] + [box(M(m, T(q * 1.2, 1.55, -3.5), S(.15, .6, .15)), BLACK) for q in (-1, 1)]
    return o + [cyl(M(m, T(q * 1.8, .55, w * 2.5), Rz(1.57), S(1.1, .5, 1.1)), hexc('1a1a1e'), .2) for q in (-1, 1) for w in (-1, 1)]
def tinycar(h): return [box(M(h, T(0, -.2, .45), S(.5, .25, .8)), hexc('e0202a'), .5, .1)] + [box(M(h, T(q * .27, -.32, .45 + w * .25), S(.06, .14, .14)), BLACK) for q in (-1, 1) for w in (-1, 1)]
def stage(t):
    o = [box(M(T(0, .6, -1), S(16, 1.2, 8)), hexc('2a2a34'), .1, .05), box(M(T(0, 8, -6), S(26, 16, .4)), hexc('1a1030'), 0, 0)]
    for i, x in enumerate((-6, 0, 6)):
        a = .25 * math.sin(t * 2 + i)
        o += [box(M(T(x, 12, -3), Rz(a), T(0, -5, 0), S(1.6 + .0, 10, .1)), (1.0, .95, .7), 1.0, 0)]
    return o + [box(M(T(-7 + i * 1.0, 9 + (i % 2), -5.7), S(.5, .5, .1)), hexc(('ff4fa0', 'ffd23a', '4fc0ff')[i % 3]), 1.0 if (int(t * 6) + i) % 2 else .2, 0) for i in range(15)]
def senv(): return env(INDOOR, sun_col=(.4, .35, .5), amb_sky=(.4, .32, .5), amb_gnd=(.2, .15, .25), lights=[((0, 8, 4), (1.4, 1.2, 1.0), 20), ((-6, 6, 0), (1.0, .3, .7), 14), ((6, 6, 0), (.3, .6, 1.0), 14)], shadow_center=(0, 2, 0), shadow_size=18)
def beach(t):
    o = ground(hexc('f2d79a')) + [box(M(T(0, .02, -14), S(200, .1, 16)), hexc('2aa8d8'), .6, 0)]
    for x, h in ((-7, 7), (7.5, 8)):
        o += [box(M(T(x + .1 * k, k * .9, -3), Rz(.04 * k), S(.7, .95, .7)), hexc('8a6a3a'), 0, .1) for k in range(int(h))]
        o += [box(M(T(x + .1 * h, h * .9, -3), Ry(a), Rz(.5), T(1.6, 0, 0), S(3.4, .15, .9)), hexc('3a9a3a'), 0, .05) for a in (0, 1.25, 2.5, 3.75, 5.0)]
    return o
def deck(x, z): return [box(M(T(x, .6, z), S(2.2, .2, 5)), hexc('f0f0f0'), .1, .05), box(M(T(x, 1.4, z - 2.4), Rx(-.4), S(2.2, 1.8, .2)), hexc('2a8ad8'), .1, .05)] + [box(M(T(x + q, .3, z + w * 2), S(.12, .6, .12)), hexc('a0a0a0')) for q in (-.9, .9) for w in (-1, 1)]
def pool(x, z): return [cyl(M(T(x, .5, z), S(5.0, 1.0, 5.0)), hexc('3a8ae0'), .3), cyl(M(T(x, .95, z), S(4.4, .1, 4.4)), hexc('8ad0ff'), .6)]
def garden(t): return snowy_garden(t) + snow(t, (0, 0, 0), 60, 24)
def bingo(): return [box(M(T(0, 4.0, -3), S(7, 2.2, .3)), hexc('d42a2a'), .4, .05)]
def bboard(): return (ui.stamp('B I N G O', bg=(212, 42, 42), fg=(255, 230, 90), size=90, rot=0), 540, 560)
def kitchen_tbl(): return [box(M(T(0, 2.9, 3.6), S(7, .3, 2.6)), hexc('8a5a3a'), 0, .1)] + [box(M(T(a, 1.4, 3.6 + b), S(.3, 2.8, .3)), hexc('6b4430')) for a in (-3.2, 3.2) for b in (-1, 1)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = lounge(t)
    for i, (x, s) in enumerate(((-4.0, DAD0), (-2.0, NAN0), (0, ME), (2.0, GRAN), (4.0, MUM0))):
        items += character(M(T(x, 0, 2.4 + (i == 2) * .6), Ry(-.06 * x)), s, dict(mouth='grin' if i == 2 else 'smile', eyes='happy', larm=(.1, .05), rarm=(1.4, .3) if i == 2 else (.1, .05), hyaw=.3 * math.sin(t * 3 + i) * (i != 2)), t)
    return dict(items=items, cam=frame_cam([(-4.2, 0, 2.4), (4.2, 0, 2.4)], (0, .1, 1), fov=lerp(40, 36, ease(sg)), margin=1.0, height=5.6), env=lenv(), ov=[st("WHAT'S YOUR WISH", t, .02, size=104, y=300, rot=-3, bg=(255, 90, 170)), st('FOR 2027?', t, .15, size=130, y=450, rot=2, bg=GOLD)], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = ground(hexc('3a3a44')) + sports(0, 2.4, t) + character(M(T(.4, .4, 2.4)), dict(DAD0, head_extra=SHADES), dict(SIT, mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.3, .5)), t) + cash(t)
    return dict(items=items, cam=fc(2.6, 2.4, sg, 38, 32, 4.0, .12), env=denv(), ov=[tag('DAD', 430, size=96), dream()], cap_y=1600, flash=.35 if t < .12 else 0, flash_col=(1, .7, .9))
def s_dad2(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.4)), DAD0, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.5, .3), rprop=tinycar, hpitch=.15), t)
    return dict(items=items, cam=fc(1.2, 2.4, sg, 38, 30, 4.4, .1), env=lenv(), ov=[real(t), tag('FROM HIS CRACKER', 440, size=72)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = stage(t) + character(M(T(0, 1.2, 0)), dict(NAN0, head_extra=SHADES), dict(mouth='grin', eyes='happy', larm=(2.4, .5), rarm=(2.4, .5), jump=.2 * abs(math.sin(t * 8))), t)
    items += crowd(t, 12, 0, 6.5, (18, 1.0), seed=4, dance=1.0, face_to=(0, 0, 0))
    return dict(items=items, cam=frame_cam([(-4, 1.2, 0), (4, 1.2, 0)], (0, .5, 1), fov=lerp(42, 36, ease(sg)), margin=1.0, height=6.0), env=senv(), ov=[tag('NAN', 430, size=96), dream()], cap_y=1600, flash=.35 if t < .12 else 0, flash_col=(1, .7, .9))
def s_nan2(t, d, G):
    sg = t / d; items = lounge(t, tree=False) + bingo() + character(M(T(0, 0, 2.4)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.2, .4)), t)
    for x in (-3.2, 3.2): items += character(M(T(x, 0, 2.0), Ry(.6 if x < 0 else -.6)), dict(GRAN, seed=int(x * 10) + 1649, shirt=hexc('8a6a9a'), sleeve=hexc('8a6a9a')), dict(mouth='smile', eyes='happy', larm=(1.2, .2 * math.sin(t * 12)), rarm=(1.2, -.2 * math.sin(t * 12))), t)
    return dict(items=items, cam=fc(3.6, 2.2, sg, 40, 36, 4.6, .1), env=lenv(), ov=[real(t), tag('FAMOUS AT BINGO', 440, size=78)], cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; items = beach(t) + deck(2.6, .4) + character(M(T(-.6, 0, 1.6), Ry(.15)), dict(GRAN, head_extra=SHADES, shirt=hexc('ff7ab0'), sleeve=hexc('ff7ab0')), dict(mouth='grin', eyes='happy', larm=(2.4, .5), rarm=(2.4, .5), jump=.2 * abs(math.sin(t * 7))), t)
    return dict(items=items, cam=frame_cam([(-2.4, 0, 1.6), (3.0, 0, .4)], (0, .15, 1), fov=lerp(40, 35, ease(sg)), margin=1.05, height=5.2), env=denv(), ov=[tag('GRANDAD', 430, size=96), dream()], cap_y=1600, flash=.35 if t < .12 else 0, flash_col=(1, .7, .9))
def s_gran2(t, d, G):
    sg = t / d; items = garden(t) + pool(0, 2.0) + character(M(T(0, -1.0, 2.0)), dict(GRAN, head_extra=SHADES), dict(mouth='flat', eyes='open', larm=(1.6, .6), rarm=(1.6, .6), jump=.05 * math.sin(t * 30)), t)
    return dict(items=items, cam=fc(2.6, 2.0, sg, 40, 34, 4.0, .1), env=day_env(), ov=[real(t), tag('PADDLING POOL. IN THE SNOW', 440, size=56)], cap_y=1600, shake=.03)
def s_choice(t, d, G):
    items = lounge(t) + character(M(T(0, 0, 2.6)), ME, dict(mouth='grin', eyes='happy', larm=(1.3, .3), rarm=(1.3, .3)), t)
    return dict(items=items, cam=fc(1.2, 2.6, 0, 40, 40, 3.6), env=lenv(), ov=[C.choice_ov(t, d, 'My wish for 2027?', 'Christmas every day', 'No more school', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; items = lounge(t, tree=True) + character(M(T(-2.2, 0, 2.4), Ry(.4)), MUM0, dict(mouth='sad', eyes='tired', larm=(1.6, .5), rarm=(1.6, .5), lean=.05), t)
    for k in range(9): items += turkey(1.0 + (k % 3) * 1.6, (k // 3) * 1.1, 2.0 + (k % 2) * .2, .75)
    return dict(items=items, cam=fc(2.6, 2.4, sg, 40, 36, 4.4, .1), env=lenv(), ov=[C.banner_ov(t, 'A', 'Christmas every day', y=140), st('300 TURKEYS', t, d * .3, size=100, y=440, bg=(200, 40, 40))] + ([tag('MUM: NOT HAPPY', 580, size=72)] if sg > .6 else []), cap_y=1600)
def s_B(t, d, G):
    sg = t / d; items = lounge(t, tree=False) + kitchen_tbl() + character(M(T(-1.8, 0, 2.0), Ry(.3)), ME, dict(mouth='sad', eyes='tired', larm=(.8, .3), rarm=(.8, .3)), t)
    items += character(M(T(2.0, 0, 1.6), Ry(-.4)), HALE, dict(mouth='open', eyes='open', larm=(.1, .05), rarm=(2.0, .4)), t)
    items += [cyl(M(T(-1.8, 3.15, 3.4), S(1.3, .12, 1.3)), WHITE, .1), box(M(T(-1.8, 3.3, 3.4), S(.9, .1, .5)), hexc('e8c070'))]
    return dict(items=items, cam=fc(2.8, 2.6, sg, 40, 36, 4.4, .1), env=lenv(), ov=[C.banner_ov(t, 'B', 'No more school', y=140), st('MR HALE MOVED IN', t, d * .3, size=84, y=440, bg=BLUE)] + ([tag('MATHS AT BREAKFAST', 580, size=70)] if sg > .6 else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; b = sg > .55; items = lounge(t)
    items += character(M(T(0, 0, 2.4)), MUM0, dict(mouth='grin' if not b else 'flat', eyes='happy' if not b else 'open', larm=(.1, .05), rarm=(1.8, .3) if b else (.1, .05)), t)
    ov = [tag("MUM'S WISH", 300, size=96), st('EVERYONE IN BED BY 6', t, .3, size=76, y=440, bg=(150, 70, 200))] if not b else [st('5:59PM', t, d * .55, size=140, y=330, rot=0, bg=(20, 20, 30))]
    return dict(items=items, cam=fc(1.3, 2.4, sg, 40, 32, 4.4, .1), env=lenv(), ov=ov, cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[q] What's your wish for twenty twenty seven?", fn=s_hook, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.6, 'riser', .4))),
    dict(say="[hype] Dad: a sports car.", fn=s_dad, music=1.2, pad=.1, sfx=P((.0, 'boom', .6), (.3, 'cash', .5))),
    dict(say="[flat] Real life: the one from his cracker.", fn=s_dad2, music=.4, pad=.1, sfx=P((.0, 'scratch', .5),)),
    dict(say="[hype] Nan: to be famous.", fn=s_nan, music=1.2, pad=.1, sfx=P((.0, 'boom', .6), (.2, 'cheer', .5))),
    dict(say="[flat] Real life: famous at bingo.", fn=s_nan2, music=.4, pad=.1, sfx=P((.0, 'scratch', .5),)),
    dict(say="[hype] Grandad: a beach holiday.", fn=s_gran, music=1.2, pad=.1, sfx=P((.0, 'boom', .6),)),
    dict(say="[flat] Real life: a paddling pool. In the snow.", fn=s_gran2, music=.4, pad=.25, sfx=P((.0, 'scratch', .5),)),
    dict(say="[n] You choose my wish. A, Christmas every day. B, no more school. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A, Christmas every day. [flat] Mum's cooked three hundred turkeys. She's not happy.", fn=s_A, music=1.0, pad=.1, sfx=P((.3, 'pop', .5), (.6, 'sad_trombone', .3))),
    dict(say="[n] B, no more school. [flat] So Mr Hale moved in. Maths at breakfast.", fn=s_B, music=1.0, pad=.1, sfx=P((.3, 'door', .5), (.6, 'buzz', .3))),
    dict(say="[n] Mum's wish? Everyone in bed by six. [flat] It's five fifty nine. [fast] So, quick,", fn=s_loop, music=.9, pad=.0, sfx=P((.3, 'ding', .4), (.55, 'notif', .5))),
]
