"""Short 108 — 'Lunch in my city' trend (search 'lunch near me', go to the first result, review it). The first result is Nan's house. Five stars, eleven thousand reviews, all from Grandad. He asks for a small one; there is no small one. 'You've hardly touched it.' YOU CHOOSE: A say you're full (she hears 'pudding': five of them) / B ask for more (she cries, frames the plate, rings everyone she knows). The bill is one kiss on the cheek and a whole turkey to take home. He's never eating again. The next day he's hungry, 'so,' loops into 'I searched, lunch near me.' ~30s loop."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from v97 import house

OUTFILE = 'Short 108 - Lunch Near Me Is Nans House.mp4'
HOOK = None
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1080; HANDHELD = True; GRADE = True
CAP_FIX = {'Eleven thousand': '11,000', 'Five stars': '5 stars'}
HIGHLIGHT = ['lunch', 'nans', 'house', 'stars', 'grandad', 'small', 'full', 'more', 'pudding', 'everyone', 'kiss', 'turkey', 'hungry', '11000', '5', 'bill']

JAY = dict(skin=SKIN3, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'curly'), scale=.95, seed=1081)
APRON = lambda hd: [box(M(hd, T(0, -1.35, .56), S(1.5, 2.3, .06)), WHITE, .05, .05), box(M(hd, T(0, -1.0, .6), S(.5, .45, .03)), hexc('e8405a'), .1, .05)]
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'], head_extra=APRON); GD = GRANDAD | dict(glasses=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
Z = 3.4  # stay clear of the kitchen units

@functools.lru_cache(maxsize=4)
def result(full=True):
    im = ui.rounded(960, 560, 34, (255, 255, 255, 255), (210, 214, 222, 255), 5); d = ImageDraw.Draw(im)
    d.rounded_rectangle((36, 34, 924, 134), 50, fill=(240, 242, 246), outline=(200, 205, 214), width=4); d.ellipse((66, 60, 106, 100), outline=(90, 95, 110), width=8); d.line((100, 94, 118, 112), fill=(90, 95, 110), width=9)
    d.text((146, 84), 'lunch near me', font=ui.font(50), fill=(30, 30, 40), anchor='lm')
    if full:
        d.text((48, 206), "1.  NAN'S HOUSE", font=ui.font(76), fill=(26, 90, 210), anchor='lm')
        for i in range(5):
            cx, cy, r = 80 + i * 66, 300, 32; d.polygon([(cx + r * (1 if k % 2 == 0 else .42) * math.sin(k * math.pi / 5), cy - r * (1 if k % 2 == 0 else .42) * math.cos(k * math.pi / 5)) for k in range(10)], fill=(250, 180, 20))
        d.text((400, 302), '11,402 reviews', font=ui.font(44), fill=(90, 95, 110), anchor='lm')
        d.text((48, 392), 'Open: always', font=ui.font(48), fill=(30, 150, 70), anchor='lm'); d.text((48, 470), 'Shoes: off', font=ui.font(48), fill=(210, 50, 50), anchor='lm')
    return ui.drop_shadow(im)
@functools.lru_cache(maxsize=4)
def review(i):
    im = ui.rounded(880, 250, 30, (255, 255, 255, 255), (210, 214, 222, 255), 5); d = ImageDraw.Draw(im)
    d.ellipse((34, 36, 124, 126), fill=(90, 110, 80)); d.text((79, 80), 'G', font=ui.font(56), fill=(255, 255, 255), anchor='mm'); d.text((150, 62), 'GRANDAD', font=ui.font(46), fill=(30, 30, 40), anchor='lm')
    for k in range(5):
        cx, cy, r = 172 + k * 46, 114, 21; d.polygon([(cx + r * (1 if q % 2 == 0 else .42) * math.sin(q * math.pi / 5), cy - r * (1 if q % 2 == 0 else .42) * math.cos(q * math.pi / 5)) for q in range(10)], fill=(250, 180, 20))
    d.text((44, 194), ('"Lovely. I live here."', '"Lovely. Had it again."', '"Lovely. Still here."')[i], font=ui.font(52), fill=(40, 40, 52), anchor='lm'); return ui.drop_shadow(im)
def phone(h): return [box(M(h, T(0, .1, .35), Rx(-.5), S(.9, 1.6, .14)), BLACK, 0, .05), box(M(h, T(0, .1, .25), Rx(-.5), S(.78, 1.4, .06)), (.5, .75, 1), .8, 0)]
def potato(m, s=.5): return [ball(M(m, S(s, s * .8, s * .75)), hexc('e8b04a'))]
def dinner(m, n=1.0, seed=2):
    """a roast dinner pile on a plate: n = height factor"""
    r = random.Random(seed); o = [cyl(M(m, T(0, .06, 0), S(3.2, .14, 3.2)), WHITE), cyl(M(m, T(0, .14, 0), S(2.7, .08, 2.7)), hexc('7a4a1c'), .05)]
    H = 2.6 * n; lv = max(2, int(H / .42))
    for j in range(lv):
        R = 1.25 * (1 - j / (lv + .6)); c = max(1, int(7 * R / 1.25))
        for i in range(c):
            a = i / c * 2 * math.pi + j * .7 + r.uniform(-.2, .2); p = M(m, T(R * math.sin(a), .35 + j * .42, R * math.cos(a)), Ry(a)); k = r.randrange(5)
            o += potato(p, .68) if k < 2 else [ball(M(p, S(.5)), hexc('5fae3a'))] if k == 2 else [box(M(p, Rz(.3), S(.28, .28, .9)), hexc('f07a2a'), 0, .1)] if k == 3 else [cyl(M(p, S(.8, .4, .8)), hexc('c98a3a')), cyl(M(p, T(0, .18, 0), S(.5, .1, .5)), hexc('8a5520'))]
    return o + [box(M(m, T(.1, .45 + lv * .42, 0), Rz(.4), S(.3, .9, .3)), hexc('a85a3a'), 0, .12)]
def tbl(z=0.0): return [box(M(T(0, 2.1, z), S(7.4, .3, 2.8)), hexc('8a5a3a'), 0, .1), box(M(T(0, 2.3, z), S(7.5, .08, 2.9)), hexc('f3efe6'), 0, .02)] + [box(M(T(0, 1.16, z + 1.46), S(7.5, 2.3, .05)), hexc('f3efe6'), 0, 0)] + [box(M(T(-3.2 + i * .8, 1.16, z + 1.5), S(.4, 2.3, .03)), hexc('d42a2a'), 0, 0) for i in range(9)]
def s_hook(t, d, G):
    sg = t / d; b = sg > .54
    if not b:
        items = snowy_street(t, night=False, with_party=False, z_road=-14) + character(M(T(0, 0, 1.2)), JAY, dict(mouth='open', talk=1, eyes='look', look=(.3, -1), hpitch=.1, larm=(.1, .05), rarm=(1.5, -.3), rprop=phone), t)
        c = frame_cam([(-2.0, 0, 1.2), (2.0, 0, 1.2)], (0, .05, 1), fov=lerp(40, 37, sg), margin=1.04, height=10)
        return dict(items=items, cam=c, env=day_env(), ov=[(result(sg > .42), 540, 480, 1.0, pop(t, .02) * (.98 if sg < .42 else pop(t, d * .42) * .98))], cap_y=1600)
    items = ground(hexc('e6ecf4')) + house(0, -7, 10, 8, 'a85a48') + snow(t, (0, 0, 0), 20, 14) + character(M(T(1.3, 0, .4), Ry(-.1)), NAN0, dict(mouth='grin', talk=1, eyes='happy', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 10), .35)), t) + character(M(T(-1.5, 0, 1.2), Ry(.2)), JAY, dict(DOWN, mouth='flat', eyes='open'), t)
    c = frame_cam([(-2.7, 0, .6), (2.7, 0, .6)], (0, .06, 1), fov=40, margin=1.04, height=8.8)
    return dict(items=items, cam=c, env=day_env(), ov=[st("NAN'S HOUSE", t, d * .6, size=120, y=290)] if sg > .6 else [], cap_y=1600)
def s_rev(t, d, G):
    sg = t / d; b = sg > .58; n = 0 if sg < .3 else 1 if sg < .45 else 2
    items = lounge_(t) + couch(0, -.6, hexc('6a7a4a')) + character(M(T(0, 2.0, .1)), GD, dict(lleg=-1.5, rleg=-1.5, jump=-1.7, mouth='smile' if not b else 'grin', eyes='happy' if b else 'look', look=(0, -1), larm=(1.25, -.3), rarm=(1.35, -.3), rprop=phone), t)
    c = frame_cam([(-2.1, 0, .3), (2.1, 0, .3)], (0, .12, 1), fov=lerp(39, 35, ease(sg)), margin=1.05, height=8.4)
    return dict(items=items, cam=c, env=cosy(t), ov=[(review(n), 540, 400, 1.0, pop(t, d * (0, .3, .45)[n]))], cap_y=1580)
def s_small(t, d, G):
    sg = t / d; b = sg > .5; k = eout((sg - .5) / .1)
    items = kitchen(t) + character(M(T(0, .55, Z - 2.2)), JAY, dict(mouth='smile' if not b else 'shock', eyes='open' if not b else 'wide', look=(0, 0), larm=(.1, .05), rarm=(1.6, -.1) if not b else (.1, .05)), t) + tbl(Z)
    items += character(M(T(2.7, 0, Z - 1.9), Ry(-.3)), NAN0, dict(mouth='grin' if b else 'smile', eyes='happy', larm=(1.6, .1) if b else (.1, .05), rarm=(.1, .05)), t)
    if b: items += dinner(M(T(-1.9, 2.36 + 5 * (1 - k), Z), S(.92)), 1.25)
    else: items += [cyl(M(T(-1.9, 2.42, Z), S(2.4, .12, 2.4)), WHITE)]
    c = frame_cam([(-3.0, 0, Z - 1), (3.0, 0, Z - 1)], (0, .13, 1), fov=lerp(40, 38, sg), margin=1.04, height=8.8)
    return dict(items=items, cam=c, env=kenv(), ov=[bub(c, (0, 5.9, Z - 2.2), 'A SMALL ONE|PLEASE', 'say', 72)] if not b else [(ui.label_tag('SIZE: SMALL', bg=(20, 20, 30), fg=(255, 220, 60), size=92), 540, 290, 1.0, pop(t, d * .58))], cap_y=1580, shake=.12 if .5 < sg < .62 else 0)
def s_choice(t, d, G):
    items = kitchen(t) + character(M(T(-1.3, .55, Z - 2.0), Ry(.1)), JAY, dict(mouth='sad', eyes='tired', sweat=True, **DOWN), t) + character(M(T(1.6, 0, Z - 1.8), Ry(-.35)), NAN0, dict(mouth='open', talk=1 if t < d * .4 else 0, eyes='open', brows='sad', larm=(1.3, .2), rarm=(1.2, .5)), t) + tbl(Z) + dinner(M(T(-.2, 2.36, Z + .2), S(.8)), .55)
    c = frame_cam([(-3.0, 0, Z - 1), (3.0, 0, Z - 1)], (0, .12, 1), fov=40, margin=1.45, height=6.4, lift=-2.2)
    return dict(items=items, cam=c, env=kenv(), ov=[C.choice_ov(t, d, "You've hardly touched it!", "Say you're full", 'Ask for more', t_count=(d - 2.0) / d, step=.45, y=1400)], cap_y=300)
def pud(m, i):
    c, e = [('6a3a1a', 'ffffff'), ('ffd66a', 'd42a2a'), ('ff9ab8', 'ffffff'), ('c98a3a', 'fff0b0'), ('5a2f16', '5fae3a')][i]
    return [cyl(M(m, T(0, .05, 0), S(1.5, .1, 1.5)), WHITE)] + ([ball(M(m, T(0, .65, 0), S(1.3, 1.2, 1.3)), hexc(c)), ball(M(m, T(0, 1.05, 0), S(1.0, .55, 1.0)), hexc(e))] if i % 2 == 0 else [cyl(M(m, T(0, .45 + .3 * q, 0), S(1.3 - .2 * q, .3, 1.3 - .2 * q)), hexc(e if q % 2 else c)) for q in range(4)]) + [ball(M(m, T(0, 1.5 if i % 2 == 0 else 1.65, 0), S(.28)), hexc('e8202c'), .1)]
def s_A(t, d, G):
    sg = t / d
    items = kitchen(t) + character(M(T(-.7, .55, Z - 2.1)), JAY, dict(DOWN, mouth='shock', eyes='wide'), t) + character(M(T(2.0, 0, Z - 1.9), Ry(-.35)), NAN0, dict(mouth='grin', eyes='happy', larm=(1.5, 0), rarm=(1.2, .5)), t) + tbl(Z)
    for i, x in enumerate((-2.9, -1.45, 0, 1.45, 2.9)):
        k = eout((sg - .3 - i * .09) / .07)
        if k > 0: items += pud(M(T(x, 2.36 + 3 * (1 - k), Z + .3), S(.9)), i)
    c = frame_cam([(-3.1, 0, Z - 1), (3.1, 0, Z - 1)], (0, .13, 1), fov=lerp(40, 38, sg), margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=kenv(), ov=[C.banner_ov(t, 'A', "Say you're full", y=220)], cap_y=1600)
def frame_plate(x, y, z): return [box(M(T(x, y, z), S(3.4, 3.4, .25)), hexc('e0a92e'), .15, .08), box(M(T(x, y, z + .12), S(2.8, 2.8, .1)), hexc('f6f0e0'), .1, 0), cyl(M(T(x, y, z + .22), Rx(math.pi / 2), S(2.0, .1, 2.0)), WHITE, .1), cyl(M(T(x, y, z + .28), Rx(math.pi / 2), S(1.3, .06, 1.3)), hexc('dfe4ee'), .05)]
def handset(h): return [box(M(h, T(0, .0, .2), S(.35, 1.5, .35)), hexc('d42a2a'), 0, .1)]
def s_B(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t) + frame_plate(-1.2, 8.1, -4) + character(M(T(1.1, 0, .6), Ry(-.15)), NAN0, dict(mouth='open' if b else 'smile', talk=1 if b else 0, eyes='happy', tear=True, larm=(.1, .05), rarm=(2.35, -.12), rprop=handset, jump=.15 * abs(math.sin(t * 8))), t) + character(M(T(-1.6, 0, .9), Ry(.2)), JAY, dict(DOWN, mouth='flat', eyes='tired'), t)
    c = frame_cam([(-2.7, 0, .6), (2.7, 0, .6)], (0, .06, 1), fov=39, margin=1.06, height=10)
    return dict(items=items, cam=c, env=cosy(t), ov=[C.banner_ov(t, 'B', 'Ask for more', y=180)] + ([bub(c, (1.1, 5.5, .6), 'HE HAD SECONDS!', 'say', 62)] if b else []), cap_y=1600)
def turkey(h):
    h = M(h, Rx(1.1), T(-.5, -.1, .3)); return [cyl(M(h, T(-.9, .15, .7), S(2.8, .14, 2.0)), hexc('c8d0dc'), .1), ball(M(h, T(-.9, .85, .7), S(2.1, 1.4, 1.6)), hexc('c07a34'), .05)] + [cyl(M(h, T(-.9 + s * .85, 1.05, 1.1), Rz(-s * .9), S(.38, 1.0, .38)), hexc('a8642a')) for s in (-1, 1)]
def s_bill(t, d, G):
    sg = t / d; b = sg > .5; k = ease((sg - .12) / .2) * (1 if sg < .46 else 0)
    items = ground(hexc('e6ecf4')) + house(0, -7, 10, 8, 'a85a48') + snow(t, (0, 0, 0), 20, 14)
    if not b: items += character(M(T(1.2 - .25 * k, 0, .5), Ry(-.55)), NAN0, dict(mouth='flat' if k > .5 else 'smile', eyes='closed', lean=.14 * k, hyaw=-.4 * k, larm=(.1, .02), rarm=(.1, .05)), t) + character(M(T(-1.15, 0, .9), Ry(.1)), JAY, dict(DOWN, mouth='smile', eyes='closed' if k > .5 else 'open', hroll=-.12 * k), t)
    else: items += character(M(T(1.8, 0, -.6), Ry(-.2)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 10), .3)), t) + character(M(T(-.8, 0, 1.3), Ry(.1)), JAY, dict(mouth='flat', eyes='wide', larm=(1.1, -.15), rarm=(1.1, -.15), rprop=turkey, lean=-.08), t)
    c = frame_cam([(-2.6, 0, .6), (2.6, 0, .6)], (0, .07, 1), fov=39, margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=day_env(), ov=[(ui.label_tag('BILL: 1 KISS', bg=(255, 255, 255), fg=(214, 40, 90), size=90), 540, 290, 1.0, pop(t, d * .1))] if .1 < sg <= .5 else [st('+ 1 WHOLE TURKEY', t, d * .56, size=92, y=290)] if sg > .56 else [], cap_y=1600)
def s_end(t, d, G):
    sg = t / d; b = sg > .56
    if not b:
        items = lounge_(t) + couch(0, -.6, hexc('3f6fb5')) + character(M(T(0, 2.0, .1)), dict(JAY, scale=.95), dict(lleg=-1.5, rleg=-1.5, jump=-1.7, mouth='sad', eyes='tired', hroll=.15, larm=(.5, .5), rarm=(.5, .5)), t) + [ball(M(T(0, 2.75, .75), S(2.5, 2.2, 1.9)), hexc('2f7de0')), box(M(T(0, 2.9, 1.68), S(2.0, .24, .04)), hexc('ffd23a'))]
        c = frame_cam([(-2.1, 0, .3), (2.1, 0, .3)], (0, .12, 1), fov=38, margin=1.05, height=8)
        return dict(items=items, cam=c, env=cosy(t), ov=[st('NEVER EATING AGAIN', t, d * .12, size=84, y=290)] if sg > .12 else [], cap_y=1580)
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + character(M(T(0, 0, 1.2)), JAY, dict(mouth='flat', eyes='look', look=(.3, -1), hpitch=.1, larm=(.1, .05), rarm=(1.5, -.3), rprop=phone), t)
    c = frame_cam([(-2.0, 0, 1.2), (2.0, 0, 1.2)], (0, .05, 1), fov=40, margin=1.04, height=10)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('THE NEXT DAY', 250, size=70)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[up] I searched, lunch near me. [n] First result? [flat] My nan's house.", fn=s_hook, music=1.0, pad=.15, sfx=P((.02, 'pop', .5), (.42, 'ding', .5), (.6, 'boom', .6))),
    dict(say="[n] Five stars. Eleven thousand reviews. [flat] All from Grandad.", fn=s_rev, music=1.0, pad=.2, sfx=P((.02, 'ding', .4), (.3, 'ding', .4), (.45, 'ding', .4))),
    dict(say="[n] I asked for a small one. [flat] There is no small one.", fn=s_small, music=1.0, pad=.25, sfx=P((.5, 'whoosh', .4), (.57, 'boom', .8))),
    dict(say="[drama] Then she says, you've hardly touched it. You choose. [n] A, say you're full. B, ask for more. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.9 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, [flat] she heard, pudding.", fn=s_A, music=.9, pad=.8, sfx=lambda d, v: [(.05, 'whoosh', .4)] + [(d * (.36 + i * .09), 'pop', .5) for i in range(5)]),
    dict(say="[n] If you picked B, [up] she's ringing everyone she knows.", fn=s_B, music=1.1, pad=.5, sfx=P((.05, 'whoosh', .4), (.3, 'notif', .5), (.5, 'cheer', .5))),
    dict(say="[n] The bill? One kiss. [flat] And you have to take a turkey home.", fn=s_bill, music=.9, pad=.2, sfx=P((.1, 'cash', .5), (.3, 'pop', .4), (.57, 'thud', .7))),
    dict(say="[flat] I am never eating again. [n] The next day, I'm hungry. So,", fn=s_end, music=.8, pad=.0, sfx=P((.12, 'thud', .4), (.57, 'whoosh', .4))),
]
