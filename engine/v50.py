"""Short 50 — 'In this town, every time you lie, it snows... but only on you.' Finn has never lied (never had a snow day). Best mate Ruby makes him a clay model of himself that looks like a potato. His first lie snows on the whole town: first snow day in history. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, lounge, lounge_env
from v17 import classroom, class_env, kids, DESKS
from v19 import pop

OUTFILE = 'Short 50 - Lies Make It Snow.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 500; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {}
HIGHLIGHT = ['lie,', 'lie.', 'snows.', 'snow', 'you.', 'finn.', 'never', 'potato.', 'love', 'it.', 'town.', 'history.', 'week.']

FINN = dict(skin=SKIN, shirt=hexc('2f4f8f'), sleeve=hexc('2f4f8f'), tie=hexc('c9a227'), pants=hexc('3a3f4a'), hair=(hexc('c0501a'), 'spiky'), scale=0.8, seed=501)
RUBY = dict(skin=SKIN3, shirt=hexc('2f4f8f'), sleeve=hexc('2f4f8f'), tie=hexc('c9a227'), pants=hexc('3a3f4a'), hair=(hexc('111111'), 'long'), scale=0.8, seed=502)
WEATHER = dict(skin=SKIN2, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'), tie=hexc('d42a2a'), pants=hexc('2b2b33'), hair=(hexc('111111'), 'flat'), seed=503)
MAYOR = dict(skin=SKIN, shirt=hexc('3a3a50'), sleeve=hexc('3a3a50'), tie=hexc('e0a030'), pants=hexc('2b2b33'), hair=(hexc('9a9a9a'), 'flat'), glasses=hexc('111111'), seed=504)
SNOWC = (0.97, 0.97, 1.0)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i):
    rng = random.Random(700 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('beanie', hexc(rng.choice(SHIRTS))) if i % 2 == 0 else None, seed=710 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

# ---------- 3D bits ----------
def cloud(x, y, z, s=1.0, col=(0.78, 0.80, 0.86)):
    return [ball(M(T(x + dx * s, y + dy * s, z), S(r * s)), col, 0.05) for dx, dy, r in ((0, 0, 1.2), (1.0, -0.2, 0.9), (-1.0, -0.2, 0.95), (0.4, 0.5, 0.8))]

def personal_snow(t, x, z, top=8.5, seed=1, n=40):
    return cloud(x, top, z, 1.0) + snow(t, (x, 0, z), n, 1.4, seed, top - 0.6)

def mound(x, z, h, w=2.6):
    if h <= 0.05: return []
    return [ball(M(T(x, 0, z), S(w * 2, h * 2, w * 2)), SNOWC, 0.15)]

def town(t, n=60):
    return snowy_street(t, night=False, with_party=False) + (snow(t, (0, 0, 0), n, 34) if n else [])

def day_env(t, grey=0.0):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34)

def potato(m):
    return [ball(M(m, S(0.55, 0.42, 0.4)), hexc('a07850'), 0.0), ball(M(m, T(0.2, 0.25, 0.15), S(0.25, 0.2, 0.2)), hexc('a07850')),
            box(M(m, T(-0.12, 0.08, 0.38), S(0.07, 0.07, 0.03)), BLACK), box(M(m, T(0.12, 0.1, 0.38), S(0.07, 0.07, 0.03)), BLACK),
            box(M(m, T(0, 0.38, 0.1), S(0.5, 0.12, 0.3)), hexc('c0501a'))]

def potato_hand(h):
    return potato(M(h, T(0, 0.1, 0.55)))

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = town(t, 0)
    x0, z0 = 0.0, 1.0
    lie = sg > 0.45
    items += character(M(T(x0, 0, z0), Ry(0.1)), folk(3), dict(mouth='grin' if not lie else 'shock', eyes='happy' if not lie else 'wide', talk=0.6 if not lie else 0, hpitch=-0.4 * lie), t)
    if lie:
        items += personal_snow(t, x0, z0, 8.5, 3, 50) + mound(x0, z0, 1.6 * ease(min(1, (sg - 0.45) * 2.5)), 1.6)
    for i, (x, z) in enumerate(((-3.6, -1.2), (3.6, -1.0))):
        items += character(M(T(x, 0, z), Ry(-0.4 * (1 if x > 0 else -1))), folk(i + 5), dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-3.6, 0, -1.2), (3.6, 0, -1.0), (x0, 0, z0)], (0.05, 0.18, 1), fov=46, margin=1.1, height=9.0)
    ov = [tag('"I LOVE YOUR BOOTS"', 330)]
    if lie: ov.append((ui.stamp('LIE = SNOW', bg=(30, 120, 200), size=110), 540, 1380, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def s_gags(t, d, G):
    sg = t / d
    B0, B1 = 0.36, 0.7
    if sg < B0:  # the weatherman, buried
        items = town(t, 0)
        k = sg / B0
        items += character(M(T(0, 0, 1.0), Ry(0.0)), WEATHER, dict(mouth='grin', eyes='happy', rarm=(1.6, -0.6), talk=0.8), t)
        items += personal_snow(t, 0, 1.0, 8.5, 5, 50) + mound(0, 1.0, 3.0 + 0.6 * k, 2.2)
        c = frame_cam([(0, 0, 1.0)], (0.1, 0.12, 1), fov=42, margin=1.5, height=9.0)
        ov = [tag('THE WEATHERMAN'), tag('"SUNNY ALL WEEK"', 430, dark=True)]
        return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)
    if sg < B1:  # dad and mum's haircut
        k = (sg - B0) / (B1 - B0)
        items = lounge(t)
        items += character(M(T(-1.5, 0, 0.5), Ry(0.5)), dict(MUM, hair=(hexc('8a5a2b'), 'spiky')), dict(mouth='smile', eyes='open'), t)
        lie = k > 0.3
        items += character(M(T(1.5, 0, 0.8), Ry(-0.5)), DAD, dict(mouth='grin', eyes='happy', larm=(1.0, 0.4), rarm=(1.0, -0.4), talk=0.6 if not lie else 0), t)
        if lie: items += personal_snow(t, 1.5, 0.8, 8.0, 6, 40) + mound(1.5, 0.8, 1.4 * ease(min(1, (k - 0.3) * 2)), 1.6)
        c = frame_cam([(-1.5, 0, 0.5), (1.5, 0, 0.8)], (0.0, 0.15, 1), fov=42, margin=1.3, height=8.5)
        ov = [tag("MUM'S NEW HAIRCUT"), tag('DAD: "I LOVE IT"', 430, dark=True)]
        if lie: ov.append((ui.stamp('KNEE DEEP', bg=(30, 120, 200), size=96), 540, 1380, 1.0, pop(t, d * (B0 + (B1 - B0) * 0.3))))
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)
    # the mayor's snowplough
    k = (sg - B1) / (1 - B1)
    items = town(t, 0)
    px = lerp(-10, 6, k)
    items += car(px, 0, hexc('e0a030'), rot=math.pi / 2)
    items += [box(M(T(px + 5.0, 1.0, 0), S(0.4, 2.0, 5.5)), hexc('d0d0d0'), 0, 0.05)]
    items += character(M(T(px - 0.5, 1.4, 0), Ry(0.0)), MAYOR, dict(mouth='grin', eyes='happy', rarm=(2.4, -0.3), lleg=-1.5, rleg=-1.5), t)
    items += cloud(px - 0.5, 9.5, 0, 1.4) + snow(t, (px - 0.5, 0, 0), 50, 2.0, 7, 8.8)
    c = dict(eye=(px + 2.0, 6.5, 17.0), target=(px - 0.5, 4.0, 0), fov=44)
    ov = [tag('THE MAYOR'), tag('ARRIVES BY SNOWPLOUGH', 430, dark=True, size=50)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = town(t, 0)
    items += character(M(T(0, 0, 1.0), Ry(0.1)), FINN, dict(mouth='flat', eyes='open', larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)
    c = frame_cam([(0, 0, 1.0)], (0.1, 0.1, 1), fov=lerp(40, 34, ease(sg)), margin=1.6, height=5.0)
    ov = [tag('FINN, 11')]
    if sg > 0.3: ov.append((ui.stamp('0 LIES', bg=(30, 30, 40), size=110), 540, 1380, 1.0, pop(t, d * 0.3)))
    if sg > 0.68: ov.append((ui.stamp('0 SNOW DAYS', bg=(30, 120, 200), size=90, rot=4), 540, 470, 1.0, pop(t, d * 0.68)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

FX, FZ = 1.6, -8.0
RX, RZ = -1.6, -8.0
def pair(t, ruby_pose=None, finn_pose=None):
    rp = dict(mouth='smile', eyes='happy', rarm=(1.5, -0.2), rprop=potato_hand); rp.update(ruby_pose or {})
    fp = dict(mouth='flat', eyes='open'); fp.update(finn_pose or {})
    return character(M(T(RX, 0, RZ), Ry(0.7)), RUBY, rp, t) + character(M(T(FX, 0, FZ), Ry(-0.7)), FINN, fp, t)

def pair_cam(k=0.0, fov=(40, 36)):
    return dict(eye=(0, 9.5, 2.5), target=(0, 3.0, -8.0), fov=lerp(46, 40, k))

def s_gift(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t)
    items += pair(t, ruby_pose=dict(rarm=(1.5 if sg > 0.2 else 0.4, -0.2), rprop=potato_hand if sg > 0.2 else None))
    ov = [tag('RUBY. BEST MATE.')]
    if sg > 0.65: ov.append((ui.stamp('IT LOOKS LIKE A POTATO', bg=(230, 40, 40), size=72), 540, 1380, 1.0, pop(t, d * 0.65)))
    c = pair_cam(ease(sg))
    if sg > 0.65:
        c = dict(eye=(RX + 1.8, 6.5, RZ + 7.5), target=(RX + 1.0, 3.3, RZ + 0.6), fov=34)
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1600)

def s_ask(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, others=lambda k: dict(hyaw=0.0, mouth='open', eyes='wide'))
    if not 0.3 <= sg < 0.6:
        items += pair(t, ruby_pose=dict(mouth='smile' if sg < 0.6 else 'sad', eyes='open' if sg < 0.6 else 'look', talk=0.5 if sg < 0.25 else 0))
    if sg < 0.3:
        c = pair_cam(0.3)
        ov = [tag('"DO YOU LIKE IT?"', 330)]
    elif sg < 0.6:
        c = dict(eye=(0, 7.0, -9.5), target=(0, 3.0, 2.0), fov=50)
        ov = [tag('THE WHOLE CLASS', 330)]
    else:
        c = dict(eye=(RX + 1.2, 7.5, RZ + 6.5), target=(RX, 3.6, RZ), fov=32)
        ov = [(ui.stamp('EYES GOING SHINY', bg=(30, 30, 40), size=84), 540, 1380, 1.0, pop(t, d * 0.6))]
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1600)

def s_think(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t) + pair(t, ruby_pose=dict(mouth='sad', eyes='look'), finn_pose=dict(mouth='flat', eyes='wide', hyaw=0.3 * math.sin(t * 3)))
    c = dict(eye=(FX - 1.2, 7.5, FZ + 6.5), target=(FX, 3.6, FZ), fov=lerp(36, 28, ease(sg)))
    ov = []
    if sg < 0.45: ov.append(tag('TRUTH = LOSE BEST MATE', 330, dark=True, size=50))
    else: ov.append(tag('LIE = ???', 330, dark=True, size=64))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, vig=0.3 + 0.3 * sg, cap_y=1600)

def school(t, depth=0.0):
    items = town(t, 0) + building(0, -6, 18, 8, 10, hexc('a35a4a'), night=False, seed=9)
    if depth > 0:
        items.append(box(M(T(0, depth / 2, 0), S(80, depth, 60)), SNOWC, 0, 0.5))
    return items

def s_lie(t, d, G):
    sg = t / d
    if sg < 0.42:
        items = classroom(t) + kids(t) + pair(t, finn_pose=dict(mouth='grin', eyes='happy', talk=0.8, larm=(1.0, 0.5), rarm=(1.0, -0.5)))
        c = pair_cam(0.6)
        ov = [(ui.stamp('"I LOVE IT"', bg=(230, 40, 40), size=110), 540, 1380, 1.0, pop(t, 0.2))]
        return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1600)
    k = (sg - 0.42) / 0.58
    items = school(t, 7.0 * ease(k)) + cloud(0, 22, -2, 6.0, (0.7, 0.72, 0.78)) + snow(t, (0, 0, 0), 500, 24, 9, 22) + snow(t, (0, 0, 0), 300, 12, 10, 20)
    c = dict(eye=(0, 7.0 + 3 * k, 30.0), target=(0, 6.0, -4), fov=50)
    ov = [(ui.stamp('THE WHOLE TOWN', bg=(30, 120, 200), size=100), 540, 400, 1.0, pop(t, d * 0.45))]
    return dict(items=items, cam=c, env=env(WINTER_DAY, sun_col=(0.7, 0.72, 0.78), shadow_center=(0, 2, 0), shadow_size=34), ov=ov, shake=0.015, cap_y=1600)

def s_snowday(t, d, G):
    sg = t / d
    items = school(t, 3.0) + snow(t, (0, 0, 0), 200, 20, 11, 20)
    spots = [(-4.5, 4.5), (-1.5, 6.0), (1.5, 5.5), (4.5, 4.5)]
    for i, (x, z) in enumerate(spots):
        items += character(M(T(x, 2.6, z), Ry(0.2 * math.sin(i))), folk(i + 10), dict(mouth='grin', eyes='happy', jump=abs(math.sin(t * 6 + i)) * 0.8, larm=(2.8, 0.4), rarm=(2.8, -0.4)), t)
    ruby_turn = sg > 0.55
    items += character(M(T(RX + 1.0, 2.6, 9.0), Ry(0.6)), RUBY, dict(mouth='flat' if ruby_turn else 'grin', eyes='look' if ruby_turn else 'happy', hyaw=0.6 if ruby_turn else 0), t)
    items += character(M(T(FX + 0.6, 2.6, 9.0), Ry(-0.6)), FINN, dict(mouth='grin' if not ruby_turn else 'flat', eyes='happy' if not ruby_turn else 'wide', jump=0 if ruby_turn else abs(math.sin(t * 6)) * 0.6), t)
    if not ruby_turn:
        c = dict(eye=(0, 9.5, 24.0), target=(0, 5.0, 5.0), fov=48)
        ov = [(ui.stamp('FIRST SNOW DAY IN HISTORY', bg=(230, 40, 40), size=66), 540, 400, 1.0, pop(t, 0.2)), tag('SCHOOL SHUT: 1 WEEK', 530, dark=True)]
    else:
        c = frame_cam([(RX + 1.0, 2.6, 9.0), (FX + 0.6, 2.6, 9.0)], (0.0, 0.15, 1), fov=40, margin=1.3, height=5.0)
        ov = [tag('"YOU HATED IT, DIDN\'T YOU?"', 330, size=50)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = school(t, 3.0) + snow(t, (0, 0, 0), 260, 20, 12, 20)
    items += character(M(T(RX + 1.0, 2.6, 9.0), Ry(0.6)), RUBY, dict(mouth='grin', eyes='happy', talk=0.6 if sg < 0.35 else 0, rarm=(1.5, -0.2), rprop=potato_hand), t)
    items += character(M(T(FX + 0.6, 2.6, 9.0), Ry(-0.6)), FINN, dict(mouth='grin', eyes='happy'), t)
    c = frame_cam([(RX + 1.0, 2.6, 9.0), (FX + 0.6, 2.6, 9.0)], (0.0, 0.15, 1), fov=lerp(40, 46, ease(sg)), margin=1.3, height=5.0)
    ov = [tag('"I LOVE MY PRESENT TOO"', 330, size=52)]
    if sg > 0.35: ov.append((ui.stamp('+1 WEEK OF SNOW', bg=(30, 120, 200), size=90), 540, 470, 1.0, pop(t, d * 0.35)))
    if sg > 0.6: ov.append((ui.stamp('WORST PRESENT YOU PRETENDED TO LOVE?', bg=(230, 40, 40), size=52), 540, 1380, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, every time you lie, it snows. [flat] But only on you. [n] A little lie gets you a flurry. [flat] A big one needs a shovel.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.45, 'whoosh', 0.7), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] The weatherman is always buried. [flat] Dad told Mum he loved her new haircut. Knee deep. [n] The mayor gets to work by snowplough.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.4), (d * 0.36, 'whoosh', 0.4), (d * 0.47, 'thud', 0.6), (d * 0.7, 'whoosh', 0.4), (d * 0.8, 'buzz', 0.4)]),
    dict(say="[n] Me? I'm Finn. [flat] I've never told a lie. Not once. [n] I'm the only kid in town who's never had a snow day.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'ding', 0.5), (d * 0.68, 'thud', 0.5)]),
    dict(say="[drama] But one day, my best mate Ruby makes me a Christmas present. [n] By hand. [flat] It's a clay model of me. It looks like a potato.", fn=s_gift, music=0.9,
         sfx=lambda d, v: [(d * 0.2, 'pop', 0.5), (d * 0.65, 'scratch', 0.7)]),
    dict(say="[q] She asks, do you like it? [flat] The whole class goes quiet. Even the teacher. [sad] Ruby's eyes go shiny.", fn=s_ask, music=0.4,
         sfx=lambda d, v: [(d * 0.3, 'whoosh', 0.4), (d * 0.6, 'ding', 0.3)]),
    dict(say="[n] If I tell the truth, I lose my best mate. [drama] If I lie, nobody knows what happens to someone who's never lied. [flat] Ruby is still waiting.", fn=s_think, music=0.3,
         sfx=lambda d, v: [(d * 0.45, 'riser', 0.6)]),
    dict(say="[up] So I say, I love it. [drama] And it doesn't snow on me. [hype] It snows on the whole town.", fn=s_lie, music=1.1,
         sfx=lambda d, v: [(0.1, 'pop', 0.5), (d * 0.42, 'boom', 0.8), (d * 0.45, 'whoosh', 0.7)]),
    dict(say="[hype] First snow day in history. [up] School's shut for a week. [n] The weatherman finally gets one right. [n] Ruby looks at me. [flat] You hated it, didn't you?", fn=s_snowday, music=1.0,
         sfx=lambda d, v: [(0.1, 'cheer', 0.8), (d * 0.55, 'scratch', 0.6)]),
    dict(say="[n] Then she says she loves my present too. [flat] And it snows for another week. [n] So she hated hers too. [q] What's the worst present you ever pretended to love?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(d * 0.35, 'whoosh', 0.6), (d * 0.6, 'ding', 0.5)]),
]
