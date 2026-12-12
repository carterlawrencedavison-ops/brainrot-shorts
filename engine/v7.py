"""Short 7 — Patrick (the rabbit who ignores everyone)."""
import math
from common import *
from lib2 import *
from lib3 import *
import ui
from PIL import Image, ImageDraw
from v3 import lounge, lounge_env, MUM, DAD, NAN

OUTFILE = 'Short 7 - Patrick Does Not Care.mp4'
HOOK = 'PATRICK DOES NOT CARE'
HOOK_BG = (120, 80, 50)
MUSIC = 'lofi'; BPM = 80; MUSIC_GAIN = 0.18
EXPRESSIVE = True; SEED = 70
CAP_FIX = {'nineteen seventy four': '1974', 'PowerPoint': 'PowerPoint'}
HIGHLIGHT = ['patrick', 'patrick.', 'patrick...', 'patrick!', 'nothing.', 'wall.', 'equally.', 'two.', 'cabbage', 'cabbage!', 'eating.',
             'food.', 'hi.', "doesn't.", 'staring.', 'care']

OLLIE = dict(skin=SKIN, shirt=hexc('3fa3d9'), sleeve=hexc('3fa3d9'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), scale=0.8, seed=1)

KNEEL = dict(lleg=1.45, rleg=1.45, jump=-1.25)
SITF = dict(lleg=-1.5, rleg=-1.5, jump=-1.55)

OL = (-2.6, 0, 4)        # Ollie spot
RB = (1.0, 0, 4)         # Patrick spot

def pen(t):
    out = [cyl(M(T(RB[0], 0.04, RB[2]), S(7.5, 0.08, 6.0)), hexc('a9cf7a')),
           box(M(T(RB[0] + 2.5, 0.3, RB[2] - 2.0), Ry(0.4), S(2.0, 0.6, 1.4)), hexc('e8c96a'), 0, 0.3)]
    return out

def scene(t, rabbit_turn=math.pi / 2, hop=0.0, eat=0.0, rb_pos=None, look=0.0, rb_extra=None):
    items = lounge(t) + pen(t)
    x, y, z = rb_pos or RB
    items += rabbit(M(T(x, y, z), Ry(rabbit_turn), S(1.0)), t, hop=hop, eat=eat, look=look, col=hexc('e9e4da'))
    if rb_extra: items += rb_extra
    return items

def ollie(t, pose, pos=OL, yaw=math.pi / 2):
    return character(M(T(*pos), Ry(yaw)), OLLIE, pose, t)

def side_cam(t, d, push=0.0):
    return cam_lerp(((-0.8, 6.0, 17), (-0.8, 2.0, 4)), ((-0.8, 5.6, 15.5 - push), (-0.8, 2.1, 4)), t / d, (46, 44))

def s1(t, d, G):
    items = scene(t) + ollie(t, dict(KNEEL, mouth='grin', eyes='happy', larm=(0.9, 0.2), rarm=(0.9, -0.2)))
    return dict(items=items, cam=side_cam(t, d), env=lounge_env(t))

def s2(t, d, G):
    items = scene(t) + ollie(t, dict(KNEEL, rarm=(1.35, 0), mouth='open' if t < d * 0.6 else 'flat', talk=0.4 if t < d * 0.6 else 0,
                                     rprop=lambda h: cabbage(M(h, T(0, -0.3, 0.5)), 0.9)))
    k = ease(t / d)
    c = dict(eye=(lerp(3.5, 3.0, k), 4.6, lerp(13, 11.5, k)), target=(-0.8, 2.0, 4), fov=40)
    return dict(items=items, cam=c, env=lounge_env(t))

