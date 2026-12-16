"""Short 67 — 'In this town, every time you say I'm fine, a little rain cloud appears over your head.' Job interviews are very wet; Mr Hale has said it so much he has his own weather warning; every parents' evening ends in a flood. Sam has never had a cloud because he always says exactly how he feels ('I'm bored. I'm starving. Your breath smells, Grandad.'); the town says he's rude. Christmas Day: Mum is cooking for twenty. The turkey's on fire: 'I'm fine.' Dad drops the gravy, Nan loses her teeth: 'I'm fine.' By two o'clock it's raining in the kitchen and the sprouts are floating. Sam says the one thing nobody in this town says: 'Mum, you're not fine. Sit down. We'll do it.' Clouds gone; Christmas dinner is cereal; best one ever. Mum says 'this is fine' and, for the first time, no cloud. ~65s story."""
import math, random
from common import *
from lib2 import *
from lib4 import turkey, sprouts
import ui
from v3 import lounge, lounge_env, kitchen, MUM, DAD, NAN
from v17 import classroom, class_env
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, street, day_env

OUTFILE = 'Short 67 - I Am Fine Rain Clouds.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 670; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'twenty': '20', 'two': '2'}
HIGHLIGHT = ['fine', 'fine,', 'fine.', 'cloud', 'cloud.', 'wet.', 'flood.', 'rude.', 'sam.', 'fire.', 'floating.', 'cereal.', 'not', 'warning.']

SAM = dict(skin=SKIN3, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'spiky'), scale=0.8, seed=671)
MUMA = dict(MUM, hat=('santa', hexc('d42a2a')))
HALE = dict(skin=SKIN, shirt=hexc('8a8a8a'), sleeve=hexc('8a8a8a'), pants=hexc('3a3a44'), hair=(hexc('777777'), 'flat'), glasses=hexc('222222'), tie=hexc('7a2b2b'), seed=672)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)
HEAD = 4.8

# ---------- rain clouds ----------
def cloud(x, y, z, t, s=1.0, dark=0.0, rain=True, seed=0):
    g = 0.88 - 0.5 * dark
    col = (g, g, g + 0.04)
    out = []
    for ox, oy, r in ((0, 0, 1.0), (-0.75, -0.15, 0.72), (0.75, -0.15, 0.72), (0.3, 0.32, 0.68), (-0.35, 0.28, 0.6)):
        out.append(ball(M(T(x + ox * s, y + oy * s, z), S(1.5 * r * s, 1.1 * r * s, 1.1 * r * s)), col, 0.05))
    if rain:
        rng = random.Random(seed)
        n = int(9 * s + 3)
        top = y - 0.45 * s
        for i in range(n):
            px = x + rng.uniform(-1.0, 1.0) * s; pz = z + rng.uniform(-0.4, 0.4) * s
            ph = (t * 2.2 + rng.random()) % 1.0
            py = top - ph * top
            out.append(box(M(T(px, py, pz), S(0.07, 0.4, 0.07)), (0.45, 0.65, 1.0), 0.4, 0))
    return out

def over(x, z, t, sc=1.0, s=0.8, dark=0.0, seed=0, grow=1.0):
    """cloud above a character standing at (x, z) with character scale sc"""
    if grow <= 0.01: return []
    return cloud(x, HEAD * sc + 1.9 + 0.7 * s, z, t, s * grow, dark, seed=seed)

def g(t, t0, dur=0.25):
    return ease(min(1, max(0, (t - t0) / dur)))

def water(h, col=(0.35, 0.55, 0.85)):
    if h <= 0.01: return []
    return [box(M(T(0, h / 2, 0), S(30, h, 24)), col, 0.08, 0)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 0)
    people = [(-2.8, 0.6, 0.4, 1), (0.2, -0.8, 0.0, 2), (3.0, 0.8, -0.4, 4)]
    for k, (x, z, yaw, i) in enumerate(people):
        t0 = d * (0.35 + k * 0.1)
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i), dict(mouth='flat', eyes='tired' if t > t0 else 'open'), t)
        items += over(x, z, t, grow=g(t, t0), seed=k)
    c = frame_cam([(-2.8, 0, 0.6), (3.0, 0, 0.8)], (0.0, 0.1, 1), fov=40, margin=1.3, height=8.5)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.6: ov.append(st("SAY 'I'M FINE' = RAIN CLOUD", t, d * 0.6, bg=(40, 90, 170), size=62))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_interview(t, d, G):
    sg = t / d
    items = lounge(t, tree=False, fire=False) + dining_table(0, -1.0, w=5, d=3)
    items += character(M(T(-1.6, 0, -3.2), Ry(0.2)), HALE, dict(SIT, mouth='flat', eyes='open'), t)
    items += character(M(T(1.8, 0, -3.2), Ry(-0.2)), folk(6), dict(SIT, mouth='smile', eyes='open'), t)
    items += cloud(1.8, 6.6, -3.2, t, 0.9, 0.2, seed=3)
    items += cloud(-1.6, 6.4, -3.2, t, 0.6, 0.0, seed=4) if sg > 0.5 else []
    c = frame_cam([(-1.6, 0, -3.2), (1.8, 0, -3.2)], (0.0, 0.25, 1), fov=40, margin=1.4, height=7.5)
    ov = [tag('JOB INTERVIEWS')]
    if sg > 0.5: ov.append(st('VERY WET', t, d * 0.5, bg=(40, 90, 170), size=100))
    return dict(items=items, cam=c, env=lounge_env(t, 0.7), ov=ov, cap_y=1600)

