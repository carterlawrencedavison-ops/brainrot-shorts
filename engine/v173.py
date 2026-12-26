"""Short 173 — 'Schedule' meme trend (a deadpan hour-by-hour daily schedule), Grandad edition: 'This is Grandad's schedule. For the week after Christmas.' A schedule card fills up line by line. Nine AM wake up, nine oh one back to sleep; ten AM cheese for breakfast (a whole wheel); eleven, turkey sandwich number nine; twelve, stares out of the window with the dog (same face). YOU CHOOSE one o'clock: A try on every jumper he got, at once (Nan rolls him to the shops) / B build the Lego (four hours, one piece missing: it's in his slipper). Three PM nap with the paper on his face; five PM tells everyone he's had a very busy day (Nan's face). 'Tomorrow? Same again. Because,' loops into 'This is Grandad's schedule.' ~30s loop."""
import math, random, functools
from common import *
from lib2 import *
import ui, choices as C
from PIL import Image, ImageDraw
from v3 import NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v123 import dg, SPOT, arm
from v142 import zz
from v145 import fc

OUTFILE = 'Short 173 - Grandads Schedule.mp4'
HOOK = None
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1730; HANDHELD = True; GRADE = True
CAP_FIX = {'Nine AM.': '9AM.', 'Nine oh one.': '9:01.', 'Ten AM.': '10AM.', 'Eleven.': '11AM.', 'Twelve.': '12PM.', "One o'clock.": '1PM.',
           'Three PM.': '3PM.', 'Five PM.': '5PM.', 'Number nine.': 'Number 9.', 'Three, two, one.': '3, 2, 1.', 'Four hours.': '4 hours.'}
HIGHLIGHT = ['schedule', '9am', '9', '01', '10am', '11am', '12pm', '1pm', '3pm', '5pm', 'sleep', 'cheese', 'wheel', 'sandwich', 'nine', 'window', 'dog', 'face',
             'jumper', 'lego', 'once', 'rolls', 'missing', 'slipper', 'nap', 'paper', 'busy', 'again']

GRAN = dict(GRANDAD)
NAN0 = dict(NAN, sleeve=NAN['shirt'])
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def lenv(fl=()): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)] + list(fl), shadow_center=(0, 2, 0), shadow_size=18)
def room_(t): return lounge(t, tree=True)

# ---------- the schedule card ----------
LINES = [('9:00AM', 'WAKE UP'), ('9:01', 'BACK TO SLEEP'), ('10:00', 'CHEESE'), ('11:00', 'SANDWICH NO. 9'), ('12:00', 'STARE (WITH DOG)'),
         ('1:00PM', 'A OR B?'), ('3:00', 'NAP'), ('5:00', '"VERY BUSY DAY"')]
@functools.lru_cache(maxsize=16)
def card_img(n, a_or_b=''):
    W = 920; show = LINES[max(0, n - 4):n]; H = 120 + 74 * max(1, len(show))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 10, W - 6, H - 4), 34, fill=(20, 22, 30, 120))
    d.rounded_rectangle((0, 0, W - 12, H - 14), 34, fill=(252, 248, 236, 255), outline=(40, 40, 40, 255), width=6)
    d.rounded_rectangle((0, 0, W - 12, 96), 34, fill=(46, 140, 70, 255)); d.rectangle((0, 60, W - 12, 96), fill=(46, 140, 70, 255))
    f1 = ui.font(58); f2 = ui.font(48)
    tt = "GRANDAD'S SCHEDULE"; w = d.textlength(tt, font=f1); d.text(((W - 12 - w) / 2, 12), tt, font=f1, fill=(255, 255, 255))
    for i, (tm, what) in enumerate(show):
        y = 112 + 74 * i
        if tm == '1:00PM' and a_or_b: what = a_or_b
        d.text((34, y), tm, font=f2, fill=(212, 42, 42)); d.text((300, y), what, font=f2, fill=(24, 24, 28))
        if i < len(show) - 1 or n == 0: pass
    if n == 0:
        d.text((34, 112), '...', font=f2, fill=(120, 120, 120))
    return im
