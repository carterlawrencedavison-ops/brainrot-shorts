"""Short 10 — Uncle Ricky only has one move: walk in circles, 'what's up brah'."""
import math, random
from common import *
from lib2 import *
from lib4 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD, NAN, SIS
from v8 import chair
from v9 import mall_inside, MALL, shopper_style

OUTFILE = 'Short 10 - Whats Up Brah.mp4'
HOOK = 'MY UNCLE ONLY HAS ONE MOVE'
HOOK_BG = (230, 120, 30)
MUSIC = 'trap'; BPM = 128; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 100
CAP_FIX = {"what's up brah": "WHAT'S UP BRAH", "What's up brah": "WHAT'S UP BRAH"}
HIGHLIGHT = ["brah.", "brah", "what's", "up", "ricky", "goose!", "him.", "nan", "sprouts.", "solved.", "santa.", "lap."]

RICKY = dict(skin=SKIN2, shirt=hexc('f28c28'), sleeve=hexc('f28c28'), pants=hexc('2f3a4a'), shoes=WHITE, glasses=hexc('111111'),
             hat=('backcap', hexc('2e6fb5')), seed=1)
NEIGH1 = dict(skin=SKIN, shirt=hexc('9aa3ad'), pants=hexc('3a3a3a'), hair=(hexc('6a6a6a'), 'flat'), seed=2)
NEIGH2 = dict(skin=SKIN3, shirt=hexc('2e8b3a'), pants=hexc('3a3a3a'), hair=(hexc('111111'), 'curly'), seed=3)
KAREN = dict(skin=SKIN, shirt=hexc('7b4fd0'), pants=hexc('3a3a4a'), hair=(hexc('3a2a1d'), 'flat'), seed=4)

def ricky(t, center, extra=None, r=1.6, speed=1.7, stop=None):
    m, a = circle_walk(t if stop is None else stop, center, r, speed)
    p = dict(walk=0.85 if stop is None else 0, phase=t * 8, mouth='grin', talk=0.0)
    p.update(extra or {})
    return character(m, RICKY, p, t)

def s1(t, d, G):
    items = lounge(t) + ricky(t, (0, 0, 2), dict(talk=0.6 if t > d * 0.6 else 0))
    c = cam_lerp(((0, 7, 16), (0, 3.5, 2)), ((0, 6.5, 14), (0, 3.8, 2)), t / d, (46, 44))
    ov = [(ui.stamp('UNCLE RICKY', bg=(230, 120, 30), size=96), 540, 640, min(1, t / 0.2))] if t < d * 0.5 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    k = 0 if sg < 0.33 else (1 if sg < 0.6 else 2)
    places = [('WEDDING', hexc('f5f5f5'), hexc('e8d8b0')), ('FUNERAL', hexc('2a2a30'), hexc('4a4a55')), ('PARENTS EVENING', hexc('c9d6e3'), hexc('8a9aaa'))]
    name, wall, floor_ = places[k]
    items = room(floor=floor_, wall=wall, wall2=wall, w=30, d=22, h=12)
    rng = random.Random(k)
    for i in range(8):
        x = rng.uniform(-10, 10); z = rng.uniform(-8, -1)
        st = shopper_style(rng, i)
        if k == 1: st['shirt'] = hexc('222228')
        items += character(M(T(x, 0, z), Ry(rng.uniform(-0.3, 0.3))), st, dict(mouth='flat', eyes='wide', look=(0, 0)), t)
    items += ricky(t, (0, 0, 2), dict(talk=0.6))
    c = cam((0, 7, 16), (0, 3.6, 0), 50)
    e = env(INDOOR, sun_col=(0.7, 0.7, 0.7), amb_sky=(0.55, 0.55, 0.58), shadow_center=(0, 2, 0), shadow_size=18)
    ov = [(ui.label_tag(name, bg=(255, 255, 255), size=60), 540, 470)]
    return dict(items=items, cam=c, env=e, ov=ov)

