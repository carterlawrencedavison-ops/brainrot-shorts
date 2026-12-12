"""Short 2 — GTA 6 finally came out (the 15 hour download)."""
import math
from common import *
import ui

OUTFILE = 'Short 2 - The GTA 6 Download.mp4'
HOOK = 'HE WAITED 13 YEARS FOR THIS'
HOOK_BG = (30, 140, 60)
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.24
HIGHLIGHT = ['gta', '6.', '6?', 'fifteen', 'lucia', 'lucia?', 'louder.', 'saxophones', 'map,', 'friends.', 'out.', 'grass.', 'remaining.', 'percent.', 'six.']

KAI = dict(skin=SKIN2, shirt=hexc('2e9e5b'), sleeve=hexc('2e9e5b'), pants=hexc('3a3f4a'), shoes=hexc('f2f2f2'),
           hat=('backcap', hexc('222831')), hair=(hexc('2a1b12'), 'flat'), headphones=hexc('1c1c1c'), seed=2)
MAYA = dict(skin=SKIN, shirt=hexc('f06fa4'), pants=hexc('7ea7d8'), shoes=hexc('ffffff'), hair=(hexc('5a3218'), 'long'), seed=7)
BRO = dict(skin=SKIN2, shirt=hexc('f2a33a'), pants=hexc('3a3f4a'), hair=(hexc('2a1b12'), 'spiky'), scale=0.72, seed=9)

def living_room(t, night=True, tv_col=(0.15, 0.35, 0.9), tv_on=True, lamp_on=True, win_day=0.0, pct=None):
    items = room(floor=hexc('9a6b45'), wall=hexc('d8cbb5'), wall2=hexc('cbbca4'), w=26, d=22, h=12)
    wc = lerpv((0.08, 0.1, 0.25), (0.55, 0.75, 1.0), win_day)
    items += [box(M(T(-8, 6.5, -10.7), S(5, 4, 0.2)), wc, 0.9, 0.02),
              box(M(T(-8, 6.5, -10.6), S(5.4, 0.3, 0.3)), WHITE), box(M(T(-8, 6.5, -10.6), S(0.3, 4.4, 0.3)), WHITE)]
    items += [box(M(T(7.5, 7, -10.7), S(3, 4, 0.1)), hexc('2b2b52'), 0.1, 0.03),      # poster
              box(M(T(7.5, 7.6, -10.62), S(2.2, 1.4, 0.05)), hexc('f2a33a'), 0.2, 0.0),
              box(M(T(0, 0.03, 2), S(12, 0.06, 8)), hexc('7d3c3c'), 0, 0)]                   # rug
    items += tv_stand(0, -8.6, 10)
    if pct is not None and tv_on:
        items += tv(0, 5.4, -8.8, (0.05, 0.07, 0.16), w=9, h=5, glow=0.9)
        items += [box(M(T(0, 5.0, -8.55), S(7.6, 0.7, 0.05)), (0.2, 0.22, 0.3), 0.8, 0)]
        fw = max(0.08, 7.4 * pct / 100)
        items += [box(M(T(-3.7 + fw / 2, 5.0, -8.5), S(fw, 0.5, 0.05)), (0.2, 0.95, 0.4), 1.0, 0)]
        items += [box(M(T(-2.8 + i * 1.2, 6.3, -8.55), S(0.9, 0.35, 0.04)), (0.8, 0.85, 0.95), 0.9, 0) for i in range(4)]
    else:
        items += tv(0, 5.4, -8.8, tv_col if tv_on else (0.03, 0.03, 0.04), w=9, h=5, glow=0.95 if tv_on else 0.0)
    items += couch(0, 4.5, hexc('56607a'), rot=math.pi)
    items += lamp(9, 3, lamp_on)
    items += [box(M(T(-9, 0.8, 4), S(2.5, 1.6, 2.5)), hexc('5b3d29')),                       # side table
              cyl(M(T(-9, 1.9, 4), S(0.6, 0.6, 0.6)), hexc('d23c3c')),                        # can
              box(M(T(-9.6, 1.7, 3.5), S(1.0, 0.2, 1.0)), hexc('f4d35e'))]                    # chips
    return items

