"""Short 198 — 'In this town, everything you say comes back. As an echo. Three seconds later.' Dad said he'd do the washing up later (the hills said it
back, Mum heard); Nan whispered at the bus stop that Pat wears a wig (the hills shouted it, the wig came off); Mr Hale said 'quiet please' on Monday and on Friday
it's still going. Esme (10) is the only one whose echo has never come back, not once; the town thinks the hills don't like her. One day she climbs the big hill to
find out why: at the top there's a cave, and inside, jars, thousands of them, stacked to the ceiling: every word she's ever said (please, sorry, thank you Nan,
happy birthday Grandad). The hill has been keeping them. Then the cave rumbles and the hill sends them all back at once: ten years of words over the whole town,
louder than thunder. Every thank you she's ever said; the town stops and listens; Nan cries. Also: 'Mr Hale smells like soup.' 'So be careful what you say. The
hills are listening.' (eyes in the cave) 'What would your echo say?' -> echo 'In this town...' loops. ~75s story. Reusable: hills(cave, eyes) green hills
backdrop with a cave mouth near the top (MOUTH), vtown(t, stop) green village street in front of the hills, shelter(x, z) bus shelter, echo_ov(cam, src, text, t, t0)
stamp flying back from a world point with ghost trail, rings_ov sound rings at a world point, wjar(m, col) glowing jar, jar_wall(t, jit) cave full of jars,
cave_room(t), cave_top(t) hilltop with rock cave, slope(t) hillside you can walk up (sy(x)), shift(items, y) lift any builder, tears(hd) head_extra crying."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, kitchen
from v21 import GRANDAD
from v17 import HALE, classroom, class_env, kids
from v19 import pop
from v64 import tag, st, folk, to_screen, bub
from v94 import house
from v180 import clock_img
from v183 import stop_sign
from v159 import clouds

OUTFILE = 'Short 198 - The Hills Echo.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1980; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Three seconds': '3 seconds', "I'm ten.": "I'm 10.", 'Ten years': '10 years'}
HIGHLIGHT = ['echo.', 'echo', 'later.', 'heard.', 'wig.', 'shouted', 'quiet', 'please.', 'friday.', 'going.', 'esme.', '10.', 'never', 'once.', 'hill', 'hill.',
             'cave.', 'jars.', 'ceiling.', 'sorry.', 'nan.', 'grandad.', 'keeping', 'rumble.', 'back.', 'once.', 'thunder.', 'thank', 'you', 'listens.', 'cries.',
             'soup.', 'careful', 'listening.', 'say?', '3', '10']

RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); NAVY = (30, 40, 90); TEAL = (30, 160, 150)
PINK = (208, 106, 154); ECHO = (30, 160, 150)
FCOL = [(1, .55, .35), (.45, 1, .6), (1, .9, .35), (.5, .75, 1), (1, .55, 1)]
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def SAY(t, **k): d = dict(mouth='open', eyes='happy', talk=.7, rarm=(1.1 + .2 * math.sin(t * 8), .6)); d.update(k); return P_(**d)
CUP = (1.75, -.55)       # hands cupped beside the mouth (shouting at the hills)
def head(x, z, s=1.0, y=0.0, extra=1.0): return (x, y + 4.8 * s + extra, z)

# ---------- cast ----------
ESME = dict(skin=SKIN, shirt=hexc('f2c230'), sleeve=hexc('f2c230'), stripe=hexc('2a6fd0'), pants=hexc('2b3a5a'), shoes=hexc('d42a2a'),
            hair=(hexc('c0392b'), 'long'), hat=('headband', hexc('2fd0a0')), scale=.8, seed=1981)
PAT = folk(5, hair=(hexc('ffd23a'), 'curly'), shirt=hexc('3a8fb0'), sleeve=hexc('3a8fb0'))
PATB = dict(PAT, hair=None)
GOSS = folk(8, hair=(hexc('cccccc'), 'bun'))
def tears(hd, t=0.0):
    o = []
    for s in (-1, 1):
        for j in range(2):
            k = ((t * 1.3 + j * .5 + (s + 1) * .17) % 1)
            o.append(ball(M(hd, T(.33 * s, .55 - .7 * k, .7), S(.14, .2, .1)), (.55, .8, 1.0), .5))
    return o
def crying(sty, t): return dict(sty, head_extra=lambda hd: tears(hd, t))

# ---------- utilities ----------
def shift(items, y=0.0, x=0.0, z=0.0):
    """move any builder's items (e.g. tree_pine, house) by (x, y, z)"""
    m0 = T(x, y, z); return [(k, M(m0, m), c, e, b) for (k, m, c, e, b) in items]

@functools.lru_cache(maxsize=256)
def stamp_c(text, bg, size, rot): return ui.stamp(text, bg=bg, size=size, rot=rot)
@functools.lru_cache(maxsize=64)
def ring_img(r, w=9):
    img = Image.new('RGBA', (2 * r + 24, 2 * r + 24), (0, 0, 0, 0))
    ImageDraw.Draw(img).ellipse((12, 12, 2 * r + 12, 2 * r + 12), outline=(255, 255, 255, 255), width=w)
    return img
def scr(c, p, lo=(80, 120), hi=(1000, 1750)):
    x, y = to_screen(c, p); return min(hi[0], max(lo[0], x)), min(hi[1], max(lo[1], y))
