"""Short 14 — '2026 is the new 2016': cousin Zane brings back every 2016 trend at Christmas."""
import math
from common import *
from lib2 import *
from lib3 import cabbage
from lib4 import *
import ui
from PIL import ImageDraw
from v3 import lounge, lounge_env, MUM, DAD, NAN, SIS, dog
from v8 import chair

OUTFILE = 'Short 14 - 2026 Is The New 2016.mp4'
HOOK = '2026 IS THE NEW 2016 (APPARENTLY)'
HOOK_BG = (230, 60, 140)
MUSIC = 'trap'; BPM = 132; MUSIC_GAIN = 0.15
EXPRESSIVE = True; SEED = 140
CAP_FIX = {'twenty twenty six': '2026', 'twenty sixteen': '2016'}
HIGHLIGHT = ['2016.', '2016', 'landed!', 'nan.', 'cold.', 'challenge!', 'froze.', 'turkey.', 'impressive.', 'moves.', 'views.', 'dabbed.']

ZANE = dict(skin=SKIN2, shirt=hexc('ff5aa5'), sleeve=hexc('ff5aa5'), pants=hexc('3a6ea5'), shoes=WHITE, hat=('cap', hexc('2bd1c4')),
            hair=(hexc('111111'), 'flat'), seed=1)

ASIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
SEATS = dict(mum=(-2.0, -4.3, 0.0), dad=(2.0, -4.3, 0.0), nan=(2.0, 4.3, math.pi), sis=(-2.0, 4.3, math.pi))

def table(t, poses=None, turkey_eaten=0.0, bottle_k=None, skip=()):
    poses = poses or {}
    items = lounge(t) + dining_table(0, 0)
    items += turkey(M(T(0, 3.2, 0)), turkey_eaten) + roasties(M(T(2.4, 3.2, 1.2))) + sprouts(M(T(-2.4, 3.2, -1.2)))
    cast = dict(mum=MUM, dad=DAD, nan=NAN, sis=SIS)
    for k, (x, z, yaw) in SEATS.items():
        if k in skip: continue
        p = dict(ASIT, mouth='flat'); p.update(poses.get(k, {}))
        items += chair(x, z, yaw) + character(M(T(x, 0, z), Ry(yaw)), cast[k], p, t)
    if bottle_k is not None:
        items += bottle_flip(M(T(-2.2, 3.2, 1.4)), bottle_k)
    return items

def wide(t, d):
    return cam_lerp(((0, 10, 17), (0, 3.6, 0)), ((0, 9.4, 15), (0, 3.8, 0)), t / d, (50, 48))

def s1(t, d, G):
    items = lounge(t)
    items += character(M(T(0, 0, 2), Ry(0.2)), ZANE, dict(mouth='grin', eyes='wide', larm=(2.6, 0.4) if t > d * 0.55 else (0.3, 0), rarm=(2.6, 0.4) if t > d * 0.55 else (0.3, 0),
                                                          jump=0.4 * abs(math.sin(t * 6)) if t > d * 0.55 else 0), t)
    c = cam_lerp(((1.5, 6, 14), (0, 4.0, 2)), ((1.0, 5.6, 11.5), (0, 4.2, 2)), t / d, (46, 42))
    ov = [(ui.stamp('2026 = 2016 ???', bg=(230, 60, 140), size=96), 540, 640, min(1, t / 0.2))] if t < d * 0.5 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    k = ease((sg - 0.35) / 0.25)
    landed = sg > 0.6
    items = table(t, bottle_k=k if sg > 0.35 else 0.0, poses=dict(mum=dict(mouth='flat', eyes='wide' if landed else 'open'), dad=dict(mouth='flat', eyes='tired')))
    zroot = M(T(-2.2, 0, 3.6), Ry(math.pi))
    items += character(zroot, ZANE, dict(mouth='open' if landed else 'grin', talk=1.0 if landed else 0,
                                         rarm=(1.6, 0) if sg < 0.36 else ((2.7, 0.4) if landed else (0.9, 0)), larm=(2.7, 0.4) if landed else (0.3, 0),
                                         jump=0.5 * abs(math.sin(t * 8)) if landed else 0), t)
    c = cam_lerp(((-6.5, 7, -3.5), (-2.2, 4.0, 2.0)), ((-6.0, 6.6, -2.8), (-2.2, 4.2, 2.0)), sg, (48, 46))
    ov = [(ui.stamp('BOTTLE FLIP', bg=(40, 170, 70), size=90), 540, 470, 1.0, 1 + 0.3 * (1 - eout((sg - 0.6) * d / 0.25)))] if landed else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    dab = sg > 0.2
    items = table(t, poses=dict(nan=dict(mouth='flat', eyes='open', brows='angry' if sg > 0.45 else None)))
    zroot = M(T(4.6, 0, 6.5), Ry(-2.6))
    items += character(zroot, ZANE, dab_pose() if dab else dict(mouth='grin'), t)
    if sg < 0.45:
        c = cam((9.0, 6.6, 1.5), (4.4, 4.4, 6.0), 46)
    else:
        c = cam((2.0, 5.3, -1.6), (2.0, 4.6, 4.3), 40)
    return dict(items=items, cam=c, env=lounge_env(t), ov=[(ui.stamp('THE DAB', bg=(30, 30, 40), size=90), 540, 470)] if dab and sg < 0.45 else [])

