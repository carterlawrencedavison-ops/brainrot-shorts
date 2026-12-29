"""Short 205 — 'What's your wish for 2027?' (trend: on-screen question, then a beat-synced cut to the wish coming true; virlo Dec 29 #3 fresh).
Family edition, every wish comes true slightly wrong: Dad wished to be a millionaire (in Monopoly), Mum wished for a holiday
(paddling pool in the snowy garden), Nan wished to be famous (she's on the bingo leaderboard). YOU CHOOSE your wish:
A be rich (you get Dad's Monopoly money) / B never go to school again (Mr Hale moves in). Grandad's wish: another year with all of us. And a new remote.
~34s, original voice. Chat batch 2026-12-29 for 30 Dec. Reusable: mono_rain(t, x, z), pool(x, z, t), board(t) bingo leaderboard image."""
import math, random
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, DAD, MUM, NAN
from v17 import pop, HALE
from v21 import THEO, GRANDAD
from v192 import KID, DADH, MUMH, NANH, GDH, nye_room, night_env, fam, fcam, wide_cam, theo_cam, cap

OUTFILE = 'Short 205 - Whats Your Wish For 2027.mp4'
HOOK = None
MUSIC = 'party'; BPM = 124; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2050; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty twenty seven': '2027', 'Twenty twenty seven': '2027', 'Three, two, one.': '3, 2, 1.'}
HIGHLIGHT = ['2027?', 'millionaire.', 'monopoly.', 'holiday.', 'famous.', 'bingo', 'rich.', 'school', 'remote.', 'us.']

MONO = [hexc('f2d6e0'), hexc('cfe8c8'), hexc('f6e7a8'), hexc('c8dcf2'), hexc('f2c8a0')]

def mono_rain(t, x, z, n=26, h=8.0, seed=5):
    r = random.Random(seed); o = []
    for i in range(n):
        k = (t * 0.5 + r.random()) % 1
        o.append(box(M(T(x + r.uniform(-3, 3), h * (1 - k), z + r.uniform(-1.5, 1.5)), Ry(t * 2 + i), Rz(0.6 * math.sin(t * 4 + i)), S(0.9, 0.04, 0.5)), MONO[i % 5], 0.1, 0))
    return o

def chain(hd):
    return [box(M(hd, T(0, -1.0, 0.62), Rz(0.0), S(1.2, 0.12, 0.08)), hexc('e8c040'), 0.6, 0.03), ball(M(hd, T(0, -1.35, 0.68), S(0.32)), hexc('e8c040'), 0.6)]

def shades(hd):
    return [box(M(hd, T(0, 0.12, 0.62), S(1.25, 0.32, 0.08)), (0.05, 0.05, 0.07), 0.4, 0.03)]

def pool(x, z, t):
    o = [cyl(M(T(x, 0.45, z), S(4.6, 0.9, 4.6)), hexc('3a8ad0'), 0.2), cyl(M(T(x, 0.62, z), S(4.0, 0.62, 4.0)), (0.45, 0.75, 0.95), 0.6)]
    o += [cyl(M(T(x + 2.7, 1.2, z - 1.6), S(0.1, 2.4, 0.1)), WHITE, 0.1), cyl(M(T(x + 2.7, 2.5, z - 1.6), S(2.2, 0.5, 2.2)), hexc('e05050'), 0.1)]
    return o

