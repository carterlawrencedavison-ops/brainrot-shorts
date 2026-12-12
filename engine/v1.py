"""Short 1 — 'In this town everybody goes out partying… except Dev' (Huss Huss Huss)."""
import math
from common import *
import ui

OUTFILE = 'Short 1 - Huss Huss Huss.mp4'
HOOK = 'HE NEVER GOES TO THE PARTY'
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.2
HIGHLIGHT = ['huss', 'huss.', 'dev', 'forty', 'forty!', 'partying.', 'corner.', 'except', 'silent.', 'floor.', 'you']

DEV = dict(skin=SKIN3, shirt=hexc('6c35e8'), stripe=hexc('f5c518'), pants=hexc('6c35e8'), shoes=WHITE,
           hat=('headband', WHITE), hair=(hexc('111111'), 'flat'), seed=1)
NEIGH = dict(skin=SKIN, shirt=hexc('9aa3ad'), hair=(hexc('7a7a7a'), 'flat'), seed=4)

P = 0.46

def night_env(lights=(), **kw):
    e = env(NIGHT, lights=list(lights) + street_lights(), shadow_center=(0, 0, 0), shadow_size=34)
    e.update(kw); return e

def dev_dribbling(root, t, amp=1.0, extra=None, puff=False):
    pose, y = dribble_pose(t, P, amp, mouth='pant', **(extra or {}))
    out = character(root, DEV, pose, t)
    out += ball_at(root, y)
    if puff: out += puffs(root, t, P * 2)
    return out

def s1(t, d, G):
    root = M(T(0, 0, 4), Ry(0.35))
    items = snowy_street(t) + court(0, 4) + dev_dribbling(root, t) + snow(t, (0, 0, 0))
    # people walking toward party
    for i in range(5):
        x = -26 + ((t * 5 + i * 9) % 40)
        st = dict(shirt=hexc(['e64c4c', '4ca3e6', 'f0b429', 'ef7fb0', '57c25a'][i]), skin=[SKIN, SKIN2, YELLOW, SKIN3, SKIN][i],
                  hair=[(hexc('3a2a1d'), 'flat'), None, (hexc('d9a441'), 'long'), (hexc('111111'), 'curly'), None][i], seed=i + 5)
        items += character(M(T(x, 0, -6 - i * 0.8), Ry(math.pi / 2)), st, dict(walk=1, mouth='grin'), t + i)
    c = cam_lerp(((10, 9, 30), (0, 5, -6)), ((4, 5.5, 16), (0, 3.6, 2)), t / d, (52, 46))
    return dict(items=items, cam=c, env=night_env(party_lights(t, 0, -22)))

def s2(t, d, G):
    beat = 60 / 124
    kickp = max(0, 1 - ((t % beat) / 0.12))
    items = snowy_street(t, z_road=8)
    # yard crowd dancing in front of party house (house at z=-7)
    items += crowd(t, 14, 0, 2, (9, 3), seed=3, dance=1.0, mood='grin', hats=lambda r: ('santa', (0.85, 0.1, 0.1)) if r.random() < 0.4 else None)
    # bouncing snow on the beat
    sn = snow(t, (0, kickp * 0.8, 0), n=140, area=24, seed=8)
    items += sn
    c = orbit((0, 0, -2), 26, 9 + kickp * 0.3, 0.25 + t * 0.04, 48, th=5)
    lights = party_lights(t, 0, 0, 6) + [((0, 6, -1.5), (1.0, 0.2, 0.8), 18)]
    return dict(items=items, cam=c, env=night_env(lights), shake=0.05 * kickp)

def s3(t, d, G):
    root = M(T(0, 0, 4), Ry(-0.2))
    items = snowy_street(t) + court(0, 4) + dev_dribbling(root, t, extra=dict(brows='angry')) + snow(t)
    c = cam((5.5 - t * 0.3, 2.0, 15.5 - t * 0.6), (0.4, 3.2, 4), 44)
    return dict(items=items, cam=c, env=night_env())

