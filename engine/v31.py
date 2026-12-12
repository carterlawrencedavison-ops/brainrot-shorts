"""Short 31 — Brr basket trend + 0-100% loading. Last slot: Mum's candle or one golden sprout? YOU CHOOSE."""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v3 import bedroom, lounge, lounge_env, MUM, NAN
from v17 import classroom, class_env, DESKS, kid_style
from v8 import chair
from v19 import pop

OUTFILE = 'Short 31 - The Brr Basket.mp4'
HOOK = 'I MADE MY BEST MATE A BRR BASKET…'
HOOK_BG = (60, 140, 200)
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.16
EXPRESSIVE = True; VOICE = 'happy'; SEED = 310; HANDHELD = True; GRADE = True
CAP_FIX = {'eleven years': '11 years', 'Ten percent': '10%', 'Forty': '40%', 'Eighty': '80%', 'Ninety nine percent': '99%', 'Two pound': '£2', 'two pound': '£2',
           'Fifty': '50', 'A hundred': '100', 'Ten orders': '10 orders'}
HIGHLIGHT = ['brr', 'basket', 'basket.', 'sprout', 'sprout,', 'sprout.', 'candle,', 'gold?', '99%.', 'king.', 'wholesale.', 'smell.', 'a,', 'b,', 'shelf.']

YOU = dict(skin=SKIN, shirt=hexc('3a8fb0'), sleeve=hexc('3a8fb0'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), scale=0.85, seed=311)
MATE = dict(skin=SKIN3, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'curly'), scale=0.85, seed=312)
ITEMS = [('SOCKS', 'ff9ac8', 10), ('HOT CHOC', '6b3a1a', 40), ('BLANKET', 'c8283a', 80), ('LIP BALM', 'e0e0e0', 99)]

def basket(m, n_items=0, gold=False, candle=False):
    out = [box(M(m, T(0, 0.5, 0), S(2.4, 1.0, 1.6)), hexc('b08850'), 0, 0.15),
           box(M(m, T(-1.15, 1.6, 0), S(0.15, 1.4, 0.15)), hexc('8a6a3a')), box(M(m, T(1.15, 1.6, 0), S(0.15, 1.4, 0.15)), hexc('8a6a3a')),
           box(M(m, T(0, 2.3, 0), S(2.45, 0.15, 0.15)), hexc('8a6a3a'))]
    spots = [(-0.6, -0.3), (0.5, -0.3), (-0.5, 0.35), (0.55, 0.35)]
    for i in range(min(n_items, 4)):
        name, col, _ = ITEMS[i]
        x, z = spots[i]
        out.append(box(M(m, T(x, 1.15, z), Ry(0.3 * i), S(0.8, 0.55, 0.5)), hexc(col), 0, 0.2))
    if gold:
        out.append(ball(M(m, T(0, 1.55, 0), S(0.55)), (1.0, 0.82, 0.25), 0.35))
    if candle:
        out += [cyl(M(m, T(0, 1.5, 0), S(0.55, 0.8, 0.55)), hexc('f5efe0')), ball(M(m, T(0, 2.05, 0), S(0.14, 0.24, 0.14)), (1, 0.75, 0.25), 1.0)]
    return out

def sprout(m, s=1.0):
    return [ball(M(m, S(0.45 * s)), hexc('6aa84f')), ball(M(m, T(0, 0.08 * s, 0.05 * s), S(0.33 * s)), hexc('8cc63f'))]

def loading_bar(pct):
    from PIL import ImageDraw
    w = 860
    img = ui.rounded(w, 170, 34, (20, 20, 30, 235), (255, 255, 255, 255), 5)
    dr = ImageDraw.Draw(img)
    dr.text((34, 22), 'BRR BASKET LOADING…', font=ui.font(42), fill=(140, 210, 255))
    dr.text((w - 34, 22), f'{pct}%', font=ui.font(44), fill=(255, 255, 255), anchor='ra')
    dr.rounded_rectangle((34, 95, w - 34, 145), 22, fill=(60, 60, 75))
    if pct > 0: dr.rounded_rectangle((34, 95, 34 + max(44, int((w - 68) * pct / 100)), 145), 22, fill=(90, 190, 250))
    return img

