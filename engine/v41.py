"""Short 41 — 'In this town, your hair turns grey the second you get bored'... except Maya's. Then Grandad's 400-photo bus stop slideshow. ~65s story."""
import math, random, functools
from PIL import ImageDraw
from common import *
from lib2 import *
from lib3 import rabbit
import ui
from v3 import bedroom, MUM
from v8 import chair
from v17 import classroom, class_env, DESKS
from v21 import GRANDAD
from v19 import pop

OUTFILE = 'Short 41 - Bored Hair Turns Grey.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 410; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Six seven!': '6 7!', 'Four hundred': '400', 'four hundred': '400', 'Slide ten,': 'Slide 10,', 'Slide fifty,': 'Slide 50,', 'Slide ninety,': 'Slide 90,'}
HIGHLIGHT = ['grey', 'grey.', 'grey,', 'bored.', 'maya.', 'colour.', 'colour', '6', '7!', 'stop.', 'rabbit.', 'two.', 'wild.']

GREYC = 'b4b4b8'
BRIGHT = ['ff4fa0', '3fb0ff', '4fd16a', 'ffb02e', 'a46bff', 'ff6a3d', '2ee0c8', 'ffe14a']
SHIRTS = ['c8283a', '2f4f8f', 'e0a030', '3a8f4a', '7a4fa0', 'd06a9a', '3a8fb0', '8a6a4a']
STYLES = ['long', 'spiky', 'curly', 'bun', 'flat']
MAYA = dict(skin=SKIN2, shirt=hexc('f2c84b'), sleeve=hexc('f2c84b'), pants=hexc('3a6ea5'), hair=(hexc('ff4fa0'), 'long'), scale=0.8, seed=411)
MAYA_G = dict(MAYA, hair=(hexc(GREYC), 'long'))
GRAN = dict(GRANDAD, shirt=hexc('a0522d'), sleeve=hexc('a0522d'), seed=412)
CHAIN = lambda hd: [box(M(hd, T(0, -1.0, 0.66), S(1.3, 0.16, 0.08)), (1.0, 0.82, 0.2), 0.3, 0.02), ball(M(hd, T(0, -1.35, 0.7), S(0.32)), (1.0, 0.82, 0.2), 0.3)]

def folk(i, grey, scale=1.0, kid=False):
    sh = SHIRTS[i % len(SHIRTS)]
    st = dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(sh), sleeve=hexc(sh), pants=hexc(['2f3a4a', '3a3a3a', '5a4a3a'][i % 3]),
              hair=(hexc(GREYC if grey else BRIGHT[i % len(BRIGHT)]), STYLES[i % len(STYLES)]), seed=430 + i, scale=0.8 if kid else scale)
    return st

def bored(grey, extra=None):
    p = dict(mouth='flat', eyes='tired', hpitch=0.15) if grey else dict(mouth='smile', eyes='open')
    p.update(extra or {})
    return p

def street(t):
    return snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 100, 34)

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)

def tag(txt, y=420, size=56, dark=False):
    return (ui.label_tag(txt, bg=(20, 20, 30) if dark else (250, 250, 252), fg=(255, 210, 60) if dark else (20, 20, 20), size=size), 540, y)

# ---------- sets ----------
def class_kids(t, greys, maya_at=None, maya_grey=False, maya_pose=None):
    out = []
    for k, (x, z) in enumerate(DESKS):
        root = M(T(x, 0, z + 0.4), Ry(math.pi))
        if k == maya_at:
            p = dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='grin', eyes='open'); p.update(maya_pose or {})
            out += character(root, MAYA_G if maya_grey else MAYA, p, t)
        else:
            g = greys(k) if callable(greys) else greys
            out += character(root, folk(k, g, kid=True), dict(lleg=-1.5, rleg=-1.5, jump=-0.62, **bored(g, dict(hyaw=0.15 * math.sin(t * 0.7 + k)))), t)
    return out

STAGE_Z = -8.0
SEATS = [(x, z) for z in (0.0, 3.2, 6.4) for x in (-4.5, -1.5, 1.5, 4.5)]
MAYA_SEAT = 2          # front row
MAYOR_SEAT = 1         # front row
RABBIT_SEAT = 7        # middle row end

