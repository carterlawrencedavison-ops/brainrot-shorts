"""Short 210 — 'In this town, if you fall asleep before midnight on New Year's Eve, you sleep for the whole year.'
Mr Hale nodded off in 2023 (we still do his register); the postman's been asleep since March (we deliver our own letters).
Zac (9) falls asleep at nine every night, even in the bath. Mum's plan, Operation Stay Awake: fizzy pop at ten, Nan's loud music at eleven,
Dad's star jumps at 11:50. 11:59, his eyes close... Grandad whispers 'the fireworks are starting'. He made it. Grandad didn't (see you in 2028).
'Could you stay awake?' ~46s story, original voice. Chat batch 2026-12-29 for 30 Dec.
Reusable: zz(x, y) sleep tag, postbag(h), letters on a doorstep, star-jump pose, speaker(m, t) loud speaker with notes."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, NAN, DAD, MUM
from v17 import pop, HALE, classroom, class_env, kids, DESKS
from v21 import GRANDAD
from v96 import terrace
from v187 import bathroom
from v169 import rocket, FCOL
from v180 import clock_img
from v192 import cap, nye_room, night_env, phat

OUTFILE = 'Short 210 - In This Town Fall Asleep Sleep All Year.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2100; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'twenty twenty three.': '2023.', 'nine.': '9.', "Ten o'clock,": '10pm,', 'Eleven,': '11pm,', 'Eleven fifty,': '11:50,', 'Eleven fifty nine.': '11:59.'}
HIGHLIGHT = ['asleep', 'year.', 'zac.', 'bath.', 'plan.', 'jumps', 'closing.', 'fireworks', 'it!', "didn't."]

ZAC = dict(skin=SKIN3, shirt=hexc('3a8a5a'), sleeve=hexc('3a8a5a'), pants=hexc('2f3a4a'), hair=(hexc('111111'), 'flat'), scale=0.78, seed=2101)
POST = dict(skin=SKIN, shirt=hexc('c8323a'), sleeve=hexc('c8323a'), pants=hexc('2a2a3a'), hat=('cap', hexc('c8323a')), seed=2102)
SLEEP = dict(mouth='open', eyes='closed', hpitch=0.35, larm=(0.1, 0.05), rarm=(0.1, 0.05))

def zz(x=760, y=620):
    return (ui.label_tag('Z z z', bg=(255, 255, 255), size=60), x, y)

def postbag(h):
    return [box(M(h, T(0.3, -0.9, 0.3), S(1.0, 1.0, 0.5)), hexc('8a5a2a'), 0.1, 0.1)]

def letters(x, z, n=9):
    r = random.Random(4)
    return [box(M(T(x + r.uniform(-1.2, 1.2), 0.05 + 0.04 * i, z + r.uniform(-0.5, 0.5)), Ry(r.uniform(-0.6, 0.6)), S(0.9, 0.05, 0.6)), WHITE, 0.1, 0) for i in range(n)]

def speaker(m, t):
    k = 1 + 0.08 * abs(math.sin(t * 12))
    return [box(M(m, T(0, 1.4, 0), S(1.6, 2.8, 1.2)), (0.12, 0.12, 0.14), 0.2, 0.1), cyl(M(m, T(0, 2.1, 0.62), Rx(math.pi / 2), S(0.9 * k, 0.1, 0.9 * k)), (0.3, 0.3, 0.32), 0.4),
            cyl(M(m, T(0, 0.8, 0.62), Rx(math.pi / 2), S(0.5 * k, 0.1, 0.5 * k)), (0.3, 0.3, 0.32), 0.4)]

def fcam(pts, side=0.06, up=0.14, fov=44, m=1.25, h=7.0, lift=0.0):
    return frame_cam(pts, (side, up, 1), fov=fov, margin=m, height=h, lift=lift)

def s1(t, d, G):
    sg = t / d
    items = terrace(t, 2, z=-6, lit=True) + snow(t, (0, 0, 0), 40, 14)
    for i, x in enumerate((-4.5, -1.5, 1.5, 4.5)):
        items += character(M(T(x, 0, 0.8 + (i % 2)), Ry(0.2 * math.sin(i))), dict(folkish(i)), dict(SLEEP) if i % 2 else dict(mouth='smile', eyes='open'), t)
    c = fcam([(-5.2, 0, 0.8), (5.2, 0, 1.8)], 0.05, 0.18, 48, 1.05, 9.5)
    ov = [(ui.label_tag('IN THIS TOWN...', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 380)]
    if sg > 0.4: ov.append((ui.stamp('ASLEEP BEFORE MIDNIGHT = ASLEEP ALL YEAR', bg=(60, 40, 140), size=54), 540, 500, 1.0, pop(t, d * 0.4)))
    return dict(items=items, cam=c, env=env(NIGHT, lights=[((0, 7, 8), (1.0, 0.82, 0.6), 26)], shadow_center=(0, 2, 1), shadow_size=24), ov=ov, cap_y=1500)

def folkish(i):
    from v53 import folk
    return folk(80 + i)

def s2(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t)
    items += character(M(T(0, 0, -6.2)), HALE, dict(SLEEP, lean=0.2), t)
    c = fcam([(-2.6, 0, -6.2), (2.6, 0, -3.2)], 0.0, 0.22, 44, 1.15, 6.6)
    ov = [(ui.stamp('MR HALE: ASLEEP SINCE 2023', bg=(122, 43, 58), size=66), 540, 400, 1.0, pop(t, 0.1)), zz(620, 560)]
    if sg > 0.55: ov.append((ui.label_tag('WE DO THE REGISTER', bg=(255, 255, 255), size=58), 540, 1320))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1560)

def s3(t, d, G):
    sg = t / d
    items = terrace(t, 1, z=-2, lit=False) + letters(-1.3, 1.6)
    items += character(M(T(-1.3, 0.3, 1.2)), POST, dict(SLEEP, lleg=-1.5, rleg=-1.5, jump=-0.15, rprop=postbag), t)
    items += [box(M(T(-1.3, 0.15, 1.1), S(2.4, 0.3, 1.0)), hexc('9a9aa0'), 0.1, 0.03)]
    c = fcam([(-3.0, 0, 1.2), (0.4, 0, 1.6)], 0.1, 0.16, 42, 1.25, 6.4)
    ov = [(ui.stamp('POSTMAN: ASLEEP SINCE MARCH', bg=(200, 35, 45), size=62), 540, 400, 1.0, pop(t, 0.1)), zz(720, 560)]
    return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(0, 2, 1), shadow_size=20), ov=ov, cap_y=1560)

def s4(t, d, G):
    sg = t / d
    tb = cap(G, 'bath', d * 0.8)
    if t < tb - 0.1:
        items = lounge(t) + character(M(T(0, 0, 3.4)), ZAC, dict(mouth='grin', eyes='happy') if sg < 0.45 else dict(SLEEP), t)
        c = fcam([(-1.2, 0, 3.4), (1.2, 0, 3.4)], 0.05, 0.12, 42, 1.3, 7.0)
        ov = [(ui.label_tag('ZAC, 9', bg=(255, 255, 255), size=60), 540, 400)]
        if sg > 0.45: ov += [(clock_img('21:00'), 540, 530), zz(720, 700)]
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1560)
    items = bathroom(t) + character(M(T(0, 0.45, -0.9)), ZAC, dict(SLEEP, lleg=-1.5, rleg=-1.5, jump=-0.4), t)
    c = dict(eye=(0.8, 7.2, 10.8), target=(0.0, 2.7, -0.8), fov=46)
    e = env(INDOOR, sun_col=(0.8, 0.82, 0.85), amb_sky=(0.6, 0.62, 0.66), amb_gnd=(0.35, 0.36, 0.4), shadow_center=(0, 2, -4), shadow_size=16)
    return dict(items=items, cam=c, env=e, ov=[(ui.label_tag('EVEN IN THE BATH', bg=(255, 255, 255), size=60), 540, 420), zz(700, 560)], cap_y=1560)

def s5(t, d, G):
    items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), MUM, dict(mouth='flat', eyes='open', brows='angry', larm=(1.0, 0.6), rarm=(1.6, 0.2)), t)
    c = fcam([(-1.3, 0, 3.6), (1.3, 0, 3.6)], 0.05, 0.12, 42, 1.3, 8.6)
    ov = [(ui.stamp('OPERATION STAY AWAKE', bg=(200, 35, 45), size=80), 540, 440, 1.0, pop(t, d * 0.3))] if t / d > 0.3 else []
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1560)

def s6(t, d, G):
    t11 = cap(G, '11pm', d * 0.33); t50 = cap(G, '11:50', d * 0.62)
    if t < t11 - 0.1:
        items = nye_room(t, nan_under=False) + character(M(T(0, 0, 3.6)), ZAC, dict(mouth='open', eyes='wide', rarm=(1.7, 0.2), rprop=lambda h: [cyl(M(h, T(0, 0.2, 0.4), S(0.4, 0.9, 0.4)), hexc('e84a2a'), 0.3)]), t)
        ov = [(clock_img('22:00'), 540, 420), (ui.label_tag('FIZZY POP', bg=(255, 255, 255), size=60), 540, 560)]
    elif t < t50 - 0.1:
        items = nye_room(t, nan_under=False) + speaker(M(T(-2.6, 0, 2.6)), t) + character(M(T(0.4, 0, 3.4)), ZAC, dict(mouth='shock', eyes='wide'), t)
        a = math.sin(t * 9)
        items += character(M(T(2.6, 0.2 * abs(a), 2.6), Ry(-0.4)), NAN, dict(mouth='grin', eyes='happy', larm=(2.4, 0.3 + 0.3 * a), rarm=(2.4, 0.3 - 0.3 * a)), t)
        ov = [(clock_img('23:00'), 540, 420), (ui.label_tag("NAN'S LOUD MUSIC", bg=(255, 255, 255), size=60), 540, 560)]
    else:
        jj = abs(math.sin(t * 7))
        items = nye_room(t, nan_under=False) + character(M(T(-1.2, 0, 3.6)), ZAC, dict(mouth='flat', eyes='tired'), t)
        items += character(M(T(1.6, 0.6 * jj, 3.2)), DAD, dict(mouth='open', eyes='wide', larm=(0.2 + 2.6 * jj, 0.3), rarm=(0.2 + 2.6 * jj, 0.3), lleg=0.3 * jj, rleg=-0.3 * jj, sweat=1.0), t)
        ov = [(clock_img('23:50'), 540, 420), (ui.label_tag('DAD: STAR JUMPS', bg=(255, 255, 255), size=60), 540, 560)]
    c = fcam([(-2.8, 0, 3.0), (2.8, 0, 3.0)], 0.05, 0.12, 44, 1.2, 8.4)
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1560)

def s7(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + couch(0.0, 3.0, hexc('3a4a6a'))
    items += character(M(T(0, 0.2, 3.2)), ZAC, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='tired' if sg < 0.6 else 'closed', hpitch=0.35 * sg, larm=(0.2, 0.1), rarm=(0.2, 0.1)), t)
    c = fcam([(-1.2, 0, 3.2), (1.2, 0, 3.2)], 0.05, 0.12, lerp(42, 34, ease(sg)), 1.3, 6.2)
    return dict(items=items, cam=c, env=night_env(t), ov=[(clock_img('23:59'), 540, 420)], cap_y=1560, vig=0.6 * sg)

def s8(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + couch(0.0, 3.0, hexc('3a4a6a'))
    items += character(M(T(0, 0.2, 3.2)), ZAC, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='closed', hpitch=0.35, larm=(0.2, 0.1), rarm=(0.2, 0.1)), t)
    items += character(M(T(2.3, 0, 2.6), Ry(-0.9)), GRANDAD, dict(mouth='open', eyes='open', lean=0.15, talk=0.4, larm=(0.6, 0.2), rarm=(1.2, 0.1)), t)
    c = fcam([(-1.0, 0, 3.2), (3.0, 0, 2.6)], 0.1, 0.12, 40, 1.3, 6.4)
    ov = [(ui.label_tag('"THE FIREWORKS ARE STARTING"', bg=(255, 255, 255), size=52), 540, 420)] if sg > 0.35 else []
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1560, vig=0.4)

def s9(t, d, G):
    sg = t / d
    td = cap(G, "didn't", d * 0.75)
    items = terrace(t, 2, z=-6, lit=True) + snow(t, (0, 0, 0), 30, 14)
    lights = []
    for i, (x, dt) in enumerate(((-5, 0.0), (0, 0.3), (5, 0.6), (-2.5, 0.9))):
        for k in range(3):
            it, li = rocket((x, 13.0, -9.0), t, dt + k * 1.6, FCOL[(i + k) % 5], h=5.0, r=3.8)
            items += it; lights += li
    if t < td - 0.1:
        items += character(M(T(0, 0, 2.0)), ZAC, dict(mouth='grin', eyes='wide', larm=(2.5, 0.5), rarm=(2.5, 0.5), jump=0.3 * abs(math.sin(t * 7))), t)
        c = dict(eye=(0.0, 2.4, 13.0), target=(0.0, 7.5, -2.0), fov=56)
        ov = [(ui.stamp('I MADE IT!', bg=(40, 160, 90), size=110), 540, 420, 1.0, pop(t, 0.1))]
        return dict(items=items, cam=c, env=env(NIGHT, lights=[((0, 7, 8), (1.0, 0.82, 0.6), 26)] + lights[:6], shadow_center=(0, 2, 1), shadow_size=24), ov=ov, cap_y=1780)
    items = nye_room(t, nan_under=False) + couch(0.0, 3.0, hexc('3a4a6a'))
    items += character(M(T(0, 0.2, 3.2)), dict(GRANDAD, head_extra=phat(hexc('e0a020'))), dict(SLEEP, lleg=-1.5, rleg=-1.5, jump=-0.15), t)
    c = fcam([(-1.4, 0, 3.2), (1.4, 0, 3.2)], 0.05, 0.12, 42, 1.3, 7.6)
    ov = [(ui.stamp('SEE YOU IN 2028, GRANDAD', bg=(60, 40, 140), size=70), 540, 430, 1.0, pop(t, td)), zz(740, 580)]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1560)

def s10(t, d, G):
    items = nye_room(t, nan_under=False) + couch(0.9, 3.0, hexc('3a4a6a'))
    items += character(M(T(-0.5, 0.2, 3.2)), dict(GRANDAD, head_extra=phat(hexc('e0a020'))), dict(SLEEP, lleg=-1.5, rleg=-1.5, jump=-0.15), t)
    items += character(M(T(2.3, 0.2, 3.2)), ZAC, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin', eyes='wide'), t)
    c = fcam([(-1.7, 0, 3.2), (3.5, 0, 3.2)], 0.05, 0.12, 42, 1.25, 7.0)
    ov = [(ui.stamp('COULD YOU STAY AWAKE?', bg=(200, 35, 45), size=80), 540, 430, 1.0, pop(t, 0.1))]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1560)

SHOTS = [
    dict(say="[n] In this town, if you fall asleep before midnight on New Year's Eve, you sleep for the whole year.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[flat] Mr Hale nodded off in twenty twenty three. We still do his register.", fn=s2, music=0.7),
    dict(say="[flat] The postman's been asleep since March. We deliver our own letters.", fn=s3, music=0.7),
    dict(say="[n] Me? I'm Zac. I fall asleep at nine. Every night. [flat] Even in the bath.", fn=s4),
    dict(say="[n] So this year, Mum made a plan.", fn=s5, music=0.9, sfx=lambda d, v: [(0.3 * d, 'boom', 0.5)]),
    dict(say="[n] Ten o'clock, fizzy pop. Eleven, Nan's loud music. [up] Eleven fifty, Dad does star jumps next to my head.", fn=s6, music=1.1),
    dict(say="[drama] Eleven fifty nine. [whisper] My eyes are closing.", fn=s7, music=0.3, pad=0.3),
    dict(say="[whisper] Then Grandad whispers, the fireworks are starting.", fn=s8, music=0.3),
    dict(say="[up] I made it! [flat] Grandad didn't.", fn=s9, music=1.2, sfx=lambda d, v: [(0.05, 'boom', 0.9), (0.3, 'cheer', 0.6)]),
    dict(say="[n] Could you stay awake till midnight?", fn=s10, pad=1.0, music=1.0),
]
