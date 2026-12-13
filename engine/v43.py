"""Short 43 — 'In this town, every time you say sorry, you shrink'... except Ellie, who never has. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, NAN
from v19 import pop

OUTFILE = 'Short 43 - Sorry Makes You Shrink.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 96; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 430; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'three metres': '3 metres', 'Two hundred': '200', 'two hundred': '200'}
HIGHLIGHT = ['sorry', 'sorry.', 'shrink.', 'tiny.', 'teapot.', 'ellie.', 'rude.', 'star.', 'hall.', 'grows', 'grow', 'foot.', 'today?', 'mean', 'except', 'nan.', '3']

ELLIE = dict(skin=SKIN2, shirt=hexc('7a4fd0'), sleeve=hexc('7a4fd0'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('2a1a10'), 'long'), seed=431)
BIG = 2.1
TINY = 0.36
MAYOR = dict(skin=SKIN, shirt=hexc('2b2b33'), sleeve=hexc('2b2b33'), tie=hexc('c8283a'), pants=hexc('2b2b33'), hair=(hexc('9a9a9a'), 'flat'), glasses=hexc('111111'), seed=432)
POSTIE = dict(skin=SKIN3, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), pants=hexc('2b2f3a'), hat=('cap', hexc('c8283a')), hair=(hexc('111111'), 'flat'), seed=433)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']
GOLD = (1.0, 0.85, 0.2)

def folk(i, scale=TINY):
    rng = random.Random(500 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])), scale=scale, seed=440 + i)

def town(t, hall=True):
    out = snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 100, 34)
    if hall:
        out += building(17, -4, 10, 9, 8, hexc('a3866a'), night=False, seed=7)
    return out

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34)

def tag(txt, y=420, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def tiny_crowd(t, n, cx, cz, spread=(4, 2.5), face=None, mood='flat', scale=TINY, seed=1, talk=0.0):
    rng = random.Random(seed); out = []
    for i in range(n):
        x = cx + rng.uniform(-spread[0], spread[0]); z = cz + rng.uniform(-spread[1], spread[1])
        yaw = math.atan2(face[0] - x, face[1] - z) if face else rng.uniform(-0.4, 0.4)
        out += character(M(T(x, 0, z), Ry(yaw)), folk(i, scale), dict(mouth=mood, eyes='open', talk=talk, hpitch=-0.35 if face else 0), t + i)
    return out

def star_hand(h):
    return [box(M(h, T(0, -0.3, 0.7), Rz(math.pi / 4), S(0.9, 0.9, 0.3)), GOLD, 1.0)]

def ptree(m, s=1.0, star=True, t=0.0):
    out = [box(M(m, T(0, 0.8 * s, 0), S(0.8 * s, 1.6 * s, 0.8 * s)), (0.4, 0.25, 0.12))]
    for i, (w, y) in enumerate(((5, 2.2), (4.0, 3.6), (3.0, 4.9), (1.9, 6.0), (1.0, 6.9))):
        out.append(box(M(m, T(0, y * s, 0), Ry(0.4 * i), S(w * s, 1.3 * s, w * s)), hexc('1f7a3a'), 0, 0.2))
        n = int(w * 2)
        for k in range(n):
            a = 2 * math.pi * k / n + i
            c = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)][(k + i + int(t * 3)) % 4]
            out.append(ball(M(m, T(math.cos(a) * w * .52 * s, (y - 0.4) * s, math.sin(a) * w * .52 * s), S(0.32 * s)), c, 1.0))
    if star:
        out.append(box(M(m, T(0, 7.9 * s, 0), Rz(math.pi / 4), S(0.8 * s, 0.8 * s, 0.25 * s)), GOLD, 1.0))
    return out

TREE = (3.0, -3.0); TS = 2.0

def teapot(m):
    pot = hexc('e8e8f0')
    return [ball(M(m, T(0, 1.4, 0), S(3.0, 2.6, 3.0)), pot), cyl(M(m, T(0, 2.8, 0), S(1.6, 0.3, 1.6)), pot),
            ball(M(m, T(0, 3.1, 0), S(0.5)), hexc('c8283a')),
            cyl(M(m, T(1.9, 1.8, 0), Rz(-0.9), S(0.35, 1.6, 0.35)), pot), box(M(m, T(-1.8, 1.6, 0), S(0.3, 1.4, 0.5)), pot),
            box(M(m, T(0.3, 1.1, 1.45), S(0.9, 1.3, 0.1)), hexc('6b3a1f'))]  # little door

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    k = ease(min(1, max(0, (sg - 0.3) / 0.35)))
    items = town(t, hall=False)
    a = dict(folk(1, lerp(0.95, 0.45, k)))
    items += character(M(T(-1.4, 0, 2), Ry(0.7)), a, dict(mouth='open' if 0.2 < sg < 0.45 else ('shock' if k > 0.5 else 'smile'), eyes='wide' if k > 0.5 else 'open',
                       talk=1.0 if 0.2 < sg < 0.4 else 0), t)
    items += character(M(T(1.4, 0, 2), Ry(-0.7)), folk(2, 0.95), dict(mouth='smile', eyes='open'), t)
    items += tiny_crowd(t, 10, 0, -2.5, (6, 1.5), mood='smile', seed=3)
    c = frame_cam([(-1.4, 0, 2), (1.4, 0, 2)], (0.05, 0.2, 1), fov=42, margin=1.35, height=5.4)
    ov = []
    if sg > 0.2: ov.append((ui.stamp('"SORRY"', bg=(250, 250, 252), fg=(20, 20, 20), size=90, rot=5), 300, 560, 1.0, pop(t, d * 0.2)))
    if sg > 0.55: ov.append((ui.stamp('SAY SORRY = SHRINK', bg=(230, 40, 40), size=76), 540, 400, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1560)

def s_gags(t, d, G):
    sg = t / d
    part = 0 if sg < 0.24 else (1 if sg < 0.52 else 2)
    if part == 0:  # bus queue
        items = town(t, hall=False) + [cyl(M(T(3.5, 2.5, 1.5), S(0.25, 5, 0.25)), hexc('555a66')),
                                       box(M(T(3.5, 5.2, 1.5), S(1.6, 1.0, 0.15)), hexc('c8283a'))]
        for i in range(6):
            items += character(M(T(2.2 - i * 1.1, 0, 1.6), Ry(0.6)), folk(i), dict(mouth='flat', eyes='open'), t)
        items += character(M(T(-4.6, 0, 0.6), Ry(0.6)), folk(7, 1.0), dict(mouth='flat', eyes='open'), t)
        c = dict(eye=(-1.0, 4.5, 14.0), target=(-1.0, 2.6, 1.0), fov=42)
        ov = [tag('THE BUS QUEUE')]
    elif part == 1:  # postman and the post
        items = town(t, hall=False)
        bob = 0.15 * abs(math.sin(t * 8))
        items += character(M(T(0.8, 0, 2), Ry(-0.4)), dict(POSTIE, scale=TINY), dict(walk=0.8, mouth='pant', eyes='tired', larm=(2.8, 0.2), rarm=(2.8, -0.2)), t)
        items += [box(M(T(0.8, 2.6 + bob, 2), Rz(0.15), S(3.2, 2.0, 0.2)), (0.97, 0.95, 0.9), 0, 0.05),
                  box(M(T(0.8, 2.9 + bob, 2.12), Rz(0.15), S(0.6, 0.5, 0.02)), hexc('c8283a'), 0, 0)]
        c = dict(eye=(0.4, 3.4, 12.5), target=(0.6, 2.0, 2), fov=40)
        ov = [tag('THE POSTMAN')]
    else:  # nan and the teapot
        items = lounge(t) + teapot(M(T(0.5, 0, 1.5))) + character(M(T(-1.6, 0, 3.2), Ry(0.3)), dict(NAN, scale=TINY), dict(mouth='smile', eyes='happy', rarm=(2.2, -0.3)), t)
        c = dict(eye=(-0.4, 3.0, 11), target=(-0.2, 1.8, 2), fov=40)
        ov = [tag("NAN'S NEW HOUSE")]
    return dict(items=items, cam=c, env=lounge_env(t) if part == 2 else day_env(t), ov=ov, cap_y=1560)

def s_me(t, d, G):
    sg = t / d
    items = town(t, hall=False)
    items += character(M(T(0, 0, 0), Ry(0.1)), dict(ELLIE, scale=BIG), dict(mouth='smile', eyes='open', larm=(0.2, 0.15), rarm=(0.2, -0.15)), t)
    items += tiny_crowd(t, 8, 0, 4.5, (5, 1.2), face=(0, 0), mood='open', seed=5)
    k = ease(sg)
    c = frame_cam([(0, 0, 0), (0, 0, 5)], (0.15, lerp(0.05, 0.12, k), 1), fov=lerp(44, 40, k), margin=1.22, height=5.6 * BIG)
    ov = [tag('ELLIE, 14', 330)]
    if sg > 0.4: ov.append((ui.stamp('SORRYS SAID: 0', bg=(30, 120, 70), size=80), 540, 1500, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1240)

def s_rude(t, d, G):
    sg = t / d
    items = town(t, hall=False)
    items += character(M(T(-3.5, 0, -1), Ry(0.5)), dict(ELLIE, scale=BIG), dict(mouth='flat', eyes='open', hpitch=0.3), t)
    items += tiny_crowd(t, 9, 3.0, 3.0, (2.4, 1.6), face=(1.8, 5), mood='open', seed=7, talk=1.0)
    c = frame_cam([(1.2, 0, 1.8), (4.6, 0, 4.4)], (0.25, 0.35, 1), fov=40, margin=1.3, height=2.6)
    ov = [(ui.stamp('RUDE', bg=(230, 40, 40), size=110), 540, 420, 1.0, pop(t, d * 0.3))] if sg > 0.3 else []
    if sg > 0.65: ov.append(tag('NEVER BUMPS INTO ANYTHING', 560, dark=True))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1640)

def ellie_tree_pose(sg, reach=0.0, lean=0.0, mood='smile'):
    return dict(mouth=mood, eyes='open', rarm=(lerp(0.4, 2.9, reach), -0.2), larm=(lerp(0.2, 1.2, reach), 0.3), lean=lean,
                rprop=star_hand if reach > 0.3 else None, hpitch=-0.3 * reach)

def s_tree(t, d, G):
    sg = t / d
    reach = ease(max(0, (sg - 0.65) / 0.35))
    items = town(t) + ptree(M(T(*TREE[:1], 0, TREE[1])) if False else M(T(TREE[0], 0, TREE[1])), TS, star=False, t=t)
    items += tiny_crowd(t, 12, TREE[0], 3.5, (6, 1.2), face=(TREE[0], TREE[1]), mood='sad', seed=9)
    if sg > 0.5:
        items += character(M(T(-4.5, 0, -1.0), Ry(0.6)), dict(ELLIE, scale=BIG), ellie_tree_pose(sg, reach), t)
    c = frame_cam([(TREE[0] - 3, 0, TREE[1]), (TREE[0] + 3, 0, TREE[1]), (-4.5, 0, -1), (TREE[0], 0, 4)], (0.05, 0.12, 1), fov=46, margin=1.05, height=16.5)
    ov = [tag('TOWN TREE: NO STAR', 330)]
    if sg > 0.5: ov.append((ui.stamp('EXCEPT ME', bg=(30, 120, 70), size=90), 540, 1500, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1300)

def s_fall(t, d, G):
    sg = t / d
    lean = ease(min(1, sg / 0.45)) * 0.35
    fall = ease(min(1, max(0, (sg - 0.45) / 0.3)))
    items = town(t)
    items += ptree(M(T(TREE[0], 0, TREE[1]), Rz(-fall * 1.45)), TS, star=False, t=t)
    items += tiny_crowd(t, 12, TREE[0], 3.5, (6, 1.2), face=(TREE[0], TREE[1]), mood='shock' if fall > 0.5 else 'open', seed=9)
    items += character(M(T(-4.5, 0, -1.0), Ry(0.6)), dict(ELLIE, scale=BIG), ellie_tree_pose(sg, 1.0, lean, 'shock' if fall > 0.3 else 'smile'), t)
    c = frame_cam([(-4.5, 0, -1), (19, 0, -4), (TREE[0], 0, 4)], (0.05, 0.12, 1), fov=46, margin=1.0, height=13)
    ov = []
    if fall >= 1: ov.append((ui.stamp('TOWN HALL: FLAT', bg=(230, 40, 40), size=86), 540, 420, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, shake=0.04 if 0.74 < sg < 0.86 else 0, flash=max(0, 1 - abs(sg - 0.75) / 0.03) * 0.5, cap_y=1300)

def fallen_tree(t):
    return ptree(M(T(TREE[0], 0, TREE[1]), Rz(-1.45)), TS, star=False, t=t)

def s_stare(t, d, G):
    sg = t / d
    items = town(t) + fallen_tree(t)
    items += character(M(T(-4.5, 0, -1.0), Ry(0.4)), dict(ELLIE, scale=BIG), dict(mouth='flat', eyes='wide', hpitch=0.35, rprop=star_hand, rarm=(0.6, -0.2)), t)
    items += tiny_crowd(t, 14, -3.0, 5.0, (4.0, 1.6), face=(-4.5, -1), mood='flat', seed=11)
    k = ease(sg)
    c = cam_lerp(((-1.5, 1.6, 13.5), (-4.2, 7.5, -1)), ((-2.0, 1.4, 12.0), (-4.3, 8.0, -1)), k, (44, 40))
    ov = [tag('200 TINY FACES', 330, dark=True)]
    return dict(items=items, cam=c, env=day_env(t), ov=ov, vig=0.3, cap_y=1640)

def s_sorry(t, d, G):
    sg = t / d
    said = sg > 0.4
    items = town(t) + fallen_tree(t)
    items += character(M(T(-4.5, 0, -1.0), Ry(0.4)), dict(ELLIE, scale=BIG), dict(mouth='sad' if not said else 'open', eyes='closed' if said and sg < 0.7 else 'open',
                       brows='sad', hpitch=0.25, larm=(0.3, 0.1), rarm=(0.3, -0.1)), t)
    c = frame_cam([(-4.5, 0, -1)], (0.25, 0.1, 1), fov=lerp(40, 34, ease(sg)), margin=1.0, height=5.6 * BIG, lift=3.0)
    ov = []
    if said: ov.append((ui.stamp('SORRY.', bg=(250, 250, 252), fg=(20, 20, 20), size=120, rot=3), 540, 1500, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, vig=0.4, cap_y=1700)

def s_grow(t, d, G):
    sg = t / d
    g = ease(min(1, max(0, (sg - 0.45) / 0.35)))
    items = town(t) + fallen_tree(t)
    items += character(M(T(-4.5, 0, -1.0), Ry(0.4)), dict(ELLIE, scale=BIG), dict(mouth='shock' if g > 0 else 'flat', eyes='wide', hpitch=0.25), t)
    rng = random.Random(13)
    for i in range(10):
        x = -3 + rng.uniform(-5, 5); z = 5 + rng.uniform(-1.6, 1.6)
        yaw = math.atan2(-4.5 - x, -1 - z)
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i, lerp(TINY, 0.95, g)), dict(mouth='grin' if g > 0.5 else 'open', eyes='happy' if g > 0.8 else 'wide',
                           larm=(2.6 * g, 0.4), rarm=(2.6 * g, -0.4), jump=0.3 * abs(math.sin(t * 6 + i)) if g >= 1 else 0), t)
    c = frame_cam([(-8, 0, 5), (2, 0, 5), (-4.5, 0, -1)], (0.2, 0.18, 1), fov=46, margin=1.05, height=lerp(9, 11.5, g))
    ov = []
    if g > 0: ov.append((ui.stamp('EVERYONE ELSE GROWS', bg=(30, 120, 70), size=80), 540, 420, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, flash=max(0, 1 - abs(sg - 0.45) / 0.04) * 0.4, cap_y=1640)

def s_mayor(t, d, G):
    sg = t / d
    g = ease(min(1, max(0, (sg - 0.7) / 0.2)))
    items = town(t) + fallen_tree(t)
    items += character(M(T(-2.2, 0, 1.5), Ry(0.5)), dict(MAYOR, scale=lerp(0.95, 1.25, g)), dict(mouth='sad' if sg < 0.7 else 'shock', eyes='open', brows='sad' if sg < 0.7 else None,
                       talk=1.0 if 0.35 < sg < 0.7 else 0, larm=(0.6, 0.2), rarm=(0.6, -0.2)), t)
    items += character(M(T(2.4, 0, 0.5), Ry(-0.5)), dict(ELLIE, scale=BIG), dict(mouth='smile', eyes='open', hpitch=-0.3), t)
    c = frame_cam([(-2.2, 0, 1.5), (2.4, 0, 0.5)], (0.1, 0.15, 1), fov=42, margin=1.3, height=6.4 * BIG)
    ov = [tag('ONLY IF YOU MEAN IT', 330, dark=True)]
    if sg > 0.72: ov.append((ui.stamp('MAYOR: +1 FOOT', bg=(30, 120, 70), size=84), 540, 1500, 1.0, pop(t, d * 0.72)))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1300)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t) + teapot(M(T(0.5, 0, 1.5)))
    items += character(M(T(-1.4, 0, 3.0), Ry(0.4)), dict(NAN, scale=TINY), dict(mouth='grin', eyes='happy', rarm=(2.6, -0.4)), t)
    items += character(M(T(-6.5, 0, 0.5), Ry(0.5)), dict(ELLIE, scale=1.0), dict(mouth='smile', eyes='open', larm=(0.3, 0.2)), t)
    c = cam_lerp(((-2.5, 4.5, 15), (-2.5, 3.0, 1.5)), ((-2.0, 3.2, 12.5), (-1.5, 2.4, 1.8)), ease(sg), (44, 42))
    ov = [tag('EVERYONE: NORMAL SIZE', 330)]
    if sg > 0.35: ov.append((ui.stamp('EXCEPT NAN', bg=(230, 40, 40), size=96), 540, 470, 1.0, pop(t, d * 0.35)))
    return dict(items=items, cam=c, env=lounge_env(t, warm=1.2), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[drama] In this town, every time you say sorry, you shrink. [flat] So everyone's tiny.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(d * 0.3, 'power_down', 0.5), (d * 0.55, 'boom', 0.6)]),
    dict(say="[n] The bus queue is ankle height. [flat] The postman is smaller than the post. [n] Nan said sorry to a door once. [flat] Now she lives in a teapot.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.24, 'whoosh', 0.4), (d * 0.52, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Ellie. [flat] I've never said sorry in my life. Not once. [n] So I'm three metres tall. [flat] I have to duck to get on the bus.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.4, 'ding', 0.5)]),
    dict(say="[n] Everyone thinks I'm rude. [whisper] Not one sorry. Ever. [flat] I just never bump into anything.", fn=s_rude, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'thud', 0.6)]),
    dict(say="[drama] But one day, the town Christmas tree needs its star. [n] Nobody can reach. [up] Except me.", fn=s_tree, music=0.9,
         sfx=lambda d, v: [(d * 0.5, 'riser', 0.5)]),
    dict(say="[n] I stretch up. [fast] I lean a bit too far. [drama] And the tree lands right on the town hall.", fn=s_fall, music=1.1, pad=0.4,
         sfx=lambda d, v: [(d * 0.45, 'whoosh', 0.7), (d * 0.75, 'boom', 1.0), (d * 0.8, 'thud', 0.8)]),
    dict(say="[n] The whole town stares at me. [flat] Two hundred tiny faces. [n] All waiting for one tiny word.", fn=s_stare, music=0.3),
    dict(say="[sad] So, for the first time ever, I say it. [drama] Sorry.", fn=s_sorry, music=0.2, pad=0.6,
         sfx=lambda d, v: [(d * 0.45, 'ding', 0.4)]),
    dict(say="[n] I wait to shrink. [flat] But I don't. [hype] Everyone else grows instead.", fn=s_grow, music=1.1,
         sfx=lambda d, v: [(d * 0.45, 'riser', 0.6), (d * 0.8, 'cheer', 0.7)]),
    dict(say="[n] Turns out, when you really mean it, sorry works the other way round. [flat] The mayor says sorry for calling me rude. [up] He grows a foot.", fn=s_mayor, music=0.9,
         sfx=lambda d, v: [(d * 0.72, 'pop', 0.7)]),
    dict(say="[n] So now, everyone's normal size. [flat] Except Nan. [n] She likes the teapot. [flat] She says sorry to the kettle every morning, just to stay cosy. [q] How many times have you said sorry today?", fn=s_end, music=1.0, pad=1.0),
]
