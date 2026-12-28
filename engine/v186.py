"""Short 186 — 'In this town, nobody's allowed to run. Ever.' Grandad walks to the bus at one mile an hour and the bus waits; school sports day is the hundred-metre walk (it takes forty minutes); when the police chase a robber it's just very fast walking, elbows going. Zac (10) was born running: he can't walk slowly, he's been told off three hundred times and gets a fine every week. But one day, at the top of Steep Hill, Mrs Jenkins lets go of the pram (the baby's still in it). The whole town power-walks after it; the fire engine comes and they push it, at walking pace; the pram rolls straight through the bakery and comes out with a croissant; and it's heading for the duck pond. So Zac runs. The whole town gasps. He catches it right at the edge of the pond; the baby's giggling, holding the croissant. The mayor fines him (obviously), then changes the law: you can run, but only to help someone. Now the whole town runs everywhere, helping. Except Grandad: the bus still waits. 'Would you have run?' ~80s story."""
import math, random
from common import *
from lib2 import *
import ui
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk
from v109 import MAYOR
from v94 import house
from v103 import bus
from v124 import pram, baby
from v184 import fire_engine
from v123 import dg, DUKE, rope

OUTFILE = 'Short 186 - Nobody Is Allowed To Run.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1860; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Forty minutes': '40 minutes', "I'm ten.": "I'm 10.", 'one mile': '1 mile', 'hundred metre': '100 metre', 'forty minutes.': '40 minutes.', 'three hundred': '300'}
HIGHLIGHT = ['run.', 'run', 'ever.', 'grandad', 'mile', 'waits.', 'sports', '100', 'walk.', '40', 'police', 'robber,', 'walking.', 'elbows', 'zac.', 'running.', 'slowly.',
             '300', 'fine', 'week.', 'steep', 'hill,', 'pram.', 'baby', 'power-walks', 'fire', 'push', 'pace.', 'bakery.', 'croissant.', 'duck', 'pond.', 'gasps.', 'edge',
             'giggling.', 'fines', 'obviously.', 'law.', 'help', 'someone.', 'everywhere.', 'helping.', 'except', 'still', 'you', 'dogs', 'happy', 'nurse', 'chasing', 'faints.', 'mayor.', 'jenkins', 'later.']

ZAC = dict(skin=SKIN, shirt=hexc('e83a3a'), sleeve=hexc('e83a3a'), stripe=WHITE, pants=hexc('2b3a5a'), shoes=hexc('f2f2f2'), hair=(hexc('6a3a1a'), 'spiky'), scale=.8, seed=1861)
JEN = folk(20, shirt=hexc('8a4ab0'), sleeve=hexc('8a4ab0'), hair=(hexc('d0d0d0'), 'bun'), glasses=hexc('2a2a2a'), seed=1862)
GD = dict(GRANDAD, sleeve=GRANDAD['shirt'])
COP = dict(skin=SKIN2, shirt=hexc('22304f'), sleeve=hexc('22304f'), pants=hexc('1a2233'), hair=(hexc('3a2a1d'), 'flat'), seed=1863,
           head_extra=lambda hd: [ball(M(hd, T(0, 1.4, 0), S(1.35, 1.9, 1.4)), hexc('1a2438')), cyl(M(hd, T(0, 1.24, 0), S(1.75, .14, 1.75)), hexc('1a2438')), box(M(hd, T(0, 1.75, .62), S(.34, .4, .12)), hexc('d8dde6'), .3, .05)])
ROB = dict(skin=SKIN, shirt=hexc('1a1a1a'), sleeve=hexc('1a1a1a'), stripe=WHITE, pants=hexc('2a2a2a'), hair=(hexc('1a1a1a'), 'flat'), hat=('beanie', hexc('1a1a1a')), seed=1864,
           head_extra=lambda hd: [box(M(hd, T(0, .78, .64), S(1.32, .36, .04)), hexc('1a1a1a'))])
def fhat(hd): return [ball(M(hd, T(0, 1.32, 0), S(1.5, .9, 1.55)), hexc('f2c230'), .2), cyl(M(hd, T(0, 1.12, 0), S(1.95, .1, 1.95)), hexc('f2c230'), .2)]
FF = [dict(skin=sk, shirt=hexc('2a2f3a'), sleeve=hexc('2a2f3a'), stripe=hexc('f2e040'), pants=hexc('2a2f3a'), head_extra=fhat, seed=1865 + i) for i, sk in enumerate((SKIN, SKIN3, SKIN2))]
DRV = folk(9, shirt=hexc('2f5fa0'), sleeve=hexc('2f5fa0'), hat=('cap', hexc('20242c')))
NURSE = folk(14, shirt=hexc('6ab0e0'), sleeve=hexc('6ab0e0'), pants=hexc('6ab0e0'), hair=(hexc('3a2a1d'), 'bun'))
MAYOR0 = dict(MAYOR, sleeve=MAYOR['shirt'])
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120); ORANGE = (235, 120, 30)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def PW(t, o=0.0, **k):
    """power walk: quick legs, pumping elbows"""
    ph = t * 15 + o; w = math.sin(ph)
    d = dict(walk=.75, phase=ph, mouth='flat', eyes='open', lean=.12, larm=(1.2 + .6 * w, .3), rarm=(1.2 - .6 * w, .3)); d.update(k); return d
def RUN(t, o=0.0, **k):
    ph = t * 19 + o; w = math.sin(ph)
    d = dict(walk=1.0, phase=ph, mouth='open', eyes='wide', lean=.35, larm=(.4 + 1.3 * w, .2), rarm=(.4 - 1.3 * w, .2)); d.update(k); return d
