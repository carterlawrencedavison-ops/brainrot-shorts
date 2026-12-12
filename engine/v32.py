"""Short 32 — Nan learns the Jingle Bell Rock Brazil funk dance and challenges you to a dance battle. YOU CHOOSE: let her win, or full send?"""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v3 import lounge, lounge_env, NAN, MUM, DAD
from v21 import GRANDAD, GARY
from v19 import pop

OUTFILE = 'Short 32 - Nan Dance Battle.mp4'
HOOK = 'NAN CHALLENGED ME TO A DANCE BATTLE'
HOOK_BG = (40, 160, 90)
MUSIC = 'party'; BPM = 128; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'happy'; SEED = 320; HANDHELD = True; GRADE = True
CAP_FIX = {'four hundred': '400', 'seventy nine': '79', 'Three million': '3 million', 'seventy eight': '78', 'three weeks': '3 weeks'}
HIGHLIGHT = ['nan', 'nan.', 'battle.', 'funk?', 'funk', 'win,', 'ready.', 'perfectly.', 'gary.', 'nan.', '78.', 'a,', 'b,', 'smiles.']

NAN_D = dict(NAN, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), stripe=WHITE)
YOU = dict(skin=SKIN, shirt=hexc('3a8fb0'), sleeve=hexc('3a8fb0'), pants=hexc('3a3f4a'), hair=(hexc('5c3317'), 'spiky'), seed=321)
CREW = [dict(NAN_D), dict(skin=SKIN2, shirt=hexc('7a4fa0'), sleeve=hexc('7a4fa0'), pants=hexc('6a6a7a'), hair=(hexc('e0e0e0'), 'bun'), glasses=hexc('8a6a2a'), scale=0.92, seed=330),
        dict(GRANDAD), dict(skin=SKIN3, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), pants=hexc('4a4a52'), hair=(hexc('d0d0d0'), 'flat'), scale=0.95, seed=331)]

def funk(t, k=1.0, ph=0.0, bpm=128):
    b = t * bpm / 60 * math.pi + ph
    s = math.sin(b); c = math.cos(b * 0.5)
    return dict(jump=0.25 * abs(s) * k, lean=0.12 * c * k, hroll=0.12 * c * k, hyaw=0.2 * math.sin(b * 0.25) * k,
                larm=(1.6 + 1.1 * max(0, s) * k, 0.5 * c), rarm=(1.6 + 1.1 * max(0, -s) * k, -0.5 * c), mouth='grin', eyes='happy',
                lleg=-0.25 * max(0, s) * k, rleg=-0.25 * max(0, -s) * k)

def shuffle(t):
    s = math.sin(t * 5)
    return dict(lean=0.05 * s, larm=(0.5, 0.3), rarm=(0.5, -0.3), mouth='flat', eyes='open', lleg=0.15 * s, rleg=-0.15 * s)

def room(t):
    return lounge(t) + couch(0, -6.5, hexc('56607a'))

def ch(st, x, z, yaw, pose, t):
    return character(M(T(x, 0, z), Ry(yaw)), st, pose, t)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = room(t) + ch(NAN_D, 0, 1, 0.2, funk(t, 0.4 + 0.6 * min(1, sg * 1.5)), t)
    items += [box(M(T(3.5, 1.6, 1), S(2, 3.2, 1.4)), hexc('7a5a3a')), box(M(T(3.5, 3.4, 1), Rx(-1.2), S(0.6, 1.1, 0.08)), (0.1, 0.1, 0.12)),
              box(M(T(3.5, 3.42, 1.04), Rx(-1.2), S(0.5, 0.95, 0.02)), (0.9, 0.4, 0.8), 0.8)]
    c = frame_cam([(0, 0, 1), (3.5, 0, 1)], (0.3, 0.3, 1), fov=44, margin=1.55)
    ov = [(ui.label_tag('CHRISTMAS EVE', bg=(190, 40, 50), fg=(255, 255, 255), size=56), 540, 560)]
    if sg > 0.65: ov.append((ui.label_tag('PRACTICE: DAY 21', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 680))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    point = sg > 0.4
    items = room(t)
    items += ch(NAN_D, -2.5, 0, 0.9, dict(rarm=(1.6, -0.3) if point else (0.4, 0), mouth='grin' if point else 'flat', brows='angry', eyes='open'), t)
    items += ch(YOU, 3, 1.5, -2.2, dict(mouth='shock' if point else 'smile', eyes='wide' if point else 'open'), t)
    c = frame_cam([(-2.5, 0, 0), (3, 0, 1.5)], (0.1, 0.25, 1), fov=44, margin=1.15)
    ov = [(ui.stamp('DANCE BATTLE', bg=(40, 160, 90), size=110), 540, 500, 1.0, pop(t, d * 0.55))] if sg > 0.55 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.02 if 0.55 < sg < 0.65 else 0)

