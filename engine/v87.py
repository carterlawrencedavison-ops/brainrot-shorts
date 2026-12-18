"""Short 87 — 'Eye trend' acting challenge (say it using only your eyes), Christmas dinner edition. Mum: 'help me, they're staying till Tuesday'; Grandad: 'I'm awake' (eyes shut); Dad: 'I dropped the turkey' (it's on the floor with the dog). YOU CHOOSE what Nan's eyes are saying: A 'lovely jumper' (she's lying; she bought Dad's jumper the same one for the dog) / B 'I know about the turkey' (she's having seconds). The dog wants one sausage, the dog wins. 'Your turn,' loops into 'Say it using only your eyes.' ~30s loop."""
import math, random
from PIL import Image, ImageDraw
import functools
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, dog
from v19 import pop
from v21 import GRANDAD
from lib4 import turkey, sprouts, roasties, pigs_blankets
from v64 import tag, st
from v71 import dining, room_env, dining_table, chair, TABLE_Z
from v86 import rims

OUTFILE = 'Short 87 - Only Your Eyes Christmas Dinner.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 112; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 870; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['eyes.', 'mum.', 'grandad.', 'dad.', 'tuesday.', 'awake.', 'turkey.', 'nan.', 'a,', 'b,', 'lying.', 'seconds.', 'sausage.', 'wins.', 'turn,']

CROWN = lambda col: (lambda hd: [box(M(hd, T(0, 1.42, 0), S(1.42, 0.3, 1.42)), col, 0.1, 0)] + [box(M(hd, T(-0.5 + i * 0.5, 1.65, 0.68), Rz(math.pi / 4), S(0.3, 0.3, 0.06)), col, 0.1, 0) for i in range(3)])
MUMX = dict(MUM, sleeve=MUM['shirt'], head_extra=CROWN(hexc('d42a5a')))
DADX = dict(DAD, glasses=None, sleeve=DAD['shirt'], stripe=hexc('d42a2a'), head_extra=CROWN(hexc('f2a020')))
GRANX = dict(GRANDAD, glasses=None, head_extra=CROWN(hexc('2f7de0')))
NANX = dict(NAN, glasses=None, sleeve=NAN['shirt'], head_extra=lambda hd: rims(hd) + CROWN(hexc('8a3ab0'))(hd))
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)

@functools.lru_cache(maxsize=4)
def bars():
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 1080, 400), fill=(8, 8, 10, 255)); d.rectangle((0, 1360, 1080, 1920), fill=(8, 8, 10, 255))
    return img

def bar_ov(t): return (bars(), 540, 960)

def closeup(t, d, style, pose, z=4.7):
    items = dining(t, window=False)
    items += character(M(T(0, 0, -4)), style, dict(mouth='flat', **pose), t)
    sc = style.get('scale', 1.0)
    y = 4.68 * sc
    c = dict(eye=(0, y, -4 + z * sc), target=(0, y, -4), fov=32)
    return items, c

def closeenv(t):
    return room_env(t)

def table_scene(t, poses, food=True):
    items = dining(t)
    items += dining_table(0, TABLE_Z, w=9.4, d=3.4)
    for x, s, p in zip((-3.3, -1.1, 1.1, 3.3), (MUMX, DADX, GRANX, NANX), poses):
        items += chair(x, TABLE_Z - 2.6, 0.0)
        items += character(M(T(x, 0, TABLE_Z - 2.3)), s, dict(SIT, **dict(p, jump=0.1)), t)
    if food:
        items += sprouts(M(T(-2.6, 3.2, TABLE_Z + 0.4))) + roasties(M(T(2.8, 3.2, TABLE_Z + 0.4))) + pigs_blankets(M(T(0.2, 3.2, TABLE_Z + 0.4)))
    return items

def s_hook(t, d, G):
    sg = t / d
    if sg < 0.6:
        look = (math.sin(t * 6), 0.6 * math.cos(t * 4))
        items, c = closeup(t, d, NANX, dict(eyes='wide', look=look, brows='up'), z=4.2)
        ov = [bar_ov(t), tag('NO TALKING'), st('ONLY YOUR EYES', t, 0.1, bg=(200, 30, 40), size=100, y=1480)]
        return dict(items=items, cam=c, env=closeenv(t), ov=ov, cap_y=1690)
    items = table_scene(t, [dict(mouth='flat', eyes='wide', look=(math.sin(t * 5 + i), 0)) for i in range(4)])
    c = dict(eye=(0.0, 8.0, 15.5), target=(0.0, 4.0, -5.0), fov=44)
    return dict(items=items, cam=c, env=room_env(t), ov=[tag('CHRISTMAS DINNER EDITION', size=50)], cap_y=1500)

