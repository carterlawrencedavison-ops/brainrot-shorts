"""Short 147 — 'In this town, if you wrap a present badly, it grows legs and runs away.' Dad's presents leave before he's finished the sellotape; Grandad's present for Nan has been on the run since 1998 (it sends postcards); Nan wraps hers so tight you need a crowbar. Bea (10) is the worst wrapper in town: every present she's ever wrapped ran off, Mum's never had one from her. This year she made Mum something special and wrapped it for three hours: it grew legs in four seconds. Out the door, down the high street, past the church; every badly wrapped present in town joins in (Dad's, Grandad's, even Santa's). She chases it all night across town, to the hospital, where Mum's working the night shift on Christmas Eve, on her own. It knocks, Mum opens the door: a photo of the two of them; she cries. Then four hundred more knock: the whole ward gets a present. A bad wrap doesn't run away, it runs to whoever needs it most. Grandad's is still in Spain, though. 'Where would yours run off to?' ~70s story."""
import math, random, functools
import numpy as np
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import DAD, NAN, MUM, lounge, lounge_env
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v94 import house
from v126 import church
from v129 import face
from v85 import nightenv
from v145 import street, fc, nt, dark, walker
from lib4 import SANTA

OUTFILE = 'Short 147 - Bad Wrapping Runs Away.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1470; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen ninety eight.': '1998.', "I'm ten.": "I'm 10.", 'three hours.': '3 hours.', 'four seconds.': '4 seconds.', 'Four hundred': '400'}
HIGHLIGHT = ['badly', 'legs', 'runs', 'sellotape', 'postcards', 'crowbar', 'bea', 'worst', 'wrapper', 'mum', 'special', 'hours', 'seconds',
             'santa', 'professional', 'hospital', 'night', 'shift', 'photo', 'cries', 'four', 'hundred', 'ward', 'needs', 'spain']

BEA = dict(skin=SKIN2, shirt=hexc('2fa0a0'), sleeve=hexc('2fa0a0'), stripe=WHITE, pants=hexc('3a3f5a'), hair=(hexc('2a1a10'), 'long'), scale=.8, seed=1471)
NURSE = dict(MUM, shirt=hexc('4a8fd0'), sleeve=hexc('4a8fd0'), pants=hexc('4a8fd0'), shoes=WHITE, seed=1472)
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
COLS = ['d42a2a', '2e8b3a', '2f6fd0', 'e8b830', '9b59d0', 'e07ab0']
LEGC = hexc('f2f2f2')

def pres(m, t, col='d42a2a', leg=1.0, walk=0.0, mood='flat', s=1.0, ph=0.0, tidy=False, rib='f2d040', shades=False):
    """a badly wrapped present (~1.8 wide) that can grow legs; faces +z"""
    m = M(m, S(s)); Lg = 1.3 * leg; a = t * 12 + ph; bob = .18 * abs(math.sin(a)) * walk; o = []
    r = M(m, T(0, Lg + bob, 0), Rz(.08 * math.sin(a) * walk))
    if leg > .05:
        for q in (-1, 1):
            g = M(m, T(.5 * q, Lg + .1 + bob, 0), Rx(.8 * math.sin(a + (0 if q > 0 else math.pi)) * walk))
            o += [cyl(M(g, T(0, -Lg / 2, 0), S(.22, Lg, .22)), LEGC), box(M(g, T(0, -Lg - .02, .2), S(.42, .2, .7)), hexc('2a2a2e'), 0, .08)]
    c = hexc(col); o += [box(M(r, T(0, .9, 0), S(1.8, 1.8, 1.8)), c, 0, .08 if tidy else .2)]
    rb = hexc(rib)
    if tidy:
        o += [box(M(r, T(0, .9, 0), S(1.84, 1.84, .3)), rb, .1, .02), box(M(r, T(0, .9, 0), S(.3, 1.84, 1.84)), rb, .1, .02), box(M(r, T(0, 1.9, 0), S(.6, .25, .6)), rb, .1)]
    else:
        rng = random.Random(int(ph * 100) + len(col))
        for i in range(5):  # sellotape everywhere, torn flaps
            o.append(box(M(r, T(rng.uniform(-.7, .7), rng.uniform(.3, 1.6), .92), Rz(rng.uniform(-1.2, 1.2)), S(1.0, .18, .04)), (.92, .92, .86), .15, 0))
        o += [box(M(r, T(.55, 1.85, .3), Rz(.5), Rx(-.4), S(.8, .08, .7)), c, 0, .05), box(M(r, T(-.6, .2, .95), Rz(-.3), S(.6, .5, .06)), hexc('e8dcc8'), 0, .02)]
        o.append(box(M(r, T(-.2, 1.95, 0), Rz(.3), S(.5, .2, .5)), rb, .1))
    o += face(M(r, T(0, 1.0, .93)), .9, mood, t + ph)
    if shades: o += [box(M(r, T(q * .33, 1.18, 1.0), S(.5, .32, .06)), BLACK) for q in (-1, 1)] + [box(M(r, T(0, 1.24, 1.0), S(1.2, .08, .06)), BLACK)]
    return o
