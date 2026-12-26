"""Short 172 — 'In this town, when it's cold, everything you say freezes in the air. As big ice letters. And it stays there until spring.' Dad said 'oops' in 2019 when he reversed into the bin: it's still on the drive, the birds sit on it. Every Thursday Nan's gossip blocks the pavement. Mr Hale talks so much the playground is full of ice by break. Juno (10): her words come out warm and melt in a second; nobody's ever kept a word she's said. Boxing Day is the coldest day ever and the whole family comes round: 'lovely', 'thank you', 'haven't you grown'; by lunch the lounge is full and Grandad's stuck behind 'is that the time?'. The whole street gets blocked, the bin lorry crashes into a frozen MERRY CHRISTMAS, the mayor's speech freezes over the town hall. Mum: 'Juno. Talk.' She talks all the way down the street and her warm words melt everything. Behind Nan's shed there's one word left, the oldest in town: Grandad said it once, in 1974, very quietly. She melts the snow round it: I LOVE YOU. Nan reads it: 'Took you long enough.' Now she makes him say it every morning; her garden's full. 'What would your frozen words say?' ~70s story."""
import math, random, functools
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge, lounge_env
from v17 import HALE
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env, to_screen
from v96 import lorry, wbin
from v104 import hall
from v109 import MAYOR
from v126 import street as street126
from v143 import shed
from v145 import fc
from v150 import folk
from v162 import robin
from v166 import school

OUTFILE = 'Short 172 - Frozen Words.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1720; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'twenty nineteen.': '2019.', 'nineteen seventy four.': '1974.'}
HIGHLIGHT = ['cold', 'freezes', 'ice', 'spring', 'oops', 'bin', 'birds', 'gossip', 'pavement', 'hale', 'break', 'juno', 'warm', 'melt', 'kept', 'boxing', 'coldest',
             'lovely', 'thank', 'grown', 'full', 'time', 'blocked', 'lorry', 'merry', 'christmas', 'mayor', 'hall', 'talk', 'everything', 'shed', 'oldest', 'once',
             'quietly', 'love', 'enough', 'morning', 'frozen']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
JUNO = dict(skin=SKIN2, shirt=hexc('ff8a2a'), sleeve=hexc('ff8a2a'), stripe=WHITE, pants=hexc('2f3a5a'), hair=(hexc('2a1a12'), 'bun'), hat=('beanie', hexc('d42a2a')), scale=.8, seed=1721)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); ICEB = (60, 150, 230)
ICE = (.55, .78, 1.0)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
TALK = dict(mouth='open', talk=1)

