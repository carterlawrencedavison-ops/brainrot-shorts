"""Short 9 — One Day Little Viking (the greatest battle: the Boxing Day sales)."""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui
from PIL import ImageDraw

OUTFILE = 'Short 9 - One Day Little Viking.mp4'
HOOK = 'ONE DAY, LITTLE VIKING...'
HOOK_BG = (40, 90, 150)
MUSIC = 'lofi'; BPM = 72; MUSIC_GAIN = 0.18
EXPRESSIVE = True; SEED = 90
CAP_FIX = {}
HIGHLIGHT = ['viking', 'viking.', 'viking,', 'beard!', 'beard,', 'list.', 'sales.', 'fryer!', 'fryers!', 'chips', 'shout', 'all.', 'seven.', 'shouting.']

def vk(st, helmet=True):
    s = dict(st)
    if helmet: s['head_extra'] = viking_helmet
    return s

DADV = vk(dict(skin=SKIN, shirt=hexc('7a5a3a'), sleeve=hexc('5b3d29'), pants=hexc('4a3a2a'), shoes=hexc('3a2a1a'), beard=hexc('c9772a'),
               scale=1.2, seed=1))
KID = vk(dict(skin=SKIN, shirt=hexc('3a6ea5'), sleeve=hexc('3a6ea5'), pants=hexc('4a3a2a'), shoes=hexc('3a2a1a'), hair=(hexc('e8c34a'), 'flat'),
              scale=0.7, seed=2))
BJORN = vk(dict(skin=SKIN, shirt=hexc('3a6ea5'), sleeve=hexc('5b3d29'), pants=hexc('4a3a2a'), shoes=hexc('3a2a1a'), hair=(hexc('e8c34a'), 'flat'),
                beard=hexc('e8c34a'), scale=1.08, seed=3))

DAWN = dict(sky_top=(0.35, 0.45, 0.75), sky_bot=(1.0, 0.75, 0.55), sun_dir=(-0.8, -0.4, -0.4), sun_col=(1.1, 0.85, 0.65),
            amb_sky=(0.5, 0.48, 0.58), amb_gnd=(0.3, 0.25, 0.22), fog=(0.95, 0.8, 0.7), fog_d=0.005)
NIGHTV = dict(sky_top=(0.02, 0.03, 0.1), sky_bot=(0.1, 0.1, 0.22), sun_dir=(-0.4, -1, -0.3), sun_col=(0.25, 0.3, 0.5),
              amb_sky=(0.18, 0.18, 0.3), amb_gnd=(0.1, 0.08, 0.08), fog=(0.06, 0.06, 0.14), fog_d=0.01)
MALL = env(INDOOR, sun_dir=(-0.2, -1, -0.3), sun_col=(0.75, 0.75, 0.78), amb_sky=(0.62, 0.62, 0.65), amb_gnd=(0.45, 0.42, 0.4),
           fog=(0.85, 0.85, 0.88), fog_d=0.004, shadow_center=(0, 0, 0), shadow_size=30)

def village(t, fire=False):
    items = [box(M(T(0, -0.5, 10), S(200, 1, 60)), hexc('8a9a7a'), 0, 0)] + sea(t, -0.3) + fjord(-110)
    items += longship(M(T(-12, 0.2, -14), Ry(0.4), Rz(0.04 * math.sin(t * 1.2))), t)
    items += viking_hut(14, 4, -0.4) + viking_hut(-24, 10, 0.5)
    items += [box(M(T(-3, 0.5, -6.5), S(10, 1, 3)), hexc('7a5a3a'))]  # jetty
    if fire: items += campfire(t, 0, 4)
    return items

