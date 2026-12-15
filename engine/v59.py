"""Short 59 — 'In this town, every time someone yawns, the sun goes down. For everyone.' Maths lessons happen in the dark; Uncle Gary is banned from telling fishing stories (ten-minute eclipse minimum); everyone drinks seven coffees before breakfast, the dog's on four. Isla has never yawned. Christmas Eve: the whole town is too excited to yawn. No yawns, no night; no night, no Santa. Gary's longest fishing story and Mr Hale reading the maths textbook do nothing. 11:59 PM, still sunny, everyone looks at Isla: she thinks about Gary's fish, long division and Dad's car insurance, and yawns for the first time. The sun drops like a stone, Santa lands; her first yawn lasts till Boxing Day. ~65s story."""
import math, random
from common import *
from lib2 import *
from lib4 import SANTA
import ui
from v3 import lounge, lounge_env, dog, MUM, DAD
from v19 import pop, SITC
from v17 import classroom, class_env, kids, HALE
from v21 import GARY

OUTFILE = 'Short 59 - Every Yawn Makes the Sun Go Down.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 96; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 590; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'eleven fifty nine.': '11:59.', 'seven coffees': '7 coffees', 'four.': '4.', 'Ten minute': '10 minute'}
HIGHLIGHT = ['yawns,', 'yawn.', 'yawned.', 'down.', 'dark.', 'banned', 'coffees', 'isla.', 'santa.', 'nothing.', 'night.', 'stone.', 'lands.', 'boxing']

ISLA = dict(skin=SKIN, shirt=hexc('f08a30'), sleeve=hexc('f08a30'), pants=hexc('2b2f3a'), hair=(hexc('d9a441'), 'long'), hat=('beanie', hexc('2e8b3a')), scale=0.82, seed=591)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']
YAWN = dict(mouth='open', eyes='closed', hpitch=-0.3, larm=(2.6, 1.3), rarm=(2.6, -1.3))

