"""Short 77 — 'In this town, every time you do something kind, a flower grows where you're standing.' The vicar lives in a jungle (nobody's seen his front door since March); Nan's bungalow is just a pile of roses (the postman needs a map); Mr Crabb's garden is concrete: he's never done a kind thing in his life. Poppy is kind all the time and nothing has ever grown for her, not one daisy; the town thinks she's secretly evil. One icy day Mr Crabb slips and everyone walks past. Poppy helps him up: nothing. A mince pie every day for a week: nothing. 'Why are you bothering? You don't even get a flower.' Christmas morning his concrete garden explodes with flowers, up the walls, over the roof. Her flowers were never missing: they grow wherever the kind thing lands. Nan's roses? Those were hers too. Mr Crabb gives her a sprout; a daisy grows on her shoe. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge, lounge_env
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk, street, day_env
from lib4 import sprouts

OUTFILE = 'Short 77 - Kindness Flowers Town.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 770; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {}
HIGHLIGHT = ['kind,', 'flower', 'jungle.', 'roses.', 'map.', 'concrete.', 'poppy.', 'daisy.', 'evil.', 'past.', 'nothing.', 'flower.',
             'explodes.', 'everywhere.', 'lands.', 'mine', 'too.', 'sprout.', 'shoe.', 'garden?']

POPPY = dict(skin=SKIN, shirt=hexc('d94a7a'), sleeve=hexc('d94a7a'), pants=hexc('2b2f3a'), hair=(hexc('c0392b'), 'long'), scale=0.8, seed=771,
             hat=('beanie', hexc('f2f2f2')))
CRABB = dict(skin=SKIN, shirt=hexc('4a4a52'), sleeve=hexc('4a4a52'), pants=hexc('2a2a30'), hair=(hexc('bbbbbb'), 'flat'), glasses=hexc('222222'), seed=772)
VICAR = dict(skin=SKIN3, shirt=hexc('1a1a20'), sleeve=hexc('1a1a20'), pants=hexc('1a1a20'), hair=(hexc('cccccc'), 'flat'), seed=773,
             head_extra=lambda hd: [box(M(hd, T(0, 0.0, 0.42), S(0.3, 0.12, 0.05)), WHITE, 0, 0)])
POST = dict(skin=SKIN2, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('2a3a6a'), hair=(hexc('111111'), 'flat'), hat=('cap', hexc('d42a2a')), seed=774)
NANX = dict(NAN, shirt=hexc('c8283a'))
FCOLS = [hexc(c) for c in ['ff5a8a', 'ffd23a', 'ffffff', 'b05aff', 'ff8a3a', '5ab0ff', 'ff3a3a']]

# ---------- props ----------
def flowers(cx, cz, n, spread=(3, 2), seed=1, k=1.0, h=1.0, y0=0.0, cols=None):
    """patch of n flowers, k = growth 0..1"""
    rng = random.Random(seed)
    out = []
    for i in range(n):
        x = cx + rng.uniform(-spread[0], spread[0]); z = cz + rng.uniform(-spread[1], spread[1])
        delay = rng.uniform(0, 0.5)
        g = ease(min(1, max(0, (k - delay) / 0.5))) if k < 1 else 1.0
        if g <= 0.02: continue
        sh = h * rng.uniform(0.5, 1.1) * g
        out.append(box(M(T(x, y0 + sh / 2, z), S(0.12, sh, 0.12)), hexc('3a8f3a'), 0, 0.02))
        col = rng.choice(cols or FCOLS)
        hs = 0.42 * g * h
        out.append(ball(M(T(x, y0 + sh + hs * 0.3, z), S(hs, hs * 0.7, hs)), col, 0.05))
        out.append(ball(M(T(x, y0 + sh + hs * 0.45, z), S(hs * 0.4)), hexc('ffd23a'), 0.1))
    return out

def daisy(x, y, z, g=1.0):
    if g <= 0: return []
    return [box(M(T(x, y + 0.25 * g, z), S(0.08, 0.5 * g, 0.08)), hexc('3a8f3a')),
            ball(M(T(x, y + 0.55 * g, z), S(0.35 * g, 0.18 * g, 0.35 * g)), WHITE, 0.1), ball(M(T(x, y + 0.6 * g, z), S(0.14 * g)), hexc('ffd23a'), 0.2)]

def concrete(cx, cz, w=12, d=8):
    return [box(M(T(cx, 0.06, cz), S(w, 0.12, d)), hexc('9a9a9e'), 0, 0.02)] + \
           [box(M(T(cx - w / 2 + 0.3 + k * (w - 0.6) / 5, 0.13, cz), S(0.04, 0.02, d)), hexc('7a7a7e'), 0, 0) for k in range(6)]

def house(x, z, col=hexc('c9b8a6'), w=9, h=7):
    return building(x, z, w, h, 5, col, night=False, seed=int(abs(x) * 7)) + \
           [box(M(T(x, h + 1.2, z), Rz(0), S(w + 0.6, 0.4, 5.6)), hexc('6a4a3a'))]

def pie_prop(hand):
    return [cyl(M(hand, T(0, -0.2, 0.55), S(0.7, 0.25, 0.7)), hexc('d9a050'), 0.05), cyl(M(hand, T(0, -0.05, 0.55), S(0.5, 0.06, 0.5)), hexc('7a2a2a'))]

def sprout_prop(hand):
    return [ball(M(hand, T(0, -0.2, 0.5), S(0.35)), hexc('5aa83e'))]

def ice(cx, cz):
    return [box(M(T(cx, 0.03, cz), S(5, 0.05, 3)), (0.75, 0.88, 1.0), 0.25, 0)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 20)
    items += character(M(T(-2.2, 0, 0.2), Ry(0.5)), MUM, dict(mouth='smile', eyes='happy', rarm=(1.4, -0.2), rprop=pie_prop), t)
    items += character(M(T(1.2, 0, -0.2), Ry(-0.5)), GRANDAD, dict(mouth='grin', eyes='happy', larm=(1.3, 0.2)), t)
    items += flowers(-0.5, 0.0, 22, (2.2, 1.0), seed=1, k=max(0, sg - 0.35) * 1.8)
    c = frame_cam([(-2.2, 0, 0.2), (1.2, 0, -0.2)], (0.0, 0.18, 1), fov=40, margin=1.25, height=5.5)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.4: ov.append(st('BE KIND = FLOWERS', t, d * 0.4, bg=(46, 139, 58), size=86, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def s_vicar(t, d, G):
    sg = t / d
    items = street(t, 0) + house(0, -6.0, hexc('d8c8a8'))
    items += flowers(0, -2.5, 160, (7, 3.5), seed=2, h=2.4)
    items += character(M(T(1.5, 0, 2.2), Ry(-0.2)), VICAR, dict(mouth='grin', eyes='happy', rarm=(3.0, 0.3 + 0.3 * math.sin(t * 8))), t)
    c = frame_cam([(-4, 0, 2.2), (4, 0, -6.0)], (0.0, 0.2, 1), fov=40, margin=1.0, height=8.5)
    ov = [tag('THE VICAR')]
    if sg > 0.5: ov.append(st('FRONT DOOR: LAST SEEN MARCH', t, d * 0.5, bg=(46, 139, 58), size=64, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_nan(t, d, G):
    sg = t / d
    items = street(t, 0)
    items += flowers(0, -4.5, 220, (5.0, 3.0), seed=3, h=1.0, cols=[hexc('ff3a5a'), hexc('ff7aa0'), hexc('d01a3a')])
    for lay in range(3):
        items += flowers(0, -4.5, 90 - lay * 25, (4.5 - lay * 1.2, 2.6 - lay * 0.6), seed=30 + lay, h=1.0, y0=1.2 + lay * 1.3,
                         cols=[hexc('ff3a5a'), hexc('ff7aa0'), hexc('d01a3a')])
    walk = sg > 0.5
    items += character(M(T(3.5, 0, 1.0), Ry(-0.6)), POST, dict(mouth='flat', eyes='tired', rarm=(1.4, -0.2),
                       rprop=lambda h: [box(M(h, T(0, -0.2, 0.6), Rx(-1.0), S(1.3, 1.0, 0.05)), hexc('f2e8c8'))] if walk else []), t)
    c = frame_cam([(-5, 0, -4.5), (5, 0, -4.5), (3.5, 0, 1.0)], (0.0, 0.2, 1), fov=40, margin=0.92, height=6.0)
    ov = [tag("NAN'S BUNGALOW (UNDER THERE)", size=46)]
    if sg > 0.5: ov.append(st('POSTMAN NEEDS A MAP', t, d * 0.5, size=78, y=1480))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_crabb(t, d, G):
    sg = t / d
    items = street(t, 0) + house(0, -7.0, hexc('8a8a90')) + concrete(0, -2.5)
    items += character(M(T(0, 0, -1.5), Ry(0.0)), CRABB, dict(mouth='sad', eyes='tired', larm=(0.3, 0.6), rarm=(0.3, -0.6)), t)
    c = frame_cam([(-3, 0, -1.5), (3, 0, -1.5)], (0.0, 0.2, 1), fov=40, margin=1.25, height=6.0)
    ov = [tag("MR CRABB'S GARDEN")]
    if sg > 0.35: ov.append(st('CONCRETE', t, d * 0.35, bg=(80, 80, 90), size=110, y=1420))
    if sg > 0.65: ov.append(tag('KIND THINGS DONE: 0', 1580, dark=True, size=54))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1730)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 10)
    ph = int(t / 1.1) % 3
    pose = [dict(rarm=(1.5, -0.2), rprop=pie_prop), dict(larm=(2.6, 0.5), rarm=(2.6, -0.5)), dict(rarm=(1.2, -0.4))][ph]
    items += character(M(T(0, 0, 0.5), Ry(0.0)), POPPY, dict(mouth='grin', eyes='happy', **pose), t)
    c = frame_cam([(-1.5, 0, 0.5), (1.5, 0, 0.5)], (0.0, 0.15, 1), fov=38, margin=1.5, height=4.5)
    ov = [tag('POPPY, 10')]
    if sg > 0.3: ov.append(st('KIND ALL THE TIME', t, d * 0.3, bg=(46, 139, 58), size=80, y=1380))
    if sg > 0.65: ov.append(st('FLOWERS: 0', t, d * 0.65, bg=(30, 30, 40), size=96, y=1560, rot=3))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_evil(t, d, G):
    sg = t / d
    items = street(t, 10)
    items += crowd(t, 6, 0, -4.0, spread=(5.0, 1.2), seed=77, dance=0, mood='shock', face_to=(0, 1.0))
    items += character(M(T(0, 0, 1.0), Ry(0.0)), POPPY, dict(mouth='sad', eyes='tired'), t)
    c = frame_cam([(-5, 0, -4.0), (5, 0, -4.0), (0, 0, 1.0)], (0.0, 0.18, 1), fov=40, margin=1.0, height=5.5)
    ov = [tag("THE TOWN'S THEORY")]
    if sg > 0.35: ov.append(st('SECRETLY EVIL', t, d * 0.35, size=100, y=1420))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_slip(t, d, G):
    sg = t / d
    items = street(t, 30) + ice(0, 0)
    fall = ease(min(1, sg * 3))
    items += character(M(T(0, 0.5 * fall, 0.0), Rx(-1.45 * fall), Ry(0.3)), CRABB, dict(mouth='shock', eyes='wide', larm=(2.6, 0.9), rarm=(2.6, -0.9), lleg=0.6), t)
    for i, ph in enumerate([0.0, 0.4]):
        x = -6 + ((t * 1.6 + i * 5) % 12)
        items += character(M(T(x, 0, -3.5 - i), Ry(1.57)), folk(20 + i), dict(walk=0.6, mouth='flat', eyes='tired', hyaw=-0.6), t)
    c = frame_cam([(-3.5, 0, 0.0), (3.5, 0, -4.0)], (0.0, 0.25, 1), fov=40, margin=1.05, height=5.5)
    ov = [tag('ONE ICY DAY')]
    if sg > 0.5: ov.append(st('EVERYBODY WALKS PAST', t, d * 0.5, size=74, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.4 if sg < 0.3 else 0, cap_y=1720)

def s_help(t, d, G):
    sg = t / d
    items = street(t, 30) + ice(0, 0) + concrete(1, -6, w=10, d=5)
    up = ease(min(1, sg * 1.5))
    items += character(M(T(1.0, 0.5 * (1 - up), 0.0), Rx(-1.45 * (1 - up)), Ry(-0.3)), CRABB, dict(mouth='flat', eyes='open', larm=(1.2, 0.4)), t)
    items += character(M(T(-1.6, 0, 0.6), Ry(0.6)), POPPY, dict(mouth='smile', eyes='open', rarm=(1.3, -0.3), larm=(1.3, 0.3)), t)
    c = frame_cam([(-1.6, 0, 0.6), (1.0, 0, 0.0)], (0.0, 0.18, 1), fov=38, margin=1.45, height=5.5)
    ov = [tag('I HELP HIM UP')]
    if sg > 0.55: ov.append(st('NOTHING GROWS', t, d * 0.55, bg=(30, 30, 40), size=96, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_pies(t, d, G):
    sg = t / d
    items = street(t, 20) + house(0, -7.0, hexc('8a8a90')) + concrete(0, -2.5)
    items += character(M(T(1.8, 0, -2.6), Ry(-0.4)), CRABB, dict(mouth='flat', eyes='tired', larm=(1.3, 0.3), lprop=pie_prop), t)
    items += character(M(T(-1.8, 0, -1.6), Ry(0.6)), POPPY, dict(mouth='smile', eyes='happy', rarm=(1.4, -0.2), rprop=pie_prop), t)
    c = frame_cam([(-1.8, 0, -1.6), (1.8, 0, -2.6)], (0.0, 0.18, 1), fov=38, margin=1.4, height=5.5)
    day = min(7, 1 + int(sg * 14))
    ov = [(ui.label_tag(f'MINCE PIE: DAY {day}', bg=(46, 139, 58), fg=(255, 255, 255), size=64), 540, 340)]
    if sg > 0.8: ov.append(st('STILL NOTHING', t, d * 0.8, bg=(30, 30, 40), size=96, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_why(t, d, G):
    sg = t / d
    items = street(t, 20) + house(0, -7.0, hexc('8a8a90')) + concrete(0, -2.5)
    items += character(M(T(1.2, 0, -2.0), Ry(-0.5)), CRABB, dict(mouth='open', eyes='open', talk=1.0, rarm=(1.1, 0.3)), t)
    items += character(M(T(-1.6, 0, -1.0), Ry(0.7)), POPPY, dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-1.6, 0, -1.0), (1.2, 0, -2.0)], (-0.35, 0.15, 1), fov=38, margin=1.45, height=5.5)
    ov = [tag("MR CRABB")]
    if sg > 0.45: ov.append(st("'YOU DON'T EVEN GET A FLOWER'", t, d * 0.45, size=62, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_boom(t, d, G):
    sg = t / d
    items = street(t, 30) + house(0, -7.0, hexc('8a8a90')) + concrete(0, -2.5)
    k = min(1, sg * 1.3)
    items += flowers(0, -2.5, 200, (6, 4), seed=7, k=k, h=1.4, y0=0.12)
    for lay in range(4):  # up the walls and over the roof
        items += flowers(0, -4.3, 40, (4.5, 0.2), seed=70 + lay, k=max(0, k - 0.2 - lay * 0.1) * 1.5, h=1.0, y0=1.0 + lay * 1.8)
    items += flowers(0, -7.0, 50, (4.5, 2.4), seed=75, k=max(0, k - 0.6) * 2.5, h=1.2, y0=8.4)
    items += character(M(T(2.0, 0, 0.6), Ry(-0.3)), CRABB, dict(mouth='shock', eyes='wide', larm=(3.1, 0.35), rarm=(3.1, 0.35)), t)
    c = frame_cam([(-5, 0, 0.6), (5, 0, -7.0)], (0.0, 0.2, 1), fov=42, margin=1.0, height=10.0)
    ov = [tag('CHRISTMAS MORNING')]
    if sg > 0.35: ov.append(st('FLOWERS EVERYWHERE', t, d * 0.35, bg=(46, 139, 58), size=80, y=1480))
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=max(0, 0.5 - t * 1.5), cap_y=1730)

def s_truth(t, d, G):
    sg = t / d
    items = street(t, 20)
    if sg < 0.5:
        items += house(0, -7.0, hexc('8a8a90')) + flowers(0, -2.5, 160, (6, 4), seed=7, h=1.4)
        items += character(M(T(0, 0, 0.8), Ry(0.0)), POPPY, dict(mouth='smile', eyes='wide', larm=(0.6, 0.5), rarm=(0.6, -0.5)), t)
        c = frame_cam([(-2.5, 0, 0.8), (2.5, 0, 0.8)], (0.0, 0.15, 1), fov=38, margin=1.3, height=5.0)
        ov = [tag('MY FLOWERS WERE NEVER MISSING', size=46)]
    else:
        items += flowers(0, -4.5, 220, (5.0, 3.0), seed=3, h=1.0, cols=[hexc('ff3a5a'), hexc('ff7aa0'), hexc('d01a3a')])
        items += character(M(T(-2.0, 0, 0.8), Ry(0.4)), NANX, dict(mouth='grin', eyes='happy', rarm=(0.5, 1.2 + 0.2 * math.sin(t * 8))), t)
        items += character(M(T(1.8, 0, 0.6), Ry(-0.4)), POPPY, dict(mouth='grin', eyes='happy'), t)
        c = frame_cam([(-3.5, 0, 0.8), (3.5, 0, 0.6)], (0.0, 0.15, 1), fov=38, margin=1.2, height=5.5)
        ov = [tag("NAN'S ROSES?")]
        if sg > 0.72: ov.append(st('MINE TOO', t, d * 0.72, bg=(220, 50, 90), size=110, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1730)

def s_end(t, d, G):
    sg = t / d
    items = street(t, 20) + house(0, -7.0, hexc('8a8a90')) + flowers(0, -3.0, 140, (6, 3), seed=7, h=1.4)
    items += character(M(T(1.4, 0, 0.0), Ry(-0.5)), CRABB, dict(mouth='smile', eyes='happy', rarm=(1.3, -0.2), rprop=sprout_prop if sg < 0.35 else None), t)
    items += character(M(T(-1.4, 0, 0.6), Ry(0.5)), POPPY, dict(mouth='grin', eyes='happy', rarm=(1.3, -0.2), rprop=sprout_prop if sg >= 0.35 else None), t)
    g = ease(min(1, max(0, sg - 0.42) * 4))
    items += daisy(-1.4 + 0.35, 0.3, 0.6 + 0.45, g * 1.6)
    c = frame_cam([(-1.4, 0, 0.6), (1.4, 0, 0.0)], (0.0, 0.18, 1), fov=38, margin=1.5, height=5.0)
    ov = [tag("MR CRABB'S PRESENT")]
    if sg > 0.42: ov.append(st('A DAISY. ON MY SHOE.', t, d * 0.42, bg=(46, 139, 58), size=72, y=1440))
    if sg > 0.72: ov.append(tag("WHOSE GARDEN ARE YOUR FLOWERS IN?", 1580, dark=True, size=40))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

SHOTS = [
    dict(say="[drama] In this town, [flat] every time you do something kind, [n] a flower grows where you're standing.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.4, 'pop', 0.5), (d * 0.55, 'ding', 0.4)]),
    dict(say="[n] The vicar lives in a jungle. [flat] Nobody's seen his front door since March.", fn=s_vicar, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'pop', 0.5)]),
    dict(say="[n] Nan's bungalow is just a big pile of roses. [flat] The postman needs a map.", fn=s_nan, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] And Mr Crabb's garden? [flat] Concrete. [n] He's never done a kind thing in his life.", fn=s_crabb, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.35, 'thud', 0.6), (d * 0.65, 'buzz', 0.4)]),
    dict(say="[n] Me? I'm Poppy. [up] I'm kind all the time. [flat] And nothing has ever grown for me. [n] Not one daisy.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.5), (d * 0.65, 'sad_trombone', 0.35)]),
    dict(say="[n] The whole town thinks I'm secretly evil.", fn=s_evil, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'scratch', 0.5)]),
    dict(say="[drama] But one day, [n] Mr Crabb slips on the ice. [flat] And everybody walks past.", fn=s_slip, music=0.5, pad=0.2,
         sfx=lambda d, v: [(0.05, 'riser', 0.3), (d * 0.25, 'thud', 0.7), (d * 0.5, 'whoosh', 0.4)]),
    dict(say="[n] I help him up. [flat] Nothing grows.", fn=s_help, music=0.6,
         sfx=lambda d, v: [(d * 0.55, 'buzz', 0.4)]),
    dict(say="[n] I bring him a mince pie every day for a week. [n] I shovel his snow. [n] I sing him carols. [flat] Still nothing.", fn=s_pies, music=0.8,
         sfx=lambda d, v: [(d * k / 14, 'pop', 0.3) for k in range(1, 7)] + [(d * 0.8, 'sad_trombone', 0.35)]),
    dict(say="[n] He says, [up] why are you even bothering? [flat] You don't even get a flower.", fn=s_why, music=0.5,
         sfx=lambda d, v: [(d * 0.45, 'snap', 0.4)]),
    dict(say="[drama] Then on Christmas morning, [n] his concrete garden explodes. [up] Flowers everywhere. [n] Up the walls. Over the roof.", fn=s_boom, music=1.2,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.3, 'boom', 0.8), (d * 0.35, 'cheer', 0.5)] + [(d * (0.5 + k * 0.1), 'pop', 0.4) for k in range(4)]),
    dict(say="[n] My flowers were never missing. [flat] They grow wherever the kind thing lands. [n] Nan's roses? [up] Those were mine too.", fn=s_truth, music=1.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.5, 'whoosh', 0.4), (d * 0.72, 'ding', 0.6)]),
    dict(say="[n] Mr Crabb gave me a present. [flat] A sprout. [n] And a daisy grew on my shoe. [q] Whose garden are your flowers in?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.42, 'ding', 0.6)]),
]
