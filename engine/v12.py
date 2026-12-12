"""Short 12 — FOBI: fear of being included (every excuse gets a solution)."""
import math, random
from common import *
from lib2 import *
from lib4 import *
import ui
from v3 import dog
from v8 import house_front
from v9 import shopper_style

OUTFILE = 'Short 12 - Fear Of Being Included.mp4'
HOOK = 'FEAR OF BEING INCLUDED IS REAL'
HOOK_BG = (90, 60, 160)
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.17
EXPRESSIVE = True; SEED = 120
CAP_FIX = {}
HIGHLIGHT = ['included.', 'opposite.', 'coming!', 'dog!', 'dog.', 'garden!', 'home.', 'again.', 'pyjama', 'party.', 'broken.']

JORDAN = dict(skin=SKIN, shirt=hexc('7d8590'), sleeve=hexc('7d8590'), pants=hexc('3a3f4a'), shoes=WHITE, hat=('beanie', hexc('3a3f4a')),
              headphones=hexc('1c1c1c'), seed=1)
MARCUS = dict(skin=SKIN3, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), stripe=WHITE, pants=hexc('2b2f3a'), hat=('santa', hexc('d42a2a')), seed=2)

SITP = dict(lleg=-1.5, rleg=-1.5, jump=-0.15)

def flat_room(t, dark=False, party_glow=0.0):
    items = room(floor=hexc('8a7a6a'), wall=hexc('c9c2d6'), wall2=hexc('b9b2c6'), w=24, d=20, h=12)
    items += couch(0, 1, hexc('5a6b8c'))
    items += [box(M(T(0, 0.04, 5), S(10, 0.06, 6)), hexc('6b5b8a'), 0, 0)]
    # window on back wall, flashing when the party is outside
    cols = [(1, .2, .6), (.2, .8, 1), (.9, .3, 1), (1, .8, .2)]
    wc = cols[int(t * 4) % 4] if party_glow > 0 else ((0.05, 0.06, 0.15) if dark else (0.55, 0.65, 0.8))
    items += [box(M(T(6.5, 6.5, -9.7), S(6, 4.5, 0.2)), wc, 0.9 if party_glow else 0.5, 0.02),
              box(M(T(6.5, 6.5, -9.6), S(6.4, 0.3, 0.3)), WHITE), box(M(T(6.5, 6.5, -9.6), S(0.3, 4.9, 0.3)), WHITE)]
    items += lamp(-9, -6, on=not dark)
    items += [box(M(T(-6.5, 7, -9.7), S(3, 3.6, 0.1)), hexc('2a2a52'), 0.1, 0.02)]
    return items

def room_env(dark=False, party=0.0, t=0.0):
    L = [] if dark else [((-9, 6.5, -6), (1.0, 0.8, 0.5), 14)]
    if party:
        L += [((6.5, 6, -8), tuple(c * 1.2 for c in [(1, .2, .6), (.2, .8, 1), (.9, .3, 1), (1, .8, .2)][int(t * 4) % 4]), 14)]
    e = env(INDOOR, sun_dir=(0.3, -1, -0.5), lights=L, shadow_center=(0, 2, 0), shadow_size=16)
    if dark:
        e.update(sun_col=(0.22, 0.24, 0.4), amb_sky=(0.2, 0.2, 0.32), amb_gnd=(0.08, 0.08, 0.1))
    else:
        e.update(sun_col=(0.55, 0.52, 0.58), amb_sky=(0.5, 0.48, 0.55), amb_gnd=(0.3, 0.26, 0.22))
    return e

def blanket(root):
    return [box(M(root, T(0, 2.3, 0.6), S(2.6, 2.4, 2.6)), hexc('c98b5a'), 0, 0.5)]

def jordan_couch(t, extra=None, phone=True, blanket_on=True):
    root = M(T(-0.5, 0, 1.4))
    p = dict(SITP, mouth='flat', eyes='open')
    if phone:
        p.update(rarm=(1.3, -0.2), larm=(0.3, 0), hpitch=0.3, rprop=phone_prop((0.9, 0.95, 1.0)))
    p.update(extra or {})
    items = character(root, JORDAN, p, t)
    if blanket_on: items += blanket(root)
    return items

