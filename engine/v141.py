"""Short 141 — 'In this town, if somebody sings, everyone who can hear them has to dance.' Dad sings in the shower (the whole street dances in dressing gowns); Mr Hale hums while he marks (the maths test is a conga); the vicar sang Happy Birthday to Nan (she did the splits, she's eighty). Mabel (10) is the worst singer in town: when she sings nobody dances, the dog leaves, the milk goes off. Christmas Eve the whole town sings carols in the square and nobody can stop: four hours, Dad's knees have gone, the vicar's stuck in the splits, Santa can't land. Someone has to sing a song nobody can dance to: everyone looks at Mabel. She sings, everyone stops. Then old Mr Finch stands up: he hasn't danced in forty years, not since his wife; she was the worst singer in town too. He dances to Mabel's singing. Now every Christmas Eve they do a duet, nobody else allowed to listen. 'What would you make the whole town dance to?' ~80s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE, classroom, class_env
from v19 import pop
from v64 import tag, st, day_env
from v85 import nightenv
from v101 import OLD
from v109 import MAYOR
from v130 import VIC
from v132 import square
from v126 import sleigh
from v123 import dg, arm
from v90 import cosy
from v3 import lounge
from lib4 import SANTA

OUTFILE = 'Short 141 - Singing Makes You Dance.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 112; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1410; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"she's eighty.": "she's 80.", "I'm ten.": "I'm 10.", 'four hours.': '4 hours.', 'forty years.': '40 years.'}
HIGHLIGHT = ['sings', 'sing', 'dance', 'dances', 'shower', 'street', 'conga', 'splits', 'eighty', 'mabel', 'worst', 'singer', 'dog', 'milk', 'carols', 'stop',
             'hours', 'mayor', 'robot', 'knees', 'santa', 'me', 'silence', 'finch', 'forty', 'wife', 'duet', 'listen']

MABEL = dict(skin=SKIN2, shirt=hexc('e8b830'), sleeve=hexc('e8b830'), stripe=hexc('d42a2a'), pants=hexc('2b3a5a'), hair=(hexc('2a1a10'), 'bun'), scale=.82, seed=1411)
def towel(hd): return [box(M(hd, T(0, 1.5, -.05), S(1.5, .7, 1.4)), WHITE, .1, .3)]
DADT = dict(DAD, glasses=None, shirt=hexc('7ab0e0'), sleeve=hexc('7ab0e0'), pants=hexc('7ab0e0'), head_extra=towel)
NAN0 = dict(NAN, sleeve=NAN['shirt'])
HALE0 = dict(HALE, glasses=None)
FINCH = dict(OLD, shirt=hexc('6a4a3a'), sleeve=hexc('6a4a3a'))
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def dance(t, ph=0.0, sp=8.0, k=1.0, mouth='grin', eyes='happy'):
    s = math.sin(t * sp + ph)
    return dict(mouth=mouth, eyes=eyes, larm=(2.0 + .7 * s * k, 1.1), rarm=(2.0 - .7 * s * k, 1.1), jump=.25 * k * abs(s), lean=.1 * k * math.sin(t * sp * .5 + ph), hyaw=.15 * k * s)
def street(t, night=False, n=10):
    from v94 import house
    return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + (snow(t, (0, 0, 0), n, 18) if n else [])
GOWNS = [hexc(c) for c in ('e07ab0', '7ab0e0', 'b0e07a', 'e0c07a', 'c07ae0', 'e0a07a')]
def gowned(i): return dict(skin=(SKIN, SKIN2, SKIN3)[i % 3], shirt=GOWNS[i % 6], sleeve=GOWNS[i % 6], pants=GOWNS[i % 6], hair=((hexc('3a2a1d'), 'flat'), (hexc('d9a441'), 'long'), (hexc('8a5a2b'), 'curly'))[i % 3], seed=1420 + i)
_NOTE = []
def note_img():
    if not _NOTE:
        from PIL import Image, ImageDraw
        im = Image.new('RGBA', (90, 120), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        for w, c in ((8, (0, 0, 0, 255)), (0, (255, 230, 90, 255))):
            dr.ellipse((8 - w, 78 - w, 48 + w, 112 + w), fill=c); dr.rectangle((40 - w, 10 - w, 50 + w, 95), fill=c); dr.polygon([(40 - w, 10 - w), (84 + w, 26), (84 + w, 50 + w), (50, 34)], fill=c)
        _NOTE.append(im)
    return _NOTE[0]
def notes(t, x, y, n=3):
    return [(note_img(), int(x + 60 * math.sin(t * 3 + i * 2)), int(y - 140 * ((t * .8 + i / n) % 1))) for i in range(n)]
def mic(h): return [cyl(M(h, T(0, .4, .4), S(.2, 1.0, .2)), hexc('222222')), ball(M(h, T(0, 1.05, .4), S(.34)), hexc('666666'))]

def s_hook(t, d, G):
    sg = t / d; items = street(t)
    for i, x in enumerate((-3.4, -1.1, 1.1, 3.4)): items += character(M(T(x, 0, 1.6 - .3 * (i % 2)), Ry(-.08 * x)), gowned(i), dance(t, i * 1.3), t)
    return dict(items=items, cam=fc(4.0, 1.5, sg, 40, 37, 5.6, .1), env=day_env(), ov=[st('SINGING = DANCING', t, .1, size=74, y=300, rot=-3)], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = street(t) + character(M(T(0, 0, 3.0)), DADT, dict(mouth='open', talk=1, eyes='closed', larm=(2.2, .6), rarm=(1.0, .3)), t)
    for i, x in enumerate((-4.4, -2.4, 2.4, 4.4)): items += character(M(T(x, 0, 1.2 + .4 * (i % 2)), Ry(-.1 * x)), gowned(i + 2), dance(t, i * 1.7, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fc(4.8, 1.8, sg, 40, 37, 5.6, .1), env=day_env(), ov=[tag('DAD: IN THE SHOWER', 300, size=80)] + notes(t, 800, 560) + ([st('DRESSING GOWNS', t, d * .5, size=80, y=470, bg=(220, 80, 150))] if sg > .5 else []), cap_y=1600)
KIDC = [hexc(c) for c in ('2f4f8f', 'd42a2a', '3aa65a', 'e8b830', '9b59d0')]
def s_hale(t, d, G):
    sg = t / d; items = street(t, n=0) + [box(M(T(-3.8, 0, 0), S(30, .05, 12)), hexc('c8b48a'), 0, 0)]
    items += character(M(T(-3.6, 0, .4), Ry(.5)), HALE0, dict(mouth='smile', eyes='closed', larm=(.1, .05), rarm=(1.1, .3)), t)
    for i in range(3):
        x = -.6 + 1.7 * i; sty = dict(skin=(SKIN, SKIN2, SKIN3)[i % 3], shirt=KIDC[i], sleeve=KIDC[i], pants=hexc('3a3f4a'), hair=(hexc(('d9a441', '3a2a1d', '8a5a2b')[i % 3]), ('spiky', 'long', 'curly')[i % 3]), scale=.78, seed=1430 + i)
        items += character(M(T(x + .2 * math.sin(t * 4 + i), 0, 1.6), Ry(-.9)), sty, dict(mouth='flat', eyes='tired', larm=(1.3, .3), rarm=(1.3, .3), jump=.2 * abs(math.sin(t * 8 + i)), lean=.12 * math.sin(t * 8 + i)), t)
        items += [box(M(T(x - .2, 1.3, 3.0), S(1.2, .1, .8)), hexc('8a6a4a')), box(M(T(x - .2, 1.42, 3.0), S(.7, .02, .5)), WHITE, .2, 0)]
    return dict(items=items, cam=fc(4.2, 1.6, sg, 40, 37, 5.0, .1), env=day_env(), ov=[tag('MR HALE HUMS WHEN HE MARKS', 300, size=60)] + ([st('MATHS TEST CONGA', t, d * .45, size=80, y=470, bg=(40, 120, 220))] if sg > .45 else []), cap_y=1600)
def s_vic(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge(t) + character(M(T(-1.8, 0, 1.4), Ry(.4)), VIC, dict(mouth='open', talk=1, eyes='happy', larm=(1.2, .5), rarm=(1.2, .5)), t)
    items += character(M(T(1.8, -.9 if b else 0, 1.6), Ry(-.4)), NAN0, dict(mouth='grin', eyes='happy', larm=(2.0, .9), rarm=(2.0, .9), lleg=1.4 if b else 0, rleg=-1.4 if b else 0) if b else dance(t, 0, mouth='grin'), t)
    return dict(items=items, cam=fc(2.8, 1.5, sg, 40, 36, 5.4, .1), env=cosy(t), ov=[tag("NAN'S BIRTHDAY", 300, size=84)] + notes(t, 180, 560) + ([st("THE SPLITS. SHE'S 80.", t, d * .5, size=70, y=470)] if b else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t) + character(M(T(0, 0, 1.6)), MABEL, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(1.3, 1.6, sg, 40, 35, 4.4, .1), env=day_env(), ov=[tag('MABEL, 10', 300, size=90)] + ([st('WORST SINGER IN TOWN', t, d * .5, size=70, y=470, bg=(90, 90, 100))] if sg > .5 else []), cap_y=1600)
def s_bad(t, d, G):
    sg = t / d; k = ease(sg)
    o, _ = dg(M(T(lerp(2.4, 7.5, k), 0, 1.4), Ry(math.pi / 2)), t, c=hexc('c98a4a'), dk=hexc('6a4424'), mz=hexc('e8c8a0'), walk=1, s=1.2, grump=True)
    items = street(t) + character(M(T(-1.4, 0, 1.6), Ry(.3)), MABEL, dict(mouth='open', talk=1, eyes='closed', larm=(1.6, .6), rarm=(1.6, .6)), t) + o
    items += [box(M(T(1.0, .6, 2.6), S(.6, 1.2, .6)), WHITE, .2, .1), box(M(T(1.0, 1.3, 2.6), S(.4, .3, .4)), hexc('3aa65a'))]
    return dict(items=items, cam=fc(3.0, 1.8, sg, 40, 37, 4.6, .1), env=day_env(), ov=notes(t, 720, 600) + [tag('DANCERS: 0', 300, size=84)] + ([st('MILK: OFF', t, d * .6, size=84, y=470, bg=(120, 160, 60))] if sg > .6 else []), cap_y=1600)
def s_carols(t, d, G):
    sg = t / d; items = square(t, True) + crowd(t, 14, 0, 2.0, spread=(10, 4), seed=11, dance=1.0, face_to=(0, 30))
    return dict(items=items, cam=cam((0, 6.4, lerp(22, 19, ease(sg))), (0, 3.4, -2), 46), env=nt(), ov=[tag('CHRISTMAS EVE: CAROLS', 300, size=74)] + notes(t, 540, 560, 4), cap_y=1600)
def s_hours(t, d, G):
    sg = t / d; h = 1 + int(3 * min(1, sg * 1.3)); items = square(t, True, stage=False)
    for i, x in enumerate((-3.4, -1.1, 1.1, 3.4)): items += character(M(T(x, 0, 1.6 - .3 * (i % 2)), Ry(-.08 * x)), gowned(i + 1), dance(t, i * 1.3, mouth='pant', eyes='tired', k=1 - .3 * sg), t)
    return dict(items=items, cam=fc(4.0, 1.5, sg, 40, 37, 5.6, .1), env=nt(), ov=[(ui.label_tag('DANCING: %d HOURS' % h, bg=(20, 20, 30), fg=(255, 210, 60), size=80), 540, 300)], cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .45; q = math.floor(t * 4) % 2
    p = dict(mouth='open', talk=1, eyes='wide', larm=(1.5, .05), rarm=(1.2, .3)) if not b else dict(mouth='flat', eyes='tired', larm=(1.57 * q, .9), rarm=(1.57 * (1 - q), .9), hyaw=.4 * (q - .5))
    items = square(t, True) + character(M(T(3.8, 1.0, -3.4), Ry(-.2)), MAYOR, p, t)
    return dict(items=items, cam=cam((2.6, 4.4, 10.5), (3.6, 4.2, -3.4), 40), env=nt(), ov=[tag('THE MAYOR CANCELS IT', 300, size=76)] + ([st('THE ROBOT', t, d * .45, size=100, y=470, bg=(40, 120, 220))] if b else []), cap_y=1600)
def s_chaos(t, d, G):
    sg = t / d
    if sg < .5:
        items = square(t, True, stage=False) + character(M(T(-1.8, 0, 1.4), Ry(.35)), dict(DADT, head_extra=None), dict(dance(t, 0, mouth='sad', eyes='tired', k=.5), lleg=.5, rleg=-.5, jump=-.5), t)
        items += character(M(T(1.8, -.9, 1.6), Ry(-.35)), VIC, dict(mouth='shock', eyes='wide', larm=(2.0, .9), rarm=(2.0, .9), lleg=1.4, rleg=-1.4), t)
        return dict(items=items, cam=fc(2.8, 1.5, sg * 2, 40, 37, 5.0, .1), env=nt(), ov=[st("DAD'S KNEES: GONE", t, .1, size=70, y=300), st('VICAR: STUCK', t, d * .25, size=70, y=430, bg=(40, 120, 220))], cap_y=1600)
    k = (sg - .5) / .5
    items = square(t, True, stage=False) + crowd(t, 12, 0, 2.0, spread=(10, 4), seed=12, dance=1.0, face_to=(0, 30))
    items += sleigh(M(T(lerp(-16, 2, k), 9.5, -6), Ry(.15), S(.8)), t, riders=lambda m: character(M(m, T(-.8, 1.4, 0), Ry(math.pi / 2)), SANTA, dict(mouth='shock', eyes='wide', larm=(2.4, .6), rarm=(2.4, .6)), t))
    return dict(items=items, cam=cam((0, 6.0, 22), (0, 6.0, -2), 54), env=nt(), ov=[st("SANTA CAN'T LAND", t, d * .55, size=80, y=300)], cap_y=1600)
def s_look(t, d, G):
    sg = t / d; b = sg > .45; items = square(t, True, stage=False)
    for i, x in enumerate((-3.2, -1.1, 1.1, 3.2)): items += character(M(T(x, 0, 1.6 - .3 * (i % 2)), Ry(-.1 * x)), (gowned(i), NAN0, VIC, DADT)[i], dict(DOWN, mouth='flat', eyes='wide') if b else dance(t, i, mouth='pant', eyes='tired', k=.6), t)
    return dict(items=items, cam=fc(3.8, 1.5, sg, 40, 36, 5.4, .1), env=nt(), ov=[tag('A SONG NOBODY CAN DANCE TO', 300, size=60)] + ([st('...MABEL?', t, d * .45, size=110, y=470)] if b else []), cap_y=1600, shake=.04 if .45 < sg < .55 else 0)
def s_sing(t, d, G):
    sg = t / d; b = sg > .55
    if not b:
        items = square(t, True) + character(M(T(3.5, 1.0, -3.6), Ry(-.1)), MABEL, dict(mouth='open', talk=1, eyes='closed', larm=(1.2, .3), rarm=(1.5, .4), rprop=mic), t)
        return dict(items=items, cam=cam((3.3, 4.6, 4.6), (3.5, 3.9, -3.6), 40), env=nt(), ov=notes(t, 600, 620), cap_y=1600, shake=.03)
    items = square(t, True, stage=False)
    for i, x in enumerate((-3.2, -1.1, 1.1, 3.2)): items += character(M(T(x, 0, 1.6 - .3 * (i % 2)), Ry(-.1 * x)), (gowned(i), NAN0, VIC, DADT)[i], dict(DOWN, mouth='flat', eyes='wide'), t)
    return dict(items=items, cam=fc(3.8, 1.5, sg, 40, 37, 5.4, .1), env=nt(), ov=[st('EVERYBODY STOPS', t, d * .55, size=84, y=300, bg=(20, 20, 30))], cap_y=1600)
def s_finch(t, d, G):
    sg = t / d; up = min(1, max(0, (sg - .4) / .4))
    items = square(t, True, stage=False) + character(M(T(0, 0, 1.6)), FINCH, dict(DOWN, mouth='flat', eyes=L, jump=-.6 * (1 - up), lean=.25 * (1 - up)), t) + [box(M(T(0, .6, .9), S(2.6, .3, 1.2)), hexc('7a5a3a'), 0, .05)]
    return dict(items=items, cam=fc(1.5, 1.6, sg, 40, 35, 4.8, .1), env=nt(), ov=[tag('SILENCE', 300, dark=True, size=100)] + ([st('MR FINCH', t, d * .45, size=90, y=470, bg=(110, 80, 60))] if sg > .45 else []), cap_y=1600, vig=.5)
def s_wife(t, d, G):
    sg = t / d; items = square(t, True, stage=False) + character(M(T(0, 0, 1.6)), FINCH, dict(DOWN, mouth='sad', eyes='tired', hpitch=.2), t)
    return dict(items=items, cam=fc(1.2, 1.6, sg, 38, 33, 4.4, .1), env=nt(), ov=[tag('40 YEARS. NOT ONE DANCE.', 300, size=66)], cap_y=1600, vig=.6)
def s_dance(t, d, G):
    sg = t / d; b = sg > .45
    items = square(t, True, stage=False) + character(M(T(-1.5, 0, 1.6), Ry(.35)), MABEL, dict(mouth='open', talk=1, eyes='happy', larm=(1.2, .4), rarm=(1.5, .4), rprop=mic), t)
    items += character(M(T(1.5, 0, 1.6), Ry(-.35)), FINCH, dance(t, 0, sp=4.0, k=.7 if b else .35, mouth='grin' if b else 'smile', eyes='happy'), t)
    return dict(items=items, cam=fc(2.5, 1.6, sg, 40, 36, 4.8, .1), env=nt(), ov=notes(t, 180, 540) + [tag('HIS WIFE SANG LIKE THIS', 300, size=66)] + ([st('WORST SINGER IN TOWN', t, d * .45, size=70, y=470, bg=(220, 80, 150))] if b else []), cap_y=1600)
def s_duet(t, d, G):
    sg = t / d
    items = lounge(t) + character(M(T(-1.5, 0, 1.6), Ry(.35)), MABEL, dict(mouth='open', talk=1, eyes='happy', larm=(1.2, .4), rarm=(1.5, .4), rprop=mic), t) + character(M(T(1.5, 0, 1.6), Ry(-.35)), FINCH, dict(mouth='open', talk=1, eyes='happy', larm=(1.2, .4), rarm=(1.5, .4), rprop=mic, jump=.1 * abs(math.sin(t * 4))), t)
    return dict(items=items, cam=fc(2.5, 1.6, sg, 40, 36, 4.8, .1), env=cosy(t), ov=notes(t, 540, 540, 4) + [tag('EVERY CHRISTMAS EVE', 300, size=80)] + ([st('NOBODY ELSE ALLOWED', t, d * .5, size=72, y=470, bg=(40, 150, 80))] if sg > .5 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = street(t)
    for i, (x, s) in enumerate(((-3.2, DADT), (-1.1, NAN0), (1.1, MABEL), (3.2, FINCH))): items += character(M(T(x, 0, 1.6), Ry(-.1 * x)), s, dance(t, i * 1.4, sp=6), t)
    return dict(items=items, cam=fc(3.8, 1.6, sg, 40, 37, 5.4, .1), env=day_env(), ov=[tag('WHAT WOULD YOU SING?', 300, dark=True, size=76)] + notes(t, 540, 540), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if somebody sings, everyone who can hear them has to dance.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.3, 'boom', .7))),
    dict(say="[n] Dad sings in the shower. [flat] The whole street dances. In their dressing gowns.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[n] Mr Hale hums when he marks. [flat] We do our maths test in a conga.", fn=s_hale, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.45, 'ding', .5))),
    dict(say="[n] The vicar sang happy birthday to Nan. [flat] She did the splits. She's eighty.", fn=s_vic, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.5, 'thud', .5))),
    dict(say="[up] Me? I'm Mabel. I'm ten. [flat] I'm the worst singer in town.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.5, 'thud', .5))),
    dict(say="[n] When I sing, nobody dances. [flat] The dog leaves. The milk goes off.", fn=s_bad, music=.8, pad=.4, sfx=P((.02, 'scratch', .4), (.6, 'sad_trombone', .4))),
    dict(say="[drama] But on Christmas Eve, the whole town sings carols in the square.", fn=s_carols, music=1.1, pad=.3, sfx=P((.02, 'riser', .4), (.5, 'cheer', .5))),
    dict(say="[n] Everybody dances. [up] Nobody can stop. [flat] It's been four hours.", fn=s_hours, music=1.1, pad=.3, sfx=P((.02, 'whoosh', .4), (.6, 'ding', .5))),
    dict(say="[n] The mayor tries to cancel it. [flat] But he sings it. Now he's doing the robot.", fn=s_mayor, music=1.1, pad=.35, sfx=P((.02, 'pop', .5), (.45, 'boom', .6))),
    dict(say="[fast] Dad's knees have gone. The vicar's stuck in the splits. [drama] And Santa can't land.", fn=s_chaos, music=1.1, pad=.35, sfx=P((.02, 'thud', .5), (.25, 'thud', .5), (.55, 'whoosh', .5))),
    dict(say="[n] Someone has to sing a song nobody can dance to. [flat] Everyone looks at me.", fn=s_look, music=.6, pad=.4, sfx=P((.02, 'riser', .4), (.5, 'scratch', .6))),
    dict(say="[n] So I sing. [flat] It's really bad. Everybody stops.", fn=s_sing, music=.3, pad=.4, sfx=P((.05, 'sad_trombone', .4), (.5, 'power_down', .5))),
    dict(say="[whisper] Silence. [drama] Then old Mr Finch stands up.", fn=s_finch, music=.3, pad=.4, sfx=P((.4, 'riser', .4),)),
    dict(say="[sad] He hasn't danced in forty years. Not since his wife.", fn=s_wife, music=.4, pad=.5, sfx=P()),
    dict(say="[n] But he dances to my singing. [up] He says she was the worst singer in town too.", fn=s_dance, music=.9, pad=.4, sfx=P((.02, 'ding', .5), (.5, 'cheer', .4))),
    dict(say="[n] Now every Christmas Eve, we do a duet. [flat] Nobody else is allowed to listen.", fn=s_duet, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.5, 'ding', .5))),
    dict(say="[q] What would you make the whole town dance to?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.4, 'cheer', .4))),
]
