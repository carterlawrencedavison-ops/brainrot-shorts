"""Short 119 — Grandad does the Boom Clap confetti trend with a leaf blower and all the wrapping paper. YOU CHOOSE: unplug him or keep filming. ~30s loop. Manual batch 2026-12-20, original voice."""
import math, random, functools
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, SIS
from v21 import THEO, GRANDAD
from v17 import pop
from v104 import cat

OUTFILE = 'Short 119 - Grandad Did the Boom Clap Trend.mp4'
HOOK = 'GRANDAD DID THE BOOM CLAP TREND'
HOOK_BG = (200, 60, 120)
MUSIC = 'party'; BPM = 128; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1190; HANDHELD = True; GRADE = True
CAP_FIX = {'Two million': '2 million', 'two million': '2 million'}
HIGHLIGHT = ['boom', 'clap', 'grandad', 'tree', 'cat', 'blower', 'million']

PAPER = [hexc('d42a2a'), hexc('2e8b3a'), hexc('e0b020'), hexc('3a6ea5'), hexc('d06a9a'), WHITE]
GX, GZ = -2.0, 2.0

def confetti(t, t0, origin, n=60, spread=1.0, seed=1, power=1.0):
    if t < t0: return []
    k = t - t0
    out = []
    r = random.Random(seed)
    for i in range(n):
        vx, vy, vz = r.uniform(-1, 1) * 4 * spread, r.uniform(2, 7) * power, r.uniform(-1, 1) * 4 * spread
        x, y, z = origin[0] + vx * k * (1.0 if power < 1.5 else 1.6), origin[1] + vy * k - 4.0 * k * k, origin[2] + vz * k
        if y < 0.05: y = 0.05
        out.append(box(M(T(x, y, z), Rx(k * 7 + i), Rz(k * 5 + i * 0.7), S(0.6, 0.05, 0.45)), PAPER[i % len(PAPER)], 0.3, 0))
    return out

def blower(h, on=0.0):
    return [box(M(h, T(0, -0.5, 0.5), S(1.1, 1.1, 1.5)), hexc('e07a20'), 0.1, 0.12), cyl(M(h, T(0, -0.7, 2.2), Rx(math.pi / 2), S(0.55, 2.6, 0.55)), (0.25, 0.25, 0.28))]

def gd(t, p=None):
    q = dict(mouth='flat', eyes='open', larm=(1.3, 0.1), rarm=(1.3, 0.1), rprop=blower); q.update(p or {})
    return character(M(T(GX, 0, GZ), Ry(1.0)), GRANDAD, q, t)

def kids(t, clap=0.0, film=False):
    a = abs(math.sin(t * 6)) * clap
    if film:
        p = dict(mouth='grin', eyes='happy', rarm=(1.7, -0.2), rprop=phone_prop((0.9, 0.95, 1.0)))
    else:
        p = dict(mouth='open' if clap else 'grin', eyes='happy', larm=(1.6, 0.6 - 0.5 * a), rarm=(1.6, 0.6 - 0.5 * a))
    return character(M(T(3.0, 0, 2.6), Ry(-0.4)), SIS, p, t) + character(M(T(5.2, 0, 1.8), Ry(-0.6)), THEO, p, t)

def wide(t, d):
    return cam_lerp(((1.6, 8.4, 21.0), (1.0, 3.6, 1.0)), ((1.4, 8.2, 19.8), (1.0, 3.7, 1.0)), t / d, (54, 52))

def cap_time(G, word, default):
    caps = G['seg']['caps'] if G.get('seg') else []
    return next((c0 for c0, c1, c in caps if word in c.lower()), default)