def folk(i):
    rng = random.Random(900 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('santa', hexc('d42a2a')) if i % 3 == 0 else None, seed=910 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

# ---------- props ----------
def mug_hand(h):
    return [cyl(M(h, T(0, 0.3, 0.5), S(0.55, 0.7, 0.55)), hexc('f5f5f5')), cyl(M(h, T(0, 0.62, 0.5), S(0.45, 0.05, 0.45)), hexc('4a2a1a'))]

def fish_hand(h):
    return [ball(M(h, T(0.0, 0.2, 1.2), S(0.5, 0.5, 1.6)), hexc('8ab0c8'), 0.1), box(M(h, T(0, 0.2, 2.6), Rx(0.0), S(0.1, 0.8, 0.6)), hexc('6a90a8'))]

def book_hand(h):
    return [box(M(h, T(0.6, 0.3, 0.6), Ry(0.3), S(1.6, 2.0, 0.4)), hexc('1e4fa0'), 0, 0.05), box(M(h, T(0.6, 0.3, 0.82), Ry(0.3), S(1.2, 0.3, 0.02)), WHITE, 0.2, 0)]

def sun(x, y, z, s=6.0):
    return [ball(M(T(x, y, z), S(s)), (1.0, 0.85, 0.3), 1.0)]

def sleigh(m, t):
    out = [box(M(m, T(0, 1.4, 0), S(3.0, 1.6, 4.4)), hexc('c8283a'), 0.1, 0.3), box(M(m, T(0, 2.4, -1.8), S(3.0, 1.6, 0.8)), hexc('c8283a'), 0.1, 0.2)]
    for sx in (-1.4, 1.4): out.append(box(M(m, T(sx, 0.3, 0.3), S(0.2, 0.2, 5.6)), hexc('f2c94c'), 0.3))
    out += character(M(m, T(0, 1.2, -0.4), Ry(-1.0)), SANTA, dict(SITC, mouth='grin', eyes='happy', jump=-1.25, larm=(2.4, 1.2)), t)
    for i in range(2):
        for sx in (-1.2, 1.2):
            r = M(m, T(sx, 1.0 + 0.3 * math.sin(t * 8 + i), 6.5 + i * 3.6))
            out += [box(M(r, T(0, 1.6, 0), S(1.0, 1.0, 2.4)), hexc('8a5a3a')), box(M(r, T(0, 2.4, 1.4), S(0.8, 0.9, 0.9)), hexc('8a5a3a'))]
            out += [box(M(r, T(0.3 * s, 3.2, 1.3), Rz(0.4 * s), S(0.12, 0.9, 0.12)), hexc('d8c8a0')) for s in (-1, 1)]
            if i == 1 and sx > 0: out.append(ball(M(r, T(0, 2.4, 1.9), S(0.3)), (1, 0.1, 0.1), 1.0))
    return out

# ---------- sets ----------
def sky_env(k, lights=()):
    """k=1 day, 0 night."""
    e = env_mix(NIGHT, WINTER_DAY, k)
    e.update(lights=list(lights) + (street_lights(-10) if k < 0.5 else []), shadow_center=(0, 2, 0), shadow_size=30)
    return e

def street(t, k=1.0, n=60):
    items = snowy_street(t, night=k < 0.5, with_party=False, z_road=-10)
    items += tree_pine(-9, -2, 1.0, lights=True, t=t, snow=True)
    if k < 0.6: items += stars(200, 200, t=t)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def yawn_k(sg, t0, t1):
    return 1 - ease(min(1, max(0, (sg - t0) / (t1 - t0))))

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    k = yawn_k(sg, 0.35, 0.75)
    items = street(t, k, 60) + sun(18, lerp(-8, 38, k), -90, 7)
    items += character(M(T(0, 0, 1.0), Ry(0.0)), folk(1), YAWN if 0.25 < sg < 0.8 else dict(mouth='flat', eyes='tired'), t)
    items += character(M(T(-3.0, 0, 0.0), Ry(0.4)), folk(2), dict(mouth='shock' if sg > 0.5 else 'flat', eyes='wide' if sg > 0.5 else 'open'), t)
    c = frame_cam([(0, 0, 1.0), (-3.0, 0, 0.0)], (0.15, 0.1, 1), fov=42, margin=1.45, height=6.6)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.35: ov.append(st('1 YAWN = NIGHT', t, d * 0.35, bg=(30, 30, 60), size=100))
    return dict(items=items, cam=c, env=sky_env(k), ov=ov, cap_y=1600)

def s_maths(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, others=lambda kk: dict(mouth='open', eyes='closed', hpitch=-0.2) if (kk + int(t * 2)) % 3 == 0 else dict(mouth='flat', eyes='tired'))
    c = cam_lerp(((7, 8.5, -9.5), (-1.5, 3.4, 1.0)), ((6.2, 8.2, -9.0), (-1.5, 3.4, 0.5)), sg, (56, 54))
    e = env(NIGHT, sun_col=(0.15, 0.18, 0.3), amb_sky=(0.36, 0.38, 0.52), amb_gnd=(0.16, 0.16, 0.24), lights=[((0, 9, 0), (0.7, 0.8, 1.0), 22), ((4, 7, -6), (0.7, 0.8, 1.0), 16)], shadow_center=(0, 2, 0), shadow_size=24)
    ov = [tag('MATHS')]
    if sg > 0.5: ov.append(st('EVERY. SINGLE. ONE.', t, d * 0.5, bg=(30, 30, 60), size=72))
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1600)

