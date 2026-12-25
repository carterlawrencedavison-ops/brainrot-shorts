"""Short 162 — 'In this town, whatever's on the front of your Christmas card comes true.' Nan sent Grandad a robin (four hundred in the kitchen); Mr Hale sends everyone a snowy village (snowed in since Monday); Dad sent Mum a cat (she's allergic, he lives in the shed). Everyone draws their own; Remi (10) has never sent a card because he can't draw (his dog looks like a lamp). Then the mayor sends the whole town a card: a T-rex in a Santa hat, he thought it'd be funny. Four hundred T-rexes, one in every house: ours ate the turkey, the tree, then sat on Grandad. The whole town hides in the church, even the robins. Everyone draws a card to fix it: a dragon, a bigger T-rex (worse). Everyone looks at Remi: he draws them all going home, it looks like a chicken. Four hundred chickens. Turns out T-rexes are just big chickens anyway. Now everyone gets eggs every morning; the mayor's still scared of ours. 'What would you put on the front of your card?' ~70s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v94 import house
from v104 import cat
from v109 import MAYOR
from v123 import arm, dg, SPOT
from v126 import street as street126
from v143 import shed
from v145 import fc
from v156 import church, chc

OUTFILE = 'Short 162 - Christmas Cards Come True.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1620; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'four hundred in the kitchen.': '400 in the kitchen.', "I'm ten.": "I'm 10.", 'Four hundred T-rexes.': '400 T-rexes.', 'Four hundred chickens.': '400 chickens.'}
HIGHLIGHT = ['card', 'true.', 'robin.', 'kitchen.', 'snowy', 'village.', 'monday.', 'cat', 'allergic.', 'shed', 'remi.', 'never', 'draw.', 'lamp.', 'mayor', 't-rex.',
             'santa', 'hat.', 'funny.', 't-rexes.', 'house.', 'turkey.', 'tree.', 'grandad.', 'homework.', 'church.', 'robins.', 'dragon.', 'worse.', 'me.', 'chicken.', 'chickens.', 'eggs', 'scared']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None, shirt=hexc('5a6a8a'), sleeve=hexc('5a6a8a'))
REMI = dict(skin=SKIN2, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), stripe=hexc('2e6ad0'), pants=hexc('2f3a4a'), hair=(hexc('3a2a1a'), 'curly'), scale=.8, seed=1621)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
GREEN = hexc('4a9a3a'); GDK = hexc('2e6a26')
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def street(t): return street126(t, n=12)

# ---------- 3D props ----------
def robin(m, t, i=0):
    hop = .15 * max(0, math.sin(t * 7 + i * 1.7)); m = M(m, T(0, hop, 0))
    return [ball(M(m, T(0, .3, 0), S(.36, .32, .36)), hexc('7a5232'), .05), ball(M(m, T(0, .28, .2), S(.24, .22, .16)), hexc('e0502a'), .1),
            ball(M(m, T(0, .58, .1), S(.2)), hexc('7a5232'), .05), box(M(m, T(0, .56, .3), S(.06, .06, .14)), hexc('e8b830'))]
def robins(t, n=60, cx=0, cz=2.0, w=9, d=6, y=0.0, seed=1):
    r = random.Random(seed); o = []
    for i in range(n): o += robin(M(T(cx + r.uniform(-w / 2, w / 2), y + r.choice((0, 0, 0, 1.8, 3.3)) * (y == 0), cz + r.uniform(-d / 2, d / 2)), Ry(r.uniform(-.8, .8))), t, i)
    return o
def trex(m, t, s=1.0, bite=0.0, mood='happy', hat=True, step=0.0):
    """green T-rex in a Santa hat, facing +z, ~9.5 tall at s=1"""
    m = M(m, S(s)); jaw = (.35 + .35 * math.sin(t * 6)) * bite; sw = .35 * math.sin(t * 5) * step
    o = [ball(M(m, T(0, 4.6, -.4), Rx(.35), S(1.9, 2.3, 2.6)), GREEN, .04), ball(M(m, T(0, 4.3, .4), Rx(.35), S(1.3, 1.7, 1.6)), hexc('b8d880'), .04)]
    o += [box(M(m, T(0, 4.0 - .4 * k, -2.6 - 1.3 * k), Rx(.25), S(1.6 - .35 * k, 1.4 - .3 * k, 1.6)), GREEN, .03, .3) for k in range(4)]
    for q in (-1, 1):
        a = q * sw; o += [box(M(m, T(q * 1.2, 3.2, -.5), Rx(a), T(0, -1.0, 0), S(1.1, 2.4, 1.3)), GREEN, .03, .3), box(M(m, T(q * 1.2, 3.2, -.5), Rx(a), T(0, -2.9, .3), S(.9, .7, 1.8)), GDK, .03, .2)]
        o += [box(M(m, T(q * 1.1, 5.0, 1.6), Rx(.9 + .3 * math.sin(t * 8 + q)), S(.3, .8, .3)), GREEN, .03, .1)]
    h = M(m, T(0, 7.0, 1.0))
    o += [box(M(h, T(0, .3, .8), S(1.9, 1.3, 2.6)), GREEN, .04, .35), box(M(h, T(0, -.5, 1.0), Rx(jaw), S(1.7, .45, 2.2)), GDK, .03, .2)]
    o += [box(M(h, T(x * .55, -.3, 2.12 - abs(x) * .1), S(.16, .3, .1)), WHITE, .2, .02) for x in (-1.3, -.65, 0, .65, 1.3)]
    for q in (-1, 1):
        o += [ball(M(h, T(q * .5, .62, 2.1), S(.36, .42, .12)), WHITE, .2), ball(M(h, T(q * .48, .58, 2.2), S(.18, .22, .06)), BLACK)]
        o += [ball(M(h, T(q * .35, .15, 2.12), S(.08)), GDK)]
        if mood == 'angry': o.append(box(M(h, T(q * .5, 1.0, 2.15), Rz(q * -.4), S(.5, .1, .06)), BLACK))
    if hat: o += [box(M(h, T(0, 1.15, .4), S(2.1, .4, 2.0)), WHITE, .1, .15), box(M(h, T(0, 1.75, .2), Rx(-.25), S(1.6, .9, 1.6)), hexc('d42a2a'), .05, .2), box(M(h, T(0, 2.4, -.2), Rx(-.6), S(1.0, .8, 1.0)), hexc('d42a2a'), .05, .2), ball(M(h, T(0, 2.75, -.7), S(.4)), WHITE, .2)]
    return o
def chicken(m, t, i=0, s=1.0, walk=1.0):
    b = .1 * abs(math.sin(t * 8 + i)) * walk; m = M(m, S(s), T(0, b, 0), Ry(.15 * math.sin(t * 3 + i)))
    o = [ball(M(m, T(0, 1.0, 0), S(.75, .65, .9)), WHITE, .1), box(M(m, T(0, 1.2, -.8), Rx(-.5), S(.5, .6, .3)), hexc('f0f0ea'), 0, .1), ball(M(m, T(0, 1.75, .45), S(.38)), WHITE, .1)]
    o += [box(M(m, T(0, 2.17, .45), S(.12, .22, .38)), hexc('d42a2a'), .1, .05), box(M(m, T(0, 1.7, .86), S(.18, .12, .22)), hexc('f0b020'), .1, .02), ball(M(m, T(0, 1.52, .72), S(.1, .16, .08)), hexc('d42a2a'))]
    o += [ball(M(m, T(q * .2, 1.85, .78), S(.08)), BLACK) for q in (-1, 1)]
    return o + [box(M(m, T(q * .25, .3, 0), Rx(.4 * math.sin(t * 8 + q * 1.6 + i) * walk), T(0, -.1, 0), S(.08, .55, .08)), hexc('f0b020')) for q in (-1, 1)]
def chickens(t, n=30, cx=0, cz=2.0, w=12, d=6, seed=2, s=1.0):
    r = random.Random(seed); o = []
    for i in range(n): o += chicken(M(T(cx + r.uniform(-w / 2, w / 2), 0, cz + r.uniform(-d / 2, d / 2)), Ry(r.uniform(-.9, .9))), t, i, s)
    return o
def poof(t, t0, x, y, z, s=3.0):
    k = (t - t0) / .4
    if k < 0 or k > 1: return []
    return [ball(M(T(x + math.cos(a) * k * s, y + math.sin(a * 1.3) * k * s * .6, z), S((1 - k) * s * .45)), WHITE, .5) for a in (0, 1.2, 2.4, 3.6, 4.8)]
def snowbank(h): return [box(M(T(0, h / 2, -6), S(60, h, 14)), hexc('f2f6fc'), .05, .5)]
def turkey_plate(x, z): return [cyl(M(T(x, 3.1, z), S(1.5, .06, 1.5)), WHITE, .05), ball(M(T(x, 3.6, z), S(1.2, .8, 1.0)), hexc('c8823e'), .06)]
def table(x, z): return [box(M(T(x, 2.9, z), S(3.6, .3, 2.4)), hexc('8a5a3a'), 0, .1)] + [box(M(T(x + a, 1.4, z + b), S(.3, 2.8, .3)), hexc('6b4430')) for a in (-1.5, 1.5) for b in (-1, 1)]

# ---------- 2D card drawings ----------
@functools.lru_cache(maxsize=16)
def card_img(kind, w=420, h=520):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 10, w - 2, h - 2), 18, fill=(0, 0, 0, 90))
    d.rounded_rectangle((0, 0, w - 8, h - 12), 18, fill=(252, 250, 244, 255), outline=(200, 40, 40, 255), width=10)
    cx, cy = (w - 8) // 2, (h - 12) // 2 - 30; k = 6
    if kind == 'robin':
        d.ellipse((cx - 110, cy - 70, cx + 90, cy + 110), fill=(122, 82, 50)); d.ellipse((cx - 60, cy - 10, cx + 70, cy + 100), fill=(224, 80, 42))
        d.ellipse((cx + 30, cy - 130, cx + 130, cy - 30), fill=(122, 82, 50)); d.polygon([(cx + 125, cy - 85), (cx + 175, cy - 75), (cx + 125, cy - 65)], fill=(232, 184, 48)); d.ellipse((cx + 80, cy - 100, cx + 98, cy - 82), fill=(0, 0, 0))
    elif kind == 'village':
        d.rectangle((20, cy + 60, w - 28, h - 70), fill=(235, 240, 248))
        for i, x in enumerate((60, 170, 280)):
            d.rectangle((x - 40, cy - 10, x + 40, cy + 70), fill=((168, 90, 72), (107, 122, 143), (163, 134, 106))[i]); d.polygon([(x - 50, cy - 10), (x, cy - 60), (x + 50, cy - 10)], fill=(245, 248, 252))
        for i in range(30): x = (i * 53) % (w - 40) + 20; y = (i * 37) % (cy) + 20; d.ellipse((x, y, x + 10, y + 10), fill=(180, 200, 230))
    elif kind == 'cat':
        d.ellipse((cx - 100, cy - 20, cx + 100, cy + 130), fill=(240, 150, 60)); d.ellipse((cx - 75, cy - 140, cx + 75, cy + 0), fill=(240, 150, 60))
        d.polygon([(cx - 70, cy - 110), (cx - 50, cy - 170), (cx - 20, cy - 125)], fill=(240, 150, 60)); d.polygon([(cx + 70, cy - 110), (cx + 50, cy - 170), (cx + 20, cy - 125)], fill=(240, 150, 60))
        for q in (-1, 1): d.ellipse((cx + q * 35 - 12, cy - 85, cx + q * 35 + 12, cy - 60), fill=(0, 0, 0))
    elif kind == 'lamp':  # Remi's dog. it looks like a lamp
        d.polygon([(cx - 90, cy - 40), (cx + 90, cy - 40), (cx + 50, cy - 150), (cx - 50, cy - 150)], fill=(230, 200, 90), outline=(60, 40, 20), width=k)
        d.line((cx, cy - 40, cx + 8, cy + 110), fill=(60, 40, 20), width=12); d.ellipse((cx - 70, cy + 100, cx + 70, cy + 140), outline=(60, 40, 20), width=k)
        d.ellipse((cx - 30, cy - 110, cx - 14, cy - 94), fill=(0, 0, 0)); d.ellipse((cx + 14, cy - 110, cx + 30, cy - 94), fill=(0, 0, 0)); d.line((cx + 70, cy - 60, cx + 120, cy - 20), fill=(60, 40, 20), width=k)
    elif kind in ('trex', 'bigtrex'):
        g = (74, 154, 58); s = 1.0 if kind == 'trex' else 1.25
        d.ellipse((cx - 80 * s, cy - 20 * s, cx + 60 * s, cy + 120 * s), fill=g); d.polygon([(cx - 70 * s, cy + 40 * s), (cx - 170 * s, cy + 130 * s), (cx - 60 * s, cy + 100 * s)], fill=g)
        d.rectangle((cx - 10 * s, cy - 110 * s, cx + 110 * s, cy - 30 * s), fill=g); d.ellipse((cx + 50 * s, cy - 95 * s, cx + 70 * s, cy - 75 * s), fill=(0, 0, 0))
        for i in range(5): d.polygon([(cx + 10 * s + i * 20 * s, cy - 30 * s), (cx + 20 * s + i * 20 * s, cy - 14 * s), (cx + 30 * s + i * 20 * s, cy - 30 * s)], fill=(255, 255, 255))
        d.polygon([(cx - 5 * s, cy - 110 * s), (cx + 100 * s, cy - 110 * s), (cx + 20 * s, cy - 190 * s)], fill=(212, 42, 42)); d.ellipse((cx + 5 * s, cy - 205 * s, cx + 35 * s, cy - 175 * s), fill=(255, 255, 255))
        for q in (-1, 1): d.rectangle((cx + q * 30 * s - 12, cy + 100 * s, cx + q * 30 * s + 12, cy + 150 * s), fill=g)
    elif kind == 'dragon':
        r = (200, 50, 40); d.ellipse((cx - 90, cy - 30, cx + 70, cy + 100), fill=r); d.polygon([(cx - 20, cy - 20), (cx - 130, cy - 140), (cx + 30, cy - 50)], fill=(160, 30, 30)); d.ellipse((cx + 40, cy - 100, cx + 140, cy - 20), fill=r)
        d.polygon([(cx + 135, cy - 60), (cx + 200, cy - 90), (cx + 190, cy - 40)], fill=(255, 160, 30))
    elif kind == 'chicken':  # Remi's drawing: wobbly
        d.ellipse((cx - 100, cy - 40, cx + 80, cy + 110), outline=(40, 40, 40), width=k, fill=(255, 255, 255)); d.ellipse((cx + 20, cy - 120, cx + 100, cy - 40), outline=(40, 40, 40), width=k, fill=(255, 255, 255))
        d.polygon([(cx + 95, cy - 85), (cx + 140, cy - 75), (cx + 95, cy - 65)], fill=(240, 176, 32)); d.polygon([(cx + 40, cy - 120), (cx + 55, cy - 150), (cx + 70, cy - 120)], fill=(212, 42, 42))
        d.line((cx - 20, cy + 110, cx - 30, cy + 160), fill=(240, 176, 32), width=8); d.line((cx + 20, cy + 110, cx + 30, cy + 160), fill=(240, 176, 32), width=8); d.ellipse((cx + 60, cy - 95, cx + 72, cy - 83), fill=(0, 0, 0))
        tx = ui.outlined_text('GO HOME', size=44, fill=(20, 20, 20), stroke=(255, 255, 255), sw=2, shadow=False); im.alpha_composite(tx.convert('RGBA'), (max(0, (w - 8 - tx.size[0]) // 2), cy - 210 if cy - 210 > 10 else 14))
    tx = ui.outlined_text('Merry Christmas', size=42, fill=(200, 40, 40), stroke=(255, 255, 255), sw=2, shadow=False)
    im.alpha_composite(tx.convert('RGBA'), (max(0, (w - 8 - tx.size[0]) // 2), h - 12 - tx.size[1] - 20))
    return im
def card(kind, t, t0=0.0, x=540, y=560, sc=.8, rot=0.0):
    im = card_img(kind)
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return (im, x, y, 1.0, sc * pop(t, t0))

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5; items = lounge(t) + character(M(T(-1.6, 0, 2.2), Ry(.3)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.5, .3)), t)
    if b: items += robins(t, 18, 1.6, 2.6, 4, 3) + poof(t, d * .5, 1.6, 1.0, 2.6)
    ov = [st('YOUR CHRISTMAS CARD', t, .05, size=80, y=300, rot=-3), st('COMES TRUE', t, d * .35, size=110, y=430, bg=(40, 150, 80))] if sg > .35 else [st('YOUR CHRISTMAS CARD', t, .05, size=80, y=300, rot=-3)]
    ov += [card('robin', t, .2, 820, 700, .55, -8)]
    return dict(items=items, cam=fc(2.6, 2.4, sg, 40, 36, 4.6, .1), env=lenv(), ov=ov, cap_y=1600)
def s_robin(t, d, G):
    sg = t / d; items = lounge(t) + robins(t, 70, 0, 2.6, 10, 5) + character(M(T(0, 0, 2.2)), GRAN, dict(mouth='shock', eyes='wide', larm=(1.3, .5), rarm=(1.3, .5)), t)
    items += [i for k in range(6) for i in robin(M(T(-.9 + .36 * k, 4.95 + .03 * (k % 2), 2.2), S(.8)), t, k)]
    return dict(items=items, cam=fc(2.4, 2.4, sg, 40, 35, 4.8, .1), env=lenv(), ov=[tag('NAN SENT GRANDAD A ROBIN', 300, size=62), st('400 IN THE KITCHEN', t, d * .45, size=86, y=440, bg=(200, 80, 40))] if sg > .45 else [tag('NAN SENT GRANDAD A ROBIN', 300, size=62), card('robin', t, .1, 820, 560, .45, 6)], cap_y=1600)
def s_snow(t, d, G):
    sg = t / d; items = street(t) + snowbank(5.2) + character(M(T(0, -2.4, 1.8)), DAD0, dict(mouth='sad', eyes='tired', larm=(2.0, .5), rarm=(2.0, .5)), t)
    items += character(M(T(-2.6, -3.0, 1.4), Ry(.3)), REMI, dict(mouth='flat', eyes='look', larm=(.1, .05), rarm=(2.2, .4)), t)
    ov = [tag("MR HALE'S CARD", 300, size=80), card('village', t, .1, 820, 600, .42, -6)] + ([st('SNOWED IN SINCE MONDAY', t, d * .5, size=70, y=440, bg=(40, 120, 220))] if sg > .5 else [])
    return dict(items=items, cam=fc(3.0, 1.8, sg, 40, 36, 3.4, .1), env=day_env(), ov=ov, cap_y=1600)
def s_cat(t, d, G):
    sg = t / d; b = sg > .55; items = street(t)
    if not b: items += character(M(T(-1.6, 0, 1.8), Ry(.3)), MUM0, dict(mouth='open', eyes='closed', larm=(1.6, .2), rarm=(1.6, .2), hpitch=-.2), t) + cat(M(T(1.6, 0, 2.0), Ry(-.4), S(1.1)), t, 'happy')
    else: items += shed(1.6, -1.0) + character(M(T(-1.4, 0, 1.6), Ry(.3)), DAD0, dict(mouth='sad', eyes='tired', larm=(.1, .05), rarm=(1.2, .3)), t)
    ov = [tag("DAD'S CARD FOR MUM", 300, size=74)] + ([card('cat', t, .1, 820, 600, .42, 6), st('SHE\'S ALLERGIC', t, d * .3, size=86, y=440)] if not b else [st('DAD LIVES IN THE SHED', t, d * .55, size=74, y=440, bg=(40, 120, 220))])
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 4.8, .1), env=day_env(), ov=ov, cap_y=1600, shake=.06 if not b and (t * 3) % 1 < .2 else 0)
def s_me(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), REMI, dict(mouth='flat', eyes='look', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.3, 2.6, sg, 40, 34, 3.8, .1), env=lenv(), ov=[tag('REMI, 10', 300, size=100)] + ([st('CARDS SENT: 0', t, d * .45, size=96, y=440, bg=(20, 20, 30))] if sg > .45 else []), cap_y=1600)
def s_lamp(t, d, G):
    sg = t / d; b = sg > .55; items = lounge(t) + character(M(T(-1.6, 0, 2.4), Ry(.3)), REMI, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.2, .3)), t)
    items += dg(M(T(1.6, 0, 2.6), Ry(-.4)), t, **SPOT, s=1.3, sit=True)[0]
    ov = [st("I CAN'T DRAW", t, .1, size=100, y=300)] + ([card('lamp', t, d * .55, 540, 560, .62, -4), tag('MY DOG', 820, size=70)] if b else [])
    return dict(items=items, cam=fc(2.4, 2.4, sg, 40, 36, 3.8, .1), env=lenv(), ov=ov, cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .5; items = street(t) + character(M(T(-1.0, 0, 1.8), Ry(.2)), MAYOR, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .3)), t)
    ov = [st("THE MAYOR'S CARD", t, .05, size=86, y=300, bg=(40, 40, 60)), tag('TO: THE WHOLE TOWN', 430, size=64)] + ([card('trex', t, d * .5, 790, 680, .55, 5)] if b else [])
    return dict(items=items, cam=fc(2.2, 1.8, sg, 40, 35, 4.8, .1), env=day_env(), ov=ov, cap_y=1600)
def s_funny(t, d, G):
    sg = t / d; items = street(t) + character(M(T(0, 0, 2.0)), MAYOR, dict(mouth='grin', eyes='closed', larm=(.6, .2), rarm=(.6, .2), jump=.1 * abs(math.sin(t * 9)), hpitch=-.15), t)
    return dict(items=items, cam=fc(1.4, 2.0, sg, 40, 32, 4.6, .1), env=day_env(), ov=[st('"IT\'LL BE FUNNY"', t, .1, size=96, y=300, bg=(230, 180, 40))], cap_y=1600)
def s_rexes(t, d, G):
    sg = t / d; items = street(t)
    for i, x in enumerate((-9.6, -3.2, 3.2, 9.6)):
        if sg > .1 + i * .12: items += trex(M(T(x, 0, -17), Ry(.15 * (1 if x < 0 else -1))), t, 1.15, bite=.6 if i % 2 else 0) + poof(t, d * (.1 + i * .12), x, 6, -16, 5)
    return dict(items=items, cam=frame_cam([(-11, 0, -18), (11, 0, -18)], (0, .1, 1), fov=lerp(40, 36, ease(sg)), margin=1.0, height=13), env=day_env(), ov=[st('400 T-REXES', t, .05, size=110, y=300)] + ([tag('ONE IN EVERY HOUSE', 440, size=72)] if sg > .5 else []), cap_y=1600, shake=.05)
def s_ours(t, d, G):
    sg = t / d; ph = 0 if sg < .33 else (1 if sg < .62 else 2)
    items = lounge(t, tree=ph == 0) + trex(M(T(1.4, 0, -3.0), Ry(-.3)), t, .85, bite=1 if ph < 2 else 0, mood='happy')
    if ph == 0: items += table(-2.0, 2.0) + turkey_plate(-2.0, 2.0)
    elif ph == 1: items += table(-2.0, 2.0)
    else: items += character(M(T(-.4, 0, 1.6), S(1.35, .5, 1.35)), GRAN, dict(mouth='shock', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)), t) + [ball(M(T(-.2, 3.3, .6), S(2.4, 1.4, 2.2)), GREEN, .04)]
    lab = st(('THE TURKEY', 'THE TREE', 'GRANDAD'), t, 0, size=100, y=300) if False else st(('ATE: THE TURKEY', 'ATE: THE TREE', 'SAT ON: GRANDAD')[ph], t, d * (0, .33, .62)[ph], size=86, y=300, bg=((200, 120, 40), (40, 150, 80), (200, 40, 40))[ph])
    return dict(items=items, cam=frame_cam([(-3.4, 0, 2.0), (3.8, 0, -3.0)], (0, .18, 1), fov=40, margin=1.05, height=11.8), env=lenv(), ov=[lab], cap_y=1800 if ph == 2 else 1600, shake=.1 if ph == 2 and sg < .75 else 0)
def s_hale(t, d, G):
    sg = t / d; b = sg > .5; items = street(t) + trex(M(T(1.6, 0, -2.5), Ry(-.2)), t, .62, mood='happy')
    items += character(M(T(-2.0, 0, 1.8), Ry(.3)), REMI, dict(mouth='sad' if b else 'flat', eyes='tired' if b else 'look', larm=(.1, .05), rarm=(1.3, .3) if b else (.1, .05), rprop=(lambda h: [box(M(h, T(0, -.5, .4), S(1.0, 1.3, .05)), WHITE, 0, .02), box(M(h, T(0, -.3, .45), S(.4, .4, .02)), hexc('d42a2a'))]) if b else None), t)
    ov = [tag("MR HALE'S T-REX", 300, size=84), st('MARKS OUR HOMEWORK', t, .2, size=74, y=440, bg=(40, 120, 220))] + ([st('D-', t, d * .5, size=150, y=600)] if b else [])
    return dict(items=items, cam=frame_cam([(-2.6, 0, 1.8), (2.6, 0, -2.5)], (0, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.05, height=7.0), env=day_env(), ov=ov, cap_y=1600)
def s_church(t, d, G):
    sg = t / d; items = church(t, door=min(1, sg * 2)) + ground(hexc('eef2f8')) + snow(t, (0, 0, 0), 20, 24)
    r = random.Random(7)
    for i in range(8):
        x = lerp(-6 + i * 1.7, (-1 + (i % 3)) * .8, ease(min(1, sg * 1.3))); s = dict(skin=(SKIN, SKIN2, SKIN3)[i % 3], shirt=hexc(('d42a2a', '2e6ad0', '2e8b3a', 'e0a030', '7a3ad0', 'c8283a', '2bb5a5', '5a6a8a')[i]), pants=hexc('2f3a4a'), hair=(hexc('3a2a1a'), ('flat', 'spiky', 'long', 'curly')[i % 4]), seed=1650 + i)
        s['sleeve'] = s['shirt']; items += character(M(T(x, 0, 1.5 + (i % 2) * 1.4), Ry(math.pi)), s, dict(walk=1.0, larm=(1.3, .5), rarm=(1.3, .5)), t)
    items += robins(t, 14, 0, 4.5, 8, 2, seed=4)
    return dict(items=items, cam=chc(sg), env=day_env(), ov=[st('EVERYONE HIDES IN THE CHURCH', t, .05, size=62, y=300)] + ([tag('EVEN THE ROBINS', 440, size=76)] if sg > .55 else []), cap_y=1600)
def s_fix(t, d, G):
    sg = t / d; ph = 0 if sg < .3 else (1 if sg < .6 else 2)
    if ph < 2:
        items = lounge(t, tree=False) + character(M(T(-1.6, 0, 2.6), Ry(.3)), (HALE, NAN0)[ph], dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.5, .3)), t)
        ov = [st('EVERYONE DRAWS A FIX', t, .05, size=78, y=300, bg=(40, 120, 220)), card(('dragon', 'bigtrex')[ph], t, d * (0, .3)[ph], 760, 680, .5, 6)]
        cm = fc(2.2, 2.6, sg, 40, 37, 4.4, .1); e = lenv()
    else:
        items = street(t) + trex(M(T(0, 0, -14), Ry(0)), t, 2.2, bite=1, mood='angry') + poof(t, d * .6, 0, 12, -12, 8)
        ov = [st('WORSE.', t, d * .6, size=140, y=300)]; cm = frame_cam([(-8, 0, -14), (8, 0, -14)], (0, .05, 1), fov=40, margin=1.0, height=22); e = day_env()
    return dict(items=items, cam=cm, env=e, ov=ov, cap_y=1600, shake=.12 if ph == 2 else 0)
def s_look(t, d, G):
    sg = t / d; items = church(t, 1.0) + ground(hexc('eef2f8')) + character(M(T(0, 0, 3.4)), REMI, dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(.1, .05)), t)
    for i, x in enumerate((-4.5, -2.4, 2.4, 4.5)): items += character(M(T(x, 0, 1.4), Ry(.35 if x < 0 else -.35)), (MAYOR, NAN0, HALE, MUM0)[i], dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=frame_cam([(-5, 0, 1.4), (5, 0, 1.4), (0, 0, 3.4)], (0, .15, 1), fov=lerp(40, 34, ease(sg)), margin=1.05, height=5.0), env=day_env(), ov=[tag('...', 300, size=110)], cap_y=1600)
def s_draw(t, d, G):
    sg = t / d; b = sg > .45; items = lounge(t, tree=False) + character(M(T(-1.0, 0, 2.6), Ry(.2)), REMI, dict(mouth='flat' if b else 'grin', eyes='tired' if b else 'happy', larm=(.1, .05), rarm=(1.3, .2) if b else (1.0, .3 * math.sin(t * 12))), t)
    ov = [st('GO HOME, T-REXES', t, .05, size=80, y=300, bg=(40, 150, 80))] + ([card('chicken', t, d * .45, 790, 720, .55, -5)] if b else [])
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 36, 3.8, .1), env=lenv(), ov=ov, cap_y=1600)
def s_chickens(t, d, G):
    sg = t / d; items = street(t) + chickens(t, 40, 0, 1.0, 18, 7) + [i for x in (-9.6, -3.2, 3.2, 9.6) for i in poof(t, .05, x, 3, -10, 6)]
    return dict(items=items, cam=frame_cam([(-7, 0, 1), (7, 0, 1)], (0, .15, 1), fov=lerp(40, 34, ease(sg)), margin=1.0, height=4.0), env=day_env(), ov=[st('400 CHICKENS', t, .05, size=120, y=300, bg=(230, 180, 40))], cap_y=1600)
def s_fact(t, d, G):
    sg = t / d; items = street(t) + trex(M(T(-3.0, 0, -2.0), Ry(.3)), t, .62, hat=True) + chicken(M(T(2.4, 0, 1.6), Ry(-.3)), t, 0, 2.2, walk=.3)
    return dict(items=items, cam=frame_cam([(-4.2, 0, -2.0), (3.2, 0, 1.6)], (0, .1, 1), fov=40, margin=1.05, height=6.6), env=day_env(), ov=[tag('T-REX', 300, size=80), st('= BIG CHICKEN', t, d * .45, size=96, y=430, bg=(40, 150, 80))] if sg > .45 else [tag('T-REX', 300, size=80)], cap_y=1600)
def s_eggs(t, d, G):
    sg = t / d; b = sg > .5; items = street(t)
    if not b:
        items += character(M(T(-1.2, 0, 1.8), Ry(.3)), REMI, dict(mouth='grin', eyes='happy', larm=(1.2, .3), rarm=(1.2, .3), lprop=lambda h: [ball(M(h, T(0, -.2, .5), S(.32, .42, .32)), hexc('f4ead8'), .1)]), t) + chicken(M(T(1.6, 0, 2.0), Ry(-.4)), t, 1, 1.4, 0)
        ov = [st('EGGS EVERY MORNING', t, .05, size=80, y=300, bg=(230, 180, 40))]
    else:
        x = lerp(-4.5, .6, sg); items += character(M(T(x + 2.4, 0, 1.6), Ry(1.57)), MAYOR, dict(mouth='shock', eyes='wide', walk=1.4, larm=(2.0, .5), rarm=(2.0, .5)), t) + chicken(M(T(x, 0, 1.8), Ry(1.57)), t, 2, 1.5, 1.6)
        ov = [st('THE MAYOR: STILL SCARED', t, d * .5, size=72, y=300, bg=(40, 40, 60))]
    return dict(items=items, cam=fc(3.6, 1.6, sg if not b else 0, 40, 37, 4.6, .1), env=day_env(), ov=ov, cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), REMI, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.5, .3)), t) + chicken(M(T(2.2, 0, 2.8), Ry(-.3)), t, 3, 1.3, 0)
    return dict(items=items, cam=fc(2.0, 2.6, sg, 40, 36, 3.8, .1), env=lenv(), ov=[st("WHAT'S ON YOUR CARD?", t, .05, size=86, y=300, bg=(40, 150, 80))], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whatever's on the front of your Christmas card, [drama] comes true.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'pop', .6))),
    dict(say="[n] Nan sent Grandad a robin. [flat] Now there's four hundred in the kitchen.", fn=s_robin, music=1.0, pad=.1, sfx=P((.45, 'pop', .5),)),
    dict(say="[n] Mr Hale sends everyone a snowy village. [flat] We've been snowed in since Monday.", fn=s_snow, music=1.0, pad=.1, sfx=P((.5, 'thud', .5),)),
    dict(say="[n] Dad sent Mum a card with a cat on. She's allergic. [flat] He lives in the shed now.", fn=s_cat, music=1.0, pad=.1, sfx=P((.3, 'pop', .4), (.55, 'door', .5))),
    dict(say="[n] Me? I'm Remi. I'm ten. [flat] The only one in town who's never sent a card.", fn=s_me, music=1.0, pad=.15, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Everyone draws their own. And I can't draw. [flat] My dog looks like a lamp.", fn=s_lamp, music=1.0, pad=.15, sfx=P((.55, 'pop', .5),)),
    dict(say="[n] But one day, the mayor sends the whole town a card. [drama] A T-rex. In a Santa hat.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.1, 'riser', .4), (.5, 'boom', .5))),
    dict(say="[flat] He thought it would be funny.", fn=s_funny, music=1.0, pad=.15, sfx=P((.1, 'ding', .3),)),
    dict(say="[drama] Four hundred T-rexes. One in every house.", fn=s_rexes, music=1.1, pad=.1, sfx=P((.1, 'boom', .6), (.22, 'thud', .6), (.34, 'thud', .6), (.46, 'thud', .6))),
    dict(say="[n] Ours ate the turkey. Then the tree. [flat] Then it sat on Grandad.", fn=s_ours, music=1.0, pad=.1, sfx=P((.05, 'snap', .5), (.33, 'snap', .5), (.62, 'thud', .8))),
    dict(say="[n] Mr Hale's is marking our homework. [flat] I got a D minus.", fn=s_hale, music=1.0, pad=.1, sfx=P((.5, 'sad_trombone', .4),)),
    dict(say="[n] The whole town hides in the church. [flat] Even the robins.", fn=s_church, music=1.0, pad=.1, sfx=P((.1, 'door', .5), (.55, 'pop', .4))),
    dict(say="[n] Everyone draws a card to fix it. A dragon. A bigger T-rex. [flat] That made it worse.", fn=s_fix, music=1.0, pad=.1, sfx=P((.05, 'pop', .4), (.3, 'pop', .4), (.6, 'boom', .7))),
    dict(say="[n] Then everyone looks at me.", fn=s_look, music=.3, pad=.25, sfx=P((.2, 'scratch', .4),)),
    dict(say="[n] I draw them all going home. [flat] It looks like a chicken.", fn=s_draw, music=.6, pad=.15, sfx=P((.45, 'pop', .5),)),
    dict(say="[drama] Four hundred chickens.", fn=s_chickens, music=1.1, pad=.25, sfx=P((.05, 'boom', .5), (.2, 'cheer', .3))),
    dict(say="[n] Turns out, T-rexes are just big chickens anyway.", fn=s_fact, music=1.0, pad=.15, sfx=P((.45, 'ding', .5),)),
    dict(say="[n] Now everyone gets eggs every morning. [flat] The mayor's still scared of ours.", fn=s_eggs, music=1.0, pad=.1, sfx=P((.1, 'pop', .4), (.5, 'whoosh', .4))),
    dict(say="[q] What would you put on the front of your card?", fn=s_end, music=1.0, pad=.3, sfx=P((.05, 'ding', .4),)),
]
