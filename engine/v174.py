"""Short 174 — 'In this town, between Christmas and New Year, nobody knows what day it is. So whatever day you say out loud becomes the day.' Dad said Monday by mistake (went to work in his pyjamas); Nan said Sunday (it's been Sunday since Tuesday, the vicar's exhausted); Grandad said Friday (fish and chips four times). Wren (10) is the only one with a calendar; nobody listens. The mayor yawns 'what is it, Christmas?': Mum's cooking her third turkey (not smiling); Mr Hale shouts Monday (school in the snow, in pyjamas); someone panics, New Year's Eve (fireworks at breakfast); then June (heatwave, snowmen melting, Grandad in shorts). Eleven days in one afternoon, nobody's slept. Wren holds up the calendar: 'It's the twenty-seventh! It's Sunday!' Everything stops, the snow comes back, Mum sits down. Then Grandad, quietly: 'I thought it was the day I met your Nan.' For one second it is (young Nan and Grandad at the bus stop). So Wren puts the calendar down, just till teatime. 'What day would you say?' ~65s story."""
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
from v130 import VIC
from v126 import street as street126
from v163 import turkey
from v169 import rocket
from v121 import chips
from v164 import SHADES
from v145 import fc
from v94 import house

OUTFILE = 'Short 174 - Whatever Day You Say.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1740; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'four times.': '4 times.', 'twenty-seventh!': '27th!', 'eleven': '11', 'third': '3rd'}
HIGHLIGHT = ['day', 'day.', 'monday', 'monday!', 'pyjamas.', 'sunday', 'sunday!', 'vicar', 'friday.', 'chips', 'calendar.', 'calendar', 'wren.', 'christmas?', 'turkey.',
             'school.', 'eve.', 'fireworks', 'june.', 'heatwave.', 'shorts.', 'slept.', '27th!', 'stops.', 'nan.', 'is.', 'teatime.', 'you']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
def pj(s, c): return dict(s, shirt=hexc(c), sleeve=hexc(c), pants=hexc(c), tie=None, stripe=WHITE, jacket=None)
DADP = pj(DAD0, '6a8ad0'); MUMP = pj(MUM0, 'e07a9a'); NANP = pj(NAN0, 'b8a0e0'); GRANP = pj(GRAN, '7ab07a')
WREN = dict(skin=SKIN2, shirt=hexc('f0b030'), sleeve=hexc('f0b030'), stripe=WHITE, pants=hexc('2f3a5a'), hair=(hexc('2a1810'), 'curly'), scale=.8, seed=1741)
HALEP = pj(HALE, '9a9aa8')
YGRAN = dict(GRAN, hair=(hexc('4a2e1a'), 'flat'), shirt=hexc('2a3a5a'), sleeve=hexc('2a3a5a'), tie=hexc('8a2a2a'), seed=1742)
YNAN = dict(NAN0, hair=(hexc('6a3a1a'), 'long'), glasses=None, shirt=hexc('e8c040'), sleeve=hexc('e8c040'), scale=.95, seed=1743)
GSHORT = dict(GRAN, shirt=hexc('f08a3a'), sleeve=hexc('f08a3a'), pants=SKIN, head_extra=SHADES)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (90, 90, 100)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=20)
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def summer(): return env(DAY, sun_col=(1.25, 1.1, .8), amb_sky=(.7, .66, .56), fog=(.95, .9, .75), shadow_center=(0, 2, 0), shadow_size=30)
def gold_env(): return env(DAY, sky_top=(.95, .7, .45), sky_bot=(1.0, .88, .7), sun_col=(1.2, .95, .7), amb_sky=(.75, .62, .5), fog=(1.0, .85, .65), shadow_center=(0, 2, 0), shadow_size=24)
def room_(t): return lounge(t)
def street(t, n=14): return street126(t, n=n)

