"""Short 56 — 'In this town, everyone ages backwards: you start at ninety and finish in a pram.' The bus driver is two; nursery is full of pensioners talking about their knees; big sister is three and still won't share the bathroom. Albie is the only one who ages forwards. This Christmas he and Grandad are both eleven: one year as best mates (biggest snowman, sledging, beat Dad at snowballs twelve nil). New Year's Eve Grandad gives him his watch: 'when I'm little, you look after me, like I looked after you.' Ten years later Albie pushes his pram to the park; Grandad still beats him at snowballs. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD
from v19 import pop, SITC

OUTFILE = 'Short 56 - Everyone Ages Backwards.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 560; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'ninety': '90', 'eleven': '11', 'twelve nil': '12-0', 'Ten years': '10 years', 'ten.': '10.', 'nine.': '9.', 'two.': '2.', 'three.': '3.'}
HIGHLIGHT = ['backwards.', 'forwards.', 'pram.', 'grandad', 'albie.', 'eleven.', 'same', 'watch.', 'snowballs.', 'knees.', 'bathroom.', 'two.', 'three.', 'remember']

ALBIE = dict(skin=SKIN2, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'curly'), hat=('beanie', hexc('c8283a')), scale=0.8, seed=561)
ALBIE_BIG = dict(ALBIE, scale=1.05)
GRANDKID = dict(skin=SKIN2, shirt=hexc('5a6a4a'), sleeve=hexc('5a6a4a'), tie=hexc('7a2b3a'), pants=hexc('4a4a52'), hair=(hexc('e0e0e0'), 'flat'),
                glasses=hexc('8a6a2a'), scale=0.8, seed=562)
GRANDBABY = dict(GRANDKID, scale=0.42)
OLDMAN = dict(GRANDKID, scale=1.0, seed=563)
DRIVER = dict(skin=SKIN, shirt=hexc('1e4fa0'), sleeve=hexc('1e4fa0'), pants=hexc('2b2f3a'), hair=(hexc('d9a441'), 'flat'), hat=('cap', hexc('1e4fa0')), scale=0.45, seed=564)
SIS = dict(skin=SKIN2, shirt=hexc('d06a9a'), sleeve=hexc('d06a9a'), pants=hexc('7a4fd0'), hair=(hexc('111111'), 'bun'), scale=0.45, seed=565)
DAD2 = dict(DAD, skin=SKIN2, hair=(hexc('111111'), 'flat'))

def pens(i):
    rng = random.Random(70 + i)
    c = ['8a6a4a', '6a7a8a', 'a05a5a', '5a7a5a', '7a5a8a'][i % 5]
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(c), sleeve=hexc(c), pants=hexc('4a4a52'), hair=(hexc(rng.choice(['e0e0e0', 'cfcfcf', 'bdbdbd'])), rng.choice(['flat', 'curly', 'bun'])),
                glasses=hexc('8a6a2a') if i % 2 else None, seed=700 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

# ---------- props ----------
def pram(m):
    out = [box(M(m, T(0, 2.0, 0), S(2.2, 1.4, 3.2)), hexc('1e3f70'), 0, 0.3),
           box(M(m, T(0, 3.0, -1.0), Rx(-0.5), S(2.2, 1.6, 1.4)), hexc('16305a'), 0, 0.3),
           box(M(m, T(0, 3.3, 2.2), Rx(0.6), S(0.15, 0.15, 1.6)), (0.3, 0.3, 0.3)),
           box(M(m, T(0, 3.8, 2.8), S(1.8, 0.2, 0.2)), (0.2, 0.2, 0.2))]
    for sx in (-1.1, 1.1):
        for sz in (-1.2, 1.2):
            out.append(cyl(M(m, T(sx, 0.6, sz), Rz(math.pi / 2), S(1.2, 0.25, 1.2)), (0.15, 0.15, 0.15)))
    return out

def stick_hand(h):
    return [box(M(h, T(0, -1.3, 0.2), S(0.2, 2.8, 0.2)), hexc('5a3a1a'))]

def wheel_hand(h):
    return [cyl(M(h, T(0.6, 0.1, 0.5), Rx(math.pi / 2), S(1.4, 0.15, 1.4)), (0.15, 0.15, 0.15))]

def watch_hand(h):
    return [cyl(M(h, T(0, 0.15, 0.55), Rx(math.pi / 2), S(0.65, 0.12, 0.65)), hexc('e0b030'), 0.3), cyl(M(h, T(0, 0.15, 0.62), Rx(math.pi / 2), S(0.5, 0.04, 0.5)), WHITE, 0.2)]

def snowball_hand(h):
    return [ball(M(h, T(0, 0.2, 0.4), S(0.45)), WHITE)]

def snowman(x, z, s=1.0, t=0.0):
    out = [ball(M(T(x, 1.6 * s, z), S(3.2 * s)), WHITE), ball(M(T(x, 4.0 * s, z), S(2.3 * s)), WHITE), ball(M(T(x, 5.8 * s, z), S(1.6 * s)), WHITE)]
    out += [box(M(T(x, 5.8 * s, z + 0.8 * s), Rx(math.pi / 2), S(0.25 * s, 0.9 * s, 0.25 * s)), hexc('e8702a')),
            cyl(M(T(x, 6.8 * s, z), S(1.3 * s, 0.15 * s, 1.3 * s)), BLACK), cyl(M(T(x, 7.4 * s, z), S(0.9 * s, 1.1 * s, 0.9 * s)), BLACK)]
    for sx in (-0.3, 0.3): out.append(ball(M(T(x + sx * s, 6.1 * s, z + 0.75 * s), S(0.18 * s)), BLACK))
    return out

def bus(x, z):
    out = [box(M(T(x, 3.6, z), S(14, 6.0, 5)), hexc('d42a2a'), 0, 0.3)]
    for i in range(5): out.append(box(M(T(x - 5 + i * 2.5, 4.4, z + 2.52), S(2.0, 1.8, 0.05)), (0.6, 0.8, 0.95), 0.3))
    for sx in (-4.5, 4.5): out.append(cyl(M(T(x + sx, 0.9, z + 2.3), Rx(math.pi / 2), S(1.8, 0.5, 1.8)), (0.12, 0.12, 0.12)))
    out.append(box(M(T(x, 6.9, z + 2.4), S(5, 0.7, 0.2)), hexc('111111'), 0.4))
    return out

def blocks(x, z, n=5, seed=1):
    rng = random.Random(seed)
    return [box(M(T(x + rng.uniform(-1.5, 1.5), 0.4 + 0.8 * (i // 3), z + rng.uniform(-1, 1)), Ry(rng.uniform(0, 1)), S(0.8)), hexc(rng.choice(['e04040', '3a8fd0', 'f2c94c', '3aa04a']))) for i in range(n)]

# ---------- sets ----------
def garden(t, n=150):
    items = ground(hexc('eef2f8'))
    items += building(0, -14, 18, 10, 10, hexc('b56f5a'), seed=2)
    items += tree_pine(10, -8, 0.8, snow=True, star=False) + tree_pine(-10, -9, 1.0, snow=True, star=False)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def day_env(lights=()):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30, lights=list(lights))

def nursery():
    items = room(floor=hexc('8fc0e0'), wall=hexc('f6e27a'), wall2=hexc('f0d860'), w=26, d=20, h=11)
    for i in range(6):
        items.append(box(M(T(-10 + i * 4, 8.5, -9.6), S(2.6, 2.6, 0.1)), hexc(['e04040', '3a8fd0', '3aa04a', 'f08a30', '7a4fd0', 'e070a0'][i]), 0.2))
    return items

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = garden(t, 80)
    if sg < 0.5:
        items += character(M(T(0, 0, 1.0), Ry(0.1)), OLDMAN, dict(mouth='smile', eyes='tired', lean=0.15, rarm=(0.9, -0.1), rprop=stick_hand), t)
        c = frame_cam([(0, 0, 1.0)], (0.1, 0.15, 1), fov=40, margin=1.7, height=6.4)
        ov = [tag('DAY ONE', 330), tag('AGE: 90', 430, dark=True), st('EVERYONE AGES BACKWARDS', t, 0.3, bg=(230, 160, 30), size=66)]
    else:
        items += pram(M(T(0, 0, 1.0), Ry(0.5)))
        items += character(M(T(0, 2.4, 1.2), Ry(0.5)), GRANDBABY, dict(SITC, mouth='grin', eyes='happy', larm=(2.2, 0.3), rarm=(2.2, -0.3)), t)
        c = frame_cam([(0, 0, 1.0)], (0.15, 0.2, 1), fov=40, margin=1.8, height=5.0)
        ov = [tag('THE END', 330), tag('A PRAM', 430, dark=True), st('90 → 0', t, d * 0.5, bg=(30, 30, 40), size=110)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_bus(t, d, G):
    sg = t / d
    items = snowy_street(t, night=False, with_party=False) + bus(0, -6)
    items += character(M(T(0.3, 0, 1.6), Ry(0.0)), DRIVER, dict(mouth='grin', eyes='happy', larm=(1.4, 0.2), rarm=(1.4, -0.2), rprop=wheel_hand), t)
    c = dict(eye=(1.8, 3.6, 9.5), target=(0.1, 2.6, 1.6), fov=38)
    ov = [tag('THE BUS DRIVER'), tag('AGE: 2', 430, dark=True)]
    if sg > 0.5: ov.append(st('VERY GOOD', t, d * 0.5, bg=(30, 160, 80), size=100))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_nursery(t, d, G):
    sg = t / d
    items = nursery()
    pos = ((-4.2, -1.0), (-2.1, -2.4), (0.0, -2.9), (2.1, -2.4), (4.2, -1.0))
    for i, (x, z) in enumerate(pos):
        yaw = 0.25 * (-x / 4.2)
        items += character(M(T(x, 0, z), Ry(yaw)), pens(i), dict(SITC, jump=-1.25, mouth='open' if int(t * 2 + i) % 3 == 0 else 'flat', eyes='tired', talk=0.4 if i % 2 else 0,
                           larm=(0.6, 0.2), rarm=(0.9, -0.2) if i % 2 else (0.4, -0.2)), t)
    items += blocks(0, 0.6, 7, 3)
    c = frame_cam([p[0:1] + (0,) + p[1:] for p in pos], (0.0, 0.25, 1), fov=46, margin=1.1, height=4.5)
    ov = [tag('NURSERY')]
    if sg > 0.45: ov.append(st('KNEES. ALL DAY.', t, d * 0.45, size=100))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_sis(t, d, G):
    sg = t / d
    items = room(floor=hexc('d8d8dc'), wall=hexc('9ac8d8'), w=24, d=20, h=11)
    items += [box(M(T(0, 4.0, -9.6), S(4.0, 8.0, 0.3)), hexc('f5f5f5'), 0, 0.1), box(M(T(1.4, 4.0, -9.4), S(0.3, 0.3, 0.3)), hexc('e0b030'))]
    items += character(M(T(0, 0, -8.0), Ry(0.0)), SIS, dict(mouth='flat', eyes='tired', larm=(1.0, -0.9), rarm=(1.0, 0.9)), t)
    items += character(M(T(3.2, 0, -7.0), Ry(-0.6)), ALBIE, dict(mouth='sad', eyes='tired'), t)
    c = frame_cam([(0, 0, -8.0), (3.2, 0, -7.0)], (0.0, 0.15, 1), fov=40, margin=1.35, height=5.2)
    ov = [tag('BIG SISTER'), tag('AGE: 3', 430, dark=True)]
    if sg > 0.45: ov.append(st("WON'T SHARE THE BATHROOM", t, d * 0.45, size=62))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = garden(t, 100)
    k = ease(min(1, max(0, (sg - 0.5) / 0.4)))
    items += character(M(T(0, 0, 1.0), Ry(0.0)), dict(ALBIE, scale=lerp(0.8, 1.05, k)), dict(mouth='flat', eyes='open'), t)
    items += character(M(T(-3.2, 0, 0.0), Ry(0.4)), dict(MUM, scale=lerp(1.0, 0.7, k)), dict(mouth='smile', eyes='open'), t)
    items += character(M(T(3.2, 0, 0.0), Ry(-0.4)), dict(DAD2, scale=lerp(1.0, 0.7, k)), dict(mouth='smile', eyes='open'), t)
    c = frame_cam([(-3.2, 0, 0), (3.2, 0, 0), (0, 0, 1.0)], (0.0, 0.15, 1), fov=42, margin=1.2, height=6.8)
    ov = [tag('ALBIE, 11')]
    if sg > 0.2: ov.append(st('AGES FORWARDS', t, d * 0.2, bg=(30, 120, 200), size=100))
    if sg > 0.6: ov.append(tag('ME: BIGGER. THEM: SMALLER.', 430, dark=True, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_same(t, d, G):
    sg = t / d
    items = garden(t, 100)
    items += tree_pine(-6, -3, 1.0, lights=True, t=t, star=True, snow=True)
    j = abs(math.sin(t * 5)) * 0.4 if sg > 0.55 else 0
    items += character(M(T(-1.4, 0, 1.0), Ry(0.3)), GRANDKID, dict(mouth='grin', eyes='happy', jump=j, larm=(2.6 if sg > 0.55 else 0.4, 0.4)), t)
    items += character(M(T(1.4, 0, 1.0), Ry(-0.3)), ALBIE, dict(mouth='grin', eyes='happy', jump=j, rarm=(2.6 if sg > 0.55 else 0.4, -0.4)), t)
    c = frame_cam([(-1.4, 0, 1.0), (1.4, 0, 1.0)], (0.0, 0.15, 1), fov=lerp(42, 36, ease(sg)), margin=1.5, height=5.4)
    ov = [tag('GRANDAD'), tag('AGE: 11', 430, dark=True)]
    if sg > 0.45: ov.append(st('SAME AGE. ONE YEAR ONLY.', t, d * 0.45, bg=(230, 160, 30), size=62))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_montage(t, d, G):
    sg = t / d
    if sg < 0.3:
        items = garden(t, 100) + snowman(0, -2, 1.5, t)
        items += character(M(T(-3.6, 0, 0.5), Ry(0.5)), GRANDKID, dict(mouth='grin', eyes='happy', larm=(2.6, 0.3), rarm=(2.6, -0.3)), t)
        items += character(M(T(3.6, 0, 0.5), Ry(-0.5)), ALBIE, dict(mouth='grin', eyes='happy', larm=(2.6, 0.3), rarm=(2.6, -0.3)), t)
        c = frame_cam([(-3.6, 0, 0.5), (3.6, 0, 0.5), (0, 0, -2)], (0.0, 0.2, 1), fov=44, margin=1.1, height=11.5)
        ov = [st('BIGGEST SNOWMAN ON THE STREET', t, 0.2, size=56)]
        return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)
    if sg < 0.62:
        k = (sg - 0.3) / 0.32
        items = ground(hexc('eef2f8')) + snow(t, (0, 0, 0), 80, 30) + tree_pine(-8, -10, 1.2, snow=True, star=False)
        z = lerp(-6, 4, k); y = lerp(3.0, 0.0, k)
        sled = M(T(0, y, z), Rx(0.3 * (1 - k)))
        items += [box(M(sled, T(0, 0.4, 0), S(2.6, 0.3, 5.0)), hexc('c8283a'))]
        items += character(M(sled, T(0, 0.5, 2.0)), DRIVER, dict(SITC, mouth='grin', eyes='happy', jump=-1.25, larm=(1.0, 0.5), rarm=(1.0, -0.5)), t)
        items += character(M(sled, T(0.6, 0.5, 0.2)), GRANDKID, dict(SITC, mouth='grin', eyes='happy', jump=-1.25, larm=(1.0, 0.5), rarm=(1.0, -0.5)), t)
        items += character(M(sled, T(-1.1, 0.5, -1.4)), ALBIE, dict(SITC, mouth='shock', eyes='wide', jump=-1.25, larm=(1.0, 0.6), rarm=(1.0, -0.6)), t)
        c = dict(eye=(3.0, y + 8.5, z + 14.0), target=(0, y + 2.8, z), fov=44)
        ov = [tag('SLEDGING'), tag('DRIVER: AGE 2', 430, dark=True)]
        return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)
    k = (sg - 0.62) / 0.38
    items = garden(t, 100)
    items += character(M(T(-2.4, 0, 2.0), Ry(0.9)), GRANDKID, dict(mouth='grin', eyes='happy', rarm=(2.4, -0.2), rprop=snowball_hand), t)
    items += character(M(T(-0.4, 0, 2.6), Ry(0.9)), ALBIE, dict(mouth='grin', eyes='happy', larm=(2.4, 0.2), lprop=snowball_hand), t)
    hit = k > 0.5
    items += character(M(T(4.0, 0, -1.0), Ry(-0.9)), DAD2, dict(mouth='shock' if hit else 'flat', eyes='wide' if hit else 'open', lean=-0.3 if hit else 0), t)
    for i in range(3):
        f = (k * 3 + i * 0.33) % 1
        items.append(ball(M(T(lerp(-1.4, 4.0, f), 4.5 + 1.5 * math.sin(f * math.pi), lerp(2.3, -1.0, f)), S(0.4)), WHITE))
    if hit: items.append(ball(M(T(4.0, 6.0, -0.4), S(1.0)), WHITE))
    c = frame_cam([(-2.4, 0, 2.0), (-0.4, 0, 2.6), (4.0, 0, -1.0)], (0.0, 0.18, 1), fov=42, margin=1.15, height=7.0)
    ov = [tag('SNOWBALLS VS DAD')]
    if hit: ov.append(st('12 - 0', t, d * (0.62 + 0.38 * 0.5), bg=(30, 30, 40), size=130))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def couch_scene(t, gpose=None, apose=None):
    items = lounge(t, fire=True) + couch(0, -2.0)
    items += [box(M(T(-9, 6.5, -10.3), S(5, 4, 0.1)), (0.1, 0.12, 0.3), 0.4)]
    for i in range(5):
        items.append(ball(M(T(-10.5 + i * 0.8, 7.5 + 0.5 * math.sin(t * 3 + i), -10.2), S(0.3)), [(1, .3, .3), (1, .85, .2), (.3, .6, 1)][i % 3], 1.0))
    gp = dict(SITC, mouth='flat', eyes='tired', hpitch=0.25); gp.update(gpose or {})
    ap = dict(SITC, mouth='flat', eyes='open', hyaw=-0.4); ap.update(apose or {})
    items += character(M(T(-1.2, 1.2, -1.2), Ry(0.15)), GRANDKID, gp, t)
    items += character(M(T(1.2, 1.2, -1.2), Ry(-0.15)), ALBIE, ap, t)
    return items

def s_past(t, d, G):
    sg = t / d
    items = garden(t, 60)
    items += character(M(T(-1.6, 0, 0.8), Ry(0.5)), OLDMAN, dict(mouth='grin', eyes='happy', rarm=(1.5, -0.4), rprop=snowball_hand if sg > 0.66 else None, lean=0.1), t)
    items += character(M(T(1.2, 0, 1.2), Ry(-0.5)), dict(ALBIE, scale=0.5), dict(mouth='grin', eyes='happy', jump=abs(math.sin(t * 5)) * 0.3), t)
    c = frame_cam([(-1.6, 0, 0.8), (1.2, 0, 1.2)], (0.0, 0.15, 1), fov=40, margin=1.45, height=6.6)
    ov = [tag('WHEN I WAS LITTLE'), tag('GRANDAD WAS BIG', 430, dark=True)]
    lab = 'BIKE' if sg < 0.45 else ('SHOELACES' if sg < 0.66 else 'SNOWBALLS')
    t0 = 0.0 if sg < 0.45 else (0.45 if sg < 0.66 else 0.66)
    if sg > 0.25: ov.append(st('HE TAUGHT ME: ' + lab, t, d * max(0.25, t0), bg=(30, 120, 200), size=64))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_santa(t, d, G):
    sg = t / d
    asleep = sg > 0.45
    items = couch_scene(t, gpose=dict(mouth='open' if asleep else 'grin', eyes='closed' if asleep else 'happy', hpitch=0.0, roll=0.35 if asleep else 0.0),
                        apose=dict(mouth='flat' if asleep else 'grin', eyes='tired' if asleep else 'happy'))
    c = frame_cam([(-1.2, 0, -1.6), (1.2, 0, -1.6)], (0.0, 0.15, 1), fov=40, margin=1.5, height=5.0)
    ov = [tag('WAITING FOR SANTA')]
    if asleep: ov.append(st('CLASSIC GRANDAD', t, d * 0.45, bg=(30, 30, 40), size=96))
    return dict(items=items, cam=c, env=couch_env(t), ov=ov, cap_y=1600)

def couch_env(t):
    e = lounge_env(t, 0.8); e['lights'] = list(e['lights']) + [((0, 6, 6), (0.9, 0.8, 0.65), 14)]; return e

def s_nye(t, d, G):
    sg = t / d
    items = couch_scene(t, gpose=dict(mouth='sad' if sg > 0.3 else 'flat'))
    c = frame_cam([(-1.2, 0, -1.6), (1.2, 0, -1.6)], (0.0, 0.15, 1), fov=lerp(40, 34, ease(sg)), margin=1.5, height=5.0)
    ov = [tag("NEW YEAR'S EVE")]
    if 0.3 < sg < 0.62: ov.append(st('NEXT YEAR: 10', t, d * 0.3, bg=(30, 30, 40), size=100))
    if 0.62 < sg: ov.append(st("THEN HE WON'T REMEMBER", t, d * 0.62, bg=(30, 120, 200), size=62))
    return dict(items=items, cam=c, env=couch_env(t), ov=ov, cap_y=1600)

def s_watch(t, d, G):
    sg = t / d
    give = sg < 0.35
    items = couch_scene(t, gpose=dict(mouth='smile', eyes='open', hyaw=0.5, rarm=(1.5, -0.6), rprop=watch_hand if give else None),
                        apose=dict(mouth='sad' if sg > 0.35 else 'open', eyes='open', hyaw=-0.5, larm=(1.4, 0.4), lprop=None if give else watch_hand))
    c = dict(eye=(0.0, 5.8, 12.0), target=(0, 4.2, -1.2), fov=lerp(36, 32, ease(sg)))
    ov = [tag("GRANDAD'S WATCH")]
    if sg > 0.4: ov.append(tag('"WHEN I\'M LITTLE, YOU LOOK AFTER ME"', 430, dark=True, size=42))
    if sg > 0.72: ov.append(tag('"LIKE I LOOKED AFTER YOU"', 530, dark=True, size=46))
    return dict(items=items, cam=c, env=couch_env(t), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = garden(t, 100)
    hit = 0.42 < sg < 0.7
    items += character(M(T(1.8, 0, 0.6), Ry(-0.6)), ALBIE_BIG, dict(mouth='shock' if hit else 'grin', eyes='wide' if hit else 'happy', larm=(1.4, 0.0), rarm=(1.4, 0.0)), t)
    items += pram(M(T(-1.0, 0, 1.6), Ry(-0.6)))
    items += character(M(T(-1.1, 2.4, 1.7), Ry(0.3)), GRANDBABY, dict(SITC, mouth='grin', eyes='happy', rarm=(2.6, -0.3), larm=(2.6, 0.3)), t)
    if sg < 0.42:
        f = sg / 0.42
        items.append(ball(M(T(lerp(-1.0, 1.8, f), 4.0 + 2.0 * math.sin(f * math.pi), lerp(1.6, 0.8, f)), S(0.35)), WHITE))
    if hit: items.append(ball(M(T(1.8, 7.0, 1.1), S(0.9)), WHITE))
    c = frame_cam([(1.8, 0, 0.6), (-1.0, 0, 1.6)], (0.0, 0.15, 1), fov=42, margin=1.35, height=7.0)
    ov = [tag('10 YEARS LATER')]
    if hit: ov.append(st('STILL UNDEFEATED', t, d * 0.42, bg=(30, 30, 40), size=90))
    if sg > 0.7: ov.append(st('ONE YEAR SAME AGE AS YOUR GRANDAD?', t, d * 0.7, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=0.3 * max(0, 1 - abs(sg - 0.42) / 0.04), cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, everyone ages backwards. [flat] You start at ninety. You finish in a pram.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.5, 'whoosh', 0.5), (d * 0.55, 'pop', 0.5)]),
    dict(say="[n] The bus driver is two. [flat] He's very good.", fn=s_bus, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] Nursery is full of pensioners. [flat] They just talk about their knees.", fn=s_nursery, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'thud', 0.5)]),
    dict(say="[n] My big sister is three. [flat] She still won't share the bathroom.", fn=s_sis, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'door', 0.6)]),
    dict(say="[n] Me? I'm Albie. [flat] I'm the only one who ages forwards. [n] Every year I get bigger. [flat] Everyone else gets smaller.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.2, 'thud', 0.5), (d * 0.5, 'riser', 0.3)]),
    dict(say="[n] When I was little, Grandad was big. [n] He taught me to ride a bike. To tie my shoes. [up] To throw a snowball.", fn=s_past, music=0.7,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.25, 'ding', 0.4), (d * 0.66, 'pop', 0.5)]),
    dict(say="[drama] But this Christmas, Grandad and me are both eleven. [up] Same age. For one year only.", fn=s_same, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'boom', 0.6), (d * 0.55, 'cheer', 0.5)]),
    dict(say="[n] We build the biggest snowman on the street. [n] The bus driver takes us sledging. [hype] We beat Dad at snowballs, twelve nil.", fn=s_montage, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'whoosh', 0.6), (d * 0.62, 'whoosh', 0.5), (d * 0.8, 'thud', 0.7), (d * 0.82, 'cheer', 0.5)]),
    dict(say="[n] We wait up all night for Santa. [flat] Grandad falls asleep first. Classic Grandad.", fn=s_santa, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'sad_trombone', 0.4)]),
    dict(say="[sad] On New Year's Eve, Grandad goes quiet. [n] Next year, he'll be ten. Then nine. [flat] Then he won't remember any of this.", fn=s_nye, music=0.4,
         sfx=lambda d, v: [(d * 0.3, 'thud', 0.3)]),
    dict(say="[n] So he gives me his watch. [sad] He says, when I'm little, you look after me. [n] Like I looked after you.", fn=s_watch, music=0.5,
         sfx=lambda d, v: [(d * 0.1, 'ding', 0.4), (d * 0.72, 'riser', 0.3)]),
    dict(say="[n] Ten years later, I push his pram to the park. [flat] He still beats me at snowballs. [q] What would you do with one year the same age as your grandad?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.42, 'thud', 0.8), (d * 0.7, 'pop', 0.5)]),
]