def hall(t, screen=True):
    items = room(floor=hexc('8a6a4a'), wall=hexc('5a6a8a'), wall2=hexc('4e5c78'), w=30, d=26, h=14)
    items += [box(M(T(0, 0.6, STAGE_Z - 2.5), S(20, 1.2, 6)), hexc('6b3a2a'))]
    items += [box(M(T(-10.5, 7, -12.4), S(5, 14, 0.4)), hexc('8a1f2a')), box(M(T(10.5, 7, -12.4), S(5, 14, 0.4)), hexc('8a1f2a'))]
    if screen:
        items += [box(M(T(0, 8.0, -12.5), S(12, 6.8, 0.2)), (0.95, 0.95, 0.97), 0.6, 0.0)]
    return items

def hall_env(t, dim=1.0):
    return env(INDOOR, sun_col=(0.5 * dim, 0.5 * dim, 0.55 * dim), amb_sky=(0.45 * dim, 0.45 * dim, 0.5 * dim), amb_gnd=(0.2, 0.18, 0.16),
               lights=[((0, 8, -11), (0.9, 0.9, 1.1), 18), ((0, 9, 4), (1.0, 0.9, 0.7), 18)], shadow_center=(0, 2, 0), shadow_size=24)

def audience(t, greyfn, maya_grey=False, maya_pose=None, skip_maya=False, cheer=False):
    out = []
    for k, (x, z) in enumerate(SEATS):
        out += chair(x, z, math.pi)
        root = M(T(x, 0, z), Ry(math.pi))
        sit = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
        if k == MAYA_SEAT:
            if skip_maya: continue
            p = dict(sit, mouth='grin', eyes='open'); p.update(maya_pose or {})
            out += character(root, MAYA_G if maya_grey else MAYA, p, t)
        elif k == RABBIT_SEAT:
            out += rabbit(M(T(x, 1.3, z), Ry(math.pi)), t, col=hexc(GREYC) if greyfn(k) else hexc('d9a070'), hop=0.4 * abs(math.sin(t * 5)) if cheer else 0)
        else:
            g = greyfn(k)
            st = folk(k, g)
            if k == MAYOR_SEAT:
                st = dict(st, tie=hexc('1f4fa0'), head_extra=CHAIN, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'))
            p = dict(sit, **bored(g))
            if cheer: p.update(mouth='grin', eyes='happy', larm=(2.6, 0.4), rarm=(2.6, -0.4), jump=-0.7 + 0.25 * abs(math.sin(t * 6 + k)))
            out += character(root, st, p, t)
    return out

def aud_cam(k=0.0):
    return cam_lerp(((0, 11.0, -12.0), (0, 3.6, 3.4)), ((0, 10.5, -11.0), (0, 3.6, 3.4)), k, (54, 52))

@functools.lru_cache(maxsize=32)
def slide_card(n, total=400):
    w, h = 820, 520
    img = ui.rounded(w, h, 26, (250, 250, 246, 255), (40, 40, 40, 255), 6)
    dr = ImageDraw.Draw(img)
    dr.rectangle((40, 40, w - 40, 400), fill=(140, 190, 235))
    dr.rectangle((40, 330, w - 40, 400), fill=(120, 120, 125))
    dr.rectangle((300, 150, 310, 330), fill=(60, 60, 70))
    dr.rectangle((250, 120, 360, 170), fill=(230, 60, 60))
    dr.text((305, 145), 'BUS', font=ui.font(32), fill=(255, 255, 255), anchor='mm')
    dr.rectangle((420, 200, 640, 210), fill=(60, 60, 70)); dr.rectangle((430, 210, 440, 330), fill=(60, 60, 70)); dr.rectangle((620, 210, 630, 330), fill=(60, 60, 70))
    dr.text((w // 2, 460), f'SLIDE {n} / {total}', font=ui.font(56), fill=(30, 30, 30), anchor='mm')
    return ui.drop_shadow(img)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    n_grey = int(max(0, (sg - 0.25) / 0.5) * 8)
    items = street(t)
    for i in range(7):
        x = -6 + i * 2.0; z = 1.5 + (0.8 if i % 2 else 0)
        g = i < n_grey
        items += character(M(T(x, 0, z), Ry(0.15 * (3 - i))), folk(i, g), bored(g, dict(walk=0)), t)
    c = frame_cam([(-5, 0, 1.5), (5, 0, 1.5)], (0.0, 0.18, 1), fov=42, margin=0.92)
    ov = []
    if sg > 0.55: ov.append((ui.stamp('BORED = GREY', bg=(60, 60, 70), size=110), 540, 480, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s_gags(t, d, G):
    sg = t / d
    part = min(2, int(sg * 3)); k = sg * 3 - part
    g = k > 0.4
    if part == 0:
        items = classroom(t) + class_kids(t, g)
        c = cam((3.0, 7.2, -9.6), (0.5, 3.2, 2.0), 52); e = class_env(t)
        ov = [tag('MATHS LESSON')]
    elif part == 1:
        items = street(t)
        items += [box(M(T(-1, 3.5, -3), S(0.25, 7, 0.25)), (0.3, 0.3, 0.35)), box(M(T(-1, 7, -3), S(1.6, 0.9, 0.2)), (0.85, 0.2, 0.2))]
        items += [box(M(T(2.5, 6.0, -3.5), S(7, 0.25, 2.5)), (0.4, 0.45, 0.5), 0.2, 0.1)]
        for i in range(4):
            items += character(M(T(0.0 + i * 1.9, 0, -2.6 + 0.3 * (i % 2))), folk(i + 2, g), bored(g), t)
        c = frame_cam([(0, 0, -2.6), (5.7, 0, -2.6)], (0.1, 0.15, 1), fov=42, margin=1.1, height=7.5)
        e = day_env(t); ov = [tag('WAITING FOR THE BUS')]
    else:
        items = bedroom(t)
        phone = lambda h: [box(M(h, T(0, 0.1, 0.35), S(0.25, 0.9, 0.5)), (0.1, 0.1, 0.12))]
        mum = dict(MUM, hair=(hexc(GREYC if g else '8a5a2b'), 'bun'))
        items += character(M(T(3, 0, 2)), mum, bored(g, dict(rarm=(2.9, -1.3), rprop=phone, talk=1.0)), t)
        c = frame_cam([(3, 0, 2)], (0.15, 0.18, 1), fov=40, margin=1.4); e = env(INDOOR, shadow_center=(0, 2, 0), shadow_size=18)
        ov = [tag('MUM ON THE PHONE TO AUNTIE PAT')]
    if g: ov.append((ui.stamp('GREY', bg=(60, 60, 70), size=100, rot=(-5, 4, -3)[part]), 540, 560, 1.0, pop(t, d * (part + 0.4) / 3)))
    ov[0] = ov[0] + (min(1, k * 6),)
    return dict(items=items, cam=c, env=e, ov=ov)

MAYA_DESK = 1
def maya_close(t, k=0.0):
    x, z = DESKS[MAYA_DESK]
    return cam_lerp(((x + 1.2, 6.6, z - 8.6), (x, 3.4, z + 0.4)), ((x + 0.9, 6.2, z - 7.4), (x, 3.5, z + 0.4)), k, (42, 40))

def s_me(t, d, G):
    sg = t / d
    items = classroom(t) + class_kids(t, True, maya_at=MAYA_DESK, maya_pose=dict(larm=(2.6, 0.3) if sg > 0.4 else (0.4, 0.1)))
    ov = [tag('MAYA, 11')]
    if sg > 0.4: ov.append((ui.stamp('NEVER BEEN GREY', bg=(255, 79, 160), size=88), 540, 560, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=maya_close(t, ease(sg)), env=class_env(t), ov=ov)

def s_studied(t, d, G):
    sg = t / d
    x, z = DESKS[MAYA_DESK]
    items = classroom(t) + class_kids(t, True, maya_at=MAYA_DESK, maya_pose=dict(mouth='smile'))
    lab = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, pants=hexc('3a3f4a'), glasses=hexc('222222'), hair=(hexc(GREYC), 'flat'), seed=440)
    lab2 = dict(lab, skin=SKIN3, hair=(hexc(GREYC), 'bun'), seed=441)
    items += character(M(T(x - 2.0, 0, z + 2.4), Ry(math.pi - 0.5)), lab, dict(mouth='open', eyes='wide', hpitch=0.3, larm=(1.4, 0.2)), t)
    items += character(M(T(x + 2.0, 0, z + 2.4), Ry(math.pi + 0.5)), lab2, dict(mouth='flat', eyes='open', hpitch=0.3, rarm=(1.4, -0.2)), t)
    c = cam((x + 0.6, 7.8, z - 7.6), (x, 3.4, z), 50)
    ov = [tag('STUDIED BY SCIENTISTS')]
    if sg > 0.6: ov.append((ui.stamp('JUST VIBING', bg=(255, 79, 160), size=96), 540, 560, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=class_env(t), ov=ov)

GX = -5.0
def grandad_stage(t, pose=None):
    p = dict(mouth='grin', eyes='happy', rarm=(0.4, -0.2), larm=(0.4, 0.2), talk=1.0); p.update(pose or {})
    return character(M(T(GX, 1.2, STAGE_Z - 1.0), Ry(0.35)), GRAN, p, t)

def s_grandad(t, d, G):
    sg = t / d
    items = hall(t) + grandad_stage(t) + audience(t, lambda k: False)
    c = frame_cam([(GX, 1.2, STAGE_Z - 1.0)], (0.35, 0.2, 1), fov=42, margin=lerp(1.9, 1.6, ease(sg)), lift=1.5)
    ov = [tag("GRANDAD'S HOLIDAY SLIDESHOW", y=1500, dark=True)]
    if sg > 0.55: ov.append((slide_card(1), 540, 330, 1.0, 0.55 * pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov)

def s_slides(t, d, G):
    sg = t / d
    part = min(2, int(sg * 3))
    greyfn = lambda k: (k < 4 and k != MAYOR_SEAT) or (part >= 1 and k < 8 and k != RABBIT_SEAT) or part >= 2
    items = hall(t) + audience(t, lambda k: greyfn(k) and k != MAYA_SEAT)
    n = [10, 50, 90][part]
    c = aud_cam(sg)
    ov = [(slide_card(n), 540, 400, 1.0, 0.6), (ui.stamp(['FRONT ROW: GREY', 'THE MAYOR: GREY', 'THE RABBIT: GREY'][part], bg=(60, 60, 70), size=78), 540, 700, 1.0, pop(t, d * part / 3))]
    return dict(items=items, cam=c, env=hall_env(t, 0.85), ov=ov, cap_y=1640)

def s_last(t, d, G):
    sg = t / d
    run = sg > 0.55
    items = hall(t) + audience(t, lambda k: True, skip_maya=run, maya_pose=dict(mouth='shock', eyes='wide'))
    x, z = SEATS[MAYA_SEAT]
    if run:
        k = (sg - 0.55) / 0.45
        items += character(M(T(lerp(x, 0, k), 0, lerp(z - 1.6, STAGE_Z + 1, k)), Ry(math.pi)), MAYA, dict(walk=t * 3, mouth='flat', eyes='wide'), t)
        c = aud_cam(0.5)
    else:
        c = cam((x + 0.6, 6.4, z - 7.0), (x, 3.4, z), 40)
    ov = [] if run else [(ui.stamp('LAST ONE WITH COLOUR', bg=(255, 79, 160), size=72), 540, 460, 1.0, pop(t, 0.1))]
    return dict(items=items, cam=c, env=hall_env(t, 0.85), ov=ov, cap_y=1640)

def maya_stage(t, grey=False, pose=None):
    mic = lambda h: [box(M(h, T(0, 0.2, 0.3), S(0.18, 0.8, 0.18)), (0.15, 0.15, 0.15)), ball(M(h, T(0, 0.7, 0.3), S(0.36)), (0.3, 0.3, 0.32))]
    p = dict(mouth='open', eyes='wide', rarm=(2.4, -0.2), rprop=mic, larm=(2.8, 0.6)); p.update(pose or {})
    return character(M(T(0, 1.2, STAGE_Z + 0.5)), MAYA_G if grey else MAYA, p, t)

def s_67(t, d, G):
    sg = t / d
    burst = sg > 0.3
    items = hall(t) + maya_stage(t)
    if sg < 0.3:
        c = cam((0.4, 6.0, STAGE_Z + 7.5), (0, 4.3, STAGE_Z + 0.5), 42)
        items += audience(t, lambda k: True, skip_maya=True)
        ov = [(ui.stamp('6 7', bg=(255, 79, 160), size=200), 540, 1520, 1.0, pop(t, 0.05))]
    else:
        items += audience(t, lambda k: False, skip_maya=True, cheer=True)
        c = aud_cam(0.3 + 0.5 * sg)
        ov = [(ui.stamp('COLOUR IS BACK', bg=(60, 160, 90), size=86), 540, 480, 1.0, pop(t, d * 0.3))]
    return dict(items=items, cam=c, env=hall_env(t, 1.1), ov=ov, flash=max(0, 1 - abs(sg - 0.3) / 0.04) * 0.8 if burst else 0, shake=0.012 if 0.3 < sg < 0.5 else 0)

def s_twist(t, d, G):
    sg = t / d
    grey = sg > 0.7
    items = hall(t) + grandad_stage(t, dict(mouth='smile', eyes='open')) + maya_stage(t, grey, dict(mouth='flat' if grey else 'smile', eyes='tired' if grey else 'open',
                                                                                     larm=(0.3, 0.1), rarm=(0.3, -0.1), rprop=None))
    c = frame_cam([(GX, 1.2, STAGE_Z - 1.0), (0, 1.2, STAGE_Z + 0.5)], (0.15, 0.2, 1), fov=42, margin=1.15)
    ov = [(slide_card(1, 'PART 2'), 540, 430, 1.0, 0.55)] if 0.25 < sg < 0.7 else []
    if grey: ov.append((ui.stamp('MAYA: GREY', bg=(60, 60, 70), size=104), 540, 480, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=hall_env(t, 0.9), ov=ov, vig=0.4 if grey else 0)

def s_end(t, d, G):
    sg = t / d
    items = hall(t) + grandad_stage(t) + audience(t, lambda k: True, maya_grey=True, maya_pose=dict(mouth='flat', eyes='tired', hpitch=0.2))
    x, z = SEATS[MAYA_SEAT]
    c = cam_lerp(((x + 0.6, 6.4, z - 6.4), (x, 3.4, z)), ((x + 0.6, 7.2, z - 8.0), (x, 3.6, z)), ease(sg), (40, 44))
    ov = [(slide_card(2, 'PART 2'), 540, 430, 1.0, 0.55)]
    return dict(items=items, cam=c, env=hall_env(t, 0.8), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[drama] In this town, your hair turns grey the second you get bored. [flat] Instantly.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.6)]),
    dict(say="[n] Maths lesson? [flat] Grey. [n] Waiting for the bus? [flat] Grey. [up] Mum on the phone to Auntie Pat? [flat] Grey for a week.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(d * (p + 0.4) / 3, 'power_down', 0.4) for p in range(3)]),
    dict(say="[n] Me? I'm Maya. [up] My hair has never gone grey. [flat] Not once. [n] Not even in double science.", fn=s_me, music=1.0,
         sfx=lambda d, v: [(d * 0.4, 'ding', 0.6)]),
    dict(say="[n] Scientists have studied me. [up] Teachers have tried everything. [flat] I just find stuff interesting.", fn=s_studied, music=1.0),
    dict(say="[n] But one day, Grandad books the town hall. [drama] For his holiday slideshow. [flat] Four hundred photos. [n] Of the same bus stop.", fn=s_grandad, music=0.6, pad=0.3,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.7)]),
    dict(say="[n] Slide ten, the front row goes grey. [up] Slide fifty, the mayor. [flat] Slide ninety, even the rabbit. [n] Someone's nan just leaves.", fn=s_slides, music=0.5,
         sfx=lambda d, v: [(d * p / 3 + 0.05, 'power_down', 0.5) for p in range(3)]),
    dict(say="[n] I'm the last one with colour left. [n] Everyone's looking at me. [drama] So I run up on stage, and grab the microphone.", fn=s_last, music=0.9,
         sfx=lambda d, v: [(d * 0.55, 'whoosh', 0.6)]),
    dict(say="[hype] Six seven! [up] Hair everywhere bursts back into colour. [hype] The whole hall goes wild. [up] Even the rabbit.", fn=s_67, music=1.2,
         sfx=lambda d, v: [(0.05, 'boom', 0.8), (d * 0.3, 'cheer', 0.8)]),
    dict(say="[n] Grandad just smiles. [flat] That's fine, he says. [n] I brought part two. [flat] Four hundred more photos. [n] Of a different bus stop. [drama] And for the first time ever, my hair goes grey.", fn=s_twist, music=0.5,
         sfx=lambda d, v: [(d * 0.7, 'power_down', 0.7)]),
    dict(say="[q] What turns your hair grey? [n] Comment below. [flat] Grandad's still on slide two.", fn=s_end, music=0.8, pad=1.2),
]