def s_hale(t, d, G):
    sg = t / d
    items = classroom(t)
    items += character(M(T(0, 0, -2.0), Ry(0.0)), HALE, dict(mouth='flat', eyes='tired', larm=(0.4, 0.3)), t)
    items += cloud(0, 7.0, -2.0, t, 2.0, 0.75, seed=5)
    c = frame_cam([(0, 0, -2.0)], (0.0, 0.12, 1), fov=42, margin=1.6, height=8.5)
    fl = 0.7 if (sg > 0.55 and int(t * 3) % 4 == 0) else 0
    ov = [tag('MR HALE, MATHS')]
    if sg > 0.45: ov.append(st('YELLOW WEATHER WARNING', t, d * 0.45, bg=(240, 200, 30), size=64, y=1420))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, flash=fl, flash_col=(0.9, 0.95, 1.0), cap_y=1640)

def s_parents(t, d, G):
    sg = t / d
    items = classroom(t) + water(1.6 * ease(sg))
    for k, (x, z, i) in enumerate([(-3.0, -1.0, 0), (0.0, -2.0, 3), (3.0, -1.0, 5)]):
        items += character(M(T(x, 0, z), Ry(-0.2 * (x / 3))), folk(i), dict(mouth='smile', eyes='open'), t)
        items += over(x, z, t, seed=10 + k, dark=0.3)
    c = frame_cam([(-3.0, 0, -1.0), (3.0, 0, -1.0)], (0.0, 0.2, 1), fov=40, margin=1.25, height=8.5)
    ov = [tag("PARENTS' EVENING")]
    if sg > 0.55: ov.append(st('FLOOD', t, d * 0.55, bg=(30, 30, 40), size=120))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 20)
    items += character(M(T(0, 0, 0), Ry(0.0)), SAM, dict(mouth='flat', eyes='open', hyaw=0.2 * math.sin(t * 1.5)), t)
    c = frame_cam([(0, 0, 0)], (0.0, 0.1, 1), fov=40, margin=2.0, height=5.5)
    ov = [tag('SAM, 10')]
    if sg > 0.35: ov.append(st('CLOUDS: 0', t, d * 0.35, bg=(230, 160, 30), size=110))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1660)

def s_honest(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(-1.0, 0, -3.0), Ry(0.2)), GRANDAD, dict(SIT, mouth='shock' if sg > 0.6 else 'smile', eyes='wide' if sg > 0.6 else 'open'), t)
    items += character(M(T(1.8, 0, -0.8), Ry(-0.6)), SAM, dict(mouth='open', eyes='open', talk=1.0, rarm=(1.2, -0.3)), t)
    c = frame_cam([(-1.0, 0, -3.0), (1.8, 0, -0.8)], (0.1, 0.12, 1), fov=40, margin=1.4, height=5.5)
    lab = "I'M BORED." if sg < 0.25 else ("I'M STARVING." if sg < 0.5 else 'YOUR BREATH SMELLS.')
    ov = [tag(lab)]
    if sg > 0.8: ov.append(st('TOWN VERDICT: RUDE', t, d * 0.8, size=76))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

def kit_base(t, burn=0.0):
    items = kitchen(t)
    items += turkey(M(T(2, 3.25, -3)), 0.0)
    if burn > 0:
        for i in range(6):
            ph = (t * 1.6 + i / 6) % 1
            items.append(ball(M(T(2 + 0.5 * math.sin(i * 2.1), 4.6 + ph * 2.2, -3 + 0.3 * math.cos(i)), S(0.6 * (1 - ph) + 0.2)),
                              (1.0, 0.45 + 0.3 * ph, 0.1), 1.0))
    return items