def card(n, t=0.0, t0=-9, ab=''):
    return (card_img(n, ab), 540, 120 + (120 + 74 * max(1, min(4, n))) // 2, 1.0, pop(t, t0) if t0 > -9 else 1.0)
def card_step(t, d, a, b, at=.5): return card(b if t / d > at else a, t, d * at if t / d > at else -9)

# ---------- props ----------
def cheese(h): return [cyl(M(h, T(-.6, -.9, 1.3), Rx(math.pi / 2), S(2.6, .9, 2.6)), hexc('f0c43a'), .1), cyl(M(h, T(-.6, -.9, 1.76), Rx(math.pi / 2), S(2.2, .04, 2.2)), hexc('ffe27a'), .1)]
def sandwich(h): return [box(M(h, T(0, -.2, .6), Rz(.3), S(1.0, .18, .9)), hexc('e8c88a'), 0, .04), box(M(h, T(0, -.05, .6), Rz(.3), S(.95, .14, .85)), hexc('f0e8e0'), 0, .02), box(M(h, T(0, .1, .6), Rz(.3), S(1.0, .18, .9)), hexc('e8c88a'), 0, .04)]
def plates(x, z, n): return [cyl(M(T(x, 2.7 + .12 * i, z), S(1.1, .06, 1.1)), WHITE, .2) for i in range(n)] + [box(M(T(x, 1.3, z), S(1.6, 2.6, 1.6)), hexc('6b4430'), 0, .05)]
def paper_face(hd): return [box(M(hd, T(0, .05, .66), Rx(-.15), S(1.7, 1.25, .04)), hexc('ecebe4'), 0, .02)] + [box(M(hd, T(0, .35 - .2 * i, .69), Rx(-.15), S(1.3, .06, .02)), hexc('8a8a8a')) for i in range(4)]
def lego(x, z, t, missing=True):
    o = []; r = random.Random(4)
    for lv in range(7):
        w = 6 - lv * .6
        for j in range(int(w / .8)):
            if missing and lv == 3 and j == 2: continue
            bx = x - w / 2 + .4 + j * .8; c = hexc(('2f6fd0', '1f4fa8', '4a8ae0')[(lv + j) % 3])
            o += [box(M(T(bx, .3 + lv * .6, z), S(.76, .56, 1.4)), c, .35, .03)] + [cyl(M(T(bx, .64 + lv * .6, z), S(.16, .12, .16)), c, .35)]
    return o
def slipper(x, z, brick=False):
    o = [box(M(T(x, .25, z), S(1.0, .5, 1.8)), hexc('7a3a2a'), 0, .2), box(M(T(x, .55, z + .4), S(1.0, .3, .9)), hexc('a85a3a'), 0, .15)]
    if brick: o += [box(M(T(x, .65, z - .3), Rz(.4), S(.76, .56, .76)), hexc('2f6fd0'), .5, .03)]
    return o
def jumpball(x, y, z, r=2.4, roll=0.0):
    o = []; cols = ('d42a2a', '2e9a4a', 'e8c030', 'ffffff', '7a3ad0')
    for i in range(5):
        o.append(ball(M(T(x, y, z), Rz(roll), Ry(i * .6), S(2 * r * (1 - i * .03), 2 * r * (1 - i * .03), 2 * r * (1 - i * .03) * (.92 + .04 * i))), hexc(cols[i]), .1))
    o += [box(M(T(x, y, z), Rz(roll + a), T(0, 0, r * .96), S(r * .9, .25, .1)), hexc(cols[k % 5]), .1, .02) for k, a in enumerate((0, .8, 1.6, 2.4))]
    return o
def bigslip(x, z, b): return [(k, M(T(x, 0, z), S(1.7), T(-x, 0, -z), m), c, e, bv) for k, m, c, e, bv in slipper(x, z, b)]
def window(z=4.2, w=8.0, h=6.4, y0=1.5):
    fr = hexc('f4f0e8'); o = [box(M(T(0, y0, z), S(w + .8, .5, .5)), fr), box(M(T(0, y0 + h, z), S(w + .8, .5, .5)), fr)] + [box(M(T(s * w / 2, y0 + h / 2, z), S(.5, h, .5)), fr) for s in (-1, 1)]
    return o + [box(M(T(0, y0 + .1, z + .5), S(w + 1.4, .3, 1.2)), fr)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = room_(t) + arm(0, 1.2, '6a3a2a') + character(M(T(0, 0, 1.4)), GRAN, dict(SIT, **P_(mouth='flat', eyes='open')), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 6.8, .1), env=lenv(), ov=[card(0, t, .05)], cap_y=1660)
def s_wake(t, d, G):
    sg = t / d; b = sg > .5
    p = P_(mouth='open', eyes='open', larm=(2.6, .5), rarm=(2.6, .5)) if not b else P_(mouth='flat', eyes='closed', hpitch=.25, hroll=.15)
    items = room_(t) + arm(0, 1.2, '6a3a2a') + character(M(T(0, 0, 1.4)), GRAN, dict(SIT, **p), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 6.8, .1), env=lenv(), ov=[card_step(t, d, 1, 2)] + (zz(t, 700, 760) if b else []), cap_y=1660)
