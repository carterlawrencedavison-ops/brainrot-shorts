"""Short 39 — Huss Huss Huss: Locked In for Mocks. ~30s, loops back to the desk."""
import math, random, functools
from PIL import ImageDraw
from common import *
from lib2 import *
import ui
from v1 import DEV, party_room, party_env
from v3 import lounge, lounge_env, bedroom, NAN, DAD
from v8 import chair, BRO
from v17 import classroom, class_env, kids, DESKS, LEO_I
from v19 import pop, SITC
from v26 import dinner, SEATS, seat_cam

OUTFILE = 'Short 39 - Huss Huss Huss Locked In for Mocks.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 390; HANDHELD = True; GRADE = True
CAP_FIX = {'Huss. Huss. Huss.': 'Huss. Huss. Huss.'}
HIGHLIGHT = ['huss.', 'huss', 'dev.', 'mocks.', 'maths.', 'biology.', 'locked', 'except', 'nan', 'mitochondria.']

SIDE = 3.0
DEVK = dict(DEV, scale=1.0)
DROP = M(T(0, -0.45, 0))
def lower(items):
    return [(it[0], DROP @ it[1]) + tuple(it[2:]) for it in items]
WHITE_CARD = (0.97, 0.97, 0.94)
CARD_HAND = lambda h: [box(M(h, T(0, -0.3, 0.45), Rx(-0.3), S(0.9, 0.06, 0.6)), WHITE_CARD, 0.15, 0.01)]
PAPER_HAT = lambda hd: [box(M(hd, T(0, 1.3, 0), S(1.45, 0.35, 1.45)), (1.0, 0.82, 0.2), 0.1, 0.02)] + \
    [box(M(hd, T(x, 1.62, 0.66), Rz(0.785), S(0.32, 0.32, 0.06)), (1.0, 0.82, 0.2), 0.1, 0.01) for x in (-0.5, 0, 0.5)]
DAD_HAT = dict(DAD, head_extra=PAPER_HAT)

# ---------- the desk ----------
DESK = (1.5, -2.6)
def desk_items(t, books=('3a6ea5', 'c8283a', '2e8b3a'), cards=True, mess=1.0):
    x, z = DESK
    out = [box(M(T(x, 2.9, z), S(6.0, 0.25, 2.8)), hexc('c8a070')),
           box(M(T(x - 2.6, 1.4, z), S(0.4, 2.8, 2.4)), hexc('a0784f')), box(M(T(x + 2.6, 1.4, z), S(0.4, 2.8, 2.4)), hexc('a0784f'))]
    out += [box(M(T(x + 2.5, 3.1, z - 0.9), S(0.6, 0.2, 0.6)), (0.2, 0.2, 0.22)), box(M(T(x + 2.5, 4.0, z - 0.9), Rz(0.3), S(0.15, 1.8, 0.15)), (0.2, 0.2, 0.22)),
            box(M(T(x + 2.1, 4.9, z - 0.6), Rz(-0.6), S(1.0, 0.45, 0.7)), (0.2, 0.2, 0.22)), ball(M(T(x + 1.95, 4.6, z - 0.5), S(0.3)), (1.0, 0.9, 0.6), 1.0)]
    for i, c in enumerate(books):
        out.append(box(M(T(x - 2.4, 3.25 + i * 0.36, z - 0.8), Ry(0.15 * i), S(1.6, 0.34, 1.1)), hexc(c), 0.05, 0.04))
    out.append(box(M(T(x, 3.08, z + 0.2), Ry(0.1), S(1.8, 0.08, 1.3)), WHITE_CARD, 0.15, 0.01))     # open notebook
    if cards:
        rng = random.Random(7)
        for i in range(int(10 * mess)):
            out.append(box(M(T(x + rng.uniform(-2.5, 2.5), 3.06 + i * 0.01, z + rng.uniform(-1, 1.1)), Ry(rng.uniform(-1, 1)), S(0.9, 0.04, 0.6)), WHITE_CARD, 0.15, 0.0))
        out = lower(out)
        for i in range(int(14 * mess)):
            out.append(box(M(T(x + rng.uniform(-4, 4), 0.05, z + rng.uniform(1.5, 5)), Ry(rng.uniform(-2, 2)), S(0.9, 0.04, 0.6)), WHITE_CARD, 0.1, 0.0))
    return out if not cards else out

