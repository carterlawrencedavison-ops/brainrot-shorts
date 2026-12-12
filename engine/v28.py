"""Short 28 — Tries to act nonchalant at the school Christmas disco. YOU CHOOSE: stay nonchalant, or full send?"""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v1 import party_room, party_env
from v3 import lounge, lounge_env
from v19 import pop

OUTFILE = 'Short 28 - Nonchalant at the Disco.mp4'
HOOK = 'HE TRIED TO ACT NONCHALANT AT THE DISCO'
HOOK_BG = (110, 60, 200)
MUSIC = 'party'; BPM = 124; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'happy'; SEED = 280
CAP_FIX = {'a thousand': '1000', 'a million': '1,000,000', 'year three': 'Year 3', 'zero percent': '0%'}
HIGHLIGHT = ['nonchalant.', 'nonchalant', 'aura.', 'aura', 'send', 'send.', 'floss.', 'pumpkin', 'costume.', '0%.', 'inside.', 'a,', 'b,', 'lying.']

LEO = dict(skin=SKIN, shirt=hexc('1e1e24'), sleeve=hexc('1e1e24'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), glasses=hexc('111111'), scale=0.95, seed=281)
LEO_KID = dict(skin=SKIN, shirt=hexc('f07a1a'), sleeve=hexc('f07a1a'), pants=hexc('f07a1a'), hair=(hexc('d9a441'), 'spiky'), hat=('beanie', hexc('3a8f4a')), scale=0.6, seed=282)
DJ = dict(skin=SKIN2, shirt=hexc('3a6ea5'), sleeve=hexc('3a6ea5'), tie=hexc('c8283a'), pants=hexc('2b2f3a'), hair=(hexc('a0a0a0'), 'flat'), headphones=hexc('111111'), scale=1.1, seed=283)

CROSSED = dict(larm=(1.25, 0.95), rarm=(1.25, -0.95))
WALL = (7.5, -6.5)

def hall(t, dance=1.0, n=16, face=None, circle=False):
    items = party_room(t)
    items += [box(M(T(0, 7.5, -11.8), S(12, 5.5, 0.1)), (0.92, 0.92, 0.95), 0.25, 0.01)]  # projector screen
    if circle:
        area = lambda i, rng: ((3.6 + rng.uniform(0, 1.2)) * math.cos(i * 2 * math.pi / n), 1.5 + (3.6 + rng.uniform(0, 1.2)) * math.sin(i * 2 * math.pi / n))
        items += crowd(t, n, 0, 1.5, seed=7, dance=dance, face_to=(0, 1.5), mood='grin', area_fn=area)
    else:
        items += crowd(t, n, -5.5, 0.5, spread=(4.5, 4.5), seed=7, dance=dance, face_to=face, mood='grin')
    items += character(M(T(-10, 0, -8.5)), DJ, dict(mouth='grin', larm=(2.0 + 0.4 * math.sin(t * 8), 0.3), rarm=(1.4, -0.3)), t)
    return items

def leo_wall(t, extra=None):
    p = dict(CROSSED, mouth='flat', lean=-0.12); p.update(extra or {})
    return character(M(T(WALL[0], 0, WALL[1]), Ry(-0.7)), LEO, p, t)

def wall_cam(t, d, close=False):
    if close:
        return cam_lerp(((4.6, 7.0, 4.0), (WALL[0], 4.2, WALL[1])), ((4.9, 6.8, 3.0), (WALL[0], 4.3, WALL[1])), t / d, (42, 40))
    return cam_lerp(((-2, 8.5, 12), (3.5, 3.6, -3)), ((-1.5, 8.2, 10.5), (3.5, 3.8, -3)), t / d, (50, 48))

def floss(t, speed=7.0):
    s = math.sin(t * speed)
    return dict(larm=(0.6, 0.9 * s), rarm=(0.6, 0.9 * s), lean=0.12 * s, hroll=-0.1 * s, mouth='grin', eyes='happy', jump=0.1 * abs(s))

def robot(t):
    k = int(t * 4) % 4
    return dict(larm=[(1.57, 0), (2.8, 0), (1.57, 0.8), (0.2, 0)][k], rarm=[(0.2, 0), (1.57, 0), (2.8, 0), (1.57, -0.8)][k], hyaw=[0.5, -0.5, 0.5, -0.5][k],
                mouth='grin', eyes='happy')

