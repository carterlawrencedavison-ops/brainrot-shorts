"""Short 211 — 'Me walking into 2027' (New Year trend: confident slow-mo strut into the new year, then reality checks).
New year, new me: same homework I didn't do in 2026; gym every day (day two: sofa); straight A's (Mr Hale's already laughing).
YOU CHOOSE how you walk in: A main character (straight into the door) / B half asleep (honestly, same results).
Loops: 'Because me, walking into 2027...' ~30s, original voice. Chat batch 2026-12-29 for 30 Dec.
Reusable: strut(t, k) slow-mo confident walk pose, shades_k (kid sunglasses head_extra), hw_stack(m, n) homework pile, stars_ov(t) dizzy stars."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, bedroom
from v17 import pop, HALE, classroom, class_env, kids
from v21 import THEO
from v96 import terrace
from v106 import crisps
from v169 import rocket, FCOL
from v192 import cap

OUTFILE = 'Short 211 - Me Walking Into 2027.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2110; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty twenty seven.': '2027.', 'twenty twenty seven?': '2027?', 'twenty twenty seven': '2027', 'twenty twenty six.': '2026.', "A's": "A's", 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['2027.', '2027?', 'me.', 'homework', 'sofa.', 'laughing.', 'door.', 'results.', 'character.']

def shades(hd):
    return [box(M(hd, T(0, 0.12, 0.62), S(1.25, 0.32, 0.08)), (0.05, 0.05, 0.07), 0.4, 0.03)]

ME = dict(THEO, shirt=hexc('1a1a22'), sleeve=hexc('1a1a22'), stripe=hexc('ffd84a'), glasses=(0.04, 0.04, 0.06))
ME_PJ = dict(THEO, shirt=hexc('7a8ad0'), sleeve=hexc('7a8ad0'), pants=hexc('7a8ad0'))

def strut(t, speed=1.6):
    return dict(walk=t * speed, mouth='smile', eyes='open', larm=(0.35 + 0.25 * math.sin(t * speed), 0.2), rarm=(0.35 - 0.25 * math.sin(t * speed), 0.2), hyaw=0.15 * math.sin(t * 0.8))

def hw_stack(m, n=14):
    r = random.Random(2)
    return [box(M(m, T(r.uniform(-0.08, 0.08), 0.12 + i * 0.24, r.uniform(-0.08, 0.08)), Ry(r.uniform(-0.3, 0.3)), S(1.4, 0.22, 1.0)), (WHITE, hexc('f2e8c8'))[i % 2], 0.1, 0.02) for i in range(n)]

def stars_ov(t):
    return (ui.label_tag('* * *', bg=(255, 220, 60), size=60), 540 + int(60 * math.sin(t * 6)), 600)

def street_night(t, t0=0.0):
    items = terrace(t, 2, z=-6, lit=True) + snow(t, (0, 0, 0), 40, 14); lights = []
    for i, (x, dt) in enumerate(((-5, 0.0), (0, 0.3), (5, 0.6), (-2.5, 0.9), (3, 1.2))):
        for k in range(3):
            it, li = rocket((x, 12.5, -9.0), t, t0 + dt + k * 1.5, FCOL[(i + k) % 5], h=5.0, r=3.8)
            items += it; lights += li
    return items, lights

def nenv(lights):
    return env(NIGHT, lights=[((0, 7, 8), (1.0, 0.82, 0.6), 26)] + lights[:6], shadow_center=(0, 2, 1), shadow_size=24)

def s1(t, d, G):
    sg = t / d
    items, lights = street_night(t)
    z = lerp(-1.0, 2.6, sg)
    items += character(M(T(0, 0, z)), ME, strut(t), t)
    c = dict(eye=(0.6, 2.6, z + 9.0), target=(0.0, 5.0, z - 2.0), fov=lerp(54, 48, ease(sg)))
    ov = [(ui.label_tag('ME, WALKING INTO 2027', bg=(20, 20, 30), fg=(255, 210, 60), size=58), 540, 400), (ui.label_tag('0.5x', bg=(255, 255, 255), size=50), 900, 520)]
    return dict(items=items, cam=c, env=nenv(lights), ov=ov, cap_y=1780)

def s2(t, d, G):
    sg = t / d
    th = cap(G, 'homework', d * 0.55)
    items = bedroom(t) + character(M(T(-1.2, 0, 2.4)), ME, dict(mouth='flat', eyes='open') if t > th else dict(mouth='grin', eyes='happy', larm=(1.6, 0.5), rarm=(1.6, 0.5)), t)
    if t > th - 0.1: items += hw_stack(M(T(1.6, 0, 2.4)), 22)
    c = frame_cam([(-2.4, 0, 2.4), (2.6, 0, 2.4)], (0.05, 0.14, 1), fov=44, margin=1.2, height=7.0)
    ov = [(ui.stamp('NEW ME', bg=(40, 160, 90), size=100), 540, 420, 1.0, pop(t, 0.1))]
    if t > th - 0.05: ov.append((ui.label_tag("SAME HOMEWORK FROM 2026", bg=(255, 255, 255), size=56), 540, 560))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s3(t, d, G):
    sg = t / d
    ts = cap(G, 'sofa', d * 0.75)
    items = lounge(t) + couch(0.0, 1.6, hexc('3a4a6a'))
    if t < ts - 0.1:
        items += character(M(T(0, 0, 4.0)), dict(ME, head_extra=lambda hd: [box(M(hd, T(0, 0.95, 0), S(1.5, 0.25, 1.5)), hexc('d42a2a'), 0.1, 0.03)]),
                           dict(mouth='flat', eyes='open', larm=(2.5, 0.2), rarm=(2.5, 0.2), jump=0.15 * abs(math.sin(t * 6))), t)
        ov = [(ui.stamp('GYM EVERY DAY', bg=(200, 35, 45), size=96), 540, 420, 1.0, pop(t, 0.1))]
    else:
        items += character(M(T(0, 0.2, 1.8)), ME, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='open', eyes='happy', rarm=(1.6, 0.2), rprop=crisps), t)
        ov = [(ui.stamp('DAY 2: SOFA', bg=(90, 90, 100), size=96), 540, 420, 1.0, pop(t, ts))]
    c = frame_cam([(-1.8, 0, 1.8), (1.8, 0, 4.0)], (0.05, 0.16, 1), fov=42, margin=1.2, height=5.6)
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s4(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t)
    a = abs(math.sin(t * 10))
    items += character(M(T(0, 0, -6.2)), HALE, dict(mouth='open', eyes='happy', lean=-0.15 - 0.1 * a, larm=(0.9, 0.5), rarm=(0.9, 0.5)), t)
    c = frame_cam([(-2.6, 0, -6.2), (2.6, 0, -3.2)], (0.0, 0.22, 1), fov=44, margin=1.15, height=6.6)
    ov = [(ui.stamp("STRAIGHT A'S", bg=(40, 120, 220), size=100), 540, 400, 1.0, pop(t, 0.1))]
    if sg > 0.45: ov.append((ui.label_tag('MR HALE: HA HA HA', bg=(255, 255, 255), size=58), 540, 540))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    items, lights = street_night(t)
    items += character(M(T(0, 0, 2.0)), ME, dict(mouth='smile', eyes='open'), t)
    c = dict(eye=(0.6, 2.6, 11.0), target=(0.0, 5.0, 0.0), fov=52)
    ov = [C.choice_ov(t, d, 'How are you walking into 2027?', 'Main character', 'Half asleep')]
    return dict(items=items, cam=c, env=nenv(lights), ov=ov, cap_y=1760)

DOORZ = -3.4
def door_hit(t, d, G, style, pose_fn, word):
    sg = t / d
    th = cap(G, word, d * 0.6)
    items = terrace(t, 1, z=-6, lit=True) + snow(t, (0, 0, 0), 30, 14)
    hit = t > th - 0.15
    z = DOORZ + 0.1 if hit else lerp(3.0, DOORZ + 0.1, min(1, sg / 0.6))
    items += character(M(T(-1.3, 0, z), Ry(math.pi), Rx(-0.25 if hit else 0)), style, dict(mouth='shock', eyes='wide') if hit else pose_fn(t), t)
    c = dict(eye=(8.5, 5.2, z + 7.0), target=(-1.3, 3.4, z - 0.6), fov=44)
    return items, c, hit, th

def s6(t, d, G):
    items, c, hit, th = door_hit(t, d, G, ME, lambda t: strut(t, 2.2), 'door')
    ov = [C.banner_ov(t, 'A', 'Main character')]
    if hit: ov += [(ui.stamp('*BONK*', bg=(200, 35, 45), size=110), 540, 520, 1.0, pop(t, th)), stars_ov(t)]
    return dict(items=items, cam=c, env=nenv([]), ov=ov, cap_y=1640, shake=0.05 if hit and t - th < 0.4 else 0)

def s7(t, d, G):
    items, c, hit, th = door_hit(t, d, G, ME_PJ, lambda t: dict(walk=t * 1.2, mouth='open', eyes='closed', larm=(1.4, 0.1), rarm=(1.4, 0.1)), 'results')
    ov = [C.banner_ov(t, 'B', 'Half asleep')]
    if hit: ov += [(ui.stamp('SAME RESULT', bg=(90, 90, 100), size=100), 540, 520, 1.0, pop(t, th)), stars_ov(t)]
    return dict(items=items, cam=c, env=nenv([]), ov=ov, cap_y=1640, shake=0.05 if hit and t - th < 0.4 else 0)

def s8(t, d, G):
    sg = t / d
    items, lights = street_night(t)
    z = lerp(-2.0, 0.6, sg)
    items += character(M(T(0, 0, z)), ME, strut(t), t)
    c = dict(eye=(0.6, 2.6, z + 9.0), target=(0.0, 5.0, z - 2.0), fov=52)
    ov = [(ui.stamp('HOW ARE YOU WALKING IN?', bg=(60, 40, 140), size=72), 540, 420, 1.0, pop(t, 0.1))]
    return dict(items=items, cam=c, env=nenv(lights), ov=ov, cap_y=1780)

SHOTS = [
    dict(say="[n] Me, walking into twenty twenty seven.", fn=s1, music=1.2, sfx=[(0, 'whoosh', 0.5), (0.4, 'boom', 0.6)]),
    dict(say="[up] New year. New me. [flat] Same homework I didn't do in twenty twenty six.", fn=s2, music=0.8),
    dict(say="[n] Gym every day. [flat] Day two. Sofa.", fn=s3, music=0.8),
    dict(say="[n] Straight A's this year. [flat] Mr Hale's already laughing.", fn=s4, music=0.8),
    dict(say="[q] How are you walking into twenty twenty seven? A, main character. Or B, half asleep. [n] Three, two, one.", fn=s5, pad=0.6, music=0.8),
    dict(say="[n] A. Main character. [flat] Straight into the door.", fn=s6, music=0.9, sfx=lambda d, v: [(0.6 * d, 'thud', 0.9)]),
    dict(say="[n] B. Half asleep. [flat] Honestly? Same results.", fn=s7, music=0.6, sfx=lambda d, v: [(0.6 * d, 'thud', 0.9)]),
    dict(say="[n] Comment how you're walking in. [up] Because me,", fn=s8, pad=0.2, music=1.2),
]
