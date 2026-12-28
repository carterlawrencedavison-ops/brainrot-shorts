"""Short 192 — 'The most 6 7 night ever': 2026 to 2027 = six, seven. My little brother has practised the 6 7 hands all year for midnight on New Year's Eve
(trend: '2026 to 2027' 6-7 countdown; plus the '12 grapes under the table' NYE trend for Nan). YOU CHOOSE: shout 'happy new year' or 'SEVEN'. ~38s, original voice.
Chat batch 2026-12-28. Reusable: phat (party hat head_extra), hands(t, k) 6 7 hands pose, nye_room, gtable (tall table Nan fits under), grapes bowl prop, bath scene, cake, street_fw (terrace + fireworks)."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, DAD, MUM, NAN
from v21 import THEO, GRANDAD
from v17 import pop
from v149 import tv
from v169 import rocket, FCOL
from v96 import terrace
from v123 import dg, SPOT
from v180 import clock_img
from v187 import bathroom
from v53 import folk

OUTFILE = 'Short 192 - The Most 6 7 Night Ever.mp4'
HOOK = 'THE MOST 6 7 NIGHT EVER'
HOOK_BG = (60, 40, 140)
MUSIC = 'party'; BPM = 126; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1920; HANDHELD = True; GRADE = True
CAP_FIX = {'Twenty twenty six': '2026', 'twenty twenty six': '2026', 'twenty twenty seven': '2027', 'Twenty twenty seven': '2027',
           'twenty sixty seven': '2067', 'Six. Seven.': '6. 7.', 'six seven': '6 7', 'Eleven fifty nine.': '11:59.', 'twelve grapes': '12 grapes'}
HIGHLIGHT = ['67', '6', '7.', 'seven!', 'seven?', 'theo', '2027', '2067', 'grapes', 'dog.', 'nan']

def phat(col):
    """cone party hat for head_extra"""
    def f(hd):
        o = []
        for i, w in enumerate((0.95, 0.75, 0.55, 0.36, 0.2)):
            o.append(box(M(hd, T(0, 1.42 + i * 0.27, 0), Ry(0.4 * i), S(w, 0.3, w)), col if i % 2 == 0 else hexc('ffd84a'), 0.1, 0.06))
        o.append(ball(M(hd, T(0, 2.85, 0), S(0.24)), WHITE, 0.2))
        return o
    return f

KID = dict(THEO, head_extra=phat(hexc('3a6ee0')))
DADH = dict(DAD, head_extra=phat(hexc('d42a2a')))
MUMH = dict(MUM, head_extra=phat(hexc('2e8b3a')))
NANH = dict(NAN, head_extra=phat(hexc('d06a9a')))
GDH = dict(GRANDAD, head_extra=phat(hexc('e0a020')))

def hands(t, k=0.0, speed=9.0, **extra):
    """the 6 7 hands: two palms up, weighing up and down"""
    a = math.sin(t * speed + k)
    p = dict(larm=(1.35 + 0.45 * a, 0.55), rarm=(1.35 - 0.45 * a, 0.55), mouth='open', eyes='wide')
    p.update(extra)
    return p

def gtable(x, z):
    """tall table with a cloth Nan can sit under"""
    top = 4.8
    o = [box(M(T(x, top, z), S(5.2, 0.3, 3.0)), hexc('6a4a2a'), 0, 0.05), box(M(T(x, top + 0.17, z), S(5.4, 0.06, 3.2)), WHITE, 0.05, 0),
         box(M(T(x, top - 0.6, z - 1.58), S(5.4, 1.2, 0.05)), WHITE, 0.05, 0)]
    o += [box(M(T(x + a * 2.3, top / 2, z + b * 1.2), S(0.25, top, 0.25)), hexc('5a3a22')) for a in (-1, 1) for b in (-1, 1)]
    o += [cyl(M(T(x + 1.4, top + 0.45, z), S(1.4, 0.5, 1.4)), hexc('c8c8d0'), 0.2)]
    return o

def grapes(m, n=12, seed=2):
    r = random.Random(seed)
    o = [cyl(M(m, T(0, 0, 0), S(1.0, 0.25, 1.0)), hexc('c8c8d0'), 0.2)]
    for i in range(n):
        a = i * 2.4; rr = 0.25 + 0.15 * (i % 3)
        o.append(ball(M(m, T(math.cos(a) * rr, 0.25 + 0.12 * (i // 4), math.sin(a) * rr), S(0.2)), hexc('6a2a7a') if i % 2 else hexc('8ab83a'), 0.1))
    return o

TBL = (-5.2, 3.2)
def nye_room(t, nan_under=True, nan_pose=None):
    o = lounge(t) + couch(0.0, 1.0, hexc('3a4a6a')) + tv(-1.0, -8.6, (0.35, 0.3, 0.8)) + gtable(*TBL)
    if nan_under:
        p = dict(lleg=-1.5, rleg=-1.5, jump=-2.0, mouth='open', eyes='happy', rarm=(1.6, 0.2), talk=0.6,
                 lprop=lambda h: grapes(M(h, T(0, -0.35, 0.5), S(0.7)), 9))
        p.update(nan_pose or {})
        o += character(M(T(TBL[0], 0, TBL[1] + 0.2), Ry(0.5)), NANH, p, t)
    return o

def night_env(t, flash=0.0):
    L = [((6, 2.5, -8), (1.0, 0.5, 0.18), 14), ((-8, 6, -4), (0.8, 0.6, 0.35), 12), ((-1.0, 3.2, -7.4), (0.35, 0.35, 0.9), 10)]
    if flash > 0: L.append(((0, 6, 6), (1.5 * flash, 1.2 * flash, 1.6 * flash), 30))
    return env(INDOOR, sun_col=(0.3, 0.3, 0.38), amb_sky=(0.36, 0.33, 0.4), amb_gnd=(0.2, 0.16, 0.15), lights=L, shadow_center=(0, 2, 1), shadow_size=20)

def fam(t, theo=None, others=None, gd=None, theo_at=(0.0, 4.6)):
    o = character(M(T(theo_at[0], 0, theo_at[1])), KID, theo or dict(mouth='grin', eyes='happy'), t)
    op = others or (lambda i: dict(mouth='smile', eyes='happy'))
    o += character(M(T(-1.6, 0, 1.4)), GDH, dict(dict(lleg=-1.5, rleg=-1.5, jump=-0.15), **(gd or op(0))), t)
    o += character(M(T(1.6, 0, 1.4)), MUMH, dict(dict(lleg=-1.5, rleg=-1.5, jump=-0.15), **op(1)), t)
    o += character(M(T(4.4, 0, 3.0), Ry(-0.5)), DADH, op(2), t)
    return o

def fcam(pts, side=0.12, up=0.22, fov=46, m=1.3, h=7.5, lift=0.0):
    return frame_cam(pts, (side, up, 1), fov=fov, margin=m, height=h, lift=lift)

WIDE = [(-6.5, 0, 3.2), (4.6, 0, 3.0), (0, 0, 4.6), (0, 0, 1.4)]
def wide_cam(t, d):
    c = fcam(WIDE, 0.12, 0.25, 48, 0.96, 6.6)
    e = c['eye']; tg = c['target']
    k = ease(t / d) * 0.06
    return dict(eye=(e[0], e[1], e[2] - (e[2] - tg[2]) * k), target=tg, fov=c['fov'])

def theo_cam(t, d, z=4.6, x=0.0):
    return fcam([(x - 1.0, 0, z), (x + 1.0, 0, z)], 0.08, 0.12, lerp(42, 38, ease(t / d)), 1.25, 5.2)

def cap(G, word, default):
    caps = G['seg']['caps'] if G.get('seg') else []
    return next((c0 for c0, c1, c in caps if word in c.lower()), default)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = nye_room(t, nan_under=False) + fam(t, theo=dict(mouth='grin', eyes='happy', jump=0.25 * abs(math.sin(t * 6)), larm=(2.2, 0.4), rarm=(2.2, 0.4)))
    items += character(M(T(TBL[0] + 1.0, 0, TBL[1] + 1.6), Ry(0.4)), NANH, dict(mouth='smile', eyes='happy'), t)
    ov = [(ui.label_tag('NEW YEAR\'S EVE', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 470)]
    if sg > 0.45: ov.append((ui.stamp('2026 TO 2027', bg=(60, 40, 140), size=96), 540, 610, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    t6 = cap(G, '6', d * 0.1); t7 = max(cap(G, '7', d * 0.3), t6 + 0.55)
    items = nye_room(t, nan_under=False) + fam(t, theo=hands(t, mouth='open', eyes='happy') if t > t6 else dict(mouth='grin', eyes='wide'))
    ov = []
    if t > t6: ov.append((ui.stamp('6', bg=(200, 35, 45), size=150, rot=-8), 360, 520, 1.0, pop(t, t6)))
    if t > t7: ov.append((ui.stamp('7', bg=(60, 90, 220), size=150, rot=8), 720, 520, 1.0, pop(t, t7)))
    if sg > 0.55: ov.append((ui.label_tag('THE MOST 6 7 NIGHT IN HISTORY', bg=(255, 255, 255), size=50), 540, 720))
    return dict(items=items, cam=theo_cam(t, d), env=night_env(t), ov=ov, cap_y=1640)

def bath_scene(t):
    o = bathroom(t)
    r = random.Random(3)
    o += [ball(M(T(r.uniform(-2.6, 2.6), 1.85 + 0.08 * math.sin(t * 3 + i), -0.6 + r.uniform(-1.3, 1.3)), S(0.3 + 0.2 * r.random())), WHITE, 0.3) for i in range(14)]
    o += character(M(T(0, 0.45, -0.9)), THEO, dict(hands(t, mouth='open', eyes='happy'), lleg=-1.5, rleg=-1.5, jump=-0.4), t)
    return o

def cake(m, t):
    o = [cyl(M(m, T(0, 0.45, 0), S(1.8, 0.9, 1.8)), hexc('f2d6e0'), 0.05), cyl(M(m, T(0, 0.95, 0), S(1.85, 0.12, 1.85)), hexc('d06a9a'), 0.1)]
    for i in range(8):
        a = i * math.pi / 4
        o += [box(M(m, T(math.cos(a) * 0.55, 1.25, math.sin(a) * 0.55), S(0.08, 0.5, 0.08)), WHITE, 0.2, 0),
              ball(M(m, T(math.cos(a) * 0.55, 1.6 + 0.04 * math.sin(t * 20 + i), math.sin(a) * 0.55), S(0.1, 0.16, 0.1)), (1.0, 0.75, 0.2), 1.0)]
    return o

def s3(t, d, G):
    sg = t / d
    tb = cap(G, 'bath', d * 0.35); tg = cap(G, 'birthday', d * 0.7)
    if t < tb - 0.1:
        items = nye_room(t, nan_under=False) + character(M(T(0, 0, 4.6)), THEO, hands(t, mouth='flat', eyes='open', speed=6), t)
        ov = [(ui.label_tag('PRACTISING SINCE JUNE', bg=(255, 255, 255), size=54), 540, 470)]
        return dict(items=items, cam=theo_cam(t, d), env=night_env(t), ov=ov, cap_y=1640)
    if t < tg - 0.1:
        items = bath_scene(t)
        c = dict(eye=(0.8, 7.2, 10.8), target=(0.0, 2.7, -0.8), fov=46)
        e = env(INDOOR, sun_col=(0.8, 0.82, 0.85), amb_sky=(0.6, 0.62, 0.66), amb_gnd=(0.35, 0.36, 0.4), shadow_center=(0, 2, -4), shadow_size=16)
        ov = [(ui.label_tag('IN THE BATH', bg=(255, 255, 255), size=58), 540, 470)]
        return dict(items=items, cam=c, env=e, ov=ov, cap_y=1640)
    items = lounge(t) + [box(M(T(-0.8, 1.6, 0.0), S(4.4, 0.3, 2.6)), hexc('6a4a2a'), 0, 0.05)] + [box(M(T(-0.8 + q * 1.9, 0.75, 0.0), S(0.3, 1.5, 0.3)), hexc('5a3a22')) for q in (-1, 1)]
    items += cake(M(T(-0.8, 1.75, 0.3)), t)
    items += character(M(T(-0.8, 0, -1.9)), GDH, dict(mouth='open', eyes='closed', lean=0.3, larm=(0.9, 0.2), rarm=(0.9, 0.2)), t)
    items += character(M(T(2.6, 0, -1.4), Ry(-0.3)), KID, hands(t, mouth='grin', eyes='happy'), t)
    c = fcam([(-2.4, 0, -1.6), (3.2, 0, -1.4)], 0.05, 0.3, 44, 1.2, 6.6)
    ov = [(ui.label_tag("GRANDAD'S BIRTHDAY", bg=(255, 255, 255), size=56), 540, 470)]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

def s4(t, d, G):
    sg = t / d
    tn = cap(G, 'nan', d * 0.4)
    if t < tn - 0.1:
        count = lambda i: dict(mouth='open', eyes='wide', larm=(1.0, 0.4), rarm=(1.0, 0.4))
        items = nye_room(t) + fam(t, theo=dict(mouth='open', eyes='wide', larm=(1.2, 0.3), rarm=(1.2, 0.3)), others=count)
        ov = [(clock_img('23:59'), 540, 520)]
        return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov)
    items = nye_room(t, nan_pose=dict(talk=0.8 if sg > 0.75 else 0.5)) + fam(t)
    c = fcam([(TBL[0] - 1.2, 0, TBL[1] + 0.2), (TBL[0] + 1.2, 0, TBL[1] + 0.2)], 0.25, 0.08, 44, 1.3, 4.6, lift=-0.3)
    ov = [(ui.label_tag('12 GRAPES UNDER THE TABLE', bg=(255, 255, 255), size=54), 540, 470)]
    if sg > 0.75: ov.append((ui.stamp('"IT\'S FOR LOVE"', bg=(208, 106, 154), size=78), 540, 610, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    count = lambda i: dict(mouth='open', eyes='wide', larm=(1.0, 0.4), rarm=(1.0, 0.4))
    items = nye_room(t) + fam(t, theo=dict(mouth='flat', eyes='wide', larm=(1.3, 0.5), rarm=(1.3, 0.5)), others=count)
    ov = [C.choice_ov(t, d, 'Midnight. Do you shout...', 'Happy New Year', 'SEVEN!')]
    return dict(items=items, cam=wide_cam(t, d), env=night_env(t), ov=ov, cap_y=1720)

def s6(t, d, G):
    sg = t / d
    items = nye_room(t) + fam(t, theo=dict(mouth='flat', eyes='tired', hyaw=0.9, larm=(0.2, 0.05), rarm=(0.2, 0.05)))
    ov = [C.banner_ov(t, 'A', 'You said Happy New Year')]
    if sg > 0.45: ov.append((ui.label_tag("THEO ISN'T SPEAKING TO YOU", bg=(255, 255, 255), size=50), 540, 620))
    return dict(items=items, cam=theo_cam(t, d), env=night_env(t), ov=ov, cap_y=1640)

def street_fw(t, t0=0.0):
    items = terrace(t, 2, z=-6, lit=True) + snow(t, (0, 0, 0), 40, 14)
    lights = []
    for i, (x, dt) in enumerate(((-5, 0.0), (0, 0.25), (5, 0.5), (-2.5, 0.9), (3, 1.2), (-6, 1.5), (6, 1.8))):
        for k in range(3):
            it, li = rocket((x, 9.5, -8.5), t, t0 + dt + k * 1.8, FCOL[(i + k) % 5], h=5.5, r=3.6)
            items += it; lights += li
    return items, lights

def s7(t, d, G):
    sg = t / d
    tdog = cap(G, 'dog', d * 0.75)
    items, lights = street_fw(t, 0.0)
    if t < tdog - 0.1:
        for i, x in enumerate((-5.6, -3.4, 3.4, 5.6)):
            items += character(M(T(x, 0, 0.2 + (i % 2) * 1.0), Ry(0.2 * math.sin(i))), folk(40 + i), hands(t, i, mouth='open', eyes='happy'), t)
        items += character(M(T(-1.4, 0, 3.0)), KID, hands(t, 0.3, jump=0.3 * abs(math.sin(t * 9)), mouth='open', eyes='happy'), t)
        items += character(M(T(1.4, 0, 2.6)), GDH, hands(t, 1.1, mouth='grin', eyes='happy'), t)
        items += character(M(T(-4.0, 0, 3.4)), NANH, hands(t, 2.0, mouth='open', eyes='happy'), t)
        c = fcam([(-5.8, 0, 1.2), (5.8, 0, 1.2)], 0.0, 0.16, 48, 1.0, 8.5, lift=1.2)
        ov = [C.banner_ov(t, 'B', 'You shouted SEVEN'), (ui.stamp('SEVEN!', bg=(60, 90, 220), size=120, rot=-5), 540, 620, 1.0, pop(t, 0.05))]
    else:
        dm = M(T(0, 0, 2.0))
        items += dg(dm, t, **SPOT, sit=True, happy=True, s=1.45)[0]
        a = math.sin(t * 9)
        items += [ball(M(T(s * 0.55, 2.5 + 0.35 * a * s, 2.9), S(0.32)), hexc('f2f0ea'), 0.05) for s in (-1, 1)]
        items += [box(M(T(0, 3.95 + i * 0.25, 2.55), S(0.7 - i * 0.14, 0.27, 0.7 - i * 0.14)), hexc('3a6ee0') if i % 2 == 0 else hexc('ffd84a'), 0.1, 0.05) for i in range(4)]
        c = fcam([(-1.8, 0, 2.0), (1.8, 0, 2.0)], 0.0, 0.12, 42, 1.3, 6.4, lift=-0.4)
        ov = [C.banner_ov(t, 'B', 'You shouted SEVEN'), (ui.stamp('EVEN THE DOG', bg=(200, 35, 45), size=86), 540, 1560, 1.0, pop(t, tdog))]
    e = env(NIGHT, lights=[((0, 8, 6), (1.0, 0.85, 0.6), 24)] + lights[:6], shadow_center=(0, 2, 1), shadow_size=24)
    return dict(items=items, cam=c, env=e, ov=ov, shake=0.01)

def dumbbell(m):
    return [cyl(M(m, Rz(math.pi / 2), S(0.18, 1.4, 0.18)), (0.6, 0.6, 0.65), 0.3)] + [cyl(M(m, T(s * 0.6, 0, 0), Rz(math.pi / 2), S(0.6, 0.3, 0.6)), (0.15, 0.15, 0.18), 0.1) for s in (-1, 1)]

def s8(t, d, G):
    sg = t / d
    tt = cap(G, 'training', d * 0.6)
    if t < tt - 0.1:
        items = nye_room(t, nan_under=False) + fam(t, gd=dict(mouth='open', talk=0.8, eyes='open', larm=(1.2, 0.4), rarm=(0.4, 0.1)),
                                                     theo=dict(mouth='shock', eyes='wide'))
        c = fcam([(-2.6, 0, 1.4), (0.8, 0, 1.4)], 0.0, 0.12, 42, 1.3, 5.6)
        ov = [(ui.stamp('2067?', bg=(224, 160, 32), fg=(20, 20, 30), size=120), 540, 520, 1.0, pop(t, d * 0.3))] if sg > 0.3 else []
        return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)
    band = dict(KID, head_extra=lambda hd: [box(M(hd, T(0, 0.95, 0), S(1.5, 0.25, 1.5)), hexc('d42a2a'), 0.1, 0.03)])
    items = nye_room(t, nan_under=False) + character(M(T(0, 0, 4.6)), band, hands(t, speed=11, mouth='flat', eyes='open', brows='angry',
                                                    lprop=lambda h: dumbbell(M(h, T(0, -0.4, 0.2))), rprop=lambda h: dumbbell(M(h, T(0, -0.4, 0.2)))), t)
    ov = [(ui.stamp('2067: TRAINING ARC', bg=(20, 20, 30), fg=(255, 210, 60), size=80), 540, 520, 1.0, pop(t, tt))]
    return dict(items=items, cam=theo_cam(t, d), env=night_env(t), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[n] My little brother has waited all year for tonight. [up] Twenty twenty six, to twenty twenty seven.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Six. Seven. [hype] He says it's the most six seven night in history.", fn=s2, music=1.1, sfx=lambda d, v: [(0.05, 'boom', 0.6), (0.7, 'boom', 0.6)]),
    dict(say="[n] He's been practising the hands since June. [flat] In the bath. At Grandad's birthday.", fn=s3),
    dict(say="[n] Eleven fifty nine. Everyone's counting down. [flat] Nan's under the table eating twelve grapes. [n] She says it's for love.", fn=s4, music=0.8),
    dict(say="[q] At midnight, do you shout happy new year, or seven? [n] Three, two, one.", fn=s5, pad=0.6, sfx=[(0, 'pop', 0.5)]),
    dict(say="[n] A, happy new year. [flat] Theo hasn't spoken to you since.", fn=s6, music=0.4),
    dict(say="[n] B. [hype] Seven! [n] The whole street does the hands. [up] Even the dog.", fn=s7, music=1.2,
         sfx=lambda d, v: [(0.1, 'boom', 0.9), (0.9, 'cheer', 0.7)]),
    dict(say="[n] Then Grandad asks, [q] what about twenty sixty seven? [flat] Theo's already training.", fn=s8, pad=1.0, music=1.0),
]
