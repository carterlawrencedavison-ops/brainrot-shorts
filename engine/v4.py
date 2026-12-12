"""Short 4 — The Jupiter Incident (2011): recovered black box tape."""
import math
from common import *
from lib2 import *
import ui

OUTFILE = 'Short 4 - The Jupiter Incident.mp4'
HOOK = 'THE JUPITER INCIDENT (2011)'
HOOK_BG = (20, 20, 28)
MUSIC = 'lofi'; BPM = 70; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 40
CAP_FIX = {'twenty eleven': '2011'}
HIGHLIGHT = ['jupiter!', 'jupiter.', 'keys!', 'keys', 'keys...', 'mo!', 'mo?', 'kev.', 'kev!', 'alive!', 'real.', 'attacking.', 'snacks.', 'crisps.', 'key.', 'dead.']

TY = dict(skin=SKIN2, shirt=hexc('2d6cdf'), pants=hexc('2b2f3a'), hair=(hexc('1a1a1a'), 'flat'), seed=1)
KEV = dict(skin=SKIN, shirt=hexc('3fae5a'), pants=hexc('3a3f4a'), hair=(hexc('c9772a'), 'spiky'), glasses=hexc('222222'), seed=2)
MO = dict(skin=SKIN3, shirt=hexc('f0a030'), pants=hexc('3a3f4a'), hair=(hexc('111111'), 'curly'), scale=1.15, seed=3)

def rec_ov(t, label='REC  11.27.2011'):
    on = (t * 1.5) % 1 < 0.6
    return [(ui.label_tag(('* ' if on else '  ') + label, bg=(20, 20, 20), fg=(255, 70, 70), size=40), 300, 160)]

SPACE = dict(sky_top=(0.0, 0.0, 0.02), sky_bot=(0.02, 0.02, 0.06), sun_dir=(-0.8, -0.3, -0.5), sun_col=(1.0, 0.92, 0.8),
             amb_sky=(0.12, 0.12, 0.18), amb_gnd=(0.08, 0.06, 0.05), fog=(0.0, 0.0, 0.02), fog_d=0.0006, shadow=False)

def s1(t, d, G):
    items = [box(M(T(0, -0.5, 0), S(30, 1, 30)), hexc('2a2a30'), 0, 0), box(M(T(0, 2.0, 0), S(8, 0.3, 5)), hexc('5a4030'))]
    items += [box(M(T(x, 1.0, z), S(0.4, 2, 0.4)), hexc('3a2a20')) for x in (-3.6, 3.6) for z in (-2.2, 2.2)]
    items += [box(M(T(0, 2.9, 0), Ry(0.3 + t * 0.05), S(2.6, 1.5, 1.8)), hexc('e8702a'), 0.1, 0.12),
              box(M(T(0, 2.9, 0), Ry(0.3 + t * 0.05), S(2.7, 0.2, 1.9)), hexc('333333'))]
    c = cam_lerp(((5, 7, 8), (0, 2.8, 0)), ((3, 5, 5), (0, 2.9, 0)), t / d, (50, 42))
    e = env(INDOOR, sun_col=(0.5, 0.45, 0.4), amb_sky=(0.15, 0.15, 0.2), lights=[((0, 7, 1), (1.4, 1.2, 0.9), 10)], shadow_center=(0, 2, 0), shadow_size=8)
    ov = rec_ov(t) + [(ui.stamp('RECOVERED TAPE #4', bg=(20, 20, 28)), 540, 640, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=e, ov=ov, vhs=1.0, vig=0.6)

def launchpad(t):
    items = ground(hexc('8a9a6a')) + [box(M(T(0, 0.3, 0), S(30, 0.6, 30)), hexc('9aa0a8'), 0, 0.1)]
    items += [box(M(T(-8, 10, -4), S(1.5, 20, 1.5)), hexc('d42a2a'))] + [box(M(T(-6, 4 + i * 4, -4), S(4, 0.4, 0.4)), hexc('d42a2a')) for i in range(4)]
    return items

def s2(t, d, G):
    items = launchpad(t) + rocket(M(T(0, 0.6, -6), S(1.4)), t, flame=False)
    poses = [dict(larm=(0.4, 1.0), rarm=(0.4, 1.0), mouth='grin'), dict(rarm=(2.8, 0.2), mouth='grin', eyes='happy'),
             dict(larm=(2.8, 0.3), rarm=(2.8, 0.3), mouth='open', jump=0.4 * abs(math.sin(t * 6)))]
    for i, (st, x) in enumerate(((TY, -3.2), (KEV, 0), (MO, 3.4))):
        items += character(M(T(x, 0.6, 4), Ry(-0.1 * x)), astro(st), poses[i], t)
    c = cam_lerp(((0, 4, 22), (0, 6, 0)), ((0, 4.5, 19), (0, 7, 0)), t / d, (52, 50))
    e = env(DAY, shadow_center=(0, 0, 2), shadow_size=20)
    return dict(items=items, cam=c, env=e, ov=rec_ov(t, 'LAUNCH DAY  11.27.2011'), vhs=0.7)

def s3(t, d, G):
    items = launchpad(t) + rocket(M(T(0, 0.6, -6), S(1.4)), t, flame=False)
    k = min(2, int(3 * t / d))
    who = [(TY, -3.2, 'COMMANDER TY'), (KEV, 0, 'KEV - THE PILOT'), (MO, 3.4, 'BIG MO')]
    for i, (st, x, _) in enumerate(who):
        p = dict(mouth='grin') if i != k else dict(mouth='grin', larm=(0.4, 1.0), rarm=(1.4, 0) if i == 2 else (0.4, 1.0))
        if i == 2:
            p['rprop'] = lambda h: [box(M(h, T(0, -0.2, 0.6), S(1.0, 1.4, 0.4)), hexc('e8c34a'), 0.1, 0.1)]
            p['mouth'] = 'grin'
        if i == 1: p['eyes'] = 'wide'
        items += character(M(T(x, 0.6, 4), Ry(-0.1 * x)), astro(st), p, t)
        tx = who[k][1]
    c = cam((tx * 0.9, 5.2, 13), (tx, 4.4, 4), 40)
    ov = rec_ov(t, 'CREW FILE') + [(ui.stamp(who[k][2], bg=(30, 100, 220)), 540, 470, 1.0, 1 + 0.2 * (1 - eout((t - k * d / 3) / 0.25)))]
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 0, 2), shadow_size=20), ov=ov, vhs=0.7)

