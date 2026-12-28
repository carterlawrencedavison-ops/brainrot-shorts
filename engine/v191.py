"""Short 191 — 'Misheard lyrics' trend (like the 2026 'Doobie Scoot Canoe' misheard-lyrics sing-along, where everyone sings the words they THINK they hear), applied to Nan after Christmas. 'My Nan mishears everything. Everything.' (Nan in her armchair with a giant brass ear trumpet). Mum: 'get the turkey out' — NAN HEARS: 'get the turkey a scout' (the roast turkey in a scout hat and neckerchief, saluting, covered in badges). Dad: 'pass the gravy' — NAN HEARS: 'Dad's a baby' (Dad in a giant pram with a bonnet and a dummy, Nan pushing him, delighted). YOU CHOOSE what Nan hears for 'happy New Year': A happy reindeer (a grinning reindeer in a paper hat moves onto the sofa) / B nappy for a bear (she knits a blue nappy for a giant teddy, the bear's thrilled). Then Grandad whispers 'I love you' and Nan hears it perfectly, every time. 'Nan, can you hear me?' 'Pardon?' Because... loops into 'My Nan mishears everything.' ~30s loop."""
import math, random, functools
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge, kitchen
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v123 import arm
from v129 import face as oface
from v144 import sofa
from v145 import fc
from lib4 import turkey, gravy

OUTFILE = 'Short 191 - Nan Mishears Everything.mp4'
HOOK = None
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1910; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['nan', 'mishears', 'everything', 'turkey', 'scout', 'gravy', 'baby', 'happy', 'new', 'year', 'choose', 'reindeer', 'nappy', 'bear',
             'lounge', 'knits', 'thrilled', 'love', 'perfectly', 'pardon']

NAN0 = dict(NAN, sleeve=NAN['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); GD = dict(GRANDAD)
ME = dict(skin=SKIN, shirt=hexc('2f6fd0'), sleeve=hexc('2f6fd0'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), hair=(hexc('5c3317'), 'spiky'), scale=.8, seed=1911)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 70); PINK = (225, 70, 130); DARK = (30, 24, 40)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d

def lenv(warm=1.0, soft=False):
    L = [((6, 2.5, -8), (1.2 * warm, .55 * warm, .2 * warm), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)]
    if soft: L = [((6, 2.5, -8), (1.3, .6, .3), 16), ((0, 6, 9), (1.0, .75, .7), 16), ((-3, 5, 4), (1.0, .55, .65), 12)]
    return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=L, shadow_center=(0, 2, 0), shadow_size=18)
def kenv(): return env(INDOOR, sun_col=(.66, .62, .56), amb_sky=(.6, .58, .54), amb_gnd=(.32, .28, .24), lights=[((0, 7, 10), (1.0, .9, .8), 18), ((-7, 6, -2), (.8, .7, .6), 14)], shadow_center=(0, 2, 1), shadow_size=18)

def split(G, word, d, dflt):
    """local time the caption containing `word` starts (so the cut lands on 'Nan hears')"""
    seg = G.get('seg') if G else None
    if seg:
        for c0, c1, c in seg.get('caps', []):
            if word in c.lower(): return c0
    return d * dflt

# ---------- props ----------
BRASS = hexc('d8a84a')
def trumpet(x, y, z, yaw=-.6, s=1.0):
    """brass ear trumpet, narrow end at (x,y,z) (Nan's right ear), bell out to +x and toward camera"""
    m = M(T(x, y, z), Ry(yaw), Rz(-math.pi / 2), S(s)); o = []
    for i in range(7):
        r = .14 + .045 * i * i
        o.append(cyl(M(m, T(0, .28 * i + .14, 0), S(2 * r, .3, 2 * r)), BRASS, .45))
    o += [cyl(M(m, T(0, 2.05, 0), S(2.4, .1, 2.4)), hexc('f0c860'), .5), cyl(M(m, T(0, 2.1, 0), S(1.9, .06, 1.9)), hexc('2a1a0a'))]
    return o
