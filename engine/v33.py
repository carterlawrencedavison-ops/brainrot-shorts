"""Short 33 — You catch the Christmas elf moving at 3AM. YOU CHOOSE: pretend you're asleep, or make a deal?"""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v3 import lounge, lounge_env, MUM, DAD
from v19 import pop

OUTFILE = 'Short 33 - The Elf Deal.mp4'
HOOK = 'I CAUGHT OUR ELF MOVING AT 3AM'
HOOK_BG = (40, 140, 70)
MUSIC = 'xmas'; BPM = 108; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'happy'; SEED = 330; HANDHELD = True; GRADE = True
CAP_FIX = {'Three A M': '3 AM', 'three A M': '3 AM'}
HIGHLIGHT = ['elf', 'elf.', 'moves.', 'deal?', 'asleep,', 'watching.', 'partners', 'tinsel.', 'camera.', 'smiling.', 'a,', 'b,', 'roof.', 'biscuit.']

ELF = dict(skin=SKIN, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), stripe=WHITE, pants=hexc('2e8b3a'), hat=('santa', hexc('2e8b3a')), scale=0.42, seed=331)
YOU = dict(skin=SKIN, shirt=hexc('7aa6d9'), sleeve=hexc('7aa6d9'), pants=hexc('7aa6d9'), stripe=WHITE, hair=(hexc('d9a441'), 'spiky'), scale=0.85, seed=332)
MANTEL = (6.0, 6.45, -9.6)

def elf(t, pos, yaw=0.0, pose=None, sit=True):
    p = dict(mouth='smile', eyes='open')
    if sit: p.update(lleg=-1.5, rleg=-1.5, jump=-0.05)
    p.update(pose or {})
    return character(M(T(*pos), Ry(yaw)), ELF, p, t)

def night_env(t, lamp=0.0):
    e = lounge_env(t, warm=0.35)
    e.update(sun_col=(0.18, 0.19, 0.34), amb_sky=(0.24, 0.25, 0.42), amb_gnd=(0.09, 0.08, 0.12))
    e['lights'] = e['lights'] + ([((2, 5, 4), (0.9 * lamp, 0.8 * lamp, 0.55 * lamp), 10)] if lamp else [])
    return e

def mantel_cam(t, d, close=0.0):
    return cam_lerp(((3.2, 8.6, 1.5), (6.0, 7.4, -9.6)), ((4.6, 8.2, -3.8), (6.0, 7.6, -9.6)), close, (42, 38))

def where_card(day, place):
    return ui.label_tag(f'{day}: {place}', bg=(40, 140, 70), fg=(255, 255, 255), size=56)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    k = min(2, int(sg * 3.2))
    items = lounge(t)
    if k == 0:
        items += elf(t, MANTEL, 0.2)
        c = mantel_cam(t, d, 0.3)
    elif k == 1:
        items += [box(M(T(-3, 3.5, -9.9), S(3.4, 7, 1.8)), (0.9, 0.92, 0.95), 0, 0.15), box(M(T(-3, 3.5, -8.98), S(3.0, 6.4, 0.05)), (0.95, 0.97, 1.0), 0.7, 0),
                  box(M(T(-4.7, 3.5, -8.95), Ry(-1.7), T(0, 0, 1.5), S(0.15, 6.8, 3.2)), (0.85, 0.88, 0.92), 0, 0.15),
                  box(M(T(-3, 3.05, -8.3), S(3.0, 0.15, 1.4)), (0.8, 0.9, 1.0), 0.3, 0)]
        items += elf(t, (-3, 3.15, -8.2), 0.0, dict(mouth='grin', rarm=(1.5, -0.2), rprop=lambda h: [cyl(M(h, T(0, -0.3, 0.5), S(0.35, 0.5, 0.35)), (0.95, 0.85, 0.5))]))
        c = cam((-0.8, 5.6, -0.5), (-3, 4.2, -8.4), 40)
    else:
        items = snowy_garden(t) + elf(t, (0, 9.9, -11.2), 0.0, dict(larm=(2.6, 0.3), rarm=(2.6, -0.3), mouth='grin', eyes='happy'), sit=False)
        c = cam((2, 6, 6), (0, 9.5, -11), 44)
    ov = [(where_card(['MONDAY', 'TUESDAY', 'WEDNESDAY'][k], ['THE MANTELPIECE', 'IN THE FRIDGE', 'ON THE ROOF'][k]), 540, 560, 1.0, pop(t, k * d / 3.2))]
    e = env(WINTER_DAY) if k == 2 else lounge_env(t)
    return dict(items=items, cam=c, env=e, ov=ov)