def room_env(tv_on=True, lamp_on=True, dark=False, tv_col=(0.3, 0.5, 1.0)):
    L = []
    if tv_on: L.append(((0, 5, -6.5), tuple(c * 1.4 for c in tv_col), 16))
    if lamp_on: L.append(((9, 6.5, 3), (1.0, 0.8, 0.5), 14))
    e = env(INDOOR, sun_dir=(0.4, -1, -0.6), lights=L, shadow_center=(0, 2, 0), shadow_size=18)
    if dark:
        e.update(sun_col=(0.16, 0.2, 0.38), amb_sky=(0.12, 0.14, 0.26), amb_gnd=(0.05, 0.05, 0.08), fog=(0.01, 0.01, 0.03))
    else:
        e.update(sun_col=(0.55, 0.52, 0.58), amb_sky=(0.5, 0.48, 0.55), amb_gnd=(0.3, 0.26, 0.22))
    return e

SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.05)

def kai_sitting(t, extra=None, controller=True):
    root = M(T(0, 0, 4.3), Ry(math.pi))
    pose = dict(SIT, larm=(1.05, -0.35), rarm=(1.05, -0.35), mouth='flat')
    if controller: pose['rprop'] = lambda h: [box(M(h, T(-0.7, -0.1, 0.4), S(1.5, 0.35, 0.7)), (0.12, 0.12, 0.14), 0, 0.08)]
    pose.update(extra or {})
    return character(root, KAI, pose, t)

def back_cam(t, d, push=0.0):
    return cam_lerp(((3.5, 7.5, 13), (0, 4.5, -7)), ((2.5 - push, 6.6, 11 - push * 2), (0, 4.6, -7)), t / d, (50, 46))

def card(pct, sub='15 hours remaining', title='DOWNLOADING...', col=(60, 200, 90)):
    return ui.progress_card(pct, title, sub, col)

