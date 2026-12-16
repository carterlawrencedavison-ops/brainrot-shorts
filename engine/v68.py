"""Short 68 — 'In this town, every time you eat a sprout, you get a superpower. For one minute.' Nan eats forty a day and flies to bingo; sprouts cost more than gold (the greengrocer drives a Lamborghini); the school dinner queue is a war zone. Harvey is the only kid in town who can't eat sprouts (one bite and he's sick). Christmas Eve: Santa's sleigh breaks down right over their house. Everyone runs for the sprouts, but Nan ate them all in November. One left: on Harvey's plate, hidden under a potato since dinner. The whole town watches; he eats it and gets the strongest power anyone has ever had: he lifts the sleigh with one hand and throws it back into the sky. Santa makes it to every house. Then Harvey is sick. In Santa's hat. Santa leaves him a present: sprouts. ~62s story."""
import math, random
from common import *
from lib2 import *
from lib4 import sprouts, SANTA, plate, roasties
import ui
from v3 import lounge, lounge_env, kitchen, MUM, DAD, NAN
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, street, day_env

OUTFILE = 'Short 68 - Sprout Superpowers.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 110; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 680; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'forty': '40', 'one minute.': '1 minute.'}
HIGHLIGHT = ['sprout,', 'sprout', 'sprouts', 'sprouts.', 'superpower.', 'bingo.', 'gold.', 'lamborghini.', 'harvey.', 'sick.', 'november.', 'potato.', 'hand.', 'hat.', 'power']

HARVEY = dict(skin=SKIN2, shirt=hexc('3a8f4a'), sleeve=hexc('3a8f4a'), pants=hexc('2b2f3a'), hair=(hexc('d9a441'), 'spiky'), scale=0.8, seed=681)
NANC = dict(NAN, hat=('santa', hexc('d42a2a')))
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)

def sprout_in(h):
    return [ball(M(h, T(0, 0.1, 0.55), S(0.45)), hexc('5aa83e'))]

def bowl(h):
    return sprouts(M(h, T(0, -0.2, 0.7), S(0.6)), 6)

def sleigh(m, tilt=0.0):
    r = M(m, Rz(tilt))
    out = [box(M(r, T(0, 1.2, 0), S(5.0, 1.6, 2.6)), hexc('c8283a'), 0.05, 0.3),
           box(M(r, T(-1.8, 2.6, 0), S(1.4, 1.6, 2.6)), hexc('c8283a'), 0.05, 0.3),
           box(M(r, T(0, 2.05, 0), S(5.1, 0.2, 2.7)), hexc('f2c94c'), 0.2, 0.02)]
    for s in (-1, 1):
        out.append(box(M(r, T(0, 0.15, 1.1 * s), S(6.0, 0.2, 0.2)), hexc('f2c94c'), 0.2, 0.02))
    out.append(box(M(r, T(0.8, 2.8, 0), S(2.0, 1.4, 1.6)), hexc('8a5a2b')))
    return out

def night_env():
    return env(NIGHT, shadow_center=(0, 2, 0), shadow_size=30, lights=street_lights(-10))