def cabin_env(red=0.0):
    L = [((0, 10, 2), (0.9 + 0.6 * red, 0.9 - 0.6 * red, 0.95 - 0.6 * red), 22), ((0, 6, -6), (0.3, 0.5, 1.0), 10)]
    return env(INDOOR, sun_col=(0.35, 0.35, 0.4), amb_sky=(0.42 + 0.1 * red, 0.42 - 0.15 * red, 0.48 - 0.15 * red), lights=L,
               shadow_center=(0, 2, 0), shadow_size=14)

def window_view(t, keys=0, spread=10):
    # things visible through the window (placed behind the back wall opening)
    out = stars(120, 60, 3, t)
    out = [it for it in out if it[1][2, 3] < -20]
    if keys:
        out += key_swarm(t, (0, 6.5, -16), keys, spread, scale=0.8)
    return out

def s4(t, d, G):
    items, red = ship_interior(t)
    items += window_view(t)
    items += character(M(T(-4.5, 0, -2.6), Ry(math.pi)), astro(TY), dict(larm=(1.0, -0.2), rarm=(1.0, -0.2)), t)
    look = math.sin(t * 2.5)
    worried = t > d * 0.55
    items += character(M(T(1.0, 0, 1.0), Ry(0.4 + (0.8 * look if worried else 0))), astro(KEV),
                       dict(mouth='flat' if worried else 'grin', eyes='wide' if worried else 'open', hyaw=0.5 * look if worried else 0,
                            larm=(0.6, 0.6) if worried else None, rarm=(0.6, 0.6) if worried else None), t)
    items += character(M(T(5, 0, -0.5), Ry(-0.6)), astro(MO), dict(rarm=(1.6, -0.3), mouth='open', talk=0.5,
                                                                   rprop=lambda h: [box(M(h, T(0, -0.2, 0.6), S(1.0, 1.4, 0.4)), hexc('e8c34a'), 0.1, 0.1)]), t)
    c = cam_lerp(((2, 6.8, 14), (0, 4.2, -2)), ((3, 6.5, 11.5), (0.5, 4.5, -1)), t / d, (52, 48))
    return dict(items=items, cam=c, env=cabin_env(), ov=rec_ov(t, 'DAY 1  CABIN CAM'), vhs=0.5)