# ---------- ice words ----------
@functools.lru_cache(maxsize=512)
def ice_img(txt, size, warm=False):
    fill, stroke = ((255, 214, 140), (170, 70, 20)) if warm else ((236, 249, 255), (30, 90, 170))
    return ui.outlined_text(txt, size=size, fill=fill, stroke=stroke, sw=max(4, size // 9), maxw=1060, shadow=False)
def wwidth(txt, h): return .62 * h * len(txt) + .6
def iceword(txt, x, y, z, h=1.4, melt=0.0, yaw=0.0, warm=False, t=0.0):
    """ice slab spelling txt; feet of the slab at (x, y, z). melt 0..1 shrinks it into a puddle"""
    k = max(0.0, 1 - melt)
    w = wwidth(txt, h); m = M(T(x, y, z), Ry(yaw)); o = []
    if k > 0.02:
        col = (1.0, .82, .55) if warm else ICE
        o.append(box(M(m, T(0, (h + .3) * k / 2, 0), S(w * (.6 + .4 * k), (h + .3) * k, .55)), col, .25, .15))
        o.append(box(M(m, T(0, (h + .3) * k - .05, 0), S(w * (.6 + .4 * k) - .2, .12, .6)), (.92, .97, 1.0), .5, .04))
    if melt > 0:
        r = random.Random(len(txt) + int(x * 10))
        o.append(cyl(M(m, T(0, .02, .3), S(w * .5 * min(1, melt * 1.5), .02, .9)), (.55, .75, .95), .3))
        if k > 0.02: o += [ball(M(m, T(r.uniform(-w / 2, w / 2), ((h + .3) * k) * (1 - ((t * 1.3 + r.random()) % 1)), .3), S(.12)), (.7, .85, 1), .4) for _ in range(4)]
    return o
def ice_ov(c, txt, x, y, z, h=1.4, melt=0.0, yaw=0.0, warm=False):
    k = max(0.0, 1 - melt); a = max(0.0, min(1.0, 1 - melt * 1.6))
    if a <= 0: return []
    w = wwidth(txt, h) * (.6 + .4 * k); cy = y + (h + .3) * k / 2; dx, dz = math.cos(yaw) * w / 2, -math.sin(yaw) * w / 2
    fz = (math.sin(yaw) * .3, 0, math.cos(yaw) * .3)
    p1 = to_screen(c, (x - dx + fz[0], cy, z - dz + fz[2])); p2 = to_screen(c, (x + dx + fz[0], cy, z + dz + fz[2]))
    px = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
    size = int(max(20, min(210, .86 * px / (.6 * max(1, len(txt))))) // 6 * 6)
    cx, cyy = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    if not (-200 < cx < 1280 and -100 < cyy < 2020): return []
    return [(ice_img(txt, size, warm), cx, cyy, a, 1.0)]
def words(c, ws, t=0.0):
    """ws: list of (txt, x, y, z, h[, melt[, warm]]) -> items, overlays (far ones drawn first)"""
    it, ov = [], []
    for wd in sorted(ws, key=lambda q: q[3]):
        txt, x, y, z, h = wd[:5]; melt = wd[5] if len(wd) > 5 else 0.0; warm = wd[6] if len(wd) > 6 else False
        it += iceword(txt, x, y, z, h, melt, warm=warm, t=t); ov += ice_ov(c, txt, x, y, z, h, melt, warm=warm)
    return it, ov
def grow(t, t0, dur=.3): return max(0.0, min(1.0, (t - t0) / dur))
def steam(x, y, z, t, n=6, s=1.0):
    return [ball(M(T(x + .4 * math.sin(i * 2.1 + t * 3), y + ((t * .9 + i / n) % 1) * 2.0 * s, z), S(.25 + .35 * ((t * .9 + i / n) % 1))), (.96, .96, .98), .2) for i in range(n)]

def street(t, n=14): return street126(t, n=n)
def denv(): return day_env()
def lenv(): return lounge_env(0)
def ground_snow(): return ground(hexc('e8eef6'))
def garden(t, n=10): return ground_snow() + snow(t, (0, 0, 0), n, 16) + [box(M(T(0, 1.2, -9), S(34, 2.4, .25)), hexc('8a6a4a'), 0, .03)] + [box(M(T(x, 1.4, -8.8), S(.3, 2.8, .3)), hexc('6a4a2a')) for x in range(-16, 17, 4)]
def playground(t): return ground(hexc('8a8f98')) + school(0, -16) + snow(t, (0, 0, 0), 10, 18) + [box(M(T(x, .02, z), S(3, .02, .2)), (.95, .9, .3), .1, 0) for x, z in ((-5, -2), (5, -2), (-5, -6), (5, -6))]
def r(sg, a, b): return max(0.0, min(1.0, (sg - a) / (b - a)))

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; t0 = d * .4; items = street(t)
    items += character(M(T(-1.6, 0, 1.6), Ry(.4)), folk(1), P_(**TALK, eyes='happy', rarm=(1.2, .3)) if sg < .55 else P_(mouth='shock', eyes='wide'), t)
    items += character(M(T(1.8, 0, 1.4), Ry(-.4)), folk(2), P_(mouth='smile', eyes='happy') if sg < .55 else P_(mouth='shock', eyes='wide'), t)
    c = fc(2.8, 1.5, sg, 40, 36, 6.6, .1)
    wi, wo = words(c, [('HELLO', 0, 5.4, 2.0, 1.3 * grow(t, t0))] if t > t0 else [], t)
    ov = [st('WHEN IT\'S COLD', t, .05, size=96, y=290, rot=-3, bg=BLUE)] + ([st('WORDS FREEZE', t, t0, size=100, y=430, bg=ICEB)] if t > t0 else []) + wo
    return dict(items=items + wi, cam=c, env=denv(), ov=ov, cap_y=1640)
def s_stay(t, d, G):
    sg = t / d; items = street(t)
    items += [p for i, (x, z) in enumerate(((-4.5, 3.0), (4.2, 1.0), (0, -2.0))) for p in character(M(T(x, 0, z), Ry(-.15 * x)), folk(5 + i), P_(mouth='flat', eyes='open', walk=t * 1.2 + i), t)]
    c = frame_cam([(-6, 0, 3), (6, 0, -3)], (0, .12, 1), fov=lerp(42, 38, ease(sg)), margin=1.05, height=9)
    wi, wo = words(c, [('NICE DAY', -3.6, 5.2, 0.5, 1.2), ('MORNING', 3.8, 6.0, -1.5, 1.2), ('BRRR', -.4, 0, 4.8, 1.0), ('BUS IS LATE', 1.0, 7.8, -6, 1.3)], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[st('UNTIL SPRING', t, d * .45, size=110, y=300, bg=GREEN)] + wo if sg > .45 else wo, cap_y=1640)
def drive(t):
    return street(t) + car(-3.4, -2.0, hexc('c82a2a'), .15) + [box(M(T(0, .03, 0), S(14, .04, 10)), hexc('8a8f98'), 0, 0)]
def s_dad(t, d, G):
    sg = t / d; items = drive(t) + wbin(M(T(1.2, 0, 2.8), Rz(1.4), T(0, .2, 0)), hexc('2e7a3a'), .8)
    items += character(M(T(3.4, 0, 2.6), Ry(-.4)), DAD0, P_(mouth='shock' if sg < .6 else 'flat', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)), t)
    c = fc(3.4, 2.2, sg, 40, 36, 6.4, .1)
    wi, wo = words(c, [('OOPS', -.6, 0, 4.6, 1.7 * grow(t, d * .35))] if sg > .35 else [], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[tag('DAD, 2019', 300, size=96)] + wo, cap_y=1640)
def s_birds(t, d, G):
    sg = t / d; items = drive(t) + [p for i in range(5) for p in robin(M(T(-2.0 + i * .75, 2.05, 4.6), Ry(.3 * math.sin(i))), t, i)]
    items += character(M(T(3.4, 0, 2.6), Ry(-.4)), DAD0, P_(mouth='flat', eyes='tired'), t)
    c = fc(3.4, 2.6, sg, 40, 36, 5.4, .1)
    wi, wo = words(c, [('OOPS', -.6, 0, 4.6, 1.7)], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[st('STILL THERE', t, .1, size=110, y=300, bg=BLUE)] + wo, cap_y=1640)
def s_nan(t, d, G):
    sg = t / d; items = street(t)
    items += character(M(T(-1.5, 0, 2.0), Ry(.45)), NAN0, P_(**TALK, eyes='happy', rarm=(1.3, .4)), t) + character(M(T(1.5, 0, 2.0), Ry(-.45)), folk(8), P_(**TALK, eyes='wide', larm=(1.3, .4)), t + .5)
    c = fc(3.0, 2.0, sg, 40, 36, 7.4, .1)
    ws = [('DID YOU HEAR', 0, 5.8, 1.0, .8), ('PSST', -3.4, 0, 3.4, .7), ('NO!', 3.4, 0, 3.4, .7), ('AND THEN', 0, 7.0, .5, .8), ('WELL I NEVER', 0, 8.2, 0, .8), ('OOH', -3.4, 1.0, 3.4, .7)]
    n = 1 + int(sg * 6); wi, wo = words(c, ws[:n], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[tag("NAN'S GOSSIP", 290, size=90), st('EVERY THURSDAY', t, d * .3, size=90, y=420, bg=RED)] + wo, cap_y=1640)
def s_hale(t, d, G):
    sg = t / d; items = playground(t) + character(M(T(0, 0, 1.0)), HALE, P_(**TALK, eyes='open', rarm=(1.5, .4)), t)
    items += [p for i, x in enumerate((-3.6, 3.6)) for p in character(M(T(x, 0, 2.0), Ry(-.3 * x / 5)), dict(folk(20 + i), scale=.68), P_(mouth='shock', eyes='wide'), t)]
    c = fc(3.6, 1.6, sg, 42, 38, 7.6, .1)
    ws = [('AS I WAS SAYING', 0, 5.6, 0, .9), ('SIT DOWN', -2.6, 0, 4.4, .7), ('QUIET', 2.6, 0, 4.4, .7), ('PAGE NINE', .6, 6.9, -.5, .9), ('NO RUNNING', -.6, 8.2, -1.0, .9),
          ('HOMEWORK', -2.6, 1.0, 4.4, .7), ('TUCK IN', 2.6, 1.0, 4.4, .7), ('ANY QUESTIONS', 0, 9.5, -1.5, .9)]
    n = 1 + int(sg * len(ws)); wi, wo = words(c, ws[:n], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[tag('MR HALE', 280, size=96)] + ([st('FULL BY BREAK', t, d * .6, size=100, y=410, bg=RED)] if sg > .6 else []) + wo, cap_y=1640)
def s_me(t, d, G):
    sg = t / d; t0 = d * .55; items = street(t) + character(M(T(0, 0, 2.2)), JUNO, P_(**TALK, eyes='happy', rarm=(1.4, .4)) if sg < .8 else P_(mouth='smile', eyes='happy'), t)
    c = fc(1.6, 2.2, sg, 38, 34, 4.4, .08)
    wi, wo = words(c, [('HI!', 1.0, 4.9, 2.6, .9, r(sg, .75, .98), True)] if t > t0 else [], t)
    items += steam(1.0, 4.9, 2.6, t) if sg > .75 else []
    return dict(items=items + wi, cam=c, env=denv(), ov=[tag('JUNO, 10', 290, size=100)] + ([st('WARM WORDS', t, t0, size=100, y=420, bg=(255, 138, 31))] if t > t0 else []) + wo, cap_y=1640)
def s_melt(t, d, G):
    sg = t / d; items = street(t) + character(M(T(0, 0, 2.2)), JUNO, P_(mouth='sad', eyes='tired', hpitch=.15), t)
    c = fc(1.6, 2.2, sg, 38, 34, 4.4, .08)
    wi, wo = words(c, [('HELLO?', 1.0, 4.9, 2.6, .9, r(sg, .1, .5), True)], t)
    items += steam(1.0, 4.9, 2.6, t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[st('KEPT: 0 WORDS', t, d * .5, size=100, y=300, bg=(60, 70, 100))] + wo if sg > .5 else wo, cap_y=1640, vig=.3)
def s_boxing(t, d, G):
    sg = t / d; items = street(t, 30)
    items += [p for i, (sty, x) in enumerate(((NAN0, -4.5), (GRAN, -1.5), (folk(31), 1.5), (folk(32), 4.5))) for p in character(M(T(x, 0, 1.6), Ry(-.06 * x)), sty, P_(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t + i)]
    c = fc(5.0, 1.4, sg, 40, 36, 6.0, .1)
    return dict(items=items, cam=c, env=env(WINTER_DAY, sun_col=(.7, .8, 1.0), amb_sky=(.6, .7, .9), shadow_center=(0, 2, 0), shadow_size=30), ov=[st('BOXING DAY', t, .05, size=110, y=290, bg=RED), st('COLDEST DAY EVER', t, d * .35, size=84, y=430, bg=ICEB)], cap_y=1640)
def lroom(t): return lounge(t, tree=True)
LW = [('LOVELY', -2.6, 5.4, -1.0, 1.0), ('THANK YOU', 2.6, 6.0, -2.0, 1.0), ("HAVEN'T YOU GROWN", 0, 7.2, -4.0, 1.0)]
LW2 = [('LOVELY', -3.0, 5.6, -1.0, .9), ('THANK YOU', 2.4, 6.6, -2.0, .9), ("HAVEN'T YOU GROWN", 0, 7.8, -4.0, .9), ('MORE GRAVY', -3.4, 0, 2.0, .8), ('HOW IS SCHOOL', -3.4, 1.1, 2.0, .7), ('OOH', -3.4, 2.1, 2.0, .8), ('LOVELY', -3.4, 3.2, 2.0, .8), ('SIT DOWN', -3.4, 4.3, 2.0, .8)]
def s_lovely(t, d, G):
    sg = t / d; items = lroom(t)
    items += character(M(T(-2.8, 0, 1.0), Ry(.4)), NAN0, P_(**TALK, eyes='happy', larm=(1.3, .4)), t) + character(M(T(2.8, 0, 1.0), Ry(-.4)), folk(31), P_(**TALK, eyes='happy', rarm=(1.3, .4)), t + .4)
    items += character(M(T(0, 0, 2.6)), JUNO, P_(mouth='flat', eyes='open'), t)
    c = fc(3.4, 1.6, sg, 40, 36, 6.4, .45)
    n = min(3, 1 + int(sg * 3)); wi, wo = words(c, LW[:n], t)
    return dict(items=items + wi, cam=c, env=lenv(), ov=wo, cap_y=1640)
def s_full(t, d, G):
    sg = t / d; items = lroom(t)
    items += character(M(T(2.2, 0, 1.4), Ry(-.2)), GRAN, P_(mouth='flat', eyes='wide', hpitch=-.05, larm=(1.4, .3), rarm=(1.4, .3)), t)
    c = fc(3.6, 1.8, sg, 42, 38, 6.6, .45)
    wi, wo = words(c, LW2 + [('IS THAT', 2.2, 1.6, 3.2, 1.1), ('THE TIME?', 2.2, 0, 3.2, 1.1)], t)
    return dict(items=items + wi, cam=c, env=lenv(), ov=[tag('BY LUNCH', 280, size=100)] + wo, cap_y=1660)
SW = [('MERRY', -4.2, 6.2, -3, 1.1), ('SEE YOU', 4.4, 6.6, -4, 1.1), ('WHERE ARE THE KEYS', 0, 9.2, -8, 1.2), ('CHEERS', -4.8, 0, 1.0, 1.0), ('BYE BYE', 4.8, 0, 1.0, 1.0), ('MIND THE ICE', 0, 0, 5.0, .9), ('SORRY', 0, 7.8, -5, 1.0)]
def s_street(t, d, G):
    sg = t / d; items = street(t)
    items += [p for i, x in enumerate((-2.0, 2.0)) for p in character(M(T(x, 0, 2.6), Ry(-.1 * x)), folk(40 + i), P_(mouth='shock', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)), t)]
    c = frame_cam([(-6, 0, 3), (6, 0, -4)], (0, .12, 1), fov=lerp(42, 38, ease(sg)), margin=1.05, height=10)
    wi, wo = words(c, SW, t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[st('STREET: BLOCKED', t, .1, size=100, y=290, bg=RED)] + wo, cap_y=1640)
def s_lorry(t, d, G):
    sg = t / d; hit = sg > .5; lx = lerp(-24, -8.8, ease(r(sg, 0, .5))) if not hit else -8.8 + .15 * math.sin(t * 40) * (1 - r(sg, .5, .7))
    items = street(t) + lorry(lx, -1.0, t)
    c = frame_cam([(-3, 0, -1), (8.5, 0, -1)], (-.25, .1, 1), fov=40, margin=1.0, height=6.5)
    wi, wo = words(c, [('MERRY', 4.6, 2.0, -1.0, 1.5), ('CHRISTMAS', 4.6, 0, -1.0, 1.5)], t)
    items += [box(M(T(-.2 + .6 * i, 2 + 3 * r(sg, .5, 1) * (1 - abs(i - 2) / 3), -.5 + i * .2), Rz(t * 4 + i), S(.4)), ICE, .4, .1) for i in range(5)] if hit else []
    return dict(items=items + wi, cam=c, env=denv(), ov=[tag('BIN LORRY', 290, size=96)] + ([st('CRASH', t, d * .5, size=130, y=430, bg=RED)] if hit else []) + wo, cap_y=1640, shake=.15 if hit and sg < .7 else 0)
def s_mayor(t, d, G):
    sg = t / d; items = ground_snow() + hall(0, -9, t, lit=False) + snow(t, (0, 0, 0), 12, 18) + character(M(T(0, 0, 4.0)), MAYOR, P_(**TALK, eyes='happy', rarm=(2.3, .4)), t)
    c = frame_cam([(-7.5, 0, -4.4), (7.5, 0, -4.4), (0, 0, 4)], (0, .1, 1), fov=40, margin=1.0, height=9.5)
    ws = [('DEAR TOWN', 0, 6.8, -4.0, 1.4), ('I PROMISE', -4.4, 4.4, -4.0, 1.2), ('MORE BINS', 4.4, 4.4, -4.0, 1.2), ('VOTE FOR ME', -4.4, 1.6, -4.0, 1.1), ('THANK YOU', 4.4, 1.6, -4.0, 1.1), ('ALSO', 0, 8.8, -4.0, 1.1)]
    n = 1 + int(sg * len(ws)); wi, wo = words(c, ws[:n], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[tag('THE MAYOR', 260, size=90)] + ([st('TOWN HALL: FROZEN', t, d * .6, size=90, y=380, bg=ICEB)] if sg > .6 else []) + wo, cap_y=1640)
def s_talk(t, d, G):
    sg = t / d; items = street(t) + character(M(T(-1.6, 0, 2.0), Ry(.4)), MUM0, P_(**TALK, eyes='wide', rarm=(1.6, .5)) if sg > .3 else P_(mouth='flat', eyes='open'), t)
    items += character(M(T(1.8, 0, 2.6), Ry(-.4)), JUNO, P_(mouth='shock' if sg > .5 else 'flat', eyes='wide'), t)
    c = fc(2.6, 2.4, sg, 40, 36, 5.6, .1)
    wi, wo = words(c, [('SORRY', 0, 6.8, -6, 1.0)], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=([st('"JUNO. TALK."', t, d * .45, size=110, y=300, bg=RED)] if sg > .45 else []) + wo, cap_y=1640)
def s_walk(t, d, G):
    sg = t / d; jx = lerp(-6, 6, sg); items = street(t) + character(M(T(jx, 0, 2.6), Ry(math.pi / 2 * .6)), JUNO, P_(**TALK, eyes='happy', walk=t * 2, rarm=(1.2, .4)), t)
    items += steam(jx + .6, 4.0, 2.8, t, 8, 1.2)
    c = cam((jx * .6, 6.4, 27), (jx * .6, 4.2, 0), 42)
    ws = [(w[0], w[1], w[2], w[3], w[4], max(0.0, min(1.0, (jx - w[1] + 3.0) / 3.0))) for w in SW]
    ws += [('BLAH', jx + 1.6, 4.4, 2.8, .7, ((t * 1.6) % 1), True)]
    wi, wo = words(c, ws, t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[st('MELTS EVERYTHING', t, d * .4, size=96, y=290, bg=(255, 138, 31))] + wo if sg > .4 else wo, cap_y=1640)
def mound(x, z, k): return [ball(M(T(x, 0, z), S(3.2 * k + .01, 2.4 * k + .01, 1.6 * k + .01)), hexc('cfdcec'), 0)] if k > .03 else []
def s_shed(t, d, G):
    sg = t / d; items = garden(t) + shed(-2.6, -4.0) + mound(3.4, -2.0, 1.0)
    items += [box(M(T(3.4, 1.8, -.4), Rz(.785), S(.25)), (1, 1, 1), 1.0 if int(t * 4) % 2 else .3, 0)]
    items += character(M(T(-.2, 0, 2.6), Ry(.3)), JUNO, P_(mouth='flat', eyes='wide', hyaw=.4), t)
    c = fc(4.0, 0, sg, 40, 36, 5.8, .1)
    return dict(items=items, cam=c, env=denv(), ov=[tag("BEHIND NAN'S SHED", 290, size=86)] + ([st('THE OLDEST WORD', t, d * .45, size=96, y=420, bg=ICEB)] if sg > .45 else []), cap_y=1640)
def s_1974(t, d, G):
    sg = t / d; items = garden(t) + shed(-2.6, -4.0) + character(M(T(0, 0, 2.2)), GRAN, P_(mouth='smile', eyes='closed' if sg > .5 else 'happy', rarm=(2.6, .2), hpitch=.15), t)
    c = fc(1.8, 2.2, sg, 38, 34, 5.0, .08)
    return dict(items=items, cam=c, env=env(WINTER_DAY, sun_col=(1.0, .85, .6), amb_sky=(.8, .7, .55), shadow_center=(0, 2, 0), shadow_size=30), ov=[tag('GRANDAD, 1974', 290, size=96)] + ([st('VERY QUIETLY', t, d * .55, size=100, y=420, bg=(120, 70, 30))] if sg > .55 else []), cap_y=1640, vig=.3)
def s_reveal(t, d, G):
    sg = t / d; k = 1 - r(sg, .05, .55); items = garden(t) + shed(-2.6, -4.0) + mound(2.6, -2.6, k)
    items += character(M(T(-2.2, 0, 2.4), Ry(.5)), JUNO, P_(**TALK, eyes='happy'), t) + steam(-1.4, 3.6, 2.6, t, 8)
    c = fc(3.2, 0, sg, 40, 36, 4.6, .1)
    wi, wo = words(c, [('I LOVE YOU', 2.6, 0, -2.6, 1.2)] if sg > .5 else [], t)
    if sg <= .5: wi = iceword('I LOVE YOU', 2.6, 0, -2.6, 1.2)
    return dict(items=items + wi, cam=c, env=denv(), ov=wo + ([st('SINCE 1974', t, d * .6, size=96, y=300, bg=RED)] if sg > .6 else []), cap_y=1640)
def s_read(t, d, G):
    sg = t / d; items = garden(t) + shed(-2.6, -5.0)
    items += character(M(T(-1.5, 0, 2.2), Ry(.4)), NAN0, P_(mouth='flat', eyes='open', larm=(1.0, -.3), rarm=(1.0, -.3)) if sg < .4 else P_(mouth='smile', eyes='happy', larm=(1.0, -.3), rarm=(1.0, -.3)), t)
    items += character(M(T(1.8, 0, 2.6), Ry(-.4)), GRAN, P_(mouth='grin', eyes='happy', rarm=(2.6, .2)), t)
    c = fc(2.8, 2.4, sg, 40, 36, 5.6, .1)
    wi, wo = words(c, [('I LOVE YOU', 0, 0, 4.6, .8)], t)
    return dict(items=items + wi, cam=c, env=denv(), ov=([st('"TOOK YOU', t, d * .35, size=110, y=290, bg=(150, 70, 200)), st('LONG ENOUGH."', t, d * .45, size=100, y=430, bg=(150, 70, 200))] if sg > .35 else []) + wo, cap_y=1640)
def s_garden(t, d, G):
    sg = t / d; items = garden(t) + shed(-2.6, -6.0)
    items += character(M(T(-1.6, 0, 3.4), Ry(.3)), NAN0, P_(mouth='smile', eyes='happy'), t) + character(M(T(1.6, 0, 3.4), Ry(-.3)), GRAN, P_(**TALK, eyes='happy', larm=(1.2, .3)), t)
    c = fc(2.8, 3.4, sg, 40, 36, 7.2, .1)
    pos = [(-3.0, 5.8, 0), (3.0, 5.8, 0), (-3.0, 7.0, -.5), (3.0, 7.0, -.5), (0, 8.3, -1), (-4.4, 0, 1.0), (4.4, 0, 1.0)]
    n = 4 + int(sg * 3.5); ws = [('I LOVE YOU', x, y, z, .65) for x, y, z in pos[:n]]
    wi, wo = words(c, ws, t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[tag('EVERY MORNING', 280, size=96)] + wo, cap_y=1640)
def s_end(t, d, G):
    sg = t / d; items = street(t) + character(M(T(0, 0, 2.2)), JUNO, P_(**TALK, eyes='happy', rarm=(1.4, .4)) if sg < .6 else P_(mouth='grin', eyes='happy'), t)
    c = fc(1.6, 2.2, sg, 38, 34, 4.4, .08)
    wi, wo = words(c, [('?', 1.0, 5.0, 2.6, 1.0, r(sg, .6, .95), True)], t)
    items += steam(1.0, 5.0, 2.6, t)
    return dict(items=items + wi, cam=c, env=denv(), ov=[st('WHAT WOULD YOUR', t, .05, size=96, y=290, bg=BLUE), st('FROZEN WORDS SAY?', t, .3, size=90, y=430, bg=ICEB)] + wo, cap_y=1640)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, when it's cold, [drama] everything you say freezes. [flat] In the air.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.4, 'snap', .5))),
    dict(say="[n] As big ice letters. [flat] And they stay there until spring.", fn=s_stay, music=1.0, pad=.1, sfx=P((.45, 'ding', .3),)),
    dict(say="[n] Dad said oops in twenty nineteen. When he reversed into the bin.", fn=s_dad, music=1.0, pad=.1, sfx=P((.1, 'thud', .5), (.35, 'snap', .5))),
    dict(say="[flat] It's still on the drive. The birds sit on it.", fn=s_birds, music=1.0, pad=.1, sfx=P((.3, 'pop', .3),)),
    dict(say="[n] Every Thursday, Nan's gossip blocks the pavement.", fn=s_nan, music=1.0, pad=.1, sfx=P((.2, 'snap', .3), (.4, 'snap', .3), (.6, 'snap', .3), (.8, 'snap', .3))),
    dict(say="[n] Mr Hale talks so much, [flat] the playground is full of ice by break.", fn=s_hale, music=1.0, pad=.1, sfx=P((.15, 'snap', .3), (.35, 'snap', .3), (.55, 'snap', .3), (.75, 'snap', .3))),
    dict(say="[n] Me? I'm Juno. I'm ten. [flat] My words come out warm.", fn=s_me, music=1.0, pad=.15, sfx=P((.55, 'pop', .4),)),
    dict(say="[flat] They melt in a second. Nobody's ever kept a word I've said.", fn=s_melt, music=.6, pad=.15, sfx=P((.2, 'huss', .3), (.5, 'sad_trombone', .25))),
    dict(say="[n] But on Boxing Day, it's the coldest day ever. [n] And the whole family comes round.", fn=s_boxing, music=1.0, pad=.1, sfx=P((.05, 'whoosh', .4), (.6, 'door', .4))),
    dict(say="[up] Lovely. Thank you. [n] Haven't you grown.", fn=s_lovely, music=1.0, pad=.1, sfx=P((.1, 'snap', .4), (.4, 'snap', .4), (.7, 'snap', .4))),
    dict(say="[flat] By lunch, the lounge is full. Grandad's stuck behind, is that the time?", fn=s_full, music=1.0, pad=.15, sfx=P((.5, 'thud', .3),)),
    dict(say="[n] Then the whole street gets blocked.", fn=s_street, music=1.0, pad=.1, sfx=P((.1, 'boom', .3),)),
    dict(say="[drama] The bin lorry crashes into a frozen Merry Christmas.", fn=s_lorry, music=1.1, pad=.15, sfx=P((.1, 'whoosh', .4), (.5, 'boom', .6), (.52, 'snap', .5))),
    dict(say="[n] The mayor gives a speech. [flat] It freezes over the town hall.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.2, 'snap', .3), (.4, 'snap', .3), (.6, 'snap', .3), (.8, 'snap', .3))),
    dict(say="[n] Mum looks at me. [drama] Juno. Talk.", fn=s_talk, music=.4, pad=.2, sfx=P((.45, 'riser', .4),)),
    dict(say="[up] So I talk. All the way down the street. [n] And my warm words melt everything.", fn=s_walk, music=1.1, pad=.1, sfx=P((.1, 'huss', .3), (.5, 'huss', .3), (.8, 'cheer', .3))),
    dict(say="[n] Behind Nan's shed, there's one word left. [flat] The oldest word in town.", fn=s_shed, music=.5, pad=.15, sfx=P((.45, 'ding', .3),)),
    dict(say="[n] Grandad said it once. In nineteen seventy four. [flat] Very quietly.", fn=s_1974, music=.4, pad=.15, sfx=lambda d, v: []),
    dict(say="[n] I melt the snow round it. [drama] I love you.", fn=s_reveal, music=.7, pad=.2, sfx=P((.1, 'huss', .3), (.55, 'ding', .5))),
    dict(say="[n] Nan reads it. [flat] Took you long enough.", fn=s_read, music=1.0, pad=.15, sfx=P((.35, 'pop', .3),)),
    dict(say="[n] Now she makes him say it every morning. [flat] Her garden's full.", fn=s_garden, music=1.0, pad=.15, sfx=P((.5, 'snap', .4),)),
    dict(say="[q] What would your frozen words say?", fn=s_end, music=1.0, pad=.35, sfx=P((.6, 'huss', .3),)),
]
