"""Short 169 — 'In this town, every time you sneeze, a firework goes off.' Hay fever season is basically a war; Grandad's allergic to Nan's cat (their kitchen ceiling has a hole in it); Mr Hale has a cold, so nobody sits in the front row. Fen (10): her sneezes are rubbish, just a tiny puff of glitter; everyone calls her Sparkler. New Year's Eve it rains and all the town's fireworks get soggy. Five to midnight the mayor shouts 'everybody, sneeze!': pepper, feathers, Nan brings the cat, and the rain puts every one of them out. Mr Hale sneezes so hard he goes up instead. Ten seconds to midnight, everybody looks at Fen; Grandad opens his loft (not dusted since 1987). Achoo: a tiny puff of glitter. But glitter doesn't care about rain: it goes up, and up, and doesn't stop. Happy New Year: the whole sky sparkles, four hundred people covered in glitter. Mr Hale's still up there, he's the best bit. Nan says we'll be finding glitter till 2028. 'Say bless you in the comments. Or I'm sneezing on you.' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v21 import GRANDAD
from v17 import HALE
from v19 import pop
from v64 import tag, st
from v85 import nightenv
from v94 import house
from v104 import cat
from v109 import MAYOR
from v124 import rain
from v132 import square
from v145 import fc
from v150 import folk

OUTFILE = 'Short 169 - Sneeze Fireworks.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1690; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'nineteen eighty seven.': '1987.', 'twenty twenty eight.': '2028.', 'Four hundred people,': '400 people,', 'Ten seconds': '10 seconds'}
HIGHLIGHT = ['sneeze', 'sneeze!', 'firework', 'war', 'cat', 'hole', 'cold', 'row', 'fen', 'rubbish', 'glitter', 'sparkler', 'rains', 'soggy', 'pepper', 'out',
             'up', 'me', 'loft', '1987', 'achoo', 'rain', 'stop', 'year', 'sparkles', 'bit', '2028', 'bless']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
def rnose(hd): return [ball(M(hd, T(0, -.15, .56), S(.2)), hexc('e0503a'), .4)]
FEN = dict(skin=SKIN, shirt=hexc('2e9a8a'), sleeve=hexc('2e9a8a'), stripe=WHITE, pants=hexc('3a2a5a'), hair=(hexc('c8642a'), 'long'), hat=('beanie', hexc('e8c030')), head_extra=rnose, scale=.8, seed=1691)
HALEC = dict(HALE, head_extra=rnose)
GOLD = (230, 180, 40); RED = (212, 42, 42); BLUE = (40, 120, 220); GREEN = (40, 150, 80); PURP = (150, 70, 200)
FCOL = [(1, .3, .3), (.3, 1, .4), (1, .85, .2), (.4, .6, 1), (1, .4, 1)]
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def nenv(fl=(), wet=False):
    e = nightenv(); return env(e, lights=list(e['lights']) + list(fl), sun_col=(.6, .6, .8) if not wet else (.45, .5, .7))
SNZ = dict(mouth='open', eyes='closed', hpitch=-.35)

def burst(c, k, col, r=4.0, n=16):
    """firework burst centred at c, progress k 0..1"""
    if k <= 0 or k >= 1: return [], []
    rr = .5 + r * eout(k); o = []
    for j in range(n):
        a = 2 * math.pi * j / n
        for q in (1.0, .62):
            o.append(box(M(T(c[0] + math.cos(a) * rr * q, c[1] + math.sin(a) * rr * q - 1.5 * k * k, c[2]), S(.32 * (1 - k) + .08)), col, 1.0, 0))
    return o, ([(c, tuple(x * 2 for x in col), 30)] if k < .5 else [])
def rocket(base, t, t0, col, h=6.0, dur=.45, r=4.0):
    """firework fired upward from base at t0; returns items, lights"""
    a = t - t0
    if a < 0: return [], []
    if a < dur: y = base[1] + h * a / dur; return [box(M(T(base[0], y, base[2]), S(.25, .9, .25)), (1, .9, .6), 1.0, 0)], [((base[0], y, base[2]), (2, 1.6, 1), 12)]
    return burst((base[0], base[1] + h, base[2]), (a - dur) / 1.4, col, r)
def puff(c, t, t0, n=24, spread=1.0, up=0.0, seed=3):
    """little puff of glitter at c"""
    a = t - t0
    if a < 0: return []
    rng = random.Random(seed); o = []
    for i in range(n):
        dx, dy, dz = rng.uniform(-1, 1), rng.uniform(-.4, 1), rng.uniform(0, 1)
        k = min(1.0, a * 1.5); y = c[1] + dy * spread * k + up * a
        o.append(box(M(T(c[0] + dx * spread * k, y - (0 if up else .6 * a * a), c[2] + dz * spread * k), Rz(t * 5 + i), S(.09)), FCOL[i % 5] if i % 3 else (1, .9, .4), 1.0, 0))
    return o
def sky_glitter(t, h0, n=260, seed=5):
    rng = random.Random(seed); o = []
    for i in range(n):
        x, z = rng.uniform(-14, 14), rng.uniform(-14, 4); y = h0 + rng.uniform(0, 14) + .3 * math.sin(t * 2 + i)
        tw = .5 + .5 * math.sin(t * 7 + i * 1.7)
        o.append(box(M(T(x, y, z), Rz(t * 3 + i), S(.14 + .1 * tw)), FCOL[i % 5] if i % 2 else (1, .9, .4), 1.0, 0))
    return o
def crowd(t, mood='open', eyes='wide', arms=(.1, .05), n=(5, 4), z0=2.0, sneeze=False, glit=False):
    o = []
    for r in range(len(n)):
        for c in range(n[r]):
            x = (c - (n[r] - 1) / 2) * 2.5 + (r % 2) * .6; z = z0 - r * 3.0; s = folk(r * 10 + c)
            if glit: s = dict(s, stripe=(1, .85, .3))
            p = dict(mouth=mood, eyes=eyes, larm=arms, rarm=arms)
            if sneeze and (int(t * 3) + c + r) % 3 == 0: p.update(SNZ)
            o += character(M(T(x, 0, z), Ry(-.04 * x)), s, p, t)
    return o
def town(t, wet=False, n=12):
    o = square(t, True, stage=False) + [i for j, x in enumerate((-12, 12)) for i in house(x, -8, 5.6, 6.4, ('a85a48', '6b7a8f')[j], lit=True)]
    return o + (rain(t, 140, 6, 12) if wet else [])
def crate(x, z, wet=False):
    o = [box(M(T(x, .6, z), S(2.2, 1.2, 1.6)), hexc('8a5a32'), 0, .04)] + [box(M(T(x - .7 + .35 * i, 1.6 - .3 * (i % 2 if wet else 0), z), Rz(.5 * (i % 2) if wet else 0), S(.25, 1.4, .25)), hexc(('d42a2a', '2f6fd0', 'e8c030', '2e9a4a', 'd94c8a')[i]), .3, .02) for i in range(5)]
    return o
def puddle(x, z, w=2.5): return [cyl(M(T(x, .03, z), S(w, .02, w * .6)), (.35, .45, .7), .5)]
def tissue(h): return [box(M(h, T(0, -.1, .55), S(.7, .5, .3)), WHITE, .3, .05)]
def pepper(h): return [cyl(M(h, T(0, .1, .5), S(.25, .7, .25)), hexc('3a3a3a'), .2)]
def feather(h): return [box(M(h, T(0, .5, .5), Rz(.3), S(.2, 1.4, .06)), WHITE, .5, .02)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; t0 = d * .55; b = t > t0
    items = town(t) + character(M(T(0, 0, 2.0)), DAD0, P_(**SNZ) if b else P_(mouth='open', eyes='tired', hpitch=.2 * min(1, t / t0)), t)
    fi, fl = rocket((0, 4.6, 2.0), t, t0, (1, .8, .2), 7.0, .35, 4.5)
    return dict(items=items + fi, cam=fc(2.4, 2.0, sg, 40, 36, 9.0, .1), env=nenv(fl), ov=[st('SNEEZE', t, .05, size=130, y=300, rot=-3, bg=BLUE)] + ([st('= FIREWORK', t, t0, size=110, y=450, bg=RED)] if b else []), cap_y=1600, shake=.1 if b and t - t0 < .4 else 0)
def s_war(t, d, G):
    sg = t / d; items = town(t) + crowd(t, sneeze=True); fl = []
    for i in range(6):
        fi, l = rocket(((i - 2.5) * 3.5, 4, -2 + (i % 2) * 3), t, (i * .37) % (d * .8), FCOL[i % 5], 7 + i % 3, .35, 3.5); items += fi; fl += l
    return dict(items=items, cam=frame_cam([(-7, 0, 2), (7, 0, -4)], (0, .1, 1), fov=40, margin=1.0, height=13), env=nenv(fl), ov=[st('HAY FEVER SEASON', t, .05, size=90, y=300, bg=GREEN)], cap_y=1600, shake=.07)
def s_gran(t, d, G):
    sg = t / d; b = sg > .45
    items = town(t) + house(0, -2.0, 7.0, 6.2, 'a3866a', lit=True) + character(M(T(-1.3, 0, 3.4), Ry(.2)), GRAN, P_(**SNZ) if sg < .4 else P_(mouth='flat', eyes='tired'), t)
    items += cat(M(T(2.4, 0, 3.6), Ry(-.4)), t, mood='happy')
    if b: items += [box(M(T(.6, 6.6 + q * .5, -1.4), Rz(q), S(.8, .8, .8)), hexc('3a2a2a'), 0, .1) for q in (0, 1, 2)] + [ball(M(T(.6, 8 + .8 * q + (t % 1), -1.4), S(.9 + .3 * q)), (.5, .5, .55), .1) for q in range(3)]
    fi, fl = rocket((-1.3, 4.2, 3.4), t, d * .2, (1, .5, .2), 4.0, .25, 2.5)
    return dict(items=items + fi, cam=fc(3.6, 3.4, sg, 40, 36, 10.0, .1), env=nenv(fl), ov=[tag("GRANDAD + NAN'S CAT", 300, size=76)] + ([st('HOLE IN THE CEILING', t, d * .45, size=80, y=450, bg=RED)] if b else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; items = town(t) + character(M(T(0, 0, 2.0)), HALEC, P_(**SNZ) if (t % 1.2) < .4 else P_(mouth='sad', eyes='tired', rarm=(1.3, .2), rprop=tissue), t)
    items += [box(M(T(x, .8, 5.0), S(1.6, .1, 1.2)), hexc('a8783a'), 0, .03) for x in (-2.2, 0, 2.2)] + [box(M(T(x, .4, 5.0), S(.15, .8, .15)), hexc('7a5a2a')) for x in (-2.2, 0, 2.2)]
    fl = []
    for i in range(3): fi, l = rocket((0, 4.6, 2.0), t, i * 1.2, FCOL[i], 5.0, .3, 3.0); items += fi; fl += l
    return dict(items=items, cam=fc(3.0, 3.4, sg, 40, 36, 11.0, .1), env=nenv(fl), ov=[tag('MR HALE HAS A COLD', 300, size=80)] + ([st('FRONT ROW: EMPTY', t, d * .45, size=90, y=450, bg=BLUE)] if sg > .45 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; t0 = d * .55; b = t > t0
    items = town(t) + character(M(T(0, 0, 2.4)), FEN, P_(**SNZ) if b and t - t0 < .5 else P_(mouth='grin', eyes='happy', rarm=(1.6, .3) if not b else (.1, .05)), t)
    items += puff((0, 3.6, 2.9), t, t0, 30, .9)
    return dict(items=items, cam=fc(1.9, 2.4, sg, 40, 34, 4.4, .08), env=nenv(), ov=[tag('FEN, 10', 300, size=100)] + ([st('A TINY PUFF', t, t0, size=100, y=440, bg=GOLD)] if b else []), cap_y=1600)
def s_spark(t, d, G):
    sg = t / d; items = town(t) + character(M(T(0, 0, 2.4)), FEN, P_(mouth='flat', eyes='tired'), t) + puff((0, 3.6, 2.9), t, 0, 20, .7, seed=8)
    items += [i for k, x in enumerate((-3.2, 3.2)) for i in character(M(T(x, 0, 1.2), Ry(-.3 * x / 3)), folk(k + 3), P_(mouth='grin', eyes='happy', rarm=(1.4, .4)), t)]
    return dict(items=items, cam=fc(3.8, 2.0, sg, 40, 36, 5.0, .08), env=nenv(), ov=[st('"SPARKLER"', t, .1, size=130, y=300, bg=(255, 138, 31))], cap_y=1600)
def s_rain(t, d, G):
    sg = t / d; items = town(t, True) + crate(-2.5, 2.0, sg > .4) + crate(1.0, 2.6, sg > .4) + crate(3.5, 1.4, sg > .4) + puddle(0, 3.4)
    items += character(M(T(-5.2, 0, 2.4), Ry(.4)), MAYOR, P_(mouth='shock' if sg > .4 else 'flat', eyes='wide', larm=(1.6, .6), rarm=(1.6, .6)) if sg > .4 else P_(), t)
    return dict(items=items, cam=fc(5.4, 2.0, sg, 40, 36, 7.0, .1), env=nenv(wet=True), ov=[tag("NEW YEAR'S EVE", 300, size=96)] + ([st('SOGGY', t, d * .45, size=140, y=450, bg=BLUE)] if sg > .45 else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; items = town(t, True) + character(M(T(0, 0, 2.2)), MAYOR, P_(mouth='open', talk=1, eyes='wide', rarm=(2.3, .4) if sg > .4 else (.1, .05)), t)
    items += [box(M(T(2.6, 4.4, -4), S(3.2, 1.6, .3)), hexc('222222'), 0, .05), box(M(T(2.6, 4.4, -3.8), S(2.8, 1.2, .05)), (1, .3, .2), .9, 0)]
    return dict(items=items, cam=fc(2.6, 2.2, sg, 40, 34, 5.6, .1), env=nenv(wet=True), ov=[st('11:55', t, .05, size=110, y=300, bg=(20, 20, 30))] + ([st('EVERYBODY, SNEEZE!', t, d * .4, size=84, y=450, bg=RED)] if sg > .4 else []), cap_y=1600)
def s_try(t, d, G):
    sg = t / d; ph = min(2, int(sg * 3)); items = town(t, True)
    sty, prop = ((DAD0, pepper), (MUM0, feather), (NAN0, None))[ph]
    snz = (sg * 3) % 1 > .55
    items += character(M(T(-.6, 0, 2.2), Ry(.2)), sty, P_(**SNZ) if snz else P_(mouth='flat', eyes='open', rarm=(1.6, .2), rprop=prop) if prop else P_(mouth='smile', eyes='happy'), t)
    if ph == 2: items += cat(M(T(2.4, 0, 2.6), Ry(-.4)), t, mood='happy')
    if snz: items += [ball(M(T(-.6 + .2 * q, 4.6 + .4 * q, 2.4), S(.3 + .2 * q)), (.55, .55, .6), .1) for q in range(4)]
    lab = ('PEPPER', 'FEATHERS', 'NAN BRINGS THE CAT')[ph]
    return dict(items=items, cam=fc(2.6, 2.2, sg, 40, 36, 5.6, .1), env=nenv(wet=True), ov=[st(lab, t, d * ph / 3, size=(120, 110, 76)[ph], y=300, bg=(GREEN, PURP, GOLD)[ph])] + ([tag('FIZZ', 450, size=96, dark=True)] if snz else []), cap_y=1600)
def s_hale_up(t, d, G):
    sg = t / d; t0 = d * .35; a = max(0, t - t0); y = 3.0 * a * a * 1.5
    items = town(t, True) + character(M(T(0, y, 2.0), Rz(.2 * math.sin(t * 9) if a else 0)), HALEC, P_(**SNZ) if a > 0 else P_(mouth='open', eyes='tired', hpitch=.3), t)
    items += [ball(M(T(.3 * q - .3, y - .5 - .8 * q, 2.0), S(.7 + .2 * q)), (.6, .6, .64), .2) for q in range(4)] if a > 0 else []
    return dict(items=items, cam=cam((0, 4.5 + min(y, 14) * .8, 22), (0, 3.4 + min(y, 14), 2), 42), env=nenv(wet=True), ov=[tag('MR HALE', 300, size=100)] + ([st('GOES UP INSTEAD', t, t0 + .3, size=86, y=450, bg=PURP)] if a > .3 else []), cap_y=1600)
def s_look(t, d, G):
    sg = t / d; items = town(t, True) + crowd(t, 'flat', 'open', z0=-.5) + character(M(T(0, 0, 4.4)), FEN, P_(mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=frame_cam([(-3.2, 0, 4.4), (3.2, 0, 4.4), (0, 0, -1)], (0, .1, 1), fov=lerp(40, 34, ease(sg)), margin=1.0, height=6.4), env=nenv(wet=True), ov=[st('11:59:50', t, .05, size=110, y=300, bg=(20, 20, 30))] + ([tag('EVERYONE LOOKS AT ME', 450, size=70)] if sg > .45 else []), cap_y=1600, vig=.35)
def s_loft(t, d, G):
    sg = t / d; b = sg > .35
    items = town(t, True) + character(M(T(-1.8, 0, 2.2), Ry(.3)), GRAN, P_(mouth='grin', eyes='happy', larm=(1.3, .2), rarm=(1.3, .2), rprop=lambda h: [box(M(h, T(0, -.3, .8), S(1.4, 1.0, 1.0)), hexc('6a5040'), .1, .04)]), t)
    items += character(M(T(2.2, 0, 2.6), Ry(-.4)), FEN, P_(mouth='flat', eyes='wide', hpitch=.2 if b else 0), t)
    if b: items += [ball(M(T(-.6 + .9 * math.sin(i * 1.9 + t), 3.4 + .25 * i + .3 * t, 3.0 + .2 * math.cos(i)), S(.5 + .1 * (i % 3))), (.7, .66, .6), .05) for i in range(8)]
    return dict(items=items, cam=fc(3.4, 2.4, sg, 40, 36, 5.4, .08), env=nenv(wet=True), ov=[tag("GRANDAD'S LOFT DUST", 300, size=80)] + ([st('SINCE 1987', t, d * .4, size=110, y=450, bg=(120, 70, 30))] if b else []), cap_y=1600)
def s_achoo(t, d, G):
    sg = t / d; t0 = d * .3; b = t > t0
    items = town(t, True) + character(M(T(0, 0, 2.4)), FEN, P_(**SNZ) if b and t - t0 < .6 else P_(mouth='open', eyes='tired', hpitch=.25) if not b else P_(mouth='flat', eyes='open'), t)
    items += puff((0, 3.6, 2.9), t, t0, 30, .9, seed=11)
    return dict(items=items, cam=fc(1.6, 2.4, sg, 38, 30, 4.2, .08), env=nenv(wet=True), ov=([st('ACHOO!', t, t0, size=150, y=300, bg=RED)] if b else []) + ([tag('...TINY PUFF', 450, size=86, dark=True)] if sg > .6 else []), cap_y=1600, shake=.12 if b and t - t0 < .3 else 0)
def s_up(t, d, G):
    sg = t / d; items = town(t, True) + crowd(t, 'shock', 'wide', z0=-1.0) + character(M(T(0, 0, 3.6)), FEN, P_(mouth='shock', eyes='wide', hpitch=-.4), t)
    items += puff((0, 3.6, 3.8), t, 0, 60, 1.6, up=4.0, seed=12) + puff((.5, 4.6, 3.2), t, .3, 50, 2.4, up=5.0, seed=13)
    return dict(items=items, cam=cam((0, 4.0, 26), (0, lerp(4.5, 9, ease(sg)), 0), 42), env=nenv(wet=True), ov=[tag("GLITTER DOESN'T CARE", 300, size=80)] + ([st('UP. AND UP.', t, d * .45, size=110, y=450, bg=GOLD)] if sg > .45 else []), cap_y=1600)
def s_sky(t, d, G):
    sg = t / d; items = town(t) + crowd(t, 'grin', 'happy', (1.4, 1.1), z0=1.0, glit=True) + sky_glitter(t, 7) + character(M(T(0, 0, 4.0)), FEN, P_(mouth='grin', eyes='happy', larm=(1.6, .6), rarm=(1.6, .6)), t)
    fl = [((0, 14, -2), (1.6, 1.3, .6), 40), ((-8, 12, 0), (1.2, .5, 1.2), 30), ((8, 12, 0), (.5, 1.2, 1.4), 30)]
    return dict(items=items, cam=frame_cam([(-6, 0, 1), (6, 0, -4), (0, 14, -4)], (0, .1, 1), fov=40, margin=1.0, height=6), env=nenv(fl), ov=[st('HAPPY NEW YEAR!', t, .05, size=96, y=300, bg=RED)] + ([st('400 PEOPLE. GLITTER.', t, d * .5, size=76, y=450, bg=GOLD)] if sg > .5 else []), cap_y=1600, flash=.25 if sg < .05 else 0)
def s_halesky(t, d, G):
    sg = t / d; items = sky_glitter(t, -6, 200, 7) + character(M(T(0, 0, 0), Rz(.15 * math.sin(t * 2))), dict(HALEC, stripe=(1, .85, .3)), P_(mouth='grin', eyes='happy', larm=(2.2, .8), rarm=(2.2, .8)), t)
    return dict(items=items, cam=cam((0, 3.8, 19), (0, 3.2, 0), 40), env=env(nenv(), sky_top=(.04, .04, .12), sky_bot=(.1, .08, .2)) if False else nenv([((0, 4, 4), (1.4, 1.2, .8), 16)]), ov=[tag('MR HALE: STILL UP THERE', 300, size=70)] + ([st('BEST BIT', t, d * .45, size=130, y=450, bg=GOLD)] if sg > .45 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = town(t) + character(M(T(-1.0, 0, 2.4), Ry(.25)), dict(NAN0, stripe=(1, .85, .3)), P_(mouth='flat', eyes='tired', rarm=(1.3, .3)), t) + character(M(T(1.6, 0, 2.8), Ry(-.4)), FEN, P_(mouth='grin', eyes='happy'), t)
    items += puff((-1.0, 4.4, 2.6), t, 0, 14, .4, seed=21) + puff((1.6, 3.6, 3.0), t, 0, 14, .4, seed=22)
    return dict(items=items, cam=fc(3.0, 2.6, sg, 40, 36, 5.0, .08), env=nenv(), ov=[tag('NAN SAYS', 300, size=100), st('GLITTER TILL 2028', t, d * .3, size=90, y=450, bg=PURP)] if sg > .3 else [tag('NAN SAYS', 300, size=100)], cap_y=1600)
def s_end(t, d, G):
    sg = t / d; t0 = d * .62; b = t > t0
    items = town(t) + sky_glitter(t, 9, 120, 9) + character(M(T(0, 0, 2.4)), FEN, P_(**SNZ) if b and t - t0 < .5 else P_(mouth='grin', eyes='happy', rarm=(1.6, .3)), t) + puff((0, 3.6, 2.9), t, t0, 40, 1.4, seed=31)
    return dict(items=items, cam=fc(1.9, 2.4, sg, 40, 34, 4.4, .08), env=nenv(), ov=[st('SAY BLESS YOU', t, .05, size=100, y=300, bg=GREEN), st('IN THE COMMENTS', t, .15, size=80, y=440, bg=GOLD)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every time you sneeze, [drama] a firework goes off.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.55, 'boom', .6))),
    dict(say="[n] Hay fever season is basically a war.", fn=s_war, music=1.0, pad=.1, sfx=P((.1, 'boom', .4), (.35, 'boom', .4), (.6, 'boom', .4))),
    dict(say="[n] Grandad's allergic to Nan's cat. [flat] Their kitchen ceiling has a hole in it.", fn=s_gran, music=1.0, pad=.1, sfx=P((.2, 'boom', .5), (.5, 'thud', .4))),
    dict(say="[n] Mr Hale has a cold. [flat] Nobody sits in the front row.", fn=s_hale, music=1.0, pad=.1, sfx=P((.05, 'boom', .4), (.45, 'boom', .4), (.85, 'boom', .4))),
    dict(say="[n] Me? I'm Fen. I'm ten. [flat] My sneezes are rubbish. A tiny puff of glitter.", fn=s_me, music=1.0, pad=.15, sfx=P((.55, 'pop', .4),)),
    dict(say="[flat] Everyone calls me Sparkler.", fn=s_spark, music=1.0, pad=.15, sfx=P((.3, 'ding', .3),)),
    dict(say="[n] But on New Year's Eve, it rains. [drama] All the town's fireworks get soggy.", fn=s_rain, music=.6, pad=.1, sfx=P((.1, 'huss', .3), (.45, 'sad_trombone', .3))),
    dict(say="[n] At five to midnight, the mayor shouts: [up] everybody, sneeze!", fn=s_mayor, music=1.0, pad=.1, sfx=P((.4, 'riser', .4),)),
    dict(say="[n] Pepper. Feathers. Nan brings the cat. [drama] The rain puts every one of them out.", fn=s_try, music=1.0, pad=.1, sfx=P((.2, 'power_down', .3), (.53, 'power_down', .3), (.86, 'power_down', .3))),
    dict(say="[n] Mr Hale sneezes so hard, [flat] he goes up instead.", fn=s_hale_up, music=1.0, pad=.15, sfx=P((.35, 'boom', .6), (.45, 'whoosh', .5))),
    dict(say="[n] Ten seconds to midnight. [drama] Everybody looks at me.", fn=s_look, music=.4, pad=.15, sfx=P((.1, 'riser', .4),)),
    dict(say="[n] Grandad opens his loft. [flat] Nobody's dusted it since nineteen eighty seven.", fn=s_loft, music=.8, pad=.1, sfx=P((.35, 'door', .4),)),
    dict(say="[drama] Achoo. [flat] A tiny puff of glitter.", fn=s_achoo, music=.2, pad=.2, sfx=P((.3, 'pop', .5),)),
    dict(say="[n] But glitter doesn't care about rain. [up] It goes up. And up. And it doesn't stop.", fn=s_up, music=1.1, pad=.1, sfx=P((.05, 'riser', .5), (.6, 'whoosh', .4))),
    dict(say="[up] Happy New Year! [n] The whole sky sparkles. Four hundred people, covered in glitter.", fn=s_sky, music=1.2, pad=.1, sfx=P((.02, 'boom', .6), (.1, 'cheer', .6))),
    dict(say="[flat] Mr Hale's still up there. He's the best bit.", fn=s_halesky, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Nan says we'll be finding glitter till twenty twenty eight.", fn=s_nan, music=1.0, pad=.15, sfx=P((.3, 'pop', .3),)),
    dict(say="[q] Say bless you in the comments. [flat] Or I'm sneezing on you.", fn=s_end, music=1.0, pad=.3, sfx=P((.62, 'pop', .5),)),
]
