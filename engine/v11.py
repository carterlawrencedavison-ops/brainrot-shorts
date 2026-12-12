"""Short 11 — W Chews / L Nibbles: little Theo rates Christmas dinner."""
import math
from common import *
from lib2 import *
from lib4 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD, NAN, dog
from v8 import chair

OUTFILE = 'Short 11 - W Chews L Nibbles.mp4'
HOOK = 'MY COUSIN RATES FOOD NOW'
HOOK_BG = (40, 160, 70)
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 110
CAP_FIX = {}
HIGHLIGHT = ['w', 'chew.', 'chew!', 'chews.', 'chews,', 'l', 'nibble.', 'nibble', 'lingo.', 'sprouts.', 'pudding.', 'dog.', 'seconds.', 'lied']

THEO = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, pants=hexc('2b2f3a'), tie=hexc('d42a2a'), hair=(hexc('6b4423'), 'flat'),
            head_extra=None, scale=0.75, seed=1)
WAITER = dict(skin=SKIN2, shirt=WHITE, sleeve=hexc('1e1e24'), jacket=hexc('1e1e24'), pants=hexc('1e1e24'), tie=hexc('1e1e24'),
              hair=(hexc('111111'), 'flat'), seed=2)

KSIT = dict(lleg=-1.5, rleg=-1.5, jump=0.9)
ASIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
SEATS = dict(theo=(-5.2, 0.0, math.pi / 2), mum=(-2.0, -4.3, 0.0), dad=(2.0, -4.3, 0.0), nan=(2.0, 4.3, math.pi), sis=(-2.0, 4.3, math.pi))

def w_stamp(kind, big=False):
    if kind == 'W':
        return ui.stamp('W CHEW' if not big else 'MASSIVE W CHEW', bg=(40, 170, 70), size=100)
    return ui.stamp('L NIBBLE', bg=(210, 40, 40), size=100)

def xmas(t, foods=('turkey', 'roast', 'gravy'), poses=None, skip=()):
    poses = poses or {}
    items = lounge(t) + dining_table(0, 0)
    if 'turkey' in foods: items += turkey(M(T(0, 3.2, 0)))
    if 'roast' in foods: items += roasties(M(T(1.6, 3.2, -1.3)))
    if 'gravy' in foods: items += gravy(M(T(-2.6, 3.2, -1.5)))
    if 'sprouts' in foods: items += sprouts(M(T(-2.4, 3.2, -1.3)))
    if 'pudding' in foods: items += pudding(M(T(-2.4, 3.2, -1.3)), flame=True, t=t)
    cast = dict(theo=THEO, mum=MUM, dad=DAD, nan=NAN, sis=dict(MUM, shirt=hexc('3fae5a'), hair=(hexc('d9a441'), 'long'), seed=9))
    for k, (x, z, yaw) in SEATS.items():
        if k in skip: continue
        items += chair(x, z, yaw)
        base = dict(KSIT if k == 'theo' else ASIT, mouth='smile')
        base.update(poses.get(k, {}))
        items += character(M(T(x, 0, z), Ry(yaw)), cast[k], base, t)
    return items

def theo_cam(t, d, dist=5.5, fov=40):
    x, z, _ = SEATS['theo']
    k = ease(t / d)
    dd = lerp(dist, dist - 0.8, k)
    return dict(eye=(x + dd * 0.72, 5.6, z + dd * 0.72), target=(x, 4.0, z), fov=fov)

