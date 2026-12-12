"""Short 15 — Huss Huss Huss Part 2: while they're out partying btw (New Year's Eve)."""
import math, random
from common import *
from lib2 import *
import ui
from v1 import DEV, P, dev_dribbling, night_env, party_room, party_env
from v9 import shopper_style

OUTFILE = 'Short 15 - Huss Huss Huss Part 2.mp4'
HOOK = 'HUSS HUSS HUSS: PART 2'
HOOK_BG = (108, 53, 232)
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.18
EXPRESSIVE = True; SEED = 150
CAP_FIX = {'three hundred': '300', 'four hundred': '400'}
HIGHLIGHT = ['huss.', 'huss', 'dev', 'dev?', 'partying,', 'balls!', 'swish.', 'outside!', 'him.', 'nine.', 'snow.', 'three.']

def fireworks(t, n=5, seed=4, base=(0, 30, -40)):
    rng = random.Random(seed); out = []; L = []
    for i in range(n):
        per = rng.uniform(1.4, 2.4); off = rng.uniform(0, per)
        age = (t + off) % per
        cx = base[0] + rng.uniform(-30, 30); cy = base[1] + rng.uniform(-6, 10); cz = base[2] + rng.uniform(-10, 10)
        col = rng.choice([(1, .3, .3), (.3, 1, .4), (1, .85, .2), (.4, .6, 1), (1, .4, 1)])
        if age < 0.35:
            out.append(box(M(T(cx, cy - 20 * (1 - age / 0.35), cz), S(0.4, 1.5, 0.4)), (1, .9, .6), 1.0, 0))
        else:
            k = (age - 0.35) / (per - 0.35)
            r = 2 + 9 * eout(k)
            for j in range(14):
                a = 2 * math.pi * j / 14
                out.append(box(M(T(cx + math.cos(a) * r, cy + math.sin(a) * r - 3 * k * k, cz), S(0.7 * (1 - k) + 0.1)), col, 1.0, 0))
            if k < 0.4: L.append(((cx, cy, cz), tuple(c * 2 for c in col), 60))
    return out, L

def two_ball(root, t):
    pose, y = dribble_pose(t, P, 1.0, mouth='pant', brows='angry')
    y2, _ = dribble(t + P / 2, P, 1.0)
    pose['larm'] = (0.6 + 0.2 * (y2 - 0.55), -0.05)
    out = character(root, DEV, pose, t) + ball_at(root, y) + ball_at(root, y2, side=-1.5)
    return out

def s1(t, d, G):
    root = M(T(0, 0, 4), Ry(0.35))
    items = snowy_street(t) + court(0, 4) + dev_dribbling(root, t) + snow(t)
    c = cam_lerp(((10, 9, 30), (0, 5, -6)), ((4, 5.5, 16), (0, 3.6, 2)), t / d, (52, 46))
    ov = [(ui.stamp("NEW YEAR'S EVE", bg=(30, 30, 40), size=90), 540, 640, min(1, (t - d * 0.4) / 0.2))] if t > d * 0.4 else []
    return dict(items=items, cam=c, env=night_env(party_lights(t, 0, -22)), ov=ov)

def txt_ov(t):
    return [(ui.label_tag("while they're out partying btw", bg=(255, 255, 255), size=50), 540, 300, min(1, t / 0.2))]

def s2(t, d, G):
    root = M(T(0, 0, 4), Ry(-0.2))
    items = snowy_street(t) + court(0, 4) + two_ball(root, t) + snow(t)
    c = cam((5.5 - t * 0.2, 3.0, 15 - t * 0.4), (0.2, 3.0, 4), 44)
    return dict(items=items, cam=c, env=night_env(), ov=txt_ov(t))

