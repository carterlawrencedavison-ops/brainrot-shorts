"""Short 126 — 'In this town, if you shut your eyes, nobody can see you.' Dad does it to eat the cheese (we can see the cheese). Hide and seek takes four days. Nobody's seen Grandad since lunch: he's having a nap, and Nan's just sat on him. Pip's ten and can't keep his eyes shut (he doesn't want to miss anything), so he's really bad at hide and seek. Christmas Eve he's still awake at midnight: something hits the roof, the chimney, the tree. A sack floating in the front room goes 'ow'. It's Santa, covered in plasters: that's why nobody's ever seen him, he's been driving with his eyes shut for four hundred years. Same shed nine times; last year Pip's present went to a duck. So Pip gets in and keeps his eyes open: left, left, church! Every house, not one bump. Christmas morning nobody believes him. He got a selfie. Santa blinked. That night Mum looks in his bed: it's empty. Then it snores. 'If you hear a bump on Christmas Eve, shout left a bit.' ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy, duck
from v94 import lounge_, house
from v108 import tbl
from v123 import arm, bed
from v125 import wallroom
from lib4 import SANTA

OUTFILE = 'Short 126 - Shut Your Eyes.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1260; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'four hundred': '400', 'four days': '4 days', 'nine times': '9 times'}
HIGHLIGHT = ['eyes', 'nobody', 'see', 'cheese', '4', 'days', 'nap', 'sat', 'pip', 'bad', 'roof', 'chimney', 'tree', 'floating', 'ow', '400', 'shed', '9', 'duck', 'left', 'church', 'bump', 'selfie', 'blinked', 'empty', 'snores', 'pillow']

PIP = dict(skin=SKIN2, shirt=hexc('35b0ff'), sleeve=hexc('35b0ff'), stripe=WHITE, pants=hexc('35b0ff'), hair=(hexc('1d1410'), 'spiky'), scale=.84, seed=1261)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None)
def plast(hd): # plasters, a bandage and a bump
    c = hexc('f0b890'); o = [box(M(hd, T(x, y, .67), Rz(a), S(.5, .17, .05)), c, .1, .02) for x, y, a in ((.36, 1.05, .5), (-.38, 1.02, -.4), (.0, .5, .25))]
    o += [box(M(hd, T(x, y, .7), Rz(a), S(.15, .15, .05)), WHITE, .1, 0) for x, y, a in ((.36, 1.05, .5), (-.38, 1.02, -.4), (.0, .5, .25))]
    return o + [box(M(hd, T(0, 1.18, 0), Rz(.1), S(1.36, .22, 1.36)), WHITE, .12, .04), ball(M(hd, T(.5, 1.5, .35), S(.55, .6, .55)), hexc('ff7a7a'), .15)]
SAN = dict(SANTA, head_extra=plast, scale=1.06)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); L = 'look'
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def poof(x, y, z, k, s=1.0): return [ball(M(T(x + math.cos(a) * 1.5 * k * s, y + math.sin(a) * 2.0 * k * s, z), S(1.3 * s * (1 - k))), WHITE, .4) for a in [i * .785 for i in range(8)]] if 0 < k < 1 else []
def street(t, n=16, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + (snow(t, (0, 0, 0), n, 18) if n else [])
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def van(t, d, x, z, s, t0, pose, yaw=0.0, shut=.35):
    """stand, shut eyes, vanish at t0 (0..1 of the shot)"""
    sg = t / d
    if sg >= t0: return poof(x, 2.8, z, (t - t0 * d) / .45)
    p = dict(DOWN, eyes=L, mouth='smile'); p.update(pose)
    if sg > t0 - shut / d * 1.0: p.update(eyes='closed')
    return character(M(T(x, 0, z), Ry(yaw)), s, p, t)
def cheese(m, bites=0):
    y = hexc('ffc62a'); o = [box(M(m, T(0, 0, 0), S(2.0 - .45 * bites, 1.1, 1.2)), y, .12, .06), box(M(m, T(0, .02, 0), S(2.02 - .45 * bites, .12, 1.22)), hexc('ffdf7a'), .15, 0)]
    return o + [ball(M(m, T(x, q, .58), S(.3, .3, .12)), hexc('d99a10'), .05) for x, q in ((-.5, .2), (.1, -.2), (.5, .25)) if x < .9 - .4 * bites]
def zzz(t, x=700, y=640):
    o = []
    for i in range(3):
        k = ((t * .5 + i / 3) % 1); o.append((ui.outlined_text('Z', size=120, fill=(255, 255, 255), sw=8), int(x + 130 * k + 20 * math.sin(t * 3 + i)), int(y - 300 * k), min(1, 3 * k) * min(1, 3 * (1 - k)), .5 + .6 * k))
    return o
def sack(m, s=1.0):
    c = hexc('a06a34'); r = hexc('ffd23a'); m = M(m, S(s)); return [ball(M(m, T(0, 1.4, 0), S(3.0, 2.9, 2.6)), c, .06), cyl(M(m, T(0, 2.75, 0), S(1.0, .5, 1.0)), c, .06), cyl(M(m, T(0, 2.62, 0), S(1.1, .18, 1.1)), r, .2), ball(M(m, T(0, 3.15, 0), S(1.5, .7, 1.4)), c, .06), box(M(m, T(0, 1.4, 1.3), S(1.1, 1.0, .1)), hexc('d42a2a'), .1, .05)]
def deer(m, t, i=0):
    c = hexc('9a643c'); b = .2 * math.sin(t * 9 + i); m = M(m, T(0, b, 0)); o = [box(M(m, T(0, 2.0, 0), S(2.5, 1.1, 1.1)), c, .05, .2), box(M(m, T(1.4, 3.0, 0), Rz(-.35), S(.6, 1.6, .7)), c, .05, .15), box(M(m, T(2.0, 3.7, 0), S(1.3, .8, .85)), c, .05, .2), ball(M(m, T(2.7, 3.65, 0), S(.42)), (1, .12, .1) if i == 0 else BLACK, .9 if i == 0 else 0)]
    for q in (-1, 1): o += [box(M(m, T(1.7, 4.6, q * .35), Rx(q * .35), S(.14, 1.3, .14)), hexc('d8c8a0'), .1, 0), box(M(m, T(2.0, 4.7, q * .5), Rz(-.9), S(.12, .7, .12)), hexc('d8c8a0'), .1, 0), box(M(m, T(2.0, 3.95, q * .44), S(.3, .34, .06)), WHITE, .2, 0), box(M(m, T(2.05, 3.95, q * .48), S(.13, .16, .05)), BLACK)]
    for x, q in ((-.9, 1), (.9, -1), (-.9, -1), (.9, 1)): o.append(box(M(m, T(x, 1.5, .35 * q), Rz(.7 * math.sin(t * 9 + x * 2 + i)), T(0, -.7, 0), S(.32, 1.5, .32)), c, .05, .05))
    return o
def sleigh(m, t, riders=lambda m: [], n=2):
    """sleigh flying along +x, riders stand in it"""
    r = hexc('d42a2a'); g = hexc('ffd23a'); o = [box(M(m, T(0, 1.5, 0), S(6.2, 1.9, 3.2)), r, .08, .3), box(M(m, T(-2.6, 2.9, 0), S(1.0, 2.0, 3.2)), r, .08, .3), box(M(m, T(0, 2.48, 0), S(6.4, .24, 3.4)), g, .25, .04), box(M(m, T(0, 1.4, 1.62), S(4.6, .22, .06)), g, .25, 0)]
    for q in (-1, 1): o += [box(M(m, T(.2, .1, q * 1.3), S(7.0, .22, .24)), g, .25, .05), box(M(m, T(3.7, .5, q * 1.3), Rz(.9), S(1.1, .22, .24)), g, .25, .05)] + [box(M(m, T(x, .4, q * 1.3), S(.2, .7, .2)), g, .2, 0) for x in (-1.8, 1.8)]
    for i in range(n):
        o += deer(M(m, T(6.6 + i * 4.3, .2, 0)), t, n - 1 - i); o.append(box(M(m, T(4.6 + i * 4.3, 2.6, .6), Rz(.04), S(3.6, .1, .1)), g, .2, 0))
    return o + riders(m)
def roofs(t, sp=9.0, y=-7, z=-12, n=9):
    """rooftops rushing past below, towards -x"""
    o = []
    for i in range(n):
        x = ((i * 9 - t * sp) % (n * 9)) - n * 4.5; h = 5 + (i * 7) % 4; c = ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[i % 4]
        o += [box(M(T(x, y + h / 2 - 3, z), S(7, h + 6, 6)), hexc(c), .04, .05), box(M(T(x, y + h + .2, z), S(7.8, .7, 6.8)), WHITE, .08, .2), box(M(T(x + 2, y + h + 1.4, z), S(1.2, 2.4, 1.2)), hexc('8a4a3a'), .04, .05)] + [box(M(T(x + q, y + h - 1.8, z + 3.05), S(1.4, 1.6, .1)), (1, .86, .5), .9, 0) for q in (-1.7, 1.7)]
    return o
def church(x, y, z): return [box(M(T(x, y, z), S(4.6, 16, 4.6)), hexc('b8b0a4'), .05, .05), box(M(T(x, y + 5.2, z + 2.35), S(1.8, 2.6, .1)), (1, .86, .5), .9, .1)] + [box(M(T(x, y + 8.4 + i * .8, z), S(5.0 - i * .72, .8, 5.0 - i * .72)), hexc('5a6478'), .05, .03) for i in range(7)] + [box(M(T(x, y + 14.8, z), S(.25, 2.2, .25)), hexc('ffd23a'), .3, 0), box(M(T(x, y + 15.2, z), S(1.3, .25, .25)), hexc('ffd23a'), .3, 0)]
def bigroof(t):
    o = ground(hexc('cdd8ea'), y=-6) + [box(M(T(0, -1.5, -2), S(18, 9, 9)), hexc('b0705a'), .03, .05), box(M(T(0, 3.1, -2), S(19.4, .7, 10.2)), WHITE, .08, .2)] + [box(M(T(5.4, 5.2, -4.4), S(2.2, 4.0, 2.0)), hexc('8a4a3a'), .03, .05), box(M(T(5.4, 7.3, -4.4), S(2.6, .5, 2.4)), WHITE, .08, .1)]
    for i, x in enumerate((-22, -11, 11, 22)): o += [(k, M(T(0, -6, 0), a), c, e, b) for k, a, c, e, b in house(x, -20, 7, 7 + i % 2, ('6b7a8f', 'a3866a', '7a6b8a', 'a85a48')[i])]
    return o + snow(t, (0, 0, 0), 14, 20) + stars(90, 180, t=t)

def s_hook(t, d, G):
    sg = t / d; items = street(t)
    for x, s, t0 in ((0, DAD0, .52), (-2.8, NAN0, .68), (2.8, folk(1), .82)): items += van(t, d, x, .4, s, t0, dict(mouth='smile'), -.05 * x, shut=.55)
    return dict(items=items, cam=fc(3.0, .4, sg, 41, 37, 7.6, .1), env=day_env(), ov=[st('GONE', t, d * .54, size=150, y=250)] if sg > .54 else [], cap_y=1600)
def s_cheese(t, d, G):
    sg = t / d; b = sg > .46; n = 0 if sg < .6 else 1 if sg < .78 else 2; Z = 3.4
    items = kitchen(t) + tbl(Z) + [cyl(M(T(-1.3, 2.4, Z), S(2.8, .12, 1.9)), WHITE, .1)]
    items += cheese(M(T(-1.2, 4.2 + .12 * math.sin(t * 5), Z + .5), Rz(.12 * math.sin(t * 4))), n)
    if n: items += [ball(M(T(-1.2 + .3 * math.sin(i * 2), 3.7 - ((t * 3 + i * .3) % 1.2), Z + .6), S(.14)), hexc('ffc62a'), .1) for i in range(4)]
    if not b: items += character(M(T(-1.2, .8, Z - 2.2), Ry(.1)), DAD0, dict(mouth='grin', eyes=L if sg < .3 else 'closed', larm=(1.25, -.3), rarm=(1.25, -.3)), t)
    else: items += poof(-1.2, 4.0, Z - 1.6, (t - .46 * d) / .4)
    items += character(M(T(1.9, .8, Z - 2.2), Ry(-.4)), MUM0, dict(mouth='flat', eyes=L, larm=(1.0, -.5), rarm=(1.0, -.5), hyaw=-.3, brows='angry' if b else None), t)
    return dict(items=items, cam=fc(2.8, Z - 1, sg, 40, 37, 7.8, .14), env=kenv(), ov=[tag('WE CAN SEE THE CHEESE', 250, size=66)] if sg > .62 else [], cap_y=1600)
def s_seek(t, d, G):
    sg = t / d; k = folk(5, scale=.84, hair=(hexc('d9a441'), 'long'), head_extra=None)
    items = street(t, 24) + character(M(T(lerp(-1.4, .9, sg), 0, .8), Ry(.5 * math.sin(t * 2))), k, dict(walk=.5, mouth='flat', eyes='tired', larm=(.1, .05), rarm=(2.2, -.4), hyaw=.5 * math.sin(t * 3)), t)
    c = fc(2.9, .6, sg, 41, 39, 7.4, .1)
    ov = [(ui.label_tag('HIDE AND SEEK: DAY 4', bg=(20, 20, 30), fg=(255, 210, 60), size=72), 540, 250)]
    ov += [bub(c, p, 'hehe', 'say', 64, t, d * a) for p, a in (((-3.0, 3.6, .6), .3), ((3.1, 4.4, -.4), .55)) if sg > a]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)
def s_grandad(t, d, G):
    sg = t / d; b = sg > .74; items = lounge_(t) + arm(-1.0 if not b else 0, .4, '4a6a9a', .1) + ([cyl(M(T(.75, 2.75, 1.1), S(.6, .7, .6)), WHITE, .1)] if not b else [])
    if not b: items += character(M(T(2.3, 0, .5), Ry(-.35)), NAN0, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.0, .1), hyaw=-.3 if sg > .4 else .3 * math.sin(t * 3)), t)
    else:
        items += character(M(T(0, 1.9, .7)), NAN0, dict(lleg=-1.5, rleg=-1.5, jump=-1.45, mouth='smile', eyes=L, larm=(.5, .1), rarm=(1.3, .1), rprop=lambda h: [cyl(M(h, T(0, 0, .5), S(.6, .7, .6)), WHITE)]), t)
    c = fc(2.7, .5, sg, 41, 38, 7.4)
    return dict(items=items, cam=c, env=cosy(t), ov=(zzz(t, 420, 830) + [tag('GRANDAD, MISSING SINCE LUNCH', 250, size=48)] if not b else [bub(c, (1.6, 2.4, 1.6), 'OOF', 'say', 100)]), cap_y=1600, shake=.1 if 0 < sg - .74 < .08 else 0)
def s_me(t, d, G):
    sg = t / d; b = sg > .66
    if not b:
        items = street(t) + character(M(T(0, 0, .8)), dict(PIP, pants=hexc('2b3a5a')), dict(mouth='open', talk=1, eyes='wide', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 10), .2) if sg < .25 else (.1, .05)), t)
        return dict(items=items, cam=fc(1.7, .8, sg, 40, 33, 6.4), env=day_env(), ov=[tag('PIP, 10', 250, size=84)], cap_y=1600)
    items = street(t) + [cyl(M(T(.35, 2.6, 1.6), S(.75, 5.4, .75)), hexc('7a5232')), ball(M(T(.35, 6.6, 1.2), S(4.2, 3.4, 3.4)), hexc('4a8a3a'))] + character(M(T(0, 0, .2)), dict(PIP, pants=hexc('2b3a5a')), dict(DOWN, mouth='flat', eyes='wide'), t)
    items += character(M(T(-3.0, 0, 1.0), Ry(.75)), folk(5, scale=.84, hair=(hexc('d9a441'), 'long')), dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.6, .1)), t)
    return dict(items=items, cam=fc(3.1, .6, sg, 41, 38, 7.8, .1), env=day_env(), ov=[st('FOUND', t, d * .78, bg=(40, 150, 80), size=130, y=250)] if sg > .78 else [], cap_y=1600)
def room_bed(t, x=0, z=.8, lump=None):
    w = hexc('8fb4dc'); o = room(floor=hexc('a0784f'), wall=w, wall2=hexc('7fa4cc'), w=24, d=18, h=12) + ground(hexc('a0784f'), y=-.04) + [box(M(T(0, 18, -9.2), S(60, 13, .4)), w, 0, 0)]
    o += [box(M(T(5.6, 6.6, -8.7), S(5, 4.4, .2)), (.1, .14, .32), .8, .02)] + [box(M(T(5.6, 6.6, -8.55), S(*q)), WHITE, 0, 0) for q in ((5.4, .3, .3), (.3, 4.8, .3))] + [ball(M(T(6.7, 7.6, -8.5), S(1.1, 1.1, .1)), (1, .96, .8), 1)]
    m = M(T(x, 0, z), S(1.25)); return o + [(k, M(m, a), c, e, b) for k, a, c, e, b in bed(0, 0)] + [box(M(T(x, 1.5, z + 3.2), S(3.8, 1.0, .14)), hexc('e0564a'), 0, .04)]
BEDN = lambda t: env(kenv(), sun_col=(.5, .5, .66), amb_sky=(.46, .47, .62))
def s_sleep(t, d, G):
    sg = t / d; n = 0 if sg < .55 else 1 if sg < .75 else 2
    items = room_bed(t) + character(M(T(0, 2.0, -1.6)), PIP, dict(lleg=-1.5, rleg=-1.5, jump=-1.4, mouth='flat' if sg > .3 else 'sad', eyes='wide', larm=(.75, -.1), rarm=(.75, -.1), hroll=.06 * math.sin(t * 2)), t)
    items += [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)]
    return dict(items=items, cam=cam((0, 6.6, lerp(13.5, 11.2, ease(sg))), (0, 3.5, -.6), 40), env=BEDN(t), ov=[tag('CHRISTMAS EVE', 250, size=76)] if sg < .5 else [(ui.label_tag(('', '23:10', '00:00')[n], bg=(20, 20, 30), fg=(255, 90, 60), size=130), 540, 260)] if n else [], cap_y=1600)
def s_bang(t, d, G):
    sg = t / d; n = 0 if sg < .46 else 1 if sg < .72 else 2
    if n == 0:
        k = min(1, sg / .24); a = 1 - k
        items = ground(hexc('dfe6f0')) + house(-11, -8, 6, 6, '6b7a8f') + house(11.5, -8, 6, 6, 'a3866a') + house(0, -3, 9.5, 7.2, 'a85a48') + stars(90, 180, t=t) + snow(t, (0, 0, 0), 14, 18)
        items += [(q, M(T(-.8 - 9 * a, 7.4 + 6 * a, -2.6), Rz(-.35 * a - .16 * (k == 1) + .0), S(.8), m), c, e, b) for q, m, c, e, b in sleigh(M(), t, n=0)]
        if k == 1:
            u = (sg - .24) / .16; items += poof(0, 7.9, 1.4, .3 + .7 * u, 1.7) if u < 1 else []
        return dict(items=items, cam=cam((0, 6.2, 19.5), (0, 6.2, -2), 44), env=nt(), ov=[st('BANG', t, d * .25, size=170, y=260)] if sg > .25 else [], cap_y=1600, shake=.25 if .24 < sg < .32 else 0)
    if n == 1:
        k = (sg - .46) / .26; r = random.Random(3); items = lounge(t, tree=False, fire=False) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0), box(M(T(0, 3.4, -8.4), S(9, 6.8, 1.6)), hexc('d8cbb5'), 0, .15), box(M(T(0, 2.4, -7.55), S(4.6, 4.4, .2)), hexc('1a1614'), 0, .02), box(M(T(0, 7.0, -8.0), S(10, .5, 2.6)), hexc('5b3d29'), 0, .05)]
        items += [ball(M(T(r.uniform(-2.4, 2.4) * (1 + 1.5 * k), r.uniform(.5, 2 + 3 * k), -7 + 4.5 * k * r.random()), S(r.uniform(.9, 2.3) * (1 - .35 * k))), hexc('3a3634'), .02) for _ in range(26)]
        return dict(items=items, cam=cam((0, 5, 8), (0, 3.8, -8), 42), env=cosy(t), ov=[st('CRASH', t, d * .47, size=170, y=260)], cap_y=1600, shake=.2 if k < .3 else 0)
    k = (sg - .72) / .28; w = M(T(.0, 0, -1.5), Rz(.3 * math.sin(t * 13) * (1 - .4 * k))); items = wallroom(t) + [(q, M(w, m), c, e, b) for q, m, c, e, b in tree_pine(0, 0, 1.15, lights=True, t=t)]
    r = random.Random(4); items += [ball(M(T(r.uniform(-4, 4), max(.3, 6 - 9 * k * r.uniform(.6, 1.2)), r.uniform(0, 2)), S(.55)), hexc(r.choice(('d42a2a', 'ffd23a', '35b0ff'))), .2) for _ in range(12)]
    return dict(items=items, cam=cam((0, 5.6, 14.5), (0, 4.6, -1), 44), env=cosy(t), ov=[st('WALLOP', t, d * .73, size=160, y=260)], cap_y=1600, shake=.2 if k < .3 else 0)
from v3 import lounge
def s_sack(t, d, G):
    sg = t / d; items = lounge_(t) + sack(M(T(-1.7, 2.2 + .25 * math.sin(t * 2.4), .2), Rz(.1 * math.sin(t * 2))), 1.05) + character(M(T(2.0, 0, .8), Ry(-.45)), PIP, dict(DOWN, mouth='flat' if sg < .7 else 'shock', eyes='wide', look=(-.8, .3)), t)
    c = fc(3.0, .5, sg, 41, 36, 7.4)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (-.4, 6.3, .2), 'ow', 'say', 120, t, d * .8)] if sg > .8 else [], cap_y=1600)
def s_open(t, d, G):
    sg = t / d; b = sg > .76
    items = lounge_(t) + character(M(T(2.0, 0, .8), Ry(-.4)), PIP, dict(mouth='open' if not b else 'shock', talk=1 if not b else 0, eyes='wide', larm=(.1, .05), rarm=(.9, .1) if not b else (.1, .05)), t)
    items += sack(M(T(-1.7 if not b else -3.6, 2.2 if not b else 0, .2 if not b else -1.6)), 1.05)
    if b: items += character(M(T(-1.5, 0, .5), Ry(.2)), SAN, dict(DOWN, mouth='flat', eyes='wide', look=(.6, 0)), t) + poof(-1.5, 3.4, 1.4, (t - .76 * d) / .4, 1.2)
    return dict(items=items, cam=fc(3.0, .5, sg, 40, 37, 7.6), env=cosy(t), ov=[], cap_y=1600, flash=.45 * max(0, 1 - abs(sg - .76) / .03))
def s_why(t, d, G):
    sg = t / d; b = sg > .42
    if not b:
        items = lounge_(t) + character(M(T(0, 0, .6)), SAN, dict(mouth='open', talk=.8, eyes='tired', larm=(.4, .5), rarm=(.4, .5)), t)
        return dict(items=items, cam=fc(1.7, .6, sg, 38, 33, 7.0), env=cosy(t), cap_y=1600)
    k = (sg - .42) / .58; hit = k > .62; x = lerp(-8, -2.4, min(1, k / .62)); bk = max(0, (k - .62) / .38)
    items = stars(120, 180, t=t) + roofs(t if not hit else 0, 0 if hit else 5, -9, -16) + church(5.3, -1.0, -3)
    m = M(T(x - 2.2 * ease(bk * 2), 3.0 + .3 * math.sin(t * 4), 0), Rz(.45 * math.sin(bk * 9) * (1 - bk)), S(.62))
    items += sleigh(m, t, lambda m: [box(M(m, T(1.4, 3.6, q), Rz(-.12), S(2.8, .1, .1)), hexc('ffd23a'), .2, 0) for q in (-.4, .4)] + sack(M(m, T(-1.0, 1.9, 0)), .8), n=1) + (poof(3.0, 5.0, 1, bk * 2, 1.6) if hit else [])
    c = cam((0, 5.2, 21), (0, 4.6, 0), 42)
    return dict(items=items, cam=c, env=nt(), ov=[(ui.label_tag('SANTA (EYES SHUT)', bg=(255, 255, 255), size=76), 540, 250)] + ([st('BONK', t, d * (.42 + .58 * .62), size=150, y=430)] if hit else []), cap_y=1600, shake=.2 if 0 < bk < .3 else 0)
def scooter(m):
    g = hexc('ff4f8a'); return [box(M(m, T(0, .55, .4), S(1.1, .22, 4.0)), g, .08, .06), box(M(m, T(0, 2.2, 2.2), Rx(-.12), S(.22, 3.4, .22)), hexc('c8ccd6'), .1, 0), box(M(m, T(0, 3.9, 2.0), S(2.0, .24, .24)), BLACK)] + [cyl(M(m, T(0, .4, z), Rz(1.571), S(.85, .3, .85)), BLACK) for z in (-1.2, 2.3)]
def s_shed(t, d, G):
    sg = t / d; b = sg > .46
    if not b:
        n = min(9, 1 + int(sg / .4 * 9)); items = ground(hexc('eef2f8')) + [i for x in (-8, 8.5) for i in tree_pine(x, -9, 1.3, snow=True)] + [box(M(T(0, 3.4, -4), S(6.6, 6.8, 5)), hexc('8a5f38'), 0, .05), box(M(T(0, 7.0, -4), S(7.6, .6, 6)), WHITE, .05, .15), box(M(T(0, 2.6, -1.45), S(2.4, 5.0, .12)), hexc('5e4026'), 0, .03), ball(M(T(.8, 2.6, -1.3), S(.3)), hexc('ffd23a'), .2)] + [box(M(T(x, 3.4, -1.46), S(.1, 6.6, .06)), hexc('6e4a2a'), 0, 0) for x in (-2.6, -1.8, 1.8, 2.6)]
        for i in range(n): items += gift(M(T(-3.2 + (i % 5) * 1.6 + (.8 if i > 4 else 0), 1.65 if i > 4 else 0.1, 1.0), Ry(.2 * math.sin(i * 3))), hexc(('d42a2a', '2f7de0', '3a8f4a', '7a4fd0', 'e8a020')[i % 5]), s=1.35)
        return dict(items=items, cam=fc(3.6, .4, sg, 42, 39, 8.2, .1), env=day_env(), ov=[(ui.label_tag(f'SHED: {n} PRESENTS', bg=(20, 20, 30), fg=(255, 210, 60), size=80), 540, 250)], cap_y=1600)
    k = (sg - .46) / .54; items = ground(hexc('eef2f8')) + snow(t, (0, 0, 0), 14, 16) + [cyl(M(T(0, .03, -6), S(18, .05, 7)), hexc('9fd0ee'), .1)] + [i for x in (-7, 7) for i in tree_pine(x, -11, 1.3, snow=True)]
    m = M(T(lerp(-2.6, 1.0, ease(k)), 0, lerp(-2.5, 1.2, ease(k))), Ry(.35), S(1.25)); items += scooter(m) + duck(M(m, T(0, .65, -.3)), t)[:11] + [ball(M(m, T(0, 4.0, .65), S(1.5, .9, 1.6)), hexc('35b0ff'), .1)]
    return dict(items=items, cam=fc(2.9, .4, k, 41, 37, 7.2, .12), env=day_env(), ov=[tag('MY PRESENT, LAST YEAR', 250, size=62)], cap_y=1600)
def s_drive(t, d, G):
    sg = t / d; n = -1 if sg < .66 else 0 if sg < .76 else 1 if sg < .86 else 2; vis = sg < .36
    y = 2.6 + .3 * math.sin(t * 3); til = 0 if n < 0 else .16 * (1 if n < 2 else -1.6)
    def ride(m):
        o = character(M(m, T(1.5, 1.1, .5), Ry(.45)), dict(PIP, hat=('santa', hexc('d42a2a'))), dict(mouth='open' if n >= 0 else 'smile', eyes='wide', larm=(.2, .05), rarm=(.3, .05) if n < 0 else (1.5, .9 if n < 2 else .2), hyaw=.0), t)
        if vis: o += character(M(m, T(-1.0, .7, -.1), Ry(.3)), SAN, dict(DOWN, mouth='smile', eyes=L if sg < .24 else 'closed'), t)
        else: o += poof(-1.0, 4.4, .8, (t - .36 * d) / .4, 1.1)
        return o
    items = stars(120, 180, t=t) + roofs(t, 14, -9.5, -13) + sleigh(M(T(-2.0, y, 0), Rz(til)), t, ride, n=1)
    if n == 2: items += church(lerp(13, 3, (sg - .86) / .14), -3.0, -7)
    c = cam((lerp(1.0, .2, sg), 5.8, lerp(17, 14.5, sg)), (-.7, 5.2, 0), 47)
    return dict(items=items, cam=c, env=nt(), ov=[st(('LEFT!', 'LEFT!', 'CHURCH!')[n], t, d * (.66, .76, .86)[n], size=170, y=270)] if n >= 0 else [], cap_y=1600)
def s_smooth(t, d, G):
    sg = t / d; b = sg > .46; sh = lambda o: [(q, M(T(0, 3.45, 0), m), c, e, bb) for q, m, c, e, bb in o]
    items = bigroof(t) + sh(sleigh(M(T(-4.6, 0, -5.0), S(.8)), t, n=0) + sack(M(T(3.0, 0, -3.6)), .75) * 1)
    items += sh(character(M(T(-1.6, 0, 0), Ry(.2)), SAN, dict(mouth='smile' if not b else 'open', talk=.8 if b else 0, eyes='wide' if not b else 'tired', larm=(1.25, -.5) if b else (.1, .05), rarm=(.1, .05), hyaw=.3 if b else 0), t) + character(M(T(1.8, 0, .2), Ry(-.2)), dict(PIP, hat=('santa', hexc('d42a2a'))), dict(DOWN, mouth='grin' if not b else 'smile', eyes='wide', hyaw=-.3 if b else 0), t))
    c = frame_cam([(-2.9, 3.4, 0), (2.9, 3.4, 0)], (0, .08, 1), fov=lerp(41, 37, ease(sg)), margin=1.05, height=7.2)
    return dict(items=items, cam=c, env=nt(sky_bot=(.45, .3, .42)), ov=[(ui.label_tag('BUMPS: 0', bg=(40, 150, 80), fg=(255, 255, 255), size=110), 540, 250)] if not b else [], cap_y=1600)
def border():
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); w = (250, 250, 252, 255); dr.rectangle((0, 0, 1080, 150), fill=w); dr.rectangle((0, 1380, 1080, 1920), fill=w); dr.rectangle((0, 0, 60, 1920), fill=w); dr.rectangle((1020, 0, 1080, 1920), fill=w); return im
BORD = border()
def phone(h): return [box(M(h, T(0, .1, .35), Rx(-.4), S(.9, 1.5, .14)), BLACK, 0, .05), box(M(h, T(0, .1, .45), Rx(-.4), S(.78, 1.35, .06)), (.5, .75, 1), .8, 0)]
def s_selfie(t, d, G):
    sg = t / d; b = sg > .52
    if not b:
        items = lounge_(t) + character(M(T(0, 0, 1.2)), PIP, dict(mouth='open', talk=1, eyes='wide', larm=(1.6, .5), rarm=(2.0, .2), rprop=phone), t)
        for x, s in ((-2.7, MUM0), (2.7, DAD0)): items += character(M(T(x, 0, 0), Ry(-.13 * x)), s, dict(larm=(1.0, -.5), rarm=(1.0, -.5), mouth='flat', eyes=L, hyaw=-.12 * x), t)
        return dict(items=items, cam=fc(3.0, .4, sg, 41, 38, 7.4), env=cosy(t), ov=[tag('CHRISTMAS MORNING', 250, size=70)], cap_y=1600)
    items = bigroof(0) + [(q, M(T(0, 3.45, 0), m), c, e, bb) for q, m, c, e, bb in character(M(T(-.95, 0, .6), Ry(.12)), dict(PIP, hat=('santa', hexc('d42a2a'))), dict(mouth='grin', eyes='wide', larm=(1.9, .5), rarm=(.1, 1.1)), 1.0) + sleigh(M(T(-2, 0, -6), S(.8)), 0, n=0)]
    return dict(items=items, cam=dict(eye=(0, 8.0, 9.6), target=(.1, 6.4, 0), fov=42), env=nt(), locked=True, ov=[(BORD, 540, 960), (ui.outlined_text('ME AND SANTA', size=84, fill=(20, 20, 30), stroke=(250, 250, 252), sw=2, shadow=False), 540, 1470)], cap_y=1660, flash=.5 * max(0, 1 - (sg - .52) / .04))
def s_bed(t, d, G):
    sg = t / d; b = sg > .56
    items = room_bed(t, -.6, .8) + [box(M(T(-.6, 2.35, 1.2), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25), ball(M(T(-.6, 2.7 + .1 * math.sin(t * 2.6), .7), S(2.4, 1.3 + .16 * math.sin(t * 2.6), 3.2)), hexc('e0564a'))]
    items += character(M(T(2.6, 0, -.4), Ry(-.6)), MUM0, dict(mouth='shock' if not b else 'smile', eyes='wide' if not b else L, larm=(.1, .05), rarm=(.1, .05) if not b else (.9, -.3), lean=.1 if not b else .28, hpitch=.1), t)
    return dict(items=items, cam=cam((.9, 6.4, lerp(16.5, 14.4, ease(sg))), (.9, 3.4, -.4), 41), env=BEDN(t), ov=(zzz(t, 400, 800) if b else []) + ([tag('EMPTY?', 250, size=84)] if sg < .5 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = street(t, 20, True) + stars(80, 180, t=t)
    sx = lerp(-10, 12, sg); items += [(q, M(T(sx, 11.2 + .5 * math.sin(t * 3), -10), Rz(.12 * math.sin(t * 5)), S(.5), m), c, e, b) for q, m, c, e, b in sleigh(M(), t, n=2)]
    items += van(t, d, 0, .8, dict(PIP, pants=hexc('2b3a5a'), hat=('beanie', hexc('e8302a'), WHITE)), .8, dict(mouth='open' if sg < .62 else 'grin', talk=1 if sg < .62 else 0, eyes='wide', rarm=(2.4, .3) if .4 < sg < .62 else (.1, .05)), shut=.45)
    return dict(items=items, cam=cam((0, 5.6, 15.0), (0, 5.2, -1), 43), env=nt(), ov=[tag('WHAT WOULD YOU DO IF NOBODY SAW?', 1350, dark=True, size=42)] if sg > .5 else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you shut your eyes, [flat] nobody can see you.", fn=s_hook, music=1.0, pad=.45, sfx=P((.02, 'whoosh', .4), (.52, 'pop', .7), (.68, 'pop', .6), (.82, 'pop', .6))),
    dict(say="[n] Dad does it to eat the cheese. [flat] We can see the cheese.", fn=s_cheese, music=1.0, pad=.3, sfx=P((.46, 'pop', .6), (.62, 'snap', .5), (.78, 'snap', .5))),
    dict(say="[n] Hide and seek takes about four days.", fn=s_seek, music=1.0, pad=.45, sfx=P((.02, 'whoosh', .4), (.3, 'pop', .4), (.55, 'pop', .4))),
    dict(say="[n] Nobody's seen Grandad since lunch. He's having a nap. [flat] Nan's just sat on him.", fn=s_grandad, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .3), (.74, 'thud', .8))),
    dict(say="[up] Me? I'm Pip. I'm ten. [n] I can't keep my eyes shut. I don't want to miss anything. [flat] I'm really bad at hide and seek.", fn=s_me, music=.95, pad=.35, sfx=P((.02, 'pop', .4), (.66, 'whoosh', .4), (.78, 'ding', .6))),
    dict(say="[n] Christmas Eve, Mum says, go to sleep, or Santa won't come. [sad] So I try. [flat] And I try.", fn=s_sleep, music=.5, pad=.6, sfx=P((.55, 'snap', .5), (.75, 'snap', .5))),
    dict(say="[drama] Then something hits the roof. [n] Then the chimney. [flat] Then the tree.", fn=s_bang, music=.5, pad=.4, sfx=P((.24, 'boom', 1.0), (.47, 'boom', .9), (.73, 'thud', 1.0), (.8, 'ding', .4))),
    dict(say="[whisper] There's a sack, floating in our front room. [n] And it goes, ow.", fn=s_sack, music=.4, pad=.5, sfx=P((.05, 'riser', .3), (.8, 'pop', .5))),
    dict(say="[n] I go, you can open your eyes. I won't tell anyone. [drama] And he does.", fn=s_open, music=.4, pad=.7, sfx=P((.76, 'boom', .7), (.78, 'ding', .5))),
    dict(say="[n] That's why nobody's ever seen him. [flat] He's been driving with his eyes shut, for four hundred years.", fn=s_why, music=.9, pad=.45, sfx=P((.42, 'whoosh', .6), (.78, 'boom', .9))),
    dict(say="[n] He's been to the same shed nine times. [flat] Last year, he gave my present to a duck.", fn=s_shed, music=1.0, pad=.4, sfx=P((.05, 'pop', .3), (.15, 'pop', .3), (.25, 'pop', .3), (.35, 'pop', .3), (.47, 'whoosh', .5), (.8, 'ding', .5))),
    dict(say="[up] So I get in. He shuts his eyes. I keep mine open. [hype] Left! Left! Church!", fn=s_drive, music=1.15, pad=.4, sfx=P((.02, 'whoosh', .5), (.36, 'pop', .6), (.66, 'whoosh', .6), (.76, 'whoosh', .6), (.88, 'whoosh', .9))),
    dict(say="[n] Every house. Not one bump. [sad] He goes, I could've done with you four hundred years ago.", fn=s_smooth, music=.6, pad=.55, sfx=P((.05, 'ding', .6),)),
    dict(say="[n] Christmas morning, nobody believes me. I got a selfie with him. [flat] He blinked.", fn=s_selfie, music=.9, pad=.8, sfx=P((.52, 'snap', .8), (.82, 'sad_trombone', .4))),
    dict(say="[n] That night, Mum looks in my bed. It's empty. [sad] Then it snores. So she says night night, to the pillow.", fn=s_bed, music=.4, pad=.7, sfx=P((.02, 'door', .5),)),
    dict(say="[up] So if you hear a bump on Christmas Eve, [flat] shout, left a bit.", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'whoosh', .5), (.8, 'pop', .7))),
]
