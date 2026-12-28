"""Short 185 — 'Hollow Purple' trend (the anime 'red + blue = purple' energy-sphere lip-sync with the purple orb filter), the week after Christmas leftovers edition. A kid in the kitchen: 'Leftover technique. Turkey.' (red orb), 'Reversal. Christmas pudding.' (blue orb), 'Hollow technique. The Boxing Day sandwich.' (hands together, giant purple orb, flash). Dad takes one bite: he's been floating since Tuesday. YOU CHOOSE the next combo: A sprouts and custard (the orb goes green, the dog won't look at me) / B mince pie and gravy (it goes straight through the wall, next door's got a skylight now). Then Nan walks in and does all the leftovers at once: the whole kitchen goes purple, the fridge is empty. 'Good thing Mum's bought another turkey. Leftover technique.' loops into 'Leftover technique. Turkey.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, kitchen
from v19 import pop
from v64 import tag, st
from v123 import dg, SPOT
from v145 import fc
from v176 import fridge
from lib4 import turkey, pudding, sprouts, gravy
from v73 import mince_pie

OUTFILE = 'Short 185 - Hollow Purple Leftovers.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1850; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['leftover', 'technique.', 'turkey.', 'reversal.', 'pudding.', 'hollow', 'sandwich.', 'floating', 'tuesday.', 'choose.', 'sprouts', 'custard.',
             'mince', 'gravy.', 'green.', 'dog', 'wall.', 'skylight', 'nan', 'once.', 'another', 'turkey']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
ME = dict(skin=SKIN, shirt=hexc('3a2a5a'), sleeve=hexc('3a2a5a'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), hair=(hexc('5c3317'), 'spiky'), scale=.8, seed=1851)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 160, 70); PURP = (140, 50, 210); FCOL = (170, 60, 255)
ORB_R = hexc('ff3030'); ORB_B = hexc('3a8aff'); ORB_P = hexc('a040ff'); ORB_G = hexc('50e060')
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d

def kenv(tint=None, k=1.0):
    if tint is None:
        return env(INDOOR, sun_col=(.66, .62, .56), amb_sky=(.6, .58, .54), amb_gnd=(.32, .28, .24), lights=[((0, 7, 10), (1.0, .9, .8), 18), ((-7, 6, -2), (.8, .7, .6), 14)], shadow_center=(0, 2, 1), shadow_size=18)
    r, g, b = tint
    return env(INDOOR, sun_col=(.4 + .3 * r, .4 + .3 * g, .4 + .3 * b), amb_sky=(.3 + .35 * r, .3 + .35 * g, .3 + .35 * b), amb_gnd=(.2, .16, .22),
               lights=[((0, 7, 10), (.8, .75, .8), 16), ((-5, 4, 3), (1.4 * r * k, 1.4 * g * k, 1.4 * b * k), 14), ((5, 4, 3), (1.4 * r * k, 1.4 * g * k, 1.4 * b * k), 14)], shadow_center=(0, 2, 1), shadow_size=18)
T_RED = (1.0, .25, .25); T_BLUE = (.3, .55, 1.0); T_PURP = (.75, .3, 1.0); T_GREEN = (.35, 1.0, .4)

def orb(m, col, t, r=.5, n=6):
    """glowing orb with little orbiting sparks; m = centre matrix"""
    p = 1 + .08 * math.sin(t * 14)
    o = [ball(M(m, S(r * p)), col, 1.0), ball(M(m, S(r * .3 * p)), WHITE, 1.0)]
    for i in range(n):
        a = t * 5 + i * 2 * math.pi / n; e = math.sin(t * 3 + i) * .5
        o.append(ball(M(m, T(r * 1.45 * math.cos(a), r * 1.45 * e, r * 1.45 * math.sin(a)), S(r * .12)), col, 1.0))
    return o
def orb_h(col, t, r=.45): return lambda h: orb(M(h, T(0, -.1, .9)), col, t, r)
def food_h(fn, t=0.0, s=.35): return lambda h: fn(M(h, T(0, .2, .9), S(s)))
def turkey_h(t): return lambda h: turkey(M(h, T(0, .25, .9), S(.33))) + orb(M(h, T(0, .55, .9)), ORB_R, t, .25, 4)
def pud_h(t): return lambda h: pudding(M(h, T(0, .25, .9), S(.33))) + orb(M(h, T(0, .6, .9)), ORB_B, t, .25, 4)
def ffood(fn, x, y, z, col, t, s=.45, r=.75):
    """leftover floating in a glowing orb"""
    b = .12 * math.sin(t * 4)
    return orb(M(T(x, y + b, z - .3)), col, t, r, 6) + fn(M(T(x, y - .25 + b, z + .2), Ry(t * 1.5), S(s)))
def sandwich(m, s=1.0):
    return [box(M(m, S(s), T(0, 0, 0), S(1.6, .3, 1.4)), hexc('e8c88a'), 0, .06), box(M(m, S(s), T(0, .25, 0), S(1.65, .16, 1.45)), hexc('c8823e'), 0, .03),
            box(M(m, S(s), T(0, .38, 0), S(1.6, .1, 1.4)), hexc('5aa83e'), 0, .02), box(M(m, S(s), T(0, .5, 0), S(1.65, .12, 1.45)), hexc('4a2a1a'), 0, .02),
            box(M(m, S(s), T(0, .72, 0), S(1.6, .3, 1.4)), hexc('e8c88a'), 0, .06)]
def sand_h(h): return sandwich(M(h, T(0, -.2, .7), Rz(.25)), .55)
def cust(m): return [cyl(M(m, T(0, .4, 0), S(1.6, .8, 1.6)), hexc('f5d040'), .1), cyl(M(m, T(0, .02, 0), S(1.9, .08, 1.9)), WHITE)]

def kit(t, fridge_open=0.0, hole=False):
    o = kitchen(t) + fridge(-6.5, -6.0, fridge_open)
    o += [box(M(T(4.5, 2.9, -1.2), S(5, .3, 2.4)), hexc('8a5a3a'), 0, .08)] + [box(M(T(4.5 + a, 1.4, -1.2 + b), S(.25, 2.8, .25)), hexc('6b4430')) for a in (-2.2, 2.2) for b in (-.9, .9)]
    o += turkey(M(T(3.5, 3.05, -1.2), S(.5)), .4) + pudding(M(T(5.6, 3.05, -1.2), S(.4)))
    if hole:
        o += [box(M(T(7.5, 5.5, -7.9), Rz(.3), S(4.4, 4.0, .4)), hexc('3a2a2a'), 0, 0), box(M(T(7.5, 5.5, -7.6), Rz(.3), S(3.4, 3.0, .3)), (.55, .75, 1.0), 1.0, 0),
              box(M(T(7.0, 5.8, -7.4), S(1.2, .8, .2)), WHITE, .9, 0), box(M(T(8.2, 5.2, -7.4), S(.9, .6, .2)), WHITE, .9, 0)]
    return o

def bright(t, t0, k=.7, sp=3.0): return k * max(0, 1 - (t - t0) * sp) if t >= t0 else 0

# ---------- shots ----------
def s_red(t, d, G):
    sg = t / d; b = sg > .45
    items = kit(t) + character(M(T(0, 0, 1.8), Ry(.1)), ME, P_(mouth='flat', eyes='open', brows='angry', rarm=(1.9, -.4)), t) + ffood(turkey, 1.3, 4.0, 2.2, ORB_R, t, .45 if b else .2, .8)
    ov = [st('LEFTOVER TECHNIQUE', t, .02, size=96, y=300, bg=(30, 20, 40))] + ([st('TURKEY', t, d * .45, size=140, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=fc(1.5, 1.8, sg, 38, 33, 4.2, .12), env=kenv(T_RED, .8 + .2 * math.sin(t * 9)), ov=ov, cap_y=1640, flash=bright(t, 0, .4), flash_col=(255, 60, 60))
def s_blue(t, d, G):
    sg = t / d; b = sg > .3
    items = kit(t) + character(M(T(0, 0, 1.8), Ry(-.1)), ME, P_(mouth='flat', eyes='open', brows='angry', rarm=(1.9, -.4), larm=(1.9, -.4)), t) + ffood(turkey, 1.3, 4.0, 2.2, ORB_R, t, .45, .8) + ffood(pudding, -1.3, 4.0, 2.2, ORB_B, t, .45 if b else .2, .8)
    ov = [st('REVERSAL', t, .02, size=110, y=300, bg=(30, 20, 40))] + ([st('CHRISTMAS PUDDING', t, d * .3, size=100, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=fc(1.5, 1.8, sg, 36, 32, 4.2, .12), env=kenv(T_BLUE, .9), ov=ov, cap_y=1640, flash=bright(t, 0, .4), flash_col=(60, 120, 255))
def s_purple(t, d, G):
    sg = t / d; t0 = d * .45; on = t >= t0
    if not on:
        items = kit(t) + character(M(T(0, 0, 1.8)), ME, P_(mouth='flat', eyes='open', brows='angry', rarm=(1.9, -.7), larm=(1.9, -.7)), t) + ffood(turkey, 1.5 - .3 * sg, 4.7, 2.2, ORB_R, t, .45, .8) + ffood(pudding, -1.5 + .3 * sg, 4.7, 2.2, ORB_B, t, .45, .8)
        return dict(items=items, cam=fc(1.6, 1.8, sg, 36, 32, 4.4, .12), env=kenv(T_PURP, .7), ov=[st('HOLLOW TECHNIQUE', t, .02, size=96, y=300, bg=PURP)], cap_y=1640, vig=.4)
    k = ease(min(1, (t - t0) / .4))
    items = kit(t) + character(M(T(0, 0, 1.2)), ME, P_(mouth='grin', eyes='wide', brows='angry', rarm=(1.3, -.8), larm=(1.3, -.8)), t)
    items += orb(M(T(0, 5.2 + .8 * k, .8)), ORB_P, t, .5 + .9 * k, 8) + sandwich(M(T(0, 5.0 + .8 * k, 1.8), Ry(t * 2)), .4 + .5 * k)
    ov = [st('HOLLOW TECHNIQUE', t, .02, size=96, y=300, bg=PURP), st('THE BOXING DAY SANDWICH', t, t0 + .1, size=76, y=450, bg=GOLD)]
    return dict(items=items, cam=fc(1.8, 1.2, sg, 38, 36, 5.6, .12), env=kenv(T_PURP, 1.3), ov=ov, cap_y=1640, flash=bright(t, t0, .9, 2.2), flash_col=FCOL, shake=.07 * max(0, 1 - (t - t0)))
def s_dad(t, d, G):
    sg = t / d; b = sg > .4
    y = 0 if not b else lerp(0, 2.6, ease(min(1, (sg - .4) / .4))) + .15 * math.sin(t * 3)
    items = kit(t) + character(M(T(0, y, 1.4), Rz(.08 * math.sin(t * 2) if b else 0)), DAD0, P_(mouth='open' if not b else 'shock', eyes='happy' if not b else 'wide', rarm=(1.6, -.1), rprop=sand_h,
                                                                                         larm=(1.4, .8) if b else (.1, .05), lleg=-.3 if b else 0, rleg=.3 if b else 0), t)
    if b: items += [ball(M(T(.5 * math.cos(t * 4 + i * 2.1), y + 2.5 + .4 * math.sin(t * 4 + i), 1.4 + .5 * math.sin(t * 4 + i * 2.1)), S(.12)), ORB_P, 1.0) for i in range(3)]
    ov = [tag('DAD: ONE BITE', 300, size=90)] + ([st('FLOATING SINCE TUESDAY', t, d * .45, size=76, y=450, bg=PURP)] if b else [])
    return dict(items=items, cam=frame_cam([(-1.8, 0, 1.4), (1.8, 0, 1.4)], (0, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.3, height=7.6 + y), env=kenv(T_PURP, .5) if b else kenv(), ov=ov, cap_y=1640)
def kid_choice(t):
    return kit(t) + character(M(T(0, 0, 1.4)), ME, P_(mouth='smile', eyes='open', brows='angry', rarm=(1.4, .25), rprop=orb_h(ORB_P, t, .3), larm=(1.4, .25)), t)
def ccam(): return dict(eye=(0, 3.1, 12.5), target=(0, 2.35, 1.4), fov=34)
Q = 'Next combo?'; A_ = 'Sprouts + custard'; B_ = 'Mince pie + gravy'
def s_choice(t, d, G):
    return dict(items=kid_choice(t), cam=ccam(), env=kenv(T_PURP, .5), ov=[C.choice_ov(t, d, Q, A_, B_, t_count=9, y=1250)], cap_y=270)
def s_choice2(t, d, G):
    return dict(items=kid_choice(t), cam=ccam(), env=kenv(T_PURP, .5), ov=[C.choice_ov(t + 1, d, Q, A_, B_, t_count=(d - 1.3 + 1) / d, step=.4, y=1250)], cap_y=270)
def s_A(t, d, G):
    sg = t / d; b = sg > .5
    items = kit(t) + character(M(T(1.4, 0, 1.4), Ry(-.3)), ME, P_(mouth='shock' if b else 'flat', eyes='wide' if b else 'open', brows=None if b else 'angry', rarm=(1.6, -.3), rprop=lambda h: sprouts(M(h, T(0, .2, .9), S(.33))) + orb(M(h, T(0, .55, .9)), ORB_G, t, .25, 4),
                                                         larm=(1.6, -.3), lprop=lambda h: cust(M(h, T(0, .2, .9), S(.33)))), t)
    items += orb(M(T(-.2, 3.4, 2.4)), ORB_G, t, .55 + .1 * sg, 6) if not b else []
    items += dg(M(T(-2.0, 0, 1.6), Ry(.6 if not b else 3.0)), t, **SPOT, sit=True, s=1.0, eyes='open')[0]
    ov = [C.banner_ov(t, 'A', 'Sprouts + custard', y=140), st('IT GOES GREEN', t, d * .15, size=96, y=330, bg=GREEN)] + ([tag("THE DOG WON'T LOOK AT ME", 470, size=60)] if b else [])
    return dict(items=items, cam=fc(2.2, 1.5, sg, 38, 34, 4.6, .15), env=kenv(T_GREEN, .9), ov=ov, cap_y=1640)
def s_B(t, d, G):
    sg = t / d; t0 = d * .3; on = t >= t0
    hole = sg > .45
    items = kit(t, hole=hole) + character(M(T(-1.2, 0, 1.4), Ry(.5)), ME, P_(mouth='grin' if on else 'flat', eyes='wide', brows='angry', rarm=(1.6, -.1), larm=(1.6, -.1),
                                                                         rprop=None if on else (lambda h: mince_pie(M(h, T(0, .2, .9)), .4)), lprop=None if on else (lambda h: gravy(M(h, T(0, .1, .9), S(.4))))), t)
    if on and not hole:
        k = (t - t0) / (d * .15)
        items += orb(M(T(lerp(-.6, 7.5, k), 3.4, lerp(2.0, -7.6, k))), ORB_P, t, .7, 6)
    ov = [C.banner_ov(t, 'B', 'Mince pie + gravy', y=140)] + ([st('THROUGH THE WALL', t, t0, size=96, y=330, bg=PURP)] if on else []) + ([tag("NEXT DOOR'S GOT A SKYLIGHT", 470, size=58)] if sg > .6 else [])
    cam = frame_cam([(-2.0, 0, 1.4), (7.5, 0, -7.5)], (-.25, .1, 1), fov=40, margin=1.15, height=8.5)
    return dict(items=items, cam=cam, env=kenv(T_PURP, .9) if on else kenv(), ov=ov, cap_y=1640, flash=bright(t, t0 + d * .15, .8, 2.5), flash_col=FCOL, shake=.06 * max(0, 1 - (t - t0 - d * .15) * 2) if hole else 0)
def s_nan(t, d, G):
    sg = t / d; t0 = d * .45; on = t >= t0
    nx = lerp(-5.0, -1.2, ease(min(1, sg / .3)))
    items = kit(t, fridge_open=1.0 if on else 0.0) + character(M(T(nx, 0, 1.4), Ry(.45)), NAN0, P_(mouth='grin' if on else 'smile', eyes='wide' if on else 'open', brows='angry' if on else None, walk=1.0 if sg < .3 else 0,
                                                                                                 larm=(2.4, .5) if on else (.1, .05), rarm=(2.4, .5) if on else (.1, .05)), t)
    items += character(M(T(2.4, 0, 1.8), Ry(-.4)), ME, P_(mouth='shock' if on else 'flat', eyes='wide'), t)
    if on:
        k = ease(min(1, (t - t0) / .5))
        items += orb(M(T(nx, 6.8 + .6 * k, 1.6)), ORB_P, t, .8 + 1.4 * k, 10)
        for i, fn in enumerate((turkey, pudding, sprouts, cust)):
            a = t * 3 + i * 1.57
            items += fn(M(T(nx + 2.6 * math.cos(a), 7.0 + .5 * math.sin(a * 2), 1.6 + 1.2 * math.sin(a)), S(.4)))
    ov = [st('NAN', t, .02, size=130, y=300, bg=GOLD)] + ([st('ALL THE LEFTOVERS. AT ONCE.', t, t0, size=66, y=450, bg=PURP)] if on else [])
    cam = frame_cam([(-2.4, 0, 1.4), (3.0, 0, 1.8)], (0, .12, 1), fov=40, margin=1.25, height=10.5)
    return dict(items=items, cam=cam, env=kenv(T_PURP, 1.4) if on else kenv(), ov=ov, cap_y=1640, flash=bright(t, t0, 1.0, 1.6), flash_col=FCOL, shake=.1 * max(0, 1 - (t - t0) * .8) if on else 0)
def s_loop(t, d, G):
    sg = t / d; b = sg > .45
    items = kit(t, fridge_open=1.0) + character(M(T(-2.6, 0, 1.0), Ry(.5)), ME, P_(mouth='flat', eyes='tired' if not b else 'open', brows=None if not b else 'angry'), t)
    if b: items += character(M(T(2.0, 0, 1.6), Ry(-.4)), dict(MUM, sleeve=MUM['shirt']), P_(mouth='smile', eyes='happy', rarm=(1.5, -.1), larm=(1.5, -.1)), t) + turkey(M(T(1.3, 2.3, 2.6), S(.4)))
    ov = [tag('THE FRIDGE: EMPTY', 300, size=90)] + ([st('ANOTHER TURKEY', t, d * .45, size=100, y=450, bg=RED)] if b else []) + ([st('LEFTOVER TECHNIQUE', t, d * .82, size=90, y=600, bg=(30, 20, 40))] if sg > .82 else [])
    return dict(items=items, cam=frame_cam([(-6.5, 0, -5), (2.6, 0, 1.6)], (.15, .1, 1), fov=40, margin=1.15, height=7.0), env=kenv(T_RED, .5) if sg > .82 else kenv(), ov=ov, cap_y=1640)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[flat] Leftover technique. [drama] Turkey.", fn=s_red, music=1.0, pad=.08, sfx=P((.02, 'whoosh', .4), (.45, 'boom', .45))),
    dict(say="[flat] Reversal. [drama] Christmas pudding.", fn=s_blue, music=1.0, pad=.08, sfx=P((.02, 'whoosh', .4), (.3, 'boom', .45))),
    dict(say="[flat] Hollow technique. [drama] The Boxing Day sandwich.", fn=s_purple, music=1.15, pad=.15, sfx=P((.02, 'riser', .45), (.45, 'boom', .7), (.45, 'power_down', .2))),
    dict(say="[fast] Dad takes one bite. [flat] He's been floating since Tuesday.", fn=s_dad, music=1.0, pad=.08, sfx=P((.3, 'snap', .4), (.45, 'whoosh', .4))),
    dict(say="[fast] Next combo. [up] You choose.", fn=s_choice, music=.6, pad=.05, sfx=P((.05, 'riser', .5),)),
    dict(say="[fast] A, sprouts and custard. [fast] Or B, mince pie and gravy.", fn=s_choice2, music=.6, pad=.12, sfx=lambda d, v: [(d - 1.2 + i * .4, 'snap', .5) for i in range(3)]),
    dict(say="[fast] If A, it goes green. [flat] The dog won't look at me.", fn=s_A, music=1.0, pad=.06, sfx=P((.05, 'boom', .4), (.5, 'sad_trombone', .3))),
    dict(say="[fast] If B, it goes straight through the wall. [flat] Next door's got a skylight now.", fn=s_B, music=1.1, pad=.06, sfx=P((.3, 'whoosh', .5), (.45, 'boom', .6))),
    dict(say="[fast] Then Nan walks in. [drama] And does all the leftovers. At once.", fn=s_nan, music=1.15, pad=.1, sfx=P((.05, 'door', .4), (.45, 'riser', .3), (.6, 'boom', .7))),
    dict(say="[flat] Now the fridge is empty. [up] Good thing Mum's bought another turkey.", fn=s_loop, music=1.0, pad=.04, sfx=P((.45, 'ding', .35), (.82, 'whoosh', .35))),
]
