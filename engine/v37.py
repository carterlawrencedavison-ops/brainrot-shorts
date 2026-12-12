"""Short 37 — Trap Door Roulette... but it's my family at Christmas. ~32s, loops: 'pick a number' at both ends."""
import math, random, functools
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, NAN, MUM, DAD
from v21 import GARY, GRANDAD, THEO
from v19 import pop

OUTFILE = 'Short 37 - Trap Door Roulette Family.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 370; HANDHELD = True; GRADE = True
CAP_FIX = {'One to six': '1 to 6', 'one to six': '1 to 6', 'Number three': 'Number 3', 'Number six': 'Number 6', 'Number two': 'Number 2',
           'Number four': 'Number 4', 'Number five': 'Number 5', 'number one': 'number 1'}
HIGHLIGHT = ['number', 'gone.', 'gone,', 'remote', 'lever', 'nan.', 'nan', 'again.', 'quick.', 'asleep.']

# 7-segment digits for the trap doors and chest bibs
SEG = {0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg'}
def digit(m, n, col=(1, 1, 1), e=0.6):
    L = {'a': (0, 1, 0.8, 0.16), 'g': (0, 0, 0.8, 0.16), 'd': (0, -1, 0.8, 0.16), 'f': (-0.42, 0.5, 0.16, 0.9), 'b': (0.42, 0.5, 0.16, 0.9),
         'e': (-0.42, -0.5, 0.16, 0.9), 'c': (0.42, -0.5, 0.16, 0.9)}
    return [box(M(m, T(L[s][0], L[s][1], 0), S(L[s][2], L[s][3], 0.04)), col, e, 0) for s in SEG[n]]

CAST = [(1, 'NAN', NAN), (2, 'DAD', DAD), (3, 'UNCLE GARY', GARY), (4, 'MUM', MUM), (5, 'THEO', THEO), (6, 'GRANDAD', GRANDAD)]
POS = {1: (-2.2, -4.5), 2: (2.2, -4.5), 3: (-2.2, 0.0), 4: (2.2, 0.0), 5: (-2.2, 4.5), 6: (2.2, 4.5)}
STAGE_Y = 4.0
ORDER = [3, 6, 2, 4, 5]          # elimination order; Nan (1) wins

def stage(t, open_doors=(), door_k=None):
    door_k = door_k or {}
    beam = (0.16, 0.16, 0.2)
    out = [box(M(T(0, 0.6, 0), S(10.4, 1.2, 15.4)), hexc('6b3a1a'), 0, 0.05),                       # gravy tank
           box(M(T(0, 1.15, 0), S(9.8, 0.1, 14.8)), (0.45, 0.24, 0.1), 0.05, 0.02)]                  # gravy
    for x in (-4.4, 0.0, 4.4):
        out.append(box(M(T(x, STAGE_Y - 0.25, 0), S(0.4, 0.5, 13.9)), beam))
    for z in (-6.75, -2.25, 2.25, 6.75):
        out.append(box(M(T(0, STAGE_Y - 0.25, z), S(9.2, 0.5, 0.4)), beam))
    for x in (-4.4, 4.4):
        for z in (-6.75, 6.75):
            out.append(box(M(T(x, STAGE_Y / 2, z), S(0.4, STAGE_Y, 0.4)), beam))
    for n, (x, z) in POS.items():
        k = door_k.get(n, 1.0 if n in open_doors else 0.0)
        hinge = M(T(x - 2.0, STAGE_Y - 0.05, z), Rz(-k * 1.5), T(2.0, 0, 0))
        out.append(box(M(hinge, S(4.0, 0.12, 4.1)), (0.75, 0.12, 0.15) if k < 0.05 else (0.35, 0.1, 0.1), 0.15, 0.05))
        out += digit(M(hinge, T(0, 0.08, 1.2), Rx(-math.pi / 2), S(0.7)), n, (1, 1, 1), 0.8)
    # big lever on the side
    out += [box(M(T(7.6, 1.5, -2.5), S(0.8, 3.0, 0.8)), (0.3, 0.3, 0.32)), box(M(T(7.6, 3.2, -2.5), Rz(0.5), S(0.2, 2.0, 0.2)), (0.6, 0.6, 0.62)),
            ball(M(T(8.1, 4.1, -2.5), S(0.55)), (0.9, 0.1, 0.1), 0.2)]
    return out

def person(t, n, mood='open', fall=None, pose=None):
    x, z = POS[n]
    st = dict(CAST[n - 1][2])
    y = STAGE_Y
    if fall is not None:
        y = STAGE_Y - 3.4 * min(1, fall * fall * 1.8)
    p = dict(mouth='flat', eyes=mood)
    if fall is not None and fall > 0:
        p.update(mouth='shock', eyes='wide', larm=(2.9, 0.4), rarm=(2.9, -0.4))
    p.update(pose or {})
    out = character(M(T(x, y, z), Ry(0.0)), st, p, t)
    if fall is None or fall < 0.3:
        out += [box(M(T(x, y + 3.0 * st.get('scale', 1.0), z + 0.56), S(0.9, 1.2, 0.04)), WHITE, 0.1, 0.05)]
        out += digit(M(T(x, y + 3.0 * st.get('scale', 1.0), z + 0.6), S(0.45)), n, (0.1, 0.1, 0.15), 0)
    return out

def splashes(t, n, t0):
    if t < t0: return []
    x, z = POS[n]
    rng = random.Random(n)
    k = (t - t0)
    out = []
    for i in range(12):
        a = rng.uniform(0, 2 * math.pi); v = rng.uniform(2, 4)
        y = 1.2 + v * k - 9 * k * k
        if y > 1.0:
            out.append(ball(M(T(x + math.cos(a) * v * k * 0.6, y, z + math.sin(a) * v * k * 0.6), S(0.35)), (0.45, 0.24, 0.1)))
    return out

@functools.lru_cache(maxsize=64)
def board(out_mask):
    from PIL import Image, ImageDraw
    w, h = 1000, 170
    img = ui.rounded(w, h, 30, (20, 20, 30, 235), (255, 210, 60, 255), 5)
    d = ImageDraw.Draw(img)
    for i in range(6):
        cx = 90 + i * 164
        gone = bool(out_mask >> i & 1)
        d.rounded_rectangle((cx - 66, 22, cx + 66, 148), 24, fill=(80, 30, 35) if gone else (200, 35, 45))
        d.text((cx, 72), str(i + 1), font=ui.font(70), fill=(140, 140, 140) if gone else (255, 255, 255), anchor='mm')
        d.text((cx, 128), CAST[i][1].split()[-1][:7], font=ui.font(24), fill=(200, 200, 200), anchor='mm')
        if gone:
            d.line((cx - 50, 36, cx + 50, 136), fill=(255, 255, 255), width=10); d.line((cx + 50, 36, cx - 50, 136), fill=(255, 255, 255), width=10)
    return ui.drop_shadow(img)

def mask_of(gone):
    m = 0
    for n in gone: m |= 1 << (n - 1)
    return m

def wide_cam():
    return dict(eye=(0, 21.0, 21.0), target=(0, 3.4, 0.0), fov=46)

def scene(t, gone, falling=None, fall_k=0.0, t_fall=0.0, moods=None, poses=None):
    moods = moods or {}; poses = poses or {}
    items = lounge(t, tree=False, fire=True) + stage(t, open_doors=tuple(gone), door_k={falling: min(1, fall_k * 4)} if falling else {})
    for n in range(1, 7):
        if n in gone: continue
        if n == falling:
            items += person(t, n, fall=fall_k)
            items += splashes(fall_k * 1.0, n, 0.55)
        else:
            items += person(t, n, moods.get(n, 'open'), pose=poses.get(n))
    return items

def round_shot(n_out, gone_before, pose_before=None, label=None, cam_close=False):
    def fn(t, d, G):
        sg = t / d
        t_drop = 0.42
        fk = max(0, (sg - t_drop) / 0.35)
        moods = {k: 'wide' for k in range(1, 7)}
        items = scene(t, gone_before, falling=n_out if sg > t_drop else None, fall_k=fk,
                      moods=moods, poses={n_out: pose_before} if pose_before and sg <= t_drop else None)
        if sg <= t_drop:
            items += person(t, n_out, 'open', pose=pose_before) if False else []
        x, z = POS[n_out]
        c = frame_cam([(x, STAGE_Y, z)], (0.15, 0.35, 1), fov=40, margin=1.9, height=6) if cam_close and sg < t_drop + 0.05 else wide_cam()
        gone_now = gone_before + ((n_out,) if sg > t_drop + 0.2 else ())
        ov = [(board(mask_of(gone_now)), 540, 300)]
        if sg > t_drop + 0.2:
            ov.append((ui.stamp(f'#{n_out} {CAST[n_out - 1][1]}: GONE', bg=(200, 35, 45), size=74), 540, 520, 1.0, pop(t, d * (t_drop + 0.2))))
        if label and sg <= t_drop:
            ov.append((ui.label_tag(label, bg=(250, 250, 252), fg=(20, 20, 20), size=54), 540, 520))
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.03 if t_drop + 0.25 < sg < t_drop + 0.35 else 0)
    return fn

