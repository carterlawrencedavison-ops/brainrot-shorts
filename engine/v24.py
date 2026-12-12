"""Short 24 — Snow day snowman arms race with next door."""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui
from v3 import DAD
from v19 import pop

OUTFILE = 'Short 24 - Snowman Arms Race.mp4'
HOOK = 'MY SNOWMAN VS NEXT DOOR\'S'
HOOK_BG = (60, 110, 180)
MUSIC = 'xmas'; BPM = 116; MUSIC_GAIN = 0.15
EXPRESSIVE = True; SEED = 240
CAP_FIX = {'two metres': '2 metres', 'three metres': '3 metres', 'Four P M': '4 PM', 'six pack': 'six pack'}
HIGHLIGHT = ['bigger', 'bigger.', 'hat.', 'digger.', 'abs.', 'rains.', 'scarf', 'scarf.', 'back.', 'melted.', 'race.', 'snow']

LEO = dict(skin=SKIN, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('3a3f4a'), hat=('beanie', hexc('2e8b3a')), scale=0.74, seed=41)
RORY = dict(skin=SKIN2, shirt=hexc('3a6ea5'), sleeve=hexc('3a6ea5'), pants=hexc('3a3f4a'), hat=('beanie', hexc('e0a030')), scale=0.74, seed=42)
UNCLE = dict(skin=SKIN2, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('2b2f3a'), hat=('cap', hexc('2b2f3a')), beard=hexc('3a2a1a'), scale=1.12, seed=43)

L_POS = (-5.0, 0.0)
R_POS = (5.0, 0.0)

def snowman(x, z, h, scarf=None, hat=False, tash=False, abs_=False, melt=0.0, face_yaw=0.0):
    """h: total height in units."""
    out = []
    if melt >= 1:
        out.append(cyl(M(T(x, 0.03, z), S(h * 0.55, 0.04, h * 0.5)), (0.75, 0.82, 0.92)))
        out.append(box(M(T(x + 0.3, 0.12, z + 0.4), Ry(0.6), Rz(math.pi / 2), S(0.18, 0.7, 0.18)), hexc('f08a2a')))
        if scarf: out.append(box(M(T(x - 0.4, 0.06, z + 0.2), Ry(0.3), S(1.6, 0.08, 0.4)), scarf))
        return out
    s = h / 6.0 * (1 - 0.55 * melt)
    r = M(T(x, 0, z), Ry(face_yaw), S(s, s * (1 - 0.3 * melt), s))
    white = (0.95, 0.97, 1.0)
    out += [ball(M(r, T(0, 1.3, 0), S(2.6)), white), ball(M(r, T(0, 3.3, 0), S(1.9)), white), ball(M(r, T(0, 4.9, 0), S(1.4)), white)]
    for sx in (-1, 1):
        out.append(box(M(r, T(sx * 0.28, 5.1, 0.62), S(0.16, 0.16, 0.1)), (0.05, 0.05, 0.05)))
    out.append(box(M(r, T(0, 4.85, 0.95), Rx(math.pi / 2), S(0.16, 0.7, 0.16)), hexc('f08a2a')))
    for i in range(3):
        out.append(box(M(r, T(0, 2.9 + i * 0.45, 0.93 - abs(i - 1) * 0.05), S(0.14, 0.14, 0.08)), (0.05, 0.05, 0.05)))
    for sx in (-1, 1):  # stick arms
        out.append(box(M(r, T(sx * 1.4, 3.6, 0), Rz(sx * -0.6), S(0.12, 1.6, 0.12)), hexc('6b4430')))
    if scarf:
        out += [box(M(r, T(0, 4.15, 0), S(1.5, 0.3, 1.4)), scarf), box(M(r, T(0.45, 3.6, 0.7), S(0.32, 0.9, 0.12)), scarf)]
    if hat:
        out += [cyl(M(r, T(0, 5.65, 0), S(1.5, 0.12, 1.5)), (0.08, 0.08, 0.1)), cyl(M(r, T(0, 6.2, 0), S(1.0, 1.1, 1.0)), (0.08, 0.08, 0.1)),
                cyl(M(r, T(0, 5.85, 0), S(1.05, 0.2, 1.05)), hexc('c8283a'))]
    if tash:
        out.append(box(M(r, T(0, 4.6, 0.72), S(0.8, 0.14, 0.1)), (0.1, 0.07, 0.05)))
    if abs_:
        for i in range(3):
            for sx in (-1, 1):
                out.append(box(M(r, T(sx * 0.3, 1.0 + i * 0.5, 1.28), S(0.42, 0.36, 0.06)), (0.85, 0.88, 0.95), 0, 0.15))
    return out