def s5(t, d, G):
    items, red = ship_interior(t)
    n = int(8 + 40 * min(1, t / (d * 0.6)))
    items += window_view(t, n, 9)
    items += key_swarm(t, (0, 6.5, -12), n // 3, 6, seed=11, scale=1.2)
    for st, x in ((TY, -3), (KEV, 0), (MO, 3)):
        items += character(M(T(x, 0, 1.5), Ry(math.pi)), astro(st), dict(eyes='wide', mouth='shock'), t)
    c = cam_lerp(((0, 9, 8), (0, 6.2, -10)), ((0, 9, 6), (0, 6.5, -10)), t / d, (55, 50))
    return dict(items=items, cam=c, env=cabin_env(), ov=rec_ov(t, 'CABIN CAM'), vhs=0.6, shake=0.03)

def s6(t, d, G):
    items, red = ship_interior(t, alarm=1)
    items += window_view(t, 48, 8)
    items += key_swarm(t * 1.5, (0, 6, 0), 10, 5, seed=7, scale=0.7, angry=True)
    spray = t > 0.4
    tyr = M(T(-1.5, 0, 2.5), Ry(math.pi - 0.3))
    items += character(tyr, astro(TY), dict(larm=(1.4, -0.2), rarm=(1.4, -0.2), brows='angry', mouth='open',
                                            rprop=lambda h: [cyl(M(h, T(0, 0, 0.5), Rx(1.2), S(0.7, 1.6, 0.7)), hexc('d42a2a'))]), t)
    if spray:
        for i in range(14):
            age = (t * 3 + i / 14) % 1
            items.append(ball(M(tyr, T(-1.2 + math.sin(i) * 0.4 * age, 3.4 + age * 1.5, 2 + age * 6), S(0.4 + age * 1.6)), (0.95, 0.95, 0.98), 0.5))
    items += character(M(T(4, 0, 0.5), Ry(math.pi + 0.5)), astro(KEV), dict(eyes='wide', mouth='shock', larm=(2.6, 0.4), rarm=(2.6, 0.4)), t)
    c = cam((5, 6, 13), (-0.5, 5, -1), 50)
    return dict(items=items, cam=c, env=cabin_env(red), ov=rec_ov(t, 'ALARM'), vhs=0.8, shake=0.06)

def s7(t, d, G):
    k = ease(t / d)
    sx, sy, sz = lerp(-30, 10, k), lerp(20, -5, k), lerp(-40, -110, k)
    items = stars(220, 220, 9, t) + jupiter((30, -10, -170), 70, t * 0.05)
    items += rocket(M(T(sx, sy, sz), Rz(-1.0 - 0.3 * k), Rx(0.3 * math.sin(t * 6)), S(1.2)), t)
    items += key_swarm(t, (sx, sy, sz), 30, 16, scale=1.2)
    c = cam((sx - 14 + 4 * k, sy + 6, sz + 30), (sx + 2, sy, sz - 4), 50)
    return dict(items=items, cam=c, env=SPACE, ov=rec_ov(t, 'EXTERIOR CAM'), vhs=0.8, shake=0.05 + 0.1 * k)

def s8(t, d, G):
    items = [box(M(T(0, -0.5, 0), S(40, 1, 30)), hexc('3a3f4a'), 0, 0), box(M(T(0, 8, -12), S(40, 16, 1)), hexc('283048'), 0, 0)]
    items += [box(M(T(0, 8, -11.4), S(22, 9, 0.2)), (0.4, 0.4, 0.45), 0.9, 0)]
    for i, x in enumerate((-6, 0, 6)):
        items += [box(M(T(x, 1.6, -3), S(4.6, 3.2, 2)), hexc('2a2f3a'))]
        st = dict(shirt=hexc(['f2f2f2', 'd0d6e0', 'f2f2f2'][i]), tie=hexc('2a2a6a'), skin=[SKIN, SKIN2, YELLOW][i],
                  hair=[(hexc('555555'), 'flat'), None, (hexc('3a2a1d'), 'bun')][i], seed=50 + i)
        items += character(M(T(x, 0, -0.6), Ry(math.pi)), st, dict(hpitch=0.3, larm=(0.9, -0.2), rarm=(0.9, -0.2)), t)
    c = cam_lerp(((0, 7, 14), (0, 6, -8)), ((0, 6.5, 11), (0, 6.5, -8)), t / d, (52, 48))
    e = env(INDOOR, sun_col=(0.3, 0.3, 0.35), amb_sky=(0.3, 0.3, 0.38), lights=[((0, 8, -9), (0.6, 0.6, 0.7), 18)], shadow=False)
    ov = [(ui.stamp('SIGNAL LOST', bg=(200, 30, 30), size=100), 540, 470, 1.0 if (t * 2) % 1 < 0.7 else 0.4)]
    return dict(items=items, cam=c, env=e, ov=ov, vhs=1.6, vig=0.6)

def s9(t, d, G):
    k = ease(t / (d * 0.5))
    py = lerp(30, 2.5, k)
    items = ground(hexc('7fbf5a')) + [box(M(T(0, 0.02, 0), S(10, 0.05, 10)), hexc('6aa84a'), 0, 0)]
    items += escape_pod(M(T(0, py, 0), Rz(0.2 * (1 - k))))
    # parachute
    if k < 1:
        items += [box(M(T(0, py + 8, 0), S(9, 1.2, 9)), hexc('e8702a'), 0.1, 0.4)]
    if t > d * 0.5:
        mo = M(T(3.5, 0, 3), Ry(-0.4))
        items += character(mo, astro(MO), dict(rarm=(1.5, -0.3), hpitch=0.1, mouth='open', talk=0.6,
                                                rprop=lambda h: [box(M(h, T(0, -0.2, 0.6), S(1.0, 1.4, 0.4)), hexc('e8c34a'), 0.1, 0.1)]), t)
    c = cam((6, 5, 18), (1, lerp(12, 4, k), 0), 50)
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 0, 0), shadow_size=16), ov=rec_ov(t, 'NEWS FOOTAGE'), vhs=0.6)