def s1(t, d, G):
    items = living_room(t) + kai_sitting(t, dict(talk=0.7, eyes='open'))
    c = cam_lerp(((-5, 6.5, -5.5), (0, 3.8, 4.3)), ((-4, 6.0, -3.8), (0, 4.2, 4.3)), t / d, (50, 46))
    ov = [(ui.stamp('2013  >  2026', bg=(30, 30, 40)), 540, 520, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=room_env())

def s2(t, d, G):
    k = int(3 * t / d); lt = t - k * d / 3
    pop = 1 + 0.3 * (1 - eout(lt / 0.2))
    ov = [(ui.stamp('BEFORE GTA 6', bg=(230, 40, 40), size=96), 540, 470, 1.0, pop)]
    if k == 0:
        items = ground(hexc('7fbf5a')) + building(0, -14, 20, 14, 8, hexc('a3866a'), seed=1)
        root = M(T(0, 0, 0), Ry(0.2))
        items += character(root, KAI, dict(rarm=(1.3, -0.2), larm=(0.2, 0), hpitch=0.35, mouth='grin', eyes='happy',
                                           rprop=phone_prop((0.9, 0.95, 1.0))), t)
        c = cam((3, 5.5, 10), (0, 4, 0), 44); e = env(DAY, shadow_center=(0, 0, 0), shadow_size=15)
    elif k == 1:
        items = ground(hexc('7fbf5a')) + road(0, 300, 10) + building(-20, -16, 14, 12, 8, hexc('8c5a4a'), seed=2) + building(10, -16, 18, 16, 8, hexc('6b7a8f'), seed=3)
        x = -8 + lt * 7
        items += car(x, 0, hexc('e14b4b'), rot=math.pi / 2, roof=False)
        items += character(M(T(x - 0.3, 1.2, 0.9), Ry(math.pi / 2)), BRO, dict(SIT, larm=(1.4, 0), rarm=(1.4, 0), mouth='grin'), t)
        c = cam((x + 4, 4.5, 13), (x, 2.5, 0), 46); e = env(DAY, shadow_center=(x, 0, 0), shadow_size=20)
    else:
        items = ground(hexc('7fbf5a')) + building(0, -14, 20, 14, 8, hexc('a3866a'), seed=1)
        root = M(T(0, 0, 0))
        st = dict(KAI); st.pop('hat'); st.pop('headphones'); st['hair'] = None
        recede = ease(lt / (d / 3 * 0.6))
        items += character(root, st, dict(eyes='wide', mouth='shock', larm=(0.2, 0), rarm=(0.2, 0)), t)
        hc = hexc('2a1b12'); dpt = 1.38 * (1 - 0.6 * recede)
        items.append(box(M(T(0, 5.3, 0.69 - dpt / 2), S(1.35, 0.25, dpt)), hc))
        items.append(box(M(T(0, 4.9, -0.6), S(1.35, 0.9, 0.2)), hc))
        c = cam((0, 5.3, 6.5), (0, 4.9, 0), 38); e = env(DAY, shadow_center=(0, 0, 0), shadow_size=15)
    return dict(items=items, cam=c, env=e, ov=ov)

def s3(t, d, G):
    items = living_room(t, tv_col=(0.1, 0.25, 0.7)) + kai_sitting(t, dict(eyes='wide', mouth='grin', jump=0.25 * abs(math.sin(t * 7))))
    c = back_cam(t, d)
    ov = [(ui.stamp('12:00 AM', bg=(30, 30, 40), size=90), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.2, 0.4)), ov=ov)

def s4(t, d, G):
    items = living_room(t, pct=1) + kai_sitting(t, dict(eyes='wide', mouth='shock'), controller=False)
    k = ease(t / 0.6)
    c = dict(eye=lerpv((0, 5.6, -2), (0, 5.2, 0.2), k), target=(0, 5.0, 4.3), fov=lerp(44, 34, k))
    ov = [(card(1), 540, 520, min(1, t / 0.1), 1 + 0.2 * (1 - eout(t / 0.25)))]
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.8, 0.4)), shake=0.03 if t < 0.5 else 0, flash=max(0, 0.5 - t * 2))

def s5(t, d, G):
    day = 0.5 + 0.5 * math.sin(t * 2.2)
    pct = 1 + min(1, t / d) * 1.4
    items = living_room(t, win_day=day, pct=pct) + kai_sitting(t, dict(eyes='tired', mouth='flat'), controller=False)
    # pile of untouched food plates appearing
    n = int(t / d * 4)
    for i in range(n):
        items += [cyl(M(T(-3 + i * 0.4, 0.1 + i * 0.12, 7.5), S(1.6, 0.1, 1.6)), WHITE)]
    c = back_cam(t, d, 0.8)
    ov = [(card(pct, f'{15 - pct * 0.15:.0f} hours remaining'), 540, 470)]
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.8, 0.4)), ov=ov)

def s6(t, d, G):
    items = living_room(t, pct=2.4) + kai_sitting(t, dict(eyes='tired'), controller=False)
    x = -11 + min(1, t / 1.6) * 6
    walking = t < 1.6
    mroot = M(T(x, 0, 6.5), Ry(math.pi / 2 if walking else 2.4))
    items += character(mroot, MAYA, dict(walk=1.0 if walking else 0, larm=(0.3, 0.9) if not walking else None,
                                         rarm=(0.3, 0.9) if not walking else None, brows='angry', talk=0 if walking else 1.0,
                                         mouth='flat'), t)
    c = cam((2, 7.5, 20), (-4, 3.5, 4), 50)
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.8, 0.4)))