def gardens(t, snowing=True, rain=0.0):
    items = ground(hexc('eef2f8'))
    items += building(-8, -16, 14, 10, 10, hexc('b56f5a'), seed=2) + building(8, -16, 14, 10, 10, hexc('8a7a6a'), seed=5)
    items += [box(M(T(0, 1.4, z), S(0.25, 2.8, 0.25)), hexc('8a6a4a')) for z in range(-10, 11, 2)]
    items += [box(M(T(0, 2.3, 0), S(0.2, 0.3, 21)), hexc('8a6a4a')), box(M(T(0, 1.1, 0), S(0.2, 0.3, 21)), hexc('8a6a4a'))]
    items += tree_pine(-13, -8, 0.8, snow=True, star=False) + tree_pine(13, -9, 0.9, snow=True, star=False)
    if snowing:
        items += snow(t, (0, 0, 0), 140, 36)
    if rain > 0:
        rng = random.Random(4)
        for i in range(int(160 * rain)):
            x, z = rng.uniform(-18, 18), rng.uniform(-12, 14)
            y = (rng.uniform(0, 20) - t * 24) % 20
            items.append(box(M(T(x, y, z), S(0.04, 0.6, 0.04)), (0.6, 0.7, 0.9), 0.3, 0))
    return items

def day_env(t, grey=0.0):
    e = env(WINTER_DAY)
    if grey:
        e = env(WINTER_DAY, sky_top=lerpv((0.45, 0.60, 0.85), (0.35, 0.38, 0.42), grey), sky_bot=lerpv((0.85, 0.90, 0.97), (0.55, 0.58, 0.62), grey),
                sun_col=lerpv((0.95, 0.92, 0.88), (0.45, 0.47, 0.5), grey))
    return e

def kid(st, pos, yaw, pose, t):
    p = dict(mouth='grin'); p.update(pose)
    return character(M(T(pos[0], 0, pos[1]), Ry(yaw)), st, p, t)

def both_cam(t, d, h_max=6.0):
    dist = 20 + h_max * 1.3
    return cam_lerp(((0, 6 + h_max * 0.45, dist), (0, 2.5 + h_max * 0.42, 0)), ((0, 6 + h_max * 0.45, dist - 1.5), (0, 2.5 + h_max * 0.42, 0)), t / d, (46, 46))

