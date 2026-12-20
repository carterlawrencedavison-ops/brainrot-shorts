"""Short 114 — Grandad vs the smart speaker he calls Barry (it isn't called Barry). ~44s, lounge. Manual batch 2026-12-20, original voice."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, NAN
from v21 import GRANDAD
from v19 import SITC
from v17 import pop
from v82 import nightenv

OUTFILE = 'Short 114 - Grandad vs Barry the Smart Speaker.mp4'
HOOK = 'GRANDAD VS THE SMART SPEAKER'
HOOK_BG = (40, 60, 120)
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1140; HANDHELD = True; GRADE = True
CAP_FIX = {'six seven': '6 7', 'Six seven': '6 7', 'forty kilos': '40 kilos', 'eleven times': '11 times', 'three hours': '3 hours'}
HIGHLIGHT = ['barry', 'grandad', '67', 'sprouts', 'street', 'brothers', 'cylinder']

SPK = (-5.4, 1.4)          # speaker on the side table
COUCH = (0.0, 1.0)
def speaker(m, t, on=1.0, hat=False):
    out = [cyl(M(m, T(0, 0.75, 0), S(0.55, 1.5, 0.55)), (0.16, 0.17, 0.2), 0.15),
           cyl(M(m, T(0, 1.52, 0), S(0.5, 0.06, 0.5)), (0.25, 0.7, 1.0) if on else (0.1, 0.1, 0.12), (0.6 + 0.4 * math.sin(t * 6)) * on)]
    if hat:
        out += [box(M(m, T(0, 1.75, 0), S(0.8, 0.45, 0.8)), hexc('d42a2a'), 0.05, 0.12), box(M(m, T(0, 1.55, 0), S(0.95, 0.18, 0.95)), WHITE, 0.1, 0.05),
                ball(M(m, T(0.35, 2.05, 0.2), S(0.16)), WHITE, 0.2)]
    return out

def side_table(x, z):
    return [box(M(T(x, 1.6, z), S(2.0, 0.2, 2.0)), hexc('7a5233')), box(M(T(x, 0.8, z), S(0.3, 1.6, 0.3)), hexc('5b3d29'))]

def room(t, spk_on=1.0, hat=False, spk_pos=None):
    items = lounge(t) + couch(*COUCH, hexc('56607a')) + side_table(*SPK)
    m = M(T(*(spk_pos or (SPK[0], 1.7, SPK[1]))))
    items += speaker(m, t, spk_on, hat)
    return items

def grandad(t, p=None, x=-1.2):
    q = dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='open'); q.update(p or {})
    return character(M(T(x, 0, 1.4)), GRANDAD, q, t)

def front_cam(t, d, k0=0.0, k1=1.0):
    return cam_lerp(((3.5, 7.2, 16), (1.2, 4.0, 1.4)), ((3, 7.0, 14.5), (1.2, 4.1, 1.4)), lerp(k0, k1, t / d), (48, 46))

def gd_close(t, d):
    return cam_lerp(((0.4, 6.4, 11), (-1.2, 4.6, 1.4)), ((0.2, 6.3, 10), (-1.2, 4.7, 1.4)), t / d, (42, 40))

def spk_close(t, d):
    return cam_lerp(((-3.4, 4.4, 6.6), (-5.4, 2.6, 1.4)), ((-3.8, 4.2, 5.8), (-5.4, 2.7, 1.4)), t / d, (40, 36))

def s1(t, d, G):
    sg = t / d
    gp = dict(mouth='flat', larm=(0.3, 0.1)) if sg < 0.5 else dict(mouth='open', brows='angry', larm=(1.2, 0.4))
    items = room(t) + grandad(t, gp)
    for i in range(6):
        r = random.Random(i)
        items.append(box(M(T(r.uniform(-4, 4), 0.1, r.uniform(2.5, 5)), Ry(r.uniform(0, 3)), S(1.2, 0.08, 0.9)), [hexc('d42a2a'), hexc('2e8b3a'), hexc('e0a020')][i % 3], 0.1, 0))
    ov = [(ui.label_tag('CHRISTMAS PRESENT FOR GRANDAD', bg=(255, 255, 255), size=50), 540, 600)]
    return dict(items=items, cam=front_cam(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    shout = sg > 0.5
    items = room(t) + grandad(t, dict(mouth='open' if shout else 'flat', talk=1.0 if shout else 0.0, brows='angry', rarm=(1.6, -0.6) if shout else (0.3, 0.1)))
    ov = [(ui.stamp('"BARRY"', bg=(40, 60, 120), size=100), 540, 470, 1.0, pop(t, d * 0.05))]
    if sg > 0.25 and sg < 0.5: ov.append((ui.label_tag("(IT ISN'T CALLED BARRY)", bg=(255, 255, 255), size=52), 540, 610))
    return dict(items=items, cam=gd_close(t, d), env=lounge_env(t), ov=ov, cap_y=1640)

def funk(t, k):
    a = math.sin(t * 7 + k)
    return dict(larm=(1.4 + 0.9 * a, 0.5), rarm=(1.4 - 0.9 * a, 0.5), lean=0.08 * a, jump=0.15 * abs(a), hyaw=0.3 * a, mouth='grin', eyes='happy')

def s3(t, d, G):
    sg = t / d
    items = room(t) + grandad(t, dict(mouth='flat', eyes='tired', larm=(0.3, 0.1)))
    items += character(M(T(3.2, 0, 5.4), Ry(-0.3)), NAN, funk(t, 0), t)
    sc = 1 + 0.08 * math.sin(t * 9)
    ov = [(ui.stamp('6 7', bg=(200, 35, 45), size=130, rot=-5), 540, 470, 1.0, sc)]
    if sg > 0.3: ov.append((ui.label_tag('HOUR 3', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 640))
    if sg > 0.65: ov.append((ui.label_tag('NAN: DANCE NUMBER 11', bg=(255, 255, 255), size=50), 540, 740))
    c = cam_lerp(((3.5, 7.4, 17.5), (1.2, 4.0, 2.8)), ((3.2, 7.2, 16.5), (1.2, 4.1, 2.8)), sg, (50, 48))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def sprouts(n, x0, z0, seed=1):
    out = []
    r = random.Random(seed)
    for i in range(n):
        x = x0 + (i % 4) * 1.5 + r.uniform(-0.2, 0.2); z = z0 + (i // 8) * 1.4; y = 0.7 + ((i // 4) % 2) * 1.4
        out += [box(M(T(x, y, z), S(1.4, 1.4, 1.3)), hexc('b08560'), 0, 0.08), box(M(T(x, y + 0.2, z + 0.66), S(0.9, 0.5, 0.02)), WHITE, 0.2, 0)]
        out.append(ball(M(T(x, y + 0.85, z), S(0.35)), hexc('5a9a3a'), 0.05))
    return out

def s4(t, d, G):
    sg = t / d
    order = sg > 0.45
    items = room(t) + grandad(t, dict(mouth='open' if not order else 'shock', talk=0.8 if not order else 0, eyes='open' if not order else 'wide'))
    if order:
        n = int(min(16, 2 + (sg - 0.45) * 40))
        items += sprouts(n, 1.0, 4.6)
    ov = [(ui.label_tag("BARRY, WHAT'S THE WEATHER?", bg=(255, 255, 255), size=52), 540, 470)]
    if order: ov.append((ui.stamp('ORDERING 40KG OF SPROUTS', bg=(60, 140, 60), size=70), 540, 610, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=front_cam(t, d, 0.0, 0.4), env=lounge_env(t), ov=ov)

def s5(t, d, G):
    sg = t / d
    off = sg > 0.5
    items = snowy_street(t, night=True, with_party=True)
    c = cam_lerp(((0, 9, 22), (0, 5, -6)), ((0, 10, 26), (0, 5, -6)), sg, (52, 56))
    e = env(NIGHT, lights=street_lights(), shadow_center=(0, 2, 0), shadow_size=30)
    if off:
        e = env(INDOOR, sun_col=(0.05, 0.05, 0.1), amb_sky=(0.08, 0.08, 0.14), amb_gnd=(0.03, 0.03, 0.05), shadow_center=(0, 2, 0), shadow_size=30)
    ov = [(ui.label_tag('BARRY, TURN THE LIGHTS OFF', bg=(255, 255, 255), size=52), 540, 470)]
    if off: ov.append((ui.stamp('WHOLE STREET: OFF', bg=(20, 20, 30), fg=(255, 210, 60), size=84), 540, 620, 1.0, pop(t, d * 0.5)))
    out = dict(items=items, cam=c, ov=ov)
    if e is not None: out['env'] = e
    return out

def s6(t, d, G):
    sg = t / d
    items = lounge(t) + side_table(*SPK) + speaker(M(T(SPK[0], 1.7, SPK[1])), t, 1.0)
    items += [box(M(T(-4.7, 1.85, 2.0), Rz(0.3), S(0.5, 0.25, 0.35)), WHITE, 0.2, 0.05), box(M(T(-5.0, 1.8, 1.7), Ry(-0.6), S(0.9, 0.08, 0.08)), WHITE, 0.1, 0)]
    ov = [(ui.label_tag('UNPLUGGED', bg=(200, 35, 45), fg=(255, 255, 255), size=58), 540, 470)]
    if sg > 0.35: ov.append((ui.stamp('STILL TALKING', bg=(40, 60, 120), size=84), 540, 610, 1.0, pop(t, d * 0.35)))
    return dict(items=items, cam=spk_close(t, d), env=lounge_env(t, 0.6), ov=ov, cap_y=1640)

def s7(t, d, G):
    sg = t / d
    items = lounge(t) + couch(*COUCH, hexc('56607a')) + grandad(t, dict(mouth='flat', eyes='open', hyaw=0.0))
    items += speaker(M(T(1.6, 1.95, 1.4)), t, 1.0, hat=True)
    items += tv(0, 4.5, -10.2, (0.3, 0.5, 0.9), 8, 4.5, 0.9)
    c = cam_lerp(((0.2, 6.2, 12.0), (0.2, 3.9, 1.4)), ((0.2, 6.0, 11.0), (0.2, 4.0, 1.4)), sg, (42, 40))
    ov = [(ui.label_tag('GRANDAD + BARRY', bg=(255, 255, 255), size=56), 540, 470)]
    if sg > 0.6: ov.append((ui.label_tag('LIKE BROTHERS', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 590))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s8(t, d, G):
    items = room(t, hat=True) + grandad(t, dict(mouth='smile', eyes='happy'))
    ov = [(ui.label_tag('WHAT SHOULD GRANDAD CALL IT NEXT?', bg=(20, 20, 30), fg=(255, 210, 60), size=50), 540, 520)]
    return dict(items=items, cam=front_cam(t, d, 0.6, 0.8), env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] We got Grandad a smart speaker for Christmas. [up] He's never been so angry at a cylinder.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] He calls it Barry. [flat] It isn't called Barry. [n] He shouts, [drama] Barry, play Christmas music!", fn=s2),
    dict(say="[n] It plays six seven. [up] For three hours. [n] Nan's done the dance eleven times.", fn=s3, music=1.2, sfx=[(0.1, 'boom', 0.6)]),
    dict(say="[n] Barry, what's the weather? [flat] Ordering forty kilos of sprouts.", fn=s4, sfx=lambda d, v: [(d * 0.45, 'ding', 0.6)]),
    dict(say="[n] Barry, turn the lights off. [drama] Barry turns the whole street off.", fn=s5, sfx=lambda d, v: [(d * 0.5, 'power_down', 0.8)]),
    dict(say="[n] Grandad unplugs it. [up] It keeps talking. [whisper] Nobody knows how.", fn=s6, music=0.5),
    dict(say="[n] Now Grandad and Barry don't speak. [n] They just sit there, every evening. [flat] Like brothers.", fn=s7),
    dict(say="[n] Comment what Grandad should call it next.", fn=s8, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
