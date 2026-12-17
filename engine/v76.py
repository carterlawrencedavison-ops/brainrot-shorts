"""Short 76 — 'In this town, every time you scroll on your phone, your thumb gets bigger.' Teenagers have thumbs the size of car doors (they walk sideways); Grandad's on Facebook all day and his thumb has its own parking space; nobody can do up a button, so the whole town wears jumpers. Ezra is the only one without a phone (Mum: when you're thirty), so he's the only one with normal thumbs. Christmas Eve: nobody has wrapped a single present, because you can't use sellotape with a thumb the size of a sofa (Dad tried; he's taped himself to the fridge). Ezra wraps them all: Mum's, Nan's, the whole street's, the mayor's, four thousand by midnight. Christmas morning the whole town brings him one present: a phone. He looks at it, looks at the town, wraps it back up and gives it to Grandad. Grandad's thumb now has its own postcode. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge, lounge_env, kitchen
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk, street, day_env
from v71 import facade

OUTFILE = 'Short 76 - Giant Thumbs Town.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 760; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'thirty.': '30.', 'four thousand': '4,000'}
HIGHLIGHT = ['thumb', 'bigger.', 'sideways.', 'parking', 'space.', 'jumpers.', 'ezra.', 'phone.', '30.', 'thumbs.', 'shoelaces.',
             'present.', 'fridge.', '4,000', 'midnight.', 'grandad.', 'postcode.', 'phone?']

EZRA = dict(skin=SKIN2, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('2b2f3a'), hair=(hexc('1a1a1a'), 'spiky'), scale=0.8, seed=761)
MAYOR = dict(skin=SKIN3, shirt=hexc('1a1a20'), sleeve=hexc('1a1a20'), pants=hexc('1a1a20'), tie=hexc('f2c94c'), hair=(hexc('cccccc'), 'flat'), seed=762)
NANX = dict(NAN, shirt=hexc('c8283a'))
DADX = dict(DAD, shirt=hexc('3a8fb0'))
SKINS = [SKIN, SKIN2, SKIN3]

# ---------- props ----------
def thumb(s, skin=SKIN, up=True):
    """giant thumbs-up fist at the hand, scale s, always pointing world-up"""
    def f(hand):
        pos = hand[:3, 3]
        fist = M(T(float(pos[0]), float(pos[1]) - 0.1 * s, float(pos[2])))
        out = [box(M(fist, S(0.9 * s, 0.8 * s, 0.8 * s)), skin, 0, 0.35)]
        L = 0.85 * s
        out += [box(M(fist, T(0.12 * s, 0.4 * s + L * 0.5, 0), S(0.4 * s, L, 0.4 * s)), skin, 0, 0.4),
                box(M(fist, T(0.12 * s, 0.4 * s + L * 0.8, 0.2 * s + 0.02), S(0.28 * s, 0.3 * s, 0.03)), hexc('f7e0d0'), 0, 0.05)]
        return out
    return f

SIDE = dict(larm=(0.2, 1.25), rarm=(0.2, 1.25))

def phone_glow(hand):
    return phone_prop((0.35, 0.7, 1.0))(hand)

def scroller(x, z, yaw, i, t, s=2.0, kid=False, **pose):
    stl = folk(i, scale=0.8 if kid else 1.0)
    sk = stl['skin']
    p = dict(rarm=(0.2, 1.25), larm=(1.3, 0.2), rprop=thumb(s, sk), lprop=phone_glow, mouth='flat', eyes='tired', hpitch=0.3)
    p.update(pose)
    return character(M(T(x, 0, z), Ry(yaw)), stl, p, t + i)

def gift_pile(cx, cz, n, seed=1, spread=3.0):
    rng = random.Random(seed)
    cols = [hexc(c) for c in ['d42a2a', '2e8b3a', '2f7de0', 'e0a030', '8a3ab0', 'f2f2f2']]
    out = []
    for k in range(n):
        layer, j = divmod(k, 9)
        a = j / 9 * 6.28 + layer
        r = spread * (1 - layer * 0.18) * rng.uniform(0.3, 1.0)
        sz = rng.uniform(0.7, 1.2)
        out += gift(M(T(cx + math.cos(a) * r, sz / 2 + layer * 0.9, cz + math.sin(a) * r * 0.6), Ry(rng.uniform(0, 3))), rng.choice(cols), s=sz)
    return out

def tape_strips(cx, cy, cz, n=5):
    out = []
    for k, y in enumerate((0.8, 1.8, 2.8, 3.5, 6.1)):
        out.append(box(M(T(cx, y, cz), Rz(0.25 * (-1) ** k), S(5.4, 0.35, 0.05)), (0.85, 0.85, 0.8), 0.15, 0))
    return out

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 30)
    for i, (x, z, yaw) in enumerate([(-3.2, -0.5, 0.4), (0.2, -2.0, 0.0), (3.4, -0.2, -0.4)]):
        items += scroller(x, z, yaw, i, t, s=1.6 + 1.2 * ease(min(1, sg * 1.5)))
    c = frame_cam([(-3.2, 0, -0.5), (3.4, 0, -0.2), (0.2, 0, -2.0)], (0.0, 0.18, 1), fov=42, margin=1.05, height=6.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.3: ov.append(st('SCROLL = BIGGER THUMB', t, d * 0.3, size=76, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def s_teens(t, d, G):
    sg = t / d
    items = street(t, 20)
    for i in range(3):
        x = -4.5 + t * 1.1 + i * 3.4
        stl = folk(3 + i, scale=0.85)
        items += character(M(T(x - 2.0, 0, -1.0 - i * 2.5), Ry(0.0)), stl,
                           dict(jump=0.25 * abs(math.sin(t * 8 + i)), lleg=0.3 * math.sin(t * 8 + i), rleg=-0.3 * math.sin(t * 8 + i), **SIDE, rprop=thumb(3.2, stl['skin']), lprop=thumb(3.2, stl['skin']), mouth='flat', eyes='tired'), t + i)
    c = frame_cam([(-6, 0, -1.0), (6, 0, -6.0)], (0.0, 0.15, 1), fov=40, margin=1.0, height=6.5)
    ov = [tag('TEENAGERS')]
    if sg > 0.5: ov.append(st('WALK SIDEWAYS', t, d * 0.5, bg=(46, 139, 58), size=96, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_grandad(t, d, G):
    sg = t / d
    items = street(t, 20) + car(3.2, -1.5, hexc('c8283a'), rot=0.0)
    items += [box(M(T(0.4, 0.03, -1.5), S(0.25, 0.04, 6)), WHITE, 0, 0), box(M(T(-6.2, 0.03, -1.5), S(0.25, 0.04, 6)), WHITE, 0, 0)]
    items += character(M(T(-2.8, 0, -0.5), Ry(0.35)), GRANDAD, dict(larm=(0.3, 1.25), rarm=(1.3, -0.2), lprop=thumb(4.5), rprop=phone_glow,
                       mouth='grin', eyes='happy', hpitch=0.3), t)
    c = frame_cam([(-7.0, 0, -0.5), (3.2, 0, -1.5)], (0.0, 0.2, 1), fov=40, margin=1.05, height=7.5)
    ov = [tag('GRANDAD: FACEBOOK ALL DAY', size=50)]
    if sg > 0.45: ov.append(st('OWN PARKING SPACE', t, d * 0.45, size=80, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_buttons(t, d, G):
    sg = t / d
    items = lounge(t)
    fum = math.sin(t * 12) * 0.25
    items += character(M(T(0, 0, 1.0), Ry(0.0)), DADX, dict(rarm=(0.5 + fum, 1.1), larm=(0.5 - fum, 1.1), rprop=thumb(2.4), lprop=thumb(2.4),
                       mouth='shock' if sg < 0.55 else 'flat', eyes='wide' if sg < 0.55 else 'tired'), t)
    c = frame_cam([(-3.5, 0, 1.0), (3.5, 0, 1.0)], (0.1, 0.12, 1), fov=38, margin=1.2, height=7.0)
    ov = [tag('NOBODY CAN DO UP A BUTTON', size=50)]
    if sg > 0.55: ov.append(st('JUMPERS ONLY', t, d * 0.55, bg=(46, 139, 58), size=100, y=1460))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 20)
    items += scroller(-4.2, -3.5, 0.5, 6, t, s=2.8)
    items += scroller(3.8, -3.8, -0.5, 7, t, s=2.8)
    items += character(M(T(0, 0, 0.5), Ry(0.0)), EZRA, dict(mouth='flat', eyes='open', larm=(1.0, 0.3), rarm=(1.0, -0.3)), t)
    c = frame_cam([(-4.2, 0, -3.5), (3.8, 0, -3.8), (0, 0, 0.5)], (0.0, 0.18, 1), fov=40, margin=1.0, height=5.8)
    ov = [tag('EZRA, 11')]
    if sg > 0.3: ov.append(st('NO PHONE', t, d * 0.3, bg=(30, 30, 40), size=100, y=1400))
    if sg > 0.65: ov.append(tag("MUM: 'WHEN YOU'RE 30'", 1560, dark=True, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def s_laces(t, d, G):
    sg = t / d
    items = street(t, 20)
    items += scroller(-3.6, -2.0, 0.5, 8, t, s=2.6, mouth='grin', eyes='happy', hpitch=0.0)
    items += scroller(3.6, -2.2, -0.5, 9, t, s=2.6, mouth='grin', eyes='happy', hpitch=0.0)
    kneel = sg > 0.45
    items += character(M(T(0, 0, 0.8), Ry(0.0)), EZRA, dict(mouth='flat', eyes='open', lean=0.5 if kneel else 0.0, jump=-0.5 if kneel else 0,
                       lleg=-1.2 if kneel else 0, larm=(0.8, 0.3) if kneel else (0, 0), rarm=(0.8, -0.3) if kneel else (0, 0)), t)
    c = frame_cam([(-3.6, 0, -2.0), (3.6, 0, -2.2), (0, 0, 0.8)], (0.0, 0.18, 1), fov=40, margin=1.0, height=5.8)
    ov = [tag('TINY THUMBS LOL')]
    if sg > 0.45: ov.append(st('CAN TIE SHOELACES', t, d * 0.45, bg=(46, 139, 58), size=80, y=1420))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_eve(t, d, G):
    sg = t / d
    items = lounge(t)
    items += [box(M(T(-1.5 + k * 1.6, 0.6, -2.0 + (k % 2) * 0.6), Ry(0.3 * k), S(1.2, 1.2, 1.2)), hexc('a07850')) for k in range(3)]
    items += character(M(T(-3.6, 0, 0.6), Ry(0.4)), MUM, dict(mouth='shock', eyes='wide', larm=(0.4, 1.2), rarm=(0.4, 1.2), lprop=thumb(2.4), rprop=thumb(2.4)), t)
    c = frame_cam([(-6.6, 0, 0.6), (1.8, 0, -1.4)], (0.0, 0.18, 1), fov=40, margin=1.05, height=7.0)
    ov = [tag('CHRISTMAS EVE')]
    if sg > 0.5: ov.append(st('0 PRESENTS WRAPPED', t, d * 0.5, size=80, y=1460))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_dad_tape(t, d, G):
    sg = t / d
    items = kitchen(t)
    items += [box(M(T(4.5, 4.5, -7.6), S(3.6, 9.0, 2.4)), hexc('e8eef2'), 0, 0.1), box(M(T(3.0, 5.5, -6.35), S(0.2, 2.0, 0.2)), hexc('9aa0a8'))]
    items += character(M(T(4.5, 0, -5.9), Ry(0.0)), DADX, dict(mouth='flat', eyes='tired', larm=(0.1, 1.25), rarm=(0.1, 1.25), lprop=thumb(2.0), rprop=thumb(2.0)), t)
    if sg > 0.4:
        items += tape_strips(4.5, 4.0, -5.3)
    c = frame_cam([(2.0, 0, -5.9), (7.0, 0, -5.9)], (0.0, 0.1, 1), fov=38, margin=1.25, height=7.5)
    ov = [tag('SELLOTAPE vs GIANT THUMBS', size=50)]
    if sg > 0.55: ov.append(st('DAD TRIED', t, d * 0.55, bg=(30, 30, 40), size=100, y=1480))
    return dict(items=items, cam=c, env=lounge_env(t, 0.6), ov=ov, cap_y=1720)

def s_mayor(t, d, G):
    sg = t / d
    items = facade(t) + [box(M(T(0, 0.6, -4.5), S(6, 1.2, 3)), hexc('8a5a2b'))]
    items += character(M(T(0, 1.2, -4.5), Ry(0.0)), MAYOR, dict(mouth='open' if sg < 0.5 else 'sad', eyes='wide', talk=1.0,
                       rarm=(0.3, 1.25), larm=(0.3, 1.25), rprop=thumb(2.6, MAYOR['skin']), lprop=thumb(2.6, MAYOR['skin'])), t)
    items += crowd(t, 4, 0, 2.5, spread=(6.5, 0.5), seed=79, dance=0, mood='shock', face_to=(0, -4.5), area_fn=lambda i, r: ([-6.5, -4.2, 4.2, 6.5][i], 2.0))
    c = frame_cam([(0, 1.2, -4.5), (-5, 0, 2.5), (5, 0, 2.5)], (0.0, 0.25, 1), fov=40, margin=1.05, height=6.0)
    ov = [tag('THE MAYOR')]
    if sg > 0.4: ov.append(st('CHRISTMAS CANCELLED', t, d * 0.4, size=80, y=1440))
    if sg > 0.75: ov.append(tag('REASON: THUMBS', 1580, dark=True, size=54))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.2 if sg > 0.4 else 0, cap_y=1740)

def s_wrap(t, d, G):
    sg = t / d
    items = lounge(t)
    n = int(4 + 40 * ease(min(1, sg * 1.6)))
    items += gift_pile(3.0, -2.5, n, seed=76, spread=3.2)
    wr = math.sin(t * 16)
    items += character(M(T(-2.6, 0, 0.8), Ry(0.5)), EZRA, dict(mouth='grin', eyes='happy', larm=(1.3 + 0.3 * wr, 0.5), rarm=(1.3 - 0.3 * wr, -0.5),
                       rprop=lambda h: gift(M(h, T(0, -0.3, 0.6)), hexc('d42a2a'), s=0.8)), t)
    c = frame_cam([(-2.6, 0, 0.8), (3.0, 0, -2.5)], (0.0, 0.2, 1), fov=40, margin=1.15, height=6.5)
    count = int(4000 * ease(min(1, sg * 1.6)) // 50 * 50)
    ov = [(ui.label_tag(f'WRAPPED: {count:,}', bg=(46, 139, 58), fg=(255, 255, 255), size=72), 540, 360)]
    if sg > 0.62: ov.append(st('BY MIDNIGHT', t, d * 0.62, size=96, y=1460))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_morning(t, d, G):
    sg = t / d
    items = facade(t) + snow(t, (0, 0, 0), 30, 30)
    for i, (x, z) in enumerate([(-4.5, -2.5), (4.5, -2.6), (-2.2, -4.5), (2.4, -4.6)]):
        items += scroller(x, z, -0.0, 10 + i, t, s=2.4, mouth='grin', eyes='happy', hpitch=0.0, lprop=None, larm=(0, 0))
    fall = ease(min(1, max(0, sg - 0.42) * 4))
    wave = math.sin(t * 8) * 0.4
    items += character(M(T(-1.2, 0, -0.6), Ry(-0.2)), NANX, dict(mouth='grin', eyes='happy', rarm=(0.4 + wave, 1.2), rprop=thumb(3.0)), t)
    items += character(M(T(1.0, 0, -2.4), Rz(-1.2 * fall), Ry(-0.2)), MAYOR, dict(mouth='shock' if fall > 0 else 'grin', eyes='wide' if fall > 0 else 'happy', rarm=(1.4, -0.1), larm=(1.4, 0.1),
                       rprop=lambda h: gift(M(h, T(-0.75, -0.3, 0.7)), hexc('2f7de0'), s=1.0)), t)
    c = frame_cam([(-4.5, 0, -2.5), (4.5, 0, -2.6), (0, 0, -0.6)], (0.0, 0.15, 1), fov=40, margin=1.05, height=6.0)
    ov = [tag('CHRISTMAS MORNING')]
    if sg > 0.7: ov.append(st('ONE PRESENT. FOR ME.', t, d * 0.7, size=76, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_phone(t, d, G):
    sg = t / d
    items = facade(t)
    items += character(M(T(0, 0, -2.0), Ry(0.0)), EZRA, dict(mouth='shock' if sg > 0.3 else 'flat', eyes='wide', rarm=(1.5, -0.1), rprop=phone_glow), t)
    c = frame_cam([(0, 0, -2.0)], (0.0, 0.12, 1), fov=36, margin=1.8, height=4.6)
    k = min(1, sg * 2)
    c = dict(c, fov=36 - 6 * ease(k))
    ov = [st("IT'S A PHONE", t, d * 0.1, size=110, y=420)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=max(0, 0.6 - t * 2), cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = facade(t) + snow(t, (0, 0, 0), 30, 30)
    gs = 2.0 + 5.0 * ease(min(1, max(0, sg - 0.35) * 2.0))
    items += character(M(T(0.4, 0, -2.0), Ry(0.2)), GRANDAD, dict(mouth='grin', eyes='happy', larm=(0.3, 1.25), rarm=(1.3, -0.2), lprop=thumb(gs), rprop=phone_glow), t)
    items += character(M(T(3.6, 0, -1.2), Ry(-0.4)), EZRA, dict(mouth='smile', eyes='happy', rarm=(0.4, -0.2)), t)
    c = frame_cam([(-6.5, 0, -2.0), (3.6, 0, -1.2)], (0.0, 0.18, 1), fov=40, margin=1.05, height=9.0)
    ov = [tag("GRANDAD'S NOW")]
    if sg > 0.5: ov.append(st('OWN POSTCODE', t, d * 0.5, bg=(46, 139, 58), size=100, y=1440))
    if sg > 0.78: ov.append(tag('WOULD YOU KEEP THE PHONE?', 1580, dark=True, size=48))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

SHOTS = [
    dict(say="[drama] In this town, [flat] every time you scroll on your phone, [n] your thumb gets bigger.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.3, 'ding', 0.5), (d * 0.7, 'pop', 0.5)]),
    dict(say="[n] Teenagers have thumbs the size of car doors. [flat] They have to walk sideways.", fn=s_teens, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'pop', 0.5)]),
    dict(say="[n] Grandad's on Facebook all day. [flat] His thumb has its own parking space.", fn=s_grandad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Nobody in town can do up a button. [flat] So everyone wears jumpers.", fn=s_buttons, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'snap', 0.5)]),
    dict(say="[n] Me? I'm Ezra. [flat] I'm the only one without a phone. [n] Mum says I can have one when I'm thirty.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.5), (d * 0.65, 'ding', 0.4)]),
    dict(say="[n] Everyone laughs at my tiny thumbs. [flat] But I'm the only one who can tie shoelaces.", fn=s_laces, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[drama] But one day, [n] it's Christmas Eve, [flat] and nobody has wrapped a single present.", fn=s_eve, music=0.5, pad=0.2,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.5, 'boom', 0.6)]),
    dict(say="[n] You can't use sellotape with a thumb the size of a sofa. [flat] Dad tried. [n] He's taped himself to the fridge.", fn=s_dad_tape, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'scratch', 0.5), (d * 0.55, 'thud', 0.5)]),
    dict(say="[n] The mayor goes on the telly. [drama] Christmas is cancelled. [flat] Reason? Thumbs.", fn=s_mayor, music=0.7,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'boom', 0.7), (d * 0.75, 'sad_trombone', 0.4)]),
    dict(say="[up] So I wrap them. [n] Mum's. Nan's. [fast] The whole street's. The mayor's. [up] Four thousand presents by midnight. [flat] I even wrap Dad. He's still stuck to the fridge.", fn=s_wrap, music=1.2,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d * k / 6, 'pop', 0.35) for k in range(1, 6)] + [(d * 0.62, 'cheer', 0.6)]),
    dict(say="[n] Christmas morning, the whole town comes to say thank you. [flat] Nan waves. [n] Her thumb knocks over the mayor. [flat] And they've got one present. For me.", fn=s_morning, music=1.0,
         sfx=lambda d, v: [(0.05, 'cheer', 0.5), (d * 0.45, 'thud', 0.6), (d * 0.7, 'ding', 0.5)]),
    dict(say="[drama] It's a phone.", fn=s_phone, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'boom', 0.7), (0.3, 'notif', 0.5)]),
    dict(say="[n] I look at the phone. [flat] I look at the town. [n] Then I wrap it back up, and give it to Grandad. [flat] His thumb now has its own postcode. [q] Would you have kept it?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'boom', 0.5), (d * 0.78, 'ding', 0.4)]),
]