def street(t):
    items = snowy_street(t, night=False, with_party=False, z_road=-4)
    items += car(-6, -4, hexc('e14b4b'), rot=math.pi / 2) + car(6, -4, hexc('3a6ea5'), rot=-math.pi / 2)
    return items

DAYE = env(WINTER_DAY, shadow_center=(0, 0, 0), shadow_size=20)

def s3(t, d, G):
    walk_in = t > d * 0.45
    yell = 1.0 if t < d * 0.75 else 0.3
    items = street(t)
    items += character(M(T(-3.2, 0, 2), Ry(math.pi / 2)), NEIGH1, dict(mouth='open', talk=yell, brows='angry', larm=(1.4 + 0.4 * math.sin(t * 9), 0.4), rarm=(0.4, 0)), t)
    items += character(M(T(3.2, 0, 2), Ry(-math.pi / 2)), NEIGH2, dict(mouth='open', talk=yell, brows='angry', rarm=(1.4 + 0.4 * math.sin(t * 9 + 1), 0.4), larm=(0.4, 0)), t)
    if walk_in:
        items += ricky(t, (0, 0, 2.2), dict(talk=0.6 if t > d * 0.8 else 0), r=1.2)
    c = cam_lerp(((0, 7.5, 22), (0, 3.8, 1)), ((0, 7.0, 20), (0, 4.0, 1.5)), t / d, (50, 48))
    return dict(items=items, cam=c, env=DAYE)

def s4(t, d, G):
    leave = ease((t - d * 0.6) / (d * 0.4))
    items = street(t)
    items += character(M(T(-3.2 - 6 * leave, 0, 2), Ry(-math.pi / 2 if leave > 0 else math.pi / 2)), NEIGH1,
                       dict(mouth='flat', eyes='wide', walk=0.8 if leave > 0 else 0, brows='up'), t)
    items += character(M(T(3.2 + 6 * leave, 0, 2), Ry(math.pi / 2 if leave > 0 else -math.pi / 2)), NEIGH2,
                       dict(mouth='flat', eyes='wide', walk=0.8 if leave > 0 else 0, brows='up'), t)
    items += ricky(t, (0, 0, 2.2), dict(talk=0.3), r=1.2)
    c = cam((0, 7.5, 21), (0, 4.0, 1.5), 50)
    ov = [(ui.stamp('PROBLEM SOLVED', bg=(40, 160, 70), size=80), 540, 470, min(1, (t - d * 0.7) / 0.2))] if t > d * 0.7 else []
    return dict(items=items, cam=c, env=DAYE, ov=ov)

def s5(t, d, G):
    items = mall_inside(t) + grotto(0, -2, t)
    items += character(M(T(0, 2.0, -1.4)), SANTA, dict(lleg=-1.5, rleg=-1.5, jump=-0.8, mouth='flat', eyes='wide', larm=(0.9, 0), rarm=(0.9, 0)), t)
    sorry = t > d * 0.75
    items += character(M(T(3.5, 0, 3.5), Ry(-2.4)), KAREN, dict(mouth='open' if not sorry else 'sad', talk=1.0 if t < d * 0.45 else 0, brows='angry' if not sorry else 'sad',
                                                              larm=(1.5 + 0.4 * math.sin(t * 9), 0.4) if not sorry else (0.2, 0), rarm=(0.3, 0)), t)
    if t > d * 0.35:
        items += ricky(t, (0.5, 0, 3.6), dict(talk=0.6 if 0.55 < t / d < 0.75 else 0), r=1.5)
    c = cam_lerp(((-2, 7, 17), (1, 3.6, 1)), ((-1.5, 6.5, 15), (1, 3.8, 1)), t / d, (50, 48))
    return dict(items=items, cam=c, env=MALL)

def park(t):
    items = ground(hexc('eef2f8')) + snow(t, (0, 0, 0), 100, 25)
    items += tree_pine(-10, -8, 0.9, snow=True, star=False) + tree_pine(9, -10, 1.0, snow=True, star=False)
    items += [box(M(T(0, 0.04, -4), S(14, 0.08, 7)), hexc('8ab8d8'), 0.2, 0)]   # frozen pond
    items += [box(M(T(-6, 0.9, 5), S(4, 0.25, 1.2)), hexc('7a4e2c')), box(M(T(-6, 0.45, 5), S(3.6, 0.9, 0.2)), hexc('5b3a22'))]
    return items

