"""Short 177 — 'In this town, your New Year's resolution comes true. Exactly how you say it.' Dad said he'd hit the gym (he punched it, he's banned); Nan said she'd be more outgoing (she went out, she's in Spain); Grandad said he'd get in shape (he's a square). Ada (10) has never made one: she's scared of the wording. New Year's Eve the mayor makes resolutions compulsory, midnight, in the town square. Mum: 'I'll go to bed earlier' (asleep, standing up); Mr Hale: 'I want to see more of my class' (he's ten feet tall); the mayor: 'I want this town to be bigger' (the town hall's in the clouds). Ten seconds left, everyone looks at Ada: 'I'll... say yes more.' Grandad: 'Ada, will you get me out of this shape?' Yes: round again. Nan rings from Spain: bring me home? Yes. The mayor: make it smaller? Yes. Then Mr Hale: 'Can we have a maths test?' ... 'Yes.' The whole class: noooo. 'What's your resolution? Word it carefully.' ~70s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk
from v17 import HALE
from v109 import MAYOR
from v132 import square, street, nt
from v129 import face
from v94 import house
from v142 import zz
from v145 import fc

OUTFILE = 'Short 177 - Resolutions Come True.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1770; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'ten feet': '10 feet', 'Ten seconds': '10 seconds'}
HIGHLIGHT = ['resolution', 'true.', 'exactly', 'gym.', 'banned.', 'outgoing.', 'spain.', 'shape.', 'square.', 'ada.', 'wording.', 'compulsory.', 'earlier.',
             'asleep.', 'class.', 'tall.', 'bigger.', 'clouds.', 'yes', 'yes.', 'more.', 'round', 'home', 'smaller', 'maths', 'test', 'carefully.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
NANS = dict(NAN0, hat=('cap', hexc('ffd23a')), glasses=hexc('111111'))
ADA = dict(skin=SKIN2, shirt=hexc('8a4fd0'), sleeve=hexc('8a4fd0'), stripe=WHITE, pants=hexc('2b2f3a'), hair=(hexc('1a1210'), 'bun'), scale=.8, seed=1771)
BIGHALE = dict(HALE, scale=2.1)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=20)
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def stretch(items, k, y0=0.0):
    """stretch a list of items upwards by k (town gets bigger)"""
    return [(it[0], M(T(0, y0, 0), S(1, k, 1), T(0, -y0, 0), it[1])) + tuple(it[2:]) for it in items]

# ---------- props ----------
def sq_gran(x, z, t, mood='flat', yaw=0.0):
    """Grandad, but a square"""
    m = M(T(x, 0, z), Ry(yaw)); g = GRANDAD
    o = [box(M(m, T(0, 2.2, 0), S(2.6, 2.6, 2.6)), g['shirt'], 0, .08), box(M(m, T(0, 3.55, 0), S(2.62, .25, 2.62)), g['hair'][0] if g.get('hair') else hexc('cccccc'), 0, .05)]
    o += face(M(m, T(0, 2.4, 1.32)), 1.1, mood, t)
    o += [box(M(m, T(q * .6, .45, 0), S(.4, .9, .45)), g['pants'], 0, .05) for q in (-1, 1)] + [box(M(m, T(q * .6, .08, .12), S(.5, .18, .7)), hexc('222222'), 0, .05) for q in (-1, 1)]
    o += [box(M(m, T(q * 1.55, 2.2 + .15 * math.sin(t * 6), 0), Rz(q * .4), S(.35, 1.2, .35)), g['sleeve'] if 'sleeve' in g else g['shirt'], 0, .05) for q in (-1, 1)]
    return o
def gym(x=0, z=-8):
    o = [box(M(T(x, 3, z), S(10, 6, 4)), hexc('8a8e98'), 0, .05), box(M(T(x, 5.2, z + 2.05), S(5, 1.4, .1)), hexc('d42a2a'), .4, .03), box(M(T(x, 1.6, z + 2.05), S(2.2, 3.2, .1)), hexc('3a3f4a'), 0, .03)]
    o += [box(M(T(x + q * 3.4, 3.2, z + 2.05), S(1.8, 1.4, .1)), hexc('9ad0f0'), .2, .02) for q in (-1, 1)]
    return o
def crack(x, y, z): return [box(M(T(x, y, z), Rz(a), S(.08, 1.4, .05)), hexc('222222')) for a in (-.6, .2, 1.1, 2.0)]
@functools.lru_cache(maxsize=4)
def postcard():
    W, H = 640, 420; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((10, 14, W, H), fill=(20, 20, 30, 110)); d.rectangle((0, 0, W - 10, H - 14), fill=(255, 250, 238, 255), outline=(60, 60, 60, 255), width=4)
    d.rectangle((20, 20, W - 30, 230), fill=(80, 170, 240)); d.rectangle((20, 180, W - 30, 230), fill=(240, 210, 140)); d.ellipse((440, 40, 540, 140), fill=(255, 210, 40))
    d.text(((W - 10) / 2, 280), 'WISH YOU WERE HERE', font=ui.font(46), fill=(212, 42, 42), anchor='mm'); d.text(((W - 10) / 2, 350), 'LOVE NAN. SPAIN.', font=ui.font(40), fill=(40, 40, 40), anchor='mm')
    return im
@functools.lru_cache(maxsize=4)
def phone(name):
    W, H = 520, 300; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 40, fill=(25, 28, 36, 240)); d.text((W / 2, 70), 'INCOMING CALL', font=ui.font(36), fill=(170, 170, 180), anchor='mm')
    d.text((W / 2, 150), name, font=ui.font(64), fill=(255, 255, 255), anchor='mm')
    d.ellipse((W / 2 - 50, 200, W / 2 + 50, 290), fill=(40, 190, 90)); return im
def sqr(t, lit=True, k=1.0):
    o = square(t, lit, stage=False)
    return stretch(o, k) if k != 1 else o
def crowd(t, n=8, mood='open', z=-1.0):
    o = []
    for i in range(n):
        x = -7 + i * 2.0; o += character(M(T(x, 0, z - 1.6 * (i % 2)), Ry(0)), folk(i + 10), P_(mouth=mood, eyes='wide' if mood == 'shock' else 'open'), t)
    return o
def scam(sg, h=6.4): return fc(3.6, 1.4, sg, 40, 36, h, .1)

# ---------- shots ----------
def s_midnight(t, d, G):
    sg = t / d; items = sqr(t) + character(M(T(0, 0, 2.2)), ADA, P_(mouth='shock' if sg > .5 else 'flat', eyes='wide'), t)
    for i, x in enumerate((-3.2, 3.2)): items += character(M(T(x, 0, .6), Ry(-x * .2)), folk(i + 30), P_(mouth='open', talk=1, eyes='happy', rarm=(1.8, .2) if x < 0 else (.1, .05), larm=(1.8, .2) if x > 0 else (.1, .05)), t)
    return dict(items=items, cam=fc(3.4, 1.4, sg, 40, 36, 5.8, .1), env=nt(), ov=[st('MIDNIGHT', t, .05, size=130, y=300, bg=GOLD)] + ([tag('EVERYONE ASKS ME THINGS', 450, size=64)] if sg > .5 else []), cap_y=1620, flash=.6 if sg < .06 else 0)
def s_dad2(t, d, G):
    sg = t / d; b = sg > .4
    items = ground(hexc('e8eef6')) + gym() + crack(.6, 3, -5.9) + character(M(T(1.4, 0, -3.6), Ry(-.4)), DAD0, P_(mouth='grin' if not b or sg < .7 else 'sad', eyes='happy' if sg < .7 else 'tired'), t)
    items += character(M(T(-1.6, 0, -3.2), Ry(.4)), ADA, P_(mouth='smile', eyes='happy', rarm=(1.6, .2)), t) + character(M(T(-3.6, 0, -4.4), Ry(.6)), folk(7, shirt=hexc('1a1a1a'), sleeve=hexc('1a1a1a')), P_(mouth='flat', eyes='open', larm=(1.2, -.7), rarm=(1.2, -.7)), t)
    ov = [tag('"CAN I GO BACK TO THE GYM?"', 300, size=58)] + ([st('YES', t, .4 * d, size=130, y=450, bg=GREEN)] if b and sg < .7 else []) + ([st('STILL BANNED', t, .7 * d, size=100, y=450, bg=RED)] if sg >= .7 else [])
    return dict(items=items, cam=fc(3.6, -3.4, sg, 40, 36, 6.2, .12), env=denv(), ov=ov, cap_y=1620)
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = sqr(t) + character(M(T(-1.4, 0, 1.4), Ry(.3)), folk(3), P_(mouth='open', talk=1, eyes='happy', rarm=(2.2, .3)), t) + character(M(T(1.6, 0, 1.2), Ry(-.3)), folk(5), P_(mouth='grin', eyes='happy', larm=(2.2, .3)), t)
    ov = [st('RESOLUTIONS COME TRUE', t, .05, size=80, y=300, bg=GOLD)] + ([st('EXACTLY AS YOU SAY IT', t, d * .5, size=74, y=440, bg=RED)] if b else [])
    return dict(items=items, cam=scam(sg), env=nt(), ov=ov, cap_y=1620, flash=.3 if abs(sg - .5) < .03 else 0)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45; hit = abs(math.sin(t * 9)) if not b else 0
    items = ground(hexc('e8eef6')) + gym() + crack(.6, 3, -5.9) + character(M(T(.4, 0, -4.4), Ry(math.pi - .9)), DAD0, P_(mouth='open', eyes='wide', rarm=(1.5 + .2 * hit, -.1), larm=(1.0, .2)), t)
    items += character(M(T(-3.0, 0, -3.4), Ry(.9)), folk(7, shirt=hexc('1a1a1a'), sleeve=hexc('1a1a1a')), P_(mouth='flat', eyes='open', larm=(1.2, -.7), rarm=(1.2, -.7)), t) if b else []
    return dict(items=items, cam=frame_cam([(-3.4, 0, -3.8), (1.4, 0, -4.4)], (.75, .12, 1), fov=lerp(42, 38, ease(sg)), margin=1.6, height=9.5), env=denv(), ov=[tag('DAD: "I\'LL HIT THE GYM"', 300, size=64)] + ([st('BANNED', t, d * .45, size=130, y=450, bg=RED)] if b else []), cap_y=1620, shake=.08 * hit)
def s_nan(t, d, G):
    sg = t / d; b = sg > .4
    items = lounge(t) + character(M(T(-1.2, 0, 1.6), Ry(.2)), DAD0, P_(mouth='flat', eyes='open', larm=(.9, .2), rarm=(.9, .2), hpitch=.3), t) + character(M(T(1.6, 0, 1.6), Ry(-.2)), MUM0, P_(mouth='flat', eyes='open', hpitch=.3), t)
    ov = [tag('NAN: "I\'LL BE MORE OUTGOING"', 300, size=56)] + ([(postcard(), 540, 560, 1.0, .9 * pop(t, d * .4))] if b else [])
    return dict(items=items, cam=fc(3.0, 1.6, sg, 40, 36, 6.0, .1), env=lenv(), ov=ov, cap_y=1620)
def s_gran(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t) + sq_gran(.2, 1.6, t, 'grin' if b else 'flat') + character(M(T(-2.6, 0, 2.0), Ry(.5)), ADA, P_(mouth='flat', eyes='open'), t)
    return dict(items=items, cam=fc(3.0, 1.8, sg, 40, 36, 6.0, .1), env=lenv(), ov=[tag('GRANDAD: "I\'LL GET IN SHAPE"', 300, size=56)] + ([st("HE'S A SQUARE", t, d * .45, size=100, y=450, bg=BLUE)] if b else []), cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t) + character(M(T(0, 0, 2.2)), ADA, P_(mouth='flat' if not b else 'sad', eyes='open', larm=(.8, .3), rarm=(.8, .3)), t)
    return dict(items=items, cam=fc(1.8, 2.2, sg, 40, 36, 4.6, .1), env=lenv(), ov=[tag('ADA, 10', 300, size=100)] + ([st('NEVER MADE ONE', t, d * .55, size=90, y=450, bg=GREY)] if b else []), cap_y=1620)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .45
    items = sqr(t) + character(M(T(0, 0, 1.6)), MAYOR, P_(mouth='open', talk=1, eyes='open', rarm=(2.0, .3)), t) + crowd(t, 8, 'shock' if b else 'flat', z=-2.0)
    return dict(items=items, cam=fc(3.4, .4, sg, 42, 38, 6.4, .14, m=1.25), env=nt(), ov=[tag("NEW YEAR'S EVE", 300, size=90, dark=True)] + ([st('COMPULSORY', t, d * .45, size=110, y=450, bg=RED)] if b else []), cap_y=1620)
def s_mum(t, d, G):
    sg = t / d; b = sg > .45
    items = sqr(t) + character(M(T(-.2, 0, 1.4), Ry(.1)), MUM0, P_(mouth='flat' if b else 'open', eyes='closed' if b else 'open', talk=0 if b else 1, hpitch=.35 if b else 0, lean=.06 if b else 0), t)
    items += character(M(T(2.6, 0, .8), Ry(-.5)), DAD0, P_(mouth='shock', eyes='wide'), t) if b else []
    ov = [tag('MUM: "BED EARLIER"', 300, size=80)] + ([st('ASLEEP. STANDING UP.', t, d * .45, size=80, y=450, bg=PURP)] + zz(t, 680, 760) if b else [])
    return dict(items=items, cam=fc(2.8, 1.2, sg, 40, 36, 6.0, .1), env=nt(), ov=ov, cap_y=1620)
def s_hale(t, d, G):
    sg = t / d; k = min(1, max(0, (sg - .3) / .3)); s = 1 + 1.1 * ease(k)
    items = sqr(t) + character(M(T(0, 0, -1.0), S(s)), HALE, P_(mouth='grin' if k > .5 else 'open', eyes='happy', larm=(1.2, .4), rarm=(1.2, .4)), t)
    for i, x in enumerate((-2.6, -1.2, 1.2, 2.6)): items += character(M(T(x, 0, 2.4), Ry(math.pi + .2 * (i - 1.5))), folk(i + 2, scale=.75), P_(mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=frame_cam([(-3.4, 0, 1), (3.4, 0, 1)], (0, .12, 1), fov=40, margin=1.25, height=15.5), env=nt(), ov=[tag('HALE: "SEE MORE OF MY CLASS"', 300, size=56)] + ([st('10 FEET TALL', t, d * .6, size=100, y=450, bg=GREEN)] if sg > .6 else []), cap_y=1620, shake=.06 if .3 < sg < .6 else 0)
def s_big(t, d, G):
    sg = t / d; k = 1 + 2.4 * ease(min(1, max(0, (sg - .25) / .5)))
    items = sqr(t, k=k) + character(M(T(0, 0, 3.0), Ry(.2)), MAYOR, P_(mouth='grin' if sg < .3 else 'shock', eyes='happy' if sg < .3 else 'wide', larm=(2.4, .4), rarm=(2.4, .4)), t)
    eye = (0, 3.0, 13); tg = (0, 3 + 8 * ease(min(1, sg * 1.2)), -10)
    return dict(items=items, cam=cam(eye, tg, 54), env=nt(), ov=[tag('MAYOR: "A BIGGER TOWN"', 300, size=64)] + ([st('IN THE CLOUDS', t, d * .6, size=100, y=450, bg=BLUE)] if sg > .6 else []), cap_y=1620, shake=.08 if .25 < sg < .75 else 0)
def s_ten(t, d, G):
    sg = t / d
    items = sqr(t) + character(M(T(0, 0, 3.0), Ry(math.pi * 0)), ADA, P_(mouth='shock', eyes='wide'), t)
    for i, (x, z) in enumerate(((-3.2, .6), (-1.6, -.4), (1.6, -.4), (3.2, .6))): items += character(M(T(x, 0, z), Ry(-x * .12)), folk(i + 20), P_(mouth='flat', eyes='open', hpitch=.25), t)
    return dict(items=items, cam=fc(3.6, 1.2, sg, 40, 36, 6.0, .1), env=nt(), ov=[st('10 SECONDS LEFT', t, .05, size=100, y=300, bg=RED), tag('EVERYONE LOOKS AT ADA', 450, size=64)], cap_y=1620, vig=.35)
def s_say(t, d, G):
    sg = t / d; b = sg > .55
    items = sqr(t) + character(M(T(0, 0, 2.2)), ADA, P_(mouth='open', talk=1, eyes='open', larm=(.8, .3), rarm=(.8, .3)) if not b else P_(mouth='smile', eyes='happy', larm=(1.6, .5), rarm=(1.6, .5)), t)
    return dict(items=items, cam=fc(1.6, 2.2, sg, 40, 34, 4.6, .1), env=nt(), ov=([st('"I\'LL SAY YES MORE"', t, d * .55, size=90, y=320, bg=GOLD)] if b else []), cap_y=1620, flash=.5 if abs(sg - .55) < .04 else 0)
def s_shape(t, d, G):
    sg = t / d; b = sg > .55
    items = sqr(t) + character(M(T(-2.2, 0, 1.6), Ry(.5)), ADA, P_(mouth='open' if sg > .4 else 'flat', talk=1 if .4 < sg < .55 else 0, eyes='open'), t)
    items += sq_gran(1.6, .8, t, 'sad', -.4) if not b else character(M(T(1.6, 0, .8), Ry(-.4)), GRAN, P_(mouth='grin', eyes='happy', larm=(2.2, .4), rarm=(2.2, .4)), t)
    ov = [tag('"GET ME OUT OF THIS SHAPE?"', 300, size=58)] + ([st('YES', t, .42 * d, size=130, y=450, bg=GREEN)] if sg > .42 else [])
    return dict(items=items, cam=fc(3.2, 1.2, sg, 40, 36, 6.0, .1), env=nt(), ov=ov, cap_y=1620, flash=.5 if abs(sg - .55) < .04 else 0)
def s_home(t, d, G):
    sg = t / d; b = sg > .55
    items = sqr(t) + character(M(T(-2.2, 0, 1.6), Ry(.5)), ADA, P_(mouth='smile', eyes='happy', rarm=(1.8, .2)), t)
    if b: items += character(M(T(1.6, 0, .8), Ry(-.4)), NANS, P_(mouth='grin', eyes='happy', larm=(2.2, .4), rarm=(2.2, .4)), t)
    ov = ([(phone('NAN (SPAIN)'), 540, 380, 1.0, .9 * pop(t, .02))] if not b else [st('YES', t, .55 * d, size=130, y=360, bg=GREEN)])
    return dict(items=items, cam=fc(3.2, 1.2, sg, 40, 36, 6.0, .1), env=nt(), ov=ov, cap_y=1620, flash=.5 if abs(sg - .55) < .04 else 0)
def s_small(t, d, G):
    sg = t / d; k = 3.4 - 2.4 * ease(min(1, max(0, (sg - .45) / .4)))
    items = sqr(t, k=k) + character(M(T(1.8, 0, .6), Ry(-.4)), MAYOR, P_(mouth='open' if sg < .45 else 'grin', talk=1 if sg < .45 else 0, eyes='happy', larm=(1.6, .3), rarm=(1.6, .3)), t) + character(M(T(-1.8, 0, 1.0), Ry(.4)), ADA, P_(mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=frame_cam([(-3.2, 0, .8), (3.2, 0, .8)], (0, .12, 1), fov=40, margin=1.2, height=6.5 + 10 * (k - 1) / 2.4), env=nt(), ov=[tag('"MAKE IT SMALLER?"', 300, size=80)] + ([st('YES', t, .45 * d, size=130, y=450, bg=GREEN)] if sg > .45 else []), cap_y=1620)
def s_test(t, d, G):
    sg = t / d
    items = sqr(t) + character(M(T(1.8, 0, .6), Ry(-.4)), HALE, P_(mouth='grin', eyes='happy', rarm=(1.6, .2)), t) + character(M(T(-1.8, 0, 1.6), Ry(.5)), ADA, P_(mouth='shock' if sg > .6 else 'flat', eyes='wide'), t)
    return dict(items=items, cam=fc(3.2, 1.0, sg, 40, 36, 6.0, .1), env=nt(), ov=[tag('"CAN WE HAVE A MATHS TEST?"', 300, size=58)], cap_y=1620, vig=.3 + .2 * sg)
def s_yes(t, d, G):
    sg = t / d; b = sg > .4
    items = sqr(t) + character(M(T(0, 0, 1.4)), ADA, P_(mouth='flat' if not b else 'sad', eyes='tired'), t)
    if b:
        for i, x in enumerate((-3.4, -1.8, 1.8, 3.4)): items += character(M(T(x, 0, -.8), Ry(-x * .1)), folk(i + 2, scale=.75), P_(mouth='shock', eyes='wide', larm=(1.4, 1.1), rarm=(1.4, 1.1)), t)
    ov = [st('...YES', t, .05, size=130, y=300, bg=GREY)] + ([st('NOOOOO', t, d * .4, size=130, y=460, bg=RED, rot=5)] if b else [])
    return dict(items=items, cam=fc(2.8, .6, sg, 40, 36, 5.0, .1), env=nt(), ov=ov, cap_y=1620, shake=.1 if b and sg < .6 else 0)
def s_end(t, d, G):
    sg = t / d; items = sqr(t) + character(M(T(0, 0, 2.2)), ADA, P_(mouth='smile', eyes='open', larm=(1.4, .6), rarm=(1.4, .6)), t)
    return dict(items=items, cam=fc(1.8, 2.2, sg, 40, 36, 4.8, .1), env=nt(), ov=[st("WHAT'S YOUR RESOLUTION?", t, .05, size=80, y=300, bg=PURP), st('WORD IT CAREFULLY', t, .4 * d, size=90, y=450, bg=RED)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, your New Year's resolution comes true. [drama] Exactly how you say it.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .45))),
    dict(say="[n] Dad said he'd hit the gym. [flat] He punched it. He's banned.", fn=s_dad, music=1.0, pad=.1, sfx=P((.1, 'thud', .5), (.25, 'thud', .5), (.45, 'buzz', .5))),
    dict(say="[n] Nan said she'd be more outgoing. [flat] She went out. She's in Spain.", fn=s_nan, music=1.0, pad=.1, sfx=P((.4, 'pop', .4),)),
    dict(say="[n] Grandad said he'd get in shape. [flat] He's a square.", fn=s_gran, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Me? I'm Ada. I'm ten. [flat] I've never made a resolution. Not once. I'm scared of the wording.", fn=s_me, music=1.0, pad=.15, sfx=P((.3, 'pop', .4),)),
    dict(say="[n] But on New Year's Eve, the mayor says resolutions are compulsory. [drama] Midnight. In the square.", fn=s_mayor, music=.8, pad=.1, sfx=P((.45, 'boom', .45),)),
    dict(say="[n] Mum says she'll go to bed earlier. [flat] She's asleep. Standing up.", fn=s_mum, music=1.0, pad=.1, sfx=P((.45, 'power_down', .4),)),
    dict(say="[n] Mr Hale wants to see more of his class. [flat] Now he's ten feet tall.", fn=s_hale, music=1.0, pad=.1, sfx=P((.3, 'riser', .4), (.6, 'boom', .4))),
    dict(say="[n] The mayor wants a bigger town. [drama] The town hall's in the clouds.", fn=s_big, music=1.1, pad=.1, sfx=P((.25, 'riser', .5), (.7, 'boom', .5))),
    dict(say="[n] Ten seconds left. [flat] Everyone looks at me.", fn=s_ten, music=.3, pad=.2, sfx=P((.05, 'notif', .3),)),
    dict(say="[n] So I say, [drama] I'll say yes more.", fn=s_say, music=.6, pad=.2, sfx=P((.55, 'boom', .5), (.6, 'cheer', .3))),
    dict(say="[drama] Bong. Midnight. [n] And everyone starts asking me things.", fn=s_midnight, music=1.1, pad=.1, sfx=P((.02, 'bong', .6), (.1, 'cheer', .4))),
    dict(say="[n] Grandad says, will you get me out of this shape? [up] Yes. He's round again.", fn=s_shape, music=1.0, pad=.1, sfx=P((.42, 'ding', .5), (.55, 'pop', .5))),
    dict(say="[n] Nan rings from Spain. Can you bring me home? [up] Yes.", fn=s_home, music=1.0, pad=.1, sfx=P((.02, 'notif', .4), (.55, 'pop', .5))),
    dict(say="[n] Dad says, can I go back to the gym? [up] Yes. [flat] They still won't let him in.", fn=s_dad2, music=1.0, pad=.1, sfx=P((.4, 'ding', .5), (.7, 'buzz', .4))),
    dict(say="[n] The mayor says, can you make it smaller? [up] Yes.", fn=s_small, music=1.0, pad=.1, sfx=P((.45, 'ding', .5), (.5, 'whoosh', .4))),
    dict(say="[n] Then Mr Hale says, [flat] can we have a maths test?", fn=s_test, music=.2, pad=.3, sfx=P((.7, 'scratch', .4),)),
    dict(say="[flat] Yes. [drama] The whole class goes, noooo.", fn=s_yes, music=.8, pad=.15, sfx=P((.4, 'sad_trombone', .5),)),
    dict(say="[q] What's your resolution? [n] Word it carefully.", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