def herd(t, x0, z0, n, sp=1.0, seed=0, s=.8):
    rng = random.Random(seed); o = []
    for i in range(n):
        x = x0 + (t * 7 * sp + rng.uniform(-6, 6)) % 30 - 15; z = z0 + rng.uniform(-4, 3)
        o += pres(M(T(x, 0, z), Ry(math.pi / 2 - .55)), t, COLS[i % 6], 1, 1, 'grin' if i % 3 else 'happy', s * rng.uniform(.8, 1.15), ph=i * .7)
    return o
def tape(h): return [cyl(M(h, T(0, -.1, .45), Rx(math.pi / 2), S(.7, .3, .7)), (.92, .92, .86), .2), cyl(M(h, T(0, -.1, .45), Rx(math.pi / 2), S(.35, .32, .35)), hexc('8a6a4a'))]
def card(h): return [box(M(h, T(0, -.1, .5), Rx(-.3), S(1.2, .8, .05)), hexc('f6e8c8'), .1, .02), box(M(h, T(0, -.1, .53), Rx(-.3), S(.5, .3, .02)), hexc('2f8fd0'), .2, 0)]
def bar(h): return [box(M(h, T(0, .6, .4), Rx(-.2), S(.22, 2.6, .22)), hexc('c83030'), .05, .04), box(M(h, T(0, 1.9, .7), Rx(1.0), S(.22, .8, .22)), hexc('c83030'), .05, .04)]
def tidy_stack(x, z):
    return [i for k, (dx, dy, c) in enumerate(((0, 0, 'd42a2a'), (1.9, 0, '2e8b3a'), (.9, 1.85, '2f6fd0'))) for i in pres(M(T(x + dx, dy, z)), 0, c, 0, 0, 'flat', 1.0, tidy=True)]
def hospital(x, z, night=True):
    o = building(x, z, 22, 13, 10, hexc('e8e2d6'), night=night, seed=7, door=False)
    o += [box(M(T(x, 1.8, z + 5.05), S(4.0, 3.6, .1)), (.55, .75, .9) if not night else (1, .9, .7), .5 if night else .1, .02)]
    o += [box(M(T(x, 11.4, z + 5.1), S(1.0, 3.0, .2)), hexc('e02a2a'), .5, 0), box(M(T(x, 11.4, z + 5.1), S(3.0, 1.0, .2)), hexc('e02a2a'), .5, 0)]
    return o
def hosp(t, n=10):
    return ground(hexc('dfe6f0')) + hospital(0, -6) + [i for x in (-16, 16) for i in house(x, -10, 6.4, 7, 'a85a48', lit=True)] + (snow(t, (0, 0, 0), n, 18) if n else [])
def lenv(): return lounge_env(0)
def henv(): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.6, .58, .7), lights=[((0, 5, 9), (1.4, 1.2, 1.0), 18), ((-6, 8.5, 3), (1.1, .85, .5), 24)])

@functools.lru_cache(maxsize=4)
def photo_img():
    im = Image.new('RGBA', (520, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 510, 590), 12, fill=(250, 248, 242, 255), outline=(200, 194, 180, 255), width=4)
    d.rectangle((40, 40, 480, 470), fill=(150, 200, 235, 255)); d.rectangle((40, 360, 480, 470), fill=(120, 180, 110, 255))
    for cx, cy, r, sk, hc in ((180, 250, 70, (242, 195, 139), (138, 90, 43)), (330, 290, 52, (201, 139, 90), (42, 26, 16))):
        d.rectangle((cx - r, cy + r - 6, cx + r, 470), fill=(74, 143, 208) if cx < 250 else (47, 160, 160))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=sk); d.chord((cx - r, cy - r - 8, cx + r, cy + r * .4), 180, 360, fill=hc)
        d.ellipse((cx - 24, cy - 8, cx - 12, cy + 6), fill=(20, 20, 20)); d.ellipse((cx + 12, cy - 8, cx + 24, cy + 6), fill=(20, 20, 20))
        d.arc((cx - 26, cy + 4, cx + 26, cy + 40), 20, 160, fill=(90, 30, 30), width=6)
    d.text((260, 530), 'ME + MUM', font=ui.font(60), fill=(40, 40, 52), anchor='mm')
    return ui.drop_shadow(im.rotate(-5, expand=True, resample=Image.BICUBIC))