def nstreet(t, n=40):
    items = snowy_street(t, night=True, with_party=False, z_road=-10)
    items += tree_pine(-10, -3, 1.0, lights=True, t=t, snow=True)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def hoverpose(t, k=1.0):
    return dict(jump=0, lleg=-0.3, rleg=0.2, larm=(2.9, 0.4), rarm=(2.9, -0.4), mouth='grin', eyes='happy')

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 20)
    fly = [(-2.6, 0.4, 0.3, 1), (0.3, -1.0, 0.0, 2), (3.0, 0.6, -0.3, 4)]
    for k, (x, z, yaw, i) in enumerate(fly):
        up = 2.2 * ease((sg - 0.2 - k * 0.1) / 0.3) + 0.3 * math.sin(t * 3 + k) * (sg > 0.3)
        items += character(M(T(x, max(0, up), z), Ry(yaw)), folk(i), dict(hoverpose(t), rprop=sprout_in if up < 0.5 else None), t)
    c = frame_cam([(-2.6, 0, 0.4), (3.0, 0, 0.6)], (0.0, 0.05, 1), fov=40, margin=1.3, height=9.0, lift=1.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.55: ov.append(st('1 SPROUT = 1 MINUTE OF POWERS', t, d * 0.55, bg=(60, 150, 60), size=54, y=1420))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_nan(t, d, G):
    sg = t / d
    items = street(t, 20) + building(0, -9, 12, 10, 6, hexc('8a6a9a'), seed=3)
    items += [box(M(T(0, 10.6, -5.9), S(6, 1.4, 0.2)), hexc('f2c94c'), 0.6, 0.05)]
    x = -6 + 8 * ease(sg); y = 4.5 + 0.4 * math.sin(t * 2)
    items += character(M(T(x, y, 0), Ry(0.5), Rz(-0.2)), NAN, dict(hoverpose(t), larm=(2.9, 0.2), rarm=(1.3, -0.2), rprop=bowl), t)
    c = frame_cam([(-3, 3, 0), (3, 3, 0)], (0.0, 0.05, 1), fov=42, margin=1.3, height=9.0)
    ov = [tag('NAN: 40 A DAY')]
    if sg > 0.5: ov.append(st('FLIES TO BINGO', t, d * 0.5, bg=(220, 70, 130), size=90, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1660)

def s_gold(t, d, G):
    sg = t / d
    items = street(t, 10) + shopfront(0, -7, hexc('3a8f4a'), hexc('f0f0f0'), t)
    items += car(3.2, 0.8, hexc('f2c94c'), rot=0.3)
    items += sprouts(M(T(-2.4, 2.8, -3.0), S(0.9)))
    items += [box(M(T(-2.4, 1.4, -3.0), S(2.6, 2.8, 1.6)), hexc('7a4e2c'))]
    items += character(M(T(-0.2, 0, 0.6), Ry(0.2)), folk(5, shirt=hexc('2a2a30'), sleeve=hexc('2a2a30'), glasses=hexc('111111')), dict(mouth='grin', eyes='open', larm=(0.8, 0.4)), t)
    c = frame_cam([(-2.4, 0, -3.0), (3.2, 0, 0.8), (-0.2, 0, 0.6)], (0.0, 0.12, 1), fov=40, margin=1.15, height=6.5)
    ov = [tag('SPROUTS: £400 EACH')]
    if sg > 0.5: ov.append(st("GREENGROCER'S LAMBO", t, d * 0.5, bg=(230, 160, 30), size=76))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1660)

def s_queue(t, d, G):
    sg = t / d
    items = kitchen(t)
    items += sprouts(M(T(0, 3.8, -8.0), S(1.2)), 9)
    for k in range(5):
        x = -4.0 + k * 2.0
        items += character(M(T(x, 0, 1.0 + 0.6 * (k % 2)), Ry(0.3 * math.sin(k))), folk(k, scale=0.8),
                           dict(mouth='shock', eyes='wide', larm=(2.6 + 0.3 * math.sin(t * 9 + k), 0.4), rarm=(2.0 + 0.5 * math.sin(t * 8 + k), -0.4),
                                jump=0.4 * abs(math.sin(t * 7 + k))), t)
    c = frame_cam([(-4.0, 0, 1.0), (4.0, 0, 1.0)], (0.0, 0.12, 1), fov=56, margin=1.0, height=5.0)
    ov = [tag('SCHOOL DINNER QUEUE')]
    if sg > 0.45: ov.append(st('WAR ZONE', t, d * 0.45, bg=(30, 30, 40), size=120))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.2 if sg > 0.45 else 0.05, cap_y=1660)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 20)
    sick = sg > 0.6
    items += character(M(T(0, 0, 0), Ry(0.0)), dict(HARVEY, skin=(0.55, 0.75, 0.45)) if sick else HARVEY,
                       dict(mouth='sad' if sick else 'flat', eyes='tired' if sick else 'open', rprop=sprout_in if sg > 0.45 else None, rarm=(1.6, -0.2) if sg > 0.45 else (0, 0)), t)
    c = frame_cam([(0, 0, 0)], (0.0, 0.1, 1), fov=40, margin=2.0, height=5.5)
    ov = [tag('HARVEY, 11')]
    if sg > 0.3: ov.append(st('POWERS: NONE', t, d * 0.3, bg=(30, 30, 40), size=100))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1660)

