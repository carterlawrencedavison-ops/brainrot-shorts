"""Short 36 — Pleccative Numbers 2: The Thidroom. ~26s seamless loop: the last line runs straight into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v17 import classroom, class_env, kids, LEO, HALE, DESKS
from v19 import pop

OUTFILE = 'Short 36 - Pleccative Numbers 2 The Thidroom.mp4'
HOOK = None                      # no intro banner: the loop must be seamless
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'happy'; SEED = 360; HANDHELD = True; GRADE = True
CAP_FIX = {'a thousand': '1000', 'pleccative seven': 'pleccative 7'}
HIGHLIGHT = ['thidroom.', 'thidroom', 'pleccative', 'open', 'stop', 'him,', 'it?', 'inside.', 'questions.', 'since.', 'biggest']

DOOR = (12.75, 2.0)               # on the right-hand wall of the classroom
LEO_SPOT = (11.3, 2.0)

def door(t, open_k=0.0, glow=1.0):
    x, z = DOOR
    pulse = 0.75 + 0.25 * math.sin(t * 4)
    out = [box(M(T(x, 3.6, z), S(0.3, 7.4, 4.0)), hexc('2a1a3a')),                        # frame
           box(M(T(x - 0.18, 7.6, z), S(0.1, 0.9, 3.2)), hexc('7a3ad0'), 0.6 * glow, 0.02),   # sign plate
           box(M(T(x - 0.2, 0.06, z), S(0.5, 0.08, 3.4)), (0.75, 0.35, 1.0), 1.0 * glow * pulse, 0)]  # light under the door
    hinge = M(T(x - 0.15, 0, z - 1.6), Ry(-open_k * 1.6), T(0, 0, 1.6))
    out += [box(M(hinge, T(0, 3.4, 0), S(0.2, 6.8, 3.2)), hexc('4a2a1a'), 0, 0.15),
            ball(M(hinge, T(-0.2, 3.3, 1.1), S(0.28)), hexc('c9a227'))]
    if open_k > 0:
        out.append(box(M(T(x + 0.05, 3.4, z), S(0.05, 6.8, 3.2)), (0.85, 0.5, 1.0), 2.0 * open_k, 0))
        rng = random.Random(3)
        for i in range(int(14 * open_k)):
            out.append(box(M(T(x - 1 - rng.uniform(0, 4) * open_k, 1 + rng.uniform(0, 6), z + rng.uniform(-2, 2)), Ry(t * 2 + i), S(0.35)),
                           [(0.5, 0.6, 1.0), (1.0, 0.85, 0.3), (0.8, 0.4, 1.0)][i % 3], 1.0))
    return out

def leo_block(t, extra=None):
    p = dict(larm=(1.45, 1.25), rarm=(1.45, -1.25), mouth='flat', brows='angry', eyes='open')
    p.update(extra or {})
    return character(M(T(*[LEO_SPOT[0], 0, LEO_SPOT[1]]), Ry(-math.pi / 2)), LEO, p, t)

def sign_ov():
    return (ui.label_tag('THIDROOM', bg=(122, 58, 208), fg=(255, 255, 255), size=64), 540, 420)

def door_cam():
    # identical framing at the start of shot 1 and end of the last shot, so the loop is seamless
    return dict(eye=(0.6, 6.4, 12.5), target=(11.4, 3.5, 2.0), fov=40)

def class_env_glow(t, k=1.0):
    e = class_env(t)
    e['lights'] = e.get('lights', []) + [((11.5, 1.0, 2.0), (0.7 * k, 0.35 * k, 1.1 * k), 9)]
    return e

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, skip=(2,), others=lambda k: dict(hyaw=0.8)) + door(t) + leo_block(t, dict(talk=0.7 if sg < 0.45 else 0.3))
    k = ease(max(0, (sg - 0.45) / 0.55))
    c0 = door_cam()
    c = dict(eye=tuple(lerp(a, b, k) for a, b in zip(c0['eye'], (5.5, 6.0, 8.5))), target=c0['target'], fov=lerp(40, 38, k))
    return dict(items=items, cam=c, env=class_env_glow(t), ov=[sign_ov()])

def s2(t, d, G):
    sg = t / d
    walk = min(1, t / (d * 0.5))
    hx = lerp(3.0, 8.6, ease(walk))
    items = classroom(t) + kids(t, skip=(2,), others=lambda k: dict(hyaw=0.8, mouth='shock' if sg > 0.3 else 'flat', eyes='wide')) + door(t)
    items += leo_block(t, dict(mouth='shock', eyes='wide'))
    items += character(M(T(hx, 0, 1.6), Ry(math.pi / 2)), HALE, dict(walk=t * 2.4 if walk < 1 else 0, mouth='grin', rarm=(1.3, -0.1) if walk >= 1 else (0.2, 0)), t)
    c = frame_cam([(hx, 0, 1.6), LEO_SPOT + (0,) if False else (LEO_SPOT[0], 0, LEO_SPOT[1])], (-0.25, 0.3, 1), fov=44, margin=1.25)
    ov = [C.choice_ov(t, d, "Mr Hale's going for the door. Do you...", 'Stop him', 'Let him open it', y=860)]
    return dict(items=items, cam=c, env=class_env_glow(t), ov=ov, cap_y=1720)

def s3(t, d, G):
    sg = t / d
    items = classroom(t) + door(t) + leo_block(t, dict(mouth='grin', eyes='happy'))
    items += character(M(T(8.6, 0, 1.6), Ry(math.pi / 2 + 0.6)), HALE, dict(mouth='flat', eyes='wide'), t)
    c = frame_cam([(8.6, 0, 1.6), (LEO_SPOT[0], 0, LEO_SPOT[1])], (-0.6, 0.3, 1), fov=44, margin=1.6)
    ov = [C.banner_ov(t, 'A', 'You stopped him'), (ui.label_tag('AURA  +1000', bg=(60, 160, 90), fg=(255, 255, 255), size=64), 540, 520, 1.0, pop(t, 0.3))]
    return dict(items=items, cam=c, env=class_env_glow(t), ov=ov)

def s4(t, d, G):
    sg = t / d
    open_k = ease(min(1, sg / 0.35))
    white = max(0, (sg - 0.45) / 0.2)
    items = classroom(t) + door(t, open_k=open_k) + character(M(T(10.6, 0, 1.0), Ry(math.pi / 2)), HALE, dict(rarm=(1.6, 0.2), mouth='shock', eyes='wide'), t)
    items += character(M(T(9.5, 0, 4.0), Ry(math.pi / 2 + 0.4)), LEO, dict(mouth='shock', eyes='wide', larm=(2.7, 0.3), rarm=(2.7, -0.3)), t)
    c = frame_cam([(10.6, 0, 1.0), (9.5, 0, 4.0)], (-1, 0.3, 0.45), fov=44, margin=1.3)
    ov = [C.banner_ov(t, 'B', 'You let him open it')]
    if sg > 0.62:
        ov.append((ui.stamp('WHAT WAS INSIDE? 👇'.replace(' 👇', '?').replace('??', '?'), bg=(122, 58, 208), size=86), 540, 600, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=c, env=class_env_glow(t, 1 + 3 * open_k), ov=ov, flash=min(1.0, white) * (1 if sg < 0.62 else max(0, 1 - (sg - 0.62) / 0.15)),
                flash_col=(0.85, 0.6, 1.0))

def s5(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, skip=(2,)) + door(t)
    items += character(M(T(1.2, 0, -8.2), Ry(0.15)), LEO, dict(mouth='grin', eyes='open', talk=0.7, rarm=(2.6, 0.2)), t)
    items += [box(M(T(0, 6.2, -10.45), S(9, 3.5, 0.05)), (0.98, 0.98, 1.0), 0.3, 0)]
    c = frame_cam([(1.2, 0, -8.2)], (0.1, 0.25, 1), fov=42, margin=1.7)
    ov = [(ui.stamp('BIGGEST NUMBER: PLECCATIVE 7', bg=(60, 90, 220), size=66), 540, 470, 1.0, pop(t, d * 0.25))] if sg > 0.25 else []
    if sg > 0.7: ov.append((ui.label_tag('(NOT TAKING QUESTIONS)', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 620))
    return dict(items=items, cam=c, env=class_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, skip=(2,), others=lambda k: dict(hyaw=0.8)) + door(t)
    walk = min(1, t / (d * 0.55))
    lx = lerp(8.0, LEO_SPOT[0], ease(walk))
    items += character(M(T(lx, 0, LEO_SPOT[1]), Ry(math.pi / 2 if walk < 1 else -math.pi / 2)), LEO,
                       dict(walk=t * 2.4 if walk < 1 else 0) if walk < 1 else dict(larm=(1.45, 1.25), rarm=(1.45, -1.25), mouth='flat', brows='angry', talk=0.5), t)
    # finish on exactly the opening frame of shot 1
    c0 = door_cam(); k = ease(sg)
    c = dict(eye=tuple(lerp(a, b, k) for a, b in zip((4.0, 7.0, 14.0), c0['eye'])), target=c0['target'], fov=lerp(44, 40, k))
    ov = [sign_ov()] if sg > 0.5 else [(ui.label_tag('MR HALE: MISSING', bg=(200, 40, 50), fg=(255, 255, 255), size=58), 540, 420)]
    return dict(items=items, cam=c, env=class_env_glow(t), ov=ov)

SHOTS = [
    dict(say="[drama] Don't open the thidroom. [n] Leo says it's where the pleccative numbers live.", fn=s1, music=0.8,
         sfx=lambda d, v: [(0.05, 'boom', 0.6)]),
    dict(say="[n] Mr Hale walks straight up to it. [q] Do you stop him, [up] or let him open it? [fast] Three, two, one.", fn=s2, music=0.6, pad=0.3,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)]),
    dict(say="[n] If you stopped him, [hype] plus a thousand aura.", fn=s3, music=0.9, pad=0.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (0.3, 'ding', 0.6)]),
    dict(say="[n] If you let him open it, [whisper] nobody knows what happened. [up] Comment what's inside.", fn=s4, music=0.4,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.2, 'riser', 0.6), (d * 0.45, 'boom', 1.0)]),
    dict(say="[n] Leo says the biggest number in the world is pleccative seven. [flat] He's not taking questions.", fn=s5, music=1.0,
         sfx=lambda d, v: [(d * 0.25, 'ding', 0.5)]),
    dict(say="[n] Mr Hale hasn't been seen since. [up] So, whatever you do,", fn=s6, music=0.9, pad=0.0),
]