def s_gary(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(0, 0, -1.0), Ry(0.0)), GARY, dict(mouth='grin', eyes='happy', talk=0.6, rarm=(1.5, -0.3), rprop=fish_hand, larm=(1.4, 0.6)), t)
    c = frame_cam([(0, 0, -1.0)], (0.15, 0.15, 1), fov=40, margin=1.6, height=7.0)
    ov = [tag('UNCLE GARY'), tag('FISHING STORIES', 430, dark=True)]
    if sg > 0.35: ov.append(st('BANNED', t, d * 0.35, size=150))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_coffee(t, d, G):
    sg = t / d
    items = lounge(t)
    jit = lambda i: 0.12 * math.sin(t * 40 + i)
    items += character(M(T(-2.6 + jit(0), 0, -1.0), Ry(0.3)), MUM, dict(mouth='grin', eyes='wide', rarm=(1.5, -0.3), rprop=mug_hand), t)
    items += character(M(T(2.6 + jit(1), 0, -1.0), Ry(-0.3)), DAD, dict(mouth='grin', eyes='wide', larm=(1.5, 0.3), lprop=mug_hand), t)
    items += dog(M(T(0 + jit(2), 0, 1.5), Ry(0.0)), t, wag=2.0)
    for i in range(4): items += mug_hand(M(T(-1.6 + i * 1.05, -0.3, 3.4)))
    c = frame_cam([(-2.6, 0, -1.0), (2.6, 0, -1.0), (0, 0, 2.5)], (0.0, 0.18, 1), fov=42, margin=1.15, height=6.0)
    ov = [tag('BEFORE BREAKFAST'), tag('7 COFFEES EACH', 430, dark=True)]
    if sg > 0.55: ov.append(st('THE DOG: 4', t, d * 0.55, bg=(230, 160, 30), size=110))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 1.0, 80) + sun(18, 38, -90, 7)
    items += character(M(T(0, 0, 2.0), Ry(0.0)), ISLA, dict(mouth='flat', eyes='open'), t)
    for i, x in enumerate((-3.6, 3.6)):
        items += character(M(T(x, 0, 0.0), Ry(-0.3 * x / 3.6)), folk(10 + i), YAWN if (int(t * 1.5) + i) % 2 else dict(mouth='flat', eyes='tired'), t)
    c = frame_cam([(0, 0, 2.0), (-3.6, 0, 0), (3.6, 0, 0)], (0.0, 0.15, 1), fov=42, margin=1.2, height=6.0)
    ov = [tag('ISLA, 12')]
    if sg > 0.3: ov.append(st('YAWNS: 0', t, d * 0.3, bg=(30, 120, 200), size=110))
    if sg > 0.7: ov.append(tag('NOT EVEN IN MATHS', 430, dark=True))
    return dict(items=items, cam=c, env=sky_env(1.0), ov=ov, cap_y=1600)

def s_eve(t, d, G):
    sg = t / d
    items = street(t, 1.0, 80) + sun(18, 38, -90, 7)
    items += crowd(t, 12, 0, -2, spread=(9, 3), seed=7, dance=0.9, mood='grin', hats=lambda r: ('santa', hexc('d42a2a')) if r.random() < 0.5 else None)
    items += character(M(T(0, 0, 3.0), Ry(0.0)), ISLA, dict(mouth='smile', eyes='open'), t)
    c = frame_cam([(-4.5, 0, -2), (4.5, 0, -2), (0, 0, 3)], (0.0, 0.15, 1), fov=44, margin=1.0, height=6.5)
    ov = [tag("CHRISTMAS EVE")]
    if sg > 0.45: ov.append(st('TOO EXCITED TO YAWN', t, d * 0.45, bg=(230, 160, 30), size=70))
    return dict(items=items, cam=c, env=sky_env(1.0), ov=ov, cap_y=1600)

def s_nosanta(t, d, G):
    sg = t / d
    items = street(t, 1.0, 60) + sun(18, 38, -90, 7)
    a = t * 1.2
    items += sleigh(M(T(10 * math.cos(a), 24 + math.sin(t * 2), -32 + 6 * math.sin(a)), Ry(-a)), t)
    c = dict(eye=(0, 8, 20), target=(0, 18, -20), fov=46)
    ov = [tag('NO YAWNS = NO NIGHT')]
    if sg > 0.25: ov.append(st('NO NIGHT = NO SANTA', t, d * 0.25, size=80))
    if sg > 0.55: ov.append(tag('SANTA: LAP 40', 430, dark=True))
    return dict(items=items, cam=c, env=sky_env(1.0), ov=ov, cap_y=1600)

def s_try(t, d, G):
    sg = t / d
    if sg < 0.5:
        items = street(t, 1.0, 60) + sun(18, 38, -90, 7)
        items += character(M(T(0, 0, -1.0), Ry(0.0)), GARY, dict(mouth='grin', eyes='happy', talk=0.7, rarm=(1.5, -0.3), rprop=fish_hand, larm=(1.8, 0.8)), t)
        for i, x in enumerate((-3.4, 3.4)):
            items += character(M(T(x, 0, 2.2), Ry(math.pi + 0.4 * (1 if x < 0 else -1))), folk(20 + i), dict(mouth='grin', eyes='wide'), t)
        c = frame_cam([(0, 0, -1.0), (-3.4, 0, 2.2), (3.4, 0, 2.2)], (0.0, 0.2, 1), fov=42, margin=1.2, height=7.0)
        ov = [tag("GARY'S LONGEST FISH STORY")]
        if sg > 0.32: ov.append(st('NOTHING', t, d * 0.32, bg=(30, 30, 40), size=120))
    else:
        items = street(t, 1.0, 60) + sun(18, 38, -90, 7)
        items += character(M(T(0, 0, -1.0), Ry(0.0)), HALE, dict(mouth='open', eyes='open', talk=0.4, hpitch=0.25, rarm=(0.9, -0.5), rprop=book_hand), t)
        for i, x in enumerate((-3.4, 3.4)):
            items += character(M(T(x, 0, 2.2), Ry(math.pi + 0.4 * (1 if x < 0 else -1))), folk(22 + i), dict(mouth='grin', eyes='wide'), t)
        c = frame_cam([(0, 0, -1.0), (-3.4, 0, 2.2), (3.4, 0, 2.2)], (0.0, 0.2, 1), fov=42, margin=1.2, height=6.5)
        ov = [tag('THE WHOLE MATHS TEXTBOOK')]
        if sg > 0.85: ov.append(st('STILL NOTHING', t, d * 0.85, bg=(30, 30, 40), size=110))
    return dict(items=items, cam=c, env=sky_env(1.0), ov=ov, cap_y=1600)