def sub(txt, t, t0, size=62):
    return (ui.label_tag(txt, bg=(255, 210, 60), fg=(20, 20, 20), size=size), 540, 1470, 1.0, pop(t, t0))

def s_mum(t, d, G):
    sg = t / d
    lx = -1 if (t * 2.2) % 2 < 1 else 1
    items, c = closeup(t, d, MUMX, dict(eyes='wide', look=(lx * 1.3, 0.2), brows='angry', sweat=True), z=4.6 - 0.6 * sg)
    ov = [bar_ov(t), tag('MUM')]
    if sg > 0.25: ov.append(sub('"HELP ME"', t, d * 0.25, 90))
    if sg > 0.55: ov.append(tag("THEY'RE STAYING TILL TUESDAY", 1600, dark=True, size=44))
    return dict(items=items, cam=c, env=closeenv(t), ov=ov, cap_y=1750)

def s_grandad(t, d, G):
    sg = t / d
    items, c = closeup(t, d, GRANX, dict(eyes='closed', hroll=0.12 * math.sin(t * 1.6)), z=4.6)
    ov = [bar_ov(t), tag('GRANDAD')]
    if sg > 0.35: ov.append(sub('"I\'M AWAKE"', t, d * 0.35, 90))
    ov.append((ui.label_tag('Z' * (1 + int(t * 3) % 3), size=56), 860, 480))
    return dict(items=items, cam=c, env=closeenv(t), ov=ov, cap_y=1690)

def s_dad(t, d, G):
    sg = t / d
    if sg < 0.62:
        items, c = closeup(t, d, DADX, dict(eyes='wide', look=(0.3, -1.4) if (t * 1.6) % 1 > 0.45 else (0, 0.2), brows='angry', sweat=True), z=4.4)
        ov = [bar_ov(t), tag('DAD')]
        if sg > 0.2: ov.append(sub('"I DROPPED THE TURKEY"', t, d * 0.2, 66))
        return dict(items=items, cam=c, env=closeenv(t), ov=ov, cap_y=1690)
    items = dining(t)
    items += turkey(M(T(1.5, 0.0, -0.8), Rz(0.25), S(1.3)))
    items += dog(M(T(-1.9, 0, -1.2), Ry(0.9), S(1.25)), t)
    items += character(M(T(0.0, 0, -5.0)), DADX, dict(mouth='sad', eyes='wide', larm=(0.6, 0.9), rarm=(0.6, -0.9), hpitch=0.15), t)
    c = dict(eye=(0, 6.2, 13.0), target=(0, 2.9, -3.2), fov=40)
    return dict(items=items, cam=c, env=room_env(t), ov=[tag('THE TURKEY:'), st('ON THE FLOOR', t, d * 0.62, bg=(200, 30, 40), size=100, y=1440)], shake=0.3 if sg < 0.7 else 0, cap_y=1690)

def s_choice(t, d, G):
    items = dining(t, window=False)
    items += character(M(T(0, 0, -4)), NANX, dict(mouth='flat', eyes='wide', look=(0.0, 0.0), brows='sad' if int(t * 1.5) % 2 else 'up'), t)
    c = dict(eye=(0, 2.35, 4.6), target=(0, 2.35, -4), fov=46)
    ov = [C.choice_ov(t, d, "What is Nan saying?", 'Lovely jumper', 'I know about the turkey', t_count=(d - 2.0) / d, step=0.45, y=1350)]
    return dict(items=items, cam=c, env=closeenv(t), ov=ov, cap_y=1830)

