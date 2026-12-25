"""Short 156 — 'In this town, every snowball you throw comes back to you. On Christmas Day. At twelve o'clock.' Dad threw four hundred at the postman (spends Christmas in a fort); the postman's been waiting all year in a deckchair; Nan threw one in 1963, every Christmas it comes back, every Christmas she ducks. Asha (10) has never thrown a snowball: she's the one they all throw them at, so at twelve she's the only one outside and nothing ever comes for her. This year it snowed all December and the whole town threw everything at her. At 11:59 the whole town hides in the church (even the vicar); the sky goes white, ten thousand snowballs coming back. But a snowball only comes back if you're outside, and the only one outside is Asha: they stop right in front of her and wait. She knocks on the church door: 'Snowball fight? Me against the whole town.' Ten thousand to nil, best Christmas ever. Nan's one from 1963 finally got her. 'How many would be coming back for you?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v19 import pop
from v64 import tag, st, day_env
from v88 import POST
from v130 import VIC
from v145 import fc, street

OUTFILE = 'Short 156 - Snowballs Come Back On Christmas Day.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1560; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", "twelve o'clock.": "12 o'clock.", "twelve o'clock,": "12 o'clock,", 'four hundred': '400', 'nineteen sixty three.': '1963.', 'nineteen sixty three?': '1963?',
           'eleven fifty nine,': '11:59,', 'Ten thousand': '10,000', 'ten thousand': '10,000'}
HIGHLIGHT = ['snowball', 'snowballs', 'back', 'back.', 'christmas', 'fort.', 'postman', 'deckchair.', 'nan', 'ducks.', 'asha.', 'never', 'outside.', 'nothing', 'december.',
             'me.', 'church.', 'vicar.', 'white.', 'outside', 'waited.', 'fight?', 'nil.', 'ever.', 'got']

L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
SN = hexc('f6f9ff'); SN2 = hexc('dde6f2')
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'], hat=('beanie', hexc('2f6fd0')))
NAN0 = dict(NAN, sleeve=NAN['shirt'])
ASHA = dict(skin=SKIN3, shirt=hexc('e8642a'), sleeve=hexc('e8642a'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('1a1210'), 'long'), hat=('beanie', hexc('d42a2a')), scale=.8, seed=1561)
SHIRTS = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b']
def folk(i):
    r = random.Random(1565 + i); h = r.choice([('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('888888', 'bun')])
    return dict(skin=r.choice([SKIN, SKIN2, SKIN3, YELLOW]), shirt=hexc(r.choice(SHIRTS)), pants=hexc(r.choice(['2f3a4a', '3a3a3a', '5a4a3a', '1e3a6e'])), hair=(hexc(h[0]), h[1]), seed=1565 + i, scale=r.uniform(.9, 1.02),
                hat=('beanie', hexc(r.choice(SHIRTS))) if i % 3 == 0 else None)

def sb(x, y, z, s=.42): return [ball(M(T(x, y, z), S(s)), SN, .15)]
def fly(a, b, k, arc=2.0, s=.42):
    """snowball between world points a and b at progress k"""
    if not 0 <= k <= 1: return []
    p = [a[i] + (b[i] - a[i]) * k for i in range(3)]; p[1] += arc * 4 * k * (1 - k); return sb(*p, s=s)
def splat(x, y, z, s=1.0): return [ball(M(T(x, y, z), S(.55 * s, .45 * s, .2 * s)), SN, .1), ball(M(T(x + .3 * s, y + .25 * s, z), S(.22 * s)), SN, .1)]
def fort(x, z):
    o = []
    for r in range(3):
        for c in range(6): o.append(box(M(T(x + (c - 2.5) * 1.05 + (r % 2) * .5, .5 + r * .95, z), S(1.0, .9, 1.0)), SN if (r + c) % 2 else SN2, .05, .15))
    return o + [box(M(T(x - 3.2 + .5, 3.4, z), S(.15, 1.8, .15)), hexc('6b4430')), box(M(T(x - 2.3, 4.0, z), S(1.6, 1.0, .06)), hexc('d42a2a'), .2, 0)]
def deckchair(m):
    w = hexc('6b4430'); s1 = hexc('2f6fd0'); s2 = WHITE
    o = [box(M(m, T(q * 1.4, .9, 0), Rx(.5), S(.15, 2.2, .15)), w) for q in (-1, 1)] + [box(M(m, T(q * 1.4, .9, .6), Rx(-.6), S(.15, 2.0, .15)), w) for q in (-1, 1)]
    return o + [box(M(m, T(i * .55 - 1.1, 1.3, -.2), Rx(.45), S(.55, 2.6, .06)), s1 if i % 2 else s2, .05, 0) for i in range(5)]
def flask(h): return [cyl(M(h, T(0, -.2, .45), S(.35, .7, .35)), hexc('c0c4cc'), .3), cyl(M(h, T(0, .2, .45), S(.38, .15, .38)), hexc('d42a2a'))]
def church(t, door=0.0):
    st_ = hexc('b8b0a4'); o = [box(M(T(0, 5, -6), S(12, 10, 6)), st_, .02, .05)]
    o += [box(M(T(0, 10.4 + i * .8, -6), S(12.4 - i * 1.9, .8, 6.2)), hexc('5a6478'), .02, .03) for i in range(6)]
    o += [box(M(T(0, 15.5, -6), S(2.6, 6, 2.6)), st_, .02, .05), box(M(T(0, 19.5, -6), S(.25, 2.0, .25)), hexc('ffd23a'), .3, 0), box(M(T(0, 19.9, -6), S(1.2, .25, .25)), hexc('ffd23a'), .3, 0)]
    o += [box(M(T(q * 3.8, 6.5, -2.95), S(1.4, 2.6, .1)), (1, .85, .5), .8, 0) for q in (-1, 1)]
    o += [box(M(T(0, 2.4, -2.95), S(3.4, 4.8, .1)), hexc('2a1a10'), 0, 0)]  # doorway (dark inside)
    o += [box(M(T(-1.7, 0, -2.9), Ry(-1.4 * door), T(.85, 2.4, 0), S(1.7, 4.8, .2)), hexc('7a4a2a'), 0, .05), box(M(T(1.7, 0, -2.9), Ry(1.4 * door), T(-.85, 2.4, 0), S(1.7, 4.8, .2)), hexc('7a4a2a'), 0, .05)]
    o += snowy_ground()
    return o
def snowy_ground(): return ground(hexc('eef2f8')) + [box(M(T(x, 3, -30), S(9, 6, 6)), hexc(c), 0, .05) for x, c in ((-16, 'a85a48'), (16, '6b7a8f'), (-28, 'a3866a'), (28, '7a6b8a'))]
def sky_balls(t, k, n=140, cx=0.0, cz=0.0, top=30.0, low=6.0, seed=7):
    """the sky full of returning snowballs, falling from top to low as k goes 0..1"""
    r = random.Random(seed); o = []
    for i in range(n):
        x = cx + r.uniform(-16, 16); z = cz + r.uniform(-18, 4); y = lerp(top + r.uniform(0, 12), low + r.uniform(0, 8), k)
        o.append(ball(M(T(x, y, z), S(r.uniform(.35, .6))), SN, .15))
    return o
def cloud(t, cx, cz, n=90, r0=2.6, r1=6.5, k=1.0, seed=3, behind=False):
    """snowballs hovering round Asha, bobbing. k<1 = still arriving from above"""
    r = random.Random(seed); o = []
    for i in range(n):
        a = r.uniform(0, 6.283); rr = r.uniform(r0, r1); y = r.uniform(1.0, 8.5) + .25 * math.sin(t * 2 + i)
        x = cx + math.cos(a + .1 * t) * rr; z = cz + math.sin(a + .1 * t) * rr * .7 - 1.0
        if behind: z = cz - 1.5 - abs(math.sin(a + .1 * t)) * rr * .7
        y = lerp(y + 18, y, eout(min(1, max(0, k * 1.4 - r.uniform(0, .4)))))
        o.append(ball(M(T(x, y, z), S(r.uniform(.32, .5))), SN, .15))
    return o
def wenv(k=0.0):
    """winter day; k>0 = whited-out sky"""
    e = day_env()
    if k: e = env(e, sky_top=lerpv(e['sky_top'], (.95, .96, 1.0), k), sky_bot=lerpv(e['sky_bot'], (1, 1, 1), k), fog=lerpv(e['fog'], (.97, .98, 1), k), fog_d=lerp(e['fog_d'], .02, k))
    return e
def chc(sg, a=42, b=38): return frame_cam([(-7, 0, -1), (7, 0, -1)], (0, .12, 1), fov=lerp(a, b, ease(sg)), margin=1.25, height=19)
def clock(txt): return (ui.stamp(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=110, rot=0), 540, 300)

def s_hook(t, d, G):
    sg = t / d; items = street(t, False, 8)
    for x, s in ((-2.8, folk(1)), (0, folk(2)), (2.8, folk(3))): items += character(M(T(x, 0, 2.4), Ry(-.08 * x)), s, dict(DOWN, mouth='shock' if sg > .5 else 'flat', eyes='wide', hpitch=-.35 if sg > .5 else 0), t)
    if sg > .5: items += sky_balls(t, (sg - .5) * .5, n=50, cz=-2, top=20, low=12)
    return dict(items=items, cam=fc(2.8, 2.4, sg, 40, 36, 5.0, .1), env=wenv(), ov=[st('THROW IT = IT COMES BACK', t, .1, size=66, y=290, rot=-3)] + ([st("CHRISTMAS DAY. 12:00", t, d * .55, size=80, y=430, bg=(40, 120, 220))] if sg > .55 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; peek = .35 * math.sin(t * 3) if sg > .45 else 0
    items = street(t, False, 8) + fort(0, 3.6) + character(M(T(0, -1.5 + max(0, peek), 2.2)), DAD0, dict(DOWN, mouth='flat', eyes='wide' if sg > .45 else L), t)
    return dict(items=items, cam=fc(2.6, 3.0, sg, 40, 36, 5.0, .1), env=wenv(), ov=[tag('DAD: 400 THROWN', 300, size=90)] + ([st('CHRISTMAS IN A FORT', t, d * .45, size=76, y=450, bg=(40, 120, 220))] if sg > .45 else []), cap_y=1600)
def s_post(t, d, G):
    sg = t / d; items = street(t, False, 8) + deckchair(M(T(0, 0, 2.2)))
    items += character(M(T(0, .2, 2.5), Rx(-.15)), POST, dict(SIT, mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, .35), rprop=flask), t)
    return dict(items=items, cam=fc(2.0, 2.6, sg, 40, 36, 4.6, .1), env=wenv(), ov=[tag('THE POSTMAN', 300, size=100)] + ([st('WAITING ALL YEAR', t, d * .4, size=86, y=450, bg=(200, 150, 30))] if sg > .4 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; duck = sg > .55; k = (sg - .45) / .3
    items = street(t, False, 8) + character(M(T(0, 0, 2.6)), NAN0, dict(mouth='shock' if duck else 'smile', eyes='wide' if duck else 'happy', larm=(2.2, .4) if duck else (.1, .05), rarm=(2.2, .4) if duck else (.1, .05), jump=-1.2 if duck else 0, lean=.3 if duck else 0), t)
    items += fly((-9, 6, 2.6), (9, 4.6, 2.6), k, arc=.6, s=.5)
    return dict(items=items, cam=fc(1.6, 2.6, sg, 40, 36, 5.0, .1), env=wenv(), ov=[tag('NAN: 1 SNOWBALL. 1963.', 300, size=74)] + ([st('EVERY YEAR, SHE DUCKS', t, d * .55, size=70, y=450)] if duck else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t, False, 8) + character(M(T(0, 0, 2.6)), ASHA, dict(DOWN, mouth='flat' if sg < .55 else 'shock', eyes=L if sg < .55 else 'wide'), t)
    for i, (a, b, t0) in enumerate((((-8, 4, 4), (-.4, 3.6, 3.0), .55), ((8, 4, 4), (.5, 2.8, 3.0), .68), ((-7, 5, 6), (0, 4.2, 3.2), .8))):
        k = (sg - t0) / .12; items += fly(a, b, k, 1.0) if k < 1 else splat(*b, s=.9)
    return dict(items=items, cam=fc(1.3, 2.6, sg, 40, 35, 4.6, .1), env=wenv(), ov=[tag('ASHA, 10', 300, size=100)] + ([st('NEVER THROWN ONE', t, d * .3, size=84, y=450, bg=(40, 120, 220))] if sg > .3 else []) + ([st('ALWAYS GETS HIT', t, d * .6, size=80, y=590)] if sg > .6 else []), cap_y=1600, shake=.03 if sg > .55 else 0)
def s_alone(t, d, G):
    sg = t / d; items = street(t, False, 4) + character(M(T(0, 0, 3.0)), ASHA, dict(DOWN, mouth='sad', eyes=L, hpitch=-.3), t)
    return dict(items=items, cam=cam((0, 5.5, lerp(19, 16, ease(sg))), (0, 3.2, 1), 42), env=wenv(), ov=[clock('12:00')] + ([st('NOTHING COMES FOR ME', t, d * .45, size=70, y=450, bg=(40, 120, 220))] if sg > .45 else []), cap_y=1600, vig=.3)
def s_dec(t, d, G):
    sg = t / d; items = street(t, False, 20) + character(M(T(0, 0, 1.0)), ASHA, dict(mouth='shock', eyes='wide', larm=(2.2, .6), rarm=(2.2, .6), jump=.15 * abs(math.sin(t * 7))), t)
    for i, x in enumerate((-6.5, -3.5, 3.5, 6.5)):
        z = 5.2 + (i % 2) * 1.0; ph = (t * 1.6 + i * .37) % 1
        items += character(M(T(x, 0, z), Ry(math.atan2(-x, 1.0 - z))), folk(10 + i), dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.6 if ph < .3 else 1.2, .3)), t)
        items += fly((x, 4.5, z), (0, 3.5, 1.4), ph, 1.5)
    return dict(items=items, cam=fc(5.2, 3.2, sg, 40, 36, 4.6, .1), env=wenv(), ov=[st('ALL OF DECEMBER', t, .05, size=90, y=290, bg=(40, 120, 220))] + ([tag('THE WHOLE TOWN. AT ME.', 430, size=62, dark=True)] if sg > .5 else []), cap_y=1600)
def s_hide(t, d, G):
    sg = t / d; items = church(t, 1.0 - max(0, (sg - .75) / .2))
    for i in range(8):
        k = min(1, max(0, sg * 1.5 - i * .1)); x = (i - 3.5) * 1.4; z = lerp(4, -3.4, eout(k))
        if k < .98: items += character(M(T(x * (1 - k * .8), 0, z), Ry(math.pi)), VIC if i == 7 else folk(20 + i), dict(mouth='shock', eyes='wide', larm=(.6, .3), rarm=(.6, .3), walk=t * 3), t)
    return dict(items=items, cam=chc(sg), env=wenv(), ov=[clock('11:59')] + ([st('EVERYONE HIDES', t, d * .3, size=90, y=450)] if sg > .3 else []) + ([tag('EVEN THE VICAR', 580, size=80)] if sg > .65 else []), cap_y=1600)
def s_white(t, d, G):
    sg = t / d; items = snowy_ground() + church(t)[:0] + character(M(T(0, 0, 4.0)), ASHA, dict(DOWN, mouth='shock', eyes='wide', hpitch=-.45), t)
    items += sky_balls(t, .25 + min(.75, sg * .7), n=240, cz=0, top=30, low=10)
    return dict(items=items, cam=cam((0, 3.0, 24), (0, 6.5, 0), 50), env=wenv(min(1, sg * 1.5)), ov=[clock('12:00')] + ([st('10,000 SNOWBALLS', t, d * .3, size=92, y=450, bg=(40, 120, 220))] if sg > .3 else []), cap_y=1600, shake=.02 * sg)
def s_only(t, d, G):
    sg = t / d; items = church(t) + character(M(T(0, 0, 2.5), S(1.25)), ASHA, dict(DOWN, mouth='flat', eyes=L, hyaw=.4 * math.sin(t * 1.5)), t)
    items += sky_balls(t, 1.0, n=120, cz=2, top=34, low=12)
    return dict(items=items, cam=chc(sg), env=wenv(.6), ov=[tag('ONLY COMES BACK', 280, size=80, dark=True), tag("IF YOU'RE OUTSIDE", 380, size=80, dark=True)] + ([st('ONLY ONE OUTSIDE: ME', t, d * .5, size=74, y=510, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_wait(t, d, G):
    sg = t / d; items = street(t, False, 0) + character(M(T(0, 0, 2.0)), ASHA, dict(DOWN, mouth='open' if sg > .6 else 'shock', eyes='wide', hyaw=.3 * math.sin(t * 2)), t)
    items += cloud(t, 0, 2.0, k=min(1, sg * 1.6), behind=True, r0=1.4, r1=5.5)
    return dict(items=items, cam=fc(3.0, 2.2, sg, 42, 37, 6.0, .1), env=wenv(.3), ov=[st('THEY STOPPED', t, .1, size=100, y=290, bg=(40, 120, 220))] + ([tag('AND WAITED', 430, size=96)] if sg > .5 else []), cap_y=1600)
def s_knock(t, d, G):
    sg = t / d; dr = min(1, max(0, (sg - .35) / .2)); items = church(t, dr * .6)
    items += character(M(T(-3.6, 0, 1.2), Ry(.5)), ASHA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.0 if sg < .35 and int(t * 6) % 2 else 1.5, .4), talk=1 if sg > .45 else 0), t) + cloud(t, -4.6, 1.2, n=30, r0=1.2, r1=2.6, seed=5, behind=True)
    if dr > 0:
        for i, x in enumerate((-.8, .1, .9)): items += character(M(T(x, 0, -3.0 - i * .3), Ry(-.4)), VIC if i == 1 else folk(30 + i), dict(DOWN, mouth='shock', eyes='wide'), t)
    return dict(items=items, cam=frame_cam([(-4.5, 0, 1.2), (1.4, 0, -3.0)], (.12, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.3, height=9), env=wenv(), ov=[tag('KNOCK KNOCK', 300, size=96)] + ([(ui.stamp('"SNOWBALL FIGHT?"', bg=(255, 252, 235), fg=(20, 20, 20), size=80, rot=0), 540, 430, 1.0, pop(t, d * .5))] + ([st('ME VS THE WHOLE TOWN', t, d * .7, size=72, y=560, bg=(40, 120, 220))] if sg > .7 else [])+ [] if sg > .5 else []), cap_y=1600)
def s_fight(t, d, G):
    sg = t / d; items = street(t, False, 6) + character(M(T(-3.6, 0, 3.0), Ry(.9)), ASHA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.6 if (t * 3) % 1 < .3 else 1.2, .3), jump=.1 * abs(math.sin(t * 6))), t)
    items += cloud(t, -3.6, 3.0, n=40, r0=1.6, r1=3.2, seed=9, behind=True)
    for r in range(2):
        for c in range(4):
            x = 1.4 + c * 1.8 + r * .9; z = 3.0 - r * 2.6; hit = (t * 2.2 + c * .3 + r * .5) % 1
            items += character(M(T(x, 0, z), Ry(-.9)), folk(40 + r * 4 + c), dict(mouth='shock' if hit > .6 else 'open', eyes='wide' if hit > .6 else 'closed', larm=(2.4, .5), rarm=(2.4, .5), lean=-.25 if hit > .6 else 0), t)
            items += fly((-3.1, 4.5, 3.4), (x, 4.0, z), hit / .6, .8) if hit < .6 else splat(x - .4, 4.2, z + .6, .8)
    return dict(items=items, cam=fc(4.8, 2.2, sg, 40, 36, 4.6, .1), env=wenv(), ov=[st('10,000 - 0', t, .05, size=130, y=300, bg=(40, 120, 220))] + ([tag('BEST CHRISTMAS EVER', 450, size=80)] if sg > .5 else []), cap_y=1600)
def s_last(t, d, G):
    sg = t / d; hitk = (sg - .5) / .12
    items = street(t, False, 6) + character(M(T(0, 0, 2.6)), NAN0, dict(mouth='grin' if sg < .62 else 'shock', eyes='happy' if sg < .62 else 'wide', larm=(.1, .05), rarm=(.1, .05)), t)
    items += fly((-9, 8, 3.2), (0, 4.6, 2.9), hitk, .8, .5) if hitk < 1 else splat(0, 4.9, 3.25, 1.3)
    return dict(items=items, cam=fc(1.5, 2.6, sg, 40, 35, 5.0, .1), env=wenv(), ov=[tag('THE ONE FROM 1963', 300, size=88)] + ([st('GOT HER', t, d * .62, size=120, y=450)] if sg > .62 else []), cap_y=1600, shake=.05 if .6 < sg < .72 else 0)
def s_end(t, d, G):
    sg = t / d; items = street(t, False, 8) + cloud(t, 0, 2.4, n=50, r0=2.6, r1=5.5, seed=11, behind=True)
    for x, s in ((-2.8, DAD0), (0, ASHA), (2.8, POST)): items += character(M(T(x, 0, 2.4), Ry(-.08 * x)), s, dict(mouth='grin', eyes='happy', larm=(1.4, 1.1) if s is ASHA else (.1, .05), rarm=(1.4, 1.1) if s is ASHA else (.1, .05)), t)
    return dict(items=items, cam=fc(3.0, 2.4, sg, 40, 37, 5.0, .1), env=wenv(), ov=[tag('HOW MANY WOULD BE', 280, size=70, dark=True), tag('COMING BACK FOR YOU?', 380, size=70, dark=True)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every snowball you throw comes back to you. [flat] On Christmas Day. At twelve o'clock.", fn=s_hook, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.55, 'boom', .6))),
    dict(say="[n] Dad threw four hundred at the postman. [flat] He spends Christmas in a fort.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.46, 'thud', .5))),
    dict(say="[n] The postman's been waiting all year. [flat] In a deckchair.", fn=s_post, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.42, 'ding', .4))),
    dict(say="[n] Nan threw one in nineteen sixty three. [flat] Every Christmas, it comes back. Every Christmas, she ducks.", fn=s_nan, music=1.0, pad=.3, sfx=P((.45, 'whoosh', .6), (.56, 'pop', .4))),
    dict(say="[up] Me? I'm Asha. I'm ten. [n] I've never thrown a snowball. [flat] I'm the one they all throw them at.", fn=s_me, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.66, 'thud', .5), (.79, 'thud', .5), (.91, 'thud', .5))),
    dict(say="[n] So at twelve o'clock, I'm the only one outside. [flat] Nothing ever comes for me.", fn=s_alone, music=.6, pad=.35, sfx=P((.02, 'ding', .3), (.5, 'sad_trombone', .25))),
    dict(say="[drama] But this year, it snowed all December. [n] And the whole town threw everything. At me.", fn=s_dec, music=1.0, pad=.3, sfx=P((.02, 'riser', .3), (.3, 'thud', .3), (.55, 'thud', .3), (.8, 'thud', .3))),
    dict(say="[n] At eleven fifty nine, the whole town hid in the church. [flat] Even the vicar.", fn=s_hide, music=.9, pad=.3, sfx=P((.02, 'ding', .4), (.9, 'door', .6))),
    dict(say="[drama] Then the sky went white. [n] Ten thousand snowballs. Coming back.", fn=s_white, music=.6, pad=.4, sfx=P((.02, 'riser', .6), (.5, 'whoosh', .6))),
    dict(say="[n] But a snowball only comes back if you're outside. [flat] And the only one outside was me.", fn=s_only, music=.5, pad=.35, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] So they stopped. Right in front of me. [whisper] And waited.", fn=s_wait, music=.4, pad=.45, sfx=P((.02, 'whoosh', .5), (.6, 'riser', .3))),
    dict(say="[n] I knocked on the church door. [up] Snowball fight? Me against the whole town.", fn=s_knock, music=.8, pad=.3, sfx=P((.05, 'door', .5), (.38, 'door', .4), (.5, 'riser', .4))),
    dict(say="[hype] Ten thousand to nil. [flat] Best Christmas ever.", fn=s_fight, music=1.2, pad=.35, sfx=P((.02, 'cheer', .5), (.2, 'thud', .4), (.4, 'thud', .4), (.6, 'thud', .4), (.8, 'thud', .4))),
    dict(say="[n] And Nan's one from nineteen sixty three? [flat] This year, it got her.", fn=s_last, music=1.0, pad=.35, sfx=P((.48, 'whoosh', .5), (.62, 'thud', .8), (.66, 'cheer', .3))),
    dict(say="[q] How many would be coming back for you?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5),)),
]
