"""Short 116 — Mum announces NO TURKEY this Christmas ('Doomsday... not really' reaction trend). Family reactions, then the twist: the nut roast is shaped like a turkey. ~45s, dinner. Manual batch 2026-12-20, original voice."""
import math
from common import *
from lib2 import *
import ui
from v3 import lounge_env, MUM, DAD
from v21 import GARY
from v26 import dinner, SEATS, seat_cam, CAST
from v19 import SITC
from v17 import pop

OUTFILE = 'Short 116 - Mum Said No Turkey This Year.mp4'
HOOK = 'MUM SAID NO TURKEY THIS YEAR'
HOOK_BG = (130, 70, 20)
MUSIC = 'lofi'; BPM = 80; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1160; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['turkey', 'nut', 'roast', 'november', 'legal', 'nan', 'grandad', 'shaped']

def wide(t, d):
    return cam_lerp(((10, 12, 16), (0, 3.2, 0)), ((9, 11.5, 14.5), (0, 3.3, 0)), t / d, (50, 48))

def mum_stand(t, p=None):
    x, z, _ = SEATS['mum']
    q = dict(mouth='flat', eyes='open', larm=(0.4, 0.1), rarm=(0.4, 0.1)); q.update(p or {})
    return character(M(T(x, 0, z - 1.4)), MUM, q, t)

def gary_seat(t, p=None):
    x, z, yaw = SEATS['you']
    q = dict(SITC, mouth='flat'); q.update(p or {})
    return character(M(T(x, 0, z), Ry(yaw)), GARY, q, t)

def table_items(t, poses=None, skip=('you',), gary=None):
    items = dinner(t, poses or {}, pigs=1, skip=skip)
    if 'you' in skip: items += gary_seat(t, gary)
    return items

FROZEN = dict(mouth='flat', eyes='wide')