def board_img():
    W, H = 760, 520
    im = Image.new('RGBA', (W, H), (20, 20, 30, 235)); dr = ImageDraw.Draw(im)
    f1 = ui.font(52); f2 = ui.font(46)
    dr.text((W // 2, 50), 'BINGO LEADERBOARD', font=f1, fill=(255, 210, 60), anchor='mm')
    for i, (n, s) in enumerate((('1. NAN', '9,412'), ('2. MAUREEN', '12'), ('3. BRIAN', '3'))):
        y = 150 + i * 120
        dr.rounded_rectangle((30, y - 45, W - 30, y + 45), 20, fill=(208, 106, 154) if i == 0 else (60, 60, 80))
        dr.text((60, y), n, font=f2, fill=(255, 255, 255), anchor='lm'); dr.text((W - 60, y), s, font=f2, fill=(255, 255, 255), anchor='rm')
    return im

def q_ov(t):
    return (ui.label_tag("WHAT'S YOUR WISH FOR 2027?", bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 440)

def cut_at(G, word, d, default):
    return cap(G, word, d * default)

def s1(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + fam(t, others=lambda i: dict(mouth='smile', eyes='happy'))
    items += character(M(T(-5.2, 0, 4.6), Ry(0.4)), NANH, dict(mouth='smile', eyes='happy'), t)
    ov = [q_ov(t)]
    if sg > 0.5: ov.append((ui.stamp('MAKE A WISH', bg=(60, 40, 140), size=96), 540, 580, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov)

def s2(t, d, G):
    tc = cut_at(G, 'monopoly', d, 0.6)
    if t < tc - 0.08:
        items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), DADH, dict(mouth='open', eyes='closed', larm=(1.2, -0.3), rarm=(1.2, -0.3)), t)
        c = fcam([(-1.2, 0, 3.6), (1.2, 0, 3.6)], 0.05, 0.14, 42, 1.3, 9.0)
        return dict(items=items, cam=c, env=night_env(t), ov=[q_ov(t), (ui.label_tag('DAD: BE A MILLIONAIRE', bg=(255, 255, 255), size=56), 540, 560)], cap_y=1640)
    rich = dict(DAD, head_extra=lambda hd: shades(hd) + chain(hd))
    items = lounge(t) + mono_rain(t, 0, 3.0) + character(M(T(0, 0, 3.6)), rich, dict(mouth='grin', eyes='happy', larm=(2.4, 0.5), rarm=(2.4, 0.5), jump=0.2 * abs(math.sin(t * 6))), t)
    c = fcam([(-1.4, 0, 3.6), (1.4, 0, 3.6)], 0.05, 0.12, 42, 1.3, 9.0)
    ov = [(ui.stamp('IN MONOPOLY', bg=(200, 35, 45), size=100), 540, 450, 1.0, pop(t, tc))]
    return dict(items=items, cam=c, env=night_env(t, flash=max(0, 1 - (t - tc) * 3)), ov=ov, cap_y=1640, flash=max(0, 0.6 - (t - tc) * 2))

def s3(t, d, G):
    tc = cut_at(G, 'garden', d, 0.55)
    if t < tc - 0.08:
        items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), MUMH, dict(mouth='smile', eyes='closed', larm=(1.2, -0.3), rarm=(1.2, -0.3)), t)
        c = fcam([(-1.2, 0, 3.6), (1.2, 0, 3.6)], 0.05, 0.14, 42, 1.3, 9.0)
        return dict(items=items, cam=c, env=night_env(t), ov=[q_ov(t), (ui.label_tag('MUM: A HOLIDAY', bg=(255, 255, 255), size=56), 540, 560)], cap_y=1640)
    items = snowy_garden(t) + pool(0, 2.0, t)
    items += character(M(T(0, -0.2, 2.0)), dict(MUM, head_extra=shades), dict(mouth='flat', eyes='open', lleg=-1.5, rleg=-1.5, jump=-1.0,
                       larm=(1.0, 0.6), rarm=(0.2, 0.1)), t)
    c = fcam([(-2.6, 0, 2.0), (2.6, 0, 2.0)], 0.1, 0.22, 44, 1.2, 4.4)
    e = env(WINTER_DAY, shadow_center=(0, 2, 2), shadow_size=20)
    ov = [(ui.stamp('IN THE GARDEN', bg=(40, 120, 220), size=100), 540, 520, 1.0, pop(t, tc)), (ui.label_tag('-2 DEGREES', bg=(255, 255, 255), size=56), 540, 660)]
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1640, flash=max(0, 0.6 - (t - tc) * 2))

def s4(t, d, G):
    tc = cut_at(G, 'bingo', d, 0.6)
    if t < tc - 0.08:
        items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), NANH, dict(mouth='smile', eyes='closed', larm=(1.2, -0.3), rarm=(1.2, -0.3)), t)
        c = fcam([(-1.2, 0, 3.6), (1.2, 0, 3.6)], 0.05, 0.14, 42, 1.3, 9.0)
        return dict(items=items, cam=c, env=night_env(t), ov=[q_ov(t), (ui.label_tag('NAN: BE FAMOUS', bg=(255, 255, 255), size=56), 540, 560)], cap_y=1640)
    items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), dict(NAN, head_extra=shades), dict(mouth='grin', eyes='happy', larm=(2.4, 0.4), rarm=(0.6, 0.2)), t)
    c = fcam([(-1.4, 0, 3.6), (1.4, 0, 3.6)], 0.05, 0.12, 42, 1.3, 11.0)
    ov = [(board_img(), 540, 520, 0.85, pop(t, tc))]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640, flash=max(0, 0.6 - (t - tc) * 2))