def s7(t, d, G):
    items = living_room(t, pct=2.6)
    stand = ease(t / 0.5)
    kroot = M(T(0, 0, 5.8), Ry(-0.896))
    phase = t / d
    pose = dict(lleg=-1.5 * (1 - stand), rleg=-1.5 * (1 - stand), mouth='flat', brows='angry', talk=0.8 if t > 1.5 else 0)
    if phase > 0.75:
        pose['rarm'] = (1.4, 0); pose['rprop'] = lambda h: [cyl(M(h, T(0, 0, 0.5), Rx(1.2), S(0.18, 1.6, 0.18)), hexc('2e8b3a')),
                                                            ball(M(h, T(0, 0.75, 1.1), S(0.7)), hexc('ff4f7a'), 0.2),
                                                            ball(M(h, T(0.3, 0.6, 1.0), S(0.55)), hexc('ffd23f'), 0.2)]
        pose['mouth'] = 'grin'
    items += character(kroot, KAI, pose, t)
    items += character(M(T(-2.5, 0, 7.8), Ry(2.245)), MAYA, dict(larm=(0.3, 0.9), rarm=(0.3, 0.9), brows='up' if phase > 0.3 else 'angry',
                                                              mouth='shock' if phase > 0.3 else 'flat', eyes='wide' if phase > 0.3 else 'open'), t)
    c = cam_lerp(((8.6, 6.0, 19.0), (-1.25, 4.0, 6.8)), ((7.6, 5.6, 17.5), (-1.25, 4.2, 6.8)), t / d, (46, 44))
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.8, 0.4)))

def kitchen(t):
    items = room(floor=hexc('d9d4c8'), wall=hexc('a9d2c9'), wall2=hexc('9cc4bb'), w=24, d=20, h=12)
    items += [box(M(T(0, 1.8, -8.5), S(20, 3.6, 3)), hexc('f2efe8'), 0, 0.15),
              box(M(T(0, 3.7, -8.5), S(20.4, 0.25, 3.2)), hexc('3b3b40')),
              box(M(T(0, 3.6, -8.2), S(4, 0.4, 2)), hexc('9aa3ad')),
              box(M(T(0, 7.6, -9.6), S(20, 3, 0.8)), hexc('f2efe8'), 0, 0.15),
              box(M(T(8, 5, -9.0), S(3.2, 10, 2.2)), hexc('e0e4ea'), 0, 0.2)]
    for i in range(5):
        items.append(cyl(M(T(-4, 3.95 + i * 0.13, -8.2), S(1.4, 0.1, 1.4)), WHITE))
    return items

def s8(t, d, G):
    items = kitchen(t)
    kroot = M(T(0, 0, -5.8), Ry(0))
    scrub = math.sin(t * 14) * 0.25
    whisper = t > d * 0.62
    items += character(M(kroot, Ry(math.pi)), KAI, dict(larm=(0.9 + scrub, 0.2), rarm=(0.9 - scrub, 0.2), mouth='grin' if whisper else 'flat',
                                                     eyes='happy' if whisper else 'open', hyaw=0.5 if whisper else 0), t)
    items += [ball(M(T(0.2 + i * 0.4, 4.2 + (t * 0.8 + i * 0.3) % 1.5, -7.6), S(0.25)), (0.9, 0.95, 1.0), 0.5) for i in range(5)]  # bubbles
    items += character(M(T(-3.5, 0, 0), Ry(2.6)), MAYA, dict(brows='up', mouth='flat', larm=(0.3, 0.9), rarm=(0.3, 0.9), eyes='open',
                                                          look=(1, 0)), t)
    c = cam_lerp(((6, 7.5, 12), (-1.5, 4, -3)), ((5, 7, 10.5), (-1.5, 4.2, -3)), t / d, (52, 48))
    e = env(INDOOR, sun_col=(0.6, 0.6, 0.6), amb_sky=(0.55, 0.55, 0.55), shadow_center=(0, 2, -3), shadow_size=16)
    ov = []
    if whisper:
        ov.append((ui.stamp('"LUCIA WILL APPRECIATE THIS"', bg=(240, 80, 160), size=60), 540, 470, min(1, (t - d * 0.62) / 0.2)))
    return dict(items=items, cam=c, env=e, ov=ov)