def nan_chair(t, pose, x=0.0, z=1.4, yaw=0.0, horn=False, cup=False, col='6a3a5a'):
    """Nan sat in an armchair; horn = ear trumpet at her right ear, cup = hand cupped to her right ear"""
    p = dict(SIT, **P_()); p.update(pose)
    if horn: p.update(rarm=(1.1, .35))
    if cup: p.update(rarm=(-.2, -2.75))
    o = arm(x, z - .2, col, yaw) + character(M(T(x, 0, z), Ry(yaw)), NAN0, p, t)
    if horn:
        c, s_ = math.cos(yaw), math.sin(yaw)
        o += trumpet(x + .62 * c, 3.62, z - .62 * s_, yaw - .55)
    return o
def scout_turkey(m, t, sal=1.0):
    """the roast turkey (v125 birdy body) in a scout hat and neckerchief with badges, right wing saluting"""
    b = .1 * abs(math.sin(t * 6)); m = M(m, T(0, b, 0)); c = hexc('c8823e'); o = [ball(M(m, T(0, 2.3, 0), S(3.0, 2.3, 2.5)), c, .06), ball(M(m, T(0, 2.7, .5), S(2.0, 1.2, 1.7)), hexc('dc9a52'), .08)]
    for q in (-1, 1):
        o += [box(M(m, T(q * .65, 1.4, 0), T(0, -.55, 0), S(.36, 1.1, .36)), hexc('f2dcb0'), 0, .08), box(M(m, T(q * .65, 1.4, 0), T(0, -1.2, .2), S(.75, .3, 1.0)), hexc('8a3a2a'), 0, .08)]
        o += [ball(M(m, T(q * .42, 2.75, 1.12), S(.52, .62, .3)), WHITE, .2), ball(M(m, T(q * .42 + .05, 2.72, 1.26), S(.22, .28, .14)), BLACK), box(M(m, T(q * .42, 3.13, 1.12), Rz(q * .35), S(.56, .13, .12)), hexc('6a3a18'))]
    o += [ball(M(m, T(-1.5, 2.2, .2), S(.7, 1.5, 1.0)), hexc('b8732f'))]
    # saluting wing: from the right side up to the hat brim
    o += [ball(M(m, T(1.45, 2.6, .5), Rz(lerp(0, .95, sal)), T(0, .55 * sal, 0), S(.62, 1.6, .9)), hexc('b8732f'))]
    o += [ball(M(m, T(0, 2.25, 1.26), S(.5, .22, .12)), hexc('5a1a1a')), box(M(m, T(0, 2.28, 1.3), S(.4, .06, .05)), WHITE)]
    # campaign hat
    hm = M(m, T(0, 3.45, .15), Rx(-.12)); hb = hexc('a8804a')
    o += [cyl(M(hm, T(0, 0, 0), S(2.9, .1, 2.9)), hb, .05), cyl(M(hm, T(0, .42, 0), S(1.5, .8, 1.5)), hb, .05), cyl(M(hm, T(0, .1, 0), S(1.56, .16, 1.56)), hexc('4a2a1a')),
          box(M(hm, T(0, .82, 0), S(.15, .12, 1.2)), hexc('8a6638'))]
    # neckerchief + toggle
    o += [box(M(m, T(0, 1.75, 1.15), Rz(math.pi / 4), S(.85, .85, .1)), hexc('2e8b3a'), .05, .02), box(M(m, T(0, 2.0, 1.2), S(1.6, .22, .1)), hexc('2e8b3a'), .05, .02), ball(M(m, T(0, 1.95, 1.3), S(.25)), hexc('ffd23a'), .4)]
    # badge sash
    o += [box(M(m, T(.15, 1.6, 1.0), Rz(-.75), S(.38, 2.6, .1)), hexc('2f6fd0'), .05, .02)]
    for i, col in enumerate(('ffd23a', 'd42a2a', 'ffffff', '40b050')):
        o.append(cyl(M(m, T(-.55 + i * .37, 2.35 - i * .38, 1.12), Rx(math.pi / 2), S(.28, .06, .28)), hexc(col), .4))
    return o
