"""Short 102 — Child's excuse voiceover trend ('why I haven't got my homework'). Sir, I did do my homework, it's just not here. The dog ate it (he got a B); the wind took it to Spain (a man called Carlos has marked it, seven out of ten). YOU CHOOSE who nicked the third one: A a goose (the goose is a teacher now) / B aliens (they read it and called off the invasion). Sir says bring it in tomorrow; now it's tomorrow, 'and,' loops into 'Sir, I did do my homework.' ~30s loop."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import dog
from v17 import HALE
from v19 import pop
from v64 import tag, st, folk, bub
from v88 import kenv
from v90 import cosy
from v94 import lounge_
from v95 import classr, desk
from lib4 import goose

OUTFILE = 'Short 102 - Sir I Did Do My Homework.mp4'
HOOK = None
MUSIC = 'party'; BPM = 122; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1020; HANDHELD = True; GRADE = True
CAP_FIX = {'Seven out of ten.': '7 out of 10.'}
HIGHLIGHT = ['homework.', 'not here.', 'ate it.', 'a b.', 'to spain.', 'carlos', '7 out of', 'a goose.', 'aliens.', 'a teacher', 'the invasion.', 'tomorrow.', 'a,', 'b,']

HALE0 = dict(HALE, glasses=None)
IVY = dict(skin=SKIN3, shirt=hexc('2458b8'), sleeve=hexc('2458b8'), tie=hexc('e8b93a'), pants=hexc('3a3f52'), hair=(hexc('1a1210'), 'bun'), scale=.84, seed=1021)
PAPER = (.98, .98, .95)
def sheet(m, s=1.0, bite=False):
    o = [box(M(m, S(1.5 * s, 2.0 * s, .06)), PAPER, .25, .02)] + [box(M(m, T(0, (.65 - i * .3) * s, .04), S((1.1 if i % 3 else .8) * s, .07 * s, .02)), hexc('5a6a9a'), 0, 0) for i in range(5)]
    return o
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))
def mortar(m): return [box(M(m, T(0, .25, 0), S(1.0, .45, 1.0)), BLACK, 0, .08), box(M(m, T(0, .52, 0), Ry(.6), S(1.9, .12, 1.9)), BLACK, 0, .02), box(M(m, T(.7, .25, .5), S(.1, .7, .1)), hexc('f2c230'), .2)]

def kl(): return env(kenv(), lights=[((0, 7, 7), (.55, .52, .46), 18)])
def s_hook(t, d, G):
    sg = t / d; b = sg > .56
    items = classr(t) + desk(-2.2, .3, 3.2) + character(M(T(-2.0, 0, -1.2), Ry(.25)), HALE0, dict(mouth='flat', eyes='tired', hyaw=.3, larm=(1.0, -.45), rarm=(1.0, -.45)), t)
    items += character(M(T(1.7, 0, 1.0), Ry(-.15)), IVY, dict(mouth='smile' if not b else 'flat', talk=1, eyes='open' if not b else 'wide', look=(-1, 0) if not b else (1, 0), hyaw=-.3, larm=(.2, .1) if not b else (.5, 1.0), rarm=(1.6 + .2 * math.sin(t * 9), .1) if not b else (.5, 1.0)), t)
    c = frame_cam([(-3.3, 0, 0), (3.0, 0, 0)], (0, .08, 1), fov=lerp(40, 37, ease(sg)), margin=1.04, height=8.2)
    return dict(items=items, cam=c, env=kl(), ov=[(ui.stamp("WHERE'S YOUR HOMEWORK?", bg=(20, 20, 30), size=74, rot=-2), 540, 260)] + ([st('HOMEWORK: 0', t, d * .6, size=120, y=1430)] if b else []), cap_y=1600)
def s_dog(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge_(t); m = M(T(0, 0, 1.2), Ry(.3), S(1.6)); items += dog(m, t, wag=2)
    r = random.Random(2)
    for i in range(9): items.append(box(M(T(r.uniform(-3, 3), .08, r.uniform(2.2, 4.4)), Ry(r.uniform(0, 3)), S(.7, .05, .5)), PAPER, .2, 0))
    if not b: items += sheet(M(m, T(0, 1.6 + .06 * math.sin(t * 20), 2.25), Rx(-.2), S(.7)))
    else: items += mortar(M(m, T(0, 2.6, 1.3)))
    c = frame_cam([(-2.4, 0, 1), (2.4, 0, 1)], (0, .1, 1), fov=lerp(39, 35, sg), margin=1.05, height=7)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('EXCUSE 1', 240)] if not b else [st('GRADE: B', t, d * .6, bg=(46, 139, 58), size=140, y=270)], cap_y=1560)
def s_wind(t, d, G):
    sg = t / d; n = 0 if sg < .34 else 1
    if n == 0:
        k = sg / .34; items = snowy_street(t, night=False, with_party=False, z_road=-14) + snow(t * 5, (0, 0, 0), 40, 14)
        items += character(M(T(-1.7, 0, 1.0), Ry(.5)), IVY, dict(walk=1, phase=t * 14, mouth='shock', eyes='wide', larm=(2.6, .2), rarm=(2.6, .2), hpitch=-.25), t) + sheet(M(T(.6 + 2.2 * k, 5.0 + 2.6 * k + .4 * math.sin(t * 9), 1.0), Rz(t * 3), Ry(.5 * math.sin(t * 7)), S(1.1)))
        c = frame_cam([(-2.8, 0, .6), (3.0, 0, .6)], (0, .07, 1), fov=40, margin=1.05, height=9.6)
        return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=24), ov=[tag('EXCUSE 2', 240)], cap_y=1600)
    items = ground(hexc('f0dca0')) + [box(M(T(0, .1, -22), S(200, .4, 30)), hexc('1f9fd0'), .1, 0)] + [box(M(T(0, .34, -7.5 - k * 4 + .5 * math.sin(t * 2 + k)), S(60, .1, .5)), WHITE, .2, 0) for k in range(4)] + [ball(M(T(-7, 19, -40), S(6)), (1, .9, .35), 1)]
    items += [cyl(M(T(2.5, 4, -1.4), S(.22, 8, .22)), WHITE)] + [box(M(T(2.5, 7.9, -1.4), Ry(i * math.pi / 4), Rx(.35), T(0, -.35, 1.5), S(1.6, .14, 2.8)), hexc('e8413a') if i % 2 else hexc('ffd23a'), .05, .02) for i in range(8)]
    CAR = dict(skin=SKIN2, shirt=hexc('ffb020'), sleeve=hexc('ffb020'), pants=hexc('2f7de0'), hair=(BLACK, 'flat'), beard=BLACK, head_extra=lambda hd: [cyl(M(hd, T(0, 1.3, 0), S(2.5, .1, 2.5)), hexc('e8d090')), cyl(M(hd, T(0, 1.55, 0), S(1.4, .6, 1.4)), hexc('e8d090'))], seed=1023)
    wr = sg > .62
    items += character(M(T(-.5, 0, .8), Ry(.08)), CAR, dict(mouth='flat' if not wr else 'smile', eyes='open', look=(0, -1), hpitch=.15, larm=(.95, -.15), rarm=(1.05 + (.15 * math.sin(t * 22) if wr else 0), -.25), lprop=lambda h: sheet(M(UP(h), T(.15, -.1, .1), S(.9))), rprop=lambda h: [cyl(M(UP(h), T(0, .3, .2), Rz(.4), S(.18, 1.3, .18)), hexc('d42a2a'))]), t)
    c = frame_cam([(-2.8, 0, .5), (3.0, 0, .5)], (0, .06, 1), fov=lerp(40, 37, sg), margin=1.04, height=9.2)
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 3, 0), shadow_size=24), ov=[tag('SPAIN', 240, size=76)] + ([st('7/10', t, d * .78, size=190, y=1420)] if sg > .78 else []), cap_y=1620, flash=.3 * max(0, 1 - (t - d * .34) * 7))
def s_choice(t, d, G):
    items = classr(t) + character(M(T(0, 0, .5)), IVY, dict(mouth='open', talk=1 if t < d - 2 else 0, eyes='wide', larm=(.7, .8), rarm=(.7, .8)), t) + sheet(M(T(0, 6.7 + .2 * math.sin(t * 3), .5), Rz(.1 * math.sin(t * 2)), S(1.0)))
    c = frame_cam([(-2.2, 0, 0), (2.2, 0, 0)], (0, .1, 1), fov=40, margin=1.6, height=6.4, lift=-2.6)
    return dict(items=items, cam=c, env=kl(), ov=[C.choice_ov(t, d, 'Who nicked my homework?', 'A goose', 'Aliens', t_count=(d - 2.0) / d, step=.45, y=1400)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; items = classr(t)
    items += [box(M(T(x, y, -8.3), S(w, .18, .05)), WHITE, .3, 0) for x, y, w in ((-2.6, 9.8, 4.2), (-3.0, 9.0, 3.4), (-2.8, 8.2, 3.8))] + sheet(M(T(2.8, 8.6, -8.2), S(1.3)))
    m = M(T(0, 1.2, -2.4), Ry(.35 * math.sin(t * 2)), S(1.75)); items += [box(M(T(0, .6, -2.4), S(4.6, 1.2, 3)), hexc('7a5a3a'), 0, .08)] + goose(m, t, bow=.12 * abs(math.sin(t * 7)), angry=True) + [box(M(m, T(0, 1.6, 1.2), S(.3, .9, .12)), hexc('d42a2a'))] + [cyl(M(T(2.0, 4.6, -1.4), Rz(-.9 + .25 * math.sin(t * 7)), S(.14, 3.2, .14)), hexc('c8a070'))]
    for i, x in enumerate((-3.0, 0, 3.0)): items += desk(x, 2.6, 2.4) + character(M(T(x, .1, 3.8), Ry(math.pi + .16 * x)), [IVY, HALE0, folk(5, shirt=hexc('2458b8'), sleeve=hexc('2458b8'), scale=.8)][i] if i != 1 else dict(HALE0, scale=.95), dict(larm=(.9, -.2), rarm=(2.9, .1) if i == 1 else (.9, -.2)), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .28, 1), fov=lerp(41, 38, sg), margin=1.03, height=9)
    return dict(items=items, cam=c, env=kl(), ov=[C.banner_ov(t, 'A', 'A goose', y=220)] + ([st('MISS HONK', t, d * .6, bg=(216, 52, 60), size=130, y=1420)] if sg > .6 else []), cap_y=1620)
AL = dict(skin=hexc('6ee07a'), shirt=hexc('3a3f5a'), sleeve=hexc('3a3f5a'), pants=hexc('3a3f5a'), scale=.95, seed=1025, head_extra=lambda hd: [cyl(M(hd, T(s * .4, 1.6, 0), Rz(-s * .25), S(.1, .9, .1)), hexc('6ee07a')) for s in (-1, 1)] + [ball(M(hd, T(s * .52, 2.1, 0), S(.4)), hexc('b8ffb0'), .7) for s in (-1, 1)])
def ufo(x, y, z, t, s=1.0):
    m = M(T(x, y, z), Rz(.08 * math.sin(t * 3 + x)), S(s)); return [ball(M(m, T(0, .7, 0), S(3.2, 2.8, 3.2)), hexc('8ae8ff'), .4), cyl(M(m, S(7, .7, 7)), hexc('aab2c4')), cyl(M(m, T(0, -.4, 0), S(4.6, .6, 4.6)), hexc('7a8298'))] + [ball(M(m, T(3.2 * math.cos(i * .785 + t), 0, 3.2 * math.sin(i * .785 + t)), S(.6)), [(1, .3, .4), (1, .9, .3), (.4, 1, .5)][(i + int(t * 6)) % 3], 1) for i in range(8)]
def s_B(t, d, G):
    sg = t / d; b = sg > .56; k = ease((sg - .56) / .44)
    items = ground(hexc('3a4a6a') if b else hexc('4a5070')) + stars(140)
    if not b:
        items += ufo(0, 9.5, -7, t, 1.1)
        for i, x in enumerate((-2.6, 0, 2.6)): items += character(M(T(x, 0, .9 if i == 1 else -.4), Ry(-.12 * x)), AL, dict(mouth=['shock', 'flat', 'sad'][i], eyes='wide', look=((1, -1), (0, -1), (-1, -1))[i], hpitch=.15, larm=(1.1, -.2) if i == 1 else (.3, .1), rarm=(1.1, -.2) if i == 1 else (.3, .1), lprop=(lambda h: sheet(M(UP(h), T(.9, .25, .2), S(1.0)))) if i == 1 else None), t)
        c = frame_cam([(-3.3, 0, 0), (3.3, 0, 0)], (0, .05, 1), fov=40, margin=1.04, height=11.5)
    else:
        for i, (x, z) in enumerate(((0, -8), (-5, -14), (5.5, -16), (-2, -24), (3, -28))): items += ufo(x + (x or 1) * k * 1.5, 8 + 4 * k * (1 + .1 * i), z - 16 * k, t + i, 1.0)
        items += character(M(T(0, 0, 2.0)), IVY, dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 9), .3)), t)
        c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .02, 1), fov=42, margin=1.04, height=13)
    e = env(NIGHT, sky_top=(.03, .02, .12), sky_bot=(.2, .12, .4), sun_col=(.7, .68, .9), amb_sky=(.5, .5, .68), lights=[((0, 8, 3), (.5, 1.0, .7), 16)], shadow_center=(0, 3, 0), shadow_size=26)
    return dict(items=items, cam=c, env=e, ov=[C.banner_ov(t, 'B', 'Aliens', y=220)] + ([st('INVASION: CANCELLED', t, d * .62, bg=(47, 125, 224), size=94, y=1420)] if sg > .62 else []), cap_y=1620)
def s_end(t, d, G):
    sg = t / d; b = sg > .56
    items = classr(t) + desk(-2.2, .3, 3.2) + character(M(T(-2.0, 0, -1.2), Ry(.25)), HALE0, dict(mouth='open' if not b else 'flat', talk=1 if not b else 0, eyes='wide' if not b else 'tired', brows='angry' if not b else None, hyaw=.3, larm=(1.0, -.45), rarm=(1.9 + .15 * math.sin(t * 12), .1) if not b else (1.0, -.45)), t)
    items += character(M(T(1.7, 0, 1.0), Ry(-.15)), IVY, dict(mouth='flat' if not b else 'smile', eyes='wide' if not b else 'open', look=(-1, 0), hyaw=-.3, larm=(.2, .1), rarm=(.2, .1)), t)
    c = frame_cam([(-3.3, 0, 0), (3.0, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=8.2)
    return dict(items=items, cam=c, env=kl(), ov=[bub(c, (-1.8, 5.9, -1.2), 'TOMORROW!', 'say', 96)] if not b else [tag('TOMORROW', 260, size=80)], cap_y=1600, flash=.45 * max(0, 1 - (t - d * .56) * 6) if b else 0)

SHOTS = [
    dict(say="[n] Sir, I did do my homework. [flat] It's just not here.", fn=s_hook, music=.8, pad=.2, sfx=lambda d, v: [(.0, 'pop', .4), (d * .6, 'boom', .5)]),
    dict(say="[fast] The dog ate it. [flat] He got a B.", fn=s_dog, music=1.0, pad=.35, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .6, 'ding', .7)]),
    dict(say="[n] So I did it again, and the wind took it. [flat] To Spain. [n] A man called Carlos has marked it. [flat] Seven out of ten.", fn=s_wind, music=1.0, pad=.35, sfx=lambda d, v: [(.0, 'whoosh', .8), (d * .34, 'ding', .4), (d * .78, 'buzz', .4)]),
    dict(say="[drama] So I did it a third time. And somebody nicked it. You choose. [n] A, a goose. B, aliens. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.9 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, [flat] the goose is a teacher now.", fn=s_A, music=1.1, pad=.5, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .6, 'bong', .4)]),
    dict(say="[n] If you picked B, they read it, [flat] and called off the invasion.", fn=s_B, music=.9, pad=.5, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .56, 'power_down', .6), (d * .62, 'cheer', .3)]),
    dict(say="[hype] Sir says, bring it in tomorrow! [n] So now it's tomorrow, and,", fn=s_end, music=.6, pad=.0, sfx=lambda d, v: [(.0, 'thud', .5), (d * .56, 'whoosh', .4)]),
]
