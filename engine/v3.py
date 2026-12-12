"""Short 3 — The saxophones are getting louder (December edition)."""
import math
from common import *
import ui

OUTFILE = 'Short 3 - The Saxophones Are Getting Louder.mp4'
HOOK = 'DECEMBER BE LIKE'
HOOK_BG = (200, 30, 40)
MUSIC = 'xmas'; BPM = 120; MUSIC_GAIN = 0.2
HIGHLIGHT = ['saxophone', 'saxophones', 'louder.', 'hug', 'hug.', 'hugs', 'socks.', 'wood.', 'furious.', 'deafening.', 'free.',
             'pounds.', 'stick.', 'huss.', 'stop.', 'silence.', 'tomorrow.', 'budget.']

JAY = dict(skin=SKIN, shirt=hexc('c0392b'), sleeve=hexc('c0392b'), stripe=WHITE, pants=hexc('2d3e50'), shoes=hexc('333333'),
           hair=(hexc('6b4423'), 'spiky'), seed=3)
JAY_SANTA = dict(JAY, hat=('santa', hexc('d42a2a')))
MUM = dict(skin=SKIN, shirt=hexc('7b4fd0'), pants=hexc('3a3a4a'), hair=(hexc('8a5a2b'), 'bun'), seed=11)
DAD = dict(skin=SKIN, shirt=hexc('2f7d4f'), pants=hexc('4a3a2a'), hair=(hexc('3a2a1d'), 'flat'), glasses=hexc('222222'), seed=12)
NAN = dict(skin=SKIN, shirt=hexc('e08aa0'), pants=hexc('6a6a7a'), hair=(hexc('d9d9d9'), 'curly'), glasses=hexc('8a6a2a'), seed=13, scale=0.92)
SIS = dict(skin=SKIN, shirt=hexc('f2c84b'), pants=hexc('3a6ea5'), hair=(hexc('6b4423'), 'long'), seed=14, scale=0.75)
BOSS = dict(skin=SKIN2, shirt=hexc('f0f0f0'), pants=hexc('2b2b33'), tie=hexc('1f4fa0'), jacket=hexc('2b2b33'),
            hair=(hexc('222222'), 'flat'), seed=15)

def dog(root, t, mood='happy', stick=False, wag=1.0):
    c = hexc('c98b4a'); dk = hexc('8a5a2b')
    out = [box(M(root, T(0, 1.3, 0), S(1.3, 1.1, 2.4)), c, 0, 0.2)]
    for sx in (-0.4, 0.4):
        for sz in (-0.8, 0.8):
            out.append(box(M(root, T(sx, 0.4, sz), S(0.38, 0.8, 0.38)), c))
    hd = M(root, T(0, 2.1, 1.35))
    out.append(box(M(hd, S(1.1, 1.0, 1.0)), c, 0, 0.2))
    out.append(box(M(hd, T(0, -0.2, 0.6), S(0.6, 0.45, 0.4)), hexc('e8c08a')))
    out.append(box(M(hd, T(0, -0.05, 0.82), S(0.25, 0.18, 0.06)), BLACK, 0, 0))
    for s in (-1, 1):
        out.append(box(M(hd, T(0.5 * s, 0.3, -0.05), Rz(0.25 * s), S(0.25, 0.7, 0.5)), dk))
        out.append(box(M(hd, T(0.25 * s, 0.18, 0.51), S(0.14, 0.2, 0.04)), BLACK, 0, 0))
        if mood == 'angry':
            out.append(box(M(hd, T(0.25 * s, 0.36, 0.51), Rz(-0.5 * s), S(0.28, 0.06, 0.04)), BLACK, 0, 0))
    out.append(box(M(root, T(0, 1.75, -1.3), Rx(-0.7), Rz(math.sin(t * 14) * 0.6 * wag), T(0, 0.35, 0), S(0.22, 0.8, 0.22)), c))
    if stick:
        out.append(box(M(hd, T(0, -0.35, 0.8), S(2.2, 0.16, 0.16)), hexc('7a4e2c')))
    return out

