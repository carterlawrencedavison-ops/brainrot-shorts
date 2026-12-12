"""Short 22 — Office Secret Santa: Kev draws the boss. Ten pound limit. He buys a cactus called Gerald."""
import math, random, functools
from common import *
from lib2 import *
from lib3 import *
import ui
from v19 import pop

OUTFILE = 'Short 22 - Secret Santa Gerald.mp4'
HOOK = 'I GOT THE BOSS IN SECRET SANTA'
HOOK_BG = (40, 120, 70)
MUSIC = 'xmas'; BPM = 108; MUSIC_GAIN = 0.15
EXPRESSIVE = True; SEED = 220
CAP_FIX = {'Ten pound': '£10', 'ten pound': '£10', 'twenty minutes': '20 minutes'}
HIGHLIGHT = ['gerald.', 'gerald', 'boss.', 'boats?', 'silence.', 'signed.', 'cacti.', 'kev.', 'kev', 'lying.', 'before.', 'watching.']

KEV = dict(skin=SKIN, shirt=hexc('7aa6d9'), sleeve=hexc('7aa6d9'), tie=hexc('2b2f3a'), pants=hexc('3a3f4a'), hair=(hexc('3a2a1a'), 'spiky'), seed=1)
BOSS = dict(skin=SKIN, shirt=hexc('2b2f3a'), sleeve=hexc('2b2f3a'), tie=hexc('c8283a'), jacket=hexc('2b2f3a'), pants=hexc('2b2f3a'),
            hair=(hexc('a0a0a0'), 'flat'), glasses=hexc('111111'), scale=1.12, seed=2)
SARAH = dict(skin=SKIN2, shirt=hexc('d06a9a'), pants=hexc('3a3a4a'), hair=(hexc('111111'), 'long'), seed=3)
DEV = dict(skin=SKIN3, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('3a3f4a'), hair=(hexc('111111'), 'curly'), seed=4)

def cactus(m, s=1.0, face=False, badge=False):
    out = [cyl(M(m, T(0, 0.35 * s, 0), S(0.8 * s, 0.7 * s, 0.8 * s)), hexc('c0603a')),
           box(M(m, T(0, 1.2 * s, 0), S(0.45 * s, 1.3 * s, 0.45 * s)), hexc('3f9a4a'), 0, 0.2),
           box(M(m, T(0.35 * s, 1.3 * s, 0), S(0.3 * s, 0.25 * s, 0.25 * s)), hexc('3f9a4a'), 0, 0.1),
           box(M(m, T(0.45 * s, 1.55 * s, 0), S(0.22 * s, 0.5 * s, 0.22 * s)), hexc('3f9a4a'), 0, 0.1),
           ball(M(m, T(0, 1.9 * s, 0), S(0.22 * s)), hexc('ff5a8a'))]
    if face:
        out += [box(M(m, T(sx * 0.1 * s, 1.45 * s, 0.24 * s), S(0.06 * s, 0.09 * s, 0.02)), (0.05, 0.05, 0.05)) for sx in (-1, 1)]
    if badge:
        out.append(box(M(m, T(0, 0.9 * s, 0.25 * s), S(0.35 * s, 0.18 * s, 0.03)), WHITE, 0.2, 0.01))
    return out

def cactus_hand(h):
    return cactus(M(h, T(0, -0.55, 0.3), Rx(1.74), T(0, -0.2, -0.2)), 0.85, face=True)

def office(t):
    items = room(floor=hexc('6a6f78'), wall=hexc('dfe3e8'), wall2=hexc('cfd5dc'), w=26, d=22, h=11)
    for i in range(4):  # windows
        items.append(box(M(T(-9 + i * 6, 6.5, -10.6), S(4.5, 3.5, 0.1)), (0.75, 0.85, 1.0), 0.9, 0.02))
    for i in range(14):  # tinsel
        cols = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)]
        items.append(ball(M(T(-12 + i * 1.8, 9.6 - 0.3 * math.sin(i * 1.4), -10.5), S(0.35)), cols[(i + int(t * 2)) % 4], 0.9))
    for x, z in ((-6, -5), (0, -5), (6, -5), (-6, 1), (6, 1)):
        items += desk(x, z)
    items += tree_pine(10, -7, 1.0, lights=True, t=t)
    return items