def s3(t, d, G):
    pu = 0.5 + 0.5 * math.sin(t * 6)
    root = M(T(0, 0.55 + 0.6 * pu, 4), Ry(math.pi / 2), Rx(math.pi / 2 - 0.12), T(0, -2.0, 0))
    items = snowy_street(t) + court(0, 4) + snow(t)
    items += character(root, DEV, dict(larm=(math.pi - 0.3 * pu, 0.0), rarm=(math.pi - 0.3 * pu, 0.0), mouth='pant', brows='angry', hpitch=-0.6), t)
    c = cam((2.5, 4.5, 17), (2.0, 1.0, 4), 40)
    n = 300 + int(t / d * 120)
    ov = txt_ov(t) + [(ui.label_tag(f'PRESS UPS: {n if t < d * 0.75 else "9?"}', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 440)]
    return dict(items=items, cam=c, env=night_env(), ov=ov)

def s4(t, d, G):
    sg = t / d
    root = M(T(4, 0, 4), Ry(math.pi / 2))
    shoot = sg > 0.7
    k = ease((sg - 0.7) / 0.25)
    items = snowy_street(t) + court(0, 4) + snow(t)
    items += character(root, DEV, dict(rarm=(2.8, 0.1) if shoot else (1.2, 0.2), larm=(2.6, -0.2) if shoot else (1.2, -0.2), mouth='flat', brows='angry',
                                       jump=0.6 * math.sin(math.pi * min(1, k * 2)) if shoot else 0), t)
    # ball arc to the hoop at x=12.8
    if shoot:
        bx = lerp(5.2, 12.8 - 1.2, k); by = 5.0 + 5.5 * math.sin(math.pi * k * 0.85) + 3.2 * k
        bx = lerp(5.2, 11.6, k); by = lerp(5.0, 8.4, k) + 4.0 * math.sin(math.pi * k)
        items += basketball(M(T(bx, by, 4), S(1.0)))
    else:
        items += basketball(M(root, T(0, 4.6, 0.8)))
    c = cam((-1.5, 6, 20), (7, 5, 4), 52)
    e = night_env()
    ov = txt_ov(t)
    if sg > 0.95 or (shoot and k >= 0.99):
        ov.append((ui.stamp('SWISH', bg=(40, 170, 70), size=110), 540, 640))
    return dict(items=items, cam=c, env=e, ov=ov, vig=0.6)

def s5(t, d, G):
    root = M(T(0, 0, 4), Ry(-0.2))
    items = snowy_street(t) + court(0, 4) + snow(t)
    items += character(root, DEV, dict(rarm=(1.3, -0.2), larm=(0.2, 0), hpitch=0.3, mouth='flat', rprop=phone_prop((0.9, 0.95, 1.0))), t)
    items += basketball(M(root, T(-1.2, 0.5, 0.8)))
    c = cam((4.5, 6.5, 13), (0, 4.6, 4), 46)
    n = 2 if t < d * 0.7 else 3
    msgs = [('l', 'NEW YEARS PARTY AT TYLERS'), ('l', 'dev are you coming??'), ('r', 'huss')][:n]
    chat = ui.phone_chat('Town Group Chat', '¶'.join(f'{a}§{b}' for a, b in msgs))
    return dict(items=items, cam=c, env=night_env(), ov=[(chat, 540, 560, 1.0, 0.9)], cap_y=1660)

def party_house_scene(t, dev_t=None, crowd_out=0.0, n=30):
    items = snowy_street(t) + court(0, 4) + snow(t)
    fw, L = fireworks(t)
    items += fw
    rng = random.Random(7)
    for i in range(n):
        st = shopper_style(rng, i)
        if rng.random() < 0.4: st['hat'] = ('santa', hexc('d42a2a'))
        hx = rng.uniform(-6, 6); hz = -26 + rng.uniform(-1, 1)
        tx = rng.uniform(-11, 11); tz = rng.uniform(-3, 10)
        if abs(tx) < 3.5 and abs(tz - 4) < 3.5: tx += 7 if tx >= 0 else -7
        k = ease(crowd_out * 1.3 - i / n * 0.3)
        x, z = lerp(hx, tx, k), lerp(hz, tz, k)
        if k <= 0.02: continue
        pose = dict(walk=1.0 if 0.02 < k < 0.98 else 0, phase=t * 9 + i, mouth='grin')
        root = M(T(x, 0, z), Ry(rng.uniform(-0.6, 0.6)))
        if k >= 0.98:
            p2, y = dribble_pose(t + i * 0.13, P, 0.9, mouth='pant')
            items += character(root, st, p2, t + i) + ball_at(root, y)
        else:
            items += character(M(T(x, 0, z), Ry(math.atan2(tx - hx, tz - hz))), st, pose, t + i)
    return items, L

def s6(t, d, G):
    items, L = party_house_scene(t)
    root = M(T(0, 0, 4), Ry(math.pi))
    items += dev_dribbling(root, t)
    sg = t / d
    if sg < 0.55:
        c = cam_lerp(((0, 14, 34), (0, 18, -30)), ((0, 12, 30), (0, 16, -30)), sg / 0.55, (55, 52))
    else:
        c = cam((0, 6, -6), (0, 3.6, 4), 46)
    e = night_env(party_lights(t, 0, -22) + L)
    return dict(items=items, cam=c, env=e, flash=0.15 * (math.sin(t * 9) > 0.95))

def s7(t, d, G):
    items, L = party_house_scene(t, crowd_out=min(1, max(0, (t - d * 0.35) / (d * 0.65))))
    root = M(T(0, 0, 4), Ry(math.pi))
    items += dev_dribbling(root, t)
    c = cam((6, 10, 26), (0, 3, -8), 50)
    return dict(items=items, cam=c, env=night_env(party_lights(t, 0, -22) + L))

def s8(t, d, G):
    items, L = party_house_scene(t, crowd_out=1.0)
    root = M(T(0, 0, 4), Ry(0.2))
    items += dev_dribbling(root, t)
    c = orbit((0, 0, 4), 22, 9, t * 0.18, 50, th=3)
    return dict(items=items, cam=c, env=night_env(party_lights(t, 0, -22) + L), shake=0.02)

def s9(t, d, G):
    items, L = party_house_scene(t, crowd_out=1.0, n=22)
    root = M(T(0, 0, 4), Ry(0.2))
    pose, y = dribble_pose(t, P, 1.0, mouth='grin', eyes='happy')
    items += character(root, DEV, pose, t) + ball_at(root, y)
    c = cam_lerp(((3, 5.5, 13), (0, 4.2, 4)), ((2.5, 5.2, 11), (0, 4.4, 4)), t / d, (46, 42))
    return dict(items=items, cam=c, env=night_env(party_lights(t, 0, -22) + L))

def s10(t, d, G):
    fw, L = fireworks(t, 7, 9, (0, 28, -30))
    root = M(T(0, 0, 4), Ry(0.3))
    items = snowy_street(t) + court(0, 4) + dev_dribbling(root, t) + snow(t) + fw
    c = cam((5, 5, 15), (0, 6, 3), 50)
    ov = [(ui.stamp('PART 3?', bg=(108, 53, 232), size=110), 540, 470, min(1, t / 0.2), 1 + 0.3 * (1 - eout(t / 0.3)))]
    return dict(items=items, cam=c, env=night_env(L), ov=ov)

def drib(gain=0.8, start=0.0, period=None):
    def f(d, v):
        return thuds(period or P, start, d, 0, gain)
    return f

def comb(*fs):
    def f(d, v):
        out = []
        for x in fs: out += x(d, v) if callable(x) else x
        return out
    return f

SHOTS = [
    dict(say="[n] Remember Dev? The guy who never goes to the party? [fast] He dropped forty points and still didn't go. [up] Well, it's New Year's Eve. [flat] And Dev has a new plan.", fn=s1,
         sfx=comb(drib(0.6), [(0, 'whoosh', 0.5)])),
    dict(say="[n] While they're out partying, [drama] Dev is learning to dribble, [hype] with two basketballs!", fn=s2,
         sfx=lambda d, v: thuds(P / 2, 0, d, 0, 0.8)),
    dict(say="[n] While they're out partying, [up] Dev is doing press ups in the snow. [fast] Three hundred. Four hundred. [flat] He lost count at nine.", fn=s3,
         sfx=[(0.2 + i * 1.05, 'huss', 0.7) for i in range(9)]),
    dict(say="[n] While they're out partying, [up] Dev is practising free throws. [drama] At midnight. In the dark. [n] He can't even see the hoop. | [hype] Swish.", fn=s4,
         music=0.4, sfx=lambda d, v: [(d * 0.7, 'whoosh', 0.6), (d * 0.95, 'cheer', 0.5)]),
    dict(say="[n] Then his phone buzzes. [up] It's the town group chat. [q] Dev, are you coming to the New Year's party? [flat] Dev types, huss.", fn=s5,
         sfx=lambda d, v: [(0.1, 'notif', 0.7), (d * 0.35, 'notif', 0.6), (d * 0.7, 'pop', 0.5)]),
    dict(say="[n] Midnight. Fireworks go off. Everyone's hugging and singing. [drama] And through the window, [whisper] they see Dev. Still dribbling. In the snow.", fn=s6,
         music=1.2, sfx=lambda d, v: [(0.2 + k * 0.7, 'boom', 0.35) for k in range(int(d / 0.7))] + thuds(P, d * 0.55, d, d * 0.55, 0.8)),
    dict(say="[n] The whole party goes quiet. [up] Then, one by one, [hype] they all come outside!", fn=s7, music=0.8, sfx=lambda d, v: [(d * 0.35, 'door', 0.6), (d * 0.5, 'cheer', 0.6)]),
    dict(say="[n] Forty people. All dribbling. All in the snow. [fast] Someone's nan is dribbling. [drama] Huss. Huss. Huss.", fn=s8, music=0.5,
         sfx=lambda d, v: thuds(P / 3, 0, d, 0, 0.6) + [(d - 2.2 + i * 0.6, 'huss', 0.9) for i in range(3)]),
    dict(say="[n] Dev looks around, and for the first time ever, [up] he's at the party. [punch] The party just came to him.", fn=s9, music=1.2, sfx=drib(0.6)),
    dict(say="[up] Happy New Year from Dev. [whisper] He's still dribbling. [n] Follow for part three.", fn=s10, pad=1.8, music=1.0,
         sfx=comb(drib(0.7), [(0, 'pop', 0.6), (0.5, 'boom', 0.4)])),
]