def s1(t, d, G):
    sg = t / d
    items = xmas(t, poses=dict(theo=dict(mouth='flat', rarm=(1.2, -0.2), rprop=notepad_hand, brows='angry')))
    c = theo_cam(t, d, 6.5, 44)
    ov = []
    if 0.3 < sg < 0.62: ov.append((w_stamp('W'), 540, 470, 1.0, 1 + 0.2 * (1 - eout((sg - 0.3) * d / 0.25))))
    if sg >= 0.62: ov.append((w_stamp('L'), 540, 470, 1.0, 1 + 0.2 * (1 - eout((sg - 0.62) * d / 0.25))))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def restaurant(t):
    items = room(floor=hexc('3a2a22'), wall=hexc('2a3d33'), wall2=hexc('24362d'), w=26, d=20, h=12)
    for x in (-7, 7):
        items += [box(M(T(x, 3.0, -5), S(5, 0.3, 4)), WHITE), box(M(T(x, 1.5, -5), S(0.5, 3, 0.5)), hexc('3a2a22')),
                  box(M(T(x, 3.5, -5), S(0.2, 0.7, 0.2)), (1, 0.9, 0.7), 0.9)]
    items += [box(M(T(0, 3.0, 0), S(5, 0.3, 4)), WHITE), box(M(T(0, 1.5, 0), S(0.5, 3, 0.5)), hexc('3a2a22')),
              box(M(T(0.8, 3.5, -0.8), S(0.2, 0.7, 0.2)), (1, 0.9, 0.7), 0.9), cyl(M(T(-0.4, 3.2, 0.4), S(1.6, 0.1, 1.6)), WHITE)]
    for i in range(3):
        items.append(box(M(T(-0.6 + i * 0.25, 3.35, 0.4), Ry(i), S(0.5, 0.2, 0.3)), hexc('c98b4a')))
    return items

def s2(t, d, G):
    sg = t / d
    items = restaurant(t)
    items += chair(-3.2, 0, math.pi / 2) + character(M(T(-3.2, 0, 0), Ry(math.pi / 2)), THEO,
                                                     dict(KSIT, mouth='grin' if sg < 0.75 else 'flat', talk=0.7 if (0.25 < sg < 0.42 or sg > 0.72) else 0,
                                                          rarm=(1.3, -0.2) if sg < 0.42 else (0.9, 0), larm=(0.9, 0), brows=None if sg < 0.72 else 'angry'), t)
    items += character(M(T(2.8, 0, 1.0), Ry(-math.pi / 2 - 0.3)), WAITER, dict(mouth='flat', talk=0.7 if (sg < 0.25 or 0.5 < sg < 0.68) else 0,
                                                                              rarm=(1.3, 0.1), rprop=notepad_hand, brows='up' if sg > 0.45 else None), t)
    c = cam_lerp(((0, 7.2, 15), (0, 3.6, 0)), ((0, 7.0, 13.5), (0, 3.8, 0)), sg, (50, 48))
    e = env(INDOOR, sun_col=(0.45, 0.4, 0.35), amb_sky=(0.42, 0.38, 0.34), lights=[((0, 5, 0), (1.2, 0.95, 0.7), 12)], shadow_center=(0, 2, 0), shadow_size=12)
    ov = [(ui.label_tag('"NEW LINGO. YOU WOULDN\'T GET IT."', bg=(255, 255, 255), size=44), 540, 470)] if sg > 0.75 else []
    return dict(items=items, cam=c, env=e, ov=ov)