def bedroom(t):
    items = room(floor=hexc('a0784f'), wall=hexc('bcd3e8'), wall2=hexc('aac5dd'), w=24, d=20, h=12)
    items += [box(M(T(-5, 0.8, -6), S(7, 1.6, 9)), hexc('6b4a33'), 0, 0.15),
              box(M(T(-5, 1.9, -5.5), S(6.6, 0.7, 7.8)), hexc('e85d5d'), 0, 0.3),
              box(M(T(-5, 2.2, -9), S(4, 0.8, 1.6)), WHITE, 0, 0.35),
              box(M(T(-5, 3.0, -10.4), S(7, 4.4, 0.6)), hexc('6b4a33'))]
    items += [box(M(T(5, 6.5, -9.7), S(6, 4.5, 0.2)), (0.75, 0.85, 1.0), 0.9, 0.02),
              box(M(T(5, 6.5, -9.6), S(6.4, 0.3, 0.3)), WHITE), box(M(T(5, 6.5, -9.6), S(0.3, 4.9, 0.3)), WHITE)]
    for i in range(10):  # fairy lights
        cols = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)]
        items.append(ball(M(T(-11 + i * 2.4, 10.3 - 0.4 * math.sin(i * 1.3), -9.6), S(0.4)), cols[(i + int(t * 3)) % 4], 1.0))
    return items

def lounge(t, tree=True, fire=True):
    items = room(floor=hexc('8a5a3a'), wall=hexc('7a2b2b'), wall2=hexc('6e2626'), w=28, d=22, h=12)
    items += [box(M(T(0, 0.04, 2), S(14, 0.06, 9)), hexc('e8d8b0'), 0, 0)]
    if fire:
        items += [box(M(T(6, 3, -10.4), S(7, 6, 1.4)), hexc('d8cbb5'), 0, 0.2),
                  box(M(T(6, 1.8, -9.7), S(4, 2.6, 0.2)), (1.0, 0.45, 0.1), 1.0, 0),
                  box(M(T(6, 6.2, -10.0), S(8, 0.5, 2.2)), hexc('5b3d29'))]
        for i in range(3):
            items.append(box(M(T(4.5 + i * 1.5, 5.2, -9.4), Rz(0.2 * i), S(0.7, 1.4, 0.3)), [hexc('d42a2a'), hexc('2e8b3a'), WHITE][i]))
    if tree:
        items += tree_pine(-8, -6, 1.3, lights=True, t=t)
    return items

def lounge_env(t, warm=1.0):
    L = [((6, 2.5, -8), (1.2 * warm, 0.55 * warm, 0.2 * warm), 16), ((-8, 6, -4), (0.9, 0.7, 0.4), 14)]
    return env(INDOOR, sun_col=(0.45, 0.42, 0.4), amb_sky=(0.42, 0.38, 0.36), amb_gnd=(0.25, 0.18, 0.15), lights=L,
               shadow_center=(0, 2, 0), shadow_size=18)

def sax_ov(level, t=0.0):
    return (ui.meter(level), 540, 1560, 1.0, 1 + 0.02 * math.sin(t * 20) * level)

def s1(t, d, G):
    items = bedroom(t)
    stretch = ease(t / 1.0)
    root = M(T(-1, 0, 0), Ry(0.4))
    items += character(root, JAY, dict(larm=(2.9 * stretch, 0.3), rarm=(2.9 * stretch, 0.3), mouth='grin', eyes='happy',
                                       jump=0.3 * abs(math.sin(t * 5)) * stretch, hroll=0.15 * math.sin(t * 5)), t)
    # little music notes floating
    for i in range(4):
        y = 6 + ((t * 1.2 + i * 0.7) % 3)
        items.append(box(M(T(2 + i * 0.8, y, 1), Rz(0.3), S(0.35, 0.35, 0.1)), (0.1, 0.1, 0.1)))
        items.append(box(M(T(2.15 + i * 0.8, y + 0.5, 1), S(0.08, 0.9, 0.08)), (0.1, 0.1, 0.1)))
    c = cam_lerp(((4, 6, 16), (-1, 4, 0)), ((3, 5.5, 13), (-1, 4.2, 0)), t / d, (50, 46))
    e = env(INDOOR, sun_dir=(0.3, -1, -0.6), sun_col=(0.8, 0.82, 0.9), amb_sky=(0.6, 0.62, 0.7), shadow_center=(0, 2, 0), shadow_size=16)
    ov = [(ui.stamp('DECEMBER 1ST', bg=(40, 140, 70)), 540, 470, min(1, t / 0.2))]
    if t > d * 0.6: ov.append(sax_ov(0.1, t))
    return dict(items=items, cam=c, env=e, ov=ov)