def bed_scene(t, pose, n_items=0, gold=False, candle=False):
    items = bedroom(t) + basket(M(T(-4.6, 2.35, -4.0)), n_items, gold, candle)
    p = dict(mouth='grin', eyes='happy'); p.update(pose)
    items += character(M(T(-1.6, 0, -2.6), Ry(-0.9)), YOU, p, t)
    return items

def bed_env(t):
    e = env(INDOOR, sun_dir=(0.3, -1, -0.6), shadow_center=(0, 2, 0), shadow_size=16)
    e.update(sun_col=(0.75, 0.74, 0.8), amb_sky=(0.58, 0.58, 0.66))
    return e

def bed_cam(t, d, tight=False):
    return frame_cam([(-4.6, 0, -4.0), (-1.6, 0, -2.6)], (0.5, 0.35, 1), fov=42, margin=1.05 if tight else 1.3, height=5.5)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    n = min(4, int(sg * 5))
    items = bed_scene(t, dict(rarm=(1.4, -0.2), larm=(1.4, 0.2)), n)
    ov = []
    for i, lab in enumerate(['BLANKETS', 'HOT CHOCOLATE', 'FLUFFY SOCKS']):
        if sg > 0.15 + i * 0.15: ov.append((ui.label_tag(lab, bg=(60, 140, 200), fg=(255, 255, 255), size=52), 540, 420 + i * 100))
    return dict(items=items, cam=bed_cam(t, d), env=bed_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    k = min(3, int(sg * 4.4))
    pct = [10, 40, 80, 99][k]
    items = bed_scene(t, dict(rarm=(1.6 + 0.2 * math.sin(t * 9), -0.2), larm=(1.4, 0.2)), k + 1)
    ov = [(loading_bar(pct), 540, 460, 1.0, pop(t, k * d / 4.4, 0.18))]
    ov.append((ui.label_tag(ITEMS[k][0], bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 620))
    return dict(items=items, cam=bed_cam(t, d, tight=True), env=bed_env(t), ov=ov, flash=0.25 if (sg * 4.4) % 1 < 0.05 else 0)

def s3(t, d, G):
    items = bed_scene(t, dict(mouth='flat', eyes='wide', sweat=True, rarm=(0.4, 0), larm=(0.4, 0)), 4)
    ov = [C.choice_ov(t, d, 'One slot left. £2 in your pocket. Do you...', "Nick Mum's fancy candle", 'Add 1 sprout wrapped in gold', t_count=0.7, step=0.45)]
    return dict(items=items, cam=bed_cam(t, d), env=bed_env(t), ov=ov, vig=0.45, cap_y=1720)

def give_scene(t, sg, pose_mate, gold=False, candle=False, opened=False):
    items = lounge(t) + basket(M(T(0, 0, 2.6)), 4, gold and not opened, candle)
    items += character(M(T(-2.4, 0, 3)), YOU, dict(mouth='grin', eyes='happy'), t)
    p = dict(mouth='grin'); p.update(pose_mate)
    items += character(M(T(2.4, 0, 3), Ry(-0.4)), MATE, p, t)
    return items

def s4(t, d, G):
    sg = t / d
    mum = sg > 0.6
    items = give_scene(t, sg, dict(mouth='grin', eyes='happy', larm=(2.6, 0.3), rarm=(2.6, -0.3)), candle=True)
    pts = [(-2.4, 0, 3), (2.4, 0, 3)]
    if mum:
        items += character(M(T(-6.5, 0, -1.5), Ry(0.6)), MUM, dict(mouth='shock', eyes='wide', brows='angry', rarm=(1.6, -0.6)), t)
        items += [box(M(T(-7.5, 3.6, -3.8), S(3, 0.2, 1)), hexc('7a5a3a'))]
        pts.append((-6.5, 0, -1.5))
    c = frame_cam(pts, (0.25, 0.3, 1), fov=46, margin=1.15)
    ov = [C.banner_ov(t, 'A', "You nicked Mum's candle")]
    if 0.25 < sg < 0.6: ov.append((ui.label_tag('AURA  +500', bg=(60, 160, 90), fg=(255, 255, 255), size=62), 540, 520))
    if mum: ov.append((ui.stamp('MUM CHECKED THE SHELF', bg=(200, 40, 50), size=70), 540, 520, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.015 if mum else 0)

def s5(t, d, G):
    sg = t / d
    opened = sg > 0.3
    happy = sg > 0.65
    sp = (lambda h: sprout(M(h, T(0, -0.3, 0.6)), 1.0)) if opened else (lambda h: [ball(M(h, T(0, -0.3, 0.6), S(0.55)), (1.0, 0.82, 0.25), 0.35)])
    items = give_scene(t, sg, dict(rarm=(1.7, -0.2), rprop=sp, mouth='grin' if happy else 'flat', eyes='happy' if happy else 'wide', tear=happy), gold=True, opened=True)
    c = frame_cam([(2.4, 0, 3)], (-0.2, 0.25, 1), fov=40, margin=1.45)
    ov = [C.banner_ov(t, 'B', 'You added the golden sprout')]
    if happy: ov.append((ui.stamp('BEST PRESENT EVER', bg=(106, 168, 79), size=86), 540, 520, 1.0, pop(t, d * 0.65)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    items = bedroom(t)
    fr = M(T(-1, 6, -9.7))
    items += [box(M(fr, S(3.0, 3.0, 0.15)), hexc('c9a227')), box(M(fr, T(0, 0, 0.08), S(2.5, 2.5, 0.05)), (0.95, 0.95, 0.9))] + sprout(M(fr, T(0, 0, 0.5)), 2.8)
    if sg > 0.6:
        for i in range(5):
            y = 6 + 1.2 + ((t * 0.9 + i * 0.4) % 1.8)
            items.append(box(M(T(-1.6 + i * 0.3 + 0.3 * math.sin(t * 3 + i), y, -9.8), S(0.12, 0.5, 0.05)), (0.55, 0.7, 0.3), 0.3))
    items += character(M(T(2.5, 0, -6.5), Ry(math.pi + 0.5)), MATE, dict(mouth='grin', eyes='happy', larm=(2.6, 0.3)), t)
    c = cam_lerp(((1.0, 6.4, 6.0), (0.3, 5.0, -9.5)), ((0.8, 6.3, 4.0), (0.0, 5.3, -9.5)), sg, (46, 42))
    ov = []
    if sg > 0.6: ov.append((ui.stamp("IT'S STARTING TO SMELL", bg=(106, 168, 79), size=76), 540, 470, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=bed_env(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    items = classroom(t)
    for k, (x, z) in enumerate(DESKS):
        st = kid_style(k)
        items += character(M(T(x, 0, z + 0.4), Ry(math.pi)), st, dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='grin', eyes='happy',
                           rarm=(2.7 + 0.2 * math.sin(t * 7 + k), -0.2) if sg > 0.15 else (0.3, 0)), t)
    items += character(M(T(1, 0, -7.8)), YOU, dict(mouth='grin', eyes='happy', larm=(2.6, 0.3), rarm=(2.6, -0.3)), t)
    items += [box(M(T(1, 6.25 * 0.85 + 0.5, -7.8), S(1.4, 0.5, 1.4)), (1.0, 0.82, 0.25), 0.3)]
    c = cam_lerp(((0, 10, 12), (0.8, 3.8, -6.5)), ((0.4, 9.6, 10.5), (0.8, 4.0, -6.5)), sg, (50, 48))
    orders = [10, 50, 100][min(2, int(sg * 3.2))]
    ov = [(ui.label_tag(f'SPROUT BASKET ORDERS: {orders}', bg=(106, 168, 79), fg=(255, 255, 255), size=54), 540, 420)]
    if sg > 0.72: ov.append((ui.stamp('THE SPROUT KING', bg=(201, 162, 39), fg=(20, 20, 20), size=96), 540, 560, 1.0, pop(t, d * 0.72)))
    return dict(items=items, cam=c, env=class_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = lounge(t) + [box(M(T(0, 1.0, 3.5), S(4.5, 2.0, 2.5)), hexc('8a6a3a'), 0, 0.1)]
    rng = random.Random(4)
    for i in range(40):
        items += sprout(M(T(rng.uniform(-1.9, 1.9), 2.1 + rng.uniform(0, 0.4), 3.5 + rng.uniform(-1, 1))), 0.9)
    items += character(M(T(-3.6, 0, 3.4), Ry(0.6)), NAN, dict(mouth='grin', eyes='happy', rarm=(1.6, -0.3), rprop=lambda h: [box(M(h, T(0, -0.3, 0.55), S(0.6, 0.8, 0.05)), WHITE, 0.2)]), t)
    c = frame_cam([(-3.6, 0, 3.4), (0, 0, 3.5)], (0.2, 0.3, 1), fov=44, margin=1.25)
    ov = [(ui.label_tag('SUPPLIER: NAN', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.55: ov.append((ui.stamp('WHOLESALE', bg=(106, 168, 79), size=100), 540, 560, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    items = give_scene(t, 0, dict(mouth='grin', eyes='happy'), gold=True)
    c = frame_cam([(-2.4, 0, 3), (2.4, 0, 3)], (0.1, 0.25, 1), fov=44, margin=1.3)
    ov = [(C.choice_card('Candle or golden sprout? Comment below', "Mum's fancy candle", 'The golden sprout', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] Everyone's making brr baskets right now. [up] Blankets, hot chocolate, fluffy socks. [hype] So you make one for your best mate. [n] How hard can it be?", fn=s1,
         sfx=lambda d, v: [(d * (0.15 + i * 0.15), 'pop', 0.4) for i in range(3)]),
    dict(say="[n] Loading. [fast] Socks, ten percent. Hot chocolate, forty. Blanket, eighty. [drama] Lip balm. Ninety nine percent.", fn=s2, music=0.8,
         sfx=lambda d, v: [(d * k / 4.4, 'ding', 0.5) for k in range(4)]),
    dict(say="[n] One slot left. Two pound in your pocket. [q] Do you nick Mum's fancy candle, [up] or add one single sprout, wrapped in gold? [fast] Three, two, one.", fn=s3,
         music=0.3, pad=0.6, sfx=lambda d, v: [(0.05, 'whoosh', 0.5)]),
    dict(say="[n] If you picked A, [up] the basket smells amazing. [hype] Your mate loves it! [drama] Then, Mum checks the shelf. [flat] She's been saving that candle for eleven years.", fn=s4, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.25, 'ding', 0.5), (d * 0.6, 'boom', 0.8)]),
    dict(say="[n] If you picked B, [flat] he unwraps the gold. [n] He stares at the sprout. [hype] And says it's the best present he's ever had.", fn=s5, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.3, 'pop', 0.5), (d * 0.65, 'cheer', 0.5)]),
    dict(say="[n] He wasn't joking. [up] He frames it. It's on his bedroom wall. [flat] It's starting to smell. [n] His mum asked him to take it down. [flat] He said no.", fn=s6, music=0.6,
         sfx=lambda d, v: [(d * 0.6, 'sad_trombone', 0.4)]),
    dict(say="[n] Then the whole school wants one. [fast] Ten orders. Fifty. A hundred. [hype] You're the sprout king. [up] Even the teachers are ordering.", fn=s7, music=1.2,
         sfx=lambda d, v: [(d * k / 3.2, 'cash', 0.4) for k in range(1, 3)] + [(d * 0.72, 'boom', 0.7)]),
    dict(say="[n] Nan supplies the sprouts. [flat] Wholesale. [n] She's got a spreadsheet. [up] Grandad does the deliveries.", fn=s8, music=0.9,
         sfx=lambda d, v: [(d * 0.55, 'cash', 0.6)]),
    dict(say="[q] Mum's candle, or the golden sprout? [n] Comment A or B. [flat] The sprout is still on his wall.", fn=s9, pad=2.9, music=1.0),
]