def s2(t, d, G):
    sg = t / d
    turn = ease(max(0, min(1, (sg - 0.55) / 0.25)))
    items = lounge(t) + elf(t, MANTEL, 0.2 + turn * 0.9, dict(hyaw=turn * 0.6, eyes='open'))
    items += character(M(T(1, 0, 6), Ry(math.pi + 0.5)), YOU, dict(mouth='flat', eyes='wide', larm=(0.4, 0.2), rarm=(0.4, -0.2)), t)
    c = mantel_cam(t, d, ease(sg))
    ov = [(ui.label_tag('3:00 AM', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 420)]
    if sg > 0.65: ov.append((ui.stamp('HE MOVED', bg=(40, 140, 70), size=110), 540, 560, 1.0, pop(t, d * 0.65)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, vig=0.6, shake=0.015 if sg > 0.65 else 0)

def s3(t, d, G):
    items = lounge(t) + elf(t, MANTEL, 1.1, dict(hyaw=0.6, mouth='grin'))
    c = mantel_cam(t, d, 0.8)
    ov = [C.choice_ov(t, d, 'The elf just looked at you. Do you...', "Pretend you're asleep", 'Offer him a deal')]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, vig=0.6, cap_y=1720)

def s4(t, d, G):
    sg = t / d
    close = sg > 0.55
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(-0.5, 0.9, 1.2), Rz(math.pi / 2), Ry(0)), YOU, dict(eyes='closed' if not close else 'wide', mouth='flat' if not close else 'shock'), t)
    if close:
        items += elf(t, (-6.0, 1.0, 2.4), 0.6, dict(mouth='grin', eyes='open'), sit=False)
        c = cam((-2.2, 3.6, 8.0), (-5.0, 1.9, 1.8), 40)
    else:
        items += elf(t, MANTEL, 1.1)
        c = cam((-1.5, 4.2, 7.5), (-3.6, 1.6, 1.2), 42)
    ov = [C.banner_ov(t, 'A', "You pretended you were asleep")]
    if close: ov.append((ui.stamp('WATCHING.', bg=(20, 20, 30), fg=(255, 80, 80), size=110), 540, 520, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=night_env(t, lamp=0.7), ov=ov, vig=0.55)

def s5(t, d, G):
    sg = t / d
    shake = sg > 0.45
    items = lounge(t)
    items += [box(M(T(4.5, 1.6, -6.8), S(3.5, 3.2, 1.8)), hexc('7a5a3a'))]
    items += elf(t, (4.5, 3.2, -6.8), 0.5, dict(rarm=(1.5, -0.6) if shake else (0.4, 0), mouth='grin', eyes='happy' if shake else 'open'), sit=False)
    items += character(M(T(2.3, 0, -4.6), Ry(2.4)), YOU, dict(rarm=(1.5, 0.4), mouth='grin', eyes='happy',
                       rprop=(lambda h: [cyl(M(h, T(0, -0.25, 0.5), Rx(math.pi / 2), S(0.6, 0.1, 0.6)), hexc('d9a860'))]) if not shake else None), t)
    c = frame_cam([(4.5, 0, -6.8), (2.3, 0, -4.6)], (0.2, 0.3, 1), fov=40, margin=1.35, height=5.5)
    ov = [C.banner_ov(t, 'B', 'You offered him a deal')]
    if shake: ov.append((ui.stamp('BUSINESS PARTNERS', bg=(40, 140, 70), size=80), 540, 520, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=night_env(t, lamp=1.0), ov=ov)

def tinsel_car(t, k):
    out = car(0, 2, hexc('3a6ea5'), rot=0.3)
    cols = [(0.9, 0.2, 0.2), (0.2, 0.8, 0.3), (1, 0.85, 0.2), (0.85, 0.85, 0.95)]
    for i in range(int(k * 26)):
        a = i * 0.7
        out.append(box(M(T(0, 0, 2), Ry(0.3), T(1.9 * math.sin(a * 1.3), 0.6 + (i % 7) * 0.42, -3.6 + (i * 0.29) % 7.2), Rz(a), S(0.12, 0.12, 2.6)),
                       cols[i % 4], 0.5, 0))
    return out

def s6(t, d, G):
    sg = t / d
    k = min(2, int(sg * 3.3))
    if k == 0:
        items = lounge(t) + dining_table(0, 1, 5, 3)
        for i in range(6):
            items.append(cyl(M(T(-1.6 + i * 0.6, 3.2, 1), S(0.45, 0.12, 0.45)), hexc('c87a3a') if i > 3 else (0.95, 0.95, 0.95)))
        items += elf(t, (0.5, 3.15, 1.6), 0.3, dict(rarm=(2.4, -0.3), mouth='open', eyes='happy',
                     rprop=lambda h: [cyl(M(h, T(0, -0.2, 0.4), S(0.3, 0.1, 0.3)), hexc('c87a3a'))]))
        c = cam((2.5, 6, 8), (0.3, 3.6, 1.2), 38)
        e = lounge_env(t)
    elif k == 1:
        items = snowy_garden(t) + tinsel_car(t, min(1, (sg - 0.3) * 4)) + elf(t, (1.0, 2.7, 2.6), -0.2, dict(larm=(2.6, 0.3), rarm=(2.6, -0.3), mouth='grin'), sit=False)
        c = frame_cam([(-1.2, 0, -2), (1.2, 0, 6)], (0.7, 0.5, 1), fov=46, margin=1.25, height=4)
        e = env(WINTER_DAY)
    else:
        x = -4 + ((t * 2.5) % 8)
        items = lounge(t) + [cyl(M(T(x, 0.25, 3), S(1.4, 0.35, 1.4)), (0.15, 0.15, 0.18)), cyl(M(T(x, 0.45, 3), S(0.3, 0.06, 0.3)), (0.3, 1.0, 0.4), 1.0)]
        items += elf(t, (x, 0.45, 3), math.pi / 2, dict(larm=(2.8, 0.3), rarm=(2.8, -0.3), mouth='grin', eyes='happy'), sit=False)
        c = cam((0, 4.5, 11), (0, 1.2, 3), 42)
        e = lounge_env(t)
    labs = ['MONDAY: ATE ALL THE MINCE PIES', 'TUESDAY: TINSELLED DAD\'S CAR', 'WEDNESDAY: RIDING THE ROBOT HOOVER']
    ov = [(ui.label_tag(labs[k], bg=(40, 140, 70), fg=(255, 255, 255), size=48), 540, 420, 1.0, pop(t, k * d / 3.3))]
    return dict(items=items, cam=c, env=e, ov=ov)

def s7(t, d, G):
    sg = t / d
    items = lounge(t) + [box(M(T(-6, 7.5, -10.3), S(0.8, 0.6, 0.6)), (0.12, 0.12, 0.14)), ball(M(T(-6, 7.5, -9.9), S(0.3)), (0.9, 0.1, 0.1), 1.0 if int(t * 2) % 2 else 0.2)]
    items += character(M(T(-4.5, 0, -7.6), Ry(-0.6)), MUM, dict(mouth='flat', brows='angry', eyes='open', larm=(2.6, 0.5), rarm=(0.3, 0)), t)
    c = frame_cam([(-4.5, 0, -7.6), (-6, 0, -10)], (0.5, 0.25, 1), fov=42, margin=1.3, height=7.5)
    ov = [(ui.stamp('MUM SET UP A CAMERA', bg=(200, 40, 50), size=80), 540, 470, 1.0, pop(t, d * 0.4))] if sg > 0.4 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = snowy_garden(t) + tinsel_car(t, 0.6 + 0.4 * sg)
    items += character(M(T(-3.2, 0, 3.5), Ry(1.2)), YOU, dict(walk=t * 2, rarm=(1.8, -0.2), larm=(1.8, 0.2), mouth='grin', eyes='happy',
                       rprop=lambda h: [box(M(h, T(0, -0.3, 0.5), S(0.15, 0.15, 1.6)), (1, 0.85, 0.2), 0.6)]), t)
    c = frame_cam([(-1.2, 0, -2), (1.2, 0, 6), (-3.2, 0, 3.5)], (0.5, 0.5, 1), fov=46, margin=1.2, height=5)
    ov = [(ui.label_tag('CAM 1 · 03:07 AM', bg=(20, 20, 30), fg=(255, 255, 255), size=52), 540, 300)]
    if sg > 0.6: ov.append((ui.stamp('CAUGHT', bg=(200, 40, 50), size=110), 540, 520, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=env(NIGHT, lights=[((0, 8, 6), (0.9, 0.9, 1.1), 16)]), ov=ov, vhs=0.6, vig=0.5)

def s9(t, d, G):
    sg = t / d
    items = lounge(t) + elf(t, MANTEL, 0.4, dict(mouth='grin', eyes='happy'))
    c = mantel_cam(t, d, lerp(0.3, 1.0, ease(sg)))
    return dict(items=items, cam=c, env=lounge_env(t), vig=0.5)

def s10(t, d, G):
    items = lounge(t) + elf(t, MANTEL, 0.4, dict(mouth='grin'))
    c = mantel_cam(t, d, 0.4)
    ov = [(C.choice_card('Pretend to sleep or make a deal? Comment below', "Pretend you're asleep", 'Make a deal', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] Every December, our elf moves at night. [up] Monday, the mantelpiece. Tuesday, in the fridge. [q] Wednesday? [flat] On the roof.", fn=s1,
         sfx=lambda d, v: [(k * d / 3.2, 'pop', 0.5) for k in range(3)]),
    dict(say="[n] So you stay up to catch him. [whisper] Three A M. [n] Total silence. [flat] You've had four hot chocolates to stay awake. [drama] Then he moves.", fn=s2, music=0.0, pad=0.4,
         sfx=lambda d, v: [(d * 0.65, 'boom', 0.8)]),
    dict(say="[q] So, do you pretend you're asleep, [up] or offer him a deal? [n] Choose wisely. [fast] Three, two, one.", fn=s3, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)]),
    dict(say="[n] If you picked A, [flat] you shut your eyes really tight. [n] When you open them, [drama] he's right next to your face. [whisper] Watching.", fn=s4,
         music=0.0, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.55, 'boom', 0.9)]),
    dict(say="[n] If you picked B, [up] you offer him a biscuit. [hype] He shakes your hand. [n] You're business partners now. [flat] He drives a hard bargain. Three biscuits a day.", fn=s5, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.45, 'ding', 0.7)]),
    dict(say="[n] Every night, you plan his moves together. [fast] He eats all the mince pies. [up] He wraps Dad's car in tinsel. [hype] He rides the robot hoover.", fn=s6,
         music=1.2, sfx=lambda d, v: [(k * d / 3.3, 'whoosh', 0.4) for k in range(3)]),
    dict(say="[n] But Mum's getting suspicious. [up] So she sets up a camera. [n] She's watched a lot of crime documentaries.", fn=s7, music=0.4,
         sfx=lambda d, v: [(d * 0.4, 'boom', 0.6)]),
    dict(say="[n] The footage shows you, in your pyjamas, at three A M, [flat] wrapping a car in tinsel. [drama] Alone.", fn=s8, music=0.3,
         sfx=lambda d, v: [(d * 0.6, 'boom', 0.8)]),
    dict(say="[n] And the elf? [up] Right back on the shelf. [flat] He gets all the credit. [whisper] Smiling.", fn=s9, music=0.2, pad=0.6),
    dict(say="[q] Pretend you're asleep, or make a deal? [n] Comment A or B. [flat] The elf is watching.", fn=s10, pad=1.8, music=1.0),
]
