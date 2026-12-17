"""Short 79 — 'In this town, the number above your head isn't how old you are. It's how old you act.' Grandad is seven (on a scooter since Tuesday); Nan is nineteen (at a festival, in December); Dad is fourteen (lost at FIFA, slammed his door); the baby next door is forty-two (reads the paper and sighs). Ned is eleven, his number says eighty-five: bed by eight, loves a nice cup of tea, complains about the heating; picked last for the snowball fight, after the baby. Christmas dinner: everyone's number drops (Grandad loses the cracker: three; Dad loses at Monopoly: nine; Mum burns the turkey: two, on the floor). Somebody has to be the grown-up: Ned carves, makes the gravy, sorts out the Monopoly. Grandad's present: a sledge. First time down the hill his number drops 85, 40, 11... 6. For one afternoon he was six; Grandad was seven; he still beat him. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge, lounge_env, kitchen
from v8 import chair
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk, street, day_env, to_screen, HEAD
from v71 import room_env
from lib4 import turkey

OUTFILE = 'Short 79 - How Old You Act Town.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 790; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'seven.': '7.', 'fourteen.': '14.', 'forty-two.': '42.', 'eleven.': '11.', 'eighty-five.': '85.', 'eight.': '8.',
           'three.': '3.', 'Nine.': '9.', 'two.': '2.', 'Eighty-five.': '85.', 'Forty.': '40.', 'Eleven.': '11.', 'Six!': '6!', 'six.': '6.', 'nineteen.': '19.', 'Eleven': '11'}
HIGHLIGHT = ['19.', 'act.', '7.', '14.', '42.', 'ned.', '85.', 'tea.', 'heating.', 'baby.', 'dropping.', '3.', '9.', '2.', 'grown-up.', 'sledge.', '6!', '6.', 'me.', 'head?']

NED = dict(skin=SKIN, shirt=hexc('c9a46a'), sleeve=hexc('c9a46a'), pants=hexc('4a4a52'), hair=(hexc('5c3317'), 'flat'), scale=0.8, seed=791,
           glasses=hexc('222222'))
DADX = dict(DAD, shirt=hexc('2f7de0'))
BABY = dict(skin=SKIN2, shirt=hexc('f2b8c8'), sleeve=hexc('f2b8c8'), pants=hexc('f2b8c8'), hair=None, scale=0.45, seed=792)
GRANX = dict(GRANDAD, hat=('backcap', hexc('d42a2a')))
TZ = -2.0
TABLE_Y = 3.25
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.1)

# ---------- helpers ----------
def num(cam, x, z, n, s=1.0, dy=0.0, hot=False, t=None, t0=0.0, size=64):
    """the floating number above someone's head"""
    img = ui.label_tag(str(n), bg=(230, 40, 40) if hot else (20, 20, 30), fg=(255, 255, 255) if hot else (255, 210, 60), size=size)
    sx, sy = to_screen(cam, (x, HEAD * s + 1.3 + dy, z))
    sc = pop(t, t0) if t is not None else 1.0
    return (img, sx, sy, 1.0, sc)

def scooter(m):
    return [box(M(m, T(0, 0.25, 0), S(0.7, 0.12, 2.6)), hexc('d42a2a')), box(M(m, T(0, 1.9, 1.1), S(0.12, 3.4, 0.12)), hexc('aaaaaa')),
            box(M(m, T(0, 3.6, 1.1), S(1.6, 0.12, 0.12)), hexc('222222')),
            cyl(M(m, T(0, 0.2, 1.2), Rz(math.pi / 2), S(0.4, 0.2, 0.4)), hexc('222222')), cyl(M(m, T(0, 0.2, -1.2), Rz(math.pi / 2), S(0.4, 0.2, 0.4)), hexc('222222'))]

def paper_prop(hand):
    return [box(M(hand, T(-0.5, -0.3, 0.7), Rx(-0.9), S(1.4, 0.9, 0.04)), hexc('eeeae0'))]

def tea_prop(hand):
    return [cyl(M(hand, T(0, -0.1, 0.5), S(0.35, 0.4, 0.35)), WHITE), cyl(M(hand, T(0, 0.08, 0.5), S(0.3, 0.05, 0.3)), hexc('8a5a30'))]