def s1(t, d, G):
    items = village(t)
    items += character(M(T(1.8, 0, 2), Ry(-0.4)), DADV, dict(mouth='smile', hpitch=0.25, larm=(0.2, 0), rarm=(0.4, 0.3)), t)
    items += character(M(T(-1.4, 0, 2.6), Ry(0.6)), KID, dict(mouth='grin', hpitch=-0.35, talk=0.6 if t > d * 0.45 else 0,
                                                            eyes='happy' if t > d * 0.75 else 'open', look=(0, 1)), t)
    c = cam_lerp(((-3, 4, 15), (0, 4, -4)), ((-2.5, 3.6, 11.5), (0, 3.6, 0)), t / d, (50, 44))
    return dict(items=items, cam=c, env=env(DAWN, shadow_center=(0, 0, 2), shadow_size=16))

def oar(hand):
    return [box(M(hand, T(0, -0.2, 0.4), Rx(1.0), S(0.18, 4.5, 0.18)), hexc('8a6a4a')), box(M(hand, T(0, -0.2, 0.4), Rx(1.0), T(0, -2.3, 0), S(0.5, 1.2, 0.1)), hexc('8a6a4a'))]

def s2(t, d, G):
    sg = t / d
    k = 0 if sg < 0.38 else (1 if sg < 0.6 else 2)
    lt = t - [0, 0.38, 0.6][k] * d
    items = village(t)
    e = env(DAWN, shadow_center=(0, 0, 0), shadow_size=18)
    if k == 0:
        ship = M(T(-2, 0.2, -4), Ry(math.pi / 2), Rz(0.03 * math.sin(t * 1.5)))
        items = sea(t, -0.3) + fjord(-110) + longship(ship, t)
        row = math.sin(t * 5) * 0.4
        items += character(M(ship, T(0, 2.1, 0), Ry(-math.pi / 2)), KID, dict(lleg=-1.5, rleg=-1.5, jump=-0.4, larm=(1.0 + row, 0), rarm=(1.0 + row, 0), rprop=oar,
                                                                           mouth='open', brows='angry'), t)
        items += character(M(ship, T(0, 2.1, 4), Ry(-math.pi / 2)), DADV, dict(larm=(0.4, 0.8), rarm=(0.4, 0.8), mouth='grin'), t)
        c = cam((6, 7, 14), (-1, 3, -4), 46)
    elif k == 1:
        items += character(M(T(0, 0, -4.8), Ry(math.pi)), KID, dict(larm=(2.7, 0.4), rarm=(2.7, 0.4), mouth='open', brows='angry', talk=1.0,
                                                                  jump=0.2 * abs(math.sin(t * 8))), t)
        items += character(M(T(3, 0, -3.5), Ry(math.pi + 0.4)), DADV, dict(larm=(2.7, 0.4), rarm=(2.7, 0.4), mouth='open', talk=1.0), t)
        c = cam((2.5, 3.5, 6), (0.5, 3.2, -8), 48)
    else:
        fall = ease((lt - 0.8) / 0.5)
        root = M(T(0, 0, 2), Ry(0.2))
        items += character(root, dict(KID, beard=None), dict(mouth='flat' if fall > 0.5 else 'grin', eyes='open'), t)
        # stick-on beard falling off
        by = lerp(2.75, 0.1, fall)
        items += [box(M(root, T(0, by, 0.52 + 0.3 * fall), Rx(-1.4 * fall), S(0.6, 0.4, 0.1)), hexc('c9772a'), 0, 0.06)]
        c = cam((1.4, 3.4, 9.5), (0, 2.4, 2), 40)
    labels = ['ROWING', 'SHOUTING AT THE SEA', 'GROWING A BEARD']
    ov = [(ui.label_tag(labels[k], bg=(255, 255, 255), size=56), 540, 470, 1.0, 1 + 0.2 * (1 - eout(lt / 0.2)))]
    return dict(items=items, cam=c, env=e, ov=ov)