def bonnet(hd):
    w = hexc('fff0f6'); pk = hexc('ff9ac0')
    return [box(M(hd, T(0, .78, -.12), S(1.5, 1.45, 1.25)), w, .05, .3), box(M(hd, T(0, 1.42, .55), S(1.6, .22, .2)), pk, .05, .08)] + \
           [box(M(hd, T(q * .76, .65, .5), S(.2, 1.3, .2)), pk, .05, .08) for q in (-1, 1)] + [box(M(hd, T(q * .45, -.02, .5), Rz(q * .5), S(.5, .12, .08)), pk, .05, 0) for q in (-1, 1)] + \
           [ball(M(hd, T(0, .3, .72), S(.5, .38, .14)), hexc('ff7ab0'), .3), cyl(M(hd, T(0, .3, .82), Rx(math.pi / 2), S(.34, .06, .34)), hexc('ffd23a'), .4)]
DADB = dict(DAD0, head_extra=bonnet)
def bigpram(m):
    n = hexc('2f4f9a'); o = [box(M(m, T(0, 1.75, 0), S(3.0, 1.5, 2.2)), n, 0, .22), box(M(m, T(0, 2.2, 1.12), S(3.1, .3, .12)), WHITE, .05, .04)]
    for i in range(7):
        a = -1.35 + i * .45; o.append(box(M(m, T(0, 2.5, -.7), Rz(a), T(0, 1.95, 0), S(1.05, .22, 1.3)), n, 0, .06))
    o.append(box(M(m, T(0, 3.3, -1.2), S(2.9, 1.9, .2)), hexc('26407e'), 0, .1))
    for x in (-1.2, 1.2):
        for z in (-.8, .8): o += [cyl(M(m, T(x, .55, z), Rz(math.pi / 2), S(1.1, .2, 1.1)), BLACK), cyl(M(m, T(x * 1.09, .55, z), Rz(math.pi / 2), S(.6, .08, .6)), hexc('d0d6e0'), .1)]
    o += [box(M(m, T(-1.55, 2.6, -.2), Rz(.5), S(.12, 1.6, .12)), hexc('d0d6e0'), .2), box(M(m, T(-1.95, 3.3, -.2), S(.14, .14, 1.4)), BLACK)]
    return o
def rattle(h): return [cyl(M(h, T(0, -.2, .3), S(.14, .7, .14)), WHITE), ball(M(h, T(0, .25, .3), S(.5)), hexc('ffd23a'), .3)]
def antlers(hd):
    a = hexc('d8c8a0'); o = []
    for q in (-1, 1):
        o += [box(M(hd, T(q * .45, 1.55, 0), Rz(-q * .3), S(.14, .9, .14)), a, .1, 0), box(M(hd, T(q * .75, 1.95, 0), Rz(-q * .9), S(.12, .6, .12)), a, .1, 0), box(M(hd, T(q * .55, 2.1, 0), Rz(q * .2), S(.12, .55, .12)), a, .1, 0),
              box(M(hd, T(q * .8, .95, -.05), Rz(-q * 1.1), S(.2, .55, .35)), hexc('8a5a30'), 0, .08)]
    # paper hat (red crown) + red nose
    o += [box(M(hd, T(0, 1.42, 0), S(1.36, .3, 1.36)), hexc('e83030'), .1, 0)] + [box(M(hd, T(x, 1.66, .66), Rz(math.pi / 4), S(.26, .26, .04)), hexc('e83030'), .1, 0) for x in (-.45, 0, .45)]
    o += [ball(M(hd, T(0, .5, .74), S(.36, .3, .26)), hexc('ff2020'), .9), box(M(hd, T(0, .3, .64), S(.9, .55, .12)), hexc('c89a6a'), 0, .1)]
    return o