def s3(t, d, G):
    items = xmas(t, poses=dict(theo=dict(mouth='flat', brows='angry', rarm=(1.2, -0.2), rprop=notepad_hand)))
    c = cam_lerp(((2, 10, 15), (-1, 3.4, 0)), ((1, 9, 12), (-2, 3.6, 0)), t / d, (50, 46))
    ov = [(ui.stamp('THE TASTING', bg=(30, 30, 40), size=90), 540, 470, min(1, (t - d * 0.6) / 0.2))] if t > d * 0.6 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s4(t, d, G):
    sg = t / d
    eat = 0.5 + 0.5 * math.sin(t * 6)
    items = xmas(t, poses=dict(theo=dict(mouth='grin', eyes='happy' if sg > 0.4 else 'open', rarm=(1.6 + 0.5 * eat, -0.2),
                                         rprop=lambda h: [box(M(h, T(0, -0.1, 0.45), S(0.4, 0.4, 0.4)), hexc('e2a74a'))])))
    c = theo_cam(t, d, 5.5, 40)
    k = 0 if sg < 0.3 else (1 if sg < 0.68 else 2)
    lt = t - [0, 0.3, 0.68][k] * d
    label = ['TURKEY', 'ROAST POTATOES', 'GRAVY'][k]
    ov = [(ui.label_tag(label, bg=(255, 255, 255), size=56), 540, 360, 1.0),
          (w_stamp('W', big=(k == 1)), 540, 560, 1.0 if lt > 0.9 else 0.0, 1 + 0.25 * (1 - eout((lt - 0.9) / 0.25)))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s5(t, d, G):
    items = xmas(t, foods=('turkey', 'roast', 'sprouts'), poses=dict(theo=dict(mouth='flat', eyes='wide'), mum=dict(mouth='flat'),
                                                                     dad=dict(mouth='flat', eyes='wide'), sis=dict(mouth='flat', eyes='wide'), nan=dict(mouth='flat', eyes='wide')))
    k = ease(t / d)
    c = dict(eye=(lerp(0, -0.8, k), lerp(8, 7, k), lerp(4, 2.4, k)), target=(-2.4, 3.4, -1.3), fov=lerp(46, 38, k))
    return dict(items=items, cam=c, env=lounge_env(t), vig=0.5)

def s6(t, d, G):
    sg = t / d
    throw = ease((sg - 0.68) / 0.15)
    hold = sg < 0.68
    items = xmas(t, foods=('turkey', 'roast', 'sprouts'), poses=dict(theo=dict(mouth='flat', eyes='open', brows='angry',
                                                                             rarm=(2.0 if hold else lerp(2.0, 0.6, throw), -0.2 if hold else lerp(-0.2, 1.2, throw)),
                                                                             rprop=(lambda h: [ball(M(h, T(0, -0.1, 0.5), S(0.45)), hexc('5aa83e'))]) if hold else None)))
    items += dog(M(T(-5.0, 0, 3.5), Ry(math.pi + 0.3)), t, wag=1.0)
    if not hold:
        sx, sy, sz = lerp(-5.0, -5.0, throw), lerp(4.2, 2.6, throw) + 1.2 * math.sin(math.pi * throw), lerp(0.8, 4.6, throw)
        if throw < 1: items.append(ball(M(T(sx, sy, sz), S(0.45)), hexc('5aa83e')))
    c = cam((-0.5, 7.5, 8.0), (-4.8, 3.4, 1.8), 46)
    ov = [(w_stamp('L'), 540, 470, 1.0, 1 + 0.25 * (1 - eout((t - d * 0.45) / 0.25)))] if sg > 0.45 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s7(t, d, G):
    walk = ease(t / 1.4)
    items = xmas(t, foods=('turkey',), skip=('nan',), poses=dict(theo=dict(mouth='flat', eyes='wide'), mum=dict(mouth='flat', eyes='wide', hyaw=-0.6),
                                                                  dad=dict(mouth='flat', eyes='wide', hyaw=-0.6), sis=dict(mouth='flat', eyes='wide')))
    nx = lerp(9, 3.0, walk)
    nroot = M(T(nx, 0, 1.5), Ry(-math.pi / 2))
    items += character(nroot, NAN, dict(walk=0.7 if walk < 1 else 0, mouth='grin', eyes='happy', larm=(1.2, 0), rarm=(1.2, 0)), t)
    items += pudding(M(nroot, T(0, 3.1, 1.2)), flame=True, t=t)
    c = cam_lerp(((5, 8, 13), (1.5, 4.0, 0.5)), ((4.5, 7.6, 11.5), (1.5, 4.2, 0.5)), t / d, (50, 46))
    e = lounge_env(t); e['lights'] = e['lights'] + [((nx - 1.2, 4.6, 1.5), (0.5, 0.7, 1.4), 8)]
    return dict(items=items, cam=c, env=e)

def s8(t, d, G):
    chew = abs(math.sin(t * 7))
    items = xmas(t, foods=('turkey', 'pudding'), poses=dict(theo=dict(mouth='open' if chew > 0.5 else 'flat', eyes='closed', brows='angry', hroll=0.08 * math.sin(t * 3)),
                                                              mum=dict(mouth='flat', eyes='wide'), dad=dict(mouth='flat', eyes='wide'), nan=dict(mouth='flat', eyes='wide', sweat=True)))
    c = theo_cam(t, d, 4.6, 36)
    secs = min(40, int(t / d * 40))
    ov = [(ui.label_tag(f'CHEWING: {secs}s', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.5)

def s9(t, d, G):
    sg = t / d
    stand = ease(t / 0.4)
    x, z, yaw = SEATS['theo']
    items = xmas(t, foods=('turkey', 'pudding'), skip=('theo',), poses=dict(nan=dict(mouth='grin', eyes='happy', tear=sg > 0.35),
                                                                             mum=dict(mouth='grin'), dad=dict(mouth='grin')))
    items += chair(x, z, yaw)
    items += character(M(T(x, 0, z), Ry(yaw)), THEO, dict(lleg=-1.5 * (1 - stand), rleg=-1.5 * (1 - stand), jump=-0.2 * (1 - stand), mouth='grin',
                                                          larm=(2.8, 0.3), rarm=(2.8, 0.3), eyes='happy'), t)
    c = cam_lerp(((2, 8.5, 9.5), (-3.5, 4.0, 0)), ((1.5, 8.2, 8.5), (-3.5, 4.2, 0)), sg, (50, 48))
    ov = [(w_stamp('W'), 540, 470, 1.0, 1 + 0.25 * (1 - eout(t / 0.25)))] if sg < 0.4 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    x, z, yaw = SEATS['theo']
    items = xmas(t, foods=('turkey', 'pudding'), poses=dict(theo=dict(mouth='flat', hyaw=1.0, eyes='open', look=(1, 0)),
                                                             nan=dict(mouth='grin', eyes='happy'), mum=dict(mouth='sad', eyes='tired'), dad=dict(mouth='sad', eyes='tired')))
    items += dog(M(T(-4.2, 0, 2.6), Ry(-2.4)), t, wag=1.0)
    c = theo_cam(t, d, 6.0, 42)
    ov = [(w_stamp('L'), 540, 470, 1.0 if t > 0.2 else 0, 1 + 0.25 * (1 - eout((t - 0.2) / 0.25)))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] My little cousin Theo has started rating food. [up] Good food is a W chew. [flat] Bad food is an L nibble.", fn=s1,
         sfx=lambda d, v: [(0, 'whoosh', 0.5), (0.3 * d, 'ding', 0.5), (0.62 * d, 'buzz', 0.5)]),
    dict(say="[n] At a restaurant, the waiter asked how his food was. [up] Theo goes, W chews. [q] The waiter goes, sorry? [flat] Theo goes, it's new lingo. You wouldn't get it.",
         fn=s2, music=0.6),
    dict(say="[n] Christmas Day. Theo puts on a tie, sits at the head of the table, [drama] and the tasting begins.", fn=s3,
         sfx=lambda d, v: [(d * 0.6, 'boom', 0.6)]),
    dict(say="[n] Turkey. | [up] W chew. [n] Roast potatoes. | [hype] Massive W chew! [n] Gravy. [up] He drinks it. W chew.", fn=s4,
         sfx=lambda d, v: [(0.3 * d - 0.6, 'ding', 0.5), (0.68 * d - 0.6, 'ding', 0.6), (d - 0.6, 'ding', 0.5)]),
    dict(say="[n] Then Mum brings out the sprouts. [drama] The whole table goes quiet.", fn=s5, music=0.0, sfx=[(0.4, 'boom', 0.7)]),
    dict(say="[n] Theo picks one up. Looks at it. Smells it. | [flat] L nibble. [fast] The sprout goes straight to the dog.", fn=s6,
         music=0.4, sfx=lambda d, v: [(d * 0.45, 'buzz', 0.6), (d * 0.68, 'whoosh', 0.6), (d * 0.85, 'pop', 0.6)]),
    dict(say="[n] Then Nan brings out her Christmas pudding. [whisper] Everyone looks at Theo. [n] Because nobody, and I mean nobody, has ever liked Nan's pudding.",
         fn=s7, music=0.3, sfx=[(0.2, 'riser', 0.4)]),
    dict(say="[n] Theo takes one bite. | [drama] He chews for forty seconds.", fn=s8, music=0.0, pad=0.8),
    dict(say="[n] He stands up. [hype] W chew! [n] Nan cries. [up] The whole family cheers. [flat] Theo has never lied before.", fn=s9,
         music=1.2, sfx=[(0.1, 'ding', 0.6), (0.3, 'cheer', 0.7)]),
    dict(say="[whisper] It was an L nibble. [n] Comment your Christmas W chews and L nibbles.", fn=s10, pad=1.3, music=0.8,
         sfx=[(0.15, 'scratch', 0.6)]),
]