def s_pick(t, d, G):
    items = scene(t, ())
    ov = [(board(0), 540, 300), (ui.stamp('PICK A NUMBER 1-6', bg=(255, 210, 60), fg=(20, 20, 30), size=96), 540, 560, 1.0, 1 + 0.06 * math.sin(t * 8))]
    return dict(items=items, cam=wide_cam(), env=lounge_env(t), ov=ov, locked=True)

def s_rules(t, d, G):
    sg = t / d
    items = scene(t, ())
    remote = [box(M(T(0, 7.6 + 0.2 * math.sin(t * 3), 6.5), Ry(t), S(0.6, 0.25, 1.8)), (0.1, 0.1, 0.12), 0.1, 0.1),
              ball(M(T(0, 7.75 + 0.2 * math.sin(t * 3), 6.5 - 0.5), S(0.2)), (0.9, 0.1, 0.1), 1.0)]
    items += remote
    c = cam_lerp(((0, 21.0, 21.0), (0, 3.4, 0.0)), ((0, 16, 18.5), (0, 5.0, 3.0)), ease(sg), (46, 44))
    ov = [(board(0), 540, 300)]
    if sg > 0.5: ov.append((ui.label_tag('PRIZE: THE TV REMOTE', bg=(60, 160, 90), fg=(255, 255, 255), size=60), 540, 500))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s_final(t, d, G):
    sg = t / d
    gone = (3, 6, 2, 4, 5)
    lever = sg > 0.45
    items = lounge(t, tree=False) + stage(t, open_doors=gone)
    items += person(t, 1, 'happy', pose=dict(mouth='grin', larm=(2.8, 0.3), rarm=(2.8, -0.3)) if not lever else dict(mouth='grin', rarm=(1.6, -0.9), eyes='happy'))
    if lever:
        items += [box(M(T(-2.2 + 1.1, STAGE_Y + 3.1, -4.5 + 0.9), Rz(-0.6), S(0.2, 1.4, 0.2)), (0.6, 0.6, 0.62)), ball(M(T(-2.2 + 1.6, STAGE_Y + 3.6, -3.6), S(0.35)), (0.9, 0.1, 0.1), 0.3)]
    c = frame_cam([(-2.2, STAGE_Y, -4.5)], (0.15, 0.3, 1), fov=40, margin=1.8, height=6)
    ov = [(board(mask_of(gone)), 540, 300)]
    if lever: ov.append((ui.stamp('NAN HAD THE LEVER', bg=(200, 35, 45), size=86), 540, 540, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s_loop(t, d, G):
    items = scene(t, ())
    ov = [(board(0), 540, 300), (ui.label_tag('DID YOUR NUMBER SURVIVE?', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 560)]
    return dict(items=items, cam=wide_cam(), env=lounge_env(t), ov=ov, locked=True)

SHOTS = [
    dict(say="[drama] Pick a number. One to six. [fast] Quick.", fn=s_pick, music=0.9, sfx=lambda d, v: [(0.0, 'boom', 0.6)]),
    dict(say="[n] Six of my family. Six trap doors. [up] Last one standing gets the TV remote on Christmas Day.", fn=s_rules, music=0.8),
    dict(say="[n] Number three, Uncle Gary. [hype] Gone. Mid-joke.", fn=round_shot(3, (), dict(mouth='grin', talk=0.8, rarm=(1.6, -0.5))), music=1.0,
         sfx=lambda d, v: [(d * 0.42, 'whoosh', 0.6), (d * 0.62, 'boom', 0.8)]),
    dict(say="[n] Number six, Grandad. [flat] He was asleep. He still doesn't know.", fn=round_shot(6, (3,), dict(eyes='closed', mouth='flat', hpitch=0.4)), music=1.0,
         sfx=lambda d, v: [(d * 0.42, 'whoosh', 0.6), (d * 0.62, 'boom', 0.8)]),
    dict(say="[n] Number two, Dad, tried to bribe his way out. [hype] Gone.", fn=round_shot(2, (3, 6), dict(mouth='grin', rarm=(1.6, -0.2), rprop=lambda h: [box(M(h, T(0, -0.3, 0.5), S(0.8, 0.45, 0.06)), (0.6, 0.85, 0.6), 0.2)])),
         music=1.0, sfx=lambda d, v: [(d * 0.42, 'whoosh', 0.6), (d * 0.62, 'boom', 0.8)]),
    dict(say="[n] Number four, Mum. [hype] Gone.", fn=round_shot(4, (3, 6, 2)), music=1.1,
         sfx=lambda d, v: [(d * 0.42, 'whoosh', 0.6), (d * 0.62, 'boom', 0.8)]),
    dict(say="[n] Number five, Theo. [drama] Gone.", fn=round_shot(5, (3, 6, 2, 4)), music=1.1,
         sfx=lambda d, v: [(d * 0.42, 'whoosh', 0.6), (d * 0.62, 'boom', 0.8)]),
    dict(say="[n] Which leaves number one, Nan. [up] Then we noticed. [drama] Nan was holding the lever the whole time.", fn=s_final, music=0.8,
         sfx=lambda d, v: [(d * 0.45, 'boom', 0.9)]),
    dict(say="[q] Did your number survive? [n] Go again.", fn=s_loop, music=0.9, pad=0.0),
]