def s4(t, d, G):
    root = M(T(0, 0, 4), Ry(-0.2))
    v0 = G['seg']['vlen']
    reading = t < d * 0.55
    if reading:
        pose = dict(rarm=(1.25, -0.25), larm=(0.2, 0.1), hpitch=0.35, mouth='flat', eyes='open')
        items = character(root, DEV, dict(pose, rprop=phone_prop((0.3, 0.6, 1.0))), t)
        items += basketball(M(root, T(-1.1, 0.5, 0.9)))
    else:
        items = dev_dribbling(root, t - d * 0.55, extra=dict(brows='angry'))
    items += snowy_street(t) + court(0, 4) + snow(t)
    c = cam((6, 6.5, 17), (0, 3.4, 4), 44)
    ov = []
    if reading:
        k = min(1, t / 0.25)
        chat = ui.phone_chat('the mandem', 'l§bro come out¶l§its actually lit 🔥¶l§tyler got a DJ'.replace(' 🔥', ''))
        ov.append((chat, 540, 600, k, 0.85 + 0.15 * ui_e(k)))
    return dict(items=items, cam=c, env=night_env(), ov=ov)

def ui_e(x):
    x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def s5(t, d, G):
    x = -30 + t * 9.5
    root = M(T(x, 0, -6.5), Ry(math.pi / 2))
    pose = dict(walk=1.0, phase=t * 13, mouth='pant', brows='angry', lean=0.25)
    items = character(root, DEV, pose, t)
    items += basketball(M(root, T(-1.3, 2.3, 0.4)))  # tucked under arm
    items += snowy_street(t) + snow(t, (x, 0, 0), 180)
    c = cam((x + 6, 3.6, 8), (x + 1, 3.2, -6.5), 46)
    ov = [(ui.stamp('SATURDAY  2:00 AM', bg=(30, 30, 40)), 540, 520, min(1, t / 0.2), 1.0)]
    return dict(items=items, cam=c, env=night_env(), ov=ov)

def s6(t, d, G):
    # neighbour's house front at z=-6, window at (0, 7)
    items = ground(hexc('dfe6f0'))
    items += [box(M(T(0, 6, -7), S(22, 12, 2)), hexc('b56f5a'), 0, 0.2),
              box(M(T(0, 12.4, -7), S(23, 0.8, 3)), (0.95, 0.96, 1.0))]
    items += [box(M(T(0, 7.2, -5.95), S(4.4, 3.2, 0.1)), (1.0, 0.85, 0.55), 0.9, 0.02)]
    # neighbour leaning out
    nroot = M(T(0, 2.9, -6.2), Rx(0.25))
    yell = t < d * 0.42
    items += character(nroot, NEIGH, dict(mouth='open' if yell else 'flat', talk=1.0 if yell else 0, brows='angry',
                                          larm=(1.0 + 0.5 * math.sin(t * 9), 0.3) if yell else (0.1, 0), rarm=(0.2, 0)), t)
    items += [box(M(T(0, 5.6, -5.9), S(4.4, 0.4, 0.4)), (0.9, 0.9, 0.9))]
    root = M(T(0, 0, 4), Ry(math.pi))
    quiet = t > d * 0.55
    nod = 0.35 * max(0, math.sin((t - d * 0.42) * 7)) if d * 0.42 < t < d * 0.55 else 0
    if quiet:
        items += dev_dribbling(root, t, amp=0.4, extra=dict(hpitch=0.1, brows='sad'))
    else:
        pose = dict(hpitch=-0.25 + nod, mouth='flat', larm=(0.1, 0.1), rarm=(0.4, 0))
        items += character(root, DEV, pose, t) + basketball(M(root, T(1.5, 2.4, 1.0)))
    items += snow(t, (0, 0, 0), 120, 25)
    c = cam_lerp(((7, 2.5, 16), (0, 6, -4)), ((5, 3, 13), (0, 5.5, -4)), t / d, (50, 48))
    lights = [((0, 7.5, -3), (1.0, 0.8, 0.5), 18)]
    return dict(items=items, cam=c, env=env(NIGHT, lights=lights, shadow_center=(0, 2, 0), shadow_size=20))