def s10(t, d, G):
    items = room(floor=hexc('3a3f4a'), wall=hexc('1f2433'), wall2=hexc('1f2433'), w=24, d=20, h=12)
    items += [box(M(T(0, 2.3, 2), S(6, 0.3, 3)), hexc('5a4030'))] + [box(M(T(x, 1.1, 2), S(0.3, 2.2, 0.3)), hexc('3a2a20')) for x in (-2.7, 2.7)]
    items += [cyl(M(T(0.8, 2.9, 2.8), S(0.3, 1.0, 0.3)), hexc('222222')), ball(M(T(0.8, 3.5, 2.8), S(0.5)), hexc('333333'))]
    stare = t < d * 0.55
    items += character(M(T(0, 0, -0.2)), MO, dict(SIT_POSE, eyes='wide' if stare else 'open', mouth='flat',
                                                  talk=0 if stare else 0.6, look=(0, 0)), t)
    k = ease(t / d)
    c = dict(eye=(0, 5.4, lerp(11, 6.2, k)), target=(0, 5.0, 0), fov=lerp(44, 36, k))
    e = env(INDOOR, sun_col=(0.4, 0.38, 0.35), amb_sky=(0.25, 0.25, 0.3), lights=[((2, 7, 5), (1.2, 1.1, 0.9), 12)], shadow_center=(0, 2, 0), shadow_size=10)
    return dict(items=items, cam=c, env=e, ov=rec_ov(t, 'INTERVIEW  2012'), vhs=0.7, vig=0.6)

SIT_POSE = dict(lleg=-1.5, rleg=-1.5, jump=-0.7, larm=(0.9, 0), rarm=(0.9, 0))

def jup_surface(t):
    items = [box(M(T(0, -0.5, 0), S(400, 1, 400)), hexc('c98a55'), 0, 0)]
    for i in range(14):
        x = -60 + i * 9; z = -30 - (i % 3) * 15
        items.append(box(M(T(x, 2, z), Ry(i), S(6, 4 + (i % 4) * 2, 6)), hexc(['b07a4a', 'd9a066', '9c5a33'][i % 3]), 0, 0.4))
    for i in range(5):  # swirling storm clouds in sky
        a = t * 0.3 + i * 1.3
        items.append(box(M(T(math.cos(a) * 40, 35 + i * 3, -60 + math.sin(a) * 20), Ry(a), S(24, 3, 8)), hexc(['e8c9a0', 'c0502e', 'f0d8b8'][i % 3]), 0.4, 0.5))
    return items

