"""Short 84 — 'Last order day' / missed-the-delivery-cutoff trend, Dad edition. December 1st: Dad says 'plenty of time'. December 10th: still plenty of time (asleep). December 20th: last delivery day; Dad's asleep. December 23rd: Dad wakes up. Panic. YOU CHOOSE Mum's present: A the petrol station (a windscreen scraper, a scratch card and a meal deal; she wins ten pounds, she's thrilled) or B he makes it himself (a portrait of Mum out of pasta; it looks like Grandad; she hangs it up anyway). Dad swears next year he'll start early. 'Next year,' loops into 'December the first. Dad says, plenty of time.' ~29s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, MUM, DAD
from v19 import pop
from v64 import tag, st
from v21 import GRANDAD

OUTFILE = 'Short 84 - Dad Missed the Delivery Cutoff.mp4'
HOOK = None
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 840; HANDHELD = True; GRADE = True
CAP_FIX = {'December the first.': 'December 1st.', 'December the tenth.': 'December 10th.', 'December the twentieth.': 'December 20th.',
           'December the twenty-third.': 'December 23rd.', 'ten pounds.': '£10.'}
HIGHLIGHT = ['time.', 'asleep.', 'day.', 'panic.', 'a,', 'b,', 'deal.', 'thrilled.', 'pasta.', 'grandad.', 'anyway.', 'early.', 'year,']

DADP = dict(DAD, shirt=hexc('3a5a8a'), sleeve=hexc('3a5a8a'), stripe=hexc('e8e8f0'))
MUMX = dict(MUM, hat=('santa', hexc('d42a2a')))
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.75)

def cal_ov(txt, t=None, t0=0.0, col=(200, 30, 40)):
    return (ui.stamp(txt, bg=col, size=110, rot=-3), 540, 360, 1.0, pop(t, t0) if t is not None else 1.0)

def sofa_scene(t, pose, extra=None):
    items = lounge(t, tree=True, fire=True) + couch(0, -1.5)
    items += character(M(T(0.6, 0.55, -1.1)), DADP, dict(SIT, **pose), t)
    return items

def cam_sofa():
    return frame_cam([(-2.8, 0, -1.1), (2.8, 0, -1.1)], (0.0, 0.25, 1), fov=38, margin=1.05, height=4.2)

def phone_hand(hand):
    return [box(M(hand, T(0, 0.2, 0.5), S(0.55, 0.95, 0.1)), (0.1, 0.1, 0.12), 0, 0.03), box(M(hand, T(0, 0.2, 0.56), S(0.45, 0.8, 0.02)), (0.3, 0.6, 1.0), 0.9, 0)]

def s_dec1(t, d, G):
    items = sofa_scene(t, dict(mouth='grin', eyes='happy', larm=(1.8, 0.6), rarm=(0.5, -0.3)))
    c = cam_sofa()
    ov = [cal_ov('DEC 1', t, 0.0)]
    if t / d > 0.35: ov.append(st('"PLENTY OF TIME"', t, d * 0.35, bg=(46, 139, 58), size=80, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def s_dec10(t, d, G):
    items = sofa_scene(t, dict(mouth='open', eyes='closed', hroll=0.3, larm=(0.2, 0.4), rarm=(0.2, -0.4)))
    c = cam_sofa()
    ov = [cal_ov('DEC 10', t, 0.0, col=(230, 120, 20)), (ui.label_tag('Z' * (1 + int(t * 2) % 3), bg=(250, 250, 252), fg=(20, 20, 20), size=50), 700, 760)]
    if t / d > 0.3: ov.append(st('STILL PLENTY', t, d * 0.3, bg=(46, 139, 58), size=90, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def s_dec20(t, d, G):
    sg = t / d
    items = sofa_scene(t, dict(mouth='open', eyes='closed', hroll=-0.3, larm=(0.2, 0.4), rarm=(0.6, -0.4), rprop=phone_hand))
    c = cam_sofa()
    ov = [cal_ov('DEC 20', t, 0.0, col=(30, 30, 40))]
    if sg > 0.2: ov.append((ui.label_tag('LAST ORDER DAY FOR CHRISTMAS!', bg=(255, 255, 255), fg=(200, 30, 40), size=44), 540, 1260, 1.0, pop(t, d * 0.2)))
    if sg > 0.6: ov.append(st('DAD: ASLEEP', t, d * 0.6, bg=(30, 30, 40), size=90, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def s_dec23(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True) + couch(0, -1.5)
    run = sg > 0.35
    if not run:
        items += character(M(T(0.6, 0.55, -1.1)), DADP, dict(SIT, mouth='shock', eyes='wide', larm=(2.6, 0.5), rarm=(2.6, -0.5)), t)
    else:
        x = lerp(0.6, -4.0, (sg - 0.35) / 0.65)
        items += character(M(T(x, 0, 1.0), Ry(-0.7)), DADP, dict(mouth='shock', eyes='wide', walk=1.0, phase=t * 18, larm=(2.4, 1.1), rarm=(2.4, -1.1)), t)
    c = frame_cam([(-4.0, 0, 0.0), (2.8, 0, -1.1)], (0.0, 0.25, 1), fov=38, margin=1.05, height=4.6)
    ov = [cal_ov('DEC 23', t, 0.0, col=(200, 30, 40))]
    if sg > 0.35: ov.append(st('PANIC', t, d * 0.35, bg=(200, 30, 40), size=130, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.5 if sg > 0.35 else 0, flash=0.3 if 0.33 < sg < 0.38 else 0, flash_col=(1, 0.2, 0.2), cap_y=1740)

def s_choice(t, d, G):
    items = lounge(t, tree=True, fire=True)
    items += character(M(T(0, 0, 0.0)), DADP, dict(mouth='shock', eyes='wide', larm=(1.6, 0.6), rarm=(1.6, -0.6)), t)
    c = frame_cam([(-2.2, 0, 0.0), (2.2, 0, 0.0)], (0.0, 0.15, 1), fov=38, margin=1.7, height=4.8, lift=-2.6)
    ov = [tag("MUM'S PRESENT"), C.choice_ov(t, d, "Dad's only option...", 'The petrol station', 'Make it himself', t_count=(d - 2.0) / d, step=0.45, y=1400)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1830)

def scraper(m):
    return [box(M(m, S(1.4, 0.15, 0.9)), hexc('2f7de0')), box(M(m, T(0, 0, -0.9), S(0.3, 0.2, 1.2)), hexc('222222'))]

def meal_deal(m):
    return [box(M(m, T(-0.7, 0.3, 0), S(1.0, 0.6, 0.6)), hexc('f2e0b0')), cyl(M(m, T(0.5, 0.6, 0), S(0.5, 1.2, 0.5)), hexc('d42a2a')),
            box(M(m, T(1.4, 0.35, 0), S(0.6, 0.7, 0.3)), hexc('f2c94c'))]

def s_A(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True)
    items += dining_table(0, -1.0, w=7, d=2.4)
    items += scraper(M(T(-2.0, 3.4, -0.6))) + meal_deal(M(T(0.8, 3.25, -0.6)))
    items += [box(M(T(-0.6, 3.33, -0.2), S(0.9, 0.04, 0.6)), hexc('c0c0d0'), 0.2, 0)]
    win = sg > 0.55
    items += character(M(T(0, 0, -3.4)), MUMX, dict(mouth='grin' if win else 'flat', eyes='happy' if win else 'open',
                       larm=(0.9, 1.1) if win else (0.5, 0.3), rarm=(0.9, -1.1) if win else (0.5, -0.3), jump=0.4 * abs(math.sin(t * 8)) if win else 0), t)
    c = frame_cam([(-3.0, 0, -3.4), (3.0, 0, -0.6)], (0.0, 0.3, 1), fov=38, margin=1.1, height=5.0)
    ov = [C.banner_ov(t, 'A', 'The petrol station')]
    if sg > 0.25: ov.append(tag('SCRAPER + SCRATCH CARD + MEAL DEAL', 1560, dark=True, size=40))
    if win: ov.append(st('WON £10!', t, d * 0.55, bg=(46, 139, 58), size=110, y=1400))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1760)

def pasta_portrait(m):
    out = [box(M(m, S(4.0, 5.0, 0.2)), hexc('8a5a30')), box(M(m, T(0, 0, 0.11), S(3.5, 4.5, 0.02)), (0.95, 0.93, 0.86))]
    rng = random.Random(4)
    # head outline in pasta + white 'hair' (accidentally Grandad)
    for i in range(22):
        a = i / 22 * 2 * math.pi
        out.append(box(M(m, T(math.cos(a) * 1.1, 0.2 + math.sin(a) * 1.4, 0.15), Rz(a), S(0.35, 0.14, 0.08)), hexc('f2c94c'), 0, 0.03))
    for i in range(12):
        out.append(box(M(m, T(-1.0 + i * 0.18, 1.6 + rng.uniform(-0.1, 0.15), 0.16), Rz(rng.uniform(-1, 1)), S(0.3, 0.12, 0.08)), WHITE, 0, 0.03))
    for s in (-1, 1):
        out.append(ball(M(m, T(0.4 * s, 0.4, 0.16), S(0.25)), hexc('f2c94c')))
    out.append(box(M(m, T(0, -0.5, 0.16), S(0.9, 0.12, 0.08)), hexc('d42a2a'), 0, 0.03))
    out.append(box(M(m, T(0, -0.25, 0.16), S(1.0, 0.18, 0.08)), WHITE, 0, 0.03))  # moustache
    return out

def s_B(t, d, G):
    sg = t / d
    items = lounge(t, tree=False, fire=True)
    items += pasta_portrait(M(T(-1.5, 6.2, -10.4)))
    items += character(M(T(-4.6, 0, -6.0), Ry(0.5)), MUMX, dict(mouth='smile' if sg > 0.6 else 'flat', eyes='happy' if sg > 0.6 else 'open'), t)
    items += character(M(T(2.0, 0, -6.0), Ry(-0.5)), GRANDAD, dict(mouth='flat', eyes='wide' if sg > 0.4 else 'open'), t)
    c = frame_cam([(-5.6, 0, -6.0), (3.0, 0, -6.0)], (0.0, 0.12, 1), fov=40, margin=0.95, height=7.5)
    ov = [C.banner_ov(t, 'B', 'Make it himself')]
    if sg > 0.4: ov.append(st('IT LOOKS LIKE GRANDAD', t, d * 0.4, bg=(30, 30, 40), size=70, y=1400))
    if sg > 0.7: ov.append(tag('HUNG UP ANYWAY', 1560, dark=True, size=56))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1760)

def s_end(t, d, G):
    sg = t / d
    items = sofa_scene(t, dict(mouth='grin', eyes='happy', rarm=(2.8, -0.2), larm=(0.4, 0.4)))
    c = cam_sofa()
    ov = [tag('DAD, EVERY YEAR')]
    if sg > 0.2: ov.append(st('"NEXT YEAR I\'LL START EARLY"', t, d * 0.2, bg=(46, 139, 58), size=58, y=1440))
    if sg > 0.65: ov.append(tag('NEXT YEAR...', 1590, dark=True, size=56))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1760)

SHOTS = [
    dict(say="[n] December the first. [flat] Dad says, plenty of time.", fn=s_dec1, music=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.5), (d * 0.35, 'ding', 0.4)]),
    dict(say="[n] December the tenth. [flat] Still plenty of time.", fn=s_dec10, music=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.5)]),
    dict(say="[n] December the twentieth. [up] Last delivery day. [flat] Dad's asleep.", fn=s_dec20, music=0.8,
         sfx=lambda d, v: [(0.05, 'pop', 0.5), (d * 0.2, 'notif', 0.6), (d * 0.6, 'scratch', 0.5)]),
    dict(say="[hype] December the twenty-third. [drama] Dad wakes up. Panic.", fn=s_dec23, music=1.2,
         sfx=lambda d, v: [(0.05, 'boom', 0.6), (d * 0.35, 'buzz', 0.5), (d * 0.4, 'whoosh', 0.5)]),
    dict(say="[q] Mum's present. You choose. [n] A, the petrol station. B, he makes it himself. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, Mum gets a scraper, a scratch card and a meal deal. [flat] She wins ten pounds. She's thrilled.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'cash', 0.6), (d * 0.57, 'cheer', 0.4)]),
    dict(say="[n] If you picked B, he makes a portrait of Mum. Out of pasta. [flat] It looks like Grandad. She hung it up anyway.", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'scratch', 0.5), (d * 0.7, 'ding', 0.4)]),
    dict(say="[n] Dad swears he'll start early next year. [flat] Next year,", fn=s_end, music=0.8, pad=0.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.65, 'whoosh', 0.4)]),
]
