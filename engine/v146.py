"""Short 146 — 'Sitting for a documentary' trend (treating a tiny problem like a serious true-crime documentary), family Christmas edition. 'My family is sitting for a documentary. About Christmas Eve.' Dad: someone moved the TV remote, it's been four hours. Nan: the last chocolate in the tin was the coffee one, she's not ready to talk about it. My little brother: Mum made him wear the reindeer jumper, in front of his friends. YOU CHOOSE episode two: A who ate the last pig in blanket (it was the dog; the dog is also sitting for a documentary: no comment) / B Grandad's paper hat (same cracker hat since 1987, it's part of his head now). Mum walks in: 'It's one remote.' So now Mum's sitting for it too, because 'my family is sitting for a documentary' (loop). ~32s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v123 import dg

OUTFILE = 'Short 146 - Sitting For A Documentary.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1460; HANDHELD = True; GRADE = True
CAP_FIX = {'Four hours ago.': '4 hours ago.', 'nineteen eighty seven.': '1987.', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['documentary', 'documentary.', 'remote', 'hours', 'coffee', 'reindeer', 'jumper', 'friends', 'episode', 'dog', 'comment', 'hat', 'grandad', 'head', 'mum']

MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
def antlers(hd): return [box(M(hd, T(q * .45, 1.55, 0), Rz(-.35 * q), S(.12, .7, .12)), hexc('8a5a2b')) for q in (-1, 1)] + [box(M(hd, T(q * .7, 1.75, 0), S(.4, .1, .1)), hexc('8a5a2b')) for q in (-1, 1)]
def rnose(hd): return [ball(M(hd, T(0, -1.0, .45), S(.35)), hexc('e0203a'), .3), box(M(hd, T(0, -.7, .4), S(.9, .25, .04)), WHITE)]
LIL = dict(skin=SKIN, shirt=hexc('8a5a2b'), sleeve=hexc('8a5a2b'), pants=hexc('2b3a5a'), hair=(hexc('d9a441'), 'spiky'), scale=.62, seed=1461, head_extra=lambda hd: antlers(hd) + rnose(hd))
def crown(hd): return [box(M(hd, T(0, 1.42, 0), S(1.42, .3, 1.42)), hexc('e8d040'), .1, .02)] + [box(M(hd, T(x, 1.66, z), Ry(.785), S(.25, .3, .25)), hexc('e8d040'), .1, .02) for x in (-.5, 0, .5) for z in (-.55, .55)]
GRAN = dict(GRANDAD, glasses=None, head_extra=crown)
L = 'look'; SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7, larm=(.35, .05), rarm=(.35, .05))
DARKW = hexc('1e2230')
def studio(t, lamp_on=True):
    o = room(floor=hexc('2a2420'), wall=DARKW, wall2=hexc('191c28'), w=26, d=22, h=12)
    o += [box(M(T(0, 1.2, -.6), S(3.4, .9, 3.0)), hexc('5a3a2a'), 0, .25), box(M(T(0, 3.0, -1.9), S(3.4, 3.2, .7)), hexc('5a3a2a'), 0, .25)] + [box(M(T(q * 1.85, 1.9, -.6), S(.6, 1.6, 3.0)), hexc('4a2e22'), 0, .2) for q in (-1, 1)]
    o += lamp(-4.2, -2.6, on=lamp_on, col=(1.0, .72, .42)) + [cyl(M(T(4.0, .8, -2.4), S(1.3, 1.6, 1.3)), hexc('3a3a44'))] + [ball(M(T(4.0 + .5 * math.sin(i * 2.4), 2.2 + .35 * i, -2.4 + .5 * math.cos(i * 2.4)), S(.9)), hexc('2e6b3a')) for i in range(6)]
    o += [box(M(T(-7, 4.5, -10.4), S(5, 7, .8)), hexc('3a2a22'))] + [box(M(T(-8.6 + .5 * i, 5.2 + 2.0 * (i % 3), -10.0), S(.35, 1.4, .5)), hexc(('a83a3a', '3a6aa8', 'c8a040', '3a8a5a')[i % 4])) for i in range(7)]
    return o
def senv(): return env(INDOOR, sun_dir=(.7, -.6, -.5), sun_col=(1.1, .88, .64), amb_sky=(.42, .42, .5), amb_gnd=(.2, .17, .16), fog=(.06, .06, .09), fog_d=.004, shadow_center=(0, 2, 0), shadow_size=18)
def scam(sg, side=1, near=False):
    d0, d1 = (14.5, 13.0) if not near else (12.0, 11.0)
    return cam((side * 3.4, 4.4, lerp(d0, d1, ease(sg))), (side * -.2, 3.0, -.6), 36)
def lower(name, role):
    return [(ui.label_tag(name, bg=(250, 250, 252), fg=(20, 20, 20), size=64), 400, 1300), (ui.label_tag(role, bg=(200, 30, 40), fg=(255, 255, 255), size=44), 400, 1385)]
def sitter(t, sty, mood='sad', eyes='tired', **k): return character(M(T(0, .4, -.6)), sty, dict(SIT, mouth=mood, eyes=eyes, **k), t)
def title(t, t0): return (ui.stamp('THE DOCUMENTARY', bg=(20, 20, 30), size=96, rot=0), 540, 360, 1.0, pop(t, t0))

def s_hook(t, d, G):
    sg = t / d; items = studio(t) + sitter(t, DAD0, mood='flat', eyes=L)
    return dict(items=items, cam=cam((0, 4.6, lerp(19, 16, ease(sg))), (0, 3.0, -.6), 38), env=senv(), ov=[title(t, .05)] + ([st('ABOUT CHRISTMAS EVE', t, d * .55, size=70, y=500, bg=(200, 30, 40), rot=-2)] if sg > .55 else []), cap_y=1600, vig=.55)
def s_dad(t, d, G):
    sg = t / d; items = studio(t) + sitter(t, DAD0, mood='sad', eyes='tired', hpitch=.12 * min(1, sg * 2))
    return dict(items=items, cam=scam(sg, 1), env=senv(), ov=lower('DAD', 'STILL LOOKING') + ([(ui.label_tag('REMOTE: MISSING 4 HOURS', bg=(20, 20, 30), fg=(255, 90, 60), size=64), 540, 330)] if sg > .4 else []), cap_y=1600, vig=.55)
def s_nan(t, d, G):
    sg = t / d; items = studio(t) + sitter(t, NAN0, mood='sad', eyes='closed' if sg > .6 else 'tired', hyaw=-.3 if sg > .6 else 0)
    return dict(items=items, cam=scam(sg, -1), env=senv(), ov=lower('NAN', 'WITNESS') + ([st('THE COFFEE ONE', t, d * .35, size=84, y=330, bg=(110, 70, 40))] if sg > .35 else []), cap_y=1600, vig=.6)
def s_lil(t, d, G):
    sg = t / d; items = studio(t) + character(M(T(0, .4, -.4)), LIL, dict(SIT, mouth='flat', eyes=L), t)
    return dict(items=items, cam=cam((2.8, 3.6, lerp(11.5, 10.2, ease(sg))), (0, 2.4, -.6), 36), env=senv(), ov=lower('LITTLE BROTHER', 'SURVIVOR') + ([st('IN FRONT OF HIS FRIENDS', t, d * .6, size=64, y=330)] if sg > .6 else []), cap_y=1600, vig=.55)
def s_choice(t, d, G):
    items = studio(t, lamp_on=False) + sitter(t, DAD0, mood='flat', eyes=L)
    return dict(items=items, cam=cam((0, 4.6, 16), (0, 3.0, -.6), 40), env=senv(), ov=[C.choice_ov(t, d, 'Episode two?', 'The last pig in blanket', "Grandad's paper hat", t_count=(d - 1.9) / d, step=.45, y=1300)], cap_y=300, vig=.5)
def s_A(t, d, G):
    sg = t / d; b = sg > .5; bn = [C.banner_ov(t, 'A', 'The last pig in blanket', y=140)]
    o, _ = dg(M(T(0, .55, -.4)), t, c=hexc('c98a4a'), dk=hexc('6a4424'), mz=hexc('e8c8a0'), sit=True, s=1.05, grump=b, wag=0 if b else 1)
    items = studio(t) + o
    return dict(items=items, cam=cam((2.6, 3.8, lerp(12.5, 11.0, ease(sg))), (0, 2.6, -.6), 36), env=senv(), ov=bn + lower('THE DOG', 'NO COMMENT') + ([st('IT WAS THE DOG', t, d * .25, size=80, y=330)] if sg > .25 else []), cap_y=1600, vig=.55)
def s_B(t, d, G):
    sg = t / d; bn = [C.banner_ov(t, 'B', "Grandad's paper hat", y=140)]
    items = studio(t) + sitter(t, GRAN, mood='smile', eyes='happy')
    return dict(items=items, cam=scam(sg, -1, near=True), env=senv(), ov=bn + lower('GRANDAD', 'SINCE 1987') + ([st('PART OF HIS HEAD', t, d * .6, size=66, y=330, bg=(200, 150, 30))] if sg > .6 else []), cap_y=1600, vig=.55)
def s_loop(t, d, G):
    sg = t / d; b = sg > .55
    items = studio(t) + (character(M(T(lerp(-6, -2.4, ease(min(1, sg * 2.5))), 0, .8), Ry(.6)), MUM0, dict(mouth='open', talk=1, eyes='wide', larm=(.1, .05), rarm=(1.6, .5)), t) if not b else sitter(t, MUM0, mood='flat', eyes=L))
    if not b: items += sitter(t, DAD0, mood='sad', eyes='tired')
    return dict(items=items, cam=cam((0, 4.6, lerp(17, 15.5, ease(sg))), (-.8, 3.0, -.6), 40), env=senv(), ov=([st("IT'S ONE REMOTE", t, .1, size=80, y=330)] if not b else lower('MUM', 'NOW IN IT TOO')), cap_y=1600, vig=.55)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[drama] My family is sitting for a documentary. [flat] About Christmas Eve.", fn=s_hook, music=.9, pad=.35, sfx=P((.02, 'boom', .6), (.55, 'riser', .3))),
    dict(say="[sad] Dad. [flat] Someone moved the remote. Four hours ago.", fn=s_dad, music=.7, pad=.35, sfx=P((.4, 'thud', .5),)),
    dict(say="[sad] Nan. [flat] The last chocolate in the tin was the coffee one.", fn=s_nan, music=.7, pad=.35, sfx=P((.35, 'scratch', .4),)),
    dict(say="[sad] My little brother. [flat] The reindeer jumper. [drama] In front of his friends.", fn=s_lil, music=.7, pad=.35, sfx=P((.6, 'boom', .5),)),
    dict(say="[n] You choose episode two. A, the last pig in blanket. B, Grandad's paper hat. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, it was the dog. [flat] He says no comment.", fn=s_A, music=.9, pad=.35, sfx=P((.02, 'whoosh', .4), (.25, 'boom', .5), (.8, 'ding', .4))),
    dict(say="[n] If you picked B, Grandad's worn that cracker hat since nineteen eighty seven. [flat] It's part of his head.", fn=s_B, music=.9, pad=.35, sfx=P((.02, 'whoosh', .4), (.6, 'ding', .5))),
    dict(say="[n] Then Mum walks in and says, it's one remote. [flat] So now Mum's in it too. Because", fn=s_loop, music=.9, pad=.0, sfx=P((.02, 'door', .5), (.55, 'riser', .3))),
]