def s3(t, d, G):
    k = min(2, int(3 * t / d)); lt = t - k * d / 3
    props = [lambda h: carrot(M(h, T(0, -0.2, 0.5), Rx(1.4))),
             lambda h: [ball(M(h, T(0, -0.3, 0.5), S(1.0, 0.6, 1.0)), hexc('b5e08a'))],
             lambda h: [cyl(M(h, T(0, -0.3, 0.6), S(1.4, 0.5, 1.4)), WHITE)] + [ball(M(h, T(-0.3 + 0.3 * i, -0.0, 0.6 + 0.2 * (i % 2)), S(0.35)), hexc('e0283a')) for i in range(3)]]
    turn = math.pi / 2
    if k == 2:
        turn = math.pi / 2 + ease((lt - 0.6) / 0.6) * (math.pi / 2)  # turns to face the wall
    items = scene(t, turn) + ollie(t, dict(KNEEL, rarm=(1.35, 0), mouth='open', talk=0.4, rprop=props[k]))
    c = side_cam(t, d)
    names = ['CARROT', 'LETTUCE', 'STRAWBERRIES']
    ov = [(ui.label_tag(f'ATTEMPT #{k + 2}: {names[k]}', bg=(255, 255, 255), size=50), 540, 470, 1.0, 1 + 0.2 * (1 - eout(lt / 0.2)))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s4(t, d, G):
    k = min(3, int(4 * t / d))
    items = scene(t)
    fam = [(MUM, (-1.5, 0, 0.0), 0.6), (DAD, (-3.6, 0, 1.0), 1.0), (NAN, (3.4, 0, 6.6), -2.4)]
    for i, (st, p, yaw) in enumerate(fam):
        active = (i == k - 1) if k > 0 else False
        items += character(M(T(*p), Ry(yaw)), st, dict(KNEEL, mouth='open' if active else 'flat', talk=0.7 if active else 0,
                                                       larm=(1.2, 0.2) if active else (0.3, 0), rarm=(1.2, -0.2) if active else (0.3, 0)), t)
    items += ollie(t, dict(KNEEL, mouth='flat'), pos=(-4.6, 0, 5.5), yaw=1.2)
    if k >= 3:
        for i in range(4):
            y = 3 + ((t * 1.3 + i * 0.6) % 2.5)
            items += [box(M(T(-1.5 + i * 0.5, y, 8), Rz(0.3), S(0.3, 0.3, 0.1)), (0.1, 0.1, 0.1)), box(M(T(-1.35 + i * 0.5, y + 0.45, 8), S(0.07, 0.8, 0.07)), (0.1, 0.1, 0.1))]
    c = cam_lerp(((-0.5, 8, 17), (-0.5, 1.8, 3.5)), ((-0.5, 7.5, 15.5), (-0.5, 2.0, 3.5)), t / d, (48, 46))
    return dict(items=items, cam=c, env=lounge_env(t))

def slide_card():
    w, h = 900, 560
    img = ui.rounded(w, h, 26, (255, 255, 255, 255), (40, 40, 40, 255), 6)
    d = ImageDraw.Draw(img)
    d.rectangle((6, 6, w - 7, 120), fill=(196, 72, 38))
    d.text((40, 30), '10 REASONS YOU SHOULD', font=ui.font(50, 1), fill=(255, 255, 255))
    d.text((40, 150), 'LOVE ME  (by Ollie, age 9)', font=ui.font(46, 1), fill=(30, 30, 30))
    for i, line in enumerate(['1. I bring you cabbage', '2. I bring you MORE cabbage', '3. I am nice', '4. please']):
        d.text((50, 240 + i * 72), line, font=ui.font(46, 2), fill=(40, 40, 40))
    return ui.drop_shadow(img)

_SL = None
def s5(t, d, G):
    global _SL
    if _SL is None: _SL = slide_card()
    asleep = t > d * 0.6
    items = scene(t, math.pi / 2 + 0.6, rb_extra=None)
    items += ollie(t, dict(KNEEL, larm=(1.0, 0), rarm=(1.0, 0), mouth='open', talk=0.6, eyes='happy'))
    items += laptop(M(T(-1.2, 0.06, 4), Ry(-math.pi / 2)))
    if asleep:
        for i in range(3):
            y = 3.5 + ((t * 0.9 + i * 0.5) % 1.5)
            items.append(box(M(T(RB[0] + 1 + i * 0.3, y, RB[2]), S(0.4 - i * 0.08, 0.08, 0.08)), WHITE, 0.6, 0))
    c = side_cam(t, d)
    ov = [(_SL, 540, 640, min(1, t / 0.25), 0.9)]
    if asleep:
        ov.append((ui.stamp('PATRICK FELL ASLEEP ON SLIDE 2', bg=(60, 60, 70), size=50), 540, 1000))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s6(t, d, G):
    bite = t > d * 0.6
    items = scene(t, math.pi / 2)
    items += ollie(t, dict(SITF, mouth='sad', eyes='tired', hpitch=0.2 if not bite else 0, rarm=(2.0 if bite else 1.2, -0.2),
                           rprop=lambda h: cabbage(M(h, T(0, -0.2, 0.45)), 0.8)))
    c = cam_lerp(((1.5, 4.0, 11), (-2.6, 2.2, 4)), ((1.0, 3.8, 9.5), (-2.6, 2.3, 4)), t / d, (44, 40))
    return dict(items=items, cam=c, env=lounge_env(t), vig=0.5)

def s7(t, d, G):
    # Patrick turns, stares, hops over, steals the cabbage
    ph = t / d
    turn = math.pi / 2 + math.pi * ease((ph - 0.05) / 0.2)   # now faces Ollie (-x)
    hopk = ease((ph - 0.55) / 0.25)
    x = lerp(RB[0], OL[0] + 2.3, hopk)
    hop = (hopk * 3) % 1 if 0 < hopk < 1 else 0
    stolen = ph > 0.82
    items = lounge(t) + pen(t)
    items += rabbit(M(T(x, 0, RB[2]), Ry(turn), S(1.0)), t, hop=hop, eat=1.0 if stolen else 0, col=hexc('e9e4da'))
    if stolen:
        items += cabbage(M(T(x - 1.2, 1.3, RB[2]), S(0.7)))
    items += ollie(t, dict(SITF, mouth='shock' if ph > 0.3 else 'sad', eyes='wide' if ph > 0.3 else 'tired',
                           rarm=(2.0 if not stolen else 1.0, -0.2),
                           rprop=None if stolen else (lambda h: cabbage(M(h, T(0, -0.2, 0.45)), 0.8))))
    if ph < 0.5:
        k = ease((ph - 0.2) / 0.3)
        c = dict(eye=(lerp(-1, -0.6, k), 2.6, lerp(9, 6.5, k)), target=(RB[0], 2.2, RB[2]), fov=lerp(46, 34, k))
    else:
        c = side_cam(t, d, 2)
    return dict(items=items, cam=c, env=lounge_env(t), shake=0.04 if stolen else 0, flash=0.3 if 0.82 < ph < 0.85 else 0)

def s8(t, d, G):
    items = lounge(t) + pen(t)
    items += rabbit(M(T(OL[0] + 2.3, 0, RB[2]), Ry(-math.pi / 2), S(1.0)), t, eat=1.0, col=hexc('e9e4da'))
    items += cabbage(M(T(OL[0] + 1.1, 1.3, RB[2]), S(0.6)))
    items += ollie(t, dict(SITF, mouth='grin', eyes='happy', larm=(0.6, 0.4), rarm=(0.6, 0.4)))
    c = side_cam(t, d, 3)
    return dict(items=items, cam=c, env=lounge_env(t))

def s9(t, d, G):
    items = lounge(t) + pen(t)
    items += [cyl(M(T(OL[0] + 1.4, 0.15, RB[2] + 0.2), S(1.6, 0.3, 1.6)), hexc('e8702a')), cyl(M(T(OL[0] + 1.4, 0.35, RB[2] + 0.2), S(1.4, 0.1, 1.4)), hexc('7fc25a'))]
    items += rabbit(M(T(OL[0] + 2.6, 0, RB[2] + 0.2), Ry(-math.pi / 2), S(1.0)), t, eat=1.0, col=hexc('e9e4da'))
    eatk = math.sin(t * 3)
    items += ollie(t, dict(SITF, mouth='grin', eyes='happy', rarm=(1.6 + 0.4 * eatk, -0.2),
                           rprop=lambda h: [box(M(h, T(0, -0.1, 0.5), S(0.8, 0.3, 0.8)), hexc('e8c34a'))]))
    for i in range(3):
        y = 4 + ((t * 1.2 + i * 0.6) % 2)
        items.append(box(M(T(OL[0] + 1.2 + i * 0.6, y, RB[2]), Rz(math.pi / 4), S(0.45, 0.45, 0.15)), hexc('ff4f7a'), 0.6))
    c = side_cam(t, d, 2.5)
    ov = []
    if t > d * 0.72:
        ov.append((ui.stamp('HE LOVES THE FOOD', bg=(60, 60, 70), size=70), 540, 470))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    items = scene(t, math.pi / 2 + math.pi * 0.0)
    items += ollie(t, dict(KNEEL, rarm=(2.6 + 0.3 * math.sin(t * 9), -0.4), mouth='grin', eyes='happy'))
    c = cam_lerp(((2.5, 4.4, 12), (0.2, 2.2, 4)), ((2.3, 4.2, 10.5), (0.2, 2.3, 4)), t / d, (40, 38))
    ov = [(ui.stamp('PATRICK SAYS HI', bg=(120, 80, 50), size=86), 540, 470, min(1, t / 0.2))]
    if t > d * 0.72:
        ov = [(ui.stamp('(HE DOES NOT)', bg=(60, 60, 70), size=86), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] For Christmas, Ollie got a rabbit. [up] He called him Patrick. [flat] Patrick does not care about Ollie.", fn=s1,
         sfx=lambda d, v: [(0, 'pop', 0.5), (d - 1.3, 'scratch', 0.5)]),
    dict(say="[n] Every morning, Ollie kneels down with fresh cabbage. [whisper] Patrick... Patrick... [flat] Nothing. Not even a nose twitch.", fn=s2,
         music=0.6),
    dict(say="[n] Ollie tries a carrot. [whisper] Patrick? [n] Lettuce. [whisper] Patrick! [up] A whole bowl of strawberries! [flat] Patrick turns around, and faces the wall.",
         fn=s3, sfx=lambda d, v: [(k * d / 3, 'pop', 0.5) for k in range(3)] + [(d - 1.6, 'sad_trombone', 0.5)]),
    dict(say="[n] So Ollie brings in backup. [up] Mum tries. [n] Dad tries. [fast] Nan sings him a lullaby from nineteen seventy four. [flat] Patrick ignores everyone equally.",
         fn=s4, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Day nine. Ollie makes a PowerPoint. [q] Ten reasons why you should love me? [n] Patrick fell asleep on slide two.", fn=s5,
         sfx=[(0.1, 'pop', 0.6), (0.2, 'ding', 0.4)]),
    dict(say="[n] Day fourteen. Ollie gives up. [sad] He sits down, picks up the cabbage, and starts eating it himself.", fn=s6, music=0.3),
    dict(say="[drama] And for the first time ever, | [n] Patrick turns around. [whisper] He's staring. [up] He hops over, [hype] and steals the cabbage straight out of his hand!",
         fn=s7, music=0.4, sfx=lambda d, v: [(d * 0.05, 'boom', 0.6), (d * 0.55, 'pop', 0.5), (d * 0.63, 'pop', 0.5), (d * 0.71, 'pop', 0.5), (d * 0.82, 'whoosh', 0.8)]),
    dict(say="[n] Turns out, Patrick never wanted the cabbage. [punch] He just wanted the one you were eating.", fn=s8, music=1.0,
         sfx=lambda d, v: [(d - 1.0, 'ding', 0.5)]),
    dict(say="[n] Now Ollie eats every meal next to Patrick, [up] and Patrick finally loves him. [flat] Well. He loves the food.", fn=s9, music=1.1),
    dict(say="[q] Does your pet ignore you too? [n] Comment their name. [whisper] Patrick says hi. [flat] He doesn't.", fn=s10, pad=1.2, music=1.0,
         sfx=[(0, 'pop', 0.6)]),
]
