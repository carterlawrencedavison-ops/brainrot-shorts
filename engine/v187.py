"""Short 187 — 'In this town, every house has a dragon in the basement. It heats the water.' Dad's dragon only breathes fire if you say please (Dad hasn't had a hot bath since 2019); Nan's dragon knits (her radiators wear jumpers); the heating bill gets paid in biscuits. Isla (10): our dragon is tiny, he's called Sprout and he won't breathe fire at all (cold showers since August). But one day, on the 28th, the big freeze comes: every dragon in town catches a cold and sneezes ice, not fire. The pond freezes (the ducks are skating), the bus freezes to the road with everyone on it, Grandad freezes by the window halfway through a sentence, the New Year's bonfire won't light, and the mayor offers a reward: a lifetime of biscuits. Isla takes Sprout out of the basement, wraps him in Grandad's jumper and reads him a bedtime story by the window. He gets warmer, and warmer... and breathes the biggest fire the town has ever seen. He thaws the whole town (the pond, the bus, the bonfire) and Grandad finishes his sentence: '...cold out, isn't it?' 'Turns out he wasn't broken. He was just cold. What would your dragon be called?' ~85s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk
from v109 import MAYOR
from v132 import square, street as street132, nt, fz, flake
from v103 import bus
from v44 import pond
from v97 import fire as pfire
from v135 import radiator
from v15 import fireworks

OUTFILE = 'Short 187 - Every House Has A Dragon.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1870; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'twenty nineteen.': '2019.', 'twenty eighth,': '28th,'}
HIGHLIGHT = ['dragon', 'basement.', 'water.', 'please.', 'bath', '2019.', 'knits.', 'jumpers.', 'biscuits.', 'isla.', 'tiny.', 'sprout.', 'fire', 'cold', 'august.',
             'freeze', 'ice.', 'fire.', 'pond', 'skating.', 'bus', 'road.', 'grandad', 'sentence.', 'bonfire', 'reward.', 'lifetime', "grandad's", 'jumper.', 'story,',
             'warmer.', 'biggest', 'thaws', 'bonfire.', 'cold.', 'broken.', 'called?', 'isn\'t']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt'])
ISLA = dict(skin=SKIN, shirt=hexc('e8508a'), sleeve=hexc('e8508a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('c0602a'), 'long'), scale=.8, seed=1871)
GD = dict(GRANDAD); GDJ = dict(GRANDAD, shirt=hexc('2e7a3a'), sleeve=hexc('2e7a3a'), tie=None)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120); ORNG = (240, 120, 20); ICEB = (90, 170, 230)
ICE = (.72, .86, 1.0)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def fc(w, dz, sg, a=40, b=36, h=6, up=.08, m=1.3): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def ccam(x, z, h, fov=38, m=1.35, dx=0.0, up=.1, y=0.0): return frame_cam([(x, y, z)], (dx, up, 1), fov=fov, margin=m, height=h)

# ---------- the dragon ----------
GRN = hexc('4caf50'); PURPD = hexc('9b6ad0'); SPROUT = hexc('7ed957'); RUST = hexc('e0703a')
def puff(m, t, L=1.0, s=1.0, ice=False, seed=0):
    """fire (or ice) puff from local origin along +z; L = length factor (1 ~ 4 units at s=1)"""
    r = random.Random(seed); o = []; n = int(6 + 10 * L)
    cols = ((.85, .95, 1.0), (.6, .85, 1.0), (1, 1, 1)) if ice else ((1, .92, .3), (1, .6, .1), (1, .35, .08))
    for i in range(n):
        u = (i / n + t * 2.2 + r.random() * .2) % 1
        z = u * 4.2 * L; rr = s * (.25 + .9 * u * min(1, L)) * (1 + .15 * math.sin(t * 30 + i))
        x = r.uniform(-.35, .35) * u * 2 * L; y = r.uniform(-.25, .35) * u * 2 * L + .4 * u * u * L
        c = cols[0] if u < .3 else (cols[1] if u < .7 else cols[2])
        o.append(ball(M(m, T(x * s, y * s, z * s), S(rr * (1.0 - .4 * max(0, u - .8) / .2))), c, .95 if not ice else .5))
    return o
def dragon(m, t, col=GRN, s=1.0, eyes='open', mouth='smile', fire=0.0, ice=0.0, flap=0.3, jumper=None, sick=False, frost=0.0, glow=0.0, hpitch=0.0, belly=None):
    """cute round dragon, feet at local origin facing +z, ~4.6 tall at s=1"""
    m = M(m, S(s)); o = []
    if frost: col = lerpv(col, ICE, frost)
    bel = belly or lerpv(col, (1, .95, .75), .55)
    dk = tuple(c * .72 for c in col); e0 = .25 * glow
    bob = .06 * math.sin(t * 3)
    b = M(m, T(0, bob, 0))
    # legs
    for sx in (-1, 1):
        for sz in (-.7, .75):
            o.append(ball(M(b, T(sx * .85, .38, sz), S(.85, .8, .95)), dk, e0))
            o += [ball(M(b, T(sx * .85 + k * .22, .12, sz + .45), S(.16)), WHITE) for k in (-1, 0, 1)]
    # tail (curling chain)
    sw = .35 * math.sin(t * 2.5)
    for i in range(7):
        u = i / 6; a = sw * u
        o.append(ball(M(b, T(math.sin(a) * 1.6 * u, 1.0 + .9 * u * u, -1.3 - 2.2 * u), S(1.1 - .75 * u)), col, e0))
    tip = M(b, T(math.sin(sw) * 1.6, 1.9, -3.55), Rx(-.6))
    o.append(box(M(tip, Rz(.785), S(.55, .55, .14)), dk, e0, .05))
    # body + belly
    o.append(ball(M(b, T(0, 1.75, 0), S(2.7, 2.6, 3.0)), col, e0))
    o.append(ball(M(b, T(0, 1.7, .62), S(2.0, 2.1, 2.0)), bel, e0))
    for i in range(3): o.append(box(M(b, T(0, 1.15 + .45 * i, 1.58 - .06 * abs(i - 1)), S(1.0 - .1 * abs(i - 1), .06, .08)), tuple(c * .85 for c in bel), 0, 0))
    # back spikes
    for i in range(4):
        a = -.3 + .45 * i
        o.append(ball(M(b, T(0, 1.75 + 1.32 * math.cos(a), -1.5 * math.sin(a) + .1), Rx(-a), S(.32, .55, .32)), hexc('ffd23a'), e0))
    # wings
    fl = flap * math.sin(t * 7)
    for sx in (-1, 1):
        w = M(b, T(sx * .9, 2.6, -.5), Rz(sx * (.5 + fl)), Ry(sx * .3))
        o.append(box(M(w, T(sx * .9, .25, 0), S(1.8, .9, .12)), dk, e0, .08))
        o.append(box(M(w, T(sx * 1.6, .7, 0), Rz(sx * .5), S(.9, .8, .1)), dk, e0, .08))
        o.append(cyl(M(w, T(sx * .9, .7, 0), Rz(math.pi / 2), S(.12, 1.8, .12)), col, e0))
    # arms
    for sx in (-1, 1): o.append(ball(M(b, T(sx * .95, 2.0, 1.1), Rx(-.6), S(.5, .9, .55)), col, e0))
    # jumper (knitted, wraps body)
    if jumper:
        o.append(ball(M(b, T(0, 1.78, .02), S(2.86, 2.4, 3.1)), jumper, 0))
        o += [box(M(b, T(0, 1.5 + .5 * i, 1.38), S(1.8, .14, .5)), WHITE, 0, .04) for i in range(2)]
    # head
    h = M(b, T(0, 3.55, .95), Rx(hpitch))
    o.append(ball(M(h, S(2.1, 1.9, 1.9)), col, e0))
    o.append(ball(M(h, T(0, -.35, .85), S(1.4, .95, 1.15)), lerpv(col, bel, .5), e0))
    o += [ball(M(h, T(sx * .28, -.2, 1.4), S(.14, .1, .1)), (.15, .1, .08)) for sx in (-1, 1)]
    if sick: o.append(ball(M(h, T(0, -.12, 1.42), S(.38, .3, .26)), hexc('e04a4a'), .15))
    for sx in (-1, 1):
        o.append(ball(M(h, T(sx * .55, .78, -.25), Rx(-.5), Rz(-sx * .3), S(.3, .75, .3)), hexc('fff0c0')))      # horns
        o.append(ball(M(h, T(sx * .95, .35, -.1), Rz(-sx * .6), S(.25, .6, .45)), dk, e0))                     # ears
        o.append(ball(M(h, T(sx * .72, -.35, .62), S(.36, .2, .1)), hexc('ff8aa8'), .1))                       # cheeks
    # eyes
    for sx in (-1, 1):
        ep = M(h, T(sx * .46, .28, .7))
        if eyes == 'closed':
            o.append(box(M(ep, T(0, 0, .2), S(.55, .09, .1)), BLACK, 0, .02))
        else:
            k = .55 if eyes == 'tired' else (1.15 if eyes == 'wide' else 1.0)
            o.append(ball(M(ep, S(.74, .78 * k, .5)), WHITE, .05))
            o.append(ball(M(ep, T(0, -.04, .2), S(.42, .48 * k, .2)), BLACK))
            o.append(ball(M(ep, T(.1, .1, .3), S(.14, .14 * k, .06)), WHITE, .9))
            if eyes == 'tired': o.append(box(M(ep, T(0, .26, .18), S(.78, .26, .2)), col, e0, .05))
    # mouth
    mp = M(h, T(0, -.66, 1.18))
    if mouth == 'open' or fire > 0 or ice > 0:
        o.append(ball(M(mp, S(.6, .4, .2)), (.35, .05, .05)))
    elif mouth == 'sad':
        o.append(box(M(mp, T(0, -.02, 0), Rx(0), S(.5, .07, .06)), (.2, .05, .05), 0, .02))
    else:
        o += [box(M(mp, T(sx * .15, 0, 0), Rz(sx * -.35), S(.32, .07, .06)), (.2, .05, .05), 0, .02) for sx in (-1, 1)]
    if fire > 0: o += puff(M(h, T(0, -.6, 1.3)), t, fire, 1.0)
    if ice > 0: o += puff(M(h, T(0, -.4, 1.3)), t, ice, 1.0, ice=True, seed=3)
    return o
def smoke(m, t, n=4):
    return [ball(M(m, T(.2 * math.sin(t * 3 + i), ((t * .8 + i / n) % 1) * 1.6, 0), S(.25 + .3 * ((t * .8 + i / n) % 1))), (.75, .75, .78), .1) for i in range(n)]

# ---------- props / sets ----------
def biscuit(m): return [cyl(M(m, S(.7, .12, .7)), hexc('d9a050'), .05)] + [ball(M(m, T(.15 * math.cos(a), .07, .15 * math.sin(a)), S(.06)), hexc('a06a2a')) for a in (0, 2.1, 4.2)]
def tin(m): return [cyl(M(m, S(1.4, 1.0, 1.4)), hexc('2f5fa0'), .1), cyl(M(m, T(0, .55, 0), S(1.5, .15, 1.5)), hexc('d42a2a'), .1), box(M(m, T(0, 0, .71), S(.7, .5, .02)), hexc('ffd23a'), .2, 0)]
def tinh(h): return tin(M(h, T(0, -.4, .6)))
def bookh(h): return [box(M(h, T(.3, -.2, .6), Rx(-1.0), S(1.2, .9, .12)), hexc('d42a2a'), 0, .03), box(M(h, T(.3, -.17, .62), Rx(-1.0), S(1.1, .82, .14)), WHITE, 0, .02)]
def needles(m): return [cyl(M(m, T(q * .3, 0, 0), Rz(q * .5), S(.07, 1.5, .07)), hexc('c0c4cc'), .2) for q in (-1, 1)] + [box(M(m, T(0, -.6, .05), S(1.0, .9, .25)), hexc('e84a8a'), 0, .1)]
def boiler(x, z, hot=0.0):
    c = hexc('c07840')
    o = [cyl(M(T(x, 3.2, z), S(3.0, 5.6, 3.0)), c, .05 + .3 * hot), ball(M(T(x, 6.0, z), S(3.0, 1.0, 3.0)), c, .05),
         cyl(M(T(x, 8.0, z), S(.4, 3.6, .4)), hexc('a06030')), cyl(M(T(x - 2.4, 9.6, z), Rz(math.pi / 2), S(.4, 5, .4)), hexc('a06030')),
         box(M(T(x, 3.6, z + 1.5), S(1.0, 1.0, .1)), hexc('f0f0f0'), .2, .05), box(M(T(x, 3.6, z + 1.56), Rz(-.6 + 1.2 * hot), S(.06, .4, .02)), BLACK, 0, 0)]
    return o + [box(M(T(x, .3, z), S(3.4, .6, 3.4)), hexc('5a5a60'), 0, .05)]
def basement(t, hot=0.0, cold=0.0):
    o = room(floor=hexc('6e6e74'), wall=hexc('8c8478'), wall2=hexc('7c746a'), w=26, d=20, h=11)
    for r in range(9):
        o.append(box(M(T(0, .9 + r * 1.2, -9.72), S(26, .06, .05)), hexc('6c6458'), 0, 0))
    for i in range(6): o.append(box(M(T(-10.5 + i * .9, .5 + i * .9, -5 + i * .0), S(2.6, .3, 3.0)), hexc('6b4a33'), 0, .03))   # stairs
    o += [cyl(M(T(0, 10.0, 0), S(.06, 1.8, .06)), BLACK), ball(M(T(0, 9.0, 0), S(.6, .75, .6)), (1, .92, .6), 1.0)]
    o += [box(M(T(-9.0 + i * 1.4, 1.0, -9.0), S(1.1, 2.0, 1.1)), hexc('b08a5a'), 0, .06) for i in range(2)]
    if cold: o += [box(M(T(r * 3.3 - 10, 10.7, -9.5), S(.18, .8 + .5 * (r % 3), .18)), (.85, .95, 1), .4, .05) for r in range(8)]
    return o
def benv(hot=0.0, cold=0.0):
    L = [((0, 8.5, 2), (1.0, .8, .55), 18), ((0, 3, 4), (1.2 * hot, .55 * hot, .15 * hot), 12)] if hot else [((0, 8.5, 2), (1.0, .8, .55), 18)]
    e = env(INDOOR, sun_col=(.55, .5, .45), amb_sky=(.56, .52, .48), amb_gnd=(.3, .26, .22), lights=L, shadow_center=(0, 2, 0), shadow_size=18)
    if cold: e = env(e, sun_col=(.45, .55, .8), amb_sky=(.45, .55, .8), amb_gnd=(.25, .3, .45))
    return e
def bathroom(t, shower=False):
    o = room(floor=hexc('d8dce6'), wall=hexc('bfe0e8'), wall2=hexc('a8d0dc'), w=22, d=18, h=11)
    o += [box(M(T(-10 + i * 1.4, 5.5, -8.72), S(.05, 11, .05)), hexc('9ac0cc'), 0, 0) for i in range(15)] + [box(M(T(0, .6 + i * 1.4, -8.72), S(22, .05, .05)), hexc('9ac0cc'), 0, 0) for i in range(8)]
    if shower:
        o += [box(M(T(0, .15, -6.5), S(5, .3, 4)), WHITE, 0, .05), cyl(M(T(0, 5, -8.5), S(.18, 10, .18)), hexc('c0c4cc'), .2),
              cyl(M(T(0, 9.5, -7.5), Rx(math.pi / 2), S(.15, 2.0, .15)), hexc('c0c4cc'), .2), cyl(M(T(0, 9.3, -6.6), S(1.1, .25, 1.1)), hexc('c0c4cc'), .2)]
        r = random.Random(5)
        for i in range(16):
            k = (t * 1.6 + r.random()) % 1
            o.append(box(M(T(r.uniform(-.8, .8), 9.0 - 8.6 * k, -6.6 + r.uniform(-.8, .8)), S(.05, .4, .05)), (.6, .8, 1.0), .5, 0))
    else:
        o += [box(M(T(0, 1.0, -.6), S(6.5, 2.0, 4.0)), WHITE, .05, .3), box(M(T(0, 1.72, -.6), S(6.0, .1, 3.5)), (.55, .75, .95), .1, 0),
              cyl(M(T(2.6, 2.6, -2.4), S(.15, 1.4, .15)), hexc('c0c4cc'), .2), cyl(M(T(2.6, 3.2, -2.0), Rx(math.pi / 2), S(.12, .9, .12)), hexc('c0c4cc'), .2)]
        o += [box(M(T(-1.5 + 1.1 * i, 1.85, .2 - .3 * (i % 2)), Ry(i), S(.4)), (.92, .97, 1.0), .3, .08) for i in range(4)]
        o += [ball(M(T(-2.2, 2.0, .4), S(.5, .45, .55)), hexc('ffd23a')), ball(M(T(-2.2, 2.4, .6), S(.32)), hexc('ffd23a')), ball(M(T(-2.2, 2.35, .82), S(.15, .08, .15)), hexc('f08a1e'))]
    return o
def jumper_rad(x, z, col='d42a2a'):
    c = hexc(col)
    return radiator(x, z) + [box(M(T(x, 1.75, z + .2), S(2.7, 2.1, .5)), c, 0, .2), box(M(T(x, 1.5, z + .47), S(2.7, .22, .02)), WHITE, 0, 0), box(M(T(x, 2.1, z + .47), S(2.7, .22, .02)), WHITE, 0, 0)] + \
           [box(M(T(x + q * 1.65, 1.2, z + .2), Rz(q * .1), S(.6, 1.9, .45)), c, 0, .15) for q in (-1, 1)] + [box(M(T(x, 2.85, z + .2), S(1.0, .3, .45)), c, 0, .1)]
WINX = 3.5
def lroom(t, frost=0.0, glow=0.0, couch_=True):
    o = lounge(t, tree=True, fire=False)
    gl = lerpv(lerpv((.75, .85, 1.0), (.95, .97, 1.0), frost), (1.0, .6, .2), glow)
    fr = hexc('f4f0e8')
    o += [box(M(T(WINX, 6.0, -10.7), S(6, 5, .1)), gl, .7 + .3 * glow, 0)] + [box(M(T(WINX, 6.0 + q * 2.6, -10.6), S(6.6, .4, .3)), fr) for q in (-1, 1)] + \
         [box(M(T(WINX + q * 3.1, 6.0, -10.6), S(.4, 5.6, .3)), fr) for q in (-1, 0, 1)] + [box(M(T(WINX, 6.0, -10.6), S(6.4, .25, .25)), fr)]
    o += [box(M(T(WINX, 3.35, -10.2), S(7, .3, 1.2)), fr)]
    if couch_: o += couch(-2.6, -3.4, hexc('5a6b8c'))
    return o
def lenv(warm=0.0, cold=0.0):
    L = [((-6, 6, 4), (1.0, .8, .55), 16), ((6, 6, 6), (.9, .8, .7), 16)]
    if warm: L.append(((0, 3, 0), (1.3 * warm, .6 * warm, .2 * warm), 14))
    e = env(INDOOR, sun_col=(.66, .6, .54), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=L, shadow_center=(0, 2, 0), shadow_size=18)
    if cold: e = env(e, sun_col=lerpv((.66, .6, .54), (.5, .6, .85), cold), amb_sky=lerpv((.62, .56, .5), (.5, .6, .85), cold))
    return e
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=32)
def icy(): return env(WINTER_DAY, sky_top=(.55, .68, .85), sky_bot=(.86, .92, 1.0), sun_col=(.65, .75, 1.0), amb_sky=(.6, .7, .95), amb_gnd=(.4, .48, .6), shadow_center=(0, 2, 0), shadow_size=32)
def icicles(x, z, w, y, n=12): return [box(M(T(x - w / 2 + w * i / (n - 1), y - .35 - .25 * (i % 3), z), S(.16, .7 + .5 * (i % 3), .16)), (.85, .95, 1.0), .4, .05) for i in range(n)]
def logs(x, z):
    o = []
    for i in range(7):
        a = i * math.pi * 2 / 7
        o.append(cyl(M(T(x + math.cos(a) * .9, 1.6, z + math.sin(a) * .9), Ry(-a), Rz(.45), S(.45, 3.8, .45)), hexc('6b4430')))
    return o + [cyl(M(T(x, .25, z), S(3.6, .5, 3.6)), hexc('4a3a2a'))]
def bonfire(x, z, t, lit=False, frost=False):
    o = logs(x, z)
    if lit: o += pfire(x, 1.6, z + .3, t, 2.2, 26)
    if frost: o += [box(M(T(x, 3.4, z), S(1.6, .3, 1.6)), (.9, .97, 1), .3, .1)]
    return o
def sq(t, lit=False): return square(t, lit, stage=False)
def bus_faces(x, z, frozen=True):
    return [ball(M(T(x - 7 + i * 2.35, 5.2, z + 2.18), S(.9)), lerpv(SKIN if i % 2 else SKIN2, ICE, .6 if frozen else 0)) for i in range(6)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = basement(t, hot=1 if b else 0) + boiler(4.6, -4.0, 1 if b else 0) + dragon(M(T(-1.0, 0, -2.0), Ry(.9 if b else .3)), t, GRN, 1.1, eyes='open', mouth='smile', fire=.75 if b else 0, flap=.2)
    ov = [tag('IN THIS TOWN', 300, size=80), st('A DRAGON IN EVERY BASEMENT', t, .1, size=70, y=450, bg=GREEN)] if not b else [tag('IN THIS TOWN', 300, size=80), st('IT HEATS THE WATER', t, d * .5, size=86, y=450, bg=ORNG)]
    c = frame_cam([(-3.4, 0, -2.0), (4.6, 0, -4.0)], (0, .12, 1), fov=lerp(42, 38, ease(sg)), margin=1.15, height=7.5)
    return dict(items=items, cam=c, env=benv(1 if b else 0), ov=ov, cap_y=1620, flash=.5 if sg < .05 else 0, shake=.03 if b else 0)
def s_dad(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = basement(t) + boiler(5.0, -5.0) + dragon(M(T(-1.6, 0, -1.4), Ry(.4)), t, GRN, 1.15, eyes='tired', mouth='flat') + character(M(T(2.4, 0, -.2), Ry(-.6)), DAD0, P_(mouth='open', talk=1, eyes='open', larm=(1.2, -.6), rarm=(1.2, -.6)), t)
        return dict(items=items, cam=frame_cam([(-3.4, 0, -1.4), (3.2, 0, -.2)], (0, .12, 1), fov=lerp(40, 38, sg), margin=1.15, height=6.2), env=benv(), ov=[tag("DAD'S DRAGON", 300, size=86), st('SAY PLEASE', t, .15, size=96, y=450, bg=PURP)], cap_y=1620)
    items = bathroom(t) + character(M(T(.1 * math.sin(t * 40), .2, -.9)), fz(DAD0, .35), P_(**SIT, mouth='shock', eyes='wide', larm=(.4, .5), rarm=(.4, .5)), t)
    return dict(items=items, cam=ccam(0, -.6, 4.6, fov=lerp(38, 35, sg), m=1.6, up=.18, y=1.0), env=lenv(cold=.6), ov=[tag('LAST HOT BATH', 300, size=86), st('2019', t, d * .5, size=140, y=460, bg=ICEB)], cap_y=1620)
def s_nan(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        dm = M(T(1.4, 0, -1.4), Ry(-.35))
        items = basement(t) + boiler(5.6, -6.0, .5) + dragon(dm, t, PURPD, 1.0, eyes='happy' if False else 'open', mouth='smile', flap=.1) + needles(M(dm, T(0, 2.3, 1.9), Rz(.2 * math.sin(t * 8))))
        items += character(M(T(-2.4, 0, .2), Ry(.5)), NAN0, P_(mouth='smile', eyes='happy'), t)
        return dict(items=items, cam=frame_cam([(-3.4, 0, .2), (3.2, 0, -1.4)], (0, .12, 1), fov=lerp(40, 38, sg), margin=1.15, height=5.6), env=benv(.5), ov=[tag("NAN'S DRAGON", 300, size=86), st('KNITS', t, .15, size=120, y=450, bg=PURP)], cap_y=1620)
    items = lroom(t, couch_=False) + jumper_rad(-1.8, -6.0, 'd42a2a') + jumper_rad(2.2, -6.0, '2f7fd0') + character(M(T(.2, 0, -3.2)), NAN0, P_(mouth='smile', eyes='happy', larm=(.8, .9), rarm=(.8, .9)), t)
    return dict(items=items, cam=fc(3.4, -4.4, sg, 38, 35, 5.2, .1, 1.15), env=lenv(), ov=[st('RADIATORS IN JUMPERS', t, d * .5, size=76, y=300, bg=RED)], cap_y=1620)
def s_bill(t, d, G):
    sg = t / d; b = sg > .45
    dm = M(T(2.4, 0, -1.8), Ry(-.6))
    items = basement(t) + boiler(5.8, -6.5, .5) + dragon(dm, t, RUST, 1.0, eyes='closed' if b else 'open', mouth='open' if b and (int(t * 6) % 2) else 'smile', flap=.4 if b else .1)
    items += character(M(T(-2.6, 0, .4), Ry(.5)), MUM0, P_(mouth='smile', eyes='open', rarm=(.5, .1), rprop=tinh, larm=(1.3, .1)), t)
    if not b: items += biscuit(M(T(-.4, 3.0, .0), Rx(1.2)))
    ov = [tag('THE HEATING BILL', 300, size=86)] + ([st('40 BISCUITS', t, d * .45, size=110, y=450, bg=GOLD)] if b else [])
    return dict(items=items, cam=frame_cam([(-3.6, 0, .4), (3.8, 0, -1.8)], (0, .12, 1), fov=lerp(40, 37, sg), margin=1.15, height=5.6), env=benv(.5), ov=ov, cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = basement(t) + boiler(5.6, -6.0) + character(M(T(-1.0, 0, .6), Ry(.25)), ISLA, P_(mouth='smile' if not b else 'flat', eyes='open'), t) + dragon(M(T(1.2, 0, 1.0), Ry(-.3)), t, SPROUT, .32, eyes='open', mouth='smile')
    c = frame_cam([(-1.6, 0, .6), (1.8, 0, 1.0)], (0, .1, 1), fov=lerp(38, 34, sg), margin=1.35, height=4.2)
    ov = [tag('ISLA, 10', 300, size=100)] + ([st('TINY', t, d * .55, size=130, y=450, bg=GREEN)] if b else [])
    return dict(items=items, cam=c, env=benv(), ov=ov, cap_y=1620)
def s_sprout(t, d, G):
    sg = t / d; ph = 0 if sg < .55 else 1
    if ph == 0:
        items = basement(t) + boiler(5.6, -6.0) + dragon(M(T(0, 0, 1.0)), t, SPROUT, .32, eyes='open', mouth='flat' if sg < .3 else 'open', hpitch=-.1) + smoke(M(T(0, 1.2, 1.6)), t)
        ov = [st('SPROUT', t, .1, size=120, y=300, bg=GREEN)] + ([tag('NO FIRE. AT ALL.', 450, size=80)] if sg > .3 else [])
        return dict(items=items, cam=ccam(0, 1.0, 1.6, fov=36, m=1.55, up=.15), env=benv(), ov=ov, cap_y=1620)
    items = bathroom(t, shower=True) + character(M(T(.06 * math.sin(t * 40), .3, -6.4)), fz(ISLA, .35), P_(mouth='shock', eyes='wide', larm=(.6, -.9), rarm=(.6, -.9)), t)
    return dict(items=items, cam=ccam(0, -6.4, 6.2, fov=36, m=1.5, up=.1), env=lenv(cold=.7), ov=[tag('COLD SHOWERS', 300, size=90), st('SINCE AUGUST', t, d * .55, size=100, y=450, bg=ICEB)], cap_y=1620)
def s_please(t, d, G):
    sg = t / d; ph = 0 if sg < .38 else (1 if sg < .7 else 2)
    items = basement(t) + boiler(5.6, -6.5) + dragon(M(T(0, 0, 1.6)), t, SPROUT, .32, eyes='closed' if ph == 2 else 'open', mouth='open' if ph == 2 else 'flat')
    items += character(M(T(-2.4, 0, .4), Ry(.6)), DAD0, P_(mouth='open' if ph == 0 else 'flat', talk=1 if ph == 0 else 0, eyes='open', lean=.25, hpitch=.25, larm=(1.0, .2), rarm=(1.0, .2)), t)
    items += character(M(T(2.4, 0, .4), Ry(-.6)), MUM0, P_(mouth='open' if ph == 1 else 'flat', talk=1 if ph == 1 else 0, eyes='open', lean=.25, hpitch=.25, larm=(1.0, .2), rarm=(1.0, .2)), t)
    if ph == 2: items += smoke(M(T(0, 1.3, 2.1)), t, 5)
    lbl = (('PLEASE', PURP), ('PRETTY PLEASE', PURP), ('BURP', GREY))[ph]
    return dict(items=items, cam=frame_cam([(-3.4, 0, .4), (3.4, 0, .4), (0, 0, 1.6)], (0, .14, 1), fov=38, margin=1.15, height=5.0), env=benv(),
                ov=[st(lbl[0], t, (0, .38, .7)[ph] * d + .02, size=110, y=300, bg=lbl[1])], cap_y=1620)
def s_freeze(t, d, G):
    sg = t / d
    items = street132(t, False, n=90) + character(M(T(0, 0, 2.6)), fz(ISLA, .2), P_(mouth='shock', eyes='wide', larm=(.5, -.8), rarm=(.5, -.8)), t)
    ov = [(ui.stamp('28 DECEMBER', bg=ICEB, size=100, rot=-4), 540, 300, 1.0, pop(t, .05))] + ([st('THE BIG FREEZE', t, d * .45, size=100, y=460, bg=BLUE)] if sg > .45 else [])
    return dict(items=items, cam=fc(1.8, 2.6, sg, 42, 36, 5.2, .1), env=icy(), ov=ov, cap_y=1620, vig=.25)
def s_sneeze(t, d, G):
    sg = t / d; b = sg > .45; k = ease((sg - .5) / .35) if sg > .5 else 0
    items = basement(t, cold=1) + boiler(5.6, -6.0) + dragon(M(T(-1.4, 0, -1.2), Ry(.85)), t, GRN, 1.1, eyes='tired' if not b else 'closed', mouth='sad', sick=True, ice=.9 if b else 0, frost=.2)
    items += character(M(T(3.0, 0, .2), Ry(-.7)), fz(DAD0, .7 * k), P_(mouth='shock', eyes='wide', larm=(1.6, .6), rarm=(1.6, .6)) if b else P_(mouth='flat', eyes='open'), t)
    ov = [st('A COLD', t, .1, size=110, y=300, bg=GREY)] + ([st('ICE. NOT FIRE.', t, d * .45, size=100, y=450, bg=ICEB)] if b else [])
    return dict(items=items, cam=frame_cam([(-3.4, 0, -1.2), (3.8, 0, .2)], (0, .12, 1), fov=40, margin=1.12, height=6.2), env=benv(cold=1), ov=ov, cap_y=1620, shake=.05 if .45 < sg < .55 else 0, flash=.3 if .45 < sg < .5 else 0, flash_col=(200, 230, 255))
def s_pond(t, d, G):
    sg = t / d
    items = street132(t, False, n=30) + pond(0, 2, 12, 7)
    items += [box(M(T(-3 + 2.5 * math.sin(t * 1.5 + i), .45, 2 + 1.5 * math.cos(t * 1.5 + i * 2)), Ry(t * 2 + i), Rz(.2 * math.sin(t * 6 + i)), S(1.4, 1.0, 2.0)), hexc('f5cd30')) for i in range(2)] + [box(M(T(-3 + 2.5 * math.sin(t * 1.5 + i), 1.3, 2 + 1.5 * math.cos(t * 1.5 + i * 2)), Ry(t * 2 + i), T(0, 0, .8), S(.8)), hexc('f5cd30')) for i in range(2)]
    return dict(items=items, cam=frame_cam([(-4.5, 0, 2), (4.5, 0, 2)], (0, .3, 1), fov=lerp(40, 36, sg), margin=1.05, height=3.0), env=icy(), ov=[tag('THE POND', 300, size=96)] + ([st('THE DUCKS SKATE', t, d * .45, size=90, y=450, bg=ICEB)] if sg > .45 else []), cap_y=1620)
def s_bus(t, d, G):
    sg = t / d
    items = street132(t, False, n=30) + bus(0, -3.0, t, door=False) + bus_faces(0, -3.0) + icicles(0, -.75, 16, 2.0, 22) + [box(M(T(0, 7.9, -3.0), S(17, .5, 4.6)), WHITE, .2, .2)]
    return dict(items=items, cam=frame_cam([(-9, 0, -1), (9, 0, -1)], (.1, .1, 1), fov=lerp(42, 38, sg), margin=1.05, height=8.5), env=icy(), ov=[tag('THE BUS', 300, size=96)] + ([st('EVERYONE STILL ON IT', t, d * .5, size=76, y=450, bg=ICEB)] if sg > .5 else []), cap_y=1620)
def s_gd(t, d, G):
    sg = t / d
    items = lroom(t, frost=1) + character(M(T(WINX, 0, -7.6), Ry(.15)), fz(GD, .65), P_(mouth='open', eyes='open', larm=(.1, .05), rarm=(1.4, .5)), t)
    ov = [tag('GRANDAD', 300, size=100)] + ([st('MID-SENTENCE', t, d * .45, size=100, y=450, bg=ICEB)] if sg > .45 else [])
    return dict(items=items, cam=ccam(WINX, -7.6, 6.0, fov=lerp(38, 35, sg), m=1.35, up=.1), env=lenv(cold=1), ov=ov, cap_y=1620, vig=.2)
def s_bonfire(t, d, G):
    sg = t / d; b = sg > .45
    items = sq(t) + bonfire(0, -1.0, t, frost=True) + character(M(T(-4.2, 0, 1.2), Ry(.5)), MAYOR, P_(mouth='sad' if not b else 'open', talk=1 if b else 0, eyes='open', rarm=(2.2, .6) if b else (.1, .05)), t)
    if not b: items += smoke(M(T(0, 3.4, -.6)), t)
    ov = [tag("NEW YEAR'S BONFIRE", 300, size=78)] + ([st('WON\'T LIGHT', t, .2, size=96, y=450, bg=GREY)] if not b else [st('REWARD!', t, d * .45, size=130, y=450, bg=GOLD)])
    return dict(items=items, cam=frame_cam([(-5.2, 0, 1.2), (2.4, 0, -1.0)], (0, .12, 1), fov=40, margin=1.15, height=6.0), env=nt(), ov=ov, cap_y=1620)
def s_reward(t, d, G):
    sg = t / d
    items = sq(t) + bonfire(3.5, -2.0, t, frost=True) + character(M(T(0, 0, 1.0)), MAYOR, P_(mouth='grin', eyes='happy', larm=(2.4, .4), rarm=(1.6, .2), rprop=tinh), t)
    items += [i for k in range(6) for i in biscuit(M(T(-1.8 + .7 * k, 8.0 - ((t * 1.5 + k * .37) % 1) * 7, 2.2 + .3 * (k % 2)), Rx(t * 3 + k), Rz(k)))]
    return dict(items=items, cam=ccam(0, 1.0, 6.6, fov=lerp(38, 35, sg), m=1.45, up=.1), env=nt(), ov=[st('A LIFETIME OF BISCUITS', t, .1, size=76, y=300, bg=GOLD)], cap_y=1620)
def carry_sprout(x, z, t, jumper=None, yaw=0.0, eyes='closed'):
    return dragon(M(T(x, 2.15, z + .95), Ry(yaw)), t, SPROUT, .26, eyes=eyes, mouth='sad', sick=True, jumper=jumper, frost=.35 if not jumper else .1, flap=0)
def s_take(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = basement(t, cold=1) + boiler(5.6, -6.0) + character(M(T(-1.0 + 1.6 * sg, 0, .4), Ry(.5)), ISLA, P_(mouth='flat', eyes='open', larm=(1.25, -.3), rarm=(1.25, -.3), walk=.5), t)
        m0 = M(T(-1.0 + 1.6 * sg, 0, .4), Ry(.5), S(.8), T(0, 0, 0))
        items += dragon(M(m0, T(0, 2.7, 1.15)), t, SPROUT, .32, eyes='tired', mouth='sad', sick=True, frost=.35, flap=0)
        return dict(items=items, cam=ccam(-.2, .8, 4.4, fov=36, m=1.5, up=.1), env=benv(cold=1), ov=[st('OUT OF THE BASEMENT', t, .1, size=78, y=300, bg=GREEN)], cap_y=1620)
    items = lroom(t, frost=1) + character(M(T(WINX, 0, -7.6), Ry(.15)), fz(dict(GD, shirt=hexc('e8e0d0'), sleeve=hexc('e8e0d0')), .65), P_(mouth='open', eyes='open', rarm=(1.4, .5)), t)
    items += character(M(T(.4, 0, -3.0), Ry(.3)), ISLA, P_(mouth='smile', eyes='open', larm=(1.25, -.3), rarm=(1.25, -.3)), t)
    m0 = M(T(.4, 0, -3.0), Ry(.3), S(.8))
    items += dragon(M(m0, T(0, 2.7, 1.15)), t, SPROUT, .32, eyes='tired', mouth='smile', sick=True, jumper=hexc('2e7a3a'), frost=.2, flap=0)
    return dict(items=items, cam=frame_cam([(-.4, 0, -3.0), (4.6, 0, -7.6)], (-.1, .12, 1), fov=38, margin=1.2, height=6.0), env=lenv(cold=.8), ov=[st("GRANDAD'S JUMPER", t, d * .5, size=86, y=300, bg=GREEN)], cap_y=1620)
def s_story(t, d, G):
    sg = t / d
    items = lroom(t, frost=1) + character(M(T(WINX, 0, -7.6), Ry(.15)), fz(dict(GD, shirt=hexc('e8e0d0'), sleeve=hexc('e8e0d0')), .65), P_(mouth='open', eyes='open', rarm=(1.4, .5)), t)
    items += character(M(T(-3.6, .95, -3.0), Ry(.15)), ISLA, P_(**SIT, mouth='open', talk=.5, eyes='open', larm=(1.1, .4), rarm=(1.1, -.2), rprop=bookh), t)
    items += dragon(M(T(-1.3, 1.6, -3.0), Ry(-.4)), t, SPROUT, .3, eyes='tired', mouth='smile', jumper=hexc('2e7a3a'), frost=.1, flap=0)
    return dict(items=items, cam=frame_cam([(-4.6, 0, -3.0), (4.2, 0, -7.6)], (-.15, .14, 1), fov=lerp(38, 35, sg), margin=1.15, height=5.6), env=lenv(cold=.5), ov=[tag('A BEDTIME STORY', 300, size=90)], cap_y=1620, vig=.3)
def s_warm(t, d, G):
    sg = t / d; k = ease(sg)
    items = lroom(t, frost=1 - k, glow=.3 * k) + character(M(T(-3.6, .95, -3.0), Ry(.15)), ISLA, P_(**SIT, mouth='shock' if sg > .5 else 'flat', eyes='wide' if sg > .5 else 'open', larm=(1.1, .4), rarm=(1.1, -.2), rprop=bookh), t)
    items += dragon(M(T(-1.3, 1.6, -3.0), Ry(-.4)), t, SPROUT, .3, eyes='open' if sg > .3 else 'tired', mouth='smile', jumper=hexc('2e7a3a'), glow=k, flap=.2 * k) + (smoke(M(T(-1.0, 2.8, -2.4)), t) if sg > .4 else [])
    ov = [st('WARMER', t, .1, size=110, y=300, bg=ORNG)] + ([st('AND WARMER', t, d * .5, size=100, y=450, bg=RED)] if sg > .5 else [])
    return dict(items=items, cam=frame_cam([(-4.4, 0, -3.0), (-.8, 0, -3.0)], (.1, .12, 1), fov=lerp(36, 32, sg), margin=1.3, height=3.6), env=lenv(warm=k), ov=ov, cap_y=1620, shake=.02 * k)
def s_fire(t, d, G):
    sg = t / d; b = sg > .3; k = ease((sg - .3) / .25) if b else 0
    items = lroom(t, frost=0, glow=k) + character(M(T(-2.6, 0, 0), Ry(.6)), ISLA, P_(mouth='shock', eyes='wide', larm=(2.4, .6), rarm=(2.4, .6), lean=-.2), t)
    items += dragon(M(T(-.6, 0, .4), Ry(math.pi / 2 - .45)), t, SPROUT, .45 if b else .32, eyes='closed' if b else 'open', mouth='open', jumper=hexc('2e7a3a'), glow=.6, fire=2.6 * k if b else 0, flap=.6)
    if b: items += puff(M(T(.3, 1.5, .85), Ry(1.12)), t, 1.6 * k, 1.6 * k + .2, seed=7)
    c = frame_cam([(-3.2, 0, 0), (lerp(4.5, 9.0, k), 0, lerp(2.0, 4.5, k))], (0, .12, 1), fov=lerp(40, 44, k), margin=1.12, height=lerp(4.6, 6.5, k))
    return dict(items=items, cam=c, env=lenv(warm=1.5 * k + .3), ov=[st('THE BIGGEST FIRE', t, d * .3, size=100, y=300, bg=RED), tag('THIS TOWN HAS EVER SEEN', 450, size=66)] if b else [], cap_y=1620,
                flash=.6 if .3 < sg < .36 else 0, flash_col=(255, 170, 60), shake=.08 * k)
def s_thaw(t, d, G):
    sg = t / d; ph = min(2, int(sg * 3)); k = (sg * 3) % 1
    if ph == 0:
        items = street132(t, False, n=0) + pond(0, 2, 12, 7) + [box(M(T(0, .13, 2), S(11.6, .06, 6.6)), (.3, .55, .85), .1, 0)]
        items += [box(M(T(-3 + 2.5 * i, .45, 2 + .4 * math.sin(t * 2 + i)), Ry(.3 * i), S(.8, .6, 1.2)), hexc('f5cd30')) for i in range(3)]
        cm = frame_cam([(-6, 0, 2), (6, 0, 2)], (0, .35, 1), fov=38, margin=1.05, height=3.0); lbl = ('THE POND', BLUE); e = denv()
    elif ph == 1:
        x = 12 * k * k
        items = street132(t, False, n=0) + bus(x, -3.0, t, door=False) + [ball(M(T(x - 7 + i * 2.35, 5.2, -.82), S(.9)), SKIN if i % 2 else SKIN2) for i in range(6)]
        cm = frame_cam([(-9, 0, -1), (9, 0, -1)], (.1, .1, 1), fov=42, margin=1.05, height=8.5); lbl = ('THE BUS', RED); e = denv()
    else:
        items = sq(t, True) + bonfire(0, -1.0, t, lit=True) + character(M(T(-3.6, 0, 1.6), Ry(.5)), MAYOR, P_(mouth='grin', eyes='happy', larm=(2.4, .4), rarm=(2.4, .4)), t)
        cm = frame_cam([(-4.6, 0, 1.6), (2.4, 0, -1.0)], (0, .12, 1), fov=40, margin=1.15, height=6.4); lbl = ('THE BONFIRE', ORNG)
        e = nt(); e = env(e, lights=list(e.get('lights', [])) + [((0, 3, 1), (1.4, .7, .25), 14)])
    return dict(items=items, cam=cm, env=e, ov=[tag('HE THAWS THE TOWN', 300, size=80), st(lbl[0], t, ph * d / 3 + .02, size=100, y=450, bg=lbl[1])], cap_y=1620, flash=.3 if ph == 2 and k < .1 else 0, flash_col=(255, 180, 80))
def s_gd2(t, d, G):
    sg = t / d; b = sg > .45
    items = lroom(t, glow=.25) + character(M(T(WINX, 0, -7.6), Ry(.15)), GD, P_(mouth='open' if b else 'flat', talk=1 if b else 0, eyes='open', rarm=(1.4, .5)), t)
    ov = [tag('GRANDAD FINISHES', 300, size=86)] + ([st("...COLD OUT, ISN'T IT?", t, d * .45, size=74, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=ccam(WINX, -7.6, 6.0, fov=lerp(38, 35, sg), m=1.35, up=.1), env=lenv(warm=.3), ov=ov, cap_y=1620)
def s_moral(t, d, G):
    sg = t / d; fw, L = fireworks(t, 5, 3, (0, 30, -40))
    items = sq(t, True) + fw + bonfire(0, -4.5, t, lit=True) + character(M(T(-1.2, 0, 1.2), Ry(.2)), ISLA, P_(mouth='smile', eyes='happy', larm=(1.25, -.3), rarm=(1.25, -.3)), t)
    m0 = M(T(-1.2, 0, 1.2), Ry(.2), S(.8))
    items += dragon(M(m0, T(0, 2.7, 1.15)), t, SPROUT, .32, eyes='happy' if False else 'open', mouth='smile', jumper=hexc('2e7a3a'), flap=.3)
    items += character(M(T(2.0, 0, .4), Ry(-.3)), GD, P_(mouth='smile', eyes='happy'), t)
    e = nt(); e = env(e, lights=list(e.get('lights', [])) + L[:2] + [((0, 3, -2), (1.3, .65, .25), 14)])
    ov = [st("HE WASN'T BROKEN", t, .1, size=90, y=300, bg=GREEN)] + ([tag('JUST COLD', 450, size=90)] if sg > .45 else [])
    return dict(items=items, cam=frame_cam([(-2.2, 0, 1.2), (3.0, 0, .4)], (0, .1, 1), fov=lerp(40, 36, ease(sg)), margin=1.25, height=5.0), env=e, ov=ov, cap_y=1620)
def s_end(t, d, G):
    sg = t / d
    items = basement(t, hot=1) + boiler(5.8, -6.5, 1) + dragon(M(T(-3.4, 0, -2.6), Ry(.5)), t, GRN, 1.0, mouth='smile') + dragon(M(T(3.2, 0, -2.8), Ry(-.5)), t, PURPD, .95, mouth='smile')
    items += character(M(T(-.6, 0, 1.4)), ISLA, P_(mouth='smile', eyes='open'), t) + dragon(M(T(1.0, 0, 1.8), Ry(-.2)), t, SPROUT, .32, mouth='smile', jumper=hexc('2e7a3a'), fire=.5 * (math.sin(t * 2) > .3))
    return dict(items=items, cam=frame_cam([(-4.6, 0, -2.6), (4.4, 0, -2.8), (0, 0, 1.6)], (0, .12, 1), fov=lerp(40, 37, ease(sg)), margin=1.12, height=5.4), env=benv(.8),
                ov=[st('WHAT WOULD YOUR', t, .05, size=80, y=300, bg=PURP), st('DRAGON BE CALLED?', t, .3, size=80, y=450, bg=GREEN)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every house has a dragon in the basement. [flat] It heats the water.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'boom', .45), (.5, 'whoosh', .4))),
    dict(say="[n] Dad's dragon only breathes fire if you say please. [flat] Dad hasn't had a hot bath since twenty nineteen.", fn=s_dad, music=1.0, pad=.1, sfx=P((.15, 'pop', .4), (.5, 'buzz', .3))),
    dict(say="[n] Nan's dragon knits. [flat] Her radiators wear jumpers.", fn=s_nan, music=1.0, pad=.1, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] And the heating bill? [flat] We pay it in biscuits.", fn=s_bill, music=1.0, pad=.1, sfx=P((.45, 'cash', .4),)),
    dict(say="[n] Me? I'm Isla. I'm ten. [flat] Our dragon is tiny.", fn=s_me, music=.7, pad=.15, sfx=P((.55, 'pop', .4),)),
    dict(say="[n] He's called Sprout. [flat] He won't breathe fire at all. [sad] We've had cold showers since August.", fn=s_sprout, music=.6, pad=.15, sfx=P((.3, 'huss', .3), (.55, 'whoosh', .3))),
    dict(say="[n] Dad says please. Mum says pretty please. [flat] Sprout just burps.", fn=s_please, music=.8, pad=.15, sfx=P((.72, 'pop', .45),)),
    dict(say="[n] But one day, on the twenty eighth, [drama] the big freeze comes.", fn=s_freeze, music=.8, pad=.15, sfx=P((.05, 'boom', .35), (.45, 'whoosh', .4))),
    dict(say="[n] Every dragon in town catches a cold. [drama] And they sneeze ice. Not fire.", fn=s_sneeze, music=1.0, pad=.1, sfx=P((.45, 'snap', .5), (.5, 'whoosh', .4))),
    dict(say="[n] The pond freezes. [flat] The ducks start skating.", fn=s_pond, music=1.0, pad=.1, sfx=P((.45, 'pop', .4),)),
    dict(say="[n] The bus freezes to the road. [flat] With everyone still on it.", fn=s_bus, music=1.0, pad=.1, sfx=P((.5, 'thud', .4),)),
    dict(say="[n] Grandad freezes by the window. [flat] Halfway through a sentence.", fn=s_gd, music=.8, pad=.15, sfx=P((.45, 'snap', .4),)),
    dict(say="[n] The New Year's bonfire won't light. [drama] So the mayor offers a reward.", fn=s_bonfire, music=1.0, pad=.1, sfx=P((.2, 'power_down', .3), (.45, 'ding', .45))),
    dict(say="[up] A lifetime of biscuits.", fn=s_reward, music=1.05, pad=.15, sfx=P((.05, 'cash', .45), (.3, 'cheer', .3))),
    dict(say="[n] So I take Sprout out of the basement. [n] And I wrap him in Grandad's jumper.", fn=s_take, music=.8, pad=.1, sfx=P((.5, 'whoosh', .3),)),
    dict(say="[whisper] And I read him a bedtime story, by the window.", fn=s_story, music=.4, pad=.2, sfx=P()),
    dict(say="[n] He gets warmer. [up] And warmer.", fn=s_warm, music=.6, pad=.1, sfx=P((.05, 'riser', .35),)),
    dict(say="[drama] And he breathes the biggest fire this town has ever seen.", fn=s_fire, music=1.2, pad=.2, sfx=P((.3, 'boom', .55), (.32, 'whoosh', .5))),
    dict(say="[up] He thaws the whole town. [n] The pond. The bus. [up] The bonfire.", fn=s_thaw, music=1.15, pad=.1, sfx=P((.02, 'whoosh', .35), (.35, 'whoosh', .4), (.68, 'boom', .45), (.7, 'cheer', .35))),
    dict(say="[n] And Grandad finishes his sentence. [flat] Cold out, isn't it?", fn=s_gd2, music=.9, pad=.2, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Turns out, he wasn't broken. [sad] He was just cold.", fn=s_moral, music=.9, pad=.25, sfx=P((.05, 'boom', .3),)),
    dict(say="[q] What would your dragon be called?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
