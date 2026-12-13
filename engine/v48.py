"""Short 48 — 'He looks like a thumb': big brother's haircut for the Christmas photo. ~28s trend loop, YOU CHOOSE; last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v21 import GRANDAD
from v3 import lounge, lounge_env, NAN, MUM, DAD, dog
from v19 import pop

OUTFILE = 'Short 48 - He Looks Like A Thumb.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 480; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['thumb.', 'thumbs.', 'haircut', 'fire.', 'flash.', 'forever.', 'was.', 'a,', 'b,', 'photo.', 'lovely.']

NAIL = (0.98, 0.82, 0.80)
def thumb_head(skin):
    def f(hd):
        return [box(M(hd, T(0, 1.55, 0), S(1.2, 1.3, 1.2)), skin, 0, 0.45),
                box(M(hd, T(0, 1.75, 0.6), S(0.82, 0.8, 0.05)), NAIL, 0.05, 0.15),
                box(M(hd, T(0, 1.32, 0.62), S(0.7, 0.05, 0.03)), tuple(c * 0.8 for c in skin), 0, 0.0)]
    return f

def thumbify(st):
    s2 = dict(st); s2['hair'] = None; s2['hat'] = None; s2['head_extra'] = thumb_head(st.get('skin', SKIN)); return s2

BRO = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('5c3317'), 'spiky'), seed=481)
BRO_T = thumbify(BRO)
BRO_HAT = dict(BRO_T, hat=('santa', hexc('d42a2a')), head_extra=None)
DAD_T = thumbify(DAD); GRAN_T = thumbify(GRANDAD)

SPOTS = dict(nan=(-2.4, -0.6), bro=(0.0, -0.4), grandad=(2.4, -0.6), mum=(-1.2, -3.2), dad=(1.2, -3.2))

def tripod(x, z):
    out = [box(M(T(x, 4.2, z), S(1.4, 0.9, 0.8)), (0.12, 0.12, 0.14)), cyl(M(T(x, 4.2, z - 0.5), Rx(math.pi / 2), S(0.45, 0.4, 0.45)), (0.25, 0.25, 0.3))]
    for a in (0, 2.1, 4.2):
        out.append(box(M(T(x + 0.6 * math.sin(a), 1.9, z + 0.6 * math.cos(a)), Rx(0.18 * math.cos(a)), Rz(-0.18 * math.sin(a)), S(0.12, 3.8, 0.12)), (0.2, 0.2, 0.22)))
    return out

def family(t, bro=BRO_T, who=('mum', 'dad', 'nan', 'bro'), poses=None, dad_st=DAD, gran_st=GRANDAD):
    poses = poses or {}
    sts = dict(mum=MUM, nan=NAN, bro=bro, dad=dad_st, grandad=gran_st)
    out = []
    for k in who:
        x, z = SPOTS[k]
        p = dict(mouth='smile', eyes='open'); p.update(poses.get(k, {}))
        out += character(M(T(x, 0, z), Ry(-0.08 * x / 4)), sts[k], p, t)
    return out

def photo_cam(k=0.0, pts=None):
    pts = [(-2.4, 0, -1.5), (2.4, 0, -1.5)]
    return frame_cam(pts, (0, 0.3, 1), fov=lerp(46, 42, k), margin=1.25, height=7.0)

def bro_cam(k=0.0, fov=(40, 34)):
    x, z = SPOTS['bro']
    return frame_cam([(x, 0, z)], (0.1, 0.12, 1), fov=lerp(fov[0], fov[1], k), margin=1.55, height=6.4)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = lounge(t) + family(t, BRO_HAT, poses=dict(bro=dict(mouth='grin', eyes='happy', larm=(0.5, 0.6), rarm=(0.5, -0.6))))
    ov = [(ui.stamp('FRESH TRIM', bg=(30, 120, 70), size=96), 540, 400, 1.0, pop(t, 0.1))]
    if sg > 0.5: ov.append((ui.label_tag('FOR THE CHRISTMAS PHOTO', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 530))
    return dict(items=items, cam=photo_cam(ease(sg)), env=lounge_env(t), ov=ov, flash=max(0, 1 - sg / 0.08) * 0.4, cap_y=1600)

def s_reveal(t, d, G):
    sg = t / d
    off = sg > 0.12
    st = BRO_T if off else BRO_HAT
    items = lounge(t) + family(t, st, who=('bro',), poses=dict(bro=dict(mouth='grin', eyes='happy', rarm=(2.6, -0.2) if not off else (0.4, -0.3))))
    if off:
        k = min(1, (sg - 0.12) * 4)
        hx, hz = SPOTS['bro']
        items += [box(M(T(hx + 2.5 * k, 7.0 + 1.5 * k - 6 * k * k, hz + 1), Rz(k * 3), S(1.2, 0.6, 1.2)), hexc('d42a2a')), ball(M(T(hx + 2.5 * k, 7.0 + 1.5 * k - 6 * k * k + 0.5, hz + 1), S(0.4)), WHITE)]
    ov = []
    if sg > 0.35: ov.append((ui.stamp('HE LOOKS LIKE A THUMB', bg=(230, 40, 40), size=72), 540, 1400, 1.0, pop(t, d * 0.35)))
    return dict(items=items, cam=bro_cam(ease(sg)), env=lounge_env(t), ov=ov, shake=0.02 if 0.35 < sg < 0.45 else 0, cap_y=1620)

def s_nan(t, d, G):
    sg = t / d
    items = lounge(t) + family(t, BRO_T, who=('nan', 'bro'), poses=dict(nan=dict(mouth='open' if sg < 0.45 else 'flat', eyes='happy' if sg < 0.45 else 'open', talk=0.6, hyaw=0.4),
                                                                      bro=dict(mouth='smile', eyes='open')))
    c = frame_cam([(SPOTS['nan'][0], 0, SPOTS['nan'][1]), (SPOTS['bro'][0], 0, SPOTS['bro'][1])], (-0.15, 0.15, 1), fov=40, margin=1.3, height=6.2)
    ov = [(ui.label_tag('NAN', bg=(250, 250, 252), size=56), 540, 330)]
    if sg < 0.45: ov.append((ui.stamp('"LOVELY"', bg=(30, 120, 70), size=96), 540, 470, 1.0, pop(t, 0.1)))
    else: ov.append((ui.stamp('"WHO ARE YOU?"', bg=(230, 40, 40), size=90, rot=5), 540, 470, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_choice(t, d, G):
    items = lounge(t) + family(t, BRO_T, who=('bro',), poses=dict(bro=dict(mouth='smile', eyes='open', larm=(0.6, 0.5))))
    ov = [C.choice_ov(t, d, 'What do you tell him?', "It's fire", 'Put the Santa hat back on', t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=bro_cam(0.0, (44, 44)), env=lounge_env(t), ov=ov, vig=0.4, cap_y=1720)

def s_A(t, d, G):
    sg = t / d
    n = 0 if sg < 0.35 else (1 if sg < 0.55 else 2)
    dad_st = DAD_T if n >= 1 else DAD
    gran_st = GRAN_T if n >= 2 else GRANDAD
    up = sg > 0.72
    pose = dict(mouth='grin', eyes='happy', rarm=(2.9, -0.2)) if up else dict(mouth='grin', eyes='happy')
    who = ('mum', 'dad', 'nan', 'bro', 'grandad')
    items = lounge(t) + family(t, BRO_T, who=who, dad_st=dad_st, gran_st=gran_st, poses={k: dict(pose) for k in who})
    c = photo_cam(0.0)
    ov = [C.banner_ov(t, 'A', "It's fire")]
    if n >= 1: ov.append((ui.label_tag('DAD WANTS ONE', bg=(250, 250, 252), size=54), 540, 520))
    if n >= 2: ov.append((ui.label_tag('AND GRANDAD', bg=(250, 250, 252), size=54), 540, 610))
    if up: ov.append((ui.stamp('A FAMILY OF THUMBS', bg=(230, 40, 40), size=80), 540, 1420, 1.0, pop(t, d * 0.72)))
    fl = max(0, 1 - abs(sg - 0.74) / 0.04) * 0.8
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=fl, cap_y=1640)

def s_B(t, d, G):
    sg = t / d
    flash_t = 0.55
    off = sg > flash_t
    items = lounge(t) + family(t, BRO_T if off else BRO_HAT, poses=dict(bro=dict(mouth='grin' if not off else 'shock', eyes='happy' if not off else 'wide')))
    if off:
        k = min(1, (sg - flash_t) * 3)
        hx, hz = SPOTS['bro']
        items += [box(M(T(hx - 3 * k, 7.0 + 2 * k, hz + 1), Rz(-k * 4), S(1.2, 0.6, 1.2)), hexc('d42a2a')), ball(M(T(hx - 3 * k, 7.5 + 2 * k, hz + 1), S(0.4)), WHITE)]
    c = photo_cam(0.0)
    ov = [C.banner_ov(t, 'B', 'Santa hat back on')]
    if sg > 0.25 and not off: ov.append((ui.label_tag('SAY CHEESE', bg=(250, 250, 252), size=56), 540, 520))
    if off: ov.append((ui.stamp('THUMB FOREVER', bg=(230, 40, 40), size=90), 540, 1420, 1.0, pop(t, d * (flash_t + 0.05))))
    fl = max(0, 1 - abs(sg - flash_t) / 0.04) * 1.0
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=fl, cap_y=1640)

def s_loop(t, d, G):
    sg = t / d
    items = lounge(t) + family(t, BRO_T, poses=dict(mum=dict(mouth='flat', eyes='tired'), bro=dict(mouth='grin', eyes='happy')))
    ov = [(ui.label_tag('NEXT YEAR: REDO', bg=(20, 20, 30), fg=(255, 210, 60), size=58), 540, 400)]
    return dict(items=items, cam=photo_cam(1 - ease(sg)), env=lounge_env(t), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[up] My brother got a haircut for the Christmas photo.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(0.1, 'boom', 0.6)]),
    dict(say="[drama] He looks like a thumb.", fn=s_reveal, music=0.6, pad=0.5,
         sfx=lambda d, v: [(d * 0.12, 'whoosh', 0.5), (d * 0.35, 'scratch', 0.8)]),
    dict(say="[n] Nan said lovely. [flat] Then asked who he was.", fn=s_nan, music=0.8,
         sfx=lambda d, v: [(d * 0.45, 'ding', 0.5)]),
    dict(say="[q] What do you tell him? [n] A, it's fire. B, put the Santa hat back on. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [up] he believes you. [n] Now Dad wants one. [n] And Grandad. [flat] It's a family of thumbs.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.35, 'pop', 0.5), (d * 0.55, 'pop', 0.5), (d * 0.74, 'snap', 0.8), (d * 0.76, 'cheer', 0.5)]),
    dict(say="[n] If you picked B, the hat stays on. [flat] Until the flash. [drama] Thumb forever.", fn=s_B, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.55, 'snap', 0.9), (d * 0.6, 'whoosh', 0.6)]),
    dict(say="[n] Mum says we're redoing it next year. [flat] So he's booked another haircut for the Christmas photo.", fn=s_loop, music=1.0, pad=0.0),
]
