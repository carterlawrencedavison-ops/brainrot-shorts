"""Short 26 — 'I got so mad': little brother takes the last pig in blanket. YOU CHOOSE: let it go, or get SO mad."""
import math, random
from common import *
from lib2 import *
from lib3 import *
from lib4 import pigs_blankets, roasties
import ui, choices as C
from v3 import lounge, lounge_env, MUM, DAD, NAN
from v8 import chair, BRO
from v19 import SITC, pop
from v21 import THEO, GRANDAD

OUTFILE = 'Short 26 - I Got So Mad.mp4'
HOOK = 'HE TOOK THE LAST PIG IN BLANKET'
HOOK_BG = (200, 40, 50)
MUSIC = 'xmas'; BPM = 118; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'happy'; SEED = 260
CAP_FIX = {'five hundred': '500', 'seventy seven': '77', 'Seventy seven': '77'}
HIGHLIGHT = ['mad.', 'mad', 'so', 'aura.', 'aura', 'wi-fi.', 'garden.', 'christmas.', 'cancelled', 'sleeve', 'you.', 'b.', 'a,', 'b,', 'fair.']

YOU = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), stripe=WHITE, pants=hexc('3a3f4a'), hair=(hexc('3a2a1a'), 'spiky'), seed=261)
SEATS = dict(you=(-5.4, 0.0, math.pi / 2), theo=(-2.0, 4.3, math.pi), nan=(2.0, 4.3, math.pi), mum=(-2.0, -4.3, 0.0), grandad=(2.0, -4.3, 0.0),
             dad=(5.4, 0.0, -math.pi / 2))
CAST = dict(you=YOU, theo=THEO, nan=NAN, mum=MUM, grandad=GRANDAD, dad=DAD)
PIG_HAND = lambda h: [cyl(M(h, T(0, -0.25, 0.5), Rx(math.pi / 2), S(0.3, 0.7, 0.3)), hexc('b0603a')),
                      box(M(h, T(0, -0.25, 0.5), S(0.42, 0.34, 0.4)), hexc('d9a860'))]

def table(t, pigs=1, glow=0.0):
    out = dining_table(0, 0, 9, 5)
    for x, z in ((-1.8, 1.5), (1.8, 1.5), (-1.8, -1.5), (1.8, -1.5), (-3.4, 0), (3.4, 0)):
        out.append(cyl(M(T(x, 3.22, z), S(1.3, 0.08, 1.3)), WHITE))
    out += pigs_blankets(M(T(0, 3.2, 0)), 8, pigs)
    out += roasties(M(T(1.6, 3.2, -0.2), S(0.7)))
    if glow:
        for i in range(6):
            a = t * 1.6 + i * math.pi / 3
            out.append(box(M(T(0.9 * math.cos(a), 4.0 + 0.2 * math.sin(t * 3 + i), 0.9 * math.sin(a)), S(0.12)), (1, 0.9, 0.5), 1.0))
    return out

def family(t, poses=None, skip=()):
    poses = poses or {}
    items = []
    for k, (x, z, yaw) in SEATS.items():
        items += chair(x, z, yaw)
        if k in skip: continue
        p = dict(SITC, mouth='smile'); p.update(poses.get(k, {}))
        items += character(M(T(x, 0, z), Ry(yaw)), CAST[k], p, t)
    return items

def dinner(t, poses=None, pigs=1, glow=0.0, skip=()):
    return lounge(t) + table(t, pigs, glow) + family(t, poses, skip)

def seat_cam(k, dist=7.5, h=5.6, side=0.0, fov=42, look_h=4.3):
    x, z, yaw = SEATS[k]
    dist *= 1.25; h = 5.4; side *= 1.2; look_h = 4.6
    fx, fz = math.sin(yaw), math.cos(yaw)
    rx, rz = fz, -fx
    return dict(eye=(x + fx * dist + rx * side, h, z + fz * dist + rz * side), target=(x, look_h, z), fov=fov)

def wide(t, d):
    return cam_lerp(((10, 12, 16), (0, 3.2, 0)), ((9, 11.5, 14.5), (0, 3.3, 0)), t / d, (50, 48))

def aura_tag(n):
    col = (60, 160, 90) if n >= 0 else (200, 40, 50)
    return ui.label_tag(f'AURA  {n:+,}', bg=col, fg=(255, 255, 255), size=60)

