"""Short 60 — 'Copy the monkey' challenge, Christmas edition: Grandad throws the Elf on the Shelf and wherever it lands, the family copies it. Round one flat on its back (easy); round two on the mantelpiece (Nan's up first); round three the splits (Dad is still down there). YOU CHOOSE the final throw at the tree: A it lands on top (Grandad is the star now) or B in the dog's mouth (we all copy the dog). Next morning the elf is back on the shelf, Grandad picks it up. ~28s loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, dog, NAN, MUM, DAD
from v19 import pop
from v21 import GRANDAD

OUTFILE = 'Short 60 - Copy the Elf Challenge.mp4'
HOOK = None
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 600; HANDHELD = True; GRADE = True
CAP_FIX = {'Round one.': 'Round 1.', 'Round two.': 'Round 2.', 'Round three.': 'Round 3.'}
HIGHLIGHT = ['elf', 'elf.', 'copy', 'easy.', 'nan', 'splits.', 'dad', 'a,', 'b,', 'star', 'dog.', 'so.']

ME = dict(skin=SKIN2, shirt=hexc('3a8fb0'), sleeve=hexc('3a8fb0'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'spiky'), scale=0.82, seed=601)
ELF = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), pants=hexc('c8283a'), shoes=hexc('2e8b3a'), hair=(hexc('d9a441'), 'flat'),
           hat=('santa', hexc('2e8b3a')), scale=0.3, seed=602)
# family line-up (x positions), facing the camera (+z)
LINE = [(-4.5, 'nan'), (-1.5, 'dad'), (1.5, 'mum'), (4.5, 'me')]
CAST = dict(nan=NAN, dad=DAD, mum=MUM, me=ME)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

def elf(m, t, pose=None):
    p = dict(mouth='grin', eyes='happy'); p.update(pose or {})
    return character(m, ELF, p, t)

def back(x, z, y=0.55):
    """lying flat on the back, feet towards camera"""
    return M(T(x, y, z), Rx(-math.pi / 2))

def grandad(t, pose=None, x=-8.5, z=3.0, yaw=0.9):
    p = dict(mouth='grin', eyes='happy'); p.update(pose or {})
    return character(M(T(x, 0, z), Ry(yaw)), GRANDAD, p, t)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = lounge(t)
    k = min(1, sg / 0.7)
    ex, ey, ez = lerp(-7.5, 0.5, k), 6.0 + 6.0 * math.sin(k * math.pi), lerp(2.8, 1.0, k)
    items += grandad(t, dict(rarm=(2.8 if sg < 0.15 else 1.8, -0.3)), x=-7.0, z=4.0, yaw=0.6)
    items += elf(M(T(ex, ey, ez), Rz(-t * 8)), t, dict(mouth='shock', eyes='wide', larm=(2.6, 0.6), rarm=(2.6, -0.6)))
    for x, who in LINE:
        items += character(M(T(x, 0, -2.0), Ry(0.0)), CAST[who], dict(mouth='open', eyes='wide', hpitch=-0.3 + 0.2 * k), t)
    c = frame_cam([(-7.0, 0, 4.0), (-4.5, 0, -2), (4.5, 0, -2)], (0.1, 0.25, 1), fov=46, margin=1.05, height=7.5)
    ov = [tag('CHRISTMAS EDITION')]
    if sg > 0.1: ov.append(st('COPY THE ELF', t, d * 0.1, size=120))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_r1(t, d, G):
    sg = t / d
    items = lounge(t)
    items += elf(back(0, 4.2, 0.2), t, dict(larm=(2.6, 0.6), rarm=(2.6, -0.6)))
    for i, (x, who) in enumerate(LINE):
        down = sg > 0.15 + 0.08 * i
        if down: items += character(back(x * 0.9, 0.8), CAST[who], dict(mouth='grin', eyes='happy', larm=(2.6, 0.6), rarm=(2.6, -0.6)), t)
        else: items += character(M(T(x, 0, -2.5)), CAST[who], dict(mouth='open', eyes='wide'), t)
    c = dict(eye=(0, 20, 4.0), target=(0, 0, -0.5), fov=58)
    ov = [tag('ROUND 1'), tag('FLAT ON ITS BACK', 430, dark=True)]
    if sg > 0.65: ov.append(st('EASY', t, d * 0.65, bg=(30, 160, 80), size=130))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_r2(t, d, G):
    sg = t / d
    items = lounge(t, tree=False)
    up = ease(min(1, max(0, (sg - 0.35) / 0.3)))
    items += elf(M(T(4.2, 6.45, -9.4), Ry(0.0)), t, dict(larm=(2.6, 0.3)))
    items += character(M(T(lerp(5.0, 6.8, up), lerp(0, 6.45, up), lerp(-6.0, -9.4, up)), Ry(0.0)), NAN, dict(mouth='grin' if up > 0.9 else 'open', eyes='happy' if up > 0.9 else 'wide', larm=(2.6, 0.3)), t)
    for i, (x, who) in enumerate(LINE[1:]):
        items += character(M(T(-1.0 + i * 1.9, 0, -4.5 + 0.4 * i), Ry(0.4)), CAST[who], dict(mouth='shock', eyes='wide', hyaw=0.5, hpitch=-0.4), t)
    c = dict(eye=(1.5, 8.0, 12.0), target=(4.0, 6.5, -6.0), fov=48)
    ov = [tag('ROUND 2'), tag('ON THE MANTELPIECE', 430, dark=True)]
    if sg > 0.6: ov.append(st("NAN'S UP FIRST", t, d * 0.6, bg=(230, 160, 30), size=86))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_r3(t, d, G):
    sg = t / d
    items = lounge(t)
    SPL = dict(lleg=-1.5, rleg=1.5, jump=-1.75, larm=(1.6, 1.4), rarm=(1.6, -1.4))
    items += elf(M(T(0, 0, 3.0), Ry(0.3)), t, dict(SPL, mouth='grin', eyes='happy'))
    for i, (x, who) in enumerate(LINE):
        if who == 'dad':
            items += character(M(T(x, 0, -1.5), Ry(0.2)), DAD, dict(SPL, mouth='shock', eyes='wide', hpitch=-0.2), t)
        else:
            items += character(M(T(x, 0, -2.5), Ry(-0.2 * x / 4.5)), CAST[who], dict(mouth='grin', eyes='happy', jump=abs(math.sin(t * 6 + i)) * 0.3), t)
    c = frame_cam([(-4.5, 0, -2.5), (4.5, 0, -2.5), (0, 0, 3)], (0.0, 0.3, 1), fov=46, margin=1.05, height=6.0)
    ov = [tag('ROUND 3'), tag('THE SPLITS', 430, dark=True)]
    if sg > 0.5: ov.append(st('DAD: STILL DOWN THERE', t, d * 0.5, size=70))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_choice(t, d, G):
    items = lounge(t)
    items += grandad(t, dict(rarm=(2.8, -0.3), rprop=lambda h: elf(M(h, T(0, 0.3, 0.4)), t)), x=0.0, z=0.0, yaw=0.0)
    c = frame_cam([(0, 0, 0)], (0.15, 0.2, 1), fov=40, margin=1.8, height=7.0)
    ov = [C.choice_ov(t, d, 'Grandad throws it at the tree', 'It lands on top', "It lands in the dog's mouth", t_count=(d - 2.0) / d, step=0.45, y=1230)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.4, cap_y=1800)

def s_A(t, d, G):
    sg = t / d
    items = lounge(t)
    top = 3.2 * 1.3 * 2.4
    items += character(M(T(-8, top - 0.5, -6), Ry(0.5)), GRANDAD, dict(mouth='grin', eyes='happy', larm=(2.2, 1.3), rarm=(2.2, -1.3), lleg=0.4, rleg=-0.4), t)
    items += [ball(M(T(-8, top + 5.0, -6), S(0.5 + 0.1 * math.sin(t * 6))), (1, 0.9, 0.3), 1.0)]
    for i, (x, who) in enumerate(LINE[1:]):
        items += character(M(T(x - 2.0, 0, 0.5), Ry(-1.0)), CAST[who], dict(mouth='shock', eyes='wide', hpitch=-0.6), t)
    c = dict(eye=(-2.0, 11.0, 13.0), target=(-7.5, 11.5, -5.5), fov=52)
    ov = [C.banner_ov(t, 'A', 'It lands on top')]
    if sg > 0.55: ov.append(st("HE'S THE STAR NOW", t, d * 0.55, bg=(230, 160, 30), size=80))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_B(t, d, G):
    sg = t / d
    items = lounge(t)
    k = (t * 0.25) % 1
    items += dog(M(T(lerp(-6, 6, k), 0, 3.0), Ry(math.pi / 2)), t, wag=2.0) + elf(M(T(lerp(-6, 6, k) + 2.0, 1.6, 3.0), Rz(math.pi / 2)), t)
    if sg > 0.45:
        for i, (x, who) in enumerate(LINE):
            px = lerp(-6, 6, k) - 3.5 - i * 2.6
            items += character(M(T(px, 0, -0.5 + (i % 2) * 1.2), Ry(math.pi / 2)), CAST[who],
                               dict(mouth='grin', eyes='happy', lean=1.3, jump=-1.4, larm=(1.4, 0.2), rarm=(1.4, -0.2), walk=0.6), t)
    c = dict(eye=(0.0, 9.0, 20.0), target=(0.0, 1.5, 0.5), fov=46)
    ov = [C.banner_ov(t, 'B', "It lands in the dog's mouth")]
    if sg > 0.45: ov.append(st('WE ALL COPY THE DOG', t, d * 0.45, size=76))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_loop(t, d, G):
    sg = t / d
    items = lounge(t)
    items += [box(M(T(0, 6.0, -10.0), S(4.0, 0.3, 1.2)), hexc('6b4a33'))]
    picked = sg > 0.5
    if not picked:
        items += elf(M(T(0, 6.15, -9.8), Ry(0.0)), t, dict(jump=-0.6, lleg=-1.5, rleg=-1.5))
    items += grandad(t, dict(rarm=(1.3 if picked else 0.6, -1.0), rprop=(lambda h: elf(M(h, T(0, 0.3, 0.4)), t)) if picked else None,
                     mouth='grin' if picked else 'smile'), x=1.8, z=-6.5, yaw=-0.3)
    c = frame_cam([(0, 0, -9.5), (1.8, 0, -6.5)], (0.1, 0.15, 1), fov=40, margin=1.5, height=7.0)
    ov = [tag('NEXT MORNING')]
    if picked: ov.append(st('AGAIN', t, d * 0.5, bg=(30, 30, 40), size=130))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[hype] Copy the elf challenge. [n] Grandad throws the elf. [flat] Wherever it lands, we copy it.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.1, 'boom', 0.6), (d * 0.3, 'whoosh', 0.6), (d * 0.7, 'thud', 0.5)]),
    dict(say="[n] Round one. Flat on its back. [flat] Easy.", fn=s_r1, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.2, 'thud', 0.5), (d * 0.65, 'ding', 0.5)]),
    dict(say="[n] Round two. On the mantelpiece. [flat] Nan's up first.", fn=s_r2, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.6, 'cheer', 0.5)]),
    dict(say="[n] Round three. The splits. [flat] Dad is still down there.", fn=s_r3, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'scratch', 0.5), (d * 0.5, 'thud', 0.6)]),
    dict(say="[q] Final round. Grandad throws it at the tree. [n] A, it lands on top. B, it lands in the dog's mouth. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, Grandad's on top of the tree. [flat] He's the star now.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.55, 'ding', 0.6)]),
    dict(say="[n] If you picked B, the dog runs off with it. [flat] So we all copy the dog.", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.45, 'cheer', 0.5)]),
    dict(say="[n] Next morning, the elf is back on the shelf. [flat] Grandad picks it up. [n] So.", fn=s_loop, music=1.0, pad=0.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.5, 'boom', 0.6)]),
]
