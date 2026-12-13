"""Short 40 — 'In this town, every Christmas present screams when you shake it'... except Alfie's. ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, NAN, MUM, DAD
from v21 import THEO
from v19 import pop

OUTFILE = 'Short 40 - The Present That Doesnt Scream.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 400; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {}
HIGHLIGHT = ['fruitcake.', 'trophy.', 'screams', 'scream', 'scream.', 'shake', 'alfie.', 'sound', 'empty.', 'dad.', 'fainted.', 'tuesday.', 'quietest', 'scared.', 'ones.']

ALFIE = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), stripe=WHITE, pants=hexc('3a3f4a'), hair=(hexc('8a3a1a'), 'spiky'), scale=0.8, seed=401)
COUSIN = dict(THEO, scale=0.8)
DADW = dict(DAD, shirt=hexc('e07a20'), sleeve=hexc('e07a20'), seed=402)
GCOLS = ['c8283a', '1e4fa0', 'e0a030', '7a2bb0', '2e8b3a', 'd06a9a']

def street(t):
    return snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 120, 34)

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)

def wob(t, k=1.0, f=22):
    return k * 0.35 * math.sin(t * f)

def held_gift(t, col, s=1.3, shake=1.0, rib=(0.95, 0.85, 0.2)):
    return lambda h: gift(M(h, T(0, -0.4, 0.8 + 0.3 * s), Rz(wob(t, shake)), Rx(wob(t + 0.3, shake * 0.6))), hexc(col), rib, s)

def shaker(t, x, z, st, col, yaw=0.0, s=1.3, shake=1.0, mouth='grin', eyes='happy', extra=None):
    p = dict(mouth=mouth, eyes=eyes, larm=(0.9 + 0.2 * math.sin(t * 22), 0.3), rarm=(0.9 + 0.2 * math.sin(t * 22), -0.3),
             rprop=held_gift(t, col, s, shake))
    p.update(extra or {})
    return character(M(T(x, 0, z), Ry(yaw)), st, p, t)

def scream_ov(t, t0, x=540, y=520, size=110, txt='AAAAAA!', rot=-5):
    if t < t0: return []
    return [(ui.stamp(txt, bg=(230, 40, 40), size=size, rot=rot), x, y, 1.0, pop(t, t0))]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = lounge(t) + shaker(t, 0, 2.5, ALFIE, 'c8283a', s=1.4, shake=1.0 if sg > 0.25 else 0.2)
    c = frame_cam([(0, 0, 2.5)], (0.15, 0.22, 1), fov=42, margin=1.35, height=5.6)
    ov = scream_ov(t, d * 0.3, rot=-6)
    if sg > 0.6: ov.append((ui.stamp('EVERY PRESENT SCREAMS', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 700, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.012 if sg > 0.3 else 0)

def s_gags(t, d, G):
    sg = t / d
    part = min(2, int(sg * 3))
    k = sg * 3 - part
    items = lounge(t)
    if part == 0:     # socks: tiny gift, tiny scream
        items += shaker(t, 0, 2.5, MUM, '1e4fa0', s=0.7, shake=0.6, mouth='smile', eyes='open')
        c = frame_cam([(0, 0, 2.5)], (0.2, 0.2, 1), fov=42, margin=1.35)
        ov = [(ui.label_tag('SOCKS', bg=(250, 250, 252), fg=(20, 20, 20), size=56), 540, 420)] + scream_ov(t, d * 0.08, 700, 600, 56, 'aaa.', 4)
    elif part == 1:   # bike: huge gift
        items += gift(M(T(0, 2.2 + 0.2 * abs(math.sin(t * 20)), 1.5), Rz(wob(t, 0.5))), hexc('e0a030'), s=4.2)
        items += character(M(T(-3.2, 0, 2.5), Ry(0.6)), COUSIN, dict(mouth='shock', eyes='wide', larm=(2.7, 0.4), rarm=(2.7, -0.4)), t)
        c = frame_cam([(0, 0, 1.5), (-3.2, 0, 2.5)], (0.15, 0.2, 1), fov=44, margin=1.25)
        ov = [(ui.label_tag('A BIKE', bg=(250, 250, 252), fg=(20, 20, 20), size=56), 540, 420)] + scream_ov(t, d * 0.36, 540, 600, 130, 'AAAAAAAA!!')
    else:             # Nan's fruitcake
        items += shaker(t, 0, 2.5, NAN, '7a2b3a', s=1.0, shake=0.5, mouth='flat', eyes='open')
        c = frame_cam([(0, 0, 2.5)], (0.2, 0.2, 1), fov=42, margin=1.35)
        ov = [(ui.label_tag("NAN'S FRUITCAKE", bg=(250, 250, 252), fg=(20, 20, 20), size=56), 540, 420)] + scream_ov(t, d * 0.72, 540, 600, 84, 'HELP ME', 3)
    ov[0] = ov[0] + (min(1, k * 6),)
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.01 if part == 1 else 0)

def s_sport(t, d, G):
    sg = t / d
    fainted = sg > 0.6
    items = street(t)
    rng = random.Random(4)
    for i in range(6):
        x = -5 + i * 2.0; z = 1 + rng.uniform(-0.6, 0.6)
        st = dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(GCOLS[i]), sleeve=hexc(GCOLS[i]), pants=hexc('3a3f4a'),
                  hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441'])), rng.choice(['flat', 'spiky', 'curly'])), scale=0.8, seed=410 + i)
        if i == 3:
            continue
        items += shaker(t + i * 0.3, x, z, st, GCOLS[(i + 2) % 6], s=1.0, shake=1.0)
    # the cousin, centre front
    if not fainted:
        items += shaker(t, 1.4, 4.5, COUSIN, 'c8283a', s=1.3, shake=2.0, mouth='open', eyes='wide')
    else:
        items += character(M(T(1.4, 0, 4.5)), COUSIN, dict(mouth='shock', eyes='wide', larm=(2.7, 0.5), rarm=(2.7, -0.5)), t)
        items += gift(M(T(1.4, 0.55, 6.3), Rz(math.pi / 2)), hexc('c8283a'), s=1.2)
    c = frame_cam([(-3, 0, 1), (3, 0, 1), (1.4, 0, 4.5)], (0.05, 0.2, 1), fov=44, margin=1.1, height=5.6)
    ov = [(ui.label_tag('SHAKING: BASICALLY A SPORT', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 420)]
    if fainted: ov.append((ui.stamp('PRESENT FAINTED', bg=(230, 40, 40), size=86), 540, 580, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov)

def s_me(t, d, G):
    sg = t / d
    silent = sg > 0.45
    items = lounge(t) + shaker(t, 0, 2.5, ALFIE, '1e4fa0', s=1.2, shake=1.2 if sg > 0.4 else 0.0,
                               mouth='flat' if silent else 'smile', eyes='wide' if silent else 'open',
                               extra=dict(larm=(0.9 + 0.2 * math.sin(t * 22), 0.3), rarm=(0.9 + 0.2 * math.sin(t * 22), -0.3)))
    k = ease(sg)
    c = frame_cam([(0, 0, 2.5)], (0.1, 0.18, 1), fov=lerp(42, 36, k), margin=1.3, height=5.4)
    ov = [(ui.label_tag('ALFIE, 10', bg=(250, 250, 252), fg=(20, 20, 20), size=56), 540, 420)]
    if silent: ov.append((ui.stamp('SILENT', bg=(30, 30, 40), size=110), 540, 1480, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.3 if silent else 0)

def s_gossip(t, d, G):
    sg = t / d
    items = street(t)
    rng = random.Random(9)
    for i in range(7):
        a = -1.0 + 2.0 * i / 6
        x = math.sin(a) * 5.5; z = -0.5 + rng.uniform(-0.5, 0.5)
        st = dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(GCOLS[i % 6]), sleeve=hexc(GCOLS[i % 6]), pants=hexc('3a3f4a'),
                  hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun'])), seed=420 + i)
        items += character(M(T(x, 0, z), Ry(math.atan2(0 - x, 4 - z))), st, dict(mouth='shock' if sg > 0.5 else 'open', eyes='wide' if sg > 0.5 else 'open',
                           talk=1.0, larm=(1.0, 0.1), rarm=(0.3, 0)), t)
    items += character(M(T(0, 0, 4), Ry(0)), ALFIE, dict(mouth='flat', eyes='open', larm=(0.8, 0.3), rarm=(0.8, -0.3),
                       rprop=lambda h: gift(M(h, T(0, -0.6, 1.0)), hexc('1e4fa0'), s=1.1)), t)
    c = frame_cam([(-4.5, 0, -0.5), (4.5, 0, -0.5), (0, 0, 4)], (0.0, 0.22, 1), fov=44, margin=1.0)
    ov = []
    if sg > 0.5: ov.append((ui.stamp('EMPTY??', bg=(230, 40, 40), size=120), 540, 520, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1640)

def s_pity(t, d, G):
    sg = t / d
    items = lounge(t)
    n = int(min(1, sg * 1.6) * 12)
    for i in range(n):
        x = -5 + (i % 6) * 2.0; z = 4.5 + (i // 6) * 1.6
        if abs(x) < 1.0 and i // 6 == 0: x += 1.6
        items += gift(M(T(x, 0.6 + 0.12 * abs(math.sin(t * 18 + i)), z), Ry(i), Rz(wob(t + i, 0.5 if sg > 0.6 else 0))), hexc(GCOLS[i % 6]), s=1.1)
    items += character(M(T(0, 0, 2.2)), ALFIE, dict(mouth='flat', eyes='tired' if sg > 0.6 else 'open', larm=(0.2, 0.1), rarm=(0.2, -0.1)), t)
    items += character(M(T(-4, 0, 1.2), Ry(0.5)), NAN, dict(mouth='sad', eyes='open', brows='sad', larm=(1.3, 0.2), rarm=(1.3, -0.2)), t)
    c = frame_cam([(-4, 0, 1.2), (0, 0, 2.2), (2, 0, 4.5)], (0.1, 0.2, 1), fov=42, margin=1.05)
    ov = [(ui.label_tag(f'PITY PRESENTS: {n}', bg=(250, 250, 252), fg=(20, 20, 20), size=56), 540, 420)]
    if sg > 0.65:
        for j in range(3):
            ov += scream_ov(t, d * (0.65 + j * 0.08), 300 + j * 240, 560 + (j % 2) * 120, 70, 'AAA!', (-6, 5, -3)[j])
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.01 if sg > 0.65 else 0)

BIG = (0, 0, 0.5)
def big_box(t, open_k=0.0):
    x, _, z = BIG
    if open_k <= 0:
        return gift(M(T(x, 2.3, z)), hexc('1e4fa0'), s=4.6)
    out = [box(M(T(x, 1.1, z), S(4.6, 2.2, 4.6)), hexc('1e4fa0')),
           box(M(T(x, 1.1, z), S(4.7, 2.25, 0.8)), (0.95, 0.85, 0.2), 0.1, 0.02)]
    lid_y = 4.7 + 9 * open_k
    out.append(box(M(T(x + 3 * open_k, lid_y, z - 1 * open_k), Rz(open_k * 2.5), S(4.8, 0.5, 4.8)), hexc('1e4fa0')))
    return out

def s_morning(t, d, G):
    sg = t / d
    items = lounge(t) + big_box(t)
    items += character(M(T(3.6, 0, 3.4), Ry(-0.6)), ALFIE, dict(mouth='flat', eyes='open', larm=(1.6, 0.2), rarm=(1.6, -0.2)), t)
    c = frame_cam([BIG, (3.6, 0, 3.4)], (0.2, 0.22, 1), fov=44, margin=1.2)
    ov = [(ui.label_tag('CHRISTMAS MORNING', bg=(190, 40, 50), fg=(255, 255, 255), size=58), 540, 420)]
    if sg > 0.55: ov.append((ui.stamp('JUST A BOX', bg=(30, 30, 40), size=96), 540, 580, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s_dad(t, d, G):
    sg = t / d
    ok = min(1, sg / 0.18)
    items = lounge(t) + big_box(t, max(0.001, ease(ok)))
    up = ease(min(1, sg / 0.25))
    items += character(M(T(BIG[0], -3.5 + 3.5 * up, BIG[2])), DADW, dict(mouth='grin', eyes='happy', larm=(1.3, 1.5), rarm=(1.3, -1.5)), t)
    items += character(M(T(4.6, 0, 3.6), Ry(-0.6)), ALFIE, dict(mouth='shock' if sg < 0.5 else 'grin', eyes='wide' if sg < 0.5 else 'happy',
                       larm=(1.6, 1.3), rarm=(1.6, -1.3), jump=0.3 * abs(math.sin(t * 6)) if sg > 0.5 else 0), t)
    c = frame_cam([BIG, (4.6, 0, 3.6)], (0.1, 0.2, 1), fov=44, margin=1.15)
    ov = [(ui.stamp("IT'S DAD", bg=(230, 40, 40), size=110), 540, 460, 1.0, pop(t, d * 0.2))] if sg > 0.2 else []
    if sg > 0.7: ov.append((ui.label_tag('IN THERE SINCE TUESDAY', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 620))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=max(0, 1 - sg / 0.06) * 0.6)

def s_why(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(-1.6, 0, 2)), DADW, dict(mouth='smile', eyes='open', larm=(0.3, 0.1), rarm=(0.3, -0.1), hyaw=0.5, talk=1.0 if sg > 0.3 else 0), t)
    items += character(M(T(1.6, 0, 2.6), Ry(-0.4)), ALFIE, dict(mouth='open' if sg < 0.3 else 'smile', eyes='open', hpitch=-0.2), t)
    c = frame_cam([(-1.6, 0, 2), (1.6, 0, 2.6)], (0.15, 0.2, 1), fov=40, margin=1.3)
    ov = [(ui.label_tag("WHY DIDN'T YOU SCREAM?", bg=(250, 250, 252), fg=(20, 20, 20), size=54), 540, 420)]
    if sg > 0.6: ov.append((ui.stamp('NOT SCARED', bg=(30, 120, 70), size=96), 540, 580, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t, warm=1.2), ov=ov)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(-1.4, 0, 2)), DADW, dict(mouth='grin', eyes='happy', larm=(0.5, 0.6), rarm=(0.3, -0.1)), t)
    items += character(M(T(1.2, 0, 2.4), Ry(-0.2)), ALFIE, dict(mouth='grin', eyes='happy', rarm=(0.5, -0.6)), t)
    for i in range(4):
        items += gift(M(T(-5 + i * 3.3, 0.6, 5.6), Ry(i), Rz(wob(t + i, 0.4))), hexc(GCOLS[i]), s=1.0)
    c = cam_lerp(*[((0, 5.6, 15), (0, 3.6, 2.4)), ((0, 6.4, 19), (0, 3.6, 2.2))], ease(sg), (42, 44))
    ov = [(ui.stamp('BEST PRESENT EVER', bg=(190, 40, 50), size=80), 540, 460, 1.0, pop(t, 0.1))]
    if sg > 0.55: ov.append((ui.label_tag('EXCEPT THE BEST ONES', bg=(20, 20, 30), fg=(255, 210, 60), size=58), 540, 620))
    return dict(items=items, cam=c, env=lounge_env(t, warm=1.2), ov=ov)

SHOTS = [
    dict(say="[drama] In this town, every Christmas present screams when you shake it. [flat] Every single one.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(d * 0.3, 'buzz', 0.5), (d * 0.6, 'boom', 0.6)]),
    dict(say="[n] Socks scream quietly, like they're embarrassed. [up] Bikes scream really loud. [flat] And Nan's fruitcake just screams for help.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.36, 'buzz', 0.7), (d * 0.72, 'scratch', 0.6)]),
    dict(say="[n] Shaking presents is basically a sport here. [up] Loudest scream wins a trophy. [up] My cousin shook his so hard, [flat] the present fainted. [n] He still won.", fn=s_sport, music=1.0,
         sfx=lambda d, v: [(d * 0.6, 'thud', 0.8), (d * 0.9, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Alfie. [n] I shake mine every single morning. [flat] And it makes no sound at all. [q] Not even a squeak.", fn=s_me, music=0.4,
         sfx=lambda d, v: [(d * 0.45, 'power_down', 0.5)]),
    dict(say="[n] Then the whole town finds out. [whisper] Did you hear? Alfie's present is silent. [drama] And a silent present means it's empty.", fn=s_gossip, music=0.7,
         sfx=lambda d, v: [(d * 0.5, 'boom', 0.8)]),
    dict(say="[n] The neighbours feel sorry for me. [up] So they bring me pity presents. [n] Socks. A bike. A fruitcake. [fast] They all scream at once.", fn=s_pity, music=0.9,
         sfx=lambda d, v: [(d * 0.65, 'buzz', 0.6), (d * 0.75, 'buzz', 0.5)]),
    dict(say="[n] Christmas morning. [flat] Everyone's watching. [n] I pull the ribbon. [drama] It's a box. Just a big, empty box.", fn=s_morning, music=0.4, pad=0.3,
         sfx=lambda d, v: [(d * 0.55, 'sad_trombone', 0.5)]),
    dict(say="[n] Then the box opens by itself. [hype] It's Dad! [up] Home from working away. [flat] He's been hiding in there since Tuesday.", fn=s_dad, music=1.2,
         sfx=lambda d, v: [(0.05, 'boom', 0.8), (0.3, 'cheer', 0.7)]),
    dict(say="[q] Why didn't you scream when I shook you? [n] Presents only scream when they're scared. [flat] And Dad's not scared of anything. [n] Except Nan's fruitcake.", fn=s_why, music=0.8),
    dict(say="[n] So in this town, every present screams. [flat] Except the best ones. [q] What would yours scream? [n] Comment below.", fn=s_end, music=1.0, pad=1.0),
]
