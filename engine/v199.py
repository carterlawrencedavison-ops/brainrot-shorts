"""Short 199 — 'In this town, whatever you draw comes to life. Exactly how you drew it.' Dad drew himself a sports car with square wheels (he bumps to work: thud, thud, thud); Nan drew a cat in 1971 with really long legs (it looks in the upstairs windows); Mr Hale drew a teaching assistant, a stick man, who marks the homework (everyone gets a smiley face). Alfie (10) is the worst drawer in town: his dog is a potato with legs, called Potato. But one day his little sister draws a monster: a massive one, purple crayon, three eyes, ten arms. It stomps through town, sits on the church, eats Dad's car (square wheels and all). The best artists in town draw knights and a tank, perfect drawings: it eats those too. Everyone looks at Alfie. He draws the only thing he can, a wobbly friend: another potato, a really big one. The monster stops, looks... and they play fetch. It wasn't angry, it was lonely. Now it lives in our garden. It's called Gary. 'What would you draw? Careful. In this town...' ~75s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import DAD, NAN, MUM, bedroom, lounge
from v17 import HALE, classroom, class_env, kids
from v19 import pop
from v64 import tag, st, folk
from v94 import house
from v186 import town, tree
from v195 import hicpop, ienv, denv, fcm

OUTFILE = 'Short 199 - Whatever You Draw Comes To Life.mp4'
HOOK = None
MUSIC = 'party'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1990; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen seventy one.': '1971.', 'Three eyes.': '3 eyes.', 'Ten arms.': '10 arms.'}
HIGHLIGHT = ['draw', 'drew', 'life.', 'exactly', 'car.', 'square', 'wheels.', 'thud.', 'cat', '1971.', 'long.', 'upstairs', 'stick', 'man.', 'homework.', 'smiley',
             'alfie.', 'worst', 'potato', 'potato.', 'sister', 'monster.', 'massive', 'purple', 'crayon.', '3', '10', 'arms.', 'eyes.', 'stomps', 'church.', 'eats',
             'knights.', 'tank.', 'perfect', 'too.', 'me.', 'wobbly', 'friend.', 'big', 'fetch.', 'angry.', 'lonely.', 'garden.', 'gary.', 'careful.', 'stops.']

# ---------- cast ----------
DAD0 = dict(DAD, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt'])
ALFIE = dict(skin=SKIN, shirt=hexc('2f8fe0'), sleeve=hexc('2f8fe0'), stripe=hexc('ffd23a'), pants=hexc('2b3a5a'), shoes=hexc('e83a3a'), hair=(hexc('c0602a'), 'spiky'), scale=.8, seed=1991)
SIS = dict(skin=SKIN, shirt=hexc('ff6ab0'), sleeve=hexc('ff6ab0'), stripe=WHITE, pants=hexc('8a3ad8'), shoes=hexc('ffd23a'), hair=(hexc('c0602a'), 'bun'), scale=.65, seed=1992)
def beret(hd): return [ball(M(hd, T(.2, 1.25, 0), Rz(-.25), S(1.7, .5, 1.6)), hexc('1a1a2a')), cyl(M(hd, T(.3, 1.55, 0), S(.12, .3, .12)), hexc('1a1a2a'))]
ART = [folk(31, head_extra=beret), folk(36, head_extra=beret, hair=(hexc('d9a441'), 'long')), folk(42, head_extra=beret)]
def helmet(hd): return [ball(M(hd, T(0, .45, -.15), S(1.75, 1.6, 1.6)), hexc('b8bcc4'), .15), box(M(hd, T(0, 1.4, -.2), S(.2, .8, 1.2)), hexc('d42a2a'), .1, .05)]
KNIGHT = dict(skin=SKIN, shirt=hexc('b8bcc4'), sleeve=hexc('9aa0a8'), stripe=hexc('d42a2a'), pants=hexc('8a9098'), shoes=hexc('6a7078'), hair=(hexc('3a2a1a'), 'flat'), head_extra=helmet, seed=1993)
def KN(i): return dict(KNIGHT, skin=(SKIN, SKIN2, SKIN3)[i % 3], seed=1993 + i)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (140, 60, 210); NAVY = (30, 40, 90); ORNG = (240, 120, 20); BRWN = (150, 100, 50)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def crayon_h(col):
    return lambda h: [cyl(M(h, T(0, -.2, .45), Rx(1.2), S(.22, 1.1, .22)), col, .1), cyl(M(h, T(0, -.2, .45), Rx(1.2), T(0, .6, 0), S(.12, .2, .12)), col, .1)]
def boil(t, rate=7): return int(t * rate)

# ---------- crayon creatures ----------
MP = hexc('8a3ad8'); MPD = hexc('5a1aa0'); MPL = hexc('b070f0')
def googly(m, r, t, look=(0.0, 0.0), seed=0, wild=1.0):
    """big googly eye (white ball + black pupil that jiggles), facing +z; r = eye diameter"""
    jx = look[0] + .12 * wild * math.sin(t * 9 + seed * 2.3); jy = look[1] + .1 * wild * math.cos(t * 11 + seed)
    return [ball(M(m, S(r, r, r * .6)), WHITE, .12), ball(M(m, T(jx * r * .5, jy * r * .5, r * .28), S(r * .5, r * .5, r * .2)), BLACK)]
def monster(m, t, s=1.0, mood='angry', jaw=0.0, arms='wave', step=0.0, sit=False, look=(0.0, 0.0), hold=None, eyes='open'):
    """sister's scribbly purple crayon monster, three googly eyes, ten stick arms; feet at local origin facing +z, ~11 tall at s=1.
    mood: angry | happy | sad; jaw 0..1 (mouth open); arms: wave | up | hug | reach; step: stomp amount; hold: items at the mouth (built in local space)"""
    m = M(m, S(s)); o = []
    st_ = abs(math.sin(t * 5)) * step
    b = M(m, T(0, (-1.6 if sit else 0) + .5 * st_, 0), Rz(.05 * math.sin(t * 5) * step))
    # legs
    for q in (-1, 1):
        if sit:
            o += [cyl(M(b, T(q * 1.7, 2.0, 1.6), Rx(math.pi / 2), S(1.5, 3.0, 1.5)), MPD), ball(M(b, T(q * 1.7, 2.0, 3.2), S(1.9, 1.6, 1.2)), MPD)]
        else:
            lift = .9 * max(0, math.sin(t * 5 + (q > 0) * math.pi)) * step
            o += [cyl(M(b, T(q * 1.7, 1.2 + lift / 2, 0), S(1.5, 2.4, 1.5)), MPD), ball(M(b, T(q * 1.7, .45 + lift, .4), S(2.2, 1.0, 2.6)), MPD)]
    # lumpy body
    o.append(ball(M(b, T(0, 5.6, 0), S(7.0, 7.4, 5.4)), MP, .04))
    for i, (x, y, r) in enumerate(((-3.0, 7.6, 2.4), (3.0, 7.4, 2.6), (-3.3, 4.2, 2.6), (3.2, 4.0, 2.4), (-1.6, 9.0, 2.4), (1.8, 9.1, 2.2), (0, 2.4, 3.0), (-2.2, 2.6, 2.2), (2.3, 2.7, 2.0))):
        o.append(ball(M(b, T(x, y, -.2), S(r, r, r * .9)), MP if i % 3 else MPL, .04))
    # scribble strokes (boil every few frames like a hand-drawn cartoon)
    r = random.Random(boil(t) * 31 + 7)
    for i in range(34):
        x = r.uniform(-3.0, 3.0); y = r.uniform(2.4, 9.0)
        u = 1 - (x / 3.5) ** 2 - ((y - 5.6) / 3.7) ** 2
        if u <= .05: continue
        z = 2.7 * math.sqrt(u) + .05
        o.append(box(M(b, T(x, y, z), Rz(r.uniform(-1.2, 1.2)), S(.14, r.uniform(.9, 2.0), .08)), MPD if i % 3 else MPL, .05, 0))
    # scribble hair spikes
    for i in range(7):
        a = -.9 + i * .3 + .06 * math.sin(t * 6 + i)
        o.append(cyl(M(b, T(math.sin(a) * 3.0, 5.6 + math.cos(a) * 3.6, 0), Rz(-a), T(0, .7, 0), S(.22, 1.6, .22)), MPD))
    # three googly eyes
    for k, (x, y) in enumerate(((-1.7, 7.3), (0, 8.2), (1.7, 7.3))):
        if eyes == 'closed':
            o += [box(M(b, T(x, y, 2.5), S(1.3, .2, .2)), BLACK, 0, .03)]
        else:
            o += googly(M(b, T(x, y, 2.35)), 1.65 if k != 1 else 1.9, t, look, k)
        if mood == 'angry': o.append(box(M(b, T(x, y + 1.15, 2.6), Rz((.45 if x < 0 else -.45) if x else 0), S(1.4, .28, .2)), BLACK, 0, .03))
        if mood == 'sad': o.append(box(M(b, T(x, y + 1.1, 2.6), Rz((-.4 if x < 0 else .4) if x else 0), S(1.2, .22, .2)), BLACK, 0, .03))
    # mouth
    if mood == 'happy' and jaw < .1:
        for i in range(7):
            a = -1.0 + i / 3; o.append(box(M(b, T(math.sin(a) * 1.6, 4.9 - math.cos(a) * .9 + .9, 2.62), Rz(a), S(.65, .26, .2)), hexc('3a0a2a'), 0, .03))
    elif mood == 'sad' and jaw < .1:
        for i in range(5):
            a = -.8 + i * .4; o.append(box(M(b, T(math.sin(a) * 1.3, 4.0 + math.cos(a) * .6, 2.62), Rz(-a), S(.6, .24, .2)), hexc('3a0a2a'), 0, .03))
    else:
        mh = .7 + 2.0 * jaw
        o.append(ball(M(b, T(0, 4.7 - mh * .3, 2.45), S(3.4, mh, .7)), hexc('3a0a2a')))
        o += [box(M(b, T(-1.1 + .55 * i, 4.7 + mh * .12, 2.75), S(.32, .45, .14)), WHITE, .2, .03) for i in range(5)]
        if jaw > .3: o += [box(M(b, T(-.8 + .8 * i, 4.7 - mh * .72, 2.7), S(.32, .4, .14)), WHITE, .2, .03) for i in range(3)]
    if hold: o += hold(M(b, T(0, 4.6, 3.0)))
    # ten stick arms
    for q in (-1, 1):
        for i in range(5):
            y = 3.6 + i * 1.15; sh = M(b, T(q * 3.0, y, .3))
            if arms == 'up': el = 1.0 + .25 * i + .2 * math.sin(t * 8 + i)
            elif arms == 'hug': el = -.1 + .1 * i
            elif arms == 'reach': el = .2 + .15 * i + .1 * math.sin(t * 4 + i)
            else: el = -.4 + .32 * i + .35 * math.sin(t * 4 + i * 1.3 + q)
            a1 = -q * (math.pi / 2 - el)
            fwd = .9 if arms == 'hug' else (.5 if arms == 'reach' else 0)
            L = 2.2
            o.append(cyl(M(sh, Ry(-q * fwd), Rz(a1), T(0, L / 2, 0), S(.38, L, .38)), MPD))
            el2 = M(sh, Ry(-q * fwd), Rz(a1), T(0, L, 0))
            bend = (.7 if arms == 'hug' else .5) * q * (1 if i % 2 else -1) if arms != 'hug' else q * 1.1
            o.append(cyl(M(el2, Rz(bend + .3 * math.sin(t * 6 + i)), T(0, L * .45, 0), S(.34, L * .9, .34)), MPD))
            hd = M(el2, Rz(bend + .3 * math.sin(t * 6 + i)), T(0, L * .9, 0))
            o += [ball(M(hd, S(.8)), MP)] + [cyl(M(hd, Rz(f * .6), T(0, .45, 0), S(.14, .7, .14)), MPD) for f in (-1, 0, 1)]
    return o
POT = hexc('c8a060'); POTD = hexc('9a7038')
def potato(m, t, s=1.0, mood='happy', walk=0.0, look=(0.0, 0.0), run=False, tongue=False):
    """Alfie's dog: a lumpy potato on four stick legs with googly eyes; feet at origin facing +z, ~2 tall at s=1"""
    m = M(m, S(s)); o = []
    hop = (.25 * abs(math.sin(t * 10)) if run else .08 * abs(math.sin(t * 7)) * walk)
    b = M(m, T(0, hop, 0), Rz(.06 * math.sin(t * 6) * (walk + run)))
    for qx in (-1, 1):
        for qz in (-1, 1):
            sw = (.6 if run else .45) * math.sin(t * (14 if run else 9) + (qx * qz > 0) * math.pi) * (walk + run)
            o.append(cyl(M(b, T(qx * .45, .7, qz * .35), Rx(sw), T(0, -.35, 0), S(.09, .75, .09)), (.12, .1, .08)))
            o.append(box(M(b, T(qx * .45, .7, qz * .35), Rx(sw), T(0, -.72, .1), S(.2, .08, .3)), (.12, .1, .08), 0, .02))
    o.append(ball(M(b, T(0, 1.25, 0), S(1.9, 1.2, 1.35)), POT, .05))
    for (x, y, z, r) in ((-.55, 1.55, .05, .85), (.6, 1.45, -.1, .9), (.1, 1.0, -.4, .9), (-.3, 1.1, .3, .7)):
        o.append(ball(M(b, T(x, y, z), S(r, r * .85, r)), POT, .05))
    rr = random.Random(5)
    for i in range(7):
        x = rr.uniform(-.75, .75); y = rr.uniform(.95, 1.6)
        u = 1 - (x / .95) ** 2 - ((y - 1.25) / .6) ** 2
        if u > .05: o.append(ball(M(b, T(x, y, .67 * math.sqrt(u)), S(.12, .1, .06)), POTD))
    o += googly(M(b, T(-.3, 1.72, .5)), .55, t, look, 1) + googly(M(b, T(.32, 1.75, .48)), .5, t, look, 2)
    if mood == 'happy':
        o += [box(M(b, T(q * .14, 1.12, .66), Rz(q * -.35), S(.3, .06, .05)), (.2, .08, .05), 0, .02) for q in (-1, 1)]
    else:
        o.append(ball(M(b, T(0, 1.1, .64), S(.34, .3 if mood == 'scared' else .22, .1)), (.25, .05, .05)))
    if mood == 'scared': o += [ball(M(b, T(.75, 1.75, .45), S(.14, .22, .1)), (.6, .85, 1.0), .4)]
    if tongue: o.append(ball(M(b, T(.05, .98, .68), Rx(.3), S(.18, .3, .06)), hexc('ff7a9a')))
    o.append(cyl(M(b, T(0, 1.4, -.65), Rx(-.9 + .5 * math.sin(t * 14)), T(0, .3, 0), S(.07, .6, .07)), (.12, .1, .08)))
    return o
