"""Short 125 — 'He has no idea' trend, Dad and Christmas edition. My dad has no idea: he thinks Christmas just happens. 'Ooh, tree's up' (Mum carried it home, on the bus). 'Ooh, what did we get them?' (he's more surprised than we are). YOU CHOOSE: A tell him ('I helped!' He bought the batteries. Wrong size.) / B give Mum the day off (the tree falls over, the sprouts are on fire, the turkey's left, with a suitcase). So Dad does the whole thing himself and cries twice; by January he's forgotten. 'So,' loops into 'My dad has no idea.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v19 import pop
from v64 import tag, st, folk, day_env, bub
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from v108 import tbl, dinner

OUTFILE = 'Short 125 - Dad Has No Idea.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1250; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['idea', 'christmas', 'happens', 'tree', 'bus', 'surprised', 'helped', 'batteries', 'wrong', 'fire', 'turkeys', "turkey's", 'left', 'himself', 'cries', 'forgotten', 'dad', 'mum']

KID = dict(skin=SKIN, shirt=hexc('e8442f'), sleeve=hexc('e8442f'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('4a2a18'), 'curly'), scale=.8, seed=1251)
KID2 = dict(skin=SKIN, shirt=hexc('35b0a0'), sleeve=hexc('35b0a0'), pants=hexc('3a3f4a'), hair=(hexc('8a5a2b'), 'long'), scale=.7, seed=1252)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'], hat=('santa', hexc('d42a2a')))
APR = dict(DAD0, hat=None, head_extra=lambda hd: [box(M(hd, T(0, -1.25, .56), S(1.6, 2.1, .06)), hexc('ff9ac0'), .05, .05), box(M(hd, T(0, -1.5, .6), S(.7, .5, .04)), WHITE, .05, .04)])
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45); Z = 3.4
def fc(w, dz, sg, a=40, b=37, h=8, up=.1, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def stack(h, n=5):
    o = []
    for i in range(n): o += gift(M(h, Rx(1.4), T(-1.1 + .15 * math.sin(i * 2), .3 + i * 1.0, .75), Ry(.3 * math.sin(i * 3))), hexc(('3a8f4a', '7a4fd0', '2f7de0', 'e8a020', 'd42a6a')[i % 5]), s=1.0 + .25 * (n - i) / n)
    return o
def mug(h): return [cyl(M(h, T(0, 0, .5), S(.6, .7, .6)), WHITE), box(M(h, T(.38, 0, .5), S(.2, .4, .12)), WHITE)]
def wallroom(t): # lounge without its corner tree
    return lounge(t, tree=False, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
from v3 import lounge
def flame(m, t, s=1.0): return [box(M(m, T(0, .6 * s * k + .1 * math.sin(t * 22 + k), 0), Rz(.785 + .2 * math.sin(t * 17 + k)), S(.9 * s * (1.2 - k * .4))), c, 1.0, .1) for k, c in ((0, (1, .35, .08)), (1, (1, .6, .12)), (1.8, (1, .85, .3)))]
def birdy(m, t, walk=1.0, case=True):
    """the turkey, on its way out: roast bird with legs and a suitcase"""
    b = .15 * abs(math.sin(t * 9)) * walk; m = M(m, T(0, b, 0), Rz(.07 * math.sin(t * 9) * walk)); c = hexc('c8823e'); o = [ball(M(m, T(0, 2.3, 0), S(3.0, 2.3, 2.5)), c, .06), ball(M(m, T(0, 2.7, .5), S(2.0, 1.2, 1.7)), hexc('dc9a52'), .08)]
    for q in (-1, 1):
        a = math.sin(t * 9 + q * 1.57) * .5 * walk; o += [box(M(m, T(q * .65, 1.4, 0), Rx(a), T(0, -.55, 0), S(.36, 1.1, .36)), hexc('f2dcb0'), 0, .08), box(M(m, T(q * .65, 1.4, 0), Rx(a), T(0, -1.2, .2), S(.75, .3, 1.0)), hexc('8a3a2a'), 0, .08), ball(M(m, T(q * 1.5, 2.2, .2), S(.7, 1.5, 1.0)), hexc('b8732f'))]
        o += [ball(M(m, T(q * .42, 2.75, 1.12), S(.52, .62, .3)), WHITE, .2), ball(M(m, T(q * .42 + .05, 2.72, 1.26), S(.22, .28, .14)), BLACK), box(M(m, T(q * .42, 3.13, 1.12), Rz(q * .35), S(.56, .13, .12)), hexc('6a3a18'))]
    o += [box(M(m, T(0, 2.1, 1.22), S(.6, .1, .1)), hexc('5a2a10'))]
    if case: o += [box(M(m, T(2.35, 1.15, .4), S(.6, 1.5, 2.0)), hexc('2f6fd0'), .05, .12), box(M(m, T(2.35, 2.05, .4), S(.2, .35, .8)), BLACK), box(M(m, T(2.67, 1.2, .4), S(.05, .5, .6)), hexc('ffd23a'), .1, .02)]
    return o

def s_hook(t, d, G):
    sg = t / d; x = lerp(5.6, -4.6, ease(sg * 1.05))
    items = lounge_(t) + couch(0, .4, hexc('3f6fb5')) + character(M(T(0, 1.95, .8)), DAD0, dict(SIT, mouth='smile' if sg > .1 else 'grin', eyes='happy' if sg > .55 else 'open', larm=(.4, .1), rarm=(1.35, .1), rprop=mug), t)
    items += character(M(T(x, .7, -2.3), Ry(-.9)), MUM0, dict(walk=1, mouth='open', eyes='wide', brows='sad', sweat=True, larm=(1.4, .1), rarm=(1.4, .1), rprop=lambda h: stack(h, 5), hyaw=.6), t)
    return dict(items=items, cam=fc(2.9, .5, sg, 41, 37, 7.6, .12), env=cosy(t), ov=[st('NO IDEA', t, d * .3, size=130, y=270)] if sg > .3 else [], cap_y=1600)
def s_tree(t, d, G):
    sg = t / d; b = sg > .42
    if not b:
        items = wallroom(t) + tree_pine(-2.3, -.6, .95, lights=True, t=t) + character(M(T(1.9, 0, .6), Ry(-.25)), DAD0, dict(mouth='open', talk=.7, eyes='happy', larm=(.1, .05), rarm=(1.35, .1), rprop=mug, hyaw=-.3), t)
        c = fc(3.1, .4, sg, 41, 38, 8.0)
        return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (1.9, 7.0, .6), "OOH, TREE'S UP", 'say', 72)] if sg > .05 else [], cap_y=1600)
    j = .1 * abs(math.sin(t * 7)); r = hexc('d42a2a')
    items = ground(hexc('3a3f4c')) + [box(M(T(0, 7, -3), S(30, 16, .3)), r, 0, 0)] + [box(M(T(x, 6.6, -2.8), S(3.4, 2.8, .1)), (.7, .85, 1), .6, .05) for x in (-4, 0, 4)]
    for x in (-2.9, 0, 2.9): items += [box(M(T(x, 1.4 + j * .3, -.3), S(2.6, .8, 2.2)), hexc('2f5fb0'), 0, .15), box(M(T(x, 3.0, -1.5), S(2.6, 3.4, .5)), hexc('2f5fb0'), 0, .15)]
    for x, s, p in ((-2.9, folk(4), dict(mouth='flat', eyes='look', hyaw=.45, larm=(.3, .05), rarm=(.3, .05))), (0, MUM0, dict(mouth='flat', eyes='tired', larm=(1.2, -.1), rarm=(1.2, .1)))): items += character(M(T(x, 2.0 + j, -.2)), s, dict(SIT, **p), t)
    m = tree_pine(0, 0, .8, snow=False); w = M(T(3.0, 2.0 + j, .3), Rz(.1 + .05 * math.sin(t * 7)))
    items += [(k, M(w, a), c, e, bv) for k, a, c, e, bv in m] + [box(M(T(3.0, 3.2 + j, 1.4), Rz(.1), S(2.6, .3, .2)), hexc('2f5fb0'), 0, .03)]
    return dict(items=items, cam=fc(3.4, 0, sg, 42, 39, 8.6, .12), env=env(kenv()), ov=[(ui.label_tag('THE NUMBER 9', bg=(255, 255, 255), size=76), 540, 240)], cap_y=1600)
def s_pres(t, d, G):
    sg = t / d; b = sg > .46
    items = lounge_(t); bx = lambda h: []
    items += character(M(T(-2.5, 0, .5), Ry(.35)), KID, dict(DOWN, mouth='smile' if not b else 'flat', eyes='open' if not b else 'tired', hyaw=.4), t) + character(M(T(2.5, 0, .5), Ry(-.35)), KID2, dict(DOWN, mouth='smile' if not b else 'flat', eyes='open', hyaw=-.4), t)
    items += character(M(T(0, 0, .3)), DAD0, dict(mouth='open' if not b else 'shock', talk=.8 if not b else 0, eyes='open' if not b else 'wide', larm=(1.2, -.1) if not b else (2.6, .3), rarm=(1.2, -.1) if not b else (2.6, .3), jump=.4 * abs(math.sin(t * 10)) if b else 0), t)
    if not b: items += gift(M(T(0, 3.1, 2.5), Ry(.2)), hexc('7a4fd0'), s=1.7)
    else:
        items += [box(M(T(0, .9, 2.6), S(1.9, 1.5, 1.6)), hexc('7a4fd0'), 0, .04), box(M(T(0, 2.3, 2.5), Rz(.12), S(1.0, 1.7, .8)), hexc('ffb020'), .15, .1), box(M(T(0, 3.35, 2.5), S(.9, .7, .8)), hexc('c8ccd6'), .15, .08)] + [box(M(T(q * .2, 3.4, 2.92), S(.16, .16, .05)), BLACK) for q in (-1, 1)] + [ball(M(T(0, 3.95, 2.5), S(.25)), (1, .2, .2), 1)]
    c = fc(3.1, .5, sg, 41, 37, 7.4)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (0, 6.4, .3), 'OOH, WHAT DID|WE GET THEM?', 'say', 70)] if not b else [tag('FROM: MUM AND DAD', 240, size=72)], cap_y=1600)
def s_choice(t, d, G):
    items = lounge_(t) + character(M(T(1.7, 0, .4), Ry(-.12)), DAD0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.35, .1), rprop=mug), t) + character(M(T(-1.7, 0, .4), Ry(.12)), MUM0, dict(DOWN, mouth='flat', eyes='tired', sweat=True), t)
    return dict(items=items, cam=frame_cam([(-3.0, 0, .4), (3.0, 0, .4)], (0, .12, 1), fov=42, margin=1.25, height=7.4, lift=-2.2), env=cosy(t), ov=[C.choice_ov(t, d, 'Dad has no idea!', 'Tell him', 'Give Mum the day off', t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .56
    batt = lambda h: [cyl(M(h, Rx(1.4), T(0, .75, .2), S(1.0, 1.9, 1.0)), hexc('22252e'), .05), cyl(M(h, Rx(1.4), T(0, 1.4, .2), S(1.03, .55, 1.03)), hexc('e0903a'), .15), cyl(M(h, Rx(1.4), T(0, 1.8, .2), S(.4, .2, .4)), hexc('d0d6e0'), .2)]
    if not b:
        items = lounge_(t) + character(M(T(0, 0, .8)), DAD0, dict(mouth='open' if sg > .32 else 'flat', talk=.8 if sg > .32 else 0, eyes='open', brows='up', larm=(.1, .05), rarm=(1.7, -.5) if .34 < sg else (.1, .05)), t)
        c = fc(2.1, .8, sg, 40, 36, 7.4)
        return dict(items=items, cam=c, env=cosy(t), ov=[C.banner_ov(t, 'A', 'Tell him', y=140)] + ([bub(c, (0, 6.5, .8), 'I HELPED', 'say', 110)] if sg > .36 else []), cap_y=1600)
    items = lounge_(t) + character(M(T(0, 0, .8)), DAD0, dict(mouth='grin' if sg < .84 else 'flat', eyes='happy' if sg < .84 else 'open', larm=(.1, .05), rarm=(1.4, .15), rprop=batt), t)
    items += [box(M(T(-2.6, 1.0, 1.4), Ry(.3), S(1.0, 1.7, .8)), hexc('ffb020'), .15, .1), box(M(T(-2.6, 2.05, 1.4), Ry(.3), S(.9, .7, .8)), hexc('c8ccd6'), .1, .08)] + [box(M(T(-2.6, 1.4, 1.4), Ry(.3), T(q * .2, .7, .42), S(.18, .05, .05)), BLACK) for q in (-1, 1)]
    return dict(items=items, cam=fc(2.7, .8, sg, 40, 36, 7.4), env=cosy(t), ov=[C.banner_ov(9, 'A', 'Tell him', y=140)] + ([st('WRONG SIZE', t, d * .84, size=120, y=400)] if sg > .84 else []), cap_y=1600)
def s_B(t, d, G):
    sg = t / d; n = 0 if sg < .305 else 1 if sg < .5 else 2 if sg < .76 else 3; bn = [C.banner_ov(t, 'B', 'Give Mum the day off', y=140)]
    if n == 0:
        items = lounge_(t) + couch(0, .2, hexc('c0506a')) + character(M(T(0, 1.95, .6)), MUM0, dict(SIT, mouth='grin', eyes='happy', larm=(.4, .1), rarm=(1.35, .1), rprop=mug), t)
        return dict(items=items, cam=fc(2.7, .5, sg, 40, 37, 7.0), env=cosy(t), ov=bn, cap_y=1600)
    if n == 1:
        k = min(1, ((sg - .305) / .195) / .5); a = k * k * 1.45; w = M(T(-2.6, 0, .4), Rz(-a)); r = tree_pine(0, 0, .95, lights=True, t=t)
        items = wallroom(t) + [(q, M(w, m), c, e, bv) for q, m, c, e, bv in r] + character(M(T(2.6, 0, -2.0), Ry(-.35)), dict(DAD0), dict(mouth='shock', eyes='wide', larm=(2.4, .3), rarm=(2.4, .3)), t)
        return dict(items=items, cam=cam((0, 5.6, 17.5), (0, 3.9, 0), 42), env=cosy(t), ov=bn, cap_y=1600, shake=.15 if .95 < k and sg < .44 else 0)
    if n == 2:
        items = kitchen(t) + tbl(Z) + [cyl(M(T(0, 2.6, Z), S(3.4, .6, 2.2)), hexc('c8ccd6'), .1)] + [ball(M(T(math.cos(i * 2.4) * .32 * math.sqrt(i), 3.0 + .06 * (i % 3), Z + math.sin(i * 2.4) * .22 * math.sqrt(i)), S(.55)), hexc('5fae3a')) for i in range(16)]
        for x in (-.9, 0, .9): items += flame(M(T(x, 3.3, Z)), t + x, 1.0)
        items += character(M(T(0, .9, Z - 2.6)), APR, dict(mouth='shock', eyes='wide', larm=(2.5, .4), rarm=(2.5, .4)), t)
        return dict(items=items, cam=fc(2.5, Z - 1, sg, 40, 38, 7.8, .16), env=kenv(), ov=bn, cap_y=1600)
    k = (sg - .76) / .24; items = ground(hexc('e6ecf4')) + snow(t, (0, 0, 0), 26, 14) + [box(M(T(0, 7, -6), S(40, 14, .5)), hexc('a85a48'), 0, 0), box(M(T(-3.0, 3.6, -5.7), S(4.0, 7.2, .3)), WHITE, 0, .04), box(M(T(-3.0, 3.5, -5.6), S(3.2, 6.6, .3)), (1, .86, .55), .8, .03)]
    items += character(M(T(-3.0, 0, -4.4), Ry(.2)), APR, dict(mouth='sad', eyes='wide', brows='sad', larm=(1.4, .1), rarm=(1.4, .1)), t) + birdy(M(T(lerp(-.4, .5, k), 0, lerp(-.6, 2.2, k)), Ry(.3)), t)
    return dict(items=items, cam=cam((.2, 4.6, 17.5), (0, 3.6, -1), 44), env=day_env(), ov=bn, cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; n = 0 if sg < .4 else 1 if sg < .62 else 2
    if n < 2:
        r = random.Random(2); items = kitchen(t) + tbl(Z)
        for i in range(12): items += [cyl(M(T(r.uniform(-3, 3), 2.45 + .12 * (i % 4), Z + r.uniform(-.8, .8)), Rz(r.uniform(-.15, .15)), S(1.4, .12, 1.4)), WHITE)]
        sob = .12 * abs(math.sin(t * 12)) if n else 0
        items += character(M(T(0, .85 - sob, Z - 2.4)), APR, dict(mouth='shock' if n else 'pant', eyes='closed' if n else 'wide', brows='sad', tear=bool(n), sweat=not n, larm=(1.6 + .6 * math.sin(t * 13), .3) if not n else (.3, .05), rarm=(1.6 - .6 * math.sin(t * 13), .3) if not n else (.3, .05)), t) + [ball(M(T(.9, 4.9, Z - 1.6), S(.5, .35, .3)), WHITE, .1)] * 0
        return dict(items=items, cam=fc(2.4, Z - 1, sg, 40, 35 if n else 38, 7.6, .16), env=kenv(), ov=[(ui.label_tag(('DOING IT HIMSELF', 'CRY NUMBER 2')[n], bg=(255, 255, 255), size=72), 540, 250)], cap_y=1600)
    items = lounge_(t) + couch(0, .4, hexc('3f6fb5')) + character(M(T(0, 1.95, .8)), DAD0, dict(SIT, mouth='grin', eyes='open', larm=(.4, .1), rarm=(1.35, .1), rprop=mug), t)
    items += character(M(T(4.6, .7, -2.3), Ry(-.9)), MUM0, dict(DOWN, mouth='flat', eyes='tired', hyaw=.6), t)
    return dict(items=items, cam=fc(2.9, .5, 0, 41, 37, 7.6, .12), env=cosy(t), ov=[tag('NEXT CHRISTMAS', 250, size=76)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] My dad has no idea. [flat] He thinks Christmas just happens.", fn=s_hook, music=1.0, pad=.15, sfx=P((.02, 'pop', .4), (.3, 'boom', .6))),
    dict(say="[up] He goes, ooh, tree's up. [flat] Mum carried it home. On the bus.", fn=s_tree, music=1.0, pad=.2, sfx=P((.05, 'ding', .4), (.42, 'whoosh', .5), (.8, 'thud', .5))),
    dict(say="[up] He goes, ooh, what did we get them? [flat] He's more surprised than we are.", fn=s_pres, music=1.0, pad=.2, sfx=P((.02, 'pop', .4), (.46, 'cheer', .35))),
    dict(say="[drama] You choose. [n] A, tell him. B, give Mum the day off. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, he goes, I helped! He bought the batteries. [flat] Wrong size.", fn=s_A, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.36, 'pop', .4), (.84, 'sad_trombone', .5))),
    dict(say="[n] If you picked B, Mum sits down. The tree falls over. The sprouts are on fire. [flat] The turkey's left.", fn=s_B, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.39, 'thud', .9), (.5, 'boom', .5), (.77, 'door', .7))),
    dict(say="[n] So Dad does the whole thing himself. He cries twice. [flat] Next year, he's forgotten. So,", fn=s_loop, music=1.0, pad=.0, sfx=P((.02, 'riser', .3), (.42, 'power_down', .4), (.63, 'ding', .5))),
]
