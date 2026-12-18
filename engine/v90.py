"""Short 90 — 'How my life sounds when I leave the house' trend (a card reader beeping), with £50 of Christmas money. Bus: beep. Hot chocolate: beep. Sitting down: beep. Looking at a duck: beep (the duck's holding the card reader). One pound left. YOU CHOOSE: A Nan's present (one sock, just the one; she wears it on her head and loves it) / B touch nothing and walk home (he breathed: beep). Zero pounds. Nan gives him a Christmas card with fifty quid in it, 'and,' loops into 'this is what my life sounds like when I leave the house.' ~28s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import NAN, lounge, lounge_env, dog
from v19 import pop
from v64 import tag, st, folk, day_env

OUTFILE = 'Short 90 - How My Life Sounds When I Leave The House.mp4'
HOOK = None
MUSIC = 'party'; BPM = 116; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 900; HANDHELD = True; GRADE = True
CAP_FIX = {'One pound': '£1', 'Zero pounds.': '£0.', 'Fifty quid.': '£50.'}
HIGHLIGHT = ['sounds like,', 'house.', 'bus.', 'chocolate.', 'down.', 'duck.', 'a,', 'b,', 'sock.', 'breathed.', '£1', '£0.', '£50.', 'left.']

BEN = dict(skin=SKIN, shirt=hexc('6a3ad0'), sleeve=hexc('6a3ad0'), pants=hexc('2b2f3a'), stripe=hexc('f2c230'), hair=(hexc('2a1a12'), 'curly'), scale=.92, seed=901)
NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))   # upright prop in a hand held out in front
def cosy(t): return env(lounge_env(t, 1.2), sun_col=(.65, .6, .55), amb_sky=(.58, .54, .5), amb_gnd=(.36, .28, .24))

def card_hand(h):
    return [box(M(h, T(0, -.1, .35), Rx(.3), S(.95, .62, .06)), hexc('ff5a3c'), .15, .03), box(M(h, T(-.2, -.02, .4), Rx(.3), S(.2, .16, .04)), hexc('f2d27a'), .2, 0)]

def reader(m, on=False, s=1.0):
    g = (.2, 1.0, .4) if on else (.55, .75, .8)
    out = [box(M(m, S(1.0 * s, 1.6 * s, .4 * s)), hexc('23262e'), 0, .08), box(M(m, T(0, .4 * s, .21 * s), S(.76 * s, .5 * s, .03)), g, 1.0 if on else .5, 0)]
    for i in range(6): out.append(box(M(m, T((i % 3 - 1) * .25 * s, (-.1 - .3 * (i // 3)) * s, .21 * s), S(.17 * s, .16 * s, .04)), hexc('8a92a0'), 0, 0))
    return out

def bal(v, t=None, t0=0.0):
    return (ui.stamp(v, bg=(20, 24, 34), fg=(90, 240, 130), size=92, rot=0), 540, 330)

def beep_ov(t, t0, cost, before, after, y=1440):
    ov = [bal(after if t > t0 else before)]
    if t > t0:
        ov.append(st('BEEP', t, t0, bg=(30, 170, 80), size=170, y=y))
        ov.append((ui.label_tag(cost, bg=(200, 30, 40), fg=(255, 255, 255), size=64), 540, 490, 1.0, pop(t, t0)))
    return ov

def flashk(t, t0): return dict(flash=.22 * max(0, 1 - (t - t0) * 7) if t > t0 else 0, flash_col=(.4, 1, .5))

def town(t): return snowy_street(t, night=False, with_party=False, z_road=-14) + snow(t, (0, 0, 0), 18, 24)

def s_hook(t, d, G):
    B = d - .62
    items = ground(hexc('eef2f8')) + [box(M(T(0, 9, -4), S(26, 18, 3)), hexc('a85a48'), 0, .05), box(M(T(0, 3.5, -2.4), S(4, 7, .2)), hexc('3a2418')), box(M(T(0, 7.3, -2.3), S(5, .5, .5)), WHITE)]
    items += [box(M(T(-2.0, 3.5, -2.2), Ry(-1.75), T(2.0, 0, 0), S(4, 7, .25)), hexc('2e8b3a'), 0, .04)] + [box(M(T(x, 5, -2.45), S(3, 3.4, .1)), (1, .85, .5), .7, 0) for x in (-6, 6)]
    z = lerp(-1.4, 2.2, ease(min(1, t / (d * .45))))
    items += character(M(T(0, 0, z), Ry(.05)), BEN, dict(walk=.9 if t < d * .45 else 0, mouth='grin' if t < B else 'shock', eyes='happy' if t < B else 'wide', rarm=(1.7, .25), rprop=card_hand), t)
    c = frame_cam([(-1.9, 0, 2), (1.9, 0, 2)], (0.0, 0.1, 1), fov=38, margin=1.2, height=6.0)
    ov = beep_ov(t, B, 'THE DOOR: £2', '£50.00', '£48.00')
    if t < B: ov.append(tag('MY CHRISTMAS MONEY', 470, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700, **flashk(t, B))

def s_bus(t, d, G):
    B = d - .62
    items = town(t)
    items += [box(M(T(1.6, 4.6, -3.2), S(16, 8, 4)), hexc('d42a2a'), 0, .3), box(M(T(1.6, 6.6, -1.15), S(14, 1.7, .1)), (.55, .75, .9), .3, 0), box(M(T(3.6, 3.4, -1.15), S(8, 1.7, .1)), (.55, .75, .9), .3, 0), box(M(T(-3.0, 2.9, -1.12), S(3, 5, .1)), hexc('2a2e36'))]
    items += [cyl(M(T(x, 1.0, -1.3), Rx(math.pi / 2), S(2, .5, 2)), (.07, .07, .08)) for x in (2, 7)]
    items += [cyl(M(T(1.6, 1.5, 1.8), S(.22, 3, .22)), hexc('f2c230'))] + reader(M(T(1.6, 3.6, 1.8), Ry(-.4)), t > B, 1.1)
    items += character(M(T(-.6, 0, 1.8), Ry(.35)), BEN, dict(mouth='smile' if t < B else 'flat', eyes='open', rarm=(1.5, .15), rprop=card_hand), t)
    c = frame_cam([(-2.0, 0, 1.8), (2.0, 0, 1.8)], (0.0, 0.1, 1), fov=38, margin=1.12, height=6.0)
    return dict(items=items, cam=c, env=day_env(), ov=beep_ov(t, B, 'BUS: £3', '£48.00', '£45.00'), cap_y=1700, **flashk(t, B))

def s_choc(t, d, G):
    B = d - .62
    items = town(t)
    items += [box(M(T(1.0, 1.4, -1.0), S(7, 2.8, 2)), hexc('8a5a3a'), 0, .05)] + [box(M(T(-2.2 + i * 1.06, 7.6, -.7), Rx(.3), S(1.06, .25, 3.2)), [hexc('d42a2a'), WHITE][i % 2], 0, 0) for i in range(7)] + [cyl(M(T(x, 4, -.2), S(.2, 8, .2)), WHITE) for x in (-2.3, 4.3)]
    items += character(M(T(2.5, 0, -2.6), Ry(-.2)), dict(folk(4), hat=('santa', hexc('d42a2a'))), dict(mouth='grin', eyes='happy', larm=(1.4, .1), lprop=lambda h: reader(M(UP(h), T(0, .2, 0)), t > B, .9)), t)
    mug = lambda h0: (lambda h: [cyl(M(h, T(0, .1, .5), S(.9, 1.0, .9)), hexc('d42a2a')), ball(M(h, T(0, .75, .5), S(.95, .6, .95)), WHITE), box(M(h, T(.2, 1.0, .6), S(.25)), hexc('f2a0c0'))])(M(UP(h0), T(0, 0, -.5)))
    items += character(M(T(-.9, 0, 2.0), Ry(.2)), BEN, dict(mouth='smile' if t < B else 'shock', eyes='open' if t < B else 'wide', larm=(1.2, .15), lprop=mug, rarm=(1.5, .2), rprop=card_hand), t)
    c = frame_cam([(-2.4, 0, 1.4), (2.6, 0, 1.4)], (0.0, 0.12, 1), fov=38, margin=1.06, height=6.4)
    return dict(items=items, cam=c, env=day_env(), ov=beep_ov(t, B, 'HOT CHOC: £9', '£45.00', '£36.00'), cap_y=1700, **flashk(t, B))

def s_sit(t, d, G):
    B = d - .62
    items = town(t)
    items += [box(M(T(0, 1.75, .6), S(6, .3, 1.8)), hexc('8a5a30')), box(M(T(0, 3.1, -.3), S(6, 1.4, .25)), hexc('8a5a30'))] + [box(M(T(x, .85, .6), S(.3, 1.7, 1.5)), hexc('333333')) for x in (-2.5, 2.5)]
    items += [cyl(M(T(2.0, 1.9, 1.9), S(.2, 3.8, .2)), hexc('888888'))] + reader(M(T(2.0, 4.1, 1.9), Ry(-.3)), t > B, 1.1)
    k = ease(min(1, t / .35))
    items += character(M(T(-.6, lerp(0, -.2, k), lerp(1.9, .9, k)), Ry(.1)), BEN, dict(lleg=-1.5 * k, rleg=-1.5 * k, mouth='smile' if t < B else 'sad', eyes='happy' if t < B else 'wide', larm=(.4, .5), rarm=(.4, .3)), t)
    c = frame_cam([(-2.2, 0, 1), (2.2, 0, 1)], (0.0, 0.16, 1), fov=38, margin=1.12, height=5.8)
    return dict(items=items, cam=c, env=day_env(), ov=beep_ov(t, B, 'SITTING: £15', '£36.00', '£21.00'), cap_y=1700, **flashk(t, B))

def duck(m, t, on=False):
    w = WHITE; o = hexc('f28a20')
    out = [ball(M(m, T(0, 1.3, 0), S(2.2, 1.9, 2.8)), w), ball(M(m, T(0, 2.9, 1.0), S(1.35)), hexc('2a8a5a')), cyl(M(m, T(0, 2.1, .8), Rx(.2), S(.85, 1.2, .85)), w), box(M(m, T(0, 2.75, 1.8), S(.7, .25, .8)), o, 0, .08)]
    out += [ball(M(m, T(.38 * s, 3.1, 1.5), S(.3)), WHITE) for s in (-1, 1)] + [ball(M(m, T(.42 * s, 3.1, 1.63), S(.15)), BLACK) for s in (-1, 1)]
    out += [box(M(m, T(.5 * s, .15, .4), S(.6, .15, .9)), o) for s in (-1, 1)]
    out += [box(M(m, T(1.15, 1.5, .5), Rx(-.6), Rz(.3), S(.3, .6, 1.5)), hexc('e0e0e0'), 0, .1)]
    return out + reader(M(m, T(1.5, 2.2, 1.5)), on, .85)

def s_duck(t, d, G):
    B = d - .62
    items = town(t) + [cyl(M(T(1.8, .05, 1.0), S(9, .1, 6)), hexc('6ab8e0'), .1)]
    items += duck(M(T(1.4, 0, 1.6), Ry(-.25)), t, t > B)
    items += character(M(T(-1.7, 0, 1.4), Ry(.45)), BEN, dict(mouth='smile' if t < B else 'shock', eyes='open' if t < B else 'wide', hpitch=.12, hyaw=.2 if t < B else -.2, larm=(.3, .2), rarm=(.3, .2) if t < B else (2.4, .4)), t)
    c = frame_cam([(-2.6, 0, 1.4), (2.8, 0, 1.4)], (0.0, 0.12, 1), fov=38, margin=1.06, height=5.6)
    return dict(items=items, cam=c, env=day_env(), ov=beep_ov(t, B, 'DUCK: £20', '£21.00', '£1.00'), cap_y=1700, **flashk(t, B))

def s_choice(t, d, G):
    items = town(t)
    items += character(M(T(0, 0, 0)), BEN, dict(mouth='shock', eyes='wide', larm=(1.2, .6), rarm=(1.9, .3), rprop=card_hand, sweat=True), t)
    c = frame_cam([(-2.0, 0, 0), (2.0, 0, 0)], (0.0, 0.12, 1), fov=38, margin=1.75, height=4.8, lift=-2.6)
    ov = [bal('£1.00'), C.choice_ov(t, d, 'One pound left...', "Nan's present", 'Touch nothing, go home', t_count=(d - 2.0) / d, step=.45, y=1400)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=500)

def s_A(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
    sock = lambda m, s=1.0: [box(M(m, T(0, .6 * s, 0), S(.75 * s, 1.5 * s, .7 * s)), hexc('3aa65a'), 0, .12), box(M(m, T(0, 1.2 * s, 0), S(.82 * s, .3 * s, .78 * s)), WHITE, 0, .05), box(M(m, T(0, 0, .35 * s), S(.75 * s, .6 * s, 1.3 * s)), hexc('d42a2a'), 0, .12)]
    on = sg > .62
    n = dict(NAN0, head_extra=(lambda hd: sock(M(hd, T(0, 2.5, 0), Rx(math.pi)), 1.2)) if on else None)
    items += character(M(T(1.3, 0, 2.0), Ry(-.15)), n, dict(mouth='flat' if sg < .5 else 'grin', eyes='open' if sg < .5 else 'happy', larm=(1.3, .0) if not on else (.4, .3), rarm=None if not on else (2.6, .4), lprop=None if on else (lambda h: sock(M(UP(h), T(0, .1, 0))))), t)
    items += character(M(T(-1.6, 0, 2.0), Ry(.25)), BEN, dict(mouth='smile' if on else 'flat', eyes='open' if on else 'look', hyaw=.3), t)
    c = frame_cam([(-2.2, 0, 2), (2.2, 0, 2)], (0.0, 0.1, 1), fov=38, margin=1.12, height=6.6)
    ov = [C.banner_ov(t, 'A', "Nan's present")] + ([st('ONE SOCK', t, d * .25, bg=(46, 139, 58), size=120, y=1440)] if sg > .25 else [])
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1700)

def s_B(t, d, G):
    B = d - .7
    items = town(t)
    items += character(M(T(0, 0, 2.2), Ry(.05)), BEN, dict(walk=.35 if t < d * .6 else 0, phase=t * 4, mouth='flat' if t < B - .25 else 'open', eyes='look' if t < B else 'wide', larm=(.1, .05), rarm=(.1, .05), sweat=True), t)
    for i, x in enumerate((-3.0, 3.0)): items += duck(M(T(x, 0, -.6), Ry(-.35 * x / 3), S(.8)), t, t > B)
    if t > B - .25: items += puffs(M(T(1.3, -.3, 2.2)), t, n=2)
    c = frame_cam([(-2.6, 0, 1.6), (2.6, 0, 1.6)], (0.0, 0.1, 1), fov=38, margin=1.12, height=5.8)
    ov = [C.banner_ov(t, 'B', 'Touch nothing, go home')]
    if t > B: ov += [st('BEEP', t, B, bg=(30, 170, 80), size=170, y=1440), (ui.label_tag('BREATHING: £1', bg=(200, 30, 40), fg=(255, 255, 255), size=64), 540, 480, 1.0, pop(t, B))]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1700, **flashk(t, B))

def s_end(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True) + ground(hexc('8a5a3a'), y=-.04) + [box(M(T(0, 18, -11.2), S(60, 13, .4)), hexc('7a2b2b'), 0, 0)]
    fifty = sg > .6
    note = lambda h0: (lambda h: [box(M(h, T(0, .1, .5), S(1.7, .95, .05)), hexc('e0653c'), .25, 0), ball(M(h, T(-.4, .1, .54), S(.5, .5, .05)), hexc('f2c8a8'), .2)])(M(UP(h0), T(0, .2, -.4)))
    env_ = lambda h0: (lambda h: [box(M(h, T(0, .1, .5), S(1.7, 1.1, .08)), hexc('d42a2a'), .1, 0), box(M(h, T(0, .1, .56), S(.3, .3, .04)), WHITE, .1, 0)])(M(UP(h0), T(0, .1, -.4)))
    items += character(M(T(1.5, 0, 1.8), Ry(-.35)), NAN0, dict(mouth='grin', eyes='happy', larm=(1.3, .05) if sg < .4 else (.4, .3), lprop=None if sg > .4 else env_), t)
    items += character(M(T(-1.2, 0, 2.2), Ry(.2)), BEN, dict(mouth='sad' if sg < .4 else 'shock' if not fifty else 'grin', eyes='tired' if sg < .35 else 'wide' if not fifty else 'happy', rarm=(1.35, -.1) if sg > .4 else (.2, 0), rprop=note if fifty else env_ if sg > .4 else None), t)
    c = frame_cam([(-2.1, 0, 2), (2.1, 0, 2)], (0.0, 0.1, 1), fov=38, margin=1.12, height=6.0)
    ov = [bal('£50.00' if fifty else '£0.00')]
    if fifty: ov.append(st('LEAVE THE HOUSE AGAIN?', t, d * .62, bg=(200, 30, 40), size=70, y=1440))
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1700)

BP = lambda off=.62, extra=(): (lambda d, v: [(d - off, 'beep', .9)] + [(d - off + .16, 'cash', .3)] + list(extra))
SHOTS = [
    dict(say="[n] This is what my life sounds like, when I leave the house.", fn=s_hook, music=.35, pad=.75, sfx=BP(extra=[(.05, 'door', .6)])),
    dict(say="[n] Bus.", fn=s_bus, music=.5, pad=.8, min=1.4, sfx=BP()),
    dict(say="[n] Hot chocolate.", fn=s_choc, music=.6, pad=.8, sfx=BP()),
    dict(say="[flat] Sitting down.", fn=s_sit, music=.7, pad=.8, sfx=BP()),
    dict(say="[q] Looking at a duck.", fn=s_duck, music=.8, pad=1.0, sfx=BP()),
    dict(say="[drama] One pound left. You choose. [n] A, buy Nan's present. B, touch nothing, and go home. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.5, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 2.0 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, Nan gets one sock. [flat] Just the one. [up] She loves it.", fn=s_A, music=1.0, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .25, 'pop', .5), (d * .62, 'cheer', .4)]),
    dict(say="[n] If you picked B, I touch nothing. I look at nobody. [flat] I breathed.", fn=s_B, music=.4, pad=.85, sfx=BP(.7)),
    dict(say="[sad] Zero pounds. [n] Then Nan gives me a Christmas card. [up] Fifty quid. [flat] And,", fn=s_end, music=.8, pad=.0, sfx=lambda d, v: [(.05, 'power_down', .3), (d * .4, 'pop', .4), (d * .6, 'cash', .6)]),
]