# ---------- props / overlays ----------
@functools.lru_cache(maxsize=32)
def cal_img(day, num, mon='DEC'):
    W, H = 520, 560; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 14, W - 2, H - 2), 40, fill=(20, 20, 30, 120))
    d.rounded_rectangle((0, 0, W - 10, H - 14), 40, fill=(252, 250, 244, 255), outline=(30, 30, 30, 255), width=8)
    d.rounded_rectangle((0, 0, W - 10, 140), 40, fill=(212, 42, 42, 255)); d.rectangle((0, 90, W - 10, 140), fill=(212, 42, 42, 255))
    d.text(((W - 10) / 2, 72), mon, font=ui.font(88), fill=(255, 255, 255), anchor='mm')
    d.text(((W - 10) / 2, 300), num, font=ui.font(230), fill=(24, 24, 28), anchor='mm')
    d.text(((W - 10) / 2, 470), day, font=ui.font(84), fill=(212, 42, 42), anchor='mm')
    return im
def cal(t, t0, x=540, y=430, s=1.0, day='SUNDAY', num='27', mon='DEC'): return (cal_img(day, num, mon), x, y, 1.0, s * pop(t, t0))
def calendar(h): return [box(M(h, T(0, -.1, .55), S(1.5, 1.7, .12)), hexc('f8f6f0'), .1, .03), box(M(h, T(0, .55, .62), S(1.5, .4, .04)), hexc('d42a2a'), .1, 0), box(M(h, T(0, -.2, .63), S(.7, .7, .02)), hexc('222222'))]
def bigcal(h): return calendar(M(h, T(0, .9, .2), S(1.9)))
def case(h): return [box(M(h, T(0, -.6, .2), S(1.4, 1.0, .4)), hexc('3a2a1a'), .1, .05), box(M(h, T(0, -.05, .2), S(.5, .15, .1)), hexc('2a1a10'))]
def chip_hand(h): return chips(M(h, T(0, -.6, .6), S(.9)))
def spat(h): return [box(M(h, T(0, -.2, .5), S(.25, 1.6, .1)), hexc('444444'), .3, .02), box(M(h, T(0, .7, .5), S(.8, .6, .08)), hexc('888888'), .3, .02)]
def snowman(x, z, melt=0.0, s=1.0):
    k = 1 - .7 * melt
    return [ball(M(T(x, 1.4 * s * k, z), S(2.8 * s, 2.8 * s * k, 2.8 * s)), hexc('f4f6fa'), .1), ball(M(T(x, (3.1 - 1.4 * melt) * s, z), S(1.9 * s * (1 - .3 * melt))), hexc('f4f6fa'), .1),
            box(M(T(x, (3.1 - 1.4 * melt) * s, z + .95 * s), Rx(1.57), S(.2, .7, .2)), hexc('ff8a2a'), .2, .05)] + ([cyl(M(T(x, .04, z + 1.6), S(3.5 * s, .03, 2.4 * s)), (.55, .7, .9), .4)] if melt > .2 else [])
def stop(x, z):
    return [box(M(T(x, 3.6, z - 1.2), S(5.4, 7.2, .2)), (.7, .85, .95), .2, .02), box(M(T(x, 7.3, z), S(5.8, .3, 2.8)), hexc('2a5a3a'), 0, .04),
            box(M(T(x - 2.8, 3.6, z), S(.25, 7.2, .25)), hexc('2a5a3a')), box(M(T(x + 2.8, 3.6, z), S(.25, 7.2, .25)), hexc('2a5a3a')),
            box(M(T(x + 2.8, 8.4, z + .6), S(1.4, 1.4, .1)), hexc('d42a2a'), .3, .02), box(M(T(x, 1.4, z - .8), S(4.6, .25, 1.0)), hexc('6a4a2a'))]
def days_ov(t, words, y0=560):
    o = []
    for i, w in enumerate(words):
        a = t * 2.4 + i * 1.3
        o.append((ui.stamp(w, bg=(RED, BLUE, GREEN, PURP, GOLD)[i % 5], size=64, rot=int(10 * math.sin(a))), 540 + int(330 * math.sin(a * .9 + i)), y0 + int(260 * math.cos(a * .7 + i * 2)), 1.0, 1.0))
    return o
