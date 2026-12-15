"""Short 58 — 'In this town, when you hear gossip, your head spins all the way round.' The hairdresser's sounds like a helicopter; Nan's book club have never opened a book; the vicar wears a neck brace, just in case. Ruby's head has never spun: gossip is boring. At the Christmas market someone whispers the biggest gossip in history; every head spins so fast the town lifts off (book club over the church, vicar's neck brace holding on). The gossip: 'Ruby fancies the new boy.' Her head spins for the first time, 360. The town lands; the new boy's head isn't spinning: he started it. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, NAN
from v19 import pop, SITC
from v17 import classroom, class_env, kids

OUTFILE = 'Short 58 - Gossip Makes Your Head Spin.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 580; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Three hundred and sixty degrees.': '360 degrees.', 'nineteen ninety.': '1990.'}
HIGHLIGHT = ['gossip,', 'gossip', 'spins', 'spin', 'ruby.', 'helicopter.', 'brace.', 'boring.', 'history.', 'off', 'boy.', 'it.', 'first', 'round.']

RUBY = dict(skin=SKIN2, shirt=hexc('2bb5a5'), sleeve=hexc('2bb5a5'), pants=hexc('2b2f3a'), hair=(hexc('6a2a1a'), 'long'), hat=('beanie', hexc('f0b429')), scale=0.85, seed=581)
BOY = dict(skin=SKIN, shirt=hexc('3a4fa0'), sleeve=hexc('3a4fa0'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), scale=0.87, seed=582)
MAYOR = dict(skin=SKIN3, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'), tie=hexc('c8283a'), pants=hexc('2b2b33'), hair=(hexc('111111'), 'flat'), seed=584)
VICAR = dict(skin=SKIN, shirt=hexc('16161a'), sleeve=hexc('16161a'), pants=hexc('16161a'), hair=(hexc('6a6a6a'), 'flat'), glasses=hexc('222222'), seed=583,
             head_extra=None)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i):
    rng = random.Random(800 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('beanie', hexc(rng.choice(['c8283a', '2e8b3a', 'f2c94c']))) if i % 3 == 0 else None, seed=810 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

def spin(t, speed=2.5, ph=0.0):
    return t * speed * 2 * math.pi + ph

def collar(m):
    return [cyl(M(m, T(0, 4.15, 0), S(2.3, 0.75, 2.3)), hexc('f0f0f0'))]

def vicar(root, t, pose):
    return character(root, VICAR, pose, t) + [box(M(root, T(0, 3.7, 0.52), S(0.4, 0.3, 0.05)), WHITE, 0.1, 0)] + collar(root)

# ---------- sets ----------
def day_env(lights=()):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30, lights=list(lights))

def square(t, n=60):
    items = ground(hexc('eef2f8'))
    items += shopfront(-11, -10, hexc('8c5a4a'), hexc('c8283a'), t) + shopfront(0, -11, hexc('6b7a8f'), hexc('f2c94c'), t) + shopfront(11, -10, hexc('a3866a'), hexc('2e8b3a'), t)
    items += tree_pine(-15, -4, 1.0, lights=True, t=t, snow=True)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def stall(x, z, col):
    out = [box(M(T(x, 1.6, z), S(5.0, 3.2, 2.4)), hexc('8a5a3a'), 0, 0.15),
           box(M(T(x, 5.6, z - 0.4), Rx(-0.25), S(5.6, 0.3, 3.4)), col, 0, 0.1)]
    for sx in (-2.3, 2.3): out.append(box(M(T(x + sx, 4.2, z - 1.0), S(0.25, 3.0, 0.25)), hexc('5a3a2a')))
    for i in range(6): out.append(ball(M(T(x - 2.4 + i * 0.95, 4.6, z + 0.9), S(0.3)), [(1, .3, .3), (1, .85, .2), (.3, .6, 1)][i % 3], 1.0))
    return out

def market(t, n=60):
    items = ground(hexc('eef2f8'))
    items += stall(-7, -6, hexc('c8283a')) + stall(0, -8, WHITE) + stall(7, -6, hexc('2e8b3a'))
    items += tree_pine(0, -16, 1.8, lights=True, t=t, snow=True)
    items += building(-18, -22, 14, 12, 10, hexc('8c5a4a'), seed=3) + building(18, -22, 14, 10, 10, hexc('6b7a8f'), seed=4)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def church(x, z):
    out = [box(M(T(x, 5, z), S(10, 10, 14)), hexc('a8a49a'), 0, 0.2),
           box(M(T(x, 12, z + 4), S(4, 14, 4)), hexc('9a968c'), 0, 0.2),
           box(M(T(x, 21, z + 4), Ry(math.pi / 4), S(2.8, 4, 2.8)), hexc('5a5a62'), 0, 0.2),
           box(M(T(x, 15, z + 6.05), S(1.6, 1.6, 0.1)), hexc('f2c94c'), 0.4, 0)]
    return out

def salon():
    items = room(floor=hexc('e8e0e8'), wall=hexc('f0a0c0'), wall2=hexc('e890b4'), w=26, d=20, h=11)
    for i, x in enumerate((-6, 0, 6)):
        items += [box(M(T(x, 5.5, -9.6), S(3.6, 4.4, 0.1)), (0.75, 0.85, 0.95), 0.4, 0.02)]
    return items

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = square(t, 80)
    items += character(M(T(0, 0, 1.0), Ry(0.0)), folk(1), dict(mouth='shock', eyes='wide', hyaw=spin(t, 2.2) if sg > 0.3 else 0.0, larm=(0.6, 0.4), rarm=(0.6, -0.4)), t)
    items += character(M(T(-2.6, 0, 0.2), Ry(0.5)), folk(4), dict(mouth='open', eyes='happy', talk=0.6, rarm=(1.8, -0.3)), t)
    c = frame_cam([(0, 0, 1.0), (-2.6, 0, 0.2)], (0.1, 0.15, 1), fov=40, margin=1.5, height=6.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.3: ov.append(st('GOSSIP = HEAD SPIN', t, d * 0.3, size=86))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_salon(t, d, G):
    items = salon()
    for i, x in enumerate((-4, 0, 4)):
        items += [box(M(T(x, 1.0, -4.0), S(2.4, 2.0, 2.2)), hexc('2b2b33'), 0, 0.2)]
        items += character(M(T(x, 1.2, -4.0), Ry(0.0)), folk(10 + i), dict(SITC, mouth='open', eyes='wide', hyaw=spin(t, 3.0, i)), t)
        items += character(M(T(x + 1.4, 0, -6.2), Ry(-0.3)), folk(20 + i), dict(mouth='grin', eyes='happy', talk=0.6, hyaw=spin(t, 2.4, i + 1), rarm=(1.6, -0.2)), t)
    c = frame_cam([(-4, 0, -4), (4, 0, -4), (0, 0, -6.2)], (0.0, 0.2, 1), fov=44, margin=1.1, height=6.0)
    ov = [tag("THE HAIRDRESSER'S")]
    if t / d > 0.4: ov.append(st('HELICOPTER NOISES', t, d * 0.4, bg=(230, 160, 30), size=80))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def bookclub(t, spinning=True, lift=0.0):
    items = []
    seats = [(-3.0, -1.0, 0.6), (-1.0, -2.6, 0.2), (1.0, -2.6, -0.2), (3.0, -1.0, -0.6)]
    items.append(box(M(T(0, 1.2 + lift, 0.6), S(5.0, 0.3, 2.6)), hexc('6b4a33')))
    for i, (x, z, yaw) in enumerate(seats):
        stl = NAN if i == 1 else dict(folk(30 + i), hair=(hexc('d9d9d9'), 'curly'), glasses=hexc('8a6a2a'), scale=0.92)
        items += character(M(T(x, lift, z), Ry(yaw)), stl, dict(SITC, mouth='open' if spinning else 'smile', eyes='wide' if spinning else 'happy',
                           hyaw=spin(t, 2.6, i) if spinning else 0.0, larm=(1.0, 0.2), rarm=(1.0, -0.2)), t)
    items += [box(M(T(-0.8 + i * 0.8, 1.5 + lift, 0.9), Ry(0.2 * i), S(0.6, 0.15, 0.8)), hexc(['c8283a', '1e4fa0', 'f2c94c'][i]), 0, 0.05) for i in range(3)]
    return items

def s_book(t, d, G):
    sg = t / d
    items = lounge(t) + bookclub(t)
    c = frame_cam([(-3, 0, -1), (3, 0, -1), (0, 0, -2.6)], (0.0, 0.3, 1), fov=42, margin=1.2, height=5.0)
    ov = [tag("NAN'S BOOK CLUB")]
    if sg > 0.5: ov.append(st('BOOKS OPENED: 0', t, d * 0.5, bg=(30, 30, 40), size=90))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_vicar(t, d, G):
    sg = t / d
    items = square(t, 60) + church(0, -14)
    items += vicar(M(T(0, 0, 1.0), Ry(0.0)), t, dict(mouth='flat', eyes='open', larm=(0.9, 0.3), rarm=(0.9, -0.3)))
    c = frame_cam([(0, 0, 1.0)], (0.0, 0.15, 1), fov=lerp(40, 34, ease(sg)), margin=1.8, height=5.4)
    ov = [tag('THE VICAR')]
    if sg > 0.45: ov.append(st('JUST IN CASE', t, d * 0.45, bg=(30, 30, 40), size=100))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = market(t, 80)
    items += character(M(T(0, 0, 2.0), Ry(0.0)), RUBY, dict(mouth='flat', eyes='tired'), t)
    for i, (x, z) in enumerate(((-4.0, -1.0), (4.0, -1.0), (-2.2, -3.0), (2.4, -3.2))):
        items += character(M(T(x, 0, z), Ry(-0.3 * x / 4)), folk(40 + i), dict(mouth='open', eyes='wide', hyaw=spin(t, 2.6, i), talk=0.5), t)
    c = frame_cam([(0, 0, 2.0), (-4, 0, -1), (4, 0, -1)], (0.0, 0.15, 1), fov=42, margin=1.15, height=6.0)
    ov = [tag('RUBY, 13')]
    if sg > 0.3: ov.append(st('HEAD SPINS: 0', t, d * 0.3, bg=(30, 120, 200), size=96))
    if sg > 0.65: ov.append(tag('GOSSIP IS BORING', 430, dark=True))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_whisper(t, d, G):
    sg = t / d
    items = market(t, 80)
    items += character(M(T(-1.2, 0, 1.0), Ry(0.6)), folk(50), dict(mouth='open', eyes='look', hyaw=0.4, talk=0.3, rarm=(1.9, 0.6)), t)
    items += character(M(T(1.2, 0, 1.0), Ry(-0.6)), folk(51), dict(mouth='shock' if sg > 0.55 else 'flat', eyes='wide' if sg > 0.55 else 'open',
                        hyaw=spin(t - d * 0.55, 3.0) if sg > 0.55 else 0.0), t)
    c = frame_cam([(-1.2, 0, 1.0), (1.2, 0, 1.0)], (0.0, 0.12, 1), fov=lerp(40, 32, ease(sg)), margin=1.5, height=5.6)
    ov = [tag('THE CHRISTMAS MARKET')]
    if sg > 0.55: ov.append(st('BIGGEST GOSSIP IN HISTORY', t, d * 0.55, size=60))
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=0.3 * max(0, 1 - abs(sg - 0.55) / 0.05), cap_y=1600)

def town_spin(t, k, n=9, seed=0):
    items = []
    rng = random.Random(seed)
    for i in range(n):
        x = -9 + i * 2.2 + rng.uniform(-0.5, 0.5); z = rng.uniform(-3, 1)
        h = k * (1.5 + 3 * rng.random()) + 0.3 * math.sin(t * 4 + i) * k
        items += character(M(T(x, h, z), Ry(rng.uniform(-0.3, 0.3))), folk(60 + i),
                           dict(mouth='shock', eyes='wide', hyaw=spin(t, 3.5, i), larm=(2.6, 0.5), rarm=(2.6, -0.5)), t)
    return items

def s_lift(t, d, G):
    sg = t / d
    k = ease(min(1, max(0, (sg - 0.35) / 0.6)))
    items = market(t, 80) + town_spin(t, k * 2.0, 9, 3)
    items += character(M(T(0, 0, 4.0), Ry(0.0)), RUBY, dict(mouth='flat', eyes='open', hpitch=-0.3 * k), t)
    c = frame_cam([(-9, 0, 0), (9, 0, 0), (0, 0, 4)], (0.0, 0.1, 1), fov=46, margin=1.05, height=8 + 6 * k, lift=2 * k)
    ov = [tag('EVERY HEAD IN TOWN')]
    if sg > 0.4: ov.append(st('LIFT OFF', t, d * 0.4, bg=(230, 160, 30), size=110))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.3 * k, cap_y=1600)

def s_church(t, d, G):
    sg = t / d
    items = ground(hexc('eef2f8')) + church(0, -10) + snow(t, (0, 0, 0), 60, 30)
    if sg < 0.5:
        items += bookclub(t, True, 24 + math.sin(t * 2) * 0.6)
        c = dict(eye=(0, 18, 22), target=(0, 20, -2), fov=46)
        ov = [tag('BOOK CLUB'), tag('ALTITUDE: CHURCH', 430, dark=True)]
    else:
        items += vicar(M(T(3, 22 + math.sin(t * 2) * 0.5, 0), Ry(-0.2)), t, dict(mouth='shock', eyes='wide', larm=(2.6, 0.5), rarm=(2.6, -0.5)))
        items += [box(M(T(4.2, 22.4, -6), S(0.4, 0.4, 0.4)), (0.4, 0.4, 0.4))]
        c = dict(eye=(1.0, 24, 18), target=(3, 24, 0), fov=36)
        ov = [tag('THE VICAR')]
        ov.append(st('NECK BRACE: HOLDING', t, d * 0.5, bg=(30, 160, 80), size=72))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_hear(t, d, G):
    sg = t / d
    items = market(t, 60) + town_spin(t, 2.0, 9, 3)
    items += character(M(T(0, 0, 4.0), Ry(0.0)), RUBY, dict(mouth='shock' if sg > 0.6 else 'flat', eyes='wide' if sg > 0.6 else 'tired', hpitch=-0.15), t)
    c = frame_cam([(0, 0, 4.0)], (0.0, 0.05, 1), fov=lerp(40, 30, ease(sg)), margin=1.6, height=5.0)
    ov = [tag("WHAT'S THE GOSSIP?")]
    if sg > 0.62: ov.append(st('"RUBY FANCIES THE NEW BOY"', t, d * 0.62, size=56))
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=0.35 * max(0, 1 - abs(sg - 0.62) / 0.05), cap_y=1600)

def s_spin(t, d, G):
    sg = t / d
    k = ease(min(1, sg / 0.6))
    items = market(t, 60)
    items += character(M(T(0, 2.5 * k, 2.0), Ry(0.0)), RUBY, dict(mouth='shock', eyes='wide', hyaw=spin(t, 3.2), larm=(1.5, 1.0), rarm=(1.5, -1.0)), t)
    c = frame_cam([(0, 2.5 * k, 2.0)], (0.0, 0.0, 1), fov=40, margin=1.7, height=5.0)
    ov = [tag('FIRST TIME EVER')]
    if sg > 0.45: ov.append(st('360°', t, d * 0.45, bg=(230, 40, 40), size=160))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.25, cap_y=1600)

def s_land(t, d, G):
    sg = t / d
    k = ease(min(1, sg / 0.25))
    items = market(t, 60)
    rng = random.Random(9)
    for i in range(7):
        x = -7 + i * 2.3; z = -2.5 + rng.uniform(-0.6, 0.6)
        items += character(M(T(x, 3.0 * (1 - k), z), Ry(math.atan2(-x, 4 - z) * 0.6)), folk(60 + i), dict(mouth='open', eyes='wide'), t)
    items += character(M(T(-1.3, 0, 3.0), Ry(0.6)), RUBY, dict(mouth='flat' if sg < 0.5 else ('shock' if sg < 0.85 else 'smile'), eyes='open' if sg < 0.5 else ('wide' if sg < 0.85 else 'happy'), hyaw=0.3), t)
    if sg > 0.12:
        bx = lerp(4.5, 1.4, ease(min(1, (sg - 0.12) / 0.18)))
        items += character(M(T(bx, 0, 3.2), Ry(-0.7)), BOY, dict(mouth='smile' if sg > 0.55 else 'flat', eyes='happy' if sg > 0.55 else 'open',
                           walk=0.8 if sg < 0.3 else 0.0, larm=(0.3, 0.2)), t)
    c = frame_cam([(-1.3, 0, 3.0), (1.4, 0, 3.2)], (0.0, 0.12, 1), fov=40, margin=1.45, height=5.4)
    ov = [tag('THE NEW BOY') if sg > 0.12 else tag('EVERYONE LANDS')]
    if sg > 0.36: ov.append(tag("HIS HEAD ISN'T SPINNING", 430, dark=True, size=50))
    if 0.58 < sg < 0.86: ov.append(st('HE STARTED IT', t, d * 0.58, bg=(230, 40, 40), size=100))
    if sg > 0.86: ov.append(st('IT WORKED', t, d * 0.86, bg=(30, 160, 80), size=100))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = market(t, 80)
    items += character(M(T(-1.3, 0, 3.0), Ry(0.6)), RUBY, dict(mouth='smile', eyes='happy', hyaw=0.3), t)
    items += character(M(T(1.4, 0, 3.2), Ry(-0.7)), BOY, dict(mouth='grin', eyes='happy'), t)
    for i, x in enumerate((-6, -3.5, 3.5, 6)):
        items += character(M(T(x, 0, -1.0), Ry(-0.2 * x / 4)), folk(70 + i), dict(mouth='open', eyes='wide', hyaw=spin(t, 2.8, i)), t)
    c = frame_cam([(-1.3, 0, 3.0), (1.4, 0, 3.2)], (0.0, 0.15, 1), fov=lerp(42, 38, ease(sg)), margin=1.35, height=5.6)
    ov = [st('WHAT WOULD MAKE YOUR HEAD SPIN?', t, d * 0.15, size=54)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_school(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, leo=dict(hyaw=spin(t, 2.8)), others=lambda k: dict(mouth='open', eyes='wide', hyaw=spin(t, 2.8, k)))
    c = cam_lerp(((7, 8.5, -9.5), (-1.5, 3.4, 1.0)), ((6.2, 8.2, -9.0), (-1.5, 3.4, 0.5)), sg, (56, 54))
    ov = [tag('SCHOOL')]
    if sg > 0.45: ov.append(st('NO NOTES. TOO DANGEROUS.', t, d * 0.45, size=62))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1600)

def s_tree(t, d, G):
    sg = t / d
    tilt = 0.15 + 0.25 * ease(sg)
    items = market(t, 60)
    m = M(T(0, 0, -16), Rz(tilt))
    items += [box(M(m, T(0, 2.0, 0), S(1.2, 4, 1.2)), hexc('5a3a2a'))]
    for i in range(4):
        items.append(box(M(m, T(0, 5 + i * 3.0, 0), Ry(0.4 * i), S(9 - i * 2, 3.2, 9 - i * 2)), hexc('2e6b3a'), 0, 0.3))
    items += character(M(m, T(1.2, 10.5, 2.5), Rz(-1.2)), MAYOR, dict(mouth='shock', eyes='wide', hyaw=spin(t, 3.0), larm=(2.6, 0.6), rarm=(2.6, 0.2)), t)
    c = dict(eye=(0, 9, 12), target=(1.0, 10.5, -14), fov=40)
    ov = [tag('THE MAYOR')]
    if sg > 0.5: ov.append(st('THE TREE IS NOT HOLDING ON', t, d * 0.5, size=58))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.2, cap_y=1600)

def s_watch(t, d, G):
    sg = t / d
    k = 1.0
    items = market(t, 60)
    items += character(M(T(0, 2.5, 2.0), Ry(0.0)), RUBY, dict(mouth='shock', eyes='wide', hyaw=spin(t, 3.2), larm=(2.6, 0.5), rarm=(2.6, -0.5)), t)
    for i, x in enumerate((-7, -4.5, 4.5, 7)):
        items += character(M(T(x, 3.5 + 0.4 * math.sin(t * 3 + i), -1.0), Ry(-0.3 * x / 4)), folk(80 + i), dict(mouth='open', eyes='wide', larm=(1.0, 0.4), rarm=(1.0, -0.4)), t)
    c = frame_cam([(0, 2.5, 2.0), (-7, 3.5, -1), (7, 3.5, -1)], (0.0, 0.05, 1), fov=42, margin=1.1, height=6.0)
    ov = [tag('THE TOWN STOPS SPINNING')]
    if sg > 0.5: ov.append(st('TO WATCH ME', t, d * 0.5, bg=(30, 30, 40), size=100))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, when you hear gossip, your head spins all the way round.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.3, 'whoosh', 0.6), (d * 0.32, 'pop', 0.5)]),
    dict(say="[n] The hairdresser's sounds like a helicopter. [flat] Nobody's had a straight fringe since nineteen ninety.", fn=s_salon, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'whoosh', 0.5)]),
    dict(say="[n] At school, nobody passes notes. [flat] Too dangerous.", fn=s_school, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'buzz', 0.4)]),
    dict(say="[n] Nan's book club have never finished a book. [flat] They've never opened one.", fn=s_book, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] The vicar wears a neck brace. [flat] Just in case.", fn=s_vicar, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Ruby. [flat] My head has never spun. Not once. [n] Gossip is just boring.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'thud', 0.5), (d * 0.65, 'pop', 0.4)]),
    dict(say="[drama] But one day, at the Christmas market, someone whispers the biggest gossip in history.", fn=s_whisper, music=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'boom', 0.7)]),
    dict(say="[n] Every head in town starts spinning. [up] So fast, they lift off the ground.", fn=s_lift, music=1.1,
         sfx=lambda d, v: [(0.05, 'riser', 0.5), (d * 0.4, 'whoosh', 0.7), (d * 0.42, 'cheer', 0.4)]),
    dict(say="[n] Nan's book club are over the church. [flat] The vicar's neck brace is holding on.", fn=s_church, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'whoosh', 0.5), (d * 0.55, 'ding', 0.4)]),
    dict(say="[n] The mayor is holding on to the Christmas tree. [flat] The Christmas tree is not holding on.", fn=s_tree, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'thud', 0.6)]),
    dict(say="[q] What's the gossip? [flat] I don't care. [n] Then I hear it. [drama] Ruby fancies the new boy.", fn=s_hear, music=0.4,
         sfx=lambda d, v: [(d * 0.62, 'boom', 0.8), (d * 0.64, 'scratch', 0.5)]),
    dict(say="[n] My head spins for the first time. [up] Right round. Three hundred and sixty degrees.", fn=s_spin, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.7), (d * 0.45, 'boom', 0.6), (d * 0.5, 'whoosh', 0.6)]),
    dict(say="[n] The whole town stops spinning. [flat] Just to watch me spin.", fn=s_watch, music=0.9,
         sfx=lambda d, v: [(0.05, 'scratch', 0.5), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] Everyone lands. [n] The new boy walks over. [flat] His head isn't spinning. [drama] Because he's the one who started it. [n] He just wanted me to notice him. [flat] It worked.", fn=s_land, music=0.8,
         sfx=lambda d, v: [(0.05, 'thud', 0.8), (d * 0.55, 'scratch', 0.4), (d * 0.75, 'boom', 0.6)]),
    dict(say="[q] In this town, what would make your head spin?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.15, 'pop', 0.5)]),
]
