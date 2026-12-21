"""Short 128 — 'Stop doing X' trend (people quoting the thing they've been asked to stop doing, and won't), Nan at Christmas. The list is on the fridge. One: stop inviting strangers for Christmas dinner (this is Steve, he came to read the meter). Two: stop giving me secret money (Mum's stood right there). YOU CHOOSE number three: A stop knitting (she's done the dog, the car and Steve) / B stop racing the stairlift (helmet, lap record, hole in the roof). Nan's read the list: 'you've missed loads. So,' loops into 'This is the list of things we've asked Nan to stop doing.' ~31s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v19 import pop
from v64 import tag, st, folk, day_env, bub
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_, house, fridge
from v108 import tbl, dinner
from v123 import dg
from v21 import stairlift

OUTFILE = 'Short 128 - Things Nan Has To Stop Doing.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 124; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1280; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['nan', 'stop', 'strangers', 'steve', 'meter', 'secret', 'money', 'mum', 'mums', "mum's", 'knitting', 'stairlift', 'dog', 'car', 'record', 'roof', 'loads', 'list']

NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'])
KID = dict(skin=SKIN, shirt=hexc('2fae6a'), sleeve=hexc('2fae6a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('b5541c'), 'spiky'), scale=.84, seed=1281)
def lany(hd): return [box(M(hd, T(0, -1.3, .56), S(.75, .95, .05)), WHITE, .15, .03), box(M(hd, T(0, -1.15, .6), S(.4, .4, .04)), hexc('c98b5a')), box(M(hd, T(-.3, -.5, .54), Rz(.35), S(.08, .9, .03)), hexc('2f7de0')), box(M(hd, T(.3, -.5, .54), Rz(-.35), S(.08, .9, .03)), hexc('2f7de0'))]
STEVE = dict(skin=SKIN2, shirt=hexc('ffb020'), sleeve=hexc('ffb020'), stripe=hexc('f4f4e0'), pants=hexc('2b3f6a'), hair=(hexc('2a1a12'), 'flat'), hat=('cap', hexc('2b3f6a')), head_extra=lany, seed=1282)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); L = 'look'; SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45); Z = 3.4
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def mug(h): return [cyl(M(h, T(0, 0, .5), S(.6, .7, .6)), WHITE), box(M(h, T(.38, 0, .5), S(.2, .4, .12)), WHITE)]
def paper(n):
    """the list as an overlay card"""
    from PIL import Image, ImageDraw
    W, H = 820, 560; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, W - 1, H - 1), 18, fill=(255, 252, 235, 255), outline=(40, 40, 40, 255), width=5)
    d.text((40, 26), 'NAN: PLEASE STOP', font=ui.font(66, 1), fill=(200, 30, 40))
    for i, l in enumerate(('1. INVITING STRANGERS', '2. SECRET MONEY', '3. ...')[:n]): d.text((40, 150 + i * 122), l, font=ui.font(50, 1), fill=(25, 25, 35)); d.line((40, 238 + i * 122, W - 40, 238 + i * 122), fill=(150, 190, 230, 255), width=4)
    return ui.drop_shadow(im, blur=10, alpha=90)
CARD = paper(3)
def num(n, txt, t): return (ui.label_tag(f'{n}. {txt}', bg=(255, 252, 235), fg=(200, 30, 40), size=66), 540, 240, 1.0, pop(t, .02))
def fset(t):
    f = [(k, M(T(2.4, 0, .4), Ry(-.12), S(1.15), m), c, e, b) for k, m, c, e, b in fridge(0, 0)]
    return kitchen(t) + f + [(k, M(T(2.4, 0, .4), Ry(-.12), S(1.15), m), c, e, b) for k, m, c, e, b in [box(M(T(.35, 4.9, 1.72), S(2.0, 1.5, .05)), hexc('fffceb'), .2, 0), box(M(T(.35, 5.55, 1.77), S(.45, .3, .06)), hexc('d42a2a'), .2, .05)] + [box(M(T(.3, 5.2 - i * .28, 1.76), S(1.5, .1, .03)), hexc('3a3a4a'), 0, 0) for i in range(4)]]

def s_hook(t, d, G):
    sg = t / d; items = fset(t) + character(M(T(-1.6, 0, 3.0), Ry(.2)), NAN0, dict(mouth='smile', eyes=L, larm=(.1, .05), rarm=(1.35, .1), rprop=mug, hyaw=.35 if sg > .35 else 0), t)
    return dict(items=items, cam=fc(3.2, 1.8, sg, 41, 37, 8.0), env=kenv(), ov=[(CARD, 540, 390, 1.0, pop(t, d * .18) * .92)] if sg > .18 else [], cap_y=1600)
def s_steve(t, d, G):
    sg = t / d; b = sg > .56; items = kitchen(t) + tbl(Z) + dinner(M(T(-1.5, 2.36, Z), S(.8)), .8, 3) + dinner(M(T(1.5, 2.36, Z), S(.8)), .8, 5)
    if not b: items += character(M(T(-1.5, .8, Z - 2.3), Ry(.2)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, .9), hyaw=.3), t)
    else: items += character(M(T(-2.0, .8, Z - 2.6), Ry(.2)), NAN0, dict(DOWN, mouth='smile', eyes=L, hyaw=.4), t)
    crown = lambda hd: lany(hd) + [box(M(hd, T(0, 1.62, 0), S(1.46, .28, 1.46)), hexc('4ad06a'), .15, .02)] + [box(M(hd, T(x, 1.86, .7), Rz(.785), S(.32, .32, .06)), hexc('4ad06a'), .15, 0) for x in (-.5, 0, .5)]
    items += character(M(T(1.5 if not b else .9, .8, Z - 2.3), Ry(-.15)), dict(STEVE, head_extra=crown), dict(mouth='flat', eyes='wide', larm=(.1, .05), rarm=(.1, .05), look=(-.6, 0) if sg > .8 else (0, 0)), t)
    if b: items += [box(M(T(3.0, 3.5, Z - .7), Rz(.05), S(1.5, 1.9, .12)), hexc('c89a5a'), 0, .03), box(M(T(3.0, 3.4, Z - .62), Rz(.05), S(1.25, 1.5, .05)), WHITE, .15, 0)]
    return dict(items=items, cam=fc(2.8, Z - 1, sg, 40, 37, 7.8, .14) if not b else fc(2.4, Z - 1, sg, 38, 34, 7.6, .14), env=kenv(), ov=[num(1, 'INVITING STRANGERS', t)] if not b else [tag('STEVE, METER MAN', 250, size=78)], cap_y=1600)
def note(h): return [box(M(h, T(0, -.35, .3), S(.75, .1, 1.35)), hexc('58b06a'), .15, .02), ball(M(h, T(0, -.29, .3), S(.42, .08, .5)), hexc('d8f0c8'), .2)]
def s_money(t, d, G):
    sg = t / d; b = sg > .58
    items = lounge_(t) + character(M(T(-1.35, 0, .7), Ry(.55)), NAN0, dict(mouth='flat' if not b else 'smile', eyes=L, larm=(.1, .05), rarm=(1.15, -.15), rprop=note, hyaw=.5 * math.sin(t * 4) if not b else -.3), t) + character(M(T(1.35, 0, .9), Ry(-.5)), KID, dict(mouth='flat', eyes='wide', larm=(1.0, -.1), rarm=(.1, .05), look=(0, 0) if not b else (.4, .8)), t)
    if b: items += character(M(T(0, 0, -1.9)), MUM0, dict(larm=(1.1, -.5), rarm=(1.1, -.5), mouth='flat', eyes=L, brows='angry'), t)
    c = fc(2.4, .8, sg, 40, 37, 7.6)
    return dict(items=items, cam=c, env=cosy(t), ov=[num(2, 'SECRET MONEY', t)] + ([bub(c, (-1.35, 6.0, .7), "DON'T TELL|YOUR MUM", 'say', 70)] if .15 < sg < .58 else []), cap_y=1600)
def s_choice(t, d, G):
    items = fset(t) + character(M(T(-1.6, 0, 3.0), Ry(.15)), NAN0, dict(mouth='grin', eyes=L, larm=(.6, -.6), rarm=(.6, -.6)), t)
    return dict(items=items, cam=frame_cam([(-3.2, 0, 1.8), (3.2, 0, 1.8)], (0, .1, 1), fov=42, margin=1.25, height=8, lift=-3.4), env=kenv(), ov=[C.choice_ov(t, d, 'Which one should she stop?', 'Knitting', 'Racing the stairlift', t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300)
KN = ('e0405a', 'fff2dc', '3a8f6a')
def knit(m, w, h, dp, n=6):
    """stripy knitted block"""
    return [box(M(m, T(0, -h / 2 + (i + .5) * h / n, 0), S(w, h / n * 1.02, dp)), hexc(KN[i % 3]), .04, .07) for i in range(n)]
def s_A(t, d, G):
    sg = t / d; n = 0 if sg < .56 else 1 if sg < .76 else 2; bn = [C.banner_ov(t, 'A', 'Stop knitting', y=140)]
    if n == 0:
        dgk = dict(c=hexc('c98a4a'), dk=hexc('8a5a2a'), mz=hexc('f0d8b0')); items = lounge_(t) + couch(-1.6, 0, hexc('4a5fa0')) + character(M(T(-1.9, 1.95, .5), Ry(.15)), NAN0, dict(SIT, mouth='smile', eyes=L, larm=(1.1 + .15 * math.sin(t * 16), -.1), rarm=(1.1 - .15 * math.sin(t * 16), -.1), rprop=lambda h: [box(M(h, T(0, -.2, .3), Rz(.5), S(.12, 1.8, .12)), hexc('c8ccd6'), .1, 0)], lprop=lambda h: [box(M(h, T(0, -.2, .3), Rz(-.5), S(.12, 1.8, .12)), hexc('c8ccd6'), .1, 0)]), t)
        o, _ = dg(M(T(2.1, 0, 1.6), Ry(-.2)), t, **dgk, sit=True, grump=True, wag=0, s=1.45); items += o
        items += knit(M(T(2.1, 0, 1.6), Ry(-.2), S(1.45), T(0, 1.42, -.2), Rx(-.85)), 1.55, 1.35, 2.2) + [cyl(M(T(2.1, 0, 1.6), Ry(-.2), S(1.45), T(0, 2.25, .55), S(1.3, .4, 1.2)), hexc(KN[0]), .05)] + [ball(M(T(2.1, 0, 1.6), Ry(-.2), S(1.45), T(0, 3.55, .75), S(.55)), hexc(KN[1]), .1), box(M(T(2.1, 0, 1.6), Ry(-.2), S(1.45), T(0, 3.35, .75), S(1.24, .3, 1.05)), hexc(KN[0]), .05, .08)]
        return dict(items=items, cam=fc(3.2, .8, sg, 41, 38, 7.4), env=cosy(t), ov=bn, cap_y=1600)
    if n == 1:
        m = M(T(0, 0, -.5), Ry(-.55)); items = snowy_street(t, night=False, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=False)]
        items += car(0, -.5, hexc(KN[0]), rot=-.55) + knit(M(m, T(0, 1.3, 0)), 4.45, 1.5, 8.2, 4) + knit(M(m, T(0, 2.75, -.5)), 4.0, 1.1, 4.4, 3) + [ball(M(m, T(0, 3.85, -.5), S(1.5)), WHITE, .1)] + [box(M(m, T(q * 1.35, 1.45, 4.12), S(.8, .5, .1)), (1, 1, .8), 1, .05) for q in (-1, 1)] + [box(M(m, T(0, 2.75, 1.75), S(3.0, .8, .1)), (.35, .5, .65), .2, .04)]
        return dict(items=items, cam=cam((0, 5.2, 16.5), (0, 3.4, 0), 42), env=day_env(), ov=bn, cap_y=1600)
    bal = lambda hd: [box(M(hd, T(0, .1 + i * .3, 0), S(1.36, .31, 1.36)), hexc(KN[i % 3]), .04, .06) for i in (0, 3, 4)] + [ball(M(hd, T(0, 1.75, 0), S(.6)), WHITE, .1)] + [box(M(hd, T(q * .62, .75, .1), S(.2, .7, 1.25)), hexc(KN[1]), .04, .05) for q in (-1, 1)]
    SK = dict(STEVE, hat=None, hair=None, shirt=hexc(KN[0]), sleeve=hexc(KN[2]), stripe=hexc(KN[1]), pants=hexc(KN[2]), shoes=hexc(KN[1]), head_extra=bal)
    items = lounge_(t) + character(M(T(0, 0, .8)), SK, dict(larm=(.2, .9), rarm=(.2, .9), mouth='flat', eyes='wide'), t)
    return dict(items=items, cam=fc(2.0, .8, (sg - .76) / .24, 39, 34, 7.0), env=cosy(t), ov=bn + [tag('STEVE', 290, size=84)], cap_y=1600)
def helm(hd): return [ball(M(hd, T(0, 1.18, -.15), S(1.75, 1.25, 1.65)), hexc('d42a2a'), .1), box(M(hd, T(0, 1.45, -.1), S(.35, .75, 1.35)), WHITE, .1, .05), box(M(hd, T(0, 1.12, .7), S(1.3, .2, .12)), (.3, .7, 1), .4, .05)]
def chair(m): return [box(M(m, T(0, 1.75, 0), S(2.5, .4, 2.2)), hexc('e8303a'), .08, .12), box(M(m, T(0, 3.2, -1.0), S(2.5, 2.8, .4)), hexc('e8303a'), .08, .15)] + [box(M(m, T(q * 1.25, 2.4, 0), S(.3, .3, 2.0)), hexc('22252e'), .05, .06) for q in (-1, 1)] + [box(M(m, T(0, .95, 0), S(.7, 1.3, .7)), hexc('8a92a0'), .1, .04)]
NH = dict(NAN0, hair=None, head_extra=helm)
def flames(m, t): return [ball(M(m, T(q * .7, .7 - .4 * i, -1.6 - .5 * i), S(.9 - .2 * i + .15 * math.sin(t * 30 + i + q))), c, 1) for q in (-1, 1) for i, c in enumerate(((1, .9, .4), (1, .55, .12), (1, .3, .08)))]
def s_B(t, d, G):
    sg = t / d; n = 0 if sg < .4 else 1 if sg < .68 else 2; bn = [C.banner_ov(t, 'B', 'Stop racing the stairlift', y=140)]
    if n == 0:
        m = M(T(0, 0, 1.0), Ry(.25)); items = lounge_(t) + chair(m) + character(M(m, T(0, 1.75, .1)), NH, dict(SIT, mouth='grin', eyes=L, larm=(.9, .1), rarm=(2.6 + .2 * math.sin(t * 10), .2)), t) + character(M(T(3.0, 0, -1.2), Ry(-.4)), KID, dict(DOWN, mouth='shock', eyes='wide'), t)
        return dict(items=items, cam=fc(2.5, .9, sg, 40, 35, 7.6), env=cosy(t), ov=bn, cap_y=1600)
    if n == 1:
        k = (sg - .4) / .28; w = hexc('d8c8a8'); x = lerp(-4.2, 3.6, k ** 1.4); y = 1.2 + (x + 4.2) * .75
        items = ground(hexc('8a5a3a')) + [box(M(T(0, 9, -3.2), S(40, 24, .4)), w, 0, 0)] + [box(M(T(-5.4 + i * 1.0, (.375 + i * .75) - 3, -1.2), S(1.02, .75 + 6, 3.2)), hexc('a87850'), 0, .02) for i in range(14)] + [box(M(T(-5.4 + i * 1.0, .78 + i * .75, -1.2), S(1.04, .1, 2.2)), hexc('b8303a'), 0, 0) for i in range(14)]
        items += [box(M(T(0, 4.0, .6), Rz(.6435), S(18, .3, .3)), hexc('c8ccd6'), .1, .04)] + [box(M(T(fx, 9.6 + .8 * j, -2.9), S(1.6, 1.6, .1)), hexc('8a6a2a'), .05, .03) for j, fx in enumerate((-3.2, -.6))]
        m = M(T(x, y - .2, 1.3), Rz(.25), Ry(.9)); items += chair(m) + character(M(m, T(0, 1.75, .1)), NH, dict(SIT, mouth='grin', eyes='wide', larm=(2.5, .3), rarm=(2.5, .3)), t) + flames(m, t)
        items += [box(M(T(x - 3 - 1.2 * i, y + .5 + i * .7 - (i * .9), 1.6), Rz(.6435), S(2.2, .1, .1)), WHITE, .7, 0) for i in range(4)]
        return dict(items=items, cam=cam((x * .75 - .2, y + 4.4, 18), (x * .75, y + 3.6, 0), 44), env=env(kenv()), ov=bn + [(ui.label_tag('00:0%.2f' % (1.2 + 2.0 * k), bg=(20, 20, 30), fg=(120, 255, 120), size=100), 540, 300)], cap_y=1600, shake=.05)
    k = (sg - .68) / .32; items = ground(hexc('dfe6f0')) + snow(t, (0, 0, 0), 12, 18) + house(-11.5, -8, 6, 6, '6b7a8f', lit=False) + house(11.5, -8, 6, 6, 'a3866a', lit=False) + house(0, -3, 9.4, 6.6, 'a85a48', lit=True) + [ball(M(T(0, 6.95, -1.7), S(3.4, .5, 2.6)), hexc('1a1614'))] + [box(M(T(1.7 * math.cos(a), 7.0, -1.7 + 1.3 * math.sin(a)), Ry(a), Rz(.6), S(.9, .35, .7)), hexc('a85a48'), 0, .02) for a in [i * .785 for i in range(8)]]
    r = random.Random(3); y = lerp(7.3, 10.4, eout(k * 1.6)) - .6 * k; m = M(T(.2, y, .6), Rz(.12 * math.sin(t * 6)), Ry(.2))
    items += [box(M(T(r.uniform(-1, 1) * (1 + 4 * k), 7 + r.uniform(2, 7) * k - 9 * k * k, r.uniform(-1, 3)), Rz(r.uniform(0, 3) + t * 5), S(.6, .4, .5)), hexc('a85a48'), 0, .04) for _ in range(14)] + chair(m) + character(M(m, T(0, 1.75, .1)), NH, dict(SIT, mouth='grin', eyes='wide', larm=(2.7, .4), rarm=(2.7, .4)), t) + flames(m, t)
    return dict(items=items, cam=cam((0, 9.4, 25), (0, 9.3, -1), 46), env=day_env(), ov=bn, cap_y=1600, shake=.15 if k < .2 else 0)
def s_loop(t, d, G):
    sg = t / d; b = sg > .42; items = fset(t)
    pen = lambda h: [box(M(h, T(0, -.4, .2), Rx(.3), S(.16, 1.1, .16)), hexc('2f6fd0'), .1, .03)]
    if not b: items += character(M(T(-1.2, 0, 3.0), Ry(.55)), NAN0, dict(DOWN, mouth='flat', eyes=L, hyaw=.3, hpitch=-.05), t)
    else: items += character(M(T(-1.6, 0, 3.0), Ry(.2)), NAN0, dict(mouth='open' if .45 < sg < .8 else 'smile', talk=.9 if .45 < sg < .8 else 0, eyes=L, larm=(.1, .05), rarm=(1.6, .15), rprop=pen), t)
    c = fc(3.2, 1.8, sg if not b else 0, 41, 38, 8.0)
    return dict(items=items, cam=c, env=kenv(), ov=[bub(c, (-1.6, 6.0, 3.0), "YOU'VE MISSED|LOADS", 'say', 84)] if .44 < sg < .9 else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] This is the list of things, we've asked Nan to stop doing.", fn=s_hook, music=1.0, pad=.15, sfx=P((.02, 'pop', .4), (.18, 'snap', .5))),
    dict(say="[n] One. Stop inviting strangers for Christmas dinner. [flat] This is Steve. He came to read the meter.", fn=s_steve, music=1.0, pad=.2, sfx=P((.02, 'whoosh', .4), (.56, 'ding', .5))),
    dict(say="[n] Two. Stop giving me secret money. [flat] Mum's stood right there.", fn=s_money, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.2, 'cash', .4), (.58, 'boom', .6))),
    dict(say="[drama] You choose number three. [n] A, stop knitting. B, stop racing the stairlift. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, she's done the dog. She's done the car. [flat] She's done Steve.", fn=s_A, music=1.0, pad=.45, sfx=P((.02, 'whoosh', .4), (.56, 'pop', .5), (.76, 'boom', .6))),
    dict(say="[n] If you picked B, she's got a helmet. She's got a lap record. [flat] We've got a hole in the roof.", fn=s_B, music=1.15, pad=.35, sfx=P((.02, 'whoosh', .4), (.4, 'whoosh', .9), (.68, 'boom', 1.0), (.8, 'cheer', .4))),
    dict(say="[n] Nan's read the list. She goes, you've missed loads. [flat] So,", fn=s_loop, music=1.0, pad=.0, sfx=P((.02, 'riser', .3), (.44, 'pop', .5))),
]