def s6(t, d, G):
    sg = t / d
    items = park(t)
    chase = sg < 0.45
    if chase:
        gx = -6 + t * 4.5
        items += goose(M(T(gx, 0, 1), Ry(math.pi / 2)), t, run=1.0, angry=True)
        for i in range(2):
            items += character(M(T(gx + 3 + i * 1.5, 0, 1.5 - i), Ry(math.pi / 2)), dict(SIS, shirt=hexc(['f2c84b', '4ca3e6'][i]), seed=40 + i),
                               dict(walk=1.0, phase=t * 14, mouth='open', eyes='wide', larm=(2.6, 0.3), rarm=(2.6, 0.3)), t)
        c = cam((gx + 1, 5, 14), (gx + 1.5, 2.5, 1), 46)
    else:
        bowk = ease((sg - 0.82) / 0.12)
        items += goose(M(T(0, 0, 1.5), Ry(0.3)), t, run=0.0, bow=bowk, angry=bowk < 0.5)
        items += ricky(t, (0, 0, 1.5), dict(talk=0.6 if 0.6 < sg < 0.8 else 0), r=2.4, speed=1.5)
        c = cam((0, 7, 19), (0, 2.6, 1.5), 48)
    return dict(items=items, cam=c, env=DAYE, shake=0.04 if chase else 0)

def xmas_table(t, nan_pose=None, ricky_items=None, pigs_left=0, extra_people=True):
    items = lounge(t) + dining_table(0, 0)
    items += turkey(M(T(0, 3.2, 0))) + pigs_blankets(M(T(2.6, 3.2, 0.6)), 8, pigs_left) + sprouts(M(T(-2.6, 3.2, 0.6)))
    sit = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
    if extra_people:
        for st, (x, z, yaw) in ((MUM, (-2.0, -4.3, 0.0)), (DAD, (2.0, -4.3, 0.0)), (SIS, (2.0, 4.3, math.pi))):
            items += chair(x, z, yaw) + character(M(T(x, 0, z), Ry(yaw)), st, dict(sit, mouth='flat', eyes='wide'), t)
    p = dict(mouth='open', brows='angry', talk=0.8, larm=(1.2, 0.3), rarm=(1.2, 0.3))
    p.update(nan_pose or {})
    items += character(M(T(5.5, 0, 0.5), Ry(-math.pi / 2)), NAN, p, t)
    return items