def dev_at_desk(t, speed=1.0, pose=None):
    x, z = DESK
    w = math.sin(t * 14 * speed)
    p = dict(SITC, mouth='flat', eyes='open', hpitch=0.12, rarm=(1.0 + 0.15 * w, -0.15), larm=(0.9, 0.2), lean=0.15)
    p.update(pose or {})
    return chair(x, z - 2.6, 0.0) + character(M(T(x, 0, z - 2.6), Ry(0.0)), DEVK, p, t)

def night_room_env(t):
    x, z = DESK
    e = env(INDOOR, sun_col=(0.16, 0.17, 0.3), amb_sky=(0.26, 0.27, 0.42), amb_gnd=(0.1, 0.1, 0.14), sun_dir=(-0.3, -1, -0.5),
            lights=[((x + 1.6, 4.6, z - 0.2), (1.6, 1.3, 0.8), 10), ((5, 6.5, -8), (0.3, 0.35, 0.7), 12)], shadow_center=(x, 2, z), shadow_size=14)
    return e

def desk_cam(close=0.0):
    x, z = DESK
    a = ((x + 1.6, 6.6, z + 9.0), (x, 3.7, z - 2.4))
    b = ((x + 1.0, 5.6, z + 6.2), (x, 3.9, z - 2.6))
    return cam_lerp(a, b, close, (46, 42))

def flying_cards(t, n=8, seed=3):
    rng = random.Random(seed); out = []
    x, z = DESK
    for i in range(n):
        ph = (t * rng.uniform(0.8, 1.3) + rng.random()) % 1.0
        out.append(box(M(T(x + rng.uniform(-3, 3) + ph * rng.uniform(-2, 2), 2.8 + 4 * ph - 3 * ph * ph, z + 1 + ph * 3),
                         Rx(ph * 7 + i), Rz(ph * 5), S(0.9, 0.04, 0.6)), WHITE_CARD, 0.2, 0.0))
    return out

def huss_times(G, d):
    seg = G.get('seg') or {}
    ts = [c0 for c0, c1, c in seg.get('caps', []) if 'huss' in c.lower()]
    return ts or [d * 0.3, d * 0.5, d * 0.7]