def echo_ov(c, src, text, t, t0, dur=.7, end=(540, 470), size=80, bg=ECHO, rot=4, ghosts=True, a=1.0):
    """an echo: stamp `text` flies from world point src (the hills) to screen point end, with a fading ghost trail"""
    if t < t0: return []
    k = clamp((t - t0) / dur); sx, sy = scr(c, src)
    img = stamp_c(text, bg, size, rot); o = []
    for g, al in (((.26, .2), (.13, .4), (0, 1.0)) if ghosts else ((0, 1.0),)):
        kk = clamp(k - g)
        if kk <= 0: continue
        if g > 0: al *= 1 - clamp((k - .75) * 4)
        e = eout(kk)
        s = lerp(.18, 1.0, e) * (1 + .05 * math.sin((t - t0) * 22) * (1 - k))
        o.append((img, lerp(sx, end[0], e), lerp(sy, end[1], e), a * al * clamp(kk * 5), s))
    return o
def rings_ov(c, src, t, t0, n=3, per=.22, life=.8, rmax=300):
    """white sound rings spreading from world point src"""
    if t < t0: return []
    x, y = scr(c, src); o = []
    for i in range(n):
        k = (t - t0 - i * per) / life
        if 0 < k < 1: o.append((ring_img(int(20 + rmax * eout(k)) // 10 * 10), x, y, .75 * (1 - k), 1.0))
    return o

# ---------- sets ----------
GR = hexc('7fb05a')
MOUTH = (0.0, 16.0, -59.0)        # cave mouth on the big hill
def hills(cave=True, eyes=0.0, glow=0.0, t=0.0):
    """three big green hills far behind the town; the middle one has a cave near the top (MOUTH)"""
    o = [ball(M(T(-58, -15, -82), S(96, 60, 50)), hexc('6aa852')), ball(M(T(58, -15, -80), S(100, 64, 50)), hexc('74b05a')),
         ball(M(T(0, -20, -75), S(120, 84, 60)), hexc('5f9a48'))]
    rng = random.Random(7)
    for i in range(26):          # dark clumps of trees on the slopes
        x = rng.uniform(-80, 80)
        if abs(x) < 12: continue
        y = rng.uniform(2, 9)
        o.append(ball(M(T(x, y, -58 + abs(x) * .05), S(rng.uniform(3, 5), rng.uniform(2.5, 3.5), 2)), hexc('3f7a34')))
    if cave:
        mx, my, mz = MOUTH
        o += [ball(M(T(mx, my, mz), S(9, 6.5, 3.0)), hexc('6a6a70')), ball(M(T(mx, my - .3, mz + 1.1), S(6.5, 4.8, 1.6)), lerpv((.03, .03, .04), (1, .9, .6), glow), glow)]
        if eyes > 0:
            for s in (-1, 1): o.append(ball(M(T(mx + 1.3 * s, my, mz + 1.9), S(1.0, 1.0 * eyes, .4)), (1, 1, .9), 1.0))
    return o
def shelter(x, z):
    g = (.7, .85, .95)
    return [box(M(T(x, 3.0, z - 1.2), S(6.0, 4.4, .12)), g, .1, .02), box(M(T(x, 5.4, z - .3), S(6.6, .25, 2.4)), hexc('3a4a5a'), 0, .04),
            box(M(T(x - 3.0, 2.7, z - .3), S(.16, 5.4, .16)), hexc('3a4a5a')), box(M(T(x + 3.0, 2.7, z - .3), S(.16, 5.4, .16)), hexc('3a4a5a')),
            box(M(T(x, 1.45, z - .85), S(5.2, .18, .7)), hexc('8a5a3a'), 0, .04)]
HCOL = ('a85a48', '6b7a8f', 'a3866a', '7a6b8a', 'c08a5a', '5f7a6a', '9a6d7d')
def vtown(t, stop=False, cave=True, eyes=0.0, glow=0.0, sx=0.0):
    """green village street (pavement at z 0..3, road behind) in front of the hills"""
    o = ground(GR) + [box(M(T(0, .03, -4.5), S(220, .06, 6)), hexc('4a4a52'), 0, 0), box(M(T(0, .09, 0), S(220, .18, 3.2)), hexc('c8c4bc'), 0, 0)]
    for i, x in enumerate((-22, -15, -8, -1, 6, 13, 20)): o += house(x + sx, -12.5, 6.0, 5.6 + (i % 3) * .6, HCOL[i], lit=False)
    o += hills(cave, eyes, glow, t) + clouds(t, 40)
    if stop: o += shelter(0, 0.4) + stop_sign(3.9, 0.6)
    return o
def denv(): return env(DAY, fog_d=.0025, shadow_center=(0, 2, 0), shadow_size=30)
def tcam(x=0.0, z=4.0, dist=12.0, y=3.6, ty=6.2, fov=44, dx=0.0):
    """town camera looking slightly up so the hills sit behind the characters"""
    return cam((x + dx, y, z + dist), (x, ty, z - 10), fov)
def ienv(): return env(INDOOR, sun_col=(.66, .62, .58), amb_sky=(.62, .58, .55), amb_gnd=(.32, .28, .26), lights=[((0, 8, 6), (.9, .85, .8), 20), ((-6, 6, -4), (.8, .7, .5), 14)], shadow_center=(0, 2, -4), shadow_size=20)
def plates(x, z):
    return [cyl(M(T(x + .1 * math.sin(i * 2.3), 3.92 + i * .17, z), S(1.3, .14, 1.3)), WHITE if i % 2 else hexc('e8e0d0'), .05) for i in range(9)] + \
           [box(M(T(x + 1.8, 3.75, z), S(2.2, .1, 1.6)), hexc('9aa4b0'), .1, .02), ball(M(T(x + .35, 4.1 + 9 * .17, z + .3), S(.3, .12, .3)), hexc('8a5a2a'))]

# hillside: ground rises toward +x
SA = .26
def sy(x): return x * math.tan(SA)
def slope(t):
    o = [box(M(T(0, 0, 0), Rz(SA), T(0, -.5, 0), S(260, 1, 120)), hexc('76a852'), 0, 0)]
    for x, z, s in ((-9, -6, 1.1), (11, -8, 1.3), (20, -3, 1.0), (-16, -14, 1.4), (4, -16, 1.2)):
        o += shift(tree_pine(x, z, s, star=False), y=sy(x) - .3)
    rng = random.Random(3)
    for i in range(30):
        x = rng.uniform(-20, 24); z = rng.uniform(-10, 8)
        o.append(ball(M(T(x, sy(x) + .1, z), S(.5, .3, .5)), (1, 1, .9) if i % 3 else hexc('ffd23a'), .2))
    return o + clouds(t, 26)

# hilltop with the rock cave
def cave_top(t, glow=.3):
    o = ground(hexc('6aa852')) + [ball(M(T(0, 0, -10), S(20, 15, 13)), hexc('8a8a90')), ball(M(T(-7, 0, -8), S(8, 6, 7)), hexc('7a7a82'))]
    o += [ball(M(T(0, 2.6, -3.95), S(5.4, 6.4, 1.2)), (.03, .03, .04))]
    for i in range(5): o.append(ball(M(T(-1.2 + i * .6, 1.0 + (i % 2) * .8, -3.6), S(.35)), FCOL[i], glow))
    rng = random.Random(4)
    for i in range(18):
        x = rng.uniform(-16, 16); z = rng.uniform(-4, 8)
        o.append(ball(M(T(x, .1, z), S(.45, .28, .45)), (1, 1, .9) if i % 3 else hexc('ffd23a'), .2))
    return o + clouds(t, 26) + shift(ball_hills(), y=-30)
def ball_hills(): return [ball(M(T(-60, 0, -120), S(110, 60, 50)), hexc('74b05a')), ball(M(T(60, 0, -130), S(120, 64, 50)), hexc('6aa852'))]

# inside the cave
def wjar(m, col, glow=.85, s=1.0):
    """glass jar with a glowing word inside"""
    return [cyl(M(m, T(0, .6 * s, 0), S(.9 * s, 1.2 * s, .9 * s)), lerpv(col, (1, 1, 1), .3), glow * .7), ball(M(m, T(0, .55 * s, .2 * s), S(.5 * s)), col, glow),
            cyl(M(m, T(0, 1.27 * s, 0), S(.96 * s, .18 * s, .96 * s)), hexc('8a5a3a'))]
def jar_h(h, col=FCOL[2]): return wjar(M(h, T(0, -.9, .55)), col, 1.0, .9)
JX = [-10.5 + 1.5 * i for i in range(15)]; JY = [.9 + 1.6 * r for r in range(7)]
def jar_wall(t, jit=0.0):
    o = []
    for r, y in enumerate(JY):
        o.append(box(M(T(0, y - .12, -9.2), S(23, .2, 1.4)), hexc('5a4030'), 0, .02))
        for i, x in enumerate(JX):
            dx = jit * math.sin(t * 40 + i * 1.7 + r) * .12
            o += wjar(M(T(x + dx, y, -9.2), Rz(jit * .1 * math.sin(t * 33 + i + r * 2))), FCOL[(i * 3 + r) % 5], .75 + .2 * math.sin(t * 2 + i + r))
    for sgn in (-1, 1):
        for r, y in enumerate(JY):
            o.append(box(M(T(sgn * 11.2, y - .12, -2), S(1.4, .2, 15)), hexc('5a4030'), 0, .02))
            for j in range(9):
                o += wjar(M(T(sgn * 11.2, y, -8.0 + j * 1.6)), FCOL[(j + r * 2 + (sgn > 0)) % 5], .8)
    return o
def cave_room(t, jit=0.0):
    o = room(floor=hexc('4a4038'), wall=hexc('5a5048'), wall2=hexc('504840'), w=24, d=20, h=12)
    o += [box(M(T(0, 12.2, 0), S(24, .5, 20)), hexc('3e3630'), 0, 0)]
    for i in range(9): o.append(box(M(T(-9 + i * 2.3, 11.4, -4 + (i % 3) * 3), S(.5, 1.6 + (i % 2), .5)), hexc('4a4038'), 0, .2))
    return o + jar_wall(t, jit)
def cenv(k=1.0, extra=()):
    L = [((0, 7, -5), (1.0 * k, .85 * k, .6 * k), 20), ((-7, 4, -6), (.6 * k, .8 * k, 1.0 * k), 12), ((7, 4, -6), (1.0 * k, .6 * k, .9 * k), 12)] + list(extra)
    return env(INDOOR, sun_col=(.25, .24, .3), amb_sky=(.4, .38, .45), amb_gnd=(.22, .2, .2), lights=L, shadow_center=(0, 2, -4), shadow_size=20)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; t0 = d * .55; b = t >= t0
    items = vtown(t) + character(M(T(-1.8, 0, 1.4), Ry(.45)), folk(3), P_(mouth='open' if not b else 'smile', eyes='happy', larm=CUP, rarm=CUP, hyaw=-.2 if b else 0), t)
    c = tcam(-.3, 1.4, lerp(18, 16.5, ease(sg)), 3.6, 7.0, 44)
    ov = [tag('IN THIS TOWN...', 260, size=90, dark=True)] if sg < .3 else [st('EVERYTHING ECHOES', t, d * .3, size=80, y=260, bg=PURP)]
    if t < t0 + .3: ov.append(bub(c, head(-1.8, 1.4, extra=.6), 'HELLO!', 'say', 60, t, .1))
    ov += rings_ov(c, MOUTH, t, t0 - .2) + echo_ov(c, MOUTH, 'HELLO!', t, t0, size=100, end=(540, 420))
    if sg > .8: ov.append(tag('3 SECONDS LATER', 580, size=60))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600, flash=.3 if abs(t - t0) < .06 else 0)
def s_dad(t, d, G):
    sg = t / d; t0 = d * .42; t1 = d * .75
    if t < t1:
        b = t >= t0
        items = kitchen(t) + plates(-7.4, -8.0) + character(M(T(-4.6, 0, -5.2), Ry(.15)), DAD, P_(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide', larm=(.9, .7), rarm=(.9, .7), lean=-.05) if not b else P_(mouth='shock', eyes='wide', larm=(.5, .4), rarm=(.5, .4)), t)
        c = frame_cam([(-7.6, 0, -6.0), (-3.4, 0, -5.2)], (-.1, .12, 1), fov=42, margin=1.15, height=5.6)
        ov = [tag('DAD', 260, size=110)] if not b else []
        if not b: ov.append(bub(c, head(-4.6, -5.2, extra=.4), "I'LL DO IT LATER", 'say', 50, t, .15))
        ov += echo_ov(c, (0, 9, -40), "I'LL DO THE WASHING UP LATER!", t, t0, size=60, end=(540, 360))
        return dict(items=items, cam=c, env=ienv(), ov=ov, cap_y=1600, shake=.06 if b and t < t0 + .4 else 0)
    items = kitchen(t) + character(M(T(-4.6, 0, -4.6)), MUM, P_(mouth='flat', eyes='tired', larm=(.35, .75), rarm=(.35, .75), lean=-.05, hpitch=.08), t)
    c = frame_cam([(-6.2, 0, -4.6), (-3.0, 0, -4.6)], (0, .12, 1), fov=40, margin=1.25, height=5.2)
    return dict(items=items, cam=c, env=ienv(), ov=[st('MUM HEARD.', t, t1, size=110, y=330, bg=RED)], cap_y=1600, vig=.25)
def s_nan(t, d, G):
    sg = t / d; t0 = d * .62; b = t >= t0
    items = vtown(t, stop=True)
    items += character(M(T(-1.3, 0, 1.2), Ry(.55)), NAN, P_(mouth='open' if not b else 'shock', eyes='look' if not b else 'wide', lean=.15 if not b else -.05, hyaw=.3 if not b else 0, larm=(.6, .2), rarm=(1.4, .3) if not b else (.6, .3)), t)
    items += character(M(T(1.3, 0, 1.2), Ry(-.45)), GOSS, P_(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide', hyaw=-.2), t)
    if not b: items += character(M(T(5.6, 0, 2.2), Ry(-.4)), PAT, P_(mouth='flat', eyes='open'), t)
    else:
        k = eout(clamp((t - t0) / .5))
        items += character(M(T(5.6, 0, 2.2), Ry(-.4)), PATB, P_(mouth='shock', eyes='wide', larm=(2.8, .25), rarm=(2.8, .25)), t)
        items += [ball(M(T(5.6 + .4 * k, 4.9 + 2.4 * k, 2.2), Rz(.6 * k), S(1.6, .9, 1.5)), hexc('ffd23a'))]
    c = frame_cam([(-2.4, 0, 1.2), (6.4, 0, 2.2)], (0, .08, 1), fov=40, margin=1.0, height=6.0)
    ov = [tag('NAN, AT THE BUS STOP', 260, size=74)] if not b else []
    if .15 < sg < .62: ov.append(bub(c, head(-.6, 1.2, .92, extra=.3), 'psst... pat wears a wig', 'say', 32, t, d * .15))
    ov += rings_ov(c, MOUTH, t, t0 - .2) + echo_ov(c, MOUTH, 'PAT WEARS A WIG!', t, t0, size=96, end=(540, 330), bg=RED)
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600, shake=.1 if b and t < t0 + .5 else 0, flash=.3 if abs(t - t0) < .06 else 0)
def s_hale(t, d, G):
    sg = t / d; t0 = d * .42; b = t >= t0
    ears = dict(larm=(2.5, -.25), rarm=(2.5, -.25))
    items = classroom(t) + kids(t, leo=ears if b else dict(mouth='flat'), others=(lambda k: ears) if b else (lambda k: dict(mouth='flat')))
    items += character(M(T(0, 0, -8.0)), HALE, P_(mouth='open', talk=.6, eyes='open', rarm=(1.6, .3)) if not b else P_(mouth='flat', eyes='tired', larm=(.3, .1), rarm=(.3, .1)), t)
    c = cam((.6, 7.4, 7.0), (0, 4.6, -8.0), 40)
    ov = [(clock_img('MONDAY' if not b else 'FRIDAY'), 540, 300, 1.0, pop(t, 0 if not b else t0))]
    if not b: ov.append(bub(c, head(0, -8.0, 1.1, extra=.4), 'QUIET PLEASE.', 'say', 52, t, .15))
    else:
        for j in range(6):
            tj = t0 + .1 + j * .45
            ov += echo_ov(c, (0, 10, -40), 'QUIET PLEASE...', t, tj, dur=.5, end=(lerp(300, 780, (j * .37) % 1), 470 + 70 * (j % 3)), size=56, rot=(-5, 4, -2)[j % 3], ghosts=False, a=1.0 if j > 2 else .55)
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .45
    items = vtown(t) + character(M(T(0, 0, 2.2), Ry(.1)), ESME, P_(mouth='smile' if not b else 'open', eyes='happy' if not b else 'open', larm=CUP if b else (.1, .05), rarm=CUP if b else (.1, .05)), t)
    c = tcam(0, 2.2, 11.0, 2.8, 6.0, 42)
    ov = [tag('ESME, 10', 260, size=110)]
    if .45 < sg < .8: ov.append(bub(c, head(0, 2.2, .8, extra=.5), 'HELLO?', 'say', 56, t, d * .47))
    if sg > .8: ov += [st('NO ECHO. EVER.', t, d * .8, size=86, y=430, bg=NAVY)]
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600)
def s_town(t, d, G):
    sg = t / d
    items = vtown(t)
    for i, (x, z, yw) in enumerate(((-4.6, -.4, .5), (-2.0, -1.0, .2), (1.4, -1.0, -.2), (4.2, -.4, -.5))):
        items += character(M(T(x, 0, z), Ry(yw)), folk(20 + i), P_(mouth='open' if (int(t * 3) + i) % 2 else 'flat', eyes='look', lean=.1, hyaw=(-.4 if i % 2 else .4)), t)
    items += character(M(T(.6, 0, 3.2), Ry(-.1)), ESME, P_(mouth='sad', eyes='tired', hpitch=.15), t)
    c = frame_cam([(-5.4, 0, -.6), (5.0, 0, -.6), (.6, 0, 3.2)], (0, .1, 1), fov=40, margin=.98, height=5.6)
    ov = [st("THE HILLS DON'T LIKE HER", t, d * .3, size=64, y=300, bg=PURP)] if sg > .3 else [tag('THE WHOLE TOWN', 300, size=90)]
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600)
def s_shy(t, d, G):
    sg = t / d
    items = vtown(t) + character(M(T(-1.3, 0, 2.0), Ry(.35)), MUM, P_(mouth='smile', eyes='happy', rarm=(.5, .2), hyaw=.15), t)
    items += character(M(T(1.4, 0, 2.6), Ry(-.3)), ESME, P_(mouth='flat', eyes='look', hyaw=-.3), t)
    c = frame_cam([(-2.4, 0, 2.0), (2.4, 0, 2.6)], (0, .06, 1), fov=40, margin=1.15, height=5.4, lift=.4)
    return dict(items=items, cam=c, env=denv(), ov=[tag("MUM: \"THEY'RE JUST SHY\"", 270, size=66)], cap_y=1600)
def s_climb(t, d, G):
    sg = t / d; x = lerp(-1.0, 2.2, sg)
    items = slope(t) + character(M(T(x, sy(x), 1.0), Ry(.95)), ESME, P_(mouth='flat' if sg < .5 else 'open', eyes='open', walk=1.0, lean=.12, larm=(.3, .1), rarm=(.3, .1)), t)
    c = cam((x + 6.0, sy(x) + 4.0, 11.0), (x + .5, sy(x) + 3.0, 0.5), 40)
    ov = [tag('BUT ONE DAY...', 260, size=96, dark=True)] if sg < .4 else [st('THE BIG HILL', t, d * .4, size=100, y=280, bg=GREEN)]
    if sg > .65: ov.append(tag('TO FIND OUT WHY', 430, size=70))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600)
def s_cave(t, d, G):
    sg = t / d
    items = cave_top(t, .3 + .5 * sg) + character(M(T(-4.2, 0, 2.6), Ry(.7)), ESME, P_(mouth='open', eyes='wide', hyaw=.5, larm=(.4, .3), rarm=(.4, .3)), t)
    c = cam((-2.8, 3.6, 17.0), (-2.6, 4.2, -3.0), lerp(42, 40, ease(sg)))
    return dict(items=items, cam=c, env=denv(), ov=[st('A CAVE', t, .1, size=120, y=300, bg=NAVY)], cap_y=1600)
def s_jars(t, d, G):
    sg = t / d
    items = cave_room(t) + character(M(T(0, 0, 1.0)), ESME, P_(mouth='open', eyes='wide', hpitch=-.35 * ease(clamp(sg * 2)), larm=(.2, .2), rarm=(.2, .2)), t)
    c = cam((0, 2.6, 13.0), (0, lerp(5.0, 6.4, ease(sg)), -9), 50)
    ov = [tag('JARS', 260, size=120)] if sg < .35 else [st('THOUSANDS OF THEM', t, d * .35, size=80, y=270, bg=PURP)]
    if sg > .7: ov.append(tag('TO THE CEILING', 420, size=70))
    return dict(items=items, cam=c, env=cenv(), ov=ov, cap_y=1600)
WORDS = [(-3.0, 3, 'PLEASE', .22), (3.0, 3, 'SORRY', .36), (0.0, 2, 'THANK YOU NAN', .5), (-.0, 4, 'HAPPY BIRTHDAY GRANDAD', .7)]
def s_words(t, d, G):
    sg = t / d
    items = cave_room(t) + character(M(T(0, 0, -4.4), Ry(.15)), ESME, P_(mouth='smile' if sg > .6 else 'open', eyes='happy' if sg > .6 else 'wide', hyaw=.3, rarm=(.9, .3)), t)
    c = cam((0.4, 4.4, 6.5), (0, 5.2, -9.2), 50)
    ov = [tag("EVERY WORD I'VE EVER SAID", 250, size=56)]
    for x, r, w, f in WORDS:
        if sg > f:
            sx, sy_ = scr(c, (x, JY[r] + 1.7, -8.6), lo=(260, 120), hi=(820, 1750))
            ov.append((ui.label_tag(w, bg=(255, 250, 225), fg=(40, 30, 20), size=50 if len(w) < 14 else 42), sx, sy_, 1.0, pop(t, d * f)))
    return dict(items=items, cam=c, env=cenv(extra=[((0, 5, -1.5), (1.0, .9, .75), 9)]), ov=ov, cap_y=1640)
def s_keep(t, d, G):
    sg = t / d
    items = cave_room(t) + character(M(T(0, 0, 0)), ESME, P_(mouth='smile', eyes='open', rarm=(1.3, .15), larm=(1.3, -.15), rprop=jar_h, hpitch=.12), t)
    c = frame_cam([(-1.5, 0, 0), (1.5, 0, 0)], (0, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.2, height=4.2)
    ov = [tag('THE HILL KEPT THEM', 260, size=80)] + ([st('ALL OF THEM', t, d * .55, size=100, y=400, bg=GOLD)] if sg > .55 else [])
    return dict(items=items, cam=c, env=cenv(extra=[((0, 3.5, 1.5), (1.2, 1.0, .5), 6)]), ov=ov, cap_y=1600)
def s_rumble(t, d, G):
    sg = t / d; j = .4 + .6 * sg
    items = cave_room(t, jit=j) + character(M(T(0, 0, 1.0)), ESME, P_(mouth='shock', eyes='wide', larm=(.9, .6), rarm=(.9, .6), hpitch=-.2), t)
    rng = random.Random(int(t * 12))
    items += [box(M(T(rng.uniform(-8, 8), rng.uniform(1, 11), rng.uniform(-6, 4)), S(.12)), hexc('8a7a6a')) for _ in range(30)]
    c = cam((0, 3.0, 12.0), (0, 5.0, -9), 48)
    return dict(items=items, cam=c, env=cenv(k=.8 + .3 * math.sin(t * 30)), ov=[st('RUMBLE', t, .05, size=130, y=300, bg=RED, rot=-6 + 4 * math.sin(t * 20))], cap_y=1600, shake=.08 + .1 * sg, vig=.35)
def orbs(t, t0, n=70, src=MOUTH, sp=26.0):
    o = []
    if t < t0: return o
    rng = random.Random(9)
    for i in range(n):
        dl = rng.uniform(0, .9); k = t - t0 - dl
        if k <= 0: continue
        a = rng.uniform(.3, math.pi - .3); dz = rng.uniform(.4, 1.0)
        v = (math.cos(a) * rng.uniform(.6, 1.3), math.sin(a) * rng.uniform(.3, .9), dz)
        p = (src[0] + v[0] * sp * k, src[1] + v[1] * sp * k * .7, src[2] + v[2] * sp * k * 1.5)
        o.append(ball(M(T(*p), S(rng.uniform(1.2, 2.2))), FCOL[i % 5], 1.0))
    return o
def s_send(t, d, G):
    sg = t / d; t0 = d * .3
    items = vtown(t, glow=clamp((t - t0 + .3) * 2)) + orbs(t, t0)
    c = cam((0, 3.2, 22.0), (0, 14.0, -40), 46)
    ov = rings_ov(c, MOUTH, t, t0 - .1, n=4, rmax=420)
    WS = ['THANK YOU', 'PLEASE', 'SORRY', 'MORNING!', 'LOVE YOU MUM']
    for j in range(5): ov += echo_ov(c, MOUTH, WS[j], t, t0 + .15 + j * .22, dur=.6, end=(lerp(260, 820, (j * .41 + .1) % 1), 300 + 95 * j), size=62, bg=[TEAL, PURP, BLUE, GOLD, RED][j], rot=(-6, 5, -3, 6, -4)[j], ghosts=False)
    if sg > .75: ov.append(st('AT ONCE', t, d * .75, size=110, y=820, bg=RED))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600, shake=.12 if t > t0 else .03, flash=.5 if abs(t - t0) < .07 else 0)
CROWD = [(-4.4, -1.2, folk(30)), (-1.5, -1.6, folk(31)), (1.5, -1.6, folk(32)), (4.4, -1.2, folk(33)), (-2.9, 1.6, MUM), (0.0, 1.9, None), (2.9, 1.6, DAD)]
def town_crowd(t, look=-.45, mood='open', eyes='wide', arms=(.3, .2), esme=True):
    o = []
    for i, (x, z, sty) in enumerate(CROWD):
        if sty is None:
            if esme: o += character(M(T(x, 0, z + .6)), ESME, P_(mouth='smile', eyes='happy', hpitch=look), t)
            continue
        o += character(M(T(x, 0, z), Ry(-.05 * x)), sty, P_(mouth=mood, eyes=eyes, hpitch=look, larm=arms, rarm=arms), t)
    return o
WS2 = ['THANK YOU', 'PLEASE', 'SORRY', 'THANK YOU NAN', 'NIGHT NIGHT', 'HAPPY BIRTHDAY GRANDAD', 'THANK YOU MR HALE', 'CAN I HAVE A DOG', 'THANK YOU', 'LOVE YOU DAD']
def s_ten(t, d, G):
    sg = t / d
    items = vtown(t, glow=1.0) + town_crowd(t, arms=(.6, .5)) + orbs(t, -1.5)
    c = frame_cam([(-5.4, 0, -1.4), (5.4, 0, -1.4), (0, 0, 2.5)], (0, .02, 1), fov=46, margin=1.05, height=10.0, lift=2.0)
    ov = []
    for j, w in enumerate(WS2):
        tj = j * d / 11
        if t >= tj: ov += echo_ov(c, MOUTH, w, t, tj, dur=.55, end=(lerp(250, 830, (j * .37 + .2) % 1), 230 + 75 * (j % 6)), size=50 + 8 * (j % 3), bg=[TEAL, PURP, BLUE, GOLD, RED, GREEN][j % 6], rot=(-6, 5, -3, 6, -4)[j % 5], ghosts=False)
    if sg > .7: ov.append(st('LOUDER THAN THUNDER', t, d * .7, size=74, y=720, bg=NAVY))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1640, shake=.1)
def s_listen(t, d, G):
    sg = t / d; b = sg > .5
    items = vtown(t, glow=.6) + town_crowd(t, look=-.3, mood='open' if not b else 'smile', eyes='wide' if not b else 'happy', arms=(.1, .05))
    c = frame_cam([(-5.4, 0, -1.4), (5.4, 0, -1.4), (0, 0, 2.5)], (0, .06, 1), fov=lerp(44, 41, ease(sg)), margin=1.05, height=7.0, lift=.8)
    ov = [(stamp_c('THANK YOU', TEAL, 100, -3), 540 + 40 * math.sin(t * .9), 300 + 15 * math.sin(t * 1.3), .9, 1.0 + .03 * math.sin(t * 2))]
    ov += [(stamp_c('THANK YOU', TEAL, 64, 5), 260, 470, .6, 1.0), (stamp_c('THANK YOU', TEAL, 64, -6), 820, 520, .6, 1.0)]
    if b: ov.append(tag('THE WHOLE TOWN STOPS', 650, size=60))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1640)