def desk(x, z):
    return [box(M(T(x, 2.6, z), S(4.0, 0.2, 2.2)), hexc('e8e0d0')),
            box(M(T(x - 1.8, 1.3, z), S(0.2, 2.6, 2.0)), hexc('9aa0a8')), box(M(T(x + 1.8, 1.3, z), S(0.2, 2.6, 2.0)), hexc('9aa0a8')),
            box(M(T(x, 3.7, z - 0.6), S(2.2, 1.4, 0.12)), (0.1, 0.1, 0.12)), box(M(T(x, 3.7, z - 0.53), S(2.0, 1.2, 0.02)), (0.3, 0.5, 0.8), 0.6, 0),
            box(M(T(x, 2.9, z - 0.6), S(0.3, 0.5, 0.2)), (0.2, 0.2, 0.22))]

def office_chair(x, z, yaw):
    b = M(T(x, 0, z), Ry(yaw))
    return [cyl(M(b, T(0, 0.7, 0), S(0.25, 1.4, 0.25)), (0.2, 0.2, 0.22)), box(M(b, T(0, 1.5, 0), S(1.8, 0.3, 1.8)), (0.15, 0.15, 0.18), 0, 0.2),
            box(M(b, T(0, 2.8, -0.85), S(1.7, 2.2, 0.25)), (0.15, 0.15, 0.18), 0, 0.2), box(M(b, T(0, 0.1, 0), S(2.0, 0.15, 0.3)), (0.2, 0.2, 0.22))]

def office_env(t):
    return env(INDOOR, sun_dir=(0.3, -1, -0.5), sun_col=(0.85, 0.86, 0.9), amb_sky=(0.6, 0.62, 0.68), amb_gnd=(0.32, 0.32, 0.36),
               shadow_center=(0, 2, 0), shadow_size=24)

SITO = dict(lleg=-1.5, rleg=-1.5, jump=-0.55)

def ch(st, pos, yaw, pose, t):
    p = dict(mouth='smile'); p.update(pose)
    return character(M(T(pos[0], 0, pos[1]), Ry(yaw)), st, p, t)

def hat(m):
    return [cyl(M(m, T(0, 0.6, 0), S(1.4, 1.2, 1.4)), (0.1, 0.1, 0.12)), cyl(M(m, T(0, 0.05, 0), S(2.2, 0.1, 2.2)), (0.1, 0.1, 0.12)),
            cyl(M(m, T(0, 0.35, 0), S(1.45, 0.2, 1.45)), hexc('c8283a'))]

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = office(t) + hat(M(T(0, 2.7, 1.3), S(0.6)))
    items += ch(KEV, (0, 3.6), math.pi, dict(rarm=(1.6 if sg > 0.3 else 0.6, 0.1), mouth='grin' if sg < 0.6 else 'shock', eyes='open' if sg < 0.6 else 'wide',
                rprop=(lambda h: [box(M(h, T(0, -0.3, 0.45), S(0.6, 0.4, 0.04)), WHITE)]) if sg > 0.45 else None), t)
    items += [box(M(T(0, 1.3, 1.3), S(2.4, 2.6, 1.6)), hexc('e8e0d0'))]
    items += ch(SARAH, (-3.5, 2.5), math.pi * 0.8, {}, t) + ch(DEV, (3.5, 2.5), -math.pi * 0.8, {}, t)
    c = cam_lerp(((0, 6.5, -6.5), (0, 4.2, 3)), ((0, 6.3, -5.0), (0, 4.4, 3)), sg, (50, 44))
    ov = [(ui.label_tag('SECRET SANTA · £10 LIMIT', bg=(40, 120, 70), fg=(255, 255, 255), size=56), 540, 420)]
    if sg > 0.65: ov.append((ui.stamp('THE BOSS', bg=(30, 30, 40), size=110), 540, 560, 1.0, pop(t, d * 0.65)))
    return dict(items=items, cam=c, env=office_env(t), ov=ov, shake=0.02 if 0.65 < sg < 0.75 else 0)

def s2(t, d, G):
    sg = t / d
    items = office(t) + office_chair(0, -2.5, math.pi)
    items += ch(KEV, (0, -2.5), math.pi, dict(SITO, mouth='flat', eyes='wide', sweat=True, rarm=(2.6, -0.4), larm=(2.6, 0.4)), t)
    c = cam_lerp(((6.5, 7.2, -8.0), (0, 4.0, -2.5)), ((6.0, 7.0, -7.4), (0, 4.1, -2.5)), sg, (46, 42))
    ov = []
    if sg > 0.35:
        for i, txt in enumerate(['3 BOATS', '2 HOUSES', '1 HORSE']):
            if sg > 0.35 + i * 0.15:
                ov.append((ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 400 + i * 110))
    return dict(items=items, cam=c, env=office_env(t), ov=ov)

