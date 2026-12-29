"""Short 203 — '2027 lake jump' New Year trend (you jump on stone numbers 2 0 2 6 standing in a lake until each one sinks, then a gold 2027
rises out of the water), family edition at the park duck pond. 'The twenty twenty seven lake jump. My whole family tried it.'
Dad jumps on the first 2: the 2 doesn't sink, Dad does. Nan jumps on the 0: it sinks very politely, she hops back and curtsies (the ducks clap).
Grandad won't do the 6: he liked twenty twenty six. YOU CHOOSE who does the 6: A me (it sinks, a gold 7 rises... with a duck sat on it) /
B the dog (sinks the 6, swims off with the gold 7). Then the gold 2027 rises out of the lake... backwards. 'Right. Everybody back in for...'
loops into 'The twenty twenty seven lake jump.' ~30s loop.
Reusable: numeral(m, ch, col, s, mirror, e) chunky seven-segment 3D digit (0-9, feet at origin, facing +z; mirror=True reads back to front),
year_row(...) a row of digits, lake(t) frosty park lake with bank, reeds, pines and houses, cduck(x, z, t, clap) duck that claps its wings,
splash(x, z, t, t0) water splash + ripples, swim(x, z, st, t) a character treading water (head above the surface), sparkle(...) gold glints."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import DAD, NAN
from v21 import GRANDAD
from v19 import pop
from v186 import tree
from v197 import pdog, shades
from v200 import flip, hop, ME, stamp_ov, ovs, capt

OUTFILE = "Short 203 - The 2027 Lake Jump.mp4"
HOOK = None
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2030; HANDHELD = True; GRADE = True
CAP_FIX = {'Twenty twenty seven': '2027', 'twenty twenty seven': '2027', 'Twenty twenty six': '2026', 'twenty twenty six': '2026',
           'on the two.': 'on the 2.', 'The two': 'The 2', 'the zero.': 'the 0.', 'the six?': 'the 6?', 'Who does the six?': 'Who does the 6?', 'the six.': 'the 6.', 'The six': 'The 6',
           'gold seven': 'gold 7', 'the seven.': 'the 7.'}
HIGHLIGHT = ['2027', '2026', 'lake', 'jump.', 'family', 'dad', 'nan', 'grandad', 'dog', '2.', '2', '0.', '6.', '6?', '6', 'gold', '7', '7.',
             'sink.', 'sank', 'did.', 'politely.', 'curtsied.', 'ducks', 'clapped.', 'duck', 'backwards.', 'me?', 'in']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'])
NAN0 = dict(NAN, sleeve=NAN['shirt'])
GD = dict(GRANDAD)
GOLD = hexc('f2c230'); STONE = hexc('8c919a'); STONE2 = hexc('6e737c')
CAPY = 1560

def P_(**k):
    d = dict(mouth='grin', eyes='happy', larm=(.15, .08), rarm=(.15, .08)); d.update(k); return d

# ---------- numerals ----------
SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}
NW, NH, NT, ND = 2.4, 3.6, .72, 1.4   # width, height, stroke, depth (at s=1)
def numeral(m, ch, col=STONE, s=1.0, mirror=False, e=0.0, col2=None):
    """chunky seven-segment digit, bottom centre at m, facing +z. mirror=True flips it left-right (as if seen from behind)"""
    m = M(m, S(s)); q = -1 if mirror else 1; o = []
    w, h, th, dp = NW, NH, NT, ND
    c2 = col2 or col
    for sg in SEG[ch]:
        if sg in 'adg':
            y = {'a': h - th / 2, 'd': th / 2, 'g': h / 2}[sg]
            o.append(box(M(m, T(0, y, 0), S(w, th, dp)), col, e, .14))
        else:
            x = (w / 2 - th / 2) * (1 if sg in 'bc' else -1) * q
            y = 3 * h / 4 if sg in 'bf' else h / 4
            o.append(box(M(m, T(x, y, 0), S(th, h / 2 + th * .5, dp)), c2, e, .14))
    return o

def top_of(s=1.0): return NH * s
XS = (-5.1, -1.7, 1.7, 5.1); SZ = 3.0; SS = .85
def year_row(text='2026', ys=(0, 0, 0, 0), col=STONE, mirror=False, e=0.0, s=SS, skip=()):
    o = []
    chars = text[::-1] if mirror else text   # 'backwards' = digits in reverse order (7202), still readable
    for i, ch in enumerate(chars):
        if i in skip or ys[i] < -NH * s - .1: continue
        o += numeral(M(T(XS[i], ys[i], SZ), Ry(.04 * (i - 1.5))), ch, col, s, False, e, col2=None if col != STONE else STONE2)
    return o

# ---------- set ----------
def cduck(x, z, t, s=1.0, yaw=0.0, clap=False, swim=0.0):
    """duck floating on the water; clap=True flaps both wings together"""
    m = M(T(x + swim, .1 + .05 * math.sin(t * 3 + x), z), Ry(yaw), S(s)); y = hexc('f5cd30')
    o = [ball(M(m, T(0, .45, 0), S(.9, .6, 1.2)), y, .1), ball(M(m, T(0, 1.05, .55), S(.55)), y, .1), box(M(m, T(0, 1.0, 1.05), S(.35, .14, .4)), hexc('f08a20'), 0, .05)]
    o += [ball(M(m, T(q * .25, 1.2, .95), S(.11)), BLACK) for q in (-1, 1)]
    a = (.9 + .8 * math.sin(t * 22)) if clap else .15
    o += [box(M(m, T(q * .42, .6, 0), Rz(q * a), T(q * .25, .1, 0), S(.5, .14, .7)), hexc('e8b820'), .05, .06) for q in (-1, 1)]
    return o

def reeds(x, z, n=5):
    r = random.Random(int(x * 7 + z)); o = []
    for i in range(n):
        h = r.uniform(1.4, 2.4); xx = x + r.uniform(-.8, .8); zz = z + r.uniform(-.4, .4)
        o += [cyl(M(T(xx, h / 2, zz), Rz(r.uniform(-.15, .15)), S(.08, h, .08)), hexc('6a7a3a')), cyl(M(T(xx, h, zz), S(.18, .5, .18)), hexc('6a4a2a'))]
    return o

def lake(t, nsnow=60):
    o = ground(hexc('dfe8dc'))
    o += [box(M(T(0, .03, -1), S(34, .1, 13)), hexc('3a78b0'), .12, .5), box(M(T(0, .015, -1), S(35.6, .06, 14.6)), hexc('9a8a6a'), 0, .5)]
    o += [box(M(T(0, .05, -1 + 4 * k), S(30 - 3 * abs(k), .02, .12)), hexc('6aa8d8'), .2, 0) for k in (-1.2, -.4, .5)]
    o += tree_pine(-13, -12, 1.1, snow=True, star=False) + tree_pine(13, -13, 1.2, snow=True, star=False) + tree_pine(-19, -16, 1.3, snow=True, star=False)
    o += tree(8, -16, 1.1) + tree(-7, -18, 1.2) + tree(18, -9, 1.0)
    for i, x in enumerate((-20, -9, 4, 16)):
        o += building(x, -32, 9, 7 + 2 * (i % 2), 8, hexc(('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[i]), seed=i)
    o += reeds(-14.5, 4.5) + reeds(14.0, 4.8) + reeds(-15, -6)
    o += [box(M(T(-9, 1.0, 9.5), S(4, .3, 1.2)), hexc('6b4a2a'), 0, .03), box(M(T(-9, 1.6, 9.0), S(4, 1.2, .2)), hexc('6b4a2a'), 0, .03)]
    o += snow(t, (0, 0, 2), nsnow, 30)
    return o

def lenv(): return env(WINTER_DAY, sun_dir=(-.4, -1, -.55), shadow_center=(0, 2, 3), shadow_size=28)

def splash(x, z, t, t0, s=1.0, n=10):
    a = t - t0
    if a < 0 or a > 1.4: return []
    o = []
    if a < .6:
        for i in range(n):
            q = i / n * 2 * math.pi; r = (.6 + a * 4) * s
            o.append(ball(M(T(x + math.cos(q) * r, .2 + a * 5 * s - 9 * a * a * s, z + math.sin(q) * r * .6), S((.7 - a) * s)), hexc('e8f4ff'), .2))
    for k in range(3):
        rr = (a - k * .2) * 4 * s
        if rr > 0: o.append(cyl(M(T(x, .06, z), S(rr * 2, .02, rr * 1.3)), hexc('bfe0f8'), .3))
    return o

def sparkle(x, y, z, t, r=2.6, n=8, k=1.0):
    rr = random.Random(3); o = []
    for i in range(n):
        ph = rr.random() * 6.3; a = (math.sin(t * 6 + ph) + 1) / 2
        o.append(ball(M(T(x + rr.uniform(-r, r), y + rr.uniform(0, r * 1.4), z + 1.0), S(.18 + .25 * a * k)), hexc('fff2a0'), 1.0))
    return o

def swim(x, z, st, t, pose=None, depth=3.9, yaw=.2):
    """character treading water: body under the surface, head and shoulders above"""
    p = P_(mouth='flat', eyes='tired', larm=(.9 + .3 * math.sin(t * 6), .6), rarm=(.9 + .3 * math.sin(t * 6 + 1), .6)); p.update(pose or {})
    sc = st.get('scale', 1.0)
    return character(M(T(x, -depth * sc + .12 * math.sin(t * 3), z), Ry(yaw)), st, p, t) + \
           [cyl(M(T(x, .07, z), S(1.6 * sc + .2 * math.sin(t * 4), .02, 1.2 * sc)), hexc('bfe0f8'), .3)]

def bank(x, z=8.0, yaw=.45): return M(T(x, 0, z), Ry(yaw))
def stone_top(i, y=0.0): return (XS[i], y + top_of(SS), SZ)
def sink(t, t0, dur=1.0, depth=NH * SS + .4):
    """stone y offset once it starts sinking at t0"""
    if t < t0: return 0.0
    k = min(1.0, (t - t0) / dur); return -depth * ease(k) + .06 * math.sin(t * 18) * (1 - k)

def jumper(st, t, f, a, b, pose_air=None, pose_land=None, pose_pre=None):
    m = hop(T(0, 0, 0), a, b, f, c=2.6)
    m = M(m, Ry(.45))
    if f['ph'] == 'pre': p = P_(**(pose_pre or {}))
    elif f['ph'] == 'air': p = P_(lleg=-.8, rleg=-.6, larm=(2.6, .4), rarm=(2.6, .4), mouth='open', eyes='wide'); p.update(pose_air or {})
    else: p = P_(larm=(2.8, .4), rarm=(2.8, .4)); p.update(pose_land or {})
    return character(m, st, p, t)

def lcam(fx, fy=2.6, fz=4.5, dist=17.0, h=6.0, fov=44, sideways=-.15, t=0.0, d=1.0, push=1.2):
    k = t / d
    e = (fx + sideways * dist, fy + h - 2.6, fz + dist - push * k)
    return dict(eye=e, target=(fx, fy, fz), fov=fov)

# ---------- shots ----------
def s_hook(t, d, G):
    items = lake(t) + year_row('2026')
    items += character(bank(-3.9, 16.5, .2), DAD0, P_(larm=(2.8, .4), rarm=(.2, .1)), t)
    items += character(bank(-1.3, 16.8, .08), NAN0, P_(mouth='smile', larm=(.2, .1), rarm=(1.8, .3)), t)
    items += character(bank(1.3, 16.8, -.08), GD, P_(mouth='flat', eyes='open', larm=(.4, -.6), rarm=(.4, -.6)), t)
    items += character(bank(3.7, 16.5, -.2), ME, P_(larm=(2.8, .4), rarm=(2.8, .4), jump=.15 * abs(math.sin(t * 6))), t)
    items += pdog(bank(5.4, 17.2, -.35), t, s=.9, sit=True, happy=True, walk=0)
    items += cduck(-8.5, -3.0, t, yaw=.8) + cduck(8.0, -4.0, t, .9, yaw=-.9) + cduck(0, -5.5, t, .8, yaw=.2)
    c = cam_lerp(((0, 13.0, 36.0), (0, 2.6, 6.0)), ((0, 12.6, 34.5), (0, 2.6, 6.0)), t / d, (50, 49))
    ov = ovs(stamp_ov(t, 0.0, '2027 LAKE JUMP', (40, 120, 220), y=290, size=96))
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.3, flash=.35 if t < .08 else 0)

def s_dad(t, d, G):
    T0 = .55; f = flip(t, T0, .7, 2.2, turns=0)
    tf = capt(G, 'dad did', d * .72)
    items = lake(t) + year_row('2026')
    if t < tf:
        items += jumper(DAD0, t, f, (XS[0] - 2.3, 0, 7.6), stone_top(0), pose_land=dict(larm=(2.8, .4), rarm=(2.8, .4), mouth='grin', eyes='happy')
                        if t < capt(G, "didn't", d * .45) else dict(larm=(1.2, 1.0), rarm=(1.2, 1.0), mouth='open', eyes='wide', lean=-.2))
    else:
        k = min(1.0, (t - tf) / .35)
        if k < 1:
            items += character(M(T(XS[0] + 1.2 * k, top_of(SS) * (1 - k) - 3.8 * k * k, SZ + .8 * k), Ry(.45), Rz(-.6 * k)), DAD0,
                               P_(mouth='shock', eyes='wide', larm=(2.9, .8), rarm=(2.9, .8)), t)
        else:
            items += swim(XS[0] + 1.4, SZ + 1.0, DAD0, t, dict(mouth='flat', eyes='tired'))
        items += splash(XS[0] + 1.3, SZ + 1.0, t, tf + .25, 1.2)
    c = frame_cam([(XS[0] - 2.8, 0, 7.6), (XS[0] + 2.4, 0, SZ)], (-.12, .22, 1), fov=42, margin=1.08, height=8.6)
    ov = ovs(stamp_ov(t, capt(G, "didn't", d * .45), 'THE 2: UNSINKABLE', (90, 95, 110), y=300, size=72),
             stamp_ov(t, tf, 'DAD: SUNK', (40, 120, 220), y=460, size=80, rot=4))
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.25, shake=.25 * max(0, 1 - abs(t - tf - .3) / .25))

def s_nan(t, d, G):
    T0 = .5; f = flip(t, T0, .7, 2.0, turns=0)
    ts = T0 + .9
    y1 = sink(t, ts, 1.6)
    items = lake(t) + year_row('2026', (0, y1, 0, 0))
    items += swim(XS[0] + 1.4, SZ + 1.0, DAD0, t, dict(mouth='flat', eyes='tired'))
    tb = ts + .9
    if t < tb:
        a = (XS[1] - 1.5, 0, 7.6); b = (XS[1], top_of(SS), SZ)
        if f['ph'] == 'post': b = (XS[1], top_of(SS) + y1, SZ)
        items += jumper(NAN0, t, f if f['ph'] != 'post' else dict(f, y=0), a, b, pose_land=dict(mouth='smile', eyes='happy', larm=(.4, .3), rarm=(.4, .3)))
    else:
        f2 = flip(t, tb, .55, 1.6, turns=0)
        m = hop(T(0, 0, 0), (XS[1], top_of(SS) + y1, SZ), (XS[1] - .8, 0, 7.8), f2, c=2.6)
        items += character(M(m, Ry(.3)), NAN0, P_(mouth='smile', eyes='happy', larm=(.4, .3), rarm=(.4, .3)), t)
    items += splash(XS[1], SZ, t, ts + 1.3, .8, 6)
    c = frame_cam([(XS[1] - 2.4, 0, 7.8), (XS[1] + 1.8, 0, SZ)], (-.1, .22, 1), fov=42, margin=1.08, height=7.8)
    ov = ovs(stamp_ov(t, ts + .2, 'VERY POLITELY', (200, 80, 150), y=300, size=80))
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.25)

def s_curtsy(t, d, G):
    items = lake(t) + year_row('2026', (0, -9, 0, 0))
    bow = .5 + .5 * math.sin(min(1, t / .5) * math.pi - math.pi / 2)
    items += character(M(T(-1.0, 0, 7.8), Ry(.15)), NAN0, P_(mouth='smile', eyes='happy', lean=.35 * bow, lleg=-.25 * bow, larm=(.5, .9), rarm=(.5, .9)), t)
    tc = capt(G, 'ducks', d * .45)
    clap = t > tc
    items += cduck(1.6, 4.6, t, 1.0, yaw=-1.7, clap=clap) + cduck(3.2, 3.6, t, 1.0, yaw=-1.9, clap=clap) + cduck(4.6, 5.0, t, .85, yaw=-2.1, clap=clap)
    c = frame_cam([(-2.2, 0, 7.8), (5.0, 0, 4.0)], (0, .25, 1), fov=42, margin=1.02, height=5.6)
    ov = ovs((ui.label_tag('*polite applause*', bg=(255, 255, 255), size=56), 540, 330, 1.0, pop(t, tc)) if clap else None)
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.25)

def s_gd(t, d, G):
    items = lake(t) + year_row('2026', (0, -9, 0, 0), skip=(1,))
    tl = capt(G, 'liked', d * .5)
    sad = t > tl
    shake_h = .35 * math.sin(t * 9) * (1 if t < tl else 0)
    items += character(M(T(XS[3] - 1.6, 0, 7.2), Ry(.35)), GD, P_(mouth='sad' if sad else 'flat', eyes='tired' if sad else 'open', brows=None if sad else 'angry',
                       larm=(.5, -.75), rarm=(.5, -.75), hyaw=shake_h, hpitch=.1 if sad else 0), t)
    c = frame_cam([(XS[3] - 2.6, 0, 7.2), (XS[3] + 1.0, 0, SZ)], (-.15, .2, 1), fov=42, margin=1.08, height=5.8)
    ov = ovs(stamp_ov(t, .05, 'NOT THE 6', (230, 40, 40), y=290, size=96),
             (ui.label_tag('2026: best year ever', bg=(255, 240, 200), size=56), 540, 450, 1.0, pop(t, tl)) if sad else None)
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.3)

Q = 'Who does the 6?'
A_ = 'Me'
B_ = 'The dog'
def s_choice(t, d, G):
    items = lake(t) + year_row('2026', (0, -9, 0, 0), skip=(1,))
    items += character(bank(XS[3] - 2.6, 8.0, .3), ME, P_(mouth='smile', eyes='open'), t)
    items += pdog(bank(XS[3] + .6, 8.4, -.3), t, s=.9, sit=True, happy=True, walk=0)
    c = frame_cam([(XS[3] - 3.6, 0, 8.0), (XS[3] + 1.6, 0, SZ)], (0, .2, 1), fov=44, margin=1.05, height=7.5)
    return dict(items=items, cam=c, env=lenv(), ov=[C.choice_ov(t, d, Q, A_, B_, y=540)], cap_y=1760, vig=.35)

def s_a(t, d, G):
    T0 = .45; f = flip(t, T0, .6, 2.0, turns=0)
    ts = capt(G, 'sank', T0 + .9); tg = capt(G, 'gold', d * .7)
    y3 = sink(t, ts, .7)
    items = lake(t) + year_row('2026', (0, -9, 0, y3), skip=(1,))
    tb = ts + .35
    if t < tb:
        b = stone_top(3, y3 if f['ph'] == 'post' else 0)
        items += jumper(ME, t, f if f['ph'] != 'post' else dict(f, y=0), (XS[3] - 2.4, 0, 7.6), b, pose_land=dict(larm=(2.8, .4), rarm=(2.8, .4)))
    else:
        f2 = flip(t, tb, .5, 1.6, turns=0)
        m = hop(T(0, 0, 0), stone_top(3, y3), (XS[3] - 3.6, 0, 7.8), f2, c=2.4)
        items += character(M(m, Ry(.35)), ME, P_(mouth='shock' if t > tg else 'grin', eyes='wide' if t > tg else 'happy', larm=(1.0, .5), rarm=(1.0, .5)), t)
    items += splash(XS[3], SZ, t, ts + .5, .9, 7)
    if t > tg:
        k = min(1.0, (t - tg) / .9); gy = -NH * SS - .2 + (NH * SS + .2) * eout(k)
        items += numeral(M(T(XS[3], gy, SZ)), '7', GOLD, SS, e=.25) + sparkle(XS[3], gy + 1, SZ, t, 2.0, 8, k)
    c = frame_cam([(XS[3] - 3.2, 0, 7.8), (XS[3] + 1.8, 0, SZ)], (-.1, .22, 1), fov=42, margin=1.08, height=8.0)
    return dict(items=items, cam=c, env=lenv(), ov=[C.banner_ov(t, 'A', A_, y=240)], cap_y=CAPY, vig=.25, flash=.3 if 0 < t - tg < .1 else 0)

def s_a2(t, d, G):
    items = lake(t) + year_row('2026', (0, -9, 0, -9), skip=(1, 3))
    items += numeral(M(T(XS[3], 0, SZ)), '7', GOLD, SS, e=.25) + sparkle(XS[3], 1, SZ, t, 2.0, 8)
    items += cduck(XS[3], SZ, t, 1.0, yaw=-.5)[:0]
    dm = M(T(XS[3] - .1, top_of(SS) + .02, SZ), Ry(-.3), S(1.2)); y = hexc('f5cd30')
    items += [ball(M(dm, T(0, .45, 0), S(.9, .6, 1.2)), y, .1), ball(M(dm, T(0, 1.05, .55), S(.55)), y, .1), box(M(dm, T(0, 1.0, 1.05), S(.35, .14, .4)), hexc('f08a20'), 0, .05)]
    items += shades(M(dm, T(0, .6, 1.12), S(.55)))
    items += character(bank(XS[3] - 2.8, 7.8, .35), ME, P_(mouth='flat', eyes='tired', larm=(.2, .1), rarm=(.2, .1)), t)
    c = frame_cam([(XS[3] - 3.8, 0, 7.8), (XS[3] + 1.3, 0, SZ)], (-.1, .18, 1), fov=40, margin=1.05, height=5.6)
    ov = [C.banner_ov(t, 'A', A_, y=240)] + ovs(stamp_ov(t, .1, '2026 → 2027 DUCK', (230, 150, 20), y=420, size=74, rot=3))
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.25)

def mini7(mp): return numeral(M(mp, T(0, -.55, .35), Rx(-.15)), '7', GOLD, .3, e=.25)
def s_b(t, d, G):
    T0 = .55; f = flip(t, T0, .6, 2.0, turns=0)
    ts = T0 + .75; tw = capt(G, 'swam', d * .6)
    y3 = sink(t, ts, .8)
    items = lake(t) + year_row('2026', (0, -9, 0, y3), skip=(1,))
    items += character(bank(XS[3] - 3.4, 8.2, .35), ME, P_(mouth='grin' if t < tw else 'shock', eyes='happy' if t < tw else 'wide'), t)
    if t < tw:
        if f['ph'] == 'pre': dm = M(bank(XS[3] - 1.4, 8.0, -.2))
        else:
            b = stone_top(3, y3 if f['ph'] == 'post' else 0)
            dm = M(hop(T(0, 0, 0), (XS[3] - 1.4, 0, 8.0), b, f if f['ph'] != 'post' else dict(f, y=0), c=1.2), Ry(.2))
        items += pdog(dm, t, s=.85, sit=f['ph'] == 'post', happy=True, walk=0)
        gk = max(0.0, min(1.0, (t - ts - .9) / .6))
        if gk > 0: items += numeral(M(T(XS[3], -NH * SS + NH * SS * eout(gk), SZ)), '7', GOLD, SS, e=.25) + sparkle(XS[3], 1, SZ, t, 2.0, 6, gk)
    else:
        k = t - tw
        x = XS[3] + .2 - .5 * k; zz = SZ + .6 + 1.6 * k
        items += pdog(M(T(x, -.95 + .08 * math.sin(t * 7), zz), Ry(-.25)), t, (mini7,), s=.85, walk=1.0, happy=True)
        items += [cyl(M(T(x, .07, zz), S(2.2, .02, 1.4)), hexc('bfe0f8'), .3)]
    items += splash(XS[3], SZ, t, ts + .6, .9, 7)
    c = frame_cam([(XS[3] - 4.0, 0, 8.2), (XS[3] + 2.6, 0, SZ)], (-.05, .22, 1), fov=42, margin=1.08, height=7.0)
    return dict(items=items, cam=c, env=lenv(), ov=[C.banner_ov(t, 'B', B_, y=240)], cap_y=CAPY, vig=.25)

def s_rise(t, d, G):
    tr = .3; k = max(0.0, min(1.0, (t - tr) / 1.6)); gy = (-NH * SS - .3) * (1 - eout(k))
    items = lake(t) + year_row('2027', (gy,) * 4, GOLD, mirror=True, e=.25)
    items += sparkle(0, gy + 1.5, SZ, t, 6.0, 16, k) + splash(0, SZ, t, tr, 2.0, 14)
    items += swim(-6.8, 6.4, DAD0, t, dict(mouth='open', eyes='wide'), yaw=.4)
    tb = capt(G, 'backwards', d * .7)
    c = frame_cam([(-7.2, 0, SZ), (7.2, 0, SZ)], (0, .16, 1), fov=lerp(42, 40, t / d), margin=.97, height=4.5)
    ov = ovs(stamp_ov(t, tb, 'BACKWARDS', (230, 40, 40), y=330, size=110, rot=-5))
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.3, flash=.4 if 0 < t - tr - 1.5 < .1 else 0)

def s_end(t, d, G):
    items = lake(t) + year_row('2027', (0,) * 4, GOLD, mirror=True, e=.25)
    items += swim(-2.4, 6.0, DAD0, t, dict(mouth='flat', eyes='tired'), yaw=.3)
    items += cduck(-3.8, 6.2, t, .6)[:0]
    dm = M(T(-2.4, .7 + .12 * math.sin(t * 3), 6.2), Ry(.4), S(.7)); y = hexc('f5cd30')
    items += [ball(M(dm, T(0, .45, 0), S(.9, .6, 1.2)), y, .1), ball(M(dm, T(0, 1.05, .55), S(.55)), y, .1), box(M(dm, T(0, 1.0, 1.05), S(.35, .14, .4)), hexc('f08a20'), 0, .05)]
    items += character(bank(.4, 8.6, -.1), ME, P_(mouth='grin', eyes='open', larm=(.3, .2), rarm=(1.6, -.1)), t)
    items += character(bank(2.8, 8.8, -.3), GD, P_(mouth='flat', eyes='tired', larm=(.5, -.75), rarm=(.5, -.75)), t)
    items += character(bank(-6.6, 9.2, .35), NAN0, P_(mouth='smile', eyes='happy'), t)
    c = frame_cam([(-7.6, 0, 9.2), (6.6, 0, SZ)], (0, .3, 1), fov=lerp(44, 42, t / d), margin=1.02, height=5.6)
    ov = ovs(stamp_ov(t, capt(G, 'everybody', d * .3), 'TAKE 2', (40, 120, 220), y=300, size=110))
    return dict(items=items, cam=c, env=lenv(), ov=ov, cap_y=CAPY, vig=.3)

HOP_SFX = lambda t0, dur: [(t0, 'whoosh', .7), (t0 + dur, 'thud', .8)]
SHOTS = [
    dict(say="[up] The twenty twenty seven lake jump. [n] My whole family tried it.", fn=s_hook, music=1.0, sfx=lambda d, v: [(0.0, 'boom', .5), (.1, 'whoosh', .5)]),
    dict(say="[n] Dad jumped on the two. [flat] The two didn't sink. [punch] Dad did.", fn=s_dad, music=1.0,
         sfx=lambda d, v: HOP_SFX(.55, .7) + [(d * .74, 'whoosh', .6), (d * .8, 'boom', .5)]),
    dict(say="[n] Nan jumped on the zero. [n] It sank. Very politely.", fn=s_nan, music=1.0, sfx=lambda d, v: HOP_SFX(.5, .7) + [(1.4, 'riser', .3), (2.3, 'whoosh', .5)]),
    dict(say="[n] She curtsied. [flat] The ducks clapped.", fn=s_curtsy, music=1.0, sfx=lambda d, v: [(d * .5, 'cheer', .35), (d * .5, 'pop', .3)]),
    dict(say="[flat] Grandad won't do the six. [sad] He liked twenty twenty six.", fn=s_gd, music=.8, sfx=[(0.0, 'scratch', .45)]),
    dict(say="[q] Who does the six? A, me? B, the dog? [n] Three, two, one.", fn=s_choice, music=.7, pad=.25, sfx=[(0, 'pop', .5)]),
    dict(say="[hype] A! [n] I jumped. The six sank. [up] And up came a gold seven...", fn=s_a, music=1.15,
         sfx=lambda d, v: HOP_SFX(.45, .6) + [(d * .7, 'riser', .5), (d * .85, 'ding', .5)]),
    dict(say="[flat] With a duck on it.", fn=s_a2, music=1.0, sfx=[(0.0, 'scratch', .4)]),
    dict(say="[hype] B! [n] The dog sank the six. [flat] Then swam off with the seven.", fn=s_b, music=1.15,
         sfx=lambda d, v: HOP_SFX(.55, .6) + [(1.9, 'ding', .5), (d * .62, 'whoosh', .5)]),
    dict(say="[drama] Then twenty twenty seven rose out of the lake. [flat] Backwards.", fn=s_rise, music=1.15, sfx=lambda d, v: [(.3, 'riser', .6), (1.8, 'boom', .6), (d * .75, 'sad_trombone', .5)]),
    dict(say="[n] Right. [up] Everybody back in for...", fn=s_end, music=1.0, pad=.1, sfx=[(0.0, 'pop', .4)]),
]