def sc(style, s): return dict(style, scale=s)
def denv(): return env(DAY, sun_col=(1.0, .95, .86), shadow_center=(0, 2, 0), shadow_size=34)
def fc(w, dz, sg, a=40, b=36, h=6, up=.08, m=1.3, y=0.0): return frame_cam([(-w, y, dz), (w, y, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h * 1.4)

# ---------- sets / props ----------
def tree(x, z, s=1.0): return [cyl(M(T(x, 1.6 * s, z), S(.5 * s, 3.2 * s, .5 * s)), hexc('6b4a2a')), ball(M(T(x, 4.4 * s, z), S(2.4 * s, 2.2 * s, 2.4 * s)), hexc('3f8f3a'), .05), ball(M(T(x + .9 * s, 3.8 * s, z + .4), S(1.6 * s)), hexc('4a9a40'), .05)]
def town(t, houses=True):
    """plain green town: road behind, row of houses, trees"""
    o = ground(hexc('7fb05a')) + road(-7, 300, 8) + [box(M(T(0, .04, -2.2), S(300, .08, 2.0)), hexc('c8c4bc'), 0, 0)]
    if houses:
        for i, x in enumerate((-21, -14, -7, 0, 7, 14, 21)): o += house(x, -15, 6.0, 6.2 + (i % 2) * .8, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a', 'c08a5a', '5f7a6a', '9a6d7d')[i], lit=False)
    o += tree(-10.5, -10.5, .9) + tree(10.5, -10.5, .9)
    return o
def sign(x, z, col='d42a2a'):
    return [cyl(M(T(x, 2.5, z), S(.16, 5.0, .16)), hexc('c0c4cc'), .2), cyl(M(T(x, 5.4, z + .1), Rx(math.pi / 2), S(1.5, .12, 1.5)), hexc(col), .1),
            cyl(M(T(x, 5.4, z + .2), Rx(math.pi / 2), S(1.15, .06, 1.15)), WHITE, .2), box(M(T(x, 5.4, z + .26), Rz(-.75), S(.2, 2.0, .04)), hexc(col), .1, 0)]
def bag(h): return [box(M(h, T(0, -.7, .2), S(1.1, 1.0, .7)), hexc('6a4a2a'), 0, .3), box(M(h, T(0, -.7, .56), S(.5, .5, .02)), hexc('ffd23a'), .2, 0)]
def shop_bag(h): return [box(M(h, T(0, -.8, .15), S(.9, 1.1, .5)), hexc('f0f0e8'), 0, .05), ball(M(h, T(.15, -.15, .15), S(.4)), hexc('ff8c1a'), .1), box(M(h, T(-.2, -.1, .15), S(.12, .6, .12)), hexc('3a9a2a'))]
def ticket(h): return [box(M(h, T(0, -.2, .5), Rx(-.3), S(.7, 1.0, .04)), hexc('fffbe6'), .2, 0), box(M(h, T(0, -.05, .53), Rx(-.3), S(.5, .12, .02)), hexc('d42a2a'), .2, 0)]
def tickets(h):
    r = random.Random(2); return [box(M(h, T(.0, -.1 + .09 * i, .9), Rx(-1.45), Rz(r.uniform(-.3, .3)), S(1.1, 1.4, .07)), hexc('fffbe6' if i % 3 else 'ffe0a0'), .15, 0) for i in range(26)]
def stopwatch(h): return [cyl(M(h, T(0, -.2, .5), Rx(math.pi / 2), S(.55, .2, .55)), hexc('d0d4dc'), .3), cyl(M(h, T(0, -.2, .6), Rx(math.pi / 2), S(.45, .04, .45)), WHITE, .4)]
def stick(h): return [cyl(M(h, T(0, -1.0, .3), S(.1, 2.2, .1)), hexc('6b4a2a'))]
def croissant(m, s=1.0):
    c = hexc('d99a3a'); o = []
    for i in range(5):
        a = -1.1 + i * .55; r = 1 - abs(i - 2) * .18
        o.append(ball(M(m, S(s), T(math.sin(a) * .75, math.cos(a) * .55, 0), Rz(-a), S(.5 * r, .4 * r, .4 * r)), c if i % 2 else hexc('b8762a'), .15))
    return o
def pram_c(m, t, mood='happy', s=1.0, crois=False, **k):
    o = pram(m, t, mood, s=s, **k)
    if crois: o += croissant(M(m, S(s), T(0, 2.45, 1.35), Rx(.2)), 1.2)
    return o
# hill: plateau y=0 for x<0, slope down to x=HX, bottom y=-HX*K
HA = .26; K = math.tan(HA); HX = 34.0
def hy(x): return -K * min(HX, max(0.0, x))
def hhouse(x, z, w, h, col):
    yb = hy(x + w / 2) - 1.5; yt = hy(x - w / 2) + h
    return [box(M(T(x, (yb + yt) / 2, z), S(w, yt - yb, 5)), hexc(col), 0, .05), box(M(T(x, yt + .15, z), S(w + .4, .3, 5.4)), WHITE, 0, .08),
            box(M(T(x, yt - 1.8, z + 2.52), S(w * .5, 1.4, .08)), (.3, .4, .5), 0, 0), box(M(T(x + w * .3, yt + 1.0, z - 1.6), S(.9, 1.8, .9)), hexc('7a4436'), 0, .05)]
def hill(t):
    L = HX / math.cos(HA)
    o = [box(M(T(-30, -.5, 0), S(60, 1, 60)), hexc('7fb05a'), 0, 0), box(M(T(HX / 2, -HX * K / 2, 0), Rz(-HA), T(0, -.5, 0), S(L, 1, 60)), hexc('76a852'), 0, 0)]
    o += [box(M(T(-30, .02, 1.5), S(60, .06, 6)), hexc('3a3a40'), 0, 0), box(M(T(HX / 2, -HX * K / 2, 1.5), Rz(-HA), T(0, .03, 0), S(L, .06, 6)), hexc('3a3a40'), 0, 0)]
    o += ground(hexc('7fb05a'), y=-HX * K)
    for i, x in enumerate((-20, -13, -6, 1, 8, 15, 22, 29)): o += hhouse(x, -9, 6.0, 6.0, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a', 'c08a5a', '5f7a6a', '9a6d7d', 'b0705a')[i])
    return o + sign(-8.5, -3.0, 'e07a20')
def hpos(x, z=2.5): return (x, hy(x), z)
def bakery(t, door_open=True):
    o = town(t, houses=False)
    for i, x in enumerate((-14, 14)): o += house(x, -6, 6.0, 7.0, ('6b7a8f', 'a3866a')[i], lit=False)
    o += [box(M(T(0, 3.8, -6), S(14, 7.6, 5)), hexc('f2e2c2'), 0, .05), box(M(T(0, 7.8, -6), S(14.5, .5, 5.4)), hexc('8a4a2a'), 0, .08),
          box(M(T(0, 6.6, -3.45), S(10, 1.3, .2)), hexc('8a4a2a'), 0, .05), box(M(T(0, 6.6, -3.32), S(9, .9, .05)), hexc('ffe6a0'), .3, 0)]
    for i in range(10): o.append(box(M(T(-6.3 + i * 1.4, 5.2, -2.8), Rx(.5), S(1.4, .15, 2.2)), hexc('d42a2a' if i % 2 else 'ffffff'), 0, .02))
    for x in (-4.4, 4.4):
        o += [box(M(T(x, 2.4, -3.48), S(3.6, 2.8, .06)), (1, .9, .65), .6, 0)] + [ball(M(T(x - 1.1 + j * .75, 1.4, -3.3), S(.5, .3, .3)), hexc('d99a3a'), .15) for j in range(4)]
    o.append(box(M(T(0, 1.7, -3.47), S(2.6, 3.4, .06)), hexc('1a1410') if door_open else hexc('6b3a1a'), 0, 0))
    return o
def flour(t, x, z, k, n=18):
    r = random.Random(7); return [ball(M(T(x + r.uniform(-2, 2) * (1 + k), 1.5 + r.uniform(0, 3) * (1 + k * .6), z + r.uniform(-1, 1)), S(r.uniform(.4, .9) * (1 - .5 * k))), (.96, .95, .92), .2) for _ in range(n)] if k < 1 else []
def ducky(x, z, t, s=1.0, yaw=0.0):
    m = M(T(x, .1 + .05 * math.sin(t * 3 + x), z), Ry(yaw), S(s)); y = hexc('f5cd30')
    return [ball(M(m, T(0, .45, 0), S(.9, .6, 1.2)), y, .1), ball(M(m, T(0, 1.05, .55), S(.55)), y, .1), box(M(m, T(0, 1.0, 1.05), S(.35, .14, .4)), hexc('f08a20'), 0, .05)] + \
           [ball(M(m, T(q * .25, 1.2, .95), S(.11)), BLACK) for q in (-1, 1)]
def park(t, wz=8.0):
    """park with the duck pond in the foreground (z > 2)"""
    o = ground(hexc('7fb05a')) + [box(M(T(0, .03, wz), S(30, .1, 12)), hexc('3f7fb8'), .25, .4), box(M(T(0, .01, wz), S(31.6, .06, 13.6)), hexc('8a7a5a'), 0, .4)]
    o += [box(M(T(0, .03, -3), S(4, .06, 40)), hexc('c8b890'), 0, 0)] + tree(-9, -6) + tree(9, -7) + tree(-16, -14, 1.2) + tree(15, -15, 1.2)
    for i, x in enumerate((-18, -9, 9, 18)): o += house(x, -30, 6.0, 6.5, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[i], lit=False)
    o += [box(M(T(-6, 1.0, -1), S(4, .3, 1.2)), hexc('6b4a2a'), 0, .03), box(M(T(-6, 1.6, -1.6), S(4, 1.2, .2)), hexc('6b4a2a'), 0, .03)]
    return o
def track(t):
    o = ground(hexc('6aa84a')) + [box(M(T(0, .02, -2), S(16, .05, 40)), hexc('c0503a'), 0, 0)]
    o += [box(M(T(-8 + 2.66 * i, .06, -2), S(.15, .02, 40)), WHITE, .2, 0) for i in range(7)]
    o += [box(M(T(q * 8.4, 1.6, 5.0), S(.2, 3.2, .2)), WHITE, .1) for q in (-1, 1)] + [box(M(T(0, 1.5, 5.0), S(16.8, .16, .06)), hexc('d42a2a'), .1, 0)]
    o += [box(M(T(0, 1.2, -16), S(26, 2.4, 3)), hexc('5a6b8c'), 0, .05), box(M(T(0, 2.6, -18), S(26, 2.4, 3)), hexc('5a6b8c'), 0, .05)]
    return o + house(-10, -26, 10, 7, 'c08a5a', lit=False) + house(6, -26, 14, 8, 'a85a48', lit=False)
def square_(t, stage=False):
    o = ground(hexc('d8d0c0')) + [box(M(T(0, 5, -14), S(18, 10, 8)), hexc('d8c49a'), 0, .1), box(M(T(0, 10.4, -14), S(19.5, 1, 9.4)), WHITE, 0, .15), box(M(T(0, 1.9, -9.95), S(2.6, 3.8, .15)), hexc('5a2f1f'), 0, .03)]
    o += [cyl(M(T(q, 5, -9.6), S(.9, 9.6, .9)), WHITE) for q in (-7.5, -4.5, 4.5, 7.5)] + tree(-11, -7) + tree(11, -7)
    if stage: o += [box(M(T(0, .5, -3), S(8, 1.0, 4)), hexc('5a3a2a'), 0, .05), box(M(T(0, 2.4, -1.4), S(1.2, 2.8, .8)), hexc('8a5a3a'), 0, .05)]
    return o
def speed(t, x, y, z, n=6, col=(1, 1, 1)):
    r = random.Random(5); return [box(M(T(x - 2.5 - ((t * 9 + r.random()) % 1) * 2, y + r.uniform(-1.6, 1.6), z + r.uniform(-.4, .4)), S(r.uniform(1.2, 2.4), .08, .08)), col, .9, 0) for _ in range(n)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .55
    items = town(t) + sign(-3.4, -.4)
    for i, (x, z, sty, yw) in enumerate(((-.6, 1.2, folk(3), -.15), (2.6, .2, folk(5), -.3), (4.8, -.8, folk(7), -.4))):
        items += character(M(T(x - .4 * sg, 0, z + .5 * sg), Ry(yw)), sty, P_(walk=.35, phase=t * 5 + i, mouth='flat', eyes='open' if not b else 'wide', larm=None, rarm=None), t)
    ov = [st('NO RUNNING', t, .05, size=120, y=300, bg=RED)] + ([st('EVER.', t, d * .55, size=130, y=460, bg=GREY)] if b else [])
    return dict(items=items, cam=frame_cam([(-3.4, 0, 1.2), (4.8, 0, -.8)], (0, .1, 1), fov=lerp(42, 38, ease(sg)), margin=1.1, height=7.0), env=denv(), ov=ov, cap_y=1620, flash=.4 if sg < .05 else 0)
def s_gd(t, d, G):
    sg = t / d; b = sg > .5; x = -1.2 + .6 * sg
    items = town(t) + bus(-1.0, -4.2, t) + character(M(T(x, 0, 1.8), Ry(math.pi / 2 - .5)), GD, P_(walk=.25, phase=t * 3, hyaw=-.3, mouth='flat', eyes='tired', rarm=(.5, .1), rprop=stick), t)
    items += character(M(T(7.4, 0, .4), Ry(-.6)), DRV, P_(mouth='flat', eyes='tired' if b else 'open', larm=(1.3, -.6), rarm=(1.3, -.6)), t)
    ov = [tag('GRANDAD: 1 MPH', 300, size=86)] + ([st('THE BUS WAITS', t, d * .5, size=96, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=frame_cam([(-1.6, 0, 1.8), (7.6, 0, .4)], (.05, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.12, height=6.0), env=denv(), ov=ov, cap_y=1620)
def s_sports(t, d, G):
    sg = t / d; b = sg > .5; z = -2.0 + 1.6 * sg
    items = track(t)
    for i, x in enumerate((-3.6, -1.2, 1.2, 3.6)):
        items += character(M(T(x, 0, z + 2.5 + (.3 if i % 2 else 0)), Ry(0)), sc(folk(30 + i, stripe=WHITE), .72), PW(t * .5, i * 1.3, walk=.35, mouth='flat', eyes='tired' if b else 'open'), t)
    items += character(M(T(5.6, 0, 3.4), Ry(-.7)), folk(40, hat=('cap', hexc('2f5fa0'))), P_(mouth='flat', eyes='tired', rarm=(1.5, .1), rprop=stopwatch), t)
    ov = [tag('SPORTS DAY: 100M WALK', 300, size=72)] + ([st('40 MINUTES', t, d * .5, size=110, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=frame_cam([(-4.0, 0, z + 2.5), (5.6, 0, 3.4)], (0, .12, 1), fov=40, margin=1.05, height=4.2), env=denv(), ov=ov, cap_y=1620)
def s_cops(t, d, G):
    sg = t / d; b = sg > .5; x = -3.0 + 3.0 * sg
    items = town(t) + character(M(T(x + 2.4, 0, 1.6), Ry(.75)), ROB, PW(t, 0, rarm=(.6, .1), rprop=bag, eyes='wide', hyaw=-.4), t)
    items += character(M(T(x - 2.0, 0, .2), Ry(.75)), COP, PW(t, 1.7, mouth='open', brows='angry', hyaw=-.3), t)
    ov = [tag('POLICE CHASE', 300, size=96)] + ([st('ELBOWS GOING', t, d * .5, size=96, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=frame_cam([(x - 2.4, 0, .2), (x + 3.0, 0, 1.6)], (0, .1, 1), fov=40, margin=1.25, height=5.4), env=denv(), ov=ov, cap_y=1620)
def s_dog(t, d, G):
    sg = t / d; b = sg > .5; x = -1.5 + 1.2 * sg
    items = town(t) + dg(M(T(x + 2.6, 0, 2.4), Ry(math.pi / 2 - .6)), t, **DUKE, walk=.35, s=1.3, hy=-.5)[0]
    items += character(M(T(x - 1.2, 0, 1.6), Ry(math.pi / 2 - .5)), folk(17), P_(walk=.35, phase=t * 5, hyaw=-.3, rarm=(.8, .1)), t)
    ov = [tag('EVEN THE DOGS WALK', 300, size=80)] + ([st('NOT HAPPY', t, d * .5, size=110, y=450, bg=GREY)] if b else [])
    return dict(items=items, cam=frame_cam([(x - 1.6, 0, 1.6), (x + 3.6, 0, 2.4)], (0, .1, 1), fov=40, margin=1.25, height=5.0), env=denv(), ov=ov, cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    if not b:
        items = town(t) + character(M(T(0, 0, 2.4)), ZAC, RUN(t * .7, walk=.6, lean=.1, mouth='grin', eyes='happy', larm=(.8 + .6 * math.sin(t * 13), .2), rarm=(.8 - .6 * math.sin(t * 13), .2)), t)
        return dict(items=items, cam=fc(1.5, 2.4, sg, 40, 36, 3.6, .1), env=denv(), ov=[tag('ZAC, 10', 300, size=110)], cap_y=1620)
    k = (sg - .55) / .45; x = -3.5 + 6 * k
    items = town(t) + character(M(T(x, 0, 2.4), Ry(math.pi / 2 - .4)), sc(ZAC, .45), RUN(t, mouth='grin', eyes='happy'), t)
    items += character(M(T(x - 3.4, 0, 1.6), Ry(math.pi / 2 - .5)), NURSE, PW(t, 0, mouth='shock', eyes='wide', hyaw=-.3), t)
    return dict(items=items, cam=frame_cam([(x - 3.6, 0, 1.6), (x + .6, 0, 2.4)], (0, .1, 1), fov=40, margin=1.2, height=5.4), env=denv(), ov=[st('BORN RUNNING', t, d * .55, size=100, y=300, bg=RED), tag('DAY ONE', 450, size=80)], cap_y=1620)
def s_told(t, d, G):
    sg = t / d; b = sg > .45
    w = math.sin(t * 14)
    items = town(t) + character(M(T(-1.3, 0, 2.2), Ry(.35)), ZAC, P_(walk=.5, phase=t * 14, mouth='flat', eyes='open', larm=(.9 + .5 * w, .2), rarm=(.9 - .5 * w, .2)), t)
    items += character(M(T(2.0, 0, 1.4), Ry(-.5)), COP, P_(mouth='open' if b else 'flat', talk=.8 if b else 0, brows='angry', eyes='open', rarm=(2.3 + .2 * math.sin(t * 10), .1)), t)
    ov = [tag("CAN'T WALK SLOWLY", 300, size=80)] + ([st('TOLD OFF: 300 TIMES', t, d * .45, size=80, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=fc(2.4, 2.0, sg, 40, 36, 4.0, .1, 1.25), env=denv(), ov=ov, cap_y=1620)
def s_fine(t, d, G):
    sg = t / d
    items = town(t) + character(M(T(0, 0, 2.4)), ZAC, P_(mouth='flat', eyes='tired', larm=(1.5, -.25), rarm=(1.5, -.25), lprop=tickets), t)
    return dict(items=items, cam=fc(1.4, 2.4, sg, 40, 35, 3.6, .1), env=denv(), ov=[st('A FINE EVERY WEEK', t, .1, size=86, y=300, bg=GOLD)], cap_y=1620)
def s_hill(t, d, G):
    sg = t / d; b = sg > .55; k = max(0.0, (sg - .55) / .45); px = .6 + 3.2 * k * k
    items = hill(t) + character(M(T(-2.4, 0, 2.6), Ry(.3)), JEN, P_(mouth='flat' if not b else 'shock', eyes='open' if not b else 'wide', rarm=(1.4, .1) if not b else (2.3, .4), larm=(.1, .05) if not b else (2.3, .4)), t)
    items += pram(M(T(px, hy(px), 2.8), Rz(-HA if px > .3 else 0), Ry(.5)), t, 'calm' if not b else 'happy', s=.85)
    ov = [tag('STEEP HILL', 300, size=110)] + ([st('MRS JENKINS LETS GO', t, d * .55, size=76, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=frame_cam([(-3.2, 0, 2.6), (2.4, -.6, 2.8)], (.05, .12, 1), fov=40, margin=1.2, height=5.0), env=denv(), ov=ov, cap_y=1620, shake=.03 if .55 < sg < .65 else 0)
def s_baby(t, d, G):
    sg = t / d; px = 9 + 7 * sg; y = hy(px)
    items = hill(t) + pram(M(T(px, y, 2.8), Rz(-HA), Ry(.6)), t, 'happy', s=.9) + speed(t, px - .5, y + 2.6, 2.8)
    return dict(items=items, cam=frame_cam([(px, y, 2.8)], (.25, .14, 1), fov=38, margin=1.9, height=4.4), env=denv(), ov=[st('BABY INSIDE', t, .1, size=110, y=300, bg=PURP)], cap_y=1620)
def s_chase(t, d, G):
    sg = t / d; x0 = 2 + 6 * sg
    items = hill(t)
    for i, (dx, dz, sty) in enumerate(((0, 3.6, JEN), (2.6, 1.6, COP), (-2.8, 1.8, GD), (-1.0, -.4, folk(5)), (4.6, -.2, folk(8)))):
        x = x0 + dx; items += character(M(T(x, hy(x), 2.0 + dz), Ry(math.pi / 2 - .55)), sty, PW(t, i * 1.1, mouth='flat' if i else 'open', eyes='wide' if i == 0 else 'open', hyaw=-.35), t)
    c = frame_cam([hpos(x0 - 3.2, 3.8), hpos(x0 + 4.8, -.2)], (.1, .14, 1), fov=40, margin=1.1, height=5.4)
    return dict(items=items, cam=c, env=denv(), ov=[tag('THE WHOLE TOWN', 300, size=96), st('POWER-WALKS', t, d * .3, size=110, y=450, bg=ORANGE)] if sg > .3 else [tag('THE WHOLE TOWN', 300, size=96)], cap_y=1620)
def s_engine(t, d, G):
    sg = t / d; b = sg > .4; x = -2 + 2.5 * sg
    items = town(t) + fire_engine(x, 0, t, 1.0, siren=True, yaw=math.pi / 2)
    if b:
        for i, (dx, sty) in enumerate(((-6.0, FF[0]), (-8.3, FF[1]))):
            items += character(M(T(x + dx, 0, .8), Ry(math.pi / 2)), sty, P_(walk=.5, phase=t * 6 + i, lean=.3, larm=(1.6, .05), rarm=(1.6, .05), hyaw=-1.1, mouth='flat', eyes='tired'), t)
        c = frame_cam([(x - 8.8, 0, .8), (x - 3.0, 0, 0)], (-.1, .12, 1), fov=40, margin=1.12, height=5.2)
    else:
        c = frame_cam([(x - 5, 0, 0), (x + 5, 0, 0)], (.3, .12, 1), fov=40, margin=1.05, height=5.6)
    ov = [st('NEE NAW', t, .05, size=110, y=300, bg=RED)] if not b else [tag('THEY PUSH IT', 300, size=96), st('AT WALKING PACE', t, d * .55, size=90, y=450, bg=BLUE)] if sg > .55 else [tag('THEY PUSH IT', 300, size=96)]
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1620)
def s_bakery(t, d, G):
    sg = t / d; b = sg > .45
    if not b:
        k = sg / .45; x = -7 + 7 * k
        items = bakery(t) + pram(M(T(x, 0, -1.6), Ry(math.pi / 2 - .5)), t, 'happy', s=.85) + (flour(t, 0, -2.6, (k - .85) / .15) if k > .85 else [])
        return dict(items=items, cam=frame_cam([(-6, 0, -1.6), (3, 0, -1.6)], (0, .1, 1), fov=40, margin=1.0, height=6.5), env=denv(), ov=[tag('THE BAKERY', 300, size=110)], cap_y=1620, flash=.4 if k > .92 else 0)
    k = (sg - .45) / .55; z = -2.2 + 3.6 * ease(min(1, k * 1.4))
    items = bakery(t) + pram_c(M(T(0, 0, z)), t, 'happy', s=.9, crois=True) + flour(t, 0, -1.5, min(1, k * 1.5))
    return dict(items=items, cam=frame_cam([(0, 0, 1.4)], (0, .14, 1), fov=38, margin=1.5, height=5.0), env=denv(), ov=[st('+1 CROISSANT', t, d * .5, size=110, y=300, bg=GOLD)], cap_y=1620)
def s_pond(t, d, G):
    sg = t / d; z = -10 + 7 * sg
    items = park(t) + pram_c(M(T(0, 0, z)), t, 'happy', s=.9, crois=True) + speed(t, -.8, 2.8, z, 4)
    for i, (x, zz) in enumerate(((-4, 5), (3.5, 6), (-2.0, 8.0), (4.5, 3.6))): items += ducky(x, zz, t, .8, math.pi + .4 * i)
    c = dict(eye=(1.2, 4.2, 14.5), target=(0, 2.4, lerp(-5, -2, sg)), fov=40)
    return dict(items=items, cam=c, env=denv(), ov=[tag('THE DUCK POND', 300, size=100), st('DANGER', t, d * .45, size=110, y=450, bg=RED)] if sg > .45 else [tag('THE DUCK POND', 300, size=100)], cap_y=1620, vig=.15 + .2 * sg)
def s_run(t, d, G):
    sg = t / d; b = sg > .4
    if not b:
        items = town(t) + character(M(T(0, 0, 2.6)), ZAC, P_(mouth='flat', eyes='open', brows='angry', larm=(.3, .2), rarm=(.3, .2)), t)
        return dict(items=items, cam=fc(1.2, 2.6, sg / .4, 38, 32, 3.4, .1), env=denv(), ov=[], cap_y=1620, vig=.3)
    k = (sg - .4) / .6; x = -4 + 9 * k
    items = town(t) + character(M(T(x, 0, 2.2), Ry(math.pi / 2 - .45)), ZAC, RUN(t, brows='angry', mouth='grin', eyes='open', hyaw=-.2), t) + speed(t, x - .4, 1.8, 2.2, 8)
    return dict(items=items, cam=frame_cam([(x - 1.2, 0, 2.2), (x + 1.2, 0, 2.2)], (.1, .1, 1), fov=40, margin=1.4, height=4.0), env=denv(), ov=[st('I RUN', t, d * .4, size=150, y=300, bg=RED)], cap_y=1620,
                flash=.6 if abs(sg - .42) < .04 else 0, shake=.05 if sg < .6 and b else .02)
def s_gasp(t, d, G):
    sg = t / d
    items = town(t)
    for i, (x, z, sty) in enumerate(((-4.4, .6, JEN), (-2.2, -.4, COP), (0, -1.0, MAYOR0), (2.2, -.4, GD), (4.4, .6, folk(5)))):
        items += character(M(T(x, 0, z), Ry(-.1 * x)), sty, P_(mouth='shock', eyes='wide', larm=(1.3, .9), rarm=(1.3, .9), jump=.15 * abs(math.sin(t * 6 + i)) if sg < .3 else 0), t)
    return dict(items=items, cam=fc(4.4, .2, sg, 42, 38, 4.6, .1, 1.05), env=denv(), ov=[st('*GASP*', t, .05, size=140, y=300, bg=PURP)], cap_y=1620, shake=.03)
def s_faint(t, d, G):
    sg = t / d; b = sg > .45
    items = town(t) + character(M(T(0, .55, -1.0), Ry(math.pi), Rx(-math.pi / 2)) if b else M(T(0, 0, 1.6)), MAYOR0, P_(mouth='shock', eyes='closed' if b else 'wide', larm=(2.9, .6), rarm=(2.9, .6)), t)
    for x, sty in ((-3.0, JEN), (3.0, COP)): items += character(M(T(x, 0, .6), Ry(-.25 * x)), sty, P_(mouth='shock', eyes='wide', hpitch=-.35 if b else 0, larm=(2.9, .6), rarm=(.4, .2)), t)
    ov = [tag('SOMEONE FAINTS', 300, size=96)] + ([st("IT'S THE MAYOR", t, d * .45, size=96, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=fc(3.2, 1.2, sg, 40, 37, 4.2, .2 if not b else .55, 1.15), env=denv(), ov=ov, cap_y=1620, shake=.04 if abs(sg - .47) < .05 else 0)
def s_catch(t, d, G):
    sg = t / d; k = ease(min(1.0, sg / .35)); b = sg > .35
    items = park(t, 8.6) + pram_c(M(T(0, 0, 2.1), Rx(.12 if b else 0)), t, 'happy', s=.9, crois=True)
    items += character(M(T(lerp(-6.5, -3.0, k), 0, lerp(-2, 2.6, k)), Ry(.7 if b else 1.2)), ZAC, RUN(t, mouth='pant', eyes='wide', larm=(1.5, -.3), rarm=(1.6, -.1)) if not b else P_(mouth='pant', eyes='wide', lean=.25, larm=(1.4, -.4), rarm=(1.5, -.2)), t)
    for i, (x, zz) in enumerate(((-4, 6.4), (3.5, 7.4), (4.8, 5.0))): items += ducky(x, zz, t, 1.0, math.pi + .4 * i)
    return dict(items=items, cam=frame_cam([(-3.4, 0, 2.6), (1.6, 0, 2.1)], (.1, .14, 1), fov=38, margin=1.12, height=4.2), env=denv(), ov=[st('CAUGHT IT', t, d * .35, size=120, y=300, bg=GREEN)] if b else [], cap_y=1620, flash=.4 if abs(sg - .36) < .03 else 0)
def s_giggle(t, d, G):
    sg = t / d
    items = park(t, 8.6) + pram_c(M(T(0, 0, 2.1)), t, 'happy', s=.9, crois=True) + character(M(T(-2.6, 0, 2.4), Ry(.6)), ZAC, P_(mouth='smile', eyes='happy', larm=(1.0, -.3)), t)
    return dict(items=items, cam=frame_cam([(-1.0, 1.2, 2.1), (1.0, 1.2, 2.1)], (.05, .18, 1), fov=38, margin=1.3, height=3.2), env=denv(), ov=[st('HEHEHE', t, .1, size=120, y=300, bg=GOLD)], cap_y=1620)
def s_jen(t, d, G):
    sg = t / d; b = sg > .45; z = -4 + 4 * sg
    items = park(t, 8.6) + pram_c(M(T(1.8, 0, 2.1), Ry(-.3)), t, 'happy', s=.9, crois=True) + character(M(T(-1.4, 0, z), Ry(.35)), JEN, PW(t, 0, mouth='pant', eyes='tired', walk=.6), t)
    return dict(items=items, cam=frame_cam([(-1.8, 0, z), (2.4, 0, 2.1)], (.05, .12, 1), fov=40, margin=1.2, height=4.8), env=denv(), ov=[tag('MRS JENKINS ARRIVES', 300, size=80)] + ([st('40 MINUTES LATER', t, d * .45, size=90, y=450, bg=BLUE)] if b else []), cap_y=1620)
def s_fined(t, d, G):
    sg = t / d; b = sg > .45
    items = square_(t) + character(M(T(-1.6, 0, 1.6), Ry(.4)), MAYOR0, P_(mouth='flat', eyes='open', rarm=(1.2, -.1) if b else (.1, .05), rprop=ticket if b else None), t)
    items += character(M(T(2.2, 0, 2.0), Ry(-.4)), ZAC, P_(mouth='flat', eyes='tired' if b else 'open'), t)
    return dict(items=items, cam=fc(2.2, 1.8, sg, 40, 36, 4.4, .1, 1.25), env=denv(), ov=[tag('THE MAYOR', 300, size=100)] + ([st('FINED. OBVIOUSLY.', t, d * .45, size=86, y=450, bg=RED)] if b else []), cap_y=1620)
def s_law(t, d, G):
    sg = t / d; b = sg > .38
    items = square_(t, stage=True) + character(M(T(.0, 1.0, -3.4)), MAYOR0, P_(mouth='open' if b else 'flat', talk=.8 if b else 0, eyes='open', larm=(2.5, .3) if b else (.1, .05), rarm=(2.5, .3) if b else (.1, .05)), t)
    for i, x in enumerate((-4.2, 4.2)): items += character(M(T(x, 0, 1.6), Ry(math.pi + .3 * (1 if x < 0 else -1))), (ZAC, folk(6))[i], P_(hpitch=.2), t)
    ov = [st('NEW LAW', t, .05, size=130, y=300, bg=GREEN)] + ([tag('YOU CAN RUN...', 450, size=80), tag('ONLY TO HELP SOMEONE', 560, size=70)] if b else [])
    return dict(items=items, cam=frame_cam([(-4.2, 0, 1.6), (4.2, 0, 1.6), (0, 1, -3.4)], (0, .12, 1), fov=40, margin=1.08, height=5.6), env=denv(), ov=ov, cap_y=1620)
def s_help(t, d, G):
    sg = t / d; x = -4 + 6 * sg
    items = town(t)
    items += character(M(T(x + 2.4, 0, 2.2), Ry(math.pi / 2 - .5)), ZAC, RUN(t, mouth='grin', eyes='happy', rarm=(.6, .1), rprop=shop_bag, hyaw=-.3), t)
    items += character(M(T(x - 1.0, 0, .8), Ry(math.pi / 2 - .5)), COP, RUN(t, 1.3, mouth='grin', eyes='happy', larm=(.6, .1), lprop=shop_bag, hyaw=-.3), t)
    items += character(M(T(x - 4.2, 0, 2.0), Ry(math.pi / 2 - .5)), JEN, RUN(t, 2.6, mouth='grin', eyes='happy', hyaw=-.3), t) + speed(t, x - 5.4, 2.4, 2.0, 5)
    return dict(items=items, cam=frame_cam([(x - 4.6, 0, 2.0), (x + 3.0, 0, 2.2)], (0, .1, 1), fov=40, margin=1.12, height=5.0), env=denv(), ov=[tag('EVERYONE RUNS', 300, size=96), st('(TO HELP)', t, d * .45, size=110, y=450, bg=GREEN)] if sg > .45 else [tag('EVERYONE RUNS', 300, size=96)], cap_y=1620)
def s_except(t, d, G):
    sg = t / d; b = sg > .45; x = -1.2 + .5 * sg
    items = town(t) + bus(-1.0, -4.2, t) + character(M(T(x, 0, 1.8), Ry(math.pi / 2 - .5)), GD, P_(walk=.25, phase=t * 3, hyaw=-.3, mouth='smile', eyes='happy', rarm=(.5, .1), rprop=stick), t)
    items += character(M(T(7.4, 0, .4), Ry(-.6)), DRV, P_(mouth='flat', eyes='tired', larm=(1.3, -.6), rarm=(1.3, -.6)), t)
    items += character(M(T(6.0 - 12 * sg, 0, -1.4), Ry(-math.pi / 2 + .5)), folk(11), RUN(t, mouth='grin', eyes='happy', rarm=(.6, .1), rprop=shop_bag), t) if sg < .5 else []
    return dict(items=items, cam=frame_cam([(-1.6, 0, 1.8), (7.6, 0, .4)], (.05, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.12, height=6.0), env=denv(), ov=[tag('EXCEPT GRANDAD', 300, size=96)] + ([st('THE BUS STILL WAITS', t, d * .45, size=86, y=450, bg=RED)] if b else []), cap_y=1620)
def s_end(t, d, G):
    sg = t / d
    items = town(t) + sign(-2.6, -.6) + character(M(T(.4, 0, 2.4)), ZAC, P_(mouth='smile', eyes='open', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.7, 2.0, sg, 40, 36, 4.0, .12), env=denv(), ov=[st('WOULD YOU HAVE RUN?', t, .05, size=80, y=300, bg=PURP)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, nobody's allowed to run. [drama] Ever.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'boom', .45), (.55, 'thud', .45))),
    dict(say="[n] Grandad walks to the bus at one mile an hour. [flat] The bus waits.", fn=s_gd, music=1.0, pad=.2, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] School sports day is the hundred metre walk. [flat] It takes forty minutes.", fn=s_sports, music=1.0, pad=.2, sfx=P((.05, 'snap', .4), (.5, 'pop', .4))),
    dict(say="[n] When the police chase a robber, [flat] it's just very fast walking. Elbows going.", fn=s_cops, music=1.0, pad=.2, sfx=P((.05, 'buzz', .3), (.5, 'whoosh', .35))),
    dict(say="[n] Even the dogs have to walk. [flat] They're not happy about it.", fn=s_dog, music=1.0, pad=.2, sfx=P((.5, 'sad_trombone', .3),)),
    dict(say="[n] Me? I'm Zac. I'm ten. [up] I was born running. [flat] The nurse is still chasing me.", fn=s_me, music=.9, pad=.15, sfx=P((.55, 'whoosh', .4),)),
    dict(say="[flat] I can't walk slowly. [n] I've been told off three hundred times.", fn=s_told, music=1.0, pad=.2, sfx=P((.45, 'buzz', .35),)),
    dict(say="[flat] I get a fine every week.", fn=s_fine, music=1.0, pad=.15, sfx=P((.1, 'cash', .4),)),
    dict(say="[n] But one day, at the top of Steep Hill, [drama] Mrs Jenkins lets go of the pram.", fn=s_hill, music=.8, pad=.2, sfx=P((.55, 'boom', .45), (.7, 'whoosh', .4))),
    dict(say="[flat] The baby's still in it.", fn=s_baby, music=1.0, pad=.2, sfx=P((.1, 'whoosh', .4),)),
    dict(say="[n] The whole town power-walks after it.", fn=s_chase, music=1.05, pad=.2, sfx=P((.3, 'pop', .4),)),
    dict(say="[n] The fire engine comes. [flat] They push it. At walking pace.", fn=s_engine, music=1.0, pad=.2, sfx=P((.02, 'buzz', .3), (.55, 'thud', .35))),
    dict(say="[n] The pram rolls straight through the bakery. [flat] It comes out with a croissant.", fn=s_bakery, music=1.05, pad=.2, sfx=P((.4, 'snap', .5), (.42, 'thud', .45), (.75, 'ding', .45))),
    dict(say="[drama] And it's heading for the duck pond.", fn=s_pond, music=1.1, pad=.2, sfx=P((.05, 'riser', .4), (.45, 'boom', .4))),
    dict(say="[n] So I do it. [drama] I run.", fn=s_run, music=.4, pad=.2, sfx=P((.42, 'boom', .55), (.5, 'whoosh', .5))),
    dict(say="[n] The whole town gasps.", fn=s_gasp, music=.6, pad=.15, sfx=P((.05, 'huss', .4),)),
    dict(say="[n] Someone faints. [flat] It's the mayor.", fn=s_faint, music=.8, pad=.2, sfx=P((.47, 'thud', .5),)),
    dict(say="[n] I catch it at the edge of the pond. [flat] Right at the edge.", fn=s_catch, music=1.1, pad=.15, sfx=P((.36, 'thud', .5), (.5, 'cheer', .3))),
    dict(say="[n] The baby's giggling. [flat] Holding the croissant.", fn=s_giggle, music=1.0, pad=.2, sfx=P((.1, 'pop', .4),)),
    dict(say="[n] Mrs Jenkins arrives. [flat] Forty minutes later.", fn=s_jen, music=1.0, pad=.2, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] The mayor fines me. [flat] Obviously.", fn=s_fined, music=.9, pad=.15, sfx=P((.45, 'cash', .45),)),
    dict(say="[n] Then he changes the law. [up] You can run. But only to help someone.", fn=s_law, music=1.0, pad=.15, sfx=P((.05, 'ding', .45), (.4, 'cheer', .3))),
    dict(say="[n] Now the whole town runs everywhere. [flat] Helping.", fn=s_help, music=1.1, pad=.2, sfx=P((.05, 'whoosh', .4), (.45, 'pop', .4))),
    dict(say="[flat] Except Grandad. He's still walking to the bus. [flat] The bus still waits.", fn=s_except, music=1.0, pad=.2, sfx=P((.45, 'ding', .4),)),
    dict(say="[q] Would you have run?", fn=s_end, music=1.0, pad=.35, sfx=P((.1, 'ding', .4),)),
]
