"""Short 135 — 'In this town, you're as old as you act.' Grandad found the bubble wrap (he's four); Dad complained about the heating (ninety one); Mr Hale watched one TikTok (twelve, says it's giving). Ivy (10) has been forty three since she was six: Mum works nights, so she does the lists, pays the milkman, has a bad back. Christmas Eve the presents arrive and the whole town gets excited: the mayor's three, Dad's two, Grandad's a baby in a pram. Someone has to cook the turkey (she's sixty), stop Dad eating the tinsel (eighty); by midnight she's a hundred and four and talks about the weather. Nan sits next to her: a hundred and two in real years, nine in acting years. 'You've forgotten how to be ten,' and a snowball in the face. Snowball back, a sledge, a snow angel: the counter goes down. Christmas morning she's ten for the first time ever. Nobody cooked the turkey: beans on toast, best Christmas ever. Mum gets home from her night shift: she's eleven now. 'How old do you act? Be honest.' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE, classroom, class_env
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env, to_screen
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_, house
from v108 import tbl
from v109 import MAYOR
from v124 import pram
from v126 import phone, poof
from lib4 import turkey

OUTFILE = 'Short 135 - As Old As You Act.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1350; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", "He's four.": "He's 4.", 'ninety one.': '91.', 'twelve now.': '12 now.', 'forty three': '43', 'six.': '6.',
           "The mayor's three.": "The mayor's 3.", "Dad's two.": "Dad's 2.", "I'm sixty.": "I'm 60.", "I'm eighty.": "I'm 80.",
           'a hundred and four.': '104.', 'a hundred and two.': '102.', "she's nine.": "she's 9.", 'how to be ten.': 'how to be 10.',
           "I'm ten.": "I'm 10.", "eleven now.": "11 now."}
HIGHLIGHT = ['old', 'act', 'bubble', 'wrap', 'heating', 'tiktok', 'giving', 'ivy', '43', 'lists', 'back', 'excited', 'baby', 'pram', 'turkey', 'tinsel',
             '104', 'weather', 'nan', '102', '9', 'snowball', 'sledge', 'angel', '10', 'beans', 'best', 'mum', '11', 'honest']

IVY = dict(skin=SKIN2, shirt=hexc('8a4fd8'), sleeve=hexc('8a4fd8'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('2a1a12'), 'long'), scale=.82, seed=1351)
NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt'])
GD = dict(GRANDAD, glasses=None); HALE0 = dict(HALE, glasses=None)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); Z = 3.4
GREYH = hexc('d8d8dc')
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def street(t, n=16, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night)] + (snow(t, (0, 0, 0), n, 18) if n else [])
def age_tag(c, p, n, col=(120, 255, 120)):
    x, y = to_screen(c, p); return (ui.label_tag('AGE: %s' % n, bg=(20, 20, 30), fg=col, size=56), int(x), int(max(150, y)))
def ivy_old(k):
    """Ivy aged by k (0 = ten, 1 = a hundred and four): grey hair, glasses"""
    hc = lerpv(hexc('2a1a12'), GREYH, min(1, k * 1.3))
    s = dict(IVY, hair=(hc, 'bun' if k > .3 else 'long'))
    if k > .45: s['glasses'] = hexc('222222')
    return s
def stick(h): return [box(M(h, T(0, -1.25, .25), S(.14, 2.6, .14)), hexc('6a4424'), .05, .03), box(M(h, T(.2, .0, .25), S(.5, .14, .14)), hexc('6a4424'), .05, .03)]
def bubblewrap(m): return [box(M(m, S(3.0, .08, 2.0)), hexc('d8ecf8'), .5, .02)] + [ball(M(m, T(-1.2 + .4 * i, .08, -.7 + .45 * j), S(.18)), hexc('e8f6ff'), .7) for i in range(7) for j in range(4)]
def radiator(x, z): return [box(M(T(x, 1.6, z), S(2.4, 2.0, .3)), hexc('f0f0f0'), .2, .05)] + [box(M(T(x - 1.0 + .4 * i, 1.6, z + .18), S(.14, 1.8, .08)), hexc('dcdcdc'), .2, 0) for i in range(6)]
def cardi(s): return dict(s, shirt=hexc('9a8a6a'), sleeve=hexc('9a8a6a'), hair=(GREYH, 'flat'), glasses=hexc('222222'))
def lists(h): return [box(M(h, T(0, -.3, .45), Rx(-1.0), S(1.2, 1.6, .06)), WHITE, .05, .02)] + [box(M(h, T(-.1, -.3 + .45 - .3 * i, .45 + .12), Rx(-1.0), S(.8, .06, .02)), hexc('333333')) for i in range(4)]
def mug(h): return [cyl(M(h, T(0, -.1, .4), S(.45, .6, .45)), hexc('e8e0d0'), .2)]
def tinsel(h): return [box(M(h, T(.1 * math.sin(i), -.2 - .3 * i, .45), Rz(.6 * i), S(.5, .16, .16)), hexc('ffd23a') if i % 2 else hexc('c0c8d8'), .9, .02) for i in range(5)]
def lolly(h): return [box(M(h, T(0, .2, .3), S(.08, .9, .08)), WHITE), ball(M(h, T(0, .75, .3), S(.45, .45, .14)), hexc('ff4a8a'), .3)]
def snowball(p, s=.5): return [ball(M(T(*p), S(s)), hexc('f6f8ff'), .1)]
def beans(m): return [cyl(M(m, S(1.3, .08, 1.3)), WHITE, .2), box(M(m, T(0, .14, 0), S(1.3, .16, 1.0)), hexc('d9a050'), 0, .05)] + [ball(M(m, T(-.4 + .2 * (i % 5), .3, -.3 + .2 * (i // 5)), S(.14, .1, .12)), hexc('e0602a'), .4) for i in range(20)]
def sledge(m): return [box(M(m, T(0, .45, 0), S(3.0, .2, 1.4)), hexc('d42a2a'), .1, .06)] + [box(M(m, T(0, .15, q * .6), S(3.2, .1, .1)), hexc('c0c0c8'), .5) for q in (-1, 1)] + [box(M(m, T(1.6, .35, q * .6), Rz(.8), S(.6, .1, .1)), hexc('c0c0c8'), .5) for q in (-1, 1)]
def garden(t, n=40): return snowy_garden(t) if n else snowy_garden(t)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45)

def s_hook(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(-2.4, 0, 1.4), Ry(.4)), dict(GD, scale=.5), dict(mouth='grin', eyes='happy', larm=(2.6, .4), rarm=(2.6, .4), jump=.4 * abs(math.sin(t * 7))), t) + character(M(T(2.4, 0, 1.4), Ry(-.4)), cardi(DAD0), dict(DOWN, mouth='flat', eyes='tired', lean=.3), t)
    c = fc(3.2, 1.4, sg, 40, 36, 5.6, .1)
    return dict(items=items, cam=c, env=day_env(), ov=[st("YOU'RE AS OLD AS YOU ACT", t, .1, size=62, y=300, rot=-3)], cap_y=1600)
def s_gd(t, d, G):
    sg = t / d; c = fc(1.7, 1.6, sg, 40, 35, 4.2, .1)
    items = lounge_(t) + bubblewrap(M(T(0, .05, 2.4))) + character(M(T(0, 0, 1.6)), dict(GD, scale=.5), dict(mouth='grin', eyes='happy', larm=(1.2 + .6 * math.sin(t * 12), .3), rarm=(1.2 - .6 * math.sin(t * 12), .3), jump=.3 * abs(math.sin(t * 9))), t)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('GRANDAD', 300, size=90)] + ([age_tag(c, (0, 3.0, 1.6), 4)] if sg > .45 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; c = frame_cam([(-2.0, 0, 1.4), (2.6, 0, 1.4)], (0, .08, 1), fov=lerp(40, 37, ease(sg)), margin=1.1, height=6.6)
    items = lounge_(t) + radiator(1.8, -.2) + character(M(T(-.6, 0, 1.4), Ry(.5)), cardi(DAD0), dict(mouth='open', talk=1, eyes='tired', lean=.35, larm=(.1, .05), rarm=(1.1, .5)), t)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('DAD', 300, size=90), ] + ([age_tag(c, (-.6, 5.6, 1.4), 91, (255, 120, 120))] if sg > .45 else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; c = fc(1.5, 1.6, sg, 40, 35, 4.0, .1)
    items = classroom(t) + character(M(T(0, 0, 1.6)), dict(HALE0, scale=.66, hat=('backcap', hexc('d42a2a'))), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, .2), rprop=phone, hyaw=.0, lean=-.1), t)
    return dict(items=items, cam=c, env=class_env(t), ov=[tag('MR HALE', 300, size=90)] + ([age_tag(c, (0, 3.6, 1.6), 12), st("IT'S GIVING", t, d * .6, size=90, y=1360, bg=(200, 60, 200))] if sg > .4 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; c = fc(1.3, 1.6, sg, 40, 35, 4.4, .1)
    items = street(t) + character(M(T(0, 0, 1.6)), IVY, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(1.0, .2), rprop=lists), t)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('IVY, 10', 300, size=90)] + ([age_tag(c, (0, 4.4, 1.6), 43, (255, 210, 60))] if sg > .5 else []), cap_y=1600)
def s_lists(t, d, G):
    sg = t / d; b = sg > .55
    items = kitchen(t) + tbl(Z) + character(M(T(.6, .8, Z - 2.3)), IVY, dict(mouth='flat', eyes=L, lean=.25 if b else 0, larm=(1.2, .2) if not b else (.4, -.6), rarm=(1.0, .2), rprop=mug if b else lists), t)
    items += [box(M(T(-2.2, 2.6, Z - .1), S(1.0, .1, 1.3)), WHITE, .05, .02), box(M(T(-2.2, 2.8, Z - .3), S(.9, .1, .1)), hexc('d42a2a'))]
    return dict(items=items, cam=fc(2.4, Z - 1, sg, 40, 36, 7.2, .14), env=kenv(), ov=[tag('MUM WORKS NIGHTS', 300, size=80)] + ([st('BAD BACK', t, d * .55, size=90, y=460)] if b else []), cap_y=1600)
def s_eve(t, d, G):
    sg = t / d
    items = street(t, night=True) + crowd(t, 12, 0, -2.5, spread=(9, 3), seed=4, dance=1.0, face_to=(0, 8)) + [i for k in range(5) for i in gift(M(T(-4 + 2 * k, .6 + .3 * math.sin(t * 6 + k), 2.2)), hexc(('d42a2a', '2f7de0', 'ffd23a', '3aa65a', '9a4fe0')[k]))]
    return dict(items=items, cam=cam((0, 4.6, 14), (0, 3.0, 0), 42), env=nt(), ov=[tag('CHRISTMAS EVE', 300, size=84)] + ([st('EVERYONE: EXCITED', t, d * .45, size=84, y=460, bg=(40, 170, 90))] if sg > .45 else []), cap_y=1600)
def s_tiny(t, d, G):
    sg = t / d; c = fc(3.4, 1.6, sg, 40, 37, 4.2, .1); j = lambda k: .4 * abs(math.sin(t * 8 + k))
    items = street(t, night=True) + character(M(T(-3.2, 0, 1.6), Ry(.4)), dict(MAYOR, scale=.48), dict(mouth='grin', eyes='happy', larm=(2.6, .4), rarm=(2.6, .4), jump=j(0)), t)
    items += character(M(T(0, 0, 1.6)), dict(DAD0, scale=.42), dict(mouth='grin', eyes='happy', larm=(1.5, .3), rarm=(1.0, .3), rprop=lolly, jump=j(1)), t)
    items += pram(M(T(3.2, 0, 1.2), Ry(-.4), S(.75)), t, 'happy')
    return dict(items=items, cam=c, env=nt(), ov=[age_tag(c, (-3.2, 2.8, 1.6), 3), age_tag(c, (0, 2.5, 1.6), 2)] + ([tag('GRANDAD: 0', 1400, dark=True, size=70)] if sg > .55 else []), cap_y=1600)
def s_turkey(t, d, G):
    sg = t / d; c = fc(2.4, Z - 1, sg, 40, 36, 7.2, .14)
    items = kitchen(t) + tbl(Z) + turkey(M(T(1.6, 2.35, Z - .2), S(.9))) + character(M(T(-.6, .8, Z - 2.3)), ivy_old(.4), dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.4, .3)), t)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('SOMEBODY HAS TO', 300, size=80)] + ([age_tag(c, (-.6, 5.4, Z - 2.3), 60, (255, 210, 60))] if sg > .5 else []), cap_y=1600)
def s_tinsel(t, d, G):
    sg = t / d; c = fc(2.6, 1.6, sg, 40, 36, 5.4, .1)
    items = lounge_(t) + character(M(T(-1.8, 0, 1.6), Ry(.5)), dict(DAD0, scale=.42), dict(mouth='open', eyes='happy', larm=(.1, .05), rarm=(1.6, .1), rprop=tinsel, jump=.2 * abs(math.sin(t * 9))), t)
    items += character(M(T(1.6, 0, 1.6), Ry(-.5)), ivy_old(.7), dict(mouth='flat', eyes='tired', lean=.4, larm=(.1, .05), rarm=(.3, .1), rprop=stick), t)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('NO TINSEL, DAD', 300, size=80)] + ([age_tag(c, (1.6, 4.2, 1.6), 80, (255, 120, 120))] if sg > .45 else []), cap_y=1600)
def s_104(t, d, G):
    sg = t / d; c = fc(1.4, 1.6, sg, 40, 35, 4.4, .1)
    items = street(t, night=True) + character(M(T(0, 0, 1.6)), ivy_old(1.0), dict(mouth='open', talk=1, eyes='tired', lean=.5, larm=(.1, .05), rarm=(.3, .1), rprop=stick), t)
    return dict(items=items, cam=c, env=nt(), ov=[(ui.label_tag('MIDNIGHT', bg=(20, 20, 30), fg=(255, 255, 255), size=80), 540, 300), age_tag(c, (0, 4.4, 1.6), 104, (255, 90, 60))] + ([st('"BIT NIPPY, ISN\'T IT"', t, d * .55, size=70, y=1360, bg=(70, 110, 200))] if sg > .55 else []), cap_y=1600)
def bench(x, z): return [box(M(T(x, 1.4, z), S(5.0, .2, 1.4)), hexc('7a5232'), 0, .04), box(M(T(x, 2.4, z - .65), S(5.0, 1.4, .16)), hexc('7a5232'), 0, .04)] + [box(M(T(x + q * 2.1, .7, z), S(.2, 1.4, 1.2)), hexc('3a3a3a')) for q in (-1, 1)]
def s_nan(t, d, G):
    sg = t / d; c = fc(2.0, 1.6, sg, 40, 36, 5.0, .1)
    items = street(t, night=True) + bench(0, 1.2) + character(M(T(1.2, 1.5, 1.5)), ivy_old(1.0), dict(SIT, mouth='flat', eyes='tired', larm=(.4, .1), rarm=(.4, .1)), t)
    items += character(M(T(-1.2, 1.5, 1.5)), dict(NAN0, hat=('headband', hexc('ff4a8a'))), dict(SIT, mouth='grin', eyes='happy', larm=(.4, .1), rarm=(.4, .1), hyaw=.4), t)
    ov = [age_tag(c, (1.2, 5.0, 1.5), 104, (255, 90, 60))]
    if sg > .3: ov.append(tag('NAN: 102 REAL YEARS', 1380, dark=True, size=66))
    if sg > .65: ov.append(age_tag(c, (-1.2, 6.0, 1.5), 9))
    return dict(items=items, cam=c, env=nt(), ov=ov, cap_y=1600)
def s_ball(t, d, G):
    sg = t / d; k = min(1, max(0, (sg - .5) / .25)); hit = sg > .75
    items = street(t, night=True) + character(M(T(-2.2, 0, 1.6), Ry(.6)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.8 - 2.2 * k, .2)), t)
    items += character(M(T(2.0, 0, 1.6), Ry(-.6)), ivy_old(1.0), dict(mouth='shock' if hit else 'flat', eyes='closed' if hit else 'tired', lean=.4, larm=(.1, .05), rarm=(.3, .1), rprop=stick), t)
    if 0 < k < 1: items += snowball((lerp(-2.0, 2.0, k), 4.2 + math.sin(k * math.pi), 1.8))
    if hit: items += [ball(M(T(2.0 + .4 * math.cos(a), 3.7 + .4 * math.sin(a), 2.4), S(.22)), hexc('f6f8ff'), .1) for a in range(6)]
    return dict(items=items, cam=fc(3.0, 1.6, sg, 40, 37, 5.2, .1), env=nt(), ov=[tag("YOU'VE FORGOTTEN HOW TO BE 10", 300, size=54)], cap_y=1600, shake=.08 if .75 < sg < .85 else 0, flash=.5 if .75 < sg < .8 else 0)
def s_play(t, d, G):
    sg = t / d; n = int(round(lerp(104, 30, ease(sg)))); k = 1 - ease(min(1, sg * 1.4)) * .7
    x = lerp(-5, 5, (sg * 2) % 1)
    if sg < .5:
        items = garden(t) + sledge(M(T(x, 0, 1.6))) + character(M(T(x, .6, 1.6)), ivy_old(k), dict(SIT, mouth='grin', eyes='happy', larm=(2.4, .6), rarm=(2.4, .6)), t)
        c = cam((x * .8, 4.0, 15), (x * .8, 2.2, 1.6), 42)
    else:
        a = math.sin(t * 8)
        items = garden(t) + character(M(T(0, .4, 1.6), Rx(-1.45)), ivy_old(k), dict(mouth='grin', eyes='happy', larm=(1.6 + .8 * a, 1.2), rarm=(1.6 + .8 * a, 1.2), lleg=.3 * a, rleg=-.3 * a), t)
        c = cam((0, 13, 3.5), (0, 0, -.6), 50)
    return dict(items=items, cam=c, env=day_env(), ov=[(ui.label_tag('AGE: %d' % n, bg=(20, 20, 30), fg=(120, 255, 120), size=80), 540, 1380)], cap_y=1600)
def s_ten(t, d, G):
    sg = t / d; c = fc(1.3, 1.6, sg, 40, 35, 4.4, .1)
    items = garden(t) + character(M(T(0, 0, 1.6)), IVY, dict(mouth='grin', eyes='happy', larm=(2.6, .5), rarm=(2.6, .5), jump=.4 * abs(math.sin(t * 6))), t)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('CHRISTMAS MORNING', 300, size=80), age_tag(c, (0, 4.6, 1.6), 10)], cap_y=1600)
def s_beans(t, d, G):
    sg = t / d
    items = kitchen(t) + tbl(Z) + beans(M(T(-1.6, 2.4, Z))) + beans(M(T(1.6, 2.4, Z))) + beans(M(T(0, 2.4, Z + .3)))
    for x, s in ((-2.2, dict(GD, scale=.5)), (-.2, IVY), (2.0, NAN0)): items += character(M(T(x, .8 if s is not NAN0 else .8, Z - 2.3)), s, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.2, .2)), t)
    return dict(items=items, cam=fc(3.0, Z - 1, sg, 40, 37, 7.2, .14), env=kenv(), ov=[tag('BEANS ON TOAST', 300, size=86)] + ([st('BEST CHRISTMAS EVER', t, d * .55, size=80, y=460, bg=(40, 170, 90))] if sg > .55 else []), cap_y=1600)
def s_mum(t, d, G):
    sg = t / d; c = fc(2.4, 1.6, sg, 40, 36, 5.0, .1)
    items = garden(t) + character(M(T(-1.6, 0, 1.6), Ry(.5)), dict(MUM0, hat=('beanie', hexc('3aa65a'))), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.6, .3), jump=.3 * abs(math.sin(t * 6))), t)
    items += character(M(T(1.6, 0, 1.6), Ry(-.5)), IVY, dict(mouth='grin', eyes='happy', larm=(2.6, .5), rarm=(2.6, .5)), t) + snowball((-1.0, 5.6, 2.0), .4)
    ov = [age_tag(c, (1.6, 4.4, 1.6), 10)] + ([age_tag(c, (-1.6, 5.6, 1.6), 11)] if sg > .3 else [])
    if sg > .55: ov.append(tag('HOW OLD DO YOU ACT?', 1380, dark=True, size=66))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, you're as old as you act.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.3, 'boom', .7))),
    dict(say="[n] Grandad found the bubble wrap. [flat] He's four.", fn=s_gd, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.2, 'pop', .4), (.35, 'pop', .4), (.5, 'ding', .5))),
    dict(say="[n] Dad complained about the heating. [flat] He's ninety one.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[n] Mr Hale watched one TikTok. [up] He's twelve now. [flat] He says it's giving.", fn=s_hale, music=1.0, pad=.35, sfx=P((.02, 'notif', .5), (.45, 'ding', .5), (.65, 'boom', .5))),
    dict(say="[up] Me? I'm Ivy. I'm ten. [flat] But I've been forty three since I was six.", fn=s_me, music=.95, pad=.4, sfx=P((.02, 'pop', .4), (.5, 'ding', .5))),
    dict(say="[n] Mum works nights. So I do the lists. I pay the milkman. [flat] I've got a bad back.", fn=s_lists, music=.9, pad=.4, sfx=P((.02, 'whoosh', .3), (.55, 'thud', .5))),
    dict(say="[drama] But on Christmas Eve, the presents arrive. [n] And the whole town gets excited.", fn=s_eve, music=1.1, pad=.3, sfx=P((.02, 'riser', .4), (.45, 'cheer', .6))),
    dict(say="[n] The mayor's three. Dad's two. [flat] Grandad's a baby. In a pram.", fn=s_tiny, music=1.1, pad=.35, sfx=P((.02, 'pop', .5), (.3, 'pop', .5), (.55, 'boom', .5))),
    dict(say="[n] Somebody has to cook the turkey. [flat] I'm sixty.", fn=s_turkey, music=.8, pad=.3, sfx=P((.02, 'whoosh', .3), (.5, 'ding', .5))),
    dict(say="[n] Somebody has to stop Dad eating the tinsel. [flat] I'm eighty.", fn=s_tinsel, music=.8, pad=.3, sfx=P((.02, 'whoosh', .3), (.45, 'ding', .5))),
    dict(say="[n] By midnight, I'm a hundred and four. [flat] I've started talking about the weather.", fn=s_104, music=.6, pad=.4, sfx=P((.02, 'ding', .4), (.55, 'sad_trombone', .4))),
    dict(say="[drama] Then Nan sits next to me. Nan's a hundred and two. [n] Real years. In acting years, [up] she's nine.", fn=s_nan, music=.6, pad=.4, sfx=P((.3, 'pop', .5), (.65, 'ding', .6))),
    dict(say="[n] She says, you've forgotten how to be ten. [flat] Then she throws a snowball at my face.", fn=s_ball, music=.7, pad=.4, sfx=P((.5, 'whoosh', .6), (.75, 'thud', .8))),
    dict(say="[n] So I throw one back. [up] Then a sledge. Then a snow angel.", fn=s_play, music=1.1, pad=.3, sfx=P((.02, 'whoosh', .5), (.5, 'whoosh', .5), (.9, 'ding', .5))),
    dict(say="[up] On Christmas morning, I'm ten. [n] For the first time ever.", fn=s_ten, music=1.1, pad=.4, sfx=P((.02, 'riser', .4), (.4, 'cheer', .6))),
    dict(say="[n] Nobody cooked the turkey. We had beans on toast. [up] Best Christmas ever.", fn=s_beans, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.55, 'cheer', .5))),
    dict(say="[n] Then Mum gets home from her night shift. [up] She's eleven now. [q] How old do you act? Be honest.", fn=s_mum, music=1.0, pad=1.2, sfx=P((.02, 'door', .5), (.3, 'ding', .5))),
]
