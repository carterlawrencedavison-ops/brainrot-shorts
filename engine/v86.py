"""Short 86 — 'In this town, your dreams play on the side of your house. And everyone can watch.' Grandad fights a goose every night (the goose is winning); Dad dreams about his shed (four hours, terrible reviews); Nan's on season nine, no spoilers. Edie's wall has always been blank; people walk straight past. Christmas Eve nobody can sleep (too excited): every wall goes dark, the whole town's stood in the cold with popcorn. Edie can sleep anywhere. Three hundred people sit in her garden: nothing, just a white wall. People start going home. Nan puts her glasses on: it's not blank, it's moving. It's snow. White snow on a white house: she's dreamt of snow every night for eleven years, and it's never snowed in this town. Dad paints the house blue and it snows all over the wall; at midnight Mum wakes her up: it's snowing for real. The goose is furious. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, bedroom
from v19 import pop
from v21 import GRANDAD
from lib4 import goose
from v64 import tag, st, folk

OUTFILE = 'Short 86 - Dreams On Your House.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 860; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Three hundred': '300', 'eleven years.': '11 years.', 'Four hours.': '4 hours.', 'season nine.': 'season 9.'}
HIGHLIGHT = ['dreams', 'house.', 'watch.', 'goose.', 'winning.', 'shed.', 'reviews.', 'edie.', 'blank.', 'dark.', 'popcorn.', 'anywhere.', 'wait.', 'nothing.', 'moving.', 'snow.', 'snow', 'blue.', 'real.', 'snowing.', 'furious.', 'wall?']

EDIE = dict(skin=SKIN, shirt=hexc('e85d8a'), sleeve=hexc('e85d8a'), pants=hexc('3a3f6a'), hair=(hexc('d9803a'), 'long'), scale=0.8, seed=861)
PJ = dict(EDIE, shirt=hexc('9ad0f0'), sleeve=hexc('9ad0f0'), pants=hexc('9ad0f0'), stripe=WHITE)
NANN = dict(NAN, glasses=None)
DADN = dict(DAD, glasses=None)
GRN = hexc('4a7a4a')
PW, PH, PY, PZ = 11.0, 10.0, 7.2, -8.0
WHITEWALL = (0.93, 0.93, 0.92)

def nenv(col=(0.7, 0.8, 1.0), k=1.0, amb=1.0):
    return env(NIGHT, sun_col=(0.45, 0.5, 0.75), amb_sky=(0.32 * amb, 0.34 * amb, 0.5 * amb), amb_gnd=(0.2, 0.2, 0.26),
               lights=[((0, 7, -2.5), tuple(c * 1.3 * k for c in col), 20), ((0, 8, 9), (0.8, 0.65, 0.45), 18)], shadow_center=(0, 2, 0), shadow_size=34)

def house(col=hexc('c9a88a'), wall=None, glow=0.0, snowy=False):
    """gable-end house whose side wall is the screen"""
    g = hexc('eef2f8') if snowy else GRN
    items = ground(g)
    items += [box(M(T(0, 6.7, -11), S(14, 13.4, 5.4)), col, 0, 0.1)]
    for s in (-1, 1):
        items.append(box(M(T(3.7 * s, 15.0, -11), Rz(-0.62 * s), S(9.6, 0.7, 6.4)), WHITE if snowy else hexc('6a3a32'), 0, 0.05))
    items.append(box(M(T(0, 14.6, -11), Rz(math.pi / 4), S(6.4, 6.4, 5.2)), col, 0, 0))
    items += [box(M(T(4.6, 18.0, -12), S(1.4, 3.6, 1.4)), hexc('8a5a4a'))]
    items.append(box(M(T(0, PY, -8.28), S(PW + 0.5, PH + 0.5, 0.2)), hexc('f2f2f2') if wall is None else tuple(c * 0.85 for c in wall), 0, 0.05))
    if wall: items.append(box(M(T(0, PY, -8.15), S(PW, PH, 0.1)), wall, glow, 0))
    for x, s, c in ((-15, 3, 'a3866a'), (15, 4, '6b7a8f')):
        items += building(x, -14, 11, 11, 8, hexc(c), night=True, seed=s)
    return items

def W(x, y, s=1.0, yaw=0.0, rot=0.0):
    """matrix for something 'projected' on the wall"""
    return M(T(x, PY - PH / 2 + y, PZ), Rz(rot), S(s, s, 0.16), Ry(yaw))

def wsnow(t, col, n=70, emi=0.6, seed=2):
    rng = random.Random(seed); out = []
    for i in range(n):
        x = rng.uniform(-PW / 2 + 0.3, PW / 2 - 0.3); sp = rng.uniform(1.0, 2.2)
        y = PH - 0.2 - ((t * sp + rng.uniform(0, PH)) % (PH - 0.4))
        x = max(-PW / 2 + 0.25, min(PW / 2 - 0.25, x + 0.3 * math.sin(t + i)))
        out.append(box(M(T(x, PY - PH / 2 + y, PZ), Rz(t + i), S(rng.uniform(0.22, 0.42)) , S(1, 1, 0.1)), col, emi, 0))
    return out

def popcorn(hand):
    return [box(M(hand, T(0, 0.1, 0.5), S(0.7, 0.9, 0.6)), hexc('d42a2a')), box(M(hand, T(0, 0.1, 0.81), S(0.2, 0.9, 0.02)), WHITE)] + \
           [ball(M(hand, T(0.2 * (i - 1), 0.62, 0.5 + 0.1 * (i % 2)), S(0.32)), hexc('fbf0c0')) for i in range(3)]

def audience(t, n=4, z=3.0, mood=None, seed=10, face=False, styles=None, w=2.5):
    """row watching the wall (backs to camera) or turned to camera (face=True)"""
    out = []
    for i in range(n):
        x = (i - (n - 1) / 2) * w
        yaw = math.pi + 0.45 * (1 if x < 0 else -1) if not face else 0.12 * (-1 if x > 0 else 1)
        p = dict(mouth='smile', rarm=(1.1, -0.1), rprop=popcorn)
        if mood: p.update(mood(i) or {})
        out += character(M(T(x, 0, z + 0.4 * (i % 2)), Ry(yaw)), (styles or {}).get(i, folk(seed + i)), p, t)
    return out

def wallcam(k=0.0, z=27.0):
    return dict(eye=(0.8, 7.0, z - 1.5 * k), target=(0, 6.2, -6), fov=40)

def goose_dream(t, win=True):
    out = [box(M(T(0, PY - PH / 2 + 0.6, PZ - 0.05), S(PW, 1.2, 0.08)), hexc('3f9a4a'), 0.3, 0)]
    lunge = 0.5 * math.sin(t * 5)
    out += character(W(-3.2 - 0.3 * lunge, 1.0, 1.35, 0.7, 0.12 * math.sin(t * 5)), dict(GRANDAD, glasses=None), dict(mouth='shock', eyes='wide', larm=(2.2, 0.4), rarm=(1.6 + 0.5 * math.sin(t * 9), -0.2)), t)
    out += goose(W(2.7 - 0.7 * lunge, 1.0, 1.7, -1.0), t, run=0.6, angry=True)
    return out

def s_hook(t, d, G):
    sg = t / d
    items = house(wall=(0.45, 0.72, 0.95), glow=0.55) + goose_dream(t)
    items += audience(t, 4)
    c = wallcam(sg)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.35: ov.append(st('DREAMS PLAY ON YOUR HOUSE', t, d * 0.35, bg=(110, 60, 190), size=68, y=1470))
    if sg > 0.75: ov.append(tag('EVERYONE CAN WATCH', 1610, dark=True, size=50))
    return dict(items=items, cam=c, env=nenv(), ov=ov, cap_y=1750)

def wide(wall, dream, t, d, e=None, aud=None, col=None, glow=0.55, z=24.0):
    items = house(col=col or hexc('c9a88a'), wall=wall, glow=glow) + dream
    if aud is None: aud = audience(t, 3, z=2.5)
    return items + aud, dict(eye=(-0.8, 7.0, z), target=(0, 6.4, -6), fov=40)

def s_goose(t, d, G):
    sg = t / d
    items, c = wide((0.45, 0.72, 0.95), goose_dream(t), t, d, aud=audience(t, 3, z=2.5, seed=14))
    ov = [tag("GRANDAD'S HOUSE")]
    n = 41 + int(sg * 2)
    if sg > 0.4: ov.append(st(f'GOOSE {2911 if sg < 0.8 else 2912} - 0 GRANDAD', t, d * 0.4, bg=(200, 30, 40), size=68, y=1470))
    return dict(items=items, cam=c, env=nenv(), ov=ov, shake=0.1, cap_y=1700)

def s_shed(t, d, G):
    sg = t / d
    b = PY - PH / 2
    dr = [box(M(T(0, b + 0.5, PZ - 0.05), S(PW, 1.0, 0.08)), hexc('4a9a4a'), 0.3, 0), box(M(T(0, b + 3.4, PZ), S(5.4, 4.8, 0.12)), hexc('8a5a30'), 0.25, 0)]
    dr += [box(M(T(0, b + 3.4, PZ + 0.08), S(0.06 if i else 0, 4.8, 0.04)), hexc('5a3a1a')) for i in (0,)]
    dr += [box(M(T(-2.7 + i * 0.9, b + 3.4, PZ + 0.08), S(0.08, 4.8, 0.04)), hexc('5a3a1a'), 0.1, 0) for i in range(7)]
    dr += [box(M(T(s * 1.6, b + 6.6, PZ), Rz(-0.5 * s), S(3.9, 0.5, 0.2)), hexc('4a3a3a'), 0.2, 0) for s in (-1, 1)]
    dr += [box(M(T(0, b + 2.6, PZ + 0.12), S(1.8, 3.2, 0.06)), hexc('6a4020'), 0.2, 0), ball(M(T(0.6, b + 2.6, PZ + 0.2), S(0.25)), hexc('f2c94c'), 0.6)]
    bored = sg > 0.5
    aud = audience(t, 3, z=3.0, seed=18, face=bored, mood=lambda i: dict(mouth='flat', eyes='tired' if i != 1 else 'closed', hroll=0.25 if i == 1 else 0) if bored else None)
    items, c = wide((0.55, 0.8, 0.98), dr, t, d, aud=aud)
    ov = [tag("DAD'S HOUSE: 'SHED'")]
    ov.append((ui.label_tag('4 HOURS', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 1300) if not bored else st('1/5 STARS', t, d * 0.5, bg=(230, 150, 20), size=110, y=1480))
    return dict(items=items, cam=c, env=nenv(), ov=ov, cap_y=1710)

def s_nan(t, d, G):
    sg = t / d
    b = PY - PH / 2
    dr = [box(M(T(0, b + 1.0 + 0.2 * math.sin(t * 3), PZ - 0.04), S(PW, 2.0, 0.08)), hexc('1f5fb0'), 0.4, 0)]
    ro = 0.06 * math.sin(t * 3)
    dr += [box(M(W(0, 2.2, 1.0, 0, ro), S(7.0, 1.6, 1)), hexc('7a4a24'), 0.2, 0.05), box(M(W(1.9, 5.4, 1.0, 0, ro), S(0.3, 5.5, 1)), hexc('5a3a1a'), 0.2, 0),
           box(M(W(3.3, 6.6, 1.0, 0, ro), S(2.4, 1.8, 1)), BLACK, 0, 0), ball(M(W(3.3, 6.7, 1.0, 0, ro), T(0, 0, 0.6), S(0.9, 0.9, 0.4)), WHITE, 0.6)]
    dr += character(W(-1.2, 2.9, 1.25, 0.2, ro), dict(NANN, shirt=hexc('a02030'), sleeve=hexc('a02030'), hat=('beanie', BLACK)),
                    dict(mouth='grin', eyes='wide', rarm=(2.6 + 0.3 * math.sin(t * 5), -0.2), larm=(0.8, 0.8), brows='angry',
                         rprop=lambda h: [box(M(h, T(0, -1.2, 0), S(0.22, 2.6, 0.22)), (0.9, 0.9, 0.95), 0.4, 0)]), t)
    items, c = wide((0.98, 0.62, 0.35), dr, t, d, aud=audience(t, 4, z=2.5, seed=22, mood=lambda i: dict(larm=(2.7, 0.2)) if sg > 0.5 and i % 2 else None))
    ov = [tag("NAN'S HOUSE: SEASON 9, EPISODE 4", size=42)]
    if sg > 0.45: ov.append(st('NO SPOILERS', t, d * 0.45, bg=(200, 30, 40), size=110, y=1480))
    return dict(items=items, cam=c, env=nenv((1, 0.75, 0.5)), ov=ov, cap_y=1710)

def s_me(t, d, G):
    sg = t / d
    items = house(wall=WHITEWALL, glow=0.15)
    items += character(M(T(-0.6, 0, 4.0), Ry(0.1)), EDIE, dict(mouth='flat' if sg < 0.6 else 'sad', eyes='open' if sg < 0.6 else 'tired', larm=(0.5, 0.5) if 0.3 < sg < 0.6 else (0.2, 0.1)), t)
    if sg > 0.55:
        k = (sg - 0.55) / 0.45
        items += character(M(T(lerp(-9, 5, k), 0, 0.5), Ry(1.3)), folk(31), dict(walk=1.0, rprop=popcorn, rarm=(1.1, 0)), t)
        items += character(M(T(lerp(-12, 2, k), 0, 0.3), Ry(1.3)), folk(32), dict(walk=1.0), t)
    c = dict(eye=(0, 5.2, 17.5), target=(0, 4.6, -3), fov=42)
    ov = [tag("EDIE'S HOUSE")]
    if sg > 0.3: ov.append(st('BLANK', t, d * 0.3, bg=(90, 90, 100), size=130, y=1440))
    return dict(items=items, cam=c, env=nenv(k=0.5), ov=ov, cap_y=1700)

def s_dark(t, d, G):
    sg = t / d
    off = sg > 0.6
    items = ground(GRN)
    for i, (x, z, c) in enumerate(((-5.2, -8, 'c9a88a'), (5.2, -8, '8fa0b0'), (-5.2, -20, 'b08a9a'), (5.2, -20, '9ab08a'))):
        items += [box(M(T(x, 6 + (z < -10) * 5, z), S(9, 12 + (z < -10) * 10, 5)), hexc(c), 0, 0.1)]
        on = not (sg > 0.45 + 0.06 * i)
        wc = [(0.45, 0.72, 0.95), (0.98, 0.62, 0.35), (0.6, 0.9, 0.6), (0.9, 0.6, 0.9)][i] if on else (0.06, 0.06, 0.1)
        items.append(box(M(T(x, 6.4 + (z < -10) * 9, z + 2.6), S(7, 6.6, 0.1)), wc, 0.8 if on else 0, 0))
    items += audience(t, 3, z=3.0, seed=40, face=sg > 0.5, mood=lambda i: dict(mouth='shock', eyes='wide') if off else None)
    c = dict(eye=(0, 7, 23), target=(0, 6.6, -4), fov=44)
    ov = [tag('CHRISTMAS EVE')]
    if sg > 0.28: ov.append(st('TOO EXCITED TO SLEEP' if not off else 'NO DREAMS TONIGHT', t, d * (0.28 if not off else 0.6), bg=(200, 30, 40) if not off else (30, 30, 40), size=82, y=1460))
    return dict(items=items, cam=c, env=nenv(k=0.2 if off else 0.9), ov=ov, cap_y=1710)

def s_cold(t, d, G):
    sg = t / d
    items = ground(GRN) + building(-9, -14, 12, 12, 8, hexc('a3866a'), night=True, seed=3) + building(7, -14, 13, 14, 8, hexc('6b7a8f'), night=True, seed=9)
    sty = {0: NANN, 1: DADN, 2: folk(5)}
    items += audience(t, 3, z=2.0, face=True, styles=sty, w=2.5, mood=lambda i: dict(mouth='sad', eyes='tired', hyaw=0.06 * math.sin(t * 22 + i)))
    items += audience(t, 4, z=-2.5, face=True, seed=45, w=2.8, mood=lambda i: dict(mouth='sad'))
    c = frame_cam([(-2.9, 0, 2.0), (2.9, 0, 2.0)], (0.0, 0.14, 1), fov=40, margin=1.1, height=5.6)
    ov = [tag('NO GOOSE. NO SHED.')]
    if sg > 0.5: ov.append(st('JUST COLD POPCORN', t, d * 0.5, bg=(30, 30, 40), size=84, y=1440))
    return dict(items=items, cam=c, env=nenv((0.5, 0.6, 1), 0.6), ov=ov, cap_y=1700)

def s_sleepy(t, d, G):
    sg = t / d
    items = ground(GRN) + building(-9, -14, 12, 12, 8, hexc('a3866a'), night=True, seed=3) + building(7, -14, 13, 14, 8, hexc('6b7a8f'), night=True, seed=9)
    tramp = sg > 0.55
    if not tramp:
        items += audience(t, 4, z=-0.5, face=True, styles={0: NANN, 1: DADN, 2: MUM}, w=2.2, mood=lambda i: dict(mouth='open', eyes='wide', hpitch=0.15))
        items += character(M(T(0, 0, 3.2)), EDIE, dict(mouth='flat', eyes='wide', look=(math.sin(t * 5), 0), larm=(0.9, 0.8), rarm=(0.9, -0.8)), t)
        c = frame_cam([(-2.6, 0, 1.0), (2.6, 0, 1.0)], (0.0, 0.16, 1), fov=38, margin=1.15, height=5.2)
        ov = [tag('EDIE CAN SLEEP ANYWHERE', size=50)]
    else:
        h = 2.2 + 2.4 * abs(math.sin(t * 4))
        items += [cyl(M(T(0, 1.8, 0), S(8, 0.15, 8)), (0.1, 0.1, 0.14)), cyl(M(T(0, 1.75, 0), S(8.8, 0.2, 8.8)), hexc('2f7de0'))]
        items += [box(M(T(3.6 * math.cos(a), 0.9, 3.6 * math.sin(a)), S(0.2, 1.8, 0.2)), (0.6, 0.6, 0.65)) for a in (0.6, 2.5, 3.8, 5.6)]
        items += character(M(T(-2.2, h + 0.4, 0), Ry(0.0), Rz(-math.pi / 2), Ry(-0.9)), PJ, dict(mouth='open', eyes='closed', larm=(0.2, 0.4), rarm=(0.3, -0.5)), t)
        c = dict(eye=(0, 7.0, 17), target=(0, 3.6, 0), fov=38)
        ov = [tag('ON A TRAMPOLINE'), (ui.label_tag('Z' * (1 + int(t * 3) % 3), size=70), 760, 620), st('STILL ASLEEP', t, d * 0.6, bg=(47, 125, 224), size=100, y=1440)]
    return dict(items=items, cam=c, env=nenv(k=0.8, amb=1.2), ov=ov, cap_y=1700)

def s_wait(t, d, G):
    sg = t / d
    if sg < 0.36:
        items = bedroom(t)
        items += character(M(T(-5, 2.5, -2.6), Rx(-math.pi / 2), S(1.25)), PJ, dict(mouth='smile', eyes='closed'), t)
        items += [box(M(T(-5, 2.95, -3.2), S(6.7, 1.1, 4.4)), hexc('e85d5d'), 0, 0.4)]
        c = dict(eye=(-3.4, 9.5, 4.0), target=(-5, 2.4, -5.6), fov=46)
        return dict(items=items, cam=c, env=env(INDOOR, sun_col=(0.4, 0.45, 0.6), amb_sky=(0.42, 0.45, 0.6), shadow_center=(-4, 2, -4), shadow_size=14), ov=[tag('BEDTIME')], cap_y=1500)
    items = house(wall=WHITEWALL, glow=0.15)
    for r in range(3):
        items += audience(t, 5 + r, z=5.0 - r * 2.8, seed=50 + r * 7, w=2.2, mood=lambda i: dict(rprop=popcorn if (i + r) % 2 else None, rarm=(1.1, -0.1)))
    c = dict(eye=(0, 10.5, 27), target=(0, 5.6, -4), fov=42)
    return dict(items=items, cam=c, env=nenv(k=0.6), ov=[tag('300 PEOPLE IN THE GARDEN', size=50), st('WAITING...', t, d * 0.5, bg=(110, 60, 190), size=110, y=1480)], cap_y=1710)

def s_nothing(t, d, G):
    sg = t / d
    items = house(wall=WHITEWALL, glow=0.15) + wsnow(t, (0.97, 0.97, 0.97), 60, 0.12)
    leave = sg > 0.5
    for i in range(5):
        x = (i - 2) * 2.4
        if leave:
            k = (sg - 0.5) / 0.5
            items += character(M(T(x * (1 + 0.5 * k), 0, 2.0 + 2.5 * k), Ry(0.5 * (1 if x > 0 else -1))), folk(60 + i), dict(walk=0.8, mouth='sad', eyes='tired', hpitch=0.2), t)
        else:
            items += character(M(T(x, 0, 2.0), Ry(math.pi + 0.3 * (-1 if x > 0 else 1))), folk(60 + i), dict(mouth='flat', rarm=(1.1, 0), rprop=popcorn), t)
    c = dict(eye=(0, 6.5, 24), target=(0, 6.0, -5), fov=42)
    ov = [tag('HOUR 3')]
    ov.append(st('NOTHING' if not leave else 'PEOPLE GO HOME', t, d * 0.5 if leave else 0.05, bg=(90, 90, 100) if not leave else (30, 30, 40), size=110 if not leave else 88, y=1480))
    return dict(items=items, cam=c, env=nenv(k=0.5), ov=ov, cap_y=1710)

def rims(hd):
    g = hexc('8a6a2a'); out = []
    for s in (-1, 1):
        x = 0.28 * s
        out += [box(M(hd, T(x, 0.97, 0.7), S(0.5, 0.06, 0.06)), g), box(M(hd, T(x, 0.53, 0.7), S(0.5, 0.06, 0.06)), g),
                box(M(hd, T(x - 0.23, 0.75, 0.7), S(0.06, 0.46, 0.06)), g), box(M(hd, T(x + 0.23, 0.75, 0.7), S(0.06, 0.46, 0.06)), g)]
    return out

def s_glasses(t, d, G):
    sg = t / d
    on = sg > 0.3
    if sg < 0.66:
        items = ground(GRN) + building(-9, -14, 12, 12, 8, hexc('a3866a'), night=True, seed=3) + building(7, -14, 13, 14, 8, hexc('6b7a8f'), night=True, seed=9)
        items += character(M(T(0, 0, 0)), dict(NANN, head_extra=rims if on else None), dict(mouth='flat' if sg < 0.4 else 'shock', eyes='tired' if not on else 'wide', hpitch=-0.1,
                           rarm=(2.3, -0.5) if sg < 0.45 else (0.4, 0)), t)
        c = dict(eye=(0.6, 4.6, 7.6 - 1.6 * sg), target=(0, 4.2, 0), fov=38)
        ov = [tag('NAN PUTS HER GLASSES ON', size=50)]
        return dict(items=items, cam=c, env=nenv(k=0.9), ov=ov, cap_y=1500)
    items = house(wall=(0.86, 0.87, 0.9), glow=0.15) + wsnow(t, WHITE, 90, 0.7)
    c = dict(eye=(0, 7.2, 9.5 - 1.5 * sg), target=(0, 7.2, -8), fov=40)
    return dict(items=items, cam=c, env=nenv(k=0.5), ov=[st("IT'S MOVING", t, d * 0.66, bg=(110, 60, 190), size=110, y=1480)], cap_y=1700)

def s_snow(t, d, G):
    sg = t / d
    items = house(wall=(0.84, 0.86, 0.9), glow=0.15) + wsnow(t, WHITE, 100, 0.7)
    items += audience(t, 3, z=3.0, face=True, styles={0: folk(5), 1: dict(NANN, head_extra=rims), 2: DADN}, w=2.3, mood=lambda i: dict(mouth='shock', eyes='wide', rarm=(2.6, -0.3) if i == 1 else (1.1, 0), rprop=None if i == 1 else popcorn))
    c = dict(eye=(0, 5.8, 20), target=(0, 5.4, -3), fov=42)
    ov = [tag('WHITE SNOW. WHITE HOUSE.', size=50)]
    if sg > 0.5: ov.append(st('EVERY NIGHT: 11 YEARS', t, d * 0.5, bg=(47, 125, 224), size=80, y=1480))
    return dict(items=items, cam=c, env=nenv(k=0.6), ov=ov, cap_y=1710)

def roller(hand):
    return [cyl(M(hand, T(0, -0.6, 0.1), S(0.18, 1.8, 0.18)), hexc('8a6a4a')), cyl(M(hand, T(0, -1.6, 0.1), Rz(math.pi / 2), S(0.6, 1.8, 0.6)), hexc('2a62c8'))]

def s_paint(t, d, G):
    sg = t / d
    k = ease(min(1, sg / 0.4))
    blue = (0.10, 0.25, 0.62)
    items = house(wall=WHITEWALL, glow=0.1)
    items.append(box(M(T(0, PY + PH / 2 - PH * k / 2, -8.08), S(PW, PH * k + 0.01, 0.1)), blue, 0.35, 0))
    items += wsnow(t, WHITE, 110, 0.9)
    done = sg > 0.42
    if not done:
        items += character(M(T(-1.5, 0, -5.8), Ry(math.pi - 0.5)), DAD, dict(rarm=(2.7 + 0.4 * math.sin(t * 14), 0), rprop=roller), t)
    items += audience(t, 4, z=3.0, face=False, seed=70, mood=lambda i: dict(larm=(2.8, 0.3), rarm=(2.8, -0.3), rprop=None, jump=0.4 * abs(math.sin(t * 7 + i))) if done else None)
    c = dict(eye=(0.8, 6.8, 24.5), target=(0, 6.2, -6), fov=40)
    ov = [tag('DAD PAINTS THE HOUSE' if not done else "EDIE'S DREAM", size=54)]
    if done: ov.append(st('FIRST SNOW EVER SEEN HERE', t, d * 0.6, bg=(47, 125, 224), size=70, y=1480) if sg > 0.6 else tag('WOW', 1480, dark=True, size=60))
    return dict(items=items, cam=c, env=nenv((0.5, 0.7, 1.0)), ov=ov, cap_y=1710)

def s_real(t, d, G):
    sg = t / d
    out_ = sg > 0.5
    items = house(wall=(0.10, 0.25, 0.62), glow=0.35, snowy=out_)
    items += character(M(T(-1.3, 0, 3.0), Ry(0.2)), PJ, dict(mouth='shock' if out_ else 'flat', eyes='wide' if out_ else 'tired', larm=(1.9, 0.9) if out_ else (0.2, 0), rarm=(1.9, -0.9) if out_ else (0.2, 0), hpitch=-0.25 if out_ else 0.1), t)
    items += character(M(T(1.6, 0, 2.4), Ry(-0.3)), MUM, dict(mouth='grin' if out_ else 'smile', eyes='happy', larm=(1.3, 0.3)), t)
    if out_: items += snow(t, (0, 0, 2), 200, 14, hgt=18)
    c = frame_cam([(-1.8, 0, 3.0), (1.8, 0, 2.4)], (0.0, 0.1, 1), fov=40, margin=1.6, height=6.0, lift=0.5)
    ov = [tag('MIDNIGHT')]
    if out_: ov.append(st("IT'S SNOWING. FOR REAL.", t, d * 0.5, bg=(47, 125, 224), size=78, y=1460))
    return dict(items=items, cam=c, env=nenv((0.6, 0.75, 1.0), amb=1.2), ov=ov, cap_y=1700)

def s_end(t, d, G):
    sg = t / d
    if sg < 0.4:
        items = house(wall=(0.10, 0.25, 0.62), glow=0.35, snowy=True) + wsnow(t, WHITE, 90, 0.9) + snow(t, (0, 0, 0), 80, 16)
        items += audience(t, 5, z=2.0, seed=80, w=2.3, mood=lambda i: dict(larm=(2.8, 0.2)))
        items += character(M(T(0, 0, 5.6)), EDIE, dict(mouth='grin', eyes='happy', larm=(0.9, 0.9), rarm=(0.9, -0.9)), t)
        c = dict(eye=(0, 6.8, 23), target=(0, 5.8, -4), fov=40)
        ov = [tag('BEST WALL IN TOWN')]
    else:
        items = house(wall=(0.45, 0.72, 0.95), glow=0.55, snowy=True) + snow(t, (0, 0, 0), 60, 16)
        items += [box(M(T(0, PY - PH / 2 + 0.6, PZ - 0.05), S(PW, 1.2, 0.08)), hexc('3f9a4a'), 0.3, 0)]
        items += goose(W(0.8, 0.9, 1.9, -0.85, 0.06 * math.sin(t * 12)), t, run=0.5, angry=True)
        items += character(M(T(-2.2, 0, 4.0), Ry(0.2)), dict(GRANDAD, glasses=None, hat=('santa', hexc('d42a2a'))), dict(mouth='grin', eyes='happy', larm=(2.6, 0.4), rarm=(2.6, -0.4)), t)
        c = dict(eye=(0, 6.8, 22), target=(0, 5.9, -4), fov=40)
        ov = [tag('AUDIENCE: 1 (GRANDAD)', size=52), st('GOOSE: FURIOUS', t, d * 0.4, bg=(200, 30, 40), size=100, y=1440)]
        if sg > 0.65: ov.append(tag("WHAT'S ON YOUR WALL?", 1590, dark=True, size=54))
    return dict(items=items, cam=c, env=nenv(), ov=ov, cap_y=1730)

SHOTS = [
    dict(say="[drama] In this town, [flat] your dreams play on the side of your house. [n] And everyone can watch.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.35, 'ding', 0.5)]),
    dict(say="[n] Grandad fights a goose. Every night. [flat] The goose is winning.", fn=s_goose, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'thud', 0.6)]),
    dict(say="[n] Dad dreams about his shed. [flat] Four hours. Just the shed. [n] Terrible reviews.", fn=s_shed, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'sad_trombone', 0.3)]),
    dict(say="[up] Nan's on season nine. [flat] Nobody's allowed to spoil it.", fn=s_nan, music=1.1,
         sfx=lambda d, v: [(0.05, 'cheer', 0.4), (d * 0.45, 'pop', 0.5)]),
    dict(say="[n] Me? I'm Edie. [flat] My wall's blank. It's always been blank. [n] People walk straight past.", fn=s_me, music=0.5,
         sfx=lambda d, v: [(d * 0.3, 'power_down', 0.4)]),
    dict(say="[drama] But on Christmas Eve, [n] everyone's too excited to sleep. [flat] Every wall in town goes dark.", fn=s_dark, music=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.3)] + [(d * (0.45 + 0.06 * i), 'snap', 0.5) for i in range(4)] + [(d * 0.7, 'power_down', 0.5)]),
    dict(say="[n] No goose. No shed. [sad] Just the whole town, stood in the cold, with popcorn.", fn=s_cold, music=0.4,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.3), (d * 0.5, 'pop', 0.4)]),
    dict(say="[n] Then they all look at me. I can sleep anywhere. [flat] I once fell asleep on a trampoline.", fn=s_sleepy, music=0.8,
         sfx=lambda d, v: [(0.05, 'scratch', 0.4), (d * 0.55, 'whoosh', 0.4), (d * 0.7, 'pop', 0.3)]),
    dict(say="[n] So I go to bed. Three hundred people sit in our garden. [whisper] And they wait.", fn=s_wait, music=0.4,
         sfx=lambda d, v: [(d * 0.36, 'whoosh', 0.3)]),
    dict(say="[flat] Nothing. Just a white wall. [sad] People start going home.", fn=s_nothing, music=0.2,
         sfx=lambda d, v: [(0.05, 'power_down', 0.4)]),
    dict(say="[n] Then Nan puts her glasses on. [whisper] It's not blank. [drama] It's moving.", fn=s_glasses, music=0.3,
         sfx=lambda d, v: [(d * 0.3, 'ding', 0.4), (d * 0.4, 'riser', 0.4), (d * 0.66, 'boom', 0.5)]),
    dict(say="[n] It's snow. [flat] White snow, on a white house. [n] I've dreamt about snow every night for eleven years.", fn=s_snow, music=0.8,
         sfx=lambda d, v: [(0.05, 'ding', 0.6), (d * 0.5, 'pop', 0.4)]),
    dict(say="[up] So Dad paints the house blue. [n] And it snows all over the wall. [flat] It's never snowed in this town before.", fn=s_paint, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.42, 'cheer', 0.6)]),
    dict(say="[n] At midnight, Mum wakes me up. She says, look. [drama] It's snowing. [n] For real.", fn=s_real, music=0.9, pad=0.4,
         sfx=lambda d, v: [(d * 0.45, 'riser', 0.3), (d * 0.5, 'ding', 0.7)]),
    dict(say="[up] Now I've got the best wall in town. [flat] The goose is furious. [q] What would be on your wall?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'cheer', 0.5), (d * 0.4, 'scratch', 0.6)]),
]