def s_xmas(t, d, G):
    sg = t / d
    items = kit_base(t)
    items += character(M(T(-1.5, 0, 0.5), Ry(0.3)), MUMA, dict(mouth='grin', eyes='happy', larm=(1.0, 0.4), rarm=(1.0, -0.4)), t)
    c = frame_cam([(-1.5, 0, 0.5), (2, 0, -3)], (0.1, 0.15, 1), fov=40, margin=1.4, height=6.5)
    ov = [tag('CHRISTMAS DAY'), st('COOKING FOR 20', t, 0.2, bg=(200, 40, 50), size=86, y=1420)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

def s_fire(t, d, G):
    sg = t / d
    items = kit_base(t, 1.0)
    items += character(M(T(-1.5, 0, 0.5), Ry(0.3)), MUMA, dict(mouth='grin', eyes='wide', larm=(0.6, 0.6)), t)
    items += over(-1.5, 0.5, t, grow=g(t, d * 0.5), seed=20, s=0.7)
    c = frame_cam([(-1.5, 0, 0.5), (2, 0, -3)], (0.1, 0.15, 1), fov=40, margin=1.4, height=7.0)
    ov = [tag('11:00 AM')]
    if sg > 0.5: ov.append(st("'I'M FINE.'", t, d * 0.5, bg=(40, 90, 170), size=100, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=0.3 if sg < 0.08 else 0, flash_col=(1, 0.6, 0.2), cap_y=1660)

def gravy(h):
    return [cyl(M(h, T(0, 0.1, 0.7), S(0.9, 0.5, 0.9)), hexc('f0f0f0')), cyl(M(h, T(0, 0.38, 0.7), S(0.75, 0.05, 0.75)), hexc('6a3a1a'))]

def s_more(t, d, G):
    sg = t / d
    items = kit_base(t, 1.0)
    nanp = sg > 0.5
    items += character(M(T(-3.2, 0, 0.8), Ry(0.4)), MUMA, dict(mouth='grin', eyes='wide'), t)
    items += character(M(T(0.0, 0, 1.4), Ry(0.0)), DAD, dict(mouth='shock', eyes='wide', larm=(0.8, 0.7), rarm=(0.8, -0.7)), t)
    items += [box(M(T(0.6, 0.06, 2.6), S(2.4, 0.08, 1.4)), hexc('6a3a1a'), 0, 0)]
    items += character(M(T(3.2, 0, 0.8), Ry(-0.4)), NAN, dict(mouth='open' if nanp else 'smile', eyes='wide' if nanp else 'open'), t)
    items += over(-3.2, 0.8, t, seed=21, s=0.85, dark=0.2)
    items += over(0.0, 1.4, t, grow=g(t, d * 0.18), seed=22)
    items += over(3.2, 0.8, t, sc=0.92, grow=g(t, d * 0.62), seed=23)
    c = frame_cam([(-3.2, 0, 0.8), (3.2, 0, 0.8)], (0.0, 0.15, 1), fov=40, margin=1.25, height=8.5)
    ov = [tag('DAD: GRAVY' if not nanp else "NAN: WHERE'S MY TEETH")]
    if sg > 0.7: ov.append(st("'I'M FINE.'", t, d * 0.7, bg=(40, 90, 170), size=90, y=1450))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1700)

def s_flood(t, d, G):
    sg = t / d
    items = kit_base(t, 0.5) + water(0.6 + 1.4 * ease(sg))
    for k in range(5):
        items.append(ball(M(T(-3 + k * 1.4, 0.6 + 1.4 * ease(sg) + 0.1 * math.sin(t * 3 + k), 2.5 + 0.5 * math.sin(k)), S(0.45)), hexc('5aa83e')))
    for k, (x, z, S_) in enumerate([(-3.2, 0.2, MUMA), (0.0, -0.4, DAD), (3.2, 0.2, NAN)]):
        items += character(M(T(x, 0, z), Ry(-0.15 * x)), S_, dict(mouth='flat', eyes='tired'), t)
    items += cloud(0, 8.3, -0.2, t, 3.2, 0.8, seed=30)
    c = frame_cam([(-3.2, 0, 0.2), (3.2, 0, 0.2)], (0.0, 0.18, 1), fov=42, margin=1.2, height=9.0)
    fl = 0.8 if int(t * 2.5) % 3 == 0 and sg > 0.2 else 0
    ov = [tag('2:00 PM')]
    if sg > 0.55: ov.append(st('THE SPROUTS ARE FLOATING', t, d * 0.55, bg=(60, 150, 60), size=62, y=1460))
    return dict(items=items, cam=c, env=lounge_env(t, 0.6), ov=ov, flash=fl, flash_col=(0.85, 0.9, 1.0), cap_y=1720)

def s_truth(t, d, G):
    sg = t / d
    items = kit_base(t, 0.5) + water(2.0)
    items += character(M(T(-1.3, 0, 0.5), Ry(0.5)), MUMA, dict(mouth='sad' if sg < 0.6 else 'open', eyes='tired' if sg < 0.6 else 'wide'), t)
    items += over(-1.3, 0.5, t, seed=40, s=1.2, dark=0.7)
    items += character(M(T(2.0, 0, 1.6), Ry(-0.3)), SAM, dict(mouth='flat', eyes='open', larm=(1.2, 0.2), talk=1.0 if sg > 0.35 else 0), t)
    c = frame_cam([(-1.3, 0, 0.5), (1.5, 0, 0.9)], (-0.1, 0.15, 1), fov=40, margin=1.45, height=8.5)
    ov = []
    if sg > 0.4: ov.append(st("MUM, YOU'RE NOT FINE.", t, d * 0.4, bg=(220, 70, 130), size=70, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t, 0.6), ov=ov, cap_y=1720)

def s_cereal(t, d, G):
    sg = t / d
    items = lounge(t) + dining_table(0, -2.0, w=8, d=4)
    for x in (-2.4, 0.0, 2.4):
        items += [cyl(M(T(x, 3.2, -1.3), S(1.0, 0.45, 1.0)), WHITE), cyl(M(T(x, 3.46, -1.3), S(0.85, 0.05, 0.85)), hexc('e8b860'))]
    items += [box(M(T(3.6, 4.0, -1.2), S(0.9, 1.6, 0.4)), hexc('e0402a'), 0.1)]
    seats = [(-3.0, -4.6, 0.0, MUMA), (0.0, -4.8, 0.0, DAD), (3.0, -4.6, 0.0, NAN), (-1.6, -4.7, 0.0, GRANDAD)]
    for x, z, yaw, S_ in seats:
        items += character(M(T(x, 0, z), Ry(yaw)), S_, dict(SIT, mouth='grin', eyes='happy'), t)
    items += character(M(T(1.6, 0, -4.7), Ry(0.0)), SAM, dict(SIT, jump=-0.5, mouth='grin', eyes='happy', rarm=(1.4, -0.2)), t)
    c = frame_cam([(-3.0, 0, -4.6), (3.0, 0, -4.6)], (0.0, 0.5, 1), fov=40, margin=1.15, height=6.0)
    ov = [tag('CHRISTMAS DINNER')]
    if sg > 0.35: ov.append(st('CEREAL', t, d * 0.35, bg=(230, 160, 30), size=120))
    if sg > 0.7: ov.append(tag('BEST ONE EVER', 1560, dark=True))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(-0.9, 0, -3.0), Ry(0.1)), MUMA, dict(SIT, jump=-0.7, mouth='grin', eyes='happy', larm=(0.8, 0.3)), t)
    items += character(M(T(1.6, 0, -2.6), Ry(-0.3)), SAM, dict(SIT, jump=-0.55, mouth='grin', eyes='happy'), t)
    if sg < 0.3:
        items += cloud(-0.9, 5.2, -3.0, t, 0.5 * (1 - sg / 0.3), 0.0, rain=False)
    c = frame_cam([(-0.9, 0, -3.0), (1.6, 0, -2.6)], (0.0, 0.12, 1), fov=40, margin=1.45, height=6.0)
    ov = [tag("'THIS IS FINE.'")]
    if sg > 0.35: ov.append(st('CLOUDS: 0', t, d * 0.35, bg=(230, 160, 30), size=100, y=1420))
    if sg > 0.7: ov.append(tag("WHEN DID YOU LAST SAY IT?", 470, dark=True, size=48))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

