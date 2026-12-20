"""Short 118 — Theo sang Jingle Bells at the school nativity... in brainrot (Jingle Bells brainrot trend). Nan joins in, the whole hall goes, the vicar does the 6 7 hands. ~44s. Manual batch 2026-12-20, original voice. Jingle Bells (1857) is public domain; the brainrot lyrics are original."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import NAN, MUM
from v8 import chair
from v17 import pop, HALE, HEAD
from v21 import THEO
from v53 import hall, hall_env, ROWS, NAN_I, STAGE_Y, MARY, ANGEL, VICAR, folk

OUTFILE = 'Short 118 - Jingle Bells in Brainrot at the Nativity.mp4'
HOOK = 'HE SANG JINGLE BELLS... IN BRAINROT'
HOOK_BG = (160, 30, 40)
MUSIC = 'party'; BPM = 124; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1180; HANDHELD = True; GRADE = True
CAP_FIX = {'six seven': '6 7', 'Six seven': '6 7', 'four minutes': '4 minutes'}
HIGHLIGHT = ['skibidi', '67', 'rizz', 'aura', 'nan', 'vicar', 'banned', 'forever', 'theo']

SHEP = dict(THEO, scale=0.8, head_extra=lambda hd: [box(M(hd, T(0, 2.15, -0.15), S(2.35, 0.5, 2.3)), hexc('d8c8a0')), box(M(hd, T(0, 1.95, 0.0), S(2.45, 0.2, 2.45)), hexc('3a6ea5')),
                                                    box(M(hd, T(0, 1.2, -1.1), S(2.3, 1.8, 0.3)), hexc('d8c8a0'))])
DONKEY = dict(skin=SKIN2, shirt=hexc('8a8a90'), sleeve=hexc('8a8a90'), pants=hexc('8a8a90'), scale=0.8, seed=1181,
              head_extra=lambda hd: [box(M(hd, T(s * 0.7, 2.3, 0), S(0.35, 1.4, 0.3)), hexc('8a8a90')) for s in (-1, 1)])
TX, TZ = 0.0, -7.6

def stage(t, theo=None, others='smile', donkey=None, hale=None, head=False):
    items = hall(t)
    tp = dict(mouth='flat', eyes='open'); tp.update(theo or {})
    items += character(M(T(TX, STAGE_Y, TZ)), SHEP, tp, t)
    mp = dict(mouth=others, eyes='open' if others != 'shock' else 'wide')
    items += character(M(T(-3.2, STAGE_Y, -10.2), Ry(0.2)), MARY, dict(mp, larm=(0.9, 0.4), rarm=(0.9, 0.4)), t)
    items += character(M(T(3.4, STAGE_Y, -10.6), Ry(-0.3)), ANGEL, dict(mp, larm=(2.4, 0.6), rarm=(1.4, 0.4)), t)
    dp = dict(mp); dp.update(donkey or {})
    items += character(M(T(5.8, STAGE_Y, -8.4), Ry(-0.5)), DONKEY, dp, t)
    hp = dict(mouth='flat', eyes='open'); hp.update(hale or {})
    items += character(M(T(-8.0, STAGE_Y, -7.5), Ry(0.6)), HALE, hp, t)
    if head:
        items += character(M(T(-4.6, STAGE_Y, -7.2), Ry(0.3)), HEAD, dict(mouth='flat', brows='angry', larm=(1.6, 0.6), rarm=(0.3, 0.1)), t)
    return items

def audience(t, mood=None, stand=None):
    out = []
    for i, (x, z) in enumerate(ROWS):
        st = NAN if i == NAN_I else (MUM if i == 3 else folk(i))
        p = dict(mouth='flat', eyes='open')
        if mood: p.update(mood(i))
        up = stand(i) if stand else False
        out += chair(x, z, math.pi)
        if up:
            a = math.sin(t * 7 + i)
            p.update(dict(jump=0.25 * abs(a), larm=(2.6 + 0.3 * a, 0.4), rarm=(2.6 - 0.3 * a, 0.4), mouth='open', eyes='happy'))
            out += character(M(T(x, 0, z - 1.2), Ry(math.pi)), st, p, t)
        else:
            p.update(dict(lleg=-1.5, rleg=-1.5, jump=-0.7))
            out += character(M(T(x, 0, z), Ry(math.pi)), st, p, t)
    return out

def stage_cam(t, d, k0=0.0, k1=0.3):
    k = lerp(k0, k1, t / d)
    return dict(eye=(lerp(0.0, 0.0, k), lerp(12.0, 10.5, k), lerp(14.0, 10.0, k)), target=(0.0, STAGE_Y + 3.0, -8.5), fov=lerp(50, 46, k))

def theo_cam(t, d):
    return cam_lerp(((TX + 0.8, STAGE_Y + 5.0, TZ + 10.0), (TX, STAGE_Y + 3.0, TZ)), ((TX + 0.6, STAGE_Y + 4.9, TZ + 9.0), (TX, STAGE_Y + 3.1, TZ)), t / d, (46, 44))

def aud_cam(t, d):
    return cam_lerp(((0.0, 8.5, -6.5), (0.0, 3.4, 4.0)), ((0.0, 8.2, -5.8), (0.0, 3.4, 4.0)), t / d, (56, 54))

def lyric(txt, col=(160, 30, 40)):
    return (ui.stamp(txt, bg=col, size=66, rot=-3), 540, 470)

def s1(t, d, G):
    sg = t / d
    items = stage(t, theo=dict(mouth='flat', eyes='wide', sweat=sg > 0.5)) + audience(t)
    ov = [(ui.label_tag('SCHOOL NATIVITY', bg=(255, 255, 255), size=56), 540, 470)]
    if sg > 0.5: ov.append((ui.stamp('THEO: SOLO', bg=(160, 30, 40), size=92), 540, 600, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=stage_cam(t, d), env=hall_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    sing = sg > 0.35
    items = stage(t, theo=dict(mouth='open' if sing else 'flat', talk=1.0 if sing else 0, eyes='happy' if sing else 'open',
                               larm=(2.6, 0.5) if sing else (0.4, 0.1), rarm=(2.6, 0.5) if sing else (0.4, 0.1)))
    ov = [lyric('JINGLE BELLS, SKIBIDI SMELLS') ] if sing else []
    if sg > 0.62: ov.append((ui.stamp('6 7 ALL THE WAY', bg=(60, 90, 220), size=80, rot=3), 540, 610, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=theo_cam(t, d), env=hall_env(t), ov=ov, cap_y=1640)

def s3(t, d, G):
    sg = t / d
    caps = G['seg']['caps'] if G.get('seg') else []
    td = next((c0 for c0, c1, c in caps if 'donkey' in c.lower()), d / 3)
    tj = next((c0 for c0, c1, c in caps if 'baby' in c.lower()), 2 * d / 3)
    items = stage(t, theo=dict(mouth='grin'), others='shock', donkey=dict(mouth='sad', eyes='wide', tear=True), hale=dict(mouth='shock', eyes='wide'))
    if t < td - 0.1:
        c = cam_lerp(((-5.5, STAGE_Y + 5.0, -1.0), (-8.0, STAGE_Y + 3.6, -7.5)), ((-5.8, STAGE_Y + 5.0, -2.0), (-8.0, STAGE_Y + 3.7, -7.5)), sg, (44, 42))
        ov = [(ui.label_tag('TEACHER: FROZEN', bg=(255, 255, 255), size=56), 540, 470)]
    elif t < tj - 0.1:
        c = cam_lerp(((7.5, STAGE_Y + 4.6, -2.5), (5.8, STAGE_Y + 2.6, -8.4)), ((7.2, STAGE_Y + 4.5, -3.2), (5.8, STAGE_Y + 2.7, -8.4)), sg, (44, 42))
        ov = [(ui.label_tag('THE DONKEY: CRYING', bg=(255, 255, 255), size=56), 540, 470)]
    else:
        items += [box(M(T(0.0, STAGE_Y + 1.5, -12.0), S(0.9, 0.5, 0.6)), hexc('f0e8d8'), 0.1, 0.1), box(M(T(0.0, STAGE_Y + 1.6, -11.6), S(0.5, 0.45, 0.4)), SKIN, 0, 0.1),
                  box(M(T(-0.1, STAGE_Y + 1.7, -11.39), S(0.08, 0.1, 0.02)), BLACK), box(M(T(0.1, STAGE_Y + 1.7, -11.39), S(0.08, 0.1, 0.02)), BLACK),
                  box(M(T(0.0, STAGE_Y + 1.5, -11.39), S(0.12, 0.12, 0.02)), (0.3, 0.05, 0.05))]
        c = cam_lerp(((0.6, STAGE_Y + 3.0, -9.0), (0.0, STAGE_Y + 1.6, -11.6)), ((0.5, STAGE_Y + 2.8, -9.6), (0.0, STAGE_Y + 1.6, -11.6)), sg, (40, 36))
        ov = [(ui.label_tag('BABY JESUS (A DOLL): SHOCKED', bg=(255, 255, 255), size=50), 540, 470)]
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1640)

def s4(t, d, G):
    sg = t / d
    up = sg > 0.2
    mood = lambda i: dict(mouth='shock', eyes='wide') if i != NAN_I else dict(mouth='open', talk=1.0)
    items = stage(t, theo=dict(mouth='grin')) + audience(t, mood, stand=lambda i: i == NAN_I and up)
    ov = [(ui.label_tag('NAN STANDS UP', bg=(255, 255, 255), size=56), 540, 470)]
    if sg > 0.4: ov.append(lyric('WITH RIZZ AND AURA, HEY!', (60, 140, 60)))
    x, z = ROWS[NAN_I]
    c = cam_lerp(((x + 1.2, 6.4, -5.2), (x, 4.0, z - 1.2)), ((x + 1.0, 6.3, -4.8), (x, 4.1, z - 1.2)), sg, (54, 52))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov[-1:] if sg > 0.4 else ov, cap_y=1640)

def s5(t, d, G):
    sg = t / d
    items = stage(t, theo=dict(mouth='open', eyes='happy', larm=(2.6, 0.5), rarm=(2.6, 0.5), talk=1.0), others='grin',
                  hale=dict(mouth='open', eyes='happy', larm=(2.6, 0.4), rarm=(2.6, 0.4)))
    items += audience(t, stand=lambda i: True)
    a = math.sin(t * 9)
    items += character(M(T(9.5, STAGE_Y, -6.5), Ry(-0.7)), VICAR, dict(mouth='grin', eyes='happy', larm=(1.3 + 0.5 * a, 0.5), rarm=(1.3 - 0.5 * a, 0.5)), t)
    caps = G['seg']['caps'] if G.get('seg') else []
    tv = next((c0 for c0, c1, c in caps if 'vicar' in c.lower()), d * 0.55)
    if t < tv - 0.1:
        c = aud_cam(t, d)
        ov = [(ui.stamp('THE WHOLE HALL', bg=(160, 30, 40), size=88), 540, 470, 1.0, pop(t, 0.1))]
    else:
        c = cam_lerp(((6.4, 7.2, -2.2), (9.5, STAGE_Y + 3.0, -6.5)), ((6.6, 7.1, -2.6), (9.5, STAGE_Y + 3.1, -6.5)), sg, (50, 48))
        ov = [(ui.stamp('THE VICAR: 6 7', bg=(20, 20, 30), fg=(255, 210, 60), size=84), 540, 470, 1.0, pop(t, tv))]
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, shake=0.01)

def s6(t, d, G):
    sg = t / d
    items = stage(t, theo=dict(mouth='flat', eyes='open'), others='flat', head=True) + audience(t)
    ov = [(ui.stamp('BRAINROT: BANNED', bg=(200, 35, 45), size=86), 540, 470, 1.0, pop(t, d * 0.3))] if sg > 0.3 else []
    if sg > 0.7: ov.append((ui.label_tag('(FOREVER)', bg=(255, 255, 255), size=58), 540, 610))
    return dict(items=items, cam=stage_cam(t, d, 0.4, 0.6), env=hall_env(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    items = stage(t, theo=dict(mouth='grin', eyes='happy', lean=0.5 * min(1, sg * 2), larm=(0.4, 0.2), rarm=(0.4, 0.2)), others='grin') + audience(t, stand=lambda i: True)
    ov = [(ui.stamp('NEXT YEAR: SOLD OUT', bg=(60, 140, 60), size=86), 540, 470, 1.0, pop(t, 0.2))]
    if sg > 0.5: ov.append((ui.label_tag('IN 4 MINUTES', bg=(255, 255, 255), size=58), 540, 610))
    return dict(items=items, cam=stage_cam(t, d, 0.3, 0.1), env=hall_env(t), ov=ov)

def s8(t, d, G):
    items = stage(t, theo=dict(mouth='grin', eyes='happy'))
    ov = [(ui.label_tag('YOUR BEST BRAINROT CHRISTMAS LYRIC?', bg=(20, 20, 30), fg=(255, 210, 60), size=48), 540, 520)]
    return dict(items=items, cam=theo_cam(t, d), env=hall_env(t), ov=ov)

SHOTS = [
    dict(say="[n] School nativity. Theo has one job. [up] Sing Jingle Bells. Solo.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] He walks out. Deep breath. [hype] Jingle bells, skibidi smells, six seven all the way!", fn=s2, music=1.1, sfx=lambda d, v: [(d * 0.35, 'boom', 0.6)]),
    dict(say="[n] The teacher freezes. [flat] The donkey is crying. [n] Even baby Jesus looks shocked.", fn=s3, music=0.3),
    dict(say="[n] Then Nan stands up. [up] Oh what fun it is to ride, with rizz and aura, hey!", fn=s4, music=1.0),
    dict(say="[n] The whole hall joins in. [hype] Dads. Teachers. [n] The vicar's doing the six seven hands.", fn=s5, music=1.2, sfx=[(0.1, 'cheer', 0.7)]),
    dict(say="[n] The head teacher bans brainrot from the nativity. [flat] Forever.", fn=s6, music=0.3, sfx=lambda d, v: [(d * 0.3, 'boom', 0.7)]),
    dict(say="[n] Next year's nativity sold out in four minutes.", fn=s7, music=1.0, sfx=[(0.2, 'ding', 0.6)]),
    dict(say="[n] Comment your best brainrot Christmas lyric.", fn=s8, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
