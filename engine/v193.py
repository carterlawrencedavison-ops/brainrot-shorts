"""Short 193 — 'The meme from 2027' (the 2027 bird meme: 'you'll understand this meme in 2027'). Grandad framed the bird in 2023 and has stared at it every day.
At midnight on New Year's Eve he finally understands it and laughs for forty minutes, and won't tell anyone why. YOU CHOOSE: make him explain / wait till you get it.
~44s, original voice. Chat batch 2026-12-28. The bird is an original design (not the real image). Reusable: wbird(m, t, look) weird big-eyed bird, bframe(x, y, z, t) framed bird on the back wall,
gd_chair(t, pose) Grandad in his armchair facing the frame, laugh(t) laughing pose."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, DAD, MUM, NAN
from v21 import GRANDAD, THEO
from v17 import pop
from v123 import arm
from v180 import clock_img
from v192 import phat, KID, DADH, MUMH, NANH, GDH, night_env, cap

OUTFILE = 'Short 193 - The Meme From 2027.mp4'
HOOK = "THE MEME FROM 2027"
HOOK_BG = (30, 30, 40)
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1930; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty twenty three': '2023', 'Twenty twenty three': '2023', 'twenty twenty seven': '2027', 'Twenty twenty seven': '2027',
           'Ten, nine, eight': '10, 9, 8', 'forty minutes': '40 minutes', 'three years': '3 years'}
HIGHLIGHT = ['2027', '2023', 'bird', 'grandad', 'midnight!', 'laughs.', 'nan', 'wink', 'understand']

FX, FY, FZ = -1.5, 6.4, -10.7

def wbird(m, t, look=0.0, scale=1.0):
    """an original odd bird: round body, very long neck, tiny head, enormous staring eyes"""
    b = M(m, S(scale))
    body = hexc('8a7a68'); dk = hexc('5e5244')
    o = [ball(M(b, T(0, 1.2, 0), Rz(0.15), S(1.5, 1.25, 1.1)), body), ball(M(b, T(-0.9, 1.0, 0), Rz(0.5), S(0.9, 0.4, 0.6)), dk)]
    o += [box(M(b, T(q * 0.35, 0.3, 0.1), S(0.09, 0.6, 0.09)), hexc('d08a3a')) for q in (-1, 1)]
    neck = [(0.35, 1.95), (0.42, 2.45), (0.38, 2.95), (0.28, 3.45), (0.22, 3.9)]
    for i, (x, y) in enumerate(neck):
        o.append(cyl(M(b, T(x + 0.06 * math.sin(t * 1.3 + i), y, 0.05), Rz(-0.2 + 0.1 * i), S(0.32, 0.6, 0.32)), body))
    hd = M(b, T(0.2 + 0.08 * math.sin(t * 1.3 + 5), 4.35, 0.1), Rz(-0.25 + 0.05 * look), Ry(0.2 * look))
    o += [ball(M(hd, S(0.48, 0.42, 0.42)), body), box(M(hd, T(0.42, -0.08, 0.05), Rz(-0.3), S(0.36, 0.1, 0.12)), hexc('e0a030'))]
    for q, r in ((-1, 0.36), (1, 0.27)):
        e = M(hd, T(0.05 + q * 0.16, 0.12 + (0.05 if q > 0 else 0), 0.34))
        o += [ball(M(e, S(r)), WHITE, 0.15), ball(M(e, T(0.02 * look, 0, r * 0.75), S(r * 0.42)), (0.05, 0.05, 0.06), 0.0)]
    return o

def bframe(x=FX, y=FY, z=FZ, t=0.0):
    gold = hexc('c8a040')
    o = [box(M(T(x, y, z), S(4.6, 5.6, 0.2)), hexc('cfe0ec'), 0.15, 0.0)]
    o += [box(M(T(x, y + q * 2.9, z + 0.3), S(5.2, 0.45, 0.6)), gold, 0.15, 0.04) for q in (-1, 1)]
    o += [box(M(T(x + q * 2.45, y, z + 0.3), S(0.45, 6.2, 0.6)), gold, 0.15, 0.04) for q in (-1, 1)]
    o += wbird(M(T(x - 0.4, y - 2.3, z + 0.35), Ry(0.35)), t, scale=0.95)
    o += [box(M(T(x, y - 3.45, z + 0.32), S(2.2, 0.32, 0.06)), hexc('f4ecd8'), 0.1, 0.0)]
    return o

CHAIR = (-1.5, 2.6)
def gd_chair(t, pose=None, style=GRANDAD):
    p = dict(lleg=-1.5, rleg=-1.5, jump=-0.1, mouth='flat', eyes='wide', larm=(0.6, 0.15), rarm=(0.6, 0.15))
    p.update(pose or {})
    return arm(CHAIR[0], CHAIR[1], '7a4a3a', math.pi) + character(M(T(CHAIR[0], 0, CHAIR[1] - 0.2), Ry(math.pi)), style, p, t)

def room(t):
    return lounge(t) + bframe(t=t)

def fr_cam(t, d, k0=0.0, k1=1.0):
    k = lerp(k0, k1, ease(t / d))
    return cam_lerp(((FX + 0.6, FY, 0.8), (FX, FY - 0.2, FZ)), ((FX + 0.4, FY, -0.8), (FX, FY - 0.1, FZ)), k, (50, 46))

def over_cam(t, d):
    return cam_lerp(((2.4, 10.4, 12.5), (FX, 4.6, -5.0)), ((2.1, 10.2, 11.5), (FX, 4.7, -5.0)), ease(t / d), (50, 48))

def face_cam(t, d, k=0.0):
    x, z = CHAIR
    return cam_lerp(((x - 0.8, 6.0, z - 10.0), (x, 3.9, z)), ((x - 0.6, 5.8, z - 8.8), (x, 4.0, z)), k, (46, 44))

def laugh(t, extra=None):
    a = math.sin(t * 14)
    p = dict(mouth='open', eyes='happy', lean=-0.15 + 0.12 * a, larm=(0.9 + 0.2 * a, 0.3), rarm=(0.9 - 0.2 * a, 0.3), hpitch=-0.2 + 0.1 * a)
    p.update(extra or {})
    return p

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = room(t)
    t27 = cap(G, '2027', d * 0.55)
    ov = [(ui.label_tag('THE INTERNET, 2023', bg=(255, 255, 255), size=54), 540, 470)]
    if t > t27 - 0.2: ov.append((ui.stamp("YOU'LL UNDERSTAND IN 2027", bg=(30, 30, 40), fg=(255, 210, 60), size=70), 540, 600, 1.0, pop(t, t27 - 0.2)))
    e = night_env(t)
    return dict(items=items, cam=fr_cam(t, d), env=e, ov=ov)

def s2(t, d, G):
    sg = t / d
    items = room(t) + gd_chair(t, dict(eyes='wide', mouth='flat'))
    ov = [(ui.label_tag('GRANDAD: STARING SINCE 2023', bg=(255, 255, 255), size=52), 540, 470)]
    if sg > 0.55: ov.append((ui.stamp('DAY 1,095', bg=(30, 30, 40), fg=(255, 210, 60), size=90), 540, 610, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=over_cam(t, d), env=night_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    tb = cap(G, 'banned', d * 0.6)
    if t < tb - 0.1:
        items = room(t) + gd_chair(t, dict(eyes='wide', mouth='shock', rarm=(2.6, 0.4) if sg > 0.25 else (0.6, 0.15)))
        items += character(M(T(1.6, 0, 1.2), Ry(-2.4)), NAN, dict(mouth='open', talk=0.9, eyes='open', rarm=(2.2, -0.2), larm=(0.4, 0.1)), t)
        c = cam_lerp(((0.2, 6.8, -7.0), (0.0, 3.8, 1.8)), ((0.0, 6.6, -6.2), (0.0, 3.9, 1.8)), sg, (48, 46))
        ov = [(ui.label_tag('NAN: "IT\'S JUST A BIRD"', bg=(255, 255, 255), size=54), 540, 470)]
    else:
        items = room(t) + gd_chair(t, dict(eyes='wide', mouth='flat'))
        items += [box(M(T(9.0, 3.6, 10.6), S(3.0, 7.2, 0.3)), hexc('5a3a22'))]
        items += character(M(T(8.2, 0, 9.6), Ry(math.pi + 0.5)), NAN, dict(mouth='flat', eyes='tired', larm=(0.3, 0.1), rarm=(0.3, 0.1)), t)
        c = cam_lerp(((-1.0, 7.0, 3.5), (7.0, 4.0, 9.0)), ((-0.6, 6.8, 3.8), (7.0, 4.1, 9.0)), sg, (46, 44))
        ov = [(ui.stamp('NAN: BANNED FROM THE LOUNGE', bg=(200, 35, 45), size=64), 540, 470, 1.0, pop(t, tb))]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)

def party(t):
    o = []
    for i, (st, x, z) in enumerate(((KID, 4.6, 1.4), (DADH, 6.6, -0.6), (MUMH, 8.4, 1.8), (NANH, 3.4, -1.6))):
        a = math.sin(t * 7 + i)
        o += character(M(T(x, 0, z), Ry(-0.3)), st, dict(mouth='open', eyes='happy', jump=0.18 * abs(a), larm=(2.4 + 0.3 * a, 0.4), rarm=(2.4 - 0.3 * a, 0.4)), t)
    return o

def s4(t, d, G):
    sg = t / d
    t10 = cap(G, '10', d * 0.15)
    items = room(t) + gd_chair(t, dict(eyes='wide', mouth='flat'), style=GDH) + party(t)
    n = max(8, 10 - int(max(0, t - t10) / 0.55))
    ov = [(clock_img(str(n)), 540, 470)] if t > t10 - 0.1 else []
    if sg > 0.6: ov.append((ui.label_tag("GRANDAD HASN'T BLINKED", bg=(255, 255, 255), size=54), 540, 650))
    return dict(items=items, cam=face_cam(t, d, ease(sg)), env=night_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    sg = t / d
    tl = cap(G, 'laughs', d * 0.45)
    fl = max(0.0, 1.0 - t / 0.35)
    if t < tl - 0.15:
        items = room(t) + gd_chair(t, dict(eyes='wide', mouth='flat', hpitch=-0.1), style=GDH) + party(t)
        ov = [(clock_img('00:00', (120, 220, 255)), 540, 470)]
        return dict(items=items, cam=over_cam(t, d), env=night_env(t, flash=fl + 0.4 * abs(math.sin(t * 5))), ov=ov, flash=fl * 0.6, flash_col=(255, 240, 220))
    items = room(t) + gd_chair(t, laugh(t), style=GDH)
    items += [ball(M(T(CHAIR[0] + q * 0.45, 4.6 - ((t * 1.4 + q) % 1) * 1.2, CHAIR[1] - 0.9), S(0.12, 0.18, 0.12)), (0.5, 0.75, 1.0), 0.6) for q in (-1, 1)]
    ov = [(ui.stamp('HE UNDERSTANDS IT', bg=(60, 140, 60), size=86), 540, 470, 1.0, pop(t, tl))]
    if t > tl + 1.0: ov.append((ui.label_tag('LAUGHING FOR 40 MINUTES', bg=(255, 255, 255), size=52), 540, 610))
    return dict(items=items, cam=face_cam(t, d, 0.6), env=night_env(t, flash=0.3 * abs(math.sin(t * 4))), ov=ov, cap_y=1640, shake=0.01)

def s6(t, d, G):
    items = room(t) + gd_chair(t, laugh(t, dict(mouth='grin')), style=GDH) + party(t)
    ov = [C.choice_ov(t, d, "Grandad won't say why. Do you...", 'Make him explain', 'Wait till you get it')]
    return dict(items=items, cam=over_cam(t, d), env=night_env(t), ov=ov, cap_y=1720)

def s7(t, d, G):
    sg = t / d
    stare = lambda i: dict(mouth='flat', eyes='tired', larm=(0.2, 0.1), rarm=(0.2, 0.1))
    items = room(t) + gd_chair(t, dict(mouth='open', talk=0.9 if sg < 0.45 else 0.0, eyes='open', larm=(1.4, 0.5), rarm=(1.4, 0.5)), style=GDH)
    for i, (st, x, z) in enumerate(((KID, 2.6, 4.6), (DADH, 4.8, 3.6), (MUMH, 0.6, 5.4), (NANH, 6.6, 5.2))):
        items += character(M(T(x, 0, z), Ry(-2.6)), st, stare(i), t)
    ov = [C.banner_ov(t, 'A', 'He explained it')]
    if sg > 0.45: ov.append((ui.label_tag('NOBODY LAUGHED', bg=(255, 255, 255), size=58), 540, 620))
    c = cam_lerp(((1.0, 7.4, -7.8), (1.6, 3.6, 3.4)), ((0.9, 7.2, -7.0), (1.6, 3.7, 3.4)), sg, (52, 50))
    return dict(items=items, cam=c, env=night_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = room(t) + gd_chair(t, dict(mouth='grin', eyes='happy', rarm=(1.9, -0.3) if sg > 0.3 else (0.6, 0.15), hyaw=0.3), style=GRANDAD)
    ov = [C.banner_ov(t, 'B', 'You waited')]
    if sg > 0.3: ov.append((ui.stamp('*WINK*', bg=(224, 160, 32), fg=(20, 20, 30), size=96), 540, 620, 1.0, pop(t, d * 0.3)))
    if sg > 0.65: ov.append((ui.label_tag('EVERY. SINGLE. DAY.', bg=(255, 255, 255), size=56), 540, 760))
    return dict(items=items, cam=face_cam(t, d, 0.3), env=night_env(t), ov=ov, cap_y=1640)

def s9(t, d, G):
    items = room(t)
    ov = [(ui.label_tag('DO YOU UNDERSTAND IT YET?', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 470)]
    return dict(items=items, cam=fr_cam(t, d, 1.0, 0.0), env=night_env(t), ov=ov)

SHOTS = [
    dict(say="[n] In twenty twenty three, the internet said, [drama] you'll understand this meme in twenty twenty seven.", fn=s1, music=0.6, sfx=lambda d, v: [(d * 0.55, 'boom', 0.6)]),
    dict(say="[n] Grandad printed it. Framed it. [up] He's stared at it every day for three years.", fn=s2),
    dict(say="[n] Nan tried to explain it once. [flat] She's banned from the lounge.", fn=s3, sfx=lambda d, v: [(d * 0.62, 'door', 0.6)]),
    dict(say="[n] New Year's Eve. Ten, nine, eight. [drama] Grandad doesn't blink.", fn=s4, music=1.0),
    dict(say="[hype] Midnight! [n] Grandad looks at the bird, [up] and laughs. For forty minutes.", fn=s5, music=1.1, sfx=[(0.05, 'boom', 0.9), (0.6, 'cheer', 0.6)]),
    dict(say="[q] Do you make Grandad explain it, or wait till you get it yourself? [n] Three, two, one.", fn=s6, pad=0.6, sfx=[(0, 'pop', 0.5)]),
    dict(say="[n] A, he explains it. [flat] Nobody laughs. Nobody's spoken since.", fn=s7, music=0.4),
    dict(say="[n] B, you wait. [up] Grandad just winks at you. [flat] Every single day.", fn=s8),
    dict(say="[n] Comment if you understand it yet.", fn=s9, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