def height_tag(a, b):
    return ui.label_tag(f'LEO {a:.1f}m   vs   RORY {b:.1f}m', bg=(20, 20, 30), fg=(255, 210, 60), size=54)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    h = 2.0 + 4.0 * ease(min(1, sg / 0.6))
    items = gardens(t) + snowman(*L_POS, h, scarf=hexc('3a8f4a') if sg > 0.7 else None)
    items += kid(LEO, (L_POS[0] + 2.6, L_POS[1] + 2.2), -0.6, dict(walk=t * 2 if sg < 0.6 else 0, larm=(2.6, 0.3) if sg > 0.7 else (1.0, 0.2),
                 eyes='happy' if sg > 0.7 else 'open'), t)
    c = cam_lerp(((-3, 5.5, 14), (-4.5, 3.2, 0.5)), ((-3.2, 5.4, 12.5), (-4.5, 3.4, 0.5)), sg, (46, 44))
    ov = [(ui.label_tag('SNOW DAY · SCHOOL CLOSED', bg=(60, 110, 180), fg=(255, 255, 255), size=56), 540, 420)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = gardens(t) + snowman(*L_POS, 6, scarf=hexc('3a8f4a')) + snowman(*R_POS, 8.5)
    items += kid(LEO, (-1.6, 3), math.pi / 2, dict(mouth='shock' if sg > 0.4 else 'grin', eyes='wide' if sg > 0.4 else 'open', hyaw=0.4), t)
    items += kid(RORY, (R_POS[0] - 2.4, 2.5), -math.pi / 2, dict(mouth='grin', eyes='happy', larm=(2.6, 0.4)), t)
    c = both_cam(t, d, 8.5)
    ov = [(height_tag(1.2, 1.7), 540, 420)] if sg > 0.4 else []
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    k = min(2, int(sg * 3))
    hl = [9, 9, 11][k]; hr = [8.5, 13, 13][k]
    items = gardens(t) + snowman(*L_POS, hl, scarf=hexc('3a8f4a')) + snowman(*R_POS, hr, hat=k >= 1)
    items += kid(LEO, (-2.2, 3.5), 0.4, dict(walk=t * 2.5, larm=(1.2, 0.3), rarm=(1.2, -0.3), mouth='grin', brows='angry'), t)
    items += kid(RORY, (2.4, 3.5), -0.4, dict(walk=t * 2.5, larm=(1.2, 0.3), rarm=(1.2, -0.3), mouth='grin', brows='angry'), t)
    c = both_cam(t, d, 13)
    ov = [(height_tag(hl / 5, hr / 5), 540, 420, 1.0, pop(t, k * d / 3))]
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def ladder(x, z, h, yaw=0.0):
    b = M(T(x, 0, z), Ry(yaw), Rx(-0.25))
    out = [box(M(b, T(sx * 0.6, h / 2, 0), S(0.15, h, 0.15)), hexc('b0b0b8')) for sx in (-1, 1)]
    out += [box(M(b, T(0, 0.6 + i * 0.8, 0), S(1.2, 0.1, 0.1)), hexc('b0b0b8')) for i in range(int(h / 0.8))]
    return out

def digger(x, z, t, k):
    b = M(T(x, 0, z), Ry(-math.pi / 2))
    out = [box(M(b, T(0, 1.4, 0), S(4.5, 1.6, 3)), hexc('f0b020'), 0, 0.2), box(M(b, T(-0.8, 3.2, 0), S(2.2, 2.2, 2.6)), hexc('f0b020'), 0, 0.2),
           box(M(b, T(-0.8, 3.3, 1.31), S(1.8, 1.4, 0.04)), (0.5, 0.7, 0.9), 0.3, 0)]
    out += [cyl(M(b, T(sx * 1.6, 0.8, sz * 1.5), Rx(math.pi / 2), S(1.6, 0.6, 1.6)), (0.1, 0.1, 0.1)) for sx in (-1, 1) for sz in (-1, 1)]
    a = -0.6 + 0.5 * math.sin(t * 2) * k
    arm = M(b, T(1.6, 2.4, 0), Rz(a))
    out += [box(M(arm, T(2.2, 0, 0), S(4.4, 0.5, 0.5)), hexc('f0b020')), box(M(arm, T(4.4, -0.6, 0), S(1.2, 1.0, 1.2)), (0.3, 0.3, 0.32))]
    return out

def s4(t, d, G):
    sg = t / d
    items = gardens(t) + snowman(*L_POS, 13, scarf=hexc('3a8f4a')) + snowman(*R_POS, 15, hat=True)
    items += ladder(L_POS[0] + 2.8, 2.5, 7, 0.3) + kid(LEO, (L_POS[0] - 2.5, 3), 0.5, dict(walk=t * 2.5, rarm=(1.3, 0), larm=(1.3, 0)), t)
    if sg > 0.33:
        items += [box(M(T(-9, 0.8, 4), S(1.6, 0.8, 2.6)), hexc('2e8b3a')), cyl(M(T(-9, 0.4, 5.6), Rz(math.pi / 2), S(0.8, 0.3, 0.8)), (0.1, 0.1, 0.1))]
    if sg > 0.6:
        items += digger(lerp(18, 10, ease(min(1, (sg - 0.6) / 0.3))), 4.5, t, 1.0)
        items += kid(UNCLE, (lerp(18, 10, ease(min(1, (sg - 0.6) / 0.3))), 6.5), -math.pi / 2, dict(rarm=(2.6, 0.3), mouth='grin'), t)
    c = both_cam(t, d, 15)
    labs = ['LADDERS', 'WHEELBARROWS', "SOMEONE'S UNCLE · DIGGER"]
    k = 0 if sg < 0.33 else (1 if sg < 0.6 else 2)
    ov = [(ui.stamp(labs[k], bg=(200, 30, 40), size=72), 540, 470, 1.0, pop(t, [0, 0.33, 0.6][k] * d))]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, shake=0.015 if sg > 0.6 else 0)

