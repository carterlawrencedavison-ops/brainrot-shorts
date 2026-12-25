"""Short 161 — 'Tsundere hmph' trend (kick, stomp, cross your arms, turn your head away: 'hmph'), family Christmas Day presents edition. 'Everyone in my family is a little bit tsundere. Hmph.' Dad: didn't even want a foot spa, hmph (his feet have been in it since nine). Nan: who needs a selfie stick, hmph (four hundred selfies, one with the vicar). Grandad: slippers? I'm not that old, hmph (he's wearing four). YOU CHOOSE my little brother's present: A a sock (hmph; he's wearing it on his ear) / B a hug (hmph; he hasn't let go for three hours). Mum says she didn't want a present, hmph, so we gave her all of ours: she loves them, obviously. 'Because' loops into 'Everyone in my family is a little bit tsundere.' ~32s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v130 import VIC
from v123 import arm

OUTFILE = 'Short 161 - My Family Is A Little Bit Tsundere.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 128; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1610; HANDHELD = True; GRADE = True
CAP_FIX = {'since nine.': 'since 9.', 'Four hundred': '400', 'three hours.': '3 hours.', 'Three, two, one.': '3, 2, 1.', 'wearing four.': 'wearing 4.'}
HIGHLIGHT = ['tsundere.', 'hmph.', 'foot', 'spa.', 'selfie', 'stick?', 'vicar.', 'slippers?', 'old.', 'four.', 'sock.', 'ear.', 'hug.', 'go', 'mum', 'loves', 'obviously.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None, shirt=hexc('8a6a4a'), sleeve=hexc('8a6a4a'))
BRO = dict(skin=SKIN, shirt=hexc('2bb5a5'), sleeve=hexc('2bb5a5'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('5c3317'), 'spiky'), scale=.72, seed=1611)
ME = dict(skin=SKIN, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('5c3317'), 'flat'), scale=.85, seed=1612)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
PINK = (255, 110, 170)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)

def hmph(t, t0, side=1):
    """the trend move: kick, stomp, cross arms, turn the head away. t0 = when it starts"""
    k = t - t0
    if k < 0: return dict(mouth='flat', eyes='look', larm=(.1, .05), rarm=(.1, .05))
    if k < .25: return dict(mouth='flat', eyes='closed', rleg=-1.1 * math.sin(k / .25 * math.pi), larm=(.4, .3), rarm=(.4, .3))
    if k < .4: return dict(mouth='flat', eyes='closed', jump=.25 * math.sin((k - .25) / .15 * math.pi), larm=(.8, -.2), rarm=(.8, -.2))
    a = min(1, (k - .4) / .15)
    return dict(mouth='sad', eyes='closed', larm=(1.45, -.95 * a), rarm=(1.3, -.95 * a), hyaw=.95 * side * a, hpitch=-.25 * a, lean=-.08 * a)
def hm(t, t0, y=440): return [st('HMPH.', t, t0, size=130, y=y, bg=PINK)] if t > t0 else []
def spa(x, z, t, feet=False):
    o = [box(M(T(x, .45, z), S(2.6, .9, 1.8)), hexc('e8eef6'), .1, .2), box(M(T(x, .86, z), S(2.3, .06, 1.5)), hexc('7ac0ff'), .5, 0)]
    return o + [ball(M(T(x - .9 + .3 * i, .95 + .08 * math.sin(t * 9 + i), z - .5 + .25 * (i % 4)), S(.18)), WHITE, .4) for i in range(7)]
def spabox(x, z): return [box(M(T(x, .9, z), S(2.4, 1.8, 1.6)), hexc('2e6ad0'), .1, .05), box(M(T(x, 1.0, z + .81), S(1.4, .8, .02)), hexc('7ac0ff'), .3, 0)]
def stick(h): return [cyl(M(h, T(0, -.2, .3), Rx(-.9), T(0, 1.6, 0), S(.12, 3.4, .12)), hexc('2a2a30')), box(M(h, T(0, -.2, .3), Rx(-.9), T(0, 3.4, 0), Rx(1.2), S(.8, 1.3, .1)), BLACK, 0, .05)]
def slip(m, col='8a5aa0'): return [box(M(m, S(.95, .45, 1.5)), hexc(col), 0, .2), box(M(m, T(0, .2, .25), S(1.0, .14, .9)), hexc('f0e8d8'), 0, .1)]
def slip_hand(h): return slip(M(h, T(0, -.2, .1), Rx(1.57), S(.9)))
def wsock(hd): return [box(M(hd, T(.85, .7, 0), Rz(-.2), S(.35, 1.2, .6)), hexc('d42a2a'), 0, .2), box(M(hd, T(.95, 1.35, 0), Rz(-.2), S(.4, .3, .65)), WHITE, 0, .1)]
def lcam(w, z, sg, h=4.6, a=40, b=35): return frame_cam([(-w, 0, z), (w, 0, z)], (0, .1, 1), fov=lerp(a, b, ease(sg)), margin=1.3, height=h * 1.4)
def chair(t, sty, pose, x=0.0, z=1.4, yaw=0.0, col='6a3a2a'): return arm(x, z - .2, col, yaw) + character(M(T(x, 0, z), Ry(yaw)), sty, dict(SIT, **pose), t)
def at(sg): return .55

def s_hook(t, d, G):
    sg = t / d; items = lounge(t); t0 = d * .78
    for i, (x, s) in enumerate(((-4.4, DAD0), (-2.2, NAN0), (0, BRO), (2.2, GRAN), (4.4, MUM0))):
        items += character(M(T(x, 0, 2.4), Ry(-.06 * x)), s, hmph(t, t0, 1 if i % 2 else -1), t)
    ov = [st('TSUNDERE', t, .05, size=120, y=300, rot=-3, bg=PINK), tag('(pretends not to like it)', 420, size=46)] + hm(t, t0, 580)
    return dict(items=items, cam=frame_cam([(-4.4, 0, 2.4), (4.4, 0, 2.4)], (0, .1, 1), fov=lerp(40, 36, ease(sg)), margin=1.0, height=5.6), env=lenv(), ov=ov, cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; t0 = d * .74
    items = lounge(t) + spabox(2.2, 3.0) + character(M(T(-.6, 0, 2.4)), DAD0, hmph(t, t0, -1) if t > t0 else dict(mouth='flat', eyes='look', larm=(.1, .05), rarm=(.1, .05), hyaw=.4), t)
    return dict(items=items, cam=lcam(1.8, 2.6, sg), env=lenv(), ov=[tag('DAD', 300, size=100), st('A FOOT SPA', t, .2, size=90, y=440, bg=(40, 120, 220))] + ([st('HMPH.', t, t0, size=130, y=590, bg=PINK)] if t > t0 else []), cap_y=1600)
def s_dad2(t, d, G):
    sg = t / d; items = lounge(t) + chair(t, DAD0, dict(mouth='grin', eyes='closed', larm=(.6, .3), rarm=(.6, .3), hpitch=-.2, lleg=-.5, rleg=-.5), z=.8) + spa(0, 3.0, t)
    return dict(items=items, cam=lcam(1.6, 2.0, sg, 4.0), env=lenv(), ov=[st('IN IT SINCE 9AM', t, .1, size=88, y=300, bg=(40, 120, 220))], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; t0 = d * .7
    items = lounge(t) + character(M(T(0, 0, 2.4)), NAN0, hmph(t, t0, 1) if t > t0 else dict(mouth='flat', eyes='look', larm=(.1, .05), rarm=(1.2, .3), rprop=stick), t)
    return dict(items=items, cam=lcam(1.6, 2.4, sg, 5.0), env=lenv(), ov=[tag('NAN', 300, size=100), st('A SELFIE STICK', t, .2, size=86, y=440, bg=(150, 70, 200))] + ([st('HMPH.', t, t0, size=130, y=590, bg=PINK)] if t > t0 else []), cap_y=1600)
def s_nan2(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge(t) + character(M(T(-1.2, 0, 2.2), Ry(.2)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .5), rprop=stick, hyaw=.2), t)
    items += character(M(T(1.4, 0, 2.0), Ry(-.2)), VIC, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.4, .4)), t) if b else []
    flash = .5 if (t * 2.5) % 1 < .12 else 0
    return dict(items=items, cam=lcam(2.2, 2.2, sg, 4.6), env=lenv(), ov=[st('400 SELFIES', t, .05, size=110, y=300, bg=(150, 70, 200))] + ([tag('1 WITH THE VICAR', 440, size=80)] if b else []), cap_y=1600, flash=flash)
def s_gran(t, d, G):
    sg = t / d; t0 = d * .72
    items = lounge(t) + slip(M(T(1.8, .25, 3.2), Ry(.3))) + slip(M(T(2.8, .25, 3.0), Ry(-.2)))
    items += character(M(T(-.4, 0, 2.4)), GRAN, hmph(t, t0, 1) if t > t0 else dict(mouth='flat', eyes='look', larm=(.1, .05), rarm=(.1, .05), hyaw=.4), t)
    return dict(items=items, cam=lcam(1.8, 2.6, sg), env=lenv(), ov=[tag('GRANDAD', 300, size=100), st("I'M NOT THAT OLD", t, .2, size=80, y=440, bg=(200, 150, 30))] + ([st('HMPH.', t, t0, size=130, y=590, bg=PINK)] if t > t0 else []), cap_y=1600)
def s_gran2(t, d, G):
    sg = t / d
    items = lounge(t) + character(M(T(0, 0, 2.4)), GRAN, dict(mouth='grin', eyes='happy', larm=(1.3, .3), rarm=(1.3, .3), lprop=slip_hand, rprop=slip_hand, walk=.4), t)
    items += slip(M(T(-.5, .2, 2.55), S(1.05))) + slip(M(T(.5, .2, 2.55), S(1.05)))
    return dict(items=items, cam=lcam(1.6, 2.4, sg, 4.6), env=lenv(), ov=[st("HE'S WEARING 4", t, .05, size=100, y=300, bg=(200, 150, 30))], cap_y=1600)
def s_choice(t, d, G):
    items = lounge(t) + character(M(T(0, 0, 2.6)), BRO, dict(mouth='flat', eyes='look', larm=(1.45, -.9), rarm=(1.3, -.9), hyaw=.5), t)
    return dict(items=items, cam=lcam(1.2, 2.6, 0, 3.6, 40, 40), env=lenv(), ov=[C.choice_ov(t, d, 'His present from me?', 'A sock', 'A hug', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; t0 = d * .3; on = sg > .55
    s = dict(BRO, head_extra=wsock) if on else BRO
    items = lounge(t) + character(M(T(0, 0, 2.6)), s, hmph(t, t0) if not on else dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.2, .5)), t)
    return dict(items=items, cam=lcam(1.2, 2.6, sg, 3.8), env=lenv(), ov=[C.banner_ov(t, 'A', 'A sock', y=140)] + (hm(t, t0) if not on else [st('ON HIS EAR', t, d * .55, size=110, y=440, bg=(200, 40, 40))]), cap_y=1600)
def s_B(t, d, G):
    sg = t / d; t0 = d * .3; on = sg > .55
    if not on: items = lounge(t) + character(M(T(.8, 0, 2.6), Ry(-.2)), BRO, hmph(t, t0), t) + character(M(T(-1.4, 0, 2.2), Ry(.4)), ME, dict(mouth='smile', eyes='happy', larm=(1.3, .3), rarm=(1.3, .3)), t)
    else:
        items = lounge(t) + character(M(T(-.5, 0, 2.2), Ry(.25)), ME, dict(mouth='flat', eyes='tired', larm=(.6, .5), rarm=(.6, .5)), t)
        items += character(M(T(.45, 0, 2.9), Ry(-.6)), BRO, dict(mouth='smile', eyes='closed', larm=(1.5, -.5), rarm=(1.5, -.5), hyaw=.4), t)
    ov = [C.banner_ov(t, 'B', 'A hug', y=140)] + (hm(t, t0) if not on else [st('3 HOURS LATER', t, d * .55, size=96, y=440, bg=(20, 20, 30)), tag("HE WON'T LET GO", 580, size=76)])
    return dict(items=items, cam=lcam(1.8, 2.6, sg, 4.0), env=lenv(), ov=ov, cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; t0 = d * .27; b = sg > .45
    if not b: items = lounge(t) + character(M(T(0, 0, 2.4)), MUM0, hmph(t, t0, -1), t)
    else:
        items = lounge(t) + chair(t, dict(MUM0, head_extra=wsock), dict(mouth='grin', eyes='happy', larm=(1.3, .3), rarm=(1.6, .4), lprop=slip_hand, rprop=stick, lleg=-.5, rleg=-.5), z=.8) + spa(0, 3.0, t)
    ov = ([tag('MUM', 300, size=100)] + hm(t, t0)) if not b else [st('SHE LOVES THEM', t, d * .45, size=100, y=300, bg=PINK), tag('OBVIOUSLY', 440, size=80)]
    return dict(items=items, cam=lcam(1.6, 2.4 if not b else 2.0, sg, 4.6 if not b else 4.2), env=lenv(), ov=ov, cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] Everyone in my family is a little bit tsundere. [punch] Hmph.", fn=s_hook, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.78, 'thud', .7))),
    dict(say="[flat] I didn't even want a foot spa. [punch] Hmph.", fn=s_dad, music=1.0, pad=.1, sfx=P((.74, 'thud', .7),)),
    dict(say="[n] His feet have been in it since nine.", fn=s_dad2, music=1.0, pad=.1, sfx=P((.05, 'ding', .4),)),
    dict(say="[flat] Who needs a selfie stick? [punch] Hmph.", fn=s_nan, music=1.0, pad=.1, sfx=P((.7, 'thud', .7),)),
    dict(say="[n] Four hundred selfies. [flat] One's with the vicar.", fn=s_nan2, music=1.0, pad=.1, sfx=P((.1, 'snap', .4), (.5, 'snap', .4))),
    dict(say="[flat] Slippers? I'm not that old. [punch] Hmph.", fn=s_gran, music=1.0, pad=.1, sfx=P((.72, 'thud', .7),)),
    dict(say="[flat] He's wearing four.", fn=s_gran2, music=1.0, pad=.25, sfx=P((.05, 'pop', .5),)),
    dict(say="[n] You choose my brother's present. A, a sock. B, a hug. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A, a sock. [punch] Hmph. [flat] It's on his ear now.", fn=s_A, music=1.0, pad=.1, sfx=P((.3, 'thud', .6), (.55, 'pop', .5))),
    dict(say="[n] B, a hug. [punch] Hmph. [flat] Three hours. Still hugging.", fn=s_B, music=1.0, pad=.1, sfx=P((.3, 'thud', .6), (.55, 'ding', .4))),
    dict(say="[n] Mum didn't want a present. [punch] Hmph. [n] So she got all of ours. [flat] She loves them. [n] Because", fn=s_loop, music=.9, pad=.0, sfx=P((.27, 'thud', .6), (.45, 'whoosh', .5))),
]