def s1(t, d, G):
    sg = t / d
    tb = cap_time(G, 'confetti', d * 0.55)
    items = lounge(t) + kids(t, clap=1.0) + confetti(t, tb, (4.1, 5.0, 2.2), 50, 0.6, 1)
    ov = [(ui.label_tag('THE BOOM CLAP TREND', bg=(200, 60, 120), fg=(255, 255, 255), size=56), 540, 470)]
    return dict(items=items, cam=wide(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    tw = cap_time(G, 'blower', d * 0.55)
    items = lounge(t) + kids(t)
    if t > tw:
        items += gd(t)
        pile = random.Random(3)
        items += [box(M(T(GX + 1.6 + pile.uniform(-1, 1), 0.2 + 0.3 * (i % 3), GZ + 1.6 + pile.uniform(-1, 1)), Ry(i), S(1.2, 0.3, 0.9)), PAPER[i % 6], 0.1, 0.05) for i in range(12)]
    else:
        items += character(M(T(GX, 0, GZ), Ry(1.0)), GRANDAD, dict(mouth='grin', eyes='open', larm=(1.6, 0.5), rarm=(1.6, 0.5)), t)
    c = cam_lerp(((GX + 4.0, 7.0, GZ + 13.5), (GX + 0.8, 4.0, GZ)), ((GX + 3.6, 6.8, GZ + 12.5), (GX + 0.8, 4.1, GZ)), sg, (48, 46))
    ov = [(ui.label_tag('CONFETTI: 0', bg=(255, 255, 255), size=58), 540, 470)] if t < tw else [(ui.stamp('LEAF BLOWER', bg=(224, 122, 32), size=96), 540, 470, 1.0, pop(t, tw))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    tb = cap_time(G, 'boom', 0.0)
    tc = cap_time(G, 'clap', d * 0.55)
    items = lounge(t, tree=False) + gd(t, dict(mouth='grin', eyes='happy', lean=-0.2))
    items += confetti(t, tb, (GX + 1.6, 3.0, GZ + 1.6), 90, 1.4, 2, 2.0) + confetti(t, tc, (GX + 1.6, 3.0, GZ + 1.6), 90, 1.4, 5, 2.0)
    # the tree: knocked over and sliding away after the boom
    k = eout(min(1, max(0, (t - tb - 0.3) / 0.8)))
    tree = tree_pine(0, 0, 1.3, lights=True, t=t)
    m = M(T(-8 - 6 * k, 0, -6 - 2 * k), Rz(1.3 * k))
    items += [(it[0], m @ it[1]) + tuple(it[2:]) for it in tree]
    # the cat, after the clap
    kc = max(0, t - tc - 0.2)
    if kc < 1.5:
        items += cat(M(T(3.0 + 7 * kc, 0.2 + 6 * kc - 3 * kc * kc if kc > 0 else 0.2, -2.0), Rz(-kc * 5), S(0.6)), t, 'shock' if kc > 0 else 'happy')
    c = wide(t, d)
    lab = 'BOOM!' if t < tc else 'CLAP!'
    t0 = tb if t < tc else tc
    ov = [(ui.stamp(lab, bg=(200, 60, 120), size=130, rot=-6), 540, 470, 1.0, pop(t, t0))]
    if t > tc + 0.8: ov.append((ui.label_tag('THE TREE: GONE. THE CAT: GONE.', bg=(255, 255, 255), size=48), 540, 640))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.03 if (0 < t - tb < 0.4 or 0 < t - tc < 0.4) else 0.008)

def s4(t, d, G):
    items = lounge(t, tree=False) + gd(t, dict(mouth='grin', eyes='happy')) + kids(t, film=True)
    items += confetti(t, 0.0, (GX + 1.6, 3.0, GZ + 1.6), 60, 1.0, 9, 1.4)
    ov = [C.choice_ov(t, d, 'Grandad has a leaf blower. Do you...', 'Unplug him', 'Keep filming')]
    return dict(items=items, cam=wide(t, d), env=lounge_env(t), ov=ov, cap_y=1720)

def s5(t, d, G):
    sg = t / d
    second = sg > 0.4
    p = dict(mouth='flat' if not second else 'grin', eyes='open')
    if second: p.update(lprop=blower, larm=(1.3, 0.1))
    items = lounge(t, tree=False) + gd(t, p)
    items += [cyl(M(T(GX + 3.5, 0.1, GZ + 2.5), Ry(0.8), Rz(math.pi / 2), S(0.1, 3.0, 0.1)), (0.1, 0.1, 0.12))]
    c = cam_lerp(((GX + 4.0, 7.0, GZ + 13.5), (GX + 0.8, 4.0, GZ)), ((GX + 3.6, 6.8, GZ + 12.5), (GX + 0.8, 4.1, GZ)), sg, (48, 46))
    ov = [C.banner_ov(t, 'A', 'You unplugged it')]
    if second: ov.append((ui.stamp('HE HAS A SECOND ONE', bg=(200, 35, 45), size=80), 540, 620, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

@functools.lru_cache(maxsize=64)
def views_card(n):
    return ui.stamp(f'{n:,} VIEWS', bg=(20, 20, 30), fg=(255, 255, 255), size=80)

def s6(t, d, G):
    sg = t / d
    items = lounge(t, tree=False) + gd(t, dict(mouth='flat', eyes='open')) + kids(t, film=True)
    items += [box(M(T(random.Random(i).uniform(-8, 8), 0.06, random.Random(i + 50).uniform(-6, 8)), Ry(i), S(0.32, 0.03, 0.24)), PAPER[i % 6], 0.2, 0) for i in range(120)]
    n = int(2_000_000 * ease(min(1, sg / 0.5)))
    ov = [C.banner_ov(t, 'B', 'You kept filming'), (views_card(n // 1000 * 1000), 540, 620)]
    if sg > 0.65: ov.append((ui.label_tag("GRANDAD: NO IDEA WHAT HE DID", bg=(255, 255, 255), size=50), 540, 760))
    c = cam_lerp(((GX + 4.0, 7.0, GZ + 13.5), (GX + 0.8, 4.0, GZ)), ((GX + 3.6, 6.8, GZ + 12.5), (GX + 0.8, 4.1, GZ)), sg, (48, 46))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Everyone's doing the boom clap trend. [up] Confetti on every boom.", fn=s1, music=1.0, sfx=lambda d, v: [(d * 0.6, 'pop', 0.6)]),
    dict(say="[n] Grandad wants a go. [flat] We don't have confetti. [n] So he gets the leaf blower. And all the wrapping paper.", fn=s2),
    dict(say="[hype] Boom! [n] The tree's gone. [hype] Clap! [n] So is the cat.", fn=s3, music=1.2, pad=0.6,
         sfx=lambda d, v: [(0.05, 'boom', 0.9), (d * 0.5, 'boom', 0.8)]),
    dict(say="[q] Do you unplug him, or keep filming? [n] Three, two, one.", fn=s4, pad=0.6, sfx=[(0, 'pop', 0.5)]),
    dict(say="[n] A, you unplug it. [flat] He's got a second one.", fn=s5),
    dict(say="[n] B, you keep filming. [up] Two million views. [flat] Grandad still doesn't know what he did.", fn=s6, pad=0.4, music=1.0, sfx=lambda d, v: [(d * 0.3, 'cash', 0.6)]),
]
