"""Short 138 — 'Goo goo ga ga' chocolate Santa wrapper trend (crumpled foil Santa that crawls up the bed at night), Christmas edition. Someone ate every chocolate off the Christmas tree and hung the empty wrappers back up: my little brother. At three AM the chocolate Santa wrapper crawls up his bed ('goo goo ga ga'), then all forty wrappers climb down off the tree. YOU CHOOSE: A he tells Mum (she isn't cross: she ate the whole selection box, her wrappers are coming too) / B he blames the dog (the dog eats all forty; now the dog says goo goo ga ga). In the morning Mum looks at the tree and says, loops into 'Someone ate every chocolate off the Christmas tree.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, lounge
from v19 import pop
from v64 import tag, st
from v123 import dg
from v126 import room_bed, BEDN
from v90 import cosy

OUTFILE = 'Short 138 - Goo Goo Ga Ga Wrappers.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 120; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1380; HANDHELD = True; GRADE = True
CAP_FIX = {'three AM': '3AM', 'forty': '40'}
HIGHLIGHT = ['chocolate', 'wrappers', 'brother', 'yet', 'crawling', 'santa', 'goo', 'ga', '40', 'mum', 'dog', 'selection', 'box', 'tree']

BRO = dict(skin=SKIN, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('d9a441'), 'spiky'), scale=.72, seed=1381)
PJ = dict(BRO, shirt=hexc('3aa65a'), sleeve=hexc('3aa65a'), stripe=hexc('ffd23a'))
MUM0 = dict(MUM, sleeve=MUM['shirt'])
L = 'look'
RED = hexc('d42a2a'); GOLD = hexc('e8b830'); FOIL = (hexc('d42a2a'), hexc('e8b830'), hexc('2f8de0'), hexc('3aa65a'))
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)

def wrapc(m, t, s=1.0, ph=0.0, col=RED, walk=1.0):
    """crumpled chocolate Santa foil wrapper with spindly legs, faces +z"""
    b = M(m, S(s), T(0, .12 * abs(math.sin(t * 10 + ph)) * walk, 0))
    o = [ball(M(b, T(0, 1.3, 0), S(.72, .9, .55)), col, .95), ball(M(b, T(.25, 1.55, .2), S(.35, .3, .3)), col, .95), ball(M(b, T(-.3, 1.0, .18), S(.3, .35, .28)), col, .95)]
    o += [ball(M(b, T(0, 2.25, .02), S(.46)), hexc('f2d6b0'), .3), ball(M(b, T(0, 2.05, .25), S(.42, .3, .26)), WHITE, .6), box(M(b, T(.05, 2.72, 0), Rz(.35), S(.42, .55, .42)), col, .95, .12), ball(M(b, T(.2, 3.0, 0), S(.14)), WHITE, .4)]
    o += [ball(M(b, T(q * .16, 2.33, .4), S(.075)), BLACK, .1) for q in (-1, 1)]
    for i in range(6):
        sd = 1 if i % 2 else -1; zz = (-.3, 0, .3)[i // 2]; a = sd * (1.0 + .3 * math.sin(t * 12 * walk + i * 1.7 + ph))
        o.append(box(M(b, T(sd * .35, 1.3, zz), Rx(.4 * zz), Rz(a), T(0, -1.0, 0), S(.06, 2.0, .06)), GOLD, .9, 0))
    return o
def hang(x, y, z, c, s=1.0): return [ball(M(T(x, y, z), S(.28 * s, .4 * s, .1 * s)), c, .95), box(M(T(x, y + .45 * s, z), S(.03, .4, .03)), GOLD, .8, 0)]
def tree_w(t, n=40, x=0, z=-1.5):
    o = tree_pine(x, z, 1.05, lights=True, t=t)
    for i in range(n):
        tier = i % 5; w = (5, 4.0, 3.0, 1.9, 1.0)[tier]; y = (2.2, 3.6, 4.9, 6.0, 6.9)[tier] * 1.05; a = i * 2.39
        if math.sin(a) < -.2: continue
        o += hang(x + math.cos(a) * w * .64 * 1.05, y - .7, z + math.sin(a) * w * .64 * 1.05 + .2, FOIL[i % 4], 1.4)
    return o
def room(t): return lounge(t, tree=False, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
def handful(h): return [ball(M(h, T(.15 * math.cos(i * 2), -.1 + .12 * i, .4 + .1 * math.sin(i * 2)), S(.22, .26, .1)), FOIL[i % 4], .95) for i in range(5)]
def selbox(m): return [box(M(m, S(2.6, .3, 1.8)), hexc('5a2a8a'), .2, .05)] + [ball(M(m, T(-.9 + .45 * (i % 5), .3, -.5 + .5 * (i // 5)), S(.26, .14, .22)), FOIL[i % 4], .95) for i in range(15)]
def NIGHT(t): return env(cosy(t), sun_col=(.42, .42, .6), amb_sky=(.36, .37, .55), amb_gnd=(.2, .18, .22))
def clock(txt): return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 90, 60), size=120), 540, 300)

def s_tree(t, d, G):
    sg = t / d; b = sg > .55
    items = room(t) + tree_w(t) + character(M(T(3.0, 0, 1.4), Ry(-.4)), BRO, dict(mouth='flat' if b else 'smile', eyes=L, larm=(.1, .05), rarm=(.1, .05), hyaw=-.3 if b else 0), t)
    return dict(items=items, cam=fc(3.4, .2, sg, 42, 38, 9.0, .1), env=cosy(t), ov=[st('EMPTY', t, d * .55, size=150, y=300)] if b else [], cap_y=1600)
def s_bro(t, d, G):
    sg = t / d
    items = room(t) + tree_w(t, x=-5, z=-4) + character(M(T(0, 0, 1.6)), BRO, dict(mouth='grin', eyes='happy' if sg < .5 else L, larm=(.1, .05), rarm=(1.3, .3), rprop=handful), t)
    return dict(items=items, cam=fc(1.5, 1.6, sg, 40, 35, 4.4, .1), env=cosy(t), ov=[tag('LITTLE BROTHER', 300, size=80)] + ([st('MUM: NOT NOTICED', t, d * .55, size=70, y=470, bg=(40, 140, 80))] if sg > .55 else []), cap_y=1600)
def kid_bed(t, mouth='flat', eyes='wide'):
    return room_bed(t) + character(M(T(0, 2.0, -1.6)), PJ, dict(lleg=-1.5, rleg=-1.5, jump=-1.4, mouth=mouth, eyes=eyes, larm=(.75, -.1), rarm=(.75, -.1)), t) + [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)]
def s_bed(t, d, G):
    sg = t / d; z = lerp(4.6, 1.6, ease(sg))
    items = kid_bed(t, 'flat' if sg < .5 else 'shock', L if sg < .5 else 'wide') + wrapc(M(T(.4, 2.7 if z < 3.1 else 2.7 * max(0, (4.6 - z) / 1.5), z), Ry(math.pi)), t, .7)
    return dict(items=items, cam=cam((0, 6.4, lerp(13.5, 11.5, ease(sg))), (0, 3.3, -.2), 40), env=BEDN(t), ov=[clock('03:00')], cap_y=1600, vig=.5)
def s_close(t, d, G):
    sg = t / d; k = ease(min(1, sg * 1.3))
    items = kid_bed(t, 'shock', 'wide') + wrapc(M(T(1.5, 2.7, lerp(2.2, 3.4, k)), Ry(-.3)), t, .6, walk=1 - k * .7)
    c = cam((.7, lerp(5.0, 4.8, k), lerp(10.5, 8.4, k)), (.7, lerp(3.8, 4.0, k), 1.0), 44)
    return dict(items=items, cam=c, env=BEDN(t), ov=[st('GOO GOO GA GA', t, d * .5, size=96, y=320, bg=(20, 20, 30))] if sg > .5 else [], cap_y=1600, vig=.6, shake=.05 if sg > .5 else 0)
def s_army(t, d, G):
    sg = t / d; n = int(40 * min(1, sg * 1.6)); items = room(t) + tree_w(t, 40 - n)
    for i in range(min(n, 18)):
        a = i * 2.39; r = 2.6 + (i % 5) * .9; x = math.cos(a) * r; z = -1.5 + abs(math.sin(a)) * r * .9 + .6
        items += wrapc(M(T(x, 0, z), Ry(.3 * math.sin(i))), t, .42, i, FOIL[i % 4])
    return dict(items=items, cam=fc(4.2, .8, sg, 42, 38, 8.6, .12), env=NIGHT(t), ov=[(ui.label_tag('WRAPPERS: %d' % n, bg=(20, 20, 30), fg=(255, 210, 60), size=80), 540, 300)], cap_y=1600, vig=.5)
def s_choice(t, d, G):
    items = kid_bed(t, 'shock', 'wide')
    for i in range(5): items += wrapc(M(T(-2.4 + 1.2 * i, 2.7, 3.0 + .3 * (i % 2)), Ry(math.pi)), t, .42, i, FOIL[i % 4])
    return dict(items=items, cam=cam((0, 7.4, 14.5), (0, 3.6, -.2), 42), env=BEDN(t), ov=[C.choice_ov(t, d, 'The wrappers want answers.', 'Tell Mum', 'Blame the dog', t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300, vig=.4)
def s_A(t, d, G):
    sg = t / d; b = sg > .45; bn = [C.banner_ov(t, 'A', 'Tell Mum', y=140)]
    items = room(t) + tree_w(t, 0, x=-5, z=-4) + character(M(T(-1.6, 0, 1.4), Ry(.4)), MUM0, dict(mouth='grin' if not b else 'flat', eyes='happy' if not b else 'wide', larm=(.1, .05), rarm=(1.2, .3)), t)
    items += character(M(T(1.8, 0, 1.6), Ry(-.4)), PJ, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05)), t) + selbox(M(T(-1.6, .2, 3.4)))
    if b:
        for i in range(4): items += wrapc(M(T(-3.4 + 1.0 * i, 0, lerp(7, 3.8, ease((sg - .45) / .55)) + .3 * (i % 2)), Ry(math.pi)), t, .38, i, FOIL[i % 4])
    return dict(items=items, cam=fc(3.0, 1.6, sg, 41, 37, 6.0, .1), env=NIGHT(t), ov=bn + ([st('SELECTION BOX: EMPTY', t, d * .45, size=64, y=470)] if b else []), cap_y=1600)
def s_B(t, d, G):
    sg = t / d; b = sg > .5; bn = [C.banner_ov(t, 'B', 'Blame the dog', y=140)]
    o, _ = dg(M(T(0, 0, 1.2)), t, c=hexc('c98a4a'), dk=hexc('6a4424'), mz=hexc('e8c8a0'), sit=True, s=1.6, hy=.0, mouth=handful if b else None, eyes='open', happy=b)
    items = room(t) + tree_w(t, 0, x=-5, z=-4) + o
    if not b:
        for i in range(4): items += wrapc(M(T(-2.4 + 1.6 * i, 0, lerp(-3, -.6, ease(sg * 2)))), t, .4, i, FOIL[i % 4])
    return dict(items=items, cam=fc(2.6, 1.0, sg, 40, 36, 5.6, .1), env=NIGHT(t), ov=bn + ([st('GOO GOO GA GA', t, d * .8, size=90, y=470, bg=(20, 20, 30))] if sg > .8 else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d
    items = room(t) + tree_w(t) + character(M(T(2.8, 0, 1.6), Ry(-.5)), MUM0, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05), hyaw=-.4), t)
    return dict(items=items, cam=fc(3.4, .2, sg, 42, 38, 9.0, .1), env=cosy(t), ov=[tag('THE NEXT MORNING', 300, size=80)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[whisper] Someone ate every chocolate off the Christmas tree. [flat] And hung the wrappers back up.", fn=s_tree, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.55, 'boom', .7))),
    dict(say="[n] It was my little brother. [flat] Mum hasn't noticed. Yet.", fn=s_bro, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.6, 'ding', .5))),
    dict(say="[whisper] But at three AM, something's crawling up his bed.", fn=s_bed, music=.6, pad=.3, sfx=P((.02, 'thud', .3), (.6, 'scratch', .5))),
    dict(say="[flat] It's the chocolate Santa wrapper. [whisper] Goo goo ga ga.", fn=s_close, music=.6, pad=.4, sfx=P((.02, 'riser', .5), (.5, 'boom', .8))),
    dict(say="[drama] Then all forty wrappers climb down off the tree.", fn=s_army, music=1.1, pad=.3, sfx=P((.02, 'scratch', .5), (.4, 'scratch', .5), (.7, 'boom', .6))),
    dict(say="[n] You choose. A, he tells Mum. B, he blames the dog. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, Mum's not cross. [flat] She ate the selection box. Her wrappers are coming too.", fn=s_A, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.45, 'scratch', .6), (.8, 'sad_trombone', .4))),
    dict(say="[n] If you picked B, [flat] the dog eats all forty. [whisper] Now the dog says goo goo ga ga.", fn=s_B, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.5, 'pop', .6), (.8, 'boom', .6))),
    dict(say="[n] In the morning, Mum looks at the tree. [flat] And says,", fn=s_loop, music=1.0, pad=.0, sfx=P((.02, 'riser', .3),)),
]