def s4(t, d, G):
    sg = t / d
    items = snowy_garden(t)
    x = -6 + (t * 2.2) % 12
    sick = sg > 0.75
    items += character(M(T(x, 0, 2), Ry(math.pi / 2)), ZANE, dict(walk=0.0 if sick else 0.8, phase=t * 6, rarm=(1.3, -0.2), hpitch=0.3,
                                                                    mouth='sad' if sick else 'grin', eyes='tired' if sick else 'open',
                                                                    rprop=phone_prop((0.4, 0.9, 0.5)), sweat=sick), t)
    c = cam((x + 1, 5.5, 13), (x, 3.6, 2), 46)
    ov = [(ui.label_tag('TIME OUTSIDE: 2 HOURS', bg=(255, 255, 255), size=50), 540, 470)]
    if sick:
        ov.append((ui.stamp('CAUGHT: 1 COLD', bg=(60, 120, 200), size=80), 540, 640))
    return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(x, 0, 2), shadow_size=16), ov=ov)

def s5(t, d, G):
    sg = t / d
    up = ease(t / 0.6)
    items = table(t, poses=dict(mum=dict(mouth='flat', eyes='wide', hyaw=0.5), dad=dict(mouth='flat', eyes='wide', hyaw=-0.5)))
    items += chair(-5.2, 0.5, math.pi / 2)
    items += character(M(T(-5.2, 1.3 * up, 0.5), Ry(math.pi / 2)), ZANE, dict(mouth='open', talk=1.0 if sg > 0.55 else 0, larm=(2.8, 0.3), rarm=(2.8, 0.3)), t)
    c = cam_lerp(((0.5, 6.8, 4.5), (-5.2, 5.4, 0.5)), ((0.0, 6.6, 4.0), (-5.2, 5.6, 0.5)), sg, (48, 44))
    ov = [(ui.stamp('MANNEQUIN CHALLENGE', bg=(230, 60, 140), size=80), 540, 470, 1.0, 1 + 0.3 * (1 - eout((sg - 0.55) * d / 0.25)))] if sg > 0.55 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

FROZEN = dict(mum=dict(mouth='open', eyes='wide', rarm=(1.5, -0.2), rprop=lambda h: [box(M(h, T(0, -0.1, 0.5), Rx(-0.8), S(0.5, 1.4, 0.5)), hexc('7a2b3a'))]),
              dad=dict(mouth='grin', eyes='open', rarm=(1.4, 0), larm=(1.4, 0), rprop=lambda h: [box(M(h, T(0, -0.1, 0.8), S(0.1, 0.25, 1.6)), hexc('c0c6cc'), 0.2)]),
              nan=dict(mouth='open', eyes='open', larm=(1.6, 0.6), rarm=(0.4, 0)),
              sis=dict(mouth='grin', eyes='closed', rarm=(2.0, -0.2), rprop=lambda h: [ball(M(h, T(0, -0.1, 0.5), S(0.45)), hexc('5aa83e'))]))