def knife_prop(hand):
    return [box(M(hand, T(0, -0.1, 0.6), Rx(-1.2), S(0.12, 1.2, 0.05)), hexc('cccccc'), 0.1)]

def snowball_prop(hand):
    return [ball(M(hand, T(0, -0.1, 0.5), S(0.4)), WHITE)]

def cracker_prop(hand):
    return [cyl(M(hand, T(0.4, -0.1, 0.5), Rz(math.pi / 2), S(0.25, 0.6, 0.25)), hexc('d42a2a'))]

def sledge(m):
    return [box(M(m, T(0, 0.45, 0), S(1.6, 0.18, 3.0)), hexc('c0392b')), box(M(m, T(-0.7, 0.15, 0), S(0.12, 0.3, 3.2)), hexc('aaaaaa')),
            box(M(m, T(0.7, 0.15, 0), S(0.12, 0.3, 3.2)), hexc('aaaaaa')), box(M(m, T(0, 0.9, 1.55), Rx(0.5), S(1.6, 0.8, 0.12)), hexc('c0392b'))]

def dinner(t):
    items = kitchen(t) + dining_table(0, TZ, w=8, d=3) + turkey(M(T(0, TABLE_Y, TZ), S(0.7)))
    for x in (-2.4, 2.4):
        items += chair(x, TZ - 2.2, 0.0)
    return items

def hill_env():
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=40)

