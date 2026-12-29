"""Short 208 — New Year's resolutions speedrun (seasonal: resolutions broken by 00:05, with a speedrun timer).
Dad: no more crisps (broken at 12:01). Mum: less phone (12:02, she was timing Dad). Nan: join a gym (she did, she lives there now).
YOU CHOOSE your resolution: A wake up early (you wake at five, so does everyone else, because of you) / B be nice to your brother
(he doesn't trust it, he's locked himself in the bathroom). Grandad's resolution: no resolutions, forty years, never broken one.
~33s, original voice. Chat batch 2026-12-29 for 30 Dec. Reusable: timer_img(txt, split) speedrun timer, phone(h), pj styles."""
import math, random
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, DAD, MUM, NAN
from v21 import THEO, GRANDAD
from v17 import pop
from v106 import crisps
from v185 import kit, kenv
from v187 import bathroom
from v180 import clock_img
from v204 import treadmill
from v192 import KID, DADH, MUMH, NANH, GDH, nye_room, night_env, fam, fcam, wide_cam, cap

OUTFILE = 'Short 208 - New Years Resolution Speedrun.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 145; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2080; HANDHELD = True; GRADE = True
CAP_FIX = {'twelve oh one.': '12:01.', 'Twelve oh two.': '12:02.', 'five.': '5.', 'Forty years.': '40 years.', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['speedran', 'crisps.', '12:01.', 'phone.', '12:02.', 'gym.', 'now.', 'early.', 'brother.', 'bathroom.', 'resolutions.']

def timer_img(txt, split=None, col=(80, 255, 120)):
    W, H = 600, 200 if split else 130
    im = Image.new('RGBA', (W, H), (10, 10, 16, 230)); dr = ImageDraw.Draw(im)
    dr.text((W // 2, 66), txt, font=ui.font(96), fill=col, anchor='mm')
    if split: dr.text((W // 2, 160), split, font=ui.font(44), fill=(255, 255, 255), anchor='mm')
    return im

def phone(h):
    return [box(M(h, T(0, 0.1, 0.55), Rx(-0.6), S(0.55, 0.95, 0.1)), (0.08, 0.08, 0.1), 0.4, 0.04), box(M(h, T(0, 0.12, 0.61), Rx(-0.6), S(0.46, 0.82, 0.02)), (0.4, 0.7, 1.0), 1.0, 0)]

PJ = dict(shirt=hexc('7a8ad0'), sleeve=hexc('7a8ad0'), pants=hexc('7a8ad0'), stripe=WHITE)

def s1(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + fam(t, others=lambda i: dict(mouth='grin', eyes='happy'))
    ov = [(timer_img('00:00.00'), 540, 450)]
    if sg > 0.45: ov.append((ui.stamp('RESOLUTION SPEEDRUN', bg=(60, 40, 140), size=84), 540, 600, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov)

def s2(t, d, G):
    tb = cap(G, '12:01', d * 0.6)
    eat = t > tb - 0.1
    items = kit(t) + character(M(T(0, 0, 2.6)), DAD, dict(mouth='open' if eat and math.sin(t * 12) > 0 else 'flat', eyes='happy' if eat else 'open',
                                rarm=(1.7, 0.2) if eat else (0.3, 0.1), rprop=crisps if eat else None), t)
    c = fcam([(-1.4, 0, 2.6), (1.4, 0, 2.6)], 0.05, 0.12, 42, 1.3, 8.6)
    ov = [(ui.label_tag('DAD: NO MORE CRISPS', bg=(255, 255, 255), size=56), 540, 440)]
    if eat: ov.append((timer_img('00:01.04', 'BROKEN', (255, 90, 90)), 540, 600, 1.0, pop(t, tb)))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640)

def s3(t, d, G):
    tb = cap(G, '12:02', d * 0.5)
    on = t > tb - 0.1
    items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), MUMH, dict(mouth='flat', eyes='open', rarm=(1.6, 0.15) if on else (0.3, 0.1), rprop=phone if on else None,
                                                                         hpitch=0.25 if on else 0), t)
    c = fcam([(-1.4, 0, 3.6), (1.4, 0, 3.6)], 0.05, 0.12, 42, 1.3, 8.6)
    ov = [(ui.label_tag('MUM: LESS PHONE', bg=(255, 255, 255), size=56), 540, 440)]
    if on: ov.append((timer_img('00:02.11', 'TIMING DAD', (255, 90, 90)), 540, 600, 1.0, pop(t, tb)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

def s4(t, d, G):
    sg = t / d
    tl = cap(G, 'lives', d * 0.7)
    items = lounge(t, tree=False) + treadmill(0.0, 1.0, t)
    items += character(M(T(0.0, 0.65, 1.4)), dict(NAN, shirt=hexc('e84a8a'), sleeve=hexc('e84a8a'), head_extra=lambda hd: [box(M(hd, T(0, 0.95, 0), S(1.5, 0.25, 1.5)), hexc('ffffff'), 0.1, 0.03)]),
                       dict(walk=t * 3.0, mouth='grin', eyes='happy', larm=(0.5, 0.2), rarm=(0.5, 0.2)), t)
    if t > tl - 0.1:
        items += [box(M(T(2.8, 0.4, 2.0), S(1.6, 0.8, 3.8)), hexc('3a6ee0'), 0.1, 0.25), ball(M(T(2.8, 0.85, 0.6), S(1.1, 0.5, 0.8)), WHITE, 0.1)]
    c = fcam([(-2.0, 0, 1.0), (3.6, 0, 2.0)], 0.2, 0.15, 44, 1.2, 8.0)
    ov = [(ui.label_tag('NAN: JOIN A GYM', bg=(255, 255, 255), size=56), 540, 440)]
    if t > tl - 0.05: ov.append((ui.stamp('SHE LIVES THERE NOW', bg=(40, 160, 90), size=80), 540, 580, 1.0, pop(t, tl)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    items = nye_room(t, nan_under=False) + fam(t, theo=dict(mouth='flat', eyes='wide'))
    ov = [C.choice_ov(t, d, 'Your resolution?', 'Wake up early', 'Be nice to your brother')]
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov, cap_y=1720)

def s6(t, d, G):
    sg = t / d
    te = cap(G, 'everyone', d * 0.5)
    items = lounge(t) + character(M(T(0, 0, 4.0)), dict(THEO, **PJ), dict(mouth='grin', eyes='wide', larm=(2.3, 0.4), rarm=(2.3, 0.4), jump=0.2 * abs(math.sin(t * 8))), t)
    if t > te - 0.1:
        for x, st in ((-3.0, DAD), (3.0, MUM), (-1.6, NAN), (1.6, GRANDAD)):
            items += character(M(T(x, 0, 1.6 if abs(x) < 2 else 2.4), Ry(-0.2 * x)), dict(st, **PJ), dict(mouth='flat', eyes='tired', brows='angry'), t)
    c = fcam([(-3.4, 0, 2.4), (3.4, 0, 2.4), (0, 0, 4.0)], 0.05, 0.15, 44, 1.15, 7.6)
    ov = [C.banner_ov(t, 'A', 'Wake up early'), (clock_img('05:00'), 540, 520)]
    if t > te - 0.05: ov.append((ui.stamp('BECAUSE OF YOU', bg=(200, 35, 45), size=86), 540, 680, 1.0, pop(t, te)))
    return dict(items=items, cam=c, env=lounge_env(t, 0.6), ov=ov, cap_y=1640)

def s7(t, d, G):
    sg = t / d
    tl = cap(G, 'locked', d * 0.6)
    if t < tl - 0.1:
        items = lounge(t) + character(M(T(-1.4, 0, 3.6), Ry(0.4)), KID, dict(mouth='grin', eyes='happy', rarm=(1.4, 0.6), rprop=lambda h: [box(M(h, T(0, 0.3, 0.5), S(0.9, 0.7, 0.9)), hexc('3a6ee0'), 0.1, 0.06)]), t)
        items += character(M(T(1.4, 0, 3.6), Ry(-0.4)), dict(THEO, scale=0.7), dict(mouth='flat', eyes='open', brows='angry', hyaw=-0.3), t)
        c = fcam([(-2.4, 0, 3.6), (2.4, 0, 3.6)], 0.05, 0.12, 42, 1.25, 7.0)
        ov = [C.banner_ov(t, 'B', 'Be nice to your brother'), (ui.label_tag("HE DOESN'T TRUST IT", bg=(255, 255, 255), size=58), 540, 480)]
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)
    items = bathroom(t) + character(M(T(0.0, 0, 0.4)), dict(THEO, scale=0.7), dict(mouth='shock', eyes='wide', larm=(1.2, 0.6), rarm=(1.2, 0.6)), t)
    c = dict(eye=(0.8, 6.4, 10.0), target=(0.0, 2.6, -0.4), fov=46)
    e = env(INDOOR, sun_col=(0.8, 0.82, 0.85), amb_sky=(0.6, 0.62, 0.66), amb_gnd=(0.35, 0.36, 0.4), shadow_center=(0, 2, -4), shadow_size=16)
    ov = [C.banner_ov(t, 'B', 'Be nice to your brother'), (ui.stamp('LOCKED IN THE BATHROOM', bg=(200, 35, 45), size=72), 540, 480, 1.0, pop(t, tl))]
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1640)

def s8(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), GDH, dict(mouth='grin', eyes='happy', larm=(1.0, 0.3), rarm=(1.0, 0.3)), t)
    c = fcam([(-1.4, 0, 3.6), (1.4, 0, 3.6)], 0.05, 0.12, 42, 1.3, 8.8)
    ov = [(ui.label_tag("GRANDAD: NO RESOLUTIONS", bg=(255, 255, 255), size=56), 540, 440)]
    if sg > 0.5: ov.append((timer_img('40 YEARS', '0 BROKEN', (255, 210, 60)), 540, 610, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[n] New Year's resolutions. [flat] My family speedran them.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Dad: no more crisps. [flat] Broken at twelve oh one.", fn=s2, sfx=lambda d, v: [(0.6 * d, 'buzz', 0.6)]),
    dict(say="[n] Mum: less phone. [flat] Twelve oh two. She was timing Dad.", fn=s3, sfx=lambda d, v: [(0.5 * d, 'buzz', 0.6)]),
    dict(say="[n] Nan: join a gym. [up] She did. [flat] She lives there now.", fn=s4, music=1.1),
    dict(say="[q] Your resolution? A, wake up early. Or B, be nice to your brother. [n] Three, two, one.", fn=s5, pad=0.6, music=0.8),
    dict(say="[n] A. You wake up at five. [flat] So does everyone else. Because of you.", fn=s6, music=0.5),
    dict(say="[n] B. You're nice to your brother. [flat] He doesn't trust it. He's locked himself in the bathroom.", fn=s7, music=0.6),
    dict(say="[n] Grandad's resolution? [flat] No resolutions. Forty years. Never broken one.", fn=s8, pad=0.8, music=1.0, sfx=lambda d, v: [(0.5 * d, 'ding', 0.6)]),
]
