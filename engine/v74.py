"""Short 74 — 'In this town, it's been Christmas Day every single day since 1987.' Santa hasn't had a day off in thirty-nine years (delivers in his slippers); Nan can carve a turkey with her eyes shut; the Christmas number one has been number one for 2,035 weeks. Tom is the only one who wants it to stop: he's never seen a Tuesday. One day he wakes up and it's Boxing Day. The town panics: no presents, no turkey, the shops are open; Grandad has never seen a sale and comes home with forty-one tellies; Dad just stands in the kitchen holding a fork. The mayor: 'whose fault is this?' Everyone looks at Tom. He tells them what Boxing Day is for: leftovers. Thirty-nine years of leftovers. The whole town eats turkey sandwiches in its pyjamas; best day ever. Tomorrow's the twenty-seventh: nobody knows what happens on the twenty-seventh. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge, lounge_env, kitchen, bedroom
from v21 import GRANDAD
from v19 import pop
from lib4 import SANTA, turkey
from v64 import tag, st, folk, street, day_env
from v71 import facade

OUTFILE = 'Short 74 - Christmas Every Day Since 1987.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 740; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen eighty seven.': '1987.', 'thirty nine': '39', 'Thirty nine': '39', 'forty one': '41', 'twenty seventh.': '27th.', 'twenty seventh': '27th',
           'two thousand and thirty five': '2,035'}
HIGHLIGHT = ['christmas', 'day', 'slippers.', 'shut.', 'tom.', 'stop.', 'tuesday.', 'boxing', 'day.', 'open.', 'tellies.', 'fork.', 'fault', 'me.', 'leftovers.', 'pyjamas.', '27th.', '27th']

TOM = dict(skin=SKIN2, shirt=hexc('3a8f4a'), sleeve=hexc('3a8f4a'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'curly'), scale=0.8, seed=741)
TOM_PJ = dict(TOM, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('e0a030'), stripe=WHITE)
SANTA_T = dict(SANTA, shoes=hexc('7a5ab0'))
NANX = dict(NAN, hat=('santa', hexc('d42a2a')))
DADX = dict(DAD, hat=('santa', hexc('d42a2a')))
GRANDADX = dict(GRANDAD, hat=('santa', hexc('d42a2a')))
MAYOR = dict(skin=SKIN3, shirt=hexc('1a1a20'), sleeve=hexc('1a1a20'), pants=hexc('1a1a20'), tie=hexc('f2c94c'), hair=(hexc('cccccc'), 'flat'),
             hat=('santa', hexc('d42a2a')), seed=742)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)
santa_hat = lambda rng: ('santa', hexc('d42a2a'))

def knife_prop(hand):
    return [box(M(hand, T(0, -0.1, 0.6), Rx(-0.4), S(0.12, 0.12, 1.3)), (0.85, 0.85, 0.9), 0.1, 0)]

def fork_prop(hand):
    return [box(M(hand, T(0, 0.5, 0.3), S(0.1, 1.4, 0.1)), (0.8, 0.8, 0.85), 0.1, 0)] + \
           [box(M(hand, T(-0.12 + 0.12 * k, 1.35, 0.3), S(0.05, 0.4, 0.05)), (0.8, 0.8, 0.85), 0.1, 0) for k in range(3)]

def sandwich_prop(hand):
    m = M(hand, T(0, 0.1, 0.6))
    return [box(M(m, Rz(0.3), S(1.0, 0.18, 1.0)), hexc('f2e2b8')), box(M(m, T(0, 0.14, 0), Rz(0.3), S(0.95, 0.1, 0.95)), hexc('d9a070')),
            box(M(m, T(0, 0.27, 0), Rz(0.3), S(1.0, 0.18, 1.0)), hexc('f2e2b8'))]

def tellies(hand, n=4):
    out = []
    for k in range(n):
        out += [box(M(hand, T(1.4, -1.2 + k * 1.15, 0.6), S(1.9, 1.1, 0.9)), hexc('222428')),
                box(M(hand, T(1.4, -1.2 + k * 1.15, 1.07), S(1.6, 0.8, 0.05)), [(0.3, 0.5, 1.0), (1.0, 0.4, 0.3), (0.3, 0.9, 0.5), (0.9, 0.8, 0.3)][k % 4], 0.9, 0)]
    return out

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 50)
    items += crowd(t, 7, 0, -1.5, spread=(5.5, 2.0), seed=74, dance=0.6, mood='grin', hats=santa_hat)
    c = frame_cam([(-5.5, 0, -1.5), (5.5, 0, -1.5)], (0.0, 0.15, 1), fov=42, margin=1.1, height=6.5)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.3: ov.append(st("IT'S CHRISTMAS DAY", t, d * 0.3, size=86))
    if sg > 0.6: ov.append(st('EVERY DAY SINCE 1987', t, d * 0.6, bg=(46, 139, 58), size=70, y=1540, rot=4))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_santa(t, d, G):
    sg = t / d
    items = street(t, 30)
    x = -1.0 + t * 0.4
    items += character(M(T(x, 0, 0.0), Ry(math.pi / 2 - 0.6)), SANTA_T, dict(walk=0.5, mouth='flat', eyes='tired', lean=0.25, rarm=(0.4, -0.2),
                       rprop=lambda h: [ball(M(h, T(0, -0.7, -0.4), S(1.4, 1.7, 1.3)), hexc('8a5a2b'))]), t)
    c = frame_cam([(x, 0, 0.0)], (0.15, 0.12, 1), fov=38, margin=1.5, height=7.4)
    ov = [tag("SANTA'S LAST DAY OFF: 1986", size=48)]
    if sg > 0.55: ov.append(st('SLIPPERS', t, d * 0.55, bg=(122, 90, 176), size=100, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def s_nan(t, d, G):
    sg = t / d
    items = lounge(t) + dining_table(0, -1.0, w=7, d=4) + turkey(M(T(0.6, 3.3, -0.6), S(0.9)), eaten=min(0.6, sg * 0.8))
    cut = math.sin(t * 10)
    items += character(M(T(-2.6, 0, -0.2), Ry(0.7)), NANX, dict(mouth='smile', eyes='closed', rarm=(1.3 + 0.3 * cut, -0.5), rprop=knife_prop), t)
    c = frame_cam([(-2.6, 0, -0.2), (1.2, 0, -0.6)], (0.15, 0.3, 1), fov=40, margin=1.35, height=6.0)
    ov = [tag('TURKEY. EVERY DAY.')]
    if sg > 0.5: ov.append(st('EYES SHUT', t, d * 0.5, size=100, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_number1(t, d, G):
    sg = t / d
    items = lounge(t, fire=False) + tv(0, 4.5, -9.6, screen_col=(0.9, 0.3, 0.3), w=9, h=5) + tv_stand(0, -9.6) + couch(0, -1.0)
    items += character(M(T(-1.6, 1.2, -1.0), Ry(0.0)), DADX, dict(SIT, jump=-0.62, mouth='flat', eyes='tired'), t)
    items += character(M(T(1.6, 1.2, -1.0), Ry(0.0)), NANX, dict(SIT, jump=-0.62, mouth='flat', eyes='tired'), t)
    c = frame_cam([(-1.6, 0, -1.0), (1.6, 0, -1.0)], (0.0, 0.15, 1), fov=40, margin=1.6, height=5.0, lift=0.8)
    ov = [tag('THE CHRISTMAS NUMBER ONE')]
    ov.append((ui.label_tag('NOW PLAYING: SAME SONG', bg=(30, 30, 40), fg=(255, 210, 60), size=44), 540, 1560))
    if sg > 0.45: ov.append(st('WEEK 2,035', t, d * 0.45, bg=(30, 30, 40), size=110, y=1400))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 30)
    items += crowd(t, 5, 0, -7.0, spread=(6.0, 1.0), seed=75, dance=0.8, mood='grin', hats=santa_hat)
    items += character(M(T(0, 0, 1.5), Ry(0.0)), TOM, dict(mouth='flat', eyes='tired', larm=(0.2, 0.3), rarm=(0.2, -0.3)), t)
    c = frame_cam([(-3.5, 0, -7.0), (3.5, 0, -7.0), (0, 0, 1.5)], (0.0, 0.2, 1), fov=40, margin=1.0, height=5.5)
    ov = [tag('TOM, 11')]
    if sg > 0.3: ov.append(st('WANTS IT TO STOP', t, d * 0.3, bg=(30, 30, 40), size=86, y=1380))
    if sg > 0.65: ov.append(tag('NEVER SEEN A TUESDAY', 1540, dark=True, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def calendar(txt):
    return (ui.stamp(txt, bg=(250, 250, 252), fg=(212, 42, 42), size=110, rot=0), 540, 380)

def s_wake(t, d, G):
    sg = t / d
    items = bedroom(t)
    up = ease(min(1, sg * 2))
    items += character(M(T(-5.0, 1.8 - 0.6 * (1 - up), -5.5), Ry(0.3)), TOM_PJ, dict(SIT, mouth='shock' if sg > 0.5 else 'flat', eyes='wide' if sg > 0.5 else 'tired',
                       larm=(2.2, 1.5) if sg > 0.5 else (0, 0), rarm=(2.2, -1.5) if sg > 0.5 else (0, 0)), t)
    c = frame_cam([(-5.0, 0, -5.5)], (0.25, 0.15, 1), fov=40, margin=1.5, height=6.0)
    ov = [tag('ONE MORNING') if sg <= 0.45 else calendar('26 DEC')]
    if sg > 0.6: ov.append(st('BOXING DAY', t, d * 0.6, size=110, y=1380))
    return dict(items=items, cam=c, env=lounge_env(t, 0.5), ov=ov, cap_y=1700)

def s_panic(t, d, G):
    sg = t / d
    items = ground(hexc('eef2f8')) + shopfront(-5.5, -10.0, hexc('c9a070'), hexc('d42a2a'), t) + shopfront(5.5, -10.0, hexc('8a8f9a'), hexc('2f7de0'), t)
    def run_area(i, rng):
        return (rng.uniform(-7, 7) + math.sin(t * 3 + i) * 1.5, rng.uniform(-6, 1))
    items += crowd(t, 10, 0, -3, seed=76, dance=1.3, mood='shock', hats=santa_hat, area_fn=run_area)
    c = frame_cam([(-7, 0, -6), (7, 0, 1), (0, 0, -10)], (0.0, 0.3, 1), fov=42, margin=1.0, height=9.0)
    ov = [tag('THE WHOLE TOWN PANICS')]
    if sg > 0.55: ov.append(st('THE SHOPS ARE OPEN', t, d * 0.55, size=78, y=1420))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.4, cap_y=1720)

def s_grandad(t, d, G):
    sg = t / d
    items = street(t, 20)
    items += character(M(T(0, 0, 0), Ry(0.2)), GRANDADX, dict(mouth='grin', eyes='happy', larm=(2.7, 0.7), rarm=(2.7, -0.7), jump=0.3 * abs(math.sin(t * 7))), t)
    for k in range(4):
        items += tellies(M(T(2.0 - 1.4, 0.6 + 0 * k, -0.5 + 0 * k)), 6) if k == 0 else []
        items += tellies(M(T(-3.8 - 1.4, 0.6, -0.8)), 4) if k == 1 else []
    c = frame_cam([(-3.4, 0, 0), (3.0, 0, 0)], (0.0, 0.15, 1), fov=40, margin=1.2, height=7.5)
    ov = [tag('GRANDAD vs HIS FIRST SALE', size=48)]
    if sg > 0.5: ov.append(st('41 TELLIES', t, d * 0.5, bg=(46, 139, 58), size=100, y=1500))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_dad(t, d, G):
    sg = t / d
    items = kitchen(t)
    items += character(M(T(0.0, 0, 1.5), Ry(0.0)), DADX, dict(mouth='flat', eyes='open', rarm=(0.7, -0.3), rprop=fork_prop), t)
    c = frame_cam([(0, 0, 1.5)], (0.1, 0.12, 1), fov=38, margin=1.75, height=5.5)
    ov = [tag('DAD. NO TURKEY.')]
    if sg > 0.6: ov.append(st('HOLDING A FORK', t, d * 0.6, bg=(30, 30, 40), size=90, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t, 0.6), ov=ov, cap_y=1720)

def s_mayor(t, d, G):
    sg = t / d
    items = facade(t)
    items += character(M(T(-3.5, 0, -3.0), Ry(0.5)), MAYOR, dict(mouth='open', eyes='wide', talk=1.0, rarm=(2.2, -0.5)), t)
    items += crowd(t, 5, 0.5, -7.0, spread=(4.0, 0.8), seed=77, dance=0, mood='flat', hats=santa_hat, face_to=(3.0, -1.0))
    items += character(M(T(3.0, 0, -1.0), Ry(-0.2)), TOM, dict(mouth='shock', eyes='wide'), t)
    c = frame_cam([(-3.5, 0, -3.0), (3.0, 0, -1.0), (0.5, 0, -7.0)], (0.0, 0.25, 1), fov=42, margin=1.05, height=6.0)
    ov = [tag("'WHOSE FAULT IS THIS?'")]
    if sg > 0.55: ov.append(st('EVERYONE LOOKS AT ME', t, d * 0.55, size=72, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1720)

def s_speech(t, d, G):
    sg = t / d
    items = facade(t)
    items += [box(M(T(0, 0.6, -4.5), S(6, 1.2, 3)), hexc('8a5a2b'))]
    items += character(M(T(0, 1.2, -4.5), Ry(0.0)), TOM, dict(mouth='sad' if sg < 0.5 else 'smile', eyes='tired' if sg < 0.5 else 'open', rarm=(1.6, -0.6) if sg > 0.5 else (0, 0), talk=1.0), t)
    c = frame_cam([(0, 1.2, -4.5)], (0.0, 0.1, 1), fov=38, margin=1.7, height=5.0)
    ov = [tag('ONE NORMAL DAY')]
    if sg > 0.6: ov.append(tag("WHAT BOXING DAY IS FOR", 1420, dark=True, size=54))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700)

def s_leftovers(t, d, G):
    sg = t / d
    items = lounge(t) + dining_table(0, -2.0, w=10, d=5)
    k = ease(min(1, sg * 1.6))
    for i in range(int(3 + 9 * k)):
        r, c_ = divmod(i, 4)
        items += turkey(M(T(-3.3 + c_ * 2.2, 3.3 + r * 1.6, -2.0 + (r % 2) * 0.4), S(0.6)))
    items += character(M(T(-5.8, 0, 0.5), Ry(0.6)), TOM, dict(mouth='grin', eyes='happy', larm=(2.6, 0.6), rarm=(2.6, -0.6)), t)
    c = frame_cam([(-5.8, 0, 0.5), (4.5, 0, -2.0)], (0.0, 0.2, 1), fov=42, margin=1.1, height=8.5)
    ov = [st('LEFTOVERS', t, 0.1, bg=(46, 139, 58), size=110, y=420)]
    if sg > 0.4: ov.append(st('39 YEARS OF THEM', t, d * 0.4, size=86, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

def s_end(t, d, G):
    sg = t / d
    items = street(t, 40)
    pj = lambda rng: ('beanie', hexc(rng.choice(['d42a2a', '2e8b3a', '3a6ec8'])))
    items += crowd(t, 6, 0, -4.0, spread=(5.5, 1.5), seed=78, dance=0.4, mood='grin', hats=pj)
    items += character(M(T(0, 0, 1.0), Ry(0.0)), TOM_PJ, dict(mouth='grin', eyes='happy', rarm=(1.9, -0.3), rprop=sandwich_prop), t)
    items += character(M(T(-2.6, 0, 0.4), Ry(0.4)), GRANDADX, dict(mouth='grin', eyes='happy', larm=(1.9, 0.3), lprop=sandwich_prop), t)
    c = frame_cam([(-3.5, 0, -4.0), (3.5, 0, -4.0), (0, 0, 1.0)], (0.0, 0.15, 1), fov=40, margin=1.0, height=5.5)
    ov = [tag('BEST DAY EVER')]
    if sg > 0.5: ov.append(st('TOMORROW: 27TH???', t, d * 0.5, bg=(30, 30, 40), size=84, y=1400))
    if sg > 0.75: ov.append(tag('WHAT HAPPENS ON THE 27TH?', 1560, dark=True, size=46))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1730)

SHOTS = [
    dict(say="[drama] In this town, [flat] it's been Christmas Day [n] every single day since nineteen eighty seven.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.3, 'ding', 0.5), (d * 0.6, 'thud', 0.5)]),
    dict(say="[n] Santa hasn't had a day off in thirty nine years. [flat] He delivers in his slippers.", fn=s_santa, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'pop', 0.5)]),
    dict(say="[n] Dinner is turkey. Every day. [flat] Nan can carve one with her eyes shut.", fn=s_nan, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'snap', 0.5)]),
    dict(say="[n] And the Christmas number one [flat] has been number one for two thousand and thirty five weeks.", fn=s_number1, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Me? I'm Tom. [flat] I'm the only one who wants it to stop. [n] I've never even seen a Tuesday.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.5), (d * 0.65, 'ding', 0.4)]),
    dict(say="[drama] But one day, [n] I wake up, [flat] and it's Boxing Day.", fn=s_wake, music=0.5, pad=0.3,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.45, 'scratch', 0.5), (d * 0.6, 'boom', 0.6)]),
    dict(say="[n] The whole town panics. [flat] No presents. No turkey. [drama] The shops are open.", fn=s_panic, music=1.2,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.55, 'boom', 0.5)]),
    dict(say="[n] Grandad has never seen a sale. [up] He comes home with forty one tellies.", fn=s_grandad, music=1.1,
         sfx=lambda d, v: [(0.05, 'cash', 0.5), (d * 0.5, 'cheer', 0.5)]),
    dict(say="[n] Dad doesn't know what to do without a turkey. [flat] He just stands in the kitchen. [n] Holding a fork.", fn=s_dad, music=0.5,
         sfx=lambda d, v: [(d * 0.6, 'ding', 0.4)]),
    dict(say="[n] The mayor says, [up] whose fault is this? [flat] And everyone looks at me.", fn=s_mayor, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'thud', 0.6)]),
    dict(say="[sad] I just wanted one normal day. [n] So I tell them what Boxing Day is for.", fn=s_speech, music=0.4,
         sfx=lambda d, v: [(d * 0.6, 'riser', 0.4)]),
    dict(say="[up] Leftovers. [n] Thirty nine years of leftovers.", fn=s_leftovers, music=1.1,
         sfx=lambda d, v: [(0.05, 'boom', 0.5), (d * 0.4, 'cheer', 0.6)]),
    dict(say="[n] The whole town eats turkey sandwiches in its pyjamas. [flat] Best day ever. [n] But tomorrow's the twenty seventh. [q] And nobody knows what happens on the twenty seventh. Do you?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.5, 'scratch', 0.5)]),
]
