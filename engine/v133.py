"""Short 133 — 'In this town, you're born with your job written on your back.' Dad's says BINS (never missed a Tuesday); Nan's says BINGO (eyes down since 1950); the baby's says BOSS (we all work for him). Kit (10): his says SPARE, nobody knows what it means; Mr Hale keeps him in the cupboard with the spare pens. Christmas Eve the whole town gets the flu. No donkey for the nativity: Kit's the donkey. No star for the town tree: Kit's the star. Nobody to do the bins: he does the bins. Bingo, he calls it; the boss needs a nappy change, he does that too. By midnight he's done every job in town. Christmas morning everyone's better and the mayor asks what spare means: 'It means whatever you need.' Then Dad turns round: under BINS, in tiny writing, it says 'and Kit's dad'. 'What does yours say?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE, classroom, class_env
from v19 import pop
from v53 import church, church_env
from v64 import tag, st, folk, day_env, bub, to_screen
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_, house
from v96 import wbin
from v109 import MAYOR
from v124 import pram
from v95 import SHEEP

OUTFILE = 'Short 133 - My Job Says Spare.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 94; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1330; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'nineteen fifty': '1950', 'Forty seven': '47', 'forty seven': '47'}
HIGHLIGHT = ['job', 'back', 'bins', 'bingo', 'boss', 'kit', 'spare', 'cupboard', 'pens', 'flu', 'donkey', 'star', 'nappy', 'every', 'need', 'dad', 'yours', 'tuesday', '1950']

KIT = dict(skin=SKIN, shirt=hexc('2fb0a0'), sleeve=hexc('2fb0a0'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('c0601c'), 'spiky'), scale=.82, seed=1331)
NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, sleeve=DAD['shirt'], glasses=None); MUM0 = dict(MUM, sleeve=MUM['shirt'])
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def ears(hd): return [box(M(hd, T(q * .45, 1.55, 0), Rz(q * -.25), S(.32, 1.1, .22)), hexc('8a7a6a'), 0, .1) for q in (-1, 1)] + [box(M(hd, T(q * .45, 1.55, .12), Rz(q * -.25), S(.16, .8, .04)), hexc('f0c0c0')) for q in (-1, 1)]
def starhat(hd): return [box(M(hd, T(0, 1.9, 0), Rz(math.pi / 4), S(1.3, 1.3, .3)), (1, .85, .2), 1.0)]
KDON = dict(KIT, shirt=hexc('8a7a6a'), sleeve=hexc('8a7a6a'), stripe=None, head_extra=ears)
KSTAR = dict(KIT, head_extra=starhat)
def back_tag(c, p, txt, size=60, sub=None):
    x, y = to_screen(c, p); o = [(ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), x, y)]
    if sub: o.append((ui.label_tag(sub, bg=(250, 250, 252), fg=(20, 20, 20), size=40), x, y + size * 1.0))
    return o
def patch(x, y, z, s=1.0): return [box(M(T(x, y, z), S(1.5 * s, .9 * s, .06)), hexc('fafafa'), .1, .02)]
def ball_(h): return [ball(M(h, T(0, -.3, .35), S(.45)), hexc('ff4a8a'), .2)]
def pens(x, y, z): return [box(M(T(x + .3 * i - .6, y, z), Rz(.1 * i), S(.12, 1.0, .12)), hexc(('d42a2a', '2f7de0', '3aa65a', 'ffd23a', '9a4fe0')[i]), .1, .02) for i in range(5)]
def street(t, night=False, n=12):
    o = snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)]
    return o + (snow(t, (0, 0, 0), n, 18) if n else [])

def s_hook(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(0, 0, 1.2), Ry(math.pi)), DAD0, dict(DOWN, hyaw=-.6 * ease(sg)), t) + patch(0, 3.3, .6, 1.1)
    c = fc(1.6, 1.2, sg, 40, 34, 5.6, .1)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('YOUR JOB IS ON YOUR BACK', 300, dark=True, size=62)] + back_tag(c, (0, 3.3, .5), 'BINS', 64), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; x = lerp(-2.5, 1.0, ease(sg))
    items = street(t) + character(M(T(x, 0, 1.4), Ry(1.0)), DAD0, dict(mouth='grin', eyes='happy', walk=1.0, larm=(.1, .05), rarm=(1.1, .3)), t) + wbin(M(T(x + 2.4, 0, 1.6), Ry(1.2)), hexc('3a7a3a'), .9)
    return dict(items=items, cam=cam((x * .5 + .6, 4.6, 13), (x * .5 + .6, 3.2, 1.4), 40), env=day_env(), ov=[tag('DAD: BINS', 300, size=90)] + ([st('NEVER MISSED A TUESDAY', t, d * .45, size=70, y=440)] if sg > .45 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d
    items = kitchen(t) + [box(M(T(0, 2.1, 3.4), S(5.4, .3, 2.4)), hexc('8a5a3a'), 0, .1)] + character(M(T(0, .8, 1.3)), NAN0, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(2.4, .2), rprop=ball_), t)
    return dict(items=items, cam=fc(2.0, 2.0, sg, 40, 36, 6.6, .14), env=kenv(), ov=[tag('NAN: BINGO', 300, size=90)] + ([st('EYES DOWN SINCE 1950', t, d * .45, size=70, y=440)] if sg > .45 else []), cap_y=1600)
def s_boss(t, d, G):
    sg = t / d
    items = lounge_(t) + pram(M(T(0, 0, 1.4), Ry(0)), t, 'calm', 1.0) + character(M(T(-3.0, 0, 1.4), Ry(.7), Rx(.35 * ease(sg))), MUM0, dict(DOWN, mouth='flat', eyes=L), t) + character(M(T(3.0, 0, 1.4), Ry(-.7), Rx(.35 * ease(sg))), DAD0, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(3.4, 1.4, sg, 40, 37, 5.8, .1), env=cosy(t), ov=[tag('BABY: BOSS', 300, size=90)], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; turn = ease(min(1, max(0, (sg - .45) / .2)))
    items = street(t) + character(M(T(0, 0, 1.6), Ry(math.pi * (1 - turn))), KIT, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05)), t) + (patch(0, 2.75, 1.08, .9) if turn < .5 else [])
    c = fc(1.3, 1.6, sg, 40, 35, 4.6, .1)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('KIT, 10', 300, size=90)] + (back_tag(c, (0, 2.75, 1.0), 'SPARE', 56) if turn < .5 else [tag('???', 430, dark=True, size=90)]), cap_y=1600)
def s_cup(t, d, G):
    sg = t / d; op = ease(min(1, sg / .3))
    items = classroom(t) + [box(M(T(0, 4.0, -.2), S(4.4, 8.0, .3)), hexc('8a6a4a'), 0, .05), box(M(T(-2.1, 4.0, 2.0), S(.3, 8.0, 4.4)), hexc('8a6a4a'), 0, .05), box(M(T(2.1, 4.0, 2.0), S(.3, 8.0, 4.4)), hexc('8a6a4a'), 0, .05), box(M(T(0, 4.3, 1.6), S(4.0, .2, 3.4)), hexc('a08060'))]
    items += [box(M(T(-2.1, 4.0, 4.2), Ry(-1.9 * op), T(2.1, 0, 0), S(4.2, 8.0, .2)), hexc('a07a50'), 0, .05)]
    items += character(M(T(.4, 0, 1.6)), KIT, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05)), t) + pens(-.6, 5.6, 1.6)
    items += character(M(T(-4.6, 0, 6.2), Ry(.9)), HALE, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.3, .7)), t)
    return dict(items=items, cam=cam((-1.6, 5.0, 15.5), (-1.0, 4.0, 2.4), 40), env=class_env(t), ov=[tag('SPARE PENS', 300, size=80)], cap_y=1600)
def s_flu(t, d, G):
    sg = t / d
    items = lounge_(t) + couch(0, .2, hexc('3f6fb5'))
    for i, (x, s) in enumerate(((-1.7, DAD0), (0, MUM0), (1.7, NAN0))):
        sn = abs(math.sin(t * 4 + i * 2)) > .85
        items += character(M(T(x, 1.95, .5)), s, dict(SIT, mouth='open' if sn else 'sad', eyes='closed' if sn else 'tired', larm=(.4, .1), rarm=(.4, .1), hpitch=-.2 if sn else 0), t)
    items += [box(M(T(0, 2.6, 1.7), S(5.4, .2, 1.8)), hexc('e8c060'), 0, .1)]
    return dict(items=items, cam=fc(2.8, .6, sg, 40, 37, 6.4, .1), env=cosy(t), ov=[tag('CHRISTMAS EVE', 300, size=84)] + ([st('EVERYONE: FLU', t, d * .4, size=100, y=440, bg=(60, 160, 60))] if sg > .4 else []), cap_y=1600)
def s_donkey(t, d, G):
    sg = t / d
    items = church(t) + character(M(T(-1.8, 0, 3.2), Ry(.4)), dict(MUM0, shirt=hexc('3a6ec8'), sleeve=hexc('3a6ec8')), dict(DOWN, mouth='smile', eyes='happy'), t) + character(M(T(1.6, 0, 3.4), Ry(-.4)), KDON, dict(mouth='flat', eyes=L, larm=(1.4, .1), rarm=(1.4, .1), lean=.5, lleg=.3, rleg=-.3), t)
    return dict(items=items, cam=fc(2.6, 3.3, sg, 40, 36, 5.6, .1), env=church_env(t), ov=[tag('NO DONKEY', 300, size=90)] + ([st("I'M THE DONKEY", t, d * .5, size=90, y=440)] if sg > .5 else []), cap_y=1600)
def s_star(t, d, G):
    sg = t / d; up = ease(min(1, sg / .5))
    items = ground(hexc('e8eef6')) + stars(90, 180, t=t) + tree_pine(0, -2, 1.6, lights=True, t=t, snow=True, star=False) + snow(t, (0, 0, 0), 14, 18)
    items += character(M(T(0, lerp(0, 11.6, up), -2 + lerp(3, 0, up))), KSTAR, dict(mouth='grin' if up > .9 else 'flat', eyes='happy' if up > .9 else L, larm=(2.6, .5), rarm=(2.6, .5)), t)
    return dict(items=items, cam=cam((0, lerp(5, 11, up), 18), (0, lerp(4, 12, up), -2), 42), env=nt(), ov=[tag('NO STAR', 300, size=90)] + ([st("I'M THE STAR", t, d * .55, size=100, y=440)] if sg > .55 else []), cap_y=1600)
def s_bins(t, d, G):
    sg = t / d; x = lerp(-3, 3, sg)
    items = street(t, night=True) + character(M(T(x - 1.5, 0, 1.4), Ry(1.2)), KIT, dict(mouth='flat', eyes=L, walk=1.0, larm=(1.2, .2), rarm=(1.2, .2), lean=.3), t) + wbin(M(T(x + .6, 0, 1.4), Ry(1.2), Rz(-.15)), hexc('3a7a3a'), .8)
    return dict(items=items, cam=cam((x * .7, 4.2, 13), (x * .7, 3.0, 1.4), 40), env=nt(), ov=[tag('NO BIN MAN', 300, size=90)], cap_y=1600)
def s_bingo(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = kitchen(t) + [box(M(T(0, 2.1, 3.4), S(5.4, .3, 2.4)), hexc('8a5a3a'), 0, .1)] + character(M(T(0, .8, 1.3)), KIT, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(2.4, .2), rprop=ball_), t)
        return dict(items=items, cam=fc(2.0, 2.0, sg, 40, 36, 6.0, .14), env=kenv(), ov=[tag('BINGO', 300, size=90)], cap_y=1600)
    items = lounge_(t) + pram(M(T(1.4, 0, 1.4), Ry(-.4)), t, 'cry', 1.0) + character(M(T(-1.6, 0, 1.6), Ry(.5)), KIT, dict(mouth='shock', eyes='closed', larm=(1.5, .2), rarm=(1.5, .2), lean=.2), t)
    return dict(items=items, cam=fc(2.8, 1.5, sg, 41, 37, 5.6, .1), env=cosy(t), ov=[tag('THE BOSS: NAPPY', 300, dark=True, size=74)], cap_y=1600)
def s_all(t, d, G):
    sg = t / d; n = int(min(47, 47 * sg / .7))
    hats = [('cap', hexc('d42a2a')), ('beanie', hexc('2f7de0')), ('santa', hexc('d42a2a')), ('headband', hexc('ffd23a')), ('backcap', hexc('3aa65a'))]
    items = street(t, night=True) + character(M(T(0, 0, 1.6)), dict(KIT, hat=hats[int(t * 5) % 5]), dict(mouth='grin', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.4, 1.6, sg, 40, 35, 4.6, .1), env=nt(), ov=[(ui.label_tag('JOBS DONE: %d' % n, bg=(20, 20, 30), fg=(120, 255, 120), size=84), 540, 300)], cap_y=1600)
def s_snooze(t, d, G):
    sg = t / d
    items = street(t, night=True) + wbin(M(T(0, 0, 1.4)), hexc('3a7a3a'), 1.0) + character(M(T(0, 1.4, 1.4)), KIT, dict(mouth='flat', eyes='closed', larm=(.4, .3), rarm=(.4, .3), hroll=.3), t)
    return dict(items=items, cam=fc(1.6, 1.4, sg, 40, 36, 7.2, .1), env=nt(), ov=[(ui.label_tag('04:00', bg=(20, 20, 30), fg=(255, 90, 60), size=110), 540, 300)] + ([(ui.label_tag('Z z z', bg=(20, 20, 30), fg=(255, 255, 255), size=90), 540, 450)] if sg > .5 else []), cap_y=1600)
def s_morning(t, d, G):
    sg = t / d
    items = street(t, n=0) + character(M(T(-1.8, 0, 1.4), Ry(.5)), MAYOR, dict(mouth='open', talk=1 if sg < .7 else 0, eyes=L, larm=(.1, .05), rarm=(1.2, .6), hyaw=.3), t) + character(M(T(1.8, 0, 1.8), Ry(-.5)), KIT, dict(mouth='smile', eyes=L, larm=(.1, .05), rarm=(.1, .05)), t)
    items += crowd(t, 10, 0, -4, spread=(8, 2), seed=7, dance=.3, face_to=(0, 6))
    c = fc(2.8, 1.6, sg, 40, 37, 6.0, .1)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('CHRISTMAS MORNING', 300, size=80)] + ([bub(c, (-1.8, 5.4, 1.4), 'What does|spare mean?', 'say', 50)] if sg > .45 else []), cap_y=1600)
def s_need(t, d, G):
    sg = t / d
    items = street(t, n=0) + character(M(T(0, 0, 2.0)), KIT, dict(mouth='open' if sg < .7 else 'grin', talk=1 if sg < .7 else 0, eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t) + crowd(t, 12, 0, -3.5, spread=(8, 2), seed=7, dance=1.0 if sg > .7 else .3, face_to=(0, 6))
    return dict(items=items, cam=fc(1.6, 2.0, sg, 40, 35, 4.8, .1), env=day_env(), ov=[st('WHATEVER YOU NEED', t, d * .3, size=90, y=300, bg=(40, 170, 90))] if sg > .3 else [], cap_y=1600)
def s_dadback(t, d, G):
    sg = t / d; turn = ease(min(1, sg / .25))
    items = street(t, n=0) + character(M(T(0, 0, 1.2), Ry(math.pi * turn)), DAD0, dict(DOWN, mouth='smile', eyes='happy', hyaw=-.5 * ease((sg - .6) / .3)), t) + (patch(0, 3.3, .6, 1.25) if turn > .5 else [])
    c = fc(1.5, 1.2, sg, 38, 32, 5.6, .1)
    ov = back_tag(c, (0, 3.45, .5), 'BINS', 64, "and Kit's dad" if sg > .55 else None) if turn > .5 else []
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    items = street(t, n=0) + character(M(T(-1.3, 0, 1.4), Ry(.3)), DAD0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t) + character(M(T(1.3, 0, 1.6), Ry(-.3)), KIT, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(2.4, 1.5, sg, 40, 36, 5.6, .1), env=day_env(), ov=[tag('WHAT DOES YOURS SAY?', 300, dark=True, size=66)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, you're born with your job written on your back.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.4, 'boom', .7))),
    dict(say="[n] Dad's says bins. [flat] He's never missed a Tuesday.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.45, 'ding', .5))),
    dict(say="[n] Nan's says bingo. [up] Eyes down since nineteen fifty.", fn=s_nan, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.45, 'ding', .5))),
    dict(say="[n] The baby's says boss. [flat] We all work for him.", fn=s_boss, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.5, 'cash', .5))),
    dict(say="[up] Me? I'm Kit. I'm ten. [n] Mine says spare. [flat] Nobody knows what that means.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.45, 'whoosh', .4), (.7, 'sad_trombone', .3))),
    dict(say="[n] Mr Hale keeps me in the cupboard. [flat] With the spare pens.", fn=s_cup, music=1.0, pad=.4, sfx=P((.02, 'door', .5),)),
    dict(say="[drama] But on Christmas Eve, the whole town gets the flu. [flat] Every single job, off sick.", fn=s_flu, music=.6, pad=.35, sfx=P((.4, 'boom', .6),)),
    dict(say="[n] The nativity's got no donkey. [flat] So I'm the donkey.", fn=s_donkey, music=.9, pad=.3, sfx=P((.02, 'whoosh', .4), (.5, 'pop', .5))),
    dict(say="[n] The town tree's got no star. [up] So I'm the star.", fn=s_star, music=1.0, pad=.3, sfx=P((.02, 'riser', .5), (.55, 'ding', .6))),
    dict(say="[n] Nobody to do the bins. [flat] I do the bins.", fn=s_bins, music=1.0, pad=.3, sfx=P((.02, 'whoosh', .3),)),
    dict(say="[fast] Bingo? I call it. [n] The boss needs a nappy change. [flat] I do that too.", fn=s_bingo, music=1.0, pad=.35, sfx=P((.02, 'ding', .5), (.5, 'buzz', .5))),
    dict(say="[n] By midnight, I've done every job in town.", fn=s_all, music=1.1, pad=.35, sfx=P((.02, 'riser', .4), (.7, 'ding', .6))),
    dict(say="[n] At four in the morning, [flat] I fall asleep in a bin.", fn=s_snooze, music=.5, pad=.5, sfx=P((.5, 'huss', .4),)),
    dict(say="[drama] On Christmas morning, everyone's better. [n] The mayor asks what spare actually means.", fn=s_morning, music=.6, pad=.35, sfx=P((.02, 'ding', .4),)),
    dict(say="[n] I say, it means, [up] whatever you need. [n] The whole town claps. [flat] Even the boss.", fn=s_need, music=1.1, pad=.4, sfx=P((.3, 'boom', .6), (.7, 'cheer', .6))),
    dict(say="[n] Then Dad turns round. [n] Under bins, in tiny writing, it says, [flat] and Kit's dad.", fn=s_dadback, music=.5, pad=.7, sfx=P((.02, 'whoosh', .4), (.6, 'ding', .5))),
    dict(say="[n] Mine still says spare. [q] What does yours say?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5),)),
]
