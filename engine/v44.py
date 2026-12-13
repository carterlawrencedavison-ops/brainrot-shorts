"""Short 44 — 'In this town, everyone walks backwards'... except Priya. The Christmas parade reverses towards the frozen duck pond. ~70s story."""
import math, random
from common import *
from lib2 import *
from lib4 import SANTA
import ui
from v21 import GRANDAD
from v19 import pop

OUTFILE = 'Short 44 - Everyone Walks Backwards.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 108; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 440; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen eighty six': '1986', 'Nineteen eighty six': '1986', 'three hours': '3 hours'}
HIGHLIGHT = ['backwards.', 'backwards', 'forwards.', 'forwards', 'priya.', 'pond.', 'stop!', 'go.', 'faster.', 'ice', 'around.', 'love', 'canal', 'canal.', 'been.', 'creepy.', 'everyone.']

PRIYA = dict(skin=SKIN2, shirt=hexc('2ea0a0'), sleeve=hexc('2ea0a0'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('1a1010'), 'long'), scale=0.82, seed=441)
POSTIE = dict(skin=SKIN3, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), pants=hexc('2b2f3a'), hat=('cap', hexc('c8283a')), hair=(hexc('111111'), 'flat'), seed=442)
MAYOR = dict(skin=SKIN, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'), tie=hexc('e0a030'), pants=hexc('2b2b33'), hair=(hexc('9a9a9a'), 'flat'), glasses=hexc('111111'), seed=443)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']
BACK = -math.pi / 2     # facing -x while moving towards +x

def folk(i, kid=False):
    rng = random.Random(600 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('beanie', hexc(rng.choice(SHIRTS))) if i % 3 == 0 else None, scale=0.75 if kid else 1.0, seed=450 + i)

def town(t):
    return snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 100, 34)

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34)