def frozen_scene(t, eaten=0.0, dog_on=None):
    items = table(t, poses=FROZEN, turkey_eaten=eaten)
    items += chair(-5.2, 0.5, math.pi / 2) + character(M(T(-5.2, 1.3, 0.5), Ry(math.pi / 2)), ZANE, dict(mouth='open', larm=(2.8, 0.3), rarm=(2.8, 0.3)), 0.0)
    if dog_on is not None:
        items += dog_on
    return items

def s6(t, d, G):
    sg = t / d
    items = frozen_scene(0.0) if sg > 0.25 else table(t, poses=dict(mum=dict(mouth='grin', talk=0.5)))
    if sg <= 0.25:
        items += chair(-5.2, 0.5, math.pi / 2) + character(M(T(-5.2, 1.3, 0.5), Ry(math.pi / 2)), ZANE, dict(mouth='open', larm=(2.8, 0.3), rarm=(2.8, 0.3)), t)
    c = orbit((0, 3, 0), 13, 6, 0.3 + t * 0.25, 50, th=1.5)
    labels = ['MUM: MID-POUR', 'DAD: MID-CARVE', 'NAN: MID-SENTENCE']
    k = 0 if sg < 0.5 else (1 if sg < 0.72 else 2)
    ov = [(ui.label_tag(labels[k], bg=(255, 255, 255), size=52), 540, 470)] if sg > 0.32 else []
    return dict(items=items, cam=c, env=lounge_env(0.0), ov=ov)