def s_cry(t, d, G):
    sg = t / d
    items = vtown(t, glow=.5) + character(M(T(0, 0, 2.0)), crying(NAN, t), P_(mouth='sad', eyes='closed' if sg > .3 else 'tired', larm=(1.3, -.2), rarm=(.2, .1), hpitch=-.1), t)
    c = frame_cam([(-1.4, 0, 2.0), (1.4, 0, 2.0)], (0, .05, 1), fov=lerp(36, 33, ease(sg)), margin=1.15, height=4.8, lift=.6)
    ov = [(stamp_c('THANK YOU NAN', PINK, 80, -3), 540, 330, 1.0, pop(t, .05))]
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1640, vig=.25)
def s_gd(t, d, G):
    sg = t / d; t0 = d * .05
    items = vtown(t, glow=.5) + character(M(T(0, 0, 2.0)), GRANDAD, P_(mouth='grin', eyes='happy', larm=(2.4, .4) if sg > .45 else (.3, .1), rarm=(2.4, .4) if sg > .45 else (.3, .1)), t)
    c = frame_cam([(-1.6, 0, 2.0), (1.6, 0, 2.0)], (0, .05, 1), fov=38, margin=1.2, height=5.4, lift=.6)
    ov = echo_ov(c, MOUTH, 'HAPPY BIRTHDAY GRANDAD', t, t0, size=60, end=(540, 300), bg=GOLD)
    if sg > .5: ov.append(st('NOT HIS BIRTHDAY', t, d * .5, size=80, y=460, bg=RED))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600)
