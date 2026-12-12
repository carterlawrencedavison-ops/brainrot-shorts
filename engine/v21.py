"""Short 21 — Nan learns brainrot and ruins (saves?) Christmas."""
import math, functools
from common import *
from lib2 import *
from lib3 import *
from lib4 import turkey
import ui
from v3 import lounge, lounge_env, MUM, DAD, NAN
from v8 import chair, BRO
from v19 import SITC, pop

OUTFILE = 'Short 21 - Nan Learned Brainrot.mp4'
HOOK = 'WE TAUGHT NAN BRAINROT…'
HOOK_BG = (140, 60, 160)
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.15
EXPRESSIVE = True; SEED = 210
CAP_FIX = {'six seven': '6 7', 'Six seven': '6 7', 'two million': '2 million', 'fifty thousand': '50,000'}
HIGHLIGHT = ['aura.', 'aura,', 'aura', 'cooked.', '6', '7!', 'delulu,', 'nan', 'nan.', 'cap.', 'mistake.', 'stairlift', 'sigma.']

THEO = dict(BRO, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), hair=(hexc('5c3317'), 'curly'), seed=21)
GARY = dict(skin=SKIN, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), stripe=WHITE, pants=hexc('2b2f3a'), hair=(hexc('6a4a2a'), 'flat'),
            beard=hexc('6a4a2a'), scale=1.15, seed=22)
GRANDAD = dict(skin=SKIN, shirt=hexc('5a6a4a'), sleeve=hexc('5a6a4a'), tie=hexc('7a2b3a'), pants=hexc('4a4a52'), hair=(hexc('e0e0e0'), 'flat'),
               glasses=hexc('8a6a2a'), seed=23)
NAN_CAP = dict(NAN, shirt=hexc('8a3ab0'), sleeve=hexc('8a3ab0'), stripe=hexc('f5cd30'))

SEATS = dict(gary=(-5.4, 0.0, math.pi / 2), theo=(-2.0, 4.3, math.pi), nan=(2.0, 4.3, math.pi), mum=(-2.0, -4.3, 0.0), grandad=(2.0, -4.3, 0.0),
             dad=(5.4, 0.0, -math.pi / 2))
CAST = dict(gary=GARY, theo=THEO, nan=NAN, mum=MUM, grandad=GRANDAD, dad=DAD)

def table(t, bird=True, eaten=0.0):
    out = dining_table(0, 0, 9, 5)
    for x, z in ((-1.8, 1.5), (1.8, 1.5), (-1.8, -1.5), (1.8, -1.5), (-3.4, 0), (3.4, 0)):
        out.append(cyl(M(T(x, 3.22, z), S(1.3, 0.08, 1.3)), WHITE))
    if bird:
        out += turkey(M(T(0, 3.2, 0), S(0.9)), eaten)
    out += [box(M(T(-1.0, 3.35, 0.9), S(0.9, 0.25, 0.6)), hexc('8a5a2a'), 0, 0.3)]  # gravy boat
    return out

def family(t, poses=None, skip=(), nan_style=NAN):
    poses = poses or {}
    items = []
    for k, (x, z, yaw) in SEATS.items():
        items += chair(x, z, yaw)
        if k in skip: continue
        p = dict(SITC, mouth='smile'); p.update(poses.get(k, {}))
        items += character(M(T(x, 0, z), Ry(yaw)), nan_style if k == 'nan' else CAST[k], p, t)
    return items

def dinner(t, poses=None, nan_style=NAN, bird=True):
    return lounge(t) + table(t, bird) + family(t, poses, nan_style=nan_style)

def seat_cam(k, dist=6.5, h=5.2, side=0.0, fov=40, look_h=4.4):
    x, z, yaw = SEATS[k]
    fx, fz = math.sin(yaw), math.cos(yaw)
    rx, rz = fz, -fx
    return dict(eye=(x + fx * dist + rx * side, h, z + fz * dist + rz * side), target=(x, look_h, z), fov=fov)

def nan_cam(t, d, side=0.6):
    k = ease(t / d)
    c = seat_cam('nan', dist=lerp(7.0, 6.0, k), h=5.4, side=side, fov=40)
    return c