def s5(t, d, G):
    items = nye_room(t, nan_under=False) + fam(t, theo=dict(mouth='open', eyes='wide'))
    ov = [C.choice_ov(t, d, "What's your wish for 2027?", 'Be rich', 'Never go to school again')]
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov, cap_y=1720)

def s6(t, d, G):
    sg = t / d
    items = lounge(t) + mono_rain(t, 0, 4.6, n=18) + character(M(T(0, 0, 4.6)), dict(THEO, head_extra=shades), dict(mouth='grin', eyes='happy', larm=(2.2, 0.5), rarm=(2.2, 0.5)), t)
    ov = [C.banner_ov(t, 'A', 'You wished to be rich')]
    if sg > 0.4: ov.append((ui.stamp("YOU GOT DAD'S MONOPOLY MONEY", bg=(200, 35, 45), size=64), 540, 470, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=theo_cam(t, d), env=night_env(t), ov=ov, cap_y=1640)

def s7(t, d, G):
    sg = t / d
    th = cap(G, 'hale', d * 0.4)
    items = nye_room(t, nan_under=False) + character(M(T(-1.2, 0, 4.4), Ry(0.4)), THEO, dict(mouth='shock', eyes='wide'), t)
    if t > th - 0.1:
        items += character(M(T(1.6, 0, 3.8), Ry(-0.4)), HALE, dict(mouth='grin', eyes='happy', rarm=(1.6, 0.3), talk=0.3), t)
        items += [box(M(T(1.6, 1.0, 5.0), S(2.2, 2.0, 0.4)), hexc('1f4a3a'), 0.1, 0.03)]
    c = fcam([(-2.2, 0, 4.4), (2.8, 0, 3.8)], 0.06, 0.12, 42, 1.25, 8.0)
    ov = [C.banner_ov(t, 'B', 'No more school')]
    if t > th - 0.05: ov.append((ui.stamp('MR HALE MOVED IN', bg=(122, 43, 58), size=84), 540, 480, 1.0, pop(t, th)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

def s8(t, d, G):
    sg = t / d
    tr = cap(G, 'remote', d * 0.8)
    hug = lambda i: dict(mouth='smile', eyes='happy', larm=(1.0, 0.8), rarm=(1.0, 0.8))
    items = nye_room(t, nan_under=False) + fam(t, theo=hug(0), others=hug, gd=dict(mouth='smile', eyes='happy', larm=(1.5, 0.9), rarm=(1.5, 0.9)))
    items += character(M(T(-4.2, 0, 3.6), Ry(0.4)), NANH, hug(0), t)
    c = fcam([(-4.4, 0, 3.6), (1.8, 0, 1.4), (0, 0, 4.6)], 0.08, 0.2, 46, 1.1, 6.4)
    ov = [(ui.label_tag("GRANDAD'S WISH", bg=(255, 255, 255), size=58), 540, 440)]
    if sg > 0.25: ov.append((ui.stamp('ANOTHER YEAR WITH US', bg=(40, 160, 90), size=78), 540, 570, 1.0, pop(t, d * 0.25)))
    if t > tr - 0.05: ov.append((ui.stamp('+ A NEW REMOTE', bg=(224, 160, 32), fg=(20, 20, 30), size=78, rot=5), 540, 700, 1.0, pop(t, tr)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov)

SHOTS = [
    dict(say="[q] What's your wish for twenty twenty seven? [n] Everyone in my family made one.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Dad wished to be a millionaire. [up] Done. [flat] In Monopoly.", fn=s2, music=1.1, sfx=lambda d, v: [(0.55 * d, 'cash', 0.7)]),
    dict(say="[n] Mum wished for a holiday. [flat] In the garden. In December.", fn=s3, sfx=lambda d, v: [(0.5 * d, 'boom', 0.5)]),
    dict(say="[n] Nan wished to be famous. [up] She's top of the bingo leaderboard.", fn=s4, music=1.1, sfx=lambda d, v: [(0.55 * d, 'ding', 0.6)]),
    dict(say="[q] Your wish? A, be rich. Or B, never go to school again. [n] Three, two, one.", fn=s5, pad=0.6, music=0.8),
    dict(say="[n] A. You're rich. [flat] You've got Dad's Monopoly money.", fn=s6, music=0.6),
    dict(say="[n] B. No more school. [flat] Mr Hale moved in. He teaches you at home now.", fn=s7, music=0.5),
    dict(say="[n] Grandad's wish? [up] Another year with all of us. [flat] And a new remote. [n] Comment your wish.", fn=s8, pad=0.8, music=1.0),
]