def s_soup(t, d, G):
    sg = t / d; t0 = d * .35; b = t >= t0
    items = vtown(t, glow=.5) + character(M(T(.8, 0, 2.0), Ry(-.15)), HALE, P_(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide', larm=(.3, .1), rarm=(.3, .1) if not b else (1.6, .4)), t)
    items += character(M(T(-2.4, 0, 2.6), Ry(.8)), folk(31), P_(mouth='flat' if not b else 'grin', eyes='look', lean=.2 if b else 0, hyaw=.2), t)
    c = frame_cam([(-3.2, 0, 2.6), (2.2, 0, 2.0)], (0, .06, 1), fov=40, margin=1.15, height=6.0, lift=.4)
    ov = [tag('ALSO...', 260, size=100, dark=True)] + echo_ov(c, MOUTH, 'MR HALE SMELLS LIKE SOUP', t, t0, size=66, end=(540, 420), bg=GOLD)
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600, shake=.08 if b and t < t0 + .4 else 0)
def s_careful(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = vtown(t) + character(M(T(0, 0, 2.2), Ry(.05)), ESME, P_(mouth='smile', eyes='happy', rarm=(.4, .2), larm=(.4, .2), hyaw=.1), t)
        c = tcam(0, 2.2, 9.0, 2.8, 5.4, 40)
        return dict(items=items, cam=c, env=denv(), ov=[st('BE CAREFUL WHAT YOU SAY', t, .1, size=66, y=280, bg=NAVY)], cap_y=1600)
    blink = 0.15 if (t % 1.6) < .12 else 1.0
    items = vtown(t, eyes=blink * ease(clamp((sg - .5) * 5)))
    c = cam((0, 13.0, 2.0), MOUTH, lerp(30, 20, ease((sg - .5) * 2)))
    return dict(items=items, cam=c, env=denv(), ov=[st('THE HILLS ARE LISTENING', t, d * .5, size=70, y=300, bg=PURP)], cap_y=1600, vig=.3)
def s_q(t, d, G):
    sg = t / d; t0 = d * .42
    items = vtown(t, eyes=1.0 if (t % 1.7) > .12 else .15) + character(M(T(0, 0, 2.2), Ry(.05)), ESME, P_(mouth='open' if sg < .45 else 'smile', eyes='happy', larm=CUP if sg < .45 else (.1, .05), rarm=CUP if sg < .45 else (.1, .05)), t)
    c = tcam(0, 2.2, 13.0, 3.0, 7.0, 44)
    ov = [st('WHAT WOULD YOUR', t, .05, size=80, y=250, bg=NAVY), st('ECHO SAY?', t, .2, size=100, y=370, bg=TEAL, rot=3)]
    ov += rings_ov(c, MOUTH, t, t0 - .2) + echo_ov(c, MOUTH, 'IN THIS TOWN...', t, t0, size=100, end=(540, 560), bg=PURP)
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, everything you say comes back. [flat] As an echo. Three seconds later.", fn=s_hook, music=.9, pad=.40, sfx=P((.02, 'boom', .4), (.53, 'whoosh', .5), (.56, 'pop', .35))),
    dict(say="[n] Dad said, I'll do the washing up later. [flat] The hills said it back. [flat] Mum heard.", fn=s_dad, music=1.0, pad=.35, sfx=P((.42, 'whoosh', .5), (.75, 'thud', .4))),
    dict(say="[n] Nan whispered at the bus stop, [whisper] Pat wears a wig. [flat] The hills shouted it.", fn=s_nan, music=1.0, pad=.40, sfx=P((.6, 'whoosh', .5), (.63, 'boom', .35), (.7, 'pop', .4))),
    dict(say="[n] Mr Hale said quiet please. [flat] On Monday. [flat] It's Friday. It's still going.", fn=s_hale, music=1.0, pad=.40, sfx=lambda d, v: [(d * .42 + .1 + .45 * j, 'whoosh', .25) for j in range(5)]),
    dict(say="[n] Me? I'm Esme. I'm ten. [flat] My echo has never come back. Not once.", fn=s_me, music=.8, pad=.45, sfx=P((.8, 'sad_trombone', .25),)),
    dict(say="[flat] The whole town thinks the hills don't like me.", fn=s_town, music=.8, pad=.40, sfx=P((.3, 'pop', .35),)),
    dict(say="[n] Mum says they're just shy.", fn=s_shy, music=.8, pad=.35, sfx=P()),
    dict(say="[n] But one day, I climb the big hill. [n] To find out why.", fn=s_climb, music=.9, pad=.35, sfx=P((.4, 'ding', .3),)),
    dict(say="[n] At the top, there's a cave.", fn=s_cave, music=.7, pad=.45, sfx=P((.05, 'riser', .3),)),
    dict(say="[n] Inside, there are jars. [flat] Thousands of them. Stacked to the ceiling.", fn=s_jars, music=.8, pad=.35, sfx=P((.35, 'ding', .35),)),
    dict(say="[n] Every word I've ever said. [n] Please. Sorry. Thank you, Nan. [sad] Happy birthday, Grandad.", fn=s_words, music=.7, pad=.45, sfx=P((.22, 'pop', .3), (.36, 'pop', .3), (.5, 'pop', .3), (.7, 'pop', .3))),
    dict(say="[n] The hill has been keeping them. [flat] All of them.", fn=s_keep, music=.6, pad=.45, sfx=P((.55, 'ding', .3),)),
    dict(say="[drama] Then the cave starts to rumble.", fn=s_rumble, music=.4, pad=.45, sfx=P((.02, 'thud', .5), (.3, 'riser', .4))),
    dict(say="[drama] And the hill sends them all back. At once.", fn=s_send, music=1.1, pad=.40, sfx=P((.3, 'boom', .6), (.32, 'whoosh', .5), (.75, 'boom', .4))),
    dict(say="[drama] Ten years of words. Over the whole town. [drama] Louder than thunder.", fn=s_ten, music=1.15, pad=.40, sfx=P((.02, 'whoosh', .4), (.3, 'whoosh', .4), (.6, 'whoosh', .4), (.7, 'boom', .5))),
    dict(say="[n] Every thank you I've ever said. [flat] The whole town stops. And listens.", fn=s_listen, music=.6, pad=.45, sfx=P((.05, 'ding', .25),)),
    dict(say="[sad] Nan cries.", fn=s_cry, music=.6, pad=.70, sfx=P()),
    dict(say="[n] Grandad hears happy birthday again. [flat] It's not even his birthday.", fn=s_gd, music=1.0, pad=.40, sfx=P((.03, 'whoosh', .4), (.5, 'ding', .3))),
    dict(say="[flat] Also. Mr Hale smells like soup.", fn=s_soup, music=1.0, pad=.45, sfx=P((.33, 'whoosh', .45), (.36, 'scratch', .4))),
    dict(say="[n] So be careful what you say. [flat] The hills are listening.", fn=s_careful, music=.9, pad=.45, sfx=P((.5, 'huss', .3),)),
    dict(say="[q] What would your echo say? [n] In this town...", fn=s_q, music=1.0, pad=.80, sfx=P((.53, 'whoosh', .45),)),
]
