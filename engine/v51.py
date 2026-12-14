"""Short 51 — 'Genie, you have 4 wishes' (glow-up trend): Grandad pulls a Christmas cracker and a genie comes out. 1970 hair, unlimited roast potatoes, YOU CHOOSE wish three, wish four = another cracker. ~30s trend loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v21 import GRANDAD
from v3 import lounge, lounge_env, NAN
from v19 import pop
from v8 import chair

OUTFILE = 'Short 51 - Grandad Genie Four Wishes.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 510; HANDHELD = True; GRADE = True
CAP_FIX = {'nineteen seventy': '1970'}
HIGHLIGHT = ['genie', 'wish', 'four', 'cracker.', 'door.', 'potatoes.', 'coming.', 'a,', 'b,', 'sleep.', 'hand.', 'case.']

GENIE = dict(skin=hexc('4a8ff0'), shirt=hexc('e0a030'), sleeve=hexc('4a8ff0'), pants=hexc('7a4fd0'), shoes=hexc('e0a030'), hair=(hexc('111111'), 'bun'), seed=511)
AFRO = dict(GRANDAD, hair=None, head_extra=lambda hd: [ball(M(hd, T(0, 2.05, -0.8), S(3.6, 2.3, 3.0)), hexc('5c3317'), 0.0)], seed=512)
GX, GZ = -1.6, 0.8      # grandad
JX, JZ = 1.8, 0.2       # genie

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def cracker_hand(h):
    return [cyl(M(h, T(0, 0, 0.6), Rz(math.pi / 2), S(0.45, 1.6, 0.45)), hexc('d42a2a'), 0.1), box(M(h, T(0, 0, 0.6), S(0.5, 0.5, 0.5)), hexc('e0c040'), 0.2)]

def remote_hand(h):
    return [box(M(h, T(0, 0, 0.5), S(0.4, 0.2, 1.2)), (0.12, 0.12, 0.14)), box(M(h, T(0, 0.12, 0.7), S(0.12, 0.05, 0.12)), (0.9, 0.2, 0.2), 0.6)]

def genie(t, rise=1.0, pose=None):
    y = -3.5 + 3.5 * rise + 0.25 * math.sin(t * 2.5)
    p = dict(mouth='grin', eyes='happy', larm=(0.5, 0.3), rarm=(0.5, -0.3), lleg=0.0, rleg=0.0); p.update(pose or {})
    out = character(M(T(JX, y, JZ), Ry(-0.5)), GENIE, p, t)
    for i in range(6):
        a = t * 2 + i
        out.append(ball(M(T(JX + 0.6 * math.sin(a), y + 0.3 + 0.35 * i * 0.3, JZ + 0.6 * math.cos(a)), S(1.6 - 0.15 * i)), (0.55, 0.75, 1.0), 0.4))
    return out

def two_cam(k=0.0, h=8.0):
    h = max(h, 10.0)
    return frame_cam([(GX, 0, GZ), (JX, 0, JZ)], (0.0, 0.15, 1), fov=lerp(44, 40, k), margin=1.25, height=h)

def s_hook(t, d, G):
    sg = t / d
    bang = sg > 0.45
    items = lounge(t)
    items += character(M(T(GX, 0, GZ), Ry(0.5)), GRANDAD, dict(mouth='grin' if not bang else 'shock', eyes='happy' if not bang else 'wide',
                       rarm=(1.5, -0.2), rprop=cracker_hand if not bang else None, larm=(1.5, 0.2)), t)
    if bang: items += genie(t, ease(min(1, (sg - 0.45) * 3)))
    ov = []
    if bang: ov.append((ui.stamp('YOU HAVE 4 WISHES', bg=(60, 120, 230), size=84), 540, 1380, 1.0, pop(t, d * 0.6))) if sg > 0.6 else None
    return dict(items=items, cam=two_cam(ease(sg)), env=lounge_env(t), ov=ov, flash=0.9 * max(0, 1 - abs(sg - 0.45) / 0.05), cap_y=1600)

def s_w1(t, d, G):
    sg = t / d
    glow = sg > 0.35
    items = lounge(t) + genie(t, pose=dict(rarm=(1.6, -0.1)))
    items += character(M(T(GX, 0, GZ), Ry(0.4)), AFRO if glow else GRANDAD, dict(mouth='grin', eyes='happy', larm=(0.6 if not glow else 2.6, 0.5), rarm=(0.4, -0.3)), t)
    ov = [tag('WISH 1'), tag('1970 HAIR', 430, dark=True)]
    if sg > 0.68: ov.append((ui.stamp("CAN'T FIT THROUGH THE DOOR", bg=(230, 40, 40), size=64), 540, 1380, 1.0, pop(t, d * 0.68)))
    return dict(items=items, cam=two_cam(0.3, 9.5), env=lounge_env(t), ov=ov, flash=0.7 * max(0, 1 - abs(sg - 0.35) / 0.04), cap_y=1600)

def s_w2(t, d, G):
    sg = t / d
    items = lounge(t) + genie(t, pose=dict(rarm=(1.6, -0.1), larm=(1.6, 0.1)))
    items += character(M(T(GX, 0, GZ), Ry(0.4)), AFRO, dict(mouth='grin' if sg < 0.5 else 'shock', eyes='happy' if sg < 0.5 else 'wide', larm=(2.0, 0.4), rarm=(2.0, -0.4)), t)
    rng = random.Random(5)
    n = int(sg * 90)
    for i in range(n):
        x = GX + rng.uniform(-3.5, 3.5); z = GZ + rng.uniform(-2.5, 2.5); sp = rng.uniform(5, 9)
        t0 = i / 90 * d
        y = max(0.25 + (i % 7) * 0.12 * (sg > 0.6), 12 - (t - t0) * sp)
        items.append(box(M(T(x, y, z), Ry(i), Rx(t * 3 + i), S(0.55, 0.45, 0.5)), hexc('e2a74a'), 0, 0.2))
    ov = [tag('WISH 2'), tag('UNLIMITED ROAST POTATOES', 430, dark=True, size=50)]
    if sg > 0.55: ov.append((ui.stamp('THEY WON\'T STOP', bg=(230, 40, 40), size=90), 540, 1380, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=two_cam(0.3, 9.5), env=lounge_env(t), ov=ov, shake=0.01 if sg > 0.55 else 0, cap_y=1600)

def s_choice(t, d, G):
    items = lounge(t) + genie(t, pose=dict())
    items += character(M(T(GX, 0, GZ), Ry(0.4)), AFRO, dict(mouth='flat', eyes='open', larm=(1.0, 0.4)), t)
    ov = [C.choice_ov(t, d, 'Wish 3: what does he pick?', 'Nan laughs at all his jokes', 'The remote never goes missing', t_count=(d - 2.0) / d, step=0.45, y=1230)]
    return dict(items=items, cam=two_cam(0.0, 9.5), env=lounge_env(t), ov=ov, vig=0.4, cap_y=1720)

def s_A(t, d, G):
    sg = t / d
    sleep = sg > 0.5
    items = lounge(t) + chair(GX, GZ, 0.4) + chair(JX - 0.6, GZ - 0.4, -0.4)
    items += character(M(T(GX, 0, GZ), Ry(0.4)), AFRO, dict(lleg=-1.5, rleg=-1.5, jump=-0.7, mouth='open' if sleep else 'grin', eyes='closed' if sleep else 'happy', talk=0 if sleep else 0.8,
                       hpitch=0.25 if sleep else 0), t)
    items += character(M(T(JX - 0.6, 0, GZ - 0.4), Ry(-0.4)), NAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.7, mouth='grin', eyes='happy', larm=(0.8 + 0.2 * math.sin(t * 12), 0.3), rarm=(0.8 + 0.2 * math.sin(t * 12 + 1), -0.3), hpitch=-0.2,
                       hroll=0.12 * math.sin(t * 10)), t)
    c = frame_cam([(GX, 0, GZ), (JX - 0.6, 0, GZ - 0.4)], (0.0, 0.18, 1), fov=40, margin=1.3, height=6.5)
    ov = [C.banner_ov(t, 'A', 'Nan laughs at every joke')]
    if sleep: ov.append((ui.stamp('EVEN IN HIS SLEEP', bg=(230, 40, 40), size=84), 540, 1380, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_B(t, d, G):
    sg = t / d
    items = lounge(t) + genie(t, pose=dict(rarm=(1.6, -0.1)))
    items += character(M(T(GX, 0, GZ), Ry(0.4)), AFRO, dict(mouth='grin' if sg < 0.5 else 'flat', eyes='happy' if sg < 0.5 else 'tired', rarm=(1.6 + 0.6 * math.sin(t * 7) * (sg > 0.5), -0.2), rprop=remote_hand), t)
    c = frame_cam([(GX, 0, GZ)], (0.25, 0.12, 1), fov=40, margin=1.5, height=8.0)
    ov = [C.banner_ov(t, 'B', 'The remote never goes missing')]
    if sg > 0.5: ov.append((ui.stamp('GLUED TO HIS HAND', bg=(230, 40, 40), size=84), 540, 1380, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_loop(t, d, G):
    sg = t / d
    items = lounge(t) + genie(t, pose=dict(mouth='flat', eyes='tired', rarm=(1.5, -0.3), rprop=cracker_hand))
    items += character(M(T(GX, 0, GZ), Ry(0.4)), AFRO, dict(mouth='grin', eyes='happy', rarm=(1.5, -0.2), larm=(1.5, 0.2)), t)
    ov = [tag('WISH 4'), tag('ANOTHER CRACKER', 430, dark=True)]
    return dict(items=items, cam=two_cam(1 - ease(sg), 9.5), env=lounge_env(t), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[up] Grandad pulled a Christmas cracker. [drama] And a genie came out.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(d * 0.45, 'boom', 0.8), (d * 0.5, 'riser', 0.5), (d * 0.6, 'ding', 0.5)]),
    dict(say="[n] Wish one. [up] The hair he had in nineteen seventy. [flat] Now he can't fit through the door.", fn=s_w1, music=0.9,
         sfx=lambda d, v: [(d * 0.35, 'pop', 0.7), (d * 0.68, 'thud', 0.6)]),
    dict(say="[n] Wish two. Unlimited roast potatoes. [drama] They haven't stopped coming.", fn=s_w2, music=1.0,
         sfx=lambda d, v: [(d * 0.2, 'whoosh', 0.5), (d * 0.55, 'thud', 0.6), (d * 0.7, 'thud', 0.5)]),
    dict(say="[q] Wish three. What does he pick? [n] A, Nan laughs at all his jokes. B, the remote never goes missing. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, Nan laughs at every joke. [flat] Even the ones he tells in his sleep.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (0.3, 'cheer', 0.4), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] If you picked B, the remote never goes missing. [flat] Because it's glued to his hand.", fn=s_B, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'snap', 0.7)]),
    dict(say="[n] Wish four? [flat] Another cracker. [up] Just in case. So", fn=s_loop, music=1.0, pad=0.0),
]
