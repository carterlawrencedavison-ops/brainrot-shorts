"""Short 136 — 'In this town, if you say someone's name three times, they appear.' Dad says Mum's name in his sleep (she's come out of the bath twice); Mr Hale does the register, thirty kids, three times each, we're there in a second; Nan said 'Gary, Gary, Gary' (Gary's the dog next door, he lives with us now). Finn (10): nobody's ever said his name three times, not even twice; Mr Hale calls him 'him at the back'. Christmas Eve the snow's so thick Santa can't find the town, so the mayor says 'Santa, Santa, Santa' and the whole town says it with him. Santa appears in every house at once, then the next house says it: four hundred houses in a minute, he's gone green. He lands in Finn's front room spinning and whispers 'please, just stop saying it'. Finn does what he's best at: says nothing. They sit for an hour in silence, best hour Santa's had in years. Then Santa says 'Finn, Finn, Finn' and Finn appears on the roof next to him: he needed someone quiet. They do the whole town and nobody wakes up. Christmas morning the whole class comes round: 'Finn! Finn! Finn!' Now everybody says his name, mostly Mum, for his tea. 'Say your name three times in the comments. See what happens.' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE, classroom, class_env, kids, DESKS, SITK
from v19 import pop
from v64 import tag, st, day_env, to_screen, bub
from v85 import nightenv
from v90 import cosy
from v94 import lounge_, house
from v109 import MAYOR
from v123 import dg
from v126 import poof, bigroof, sack
from lib4 import SANTA

OUTFILE = 'Short 136 - Say It Three Times.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1360; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'three times': '3 times', 'Thirty kids': '30 kids', 'Four hundred houses': '400 houses', "I'm ten.": "I'm 10."}
HIGHLIGHT = ['name', '3', 'times', 'appear', 'appears', 'bath', 'register', 'second', 'gary', 'dog', 'finn', 'twice', 'back', 'snow', 'santa', 'green',
             'spinning', 'stop', 'quiet', 'anything', 'hour', 'roof', 'nobody', 'class', 'mum', 'tea', 'comments', '400', '30']

FINN = dict(skin=SKIN, shirt=hexc('3a9a5a'), sleeve=hexc('3a9a5a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('d9a441'), 'flat'), scale=.82, seed=1361)
NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); HALE0 = dict(HALE, glasses=None)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45)
def towel(hd): return [box(M(hd, T(0, 1.4, -.05), S(1.6, .9, 1.5)), WHITE, .1, .3), box(M(hd, T(0, 1.95, -.1), Rz(.3), S(.9, .5, .9)), WHITE, .1, .2)]
MUMB = dict(MUM0, shirt=hexc('f0f0f4'), sleeve=hexc('f0f0f4'), pants=hexc('f0f0f4'), head_extra=towel)
SANG = dict(SANTA, skin=hexc('8fd06a'))
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def street(t, n=16, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + (snow(t, (0, 0, 0), n, 18) if n else [])
def duck(h): return [ball(M(h, T(0, -.1, .45), S(.5, .4, .55)), hexc('ffd23a'), .2), ball(M(h, T(0, .25, .6), S(.3)), hexc('ffd23a'), .2), box(M(h, T(0, .22, .85), S(.2, .08, .2)), hexc('ff8a2a'))]
def mega(h): return [cyl(M(h, T(0, .1, .5), Rx(math.pi / 2), S(.35, .9, .35)), hexc('f0f0f0'), .2), cyl(M(h, T(0, .1, 1.0), Rx(math.pi / 2), S(.7, .2, .7)), hexc('d42a2a'), .2)]
def appear(x, y, z, sty, pose, t, t0, s=1.0, yaw=0.0):
    """character that poofs in at local time t0"""
    if t < t0: return []
    k = (t - t0) / .4
    return character(M(T(x, y, z), Ry(yaw)), sty, pose, t) + (poof(x, y + 2.6 * s, z + .5, k, s) if k < 1 else [])
def name_ov(txt, t, t0, i, y0=300): return st(txt, t, t0, size=80, y=y0 + i * 120, rot=(-4, 3, -2)[i % 3], bg=(230, 40, 40))
def calls(t, d, a, b, name, y0=300):
    return [name_ov(name, t, d * (a + (b - a) * i / 2), i, y0) for i in range(3) if t / d > a + (b - a) * i / 2]

def s_hook(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(-2.0, 0, 1.6), Ry(.5)), dict(FINN, shirt=hexc('d4482a'), sleeve=hexc('d4482a'), hair=(hexc('2a1a12'), 'spiky'), seed=1369), dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(1.6, .5)), t)
    items += appear(2.0, 0, 1.6, NAN0, dict(mouth='shock', eyes='wide', larm=(1.4, .4), rarm=(1.4, .4)), t, d * .55, yaw=-.5)
    return dict(items=items, cam=fc(3.0, 1.6, sg, 40, 36, 5.4, .1), env=day_env(), ov=[st('SAY A NAME 3 TIMES', t, .1, size=74, y=300, rot=-3)], cap_y=1600)
def s_bath(t, d, G):
    sg = t / d
    items = lounge_(t) + couch(-1.2, .0, hexc('3f6fb5')) + character(M(T(-1.8, 1.95, .5)), DAD0, dict(SIT, mouth='open', talk=.6, eyes='closed', larm=(.4, .1), rarm=(.4, .1), hroll=.3), t)
    items += appear(2.4, 0, 1.6, MUMB, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.2, .3), rprop=duck), t, d * .45, yaw=-.5)
    return dict(items=items, cam=fc(3.4, 1.0, sg, 40, 37, 5.6, .1), env=cosy(t), ov=calls(t, d, .05, .35, 'SHARON!', 300) if sg < .45 else [tag('2ND TIME THIS WEEK', 300, size=72)], cap_y=1600)
def s_reg(t, d, G):
    sg = t / d; n = int(min(8, 8 * max(0, sg - .2) / .5))
    items = classroom(t) + kids(t, skip=tuple(range(n, 8))) + character(M(T(-6.0, 0, -6.0), Ry(.7)), HALE0, dict(mouth='open', talk=1, eyes=L, larm=(.1, .05), rarm=(1.2, .3)), t)
    for k in range(n):
        x, z = DESKS[k]; tk = .2 + .5 * (k + 1) / 8
        items += poof(x, 2.6, z + .8, (sg - tk) * d / .4)
    return dict(items=items, cam=cam((0, 7.0, -8.5), (0, 2.4, 2.0), 58), env=class_env(t), ov=[tag('THE REGISTER', 300, size=86), (ui.label_tag('HERE: %d' % (n * 4 if n < 8 else 30), bg=(20, 20, 30), fg=(120, 255, 120), size=70), 540, 430)], cap_y=1600)
def s_gary(t, d, G):
    sg = t / d
    items = lounge_(t) + character(M(T(-1.8, 0, 1.6), Ry(.5)), NAN0, dict(mouth='open' if sg < .5 else 'grin', talk=1 if sg < .5 else 0, eyes='happy', larm=(.1, .05), rarm=(1.2, .4)), t)
    if sg > .5:
        o, _ = dg(M(T(1.8, 0, 1.6), Ry(-.5)), t, c=hexc('d99a4a'), dk=hexc('a8692a'), mz=hexc('f0d0a0'), sit=True, s=1.5, eyes='open')
        items += o + poof(1.8, 2.0, 2.0, (sg - .5) * d / .4)
    ov = calls(t, d, .05, .35, 'GARY!', 300) if sg < .5 else [tag('GARY: DOG NEXT DOOR', 300, size=70)]
    return dict(items=items, cam=fc(2.8, 1.6, sg, 40, 36, 5.0, .1), env=cosy(t), ov=ov + ([st('LIVES WITH US NOW', t, d * .75, size=74, y=1380, bg=(40, 170, 90))] if sg > .75 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; c = fc(1.3, 1.6, sg, 40, 35, 4.4, .1)
    items = street(t) + character(M(T(0, 0, 1.6)), FINN, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('FINN, 10', 300, size=90)] + ([(ui.label_tag('TIMES SAID: 0', bg=(20, 20, 30), fg=(255, 90, 60), size=70), 540, 430)] if sg > .45 else []), cap_y=1600)
def s_back(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, skip=(5,)) + character(M(T(DESKS[5][0], 0, DESKS[5][1] + .4), Ry(math.pi)), FINN, dict(SITK, mouth='flat', eyes=L), t)
    items += character(M(T(-4.6, 0, -6.5), Ry(.4)), HALE0, dict(mouth='open', talk=1, eyes=L, larm=(.1, .05), rarm=(1.5, .1)), t)
    c = cam((-1.2, 9.0, -6.0), (-2.2, 2.6, 3.5), 48)
    return dict(items=items, cam=c, env=class_env(t), ov=[st('"HIM AT THE BACK"', t, d * .3, size=80, y=300, bg=(70, 110, 200))] if sg > .3 else [], cap_y=1600)
def s_snow(t, d, G):
    sg = t / d
    items = street(t, n=0, night=True) + snow(t, (0, 0, 0), 420, 18) + [box(M(T(0, .6, 0), S(60, 1.2, 40)), hexc('f4f8ff'), .1, .2)]
    return dict(items=items, cam=cam((0, 5.0, 15), (0, 3.4, 0), 44), env=nt(fog=(.7, .72, .8), fog_d=.04), ov=[tag('CHRISTMAS EVE', 300, size=84)] + ([st("SANTA: LOST", t, d * .5, size=100, y=460)] if sg > .5 else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d
    items = street(t, night=True) + character(M(T(0, 0, 2.6)), MAYOR, dict(mouth='open', talk=1, eyes='wide', larm=(.1, .05), rarm=(1.5, .0), rprop=mega), t)
    items += crowd(t, 12, 0, -2.0, spread=(9, 2), seed=9, dance=.4 if sg > .55 else 0, face_to=(0, 8), mood='grin' if sg > .55 else 'smile')
    return dict(items=items, cam=cam((0, 4.8, 15), (0, 3.6, 0), 42), env=nt(), ov=calls(t, d, .25, .55, 'SANTA!', 300) + ([tag('THE WHOLE TOWN', 1380, dark=True, size=70)] if sg > .6 else []), cap_y=1600)
def s_ping(t, d, G):
    sg = t / d; i = int(t / .35); n = min(400, int(400 * sg ** 2))
    xs = (-3.2, 3.2, 0.0, -1.8, 1.8); x = xs[i % 5]; tt = t - i * .35
    items = street(t, night=True) + character(M(T(x, 0, -17.5)), dict(SANTA, scale=1.3), dict(mouth='shock', eyes='wide', larm=(1.6, .8), rarm=(1.6, .8)), t) + poof(x, 3.2, -16.5, tt / .3, 1.3)
    return dict(items=items, cam=cam((0, 5.6, 4), (0, 4.0, -18), 54), env=nt(), ov=[(ui.label_tag('HOUSES: %d' % n, bg=(20, 20, 30), fg=(255, 210, 60), size=80), 540, 300)], cap_y=1600, shake=.03)
def s_green(t, d, G):
    sg = t / d; w = math.sin(t * 5)
    items = street(t, night=True) + character(M(T(0, 0, 1.6), Rz(.12 * w)), SANG, dict(mouth='sad', eyes='tired', larm=(.6, .9), rarm=(.6, .9), hroll=.25 * w), t)
    return dict(items=items, cam=fc(1.8, 1.6, sg, 40, 36, 7.6, .1), env=nt(), ov=[(ui.label_tag('400 HOUSES / 1 MINUTE', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 300)] + ([st("HE'S GONE GREEN", t, d * .55, size=90, y=430, bg=(60, 160, 60))] if sg > .55 else []), cap_y=1600)
def s_spin(t, d, G):
    sg = t / d; sp = max(0, 1 - sg / .45)
    items = lounge_(t) + character(M(T(-1.2, 0, 1.4), Ry(t * 14 * sp + .5 * (1 - sp))), SANG, dict(mouth='open' if sg > .5 else 'shock', talk=.6 if sg > .5 else 0, eyes='tired', larm=(1.5 * sp + .1, .8 * sp), rarm=(1.5 * sp + .1, .8 * sp)), t)
    items += character(M(T(2.0, 0, 1.8), Ry(-.5)), FINN, dict(DOWN, mouth='flat', eyes='wide'), t)
    c = fc(2.8, 1.6, sg, 40, 36, 6.0, .1)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (-1.2, 6.4, 1.4), 'please...|stop saying it', 'say', 46)] if sg > .55 else [], cap_y=1600)
def sofa_pair(t, sg, santa_mouth='smile', santa_eyes='tired', finn_mouth='flat'):
    return lounge_(t) + couch(0, .2, hexc('3f6fb5')) + character(M(T(-1.2, 1.95, .7)), SANG if sg < .5 else SANTA, dict(SIT, mouth=santa_mouth, eyes=santa_eyes, larm=(.4, .1), rarm=(.4, .1)), t) + character(M(T(1.2, 1.95, .7)), FINN, dict(SIT, mouth=finn_mouth, eyes=L, larm=(.4, .1), rarm=(.4, .1)), t)
def s_quiet(t, d, G):
    sg = t / d
    return dict(items=sofa_pair(t, 0), cam=fc(2.4, .7, sg, 40, 36, 6.4, .1), env=cosy(t), ov=[st('...', t, d * .4, size=140, y=300, bg=(40, 40, 50))] if sg > .4 else [], cap_y=1600)
def s_hour(t, d, G):
    sg = t / d; m = int(60 * sg)
    return dict(items=sofa_pair(t, sg, 'grin' if sg > .5 else 'smile', 'happy' if sg > .5 else 'tired', 'smile'), cam=fc(2.4, .7, sg, 40, 36, 6.4, .1), env=cosy(t),
                ov=[(ui.label_tag('SILENCE: %d MIN' % m, bg=(20, 20, 30), fg=(120, 255, 120), size=72), 540, 300)] + ([st('BEST HOUR IN YEARS', t, d * .6, size=74, y=430, bg=(40, 170, 90))] if sg > .6 else []), cap_y=1600)
sh = lambda o: [(q, M(T(0, 3.45, 0), m), c, e, bb) for q, m, c, e, bb in o]
def s_roof(t, d, G):
    sg = t / d
    items = bigroof(t) + sh(sack(M(T(3.4, 0, -3.6)), .75) + character(M(T(-1.6, 0, 0), Ry(.3)), SANTA, dict(mouth='open' if sg < .4 else 'grin', talk=1 if sg < .4 else 0, eyes='happy', larm=(.1, .05), rarm=(1.2, .3)), t) + appear(1.8, 0, .2, dict(FINN, hat=('santa', hexc('d42a2a'))), dict(DOWN, mouth='shock' if sg < .75 else 'grin', eyes='wide'), t, d * .5, yaw=-.3))
    c = frame_cam([(-2.9, 3.4, 0), (2.9, 3.4, 0)], (0, .08, 1), fov=lerp(41, 37, ease(sg)), margin=1.05, height=7.2)
    return dict(items=items, cam=c, env=nt(), ov=calls(t, d, .05, .35, 'FINN!', 300) if sg < .5 else [], cap_y=1600)
def s_deliver(t, d, G):
    sg = t / d; n = int(400 * sg)
    items = bigroof(t) + sh(sack(M(T(-3.4, 0, -3.6)), .75) + character(M(T(-1.2, 0, 0), Ry(.2)), SANTA, dict(DOWN, mouth='smile', eyes='happy', larm=(1.0, .2)), t) + character(M(T(1.6, 0, .2), Ry(-.2)), dict(FINN, hat=('santa', hexc('d42a2a'))), dict(mouth='smile', eyes=L, larm=(.1, .05), rarm=(2.2, .3)), t))
    c = frame_cam([(-2.6, 3.4, 0), (2.6, 3.4, 0)], (0, .08, 1), fov=lerp(41, 37, ease(sg)), margin=1.05, height=7.2)
    return dict(items=items, cam=c, env=nt(), ov=[(ui.label_tag('HOUSES: %d   WOKEN UP: 0' % n, bg=(20, 20, 30), fg=(120, 255, 120), size=58), 540, 300)], cap_y=1600)
def s_class(t, d, G):
    sg = t / d
    items = street(t) + crowd(t, 10, 0, -1.0, spread=(8, 2), seed=12, dance=.8, face_to=(0, 8), mood='grin')
    items += appear(0, 0, 3.6, FINN, dict(mouth='grin', eyes='happy', larm=(2.6, .5), rarm=(2.6, .5)), t, d * .7)
    return dict(items=items, cam=cam((0, 4.6, 15), (0, 3.2, 0), 42), env=day_env(), ov=[tag('CHRISTMAS MORNING', 300, size=80)] + calls(t, d, .3, .6, 'FINN!', 430), cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(-1.8, 0, 1.6), Ry(.5)), MUM0, dict(mouth='open' if sg < .5 else 'grin', talk=1 if sg < .5 else 0, eyes='happy', larm=(.1, .05), rarm=(2.4, .4)), t)
    items += appear(1.8, 0, 1.8, FINN, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t, d * .32, yaw=-.5)
    ov = calls(t, d, .02, .22, 'TEA!', 300) if sg < .5 else [tag('SAY YOUR NAME 3 TIMES', 300, dark=True, size=66)]
    return dict(items=items, cam=fc(2.8, 1.6, sg, 40, 36, 5.2, .1), env=day_env(), ov=ov, cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you say someone's name three times, [up] they appear.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.55, 'pop', .8))),
    dict(say="[n] Dad says Mum's name in his sleep. [flat] She's come out of the bath twice.", fn=s_bath, music=1.0, pad=.35, sfx=P((.05, 'huss', .3), (.45, 'pop', .8))),
    dict(say="[n] Mr Hale does the register. Thirty kids, three times each. [flat] We're there in a second.", fn=s_reg, music=1.0, pad=.35, sfx=lambda d, v: [(d * (.2 + .5 * (k + 1) / 8), 'pop', .5) for k in range(8)]),
    dict(say="[n] Nan said, Gary, Gary, Gary. [flat] Gary's the dog next door. He lives with us now.", fn=s_gary, music=1.0, pad=.35, sfx=P((.5, 'pop', .8), (.75, 'ding', .5))),
    dict(say="[up] Me? I'm Finn. I'm ten. [flat] Nobody's ever said my name three times. Nobody's even said it twice.", fn=s_me, music=.9, pad=.4, sfx=P((.02, 'pop', .4), (.45, 'sad_trombone', .3))),
    dict(say="[n] I'm the quiet one. [flat] Mr Hale calls me, him at the back.", fn=s_back, music=.9, pad=.35, sfx=P((.3, 'ding', .4),)),
    dict(say="[drama] But on Christmas Eve, the snow's so thick, [n] Santa can't find the town.", fn=s_snow, music=.6, pad=.35, sfx=P((.02, 'whoosh', .5), (.5, 'boom', .6))),
    dict(say="[n] So the mayor says, Santa, Santa, Santa. [up] And the whole town says it with him.", fn=s_mayor, music=1.0, pad=.3, sfx=P((.25, 'pop', .4), (.4, 'pop', .4), (.55, 'pop', .4), (.62, 'cheer', .6))),
    dict(say="[fast] Santa appears in every house at once. Then the next house says it. And the next.", fn=s_ping, music=1.2, pad=.3, sfx=lambda d, v: [(i * .35, 'pop', .4) for i in range(int(d / .35))]),
    dict(say="[n] Four hundred houses in a minute. [flat] He's gone green.", fn=s_green, music=.8, pad=.35, sfx=P((.55, 'sad_trombone', .4),)),
    dict(say="[n] He lands in our front room, spinning. [whisper] Please. Just stop saying it.", fn=s_spin, music=.5, pad=.4, sfx=P((.02, 'whoosh', .6), (.45, 'thud', .6))),
    dict(say="[n] So I do what I'm best at. [flat] I don't say anything.", fn=s_quiet, music=.4, pad=.6, sfx=P()),
    dict(say="[n] We sit there for an hour. Nobody says a word. [up] He says it's the best hour he's had in years.", fn=s_hour, music=.7, pad=.4, sfx=P((.6, 'ding', .5),)),
    dict(say="[drama] Then he says, Finn, Finn, Finn. [n] And I appear on the roof next to him.", fn=s_roof, music=1.0, pad=.35, sfx=P((.05, 'ding', .3), (.2, 'ding', .3), (.35, 'ding', .3), (.5, 'pop', .8))),
    dict(say="[n] He needed someone quiet. [up] We do the whole town. [flat] Nobody wakes up.", fn=s_deliver, music=1.1, pad=.35, sfx=P((.02, 'riser', .4), (.8, 'ding', .5))),
    dict(say="[n] On Christmas morning, my whole class comes round. [hype] Finn! Finn! Finn!", fn=s_class, music=1.1, pad=.35, sfx=P((.3, 'cheer', .5), (.7, 'pop', .8))),
    dict(say="[n] Now everybody says my name. [flat] Mostly Mum. For my tea. [q] Say your name three times in the comments. See what happens.", fn=s_end, music=1.0, pad=1.2, sfx=P((.32, 'pop', .7),)),
]
