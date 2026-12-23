"""Short 143 — 'But you're not Buddhist?' deadpan-contradiction trend, little-brother edition: 'My little brother says he's moving out.' 'But you're six?' He's packed (one sock, the Xbox and a yoghurt); he's got a job ('I'm a YouTuber', one subscriber: Nan); he's paying rent in chocolate coins. YOU CHOOSE where he moves: A Nan's house (she lives next door; he's back for tea, Nan's come too) / B the shed (it's got wifi, Dad moves in with him, Dad's still there). Mum says dinner's ready, so he's back, 'until tomorrow, when' loops into 'My little brother says he's moving out.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v19 import pop
from v64 import tag, st, day_env
from v90 import cosy
from v94 import house
from v98 import front

OUTFILE = "Short 143 - But You're Six.mp4"
HOOK = None
MUSIC = 'trap'; BPM = 118; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1430; HANDHELD = True; GRADE = True
CAP_FIX = {"you're six?": "you're 6?", 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['moving', 'out', 'six', '6', 'sock', 'xbox', 'yoghurt', 'job', 'youtuber', 'rent', 'chocolate', 'coins', 'nan', 'shed', 'wifi', 'dad', 'tomorrow', 'dinner']

LIL = dict(skin=SKIN, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('d9a441'), 'spiky'), scale=.62, seed=1431)
def bag(hd): return [box(M(hd, T(0, -1.6, -.75), S(1.2, 1.4, .6)), hexc('3aa65a'), 0, .2)]
LILB = dict(LIL, head_extra=bag)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def six(t, t0): return st("BUT YOU'RE 6?", t, t0, size=96, y=470, bg=(20, 20, 30))
def sock(x, z): return [box(M(T(x, .25, z), S(.5, .5, .3)), hexc('f0f0f0'), 0, .1), box(M(T(x + .3, .12, z), S(.5, .25, .3)), hexc('f0f0f0'), 0, .1)]
def xbox(x, z): return [box(M(T(x, .35, z), S(1.4, .7, 1.1)), hexc('1a1a1a'), .1, .08), box(M(T(x + .3, .4, z + .56), S(.2, .2, .02)), hexc('3aa65a'), .9, 0)]
def yog(x, z): return [cyl(M(T(x, .35, z), S(.4, .7, .4)), hexc('ffb0d4'), .2), cyl(M(T(x, .72, z), S(.42, .04, .42)), hexc('c0c4cc'), .6)]
def coins(h): return [cyl(M(h, T(0, .1 + .08 * i, .45), S(.38, .06, .38)), hexc('e8b830'), .7) for i in range(5)]
def shed(x, z, lit=False):
    b = hexc('2f6fd0'); return [box(M(T(x, 2.2, z), S(5, 4.4, 4)), b, 0, .05), box(M(T(x - 1.3, 5.0, z), Rz(.5), S(3.4, .3, 4.4)), hexc('5a3a2a')), box(M(T(x + 1.3, 5.0, z), Rz(-.5), S(3.4, .3, 4.4)), hexc('5a3a2a')),
                               box(M(T(x, 1.4, z + 2.02), S(1.4, 2.8, .06)), hexc('1a3a7a')), box(M(T(x + 1.6, 2.8, z + 2.02), S(1.0, .9, .06)), (1, .85, .5) if lit else (.4, .5, .6), .9 if lit else 0, 0)]
def garden(t): return ground(hexc('e8eef6')) + snow(t, (0, 0, 0), 10, 16) + [box(M(T(0, 1.0, -9), S(30, 2, .2)), hexc('8a6a4a'))]

def s_hook(t, d, G):
    sg = t / d; items = front(t, op=0) + character(M(T(.4, 0, 1.6), Ry(-.2)), LILB, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.6, 1.6, sg, 40, 35, 4.4, .1), env=day_env(), ov=[tag('MOVING OUT', 300, size=100)] + ([six(t, d * .5)] if sg > .5 else []), cap_y=1600)
def s_pack(t, d, G):
    sg = t / d; items = lounge(t) + sock(-1.6, 3.2) + xbox(0, 3.4) + yog(1.6, 3.2) + character(M(T(0, 0, 1.0)), LILB, dict(DOWN, mouth='grin', eyes='happy'), t)
    return dict(items=items, cam=fc(2.2, 2.4, sg, 40, 36, 3.6, .1), env=cosy(t), ov=[tag("HE'S PACKED", 300, size=96)] + [st(w, t, d * (.3 + .2 * i), size=70, y=430 + 110 * i, bg=c) for i, (w, c) in enumerate((('1 SOCK', (90, 90, 100)), ('THE XBOX', (40, 150, 80)), ('A YOGHURT', (220, 80, 150)))) if sg > .3 + .2 * i], cap_y=1600)
def s_job(t, d, G):
    sg = t / d; b = sg > .62
    items = lounge(t) + character(M(T(0, 0, 1.6)), LIL, dict(mouth='grin' if b else 'flat', eyes='happy' if b else L, larm=(.1, .05), rarm=(2.4, .4) if b else (.1, .05)), t)
    ov = [tag("HE'S GOT A JOB", 300, size=90)] + ([six(t, d * .3)] if .3 < sg <= .62 else []) + ([st('YOUTUBER', t, d * .62, size=100, y=470, bg=(220, 40, 40)), (ui.label_tag('SUBSCRIBERS: 1 (NAN)', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 600)] if b else [])
    return dict(items=items, cam=fc(1.2, 1.6, sg, 40, 35, 3.4, .1), env=cosy(t), ov=ov, cap_y=1600)
def s_rent(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(-1.4, 0, 1.6), Ry(.4)), MUM0, dict(DOWN, mouth='flat', eyes=L, hyaw=.3), t) + character(M(T(1.2, 0, 2.0), Ry(-.4)), LIL, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .3), rprop=coins), t)
    return dict(items=items, cam=fc(2.4, 1.8, sg, 40, 36, 4.6, .1), env=cosy(t), ov=[tag("HE'S PAYING RENT", 300, size=86)] + ([st('IN CHOCOLATE COINS', t, d * .45, size=74, y=470, bg=(200, 150, 30))] if sg > .45 else []), cap_y=1600)
def s_choice(t, d, G):
    items = front(t, op=1) + character(M(T(0, 0, 1.6)), LILB, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=frame_cam([(-2.0, 0, 1.6), (2.0, 0, 1.6)], (0, .12, 1), fov=42, margin=1.2, height=4.6, lift=-1.6), env=day_env(), ov=[C.choice_ov(t, d, 'Where does he move to?', "Nan's house", 'The shed', t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .5; bn = [C.banner_ov(t, 'A', "Nan's house", y=140)]
    if not b:
        items = garden(t) + house(-3.5, -6, 6, 6.5, 'a85a48', lit=False) + house(4.0, -6, 6, 6.5, 'd42a2a', lit=False) + character(M(T(lerp(-2, 3, ease(sg * 2)), 0, 0), Ry(math.pi / 2)), LILB, dict(DOWN, mouth='grin', eyes='happy', walk=1), t)
        return dict(items=items, cam=cam((0, 5.0, 14), (0, 3.4, -2), 46), env=day_env(), ov=bn + [tag('NEXT DOOR', 300, size=90)], cap_y=1600)
    items = lounge(t) + [box(M(T(0, 1.2, 3.6), S(5, .2, 2.4)), hexc('8a5a3a')), box(M(T(0, .6, 3.6), S(.3, 1.2, .3)), hexc('5a3a2a'))] + character(M(T(-1.2, 0, 1.6), Ry(.3)), LIL, dict(DOWN, mouth='grin', eyes='happy'), t) + character(M(T(1.3, 0, 1.6), Ry(-.3)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .5)), t)
    return dict(items=items, cam=fc(2.4, 1.6, sg, 40, 36, 4.6, .1), env=cosy(t), ov=bn + [st("BACK FOR TEA. + NAN", t, d * .5, size=70, y=470, bg=(40, 150, 80))], cap_y=1600)
def s_B(t, d, G):
    sg = t / d; b = sg > .5; bn = [C.banner_ov(t, 'B', 'The shed', y=140)]
    items = garden(t) + shed(0, -3.5, lit=True) + character(M(T(-1.6, 0, 1.4), Ry(.25)), LILB, dict(DOWN, mouth='grin', eyes='happy'), t)
    if b: items += character(M(T(1.6, 0, 1.2), Ry(-.25)), DAD0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.4, .4)), t)
    return dict(items=items, cam=fc(2.8, 1.2, sg, 40, 36, 6.0, .1), env=day_env(), ov=bn + [tag("IT'S GOT WIFI", 300, size=86)] + ([st("DAD'S STILL THERE", t, d * .6, size=74, y=470)] if sg > .6 else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(-1.4, 0, 1.4), Ry(.35)), MUM0, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(1.8, .5)), t) + character(M(T(1.2, 0, 1.8), Ry(-.35)), LIL, dict(DOWN, mouth='grin', eyes='happy', jump=.2 * abs(math.sin(t * 7))), t)
    return dict(items=items, cam=fc(2.4, 1.6, sg, 40, 36, 4.6, .1), env=cosy(t), ov=[tag("DINNER'S READY", 300, size=90)] + ([st('UNTIL TOMORROW...', t, d * .55, size=74, y=470, bg=(20, 20, 30))] if sg > .55 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] My little brother says he's moving out. [flat] But you're six?", fn=s_hook, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .7))),
    dict(say="[n] He's packed. [flat] One sock, the Xbox, and a yoghurt.", fn=s_pack, music=1.0, pad=.3, sfx=P((.3, 'pop', .5), (.5, 'pop', .5), (.7, 'pop', .5))),
    dict(say="[n] He says he's got a job. [flat] But you're six? [up] I'm a YouTuber.", fn=s_job, music=1.0, pad=.3, sfx=P((.3, 'thud', .5), (.62, 'ding', .6))),
    dict(say="[n] He says he's paying rent. [flat] In chocolate coins.", fn=s_rent, music=1.0, pad=.3, sfx=P((.02, 'pop', .4), (.45, 'cash', .6))),
    dict(say="[n] You choose where he moves. A, Nan's house. B, the shed. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, Nan lives next door. [flat] He's back for tea. And Nan's come too.", fn=s_A, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.5, 'door', .5), (.75, 'ding', .5))),
    dict(say="[n] If you picked B, the shed's got wifi. [flat] Dad moves in with him. Dad's still there.", fn=s_B, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.5, 'door', .5), (.8, 'sad_trombone', .4))),
    dict(say="[n] Then Mum says dinner's ready. So he's back. [flat] Until tomorrow, when", fn=s_loop, music=1.0, pad=.0, sfx=P((.02, 'ding', .4), (.55, 'riser', .3))),
]
