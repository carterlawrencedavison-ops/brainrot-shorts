"""Short 46 — 'In this town, every word costs a pound'... Kofi has had three pounds since he was six. The whole town waits to hear how he spends them. ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, NAN, DAD, lounge, lounge_env
from v19 import pop

OUTFILE = 'Short 46 - Every Word Costs a Pound.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 460; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'two to one': '2/1', 'fifty quid': '£50', 'a thousand pounds': '£1,000', 'ten thousand': '£10,000', 'three pounds': '£3', 'Three pounds': '£3', 'a pound.': '£1.',
           'forty years.': '40 years.', 'six quid': '£6'}
HIGHLIGHT = ['pound.', '£1.', '£3.', '£3', 'word.', 'free.', 'counted.', 'love', 'you.', 'nan', 'kofi.', 'bankrupt', '£1,000', '£10,000', '£6', 'six', 'cries.']

KOFI = dict(skin=SKIN3, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('111111'), 'curly'), scale=0.8, seed=461)
MUMK = dict(MUM, skin=SKIN3, hair=(hexc('111111'), 'bun'), shirt=hexc('2e8b6a'), sleeve=hexc('2e8b6a'), seed=462)
MAYOR = dict(skin=SKIN, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'), tie=hexc('c8283a'), pants=hexc('2b2b33'), hair=(hexc('9a9a9a'), 'flat'),
             glasses=hexc('111111'), seed=463, head_extra=lambda hd: [box(M(hd, T(0, 1.55, 0), S(1.0, 0.7, 1.0)), hexc('151515')),
                                                                      box(M(hd, T(0, 1.22, 0), S(1.6, 0.08, 1.6)), hexc('151515'))])
STREAMER = dict(skin=SKIN, shirt=hexc('ff4fa0'), sleeve=hexc('ff4fa0'), pants=hexc('1a1a22'), hair=(hexc('3fd0ff'), 'spiky'), headphones=hexc('111111'), seed=464)
CRIER = dict(skin=SKIN2, shirt=hexc('7a1f2b'), sleeve=hexc('7a1f2b'), pants=hexc('2b2b33'), stripe=hexc('f5cd30'), hat=('cap', hexc('151515')), hair=(hexc('5c3317'), 'flat'), seed=465)
BRIDE = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, pants=WHITE, hair=(hexc('d9a441'), 'bun'), seed=466)
GROOM = dict(skin=SKIN2, shirt=hexc('22222a'), sleeve=hexc('22222a'), tie=hexc('c8283a'), pants=hexc('22222a'), hair=(hexc('111111'), 'flat'), seed=467)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']
GOLD = (1.0, 0.8, 0.15)

def folk(i):
    rng = random.Random(700 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('beanie', hexc(rng.choice(SHIRTS))) if i % 3 == 0 else None, seed=470 + i)

def town(t):
    return snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 100, 34)

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34)

def tag(txt, y=420, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def coins(t, x, y, z, yaw=0.0, t0=0.0, n=3, rate=0.18, scale=1.0):
    """gold coins popping out of a mouth at (x, y, z), arcing forwards and dropping."""
    out = []
    fx, fz = math.sin(yaw), math.cos(yaw)
    for i in range(n):
        age = t - t0 - i * rate
        if age < 0 or age > 1.4: continue
        dx = (1.6 * age) * scale; dy = (2.2 * age - 4.5 * age * age) * scale
        side = (i % 3 - 1) * 0.5 * age
        out.append(cyl(M(T(x + fx * dx + fz * side, y + dy, z + fz * dx - fx * side), Rx(math.pi / 2 + age * 6), S(0.45 * scale, 0.1 * scale, 0.45 * scale)), GOLD, 0.25))
    return out

def coin_pile(x, z, n=8, seed=1):
    rng = random.Random(seed)
    return [cyl(M(T(x + rng.uniform(-0.8, 0.8), 0.06 + 0.1 * (i // 4), z + rng.uniform(-0.6, 0.6)), S(0.45, 0.1, 0.45)), GOLD, 0.2) for i in range(n)]

def jar(m, fill=0.8):
    return [cyl(M(m, T(0, 0.9, 0), S(1.1, 1.8, 1.1)), (0.75, 0.9, 1.0), 0.15),
            cyl(M(m, T(0, 0.05 + 0.85 * fill, 0), S(1.0, 1.7 * fill, 1.0)), GOLD, 0.25),
            cyl(M(m, T(0, 1.9, 0), S(0.9, 0.2, 0.9)), hexc('c8283a'))]

def bell_hand(h):
    return [cyl(M(h, T(0, -0.4, 0.2), S(0.5, 0.7, 0.5)), GOLD, 0.2), box(M(h, T(0, 0.05, 0.2), S(0.15, 0.5, 0.15)), hexc('5b3d29'))]

def cheque_hand(h):
    return [box(M(h, T(0.0, 0.3, 0.6), S(3.4, 1.6, 0.08)), (0.97, 0.97, 0.92)), box(M(h, T(0.0, 0.3, 0.65), S(2.6, 0.25, 0.02)), hexc('2b6b3a'))]

def phone_hand(h):
    return [box(M(h, T(0, 0.2, 0.5), S(0.7, 1.2, 0.12)), (0.1, 0.1, 0.12)), box(M(h, T(0, 0.2, 0.57), S(0.6, 1.0, 0.02)), (0.4, 0.7, 1.0), 0.8)]

def ring_light(x, z):
    return [box(M(T(x, 2.5, z), S(0.15, 5, 0.15)), (0.2, 0.2, 0.22)), cyl(M(T(x, 5.4, z), Rx(math.pi / 2), S(1.8, 0.15, 1.8)), (1, 1, 1), 1.0)]

def stage(x, z):
    return [box(M(T(x, 0.6, z), S(5, 1.2, 3.5)), hexc('7a4e2c'), 0, 0.1), box(M(T(x, 1.23, z), S(5.1, 0.08, 3.6)), hexc('c8283a'))]

SQ_TREE = (-7.0, -4.0)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = town(t)
    items += character(M(T(0, 0, 1.5), Ry(0.15)), folk(1), dict(mouth='open' if (t * 5) % 1 < 0.5 else 'flat', eyes='open', larm=(0.6, 0.2), rarm=(1.2, -0.3)), t)
    for k in range(4):
        items += coins(t, 0.2, 4.4, 2.0, 0.15, t0=k * 0.45, n=1)
    items += coin_pile(0.6, 3.2, int(min(10, t * 3)), seed=2)
    items += character(M(T(-3.2, 0, 0.5), Ry(0.5)), folk(4), dict(mouth='flat', eyes='open'), t)
    items += character(M(T(3.4, 0, 0.2), Ry(-0.4)), folk(2), dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-3.2, 0, 0.5), (3.4, 0, 0.2), (0, 0, 1.5)], (0.05, 0.15, 1), fov=lerp(46, 40, ease(sg)), margin=1.1, height=5.6)
    ov = []
    if sg > 0.25: ov.append((ui.stamp('£1 PER WORD', bg=(230, 40, 40), size=96), 540, 400, 1.0, pop(t, d * 0.25)))
    if sg > 0.65: ov.append(tag('EVERY. WORD.', 560, dark=True))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

def s_gags(t, d, G):
    sg = t / d
    B0, B1, B2 = 0.27, 0.48, 0.66
    part = 0 if sg < B0 else (1 if sg < B1 else (2 if sg < B2 else 3))
    items = town(t)
    if part == 0:  # wedding
        k = (sg / B0)
        items += [box(M(T(0, 2.5, -3.0), S(0.4, 5, 0.4)), WHITE), box(M(T(0, 5.2, -3.0), S(5.0, 0.5, 0.5)), WHITE)]
        items += [ball(M(T(x, 5.6, -3.0), S(0.6)), hexc('ff9ab0'), 0.1) for x in (-2, -1, 0, 1, 2)]
        items += character(M(T(-1.3, 0, 0), Ry(0.9)), BRIDE, dict(mouth='open' if 0.2 < k < 0.35 else 'smile', eyes='happy'), t)
        items += character(M(T(1.3, 0, 0), Ry(-0.9)), GROOM, dict(mouth='open' if 0.45 < k < 0.6 else 'smile', eyes='happy'), t)
        if k > 0.2: items += coins(t, -1.0, 4.4, 0.3, 0.9, t0=0.2 * d * B0, n=2)
        if k > 0.45: items += coins(t, 1.0, 4.4, 0.3, -0.9, t0=0.45 * d * B0, n=2)
        c = frame_cam([(-1.3, 0, 0), (1.3, 0, 0)], (0, 0.15, 1), fov=42, margin=1.35, height=5.8)
        ov = [tag('WEDDINGS'), tag('"I DO." = £2', 560, dark=True)] if k > 0.5 else [tag('WEDDINGS')]
        cy = 1560
    elif part == 1:  # town crier bankrupt
        k = (sg - B0) / (B1 - B0)
        items += character(M(T(0, 0, 0.5), Ry(0.2)), CRIER, dict(mouth='open' if k < 0.5 else 'sad', eyes='wide' if k < 0.5 else 'tired',
                           rarm=(2.6, -0.2) if k < 0.5 else (0.3, -0.1), rprop=bell_hand, talk=1.0 if k < 0.5 else 0), t)
        if k < 0.5:
            for j in range(6): items += coins(t, 0.2, 4.6, 1.0, 0.2, t0=d * B0 + j * 0.25, n=1)
        c = frame_cam([(0, 0, 0.5)], (0.2, 0.15, 1), fov=42, margin=2.0, height=6.4)
        ov = [tag('THE TOWN CRIER')]
        if k > 0.5: ov.append((ui.stamp('BANKRUPT', bg=(30, 30, 40), size=100, rot=5), 540, 1380, 1.0, pop(t, d * (B0 + (B1 - B0) * 0.5))))
        cy = 1560
    elif part == 2:  # dad mimes the football results
        k = (sg - B1) / (B2 - B1)
        items = lounge(t, tree=True, fire=True)
        sw = math.sin(t * 7)
        items += character(M(T(0, 0, 0)), DADK, dict(mouth='flat', eyes='wide', larm=(0.9 + 0.7 * sw, 1.3), rarm=(0.9 - 0.7 * sw, 1.3),
                           lean=0.1 * sw, jump=0.15 * abs(sw)), t)
        c = frame_cam([(0, 0, 0)], (0.15, 0.12, 1), fov=42, margin=1.9, height=6.0)
        ov = [tag('DAD', 300), tag('FOOTBALL RESULTS (MIME)', 400, dark=True)]
        if k > 0.55: ov.append((ui.stamp('3-1', bg=(230, 40, 40), size=110, rot=-6), 860, 1100, 1.0, pop(t, d * (B1 + (B2 - B1) * 0.55))))
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1560)
    else:  # nan saving
        items = lounge(t, tree=True, fire=True)
        from v19 import SITC
        items += couch(0, -2, col=hexc('5a6b8c'))
        items += character(M(T(0, 0, -1.6)), NAN, dict(SITC, mouth='smile', eyes='happy', larm=(1.1, 0.3), rarm=(1.1, -0.3)), t)
        items += [box(M(T(3.0, 1.0, -1.2), S(1.8, 2.0, 1.8)), hexc('5b3d29'))]
        items += jar(M(T(3.0, 2.0, -1.2), S(0.9)), fill=0.55 + 0.35 * ((sg - B2) / (1 - B2)))
        c = frame_cam([(-0.3, 0, -1.6), (3.0, 0, -1.2)], (-0.15, 0.15, 1), fov=42, margin=1.2, height=5.0)
        ov = [tag("NAN'S SENTENCE FUND", 330)]
        if sg > B2 + 0.12: ov.append((ui.stamp('SAVING FOR 40 YEARS', bg=(30, 120, 70), size=74), 540, 1380, 1.0, pop(t, d * (B2 + 0.12))))
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1560)
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=cy)

def s_me(t, d, G):
    sg = t / d
    items = town(t)
    items += character(M(T(0, 0, 1.0), Ry(0.2)), KOFI, dict(mouth='flat', eyes='open', larm=(1.3, 0.1), lprop=lambda h: [cyl(M(h, T(0, -0.1, 0.45), Rx(math.pi / 2), S(0.5, 0.1, 0.5)), GOLD, 0.3)]), t)
    for i in range(3):
        items += character(M(T(-4 + i * 4, 0, -3.5), Ry(0.1 * (1 - i))), folk(i + 3), dict(mouth='flat', eyes='open', hyaw=0.3 * (1 - i)), t)
    c = frame_cam([(0, 0, 1.0)], (0.15, 0.12, 1), fov=lerp(42, 36, ease(sg)), margin=1.6, height=4.8)
    ov = [tag('KOFI, 11', 330)]
    if sg > 0.3: ov.append((ui.stamp('BALANCE: £3', bg=(30, 120, 70), size=90), 540, 480, 1.0, pop(t, d * 0.3)))
    if sg > 0.65: ov.append(tag('WORDS SPOKEN SINCE AGE 6: 0', 620, dark=True, size=50))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

def crowd_around(t, cx, cz, n=12, mood='open', seed=3, face=None, r0=5.0, talk=0.0, side=1):
    out = []
    rng = random.Random(seed)
    face = face or (cx, cz)
    for i in range(n):
        a = math.pi * (0.15 + 0.7 * i / max(1, n - 1)) + rng.uniform(-0.1, 0.1)
        r = r0 + (i % 3) * 2.2
        x = cx + math.cos(a) * r; z = cz + side * math.sin(a) * r
        yaw = math.atan2(face[0] - x, face[1] - z)
        out += character(M(T(x, 0, z), Ry(yaw)), folk(i), dict(mouth=mood, eyes='wide' if mood == 'open' else 'open', talk=talk), t + i)
    return out

def s_news(t, d, G):
    sg = t / d
    items = town(t)
    items += character(M(T(0, 0, 0)), KOFI, dict(mouth='flat', eyes='open'), t)
    items += crowd_around(t, 0, 0, 10, mood='open', r0=4.0, side=-1)
    c = frame_cam([(0, 0, 0), (-4, 0, -3), (4, 0, -3)], (0.1, 0.3, 1), fov=44, margin=1.05, height=5.6)
    ov = []
    if sg > 0.05: ov.append((ui.stamp('BREAKING NEWS', bg=(230, 40, 40), size=80), 540, 360, 1.0, pop(t, d * 0.05)))
    if sg > 0.4: ov.append(tag('KOFI SPENDS HIS £3', 500, dark=True))
    if sg > 0.6: ov.append(tag('CHRISTMAS DAY', 610))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

def s_mayor(t, d, G):
    sg = t / d
    items = town(t)
    shake = 0.25 * math.sin(t * 9) if sg > 0.55 else 0
    items += character(M(T(1.6, 0, 0.8), Ry(-0.7)), KOFI, dict(mouth='flat', eyes='open', hyaw=shake), t)
    items += character(M(T(-1.8, 0, 0.5), Ry(0.8)), MAYOR, dict(mouth='grin', eyes='happy', rarm=(1.5, -0.2), larm=(1.5, 0.2), rprop=cheque_hand, talk=0.6 if sg < 0.5 else 0), t)
    c = frame_cam([(1.6, 0, 0.8), (-1.8, 0, 0.5)], (0.1, 0.15, 1), fov=42, margin=1.2, height=5.8)
    ov = [tag('THE MAYOR', 330)]
    if sg > 0.15: ov.append((ui.stamp('£1,000', bg=(30, 120, 70), size=100), 540, 470, 1.0, pop(t, d * 0.15)))
    if sg > 0.3: ov.append(tag('"VOTE FOR ME"', 600, dark=True))
    if sg > 0.8: ov.append((ui.stamp('SHAKING YOUR HEAD: FREE', bg=(30, 30, 40), size=64), 540, 1450, 1.0, pop(t, d * 0.8)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1300 if sg > 0.8 else 1560)

def s_streamer(t, d, G):
    sg = t / d
    items = town(t) + ring_light(-4.2, -0.5)
    items += character(M(T(1.6, 0, 0.8), Ry(-0.7)), KOFI, dict(mouth='flat', eyes='open', larm=(0.9, 0.1) if sg > 0.55 else (0, 0), hpitch=0.1 if sg > 0.55 else 0), t)
    items += character(M(T(-1.8, 0, 0.5), Ry(0.8)), STREAMER, dict(mouth='grin', eyes='wide', rarm=(1.6, -0.2), larm=(0.6, 0.6), rprop=phone_hand, jump=0.2 * abs(math.sin(t * 7)), talk=0.8), t)
    c = frame_cam([(1.6, 0, 0.8), (-1.8, 0, 0.5)], (-0.1, 0.15, 1), fov=42, margin=1.2, height=5.8)
    ov = [tag('A FAMOUS STREAMER', 330)]
    if sg > 0.12: ov.append((ui.stamp('£10,000', bg=(30, 120, 70), size=100), 540, 470, 1.0, pop(t, d * 0.12)))
    if sg > 0.3: ov.append(tag('"LIKE AND SUBSCRIBE"', 600, dark=True))
    if sg > 0.55:
        n = min(3, int((sg - 0.55) / 0.1) + 1)
        ov.append((ui.stamp(f'{n} WORD' + ('S' if n > 1 else ''), bg=(230, 40, 40), size=80, rot=5), 540, 1450, 1.0, pop(t, d * (0.55 + 0.1 * (n - 1)))))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1300 if sg > 0.55 else 1560)

STAGE = (0.0, -1.0)
def s_day(t, d, G):
    sg = t / d
    items = town(t) + tree_pine(*SQ_TREE, 1.6, lights=True, t=t) + stage(*STAGE)
    items += character(M(T(STAGE[0], 1.25, STAGE[1])), KOFI, dict(mouth='flat', eyes='open'), t)
    nan_talk = sg > 0.5
    items += crowd_around(t, STAGE[0], STAGE[1] + 9.0, 9, mood='flat', r0=4.5, seed=5, face=STAGE, side=1)
    nx, nz = 2.6, 4.0
    items += character(M(T(nx, 0, nz), Ry(math.atan2(-nx, STAGE[1] - nz))), NAN, dict(mouth='open' if nan_talk else 'flat', eyes='open', talk=1.0 if nan_talk else 0,
                       rarm=(1.0, -0.5) if nan_talk else (0, 0)), t)
    if nan_talk: items += coins(t, nx - 0.4, 4.3, nz - 0.4, math.atan2(-nx, STAGE[1] - nz), t0=d * 0.52, n=3, rate=0.3)
    if sg < 0.5:
        c = frame_cam([(STAGE[0], 0, STAGE[1]), (-4, 0, 9), (4, 0, 9)], (0.15, 0.45, -1), fov=46, margin=1.0, height=6.5)
        ov = [tag('CHRISTMAS DAY', 330), (ui.stamp('THE WHOLE TOWN', bg=(230, 40, 40), size=80), 540, 470, 1.0, pop(t, 0.1))]
    else:
        c = frame_cam([(nx, 0, nz)], (0.25, 0.18, -1), fov=40, margin=1.7, height=4.8)
        ov = [tag('NAN SPENDS HER SENTENCE', 250), tag('"HURRY UP, LOVE"', 360, dark=True)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

DADK = dict(DAD, skin=SKIN3, hair=(hexc('111111'), 'flat'), seed=468)
def slip_hand(h):
    return [box(M(h, T(0, 0.1, 0.55), S(0.8, 1.1, 0.05)), (0.98, 0.98, 0.95))]

def s_bets(t, d, G):
    sg = t / d
    items = town(t) + shopfront(0, -3.5, hexc('2b6b3a'), hexc('f5cd30'), t)
    items += character(M(T(0.8, 0, 1.2), Ry(-0.25)), DADK, dict(mouth='grin' if sg > 0.6 else 'smile', eyes='happy' if sg > 0.6 else 'open',
                       rarm=(0.9, -0.25), rprop=slip_hand), t)
    c = frame_cam([(0.8, 0, 1.2)], (0.25, 0.14, 1), fov=42, margin=2.5, height=6.0)
    ov = [(ui.stamp('THE ODDS', bg=(30, 120, 70), size=84), 540, 300, 1.0, pop(t, 0.05))]
    if sg > 0.2: ov.append(tag('"PASS THE GRAVY"  2/1', 430, size=52))
    if sg > 0.35: ov.append(tag('"LIKE AND SUBSCRIBE"  5/1', 525, size=52))
    if sg > 0.55: ov.append(tag("DAD: £50 ON NOTHING AT ALL", 640, dark=True, size=52))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

MX, MZ = 3.0, 3.2
def s_mum(t, d, G):
    sg = t / d
    items = town(t) + tree_pine(*SQ_TREE, 1.6, lights=True, t=t) + stage(*STAGE)
    yaw_k = math.atan2(MX - STAGE[0], MZ - STAGE[1])
    speak = sg > 0.62
    items += character(M(T(STAGE[0], 1.25, STAGE[1]), Ry(yaw_k)), KOFI, dict(mouth='open' if speak and (t * 4) % 1 < 0.6 else ('smile' if speak else 'flat'), eyes='open'), t)
    if speak: items += coins(t, STAGE[0] + 0.3, 1.25 + 3.7, STAGE[1] + 0.4, yaw_k, t0=d * 0.64, n=3, rate=0.35, scale=0.8)
    items += character(M(T(MX, 0, MZ), Ry(math.atan2(STAGE[0] - MX, STAGE[1] - MZ))), MUMK, dict(mouth='shock' if speak else 'smile', eyes='wide' if speak else 'open',
                       larm=(1.6, 0.2) if speak else (0, 0), rarm=(1.6, -0.2) if speak else (0, 0)), t)
    if sg < 0.62:
        c = frame_cam([(MX, 0, MZ)], (-0.35, 0.45, -0.85), fov=40, margin=1.7, height=5.0)
        ov = [tag('MUM', 330)]
        if sg > 0.25: ov.append(tag('GAVE ME £3 WHEN I WAS 6', 470, dark=True))
    else:
        k = ease(min(1, (sg - 0.62) / 0.38))
        c = frame_cam([(STAGE[0], 1.25, STAGE[1])], (lerp(-0.3, -0.1, k), 0.12, 1), fov=lerp(40, 34, k), margin=1.7, height=4.6)
        ov = [(ui.stamp('-£3', bg=(230, 40, 40), size=110), 540, 400, 1.0, pop(t, d * 0.64))]
        if sg > 0.75: ov.append(tag('"I LOVE YOU."', 560, dark=True, size=64))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560, vig=0.3 if sg > 0.62 else 0)

def s_end(t, d, G):
    sg = t / d
    items = town(t) + tree_pine(-7.0, -7.0, 1.6, lights=True, t=t)
    hug = sg > 0.12
    k = ease(min(1, sg / 0.12))
    kx, mx = 0.9 - 0.25 * k, -1.2 + 0.25 * k
    items += character(M(T(kx, 0, 1.0), Ry(-0.35 * k)), KOFI, dict(mouth='smile', eyes='happy' if hug else 'open', larm=(1.2, 1.1) if hug else (0, 0)), t)
    talk_m = 0.2 < sg < 0.4
    items += character(M(T(mx, 0, 0.8), Ry(0.35 * k)), MUMK, dict(mouth='open' if talk_m and (t * 4) % 1 < 0.6 else 'smile', eyes='happy', tear=True,
                       rarm=(1.2, 1.1) if hug else (0, 0)), t)
    if talk_m: items += coins(t, mx + 0.3, 4.5, 1.2, 0.35, t0=d * 0.22, n=3, rate=0.3)
    items += crowd_around(t, 0, -2.0, 9, mood='grin' if sg > 0.45 else 'flat', r0=4.5, seed=7, side=-1, face=(0, 1.0))
    c = frame_cam([(kx, 0, 1.0), (mx, 0, 0.8)], (0.0, 0.15, 1), fov=lerp(40, 46, ease(sg)), margin=1.45, height=5.6)
    ov = []
    if 0.25 < sg: ov.append((ui.stamp('-£3', bg=(230, 40, 40), size=90, rot=6), 820, 300, 1.0, pop(t, d * 0.25)))
    if 0.45 < sg: ov.append(tag('BEST £6 EVER SPENT', 420, dark=True))
    if sg > 0.68: ov.append((ui.stamp('COMMENTS: FREE', bg=(30, 120, 70), size=84), 540, 1420, 1.0, pop(t, d * 0.68)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1640 if sg > 0.68 else 1560)

SHOTS = [
    dict(say="[drama] In this town, every word costs a pound. [flat] Every word.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(d * 0.25, 'cash', 0.7), (d * 0.65, 'boom', 0.5)]),
    dict(say="[n] Weddings take two seconds. [flat] I do. [n] The town crier went bankrupt in a week. [n] Dad reads the football results in mime. [n] Nan has been saving for forty years. [flat] For one sentence on Christmas Day.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(d * 0.15, 'cash', 0.5), (d * 0.27, 'whoosh', 0.4), (d * 0.4, 'sad_trombone', 0.5), (d * 0.48, 'whoosh', 0.4), (d * 0.66, 'whoosh', 0.4), (d * 0.8, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Kofi. [flat] I've got three pounds. [n] I haven't said a word since I was six.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'cash', 0.6), (d * 0.65, 'ding', 0.4)]),
    dict(say="[drama] But one day, the whole town finds out. [n] I'm spending my three pounds on Christmas Day. [up] Everyone wants to know what I'll say.", fn=s_news, music=1.0,
         sfx=lambda d, v: [(d * 0.05, 'boom', 0.6), (d * 0.4, 'notif', 0.5), (d * 0.6, 'riser', 0.5)]),
    dict(say="[n] The mayor offers me a thousand pounds to say, vote for me. [flat] I shake my head. [n] That's free.", fn=s_mayor, music=0.9,
         sfx=lambda d, v: [(d * 0.15, 'cash', 0.7), (d * 0.8, 'ding', 0.5)]),
    dict(say="[up] A famous streamer offers me ten thousand to say, like and subscribe. [flat] That's three words. [n] I know. I counted.", fn=s_streamer, music=1.0,
         sfx=lambda d, v: [(d * 0.12, 'cash', 0.8)] + [(d * (0.55 + 0.1 * i), 'pop', 0.5) for i in range(3)]),
    dict(say="[n] The town starts taking bets. [flat] Pass the gravy is two to one. [n] Dad's got fifty quid on, nothing at all.", fn=s_bets, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.2, 'pop', 0.4), (d * 0.35, 'pop', 0.4), (d * 0.55, 'cash', 0.6)]),
    dict(say="[n] Christmas Day. The whole town packs the square. [flat] Nan spends her sentence early. Just to say, hurry up, love.", fn=s_day, music=0.8,
         sfx=lambda d, v: [(0.1, 'cheer', 0.4), (d * 0.52, 'cash', 0.6)]),
    dict(say="[n] I look at Mum. [n] She gave me those three pounds when I was six. [whisper] So I say, [drama] I love you.", fn=s_mum, music=0.4, pad=0.6,
         sfx=lambda d, v: [(d * 0.64, 'cash', 0.6), (d * 0.64 + 0.35, 'cash', 0.6), (d * 0.64 + 0.7, 'cash', 0.6)]),
    dict(say="[n] Mum cries. [n] She says it back. [flat] Best six quid this town ever spent. [q] What would you say with three pounds? [flat] Comments are free.", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(d * 0.22, 'cash', 0.5), (d * 0.45, 'cheer', 0.6), (d * 0.68, 'ding', 0.5)]),
]