def s3(t, d, G):
    items = room(t) + ch(NAN_D, -2.5, 0, 0.9, dict(mouth='grin', brows='angry', larm=(0.9, 0.9), rarm=(0.9, -0.9)), t)
    items += ch(YOU, 3, 1.5, -2.2, dict(mouth='flat', eyes='wide', sweat=True), t)
    c = frame_cam([(-2.5, 0, 0), (3, 0, 1.5)], (0.1, 0.25, 1), fov=44, margin=1.2)
    ov = [C.choice_ov(t, d, 'Nan wants a dance battle. Do you...', 'Let Nan win', 'Go full Brazil funk', t_count=0.7, step=0.45)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.45, cap_y=1720)

def s4(t, d, G):
    sg = t / d
    fell = sg > 0.35
    items = room(t)
    if fell:
        items += character(M(T(3, 0.5, 1.5), Rz(math.pi / 2), Ry(-1.2)), YOU, dict(mouth='grin', eyes='closed'), t)
        lap = (sg - 0.5) / 0.5
        if lap > 0:
            a = lap * 2 * math.pi
            items += ch(NAN_D, 4 * math.cos(a) - 1, 3 * math.sin(a) + 1, -a, dict(walk=t * 3, larm=(2.8, 0.3), rarm=(2.8, -0.3), mouth='grin', eyes='happy'), t)
        else:
            items += ch(NAN_D, -2.5, 0, 0.9, dict(larm=(2.8, 0.3), rarm=(2.8, -0.3), mouth='grin', eyes='happy', jump=0.3 * abs(math.sin(t * 7))), t)
    else:
        items += ch(YOU, 3, 1.5, -2.2, shuffle(t), t)
        items += ch(NAN_D, -2.5, 0, 0.9, dict(mouth='flat', larm=(0.9, 0.9), rarm=(0.9, -0.9)), t)
    c = frame_cam([(-2.5, 0, 0), (3, 0, 1.5)], (0.1, 0.3, 1), fov=46, margin=1.35)
    ov = [C.banner_ov(t, 'A', 'You let Nan win')]
    if sg > 0.4: ov.append((ui.stamp('NAN WINS', bg=(40, 160, 90), size=100), 540, 520, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s5(t, d, G):
    sg = t / d
    items = room(t) + ch(YOU, 0, 1.5, -0.2, funk(t, 1.3), t)
    items += ch(NAN_D, -4, -1, 0.7, dict(mouth='smile', eyes='happy' if sg > 0.6 else 'open', larm=(0.9, 0.9), rarm=(0.9, -0.9)), t)
    c = frame_cam([(0, 0, 1.5), (-4, 0, -1)], (0.25, 0.25, 1), fov=46, margin=1.2) if sg < 0.6 else frame_cam([(-4, 0, -1)], (0.5, 0.2, 1), fov=40, margin=1.6)
    ov = [C.banner_ov(t, 'B', 'You went full Brazil funk')]
    if sg > 0.6: ov.append((ui.stamp('NAN JUST SMILES…', bg=(30, 30, 40), size=86), 540, 520, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.5 if sg > 0.6 else 0.3)

def s6(t, d, G):
    sg = t / d
    k = min(1, sg * 2)
    items = room(t) + ch(NAN_D, 0, 1, 0.1, funk(t, 0.6 + 0.9 * k), t)
    items += ch(YOU, 4, 3.5, -2.0, dict(mouth='shock', eyes='wide', larm=(2.4, 0.8), rarm=(2.4, -0.8)), t)
    c = frame_cam([(0, 0, 1)], (0.25, 0.22, 1), fov=40, margin=lerp(1.7, 1.25, ease(sg)))
    ov = []
    if sg > 0.55: ov.append((ui.stamp('PERFECTLY.', bg=(40, 160, 90), size=110), 540, 500, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=0.3 if 0 < t - d * 0.55 < 0.08 else 0)

def s7(t, d, G):
    sg = t / d
    cast = [(NAN_D, 0, 1.0), (GRANDAD, -3.0, 0.0), (MUM, 3.0, 0.0), (DAD, -5.5, -1.5), (GARY, 5.5, -1.5)]
    n = 1 + min(4, int(sg * 5.5))
    items = room(t)
    for i, (st, x, z) in enumerate(cast):
        pose = funk(t, 1.0, ph=i * 0.9) if i < n else dict(mouth='shock', eyes='wide')
        items += ch(st, x, z, 0.0, pose, t)
    c = frame_cam([(x, 0, z) for _, x, z in cast], (0, 0.3, 1), fov=46, margin=1.08)
    labs = ['', 'GRANDAD', 'MUM', 'DAD', 'UNCLE GARY']
    ov = [(ui.label_tag(f'+ {labs[n - 1]}', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420, 1.0, pop(t, (n - 1) / 5.5 * d))] if n > 1 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = room(t) + ch(NAN_D, 0, 1, 0.1, funk(t, 1.2), t)
    c = frame_cam([(0, 0, 1)], (0.15, 0.25, 1), fov=40, margin=1.5)
    views = int(3_000_000 * ease(min(1, sg / 0.6)))
    ov = [(ui.label_tag(f'VIEWS  {views:,}', bg=(220, 30, 60), fg=(255, 255, 255), size=64), 540, 420)]
    if sg > 0.65: ov.append((ui.label_tag('@NAN', bg=(250, 250, 252), fg=(20, 20, 20), size=72), 540, 560))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    items = snowy_street(t, night=True, with_party=False)
    xs = [-4.5, -1.5, 1.5, 4.5]
    for i, st in enumerate(CREW):
        items += ch(st, xs[i], 3, 0.0, funk(t, 1.1, ph=0.3 * i), t)
    c = frame_cam([(x, 0, 3) for x in xs], (0, 0.25, 1), fov=46, margin=1.1)
    ov = [(ui.label_tag('NAN\'S DANCE CREW', bg=(40, 160, 90), fg=(255, 255, 255), size=60), 540, 420)]
    if sg > 0.45: ov.append((ui.stamp('AVERAGE AGE: 78', bg=(30, 30, 40), size=86), 540, 560, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=env(NIGHT, lights=street_lights() + [((0, 7, 6), (1.2, 0.5, 1.0), 14)]), ov=ov)

def s10(t, d, G):
    items = room(t) + ch(NAN_D, -2.5, 0, 0.6, funk(t, 0.8), t) + ch(YOU, 3, 1.5, -0.6, dict(mouth='grin', eyes='happy'), t)
    c = frame_cam([(-2.5, 0, 0), (3, 0, 1.5)], (0.1, 0.25, 1), fov=44, margin=1.2)
    ov = [(C.choice_card('Let Nan win or full send? Comment below', 'Let Nan win', 'Go full Brazil funk', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] Christmas Eve. Nan has found the Jingle Bell Rock Brazil trend. [up] She's been practising. [flat] For three weeks. [n] In secret. [up] She's watched it four hundred times.", fn=s1,
         sfx=[(0.2, 'whoosh', 0.4)]),
    dict(say="[n] At dinner, she stands up, points straight at you, [hype] and challenges you to a dance battle. [flat] Mid-pudding.", fn=s2, music=0.4,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.8)]),
    dict(say="[q] So, do you let Nan win, [up] or go full Brazil funk? [n] Choose wisely. [fast] Three, two, one.", fn=s3, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)]),
    dict(say="[n] If you picked A, [up] you do a little shuffle, [flat] and fall over on purpose. [hype] Nan wins! [n] She does a victory lap of the living room.", fn=s4,
         music=0.9, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.35, 'thud', 0.6), (d * 0.4, 'cheer', 0.5)]),
    dict(say="[n] If you picked B, [hype] you go full send. Arms, hips, the lot. [whisper] But Nan just smiles.", fn=s5, music=1.2,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.6, 'riser', 0.5)]),
    dict(say="[n] Because Nan was ready. [hype] She hits the move. [up] The exact one from the trend. [drama] Perfectly. [fast] Hips. Arms. The little shoulder bit. [flat] Nan is seventy nine.", fn=s6, music=1.3,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.9)]),
    dict(say="[n] Then Grandad joins in. [up] Then Mum. Then Dad. [hype] Even Uncle Gary.", fn=s7, music=1.3,
         sfx=lambda d, v: [(d * k / 5.5, 'pop', 0.5) for k in range(1, 5)]),
    dict(say="[n] Someone posts it. [hype] Three million views overnight. [flat] Her username is just, Nan. [n] Every comment is asking for a tutorial.", fn=s8, music=1.1,
         sfx=lambda d, v: [(d * 0.6, 'ding', 0.6)]),
    dict(say="[n] Now she's got a dance crew. [up] They practise every Tuesday. [flat] Average age, seventy eight.", fn=s9, music=1.2,
         sfx=lambda d, v: [(d * 0.45, 'boom', 0.6)]),
    dict(say="[q] Let Nan win, or go full Brazil funk? [n] Comment A or B. [flat] Nan's already practising for next year.", fn=s10, pad=1.8, music=1.0),
]
