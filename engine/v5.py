"""Short 5 — The Christmas bottle stack (Kung Fu bottle stack + 'go go go' + overthinking)."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, dog, MUM, DAD, NAN, kitchen

OUTFILE = 'Short 5 - The Christmas Bottle Stack.mp4'
HOOK = 'MY FAMILY TAKES THIS TOO SERIOUSLY'
HOOK_BG = (200, 30, 40)
MUSIC = 'xmas'; BPM = 118; MUSIC_GAIN = 0.18
EXPRESSIVE = True; SEED = 50
CAP_FIX = {'nineteen ninety eight': '1998', 'twenty nineteen': '2019', 'go, go, go, go!': 'GO GO GO GO!'}
HIGHLIGHT = ['bottle', 'stack.', 'kung', 'fu', 'gary', "gary's", 'easy.', 'backflip!', 'mine.', 'go', 'go!', 'holds!', 'everywhere.',
             'gary.', 'pose', 'though.', 'perfect.', 'table.', '1998.']

SAM = dict(skin=SKIN2, shirt=hexc('2b3d6b'), sleeve=hexc('2b3d6b'), pants=hexc('3a3a3a'), hair=(hexc('1a1a1a'), 'flat'), seed=1)
GARY = dict(skin=SKIN, shirt=hexc('3c8d4a'), pants=hexc('4a3a2a'), hair=(hexc('6a6a6a'), 'flat'), glasses=hexc('222222'),
            hat=('headband', hexc('d42a2a')), scale=1.12, seed=2)
COZ = dict(skin=SKIN2, shirt=hexc('f2a33a'), pants=hexc('3a6ea5'), hair=(hexc('1a1a1a'), 'spiky'), scale=0.72, seed=3)

BH = 1.33          # bottle height at scale 0.5
BASE = (0, 3.2, 0)

# positions around the table (x, z, yaw)
POS = dict(sam=(-5.6, 0.6, math.pi / 2), gary=(5.8, 0.0, -math.pi / 2), mum=(-2.2, -4.6, 0.0), dad=(2.0, -4.6, 0.0),
           coz=(-3.6, 4.2, math.pi - 0.4), nan=(4.6, 4.2, math.pi + 0.6))

def tower(n, sway=0.0, t=0.0):
    out = []
    for i in range(n):
        m = M(T(*BASE), Rz(sway * (1 + 0.15 * i)), T(0, i * BH, 0), Rz(sway * 0.4 * math.sin(i)), S(0.5))
        out += bottle(m, cap=[hexc('2f7de0'), hexc('d42a2a'), hexc('3fae5a')][i % 3])
    return out

def tower_fall(n, tf, seed=3):
    rng = random.Random(seed); out = []
    for i in range(n):
        y0 = BASE[1] + i * BH
        vx = 2.0 + i * 0.55 + rng.uniform(-0.3, 0.3); vy = rng.uniform(0.5, 2.5); vz = rng.uniform(-1.2, 1.2)
        x = vx * tf; z = vz * tf; y = y0 + vy * tf - 16 * tf * tf
        x = min(x, 4.6 + rng.uniform(-0.4, 0.6))
        floor = BASE[1] if abs(x) < 3.8 and abs(z) < 2.3 else 0.3
        landed = y <= floor
        y = max(y, floor)
        ang = (rng.uniform(4, 9) * tf) if not landed else 1.57
        m = M(T(x, y, z), Rz(-ang), Ry(rng.uniform(0, 3)), S(0.5))
        out += bottle(m, cap=[hexc('2f7de0'), hexc('d42a2a'), hexc('3fae5a')][i % 3])
    return out

def person(key, st, pose, t):
    x, z, yaw = POS[key]
    return character(M(T(x, 0, z), Ry(yaw)), st, pose, t)

def family(t, poses=None, skip=()):
    poses = poses or {}
    out = []
    base = dict(sam=(SAM, dict(mouth='grin')), gary=(GARY, dict(mouth='flat', brows='angry')), mum=(MUM, dict(mouth='grin')),
                dad=(DAD, dict(mouth='grin')), coz=(COZ, dict(mouth='grin')),
                nan=(NAN, dict(rarm=(1.5, -0.2), larm=(1.5, 0.2), rprop=phone_prop((0.9, 0.95, 1.0)), mouth='grin')))
    for k, (st, p) in base.items():
        if k in skip: continue
        out += person(k, st, poses.get(k, p), t)
    return out

def set_(t, n=2, sway=0.0):
    return lounge(t) + dining_table(0, 0) + tower(n, sway, t)

def wide(t, d):
    return cam_lerp(((0, 13, 21), (0, 4.5, 0)), ((0, 12, 18), (0, 4.8, 0)), t / d, (52, 50))

def s1(t, d, G):
    items = set_(t, 2) + family(t)
    ov = [(ui.stamp('THE BOTTLE STACK', bg=(30, 100, 220), size=90), 540, 620, min(1, t / 0.2))]
    return dict(items=items, cam=wide(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    place = min(1, t / 1.2)
    pose_k = ease((t - 1.3) / 0.3)
    n = 2 if place < 1 else 3
    dp = dict(rarm=(1.7 * (1 - pose_k), 0), mouth='grin')
    if pose_k > 0: dp.update(kungfu_pose(pose_k)); dp['mouth'] = 'grin'
    items = set_(t, n) + family(t, dict(dad=dp))
    if place < 1:
        items += bottle(M(T(lerp(1.5, 0, place), BASE[1] + 2 * BH + 1.4 * (1 - place), lerp(-2.5, 0, place)), S(0.5)))
    c = cam_lerp(((4, 8, 12), (1, 5, -2)), ((3, 7.5, 10.5), (1, 5.2, -2.5)), t / d, (48, 46))
    return dict(items=items, cam=c, env=lounge_env(t))

def s3(t, d, G):
    k = min(2, int(3 * t / d)); lt = t - k * d / 3
    pk = ease(lt / 0.35)
    poses = {}
    who = ['mum', 'dad', 'coz'][k]
    if who == 'coz':
        flip = ease((lt - 0.8) / 0.7)
        x, z, yaw = POS['coz']
        items = set_(t, 5) + family(t, skip=('coz',))
        root = M(T(x, 2.6 * math.sin(math.pi * flip), z), Ry(yaw), T(0, 2, 0), Rx(-2 * math.pi * flip), T(0, -2, 0))
        items += character(root, COZ, dict(kungfu_pose(1.0) if flip >= 1 else dict(larm=(2.8, 0.3), rarm=(2.8, 0.3)), mouth='open'), t)
        c = cam((-2, 6, 15), (-2, 3.5, 4.6), 46)
    else:
        poses[who] = dict(kungfu_pose(pk, 1 if who == 'mum' else -1), mouth='grin')
        items = set_(t, 3 + k) + family(t, poses)
        x, z, yaw = POS[who]
        c = cam((x * 0.6, 6, z + 11), (x, 4.6, z), 44)
    return dict(items=items, cam=c, env=lounge_env(t))

def s4(t, d, G):
    items = set_(t, 6) + family(t, dict(gary=dict(mouth='flat', brows='angry', eyes='open', hpitch=-0.1)))
    x, z, _ = POS['gary']
    k = ease(t / d)
    c = dict(eye=(lerp(x - 9, x - 6, k), 6.0, lerp(z + 3, z + 1.5, k)), target=(x, 5.4, z), fov=lerp(44, 34, k))
    ov = [(ui.stamp('UNDEFEATED SINCE 1998', bg=(240, 180, 20), fg=(20, 20, 20)), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.5)

def s5(t, d, G):
    place = min(1, t / 1.0)
    pk = ease((t - d * 0.45) / 0.25)
    n = 6 if place < 1 else 7
    items = set_(t, n) + family(t, dict(gary=dict(kungfu_pose(pk, -1), mouth='open', brows='angry') if pk > 0 else dict(rarm=(1.6, 0), mouth='flat', brows='angry')))
    if place < 1:
        items += bottle(M(T(lerp(3, 0, place), BASE[1] + 6 * BH + 1.0 * (1 - place), 0), S(0.5)))
    dx = -1 + max(0, t - d * 0.55) * 4
    items += dog(M(T(dx - 4, 0, 8), Ry(-math.pi / 2)), t, mood='happy', wag=0.2)
    c = cam_lerp(((10, 9, 15), (1, 5, 2)), ((9, 8.5, 13), (1, 5.4, 2)), t / d, (52, 50))
    return dict(items=items, cam=c, env=lounge_env(t), shake=0.08 if d * 0.45 < t < d * 0.45 + 0.4 else 0)

def s6(t, d, G):
    first = t < d * 0.62
    if first:
        items = set_(t, 11) + family(t)
        k = ease(t / (d * 0.62))
        c = dict(eye=(0, lerp(5, 9, k), 9), target=(0, lerp(4, 13, k), 0), fov=50)
    else:
        items = set_(t, 11) + family(t, dict(sam=dict(mouth='flat', eyes='open')))
        x, z, _ = POS['sam']
        c = cam((x + 5, 5.6, z + 1.5), (x, 5.2, z), 34)
    return dict(items=items, cam=c, env=lounge_env(t))

def s7(t, d, G):
    sway = 0.03 * math.sin(t * 7)
    hand = dict(rarm=(1.9 + 0.08 * math.sin(t * 40), -0.1), mouth='shock', eyes='wide', sweat=True,
                rprop=lambda h: bottle(M(h, T(0, 0.2, 0.8), S(0.5))))
    pump = lambda i: dict(larm=(2.3 + 0.5 * math.sin(t * 14 + i), 0.2), rarm=(2.3 + 0.5 * math.sin(t * 14 + i + 1), 0.2), mouth='open', jump=0.3 * abs(math.sin(t * 7 + i)))
    poses = dict(sam=hand, mum=pump(0), dad=pump(1), coz=pump(2), gary=dict(mouth='flat', brows='angry'))
    items = set_(t, 11, sway) + family(t, poses)
    c = cam((-10, 8, 9), (-1, 6, -1), 50)
    return dict(items=items, cam=c, env=lounge_env(t), shake=0.07)

def s8(t, d, G):
    placed = t > d * 0.25
    pk = ease((t - d * 0.6) / 0.4)
    sam_pose = dict(rarm=(1.9, -0.1), mouth='flat', eyes='wide') if not placed else (dict(kungfu_pose(pk), mouth='grin') if pk > 0 else dict(mouth='grin', eyes='wide'))
    items = set_(t, 12 if placed else 11) + family(t, dict(sam=sam_pose, mum=dict(mouth='shock', eyes='wide'), dad=dict(mouth='shock', eyes='wide'),
                                                           coz=dict(mouth='shock', eyes='wide')))
    lights = [((-5, 9, 3), (1.4, 1.2, 0.8), 14)] if pk > 0 else []
    e = lounge_env(t); e['lights'] = e['lights'] + lights
    x, z, _ = POS['sam']
    k = ease(t / d)
    c = dict(eye=(lerp(x + 9, x + 7, k), lerp(6, 4.5, k), z + 4), target=(x + 1.5, 5.5, z), fov=lerp(50, 46, k))
    return dict(items=items, cam=c, env=e, flash=0.35 * max(0, 1 - abs(t - d * 0.6) / 0.12))

def s9(t, d, G):
    hit = ease((t - d * 0.5) / 0.4)
    sway = 0.12 * hit * math.sin(t * 9)
    sam_pose = dict(kungfu_pose(1.0), mouth='grin' if hit < 0.5 else 'shock', eyes='wide' if hit > 0.5 else 'open')
    sam_pose['larm'] = (lerp(1.6, -0.6, hit), lerp(1.3, 0.2, hit))
    items = set_(t, 12, sway) + family(t, dict(sam=sam_pose))
    x, z, _ = POS['sam']
    c = cam_lerp(((x + 4.5, 7.5, z + 5.5), (x + 1.4, 4.0, z)), ((x + 4.0, 7.2, z + 5.0), (x + 1.5, 4.0, z)), t / d, (46, 42))
    return dict(items=items, cam=c, env=lounge_env(t), shake=0.12 * hit)

def s10(t, d, G):
    tf = max(0, t - 0.15)
    items = lounge(t) + dining_table(0, 0) + tower_fall(12, tf * 0.7)
    gk = ease(tf / 1.2)
    items += family(t, dict(gary=dict(mouth='shock', eyes='closed', larm=(2.0 * gk, 0.4), rarm=(2.0 * gk, 0.4), lean=-0.25 * gk),
                            mum=dict(mouth='shock', eyes='wide'), dad=dict(mouth='shock', eyes='wide'), coz=dict(mouth='shock', eyes='wide')), skip=('nan',))
    c = cam((2, 9, 16), (3, 4, 0), 52)
    return dict(items=items, cam=c, env=lounge_env(t), shake=0.1 if tf < 1.6 else 0.02)

def gary_after(t, pose):
    x, z, yaw = POS['gary']
    out = character(M(T(x, 0, z), Ry(yaw)), GARY, pose, t)
    out += bottle(M(T(x, 6.4, z), S(0.5)))   # one bottle balanced on his head
    return out

def s11(t, d, G):
    items = lounge(t) + dining_table(0, 0) + tower_fall(12, 3.0) + family(t, dict(sam=dict(mouth='flat', eyes='wide', sweat=True)), skip=('gary',))
    items += gary_after(t, dict(mouth='flat', eyes='open', larm=(0.05, 0), rarm=(0.05, 0)))
    k = (t / d)
    if k < 0.3:
        x, z, _ = POS['gary']; c = cam((x - 6, 6.5, z + 1), (x, 6, z), 38)
    else:
        x, z, _ = POS['sam']; kk = ease((k - 0.3) / 0.7)
        c = dict(eye=(x + lerp(6, 3.6, kk), 5.4, z + 0.6), target=(x, 5.0, z), fov=lerp(40, 30, kk))
    ov = [(ui.label_tag('OVERTHINKING...', bg=(255, 255, 255)), 540, 470)] if k > 0.3 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.03 if k > 0.6 else 0)

def s12(t, d, G):
    up = ease((t - d * 0.55) / 0.3)
    items = lounge(t) + dining_table(0, 0) + tower_fall(12, 3.0) + family(t, dict(sam=dict(mouth='shock', eyes='wide')), skip=('gary',))
    items += gary_after(t, dict(mouth='grin' if up > 0 else 'flat', eyes='happy' if up > 0.5 else 'open', rarm=(lerp(0.05, 2.2, up), lerp(0, -0.6, up)), talk=0.6 if t > d * 0.4 else 0))
    x, z, _ = POS['gary']
    c = cam_lerp(((x - 7, 6.5, z + 2), (x, 5.8, z)), ((x - 5.5, 6.4, z + 1.5), (x, 6.0, z)), t / d, (42, 38))
    return dict(items=items, cam=c, env=lounge_env(t))

def s13(t, d, G):
    items = kitchen(t)
    for i in range(16):
        items.append(cyl(M(T(-3 + (i % 4) * 0.2, 3.95 + i * 0.13, -8.0), S(1.4, 0.1, 1.4)), WHITE))
    for i in range(8):
        items += bottle(M(T(2 + (i % 4) * 0.8, 3.9, -7.6 - (i // 4) * 0.8), S(0.5)))
    scrub = math.sin(t * 14) * 0.25
    items += character(M(T(0, 0, -5.6), Ry(math.pi)), SAM, dict(larm=(0.9 + scrub, 0.2), rarm=(0.9 - scrub, 0.2), mouth='flat', hyaw=0.9 if t > d * 0.5 else 0, eyes='tired'), t)
    c = cam_lerp(((4, 7, 8), (0, 4.5, -5)), ((3.5, 6.5, 7), (0, 4.6, -5)), t / d, (50, 48))
    e = env(INDOOR, sun_col=(0.65, 0.62, 0.55), amb_sky=(0.55, 0.53, 0.48), shadow_center=(0, 2, -3), shadow_size=16)
    ov = [(ui.stamp('WASHING UP: DAY 1 OF 9', bg=(30, 100, 220)), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=e, ov=ov)

SHOTS = [
    dict(say="[n] Every Christmas, my family plays one game. [drama] The bottle stack.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] You stack a water bottle, [up] then you hit a kung fu pose. [fast] If the tower falls on your turn, you're on washing up for the whole of Christmas.",
         fn=s2, sfx=lambda d, v: [(1.2, 'pop', 0.6), (1.35, 'whoosh', 0.6)]),
    dict(say="[n] Round one. Mum goes. [up] Easy. [n] Dad goes. [up] Easy. [n] My little cousin goes, [hype] and does a backflip!",
         fn=s3, sfx=lambda d, v: [(0.35, 'whoosh', 0.5), (d / 3 + 0.35, 'whoosh', 0.5), (2 * d / 3 + 0.8, 'whoosh', 0.7), (2 * d / 3 + 1.6, 'cheer', 0.6)]),
    dict(say="[n] Then it's Uncle Gary's turn. [drama] Uncle Gary hasn't lost a single game since nineteen ninety eight.", fn=s4,
         music=0.3, sfx=[(0, 'boom', 0.6)]),
    dict(say="[n] He places the bottle. [whisper] Perfect. [n] He hits a pose so hard, [up] the dog leaves the room.", fn=s5,
         sfx=lambda d, v: [(1.0, 'pop', 0.6), (d * 0.45, 'boom', 0.7), (d * 0.45, 'whoosh', 0.7)]),
    dict(say="[n] The tower is now eleven bottles tall. [q] And whose turn is it? | [flat] Mine.", fn=s6, music=0.5,
         sfx=lambda d, v: [(0, 'riser', 0.4), (d * 0.62, 'scratch', 0.7)]),
    dict(say="[n] Everyone starts shouting, [hype] go, go, go, go! [fast] My hand is shaking, the tower is wobbling, and Nan is filming in portrait mode.",
         fn=s7, music=1.3, sfx=[(0.2, 'cheer', 0.5)]),
    dict(say="[drama] I place it. | [n] It holds. | [hype] It holds! [up] So I do the greatest kung fu pose of my life.", fn=s8,
         music=0.6, sfx=lambda d, v: [(d * 0.25, 'pop', 0.6), (d * 0.6, 'whoosh', 0.8), (d * 0.6, 'cheer', 0.6)]),
    dict(say="[n] And my elbow... | [whisper] clips the table.", fn=s9, music=0.0, sfx=lambda d, v: [(d * 0.5, 'thud', 1.0), (d * 0.55, 'riser', 0.4)]),
    dict(say="[drama] Eleven bottles. | [n] Everywhere. [flat] Directly onto Uncle Gary.", fn=s10, music=0.0,
         sfx=[(0.2, 'thud', 0.8), (0.4, 'thud', 0.7), (0.55, 'thud', 0.8), (0.7, 'thud', 0.6), (0.85, 'thud', 0.7), (1.0, 'thud', 0.6), (1.2, 'thud', 0.6), (1.5, 'thud', 0.5)]),
    dict(say="[n] Gary stands up. Completely silent. [q] Is he angry? [fast] Is he sad? Is he about to bring up what I did in twenty nineteen?",
         fn=s11, music=0.0, sfx=lambda d, v: [(d * 0.3, 'riser', 0.5)]),
    dict(say="[n] He looks me dead in the eye, and says, | [punch] that was a good pose though.", fn=s12, music=0.3,
         sfx=lambda d, v: [(d * 0.55, 'ding', 0.6)]),
    dict(say="[up] Anyway, I'm on washing up till New Year. [n] Comment your family's Christmas game.", fn=s13, pad=1.2, music=1.2,
         sfx=[(0, 'pop', 0.6)]),
]
