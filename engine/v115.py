"""Short 115 — Our cat waiting for the turkey (waiting-for-fries cat trend). 7 hours in front of the oven. YOU CHOOSE: give him a bit or make him wait. ~45s. Manual batch 2026-12-20, original voice."""
import math, random
from common import *
from lib2 import *
from lib4 import turkey
import ui, choices as C
from v3 import kitchen, lounge_env, MUM, DAD, NAN
from v8 import chair
from v17 import pop
from v104 import cat

OUTFILE = 'Short 115 - Our Cat Waiting for the Turkey.mp4'
HOOK = 'OUR CAT WAITING FOR THE TURKEY'
HOOK_BG = (160, 90, 30)
MUSIC = 'xmas'; BPM = 96; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1150; HANDHELD = True; GRADE = True
CAP_FIX = {'seven a.m.': '7am', 'Nine a.m.': '9am', 'Eleven.': '11.', 'Two o\'clock.': '2 o\'clock.', 'seven hours': '7 hours'}
HIGHLIGHT = ['cat', 'turkey', 'oven', 'blinking', 'dad', 'nan', 'chair', 'boxing']

OVEN = (-4.0, -6.9)
CAT = (-4.0, -3.4)
def oven(t, glow=1.0):
    x, z = OVEN
    return [box(M(T(x, 1.8, z + 0.02), S(3.4, 3.2, 0.1)), (0.15, 0.15, 0.17), 0.1, 0.05),
            box(M(T(x, 1.6, z + 0.1), S(2.4, 1.6, 0.05)), (1.0, 0.55, 0.15), 0.9 * glow, 0),
            box(M(T(x, 3.0, z + 0.14), S(2.6, 0.18, 0.12)), (0.7, 0.7, 0.74), 0.3, 0.02)]

def kroom(t):
    items = room(floor=hexc('d9d4c8'), wall=hexc('f0e2b6'), wall2=hexc('e6d6a6'), w=24, d=20, h=12)
    items += [box(M(T(0, 1.8, -8.5), S(20, 3.6, 3)), hexc('7aa5c9'), 0, 0.15),
              box(M(T(0, 3.7, -8.5), S(20.4, 0.25, 3.2)), hexc('efefef')),
              box(M(T(0, 7.6, -9.6), S(20, 3, 0.8)), hexc('7aa5c9'), 0, 0.15)]
    return items

def kit(t):
    return kroom(t) + oven(t)

def kenv(t):
    return env(INDOOR, sun_dir=(0.3, -1, -0.4), sun_col=(0.85, 0.82, 0.75), amb_sky=(0.55, 0.55, 0.55), amb_gnd=(0.3, 0.28, 0.24),
               lights=[((OVEN[0], 2, OVEN[1] + 1.5), (1.4, 0.7, 0.25), 8)], shadow_center=(0, 2, -2), shadow_size=20)

def the_cat(t, mood='wide', pos=CAT, yaw=math.pi, s=0.85, **k):
    return cat(M(T(pos[0], 0, pos[1]), Ry(yaw), S(s)), t, mood, **k)

def clock_tag(txt):
    return (ui.stamp(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=92), 540, 470)

def wide_cam(t, d):
    return cam_lerp(((6.5, 7.6, 8.5), (-2.6, 2.6, -4.6)), ((6.0, 7.3, 7.6), (-2.6, 2.7, -4.6)), t / d, (50, 48))

def cat_face(t, d, k=0.0):
    x, z = CAT
    return cam_lerp(((x + 1.2, 3.6, z - 3.3), (x, 2.4, z)), ((x + 1.0, 3.5, z - 3.1), (x, 2.5, z)), k, (66, 62))

