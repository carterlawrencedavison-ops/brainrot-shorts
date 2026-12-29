"""Short 206 — 'Curl your toes' rhythm game (trend: notes fall down lanes, you curl your toes on the beat; virlo Dec 29 #10 fresh).
Grandad found the game and he's obsessed: level one easy, level ten his socks catch fire; he's beaten the whole family, even the dog
(the dog's got four feet). YOU CHOOSE the last song: A the slow one (he falls asleep, still a perfect score) / B the hardest song in the
world (his feet go so fast he takes off; he's on the roof). 'Comment your high score.' ~33s, original voice. Chat batch 2026-12-29 for 30 Dec.
Reusable: lanes_img(t, speed, combo, level) falling-notes rhythm game overlay, gchair(t, pose) Grandad in armchair with bare feet on a footstool, sock_fire."""
import math, random
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, DAD, MUM, NAN
from v21 import THEO, GRANDAD
from v17 import pop
from v123 import dg, SPOT, arm
from v96 import terrace
from v192 import cap

OUTFILE = 'Short 206 - Grandad Curl Your Toes Game.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 150; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2060; HANDHELD = True; GRADE = True
CAP_FIX = {'Level one,': 'Level 1,', 'Level ten.': 'Level 10.', 'four feet.': '4 feet.', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['toes', 'curl', 'obsessed.', 'fire.', 'dog.', 'feet.', 'asleep.', 'perfect', 'off.', 'roof.', 'score.']

GD = dict(GRANDAD, shoes=GRANDAD.get('skin', SKIN))
CH = (0.0, 0.6)
LCOL = [(230, 60, 60), (60, 140, 230), (240, 200, 50), (60, 190, 90)]

def lanes_img(t, speed=1.0, combo=0, level=1, W=720, H=560):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((0, 0, W, H), 30, fill=(15, 15, 25, 210))
    lw = W // 4
    for i in range(4):
        dr.rectangle((i * lw + 10, 60, (i + 1) * lw - 10, H - 30), fill=(40, 40, 60, 200))
    hy = H - 90
    dr.rectangle((10, hy - 6, W - 10, hy + 6), fill=(255, 255, 255, 230))
    r = random.Random(7)
    beats = [(r.randrange(4), k * 0.35) for k in range(200)]
    for lane, bt in beats:
        y = hy - (bt - t * speed) * 520
        if 50 < y < H - 20:
            cx = lane * lw + lw // 2
            dr.ellipse((cx - 36, y - 26, cx + 36, y + 26), fill=LCOL[lane] + (255,), outline=(255, 255, 255, 255), width=4)
    f = ui.font(38)
    dr.text((24, 28), f'LEVEL {level}', font=f, fill=(255, 210, 60), anchor='lm')
    dr.text((W - 24, 28), f'COMBO x{combo}', font=f, fill=(255, 255, 255), anchor='rm')
    return im

def stool(x, z):
    return [box(M(T(x, 0.9, z), S(2.6, 0.5, 1.8)), hexc('7a4a3a'), 0.05, 0.12)] + [box(M(T(x + a * 1.0, 0.35, z + b * 0.6), S(0.2, 0.7, 0.2)), hexc('4a2a1a')) for a in (-1, 1) for b in (-1, 1)]

def sock_fire(t, x, y, z, n=10):
    r = random.Random(3); o = []
    for i in range(n):
        k = (t * 2.2 + r.random()) % 1
        o.append(ball(M(T(x + r.uniform(-0.7, 0.7), y + k * 1.6, z + r.uniform(-0.3, 0.3)), S(0.35 * (1 - k) + 0.08)), (1.0, 0.45 + 0.4 * k, 0.1), 1.0))
    return o

def gchair(t, pose=None, fire=False, wiggle=1.0):
    p = dict(lleg=-1.5 + 0.0, rleg=-1.5, jump=-0.1, mouth='grin', eyes='wide', larm=(0.5, 0.25), rarm=(0.5, 0.25))
    p.update(pose or {})
    o = arm(CH[0], CH[1], '7a4a3a', 0.0) + character(M(T(CH[0], 0, CH[1] + 0.25)), GD, p, t) + stool(CH[0], CH[1] + 3.0)
    # bare feet resting on the stool, toes curling on the beat
    for s in (-1, 1):
        k = max(0, math.sin(t * 9 * wiggle + (s + 1) * 1.3))
        o.append(box(M(T(CH[0] + s * 0.45, 1.35, CH[1] + 3.6), Rx(-0.6 * k), S(0.6, 0.3, 0.35)), GD['skin'], 0.05, 0.08))
    if fire: o += sock_fire(t, CH[0], 1.4, CH[1] + 3.4)
    return o

def room(t):
    return lounge(t) + couch(-6.0, 3.0, hexc('3a4a6a'), rot=math.pi / 2)

def gcam(t, d, h=6.8, fov=(44, 40)):
    return frame_cam([(CH[0] - 2.2, 0, CH[1]), (CH[0] + 2.2, 0, CH[1] + 3.8)], (0.25, 0.25, 1), fov=lerp(fov[0], fov[1], ease(t / d)), margin=1.2, height=h)

def s1(t, d, G):
    sg = t / d
    items = room(t) + gchair(t)
    ov = [(lanes_img(t, 1.0, int(t * 3), 1), 540, 1240, 0.75), (ui.label_tag('THE CURL YOUR TOES GAME', bg=(255, 255, 255), size=56), 540, 440)]
    if sg > 0.55: ov.append((ui.stamp('OBSESSED', bg=(200, 35, 45), size=100), 540, 580, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=gcam(t, d), env=lounge_env(t), ov=ov, cap_y=1700)

def s2(t, d, G):
    sg = t / d
    items = room(t) + gchair(t, dict(mouth='flat', eyes='open'))
    c = frame_cam([(CH[0] - 1.6, 0, CH[1] + 2.4), (CH[0] + 1.6, 0, CH[1] + 4.2)], (0.35, 0.5, 1), fov=42, margin=1.2, height=3.0)
    ov = [(lanes_img(t, 1.0, 12 + int(t * 3), 1), 540, 620, 0.85)]
    if sg > 0.7: ov.append((ui.stamp("THAT'S THE GAME", bg=(20, 20, 30), fg=(255, 210, 60), size=80), 540, 1100, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s3(t, d, G):
    sg = t / d
    t10 = cap(G, 'ten', d * 0.4); tf = cap(G, 'fire', d * 0.75)
    hard = t > t10 - 0.05
    items = room(t) + gchair(t, dict(mouth='open' if hard else 'smile', eyes='wide', sweat=1.0 if hard else 0), fire=t > tf - 0.2, wiggle=3.0 if hard else 1.0)
    ov = [(lanes_img(t, 3.0 if hard else 1.0, 99 if hard else 4, 10 if hard else 1), 760, 1330, 0.5)]
    if hard: ov.append((ui.stamp('LEVEL 10', bg=(200, 35, 45), size=100), 540, 450, 1.0, pop(t, t10)))
    if t > tf - 0.05: ov.append((ui.label_tag('SOCKS: ON FIRE', bg=(255, 255, 255), size=58), 540, 590))
    return dict(items=items, cam=gcam(t, d, fov=(42, 38)), env=lounge_env(t), ov=ov, cap_y=1700, shake=0.015 if hard else 0)

def s4(t, d, G):
    sg = t / d
    tdog = cap(G, 'dog', d * 0.45)
    if t < tdog - 0.1:
        items = room(t) + gchair(t, dict(larm=(2.3, 0.5), rarm=(2.3, 0.5), mouth='grin', eyes='happy'))
        items += character(M(T(3.4, 0, 3.0), Ry(-0.6)), THEO, dict(mouth='sad', eyes='tired'), t) + character(M(T(5.6, 0, 1.6), Ry(-0.6)), MUM, dict(mouth='flat', eyes='open'), t)
        c = frame_cam([(-1.8, 0, 0.6), (6.0, 0, 1.6), (3.4, 0, 3.6)], (0.1, 0.22, 1), fov=46, margin=1.1, height=6.4)
        ov = [(ui.stamp('UNDEFEATED', bg=(224, 160, 32), fg=(20, 20, 30), size=96), 540, 470, 1.0, pop(t, 0.1))]
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)
    items = room(t) + dg(M(T(0, 0, 3.2)), t, **SPOT, sit=True, grump=True, s=1.5)[0]
    c = frame_cam([(-1.9, 0, 3.2), (1.9, 0, 3.2)], (0.0, 0.16, 1), fov=42, margin=1.2, height=6.2)
    ov = [(ui.stamp('EVEN THE DOG', bg=(200, 35, 45), size=96), 540, 470, 1.0, pop(t, tdog)), (ui.label_tag('(4 FEET)', bg=(255, 255, 255), size=58), 540, 600)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    items = room(t) + gchair(t, dict(mouth='flat', eyes='wide'))
    ov = [C.choice_ov(t, d, 'Last song. Which one?', 'The slow one', 'Hardest song in the world')]
    return dict(items=items, cam=gcam(t, d, h=7.6), env=lounge_env(t), ov=ov, cap_y=1720)

def s6(t, d, G):
    sg = t / d
    items = room(t) + gchair(t, dict(mouth='open', eyes='closed', hpitch=0.25, larm=(0.2, 0.1), rarm=(0.2, 0.1)), wiggle=0.6)
    ov = [C.banner_ov(t, 'A', 'The slow one'), (ui.label_tag('Z z z', bg=(255, 255, 255), size=60), 760, 620 + int(12 * math.sin(t * 2)))]
    if sg > 0.5: ov.append((ui.stamp('PERFECT SCORE', bg=(40, 160, 90), size=90), 540, 480, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=gcam(t, d), env=lounge_env(t), ov=ov, cap_y=1640)

def s7(t, d, G):
    sg = t / d
    tr = cap(G, 'roof', d * 0.75)
    if t < tr - 0.1:
        k = max(0.0, (sg - 0.25) / 0.5)
        lift = 6.0 * ease(min(1, k))
        items = room(t) + [it for it in arm(CH[0], CH[1], '7a4a3a', 0.0)]
        items += character(M(T(CH[0], lift, CH[1] + 0.25), Rx(-0.2 * min(1, k))), GD, dict(lleg=-1.2, rleg=-1.2, mouth='shock', eyes='wide', larm=(2.6, 0.6), rarm=(2.6, 0.6)), t)
        items += sock_fire(t, CH[0], lift + 0.2, CH[1] + 1.0, 16)
        c = frame_cam([(CH[0] - 2.4, 0, CH[1]), (CH[0] + 2.4, 0, CH[1] + 2.0)], (0.2, 0.15, 1), fov=48, margin=1.25, height=11.0)
        ov = [C.banner_ov(t, 'B', 'The hardest song')]
        if sg > 0.25: ov.append((ui.stamp('TAKE OFF', bg=(200, 35, 45), size=100), 540, 480, 1.0, pop(t, d * 0.25)))
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640, shake=0.02)
    items = terrace(t, 1, z=-2, lit=False) + snow(t, (0, 0, 0), 30, 14)
    items += character(M(T(0.0, 8.75, -2.0)), GD, dict(lleg=-1.5, rleg=-1.5, jump=-0.1, mouth='flat', eyes='open', larm=(0.6, 0.3), rarm=(0.6, 0.3)), t)
    c = dict(eye=(1.5, 12.0, 24.0), target=(0.0, 11.4, -2.0), fov=46)
    ov = [C.banner_ov(t, 'B', 'The hardest song'), (ui.stamp("HE'S ON THE ROOF", bg=(40, 120, 220), size=90), 540, 480, 1.0, pop(t, tr))]
    return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(0, 2, -2), shadow_size=24), ov=ov, cap_y=1640)

def s8(t, d, G):
    items = room(t) + gchair(t, dict(mouth='grin', eyes='happy', larm=(1.6, 0.4), rarm=(0.4, 0.1)))
    ov = [(lanes_img(t, 1.4, 404, 99), 540, 1240, 0.75), (ui.stamp('BEAT HIS SCORE?', bg=(60, 40, 140), size=90), 540, 470, 1.0, pop(t, 0.1))]
    return dict(items=items, cam=gcam(t, d), env=lounge_env(t), ov=ov, cap_y=1700)

SHOTS = [
    dict(say="[n] Grandad found the curl your toes game. [up] He's obsessed.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Notes come down. You curl your toes on the beat. [flat] That's it. That's the game.", fn=s2, music=1.1),
    dict(say="[n] Level one, easy. [up] Level ten. [flat] His socks caught fire.", fn=s3, music=1.2, sfx=lambda d, v: [(0.4 * d, 'boom', 0.6), (0.75 * d, 'huss', 0.6)]),
    dict(say="[n] He's beaten the whole family. [flat] Even the dog. And the dog's got four feet.", fn=s4, music=0.9),
    dict(say="[q] Last song. A, the slow one. Or B, the hardest song in the world? [n] Three, two, one.", fn=s5, pad=0.6, music=0.8),
    dict(say="[n] A. The slow one. [flat] Grandad fell asleep. Still got a perfect score.", fn=s6, music=0.4),
    dict(say="[n] B. The hardest song. [hype] His feet went so fast he took off. [flat] He's on the roof.", fn=s7, music=1.2,
         sfx=lambda d, v: [(0.25 * d, 'whoosh', 0.8), (0.75 * d, 'thud', 0.6)]),
    dict(say="[n] Comment your high score. [flat] Grandad's waiting.", fn=s8, pad=0.8, music=1.0),
]