REIN = dict(skin=hexc('a8743e'), shirt=hexc('8a5a30'), sleeve=hexc('8a5a30'), stripe=hexc('e8d8b8'), pants=hexc('8a5a30'), shoes=hexc('3a2a1a'), seed=1915, head_extra=antlers)
def needles(h): return [box(M(h, T(.1, .2, .5), Rx(.9), S(.08, 1.4, .08)), hexc('c0c0c8'), .4, 0), ball(M(h, T(.1, .0, .3), S(.25)), hexc('2f6fd0'))]
def bear(m, t, mood='grin'):
    """giant teddy sitting on the floor facing +z, in a blue knitted nappy"""
    c = hexc('b07840'); lt = hexc('e0b888'); bl = hexc('2f6fd0'); w = math.sin(t * 7)
    m = M(m, T(0, .08 * abs(w), 0)); o = [ball(M(m, T(0, 2.3, 0), S(3.0, 3.2, 2.6)), c, .02), ball(M(m, T(0, 2.3, .9), S(1.8, 2.0, 1.0)), lt, .02)]
    hd = M(m, T(0, 4.6, .1), Rz(.08 * w)); o += [ball(M(hd, S(2.6, 2.3, 2.3)), c, .02)] + [ball(M(hd, T(q * 1.0, 1.0, -.1), S(.9, .9, .5)), c, .02) for q in (-1, 1)] + [ball(M(hd, T(q * 1.0, 1.0, .05), S(.5, .5, .3)), lt) for q in (-1, 1)]
    o += [ball(M(hd, T(0, -.4, 1.0), S(1.1, .8, .6)), lt, .05), ball(M(hd, T(0, -.2, 1.3), S(.4, .28, .2)), BLACK, .4)]
    o += oface(M(hd, T(0, .05, 1.08)), .85, mood, t)
    if mood == 'grin': o += [ball(M(hd, T(0, -.62, 1.22), S(.75, .32, .2)), hexc('5a1a1a'), .05), box(M(hd, T(0, -.52, 1.32), S(.6, .08, .05)), WHITE)]
    for q in (-1, 1):
        o += [ball(M(m, T(q * 1.55, 3.0, .3), Rz(q * (.9 + .35 * w)), T(0, .7, 0), S(.9, 1.7, .9)), c, .02), ball(M(m, T(q * .9, .7, 1.2), S(1.1, 1.0, 2.0)), c, .02), ball(M(m, T(q * .9, .7, 2.2), S(.8, .8, .2)), lt)]
    # knitted nappy with rows and two pins
    o += [ball(M(m, T(0, 1.15, .15), S(3.2, 1.7, 2.8)), bl, .03)] + [cyl(M(m, T(0, .75 + i * .3, .15), S(3.0 - abs(i - 1.5) * .3, .08, 2.6 - abs(i - 1.5) * .3)), hexc('5a96f0'), .03) for i in range(4)]
    o += [box(M(m, T(q * 1.0, 1.55, 1.45), Rz(.3 * q), S(.5, .12, .06)), WHITE, .5, 0) for q in (-1, 1)]
    return o
def yarn(x, y, z): return [ball(M(T(x, y, z), S(.7)), hexc('2f6fd0'), .05), box(M(T(x + .1, y + .1, z + .36), Rz(.6), S(.7, .05, .02)), hexc('5a96f0'))]

@functools.lru_cache(maxsize=8)
def heart_img(sz=220):
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for w, col in ((10, (255, 255, 255, 255)), (0, (235, 50, 100, 255))):
        r = sz * .24
        d.ellipse((sz * .27 - r - w, sz * .36 - r - w, sz * .27 + r + w, sz * .36 + r + w), fill=col); d.ellipse((sz * .73 - r - w, sz * .36 - r - w, sz * .73 + r + w, sz * .36 + r + w), fill=col)
        d.polygon([(sz * .05 - w, sz * .45), (sz * .95 + w, sz * .45), (sz * .5, sz * .93 + w)], fill=col)
    return ui.drop_shadow(im)