def s_cheese(t, d, G):
    sg = t / d; b = sg > .55
    items = room_(t) + character(M(T(0, 0, 2.2)), GRAN, P_(mouth='grin' if b else 'smile', eyes='happy', larm=(1.1, .05), rarm=(1.1, .05), lprop=None, rprop=cheese), t)
    return dict(items=items, cam=fc(2.6, 2.2, sg, 40, 36, 6.4, .1), env=lenv(), ov=[card(3, t, .05)] + ([st('A WHOLE WHEEL', t, d * .55, size=96, y=720, bg=GOLD)] if b else []), cap_y=1660)
def s_sand(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t) + character(M(T(-1.0, 0, 2.2), Ry(.2)), GRAN, P_(mouth='open', talk=1, eyes='happy', rarm=(1.5, .1), rprop=sandwich), t) + plates(2.4, 2.6, 8)
    return dict(items=items, cam=fc(3.2, 2.2, sg, 40, 36, 6.4, .1), env=lenv(), ov=[card(4, t, .05)] + ([st('NUMBER 9', t, d * .45, size=110, y=720, bg=RED)] if b else []), cap_y=1660)
def s_window(t, d, G):
    sg = t / d; b = sg > .55
    items = room_(t) + character(M(T(-1.3, 0, 2.0)), GRAN, P_(mouth='flat', eyes='open', larm=(.6, -.3), rarm=(.6, -.3)), t)
    items += dg(M(T(1.4, 1.0, 2.2)), t, **SPOT, sit=True, s=1.15)[0] + [box(M(T(1.4, .5, 2.2), S(2.2, 1.0, 2.2)), hexc('6b4430'), 0, .05)] + window(3.6)
    return dict(items=items, cam=fc(3.0, 2.2, sg, 40, 34, 6.6, .1), env=lenv(), ov=[card(5, t, .05)] + ([st('SAME FACE', t, d * .55, size=110, y=720, bg=BLUE)] if b else []), cap_y=1660)