def tag(txt, y=420, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def backwalker(t, x, z, st, turn=0.35, mood='smile', extra=None, look_back=0.0):
    """walks towards +x while facing -x (turned `turn` towards the camera)."""
    p = dict(walk=1.0, phase=-t * 9.0, mouth=mood, eyes='open', hyaw=look_back)
    p.update(extra or {})
    return character(M(T(x, 0, z), Ry(BACK + turn)), st, p, t)

def backpack(hd_unused=None):
    return []

def pond(x, z, w=14, d=8):
    out = [box(M(T(x, 0.06, z), S(w, 0.1, d)), (0.72, 0.86, 0.96), 0.05, 0.0)]
    for i, (dx, dz) in enumerate(((-3, -1), (2, 1.5), (4, -2))):
        out += [box(M(T(x + dx, 0.45, z + dz), S(0.8, 0.6, 1.2)), hexc('f5cd30')), box(M(T(x + dx, 0.9, z + dz + 0.5), S(0.5, 0.5, 0.5)), hexc('f5cd30')),
                box(M(T(x + dx, 0.85, z + dz + 0.85), S(0.3, 0.15, 0.3)), hexc('e07a20'))]
    return out

def float_(m, t, santa_mood='grin'):
    out = [box(M(m, T(0, 1.4, 0), S(7, 2, 4)), hexc('d42a2a'), 0, 0.2), box(M(m, T(0, 2.5, 0), S(7.2, 0.3, 4.2)), WHITE),
           box(M(m, T(-2.5, 3.6, 0), S(1.6, 1.6, 1.6)), hexc('2e8b3a'), 0, 0.1), box(M(m, T(-2.5, 3.6, 0), S(1.7, 0.35, 1.7)), hexc('f5cd30'))]
    for sx in (-2.4, 2.4):
        for sz in (-2.1, 2.1):
            out.append(cyl(M(m, T(sx, 0.6, sz), Rx(math.pi / 2), S(1.2, 0.3, 1.2)), (0.1, 0.1, 0.12)))
    out += character(M(m, T(1.2, 2.6, 0), Ry(-math.pi / 2 + 0.5)), SANTA, dict(mouth=santa_mood, eyes='happy' if santa_mood == 'grin' else 'wide',
                     larm=(2.5, 0.3), rarm=(1.0 + 0.6 * math.sin(t * 5), -0.3)), t)
    return out

POND = (16, 4)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = town(t)
    for i in range(6):
        x = -9 + i * 3.4 + t * 1.6; z = 0.8 + (i % 2) * 2.0
        items += backwalker(t + i * 0.2, x, z, folk(i), turn=0.45, mood='smile' if i != 2 else 'flat')
    c = cam_lerp(((t * 1.6 - 2, 5.5, 21), (t * 1.6 - 2, 2.8, 1.5)), ((t * 1.6, 5.5, 19), (t * 1.6, 2.8, 1.5)), ease(sg), (46, 44))
    ov = []
    if sg > 0.3: ov.append((ui.stamp('NO WALKING FORWARDS', bg=(230, 40, 40), size=74), 540, 420, 1.0, pop(t, d * 0.3)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

def s_gags(t, d, G):
    sg = t / d
    part = 0 if sg < 0.3 else (1 if sg < 0.58 else 2)
    items = town(t)
    if part == 0:  # school run
        for i in range(4):
            x = -4 + i * 2.6 + t * 0.6
            items += backwalker(t + i * 0.3, x, 1.5 + (i % 2) * 1.2, folk(i + 3, kid=True), turn=0.5, mood='tired' if i % 2 else 'flat',
                                extra=dict(eyes='tired'))
        c = dict(eye=(t * 0.6 + 0.5, 4.0, 13), target=(t * 0.6 + 0.5, 2.2, 1.8), fov=44)
        ov = [tag('THE SCHOOL RUN: 3 HOURS')]
    elif part == 1:  # postman
        x = -1 + (t - d * 0.3) * 1.2
        items += building(-4, -6, 8, 7, 6, hexc('8c5a4a'), night=False, seed=3) + building(6, -6, 8, 7, 6, hexc('6b7a8f'), night=False, seed=4)
        items += backwalker(t, x, 0.5, POSTIE, turn=0.6, mood='smile', extra=dict(rarm=(1.4, -0.2),
                            rprop=lambda h: [box(M(h, T(0, -0.3, 0.6), S(0.9, 0.6, 0.08)), (0.97, 0.95, 0.9))]))
        c = dict(eye=(1.0, 4.5, 13), target=(1.0, 3.2, -1.5), fov=44)
        ov = [tag('THE POSTMAN'), tag('WRONG HOUSE. AGAIN.', 560, dark=True)] if sg > 0.45 else [tag('THE POSTMAN')]
    else:  # grandad in the canal
        items += [box(M(T(0, 0.9, 1.0), S(40, 1.8, 5)), (0.25, 0.5, 0.75), 0.05, 0.0)]
        items += character(M(T(0, -1.6, 1.0), Ry(0.2)), GRANDAD, dict(mouth='smile', eyes='open', larm=(0.8, 0.4), rarm=(0.8, -0.4)), t)
        c = frame_cam([(0, 0, 1.0)], (0.1, 0.2, 1), fov=40, margin=1.6, height=5.0)
        ov = [tag('GRANDAD, 1986')]
        if sg > 0.8: ov.append((ui.stamp("DIDN'T SEE IT COMING", bg=(30, 30, 40), size=74), 540, 1500, 1.0, pop(t, d * 0.8)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1300 if part == 2 else 1560)

def s_me(t, d, G):
    sg = t / d
    items = town(t)
    px = -2 + t * 0.9
    items += character(M(T(px, 0, 2), Ry(math.pi / 2 - 0.5)), PRIYA, dict(walk=1.0, mouth='smile', eyes='open'), t)
    for i in range(3):
        x = 5 + i * 2.2 - t * 0.2; z = -0.5 + i * 0.6
        items += character(M(T(x, 0, z), Ry(math.pi / 2 + 0.3)), folk(i + 1), dict(mouth='shock' if sg > 0.4 else 'open', eyes='wide', hyaw=-0.6, talk=1.0 if sg > 0.55 else 0), t)
    c = frame_cam([(px, 0, 2), (px + 6, 0, 0)], (0.15, 0.18, 1), fov=42, margin=1.15, height=5.6)
    ov = [tag('PRIYA, 12', 330)]
    if sg > 0.3: ov.append((ui.stamp('WALKS FORWARDS', bg=(30, 120, 70), size=84), 540, 1500, 1.0, pop(t, d * 0.3)))
    if sg > 0.7: ov.append((ui.stamp('CREEPY', bg=(230, 40, 40), size=96, rot=5), 540, 500, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1300)

def parade(t, x0, speed, n=10, mood='grin', turn=0.35):
    out = []
    for i in range(n):
        x = x0 - 4 - (i % 5) * 2.4 + speed * t; z = 0.5 + (i // 5) * 2.4
        out += backwalker(t + i * 0.15, x, z, folk(i), turn=turn, mood=mood, extra=dict(larm=(2.4, 0.3), rarm=(2.4, -0.3)) if mood == 'grin' else None)
    return out

def s_parade(t, d, G):
    sg = t / d
    items = town(t) + pond(*POND)
    fx = -4 + t * 1.0
    items += float_(M(T(fx, 0, 1.5), Ry(math.pi)), t)
    items += parade(t, fx - 3.5, 1.0)
    pts = [(fx - 14, 0, 2), (fx + 4, 0, 1.5)] if sg < 0.6 else [(fx - 10, 0, 2), POND_P]
    c = frame_cam(pts, (0.05, 0.2, 1), fov=46, margin=1.0, height=7)
    ov = [tag('THE CHRISTMAS PARADE', 330)]
    if sg > 0.65: ov.append((ui.stamp('FROZEN DUCK POND', bg=(60, 130, 200), size=80), 540, 470, 1.0, pop(t, d * 0.65)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1420)
POND_P = (POND[0] + 4, 0, POND[1])

def s_stop(t, d, G):
    sg = t / d
    k = max(0, (sg - 0.5) / 0.5)
    fx = 6 + sg * 4 + 9 * ease(k)
    items = town(t) + pond(*POND)
    items += float_(M(T(fx, 0, 1.5 + 2 * k), Ry(math.pi + 0.6 * k)), t, 'grin' if k < 0.3 else 'shock')
    items += parade(t, fx - 3.5 - t * (1.0 + 2.5 * k), 1.0 + 2.5 * k, mood='grin')
    px = fx - 9
    items += character(M(T(px, 0, 6.5), Ry(math.pi / 2 - 0.3)), PRIYA, dict(mouth='open', eyes='wide', larm=(2.8, 0.5), rarm=(2.8, -0.5), jump=0.3 * abs(math.sin(t * 8))), t)
    c = frame_cam([(px, 0, 6.5), (fx + 3, 0, 2)], (0.0, 0.25, 1), fov=46, margin=0.95, height=9.5)
    ov = []
    if sg > 0.05: ov.append((ui.stamp('STOP!', bg=(230, 40, 40), size=110), 300, 330, 1.0, pop(t, d * 0.05)))
    if sg > 0.3: ov.append((ui.stamp('"GO?"', bg=(250, 250, 252), fg=(20, 20, 20), size=90, rot=5), 780, 820, 1.0, pop(t, d * 0.3)))
    if sg > 0.75: ov.append((ui.stamp('SANTA IS ON THE ICE', bg=(60, 130, 200), size=70), 540, 1000, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, shake=0.02 if sg > 0.5 else 0, cap_y=1450)

def s_turn(t, d, G):
    sg = t / d
    items = town(t) + pond(*POND)
    items += float_(M(T(19, 0, 3.5), Ry(math.pi + 0.6)), t, 'shock')
    n = 8
    done = sg * (n + 1)
    for i in range(n):
        x = 9 - i * 2.2; z = 1.0 + (i % 2) * 1.6
        k = ease(min(1, max(0, done - i)))
        yaw = lerp(BACK + 0.3, math.pi / 2 - 0.4, k)
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i), dict(mouth='shock' if k > 0.5 else 'flat', eyes='wide' if k > 0.5 else 'open'), t)
    pi = min(n - 1, int(done))
    pxp = 9 - pi * 2.2 - 1.2
    items += character(M(T(pxp, 0, 3.6), Ry(math.pi * 0.85)), PRIYA, dict(mouth='grin', eyes='open', larm=(1.6, 0.2), rarm=(1.6, -0.2), walk=0.4), t)
    c = frame_cam([(9, 0, 1), (-7, 0, 2.6)], (0.25, 0.2, 1), fov=46, margin=0.85, height=6)
    ov = [tag(f'TURNED AROUND: {min(n, int(done))}/{n}', 330, dark=True)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1500)

def s_love(t, d, G):
    sg = t / d
    part = 0 if sg < 0.62 else 1
    items = town(t)
    if part == 0:
        for i in range(8):
            x = 6 - (i % 4) * 3 - t * 1.2; z = 0.5 + (i // 4) * 2.2
            items += character(M(T(x, 0, z), Ry(-math.pi / 2 + 0.5)), folk(i), dict(walk=1.0, mouth='grin', eyes='happy', larm=(2.5 if i % 2 else 0.4, 0.4),
                               rarm=(2.5 if i % 2 else 0.4, -0.4)), t)
        items += character(M(T(-2 - t * 1.2, 0, 4.0), Ry(-math.pi / 2 + 0.6)), MAYOR, dict(walk=0.8, mouth='open', eyes='happy', brows='sad'), t)
        c = dict(eye=(-t * 1.2 - 3, 5.0, 20), target=(-t * 1.2 - 1, 3.0, 2), fov=44)
        ov = [(ui.stamp('THEY LOVE IT', bg=(30, 120, 70), size=96), 540, 420, 1.0, pop(t, 0.1))]
        if sg > 0.35: ov.append(tag('THE MAYOR IS CRYING', 560, dark=True))
    else:
        items += [box(M(T(0, 0.9, -3.0), S(40, 1.8, 5)), (0.25, 0.5, 0.75), 0.05, 0.0)]
        items += character(M(T(0, 0, 2.2), Ry(math.pi)), GRANDAD, dict(mouth='open', eyes='wide', hpitch=0.25, larm=(1.4, 0.4)), t)
        c = frame_cam([(0, 0, 2.2), (0, 0, -1.0)], (0.7, 0.3, -0.7), fov=lerp(44, 40, ease((sg - 0.62) / 0.38)), margin=1.3, height=5.6)
        ov = [(ui.stamp('OH, THERE IT IS', bg=(60, 130, 200), size=90), 540, 300, 1.0, pop(t, d * 0.6))]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

def s_end(t, d, G):
    sg = t / d
    items = town(t)
    for i in range(6):
        x = 6 - i * 2.6 - t * 1.0; z = -0.5 + (i % 2) * 1.6
        items += character(M(T(x, 0, z), Ry(-math.pi / 2 + 0.3)), folk(i), dict(walk=1.0, mouth='smile', eyes='open'), t)
    px = -1 - t * 0.9
    items += character(M(T(px, 0, 3.6), Ry(math.pi / 2 - 0.5)), PRIYA, dict(walk=1.0, phase=-t * 9.0, mouth='smile', eyes='open'), t)
    k = ease(sg)
    c = frame_cam([(px, 0, 3.6), (px + 4, 0, 0)], (0.35, 0.16, 1), fov=lerp(44, 40, k), margin=1.15, height=5.6)
    ov = [tag('EVERYONE: FORWARDS', 330)]
    if sg > 0.25: ov.append((ui.stamp('EXCEPT ME', bg=(230, 40, 40), size=96), 540, 470, 1.0, pop(t, d * 0.25)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1500)

SHOTS = [
    dict(say="[drama] In this town, everyone walks backwards. [flat] Everyone.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(d * 0.3, 'boom', 0.6)]),
    dict(say="[n] The school run takes three hours. [flat] The postman delivers every letter to the house he just walked past. [n] Grandad reversed into the canal in nineteen eighty six. [flat] He says he never saw it coming.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.3, 'whoosh', 0.4), (d * 0.58, 'whoosh', 0.4), (d * 0.8, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Priya. [flat] I walk forwards. [n] People cross the road when they see me coming. [whisper] She can see where she's going. Creepy.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'ding', 0.5), (d * 0.7, 'scratch', 0.5)]),
    dict(say="[drama] But one day, it's the Christmas parade. [n] The whole town reverses down the high street behind Santa's float. [up] Straight towards the frozen duck pond.", fn=s_parade, music=1.0,
         sfx=lambda d, v: [(d * 0.65, 'riser', 0.6)]),
    dict(say="[up] I shout, stop! [flat] They think I said go. [fast] They reverse even faster. [drama] Santa hits the ice first.", fn=s_stop, music=1.1, pad=0.4,
         sfx=lambda d, v: [(d * 0.05, 'buzz', 0.5), (d * 0.5, 'whoosh', 0.7), (d * 0.8, 'thud', 0.9)]),
    dict(say="[n] So I run to the front. [flat] Which is the back. [up] And I turn the whole town around. [n] One person at a time. [flat] It takes all afternoon.", fn=s_turn, music=1.0,
         sfx=lambda d, v: [(d * (i + 1) / 9, 'pop', 0.4) for i in range(8)]),
    dict(say="[q] For the first time ever, they see where they're going. [hype] And they love it. [n] The mayor cries. [up] The postman finds the right house. [flat] Grandad sees the canal and says, oh, so that's where it is.", fn=s_love, music=1.1,
         sfx=lambda d, v: [(0.1, 'cheer', 0.7), (d * 0.6, 'ding', 0.5)]),
    dict(say="[n] Now everyone in this town walks forwards. [flat] Everyone except me. [n] Someone has to keep an eye on where we've been. [q] Forwards or backwards? Comment below.", fn=s_end, music=1.0, pad=1.0),
]
