"""Short 158 — 'I'm the villain, but...' spinning-chair trend (spin round in a big chair, confess the villain move, give the very reasonable reason), family Christmas Day edition. 'On Christmas Day, everyone in my family is the villain. But they've all got a reason.' Dad: turned the heating off (the oven's been on since six). Nan: hid the good chocolates in the sewing tin. Grandad: fell asleep in Monopoly with all the money (in his cardigan). YOU CHOOSE little brother's villain move: A tells Nan her present is socks (she still acts surprised, best acting of the year) / B unplugs the Christmas lights to charge his tablet (the whole street goes dark). Then Mum spins round: 'I'm the villain. But I invited all of you.' 'Because' loops into 'On Christmas Day, everyone in my family is the villain.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v145 import fc
from v104 import cat

OUTFILE = 'Short 158 - Everyone Is The Villain At Christmas.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 132; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1580; HANDHELD = True; GRADE = True
CAP_FIX = {'since six.': 'since 6.', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['villain', 'villain.', 'reason.', 'heating', 'oven', 'chocolates', 'tin', 'sewing', 'monopoly', 'money', 'cardigan.', 'socks.', 'surprised.', 'acting',
             'lights', 'tablet.', 'dark.', 'mum', 'invited']

L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
CARDI = hexc('8a6a4a'); GRAN = dict(GRANDAD, glasses=None, shirt=CARDI, sleeve=CARDI)
BRO = dict(skin=SKIN, shirt=hexc('2bb5a5'), sleeve=hexc('2bb5a5'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('5c3317'), 'spiky'), scale=.72, seed=1581)
RED = hexc('d42a2a')

def venv(k=1.0):
    """dim villain lighting: red rim, cold fill"""
    return env(INDOOR, sun_col=(.32 * k, .26 * k, .3 * k), amb_sky=(.34 * k, .28 * k, .32 * k), amb_gnd=(.16 * k, .12 * k, .12 * k),
               lights=[((-6, 6, 6), (1.4 * k, .25 * k, .2 * k), 18), ((6, 5, 6), (.4 * k, .45 * k, 1.0 * k), 16), ((6, 2.5, -8), (1.0 * k, .5 * k, .2 * k), 14)], shadow_center=(0, 2, 0), shadow_size=18)
def vchair(m):
    c = hexc('1c1c22'); g = hexc('b8902a')
    o = [cyl(M(m, T(0, .1, 0), S(1.6, .2, 1.6)), hexc('2a2a30'), .1), cyl(M(m, T(0, .7, 0), S(.25, 1.2, .25)), hexc('2a2a30')),
         box(M(m, T(0, 1.45, 0), S(3.2, .6, 2.8)), c, 0, .25), box(M(m, T(0, 4.0, -1.35), S(3.4, 5.4, .6)), c, 0, .35)]
    o += [box(M(m, T(q * 1.55, 2.1, -.1), S(.5, .9, 2.6)), c, 0, .2) for q in (-1, 1)]
    return o + [box(M(m, T(0, 6.55, -1.35), S(3.0, .18, .7)), g, .2, .05)]
def spin(t, t0=0.0, dur=.55): return math.pi * (1 - eout(min(1, max(0, (t - t0) / dur))))
def seat(t, sty, pose, yaw, x=0.0, z=1.2):
    m = M(T(x, 0, z), Ry(yaw)); return vchair(M(m, T(0, 0, -.3))) + character(M(m, T(0, .45, 0)), sty, dict(SIT, **pose), t)
def vcam(sg, w=1.6): return fc(w, 1.2, sg, 40, 34, 4.6, .1)
def tin(h): return [cyl(M(h, T(0, -.35, .6), S(1.1, .5, 1.1)), hexc('1e4aa0'), .15), cyl(M(h, T(0, -.08, .6), S(1.12, .06, 1.12)), hexc('d8c070'), .3)]
def sew(t):  # open tin on her lap: chocolates, a needle and thread on top
    return [cyl(M(T(0, 3.0, 2.6), S(1.1, .45, 1.1)), hexc('1e4aa0'), .15), ball(M(T(-.3, 3.3, 2.6), S(.3)), hexc('e8c040'), .5), ball(M(T(.3, 3.3, 2.5), S(.3)), hexc('9b2a8a'), .5),
            ball(M(T(0, 3.35, 2.9), S(.28)), hexc('2e9a4a'), .5), cyl(M(T(.1, 3.4, 2.7), Rz(1.2), S(.04, .7, .04)), hexc('d0d0d8'), .5)]
def cash(t):  # monopoly money sticking out of the cardigan
    cols = ('e8a0c0', 'f0e070', '90d0a0', 'a0c8f0', 'f0b070')
    return [box(M(T(-.7 + i * .35, 2.9 + .1 * (i % 2), 1.85), Rz(.4 * math.sin(i * 2.3)), S(.6, .4, .05)), hexc(cols[i % 5]), .2, 0) for i in range(5)]
def socks(m): return [box(M(m, T(q * .35, 0, 0), Rz(q * .3), S(.45, 1.1, .2)), hexc('d42a2a'), .1, .1) for q in (-1, 1)] + [box(M(m, T(q * .35, .5, 0), Rz(q * .3), S(.47, .25, .22)), WHITE) for q in (-1, 1)]
def tablet(h): return [box(M(h, T(0, -.2, .5), Rx(-.5), S(1.3, .9, .08)), hexc('1a1a1e'), 0, .04), box(M(h, T(0, -.2, .55), Rx(-.5), S(1.15, .75, .03)), (.4, .7, 1.0), .9, 0)]
def plug(t, on=True):
    o = [box(M(T(-6.5, .9, -10.6), S(.8, .8, .1)), WHITE, .1, .05)]
    o += [cyl(M(T(-6.5 - i * .3, .25, -10.2 + i * .9), Rx(1.57), Rz(.3 * math.sin(i)), S(.06, .5, .06)), hexc('2a2a2a')) for i in range(6)]
    return o
def vstamp(t, t0=.45, y=300): return st("I'M THE VILLAIN", t, t0, bg=(20, 10, 14), size=96, y=y, rot=-2)
def but(txt, t, sg, at=.5, y=440): return [(ui.stamp('BUT... ' + txt, bg=(250, 250, 252), fg=(20, 20, 20), size=52, rot=0), 540, y)] if sg > at else []

def s_hook(t, d, G):
    sg = t / d; items = lounge(t)
    for i, (x, s) in enumerate(((-3.9, DAD0), (-1.3, NAN0), (1.3, GRAN), (3.9, MUM0))):
        items += character(M(T(x, 0, 2.2), Ry(-.08 * x)), s, dict(mouth='smile', eyes='tired', larm=(.9, -.5), rarm=(.9, -.5), hyaw=-.06 * x), t)
    items += character(M(T(0, 0, 4.0)), BRO, dict(mouth='grin', eyes='tired', larm=(.9, -.5), rarm=(.9, -.5)), t)
    return dict(items=items, cam=fc(3.6, 2.8, sg, 38, 33, 4.4, .1), env=venv(), ov=[st('CHRISTMAS DAY', t, .05, size=96, y=290, rot=-3, bg=(40, 150, 80))] + ([st("EVERYONE'S THE VILLAIN", t, d * .35, size=70, y=430, bg=(20, 10, 14))] if sg > .35 else []), cap_y=1600, vig=.3)
def s_dad(t, d, G):
    sg = t / d; items = lounge(t) + seat(t, DAD0, dict(mouth='flat', eyes='tired', larm=(.6, .3), rarm=(.6, .3)), spin(t))
    ov = ([vstamp(t, .4)] if t > .4 else []) + but('THE HEATING: OFF', t, sg, .35) + ([st('OVEN ON SINCE 6AM', t, d * .7, size=80, y=580, bg=(230, 110, 30))] if sg > .7 else [])
    return dict(items=items, cam=vcam(sg), env=venv(), ov=ov, cap_y=1600, vig=.35)
def s_nan(t, d, G):
    sg = t / d; items = lounge(t) + seat(t, NAN0, dict(mouth='smile', eyes='tired', larm=(.8, .2), rarm=(.8, .2)), spin(t)) + (sew(t) if t > .5 else [])
    ov = ([vstamp(t, .4)] if t > .4 else []) + but('HID THE GOOD CHOCS', t, sg, .3) + ([st('IN THE SEWING TIN', t, d * .65, size=84, y=580, bg=(30, 74, 160))] if sg > .65 else [])
    return dict(items=items, cam=vcam(sg), env=venv(), ov=ov, cap_y=1600, vig=.35)
def s_gran(t, d, G):
    sg = t / d; asleep = sg > .45
    items = lounge(t) + seat(t, GRAN, dict(mouth='open' if asleep else 'flat', eyes='closed' if asleep else 'tired', larm=(.6, .3), rarm=(.6, .3), hpitch=.2 if asleep else 0), spin(t)) + (cash(t) if t > .5 else [])
    items += [box(M(T(0, 2.75, 3.4), S(2.6, .1, 2.6)), hexc('d8e8d0'), .1, .02)]
    ov = ([vstamp(t, .4)] if t > .4 else []) + but('ASLEEP IN MONOPOLY', t, sg, .3) + ([st('ALL THE MONEY', t, d * .65, size=96, y=580, bg=(60, 160, 90))] if sg > .65 else [])
    return dict(items=items, cam=vcam(sg), env=venv(), ov=ov, cap_y=1600, vig=.35)
def s_choice(t, d, G):
    items = lounge(t) + seat(t, BRO, dict(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(.6, .3)), 0)
    return dict(items=items, cam=fc(1.4, 1.2, 0, 40, 40, 4.0, .1), env=venv(), ov=[C.choice_ov(t, d, 'His villain move?', "Tell Nan it's socks", 'Unplug the lights', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300, vig=.3)
def s_A(t, d, G):
    sg = t / d; b = sg > .45; items = lounge(t)
    items += character(M(T(-1.9, 0, 2.6), Ry(.5)), BRO, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.2, .4), talk=0 if b else 1), t)
    items += character(M(T(1.9, 0, 2.4), Ry(-.5)), NAN0, dict(mouth='shock' if b else 'flat', eyes='wide' if b else L, larm=(2.3, .5) if b else (.1, .05), rarm=(2.3, .5) if b else (.1, .05)), t)
    if b: items += socks(M(T(1.9, 6.0, 2.6), Rz(.2 * math.sin(t * 3))))
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.6, .1), env=venv(1.3), ov=[C.banner_ov(t, 'A', "Tell Nan it's socks", y=140)] + ([st('"OOH! SOCKS!"', t, d * .45, size=96, y=420, bg=(200, 40, 40))] if b else []) + ([tag('BEST ACTING OF THE YEAR', 560, size=62)] if sg > .7 else []), cap_y=1600)
def s_B(t, d, G):
    sg = t / d; off = sg > .5; items = lounge(t) if not off else lounge(0.0)
    if off: items = [i for i in items]  # tree lights read as off under the dark env
    items += plug(t) + character(M(T(-1.2, 0, 2.6), Ry(.4)), BRO, dict(mouth='grin' if not off else 'shock', eyes='happy' if not off else 'wide', larm=(.1, .05), rarm=(1.3, .4), rprop=tablet), t)
    items += character(M(T(2.4, 0, 1.4), Ry(-.4)), DAD0, dict(mouth='shock' if off else 'smile', eyes='wide' if off else 'tired', larm=(.1, .05), rarm=(.1, .05)), t)
    e = venv(1.2) if not off else env(venv(.35), lights=[((-1.2, 3.6, 4.4), (.3, .55, 1.0), 10)])
    return dict(items=items, cam=fc(2.6, 2.2, sg, 40, 36, 5.2, .1), env=e, ov=[C.banner_ov(t, 'B', 'Unplug the lights', y=140)] + ([st('TO CHARGE HIS TABLET', t, d * .2, size=70, y=420, bg=(30, 74, 160))] if sg > .2 else []) + ([st('THE WHOLE STREET: DARK', t, d * .55, size=70, y=560, bg=(20, 10, 14))] if off else []), cap_y=1600, vig=.5 if off else .3)
def s_loop(t, d, G):
    sg = t / d; items = lounge(t) + seat(t, MUM0, dict(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(.6, .3)), spin(t, .1))
    items += cat(M(T(0, 2.75, 2.35), S(.3)), t, 'happy', tail=1.0) if t > .5 else []
    ov = ([vstamp(t, .5)] if t > .5 else []) + but('I INVITED ALL OF YOU', t, sg, .6)
    return dict(items=items, cam=vcam(sg), env=venv(), ov=ov, cap_y=1600, vig=.35)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] On Christmas Day, everyone in my family is the villain.", fn=s_hook, music=1.0, pad=.25, sfx=P((.02, 'boom', .5), (.36, 'riser', .3))),
    dict(say="[flat] I'm the villain. [n] But I turned the heating off. [flat] The oven's been on since six.", fn=s_dad, music=1.0, pad=.2, sfx=P((.0, 'whoosh', .6), (.02, 'scratch', .3), (.72, 'ding', .4))),
    dict(say="[flat] I'm the villain. [n] But I hid the good chocolates. [flat] In the sewing tin.", fn=s_nan, music=1.0, pad=.2, sfx=P((.0, 'whoosh', .6), (.66, 'pop', .5))),
    dict(say="[flat] I'm the villain. [n] But I fell asleep in Monopoly. [flat] With all the money.", fn=s_gran, music=1.0, pad=.2, sfx=P((.0, 'whoosh', .6), (.66, 'cash', .5))),
    dict(say="[n] You choose his villain move. A, tell Nan it's socks. B, unplug the lights. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A, he tells Nan it's socks. [flat] Best acting of the year.", fn=s_A, music=1.0, pad=.25, sfx=P((.02, 'whoosh', .4), (.46, 'cheer', .4))),
    dict(say="[n] B, he charges his tablet. [flat] The whole street goes dark.", fn=s_B, music=.8, pad=.25, sfx=P((.02, 'whoosh', .4), (.5, 'power_down', .7))),
    dict(say="[n] Then Mum spins round. [flat] I'm the villain. I invited all of you. [n] Because", fn=s_loop, music=.9, pad=.0, sfx=P((.1, 'whoosh', .6), (.55, 'boom', .4))),
]
