"""Short 165 — 'In this town, on Boxing Day, you have to live in the box your best present came in.' Nan got a new telly (her box has a porch); Dad got a watch (folded up since seven); Mr Hale got a pen (hasn't sat down since breakfast). Kit (10) is the only one whose best present didn't come in a box: it was a puppy, so they live outside, in the snow. This year the bin lorry comes early and takes every box in town: Dad first (fits straight in), then Mr Hale, Nan's porch, the whole street. Only Kit and the puppy are left, so Kit stands in front of the lorry. The bin man gets out: he's never had a present, not once; he takes everyone's boxes just to see what it feels like. So the whole town climbs out and wraps him up. Now he lives in the biggest box in town, and the puppy visits on weekends. 'What box would you be living in today?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE
from v19 import pop
from v64 import tag, st, day_env
from v123 import dg, SPOT
from v126 import street as street126
from v145 import fc
from v96 import lorry

OUTFILE = 'Short 165 - Live In Your Present Box.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 98; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1650; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10."}
HIGHLIGHT = ['boxing', 'box', 'telly.', 'porch.', 'watch.', 'seven.', 'pen.', 'breakfast.', 'kit.', 'puppy.', 'snow.', 'lorry', 'every', 'dad.', 'street.', 'left.',
             'present.', 'once.', 'feels', 'wrap', 'biggest', 'weekends.', 'today?']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
KIT = dict(skin=SKIN2, shirt=hexc('e0402a'), sleeve=hexc('e0402a'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('3a2414'), 'curly'), hat=('beanie', hexc('2e6ad0')), scale=.8, seed=1651)
BINMAN = dict(skin=SKIN, shirt=hexc('ff8a1f'), sleeve=hexc('ff8a1f'), stripe=hexc('f4f070'), pants=hexc('2a3a5a'), hair=(hexc('6a5a4a'), 'flat'), hat=('beanie', hexc('2a3a5a')), seed=1652)
CARD = hexc('c49a6c'); CARD2 = hexc('a87e52'); BLUE = (40, 120, 220); GOLD = (230, 180, 40)

def cbox(x, z, w, h, d, y=0.0, open_=True, label=None, yaw=0.0):
    """cardboard box with open flaps; feet at (x, y, z)"""
    m = M(T(x, y, z), Ry(yaw))
    o = [box(M(m, T(0, h / 2, 0), S(w, h, d)), CARD, 0, .04), box(M(m, T(0, h * .55, d / 2 + .01), S(w * .16, h * .9, .02)), hexc('d8c090'), 0, 0)]
    if open_:
        o += [box(M(m, T(0, h, s * d / 2), Rx(-s * .5), T(0, .0, s * d * .2), S(w, .06, d * .4)), CARD2, 0, .01) for s in (-1, 1)]
    if label: o += [box(M(m, T(-w * .25, h * .35, d / 2 + .03), S(w * .3, h * .22, .02)), WHITE, 0, 0)]
    return o
def inbox(x, z, w, h, d, sty, pose, t, sink=None, yaw=0.0):
    """character standing inside a box so only the head pokes out"""
    sc = sty.get('scale', 1.0); s = sink if sink is not None else h - 3.6 * sc
    return cbox(x, z, w, h, d, yaw=yaw) + character(M(T(x, s - 0.0, z), Ry(yaw)), sty, pose, t)
def street(t, n=14): return street126(t, n=n)
def porchbox(x, z, t):
    o = cbox(x, z, 7.0, 6.0, 5.0)
    o += [box(M(T(x - 1.4, 1.6, z + 2.52), S(1.6, 3.2, .05)), hexc('5a3a22'), 0, .02), box(M(T(x + 1.6, 3.6, z + 2.52), S(1.6, 1.3, .05)), (1, .85, .5), .8, 0)]
    o += [box(M(T(x, 3.7, z + 4.0), Rx(.25), S(4.2, .2, 3.2)), hexc('8a3a2a'), 0, .03)] + [box(M(T(x + q * 1.8, 1.8, z + 5.3), S(.22, 3.6, .22)), WHITE) for q in (-1, 1)]
    o += [box(M(T(x, .15, z + 4.0), S(4.2, .3, 3.2)), hexc('b08a5a'), 0, .03)]
    return o
def puppy(x, z, t, yaw=0.0, s=.8): return dg(M(T(x, 0, z), Ry(yaw)), t, **SPOT, s=s, happy=True)[0]
def wrapped(x, z, s, t):
    return gift(M(T(x, s / 2, z)), hexc('d42a2a'), (1.0, .85, .2), s)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = street(t)
    items += inbox(-4.2, 1.0, 2.4, 3.4, 2.4, DAD0, P_(mouth='flat', eyes='tired'), t) + inbox(0, 0.4, 3.0, 3.0, 2.6, NAN0, P_(mouth='smile', eyes='happy'), t) + inbox(4.2, 1.0, 1.8, 3.8, 1.8, HALE, P_(eyes='wide'), t)
    ov = [st('BOXING DAY', t, .05, size=110, y=300, rot=-3, bg=(212, 42, 42))] + ([st('= LIVE IN THE BOX', t, d * .5, size=84, y=450, bg=BLUE)] if sg > .5 else [])
    return dict(items=items, cam=fc(3.4, .8, sg, 36, 31, 3.4, .1), env=day_env(), ov=ov, cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = street(t) + porchbox(0, -1.5, t) + character(M(T(.4, 0, 5.0)), NAN0, P_(mouth='smile', eyes='happy', rarm=(1.6, .3) if sg > .5 else (.1, .05)), t)
    return dict(items=items, cam=fc(3.6, 3.0, sg, 42, 37, 5.2, .1), env=day_env(), ov=[tag('NAN', 300, size=100), st('NEW TELLY', t, .2, size=96, y=440, bg=BLUE)] + ([st('BOX HAS A PORCH', t, d * .5, size=80, y=590, bg=GOLD)] if sg > .5 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = street(t) + inbox(0, 2.0, 1.9, 1.6, 1.9, DAD0, P_(mouth='sad', eyes='tired', hpitch=.1), t, sink=-2.1)
    items += [box(M(T(0, .2, 3.1), S(1.0, .25, .3)), hexc('2a2a30'), .4, .05)]
    return dict(items=items, cam=fc(1.2, 2.0, sg, 38, 32, 2.6, .05), env=day_env(), ov=[tag('DAD', 300, size=100), st('GOT A WATCH', t, .2, size=96, y=440, bg=(120, 70, 30))] + ([st('FOLDED UP SINCE 7AM', t, d * .5, size=70, y=590, bg=BLUE)] if sg > .5 else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; items = street(t) + inbox(0, 2.0, 1.7, 3.4, 1.7, HALE, P_(eyes='tired', mouth='flat'), t, sink=-.4)
    items += [box(M(T(0, 1.7, 2.87), S(.3, 2.6, .04)), hexc('1a3a8a'), .3, 0)]
    return dict(items=items, cam=fc(1.8, 2.0, sg, 38, 34, 4.4, .06), env=day_env(), ov=[tag('MR HALE', 300, size=100), st('GOT A PEN', t, .2, size=96, y=440, bg=(150, 70, 200))] + ([st("HASN'T SAT DOWN", t, d * .5, size=80, y=590, bg=BLUE)] if sg > .5 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t) + character(M(T(-.6, 0, 2.6), Ry(.15)), KIT, P_(mouth='grin', eyes='happy', rarm=(2.2, .4)), t) + puppy(1.6, 2.8, t, -.4)
    return dict(items=items, cam=fc(2.0, 2.6, sg, 40, 34, 3.8, .1), env=day_env(), ov=[tag('KIT, 10', 300, size=100)] + ([st('NO BOX', t, d * .45, size=110, y=440, bg=(212, 42, 42))] if sg > .45 else []), cap_y=1600)
def s_pup(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 40) + character(M(T(-1.2, 0, 2.4), Ry(.2)), KIT, P_(mouth='grin' if not b else 'flat', eyes='happy' if not b else 'tired', larm=(.1, .05), rarm=(.6, .4)), t) + puppy(1.0, 2.8, t, -.3, .9)
    ov = [st('IT WAS A PUPPY', t, .05, size=90, y=300, bg=GOLD)] + ([tag('SO WE LIVE OUTSIDE', 450, size=78)] if b else [])
    return dict(items=items, cam=fc(2.2, 2.4, sg, 40, 34, 3.8, .1), env=day_env(), ov=ov, cap_y=1600)
def s_lorry(t, d, G):
    sg = t / d; items = street(t) + lorry(lerp(-22, -4, ease(min(1, sg * 1.2))), 1.0, t)
    return dict(items=items, cam=frame_cam([(-9, 0, 1), (9, 0, 1)], (0, .12, 1), fov=40, margin=1.0, height=7.0), env=day_env(), ov=[st('THE BIN LORRY', t, .05, size=100, y=300, bg=(255, 138, 31))] + ([tag('COMES EARLY', 450, size=90)] if sg > .45 else []), cap_y=1600, shake=.05)
def s_every(t, d, G):
    sg = t / d; items = street(t) + lorry(-4, -2.0, t)
    for i, x in enumerate((-6, -2, 2, 6)):
        y = max(0, (sg - .1 * i) * 12) if sg > .1 * i else 0
        items += cbox(x + min(0, -(sg - .1 * i)) * 3, 3.0, 2.2, 2.2, 2.2, y=min(y, 6))
    return dict(items=items, cam=frame_cam([(-8, 0, 1), (8, 0, 3)], (0, .12, 1), fov=40, margin=1.0, height=7.5), env=day_env(), ov=[st('EVERY BOX IN TOWN', t, .1, size=88, y=300, bg=(212, 42, 42))], cap_y=1600, shake=.08)
def s_dad2(t, d, G):
    sg = t / d; k = ease(min(1, max(0, (sg - .3) / .5)))
    x = lerp(3.0, -1.5, k); y = 3.5 * math.sin(k * math.pi) + k * 4.0
    items = street(t) + lorry(-6, -1.0, t) + cbox(x, 2.0 - k * 2, 1.9, 1.6, 1.9, y=y) + character(M(T(x, y - 2.1, 2.0 - k * 2)), DAD0, P_(mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=frame_cam([(-6, 0, 0), (4, 0, 2)], (0, .12, 1), fov=40, margin=1.0, height=7.5), env=day_env(), ov=[tag('FIRST: DAD', 300, size=96)] + ([st('FITS STRAIGHT IN', t, d * .55, size=80, y=440, bg=GOLD)] if sg > .55 else []), cap_y=1600)
def s_street(t, d, G):
    sg = t / d; ph = 0 if sg < .3 else (1 if sg < .6 else 2)
    items = street(t) + lorry(lerp(-6, 6, sg), -1.0, t)
    if ph == 0: items += inbox(2.0, 3.0, 1.7, 4.6, 1.7, HALE, P_(mouth='shock', eyes='wide'), t, sink=.7)
    elif ph == 1: items += porchbox(2.0, 1.5, t)
    else:
        for i, x in enumerate((-6, -3, 0, 3, 6)): items += cbox(x, 3.4, 2.2, 2.4, 2.2, y=1.5 * abs(math.sin(t * 6 + i)))
    lab = st(('MR HALE', "NAN'S PORCH", 'THE WHOLE STREET')[ph], t, d * (0, .3, .6)[ph], size=(100, 96, 80)[ph], y=300, bg=(212, 42, 42))
    return dict(items=items, cam=frame_cam([(-7, 0, 1), (7, 0, 3)], (0, .12, 1), fov=40, margin=1.0, height=7.5), env=day_env(), ov=[lab], cap_y=1600, shake=.06)
def s_left(t, d, G):
    sg = t / d; items = street(t, 40) + character(M(T(-.9, 0, 2.6), Ry(.2)), KIT, P_(mouth='sad', eyes='wide', hyaw=.3 * math.sin(t * 2)), t) + puppy(1.1, 2.9, t, -.3)
    return dict(items=items, cam=fc(2.0, 2.6, sg, 40, 35, 3.8, .1), env=day_env(), ov=[tag('ONLY US LEFT', 300, size=96)], cap_y=1600, vig=.4)
def s_stand(t, d, G):
    sg = t / d; lx = lerp(-16, -8.2, ease(min(1, sg * 1.6)))
    items = street(t) + lorry(lx, 1.2, t) + character(M(T(1.0, 0, 2.0), Ry(-.7)), KIT, P_(mouth='flat', eyes='wide', larm=(1.6, 1.2), rarm=(1.6, 1.2)), t) + puppy(2.4, 2.8, t, -.8)
    return dict(items=items, cam=frame_cam([(-3.0, 0, 1.2), (3.0, 0, 2.0)], (.3, .12, 1), fov=40, margin=1.1, height=6.0), env=day_env(), ov=[st('STOP!', t, d * .5, size=140, y=300, bg=(212, 42, 42))] if sg > .5 else [], cap_y=1600, shake=.1 if sg < .6 else 0)
def s_binman(t, d, G):
    sg = t / d; b = sg > .4
    items = street(t) + lorry(-9, -1.5, t) + character(M(T(0, 0, 2.4)), BINMAN, P_(mouth='sad' if b else 'flat', eyes='tired' if b else 'open'), t)
    return dict(items=items, cam=fc(1.6, 2.4, sg, 40, 33, 4.4, .1), env=day_env(), ov=[tag('THE BIN MAN', 300, size=96)] + ([st('NEVER HAD A PRESENT', t, d * .4, size=72, y=440, bg=BLUE)] if b else []), cap_y=1600)
def s_why(t, d, G):
    sg = t / d; items = street(t) + character(M(T(-.4, 0, 2.4), Ry(.1)), BINMAN, P_(mouth='sad', eyes='tired', larm=(1.2, .3), rarm=(1.2, .3), rprop=lambda h: [box(M(h, T(0, -.2, .8), S(1.2, 1.2, 1.2)), CARD, 0, .04)]), t)
    items += character(M(T(2.4, 0, 3.0), Ry(-.6)), KIT, P_(mouth='sad', eyes='wide'), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 35, 4.4, .1), env=day_env(), ov=[st('JUST TO SEE', t, .2, size=100, y=300, bg=BLUE)] + ([tag('WHAT IT FEELS LIKE', 450, size=80)] if sg > .4 else []), cap_y=1600, vig=.35)
def s_wrap(t, d, G):
    sg = t / d; s = lerp(.3, 5.0, ease(min(1, sg * 1.3)))
    items = street(t) + (character(M(T(0, 0, 1.0)), BINMAN, P_(mouth='shock', eyes='wide'), t) if sg < .6 else wrapped(0, 1.0, 5.0, t) + character(M(T(0, 5.0 - 3.6, 1.0)), BINMAN, P_(mouth='grin', eyes='happy'), t))
    for i, (x, sty) in enumerate(((-5, DAD0), (-3.2, NAN0), (3.2, HALE), (5, MUM0))): items += character(M(T(x, 0, 3.2), Ry(-.15 * x)), sty, P_(mouth='grin', eyes='happy', larm=(1.6, .4), rarm=(1.6, .4)), t)
    items += character(M(T(0, 0, 4.4)), KIT, P_(mouth='grin', eyes='happy', rarm=(2.3, .4)), t)
    return dict(items=items, cam=frame_cam([(-5.5, 0, 3.2), (5.5, 0, 3.2), (0, 0, 1)], (0, .12, 1), fov=40, margin=1.02, height=7.0), env=day_env(), ov=[st('WE WRAP HIM UP', t, .1, size=96, y=300, bg=(212, 42, 42))], cap_y=1600, flash=.3 if abs(sg - .6) < .03 else 0)
def s_big(t, d, G):
    sg = t / d; items = street(t) + wrapped(-1.2, 0, 5.5, t) + character(M(T(-1.2, 5.5 - 3.6, 0)), BINMAN, P_(mouth='grin', eyes='happy', rarm=(2.0, .3)), t)
    if sg > .5: items += puppy(2.8, 2.6, t, -.4, .9) + character(M(T(4.4, 0, 2.2), Ry(-.4)), KIT, P_(mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=frame_cam([(-4.2, 0, 0), (5, 0, 2.4)], (0, .12, 1), fov=40, margin=1.05, height=7.6), env=day_env(), ov=[st('BIGGEST BOX IN TOWN', t, .1, size=80, y=300, bg=GOLD)] + ([tag('PUPPY: WEEKENDS', 450, size=80)] if sg > .5 else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; items = street(t) + cbox(0, 2.4, .7, .5, .7, open_=False) + [box(M(T(0, .52, 2.4), S(.72, .06, .72)), hexc('2a2a8a'), .3, 0)]
    return dict(items=items, cam=fc(.8, 2.4, sg, 36, 30, 1.4, .02), env=day_env(), ov=[tag('THE MAYOR', 300, size=100), st('GOT A RING', t, .2, size=96, y=440, bg=GOLD)] + ([st('NOT SEEN SINCE', t, d * .5, size=86, y=590, bg=(20, 20, 30))] if sg > .5 else []), cap_y=1600)
def s_porch(t, d, G):
    sg = t / d; items = street(t) + porchbox(0, -1.5, t) + character(M(T(-2.2, 0, 5.2), Ry(.3)), NAN0, P_(mouth='smile', eyes='happy', rarm=(1.4, .3)), t) + puppy(-.4, 5.4, t, 0, .8)
    items += character(M(T(3.4, 0, 5.4), Ry(-.5)), KIT, P_(mouth='grin', eyes='happy'), t)
    return dict(items=items, cam=frame_cam([(-3.6, 0, 3.4), (4.0, 0, 5.4)], (0, .12, 1), fov=40, margin=1.05, height=6.2), env=day_env(), ov=[tag("NAN'S PORCH", 300, size=96), st('PUPPY ALLOWED', t, d * .45, size=86, y=440, bg=(40, 150, 80))] if sg > .45 else [tag("NAN'S PORCH", 300, size=96)], cap_y=1600)
def s_inside(t, d, G):
    sg = t / d; items = room(floor=hexc('4a4a50'), wall=hexc('e8832a'), wall2=hexc('c86a1a'), w=16, d=12, h=9)
    for i, (x, z, sty) in enumerate(((-3.0, 1.0, NAN0), (0, .4, DAD0), (3.0, 1.0, MUM0))):
        items += inbox(x, z, 2.4, 3.0, 2.2, sty, P_(mouth='shock', eyes='wide', hyaw=.3 * math.sin(t * 3 + i)), t)
    items += inbox(1.4, 3.0, 1.7, 4.6, 1.7, HALE, P_(mouth='open', eyes='open', rarm=(2.0, .3)), t, sink=.7)
    return dict(items=items, cam=frame_cam([(-4, 0, 1), (4, 0, 3)], (0, .15, 1), fov=40, margin=1.05, height=6.0), env=env(INDOOR, sun_col=(.5, .45, .4), amb_sky=(.5, .45, .4), amb_gnd=(.3, .25, .2), shadow_center=(0, 2, 0), shadow_size=18), ov=[tag('INSIDE THE LORRY', 300, size=90)] + ([st('DETENTION!', t, d * .5, size=110, y=440, bg=(150, 70, 200))] if sg > .5 else []), cap_y=1600, shake=.08)
def s_card(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t) + character(M(T(0, 0, 2.6)), KIT, P_(mouth='grin', eyes='happy', larm=(1.3, .3), rarm=(1.3, .3), rprop=lambda h: [box(M(h, T(0, -.2, .8), S(1.6, 1.6, 1.6)), CARD, 0, .04)] if b else [box(M(h, T(0, -.4, .4), S(1.0, .7, .04)), WHITE, 0, .01)]), t) + puppy(2.0, 2.9, t, -.3)
    return dict(items=items, cam=fc(2.0, 2.6, sg, 40, 34, 3.8, .1), env=day_env(), ov=[st('THANK YOU CARD', t, .05, size=90, y=300, bg=(212, 42, 42))] + ([tag('IT CAME IN A BOX', 450, size=80)] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = street(t) + inbox(-3.6, 1.2, 2.4, 3.4, 2.4, DAD0, P_(mouth='smile', eyes='happy'), t) + character(M(T(0, 0, 2.6)), KIT, P_(mouth='grin', eyes='happy', rarm=(2.0, .3)), t) + puppy(2.0, 2.8, t, -.3)
    return dict(items=items, cam=fc(3.8, 2.0, sg, 40, 35, 4.2, .1), env=day_env(), ov=[st('WHAT BOX WOULD', t, .05, size=86, y=300, bg=(40, 150, 80)), st('YOU LIVE IN?', t, .15, size=100, y=440, bg=GOLD)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, on Boxing Day, [drama] you have to live in the box your best present came in.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .5))),
    dict(say="[n] Nan got a new telly. [flat] Her box has a porch.", fn=s_nan, music=1.0, pad=.1, sfx=P((.5, 'pop', .5),)),
    dict(say="[n] Dad got a watch. [flat] He's been folded up since seven.", fn=s_dad, music=1.0, pad=.1, sfx=P((.5, 'thud', .5),)),
    dict(say="[n] Mr Hale got a pen. [flat] He hasn't sat down since breakfast.", fn=s_hale, music=1.0, pad=.1, sfx=P((.5, 'pop', .5),)),
    dict(say="[n] The mayor got a ring. [flat] Nobody's seen him since.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] Me? I'm Kit. I'm ten. [n] The only one in town whose best present didn't come in a box.", fn=s_me, music=1.0, pad=.15, sfx=P((.45, 'ding', .4),)),
    dict(say="[up] It was a puppy. [flat] So we live outside. In the snow.", fn=s_pup, music=1.0, pad=.1, sfx=P((.1, 'pop', .4), (.5, 'huss', .3))),
    dict(say="[n] Nan feels sorry for us. [flat] She lets the puppy use her porch.", fn=s_porch, music=1.0, pad=.1, sfx=P((.5, 'pop', .4),)),
    dict(say="[n] But this year, the bin lorry comes early.", fn=s_lorry, music=.8, pad=.1, sfx=P((.05, 'riser', .4), (.5, 'buzz', .3))),
    dict(say="[drama] And it takes every box in town.", fn=s_every, music=1.0, pad=.1, sfx=P((.1, 'whoosh', .5), (.3, 'whoosh', .5), (.5, 'whoosh', .5))),
    dict(say="[n] First Dad. [flat] He fits straight in.", fn=s_dad2, music=1.0, pad=.1, sfx=P((.35, 'whoosh', .5), (.75, 'thud', .6))),
    dict(say="[n] Then Mr Hale. Then Nan's porch. [drama] Then the whole street.", fn=s_street, music=1.0, pad=.1, sfx=P((.1, 'thud', .5), (.4, 'thud', .5), (.65, 'boom', .5))),
    dict(say="[n] Inside the lorry, it's the whole town. [flat] Mr Hale is giving it a detention.", fn=s_inside, music=.9, pad=.1, sfx=P((.5, 'buzz', .4),)),
    dict(say="[flat] Only me and the puppy are left.", fn=s_left, music=.4, pad=.2, sfx=P((.3, 'huss', .3),)),
    dict(say="[up] So I stand in front of the lorry.", fn=s_stand, music=.9, pad=.1, sfx=P((.1, 'riser', .4), (.55, 'scratch', .5))),
    dict(say="[n] The bin man gets out. [sad] He's never had a present. Not once.", fn=s_binman, music=.4, pad=.15, sfx=P((.05, 'door', .5),)),
    dict(say="[sad] He just takes everyone's boxes. To see what it feels like.", fn=s_why, music=.4, pad=.2, sfx=P(),),
    dict(say="[n] So the whole town climbs out. [up] And we wrap him up.", fn=s_wrap, music=1.1, pad=.1, sfx=P((.3, 'pop', .4), (.6, 'cheer', .5))),
    dict(say="[up] Now he lives in the biggest box in town. [flat] The puppy visits on weekends.", fn=s_big, music=1.0, pad=.1, sfx=P((.1, 'ding', .4), (.55, 'pop', .4))),
    dict(say="[n] Every Boxing Day, he sends us a thank you card. [flat] It comes in a box.", fn=s_card, music=1.0, pad=.15, sfx=P((.5, 'pop', .5),)),
    dict(say="[q] What box would you be living in today?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
