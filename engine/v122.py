"""Short 122 — 'I want a burger, hehe' trend, Christmas dinner edition. Mum's been cooking for three days; Grandad sits down and goes 'I want a burger. Hee hee.' She lists everything on the table: 'I want a burger. Hee hee.' Then Nan's doing it, the dog wants one, the vicar popped in and he wants one. YOU CHOOSE: A buy him a burger (everything's shut, four hours in the car, one bite, he doesn't like burgers) / B hide the turkey in a bun (he's rung the police; they want a burger). Next year it's only burgers: 'I want a turkey. Hee hee.' 'So now,' loops into 'Mum's been cooking Christmas dinner for three days.' ~33s loop."""
import math
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, dog
from v19 import pop
from v21 import GRANDAD
from v53 import VICAR
from v64 import tag, st, folk, day_env, bub
from v88 import kitchen, kenv
from v85 import nightenv
from v90 import cosy
from v94 import lounge_
from v108 import tbl, dinner, potato
from lib4 import turkey

OUTFILE = 'Short 122 - I Want A Burger Hehe.mp4'
HOOK = None
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1220; HANDHELD = True; GRADE = True
CAP_FIX = {'Hee hee': 'Hehe', 'hee hee': 'hehe', 'three days': '3 days', 'four hours': '4 hours', 'nine kinds': '9 kinds'}
HIGHLIGHT = ['burger', 'burgers', 'hehe', 'turkey', 'police', '3', '4', '9', 'nan', 'dog', 'vicar', 'shut', 'grandad']

ME = dict(skin=SKIN, shirt=hexc('2f9de0'), sleeve=hexc('2f9de0'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('6b3a1a'), 'spiky'), scale=.84, seed=1221)
def crown(c): return lambda hd: [box(M(hd, T(0, 1.5, 0), S(1.42, .3, 1.42)), hexc(c), .12, .02)] + [box(M(hd, T(x, 1.72, .68), Rz(.785), S(.3, .3, .06)), hexc(c), .12, 0) for x in (-.45, 0, .45)]
MUM0 = dict(MUM, sleeve=MUM['shirt'], head_extra=lambda hd: [box(M(hd, T(0, -1.2, .56), S(1.5, 1.9, .06)), WHITE, .05, .05)])
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'], head_extra=crown('3aa655')); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'], head_extra=crown('f0b429'))
GD = GRANDAD | dict(glasses=None, head_extra=crown('d42a6a')); VIC = dict(VICAR, glasses=None, tie=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); Z = 3.4
COP = dict(skin=SKIN2, shirt=hexc('22304f'), sleeve=hexc('22304f'), pants=hexc('1a2233'), hair=(hexc('3a2a1d'), 'flat'), seed=1222, head_extra=lambda hd: [ball(M(hd, T(0, 1.4, 0), S(1.35, 1.9, 1.4)), hexc('1a2438')), cyl(M(hd, T(0, 1.24, 0), S(1.75, .14, 1.75)), hexc('1a2438')), box(M(hd, T(0, 1.75, .62), S(.34, .4, .12)), hexc('d8dde6'), .3, .05)])

def burger(m, s=1.0, bite=False, tk=False):
    b = hexc('d98f3a'); o = [cyl(M(m, T(0, .16 * s, 0), S(1.6 * s, .32 * s, 1.6 * s)), b), cyl(M(m, T(0, .42 * s, 0), S(1.72 * s, .26 * s, 1.72 * s)), hexc('f0dcc0') if tk else hexc('5a2c14')),
        box(M(m, T(0, .6 * s, 0), Ry(.4), S(1.4 * s, .08 * s, 1.4 * s)), hexc('ffc62a'), .15, 0), cyl(M(m, T(0, .7 * s, 0), S(1.85 * s, .1 * s, 1.85 * s)), hexc('5fc23a'), .05), ball(M(m, T(0, .8 * s, 0), S(1.7 * s, 1.15 * s, 1.7 * s)), b, .05)]
    return o + [ball(M(m, T(x * s, (1.32 - .28 * (x * x + z * z)) * s, z * s), S(.13 * s, .07 * s, .13 * s)), hexc('fff0cc')) for x, z in ((0, .2), (.35, .1), (-.3, .3), (.1, .5), (-.4, -.1), (.4, .42), (-.1, -.2))] + ([ball(M(m, T(.75 * s, .9 * s, .55 * s), S(.75 * s)), hexc('fff6e2')), ] if bite else [])
