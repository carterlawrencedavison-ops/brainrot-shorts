"""Short 117 — Dad hid the Christmas presents so well that he can't find them. YOU CHOOSE: tell the truth or wrap whatever's in the house. Found in July, in the oven. ~47s. Manual batch 2026-12-20, original voice."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, DAD, SIS, NAN
from v21 import THEO, GRANDAD
from v17 import pop
from v96 import wbin, terrace
from v106 import loft

OUTFILE = 'Short 117 - Dad Hid the Presents Too Well.mp4'
HOOK = 'DAD HID THE PRESENTS TOO WELL'
HOOK_BG = (40, 110, 60)
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1170; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['presents', 'dad', 'loft', 'shed', 'coat', 'bins', 'toaster', 'oven', 'july']

def kids(t, p=None, x0=2.4):
    q = dict(mouth='flat', eyes='open'); q.update(p or {})
    return character(M(T(x0, 0, 2.2), Ry(-0.5)), SIS, q, t) + character(M(T(x0 + 2.4, 0, 1.6), Ry(-0.6)), THEO, q, t)

def dad(t, p=None, pos=(-1.8, 1.0), yaw=0.5):
    q = dict(mouth='grin', eyes='open'); q.update(p or {})
    return character(M(T(pos[0], 0, pos[1]), Ry(yaw)), DAD, q, t)

def room_cam(t, d):
    return cam_lerp(((1.8, 7.6, 18.5), (1.2, 3.8, 1.6)), ((1.6, 7.4, 17.2), (1.2, 3.9, 1.6)), t / d, (50, 48))

def dad_close(t, d, pos=(-1.8, 1.0)):
    return cam_lerp(((pos[0] + 1.6, 6.0, pos[1] + 7.5), (pos[0], 5.0, pos[1])), ((pos[0] + 1.3, 5.9, pos[1] + 6.6), (pos[0], 5.1, pos[1])), t / d, (40, 38))

def s1(t, d, G):
    sg = t / d
    items = lounge(t) + kids(t, dict(mouth='flat', eyes='open')) + dad(t, dict(mouth='grin', larm=(1.6, 0.6), rarm=(1.6, 0.6), talk=0.7 if sg > 0.35 else 0))
    ov = [(ui.label_tag('EVERY YEAR WE FIND THEM', bg=(255, 255, 255), size=54), 540, 470)]
    if sg > 0.55: ov.append((ui.stamp('"NOBODY WILL EVER FIND THEM"', bg=(40, 110, 60), size=62), 540, 600, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=room_cam(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    blank = sg > 0.55
    items = lounge(t) + kids(t, dict(mouth='open', talk=0.6 if sg < 0.5 else 0)) + dad(t, dict(mouth='flat' if blank else 'grin', eyes='wide' if blank else 'open', sweat=blank))
    ov = [(ui.label_tag('CHRISTMAS EVE', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 470)]
    if blank: ov.append((ui.stamp("DAD DOESN'T KNOW", bg=(200, 35, 45), size=86), 540, 600, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=dad_close(t, d), env=lounge_env(t), ov=ov, cap_y=1640)

def shed(t):
    items = snowy_garden(t)
    items += [box(M(T(0, 3.2, -2.5), S(8, 6.4, 6)), hexc('7a5a3a'), 0, 0.05), box(M(T(0, 6.6, -2.5), S(8.8, 0.5, 6.8)), WHITE, 0, 0.05),
              box(M(T(0, 2.4, 0.55), S(2.4, 4.8, 0.15)), (0.12, 0.1, 0.08))]
    return items

def s3(t, d, G):
    sg = t / d
    caps = G['seg']['caps'] if G.get('seg') else []
    tshed = next((c0 for c0, c1, c in caps if 'shed' in c.lower()), d / 3)
    tcoat = next((c0 for c0, c1, c in caps if 'grandad' in c.lower()), 2 * d / 3)
    if t < tshed - 0.1:
        items = loft(t) + character(M(T(0, 0, 0.6)), DAD, dict(mouth='flat', eyes='wide', hyaw=0.8 * math.sin(t * 3), larm=(1.2, 0.4), rarm=(1.2, 0.4)), t)
        c = frame_cam([(-2.0, 0, 0.6), (2.0, 0, 0.6)], (0, 0.08, 1), fov=40, margin=1.06, height=8)
        e = env(INDOOR, sun_col=(0.6, 0.5, 0.38), amb_sky=(0.46, 0.4, 0.36), lights=[((0, 8, 2), (1.2, 0.9, 0.5), 18)], shadow_center=(0, 2, 0), shadow_size=20)
        ov = [(ui.label_tag('THE LOFT: NOTHING', bg=(255, 255, 255), size=58), 540, 470)]
    elif t < tcoat - 0.1:
        items = shed(t) + character(M(T(1.8, 0, 2.6), Ry(-0.4)), DAD, dict(mouth='flat', eyes='wide', larm=(2.6, 0.4), rarm=(2.6, 0.4)), t)
        c = cam_lerp(((4.5, 6.5, 15.0), (0.5, 3.6, 0.0)), ((4.0, 6.3, 14.0), (0.5, 3.6, 0.0)), sg, (46, 44))
        e = env(DAY, shadow_center=(0, 2, 0), shadow_size=24)
        ov = [(ui.label_tag('THE SHED: NOTHING', bg=(255, 255, 255), size=58), 540, 470)]
    else:
        coat = dict(GRANDAD, jacket=hexc('3a4a6a'))
        items = lounge(t) + character(M(T(0, 0, 1.0)), coat, dict(mouth='flat', eyes='open', larm=(1.6, 1.0), rarm=(1.6, 1.0)), t)
        items += character(M(T(2.6, 0, 2.6), Ry(-0.8)), DAD, dict(mouth='flat', eyes='wide'), t)
        c = cam_lerp(((1.6, 6.2, 10.5), (0.6, 4.4, 1.0)), ((1.4, 6.0, 9.6), (0.6, 4.5, 1.0)), sg, (44, 42))
        e = lounge_env(t)
        ov = [(ui.label_tag("GRANDAD'S COAT (WEIRD)", bg=(255, 255, 255), size=56), 540, 470)]
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1600)

def s4(t, d, G):
    sg = t / d
    items = terrace(t, 2) + snow(t, (0, 0, 0), 60, 22)
    items += wbin(M(T(0.0, 0, 3.0), Ry(0.2)), hexc('3a5a8a'), 1.0, lid=0.9)
    items += character(M(T(0.0, 1.2 + 0.25 * abs(math.sin(t * 4)), 2.0), Ry(math.pi), Rx(-0.9)), DAD, dict(larm=(2.9, 0.4), rarm=(2.9, 0.4)), t)
    items += [box(M(T(-2.0 + i * 0.9, 0.2, 4.4 + 0.3 * (i % 2)), Ry(i), S(0.7, 0.3, 0.5)), hexc('4a4a50'), 0, 0.1) for i in range(5)]
    c = cam_lerp(((6.0, 8.5, 19.0), (0.0, 3.0, 2.5)), ((5.5, 8.2, 18.0), (0.0, 3.0, 2.5)), sg, (46, 44))
    e = env(NIGHT, lights=[((0, 8, 6), (1.0, 0.8, 0.5), 22)], shadow_center=(0, 2, 2), shadow_size=24)
    ov = [(ui.label_tag('MIDNIGHT. IN THE BINS.', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 470)]
    return dict(items=items, cam=c, env=e, ov=ov)

def s5(t, d, G):
    items = lounge(t) + kids(t, dict(mouth='grin', eyes='happy')) + dad(t, dict(mouth='flat', eyes='wide', sweat=True))
    ov = [C.choice_ov(t, d, 'No presents on Christmas Eve. Do you...', 'Tell them the truth', 'Wrap the house')]
    return dict(items=items, cam=room_cam(t, d), env=lounge_env(t), ov=ov, cap_y=1720)

def s6(t, d, G):
    sg = t / d
    happy = sg > 0.4
    items = lounge(t) + kids(t, dict(mouth='grin' if happy else 'flat', eyes='happy' if happy else 'open', larm=(2.6, 0.4) if happy else (0.3, 0.1), rarm=(2.6, 0.4) if happy else (0.3, 0.1))) + \
            dad(t, dict(mouth='open', talk=0.7 if not happy else 0))
    ov = [C.banner_ov(t, 'A', 'You told the truth')]
    if sg > 0.6: ov.append((ui.label_tag('THEY WANTED MONEY ANYWAY', bg=(255, 255, 255), size=52), 540, 620))
    return dict(items=items, cam=room_cam(t, d), env=lounge_env(t), ov=ov)

def wrapped(m, w, h, dpt, col):
    return [box(M(m, T(0, h / 2, 0), S(w, h, dpt)), col, 0.05, 0.08), box(M(m, T(0, h / 2, 0), S(w * 0.18, h * 1.02, dpt * 1.02)), hexc('e0b020'), 0.1, 0),
            box(M(m, T(0, h / 2, 0), S(w * 1.02, h * 1.02, dpt * 0.18)), hexc('e0b020'), 0.1, 0)]

def s7(t, d, G):
    sg = t / d
    caps = G['seg']['caps'] if G.get('seg') else []
    tn = next((c0 for c0, c1, c in caps if 'nan' in c.lower()), d * 0.5)
    tg = next((c0 for c0, c1, c in caps if 'grandad' in c.lower()), d * 0.75)
    items = lounge(t)
    if t < tn - 0.1:
        items += character(M(T(0, 0, 1.0)), THEO, dict(mouth='flat', eyes='open', larm=(1.3, 0.1), rarm=(1.3, 0.1),
                           rprop=lambda h: [box(M(h, T(-0.6, -0.3, 0.8), S(1.4, 0.9, 0.8)), (0.75, 0.75, 0.78), 0.3, 0.1),
                                            box(M(h, T(-0.95, 0.2, 0.8), S(0.3, 0.1, 0.5)), (0.1, 0.1, 0.12))]), t)
        lab = 'THEO: A TOASTER'
    elif t < tg - 0.1:
        items += character(M(T(0, 0, 1.0)), NAN, dict(mouth='grin', eyes='happy', rarm=(1.4, -0.1), rprop=lambda h: [box(M(h, T(0, -0.3, 0.4), S(0.35, 0.9, 0.15)), (0.12, 0.12, 0.14), 0.1, 0.05)]), t)
        lab = 'NAN: THE REMOTE'
    else:
        items += character(M(T(0, 0, 1.0)), dict(GRANDAD, jacket=hexc('3a4a6a')), dict(mouth='flat', eyes='tired', larm=(0.6, 0.3), rarm=(0.6, 0.3)), t)
        lab = 'GRANDAD: HIS OWN COAT'
    items += wrapped(M(T(-3.0, 0, 2.5), Ry(0.3)), 1.6, 1.4, 1.4, hexc('c8283a')) + wrapped(M(T(3.2, 0, 2.8), Ry(-0.2)), 2.4, 1.0, 1.6, hexc('2e8b3a'))
    c = cam_lerp(((1.2, 6.0, 10.5), (0.0, 4.2, 1.0)), ((1.0, 5.9, 9.6), (0.0, 4.3, 1.0)), sg, (44, 42))
    ov = [C.banner_ov(t, 'B', 'You wrapped the house'), (ui.label_tag(lab, bg=(255, 255, 255), size=56), 540, 620)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s8(t, d, G):
    sg = t / d
    open_ = min(1, sg * 3)
    items = room(floor=hexc('d9d4c8'), wall=hexc('f0e2b6'), wall2=hexc('e6d6a6'), w=24, d=20, h=12)
    items += [box(M(T(0, 1.8, -8.5), S(20, 3.6, 3)), hexc('7aa5c9'), 0, 0.15), box(M(T(0, 3.7, -8.5), S(20.4, 0.25, 3.2)), hexc('efefef'))]
    items += [box(M(T(0, 1.8, -6.95), S(3.4, 3.2, 0.1)), (0.15, 0.15, 0.17), 0.1, 0.05)]
    items += [box(M(T(0, 0.3, -6.9), Rx(-1.4 * open_), T(0, 1.5, 0), S(3.0, 3.0, 0.15)), (0.2, 0.2, 0.22), 0.1, 0.05)]
    k = eout(min(1, max(0, (sg - 0.2) * 3)))
    items += wrapped(M(T(-0.6, 0, -6.2 + 1.2 * k), Ry(0.3)), 1.2, 1.0, 1.1, hexc('c8283a')) + wrapped(M(T(0.8, 0, -6.0 + 1.6 * k), Ry(-0.4)), 1.0, 1.3, 1.0, hexc('3a6ea5'))
    items += wrapped(M(T(0.1, 0, -5.8 + 2.2 * k), Ry(0.1)), 1.4, 0.8, 1.2, hexc('2e8b3a'))
    items += character(M(T(-3.4, 0, -3.6), Ry(2.5)), DAD, dict(mouth='shock', eyes='wide', larm=(1.4, 0.6), rarm=(1.4, 0.6)), t)
    c = cam_lerp(((4.0, 6.4, 5.0), (-0.8, 2.8, -5.8)), ((3.6, 6.2, 4.2), (-0.8, 2.9, -5.8)), sg, (50, 48))
    ov = [(ui.stamp('JULY', bg=(240, 160, 30), size=110), 540, 470, 1.0, pop(t, 0.2))]
    if sg > 0.5: ov.append((ui.label_tag('WHERE DO YOUR PARENTS HIDE THEM?', bg=(20, 20, 30), fg=(255, 210, 60), size=48), 540, 610))
    e = env(INDOOR, sun_dir=(0.3, -1, -0.4), sun_col=(0.85, 0.82, 0.75), amb_sky=(0.55, 0.55, 0.55), amb_gnd=(0.3, 0.28, 0.24), shadow_center=(0, 2, -2), shadow_size=20)
    return dict(items=items, cam=c, env=e, ov=ov)

SHOTS = [
    dict(say="[n] Every year, we find the presents. [up] So this year, Dad says, I've hidden them where nobody will ever find them.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Christmas Eve. [q] Dad, where are the presents? [flat] Dad doesn't know.", fn=s2, music=0.4, sfx=lambda d, v: [(d * 0.55, 'boom', 0.6)]),
    dict(say="[n] We check the loft. Nothing. [n] The shed. Nothing. [flat] Grandad's coat. Which was weird.", fn=s3),
    dict(say="[n] Now Dad's checking the bins. [drama] In the snow. At midnight.", fn=s4, music=0.6),
    dict(say="[q] Do you tell the kids the truth, or wrap whatever's in the house? [n] Three, two, one.", fn=s5, pad=0.6, sfx=[(0, 'pop', 0.5)]),
    dict(say="[n] A, the truth. [flat] They're fine. [up] They wanted money anyway.", fn=s6, sfx=lambda d, v: [(d * 0.45, 'cash', 0.6)]),
    dict(say="[n] B, you wrap the house. [up] Theo gets a toaster. [n] Nan gets the remote. [flat] Grandad gets his own coat.", fn=s7),
    dict(say="[n] We found the presents in July. [flat] In the oven. [n] Comment where your parents hide them.", fn=s8, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
