"""Short 157 — 'In this town, whoever finishes Christmas dinner last does the washing up. For the whole town.' Grandad can eat a whole turkey in four seconds; Nan swallows sprouts whole (hasn't chewed since 1972); the dog finishes his before it's even cooked. Noor (10) is the slowest eater in town history: one pea a minute. So every Christmas she washes up four thousand plates in the town square, and it takes till March. This year Mum got up at five to cook for everyone; the whole town ate it in four seconds (a new record). Mum asks 'how was it?' Nobody knows, nobody tasted it. Everyone looks at Noor, still on her first potato: 'Mum, this gravy is the best thing I've ever tasted. The carrots are a bit burnt, though.' Mum cries, good crying. The mayor tries eating slowly, then Grandad, then the whole town; dinner lasts till Boxing Day, nobody does the washing up, nobody cares. Now the last one to finish gets seconds: Grandad's still on his first sprout. 'Are you the fastest or the slowest at your table?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge, dog
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v109 import MAYOR
from v132 import square
from v145 import fc, nt
from v139 import tears
from lib4 import turkey, roasties, gravy, pudding

OUTFILE = 'Short 157 - Last To Finish Washes Up.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1570; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'four seconds.': '4 seconds.', 'nineteen seventy two.': '1972.', 'One pea': '1 pea', 'four thousand': '4,000', 'at five': 'at 5'}
HIGHLIGHT = ['last', 'washing', 'up.', 'town.', 'turkey', 'seconds.', 'sprouts', 'chewed', 'dog', 'cooked.', 'noor.', 'slowest', 'pea', 'plates.', 'march.', 'mum', 'record.',
             'tasted', 'potato.', 'gravy', 'carrots', 'cried.', 'good', 'slowly.', 'boxing', 'cared.', 'seconds.', 'sprout.', 'fastest', 'slowest']

L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
APRON = dict(MUM0, stripe=WHITE)
NOOR = dict(skin=SKIN3, shirt=hexc('2e9a5a'), sleeve=hexc('2e9a5a'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('1a1210'), 'bun'), scale=.8, seed=1571)
SHIRTS = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b']
def folk(i):
    r = random.Random(1575 + i); h = r.choice([('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('888888', 'bun')])
    return dict(skin=r.choice([SKIN, SKIN2, SKIN3, YELLOW]), shirt=hexc(r.choice(SHIRTS)), pants=hexc(r.choice(['2f3a4a', '3a3a3a', '5a4a3a', '1e3a6e'])), hair=(hexc(h[0]), h[1]), seed=1575 + i, scale=r.uniform(.9, 1.0),
                hat=('santa', hexc('d42a2a')) if i % 3 == 0 else None)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)

TOP = 3.2  # table top height
def tbl(x0, x1, z=0.0, d=3.0): return [box(M(T((x0 + x1) / 2, 3.0, z), S(x1 - x0, .35, d)), hexc('8a5a3a'), 0, .1), box(M(T((x0 + x1) / 2, 3.2, z), S(x1 - x0 + .1, .04, d + .1)), hexc('f4f0e6'), 0, 0)] + \
    [box(M(T(x, 1.4, z + q * (d / 2 - .4)), S(.4, 2.8, .4)), hexc('6b4430')) for x in (x0 + .4, x1 - .4) for q in (-1, 1)]
def food(x, z, k=1.0, kind='dinner'):
    """plate at (x, z) on the table, k = how much is left (0 = empty)"""
    o = [cyl(M(T(x, TOP + .08, z), S(1.5, .06, 1.5)), WHITE, .05)]
    if k <= 0: return o
    o += [box(M(T(x - .35, TOP + .25, z + .1), S(.55 * k, .3 * k, .45 * k)), hexc('e2a74a'), 0, .15), box(M(T(x + .3, TOP + .22, z - .15), S(.6 * k, .25 * k, .5 * k)), hexc('d8c8b0'), 0, .1)]
    o += [ball(M(T(x + .2 + .22 * (i % 3), TOP + .25, z + .35 + .15 * (i // 3)), S(.18)), hexc('5aa83e')) for i in range(int(6 * k))]
    o += [box(M(T(x - .3 + .12 * i, TOP + .18, z - .4), Ry(.3 * i), S(.1, .1, .45)), hexc('f07a20')) for i in range(int(3 * k))]
    return o
def diner(x, sty, pose, t, z=-1.6, yaw=0.0):
    lift = 1.0 + (1.0 - sty.get('scale', 1.0)) * 3.5
    return character(M(T(x, lift, z), Ry(yaw)), sty, dict(SIT, **pose), t)
def fork(h): return [box(M(h, T(0, -.1, .55), S(.08, .08, .8)), hexc('c4cad4'), .3, 0), ball(M(h, T(0, -.1, 1.0), S(.18)), hexc('5aa83e'))]
def fork_e(h): return [box(M(h, T(0, -.1, .55), S(.08, .08, .8)), hexc('c4cad4'), .3, 0)]
def fork_pot(h): return [box(M(h, T(0, -.1, .55), S(.08, .08, .8)), hexc('c4cad4'), .3, 0), box(M(h, T(0, -.1, 1.0), S(.4, .35, .35)), hexc('e2a74a'), 0, .15)]
def eat(t, fast=True, sp=9.0):
    """arm going plate to mouth"""
    k = abs(math.sin(t * sp)) if fast else .5 + .5 * math.sin(t * 1.2)
    return dict(rarm=(lerp(.9, 2.3, k), .2), larm=(.9, .25), mouth='open' if k > .6 else 'grin', eyes='happy')
def tcam(xs, sg, a=40, b=36, h=4.4, m=1.2): return frame_cam([(x, 1.2, -1.0) for x in xs], (0, .42, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h * 1.2)
def stack(x, z, n, col=WHITE):
    return [cyl(M(T(x, .12 + i * .16, z), S(1.4, .07, 1.4)), col if i % 2 else hexc('e8eef6'), .05) for i in range(n)]
def sink(x, z, t):
    o = [box(M(T(x, 1.6, z), S(3.6, 3.2, 2.2)), hexc('c0c4cc'), .1, .1), box(M(T(x, 3.22, z), S(3.0, .1, 1.6)), hexc('6a8ab0'), .3, 0)]
    return o + [ball(M(T(x - 1.1 + .45 * i, 3.35 + .15 * math.sin(t * 3 + i), z - .2 + .2 * (i % 2)), S(.32)), WHITE, .25) for i in range(6)]

def s_hook(t, d, G):
    sg = t / d; items = lounge(t) + tbl(-5.2, 5.2)
    xs = (-3.6, -1.2, 1.2, 3.6)
    for i, (x, s) in enumerate(zip(xs, (DAD0, NAN0, GRAN, MUM0))):
        items += diner(x, s, eat(t + i * .3), t) + food(x, -.3, max(0, 1 - sg * 2.2 - i * .1))
    return dict(items=items, cam=tcam(xs, sg), env=lenv(), ov=[st('LAST ONE TO FINISH', t, .1, size=84, y=290, rot=-3)] + ([st('WASHES UP. FOR EVERYONE.', t, d * .5, size=66, y=430, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; k = min(1, max(0, (sg - .2) / .5))
    items = lounge(t) + tbl(-2.6, 2.6) + diner(0, GRAN, eat(t, sp=14) if k < 1 else dict(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(.6, .3)), t) + turkey(M(T(0, TOP + .05, .1), S(.8)), eaten=k)
    return dict(items=items, cam=tcam((-1.4, 1.4), sg, 40, 36, 4.0), env=lenv(), ov=[tag('GRANDAD', 300, size=100)] + ([st('A WHOLE TURKEY: 4 SECONDS', t, d * .7, size=62, y=450, bg=(200, 150, 30))] if k >= 1 else []), cap_y=1600, shake=.03 if k < 1 and sg > .2 else 0)
def s_nan(t, d, G):
    sg = t / d; items = lounge(t) + tbl(-2.6, 2.6) + diner(0, NAN0, dict(mouth='open', eyes='closed', larm=(.6, .3), rarm=(.6, .3), hpitch=-.25), t)
    for i in range(4):
        k = (t * 1.6 + i * .25) % 1; items += [ball(M(T(lerp(-.6, 0, k), lerp(TOP + .3, 5.6, k) - 1.2 * k * k, lerp(.2, -1.1, k)), S(.3)), hexc('5aa83e'))]
    return dict(items=items, cam=tcam((-1.4, 1.4), sg, 40, 36, 4.0), env=lenv(), ov=[tag('NAN', 300, size=100)] + ([st('NOT CHEWED SINCE 1972', t, d * .45, size=70, y=450, bg=(60, 160, 90))] if sg > .45 else []), cap_y=1600)
def s_dog(t, d, G):
    sg = t / d; items = lounge(t) + dog(M(T(0, 0, 2.6), Ry(.3)), t, wag=1.0) + [cyl(M(T(1.6, .1, 3.0), S(1.2, .2, 1.2)), hexc('d42a2a'), .1)]
    items += character(M(T(-2.4, 0, 1.4), Ry(.5)), APRON, dict(mouth='shock' if sg > .4 else 'smile', eyes='wide' if sg > .4 else 'happy', larm=(.1, .05), rarm=(1.4, .3), rprop=lambda h: turkey(M(h, T(0, -.4, .8), S(.4)))), t)
    return dict(items=items, cam=fc(2.4, 2.2, sg, 40, 36, 4.4, .1), env=lenv(), ov=[tag('THE DOG', 300, size=100)] + ([st('BEFORE IT WAS COOKED', t, d * .4, size=70, y=450, bg=(200, 40, 40))] if sg > .4 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; up = .5 + .5 * math.sin(t * .9)
    items = lounge(t) + tbl(-2.4, 2.4) + diner(0, NOOR, dict(mouth='smile', eyes='happy', larm=(.9, .25), rarm=(lerp(.9, 1.6, up), .2), rprop=fork), t) + food(0, -.3, 1.0)
    return dict(items=items, cam=tcam((-1.2, 1.2), sg, 40, 36, 3.6), env=lenv(), ov=[tag('NOOR, 10', 300, size=100)] + ([st('SLOWEST IN TOWN HISTORY', t, d * .35, size=66, y=450, bg=(40, 120, 220))] if sg > .35 else []) + ([st('1 PEA A MINUTE', t, d * .7, size=90, y=590, bg=(60, 160, 90))] if sg > .7 else []), cap_y=1600)
def s_wash(t, d, G):
    sg = t / d; items = square(t, False, False) + sink(0, 3.0, t)
    for i, (x, z, n) in enumerate(((-4.2, 2.0, 40), (-5.8, .5, 55), (4.0, 2.2, 48), (5.6, .2, 60), (-2.8, -1.0, 30), (2.6, -1.2, 35))): items += stack(x, z, n)
    items += character(M(T(0, 0, 4.6)), NOOR, dict(mouth='flat', eyes='tired', larm=(1.0, .2 + .2 * math.sin(t * 8)), rarm=(1.0, .2 - .2 * math.sin(t * 8))), t)
    return dict(items=items, cam=cam((0, 7.5, 20), (0, 4.6, 1), 46), env=day_env(), ov=[st('4,000 PLATES', t, .05, size=110, y=300, bg=(40, 120, 220))] + ([tag('IT TAKES TILL MARCH', 450, size=82)] if sg > .55 else []), cap_y=1600)
def s_mum(t, d, G):
    sg = t / d; dark = sg < .45
    items = lounge(t) + character(M(T(0, 0, 2.6)), APRON, dict(mouth='smile', eyes='tired' if dark else 'happy', larm=(.1, .05), rarm=(1.4, .3), rprop=lambda h: turkey(M(h, T(0, -.4, .8), S(.45)))), t)
    e = env(lenv(), sun_col=(.3, .3, .45), amb_sky=(.3, .3, .42)) if dark else lenv()
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 36, 4.8, .1), env=e, ov=[(ui.stamp('5:00 AM', bg=(20, 20, 30), fg=(255, 210, 60), size=110, rot=0), 540, 300)] + ([st('COOKING FOR EVERYONE', t, d * .45, size=72, y=450, bg=(200, 40, 40))] if not dark else []), cap_y=1600)
def s_town(t, d, G):
    sg = t / d; items = square(t, False, False)
    xs = [(-6 + 2.4 * i) for i in range(6)]
    for r, z in enumerate((-1.6, -6.0)):
        items += tbl(-7.4, 7.4, z + 1.6)
        for i, x in enumerate(xs):
            sty = (NOOR if (r == 0 and i == 2) else folk(i + r * 6))
            fast = sty is not NOOR
            items += diner(x + r * .8, sty, eat(t + i * .2) if fast else dict(mouth='smile', eyes='happy', larm=(.9, .25), rarm=(1.2, .2), rprop=fork_pot), t, z=z)
            items += food(x + r * .8, z + 1.3, 1.0 if not fast else max(0, 1 - sg * 2.5))
    return dict(items=items, cam=cam((0, 9.0, 18), (0, 3.6, -2.5), 44), env=day_env(), ov=[st('THE WHOLE TOWN', t, .05, size=96, y=300, bg=(40, 120, 220))] + ([st('4 SECONDS. NEW RECORD.', t, d * .5, size=70, y=440)] if sg > .5 else []), cap_y=1600, shake=.03 if sg < .45 else 0)
def s_how(t, d, G):
    sg = t / d; b = sg > .45; items = lounge(t) + tbl(-4.0, 4.0)
    xs = (-2.6, 0, 2.6)
    for i, (x, s) in enumerate(zip(xs, (DAD0, GRAN, NAN0))): items += diner(x, s, dict(mouth='flat', eyes='wide' if b else 'happy', larm=(.6, .3), rarm=(.6, .3), hyaw=.3 * math.sin(t * 2 + i) if b else 0), t) + food(x, -.3, 0)
    items += character(M(T(4.6, 0, 1.4), Ry(-.7)), APRON, dict(mouth='open', talk=1 if not b else 0, eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=tcam((-3.0, 4.4), sg, 40, 36, 4.4), env=lenv(), ov=[tag('"HOW WAS IT?"', 300, size=100)] + ([st('NOBODY TASTED IT', t, d * .5, size=84, y=450)] if b else []), cap_y=1600)
def s_look(t, d, G):
    sg = t / d; items = lounge(t) + tbl(-4.0, 4.0)
    for i, (x, s) in enumerate(zip((-2.6, 2.6), (DAD0, GRAN))): items += diner(x, s, dict(mouth='flat', eyes='wide', larm=(.6, .3), rarm=(.6, .3), hyaw=-.7 * (1 if x > 0 else -1)), t) + food(x, -.3, 0)
    items += diner(0, NOOR, dict(mouth='smile', eyes='happy', larm=(.9, .25), rarm=(1.3, .2), rprop=fork_pot), t) + food(0, -.3, .9)
    return dict(items=items, cam=tcam((-2.6, 2.6), sg, 40, 34, 4.0), env=lenv(), ov=[tag('EVERYONE LOOKS AT ME', 300, size=64)] + ([st('STILL ON MY FIRST POTATO', t, d * .45, size=66, y=450, bg=(200, 150, 30))] if sg > .45 else []), cap_y=1600)
def s_say(t, d, G):
    sg = t / d; items = lounge(t) + tbl(-3.0, 3.0) + diner(-1.2, NOOR, dict(mouth='open', talk=1, eyes='happy', larm=(.6, .3), rarm=(.9, .2), rprop=fork_e), t) + food(-1.2, -.3, .8)
    items += character(M(T(2.4, 0, -1.2), Ry(-.5)), APRON, dict(mouth='shock' if sg > .2 else 'smile', eyes='wide', larm=(.1, .05), rarm=(.1, .05)), t)
    q = [(ui.stamp('"BEST GRAVY EVER."', bg=(255, 252, 235), fg=(20, 20, 20), size=76, rot=0), 540, 300, 1.0, pop(t, .1))]
    q += [(ui.stamp('"CARROTS: BIT BURNT."', bg=(255, 252, 235), fg=(20, 20, 20), size=66, rot=0), 540, 430, 1.0, pop(t, d * .6))] if sg > .6 else []
    return dict(items=items, cam=tcam((-1.6, 3.0), sg, 40, 36, 4.4), env=lenv(), ov=q, cap_y=1600)
def s_cry(t, d, G):
    sg = t / d; c = fc(1.3, 2.6, sg, 40, 34, 4.4, .1)
    items = lounge(t) + character(M(T(0, 0, 2.6)), APRON, dict(mouth='grin', eyes='closed', larm=(.1, .05), rarm=(.1, .05), hpitch=.1), t)
    items += [ball(M(T(q * .45, 4.3 - .9 * ((t * 1.3 + i * .33) % 1), 3.3), S(.14, .2, .14)), hexc('7ac0ff'), .6) for q in (-1, 1) for i in range(3)]
    return dict(items=items, cam=c, env=lenv(), ov=[st('MUM CRIED', t, .05, size=110, y=300, bg=(40, 120, 220))] + ([tag('GOOD CRYING', 450, size=96)] if sg > .5 else []) , cap_y=1600)
def s_slow(t, d, G):
    sg = t / d; n = 1 + int(sg * 3.2); items = square(t, False, False) + tbl(-6.0, 6.0, 0)
    for i, (x, s) in enumerate(zip((0, -2.8, 2.8, -5.0, 5.0), (MAYOR, GRAN, folk(3), folk(4), folk(5)))):
        slow = i < n
        items += diner(x, s, dict(mouth='smile' if slow else 'open', eyes='closed' if slow else 'happy', larm=(.9, .25), rarm=(lerp(.9, 1.8, .5 + .5 * math.sin(t * (1.0 if slow else 9))), .2), rprop=fork), t) + food(x, -.3, .8)
    return dict(items=items, cam=tcam((-5.0, 5.0), sg, 40, 36, 4.4), env=day_env(), ov=[st('SLOWLY', t, .05, size=130, y=300, bg=(60, 160, 90))] + ([tag('THE WHOLE TOWN', 450, size=90)] if sg > .65 else []), cap_y=1600)
def s_boxing(t, d, G):
    sg = t / d; items = square(t, True, False) + tbl(-6.0, 6.0, 0)
    for i, (x, s) in enumerate(zip((-4.2, -1.4, 1.4, 4.2), (folk(1), NOOR, GRAN, MUM0))):
        items += diner(x, s, dict(mouth='grin', eyes='happy', larm=(.9, .25), rarm=(1.2 + .4 * math.sin(t * 1.2 + i), .2), rprop=fork), t) + food(x, -.3, .5)
    return dict(items=items, cam=tcam((-4.2, 4.2), sg, 40, 36, 4.4), env=nt(), ov=[st('BOXING DAY', t, .05, size=110, y=300, bg=(20, 20, 30))] + ([tag('NOBODY WASHED UP', 450, size=86)] if sg > .45 else []), cap_y=1600)
def s_now(t, d, G):
    sg = t / d; b = sg > .45; items = lounge(t) + tbl(-3.0, 3.0)
    if not b: items += diner(0, NOOR, dict(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(2.0, .3)), t) + pudding(M(T(0, TOP + .05, -.2), S(.6)))
    else: items += diner(0, GRAN, dict(mouth='smile', eyes='closed', larm=(.9, .25), rarm=(1.5, .2), rprop=fork), t) + food(0, -.3, .9)
    return dict(items=items, cam=tcam((-1.4, 1.4), sg, 40, 36, 4.0), env=lenv(), ov=([st('LAST ONE GETS SECONDS', t, .05, size=78, y=300, bg=(60, 160, 90))] if not b else [tag('GRANDAD', 300, size=100), st('STILL ON SPROUT No.1', t, d * .5, size=76, y=450, bg=(200, 150, 30))]), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = lounge(t) + tbl(-4.6, 4.6)
    for i, (x, s) in enumerate(zip((-3.2, 0, 3.2), (DAD0, NOOR, NAN0))): items += diner(x, s, dict(mouth='grin', eyes='happy', larm=(.9, .25), rarm=(1.4, .2), rprop=fork), t) + food(x, -.3, .6)
    return dict(items=items, cam=tcam((-3.2, 3.2), sg, 40, 37, 4.4), env=lenv(), ov=[tag('FASTEST OR SLOWEST', 280, size=76, dark=True), tag('AT YOUR TABLE?', 380, size=76, dark=True)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whoever finishes Christmas dinner last does the washing up. [flat] For the whole town.", fn=s_hook, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .6))),
    dict(say="[n] Grandad can eat a whole turkey. [flat] In four seconds.", fn=s_gran, music=1.0, pad=.3, sfx=P((.2, 'scratch', .4), (.7, 'ding', .5))),
    dict(say="[n] Nan swallows sprouts whole. [flat] She hasn't chewed since nineteen seventy two.", fn=s_nan, music=1.0, pad=.3, sfx=P((.1, 'pop', .3), (.35, 'pop', .3), (.6, 'pop', .3))),
    dict(say="[n] The dog finishes his before it's even cooked.", fn=s_dog, music=1.0, pad=.3, sfx=P((.4, 'sad_trombone', .3),)),
    dict(say="[up] Me? I'm Noor. I'm ten. [n] The slowest eater in town history. [flat] One pea a minute.", fn=s_me, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.7, 'ding', .4))),
    dict(say="[n] So every Christmas, I wash up four thousand plates. [flat] In the town square. It takes till March.", fn=s_wash, music=.8, pad=.35, sfx=P((.02, 'boom', .5), (.55, 'sad_trombone', .3))),
    dict(say="[drama] But this year, Mum got up at five to cook. [n] For everyone.", fn=s_mum, music=.8, pad=.3, sfx=P((.02, 'ding', .3), (.45, 'riser', .4))),
    dict(say="[n] The whole town ate it in four seconds. [flat] A new record.", fn=s_town, music=1.1, pad=.3, sfx=P((.02, 'scratch', .5), (.5, 'cheer', .4))),
    dict(say="[q] Then Mum asked, how was it? [flat] Nobody knew. Nobody had tasted it.", fn=s_how, music=.5, pad=.4, sfx=P((.5, 'power_down', .3),)),
    dict(say="[n] Then everyone looked at me. [flat] Still on my first potato.", fn=s_look, music=.5, pad=.35, sfx=P((.02, 'whoosh', .4), (.45, 'ding', .4))),
    dict(say="[n] I said, Mum, this gravy is the best thing I've ever tasted. [flat] The carrots are a bit burnt, though.", fn=s_say, music=.6, pad=.35, sfx=P((.6, 'pop', .4),)),
    dict(say="[sad] Mum cried. [n] Good crying.", fn=s_cry, music=.9, pad=.4, sfx=P((.5, 'ding', .3),)),
    dict(say="[n] So the mayor tried eating slowly. Then Grandad. [up] Then the whole town.", fn=s_slow, music=1.0, pad=.3, sfx=P((.3, 'pop', .4), (.55, 'pop', .4), (.75, 'cheer', .4))),
    dict(say="[n] Dinner lasted till Boxing Day. [flat] Nobody did the washing up. Nobody cared.", fn=s_boxing, music=1.0, pad=.35, sfx=P((.02, 'ding', .4), (.5, 'cheer', .3))),
    dict(say="[n] Now, the last one to finish gets seconds. [flat] Grandad's still on his first sprout.", fn=s_now, music=1.0, pad=.35, sfx=P((.02, 'cash', .4), (.5, 'whoosh', .4))),
    dict(say="[q] Are you the fastest or the slowest at your table?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5),)),
]