def s9(t, d, G):
    items = kitchen(t)
    items += character(M(T(-6, 0, 1), Ry(0.6)), MAYA, dict(brows='angry', mouth='flat', talk=1 if t > 0.25 else 0, larm=(0.3, 0.9), rarm=(0.3, 0.9)), t)
    k = ease(t / 0.35)
    c = dict(eye=lerpv((-1, 6, 8), (-3.8, 5.3, 4.6), k), target=(-6, 5.0, 1), fov=lerp(46, 36, k))
    e = env(INDOOR, sun_col=(0.6, 0.6, 0.6), amb_sky=(0.55, 0.55, 0.55), shadow_center=(0, 2, -3), shadow_size=16)
    return dict(items=items, cam=c, env=e, shake=0.06 if t < 0.4 else 0, nocap=False, cap_y=1300)

def s10(t, d, G):
    lvl = min(1, 0.25 + 0.75 * t / d)
    pct = 98 if t < d * 0.3 else 99
    items = living_room(t, pct=pct) + kai_sitting(t, dict(eyes='wide', mouth='flat', sweat=True,
                                                                              jump=0.04 * math.sin(t * 40) * lvl), controller=False)
    c = cam_lerp(((0, 5.6, -1.5), (0, 5.0, 4.3)), ((0, 5.3, 0.6), (0, 5.0, 4.3)), t / d, (46, 36))
    ov = [(card(pct, 'almost there...'), 540, 430), (ui.meter(lvl), 540, 1560)]
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.8, 0.4)), ov=ov, shake=0.04 * lvl, vig=0.45 + 0.2 * lvl)

def s11(t, d, G):
    off = t > 0.55
    items = living_room(t, tv_on=not off, lamp_on=not off, pct=99) + kai_sitting(t, dict(eyes='wide', mouth='shock'), controller=False)
    if off:
        c = cam((3.5, 7.5, 13), (0, 4.5, -7), 50)
        e = room_env(False, False, dark=True)
    else:
        c = cam((0, 5.3, 0.6), (0, 5.0, 4.3), 36); e = room_env(tv_col=(0.2, 0.8, 0.4))
    ov = [] if off else [(card(99, 'almost there...'), 540, 430)]
    return dict(items=items, cam=c, env=e, flash=0.8 if 0.55 < t < 0.62 else 0, flash_col=(0, 0, 0), vig=0.6)

def s12(t, d, G):
    turn = ease((t - 0.6) / 1.8)
    items = living_room(t, tv_on=False, lamp_on=False) + kai_sitting(t, dict(eyes='open', mouth='flat', hyaw=-math.pi * 0.0 + turn * 0.0,
                                                                              hpitch=0.0), controller=False)
    # camera off to the side; Kai turns head toward it
    items = living_room(t, tv_on=False, lamp_on=False)
    items += kai_sitting(t, dict(eyes='open', mouth='flat', hyaw=-1.2 * turn), controller=False)
    k = ease((t - 1.5) / (d - 1.5))
    c = dict(eye=lerpv((7, 5.5, -1.5), (4.3, 5.2, 0.5), k), target=(0, 5.0, 4.3), fov=lerp(46, 34, k))
    e = room_env(False, False, dark=True)
    e['lights'] = [((5, 7, 0), (0.35, 0.4, 0.7), 14)]
    return dict(items=items, cam=c, env=e, vig=0.6)