def s_hook(t, d, G):
    sg = t / d; lg = ease(min(1, max(0, sg - .2) / .25)); run = max(0, sg - .55) / .45
    items = street(t)
    items += character(M(T(-1.6, 0, 1.8), Ry(.35)), BEA, dict(DOWN, mouth='shock' if sg > .3 else 'flat', eyes='wide' if sg > .3 else L), t)
    items += pres(M(T(1.2 + 6 * run ** 1.5, 0, 1.6), Ry(-.4 if run <= 0 else math.pi / 2)), t, 'd42a2a', lg, 1 if run > 0 else 0, 'grin' if lg > .5 else 'flat', .9)
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 4.4, .1), env=day_env(), ov=[st('BAD WRAPPING', t, .1, size=86, y=300, rot=-3)] + ([st('= LEGS', t, d * .45, size=96, y=460, bg=(40, 120, 220))] if sg > .45 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = street(t)
    items += character(M(T(-1.8, 0, 1.8), Ry(.4)), DAD0, dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(1.1, .3), rprop=tape), t)
    items += pres(M(T(lerp(.6, 4.2, sg), 0, 1.6), Ry(math.pi / 2 - .55)), t, '2e8b3a', 1, 1, 'grin', .85)
    return dict(items=items, cam=fc(3.0, 1.6, sg, 40, 36, 4.6, .1), env=day_env(), ov=[tag('DAD', 300, size=100)] + ([st('MID SELLOTAPE', t, d * .5, size=84, y=470, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; b = sg > .55; items = street(t)
    items += character(M(T(0, 0, 1.8)), GRAN, dict(mouth='sad' if not b else 'smile', eyes='tired', larm=(.1, .05), rarm=(1.0, .2), rprop=card if b else None), t)
    ov = [tag('ON THE RUN SINCE 1998', 300, size=60)] + ([(ui.label_tag('WISH YOU WERE HERE - SPAIN', bg=(250, 246, 230), fg=(30, 90, 180), size=56), 540, 460, 1.0, pop(t, d * .55))] if b else [])
    return dict(items=items, cam=fc(1.4, 1.8, sg, 40, 35, 4.6, .1), env=day_env(), ov=ov, cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = street(t)
    items += character(M(T(-2.2, 0, 2.0), Ry(.4)), NAN0, dict(DOWN, mouth='smile', eyes='happy'), t) + tidy_stack(.2, 1.4)
    items += character(M(T(3.8, 0, 1.4), Ry(-.4)), DAD0, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.0, .3), rprop=bar), t) if sg > .4 else []
    return dict(items=items, cam=fc(3.4, 1.6, sg, 40, 36, 4.8, .1), env=day_env(), ov=[tag('NAN: TOO TIGHT', 300, size=90)] + ([st('NEEDS A CROWBAR', t, d * .4, size=80, y=470, bg=(120, 120, 130))] if sg > .4 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t)
    items += character(M(T(-1.2, 0, 1.8), Ry(.3)), BEA, dict(DOWN, mouth='flat', eyes=L), t)
    items += pres(M(T(1.4, 0, 1.6), Ry(-.3)), t, '9b59d0', .5 + .5 * abs(math.sin(t * 3)), 0, 'shock', .8, ph=2)
    return dict(items=items, cam=fc(2.2, 1.7, sg, 40, 35, 4.0, .1), env=day_env(), ov=[tag('BEA, 10', 300, size=100)] + ([st('WORST WRAPPER IN TOWN', t, d * .5, size=70, y=470)] if sg > .5 else []), cap_y=1600)
def s_never(t, d, G):
    sg = t / d; items = lounge(t)
    items += character(M(T(-2.4, 0, 2.6), Ry(.4)), NURSE, dict(DOWN, mouth='smile', eyes='happy'), t)
    items += character(M(T(.4, 0, 3.0), Ry(-.2)), BEA, dict(DOWN, mouth='sad', eyes='tired'), t)
    for i in range(3): items += pres(M(T(lerp(2.0, 9.0, (sg * 1.4 + i * .3) % 1), 0, 1.0 + i), Ry(math.pi / 2 - .55)), t, COLS[i + 2], 1, 1, 'grin', .7, ph=i)
    return dict(items=items, cam=fc(3.0, 2.6, sg, 40, 36, 4.8, .1), env=lenv(), ov=[tag('PRESENTS FOR MUM', 300, size=80)] + ([st('ZERO', t, d * .5, size=110, y=470, bg=(90, 90, 100))] if sg > .5 else []), cap_y=1600)
def s_made(t, d, G):
    sg = t / d; items = lounge(t) + [box(M(T(0, 1.3, 3.6), S(5, .3, 3)), hexc('8a5a3a'), 0, .05)] + [box(M(T(q * 2.1, .6, 3.6), S(.3, 1.2, .3)), hexc('6a4a2a')) for q in (-1, 1)]
    items += character(M(T(0, 0, 1.4)), BEA, dict(mouth='flat', eyes=L, larm=(1.0, .1), rarm=(1.0, .1), hpitch=.3), t)
    items += pres(M(T(0, 1.45, 3.7)), t, '2fa0a0', 0, 0, 'flat', .7, ph=5)
    clk = ['1 HOUR', '2 HOURS', '3 HOURS'][min(2, int(sg * 3))]
    return dict(items=items, cam=cam((0, 6.8, 12.5), (0, 2.6, 2.6), 40), env=lenv(), ov=[tag('SOMETHING SPECIAL', 300, size=68)] + ([st(clk, t, d * .3, size=100, y=470, bg=(40, 120, 220))] if sg > .3 else []), cap_y=1600)
def s_legs(t, d, G):
    sg = t / d; lg = ease(min(1, max(0, sg - .3) / .2))
    items = lounge(t) + [box(M(T(0, 1.3, 3.6), S(5, .3, 3)), hexc('8a5a3a'), 0, .05)] + [box(M(T(q * 2.1, .6, 3.6), S(.3, 1.2, .3)), hexc('6a4a2a')) for q in (-1, 1)]
    items += pres(M(T(0, 1.45, 3.7)), t, '2fa0a0', lg, 0, 'grin' if lg > .5 else 'flat', .8, ph=5)
    return dict(items=items, cam=cam((0, 4.0, 9.6), (0, 2.8, 3.7), 34), env=lenv(), ov=[st('4 SECONDS', t, d * .3, size=110, y=330)] if sg > .3 else [], cap_y=1600, shake=.05 if .3 < sg < .45 else 0)
def s_run(t, d, G):
    sg = t / d; x = lerp(-6, 6, sg); items = street(t, night=True, n=14) + church(14, 0, -9)
    items += pres(M(T(x + .6, 0, 2.4), Ry(math.pi / 2 - .55)), t, '2fa0a0', 1, 1, 'grin', .9, ph=5)
    if sg > .55: items += herd(t, x - 4, -2.0, int(lerp(3, 10, (sg - .55) / .45)), seed=1)
    return dict(items=items, cam=cam((x, 4.4, 17), (x, 2.0, 1.4), 40), env=nt(), ov=[st('HIGH STREET', t, .05, size=80, y=300)] + ([st('EVERY BAD PRESENT', t, d * .55, size=74, y=440, bg=(40, 150, 80))] if sg > .55 else []), cap_y=1600)
def s_join(t, d, G):
    sg = t / d; items = street(t, night=True, n=14) + herd(t, 0, 4.5, 10, seed=2, s=.6)
    k = min(2, int(sg * 3)); lab = ["DAD'S", "GRANDAD'S", "SANTA'S"][k]
    big = pres(M(T(lerp(-3.5, 3.5, (sg * 3) % 1), 0, -1.5), Ry(math.pi / 2 - .55)), t, ('2e8b3a', '6b4a33', 'd42a2a')[k], 1, 1, 'grin', 1.7, rib='f2d040')
    if k == 2: big += [box(M(T(lerp(-3.5, 3.5, (sg * 3) % 1), 4.4, -1.5), S(.5, .5, .5)), WHITE, .2)]
    return dict(items=items + big, cam=cam((0, 5.5, 21), (0, 2.6, 1.0), 42), env=nt(), ov=[st(lab, t, k * d / 3, size=100, y=300, bg=(220, 40, 40) if k == 2 else (40, 120, 220))] + ([tag("AND HE'S A PROFESSIONAL", 460, size=56, dark=True)] if k == 2 else []), cap_y=1600)
def s_chase(t, d, G):
    sg = t / d; b = sg > .55
    if not b:
        x = lerp(-6, 4, sg / .55); items = street(t, night=True, n=14) + herd(t, x + 4, -2.5, 8, seed=3)
        items += character(M(T(x - .5, 0, 2.6), Ry(math.pi / 2 - .55)), BEA, dict(mouth='open', eyes='wide', walk=1, larm=(1.4, .3), rarm=(1.4, .3)), t)
        return dict(items=items, cam=cam((x, 4.4, 17), (x, 2.0, 1.4), 40), env=henv(), ov=[st('ALL NIGHT', t, .05, size=90, y=300)], cap_y=1600)
    items = hosp(t) + herd(t, 0, 6, 8, seed=4, s=.8)
    return dict(items=items, cam=cam((0, 6.5, lerp(34, 30, (sg - .55) / .45)), (0, 6.0, -6), 42), env=henv(), ov=[st('THE HOSPITAL', t, d * .55, size=96, y=300, bg=(220, 40, 40))], cap_y=1600)
def s_mum(t, d, G):
    sg = t / d; items = hosp(t, 6) + character(M(T(0, 0, .4)), NURSE, dict(DOWN, mouth='sad', eyes='tired', hpitch=.15), t)
    return dict(items=items, cam=fc(1.6, .4, sg, 40, 34, 4.8, .08), env=henv(), ov=[tag('MUM. NIGHT SHIFT.', 300, size=90, dark=True)] + ([st('ON HER OWN', t, d * .6, size=90, y=470, bg=(90, 90, 100))] if sg > .6 else []), cap_y=1600, vig=.35)
def s_knock(t, d, G):
    sg = t / d; b = sg > .4; c = sg > .75
    items = hosp(t, 6) + character(M(T(-1.4, 0, .6), Ry(.4)), NURSE, dict(DOWN, mouth='sad' if c else ('shock' if b else 'flat'), eyes='closed' if c else 'wide', larm=(.1, .05), rarm=(1.0, .3) if b else (.1, .05)), t)
    items += pres(M(T(1.2, 0, 1.0), Ry(-.4)), t, '2fa0a0', 1, 0, 'happy', .85, ph=5)
    ov = [tag('KNOCK KNOCK', 300, size=96, dark=True)] + ([(photo_img(), 540, 560, 1.0, .9 * pop(t, d * .4))] if b else [])
    return dict(items=items, cam=fc(2.2, .8, sg, 40, 35, 4.6, .08), env=henv(), ov=ov, cap_y=1600)
def s_ward(t, d, G):
    sg = t / d; items = hosp(t) + character(M(T(0, 0, .6)), NURSE, dict(mouth='grin', eyes='happy', larm=(2.0, .6), rarm=(2.0, .6)), t)
    rng = random.Random(9)
    for i in range(int(lerp(6, 34, sg))):
        x = rng.uniform(-11, 11); z = rng.uniform(2.5, 9)
        if abs(x) < 2 and z < 4: continue
        items += pres(M(T(x, 0, z), Ry(math.atan2(-x, -z + .6))), t, COLS[i % 6], 1, .3, 'happy', .75, ph=i)
    return dict(items=items, cam=cam((0, 9, 26), (0, 3.0, 2), 42), env=henv(), ov=[st('400 PRESENTS', t, .1, size=100, y=300)] + ([tag('THE WHOLE WARD', 460, size=80, dark=True)] if sg > .5 else []), cap_y=1600)
def s_need(t, d, G):
    sg = t / d; items = hosp(t, 6)
    items += character(M(T(-1.0, 0, .8), Ry(.5)), NURSE, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.2, .9)), t)
    items += character(M(T(.8, 0, 1.0), Ry(-.5)), BEA, dict(mouth='smile', eyes='happy', larm=(1.2, .9), rarm=(.1, .05)), t)
    items += pres(M(T(2.8, 0, 1.6), Ry(-.4)), t, '2fa0a0', 1, 0, 'happy', .75, ph=5)
    return dict(items=items, cam=fc(2.6, 1.0, sg, 40, 35, 4.6, .08), env=henv(), ov=[st("IT RUNS TO WHO", t, .1, size=80, y=300, bg=(40, 150, 80))] + ([st('NEEDS IT MOST', t, d * .45, size=86, y=440, bg=(40, 150, 80))] if sg > .45 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    items = ground(hexc('f0d890')) + [box(M(T(0, -.5, -30), S(200, 1, 40)), hexc('3a8fd0'), .1, 0)] + [box(M(T(1.6, .6, 1.0), S(3.2, .3, 1.6)), hexc('e84a3a'), 0, .05)]
    items += pres(M(T(1.4, .5, 1.0), Ry(-.3)), t, '6b4a33', .4, 0, 'happy', .85, shades=True)
    items += [cyl(M(T(-2.6, 3, -.4), S(.2, 6, .2)), WHITE)] + [box(M(T(-2.6, 6.2, -.4), Ry(i * 1.05), Rz(.3), S(4.0, .15, .8)), hexc(('e84a3a', 'f2f2f2')[i % 2]), 0, .03) for i in range(6)]
    e = env(DAY, sun_col=(1.2, 1.05, .9), shadow_center=(0, 2, 0), shadow_size=20)
    return dict(items=items, cam=fc(2.4, 1.0, sg, 40, 35, 4.0, .1), env=e, ov=[tag("GRANDAD'S: STILL IN SPAIN", 300, size=54)] + ([tag('WHERE WOULD YOURS RUN?', 440, size=58, dark=True)] if sg > .5 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you wrap a present badly, [flat] it grows legs and runs away.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.45, 'pop', .7), (.6, 'boom', .6))),
    dict(say="[n] Dad's presents leave [flat] before he's finished the sellotape.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'whoosh', .5))),
    dict(say="[n] Grandad's present for Nan has been on the run since nineteen ninety eight. [flat] It sends postcards.", fn=s_gran, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.55, 'ding', .5))),
    dict(say="[n] Nan wraps hers so tight, [flat] you need a crowbar.", fn=s_nan, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.45, 'thud', .5))),
    dict(say="[up] Me? I'm Bea. I'm ten. [flat] I'm the worst wrapper in town.", fn=s_me, music=.9, pad=.4, sfx=P((.02, 'pop', .4), (.5, 'thud', .5))),
    dict(say="[n] Every present I've ever wrapped has run off. [flat] Mum's never had one from me. Not once.", fn=s_never, music=.9, pad=.35, sfx=P((.02, 'whoosh', .4), (.5, 'sad_trombone', .4))),
    dict(say="[drama] So this year, I made Mum something special. [n] And I wrapped it for three hours.", fn=s_made, music=.7, pad=.3, sfx=P((.3, 'ding', .4), (.63, 'ding', .4), (.9, 'ding', .4))),
    dict(say="[flat] It grew legs in four seconds.", fn=s_legs, music=.6, pad=.4, sfx=P((.3, 'pop', .8), (.36, 'boom', .6))),
    dict(say="[fast] Out the door, down the high street, past the church. [up] And every bad present in town joins in.", fn=s_run, music=1.1, pad=.3, sfx=P((.02, 'whoosh', .5), (.55, 'cheer', .4))),
    dict(say="[n] Dad's. Grandad's. [flat] Even Santa's. And he's a professional.", fn=s_join, music=1.1, pad=.35, sfx=P((.02, 'pop', .5), (.34, 'pop', .5), (.67, 'boom', .5))),
    dict(say="[n] I chase it all night, all the way across town, [drama] to the hospital.", fn=s_chase, music=.9, pad=.35, sfx=P((.02, 'whoosh', .5), (.55, 'riser', .4))),
    dict(say="[n] Where Mum's working the night shift. On Christmas Eve. [sad] On her own.", fn=s_mum, music=.5, pad=.4, sfx=P((.6, 'thud', .3),)),
    dict(say="[n] It knocks on the door. Mum opens it. It's a photo of us. [sad] She cries.", fn=s_knock, music=.5, pad=.4, sfx=P((.02, 'door', .5), (.4, 'ding', .5))),
    dict(say="[up] Then the other presents knock. Four hundred of them. [n] The whole ward gets a present.", fn=s_ward, music=1.1, pad=.35, sfx=P((.02, 'door', .4), (.1, 'boom', .5), (.5, 'cheer', .5))),
    dict(say="[n] Turns out a bad wrap doesn't run away. [up] It runs to whoever needs it most.", fn=s_need, music=1.0, pad=.4, sfx=P((.02, 'riser', .3), (.45, 'ding', .5))),
    dict(say="[flat] Grandad's is still in Spain, though. [q] Where would yours run off to?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'scratch', .4), (.5, 'pop', .4))),
]
