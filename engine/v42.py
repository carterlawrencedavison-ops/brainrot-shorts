"""Short 42 — Wearing vs Styling: Grandad's Christmas jumper. ~30s trend loop, YOU CHOOSE; last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v21 import GRANDAD
from v3 import lounge, lounge_env, NAN, MUM, DAD
from v19 import SITC
from v19 import pop

OUTFILE = 'Short 42 - Wearing vs Styling Grandads Jumper.mp4'
HOOK = None
MUSIC = 'party'; BPM = 124; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 420; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['wearing', 'styling', 'shades.', 'chain.', 'hat.', 'boom.', 'done.', 'claps.', 'two.', 'chain', 'it?']

JUMPER = dict(GRANDAD, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), stripe=WHITE, tie=None, seed=421)
CHAIN = lambda hd: [box(M(hd, T(0, -1.05, 0.66), S(1.4, 0.18, 0.1)), (1.0, 0.82, 0.2), 0.4, 0.02),
                    ball(M(hd, T(0, -1.45, 0.72), S(0.42)), (1.0, 0.82, 0.2), 0.4)]
def styled(k=3):
    st = dict(JUMPER)
    if k >= 1: st['glasses'] = hexc('111111')
    if k >= 2: st['head_extra'] = CHAIN
    if k >= 3: st['hat'] = ('santa', hexc('d42a2a'))
    return st
STYLED = styled(3)

def garden_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=24)

def confetti(t, t0, center=(0, 6, 2), n=60, seed=1):
    if t < t0: return []
    rng = random.Random(seed); out = []
    dt = t - t0
    cols = [hexc(c) for c in ('ff4fa0', '3fb0ff', '4fd16a', 'ffb02e', 'ffe14a', 'a46bff')]
    for i in range(n):
        vx, vy, vz = rng.uniform(-4, 4), rng.uniform(3, 8), rng.uniform(-2, 3)
        x = center[0] + vx * dt; y = center[1] + vy * dt - 6 * dt * dt; z = center[2] + vz * dt
        if y < 0: continue
        out.append(box(M(T(x, y, z), Rx(dt * 7 + i), Rz(dt * 5 + i), S(0.3, 0.05, 0.2)), rng.choice(cols), 0.4, 0.0))
    return out

def pair(t, style_k=3, poseL=None, poseR=None):
    pl = dict(mouth='flat', eyes='open'); pl.update(poseL or {})
    pr = dict(mouth='grin', eyes='open', larm=(0.4, 0.4), rarm=(0.4, -0.4)); pr.update(poseR or {})
    return character(M(T(-2.4, 0, 2), Ry(0.2)), JUMPER, pl, t) + character(M(T(2.4, 0, 2), Ry(-0.2)), styled(style_k), pr, t)

def pair_cam(k=0.0):
    c = frame_cam([(-2.4, 0, 2), (2.4, 0, 2)], (0, 0.18, 1), fov=lerp(44, 41, k), margin=1.3)
    return c

def label(txt, x, col=(250, 250, 252), fg=(20, 20, 20)):
    return (ui.label_tag(txt, bg=col, fg=fg, size=50), x, 1500)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    k = 0 if sg < 0.45 else 3
    items = snowy_garden(t) + pair(t, k)
    ov = [label('WEARING', 300)]
    if sg > 0.45: ov.append(label('STYLING', 780, (255, 210, 60)))
    if sg > 0.45: ov.append((ui.stamp('VS', bg=(230, 40, 40), size=120), 540, 520, 1.0, pop(t, d * 0.45)))
    return dict(items=items + confetti(t, d * 0.45, (2.4, 6.5, 2)), cam=pair_cam(sg * 0.5), env=garden_env(t), ov=ov, cap_y=1200)

def solo_cam(x, k=0.0):
    return frame_cam([(x, 0, 2)], (0.12 * (1 if x > 0 else -1), 0.16, 1), fov=lerp(42, 39, k), margin=1.7)

def s_wear(t, d, G):
    sg = t / d
    items = snowy_garden(t) + character(M(T(-2.4, 0, 2), Ry(0.2)), JUMPER, dict(mouth='flat', eyes='open'), t)
    ov = [(ui.stamp('WEARING IT', bg=(60, 60, 70), size=96), 540, 330, 1.0, pop(t, 0.05))]
    if sg > 0.5: ov.append((ui.label_tag('EFFORT: 0%', bg=(250, 250, 252), fg=(20, 20, 20), size=64), 540, 1500))
    return dict(items=items, cam=solo_cam(-2.4, ease(sg)), env=garden_env(t), ov=ov)

def word_times(G, d, words):
    seg = G.get('seg') or {}
    out = []
    for w in words:
        hit = [c0 for c0, c1, c in seg.get('caps', []) if w in c.lower()]
        out.append(hit[0] if hit else None)
    defaults = [d * 0.3, d * 0.5, d * 0.7, d * 0.88]
    return [o if o is not None else defaults[i] for i, o in enumerate(out)]

def s_style(t, d, G):
    sg = t / d
    ts = word_times(G, d, ['shades', 'chain', 'hat', 'boom'])
    k = sum(1 for x in ts[:3] if t >= x)
    items = snowy_garden(t) + character(M(T(2.4, 0, 2), Ry(-0.2)), styled(k), dict(mouth='grin' if k else 'smile', eyes='open', larm=(0.4, 0.4), rarm=(0.4, -0.4),
                                                                                  lean=0.1 * k), t)
    for i, x in enumerate(ts):
        items += confetti(t, x, (2.4, 6.8, 2.5), 30, seed=i)
    ov = [(ui.stamp('STYLING IT', bg=(255, 79, 160), size=96), 540, 330, 1.0, pop(t, 0.05))]
    names = ['SHADES', 'GOLD CHAIN', 'SANTA HAT']
    for i in range(k):
        ov.append((ui.label_tag('+ ' + names[i], bg=(255, 210, 60), fg=(20, 20, 20), size=52), 540, 1420 + 80 * i, 1.0, pop(t, ts[i])))
    if t >= ts[3]: ov.append((ui.stamp('AURA +1000', bg=(60, 160, 90), size=90), 540, 470, 1.0, pop(t, ts[3])))
    fl = max([max(0, 1 - abs(t - x) / 0.08) for x in ts] + [0]) * 0.35
    return dict(items=items, cam=solo_cam(2.4, ease(sg)), env=garden_env(t), ov=ov, flash=fl, cap_y=1200)

def s_choice(t, d, G):
    items = snowy_garden(t) + pair(t, 3)
    ov = [C.choice_ov(t, d, 'Which Grandad walks into Christmas dinner?', 'Wearing it', 'Styling it', t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=pair_cam(0.3), env=garden_env(t), ov=ov, vig=0.4, cap_y=1720)

FAM = [(NAN, -4.2, 3.0, 0.5), (MUM, -1.6, 4.2, 0.2), (DAD, 4.4, 3.4, -0.5)]
def s_A(t, d, G):
    sg = t / d
    asleep = sg > 0.55
    items = lounge(t) + couch(0, -1.0, hexc('56607a'))
    items += character(M(T(0.6, 0.9, -0.6)), JUMPER, dict(SITC, jump=-0.05, mouth='open' if asleep else 'smile', eyes='closed' if asleep else 'open',
                       hroll=0.35 if asleep else 0, larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)
    items += character(M(T(-3.2, 0, 2.2), Ry(0.6)), NAN, dict(mouth='smile', eyes='happy', larm=(1.2, 0.2)), t)
    c = frame_cam([(0.6, 0, -0.6), (-3.2, 0, 2.2)], (0.2, 0.25, 1), fov=42, margin=1.3)
    ov = [C.banner_ov(t, 'A', 'Wearing it')]
    if asleep: ov.append((ui.label_tag('ASLEEP BY 2PM', bg=(20, 20, 30), fg=(255, 210, 60), size=58), 540, 1500))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s_B(t, d, G):
    sg = t / d
    walk = min(1, sg / 0.4)
    items = lounge(t)
    for st, x, z, yaw in FAM:
        items += character(M(T(x, 0, z), Ry(yaw)), st, dict(mouth='grin', eyes='happy', larm=(2.6, 0.4), rarm=(2.6, -0.4),
                           jump=0.25 * abs(math.sin(t * 6 + x)) if sg > 0.4 else 0), t)
    gx = lerp(9, 1.2, ease(walk))
    items += character(M(T(gx, 0, 5.6), Ry(-math.pi / 2 * (1 - walk))), STYLED, dict(walk=t * 2.5 if walk < 1 else 0, mouth='grin', eyes='open', lean=0.1), t)
    items += confetti(t, d * 0.4, (1.2, 7, 5.6), 50, seed=9)
    c = frame_cam([(-4.2, 0, 3.0), (4.4, 0, 3.4), (1.2, 0, 5.6)], (0.05, 0.22, 1), fov=46, margin=1.1)
    ov = [C.banner_ov(t, 'B', 'Styling it')]
    if sg > 0.65: ov.append((ui.label_tag('NAN WANTS THE CHAIN', bg=(20, 20, 30), fg=(255, 210, 60), size=58), 540, 1500))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s_loop(t, d, G):
    sg = t / d
    k = 0 if sg < 0.6 else 3
    items = snowy_garden(t) + pair(t, k)
    ov = [(ui.label_tag('NEXT CHRISTMAS', bg=(20, 20, 30), fg=(255, 210, 60), size=58), 540, 470)]
    return dict(items=items, cam=pair_cam(0.5 * (1 - sg)), env=garden_env(t), ov=ov)

SHOTS = [
    dict(say="[up] Wearing a Christmas jumper, [drama] versus styling it.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(d * 0.45, 'boom', 0.7)]),
    dict(say="[n] Wearing it. [flat] Grandad. Jumper. Done. [n] Zero effort.", fn=s_wear, music=0.6),
    dict(say="[n] Styling it. [hype] Shades. [hype] Gold chain. [hype] Santa hat. [drama] Boom.", fn=s_style, music=1.2,
         sfx=lambda d, v: [(d * f, 'pop', 0.6) for f in (0.3, 0.5, 0.7)] + [(d * 0.88, 'boom', 0.8)]),
    dict(say="[q] Which Grandad walks into Christmas dinner? [n] A, wearing. B, styling. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [flat] Nan says he looks lovely. [n] He's asleep by two.", fn=s_A, music=0.7,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.55, 'sad_trombone', 0.4)]),
    dict(say="[n] If you picked B, [hype] the whole family stands up and claps. [flat] Nan asks to borrow the chain.", fn=s_B, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'cheer', 0.7)]),
    dict(say="[n] Next Christmas. [n] Same jumper. [q] So, which is it?", fn=s_loop, music=1.0, pad=0.0),
]