def s7(t, d, G):
    items = xmas_table(t)
    c = cam_lerp(((-3, 9, 15), (1, 3.5, 0)), ((-2, 8, 12), (2, 4.0, 0)), t / d, (48, 44))
    ov = [(ui.label_tag('PIGS IN BLANKETS LEFT: 0', bg=(255, 255, 255), size=50), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    stopk = sg > 0.55
    items = xmas_table(t, nan_pose=dict(talk=0, mouth='flat', brows='angry', larm=(0.2, 0), rarm=(0.2, 0), hyaw=0.5 if stopk else 0))
    if stopk:
        items += character(M(T(-1, 0, 4.6), Ry(2.1)), RICKY, dict(mouth='shock', eyes='wide', larm=(0.4, 0.2), rarm=(0.4, 0.2), lleg=-0.3), t)
        c = cam_lerp(((3.0, 6.2, 0.8), (-1, 4.8, 4.6)), ((2.4, 6.0, 1.6), (-1, 5.0, 4.6)), (sg - 0.55) / 0.45, (44, 38))
    else:
        items += ricky(t, (-1, 0, 5.6), dict(talk=0.6 if sg > 0.3 else 0), r=1.3)
        c = cam((-2, 8, 17), (0, 4, 3), 50)
    return dict(items=items, cam=c, env=lounge_env(t), vig=0.55 if stopk else 0.3, flash=0.3 if 0.55 < sg < 0.58 else 0)

def s9(t, d, G):
    items = xmas_table(t, nan_pose=dict(talk=0, mouth='smile', brows=None, larm=(0.2, 0), rarm=(0.2, 0)))
    x, z, yaw = -2.0, 4.3, math.pi
    eat = math.sin(t * 3)
    items += chair(x, z, yaw) + character(M(T(x, 0, z), Ry(yaw)), RICKY, dict(lleg=-1.5, rleg=-1.5, jump=-0.7, mouth='sad', eyes='tired',
                                                                                 rarm=(1.7 + 0.4 * eat, -0.2), rprop=lambda h: [ball(M(h, T(0, -0.1, 0.5), S(0.5)), hexc('5aa83e'))]), t)
    c = cam_lerp(((-1.2, 6.4, 0.2), (-2, 4.9, 4.3)), ((-1.3, 6.2, 0.8), (-2, 5.0, 4.3)), t / d, (46, 42))
    return dict(items=items, cam=c, env=lounge_env(t))

def s10(t, d, G):
    items = xmas_table(t, nan_pose=dict(talk=0, mouth='grin', eyes='happy', rarm=(1.5, -0.6), larm=(0.2, 0)))
    c = cam_lerp(((-1.5, 7.0, 4.5), (5.5, 5.0, 0.5)), ((-0.8, 6.8, 4.0), (5.5, 5.2, 0.5)), t / d, (46, 42))
    ov = [(ui.stamp('NOBODY BEATS NAN', bg=(200, 30, 40), size=86), 540, 470, min(1, t / 0.2), 1 + 0.2 * (1 - eout(t / 0.3)))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] My uncle Ricky has one move. [up] He walks in circles, [n] and says, [flat] what's up brah.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] It doesn't matter what's happening. [fast] Wedding. Funeral. Parents' evening. [up] Ricky walks in, does a lap, [flat] what's up brah.",
         fn=s2, sfx=lambda d, v: [(0.33 * d, 'pop', 0.5), (0.6 * d, 'pop', 0.5)]),
    dict(say="[n] Christmas Eve, two neighbours are screaming at each other over a parking space. [drama] Ricky walks straight into the middle. [flat] What's up brah.",
         fn=s3, music=0.7, sfx=lambda d, v: [(d * 0.45, 'boom', 0.5)]),
    dict(say="[n] They both just stop. [q] Who even is this guy? [up] They go home. [punch] Problem solved.", fn=s4, sfx=lambda d, v: [(d * 0.7, 'ding', 0.6)]),
    dict(say="[n] At the shopping centre, a woman is shouting at Santa. [drama] Ricky does a lap of the grotto. [flat] What's up brah. [up] She apologises to Santa.",
         fn=s5, sfx=lambda d, v: [(d * 0.35, 'whoosh', 0.5), (d * 0.75, 'ding', 0.5)]),
    dict(say="[n] At the park, a goose is chasing children. [hype] A goose! [drama] Ricky does a lap. [flat] What's up brah. [n] And the goose... [whisper] respects him.",
         fn=s6, music=0.8, sfx=lambda d, v: [(0.2, 'scratch', 0.4), (d * 0.82, 'ding', 0.6)]),
    dict(say="[n] But then, Christmas Day. [drama] Nan finds out someone ate all the pigs in blankets.", fn=s7, music=0.2, sfx=[(0.6, 'boom', 0.8)]),
    dict(say="[n] Ricky walks in. Does his lap. [flat] What's up br... | [drama] Nan looks at him.", fn=s8, music=0.0,
         sfx=lambda d, v: [(d * 0.55, 'scratch', 0.9), (d * 0.6, 'boom', 0.7)]),
    dict(say="[n] For the first time in his life, [sad] Ricky stops walking. [whisper] He sits down. And eats his sprouts.", fn=s9, music=0.3,
         sfx=lambda d, v: [(d - 1.4, 'sad_trombone', 0.5)]),
    dict(say="[up] Nobody beats Nan. [n] Comment if your family has a Ricky. [flat] What's up brah.", fn=s10, pad=1.3, music=1.1, sfx=[(0, 'pop', 0.6)]),
]