def bhand(s=1.0, **k): return lambda h: burger(M(h, T(0, -.1, .5), Rx(-1.2)), s, **k)
def fc(w, dz, sg, a=40, b=37, h=8, up=.1, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
HEE = lambda t, k=0: dict(mouth='grin', eyes='happy', hroll=.16 * math.sin(t * 16 + k), jump=.18 * abs(math.sin(t * 16 + k)))
def feast(big=True):
    o = tbl(Z) + turkey(M(T(0, 2.45, Z - .1), S(.62))) if big else tbl(Z)
    for x in (-2.7, 2.7): o += dinner(M(T(x, 2.36, Z + .2), S(.5)), .7, 3)
    return o + ([ball(M(T(x, 2.55, Z + .8), S(.42)), hexc('5fae3a')) for x in (-1.6, -1.25, 1.3, 1.65)] if big else [])

def s_hook(t, d, G):
    sg = t / d; b = sg > .56
    items = kitchen(t) + feast()
    items += character(M(T(-1.75, .7, Z - 2.3), Ry(.12)), MUM0, dict(mouth='grin' if not b else 'flat', eyes='tired' if not b else 'wide', sweat=True, larm=(.1, .05), rarm=(.9, .5) if not b else (.1, .03)), t)
    items += character(M(T(1.65, .7, Z - 2.1), Ry(-.1)), GD, dict(HEE(t), larm=(1.2, .1), rarm=(1.2, .1)) if b else dict(DOWN, mouth='flat', eyes='look', look=(-.3, -1), hpitch=.12), t)
    c = fc(3.0, Z - 1.2, sg, 40, 34, 8.4, .15)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('CHRISTMAS DINNER: DAY 3', 250, size=60)] if not b else [bub(c, (1.65, 6.6, Z - 2.1), 'I WANT|A BURGER', 'say', 84)], cap_y=1600)
def s_list(t, d, G):
    sg = t / d; b = sg > .66
    items = kitchen(t) + feast()
    if not b:
        items += character(M(T(0, .7, Z - 2.2)), MUM0, dict(mouth='open', talk=1, eyes='wide', brows='sad', larm=(1.1 + .3 * math.sin(t * 9), .5), rarm=(1.1 - .3 * math.sin(t * 9), .5)), t)
        n = min(3, int(sg / .165)); ov = [(ui.label_tag(x, bg=(255, 255, 255), size=62), 540 + (-190, 200, -150, 90)[i], 210 + i * 105, 1.0, pop(t, i * .165 * d)) for i, x in enumerate(('TURKEY', 'STUFFING', 'SPROUTS', '9 KINDS OF POTATO')) if i <= n]
        return dict(items=items, cam=fc(2.5, Z - 1.2, sg, 40, 37, 8.0, .15), env=kenv(), ov=ov, cap_y=1600)
    items += character(M(T(0, .75, Z - 2.0)), GD, dict(HEE(t), larm=(1.3, .1), rarm=(1.3, .1)), t)
    return dict(items=items, cam=cam((0, 6.0, Z + 6.2), (0, 5.2, Z - 2), lerp(44, 34, ease((sg - .66) / .34))), env=kenv(), ov=[st('HEHE', t, d * .82, size=150, y=290)] if sg > .82 else [], cap_y=1600)
