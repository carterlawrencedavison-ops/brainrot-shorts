"""Short 99 — 'The whole cinema going insane' trend (audience losing it at something tiny on the big screen), family Christmas edition: Grandad finds the end of the sellotape (standing ovation), Nan opens the jar Dad couldn't (popcorn everywhere, Dad's in tears), Mum says 'we've got food at home' (the room goes silent, one man walks out). YOU CHOOSE the finale, the last roast potato: A Nan gives it to you (confetti, crowd-surfing) / B the dog gets it (riot, the popcorn machine's been thrown). Then the film stops: Grandad's sat on the remote, he's lost the end of the sellotape, 'and,' loops into 'this is the whole cinema, when Grandad finds the end of the sellotape.' ~27s loop."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, dog
from v19 import pop
from v21 import GRANDAD
from lib4 import plate, roasties
from v64 import tag, st, folk, bub
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_

OUTFILE = 'Short 99 - Whole Cinema Goes Insane.mp4'
HOOK = None
MUSIC = 'party'; BPM = 128; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 994; HANDHELD = True; GRADE = True
HIGHLIGHT = ['sellotape.', 'the jar.', 'opens the jar.', 'food at home.', 'a,', 'b,', 'insane.', 'walked out.', 'the remote.', 'crying.', 'roast potato.', 'riot.', 'the dog.']

MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
GD = GRANDAD | dict(glasses=None)
LAD = dict(skin=SKIN, shirt=hexc('35c08a'), sleeve=hexc('35c08a'), pants=hexc('3a3f5a'), stripe=WHITE, hair=(hexc('d9a441'), 'spiky'), scale=.84, seed=995)
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))
POPC = hexc('fff0b8')

def bucket(h0): h = UP(h0); return [cyl(M(h, T(0, .2, .1), S(1.0, 1.1, 1.0)), hexc('d42a2a')), cyl(M(h, T(0, .2, .1), S(1.03, .35, 1.03)), WHITE)] + [ball(M(h, T(.28 * math.cos(i * 1.3), .85, .1 + .28 * math.sin(i * 1.3)), S(.42)), POPC) for i in range(5)]
def seat(x, y, z): return [box(M(T(x, y + 1.6, z - .75), S(2.1, 3.4, .5)), hexc('b02030'), 0, .18), box(M(T(x, y + .9, z), S(2.1, .5, 1.5)), hexc('c82a3a'), 0, .15)]
def aud(t, mode, n=3, hero=None, seed=0):
    """cinema audience facing us. mode: wild / silent / sit / riot"""
    o = ground(hexc('2a1a26')) + [box(M(T(0, 12, -13), S(60, 40, .5)), hexc('2c1c34'), 0, 0)] + [box(M(T(s * 9.5, 7, -6), S(.5, 24, 24)), hexc('3a2240'), 0, 0) for s in (-1, 1)]
    o += [box(M(T(0, 15.2, -12.6), S(2.6, 1.7, .2)), (1, .95, .8), 1, .05)] + [box(M(T(s * 9.1, 7, -4 - k * 4), S(.3, 1.2, .8)), (1, .7, .35), .9, .05) for s in (-1, 1) for k in (0, 1)]
    for r in range(n):
        y = r * 2.5; z = 1.0 - r * 2.7
        o.append(box(M(T(0, y / 2 - .1, z), S(18, y + .1 if y else .1, 2.8)), hexc('4a2a3a'), 0, 0))
        xs = [-4.6, -2.3, 0, 2.3, 4.6] if r % 2 == 0 else [-3.45, -1.15, 1.15, 3.45]
        for j, x in enumerate(xs):
            i = r * 5 + j + seed; ph = i * 1.7; o += seat(x, y, z)
            s = folk(i * 3 + 1)
            if hero and r == 0 and j == 2: s = hero
            jmp = .45 * abs(math.sin(t * 7.5 + ph)); a = 3.05 + .2 * math.sin(t * 15 + ph)
            if mode == 'wild':
                p = dict(mouth=['open', 'grin', 'shock'][i % 3], eyes=['wide', 'happy', 'wide'][i % 3], larm=(a, .38), rarm=(a, .38), jump=jmp, tear=i % 4 == 2, hroll=.12 * math.sin(t * 9 + ph))
                if i % 4 == 1 and not (hero and r == 0 and j == 2): p['rprop'] = bucket; p['rarm'] = (1.0, .5)
                if hero and r == 0 and j in (1, 3): p.pop('rprop', None); p['larm'], p['rarm'] = ((a, .38), (.5, .1)) if j == 1 else ((.5, .1), (a, .38))
            elif mode == 'riot':
                p = dict(mouth='open', eyes='wide', brows='angry', larm=(3.0 + .25 * math.sin(t * 14 + ph), .4), rarm=(.8 + .4 * math.sin(t * 12 + ph), .5), jump=jmp * .6, hyaw=.4 * math.sin(t * 8 + ph))
            elif mode == 'silent':
                p = dict(lleg=-1.5, rleg=-1.5, jump=-.75, mouth='flat' if i % 3 else 'sad', eyes='wide' if i % 2 else 'tired', larm=(.9, -.3), rarm=(.9, -.3), tear=i % 4 == 2)
            else:
                p = dict(lleg=-1.5, rleg=-1.5, jump=-.75, mouth='flat', eyes='wide', larm=(1.1, -.4), rarm=(1.1, -.4))
                if i % 3 == 1: p['rprop'] = bucket
            o += character(M(T(x, y, z + .35)), s, p, t + ph)
    return o
def popcorn(t, n=46, seed=2, y0=1):
    r = random.Random(seed); o = []
    for i in range(n):
        q = (t * r.uniform(.5, .8) + r.random()) % 1; x = r.uniform(-5, 5); z = r.uniform(-4, 4.5)
        o.append(ball(M(T(x + math.sin(i) * q * 2, y0 + 12 * q * (1.35 - q) * 1.6, z), S(.34)), POPC, .25))
    return o
def conf(t, n=40):
    r = random.Random(4)
    return [box(M(T(r.uniform(-6, 6), 13 - (t * r.uniform(3, 5) + r.uniform(0, 12)) % 12, r.uniform(-4, 4)), Rz(t * 3 + i), Ry(t * 2 + i), S(.34, .34, .04)), hexc(['ff5a8a', 'ffd84a', '4ab8ff', '5adc7a'][i % 4]), .4, 0) for i in range(n)]
def aenv(t, wild=True):
    c = [(1.0, .75, .4), (.5, .7, 1.1), (1.0, .5, .7)][int(t * 5) % 3] if wild else (.5, .6, .95)
    return env(INDOOR, sun_dir=(-.1, -.7, -1), sun_col=(.8, .76, .74) if wild else (.55, .58, .72), amb_sky=(.52, .46, .52) if wild else (.4, .4, .52), amb_gnd=(.3, .24, .28), lights=[((0, 8, 8), c, 18)], shadow_center=(0, 3, 0), shadow_size=24)
def acam(sg=0): return cam((0, lerp(8.6, 8.2, sg), lerp(20.5, 18.5, sg)), (0, 5.4, -1), 44)

@functools.lru_cache(maxsize=2)
def mask():
    """cinema screen: black surround with curtains and a few heads in front"""
    W, H = 1080, 1920; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 330), fill=(14, 9, 16, 255)); d.rectangle((0, 1290, W, H), fill=(14, 9, 16, 255)); d.rectangle((0, 0, 34, H), fill=(14, 9, 16, 255)); d.rectangle((W - 34, 0, W, H), fill=(14, 9, 16, 255))
    for i in range(14):
        x = i * 78; d.rectangle((x, 130, x + 78, 300 + (i % 2) * 8), fill=((150, 24, 40, 255) if i % 2 else (116, 16, 30, 255)))
    d.rectangle((0, 120, W, 142), fill=(220, 170, 60, 255)); d.rectangle((34, 326, W - 34, 1294), outline=(235, 235, 245, 255), width=8)
    for k, (y, c, off) in enumerate(((1490, (44, 26, 40), 0), (1680, (28, 16, 26), 110))):
        for i in range(-1, 6):
            x = i * 220 + off; d.rounded_rectangle((x + 10, y + 70, x + 210, H + 40), 40, fill=(96 - k * 40, 18, 34, 255)); d.rounded_rectangle((x + 55, y - 30, x + 165, y + 85), 22, fill=c + (255,)); d.rectangle((x + 52, y - 40, x + 168, y - 4), fill=tuple(v // 2 for v in c) + (255,))
    return im
def scr(items, c, e, ov=(), **k):
    return dict(items=items, cam=c, env=e, ov=[(mask(), 540, 960)] + list(ov), cap_y=k.pop('cap_y', 1390), vig=.2, locked=True, **k)
def fit(pts, h, fov=30, dirn=(0, .06, 1), m=1.0, lift=0):
    """framing so the action fills the screen window (y 330-1290, centre 810)"""
    c = frame_cam(pts, dirn, fov=fov, margin=m, height=h); e, tg = c['eye'], c['target']; dist = e[2] - tg[2]
    s = 2 * dist * math.tan(math.radians(fov) / 2) * (150 / 1920)
    return dict(eye=(e[0], e[1] - s + lift, e[2]), target=(tg[0], tg[1] - s + lift, tg[2]), fov=fov)

def tape(h0, end=False):
    h = UP(h0); return [cyl(M(h, T(0, .35, .2), Rx(math.pi / 2), S(1.25, .4, 1.25)), hexc('d8b060'), .1), cyl(M(h, T(0, .35, .2), Rx(math.pi / 2), S(.75, .43, .75)), WHITE)] + ([box(M(h, T(.9, 1.0, .2), Rz(.7), S(1.4, .08, .4)), (1, .85, .45), .6, 0)] if end else [])
def s_hook(t, d, G):
    sg = t / d; a = sg < .3; b = sg > .5
    if a:
        items = aud(t, 'wild', hero=LAD) + popcorn(t) + conf(t, 20)
        return dict(items=items, cam=acam(sg), env=aenv(t), ov=[], cap_y=1560, shake=.1)
    items = lounge_(t) + [box(M(T(0, 1.4, 2.2), S(6, 2.8, 2.2)), hexc('6b4a33'), 0, .06), box(M(T(1.5, 3.3, 2.2), S(1.6, 1.1, 1.3)), hexc('3aa65a'), 0, .04), box(M(T(1.5, 3.3, 2.2), S(.3, 1.14, 1.34)), hexc('ffd84a'), .1, 0)]
    e = ease((sg - .68) / .08); got = sg > .7
    items += character(M(T(-.4, .4, .2)), GD, dict(mouth='flat' if not got else 'grin', eyes='look' if not got else 'happy', look=(0, -1), hpitch=.2 if not got else -.05, larm=(1.05, -.5) if not got else (2.8, .3), rarm=(1.05, -.4) if not got else (2.9, .15), rprop=lambda h: tape(h, got)), t)
    c = fit([(-2.0, 0, 1), (2.0, 0, 1)], 7.2, m=.95 if not got else .9)
    return scr(items, c, env(cosy(t), lights=[((0, 7, 5), (1, .9, .6), 12)] if got else cosy(t).get('lights', [])), [st('THE END OF THE SELLOTAPE', t, d * .72, bg=(46, 139, 58), size=84, y=250)] if got else [tag('GRANDAD, HOUR 3', 225)], shake=.1 if .7 < sg < .85 else 0, flash=.35 * max(0, 1 - (t - d * .3) * 7))
def s_wild(t, d, G):
    sg = t / d
    items = aud(t, 'wild', hero=LAD) + popcorn(t, 60) + conf(t, 40)
    return dict(items=items, cam=acam(sg), env=aenv(t), ov=[st('STANDING OVATION', t, .15, bg=(200, 150, 20), size=110, y=330)], cap_y=1580, shake=.14)

def s_jar(t, d, G):
    sg = t / d; b = sg > .56; on = .36 < sg
    if b:
        items = aud(t, 'wild', hero=dict(DAD0), seed=20) + popcorn(t, 70, 5)
        c = cam((0, 6.4, lerp(16, 13.5, (sg - .56) / .44)), (0, 4.8, 0), 42)
        return dict(items=items, cam=c, env=aenv(t), ov=[st('DAD LOOSENED IT', t, d * .62, bg=(90, 96, 108), size=110, y=330)], cap_y=1580, shake=.12, flash=.3 * max(0, 1 - (t - d * .56) * 7))
    items = kitchen(t); q = max(0, t - d * .36)
    jar = lambda h0: (lambda h: [cyl(M(h, T(0, .5, .2), S(1.0, 1.4, 1.0)), hexc('7aa84a'), .1), cyl(M(h, T(0, .5, .2), S(1.04, .6, 1.04)), WHITE)] + ([] if on else [cyl(M(h, T(0, 1.3, .2), S(1.1, .28, 1.1)), hexc('d42a2a'))]))(UP(h0))
    items += character(M(T(-.9, 0, 1.4)), NAN0, dict(mouth='flat' if not on else 'smile', eyes='open' if not on else 'happy', larm=(.95, -.5), rarm=(.95, -.45) if not on else (1.1, .1), lprop=None, rprop=jar, hroll=.05 * math.sin(t * 30) if not on else 0), t)
    items += character(M(T(1.8, 0, .4), Ry(-.2)), DAD0, dict(mouth='sad' if not on else 'shock', eyes='tired' if not on else 'wide', sweat=True, larm=(.3, .1), rarm=(.3, .1)), t)
    if on: items += [cyl(M(T(.6 + q * 2, 4.2 + q * 9 - q * q * 9, 2.4), Rx(q * 12), S(1.1, .28, 1.1)), hexc('d42a2a'))]
    return scr(items, fit([(-2.1, 0, 1), (2.5, 0, 1)], 6.4), kenv(), [tag('NAN VS JAR', 225)] if not on else [st('POP', t, d * .37, bg=(46, 139, 58), size=130, y=240)])

def s_food(t, d, G):
    sg = t / d; b = sg > .6
    if not b:
        items = [box(M(T(0, 2.6, .8), S(9, 2.6, 3.4)), hexc('3a6ab0'), 0, .3), box(M(T(0, 7.6, -1.6), S(9, .8, .6)), hexc('3a6ab0'), 0, .2)] + [box(M(T(s * 4.3, 5, -1.4), S(.5, 5, .5)), hexc('3a6ab0')) for s in (-1, 1)] + [box(M(T(0, 5.5, -9), S(50, 20, .4)), hexc('9ac0e0'), 0, 0), box(M(T(3.6, 9.2, -8.5), S(4.6, 4.6, .4)), hexc('ffb020'), .5, .1)] + ground(hexc('5a6070'))
        items += [box(M(T(x, 4.8, -1.3), S(2.2, 3.4, .6)), hexc('30343e'), 0, .2) for x in (-1.9, 1.9)]
        items += [x for x in character(M(T(1.8, 1.9, -.2)), MUM0, dict(mouth='flat', talk=1 if sg < .5 else 0, eyes='open', hyaw=-.2, larm=(1.4, -.1), rarm=(1.4, -.1)), t)] + character(M(T(-1.8, 2.3, -.2)), LAD, dict(mouth='sad' if sg > .3 else 'smile', eyes='wide', hyaw=.5, rarm=(1.6, .2), larm=(.3, .1)), t)
        items += [cyl(M(T(1.8, 4.6, 1.3), Rx(1.2), S(1.8, .16, 1.8)), BLACK), cyl(M(T(-3.2, 4.0, .9), S(.1, .1, .1)), BLACK)]
        c = fit([(-3.2, 2.2, 0), (3.2, 2.2, 0)], 5.6, m=.92)
        return scr(items, c, env(DAY, shadow_center=(0, 3, 0), shadow_size=18), [tag("FOOD AT HOME", 225)])
    items = aud(t, 'silent', seed=8)
    x = lerp(-1, 8, (sg - .6) / .4)
    items += character(M(T(x, 0, 4.2), Ry(1.1)), folk(2), dict(walk=.7, mouth='sad', eyes='tired', hyaw=-.5, hpitch=.15), t)
    return dict(items=items, cam=acam(.3), env=aenv(t, False), ov=[st('HE WALKED OUT', t, d * .68, bg=(90, 96, 108), size=110, y=330)], cap_y=1580)

def s_choice(t, d, G):
    items = kitchen(t) + dining_table(0, 1.6, 5, 3) + plate(M(T(0, 3.15, 2.0), S(1.8))) + [ball(M(T(0, 3.75, 2.0), S(1.3, .95, 1.05)), hexc('e0a040'), .25), ball(M(T(.35, 4.05, 2.2), S(.4, .25, .35)), hexc('b87420'), .1)]
    items += character(M(T(-2.2, 0, -.4), Ry(.25)), NAN0, dict(mouth='flat', eyes='look', look=(1, -1), hyaw=.3, larm=(.9, -.2), rarm=(.9, -.2)), t) + character(M(T(0, 1.0, -1.2)), LAD, dict(mouth='flat', eyes='wide', look=(0, -1), sweat=True, larm=(.9, -.2), rarm=(.9, -.2)), t) + dog(M(T(2.4, 1.4, .2), Ry(-.4), S(1.1)), t, wag=2)
    c = frame_cam([(-2.8, 0, 0), (2.8, 0, 0)], (0, .12, 1), fov=40, margin=1.5, height=6.4, lift=-2.8)
    return dict(items=items, cam=c, env=kenv(), ov=[C.choice_ov(t, d, 'Who gets the last roast potato?', 'You', 'The dog', t_count=(d - 2.0) / d, step=.45, y=1400)], cap_y=300)

def s_A(t, d, G):
    sg = t / d; b = sg > .46
    if not b:
        items = kitchen(t); k = ease((sg - .1) / .25)
        items += character(M(T(-1.6, 0, 1), Ry(.4)), NAN0, dict(mouth='smile', eyes='happy', hyaw=.2, rarm=(1.4, -.1), larm=(.3, .1), rprop=lambda h: [ball(M(h, T(0, -.1, .5), S(1.0, .75, .85)), hexc('e0a040'), .35)]), t)
        items += character(M(T(1.5, 0, 1), Ry(-.35)), LAD, dict(mouth='shock' if sg < .3 else 'grin', eyes='wide', hyaw=-.2, tear=sg > .28, larm=(1.4, -.1), rarm=(1.4, -.1)), t)
        items += [box(M(T(0, 5.6, -2), Rz(i * .524), T(0, 5, 0), S(.4, 6, .05)), (1, .9, .5), .7, 0) for i in range(12)]
        return scr(items, fit([(-2.4, 0, 1), (2.4, 0, 1)], 6.2), kenv(), [C.banner_ov(t, 'A', 'You get it', y=200)])
    items = aud(t, 'wild', hero=LAD, seed=3) + conf(t, 70) + popcorn(t, 30)
    items += character(M(T(lerp(-4, 4, (sg - .46) / .54), 5.9 + .3 * math.sin(t * 9), 2.6), Rz(math.pi / 2 * .96), T(0, -2.4, 0)), NAN0, dict(mouth='grin', eyes='happy', larm=(2.7, .3), rarm=(2.7, .3)), t)
    return dict(items=items, cam=acam(.4), env=aenv(t), ov=[C.banner_ov(9, 'A', 'You get it', y=250), st("NAN'S CROWD SURFING", t, d * .52, bg=(216, 52, 60), size=96, y=1440)], cap_y=1620, shake=.14, flash=.3 * max(0, 1 - (t - d * .46) * 7))
def s_B(t, d, G):
    sg = t / d; b = sg > .42
    if not b:
        items = kitchen(t) + dog(M(T(0, 0, 1.6), Ry(.25), S(1.5)), t, wag=2) + ([ball(M(T(.75, 2.6, 4.0), S(1.1, .8, .9)), hexc('e0a040'), .3)] if sg < .26 else [])
        return scr(items, fit([(-1.6, 0, 1.4), (1.6, 0, 1.4)], 5.2), kenv(), [C.banner_ov(t, 'B', 'The dog gets it', y=200)])
    items = aud(t, 'riot', hero=LAD, seed=6) + popcorn(t * 1.3, 60, 7)
    for i in range(6):
        q = (t * .7 + i * .17) % 1; items += [box(M(T(lerp(-7, 7, q) * (-1) ** i, 4 + 9 * q * (1 - q) * 4 * .6 + i % 3, 1 + i % 3), Rz(t * 7 + i), S(1.8, 2.2, .5)), hexc('c82a3a'), 0, .15)]
    return dict(items=items, cam=acam(.4), env=env(aenv(t, False), sun_col=(.85, .62, .55), lights=[((0, 8, 8), (1.2, .3, .2), 18)]), ov=[C.banner_ov(9, 'B', 'The dog gets it', y=250), st('RIOT', t, d * .5, bg=(47, 125, 224), size=170, y=1440)], cap_y=1640, shake=.2, flash=.3 * max(0, 1 - (t - d * .42) * 7))

def s_end(t, d, G):
    sg = t / d; b = sg > .42
    if not b:
        items = aud(t, 'sit', seed=2)
        return dict(items=items, cam=acam(.2), env=aenv(t, False), ov=[(ui.label_tag('NO SIGNAL', bg=(20, 40, 200), fg=(255, 255, 255), size=80), 540, 330)], cap_y=1580)
    items = lounge_(t) + couch(0, -.6, hexc('3f6fb5')) + [box(M(T(-1.25, 2.15, .9), Ry(.4), S(.6, .3, 1.5)), BLACK, 0, .05), ball(M(T(-1.2, 2.33, 1.2), S(.2, .1, .2)), (1, .2, .2), .8)]
    items += character(M(T(0, 2.0, 0)), GD, dict(lleg=-1.5, rleg=-1.5, jump=-1.7, mouth='flat' if sg < .72 else 'sad', eyes='open' if sg < .72 else 'look', look=(0, -1), hpitch=.18 if sg > .6 else 0, larm=(1.3, -.45), rarm=(1.0, -.4), rprop=lambda h: tape(h, False)), t)
    return scr(items, fit([(-2.3, 0, .6), (2.3, 0, .6)], 6.6), cosy(t), [tag('SAT ON THE REMOTE', 225) if sg < .74 else st("LOST THE END AGAIN", t, d * .74, size=96, y=240)])

SHOTS = [
    dict(say="[hype] This is the whole cinema, [n] when Grandad finds the end of the sellotape.", fn=s_hook, music=.9, pad=.15, sfx=lambda d, v: [(.0, 'cheer', .6), (d * .3, 'scratch', .4), (d * .7, 'ding', .7), (d * .72, 'boom', .5)]),
    dict(say="[flat] There are grown men crying.", fn=s_wild, music=1.2, pad=.3, sfx=lambda d, v: [(0, 'cheer', 1.0), (.1, 'boom', .4)]),
    dict(say="[n] When Nan opens the jar. [flat] Dad says he loosened it.", fn=s_jar, music=.9, sfx=lambda d, v: [(d * .1, 'riser', .4), (d * .36, 'pop', 1.0), (d * .56, 'cheer', .9)]),
    dict(say="[n] When Mum says, we've got food at home. [flat] One man walked out.", fn=s_food, music=.25, pad=.45, sfx=lambda d, v: [(.05, 'whoosh', .3), (d * .58, 'power_down', .5), (d * .68, 'thud', .4)]),
    dict(say="[drama] Now it's the big finale. The last roast potato. You choose. [n] A, you get it. B, the dog. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.9 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, [hype] it's the best film ever made!", fn=s_A, music=1.2, pad=.4, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .44, 'cheer', 1.0), (d * .5, 'boom', .4)]),
    dict(say="[n] If you picked B, [flat] they've thrown the chairs.", fn=s_B, music=.9, pad=.4, sfx=lambda d, v: [(.05, 'whoosh', .4), (d * .26, 'pop', .5), (d * .42, 'boom', .8), (d * .6, 'thud', .7), (d * .75, 'thud', .7)]),
    dict(say="[n] Then the film stops. [flat] Grandad's sat on the remote, [n] and,", fn=s_end, music=.35, pad=.0, sfx=lambda d, v: [(.0, 'power_down', .6), (d * .42, 'door', .4), (d * .74, 'sad_trombone', .3)]),
]
