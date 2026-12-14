"""Short 52 — 'In this town, when someone's thinking about you, you glow.' Noah has never glowed. Christmas Eve power cut: the whole town goes dark, everyone thinks about each other, not enough. Then Noah lights up brighter than the town: it's the new kid, Sam, who's been thinking about him all week. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import dog
from v19 import pop, SITC

OUTFILE = 'Short 52 - Thinking About You Makes You Glow.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 520; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'one million': '1,000,000'}
HIGHLIGHT = ['glow.', 'glow', 'glow?', 'glowed.', 'glowing.', 'brighter', 'dark.', 'lighthouse.', 'noah.', 'sam.', 'me?', 'mate.', 'space.', 'never']

NOAH = dict(skin=SKIN, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), pants=hexc('2b2f3a'), hair=(hexc('3a2a1a'), 'spiky'), hat=('beanie', hexc('2f4f8f')), scale=0.8, seed=521)
SAM = dict(skin=SKIN2, shirt=hexc('3a8f4a'), sleeve=hexc('3a8f4a'), pants=hexc('3a3f4a'), hair=(hexc('111111'), 'curly'), scale=0.8, seed=522)
KEVIN = dict(skin=SKIN, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'flat'), seed=523)
MAYOR = dict(skin=SKIN3, shirt=hexc('3a3a50'), sleeve=hexc('3a3a50'), tie=hexc('e0a030'), pants=hexc('2b2b33'), hair=(hexc('9a9a9a'), 'flat'), glasses=hexc('111111'), seed=524)
LOVE1 = dict(skin=SKIN, shirt=hexc('d06a9a'), sleeve=hexc('d06a9a'), pants=hexc('3a3f4a'), hair=(hexc('5c3317'), 'long'), seed=525)
LOVE2 = dict(skin=SKIN2, shirt=hexc('7a4fd0'), sleeve=hexc('7a4fd0'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'flat'), seed=526)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']
GOLD = (1.0, 0.82, 0.35); PINK = (1.0, 0.45, 0.7)

def folk(i):
    rng = random.Random(800 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('beanie', hexc(rng.choice(SHIRTS))) if i % 2 == 0 else None, seed=810 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

# ---------- glow ----------
def glow(t, x, z, k, col=GOLD, h=5.6, seed=0):
    """sparkles + halo + light pool around a character whose feet are at (x, z). k = brightness 0..1+"""
    if k <= 0.02: return []
    out = [cyl(M(T(x, 0.03, z), S(2.2 + 2.5 * k, 0.04, 2.2 + 2.5 * k)), col, 0.9 * min(1, k))]
    n = int(6 + 14 * min(k, 1.5))
    for i in range(n):
        a = t * (1.5 + 0.3 * (i % 3)) + i * 2.4 + seed
        r = 1.5 + 0.5 * math.sin(i * 1.7)
        y = (0.5 + (i * 0.37 + t * 0.6) % 1.0 * h)
        out.append(ball(M(T(x + r * math.cos(a), y, z + r * math.sin(a)), S(0.16 + 0.1 * min(k, 1))), col, 1.0))
    for i in range(10):
        a = 2 * math.pi * i / 10 + t
        out.append(ball(M(T(x + 0.9 * math.cos(a), h + 0.35, z + 0.9 * math.sin(a)), S(0.18)), col, 1.0))
    return out

def glow_light(x, z, k, col=GOLD, h=5.6):
    return ((x, h * 0.6, z + 1.0), tuple(c * min(1.6, 0.6 + k) for c in col), 6 + 10 * k)

# ---------- sets ----------
def town(t, lit=True, tree_on=True, n=50):
    items = snowy_street(t, night=lit, with_party=False)
    items += tree_pine(-9, -4, 1.5, lights=tree_on, t=t, star=tree_on, snow=True)
    if n: items += snow(t, (0, 0, 0), n, 30, 4, 18)
    return items

def town_env(lit=True, lights=(), dark=0.0):
    e = env(NIGHT, shadow_center=(0, 2, 0), shadow_size=34)
    L = list(lights)
    if lit: L += street_lights()
    e['lights'] = L[:12]
    if dark:
        e['amb_sky'] = lerpv(e['amb_sky'], (0.05, 0.06, 0.12), dark)
        e['amb_gnd'] = lerpv(e['amb_gnd'], (0.03, 0.03, 0.05), dark)
        e['sun_col'] = lerpv(e['sun_col'], (0.12, 0.14, 0.25), dark)
    return e

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    x0, z0 = 0.0, 1.0
    k = ease(min(1, sg * 2.2)) * (1 + 0.6 * ease(max(0, (sg - 0.55) * 2.2)))
    items = town(t, n=40)
    items += character(M(T(x0, 0, z0), Ry(0.1)), folk(3), dict(mouth='grin' if sg > 0.3 else 'smile', eyes='happy', larm=(0.6 + 1.6 * (sg > 0.55), 0.4), rarm=(0.6 + 1.6 * (sg > 0.55), -0.4)), t)
    items += glow(t, x0, z0, k)
    c = frame_cam([(x0, 0, z0)], (0.1, 0.15, 1), fov=lerp(42, 36, ease(sg)), margin=1.7, height=6.5)
    ov = [(ui.stamp('THINK OF YOU = YOU GLOW', bg=(230, 160, 30), size=80), 540, 1380, 1.0, pop(t, 0.3))]
    if sg > 0.55: ov.append(tag('MORE THINKING = BRIGHTER', 330, dark=True, size=52))
    return dict(items=items, cam=c, env=town_env(lights=[glow_light(x0, z0, k)]), ov=ov, cap_y=1600)

def s_gags(t, d, G):
    sg = t / d
    B0, B1 = 0.36, 0.68
    if sg < B0:  # couple glowing pink at each other
        items = town(t, n=30)
        items += bench(0, 0.5)
        items += character(M(T(-1.1, 0, 0.8), Ry(0.6)), LOVE1, dict(SITC, mouth='grin', eyes='happy', hyaw=0.5), t)
        items += character(M(T(1.1, 0, 0.8), Ry(-0.6)), LOVE2, dict(SITC, mouth='grin', eyes='happy', hyaw=-0.5), t)
        items += glow(t, -1.1, 0.8, 1.0, PINK, 4.8, 1) + glow(t, 1.1, 0.8, 1.0, PINK, 4.8, 2)
        c = frame_cam([(-1.1, 0, 0.8), (1.1, 0, 0.8)], (0.0, 0.18, 1), fov=40, margin=1.5, height=7.0)
        ov = [tag('COUPLES'), tag('PINK. ALL DAY.', 430, dark=True)]
        if sg > B0 * 0.55: ov.append((ui.stamp('DISGUSTING', bg=(230, 40, 40), size=100), 540, 1380, 1.0, pop(t, d * B0 * 0.55)))
        return dict(items=items, cam=c, env=town_env(lights=[glow_light(-1.1, 0.8, 1.0, PINK), glow_light(1.1, 0.8, 1.0, PINK)]), ov=ov, cap_y=1600)
    if sg < B1:  # Kevin the lighthouse
        k = (sg - B0) / (B1 - B0)
        items = town(t, n=30)
        items += character(M(T(0, 0, 1.0), Ry(0.1)), KEVIN, dict(mouth='flat', eyes='tired', larm=(0.4, 0.3), rarm=(0.4, -0.3)), t)
        items += glow(t, 0, 1.0, 2.2, GOLD, 5.6, 3)
        for sd in (-1, 1):  # beams of light sweeping sideways
            a = sd * (math.pi / 2 + 0.5 * math.sin(t * 2.0))
            items.append(box(M(T(0, 6.8, 0.0), Ry(a), Rx(-0.15), T(0, 0, 10), S(0.6, 0.6, 18)), (1, 0.95, 0.7), 0.8, 0.02))
        c = frame_cam([(0, 0, 1.0)], (0.12, 0.2, 1), fov=lerp(46, 40, k), margin=1.9, height=7.0)
        ov = [tag('KEVIN'), tag('OWES EVERYONE MONEY', 430, dark=True, size=50)]
        if k > 0.45: ov.append((ui.stamp('HUMAN LIGHTHOUSE', bg=(230, 160, 30), size=90), 540, 1380, 1.0, pop(t, d * (B0 + (B1 - B0) * 0.45))))
        return dict(items=items, cam=c, env=town_env(lights=[glow_light(0, 1.0, 2.2)]), ov=ov, cap_y=1600, flash=0.15 * (0.5 + 0.5 * math.sin(t * 6)))
    # the dog at five o'clock
    k = (sg - B1) / (1 - B1)
    on = k > 0.4
    items = town(t, n=30)
    items += dog(M(T(0, 0, 1.0), Ry(0.4)), t, wag=2.0 if on else 0.4)
    if on: items += glow(t, 0, 1.0, 1.0, GOLD, 3.0, 4)
    c = dict(eye=(3.0, 4.0, 10.5), target=(0, 1.8, 1.0), fov=38)
    ov = [tag("MR PATEL'S DOG"), tag('4:59 PM' if not on else '5:00 PM', 430, dark=True)]
    if on: ov.append((ui.stamp('DINNER TIME', bg=(230, 160, 30), size=96), 540, 1380, 1.0, pop(t, d * (B1 + (1 - B1) * 0.4))))
    return dict(items=items, cam=c, env=town_env(lights=[glow_light(0, 1.0, 1.0 if on else 0.01, h=3.0)]), ov=ov, cap_y=1600)

def bench(x, z):
    return [box(M(T(x, 1.55, z), S(4.6, 0.25, 1.4)), hexc('7a5a3a')), box(M(T(x, 2.5, z - 0.6), S(4.6, 1.4, 0.2)), hexc('7a5a3a')),
            box(M(T(x - 2.0, 0.75, z), S(0.25, 1.5, 1.2)), (0.2, 0.2, 0.22)), box(M(T(x + 2.0, 0.75, z), S(0.25, 1.5, 1.2)), (0.2, 0.2, 0.22))]

def s_me(t, d, G):
    sg = t / d
    items = town(t, n=40)
    items += character(M(T(0, 0, 1.0), Ry(0.1)), NOAH, dict(mouth='flat', eyes='open', larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)
    for i, (x, z) in enumerate(((-3.8, -1.0), (3.8, -1.2))):
        items += character(M(T(x, 0, z), Ry(0.3 if x < 0 else -0.3)), folk(i + 6), dict(mouth='smile', eyes='happy'), t)
        items += glow(t, x, z, 0.7, PINK if i else GOLD, 5.6, 5 + i)
    c = frame_cam([(-3.8, 0, -1.0), (3.8, 0, -1.2), (0, 0, 1.0)], (0.05, 0.15, 1), fov=lerp(44, 38, ease(sg)), margin=1.15, height=6.0)
    if sg > 0.4:
        c = frame_cam([(0, 0, 1.0)], (0.1, 0.1, 1), fov=36, margin=1.9, height=5.6)
    ov = [tag('NOAH, 11')]
    if 0.4 < sg < 0.5: ov.append((ui.stamp('0% GLOW', bg=(30, 30, 40), size=120), 540, 1380, 1.0, pop(t, d * 0.4)))
    if 0.5 < sg < 0.75: ov.append((ui.stamp('NOT EVEN ON MY BIRTHDAY', bg=(230, 40, 40), size=64, rot=4), 540, 1380, 1.0, pop(t, d * 0.5)))
    if sg > 0.75: ov.append((ui.stamp('DIAGNOSIS: UNTHOUGHT ABOUT', bg=(30, 120, 200), size=60, rot=4), 540, 1380, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=town_env(lights=[glow_light(-3.8, -1.0, 0.7), glow_light(3.8, -1.2, 0.7, PINK)]), ov=ov, cap_y=1600)

def s_cut(t, d, G):
    sg = t / d
    off = sg > 0.3
    k = ease(min(1, (sg - 0.3) * 4)) if off else 0.0
    items = town(t, lit=not off, tree_on=not off, n=60)
    items += crowd(t, 10, 2, 2, spread=(7, 3), seed=7, dance=0.0 if off else 0.6, mood='flat' if off else 'smile')
    c = dict(eye=(-2.0, 8.0, 24.0), target=(-3.0, 5.5, -2.0), fov=50)
    ov = [tag('CHRISTMAS EVE')]
    if off: ov.append((ui.stamp('POWER CUT', bg=(30, 30, 40), size=120), 540, 1380, 1.0, pop(t, d * 0.3)))
    if sg > 0.65: ov.append(tag("SANTA'S RUNWAY: DARK", 430, dark=True, size=50))
    return dict(items=items, cam=c, env=town_env(lit=not off, dark=0.75 * k), ov=ov, flash=0.5 * max(0, 1 - abs(sg - 0.3) / 0.03), cap_y=1600)

CROWD = [(-5.0, -1.0), (-2.5, -2.0), (0.0, -1.5), (2.5, -2.0), (5.0, -1.0), (-3.8, 1.2), (3.8, 1.2)]
NX, NZ = 0.0, 3.6

def town_square(t, k_crowd=0.0, noah_k=0.0, mayor=True, crowd_pose=None, noah_pose=None):
    items = town(t, lit=False, tree_on=noah_k > 0.8, n=40)
    lights = []
    for i, (x, z) in enumerate(CROWD):
        p = dict(mouth='flat', eyes='closed' if k_crowd > 0 and noah_k < 0.3 else 'open', hpitch=-0.2 if k_crowd > 0 and noah_k < 0.3 else 0); p.update((crowd_pose or {}))
        yaw = math.atan2(NX - x, NZ - z) if noah_k > 0.3 else 0.2 * math.sin(i)
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i + 20), p, t)
        if k_crowd > 0: items += glow(t, x, z, k_crowd * (0.6 + 0.4 * math.sin(t * 3 + i)), GOLD if i % 2 else PINK, 5.6, i)
    if k_crowd > 0:
        lights += [glow_light(-2.5, -2.0, k_crowd), glow_light(2.5, -2.0, k_crowd, PINK)]
    if mayor:
        lights.append(((-6.0, 5.0, 5.5), (0.9, 0.85, 0.7), 10))
        items += character(M(T(-7.5, 0, 2.5), Ry(0.6)), MAYOR, dict(mouth='open', eyes='wide', larm=(2.2, 0.5), rarm=(2.2, -0.5), talk=0.6), t)
    np_ = dict(mouth='flat', eyes='open'); np_.update(noah_pose or {})
    items += character(M(T(NX, 0, NZ), Ry(0.0)), NOAH, np_, t)
    if noah_k > 0:
        items += glow(t, NX, NZ, noah_k, GOLD, 4.6, 9)
        lights.append(glow_light(NX, NZ, noah_k * 1.4, h=4.6))
    return items, lights

def s_mayor(t, d, G):
    sg = t / d
    k = ease(max(0, (sg - 0.3) / 0.4)) * 0.5
    items, lights = town_square(t, k_crowd=k)
    if sg < 0.3:
        c = frame_cam([(-7.5, 0, 2.5)], (0.45, 0.15, 1), fov=40, margin=1.9, height=6.5)
        ov = [tag('THE MAYOR'), tag('"EVERYONE, THINK. HARD."', 430, dark=True, size=50)]
    else:
        c = dict(eye=(0.0, 9.0, 18.0), target=(0, 3.5, 0.0), fov=48)
        ov = [tag('THE WHOLE TOWN THINKS')]
        if sg > 0.72: ov.append((ui.stamp('NOT ENOUGH', bg=(230, 40, 40), size=110), 540, 1380, 1.0, pop(t, d * 0.72)))
    return dict(items=items, cam=c, env=town_env(lit=False, lights=lights, dark=0.75), ov=ov, cap_y=1600)

def s_twist(t, d, G):
    sg = t / d
    k = ease(min(1, sg * 2.0)) * 2.4
    items, lights = town_square(t, k_crowd=0.3, noah_k=k, mayor=True, crowd_pose=dict(mouth='open', eyes='wide'),
                                noah_pose=dict(mouth='shock', eyes='wide', larm=(1.2, 0.5), rarm=(1.2, -0.5)))
    if sg > 0.5:  # planes circling
        for i in range(2):
            a = t * 0.8 + i * math.pi
            px, pz = 14 * math.cos(a), -6 + 8 * math.sin(a)
            items += [box(M(T(px, 24, pz), Ry(-a), S(4, 0.7, 0.8)), WHITE), box(M(T(px, 24, pz), Ry(-a), S(0.6, 0.2, 5)), WHITE),
                      ball(M(T(px, 23.6, pz), S(0.3)), (1, 0.2, 0.2), 1.0)]
    if sg < 0.5:
        c = frame_cam([(NX, 0, NZ)], (0.0, 0.12, 1), fov=lerp(40, 34, ease(sg / 0.5)), margin=1.6, height=4.8)
        ov = [(ui.stamp('BRIGHTER THAN THE WHOLE TOWN', bg=(230, 160, 30), size=62), 540, 1380, 1.0, pop(t, d * 0.25))]
    else:
        c = dict(eye=(0, 6.0, 26.0), target=(0, 10.0, -2.0), fov=54)
        ov = [tag('PLANES START CIRCLING', 330, dark=True, size=52)] + ([(ui.stamp('SANTA: CLEARED TO LAND', bg=(230, 40, 40), size=70), 540, 1380, 1.0, pop(t, d * 0.75))] if sg > 0.75 else [])
        ov = ov + []
    return dict(items=items, cam=c, env=town_env(lit=False, lights=lights, dark=0.6), ov=ov, flash=0.8 * max(0, 1 - sg / 0.08), cap_y=1600)

SX, SZ = 6.0, 1.0

def steps(x, z):
    return [box(M(T(x, 0.45, z - 0.6), S(4.0, 0.9, 1.4)), (0.6, 0.6, 0.62)), box(M(T(x, 1.2, z - 1.8), S(4.0, 1.6, 1.4)), (0.6, 0.6, 0.62))]

def s_follow(t, d, G):
    sg = t / d
    items = town(t, lit=False, tree_on=False, n=40) + building(SX, SZ - 8, 10, 9, 8, hexc('8c5a4a'), night=False, seed=4) + steps(SX, SZ)
    lights = []
    if sg < 0.45:
        nx = lerp(-4.0, SX - 2.6, ease(sg / 0.45))
        items += character(M(T(nx, 0, SZ + 1.5), Ry(math.pi / 2)), NOAH, dict(mouth='flat', eyes='open', walk=1.0), t)
        items += glow(t, nx, SZ + 1.5, 2.0, GOLD, 4.6, 9)
        lights.append(glow_light(nx, SZ + 1.5, 2.0, h=4.6))
        items += character(M(T(SX, 0.9, SZ), Ry(-0.2)), SAM, dict(SITC, mouth='sad', eyes='look', hpitch=0.3), t)
        c = frame_cam([(nx, 0, SZ + 1.5), (SX, 0.9, SZ)], (-0.05, 0.15, 1), fov=44, margin=1.25, height=5.0)
        ov = [tag('I FOLLOW THE LIGHT')]
    else:
        items += character(M(T(SX - 2.6, 0, SZ + 1.5), Ry(0.8)), NOAH, dict(mouth='open', eyes='wide'), t)
        items += glow(t, SX - 2.6, SZ + 1.5, 2.0, GOLD, 4.6, 9)
        lights.append(glow_light(SX - 2.6, SZ + 1.5, 2.0, h=4.6))
        items += character(M(T(SX, 0.9, SZ), Ry(-0.5)), SAM, dict(SITC, mouth='flat', eyes='open', hyaw=-0.3), t)
        c = frame_cam([(SX - 2.6, 0, SZ + 1.5), (SX, 0.9, SZ)], (-0.15, 0.15, 1), fov=40, margin=1.3, height=4.8)
        ov = [tag('SAM. THE NEW KID.'), tag('MOVED IN ON MONDAY', 430, dark=True, size=50)]
    return dict(items=items, cam=c, env=town_env(lit=False, lights=lights, dark=0.6), ov=ov, cap_y=1600)

def s_sam(t, d, G):
    sg = t / d
    sam_k = ease(max(0, (sg - 0.7) / 0.3)) * 1.6
    items = town(t, lit=False, tree_on=False, n=40) + building(SX, SZ - 8, 10, 9, 8, hexc('8c5a4a'), night=False, seed=4) + steps(SX, SZ)
    items += character(M(T(SX - 2.6, 0, SZ + 1.5), Ry(0.8)), NOAH, dict(mouth='smile' if sg > 0.6 else 'flat', eyes='happy' if sg > 0.6 else 'open'), t)
    items += glow(t, SX - 2.6, SZ + 1.5, 2.0, GOLD, 4.6, 9)
    items += character(M(T(SX, 0.9, SZ), Ry(-0.5)), SAM, dict(SITC, mouth='sad' if sg < 0.6 else 'grin', eyes='look' if sg < 0.6 else 'happy', hyaw=-0.3, talk=0.4 if 0.2 < sg < 0.55 else 0), t)
    items += glow(t, SX, SZ, sam_k, (0.5, 0.9, 1.0), 4.4, 3)
    lights = [glow_light(SX - 2.6, SZ + 1.5, 2.0, h=4.6)] + ([glow_light(SX, SZ, sam_k, (0.5, 0.9, 1.0), 4.4)] if sam_k > 0 else [])
    if sg < 0.6:
        c = dict(eye=(SX - 2.4, 5.4, SZ + 11.0), target=(SX - 0.8, 3.3, SZ), fov=36)
        ov = [tag('"WILL YOU BE MY MATE?"', 330, size=52)]
    else:
        c = frame_cam([(SX - 2.6, 0, SZ + 1.5), (SX, 0.9, SZ)], (-0.15, 0.15, 1), fov=40, margin=1.3, height=4.8)
        ov = [tag('SO I THINK ABOUT HIM BACK', 330, dark=True, size=50)]
    return dict(items=items, cam=c, env=town_env(lit=False, lights=lights, dark=0.6), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = town(t, lit=True, tree_on=True, n=60)
    items += crowd(t, 10, 0, -3, spread=(8, 2), seed=9, dance=0.8, mood='grin')
    for x, st, col, s in ((-1.4, NOAH, GOLD, 9), (1.4, SAM, (0.5, 0.9, 1.0), 3)):
        items += character(M(T(x, 0, 3.0), Ry(0.0)), st, dict(mouth='grin', eyes='happy', jump=abs(math.sin(t * 5 + x)) * 0.5, larm=(2.6, 0.4), rarm=(2.6, -0.4)), t)
        items += glow(t, x, 3.0, 1.8, col, 4.6, s)
    lights = [glow_light(-1.4, 3.0, 1.8, h=4.6), glow_light(1.4, 3.0, 1.8, (0.5, 0.9, 1.0), 4.6)]
    if sg < 0.62:
        c = frame_cam([(-1.4, 0, 3.0), (1.4, 0, 3.0)], (0.0, 0.15, 1), fov=lerp(40, 44, ease(sg)), margin=1.35, height=5.0)
        ov = [tag('THE FAIR IS BACK ON')]
        if sg > 0.3: ov.append((ui.stamp('VISIBLE FROM SPACE', bg=(230, 160, 30), size=90), 540, 1380, 1.0, pop(t, d * 0.3)))
    else:
        c = dict(eye=(0, 60.0, 30.0), target=(0, 0, 0), fov=lerp(50, 60, ease((sg - 0.62) / 0.38)))
        ov = [(ui.stamp('WHO WOULD MAKE YOU GLOW?', bg=(230, 40, 40), size=66), 540, 1380, 1.0, pop(t, d * 0.65))]
    return dict(items=items, cam=c, env=town_env(lit=True, lights=lights), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, when someone's thinking about you, you glow. [flat] The more they think, the brighter you get.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (0.3, 'ding', 0.5), (d * 0.55, 'riser', 0.4)]),
    dict(say="[n] Couples glow pink all day. [flat] It's disgusting. [n] Kevin owes everyone money. [flat] He's basically a lighthouse. [n] Mr Patel's dog glows at five o'clock. Dinner time.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.4), (d * 0.2, 'scratch', 0.5), (d * 0.36, 'whoosh', 0.4), (d * 0.5, 'power_down', 0.3), (d * 0.68, 'whoosh', 0.4), (d * 0.82, 'ding', 0.6)]),
    dict(say="[n] Me? I'm Noah. [flat] I've never glowed. Not once. [n] Not even on my birthday. [flat] The doctor says I'm fine. Just unthought about.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.4, 'thud', 0.5), (d * 0.5, 'sad_trombone', 0.4), (d * 0.75, 'ding', 0.4)]),
    dict(say="[drama] But one day, on Christmas Eve, the whole town has a power cut. [flat] The lights. The tree. Santa's runway. All dark.", fn=s_cut, music=0.4,
         sfx=lambda d, v: [(d * 0.3, 'power_down', 0.8), (d * 0.32, 'boom', 0.4)]),
    dict(say="[up] The mayor says, everyone, think about each other. Hard. [n] The couples try. Kevin's mates try. Even the dog tries. [flat] It's not enough.", fn=s_mayor, music=0.5,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.4), (d * 0.3, 'riser', 0.5), (d * 0.72, 'buzz', 0.6)]),
    dict(say="[drama] Then I start glowing. [hype] Brighter than the whole town. [n] Planes start circling. [flat] Santa uses me as a runway.", fn=s_twist, music=1.1,
         sfx=lambda d, v: [(0.05, 'boom', 0.8), (0.1, 'whoosh', 0.7), (d * 0.6, 'whoosh', 0.5)]),
    dict(say="[q] But who's thinking about me? [n] I follow the light down the street. [flat] It leads to the new kid. Sam. He moved in on Monday.", fn=s_follow, music=0.6,
         sfx=lambda d, v: [(d * 0.45, 'ding', 0.4)]),
    dict(say="[sad] He's been thinking about me all week. [n] He just wanted to ask if I'd be his mate. [up] So I think about him back.", fn=s_sam, music=0.7,
         sfx=lambda d, v: [(d * 0.7, 'riser', 0.5), (d * 0.85, 'ding', 0.6)]),
    dict(say="[hype] Now we both glow. [n] The fair's back on. [n] Sam's mum cried. [flat] Mum says you can see us from space. [q] Who would make you glow?", fn=s_end, music=1.1, pad=1.0,
         sfx=lambda d, v: [(0.1, 'cheer', 0.8), (d * 0.3, 'pop', 0.5), (d * 0.62, 'whoosh', 0.6)]),
]