def s_sleigh(t, d, G):
    sg = t / d
    items = nstreet(t)
    fall = ease(min(1, sg / 0.5))
    y = 14 * (1 - fall)
    items += sleigh(M(T(1.0, y, -2.5), Ry(0.4)), tilt=0.35 * fall)
    items += character(M(T(-2.6, 0, -1.0), Ry(0.5)), SANTA, dict(mouth='shock' if fall >= 1 else 'open', eyes='wide', larm=(1.2, 0.7), rarm=(1.2, -0.7)), t)
    for k in range(6):
        if sg > 0.5:
            ph = (t * 1.2 + k / 6) % 1
            items.append(ball(M(T(1.0 + 0.6 * math.sin(k), 3.5 + ph * 4, -2.5), S(0.9 * (1 - ph) + 0.3)), (0.35, 0.35, 0.38)))
    c = frame_cam([(-2.6, 0, -1.0), (1.0, 0, -2.5)], (0.0, 0.12, 1), fov=42, margin=1.45, height=8.0)
    ov = [tag('CHRISTMAS EVE')]
    if sg > 0.5: ov.append(st('SLEIGH: BROKEN', t, d * 0.5, size=96))
    return dict(items=items, cam=c, env=night_env(), ov=ov, shake=0.5 if 0.48 < sg < 0.6 else 0, flash=0.5 if 0.48 < sg < 0.52 else 0, cap_y=1660)

def s_nanate(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(0, 0, -3.0), Ry(0.0)), NANC, dict(SIT, jump=-0.7, mouth='grin', eyes='happy', larm=(0.6, 0.4), rarm=(0.6, -0.4)), t)
    items += [cyl(M(T(1.6, 0.6, -1.2), S(1.6, 0.5, 1.6)), hexc('e8e8f0'))]
    c = frame_cam([(0, 0, -3.0)], (0.1, 0.12, 1), fov=40, margin=1.8, height=5.0)
    ov = [tag("NAN ATE THEM ALL")]
    if sg > 0.5: ov.append(st('IN NOVEMBER', t, d * 0.5, bg=(30, 30, 40), size=110))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

def s_plate(t, d, G):
    sg = t / d
    items = lounge(t, tree=False) + dining_table(0, -0.5, w=5, d=3)
    lift = ease((sg - 0.45) / 0.25)
    items += [cyl(M(T(0.2, 3.3, 0.6), S(2.6, 0.1, 2.6)), WHITE)]
    items += [ball(M(T(0.3 - 1.4 * lift, 3.7 + 0.3 * lift, 0.6), S(0.9, 0.6, 0.8)), hexc('e0b050'))]
    items += [ball(M(T(0.3, 3.65, 0.6), S(0.6)), hexc('5aa83e'), 0.25 * lift)]
    items += character(M(T(0, 0, -2.6), Ry(0.0)), HARVEY, dict(mouth='flat', eyes='open', hpitch=0.2), t)
    c = frame_cam([(0, 0, -2.6), (0, 0, 0.2)], (0.3, 0.4, 1), fov=38, margin=1.3, height=5.0)
    ov = [tag('SPROUTS LEFT IN TOWN: 1')]
    if sg > 0.6: ov.append(st('UNDER A POTATO', t, d * 0.6, bg=(230, 160, 30), size=90))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1700)

def s_watch(t, d, G):
    sg = t / d
    items = nstreet(t, 30) + sleigh(M(T(4.5, 0, -4.0), Ry(0.4)), tilt=0.35)
    items += crowd(t, 10, 0, -6.5, spread=(10, 3), seed=4, dance=0.0, face_to=(0, 0, 2), mood='flat')
    eat = sg > 0.55
    items += character(M(T(0, 0, 1.2), Ry(0.0)), HARVEY, dict(mouth='open' if eat else 'flat', eyes='closed' if eat else 'open', rprop=sprout_in, rarm=(2.2, -0.1) if eat else (1.2, -0.2)), t)
    k = ease(sg)
    c = frame_cam([(0, 0, 1.2)], (0.0, 0.08, 1), fov=40 - 8 * k, margin=1.8, height=5.5)
    ov = [tag('THE WHOLE TOWN IS WATCHING')]
    return dict(items=items, cam=c, env=night_env(), ov=ov, cap_y=1660)

def s_power(t, d, G):
    sg = t / d
    items = nstreet(t, 40)
    up = ease((sg - 0.2) / 0.3)
    hx = 0.0
    items += character(M(T(hx, 0.6 * up, 0.8), Ry(0.0)), HARVEY, dict(mouth='grin', eyes='wide', rarm=(3.0, -0.1), larm=(0.4, 0.4), jump=0), t)
    items += sleigh(M(T(hx + 0.3, 4.4 + 4.0 * up + 0.6 * up, 0.8), Ry(0.4)), tilt=0.0)
    items += crowd(t, 8, 0, -7.0, spread=(10, 3), seed=4, dance=1.0 if sg > 0.5 else 0.0, face_to=(0, 0, 2), mood='grin' if sg > 0.5 else 'flat')
    c = frame_cam([(-2, 0, 0.8), (2, 0, 0.8)], (0.0, 0.05, 1), fov=44, margin=1.2, height=13.0)
    ov = []
    if sg > 0.3: ov.append(st('STRONGEST POWER EVER', t, d * 0.3, bg=(230, 160, 30), size=72, y=1450))
    return dict(items=items, cam=c, env=night_env(), ov=ov, flash=0.7 if 0.2 < sg < 0.24 else 0, flash_col=(1.0, 0.95, 0.6), shake=0.3 if sg > 0.2 and sg < 0.4 else 0, cap_y=1700)