JUP = dict(sky_top=(0.55, 0.32, 0.18), sky_bot=(0.92, 0.72, 0.5), sun_dir=(-0.5, -0.8, -0.4), sun_col=(1.0, 0.85, 0.65),
           amb_sky=(0.55, 0.42, 0.32), amb_gnd=(0.35, 0.22, 0.15), fog=(0.9, 0.7, 0.5), fog_d=0.008)

def s11(t, d, G):
    items = jup_surface(t)
    z = 10 - t * 2.5
    items += character(M(T(0, 0, z), Ry(math.pi)), astro(MO), dict(walk=0.8, phase=t * 6, mouth='flat', brows='angry'), t)
    items += escape_pod(M(T(-6, 2.5, 14)))
    c = cam((4, 6, z + 13), (0, 4, z - 6), 52)
    return dict(items=items, cam=c, env=env(JUP, shadow_center=(0, 0, z), shadow_size=24), ov=rec_ov(t, 'JUPITER  2026'), vhs=0.4)

def key_house(m):
    out = []
    for i in range(6):
        for j in range(4):
            out += key_shape(M(m, T(-5 + i * 2, 1.8 + j * 3, 0), Rz(0.2 * ((i + j) % 2))), [hexc('f2c94c'), hexc('c0c6cc'), hexc('d98c4a')][(i + j) % 3])
    out += [box(M(m, T(0, 13.5, -1), Rz(0.0), S(13, 1, 4)), hexc('f2c94c'), 0.25, 0.1),
            box(M(m, T(0, 1.5, 0.3), S(2, 3, 0.2)), hexc('5a3a20'))]
    return out

def s12(t, d, G):
    items = jup_surface(t) + key_house(M(T(0, 0, -8)))
    items += character(M(T(-3, 0, 0), Ry(0.3)), dict(TY, shirt=hexc('a0a0a0')), dict(rarm=(2.7 + 0.3 * math.sin(t * 8), -0.4), mouth='grin', eyes='happy'), t)
    items += character(M(T(3, 0, 0.5), Ry(-0.3)), dict(KEV, shirt=hexc('a0a0a0')), dict(larm=(2.7 + 0.3 * math.sin(t * 8 + 1), -0.4), mouth='grin'), t)
    items += [box(M(T(0, 1.2, 2.5), S(2.5, 2.4, 1.6)), hexc('333333')), box(M(T(0, 2.5, 2.5), S(2.3, 0.1, 1.4)), (1.0, 0.4, 0.1), 0.8, 0)]
    items += character(M(T(0, 0, 9), Ry(math.pi)), astro(MO), dict(eyes='wide', mouth='shock'), t)
    c = cam_lerp(((6, 9, 21), (0, 5, -2)), ((4.5, 8.5, 19), (0, 5.2, -2)), t / d, (52, 50))
    return dict(items=items, cam=c, env=env(JUP, shadow_center=(0, 0, 0), shadow_size=22), ov=rec_ov(t, 'JUPITER  2026'), vhs=0.4)

def s13(t, d, G):
    items = jup_surface(t) + rocket(M(T(4, 0, -6), S(1.4)), t, flame=False)
    items += [box(M(T(-1, 0.5, -1), Ry(i), S(1.2, 1, 1.2)), hexc('f2c94c'), 0.25, 0.2) for i in range(0)]
    import random as _r
    rng = _r.Random(3)
    for i in range(30):
        items += key_shape(M(T(rng.uniform(-3, 4), 0.15, rng.uniform(-3, 2)), Rx(math.pi / 2), Rz(rng.uniform(0, 6)), S(0.5)), hexc(rng.choice(['f2c94c', 'c0c6cc', 'd98c4a'])))
    tries = int(t * 2.2)
    kv = dict(KEV, shirt=hexc('a0a0a0'))
    items += character(M(T(1.5, 0, -1.2), Ry(math.pi / 2 + 0.3)), kv, dict(rarm=(1.5 + 0.15 * math.sin(t * 14), 0.1), brows='angry', mouth='flat',
                                                                       rprop=lambda h: key_shape(M(h, T(0, 0, 0.5), Rx(1.4), S(0.35)))), t)
    c = cam_lerp(((7, 5.5, 9), (1.5, 4, -1.5)), ((6, 5, 7.5), (1.5, 4.2, -1.5)), t / d, (48, 44))
    ov = rec_ov(t, 'JUPITER  2026') + [(ui.label_tag(f'KEYS TRIED: {1846 + tries}', bg=(255, 255, 255)), 540, 470)]
    return dict(items=items, cam=c, env=env(JUP, shadow_center=(0, 0, 0), shadow_size=16), ov=ov, vhs=0.4)

