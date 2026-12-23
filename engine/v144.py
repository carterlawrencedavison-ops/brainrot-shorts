"""Short 144 — 'In this town, every time someone says one more minute, the day gets one minute longer.' Mum says it in bed every morning (Tuesdays last thirty hours); Dad says it on the PlayStation (for him it's still last Wednesday); Mr Hale says it at the end of every lesson (school finishes at nine at night). Rex (10) has never said it, not once: bed at eight, teeth for exactly two minutes, his friends think he's a robot. Christmas Eve every grown-up in town is wrapping presents: 'one more minute', four hundred houses, all night. Christmas Eve gets longer; it's been Christmas Eve for three days; the turkey's gone off, the tree's gone bald, Santa's still on his first house. Nan: 'Rex, you've never used a single minute. You've got ten years of them saved up.' He stands in the square and says the opposite: 'One less minute.' Five million of them, and it's Christmas morning. But Christmas Day goes so fast, so for the first time ever he says it. 'One more minute.' 'What would you say one more minute to?' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE, classroom, class_env
from v19 import pop
from v64 import tag, st, day_env
from v85 import nightenv
from v90 import cosy
from v132 import square
from v126 import sleigh
from v140 import kid_bed, pj
from v126 import BEDN
from v94 import house
from lib4 import SANTA, turkey

OUTFILE = 'Short 144 - One More Minute.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 110; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1440; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'thirty hours.': '30 hours.', 'at nine at night.': 'at 9 at night.', "I'm ten.": "I'm 10.", 'at eight.': 'at 8.', 'two minutes': '2 minutes',
           'Four hundred houses.': '400 houses.', 'three days.': '3 days.', 'ten years': '10 years', 'Five million': '5 million'}
HIGHLIGHT = ['one', 'more', 'minute', 'minute.', 'longer', 'tuesdays', 'thirty', 'playstation', 'wednesday', 'nine', 'rex', 'never', 'robot', 'christmas',
             'wrapping', 'houses', 'days', 'turkey', 'bald', 'santa', 'saved', 'less', 'million', 'morning', 'fast', 'first']

REX = dict(skin=SKIN2, shirt=hexc('2f6fd0'), sleeve=hexc('2f6fd0'), stripe=WHITE, pants=hexc('3a3f4a'), hair=(hexc('2a1a10'), 'flat'), glasses=hexc('222222'), scale=.8, seed=1441)
REXPJ = pj(REX, '3aa65a')
MUMPJ = pj(dict(MUM, glasses=None), 'e07ab0')
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.35): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h * 1.4)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def clk(txt, y=300, size=84): return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 90, 60), size=size), 540, y)
def omm(t, t0, i, y0=430): return st('ONE MORE MINUTE', t, t0, size=70, y=y0 + i * 115, rot=(-4, 3, -2)[i % 3], bg=(230, 40, 40))
def pad_ctrl(h): return [box(M(h, T(0, -.1, .45), S(1.0, .3, .6)), hexc('1a1a1a'), 0, .1)]
def paper(h): return [box(M(h, T(0, -.1, .55), S(1.1, .9, .9)), hexc('d42a2a'), 0, .08), box(M(h, T(0, -.1, .55), S(.15, .95, .95)), hexc('ffd23a'))]
def street(t, night=True, n=10):
    return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + (snow(t, (0, 0, 0), n, 18) if n else [])
def sofa(x, z, col=hexc('5a6b8c')): return [box(M(T(x, .9, z - .2), S(5.4, 1.8, 2.6)), col, 0, .2), box(M(T(x, 2.6, z - 1.3), S(5.4, 2.4, .8)), col, 0, .2)] + [box(M(T(x + q * 2.6, 1.6, z - .2), S(.6, 1.4, 2.6)), col, 0, .2) for q in (-1, 1)]

def s_hook(t, d, G):
    sg = t / d; items = street(t, night=False)
    for i, (x, s) in enumerate(((-2.4, MUM0), (0, REX), (2.4, DAD0))): items += character(M(T(x, 0, 1.6), Ry(-.1 * x)), s, dict(DOWN, mouth='flat' if i == 1 else 'smile', eyes=L if i == 1 else 'happy'), t)
    return dict(items=items, cam=fc(3.4, 1.6, sg, 40, 36, 5.2, .1), env=day_env(), ov=[st('ONE MORE MINUTE = +1 MINUTE', t, .1, size=62, y=300, rot=-3)] + [clk('12:%02d' % min(59, int(t * 20)), 470, 96)], cap_y=1600)
def s_mum(t, d, G):
    sg = t / d; b = sg > .5
    items = kid_bed(t, s=MUMPJ, mouth='open' if not b else 'smile', eyes='closed')
    return dict(items=items, cam=cam((0, 6.6, lerp(13.5, 11.5, ease(sg))), (0, 3.5, -.6), 40), env=BEDN(t), ov=[tag('MUM: EVERY MORNING', 300, size=80)] + ([st('TUESDAY: 30 HOURS', t, d * .5, size=74, y=470, bg=(40, 120, 220))] if b else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge(t) + sofa(0, 1.2) + character(M(T(0, 0, 1.4)), DAD0, dict(SIT, mouth='open' if not b else 'grin', talk=1 if not b else 0, eyes='tired', larm=(.9, .1), rarm=(.9, -.1), rprop=pad_ctrl), t)
    return dict(items=items, cam=fc(2.4, 1.6, sg, 40, 36, 5.0, .1), env=cosy(t), ov=[tag('DAD: PLAYSTATION', 300, size=84)] + ([clk('STILL LAST WEDNESDAY', 470, 70)] if b else []), cap_y=1600, flash=.05 * (math.sin(t * 9) > .6), flash_col=(.3, .5, 1))
def s_hale(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t, night=b, n=0) + character(M(T(-1.8, 0, 1.6), Ry(.35)), HALE, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    for i, x in enumerate((1.0, 2.8)): items += character(M(T(x, 0, 1.2), Ry(-.3)), dict(REX, glasses=None, shirt=hexc(('d42a2a', 'e8b830')[i]), sleeve=hexc(('d42a2a', 'e8b830')[i]), hair=(hexc('d9a441'), 'spiky'), seed=1446 + i), dict(DOWN, mouth='flat', eyes='tired', lean=.1), t)
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 5.0, .1), env=nt() if b else day_env(), ov=[tag('MR HALE: END OF EVERY LESSON', 300, size=50)] + ([clk('HOME TIME: 9PM', 470, 84)] if b else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t, night=False) + character(M(T(0, 0, 1.6)), REX, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.2, 1.6, sg, 40, 35, 4.0, .1), env=day_env(), ov=[tag('REX, 10', 300, size=96)] + ([st('MINUTES USED: 0', t, d * .5, size=74, y=470, bg=(20, 20, 30))] if sg > .5 else []), cap_y=1600)
def s_robot(t, d, G):
    sg = t / d; k = math.floor(t * 4) % 2
    items = street(t, night=False) + character(M(T(0, 0, 1.6)), REX, dict(mouth='flat', eyes='open', larm=(1.57 * k, .05), rarm=(1.57 * (1 - k), .05), hyaw=.3 * (k - .5)), t)
    for i, x in enumerate((-2.6, 2.6)): items += character(M(T(x, 0, 1.0), Ry(-.4 * x / 2.6)), dict(REX, glasses=None, shirt=hexc(('d42a2a', 'e8b830')[i]), sleeve=hexc(('d42a2a', 'e8b830')[i]), hair=(hexc('d9a441'), 'spiky'), seed=1442 + i), dict(DOWN, mouth='open', eyes='wide', hyaw=-.5 * x / 2.6), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 4.2, .1), env=day_env(), ov=[clk('BED: 8:00', 300, 80), clk('TEETH: 2:00', 410, 80)] + ([st('ROBOT?', t, d * .55, size=110, y=560, bg=(90, 90, 100))] if sg > .55 else []), cap_y=1600)
def s_wrap(t, d, G):
    sg = t / d
    items = lounge(t) + character(M(T(-1.5, 0, 1.6), Ry(.35)), MUM0, dict(mouth='flat', eyes='tired', larm=(.9, .3), rarm=(.9, .3), rprop=paper), t) + character(M(T(1.5, 0, 1.6), Ry(-.35)), DAD0, dict(mouth='open', talk=1, eyes='tired', larm=(.9, .3), rarm=(.9, .3)), t)
    items += [i for j in range(5) for i in gift(M(T(-2.4 + 1.2 * j, 0, 3.6)), (hexc('d42a2a'), hexc('3aa65a'), hexc('2f6fd0'), hexc('e8b830'), hexc('9b59d0'))[j], s=.7)]
    return dict(items=items, cam=fc(2.6, 1.8, sg, 40, 36, 4.8, .1), env=cosy(t), ov=[tag('CHRISTMAS EVE: WRAPPING', 300, size=70)], cap_y=1600)
def s_street(t, d, G):
    sg = t / d; items = street(t)
    return dict(items=items, cam=cam((0, 5.0, lerp(10, 7, ease(sg))), (0, 4.2, -23), 50), env=nt(), ov=[omm(t, d * (.05 + .17 * i), i, 300) for i in range(3) if sg > .05 + .17 * i] + ([st('400 HOUSES', t, d * .6, size=90, y=700, bg=(20, 20, 30))] if sg > .6 else []), cap_y=1600)
def s_days(t, d, G):
    sg = t / d; n = 1 + int(2 * min(1, sg * 1.4))
    items = lounge(t)
    for i, x in enumerate((-1.6, 1.6)): items += character(M(T(x, 0, 1.6), Ry(-.2 * x)), (REXPJ, pj(dict(REX, glasses=None, hair=(hexc('d9a441'), 'spiky'), scale=.6, seed=1445), 'e8b830'))[i], dict(DOWN, mouth='flat', eyes='tired', lean=.08 * math.sin(t * 2 + i)), t)
    return dict(items=items, cam=fc(2.4, 1.6, sg, 40, 36, 4.0, .1), env=cosy(t), ov=[clk('CHRISTMAS EVE: DAY %d' % n, 300, 80)], cap_y=1600)
def s_chaos(t, d, G):
    sg = t / d
    if sg < .5:
        items = lounge(t, tree=False) + [box(M(T(0, 1.4, 2.6), S(5, .2, 3)), hexc('8a5a3a')), box(M(T(0, .7, 2.6), S(.4, 1.4, .4)), hexc('5a3a2a'))] + turkey(M(T(-1.2, 1.5, 2.6), S(.9))) + [ball(M(T(-1.2, 2.3, 2.6), S(1.6, 1.2, 1.4)), hexc('7ab04a'), .25)]
        items += [cyl(M(T(2.6, 1.6, 1.4), S(.35, 3.2, .35)), hexc('6b4a33'))] + [box(M(T(2.6 + .3 * math.sin(i * 2), .1, 1.6 + .4 * math.cos(i * 3)), S(.5, .08, .1)), hexc('2e6b3a')) for i in range(8)]
        return dict(items=items, cam=cam((0, 4.6, 8.5), (0, 2.0, 2.4), 44), env=cosy(t), ov=[st("TURKEY: GONE OFF", t, .1, size=70, y=300, bg=(110, 150, 50)), st('TREE: BALD', t, d * .25, size=70, y=430, bg=(120, 90, 60))], cap_y=1600)
    k = (sg - .5) / .5
    items = street(t) + sleigh(M(T(-1.5, 7.4, -22), Ry(.3), S(.5)), t, riders=lambda m: character(M(m, T(-.8, 1.4, 0), Ry(math.pi / 2)), SANTA, dict(mouth='pant', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t))
    return dict(items=items, cam=cam((2.5, 8.6, -6), (-1.5, 8.4, -22), 32), env=nt(), ov=[st('SANTA: HOUSE 1 OF 400', t, d * .55, size=68, y=300)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t) + character(M(T(-1.5, 0, 1.6), Ry(.4)), NAN0, dict(mouth='open', talk=1, eyes='happy', larm=(.1, .05), rarm=(1.2, .4)), t) + character(M(T(1.4, 0, 1.8), Ry(-.4)), REXPJ, dict(DOWN, mouth='shock' if b else 'flat', eyes='wide' if b else L), t)
    return dict(items=items, cam=fc(2.4, 1.6, sg, 40, 36, 4.6, .1), env=cosy(t), ov=[tag('NAN', 300, size=100)] + ([clk('SAVED: 5,256,000 MINUTES', 470, 64)] if b else []), cap_y=1600)
def s_square(t, d, G):
    sg = t / d; b = sg > .5
    items = square(t, True) + character(M(T(3.5, 1.0, -3.6), Ry(-.1)), REXPJ, dict(mouth='open' if b else 'flat', talk=1 if b else 0, eyes='wide' if b else L, larm=(.1, .05), rarm=(2.4, .3) if b else (.1, .05)), t)
    return dict(items=items, cam=cam((3.3, 4.8, lerp(9.5, 8.0, ease(sg))), (3.5, 3.6, -3.6), 40), env=nt(), ov=[tag('THE OPPOSITE', 300, size=96)] + ([st('ONE LESS MINUTE', t, d * .55, size=84, y=470, bg=(40, 150, 80))] if b else []), cap_y=1600, shake=.05 if .55 < sg < .65 else 0)
def s_count(t, d, G):
    sg = t / d; n = int(5000000 * ease(min(1, sg * 1.2)))
    items = square(t, True) + character(M(T(3.5, 1.0, -3.6), Ry(-.1)), REXPJ, dict(mouth='open', talk=1, eyes='happy', larm=(2.4, .3), rarm=(2.4, .3)), t)
    return dict(items=items, cam=cam((2.2, 5.0, lerp(10.5, 9.0, ease(sg))), (3.5, 3.6, -3.6), 42), env=nt(), ov=[clk('-%s MINUTES' % format(n, ','), 300, 84)], cap_y=1600, shake=.02)
def s_morning(t, d, G):
    sg = t / d
    items = lounge(t) + [i for j in range(5) for i in gift(M(T(-2.4 + 1.2 * j, 0, 3.6)), (hexc('d42a2a'), hexc('3aa65a'), hexc('2f6fd0'), hexc('e8b830'), hexc('9b59d0'))[j], s=.7)]
    for i, (x, s) in enumerate(((-3.0, MUMPJ), (-1.0, REXPJ), (1.0, pj(dict(DAD0), '7ab0e0')), (3.0, NAN0))): items += character(M(T(x, 0, 1.4), Ry(-.1 * x)), s, dict(mouth='grin', eyes='happy', larm=(2.4, .5), rarm=(2.4, .5), jump=.25 * abs(math.sin(t * 7 + i))), t)
    return dict(items=items, cam=fc(3.6, 1.6, sg, 40, 36, 5.2, .1), env=env(cosy(t), amb_sky=(.7, .66, .6)), ov=[st('CHRISTMAS MORNING', t, .15, size=84, y=300, bg=(40, 150, 80))], cap_y=1600, flash=max(0, .5 - t * 1.5), flash_col=(1, 1, 1))
def s_fast(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t) + character(M(T(0, 0, 1.6)), REXPJ, dict(DOWN, mouth='sad' if not b else 'flat', eyes='tired' if not b else L, rprop=paper), t)
    return dict(items=items, cam=fc(1.2, 1.6, sg, 40, 35, 4.0, .1), env=cosy(t), ov=[clk('CHRISTMAS DAY: %02d:%02d' % (min(23, 9 + int(sg * 40)), int(t * 60) % 60), 300, 74)] + ([tag('FIRST TIME EVER', 470, size=80, dark=True)] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; b = sg > .35
    items = lounge(t) + [i for j in range(3) for i in gift(M(T(-1.2 + 1.2 * j, 0, 3.6)), (hexc('d42a2a'), hexc('3aa65a'), hexc('e8b830'))[j], s=.7)]
    items += character(M(T(0, 0, 1.6)), REXPJ, dict(mouth='grin' if b else 'open', talk=0 if b else 1, eyes='happy', larm=(.1, .05), rarm=(1.6, .4)), t)
    return dict(items=items, cam=fc(1.4, 1.6, sg, 40, 35, 4.0, .1), env=cosy(t), ov=[st('ONE MORE MINUTE', t, .05, size=84, y=300)] + ([tag('WHAT WOULD YOU SAY IT TO?', 470, size=66, dark=True)] if b else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every time someone says one more minute, the day gets one minute longer.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.3, 'boom', .7))),
    dict(say="[n] Mum says it in bed every morning. [flat] Tuesdays last thirty hours.", fn=s_mum, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[n] Dad says it on the PlayStation. [flat] For him, it's still last Wednesday.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'thud', .5))),
    dict(say="[n] Mr Hale says it at the end of every lesson. [flat] School finishes at nine at night.", fn=s_hale, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.5, 'buzz', .4))),
    dict(say="[up] Me? I'm Rex. I'm ten. [flat] I've never said one more minute. Not once.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.5, 'thud', .5))),
    dict(say="[n] Bed at eight. Teeth for two minutes exactly. [flat] My friends think I'm a robot.", fn=s_robot, music=.9, pad=.35, sfx=P((.02, 'ding', .4), (.25, 'ding', .4), (.55, 'scratch', .5))),
    dict(say="[drama] But on Christmas Eve, every grown-up in town is wrapping presents.", fn=s_wrap, music=1.1, pad=.3, sfx=P((.02, 'riser', .4), (.6, 'pop', .4))),
    dict(say="[n] One more minute. One more minute. [flat] Four hundred houses. All night.", fn=s_street, music=1.0, pad=.3, sfx=P((.05, 'pop', .5), (.22, 'pop', .5), (.39, 'pop', .5), (.6, 'boom', .5))),
    dict(say="[n] Christmas Eve gets longer. [up] And longer. [flat] It's been Christmas Eve for three days.", fn=s_days, music=.9, pad=.35, sfx=P((.02, 'whoosh', .4), (.45, 'whoosh', .4), (.75, 'sad_trombone', .4))),
    dict(say="[fast] The turkey's gone off. The tree's gone bald. [drama] And Santa's still on his first house.", fn=s_chaos, music=1.0, pad=.35, sfx=P((.02, 'thud', .5), (.25, 'thud', .5), (.55, 'whoosh', .5))),
    dict(say="[n] Then Nan says, Rex, you've never used a single minute. [flat] You've got ten years of them saved up.", fn=s_nan, music=.6, pad=.4, sfx=P((.02, 'riser', .3), (.55, 'cash', .6))),
    dict(say="[n] So I stand in the square, and I say the opposite. [punch] One less minute.", fn=s_square, music=.5, pad=.4, sfx=P((.02, 'whoosh', .4), (.55, 'boom', .8))),
    dict(say="[n] Then another. [fast] And another. [up] Five million of them.", fn=s_count, music=1.1, pad=.3, sfx=P((.02, 'riser', .5), (.5, 'whoosh', .5), (.85, 'power_down', .4))),
    dict(say="[drama] And it's Christmas morning.", fn=s_morning, music=1.2, pad=.5, sfx=P((.02, 'boom', .7), (.2, 'cheer', .6))),
    dict(say="[sad] But Christmas Day goes so fast. [flat] So for the first time ever, I say it.", fn=s_fast, music=.5, pad=.4, sfx=P((.02, 'whoosh', .4), (.6, 'riser', .3))),
    dict(say="[n] One more minute. [q] What would you say one more minute to?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'ding', .6), (.4, 'pop', .4))),
]