def s13(t, d, G):
    items = living_room(t, pct=0.5 if t > 0.3 else None, tv_on=t > 0.3) + kai_sitting(t, dict(eyes='tired', mouth='sad', tear=True, hpitch=0.25), controller=False)
    c = back_cam(t, d)
    on = t > 0.3
    ov = [(card(0, '15 hours remaining', title='DOWNLOAD RESTARTED', col=(230, 60, 60)), 540, 470, 1.0 if on else 0)]
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.8, 0.4)) if on else room_env(False, False, dark=True),
                ov=ov, flash=0.5 if 0.3 < t < 0.4 else 0)

def outdoors(t):
    items = ground(hexc('6cc24a'))
    items += [box(M(T(-60 + i * 30, 4 + (i % 3) * 3, -90 - (i % 2) * 20), S(40, 8 + (i % 3) * 6, 30)), hexc('5aa83e'), 0, 0.5) for i in range(5)]
    for i, (x, z) in enumerate(((-14, -10), (12, -16), (-24, -28), (26, -30), (4, -40), (-40, -45), (40, -50), (-8, 14), (18, 10))):
        items += [box(M(T(x, 2, z), S(1.2, 4, 1.2)), hexc('7a4e2c')),
                  box(M(T(x, 5.5, z), Ry(i), S(4.5, 3.5, 4.5)), hexc('3f9d3a'), 0, 0.3),
                  box(M(T(x, 7.6, z), Ry(i + 0.4), S(2.8, 1.6, 2.8)), hexc('4fb346'), 0, 0.3)]
    for i in range(7):  # clouds
        x = -80 + i * 28 + t * 1.5
        items += [box(M(T(x, 38 + (i % 3) * 5, -110), S(14, 3, 6)), WHITE, 0.6, 0.4), box(M(T(x + 3, 40 + (i % 3) * 5, -110), S(7, 3, 5)), WHITE, 0.6, 0.4)]
    for i in range(10):  # skyline
        items.append(box(M(T(60 + i * 7, 12 + (i * 5) % 20, -150), S(6, 24 + (i * 9) % 30, 6)), hexc('8aa3c2'), 0.2, 0.2))
    # house behind
    items += building(-6, 6, 14, 9, 10, hexc('d8cbb5'), seed=4, rot=math.pi)
    for i in range(3):  # birds
        bx = -20 + (t * 6 + i * 8) % 50
        items += [box(M(T(bx, 22 + i * 2, -40), Rz(math.sin(t * 10 + i) * 0.5), S(1.2, 0.15, 0.4)), (0.15, 0.15, 0.2))]
    return items

def s14(t, d, G):
    items = outdoors(t)
    walk = t < d * 0.45
    z = -1 - min(t, d * 0.45) * 3.0
    root = M(T(0, 0, z), Ry(math.pi))
    lookup = ease((t - d * 0.6) / 0.6)
    items += character(root, KAI, dict(walk=1.0 if walk else 0, eyes='wide' if not walk else 'open', mouth='shock' if lookup > 0.5 else 'flat',
                                       hpitch=-0.5 * lookup, look=(0, 1 * lookup)), t)
    if walk:
        c = cam((2.5, 5, z + 9), (0, 4, z), 48)
    else:
        c = cam_lerp(((2.5, 5, z + 9), (0, 4, z)), ((0, 2.5, z - 6), (0, 6, z)), (t - d * 0.45) / 1.0, (48, 50))
    e = env(DAY, shadow_center=(0, 0, z), shadow_size=24, fog_d=0.004)
    return dict(items=items, cam=c, env=e)

def s15(t, d, G):
    items = outdoors(t)
    z = -1 - 0.45 * G['seg']['dur'] * 3.0
    root = M(T(0, 0, z), Ry(math.pi))
    items += character(root, KAI, dict(larm=(1.6, 1.1), rarm=(1.6, 1.1), mouth='grin', eyes='happy', hpitch=-0.15), t)
    c = cam_lerp(((0.6, 6.0, z + 10), (0, 3.2, z - 20)), ((0.6, 11, z + 14), (0, 3.5, z - 30)), t / d, (55, 58))
    e = env(DAY, shadow_center=(0, 0, z), shadow_size=30, fog_d=0.004)
    return dict(items=items, cam=c, env=e)