def aura_tag(n):
    col = (60, 160, 90) if n >= 0 else (200, 40, 50)
    return ui.label_tag(f'AURA  {n:+,}', bg=col, fg=(255, 255, 255), size=62)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = hall(t) + leo_wall(t)
    c = wall_cam(t, d) if sg < 0.55 else wall_cam(t, d, close=True)
    ov = [(ui.label_tag('SCHOOL CHRISTMAS DISCO', bg=(110, 60, 200), fg=(255, 255, 255), size=56), 540, 560)]
    if sg > 0.55: ov.append((ui.label_tag('NONCHALANT MODE: ON', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 700))
    return dict(items=items, cam=c, env=party_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = hall(t, dance=1.4) + leo_wall(t, dict(eyes='wide', mouth='flat', hyaw=0.5 if sg > 0.5 else 0))
    c = cam_lerp(((-4, 7.5, -2), (-10, 4.5, -9)), ((-4.8, 7.2, -3), (-10, 4.6, -9)), min(1, sg / 0.5), (46, 42)) if sg < 0.5 else wall_cam(t, d, close=True)
    ov = [(ui.stamp('HIS SONG', bg=(110, 60, 200), size=110), 540, 520, 1.0, pop(t, d * 0.15))] if sg > 0.15 else []
    return dict(items=items, cam=c, env=party_env(t), ov=ov, shake=0.01 if sg > 0.5 else 0)

def s3(t, d, G):
    items = hall(t, dance=1.2) + leo_wall(t, dict(eyes='wide', mouth='flat', sweat=True))
    c = wall_cam(t, d, close=True)
    ov = [C.choice_ov(t, d, 'Your song comes on. Do you...', 'Stay nonchalant', 'Go full send', t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=c, env=party_env(t), ov=ov, vig=0.5, cap_y=1720)

def s4(t, d, G):
    sg = t / d
    dying = sg > 0.5
    tap = 0.25 * max(0, math.sin(t * 16)) if dying else 0
    items = hall(t, dance=1.2) + leo_wall(t, dict(mouth='flat', eyes='open', sweat=dying, rleg=tap, hroll=0.05 * math.sin(t * 9) if dying else 0))
    c = wall_cam(t, d, close=dying) if True else None
    ov = [C.banner_ov(t, 'A', 'You stayed nonchalant')]
    if sg > 0.1: ov.append((aura_tag(int(1000 * ease(min(1, (sg - 0.1) / 0.25)))), 540, 520))
    if dying: ov.append((ui.stamp('DYING INSIDE', bg=(200, 40, 50), size=90), 540, 660, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=party_env(t), ov=ov)

def s5(t, d, G):
    sg = t / d
    moves = floss(t) if sg < 0.5 else robot(t)
    items = hall(t, dance=1.4, n=14, circle=True) + character(M(T(0, 0, 1.5), Ry(0.3 * math.sin(t * 2))), LEO, moves, t)
    c = cam_lerp(((0, 16, 14), (0, 2.6, 1.5)), ((0.8, 15.5, 12.5), (0, 2.8, 1.5)), sg, (46, 44))
    ov = [C.banner_ov(t, 'B', 'You went full send')]
    ov.append((ui.stamp('THE FLOSS' if sg < 0.5 else 'THE ROBOT', bg=(230, 120, 40), size=96), 540, 520, 1.0, pop(t, 0 if sg < 0.5 else d * 0.5)))
    return dict(items=items, cam=c, env=party_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    glitch = 0.35 < sg < 0.5
    if sg < 0.5:
        items = hall(t, dance=0.8 if sg < 0.35 else 0.0, face=(0, -11)) + leo_wall(t, dict(mouth='flat' if sg < 0.35 else 'shock', eyes='open' if sg < 0.35 else 'wide'))
        c = cam_lerp(((4, 6.5, 12), (0, 6.5, -11)), ((3.5, 6.6, 10.5), (0, 6.8, -11)), sg / 0.5, (52, 50))
        ov = [(ui.label_tag('PROJECTOR GLITCH', bg=(200, 40, 50), fg=(255, 255, 255), size=56), 540, 420)] if sg > 0.35 else []
        return dict(items=items, cam=c, env=party_env(t), ov=ov, vhs=glitch, flash=0.3 if glitch and int(t * 12) % 2 else 0, flash_col=(1, 1, 1))
    # the throwback tape: little Leo flossing in a pumpkin costume
    items = lounge(t) + character(M(T(0, 0, 3)), LEO_KID, floss(t, 8.0), t)
    c = cam((0.5, 4.8, 13), (0, 2.6, 3), 44)
    ov = [(ui.label_tag('YEAR 3 · 2021', bg=(20, 20, 30), fg=(255, 255, 255), size=56), 540, 420)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vhs=True)

def s7(t, d, G):
    sg = t / d
    if sg < 0.45:
        items = hall(t, dance=0.0, face=WALL) + leo_wall(t, dict(mouth='shock', eyes='wide', sweat=True, larm=(0.3, 0), rarm=(0.3, 0)))
        c = wall_cam(t, d, close=True)
        ov = [(ui.label_tag('NONCHALANCE: 0%', bg=(200, 40, 50), fg=(255, 255, 255), size=64), 540, 520)]
    else:
        items = hall(t, dance=1.5, n=14, circle=True) + character(M(T(0, 0, 1.5)), LEO, floss(t, 9.0), t)
        c = cam_lerp(((0, 16, 14), (0, 2.6, 1.5)), ((0, 15.5, 12.5), (0, 2.8, 1.5)), (sg - 0.45) / 0.55, (46, 44))
        ov = [(ui.stamp('FULL SEND', bg=(110, 60, 200), size=120), 540, 520, 1.0, pop(t, d * 0.45))]
    return dict(items=items, cam=c, env=party_env(t), ov=ov, shake=0.02 if sg > 0.45 else 0)

def s8(t, d, G):
    sg = t / d
    moves = robot(t) if int(t / 1.5) % 2 else floss(t)
    items = hall(t, dance=1.6, n=14, circle=True) + character(M(T(0, 0, 1.5)), dict(LEO, glasses=None), moves, t)
    c = cam_lerp(((-4, 15, 13), (0, 2.6, 1.5)), ((4, 15, 13), (0, 2.6, 1.5)), sg, (46, 44))
    ov = [(aura_tag(-1000), 540, 420)]
    if sg > 0.45: ov.append((ui.label_tag('FUN  +1,000,000', bg=(60, 160, 90), fg=(255, 255, 255), size=62), 540, 540))
    return dict(items=items, cam=c, env=party_env(t), ov=ov)

def s9(t, d, G):
    items = hall(t, dance=1.2) + leo_wall(t, dict(mouth='flat'))
    c = wall_cam(t, d)
    ov = [(C.choice_card('Nonchalant or full send? Comment below', 'Stay nonchalant', 'Go full send', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=party_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] School Christmas disco. [up] This year, Leo has a plan. [flat] He's nonchalant now. [n] No dancing. No smiling. [drama] Pure aura. [n] Sunglasses. Indoors. [flat] In December.", fn=s1,
         sfx=[(0.2, 'whoosh', 0.4)]),
    dict(say="[n] Then the DJ plays his song. [up] The exact song he used to dance to, [flat] when he was seven.", fn=s2, music=1.2,
         sfx=lambda d, v: [(d * 0.15, 'scratch', 0.7)]),
    dict(say="[q] So, do you stay nonchalant, [hype] or go full send? [n] Choose wisely. [fast] Three, two, one.", fn=s3, music=0.5, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [up] respect. Plus a thousand aura. [n] Everyone thinks you're so cool. [flat] You stand there for three minutes, dying inside.", fn=s4,
         music=0.8, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.1, 'ding', 0.6)]),
    dict(say="[n] If you picked B, [hype] you hit the floss, then the robot, [up] and the whole hall goes crazy. [n] Someone starts a chant. [hype] Leo! Leo! Leo!", fn=s5, music=1.3,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.6, 'cheer', 0.6)]),
    dict(say="[n] Leo picks A. Nonchalant. Arms crossed. [up] It's working. [drama] Then the projector glitches, [n] and plays a video from year three. [hype] Leo, aged seven, doing the floss in a pumpkin costume.", fn=s6,
         music=0.5, sfx=lambda d, v: [(d * 0.35, 'scratch', 0.8), (d * 0.5, 'boom', 0.6)]),
    dict(say="[n] Nonchalance? [flat] Zero percent. [up] So he does the only thing he can. [hype] He goes full send.", fn=s7, music=1.2,
         sfx=lambda d, v: [(d * 0.45, 'cheer', 0.7)]),
    dict(say="[n] Best night of his life. [up] Aura, minus a thousand. [hype] Fun, plus a million. [n] The DJ plays his song three more times.", fn=s8, music=1.3),
    dict(say="[q] Nonchalant, or full send? [n] Comment A or B. [flat] Leo says nonchalant. Leo is lying.", fn=s9, pad=1.5, music=1.0),
]