def hill(t, n=30):
    items = ground(hexc('f4f6fa')) + [box(M(T(0, -2.0, -20), Rx(0.28), S(60, 6, 50)), hexc('eef2f8'), 0, 0)]
    items += tree_pine(-12, -18, 1.2, snow=True, star=False) + tree_pine(13, -22, 1.4, snow=True, star=False) + tree_pine(-16, -30, 1.3, snow=True, star=False)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 20)
    P = [(-3.2, 0.2, GRANX, 0.45, 7), (0.0, -0.4, DADX, 0.0, 14), (3.2, 0.2, MUM, -0.45, 38)]
    for (x, z, sty, yaw, n) in P:
        items += character(M(T(x, 0, z), Ry(yaw)), sty, dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-3.2, 0, 0.2), (3.2, 0, 0.2)], (0.0, 0.15, 1), fov=40, margin=1.2, height=6.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.3:
        for i, (x, z, sty, yaw, n) in enumerate(P):
            ov.append(num(c, x, z, n, t=t, t0=d * (0.3 + 0.08 * i)))
    if sg > 0.6: ov.append(st('HOW OLD YOU ACT', t, d * 0.6, size=96, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_grandad(t, d, G):
    sg = t / d
    x = -3 + sg * 4; z0 = -2.0 + sg * 2.5
    items = street(t, 10) + scooter(M(T(x, 0, z0), Ry(0.75)))
    items += character(M(T(x, 0.35, z0), Ry(0.75)), GRANX, dict(mouth='grin', eyes='happy', larm=(1.5, 0.0), rarm=(1.5, 0.0), lleg=0.4), t)
    c = frame_cam([(-3, 0, 0), (3, 0, 0)], (0.0, 0.15, 1), fov=40, margin=1.2, height=5.5)
    ov = [tag('GRANDAD, 81'), num(c, x, z0, 7, dy=0.4, hot=True)]
    if sg > 0.5: ov.append(st('ON A SCOOTER SINCE TUESDAY', t, d * 0.5, size=62, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

NANF = dict(NAN, hat=('headband', hexc('ff3a9a')), glasses=hexc('111111'))
def s_nan(t, d, G):
    sg = t / d
    items = street(t, 10)
    items += crowd(t, 4, 0, -7.5, spread=(6.5, 0.8), seed=97, dance=1.2, mood='grin', face_to=(0, 2))
    b = abs(math.sin(t * 6)) * 0.4
    items += character(M(T(0, 0, 0.8), Ry(0.0)), NANF, dict(mouth='grin', eyes='happy', jump=b, larm=(2.9, 0.3), rarm=(2.9, -0.3), hroll=math.sin(t * 3) * 0.2), t)
    c = frame_cam([(-2.5, 0, 0.8), (2.5, 0, 0.8)], (0.0, 0.15, 1), fov=40, margin=1.25, height=5.5)
    ov = [tag('NAN, 84'), num(c, 0, 0.8, 19, dy=b, hot=True)]
    if sg > 0.5: ov.append(st('AT A FESTIVAL. IN DECEMBER.', t, d * 0.5, bg=(255, 58, 154), size=60, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_dad(t, d, G):
    sg = t / d
    items = lounge(t)
    rage = sg > 0.45
    items += character(M(T(0, 0, 0.5), Ry(0.0)), DADX, dict(mouth='shock' if rage else 'flat', eyes='wide' if rage else 'open',
                       larm=(2.8, 0.4) if rage else (1.2, 0.2), rarm=(2.8, -0.4) if rage else (1.2, -0.2),
                       rprop=controller_prop if not rage else None, jump=0.25 * abs(math.sin(t * 9)) if rage else 0), t)
    c = frame_cam([(-1.8, 0, 0.5), (1.8, 0, 0.5)], (0.0, 0.15, 1), fov=40, margin=1.4, height=6.0)
    ov = [tag('DAD, 45'), num(c, 0, 0.5, 14, hot=True)]
    if sg > 0.55: ov.append(st('LOST AT FIFA', t, d * 0.55, size=96, y=1460))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.5 if 0.85 < sg < 0.95 else 0, cap_y=1720)

def s_baby(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -1.5)
    items += character(M(T(0, 1.3, -1.0), Ry(0.0)), BABY, dict(lleg=-1.5, rleg=-1.5, mouth='flat', eyes='tired', larm=(0.7, 0.3), rarm=(0.7, -0.3), rprop=paper_prop), t)
    c = frame_cam([(-1.5, 0, -1.0), (1.5, 0, -1.0)], (0.0, 0.2, 1), fov=38, margin=1.2, height=4.0)
    ov = [tag('BABY NEXT DOOR, 1'), num(c, 0, -1.0, 42, s=0.45, dy=1.3)]
    if sg > 0.55: ov.append(st('*SIGHS*', t, d * 0.55, bg=(30, 30, 40), size=110, y=1460))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 10)
    items += character(M(T(0, 0, 0.5), Ry(0.0)), NED, dict(mouth='flat', eyes='tired', larm=(0.4, 0.4), rarm=(0.4, -0.4)), t)
    c = frame_cam([(-1.5, 0, 0.5), (1.5, 0, 0.5)], (0.0, 0.15, 1), fov=38, margin=1.5, height=4.5)
    ov = [tag('NED, 11')]
    if sg > 0.55: ov.append(num(c, 0, 0.5, 85, s=0.8, hot=True, t=t, t0=d * 0.55, size=80))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_oldman(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -1.5)
    ph = min(2, int(sg * 3))
    if ph == 0:
        pose = dict(mouth='smile', eyes='closed', larm=(0.3, 0.2), rarm=(0.3, -0.2))
    elif ph == 1:
        pose = dict(mouth='smile', eyes='happy', rarm=(1.4, -0.2), rprop=tea_prop)
    else:
        pose = dict(mouth='open', eyes='open', talk=1.0, larm=(1.0, 0.6), rarm=(1.0, -0.6))
    items += character(M(T(0, 1.3, -1.0), Ry(0.0)), NED, dict(lleg=-1.5, rleg=-1.5, **pose), t)
    c = frame_cam([(-1.5, 0, -1.0), (1.5, 0, -1.0)], (0.0, 0.2, 1), fov=38, margin=1.6, height=4.5)
    txt = ['BED BY 8PM', 'A NICE CUP OF TEA', "IT'S FREEZING IN HERE"][ph]
    ov = [tag(txt), num(c, 0, -1.0, 85, s=0.8, dy=0.8)]
    return dict(items=items, cam=c, env=room_env(t, 0.7 if ph == 0 else 1.2), ov=ov, cap_y=1720)

def s_snowball(t, d, G):
    sg = t / d
    items = street(t, 30)
    items += crowd(t, 5, 0, -3.5, spread=(4.5, 0.8), seed=79, dance=0.6, mood='grin', face_to=(0, 2))
    items += character(M(T(2.8, 0, 1.2), Ry(-0.3)), BABY, dict(mouth='grin', eyes='happy', rarm=(2.4, -0.2), rprop=snowball_prop), t) if sg < 0.55 else []
    items += character(M(T(-1.5, 0, 1.2), Ry(0.2)), NED, dict(mouth='sad', eyes='tired'), t)
    c = frame_cam([(-4.5, 0, -3.5), (4.5, 0, -3.5), (-1.5, 0, 1.2)], (0.0, 0.18, 1), fov=40, margin=1.0, height=5.5)
    ov = [tag('SNOWBALL FIGHT: TEAM PICKS')]
    if sg > 0.55: ov.append(st('PICKED AFTER THE BABY', t, d * 0.55, bg=(30, 30, 40), size=70, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_dinner(t, d, G):
    sg = t / d
    items = dinner(t)
    items += character(M(T(-2.4, 0, TZ - 1.9), Ry(0.0)), GRANX, dict(SIT, mouth='smile', eyes='happy'), t)
    items += character(M(T(2.4, 0, TZ - 1.9), Ry(0.0)), DADX, dict(SIT, mouth='smile', eyes='happy'), t)
    items += character(M(T(-4.8, 0, TZ + 1.2), Ry(0.8)), MUM, dict(mouth='grin', eyes='happy'), t)
    c = frame_cam([(-4.8, 0, TZ + 1.2), (3.4, 0, TZ - 1.9)], (0.0, 0.5, 1), fov=40, margin=1.1, height=6.0, lift=-0.4)
    drop = sg > 0.55
    ov = [tag('CHRISTMAS DINNER'), num(c, -2.4, TZ - 1.9, 7, dy=-0.6), num(c, 2.4, TZ - 1.9, 14, dy=-0.6), num(c, -4.8, TZ + 1.2, 38)]
    if drop: ov.append(st('NUMBERS DROPPING', t, d * 0.55, size=86, y=1460))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

def s_meltdown(t, d, G):
    sg = t / d
    items = dinner(t)
    g_cry = sg > 0.05; d_sulk = sg > 0.35; m_floor = sg > 0.62
    items += character(M(T(-2.4, 0, TZ - 1.9), Ry(0.0)), GRANX, dict(SIT, mouth='sad' if g_cry else 'smile', eyes='closed' if g_cry else 'open',
                       larm=(2.6, 0.6), rarm=(2.6, -0.6), rprop=cracker_prop), t)
    items += character(M(T(2.4, 0, TZ - 1.9), Ry(0.0)), DADX, dict(SIT, mouth='sad' if d_sulk else 'flat', eyes='tired', larm=(0.9, 0.9), rarm=(0.9, -0.9)), t)
    if m_floor:
        items += character(M(T(-4.8, 0.6, TZ + 1.6), Rx(-1.5), Ry(0.4)), MUM, dict(mouth='open', eyes='closed', larm=(2.6, 0.8 * math.sin(t * 14)),
                           rarm=(2.6, -0.8 * math.sin(t * 14)), lleg=0.6 * math.sin(t * 12), rleg=-0.6 * math.sin(t * 12)), t)
    else:
        items += character(M(T(-4.8, 0, TZ + 1.2), Ry(0.8)), MUM, dict(mouth='shock', eyes='wide'), t)
    items += [ball(M(T(0, TABLE_Y + 1.6 + 0.4 * k, TZ), S(0.9 + 0.3 * k)), (0.2, 0.2, 0.22)) for k in range(3)] if sg > 0.55 else []
    c = frame_cam([(-4.8, 0, TZ + 1.2), (3.4, 0, TZ - 1.9)], (0.0, 0.5, 1), fov=40, margin=1.1, height=6.0, lift=-0.4)
    ov = [num(c, -2.4, TZ - 1.9, 3 if g_cry else 7, dy=-0.6, hot=g_cry), num(c, 2.4, TZ - 1.9, 9 if d_sulk else 14, dy=-0.6, hot=d_sulk)]
    ov.append(num(c, -4.8, TZ + 1.2, 2 if m_floor else 38, dy=-3.0 if m_floor else 0, hot=m_floor))
    lab = 'CRACKER: LOST' if sg < 0.35 else ('MONOPOLY: LOST' if sg < 0.62 else 'TURKEY: BURNT')
    ov.append(tag(lab, 1560, dark=True))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, shake=0.3 if m_floor else 0, cap_y=1760)

def s_grownup(t, d, G):
    sg = t / d
    items = dinner(t)
    items += character(M(T(-4.6, 0, TZ + 1.0), Ry(0.9)), NED, dict(mouth='flat', eyes='open', rarm=(1.5 + 0.3 * math.sin(t * 8), -0.2), rprop=knife_prop), t)
    items += character(M(T(-2.4, 0, TZ - 1.9), Ry(0.0)), GRANX, dict(SIT, mouth='smile', eyes='happy'), t)
    items += character(M(T(2.4, 0, TZ - 1.9), Ry(0.0)), DADX, dict(SIT, mouth='smile', eyes='happy'), t)
    c = frame_cam([(-3.0, 0, TZ - 1.9), (3.0, 0, TZ - 1.9)], (0.0, 0.5, -1), fov=40, margin=1.1, height=6.0, lift=0.4)
    c = frame_cam([(-5.8, 0, TZ + 1.0), (3.4, 0, TZ - 1.9)], (-0.15, 0.5, 1), fov=40, margin=1.1, height=6.0, lift=-0.4)
    ph = min(2, int(sg * 3))
    ov = [tag(['I CARVE THE TURKEY', 'I MAKE THE GRAVY', 'I SORT OUT THE MONOPOLY'][ph]), num(c, -4.6, TZ + 1.0, 85, s=0.8)]
    if sg < 0.3: ov.append(st('SOMEBODY HAS TO', t, 0.0, bg=(30, 30, 40), size=80, y=1460))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1730)

def s_sledge(t, d, G):
    sg = t / d
    items = lounge(t)
    items += sledge(M(T(0.0, 0, 1.2), Ry(0.3), S(0.9)))
    items += character(M(T(-2.0, 0, 0.0), Ry(0.6)), GRANX, dict(mouth='grin', eyes='happy', larm=(1.2, 0.4), rarm=(1.2, -0.4)), t)
    items += character(M(T(2.0, 0, 0.0), Ry(-0.6)), NED, dict(mouth='shock' if sg > 0.45 else 'flat', eyes='wide' if sg > 0.45 else 'open'), t)
    c = frame_cam([(-2.0, 0, 0.0), (2.0, 0, 0.0)], (0.0, 0.18, 1), fov=38, margin=1.35, height=5.5)
    ov = [tag("GRANDAD'S PRESENT")]
    if sg > 0.45: ov.append(st('A SLEDGE', t, d * 0.45, bg=(200, 40, 40), size=120, y=1460))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1730)

def s_ride(t, d, G):
    sg = t / d
    k = ease(min(1, sg * 1.1))
    z = -14 + k * 16; y = max(0.0, (-z - 0.0) * 0.29 - 0.4) if z < 0 else 0.0
    items = hill(t, 30)
    root = M(T(0, y, z), Rx(0.28 if z < 0 else 0))
    items += sledge(root) + character(M(root, T(0, 0.55, -0.2)), NED, dict(lleg=-1.5, rleg=-1.5, mouth='grin' if sg > 0.4 else 'shock',
                                       eyes='happy' if sg > 0.4 else 'wide', larm=(1.4, 0.6), rarm=(1.4, -0.6)), t)
    c = dict(eye=(8, 5.5 + y * 0.6, z + 14), target=(0, y + 2.6, z), fov=40)
    steps = [85, 40, 11, 6]
    n = steps[min(3, int(sg * 4.4))]
    ov = [num(c, 0, z, n, s=0.8, dy=y + 0.3, hot=n == 6, size=90)]
    if sg > 0.82: ov.append(st('SIX!', t, d * 0.82, bg=(46, 139, 58), size=120, y=1460))
    return dict(items=items, cam=c, env=hill_env(), ov=ov, cap_y=1720)

def s_end(t, d, G):
    sg = t / d
    items = hill(t, 20)
    items += sledge(M(T(-1.8, 0, 0.6), Ry(0.3))) + sledge(M(T(2.2, 0, -0.4), Ry(-0.3)))
    jumpg = 0.3 * abs(math.sin(t * 7)) if sg > 0.4 else 0
    items += character(M(T(2.2, 0, -0.4), Ry(-0.4)), GRANX, dict(mouth='grin', eyes='happy', larm=(3.0, 0.4), rarm=(3.0, -0.4), jump=jumpg), t)
    items += character(M(T(-1.8, 0, 0.6), Ry(0.4)), NED, dict(mouth='grin', eyes='happy'), t)
    c = frame_cam([(-1.8, 0, 0.6), (2.2, 0, -0.4)], (0.0, 0.18, 1), fov=38, margin=1.4, height=5.5)
    ov = [num(c, -1.8, 0.6, 6, s=0.8, dy=0.2), num(c, 2.2, -0.4, 7, dy=jumpg)]
    if sg > 0.4: ov.append(st('GRANDAD WINS', t, d * 0.4, bg=(30, 30, 40), size=86, y=1460))
    if sg > 0.7: ov.append(tag('WHAT NUMBER WOULD YOURS SAY?', 330, size=48))
    return dict(items=items, cam=c, env=hill_env(), ov=ov, cap_y=1730)

SHOTS = [
    dict(say="[drama] In this town, [flat] the number above your head isn't how old you are. [n] It's how old you act.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.1, 'boom', 0.5)] + [(d * (0.3 + 0.08 * i), 'pop', 0.5) for i in range(3)] + [(d * 0.6, 'ding', 0.4)]),
    dict(say="[n] Grandad is seven. [flat] He's been on a scooter since Tuesday.", fn=s_grandad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'pop', 0.5)]),
    dict(say="[n] Nan is nineteen. [flat] She's at a festival. In December.", fn=s_nan, music=1.1,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'cheer', 0.4)]),
    dict(say="[n] Dad is fourteen. [flat] He lost at FIFA and slammed his door.", fn=s_dad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'buzz', 0.5), (d * 0.86, 'door', 0.7)]),
    dict(say="[n] The baby next door is forty-two. [flat] She reads the paper and sighs.", fn=s_baby, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'huss', 0.4)]),
    dict(say="[n] Me? I'm Ned. I'm eleven. [flat] My number says eighty-five.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.55, 'thud', 0.6), (d * 0.6, 'sad_trombone', 0.35)]),
    dict(say="[n] I'm in bed by eight. [n] I love a nice cup of tea. [flat] I complain about the heating.", fn=s_oldman, music=0.8,
         sfx=lambda d, v: [(0.05, 'pop', 0.3), (d * 0.34, 'pop', 0.3), (d * 0.67, 'pop', 0.3)]),
    dict(say="[n] At the snowball fight, I get picked last. [flat] After the baby.", fn=s_snowball, music=0.7,
         sfx=lambda d, v: [(d * 0.55, 'scratch', 0.5)]),
    dict(say="[drama] But one day, [n] it's Christmas dinner. [flat] And everybody's number starts dropping.", fn=s_dinner, music=0.6, pad=0.2,
         sfx=lambda d, v: [(0.05, 'riser', 0.3), (d * 0.55, 'power_down', 0.5)]),
    dict(say="[n] Grandad loses the cracker. [flat] He's three. [n] Dad loses at Monopoly. [flat] Nine. [n] Mum burns the turkey. [up] She's two. She's on the floor.", fn=s_meltdown, music=1.0,
         sfx=lambda d, v: [(d * 0.05, 'snap', 0.6), (d * 0.35, 'thud', 0.5), (d * 0.55, 'buzz', 0.5), (d * 0.62, 'thud', 0.7)]),
    dict(say="[n] Somebody has to be the grown-up. [flat] So I carve the turkey. [n] I make the gravy. [n] I sort out the Monopoly.", fn=s_grownup, music=0.7,
         sfx=lambda d, v: [(d * 0.34, 'pop', 0.4), (d * 0.67, 'ding', 0.4)]),
    dict(say="[drama] Then Grandad gives me his present. [up] A sledge.", fn=s_sledge, music=0.8,
         sfx=lambda d, v: [(0.05, 'riser', 0.3), (d * 0.45, 'boom', 0.6)]),
    dict(say="[n] First time down the hill. [n] Eighty-five. Forty. Eleven. [hype] Six!", fn=s_ride, music=1.2,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.6)] + [(d * k / 4.4, 'pop', 0.5) for k in range(1, 4)] + [(d * 0.82, 'cheer', 0.6)]),
    dict(say="[n] For one afternoon, I was six. [flat] Grandad was seven. [n] He still beat me. [n] Eleven times. [flat] He cried every time I won. [q] What number would be above your head?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(d * 0.4, 'ding', 0.5)]),
]
