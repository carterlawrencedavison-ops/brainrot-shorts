"""Short 73 — 'In this town, your footprints glow, and they never fade.' Hide and seek banned since 1992; Dad's footprints go to the fridge forty times a night; Mr Hale 'goes to the gym at lunch', his footprints go to the bakery. Max is the only one who leaves no footprints. Christmas Eve: every mince pie is gone; every footprint in the house goes to the plate (Nan's eleven times), but Dad blames Max: no footprints, classic Max. Sent to bed, no Santa. At midnight he creeps down: it's Santa, who leaves no footprints either, eating the last mince pie: it was him all along, every year. Santa: 'you'd be very good at this job.' Now Max does the whole street every Christmas Eve, and Dad still blames him for the mince pies. This time he's right. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog, lounge, lounge_env, kitchen, bedroom
from v17 import HALE
from v19 import pop
from lib4 import SANTA
from v64 import tag, st, folk, street, day_env

OUTFILE = 'Short 73 - Glowing Footprints.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 730; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen ninety two.': '1992.', 'forty': '40', 'eleven': '11'}
HIGHLIGHT = ['footprints', 'footprints.', 'glow.', 'fade.', 'banned', 'fridge', 'bakery.', 'max.', 'mince', 'pie.', 'plate.', 'eleven', 'santa.', 'either.', 'him.', 'job.', 'right.']

MAX = dict(skin=SKIN, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), pants=hexc('2b2f3a'), hair=(hexc('d9a441'), 'spiky'), scale=0.8, seed=731)
MAX_PJ = dict(MAX, shirt=hexc('5aa0d8'), sleeve=hexc('5aa0d8'), pants=hexc('5aa0d8'), stripe=WHITE)
MAX_SANTA = dict(MAX, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('d42a2a'), stripe=WHITE, hat=('santa', hexc('d42a2a')))
DAD_PJ = dict(DAD, shirt=hexc('3a6ec8'), sleeve=hexc('3a6ec8'), pants=hexc('3a6ec8'), stripe=WHITE)
NANX = dict(NAN, hat=('santa', hexc('d42a2a')))
GLOW = (0.0, 0.62, 1.0)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)

# ---------- props ----------
def prints(p0, p1, step=1.15, col=GLOW, k=1.0, wob=0.0, seed=0):
    """glowing footprint trail from p0=(x,z) to p1=(x,z); k reveals the first fraction"""
    x0, z0 = p0; x1, z1 = p1
    L = math.hypot(x1 - x0, z1 - z0) + 1e-6
    dx, dz = (x1 - x0) / L, (z1 - z0) / L
    ang = math.atan2(dx, dz)
    n = int(L / step * k)
    rng = random.Random(seed)
    out = []
    for i in range(n):
        s = i * step + 0.4
        side = 0.32 if i % 2 else -0.32
        x = x0 + dx * s + dz * side + rng.uniform(-wob, wob)
        z = z0 + dz * s - dx * side + rng.uniform(-wob, wob)
        out.append(ball(M(T(x, 0.03, z), Ry(ang), S(0.42, 0.03, 0.66)), col, 0.85))
    return out

def mince_pie(m, s=1.0):
    return [cyl(M(m, T(0, 0.15 * s, 0), S(0.55 * s, 0.3 * s, 0.55 * s)), hexc('d9a050')),
            cyl(M(m, T(0, 0.32 * s, 0), S(0.42 * s, 0.06 * s, 0.42 * s)), hexc('e8c07a'))]

def plate(x, y, z, pies=0, s=1.0):
    out = [cyl(M(T(x, y, z), S(1.6 * s, 0.08, 1.6 * s)), WHITE)]
    for i in range(pies):
        a = i * 2.1
        out += mince_pie(M(T(x + 0.7 * s * math.cos(a), y + 0.05, z + 0.7 * s * math.sin(a))), s)
    return out

def pie_prop(hand):
    return mince_pie(M(hand, T(0, 0.1, 0.6)), 0.9)

def hat_prop(hand):
    return [cyl(M(hand, T(0, 0.2, 0.7), S(0.6, 0.3, 0.6)), WHITE), cyl(M(hand, T(0, 0.8, 0.7), S(0.45, 1.0, 0.45)), hexc('d42a2a')),
            ball(M(hand, T(0, 1.5, 0.7), S(0.3)), WHITE)]

def sack_prop(hand):
    return [ball(M(hand, T(0, -0.6, -0.6), S(1.3, 1.6, 1.2)), hexc('8a5a2b'))]

def coffee_table(x, z):
    return [box(M(T(x, 1.5, z), S(4.0, 0.3, 2.4)), hexc('6b4430')), box(M(T(x, 0.7, z), S(3.4, 1.4, 1.8)), hexc('5b3d29'))]

def night_env(warm=0.5):
    return env(INDOOR, sun_col=(0.2, 0.22, 0.35), amb_sky=(0.22, 0.24, 0.36), amb_gnd=(0.12, 0.12, 0.18),
               lights=[((-8, 6, -4), (0.9 * warm, 0.7 * warm, 0.4 * warm), 14), ((0, 5, 4), (0.25, 0.3, 0.5), 16)],
               shadow_center=(0, 2, 0), shadow_size=18)

def street_night():
    return env(NIGHT, lights=street_lights(-10), shadow_center=(0, 2, 0), shadow_size=30)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 30)
    walkers = [(-4.0, 1.5, 1), (0.0, -0.5, 2), (3.8, 1.0, 4)]
    for k, (x, z, i) in enumerate(walkers):
        xx = x + t * 0.9
        items += character(M(T(xx, 0, z), Ry(math.pi / 2 - 0.25)), folk(i), dict(walk=1.0, mouth='flat', eyes='open'), t)
        items += prints((xx - 9, z + 0.3), (xx - 0.5, z), seed=k)
    c = frame_cam([(-3.0, 0, 1.5), (5.5, 0, -0.5)], (0.0, 0.32, 1), fov=42, margin=1.25, height=6.5)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.4: ov.append(st('YOUR FOOTPRINTS GLOW', t, d * 0.4, bg=(20, 140, 170), size=72))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_hide(t, d, G):
    sg = t / d
    items = street(t, 20) + tree_pine(0.5, -3.0, 0.8, lights=False, star=False, snow=True)
    items += character(M(T(3.4, 0, -3.8), Ry(-0.4)), folk(6, scale=0.75), dict(mouth='flat', eyes='tired', lleg=0.0), t)
    items += prints((-5.0, 4.0), (3.2, -3.4), seed=3)
    items += character(M(T(-2.6, 0, 1.0), Ry(0.5)), folk(7, scale=0.75), dict(mouth='flat', eyes='open', rarm=(1.6, -0.6)), t)
    c = frame_cam([(-2.6, 0, 1.0), (3.4, 0, -3.8)], (0.35, 0.6, 1), fov=42, margin=1.2, height=6.0)
    ov = [tag('HIDE AND SEEK')]
    if sg > 0.35: ov.append(st('BANNED SINCE 1992', t, d * 0.35, size=84, y=1380))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def fridge(x, z):
    return [box(M(T(x, 4.2, z), S(3.2, 8.4, 2.6)), hexc('e8ecef'), 0, 0.15), box(M(T(x + 1.2, 5.5, z + 1.35), S(0.18, 2.2, 0.2)), hexc('9aa0a8'))]

def s_fridge(t, d, G):
    sg = t / d
    items = kitchen(t) + fridge(-6.5, -6.0)
    for k in range(7):
        items += prints((9.0, 6.0 - k * 0.6), (-5.6, -4.2 + k * 0.15), k=min(1.0, sg * 2.5 + 0.3), wob=0.15, seed=10 + k)
    items += character(M(T(-3.8, 0, -3.4), Ry(-0.3)), DAD_PJ, dict(mouth='grin', eyes='happy', larm=(1.6, 0.3), lprop=pie_prop), t)
    c = frame_cam([(-6.5, 0, -6.0), (1.0, 0, 0.0)], (0.15, 0.4, 1), fov=42, margin=1.1, height=7.5)
    ov = [tag("DAD'S FOOTPRINTS")]
    if sg > 0.45: ov.append(st('40 TIMES A NIGHT', t, d * 0.45, bg=(20, 140, 170), size=90, y=1420))
    return dict(items=items, cam=c, env=night_env(0.6), ov=ov, cap_y=1700)

def s_hale(t, d, G):
    sg = t / d
    items = ground(hexc('eef2f8')) + shopfront(-6.0, -9.0, hexc('8a8f9a'), hexc('3a6ec8'), t) + shopfront(6.0, -9.0, hexc('c9a070'), hexc('e88a2a'), t)
    items += prints((-5.0, 6.0), (5.6, -6.4), seed=21)
    items += character(M(T(5.2, 0, -5.4), Ry(0.2)), HALE, dict(mouth='grin', eyes='happy', larm=(1.5, 0.2), lprop=lambda h: [box(M(h, T(0, -0.2, 0.7), S(0.8, 1.0, 0.6)), hexc('f2e6c9'))]), t)
    c = frame_cam([(-6.0, 0, -9.0), (6.0, 0, -9.0), (0, 0, 3.0)], (0.0, 0.35, 1), fov=42, margin=1.0, height=11.0)
    ov = [tag("MR HALE: 'GYM AT LUNCH'", size=48), (ui.label_tag('GYM', bg=(58, 110, 200), fg=(255, 255, 255), size=44), 300, 640),
          (ui.label_tag('BAKERY', bg=(232, 138, 42), fg=(255, 255, 255), size=44), 780, 640)]
    if sg > 0.45: ov.append(st('FOOTPRINTS: BAKERY', t, d * 0.45, bg=(232, 138, 42), size=74, y=1420))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 30)
    xm = -1.5 + t * 0.8
    items += character(M(T(xm, 0, 0.5), Ry(math.pi / 2 - 0.4)), MAX, dict(walk=1.0, mouth='flat', eyes='open'), t)
    for k, (x, z, i) in enumerate([(-3.8, -2.5, 3), (3.8, -2.5, 5)]):
        items += character(M(T(x, 0, z), Ry(0.5 if x < 0 else -0.5)), folk(i), dict(mouth='shock', eyes='wide'), t)
        items += prints((x - 4 if x < 0 else x + 4, z - 5), (x, z), seed=30 + k)
    c = frame_cam([(-3.8, 0, -2.5), (3.8, 0, -2.5), (xm, 0, 0.5)], (0.0, 0.3, 1), fov=40, margin=1.05, height=5.5)
    ov = [tag('MAX, 11')]
    if sg > 0.4: ov.append(st('0 FOOTPRINTS', t, d * 0.4, bg=(30, 30, 40), size=100, y=1400))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

FAM = [(-4.5, -1.0, 0.5, MUM), (-1.6, -2.5, 0.2, DAD), (1.6, -2.5, -0.2, NANX), (4.5, -1.0, -0.5, MAX)]

def fam_room(t, mood, pies=0, trails=0.0, nan_extra=True, dogx=None):
    items = lounge(t) + coffee_table(0, 2.0) + plate(0, 1.72, 2.0, pies)
    if trails > 0:
        for k, (x, z, _, S_) in enumerate(FAM[:3]):
            items += prints((x, z), (0, 2.0), k=trails, seed=40 + k)
        if nan_extra:
            for k in range(10):
                items += prints((1.6 + 4.0 * math.cos(k * 0.6), -2.5 - 2.0 * abs(math.sin(k))), (0.2, 2.0), k=trails, wob=0.2, seed=50 + k)
        items += prints((-8.0, 4.0), (-0.6, 2.4), k=trails, step=0.8, seed=60)
    for i, (x, z, yaw, S_) in enumerate(FAM):
        items += character(M(T(x, 0, z), Ry(yaw)), S_, mood(i), t)
    items += dog(M(T(-6.0 if dogx is None else dogx, 0, 3.0), Ry(0.8)), t)
    return items

def fam_cam(k=0.0):
    return frame_cam([(-5.0, 0, -1.0), (5.0, 0, -1.0), (0, 0, 3.0)], (0.0, 0.4, 1), fov=44 - 4 * k, margin=1.12, height=6.0)

def s_pies(t, d, G):
    sg = t / d
    items = fam_room(t, lambda i: dict(mouth='shock', eyes='wide') if sg > 0.5 else dict(mouth='smile', eyes='happy'), pies=0)
    c = fam_cam(ease(sg))
    ov = [tag('CHRISTMAS EVE')]
    if sg > 0.5: ov.append(st('EVERY MINCE PIE: GONE', t, d * 0.5, size=70, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_trails(t, d, G):
    sg = t / d
    items = fam_room(t, lambda i: dict(mouth='flat', eyes='look') if i < 3 else dict(mouth='flat', eyes='open'), trails=min(1.0, 0.2 + sg * 1.6))
    c = fam_cam(0.5)
    ov = [tag('EVERY FOOTPRINT: THE PLATE', size=48)]
    if sg > 0.65: ov.append(st("NAN: 11 TIMES", t, d * 0.65, bg=(200, 60, 140), size=90, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t, 0.7), ov=ov, cap_y=1720)

def s_blame(t, d, G):
    sg = t / d
    def mood(i):
        if i == 1: return dict(mouth='open', eyes='wide', rarm=(1.6, -1.2), talk=1.0)
        if i == 3: return dict(mouth='shock', eyes='wide')
        return dict(mouth='flat', eyes='look')
    items = fam_room(t, mood, trails=1.0)
    c = frame_cam([(-1.6, 0, -2.5), (4.5, 0, -1.0)], (-0.2, 0.25, 1), fov=40, margin=1.25, height=6.0)
    ov = [st("IT'S MAX", t, 0.2, size=110, y=440)]
    if sg > 0.4: ov.append(tag("'NO FOOTPRINTS. CLASSIC MAX.'", 1440, dark=True, size=50))
    return dict(items=items, cam=c, env=lounge_env(t, 0.7), ov=ov, cap_y=1700)

def s_bed(t, d, G):
    sg = t / d
    items = bedroom(t)
    items += character(M(T(-4.0, 1.4, -4.0), Ry(0.4)), MAX_PJ, dict(SIT, mouth='sad', eyes='tired'), t)
    c = frame_cam([(-4.0, 0, -4.0)], (0.2, 0.15, 1), fov=40, margin=1.6, height=5.5)
    ov = [tag('SENT TO BED')]
    if sg > 0.45: ov.append(st('NO SANTA FOR ME', t, d * 0.45, bg=(40, 60, 120), size=84, y=1400))
    return dict(items=items, cam=c, env=night_env(0.4), ov=ov, cap_y=1700)

def s_creep(t, d, G):
    sg = t / d
    items = lounge(t, fire=False) + coffee_table(2.0, 1.0)
    xm = -5.0 + sg * 3.0
    items += character(M(T(xm, 0, 2.0), Ry(math.pi / 2 - 0.6)), MAX_PJ, dict(walk=0.5, mouth='flat', eyes='wide', larm=(1.2, 0.6), rarm=(1.2, -0.6), lean=0.2), t)
    items += prints((-9.0, 3.5), (2.0, 0.5), seed=70) + prints((-8.0, -2.0), (2.0, 0.6), seed=71)
    c = frame_cam([(xm, 0, 2.0), (2.0, 0, 1.0)], (0.0, 0.3, 1), fov=40, margin=1.15, height=5.0)
    ov = [tag('MIDNIGHT', dark=True)]
    if sg > 0.6: ov.append(st('NO FOOTPRINTS. OBVIOUSLY.', t, d * 0.6, bg=(30, 30, 40), size=62, y=1420))
    return dict(items=items, cam=c, env=night_env(0.5), ov=ov, cap_y=1700)

def s_santa(t, d, G):
    sg = t / d
    items = lounge(t, fire=False) + coffee_table(-2.0, -1.0) + plate(-2.0, 1.72, -1.0, 1)
    items += character(M(T(-4.6, 0, -3.0), Ry(0.6)), SANTA, dict(mouth='shock' if sg < 0.4 else 'flat', eyes='wide', larm=(1.4, 0.3)), t)
    items += character(M(T(3.2, 0, 1.0), Ry(-0.7)), MAX_PJ, dict(mouth='shock', eyes='wide'), t)
    items += prints((-9.0, 3.5), (-2.5, 0.5), seed=72)
    c = frame_cam([(-4.6, 0, -3.0), (3.2, 0, 1.0)], (0.1, 0.25, 1), fov=40, margin=1.2, height=6.5)
    ov = [st("IT'S SANTA", t, 0.1, size=100, y=420)]
    if sg > 0.5: ov.append(st('NO FOOTPRINTS EITHER', t, d * 0.5, bg=(20, 140, 170), size=70, y=1420))
    return dict(items=items, cam=c, env=night_env(0.7), ov=ov, cap_y=1700)

def s_him(t, d, G):
    sg = t / d
    items = lounge(t, fire=False)
    chew = math.sin(t * 9)
    items += character(M(T(0, 0, -3.0), Ry(0.15)), SANTA, dict(mouth='grin' if chew > 0 else 'open', eyes='happy', rarm=(2.0 + 0.3 * chew, -0.2), rprop=pie_prop), t)
    c = frame_cam([(0, 0, -3.0)], (0.1, 0.12, 1), fov=36, margin=1.7, height=5.5, lift=0.6)
    ov = [tag('THE LAST MINCE PIE')]
    if sg > 0.4: ov.append(st('IT WAS HIM', t, d * 0.4, size=110, y=1360))
    if sg > 0.7: ov.append(st('EVERY YEAR', t, d * 0.7, bg=(30, 30, 40), size=90, y=1540, rot=5))
    return dict(items=items, cam=c, env=night_env(0.7), ov=ov, cap_y=1760)

def s_job(t, d, G):
    sg = t / d
    items = lounge(t, fire=False)
    items += character(M(T(-2.2, 0, -2.5), Ry(0.6)), SANTA, dict(mouth='smile', eyes='happy', larm=(1.6, 0.6), lprop=hat_prop, talk=1.0 if sg > 0.3 else 0), t)
    items += character(M(T(2.0, 0, -1.0), Ry(-0.6)), MAX_PJ, dict(mouth='shock' if sg < 0.6 else 'grin', eyes='wide' if sg < 0.6 else 'happy'), t)
    c = frame_cam([(-2.2, 0, -2.5), (2.0, 0, -1.0)], (0.0, 0.18, 1), fov=40, margin=1.35, height=6.0)
    ov = []
    if sg > 0.3: ov.append(tag("'YOU'D BE VERY GOOD AT THIS JOB'", 330, size=46))
    return dict(items=items, cam=c, env=night_env(0.7), ov=ov, cap_y=1700)

def s_end(t, d, G):
    sg = t / d
    items = snowy_street(t, night=True, with_party=False, z_road=-10) + snow(t, (0, 0, 0), 60, 30)
    xm = -1.5 + t * 0.15
    items += character(M(T(xm, 0, 0.0), Ry(0.5)), MAX_SANTA, dict(walk=1.0, mouth='grin', eyes='happy', rarm=(0.3, -0.3), rprop=sack_prop, larm=(1.0, 0.4), lprop=pie_prop), t)
    items += prints((-9.0, 3.0), (-3.0, 3.2), seed=80) + prints((6.0, 3.5), (2.0, -4.0), seed=81)
    c = frame_cam([(xm, 0, 0.0), (xm + 3, 0, 2.0)], (0.0, 0.25, 1), fov=40, margin=1.6, height=5.0)
    ov = [tag('EVERY CHRISTMAS EVE', dark=True)]
    if sg > 0.5: ov.append(st("THIS TIME HE'S RIGHT", t, d * 0.5, bg=(212, 42, 42), size=70, y=1360))
    if sg > 0.72: ov.append(tag('WHERE WOULD YOURS GO?', 1540, dark=True, size=50))
    return dict(items=items, cam=c, env=street_night(), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[drama] In this town, [flat] your footprints glow. [n] And they never, ever fade.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.4, 'ding', 0.5)]),
    dict(say="[n] Hide and seek [flat] has been banned since nineteen ninety two.", fn=s_hide, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.35, 'thud', 0.5)]),
    dict(say="[n] Dad's footprints go to the fridge [flat] forty times a night.", fn=s_fridge, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'door', 0.5)]),
    dict(say="[n] Mr Hale says he goes to the gym at lunch. [flat] His footprints go to the bakery.", fn=s_hale, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Max. [flat] I'm the only one in town who doesn't leave footprints. [n] Not one. Ever.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.4, 'pop', 0.5)]),
    dict(say="[drama] But one day, [n] it's Christmas Eve. [flat] And someone has eaten every single mince pie.", fn=s_pies, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'boom', 0.5)]),
    dict(say="[n] Every footprint in the house goes to the plate. [flat] Mum's. Dad's. The dog's. [n] Nan's go there eleven times.", fn=s_trails, music=1.0,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.65, 'ding', 0.5)]),
    dict(say="[n] Then Dad points at me. [flat] No footprints. Classic Max.", fn=s_blame, music=0.8,
         sfx=lambda d, v: [(0.1, 'thud', 0.5), (d * 0.4, 'scratch', 0.4)]),
    dict(say="[sad] So I get sent to bed. [n] No Santa for me this year.", fn=s_bed, music=0.3,
         sfx=lambda d, v: [(d * 0.45, 'sad_trombone', 0.35)]),
    dict(say="[whisper] At midnight, I hear something downstairs. [n] I creep down. [flat] No footprints, obviously.", fn=s_creep, music=0.4,
         sfx=lambda d, v: [(0.1, 'thud', 0.3), (d * 0.6, 'pop', 0.4)]),
    dict(say="[drama] It's Santa. [n] And he doesn't leave footprints either.", fn=s_santa, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] He's eating the last mince pie. [flat] It was him. [n] Every single year.", fn=s_him, music=1.0,
         sfx=lambda d, v: [(d * 0.4, 'thud', 0.5), (d * 0.7, 'boom', 0.4)]),
    dict(say="[n] Santa looks at me and says, [up] you'd be very good at this job.", fn=s_job, music=1.0,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.6, 'cheer', 0.5)]),
    dict(say="[n] So now, every Christmas Eve, [up] I do our whole street. [flat] And Dad still blames me for the mince pies. [n] This time, he's right. [q] Where would your footprints go?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.5, 'pop', 0.5)]),
]
