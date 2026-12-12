"""Short 8 — Dom talks like Jason (one-word answers + two apples) meets the girlfriend's family."""
import math
from common import *
from lib2 import *
from lib3 import *
import ui
from v3 import lounge, lounge_env, MUM, NAN

OUTFILE = 'Short 8 - The Jason Method.mp4'
HOOK = 'MY MATE ONLY TALKS LIKE JASON NOW'
HOOK_BG = (230, 120, 30)
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.17
EXPRESSIVE = True; SEED = 80
CAP_FIX = {'G T A six': 'GTA 6', 'twenty fifteen': '2015'}
HIGHLIGHT = ['apples.', 'apples', 'long.', 'lifting.', 'yeah.', 'good.', 'good?', 'dom', 'dom?', 'crying!', 'why.', 'silence,', 'nothing,', 'jason']

DOM = dict(skin=SKIN2, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'), pants=hexc('3a3f4a'), shoes=WHITE, hair=(hexc('111111'), 'flat'), scale=1.08, seed=1)
ELLA = dict(skin=SKIN, shirt=hexc('e85d8a'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'long'), seed=2)
BRO = dict(skin=SKIN, shirt=hexc('3fae5a'), pants=hexc('3a6ea5'), hair=(hexc('d9a441'), 'spiky'), scale=0.72, seed=3)
DAD = dict(skin=SKIN, shirt=hexc('7a2b3a'), sleeve=hexc('7a2b3a'), pants=hexc('2b2f3a'), beard=hexc('8a8a8a'), scale=1.18, seed=4)

APPLES = dict(larm=(1.15, 0.25), rarm=(1.15, -0.25), lprop=apple_hand, rprop=apple_hand)
SITC = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)

def chair(x, z, yaw):
    b = M(T(x, 0, z), Ry(yaw))
    return [box(M(b, T(0, 1.15, 0), S(2.2, 0.3, 2.2)), hexc('6b4430')), box(M(b, T(0, 2.6, -1.0), S(2.2, 2.6, 0.3)), hexc('6b4430'))] + \
           [box(M(b, T(sx * 0.9, 0.5, sz * 0.9), S(0.25, 1.0, 0.25)), hexc('5b3a22')) for sx in (-1, 1) for sz in (-1, 1)]

SEATS = dict(dom=(-5.4, 0.0, math.pi / 2), ella=(-2.0, 4.3, math.pi), nan=(2.0, 4.3, math.pi), mum=(-2.0, -4.3, 0.0), bro=(2.0, -4.3, 0.0))

def dinner(t, poses=None, skip=()):
    poses = poses or {}
    items = lounge(t) + dining_table(0, 0)
    items += [cyl(M(T(-1.5 + i * 1.5, 3.4, 0), S(1.2, 0.1, 1.2)), WHITE) for i in range(3)]
    items += [box(M(T(0, 3.8, 0), S(2.2, 1.0, 1.4)), hexc('c98b4a'), 0, 0.4)]   # roast
    cast = dict(dom=DOM, ella=ELLA, nan=NAN, mum=MUM, bro=BRO)
    for k, (x, z, yaw) in SEATS.items():
        items += chair(x, z, yaw)
        if k in skip: continue
        p = dict(SITC, mouth='smile'); p.update(poses.get(k, {}))
        items += character(M(T(x, 0, z), Ry(yaw)), cast[k], p, t)
    return items

def seat_cam(k, dist=6.5, h=5.2, side=0.0, fov=38):
    x, z, yaw = SEATS[k]
    fx, fz = math.sin(yaw), math.cos(yaw)
    rx, rz = fz, -fx
    return dict(eye=(x + fx * dist + rx * side, h, z + fz * dist + rz * side), target=(x, 4.4, z), fov=fov)