CHAT = [('l', 'Christmas party at mine!'), ('l', 'SATURDAY'), ('l', "you're coming"),
        ('r', "can't, my car's broken"), ('l', "I'll pick you up"),
        ('r', "I've got nothing to wear"), ('l', "it's a PYJAMA party"),
        ('r', 'I have to look after my dog'), ('l', 'BRING THE DOG')]

def chat_img(n):
    msgs = CHAT[max(0, n - 5):n]
    return ui.phone_chat('Marcus', '¶'.join(f'{s}§{m}' for s, m in msgs))

def s1(t, d, G):
    items = flat_room(t) + jordan_couch(t, dict(rarm=(1.6 + 0.2 * math.sin(t), -0.2), hpitch=0.0,
                                                rprop=lambda h: [cyl(M(h, T(0, -0.1, 0.5), S(0.7, 0.9, 0.7)), hexc('e8e0d0')), cyl(M(h, T(0, 0.33, 0.5), S(0.6, 0.05, 0.6)), hexc('8a5a3a'))]))
    c = cam_lerp(((1.5, 6.0, 13), (-0.5, 3.8, 1.4)), ((1.0, 5.6, 11), (-0.5, 4.0, 1.4)), t / d, (46, 42))
    ov = [(ui.stamp('F.O.B.I.', bg=(90, 60, 160), size=110), 540, 600, min(1, t / 0.2))] if t < d * 0.55 else []
    return dict(items=items, cam=c, env=room_env(), ov=ov)

def chat_shot(n0, n1, face):
    def f(t, d, G):
        n = n0 + int((n1 - n0) * min(1, t / (d * 0.85)) + 0.999) if n1 > n0 else n0
        n = max(n0 + 1, min(n1, n)) if n1 > n0 else n0
        items = flat_room(t) + jordan_couch(t, face(t, d))
        k = ease(t / d)
        c = dict(eye=(lerp(2.4, 2.0, k), 5.0, lerp(9.0, 8.0, k)), target=(-0.5, 6.4, 1.4), fov=46)
        return dict(items=items, cam=c, env=room_env(), ov=[(chat_img(n), 540, 560, 1.0, 0.9)], cap_y=1660)
    return f

s2 = chat_shot(0, 3, lambda t, d: dict(mouth='flat', eyes='wide' if t > d * 0.5 else 'open'))
s3 = chat_shot(3, 5, lambda t, d: dict(mouth='flat', brows='angry' if t > d * 0.6 else None))
s4 = chat_shot(5, 7, lambda t, d: dict(mouth='shock' if t > d * 0.6 else 'flat', eyes='wide' if t > d * 0.6 else 'open'))
s5 = chat_shot(7, 9, lambda t, d: dict(mouth='shock' if t > d * 0.5 else 'flat', eyes='wide', sweat=t > d * 0.5))

def s6(t, d, G):
    lie = ease((t - 0.6) / 0.6)
    items = flat_room(t, dark=True)
    root = M(T(1.5, 0.55 * lie, 5.2), Rx(math.pi / 2 * lie), T(0, -0.5 * lie, 0))
    items += character(root, JORDAN, dict(mouth='flat', eyes='closed' if lie > 0.5 else 'open', larm=(0.0, 0.1), rarm=(0.0, 0.1)), t)
    c = cam_lerp(((9, 9, 5), (1.5, 0.8, 7.5)), ((8, 8, 5.5), (1.5, 0.6, 7.5)), t / d, (48, 46))
    return dict(items=items, cam=c, env=room_env(dark=True), vig=0.6)

def party_outside(t, n=26, seed=3):
    items = house_front(t)
    rng = random.Random(seed)
    for i in range(n):
        x = rng.uniform(-9, 9); z = rng.uniform(4, 12)
        st = shopper_style(rng, i)
        if rng.random() < 0.4: st['hat'] = ('santa', hexc('d42a2a'))
        ph = rng.uniform(0, 6)
        items += character(M(T(x, 0, z), Ry(rng.uniform(-0.8, 0.8) + math.pi)), st,
                           dict(jump=0.5 * abs(math.sin(t * 6 + ph)), larm=(2.6, 0.3) if i % 3 == 0 else (0.4 + abs(math.sin(t * 6 + ph)), 0.2),
                                rarm=(2.6, 0.3) if i % 3 == 0 else (0.4 + abs(math.sin(t * 6 + ph + 1)), 0.2), mouth='grin'), t + ph)
    # DJ booth + bouncy castle
    items += [box(M(T(6.5, 1.5, 2.5), S(4, 3, 2)), hexc('1e1e24')), box(M(T(6.5, 3.1, 2.5), S(3.6, 0.2, 1.6)), (0.2, 0.9, 1.0), 0.9)]
    items += character(M(T(6.5, 0, 1.0)), MARCUS, dict(larm=(1.2 + 0.3 * math.sin(t * 8), 0), rarm=(2.7, 0.3), mouth='grin', headphones=None), t)
    items += [box(M(T(-9, 1.8, 3.5), Ry(0.3), S(6, 3.6, 5)), hexc('2e86c1'), 0.1, 0.8), box(M(T(-9, 4.2, 3.5), Ry(0.3), S(6.4, 1.2, 5.4)), hexc('e64c4c'), 0.1, 0.6)]
    return items

