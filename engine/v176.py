"""Short 176 — 'If y'all ain't matching, y'all ain't together' trend (matching pyjamas), family after-Christmas edition: 'Where I'm from, if you ain't matching, you ain't together.' Dad and the dog (same jumper, same face); Nan and Grandad (same slippers since nineteen seventy-one); Mum and the turkey (both stuffed); little brother and the curtains (nobody's seen him since Tuesday). YOU CHOOSE who I match: A the Christmas tree (Grandad put four presents under me, one's socks) / B the fridge (everyone keeps opening me for cheese). Nobody's matching me, so I'm not together with anyone. Then Grandad walks in: same pyjamas, same bed hair, he's been on my team the whole time. 'Told you. Because,' loops into 'Where I'm from...' ~32s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v123 import dg, SPOT, arm
from v163 import turkey
from v145 import fc

OUTFILE = 'Short 176 - If You Aint Matching.mp4'
HOOK = None
MUSIC = 'party'; BPM = 116; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1760; HANDHELD = True; GRADE = True
CAP_FIX = {'nineteen seventy-one.': '1971.', 'Three, two, one.': '3, 2, 1.', 'four presents': '4 presents'}
HIGHLIGHT = ['matching,', 'matching', 'together.', 'dog.', 'face.', 'slippers.', '1971.', 'turkey.', 'stuffed.', 'curtains.', 'tuesday.', 'tree.', 'fridge.', 'socks.', 'cheese.',
             'me.', 'own.', 'grandad', 'pyjamas.', 'hair.', 'team', 'told']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
def pj(s, c, stripe=WHITE): return dict(s, shirt=hexc(c), sleeve=hexc(c), pants=hexc(c), tie=None, stripe=stripe, jacket=None)
ME = dict(skin=SKIN, shirt=hexc('3a8ad8'), sleeve=hexc('3a8ad8'), pants=hexc('3a8ad8'), stripe=hexc('ffd23a'), hair=(hexc('d9d9d9'), 'spiky'), scale=.8, seed=1761)
GRANME = pj(GRAN, '3a8ad8', hexc('ffd23a')) | dict(hair=(hexc('d9d9d9'), 'spiky'))
DADJ = dict(DAD0, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), stripe=WHITE)
BRO = dict(skin=SKIN, shirt=hexc('7a3a8a'), sleeve=hexc('7a3a8a'), pants=hexc('7a3a8a'), hair=(hexc('6b3a1a'), 'curly'), scale=.68, seed=1762)
TREE_ME = dict(ME, shirt=hexc('1f7a3a'), sleeve=hexc('1f7a3a'), pants=hexc('1f7a3a'), stripe=hexc('ffd23a'),
               head_extra=lambda hd: [box(M(hd, T(0, 1.15, 0), Rz(.785), S(.55, .55, .2)), hexc('ffd23a'), .9, .02)])
FRIDGE_ME = dict(ME, shirt=hexc('eef2f6'), sleeve=hexc('eef2f6'), pants=hexc('eef2f6'), stripe=hexc('9aa4b0'), hair=(hexc('d9d9d9'), 'flat'))
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def room_(t): return lounge(t)
def ok(t, t0, txt='MATCHING', y=450): return st(txt, t, t0, size=100, y=y, bg=GREEN)

def slipper(x, z, col='7a3a2a'): return [box(M(T(x, .3, z), S(1.0, .6, 1.9)), hexc(col), 0, .25), ball(M(T(x, .7, z + .6), S(.5)), hexc('f4f0e6'), .1)]
def curtains(z=-.8, col='7a3a8a'):
    o = []
    for i in range(10):
        x = -4.5 + i * 1.0; o.append(box(M(T(x, 4.2, z + .25 * (i % 2)), S(1.05, 8.4, .4)), hexc(col), 0, .1))
    return o + [box(M(T(0, 8.6, z), S(11, .3, .3)), hexc('3a2a1a'))]
def fridge(x, z, open_=0.0):
    o = [box(M(T(x, 3.1, z), S(3.4, 6.2, 2.6)), hexc('eef2f6'), 0, .12), box(M(T(x - 1.2, 3.4, z + 1.36), S(.15, 1.4, .15)), hexc('9aa4b0'), .3, .03)]
    if open_ > 0: o += [box(M(T(x + 1.7, 3.1, z + 1.3), Ry(-1.4 * open_), T(-1.7, 0, 0), S(3.4, 6.0, .2)), hexc('e4e8ee'), 0, .05), box(M(T(x, 3.1, z + 1.2), S(3.0, 5.6, .1)), (1, .98, .85), .7, 0)]
    return o
def cheese(h): return [cyl(M(h, T(0, -.4, .55), Rx(1.57), S(.8, .3, .8)), hexc('f0c43a'), .1)]
def gifts(x, z, n=4): return [p for i in range(n) for p in gift(M(T(x - 1.6 + i * 1.05, 0, z + .5 * (i % 2))), hexc(('d42a2a', '2f6fd0', 'e8c030', 'c8a8f0')[i]), s=.8)]
def lights(t, x, z):
    o = []
    for i in range(10):
        a = i * 1.3; y = .9 + i * .33; on = (int(t * 4) + i) % 3 != 0
        o.append(ball(M(T(x + .95 * math.sin(a), y, z + .55 + .3 * math.cos(a)), S(.2)), hexc(('ff3030', 'ffd23a', '30c0ff')[i % 3]), 1.0 if on else .2))
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t)
    for x, sty, yw in ((-1.8, pj(MUM0, 'd42a2a'), .3), (1.8, pj(DAD0, 'd42a2a'), -.3)):
        items += character(M(T(x, 0, 2.0), Ry(yw)), sty, P_(mouth='flat', eyes='open', larm=(1.6, .1) if x > 0 else (.1, .05), rarm=(1.6, .1) if x < 0 else (.1, .05), hyaw=-.3 * x / 1.8), t)
    ov = [st("IF YOU AIN'T MATCHING", t, .05, size=78, y=300, rot=-3, bg=RED)] + ([st("YOU AIN'T TOGETHER", t, d * .45, size=82, y=440, bg=PURP)] if b else [])
    return dict(items=items, cam=fc(3.0, 2.0, sg, 40, 36, 6.4, .1), env=lenv(), ov=ov, cap_y=1640, flash=.3 if abs(sg - .45) < .03 else 0)
def s_dog(t, d, G):
    sg = t / d; b = sg > .5
    items = room_(t) + character(M(T(-1.6, 0, 2.0), Ry(.3)), DADJ, P_(mouth='flat', eyes='tired', larm=(.3, .2), rarm=(.3, .2)), t)
    items += dg(M(T(1.8, 0, 2.6), Ry(-.3)), t, **SPOT, sit=True, s=1.5, eyes='tired', wag=0, scarf=hexc('c8283a'))[0]
    return dict(items=items, cam=fc(2.8, 2.2, sg, 40, 36, 6.2, .1), env=lenv(), ov=[tag('DAD + THE DOG', 300, size=96)] + ([ok(t, d * .5, 'SAME FACE')] if b else []), cap_y=1640)
def s_nan(t, d, G):
    sg = t / d; b = sg > .4
    items = room_(t) + arm(-2.2, 1.0, '6a3a2a', .2) + arm(2.2, 1.0, 'b05a7a', -.2)
    items += character(M(T(-2.2, 0, 1.2), Ry(.2)), GRAN, dict(SIT, **P_(mouth='smile', eyes='open')), t) + character(M(T(2.2, 0, 1.2), Ry(-.2)), NAN0, dict(SIT, **P_(mouth='smile', eyes='open')), t)
    items += slipper(-2.6, 3.4) + slipper(-1.6, 3.4) + slipper(1.6, 3.4) + slipper(2.6, 3.4)
    return dict(items=items, cam=fc(3.0, 1.6, sg, 40, 36, 4.8, .12), env=lenv(), ov=[tag('NAN + GRANDAD', 300, size=96)] + ([ok(t, d * .4, 'SINCE 1971')] if b else []), cap_y=1640)
def s_mum(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t) + arm(-1.2, .8, '3a5a8a', .15) + character(M(T(-1.2, 0, 1.0), Ry(.15)), MUM0, dict(SIT, **P_(mouth='open', eyes='tired', larm=(.5, -.3), rarm=(.5, -.3))), t)
    items += [box(M(T(2.6, 1.0, 2.2), S(2.6, 2.0, 2.0)), hexc('6b4430'), 0, .05)] + turkey(2.6, 2.0, 2.2, .9)
    return dict(items=items, cam=fc(3.4, 1.4, sg, 40, 36, 5.6, .12), env=lenv(), ov=[tag('MUM + THE TURKEY', 300, size=90)] + ([ok(t, d * .45, 'BOTH STUFFED')] if b else []), cap_y=1640)
def s_bro(t, d, G):
    sg = t / d; b = sg > .5
    items = room_(t) + curtains() + character(M(T(.8, 0, .2)), BRO, P_(mouth='flat', eyes='open' if int(t * 1.5) % 3 else 'closed'), t)
    return dict(items=items, cam=fc(2.2, .2, sg, 40, 36, 4.6, .1), env=lenv(), ov=[tag('BRO + THE CURTAINS', 300, size=80)] + ([ok(t, d * .5, 'SINCE TUESDAY')] if b else []), cap_y=1640)
def s_choice(t, d, G):
    items = room_(t) + character(M(T(0, 0, 2.4)), ME, P_(mouth='smile', eyes='open', larm=(1.2, .3), rarm=(1.2, .3)), t)
    return dict(items=items, cam=fc(2.2, 2.4, 0, 40, 40, 6.4, .1), env=lenv(), ov=[C.choice_ov(t, d, 'Who do I match?', 'The Christmas tree', 'The fridge', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t) + character(M(T(0, 0, 2.2)), TREE_ME, P_(mouth='flat', eyes='open', larm=(1.0, .9), rarm=(1.0, .9)), t) + lights(t, 0, 2.2) + gifts(0, 3.6)
    items += character(M(T(3.4, 0, 2.6), Ry(-.7)), GRAN, P_(mouth='grin', eyes='happy', larm=(.8, .2)), t)
    return dict(items=items, cam=fc(3.0, 2.6, sg, 40, 36, 6.0, .1), env=lenv(), ov=[C.banner_ov(t, 'A', 'The Christmas tree', y=140)] + ([st("ONE'S SOCKS", t, d * .45, size=96, y=440, bg=GREEN)] if b else []), cap_y=1640)
def s_B(t, d, G):
    sg = t / d; b = sg > .5
    items = room_(t) + fridge(-2.4, .6, .3 + .2 * math.sin(t * 3)) + character(M(T(1.0, 0, 2.2)), FRIDGE_ME, P_(mouth='flat', eyes='tired', larm=(1.4, .8)), t)
    items += character(M(T(3.6, 0, 2.6), Ry(-1.0)), DAD0, P_(mouth='grin', eyes='happy', rarm=(1.6, .2), rprop=cheese if b else None), t)
    return dict(items=items, cam=fc(3.6, 2.0, sg, 40, 36, 6.6, .1), env=lenv(), ov=[C.banner_ov(t, 'B', 'The fridge', y=140)] + ([st('CHEESE?', t, d * .5, size=110, y=440, bg=GOLD)] if b else []), cap_y=1640)
def s_alone(t, d, G):
    sg = t / d; items = room_(t) + character(M(T(0, 0, 2.6)), ME, P_(mouth='sad', eyes='tired', hpitch=.2), t)
    return dict(items=items, cam=fc(1.8, 2.6, sg, 40, 36, 4.6, .08), env=lenv(), ov=[st('MATCHING: NOBODY', t, d * .3, size=86, y=300, bg=(90, 90, 100))] if sg > .3 else [], cap_y=1640, vig=.45)
def s_gran(t, d, G):
    sg = t / d; k = ease(min(1, sg * 2.2)); b = sg > .45
    items = room_(t) + character(M(T(-1.4, 0, 2.6), Ry(.4)), ME, P_(mouth='grin' if b else 'shock', eyes='happy' if b else 'wide', larm=(1.6, .5) if b else (.1, .05)), t)
    items += character(M(T(lerp(6, 1.8, k), 0, 2.2), Ry(-.6 - .8 * (1 - k))), GRANME, P_(walk=1 - k, mouth='grin', eyes='happy', rarm=(1.6, .5) if b else (.3, .1)), t)
    return dict(items=items, cam=fc(3.0, 2.4, sg, 40, 36, 6.4, .1), env=lenv(), ov=[tag('SAME PYJAMAS', 300, size=96)] + ([ok(t, d * .45, 'SAME TEAM')] if b else []), cap_y=1640)
def s_loop(t, d, G):
    sg = t / d; items = room_(t) + character(M(T(-1.4, 0, 2.6), Ry(.3)), ME, P_(mouth='smile', eyes='open', larm=(.6, .3)), t) + character(M(T(1.6, 0, 2.4), Ry(-.3)), GRANME, P_(mouth='smile', eyes='open', rarm=(.6, .3)), t)
    return dict(items=items, cam=fc(2.8, 2.4, sg, 40, 37, 6.0, .1), env=lenv(), ov=[st('TOLD YOU', t, .05, size=110, y=300, bg=PURP)], cap_y=1640)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[flat] Where I'm from, if you ain't matching, [n] you ain't together.", fn=s_hook, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.45, 'boom', .4))),
    dict(say="[n] Dad and the dog. [flat] Same jumper. Same face.", fn=s_dog, music=1.0, pad=.1, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] Nan and Grandad. [flat] Same slippers. Since nineteen seventy-one.", fn=s_nan, music=1.0, pad=.1, sfx=P((.4, 'ding', .4),)),
    dict(say="[n] Mum and the turkey. [flat] Both stuffed.", fn=s_mum, music=1.0, pad=.1, sfx=P((.45, 'thud', .5),)),
    dict(say="[n] My brother and the curtains. [flat] Not seen since Tuesday.", fn=s_bro, music=.8, pad=.1, sfx=P((.5, 'scratch', .4),)),
    dict(say="[n] So who do I match? You choose. A, the Christmas tree. B, the fridge. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A. The tree. Four presents under me. [flat] One's socks.", fn=s_A, music=1.1, pad=.1, sfx=P((.05, 'boom', .4), (.5, 'sad_trombone', .3))),
    dict(say="[n] B. The fridge. [flat] Everyone keeps opening me for cheese.", fn=s_B, music=1.0, pad=.1, sfx=P((.05, 'boom', .4), (.5, 'door', .4))),
    dict(say="[sad] But nobody's matching me. So I'm on my own.", fn=s_alone, music=.3, pad=.15, sfx=P()),
    dict(say="[n] Then Grandad walks in. [up] Same pyjamas. Same hair. Same team.", fn=s_gran, music=1.1, pad=.1, sfx=P((.05, 'door', .4), (.45, 'cheer', .4))),
    dict(say="[n] Told you. [fast] Because,", fn=s_loop, music=1.0, pad=.0, sfx=P((.1, 'whoosh', .3),)),
]
