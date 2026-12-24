"""Short 155 — 'Computa' commands trend (smart glasses 'program' people), family Christmas Eve edition. 'My little brother opened his smart glasses early. Now he thinks he can program people.' Computa, Dad: give me the biggest present (he's already doing it). Computa, Nan: dance (hasn't stopped since four o'clock). Computa, Grandad: eat a sprout (he's on his ninth). YOU CHOOSE the next command: A 'Santa, come now' (crashes through the ceiling at six o'clock, still in his pyjamas) / B 'the dog, do my homework' (got an A, now he's in top set). Then Mum puts the glasses on: 'Computa. Little brother. Bed.' It's half five. 'Because' loops into 'My little brother opened his smart glasses early.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge, dog
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v104 import sprout
from v145 import fc
from v141 import dance
from lib4 import SANTA

OUTFILE = 'Short 155 - Computa Little Brother.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1550; HANDHELD = True; GRADE = True
CAP_FIX = {'Three, two, one.': '3, 2, 1.', "four o'clock.": "4 o'clock.", "six o'clock.": "6 o'clock.", 'half five.': '5:30.'}
HIGHLIGHT = ['computa.', 'program', 'glasses.', 'dad.', 'nan.', 'grandad.', 'dance.', 'sprout.', 'ninth.', 'santa,', 'santa', 'ceiling.', 'pyjamas.', 'dog,', 'dog', 'homework.', 'a.', 'set.', 'mum', 'bed.']

L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); BLUE = (.3, .8, 1.0)
def glow(hd): return [ball(M(hd, T(.6, .85, .4), S(.12)), BLUE, 1.0)]
BRO = dict(skin=SKIN, shirt=hexc('2bb5a5'), sleeve=hexc('2bb5a5'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('5c3317'), 'spiky'), scale=.72, seed=1551, glasses=hexc('15151a'), head_extra=glow)
MUM0 = dict(MUM, sleeve=MUM['shirt']); MUMG = dict(MUM0, glasses=hexc('15151a'), head_extra=glow)
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
PJ = dict(SANTA, shirt=hexc('6a9ad8'), sleeve=hexc('6a9ad8'), pants=hexc('6a9ad8'), stripe=WHITE)
ROBO = dict(larm=(1.5, .0), rarm=(1.5, .0), eyes='wide', mouth='flat')
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def cmd(txt, t, t0=0.0, y=300): return (ui.stamp(txt, bg=(10, 30, 50), fg=(90, 220, 255), size=66, rot=0), 540, y, 1.0, pop(t, t0))
def bro(x, z, yaw, t, talk=True, pose=None):
    p = dict(mouth='open' if talk else 'grin', talk=1 if talk else 0, eyes='happy', larm=(.1, .05), rarm=(1.6, .3)); p.update(pose or {})
    return character(M(T(x, 0, z), Ry(yaw)), BRO, p, t)
def scan(t, d): return dict(flash=.18 if (t % .5) < .08 else 0, flash_col=BLUE)

def s_hook(t, d, G):
    sg = t / d; items = lounge(t) + bro(0, 2.6, 0, t, False, dict(rarm=(.1, .05), larm=(2.0, .4) if sg > .5 else (.1, .05)))
    return dict(items=items, cam=fc(1.2, 2.6, sg, 40, 34, 4.2, .1), env=lenv(), ov=[st('SMART GLASSES', t, .05, size=96, y=300, rot=-3, bg=(20, 120, 200))] + ([st('HE CAN PROGRAM PEOPLE', t, d * .5, size=66, y=450)] if sg > .5 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45; items = lounge(t) + bro(-1.8, 2.8, .5, t, not b)
    big = lambda h: gift(M(h, T(0, -.4, 1.0)), hexc('d42a2a'), s=1.5)
    items += character(M(T(1.8, 0, 2.4), Ry(-.5)), DAD0, dict(ROBO, lprop=big if b else None, walk=t * 2 if b else 0), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.2, .1), env=lenv(), ov=[cmd('COMPUTA. DAD.', t), *([cmd('BIGGEST PRESENT.', t, d * .25, 420)] if sg > .25 else [])], cap_y=1600, **scan(t, d))
def s_nan(t, d, G):
    sg = t / d; b = sg > .35; items = lounge(t) + bro(-1.8, 2.8, .5, t, not b)
    items += character(M(T(1.8, 0, 2.4), Ry(-.5)), NAN0, dance(t, sp=9, eyes='wide', mouth='grin') if b else dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.0, .1), env=lenv(), ov=[cmd('COMPUTA. NAN.', t), *([cmd('DANCE.', t, d * .2, 420)] if sg > .2 else []), *([st("SINCE 4 O'CLOCK", t, d * .55, size=80, y=560)] if sg > .55 else [])], cap_y=1600, **scan(t, d))
def s_gran(t, d, G):
    sg = t / d; b = sg > .35; items = lounge(t) + bro(-1.8, 2.8, .5, t, not b)
    sp = lambda h: sprout(M(h, T(0, -.3, .5), S(.5)))
    items += character(M(T(1.8, 0, 2.4), Ry(-.5)), GRAN, dict(ROBO, rarm=(2.4 if int(t * 3) % 2 else 1.6, .1), rprop=sp, mouth='open' if b else 'flat') if b else dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.0, .1), env=lenv(), ov=[cmd('COMPUTA. GRANDAD.', t), *([cmd('EAT A SPROUT.', t, d * .2, 420)] if sg > .2 else []), *([st('SPROUT No.9', t, d * .6, size=90, y=560, bg=(60, 160, 90))] if sg > .6 else [])], cap_y=1600, **scan(t, d))
def s_choice(t, d, G):
    items = lounge(t) + bro(0, 2.6, 0, t, False, dict(rarm=(1.6, .3), mouth='grin'))
    return dict(items=items, cam=fc(1.2, 2.6, 0, 40, 40, 4.4, .1), env=lenv(), ov=[C.choice_ov(t, d, 'Next command?', 'Santa, come now', 'Dog, do my homework', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; k = min(1, sg / .35); items = lounge(t)
    items += character(M(T(0, lerp(12, 0, eout(k)), 2.0)), PJ, dict(mouth='shock', eyes='wide', larm=(2.4, .6), rarm=(2.4, .6)), t)
    items += [box(M(T(math.sin(i * 2.1) * 3, lerp(12, .3, min(1, sg * 2 + i * .03)), 2 + math.cos(i * 1.3)), Rz(i), S(.8, .3, .6)), hexc('e8e0d0')) for i in range(10)]
    items += bro(-3.0, 3.0, .6, t, False, dict(mouth='shock', eyes='wide', rarm=(.1, .05)))
    return dict(items=items, cam=fc(3.0, 2.6, sg, 42, 38, 5.4, .1), env=lenv(), ov=[C.banner_ov(t, 'A', 'Santa, come now', y=140)] + ([st("IN HIS PYJAMAS", t, d * .5, size=74, y=420, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600, shake=.06 if .3 < sg < .42 else 0)
def s_B(t, d, G):
    sg = t / d; b = sg > .55; items = lounge(t) + dog(M(T(1.4, 0, 2.6), Ry(-.4)), t, wag=1.0)
    paper = [box(M(T(.2, 1.2, 4.0), Ry(.2), S(1.6, .05, 2.0)), hexc('fffceb'), .2, 0)]
    items += paper + bro(-2.0, 2.8, .5, t, False, dict(mouth='shock' if b else 'grin', eyes='wide' if b else 'happy', rarm=(.1, .05)))
    return dict(items=items, cam=fc(2.4, 2.8, sg, 40, 36, 4.2, .1), env=lenv(), ov=[C.banner_ov(t, 'B', 'Dog, do my homework', y=140)] + ([st('A+  TOP SET', t, d * .55, size=100, y=420, bg=(60, 160, 90))] if b else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; b = sg > .45; items = lounge(t)
    items += character(M(T(1.6, 0, 2.4), Ry(-.5)), MUMG, dict(mouth='open' if not b else 'grin', talk=1 if not b else 0, eyes='happy', larm=(.1, .05), rarm=(1.6, .3)), t)
    items += character(M(T(-1.8, 0, 2.8), Ry(.5)), dict(BRO, glasses=None, head_extra=None), dict(ROBO, walk=t * 2) if b else dict(DOWN, mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=fc(2.4, 2.6, sg, 40, 36, 5.0, .1), env=lenv(), ov=[cmd('COMPUTA. LITTLE BROTHER.', t, 0, 300), *([cmd('BED.', t, d * .3, 420)] if sg > .3 else []), *([st('AT 5:30', t, d * .6, size=100, y=560)] if sg > .6 else [])], cap_y=1600, **scan(t, d))

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] My little brother opened his smart glasses early. [flat] Now he thinks he can program people.", fn=s_hook, music=1.0, pad=.3, sfx=P((.02, 'power_down', .3), (.5, 'riser', .3))),
    dict(say="[fast] Computa. Dad. [n] Give me the biggest present. [flat] He's already doing it.", fn=s_dad, music=1.0, pad=.25, sfx=P((.02, 'ding', .5), (.45, 'whoosh', .5))),
    dict(say="[fast] Computa. Nan. Dance. [flat] She hasn't stopped since four o'clock.", fn=s_nan, music=1.1, pad=.25, sfx=P((.02, 'ding', .5), (.35, 'scratch', .5))),
    dict(say="[fast] Computa. Grandad. Eat a sprout. [flat] He's on his ninth.", fn=s_gran, music=1.0, pad=.25, sfx=P((.02, 'ding', .5), (.6, 'pop', .5))),
    dict(say="[n] You choose his next command. A, Santa, come now. B, the dog, do my homework. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.3, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, Santa crashes through the ceiling. [flat] In his pyjamas.", fn=s_A, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .5), (.33, 'boom', .8), (.5, 'scratch', .4))),
    dict(say="[n] If you picked B, the dog does the homework. [flat] He got an A. Now he's in top set.", fn=s_B, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.55, 'ding', .6))),
    dict(say="[n] Then Mum puts the glasses on. [fast] Computa. Little brother. Bed. [n] Because", fn=s_loop, music=.9, pad=.0, sfx=P((.02, 'power_down', .4), (.3, 'ding', .5), (.6, 'sad_trombone', .3))),
]