def party_env(t):
    cols = [(1, .2, .6), (.2, .8, 1), (.9, .3, 1), (1, .8, .2)]
    L = [((math.sin(t * 2 + i) * 6, 7, 7 + math.cos(t * 1.5 + i) * 3), tuple(c * 1.6 for c in cols[(int(t * 4) + i) % 4]), 16) for i in range(3)]
    L.append(((0, 3.5, 0.5), (1.3, 1.0, 0.6), 12))
    return env(NIGHT, lights=L, shadow_center=(0, 0, 6), shadow_size=18)

def s7(t, d, G):
    sg = t / d
    if sg < 0.45:
        items = flat_room(t, dark=True, party_glow=1.0)
        lroot = M(T(1.5, 0.55, 5.2), Rx(math.pi / 2), T(0, -0.5, 0))
        items += character(lroot, JORDAN, dict(mouth='shock', eyes='wide', hyaw=0.6, larm=(0.0, 0.1), rarm=(0.0, 0.1)), t)
        c = cam((9, 8, 5.5), (1.5, 0.8, 7.5), 48)
        return dict(items=items, cam=c, env=room_env(dark=True, party=1.0, t=t), vig=0.55)
    items = party_outside(t)
    k = ease((sg - 0.45) / 0.55)
    c = dict(eye=(lerp(2, 4, k), lerp(9, 11, k), lerp(26, 30, k)), target=(0, 3, 4), fov=50)
    return dict(items=items, cam=c, env=party_env(t), shake=0.03 * abs(math.sin(t * 6.4)))