def quote(text, t, t0, col=(140, 60, 160), size=86):
    return (ui.stamp(text, bg=col, size=size, rot=-3), 540, 500, 1.0, pop(t, t0))

def aura_tag(n, col=(140, 60, 160)):
    return ui.label_tag(f'AURA  {n:+,}', bg=col, fg=(255, 255, 255), size=58)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(-1.6, 0, 1.4), Ry(0.3)), NAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='open', eyes='wide' if sg > 0.6 else 'open',
                       hyaw=0.4, hpitch=0.2), t)
    items += character(M(T(1.4, 0, 1.6), Ry(-0.4)), THEO, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin', talk=0.6, rarm=(1.5, -0.6),
                       rprop=phone_prop((0.9, 0.3, 0.9))), t)
    c = cam_lerp(((0.5, 6.8, 16), (0, 3.8, 1.4)), ((0.4, 6.6, 14.5), (0, 3.9, 1.4)), sg, (46, 44))
    ov = [(ui.label_tag('CHRISTMAS EVE', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.7: ov.append((ui.stamp('BIG MISTAKE', bg=(200, 30, 40), size=90), 540, 560, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    socks = lambda h: [box(M(h, T(0, -0.2, 0.55), S(0.9, 0.5, 0.25)), hexc('ff9ac8'), 0, 0.3), box(M(h, T(0.3, -0.5, 0.55), S(0.4, 0.3, 0.25)), hexc('ff9ac8'), 0, 0.3)]
    items += character(M(T(-1.6, 0, 1.4), Ry(0.15)), NAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='tired',
                       rarm=(1.4, -0.2), rprop=socks if sg > 0.3 else (lambda h: gift(M(h, T(0, -0.3, 0.6)), hexc('2e8b3a'), s=0.6)),
                       talk=0.6 if sg > 0.65 else 0), t)
    c = cam_lerp(((-0.3, 6.2, 12.5), (-1.4, 4.0, 1.4)), ((-0.5, 6.0, 11), (-1.4, 4.1, 1.4)), sg, (42, 40))
    ov = [quote('THESE HAVE NO AURA', t, d * 0.65)] if sg > 0.65 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    poses = {k: dict(mouth='grin', eyes='happy') for k in SEATS}
    poses['nan'] = dict(mouth='open', talk=0.7 if 0.35 < sg < 0.7 else 0, rarm=(2.0, -0.4) if sg > 0.35 else (0.6, 0))
    poses['dad'] = dict(mouth='grin', brows='up' if sg > 0.4 else None)
    items = dinner(t, poses)
    c = cam_lerp(((9, 11, 14), (0, 3.4, 0)), ((7.5, 10.4, 12.5), (0, 3.5, 0)), sg, (50, 48))
    ov = [quote('THE TURKEY IS COOKED', t, d * 0.35)] if sg > 0.35 else []
    if sg > 0.75: ov.append((ui.label_tag('(TO BE FAIR… IT IS)', bg=(20, 20, 30), fg=(255, 255, 255), size=52), 540, 680))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s4(t, d, G):
    sg = t / d
    joke = sg < 0.4
    poses = dict(gary=dict(mouth='grin' if joke else 'shock', talk=0.7 if joke else 0, eyes='happy' if joke else 'wide', rarm=(1.6, -0.5) if joke else (0.6, 0)),
                 nan=dict(mouth='flat', eyes='tired', talk=0.6 if sg > 0.45 else 0))
    items = dinner(t, poses)
    c = seat_cam('gary', dist=7.0, h=5.8, side=0.8, fov=42) if joke else seat_cam('nan', dist=6.5, h=5.4, side=-0.6, fov=40)
    ov = []
    if sg > 0.45: ov.append(quote('NEGATIVE AURA, GARY', t, d * 0.45))
    if sg > 0.7: ov.append((aura_tag(-int(10000 * ease(min(1, (sg - 0.7) / 0.2))), (200, 30, 40)), 540, 680))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s5(t, d, G):
    sg = t / d
    poses = dict(grandad=dict(mouth='open', talk=0.6 if sg < 0.3 else 0, rarm=(1.3, 0.2)),
                 nan=dict(mouth='grin', eyes='wide', larm=(2.6, 0.3) if sg > 0.3 else (0.6, 0), rarm=(2.6, -0.3) if sg > 0.3 else (0.6, 0),
                          talk=0.8 if 0.3 < sg < 0.55 else 0))
    for k in ('gary', 'theo', 'mum', 'dad'):
        poses[k] = dict(mouth='shock' if sg > 0.4 else 'smile', eyes='wide' if sg > 0.4 else 'open')
    items = dinner(t, poses)
    c = cam_lerp(((2.0, 6.0, -3.0), (2.0, 4.3, 4.3)), ((2.0, 5.8, -2.0), (2.0, 4.4, 4.3)), sg, (46, 40))
    ov = [quote('6 7!', t, d * 0.3, size=130)] if sg > 0.3 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.02 if 0.3 < sg < 0.45 else 0)

def s6(t, d, G):
    sg = t / d
    poses = dict(mum=dict(mouth='open', talk=0.6 if sg < 0.4 else 0, brows='angry', rarm=(1.8, 0.4)),
                 nan=dict(mouth='flat', eyes='tired', talk=0.6 if sg > 0.5 else 0, rarm=(1.2, -0.3)))
    items = dinner(t, poses)
    c = seat_cam('mum', dist=6.5, h=5.4, side=0.7, fov=40) if sg < 0.45 else seat_cam('nan', dist=6.2, h=5.3, side=0.7, fov=38)
    ov = [quote("YOU'RE BEING DELULU, SUSAN", t, d * 0.5, size=70)] if sg > 0.5 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    poses = dict(theo=dict(mouth='grin', eyes='happy', rarm=(1.5, -0.5), rprop=phone_prop((0.9, 0.3, 0.9))))
    items = dinner(t, poses)
    c = seat_cam('theo', dist=6.0, h=5.2, side=0.8, fov=40, look_h=4.0)
    views = int(2_000_000 * ease(min(1, max(0, (sg - 0.3) / 0.6))))
    ov = [(ui.label_tag(f'VIEWS  {views:,}', bg=(220, 30, 60), fg=(255, 255, 255), size=64), 540, 440)] if sg > 0.25 else []
    if sg > 0.85: ov.append((ui.label_tag("BEFORE THE KING'S SPEECH", bg=(20, 20, 30), fg=(255, 210, 60), size=52), 540, 570))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def stairlift(t, k):
    out = [box(M(T(7.5, 0.1 + i * 0.75, -6 + i * 0.75), S(4, 0.2, 0.75)), hexc('8a6a4a')) for i in range(12)]
    out += [box(M(T(6.0, 0.5 + i * 0.75, -6 + i * 0.75), S(0.3, 0.3, 0.8)), hexc('b0b0b8')) for i in range(12)]
    y = 0.3 + k * 6; z = -6 + k * 6
    out += [box(M(T(6.6, y + 1.4, z), S(2.0, 0.3, 1.8)), hexc('e8e0d0')), box(M(T(6.6, y + 2.6, z - 0.8), S(2.0, 2.2, 0.3)), hexc('e8e0d0'))]
    return out, (6.6, y + 1.55, z)

def s8(t, d, G):
    sg = t / d
    k = ease(min(1, sg / 0.9))
    items = lounge(t, tree=False)
    st, (x, y, z) = stairlift(t, k)
    items += st
    items += character(M(T(x, y - 1.3, z + 0.1), Ry(-math.pi / 2 + 0.6)), NAN_CAP, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin', eyes='happy',
                       rarm=(2.0 + 0.3 * math.sin(t * 6), -0.8), larm=(0.4, 0.2)), t)
    c = cam((0.0, y + 4.5, z + 10.5), (5.4, y + 2.4, z), 50)
    ov = [(ui.label_tag('FOLLOWERS  50,000', bg=(140, 60, 160), fg=(255, 255, 255), size=60), 540, 420)]
    if sg > 0.45: ov.append((ui.stamp('SPONSORED: STAIRLIFTS', bg=(40, 160, 80), size=74), 540, 560, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(-1.6, 0, 1.4), Ry(0.5)), NAN_CAP, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin', eyes='happy', talk=0.6 if sg > 0.3 else 0,
                       rarm=(1.8, -0.7), hyaw=0.5), t)
    items += character(M(T(1.4, 0, 1.6), Ry(-0.4)), THEO, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='shock' if sg > 0.5 else 'flat', eyes='wide',
                       hyaw=-0.5), t)
    c = cam_lerp(((0.5, 6.4, 13.5), (0, 3.9, 1.4)), ((0.4, 6.2, 12), (0, 4.0, 1.4)), sg, (44, 42))
    ov = [(ui.label_tag('BOXING DAY', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.3: ov.append(quote("THAT'S VERY SIGMA OF YOU", t, d * 0.3, size=66))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(-1.6, 0, 1.4), Ry(0.3)), NAN_CAP, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin', talk=0.6, rarm=(1.5, -0.6),
                       rprop=phone_prop((0.9, 0.3, 0.9)), hyaw=0.4), t)
    items += character(M(T(1.4, 0, 1.6), Ry(-0.4)), THEO, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='open', eyes='wide', hyaw=-0.4, hpitch=0.2), t)
    c = cam_lerp(((0.5, 6.8, 16), (0, 3.8, 1.4)), ((0.4, 6.6, 14.5), (0, 3.9, 1.4)), sg, (46, 44))
    ov = [(ui.stamp('NO CAP.', bg=(140, 60, 160), size=110), 540, 500, 1.0, pop(t, d * 0.8))] if sg > 0.8 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] On Christmas Eve, my little cousin Theo taught Nan brainrot. [q] All of it. [fast] Aura, rizz, delulu, six seven. [flat] Three hours straight. [drama] Big mistake.", fn=s1,
         sfx=lambda d, v: [(d * 0.7, 'boom', 0.7)]),
    dict(say="[n] Christmas morning, Nan opens her present. [up] Fluffy socks. [n] She looks at them, and goes, [flat] these have no aura.", fn=s2, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.4), (d * 0.65, 'boom', 0.6)]),
    dict(say="[n] Dad brings out the turkey. [hype] Nan says, the turkey is cooked. [flat] Which, to be fair, it is.", fn=s3, music=0.8,
         sfx=lambda d, v: [(d * 0.35, 'ding', 0.6)]),
    dict(say="[n] Uncle Gary tells his one joke. [flat] Nan doesn't even look up. [drama] Negative aura, Gary.", fn=s4, music=0.5,
         sfx=lambda d, v: [(d * 0.45, 'boom', 0.6), (d * 0.7, 'sad_trombone', 0.5)]),
    dict(say="[n] Grandad asks for the gravy. [hype] Nan stands up and shouts, six seven! [n] Nobody knows why. [flat] Including Nan.", fn=s5, music=1.0,
         sfx=lambda d, v: [(d * 0.3, 'boom', 0.8)]),
    dict(say="[n] Mum tries to stop her. [q] Mum, please. [n] Nan says, [flat] you're being delulu, Susan.", fn=s6, music=0.6,
         sfx=lambda d, v: [(d * 0.5, 'boom', 0.6)]),
    dict(say="[n] Theo filmed the whole thing. [up] He posts it. [hype] Two million views before the King's speech. [n] Every comment says the same thing. [flat] Nan has more aura than me.", fn=s7, music=1.1,
         sfx=lambda d, v: [(d * 0.3, 'riser', 0.5), (d * 0.85, 'ding', 0.6)]),
    dict(say="[n] Now Nan has fifty thousand followers, [up] and her first brand deal. [flat] Stairlifts.", fn=s8, music=1.0,
         sfx=lambda d, v: [(d * 0.45, 'cash', 0.6)]),
    dict(say="[n] By Boxing Day, she's correcting Theo. [up] That's very sigma of you, sweetheart. [q] Theo has created a monster.", fn=s9, music=0.9),
    dict(say="[n] Next year, Nan is teaching Theo. [q] What would you teach your nan? [n] Comment below. [flat] No cap.", fn=s10, pad=1.4, music=1.0),
]