CAT = hexc('f08a2a')
def lcat(m, t, L=5.0, look=(-.6, .1), walk=0.0):
    """Nan's 1971 crayon cat: orange ball body on very long stick legs, googly eyes; feet at origin facing +z"""
    o = []; b = M(m, T(0, L, 0))
    for qx in (-1, 1):
        for qz in (-1, 1):
            sw = .12 * math.sin(t * 5 + (qx * qz > 0) * math.pi) * walk
            o.append(cyl(M(m, T(qx * .6, L, qz * .55), Rx(sw), T(0, -L / 2, 0), S(.16, L, .16)), hexc('c05a10')))
    o.append(ball(M(b, T(0, .5, 0), S(2.2, 1.4, 1.9)), CAT, .05))
    o.append(cyl(M(b, T(0, .7, -.9), Rx(-.5 + .2 * math.sin(t * 3)), T(0, 1.0, 0), S(.16, 2.0, .16)), hexc('c05a10')))
    h = M(b, T(0, 1.7, .55))
    o += [ball(M(h, S(1.7, 1.5, 1.5)), CAT, .05)] + [box(M(h, T(q * .5, .8, 0), Rz(-q * .4), S(.45, .6, .2)), CAT, .05, .04) for q in (-1, 1)]
    o += googly(M(h, T(-.35, .15, .62)), .62, t, look, 1, .5) + googly(M(h, T(.35, .15, .62)), .62, t, look, 2, .5)
    o += [box(M(h, T(q * .55, -.3, .7), Rz(q * k * .2), S(.8, .04, .04)), (.15, .1, .05), 0, 0) for q in (-1, 1) for k in (-1, 1)]
    o += [ball(M(h, T(0, -.2, .76), S(.18, .13, .1)), hexc('ff7a9a'))]
    return o
def stickman(m, t, pose='stand', look=0.0, pen=True, s=1.0):
    """Mr Hale's teaching assistant: a black stick man with a round white face; feet at origin facing +z, ~5 tall"""
    m = M(m, S(s)); k = (.06, .06, .07); o = []
    sw = math.sin(t * 8)
    o += [cyl(M(m, T(q * .2, 1.0, 0), Rz(q * .2), S(.12, 2.1, .12)), k) for q in (-1, 1)]
    o += [cyl(M(m, T(0, 2.9, 0), S(.13, 2.0, .13)), k)]
    if pose == 'mark':
        o += [cyl(M(m, T(.0, 3.6, 0), Rz(1.1 + .25 * sw), Rx(-.4), T(0, -.8, 0), S(.12, 1.6, .12)), k), cyl(M(m, T(0, 3.6, 0), Rz(-.6), T(0, -.8, 0), S(.12, 1.6, .12)), k)]
        hand = M(m, T(-1.2 - .2 * sw, 3.2, .7))
    else:
        o += [cyl(M(m, T(0, 3.6, 0), Rz(q * .5), T(0, -.8, 0), S(.12, 1.6, .12)), k) for q in (-1, 1)]
        hand = M(m, T(-.8, 2.2, 0))
    if pen: o += [cyl(M(hand, Rz(.5), S(.16, .9, .16)), hexc('e02020'), .2)]
    h = M(m, T(0, 4.6, 0), Ry(look))
    o += [ball(M(h, S(1.5, 1.6, 1.3)), (.98, .98, .96), .1), ball(M(h, S(1.62, 1.72, 1.2)), k)]
    o += [ball(M(h, T(q * .3, .2, .66), S(.16, .22, .06)), k) for q in (-1, 1)]
    for i in range(5):
        a = -.9 + i * .45; o.append(box(M(h, T(math.sin(a) * .42, -.2 - math.cos(a) * .18 + .02, .67), Rz(a), S(.22, .07, .04)), k, 0, 0))
    return o
