"""Short 149 — 'Say your stupid line' trend (everyone has one predictable catchphrase), family Christmas Eve edition. 'Everyone in my family has one stupid line. Say your stupid line.' Dad: 'Who's touched the heating?'; Nan: 'Ooh, just a little bit' (she has the biggest bit); Grandad: 'Is this the one with him in?' (it's the news). YOU CHOOSE my little brother's line: A 'I'm not even hungry' (he's on his fourth plate) / B 'I didn't do it' (he's wearing the tree). Then Mum looks at me and says, go on then. 'Because' loops into 'Everyone in my family has one stupid line.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge, lounge_env
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v135 import radiator
from lib4 import pudding

OUTFILE = 'Short 149 - Say Your Stupid Line.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1490; HANDHELD = True; GRADE = True
CAP_FIX = {'Three, two, one.': '3, 2, 1.', 'fourth plate.': '4th plate.'}
HIGHLIGHT = ['stupid', 'line', 'line.', 'heating', 'little', 'biggest', 'news', 'hungry', 'plate', 'tree', 'mum', 'dad', 'nan', 'grandad']

MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
BRO = dict(skin=SKIN, shirt=hexc('3aa65a'), sleeve=hexc('3aa65a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('d9a441'), 'spiky'), scale=.62, seed=1491)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def quote(txt, t, t0, y=470): return (ui.stamp('"' + txt + '"', bg=(255, 255, 255), fg=(20, 20, 20), size=64, rot=0), 540, y, 1.0, pop(t, t0))
def who(txt): return (ui.stamp(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=90, rot=-3), 540, 300)
def fc(w, dz, sg, a=40, b=36, h=5.0, m=1.3): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, .1, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h * 1.4)
def tv(x, z, col=(.3, .5, .9)): return [box(M(T(x, 3.2, z), S(5.2, 3.0, .4)), hexc('1a1a1e'), 0, .05), box(M(T(x, 3.2, z + .22), S(4.8, 2.6, .05)), col, .8, 0), box(M(T(x, 1.0, z), S(3.0, 2.0, 1.4)), hexc('5a3a22'), 0, .05)]
def table(x, z): return [box(M(T(x, 1.6, z), S(4.4, .3, 2.6)), hexc('6a4a2a'), 0, .05)] + [box(M(T(x + q * 1.9, .75, z), S(.3, 1.5, .3)), hexc('5a3a22')) for q in (-1, 1)]
def plates(x, y, z, n): return [i for k in range(n) for i in [cyl(M(T(x, y + .14 * k, z), S(1.5, .12, 1.5)), WHITE, .1), cyl(M(T(x, y + .14 * k + .08, z), S(1.0, .05, 1.0)), hexc(('a0703a', '5fae3a', 'e8b830', 'c0602a')[k % 4]))]]

def s_hook(t, d, G):
    sg = t / d; items = lounge(t)
    for i, (sty, x) in enumerate(((DAD0, -3.6), (NAN0, -1.2), (GRAN, 1.2), (BRO, 3.4))):
        items += character(M(T(x, 0, 2.4), Ry(-.08 * x)), sty, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(4.0, 2.4, sg, 40, 36, 4.6, 1.2), env=lenv(), ov=[st('SAY YOUR', t, .05, size=110, y=300, rot=-3)] + ([st('STUPID LINE', t, d * .5, size=110, y=460, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = lounge(t) + radiator(2.4, -1.0)
    items += character(M(T(-.6, 0, 1.6), Ry(.25)), DAD0, dict(mouth='open', talk=1, eyes='wide', larm=(.1, .05), rarm=(1.5, .5)), t)
    return dict(items=items, cam=fc(2.0, 1.6, sg), env=lenv(), ov=[who('DAD')] + ([quote("WHO'S TOUCHED THE HEATING?", t, d * .25)] if sg > .25 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .55; items = lounge(t) + table(1.4, 2.6)
    items += pudding(M(T(1.4, 1.75, 2.6), S(2.2 if b else 1.0)))
    items += character(M(T(-1.6, 0, 2.8), Ry(.4)), NAN0, dict(mouth='grin' if b else 'smile', eyes='happy', larm=(.1, .05), rarm=(.9, .2)), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg), env=lenv(), ov=[who('NAN')] + ([quote('OOH, JUST A LITTLE BIT', t, d * .15)] if sg > .15 else []) + ([st('THE BIGGEST BIT', t, d * .55, size=80, y=600, bg=(220, 40, 40))] if b else []), cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; b = sg > .6; items = lounge(t) + tv(2.4, -.6, (.8, .2, .2) if b else (.3, .5, .9))
    items += character(M(T(-.8, 0, 2.2), Ry(.45)), GRAN, dict(mouth='open', talk=1, eyes=L, larm=(.1, .05), rarm=(1.3, .4)), t)
    return dict(items=items, cam=fc(2.6, 1.6, sg), env=lenv(), ov=[who('GRANDAD')] + ([quote('IS THIS THE ONE WITH HIM IN?', t, d * .2)] if sg > .2 else []) + ([st("IT'S THE NEWS", t, d * .6, size=84, y=600, bg=(220, 40, 40))] if b else []), cap_y=1600)
def s_choice(t, d, G):
    items = lounge(t) + character(M(T(0, 0, 2.4)), BRO, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.2, 2.4, .5, 40, 40, 4.0, 1.6), env=lenv(), ov=[C.choice_ov(t, d, "Little brother's line?", "I'm not even hungry", "I didn't do it", t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; n = 1 + min(3, int(sg * 5)); items = lounge(t) + table(0, 3.6) + plates(0, 1.85, 3.9, n) + [box(M(T(-1.4 + .9 * i, 1.85, 4.2), S(.9, .1, .9)), hexc('d42a2a'), .1) for i in range(0)]
    items += character(M(T(0, 0, 1.8)), BRO, dict(mouth='grin', eyes='happy', larm=(1.0, .2), rarm=(1.0, .2)), t)
    return dict(items=items, cam=cam((0, 5.2, 12.5), (0, 2.6, 2.6), 40), env=lenv(), ov=[C.banner_ov(t, 'A', "I'm not even hungry", y=140)] + ([st('PLATE %d' % n, t, d * .4, size=100, y=420, bg=(220, 40, 40))] if sg > .4 else []), cap_y=1600)
def s_B(t, d, G):
    sg = t / d; items = lounge(t, tree=False) + [(k, M(T(0, 2.9, .2), a)) + tuple(r) for k, a, *r in tree_pine(0, 2.6, .32, lights=True, t=t)] + [box(M(T(0, 1.9 - .5 * i, 2.95), Rz(.4 * (-1) ** i), S(1.7, .14, .14)), hexc(('e8b830', 'd42a2a', 'c0c0d0')[i]), .4, .03) for i in range(3)]
    items += character(M(T(0, 0, 2.6)), BRO, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=cam((0, 4.2, lerp(13, 11.5, ease(sg))), (0, 2.8, 2.4), 40), env=lenv(), ov=[C.banner_ov(t, 'B', "I didn't do it", y=140)] + ([st("HE'S WEARING THE TREE", t, d * .45, size=70, y=420, bg=(40, 120, 220))] if sg > .45 else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; items = lounge(t)
    items += character(M(T(-.8, 0, 2.2), Ry(.2)), MUM0, dict(mouth='open' if sg < .6 else 'smile', talk=1 if sg < .6 else 0, eyes=L, larm=(.1, .05), rarm=(1.5, .5)), t)
    return dict(items=items, cam=fc(1.6, 2.2, sg, 40, 34), env=lenv(), ov=[who('MUM')] + ([quote('GO ON THEN.', t, d * .35)] if sg > .35 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] Everyone in my family has one stupid line. [up] Say your stupid line.", fn=s_hook, music=1.0, pad=.3, sfx=P((.02, 'boom', .5), (.5, 'riser', .3))),
    dict(say="[flat] Dad. [n] Who's touched the heating?", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.25, 'ding', .4))),
    dict(say="[flat] Nan. [n] Ooh, just a little bit. [flat] She has the biggest bit.", fn=s_nan, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.55, 'boom', .5))),
    dict(say="[flat] Grandad. [n] Is this the one with him in? [flat] It's the news.", fn=s_gran, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.6, 'scratch', .4))),
    dict(say="[n] You choose my little brother's line. A, I'm not even hungry. B, I didn't do it. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.3, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, he's not even hungry. [flat] He's on his fourth plate.", fn=s_A, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.4, 'pop', .5), (.6, 'pop', .5), (.8, 'pop', .5))),
    dict(say="[n] If you picked B, he didn't do it. [flat] He's wearing the tree.", fn=s_B, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.45, 'boom', .5))),
    dict(say="[n] Then Mum looks at me and says, go on then. [flat] Because", fn=s_loop, music=.9, pad=.0, sfx=P((.02, 'pop', .4), (.35, 'ding', .4))),
]