def s3(t, d, G):
    items = village(t, fire=True) + snow(t, (0, 0, 0), 60, 20)
    whisper = t > d * 0.45
    items += character(M(T(2.1, 0, 2.2), Ry(-0.5)), DADV, dict(lleg=-1.5, rleg=-1.5, jump=-1.2, mouth='smile', talk=0.4 if whisper else 0, larm=(0.9, 0), rarm=(0.9, 0)), t)
    items += character(M(T(-2.0, 0, 2.0), Ry(0.5)), KID, dict(lleg=-1.5, rleg=-1.5, jump=-1.25, mouth='open' if whisper else 'smile', eyes='wide' if whisper else 'open'), t)
    c = cam_lerp(((0, 5.5, 17), (0, 2.6, 3)), ((0, 5.0, 15), (0, 2.7, 3)), t / d, (52, 50))
    e = env(NIGHTV, lights=[((0, 2, 4), (1.6, 0.8, 0.3), 14)], shadow_center=(0, 0, 4), shadow_size=12)
    return dict(items=items, cam=c, env=e, vig=0.55)

def s4(t, d, G):
    items = village(t)
    sg = t / d
    k = 0 if sg < 0.45 else (1 if sg < 0.62 else 2)
    lt = t - [0, 0.45, 0.62][k] * d
    grow = ease(t / (d * 0.42))
    st = dict(BJORN); st['scale'] = lerp(0.7, 1.08, grow)
    if k == 0: st['beard'] = None
    shout = k == 2
    items += character(M(T(0, 0, 1), Ry(0.2)), st, dict(mouth='open' if shout else 'grin', talk=1.0 if shout else 0, brows='angry' if shout else None,
                                                     larm=(2.7, 0.4) if shout else (0.3, 0), rarm=(2.7, 0.4) if shout else (0.3, 0)), t)
    c = cam_lerp(((2, 5, 13), (0, 4, 1)), ((1.5, 5.2, 11), (0, 4.4, 1)), t / d, (46, 44))
    ov = [(ui.label_tag(['10 YEARS LATER', 'BEARD: UNLOCKED', 'SHOUTING: MAXED'][k], bg=(255, 255, 255), size=56), 540, 470, 1.0, 1 + 0.2 * (1 - eout(lt / 0.2)))]
    return dict(items=items, cam=c, env=env(DAWN, shadow_center=(0, 0, 1), shadow_size=14), ov=ov, shake=0.05 if shout else 0)

def list_card():
    w, h = 700, 560
    img = ui.rounded(w, h, 18, (250, 244, 225, 255), (120, 90, 50, 255), 6)
    d = ImageDraw.Draw(img)
    d.text((50, 40), 'SHOPPING LIST', font=ui.font(60, 1), fill=(60, 40, 20))
    for i, line in enumerate(['1. AIR FRYER', '(the big one)', '2. come home alive']):
        d.text((50, 160 + i * 110), line, font=ui.font(56 if i != 1 else 42, 2), fill=(40, 30, 20))
    return ui.drop_shadow(img.rotate(-3, expand=True))

_LC = None
def s5(t, d, G):
    global _LC
    if _LC is None: _LC = list_card()
    items = village(t)
    k = min(2, int(3 * t / d))
    props = [shield_hand, axe_hand, lambda h: [box(M(h, T(0, -0.1, 0.5), S(0.9, 1.2, 0.05)), hexc('faf4e1'), 0.2, 0)]]
    items += character(M(T(2, 0, 1), Ry(-0.8)), DADV, dict(mouth='flat', rarm=(1.3, 0), rprop=props[k]), t)
    items += character(M(T(-1.5, 0, 2), Ry(0.8)), BJORN, dict(mouth='flat' if k == 2 else 'grin', eyes='wide' if k == 2 else 'open',
                                                             lprop=shield_hand if k >= 1 else None, larm=(0.6, 0) if k >= 1 else None,
                                                             rprop=axe_hand if k >= 2 else None, rarm=(0.6, 0) if k >= 2 else None), t)
    c = cam((0.5, 5.2, 12.5), (0.2, 4.2, 1.5), 44)
    ov = [(_LC, 540, 700, min(1, (t - d * 0.66) / 0.25), 0.9)] if k == 2 else []
    return dict(items=items, cam=c, env=env(DAWN, shadow_center=(0, 0, 1), shadow_size=14), ov=ov)