def s16(t, d, G):
    items = living_room(t, pct=3) + kai_sitting(t, dict(eyes='tired', mouth='flat'), controller=False)
    c = back_cam(t, d)
    ov = [(card(3, '14 hours remaining'), 540, 470)]
    return dict(items=items, cam=c, env=room_env(tv_col=(0.2, 0.8, 0.4)), ov=ov)

SHOTS = [
    dict(say="For thirteen years, Kai said the same sentence. We got this, before G T A six.",
         cap="For thirteen years, Kai said the same sentence. We got this, before GTA 6.", fn=s1, sfx=[(0, 'whoosh', 0.6)]),
    dict(say="New phone? Before G T A six. His little brother learned to drive? Before G T A six. His hairline moved back? Before G T A six.",
         cap="New phone? Before GTA 6. His little brother learned to drive? Before GTA 6. His hairline moved back? Before GTA 6.", fn=s2,
         sfx=lambda d, v: [(0, 'pop', 0.7), (d / 3, 'pop', 0.7), (2 * d / 3, 'pop', 0.7)]),
    dict(say="And then, it finally came out. Kai bought it at midnight, hit download, and the bar said...", fn=s3,
         sfx=[(0, 'whoosh', 0.6), (0.2, 'ding', 0.4)]),
    dict(say="Fifteen hours remaining.", fn=s4, pad=0.9, music=0.0, sfx=[(0, 'boom', 1.0)]),
    dict(say="Kai didn't move. Didn't eat. Didn't blink. He just sat there, watching the bar. One percent. Two percent.", fn=s5),
    dict(say="Then his girlfriend Maya walks in like, are you seriously gonna sit there all day?", fn=s6, sfx=[(0, 'door', 0.6)]),
    dict(say="Kai stands up. Looks her dead in the eye. And says, I'll do the washing up. And the hoovering. And I'll get you flowers.", fn=s7,
         sfx=lambda d, v: [(d * 0.75, 'ding', 0.5)]),
    dict(say="Maya's confused. He's never washed a plate in his life. And every time he finishes a chore, he whispers... Lucia will appreciate this.", fn=s8,
         sfx=lambda d, v: [(d * 0.62, 'riser', 0.0), (d * 0.62, 'pop', 0.7)]),
    dict(say="Maya just goes... who is Lucia?", fn=s9, pre=0.2, pad=0.6, music=0.0, sfx=[(0, 'scratch', 0.9), (0.25, 'boom', 0.7)]),
    dict(say="Ninety eight percent. Ninety nine. The whole street can feel it. The saxophones are getting louder.", fn=s10,
         sax=1.0, music=0.25, sfx=[(0, 'riser', 0.5)]),
    dict(say="And then... the power goes out. The entire street.", fn=s11, music=0.0, pad=0.6,
         sfx=[(0.5, 'power_down', 1.0)]),
    dict(say="Kai doesn't scream. He doesn't cry. He just slowly turns, and looks at the camera, like he's in a documentary.", fn=s12,
         music=0.0, pad=0.8),
    dict(say="Power comes back. Download restarted. Fifteen hours remaining.", fn=s13, music=0.2,
         sfx=lambda d, v: [(0.3, 'ding', 0.6), (d - 2.4, 'sad_trombone', 0.9)], pad=0.9),
    dict(say="So Kai did something he hasn't done in years. He went outside. Touched grass. And looked up at the actual sky.", fn=s14,
         music=1.2, sfx=[(0, 'door', 0.6)]),
    dict(say="And honestly? What an incredible map, my friends.", fn=s15, music=1.4, pad=0.8),
    dict(say="Comment how long your download took. Kai's is still going.", fn=s16, pad=1.2, sfx=[(0, 'pop', 0.7)]),
]
