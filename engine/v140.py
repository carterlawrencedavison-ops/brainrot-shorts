"""Short 140 — 'In this town, on Christmas Eve, everyone swaps families. Names out of a hat.' Dad got Mr Hale's house once (he marked his homework); Nan got the vicar's (midnight mass in her slippers); the mayor got the family with nine dogs (still walking them). Ned (10) pulls out his own family every year: nobody else wants them (Grandad snores like a bus, Dad sings in the shower, the whole street knows the words). This year he pulls out a name he's never seen: Santa. The North Pole is perfect (elves wrap his presents, Mrs Claus makes hot chocolate), nobody snores, nobody sings, it's very quiet. At midnight he can't sleep, too quiet. Then a noise like a bus: his whole family walked to the North Pole in their pyjamas, Dad sang the whole way. Santa: 'Are these yours?' 'Yeah. They're mine.' Next Christmas Santa puts his own name in the hat: he wants ours. 'Who would you swap with?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v85 import nightenv
from v94 import lounge_, house
from v90 import cosy
from v109 import MAYOR
from v123 import dg, arm
from v126 import church, room_bed, BEDN, zzz
from v130 import VIC
from lib4 import SANTA, grotto

OUTFILE = 'Short 140 - Family Swap.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1400; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'nine dogs.': '9 dogs.'}
HIGHLIGHT = ['swaps', 'families', 'hat', 'homework', 'nan', 'slippers', 'mayor', 'dogs', 'ned', 'own', 'family', 'snores', 'bus', 'sings', 'words',
             'santa', 'perfect', 'elves', 'chocolate', 'quiet', 'midnight', 'pyjamas', 'sang', 'mine', 'swap', 'name']

NED = dict(skin=SKIN2, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('1a1410'), 'curly'), scale=.82, seed=1401)
NEDPJ = dict(NED, shirt=hexc('7ab0e8'), sleeve=hexc('7ab0e8'), pants=hexc('7ab0e8'), stripe=hexc('2f5fb0'))
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GD = dict(GRANDAD, glasses=None)
def pj(s, c): return dict(s, shirt=hexc(c), sleeve=hexc(c), pants=hexc(c), tie=None, stripe=WHITE)
DADPJ = pj(DAD0, '3aa65a'); MUMPJ = pj(MUM0, 'b07ad8'); NANPJ = pj(NAN0, 'ff9ac0'); GDPJ = pj(GD, 'd8b060')
MRSC = dict(SANTA, beard=None, hair=(hexc('eeeeee'), 'bun'), hat=None, glasses=hexc('8a6a2a'), scale=1.0, seed=1402)
def ELF(i): return dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), pants=hexc('d42a2a'), hair=(hexc('d9a441'), 'flat'), hat=('santa', hexc('2e8b3a')), scale=.5, seed=1410 + i)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def street(t, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + snow(t, (0, 0, 0), 16, 18)
def pole(t): return ground(hexc('eef2f8')) + grotto(0, -4.5, t) + tree_pine(-7, -7, .9, lights=True, t=t, snow=True) + tree_pine(7.5, -8, 1.0, lights=True, t=t, snow=True) + snow(t, (0, 0, 0), 60, 24)
def POLE(): return env(day_env(), sun_col=(1.0, .95, .9))
def tophat(h): return [cyl(M(h, T(0, .1, .5), S(.9, .9, .9)), hexc('1c1c24'), .3), cyl(M(h, T(0, -.35, .5), S(1.3, .08, 1.3)), hexc('1c1c24'), .3)]
def paper(h): return [box(M(h, T(0, .1, .45), Rx(-.9), S(1.1, 1.4, .05)), WHITE, .05, .02), box(M(h, T(.2, .25, .5), Rx(-.9), S(.4, .4, .02)), hexc('d42a2a'))]
def mug(h): return [cyl(M(h, T(0, .0, .45), S(.45, .6, .45)), hexc('d42a2a'), .2), cyl(M(h, T(0, .31, .45), S(.38, .04, .38)), hexc('6a3a14'), .2)]
def present(h): return gift(M(h, T(0, 0, .6), S(.6)), hexc('d42a2a'))
def namecard(txt, col=(20, 20, 30)):
    return ui.drop_shadow(ui.stamp(txt, bg=(255, 255, 255), fg=col, size=110, rot=-3))
CARD_US = namecard('MY FAMILY'); CARD_S = namecard('SANTA', (210, 40, 40)); CARD_N = namecard('NED', (40, 90, 200))

def s_hook(t, d, G):
    sg = t / d
    items = street(t, True) + character(M(T(0, 0, 1.6)), MAYOR, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.5, .3), rprop=tophat), t)
    items += crowd(t, 10, 0, -3.5, spread=(11, 2.5), seed=3, dance=.3, face_to=(0, 8))
    return dict(items=items, cam=fc(2.6, 1.6, sg, 41, 37, 6.8, .1), env=nt(), ov=[st('FAMILY SWAP', t, .1, size=110, y=300, rot=-3)], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d
    items = lounge_(t) + character(M(T(0, 0, 1.6)), DAD0, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.3, .3), rprop=paper), t)
    return dict(items=items, cam=fc(1.5, 1.6, sg, 40, 35, 5.4, .1), env=cosy(t), ov=[tag("DAD: MR HALE'S HOUSE", 300, size=70)] + ([st('MARKED HIS HOMEWORK', t, d * .5, size=70, y=470)] if sg > .5 else []), cap_y=1600)
def slippers(): return [box(M(T(q * .55 - .1, .2, 2.0), S(.6, .4, 1.0)), hexc('ff9ac0'), .1, .15) for q in (-1, 1)]
def s_nan(t, d, G):
    sg = t / d
    items = street(t, True) + church(5.5, 0, -6) + character(M(T(-1.0, 0, 1.6), Ry(.3)), dict(NAN0, shoes=hexc('ff9ac0')), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.2, .2)), t)
    items += character(M(T(1.8, 0, 1.2), Ry(-.4)), VIC, dict(DOWN, mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=fc(2.4, 1.4, sg, 41, 37, 6.4, .1), env=nt(), ov=[tag("NAN: THE VICAR'S", 300, size=80)] + ([st('MIDNIGHT MASS IN SLIPPERS', t, d * .5, size=60, y=470, bg=(220, 90, 150))] if sg > .5 else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; x = lerp(4, -4, sg)
    items = street(t) + character(M(T(x, 0, 1.4), Ry(-math.pi / 2)), MAYOR, dict(walk=1.0, mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.2, .6)), t)
    for i in range(9):
        o, _ = dg(M(T(x - 2.2 - (i % 3) * 1.6, 0, .2 + (i // 3) * 1.1), Ry(-math.pi / 2)), t + i * .3, c=hexc(('c98a4a', '3a2a20', 'e8e0d0')[i % 3]), dk=hexc('2a1a10'), mz=hexc('e8c8a0'), s=.8, walk=1)
        items += o
    return dict(items=items, cam=cam((x - 2.4, 6.0, 20), (x - 2.4, 3.2, 0.8), 44), env=day_env(), ov=[tag('THE MAYOR: 9 DOGS', 300, size=80)], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, True) + character(M(T(0, 0, 1.6)), NED, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.3, .3)), t)
    return dict(items=items, cam=fc(1.3, 1.6, sg, 40, 35, 4.6, .1), env=nt(), ov=[tag('NED, 10', 300, size=90)] + ([(CARD_US, 540, 480, 1.0, pop(t, d * .45) * .8)] if b else []), cap_y=1600)
def s_fam(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t) + arm(-2.0, .4, '4a6a9a', .3) + character(M(T(-2.0, 1.9, .7), Ry(.3)), GD, dict(SIT, mouth='open', eyes='closed', larm=(.5, .1), rarm=(.5, .1)), t)
    items += character(M(T(2.4, 0, 1.2), Ry(-.4)), dict(DAD0, hat=None), dict(mouth='open', talk=1, eyes='closed', larm=(2.4, .5), rarm=(1.3 + .4 * math.sin(t * 6), .4)), t)
    c = fc(3.0, 1.0, sg, 41, 38, 6.6, .1)
    return dict(items=items, cam=c, env=cosy(t), ov=zzz(t, 300, 760) + [st('SNORE: LIKE A BUS', t, .1, size=64, y=300)] + ([st('DAD: SINGING', t, d * .5, size=70, y=470, bg=(40, 140, 80))] if b else []), cap_y=1600)
def s_pull(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t, True) + character(M(T(0, 0, 1.6)), NED, dict(mouth='shock' if b else 'flat', eyes='wide' if b else L, larm=(.1, .05), rarm=(2.4, .3)), t) + crowd(t, 8, 0, -3.5, spread=(10, 2), seed=5, dance=0, face_to=(0, 8))
    return dict(items=items, cam=fc(1.6, 1.6, sg, 40, 35, 5.0, .1), env=nt(), ov=[(CARD_S, 540, 420, 1.0, pop(t, d * .5) * 1.0)] if b else [], cap_y=1600, flash=.4 if .5 < sg < .55 else 0)
def s_pole(t, d, G):
    sg = t / d
    items = pole(t) + character(M(T(-2.6, 0, 1.0), Ry(.4)), SANTA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.2, .4)), t)
    items += character(M(T(2.6, 0, 1.0), Ry(-.4)), MRSC, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.3, .3), rprop=mug), t)
    items += character(M(T(0, 0, 2.2)), NED, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, .3), rprop=present), t)
    for i, x in enumerate((-4.6, 4.6)): items += character(M(T(x, 0, 2.6), Ry(-.15 * x)), ELF(i), dict(mouth='grin', eyes='happy', larm=(1.2, .3), rarm=(1.2, .3), jump=.2 * abs(math.sin(t * 7 + i))), t)
    return dict(items=items, cam=fc(4.4, 1.6, sg, 41, 38, 6.6, .1), env=POLE(), ov=[tag('THE NORTH POLE', 300, size=84)] + ([st('PERFECT', t, d * .5, size=100, y=470, bg=(40, 150, 80))] if sg > .5 else []), cap_y=1600)
def s_quiet(t, d, G):
    sg = t / d
    items = pole(t) + character(M(T(0, 0, 1.6)), NED, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.3, 1.6, sg, 40, 34, 4.6, .1), env=POLE(), ov=[(ui.label_tag('VOLUME: 0', bg=(20, 20, 30), fg=(120, 200, 255), size=80), 540, 300)], cap_y=1600)
def kid_bed(t, s=NEDPJ, mouth='flat', eyes='wide'):
    return room_bed(t) + character(M(T(0, 2.0, -1.6)), s, dict(lleg=-1.5, rleg=-1.5, jump=-1.4, mouth=mouth, eyes=eyes, larm=(.75, -.1), rarm=(.75, -.1)), t) + [box(M(T(0, 2.3, 1.1), S(3.5, .8, 4.0)), hexc('e0564a'), 0, .25)]
def s_bed(t, d, G):
    sg = t / d; b = sg > .55
    items = kid_bed(t, mouth='flat' if not b else 'shock', eyes='tired' if not b else 'wide')
    return dict(items=items, cam=cam((0, 6.6, lerp(13.5, 11.2, ease(sg))), (0, 3.5, -.6), 40), env=BEDN(t), ov=[(ui.label_tag('00:00', bg=(20, 20, 30), fg=(255, 90, 60), size=120), 540, 300)] + ([st('A NOISE LIKE A BUS', t, d * .55, size=72, y=470)] if b else []), cap_y=1600, shake=.05 if b else 0)
def s_walk(t, d, G):
    sg = t / d; x0 = lerp(-3, 1, sg)
    items = pole(t)
    for i, (s, o) in enumerate(((GDPJ, 0), (NANPJ, 2.0), (MUMPJ, 4.0), (DADPJ, 6.0))):
        p = dict(walk=1.0, mouth='open' if s is DADPJ else ('open' if s is GDPJ else 'smile'), eyes='closed' if s is GDPJ else 'happy', larm=(.1, .05), rarm=(.1, .05))
        if s is DADPJ: p.update(talk=1, rarm=(2.4, .5))
        items += character(M(T(x0 - o, 0, 1.6 - .5 * (i % 2)), Ry(math.pi / 2 - .5)), s, p, t)
    c = cam((x0 - 3.0, 5.6, 21), (x0 - 3.0, 3.4, 1.0), 44)
    return dict(items=items, cam=c, env=POLE(), ov=[tag('MY FAMILY. IN PYJAMAS.', 300, size=72)] + ([st('DAD SANG THE WHOLE WAY', t, d * .55, size=62, y=470, bg=(40, 140, 80))] if sg > .55 else []), cap_y=1600)
def s_mine(t, d, G):
    sg = t / d; b = sg > .62
    items = pole(t) + character(M(T(-3.4, 0, .6), Ry(.5)), SANTA, dict(mouth='open' if not b else 'smile', talk=0 if b else 1, eyes=L, larm=(.1, .05), rarm=(1.2, .6)), t)
    items += character(M(T(-.6, 0, 2.2), Ry(-.2)), NEDPJ, dict(mouth='grin' if b else 'flat', eyes='happy' if b else L, larm=(.1, .05), rarm=(2.4, .4) if b else (.1, .05)), t)
    for x, s in ((1.4, GDPJ), (3.0, NANPJ), (4.6, MUMPJ), (6.2, DADPJ)): items += character(M(T(x, 0, 1.0), Ry(-.4)), s, dict(DOWN, mouth='grin', eyes='happy'), t)
    return dict(items=items, cam=fc(4.9, 1.4, sg, 41, 38, 6.4, .1), env=POLE(), ov=[tag('"ARE THESE YOURS?"', 300, size=80)] + ([st("THEY'RE MINE", t, d * .62, size=90, y=470, bg=(40, 150, 80))] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t, True) + character(M(T(0, 0, 1.6)), SANTA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.0, .3), rprop=tophat), t)
    return dict(items=items, cam=fc(1.6, 1.6, sg, 40, 36, 8.4, .1), env=nt(), ov=[tag('NEXT CHRISTMAS', 300, size=84)] + ([(CARD_N, 540, 1380, 1.0, pop(t, d * .5) * .9)] if b else []), cap_y=1600)
def s_q(t, d, G):
    sg = t / d
    items = street(t, True)
    for x, s in ((-3.6, DAD0), (-1.8, MUM0), (0, NED), (1.8, NAN0), (3.6, GD)): items += character(M(T(x, 0, 1.6), Ry(-.1 * x)), s, dict(DOWN, mouth='grin', eyes='happy', jump=.12 * abs(math.sin(t * 5 + x))), t)
    return dict(items=items, cam=fc(4.0, 1.6, sg, 40, 37, 5.6, .1), env=nt(), ov=[tag('WHO WOULD YOU SWAP WITH?', 300, dark=True, size=62)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, on Christmas Eve, everyone swaps families. [flat] Names out of a hat.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.3, 'boom', .7))),
    dict(say="[n] Dad got Mr Hale's house once. [flat] He marked his homework.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[n] Nan got the vicar's. [flat] She did midnight mass in her slippers.", fn=s_nan, music=1.0, pad=.3, sfx=P((.02, 'bong', .4), (.5, 'ding', .5))),
    dict(say="[n] The mayor got the family with nine dogs. [flat] He's still walking them.", fn=s_mayor, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.55, 'sad_trombone', .4))),
    dict(say="[up] Me? I'm Ned. I'm ten. [n] Every year, I pull out my own family. [flat] Nobody else wants them.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.45, 'ding', .5))),
    dict(say="[n] Grandad snores like a bus. Dad sings in the shower. [flat] The whole street knows the words.", fn=s_fam, music=.9, pad=.4, sfx=P((.02, 'thud', .4), (.5, 'scratch', .4))),
    dict(say="[drama] But this year, I pull out a name I've never seen. [up] Santa.", fn=s_pull, music=1.1, pad=.4, sfx=P((.02, 'riser', .5), (.5, 'boom', .8))),
    dict(say="[up] The North Pole is perfect. [n] Elves wrap my presents. Mrs Claus makes hot chocolate.", fn=s_pole, music=1.1, pad=.3, sfx=P((.02, 'whoosh', .4), (.3, 'cheer', .5), (.6, 'ding', .5))),
    dict(say="[n] Nobody snores. Nobody sings. [flat] It's very quiet.", fn=s_quiet, music=.4, pad=.5, sfx=P((.7, 'ding', .3),)),
    dict(say="[drama] At midnight, I can't sleep. [n] Then I hear a noise like a bus.", fn=s_bed, music=.4, pad=.3, sfx=P((.55, 'thud', .7),)),
    dict(say="[up] It's my whole family. They walked to the North Pole. In their pyjamas. [n] Grandad's still asleep. [flat] Dad sang the whole way.", fn=s_walk, music=1.1, pad=.35, sfx=P((.02, 'cheer', .4), (.55, 'ding', .5))),
    dict(say="[n] Santa says, are these yours? [flat] I think about it for a second. [up] Yeah. They're mine.", fn=s_mine, music=1.0, pad=.4, sfx=P((.45, 'cheer', .5),)),
    dict(say="[n] Next Christmas, Santa puts his name in the hat. [flat] He pulls out ours.", fn=s_end, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.5, 'boom', .6))),
    dict(say="[q] Who would you swap with? [flat] Not Santa. He's taken.", fn=s_q, music=1.0, pad=1.2, sfx=P((.02, 'ding', .5),)),
]
