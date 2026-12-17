"""Short 82 — 'In this town, every snowman you build comes alive, and acts exactly like you.' Dad's snowman watches telly in a vest (same chair, same crisps); Nan's snowman goes to bingo (it's won more than her); Mr Hale's snowman gives detentions to other snowmen. Rosie's snowmen never come alive: they just stand there. Christmas Eve the weatherman says fourteen degrees: every snowman in town starts melting, nobody can lift them. 3AM: something is dragging snowmen down the street on a sledge. It's Rosie's snowman, taking every snowman in town to the ice rink. He only moves when nobody's looking: just like Rosie (she's shovelled Nan's path every morning for three years; Nan thinks it's the council). Christmas morning every snowman is safe; hers is back in the garden, just standing there. He winked, though. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v3 import kitchen
from v71 import room_env
from lib4 import sprouts
from v64 import tag, st, folk, day_env, to_screen, HEAD

OUTFILE = 'Short 82 - Snowmen Act Like You.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 820; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'a hundred snowmen.': '100 snowmen.', 'fourteen degrees.': '14 degrees.', 'three AM.': '3AM.', 'three years.': '3 years.'}
HIGHLIGHT = ['alive.', 'you.', 'vest.', 'crisps.', 'bingo.', 'her.', 'detentions.', 'snowmen.', 'rosie.', 'there.', 'degrees.',
             'melting.', 'heads.', 'sprouts.', 'car.', 'street.', 'snowman.', 'rink.', 'looking.', 'me.', 'council.', 'safe.', 'though.', 'do?']

ROSIE = dict(skin=SKIN3, shirt=hexc('d42a5a'), sleeve=hexc('d42a5a'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'bun'), scale=0.8, seed=821,
             hat=('beanie', hexc('2f7de0')))
DADV = dict(DAD, shirt=WHITE, sleeve=SKIN)
NANX = dict(NAN, hat=('beanie', hexc('8a3ab0')))
SNOW = (0.96, 0.97, 1.0)
CARROT = hexc('f27d2b')

# ---------- props ----------
def snowman(m, melt=0.0, eyes='open', mouth='smile', hat=None, scarf=None, vest=False, glasses=False, hop=0.0, lean=0.0, wink=False):
    """~5 units tall snowman at feet m, facing +z. melt 0..1 squashes it into a puddle."""
    k = 1 - melt * 0.75
    out = []
    if melt > 0:
        out.append(cyl(M(m, T(0, 0.03, 0), S(3.2 + melt * 3, 0.06, 3.2 + melt * 3)), (0.75, 0.85, 0.98), 0.1))
    b = M(m, T(0, hop, 0), Rx(lean), S(1, k, 1))
    out.append(ball(M(b, T(0, 1.3, 0), S(2.7, 2.6, 2.7)), SNOW))
    out.append(ball(M(b, T(0, 3.0, 0), S(2.0)), SNOW))
    hd = M(b, T(0, 4.35, 0))
    out.append(ball(M(hd, S(1.45)), SNOW))
    if vest:
        out.append(box(M(b, T(0, 3.0, 0.35), S(1.7, 1.4, 1.4)), WHITE, 0, 0.3))
        out.append(box(M(b, T(0, 3.1, 0.98), S(0.9, 1.0, 0.1)), SNOW, 0, 0.1))
    for y in (2.7, 3.2):
        out.append(ball(M(b, T(0, y, 0.98), S(0.2)), BLACK))
    for s in (-1, 1):
        if eyes == 'closed' or (wink and s == 1):
            out.append(box(M(hd, T(0.28 * s, 0.18, 0.66), S(0.3, 0.07, 0.06)), BLACK, 0, 0))
        else:
            sc = 0.28 if eyes == 'wide' else 0.2
            out.append(ball(M(hd, T(0.28 * s, 0.18, 0.62), S(sc)), BLACK))
        if eyes == 'sad':
            out.append(box(M(hd, T(0.3 * s, 0.38, 0.62), Rz(0.4 * s), S(0.3, 0.06, 0.06)), BLACK, 0, 0))
    out.append(box(M(hd, T(0, 0.0, 0.85), Rx(math.pi / 2), S(0.18, 0.7, 0.18)), CARROT, 0, 0.05))
    if mouth == 'smile':
        for i in range(5):
            a = (i - 2) * 0.32
            out.append(ball(M(hd, T(math.sin(a) * 0.32, -0.28 + 0.06 * abs(i - 2), 0.62), S(0.1)), BLACK))
    elif mouth == 'open':
        out.append(ball(M(hd, T(0, -0.3, 0.6), S(0.35, 0.3, 0.1)), BLACK))
    elif mouth == 'flat':
        out.append(box(M(hd, T(0, -0.3, 0.64), S(0.45, 0.06, 0.06)), BLACK, 0, 0))
    elif mouth == 'sad':
        for i in range(5):
            a = (i - 2) * 0.32
            out.append(ball(M(hd, T(math.sin(a) * 0.32, -0.36 - 0.06 * abs(i - 2) + 0.12, 0.62), S(0.1)), BLACK))
    if glasses:
        for s in (-1, 1):
            out.append(box(M(hd, T(0.28 * s, 0.18, 0.7), S(0.38, 0.3, 0.04)), (0.1, 0.1, 0.1), 0, 0.02))
    if hat == 'top':
        out += [cyl(M(hd, T(0, 0.65, 0), S(1.4, 0.08, 1.4)), BLACK), cyl(M(hd, T(0, 1.05, 0), S(0.9, 0.8, 0.9)), BLACK)]
    elif hat:
        out += [cyl(M(hd, T(0, 0.55, 0), S(1.15, 0.5, 1.15)), hat), ball(M(hd, T(0, 0.95, 0), S(0.35)), WHITE)]
    if scarf:
        out.append(cyl(M(b, T(0, 3.8, 0), S(1.5, 0.3, 1.5)), scarf))
        out.append(box(M(b, T(0.4, 3.3, 0.75), Rz(0.15), S(0.35, 0.9, 0.12)), scarf))
    # stick arms
    for s in (-1, 1):
        out.append(box(M(b, T(1.3 * s, 3.3, 0), Rz(-0.9 * s), S(0.1, 1.4, 0.1)), hexc('6b4430'), 0, 0.02))
    return out

def crisps(hand):
    return [box(M(hand, T(0, 0.1, 0.5), S(0.7, 0.9, 0.25)), hexc('d42a2a'), 0, 0.05)]

def bingo_card(hand):
    return [box(M(hand, T(0, 0.3, 0.5), S(1.0, 0.7, 0.05)), WHITE, 0, 0.02)]

def sledge(m):
    return [box(M(m, T(0, 0.55, 0), S(2.4, 0.15, 3.6)), hexc('c8283a'), 0, 0.05)] + \
           [box(M(m, T(1.1 * s, 0.25, 0), S(0.12, 0.12, 3.8)), hexc('aaaaaa')) for s in (-1, 1)]

def shovel(hand):
    return [box(M(hand, T(0, -0.6, 0.4), S(0.12, 2.6, 0.12)), hexc('6b4430')), box(M(hand, T(0, -1.9, 0.6), S(0.9, 0.1, 0.8)), hexc('2f7de0'))]

def garden(t, n=20, night=False):
    items = ground(hexc('eef2f8'))
    items += building(0, -11, 14, 9, 6, hexc('c9b8a6'), night=night, seed=2)
    items += [box(M(T(x, 0.6, -6.0), S(0.25, 1.2, 0.25)), hexc('8a6a4a')) for x in range(-9, 10, 2)]
    items.append(box(M(T(0, 1.0, -6.0), S(20, 0.15, 0.1)), hexc('8a6a4a')))
    if n: items += snow(t, (0, 0, 0), n, 25)
    return items

def nightenv():
    return env(NIGHT, lights=[((-6, 8.5, 2), (1.0, 0.8, 0.5), 22), ((8, 8.5, -2), (1.0, 0.8, 0.5), 22)], shadow_center=(0, 2, 0), shadow_size=30)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = garden(t, 25)
    alive = sg > 0.35
    items += snowman(M(T(1.2, 0, 0.5), Ry(-0.2 if alive else 0)), eyes='open' if alive else 'closed', mouth='smile' if alive else 'flat',
                     hop=0.6 * abs(math.sin(t * 7)) if alive else 0, scarf=hexc('d42a2a'))
    items += character(M(T(-2.4, 0, 1.0), Ry(0.4)), folk(2), dict(mouth='shock' if alive else 'smile', eyes='wide' if alive else 'happy',
                       larm=(0.4, 0.4), rarm=(0.4, -0.4)), t)
    c = frame_cam([(-2.4, 0, 1.0), (1.2, 0, 0.5)], (0.0, 0.15, 1), fov=38, margin=1.35, height=5.2)
    ov = [tag('IN THIS TOWN')]
    if alive: ov.append(st('SNOWMEN COME ALIVE', t, d * 0.35, bg=(47, 125, 224), size=72, y=1430))
    if sg > 0.7: ov.append(tag('...AND ACT EXACTLY LIKE YOU', 1580, dark=True, size=46))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def s_dad(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True) + couch(0, -1.0, rot=0.0)
    items += character(M(T(-1.6, 0.55, -0.6)), DADV, dict(SITC_, mouth='flat', eyes='tired', rarm=(1.2, -0.2), rprop=crisps), t)
    items += snowman(M(T(1.8, 0.1, -0.5), S(0.8)), eyes='tired' if False else 'open', mouth='flat', vest=True)
    c = frame_cam([(-2.6, 0, -0.6), (2.6, 0, -0.6)], (0.0, 0.2, 1), fov=38, margin=1.0, height=4.4)
    ov = [tag("DAD'S SNOWMAN")]
    if sg > 0.45: ov.append(st('SAME CHAIR. SAME CRISPS.', t, d * 0.45, bg=(30, 30, 40), size=66, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

SITC_ = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)

def s_nan(t, d, G):
    sg = t / d
    items = lounge(t, tree=False, fire=False)
    items += [box(M(T(0, 1.6, -0.5), S(9, 0.25, 3)), hexc('6b4430')), box(M(T(0, 0.8, -0.5), S(0.4, 1.6, 0.4)), hexc('6b4430'))]
    win = sg > 0.45
    items += character(M(T(-2.4, 0, 0.6), Ry(0.25)), NANX, dict(mouth='sad' if win else 'smile', eyes='tired' if win else 'open', rarm=(1.2, -0.2), rprop=bingo_card), t)
    items += snowman(M(T(2.2, 0, 0.4), Ry(-0.2), S(0.92)), eyes='wide' if win else 'open', mouth='open' if win else 'smile',
                     hop=0.5 * abs(math.sin(t * 8)) if win else 0, hat=hexc('8a3ab0'))
    c = frame_cam([(-3.4, 0, 0.6), (3.4, 0, 0.4)], (0.0, 0.2, 1), fov=38, margin=1.25, height=5.2)
    ov = [tag("NAN'S SNOWMAN: BINGO")]
    if win:
        ov.append(st('BINGO!', t, d * 0.45, bg=(46, 139, 58), size=120, y=1400))
        ov.append(tag('WINS: SNOWMAN 41, NAN 3', 1570, dark=True, size=46))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1750)

def s_hale(t, d, G):
    sg = t / d
    items = garden(t, 15)
    items += snowman(M(T(0, 0, -2.5)), mouth='flat', glasses=True, hat='top')
    for i, x in enumerate((-3.6, -1.2, 1.2, 3.6)):
        items += snowman(M(T(x, 0, 2.4), Ry(math.pi), S(0.55)), mouth='sad')
    c = frame_cam([(-4.5, 0, 2.4), (4.5, 0, 2.4), (0, 0, -2.5)], (0.35, 0.2, 1), fov=38, margin=1.1, height=5.6)
    ov = [tag("MR HALE'S SNOWMAN")]
    if sg > 0.5: ov.append(st('DETENTION', t, d * 0.5, bg=(200, 30, 40), size=110, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def s_me(t, d, G):
    sg = t / d
    items = garden(t, 20)
    items += character(M(T(-1.8, 0, 1.0), Ry(0.3)), ROSIE, dict(mouth='flat', eyes='open', larm=(0.4, 0.4), rarm=(0.4, -0.4)), t)
    items += snowman(M(T(1.6, 0, 0.4), S(0.85)), mouth='flat', scarf=hexc('2f7de0'))
    c = frame_cam([(-1.8, 0, 1.0), (1.6, 0, 0.4)], (0.0, 0.15, 1), fov=36, margin=1.45, height=4.6)
    ov = [tag('ROSIE, 11')]
    if sg > 0.5: ov.append(st('NEVER COMES ALIVE', t, d * 0.5, bg=(30, 30, 40), size=74, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def s_weather(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=False)
    sc = (1.0, 0.55, 0.1) if sg > 0.5 else (0.3, 0.55, 0.95)
    items += tv(0, 5.0, -9.6, screen_col=sc, w=12, h=6.8)
    c = dict(eye=(0, 5.0, 4.0), target=(0, 5.0, -9.6), fov=50)
    ov = [tag('CHRISTMAS EVE: WEATHER')]
    if sg > 0.5:
        ov.append(st('14°C', t, d * 0.5, bg=(230, 120, 20), size=180, y=900, rot=0))
        ov.append(tag('THAW WARNING', 1430, dark=True, size=64))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1650)

def s_melt(t, d, G):
    sg = t / d
    items = ground(hexc('dde6ee'))
    items += building(0, -12, 20, 9, 6, hexc('b8a4c9'), seed=5)
    m = min(0.7, sg * 0.9)
    items += snowman(M(T(-3.6, 0, 0.5), Ry(0.2), S(0.9)), melt=m, eyes='sad', mouth='sad', vest=True)
    items += snowman(M(T(0.0, 0, -0.5), S(0.9)), melt=m * 0.9, eyes='sad', mouth='sad', hat=hexc('8a3ab0'))
    items += snowman(M(T(3.6, 0, 0.5), Ry(-0.2), S(0.9)), melt=m * 1.1, eyes='sad', mouth='sad', glasses=True, hat='top')
    if sg > 0.5:
        items += crisps(M(T(-3.0, 0.1, 2.6), Rz(1.4)))
    c = frame_cam([(-5, 0, 0.5), (5, 0, 0.5)], (0.0, 0.2, 1), fov=38, margin=1.05, height=5.0)
    e = env(WINTER_DAY, sun_col=(1.15, 1.0, 0.8), shadow_center=(0, 2, 0), shadow_size=30)
    ov = [tag('EVERY SNOWMAN IN TOWN')]
    if sg > 0.55: ov.append(st('MELTING', t, d * 0.55, bg=(230, 120, 20), size=120, y=1440))
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1740)

def s_lift(t, d, G):
    sg = t / d
    items = garden(t, 0)
    items += snowman(M(T(0.8, 0, 0.0), S(0.9)), melt=0.25, eyes='sad', mouth='sad', vest=True)
    strain = math.sin(t * 20) * 0.04
    items += character(M(T(-2.6, 0, 0.8), Ry(0.9)), DAD, dict(mouth='pant', eyes='closed', lean=0.35, larm=(1.4, 0.1), rarm=(1.4, -0.1), jump=strain), t)
    items += character(M(T(4.2, 0, 0.8), Ry(-0.9)), MUM, dict(mouth='pant', eyes='closed', lean=0.35, larm=(1.4, 0.1), rarm=(1.4, -0.1)), t)
    c = frame_cam([(-3.6, 0, 0.8), (5.2, 0, 0.8)], (0.0, 0.15, 1), fov=38, margin=1.2, height=5.0)
    ov = [tag('NOBODY CAN LIFT THEM')]
    if sg > 0.5: ov.append(st('WEIGHS: 1 CAR', t, d * 0.5, bg=(30, 30, 40), size=86, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.15, cap_y=1740)

def s_fridge(t, d, G):
    sg = t / d
    items = kitchen(t)
    items += [box(M(T(-4.0, 3.5, -7.4), S(4.0, 7.0, 3.0)), hexc('e8e8ee'), 0, 0.15)]
    items += [box(M(T(-6.0, 3.5, -4.9), Ry(-1.2), S(0.25, 7.0, 3.4)), hexc('dcdce4'), 0, 0.1)]
    items += [box(M(T(-4.0, 3.5, -6.0), S(3.6, 6.4, 0.2)), (0.85, 0.92, 1.0), 0.4, 0)]
    for y in (2.0, 4.0, 6.0):
        items.append(box(M(T(-4.0, y - 0.6, -6.3), S(3.6, 0.08, 2.2)), (0.9, 0.95, 1.0), 0.3, 0))
    hd = M(T(-4.0, 4.1, -5.9))
    items += [ball(M(hd, S(1.3)), SNOW), box(M(hd, T(0, 0, 0.75), Rx(math.pi / 2), S(0.16, 0.6, 0.16)), CARROT)]
    items += [ball(M(hd, T(0.25 * s, 0.18, 0.55), S(0.18)), BLACK) for s in (-1, 1)]
    items += sprouts(M(T(-4.0, 1.5, -5.8), S(0.6)))
    items += character(M(T(1.0, 0, 0.6), Ry(0.2)), NANX, dict(mouth='smile', eyes='open', larm=(1.2, 0.2)), t)
    c = frame_cam([(-5.5, 0, -5.5), (2.0, 0, 0.6)], (0.15, 0.1, 1), fov=40, margin=1.15, height=7.0)
    ov = [tag('EVERY FRIDGE IN TOWN')]
    if sg > 0.5: ov.append(st('NEXT TO THE SPROUTS', t, d * 0.5, bg=(46, 139, 58), size=76, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1740)

def s_3am(t, d, G):
    sg = t / d
    items = snowy_street(t, night=True, with_party=False, z_road=-6)
    u = sg
    x0 = lerp(-12, 4, u)
    items += snowman(M(T(x0 + 5.5, 0, -4.0), Ry(math.pi / 2)), lean=0.0, scarf=hexc('2f7de0'), mouth='flat', hop=0.2 * abs(math.sin(t * 6)))
    items += sledge(M(T(x0, 0, -4.0), Ry(math.pi / 2)))
    items += snowman(M(T(x0, 0.7, -4.0), Ry(math.pi / 2), S(0.6)), melt=0.2, eyes='closed', mouth='flat', vest=True)
    c = dict(eye=(-1, 7.5, 13.0), target=(1, 2.8, -4), fov=44)
    ov = [tag('3AM', size=70)]
    if sg > 0.4: ov.append(st('*DRAG... DRAG...*', t, d * 0.4, bg=(30, 30, 40), size=76, y=1440))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1700)

def s_mine(t, d, G):
    sg = t / d
    items = snowy_street(t, night=True, with_party=False, z_road=-6)
    items += snowman(M(T(-1.0, 0, 0.0), Ry(0.3)), mouth='open' if sg < 0.4 else 'smile', eyes='wide', scarf=hexc('2f7de0'), hop=0.3 * abs(math.sin(t * 6)))
    for i in range(4):
        items += sledge(M(T(2.0 + i * 2.6, 0, -1.0 - i * 2.2), Ry(0.3)))
        items += snowman(M(T(2.0 + i * 2.6, 0.7, -1.0 - i * 2.2), Ry(0.3), S(0.55)), melt=0.2, eyes='closed', mouth='flat',
                         vest=i == 0, hat=[None, hexc('8a3ab0'), 'top', None][i], glasses=i == 2)
    c = frame_cam([(-2.0, 0, 0.0), (4.5, 0, -3.0)], (-0.15, 0.15, 1), fov=40, margin=1.2, height=5.2)
    ov = [tag("IT'S MY SNOWMAN")]
    if sg > 0.45: ov.append(st('TO THE ICE RINK', t, d * 0.45, bg=(47, 125, 224), size=90, y=1440))
    return dict(items=items, cam=c, env=nightenv(), ov=ov, cap_y=1740)

def s_secret(t, d, G):
    sg = t / d
    items = garden(t, 10)
    items += [box(M(T(0, 0.02, 1.5), S(3.0, 0.05, 9)), hexc('8a8a8a'), 0, 0)]
    items += character(M(T(0.6, 0, 1.0), Ry(0.4)), ROSIE, dict(mouth='smile', eyes='happy', lean=0.25, rarm=(1.0, -0.2), rprop=shovel,
                       jump=0.05 * abs(math.sin(t * 6))), t)
    c = frame_cam([(-1.5, 0, 1.0), (2.5, 0, 1.0)], (0.0, 0.15, 1), fov=36, margin=1.4, height=4.6)
    ov = [tag("NAN'S PATH, 6AM, EVERY DAY", size=48)]
    if sg > 0.55: ov.append(st('NAN: "THE COUNCIL"', t, d * 0.55, bg=(30, 30, 40), size=72, y=1440))
    return dict(items=items, cam=c, env=env(WINTER_DAY, sun_col=(0.8, 0.75, 0.9), shadow_center=(0, 2, 0), shadow_size=30), ov=ov, cap_y=1740)

def s_end(t, d, G):
    sg = t / d
    items = garden(t, 20)
    items += character(M(T(-1.8, 0, 1.4), Ry(0.4)), ROSIE, dict(mouth='smile' if sg > 0.55 else 'flat', eyes='happy' if sg > 0.55 else 'open',
                       hyaw=0.3), t)
    items += snowman(M(T(1.6, 0, 0.4), S(0.85)), mouth='smile' if sg > 0.55 else 'flat', scarf=hexc('2f7de0'), wink=0.55 < sg < 0.75)
    c = frame_cam([(-1.8, 0, 1.4), (1.6, 0, 0.4)], (0.0, 0.15, 1), fov=36, margin=1.45, height=4.6)
    ov = [tag('CHRISTMAS MORNING')]
    if sg > 0.2: ov.append(st('EVERY SNOWMAN: SAFE', t, d * 0.2, bg=(46, 139, 58), size=72, y=1440))
    if sg > 0.75: ov.append(tag('WHAT WOULD YOUR SNOWMAN DO?', 1580, dark=True, size=44))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1760 if sg < 0.75 else 1250)

SHOTS = [
    dict(say="[drama] In this town, [flat] every snowman you build comes alive. [n] And acts exactly like you.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.35, 'pop', 0.6), (d * 0.36, 'ding', 0.4)]),
    dict(say="[n] Dad's snowman watches telly in a vest. [flat] Same chair. Same crisps.", fn=s_dad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'pop', 0.5)]),
    dict(say="[n] Nan's snowman goes to bingo. [flat] It's won more than her.", fn=s_nan, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'cheer', 0.5)]),
    dict(say="[n] Mr Hale's snowman gives out detentions. [flat] To other snowmen.", fn=s_hale, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'thud', 0.6)]),
    dict(say="[n] Me? I'm Rosie. I've built a hundred snowmen. [flat] Not one has ever come alive. They just stand there.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.5, 'scratch', 0.5)]),
    dict(say="[drama] But on Christmas Eve, [n] the weatherman says it's going to be fourteen degrees.", fn=s_weather, music=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.5, 'boom', 0.6)]),
    dict(say="[n] Every snowman in town starts melting. [sad] Dad's snowman drops its crisps.", fn=s_melt, music=0.4,
         sfx=lambda d, v: [(d * 0.5, 'power_down', 0.4), (d * 0.7, 'sad_trombone', 0.3)]),
    dict(say="[n] We try to carry them inside. [flat] They weigh about as much as a car.", fn=s_lift, music=0.6,
         sfx=lambda d, v: [(d * 0.5, 'thud', 0.6)]),
    dict(say="[n] Every fridge in town is full of snowman heads. [flat] Nan's is next to the sprouts.", fn=s_fridge, music=0.6,
         sfx=lambda d, v: [(0.05, 'door', 0.5), (d * 0.5, 'pop', 0.5)]),
    dict(say="[n] That night, I wake up at three AM. [whisper] Something is dragging snowmen down our street.", fn=s_3am, music=0.3, pad=0.2,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.3), (d * 0.4, 'scratch', 0.3), (d * 0.7, 'scratch', 0.3)]),
    dict(say="[drama] It's my snowman. [n] He's taking every snowman in town to the ice rink.", fn=s_mine, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] He only moves when nobody's looking. [flat] Just like me. [n] I've shovelled Nan's path every morning for three years. [flat] She thinks it's the council.", fn=s_secret, music=0.8,
         sfx=lambda d, v: [(d * 0.2, 'whoosh', 0.3), (d * 0.55, 'pop', 0.5)]),
    dict(say="[up] Christmas morning, every snowman's safe. [n] Mine's back in the garden. Just standing there. [flat] He winked, though. [q] What would your snowman do?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'cheer', 0.4), (d * 0.6, 'ding', 0.6)]),
]