def sqcar(m, t, roll=0.0, driver=None, dpose=None, col=hexc('e02a2a'), half=0.0):
    """Dad's crayon sports car: open top, square wheels (roll = wheel angle); body bumps with the corners; faces +z"""
    hw = .85; ph = (roll % (math.pi / 2)) - math.pi / 4
    y0 = hw * math.sqrt(2) * math.cos(ph)
    o = []; b = M(m, T(0, y0 - hw + .1, 0))
    o += [box(M(b, T(0, 1.55, 0), S(4.0, 1.2, 7.6)), col, .03, .3), box(M(b, T(0, 1.3, 3.2), S(3.8, .9, 1.4)), col, .03, .3)]
    o += [box(M(b, T(0, 2.6, .9), Rx(-.45), S(3.4, 1.0, .08)), (.6, .8, 1.0), .3, 0), box(M(b, T(0, 2.3, -3.4), S(4.2, .2, 1.0)), col, .03, .05)]
    o += [box(M(b, T(q * 1.5, 1.2, 3.92), S(.8, .4, .05)), (1, 1, .85), .9, 0) for q in (-1, 1)] + [box(M(b, T(0, 1.7, 0), S(3.6, .6, 4.0)), hexc('2a2a30'), 0, .1)]
    o += [box(M(b, T(q * 2.03, 1.75, k * .8), S(.04, .2, 1.4)), WHITE, .3, 0) for q in (-1, 1) for k in (-1, 1)]
    for qx in (-1, 1):
        for qz in (-1, 1):
            o.append(box(M(m, T(qx * 2.0, y0 + .1, qz * 2.6), Rx(roll), S(.7, hw * 2, hw * 2)), (.08, .08, .08), 0, .04))
            o.append(box(M(m, T(qx * 2.37, y0 + .1, qz * 2.6), Rx(roll), S(.05, hw, hw)), (.7, .7, .74), .2, 0))
    if driver: o += character(M(b, T(-.9, .55, -.4)), driver, dict(SIT, **(dpose or {})), t)
    return o
def tank(m, t, s=1.0, turret=0.0):
    m = M(m, S(s)); g = hexc('5a7a3a'); gd = hexc('3e5a28')
    o = [box(M(m, T(0, 1.6, 0), S(4.4, 1.4, 7.0)), g, .03, .2), box(M(m, T(0, 2.85, -.3), Ry(turret), S(3.0, 1.2, 3.2)), g, .03, .25),
         cyl(M(m, T(0, 2.9, -.3), Ry(turret), T(0, 0, 3.0), Rx(math.pi / 2), S(.45, 4.0, .45)), gd), box(M(m, T(.8, 3.55, -.6), S(.8, .3, .8)), gd, 0, .1)]
    for q in (-1, 1):
        o += [box(M(m, T(q * 2.4, .85, 0), S(1.1, 1.7, 7.6)), (.15, .15, .15), 0, .5)]
        o += [cyl(M(m, T(q * 2.97, .85, -2.7 + i * 1.35), Rz(math.pi / 2), S(1.0, .1, 1.0)), (.5, .5, .5), .1) for i in range(5)]
    o += [box(M(m, T(q * .9, 1.6, 3.52), S(.6, .6, .04)), WHITE, .5, 0) for q in (-1, 1)]   # a star? two white flashes for "perfect"
    return o
def flower(m, t, s=1.0):
    """wonky crayon flower with a face (the hook)"""
    m = M(m, S(s), Rz(.08 * math.sin(t * 3)))
    o = [cyl(M(m, T(0, 2.0, 0), Rz(.12), S(.25, 4.0, .25)), hexc('3aa040')), box(M(m, T(.6, 1.5, 0), Rz(-.9), S(1.4, .5, .12)), hexc('3aa040'), 0, .2)]
    h = M(m, T(-.25, 4.3, 0))
    cols = [hexc(c) for c in ('ff4a6a', 'ff9a2a', '4a8aff', 'c04aff', 'ff4a6a', '2ac0a0', 'ff9a2a')]
    o += [ball(M(h, T(math.cos(i * 2 * math.pi / 7) * 1.05, math.sin(i * 2 * math.pi / 7) * 1.05, -.05), S(1.0 + .3 * (i % 2), .9, .4)), cols[i], .08) for i in range(7)]
    o += [ball(M(h, S(1.3, 1.3, .5)), hexc('ffd23a'), .1)] + googly(M(h, T(-.25, .15, .2)), .45, t, (0, 0), 3) + googly(M(h, T(.25, .15, .2)), .45, t, (0, 0), 4)
    return o + [box(M(h, T(q * .12, -.32, .26), Rz(q * -.4), S(.24, .06, .04)), (.2, .05, .05), 0, 0) for q in (-1, 1)]
def easel(x, z, yaw=0.0, paper=True):
    b = M(T(x, 0, z), Ry(yaw)); w = hexc('8a5a32')
    o = [box(M(b, T(q * 1.0, 2.4, 0), Rz(q * .12), S(.2, 4.8, .2)), w) for q in (-1, 1)] + [box(M(b, T(0, 2.3, -.8), Rx(.3), S(.2, 4.6, .2)), w), box(M(b, T(0, 2.0, .15), S(2.4, .2, .4)), w)]
    if paper: o += [box(M(b, T(0, 3.3, .12), Rx(-.08), S(2.4, 2.4, .05)), (.98, .98, .95), .15, 0)]
    return o
def paper_floor(x, z, s=1.0, scribble=None, t=0.0):
    o = [box(M(T(x, .05, z), S(2.6 * s, .04, 2.0 * s)), (.98, .98, .95), .1, 0)]
    if scribble:
        r = random.Random(boil(t, 5))
        o += [box(M(T(x + r.uniform(-.8, .8) * s, .09, z + r.uniform(-.6, .6) * s), Ry(r.uniform(0, 3.1)), S(.08, .02, .7 * s)), scribble, .1, 0) for _ in range(12)]
    return o
def church(t, sq=1.0, cx=0.0, cz=-6.0):
    """v156 church on green grass; sq squashes it vertically (monster sat on it)"""
    st_ = hexc('b8b0a4'); B = M(T(cx, 0, cz), S(1, sq, 1))
    o = [box(M(B, T(0, 5, 0), S(12, 10, 6)), st_, .02, .05)]
    o += [box(M(B, T(0, 10.4 + i * .8, 0), S(12.4 - i * 1.9, .8, 6.2)), hexc('5a6478'), .02, .03) for i in range(6)]
    o += [box(M(B, T(0, 15.5, 0), S(2.6, 6, 2.6)), st_, .02, .05), box(M(B, T(0, 19.5, 0), S(.25, 2.0, .25)), hexc('ffd23a'), .3, 0), box(M(B, T(0, 19.9, 0), S(1.2, .25, .25)), hexc('ffd23a'), .3, 0)]
    o += [box(M(B, T(q * 3.8, 6.5, 3.05), S(1.4, 2.6, .1)), (1, .85, .5), .8, 0) for q in (-1, 1)] + [box(M(B, T(0, 2.4, 3.05), S(3.4, 4.8, .1)), hexc('2a1a10'), 0, 0)]
    if sq < 1: o += [box(M(T(cx + q * 6.6, .6, cz + 2), Rz(q * .6), S(1.6, .8, 1.0)), st_, 0, .1) for q in (-1, 1)] + [box(M(T(cx + 4, .3, cz + 4), Ry(.6), S(1, .6, 1)), st_, 0, .1)]
    return o
def sun_sky(): return [ball(M(T(14, 30, -60), S(7)), (1.0, .95, .6), 1.0)]
def street(t): return town(t) + sun_sky()
def garden(t):
    o = ground(hexc('6fb24a')) + [box(M(T(0, 1.4, -4), S(44, 2.8, .3)), hexc('a8784a'), 0, .03)] + [box(M(T(x, 1.7, -3.8), S(.35, 3.4, .35)), hexc('8a5a32')) for x in range(-20, 21, 4)]
    o += house(-14, -18, 9, 8, 'a85a48', lit=False) + house(14, -18, 9, 7, '6b7a8f', lit=False) + tree(-20, -9, 1.2) + tree(20, -10, 1.3) + sun_sky()
    return o
def shriek(t, n=8, cx=0.0, z=3.0, w=14, speed=6.0, seed=3):
    """townsfolk running across the road, arms up"""
    r = random.Random(seed); o = []
    for i in range(n):
        x = cx + ((r.uniform(-w / 2, w / 2) + speed * t * (1 if i % 2 else -1) + w / 2) % w) - w / 2
        o += character(M(T(x, 0, z + r.uniform(-2, 2)), Ry(math.pi / 2 if i % 2 else -math.pi / 2)), folk(i + 50), dict(walk=1.0, phase=t * 18 + i, mouth='shock', eyes='wide', larm=(2.8, .5), rarm=(2.8, .5)), t)
    return o
def thud_ov(t, t0, y=520, txt='THUD.'): return [st(txt, t, t0, size=120, y=y, bg=NAVY, rot=-6)] if t >= t0 else []

# ---------- crayon drawings (2D overlays) ----------
def _wl(d, pts, col, w, r, amp=3.0, n=3):
    for k in range(n):
        q = [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]
        d.line(q, fill=col, width=max(2, w - 2 * k), joint='curve')
