"""Short 20 — Little brother eats all 24 advent calendar chocolates on December 1st."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
from lib3 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD

OUTFILE = 'Short 20 - Twenty Four Doors.mp4'
HOOK = 'HE OPENED ALL 24 DOORS ON DAY ONE'
HOOK_BG = (180, 40, 50)
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.15
EXPRESSIVE = True; SEED = 200
CAP_FIX = {'twenty four': '24', 'Twenty four': '24', 'eight A M': '8 AM', 'December first': 'December 1st', 'December second': 'December 2nd'}
HIGHLIGHT = ['24', 'sprout?', 'sprout.', 'jake', 'jake.', 'keys,', 'backwards.', 'ahead.', 'six', 'again.', 'simple.', 'open.']

JAKE = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), stripe=WHITE, pants=hexc('3a6ea5'), hair=(hexc('d9a441'), 'spiky'), scale=0.72, seed=3)

def calendar_prop(m, opened=0):
    out = [box(M(m, S(2.4, 1.7, 0.25)), hexc('b5283a'), 0, 0.1)]
    for i in range(24):
        r, c = divmod(i, 6)
        x = -0.95 + c * 0.38; y = 0.55 - r * 0.37
        col = (0.12, 0.08, 0.06) if i < opened else ((0.95, 0.85, 0.3) if (i % 3 == 0) else (0.95, 0.95, 0.95))
        out.append(box(M(m, T(x, y, 0.14), S(0.28, 0.28, 0.04)), col, 0.1, 0.02))
    return out

def cal_hand(opened):
    return lambda h: calendar_prop(M(h, T(0, -0.3, 0.7), Rx(-1.3), S(0.6)), opened)

CHOC_MOUTH = dict(mouth='grin')

def jake(t, pose, pos=(0, 0, 3), yaw=0.0, choc=False):
    out = character(M(T(*pos), Ry(yaw)), JAKE, pose, t)
    if choc:
        root = M(T(*pos), Ry(yaw))
        rng = random.Random(4)
        for i in range(7):  # chocolate smears on face/jumper
            y = rng.uniform(1.8, 3.6); x = rng.uniform(-0.7, 0.7)
            out.append(box(M(root, T(x, y, 0.62 if y > 2.9 else 0.5), Rz(rng.uniform(0, 1)), S(0.25, 0.16, 0.04)), hexc('4a2a14'), 0, 0.02))
    return out

@functools.lru_cache(maxsize=32)
def calendar_card(opened, fills=0, highlight=-1):
    items = ['SPROUT', 'LEGO', 'COIN', 'CAR KEYS', 'SOCK', 'BATTERY']
    w, h = 900, 700
    img = ui.rounded(w, h, 30, (180, 40, 50, 255), (255, 255, 255, 255), 8)
    d = ImageDraw.Draw(img)
    d.text((40, 24), 'ADVENT CALENDAR', font=ui.font(56), fill=(255, 235, 160))
    f = ui.font(44); fs = ui.font(22, 2)
    for i in range(24):
        r, c = divmod(i, 6)
        x0, y0 = 40 + c * 140, 120 + r * 140
        box_ = (x0, y0, x0 + 120, y0 + 120)
        if i < opened:
            if i < fills:
                d.rounded_rectangle(box_, 12, fill=(240, 240, 230), outline=(120, 120, 120), width=3)
                d.line((x0, y0 + 60, x0 + 120, y0 + 60), fill=(200, 180, 120), width=10)  # tape
                d.text((x0 + 60, y0 + 30), items[i % len(items)], font=fs, fill=(30, 30, 30), anchor='mm')
            else:
                d.rounded_rectangle(box_, 12, fill=(40, 22, 14), outline=(255, 255, 255), width=3)
        else:
            d.rounded_rectangle(box_, 12, fill=(250, 240, 220), outline=(255, 255, 255), width=3)
            d.text((x0 + 60, y0 + 60), str(i + 1), font=f, fill=(180, 40, 50), anchor='mm')
        if i == highlight:
            d.rounded_rectangle((x0 - 6, y0 - 6, x0 + 126, y0 + 126), 14, outline=(255, 220, 40), width=8)
    return ui.drop_shadow(img)

def pop(t, t0, dur=0.22):
    return 1 + 0.25 * (1 - eout(min(1, max(0, t - t0) / dur)))

def lr_cam(t, d, pos=(0, 3), h=2.9, dist=11, side=1.5):
    return cam_lerp(((pos[0] + side, h + 1.4, pos[1] + dist), (pos[0], h, pos[1])), ((pos[0] + side * 0.8, h + 1.3, pos[1] + dist - 1.3), (pos[0], h + 0.1, pos[1])), t / d, (44, 40))

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = lounge(t) + jake(t, dict(mouth='grin', eyes='happy', rarm=(1.3, -0.1), larm=(1.3, 0.1), rprop=cal_hand(0)))
    ov = [(ui.label_tag('DECEMBER 1ST', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    return dict(items=items, cam=lr_cam(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    opened = 24 if sg > 0.35 else 0
    items = lounge(t) + jake(t, dict(mouth='grin', eyes='happy' if opened else 'open', rarm=(1.3, -0.1), larm=(1.3, 0.1), rprop=cal_hand(opened)), choc=opened > 0)
    ov = [(ui.label_tag('8:00 AM', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if opened: ov.append((calendar_card(24), 540, 760, 1.0, 0.95 * pop(t, d * 0.35)))
    return dict(items=items, cam=lr_cam(t, d, dist=9), env=lounge_env(t), ov=ov, cap_y=1660, flash=0.4 if 0 < t - d * 0.35 < 0.1 else 0)

def s3(t, d, G):
    sg = t / d
    items = lounge(t) + jake(t, dict(mouth='grin', eyes='happy', larm=(0.5, 0.4), rarm=(0.5, -0.4)), choc=True)
    # chocolate on the ceiling / splats around
    rng = random.Random(9)
    for i in range(int(min(1, sg * 1.6) * 14)):
        items.append(box(M(T(rng.uniform(-6, 6), rng.uniform(0.05, 9), rng.uniform(-10.8, -10.6)), Rz(rng.uniform(0, 3)), S(rng.uniform(0.3, 0.7), rng.uniform(0.2, 0.5), 0.05)), hexc('4a2a14')))
    c = cam_lerp(((0.5, 6, 14), (0, 4, 0)), ((0.5, 6.5, 12), (0, 4.6, -2)), sg, (52, 54))
    return dict(items=items, cam=c, env=lounge_env(t))

def s4(t, d, G):
    sg = t / d
    fills = int(min(1, max(0, (sg - 0.15) / 0.75)) * 24)
    items = lounge(t) + jake(t, dict(mouth='flat', eyes='wide', sweat=True, rarm=(1.3 + 0.2 * math.sin(t * 14), -0.1), larm=(1.3, 0.1), rprop=cal_hand(24)),
                             choc=True)
    ov = [(calendar_card(24, fills), 540, 640, 1.0, 0.92)]
    return dict(items=items, cam=lr_cam(t, d, dist=9), env=lounge_env(t), ov=ov, cap_y=1660, shake=0.006)

def mum_scene(t, sg, pose, prop=None, who=MUM, pos=(-1.5, 0, 2.5)):
    items = lounge(t) + [box(M(T(-1.5, 1.6, 0.2), S(5, 3.2, 2)), hexc('7a5a3a'), 0, 0.15)]   # sideboard
    items += calendar_prop(M(T(-1.5, 3.85, 0.0), Rx(-0.05), S(0.6)), 24)
    p = dict(rarm=(1.5, -0.2), mouth='flat'); p.update(pose)
    if prop: p['rprop'] = prop
    items += character(M(T(*pos), Ry(math.pi)), who, p, t)
    return items

def s5(t, d, G):
    sg = t / d
    items = mum_scene(t, sg, dict(mouth='open' if sg < 0.55 else 'shock', eyes='open' if sg < 0.55 else 'wide', brows='up' if sg > 0.55 else None),
                      prop=(lambda h: [ball(M(h, T(0, -0.2, 0.55), S(0.42)), hexc('5aa83e'))]) if sg > 0.35 else None)
    c = cam_lerp(((7.0, 7.6, -4.5), (-1.5, 4.0, 1.4)), ((6.2, 7.3, -4.0), (-1.5, 4.2, 1.4)), sg, (44, 38))
    ov = [(ui.label_tag('DECEMBER 2ND · DOOR 2', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 420)]
    if sg > 0.6: ov.append((ui.stamp('A SPROUT?!', bg=(60, 140, 50), size=100), 540, 560, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def lego(h):
    out = [box(M(h, T(0, -0.2, 0.55), S(0.6, 0.3, 0.35)), hexc('d42a2a'))]
    for sx in (-0.15, 0.15):
        out.append(cyl(M(h, T(sx, -0.02, 0.55), S(0.16, 0.1, 0.16)), hexc('d42a2a')))
    return out

def keys(h):
    return [box(M(h, T(0, -0.2, 0.55), S(0.3, 0.45, 0.12)), (0.12, 0.12, 0.14)), box(M(h, T(0, -0.55, 0.55), S(0.1, 0.4, 0.05)), (0.75, 0.75, 0.8))]

def s6(t, d, G):
    sg = t / d
    if sg < 0.35:
        items = mum_scene(t, sg, dict(mouth='flat', brows='angry'), prop=lego)
        lab = 'DOOR 3'
        c = cam((6.6, 7.4, -4.2), (-1.5, 4.1, 1.4), 40)
    else:
        items = mum_scene(t, sg, dict(mouth='shock', eyes='wide', brows='up', rarm=(2.4, -0.2)), prop=keys, who=DAD)
        lab = 'DOOR 4'
        c = cam_lerp(((7.0, 7.8, -4.5), (-1.5, 4.4, 1.4)), ((6.2, 7.5, -4.0), (-1.5, 4.6, 1.4)), (sg - 0.35) / 0.65, (44, 38))
    ov = [(ui.label_tag(lab, bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.62: ov.append((ui.stamp('MISSING SINCE TUESDAY', bg=(200, 30, 40), size=70), 540, 560, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def meeting(t, sg, jake_pose):
    items = lounge(t) + couch(0, -1, hexc('56607a'))
    items += character(M(T(-1.6, 0, -0.6)), MUM, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', brows='angry', larm=(0.9, 0.6), rarm=(0.9, -0.6)), t)
    items += character(M(T(1.6, 0, -0.6)), DAD, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', brows='angry', larm=(0.9, 0.6), rarm=(0.9, -0.6)), t)
    items += jake(t, jake_pose, pos=(0, 0, 4.5), yaw=math.pi, choc=True)
    return items

def s7(t, d, G):
    sg = t / d
    items = meeting(t, sg, dict(mouth='flat', eyes='wide', sweat=True))
    c = cam_lerp(((0, 7.5, 15), (0, 3.4, 1.5)), ((0, 7.2, 13.5), (0, 3.5, 1.5)), sg, (48, 46))
    ov = [(ui.stamp('FAMILY MEETING', bg=(40, 40, 60), size=96), 540, 470, 1.0, pop(t, 0.2))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = meeting(t, sg, dict(mouth='grin', talk=0.7, rarm=(2.0 + 0.3 * math.sin(t * 6), -0.6), larm=(1.6, 0.5), brows='up'))
    c = cam_lerp(((0, 8.4, -4.2), (0, 2.8, 4.5)), ((0, 8.1, -3.6), (0, 2.9, 4.5)), sg, (46, 42))
    ov = []
    if sg > 0.3: ov.append((ui.stamp('"EATING AHEAD"', bg=(250, 250, 252), fg=(30, 30, 30), size=86, rot=3), 540, 470, 1.0, pop(t, d * 0.3)))
    if sg > 0.65: ov.append((ui.label_tag('A PAYMENT PLAN BUT BACKWARDS', bg=(20, 20, 30), fg=(255, 210, 60), size=46), 540, 620))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    # Jake at a table making a cardboard calendar, then eating again
    eat = sg > 0.6
    items = lounge(t) + dining_table(0, 1.5, 6, 4)
    items += [box(M(T(0, 3.3, 1.8), S(3.2, 0.06, 2.2)), hexc('c8a070'))]
    for i in range(6):
        items.append(box(M(T(-1.2 + i * 0.48, 3.36, 1.8), S(0.38, 0.03, 0.38)), (0.9, 0.85, 0.3) if i < 6 else WHITE))
    items += jake(t, dict(lleg=-1.5, rleg=-1.5, jump=-0.4, mouth='grin' if eat else 'flat', eyes='happy' if eat else 'open', hpitch=0.25 if not eat else 0,
                          rarm=(2.2 if eat else 1.2, -0.2), larm=(1.1, 0.2),
                          rprop=(lambda h: [box(M(h, T(0, -0.2, 0.55), S(0.3, 0.3, 0.1)), hexc('4a2a14'))]) if eat else None),
                  pos=(0, 0.9, -0.3), yaw=0.0, choc=True)
    c = cam_lerp(((1.5, 6.8, 10), (0, 3.6, 0.8)), ((1.2, 6.4, 8.5), (0, 3.7, 0.8)), sg, (44, 40))
    ov = [(ui.label_tag('HOMEMADE · DOOR 6', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 420)] if sg > 0.35 else []
    if eat: ov.append((ui.stamp('AGAIN.', bg=(180, 40, 50), size=110, rot=-5), 540, 560, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    sg = t / d
    items = lounge(t) + jake(t, dict(mouth='grin', eyes='happy', rarm=(1.3, -0.1), larm=(1.3, 0.1), rprop=cal_hand(24)), choc=True)
    ov = [(calendar_card(24, 0, highlight=int(t * 8) % 24), 540, 640, 1.0, 0.8)]
    return dict(items=items, cam=lr_cam(t, d, dist=9.5), env=lounge_env(t), ov=ov, cap_y=1660)

SHOTS = [
    dict(say="[n] December first. My little brother Jake gets an advent calendar. [up] One chocolate a day, for twenty four days. [flat] Simple.", fn=s1,
         sfx=[(0.2, 'pop', 0.5)]),
    dict(say="[n] By eight A M, [drama] all twenty four doors are open. [flat] Every single one. Empty.", fn=s2, music=0.3,
         sfx=lambda d, v: [(d * 0.35, 'boom', 0.8)]),
    dict(say="[n] Chocolate on his face. Chocolate on his jumper. [q] Chocolate on the ceiling? [flat] Nobody knows how.", fn=s3, music=0.8),
    dict(say="[n] So he panics. [fast] He tapes every door shut and refills them with whatever he can find. [up] Sprouts, Lego, coins, socks, and Dad's car keys.", fn=s4,
         music=1.0, sfx=lambda d, v: [(d * (0.15 + 0.75 * k / 8), 'snap', 0.35) for k in range(8)]),
    dict(say="[n] December second. Mum opens door two. [q] Is that... [flat] a sprout?", fn=s5, music=0.4,
         sfx=lambda d, v: [(d * 0.6, 'boom', 0.6)]),
    dict(say="[n] Door three, a Lego brick. [n] Door four, [drama] Dad's car keys, [up] which he's been looking for since Tuesday.", fn=s6, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'whoosh', 0.4), (d * 0.62, 'boom', 0.6)]),
    dict(say="[n] Jake is called to a family meeting. [whisper] The big couch. [drama] Both parents.", fn=s7, music=0.0, pad=0.4,
         sfx=[(0.2, 'boom', 0.6)]),
    dict(say="[n] He argues it's not stealing. [up] It's eating ahead. [n] Like a payment plan, [flat] but backwards. [n] Dad says that's just stealing with extra steps.", fn=s8, music=0.7,
         sfx=lambda d, v: [(d * 0.3, 'ding', 0.5)]),
    dict(say="[n] His punishment? Make Mum a brand new advent calendar, by hand. [up] He gets to door six, [flat] and eats it again.", fn=s9, music=0.8,
         sfx=lambda d, v: [(d * 0.6, 'sad_trombone', 0.5)]),
    dict(say="[q] Be honest. How many doors did you open on day one? [n] Comment below. [flat] Jake says twenty four.", fn=s10, pad=1.4, music=1.0),
]