def said(who, txt, t, y=300, size=56): return (ui.label_tag(f'{who}: "{txt}"', bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y, min(1, t / .12), pop(t, 0))
def hears(txt, t, t0, size=74):
    return [st('NAN HEARS:', t, t0, size=80, y=270, bg=PINK), (ui.label_tag(f'"{txt}"', bg=(250, 250, 252), fg=(20, 20, 20), size=min(size, int(1500 / max(10, len(txt))))), 540, 420, 1.0, pop(t, t0 + .1))]

def vcam(x, z, ty=3.0, dist=10.0, fov=42, ey=1.4): return dict(eye=(x, ty + ey, z + dist), target=(x, ty, z), fov=fov)
def room(t): return lounge(t) + [box(M(T(-6.5, 1.2, -6.5), S(3, 2.4, 2)), hexc('6b4430'), 0, .08)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; caps = (G.get('seg') or {}).get('caps', []) if G else []; t1 = caps[-1][0] if len(caps) > 1 else d * .62
    items = room(t) + nan_chair(t, dict(mouth='smile', eyes='open', hyaw=.15), x=-.4, z=1.4, horn=True)
    ov = [st('NAN MISHEARS EVERYTHING', t, .02, size=78, y=290, bg=PINK)] + ([st('EVERYTHING.', t, t1, size=110, y=450, bg=DARK)] if t >= t1 else [])
    return dict(items=items, cam=fc(1.7, 1.4, sg, 38, 33, 4.2, .1), env=lenv(), ov=ov, cap_y=1640)
def s_turkey(t, d, G):
    sg = t / d; t0 = split(G, 'nan hears', d, .48)
    if t < t0:
        items = kitchen(t) + turkey(M(T(2.6, 3.25, -3.0), S(.55))) + character(M(T(-.4, 0, 1.8), Ry(.15)), MUM0, P_(mouth='open', eyes='open', rarm=(1.5, .5), larm=(.1, .05)), t)
        return dict(items=items, cam=fc(1.6, 1.8, t / t0, 38, 35, 4.6, .12), env=kenv(), ov=[said('MUM', 'GET THE TURKEY OUT', t)], cap_y=1640)
    lt = t - t0; k = lt / (d - t0)
    items = kitchen(t) + scout_turkey(M(T(.6, 0, 1.8), Ry(-.12)), t, min(1, lt / .35)) + character(M(T(-3.3, 0, 1.6), Ry(.45)), NAN0, P_(mouth='grin', eyes='happy', larm=(1.2, .5)), t)
    return dict(items=items, cam=frame_cam([(-3.6, 0, 1.6), (2.2, 0, 1.8)], (0, .1, 1), fov=lerp(40, 37, ease(k)), margin=1.15, height=6.8), env=kenv(), ov=hears('GET THE TURKEY A SCOUT', t, t0), cap_y=1640,
                flash=.5 * max(0, 1 - lt * 4), flash_col=(255, 255, 255))
def s_gravy(t, d, G):
    sg = t / d; t0 = split(G, 'nan hears', d, .45)
    if t < t0:
        items = kitchen(t) + gravy(M(T(2.6, 3.25, -3.0), S(.9))) + character(M(T(-.3, 0, 1.8), Ry(.1)), DAD0, P_(mouth='open', eyes='open', rarm=(1.45, .25)), t)
        return dict(items=items, cam=fc(1.6, 1.8, t / t0, 38, 35, 4.8, .12), env=kenv(), ov=[said('DAD', 'PASS THE GRAVY', t)], cap_y=1640)
    lt = t - t0; k = lt / (d - t0); rx = lerp(1.6, 1.0, ease(k)); w = math.sin(t * 9)
    items = room(t) + bigpram(M(T(rx, 0, 1.2), S(1.5))) + character(M(T(rx, 1.9, 1.35)), DADB, P_(lleg=-1.5, rleg=-1.5, mouth='flat', eyes='wide', larm=(1.6 + .4 * w, .5), rarm=(1.6 - .4 * w, .5), rprop=rattle), t)
    items += character(M(T(rx - 3.5, 0, 1.6), Ry(.6)), NAN0, P_(mouth='grin', eyes='happy', rarm=(1.4, .2), walk=.4), t)
    return dict(items=items, cam=vcam(rx - 1.2, 1.4, 3.9, lerp(19.5, 18.0, ease(k)), 40, 1.4), env=lenv(), ov=hears("DAD'S A BABY", t, t0, 84), cap_y=1640,
                flash=.5 * max(0, 1 - lt * 4))
def kid_choice(t):
    return room(t) + nan_chair(t, dict(mouth='smile', eyes='open'), x=1.25, z=1.0, yaw=-.2, horn=True) + character(M(T(-1.35, 0, 1.8), Ry(.25)), ME, P_(mouth='smile', eyes='open', larm=(1.3, .3)), t)
def ccam(): return dict(eye=(0, 3.4, 13.0), target=(0, 2.6, 1.4), fov=38)
Q = 'What does Nan hear?'; A_ = 'Happy reindeer'; B_ = 'Nappy for a bear'
def s_choice(t, d, G):
    return dict(items=kid_choice(t), cam=ccam(), env=lenv(), ov=[C.choice_ov(t, d, Q, A_, B_, t_count=9, y=1250)], cap_y=270)
def s_choice2(t, d, G):
    return dict(items=kid_choice(t), cam=ccam(), env=lenv(), ov=[C.choice_ov(t + 1, d, Q, A_, B_, t_count=(d - 1.3 + 1) / d, step=.4, y=1250)], cap_y=270)
def s_A(t, d, G):
    sg = t / d; b = sg > .55
    items = room(t) + sofa(0, 1.2, hexc('5a6b8c')) + [box(M(T(-1.3, 2.7, .25), S(2.0, 1.4, .5)), hexc('d42a2a'), 0, .2)]
    items += character(M(T(-1.3, 0, 1.4), Ry(.12)), REIN, dict(SIT, mouth='grin', eyes='happy', larm=(2.4 + .3 * math.sin(t * 7), .6), rarm=(.2, .05)), t)
    items += character(M(T(1.4, 0, 1.4), Ry(-.2)), NAN0, dict(SIT, **P_(mouth='smile', eyes='happy' if b else 'open')), t)
    ov = [C.banner_ov(t, 'A', 'Happy reindeer', y=140), st('A REINDEER MOVES IN', t, d * .1, size=80, y=320, bg=RED)] + ([tag("IT'S VERY HAPPY", 460, size=64)] if b else [])
    return dict(items=items, cam=vcam(0, 1.4, 3.2, lerp(16.5, 15.0, ease(sg)), 40), env=lenv(), ov=ov, cap_y=1640)
def s_B(t, d, G):
    sg = t / d; b = sg > .55; kn = math.sin(t * 14) * .15
    items = room(t) + bear(M(T(1.6, 0, 1.2), Ry(-.2)), t, 'grin' if b else 'flat') + nan_chair(t, dict(mouth='smile', eyes='open', larm=(1.2 + kn, -.35), rarm=(1.2 - kn, -.35), rprop=needles, hpitch=.15 if not b else 0), x=-2.3, z=1.2, yaw=.3)
    items += yarn(-2.3, 2.1, 2.5)
    ov = [C.banner_ov(t, 'B', 'Nappy for a bear', y=140), st('SHE KNITS IT', t, d * .1, size=90, y=320, bg=BLUE)] + ([tag("THE BEAR'S THRILLED", 460, size=64)] if b else [])
    return dict(items=items, cam=vcam(-.3, 1.3, 3.5, lerp(18.0, 16.5, ease(sg)), 40), env=lenv(), ov=ov, cap_y=1640)
def s_love(t, d, G):
    sg = t / d; t0 = split(G, 'and nan', d, .38); on = t >= t0
    items = room(t) + sofa(0, 1.2, hexc('7a4a5a'))
    items += character(M(T(-1.3, 0, 1.4), Ry(.35)), GD, dict(SIT, **P_(mouth='smile', eyes='open' if not on else 'happy', hyaw=.25, lean=.08)), t)
    items += character(M(T(1.3, 0, 1.4), Ry(-.3)), NAN0, dict(SIT, **P_(mouth='grin' if on else 'smile', eyes='happy' if on else 'open', hyaw=-.15)), t)
    ov = [said('GRANDAD', 'I LOVE YOU', t, y=290, size=60)] + ([st('PERFECTLY', t, t0, size=110, y=440, bg=PINK)] if on else [])
    if on:
        k = t - t0; ov.append((heart_img(), 540, int(680 - 30 * math.sin(t * 3)), min(1, k / .2), (1 + .08 * math.sin(t * 7)) * pop(t, t0)))
    return dict(items=items, cam=fc(2.0, 1.4, sg, 37, 33, 4.2, .1), env=lenv(soft=True), ov=ov, cap_y=1640, vig=.45)
def s_loop(t, d, G):
    sg = t / d; t0 = split(G, 'she says', d, .5); on = t >= t0
    items = room(t) + nan_chair(t, dict(mouth='open' if on else 'flat', eyes='wide' if on else 'open', hyaw=-.2), x=1.0, z=1.2, yaw=-.25, cup=True)
    items += character(M(T(-1.9, 0, 1.8), Ry(.35)), ME, P_(mouth='open' if not on else 'flat', eyes='open', larm=(.9, .4)), t)
    ov = [said('ME', 'NAN, CAN YOU HEAR ME?', t, y=290, size=58)] + ([st('PARDON?', t, t0, size=150, y=460, bg=PINK)] if on else [])
    return dict(items=items, cam=fc(2.0, 1.5, sg, 38, 34, 4.4, .1), env=lenv(), ov=ov, cap_y=1640)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] My Nan mishears everything. [flat] Everything.", fn=s_hook, music=1.0, pad=.06, sfx=P((.02, 'whoosh', .4), (.62, 'thud', .45))),
    dict(say="[n] Mum says, get the turkey out. [up] Nan hears, get the turkey a scout.", fn=s_turkey, music=1.0, pad=.06, sfx=P((.02, 'pop', .3), (.47, 'scratch', .4), (.55, 'ding', .35))),
    dict(say="[n] Dad says, pass the gravy. [up] Nan hears, Dad's a baby.", fn=s_gravy, music=1.0, pad=.06, sfx=P((.02, 'pop', .3), (.45, 'scratch', .4), (.6, 'cheer', .3))),
    dict(say="[fast] Then I say, happy New Year. [up] What does Nan hear? You choose.", fn=s_choice, music=.6, pad=.05, sfx=P((.05, 'riser', .5),)),
    dict(say="[fast] A, happy reindeer. [fast] Or B, nappy for a bear.", fn=s_choice2, music=.6, pad=.12, sfx=lambda d, v: [(d - 1.2 + i * .4, 'snap', .5) for i in range(3)]),
    dict(say="[fast] If A, a reindeer moves into the lounge. [flat] It's very happy.", fn=s_A, music=1.0, pad=.06, sfx=P((.05, 'boom', .4), (.55, 'ding', .35))),
    dict(say="[fast] If B, she knits a nappy for a bear. [flat] The bear's thrilled.", fn=s_B, music=1.0, pad=.06, sfx=P((.05, 'boom', .4), (.55, 'cheer', .3))),
    dict(say="[n] Then Grandad whispers, I love you. [n] And Nan hears it perfectly. [flat] Every time.", fn=s_love, music=.8, pad=.08, sfx=P((.38, 'ding', .4),)),
    dict(say="[n] So I ask, Nan, can you hear me? [up] She says, pardon? Because", fn=s_loop, music=1.0, pad=.02, sfx=P((.5, 'scratch', .4), (.52, 'boom', .35))),
]