def crowd(t, mood='open', eyes='wide', arms=(.1, .05), n=(5, 4), z0=2.0, pjs=True):
    o = []; cols = ('8ab8ff', 'ffb0c8', 'a0e0b0', 'ffe08a', 'c8a8f0')
    for r in range(len(n)):
        for c in range(n[r]):
            x = (c - (n[r] - 1) / 2) * 2.5 + (r % 2) * .6; z = z0 - r * 3.0; s = folk(r * 10 + c)
            if pjs: s = pj(s, cols[(r + c) % 5])
            o += character(M(T(x, 0, z), Ry(-.04 * x)), s, dict(mouth=mood, eyes=eyes, larm=arms, rarm=arms, hyaw=.15 * math.sin(t * 3 + c)), t)
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = room_(t)
    for x, sty, yw in ((-3.4, DADP, .3), (0, MUMP, 0), (3.4, NANP, -.3)):
        items += character(M(T(x, 0, 2.0), Ry(yw)), sty, P_(mouth='open' if b else 'flat', eyes='wide' if b else 'tired', larm=(1.3, .6), rarm=(1.3, .6), hyaw=.3 * math.sin(t * 2 + x)), t)
    ov = [st('WHAT DAY IS IT?', t, .05, size=92, y=300, rot=-3, bg=PURP)] + ([st('SAY IT = IT HAPPENS', t, d * .5, size=76, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=fc(4.2, 2.0, sg, 40, 36, 6.6, .1), env=lenv(), ov=ov, cap_y=1620, flash=.35 if abs(sg - .5) < .03 else 0)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45; k = ease(max(0, (sg - .45) / .55))
    items = street(t) + character(M(T(lerp(0, 2.0, k), 0, 1.0), Ry(.9 * k)), DADP, P_(walk=k, mouth='flat' if not b else 'shock', eyes='open', rarm=(.3, .1), rprop=case), t)
    return dict(items=items, cam=fc(2.6, 1.0, sg, 40, 36, 6.6, .1), env=denv(), ov=[st('MONDAY', t, .05, size=130, y=300, bg=BLUE)] + ([tag('TO WORK. IN PYJAMAS.', 450, size=66)] if b else []), cap_y=1620)
def s_nan(t, d, G):
    sg = t / d; b = sg > .4
    items = street(t) + character(M(T(-1.8, 0, 1.0), Ry(.4)), NAN0, P_(mouth='grin', eyes='happy', larm=(1.6, .4), rarm=(1.6, .4)), t)
    items += character(M(T(1.9, 0, 1.0), Ry(-.4)), VIC, P_(mouth='open' if b else 'flat', eyes='tired', hpitch=.2, larm=(.4, .3), rarm=(.4, .3), lean=.2 * b), t)
    return dict(items=items, cam=fc(3.4, 1.0, sg, 40, 36, 6.6, .1), env=denv(), ov=[st('SUNDAY', t, .05, size=130, y=300, bg=GOLD)] + ([tag('SINCE TUESDAY', 450, size=76, dark=True)] if b else []), cap_y=1620)
def s_gran(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t) + character(M(T(0, 0, 2.0)), GRAN, P_(mouth='grin' if b else 'open', talk=0 if b else 1, eyes='happy', rarm=(1.3, .1), rprop=chip_hand), t)
    items += [p for i in range(4) for p in chips(M(T(2.8, 2.6 + .9 * i, 2.4), S(1.1)))] + [box(M(T(2.8, 1.3, 2.4), S(1.8, 2.6, 1.8)), hexc('6b4430'), 0, .05)]
    return dict(items=items, cam=fc(3.0, 2.0, sg, 40, 36, 6.6, .1), env=lenv(), ov=[st('FRIDAY', t, .05, size=130, y=300, bg=GREEN)] + ([st('FISH & CHIPS x4', t, d * .45, size=84, y=450, bg=GOLD)] if b else []), cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = room_(t) + character(M(T(0, 0, 2.2)), WREN, P_(mouth='smile' if not b else 'flat', eyes='open', rarm=(1.7, .1), rprop=calendar), t)
    items += character(M(T(-3.6, 0, .2), Ry(.9)), DADP, P_(mouth='open', talk=1, eyes='tired'), t) + character(M(T(3.6, 0, .2), Ry(-.9)), NANP, P_(mouth='open', talk=1, eyes='tired'), t)
    return dict(items=items, cam=fc(2.4, 2.2, sg, 40, 36, 5.2, .1), env=lenv(), ov=[tag('WREN, 10', 300, size=100)] + ([st('NOBODY LISTENS', t, d * .55, size=90, y=450, bg=RED)] if b else []), cap_y=1620)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t) + character(M(T(0, 0, 1.0)), MAYOR, P_(mouth='open', eyes='closed' if not b else 'tired', larm=(2.6, .4) if not b else (.1, .05), hpitch=-.2 if not b else 0), t)
    return dict(items=items, cam=fc(2.2, 1.0, sg, 40, 35, 7.0, .1), env=denv(), ov=[tag('THE MAYOR YAWNS', 300, size=80)] + ([st('CHRISTMAS?', t, d * .5, size=120, y=450, bg=RED)] if b else []), cap_y=1620, flash=.3 if abs(sg - .55) < .03 else 0)
def s_turkey(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t) + [box(M(T(0, 1.3, -.4), S(8.0, 2.6, 2.6)), hexc('6b4430'), 0, .05)] + turkey(-2.8, 2.6, -.4, 1.1) + turkey(2.8, 2.6, -.4, 1.1) + turkey(-1.2, 2.6, -.8, .8)
    items += character(M(T(0, 0, 2.2)), MUMP, P_(mouth='flat', eyes='tired', rarm=(1.2, .2), rprop=spat), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 6.6, .1), env=lenv(), ov=[st('3RD TURKEY', t, .05, size=110, y=300, bg=GOLD)] + ([tag('NOT SMILING', 450, size=80, dark=True)] if b else []), cap_y=1620)
def s_hale(t, d, G):
    sg = t / d; b = sg > .4
    items = street(t, 30) + character(M(T(0, 0, -.6)), HALEP, P_(mouth='open', eyes='wide', larm=(1.6, .9), rarm=(1.6, .9)), t)
    for i, x in enumerate((-4.6, -2.8, 2.8, 4.6)): items += character(M(T(x, 0, 2.4), Ry(math.pi)), pj(folk(i, scale=.75), ('8ab8ff', 'ffb0c8', 'a0e0b0', 'ffe08a')[i]), P_(mouth='sad', eyes='tired'), t)
    return dict(items=items, cam=fc(4.0, 1.0, sg, 40, 36, 7.0, .14), env=denv(), ov=[st('MONDAY!', t, .05, size=130, y=300, bg=BLUE)] + ([tag('SCHOOL. IN THE SNOW.', 450, size=70)] if b else []), cap_y=1620)
def s_nye(t, d, G):
    sg = t / d; items = street(t, 0); lights = []
    for i, (x, t0, col) in enumerate(((-6, .2, (1, .3, .3)), (0, .5, (.3, .6, 1)), (6, .8, (1, .85, .3)), (-3, 1.2, (.4, 1, .5)), (3, 1.5, (1, .4, .9)))):
        it, li = rocket((x, 2, -6), t, t0, col, h=10, r=3.5); items += it; lights += li
    items += character(M(T(0, 0, 1.4)), GRANP, P_(mouth='shock', eyes='wide', rarm=(1.2, .2), rprop=lambda h: [cyl(M(h, T(0, -.4, .55), S(.6, .7, .6)), WHITE, .2)]), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 42, 40, 8.6, .2), env=env(denv(), lights=lights), ov=[st("NEW YEAR'S EVE", t, .05, size=100, y=300, bg=PURP), tag('AT BREAKFAST', 450, size=80, dark=True)], cap_y=1620, shake=.05)
