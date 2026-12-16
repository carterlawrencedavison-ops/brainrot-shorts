"""Short 69 — 'I feel like I haven't done much this year' trend, Nan edition: Nan says she feels like she hasn't done much this year. January: learned to skateboard. March: banned from bingo (for winning). June: ran a marathon in her slippers. August: got a tattoo; it says 'sprouts'. YOU CHOOSE December: A she gets Christmas number one (above Mariah) or B she replaces Santa (Santa's on the sofa, Nan's on the roof). And still, every single year... Nan says she feels like she hasn't done much this year. ~30s loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from lib4 import SANTA
from v3 import lounge, lounge_env, NAN
from v19 import pop
from v64 import tag, st, folk, street, day_env
from v68 import sleigh, nstreet, night_env

OUTFILE = 'Short 69 - Nan Has Not Done Much This Year.mp4'
HOOK = None
MUSIC = 'party'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 690; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['much', 'january.', 'march.', 'june.', 'august.', 'december?', 'skateboard.', 'winning.', 'slippers.', 'sprouts.', 'a,', 'b,', 'mariah.', 'roof.']

NANS = dict(NAN, shoes=hexc('f2a0c0'))
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)

def fenv(t, warm=1.0):
    e = lounge_env(t, warm)
    e['lights'] = list(e.get('lights', [])) + [((0, 7, 6), (0.95, 0.9, 0.85), 18)]
    return e

def kicker():
    return (ui.label_tag("I FEEL LIKE I HAVEN'T", bg=(255, 120, 170), fg=(255, 255, 255), size=54), 540, 280)
def kicker2():
    return (ui.label_tag('DONE MUCH THIS YEAR', bg=(255, 120, 170), fg=(255, 255, 255), size=54), 540, 370)

def month(m, t):
    return (ui.stamp(m, bg=(30, 30, 40), size=90, rot=-3), 540, 330, 1.0, pop(t, 0.0))

def s_open(t, d, G):
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(0, 0, -3.0), Ry(0.0)), NANS, dict(SIT, mouth='flat', eyes='tired', larm=(0.4, 0.4), rarm=(0.4, -0.4)), t)
    c = frame_cam([(0, 0, -3.0)], (0.0, 0.12, 1), fov=40, margin=1.8, height=5.0)
    return dict(items=items, cam=c, env=fenv(t, 0.8), ov=[kicker(), kicker2()], cap_y=1640)

def s_jan(t, d, G):
    sg = t / d
    items = street(t, 20)
    x = 3.5 - 7 * sg
    b = M(T(x, 0, 0.5), Ry(-0.35))
    items += [box(M(b, T(0, 0.35, 0), S(1.3, 0.15, 3.4)), hexc('e0402a'), 0, 0.05)]
    for sz in (-1.1, 1.1):
        items.append(cyl(M(b, T(0, 0.15, sz), Rz(math.pi / 2), S(0.35, 1.2, 0.35)), (0.1, 0.1, 0.1)))
    items += character(M(b, T(0, 0.45, 0)), NANS, dict(mouth='grin', eyes='happy', larm=(1.6, 0.9), rarm=(1.6, -0.9), lean=-0.15), t)
    c = frame_cam([(-3.5, 0, 0.5), (3.5, 0, 0.5)], (0.0, 0.1, 1), fov=40, margin=1.0, height=6.0)
    ov = [month('JANUARY', t)]
    if sg > 0.45: ov.append(st('LEARNED TO SKATEBOARD', t, d * 0.45, bg=(230, 160, 30), size=64))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_mar(t, d, G):
    sg = t / d
    items = street(t, 10) + building(0, -8, 12, 10, 6, hexc('8a6a9a'), seed=3)
    items += [box(M(T(0, 9.0, -4.9), S(6, 1.4, 0.2)), hexc('f2c94c'), 0.6, 0.05)]
    items += character(M(T(1.6, 0, -0.6), Ry(-0.4)), folk(7, shirt=hexc('1a1a20'), sleeve=hexc('1a1a20')), dict(mouth='flat', eyes='open', larm=(1.6, 0.0)), t)
    items += character(M(T(-1.4, 0, 0.6), Ry(0.3)), NANS, dict(mouth='grin', eyes='happy', rarm=(2.9, -0.2), larm=(2.9, 0.2)), t)
    c = frame_cam([(-1.4, 0, 0.6), (1.6, 0, -0.6)], (0.0, 0.1, 1), fov=40, margin=1.5, height=6.5)
    ov = [month('MARCH', t)]
    if sg > 0.35: ov.append(st('BANNED FROM BINGO', t, d * 0.35, size=76))
    if sg > 0.7: ov.append(tag('(FOR WINNING)', 1560, dark=True))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def bib(hd):
    return []

def s_jun(t, d, G):
    sg = t / d
    items = street(t, 10)
    items += crowd(t, 8, 0, -6.0, spread=(12, 2), seed=9, dance=0.6, face_to=(0, 0, 2), mood='grin')
    sw = math.sin(t * 12)
    items += character(M(T(0, 0.2 * abs(sw), 0.8), Ry(0.0)), NANS, dict(mouth='grin', eyes='happy', lleg=0.7 * sw, rleg=-0.7 * sw, larm=(0.8 * sw + 0.4, 0.2), rarm=(-0.8 * sw + 0.4, -0.2)), t)
    items += [box(M(T(0, 2.9, 1.42), S(1.2, 0.8, 0.05)), WHITE, 0.2, 0)]
    c = frame_cam([(0, 0, 0.8), (0, 0, -6.0)], (0.0, 0.1, 1), fov=40, margin=1.8, height=6.0)
    ov = [month('JUNE', t)]
    if sg > 0.35: ov.append(st('RAN A MARATHON', t, d * 0.35, bg=(40, 90, 170), size=84))
    if sg > 0.65: ov.append(tag('IN HER SLIPPERS', 1560, dark=True))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def tattoo(h):
    return [box(M(h, T(0, 0.9, 0.3), S(0.5, 0.6, 0.08)), hexc('2a4a8a'), 0, 0)]

def s_aug(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(0, 0, 0.0), Ry(0.0)), NANS, dict(mouth='grin', eyes='happy', larm=(2.2, 0.6), lprop=tattoo), t)
    c = frame_cam([(0, 0, 0.0)], (0.0, 0.12, 1), fov=40, margin=1.8, height=6.5)
    ov = [month('AUGUST', t)]
    if sg > 0.3: ov.append(st('GOT A TATTOO', t, d * 0.3, bg=(40, 40, 50), size=90))
    if sg > 0.6: ov.append(st("IT SAYS 'SPROUTS'", t, d * 0.6, bg=(60, 150, 60), size=72, y=1530, rot=3))
    return dict(items=items, cam=c, env=fenv(t), ov=ov, cap_y=1720)

def s_choice(t, d, G):
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(0, 0, -3.0), Ry(0.0)), NANS, dict(SIT, mouth='grin', eyes='open', larm=(0.6, 0.6), rarm=(0.6, -0.6)), t)
    c = frame_cam([(0, 0, -3.0)], (0.0, 0.12, 1), fov=40, margin=1.9, height=5.0)
    ov = [month('DECEMBER?', t), C.choice_ov(t, d, "What does Nan do in December?", 'Christmas number one', 'Replaces Santa', t_count=(d - 2.0) / d, step=0.45, y=1340)]
    return dict(items=items, cam=c, env=fenv(t), ov=ov, cap_y=1800)

def mic(h):
    return [cyl(M(h, T(0, 0.3, 0.5), S(0.25, 1.0, 0.25)), (0.15, 0.15, 0.15)), ball(M(h, T(0, 0.9, 0.5), S(0.45)), (0.6, 0.6, 0.65))]

def s_A(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=False)
    items += [box(M(T(0, 0.4, -1.0), S(9, 0.8, 5)), hexc('2a2a35'), 0, 0.1)]
    for k in range(8):
        items.append(ball(M(T(-5 + k * 1.4, 10.5, -6), S(0.6)), [(1, .3, .6), (.3, .6, 1), (1, .85, .2)][k % 3], 1.0))
    items += character(M(T(0, 0.8, -1.0), Ry(0.0)), NANS, dict(mouth='open', eyes='closed', rarm=(1.8, -0.2), rprop=mic, larm=(2.4, 0.8), talk=1.0), t)
    c = frame_cam([(0, 0.8, -1.0)], (0.0, 0.08, 1), fov=40, margin=1.8, height=6.0)
    ov = [C.banner_ov(t, 'A', 'Christmas number one')]
    if sg > 0.45: ov.append(st('#1. ABOVE MARIAH.', t, d * 0.45, bg=(230, 160, 30), size=78))
    return dict(items=items, cam=c, env=fenv(t, 0.6), ov=ov, cap_y=1700)

def s_B(t, d, G):
    sg = t / d
    items = nstreet(t, 40) + building(0, -7, 12, 5, 8, hexc('8c5a4a'), night=True, seed=2)
    items += [box(M(T(0, 5.25, -7), S(12.4, 0.5, 8.4)), (0.95, 0.96, 1.0))]
    sl = M(T(0.8, 5.5, -6.0), Ry(0.4))
    items += sleigh(sl)
    items += character(M(sl, T(0.6, 1.6, 0), Ry(-0.4)), dict(NANS, hat=('santa', hexc('d42a2a'))), dict(SIT, mouth='grin', eyes='happy', larm=(2.8, 0.4)), t)
    items += couch(-2.8, -1.4)
    items += character(M(T(-2.8, 0, -1.0), Ry(0.2)), SANTA, dict(SIT, mouth='flat', eyes='tired'), t)
    c = frame_cam([(-2.8, 0, -1.0), (0.8, 5.5, -6.0)], (0.1, 0.15, 1), fov=42, margin=1.5, height=6.5)
    ov = [C.banner_ov(t, 'B', 'Replaces Santa')]
    if sg > 0.5: ov.append(st("SANTA'S ON THE SOFA", t, d * 0.5, size=70, y=1540))
    return dict(items=items, cam=c, env=night_env(), ov=ov, cap_y=1720)

def s_loop(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(0, 0, -3.0), Ry(0.0)), NANS, dict(SIT, mouth='flat', eyes='tired', larm=(0.4, 0.4), rarm=(0.4, -0.4)), t)
    k = ease(sg)
    c = frame_cam([(0, 0, -3.0)], (0.0, 0.12, 1), fov=46 - 6 * k, margin=1.8, height=5.0)
    return dict(items=items, cam=c, env=fenv(t, 0.8), ov=[tag('AND STILL...')], cap_y=1640)

SHOTS = [
    dict(say="[flat] Nan says she feels like she hasn't done much this year.", fn=s_open, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.4)]),
    dict(say="[n] January. [flat] Learned to skateboard.", fn=s_jan, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] March. [flat] Banned from bingo. For winning.", fn=s_mar, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.35, 'buzz', 0.5), (d * 0.7, 'pop', 0.4)]),
    dict(say="[n] June. [flat] Ran a marathon. In her slippers.", fn=s_jun, music=1.0,
         sfx=lambda d, v: [(0.05, 'cheer', 0.5), (d * 0.65, 'pop', 0.4)]),
    dict(say="[n] August. [flat] Got a tattoo. It says sprouts.", fn=s_aug, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'buzz', 0.4), (d * 0.6, 'ding', 0.5)]),
    dict(say="[q] And December? You choose. [n] A, Christmas number one. B, she replaces Santa. [fast] Three, two, one.", fn=s_choice, music=0.5, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, she's number one. [flat] Above Mariah.", fn=s_A, music=1.1,
         sfx=lambda d, v: [(0.05, 'cheer', 0.6), (d * 0.45, 'ding', 0.6)]),
    dict(say="[n] If you picked B, Santa's on the sofa. [flat] Nan's on the roof.", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] And still, every single year,", fn=s_loop, music=0.8, pad=0.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4)]),
]