def s1(t, d, G):
    items = lounge(t)
    items += character(M(T(0, 0, 2), Ry(0.15)), DOM, dict(APPLES, mouth='flat', brows='angry', hpitch=-0.05), t)
    k = ease(t / d)
    c = dict(eye=(lerp(1.5, 1.0, k), 5.2, lerp(13, 10, k)), target=(0, 4.2, 2), fov=lerp(46, 40, k))
    ov = [(ui.stamp('THE JASON METHOD', bg=(230, 120, 30), size=90), 540, 640, min(1, t / 0.2))] if t > d * 0.45 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def house_front(t):
    items = ground(hexc('eef2f8'))
    items += building(0, -6, 16, 11, 10, hexc('b56f5a'), night=True, seed=6, door=True)
    items += [box(M(T(0, 11.5, -6), S(16.6, 0.6, 10.6)), WHITE)]
    for i in range(12):
        c = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)][(i + int(t * 3)) % 4]
        items.append(ball(M(T(-7.5 + i * 1.36, 10.3, -0.8), S(0.5)), c, 1.0))
    items += [box(M(T(0, 0.05, 4), S(3, 0.1, 10)), hexc('9aa0a8'), 0, 0)]
    items += tree_pine(-6.5, 1, 0.5, lights=True, t=t, snow=True)
    items += snow(t, (0, 0, 0), 140, 25)
    return items

def night_env(extra=()):
    return env(NIGHT, lights=[((0, 3.5, 0.5), (1.3, 1.0, 0.6), 12)] + list(extra), shadow_center=(0, 0, 2), shadow_size=16)

def s2(t, d, G):
    items = house_front(t)
    z = 12 - min(t, d) * 1.6
    items += character(M(T(-1.2, 0, z), Ry(math.pi)), DOM, dict(walk=0.8, APPLES=None, **{k: v for k, v in APPLES.items()}, mouth='flat'), t)
    items += character(M(T(1.2, 0, z + 0.3), Ry(math.pi)), ELLA, dict(walk=0.8, mouth='grin'), t + 0.3)
    c = cam((7, 7, z + 15), (0, 4, z - 3), 46)
    return dict(items=items, cam=c, env=night_env())

def s3(t, d, G):
    items = house_front(t)
    open_ = t > 0.3
    talk = 0.3 < t < d * 0.6
    items += character(M(T(0, 0, -0.4)), MUM, dict(mouth='grin', talk=0.8 if talk else 0, larm=(1.0, 0.6) if talk else (0.3, 0), rarm=(1.0, 0.6) if talk else (0.3, 0)), t)
    items += character(M(T(-1.3, 0, 4.5), Ry(math.pi - 0.1)), DOM, dict(APPLES, mouth='flat', talk=0.4 if t > d * 0.85 else 0), t)
    items += character(M(T(1.4, 0, 4.8), Ry(math.pi - 0.2)), ELLA, dict(mouth='grin'), t)
    if t < d * 0.6:
        c = cam_lerp(((-6.5, 9.0, 8.5), (0, 4.4, -0.4)), ((-5.8, 8.4, 7.6), (0, 4.6, -0.4)), t / (d * 0.6), (46, 42))
    else:
        c = cam((0.9, 6.3, -0.2), (-1.3, 5.2, 4.5), 44)
    return dict(items=items, cam=c, env=night_env())

def s4(t, d, G):
    seg = t / d
    dom_talk = (0.4 < seg < 0.52) or (seg > 0.85)
    items = dinner(t, dict(nan=dict(talk=0.8 if (seg < 0.4 or 0.6 < seg < 0.8) else 0, mouth='smile', brows='up' if seg > 0.55 else None),
                           dom=dict(talk=0.6 if dom_talk else 0, mouth='flat', larm=(1.0, 0), rarm=(1.0, 0), lprop=apple_hand, rprop=apple_hand)))
    if seg < 0.4 or 0.55 < seg < 0.82:
        c = seat_cam('nan', 6.5, 5.6, 1.5)
    else:
        c = seat_cam('dom', 6.0, 5.6, -1.0, 36)
    return dict(items=items, cam=c, env=lounge_env(t))