def s_throw(t, d, G):
    sg = t / d
    items = nstreet(t, 40)
    k = ease(sg / 0.6)
    items += sleigh(M(T(-3 + 10 * k, 6 + 14 * k, -8 - 10 * k), Ry(0.4)), 0.0)
    items += character(M(T(0, 0, 1.2), Ry(0.2)), HARVEY, dict(mouth='grin', eyes='happy', rarm=(2.9, -0.4), larm=(2.9, 0.4), jump=0.4 * abs(math.sin(t * 6))), t)
    c = frame_cam([(-1.5, 0, 1.2), (1.5, 0, 1.2)], (0.0, 0.05, 1), fov=44, margin=1.5, height=9.0, lift=1.0)
    ov = [tag('EVERY HOUSE. ON TIME.')]
    if sg > 0.6: ov.append(st('THEN I WAS SICK', t, d * 0.6, bg=(90, 160, 60), size=72))
    if sg > 0.8: ov.append(tag("IN SANTA'S HAT", 1560, dark=True))
    return dict(items=items, cam=c, env=night_env(), ov=ov, cap_y=1700)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t) + gift(M(T(1.8, 0, 0.2), S(1.0)), hexc('c8283a'))
    opn = sg > 0.35
    if opn: items += sprouts(M(T(1.8, 2.1, 0.2), S(1.1)), 8)
    items += character(M(T(-1.0, 0, -0.6), Ry(0.3)), HARVEY, dict(mouth='shock' if opn else 'grin', eyes='wide' if opn else 'happy'), t)
    c = frame_cam([(-1.0, 0, -0.6), (1.8, 0, 0.2)], (0.0, 0.15, 1), fov=40, margin=1.5, height=5.0)
    ov = [tag("SANTA LEFT ME A PRESENT")]
    if opn: ov.append(st('SPROUTS', t, d * 0.35, bg=(60, 150, 60), size=120))
    if sg > 0.65: ov.append(tag('WHAT POWER WOULD YOU WANT?', 430, dark=True, size=46))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_grandad(t, d, G):
    sg = t / d
    items = street(t, 10)
    up = ease((sg - 0.3) / 0.3)
    lift = M(T(0, 5.4 * up, 3.2 - 3.6 * (1 - up)), Rz(0.12 * math.sin(t * 3) * up))
    items += [(k_, M(lift, m_), c_, e_, b_) for (k_, m_, c_, e_, b_) in car(0, 0, hexc('2f7de0'), rot=math.pi / 2)]
    items += character(M(T(0, 0, 3.2), Ry(0.0)), GRANDAD, dict(mouth='grin' if up > 0.5 else 'flat', eyes='wide', larm=(3.0 * up, 0.3), rarm=(3.0 * up, -0.3), rprop=sprout_in if up < 0.01 else None), t)
    c = frame_cam([(-2.5, 0, 0), (2.5, 0, 0)], (0.0, 0.1, 1), fov=42, margin=1.3, height=10.0)
    ov = [tag("GRANDAD'S DRIVING TEST")]
    if sg > 0.7: ov.append(st('FAILED', t, d * 0.7, size=120))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1680)

def s_freezer(t, d, G):
    sg = t / d
    items = kitchen(t)
    items += [box(M(T(-3.5, 2.6, -7.2), S(3.0, 5.2, 2.4)), hexc('e8eef2'), 0.05, 0.15)]
    items += character(M(T(-0.8, 0, -3.5), Ry(-0.4)), MUM, dict(mouth='flat', eyes='open', larm=(1.4, 0.3), lprop=lambda h: [box(M(h, T(0, 0, 0.6), S(1.2, 1.4, 0.3)), hexc('3a8f4a'))]), t)
    c = frame_cam([(-0.8, 0, -3.5), (-3.5, 0, -7.2)], (0.1, 0.15, 1), fov=40, margin=1.4, height=6.5)
    ov = [tag('MUM CHECKS THE FREEZER')]
    if sg > 0.45: ov.append(st('JUST PEAS', t, d * 0.45, bg=(60, 150, 60), size=110))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