def _ell(cx, cy, rx, ry, r, wob=0.08, n=28):
    return [(cx + rx * math.cos(a) * (1 + r.uniform(-wob, wob)), cy + ry * math.sin(a) * (1 + r.uniform(-wob, wob))) for a in [2 * math.pi * i / n for i in range(n + 1)]]
def _hatch(im, poly, col, r, step=9, w=4):
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for x in range(int(min(xs)) - 200, int(max(xs)) + 40, step):
        ld.line((x + r.uniform(-3, 3), max(ys) + 10, x + 120 + r.uniform(-3, 3), min(ys) - 10), fill=col, width=w)
    clear = Image.new('RGBA', im.size, (0, 0, 0, 0))
    im.alpha_composite(Image.composite(lay, clear, mask))
def _eye(d, x, y, rr, px=0.0, py=0.0):
    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 255, 255), outline=(20, 20, 20), width=4)
    d.ellipse((x - rr * .45 + px * rr * .4, y - rr * .45 + py * rr * .4, x + rr * .45 + px * rr * .4, y + rr * .45 + py * rr * .4), fill=(10, 10, 10))
@functools.lru_cache(maxsize=32)
def drawing(kind, frame=0, w=470, h=430):
    """a child's crayon drawing on paper with tape; 'perfect' kinds are drawn clean"""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(frame * 13 + hash(kind) % 1000)
    d.rectangle((14, 18, w - 4, h - 4), fill=(0, 0, 0, 80))
    d.rectangle((6, 8, w - 12, h - 14), fill=(253, 251, 244, 255))
    for x0 in (40, w - 120): d.rectangle((x0, 0, x0 + 80, 26), fill=(240, 230, 170, 200))
    cx, cy = (w - 12) // 2 + 3, (h - 14) // 2 + 14; K = (30, 30, 30)
    if kind == 'flower':
        _wl(d, [(cx, cy + 40), (cx - 8, cy + 170)], (50, 160, 60), 12, r)
        for i in range(7):
            a = 2 * math.pi * i / 7; x, y = cx + 70 * math.cos(a), cy - 30 + 70 * math.sin(a)
            d.ellipse((x - 42, y - 42, x + 42, y + 42), fill=((255, 80, 110), (255, 150, 40), (80, 140, 255), (190, 80, 255))[i % 4])
        d.ellipse((cx - 50, cy - 80, cx + 50, cy + 20), fill=(255, 210, 60)); _eye(d, cx - 20, cy - 40, 14); _eye(d, cx + 20, cy - 40, 14)
    elif kind == 'car':
        body = [(cx - 170, cy + 30), (cx - 160, cy - 40), (cx - 40, cy - 50), (cx + 0, cy - 110), (cx + 90, cy - 110), (cx + 120, cy - 45), (cx + 175, cy - 35), (cx + 175, cy + 30), (cx - 170, cy + 30)]
        d.polygon(body, fill=(230, 50, 40)); _wl(d, body, (150, 20, 20), 8, r)
        d.polygon([(cx + 10, cy - 100), (cx + 80, cy - 100), (cx + 100, cy - 50), (cx - 20, cy - 50)], fill=(160, 210, 255))
        for x in (cx - 105, cx + 105):
            sq_ = [(x - 42, cy + 5), (x + 42, cy + 5), (x + 42, cy + 89), (x - 42, cy + 89), (x - 42, cy + 5)]; d.polygon(sq_, fill=(20, 20, 20)); _wl(d, sq_, (10, 10, 10), 6, r)
        d.ellipse((cx + 20, cy - 96, cx + 56, cy - 60), fill=(242, 195, 139)); _wl(d, [(cx + 28, cy - 72), (cx + 38, cy - 66), (cx + 48, cy - 72)], K, 4, r, 1)
    elif kind == 'cat':
        _wl(d, [(cx - 30, cy - 40), (cx - 50, cy + 180)], (200, 90, 20), 7, r); _wl(d, [(cx + 50, cy - 40), (cx + 70, cy + 180)], (200, 90, 20), 7, r)
        _wl(d, [(cx - 10, cy - 40), (cx - 20, cy + 180)], (200, 90, 20), 7, r); _wl(d, [(cx + 30, cy - 40), (cx + 35, cy + 180)], (200, 90, 20), 7, r)
        b = _ell(cx + 10, cy - 70, 90, 45, r); d.polygon(b, fill=(245, 140, 40)); _wl(d, b, (190, 80, 10), 6, r)
        hd = _ell(cx - 80, cy - 130, 50, 45, r); d.polygon(hd, fill=(245, 140, 40)); _wl(d, hd, (190, 80, 10), 6, r)
        d.polygon([(cx - 120, cy - 150), (cx - 110, cy - 200), (cx - 90, cy - 165)], fill=(245, 140, 40)); d.polygon([(cx - 70, cy - 168), (cx - 45, cy - 205), (cx - 40, cy - 155)], fill=(245, 140, 40))
        _eye(d, cx - 98, cy - 135, 13, 1, 0); _eye(d, cx - 62, cy - 135, 13, 1, 0)
        f = ui.font(34); d.text((cx + 70, cy + 120), '1971', font=f, fill=(90, 90, 200))
    elif kind == 'stick':
        _wl(d, [(cx, cy - 60), (cx, cy + 70)], K, 7, r); _wl(d, [(cx, cy + 70), (cx - 50, cy + 170)], K, 7, r); _wl(d, [(cx, cy + 70), (cx + 50, cy + 170)], K, 7, r)
        _wl(d, [(cx - 80, cy - 20), (cx, cy - 30), (cx + 80, cy - 50)], K, 7, r); d.ellipse((cx - 55, cy - 170, cx + 55, cy - 60), fill=(255, 255, 255), outline=K, width=7)
        d.ellipse((cx - 25, cy - 135, cx - 11, cy - 117), fill=K); d.ellipse((cx + 11, cy - 135, cx + 25, cy - 117), fill=K); d.arc((cx - 30, cy - 125, cx + 30, cy - 80), 20, 160, fill=K, width=6)
        _wl(d, [(cx + 80, cy - 50), (cx + 110, cy - 90)], (230, 30, 30), 10, r, 1)
    elif kind in ('potato', 'bigpotato'):
        sc = 1.0 if kind == 'potato' else 1.15
        for lx in (-70, -25, 30, 75): _wl(d, [(cx + lx * sc, cy + 30), (cx + lx * sc + r.uniform(-15, 15), cy + 140)], K, 7, r)
        b = _ell(cx, cy - 20, 130 * sc, 80 * sc, r, .14); d.polygon(b, fill=(205, 160, 90)); _wl(d, b, (120, 80, 30), 7, r)
        for i in range(6): x, y = cx + r.uniform(-90, 90), cy - 20 + r.uniform(-45, 45); d.ellipse((x - 6, y - 5, x + 6, y + 5), fill=(130, 90, 40))
        _eye(d, cx - 40, cy - 55, 26, .5, -.3); _eye(d, cx + 35, cy - 50, 22, -.4, .4); d.arc((cx - 35, cy - 30, cx + 35, cy + 20), 20, 160, fill=K, width=6)
        if kind == 'bigpotato':
            d.text((cx - 70, cy - 190), 'BIG', font=ui.font(64), fill=(40, 90, 220))
            hx, hy = cx + 140, cy - 150; d.polygon([(hx, hy + 30), (hx - 30, hy), (hx - 15, hy - 18), (hx, hy - 5), (hx + 15, hy - 18), (hx + 30, hy)], fill=(240, 50, 90))
    elif kind == 'monster':
        b = _ell(cx, cy - 10, 125, 140, r, .18, 22); d.polygon(b, fill=(150, 70, 225)); _hatch(im, b, (100, 30, 170, 255), r)
        for k in range(3): _wl(d, b, (90, 20, 160), 6, r, 6)
        for i in range(10):
            sgn = -1 if i < 5 else 1; y = cy - 80 + (i % 5) * 38
            _wl(d, [(cx + sgn * 120, y), (cx + sgn * 175, y - 30 + r.uniform(-15, 15)), (cx + sgn * 215, y - 10 + r.uniform(-25, 25))], (90, 20, 160), 8, r)
        for x, y, rr in ((cx - 55, cy - 70, 28), (cx, cy - 105, 32), (cx + 55, cy - 70, 28)): _eye(d, x, y, rr, r.uniform(-1, 1), r.uniform(-1, 1))
        d.polygon([(cx - 70, cy + 10), (cx + 70, cy + 10), (cx + 50, cy + 60), (cx - 50, cy + 60)], fill=(60, 10, 40))
        for i in range(5): d.polygon([(cx - 60 + i * 27, cy + 10), (cx - 47 + i * 27, cy + 32), (cx - 34 + i * 27, cy + 10)], fill=(255, 255, 255))
        for lx in (-50, 50): _wl(d, [(cx + lx, cy + 120), (cx + lx, cy + 170)], (90, 20, 160), 14, r)
    elif kind == 'knight':
        d.rounded_rectangle((cx - 50, cy - 40, cx + 50, cy + 80), 14, fill=(184, 188, 196), outline=(60, 60, 70), width=4)
        d.ellipse((cx - 40, cy - 125, cx + 40, cy - 45), fill=(242, 195, 139), outline=(60, 60, 70), width=4)
        d.chord((cx - 46, cy - 135, cx + 46, cy - 50), 180, 360, fill=(184, 188, 196), outline=(60, 60, 70), width=4)
        d.rectangle((cx - 4, cy - 175, cx + 4, cy - 135), fill=(212, 42, 42))
        d.ellipse((cx - 22, cy - 92, cx - 12, cy - 82), fill=K); d.ellipse((cx + 12, cy - 92, cx + 22, cy - 82), fill=K)
        d.rectangle((cx - 40, cy + 80, cx - 12, cy + 165), fill=(138, 144, 152), outline=(60, 60, 70), width=3); d.rectangle((cx + 12, cy + 80, cx + 40, cy + 165), fill=(138, 144, 152), outline=(60, 60, 70), width=3)
        d.rectangle((cx + 70, cy - 120, cx + 84, cy + 40), fill=(220, 224, 232), outline=(60, 60, 70), width=3); d.rectangle((cx + 52, cy + 30, cx + 102, cy + 44), fill=(160, 110, 40))
        d.polygon([(cx - 120, cy - 30), (cx - 60, cy - 30), (cx - 60, cy + 40), (cx - 90, cy + 70), (cx - 120, cy + 40)], fill=(212, 42, 42), outline=(60, 60, 70))
    elif kind == 'tank':
        d.rounded_rectangle((cx - 170, cy + 10, cx + 170, cy + 90), 40, fill=(40, 40, 40))
        for i in range(6): d.ellipse((cx - 150 + i * 56, cy + 25, cx - 110 + i * 56, cy + 75), fill=(140, 140, 140))
        d.rectangle((cx - 150, cy - 50, cx + 150, cy + 15), fill=(90, 122, 58), outline=(40, 60, 30), width=4)
        d.rounded_rectangle((cx - 70, cy - 115, cx + 60, cy - 50), 18, fill=(90, 122, 58), outline=(40, 60, 30), width=4)
        d.rectangle((cx + 60, cy - 95, cx + 200, cy - 75), fill=(62, 90, 40), outline=(40, 60, 30), width=3)
    if kind in ('knight', 'tank'):
        d.text((w - 140, h - 110), 'A+', font=ui.font(72), fill=(220, 30, 30))
    return im