def s5(t, d, G):
    seg = t / d
    hold = seg > 0.62
    items = dinner(t, dict(bro=dict(talk=0.8 if seg < 0.4 else 0, mouth='grin', eyes='wide' if hold else 'open'),
                           dom=dict(mouth='flat', larm=(2.6 if hold else 1.0, 0.2), rarm=(2.6 if hold else 1.0, -0.2), lprop=apple_hand, rprop=apple_hand)))
    c = seat_cam('bro', 7, 5.6, 1.5) if seg < 0.4 else cam((-1.0, 7.5, 6.5), (-5.4, 5.0, 0), 44)
    return dict(items=items, cam=c, env=lounge_env(t), flash=0.25 if hold and seg < 0.66 else 0)

def s6(t, d, G):
    items = dinner(t, dict(ella=dict(eyes='wide', mouth='flat'), dom=dict(mouth='flat', larm=(1.0, 0), rarm=(1.0, 0), lprop=apple_hand, rprop=apple_hand)))
    x = lerp(12, 7.5, ease(t / 1.6))
    items += character(M(T(x, 0, 0.5), Ry(-math.pi / 2)), DAD, dict(walk=0.6 if t < 1.6 else 0, mouth='flat', brows='angry', phase=t * 5), t)
    k = ease(t / d)
    c = dict(eye=(lerp(-3, -2, k), 7.0, lerp(10, 9, k)), target=(x - 1, 5.0, 0.5), fov=lerp(48, 42, k))
    ov = [(ui.label_tag('BOYFRIENDS APPROVED SINCE 2015: 0', bg=(255, 255, 255), size=44), 540, 470)] if t > d * 0.45 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.55)

def s7(t, d, G):
    seg = t / d
    items = dinner(t, dict(dom=dict(mouth='flat', larm=(1.0, 0), rarm=(1.0, 0), lprop=apple_hand, rprop=apple_hand, talk=0.5 if 0.55 < seg < 0.68 or seg > 0.88 else 0),
                           ella=dict(eyes='wide', mouth='flat'), nan=dict(eyes='wide', mouth='flat'), mum=dict(eyes='wide', mouth='flat'), bro=dict(eyes='wide', mouth='flat')))
    items += character(M(T(7.5, 0, 0.5), Ry(-math.pi / 2)), DAD, dict(mouth='flat', brows='angry', talk=0.5 if 0.38 < seg < 0.52 or 0.72 < seg < 0.85 else 0), t)
    dad_speaking = 0.3 < seg < 0.52 or 0.7 < seg < 0.86
    if seg < 0.3:
        c = cam((1, 11, 15), (1, 3, 0), 48)
    elif dad_speaking:
        c = cam((0.5, 6.8, -2.8), (7.5, 5.8, 0.5), 40)
    else:
        c = cam((0.8, 6.2, 3.4), (-5.4, 4.9, 0.0), 36)
    return dict(items=items, cam=c, env=lounge_env(t), vig=0.5)

def sofa_scene(t, dad_apples=False, eat=False, crying=False):
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    sit = dict(lleg=-1.5, rleg=-1.5, jump=-0.15)
    bite = (lambda k: dict(rarm=(1.9 + 0.4 * math.sin(t * 3 + k), -0.2))) if eat else (lambda k: {})
    dp = dict(sit, mouth='flat', larm=(1.0, 0), rarm=(1.0, 0), lprop=apple_hand, rprop=apple_hand); dp.update(bite(0))
    items += character(M(T(-1.6, 0, 1.4)), DOM, dp, t)
    dd = dict(sit, mouth='flat')
    if dad_apples:
        dd.update(larm=(1.0, 0), rarm=(1.0, 0), lprop=apple_hand, rprop=apple_hand); dd.update(bite(1))
    items += character(M(T(1.6, 0, 1.4)), DAD, dd, t)
    if crying:
        items += character(M(T(-4.6, 0, 5.5), Ry(0.6)), ELLA, dict(tear=True, mouth='open', eyes='happy', larm=(1.6, 0.5), rarm=(1.6, 0.5)), t)
        items += character(M(T(4.6, 0, 5.5), Ry(-0.6)), MUM, dict(tear=True, mouth='open', eyes='happy', larm=(1.6, 0.5), rarm=(1.6, 0.5)), t)
    return items

