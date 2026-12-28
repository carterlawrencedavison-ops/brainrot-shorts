"""Short 190 — 'In this town, the moon doesn't float. Somebody has to hold it up. Every night.' Dad held it in 2019, sneezed, and it landed in the duck pond; Nan holds it on a stick so she can knit at the same time; Mr Hale held it too low and the tide came in, through the school. Ollie (10) is scared of heights: he can't even go on the top bunk. Then the rota comes out: New Year's Eve, Ollie. There's a ladder at the end of the high street that goes all the way up; the whole town comes to watch, the mayor's brought a deckchair. Halfway up he looks down and freezes. No moon, ten minutes to midnight: nobody can see the clock and the fireworks don't know where the sky is. Then Grandad climbs up next to him (he held it for forty years): don't look down, look at the moon. So Ollie climbs and holds it up, and it's light, like a balloon. At midnight the fireworks go off, underneath him. Turns out he's not scared of heights, just of looking down. 'Would you hold the moon? Or would you sneeze?' ~75s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, bedroom
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk
from v85 import nightenv
from v94 import house
from v109 import MAYOR
from v132 import street as street132, fz
from v145 import fc
from v156 import deckchair
from v166 import school
from v169 import town, burst, crowd
from v180 import clock_img
from v183 import needles
from v186 import park, ducky

OUTFILE = 'Short 190 - Hold The Moon.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1900; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'twenty nineteen.': '2019.', "I'm ten.": "I'm 10.", 'forty years.': '40 years.', 'Ten minutes': '10 minutes'}
HIGHLIGHT = ['moon', 'hold', 'sneezed', 'pond', 'stick', 'knit', 'low', 'tide', 'school', 'ollie', '10', 'heights', 'bunk', 'rota', 'eve', 'ladder', 'up',
             'watch', 'deckchair', 'freeze', 'midnight', 'clock', 'fireworks', 'sky', 'grandad', '40', 'down', 'light', 'balloon', 'underneath', 'sneeze', '2019']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, hat=('beanie', hexc('2f5fa0'), WHITE))
OLLIE = dict(skin=SKIN, shirt=hexc('3a6fd8'), sleeve=hexc('3a6fd8'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), shoes=hexc('d42a2a'), hair=(hexc('c8642a'), 'flat'),
             hat=('beanie', hexc('d42a2a'), WHITE), scale=.8, seed=1901)
HOLDER = folk(4, shirt=hexc('6b7a8f'), sleeve=hexc('6b7a8f'), hat=('beanie', hexc('2e9a4a')))
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120); NAVY = (30, 40, 90)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
UP = dict(larm=(2.9, .2), rarm=(2.9, .2))          # both hands straight up
CLIMB = dict(larm=(2.7, .25), rarm=(2.7, .25))     # hands on the rung above
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
FCOL = [(1, .3, .3), (.3, 1, .4), (1, .85, .2), (.4, .6, 1), (1, .4, 1)]

# ---------- lighting ----------
def menv(c=None, k=1.0, extra=(), dark=False):
    """night with an optional moon light at c"""
    e = nightenv(); L = list(e['lights']) + list(extra)
    if c is not None: L.append((c, (1.6 * k, 1.5 * k, 1.15 * k), 30))
    if dark: return env(e, lights=L, sun_col=(.25, .26, .4), amb_sky=(.22, .22, .34), amb_gnd=(.1, .1, .16))
    return env(e, lights=L, sun_col=(.62, .62, .8), amb_sky=(.5, .5, .64))
def kenv(): return env(INDOOR, sun_col=(.6, .6, .72), amb_sky=(.56, .56, .7), amb_gnd=(.3, .28, .3), lights=[((0, 7, 8), (.9, .85, .8), 18), ((5, 6.5, -8), (.6, .7, 1.1), 14)], shadow_center=(0, 2, 0), shadow_size=20)

# ---------- builders ----------
def moon(m, s=3.0, glow=.85):
    """big pale moon ball (diameter s) with grey crater discs on the front"""
    o = [ball(M(m, S(s)), (1.0, .97, .82), glow)]
    for (dx, dy, r) in ((-.25, .2, .22), (.22, .28, .14), (.12, -.25, .2), (-.3, -.22, .11), (.35, -.02, .1), (-.05, .02, .09)):
        dz = math.sqrt(max(.02, 1 - (2 * dx) ** 2 - (2 * dy) ** 2)) * .5 * s
        o.append(ball(M(m, T(dx * s, dy * s, dz - .05 * s), S(r * s, r * s, .1 * s)), (.78, .76, .7), glow * .55))
    return o
def halo(c, s): return []
def tladder(x, z, h, w=4.4, step=1.0, col='c89a50'):
    """tall straight ladder, rungs at y = .5 + k*step, rails at x +- w/2"""
    c = hexc(col)
    o = [box(M(T(x + q * w / 2, h / 2, z), S(.28, h, .28)), c, 0, .03) for q in (-1, 1)]
    return o + [box(M(T(x, .5 + k * step, z), S(w, .16, .2)), c, 0, .02) for k in range(int((h - .5) / step) + 1)]
def RUNG(k): return .5 + k + .08
def bunk(x, z):
    w = hexc('8a5a3a'); o = [box(M(T(x + q * 3.2, 4.0, z + r * 1.8), S(.35, 8.0, .35)), w, 0, .03) for q in (-1, 1) for r in (-1, 1)]
    for y, c in ((1.2, '2f6fd0'), (5.4, 'e85d5d')):
        o += [box(M(T(x, y - .3, z), S(6.8, .4, 3.8)), w, 0, .05), box(M(T(x, y + .1, z), S(6.4, .5, 3.4)), hexc(c), 0, .2), box(M(T(x - 2.4, y + .5, z), S(1.4, .4, 2.4)), WHITE, 0, .2)]
    o += [box(M(T(x, 6.4, z + 1.8), S(6.8, .25, .2)), w, 0, .02)]
    o += [box(M(T(x + 2.6 + .0, .5 + k * 1.3, z + 2.1), S(1.4, .14, .14)), w) for k in range(5)] + [box(M(T(x + 2.6 + q * .7, 3.2, z + 2.1), S(.14, 6.4, .14)), w) for q in (-1, 1)]
    return o
def pole_moon(base, top, s=2.8):
    """moon on a long stick from base (x,y,z) to top"""
    bx, by, bz = base; tx, ty, tz = top
    return [cyl(M(T((bx + tx) / 2, (by + ty) / 2, (bz + tz) / 2), S(.14, ty - by, .14)), hexc('8a5a3a'))] + moon(M(T(tx, ty + s * .45, tz)), s)
def water(y, cx=0.0, cz=0.0, w=60, d=40, t=0.0):
    o = [box(M(T(cx, y / 2, cz), S(w, y, d)), (.2, .45, .85), .25, 0)]
    r = random.Random(3)
    return o + [box(M(T(cx + r.uniform(-12, 12) + .3 * math.sin(t * 2 + i), y + .02, cz + r.uniform(-6, 10)), S(r.uniform(.8, 2), .04, .12)), (.8, .9, 1), .5, 0) for i in range(16)]
def armchair(m, col='8a3a5a'):
    c = hexc(col); return [box(M(m, T(0, .7, 0), S(3.0, 1.4, 2.6)), c, 0, .2), box(M(m, T(0, 2.2, -1.1), S(3.0, 2.8, .6)), c, 0, .2)] + [box(M(m, T(q * 1.35, 1.7, 0), S(.5, .9, 2.6)), c, 0, .15) for q in (-1, 1)]
def hst(t, n=8):
    """the high street at night with the ladder base at (0, 0, 0)"""
    return street132(t, True, n=n) + stars(200, 200, t=t)
def sky(t): return stars(320, 160, t=t)
def below(t, y0=0.0):
    """the town far below: rows of lit house windows and streetlights"""
    o = ground(hexc('dde4ee'), y=y0)
    r = random.Random(9)
    for i in range(40):
        x, z = r.uniform(-60, 60), r.uniform(-70, 20)
        if abs(x) < 4 and abs(z) < 4: continue
        o += [box(M(T(x, y0 + 2.5, z), S(5, 5, 4)), hexc(('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[i % 4]), 0, .02), box(M(T(x, y0 + 3, z + 2.05), S(3, 1.2, .1)), (1, .85, .5), .9, 0)]
    return o
def side_rocket(t, t0, y=7.0, z=-2.0, col=(1, .8, .2)):
    """firework flying sideways across the square"""
    a = t - t0
    if a < 0: return [], []
    x = -10 + 6.5 * a
    o = [box(M(T(x, y + .4 * math.sin(a * 3), z), Rz(-math.pi / 2), S(.3, 1.1, .3)), (1, .9, .6), 1.0, 0)]
    o += [box(M(T(x - .7 - .55 * j, y + .4 * math.sin((a - .03 * j) * 3), z), S(.22 - .03 * j)), (1, .6 + .06 * j, .2), 1.0, 0) for j in range(6)]
    return o, [((x, y, z), (2, 1.5, .8), 12)]

@functools.lru_cache(maxsize=2)
def rota_img():
    W, H = 760, 470; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 30, fill=(252, 248, 236, 245), outline=(30, 40, 90, 255), width=8)
    d.rounded_rectangle((0, 0, W - 1, 100), 30, fill=(30, 40, 90, 255)); d.rectangle((0, 60, W - 1, 100), fill=(30, 40, 90, 255))
    d.text((W / 2, 52), 'MOON ROTA', font=ui.font(64), fill=(255, 225, 120), anchor='mm')
    rows = (('DEC 29', 'NAN'), ('DEC 30', 'MR HALE'), ('DEC 31', 'OLLIE'))
    for i, (a, b) in enumerate(rows):
        y = 130 + i * 110; hi = b == 'OLLIE'
        if hi: d.rounded_rectangle((20, y - 6, W - 21, y + 96), 20, fill=(212, 42, 42, 255))
        fg = (255, 255, 255) if hi else (30, 30, 40)
        d.text((50, y + 45), a, font=ui.font(56), fill=fg, anchor='lm'); d.text((W - 50, y + 45), b, font=ui.font(64 if hi else 56), fill=fg, anchor='rm')
    return im

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; H = 14
    items = town(t) + tladder(3.0, -1.0, H) + character(M(T(3.0, RUNG(13), -.6)), HOLDER, P_(**UP, mouth='flat', eyes='open', hpitch=-.15), t)
    mc = (3.0, RUNG(13) + 7.7, -.6)
    items += moon(M(T(*mc)), 3.8)
    ey = lerp(8, 11, ease(sg))
    return dict(items=items, cam=cam((lerp(-1, 1, sg), ey, lerp(36, 23, ease(sg))), (2.7, lerp(12.5, 16.5, ease(sg)), -1), 44), env=menv(mc, 1.2), ov=[st('SOMEBODY HOLDS THE MOON', t, .05, size=76, y=320, bg=NAVY)], cap_y=1620, flash=.4 if sg < .05 else 0)
def s_dad(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        snz = sg > .3
        items = town(t) + tladder(0, -1.0, 8) + character(M(T(0, RUNG(6), -.6)), DAD0, P_(**UP, mouth='open' if snz else 'flat', eyes='closed' if snz else 'tired', hpitch=-.35 if snz else .1), t)
        mc = (0, RUNG(6) + 7.4 + (lerp(0, 1.5, (sg - .3) / .2) if snz else 0), -.6 + (lerp(0, 3, (sg - .3) / .2) if snz else 0))
        items += moon(M(T(*mc)), 3.0)
        if snz: items += [ball(M(T(.3 * q, RUNG(6) + 4.3 + .3 * q, .4 + .5 * q), S(.3 + .15 * q)), (.75, .75, .8), .2) for q in range(4)]
        return dict(items=items, cam=frame_cam([(0, RUNG(6), -.6)], (0, -.05, 1), fov=40, margin=1.25, height=12.0), env=menv(mc), ov=[tag('DAD: 2019', 300, size=96)] + ([st('ACHOO', t, d * .3, size=120, y=450, bg=RED)] if snz else []), cap_y=1620, shake=.08 if .3 < sg < .38 else 0)
    k = (sg - .5) / .5; mc = (0, .9, 7.5)
    items = park(t, 8.0) + moon(M(T(*mc)), 3.2) + [cyl(M(T(0, .1, 7.5), S(4.6 + .8 * math.sin(t * 3), .04, 4.6 + .8 * math.sin(t * 3))), (.7, .85, 1), .5)]
    for i, (x, z, yw) in enumerate(((-3.4, 8.6, .9), (3.2, 8.2, -.9), (-2.0, 10.6, .4), (2.4, 10.4, -.5))): items += ducky(x, z, t + i, .9, yw)
    return dict(items=items, cam=cam((0, 4.8, 21), (0, 1.6, 7.5), 40), env=menv((0, 3, 9), 1.0), ov=[st('IN THE DUCK POND', t, d * .5, size=96, y=320, bg=BLUE)], cap_y=1620, flash=.5 if abs(sg - .52) < .03 else 0)
def s_nan(t, d, G):
    sg = t / d; b = sg > .5; R = 6.3
    items = hst(t) + house(0, -3.2, w=10, h=6.0, col='a3866a', lit=True) + armchair(M(T(0, R, -2.2)))
    items += character(M(T(0, R + .8, -2.0)), NAN0, P_(**SIT, mouth='smile' if b else 'flat', eyes='happy' if b else 'open', larm=(1.1, -.25), rarm=(1.1, -.25), rprop=needles, hpitch=.18 if b else 0), t)
    items += pole_moon((1.9, R + .1, -1.2), (1.9, R + 8.4, -1.2), 3.0)
    mc = (1.9, R + 9.8, -1.2)
    return dict(items=items, cam=cam((-1.2, R + 6.5, 15), (.4, R + 6.4, -2), 44), env=menv(mc), ov=[tag('NAN', 300, size=110)] + ([st('ON A STICK. KNITTING.', t, d * .5, size=76, y=450, bg=PURP)] if b else []), cap_y=1620)
def s_hale(t, d, G):
    sg = t / d; b = sg > .5; wy = lerp(.2, 1.5, ease(min(1, sg / .6)))
    items = ground(hexc('dde4ee')) + school(0, -8) + sky(t) + water(wy, 0, -2, t=t)
    mc = (2.6, 3.4, 1.8)
    items += character(M(T(-.6, 0, 2.2), Ry(.25)), HALE, P_(mouth='shock' if b else 'flat', eyes='wide' if b else 'open', rarm=(1.6, .3), larm=(.1, .05)), t) + moon(M(T(*mc)), 2.6)
    return dict(items=items, cam=fc(2.6, 2.2, sg, 40, 36, 5.2, .1), env=menv(mc), ov=[tag('MR HALE: TOO LOW', 300, size=84)] + ([st('THE TIDE CAME IN', t, d * .5, size=90, y=450, bg=BLUE)] if b else []), cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .45
    items = bedroom(t) + bunk(-3.0, -5.0) + character(M(T(1.6, 0, -1.0), Ry(-.35)), OLLIE, P_(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide', hyaw=-.5 if b else 0, hpitch=-.35 if b else 0, larm=(.1, .05) if not b else (.8, .5)), t)
    return dict(items=items, cam=frame_cam([(-3.0, 0, -3.0), (2.4, 0, -1.0)], (.15, .05, 1), fov=40, margin=1.15, height=8.0), env=kenv(),
                ov=[tag('OLLIE, 10', 300, size=110)] + ([st('SCARED OF HEIGHTS', t, d * .45, size=86, y=450, bg=RED)] if b else []), cap_y=1620)
def s_rota(t, d, G):
    sg = t / d; b = sg > .6
    items = hst(t) + character(M(T(0, 0, 3.0)), OLLIE, P_(mouth='shock' if b else 'flat', eyes='wide' if b else 'open', larm=(1.3, .3) if not b else (2.3, .7), rarm=(1.3, .3) if not b else (2.3, .7)), t)
    return dict(items=items, cam=fc(1.6, 3.0, sg, 40, 36, 7.0, .1), env=menv(), ov=[(rota_img(), 540, 420, 1.0, pop(t, .05) * (1 + (.04 * math.sin(t * 30) if b else 0)))], cap_y=1620, shake=.06 if b and sg < .7 else 0, vig=.15 + .25 * b)
def s_ladder(t, d, G):
    sg = t / d
    items = hst(t, 6) + sky(t) + tladder(0, -2.0, 160) + character(M(T(0, 0, 6.0)), OLLIE, P_(mouth='flat', eyes='wide', hpitch=-.4), t)
    return dict(items=items, cam=cam((0, 2.0, 18), (0, lerp(5, 7, ease(sg)), -2), 60), env=menv(), ov=[tag('ALL THE WAY UP', 300, size=96)], cap_y=1620)
def s_crowd(t, d, G):
    sg = t / d; b = sg > .45
    items = hst(t, 6) + tladder(0, -6.0, 40) + crowd(t, 'open', 'wide', n=(5, 6), z0=-1.0)
    items += deckchair(M(T(0, 0, 3.4))) + character(M(T(0, .2, 3.7), Rx(-.15)), MAYOR, P_(**SIT, mouth='grin' if b else 'smile', eyes='happy', rarm=(1.3, .35)), t)
    return dict(items=items, cam=frame_cam([(-4, 0, 0), (4, 0, 0), (0, 0, 3.6)], (0, .14, 1), fov=lerp(40, 36, ease(sg)), margin=.95, height=6.0), env=menv(),
                ov=[tag('THE WHOLE TOWN', 300, size=96)] + ([st('THE MAYOR: DECKCHAIR', t, d * .45, size=76, y=450, bg=GOLD)] if b else []), cap_y=1620)
def s_freeze(t, d, G):
    sg = t / d; b = sg > .5; y = RUNG(24)
    items = below(t, 0) + sky(t) + tladder(0, 0, 60) + character(M(T(0, y, .45)), fz(OLLIE) if b else OLLIE, P_(**CLIMB, mouth='shock' if b else 'flat', eyes='wide' if b else 'open', hpitch=.45), t)
    return dict(items=items, cam=cam((1.0, y + 7.5, 9.5), (0, y + .6, -2), 46), env=menv(), ov=[tag('HALFWAY UP', 300, size=96)] + ([st('FROZEN', t, d * .5, size=130, y=450, bg=BLUE)] if b else []), cap_y=1620,
                shake=.12 if b and sg < .7 else 0, flash=.3 if abs(sg - .52) < .03 else 0)
def s_dark(t, d, G):
    sg = t / d; b = sg > .45
    items = town(t) + crowd(t, 'flat', 'open', n=(4, 5), z0=1.5)
    fi, fl = side_rocket(t, d * .45, y=6.5, z=0.0)
    return dict(items=items + fi, cam=fc(5.0, 1.5, sg, 42, 38, 6.0, .1), env=menv(extra=fl, dark=True),
                ov=[(clock_img('23:50', (230, 80, 60)), 540, 320, 1.0, pop(t, .05))] + ([st('WHICH WAY IS UP?', t, d * .5, size=86, y=480, bg=PURP)] if b else []), cap_y=1620, vig=.35)
def s_grandad(t, d, G):
    sg = t / d; y = RUNG(24); gy = RUNG(int(lerp(17, 22, ease(min(1, sg / .6)))))
    items = below(t, 0) + sky(t) + tladder(0, 0, 60) + character(M(T(-1.2, y, .45)), OLLIE, P_(larm=(2.7, .25), rarm=(.3, .1), mouth='flat' if sg < .5 else 'smile', eyes='wide', hyaw=.5), t)
    items += character(M(T(1.3, gy, .45), Ry(-.15)), GRAN, P_(larm=(.4, .1), rarm=(2.7 + .2 * math.sin(t * 6), .2), mouth='smile', eyes='happy', talk=.4), t)
    return dict(items=items, cam=cam((0, y + 3.0, 17), (0, y + 1.6, 0), 46), env=menv(), ov=[tag('GRANDAD', 300, size=110)] + ([st('40 YEARS', t, d * .55, size=120, y=450, bg=GOLD)] if sg > .55 else []), cap_y=1620)
def s_whisper(t, d, G):
    sg = t / d; b = sg > .5; y = RUNG(24)
    mc = (0, y + 8.6, -3)
    items = sky(t) + tladder(0, 0, 60) + moon(M(T(*mc)), 3.6) + halo(mc, 3.6)
    items += character(M(T(-1.2, y, .45)), OLLIE, P_(larm=(2.7, .25), rarm=(.3, .1), mouth='flat', eyes='wide', hyaw=.45 if not b else 0, hpitch=-.4 if b else 0), t)
    items += character(M(T(1.3, RUNG(23), .45), Ry(-.25)), GRAN, P_(larm=(.3, .1), rarm=(2.7, .2), mouth='open', talk=.5, eyes='open' if not b else 'happy', hpitch=-.3 if b else 0, hyaw=-.3), t)
    return dict(items=items, cam=cam((0, y + 4.0, 13.5), (0, y + 4.4, 0), 46), env=menv(mc, 1.1), ov=[st("DON'T LOOK DOWN", t, .05, size=86, y=300, bg=GREY)] + ([st('LOOK AT THE MOON', t, d * .5, size=86, y=450, bg=GOLD)] if b else []), cap_y=1620, vig=.3)
def s_hold(t, d, G):
    sg = t / d; b = sg > .5; y = RUNG(58)
    items = below(t, 0) + sky(t) + tladder(0, 0, 60) + character(M(T(0, y, .45)), OLLIE, P_(**UP, mouth='grin' if b else 'flat', eyes='happy' if b else 'wide', hpitch=-.15), t)
    mc = (0, y + 5.4 + (.2 * math.sin(t * 2) if b else 0), .6)
    items += moon(M(T(*mc)), 3.0, glow=.85 + .25 * b) + (halo(mc, 3.0) if b else [])
    return dict(items=items, cam=cam((0, y + 2.4, 13), (0, y + 4.1, 0), 46), env=menv(mc, 1.0 + .5 * b), ov=[st('LIGHT', t, d * .5, size=130, y=320, bg=GOLD), tag('LIKE A BALLOON', 470, size=80)] if b else [], cap_y=1620,
                flash=.6 if abs(sg - .52) < .04 else 0)
def s_fw(t, d, G):
    sg = t / d; y = RUNG(58)
    mc = (0, y + 5.4, .6)
    items = below(t, 0) + sky(t) + tladder(0, 0, 60) + character(M(T(0, y, .45)), OLLIE, P_(**UP, mouth='grin', eyes='wide', hpitch=.35), t) + moon(M(T(*mc)), 3.0) + halo(mc, 3.0)
    fl = []
    for i, (bx, by, bz, t0) in enumerate(((-4, y - 5, -3, .05), (4, y - 7, -5, .2), (-1.5, y - 9, -8, .35), (4.5, y - 4, -1, .5), (-5, y - 8, -4, .65), (1.5, y - 6, -3, .8))):
        for rep in (0, 1.6):
            k = (t - (t0 * d * .6 + rep)) / 1.4
            o2, l2 = burst((bx, by, bz), k, FCOL[i % 5], 5.0, 18); items += o2; fl += l2
    return dict(items=items, cam=cam((0, y + 2.0, 18), (0, y + .5, 0), 48), env=menv(mc, 1.2, extra=fl[:6]), ov=[st('HAPPY NEW YEAR', t, .1, size=100, y=320, bg=RED)] + ([tag('UNDERNEATH ME', 470, size=84)] if sg > .5 else []), cap_y=1620)
def s_sit(t, d, G):
    sg = t / d; y = RUNG(58)
    mc = (0, y + 5.4, .3)
    items = below(t, 0) + sky(t) + tladder(0, 0, 60) + moon(M(T(*mc)), 3.0) + halo(mc, 3.0)
    items += character(M(T(-1.6, y - .66, .25), Ry(.15)), OLLIE, P_(**SIT, mouth='smile', eyes='happy', larm=(2.7, -.3), rarm=(.4, .1)), t)
    items += character(M(T(1.8, y - .7, .25), Ry(-.15)), GRAN, P_(**SIT, mouth='smile', eyes='happy', larm=(.4, .1), rarm=(2.5, -.3)), t)
    return dict(items=items, cam=cam((0, y + 3.4, 15), (0, y + 3.2, 0), 44), env=menv(mc, 1.2), ov=[tag('NOT SCARED OF HEIGHTS', 300, size=62)] + ([st('JUST OF LOOKING DOWN', t, d * .5, size=76, y=450, bg=BLUE)] if sg > .5 else []), cap_y=1620)
def s_end(t, d, G):
    sg = t / d; y = RUNG(58)
    mc = (1.5, y + 5.8, .6)
    items = below(t, 0) + sky(t) + tladder(0, 0, 60) + moon(M(T(*mc)), 3.0) + halo(mc, 3.0)
    items += character(M(T(-.4, y, .45)), OLLIE, P_(rarm=(2.9, .35), larm=(.1, .05), mouth='smile', eyes='open'), t)
    return dict(items=items, cam=cam((0, y + 3.0, 14), (0, y + 3.6, 0), 44), env=menv(mc, 1.2), ov=[st('WOULD YOU HOLD THE MOON?', t, .05, size=70, y=300, bg=NAVY), st('OR SNEEZE?', t, d * .5, size=110, y=450, bg=RED)] if sg > .5 else [st('WOULD YOU HOLD THE MOON?', t, .05, size=70, y=300, bg=NAVY)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, the moon doesn't float. [drama] Somebody has to hold it up. Every night.", fn=s_hook, music=.9, pad=0.40, sfx=P((.02, 'boom', .45), (.5, 'whoosh', .35))),
    dict(say="[n] Dad held it in twenty nineteen. [flat] He sneezed. It landed in the duck pond.", fn=s_dad, music=1.0, pad=0.35, sfx=P((.3, 'pop', .4), (.52, 'thud', .45))),
    dict(say="[n] Nan holds it on a stick. [flat] So she can knit at the same time.", fn=s_nan, music=1.0, pad=0.35, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] Mr Hale held it too low. [flat] The tide came in. Through the school.", fn=s_hale, music=1.0, pad=0.35, sfx=P((.5, 'whoosh', .35),)),
    dict(say="[n] Me? I'm Ollie. I'm ten. [flat] I'm scared of heights. I can't even go on the top bunk.", fn=s_me, music=.85, pad=0.40, sfx=P((.45, 'pop', .35),)),
    dict(say="[n] But one day, the rota comes out. [drama] New Year's Eve. Ollie.", fn=s_rota, music=.6, pad=0.55, sfx=P((.05, 'notif', .4), (.6, 'boom', .5))),
    dict(say="[n] There's a ladder at the end of the high street. [flat] It goes all the way up.", fn=s_ladder, music=1.0, pad=0.40, sfx=P((.4, 'riser', .35),)),
    dict(say="[n] The whole town comes to watch. [flat] The mayor's brought a deckchair.", fn=s_crowd, music=1.0, pad=0.35, sfx=P((.05, 'cheer', .3), (.45, 'ding', .35))),
    dict(say="[n] Halfway up, I look down. [drama] And I freeze.", fn=s_freeze, music=.4, pad=0.55, sfx=P((.5, 'scratch', .45),)),
    dict(say="[fast] No moon. Ten minutes to midnight. [flat] Nobody can see the clock. The fireworks don't know where the sky is.", fn=s_dark, music=.8, pad=0.35, sfx=P((.05, 'power_down', .35), (.5, 'whoosh', .45))),
    dict(say="[n] Then someone climbs up next to me. [n] It's Grandad. He held it for forty years.", fn=s_grandad, music=.9, pad=0.40, sfx=P((.55, 'ding', .4),)),
    dict(say="[whisper] Don't look down, he says. [whisper] Look at the moon.", fn=s_whisper, music=.5, pad=0.50, sfx=P()),
    dict(say="[n] So I climb. And I hold it up. [drama] It's light. Like a balloon.", fn=s_hold, music=1.1, pad=0.45, sfx=P((.5, 'boom', .45), (.52, 'riser', .3))),
    dict(say="[n] At midnight, the fireworks go off. [flat] Underneath me.", fn=s_fw, music=1.15, pad=0.50, sfx=P((.05, 'boom', .4), (.3, 'cheer', .4), (.6, 'boom', .35))),
    dict(say="[n] Turns out I'm not scared of heights. [flat] I'm just scared of looking down.", fn=s_sit, music=1.0, pad=0.40, sfx=P((.5, 'ding', .35),)),
    dict(say="[q] Would you hold the moon? [flat] Or would you sneeze?", fn=s_end, music=1.0, pad=0.60, sfx=P((.05, 'ding', .4), (.5, 'pop', .4))),
]