def s7(t, d, G):
    k = (t * 1.2) % 1
    dayness = 0.5 + 0.5 * math.cos(k * 2 * math.pi)
    e = env_mix(NIGHT, WINTER_DAY, dayness ** 2)
    e.update(lights=street_lights() if dayness < 0.5 else [], shadow_center=(0, 0, 0), shadow_size=34)
    sun_ang = k * 2 * math.pi
    e['sun_dir'] = (math.cos(sun_ang) * 0.8, -1.0, -0.4)
    root = M(T(0, 0, 4), Ry(0.4))
    items = snowy_street(t, night=dayness < 0.5, with_party=False) + court(0, 4) + dev_dribbling(root, t * 1.6, extra=dict(eyes='tired'))
    c = cam((14, 10, 24), (0, 3, 0), 48)
    ov = [(ui.stamp('WEEK 3', bg=(240, 120, 20)), 540, 520, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=e, ov=ov)

GYM = env(INDOOR, sun_dir=(-0.2, -1, -0.3), sun_col=(0.8, 0.78, 0.72), amb_sky=(0.6, 0.6, 0.62), amb_gnd=(0.4, 0.33, 0.25),
          shadow_center=(0, 0, 0), shadow_size=34, fog=(0.2, 0.22, 0.3), fog_d=0.004)

def s8(t, d, G):
    items = gym(t, 40, 0.0, mood='flat')
    # slumped players
    cols = [hexc('2b8a3e'), hexc('2b8a3e'), hexc('c92a2a'), hexc('c92a2a')]
    for i, (x, z) in enumerate(((-6, 2), (-3, -3), (4, 3), (7, -2))):
        st = dict(shirt=cols[i], pants=cols[i], skin=[SKIN, SKIN2, YELLOW, SKIN3][i], seed=i + 10,
                  hair=[(hexc('3a2a1d'), 'flat'), (hexc('111111'), 'spiky'), None, (hexc('5c3317'), 'curly')][i])
        items += character(M(T(x, 0, z), Ry(0.5 - i * 0.3)), st, dict(lean=0.35, hpitch=0.4, eyes='tired', mouth='flat',
                                                                        larm=(0.05, 0.05), rarm=(0.05, 0.05), roll=0.08 * math.sin(t + i)), t + i)
    items += [box(M(T(-2 + i * 1.2, 0.15, 5 + (i % 2)), Ry(i), S(0.9, 0.25, 0.9)), hexc('e8b33a')) for i in range(3)]  # pizza boxes
    c = cam_lerp(((0, 8, 26), (0, 4, -6)), ((5, 6, 20), (0, 3.5, -4)), t / d, (52, 48))
    ov = [(ui.stamp('TOWN TOURNAMENT', bg=(30, 90, 200)), 540, 520, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=GYM, ov=ov)

def s9(t, d, G):
    walk_end = d * 0.55
    if t < walk_end:
        z = 22 - t * 6
        root = M(T(0, 0, z), Ry(math.pi))
        items = character(root, DEV, dict(walk=0.8, phase=t * 6, mouth='flat', brows='angry'), t)
        items += basketball(M(root, T(1.4, 2.2, 0.5)))
        c = cam((2.5, 1.2, z - 7), (0, 4.2, z), 50)
    else:
        z = 22 - walk_end * 6
        root = M(T(0, 0, z), Ry(math.pi))
        items = dev_dribbling(root, t - walk_end, extra=dict(brows='angry'), puff=False)
        c = cam((0, 4.6, z - 6.5 + (t - walk_end) * 0.6), (0, 4.0, z), 40)
    items += gym(t, 40, 0.0, mood='shock')
    e = env(GYM, sun_col=(0.45, 0.45, 0.5), amb_sky=(0.3, 0.3, 0.35), lights=[((0, 12, 18), (1.2, 1.1, 0.9), 30)])
    return dict(items=items, cam=c, env=e, vig=0.55)

def s10(t, d, G):
    x = 9 - t * 3.2
    root = M(T(x, 0, 0), Ry(-math.pi / 2))
    pose, y = dribble_pose(t, 0.32, 1.0, walk=0.9, phase=t * 12, mouth='grin', brows='angry')
    items = character(root, DEV, pose, t) + ball_at(root, y)
    # defender sits down
    dx = 2.0
    sit = ease((t - 2.0) / 0.5)
    dst = dict(shirt=hexc('c92a2a'), pants=hexc('c92a2a'), skin=SKIN, hair=(hexc('3a2a1d'), 'flat'), seed=20)
    dpose = dict(lleg=-1.5 * sit, rleg=-1.5 * sit, jump=-1.45 * sit, mouth='shock' if sit < 0.5 else 'sad',
                 eyes='wide', larm=(0.6 + 0.6 * (1 - sit), 0.3), rarm=(0.6 + 0.6 * (1 - sit), 0.3), hyaw=-0.6 * sit)
    items += character(M(T(dx, 0, 0.5), Ry(math.pi / 2)), dst, dpose, t)
    items += gym(t, 40, min(1, t / 0.6))
    c = cam(((x + 2) / 2 + 1, 6, 20), ((x + 2) / 2, 2.8, 0), 44)
    ov = [(ui.stamp('DEV: 40 PTS', bg=(240, 180, 20), fg=(20, 20, 20), size=86), 540, 520, min(1, t / 0.15), 1 + 0.25 * (1 - ui_e(t / 0.3)))]
    return dict(items=items, cam=c, env=GYM, shake=0.04)

def s11(t, d, G):
    lift = ease(t / 0.8)
    root = M(T(0, 4.6 * lift, 0), Rz(0.1 * math.sin(t * 5) * lift))
    items = character(root, DEV, dict(larm=(2.8, 0.3), rarm=(2.8, 0.3), mouth='grin', eyes='happy'), t)
    # lifters close around him
    for i, (x, z) in enumerate(((-1.6, 0.9), (1.6, 0.9), (-1.6, -0.9), (1.6, -0.9))):
        st = dict(shirt=hexc(['e64c4c', '4ca3e6', '57c25a', 'f0b429'][i]), skin=[SKIN, YELLOW, SKIN2, SKIN][i], seed=30 + i)
        items += character(M(T(x, 0, z), Ry(0 if z > 0 else math.pi)), st, dict(larm=(2.9, 0), rarm=(2.9, 0), mouth='open'), t)
    items += crowd(t, 16, 0, 2, (9, 6), seed=12, dance=1.0, mood='open', face_to=(0, 0))
    items += gym(t, 40, 1.0)
    c = orbit((0, 3, 0), 17, 6.5, -0.3 + t * 0.12, 50, th=4)
    return dict(items=items, cam=c, env=GYM)

def party_room(t):
    items = room(floor=hexc('3b3045'), wall=hexc('2a2440'), w=30, d=24, h=12)
    items += [ball(M(T(0, 10.5, 0), Ry(t), S(2.0)), (0.9, 0.9, 0.95), 0.6)]
    items += [box(M(T(0, 11.5, 0), S(0.1, 1.5, 0.1)), (0.5, 0.5, 0.5))]
    items += [box(M(T(-10, 2, -10), S(5, 4, 2)), hexc('222222')),  # DJ desk
              box(M(T(-10, 4.2, -10), S(4, 0.3, 1.5)), (0.2, 0.9, 1.0), 0.9)]
    for x in (-13, 13):
        items += [box(M(T(x, 3, -10.5), S(2.4, 6, 2)), hexc('151515')), ball(M(T(x, 4, -9.45), S(1.5)), (0.3, 0.3, 0.35))]
    return items

def party_env(t):
    L = party_lights(t, 0, 0, 9) + [((-10, 5, -9), (0.2, 0.9, 1.0), 12)]
    return env(INDOOR, sun_col=(0.15, 0.12, 0.25), amb_sky=(0.22, 0.17, 0.32), amb_gnd=(0.12, 0.1, 0.16), lights=L,
               fog=(0.08, 0.05, 0.12), fog_d=0.01, shadow=False)

def s12(t, d, G):
    items = party_room(t) + crowd(t, 22, -3, -3, (8, 5), seed=21, dance=1.0, mood='grin',
                                  hats=lambda r: ('santa', (0.85, 0.1, 0.1)) if r.random() < 0.35 else None)
    root = M(T(3, 0, 8), Ry(math.pi + 0.3))
    items += character(root, DEV, dict(mouth='flat', larm=(0.1, 0.1), rarm=(0.4, 0)), t) + basketball(M(root, T(1.5, 2.4, 1.0)))
    c = cam_lerp(((2, 9, 19), (-2, 3.5, -2)), ((3, 9, 17), (-3, 3.2, -3)), t / d, (55, 52))
    beat = 60 / 124
    return dict(items=items, cam=c, env=party_env(t), shake=0.03 * max(0, 1 - (t % beat) / 0.1))

def s13(t, d, G):
    items = party_room(t) + crowd(t, 22, -3, -3, (8, 5), seed=21, dance=1.0, mood='grin',
                                  hats=lambda r: ('santa', (0.85, 0.1, 0.1)) if r.random() < 0.35 else None)
    root = M(T(12.0, 0, 9.0), Ry(-2.4))
    items += dev_dribbling(root, t, extra=dict(brows='angry'), puff=False)
    k = ease(t / 0.9)
    c = dict(eye=lerpv((3, 9, 17), (5.5, 5.0, 2.0), k), target=lerpv((-3, 3.2, -3), (11.6, 3.4, 8.4), k), fov=lerp(52, 42, k))
    flash = 0.6 * max(0, 1 - (t - 0.95) / 0.15) if t > 0.95 else 0
    return dict(items=items, cam=c, env=party_env(t), flash=flash)

def s14(t, d, G):
    root = M(T(0, 0, 4), Ry(0.3))
    items = snowy_street(t) + court(0, 4) + dev_dribbling(root, t) + snow(t)
    c = cam((5, 5, 15), (0, 3.6, 3), 46)
    ov = [(ui.stamp('PART 2?', bg=(230, 40, 40), size=110), 540, 520, min(1, t / 0.2), 1 + 0.3 * (1 - ui_e(t / 0.3)))]
    return dict(items=items, cam=c, env=night_env(), ov=ov)

def drib_sfx(gain=0.9, start=0.0, end=None, offset=0.0, period=None):
    def f(d, vlen):
        return thuds(period or P, start, end if end is not None else d, offset, gain)
    return f

def combo(*fns):
    def f(d, vlen):
        out = []
        for x in fns:
            out += x(d, vlen) if callable(x) else x
        return out
    return f

SHOTS = [
    dict(say="This is Dev. In this town, everybody goes out partying. Everybody... except Dev.", fn=s1,
         sfx=combo(drib_sfx(0.7), [(0, 'whoosh', 0.6)])),
    dict(say="Friday night. The whole block is at Tyler's house. The bass is so loud, the snow is literally bouncing.", fn=s2,
         muffle=True, music=2.2, sfx=[(0, 'whoosh', 0.6)]),
    dict(say="And Dev? Dev's outside. Dribbling. Huss. Huss. Huss.", fn=s3,
         sfx=combo(drib_sfx(1.0), [(0, 'scratch', 0.7)]), music=0.6),
    dict(say="His mates text him. Bro, come out, it's actually lit. Dev reads it... puts the phone away. Huss. Huss. Huss.", fn=s4,
         sfx=lambda d, v: [(0.05, 'notif', 0.8), (0.6, 'notif', 0.7), (1.1, 'notif', 0.7)] + thuds(P, d * 0.55, d, d * 0.55, 0.9)),
    dict(say="Saturday. Everyone's at the Christmas party. Dev is doing sprints in the snow at two A M. His breath is making actual clouds.", fn=s5,
         sfx=[(0, 'whoosh', 0.6)] + [(0.2 + i * 0.6, 'huss', 0.8) for i in range(12)]),
    dict(say="His neighbour opens the window like, mate. It is two in the morning. Dev just nods, respectfully. And keeps dribbling. Quieter. Huss... huss... huss.", fn=s6,
         sfx=lambda d, v: [(0, 'door', 0.6)] + thuds(P, d * 0.55, d, 0, 0.35)),
    dict(say="Week three. Dev hasn't seen the sun since November. It gets dark at four. He genuinely doesn't know what day it is.", fn=s7,
         sfx=combo(drib_sfx(0.6, period=P / 1.6), [(0, 'whoosh', 0.6)])),
    dict(say="Then comes the big one. The town tournament. Everyone shows up hungover, running on two hours of sleep and leftover pizza.", fn=s8,
         sfx=[(0, 'whoosh', 0.6), (0.1, 'ding', 0.5)]),
    dict(say="Then Dev walks in. Completely fresh. The whole gym goes silent. You can hear one sound. Huss. Huss. Huss.", fn=s9, music=0.0,
         sfx=lambda d, v: [(0, 'boom', 0.8)] + thuds(P, d * 0.55, d, d * 0.55, 1.0)),
    dict(say="Dev drops forty points. Forty! One guy tried to guard him, and just sat down on the floor.", fn=s10, music=1.2,
         sfx=lambda d, v: [(0, 'boom', 0.7), (0.3, 'cheer', 0.9), (1.2, 'cheer', 0.7)] + thuds(0.32, 0, d, 0, 0.8)),
    dict(say="After the game, the whole town lifts him up. Dev, we're throwing a party for you tonight. You have to come.", fn=s11,
         sfx=[(0, 'cheer', 0.9), (1.8, 'cheer', 0.7)]),
    dict(say="So Dev finally goes to the party. The music's pumping, the lights are flashing, everybody's dancing.", fn=s12,
         muffle=False, music=1.5, sfx=[(0, 'door', 0.6)]),
    dict(say="And Dev? Dev's in the corner. Dribbling. Huss. Huss. Huss.", fn=s13, music=0.25,
         sfx=lambda d, v: [(0, 'scratch', 0.8), (0.95, 'boom', 0.9)] + thuds(P, 0, d, 0, 1.0)),
    dict(say="Follow for part two. He's still dribbling.", fn=s14, pad=1.2,
         sfx=combo(drib_sfx(0.8), [(0, 'pop', 0.7)])),
]
