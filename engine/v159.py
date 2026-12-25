"""Short 159 — 'In this town, on Christmas Day, everyone plays snakes and ladders. Real snakes. Real ladders.' (giant board in the town square). Dad landed on the big snake in 2019 and slid all the way to the next town; Nan rolled a six in 1987 and is still climbing; Mr Hale lands on a snake every year on purpose (only fun he has). Sid (10) has never rolled a six, so he's never started: he sits on square one, where all the snakes end, and shares his sandwiches with the big one, Sue. This year the mayor brings golden dice (six, six, six), climbs every ladder, stands on 99: whoever wins names the town, he wants Mayorton. Grandad, the vicar, Mr Hale: snake, snake, snake (Hale delighted). Sid's last roll: a one. But Sue's head is on 99, right under the mayor: Sid whistles and rides up the snake. 'You can't go up a snake!' 'Nobody ever asked.' Sue sneezes, the mayor slides to the next town (Dad waves). Square 100, Sid names the town: it's called Sue now. 'Snakes or ladders?' ~85s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v21 import GRANDAD
from v17 import HALE
from v19 import pop
from v64 import tag, st, day_env
from v109 import MAYOR
from v130 import VIC
from v104 import hall

OUTFILE = 'Short 159 - Real Snakes And Ladders.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1590; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'twenty nineteen.': '2019.', 'nineteen eighty seven.': '1987.', "I'm ten.": "I'm 10.", 'ninety nine.': '99.', 'one hundred.': '100.', 'Six.': '6.', 'a six': 'a 6', 'a one.': 'a 1.'}
HIGHLIGHT = ['snakes', 'ladders.', 'snake', 'snake.', 'town.', 'climbing.', 'purpose.', 'fun', 'sid.', 'six.', 'sue.', 'sandwiches', 'golden', 'dice.', 'mayorton.',
             'one.', 'ninety', 'nine.', 'up', 'asked.', 'sneezed.', 'waved.', 'won.', 'hundred.', 'comments.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'], hat=('beanie', hexc('d42a2a'))); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None); HALE0 = dict(HALE)
SID = dict(skin=SKIN2, shirt=hexc('f07a20'), sleeve=hexc('f07a20'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('3a2a1d'), 'flat'), hat=('beanie', hexc('2e6ad0')), scale=.8, seed=1591)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
SHIRTS = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b']
def folk(i):
    r = random.Random(1595 + i); h = r.choice([('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('888888', 'bun')])
    return dict(skin=r.choice([SKIN, SKIN2, SKIN3, YELLOW]), shirt=hexc(r.choice(SHIRTS)), pants=hexc(r.choice(['2f3a4a', '3a3a3a', '5a4a3a', '1e3a6e'])), hair=(hexc(h[0]), h[1]), seed=1595 + i,
                scale=r.uniform(.85, 1.0), hat=('santa', hexc('d42a2a')) if i % 3 == 0 else None)

# ---------- board: 10 x 10 tiles, square 1 front-left, 100 back-left ----------
TS = 1.6
def tile_pos(n):
    n -= 1; j = n // 10; i = n % 10
    if j % 2: i = 9 - i
    return (-7.2 + TS * i, 4.0 - TS * j)
COLS = [hexc(c) for c in ('e84c4c', 'f6f0e0', '3f8ae0', 'f6f0e0', 'f0c430', 'f6f0e0', '57c25a', 'f6f0e0')]
def board():
    o = []
    for n in range(1, 101):
        x, z = tile_pos(n); o.append(box(M(T(x, .05, z), S(TS - .06, .1, TS - .06)), COLS[(n * 3 + (n // 10)) % len(COLS)], 0, .02))
    return o
def ladder(x, z, h, lean=.12, w=1.3, yaw=0.0):
    m = M(T(x, 0, z), Ry(yaw), Rx(-lean)); c = hexc('b5843a')
    o = [box(M(m, T(q * w / 2, h / 2, 0), S(.16, h, .16)), c, 0, .03) for q in (-1, 1)]
    return o + [box(M(m, T(0, .6 + k * .9, 0), S(w, .12, .12)), c, 0, .02) for k in range(int((h - .6) / .9))]

# ---------- Sue the snake ----------
MAIN = [tile_pos(99), (-2.0, -8.6), (3.0, -7.2), (5.6, -4.2), (2.2, -1.6), (-3.0, 0.0), (-5.6, 2.4), tile_pos(1)]
HOME = [(-6.0, 2.6), (-4.4, 1.0), (-1.0, -.8), (3.0, -3.4), (5.0, -6.2), (1.0, -8.0), tile_pos(99)]  # head down at Sid, tail up at 99
def path_pts(ctrl, step=.42):
    pts = []
    for (ax, az), (bx, bz) in zip(ctrl, ctrl[1:]):
        L = math.hypot(bx - ax, bz - az); n = max(1, int(L / step))
        pts += [(lerp(ax, bx, k / n), lerp(az, bz, k / n)) for k in range(n)]
    return pts + [ctrl[-1]]
def at(ctrl, s):
    """point along the path, s 0 = head end, 1 = tail end; returns (x, z, yaw of travel towards tail)"""
    p = path_pts(ctrl, .2); i = min(len(p) - 2, max(0, int(s * (len(p) - 1))))
    (ax, az), (bx, bz) = p[i], p[i + 1]
    return ax, az, math.atan2(bx - ax, bz - az)
GR = hexc('3fa34d'); YL = hexc('f0d040')
def head(m, t, mood='smile', sneeze=0.0):
    o = [ball(M(m, S(1.7, 1.2, 2.0)), GR, .05)]
    for q in (-1, 1):
        o += [ball(M(m, T(q * .48, .45, .62), S(.5)), WHITE, .2), ball(M(m, T(q * .5, .45 + (-.08 if sneeze > .5 else 0), .84), S(.24, .24 if sneeze < .5 else .08, .2)), hexc('111111'))]
    if mood == 'smile': o += [box(M(m, T(0, -.22, .96), S(.8, .08, .08)), hexc('2a5a2a'), 0, .03)]
    else: o += [ball(M(m, T(0, -.2, .95), S(.5, .4, .2)), hexc('2a1010'))]
    k = .5 + .5 * math.sin(t * 6)
    o += [box(M(m, T(0, -.3, 1.0 + .25 * k), S(.12, .05, .5)), hexc('d42a2a'), .2, 0)]
    return o
def snake(t, ctrl=MAIN, mood='smile', sneeze=0.0, lift=1.7):
    p = path_pts(ctrl); o = []; n = len(p)
    for i, (x, z) in enumerate(p):
        r = lerp(.8, .32, i / n); w = .08 * math.sin(t * 3 - i * .4)
        o.append(ball(M(T(x + w, r, z), S(r * 2)), YL if (i // 3) % 2 else GR, .05))
    (hx, hz), (nx, nz) = p[0], p[2]
    yaw = math.atan2(hx - nx, hz - nz) if ctrl is not MAIN else .15; jerk = .5 * math.sin(sneeze * math.pi) if sneeze else 0
    o += [ball(M(T(hx, 1.25, hz), S(1.3)), GR, .05)]
    return o + head(M(T(hx, lift + jerk, hz), Ry(yaw + .35 * math.sin(t * .8)), Rx(-jerk)), t, mood, sneeze)
def rider(ctrl, s, sty, pose, t, up=0.0):
    x, z, yaw = at(ctrl, s)
    return character(M(T(x, lerp(.95, .55, s) + up, z), Ry(.25)), sty, dict(SIT, **pose), t)
def die(m, n=6, col=WHITE, pip=hexc('111111')):
    o = [box(M(m, S(1.0)), col, .25 if col != WHITE else 0, .15)]
    P = {1: [(0, 0)], 2: [(-.25, .25), (.25, -.25)], 3: [(-.25, .25), (0, 0), (.25, -.25)], 4: [(-.25, .25), (.25, .25), (-.25, -.25), (.25, -.25)],
         5: [(-.25, .25), (.25, .25), (0, 0), (-.25, -.25), (.25, -.25)], 6: [(-.25, .27), (.25, .27), (-.25, 0), (.25, 0), (-.25, -.27), (.25, -.27)]}[n]
    return o + [ball(M(m, T(x, y, .5), S(.17, .17, .06)), pip) for x, y in P]
def gold(n): return lambda h: die(M(h, T(0, -.3, .5), S(.7)), n, hexc('e8b830'))
def wdie(n): return lambda h: die(M(h, T(0, -.3, .5), S(.7)), n)
def sandwich(h): return [box(M(h, T(0, -.3, .5), S(.8, .14, .8)), hexc('f0d8a0'), 0, .05), box(M(h, T(0, -.2, .5), S(.82, .08, .82)), hexc('6ab04a'), 0, .02), box(M(h, T(0, -.1, .5), S(.8, .14, .8)), hexc('f0d8a0'), 0, .05)]
def town(t, extra=True):
    o = ground(hexc('e8eef6')) + hall(0, -19, t, lit=False) + snow(t, (0, 0, 0), 14, 18) + board()
    o += tree_pine(-12, -12, 1.4, lights=True, t=t, snow=True) + tree_pine(12, -11, 1.3, lights=True, t=t, snow=True)
    if extra: o += ladder(-9.6, -1.0, 10, yaw=.3) + ladder(9.6, -6.0, 12, yaw=-.3) + ladder(9.4, 2.4, 8, yaw=-.2)
    return o
def follow(x, z, sg, a=40, b=36, h=5.0, dx=.3, up=.42, m=1.3, w=1.2):
    return frame_cam([(x - w, 0, z), (x + w, 0, z)], (dx, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h * 1.3)
def clouds(t, y0=16):
    r = random.Random(7); return [ball(M(T(r.uniform(-9, 9), y0 + r.uniform(0, 10), r.uniform(-8, -2)), S(r.uniform(2.5, 4.5), r.uniform(1.4, 2.2), r.uniform(2, 3))), WHITE, .25) for _ in range(9)]
def denv(): return day_env()

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = town(t) + snake(t)
    for i, n in enumerate((5, 18, 31, 44, 57, 66)):
        x, z = tile_pos(n); items += character(M(T(x, .1, z), Ry(.2 * math.sin(i))), folk(i), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .4) if i % 2 else (.1, .05)), t)
    c = cam_lerp(((0, 16, 20), (0, 1.0, -3.5)), ((0, 13, 17), (0, 1.0, -3.5)), ease(sg), (48, 46))
    ov = [st('SNAKES AND LADDERS', t, .05, size=86, y=300, rot=-3)] + ([st('REAL SNAKES. REAL LADDERS.', t, d * .55, size=60, y=440, bg=(40, 150, 80))] if sg > .55 else [])
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; s = lerp(.02, .95, ease(sg)); x, z, _ = at(MAIN, s)
    items = town(t) + snake(t) + rider(MAIN, s, DAD0, dict(mouth='shock', eyes='wide', larm=(2.4, .8), rarm=(2.4, .8)), t)
    ov = [tag('DAD', 300, size=100), st('2019', t, .1, size=90, y=440, bg=(20, 20, 30))] + ([st('NEXT TOWN  >>>', t, d * .6, size=80, y=580, bg=(200, 40, 40))] if sg > .6 else [])
    return dict(items=items, cam=follow(x, z, sg, 44, 40, 6.6), env=denv(), ov=ov, cap_y=1600, shake=.03)
def s_nan(t, d, G):
    sg = t / d; y = 12 + sg * 1.2; c = (.5 + .5 * math.sin(t * 5))
    items = ground(hexc('e8eef6')) + board() + ladder(0, -2.6, 46, lean=0) + clouds(t, 18)
    items += character(M(T(0, y, -2.2)), NAN0, dict(mouth='grin', eyes='happy', larm=(lerp(2.4, 2.9, c), .25), rarm=(lerp(2.9, 2.4, c), .25), lleg=-.6 * c, rleg=-.6 * (1 - c)), t)
    cc = cam((0, y + 1.0, 9.5), (0, y + 3.4, -2.2), 50)
    return dict(items=items, cam=cc, env=denv(), ov=[tag('NAN', 300, size=100), st('1987', t, .1, size=90, y=440, bg=(20, 20, 30))] + ([st('STILL CLIMBING', t, d * .5, size=86, y=580, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; s = lerp(.2, .75, sg); x, z, _ = at(MAIN, s)
    items = town(t) + snake(t) + rider(MAIN, s, HALE0, dict(mouth='grin', eyes='happy', larm=(2.4, .8), rarm=(2.4, .8)), t)
    return dict(items=items, cam=follow(x, z, sg, 42, 38, 6.6), env=denv(), ov=[tag('MR HALE', 300, size=100)] + ([st('ON PURPOSE', t, d * .3, size=96, y=440, bg=(40, 150, 80))] if sg > .3 else []) + ([st('"WHEEEE"', t, d * .7, size=80, y=580, bg=(240, 140, 30))] if sg > .7 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; x, z = tile_pos(1)
    items = town(t) + snake(t) + character(M(T(x, .1, z), Ry(.25)), SID, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.3, .3), rprop=wdie(3)), t)
    items += character(M(T(x + 3.2, .1, z - 1.0), Ry(-.4)), folk(7), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .3), rprop=wdie(6)), t)
    ov = [tag('SID, 10', 300, size=100)] + ([st('YOU NEED A 6 TO START', t, d * .3, size=66, y=440, bg=(40, 120, 220))] if sg > .3 else []) + ([st('NEVER ROLLED A 6', t, d * .7, size=80, y=580)] if sg > .7 else [])
    return dict(items=items, cam=follow(x + 1.6, z, sg, 40, 36, 5.0), env=denv(), ov=ov, cap_y=1600)
def s_sue(t, d, G):
    sg = t / d; x, z = tile_pos(1)
    items = town(t, False) + snake(t, HOME, 'open' if (t * 1.5) % 1 < .5 else 'smile', lift=1.8)
    items += character(M(T(x, .1, z + .4), Ry(.7)), SID, dict(SIT, mouth='grin', eyes='happy', larm=(.6, .3), rarm=(1.3, .3), rprop=sandwich), t)
    return dict(items=items, cam=follow(x + 1.0, z - .6, sg, 40, 36, 4.0, dx=.5), env=denv(), ov=[tag('SQUARE 1', 300, size=90)] + ([st('THIS IS SUE', t, d * .55, size=100, y=440, bg=(40, 150, 80))] if sg > .55 else []), cap_y=1600)
def s_gold(t, d, G):
    sg = t / d; x, z = tile_pos(45); k = min(2, int(sg * 3))
    items = town(t) + snake(t) + character(M(T(x, .1, z), Ry(-.2)), MAYOR, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6 + .6 * math.sin(t * 9), .3), rprop=gold(6)), t)
    ov = [tag('THE MAYOR', 300, size=100)] + [st('6!', t, d * (.4 + .18 * i), size=130, y=470, bg=(230, 180, 40), rot=-6 + 6 * i) for i in range(3) if sg > .4 + .18 * i]
    return dict(items=items, cam=follow(x, z, sg, 40, 34, 5.0), env=denv(), ov=ov, cap_y=1600)
def mayor99(t, mood='grin', arms=(.1, .05)):
    x, z = tile_pos(99); return character(M(T(x, 2.25, z + .1), Ry(.3)), MAYOR, dict(mouth=mood, eyes='happy' if mood == 'grin' else 'wide', larm=arms, rarm=(1.4, .4) if mood == 'grin' else arms), t)
def s_99(t, d, G):
    sg = t / d; x, z = tile_pos(99)
    items = town(t) + snake(t) + mayor99(t)
    ov = [st('SQUARE 99', t, .05, size=96, y=300, bg=(20, 20, 30))] + ([tag('WINNER NAMES THE TOWN', 440, size=66)] if sg > .35 else []) + ([st('"MAYORTON"', t, d * .72, size=96, y=580, bg=(200, 40, 40))] if sg > .72 else [])
    return dict(items=items, cam=follow(x, z, sg, 42, 37, 7.4, dx=.4), env=denv(), ov=ov, cap_y=1600)
def s_snakes(t, d, G):
    sg = t / d; items = town(t) + snake(t)
    who = [(GRAN, 'shock'), (VIC, 'shock'), (HALE0, 'grin')]; k = min(2, int(sg * 3)); s0 = (sg * 3) % 1
    sty, mood = who[k]; s = lerp(.15, .8, s0); x, z, _ = at(MAIN, s)
    items += rider(MAIN, s, sty, dict(mouth=mood, eyes='happy' if mood == 'grin' else 'wide', larm=(2.4, .8), rarm=(2.4, .8)), t)
    names = ['GRANDAD', 'THE VICAR', 'MR HALE']
    ov = [tag(names[k], 300, size=90), st('SNAKE.', t, d * k / 3 + .1, size=110, y=440, bg=(40, 150, 80), rot=-4 + 4 * k)] + ([st('NEVER BEEN HAPPIER', t, d * .85, size=66, y=580, bg=(240, 140, 30))] if sg > .85 else [])
    return dict(items=items, cam=follow(x, z, s0, 42, 40, 6.6), env=denv(), ov=ov, cap_y=1600)
def s_roll(t, d, G):
    sg = t / d; x, z = tile_pos(1); rolling = sg < .55
    items = town(t) + snake(t) + character(M(T(x, .1, z), Ry(.25)), SID, dict(mouth='flat' if rolling else 'shock', eyes='tired' if rolling else 'wide', larm=(.1, .05), rarm=(1.2, .3)), t)
    if rolling:
        k = sg / .55; items += die(M(T(x + 1.6 * k, 1.0 + 2.5 * math.sin(k * math.pi), z + .8), Rx(t * 11), Ry(t * 7), S(.8)), 3)
    else: items += die(M(T(x + 1.6, .45, z + .8), Ry(.3), S(.8)), 1)
    ov = [tag('LAST ROLL OF THE DAY', 300, size=70)] + ([st('1', t, d * .55, size=170, y=470, bg=(20, 20, 30))] if not rolling else [])
    return dict(items=items, cam=follow(x + .8, z, sg, 40, 34, 4.4), env=denv(), ov=ov, cap_y=1600)
def s_head(t, d, G):
    sg = t / d; x, z = tile_pos(99)
    items = town(t) + snake(t) + mayor99(t)
    return dict(items=items, cam=follow(x, z, sg, 40, 35, 7.4, dx=.6, up=.25), env=denv(), ov=[st("SUE'S HEAD", t, .1, size=96, y=300, bg=(40, 150, 80))] + ([tag('RIGHT UNDER THE MAYOR', 440, size=66)] if sg > .4 else []), cap_y=1600)
def s_ride(t, d, G):
    sg = t / d; s = lerp(.95, .05, ease(sg)); x, z, _ = at(MAIN, s)
    items = town(t) + snake(t) + rider(MAIN, s, SID, dict(mouth='grin', eyes='happy', larm=(2.4, .8), rarm=(2.4, .8)), t) + mayor99(t, 'shock', (2.3, .5))
    ov = [tag('I WHISTLED', 300, size=90)] + ([st('UP THE SNAKE', t, d * .45, size=96, y=440, bg=(40, 150, 80))] if sg > .45 else [])
    return dict(items=items, cam=follow(x, z, sg, 44, 40, 6.6, dx=-.3), env=denv(), ov=ov, cap_y=1600, shake=.02)
def s_cant(t, d, G):
    sg = t / d; x, z = tile_pos(99); b = sg > .5
    items = town(t) + snake(t) + mayor99(t, 'open' if not b else 'shock', (2.3, .5) if not b else (.1, .05))
    items += character(M(T(x - 2.4, 1.0, z + 1.4), Ry(.5)), SID, dict(SIT, mouth='smile', eyes='happy', larm=(.6, .3), rarm=(.6, .3), talk=1 if b else 0), t)
    q = [(ui.stamp('"YOU CAN\'T GO UP A SNAKE!"', bg=(255, 252, 235), fg=(20, 20, 20), size=58, rot=0), 540, 300, 1.0, pop(t, .1))]
    q += [(ui.stamp('"NOBODY EVER ASKED."', bg=(40, 150, 80), fg=(255, 255, 255), size=70, rot=0), 540, 440, 1.0, pop(t, d * .5))] if b else []
    return dict(items=items, cam=follow(x - 1.0, z + .6, sg, 40, 36, 7.4, dx=.4, w=1.8), env=denv(), ov=q, cap_y=1600)
def s_sneeze(t, d, G):
    sg = t / d; ach = min(1, sg / .3); s = lerp(.03, .97, ease(max(0, (sg - .3) / .7)))
    items = town(t) + snake(t, sneeze=ach if sg < .45 else 0)
    items += rider(MAIN, s, MAYOR, dict(mouth='shock', eyes='wide', larm=(2.4, .8), rarm=(2.4, .8)), t) if sg > .3 else mayor99(t, 'shock', (2.3, .5))
    tx, tz = tile_pos(1); items += character(M(T(tx - 1.6, .1, tz + 1.4), Ry(.4)), DAD0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.7, .4 + .4 * math.sin(t * 8))), t) if sg > .6 else []
    ov = [st('ACHOO!', t, .05, size=130, y=300, bg=(40, 150, 80))] + ([tag('NEXT TOWN', 440, size=80)] if sg > .45 else []) + ([st('DAD WAVED', t, d * .75, size=86, y=580, bg=(200, 40, 40))] if sg > .75 else [])
    return dict(items=items, cam=cam((0, 15, 19), (-1, 1.0, -3.0), 48), env=denv(), ov=ov, cap_y=1600, flash=.5 if .26 < sg < .32 else 0, shake=.05 if sg < .4 else 0)
def s_win(t, d, G):
    sg = t / d; x, z = tile_pos(100)
    items = town(t) + snake(t) + character(M(T(x, .1, z), Ry(.2)), SID, dict(mouth='grin', eyes='happy', larm=(2.7, .5), rarm=(2.7, .5), jump=.5 * abs(math.sin(t * 6))), t)
    for i, (dx, dz) in enumerate(((2.4, -1.2), (4.4, -2.2), (-2.4, -1.4), (6.2, -1.0))):
        items += character(M(T(x + dx, .1, z + dz), Ry(-.4)), (GRAN, NAN0, VIC, folk(2))[i], dict(mouth='grin', eyes='happy', larm=(2.5, .5), rarm=(2.5, .5)), t)
    return dict(items=items, cam=follow(x + 1.2, z - .6, sg, 42, 38, 5.5, dx=.15, w=2.8), env=denv(), ov=[st('SQUARE 100', t, .05, size=100, y=300, bg=(230, 180, 40))] + ([st('I WON', t, d * .35, size=120, y=440, bg=(200, 40, 40))] if sg > .35 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; x, z = tile_pos(1)
    items = town(t, False) + snake(t, HOME, lift=1.8) + character(M(T(x + .2, .1, z + .4), Ry(.6)), SID, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .5)), t)
    ov = [(ui.stamp('WELCOME TO SUE', bg=(40, 150, 80), fg=(255, 255, 255), size=86, rot=0), 540, 300, 1.0, pop(t, .05))] + ([tag('SNAKES OR LADDERS?', 440, size=76, dark=True)] if sg > .45 else [])
    return dict(items=items, cam=follow(x + 1.0, z - .6, sg, 40, 36, 4.2, dx=.5), env=denv(), ov=ov, cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, on Christmas Day, everyone plays snakes and ladders. [flat] Real snakes. Real ladders.", fn=s_hook, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.55, 'boom', .6))),
    dict(say="[n] Dad landed on the big snake in twenty nineteen. [flat] He slid all the way to the next town.", fn=s_dad, music=1.0, pad=.3, sfx=P((.1, 'whoosh', .5), (.6, 'sad_trombone', .3))),
    dict(say="[n] Nan rolled a six in nineteen eighty seven. [flat] She's still climbing.", fn=s_nan, music=1.0, pad=.3, sfx=P((.1, 'ding', .4), (.5, 'riser', .3))),
    dict(say="[n] Mr Hale lands on a snake every year. [flat] On purpose. It's the only fun he has.", fn=s_hale, music=1.0, pad=.3, sfx=P((.05, 'whoosh', .5), (.7, 'cheer', .3))),
    dict(say="[up] Me? I'm Sid. I'm ten. [n] You need a six to start. [flat] I've never rolled a six.", fn=s_me, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.7, 'sad_trombone', .3))),
    dict(say="[n] So I sit on square one, where all the snakes end. [flat] I share my sandwiches with the big one. Her name's Sue.", fn=s_sue, music=.8, pad=.35, sfx=P((.55, 'ding', .4),)),
    dict(say="[drama] But this year, the mayor brought golden dice. [flat] Six. Six. Six.", fn=s_gold, music=1.0, pad=.3, sfx=P((.4, 'cash', .5), (.58, 'cash', .5), (.76, 'cash', .5))),
    dict(say="[n] He climbed every ladder. Now he's on ninety nine. [n] Whoever wins gets to name the town. [flat] He wants Mayorton.", fn=s_99, music=1.0, pad=.3, sfx=P((.02, 'boom', .4), (.72, 'scratch', .4))),
    dict(say="[n] Grandad rolled. Snake. The vicar rolled. Snake. [flat] Mr Hale rolled. Snake. He's never been happier.", fn=s_snakes, music=1.0, pad=.3, sfx=P((.05, 'whoosh', .4), (.38, 'whoosh', .4), (.71, 'whoosh', .4), (.86, 'cheer', .3))),
    dict(say="[n] Last roll of the day. Me. [drama] I rolled... a one.", fn=s_roll, music=.5, pad=.4, sfx=P((.1, 'riser', .4), (.55, 'thud', .6))),
    dict(say="[flat] But Sue's head was on square ninety nine. [n] Right under the mayor.", fn=s_head, music=.6, pad=.3, sfx=P((.05, 'ding', .4),)),
    dict(say="[n] I whistled. Sue gave me a ride. [up] Up the snake.", fn=s_ride, music=1.1, pad=.3, sfx=P((.02, 'whoosh', .5), (.45, 'riser', .4))),
    dict(say="[q] The mayor said, you can't go up a snake! [flat] I said, nobody ever asked.", fn=s_cant, music=.8, pad=.35, sfx=P((.5, 'pop', .4),)),
    dict(say="[n] Sue sneezed. [n] The mayor slid all the way to the next town. [flat] Dad waved.", fn=s_sneeze, music=1.0, pad=.35, sfx=P((.2, 'boom', .6), (.35, 'whoosh', .5), (.75, 'ding', .4))),
    dict(say="[up] Square one hundred. I won. [n] I got to name the town.", fn=s_win, music=1.1, pad=.3, sfx=P((.02, 'cheer', .5), (.35, 'ding', .4))),
    dict(say="[flat] It's called Sue now. [q] Snakes or ladders? Tell me in the comments.", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5),)),
]