def s5(t, d, G):
    sg = t / d
    items = gardens(t) + snowman(*L_POS, 18, scarf=hexc('3a8f4a'), abs_=True) + snowman(*R_POS, 18, hat=True, tash=sg > 0.55)
    items += kid(LEO, (-2.2, 5), 0.3, dict(larm=(2.7, 0.4), rarm=(2.7, -0.4), mouth='grin', eyes='happy'), t)
    if sg < 0.5:
        c = cam_lerp(((-4, 8, 13), (L_POS[0], 5.5, 0)), ((-4.2, 7.6, 12), (L_POS[0], 5.6, 0)), sg / 0.5, (46, 44))
    else:
        c = cam_lerp(((4, 14, 14), (R_POS[0], 14, 0)), ((4.2, 14, 12.5), (R_POS[0], 14.2, 0)), (sg - 0.5) / 0.5, (40, 38))
    ov = []
    if sg < 0.5 and sg > 0.15: ov.append((ui.stamp('IT HAS ABS', bg=(60, 110, 180), size=96), 540, 470, 1.0, pop(t, d * 0.15)))
    if sg > 0.6: ov.append((ui.stamp('MOUSTACHE', bg=(120, 80, 50), size=96), 540, 470, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def crowd_row(t, n=10, z=9.5):
    out = []
    cols = ['b5413a', '3fae5a', 'e0a030', '7a4fa0', '3a8fb0', 'd06a9a', '8a6a4a', '4a7a3a', '2b2f3a', 'c8283a']
    for i in range(n):
        st = dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(cols[i % len(cols)]), pants=hexc('3a3f4a'), hat=('beanie', hexc(cols[(i + 3) % len(cols)])), seed=60 + i)
        x = -13 + i * 2.9
        out += character(M(T(x, 0, z + (i % 2) * 1.2), Ry(math.pi)), st, dict(mouth='open', eyes='wide', hpitch=-0.35, larm=(0.3, 0.1), rarm=(2.4 if i % 3 == 0 else 0.3, -0.3),
                         rprop=phone_prop((0.9, 0.95, 1.0)) if i % 3 == 0 else None), t)
    return out

def s6(t, d, G):
    sg = t / d
    items = gardens(t) + snowman(*L_POS, 20, scarf=hexc('3a8f4a'), abs_=True) + snowman(*R_POS, 20, hat=True, tash=True) + crowd_row(t)
    c = cam_lerp(((0, 4.5, 22), (0, 9, 0)), ((0, 4.5, 20), (0, 9.5, 0)), sg, (60, 58))
    ov = [(ui.label_tag('THE WHOLE STREET', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    items = gardens(t) + snowman(*L_POS, 20, scarf=hexc('3a8f4a'), abs_=True) + snowman(*R_POS, 20, hat=True, tash=True)
    items += kid(LEO, (-2, 5.5), 0.3, dict(mouth='grin', eyes='happy', larm=(2.7, 0.4)), t)
    items += kid(RORY, (2, 5.5), -0.3, dict(mouth='grin', eyes='happy', rarm=(2.7, -0.4)), t)
    c = both_cam(t, d, 20)
    ov = [(ui.label_tag('4:00 PM · LIVE ON THE NEWS', bg=(200, 30, 40), fg=(255, 255, 255), size=54), 540, 420)]
    if sg > 0.55: ov.append((ui.stamp('TALLEST IN THE COUNTRY?', bg=(30, 30, 40), size=70), 540, 560, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    melt = ease(min(1, sg / 0.95)) * 0.9
    items = gardens(t, snowing=False, rain=1.0) + snowman(*L_POS, 20, scarf=hexc('3a8f4a'), abs_=True, melt=melt) + snowman(*R_POS, 20, hat=True, tash=True, melt=melt)
    c = both_cam(t, d, 20 * (1 - 0.5 * melt))
    e = day_env(t, grey=1.0); e['sun_col'] = (0.25, 0.27, 0.32); e['amb_sky'] = (0.35, 0.38, 0.45)
    ov = [(ui.label_tag('OVERNIGHT', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.35: ov.append((ui.stamp('IT RAINS', bg=(60, 80, 120), size=110), 540, 560, 1.0, pop(t, d * 0.35)))
    return dict(items=items, cam=c, env=e, ov=ov, vig=0.5)

def s9(t, d, G):
    sg = t / d
    items = gardens(t, snowing=False) + snowman(*L_POS, 20, scarf=hexc('3a8f4a'), melt=1.0) + snowman(*R_POS, 20, melt=1.0)
    items += kid(LEO, (-2.4, 3), 0.2, dict(mouth='sad', eyes='tired', brows='sad', hpitch=0.4), t)
    items += character(M(T(-8.5, 0, 3.5), Ry(0.8)), DAD, dict(mouth='flat', larm=(2.3, 0.6), rarm=(0.3, 0)), t)
    c = cam_lerp(((-3, 7, 15), (-4, 2.5, 1)), ((-3.2, 6.8, 13.5), (-4, 2.6, 1)), sg, (46, 44))
    ov = [(ui.label_tag('NEXT MORNING', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.6: ov.append((ui.stamp('DAD WANTS HIS SCARF BACK', bg=(58, 143, 74), size=70), 540, 560, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=day_env(t, grey=0.5), ov=ov)

def s10(t, d, G):
    sg = t / d
    h = 1.0 + 1.2 * ease(min(1, sg / 0.5))
    items = gardens(t) + snowman(-3.5, 2, h * 1.6, scarf=hexc('d42a2a')) + snowman(3.5, 2, h * 1.6, hat=True)
    items += kid(LEO, (-1.2, 4), 0.6, dict(mouth='grin', eyes='happy', rarm=(1.3, -0.3)), t) + kid(RORY, (1.2, 4), -0.6, dict(mouth='grin', eyes='happy', larm=(1.3, 0.3)), t)
    c = cam_lerp(((2.2, 5.5, 16), (0, 2.6, 2.5)), ((2.0, 5.3, 14.5), (0, 2.7, 2.5)), sg, (46, 44))
    ov = [(ui.stamp('TRUCE (FOR NOW)', bg=(60, 110, 180), size=86), 540, 470, 1.0, pop(t, d * 0.55))] if sg > 0.55 else []
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Snow day. School's closed. [up] Leo builds the perfect snowman. [n] Carrot nose. Coal eyes. [flat] Dad's good scarf.", fn=s1,
         sfx=[(0.2, 'whoosh', 0.4)]),
    dict(say="[n] Then he looks over the fence. [drama] Rory from next door has built a bigger one. [n] Rory waves. [flat] Rory knows exactly what he's doing.", fn=s2, music=0.4,
         sfx=lambda d, v: [(d * 0.4, 'boom', 0.7)]),
    dict(say="[n] So Leo builds bigger. [up] Two metres. [n] Rory goes three metres. [hype] With a top hat.", fn=s3, music=0.9,
         sfx=lambda d, v: [(k * d / 3, 'pop', 0.5) for k in range(3)]),
    dict(say="[n] By lunch, it's an arms race. [fast] Ladders. Wheelbarrows. [up] Someone's uncle turns up with a digger. [n] Mum's bringing out sandwiches like it's a building site.", fn=s4, music=1.1,
         sfx=lambda d, v: [(d * 0.33, 'pop', 0.4), (d * 0.6, 'boom', 0.6)]),
    dict(say="[n] Leo gives his snowman abs. [up] Rory's gets a moustache. [flat] Nobody knows why that's better, but it is.", fn=s5, music=1.0,
         sfx=lambda d, v: [(d * 0.15, 'ding', 0.5), (d * 0.6, 'ding', 0.5)]),
    dict(say="[n] The whole street comes out to watch. [up] Phones out. Hot chocolate. [hype] Someone starts a betting pool.", fn=s6, music=1.1,
         sfx=[(0.3, 'cheer', 0.5)]),
    dict(say="[n] Four P M, it's on the local news. [q] Are they the tallest snowmen in the country? [flat] Nobody's measured.", fn=s7, music=0.9,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.5)]),
    dict(say="[n] Then, overnight, [drama] it rains. [n] All night. [whisper] Leo watches from the window.", fn=s8, music=0.0, pad=1.4, sfx=[(0.2, 'riser', 0.3)]),
    dict(say="[n] Next morning, two puddles, two carrots, [flat] and Dad's scarf. [n] Dad wants his scarf back.", fn=s9, music=0.4,
         sfx=lambda d, v: [(d * 0.6, 'sad_trombone', 0.5)]),
    dict(say="[q] What's the best thing you ever built in the snow? [n] Comment below. [flat] Unless it melted. [n] Next snow day? [hype] Round two.", fn=s10, pad=1.4, music=1.0),
]