def s_1159(t, d, G):
    sg = t / d
    items = street(t, 1.0, 60) + sun(18, 38, -90, 7)
    items += character(M(T(0, 0, 3.5), Ry(0.0)), ISLA, dict(mouth='flat', eyes='open' if sg < 0.6 else 'wide'), t)
    rng = random.Random(4)
    for i in range(7):
        x = -5.1 + i * 1.7; z = -1.5 + rng.uniform(-0.6, 0.6)
        look = sg > 0.55
        items += character(M(T(x, 0, z), Ry(math.atan2(0 - x, 3.5 - z) if look else rng.uniform(-0.3, 0.3))), folk(30 + i), dict(mouth='flat' if look else 'grin', eyes='open'), t)
    c = frame_cam([(-5.1, 0, -1.5), (5.1, 0, -1.5), (0, 0, 3.5)], (0.1, 0.2, 1), fov=44, margin=1.0, height=6.0)
    ov = [st('11:59 PM', t, 0.05, bg=(30, 30, 60), size=130, y=560, rot=0), tag('STILL SUNNY', 330)]
    if sg > 0.6: ov.append(tag('EVERYONE LOOKS AT ME', 700, dark=True))
    return dict(items=items, cam=c, env=sky_env(1.0), ov=ov, cap_y=1600)

def s_think(t, d, G):
    sg = t / d
    yawn = sg > 0.8
    items = street(t, 1.0, 60) + sun(18, 38, -90, 7)
    items += character(M(T(0, 0, 0), Ry(0.0)), ISLA, YAWN if yawn else dict(mouth='flat', eyes='tired', hpitch=0.15), t)
    c = dict(eye=(0.0, 4.6, 8.5), target=(0, 4.2, 0), fov=lerp(36, 30, ease(sg)))
    labs = [(0.3, "GARY'S FISH"), (0.42, 'LONG DIVISION'), (0.55, "DAD'S CAR INSURANCE")]
    ov = [tag('THINK BORING')]
    for i, (t0, l) in enumerate(labs):
        if sg > t0: ov.append(tag(l, 430 + i * 95, dark=True, size=48))
    if yawn: ov.append(st('FIRST YAWN EVER', t, d * 0.8, bg=(30, 30, 60), size=80))
    return dict(items=items, cam=c, env=sky_env(1.0), ov=ov, cap_y=1600)

