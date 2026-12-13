"""Short 47 — 'In this town, if you laugh, you float'... Bea has never laughed, so she's the town anchor. Uncle Gary finds the funniest joke in the world and the whole town floats off. ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, dog, lounge, lounge_env
from v21 import GARY, GRANDAD
from v19 import pop
from v8 import chair

OUTFILE = 'Short 47 - Laugh And You Float.mp4'
HOOK = None
MUSIC = 'party'; BPM = 112; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 470; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen ninety two': '1992', 'eleven minutes': '11 minutes'}
HIGHLIGHT = ['laugh,', 'laugh.', 'laughs.', 'float.', 'float', 'up.', 'bea.', 'anchor.', 'dog.', 'airport.', 'explain', 'it.', 'down.', 'seatbelt.', 'never', 'boring']

BEA = dict(skin=SKIN, shirt=hexc('3a8fb0'), sleeve=hexc('3a8fb0'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('c0501a'), 'long'), scale=0.8, seed=471)
MAYOR = dict(skin=SKIN2, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'), tie=hexc('e0a030'), pants=hexc('2b2b33'), hair=(hexc('9a9a9a'), 'flat'), glasses=hexc('111111'), seed=472)
CHESTNUT = dict(skin=SKIN3, shirt=hexc('8a4a2a'), sleeve=hexc('8a4a2a'), pants=hexc('3a3f4a'), hat=('beanie', hexc('2e8b3a')), hair=(hexc('111111'), 'flat'), seed=473)
MUMB = dict(MUM, hair=(hexc('c0501a'), 'bun'), seed=474)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']
CAST = [MUMB, MAYOR, CHESTNUT, GARY]

def folk(i):
    rng = random.Random(800 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('beanie', hexc(rng.choice(SHIRTS))) if i % 3 == 0 else None, seed=810 + i)

def town(t):
    return snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 90, 34)

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34)

def tag(txt, y=420, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def seg(a, b, col=(0.95, 0.95, 0.95), w=0.07):
    a = np.array(a, float); b = np.array(b, float); v = b - a
    L = float(np.linalg.norm(v)) + 1e-6
    yaw = math.atan2(v[0], v[2]); pitch = -math.atan2(v[1], math.hypot(v[0], v[2]))
    mid = (a + b) / 2
    return box(M(T(*mid), Ry(yaw), Rx(pitch), S(w, w, L)), col, 0, 0.0)

def cloud(x, y, z, s=1.0):
    return [ball(M(T(x + dx * s, y + dy * s, z), S(r * s)), (0.98, 0.98, 1.0), 0.15) for dx, dy, r in ((0, 0, 3.0), (2.4, -0.4, 2.2), (-2.4, -0.5, 2.3), (1.0, 1.2, 2.0))]

def floater(t, x, y, z, st, yaw=0.0, mood='laugh', i=0, extra=None):
    b = 0.25 * math.sin(t * 2.2 + i)
    if mood == 'laugh':
        p = dict(mouth='grin', eyes='happy', larm=(2.5 + 0.3 * math.sin(t * 9 + i), 0.5), rarm=(2.5 + 0.3 * math.sin(t * 9 + i + 1), -0.5),
                 lleg=0.35, rleg=-0.25, hroll=0.12 * math.sin(t * 8 + i), hpitch=-0.15)
    else:  # bored
        p = dict(mouth='flat', eyes='tired', larm=(0.3, 0.2), rarm=(0.3, -0.2), lleg=0.1, rleg=-0.1)
    p.update(extra or {})
    return character(M(T(x, y + b, z), Ry(yaw), Rz(0.08 * math.sin(t * 1.7 + i))), st, p, t)

def ankle(x, y, z, st):
    return (x + 0.5 * st.get('scale', 1.0), y + 0.1, z)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = town(t)
    up = max(0.0, t - 0.5) ** 1.6 * 1.6
    items += floater(t, 0, up, 0.5, folk(2), 0.1)
    for i, (x, z) in enumerate(((-3.2, 2.5), (3.4, 2.2))):
        items += character(M(T(x, 0, z), Ry(-0.4 * (1 if x > 0 else -1))), folk(i + 4), dict(mouth='flat', eyes='open', hpitch=-0.15 - 0.5 * ease(sg), hyaw=-0.3 * x / 3), t)
    k = ease(sg)
    c = dict(eye=(0.5, 3.5 + 1.5 * k, 21), target=(0, 3.5 + up * 0.75, 0.5), fov=46)
    ov = []
    if sg > 0.25: ov.append((ui.stamp('LAUGH = FLOAT', bg=(230, 40, 40), size=96), 540, 1380, 1.0, pop(t, d * 0.25)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def comedy_club(t):
    items = room(floor=hexc('3a2a2a'), wall=hexc('2a1a3a'), wall2=hexc('22142e'), w=26, d=20, h=13)
    items += [box(M(T(0, 0.5, -6), S(10, 1.0, 5)), hexc('5b3d29'), 0, 0.1)]
    for x in range(-12, 13, 2): items.append(box(M(T(x, 11.6, 0), S(0.08, 0.08, 20)), (0.85, 0.85, 0.85)))
    for z in range(-10, 11, 2): items.append(box(M(T(0, 11.6, z), S(26, 0.08, 0.08)), (0.85, 0.85, 0.85)))
    return items

def mic_hand(h):
    return [cyl(M(h, T(0, 0.3, 0.3), S(0.18, 0.9, 0.18)), (0.15, 0.15, 0.17)), ball(M(h, T(0, 0.85, 0.3), S(0.42)), (0.35, 0.35, 0.38))]

def s_gags(t, d, G):
    sg = t / d
    B0, B1 = 0.3, 0.56
    if sg < B0:  # comedy club
        items = comedy_club(t)
        items += character(M(T(0, 1.0, -6), Ry(0)), folk(7), dict(mouth='open', eyes='open', rarm=(1.6, -0.1), rprop=mic_hand, talk=1.0), t)
        for i, (x, z) in enumerate(((-5, -3), (-1.5, -1.5), (2.5, -3.5), (5.5, -2.0))):
            items += floater(t, x, 5.6, z, folk(i), yaw=math.pi + 0.3 * (1 if i % 2 else -1), i=i,
                             extra=dict(hpitch=0.5, larm=(2.9, 0.2), rarm=(2.9, -0.2)))
        c = dict(eye=(0.3, 3.2, 9.0), target=(0, 5.8, -4), fov=60)
        ov = [tag('THE COMEDY CLUB', 330), tag('CEILING NET', 430, dark=True)]
        e = env(INDOOR, sun_col=(0.5, 0.45, 0.6), amb_sky=(0.45, 0.4, 0.5), lights=[((0, 9, -5), (1.2, 1.0, 0.7), 14)], shadow_center=(0, 2, 0), shadow_size=18)
        return dict(items=items, cam=c, env=e, ov=ov, cap_y=1560)
    if sg < B1:  # crackers with seatbelts
        from v19 import SITC
        items = lounge(t) + dining_table(0, -1, 7, 4)
        seats = ((-2.0, -3.6, 0.0), (2.0, -3.6, 0.0))
        for j, (x, z, yaw) in enumerate(seats):
            st = [MUMB, folk(3)][j]
            items += chair(x, z, yaw)
            items += character(M(T(x, 0, z), Ry(yaw)), st, dict(SITC, mouth='grin', eyes='happy', larm=(1.3, 0.2), rarm=(1.3, -0.2)), t)
            # seatbelt: diagonal strap over the chest
            items.append(box(M(T(x, 3.0, z + 0.55), Rz(0.8), S(0.3, 2.6, 0.06)), (0.15, 0.15, 0.18)))
        items += [cyl(M(T(0, 3.5, -2.2), Rz(math.pi / 2), S(0.4, 2.4, 0.4)), hexc('d42a2a'))]
        c = frame_cam([(-2.0, 0, -3.6), (2.0, 0, -3.6)], (0.1, 0.25, 1), fov=44, margin=1.25, height=5.0)
        ov = [tag('CHRISTMAS CRACKERS', 330)]
        k = (sg - B0) / (B1 - B0)
        if k > 0.4: ov.append((ui.stamp('SEATBELTS ON', bg=(230, 40, 40), size=90), 540, 1380, 1.0, pop(t, d * (B0 + (B1 - B0) * 0.4))))
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)
    # grandad floating over the house since 1992
    k = (sg - B1) / (1 - B1)
    items = town(t) + building(0, -6, 10, 7, 8, hexc('a3866a'), night=False, seed=5)
    gy = 13.0 - (6.0 * ease(max(0, (k - 0.55) / 0.45)))
    items += floater(t, 0.5, gy, -1.0, GRANDAD, 0.0, i=2, extra=dict(larm=(2.2, 0.6), rarm=(0.4 + 2.2 * (k > 0.55), -0.6)))
    if k > 0.55: items.append(seg((0.9, gy + 0.1, -1.0), (2.5, 0.2, 3.0), (0.85, 0.75, 0.55), 0.09))
    c = dict(eye=(2.5, gy - 3.0, 19), target=(0.5, gy + 0.5, -1), fov=46)
    ov = [tag('GRANDAD', 330), tag('UP THERE SINCE 1992', 430, dark=True)]
    if k > 0.6: ov.append((ui.stamp('SUNDAYS ONLY', bg=(30, 120, 70), size=90), 540, 1380, 1.0, pop(t, d * (B1 + (1 - B1) * 0.6))))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = town(t)
    bx, bz = 0, 1.5
    items += character(M(T(bx, 0, bz), Ry(0.1)), BEA, dict(mouth='flat', eyes='open', rarm=(2.4, -0.3), larm=(0.2, 0.1)), t)
    hand = (bx + 0.9, 4.6, bz + 0.9)
    for i, (x, y, z) in enumerate(((-2.5, 6.8, -1.0), (1.5, 8.2, -2.5), (4.0, 6.4, -0.5))):
        st = folk(i + 1)
        b = 0.25 * math.sin(t * 2.2 + i)
        items += floater(t, x, y, z, st, 0.2 * (1 - i), i=i)
        items.append(seg(hand, (x + 0.5, y + b + 0.1, z)))
    c = frame_cam([(bx, 0, bz), (-2.5, 0, -1), (4, 0, -0.5)], (0.05, 0.05, 1), fov=46, margin=1.0, height=10.5)
    ov = [tag('BEA, 11', 330)]
    if sg > 0.3: ov.append((ui.stamp('NEVER LAUGHED', bg=(30, 30, 40), size=84), 540, 1000, 1.0, pop(t, d * 0.3)))
    if sg > 0.65: ov.append((ui.stamp('TOWN ANCHOR', bg=(30, 120, 70), size=84, rot=4), 540, 1120, 1.0, pop(t, d * 0.65)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def stall(x, z, col=hexc('c8283a')):
    out = [box(M(T(x, 1.2, z), S(4, 2.4, 2)), hexc('7a4e2c'), 0, 0.1)]
    for i in range(4): out.append(box(M(T(x - 1.5 + i, 4.6, z), S(1.0, 0.3, 2.4)), col if i % 2 == 0 else WHITE))
    out += [box(M(T(x - 1.9, 2.4, z + 0.9), S(0.15, 4.4, 0.15)), hexc('5b3d29')), box(M(T(x + 1.9, 2.4, z + 0.9), S(0.15, 4.4, 0.15)), hexc('5b3d29'))]
    return out

GX, GZ = 0.0, -2.0
CROWD = [(-4.5, 3.5), (-1.5, 4.5), (1.5, 4.0), (4.5, 3.5), (-3.0, 6.5), (0.0, 7.0), (3.0, 6.5)]

def market(t):
    return town(t) + stall(-7, -5) + stall(7, -5, hexc('2e8b3a')) + tree_pine(-12, -11, 1.5, lights=True, t=t)

def s_joke(t, d, G):
    sg = t / d
    items = market(t)
    laugh = sg > 0.7
    items += character(M(T(GX, 0, GZ)), GARY, dict(mouth='grin', eyes='happy', rarm=(1.6, -0.1), rprop=mic_hand, larm=(1.4 if sg > 0.35 else 0.2, 0.5), talk=0.8 if sg < 0.7 else 0), t)
    lift = max(0, sg - 0.8) * 6
    for i, (x, z) in enumerate(CROWD if sg >= 0.45 else []):
        st = CAST[i] if i < 3 else folk(i)
        yaw = math.atan2(GX - x, GZ - z)
        if laugh: items += floater(t, x, lift * (0.6 + 0.1 * i), z, st, yaw, i=i)
        else: items += character(M(T(x, 0, z), Ry(yaw)), st, dict(mouth='smile', eyes='open'), t)
    if sg < 0.45:
        c = frame_cam([(GX, 0, GZ)], (0.2, 0.12, 1), fov=42, margin=1.6, height=5.6)
        ov = [tag('UNCLE GARY', 330), tag('THE FUNNIEST JOKE IN THE WORLD', 430, dark=True, size=48)]
    else:
        c = frame_cam([(GX, 0, GZ), (-4.5, 0, 3.5), (4.5, 0, 3.5)], (0.05, 0.3, -1), fov=46, margin=1.1, height=6.5)
        ov = [tag('THE CHRISTMAS MARKET', 330)]
        if laugh: ov.append((ui.stamp('HA HA HA', bg=(230, 40, 40), size=110, rot=-5), 540, 1380, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

BX, BZ = 1.0, 10.0
def s_away(t, d, G):
    sg = t / d
    items = market(t)
    part = 0 if sg < 0.62 else 1
    h = 3.0 + t * 2.2
    for i, (x, z) in enumerate(CROWD):
        st = CAST[i] if i < 3 else folk(i)
        items += floater(t, x, h + i * 0.7, z, st, math.pi * 0.9, i=i)
    items += floater(t, GX, h + 3, GZ, GARY, 0.0, i=9)
    bea_up = dict(hpitch=-0.6, mouth='shock', eyes='wide')
    items += character(M(T(BX, 0, BZ), Ry(math.pi)), BEA, bea_up, t)
    if part == 0:
        c = dict(eye=(BX + 7.0, 2.5, BZ + 15.0), target=(0, h + 0.5, 2), fov=54)
        names = ['MUM', 'THE MAYOR', 'THE CHESTNUT MAN']
        n = min(3, int(sg / 0.62 * 3.4))
        ov = [tag(names[n - 1], 1380, dark=True)] if n >= 1 else []
        cy = 1600
    else:
        dh = 2.0 + (t - d * 0.62) * 2.5
        items += [o for o in dog(M(T(BX - 1.0, dh, BZ - 2.5), Ry(math.pi * 0.2), Rz(0.2 * math.sin(t * 3))), t)]
        c = dict(eye=(BX + 7.0, 2.5, BZ + 14.0), target=(BX - 1.0, dh + 1.0, BZ - 2.5), fov=42)
        ov = [(ui.stamp('EVEN THE DOG', bg=(230, 40, 40), size=96), 540, 1380, 1.0, pop(t, d * 0.62))]
        cy = 1600
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=cy)

def s_sky(t, d, G):
    sg = t / d
    items = ground(hexc('eef2f8'), size=600, y=-60) + road(-20, 300, 10, snowy=True)
    items = [box(M(T(0, -60, 0), S(600, 1, 600)), hexc('dfe8f2'), 0, 0)] + [box(M(T(0, -59.4, -10 + 40 * sg), S(14, 0.2, 400)), hexc('6a6f78'), 0, 0)]
    for i, (x, y, z) in enumerate(((-9, -8, -12), (8, -12, -20), (0, -10, 6), (14, -6, -4))):
        items += cloud(x, y, z, 1.0)
    drift = t * 0.9
    pos = [(-3.5, 1.0, 0), (-0.5, 2.5, -1.5), (2.5, 0.6, 0.5), (4.5, 2.8, -2.0), (-1.5, -1.0, 1.5)]
    sts = [MUMB, MAYOR, CHESTNUT, GARY, folk(5)]
    for i, ((x, y, z), st) in enumerate(zip(pos, sts)):
        items += floater(t, x + drift, y, z, st, 0.2 * math.sin(i), i=i)
    c = dict(eye=(drift + 0.5, 3.5, 16), target=(drift + 0.5, 2.0, 0), fov=48)
    ov = [tag('THE BYPASS', 330)]
    if sg > 0.35: ov.append((ui.stamp('NEXT STOP: AIRPORT', bg=(30, 30, 40), size=78), 540, 470, 1.0, pop(t, d * 0.35)))
    if sg > 0.7: ov.append(tag('STILL LAUGHING', 1380, dark=True))
    e = env(DAY, shadow_center=(0, 2, 0), shadow_size=20, fog_d=0.004)
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1600)

def shoe_hand(h):
    return [box(M(h, T(0, -0.1, 0.4), S(0.9, 0.45, 1.2)), hexc('222222'))]

def s_shoe(t, d, G):
    sg = t / d
    items = market(t)
    jump = abs(math.sin(t * 6)) * 1.2 if sg < 0.4 else 0.0
    got = sg >= 0.4
    my = 6.2 + (1.2 if got else 0) + 0.6 * math.sin(t * 3)
    items += floater(t, 0.3, my, 0.5, MUMB, 0.3, i=1, extra=dict(mouth='grin', eyes='happy', jump=0, lleg=0.6 if got else 0.35))
    items += character(M(T(0.6, 0, 1.6), Ry(0.2)), BEA, dict(mouth='flat', eyes='open', jump=jump, hpitch=-0.45, rarm=(3.0, -0.2) if not got else (1.4, -0.3),
                       rprop=shoe_hand if got else None), t)
    c = frame_cam([(0.6, 0, 1.6), (0.3, 0, 0.5)], (0.1, 0.1, 1), fov=46, margin=1.25, height=11.0)
    ov = [tag('PLAN A: PULL MUM DOWN', 330, dark=True)]
    if got: ov.append((ui.stamp('IT TICKLES', bg=(230, 40, 40), size=96, rot=5), 540, 1380, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def s_mic(t, d, G):
    sg = t / d
    items = market(t)
    grab = sg > 0.4
    items += character(M(T(GX, 0, GZ), Ry(0.15)), BEA, dict(mouth='flat', eyes='open', rarm=(1.6, -0.1) if grab else (0.2, 0), rprop=mic_hand if grab else None,
                       talk=0.7 if sg > 0.75 else 0), t)
    if not grab:
        items += mic_hand(M(T(GX + 1.4, 1.3, GZ + 0.6)))
    c = frame_cam([(GX, 0, GZ)], (0.15, 0.1, 1), fov=lerp(42, 36, ease(sg)), margin=1.8, height=4.8)
    ov = []
    if sg > 0.05: ov.append(tag('ONLY ONE THING KILLS A JOKE', 330, dark=True, size=50))
    if sg > 0.72: ov.append((ui.stamp('EXPLAINING IT', bg=(230, 40, 40), size=96), 540, 1380, 1.0, pop(t, d * 0.72)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def s_explain(t, d, G):
    sg = t / d
    items = market(t)
    items += character(M(T(GX, 0, GZ), Ry(0.0)), BEA, dict(mouth='flat', eyes='open', rarm=(1.6, -0.1), rprop=mic_hand, talk=0.7, larm=(1.0 + 0.4 * math.sin(t * 2), 0.6)), t)
    for i, (x, z) in enumerate(CROWD[:5]):
        st = CAST[i] if i < 3 else folk(i)
        stop = sg > 0.15 + i * 0.1
        y = 9.0 - 9.0 * ease(min(1, max(0, (sg - 0.4 - i * 0.05) / 0.45)))
        items += floater(t, x, y, z, st, math.pi, mood='bored' if stop else 'laugh', i=i)
    c = frame_cam([(GX, 0, GZ), (-4.5, 0, 3.5), (4.5, 0, 3.5)], (0.05, 0.25, -1), fov=50, margin=1.0, height=11.0)
    ov = [tag('"IT\'S A PUN, YOU SEE..."', 330)]
    mins = int(min(11, sg * 13))
    ov.append((ui.label_tag(f'0:{mins:02d}:00', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 450))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = market(t)
    laugh = sg > 0.38
    up = max(0, t - d * 0.42) ** 1.4 * 1.1
    # mayor flat on the floor, gary on top of him
    items += character(M(T(-3.0, 0.5, 1.5), Rx(-math.pi / 2), T(0, 0, 0)), MAYOR, dict(mouth='flat', eyes='tired'), t)
    items += character(M(T(-3.0, 1.5, 1.8), Ry(0.4)), GARY, dict(mouth='grin', eyes='happy', lleg=-1.4, rleg=-1.4, jump=-0.5), t)
    if laugh: items += floater(t, 1.5, up, 1.0, BEA, 0.0, i=3)
    else: items += character(M(T(1.5, 0, 1.0), Ry(-0.4)), BEA, dict(mouth='smile' if sg > 0.25 else 'flat', eyes='open'), t)
    for i, (x, z) in enumerate(((5.0, -1.5), (-0.5, -2.5), (3.0, -3.0))):
        st = [MUMB, CHESTNUT, folk(4)][i]
        items += character(M(T(x, 0, z), Ry(math.atan2(1.5 - x, 1.0 - z))), st, dict(mouth='flat' if laugh else 'smile', eyes='open', hpitch=-0.5 * ease(min(1, up / 6))), t)
    c = frame_cam([(-3.0, 0, 1.5), (1.5, up, 1.0), (5.0, 0, -1.5)], (0.05, 0.15, 1), fov=46, margin=1.1, height=5.5 + up * 0.6)
    ov = []
    if sg < 0.38: ov.append(tag('GARY LANDS ON THE MAYOR', 330, dark=True, size=50))
    if laugh: ov.append((ui.stamp('FIRST LAUGH EVER', bg=(230, 40, 40), size=90), 540, 330, 1.0, pop(t, d * 0.38)))
    if sg > 0.65: ov.append(tag('TELL ME SOMETHING BORING', 1380, dark=True))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, if you laugh, you float. [flat] Straight up.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(d * 0.25, 'whoosh', 0.6), (d * 0.5, 'boom', 0.4)]),
    dict(say="[n] The comedy club has a net on the ceiling. [flat] Christmas crackers come with a seatbelt. [n] Grandad heard a knock knock joke in nineteen ninety two. [flat] He comes down for Sunday dinner.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(d * 0.3, 'whoosh', 0.4), (d * 0.45, 'snap', 0.5), (d * 0.56, 'whoosh', 0.4), (d * 0.86, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Bea. [flat] I have never laughed. Not once. [n] So the whole town uses me as an anchor.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'thud', 0.5), (d * 0.65, 'ding', 0.5)]),
    dict(say="[drama] But one day, Uncle Gary finds the funniest joke in the world. [n] He tells it at the Christmas market. [up] The whole town laughs.", fn=s_joke, music=1.0,
         sfx=lambda d, v: [(d * 0.45, 'whoosh', 0.4), (d * 0.7, 'cheer', 0.7), (d * 0.8, 'riser', 0.5)]),
    dict(say="[up] And the whole town floats away. [flat] Mum. The mayor. The man selling chestnuts. [drama] Even the dog.", fn=s_away, music=1.1,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.6), (d * 0.62, 'boom', 0.6)]),
    dict(say="[n] They drift over the bypass. [up] Towards the airport. [flat] Still laughing.", fn=s_sky, music=1.0,
         sfx=lambda d, v: [(d * 0.35, 'riser', 0.5), (d * 0.7, 'pop', 0.4)]),
    dict(say="[n] I grab Mum by the shoe. [flat] The shoe comes off. [n] She laughs even harder. [flat] It tickles.", fn=s_shoe, music=0.9,
         sfx=lambda d, v: [(d * 0.4, 'pop', 0.6), (d * 0.62, 'cheer', 0.5)]),
    dict(say="[n] There's only one thing that kills a joke. [drama] So I grab Gary's microphone. [flat] And I explain it.", fn=s_mic, music=0.6,
         sfx=lambda d, v: [(d * 0.4, 'snap', 0.6), (d * 0.72, 'scratch', 0.6)]),
    dict(say="[flat] It's a pun. The word has two meanings. [n] It goes on for eleven minutes. [n] One by one, they stop laughing. [flat] And float gently back down.", fn=s_explain, music=0.5,
         sfx=lambda d, v: [(d * (0.45 + i * 0.1), 'thud', 0.4) for i in range(5)]),
    dict(say="[n] Everyone lands. Gary lands on the mayor. [drama] And for the first time in my life, I laugh. [q] Tell me something boring in the comments. [flat] I'd like to come down.", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.2, 'thud', 0.8), (d * 0.38, 'whoosh', 0.6), (d * 0.65, 'ding', 0.5)]),
]
