"""Short 98 — 'In this town, you have to watch an advert before you can do anything.' Fridge: advert. Dad needs a wee: thirty seconds, unskippable. Nan's been trying to press the little X since Thursday. Mum's always late; she says she gets a lot of adverts. Gus (10) has never had one, not one. Christmas Eve the big one drops: ten hours long, on every door in town, Santa's stuck over the chimney (skip in nine hours). Gus opens every door, four hundred of them. 'How?' He goes home to tell Mum: she's sat in the dark watching two adverts. One says Mum, the other one says Gus. You can't turn them off; somebody's got to watch them; she'd been watching his since he was born. Christmas Day he sits her down and watches hers. Nine hours, all car insurance. She opens the fridge first try. Nan gets the X: it opens another advert. ~70s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog
from v8 import chair
from v19 import pop, SITC
from v21 import GRANDAD
from lib4 import SANTA
from v64 import tag, st, folk, day_env, bub
from v68 import sleigh
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import house, fridge, lounge_

OUTFILE = 'Short 98 - Watch An Advert First.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 126; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 985; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Thirty seconds': '30 seconds', 'Ten hours': '10 hours', 'nine hours': '9 hours', 'Nine hours': '9 hours', 'Four hundred': '400', 'I\'m ten.': 'I\'m 10.'}
HIGHLIGHT = ['advert', 'advert.', 'adverts.', 'anything.', 'fridge?', 'wee.', 'unskippable.', 'x', 'thursday.', 'late.', 'gus.', 'one.', '10', 'hours', 'hours.', 'santa\'s', 'how?', 'doors.', 'dark.', 'two', 'mum.', 'mine,', 'hers.', 'insurance.', 'cried.', 'them.', 'born.']

GUS = dict(skin=SKIN, shirt=hexc('2fa8d8'), sleeve=hexc('2fa8d8'), pants=hexc('3a3f5a'), stripe=WHITE, hair=(hexc('8a5a2b'), 'curly'), scale=.8, seed=986)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
GD = GRANDAD | dict(glasses=None)
LOOKUP = dict(hpitch=-.28)

@functools.lru_cache(maxsize=256)
def ad_img(title, sub, col, skip, name=None, w=900, h=430, x=None):
    im = ui.rounded(w, h, 30, col + (255,), (255, 255, 255, 255), 8); dr = ImageDraw.Draw(im)
    dr.polygon([(w * .55, 8), (w - 8, 8), (w - 8, h - 100), (w * .75, h - 100)], fill=tuple(min(255, c + 28) for c in col) + (255,))
    dr.rounded_rectangle((26, 24, 136, 84), 12, fill=(255, 214, 40, 255)); dr.text((81, 54), 'AD', font=ui.font(42), fill=(20, 20, 20), anchor='mm')
    if name: dr.rounded_rectangle((152, 24, 152 + 44 * len(name) + 40, 84), 12, fill=(20, 20, 30, 255)); dr.text((172, 54), name, font=ui.font(44), fill=(255, 255, 255), anchor='lm')
    s = 104
    while dr.textlength(title, font=ui.font(s)) > w - 80: s -= 3
    dr.text((w / 2, 168), title, font=ui.font(s), fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(20, 20, 30))
    dr.text((w / 2, 262), sub, font=ui.font(46, 2), fill=(255, 255, 255), anchor='mm')
    dr.rectangle((8, h - 100, w - 9, h - 40), fill=(20, 20, 30, 255)); dr.rounded_rectangle((8, h - 80, w - 9, h - 9), 24, fill=(20, 20, 30, 255))
    dr.rounded_rectangle((40, h - 62, 430, h - 46), 8, fill=(110, 110, 120, 255)); dr.rounded_rectangle((40, h - 62, 120, h - 46), 8, fill=(255, 214, 40, 255))
    dr.text((w - 36, h - 54), skip, font=ui.font(42), fill=(255, 255, 255), anchor='rm')
    if x: dr.ellipse((x[0] - 17, x[1] - 17, x[0] + 17, x[1] + 17), fill=(240, 240, 240, 255)); dr.text(x, 'x', font=ui.font(28), fill=(30, 30, 30), anchor='mm')
    return ui.drop_shadow(im)
BEANS = ('BEANS. NOW WETTER.', 'the wettest beans in town', (200, 90, 20)); SOFA = ('SOFA SALE', 'ends never', (170, 30, 60)); CARI = ('CAR INSURANCE!', 'do you have a car? do you?', (30, 90, 200))
PASTE = ('DOG TOOTHPASTE', 'for dogs. or not.', (20, 140, 110)); BIG = ('THE BIG ONE', 'nobody knows what it is for', (120, 30, 170)); SOCK = ('ONE SOCK', 'second sock sold separately', (90, 60, 170))
def ad(t, a, skip, y=420, t0=0.0, s=1.0, x=540, **k): return (ad_img(*a, skip, **k), x, y, min(1, max(0, (t - t0) / .08)), s * pop(t, t0)) if t >= t0 else (ad_img(*a, skip, **k), x, y, 0, 1)
def cnt(t, n): return f'SKIP IN {max(1, n - int(t))}'
def glow(e, c=(.5, .6, 1.0)): return env(e, lights=[((0, 8, 5), c, 15)])

def door(x, z, col, w=3.4, h=6.6, op=0, knob=1):
    o = [box(M(T(x, h / 2, z - .15), S(w + .7, h + .7, .3)), WHITE, 0, .03), box(M(T(x, h / 2, z - .02), S(w, h, .1)), (1, .88, .6), .6 if op else 0, 0)]
    d = M(T(x - w / 2, 0, z + .08), Ry(-1.75 * op), T(w / 2, h / 2, 0))
    return o + [box(M(d, S(w, h, .25)), col, 0, .04), box(M(d, T(0, 1.4, .13), S(w * .65, 2.2, .06)), tuple(c * .85 for c in col)), box(M(d, T(0, -1.5, .13), S(w * .65, 2.2, .06)), tuple(c * .85 for c in col)), ball(M(d, T(w * .4 * knob, 0, .25), S(.4)), hexc('e8b93a'), .2)]
def front(t, col='a85a48', dcol='2f5fa0', op=0, z=-1.4):
    return ground(hexc('dfe6f0')) + [box(M(T(0, 8, z - .6), S(44, 24, .6)), hexc(col), 0, 0)] + door(0, z, hexc(dcol), op=op) + [box(M(T(s * 4.6, 4.8, z - .2), S(2.6, 3, .1)), (1, .88, .55), .7, 0) for s in (-1, 1)] + [box(M(T(s * 4.6, 4.8, z - .25), S(3.1, 3.5, .1)), WHITE) for s in (-1, 1)] + [box(M(T(0, .2, z + .9), S(5, .4, 1.6)), hexc('b8bcc8'), 0, .05)]

def s_hook(t, d, G):
    sg = t / d; b = sg > .56
    items = front(t) + snow(t, (0, 0, 3), 20, 9)
    items += character(M(T(0, 0, 1.6), Ry(.12)), folk(1), dict(mouth='flat', eyes='open' if not b else 'tired', rarm=(1.3, .2) if not b else (.2, .1), larm=(.2, .1), hpitch=-.15), t)
    items += character(M(T(-2.7, 0, 1.0), Ry(.25)), folk(4), dict(mouth='flat', eyes='tired', hpitch=-.2), t)
    c = frame_cam([(-2.8, 0, 1), (2.8, 0, 1)], (0, .06, 1), fov=38, margin=1.1, height=9.6)
    ov = [ad(t, CARI, cnt(t, 5), 400, .12)] + [st('WATCH THE AD FIRST', t, d * .6, bg=(20, 20, 30), size=100, y=1470)] * b
    return dict(items=items, cam=c, env=glow(day_env()), ov=ov, cap_y=1660)
def s_fridge(t, d, G):
    sg = t / d; b = sg > .55
    items = kitchen(t) + fridge(1.5, -.6)
    items += character(M(T(-1.5, 0, 1.0), Ry(.45 if not b else .1)), GD, dict(mouth='smile' if not b else 'flat', eyes='open' if not b else 'tired', rarm=(1.5, .1) if not b else (.2, .1), larm=(.2, .1), hpitch=-.2 if b else 0), t)
    c = frame_cam([(-2.8, 0, .5), (3.2, 0, .5)], (0, .06, 1), fov=38, margin=1.06, height=9.8)
    return dict(items=items, cam=c, env=glow(kenv()), ov=[ad(t, BEANS, cnt(t - d * .55, 5), 420, d * .55)] if b else [tag('GRANDAD WANTS CHEESE', 260)], cap_y=1640)
def s_wee(t, d, G):
    sg = t / d; b = sg > .42
    items = room(floor=hexc('c8d8e0'), wall=hexc('9ad0d8'), wall2=hexc('8ac0c8'), w=24, d=14, h=26) + ground(hexc('c8d8e0'), y=-.04) + door(1.6, -2, WHITE) + [box(M(T(1.6, 5.2, -1.7), S(1.6, .7, .08)), hexc('2f7de0'), .2, .03)]
    w = math.sin(t * 13)
    items += character(M(T(-.9, .12 * abs(w), 1.2), Ry(.2), Rz(.07 * w)), DAD0, dict(lleg=.25 * w, rleg=-.25 * w, mouth='sad' if b else 'flat', eyes='wide', sweat=True, larm=(.55, -.5), rarm=(.55, -.5), hpitch=-.15), t)
    c = frame_cam([(-3.0, 0, .6), (3.0, 0, .6)], (0, .06, 1), fov=38, margin=1.06, height=9.8)
    ov = [tag('THE LOO', 250)] if not b else [ad(t, SOFA, f'0:{30 - int(t - d * .42):02d} LEFT', 420, d * .42)]
    if sg > .72: ov.append(st('UNSKIPPABLE', t, d * .74, size=130, y=1460))
    return dict(items=items, cam=c, env=glow(kenv(), (.9, .4, .5)), ov=ov, cap_y=1660)
def s_x(t, d, G):
    sg = t / d; k = int(t * 2.4); r = random.Random(k + 3); xp = (r.randint(180, 860), r.randint(50, 300))
    items = lounge_(t)
    items += character(M(T(.9 * math.sin(k * 2.1), .35 * abs(math.sin(t * 7.5)), 1.6), Ry(.1)), NAN0, dict(mouth='open', eyes='wide', brows='angry', look=(math.sin(k * 2), 1), hpitch=-.3, rarm=(2.9 if math.sin(t * 15) > 0 else 2.4, .1), larm=(.5, .4)), t)
    c = frame_cam([(-2.2, 0, 1), (2.2, 0, 1)], (0, .05, 1), fov=38, margin=1.06, height=9.6)
    return dict(items=items, cam=c, env=glow(cosy(t), (.4, .9, .7)), ov=[ad(t, PASTE, 'DAY 3', 420, 0, x=540, name=None, **{}) if False else (ad_img(*PASTE, 'SINCE THURSDAY', x=xp), 540, 420)] + ([st('MISSED', t, d * .6, size=130, y=1450)] if sg > .6 else []), cap_y=1650)
def hall(t, dark=False):
    return room(floor=hexc('9a7048'), wall=hexc('d8c8e8'), wall2=hexc('c8b8d8'), w=24, d=14, h=26) + ground(hexc('9a7048'), y=-.04) + door(2.4, -2, hexc('c8323a')) + [box(M(T(-3.2, 5.2, -6.6), S(2.2, 2.2, .1)), WHITE, .1, .1), box(M(T(-3.2, 5.6, -6.5), S(.14, .8, .05)), BLACK), box(M(T(-2.95, 5.2, -6.5), Rz(1.2), S(.14, .6, .05)), BLACK)]
def s_mum(t, d, G):
    sg = t / d; b = sg > .42
    items = hall(t)
    items += character(M(T(-.6, 0, .8), Ry(.1)), MUM0, dict(mouth='flat', eyes='tired', hpitch=-.25, larm=(.2, .05), rarm=(.9, -.2), rprop=lambda h: [box(M(h, T(0, -.9, .1), S(.4, 1.1, 1.4)), hexc('d42a6a'), 0, .1)]), t)
    items += character(M(T(2.3, 0, 1.2), Ry(-.3)), GUS, dict(mouth='flat', eyes='open', hyaw=-.45 if b else 0, hpitch=-.1, larm=(.3, .1), rarm=(1.5, -.4) if not b else (.2, .1)), t)
    c = frame_cam([(-2.4, 0, .8), (3.0, 0, .8)], (0, .06, 1), fov=lerp(38, 35, sg), margin=1.06, height=9.6)
    ov = [tag('MUM, 40 MINUTES LATE', 250)] if not b else [ad(t, CARI, 'AD 1 OF 94', 420, d * .42)]
    return dict(items=items, cam=c, env=glow(kenv()), ov=ov, cap_y=1640)
def s_me(t, d, G):
    sg = t / d; b = sg > .5
    items = kitchen(t) + fridge(1.7, -1.0)
    if b: items += [box(M(T(.1, 3.1, 1.6), Ry(-.35), S(.3, 6, 2.6)), hexc('e8edf2'), 0, .08)] if False else []
    items += character(M(T(-1.0, 0, 1.8), Ry(.1)), GUS, dict(mouth='smile' if not b else 'flat', eyes='open', larm=(.2, .1) if not b else (.5, .9), rarm=(.2, .1) if not b else (.5, .9)), t)
    c = frame_cam([(-2.4, 0, 1), (2.6, 0, 1)], (0, .08, 1), fov=lerp(38, 35, ease(sg)), margin=1.06, height=6.4)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('GUS, 10', 240)] + ([st('ADVERTS: 0', t, d * .56, bg=(46, 139, 58), size=130, y=1440)] if b else []), cap_y=1640)

def night(): return env(nightenv(), sun_col=(.66, .62, .84), amb_sky=(.52, .5, .66), lights=[((0, 12, 6), (.7, .3, 1.0), 22)])
def s_big(t, d, G):
    sg = t / d; b = sg > .55; k = ease(sg / .3)
    items = ground(hexc('dfe6f0')) + [x for i, cx in enumerate((-12, -6, 0, 6, 12)) for x in house(cx, -7, 5.6, 6, ['8a6a5a', '7a8a9a', 'a85a48', '6a7a5a', '9a7a5a'][i])] + snow(t, (0, 0, 0), 24, 14)
    for i in range(5):
        x = (i - 2) * 1.75; items += character(M(T(x, 0, 1.4 - .9 * (i % 2)), Ry(-.1 * x)), [folk(3), GD, folk(6), DAD0, folk(1)][i], dict(mouth='shock', eyes='wide', hpitch=-.35, larm=(.3, .2), rarm=(.3, .2)), t)
    c = frame_cam([(-4.0, 0, 0), (4.0, 0, 0)], (0, .05, 1), fov=42, margin=1.04, height=14)
    ov = [(ad_img(*BIG, '10:00:00', w=1000, h=560), 540, lerp(-300, 470, k))] + ([st('10 HOURS', t, d * .6, bg=(120, 30, 170), size=150, y=1480)] if b else [])
    return dict(items=items, cam=c, env=night(), ov=ov, cap_y=1680, shake=.18 if .2 < sg < .4 else 0)
def s_stuck(t, d, G):
    sg = t / d; items = front(t, '7a8a9a', '2f8f5a') + snow(t, (0, 0, 3), 50, 9)
    for i, (x, z) in enumerate(((-2.8, .6), (-.9, 1.3), (1.1, 1.2), (2.9, .5))):
        j = .05 * math.sin(t * 40 + i)
        items += character(M(T(x + j, 0, z), Ry(-.1 * x)), dict([DAD0, folk(5), NAN0, folk(7)][i], hat=('beanie', hexc(['2f7de0', 'd42a2a', 'ffd84a', '3aa65a'][i]))), dict(mouth='sad', eyes='tired', larm=(1.1, -.5), rarm=(1.1, -.5), hpitch=-.15), t)
    c = frame_cam([(-3.4, 0, .8), (3.4, 0, .8)], (0, .06, 1), fov=40, margin=1.04, height=10.5)
    return dict(items=items, cam=c, env=glow(env(nightenv(), sun_col=(.68, .66, .8), amb_sky=(.54, .54, .66)), (.7, .3, 1.0)), ov=[(ad_img(*BIG, f'9:5{9 - int(t)}:{59 - int(t * 9) % 60:02d}'), 540, 410)] + ([st('DOOR: LOCKED', t, d * .5, size=120, y=1460)] if sg > .5 else []), cap_y=1660)
def s_santa(t, d, G):
    sg = t / d; b = sg > .5; yb = .25 * math.sin(t * 2.4)
    items = ground(hexc('dfe6f0'), y=-6) + [box(M(T(0, 0, -1), S(13, 3, 7)), WHITE, 0, .2), box(M(T(0, -3, -1), S(12, 4, 6.4)), hexc('a85a48')), box(M(T(0, 2.4, 0), S(2.8, 3.2, 2.6)), hexc('8a4436'), 0, .05), box(M(T(0, 4.1, 0), S(3.2, .5, 3.0)), WHITE, 0, .08)] + stars() + snow(t, (0, 0, 0), 30, 12)
    items += character(M(T(0, 4.4 + yb * .3, .1)), SANTA, dict(lleg=-1.5, rleg=-1.5, jump=-1.35, mouth='flat', eyes='open' if not b else 'tired', hpitch=-.2, larm=(1.0, -.45), rarm=(1.0, -.45)), t)
    items += [ball(M(T(-3.2, 2.6, .6), S(2.4, 2.6, 2.0)), hexc('8a5a34')), box(M(T(-3.2, 4.0, .6), S(.8, .5, .8)), hexc('6a4424'))]
    c = cam((0, 8.8, 21), (0, 8.0, 0), 42)
    return dict(items=items, cam=c, env=glow(env(nightenv(), sun_col=(.7, .68, .85), amb_sky=(.54, .54, .68)), (.7, .3, 1.0)), ov=[(ad_img(*BIG, 'SKIP IN 9 HOURS'), 540, 410)] + ([st('CHIMNEY: LOCKED', t, d * .56, size=110, y=1460)] if b else []), cap_y=1660)
def s_open(t, d, G):
    sg = t / d; n = min(4, int(sg * 5)); lt = sg * 5 - n; b = n == 4
    cs = [('a85a48', '2f5fa0'), ('7a8a9a', '2f8f5a'), ('9a7a5a', 'c8323a'), ('6a7a5a', 'e0a030'), ('a85a48', '7b4fd0')][n]
    items = front(t, *cs, op=ease(lt / .35) if not b else 1) + snow(t, (0, 0, 3), 24, 9)
    items += character(M(T(-1.5 if not b else 0, 0, 1.6), Ry(.5 if not b else 0)), GUS, dict(mouth='smile' if not b else 'flat', eyes='open', rarm=(1.5, .3) if not b else (.5, .9), larm=(.2, .1) if not b else (.5, .9)), t)
    for i, x in enumerate((1.7, 3.2) if not b else (-3.0, 3.0)): items += character(M(T(x, .3 * abs(math.sin(t * 9 + i)) if not b else 0, 1.1), Ry(-.12 * x)), folk(n * 2 + i), dict(mouth='grin' if not b else 'open', eyes='happy' if not b else 'wide', larm=(2.7, .3) if not b else (.3, .2), rarm=(2.7, .3) if not b else (.3, .2)), t)
    c = frame_cam([(-3.2, 0, .8), (3.4, 0, .8)], (0, .07, 1), fov=40, margin=1.04, height=8.4)
    ov = [(ui.label_tag(f'DOORS OPENED: {[1, 57, 213, 400, 400][n]}', bg=(20, 20, 30), fg=(90, 240, 120), size=58), 540, 250)]
    return dict(items=items, cam=c, env=env(nightenv(), sun_col=(.7, .66, .78), amb_sky=(.56, .54, .64), lights=[((0, 4, 2), (1, .8, .5), 14)]), ov=ov, cap_y=1600)
def s_how(t, d, G):
    sg = t / d; b = sg > .34
    items = front(t, 'a85a48', '7b4fd0', op=1) + snow(t, (0, 0, 3), 24, 9)
    for i, x in enumerate((-3.0, -1.1, 1.1, 3.0)): items += character(M(T(x, .9 if i in (1, 2) else 0, -.3 if i in (1, 2) else .6), Ry(-.12 * x)), [DAD0, folk(5), folk(2), NAN0][i], dict(mouth='open' if not b else 'flat', talk=0 if b else 1, eyes='wide', larm=(.6, .4) if not b else (.2, .1), rarm=(.6, .4) if not b else (.2, .1)), t)
    items += character(M(T(0, 0, 2.0)), GUS, dict(mouth='flat', eyes='open', larm=(.6, .9) if b else (.2, .1), rarm=(.6, .9) if b else (.2, .1), jump=.1 if b else 0), t)
    c = frame_cam([(-3.4, 0, .8), (3.4, 0, .8)], (0, .08, 1), fov=lerp(40, 36, ease(sg)), margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=env(nightenv(), sun_col=(.7, .66, .78), amb_sky=(.56, .54, .64), lights=[((0, 4, 2), (1, .8, .5), 14)]), ov=[bub(c, (0, 6.4, -.3), 'HOW?!', 'say', 120, t=t, t0=d * .1)] if not b and t > d * .1 else [], cap_y=1600)

def dk(): return env(kenv(), sun_col=(.32, .33, .44), amb_sky=(.36, .37, .5), amb_gnd=(.16, .16, .26), lights=[((-2.5, 6, 4), (.55, .65, 1.05), 14), ((2.5, 6, 4), (.55, .65, 1.05), 14)])
def mumsit(t, **k): return chair(0, .2, 0) + character(M(T(0, 0, .4)), MUM0, dict(dict(SITC, mouth='flat', eyes='tired', hpitch=-.2, larm=(.6, -.1), rarm=(.6, -.1)), **k), t)
def small(a, skip, name, x, y, s=.56): return (ad_img(*a, skip, name=name), x, y, 1.0, s)
def s_dark(t, d, G):
    sg = t / d; b = sg > .66
    items = kitchen(t) + mumsit(t, hyaw=.3 * (1 if int(t * 1.1) % 2 else -1))
    if not b: items += character(M(T(2.4, 0, 2.6), Ry(2.4)), GUS, dict(mouth='flat', larm=(.1, .05), rarm=(.1, .05)), t)
    c = frame_cam([(-2.6, 0, .6), (2.6, 0, .6)], (0, .06, 1), fov=lerp(42, 37, ease(sg)), margin=1.06, height=8.2)
    return dict(items=items, cam=c, env=dk(), ov=[(ad_img(*CARI, 'AD 61 OF 94'), 290, 470, .95, .56), (ad_img(*SOCK, 'AD 61 OF 94'), 790, 470, .95, .56)], cap_y=1580, vig=.5)
def s_names(t, d, G):
    sg = t / d; b = sg > .46
    items = kitchen(t) + mumsit(t)
    c = frame_cam([(-1.9, 0, .6), (1.9, 0, .6)], (0, .02, 1), fov=38, margin=1.06, height=12.6)
    ov = [(ad_img(*CARI, 'AD 62 OF 94', name='MUM'), 540, 330, 1.0, .9 if not b else .72)]
    if b: ov = [(ov[0][0], 540, 270, .75, .72), (ad_img(*SOCK, 'AD 62 OF 94', name='GUS'), 540, 700, 1.0, .95 * pop(t, d * .46))]
    return dict(items=items, cam=c, env=dk(), ov=ov, cap_y=1660, vig=.5)
def s_some(t, d, G):
    sg = t / d
    items = kitchen(t) + mumsit(t, hyaw=.5 if sg > .5 else 0, mouth='smile' if sg > .55 else 'flat') + character(M(T(2.3, 0, 1.5), Ry(-.35)), GUS, dict(mouth='sad', eyes='wide', brows='sad', tear=sg > .5, hyaw=-.35, larm=(.15, .05), rarm=(.15, .05)), t)
    c = frame_cam([(-1.6, 0, .6), (3.0, 0, .6)], (0, .07, 1), fov=lerp(38, 33, ease(sg)), margin=1.08, height=6.8)
    return dict(items=items, cam=c, env=dk(), ov=[(ad_img(*CARI, 'AD 63', name='MUM'), 300, 300, .85, .5), (ad_img(*SOCK, 'AD 63', name='GUS'), 780, 300, .85, .5)], cap_y=1540, vig=.5)
def s_montage(t, d, G):
    sg = t / d; n = 0 if sg < .2 else 1 if sg < .36 else 2 if sg < .56 else 3
    if n == 0:
        items = front(t, 'a85a48', '7b4fd0', op=1) + character(M(T(1.0, .4, 1.4), Ry(-.2)), dict(GUS, scale=.5), dict(walk=1, mouth='grin', eyes='happy'), t) + character(M(T(-1.6, 0, 1.4), Ry(.2)), MUM0, dict(mouth='smile', eyes='tired', hpitch=-.25, rarm=(1.0, .2)), t); e = day_env(); tg = 'AGE 3'; h = 8.8
    elif n == 1:
        items = room(floor=hexc('c8d8e0'), wall=hexc('9ad0d8'), wall2=hexc('8ac0c8'), w=24, d=14, h=26) + ground(hexc('c8d8e0'), y=-.04) + [box(M(T(1.2, 1.2, .6), S(4.6, 2.4, 2.6)), WHITE, 0, .3)] + [ball(M(T(-.4 + i * .5, 2.5 + .2 * math.sin(t * 5 + i), 1.1 - .5 * (i % 2)), S(1.0)), (.95, .98, 1), .2) for i in range(7)]
        items += character(M(T(1.3, 1.4, .2)), dict(GUS, scale=.5), dict(mouth='grin', eyes='happy', larm=(2.6, .3), rarm=(2.6, .3)), t) + character(M(T(-2.0, 0, .8), Ry(.3)), MUM0, dict(mouth='smile', eyes='tired', hpitch=-.2, rarm=(1.2, -.1)), t); e = kenv(); tg = 'AGE 5'; h = 8.8
    elif n == 2:
        items = kitchen(t) + dining_table(.6, 1.2, 4.6, 2.6) + [cyl(M(T(.6, 3.7, 1.3), S(1.8, 1.1, 1.8)), hexc('ff8ab0')), cyl(M(T(.6, 4.3, 1.3), S(1.85, .2, 1.85)), WHITE)] + [x for i in range(3) for x in (cyl(M(T(.1 + i * .5, 4.7, 1.3), S(.12, .7, .12)), hexc('4ab8ff')), ball(M(T(.1 + i * .5, 5.15, 1.3), S(.2, .32, .2)), (1, .8, .2), 1))]
        items += character(M(T(1.0, 1.3, -.9)), dict(GUS, scale=.66), dict(mouth='grin', eyes='happy', larm=(2.6, .3), rarm=(2.6, .3)), t) + character(M(T(-2.2, 0, .2), Ry(.3)), MUM0, dict(mouth='smile', eyes='tired', hpitch=-.2, larm=(1.4, -.2), rarm=(1.4, -.2)), t); e = kenv(); tg = 'AGE 7'; h = 9.2
    else:
        items = kitchen(t) + mumsit(t, hpitch=-.2, mouth='smile', larm=(1.1, -.5), rarm=(1.1, -.5), hroll=.06 * math.sin(t * 2)) + [box(M(T(0, 3.25, 1.5), Rz(.12), S(1.9, .95, .9)), hexc('8ad0ff'), 0, .2), ball(M(T(.95, 3.55, 1.55), S(.95)), SKIN), box(M(T(.85, 3.6, 2.02), S(.1, .05, .03)), BLACK), box(M(T(1.15, 3.6, 2.02), S(.1, .05, .03)), BLACK)]; e = dk(); tg = '3 AM, AGE 0'; h = 9.0
    c = frame_cam([(-2.7, 0, .6), (2.7, 0, .6)] if n < 3 else [(-1.7, 0, .6), (1.7, 0, .6)], (0, .07, 1), fov=38, margin=1.06, height=h)
    return dict(items=items, cam=c, env=e, ov=[(ad_img(*SOCK, 'SKIP IN 5', name='GUS'), 540, 350, .95, .72), tag(tg, 1440)], cap_y=1620, flash=.3 * max(0, 1 - (t - d * (0, .2, .36, .56)[n]) * 8), vig=.45)
def s_watch(t, d, G):
    sg = t / d; b = sg > .52; ti = int(sg * 9)
    items = lounge_(t) + couch(0, -.6, hexc('3f6fb5')); sit = dict(lleg=-1.5, rleg=-1.5, jump=-1.7)
    items += character(M(T(1.5, 2.0, 0), Ry(-.1)), dict(MUM0, hat=('santa', hexc('d42a2a'))), dict(sit, mouth='smile', eyes='closed' if b else 'happy', hroll=.2 if b else 0, larm=(1.0, -.4), rarm=(1.0, -.4), rprop=None if b else lambda h: [cyl(M(h, T(-.3, -.1, .5), Rx(math.pi / 2), S(.7, .8, .7)), hexc('ffd84a'))]), t)
    items += character(M(T(-1.5, 2.0, .1), Ry(.05)), dict(GUS, hat=('santa', hexc('d42a2a'))), dict(sit, jump=-1.5, mouth='flat', eyes='open' if not b else 'tired', hpitch=-.2, larm=(.7, .1), rarm=(.7, .1)), t)
    if b: items += [box(M(T(1.5, 3.3, 1.4), S(3.0, 1.9, .5)), hexc('c8323a'), 0, .2)]
    c = frame_cam([(-3.0, 0, .6), (3.0, 0, .6)], (0, .06, 1), fov=38, margin=1.05, height=9.8)
    ov = [(ad_img(*CARI, f'AD {1 + int(sg * 93)} OF 94', name='MUM'), 540, 400, 1.0, .95)]
    if sg > .6: ov.append(st('9 HOURS', t, d * .62, bg=(30, 90, 200), size=150, y=1460))
    else: ov.append(tag('CHRISTMAS DAY', 1450))
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1650)
def s_first(t, d, G):
    sg = t / d; k = ease((sg - .12) / .18); b = sg > .7
    f = M(T(.3, 0, -1.0)); op = -1.9 * k
    items = kitchen(t) + [box(M(f, T(.7, 3.1, -1.2), S(4.2, 6.2, .5)), hexc('e8edf2')), box(M(f, T(-1.3, 3.1, 0), S(.25, 6.2, 2.6)), hexc('e8edf2')), box(M(f, T(2.7, 3.1, 0), S(.25, 6.2, 2.6)), hexc('e8edf2')), box(M(f, T(.7, 6.1, 0), S(4.2, .25, 2.6)), hexc('e8edf2')), box(M(f, T(.7, 3.1, -.9), S(3.8, 5.8, .1)), (1, .97, .8), .9 * k, 0)] + [box(M(f, T(.7, y, -.1), S(3.8, .12, 1.8)), hexc('b8d8e8')) for y in (1.8, 3.4, 4.8)]
    for i in range(9): items.append(box(M(f, T(-.6 + (i % 3) * 1.2, 2.2 + (i // 3) * 1.55, 0), S(.8, .8, .8)), hexc(['ffd84a', 'd42a2a', '3aa65a', 'ff8a1a', '8ad0ff', 'ff5aa5', 'e8c08a', '7b4fd0', '3fae5a'][i]), .1, .1))
    items += [box(M(f, T(2.8, 3.1, 1.3), Ry(-op), T(-2.1, 0, 0), S(4.2, 6.2, .3)), hexc('e8edf2'), 0, .1)]
    items += character(M(T(-2.0, 0, 1.7), Ry(.25)), MUM0, dict(mouth='shock' if .2 < sg < .5 else 'smile', eyes='wide' if sg < .6 else 'happy', tear=b, larm=(1.2, -.5) if b else (.3, .1), rarm=(1.2, -.5) if b else (.7, .1)), t)
    items += character(M(T(1.5, 0, 2.4), Ry(-.2)), GUS, dict(mouth='grin', eyes='happy', larm=(2.6, .3) if not b else (1.5, .5), rarm=(2.6, .3) if not b else (.2, .1), hyaw=-.3), t)
    c = frame_cam([(-3.0, 0, 1), (2.9, 0, 1)], (0, .08, 1), fov=38, margin=1.05, height=7.6)
    return dict(items=items, cam=c, env=env(kenv(), lights=[((1, 4, 2), (1, .95, .7), 10)] if k > .5 else []), ov=[st('NO ADVERT', t, d * .32, bg=(46, 139, 58), size=130, y=1450)] if sg > .32 else [], cap_y=1650)
def s_end(t, d, G):
    sg = t / d; b = sg > .52
    items = lounge_(t)
    items += character(M(T(0, .5 * abs(math.sin(t * 8)) if not b else 0, 1.6)), dict(NAN0, hat=('santa', hexc('d42a2a'))), dict(mouth='grin' if not b else 'flat', eyes='happy' if not b else 'wide', larm=(2.7, .3) if not b else (.1, .1), rarm=(2.7, .3) if not b else (2.4, 0), hpitch=-.2 if b else 0), t)
    items += character(M(T(2.4, 0, 1.0), Ry(-.2)), GUS, dict(mouth='grin' if not b else 'flat', eyes='open' if not b else 'tired', larm=(.2, .1), rarm=(.2, .1)), t) + dog(M(T(-2.4, 0, 1.2), Ry(.3)), t)
    c = frame_cam([(-2.9, 0, 1), (2.9, 0, 1)], (0, .05, 1), fov=38, margin=1.06, height=9.8)
    ov = [st('SHE GOT THE X', t, .2, bg=(46, 139, 58), size=120, y=360)] if not b else [ad(t, ('TINY X PRACTICE', 'get better at pressing it', (230, 100, 20)), 'SKIP IN 5', 420, d * .52)]
    if b:
        for i, (a, x, y) in enumerate(((SOFA, 260, 760), (BEANS, 830, 700))): ov.append(ad(t, a, 'SKIP IN 5', y, d * (.68 + i * .1), .42, x))
        ov.append(tag('WHAT AD ARE YOU STUCK ON?', 1800, dark=True, size=50))
    return dict(items=items, cam=c, env=glow(cosy(t)), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, you have to watch an advert, [flat] before you can do anything.", fn=s_hook, music=.8, sfx=lambda d, v: [(.12, 'notif', .6), (d * .6, 'boom', .4)]),
    dict(say="[n] Want to open the fridge? [flat] Advert.", fn=s_fridge, music=.9, sfx=lambda d, v: [(d * .55, 'notif', .6)]),
    dict(say="[n] Dad needs a wee. [flat] Thirty seconds. Unskippable.", fn=s_wee, music=.9, pad=.45, sfx=lambda d, v: [(d * .42, 'notif', .6), (d * .74, 'buzz', .6)]),
    dict(say="[n] Nan's been trying to press the little X, [flat] since Thursday.", fn=s_x, music=.9, sfx=lambda d, v: [(i * .42, 'pop', .35) for i in range(1, 7)] + [(d * .6, 'buzz', .4)]),
    dict(say="[n] And Mum's always late. [flat] She says she gets a lot of adverts.", fn=s_mum, music=.6, sfx=lambda d, v: [(d * .42, 'notif', .5)]),
    dict(say="[n] Me? I'm Gus. I'm ten. [flat] And I've never had one. Not one.", fn=s_me, music=.7, sfx=lambda d, v: [(d * .56, 'ding', .6)]),
    dict(say="[drama] Then on Christmas Eve, the big one drops. [flat] Ten hours long.", fn=s_big, music=.5, pad=.4, sfx=lambda d, v: [(.1, 'riser', .5), (d * .22, 'boom', .9), (d * .6, 'bong', .5)]),
    dict(say="[fast] It's on every door in town. Nobody can get in.", fn=s_stuck, music=.9, sfx=lambda d, v: [(.1, 'notif', .4), (d * .5, 'buzz', .6)]),
    dict(say="[n] Santa's stuck on our chimney. [flat] Skip in nine hours.", fn=s_santa, music=.8, sfx=lambda d, v: [(.1, 'ding', .4), (d * .56, 'buzz', .5)]),
    dict(say="[up] So I open the doors. [n] All of them. [hype] Four hundred doors!", fn=s_open, music=1.1, pad=.4, sfx=lambda d, v: [(d * .2 * i + .05, 'door', .6) for i in range(4)] + [(d * .62, 'cheer', .7)]),
    dict(say="[hype] Everyone says, how? [flat] I don't know. I've just never had an advert.", fn=s_how, music=.4, sfx=lambda d, v: [(d * .1, 'pop', .6)]),
    dict(say="[n] So I run home to tell Mum. [drama] She's sat in the dark. [n] Watching two adverts.", fn=s_dark, music=.1, pad=.5, sfx=lambda d, v: [(.05, 'door', .5), (d * .35, 'power_down', .3)]),
    dict(say="[n] One of them says, Mum. [drama] The other one says, Gus.", fn=s_names, music=0, pad=1.0, sfx=lambda d, v: [(d * .46, 'boom', .5)]),
    dict(say="[n] You can't turn them off. [sad] Somebody's got to watch them.", fn=s_some, music=.2, pad=.6),
    dict(say="[n] Every door. Every bath. Every birthday. [sad] She'd been watching mine, since the day I was born.", fn=s_montage, music=.35, pad=1.0, sfx=lambda d, v: [(d * k, 'snap', .4) for k in (.01, .2, .36, .56)]),
    dict(say="[n] So on Christmas Day, I sat her down, and I watched hers. [flat] Nine hours. It was all car insurance.", fn=s_watch, music=.7, sfx=lambda d, v: [(.1, 'ding', .4), (d * .62, 'buzz', .4)]),
    dict(say="[up] And Mum opened the fridge. First try! [sad] She cried.", fn=s_first, music=.8, pad=.6, sfx=lambda d, v: [(d * .12, 'door', .6), (d * .32, 'cheer', .6)]),
    dict(say="[n] Nan got the X, by the way. [flat] It opened another advert.", fn=s_end, music=1.0, pad=1.0, sfx=lambda d, v: [(.1, 'cheer', .5), (d * .52, 'notif', .6), (d * .68, 'notif', .5), (d * .78, 'notif', .5)]),
]
