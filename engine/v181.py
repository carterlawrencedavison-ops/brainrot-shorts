"""Short 181 — 'In this town, every time you take a selfie, a cardboard cut-out of you appears. And it never goes away.' The mayor's taken four thousand (nobody knows which one's the real mayor); Dad's cut-outs go all the way down the drive, all doing a thumbs up; Nan took one by accident and it's been on the bus since March. Remi (10) has never taken a selfie, so there's only one of him, not even on the fridge. On the twenty-eighth everyone does their year in photos: two hundred selfies each. By lunch there are more cut-outs than people and the bin lorry can't get down the street; Nan hugs the wrong Grandad (he's a better listener). The mayor shouts 'will the real people please put their hands up': every cut-out has its hand up, all peace signs. Nobody can find anybody, except Remi: there's only one of him, so everyone knows he's real. He walks the whole town tapping faces (cardboard, cardboard, Mum) and by teatime he's found everybody, even the real mayor, the only one not smiling. Then Grandad takes a photo of him, his first ever. Now there are two of him: one's on the fridge, Grandad's favourite. 'How many cut-outs of you would there be?' ~75s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk
from v109 import MAYOR
from v126 import street as street126
from v104 import hall
from v94 import house
from v176 import fridge
from v145 import fc

OUTFILE = 'Short 181 - Selfie Cut-Outs.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1810; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'four thousand.': '4,000.', "I'm ten.": "I'm 10.", 'twenty-eighth,': '28th,', 'Two hundred': '200'}
HIGHLIGHT = ['selfie,', 'cardboard', 'cut-out', 'away.', 'mayor.', 'drive.', 'thumbs', 'up.', 'accident.', 'bus', 'march.', 'remi.', 'selfie.', 'one', 'fridge.',
             'photos.', 'selfies', 'people.', 'lorry', 'wrong', 'listener.', 'real', 'hands', 'peace', 'signs.', 'anybody.', 'me.', 'real.', 'tapping', 'cardboard.',
             'mum.', 'everybody.', 'smiling.', 'photo', 'ever.', 'two', 'favourite.', 'below.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
REMI = dict(skin=SKIN2, shirt=hexc('2f9a5a'), sleeve=hexc('2f9a5a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('3a2414'), 'curly'), scale=.8, seed=1811)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120); BROWN = (150, 100, 50)
CARD = hexc('b08850'); CARD2 = hexc('8a6a3a')
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=20)
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def street(t, n=8): return street126(t, n=n)

# ---------- props ----------
def phone_hand(h): return [box(M(h, T(0, -.3, .55), Rx(-.3), S(.6, 1.0, .1)), hexc('1a1a1e'), .1, .05), box(M(h, T(0, -.3, .61), Rx(-.3), S(.5, .85, .02)), (.6, .85, 1.0), .8, 0)]
def selfie(**k): return P_(rarm=(2.0, .1), rprop=phone_hand, mouth='grin', eyes='happy', hyaw=0, **k)
def thumb(sk):
    return lambda h: [box(M(h, T(0, -.15, 0), S(.5, .45, .45)), sk), box(M(h, Rz(-1.25), T(0, .32, 0), S(.2, .5, .2)), sk)]
def peace(sk):
    return lambda h: [box(M(h, T(0, -.15, 0), S(.45, .4, .4)), sk)] + [box(M(h, T(q * .13, -.55, 0), Rz(q * .22), S(.13, .6, .13)), sk) for q in (-1, 1)]
def pose_of(kind, sty):
    sk = sty.get('skin', SKIN)
    if kind == 'thumb': return P_(mouth='grin', eyes='happy', rarm=(.2, 1.3), rprop=thumb(sk))
    if kind == 'peace': return P_(mouth='grin', eyes='happy', rarm=(2.9, .25), rprop=peace(sk))
    if kind == 'both': return P_(mouth='grin', eyes='happy', rarm=(2.9, .25), rprop=peace(sk), larm=(2.9, .25), lprop=peace(sk))
    return P_(mouth='smile', eyes='happy')
def cutout(x, z, style, yaw=0.0, pose=None, s=1.0, y=0.0):
    """flat cardboard cut-out: the character squashed to a sheet, brown backing silhouette and a stand at the back"""
    if isinstance(pose, str) or pose is None: pose = pose_of(pose or 'smile', style)
    sc = style.get('scale', 1.0) * s
    m = M(T(x, y, z), Ry(yaw), S(s), T(0, 0, -.5), Rx(-.07), T(0, 0, .5))
    ch = character(T(0, 0, 0), style, pose, 0.0)
    flat = M(m, T(0, 0, .06), S(1, 1, .07))
    o = [(it[0], M(flat, it[1])) + tuple(it[2:]) for it in ch]
    # backing: contour-cut cardboard, each part a bit bigger, just behind the print
    back = M(m, T(0, 0, -.04), S(1, 1, .08))
    o += [(it[0], M(back, it[1], S(1.3, 1.15, 1))) + (CARD, 0, .01) for it in ch]
    # easel stand
    k = style.get('scale', 1.0)
    o += [box(M(m, T(0, 1.4 * k, -.8 * k), Rx(.5), S(.5 * k, 3.0 * k, .07)), CARD2, 0, .01)]
    return o
def pop_s(t, t0, k=.25): return max(0.001, min(1.0, (t - t0) / k)) if t >= t0 else 0.0
def popcut(t, t0, x, z, sty, yaw=0.0, pose=None, s=1.0):
    k = pop_s(t, t0)
    if k <= 0: return []
    kk = k * (1 + .25 * math.sin(k * math.pi))
    return cutout(x, z, sty, yaw, pose, s * kk)
def walker(x, z, style, t, yaw=0.0, walk=0.0, **p): return character(M(T(x, 0, z), Ry(yaw)), style, P_(walk=walk, **p), t)
def lorry(x, z, yaw=0.0):
    m = M(T(x, 0, z), Ry(yaw)); g = hexc('2e7a3a')
    o = [box(M(m, T(0, 3.6, -1.5), S(4.4, 5.0, 9.0)), g, 0, .1), box(M(m, T(0, 2.8, 4.4), S(4.4, 3.6, 2.8)), hexc('e8e8e0'), 0, .15), box(M(m, T(0, 3.4, 5.82), S(3.8, 1.4, .06)), hexc('9ad0f0'), .2, .02)]
    o += [cyl(M(m, T(q * 2.2, 1.0, w), Rz(math.pi / 2), S(1.9, .6, 1.9)), BLACK) for q in (-1, 1) for w in (-4, 0, 4.2)]
    return o + [box(M(m, T(0, 4.2, 3.06), S(3.0, .8, .06)), hexc('ffd23a'), .3, 0)]
def bus_in():
    o = room(floor=hexc('4a4f5a'), wall=hexc('d8d8d0'), wall2=hexc('c43030'), w=10, d=34, h=7.5)
    o += [box(M(T(0, 7.4, 0), S(10, .3, 34)), hexc('e8e8e0'))]
    for z in range(-14, 8, 4):
        for q in (-1, 1):
            o += [box(M(T(q * 3.1, 1.6, z), S(2.8, .5, 1.8)), hexc('2f4fa0'), 0, .1), box(M(T(q * 3.1, 3.0, z - .9), S(2.8, 2.6, .4)), hexc('2f4fa0'), 0, .1)]
            o += [box(M(T(q * 4.7, 4.6, z), S(.1, 2.0, 3.2)), (.75, .88, 1.0), .7, 0)]
    o += [cyl(M(T(q * 1.6, 3.7, z), S(.12, 7.4, .12)), hexc('ffd23a'), .2) for q in (-1, 1) for z in (-6, 2)]
    return o
def photos(x, z, cols, remi=False):
    o = []
    for i, c in enumerate(cols):
        px = x - .9 + (i % 3) * .9; py = 4.6 - (i // 3) * 1.1
        o += [box(M(T(px, py, z), Rz(.1 * ((i * 7) % 3 - 1)), S(.75, .9, .04)), WHITE, .1), box(M(T(px, py + .05, z + .03), Rz(.1 * ((i * 7) % 3 - 1)), S(.6, .65, .02)), c, .1)]
    if remi: o += [box(M(T(x, 2.8, z), S(1.3, 1.5, .04)), WHITE, .2), box(M(T(x, 2.9, z + .03), S(1.1, 1.1, .02)), hexc('2f9a5a'), .2), box(M(T(x, 3.15, z + .05), S(.5, .5, .02)), SKIN2, .2)]
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5; F = folk(3)
    items = street(t) + walker(-1.3, 1.6, F, t, .25, **(selfie() if not b else dict(mouth='shock', eyes='wide', larm=(.6, .5))))
    items += popcut(t, d * .5, 1.6, 1.2, F, -.55, 'peace')
    ov = [st('TAKE A SELFIE?', t, .05, size=100, y=300, bg=GOLD)] + ([st('A CUT-OUT APPEARS', t, d * .5, size=90, y=440, bg=BROWN)] if b else [])
    return dict(items=items, cam=fc(3.2, 1.0, sg, 40, 36, 5.6, .1), env=denv(), ov=ov, cap_y=1620, flash=.6 * max(0, 1 - abs(sg - .5) / .03), flash_col=(1, 1, 1))
def square(t): return ground(hexc('e8eef6')) + hall(0, -16, t, lit=True) + tree_pine(-8.5, -8, 1.3, lights=True, t=t, snow=True) + snow(t, (0, 0, 0), 8, 18)
def mayors(t, kind='smile', real=None, n=(4, 3, 3), z0=1.2):
    o = []; i = 0
    for r, cnt in enumerate(n):
        for j in range(cnt):
            x = (j - (cnt - 1) / 2) * 2.9 + (1.4 if r % 2 else 0); z = z0 - r * 2.8
            if real == i: o += character(M(T(x, 0, z)), MAYOR, P_(mouth='flat', eyes='open') if kind != 'peace' else P_(mouth='flat', eyes='tired'), t)
            else: o += cutout(x, z, MAYOR, .12 * math.sin(i * 2.3), kind)
            i += 1
    return o
def s_mayor(t, d, G):
    sg = t / d; b = sg > .45
    items = square(t) + mayors(t, 'smile', real=5)
    return dict(items=items, cam=fc(4.0, -.6, sg, 42, 38, 6.0, .12), env=denv(), ov=[st('4,000 SELFIES', t, .05, size=100, y=300, bg=GOLD)] + ([tag('WHICH ONE IS REAL?', 450, size=80)] if b else []), cap_y=1620)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 0) + house(0, -10, 8, 6.6, 'a3866a', lit=False) + [box(M(T(2.2, .03, -2), S(3.4, .04, 14)), hexc('8a8f98'), 0, 0)]
    for i in range(7): items += cutout(1.6 + (i % 2) * .8, 1.6 - i * 2.6, DAD0, .55, 'thumb')
    items += walker(-1.6, 2.4, DAD0, t, .5, **pose_of('thumb', DAD0))
    c = frame_cam([(-1.6, 0, 2.4), (2.0, 0, -4.0)], (.75, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.2, height=6.0)
    return dict(items=items, cam=c, env=denv(), ov=[tag("DAD'S DRIVE", 300, size=96)] + ([st('ALL THUMBS UP', t, d * .45, size=96, y=450, bg=BLUE)] if b else []), cap_y=1620)
def s_nan(t, d, G):
    sg = t / d; b = sg > .4
    items = bus_in() + cutout(0, 1.2, NAN0, 0, P_(mouth='smile', eyes='closed', rarm=(2.6, .1), rprop=phone_hand))
    items += character(M(T(-3.1, 1.0, -2)), folk(5), P_(**SIT, mouth='flat', eyes='tired'), t) + character(M(T(3.1, 1.0, -2)), folk(7), P_(**SIT, mouth='flat', eyes='open', hyaw=-.4), t)
    return dict(items=items, cam=fc(1.9, .8, sg, 42, 38, 5.0, .12), env=lenv(), ov=[tag('NAN. BY ACCIDENT.', 300, size=86)] + ([st('ON THE BUS SINCE MARCH', t, d * .4, size=80, y=450, bg=RED)] if b else []), cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .72
    if not b:
        items = street(t, 6) + walker(0, 1.8, REMI, t, 0, mouth='smile' if sg < .3 else 'flat', eyes='open')
        for i, (x, z, sty) in enumerate(((-4.6, -1.0, folk(2)), (4.6, -1.2, folk(4)))):
            items += walker(x, z, sty, t, -x * .05) + cutout(x - 1.8 * (1 if x < 0 else -1), z - 1.6, sty, 0, 'peace') + cutout(x, z - 3.4, sty, 0, 'thumb')
        return dict(items=items, cam=fc(2.0, 1.8, sg, 40, 36, 4.6, .1), env=denv(), ov=[tag('REMI, 10', 300, size=100)] + ([st('ONLY ONE OF ME', t, d * .35, size=90, y=450, bg=GREY)] if sg > .35 else []), cap_y=1620)
    items = lounge(t, fire=False) + fridge(1.6, -.6) + photos(1.6, .72, [hexc(c) for c in ('d84a3a', '3a7ad0', 'e8c040', '8a4fd0', 'd87a9a', '4aa070')])
    items += character(M(T(-1.4, 0, 1.6), Ry(.4)), REMI, P_(mouth='sad', eyes='tired'), t)
    return dict(items=items, cam=fc(2.4, .8, sg, 40, 36, 5.2, .1), env=lenv(), ov=[st('NOT EVEN ON THE FRIDGE', t, d * .72, size=80, y=300, bg=GREY)], cap_y=1620, vig=.35)
def s_28(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 0); ppl = ((-2.8, 2.0, folk(1)), (0, 2.4, MUM0), (2.8, 2.0, DAD0))
    for x, z, sty in ppl: items += walker(x, z, sty, t, -x * .08, **selfie())
    if b:
        spots = [(-4.6, -1.0), (1.2, -1.4), (-1.4, -2.2), (4.4, -.8), (-6.0, -3.6), (3.0, -3.8), (0, -5.0), (6.2, -4.2)]
        for i, (x, z) in enumerate(spots): items += popcut(t, d * (.45 + i * .06), x, z, ppl[i % 3][2], 0, ('peace', 'thumb', 'smile')[i % 3])
    fl = .45 * max(0, math.sin(t * 22)) if b else 0
    return dict(items=items, cam=fc(4.0, 1.0, sg, 40, 36, 6.0, .1), env=denv(), ov=[st('THE 28TH: YEAR IN PHOTOS', t, .05, size=76, y=300, bg=PURP)] + ([st('200 SELFIES EACH', t, d * .45, size=96, y=450, bg=RED)] if b else []), cap_y=1620, flash=fl)
def packed(t, skip=(), seed=1, z0=-1.0):
    r = random.Random(seed); o = []; i = 0
    for row in range(3):
        for j in range(4):
            if (row, j) in skip: i += 1; continue
            x = -5.4 + j * 3.6 + (1.8 if row % 2 else 0) + r.uniform(-.4, .4); z = z0 - row * 2.6
            o += cutout(x, z, (MUM0, DAD0, NAN0, GRAN, folk(i + 3))[i % 5], r.uniform(-.2, .2), ('peace', 'thumb', 'smile')[i % 3]); i += 1
    return o
def s_lunch(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 0) + packed(t, skip=((0, 1), (0, 2))) + lorry(-1.0, -10.5, 1.57 + .05)
    items += walker(-.4, 1.8, folk(6), t, .2, mouth='shock', eyes='wide') + walker(2.2, 1.6, folk(9), t, -.2, mouth='flat', eyes='tired')
    return dict(items=items, cam=fc(3.8, .4, sg, 42, 38, 6.0, .12), env=denv(), ov=[tag('BY LUNCH', 300, size=100)] + ([st('BIN LORRY: STUCK', t, d * .45, size=96, y=450, bg=GREEN)] if b else []), cap_y=1620)
def s_hug(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t, 0) + cutout(.9, .8, GRAN, -.3, 'smile') + character(M(T(-.9, 0, 1.4), Ry(.7)), NAN0, P_(mouth='smile', eyes='closed', larm=(1.5, -.2), rarm=(1.5, -.4)), t)
    items += walker(3.4, -1.6, GRAN, t, -.5, mouth='shock' if not b else 'flat', eyes='wide' if not b else 'tired') + cutout(-4.0, -2.4, GRAN, .2, 'thumb')
    return dict(items=items, cam=fc(3.2, .6, sg, 40, 36, 5.8, .1), env=denv(), ov=[tag('WRONG GRANDAD', 300, size=96)] + ([st('BETTER LISTENER', t, d * .5, size=96, y=450, bg=BLUE)] if b else []), cap_y=1620)
def s_hands(t, d, G):
    sg = t / d; b = sg > .5
    items = square(t) + character(M(T(0, 0, 2.4)), MAYOR, P_(mouth='open', talk=1, eyes='wide', rarm=(2.4, .2), larm=(1.2, .4), lprop=lambda h: [cyl(M(h, T(0, -.3, .6), Rx(1.57), S(.6, 1.0, .6)), WHITE, .1)]), t)
    if b: items += mayors(t, 'peace', n=(4, 3), z0=-1.2) + cutout(-7.0, -2.6, NAN0, .2, 'peace') + cutout(7.2, -2.6, DAD0, -.2, 'peace')
    else: items += mayors(t, 'smile', n=(4, 3), z0=-1.2)
    ov = [st('REAL PEOPLE: HANDS UP!', t, .05, size=80, y=300, bg=GOLD)] + ([st('ALL PEACE SIGNS', t, d * .5, size=100, y=450, bg=PURP)] if b else [])
    return dict(items=items, cam=fc(3.6, .4, sg, 42, 38, 6.0, .12), env=denv(), ov=ov, cap_y=1620, shake=.05 if .5 < sg < .6 else 0)
def s_find(t, d, G):
    sg = t / d; b = sg > .6
    items = street(t, 0) + packed(t, skip=((0, 1), (0, 2), (1, 1)), seed=3, z0=-2.0)
    items += walker(-3.0, 1.0, MUM0, t, .6 if not b else .3, walk=.6 if not b else 0, mouth='shock' if not b else 'smile', eyes='wide' if not b else 'happy')
    items += walker(3.0, 1.0, DAD0, t, -.6 if not b else -.3, walk=.6 if not b else 0, mouth='shock' if not b else 'smile', eyes='wide' if not b else 'happy')
    items += walker(0, 2.4, REMI, t, 0, mouth='grin' if b else 'smile', eyes='happy', rarm=(2.6, .3) if b else (.1, .05))
    return dict(items=items, cam=fc(3.2, 1.2, sg, 40, 36, 5.4, .1), env=denv(), ov=[tag('NOBODY CAN FIND ANYBODY', 300, size=62)] + ([st('ONLY ONE OF ME = REAL', t, d * .6, size=80, y=450, bg=GREEN)] if b else []), cap_y=1620)
def s_tap(t, d, G):
    sg = t / d; ph = min(2, int(sg * 3)); xs = (-2.7, 0, 2.7)
    items = street(t, 0) + cutout(-2.7, 0, folk(4), .15, 'peace') + cutout(0, 0, DAD0, -.1, 'thumb')
    items += character(M(T(2.7, 0, 0)), MUM0, P_(mouth='shock' if ph == 2 else 'flat', eyes='wide' if ph == 2 else 'open'), t)
    rx = xs[ph] - 1.45 + .2 * math.sin(t * 6)
    items += character(M(T(rx, 0, 1.6), Ry(.5)), REMI, P_(mouth='flat' if ph < 2 else 'grin', eyes='open' if ph < 2 else 'happy', rarm=(2.0 + .25 * math.sin(t * 14), -.3)), t)
    words = [('CARDBOARD.', BROWN), ('CARDBOARD.', BROWN), ('MUM!', RED)]
    ov = [tag('TAPPING FACES', 300, size=90), st(words[ph][0], t, d * ph / 3, size=110, y=450, bg=words[ph][1])]
    return dict(items=items, cam=fc(3.6, .8, sg, 40, 37, 5.0, .1), env=denv(), ov=ov, cap_y=1620)
def s_tea(t, d, G):
    sg = t / d; b = sg > .45
    items = square(t) + cutout(-5.6, -2.6, MAYOR, .2, 'smile') + cutout(5.6, -2.6, MAYOR, -.2, 'smile') + cutout(-2.8, -4.0, MAYOR, .1, 'thumb') + cutout(2.8, -4.0, MAYOR, -.1, 'peace')
    ppl = ((-3.4, .6, MUM0), (-1.2, 2.4, REMI), (3.4, .6, NAN0), (0, -.4, GRAN), (-1.8, -.6, DAD0))
    for x, z, sty in ppl: items += walker(x, z, sty, t, -x * .06, mouth='smile', eyes='happy')
    items += character(M(T(1.3, 0, 2.0), Ry(-.15)), MAYOR, P_(mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fc(3.8, .6, sg, 42, 38, 5.4, .12), env=denv(), ov=[tag('BY TEATIME: EVERYBODY', 300, size=66)] + ([st('THE REAL MAYOR. NOT SMILING.', t, d * .45, size=70, y=450, bg=GREY)] if b else []), cap_y=1620)
def s_photo(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t) + character(M(T(-2.0, 0, 1.4), Ry(.6)), GRAN, P_(mouth='smile', eyes='happy', rarm=(1.5, .1), rprop=lambda h: [box(M(h, T(0, -.3, .6), Rx(-1.2), S(.9, 1.4, .12)), hexc('1a1a1e'), .1, .05)]), t)
    items += character(M(T(1.8, 0, 1.4), Ry(-.4)), REMI, P_(mouth='grin', eyes='happy', rarm=(2.9, .25), rprop=peace(SKIN2)) if b else P_(mouth='flat', eyes='wide'), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 5.4, .1), env=lenv(), ov=[tag('GRANDAD TAKES A PHOTO', 300, size=66)] + ([st('MY FIRST ONE EVER', t, d * .55, size=96, y=450, bg=GOLD)] if b else []), cap_y=1620, flash=.6 * max(0, 1 - abs(sg - .55) / .03))
def s_two(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t, fire=False) + fridge(2.9, -.8) + photos(2.9, .52, [hexc(c) for c in ('d84a3a', '3a7ad0', 'e8c040', '8a4fd0', 'd87a9a', '4aa070')], remi=True)
    items += cutout(-1.0, .4, REMI, .25, 'peace') + character(M(T(1.1, 0, 1.6), Ry(-.1)), REMI, P_(mouth='grin', eyes='happy'), t)
    if b: items += character(M(T(-3.2, 0, 1.2), Ry(.5)), GRAN, P_(mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(3.0, .8, sg, 40, 36, 5.2, .1), env=lenv(), ov=[tag('TWO OF ME', 300, size=100)] + ([st("GRANDAD'S FAVOURITE", t, d * .45, size=86, y=450, bg=RED)] if b else []), cap_y=1620)
def s_end(t, d, G):
    sg = t / d
    items = street(t, 8) + walker(-1.0, 1.8, REMI, t, .15, mouth='smile', eyes='happy') + cutout(1.2, 1.4, REMI, -.15, 'peace')
    items += cutout(-4.6, -2.4, folk(2), .1, 'thumb') + cutout(4.4, -2.6, folk(5), -.1, 'peace') + cutout(-1.6, -4.4, folk(8), 0, 'smile')
    return dict(items=items, cam=fc(2.6, 1.4, sg, 40, 36, 5.0, .1), env=denv(), ov=[st('HOW MANY CUT-OUTS OF YOU?', t, .05, size=76, y=300, bg=PURP), st('COMMENT BELOW', t, .4 * d, size=100, y=450, bg=RED)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every time you take a selfie, a cardboard cut-out of you appears. [drama] And it never goes away.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'snap', .5), (.52, 'pop', .4))),
    dict(say="[n] The mayor's taken four thousand. [flat] Nobody knows which one's the real mayor.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Dad's cut-outs go all the way down the drive. [flat] All doing a thumbs up.", fn=s_dad, music=1.0, pad=.1, sfx=P((.45, 'pop', .4),)),
    dict(say="[n] Nan took one by accident. [flat] It's been on the bus since March.", fn=s_nan, music=1.0, pad=.1, sfx=P((.4, 'thud', .4),)),
    dict(say="[n] Me? I'm Remi. I'm ten. [flat] I've never taken a selfie. So there's only one of me. [sad] Not even on the fridge.", fn=s_me, music=.6, pad=.2, sfx=P()),
    dict(say="[n] But on the twenty-eighth, everyone does their year in photos. [drama] Two hundred selfies each.", fn=s_28, music=1.1, pad=.1, sfx=P((.45, 'snap', .4), (.55, 'pop', .3), (.65, 'pop', .3), (.75, 'pop', .3))),
    dict(say="[n] By lunch, there are more cut-outs than people. [flat] The bin lorry can't get down the street.", fn=s_lunch, music=1.0, pad=.1, sfx=P((.5, 'buzz', .4),)),
    dict(say="[n] Nan hugs the wrong Grandad. [flat] She says he's a better listener.", fn=s_hug, music=1.0, pad=.1, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] The mayor shouts, will the real people please put their hands up. [drama] Every cut-out has its hand up. They're all peace signs.", fn=s_hands, music=1.1, pad=.1, sfx=P((.05, 'notif', .3), (.5, 'boom', .5))),
    dict(say="[n] Nobody can find anybody. [flat] Except me. There's only one of me. [up] So everyone knows I'm real.", fn=s_find, music=1.0, pad=.1, sfx=P((.6, 'ding', .4),)),
    dict(say="[n] I walk through the whole town, tapping faces. [flat] Cardboard. Cardboard. Mum.", fn=s_tap, music=.9, pad=.15, sfx=P((.05, 'thud', .3), (.38, 'thud', .3), (.7, 'ding', .45))),
    dict(say="[n] By teatime, I've found everybody. [flat] Even the real mayor. He was the only one not smiling.", fn=s_tea, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Then Grandad takes a photo of me. [up] My first one ever.", fn=s_photo, music=1.1, pad=.15, sfx=P((.55, 'snap', .5), (.6, 'cheer', .3))),
    dict(say="[n] Now there's two of me. [flat] One's on the fridge. Grandad says it's his favourite.", fn=s_two, music=1.0, pad=.15, sfx=P((.45, 'pop', .4),)),
    dict(say="[q] How many cut-outs of you would there be? [n] Comment below.", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
