"""Short 170 — '365 buttons' trend (the year is 365 buttons and nobody's allowed to push them), 2027 family edition: 'In twenty twenty seven, I've got three hundred and sixty five buttons. And nobody's pushing them.' January the first: Dad eats my last selection-box chocolate (button); Nan calls me by the dog's name (button); my little brother breathes, loudly, in my direction (button). YOU CHOOSE the last one: A Mum says 'because I said so' (all 365 at once, the board explodes) / B Grandad thinks they're the telly remote (he's pressing all of them, he's found the snooker). It's half past nine on January the first and I've got no buttons left. 'So I start again. Because,' loops into 'In twenty twenty seven, I've got three hundred and sixty five buttons.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v123 import dg, SPOT
from v138 import selbox
from v145 import fc
from v149 import tv
from v151 import remote, screen

OUTFILE = 'Short 170 - 365 Buttons 2027.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 132; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1700; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty twenty seven,': '2027,', 'three hundred and sixty five buttons.': '365 buttons.', 'All three hundred and sixty five.': 'All 365.', 'Three, two, one.': '3, 2, 1.', 'Half past nine.': '9:30.'}
HIGHLIGHT = ['2027', '365', 'buttons', 'pushing', 'chocolate', 'button', 'dog', 'breathes', 'loudly', 'said', 'once', 'remote', 'snooker', 'left', 'again']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
ME = dict(skin=SKIN3, shirt=hexc('7a3ad0'), sleeve=hexc('7a3ad0'), stripe=WHITE, pants=hexc('22283a'), hair=(hexc('141010'), 'spiky'), scale=.85, seed=1701)
LIL = dict(skin=SKIN3, shirt=hexc('e8a020'), sleeve=hexc('e8a020'), pants=hexc('3a5a8a'), hair=(hexc('141010'), 'curly'), scale=.6, seed=1702)
GOLD = (230, 180, 40); RED = (212, 42, 42); BLUE = (40, 120, 220); GREEN = (40, 150, 80); PURP = (150, 70, 200)
def lenv(fl=()): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)] + list(fl), shadow_center=(0, 2, 0), shadow_size=18)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d

# 365 buttons on a board; pressed order is random but fixed
COLS, ROWS = 27, 14
ORDER = list(range(COLS * ROWS)); random.Random(365).shuffle(ORDER); ORDER = [i for i in ORDER if i < 365]
BX, BY, BZ, BW, BH = 0.0, 6.0, -2.6, 8.0, 4.2
def board(pressed=0, t=0.0, boom=0.0):
    o = [box(M(T(BX, BY, BZ), S(BW + .5, BH + .5, .3)), hexc('2a2a34'), .1, .1)] + [box(M(T(BX + q * (BW / 2 - .4), BY - BH / 2 - 1.8, BZ), S(.3, 3.6, .3)), hexc('2a2a34')) for q in (-1, 1)]
    on = set(ORDER[:pressed])
    for i in range(365):
        c, r = i % COLS, i // COLS
        x = BX - BW / 2 + .3 + c * (BW - .6) / (COLS - 1); y = BY + BH / 2 - .3 - r * (BH - .6) / (ROWS - 1); z = BZ + .2
        if boom > 0:
            rr = random.Random(i); x += rr.uniform(-1, 1) * 9 * boom; y += rr.uniform(-.4, 1) * 7 * boom; z += rr.uniform(0, 1) * 8 * boom
        p = i in on or boom > 0
        o.append(cyl(M(T(x, y, z - (.06 if p else 0)), Rx(math.pi / 2), S(.2, .12, .2)), (1, .2, .15) if p else (.25, .95, .4), .9))
    return o
def left(n): return tag('BUTTONS LEFT: %d' % (365 - n), 440, size=70, dark=True)
def room_(t, pressed=0, boom=0.0): return lounge(t, tree=False) + board(pressed, t, boom)
def press_flash(sg, at=.6): return .25 if abs(sg - at) < .03 else 0
def choc(h): return [box(M(h, T(0, -.2, .5), S(.35, .35, .2)), hexc('5a2a8a'), .9, .05)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = room_(t) + character(M(T(0, 0, 2.0)), ME, P_(mouth='flat', eyes='open', larm=(.4, -.6), rarm=(.4, -.6)), t)
    ov = [st('2027 =', t, .05, size=110, y=250, rot=-3, bg=BLUE), st('365 BUTTONS', t, .25, size=110, y=380, rot=2, bg=GREEN)] + ([st('DO NOT PUSH', t, d * .6, size=100, y=600, bg=RED)] if sg > .6 else [])
    return dict(items=items, cam=fc(4.0, .2, sg, 40, 36, 8.6, .1), env=lenv(), ov=ov, cap_y=1660)
def s_dad(t, d, G):
    sg = t / d; n = 1 if sg > .62 else 0
    items = room_(t, n) + character(M(T(-1.6, 0, 2.2), Ry(.3)), DAD0, P_(mouth='grin', eyes='happy', rarm=(1.6, .2), rprop=choc), t) + character(M(T(2.0, 0, 2.6), Ry(-.4)), ME, P_(mouth='flat' if not n else 'shock', eyes='wide'), t)
    items += selbox(M(T(-.4, 0.15, 3.6)))
    return dict(items=items, cam=fc(3.8, 1.0, sg, 40, 36, 8.8, .1), env=lenv(), ov=[tag('JANUARY 1ST', 300, size=90)] + ([left(n), st('BUTTON.', t, d * .62, size=120, y=600, bg=RED)] if n else []), cap_y=1660, flash=press_flash(sg, .62), flash_col=(1, .2, .2))
def s_nan(t, d, G):
    sg = t / d; n = 2 if sg > .55 else 1
    items = room_(t, n) + character(M(T(-1.6, 0, 2.2), Ry(.3)), NAN0, P_(mouth='open', talk=1, eyes='happy', rarm=(1.3, .3)), t) + character(M(T(2.0, 0, 2.6), Ry(-.4)), ME, P_(mouth='flat', eyes='tired'), t)
    items += dg(M(T(.4, 0, 4.0), Ry(-.2)), t, **SPOT, sit=True, s=1.0)[0]
    return dict(items=items, cam=fc(3.8, 1.0, sg, 40, 36, 8.8, .1), env=lenv(), ov=[st('"BISCUIT!"', t, .1, size=110, y=300, bg=(120, 70, 30)), left(n)] + ([st('BUTTON.', t, d * .55, size=120, y=600, bg=RED)] if sg > .55 else []), cap_y=1660, flash=press_flash(sg, .55), flash_col=(1, .2, .2))
def s_bro(t, d, G):
    sg = t / d; n = 3 if sg > .7 else 2
    items = room_(t, n) + character(M(T(-.2, 0, 3.2), Ry(.6)), LIL, P_(mouth='open', eyes='happy', hpitch=-.15 * abs(math.sin(t * 3))), t) + character(M(T(2.0, 0, 2.4), Ry(-.5)), ME, P_(mouth='flat', eyes='tired', hyaw=-.3), t)
    items += [ball(M(T(.4 + .6 * ((t * .8 + q / 3) % 1) * 3, 3.0, 3.2), S(.18 + .1 * q)), (.85, .9, 1), .2) for q in range(3)]
    return dict(items=items, cam=fc(3.4, 1.6, sg, 40, 36, 8.6, .1), env=lenv(), ov=[tag('LITTLE BRO: BREATHING', 300, size=72), left(n)] + ([st('BUTTON.', t, d * .7, size=120, y=600, bg=RED)] if sg > .7 else []), cap_y=1660, flash=press_flash(sg, .7), flash_col=(1, .2, .2))
def s_choice(t, d, G):
    items = room_(t, 3) + character(M(T(0, 0, 2.0)), ME, P_(mouth='flat', eyes='wide', larm=(1.2, .3), rarm=(1.2, .3)), t)
    return dict(items=items, cam=fc(4.0, .2, 0, 40, 40, 8.6, .1), env=lenv(), ov=[C.choice_ov(t, d, 'Who pushes the last button?', 'Mum: because I said so', 'Grandad: thinks it is the remote', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .5; k = max(0, (sg - .5) / .5)
    items = room_(t, 3, boom=ease(k) if b else 0) + character(M(T(-1.6, 0, 2.2), Ry(.3)), MUM0, P_(mouth='open', eyes='wide', larm=(1.0, .2), rarm=(1.8, .3)), t) + character(M(T(2.0, 0, 2.6), Ry(-.4)), ME, P_(mouth='shock', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)) if b else P_(mouth='flat', eyes='wide'), t)
    return dict(items=items, cam=fc(3.8, 1.0, sg, 40, 38, 8.8, .1), env=lenv([((0, 6, 0), (1.6, .4, .3), 20)] if b else []), ov=[C.banner_ov(t, 'A', 'Because I said so', y=140)] + ([st('ALL 365. AT ONCE.', t, d * .5, size=90, y=600, bg=RED)] if b else []), cap_y=1660, shake=.12 if b else 0, flash=.4 if abs(sg - .5) < .03 else 0, flash_col=(1, .3, .2))
def s_B(t, d, G):
    sg = t / d; b = sg > .5; n = min(365, 3 + int(max(0, sg - .2) * 600))
    items = room_(t, n) + character(M(T(-1.8, 0, 2.6), Ry(.4)), GRAN, P_(mouth='grin' if b else 'flat', eyes='happy' if b else 'open', rarm=(1.6, .2), rprop=remote), t)
    items += screen(3.0, 2.6, 1.0, 2.6, 1.6, 'snooker', t) if b else []
    return dict(items=items, cam=fc(3.8, 1.2, sg, 40, 36, 8.8, .1), env=lenv(), ov=[C.banner_ov(t, 'B', "Grandad: it's the remote", y=140), left(n)] + ([st('FOUND THE SNOOKER', t, d * .5, size=84, y=600, bg=BLUE)] if b else []), cap_y=1660)
def s_none(t, d, G):
    sg = t / d; items = room_(t, 365) + character(M(T(0, 0, 2.0)), ME, P_(mouth='sad', eyes='tired', hpitch=.15), t)
    return dict(items=items, cam=fc(4.0, .2, sg, 40, 34, 8.6, .1), env=lenv(), ov=[st('JAN 1ST, 9:30AM', t, .05, size=96, y=280, bg=(20, 20, 30)), left(365)], cap_y=1660, vig=.35)
def s_loop(t, d, G):
    sg = t / d; k = ease(min(1, sg * 1.4)); n = int(365 * (1 - k))
    items = room_(t, n) + character(M(T(0, 0, 2.0)), ME, P_(mouth='flat', eyes='open', rarm=(2.2, .3)), t)
    return dict(items=items, cam=fc(4.0, .2, sg, 36, 40, 8.6, .1), env=lenv(), ov=[tag('RESET', 300, size=110)], cap_y=1660)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[flat] In twenty twenty seven, I've got three hundred and sixty five buttons. [n] And nobody's pushing them.", fn=s_hook, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.6, 'boom', .5))),
    dict(say="[n] January the first. Dad eats my last chocolate. [flat] Button.", fn=s_dad, music=1.0, pad=.1, sfx=P((.62, 'buzz', .6),)),
    dict(say="[n] Nan calls me by the dog's name. [flat] Button.", fn=s_nan, music=1.0, pad=.1, sfx=P((.55, 'buzz', .6),)),
    dict(say="[n] My little brother breathes. Loudly. In my direction. [flat] Button.", fn=s_bro, music=1.0, pad=.1, sfx=P((.7, 'buzz', .6),)),
    dict(say="[n] You choose the last one. A, Mum. B, Grandad. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A. Mum says, because I said so. [drama] All three hundred and sixty five. At once.", fn=s_A, music=1.1, pad=.1, sfx=P((.5, 'boom', .6), (.55, 'buzz', .5))),
    dict(say="[n] B. Grandad thinks it's the remote. [flat] He's found the snooker.", fn=s_B, music=1.0, pad=.1, sfx=P((.25, 'buzz', .4), (.35, 'buzz', .4), (.45, 'buzz', .4), (.55, 'ding', .4))),
    dict(say="[flat] Half past nine. January the first. No buttons left.", fn=s_none, music=.4, pad=.1, sfx=P((.3, 'sad_trombone', .3),)),
    dict(say="[n] So I start again. [fast] Because,", fn=s_loop, music=1.0, pad=.0, sfx=P((.2, 'power_down', .3),)),
]