def s_june(t, d, G):
    sg = t / d; items = ground(hexc('7ab84a')) + snowman(-3.2, -1.0, min(1, sg * 1.4)) + snowman(3.6, -2.4, min(1, sg * 1.2), .9)
    items += [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -16, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j])]
    items += character(M(T(0, 0, 1.6)), GSHORT, P_(mouth='grin', eyes='happy', larm=(1.8, .5), rarm=(1.8, .5)), t)
    return dict(items=items, cam=fc(3.6, 1.4, sg, 40, 37, 6.8, .12), env=summer(), ov=[st('JUNE', t, .05, size=140, y=300, bg=GOLD), tag('HEATWAVE', 450, size=90)], cap_y=1620)
def s_chaos(t, d, G):
    sg = t / d; items = street(t, 10) + crowd(t, 'open', 'wide', (1.6, .5))
    return dict(items=items, cam=fc(6.0, 0, sg, 42, 38, 6.4, .14), env=denv(), ov=days_ov(t, ['MONDAY', 'JUNE', 'FRIDAY', 'XMAS', 'SUNDAY', 'TUESDAY']) + [st('11 DAYS. 1 AFTERNOON.', t, .1, size=70, y=300, bg=RED)], cap_y=1620, shake=.06)
def s_shout(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 10) + character(M(T(0, 0, 2.4)), WREN, P_(mouth='open', eyes='wide', rarm=(2.7, .1), larm=(.5, .3), rprop=bigcal), t)
    items += crowd(t, 'flat', 'open', n=(4, 5), z0=-1.6)
    return dict(items=items, cam=fc(3.2, 2.4, sg, 40, 36, 6.4, .12), env=denv(), ov=[cal(t, .05, y=430, s=.9)] if not b else [cal(t, .05, y=430, s=1.0 + .04 * math.sin(t * 10))], cap_y=1620, shake=.04 if b else 0)