def s_choice(t, d, G):
    items = room_(t) + character(M(T(0, 0, 2.0)), GRAN, P_(mouth='smile', eyes='open', larm=(1.2, .3), rarm=(1.2, .3)), t)
    return dict(items=items, cam=fc(2.6, 2.0, 0, 40, 40, 7.4, .1), env=lenv(), ov=[C.choice_ov(t, d, "Grandad's 1PM?", 'Try on EVERY jumper', 'Build the Lego', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .5; k = max(0, (sg - .5) / .5); x = lerp(0, -3.0, ease(k)) if b else 0
    items = room_(t) + jumpball(x, 3.0, 2.4, 3.0, k * 2.0) + character(M(T(x, 2.3, 2.4)), GRAN, P_(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)), t)
    if b: items += character(M(T(x + 4.2, 0, 2.6), Ry(-1.2)), NAN0, P_(mouth='flat', eyes='tired', larm=(1.6, .1), rarm=(1.6, .1), lean=.3), t)
    return dict(items=items, cam=fc(3.8, 2.4, sg, 40, 38, 7.8, .1), env=lenv(), ov=[C.banner_ov(t, 'A', 'Every jumper. At once.', y=140)] + ([st('NAN ROLLS HIM TO THE SHOPS', t, d * .5, size=64, y=440, bg=RED)] if b else []), cap_y=1660)
def s_B(t, d, G):
    sg = t / d; b = sg > .6
    items = room_(t) + lego(-.2, 0.0, t) + character(M(T(1.8, 0, 2.6), Ry(-.5)), GRAN, dict(SIT, **P_(mouth='sad' if not b else 'shock', eyes='tired' if not b else 'wide', jump=-1.45, rarm=(1.3, .2))), t) + bigslip(3.0, 4.6, b)
    return dict(items=items, cam=fc(3.2, 2.6, sg, 40, 36, 5.8, .1), env=lenv(), ov=[C.banner_ov(t, 'B', 'The Lego. 4 hours.', y=140)] + ([st('1 PIECE MISSING', t, d * .25, size=90, y=440, bg=BLUE)] if not b else [st('IN HIS SLIPPER', t, d * .6, size=96, y=440, bg=BLUE)]), cap_y=1660)
def s_nap(t, d, G):
    sg = t / d; items = room_(t) + arm(0, 1.2, '6a3a2a') + character(M(T(0, 0, 1.4)), dict(GRAN, head_extra=paper_face), dict(SIT, **P_(mouth='open', eyes='closed', hpitch=-.25 + .04 * math.sin(t * 3))), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 6.8, .1), env=lenv(), ov=[card(7, t, .05)] + zz(t, 720, 820), cap_y=1660)
def s_busy(t, d, G):
    sg = t / d; b = sg > .55
    items = room_(t) + character(M(T(-1.6, 0, 2.2), Ry(.35)), GRAN, P_(mouth='open', talk=1, eyes='happy', larm=(1.6, .5), rarm=(1.6, .5)), t) + character(M(T(1.8, 0, 2.6), Ry(-.4)), NAN0, P_(mouth='flat', eyes='tired', larm=(1.1, -.5), rarm=(1.1, -.5)), t)
    return dict(items=items, cam=fc(3.4, 2.4, sg, 40, 35, 6.6, .1), env=lenv(), ov=[card(8, t, .05)] + ([st("NAN'S FACE", t, d * .55, size=100, y=720, bg=GREEN)] if b else []), cap_y=1660)
def s_loop(t, d, G):
    sg = t / d; items = room_(t) + arm(0, 1.2, '6a3a2a') + character(M(T(0, 0, 1.4)), GRAN, dict(SIT, **P_(mouth='smile', eyes='open')), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 38, 6.8, .1), env=lenv(), ov=[st('TOMORROW: SAME AGAIN', t, .05, size=84, y=300, bg=GREEN)], cap_y=1660)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[flat] This is Grandad's schedule. [n] For the week after Christmas.", fn=s_hook, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.1, 'pop', .4))),
    dict(say="[n] Nine AM. Wake up. [flat] Nine oh one. Back to sleep.", fn=s_wake, music=1.0, pad=.1, sfx=P((.05, 'ding', .4), (.5, 'pop', .4), (.55, 'huss', .4))),
    dict(say="[n] Ten AM. Cheese for breakfast. [flat] A whole wheel.", fn=s_cheese, music=1.0, pad=.1, sfx=P((.05, 'pop', .4), (.55, 'thud', .5))),
    dict(say="[n] Eleven. Turkey sandwich. [flat] Number nine.", fn=s_sand, music=1.0, pad=.1, sfx=P((.05, 'pop', .4), (.45, 'ding', .4))),
    dict(say="[n] Twelve. Stares out of the window. With the dog. [flat] Same face.", fn=s_window, music=.8, pad=.1, sfx=P((.05, 'pop', .4), (.55, 'scratch', .4))),
    dict(say="[n] One o'clock. You choose. A, every jumper. B, the Lego. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A. Every jumper. At once. [flat] Nan rolls him to the shops.", fn=s_A, music=1.1, pad=.1, sfx=P((.05, 'boom', .4), (.5, 'whoosh', .5))),
    dict(say="[n] B. The Lego. Four hours. One piece missing. [flat] It's in his slipper.", fn=s_B, music=1.0, pad=.1, sfx=P((.25, 'sad_trombone', .3), (.6, 'ding', .5))),
    dict(say="[n] Three PM. Nap. [flat] With the paper on his face.", fn=s_nap, music=.6, pad=.1, sfx=P((.05, 'pop', .4), (.5, 'huss', .4))),
    dict(say="[n] Five PM. Tells everyone he's had a very busy day.", fn=s_busy, music=1.0, pad=.1, sfx=P((.05, 'pop', .4), (.6, 'scratch', .4))),
    dict(say="[n] Tomorrow? Same again. [fast] Because,", fn=s_loop, music=1.0, pad=.0, sfx=P((.1, 'whoosh', .3),)),
]
