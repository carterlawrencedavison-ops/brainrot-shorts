"""Short 184 — 'In this town, the louder you are, the bigger you get.' Dad watches the football so loudly he has to watch it from the garden, looking in through the window (he's taller than the house); Nan phones her sister every day, so she rides on the roof of the bus; the library is so quiet you need a magnifying glass to find the librarian. Pip (10) is the quietest kid in town: he's the size of a mouse. He sleeps in a shoebox and goes to school on the dog. But one day the mayor, the loudest man in town (the size of a church), drops the key to the New Year's fireworks down a drain. Everyone shouts down the drain and they all get bigger; the fire engine puts its siren on and now the fire engine's bigger too. The fireworks are at midnight, and only one person is small enough. Pip climbs down the drain: it's dark, there's a rat, the rat is bigger than him. But he finds the key. He climbs back up, and the whole town goes quiet to hear what he found... and because they're quiet, they all shrink. So for the first time ever, Pip shouts: I FOUND IT. For the first time ever, he's the biggest one there. At midnight the fireworks go off and nobody shouts, everyone just watches. 'Sometimes you have to be quiet, to hear the little ones. How big would you be?' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, bedroom
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk
from v109 import MAYOR
from v132 import square, street as street132, nt
from v123 import dg, SPOT
from v103 import bus
from v15 import fireworks

OUTFILE = 'Short 184 - The Louder You Are The Bigger You Get.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1840; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10."}
HIGHLIGHT = ['louder', 'bigger', 'football.', 'garden.', 'roof', 'bus.', 'magnifying', 'librarian.', 'pip.', 'quietest', 'mouse.', 'shoebox.', 'dog.',
             'loudest', 'key', 'drain.', 'bigger.', 'siren', 'midnight.', 'small', 'enough.', 'dark.', 'rat.', 'me.', 'key.', 'quiet,', 'quiet', 'shrink.',
             'shout.', 'found', 'biggest', 'watches.', 'little', 'ones.', 'big']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt'])
PIP = dict(skin=SKIN, shirt=hexc('f2c230'), sleeve=hexc('f2c230'), stripe=hexc('2f7fd0'), pants=hexc('2b3a5a'), hair=(hexc('8a4a20'), 'curly'), scale=.22, seed=1841)
LIB = dict(skin=SKIN2, shirt=hexc('8a5ab0'), sleeve=hexc('8a5ab0'), pants=hexc('3a3f4a'), hair=(hexc('cccccc'), 'bun'), glasses=hexc('1a1a1a'), scale=.12, seed=1842)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def sc(style, s): return dict(style, scale=s)
SHOUT = dict(mouth='open', eyes='wide', talk=1, larm=(2.0, .5), rarm=(2.0, .5))
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34)
def lenv(): return env(INDOOR, sun_col=(.66, .6, .54), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((-6, 6, 4), (1.0, .8, .55), 16), ((6, 6, 6), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=16)
def drenv(): return env(NIGHT, sun_col=(.3, .32, .45), amb_sky=(.4, .42, .55), amb_gnd=(.16, .16, .2), lights=[((0, 4, 7), (1.0, 1.0, 1.2), 9), ((0, 7, 4), (.8, .8, .6), 8)], shadow_center=(0, 0, 0), shadow_size=8)
def ccam(x, z, h, fov=38, m=1.35, dx=0.0, up=.1, y=0.0):
    """close camera on something `h` tall standing at (x, y, z)"""
    return frame_cam([(x, y, z)], (dx, up, 1), fov=fov, margin=m, height=h)
def fc(w, dz, sg, a=40, b=36, h=6, up=.08, m=1.3): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h * 1.4)
def sqr(t): return square(t, True, stage=False)

# ---------- props ----------
def drain(x, z):
    o = [box(M(T(x, .02, z), S(2.4, .05, 1.6)), hexc('2a2a30'), 0, .02)]
    o += [box(M(T(x - .9 + i * .3, .06, z), S(.12, .04, 1.4)), hexc('6a6a72'), .1, 0) for i in range(7)]
    return o
def key(m, s=1.0):
    g = hexc('ffcc33')
    return [cyl(M(m, S(s), Rx(math.pi / 2), S(.9, .18, .9)), g, .6), cyl(M(m, S(s), T(0, 0, .02), Rx(math.pi / 2), S(.45, .22, .45)), hexc('3a2a10')),
            box(M(m, S(s), T(0, -1.0, 0), S(.22, 1.4, .16)), g, .6, .02), box(M(m, S(s), T(.2, -1.5, 0), S(.3, .18, .16)), g, .6, .02), box(M(m, S(s), T(.2, -1.2, 0), S(.22, .16, .16)), g, .6, .02)]
def keyh(h): return key(M(h, T(0, -.2, .5)), .55)
def phoneh(h): return [box(M(h, T(0, -.1, .45), Rx(-.3), S(.5, .9, .12)), hexc('1a1a1e'), .1, .04), box(M(h, T(0, -.1, .52), Rx(-.3), S(.42, .76, .02)), (.6, .85, 1.0), .8, 0)]
def glass(m, s=1.0):
    return [cyl(M(m, S(s), Rx(math.pi / 2), S(1.5, .12, 1.5)), hexc('1a1a1a'), .1), cyl(M(m, S(s), Rx(math.pi / 2), S(1.32, .2, 1.32)), (.75, .9, 1.0), .35),
            box(M(m, S(s), T(.9, -1.25, 0), Rz(.6), S(.28, 1.6, .28)), hexc('6b3a1a'), 0, .06)]
def rat(x, z, t, s=1.0, yaw=0.0):
    m = M(T(x, 0, z), Ry(yaw), S(s)); g = hexc('6e6a66')
    o = [ball(M(m, T(0, .45, 0), S(.9, .7, 1.4)), g), ball(M(m, T(0, .6, .85), S(.5, .45, .55)), g), ball(M(m, T(0, .55, 1.3), S(.12)), hexc('e08aa0'))]
    o += [ball(M(m, T(q * .28, 1.0, .8), S(.22, .26, .06)), hexc('d89aa8')) for q in (-1, 1)] + [ball(M(m, T(q * .2, .75, 1.22), S(.08)), (1, .2, .2), .9) for q in (-1, 1)]
    o += [box(M(m, T(0, .35, -1.1 - i * .3), Rx(.3 * math.sin(t * 5 + i)), S(.08, .08, .35)), hexc('d89aa8')) for i in range(4)]
    return o
def sewer(t):
    o = [box(M(T(0, -.5, 0), S(14, 1, 30)), hexc('2a3a3a'), 0, 0), box(M(T(0, .02, 0), S(3, .04, 30)), hexc('2a5058'), .15, 0)]
    for q in (-1, 1): o.append(box(M(T(q * 5, 4, 0), S(.6, 8, 30)), hexc('4a4a46'), 0, 0))
    o.append(box(M(T(0, 8.2, 0), S(11, .6, 30)), hexc('3a3a36'), 0, 0))
    for i in range(6): o += [box(M(T(q * 4.65, 3.5, -12 + i * 4), S(.08, 7, .1)), hexc('35352f')) for q in (-1, 1)]
    o += [box(M(T(-.6 + .4 * i, 7.9, 4), S(.1, .06, 1.0)), (1, .95, .8), .9, 0) for i in range(4)]  # grate light above
    return o
def drops(t, x, z, n=8):
    rng = random.Random(3); o = []
    for i in range(n):
        k = (t * 1.3 + rng.random()) % 1
        o.append(box(M(T(x + rng.uniform(-1.5, 1.5), 7.8 - 7.8 * k, z + rng.uniform(-1, 1)), S(.05, .3, .05)), (.6, .75, 1.0), .5, 0))
    return o
def shoebox(x, z):
    return [box(M(T(x, .25, z), S(2.6, .5, 1.6)), hexc('e07a2a'), 0, .04), box(M(T(x, .27, z), S(2.4, .5, 1.4)), hexc('f0e6d6'), 0, .02),
            box(M(T(x, .55, z - .5), S(.9, .2, .45)), WHITE, 0, .08), box(M(T(x, .54, z + .45), S(1.0, .1, .7)), hexc('3a7ad0'), 0, .02)]
def shoe(x, z, col='2a2a2a'):
    return [box(M(T(x, .5, z), S(1.4, 1.0, 3.0)), hexc(col), 0, .3), box(M(T(x, .12, z), S(1.5, .24, 3.1)), WHITE, 0, .1)]
def shelves(z=-6, n=5):
    rng = random.Random(4); o = []
    for k in range(n):
        x = -10 + k * 5
        o.append(box(M(T(x, 4, z), S(4.4, 8, 1.2)), hexc('6b4430'), 0, .05))
        for r in range(4):
            for b in range(8):
                o.append(box(M(T(x - 1.85 + b * .52, 1.4 + r * 1.9, z + .45), S(.42, 1.3 + rng.uniform(-.3, .2), .4)),
                             hexc(rng.choice(['d42a2a', '2f7fd0', '2e8b3a', 'e8c040', '8a5ab0', 'e07a2a'])), 0, .02))
    return o
def library(t):
    return [box(M(T(0, -.5, 0), S(30, 1, 24)), hexc('9a6a40'), 0, 0), box(M(T(0, 6, -7.5), S(30, 12, .5)), hexc('c8b89a'), 0, 0)] + shelves() + \
           [box(M(T(0, 2.4, 1.0), S(6, .3, 3)), hexc('8a5a3a'), 0, .06)] + [box(M(T(q * 2.6, 1.15, 1.0), S(.3, 2.3, 2.6)), hexc('6b4430')) for q in (-1, 1)] + \
           [box(M(T(1.8, 2.75, 1.4), S(1.2, .4, .9)), hexc('2f7fd0'), 0, .03), box(M(T(-1.8, 2.7, .6), S(.8, .3, .6)), hexc('d42a2a'), 0, .03)]
def fire_engine(x, z, t, s=1.0, siren=False, yaw=0.0):
    m = M(T(x, 0, z), Ry(yaw), S(s)); r = hexc('d42a2a')
    o = [box(M(m, T(0, 2.0, 0), S(4.4, 2.6, 10)), r, 0, .25), box(M(m, T(0, 4.0, 3.2), S(4.2, 1.8, 3.4)), r, 0, .25),
         box(M(m, T(0, 4.0, 4.92), S(3.8, 1.2, .05)), (.35, .5, .65), .2, 0), box(M(m, T(0, 2.0, 5.02), S(3.6, .8, .05)), hexc('c0c4cc'), .2, 0),
         box(M(m, T(0, 3.6, -1.5), S(1.6, .2, 6.5)), hexc('c0c4cc'), .2, .03)]
    o += [box(M(m, T(q * .7, 3.75, -1.5), S(.12, .2, 6.5)), hexc('c0c4cc')) for q in (-1, 1)]
    for sx in (-1, 1):
        for sz in (-3.2, 3.0): o.append(cyl(M(m, T(sx * 2.15, .8, sz), Rz(math.pi / 2), S(1.6, .6, 1.6)), (.08, .08, .08)))
    on = siren and (int(t * 8) % 2 == 0)
    o += [box(M(m, T(-.8, 5.1, 3.4), S(.7, .4, .5)), (.3, .5, 1.0) if not on else (.4, .7, 1.0), 1.0 if on else .2, .05),
          box(M(m, T(.8, 5.1, 3.4), S(.7, .4, .5)), (1.0, .2, .2) if (siren and not on) else (.6, .15, .15), 1.0 if (siren and not on) else .2, .05)]
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = sqr(t) + character(M(T(-3.4, 0, -.6), Ry(.3)), sc(folk(3), 2.0), P_(**SHOUT), t) + character(M(T(1.0, 0, 1.4), Ry(-.2)), sc(folk(5), 1.0), P_(mouth='smile', talk=.4), t)
    items += character(M(T(3.0, 0, 2.2), Ry(-.4)), sc(folk(7), .45), P_(mouth='flat'), t)
    ov = [tag('IN THIS TOWN', 300, size=80)] + ([st('LOUDER = BIGGER', t, d * .5, size=100, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=frame_cam([(-3.4, 0, -.6), (3.0, 0, 2.2)], (0, .1, 1), fov=lerp(42, 38, ease(sg)), margin=1.25, height=12.0), env=denv(), ov=ov, cap_y=1620, flash=.5 if sg < .05 else 0)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45
    items = street132(t, False, n=6) + character(M(T(4.6, 0, -15.5), Ry(-.5)), sc(DAD0, 2.0), P_(**SHOUT), t)
    c = frame_cam([(-1.0, 0, -15), (6.0, 0, -15)], (-.15, .12, 1), fov=lerp(42, 38, ease(sg)), margin=1.15, height=13.0)
    ov = [tag('DAD: THE FOOTBALL', 300, size=80)] + ([st('FROM THE GARDEN', t, d * .45, size=90, y=450, bg=GREEN)] if b else [])
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1620, shake=.03 * abs(math.sin(t * 9)))
def s_nan(t, d, G):
    sg = t / d; b = sg > .45; x = 2.0 - sg * 3
    items = street132(t, False, n=6) + bus(x, -4, t, door=False) + character(M(T(x + 2.0, 7.7, -4.0), Ry(.2)), sc(NAN0, 1.0), P_(mouth='open', talk=1, eyes='happy', lleg=-1.5, rleg=-1.5, jump=-.7, rarm=(1.9, -.2), rprop=phoneh), t)
    c = frame_cam([(x - 5, 0, -4), (x + 7, 0, -4)], (.1, .14, 1), fov=lerp(42, 38, ease(sg)), margin=1.0, height=12.5)
    ov = [tag("NAN: ON THE PHONE", 1180, size=80)] + ([st('ON THE ROOF', t, d * .45, size=100, y=1330, bg=RED)] if b else [])
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1620)
def s_lib(t, d, G):
    sg = t / d; b = sg > .45
    items = library(t)
    items += character(M(T(.2, 2.55, 1.2), Ry(0)), LIB, P_(mouth='flat', eyes='open', talk=.2 if b else 0), t)
    if not b:
        return dict(items=items, cam=fc(3.2, 1.0, sg, 40, 37, 4.8, .12), env=lenv(), ov=[tag('THE LIBRARY', 300, size=90), st('SHHH', t, .1, size=110, y=450, bg=GREY)], cap_y=1620)
    items += glass(M(T(1.25, 3.3, 1.6), Rz(.35)), .55)
    return dict(items=items, cam=ccam(.6, 1.2, 1.6, fov=36, m=1.7, y=2.5, up=.12), env=lenv(), ov=[st('THE LIBRARIAN', t, d * .5, size=90, y=330, bg=PURP)], cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = bedroom(t) + shoe(-1.6, 1.6) + character(M(T(0, 0, 2.2), Ry(-.1)), PIP, P_(mouth='flat' if not b else 'sad', eyes='open' if not b else 'tired'), t)
    c = ccam(-.3, 2.2, 1.4 if not b else 2.2, fov=lerp(38, 34, sg), m=1.55, up=.1)
    ov = [tag('PIP, 10', 300, size=100)] + ([st('SIZE OF A MOUSE', t, d * .55, size=90, y=450, bg=GREY)] if b else [])
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=1620, vig=.2 + .2 * sg)
def s_box(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = bedroom(t) + shoebox(0, 2.0) + character(M(T(0, .6, 2.55), Rx(-1.57)), PIP, P_(mouth='smile', eyes='closed'), t)
        return dict(items=items, cam=frame_cam([(0, .6, 2.0)], (0, 1.5, 1), fov=36, margin=1.3, height=1.8), env=lenv(), ov=[tag('BED: A SHOEBOX', 300, size=80)], cap_y=1620)
    x = -1.5 + (sg - .5) * 6
    items = street132(t, False, n=6) + dg(M(T(x, 0, 2.0), Ry(math.pi / 2)), t, **SPOT, walk=1.0, s=1.1)[0]
    items += character(M(T(x - .1, 2.55 + .06 * abs(math.sin(t * 9)), 2.0), Ry(math.pi / 2 - .5)), PIP, P_(mouth='grin', eyes='happy', lleg=-1.5, rleg=-1.5, jump=-.7, larm=(1.4, .4)), t)
    return dict(items=items, cam=frame_cam([(x, 0, 2.0)], (0, .1, 1), fov=38, margin=1.9, height=4.4), env=denv(), ov=[tag('SCHOOL RUN: THE DOG', 300, size=74)], cap_y=1620)
def s_mayor(t, d, G):
    sg = t / d; ph = 0 if sg < .45 else 1
    items = sqr(t) + drain(1.6, 3.0)
    if ph == 0:
        items += character(M(T(-1.0, 0, -1.0), Ry(.2)), sc(MAYOR, 3.0), P_(**SHOUT), t)
        return dict(items=items, cam=frame_cam([(-1, 0, -1), (2, 0, 3)], (0, .12, 1), fov=40, margin=1.2, height=17.5), env=denv(), ov=[tag('THE MAYOR', 1180, size=100), st('THE LOUDEST', t, d * .15, size=100, y=1330, bg=GOLD)], cap_y=1620, shake=.04)
    k = min(1.0, (sg - .45) / .4)
    items += character(M(T(-1.0, 0, -1.0), Ry(.2)), sc(MAYOR, 3.0), P_(mouth='shock', eyes='wide', larm=(1.2, .3), rarm=(.6, .1)), t)
    items += key(M(T(1.6, lerp(2.6, .1, ease(k)), 3.0), Rz(t * 6)), .6) if k < 1 else []
    c = frame_cam([(1.6, 0, 3.0)], (0, .5, 1), fov=38, margin=1.3, height=3.4)
    return dict(items=items, cam=c, env=denv(), ov=[st('THE FIREWORKS KEY', t, d * .46, size=80, y=300, bg=RED)] + ([st('DOWN THE DRAIN', t, d * .85, size=96, y=450, bg=GREY)] if sg > .85 else []), cap_y=1620, flash=.3 if .84 < sg < .9 else 0)
def s_shout(t, d, G):
    sg = t / d; k = ease(min(1.0, sg / .8)); s = lerp(1.0, 1.8, k)
    items = sqr(t) + drain(0, 2.0)
    for i, (x, z, yw, sty) in enumerate(((-2.8, 1.4, 1.0, DAD0), (2.8, 1.4, -1.0, NAN0), (-1.4, -.6, .5, folk(2)), (1.4, -.6, -.5, folk(9)))):
        items += character(M(T(x * (1 + .3 * k), 0, z), Ry(yw)), sc(sty, s), P_(mouth='open', eyes='wide', talk=1, lean=.35, larm=(1.0, .3), rarm=(1.0, .3), hpitch=-.3), t)
    c = frame_cam([(-3.8, 0, 1.4), (3.8, 0, 1.4)], (0, .18, 1), fov=40, margin=1.35, height=4.8 * s + 1)
    return dict(items=items, cam=c, env=denv(), ov=[st('BIGGER', t, d * .35, size=110, y=300, bg=RED)] + ([st('EVEN BIGGER', t, d * .7, size=96, y=450, bg=RED)] if sg > .7 else []), cap_y=1620, shake=.04)
def s_engine(t, d, G):
    sg = t / d; k = ease(max(0.0, min(1.0, (sg - .45) / .4))); s = lerp(1.0, 2.0, k)
    items = sqr(t) + fire_engine(0, 0, t, s, siren=True, yaw=.6)
    c = frame_cam([(-3 * s, 0, 0), (3 * s, 0, 0)], (.3, .12, 1), fov=40, margin=1.1, height=5.5 * s)
    return dict(items=items, cam=c, env=denv(), ov=[st('NEE NAW', t, .1, size=110, y=300, bg=BLUE)] + ([st('BIGGER TOO', t, d * .55, size=100, y=450, bg=RED)] if sg > .55 else []), cap_y=1620, shake=.03)
def s_small(t, d, G):
    sg = t / d; b = sg > .45
    items = sqr(t) + drain(0, 3.4)
    for i, (x, yw, sty) in enumerate(((-3.6, .6, DAD0), (3.6, -.6, NAN0), (0, 0, MAYOR))):
        items += character(M(T(x, 0, -.5 if x else -2.5), Ry(yw)), sc(sty, 1.8 if x else 3.0), P_(mouth='flat', eyes='open', hpitch=-.5 if b else 0), t)
    items += character(M(T(.9, 0, 3.6), Ry(-.3)), PIP, P_(mouth='flat', eyes='open'), t)
    if not b:
        return dict(items=items, cam=frame_cam([(-3.6, 0, -.5), (3.6, 0, -.5)], (0, .15, 1), fov=40, margin=1.2, height=17.5), env=nt(), ov=[(ui.stamp('MIDNIGHT', bg=PURP, size=110, rot=-4), 540, 300, 1.0, pop(t, .05))], cap_y=1620)
    return dict(items=items, cam=ccam(.9, 3.6, 1.4, fov=36, m=1.6, up=.06, dx=.1), env=nt(), ov=[st('SMALL ENOUGH', t, d * .5, size=100, y=330, bg=GREEN)], cap_y=1620)
def s_sewer(t, d, G):
    sg = t / d; ph = 0 if sg < .35 else (1 if sg < .65 else 2)
    items = sewer(t) + drops(t, 0, 4) + character(M(T(0, 0, 4), Ry(-.2 if ph < 2 else .5)), PIP, P_(mouth='flat' if ph == 0 else 'shock', eyes='open' if ph == 0 else 'wide', walk=.6 if ph == 0 else 0), t)
    if ph >= 1: items += rat(1.4, 3.6, t, s=.8 if ph == 1 else 1.3, yaw=-1.3)
    c = frame_cam([(0, 0, 4)] + ([(1.4, 0, 3.6)] if ph else []), (.2, .12, 1), fov=38, margin=1.2, height=1.8 if ph < 2 else 2.2)
    lbl = (('DARK', GREY), ('A RAT', RED), ('BIGGER THAN ME', RED))[ph]
    return dict(items=items, cam=c, env=drenv(), ov=[st(lbl[0], t, (0, .35, .65)[ph] * d + .02, size=100, y=330, bg=lbl[1])], cap_y=1620, vig=.45)
def s_key(t, d, G):
    sg = t / d
    items = sewer(t) + drops(t, 0, 4, 5) + character(M(T(0, 0, 4)), PIP, P_(mouth='grin', eyes='happy', larm=(2.4, .3), rarm=(2.4, .3)), t)
    items += key(M(T(0, 1.75 + .05 * math.sin(t * 4), 4.2), Rz(.3)), .45)
    e = drenv(); e = env(e, lights=[((0, 2.5, 5.5), (1.4, 1.1, .4), 6)])
    return dict(items=items, cam=ccam(0, 4, 1.9, fov=36, m=1.45, up=.1), env=e, ov=[st('THE KEY', t, .15, size=120, y=330, bg=GOLD)], cap_y=1620, flash=.4 if sg < .06 else 0, flash_col=(255, 220, 120), vig=.35)
def s_quiet(t, d, G):
    sg = t / d; b = sg > .5
    items = sqr(t) + drain(0, 3.4)
    for x, z, yw, sty, s in ((-5.0, 0, .6, DAD0, 1.8), (5.0, 0, -.6, NAN0, 1.8), (0, -3.0, 0, MAYOR, 3.0), (-2.6, -1.6, .3, folk(2), 1.8), (2.6, -1.6, -.3, folk(9), 1.8)):
        items += character(M(T(x, 0, z), Ry(yw)), sc(sty, s), P_(mouth='flat', eyes='wide', lean=.3 if b else 0, hpitch=-.5), t)
    items += character(M(T(0, 0, 3.4)), PIP, P_(mouth='flat', eyes='open', rarm=(2.4, .1), rprop=keyh), t)
    c = frame_cam([(-5.0, 0, 0), (5.0, 0, 0)], (0, .2, 1), fov=40, margin=1.2, height=16.5)
    return dict(items=items, cam=c, env=nt(), ov=[st('SHHH...', t, d * .45, size=110, y=300, bg=GREY)] if b else [], cap_y=1620, vig=.3)
def s_shrink(t, d, G):
    sg = t / d; k = ease(min(1.0, sg / .7))
    items = sqr(t) + drain(0, 3.4)
    for x, z, yw, sty, s in ((-1.6, 1.4, .6, DAD0, 1.8), (1.6, 1.4, -.6, NAN0, 1.8), (0, .4, 0, MAYOR, 3.0), (-.8, .8, .3, folk(2), 1.8), (.8, .8, -.3, folk(9), 1.8)):
        items += character(M(T(x, 0, z), Ry(yw)), sc(sty, lerp(s, .12, k)), P_(mouth='shock', eyes='wide'), t)
    items += character(M(T(0, 0, 3.0)), PIP, P_(mouth='shock', eyes='wide', rarm=(2.4, .1), rprop=keyh), t)
    hh = lerp(14.0, 1.6, k)
    c = frame_cam([(-1.8, 0, 1.4), (1.8, 0, 1.4), (0, 0, 3.0)], (0, lerp(.2, .35, k), 1), fov=40, margin=1.15, height=hh)
    return dict(items=items, cam=c, env=nt(), ov=[st('THEY ALL SHRINK', t, d * .4, size=90, y=300, bg=PURP)] if sg > .4 else [], cap_y=1620)
def s_found(t, d, G):
    sg = t / d; k = ease(min(1.0, max(0.0, (sg - .3) / .5))); s = lerp(.22, 1.1, k)
    items = sqr(t) + drain(0, 3.4)
    for x, z, yw, sty in ((-1.6, 1.4, .6, DAD0), (1.6, 1.4, -.6, NAN0), (0, .4, 0, MAYOR), (-.8, .8, .3, folk(2)), (.8, .8, -.3, folk(9))):
        items += character(M(T(x * 2.2, 0, z), Ry(yw)), sc(sty, .12), P_(mouth='shock', eyes='wide', larm=(2.4, .4), rarm=(2.4, .4)), t)
    items += character(M(T(0, 0, 3.0)), sc(PIP, s), P_(mouth='open', eyes='wide', talk=1, larm=(2.4, .5), rarm=(2.4, .5), rprop=keyh), t)
    c = frame_cam([(-3.5, 0, 1.4), (3.5, 0, 1.4), (0, 0, 3.0)], (0, .18, 1), fov=40, margin=1.2, height=4.8 * s + .6)
    return dict(items=items, cam=c, env=nt(), ov=[st('I FOUND IT!', t, d * .3, size=120, y=300, bg=GOLD)] if sg > .3 else [], cap_y=1620, shake=.05 if sg > .3 else 0)
def s_biggest(t, d, G):
    sg = t / d
    items = sqr(t)
    for x, z, yw, sty in ((-1.6, 2.6, .6, DAD0), (1.8, 2.6, -.6, NAN0), (.9, 3.2, 0, MAYOR), (-.8, 3.0, .3, folk(2))):
        items += character(M(T(x, 0, z), Ry(yw)), sc(sty, .12), P_(mouth='smile', eyes='happy', larm=(2.4, .4), rarm=(2.4, .4), jump=.05 * abs(math.sin(t * 8 + x))), t)
    items += character(M(T(0, 0, .8)), sc(PIP, 1.1), P_(mouth='grin', eyes='happy', rarm=(2.4, .1), rprop=keyh), t)
    return dict(items=items, cam=fc(2.0, 1.4, sg, 40, 36, 4.0, .12), env=nt(), ov=[st('THE BIGGEST ONE', t, .1, size=96, y=300, bg=GREEN)], cap_y=1620)
def s_fw(t, d, G):
    sg = t / d; fw, L = fireworks(t, 7, 9, (0, 30, -40))
    items = sqr(t) + fw
    for i, (x, z, sty, s) in enumerate(((-2.6, 1.0, DAD0, 1.0), (2.6, 1.0, NAN0, 1.0), (0, -.6, MAYOR, 1.0), (-.9, 2.2, PIP, .8), (1.0, 2.0, MUM0, 1.0))):
        items += character(M(T(x, 0, z), Ry(math.pi + (x * .05))), sc(sty, s), P_(mouth='smile', eyes='open', hpitch=.4), t)
    c = dict(eye=(0, 3.6, 16), target=(0, 14.0, -20), fov=56)
    e = nt(); e = env(e, lights=list(e.get('lights', [])) + L[:3])
    return dict(items=items, cam=c, env=e, ov=[(ui.stamp('00:00', bg=GOLD, size=120, rot=-4), 540, 300, 1.0, pop(t, .05))] + ([tag('NOBODY SHOUTS', 450, size=80)] if sg > .45 else []), cap_y=1620)
def s_moral(t, d, G):
    sg = t / d; fw, L = fireworks(t, 5, 3, (0, 30, -40))
    items = sqr(t) + fw + character(M(T(.6, 0, 1.8), Ry(-.2)), sc(GRANDAD, 1.0), P_(mouth='smile', eyes='happy'), t) + character(M(T(-1.4, 0, 2.2), Ry(.3)), sc(PIP, .8), P_(mouth='smile', eyes='happy'), t)
    e = nt(); e = env(e, lights=list(e.get('lights', [])) + L[:3])
    return dict(items=items, cam=fc(1.8, 1.9, sg, 40, 35, 4.4, .1), env=e, ov=[st('BE QUIET SOMETIMES', t, d * .3, size=80, y=300, bg=BLUE)] if sg > .3 else [], cap_y=1620)
def s_end(t, d, G):
    sg = t / d
    items = sqr(t) + character(M(T(-2.4, 0, .2), Ry(.3)), sc(folk(3), 1.8), P_(**SHOUT), t) + character(M(T(.4, 0, 1.6)), sc(PIP, .8), P_(mouth='smile', eyes='open'), t)
    items += character(M(T(2.6, 0, 2.2), Ry(-.4)), sc(folk(6), .35), P_(mouth='flat'), t)
    c = frame_cam([(-2.4, 0, .2), (2.6, 0, 2.2)], (0, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.2, height=9.5)
    return dict(items=items, cam=c, env=denv(), ov=[st('HOW BIG WOULD YOU BE?', t, .05, size=70, y=300, bg=PURP)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, the louder you are, [drama] the bigger you get.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'boom', .45), (.5, 'whoosh', .4))),
    dict(say="[n] Dad watches the football. [flat] He has to watch it from the garden.", fn=s_dad, music=1.0, pad=.1, sfx=P((.1, 'cheer', .3), (.45, 'pop', .4))),
    dict(say="[n] Nan phones her sister every day. [flat] She rides on the roof of the bus.", fn=s_nan, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] The library is very quiet. [flat] You need a magnifying glass to find the librarian.", fn=s_lib, music=.8, pad=.1, sfx=P((.5, 'pop', .4),)),
    dict(say="[n] Me? I'm Pip. I'm ten. [flat] I'm the quietest kid in town. [sad] I'm the size of a mouse.", fn=s_me, music=.6, pad=.2, sfx=P()),
    dict(say="[flat] I sleep in a shoebox. I go to school on the dog.", fn=s_box, music=.8, pad=.1, sfx=P((.5, 'whoosh', .3),)),
    dict(say="[n] But one day, the mayor, the loudest man in town, [drama] drops the key to the fireworks down a drain.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.05, 'boom', .35), (.5, 'whoosh', .4), (.86, 'thud', .45))),
    dict(say="[n] Everyone shouts down the drain. [drama] They all get bigger.", fn=s_shout, music=1.1, pad=.1, sfx=P((.05, 'huss', .3), (.4, 'boom', .35))),
    dict(say="[n] The fire engine puts its siren on. [flat] Now the fire engine's bigger too.", fn=s_engine, music=1.0, pad=.1, sfx=P((.05, 'buzz', .3), (.55, 'boom', .35))),
    dict(say="[n] The fireworks are at midnight. [drama] And only one person is small enough.", fn=s_small, music=.9, pad=.15, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] So I climb down the drain. [whisper] It's dark. There's a rat. [flat] He's bigger than me.", fn=s_sewer, music=.5, pad=.1, sfx=P((.36, 'scratch', .3), (.66, 'thud', .35))),
    dict(say="[up] But I find the key.", fn=s_key, music=1.0, pad=.15, sfx=P((.03, 'ding', .5),)),
    dict(say="[n] I climb back up. And the whole town goes quiet, [drama] to hear what I found.", fn=s_quiet, music=.3, pad=.2, sfx=P()),
    dict(say="[n] And because they're quiet, [drama] they all shrink.", fn=s_shrink, music=.8, pad=.1, sfx=P((.1, 'power_down', .35),)),
    dict(say="[n] So for the first time ever, I shout. [hype] I found it!", fn=s_found, music=1.15, pad=.1, sfx=P((.3, 'riser', .35), (.75, 'boom', .45))),
    dict(say="[n] And for the first time ever, [up] I'm the biggest one there.", fn=s_biggest, music=1.0, pad=.15, sfx=P((.1, 'cheer', .35),)),
    dict(say="[n] At midnight, the fireworks go off. [flat] Nobody shouts. Everyone just watches.", fn=s_fw, music=1.0, pad=.15, sfx=P((.05, 'boom', .4), (.5, 'boom', .3))),
    dict(say="[n] Sometimes you have to be quiet, [up] to hear the little ones.", fn=s_moral, music=.9, pad=.25, sfx=P()),
    dict(say="[q] How big would you be?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