def s_drop(t, d, G):
    sg = t / d
    k = yawn_k(sg, 0.0, 0.25)
    items = street(t, k, 40) + sun(18, lerp(-10, 38, k), -90, 7)
    land = ease(min(1, max(0, (sg - 0.45) / 0.4)))
    items += car(2, -4, hexc('3a6ab0'), rot=0.3)
    items += sleigh(M(T(lerp(-22, 1.5, land), lerp(19, 3.2, land), lerp(-24, -4, land)), Ry(math.pi / 2 - 0.4)), t)
    items += character(M(T(-3.5, 0, 0.0), Ry(0.5)), ISLA, dict(mouth='grin', eyes='happy', larm=(2.6, 0.5)), t)
    c = dict(eye=(0.0, 6.0, 20.0), target=(0, 5.5, -4), fov=50)
    ov = []
    if sg < 0.45: ov.append(st('DROPS LIKE A STONE', t, d * 0.05, bg=(30, 30, 60), size=72))
    if sg > 0.7: ov.append(st('SANTA HAS LANDED', t, d * 0.7, size=86))
    L = [((-2, 7, 4), (1.0, 0.8, 0.5), 24), ((4, 7, -2), (1.0, 0.8, 0.5), 20)]
    return dict(items=items, cam=c, env=sky_env(k, L), ov=ov, shake=0.3 if sg < 0.2 else 0.0, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = street(t, 0.0, 60)
    rng = random.Random(6)
    for i in range(5):
        x = -6 + i * 3.0
        items += character(M(T(x, 0, -1.0), Rz(0.0)), folk(40 + i), dict(mouth='open', eyes='closed', hroll=0.4, hpitch=0.3, lean=0.2), t)
    items += character(M(T(0, 0, 2.5), Ry(0.0)), ISLA, dict(YAWN) if (sg < 0.6) else dict(mouth='smile', eyes='tired'), t)
    c = frame_cam([(-3, 0, -1), (3, 0, -1), (0, 0, 2.5)], (0.0, 0.15, 1), fov=44, margin=1.05, height=6.0)
    ov = [tag('MY FIRST YAWN'), tag('LASTED TILL BOXING DAY', 430, dark=True)]
    if sg > 0.6: ov.append(st('WOULD YOU STAY AWAKE FOR SANTA?', t, d * 0.6, size=52))
    L = [((0, 7, 4), (1.0, 0.8, 0.5), 26), ((-5, 7, 0), (1.0, 0.8, 0.5), 18), ((5, 7, 0), (1.0, 0.8, 0.5), 18)]
    return dict(items=items, cam=c, env=sky_env(0.0, L), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, every time someone yawns, the sun goes down. [flat] For everyone.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.35, 'power_down', 0.6), (d * 0.4, 'pop', 0.4)]),
    dict(say="[n] Maths lessons happen in the dark. [flat] Every single one.", fn=s_maths, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] Uncle Gary is banned from telling fishing stories. [flat] Ten minute eclipse, minimum.", fn=s_gary, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.35, 'buzz', 0.6)]),
    dict(say="[n] Everyone drinks seven coffees before breakfast. [flat] The dog is on four.", fn=s_coffee, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Isla. [flat] I've never yawned. Not once. Not even in maths.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'thud', 0.5), (d * 0.7, 'pop', 0.4)]),
    dict(say="[drama] But one day, it's Christmas Eve. [up] And the whole town is too excited to yawn.", fn=s_eve, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'cheer', 0.6)]),
    dict(say="[n] No yawns means no night. [flat] No night means no Santa. [n] He's just circling. [flat] Forty laps so far.", fn=s_nosanta, music=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.25, 'sad_trombone', 0.4), (d * 0.55, 'whoosh', 0.4)]),
    dict(say="[n] Uncle Gary tells his longest fishing story. [flat] Nothing. [n] Mr Hale reads out the whole maths textbook. [flat] Still nothing.", fn=s_try, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.32, 'buzz', 0.5), (d * 0.5, 'whoosh', 0.4), (d * 0.85, 'buzz', 0.5)]),
    dict(say="[n] It's eleven fifty nine. [flat] The sun is still out. [n] Everyone looks at me.", fn=s_1159, music=0.4,
         sfx=lambda d, v: [(0.05, 'ding', 0.5), (d * 0.6, 'scratch', 0.4)]),
    dict(say="[n] I think about the most boring things I know. [n] Gary's fish. Long division. Dad's car insurance. [drama] And then, for the first time ever, I yawn.", fn=s_think, music=0.3,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.4), (d * 0.42, 'pop', 0.4), (d * 0.55, 'pop', 0.4), (d * 0.8, 'riser', 0.5)]),
    dict(say="[up] The sun drops like a stone. [n] Stars. Sleigh bells. [hype] Santa lands. [flat] On Dad's car.", fn=s_drop, music=1.2,
         sfx=lambda d, v: [(0.05, 'power_down', 0.7), (d * 0.45, 'ding', 0.5), (d * 0.68, 'boom', 0.6), (d * 0.7, 'cheer', 0.6), (d * 0.88, 'thud', 0.6)]),
    dict(say="[n] The whole town is asleep by midnight. [flat] My first yawn lasted till Boxing Day. [q] In this town, would you stay awake for Santa?", fn=s_end, music=0.9, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.6, 'pop', 0.5)]),
]