def dov(kind, t, t0=0.0, x=540, y=600, sc=.75, rot=0.0, boil_=True):
    im = drawing(kind, boil(t, 6) % 3 if boil_ and kind not in ('knight', 'tank') else 0)
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return (im, x, y, 1.0, sc * pop(t, t0)) if t >= t0 else None
@functools.lru_cache(maxsize=2)
def smiley_img(n=1):
    im = Image.new('RGBA', (240, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((8, 8, 232, 232), fill=(255, 215, 50), outline=(220, 40, 40), width=12)
    d.ellipse((70, 70, 100, 110), fill=(30, 30, 30)); d.ellipse((140, 70, 170, 110), fill=(30, 30, 30)); d.arc((60, 80, 180, 190), 20, 160, fill=(30, 30, 30), width=12)
    return im
def ovs(*a): return [x for x in a if x]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; t0 = d * .35; t1 = d * .62; b = t >= t0
    items = street(t) + character(M(T(-1.8, 0, 2.6), Ry(.35)), folk(3), P_(mouth='grin' if b else 'smile', eyes='happy' if b else 'open', rarm=(1.3, .3), rprop=crayon_h(hexc('ff4a6a'))), t)
    items += easel(1.2, 0.6, -.3) if not b else flower(M(T(1.6, 0, 1.4), Ry(-.2)), t, 1.0) + hicpop((1.6, 4.0, 1.4), t, t0, 1.2)
    ov = [st('WHATEVER YOU DRAW', t, .05, size=86, y=300, bg=PURP)] + ([st('COMES TO LIFE', t, t0, size=100, y=440, bg=GREEN)] if b and t < t1 else []) + ([st('EXACTLY HOW YOU DREW IT', t, t1, size=74, y=440, bg=RED)] if t >= t1 else [])
    ov += ovs(dov('flower', t, .1, 820, 680, .45, 6) if not b else None)
    return dict(items=items, cam=fcm([(-1.8, 0, 2.6), (1.6, 0, 1.4)], 5.6, (0, .1, 1), lerp(40, 36, ease(sg)), 1.3), env=denv(), ov=ov, cap_y=1600, flash=.45 if abs(t - t0) < .08 else 0)
def s_dad(t, d, G):
    sg = t / d; t0 = d * .55; b = t >= t0
    items = street(t)
    if not b:
        items += character(M(T(-2.0, 0, 2.6), Ry(.35)), DAD0, P_(mouth='grin', eyes='happy', rarm=(1.2, .3), rprop=crayon_h(hexc('e02a2a'))), t) + easel(1.6, 1.4, -.35)
        return dict(items=items, cam=fcm([(-2.0, 0, 2.6), (1.6, 0, 1.4)], 5.6, (0, .1, 1), 40, 1.3), env=denv(), ov=ovs(tag('DAD DREW A SPORTS CAR', 300, size=64), dov('car', t, .15, 540, 620, .7, -4)), cap_y=1600)
    items += sqcar(M(T(0, 0, 1.0), Ry(.55)), t, roll=0.0, driver=DAD0, dpose=dict(mouth='grin', eyes='happy', larm=(1.2, .3), rarm=(1.2, .3))) + hicpop((0, 2.5, 1.0), t, t0, 1.6)
    return dict(items=items, cam=fcm([(-3.4, 0, 1.0), (3.4, 0, 1.0)], 5.0, (.25, .14, 1), 38, 1.2), env=denv(), ov=[tag('DAD DREW A SPORTS CAR', 300, size=64), st('SQUARE WHEELS', t, t0 + .1, size=96, y=450, bg=RED)], cap_y=1600,
                flash=.4 if abs(t - t0) < .08 else 0)
def s_bump(t, d, G):
    sg = t / d; roll = t * 5.0; x = -6 + 12 * sg
    ph = (roll % (math.pi / 2))
    hit = ph < .35
    items = street(t) + sqcar(M(T(x, 0, 1.0), Ry(math.pi / 2 - .45)), t, roll, DAD0, dict(mouth='shock' if hit else 'flat', eyes='wide' if hit else 'tired', larm=(1.2, .3), rarm=(1.2, .3), hpitch=-.1))
    k = int(t / (math.pi / 2 / 5.0))
    ov = [tag('HE BUMPS TO WORK', 300, size=86)] + [st('THUD.', t, (k) * (math.pi / 2 / 5.0), size=110 + 10 * (k % 3), y=430 + 50 * (k % 3), bg=NAVY, rot=(-6, 4, -2)[k % 3])] if sg > .3 else [tag('HE BUMPS TO WORK', 300, size=86)]
    return dict(items=items, cam=fcm([(x - 2.5, 0, 1.0), (x + 2.5, 0, 1.0)], 4.6, (.3, .12, 1), 38, 1.45, lift=1.2), env=denv(), ov=ov, cap_y=1600, shake=.09 if hit else 0)
def s_nan(t, d, G):
    sg = t / d; t0 = d * .42; b = t >= t0
    if not b:
        items = lounge(t, tree=False) + character(M(T(-1.4, 0, 2.6), Ry(.3)), NAN0, P_(mouth='smile', eyes='happy', rarm=(1.2, .3), rprop=crayon_h(hexc('f08a2a'))), t)
        return dict(items=items, cam=fcm([(-2.6, 0, 2.6), (1.4, 0, 2.6)], 5.0, (0, .1, 1), 40, 1.3), env=ienv(), ov=ovs(tag("NAN'S CAT", 300, size=96), dov('cat', t, .1, 760, 640, .62, 5)), cap_y=1600)
    hx = 0.0
    items = street(t) + house(hx, -15, 6.0, 8.0, 'a3866a', lit=False) + lcat(M(T(hx + 4.0, 0, -10.6), Ry(-.15)), t, 4.4, look=(-1, .2), walk=0.0)
    wx = hx + 1.5; items += [ball(M(T(wx, 6.1, -12.35), S(.9)), SKIN), ball(M(T(wx, 6.55, -12.4), S(.95, .4, .9)), hexc('3a2a1a')), box(M(T(wx, 5.55, -12.4), S(1.1, .4, .3)), hexc('2f7fd0'), 0, .1)] + [ball(M(T(wx - .1 + q * .2, 6.2, -11.93), S(.16, .2, .06)), BLACK) for q in (-1, 1)] + [ball(M(T(wx, 5.85, -11.93), S(.2, .2, .06)), (.3, .05, .05))]
    hdr = tag('SINCE 1971', 300, size=90) if sg < .72 else st('UPSTAIRS WINDOWS', t, d * .72, size=86, y=300, bg=ORNG)
    return dict(items=items, cam=cam((hx + 2.4, 4.6, 7.0), (hx + 2.4, 5.2, -12), lerp(44, 38, ease((sg - .42) / .58))), env=denv(), ov=[hdr] + ([st('VERY LONG LEGS', t, t0 + .1, size=86, y=440, bg=RED)] if sg < .72 else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; t0 = d * .3; t1 = d * .62
    if t < t0:
        items = classroom(t) + kids(t, leo=dict(mouth='flat'), others=lambda k: dict(mouth='flat')) + character(M(T(-2.4, 0, -8.0), Ry(.3)), HALE, P_(mouth='smile', eyes='happy', larm=(.6, .3)), t)
        items += stickman(M(T(2.0, 0, -7.8), Ry(-.2)), t, 'stand', pen=False) + hicpop((2.0, 2.6, -7.8), t, .05, 1.0)
        return dict(items=items, cam=fcm([(-3.4, 0, -8.0), (3.0, 0, -7.8)], 5.8, (0, .3, 1), 38, 1.15), env=class_env(t), ov=[tag("MR HALE'S ASSISTANT", 300, size=80)], cap_y=1600)
    items = classroom(t) + [box(M(T(0, 1.4, -6.0), S(5.0, .25, 2.6)), hexc('8a5a3a'), 0, .05)] + [box(M(T(qx * 2.2, .7, -6.0 + qz * 1.1), S(.25, 1.4, .25)), hexc('6b4430')) for qx in (-1, 1) for qz in (-1, 1)]
    r = random.Random(3)
    items += [box(M(T(-1.6 + .35 * i + r.uniform(-.1, .1), 1.6 + .04 * i, -5.6 + r.uniform(-.2, .2)), Ry(r.uniform(-.3, .3)), S(1.6, .03, 2.0)), (.98, .98, .95), .1, 0) for i in range(7)]
    items += stickman(M(T(0, 0, -7.6)), t, 'mark', look=.1 * math.sin(t * 3))
    ov = [st('A STICK MAN', t, .02, size=96, y=300, bg=NAVY)] if t < t1 else [tag('EVERYONE GETS', 300, size=86), (smiley_img(), 830, 470, 1.0, .9 * pop(t, t1))]
    return dict(items=items, cam=fcm([(-1.8, 0, -7.0), (1.8, 0, -7.0)], 5.6, (0, .22, 1), lerp(36, 33, sg), 1.15), env=class_env(t), ov=ov, cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .4
    items = bedroom(t) + character(M(T(0, 0, -.6), Ry(.05)), ALFIE, P_(mouth='smile' if not b else 'flat', eyes='open', rarm=(1.1, .3), rprop=crayon_h(hexc('2f8fe0'))), t) + paper_floor(1.8, .4, .8, hexc('2f8fe0'), t)
    return dict(items=items, cam=fcm([(-1.6, 0, -.6), (1.6, 0, -.6)], 3.8, (0, .1, 1), lerp(38, 34, sg), 1.3), env=ienv(),
                ov=[tag('ALFIE, 10', 300, size=110)] + ([st('WORST DRAWER IN TOWN', t, d * .4, size=78, y=440, bg=RED)] if b else []), cap_y=1600)
def chips(x, z, n=9):
    r = random.Random(4); o = [cyl(M(T(x, .08, z), S(1.6, .12, 1.6)), WHITE, .1)]
    return o + [box(M(T(x + r.uniform(-.45, .45), .25 + .08 * (i % 3), z + r.uniform(-.45, .45)), Ry(r.uniform(0, 3)), Rz(r.uniform(-.3, .3)), S(.16, .16, .9)), hexc('f2c040'), .1, .03) for i in range(n)]
def s_dog(t, d, G):
    sg = t / d; t0 = d * .2; t1 = d * .47; t2 = d * .72
    if t >= t2:
        sh = .08 * math.sin(t * 60)
        items = bedroom(t) + potato(M(T(.4 + sh, 0, .4), Ry(-.2)), t, 1.15, mood='scared', look=(.6, -.6)) + chips(2.2, 1.0)
        return dict(items=items, cam=fcm([(.0, 0, .4), (2.6, 0, 1.0)], 2.6, (-.1, .2, 1), 36, 1.45), env=ienv(), ov=[st('SCARED OF CHIPS', t, t2, size=96, y=300, bg=GOLD)], cap_y=1600)
    items = bedroom(t) + character(M(T(-1.4, 0, -.6), Ry(.3)), ALFIE, P_(mouth='smile', eyes='happy', larm=(.5, .2)), t) + potato(M(T(1.2, 0, .4), Ry(-.25)), t, 1.15, walk=.5, tongue=True)
    ov = [tag('MY DOG', 300, size=100)] if t < t0 else ([st('A POTATO. WITH LEGS.', t, t0, size=82, y=300, bg=BRWN)] if t < t1 else [st('POTATO', t, t1, size=130, y=300, bg=BRWN)])
    ov += ovs(dov('potato', t, t0, 760, 600, .5, 6) if t0 <= t < t1 else None)
    c = fcm([(-2.2, 0, -.6), (1.8, 0, .4)], 3.6, (0, .14, 1), 36, 1.3) if t < t1 else fcm([(.4, 0, .4), (2.0, 0, .4)], 2.4, (-.1, .2, 1), 34, 1.5)
    return dict(items=items, cam=c, env=ienv(), ov=ov, cap_y=1600)
def s_sis(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t, tree=False) + character(M(T(-.6, 0, 2.6), Ry(.2)), SIS, P_(mouth='grin', eyes='happy', rarm=(1.0 + .25 * math.sin(t * 14), .3), rprop=crayon_h(MP)), t) + paper_floor(.8, 3.6, .9, MP, t)
    items += character(M(T(-3.2, 0, 1.2), Ry(.4)), ALFIE, P_(mouth='flat', eyes='look', hyaw=.4), t)
    return dict(items=items, cam=fcm([(-3.4, 0, 1.6), (.8, 0, 2.8)], 3.8, (0, .12, 1), 38, 1.3), env=ienv(), ov=ovs(tag('MY LITTLE SISTER', 300, size=90), dov('monster', t, d * .55, 760, 640, .55, -5) if b else None), cap_y=1600)
def s_massive(t, d, G):
    sg = t / d; t0 = d * .25; t1 = d * .5; t2 = d * .72
    items = street(t) + monster(M(T(0, 0, -4.0)), t, 1.0, 'angry', jaw=.3 + .2 * math.sin(t * 3), arms='wave') + hicpop((0, 5, -4), t, .02, 4.0)
    if t < t0: c = fcm([(-5, 0, -4.0), (5, 0, -4.0)], 11.5, (0, .05, 1), 42, 1.15); lbl = st('A MASSIVE ONE', t, .05, size=110, y=300, bg=PURP)
    elif t < t1: c = cam((2.0, 4.5, 10), (0, 6.5, -4), 40); lbl = st('PURPLE CRAYON', t, t0, size=96, y=300, bg=PURP)
    elif t < t2: c = cam((-1.0, 8.0, 6.5), (0, 7.6, -4), 36); lbl = st('3 EYES', t, t1, size=130, y=300, bg=PURP)
    else: c = cam((0, 6.0, 15), (0, 6.0, -4), 44); lbl = st('10 ARMS', t, t2, size=130, y=300, bg=PURP)
    return dict(items=items, cam=c, env=denv(), ov=[lbl], cap_y=1600, flash=.5 if t < .1 else 0, shake=.05)
def s_stomp(t, d, G):
    sg = t / d; t0 = d * .5
    if t < t0:
        x = -4 + 6 * sg
        items = street(t) + monster(M(T(x, 0, -7.0), Ry(.35)), t, 1.0, 'angry', jaw=.4, step=1.0) + shriek(t, 7, x, -11.5, 22) + car(x + 4.5, -3.0, hexc('2f7fd0'), .3, roof=True)
        hit = abs(math.sin(t * 5)) < .2
        return dict(items=items, cam=fcm([(x - 6, 0, -5), (x + 6, 0, -5)], 11.5, (0, .06, 1), 42, 1.1), env=denv(), ov=[st('STOMP', t, .05, size=130, y=300, bg=PURP)], cap_y=1600, shake=.14 if hit else .03)
    k = ease((t - t0) / .4)
    items = ground(hexc('7fb05a')) + church(t, lerp(1.0, .55, k)) + monster(M(T(0, lerp(14, 6.3, k), -6.2)), t, 1.0, 'happy', sit=True, arms='wave') + sun_sky()
    items += [i for j, x in enumerate((-20, 20)) for i in house(x, -12, 6, 7, ('6b7a8f', 'a85a48')[j], lit=False)]
    return dict(items=items, cam=fcm([(-8, 0, -6), (8, 0, -6)], 16, (0, .08, 1), 42, 1.05), env=denv(), ov=[st('IT SITS ON THE CHURCH', t, t0 + .1, size=80, y=300, bg=PURP)], cap_y=1600, shake=.2 if k < 1 and t > t0 + .25 else 0)
def s_car(t, d, G):
    sg = t / d; t0 = d * .52; b = t >= t0
    if not b:
        k = ease(sg / .5)
        car = lambda mm: sqcar(M(mm, T(0, lerp(-4.6, -1.8, k), lerp(3.4, .8, k)), Rx(-.4 * k), S(.6)), t)
        items = street(t) + monster(M(T(1.0, 0, -6.0), Ry(-.15)), t, 1.0, 'angry', jaw=.6 + .4 * k, arms='reach', hold=car)
        items += character(M(T(-3.8, 0, 3.4), Ry(.5)), DAD0, P_(mouth='shock', eyes='wide', larm=(2.9, .15), rarm=(2.9, .15), hyaw=-.3), t)
        return dict(items=items, cam=fcm([(-5.0, 0, 3.4), (3.6, 0, -6.0)], 11.0, (-.15, .08, 1), 42, 1.1), env=denv(), ov=[st("DAD'S CAR", t, .05, size=110, y=300, bg=RED)], cap_y=1600)
    chew = abs(math.sin(t * 9))
    items = street(t) + monster(M(T(1.0, 0, -6.0), Ry(-.15)), t, 1.0, 'angry', jaw=.15 + .3 * chew, arms='wave')
    tt = t - t0
    items += [box(M(T(1.0 - 1.6 * tt * 3, 4.0 + 6 * tt - 9 * tt * tt, -2.6 + 2 * tt), Rx(tt * 9), S(.4, 1.0, 1.0)), (.08, .08, .08), 0, .04)] if tt < 1.2 else []
    items += character(M(T(-3.8, 0, 3.4), Ry(.5)), DAD0, P_(mouth='sad', eyes='tired', larm=(.1, .05), rarm=(.1, .05), hyaw=-.3), t)
    return dict(items=items, cam=fcm([(-5.0, 0, 3.4), (3.6, 0, -6.0)], 11.0, (-.15, .08, 1), 40, 1.1), env=denv(), ov=[st('SQUARE WHEELS AND ALL', t, t0, size=80, y=300, bg=RED)], cap_y=1600, shake=.06 * chew)
def s_artists(t, d, G):
    sg = t / d; t0 = d * .45; t1 = d * .7
    if t < t0:
        items = street(t)
        for i, x in enumerate((-4.2, 0, 4.2)):
            items += easel(x + 1.2, 1.2, -.3) + character(M(T(x - .6, 0, 2.6), Ry(.35)), ART[i], P_(mouth='smile', eyes='open', rarm=(1.3 + .2 * math.sin(t * 10 + i), .3), rprop=crayon_h(hexc('6a7078'))), t)
        return dict(items=items, cam=fcm([(-5, 0, 2.2), (5.4, 0, 2.2)], 5.2, (0, .1, 1), 40, 1.1), env=denv(), ov=ovs(tag('THE BEST ARTISTS IN TOWN', 300, size=60), dov('knight', t, d * .1, 540, 640, .62, -3)), cap_y=1600)
    items = street(t) + tank(M(T(4.4, 0, -1.0), Ry(-.35)), t, .8)
    for i, x in enumerate((-4.6, -2.4, -.2)):
        items += character(M(T(x, 0, 2.4 - abs(i - 1) * .6), Ry(.15)), KN(i), P_(mouth='grin', eyes='open', rarm=(2.4, .2), rprop=lambda h: [box(M(h, T(0, .9, .3), S(.22, 2.4, .1)), (.88, .9, .94), .3, .02), box(M(h, T(0, -.1, .3), S(.9, .18, .2)), hexc('a06a2a'))]), t)
    items += hicpop((4.4, 2, -1.0), t, t0, 2.2) + hicpop((-2.4, 2.5, 2.2), t, t0, 2.0, seed=4)
    ov = ovs(st('KNIGHTS', t, t0, size=100, y=300, bg=BLUE), dov('tank', t, t0 + .1, 760, 620, .5, 4) if t < t1 else None) + ([st('PERFECT DRAWINGS', t, t1, size=86, y=460, bg=GOLD)] if t >= t1 else [])
    return dict(items=items, cam=fcm([(-5.2, 0, 2.2), (6.4, 0, -1.0)], 5.6, (0, .1, 1), 40, 1.12), env=denv(), ov=ov, cap_y=1600, flash=.4 if abs(t - t0) < .08 else 0)
def s_eat(t, d, G):
    sg = t / d; chew = abs(math.sin(t * 8))
    k = ease(sg / .5)
    hold = (lambda mm: tank(M(mm, T(0, lerp(-3.0, -.5, k), lerp(2, .6, k)), Rx(.5), S(.32)), t)) if sg < .55 else None
    items = street(t) + monster(M(T(0, 0, -5.0)), t, 1.0, 'happy' if sg > .6 else 'angry', jaw=(.6 + .4 * k) if sg < .55 else .3 * chew, arms='wave')
    for i in range(3):
        if sg < .25 + .1 * i: items += character(M(T(-3.5 + 3.5 * i, lerp(0, 9, ease(sg * 3 - i * .3)), -1.0), Ry(math.pi / 2)), KN(i), P_(mouth='shock', eyes='wide', larm=(2.6, .5), rarm=(2.6, .5), jump=0), t)
    if hold: items += hold(M(T(0, 4.6, -2.0)))
    return dict(items=items, cam=fcm([(-5, 0, -5), (5, 0, -5)], 11.5, (0, .06, 1), lerp(42, 36, ease(sg)), 1.1), env=denv(), ov=[st('IT EATS THOSE TOO', t, .05, size=86, y=300, bg=PURP)] + ([tag('BURP', 450, size=100)] if sg > .7 else []), cap_y=1600, shake=.05 * chew)
def s_look(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(-2.6, 0, 3.4), Ry(.6)), ALFIE, P_(mouth='shock', eyes='wide'), t) + potato(M(T(-1.2, 0, 4.0), Ry(.4)), t, 1.0, look=(.6, 0))
    for i, (x, z, sty) in enumerate(((1.0, 2.0, DAD0), (3.0, 1.0, NAN0), (5.0, 2.2, HALE), (2.0, -.6, MUM0), (4.2, -1.0, ART[0]))):
        items += character(M(T(x, 0, z), Ry(-.9)), sty, P_(mouth='flat', eyes='open', hyaw=-.2), t)
    if sg > .5: return dict(items=items, cam=fcm([(-3.4, 0, 3.4), (-.6, 0, 4.0)], 3.8, (.35, .1, 1), 34, 1.35), env=denv(), ov=[st('THE WORST DRAWER IN TOWN', t, d * .5, size=70, y=300, bg=RED)], cap_y=1600, vig=.3)
    return dict(items=items, cam=fcm([(-3.2, 0, 3.4), (5.0, 0, 2.2)], 5.2, (-.1, .1, 1), lerp(40, 36, ease(sg * 2)), 1.1), env=denv(), ov=[tag('EVERYONE LOOKS AT ME', 300, size=66)], cap_y=1600)
def s_draw(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t) + character(M(T(-.6, 0, 2.2), Ry(.2)), ALFIE, P_(mouth='flat' if not b else 'smile', eyes='open', lean=.2, hpitch=.3, rarm=(.9 + .3 * math.sin(t * 13), .2), rprop=crayon_h(hexc('c8a060'))), t)
    items += easel(1.6, 1.2, -.4) + potato(M(T(-2.4, 0, 3.0), Ry(.5)), t, 1.0, walk=.3)
    ov = ovs(st('THE ONLY THING I CAN', t, .05, size=78, y=300, bg=BRWN), dov('potato', t, d * .5, 790, 640, .5, -4) if b else None)
    return dict(items=items, cam=fcm([(-2.8, 0, 2.6), (1.8, 0, 1.4)], 4.4, (0, .1, 1), lerp(38, 34, sg), 1.25), env=denv(), ov=ov + ([tag('A WOBBLY FRIEND', 450, size=66)] if b else []), cap_y=1600)
def s_big(t, d, G):
    sg = t / d; t0 = d * .42
    items = street(t) + character(M(T(-2.2, 0, 4.2), Ry(.4)), ALFIE, P_(mouth='grin' if t >= t0 else 'flat', eyes='wide', hpitch=-.4 if t >= t0 else 0, rarm=(1.2, .3), rprop=crayon_h(hexc('c8a060'))), t)
    if t < t0:
        items += potato(M(T(.6, 0, 4.6), Ry(-.4)), t, 1.0, walk=.4)
        c = fcm([(-2.8, 0, 4.2), (1.2, 0, 4.6)], 3.8, (0, .12, 1), 38, 1.3); ov = ovs(tag('ANOTHER POTATO', 300, size=96), dov('bigpotato', t, .05, 760, 620, .5, 5))
    else:
        items += potato(M(T(2.6, 0, -3.0), Ry(-.25)), t, 5.0, walk=.3, tongue=True) + hicpop((2.6, 5, -3.0), t, t0, 4.0)
        c = fcm([(-2.8, 0, 4.2), (6.0, 0, -3.0)], 10.5, (0, .02, 1), 42, 1.05); ov = [st('A REALLY BIG ONE', t, t0, size=96, y=300, bg=BRWN)]
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1600, flash=.5 if abs(t - t0) < .08 else 0, shake=.12 if 0 < t - t0 < .4 else 0)
def s_fetch(t, d, G):
    sg = t / d; t0 = d * .32; t1 = d * .62
    if t < t1:
        look = (0.0, 0.0) if t < t0 else (-.8, -.4)
        items = street(t) + monster(M(T(3.5, 0, -5.0), Ry(-.35)), t, 1.0, 'sad' if t >= t0 else 'angry', jaw=0 if t >= t0 else .4, arms='reach', look=look, step=0)
        items += potato(M(T(-4.0, 0, -2.0), Ry(.6)), t, 4.2, walk=0, tongue=True, look=(.8, 0))
        lbl = st('IT STOPS', t, .05, size=110, y=300, bg=PURP) if t < t0 else st('IT LOOKS...', t, t0, size=110, y=300, bg=PURP)
        return dict(items=items, cam=fcm([(-6.5, 0, -2.0), (6.0, 0, -5.0)], 11.0, (0, .06, 1), lerp(42, 38, ease(sg)), 1.05), env=denv(), ov=[lbl], cap_y=1600)
    k = (t - t1) / max(.1, d - t1)
    items = ground(hexc('7fb05a')) + sun_sky() + tree(-14, -30, 1.4) + tree(16, -36, 1.6) + monster(M(T(-3.6, 0, -6.0), Ry(.4)), t, 1.0, 'happy', arms='up', step=.4)
    items += potato(M(T(lerp(-1, 8, k), 0, lerp(-4, -10, k)), Ry(2.4)), t, 4.2, run=True, tongue=True)
    sx = lerp(-3.0, 12, k); items += [cyl(M(T(sx, 6 + 10 * math.sin(math.pi * min(1, k * 1.2)), lerp(-3, -14, k)), Rz(t * 8), S(.6, 6.0, .6)), hexc('6b4a2a'))]
    return dict(items=items, cam=fcm([(-7, 0, -6), (8, 0, -8)], 12, (.1, .05, 1), 44, 1.0), env=denv(), ov=[st('FETCH!', t, t1, size=150, y=300, bg=GREEN)], cap_y=1600)
def s_lonely(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t) + monster(M(T(-1.6, 0, -6.0), Ry(.3)), t, 1.0, 'happy', arms='hug', eyes='closed' if b else 'open') + potato(M(T(3.6, 0, -4.4), Ry(-.7)), t, 4.0, tongue=True, look=(-.8, .3))
    items += character(M(T(-2.0, 0, 3.6), Ry(.25)), ALFIE, P_(mouth='smile', eyes='happy'), t) + character(M(T(-.4, 0, 4.0), Ry(-.15)), SIS, P_(mouth='smile', eyes='happy', rarm=(.6, .4)), t)
    ov = [st("IT WASN'T ANGRY", t, .05, size=90, y=300, bg=NAVY)] + ([st('IT WAS LONELY', t, d * .45, size=100, y=440, bg=PURP)] if b else [])
    return dict(items=items, cam=fcm([(-6, 0, -6), (6.5, 0, -4.4), (-2.0, 0, 3.6)], 10.5, (0, .05, 1), lerp(42, 38, ease(sg)), 1.05), env=denv(), ov=ov, cap_y=1700)
def wheel_h(h): return [box(M(h, T(0, -.3, .6), Rx(.3), S(.4, 1.3, 1.3)), (.08, .08, .08), 0, .04), box(M(h, T(.22, -.3, .6), Rx(.3), S(.05, .65, .65)), (.7, .7, .74), .2, 0)]
def s_garden(t, d, G):
    sg = t / d; b = sg > .3; t2 = d * .66
    if t >= t2:
        items = garden(t) + monster(M(T(3.0, 0, -9.0), Ry(-.2)), t, 1.0, 'happy', sit=True, arms='wave') + character(M(T(-.8, 0, 2.6), Ry(.15)), DAD0, P_(mouth='sad', eyes='tired', rarm=(1.3, .2), rprop=wheel_h), t)
        return dict(items=items, cam=fcm([(-2.4, 0, 2.6), (.8, 0, 2.6)], 5.0, (0, .1, 1), 38, 1.3), env=denv(), ov=[tag('DAD STILL WANTS', 300, size=80), st('HIS CAR BACK', t, t2, size=100, y=440, bg=RED)], cap_y=1600)
    items = garden(t) + monster(M(T(0, 0, -9.0)), t, 1.0, 'happy', sit=True, arms='wave') + character(M(T(-2.2, 0, 2.6), Ry(.15)), ALFIE, P_(mouth='grin', eyes='happy'), t)
    items += character(M(T(-.6, 0, 3.0)), SIS, P_(mouth='grin', eyes='happy', larm=(2.4, .4)), t) + potato(M(T(1.2, 0, 3.2), Ry(-.3)), t, 1.0, walk=.3, tongue=True) + character(M(T(3.0, 0, 2.0), Ry(-.25)), DAD0, P_(mouth='flat', eyes='tired'), t)
    ov = [tag('NOW IT LIVES IN OUR GARDEN', 300, size=58)] + ([st('GARY', t, d * .3, size=160, y=460, bg=PURP)] if b else [])
    return dict(items=items, cam=fcm([(-6, 0, -9), (6, 0, -9), (-2.2, 0, 2.6), (3.0, 0, 2.0)], 8.0, (0, .1, 1), 40, 1.02), env=denv(), ov=ov, cap_y=1700)
def s_end(t, d, G):
    sg = t / d; b = sg > .45
    items = garden(t) + monster(M(T(1.0, 0, -9.0)), t, 1.0, 'happy', sit=True, arms='wave', look=(-.3, -.5)) + character(M(T(-.4, 0, 2.6), Ry(.1)), ALFIE, P_(mouth='smile', eyes='open', rarm=(2.0, .3), rprop=crayon_h(MP)), t)
    items += potato(M(T(1.4, 0, 3.0), Ry(-.3)), t, 1.0, tongue=True)
    ov = [st('WHAT WOULD YOU DRAW?', t, .05, size=86, y=300, bg=GREEN)] + ([st('CAREFUL...', t, d * .45, size=100, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=fcm([(-1.6, 0, 2.6), (2.2, 0, 3.0)], 4.2, (0, .14, 1), lerp(40, 34, ease(sg)), 1.3), env=denv(), ov=ov, cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whatever you draw comes to life. [flat] Exactly how you drew it.", fn=s_hook, music=.9, pad=.25, sfx=P((.02, 'boom', .4), (.35, 'pop', .6), (.62, 'ding', .35))),
    dict(say="[n] Dad drew himself a sports car. [flat] With square wheels.", fn=s_dad, music=1.0, pad=.15, sfx=P((.55, 'pop', .6),)),
    dict(say="[flat] He bumps to work. Thud. Thud. Thud.", fn=s_bump, music=1.0, pad=.2, sfx=lambda d, v: [(k * (math.pi / 2 / 5.0), 'thud', .55) for k in range(1, int(d / (math.pi / 2 / 5.0)) + 1)]),
    dict(say="[n] Nan drew a cat in nineteen seventy one. [flat] Its legs are really long. [flat] It looks in the upstairs windows.", fn=s_nan, music=1.0, pad=.15, sfx=P((.42, 'pop', .5), (.72, 'ding', .35))),
    dict(say="[n] Mr Hale drew a teaching assistant. [flat] A stick man. [flat] He marks the homework. Everyone gets a smiley face.", fn=s_hale, music=1.0, pad=.15, sfx=P((.02, 'pop', .5), (.62, 'ding', .45))),
    dict(say="[n] Me? I'm Alfie. [flat] The worst drawer in town.", fn=s_me, music=.8, pad=.2, sfx=P((.4, 'buzz', .3),)),
    dict(say="[n] This is my dog. [flat] He's a potato with legs. [flat] He's called Potato. [flat] He's scared of chips.", fn=s_dog, music=.9, pad=.2, sfx=P((.2, 'pop', .4), (.47, 'ding', .35), (.72, 'scratch', .3))),
    dict(say="[n] But one day, my little sister draws a monster.", fn=s_sis, music=.7, pad=.2, sfx=P((.55, 'riser', .35),)),
    dict(say="[drama] A massive one. [n] Purple crayon. Three eyes. Ten arms.", fn=s_massive, music=1.1, pad=.2, sfx=P((.02, 'boom', .6), (.25, 'whoosh', .3), (.5, 'whoosh', .3), (.72, 'whoosh', .3))),
    dict(say="[n] It stomps through town. [flat] It sits on the church.", fn=s_stomp, music=1.1, pad=.2, sfx=P((.1, 'thud', .5), (.3, 'thud', .5), (.62, 'boom', .55))),
    dict(say="[flat] It eats Dad's car. [flat] Square wheels and all.", fn=s_car, music=1.0, pad=.2, sfx=P((.52, 'snap', .5), (.6, 'thud', .3))),
    dict(say="[n] So the best artists in town draw knights. [n] And a tank. [flat] Perfect drawings.", fn=s_artists, music=1.0, pad=.15, sfx=P((.45, 'pop', .6), (.7, 'ding', .4))),
    dict(say="[flat] It eats those too.", fn=s_eat, music=.9, pad=.3, sfx=P((.3, 'snap', .5), (.75, 'sad_trombone', .3))),
    dict(say="[n] Then everyone looks at me. [flat] The worst drawer in town.", fn=s_look, music=.5, pad=.3, sfx=P((.1, 'scratch', .3),)),
    dict(say="[drama] So I draw the only thing I can. [n] A wobbly friend.", fn=s_draw, music=.6, pad=.2, sfx=P((.5, 'pop', .4),)),
    dict(say="[n] Another potato. [punch] A really big one.", fn=s_big, music=1.0, pad=.25, sfx=P((.42, 'boom', .6), (.44, 'pop', .6))),
    dict(say="[n] The monster stops. [n] It looks. [up] And they play fetch.", fn=s_fetch, music=1.0, pad=.25, sfx=P((.32, 'riser', .3), (.62, 'whoosh', .45), (.65, 'cheer', .35))),
    dict(say="[sad] It wasn't angry. [n] It was lonely.", fn=s_lonely, music=.7, pad=.35, sfx=P((.45, 'ding', .3),)),
    dict(say="[n] Now it lives in our garden. [flat] It's called Gary. [flat] Dad still wants his car back.", fn=s_garden, music=1.0, pad=.25, sfx=P((.3, 'pop', .5), (.66, 'sad_trombone', .3))),
    dict(say="[q] What would you draw? [flat] Careful. In this town, it comes to life.", fn=s_end, music=1.0, pad=.5, sfx=P((.05, 'ding', .4), (.45, 'boom', .35))),
]