def shop_shelf(t):
    items = room(floor=hexc('d8d0c0'), wall=hexc('f0e8a0'), wall2=hexc('e8d890'), w=24, d=20, h=11)
    rng = random.Random(2)
    for side in (-1, 1):
        x = side * 4
        items.append(box(M(T(x, 3, -2), S(1.6, 6, 12)), hexc('b0b0b8')))
        for lvl in range(4):
            for j in range(9):
                col = [hexc('e85d5d'), hexc('5d8ae8'), hexc('e8c35d'), hexc('5de89a'), hexc('c05de8')][rng.randrange(5)]
                items.append(box(M(T(x - side * 0.95, 1.0 + lvl * 1.4, -7 + j * 1.2), S(0.5, 0.8, 0.8)), col, 0, 0.1))
    items += [box(M(T(0, 10.5, -2), S(8, 0.3, 14)), (1, 1, 0.95), 1.0)]
    return items

def s3(t, d, G):
    sg = t / d
    k = min(2, int(sg * 3.4))
    props = [lambda h: [cyl(M(h, T(0, -0.4, 0.55), S(0.5, 0.6, 0.5)), hexc('f0e0c0'))],
             lambda h: [box(M(h, T(0, -0.4, 0.55), S(0.3, 0.9, 0.3)), hexc('e85d5d'))],
             lambda h: [cyl(M(h, T(0, -0.4, 0.55), S(0.6, 0.7, 0.6)), WHITE)]]
    items = shop_shelf(t) + ch(KEV, (0, 2.0 - sg * 2), math.pi, dict(walk=t * 1.6, rarm=(1.3, -0.1), rprop=props[k], mouth='flat',
                               brows='angry' if k == 2 else None, hyaw=0.6 * math.sin(t * 1.2)), t)
    c = cam_lerp(((0.5, 6.6, -9.3), (0, 4.2, 1.5)), ((0.4, 6.4, -9.3), (0, 4.2, 0.5)), sg, (56, 54))
    labs = ['CANDLE? TOO PERSONAL', 'SOCKS? TOO WEIRD', '"WORLD\'S BEST BOSS"? TOO MUCH LYING']
    ov = [(ui.label_tag(labs[k], bg=(200, 30, 40), fg=(255, 255, 255), size=46), 540, 440)]
    return dict(items=items, cam=c, env=office_env(t), ov=ov)

def s4(t, d, G):
    sg = t / d
    items = shop_shelf(t) + ch(KEV, (0, 0.5), math.pi, dict(rarm=(1.4, -0.1), larm=(1.4, 0.1), rprop=cactus_hand, mouth='grin', eyes='happy'), t)
    c = cam_lerp(((0.3, 6.2, -9.5), (0, 4.2, 0.5)), ((0.2, 6.0, -8.5), (0, 4.2, 0.5)), sg, (50, 46))
    ov = [(ui.stamp('MEET GERALD', bg=(63, 154, 74), size=100), 540, 470, 1.0, pop(t, d * 0.45))] if sg > 0.45 else []
    return dict(items=items, cam=c, env=office_env(t), ov=ov)

def party(t, poses=None, gerald=0, kev_prop=None):
    poses = poses or {}
    items = office(t)
    spots = dict(boss=((0, -1.5), 0.0), kev=((3.2, 2.4), -math.pi * 0.75), sarah=((-3.2, 2.4), math.pi * 0.75), dev=((-3.8, -0.6), math.pi / 2 - 0.2))
    cast = dict(boss=BOSS, kev=KEV, sarah=SARAH, dev=DEV)
    for k, (pos, yaw) in spots.items():
        items += ch(cast[k], pos, yaw, poses.get(k, {}), t)
    return items