def s_stop(t, d, G):
    sg = t / d; items = room_(t) + snow(t, (0, 0, 0), 24, 14)
    items += [p for p in arm(-.2, 1.2, '3a5a8a')] + character(M(T(0, 0, 1.4)), MUMP, dict(lleg=-1.5, rleg=-1.5, jump=-.7, mouth='smile', eyes='closed', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(2.4, 1.4, sg, 40, 36, 5.0, .1), env=lenv(), ov=[tag('EVERYTHING STOPS', 300, size=90)], cap_y=1620)
def s_quiet(t, d, G):
    sg = t / d; items = street(t, 10) + bench(0, -.2) + character(M(T(-.8, 0, -.2)), GRANP, dict(lleg=-1.5, rleg=-1.5, jump=-.75, mouth='sad', eyes='tired', hpitch=.15, larm=(.1, .05), rarm=(.1, .05)), t)
    items += character(M(T(2.6, 0, 1.4), Ry(-.7)), WREN, P_(mouth='sad', eyes='open', rarm=(.6, .2), rprop=calendar), t)
    return dict(items=items, cam=fc(2.4, .6, sg, 40, 36, 4.6, .08), env=denv(), ov=[], cap_y=1620, vig=.45)
def s_met(t, d, G):
    sg = t / d; items = ground(hexc('8a8a80')) + stop(0, -1.6)
    items += [i for j, x in enumerate((-9.6, 9.6)) for i in house(x, -12, 5.8, 6.6, ('a85a48', '6b7a8f')[j])]
    items += character(M(T(-1.6, 0, .6), Ry(.5)), YGRAN, P_(mouth='smile', eyes='happy', hyaw=.2, rarm=(.8, .3)), t) + character(M(T(1.6, 0, .6), Ry(-.5)), YNAN, P_(mouth='smile', eyes='happy', hyaw=-.2), t)
    return dict(items=items, cam=fc(3.0, .6, sg, 40, 36, 6.8, .1), env=gold_env(), ov=[tag('THE DAY HE MET NAN', 300, size=80, dark=True)], cap_y=1620, flash=.6 if sg < .06 else 0, flash_col=(255, 230, 180), vig=.5)
def s_down(t, d, G):
    sg = t / d; items = room_(t)
    a = t * 3; items += character(M(T(-.6 + .4 * math.sin(a), 0, 1.4), Ry(.6 + .3 * math.sin(a))), GRANP, P_(mouth='grin', eyes='happy', larm=(1.4, .8), rarm=(1.0, .2), walk=.5), t)
    items += character(M(T(1.2 - .4 * math.sin(a), 0, 1.4), Ry(-.6 - .3 * math.sin(a))), NANP, P_(mouth='grin', eyes='happy', larm=(1.0, .2), rarm=(1.4, .8), walk=.5), t)
    items += character(M(T(4.0, 0, 3.0), Ry(-.6)), WREN, P_(mouth='smile', eyes='happy', rarm=(.3, .1)), t) + calendar(M(T(4.6, .2, 3.4), Rx(-1.5)))
    return dict(items=items, cam=fc(3.6, 2.0, sg, 40, 36, 6.4, .1), env=lenv(), ov=[st('JUST TILL TEATIME', t, .1, size=84, y=300, bg=GOLD)], cap_y=1620)
def s_end(t, d, G):
    sg = t / d; items = room_(t) + character(M(T(0, 0, 2.2)), WREN, P_(mouth='smile', eyes='open', larm=(1.4, .6), rarm=(1.4, .6)), t)
    return dict(items=items, cam=fc(2.2, 2.2, sg, 40, 36, 5.0, .1), env=lenv(), ov=[st('WHAT DAY', t, .05, size=120, y=300, bg=PURP), st('WOULD YOU SAY?', t, .15, size=90, y=450, bg=GOLD)], cap_y=1620)
from v123 import arm
from v101 import bench

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, between Christmas and New Year, nobody knows what day it is. [drama] So whatever day you say out loud, becomes the day.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .5))),
    dict(say="[n] Dad said Monday by mistake. [flat] He went to work in his pyjamas.", fn=s_dad, music=1.0, pad=.1, sfx=P((.05, 'ding', .4), (.5, 'door', .4))),
    dict(say="[n] Nan said Sunday. [flat] It's been Sunday since Tuesday. The vicar's exhausted.", fn=s_nan, music=1.0, pad=.1, sfx=P((.05, 'ding', .4), (.7, 'sad_trombone', .25))),
    dict(say="[n] Grandad said Friday. [flat] He's had fish and chips four times.", fn=s_gran, music=1.0, pad=.1, sfx=P((.05, 'ding', .4), (.5, 'pop', .4))),
    dict(say="[n] Me? I'm Wren. I'm ten. [flat] I'm the only one with a calendar. Nobody listens.", fn=s_me, music=1.0, pad=.15, sfx=P((.3, 'pop', .4),)),
    dict(say="[n] But one day, the mayor yawns, and says, [drama] what is it, Christmas?", fn=s_mayor, music=.5, pad=.1, sfx=P((.5, 'boom', .5),)),
    dict(say="[n] So it's Christmas again. [flat] Mum's cooking her third turkey. She's not smiling.", fn=s_turkey, music=1.0, pad=.1, sfx=P((.05, 'ding', .4), (.6, 'thud', .4))),
    dict(say="[n] Mr Hale shouts, it's Monday! [flat] School. In the snow. In pyjamas.", fn=s_hale, music=1.0, pad=.1, sfx=P((.05, 'buzz', .4),)),
    dict(say="[n] Someone panics and says New Year's Eve. [drama] Fireworks at breakfast.", fn=s_nye, music=1.2, pad=.1, sfx=P((.15, 'boom', .5), (.4, 'boom', .5), (.7, 'cheer', .3))),
    dict(say="[n] Then June. [flat] Heatwave. The snowmen melt. Grandad's in shorts.", fn=s_june, music=1.0, pad=.1, sfx=P((.05, 'whoosh', .4), (.6, 'pop', .3))),
    dict(say="[n] By teatime it's been eleven days in one afternoon. [drama] Nobody's slept.", fn=s_chaos, music=1.2, pad=.1, sfx=P((.1, 'scratch', .4), (.5, 'riser', .4))),
    dict(say="[n] So I hold up my calendar, and I shout, [up] it's the twenty-seventh! It's Sunday!", fn=s_shout, music=.6, pad=.15, sfx=P((.45, 'boom', .5),)),
    dict(say="[n] Everything stops. [flat] The snow comes back. Mum sits down.", fn=s_stop, music=.4, pad=.15, sfx=P((.05, 'power_down', .4),)),
    dict(say="[sad] Then Grandad says, quietly, I thought it was the day I met your Nan.", fn=s_quiet, music=.3, pad=.25, sfx=P()),
    dict(say="[n] And for one second, [drama] it is.", fn=s_met, music=.6, pad=.4, sfx=P((.05, 'whoosh', .4), (.3, 'ding', .3))),
    dict(say="[n] So I put the calendar down. [flat] Just till teatime.", fn=s_down, music=1.0, pad=.15, sfx=P((.3, 'cheer', .25),)),
    dict(say="[q] What day would you say?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
