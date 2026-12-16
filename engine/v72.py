"""Short 72 — 'Boss vs New Guy' skit trend, North Pole edition: first day at the North Pole; Santa says 'new guy, wrap this'; he wraps it, and the table. 'Check the naughty list': he's on it, twice. YOU CHOOSE the last test, who gets the first present: A the naughtiest kid in town (gets a pony; Santa's raging) or B Santa (he wraps Santa, with Santa inside). End of the day: 'you're the boss now'; tomorrow Santa's the new guy, and it's his... first day at the North Pole. ~28s loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from lib4 import SANTA
from v19 import pop
from v64 import tag, st, folk, street, day_env

OUTFILE = 'Short 72 - Boss vs New Guy North Pole.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 720; HANDHELD = True; GRADE = True
CAP_FIX = {'Twice.': 'x2.'}
HIGHLIGHT = ['new', 'guy,', 'guy.', 'table.', 'twice.', 'a,', 'b,', 'pony.', 'raging.', 'inside.', 'boss', 'first', 'day']

ELF = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), pants=hexc('d42a2a'), shoes=hexc('2e8b3a'), stripe=hexc('f2c94c'),
           hair=(hexc('d9a441'), 'flat'), hat=('santa', hexc('2e8b3a')), scale=0.75, seed=721)
ELF_BOSS = dict(ELF, hat=('santa', hexc('d42a2a')), stripe=WHITE)
SANTA_NEW = dict(SANTA, hat=('santa', hexc('2e8b3a')))
KID = dict(skin=SKIN2, shirt=hexc('22222a'), sleeve=hexc('22222a'), pants=hexc('3a3f4a'), hair=(hexc('111111'), 'spiky'), hat=('backcap', hexc('d42a2a')), scale=0.75, seed=722)

def workshop(t, table_wrapped=False):
    items = room(floor=hexc('8a5a3a'), wall=hexc('b5793f'), wall2=hexc('a36a35'), w=28, d=22, h=18)
    for i in range(-3, 4):
        items.append(box(M(T(i * 4.0, 9, -10.7), S(0.25, 18, 0.1)), hexc('8a5a2b'), 0, 0))
    for r in range(2):
        items.append(box(M(T(-6.5, 6.0 + r * 3.0, -10.0), S(9, 0.3, 1.4)), hexc('6b4430')))
        for k in range(5):
            items += gift(M(T(-10 + k * 1.8, 7.0 + r * 3.0, -10.0)), hexc(['d42a2a', '2e8b3a', '3a6ec8', 'f2c94c', '9b59d0'][(k + r) % 5]), s=1.3)
    items += [box(M(T(7.0, 7.5, -10.7), S(6, 2.2, 0.1)), hexc('f5f5f5'), 0.1, 0.2)]
    items += tree_pine(10.5, -8.0, 0.9, lights=True, t=t, star=True)
    # workbench
    if table_wrapped:
        items += [box(M(T(0, 1.7, -3.0), S(6.4, 3.4, 3.4)), hexc('d42a2a'), 0, 0.1),
                  box(M(T(0, 1.7, -3.0), S(0.6, 3.45, 3.45)), hexc('f2c94c'), 0.1, 0.02),
                  box(M(T(0, 1.7, -3.0), S(6.45, 0.6, 3.45)), hexc('f2c94c'), 0.1, 0.02),
                  ball(M(T(0, 3.6, -3.0), S(1.1, 0.6, 0.6)), hexc('f2c94c'), 0.1)]
    else:
        items += [box(M(T(0, 3.1, -3.0), S(6, 0.4, 3)), hexc('8a5a2b')), box(M(T(-2.6, 1.45, -3.0), S(0.4, 2.9, 2.6)), hexc('6b4430')),
                  box(M(T(2.6, 1.45, -3.0), S(0.4, 2.9, 2.6)), hexc('6b4430'))]
    return items

def ws_env(t):
    return env(INDOOR, sun_dir=(0.3, -1, -0.4), sun_col=(0.8, 0.72, 0.6), amb_sky=(0.55, 0.5, 0.45), amb_gnd=(0.3, 0.22, 0.16),
               lights=[((6, 8, -4), (1.1, 0.75, 0.4), 18)], shadow_center=(0, 2, -3), shadow_size=22)

def duo_cam(k=0.0):
    return frame_cam([(-2.4, 0, -0.5), (2.2, 0, 0.0)], (0.0, 0.15, 1), fov=42 - 4 * k, margin=1.35, height=7.0)

def boss_new():
    return (ui.label_tag('BOSS vs NEW GUY', bg=(212, 42, 42), fg=(255, 255, 255), size=52), 540, 300)

def scroll_prop(hand):
    return [box(M(hand, T(0, -1.0, 0.5), S(1.2, 2.8, 0.06)), hexc('f5ecd0'), 0.1, 0.02),
            cyl(M(hand, T(0, 0.4, 0.5), Rz(math.pi / 2), S(0.25, 1.4, 0.25)), hexc('c8a070'))]

def s_open(t, d, G):
    sg = t / d
    items = workshop(t)
    items += gift(M(T(0.6, 3.9, -3.0)), hexc('3a6ec8'), s=1.2)
    items += character(M(T(-2.4, 0, -0.5), Ry(0.45)), SANTA, dict(mouth='flat', eyes='open', rarm=(1.6, -0.6), talk=1.0 if sg > 0.45 else 0), t)
    items += character(M(T(2.2, 0, 0.0), Ry(-0.45)), ELF, dict(mouth='flat', eyes='wide', larm=(0.4, 0.3), rarm=(0.4, -0.3)), t)
    c = duo_cam(ease(sg))
    ov = [boss_new(), st('DAY 1', t, 0.15, bg=(30, 30, 40), size=110, y=470)]
    if sg > 0.5: ov.append(tag("'NEW GUY, WRAP THIS'", 1500, dark=True))
    return dict(items=items, cam=c, env=ws_env(t), ov=ov, cap_y=1700)

def s_wrap(t, d, G):
    sg = t / d
    wrapped = sg > 0.4
    items = workshop(t, table_wrapped=wrapped)
    if not wrapped:
        items += gift(M(T(0.6, 3.9, -3.0)), hexc('3a6ec8'), s=1.2)
    items += character(M(T(-2.4, 0, -0.5), Ry(0.45)), SANTA, dict(mouth='shock' if wrapped else 'flat', eyes='wide' if wrapped else 'open'), t)
    items += character(M(T(2.2, 0, 0.0), Ry(-0.45)), ELF, dict(mouth='grin', eyes='happy', larm=(2.6, 1.3), rarm=(2.6, -1.3), jump=0.4 * abs(math.sin(t * 8)) if wrapped else 0), t)
    c = duo_cam(0.5)
    ov = [boss_new()]
    if wrapped: ov.append(st('WRAPPED: THE TABLE', t, d * 0.4, bg=(212, 42, 42), size=78, y=1420))
    return dict(items=items, cam=c, env=ws_env(t), ov=ov, cap_y=1700)

def s_list(t, d, G):
    sg = t / d
    items = workshop(t)
    items += character(M(T(-2.4, 0, -0.5), Ry(0.45)), SANTA, dict(mouth='flat', eyes='tired', larm=(0.2, 0.4)), t)
    items += character(M(T(2.2, 0, 0.0), Ry(-0.2)), ELF, dict(mouth='shock' if sg > 0.45 else 'flat', eyes='wide', larm=(1.6, 0.3), rarm=(1.6, -0.3), lprop=scroll_prop), t)
    c = duo_cam(0.8)
    ov = [tag('THE NAUGHTY LIST')]
    if sg > 0.45: ov.append(st('NEW GUY', t, d * 0.45, size=110, y=1360))
    if sg > 0.7: ov.append(st('x2', t, d * 0.7, bg=(30, 30, 40), size=110, y=1540, rot=6))
    return dict(items=items, cam=c, env=ws_env(t), ov=ov, cap_y=1760)

def s_choice(t, d, G):
    items = workshop(t)
    items += character(M(T(-2.4, 0, -0.5), Ry(0.45)), SANTA, dict(mouth='flat', eyes='open', larm=(1.0, 0.6), rarm=(1.0, -0.6)), t)
    items += character(M(T(2.2, 0, 0.0), Ry(-0.45)), ELF, dict(mouth='flat', eyes='wide'), t)
    c = duo_cam(0.3)
    ov = [tag('LAST TEST'), C.choice_ov(t, d, 'Who gets the first present?', 'Naughtiest kid in town', 'Santa', t_count=(d - 2.0) / d, step=0.45, y=1340)]
    return dict(items=items, cam=c, env=ws_env(t), ov=ov, cap_y=1800)

def pony(m, t):
    c = hexc('f2f2f2'); dk = hexc('c8a070')
    out = [box(M(m, T(0, 2.4, 0), S(1.6, 1.4, 3.4)), c, 0, 0.2)]
    for sx in (-0.5, 0.5):
        for sz in (-1.2, 1.2):
            out.append(box(M(m, T(sx, 0.85, sz), S(0.45, 1.7, 0.45)), c))
    hd = M(m, T(0, 3.6, 1.9), Rx(-0.4))
    out += [box(M(hd, S(1.0, 1.6, 1.1)), c, 0, 0.2), box(M(hd, T(0, 0.9, -0.5), S(0.3, 1.2, 0.5)), dk)]
    out += [box(M(hd, T(sx, 0.3, 0.56), S(0.18, 0.18, 0.05)), (0.05, 0.05, 0.05)) for sx in (-0.25, 0.25)]
    out.append(box(M(m, T(0, 2.6, -1.9), Rx(0.5 + 0.3 * math.sin(t * 6)), S(0.3, 1.4, 0.3)), dk))
    return out

def s_A(t, d, G):
    sg = t / d
    items = street(t, 40)
    items += character(M(T(-2.6, 0, 0.4), Ry(0.35)), KID, dict(mouth='grin', eyes='happy', larm=(2.8, 0.6), rarm=(2.8, -0.6), jump=0.5 * abs(math.sin(t * 7))), t)
    items += pony(M(T(0.6, 0, -0.8), Ry(-0.9)), t)
    items += character(M(T(3.2, 0, 0.8), Ry(-0.5)), SANTA, dict(mouth='open', eyes='wide', larm=(2.2, 1.4), rarm=(2.2, -1.4), talk=1.0), t)
    c = frame_cam([(-2.6, 0, 0.4), (3.2, 0, 0.8)], (0.0, 0.12, 1), fov=40, margin=1.3, height=7.0)
    ov = [C.banner_ov(t, 'A', 'Naughtiest kid in town')]
    if sg > 0.3: ov.append(st('A PONY', t, d * 0.3, bg=(230, 160, 30), size=100, y=1380))
    if sg > 0.65: ov.append(tag("SANTA: RAGING", 1560, dark=True))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.3 if sg > 0.65 else 0, cap_y=1720)

def s_B(t, d, G):
    sg = t / d
    items = workshop(t)
    s = 3.6
    items += [box(M(T(-1.2, s / 2, -2.0), S(s, s, s)), hexc('3a6ec8'), 0, 0.1),
              box(M(T(-1.2, s / 2, -2.0), S(0.5, s + 0.05, s + 0.05)), hexc('f2c94c'), 0.1, 0.02),
              box(M(T(-1.2, s / 2, -2.0), S(s + 0.05, s + 0.05, 0.5)), hexc('f2c94c'), 0.1, 0.02)]
    items += character(M(T(-1.2, 0.0, -2.0), Ry(0.2)), SANTA, dict(mouth='flat', eyes='tired', larm=(0, 0), rarm=(0, 0)), t)
    items += character(M(T(2.4, 0, 0.0), Ry(-0.45)), ELF, dict(mouth='grin', eyes='happy', larm=(2.6, 1.3), rarm=(2.6, -1.3)), t)
    c = frame_cam([(-1.2, 0, -2.0), (2.4, 0, 0.0)], (0.0, 0.15, 1), fov=40, margin=1.35, height=7.2)
    ov = [C.banner_ov(t, 'B', 'Santa')]
    if sg > 0.45: ov.append(st('WITH SANTA INSIDE', t, d * 0.45, size=76, y=1420))
    return dict(items=items, cam=c, env=ws_env(t), ov=ov, cap_y=1720)

def s_swap(t, d, G):
    sg = t / d
    swapped = sg > 0.4
    items = workshop(t)
    items += [box(M(T(-5.0, 1.4, -1.6), S(3.6, 2.8, 2.6)), hexc('d42a2a'), 0, 0.2), box(M(T(-5.0, 4.0, -2.7), S(3.6, 3.8, 0.5)), hexc('d42a2a'), 0, 0.2)]
    if swapped:
        items += character(M(T(-5.0, 1.4, -1.2), Ry(0.2)), ELF_BOSS, dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='grin', eyes='happy', larm=(0.9, 0.5), rarm=(0.9, -0.5)), t)
        items += character(M(T(0.0, 0, 0.6), Ry(-0.3)), SANTA_NEW, dict(mouth='flat', eyes='wide'), t)
    else:
        items += character(M(T(-3.8, 0, 0.8), Ry(0.4)), SANTA, dict(mouth='smile', eyes='open', rarm=(1.4, -0.4), talk=1.0), t)
        items += character(M(T(0.4, 0, 0.6), Ry(-0.4)), ELF, dict(mouth='shock', eyes='wide'), t)
    c = frame_cam([(-5.0, 0, -1.2), (0.4, 0, 0.6)], (0.0, 0.15, 1), fov=40, margin=1.3, height=7.0)
    ov = [tag("'YOU'RE THE BOSS NOW'") if not swapped else tag('TOMORROW')]
    if swapped and sg > 0.55: ov.append(st("SANTA'S THE NEW GUY", t, d * 0.55, bg=(46, 139, 58), size=70, y=1420))
    return dict(items=items, cam=c, env=ws_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[flat] First day at the North Pole. [n] Santa says, new guy, wrap this.", fn=s_open, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.4), (0.15, 'pop', 0.4), (d * 0.5, 'ding', 0.4)]),
    dict(say="[n] He wraps it. [flat] He also wraps the table.", fn=s_wrap, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'pop', 0.6)]),
    dict(say="[n] Check the naughty list. [flat] He's on it. Twice.", fn=s_list, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'buzz', 0.5), (d * 0.7, 'buzz', 0.5)]),
    dict(say="[q] Last test. Who gets the first present? You choose. [n] A, the naughtiest kid in town. B, Santa. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, the naughty kid gets a pony. [flat] Santa's raging.", fn=s_A, music=1.1,
         sfx=lambda d, v: [(0.05, 'cheer', 0.5), (d * 0.3, 'ding', 0.5), (d * 0.65, 'boom', 0.5)]),
    dict(say="[n] If you picked B, he wraps Santa. [flat] With Santa inside.", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.45, 'thud', 0.5)]),
    dict(say="[n] End of the day, Santa says, you're the boss now. [flat] Tomorrow, Santa's the new guy. [n] It's his", fn=s_swap, music=0.9, pad=0.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.4, 'whoosh', 0.5), (d * 0.55, 'pop', 0.5)]),
]