def s_wedding(t, d, G):
    sg = t / d
    items = street(t, 0) + building(0, -9, 12, 14, 6, hexc('9a9a92'), seed=7)
    items += character(M(T(-1.3, 0, 0.3), Ry(0.3)), folk(7, shirt=hexc('22222a'), sleeve=hexc('22222a')), dict(mouth='smile', eyes='open'), t)
    items += character(M(T(1.3, 0, 0.3), Ry(-0.3)), folk(1, shirt=WHITE, sleeve=WHITE, pants=WHITE, hair=(hexc('d9a441'), 'long')), dict(mouth='grin', eyes='happy'), t)
    items += over(-1.3, 0.3, t, seed=50, s=0.9, dark=0.3)
    c = frame_cam([(-1.3, 0, 0.3), (1.3, 0, 0.3)], (0.0, 0.1, 1), fov=40, margin=1.6, height=8.5)
    ov = [tag('WEDDINGS')]
    if sg > 0.45: ov.append(st('BRING A COAT', t, d * 0.45, bg=(40, 90, 170), size=96))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_dinghy(t, d, G):
    sg = t / d
    lv = 2.0
    items = kit_base(t, 0.5) + water(lv)
    bx = -4 + 5 * ease(sg)
    bob = 0.12 * math.sin(t * 3)
    items += [box(M(T(bx, lv + 0.2 + bob, 1.0), S(4.0, 0.9, 2.2)), hexc('e0602a'), 0.05, 0.3)]
    items += character(M(T(bx, lv - 0.6 + bob, 1.0), Ry(0.3)), GRANDAD, dict(SIT, mouth='smile', eyes='open', larm=(1.2, 0.5), rarm=(1.2, -0.5)), t)
    items += cloud(bx, lv + 6.0 + bob, 1.0, t, 1.0, 0.5, seed=60)
    c = frame_cam([(-1, lv - 0.6, 1.0), (1.0, lv - 0.6, 1.0)], (0.0, 0.18, 1), fov=40, margin=1.7, height=7.0)
    ov = [tag("GRANDAD'S IN A DINGHY")]
    if sg > 0.55: ov.append(st("'I'M FINE.'", t, d * 0.55, bg=(40, 90, 170), size=96, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t, 0.6), ov=ov, cap_y=1700)