def s8(t, d, G):
    items = party_outside(t)
    dx = lerp(4, 0.8, ease(t / d))
    items += dog(M(T(dx, 0, 3.0), Ry(-2.6)), t, wag=1.0)
    c = cam_lerp(((-2, 13, 26), (0, 2, 3)), ((-1, 12, 23), (0, 2, 3)), t / d, (50, 48))
    sg = t / d
    labels = ['40 PEOPLE', 'A DJ', 'A BOUNCY CASTLE', 'THE CONGA', '...A DOG']
    k = min(4, int(sg * 5.2))
    ov = [(ui.label_tag(labels[k], bg=(255, 255, 255), size=60), 540, 470)]
    return dict(items=items, cam=c, env=party_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    items = party_outside(t, n=18)
    open_ = 0.15 < sg < 0.85
    if open_:
        items += character(M(T(0, 0, -0.3)), JORDAN, dict(mouth='flat' if sg < 0.45 else 'smile', rarm=(2.6 + 0.3 * math.sin(t * 9), -0.3) if 0.35 < sg < 0.6 else (0.2, 0),
                                                          talk=0.5 if 0.55 < sg < 0.72 else 0), t)
    else:
        items += [box(M(T(0, 1.3, -0.9), S(1.8, 2.6, 0.12)), hexc('5a3a20'))]
    items += dog(M(T(1.5, 0, 2.0), Ry(math.pi)), t, wag=1.0)
    c = cam((0.8, 5.6, 3.6), (0, 4.4, -0.3), 52)
    return dict(items=items, cam=c, env=party_env(t), shake=0.04 if sg > 0.85 else 0)

def s9b(t, d, G):
    items = party_outside(t, n=18)
    items += [box(M(T(0, 1.3, -0.9), S(1.8, 2.6, 0.12)), hexc('5a3a20'))]
    items += character(M(T(0.2, 0, 1.2), Ry(math.pi)), MARCUS, dict(lean=0.5, larm=(1.4, 0), rarm=(1.4, 0), mouth='open', talk=1.0 if t < d * 0.6 else 0), t)
    if t > d * 0.6:
        inner = flat_room(t, party_glow=1.0) + jordan_couch(t, dict(mouth='flat', eyes='open', rarm=(1.6, -0.2), hpitch=0, rprop=lambda h: [box(M(h, T(0, -0.1, 0.5), S(0.5, 0.2, 1.2)), hexc('222222'))]), phone=False)
        return dict(items=inner, cam=cam((1.5, 6.0, 12), (-0.5, 4.0, 1.4), 46), env=room_env(party=1.0, t=t))
    c = cam((4.0, 6.0, 7.0), (0, 3.6, -0.5), 50)
    return dict(items=items, cam=c, env=party_env(t))

def s10(t, d, G):
    items = flat_room(t, party_glow=1.0)
    items += jordan_couch(t, dict(mouth='grin', eyes='happy', rarm=(0.8, 0.2), larm=(0.8, -0.2), hpitch=0.1), phone=False)
    items += dog(M(T(1.8, 1.95, 1.6), Ry(-0.4), S(0.85)), t, wag=1.0)
    c = cam_lerp(((1.5, 6.0, 13), (0.5, 3.8, 1.0)), ((1.2, 5.8, 11.5), (0.5, 4.0, 1.0)), t / d, (46, 44))
    return dict(items=items, cam=c, env=room_env(party=1.0, t=t))

SHOTS = [
    dict(say="[n] Jordan has fear of being included. [flat] It's like fear of missing out. [n] But the opposite. [up] His favourite plans are cancelled plans.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] His mate Marcus texts him. [up] Christmas party at mine! Saturday! You're coming!", fn=s2,
         sfx=lambda d, v: [(0.2, 'notif', 0.7), (d * 0.45, 'notif', 0.6), (d * 0.75, 'notif', 0.6)]),
    dict(say="[n] Jordan types back, [fast] can't, my car's broken. [up] Marcus says, I'll pick you up.", fn=s3,
         sfx=lambda d, v: [(0.3, 'pop', 0.5), (d * 0.6, 'notif', 0.6)]),
    dict(say="[n] Jordan says, [fast] I've got nothing to wear. [up] Marcus says, it's a pyjama party.", fn=s4,
         sfx=lambda d, v: [(0.3, 'pop', 0.5), (d * 0.6, 'notif', 0.6)]),
    dict(say="[n] Jordan says, [fast] I have to look after my dog. [hype] Marcus says, bring the dog! [flat] Jordan doesn't have a dog.", fn=s5,
         sfx=lambda d, v: [(0.3, 'pop', 0.5), (d * 0.45, 'notif', 0.6), (d - 1.3, 'scratch', 0.6)]),
    dict(say="[n] Saturday. [drama] Jordan turns off every light, lies face down on the floor, and pretends he's not home. [whisper] He even holds his breath.", fn=s6, music=0.2,
         sfx=[(0.3, 'snap', 0.5), (0.6, 'thud', 0.4)]),
    dict(say="[n] Then he hears music. | [whisper] Right outside his window. [hype] Marcus has moved the entire party to Jordan's front garden!", fn=s7,
         music=1.2, muffle=False, sfx=lambda d, v: [(d * 0.45, 'boom', 0.8), (d * 0.47, 'cheer', 0.8)]),
    dict(say="[n] Forty people. A DJ. A bouncy castle. [fast] Someone's mum is doing the conga. [up] And somebody brought him a dog.", fn=s8, music=1.3, sfx=[(0.2, 'cheer', 0.6)]),
    dict(say="[n] Jordan opens the door, | [up] waves, [flat] says merry Christmas, [n] and shuts it again.", fn=s9, music=1.0,
         sfx=lambda d, v: [(d * 0.15, 'door', 0.6), (d * 0.86, 'door', 0.8)]),
    dict(say="[n] Marcus shouts through the letterbox, [hype] we love you Jordan! [flat] Jordan turns the telly up.", fn=s9b, music=0.8, muffle=True),
    dict(say="[up] Honestly? Best party he's ever been to. [n] Comment if you've got fear of being included too.", fn=s10, pad=1.3, music=0.9, muffle=True,
         sfx=[(0, 'pop', 0.6)]),
]