def s5(t, d, G):
    sg = t / d
    stage = 0 if sg < 0.25 else (1 if sg < 0.5 else 2)
    poses = dict(sarah=dict(rarm=(1.3, -0.1), mouth='grin', rprop=(lambda h: [box(M(h, T(0, -0.3, 0.55), S(1.0, 0.25, 0.4)), hexc('c8283a'))]) if stage >= 0 else None),
                 dev=dict(rarm=(1.3, -0.1), mouth='grin', rprop=(lambda h: [box(M(h, T(0, -0.3, 0.55), S(0.8, 0.2, 0.6)), hexc('6b3a1a'))]) if stage >= 1 else None),
                 boss=dict(rarm=(1.3, -0.1), larm=(1.3, 0.1), mouth='flat', rprop=cactus_hand if stage == 2 else (lambda h: gift(M(h, T(0, -0.3, 0.6)), hexc('2e8b3a'), s=0.6))),
                 kev=dict(mouth='flat', eyes='wide', sweat=stage == 2))
    items = party(t, poses)
    c = cam_lerp(((0, 7.5, 13), (0, 4.0, 1)), ((0, 7.0, 11.5), (0, 4.2, 0.5)), sg, (50, 46)) if stage < 2 else \
        cam_lerp(((-1.8, 6.4, 9.8), (-0.5, 4.2, -1.5)), ((-1.7, 6.3, 8.8), (-0.5, 4.3, -1.5)), (sg - 0.5) / 0.5, (46, 42))
    ov = [(ui.label_tag('THE OFFICE PARTY', bg=(40, 120, 70), fg=(255, 255, 255), size=56), 540, 420)] if stage < 2 else []
    return dict(items=items, cam=c, env=office_env(t), ov=ov, vig=0.5 if stage == 2 else 0)

def s6(t, d, G):
    sg = t / d
    cry = sg > 0.15
    poses = dict(boss=dict(rarm=(1.3, -0.1), larm=(1.3, 0.1), rprop=cactus_hand, mouth='sad' if sg < 0.55 else 'grin', eyes='closed' if cry else 'open',
                           tear=cry, brows='sad'),
                 kev=dict(mouth='shock', eyes='wide'), sarah=dict(mouth='open', eyes='wide'), dev=dict(mouth='open', eyes='wide'))
    items = party(t, poses)
    c = cam_lerp(((-1.8, 6.4, 9.8), (-0.5, 4.2, -1.5)), ((-1.7, 6.3, 8.8), (-0.5, 4.3, -1.5)), sg, (42, 38))
    ov = [(ui.stamp('NOBODY EVER GOT HIM A PLANT', bg=(63, 154, 74), size=60), 540, 470, 1.0, pop(t, d * 0.6))] if sg > 0.6 else []
    return dict(items=items, cam=c, env=office_env(t), ov=ov)

def frame_hand(h):
    return [box(M(h, T(0, -0.3, 0.6), S(1.1, 1.4, 0.1)), hexc('c9a227')), box(M(h, T(0, -0.3, 0.66), S(0.9, 1.2, 0.02)), hexc('2b2f3a')),
            box(M(h, T(0, -0.05, 0.68), S(0.45, 0.45, 0.02)), SKIN), box(M(h, T(0, 0.2, 0.69), S(0.47, 0.12, 0.02)), hexc('a0a0a0'))]

