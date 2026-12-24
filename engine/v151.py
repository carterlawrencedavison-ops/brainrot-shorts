"""Short 151 — 'In this town, the oldest person picks what's on telly. Every telly.' It's been snooker since 1987; even the big screen in the town square shows snooker; Dad has fallen asleep in front of it every night for thirty years ('resting my eyes'). Lola (10) has never seen a cartoon. The oldest person in town is Mr Pickles, 104, and he's got the remote. Christmas Eve the whole town goes round to beg for the Christmas film: the mayor brings a cake, Nan brings a kiss, he shuts the door. So Lola goes round with nothing and just sits and watches the snooker with him. 'Who are we cheering for?' 'Whoever Margaret liked.' Margaret was his wife; she loved snooker, and he keeps it on so the house isn't so quiet. Lola says she'll come round every Thursday for the snooker; he hands her the remote. First time since 1987, every telly in town changes: cartoons. Mr Pickles laughs so hard his teeth fall out, and Dad stays awake for the whole thing. Every Thursday they still watch the snooker. 'What would you put on every telly in town?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import DAD, MUM, NAN, lounge
from v19 import pop
from v64 import tag, st
from v85 import nightenv
from v101 import OLD
from v109 import MAYOR
from v120 import cake
from v123 import arm
from v129 import face
from v132 import square, street
from v144 import sofa
from v145 import fc, nt

OUTFILE = 'Short 151 - Oldest Picks The Telly.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1510; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'nineteen eighty seven.': '1987.', 'nineteen eighty seven,': '1987,', 'thirty years.': '30 years.', 'A hundred and four.': '104.'}
HIGHLIGHT = ['oldest', 'telly', 'snooker', 'screen', 'asleep', 'eyes', 'lola', 'cartoon', 'pickles', 'remote', 'beg', 'cake', 'kiss', 'door', 'nothing',
             'margaret', 'wife', 'quiet', 'thursday', 'cartoons', 'teeth', 'awake']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
WALT = dict(OLD, shirt=hexc('7a6a5a'), sleeve=hexc('7a6a5a'), seed=1511)
LOLA = dict(skin=SKIN3, shirt=hexc('d94c8a'), sleeve=hexc('d94c8a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('1a1210'), 'bun'), scale=.8, seed=1512)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def remote(h): return [box(M(h, T(0, -.3, .45), S(.35, .9, .2)), hexc('1a1a1e'), .1, .05), box(M(h, T(0, -.05, .56), S(.14, .14, .05)), hexc('d42a2a'), .5, 0)]
def screen(x, y, z, w, h, mode, t=0.0):
    o = [box(M(T(x, y, z), S(w + .5, h + .5, .4)), hexc('111114'), 0, .1)]
    if mode == 'snooker':
        o += [box(M(T(x, y, z + .21), S(w, h, .02)), hexc('1f7a3a'), .7, 0), box(M(T(x, y - h * .48, z + .22), S(w, h * .06, .02)), hexc('5a3a22'), .3, 0)]
        k = w / 8.0
        for i in range(4):
            for j in range(i + 1): o.append(ball(M(T(x + k * (1.5 + i * .42), y + k * (j - i / 2) * .5, z + .3), S(.22 * k)), hexc('d42a2a'), .5))
        for c, px, py in (('f4f4f4', -2.4, -.6), ('111111', 2.9, .9), ('e8b830', -1.6, 1.2), ('2f6fd0', .2, -.2), ('ff7ab0', 1.0, .4)): o.append(ball(M(T(x + k * px, y + k * py, z + .3), S(.22 * k)), hexc(c), .5))
        o.append(box(M(T(x - k * 3.2, y - k * 1.0, z + .3), Rz(.35), S(k * 3.2, .07 * k, .05)), hexc('d8b070'), .4, 0))
    else:
        cols = ('ff7ab0', '7ad0ff', 'ffd23a', 'a0f070'); c = cols[int(t * 2) % 4]
        o += [box(M(T(x, y, z + .21), S(w, h, .02)), hexc(c), .8, 0), ball(M(T(x, y + .1 * math.sin(t * 8), z + .6), S(h * .32)), hexc('ffd23a'), .5)]
        o += face(M(T(x, y + .1 * math.sin(t * 8), z + .6 + h * .3), S(h * .28)), 1.0, 'grin', t)
        o += [box(M(T(x + w * .35, y + h * .3, z + .3), Rz(t * 2), S(h * .16)), WHITE, .9, 0), box(M(T(x - w * .36, y - h * .25, z + .3), Rz(-t * 2), S(h * .13)), hexc('d42a2a'), .9, 0)]
    return o
def bigscreen(t, mode): return screen(4.2, 7.2, -9, 9, 5.4, mode, t) + [box(M(T(4.2 + q * 4.4, 2.3, -9.2), S(.4, 4.6, .4)), hexc('2a2a30')) for q in (-1, 1)]
def oldroom(t): return lounge(t, tree=False) + [box(M(T(-6, 2.2, -10.5), S(1.6, 2.0, .2)), hexc('c8a070'), 0, .05), box(M(T(-6, 2.2, -10.35), S(1.3, 1.7, .05)), hexc('e8d8c0'), 0, 0)]
def walt(t, pose, x=0.0, z=1.4, yaw=0.0):
    return arm(x, z - .2, '6a3a2a', yaw) + character(M(T(x, 0, z), Ry(yaw)), WALT, dict(SIT, **pose), t)
def lola_chair(t, pose, x=2.6, z=1.4, yaw=-.25):
    return arm(x, z - .2, '3a5a8a', yaw) + character(M(T(x, 0, z), Ry(yaw)), LOLA, dict(SIT, **pose), t)

def s_hook(t, d, G):
    sg = t / d; b = sg > .55; items = lounge(t) + sofa(0, 1.2)
    for x, s in ((-1.6, DAD0), (1.6, MUM0)): items += character(M(T(x, 0, 1.4)), s, dict(SIT, **DOWN, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 4.6, .1), env=lenv(), ov=[st('THE OLDEST PICKS THE TELLY', t, .05, size=66, y=300, rot=-3)] + ([st('EVERY TELLY', t, d * .55, size=100, y=450, bg=(40, 120, 220))] if b else []), cap_y=1600)
def s_snk(t, d, G):
    sg = t / d; items = lounge(t) + screen(0, 3.6, 0, 8, 4.5, 'snooker', t)
    return dict(items=items, cam=cam((0, 3.8, lerp(13, 11, ease(sg))), (0, 3.4, 0), 40), env=lenv(), ov=[tag('SNOOKER SINCE 1987', 300, size=80)], cap_y=1600)
def s_square(t, d, G):
    sg = t / d; items = square(t, True, False) + bigscreen(t, 'snooker')
    for i, x in enumerate((-3.2, -.4, 2.4)): items += character(M(T(x, 0, 3.0 - .3 * i), Ry(.1)), dict(OLD if i == 9 else DAD0, shirt=hexc(('e64c4c', '57c25a', 'f0b429')[i]), sleeve=hexc(('e64c4c', '57c25a', 'f0b429')[i]), seed=1520 + i), dict(DOWN, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=cam((1.5, 8.0, 27), (2.0, 5.0, -3), 44), env=nt(), ov=[tag('THE TOWN SQUARE', 300, size=90, dark=True)] + ([st('SNOOKER', t, d * .5, size=110, y=460, bg=(40, 140, 70))] if sg > .5 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = lounge(t) + sofa(0, 1.2) + character(M(T(0, 0, 1.4)), DAD0, dict(SIT, mouth='open', eyes='closed', larm=(.1, .1), rarm=(.1, .1), lean=-.15, hpitch=-.2), t)
    zz = (ui.stamp('Z z z', bg=(40, 60, 120), fg=(255, 255, 255), size=70, rot=-8), 720, 520, 1.0, .9 + .1 * math.sin(t * 3))
    return dict(items=items, cam=fc(1.8, 1.4, sg, 40, 36, 4.2, .1), env=lenv(), ov=[tag('DAD, EVERY NIGHT, 30 YEARS', 300, size=64), zz] + ([st('"RESTING MY EYES"', t, d * .55, size=74, y=700, bg=(40, 120, 220))] if sg > .55 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), LOLA, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.3, 2.6, sg, 40, 35, 4.0, .1), env=lenv(), ov=[tag('LOLA, 10', 300, size=100)] + ([st('NEVER SEEN A CARTOON', t, d * .45, size=72, y=460, bg=(90, 90, 100))] if sg > .45 else []), cap_y=1600)
def s_walt(t, d, G):
    sg = t / d; items = oldroom(t) + walt(t, dict(mouth='flat', eyes='tired', larm=(.3, .1), rarm=(1.0, .2), rprop=remote))
    return dict(items=items, cam=fc(1.6, 1.4, sg, 40, 36, 4.4, .1), env=lenv(), ov=[tag('MR PICKLES, 104', 300, size=96)] + ([st("HE'S GOT THE REMOTE", t, d * .5, size=76, y=460)] if sg > .5 else []), cap_y=1600)
def s_beg(t, d, G):
    sg = t / d; items = street(t, True, 14)
    for i in range(7):
        x = -6 + i * 2.0; z = -6 + (i % 2) * 1.5; s = dict(DAD0 if i == 3 else MUM0, shirt=hexc(('e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5')[i]), sleeve=hexc(('e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5')[i]), seed=1530 + i)
        items += character(M(T(x, 0, z + 4)), s, dict(mouth='open', eyes='wide', larm=(1.3 + .3 * math.sin(t * 7 + i), 1.0), rarm=(1.3 + .3 * math.sin(t * 7 + i + 1), 1.0)), t)
    return dict(items=items, cam=cam((0, 7.5, 21), (0, 3.4, -3), 44), env=nt(), ov=[st('CHRISTMAS EVE', t, .05, size=96, y=300, bg=(20, 20, 30))] + ([tag('THE CHRISTMAS FILM. PLEASE.', 460, size=64, dark=True)] if sg > .4 else []), cap_y=1600)
def s_cake(t, d, G):
    sg = t / d; k = min(2, int(sg * 3)); items = oldroom(t) + walt(t, dict(mouth='flat' if k < 2 else 'sad', eyes='tired', larm=(.3, .1), rarm=(1.0, .2), rprop=remote), -1.6, 1.4, .3)
    if k == 0: items += character(M(T(2.0, 0, 2.6), Ry(-.5)), MAYOR, dict(mouth='grin', eyes='happy', larm=(1.3, .1), rarm=(1.3, .1)), t) + cake(M(T(.3, 1.6, 3.4)), True, t) + [box(M(T(.3, .8, 3.4), S(1.4, 1.6, 1.4)), hexc('5a3a22'), 0, .05)]
    elif k == 1: items += character(M(T(2.0, 0, 2.6), Ry(-.5)), NAN0, dict(mouth='smile', eyes='closed', lean=.15, larm=(.1, .05), rarm=(.1, .05)), t)
    lab = ['THE MAYOR: A CAKE', 'NAN: A KISS', 'NO.'][k]
    return dict(items=items, cam=fc(3.6, 2.0, sg, 40, 36, 4.8, .1), env=lenv(), ov=[st(lab, t, k * d / 3, size=84 if k < 2 else 150, y=300, bg=(40, 120, 220) if k < 2 else (20, 20, 30))], cap_y=1600)
def s_sit(t, d, G):
    sg = t / d; items = oldroom(t) + walt(t, dict(mouth='flat', eyes='tired', larm=(.3, .1), rarm=(1.0, .2), rprop=remote), -1.6, 1.4, .25) + lola_chair(t, dict(DOWN, mouth='flat', eyes=L), 1.8, 1.4, -.25)
    return dict(items=items, cam=fc(2.7, 1.4, sg, 40, 36, 3.6, .1), env=lenv(), ov=[tag('WITH NOTHING', 300, size=100)] + ([st('JUST SNOOKER', t, d * .5, size=86, y=460, bg=(40, 140, 70))] if sg > .5 else []), cap_y=1600)
def s_who(t, d, G):
    sg = t / d; b = sg > .3; items = oldroom(t) + walt(t, dict(mouth='smile' if b else 'flat', talk=1 if .3 < sg < .6 else 0, eyes=L, larm=(.3, .1), rarm=(1.0, .2), rprop=remote), -1.6, 1.4, .25) + lola_chair(t, dict(DOWN, mouth='open' if not b else 'flat', eyes=L, hyaw=-.4), 1.8, 1.4, -.25)
    return dict(items=items, cam=fc(2.7, 1.4, sg, 38, 34, 3.6, .1), env=lenv(), ov=[(ui.stamp('"WHOEVER MARGARET LIKED"', bg=(255, 255, 255), fg=(20, 20, 20), size=60, rot=0), 540, 320, 1.0, pop(t, d * .3))] if b else [], cap_y=1600, vig=.3 if sg > .65 else 0)
def s_why(t, d, G):
    sg = t / d; items = oldroom(t) + walt(t, dict(mouth='sad', eyes='tired', larm=(.3, .1), rarm=(1.0, .2), rprop=remote), 0, 1.4)
    return dict(items=items, cam=fc(1.2, 1.4, sg, 36, 32, 4.0, .1), env=lenv(), ov=[tag('SHE LOVED SNOOKER', 300, size=90)] + ([tag('SO IT IS NEVER QUIET', 440, size=70, dark=True)] if sg > .45 else []), cap_y=1600, vig=.45)
def s_thu(t, d, G):
    sg = t / d; b = sg > .55
    items = oldroom(t) + walt(t, dict(mouth='smile', eyes='happy', larm=(.3, .1), rarm=(1.0 if not b else 1.4, .2), rprop=None if b else remote), -1.6, 1.4, .25) + lola_chair(t, dict(mouth='grin' if b else 'smile', eyes='happy', larm=(.1, .05), rarm=(1.4, .3) if b else (.1, .05), rprop=remote if b else None), 1.8, 1.4, -.25)
    return dict(items=items, cam=fc(2.7, 1.4, sg, 40, 36, 3.6, .1), env=lenv(), ov=[st('EVERY THURSDAY', t, .05, size=96, y=300, bg=(40, 140, 70))] + ([tag('HE HANDS ME THE REMOTE', 460, size=66)] if b else []), cap_y=1600)
def s_change(t, d, G):
    sg = t / d; b = sg > .45; items = square(t, True, False) + bigscreen(t, 'cartoon' if b else 'snooker')
    for i, x in enumerate((-3.2, -.4, 2.4)):
        s = dict(DAD0, shirt=hexc(('e64c4c', '57c25a', 'f0b429')[i]), sleeve=hexc(('e64c4c', '57c25a', 'f0b429')[i]), seed=1520 + i)
        items += character(M(T(x, 0, 3.0 - .3 * i), Ry(.1)), s, dict(mouth='grin' if b else 'flat', eyes='happy' if b else 'tired', larm=(1.4, 1.1) if b else (.1, .05), rarm=(1.4, 1.1) if b else (.1, .05), jump=.4 * abs(math.sin(t * 7 + i)) if b else 0), t)
    return dict(items=items, cam=cam((1.5, 8.0, 27), (2.0, 5.0, -3), 44), env=nt(), ov=[st('FIRST TIME SINCE 1987', t, .05, size=76, y=300, bg=(20, 20, 30))] + ([st('CARTOONS!', t, d * .45, size=120, y=460, bg=(255, 90, 160))] if b else []), cap_y=1600, flash=max(0, .4 - abs(t - d * .45)) * 1.2, flash_col=(1, 1, 1))
def s_laugh(t, d, G):
    sg = t / d
    if sg < .55:
        items = oldroom(t) + walt(t, dict(mouth='open', eyes='happy', larm=(1.8, .6), rarm=(1.8, .6), jump=-.7 + .12 * abs(math.sin(t * 12))), 0, 1.4)
        y = max(.1, 2.9 - 9 * max(0, sg - .2) ** 2 * 6); items += [box(M(T(0, y, 2.6), S(.9, .35, .4)), WHITE, .2, .1)]
        return dict(items=items, cam=fc(1.4, 1.4, sg, 38, 34, 4.2, .1), env=lenv(), ov=[tag('MR PICKLES', 300, size=96)] + ([st('TEETH: OUT', t, d * .28, size=96, y=460)] if sg > .28 else []), cap_y=1600, shake=.03)
    items = lounge(t) + sofa(0, 1.2) + character(M(T(0, 0, 1.4)), DAD0, dict(SIT, **DOWN, mouth='grin', eyes='wide'), t)
    return dict(items=items, cam=fc(1.8, 1.4, sg, 40, 36, 4.2, .1), env=lenv(), ov=[st('DAD: AWAKE', t, d * .55, size=110, y=300, bg=(40, 150, 80))], cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = oldroom(t) + screen(0, 3.8, -5.5, 6, 3.4, 'snooker', t) + walt(t, dict(mouth='smile', eyes='happy', larm=(.3, .1), rarm=(.3, .1)), -2.2, 1.6, .2) + lola_chair(t, dict(DOWN, mouth='smile', eyes='happy'), 2.2, 1.6, -.2)
    return dict(items=items, cam=cam((0, 6.5, 20.5), (0, 3.2, -1), 44), env=lenv(), ov=[tag('EVERY THURSDAY', 300, size=96)] + ([tag('WHAT WOULD YOU PUT ON EVERY TELLY?', 440, size=46, dark=True)] if sg > .4 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, the oldest person picks what's on telly. [flat] Every telly.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.55, 'boom', .5))),
    dict(say="[n] It's been snooker since nineteen eighty seven.", fn=s_snk, music=1.0, pad=.3, sfx=P((.1, 'pop', .5), (.6, 'thud', .4))),
    dict(say="[n] The big screen in the town square? [flat] Snooker.", fn=s_square, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.5, 'sad_trombone', .4))),
    dict(say="[n] Dad's fallen asleep in front of it every night for thirty years. [flat] He says he's resting his eyes.", fn=s_dad, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.55, 'ding', .4))),
    dict(say="[up] Me? I'm Lola. I'm ten. [flat] I've never seen a cartoon. Not one.", fn=s_me, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.45, 'thud', .4))),
    dict(say="[n] The oldest person in town is Mr Pickles. A hundred and four. [flat] He's got the remote.", fn=s_walt, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.5, 'boom', .4))),
    dict(say="[drama] On Christmas Eve, the whole town goes round to beg for the Christmas film.", fn=s_beg, music=1.1, pad=.3, sfx=P((.02, 'riser', .4), (.4, 'cheer', .4))),
    dict(say="[n] The mayor brings a cake. Nan brings a kiss. [flat] He shuts the door.", fn=s_cake, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.33, 'pop', .4), (.67, 'door', .7))),
    dict(say="[n] So I go round, with nothing. [flat] And I just sit, and watch the snooker with him.", fn=s_sit, music=.6, pad=.4, sfx=P((.02, 'door', .4),)),
    dict(say="[q] Who are we cheering for? [n] He says, whoever Margaret liked. [whisper] Margaret was his wife.", fn=s_who, music=.4, pad=.5, sfx=P((.3, 'ding', .3),)),
    dict(say="[sad] She loved snooker. [n] He keeps it on, so the house isn't so quiet.", fn=s_why, music=.4, pad=.5, sfx=P((.1, 'riser', .2),)),
    dict(say="[n] So I say I'll come round every Thursday. For the snooker. [up] He hands me the remote.", fn=s_thu, music=.8, pad=.35, sfx=P((.55, 'ding', .6),)),
    dict(say="[up] For the first time since nineteen eighty seven, every telly in town changes. [hype] Cartoons!", fn=s_change, music=1.2, pad=.3, sfx=P((.45, 'boom', .6), (.5, 'cheer', .6))),
    dict(say="[n] Mr Pickles laughs so hard his teeth fall out. [flat] And Dad stays awake for the whole thing.", fn=s_laugh, music=1.1, pad=.35, sfx=P((.28, 'thud', .5), (.55, 'pop', .5))),
    dict(say="[n] Every Thursday, we still watch the snooker. [q] What would you put on every telly in town?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .4), (.4, 'pop', .4))),
]