def shopper_style(rng, i):
    shirts = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b', 'eeeeee', '444a55']
    hairs = [None, ('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('222222', 'bun')]
    h = rng.choice(hairs)
    return dict(shirt=hexc(rng.choice(shirts)), skin=rng.choice([YELLOW, SKIN, SKIN2, SKIN3]), hair=(hexc(h[0]), h[1]) if h else None,
                hat=('beanie', hexc(rng.choice(['d42a2a', '2e6fb5', '222222']))) if rng.random() < 0.3 else None, seed=i)

def s6(t, d, G):
    items = mall_front(t) + snow(t, (0, 0, 0), 80, 30)
    rng = random.Random(5)
    for i in range(26):
        x = rng.uniform(-14, 14); z = rng.uniform(-6, 6)
        items += character(M(T(x, 0, z), Ry(math.pi + rng.uniform(-0.3, 0.3))), shopper_style(rng, i),
                           dict(mouth='flat', jump=0.1 * abs(math.sin(t * 3 + i)), hroll=0.1 * math.sin(t * 2 + i)), t + i)
    items += character(M(T(0, 0, 9), Ry(math.pi)), BJORN, dict(lprop=shield_hand, larm=(0.6, 0), rprop=axe_hand, rarm=(0.6, 0), mouth='flat', brows='angry'), t)
    c = cam_lerp(((4, 7, 24), (0, 5, -4)), ((3, 6.5, 21), (0, 5.2, -4)), t / d, (50, 48))
    e = env(DAWN, sky_top=(0.08, 0.1, 0.25), sky_bot=(0.45, 0.35, 0.45), sun_col=(0.5, 0.45, 0.5), amb_sky=(0.35, 0.33, 0.42),
            lights=[((0, 8, -8), (1.2, 1.1, 0.9), 26)], shadow_center=(0, 0, 0), shadow_size=24)
    ov = [(ui.stamp('BOXING DAY  6:00 AM', bg=(200, 30, 40), size=80), 540, 640, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=e, ov=ov)

def rush(t, n=30, freeze=0.0, seed=7, part=None):
    rng = random.Random(seed)
    items = []
    for i in range(n):
        x0 = rng.uniform(-24, 24); z0 = rng.uniform(-4, 14); sp = rng.uniform(4, 8) * (1 - freeze); ang = rng.uniform(-math.pi, math.pi)
        tt = t * sp
        x = x0 + math.sin(ang) * (tt % 20) - math.sin(ang) * 10; z = z0 + math.cos(ang) * (tt % 14) * 0.5
        pose = dict(walk=1.0 * (1 - freeze), phase=t * 14 + i, mouth='open' if freeze < 0.5 else 'shock', eyes='wide' if freeze > 0.5 else 'open',
                    lean=0.3 * (1 - freeze), larm=(2.0, 0.3) if (i % 4 == 0 and freeze < 0.5) else None, rarm=(2.0, 0.3) if (i % 4 == 0 and freeze < 0.5) else None)
        if i % 5 == 1: pose['rprop'] = lambda h: [box(M(h, T(0, -0.3, 0.5), S(2.0, 1.3, 0.3)), (0.08, 0.08, 0.1))]
        if i % 5 == 2: pose['rprop'] = lambda h: [box(M(h, T(0, -0.3, 0.6), S(1.6, 1.0, 1.2)), WHITE, 0, 0.4)]
        if part is not None and not part(x, z): continue
        items += character(M(T(x, 0, z), Ry(ang)), shopper_style(rng, i), pose, t + i)
    return items

def s7(t, d, G):
    items = mall_inside(t) + rush(t, 34)
    c = cam_lerp(((0, 14, 30), (0, 3, 0)), ((0, 12, 26), (0, 3, 0)), t / d, (52, 50))
    return dict(items=items, cam=c, env=MALL, shake=0.08)

def s8(t, d, G):
    shout = t > d * 0.45
    fr = ease((t - d * 0.45) / 0.3)
    items = mall_inside(t) + rush(t if not shout else d * 0.45, 30, freeze=fr)
    root = M(T(0, 0, 18), Ry(0))
    items += character(root, BJORN, dict(lprop=shield_hand, larm=(lerp(0.6, 1.8, fr), 0.1), rprop=axe_hand, rarm=(lerp(0.6, 2.7, fr), 0.3),
                                         mouth='open' if shout else 'flat', talk=1.0 if shout else 0, brows='angry'), t)
    if not shout:
        k = ease(t / (d * 0.45))
        c = dict(eye=(lerp(3.5, 2.5, k), 6.0, lerp(29, 27, k)), target=(0, 4.8, 18), fov=lerp(40, 34, k))
    else:
        c = dict(eye=(0, 7.0, 29), target=(0, 4.2, 10), fov=lerp(40, 54, fr))
    return dict(items=items, cam=c, env=MALL, shake=0.15 * fr if shout else 0, flash=0.4 * max(0, 1 - abs(t - d * 0.45) / 0.1))

def s9(t, d, G):
    items = mall_inside(t) + rush(d * 0.0, 30, freeze=1.0, part=lambda x, z: abs(x) > 3)
    k = ease(t / (d * 0.7))
    z = lerp(18, -5.5, k)
    grab = t > d * 0.72
    items += character(M(T(0, 0, z), Ry(math.pi)), BJORN, dict(walk=0.8 if not grab else 0, phase=t * 5, lprop=shield_hand, larm=(0.6, 0),
                                                              rarm=(2.7, 0.2) if grab else (0.6, 0), rprop=airfryer_hand if grab else axe_hand,
                                                              mouth='grin' if grab else 'flat', brows='angry'), t)
    if not grab:
        items += air_fryer(M(T(0, 5.8, -8), S(1.0)))
    c = cam((5, 7, z + 13), (0, 4, z - 3), 48)
    return dict(items=items, cam=c, env=MALL, ov=[(ui.stamp('LAST ONE', bg=(240, 180, 20), fg=(20, 20, 20), size=90), 540, 470)] if grab else [],
                flash=0.3 if grab and t < d * 0.75 else 0)

def s10(t, d, G):
    items = village(t, fire=True) + snow(t, (0, 0, 0), 60, 20)
    items += air_fryer(M(T(0.2, 0.95, 1.4), Ry(0.4)))
    items += character(M(T(2.2, 0, 2.0), Ry(-0.5)), DADV, dict(mouth='smile' if t > d * 0.6 else 'flat', eyes='happy' if t > d * 0.6 else 'open',
                                                             tear=t > d * 0.6, talk=0.4 if t > d * 0.6 else 0, hpitch=0.15), t)
    items += character(M(T(-2.1, 0, 2.0), Ry(0.5)), BJORN, dict(mouth='grin', tear=t > d * 0.7, eyes='happy' if t > d * 0.7 else 'open'), t)
    c = cam_lerp(((0, 6.0, 17), (0, 4.0, 2.5)), ((0, 5.6, 15), (0, 4.3, 2.5)), t / d, (50, 46))
    e = env(NIGHTV, lights=[((0, 2, 4), (1.6, 0.8, 0.3), 14), ((0.2, 2.5, 5.5), (0.3, 0.7, 1.2), 6)], shadow_center=(0, 0, 4), shadow_size=12)
    return dict(items=items, cam=c, env=e, vig=0.5)

def s11(t, d, G):
    items = village(t, fire=True) + snow(t, (0, 0, 0), 60, 20)
    items += air_fryer(M(T(0.2, 0.95, 1.4), Ry(0.4)))
    chip = lambda h: [box(M(h, T(0.1 * i, -0.1, 0.5), Rz(0.2 * i), S(0.15, 0.6, 0.15)), hexc('f2c94c')) for i in range(3)]
    for k_, (x, yaw, st) in enumerate(((2.2, -0.5, DADV), (-2.1, 0.5, BJORN))):
        items += character(M(T(x, 0, 2.0), Ry(yaw)), st, dict(lleg=-1.5, rleg=-1.5, jump=-1.2, mouth='grin', eyes='happy',
                                                            rarm=(1.8 + 0.4 * math.sin(t * 3 + k_), -0.2), rprop=chip), t)
    c = cam_lerp(((0, 5.8, 17), (0, 2.8, 2.5)), ((0, 5.4, 15), (0, 3, 2.5)), t / d, (52, 50))
    e = env(NIGHTV, lights=[((0, 2, 4), (1.6, 0.8, 0.3), 14)], shadow_center=(0, 0, 4), shadow_size=12)
    ov = [(ui.stamp('CHIPS TONIGHT', bg=(240, 180, 20), fg=(20, 20, 20), size=90), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=e, ov=ov)

SHOTS = [
    dict(say="[drama] In a little village up north, | [n] a little Viking named Bjorn looked up at his dad, [up] and said, one day, I'll be a great Viking. Just like you.",
         fn=s1, music=0.8, sfx=[(0, 'whoosh', 0.4)]),
    dict(say="[n] So his dad trained him. [up] Rowing. [n] Shouting at the sea. [fast] Growing a beard, which didn't work, because he was seven.", fn=s2,
         sfx=lambda d, v: [(k * d / 3, 'pop', 0.5) for k in range(3)] + [(2 * d / 3 + 1.1, 'thud', 0.5)]),
    dict(say="[n] Every night, by the fire, his dad told him the same thing. [whisper] One day, little Viking, | [drama] you'll face the greatest battle of all.",
         fn=s3, music=0.6, sfx=lambda d, v: [(d - 1.6, 'boom', 0.6)]),
    dict(say="[n] Bjorn trained for years. [up] He got taller. [hype] He got a beard! [n] And he got really, really good at shouting.", fn=s4,
         sfx=lambda d, v: [(k * d / 3, 'pop', 0.5) for k in range(3)]),
    dict(say="[drama] Then, the day came. | [n] His dad handed him a shield. An axe. [flat] And a shopping list.", fn=s5,
         sfx=lambda d, v: [(d / 3, 'snap', 0.5), (2 * d / 3, 'snap', 0.5), (d - 1.0, 'scratch', 0.6)]),
    dict(say="[drama] The Boxing Day sales.", fn=s6, pre=0.3, pad=1.3, music=0.0, sfx=[(0, 'boom', 0.9), (0.2, 'riser', 0.5)]),
    dict(say="[n] The doors open. [hype] Five hundred people charge in! [fast] Someone's grabbing a telly, someone's fighting over a duvet, and a man in a fleece is screaming about air fryers!",
         fn=s7, music=1.4, sfx=[(0, 'door', 0.6), (0.3, 'cheer', 0.9), (2.0, 'cheer', 0.8), (3.8, 'cheer', 0.7)]),
    dict(say="[n] But Bjorn doesn't panic. [drama] He raises his shield, [hype] and lets out the loudest Viking shout this shopping centre has ever heard!",
         fn=s8, music=0.3, sfx=lambda d, v: [(d * 0.45, 'boom', 1.0), (d * 0.45, 'cheer', 0.5)]),
    dict(say="[n] Everyone stops. [up] Bjorn walks straight through the crowd, [hype] and grabs the last air fryer!", fn=s9, music=1.0,
         sfx=lambda d, v: [(d * 0.72, 'cash', 0.8), (d * 0.72, 'ding', 0.5)]),
    dict(say="[n] He brings it home. His dad looks at the box, looks at his son, [whisper] and says, | [sad] you did it, little Viking.", fn=s10, music=0.7),
    dict(say="[punch] Anyway, they're having chips tonight. [n] Comment if you'd survive the Boxing Day sales.", fn=s11, pad=1.2, music=1.1,
         sfx=[(0, 'pop', 0.6)]),
]
