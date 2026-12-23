"""Short 142 — 'In this town, every time you break a promise, a brick falls off your house.' Mr Hale promised we'd finish early, once (his house is just a door); the mayor promised no more potholes (he lives in one); Grandad promised Nan he'd stop snoring in 1971 (he lives in a tent). Hugo (10) has never made a promise, so his house is the only one with every brick (Mum says lovely boy, Dad says coward). Christmas Eve snowstorm: every house has holes, the whole town moves into his (400 people, one bathroom, the mayor's in the bath). His little sister: 'promise Santa can still find us?' If he's wrong, a brick falls, with 400 people inside. He promises. Eleven o'clock, nothing, a brick wobbles. Then bells: Santa lands on the only roof in town ('easiest house I've ever found'). Now everyone keeps their promises, except Grandad, still in the tent. 'How many bricks would your house have left?' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE
from v21 import GRANDAD
from v64 import tag, st, day_env
from v85 import nightenv
from v90 import cosy
from v109 import MAYOR
from v126 import sleigh
from lib4 import SANTA

OUTFILE = 'Short 142 - Promise Bricks.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1420; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen seventy one.': '1971.', "I'm ten.": "I'm 10.", 'Four hundred people.': '400 people.', 'four hundred people': '400 people', "Eleven o'clock.": '11PM.'}
HIGHLIGHT = ['promise', 'promised', 'brick', 'bricks', 'door', 'pothole', 'snoring', 'tent', 'hugo', 'never', 'coward', 'snowstorm', 'holes', 'whole', 'town',
             'bathroom', 'bath', 'santa', 'wobbles', 'roof', 'easiest', 'keeps', 'grandad']

HUGO = dict(skin=SKIN, shirt=hexc('3a7ad0'), sleeve=hexc('3a7ad0'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('8a5a2b'), 'flat'), scale=.82, seed=1421)
SIS = dict(skin=SKIN, shirt=hexc('ff8ac0'), sleeve=hexc('ff8ac0'), pants=hexc('5a3a6a'), hair=(hexc('8a5a2b'), 'long'), scale=.62, seed=1422)
HALE0 = dict(HALE, glasses=None); NAN0 = dict(NAN, sleeve=NAN['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'])
GD = dict(GRANDAD, tie=None, glasses=None)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)

BR = hexc('b5523a'); BR2 = hexc('a04832'); DARK = hexc('2a1c18')
def bh(x, z, w=6.0, h=6.0, miss=0.0, seed=1, roof=True, lit=False, wob=None, t=0.0, fall=None):
    """brick house: dark core + brick grid on the front face; miss = fraction of bricks gone"""
    rng = random.Random(seed); o = [box(M(T(x, h / 2, z - .1), S(w - .1, h - .1, 4.8)), DARK, 0, .02)]
    nx, ny = 8, 10; bw, bht = w / nx, h / ny
    for j in range(ny):
        for i in range(nx):
            if rng.random() < miss: continue
            cx = x - w / 2 + bw * (i + .5) + (bw * .5 if j % 2 else 0) * 0; cy = bht * (j + .5)
            dx = .06 * math.sin(t * 30) if wob == (i, j) else 0
            o.append(box(M(T(cx + dx, cy, z + 2.42), S(bw * .94, bht * .88, .2)), BR if (i + j) % 3 else BR2, 0, .02))
    if roof and miss < .5: o += [box(M(T(x, h + .9, z), Rz(.0), S(w + .6, 1.8, 5.2)), hexc('4a3a3a'), 0, .1), box(M(T(x + w * .3, h + 2.4, z - 1.2), S(.9, 1.6, .9)), BR2, 0, .05)]
    if miss < .6: o.append(box(M(T(x, 1.4, z + 2.55), S(1.3, 2.8, .08)), hexc('2f5fa0'), 0, 0))
    for dx in (-w * .27, w * .27):
        if miss < .4: o.append(box(M(T(x + dx, h * .65, z + 2.55), S(1.1, 1.3, .08)), (1, .85, .5) if lit else (.3, .4, .5), .9 if lit else 0, 0))
    if fall is not None:
        k = min(1, max(0, fall)); o.append(box(M(T(x + w * .2, lerp(h * .8, .2, k * k), z + 2.8 + k), Rz(k * 3), S(bw * .94, bht * .88, .2)), BR, 0, .02))
    return o
def yard(t, night=False, n=10): return snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 18) if n else [])
def tent(x, z):
    c = hexc('3a8a5a'); return [box(M(T(x - .9, 1.2, z), Rz(-.62), S(.12, 3.0, 3.4)), c, 0, 0), box(M(T(x + .9, 1.2, z), Rz(.62), S(.12, 3.0, 3.4)), c, 0, 0), box(M(T(x, 1.0, z + 1.65), S(.9, 1.6, .05)), hexc('1a2a1a'), 0, 0)]
def zz(t, x, y): return [(ui.outlined_text('Z', size=70 + 20 * i, fill=(255, 255, 255), sw=5), int(x + 40 * i), int(y - 90 * i - 30 * ((t * 1.5) % 1))) for i in range(3)]

def s_hook(t, d, G):
    sg = t / d; items = yard(t) + bh(0, -3, 7, 6.5, .03, 3, fall=(sg - .45) / .3)
    return dict(items=items, cam=cam((0, 4.6, 17), (0, 4.0, -1), 46), env=day_env(), ov=[st('BROKEN PROMISE = -1 BRICK', t, .1, size=62, y=300, rot=-3)], cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; items = yard(t) + [box(M(T(1.6, 1.6, -1.0), S(1.6, 3.2, .2)), hexc('2f5fa0'), 0, .02), box(M(T(2.15, 1.6, -.85), S(.15, .15, .15)), hexc('ffd23a'), .3)]
    items += character(M(T(-1.4, 0, 1.0), Ry(.4)), HALE0, dict(DOWN, mouth='sad', eyes='tired'), t)
    return dict(items=items, cam=fc(2.6, .4, sg, 40, 36, 5.0, .1), env=day_env(), ov=[tag('MR HALE: "WE\'LL FINISH EARLY"', 300, size=60)] + ([st('HOUSE: A DOOR', t, d * .5, size=86, y=470, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; items = yard(t) + bh(-6, -10, 6, 6, .55, 5) + bh(6, -10, 6, 6.5, .4, 6) + [cyl(M(T(0, .02, 1.6), S(2.4, .04, 1.6)), hexc('1a1a1a'), 0)]
    items += character(M(T(0, -1.7, 1.6)), MAYOR, dict(DOWN, mouth='flat', eyes=L, larm=(1.3, .6), rarm=(1.3, .6)), t)
    return dict(items=items, cam=fc(1.6, 1.6, sg, 40, 35, 3.4, .1), env=day_env(), ov=[tag('THE MAYOR: "NO MORE POTHOLES"', 300, size=58)] + ([st('LIVES IN ONE', t, d * .5, size=90, y=470)] if sg > .5 else []), cap_y=1600)
def s_gd(t, d, G):
    sg = t / d; items = yard(t) + bh(4.5, -7, 7, 6.5, .15, 7, lit=False) + tent(-1.0, -.4) + character(M(T(1.6, 0, 1.6), Ry(-.3)), GD, dict(DOWN, mouth='open', eyes='closed', jump=0), t)
    return dict(items=items, cam=fc(3.4, .8, sg, 40, 36, 5.2, .1), env=day_env(), ov=[tag('GRANDAD: "I\'LL STOP SNORING"', 300, size=60)] + zz(t, 820, 640) + ([st('SINCE 1971: TENT', t, d * .55, size=80, y=470, bg=(40, 150, 80))] if sg > .55 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = yard(t) + bh(0, -5, 7, 6.5, 0, 8) + character(M(T(0, 0, 1.8)), HUGO, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.3, 1.8, sg, 40, 35, 4.4, .1), env=day_env(), ov=[tag('HUGO, 10', 300, size=90)] + ([st('PROMISES MADE: 0', t, d * .55, size=74, y=470, bg=(90, 90, 100))] if sg > .55 else []), cap_y=1600)
def s_only(t, d, G):
    sg = t / d; b = sg > .5
    items = yard(t) + bh(-7.5, -7, 6, 6, .45, 9) + bh(0, -7, 7, 6.5, 0, 8) + bh(7.5, -7, 6, 6, .5, 10)
    items += character(M(T(-1.3, 0, 1.6), Ry(.3)), MUM0, dict(DOWN, mouth='smile', eyes='happy'), t) + character(M(T(0, 0, 2.2)), HUGO, dict(DOWN, mouth='flat', eyes=L), t) + character(M(T(1.3, 0, 1.6), Ry(-.3)), DAD0, dict(DOWN, mouth='flat' if b else 'smile', eyes=L), t)
    return dict(items=items, cam=cam((0, 5.4, 15.5), (0, 3.6, -1.5), 46), env=day_env(), ov=[tag('EVERY BRICK', 300, size=96)] + ([st('DAD: "COWARD"', t, d * .5, size=86, y=470)] if b else []), cap_y=1600)
def s_storm(t, d, G):
    sg = t / d; items = yard(t, True, 0) + snow(t * 3, (0, 0, 0), 60, 14) + bh(-7.5, -7, 6, 6, .45, 9) + bh(0, -7, 7, 6.5, 0, 8, lit=True) + bh(7.5, -7, 6, 6, .5, 10)
    return dict(items=items, cam=cam((0, 5.0, 16), (0, 3.8, -2), 46), env=nt(), ov=[tag('CHRISTMAS EVE: SNOWSTORM', 300, size=70)], cap_y=1600, shake=.03, vig=.4)
def s_town(t, d, G):
    sg = t / d; items = yard(t, True, 30) + bh(0, -7, 7, 6.5, 0, 8, lit=True) + crowd(t, 16, 0, -1.0, spread=(9, 4), seed=21, dance=0.0, face_to=(0, -10))
    return dict(items=items, cam=cam((0, 9.5, 19), (0, 3.6, -4), 46), env=nt(), ov=[tag('THE WHOLE TOWN', 300, size=90)] + ([st('COMING TO OURS', t, d * .5, size=80, y=470)] if sg > .5 else []), cap_y=1600)
def s_full(t, d, G):
    sg = t / d
    if sg < .5:
        items = lounge(t) + crowd(t, 18, 0, 0.0, spread=(12, 6), seed=22, dance=0.0, face_to=(0, 20))
        return dict(items=items, cam=cam((0, 6.4, 14), (0, 3.0, -1), 50), env=cosy(t), ov=[(ui.label_tag('PEOPLE: 400', bg=(20, 20, 30), fg=(255, 210, 60), size=84), 540, 300), (ui.label_tag('BATHROOMS: 1', bg=(20, 20, 30), fg=(255, 120, 120), size=84), 540, 420)], cap_y=1600)
    items = [box(M(T(0, 0, 0), S(14, .1, 10)), hexc('dfe6ea'), 0, 0), box(M(T(0, 5, -3.6), S(14, 10, .2)), hexc('bfe0e8'), 0, 0), box(M(T(0, .9, 0), S(5.2, 1.8, 2.4)), WHITE, .2, .5), box(M(T(0, 1.75, 0), S(4.6, .1, 1.9)), hexc('9ad0f0'), .4, 0)]
    items += character(M(T(0, .3, -.3)), MAYOR, dict(DOWN, mouth='open', eyes='closed', lleg=-1.5, rleg=-1.5, jump=-1.45), t)
    return dict(items=items, cam=cam((0, 4.4, 7.5), (0, 2.6, 0), 44), env=cosy(t), ov=[st('THE MAYOR: IN THE BATH', t, d * .5, size=70, y=300, bg=(40, 120, 220))] + zz(t, 760, 600), cap_y=1600)
def s_sis(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(-1.0, 0, 1.8), Ry(.45)), HUGO, dict(DOWN, mouth='flat', eyes=L, hyaw=.2), t) + character(M(T(1.2, 0, 2.0), Ry(-.45)), SIS, dict(DOWN, mouth='sad', eyes='wide', hpitch=-.2), t)
    return dict(items=items, cam=fc(1.8, 1.9, sg, 40, 35, 4.0, .1), env=cosy(t), ov=([st('"PROMISE?"', t, d * .45, size=110, y=300, bg=(220, 80, 150))] if sg > .45 else []), cap_y=1600)
def s_risk(t, d, G):
    sg = t / d; items = yard(t, True, 30) + bh(0, -3, 7, 6.5, 0, 8, lit=True, wob=(3, 7), t=t)
    return dict(items=items, cam=cam((0, 5.0, lerp(14, 11, ease(sg))), (0, 3.6, -1), 46), env=nt(), ov=[tag('IF HE DOESN\'T COME...', 300, size=74)] + ([st('-1 BRICK. 400 INSIDE.', t, d * .5, size=70, y=470)] if sg > .5 else []), cap_y=1600, vig=.5)
def s_prom(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.0)), HUGO, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.6, .2)), t) + character(M(T(1.5, 0, 2.2), Ry(-.4)), SIS, dict(DOWN, mouth='grin', eyes='happy'), t)
    return dict(items=items, cam=fc(1.8, 2.0, sg, 40, 35, 4.2, .1), env=cosy(t), ov=[st('PROMISED', t, d * .3, size=120, y=300, bg=(40, 150, 80))] if sg > .3 else [], cap_y=1600, flash=.4 if .3 < sg < .36 else 0)
def s_wait(t, d, G):
    sg = t / d; items = yard(t, True, 20) + bh(0, -3, 7, 6.5, 0, 8, lit=True, wob=(2, 8) if sg > .45 else None, t=t)
    return dict(items=items, cam=cam((0, 5.6, 12), (0, 4.6, -1), 46), env=nt(), ov=[(ui.label_tag('11:00 PM', bg=(20, 20, 30), fg=(255, 210, 60), size=100), 540, 300)] + ([st('A BRICK WOBBLES', t, d * .45, size=76, y=470)] if sg > .45 else []), cap_y=1600, vig=.6, shake=.02 if sg > .45 else 0)
def s_land(t, d, G):
    sg = t / d; k = ease(min(1, sg * 1.4))
    rid = lambda m: character(M(m, T(-.8, 1.4, 0), Ry(math.pi / 2)), SANTA, dict(mouth='grin', eyes='happy', larm=(2.4, .6), rarm=(.6, .3)), t)
    items = yard(t, True, 20) + bh(-8, -3, 6, 6, .5, 9) + bh(0, -3, 7, 6.5, 0, 8, lit=True) + bh(8, -3, 6, 6, .55, 10) + sleigh(M(T(lerp(-18, -2.5, k), lerp(16, 8.4, k), -3), S(.7)), t, riders=rid, n=2)
    return dict(items=items, cam=cam((0, 7.0, 21), (0, 6.0, -3), 50), env=nt(), ov=[st('THE ONLY ROOF IN TOWN', t, d * .55, size=70, y=300, bg=(40, 150, 80))] if sg > .55 else [], cap_y=1600)
def s_easy(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(-1.5, 0, 1.6), Ry(.4)), SANTA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .5)), t) + character(M(T(.6, 0, 2.0), Ry(-.3)), HUGO, dict(DOWN, mouth='grin', eyes='happy'), t) + character(M(T(2.0, 0, 2.2), Ry(-.45)), SIS, dict(mouth='grin', eyes='happy', larm=(2.6, .4), rarm=(2.6, .4), jump=.3 * abs(math.sin(t * 7))), t)
    return dict(items=items, cam=fc(2.8, 1.8, sg, 40, 36, 5.2, .1), env=cosy(t), ov=[tag('"EASIEST HOUSE I\'VE EVER FOUND"', 300, size=56)], cap_y=1600)
def s_now(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = yard(t, False, 8) + bh(-7.5, -7, 6, 6, .1, 9) + bh(0, -7, 7, 6.5, 0, 8) + bh(7.5, -7, 6, 6, .05, 10) + crowd(t, 10, 0, 1.0, spread=(10, 3), seed=23, dance=.3, face_to=(0, 20))
        return dict(items=items, cam=cam((0, 5.4, 16), (0, 3.6, -1.5), 46), env=day_env(), ov=[tag('PROMISES: KEPT', 300, size=90)], cap_y=1600)
    items = yard(t, False, 8) + tent(0, -.4) + character(M(T(1.8, 0, 1.6), Ry(-.3)), GD, dict(DOWN, mouth='open', eyes='closed'), t)
    return dict(items=items, cam=fc(2.4, .8, sg, 40, 36, 4.6, .1), env=day_env(), ov=[st('EXCEPT GRANDAD', t, d * .5, size=86, y=300)] + zz(t, 860, 640), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = yard(t, False, 8) + bh(0, -5, 7, 6.5, 0, 8)
    for x, s in ((-2.4, MUM0), (-.8, HUGO), (.8, SIS), (2.4, DAD0)): items += character(M(T(x, 0, 1.8), Ry(-.1 * x)), s, dict(DOWN, mouth='grin', eyes='happy'), t)
    return dict(items=items, cam=fc(3.0, 1.8, sg, 40, 37, 5.0, .1), env=day_env(), ov=[tag('HOW MANY BRICKS HAVE YOU GOT?', 300, dark=True, size=58)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every time you break a promise, a brick falls off your house.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.7, 'thud', .7))),
    dict(say="[n] Mr Hale promised we'd finish early. Once. [flat] Now his house is just a door.", fn=s_hale, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'door', .5))),
    dict(say="[n] The mayor promised no more potholes. [flat] He lives in a pothole.", fn=s_mayor, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'thud', .5))),
    dict(say="[n] Grandad promised Nan he'd stop snoring. In nineteen seventy one. [flat] He lives in a tent.", fn=s_gd, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.6, 'ding', .5))),
    dict(say="[up] Me? I'm Hugo. I'm ten. [flat] I've never made a promise. Not once.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.55, 'thud', .5))),
    dict(say="[n] So ours is the only house with every brick. [flat] Mum says I'm a lovely boy. Dad says I'm a coward.", fn=s_only, music=.9, pad=.4, sfx=P((.02, 'ding', .4), (.6, 'sad_trombone', .4))),
    dict(say="[drama] But on Christmas Eve, there's a snowstorm.", fn=s_storm, music=1.0, pad=.3, sfx=P((.02, 'riser', .4), (.4, 'whoosh', .6))),
    dict(say="[n] Every house in town has got holes in. [flat] So the whole town comes to ours.", fn=s_town, music=1.0, pad=.3, sfx=P((.02, 'door', .5), (.5, 'cheer', .4))),
    dict(say="[n] Four hundred people. One bathroom. [flat] The mayor's sleeping in the bath.", fn=s_full, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.25, 'pop', .4), (.55, 'ding', .5))),
    dict(say="[n] Then my little sister asks, [whisper] Hugo, promise Santa can still find us?", fn=s_sis, music=.5, pad=.4, sfx=P((.45, 'ding', .4),)),
    dict(say="[drama] If I promise, and he doesn't come, a brick falls off. With four hundred people inside.", fn=s_risk, music=.5, pad=.4, sfx=P((.02, 'riser', .4), (.5, 'boom', .6))),
    dict(say="[n] So I promise.", fn=s_prom, music=.7, pad=.5, sfx=P((.3, 'boom', .6),)),
    dict(say="[n] Eleven o'clock. Nothing. [whisper] A brick wobbles.", fn=s_wait, music=.3, pad=.5, sfx=P((.45, 'scratch', .5),)),
    dict(say="[drama] Then, bells. [up] Santa lands on our roof. It's the only roof in town.", fn=s_land, music=1.1, pad=.35, sfx=P((.02, 'riser', .4), (.4, 'whoosh', .6), (.6, 'cheer', .5))),
    dict(say="[n] He says it's the easiest house he's ever found.", fn=s_easy, music=1.0, pad=.4, sfx=P((.02, 'ding', .5), (.5, 'cheer', .4))),
    dict(say="[n] Now everyone in town keeps their promises. [flat] Except Grandad. He's still in the tent.", fn=s_now, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.5, 'sad_trombone', .4))),
    dict(say="[q] How many bricks would your house have left?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.4, 'ding', .5))),
]