def s_A(t, d, G):
    sg = t / d
    items = dining(t)
    jump = dict(DADX, shirt=hexc('2e9a3a'), sleeve=hexc('d42a2a'), stripe=hexc('f2e040'), chestface=(hexc('f2c38b'), hexc('d42a2a')))
    items += character(M(T(-1.9, 0, -3.0), Ry(0.15)), jump, dict(mouth='grin', eyes='happy', larm=(0.1, 0.5), rarm=(0.1, 0.5)), t)
    lie = sg > 0.6
    items += character(M(T(1.9, 0, -3.0), Ry(-0.35 if not lie else 0.0)), NANX, dict(mouth='smile' if not lie else 'flat', eyes='happy' if not lie else 'wide', larm=(0.2, 0)), t)
    c = frame_cam([(-2.5, 0, -3.0), (2.5, 0, -3.0)], (0.0, 0.1, 1), fov=38, margin=1.25, height=5.4)
    ov = [C.banner_ov(t, 'A', 'Lovely jumper')]
    if lie: ov.append(st("SHE'S LYING", t, d * 0.6, bg=(200, 30, 40), size=110, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1690)

def drum(hand):
    return [ball(M(hand, T(0, 0.2, 0.5), S(0.8, 1.0, 0.8)), hexc('b8732f')), box(M(hand, T(0, -0.5, 0.5), S(0.2, 0.7, 0.2)), WHITE)]

def s_B(t, d, G):
    sg = t / d
    items = dining(t) + dining_table(0, TABLE_Z, w=7, d=3.2)
    items += turkey(M(T(0.9, 3.2, TABLE_Z + 0.2), S(1.1)), eaten=0.35)
    items += [box(M(T(0.3 + i * 0.5, 4.2 - 0.2 * i, TABLE_Z + 0.8), Rz(i), S(0.35, 0.05, 0.1)), hexc('c98b4a')) for i in range(3)]
    sec = sg > 0.55
    items += character(M(T(-0.9, 0, TABLE_Z - 2.2), Ry(0.1)), NANX, dict(mouth='pant' if sec else 'flat', eyes='happy' if sec else 'wide', rarm=(1.75, -0.35) if sec else (1.2, -0.2), rprop=drum), t)
    items += character(M(T(2.6, 0, TABLE_Z - 2.8), Ry(-0.3)), DADX, dict(mouth='shock', eyes='wide', sweat=True), t)
    c = dict(eye=(0.4, 6.0, 8.6), target=(0.6, 4.3, -5), fov=40)
    ov = [C.banner_ov(t, 'B', 'I know about the turkey')]
    if sec: ov.append(st('HAVING SECONDS', t, d * 0.55, bg=(46, 139, 58), size=100, y=1440))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1690)

def s_dog(t, d, G):
    sg = t / d
    items = dining(t)
    big = M(T(-0.6, 0, -2.0), Ry(0.35), S(1.7))
    items += dog(big, t)
    hv = math.sin(t * 3) * 0.12
    items += [cyl(M(T(1.0, 5.3 + hv, -0.4), Rz(1.2), S(0.4, 1.4, 0.4)), hexc('b0553a'))]
    win = sg > 0.45
    if win:
        rng = random.Random(5)
        for i in range(40):
            y = 9 - ((t * 3 + rng.uniform(0, 9)) % 9)
            items.append(box(M(T(rng.uniform(-4, 4), y, rng.uniform(-4, 1)), Rz(t * 3 + i), S(0.2, 0.2, 0.03)), [hexc('e85d8a'), hexc('f2c94c'), hexc('2f7de0')][i % 3], 0.4, 0))
    c = dict(eye=(0.6, 4.6, 11.0), target=(0.1, 3.2, -1.5), fov=38)
    ov = [tag('THE DOG', 170)]
    if not win: ov.append(sub('"SAUSAGE"', t, d * 0.1, 90))
    else: ov.append(st('WINNER', t, d * 0.45, bg=(230, 150, 20), size=140, y=1440))
    if sg > 0.72: ov.append(tag('YOUR TURN...', 1590, dark=True, size=56))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1730)

SHOTS = [
    dict(say="[n] Say it using only your eyes. [up] Christmas dinner edition.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(0.02, 'boom', 0.5), (d * 0.6, 'whoosh', 0.5)]),
    dict(say="[n] Mum. [flat] Help me. They're staying till Tuesday.", fn=s_mum, music=1.0,
         sfx=lambda d, v: [(0.05, 'snap', 0.5), (d * 0.25, 'pop', 0.5)]),
    dict(say="[n] Grandad. [flat] I'm awake.", fn=s_grandad, music=0.7, pad=0.4,
         sfx=lambda d, v: [(0.05, 'snap', 0.5), (d * 0.35, 'scratch', 0.4)]),
    dict(say="[n] Dad. [whisper] I dropped the turkey. [flat] It's on the floor.", fn=s_dad, music=0.8, pad=0.3,
         sfx=lambda d, v: [(0.05, 'snap', 0.5), (d * 0.62, 'thud', 0.8)]),
    dict(say="[up] Now Nan. You choose. [n] A, lovely jumper. B, I know about the turkey. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, she loves Dad's jumper. [flat] She's lying.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.6, 'buzz', 0.4)]),
    dict(say="[n] If you picked B, she saw everything. [flat] She's having seconds.", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'ding', 0.5)]),
    dict(say="[n] The dog wants one sausage. [up] The dog wins. [n] Your turn,", fn=s_dog, music=1.0, pad=0.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.5), (d * 0.45, 'cheer', 0.6)]),
]