def s_launch(t, d, G):
    sg = t / d
    items = nstreet(t, 40)
    k = ease((sg - 0.3) / 0.6)
    sl = M(T(0.3 + 4 * k, 8.0 + 6 * k, 0.8 - 6 * k), Ry(0.4))
    items += sleigh(sl)
    items += character(M(sl, T(0.6, 1.6, 0), Ry(-0.4)), SANTA, dict(SIT, mouth='shock' if k < 0.5 else 'grin', eyes='wide', larm=(2.6, 0.3)), t)
    items += character(M(T(0, 0.6 * (1 - k), 0.8), Ry(0.0)), HARVEY, dict(mouth='grin', eyes='wide', rarm=(3.0, -0.1), larm=(0.4, 0.4)), t)
    c = frame_cam([(-3, 0, 0.8), (3, 0, 0.8)], (0.0, 0.0, 1), fov=50, margin=1.1, height=18.0, lift=1.5)
    ov = []
    if sg > 0.5: ov.append(st('WITH SANTA IN IT', t, d * 0.5, bg=(200, 40, 50), size=84, y=1000))
    return dict(items=items, cam=c, env=night_env(), ov=ov, cap_y=1700)

SHOTS = [
    dict(say="[drama] In this town, every time you eat a sprout, [flat] you get a superpower. For one minute.", fn=s_hook, music=0.8, pad=0.3,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.2, 'whoosh', 0.4), (d * 0.3, 'whoosh', 0.4), (d * 0.55, 'ding', 0.5)]),
    dict(say="[n] Nan eats forty a day. [flat] She flies to bingo.", fn=s_nan, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] Sprouts cost more than gold. [flat] The greengrocer drives a Lamborghini.", fn=s_gold, music=1.0,
         sfx=lambda d, v: [(0.05, 'cash', 0.5), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] And the school dinner queue [flat] is a war zone.", fn=s_queue, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'boom', 0.5)]),
    dict(say="[n] Grandad ate one before his driving test. [flat] He lifted the car. He failed.", fn=s_grandad, music=1.0, pad=0.3,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'boom', 0.5), (d * 0.7, 'buzz', 0.5)]),
    dict(say="[n] Me? I'm Harvey. [flat] The only kid in town who can't eat sprouts. [n] One bite, and I'm sick.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'thud', 0.5), (d * 0.6, 'sad_trombone', 0.3)]),
    dict(say="[drama] But one day, it's Christmas Eve. [n] And Santa's sleigh breaks down. [flat] Right outside our house.", fn=s_sleigh, music=0.8, pad=0.3,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.48, 'boom', 0.9)]),
    dict(say="[n] Everyone runs for the sprouts. [flat] But Nan ate them all. In November.", fn=s_nanate, music=1.0, pad=0.3,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] Mum checks the freezer. [flat] Just peas.", fn=s_freezer, music=0.9, pad=0.3,
         sfx=lambda d, v: [(0.05, 'door', 0.4), (d * 0.45, 'sad_trombone', 0.3)]),
    dict(say="[n] There's one left in the whole town. [flat] On my plate. Hidden under a potato.", fn=s_plate, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.3), (d * 0.45, 'riser', 0.3), (d * 0.6, 'ding', 0.5)]),
    dict(say="[drama] The whole town is watching. [n] So I eat it.", fn=s_watch, music=0.4, pad=0.4,
         sfx=lambda d, v: [(0.05, 'riser', 0.5), (d * 0.6, 'snap', 0.5)]),
    dict(say="[hype] And I get the strongest power anyone has ever had. [n] I lift the sleigh with one hand.", fn=s_power, music=1.2, pad=0.5,
         sfx=lambda d, v: [(d * 0.2, 'power_down', 0.0), (d * 0.2, 'boom', 0.9), (d * 0.5, 'cheer', 0.7)]),
    dict(say="[n] Then I throw it back into the sky. [flat] With Santa in it.", fn=s_launch, music=1.1, pad=0.3,
         sfx=lambda d, v: [(d * 0.3, 'whoosh', 0.7), (d * 0.5, 'ding', 0.5)]),
    dict(say="[n] Santa makes it to every house. [flat] Then I'm sick. In his hat.", fn=s_throw, music=1.0, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.6), (d * 0.6, 'thud', 0.5), (d * 0.8, 'sad_trombone', 0.3)]),
    dict(say="[n] Next morning, Santa's left me a present. [flat] It's sprouts. A thousand of them. [q] What power would you want? Tell me.", fn=s_end, music=0.9, pad=1.6,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.35, 'boom', 0.5), (d * 0.65, 'ding', 0.4)]),
]