def mad_meter(k):
    w = 760
    img = ui.rounded(w, 120, 30, (20, 20, 30, 235), (255, 255, 255, 255), 5)
    from PIL import ImageDraw
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle((20, 50, 20 + int((w - 40) * min(1, k)), 100), 20, fill=(int(255), int(200 * (1 - k)), 40))
    dr.text((w / 2, 28), 'MAD METER', font=ui.font(34), fill=(255, 255, 255), anchor='mm')
    return img

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    took = sg > 0.38
    poses = dict(you=dict(rarm=(1.5, 0.1) if 0.15 < sg < 0.45 else (0.5, 0), mouth='grin' if not took else 'shock', eyes='open' if not took else 'wide'),
                 theo=dict(rarm=(1.7, -0.1) if took else (0.5, 0), rprop=PIG_HAND if 0.38 < sg < 0.8 else None, mouth='grin', eyes='happy' if sg > 0.6 else 'open',
                           hyaw=0.6 if sg > 0.5 else 0))
    items = dinner(t, poses, pigs=0 if took else 1, glow=0.0 if took else 0.6)
    if sg < 0.35:
        k = ease(sg / 0.35)
        c = dict(eye=(lerp(5, 2.4, k), lerp(8, 5.6, k), lerp(6, 3.0, k)), target=(0, 3.6, 0), fov=lerp(46, 36, k))
    else:
        c = seat_cam('theo', dist=7.0, h=5.6, side=-1.0, fov=42)
    ov = [(ui.label_tag('1 PIG IN BLANKET LEFT', bg=(200, 40, 50), fg=(255, 255, 255), size=56), 540, 560)] if sg < 0.38 else []
    if sg > 0.8: ov.append((ui.stamp('ONE BITE.', bg=(20, 20, 30), size=100), 540, 520, 1.0, pop(t, d * 0.8)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.02 if 0.38 < sg < 0.45 else 0)

def s2(t, d, G):
    sg = t / d
    poses = dict(you=dict(mouth='flat', brows='angry', eyes='open'), theo=dict(mouth='grin', eyes='happy'))
    items = dinner(t, poses, pigs=0)
    c = seat_cam('you', dist=7.5, h=5.8, side=0.8, fov=42)
    ov = [C.choice_ov(t, d, 'Your brother ate the last one. What do you do?', 'Let it go. You have aura.', 'Get SO mad.', t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, nocap=False, cap_y=1700, vig=0.35)

def s3(t, d, G):
    sg = t / d
    calm = sg < 0.62
    poses = dict(you=dict(mouth='smile', eyes='closed' if calm else 'wide', larm=(0.9, 0.5), rarm=(0.9, -0.5)),
                 nan=dict(mouth='grin', eyes='happy', talk=0.6 if 0.3 < sg < 0.6 else 0),
                 theo=dict(mouth='grin', rarm=(1.7, -0.1) if not calm else (0.5, 0), rprop=(lambda h: [ball(M(h, T(0, -0.25, 0.5), S(0.4)), hexc('e8b04a'))]) if not calm else None))
    items = dinner(t, poses, pigs=0)
    c = seat_cam('you', dist=7.0, h=5.6, side=0.6, fov=40) if calm else seat_cam('theo', dist=7.0, h=5.6, side=-0.8, fov=42)
    ov = [C.banner_ov(t, 'A', 'You let it go')]
    if sg > 0.12: ov.append((aura_tag(int(500 * ease(min(1, (sg - 0.12) / 0.25)))), 540, 520))
    if not calm: ov.append((ui.stamp('HE TOOK YOUR ROASTIE TOO', bg=(200, 40, 50), size=66), 540, 640, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def router(m, t, spark=0.0):
    out = [box(M(m, T(0, 0.3, 0), S(1.4, 0.5, 0.9)), (0.12, 0.12, 0.14)), box(M(m, T(-0.4, 0.95, -0.3), S(0.1, 0.9, 0.1)), (0.12, 0.12, 0.14)),
           box(M(m, T(0.4, 0.95, -0.3), S(0.1, 0.9, 0.1)), (0.12, 0.12, 0.14))]
    for i in range(4):
        on = spark < 0.5 and int(t * 6 + i) % 2 == 0
        out.append(box(M(m, T(-0.45 + i * 0.3, 0.35, 0.46), S(0.12, 0.08, 0.04)), (0.2, 1, 0.3) if on else (0.1, 0.1, 0.1), 1.0 if on else 0))
    return out

def s4(t, d, G):
    sg = t / d
    k = 0 if sg < 0.3 else (1 if sg < 0.58 else 2)
    ov = [C.banner_ov(t, 'B', 'You got SO mad')]
    ov.append((mad_meter(min(1, sg * 1.3)), 540, 520))
    if k == 0:  # unplug the wifi
        items = lounge(t) + [box(M(T(-6, 1.6, -9), S(3, 3.2, 1.5)), hexc('7a5a3a'))] + router(M(T(-6, 3.2, -9)), t, spark=1 if sg > 0.18 else 0)
        items += character(M(T(-4.2, 0, -6.8), Ry(-2.4)), YOU, dict(mouth='flat', brows='angry', rarm=(1.8, 0.2), larm=(0.3, 0),
                           rprop=(lambda h: [box(M(h, T(0, -0.3, 0.5), S(0.2, 0.2, 0.5)), (0.95, 0.95, 0.95)), box(M(h, T(0, -0.3, 1.3), S(0.06, 0.06, 1.4)), (0.1, 0.1, 0.1))])
                           if sg > 0.15 else None), t)
        items += character(M(T(3, 0, 2), Ry(-0.8)), THEO, dict(mouth='shock', eyes='wide', rarm=(1.3, -0.2), rprop=phone_prop((0.9, 0.95, 1.0))), t)
        c = cam_lerp(((2, 7.5, 10), (-3, 3.4, -5)), ((1.6, 7.2, 9), (-3, 3.5, -5)), sg / 0.3, (48, 46))
        ov.append((ui.stamp('WI-FI: GONE', bg=(30, 30, 40), size=86), 540, 660, 1.0, pop(t, d * 0.15)))
        e = lounge_env(t)
    elif k == 1:  # tree in the garden
        items = snowy_garden(t) + tree_pine(1.5, 2.5, 0.9, lights=True, t=t, snow=False)
        items += character(M(T(-2, 0, 3), Ry(0.5)), YOU, dict(mouth='flat', brows='angry', larm=(2.6, 0.4), rarm=(2.6, -0.4)), t)
        c = cam_lerp(((3, 6.5, 16), (0, 4.2, 2)), ((2.6, 6.3, 14.5), (0, 4.3, 2)), (sg - 0.3) / 0.28, (48, 46))
        ov.append((ui.stamp('TREE: IN THE GARDEN', bg=(40, 130, 70), size=76), 540, 660, 1.0, pop(t, d * 0.3)))
        e = env(WINTER_DAY)
    else:  # cancelled
        items = dinner(t, {k_: dict(mouth='shock', eyes='wide') for k_ in SEATS} | dict(you=dict(mouth='flat', brows='angry', larm=(2.8, 0.3), rarm=(2.8, -0.3))), pigs=0)
        c = wide(t, d)
        ov.append((ui.stamp('CHRISTMAS: CANCELLED', bg=(200, 40, 50), size=84, rot=-6), 540, 780, 1.0, pop(t, d * 0.6)))
        e = lounge_env(t)
    return dict(items=items, cam=c, env=e, ov=ov, shake=0.025 if k == 2 else 0.006 * k)

def s5(t, d, G):
    sg = t / d
    poses = dict(you=dict(mouth='flat', brows='angry'), theo=dict(mouth='flat', eyes='wide'))
    items = dinner(t, poses, pigs=0)
    c = wide(t, d)
    ov = [C.poll_ov(t, d, 23, 77, t0=0.1)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.4, cap_y=1660)

def s6(t, d, G):
    sg = t / d
    poses = dict(nan=dict(mouth='flat', brows='angry', talk=0.6, rarm=(1.6, -0.4)), dad=dict(mouth='sad', tear=True, eyes='closed', brows='sad', hpitch=0.4),
                 you=dict(mouth='flat', brows='angry'), theo=dict(mouth='flat'))
    items = dinner(t, poses, pigs=0)
    items += [box(M(T(4.0, 3.35, 0.9), S(0.9, 0.25, 0.6)), hexc('8a5a2a'), 0, 0.3)]
    c = seat_cam('nan', dist=7.5, h=5.8, side=-1.2, fov=46) if sg < 0.5 else seat_cam('dad', dist=7.5, h=5.8, side=0.6, fov=42)
    return dict(items=items, cam=c, env=lounge_env(t, warm=0.8))

def s7(t, d, G):
    sg = t / d
    reveal = sg > 0.35
    poses = dict(theo=dict(mouth='grin', eyes='happy', rarm=(1.6, -0.6) if reveal else (0.4, 0), rprop=PIG_HAND if reveal else None, talk=0.5 if reveal else 0),
                 you=dict(mouth='shock' if reveal else 'flat', eyes='wide' if reveal else 'open', brows='up' if reveal else 'angry'))
    items = dinner(t, poses, pigs=0)
    c = cam_lerp(((-5.0, 7.4, 13.5), (-2.2, 3.9, 3.6)), ((-4.6, 7.1, 12.2), (-2.2, 4.0, 3.6)), sg, (44, 42))
    ov = []
    if reveal: ov.append((ui.stamp('HIDDEN IN HIS SLEEVE', bg=(224, 160, 48), fg=(20, 20, 20), size=72), 540, 470, 1.0, pop(t, d * 0.35)))
    if sg > 0.75: ov.append((ui.label_tag('FOR YOU 🥺'.replace(' 🥺', ''), bg=(60, 160, 90), fg=(255, 255, 255), size=64), 540, 620))
    return dict(items=items, cam=c, env=lounge_env(t))

def s8(t, d, G):
    sg = t / d
    eat = sg > 0.62
    poses = dict(you=dict(mouth='sad' if not eat else 'grin', eyes='tired' if not eat else 'happy', brows='sad' if not eat else None, tear=0.3 < sg < 0.62,
                          rarm=(1.6, -0.1), rprop=PIG_HAND if not eat else None, hyaw=0.5 if 0.2 < sg < 0.45 else 0),
                 theo=dict(mouth='grin', eyes='happy'))
    items = dinner(t, poses, pigs=0)
    c = seat_cam('you', dist=6.8, h=5.6, side=0.4, fov=38)
    ov = [(aura_tag(-200 if not eat else 1000), 540, 420)] if sg > 0.3 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    poses = {k: dict(mouth='grin', eyes='happy') for k in SEATS}
    items = dinner(t, poses, pigs=0)
    c = wide(t, d)
    ov = [(C.choice_card('A or B? Comment below', 'Let it go', 'Get SO mad', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1700)

SHOTS = [
    dict(say="[n] Christmas dinner. One pig in blanket left. [up] You reach for it, [drama] and your little brother takes it. [n] He looks you dead in the eye, [flat] and eats it in one bite. [q] No warning? [flat] No remorse.", fn=s1,
         sfx=lambda d, v: [(d * 0.38, 'whoosh', 0.6), (d * 0.8, 'boom', 0.7)]),
    dict(say="[up] So what do you do? [n] A, let it go, you've got aura. [hype] Or B, get SO mad. [up] Lock it in. [fast] Three, two, one.", fn=s2, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d * 0.5 + i * 0.6, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [up] you stay calm. Plus five hundred aura! [up] Grandad gives you a nod of respect. [n] Nan says you're so mature. [flat] Then your brother takes your roast potato too.", fn=s3,
         music=0.7, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.15, 'ding', 0.6), (d * 0.62, 'sad_trombone', 0.5)]),
    dict(say="[n] If you picked B, [hype] you got SO mad. [fast] You got so mad you unplugged the Wi-Fi. [up] So mad you put the Christmas tree in the garden. [drama] So mad you cancelled Christmas.", fn=s4,
         music=1.1, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.15, 'power_down', 0.6), (d * 0.3, 'thud', 0.6), (d * 0.6, 'boom', 0.9)]),
    dict(say="[n] Seventy seven percent of you picked B. [q] And honestly? [flat] Fair. [n] The mad meter has never been this full.", fn=s5, music=0.6, sfx=[(0.2, 'riser', 0.4)]),
    dict(say="[n] So, Christmas is cancelled. [up] Nan is furious. [flat] Dad is crying into the gravy. [n] Grandad is eating cereal.", fn=s6, music=0.4),
    dict(say="[n] Then your brother reveals, [up] he had a second pig in blanket hidden in his sleeve the whole time. [hype] For you.", fn=s7, music=0.8,
         sfx=lambda d, v: [(d * 0.35, 'ding', 0.7)]),
    dict(say="[n] You look at it. [whisper] You look at him. [sad] You've never felt so bad. [flat] You eat it anyway.", fn=s8, music=0.5,
         sfx=lambda d, v: [(d * 0.62, 'pop', 0.5)]),
    dict(say="[q] A or B? Comment below. [n] If you picked A, [up] you've got more aura than me. [flat] I got so mad, I made this video.", fn=s9, pad=1.5, music=1.0),
]