def s2(t, d, G):
    items = bedroom(t)
    root = M(T(0, 0, 1), Ry(0.2))
    items += character(root, JAY, dict(rarm=(1.3, -0.2), larm=(0.2, 0), hpitch=0.3, mouth='shock' if t > 1.2 else 'flat',
                                       eyes='wide' if t > 1.2 else 'open', rprop=phone_prop((0.95, 0.95, 1.0))), t)
    c = cam_lerp(((3, 6.5, 12), (0, 4, 1)), ((2, 5.8, 8.5), (0, 4.4, 1)), t / d, (48, 42))
    e = env(INDOOR, sun_col=(0.7, 0.72, 0.8), amb_sky=(0.55, 0.57, 0.65), shadow_center=(0, 2, 0), shadow_size=16)
    k = min(1, t / 0.25)
    ov = [(ui.stamp('DECEMBER 5TH', bg=(40, 140, 70)), 540, 300, min(1, t / 0.2)),
          (ui.bank_card('£42.00', note='12 presents to buy'), 540, 640, k, 0.9 + 0.1 * eout(k)),
          sax_ov(0.35, t)]
    return dict(items=items, cam=c, env=e, ov=ov)

def s3(t, d, G):
    items = bedroom(t)
    root = M(T(0, 0, 1), Ry(0.1))
    think = t < d * 0.55
    if think:
        pose = dict(rarm=(2.2, -0.5), larm=(0.9, -0.6), hyaw=0.3, hpitch=-0.15, mouth='flat', look=(1, 1))
    else:
        pose = dict(larm=(1.4, 0.6), rarm=(1.4, 0.6), mouth='grin', eyes='happy')
    items += character(root, JAY, pose, t)
    c = cam((2.5, 5.5, 11), (0, 4.4, 1), 44)
    e = env(INDOOR, sun_col=(0.7, 0.72, 0.8), amb_sky=(0.55, 0.57, 0.65), shadow_center=(0, 2, 0), shadow_size=16)
    ov = [(ui.stamp('GIFT BUDGET: HUGS', bg=(240, 120, 20)), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=e, ov=ov)

def kitchen(t):
    items = room(floor=hexc('d9d4c8'), wall=hexc('f0e2b6'), wall2=hexc('e6d6a6'), w=24, d=20, h=12)
    items += [box(M(T(0, 1.8, -8.5), S(20, 3.6, 3)), hexc('7aa5c9'), 0, 0.15),
              box(M(T(0, 3.7, -8.5), S(20.4, 0.25, 3.2)), hexc('efefef')),
              box(M(T(0, 7.6, -9.6), S(20, 3, 0.8)), hexc('7aa5c9'), 0, 0.15),
              box(M(T(2, 1.6, -3), S(7, 3.2, 4)), hexc('b08560'), 0, 0.15)]
    return items

def s4(t, d, G):
    items = kitchen(t)
    socks = t > d * 0.62
    items += character(M(T(-1.9, 0, 5.4), Ry(1.2)), MUM, dict(larm=(0.3, 0.8) if not socks else (1.3, -0.2), rarm=(0.3, 0.8) if not socks else (1.3, -0.2),
                                                          talk=1.0 if (t < d * 0.35 or socks) else 0, mouth='smile',
                                                          rprop=(lambda h: [box(M(h, T(-0.6, -0.2, 0.8), S(1.4, 0.5, 0.5)), hexc('3fa34d'), 0.1),
                                                                            box(M(h, T(-0.6, -0.2, 0.8), S(0.6, 0.55, 0.55)), WHITE, 0.1)]) if socks else None), t)
    items += character(M(T(1.9, 0, 5.8), Ry(-1.4)), JAY, dict(mouth='flat' if not socks else 'sad', talk=0.8 if d * 0.35 < t < d * 0.6 else 0,
                                                             eyes='open' if not socks else 'tired'), t)
    c = cam((0, 6, 20), (0, 4.2, 5.6), 50)
    e = env(INDOOR, sun_col=(0.65, 0.62, 0.55), amb_sky=(0.55, 0.53, 0.48), shadow_center=(0, 2, 2), shadow_size=16)
    ov = [(ui.stamp('DECEMBER 10TH', bg=(40, 140, 70)), 540, 470, min(1, t / 0.2))]
    if socks: ov.append(sax_ov(0.45, t))
    return dict(items=items, cam=c, env=e, ov=ov)

def office(t):
    items = room(floor=hexc('7a8290'), wall=hexc('d9dde3'), wall2=hexc('cfd4da'), w=30, d=22, h=12)
    for x in (-9, 9):
        items += [box(M(T(x, 1.8, -6), S(7, 0.3, 3.5)), hexc('e8e8e8')), box(M(T(x, 0.9, -6), S(6.6, 1.8, 0.2)), hexc('9aa0a8')),
                  box(M(T(x, 3.4, -7), S(3, 2, 0.2)), (0.1, 0.1, 0.12)), box(M(T(x, 3.4, -6.88), S(2.7, 1.7, 0.05)), (0.3, 0.6, 0.9), 0.8, 0)]
    for i in range(12):  # tinsel
        cols = [hexc('d42a2a'), hexc('f5c518'), hexc('2e8b3a')]
        items.append(box(M(T(-14 + i * 2.5, 10.5 - 0.5 * math.sin(i), -10.6), Rz(0.4 * (i % 2 * 2 - 1)), S(2.6, 0.3, 0.3)), cols[i % 3], 0.4))
    items += tree_pine(12, -8, 0.8, lights=True, t=t)
    return items

def s5(t, d, G):
    items = office(t)
    give = t > d * 0.55
    items += character(M(T(-1.8, 0, 3), Ry(1.3)), JAY_SANTA, dict(rarm=(1.3, 0.2) if give else (0.3, 0), mouth='grin' if give else 'flat',
                                                                rprop=(lambda h: [cyl(M(h, T(0, -0.1, 0.7), S(0.8, 0.9, 0.8)), hexc('f3e6c8')),
                                                                                  box(M(h, T(0, 0.45, 0.7), S(0.06, 0.25, 0.06)), BLACK)]) if give else None), t)
    items += character(M(T(1.9, 0, 3.4), Ry(-1.3)), BOSS, dict(mouth='flat', brows='up' if give else None, eyes='open',
                                                             larm=(0.6, 0) if give else (0.1, 0)), t)
    items += crowd(t, 8, 0, -4, (12, 2), seed=33, dance=0.4, mood='smile', hats=lambda r: ('santa', hexc('d42a2a')) if r.random() < 0.5 else None)
    c = cam_lerp(((0, 6.5, 19), (0, 4, 2.5)), ((0.5, 6, 17), (0, 4.2, 3)), t / d, (50, 48))
    e = env(INDOOR, sun_col=(0.65, 0.65, 0.68), amb_sky=(0.58, 0.58, 0.62), shadow_center=(0, 2, 0), shadow_size=18)
    ov = [(ui.stamp('SECRET SANTA', bg=(200, 30, 40)), 540, 470, min(1, t / 0.2))]
    if give: ov.append((ui.label_tag('£10 LIMIT'), 540, 620, min(1, (t - d * 0.55) / 0.2)))
    return dict(items=items, cam=c, env=e, ov=ov)

def s6(t, d, G):
    items = lounge(t, tree=False)
    pull = min(1, t / (d * 0.6))
    jx = 6 - pull * 9
    items += character(M(T(jx, 0, 2), Ry(math.pi / 2), ), JAY, dict(walk=0.6 if pull < 1 else 0, lean=-0.3, larm=(1.0, -0.2), rarm=(1.0, -0.2),
                                                                  mouth='grin', phase=t * 5), t)
    # tree being dragged (tilted)
    tx = jx + 6.5
    tilt = 1.15 * (1 - ease((t - d * 0.6) / 0.5))
    tree_items = tree_pine(0, 0, 0.9, lights=False, star=False)
    for it in tree_items:
        m = M(T(tx, 0, 2), Rz(tilt), it[1])
        items.append((it[0], m, it[2], it[3], it[4]))
    angry = t > d * 0.45
    items += dog(M(T(-5, 0, 6.5), Ry(0.5 if not angry else -0.3)), t, mood='angry' if angry else 'happy', stick=angry, wag=0 if angry else 1)
    c = cam((0, 7, 22), (-1, 3.0, 3), 50)
    if angry:
        k = ease((t - d * 0.7) / 0.5)
        c = dict(eye=lerpv((0, 7, 22), (-3.6, 3.2, 11.5), k), target=lerpv((-1, 3.0, 3), (-5, 2.2, 6.5), k), fov=lerp(50, 40, k))
    ov = [(ui.stamp('DECEMBER 15TH', bg=(40, 140, 70)), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s7(t, d, G):
    k = min(1, t / (d * 0.5))
    e = env_mix(WINTER_DAY, NIGHT, ease(k))
    e.update(shadow_center=(0, 0, 0), shadow_size=30, lights=street_lights() if k > 0.6 else [])
    e['sun_dir'] = (-0.8 + k * 0.6, -0.5 - 0.5 * (1 - k), -0.4)
    items = snowy_street(t, night=k > 0.6, with_party=False) + snow(t, (0, 0, 0), 120)
    root = M(T(0, 0, -2), Ry(0.2))
    items += character(root, JAY, dict(rarm=(1.4, -0.2), mouth='shock' if k > 0.8 else 'open', eyes='wide' if k > 0.8 else 'open',
                                       talk=0.5 if k < 0.8 else 0, look=(0, 1) if k > 0.8 else (0, 0),
                                       rprop=lambda h: [box(M(h, T(0, -0.1, 0.6), S(1.2, 0.5, 0.9)), hexc('f2d39b')),
                                                        box(M(h, T(0, -0.1, 0.6), S(1.25, 0.15, 0.95)), hexc('5aa83e'))]), t)
    c = cam((3, 5, 9), (0, 4.4, -2), 46)
    ov = [(ui.stamp('DECEMBER 20TH  -  3:47 PM', bg=(30, 30, 40)), 540, 470, min(1, t / 0.2)), sax_ov(0.6, t)]
    return dict(items=items, cam=c, env=e, ov=ov)

def s8(t, d, G):
    x = -25 + t * 9
    items = ground(hexc('dfe6f0')) + road(10, 300, 10, snowy=True)
    shops = [('c0392b', 'f5c518'), ('2e86c1', 'ffffff'), ('27ae60', 'f39c12'), ('8e44ad', 'ffffff'), ('d35400', 'ffeaa7'), ('16a085', 'ffffff')]
    for i in range(10):
        a, b = shops[i % len(shops)]
        items += shopfront(-40 + i * 10, -4, hexc(a), hexc(b))
    root = M(T(x, 0, 3), Ry(math.pi / 2))
    items += character(root, JAY_SANTA, dict(walk=1.0, phase=t * 14, lean=0.3, mouth='pant', brows='angry'), t)
    for i in range(5):
        sx = 30 - ((t * 4 + i * 13) % 60)
        st = dict(shirt=hexc(['e64c4c', '4ca3e6', 'f0b429', '9b59d0', '57c25a'][i]), skin=[SKIN, SKIN2, YELLOW, SKIN3, SKIN][i], seed=40 + i)
        items += character(M(T(sx, 0, 5.5 + (i % 2) * 2), Ry(-math.pi / 2)), st,
                           dict(walk=0.8, mouth='flat', rprop=lambda h: [box(M(h, T(0, -0.6, 0), S(0.9, 1.2, 0.5)), hexc('f5f5f5'))]), t + i)
    items += snow(t, (x, 0, 0), 140)
    c = cam((x + 2, 5, 19), (x + 1, 3.6, 2), 48)
    ov = [(ui.stamp('DECEMBER 23RD', bg=(40, 140, 70)), 540, 470, min(1, t / 0.2))]
    e = env(WINTER_DAY, shadow_center=(x, 0, 2), shadow_size=24)
    return dict(items=items, cam=c, env=e, ov=ov, shake=0.04)

def s9(t, d, G):
    items = lounge(t)
    items += [box(M(T(0, 1.6, 4), S(7, 0.3, 4)), hexc('6b4a33')), box(M(T(0, 0.75, 4), S(6.4, 1.5, 3.4)), hexc('5b3d29'))]
    wrapped = ease((t - 0.5) / (d * 0.5))
    items += gift(M(T(0, 2.4, 5), Ry(0.3)), lerpv(hexc('c9a77a'), hexc('d42a2a'), wrapped), (0.95, 0.85, 0.2) if wrapped > 0.5 else hexc('c9a77a'), 1.2)
    items += character(M(T(0, 0, 1.5)), JAY, dict(larm=(1.2 + 0.2 * math.sin(t * 12), -0.3), rarm=(1.2 - 0.2 * math.sin(t * 12), -0.3),
                                                 hpitch=0.45, mouth='flat', sweat=True), t)
    c = cam_lerp(((0, 9, 12), (0, 3, 3)), ((0, 7.6, 9.5), (0, 3.4, 3)), t / d, (46, 40))
    ov = [(ui.stamp('CHRISTMAS EVE', bg=(200, 30, 40)), 540, 470, min(1, t / 0.2))]
    if t > d * 0.45: ov.append((ui.label_tag('TO: EVERYONE  -  1 HUG', bg=(255, 245, 225)), 540, 640, min(1, (t - d * 0.45) / 0.2)))
    ov.append(sax_ov(1.0, t))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.05 + 0.04 * t / d, vig=0.6)

FAMILY = [(MUM, (-4.8, 2.5), 0.2), (DAD, (-1.6, 2.0), 0.1), (NAN, (1.6, 2.0), -0.1), (SIS, (4.6, 2.5), -0.2)]

def family(t, pose_fn):
    out = []
    for i, (st, (x, z), yaw) in enumerate(FAMILY):
        out += character(M(T(x, 0, z), Ry(yaw)), st, pose_fn(i, st), t)
    return out

def s10(t, d, G):
    items = lounge(t)
    lid = ease((t - 0.4) / 0.5)
    def pf(i, st):
        return dict(larm=(1.1, -0.3), rarm=(1.1, -0.3), mouth='flat', eyes='open', hpitch=0.3)
    items += family(t, pf)
    for i, (st, (x, z), yaw) in enumerate(FAMILY):
        gx = x - math.sin(math.pi + yaw) * -1.6; gz = z - 1.8
        items += [box(M(T(x, 1.9, z + 1.6), S(1.3, 1.0, 1.3)), hexc('d42a2a'), 0, 0.1),
                  box(M(T(x, 2.5 + lid * 0.5, z + 1.6 + lid * 0.9), Rx(1.2 * lid), S(1.45, 0.3, 1.45)), hexc('d42a2a'), 0, 0.1)]
    c = cam_lerp(((0, 8.5, 18), (0, 3.4, 2.5)), ((0, 8, 15.5), (0, 3.6, 2.5)), t / d, (52, 48))
    return dict(items=items, cam=c, env=lounge_env(t), vig=0.5)

def s11(t, d, G):
    items = lounge(t)
    hug = ease((t - d * 0.38) / 0.8)
    nroot = M(T(lerp(1.6, 0.6, hug), 0, lerp(2.0, 3.6, hug)), Ry(-0.1 * (1 - hug)))
    items += character(nroot, NAN, dict(tear=True, mouth='grin' if hug > 0 else 'open', eyes='happy', larm=(1.4 * max(0.6, hug), 0.5), rarm=(1.4 * max(0.6, hug), 0.5)), t)
    for i, (st, (x, z), yaw) in enumerate(FAMILY):
        if st is NAN: continue
        hx = lerp(x, x * 0.5, hug); hz = lerp(z, 3.0 - abs(x) * 0.1, hug)
        items += character(M(T(hx, 0, hz), Ry(yaw * (1 + hug))), st, dict(larm=(1.3 * hug, 0.5), rarm=(1.3 * hug, 0.5), mouth='grin', eyes='happy' if hug > 0.5 else 'open'), t)
    items += character(M(T(-0.6, 0, lerp(8, 5.2, hug)), Ry(math.pi)), JAY_SANTA, dict(mouth='grin', eyes='happy', larm=(1.3 * hug + 0.3, 0.5), rarm=(1.3 * hug + 0.3, 0.5)), t)
    # floating hearts
    if hug > 0.3:
        for i in range(6):
            y = 6 + ((t * 1.5 + i * 0.5) % 3)
            items.append(box(M(T(-4 + i * 1.6, y, 2), Rz(math.pi / 4), S(0.5, 0.5, 0.2)), hexc('ff4f7a'), 0.6))
    c = cam_lerp(((4, 7.5, 19), (0, 4.2, 3.5)), ((3, 7, 16.5), (0, 4.4, 3.5)), t / d, (52, 48))
    ov = [sax_ov(max(0, 1 - hug * 1.2), t)] if hug < 0.85 else []
    return dict(items=items, cam=c, env=lounge_env(t, 1.2), ov=ov)

def s12(t, d, G):
    items = lounge(t)
    root = M(T(0, 0, 2))
    items += character(root, JAY_SANTA, dict(rarm=(2.7 + 0.3 * math.sin(t * 9), -0.4), mouth='grin', eyes='happy', talk=0.6), t)
    items += dog(M(T(2.8, 0, 3.5), Ry(-0.4)), t)
    c = cam((0, 5.5, 13), (0.8, 4.0, 2), 46)
    ov = [(ui.stamp('HUGS ARE FREE', bg=(200, 30, 40), size=96), 540, 470, min(1, t / 0.2), 1 + 0.2 * (1 - eout(t / 0.3)))]
    return dict(items=items, cam=c, env=lounge_env(t))

SHOTS = [
    dict(say="It's December first. Jayden wakes up, puts the Christmas music on, and feels amazing. But somewhere far away, very quietly... a saxophone starts playing.",
         fn=s1, sfx=lambda d, v: [(0, 'whoosh', 0.5)], sax=0.12),
    dict(say="December fifth. Jayden checks his bank account. Forty two pounds. Twelve people to buy presents for. The saxophones are getting louder.",
         cap="December 5th. Jayden checks his bank account. £42. Twelve people to buy presents for. The saxophones are getting louder.",
         fn=s2, sax=0.35, music=0.7, sfx=[(0, 'whoosh', 0.5), (0.3, 'notif', 0.6)]),
    dict(say="So he does the maths. Everyone's getting a hug this year. Hugs are free. Hugs are thoughtful. Hugs are... a budget.", fn=s3,
         sax=0.35, music=0.7, sfx=lambda d, v: [(d * 0.55, 'ding', 0.6)]),
    dict(say="December tenth. His mum asks what he wants for Christmas. He says, nothing. She goes, so you want socks.",
         cap="December 10th. His mum asks what he wants for Christmas. He says, nothing. She goes, so you want socks.",
         fn=s4, sax=0.45, music=0.6, sfx=lambda d, v: [(0, 'whoosh', 0.5), (d * 0.62, 'boom', 0.7)]),
    dict(say="Work Christmas party. Secret Santa. Jayden got his manager. The limit's ten quid. He bought a candle that smells like... wood.",
         fn=s5, music=1.0, sfx=lambda d, v: [(0, 'whoosh', 0.5), (d - 1.0, 'scratch', 0.7)]),
    dict(say="December fifteenth. His dog watches him drag an entire tree into the living room. The same dog who isn't allowed to bring in one stick. The dog is furious.",
         cap="December 15th. His dog watches him drag an entire tree into the living room. The same dog who isn't allowed to bring in one stick. The dog is furious.",
         fn=s6, sfx=lambda d, v: [(0, 'whoosh', 0.5), (d * 0.75, 'boom', 0.6)]),
    dict(say="December twentieth. It's dark by four. Jayden eats lunch, and it's basically tomorrow. The saxophones are getting louder.",
         cap="December 20th. It's dark by four. Jayden eats lunch, and it's basically tomorrow. The saxophones are getting louder.",
         fn=s7, sax=0.6, music=0.5, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="December twenty third. Every shop is out of everything. Jayden is sprinting down the high street like it's a boss fight. Huss. Huss. Huss.",
         cap="December 23rd. Every shop is out of everything. Jayden is sprinting down the high street like it's a boss fight. Huss. Huss. Huss.",
         fn=s8, music=1.1, sfx=lambda d, v: [(0, 'whoosh', 0.5)] + [(0.3 + i * 0.45, 'huss', 0.7) for i in range(int(d / 0.45))]),
    dict(say="Christmas Eve. He wraps an empty box. On the tag, he writes, one hug. The saxophones are deafening.", fn=s9,
         sax=1.0, music=0.2, sfx=[(0, 'riser', 0.6)]),
    dict(say="Christmas Day. Everyone opens their present. Empty box. One hug. Total silence.", fn=s10, music=0.0, pad=0.8,
         sfx=[(0.4, 'pop', 0.6), (0.5, 'pop', 0.5), (0.6, 'pop', 0.6)]),
    dict(say="Then his nan starts crying. Best present she's had in years. Suddenly the whole family is hugging. And the saxophones... finally stop.",
         fn=s11, music=1.4, sfx=lambda d, v: [(d * 0.38, 'ding', 0.6), (d - 1.2, 'boom', 0.4)]),
    dict(say="Hugs are free. Follow, before your bank account hears the saxophones too.", fn=s12, pad=1.2, music=1.2, sfx=[(0, 'pop', 0.7)]),
]
