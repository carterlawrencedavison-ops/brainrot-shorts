"""Short 111 — 'Losing our baby faces together' trend (an old photo of two people fades into a new one), family edition. Me and my brother in high chairs: best mates; now he owes me four pounds. Nan and Grandad: he carried her over the doorstep; now she carries him. Dad and his hair: they've split up (it's left with a suitcase). Mum wants one more photo. YOU CHOOSE: A everyone smile (forty goes, Grandad blinked in every one) / B do the baby one again (Dad's stuck in the high chair, and so is the fireman). Nan's put it on the wall anyway, 'so,' loops into 'this is us, losing our baby faces together.' ~28s loop."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from v97 import house

OUTFILE = 'Short 111 - Losing Our Baby Faces Together.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 96; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1110; HANDHELD = True; GRADE = True
CAP_FIX = {'Twenty sixteen': '2016', 'four pounds': '£4', 'forty goes': '40 goes'}
HIGHLIGHT = ['baby', 'faces', 'together', 'brother', '2016', 'mates', '4', '£4', 'nan', 'grandad', 'hair', 'split', 'smile', 'blinked', 'stuck', 'fireman', 'wall', '40']

ME = dict(skin=SKIN, shirt=hexc('2f9de0'), sleeve=hexc('2f9de0'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('6b3a1a'), 'spiky'), scale=.84, seed=1111)
BRO = dict(skin=SKIN, shirt=hexc('e0482f'), sleeve=hexc('e0482f'), pants=hexc('3a3f4a'), hair=(hexc('6b3a1a'), 'curly'), scale=.72, seed=1112)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None)
BALD = dict(DAD0, hair=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
def curl(c): return lambda hd: [box(M(hd, T(0, 1.34, 0), S(.12, .4, .12)), hexc(c)), box(M(hd, T(.12, 1.52, 0), Rz(-.8), S(.12, .34, .12)), hexc(c))]
def bab(s, food=False):
    return dict(s, hair=None, scale=.62, head_extra=lambda hd: curl('6b3a1a')(hd) + ([ball(M(hd, T(-.3, 1.3, .2), S(.7, .4, .7)), hexc('f0903a')), ball(M(hd, T(.35, .25, .64), S(.4, .3, .15)), hexc('f0903a'))] if food else []))

@functools.lru_cache(maxsize=16)
def polaroid(year):
    """white photo frame with the year written on the bottom strip"""
    im = Image.new('RGBA', (1080, 1920), (250, 248, 242, 255)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((46, 60, 1034, 1600), 14, fill=(0, 0, 0, 0), outline=(206, 200, 188, 255), width=5)
    d.text((540, 1752), year, font=ui.font(130), fill=(40, 40, 52), anchor='mm'); return im
def old(e, k=1.0): return env(e, sun_col=(.92, .78, .55), amb_sky=(.66, .56, .42), amb_gnd=(.42, .34, .24))
def photo(t, d, at, then, now, y0, y1, e0, e1, cam_, ov=None, dur=.1):
    """then() fades to now() through a white flash at fraction `at`"""
    sg = t / d; b = sg > at; fl = max(0, 1 - abs(sg - at) / dur)
    return dict(items=now(sg) if b else then(sg), cam=cam_, env=e1 if b else old(e0), ov=[(polaroid(y1 if b else y0), 540, 960)] + (ov(sg) if ov else []), flash=.9 * fl, flash_col=(255, 246, 228), cap_y=1500, vig=.12)
def fc(w, dz, sg, a=40, b=38, h=8, up=.08, m=1.12): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h, lift=-.9)
def chair_(m, tray=True, col='ffd23a'):
    o = [box(M(m, T(s * .95, 1.3, z), Rx(-z * .12), S(.2, 2.8, .2)), WHITE, 0, .04) for s in (-1, 1) for z in (-.8, .8)] + [box(M(m, T(0, 2.55, 0), S(2.0, .25, 1.8)), hexc(col), 0, .08), box(M(m, T(0, 3.6, -.85), S(2.0, 2.2, .25)), hexc(col), 0, .1), box(M(m, T(0, .8, .85), S(2.0, .18, .18)), WHITE)]
    return o + ([box(M(m, T(0, 3.25, 1.35), S(2.5, .2, 1.2)), WHITE, 0, .08)] if tray else []) + [box(M(m, T(s * 1.05, 3.0, .4), S(.16, .5, 1.8)), WHITE, 0, .04) for s in (-1, 1)]
SITB = dict(lleg=-1.5, rleg=-1.5)
def baby_at(x, z, s, t, i, yaw=0): 
    m = M(T(x, 0, z), Ry(yaw))
    return chair_(m, col=('8ad0ff', 'ff9a8a')[i]) + character(M(m, T(0, 1.65, .1)), bab(s, True), dict(SITB, mouth='grin' if i else 'smile', eyes='happy' if i else 'open', larm=(1.3 + .4 * math.sin(t * 9 + i), .3), rarm=(1.3 - .4 * math.sin(t * 9 + i), .3)), t) + [ball(M(m, T(.2, 3.45, 1.4), S(.9, .3, .6)), hexc('f0903a')), ball(M(m, T(-.6, 3.42, 1.5), S(.4, .2, .4)), hexc('5fae3a'))]
def babies(t, dz=4.4): return kitchen(t) + baby_at(-1.45, dz, ME, t, 0, .1) + baby_at(1.45, dz, BRO, t, 1, -.1)

def s_hook(t, d, G):
    now = lambda sg: kitchen(t) + character(M(T(-1.3, 0, 4.4), Ry(.1)), ME, dict(DOWN, mouth='flat', eyes='open'), t) + character(M(T(1.3, 0, 4.4), Ry(-.1)), BRO, dict(DOWN, mouth='grin', eyes='happy'), t)
    return photo(t, d, .58, lambda sg: babies(t), now, '2016', '2026', kenv(), kenv(), fc(2.5, 4.4, t / d, 41, 39, 6.6), lambda sg: [tag('LOSING OUR BABY FACES', 190, size=58)])
def iou(h): return [box(M(h, T(0, .1, .3), Rx(1.3), S(.9, .1, 1.2)), WHITE, .2, 0)]
def s_bro(t, d, G):
    def then(sg): # arms round each other, toddlers on the rug
        return lounge_(t) + character(M(T(-.85, 0, .9), Ry(.15)), bab(ME), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.2, .7), hroll=-.12), t) + character(M(T(.85, 0, .9), Ry(-.15)), bab(BRO), dict(mouth='grin', eyes='happy', rarm=(.1, .05), larm=(1.2, .7), hroll=.12), t)
    def now(sg):
        return lounge_(t) + character(M(T(-1.4, 0, .9), Ry(.4)), ME, dict(mouth='open', talk=1, eyes='open', brows='angry', larm=(.1, .05), rarm=(1.45, -.05)), t) + character(M(T(1.5, 0, .9), Ry(.25)), BRO, dict(mouth='smile', eyes='look', look=(1, .8), larm=(.1, .05), rarm=(.1, .05)), t)
    b = t / d > .58; c = fc(2.5, .9, t / d, 40, 37, 6.6) if b else fc(2.0, .9, t / d, 39, 37, 5.0)
    return photo(t, d, .58, then, now, '2016', '2026', cosy(t), cosy(t), c, lambda sg: [(ui.label_tag('OWES ME £4', bg=(214, 40, 50), fg=(255, 255, 255), size=92), 540, 230, 1.0, pop(t, d * .68))] if sg > .68 else [])
VEIL = lambda hd: [box(M(hd, T(0, 1.2, -.75), Rx(.12), S(1.5, 2.6, .1)), WHITE, .25, .04), cyl(M(hd, T(0, 1.42, 0), S(1.3, .16, 1.3)), hexc('ffd0e0'), .2)]
YNAN = dict(NAN0, shirt=WHITE, sleeve=WHITE, pants=WHITE, hair=(hexc('b5521f'), 'long'), head_extra=VEIL, scale=.92)
YGD = dict(GD, shirt=hexc('22283a'), sleeve=hexc('22283a'), pants=hexc('22283a'), hair=(hexc('2a1c12'), 'spiky'), tie=hexc('e8e8e8'))
def carry(t, who, carried, pw, pc, k=1.0):
    """who stands holding `carried` lying across their arms, both faces to camera"""
    o = character(M(T(0, 0, 0)), who, dict(dict(larm=(.95, .12), rarm=(.95, .12)), **pw), t)
    return o + character(M(T(2.45, 2.05 * k, 1.75), Rz(math.pi / 2 + .05), Ry(0)), carried, dict(dict(larm=(.1, .05), rarm=(.1, .05), lleg=-.2, rleg=-.05), **pc), t)
def porch(t, n): return ground(hexc('7fb06a') if n == 0 else hexc('e6ecf4')) + house(0, -8, 11, 8, 'a85a48') + (snow(t, (0, 0, 0), 18, 14) if n else [ball(M(T(x, .7, -3.4), S(1.2, 1.3, 1.2)), hexc('ff8ab0'), .1) for x in (-4, -2.8, 2.8, 4)])
def s_nan(t, d, G):
    then = lambda sg: porch(t, 0) + carry(t, YGD, YNAN, dict(mouth='grin', eyes='happy'), dict(mouth='grin', eyes='happy', hroll=-.3), .72)
    now = lambda sg: porch(t, 1) + carry(t, NAN0, GD, dict(mouth='smile', eyes='open'), dict(mouth='flat', eyes='open', hroll=-.3), .82)
    return photo(t, d, .6, then, now, '1966', '2026', day_env(), day_env(), fc(2.7, .8, t / d, 41, 39, 7.4), lambda sg: [st('STRONGER', t, d * .72, size=110, y=230)] if sg > .72 else [])
def wig(m, t, walk=0):
    c = hexc('3a2a1d'); o = [ball(M(m, T(0, 1.3, 0), S(1.9, 1.7, 1.7)), c)] + [ball(M(m, T(.75 * math.sin(a), 1.35 + .55 * math.cos(a), .25), S(.85)), c) for a in [i * .8 for i in range(8)]]
    o += [box(M(m, T(s * .3, 1.45, .98), S(.44, .3, .1)), BLACK, .05, .03) for s in (-1, 1)] + [box(M(m, T(0, 1.5, 1.0), S(.3, .08, .08)), BLACK)]
    o += [box(M(m, T(s * .35, .25 + .12 * max(0, math.sin(t * 12 + s)) , .1), S(.28, .5, .28)), SKIN, 0, .06) for s in (-1, 1)]
    return o + [box(M(m, T(1.35, .75, .3), S(.95, .85, .4)), hexc('b5783a'), 0, .08), box(M(m, T(1.35, 1.28, .3), S(.4, .25, .1)), hexc('6b4423'))]
def s_dad(t, d, G):
    HAIR = lambda hd: [ball(M(hd, T(x, 1.75 + .25 * (x == 0), z), S(1.15)), hexc('3a2a1d')) for x in (-.6, 0, .6) for z in (-.4, .3)] + [ball(M(hd, T(s * .85, .8, -.1), S(.8, 1.5, 1.0)), hexc('3a2a1d')) for s in (-1, 1)]
    then = lambda sg: lounge_(t) + character(M(T(0, 0, .9)), dict(DAD0, hair=None, head_extra=HAIR, shirt=hexc('ff8a2a'), sleeve=hexc('ff8a2a')), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.5, -.1)), t)
    now = lambda sg: lounge_(t) + character(M(T(-1.3, 0, .6), Ry(.2)), BALD, dict(mouth='sad', eyes='open', brows='sad', tear=True, larm=(.1, .05), rarm=(.1, .05)), t) + wig(M(T(1.2 + .9 * max(0, sg - .55), 0, 1.5), Ry(.15)), t)
    return photo(t, d, .5, then, now, '1998', '2026', cosy(t), cosy(t), fc(2.4, .8, t / d, 40, 38, 7.6), lambda sg: [st('SPLIT UP', t, d * .66, size=120, y=230)] if sg > .66 else [])
def group(t, poses, dz=.2):
    o = lounge_(t)
    for i, (x, z, s) in enumerate(((-3.0, 0, BALD), (-1.0, -.5, MUM0), (1.0, -.5, GD), (3.0, 0, NAN0), (-1.1, 1.6, ME), (1.0, 1.6, BRO))): o += character(M(T(x, .9 if z < 1 else 0, z + dz), Ry(-.06 * x)), s, dict(dict(DOWN, mouth='smile', eyes='open'), **poses(i)), t)
    return o
def camera_(m): return [box(M(m, T(0, 4.0, 0), S(1.5, 1.1, .8)), BLACK, 0, .08), cyl(M(m, T(0, 4.0, -.6), Rx(math.pi / 2), S(.8, .5, .8)), hexc('444b5a'))] + [box(M(m, T(x, 1.7, z), Rz(x * .3), S(.12, 3.6, .12)), BLACK) for x, z in ((-.6, 0), (.6, 0), (0, .5))]
def s_choice(t, d, G):
    items = group(t, lambda i: dict(mouth='open', talk=1, rarm=(2.4, .2)) if i == 1 and t < d * .3 else {})
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .08, 1), fov=42, margin=1.3, height=7.4, lift=-2.4)
    return dict(items=items, cam=c, env=cosy(t), ov=[C.choice_ov(t, d, 'One more photo!', 'Everyone smile', 'Do the baby one', t_count=(d - 2.0) / d, step=.45, y=1420)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; n = min(40, 1 + int(max(0, sg - .22) / .7 * 40)); q = int(t / .36); snapk = max(0, 1 - (t % .36) / .09) if sg > .22 else 0
    ps = [lambda i: {}, lambda i: dict(mouth='grin', rarm=(2.6, .1)) if i in (4,) else {}, lambda i: dict(mouth='shock', eyes='wide') if i == 5 else {}, lambda i: dict(mouth='flat', eyes='tired') if i in (0, 1) else {}]
    items = group(t, lambda i: dict(mouth='smile', eyes='closed') if i == 2 else dict(dict(eyes='look'), **ps[q % 4](i)))
    return dict(items=items, cam=frame_cam([(-3.5, 0, 0), (3.5, 0, 0)], (0, .08, 1), fov=42, margin=1.05, height=8), env=cosy(t), ov=[C.banner_ov(t, 'A', 'Everyone smile', y=190), (ui.label_tag(f'PHOTO {n}', bg=(20, 20, 30), fg=(255, 220, 60), size=84), 540, 380)], cap_y=1600, flash=.3 * snapk)
FIRE = dict(skin=SKIN3, shirt=hexc('2b2f3a'), sleeve=hexc('2b2f3a'), stripe=hexc('e8ff3a'), pants=hexc('2b2f3a'), seed=1113, head_extra=lambda hd: [cyl(M(hd, T(0, 1.35, -.05), S(1.75, .14, 1.95)), hexc('ffd23a')), ball(M(hd, T(0, 1.4, 0), S(1.4, 1.1, 1.4)), hexc('ffd23a')), box(M(hd, T(0, 1.6, .64), S(.5, .5, .1)), hexc('d42a2a'), .1, .05)])
def s_B(t, d, G):
    sg = t / d; b = sg > .62; w = .07 * math.sin(t * 22)
    items = kitchen(t); m = M(T(-1.6 if b else 0, 0, 4.2), Ry(.06 + w * .5))
    items += chair_(m, col='8ad0ff') + character(M(m, T(0, 1.05, -.1)), BALD, dict(SITB, mouth='shock' if b else 'sad', eyes='wide', larm=(2.5 + w * 3, .35), rarm=(2.5 - w * 3, .2 if b else .35), sweat=True), t)
    if b:
        m2 = M(T(1.65, 0, 4.2), Ry(-.06 - w * .5)); items += chair_(m2, col='ff9a8a') + character(M(m2, T(0, 1.05, -.1)), FIRE, dict(SITB, mouth='flat', eyes='open', larm=(.4, .25), rarm=(.4, .25)), t)
        c = frame_cam([(-3.0, 0, 4.2), (3.0, 0, 4.2)], (0, .06, 1), fov=41, margin=1.05, height=8.6)
    else:
        items += character(M(T(-2.7, 0, 2.6), Ry(.3)), ME, dict(DOWN, mouth='grin', eyes='happy'), t) + character(M(T(2.7, 0, 2.6), Ry(-.3)), MUM0, dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(.1, .05)), t)
        c = frame_cam([(-2.7, 0, 4.2), (2.7, 0, 4.2)], (0, .06, 1), fov=40, margin=1.05, height=8.6)
    return dict(items=items, cam=c, env=kenv(), ov=[C.banner_ov(t, 'B', 'Do the baby one', y=190)] + ([st('ALSO STUCK', t, d * .7, size=96, y=390)] if sg > .7 else []), cap_y=1600, flash=.5 * max(0, 1 - abs(sg - .62) / .04))
def s_wall(t, d, G):
    sg = t / d
    # framed photo of Dad and the fireman on the lounge wall, Nan proud
    items = lounge_(t) + character(M(T(-1.9, 0, .6), Ry(.3)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.3, .25)), t)
    f = M(T(1.1, 5.2, -.6)); items += [box(M(f, S(4.4, 4.4, .25)), hexc('e0a92e'), .1, .08), box(M(f, T(0, 0, .1), S(3.8, 3.8, .16)), hexc('cfe4f2'), .25, 0), box(M(f, T(0, -3.6, -.4), S(5.4, 3.2, .6)), hexc('6b4423'), 0, .1)]
    for i, (x, s) in enumerate(((-.95, BALD), (.95, FIRE))):
        p = M(f, T(x, -1.75, .25), S(.5, .5, .12)); items += chair_(p, col=('8ad0ff', 'ff9a8a')[i]) + character(M(p, T(0, 1.05, 0)), s, dict(SITB, mouth='shock' if i == 0 else 'flat', eyes='wide' if i == 0 else 'open', larm=(.1, .1), rarm=(.1, .1)), 0.0)
    return dict(items=items, cam=frame_cam([(-2.9, 0, .4), (3.0, 0, .4)], (0, .06, 1), fov=lerp(40, 36, ease(sg)), margin=1.04, height=8.8), env=cosy(t), ov=[], cap_y=1580)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] This is us, losing our baby faces together.", fn=s_hook, music=1.0, pad=.2, sfx=P((.02, 'pop', .4), (.56, 'snap', .7), (.58, 'whoosh', .4))),
    dict(say="[n] Me and my brother. Twenty sixteen, best mates. [flat] Now, he owes me four pounds.", fn=s_bro, music=1.0, pad=.2, sfx=P((.57, 'snap', .7), (.69, 'cash', .5))),
    dict(say="[n] Nan and Grandad. He carried her over the doorstep. [flat] Now, she carries him.", fn=s_nan, music=1.0, pad=.25, sfx=P((.59, 'snap', .7), (.72, 'boom', .6))),
    dict(say="[n] Dad, and his hair. [flat] They've split up.", fn=s_dad, music=1.0, pad=.6, sfx=P((.49, 'snap', .7), (.66, 'sad_trombone', .5))),
    dict(say="[drama] Then Mum wants one more photo. You choose. [n] A, everyone smile. B, do the baby one again. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.9 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, forty goes. [flat] Grandad blinked in every one.", fn=s_A, music=1.0, pad=.3, sfx=lambda d, v: [(.05, 'whoosh', .4)] + [(d * .22 + i * .36, 'snap', .35) for i in range(int(d * .75 / .36))]),
    dict(say="[n] If you picked B, Dad's stuck in the high chair. [flat] And so is the fireman.", fn=s_B, music=1.0, pad=.4, sfx=P((.05, 'whoosh', .4), (.25, 'thud', .5), (.62, 'snap', .6), (.7, 'boom', .7))),
    dict(say="[n] Nan's put it on the wall anyway. So,", fn=s_wall, music=.9, pad=.0, sfx=P((.1, 'thud', .5), (.3, 'thud', .5))),
]