def s1(t, d, G):
    sg = t / d
    items = kit(t) + character(M(T(-1.2, 0, -4.8), Ry(-2.4)), MUM, dict(mouth='smile', larm=(0.9, 0.2), rarm=(0.9, 0.2)), t)
    if sg > 0.55:
        items += the_cat(t, 'wide')
    ov = [clock_tag('7:00 AM')]
    return dict(items=items, cam=wide_cam(t, d), env=kenv(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    caps = G['seg']['caps'] if G.get('seg') else []
    t11 = next((c0 for c0, c1, c in caps if '11' in c), d * 0.4)
    items = kit(t) + the_cat(t, 'wide', look=(0, 0), tail=0.4)
    ov = [clock_tag('9:00 AM' if t < t11 - 0.1 else '11:00 AM')]
    if sg > 0.7: ov.append((ui.label_tag('BLINKS: 0', bg=(255, 255, 255), size=58), 540, 610))
    return dict(items=items, cam=cat_face(t, d, sg), env=kenv(t), ov=ov, cap_y=1640)

def s3(t, d, G):
    sg = t / d
    push = max(0, (sg - 0.55) / 0.45)
    if push == 0:
        dad = character(M(T(CAT[0] + 2.6, 0, CAT[1] + 0.4), Ry(-math.pi / 2)), DAD, dict(lean=0.5, larm=(1.4, 0.2), rarm=(1.4, 0.2), mouth='flat'), t)
    else:
        k = eout(min(1, push * 1.6))
        dad = character(M(T(CAT[0] + 2.6 + 6 * k, 0.6 * math.sin(k * math.pi), CAT[1] + 0.4 + 2 * k), Ry(-math.pi / 2), Rz(-0.6 * k)), DAD,
                        dict(mouth='shock', eyes='wide', larm=(2.8, 0.4), rarm=(2.8, 0.4)), t)
    items = kit(t) + the_cat(t, 'wide' if push == 0 else 'shock', paw=min(1, push * 3) if push < 0.5 else 0.0) + dad
    ov = [(ui.stamp('THE CAT MOVED DAD', bg=(200, 35, 45), size=86), 540, 470, 1.0, pop(t, d * 0.6))] if sg > 0.6 else []
    c = cam_lerp(((4.0, 6.5, 9.5), (CAT[0] + 2.0, 2.8, CAT[1])), ((4.5, 6.6, 10.5), (CAT[0] + 3.0, 2.8, CAT[1])), sg, (46, 46))
    return dict(items=items, cam=c, env=kenv(t), ov=ov, shake=0.02 if 0.55 < sg < 0.7 else 0)

def s4(t, d, G):
    sg = t / d
    up = sg > 0.45
    items = kit(t) + character(M(T(1.2, 0, -1.0), Ry(-2.2)), MUM, dict(mouth='grin', larm=(1.3, 0.1), rarm=(1.3, 0.1),
                                rprop=lambda h: turkey(M(h, T(-0.4, -0.3, 0.9), S(0.45)))), t)
    yaw = math.pi if not up else math.pi + 0.9
    items += cat(M(T(CAT[0], 0.0, CAT[1]), Ry(yaw), S(0.85 * (1.0 if not up else 1.12))), t, 'wide' if not up else 'happy', paw=1.0 if up else 0, hp=-0.2 if up else 0)
    ov = [clock_tag('2:00 PM')]
    if up: ov.append((ui.stamp('HE STOOD UP', bg=(160, 90, 30), size=88), 540, 610, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=wide_cam(t, d), env=kenv(t), ov=ov)

def s5(t, d, G):
    items = kit(t) + cat(M(T(-2.2, 0, 0.4), Ry(math.pi / 2), S(0.85)), t, 'wide', look=(1, 0.6), paw=0.6 + 0.2 * math.sin(t * 6))
    items += character(M(T(1.4, 0, 0.3), Ry(-math.pi / 2)), MUM, dict(mouth='flat', larm=(1.3, 0.1), rarm=(1.3, 0.1), rprop=lambda h: turkey(M(h, T(-0.4, -0.3, 0.9), S(0.45)))), t)
    c = cam_lerp(((-0.4, 6.2, 13.5), (-0.4, 3.2, 0.3)), ((-0.4, 6.0, 12.6), (-0.4, 3.3, 0.3)), t / d, (50, 48))
    ov = [C.choice_ov(t, d, 'The cat waited 7 hours. Do you...', 'Give him a bit', 'Make him wait')]
    return dict(items=items, cam=c, env=kenv(t), ov=ov, cap_y=1720)

def s6(t, d, G):
    sg = t / d
    if sg < 0.45:
        items = kit(t) + cat(M(T(-2.2, 0, 0.4), Ry(math.pi / 2), S(0.85)), t, 'happy', talk=1.0)
        items += [box(M(T(-1.0, 2.0 + 0.2 * math.sin(t * 9), 0.9), S(0.6, 0.3, 0.4)), hexc('e8d2b0'), 0.05, 0.1)]
        c = cam_lerp(((0.2, 5.6, 11.0), (-1.6, 2.8, 0.4)), ((0.0, 5.4, 10.2), (-1.6, 2.9, 0.4)), sg, (48, 46))
    else:
        items = kit(t) + the_cat(t, 'wide')
        c = cat_face(t, d, 0.5)
    ov = [C.banner_ov(t, 'A', 'You gave him a bit')]
    if sg > 0.55: ov.append((ui.label_tag('BACK AT THE OVEN', bg=(255, 255, 255), size=56), 540, 620))
    return dict(items=items, cam=c, env=kenv(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    items = kroom(t) + dining_table(1.0, 1.8, 8, 4)
    items += chair(-1.0, 4.6, math.pi) + chair(3.0, 4.6, math.pi)
    items += cat(M(T(-1.0, 1.55, 4.5), Ry(math.pi), S(0.7)), t, 'happy')
    items += character(M(T(2.4, 0, 5.4), Ry(math.pi - 0.3)), NAN, dict(mouth='flat', eyes='tired', larm=(1.3, 0.1), rarm=(1.3, 0.1),
                         rprop=lambda h: [cyl(M(h, T(-0.3, -0.25, 0.8), S(1.4, 0.08, 1.4)), WHITE)]), t)
    c = cam_lerp(((0.6, 7.8, -6.4), (0.6, 3.4, 4.6)), ((0.6, 7.6, -6.0), (0.6, 3.5, 4.6)), sg, (54, 52))
    ov = [C.banner_ov(t, 'B', 'You made him wait')]
    if sg > 0.5: ov.append((ui.label_tag("CAT: IN NAN'S CHAIR", bg=(255, 255, 255), size=56), 540, 620))
    return dict(items=items, cam=c, env=kenv(t), ov=ov)

def s8(t, d, G):
    items = kit(t) + the_cat(t, 'wide')
    ov = [(ui.label_tag("YOUR PET'S NAME + WHAT THEY'D STEAL", bg=(20, 20, 30), fg=(255, 210, 60), size=48), 540, 520)]
    return dict(items=items, cam=wide_cam(t, d), env=kenv(t), ov=ov)

SHOTS = [
    dict(say="[n] Christmas morning, seven a.m. [up] Mum puts the turkey in the oven. [n] The cat sits down in front of it.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Nine a.m. Still there. [n] Eleven. Still there. [flat] He's stopped blinking.", fn=s2, music=0.6),
    dict(say="[n] Dad tries to move him. [drama] The cat moves Dad.", fn=s3, pad=0.6, sfx=lambda d, v: [(d * 0.58, 'thud', 0.8)]),
    dict(say="[n] Two o'clock. The turkey comes out. [hype] The cat stands up. First time in seven hours.", fn=s4, music=1.1, sfx=lambda d, v: [(d * 0.45, 'boom', 0.6)]),
    dict(say="[q] Do you give him a bit, or make him wait? [n] Three, two, one.", fn=s5, pad=0.6, sfx=[(0, 'pop', 0.5)]),
    dict(say="[n] A, you give him a bit. [up] He eats it, [flat] and goes straight back to the oven. For the next one.", fn=s6),
    dict(say="[n] B, you make him wait. [drama] He sits in Nan's chair. [n] Nan eats standing up. Until Boxing Day.", fn=s7),
    dict(say="[n] Comment your pet's name, [up] and what they'd steal at Christmas.", fn=s8, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