SHOTS = [
    dict(say="[drama] In this town, every time you say I'm fine, [flat] a little rain cloud appears over your head.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.35, 'pop', 0.4), (d * 0.45, 'pop', 0.4), (d * 0.55, 'pop', 0.4), (d * 0.6, 'thud', 0.5)]),
    dict(say="[n] Job interviews are very wet.", fn=s_interview, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] Mr Hale has said it so much, [flat] he has his own weather warning.", fn=s_hale, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'buzz', 0.4), (d * 0.6, 'boom', 0.4)]),
    dict(say="[n] And every parents' evening [flat] ends in a flood.", fn=s_parents, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'thud', 0.5)]),
    dict(say="[n] Weddings? [flat] Bring a coat.", fn=s_wedding, music=1.0, pad=0.4,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Sam. [flat] I've never had a cloud. [n] Because I always say exactly how I feel.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'ding', 0.5)]),
    dict(say="[flat] I'm bored. I'm starving. Your breath smells, Grandad. [n] The whole town says I'm rude.", fn=s_honest, music=0.9,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.25, 'pop', 0.4), (d * 0.5, 'pop', 0.4), (d * 0.8, 'sad_trombone', 0.3)]),
    dict(say="[drama] But one day, it's Christmas Day. [n] And Mum is cooking for twenty people.", fn=s_xmas, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (0.2, 'boom', 0.5)]),
    dict(say="[n] The turkey's on fire. [flat] I'm fine, she says.", fn=s_fire, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] Dad drops the gravy. [flat] I'm fine. [n] Nan loses her teeth. [flat] I'm fine.", fn=s_more, music=1.0,
         sfx=lambda d, v: [(0.05, 'scratch', 0.4), (d * 0.18, 'thud', 0.4), (d * 0.62, 'thud', 0.4), (d * 0.7, 'ding', 0.4)]),
    dict(say="[drama] By two o'clock, it's raining in the kitchen. [flat] The sprouts are floating.", fn=s_flood, music=0.6,
         sfx=lambda d, v: [(0.05, 'boom', 0.6), (d * 0.4, 'boom', 0.4), (d * 0.55, 'pop', 0.5)]),
    dict(say="[n] Grandad's in a dinghy. [flat] He says he's fine.", fn=s_dinghy, music=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'thud', 0.5)]),
    dict(say="[n] So I say the one thing nobody in this town ever says. [sad] Mum, you're not fine. [n] Sit down. We'll do it.", fn=s_truth, music=0.4,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.4, 'ding', 0.5)]),
    dict(say="[up] The clouds are gone. [n] Christmas dinner is cereal. [flat] Best one we've ever had.", fn=s_cereal, music=1.1, pad=0.5,
         sfx=lambda d, v: [(0.05, 'cheer', 0.6), (d * 0.35, 'boom', 0.5), (d * 0.7, 'ding', 0.5)]),
    dict(say="[n] Then Mum says, this is fine. [up] And for the first time ever, [flat] no cloud. [q] When did you last say I'm fine? Tell me.", fn=s_end, music=0.9, pad=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.35, 'ding', 0.5)]),
]