def s8(t, d, G):
    items = sofa_scene(t)
    c = cam_lerp(((0, 6, 15), (0, 3.6, 1)), ((0, 5.6, 13), (0, 3.8, 1)), t / d, (44, 42))
    mins = min(20, int(t / d * 20))
    ov = [(ui.label_tag(f'SILENCE: {mins:02d}:00', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    items = sofa_scene(t, dad_apples=True, crying=t > d * 0.35)
    c = cam_lerp(((0, 7.5, 21), (0, 3.8, 3)), ((0, 7.2, 19.5), (0, 4.0, 3)), t / d, (50, 48))
    return dict(items=items, cam=c, env=lounge_env(t))

def s10(t, d, G):
    items = sofa_scene(t, dad_apples=True, eat=True)
    c = cam_lerp(((3, 5.5, 13), (0, 4.0, 1)), ((2.4, 5.2, 11.5), (0, 4.2, 1)), t / d, (44, 42))
    ov = [(ui.stamp('A NEW CHRISTMAS TRADITION', bg=(200, 30, 40), size=64), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] My mate Dom has started talking like Jason from G T A six. [drama] One word answers. Deep voice. [up] And he always has two apples.",
         fn=s1, sfx=lambda d, v: [(0, 'whoosh', 0.5), (d - 1.8, 'pop', 0.6)]),
    dict(say="[n] So obviously, this is the year he meets his girlfriend's family. [up] For Christmas.", fn=s2, sfx=[(0, 'whoosh', 0.4)]),
    dict(say="[n] Her mum opens the door. [up] Oh, you must be Dom! How was the drive? [n] Dom looks at her, and goes, [drama] Long.", fn=s3,
         sfx=lambda d, v: [(0.2, 'door', 0.6), (d - 0.9, 'boom', 0.5)]),
    dict(say="[n] Her nan asks him, [q] so Dom, what do you do for work? [drama] Lifting. [q] Lifting what? [drama] Apples.", fn=s4,
         sfx=lambda d, v: [(d - 0.9, 'scratch', 0.6)]),
    dict(say="[n] Her little brother asks, [q] what's your favourite food? [n] Dom doesn't even answer. [flat] He just holds up the apples.", fn=s5,
         sfx=lambda d, v: [(d * 0.62, 'ding', 0.6)]),
    dict(say="[n] Then her dad walks in. [drama] Big man. Quiet man. [n] He hasn't liked a single one of her boyfriends since twenty fifteen.", fn=s6,
         music=0.2, sfx=[(0, 'boom', 0.7), (0.4, 'thud', 0.5), (0.9, 'thud', 0.5), (1.4, 'thud', 0.5)]),
    dict(say="[n] The whole room goes silent. The dad looks at Dom. [q] You alright? | [drama] Yeah. | [q] Good? | [flat] Good.", fn=s7, music=0.0),
    dict(say="[n] They sit on the sofa together, in complete silence, for twenty minutes. [up] Best conversation either of them has ever had.", fn=s8, music=0.6),
    dict(say="[n] By pudding, her dad is holding two apples. [hype] Ella's crying! [n] Her mum's crying. [flat] Nobody knows why.", fn=s9, music=1.1,
         sfx=[(0.3, 'ding', 0.5)]),
    dict(say="[n] Now every Christmas, they sit side by side, [drama] saying nothing, [up] eating apples. [n] Comment if you know a Dom.", fn=s10,
         pad=1.2, music=1.0, sfx=[(0, 'pop', 0.6)]),
]