def s1(t, d, G):
    sg = t / d
    said = sg > 0.4
    poses = {k: dict(FROZEN if said else dict(mouth='smile')) for k in SEATS if k not in ('mum', 'you')}
    items = table_items(t, poses, skip=('you', 'mum'), gary=FROZEN if said else dict(mouth='grin')) + mum_stand(t, dict(talk=0.8 if said else 0, mouth='open' if said else 'smile', larm=(1.2, 0.5), rarm=(1.2, 0.5)))
    ov = [(ui.stamp('NO TURKEY', bg=(200, 35, 45), size=110, rot=-4), 540, 480, 1.0, pop(t, d * 0.55))] if sg > 0.55 else []
    return dict(items=items, cam=wide(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    drop = max(0, (sg - 0.3) / 0.25)
    poses = {k: dict(FROZEN) for k in SEATS if k not in ('mum', 'you')}
    poses['grandad'] = dict(FROZEN, rarm=(1.5, 0.1), larm=(0.6, 0.1))
    items = table_items(t, poses, skip=('you', 'mum'), gary=FROZEN) + mum_stand(t)
    x, z, _ = SEATS['grandad']
    fy = 4.2 - 1.2 * min(1, drop * drop)
    items += [box(M(T(x + 0.9, fy, z + 1.4), Rz(1.2 * min(1, drop)), S(0.12, 1.0, 0.12)), (0.75, 0.75, 0.78), 0.3, 0.02)]
    ov = []
    if sg > 0.6: ov.append((ui.label_tag('HELD SINCE NOVEMBER', bg=(255, 255, 255), size=56), 540, 470))
    return dict(items=items, cam=seat_cam('grandad', dist=6.5, side=0.6, fov=40), env=lounge_env(t), ov=ov, cap_y=1640)

def s3(t, d, G):
    sg = t / d
    poses = {k: dict(FROZEN) for k in SEATS if k not in ('mum', 'you')}
    poses['dad'] = dict(mouth='open' if sg < 0.5 else 'flat', talk=0.8 if sg < 0.5 else 0, eyes='wide', larm=(1.3, 0.5), rarm=(1.3, 0.5))
    items = table_items(t, poses, skip=('you', 'mum'), gary=FROZEN) + mum_stand(t, dict(mouth='smile' if sg > 0.55 else 'flat', talk=0.8 if sg > 0.55 else 0))
    if sg < 0.5:
        c = seat_cam('dad', dist=6.5, side=-0.6, fov=40)
        ov = []
    else:
        x, z, _ = SEATS['mum']
        c = dict(eye=(x + 1.0, 6.2, z + 9.0), target=(x, 4.8, z - 1.4), fov=40)
        ov = [(ui.stamp('NUT ROAST', bg=(130, 70, 20), size=110), 540, 470, 1.0, pop(t, d * 0.62))] if sg > 0.62 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

PHONE = lambda h: [box(M(h, T(0, -0.35, 0.25), S(0.4, 0.75, 0.12)), (0.12, 0.12, 0.14), 0.2, 0.02)]

def s4(t, d, G):
    sg = t / d
    poses = {k: dict(FROZEN) for k in SEATS if k not in ('mum', 'you')}
    phone = sg > 0.6
    poses['nan'] = dict(mouth='smile' if sg < 0.3 else 'flat', eyes='happy' if sg < 0.3 else 'open', talk=0.7 if phone else 0,
                        rarm=(2.4, -0.15) if phone else (0.5, 0.0), rprop=PHONE if phone else None, hyaw=0.6 if phone else 0)
    items = table_items(t, poses, skip=('you', 'mum'), gary=FROZEN) + mum_stand(t)
    ov = [(ui.label_tag('"THAT\'S LOVELY"', bg=(255, 255, 255), size=58), 540, 470)] if sg < 0.3 else \
         [(ui.label_tag('NAN: NOT FINE', bg=(200, 35, 45), fg=(255, 255, 255), size=58), 540, 470)]
    if phone: ov.append((ui.label_tag('CALLING: HER SISTER', bg=(20, 20, 30), fg=(255, 210, 60), size=52), 540, 590))
    return dict(items=items, cam=seat_cam('nan', dist=6.5, side=0.6, fov=40), env=lounge_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    sg = t / d
    poses = {k: dict(FROZEN) for k in SEATS if k not in ('mum', 'you')}
    poses['theo'] = dict(mouth='flat', eyes='open', rarm=(1.6, -0.1), larm=(1.6, -0.1), rprop=PHONE, hpitch=0.1) if sg > 0.5 else dict(FROZEN)
    gary = dict(mouth='open', talk=0.8, eyes='wide', larm=(1.4, 0.5), rarm=(1.4, 0.5)) if sg < 0.5 else dict(FROZEN)
    items = table_items(t, poses, skip=('you', 'mum'), gary=gary) + mum_stand(t)
    c = seat_cam('you', dist=6.5, side=0.8, fov=42) if sg < 0.5 else seat_cam('theo', dist=6.5, side=-0.6, fov=40)
    ov = [(ui.label_tag('"IS THAT EVEN LEGAL?"', bg=(255, 255, 255), size=56), 540, 470)] if sg < 0.5 else \
         [(ui.label_tag('SEARCHING: IS NO TURKEY ILLEGAL', bg=(255, 255, 255), size=48), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s6(t, d, G):
    sg = t / d
    cheer = sg > 0.55
    poses = {k: (dict(mouth='open', eyes='happy', larm=(2.8, 0.4), rarm=(2.8, 0.4)) if cheer else dict(FROZEN)) for k in SEATS if k not in ('mum', 'you')}
    items = table_items(t, poses, skip=('you', 'mum'), gary=poses['dad']) + mum_stand(t, dict(mouth='grin', eyes='happy', talk=0.8 if sg < 0.55 else 0, larm=(1.6, 0.6), rarm=(1.6, 0.6)))
    ov = [(ui.stamp('GOT YOU!', bg=(60, 140, 60), size=110), 540, 470, 1.0, pop(t, d * 0.15))] if sg > 0.15 else []
    return dict(items=items, cam=wide(t, d), env=lounge_env(t), ov=ov, shake=0.015 if cheer else 0)

def nut_turkey(m):
    nut = hexc('8a5a2a')
    out = [cyl(M(m, T(0, 0.05, 0), S(3.2, 0.12, 3.2)), WHITE), ball(M(m, T(0, 0.75, 0), S(2.2, 1.4, 1.7)), nut, 0.0)]
    for s in (-1, 1):
        out += [ball(M(m, T(0.9 * s, 0.6, 0.6), S(0.7, 0.6, 0.9)), hexc('7a4a22')), box(M(m, T(1.05 * s, 0.6, 1.1), S(0.15, 0.15, 0.4)), WHITE)]
    for i in range(14):
        a = i * 2.4; out.append(ball(M(m, T(math.cos(a) * 0.9, 0.9 + 0.35 * math.sin(i), math.sin(a) * 0.7), S(0.18)), hexc('d8b070')))
    return out

def s7(t, d, G):
    sg = t / d
    reveal = sg > 0.35
    poses = {k: dict(mouth='shock' if reveal else 'grin', eyes='wide' if reveal else 'happy') for k in SEATS if k not in ('mum', 'you')}
    poses['dad'] = dict(SITC, mouth='shock' if reveal else 'grin', eyes='wide', larm=(1.3, 0.1), rarm=(1.3, 0.1))
    items = table_items(t, poses, skip=('you', 'mum', 'dad'), gary=dict(mouth='shock' if reveal else 'grin', eyes='wide')) + mum_stand(t, dict(mouth='grin', eyes='happy'))
    x, z, yaw = SEATS['dad']
    items += character(M(T(x + 1.2, 0, z), Ry(yaw)), DAD, dict(mouth='shock' if reveal else 'grin', eyes='wide', larm=(1.3, 0.1), rarm=(1.3, 0.1)), t)
    items += nut_turkey(M(T(x - 1.9, 3.25, z), Ry(-math.pi / 2), S(0.62)))
    c = cam_lerp(((x - 7.5, 8.0, 3.0), (x + 0.6, 3.8, z)), ((x - 6.8, 7.6, 2.6), (x + 0.6, 3.9, z)), sg, (46, 44))
    ov = [(ui.stamp('NUT ROAST', bg=(130, 70, 20), size=100), 540, 470, 1.0, pop(t, d * 0.35))] if reveal else []
    if sg > 0.65: ov.append((ui.label_tag('(TURKEY SHAPED)', bg=(255, 255, 255), size=58), 540, 610))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640, shake=0.02 if 0.35 < sg < 0.45 else 0)

def s8(t, d, G):
    poses = {k: dict(mouth='flat', eyes='tired') for k in SEATS if k not in ('mum', 'you')}
    items = table_items(t, poses, skip=('you', 'mum'), gary=dict(mouth='flat', eyes='tired')) + mum_stand(t, dict(mouth='grin'))
    ov = [(ui.label_tag('WHAT WOULD YOUR FAMILY DO?', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 520)]
    return dict(items=items, cam=wide(t, d), env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Christmas dinner. Mum stands up. [drama] This year, we're not having turkey.", fn=s1, sfx=lambda d, v: [(d * 0.55, 'boom', 0.7)]),
    dict(say="[n] Nobody moves. [flat] Grandad drops his fork. [n] He's been holding it since November.", fn=s2, music=0.3, sfx=lambda d, v: [(d * 0.4, 'thud', 0.5)]),
    dict(say="[n] Dad asks, [q] what are we having then? [n] Mum says, | [up] nut roast.", fn=s3, music=0.3),
    dict(say="[n] Nan says, that's lovely. [flat] Nan is not fine. [n] Nan is already on the phone to her sister.", fn=s4, music=0.5),
    dict(say="[n] Uncle Gary says, [q] is that even legal? [n] Theo googles it.", fn=s5, music=0.6),
    dict(say="[n] Then Mum laughs. [up] Got you! The turkey's in the oven! [hype] Everyone cheers.", fn=s6, music=1.1, sfx=lambda d, v: [(d * 0.55, 'cheer', 0.7)]),
    dict(say="[n] Dad brings it out. [drama] It's a nut roast. [flat] Shaped like a turkey.", fn=s7, music=0.4, sfx=lambda d, v: [(d * 0.35, 'boom', 0.7)]),
    dict(say="[n] Comment what your family would do with no turkey. [flat] Be honest.", fn=s8, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