def huss_ov(t, G, d, y=560):
    ov = []
    for i, t0 in enumerate(huss_times(G, d)):
        if t >= t0:
            ov.append((ui.stamp('HUSS', bg=(108, 53, 232), size=100, rot=(-6, 3, -2)[i % 3]), 540 + (-220, 220, 0)[i % 3], y + 150 * i, 1.0, pop(t, t0)))
    return ov

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = bedroom(t) + desk_items(t) + dev_at_desk(t)
    ov = [(ui.label_tag('MOCKS IN 3 DAYS', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 470)]
    if sg > 0.55: ov.append((ui.stamp('EXCEPT DEV', bg=(108, 53, 232), size=96), 540, 600, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=desk_cam(0.35 * ease(sg)), env=night_room_env(t), ov=ov)

def s_others(t, d, G):
    sg = t / d
    part = min(2, int(sg * 3))
    if part == 0:
        items = gamer_room(t, mess=0.6) + gamer_chair(0, -1.5, 0.0)
        items += character(M(T(0, 0.3, -1.6), Ry(math.pi)), BRO, dict(SITC, larm=(1.2, 0.3), rarm=(1.2, -0.3), mouth='grin', eyes='open',
                                                                     rprop=controller_prop), t)
        c = cam((5.5, 7.5, 6.0), (0, 4.0, -4.0), 48)
        e = env(INDOOR, sun_col=(0.2, 0.2, 0.35), amb_sky=(0.3, 0.3, 0.5), lights=[((0, 5, -6.5), (0.4, 0.6, 1.6), 12)], shadow_center=(0, 2, -3), shadow_size=14)
        tag = 'BROTHER: GAMING'
    elif part == 1:
        items = party_room(t) + crowd(t, 16, 0, -1, spread=(9, 5), seed=39, dance=1.0)
        c = cam((0, 10.0, 22), (0, 3.5, -1), 46); e = party_env(t)
        tag = 'MATES: OUT'
    else:
        items = lounge(t) + couch(0, -1.0, hexc('56607a'))
        items += character(M(T(0, 0.9, -0.6)), DAD_HAT, dict(SITC, jump=-0.05, eyes='closed', mouth='open', hroll=0.35, larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)
        c = cam((2.5, 6.0, 9.0), (0, 3.6, -0.6), 44); e = lounge_env(t)
        tag = 'DAD: ASLEEP IN A PAPER HAT'
    k = sg * 3 - part
    ov = [(ui.label_tag(tag, bg=(250, 250, 252), fg=(20, 20, 20), size=56), 540, 500, min(1, k * 6))]
    return dict(items=items, cam=c, env=e, ov=ov)

def s_huss(t, d, G):
    sg = t / d
    items = bedroom(t) + desk_items(t, mess=1.5) + dev_at_desk(t, 2.2, dict(mouth='flat', eyes='wide' if sg > 0.5 else 'open')) + flying_cards(t)
    return dict(items=items, cam=desk_cam(0.6 + 0.4 * ease(sg)), env=night_room_env(t), ov=huss_ov(t, G, d, 430), shake=0.008)

@functools.lru_cache(maxsize=8)
def quiz_card(stage):
    w, h = 900, 380
    img = ui.rounded(w, h, 28, (252, 252, 246, 255), (60, 60, 60, 255), 5)
    dr = ImageDraw.Draw(img)
    dr.text((450, 70), 'NAN ASKS:', font=ui.font(40), fill=(150, 40, 60), anchor='mm')
    dr.text((450, 150), "What's the powerhouse", font=ui.font(54, 2), fill=(30, 30, 30), anchor='mm')
    dr.text((450, 215), 'of the cell?', font=ui.font(54, 2), fill=(30, 30, 30), anchor='mm')
    if stage:
        dr.text((450, 310), 'MITOCHONDRIA', font=ui.font(70), fill=(40, 150, 70), anchor='mm')
    return ui.drop_shadow(img)

def s_dinner(t, d, G):
    sg = t / d
    items = dinner(t, poses=dict(nan=dict(rarm=(1.6, 0.1), mouth='open', eyes='open', hyaw=-0.8, rprop=CARD_HAND)), skip=('you', 'dad', 'grandad', 'mum'))
    x, z, yaw = SEATS['you']
    items += character(M(T(x, 0, z), Ry(yaw)), DEVK, dict(SITC, mouth='grin' if sg > 0.6 else 'flat', eyes='open', hyaw=0.4, larm=(1.2, 0.2), lprop=CARD_HAND), t)
    nx, nz, _ = SEATS['nan']
    c = cam((3.0, 8.0, 3.0), (-5.0, 4.0, 0.4), 40)
    ov = [(quiz_card(1 if sg > 0.6 else 0), 540, 400, min(1, t / 0.2), 0.8)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1560)

def s_mock(t, d, G):
    sg = t / d
    panic = lambda k: dict(larm=(2.7, 0.5), rarm=(2.7, -0.5), mouth='shock', eyes='wide', hyaw=0.3 * math.sin(t * 6 + k))
    items = classroom(t) + kids(t, others=panic, skip=(LEO_I,))
    x, z = DESKS[LEO_I]
    walk = min(1, sg / 0.55)
    if sg < 0.55:
        items += character(M(T(x + 9 - 9 * walk, 0, z - 3.2), Ry(-math.pi / 2)), DEVK, dict(walk=1.0, mouth='flat', eyes='open'), t)
    else:
        items += character(M(T(x, 0, z + 0.4), Ry(math.pi)), DEVK, dict(SITC, jump=-0.62, mouth='flat', eyes='open'), t)
    c = cam((x + 3.0, 6.8, -9.6), (x - 0.5, 3.4, z + 2.5), 52)
    ov = [(ui.label_tag('MOCK DAY', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 470)]
    if sg > 0.55: ov.append((ui.stamp('FULLY FRESH', bg=(108, 53, 232), size=90), 540, 610, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=class_env(t), ov=ov)

@functools.lru_cache(maxsize=4)
def paper_card():
    w, h = 820, 300
    img = ui.rounded(w, h, 20, (252, 252, 248, 255), (60, 60, 60, 255), 6)
    dr = ImageDraw.Draw(img)
    dr.text((410, 80), 'MOCK EXAM', font=ui.font(46), fill=(90, 90, 90), anchor='mm')
    dr.text((410, 190), 'PAPER 1: MATHS', font=ui.font(84), fill=(30, 30, 30), anchor='mm')
    return ui.drop_shadow(img)

def s_twist(t, d, G):
    sg = t / d
    x, z = DESKS[LEO_I]
    shock = sg > 0.3
    items = classroom(t) + kids(t, others=lambda k: dict(mouth='flat', hpitch=0.4), skip=(LEO_I,))
    items += character(M(T(x, 0, z + 0.4), Ry(math.pi)), DEVK, dict(SITC, jump=-0.62, mouth='shock' if shock else 'flat', eyes='wide' if shock else 'open'), t)
    items += [box(M(T(x, 2.66, z - 1.0), S(1.4, 0.04, 1.0)), WHITE_CARD, 0.2, 0.0)]
    c = cam_lerp(((x + 2.6, 6.6, z - 9.0), (x, 3.4, z + 0.4)), ((x + 1.8, 6.0, z - 7.0), (x, 3.6, z + 0.4)), ease(sg), (44, 42))
    ov = [(paper_card(), 540, 480, min(1, t / 0.2), 0.9)]
    if sg > 0.5: ov.append((ui.stamp('HE REVISED BIOLOGY', bg=(200, 35, 45), size=86), 540, 700, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, shake=0.02 if 0.5 < sg < 0.62 else 0)

def s_loop(t, d, G):
    sg = t / d
    items = bedroom(t) + desk_items(t, books=('e0a020', '8a3fb0', '3a6ea5')) + dev_at_desk(t, 2.0) + flying_cards(t, 6, 9)
    ov = [(ui.label_tag('MOCKS PART 2 IN 3 DAYS', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 470)] + huss_ov(t, G, d, 600)
    return dict(items=items, cam=desk_cam(0.35 * (1 - ease(sg))), env=night_room_env(t), ov=ov)

SHOTS = [
    dict(say="[drama] In this town, nobody is locked in for mocks. [n] Except Dev.", fn=s_hook, music=0.8),
    dict(say="[n] His brother's gaming. His mates are out. [flat] His dad's asleep in a paper hat.", fn=s_others, music=1.0),
    dict(say="[n] And Dev? [drama] Huss. Huss. Huss.", fn=s_huss, music=1.1, sfx=lambda d, v: [(0, 'whoosh', 0.5)]),
    dict(say="[n] Christmas dinner, flashcards out. [up] Nan's quizzing him between roasties.", fn=s_dinner, music=0.9, sfx=lambda d, v: [(d * 0.6, 'ding', 0.6)]),
    dict(say="[n] Mock day. Everyone's panicking. [up] Dev walks in, fully fresh.", fn=s_mock, music=1.0),
    dict(say="[n] Opens the paper. [flat] It's maths. [drama] He revised biology.", fn=s_twist, music=0.6, sfx=lambda d, v: [(d * 0.5, 'boom', 0.8)]),
    dict(say="[n] So, back to the desk. [drama] Huss. Huss. Huss.", fn=s_loop, music=1.0, pad=0.0),
]
