"""Short 66 — 'Kinda chic to...' trend, Dad's Christmas holidays: kinda chic to fall asleep before the Christmas film even starts; to find the end of the sellotape first try; to have cheese for breakfast because time isn't real. YOU CHOOSE Dad's most chic move: A wear the cracker crown for a whole week (he wears it to the big shop; the man on the till bows) or B tell Nan her sprouts are crunchy (she hasn't spoken to him since; best Christmas he's ever had). Tonight? Same again, because it's... kinda chic to fall asleep before the film starts. ~28s loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
from lib4 import sprouts
import ui, choices as C
from v3 import lounge, lounge_env, kitchen, DAD, NAN
from v19 import pop
from v64 import tag, st, folk, street, day_env

OUTFILE = 'Short 66 - Kinda Chic Dad.mp4'
HOOK = None
MUSIC = 'party'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 660; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['chic', 'chic.', 'first', 'try.', 'cheese', 'real.', 'crown', 'crunchy.', 'a,', 'b,', 'bows.', 'since.', 'because']

def crown(hd):
    out = [box(M(hd, T(0, 1.5, 0), S(1.38, 0.32, 1.38)), hexc('f2c94c'), 0.15, 0.02)]
    for sx in (-0.45, 0.0, 0.45):
        out.append(box(M(hd, T(sx, 1.78, 0.62), Rz(0.785), S(0.3, 0.3, 0.06)), hexc('f2c94c'), 0.15, 0))
    return out

DADC = dict(DAD, head_extra=crown)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)

def tape(h):
    return [cyl(M(h, T(0, 0.2, 0.55), Rx(math.pi / 2), S(0.9, 0.45, 0.9)), hexc('d8cf9a')), cyl(M(h, T(0, 0.2, 0.58), Rx(math.pi / 2), S(0.45, 0.47, 0.45)), hexc('8a6a3a'))]

def kicker():
    return (ui.label_tag('KINDA CHIC TO...', bg=(255, 120, 170), fg=(255, 255, 255), size=60), 540, 300)

def s_sleep(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(0, 0, -3.0), Ry(0.0)), DAD, dict(SIT, mouth='open', eyes='closed', hroll=0.25, larm=(0.3, 0.5), rarm=(0.3, -0.5)), t)
    items += [box(M(T(0, 0.2, 3.0), S(4.0, 0.4, 0.2)), (0.4, 0.6, 1.0), 0.9, 0)]
    c = frame_cam([(0, 0, -3.0)], (0.0, 0.12, 1), fov=40, margin=1.8, height=5.0)
    ov = [kicker()]
    if sg > 0.55: ov.append(st('FILM TIME: 0:00:04', t, d * 0.55, bg=(30, 30, 40), size=80))
    return dict(items=items, cam=c, env=lounge_env(t, 0.7), ov=ov, cap_y=1640)

def s_tape(t, d, G):
    sg = t / d
    win = sg > 0.55
    items = lounge(t)
    items += gift(M(T(-2.5, 0, 1.0)), hexc('2e8b3a')) + gift(M(T(2.8, 0, 1.4), S(0.8)), hexc('c8283a'))
    items += character(M(T(0, 0, 0), Ry(0.0)), DAD, dict(mouth='grin' if win else 'flat', eyes='happy' if win else 'open', jump=0.5 * abs(math.sin(t * 8)) if win else 0,
                                                    rarm=(2.9, -0.2) if win else (1.3, -0.2), rprop=tape, larm=(2.9, 0.2) if win else (0.4, 0.3)), t)
    c = frame_cam([(0, 0, 0)], (0.0, 0.12, 1), fov=40, margin=1.9, height=6.5)
    ov = [kicker()]
    if win: ov.append(st('FIRST TRY', t, d * 0.55, bg=(230, 160, 30), size=120))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_cheese(t, d, G):
    sg = t / d
    items = kitchen(t)
    items += character(M(T(0, 0, 1.0), Ry(-0.2)), DAD, dict(mouth='grin', eyes='happy', rarm=(1.6, -0.2), rprop=item_prop(hexc('f2c94c'), (1.1, 0.7, 0.8))), t)
    c = frame_cam([(0, 0, 1.0)], (0.0, 0.12, 1), fov=40, margin=1.9, height=6.5)
    ov = [kicker(), tag('8:02 AM', 420, dark=True)]
    if sg > 0.55: ov.append(st("TIME ISN'T REAL", t, d * 0.55, size=96))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_choice(t, d, G):
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(0, 0, -3.0), Ry(0.0)), DADC, dict(SIT, mouth='grin', eyes='open', larm=(0.6, 0.6), rarm=(0.6, -0.6)), t)
    c = frame_cam([(0, 0, -3.0)], (0.0, 0.12, 1), fov=40, margin=1.9, height=5.0)
    ov = [C.choice_ov(t, d, "Dad's most chic move?", 'Wear the cracker crown for a WEEK', 'Tell Nan her sprouts are crunchy', t_count=(d - 2.0) / d, step=0.45, y=1230)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1800)

def s_A(t, d, G):
    sg = t / d
    items = street(t, 30) + shopfront(0, -7, hexc('3a8f4a'), hexc('f0f0f0'), t)
    items += dining_table(1.8, -1.0, w=3.0, d=2.0)
    bow = ease(min(1, max(0, (sg - 0.45) / 0.2)))
    items += character(M(T(1.8, 0, -3.0), Ry(-0.3)), folk(3), dict(lean=0.9 * bow, mouth='flat', eyes='closed' if bow > 0.5 else 'open'), t)
    items += character(M(T(-1.6, 0, 0.8), Ry(0.6)), DADC, dict(mouth='grin', eyes='happy', larm=(0.6, 0.4)), t)
    c = frame_cam([(-1.6, 0, 0.8), (1.8, 0, -3.0)], (0.0, 0.12, 1), fov=40, margin=1.3, height=6.5)
    ov = [C.banner_ov(t, 'A', 'Wear the crown for a week')]
    if sg > 0.5: ov.append(st('THE TILL MAN BOWED', t, d * 0.5, bg=(230, 160, 30), size=76))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_B(t, d, G):
    sg = t / d
    items = lounge(t) + dining_table(0, -5.0, w=7, d=3) + sprouts(M(T(0, 3.2, -5.0)))
    items += character(M(T(-1.5, 0, 0.0), Ry(-0.9)), NAN, dict(mouth='flat', eyes='closed', hyaw=-0.4, larm=(1.4, -0.6), rarm=(1.4, 0.6)), t)
    items += character(M(T(1.5, 0, 0.3), Ry(-0.3)), DADC, dict(mouth='grin', eyes='happy', larm=(0.5, 0.3)), t)
    c = frame_cam([(-1.5, 0, 0.0), (1.5, 0, 0.3)], (0.0, 0.12, 1), fov=40, margin=1.5, height=6.5)
    ov = [C.banner_ov(t, 'B', 'Crunchy sprouts')]
    if sg > 0.3: ov.append(st("NAN: NOT SPEAKING", t, d * 0.3, bg=(30, 30, 40), size=80))
    if sg > 0.65: ov.append(st('BEST CHRISTMAS EVER', t, d * 0.65, bg=(220, 70, 130), size=74, y=1520, rot=3))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1700)

def s_loop(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(0, 0, -3.0), Ry(0.0)), DADC, dict(SIT, mouth='open' if sg < 0.5 else 'flat', eyes='tired' if sg < 0.6 else 'closed',
                                                          hroll=0.25 * ease(min(1, sg / 0.8)), larm=(0.3, 0.5), rarm=(0.3, -0.5)), t)
    k = ease(sg)
    c = frame_cam([(0, 0, -3.0)], (0.0, 0.12, 1), fov=40 - 6 * k, margin=1.8, height=5.0)
    ov = [tag('TONIGHT?'), tag('SAME AGAIN', 420, dark=True)]
    return dict(items=items, cam=c, env=lounge_env(t, 0.7), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[flat] Kinda chic to fall asleep before the Christmas film even starts.", fn=s_sleep, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.55, 'ding', 0.5)]),
    dict(say="[n] Kinda chic to find the end of the sellotape. [hype] First try.", fn=s_tape, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'cheer', 0.6)]),
    dict(say="[n] Kinda chic to have cheese for breakfast. [flat] Because it's Christmas, and time isn't real.", fn=s_cheese, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'pop', 0.5)]),
    dict(say="[q] But what's Dad's most chic move? [n] A, wear the cracker crown for a whole week. B, tell Nan her sprouts are crunchy. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, he wears it to the big shop. [flat] The man on the till bows.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'ding', 0.6)]),
    dict(say="[n] If you picked B, Nan hasn't spoken to him since. [flat] He says it's the best Christmas he's ever had.", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.3, 'thud', 0.5), (d * 0.65, 'ding', 0.5)]),
    dict(say="[n] And tonight? Same again. [flat] Because it's", fn=s_loop, music=0.8, pad=0.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4)]),
]