def s7(t, d, G):
    sg = t / d
    opened = sg > 0.35
    poses = dict(kev=dict(rarm=(1.4, -0.1), larm=(1.4, 0.1), rprop=frame_hand if opened else (lambda h: gift(M(h, T(0, -0.3, 0.6)), hexc('c8283a'), s=0.6)),
                          mouth='flat' if opened else 'grin', eyes='tired' if sg > 0.7 else 'open'),
                 boss=dict(mouth='grin', eyes='happy', rarm=(0.9, -0.2), rprop=cactus_hand))
    items = party(t, poses)
    c = cam_lerp(((-1.2, 6.8, 10), (3.2, 4.6, 2.4)), ((-0.8, 6.6, 9), (3.2, 4.7, 2.4)), sg, (42, 40))
    ov = []
    if opened: ov.append((ui.stamp('A FRAMED PHOTO OF HIMSELF', bg=(30, 30, 40), size=62), 540, 470, 1.0, pop(t, d * 0.35)))
    if sg > 0.75: ov.append((ui.label_tag('(SIGNED)', bg=(200, 160, 40), fg=(20, 20, 20), size=60), 540, 610))
    return dict(items=items, cam=c, env=office_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = office(t) + office_chair(6, 1.9, math.pi)
    items += cactus(M(T(6, 2.7, 1.0), S(1.4)), 1.0, face=True, badge=True)
    items += ch(KEV, (2.5, 3.2), -0.8, dict(mouth='flat', eyes='tired', larm=(0.3, 0), rarm=(0.3, 0)), t)
    c = cam_lerp(((4.5, 5.6, 9.5), (5.0, 3.6, 1.2)), ((4.6, 5.3, 8), (5.3, 3.7, 1.2)), sg, (42, 38))
    ov = [(ui.label_tag('MONDAY', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.4: ov.append((ui.label_tag('GERALD · HEAD OF VIBES', bg=(63, 154, 74), fg=(255, 255, 255), size=54), 540, 540))
    return dict(items=items, cam=c, env=office_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    items = office(t)
    items += ch(BOSS, (-1.2, 2), 0.4, dict(mouth='grin', rarm=(1.6, -0.4), talk=0.6 if sg < 0.5 else 0), t)
    items += ch(KEV, (1.4, 2.6), -0.6, dict(mouth='grin' if sg > 0.3 else 'shock', eyes='happy' if sg > 0.3 else 'wide', larm=(2.4, 0.4) if sg > 0.3 else (0.3, 0)), t)
    c = cam_lerp(((0.5, 6.8, 14), (0, 4.4, 2.2)), ((0.4, 6.6, 12.5), (0, 4.5, 2.2)), sg, (44, 42))
    ov = [(ui.stamp('PROMOTED', bg=(200, 160, 40), fg=(20, 20, 20), size=110), 540, 470, 1.0, pop(t, d * 0.2))] if sg > 0.2 else []
    if sg > 0.6: ov.append((ui.label_tag('REASON: TASTE IN CACTI', bg=(20, 20, 30), fg=(255, 210, 60), size=52), 540, 620))
    return dict(items=items, cam=c, env=office_env(t), ov=ov)

def s10(t, d, G):
    sg = t / d
    items = office(t) + cactus(M(T(0, 0, 3), S(3.2)), 1.0, face=True, badge=True)
    c = cam_lerp(((0, 5.2, 13), (0, 3.6, 3)), ((0, 5.0, 10.5), (0, 3.8, 3)), sg, (44, 40))
    ov = [(ui.stamp("GERALD'S WATCHING", bg=(63, 154, 74), size=86), 540, 470, 1.0, pop(t, d * 0.75))] if sg > 0.75 else []
    return dict(items=items, cam=c, env=office_env(t), ov=ov, vig=0.4)

SHOTS = [
    dict(say="[n] Work Secret Santa. Ten pound limit. [up] Kev pulls a name out of the hat. [drama] It's the boss.", fn=s1,
         sfx=lambda d, v: [(d * 0.45, 'pop', 0.5), (d * 0.65, 'boom', 0.8)]),
    dict(say="[n] Kev panics. [q] What do you get a man for ten pound, [up] when he owns three boats? [flat] And a horse.", fn=s2, music=0.4,
         sfx=lambda d, v: [(d * (0.35 + i * 0.15), 'pop', 0.4) for i in range(3)]),
    dict(say="[n] He spends twenty minutes in the shop. [fast] A candle? Too personal. Socks? Too weird. [up] A mug saying world's best boss? [flat] Too much lying.", fn=s3,
         music=0.9, sfx=lambda d, v: [(d * k / 3.4, 'buzz', 0.35) for k in range(1, 3)]),
    dict(say="[n] In the end, he buys a cactus. [up] He names it Gerald. [n] He wraps it in three layers of paper, [flat] and stabs himself twice.", fn=s4, music=0.8,
         sfx=lambda d, v: [(d * 0.45, 'ding', 0.6)]),
    dict(say="[n] Party day. Everyone swaps presents. [up] Sarah gets a scarf. Dev gets chocolates. [n] The boss unwraps Gerald. [whisper] Silence.", fn=s5,
         music=0.9, sfx=lambda d, v: [(d * 0.5, 'scratch', 0.5)]),
    dict(say="[n] Then the boss starts crying. [q] Is he upset? [n] No. [up] Nobody has ever bought him a plant before.", fn=s6, music=0.6,
         sfx=lambda d, v: [(d * 0.6, 'ding', 0.6)]),
    dict(say="[n] Then Kev opens his. [up] It's from the boss. [drama] A framed photo of the boss. [flat] Signed.", fn=s7, music=0.9,
         sfx=lambda d, v: [(d * 0.35, 'boom', 0.6), (d * 0.75, 'sad_trombone', 0.4)]),
    dict(say="[n] By Monday, Gerald has his own desk, [up] a name badge, [flat] and a better parking space than Kev.", fn=s8, music=1.0),
    dict(say="[n] Then Kev gets promoted. [q] For his work? [flat] No. For his taste in cacti. [n] Gerald signed off on it.", fn=s9, music=1.1,
         sfx=lambda d, v: [(d * 0.2, 'cash', 0.6)]),
    dict(say="[q] What's the worst Secret Santa present you've ever got? [n] Comment below. [whisper] Gerald's watching.", fn=s10, pad=1.4, music=1.0),
]