def s7(t, d, G):
    items = frozen_scene(0.0)
    c = orbit((0, 3, 0), 12, 5.5, -1.3 + t * 0.25, 50, th=1.5)
    secs = int(30 + t / d * 30)
    ov = [(ui.label_tag(f'FROZEN: 0:{secs:02d}' if secs < 60 else 'FROZEN: 1:00', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(0.0), ov=ov)

def s8(t, d, G):
    sg = t / d
    if sg < 0.35:
        x = lerp(9, 4, ease(sg / 0.35)); y = 0; yaw = -math.pi / 2; wag = 1.0; eat = 0.0
    elif sg < 0.55:
        k = ease((sg - 0.35) / 0.2); x = lerp(4, 1.2, k); y = 3.25 * math.sin(math.pi * min(1, k * 1.2)) if k < 0.85 else 3.25; yaw = -math.pi / 2; wag = 1.0; eat = 0.0
        y = max(y, 3.25 * k)
    else:
        x = 1.2; y = 3.25; yaw = -math.pi / 2; wag = 1.0; eat = ease((sg - 0.6) / 0.35)
    d_items = dog(M(T(x, y, 0.3), Ry(yaw)), t, wag=wag)
    items = frozen_scene(0.0, eat, d_items)
    c = cam_lerp(((7, 7, 11), (1, 3.6, 0)), ((6, 6.6, 9.5), (1, 3.8, 0)), sg, (48, 44))
    return dict(items=items, cam=c, env=lounge_env(0.0), shake=0.03 if sg > 0.6 else 0)

def views_card():
    w, h = 820, 360
    img = ui.rounded(w, h, 40, (18, 18, 22, 245), (255, 255, 255, 80), 4)
    d = ImageDraw.Draw(img)
    d.text((48, 40), 'mannequin challenge xmas 2026', font=ui.font(44, 2), fill=(255, 255, 255))
    d.text((48, 120), '2.1M views', font=ui.font(110, 1), fill=(255, 90, 160))
    d.text((48, 270), 'top comment: "the DOG"', font=ui.font(40, 3), fill=(200, 200, 210))
    return ui.drop_shadow(img)

_VC = None
def s9(t, d, G):
    global _VC
    if _VC is None: _VC = views_card()
    items = table(t, poses=dict(mum=dict(mouth='sad', eyes='tired'), dad=dict(mouth='sad', eyes='tired', rarm=(1.4, 0), rprop=FROZEN['dad']['rprop']),
                                nan=dict(mouth='flat', brows='angry'), sis=dict(mouth='sad')), turkey_eaten=1.0)
    items += dog(M(T(1.2, 3.25, 0.3), Ry(-math.pi / 2)), t, wag=1.0)
    items += chair(-5.2, 0.5, math.pi / 2) + character(M(T(-5.2, 0, 0.5), Ry(math.pi / 2)), ZANE, dict(mouth='grin', eyes='happy', rarm=(1.3, -0.2), rprop=phone_prop((0.9, 0.95, 1.0))), t)
    c = wide(t, d)
    ov = [(_VC, 540, 600, min(1, t / 0.25), 0.9)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1500)

def s10(t, d, G):
    items = table(t, poses=dict(mum=dict(mouth='flat'), dad=dict(mouth='flat'), nan=dict(mouth='flat', brows='angry'), sis=dict(mouth='flat')), turkey_eaten=1.0)
    items += character(M(T(-5.2, 0, 0.5), Ry(math.pi / 2 - 0.6)), ZANE, dab_pose(), t)
    c = cam_lerp(((-1, 6.5, 8.5), (-5.2, 4.4, 0.5)), ((-1.5, 6.2, 7.5), (-5.2, 4.6, 0.5)), t / d, (48, 44))
    ov = [(ui.stamp('VERY 2016', bg=(230, 60, 140), size=110), 540, 470, min(1, t / 0.2), 1 + 0.3 * (1 - eout(t / 0.3)))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] My cousin Zane heard that twenty twenty six is the new twenty sixteen. [drama] He took it way too seriously. [up] He even bought a selfie stick.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] He turned up to Christmas with a water bottle, [up] flipped it onto the table, [hype] and it landed! [n] He screamed for three minutes.", fn=s2,
         sfx=lambda d, v: [(d * 0.35, 'whoosh', 0.6), (d * 0.6, 'thud', 0.8), (d * 0.62, 'cheer', 0.5)]),
    dict(say="[n] Then he dabbed. | [flat] At Nan. [n] Nan has not spoken to him since.", fn=s3, pad=0.6, sfx=lambda d, v: [(d * 0.25, 'whoosh', 0.6), (d * 0.6, 'scratch', 0.7)]),
    dict(say="[n] He walked round the garden for two hours with his phone out, [up] trying to catch cartoon monsters. [fast] The app doesn't even work like that anymore. [flat] He caught a cold.", fn=s4,
         sfx=lambda d, v: [(d * 0.75, 'sad_trombone', 0.5)]),
    dict(say="[n] Then, right before dinner, he jumped on a chair and shouted, [hype] mannequin challenge!", fn=s5, music=1.1,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.8)]),
    dict(say="[n] And the whole family... | [drama] froze. [up] Mum, mid-pour. Dad, mid-carve. [flat] Nan, mid-sentence.", fn=s6, music=0.0,
         sfx=lambda d, v: [(d * 0.25, 'snap', 0.7)]),
    dict(say="[n] Thirty seconds. One minute. | [whisper] Nobody moves. [n] Honestly, it's really impressive. [fast] Dad's arm is shaking.", fn=s7, music=0.0),
    dict(say="[n] And while everyone was frozen, [drama] the dog walked in, | [hype] jumped on the table, [n] and ate the entire turkey.", fn=s8, music=0.3,
         sfx=lambda d, v: [(d * 0.45, 'whoosh', 0.6), (d * 0.55, 'thud', 0.6), (d * 0.65, 'pop', 0.4), (d * 0.75, 'pop', 0.4), (d * 0.85, 'pop', 0.4)]),
    dict(say="[n] Zane got it all on video. [up] Two million views. [flat] Nobody got any turkey. [n] The dog has more followers than all of us now.", fn=s9, music=1.0,
         sfx=lambda d, v: [(0.1, 'cash', 0.6), (d - 1.2, 'sad_trombone', 0.4)]),
    dict(say="[punch] Honestly? Very twenty sixteen. [n] Comment the twenty sixteen trend you'd bring back.", fn=s10, pad=1.3, music=1.1,
         sfx=[(0, 'pop', 0.6)]),
]