def s_spread(t, d, G):
    sg = t / d; n = 0 if sg < .27 else 1 if sg < .54 else 2
    items = lounge_(t)
    if n == 0: items += character(M(T(0, 0, .8)), NAN0, dict(HEE(t), larm=(.1, .05), rarm=(2.7, .2)), t); c = fc(1.9, .8, sg * 3, 38, 35, 6.8)
    elif n == 1: items += dog(M(T(0, 0, .9), Ry(-.3), S(1.45)), t) + burger(M(T(2.0, 0, 2.2)), .01); c = cam((0, 4.6, 14.5), (0, 3.2, 1), 40)
    else:
        items += character(M(T(0, 0, .8)), VIC, dict(HEE(t), larm=(1.3, .2), rarm=(1.3, .2)) if sg > .76 else dict(DOWN, mouth='smile', eyes='open'), t) + [box(M(T(0, 3.72, 1.34), S(.42, .28, .06)), WHITE, .2, 0)] * (sg <= .76); c = fc(2.2, .8, sg - .3, 39, 37, 7.6)
    ov = [bub(c, ((0, 5.9, .8), (.3, 5.1, 2.4), (0, 6.1, .8))[n], ('I WANT|A BURGER', 'WOOF|HEHE', 'I WANT|A BURGER')[n], 'say', 78)] if n < 2 or sg > .74 else [tag('THE VICAR (JUST POPPED IN)', 260, size=54)]
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1600)
def s_choice(t, d, G):
    items = kitchen(t) + feast(True)
    for x, s, k in ((-2.7, NAN0, 0), (0, GD, 1), (2.7, DAD0, 2)): items += character(M(T(x, .7, Z - 2.2), Ry(-.06 * x)), s, dict(HEE(t, k), larm=(1.3, .1), rarm=(1.3, .1)), t)
    return dict(items=items, cam=frame_cam([(-3.4, 0, Z - 1), (3.4, 0, Z - 1)], (0, .12, 1), fov=42, margin=1.25, height=7.8, lift=-2.2), env=kenv(), ov=[C.choice_ov(t, d, 'He wants a burger!', 'Buy him one', 'Hide the turkey in a bun', t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .58
    if not b:
        items = ground(hexc('dfe6f0')) + road(-1, 200, 9, snowy=True) + snow(t, (0, 0, 0), 60, 18)
        items += [box(M(T(0, 5.0, -10), S(13, 10, 4)), hexc('c23a2a'), 0, .2), box(M(T(0, 3.0, -7.9), S(10, 4.4, .2)), (.1, .1, .16), .1, 0), box(M(T(0, 8.0, -7.8), S(11, 2.4, .4)), hexc('ffd23a'), .5, .1)] + burger(M(T(0, 10.0, -9.0)), 2.2)
        items += [i for x in (-13, 13) for i in tree_pine(x, -9, 1.3, snow=True)]
        k = ease(sg / .4); cx = lerp(-9, 0, k)
        items += car(cx, -.6, hexc('2f7de0'), rot=math.pi / 2, roof=False) + character(M(T(cx + .3, .9, -.2), Ry(.25)), GD, dict(HEE(t), lleg=-1.5, rleg=-1.5, larm=(.8, .1), rarm=(.8, .1)), t) + character(M(T(cx - 2.0, .9, -.6), Ry(.25)), DAD0, dict(mouth='flat', eyes='tired', lleg=-1.5, rleg=-1.5, larm=(1.2, .05), rarm=(1.2, .05)), t)
        return dict(items=items, cam=cam((0, 6.6, 19.5), (0, 5.6, -4), 48), env=env(nightenv(), sun_col=(.7, .66, .82), amb_sky=(.56, .54, .68)), ov=[C.banner_ov(t, 'A', 'Buy him one', y=140)] + ([st('SHUT', t, d * .2, size=150, y=640)] if sg > .2 else []), cap_y=1600)
    q = sg > .74
    items = lounge_(t) + character(M(T(0, 0, .9)), GD, dict(mouth='flat', eyes='tired' if q else 'open', larm=(.1, .05), rarm=(1.5, .25), rprop=bhand(.95, bite=True), hyaw=.0 if not q else .25 * math.sin(t * 7)), t)
    c = fc(2.0, .9, sg, 39, 35, 7.2)
    return dict(items=items, cam=c, env=cosy(t), ov=[C.banner_ov(9, 'A', 'Buy him one', y=140)] + ([bub(c, (0, 5.7, .9), "DON'T LIKE|BURGERS", 'say', 78)] if q else []), cap_y=1600)
def s_B(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = kitchen(t) + tbl(Z) + burger(M(T(-.0, 2.36, Z + .2)), 1.35, tk=True) + [box(M(T(s * .95, 2.85, Z + .35), Rz(-s * .9), S(.3, .9, .3)), hexc('b5662a'), 0, .12) for s in (-1, 1)]
        items += character(M(T(0, .7, Z - 2.1)), GD, dict(mouth='flat', eyes='look', look=(0, -1), hpitch=.16, brows='angry', larm=(.1, .05), rarm=(1.75, -.5) if sg > .3 else (.1, .05), rprop=(lambda h: [box(M(h, T(0, .1, .25), S(.5, 1.1, .16)), BLACK, 0, .05)]) if sg > .3 else None), t)
        return dict(items=items, cam=fc(2.3, Z - 1, sg, 39, 36, 7.6, .16), env=kenv(), ov=[C.banner_ov(t, 'B', 'Hide the turkey in a bun', y=140)], cap_y=1600)
    items = lounge_(t); hee = sg > .72; bl = int(t * 2.4) % 2
    for x, k in ((-1.5, 0), (1.5, 2)): items += character(M(T(x, 0, .8), Ry(-.08 * x)), COP if k == 0 else dict(COP, skin=SKIN, seed=1223), dict(HEE(t, k), larm=(1.3, .15), rarm=(1.3, .1)) if hee else dict(DOWN, mouth='flat', eyes='open'), t)
    c = fc(2.7, .8, sg, 40, 37, 8.0)
    e = cosy(t); e = env(e, amb_sky=(.5, .46, .6) if bl else (.6, .46, .48))
    return dict(items=items, cam=c, env=e, ov=[C.banner_ov(9, 'B', 'Hide the turkey in a bun', y=140)] + ([bub(c, (0, 6.7, .8), 'WE WANT|A BURGER', 'say', 78)] if hee else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; b = sg > .42; e = sg > .84
    items = kitchen(t) + tbl(Z)
    for i in range(3): items += [cyl(M(T(-2.4 + i * 2.4, 2.4, Z + .1), S(2.1, .1, 2.1)), WHITE)] + burger(M(T(-2.4 + i * 2.4, 2.44, Z + .1)), .95)
    items += character(M(T(-1.75, .7, Z - 2.3), Ry(.12)), MUM0, dict(mouth='grin' if not b else 'flat', eyes='happy' if not b else 'tired' if e else 'wide', larm=(.1, .05), rarm=(.9, .5) if not b else (.1, .03)), t)
    items += character(M(T(1.65, .7, Z - 2.1), Ry(-.1)), GD, dict(HEE(t), larm=(1.2, .1), rarm=(1.2, .1)) if b else dict(DOWN, mouth='flat', eyes='look', look=(-.3, -1), hpitch=.12), t)
    c = fc(3.0, Z - 1.2, sg, 40, 36, 8.4, .15)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('NEXT YEAR: ONLY BURGERS', 250, size=60)] if not b else [bub(c, (1.65, 6.6, Z - 2.1), 'I WANT|A TURKEY', 'say', 84)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] Mum's been cooking Christmas dinner for three days. And Grandad goes, [up] I want a burger. Hee hee.", fn=s_hook, music=1.0, pad=.15, sfx=P((.02, 'pop', .4), (.56, 'boom', .6))),
    dict(say="[fast] There's turkey, stuffing, sprouts, nine kinds of potato. [up] I want a burger. Hee hee.", fn=s_list, music=.9, pad=.15, sfx=P((.02, 'pop', .4), (.18, 'pop', .4), (.34, 'pop', .4), (.5, 'pop', .4), (.67, 'power_down', .4), (.82, 'ding', .5))),
    dict(say="[n] Now Nan's doing it. The dog's doing it. The vicar only popped in. [flat] He wants one as well.", fn=s_spread, music=1.1, pad=.2, sfx=P((.02, 'whoosh', .4), (.27, 'pop', .5), (.54, 'door', .5), (.76, 'ding', .5))),
    dict(say="[drama] You choose. [n] A, buy him a burger. B, hide the turkey in a bun. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, everything's shut. Four hours in the car. One bite. [flat] He doesn't like burgers.", fn=s_A, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.2, 'thud', .7), (.6, 'snap', .5), (.75, 'sad_trombone', .5))),
    dict(say="[n] If you picked B, he's rung the police. [flat] They want a burger as well. [up] Hee hee.", fn=s_B, music=1.0, pad=.2, sfx=P((.02, 'whoosh', .4), (.25, 'buzz', .4), (.5, 'door', .6), (.73, 'boom', .5))),
    dict(say="[n] Next year, Mum makes only burgers. Grandad goes, [up] I want a turkey. Hee hee. [n] So now,", fn=s_loop, music=1.0, pad=.0, sfx=P((.02, 'ding', .4), (.43, 'boom', .6))),
]