def s14(t, d, G):
    items = stars(220, 220, 9, t) + jupiter((0, -5, -150), 60, t * 0.06)
    items += key_swarm(t * 0.5, (0, 10, -60), 30, 25, scale=1.5)
    c = cam((0, 0, 20), (0, 0, -100), 55)
    ov = rec_ov(t) + [(ui.stamp('END OF TAPE', bg=(20, 20, 28), size=100), 540, 470, min(1, t / 0.3))]
    return dict(items=items, cam=c, env=SPACE, ov=ov, vhs=1.2, vig=0.6)

SHOTS = [
    dict(say="[drama] This tape was recovered in twenty eleven. | [whisper] Nobody was ever supposed to hear it.", fn=s1,
         music=0.4, sfx=[(0, 'boom', 0.6), (0.2, 'snap', 0.5)]),
    dict(say="[n] Three guys. One rocket. [up] One mission. [hype] Jupiter!", fn=s2, music=1.1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Commander Ty was the brains. [fast] Kev was the pilot, even though he failed his driving test four times. [n] And Big Mo? [flat] Mo was there for the snacks.",
         fn=s3, sfx=lambda d, v: [(0, 'pop', 0.6), (d / 3, 'pop', 0.6), (2 * d / 3, 'pop', 0.6)]),
    dict(say="[up] Day one went perfect. [n] They passed the moon, waved at Mars, [q] and then Kev asked the question. [whisper] Has anyone... seen the keys?",
         fn=s4, sfx=lambda d, v: [(d - 1.6, 'riser', 0.5)]),
    dict(say="[drama] Outside the window, something was floating. [hype] Keys! [up] Hundreds of them! [fast] Car keys, house keys, and that one key nobody knows what it opens!",
         fn=s5, music=0.3, sfx=[(0, 'boom', 0.8)]),
    dict(say="[drama] The keys attacked. [n] Ty tried to fight them off with a fire extinguisher. [flat] It did not work.", fn=s6,
         music=0.6, sfx=lambda d, v: [(0, 'buzz', 0.6), (0.6, 'buzz', 0.6), (1.2, 'buzz', 0.6), (d - 1.3, 'sad_trombone', 0.5)]),
    dict(say="[n] Kev tried to steer away, [hype] but he steered straight into Jupiter! [flat] Classic Kev.", fn=s7,
         music=0.8, sfx=[(0, 'whoosh', 0.6), (1.5, 'boom', 0.7)]),
    dict(say="[drama] The signal went dead. | [sad] Everyone back home thought the crew was gone forever.", fn=s8, music=0.0,
         sfx=[(0, 'power_down', 0.6)]),
    dict(say="[up] But one man made it back. [hype] Big Mo! [n] Floating home in an escape pod, [flat] still eating crisps.", fn=s9,
         music=1.2, sfx=[(0, 'riser', 0.4), (1.6, 'cheer', 0.6)]),
    dict(say="[q] Everyone asked him, what happened up there? [n] Mo just stared at the wall for a full minute, [whisper] and said... the keys. | [drama] They're not attacking.",
         fn=s10, music=0.0, sfx=lambda d, v: [(d - 1.6, 'boom', 0.7)]),
    dict(say="[n] So this year, Mo went back to Jupiter. Alone. To find his crew. [q] And guess what he found?", fn=s11, music=0.9,
         sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[hype] Ty and Kev! Alive! [n] Living on Jupiter, [punch] in a house made of keys.", fn=s12, music=1.2,
         sfx=[(0, 'cheer', 0.7), (0.1, 'pop', 0.6)]),
    dict(say="[q] So why didn't they come home? [flat] Kev locked the rocket. [punch] And he still can't find the right key.", fn=s13, music=0.8,
         sfx=lambda d, v: [(d - 1.2, 'sad_trombone', 0.7)]),
    dict(say="[n] Comment if you think the tape is real. [whisper] Mo says it is.", fn=s14, pad=1.3, music=0.5, sfx=[(0, 'snap', 0.5)]),
]
