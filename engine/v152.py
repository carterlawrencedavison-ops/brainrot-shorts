"""Short 152 — 'Tacky Christmas' trend (decorating as tacky as possible), family edition. 'This year, my family's doing a tacky Christmas. The tackier the better.' Nan: tinsel, on the cat. Dad: a light-up Santa, taller than the house. Grandad: a jumper that sings, it hasn't stopped since Tuesday. YOU CHOOSE what goes on top of the tree: A a flashing flamingo (so bright a plane lands in the garden) / B Grandad (Nan won't let him down till January). Then Mum walks in with one nice candle; everyone gasps: too tasteful. 'Because' loops into 'This year, my family's doing a tacky Christmas.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v85 import nightenv
from v94 import house
from v103 import plane
from v104 import cat
from v141 import notes
from v145 import fc, nt
from lib4 import SANTA

OUTFILE = 'Short 152 - Tacky Christmas.mp4'
HOOK = None
MUSIC = 'party'; BPM = 112; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1520; HANDHELD = True; GRADE = True
CAP_FIX = {'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['tacky', 'tackier', 'tinsel', 'cat', 'santa', 'house', 'jumper', 'sings', 'flamingo', 'grandad', 'plane', 'january', 'candle', 'gasps', 'tasteful', 'nan', 'dad']

MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None, shirt=hexc('2f6fd0'), sleeve=hexc('2f6fd0'), stripe=hexc('e8b830'))
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
CL = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1), (1, .3, .8)]
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def genv(): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.62, .6, .74), lights=[((0, 5, 8), (1.2, 1.0, .9), 18)])
def tinsel(cx, cy, cz, r, t, n=14, h=2.0):
    return [box(M(T(cx + math.cos(a) * r, cy + h * i / n, cz + math.sin(a) * r), Ry(-a), S(.5, .22, .22)), CL[(i + int(t * 4)) % 5], .7, .04) for i in range(n) for a in [i * 1.3]]
def sparkle(m, t, n=10):
    return [ball(M(m, T(math.cos(i * 2.4) * .9, 1.0 + (i % 5) * .55, .55), S(.22)), CL[(i + int(t * 5)) % 5], 1.0) for i in range(n)]
def flamingo(m, t, glow=True):
    p = hexc('ff5aa0'); g = .9 if (int(t * 4) % 2 == 0 and glow) else .3
    o = [ball(M(m, T(0, 1.8, 0), S(1.6, 1.0, 1.0)), p, g), cyl(M(m, T(.7, 2.9, 0), Rz(-.2), S(.25, 1.8, .25)), p, g), ball(M(m, T(.9, 3.9, 0), S(.55)), p, g), box(M(m, T(1.4, 3.8, 0), Rz(-.5), S(.6, .2, .2)), hexc('202020'))]
    return o + [cyl(M(m, T(q * .25, .7, 0), S(.1, 1.4, .1)), p, g * .6) for q in (-1, 1)] + [ball(M(m, T(1.05, 4.0, q * .3), S(.12)), BLACK) for q in (-1, 1)]
def garden(t): return ground(hexc('dfe6f0')) + house(0, -9, 10, 7, 'a85a48', lit=True) + snow(t, (0, 0, 0), 14, 20) + stars(90, 180, t=t)

def s_hook(t, d, G):
    sg = t / d; items = lounge(t)
    for x, s in ((-3.3, DAD0), (-1.1, NAN0), (1.1, GRAN), (3.3, MUM0)): items += character(M(T(x, 0, 2.4), Ry(-.08 * x)), s, dict(DOWN, mouth='grin', eyes='happy'), t)
    return dict(items=items, cam=fc(3.9, 2.4, sg, 40, 36, 4.6, .1), env=lenv(), ov=[st('TACKY CHRISTMAS', t, .05, size=100, y=300, rot=-3, bg=(255, 90, 160))] + ([st('THE TACKIER THE BETTER', t, d * .5, size=70, y=450, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(-1.8, 0, 2.6), Ry(.4)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, .6)), t)
    items += cat(M(T(1.6, 0, 2.6), Ry(-.3)), t, 'flat') + tinsel(1.6, .6, 2.6, 1.4, t, 16, 3.2)
    return dict(items=items, cam=fc(2.8, 2.6, sg, 40, 36, 4.8, .1), env=lenv(), ov=[tag('NAN', 300, size=100)] + ([st('TINSEL. ON THE CAT.', t, d * .3, size=80, y=460, bg=(255, 90, 160))] if sg > .3 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = garden(t)
    sb = M(T(4.6, 0, -2.0), Ry(-.2), S(2.6)); items += character(sb, SANTA, dict(mouth='grin', eyes='happy', larm=(2.4, .5), rarm=(.6, .3)), t)
    items += [ball(M(sb, T(math.cos(i * .7) * 1.4, .3 + i * .16, math.sin(i * .7) * .9 + .2), S(.16)), CL[(i + int(t * 6)) % 5], 1.0) for i in range(30)]
    items += character(M(T(-4.2, 0, 1.0), Ry(.3)), DAD0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.2, .5)), t)
    return dict(items=items, cam=cam((0, 9, 44), (.5, 8.5, -3), 40), env=genv(), ov=[tag('DAD', 300, size=100, dark=True)] + ([st('TALLER THAN THE HOUSE', t, d * .45, size=72, y=460)] if sg > .45 else []), cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.4)), GRAN, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t) + sparkle(M(T(0, 2.0, 2.4)), t, 12)
    return dict(items=items, cam=fc(1.4, 2.4, sg, 40, 35, 4.2, .1), env=lenv(), ov=[tag('GRANDAD', 300, size=100), *notes(t, 760, 620)] + ([st('SINCE TUESDAY', t, d * .5, size=90, y=460, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_choice(t, d, G):
    items = lounge(t, tree=False) + tree_pine(0, 0, 1.0, lights=True, t=t, star=False)
    return dict(items=items, cam=cam((0, 5.0, 15), (0, 4.4, 0), 40), env=lenv(), ov=[C.choice_ov(t, d, 'On top of the tree?', 'Flashing flamingo', 'Grandad', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .45; k = min(1, max(0, (sg - .45) / .4))
    items = garden(t) + tree_pine(-4, -2, 1.1, lights=True, t=t, star=False) + flamingo(M(T(-4, 8.6, -2), S(1.5)), t)
    items += plane(M(T(lerp(30, 5, eout(k)), lerp(14, 1.4, eout(k)), 0), Ry(math.pi), Rz(.12 * (1 - k)))) if b else []
    return dict(items=items, cam=cam((0, 8.5, 25), (-1.2, 8.0, -2), 46), env=genv(), ov=[C.banner_ov(t, 'A', 'Flashing flamingo', y=140)] + ([st('A PLANE LANDED', t, d * .7, size=84, y=420, bg=(40, 120, 220))] if sg > .7 else []), cap_y=1600, flash=(.35 if int(t * 4) % 2 == 0 else 0) * (1 - sg), flash_col=(1, .4, .7), shake=.05 if .78 < sg < .86 else 0)
def s_B(t, d, G):
    sg = t / d; items = lounge(t, tree=False) + tree_pine(0, 0, 1.3, lights=True, t=t, star=False)
    items += character(M(T(0, 8.2, 0)), GRAN, dict(mouth='flat', eyes='tired', larm=(2.6, .4), rarm=(2.6, .4)), t) + sparkle(M(T(0, 10.2, 0)), t, 12)
    items += character(M(T(3.6, 0, 3.0), Ry(-.4)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=cam((0, 8.5, 26), (.6, 8.2, 0), 44), env=lenv(), ov=[C.banner_ov(t, 'B', 'Grandad', y=140)] + ([st('TILL JANUARY', t, d * .55, size=96, y=420, bg=(40, 120, 220))] if sg > .55 else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; b = sg > .3; items = lounge(t)
    candle = lambda h: [cyl(M(h, T(0, -.3, .5), S(.35, .7, .35)), hexc('f4ecd8'), .1), ball(M(h, T(0, .2, .5), S(.14, .24, .14)), (1, .8, .3), 1.0)]
    items += character(M(T(0, 0, 2.6)), MUM0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.4, .3), rprop=candle), t)
    for x, s in ((-3.4, DAD0), (3.4, NAN0)): items += character(M(T(x, 0, 1.6), Ry(-.35 * x / 3.4)), s, dict(mouth='shock' if b else 'grin', eyes='wide' if b else 'happy', larm=(1.6, .8) if b else (.1, .05), rarm=(1.6, .8) if b else (.1, .05)), t)
    return dict(items=items, cam=fc(3.9, 2.0, sg, 40, 36, 4.6, .1), env=lenv(), ov=[tag('MUM: ONE NICE CANDLE', 300, size=64)] + ([st('TOO TASTEFUL', t, d * .55, size=100, y=460)] if sg > .55 else []), cap_y=1600, shake=.03 if .3 < sg < .4 else 0)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] This year, my family's doing a tacky Christmas. [up] The tackier the better.", fn=s_hook, music=1.0, pad=.3, sfx=P((.02, 'boom', .5), (.5, 'riser', .3))),
    dict(say="[flat] Nan. [n] Tinsel. On the cat.", fn=s_nan, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.3, 'ding', .5))),
    dict(say="[flat] Dad. [n] A light-up Santa. [flat] Taller than the house.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.45, 'boom', .5))),
    dict(say="[flat] Grandad. [n] A jumper that sings. [flat] It hasn't stopped since Tuesday.", fn=s_gran, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'scratch', .4))),
    dict(say="[n] You choose what goes on top of the tree. A, a flashing flamingo. B, Grandad. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.3, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, the flamingo's so bright, [flat] a plane lands in the garden.", fn=s_A, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.5, 'whoosh', .6), (.8, 'thud', .7))),
    dict(say="[n] If you picked B, Grandad's on top of the tree. [flat] Nan won't let him down till January.", fn=s_B, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.55, 'ding', .5))),
    dict(say="[n] Then Mum walks in with one nice candle. [drama] Everyone gasps. [flat] Too tasteful. [n] Because", fn=s_loop, music=.9, pad=.0, sfx=P((.02, 'pop', .4), (.3, 'scratch', .5), (.55, 'boom', .5))),
]
