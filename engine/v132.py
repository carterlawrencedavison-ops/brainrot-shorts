"""Short 132 — 'In this town, everything you say has to rhyme. Or you get stuck.' (frozen until someone finishes your rhyme). The weatherman: 'it's cold today, so stay away.' Dad tried to order a sausage: stuck in the chip shop since Tuesday. Grandad's been stuck since 1980: 'pass me an orange'. Nothing rhymes with orange, so Nan dusts him on Sundays. Mo (10) is really bad at rhyming, so he's never said a word. Christmas Eve the mayor switches the lights on with a poem: 'the tree is green, the star is... orange.' He's stuck, lights off, Santa can't find the town. Everyone tries (door hinge, porridge, sporange) and all four hundred get stuck. Mo's the only one left; the first thing he's ever said: 'Lozenge.' It doesn't even rhyme, and the lights come on: nobody had ever tried a bad one. Grandad's first words in forty-six years: 'Lozenge? That doesn't even rhyme.' 'What rhymes with orange? Wrong answers only.' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import classroom, class_env
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v94 import house
from v104 import hall
from v105 import shop, till
from v108 import tbl
from v109 import MAYOR
from lib4 import SANTA

OUTFILE = 'Short 132 - Everything Has To Rhyme.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1320; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'nineteen eighty': '1980', 'Four hundred': '400', 'four hundred': '400', 'forty six years': '46 years'}
HIGHLIGHT = ['rhyme', 'stuck', 'sausage', 'tuesday', 'orange', 'grandad', 'dusts', 'mo', 'word', 'poem', 'dark', 'lozenge', 'lights', 'bad', '1980', '400', 'sporange', 'porridge', 'hinge', 'wrong']

MO = dict(skin=SKIN2, shirt=hexc('ff8a2a'), sleeve=hexc('ff8a2a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('2a1a12'), 'curly'), scale=.82, seed=1321)
NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, sleeve=DAD['shirt']); GD = dict(GRANDAD)
WX = folk(4, tie=hexc('d42a2a'), seed=1322)
ICE = (.72, .86, 1.0)
def fz(s, k=.6):
    """frozen-stiff version of a style: everything tinted icy blue"""
    d = dict(s)
    for q in ('skin', 'shirt', 'sleeve', 'pants', 'shoes', 'stripe', 'tie'):
        if d.get(q) is not None: d[q] = lerpv(d[q], ICE, k)
    if d.get('hair'): d['hair'] = (lerpv(d['hair'][0], ICE, k), d['hair'][1])
    return d
STIFF = dict(mouth='open', eyes='wide', larm=(.1, .05), rarm=(1.3, .3))
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); Z = 3.4
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def icy(): return env(nightenv(), sun_col=(.5, .62, .9), amb_sky=(.46, .58, .86), amb_gnd=(.26, .32, .5))
def orange(h): return [ball(M(h, T(0, -.35, .35), S(.62)), hexc('ff8c1a'), .05), box(M(h, T(.05, -.02, .35), S(.12, .16, .12)), hexc('3a7a2a'))]
def duster(h): return [cyl(M(h, T(0, -.3, .3), Rx(.6), S(.12, 1.2, .12)), hexc('8a5a3a')), ball(M(h, T(0, .35, .75), S(.7, .5, .7)), hexc('ff7ab0'), .05)]
def note(h): return [box(M(h, T(0, -.2, .55), Rx(-1.35), S(1.6, 1.2, .05)), hexc('fffceb'), .2, 0)]
def flake(x, y, z, t): return [box(M(T(x, y + .1 * math.sin(t * 3 + x), z), Rz(t + a), S(.08, .55, .04)), WHITE, .6, 0) for a in (0, 1.05, 2.1)]
def street(t, night=False, n=12):
    o = snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)]
    return o + (snow(t, (0, 0, 0), n, 18) if n else [])
def square(t, lit, stage=True):
    o = ground(hexc('e8eef6')) + stars(90, 180, t=t) + hall(0, -16, t, lit=lit) + tree_pine(-6.5, -6, 1.5, lights=lit, t=t, snow=True, star=True) + snow(t, (0, 0, 0), 14, 18)
    if stage: o += [box(M(T(3.5, .5, -4), S(7, 1.0, 4)), hexc('5a3a2a'), 0, .05), box(M(T(5.6, 1.9, -3), S(.9, 1.8, .9)), hexc('d42a2a'), 0, .1)]
    return o
def lever(on): return [box(M(T(5.6, 2.9, -3), Rz(.7 if not on else -.7), T(0, .7, 0), S(.18, 1.4, .18)), hexc('c0c4cc'), .2, .03), ball(M(T(5.6, 2.9, -3), Rz(.7 if not on else -.7), T(0, 1.45, 0), S(.45)), hexc('ffd23a'), .3)]
def mayor_on_stage(t, mood, frozen=False, on=False):
    s = fz(MAYOR) if frozen else MAYOR
    p = dict(mouth=mood, eyes='wide' if frozen else 'happy', larm=(.1, .05), rarm=(1.2, .5)) if not on else dict(mouth='grin', eyes='happy', larm=(2.6, .3), rarm=(2.6, .3))
    return character(M(T(3.8, 1.0, -3.4), Ry(-.2)), s, p, t) + lever(on)
def kids_room(t): return kitchen(t)

def s_hook(t, d, G):
    sg = t / d; b = sg > .55
    items = street(t)
    if not b:
        items += character(M(T(-1.6, 0, 1.0), Ry(.4)), folk(1), dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(1.4, .4)), t) + character(M(T(1.6, 0, 1.0), Ry(-.4)), folk(2), dict(mouth='grin', eyes='happy', larm=(1.4, .4), rarm=(.1, .05)), t)
        return dict(items=items, cam=fc(2.6, 1.0, sg, 40, 36, 6.2, .1), env=day_env(), ov=[st('RHYMES ONLY', t, .05, size=120, y=300)], cap_y=1600)
    items += character(M(T(0, 0, 1.4)), fz(folk(3)), STIFF, 0.0) + flake(-1.4, 4.2, 2.2, t) + flake(1.5, 3.4, 2.4, t)
    return dict(items=items, cam=fc(1.8, 1.4, sg, 40, 36, 5.8, .1), env=day_env(), ov=[st('OR YOU GET STUCK', t, d * .55, size=100, y=300, bg=(40, 120, 220))], cap_y=1600, shake=.05 if sg < .62 else 0)
def s_wx(t, d, G):
    sg = t / d; b = sg > .5
    items = room(floor=hexc('3a3f4a'), wall=hexc('2a3a6a'), w=24, d=20, h=12) + [box(M(T(0, 5.5, -6), S(11, 6, .2)), hexc('4a8ae0'), .3, .03), ball(M(T(-2.5, 6.6, -5.8), S(1.4, 1.4, .2)), hexc('ffd23a'), .6), ball(M(T(2.2, 5.4, -5.8), S(2.0, 1.2, .2)), WHITE, .3)]
    items += character(M(T(-.5, 0, 1.4), Ry(.2)), WX, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(1.5, .8) if not b else (2.4, .4)), t)
    return dict(items=items, cam=fc(2.0, 1.4, sg, 40, 36, 6.4, .1), env=kenv(), ov=[tag('THE WEATHER', 300, size=84)] + ([st('STAY AWAY', t, d * .5, size=110, y=480)] if b else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .5
    items = shop(t) + till(1.2, -1.6) + character(M(T(1.6, 0, -3.4), Ry(-.2)), folk(6), dict(mouth='flat', eyes=L, larm=(1.2, .5), rarm=(1.2, .5)), t) + character(M(T(-1.6, 0, .8), Ry(.35)), fz(DAD0, .55 if b else 0), STIFF if b else dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(1.3, .3)), t if not b else 0)
    if b: items += flake(-2.6, 5.2, 1.6, t)
    return dict(items=items, cam=fc(3.0, -.6, sg, 41, 38, 6.8, .12), env=kenv(), ov=[tag('DAD', 300, size=90)] if not b else [tag('STUCK SINCE TUESDAY', 300, dark=True, size=70)], cap_y=1600)
def s_gd(t, d, G):
    sg = t / d
    items = kids_room(t) + character(M(T(0, 0, 1.6)), fz(GD), dict(STIFF, rarm=(1.5, .2), rprop=orange), 0.0) + flake(-1.5, 4.6, 2.4, t) + flake(1.6, 3.6, 2.6, t)
    return dict(items=items, cam=fc(1.9, 1.6, sg, 40, 35, 6.0, .1), env=kenv(), ov=[tag('GRANDAD, SINCE 1980', 300, size=74)] + ([bub(fc(1.9, 1.6, sg, 40, 35, 6.0, .1), (0, 5.0, 1.6), 'Pass me an orange...', 'say', 50)] if sg > .45 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d
    items = kids_room(t) + character(M(T(-1.2, 0, 1.6)), fz(GD), dict(STIFF, rarm=(1.5, .2), rprop=orange), 0.0) + character(M(T(1.9, 0, 1.8), Ry(-.6)), NAN0, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.9 + .4 * math.sin(t * 10), .2), rprop=duster), t)
    return dict(items=items, cam=fc(3.0, 1.7, sg, 40, 37, 6.0, .1), env=kenv(), ov=[st('NOTHING RHYMES WITH ORANGE', t, .05, size=66, y=300)] if sg < .5 else [tag('SUNDAYS', 300, size=90)], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .6
    items = classroom(t) + character(M(T(0, 0, 5.0)), MO, dict(mouth='smile' if not b else 'flat', eyes='open' if not b else L, larm=(1.2, -.2), rarm=(1.2, -.2), rprop=note), t)
    return dict(items=items, cam=fc(1.6, 5.0, sg, 40, 35, 4.8, .1), env=class_env(t), ov=[tag('MO, 10', 300, size=90)] if not b else [tag('WORDS SAID: 0', 300, dark=True, size=80)], cap_y=1600)
def s_eve(t, d, G):
    sg = t / d
    items = square(t, False) + mayor_on_stage(t, 'grin') + crowd(t, 14, 0, 6, spread=(9, 2.5), seed=3, dance=0.0, face_to=(3, -4))
    return dict(items=items, cam=cam((1.5, 11.5, 21), (2.5, 4.2, -4), 40), env=nt(), ov=[tag('CHRISTMAS EVE', 300, size=84)] + ([tag('THE BIG SWITCH ON', 420, dark=True, size=64)] if sg > .5 else []), cap_y=1600)
def s_poem(t, d, G):
    sg = t / d; b = sg > .72
    items = square(t, False) + mayor_on_stage(t if not b else 0, 'open' if not b else 'open', frozen=b)
    if b: items += flake(2.5, 5.6, -2.0, t)
    c = cam((3.4, 4.6, 7.5), (3.8, 4.0, -3.4), 36)
    return dict(items=items, cam=c, env=nt() if not b else icy(), ov=[bub(c, (3.8, 6.1, -3.4), 'The tree is green,|the star is...', 'say', 54)] if not b else [st('ORANGE', t, d * .72, size=130, y=300, bg=(255, 140, 26))], cap_y=1600, shake=.06 if .72 < sg < .8 else 0)
def s_dark(t, d, G):
    sg = t / d
    items = square(t, False) + mayor_on_stage(0, 'open', frozen=True) + crowd(t, 16, 0, 6, spread=(9, 2.5), seed=3, dance=0.0, face_to=(3, -4), mood='shock')
    return dict(items=items, cam=cam((1.5, 11.5, 21), (2.5, 4.2, -4), 40), env=icy(), ov=[tag('LIGHTS: OFF', 300, dark=True, size=80)] + ([tag("SANTA: CAN'T FIND US", 430, size=62)] if sg > .45 else []), cap_y=1600)
def s_tries(t, d, G):
    sg = t / d; n = min(2, int(sg * 3.4))
    who = [(NAN0, -1.4), (DAD0, 1.4), (folk(5), 0)][n]
    items = street(t, night=True) + character(M(T(who[1] * 0, 0, 1.4)), fz(who[0], .25 + .2 * n), dict(mouth='open', eyes='wide', larm=(1.4, .5), rarm=(1.4, .5)), t if sg < .85 else 0)
    words = ['DOOR HINGE?', 'PORRIDGE?', 'SPORANGE?']
    ov = [st(words[n], t, n / 3.4 * d, size=110, y=300, bg=(255, 140, 26))] + ([tag('STUCK: 400', 460, dark=True, size=80)] if sg > .82 else [])
    return dict(items=items, cam=fc(1.8, 1.4, sg, 40, 37, 5.6, .1), env=nt() if sg < .82 else icy(), ov=ov, cap_y=1600)
def s_left(t, d, G):
    sg = t / d; x = lerp(-2.0, 2.4, ease(sg))
    items = square(t, False) + mayor_on_stage(0, 'open', frozen=True) + character(M(T(x, 0, 2.8), Ry(1.2)), MO, dict(mouth='flat', eyes=L, walk=1.0, larm=(.1, .05), rarm=(.1, .05), hyaw=-.6), t)
    for i, (xx, zz) in enumerate(((-4.5, -.4), (-1.6, -1.2), (1.2, -.6), (4.2, -1.0), (-3.0, .8))): items += character(M(T(xx, 0, zz), Ry(-.8)), fz(folk(i)), dict(mouth='open', eyes='wide', larm=(1.3, .4), rarm=(1.3, .4)), 0.0)
    return dict(items=items, cam=cam((x * .5, 4.4, 13), (x * .4, 3.0, 2), 40), env=icy(), ov=[tag('ONLY ONE LEFT', 300, size=84)], cap_y=1600)
def s_say(t, d, G):
    sg = t / d; b = sg > .55
    items = square(t, False) + mayor_on_stage(0, 'open', frozen=True) + character(M(T(1.8, 1.0, -2.0), Ry(-.9)), MO, dict(mouth='open' if b else 'flat', talk=1 if b else 0, eyes=L, larm=(.1, .05), rarm=(.1, .05), hyaw=.3), t)
    return dict(items=items, cam=cam((-.5, 4.4, 5.5), (2.6, 3.8, -2.6), 38), env=icy(), ov=[st('LOZENGE', t, d * .55, size=140, y=300, bg=(40, 170, 90))] if b else [], cap_y=1600)
def s_lit(t, d, G):
    sg = t / d; on = sg > .3
    items = square(t, on) + mayor_on_stage(t, 'grin', frozen=not on, on=on) + crowd(t, 16, 0, 6, spread=(9, 2.5), seed=3, dance=1.0 if on else 0.0, face_to=(3, -4), mood='smile' if on else 'shock')
    if on: items += [ball(M(T(-12 + i * 2.2, 9.5 + .6 * math.sin(i), -10), S(.4)), [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)][(i + int(t * 4)) % 4], 1.0) for i in range(12)]
    return dict(items=items, cam=cam((1.5, 11.5, 21), (2.5, 4.2, -4), 40), env=icy() if not on else nt(), ov=([st("IT DOESN'T EVEN RHYME", t, .05, size=70, y=300)] if not on else [st('LIGHTS ON!', t, d * .3, size=130, y=300, bg=(40, 170, 90))]), cap_y=1600, flash=max(0, .4 - abs(sg - .32) * 6))
def s_why(t, d, G):
    sg = t / d
    items = square(t, True) + crowd(t, 14, 0, 4, spread=(8, 2.5), seed=5, dance=1.0, face_to=(0, 9)) + character(M(T(0, 0, 8.6)), MO, dict(mouth='grin', eyes='happy', larm=(2.6, .4), rarm=(2.6, .4), jump=.3 * abs(math.sin(t * 6))), t)
    return dict(items=items, cam=cam((0, 5.2, 18.5), (0, 3.2, 6), 40), env=nt(), ov=[tag('NOBODY TRIES A BAD ONE', 300, size=64)], cap_y=1600)
def s_gd2(t, d, G):
    sg = t / d; b = sg > .45
    items = kids_room(t) + character(M(T(-1.3, 0, 1.6), Ry(.4)), GD, dict(mouth='flat' if not b else 'open', talk=1 if b else 0, eyes=L, larm=(1.5, .2), rarm=(.1, .05), lprop=orange, hyaw=.5), t) + character(M(T(1.8, 0, 1.9), Ry(-.5)), MO, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    c = fc(3.0, 1.7, sg, 40, 37, 5.6, .1)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('FIRST WORDS IN 46 YEARS', 300, size=66)] + ([bub(c, (-1.3, 5.2, 1.6), "Lozenge? That|doesn't even rhyme.", 'say', 48)] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    items = kids_room(t) + character(M(T(-1.3, 0, 1.6), Ry(.3)), GD, dict(mouth='grin', eyes='happy', larm=(1.5, .2), rarm=(.1, .05), lprop=orange), t) + character(M(T(1.8, 0, 1.9), Ry(-.3)), MO, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(3.0, 1.7, sg, 40, 36, 5.6, .1), env=kenv(), ov=[tag('WHAT RHYMES WITH ORANGE?', 300, dark=True, size=62), tag('WRONG ANSWERS ONLY', 410, size=60)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, everything you say has to rhyme. [flat] Or you get stuck.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.55, 'snap', .8))),
    dict(say="[n] The weatherman says, it's cold today. [up] So stay away.", fn=s_wx, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[n] Dad tried to order a sausage. [flat] He's been stuck in the chip shop since Tuesday.", fn=s_dad, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.5, 'snap', .7))),
    dict(say="[n] Grandad's been stuck since nineteen eighty. [flat] He said, pass me an orange.", fn=s_gd, music=.9, pad=.4, sfx=P((.02, 'whoosh', .4), (.45, 'pop', .5))),
    dict(say="[n] Nothing rhymes with orange. [flat] Nan dusts him on Sundays.", fn=s_nan, music=1.0, pad=.4, sfx=P((.02, 'boom', .5), (.5, 'huss', .3))),
    dict(say="[up] Me? I'm Mo. I'm ten. [n] I'm really bad at rhyming. [flat] So I've never said a word.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.6, 'sad_trombone', .35))),
    dict(say="[drama] But on Christmas Eve, the mayor switches on the town lights. [n] With a poem.", fn=s_eve, music=.6, pad=.35, sfx=P((.02, 'whoosh', .5), (.5, 'bong', .5))),
    dict(say="[up] Merry Christmas, one and all! The tree is green, the star is, [flat] orange.", fn=s_poem, music=.4, pad=.6, sfx=P((.72, 'snap', 1.0), (.74, 'boom', .7))),
    dict(say="[n] He's stuck. [fast] The lights won't come on. Santa can't find us.", fn=s_dark, music=.5, pad=.35, sfx=P((.02, 'power_down', .7),)),
    dict(say="[n] Everyone tries. Door hinge. Porridge. Sporange. [flat] Four hundred people. Stuck.", fn=s_tries, music=.9, pad=.4, sfx=P((.02, 'pop', .5), (.3, 'pop', .5), (.6, 'pop', .5), (.82, 'snap', .8))),
    dict(say="[n] I'm the only one left. [drama] And I'm really bad at rhyming.", fn=s_left, music=.5, pad=.45, sfx=P((.02, 'whoosh', .3),)),
    dict(say="[n] So I say the first word I've ever said. [up] Lozenge.", fn=s_say, music=.2, pad=.6, sfx=P((.55, 'boom', .8),)),
    dict(say="[drama] It doesn't even rhyme. [hype] And the lights come on!", fn=s_lit, music=1.2, pad=.4, sfx=P((.3, 'ding', .8), (.32, 'cheer', .8))),
    dict(say="[n] Nobody had ever tried a bad one. [flat] They were all too good at rhyming.", fn=s_why, music=1.1, pad=.35, sfx=P((.02, 'cheer', .5),)),
    dict(say="[n] Grandad's first words in forty six years. [flat] Lozenge? That doesn't even rhyme.", fn=s_gd2, music=1.0, pad=.4, sfx=P((.02, 'ding', .5), (.45, 'pop', .5))),
    dict(say="[n] I know, Grandad. [q] What rhymes with orange? Wrong answers only.", fn=s_end, music=1.0, pad=1.1, sfx=P((.02, 'pop', .5), (.5, 'ding', .4))),
]
