"""Short 166 — 'In this town, you're as tall as the number of friends you've got.' Brad from Year Six has forty friends (ducks to get into school); the mayor has a thousand (pigeons live in his hair); Grandad joined Facebook: four thousand friends, never met any of them, sleeps in the garden. Otto (10) has zero friends: the size of a mug; Mum carries him to school in her pocket. Then the Wi-Fi goes down, the whole town: Grandad's four thousand friends, gone, he's the size of a mug too. The mayor shrinks, Brad shrinks: turns out most of them weren't real friends. Now the pigeons are bigger than the mayor. Everyone's Otto's size, so Otto does the one thing he's never done: he says hi. Grandad says hi back: they both grow a foot. By teatime the whole town's saying hi, everyone's back to normal; except Brad, he's still looking for the Wi-Fi. 'How tall would you be?' ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
NAN = dict(NAN, sleeve=NAN['shirt'])
from v17 import HALE
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v109 import MAYOR, pig
from v125 import mug
from v126 import street as street126
from v145 import fc
from v164 import kitchen_tbl
from v108 import phone
from v94 import house

OUTFILE = 'Short 166 - As Tall As Your Friends.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1660; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'forty friends.': '40 friends.', 'a thousand.': 'a 1,000.', 'Four thousand friends.': '4,000 friends.', 'four thousand of': '4,000 of', 'Three of them': '3 of them', "four thousand friends?": '4,000 friends?', "I'm ten.": "I'm 10.", 'Zero friends.': '0 friends.'}
HIGHLIGHT = ['tall', 'friends', "you've", 'brad', 'duck', 'mayor', 'pigeons', 'hair.', 'facebook.', 'met', 'garden.', 'otto.', 'zero', 'mug.', 'pocket.', 'wi-fi', 'gone.',
             'shrinks.', 'real', 'bigger', 'hi.', 'foot.', 'teatime,', 'normal.', 'except', 'be?']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt'])
GRAN = dict(GRANDAD, glasses=None, shirt=hexc('3a7a5a'), sleeve=hexc('3a7a5a'))
OTTO = dict(skin=SKIN, shirt=hexc('f0c020'), sleeve=hexc('f0c020'), stripe=hexc('2a2a30'), pants=hexc('2f3a4a'), hair=(hexc('c86a2a'), 'spiky'), glasses=hexc('2a2a30'), scale=.8, seed=1661)
BRAD = dict(skin=SKIN2, shirt=hexc('2e6ad0'), sleeve=hexc('2e6ad0'), pants=hexc('2a2a30'), hair=(hexc('e8c050'), 'flat'), hat=('backcap', hexc('d42a2a')), scale=.8, seed=1662)
BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); RED = (212, 42, 42)
def sc(sty, k): return dict(sty, scale=k)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def kenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def street(t, n=0): return street126(t, n=n)
def school(x, z): return building(x, z, 12, 6.5, 6, hexc('a85a48'), seed=4) + [box(M(T(x, 7.2, z + 3.05), S(6, 1.0, .1)), WHITE, 0, 0)]
def tiny(x, y, z, sty, pose, t, k=.2, yaw=0.0): return character(M(T(x, y, z), Ry(yaw)), sc(sty, k), pose, t)
def height_ov(n, y=440, bg=BLUE, size=90, t=0, t0=0): return st(n, t, t0, size=size, y=y, bg=bg)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = street(t)
    for i, (x, sty, k) in enumerate(((-4.2, MAYOR, 1.9), (-1.4, DAD0, 1.1), (1.2, BRAD, 1.3), (3.4, OTTO, .25), (5.0, GRAN, 1.6))):
        items += character(M(T(x, 0, 1.0), Ry(-.05 * x)), sc(sty, k), P_(mouth='smile' if i != 3 else 'flat', eyes='happy' if i != 3 else 'wide'), t)
    ov = [st('TALL = FRIENDS', t, .05, size=110, y=300, rot=-3, bg=RED)]
    return dict(items=items, cam=frame_cam([(-5, 0, 1), (5.6, 0, 1)], (0, .1, 1), fov=lerp(40, 36, ease(sg)), margin=1.0, height=13), env=day_env(), ov=ov, cap_y=1600)
def s_brad(t, d, G):
    sg = t / d; items = street(t) + school(0, -4) + character(M(T(1.6, 0, 1.4), Ry(-.2)), sc(BRAD, 2.1), P_(mouth='grin', eyes='happy', lean=.35 * ease(min(1, sg * 1.5)), hpitch=.2), t) + character(M(T(-2.6, 0, 1.8), Ry(.3)), HALE, P_(mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=frame_cam([(-5, 0, -1), (5, 0, 1.4)], (0, .12, 1), fov=40, margin=1.0, height=21), env=day_env(), ov=[tag('BRAD, YEAR 6', 300, size=96), st('40 FRIENDS', t, .2, size=100, y=440, bg=BLUE)] + ([tag('HAS TO DUCK', 590, size=84)] if sg > .5 else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; k = 3.2; items = street(t) + character(M(T(0, 0, 0)), sc(MAYOR, k), P_(mouth='smile', eyes='happy', rarm=(1.8, .3)), t) + character(M(T(4.2, 0, 2.0), Ry(-.4)), DAD0, P_(mouth='shock', eyes='wide', hpitch=-.4), t)
    for i, (x, y) in enumerate(((-2.4, 3.55 * k), (0, 5.6 * k), (2.4, 3.55 * k))): items += pig(M(T(x, y, .3), Ry(.4 * math.sin(t + i)), S(1.6)), t, seed=i, flap=1.0 if i == 1 and sg > .5 else 0)
    return dict(items=items, cam=frame_cam([(-4, 0, 0), (4, 0, 0)], (0, .2, 1), fov=40, margin=1.0, height=(4.85 * k + 2.4) * 1.9), env=day_env(), ov=[tag('THE MAYOR', 300, size=96), st('1,000 FRIENDS', t, .2, size=96, y=440, bg=GOLD)] + ([st('PIGEONS IN HIS HAIR', t, d * .5, size=70, y=590, bg=(120, 120, 140))] if sg > .5 else []), cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; k = 2.6
    items = snowy_garden(t) + [i for i in house(-3, -10, 5.8, 6.6, 'a85a48', lit=False)] + character(M(T(3.0, 0, -2.0), Ry(-.3)), sc(GRAN, k), P_(mouth='smile', eyes='open', larm=(1.6, .3), lprop=phone, hpitch=.25), t)
    return dict(items=items, cam=frame_cam([(-5, 0, -4), (5, 0, -2)], (0, .15, 1), fov=40, margin=1.0, height=(4.85 * k + 1) * 1.8), env=day_env(), ov=[tag('GRANDAD', 300, size=96), st('4,000 FRIENDS', t, .2, size=96, y=440, bg=BLUE)] + ([st('NEVER MET ANY', t, d * .55, size=84, y=590, bg=RED)] if sg > .55 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = lounge(t, tree=False) + kitchen_tbl() + mug(M(T(1.0, 3.05, 3.4))) + tiny(-.3, 3.05, 3.8, OTTO, P_(mouth='flat', eyes='wide', rarm=(2.0, .3)), t, .22)
    return dict(items=items, cam=frame_cam([(-1.2, 3.05, 3.8), (1.4, 3.05, 3.6)], (0, .1, 1), fov=36, margin=1.2, height=1.4), env=kenv(), ov=[tag('OTTO, 10', 300, size=100), st('0 FRIENDS', t, .25, size=100, y=440, bg=RED)] + ([tag('SIZE OF A MUG', 590, size=84)] if sg > .5 else []), cap_y=1600)
def s_pocket(t, d, G):
    sg = t / d; items = street(t) + character(M(T(0, 0, 2.0)), MUM0, P_(mouth='smile', eyes='happy', larm=(1.3, .5), lprop=lambda h: character(M(h, T(0, -.4, .5)), sc(OTTO, .2), P_(mouth='flat', eyes='open', rarm=(1.6, .3)), t), walk=t * 3), t)
    return dict(items=items, cam=fc(1.6, 2.0, sg, 38, 30, 4.8, .1), env=day_env(), ov=[tag("MUM'S POCKET", 300, size=96)], cap_y=1600)
def s_wifi(t, d, G):
    sg = t / d; b = sg > .45; items = lounge(t) + [box(M(T(0, 1.0, 1.0), S(2.2, .4, 1.4)), WHITE, .2, .1)] + [box(M(T(q * .7, 1.7, 1.0), S(.1, 1.0, .1)), WHITE) for q in (-1, 1)]
    items += [ball(M(T(-.5 + .25 * i, 1.25, 1.72), S(.12)), (0.2, 1, .3) if not b else (1, .1, .1), 1.0) for i in range(5)]
    return dict(items=items, cam=fc(1.2, 1.0, sg, 34, 28, 2.0, .05), env=kenv(), ov=[st('WI-FI DOWN', t, .1, size=120, y=300, bg=RED)] + ([tag('THE WHOLE TOWN', 450, size=90)] if b else []), cap_y=1600, shake=.08 if b else 0, flash=.2 if abs(sg - .45) < .03 else 0, flash_col=(1, .2, .2))
def s_shrink(t, d, G):
    sg = t / d; k = lerp(2.6, .22, ease(min(1, max(0, (sg - .2) / .5))))
    items = snowy_garden(t) + character(M(T(0, 0, 1.5)), sc(GRAN, k), P_(mouth='shock', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)), t)
    h = max(1.4, 4.85 * k + .6)
    return dict(items=items, cam=frame_cam([(-1, 0, 1.5), (1, 0, 1.5)], (0, .15, 1), fov=40, margin=1.3, height=h), env=day_env(), ov=[st('4,000 FRIENDS', t, .05, size=96, y=300, bg=BLUE)] + ([st('GONE', t, d * .45, size=150, y=450, bg=RED)] if sg > .45 else []), cap_y=1600)
def s_town(t, d, G):
    sg = t / d; items = street(t); ph = 0 if sg < .3 else 1
    k1 = lerp(3.2, .3, ease(min(1, sg / .3))); k2 = lerp(2.1, .3, ease(min(1, max(0, (sg - .3) / .3))))
    items += character(M(T(-1.2, 0, 1.0)), sc(MAYOR, k1), P_(mouth='shock', eyes='wide'), t) + character(M(T(1.2, 0, 1.0)), sc(BRAD, k2 if sg > .3 else 2.1), P_(mouth='shock', eyes='wide'), t)
    hh = 4.85 * max(k1, k2 if sg > .3 else 2.1) + .5
    return dict(items=items, cam=frame_cam([(-2, 0, 1), (2, 0, 1)], (0, .15, 1), fov=40, margin=1.2, height=max(2.0, hh)), env=day_env(), ov=[st('MAYOR: SHRINKS', t, .05, size=90, y=300, bg=GOLD)] + ([st('BRAD: SHRINKS', t, d * .3, size=90, y=440, bg=BLUE)] if sg > .3 else []) + ([tag('NOT REAL FRIENDS', 590, size=80)] if sg > .65 else []), cap_y=1600)
def s_pig(t, d, G):
    sg = t / d; items = street(t) + pig(M(T(lerp(-1.0, .6, sg), 0, 1.0), Ry(.6)), t, seed=1, peck=max(0, math.sin(t * 6)) * .6)
    items += character(M(T(1.4 + sg * .8, 0, 1.6), Ry(.5)), sc(MAYOR, .3), P_(mouth='shock', eyes='wide', larm=(2.4, .4), rarm=(2.4, .4), walk=t * 8), t)
    return dict(items=items, cam=frame_cam([(-1.2, 0, 1), (2.4, 0, 1.6)], (0, .15, 1), fov=40, margin=1.15, height=2.4), env=day_env(), ov=[st('PIGEON > MAYOR', t, .1, size=110, y=300, bg=(120, 120, 140))], cap_y=1600, shake=.05)
def s_hi(t, d, G):
    sg = t / d; items = street(t) + character(M(T(-.7, 0, 1.4), Ry(.6)), sc(OTTO, .22), P_(mouth='grin', eyes='happy', rarm=(2.4, .4 * math.sin(t * 10))), t)
    items += character(M(T(.7, 0, 1.4), Ry(-.6)), sc(GRAN, .22), P_(mouth='smile' if sg > .5 else 'flat', eyes='open'), t)
    return dict(items=items, cam=frame_cam([(-1, 0, 1.4), (1, 0, 1.4)], (0, .12, 1), fov=38, margin=1.25, height=1.4), env=day_env(), ov=[tag('I SAY HI', 300, size=110)] + ([st('FIRST TIME EVER', t, d * .5, size=86, y=450, bg=GREEN)] if sg > .5 else []), cap_y=1600)
def s_grow(t, d, G):
    sg = t / d; k = lerp(.22, .55, ease(min(1, max(0, (sg - .3) / .4))))
    items = street(t) + character(M(T(-.9, 0, 1.4), Ry(.5)), sc(OTTO, k * .8 / .8), P_(mouth='grin', eyes='happy', larm=(2.4, .4), rarm=(2.4, .4)), t)
    items += character(M(T(.9, 0, 1.4), Ry(-.5)), sc(GRAN, k), P_(mouth='grin', eyes='happy', rarm=(2.2, .4)), t)
    return dict(items=items, cam=frame_cam([(-1.4, 0, 1.4), (1.4, 0, 1.4)], (0, .12, 1), fov=38, margin=1.25, height=2.8), env=day_env(), ov=[tag('GRANDAD SAYS HI BACK', 300, size=72)] + ([st('+1 FOOT', t, d * .4, size=130, y=450, bg=GREEN)] if sg > .4 else []), cap_y=1600)
def s_normal(t, d, G):
    sg = t / d; items = street(t, 20); k = lerp(.4, 1.0, ease(min(1, sg * 1.4)))
    for i, (x, sty) in enumerate(((-5.4, DAD0), (-3.2, MUM0), (-1.0, GRAN), (1.2, OTTO), (3.4, MAYOR), (5.6, HALE))):
        items += character(M(T(x, 0, 1.0), Ry(-.05 * x)), sc(sty, k * sty.get('scale', 1.0)), P_(mouth='grin', eyes='happy', larm=(2.2, .4), rarm=(2.2, .4), jump=.2 * abs(math.sin(t * 6 + i))), t)
    return dict(items=items, cam=frame_cam([(-6, 0, 1), (6, 0, 1)], (0, .12, 1), fov=40, margin=1.0, height=5.6), env=day_env(), ov=[tag('BY TEATIME', 300, size=96), st('BACK TO NORMAL', t, d * .4, size=96, y=440, bg=GREEN)] if sg > .4 else [tag('BY TEATIME', 300, size=96)], cap_y=1600)
def s_brad2(t, d, G):
    sg = t / d; items = street(t) + character(M(T(0, 0, 2.0)), sc(BRAD, .3), P_(mouth='sad', eyes='wide', rarm=(2.4, .2), rprop=phone, hyaw=.5 * math.sin(t * 3)), t)
    return dict(items=items, cam=frame_cam([(-.8, 0, 2), (.8, 0, 2)], (0, .12, 1), fov=38, margin=1.25, height=1.9), env=day_env(), ov=[tag('EXCEPT BRAD', 300, size=100), st('STILL LOOKING FOR WI-FI', t, d * .45, size=66, y=440, bg=RED)] if sg > .45 else [tag('EXCEPT BRAD', 300, size=100)], cap_y=1600)
def s_class(t, d, G):
    sg = t / d; items = lounge(t, tree=False) + kitchen_tbl() + [box(M(T(.9, 3.25, 3.5), S(1.6, .4, .5)), hexc('2e6ad0'), .2, .1)] + tiny(-.4, 3.05, 3.8, OTTO, P_(mouth='flat', eyes='open', rarm=(2.4, .3)), t, .22)
    items += character(M(T(1.8, 0, 1.0), Ry(-.3)), HALE, P_(mouth='flat', eyes='open', hpitch=.2, rarm=(1.3, .2)), t)
    return dict(items=items, cam=frame_cam([(-1.0, 0, 3.8), (2.4, 0, 1.0)], (0, .2, 1), fov=40, margin=1.1, height=5.4), env=kenv(), ov=[tag('PENCIL CASE', 300, size=96)] + ([st('MARKED ABSENT', t, d * .5, size=90, y=440, bg=RED)] if sg > .5 else []), cap_y=1600)
def s_crisp(t, d, G):
    sg = t / d; b = sg > .45; items = street(t)
    if not b: items += [box(M(T(0, .45, 1.6), Rz(.2), S(1.0, .9, .4)), hexc('d42a2a'), .5, .1)] + character(M(T(.1, .35, 1.6), Rz(.2)), sc(BRAD, .3), P_(mouth='shock', eyes='wide', larm=(2.4, .3), rarm=(2.4, .3)), t)
    else: items += [cyl(M(T(0, .55, 1.6), S(.75, 1.1, .75)), hexc('2a8a3a'), .3), box(M(T(0, .12, 2.0), S(.75, .25, .8)), hexc('2a8a3a'), .3, .1)] + character(M(T(0, .3, 1.6)), sc(MAYOR, .3), P_(mouth='shock', eyes='wide', hpitch=-.2), t)
    return dict(items=items, cam=frame_cam([(-.8, 0, 1.6), (.8, 0, 1.6)], (0, .15, 1), fov=38, margin=1.25, height=2.0), env=day_env(), ov=[st('BRAD: IN A CRISP PACKET', t, .05, size=66, y=300, bg=RED)] if not b else [st('MAYOR: IN A WELLY', t, d * .45, size=80, y=300, bg=GREEN)], cap_y=1600)
def s_more(t, d, G):
    sg = t / d; items = street(t); k = lerp(.3, .6, ease(sg))
    for i, (x, sty) in enumerate(((-1.6, HALE), (0, MAYOR), (1.6, NAN))): items += character(M(T(x, 0, 1.4), Ry(-.2 * x)), sc(sty, k), P_(mouth='grin', eyes='happy', rarm=(2.4, .4 * math.sin(t * 10 + i))), t)
    return dict(items=items, cam=frame_cam([(-2.2, 0, 1.4), (2.2, 0, 1.4)], (0, .12, 1), fov=38, margin=1.2, height=3.2), env=day_env(), ov=[tag('MR HALE: HI', 300, size=86)] + ([tag('MAYOR: HI', 430, size=86)] if sg > .33 else []) + ([tag('NAN: HI', 560, size=86)] if sg > .66 else []), cap_y=1600)
def s_real(t, d, G):
    sg = t / d; items = snowy_garden(t) + character(M(T(0, 0, 1.0)), GRAN, P_(mouth='grin', eyes='happy', larm=(1.6, .3), lprop=phone), t)
    for i, x in enumerate((-3.0, 2.8, 4.4)):
        if sg > .5: items += character(M(T(x, 0, 2.2), Ry(-.15 * x)), dict(GRAN, seed=1670 + i, shirt=hexc(('8a6a9a', 'c8823e', '2e6ad0')[i]), sleeve=hexc(('8a6a9a', 'c8823e', '2e6ad0')[i]), hair=(hexc('dddddd'), 'flat')), P_(mouth='smile', eyes='happy', rarm=(2.2, .4)), t)
    return dict(items=items, cam=frame_cam([(-3.5, 0, 2.2), (5, 0, 2.2)], (0, .12, 1), fov=40, margin=1.05, height=5.4), env=day_env(), ov=[tag('GRANDAD MET THEM ALL', 300, size=76)] + ([st('3 ARE REAL', t, d * .5, size=120, y=450, bg=GREEN)] if sg > .5 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = street(t) + character(M(T(-1.2, 0, 1.6), Ry(.2)), OTTO, P_(mouth='grin', eyes='happy', rarm=(2.0, .3)), t) + character(M(T(1.4, 0, 1.4), Ry(-.2)), GRAN, P_(mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(2.0, 1.5, sg, 40, 35, 4.4, .1), env=day_env(), ov=[st('HOW TALL', t, .05, size=110, y=300, bg=GREEN), st('WOULD YOU BE?', t, .15, size=96, y=450, bg=GOLD)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, [drama] you're as tall as the number of friends you've got.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .5))),
    dict(say="[n] Brad from Year Six has forty friends. [flat] He has to duck to get into school.", fn=s_brad, music=1.0, pad=.1, sfx=P((.55, 'thud', .5),)),
    dict(say="[n] The mayor has a thousand. [flat] Pigeons live in his hair.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.5, 'pop', .5),)),
    dict(say="[n] Grandad joined Facebook. Four thousand friends. [flat] He's never met any of them.", fn=s_gran, music=1.0, pad=.1, sfx=P((.2, 'notif', .4), (.6, 'ding', .3))),
    dict(say="[n] Me? I'm Otto. I'm ten. [flat] Zero friends. I'm the size of a mug.", fn=s_me, music=1.0, pad=.15, sfx=P((.5, 'pop', .4),)),
    dict(say="[flat] Mum carries me to school in her pocket.", fn=s_pocket, music=1.0, pad=.1, sfx=P(),),
    dict(say="[n] At school, I sit in the pencil case. [flat] Mr Hale marks me absent.", fn=s_class, music=1.0, pad=.1, sfx=P((.55, 'buzz', .3),)),
    dict(say="[n] But one day, the Wi-Fi goes down. [drama] The whole town.", fn=s_wifi, music=.6, pad=.15, sfx=P((.45, 'power_down', .6),)),
    dict(say="[n] Grandad's four thousand friends? [drama] Gone. [flat] He's the size of a mug.", fn=s_shrink, music=.8, pad=.1, sfx=P((.3, 'whoosh', .5), (.5, 'boom', .5))),
    dict(say="[n] The mayor shrinks. Brad shrinks. [drama] Turns out most of them weren't real friends.", fn=s_town, music=.9, pad=.1, sfx=P((.1, 'whoosh', .4), (.35, 'whoosh', .4), (.7, 'sad_trombone', .3))),
    dict(say="[flat] Now the pigeons are bigger than the mayor.", fn=s_pig, music=1.0, pad=.1, sfx=P((.3, 'scratch', .4),)),
    dict(say="[n] Brad's stuck in a crisp packet. [flat] The mayor's hiding in a welly.", fn=s_crisp, music=1.0, pad=.1, sfx=P((.1, 'scratch', .4), (.45, 'pop', .5))),
    dict(say="[n] Everyone's my size now. [n] So I do the one thing I've never done. [up] I say hi.", fn=s_hi, music=.7, pad=.15, sfx=P((.6, 'ding', .4),)),
    dict(say="[up] Grandad says hi back. [hype] We both grow a foot.", fn=s_grow, music=1.1, pad=.1, sfx=P((.4, 'riser', .4), (.7, 'pop', .5))),
    dict(say="[n] Then Mr Hale says hi. Then the mayor. [up] Then Nan.", fn=s_more, music=1.1, pad=.1, sfx=P((.05, 'pop', .4), (.35, 'pop', .4), (.68, 'pop', .4))),
    dict(say="[n] By teatime, the whole town's saying hi. [up] Everyone's back to normal.", fn=s_normal, music=1.1, pad=.1, sfx=P((.4, 'cheer', .5),)),
    dict(say="[flat] Except Brad. He's still looking for the Wi-Fi.", fn=s_brad2, music=.8, pad=.15, sfx=P((.5, 'buzz', .3),)),
    dict(say="[n] And Grandad? He met all four thousand of his friends. [up] Three of them are real.", fn=s_real, music=1.0, pad=.15, sfx=P((.5, 'ding', .5),)),
    dict(say="[q] How tall would you be?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
