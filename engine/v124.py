"""Short 124 — 'In this town, the weather is whatever mood my baby sister's in.' She giggles: sunny. She fills her nappy: fog. The weatherman just looks in the pram. She got her first tooth in March: they lost the shed. Connie's eleven and the only one who can make her laugh: pants on her head, works every time. Christmas Eve Dot starts crying and the pants don't work. The mayor does peekaboo (lightning), Dad does his dance (hailstones), Nan sings (that's the roof gone), Santa's been blown to Portugal. The whole town's in the front room pulling faces; Connie: 'I'd cry as well.' She sends them all out, lights off, pants away, just holds her. The wind stops and the whole sky goes green and pink. 'What mood's that?' 'She's asleep. That's what she's dreaming.' Christmas Day, first word, the whole town leans in: 'Pants.' It rained pants till New Year. 'What's the weather like in your house?' ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kenv
from v90 import cosy
from v94 import lounge_, house
from v109 import MAYOR

OUTFILE = 'Short 124 - The Baby Is The Weather.mp4'
HOOK = None
MUSIC = 'party'; BPM = 104; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1240; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm eleven.": "I'm 11."}
HIGHLIGHT = ['weather', 'mood', 'baby', 'sunny', 'fog', 'pram', 'shed', 'connie', 'laugh', 'pants', 'crying', 'lightning', 'hailstones', 'roof', 'portugal', 'out', 'quiet', 'green', 'pink', 'asleep', 'dreaming', 'word', 'rained', 'your']

CON = dict(skin=SKIN, shirt=hexc('ffcf2f'), sleeve=hexc('ffcf2f'), stripe=hexc('e0508a'), pants=hexc('3a5fb0'), hair=(hexc('c0582a'), 'long'), scale=.86, seed=1241)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'], scale=1.0); GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
WM = dict(skin=SKIN3, shirt=hexc('3a4a8a'), sleeve=hexc('3a4a8a'), tie=hexc('ffcf2f'), pants=hexc('2a3350'), hair=(hexc('1a1410'), 'flat'), seed=1243)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
def pants(m, s=1.0, c='ffffff'):
    """big y-front pants, flat, front facing +z"""
    w = hexc(c); b = hexc('3a7ad0')
    return [box(M(m, T(0, .1 * s, 0), S(1.7 * s, .75 * s, .5 * s)), w, .12, .06), box(M(m, T(0, .48 * s, 0), S(1.78 * s, .2 * s, .56 * s)), b, .1, .03), box(M(m, T(0, -.38 * s, 0), S(.62 * s, .5 * s, .46 * s)), w, .12, .06), box(M(m, T(.1 * s, -.02 * s, .27 * s), Rz(-.35), S(.07 * s, .75 * s, .04 * s)), b, .05, 0)] + [box(M(m, T(q * .52 * s, -.24 * s, 0), Rz(q * .55), S(.62 * s, .16 * s, .53 * s)), b, .1, .03) for q in (-1, 1)]
PHAT = lambda hd: [box(M(hd, T(0, 1.42, 0), S(1.62, .8, 1.5)), WHITE, .12, .12), box(M(hd, T(0, 1.08, 0), S(1.7, .22, 1.58)), hexc('3a7ad0'), .1, .04), box(M(hd, T(.1, 1.45, .77), Rz(-.35), S(.08, .7, .04)), hexc('3a7ad0'), .1, 0)] + [box(M(hd, T(q * .62, 1.9, 0), Rz(q * -.5), S(.5, .5, 1.1)), WHITE, .12, .08) for q in (-1, 1)]
CONP = dict(CON, hair=(hexc('c0582a'), 'long'), head_extra=PHAT)
TUFT = lambda hd: [box(M(hd, T(-.05, 1.4, .1), S(.12, .42, .12)), hexc('c0582a')), box(M(hd, T(.12, 1.52, .1), Rz(-.8), S(.12, .36, .12)), hexc('c0582a')), box(M(hd, T(-.2, 1.5, .1), Rz(.7), S(.1, .3, .1)), hexc('c0582a'))]
DOT = dict(skin=SKIN, shirt=hexc('ff9ac0'), sleeve=hexc('ff9ac0'), pants=hexc('ff9ac0'), shoes=hexc('ff9ac0'), seed=1242, head_extra=TUFT)
MOOD = dict(happy=dict(mouth='grin', eyes='happy', larm=(1.6, .6), rarm=(1.6, .6)), cry=dict(mouth='shock', eyes='closed', brows='sad', tear=True, larm=(1.3, .7), rarm=(1.3, .7)), push=dict(mouth='flat', eyes='wide', larm=(.6, .4), rarm=(.6, .4), blush=True),
            calm=dict(mouth='smile', eyes='open', larm=(.6, .4), rarm=(.6, .4)), sleep=dict(mouth='flat', eyes='closed', larm=(.4, .2), rarm=(.4, .2)), hmm=dict(mouth='flat', eyes='open', larm=(.6, .4), rarm=(.6, .4)))
def baby(m, mood, t, s=.8, **k):
    """big-headed sat-up baby; m = where she sits"""
    p = dict(MOOD[mood]); w = math.sin(t * 13); mv = mood in ('happy', 'cry'); pk = hexc('ff9ac0')
    if mv: p.update(larm=(p['larm'][0] + .35 * w, .6), rarm=(p['rarm'][0] - .35 * w, .6))
    p.update(k); m = M(m, S(s), T(0, .1 * abs(w) if mv else 0, 0)); o = [box(M(m, T(0, .62, 0), S(1.75, 1.35, 1.25)), pk, .02, .3), ball(M(m, T(0, .72, .55), S(.9, .8, .3)), hexc('ffd0e2'), .05)]
    for q, a in ((-1, p['larm']), (1, p['rarm'])):
        am = M(m, T(q * .85, 1.05, .1), Rx(-a[0]), Rz(q * a[1])); o += [box(M(am, T(0, -.42, 0), S(.56, .95, .56)), pk, .02, .2), ball(M(am, T(0, -.98, 0), S(.56)), SKIN)]
    hd = M(m, T(0, 1.2, 0), Ry(p.get('hyaw', 0)), Rz(p.get('hroll', 0)), S(1.62)); o.append(box(M(hd, T(0, .62, 0), S(1.32, 1.16, 1.2)), SKIN, .02, .3))
    face(o, M(hd, T(0, .56, .6)), p, t, DOT); o += [ball(M(hd, T(q * .47, .3, .55), S(.28, .2, .16)), hexc('ff9a9a'), .05) for q in (-1, 1)]
    if mood == 'happy': o.append(box(M(hd, T(.06, .4, .63), S(.1, .09, .04)), WHITE, .3, 0))
    return o + TUFT(hd)
def pram(m, t, mood='calm', s=1.0, **k):
    """pram facing +z with Dot sat up in it"""
    m = M(m, S(s)); n = hexc('2f4f9a'); o = [box(M(m, T(0, 1.75, 0), S(3.0, 1.5, 2.2)), n, 0, .22), box(M(m, T(0, 2.45, .1), S(2.6, .2, 1.9)), hexc('ffe6f0'), .05, .06), box(M(m, T(0, 2.2, 1.12), S(3.1, .3, .12)), WHITE, .05, .04)]
    for i in range(7):
        a = -1.35 + i * .45; o.append(box(M(m, T(0, 2.5, -.7), Rz(a), T(0, 1.95, 0), S(1.05, .22, 1.3)), n, 0, .06))
    o.append(box(M(m, T(0, 3.3, -1.2), S(2.9, 1.9, .2)), hexc('26407e'), 0, .1))
    for x in (-1.2, 1.2):
        for z in (-.8, .8): o += [cyl(M(m, T(x, .55, z), Rz(math.pi / 2), S(1.1, .2, 1.1)), BLACK), cyl(M(m, T(x * 1.09, .55, z), Rz(math.pi / 2), S(.6, .08, .6)), hexc('d0d6e0'), .1)]
    return o + baby(M(m, T(0, 2.45, .15)), mood, t, **k)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
SUNNY = env(DAY, shadow_center=(0, 2, 0), shadow_size=30)
FOG = env(DAY, sky_top=(.55, .62, .38), sky_bot=(.62, .68, .42), sun_col=(.5, .52, .36), amb_sky=(.5, .54, .38), fog=(.6, .66, .4), fog_d=.05, shadow_center=(0, 2, 0), shadow_size=30)
STORM = env(NIGHT, sky_top=(.10, .12, .18), sky_bot=(.26, .29, .36), sun_col=(.5, .54, .64), amb_sky=(.46, .48, .58), amb_gnd=(.24, .24, .28), fog=(.24, .27, .34), fog_d=.012, shadow_center=(0, 2, 0), shadow_size=30)
def rain(t, n=90, z=4, w=8):
    r = random.Random(8); return [box(M(T(r.uniform(-w, w) - ((t * 15 + q) % 12) * .12, 12 - ((t * 17 + q) % 12), r.uniform(-7, z)), Rz(-.12), S(.05, .8, .05)), (.6, .75, .95), .4, 0) for q in [r.uniform(0, 12) for _ in range(n)]]
def hail(t, n=46, w=8):
    r = random.Random(9); return [ball(M(T(r.uniform(-w, w), abs(11 - ((t * 14 + r.uniform(0, 11)) % 11)), r.uniform(-6, 4)), S(r.uniform(.25, .6))), (.92, .96, 1.0), .3) for _ in range(n)]
def cloud(x, y, z, s=1.0, c='5a6272'): return [ball(M(T(x + a * s, y + b * s, z), S(q * s, q * .7 * s, q * .7 * s)), hexc(c)) for a, b, q in ((-2.2, 0, 3), (0, .7, 3.8), (2.2, 0, 3.2), (0, -.4, 4))]
def bolt(x, y, z, s=1.0): return [box(M(T(x + a * s, y - i * 1.35 * s, z), Rz(q), S(.42 * s, 1.75 * s, .2)), (1, .95, .4), 1.0, 0) for i, (a, q) in enumerate(((0, .45), (-.05, -.55), (-.1, .45), (-.15, -.5)))]
def twister(x, z, t, h=11, s=1.0):
    o = []
    for i in range(22):
        k = i / 21; r = (.6 + 3.4 * k ** 1.3) * s
        for j in range(7):
            a = j / 7 * 6.283 + t * 9 + i * .5; o.append(box(M(T(x + math.sin(t * 3 + k * 4) * .7 * k + r * math.cos(a), k * h, z + r * math.sin(a) * .6), Ry(-a + 1.57), S(r * .95, h / 24, .2)), lerpv((.42, .45, .52), (.62, .65, .72), (j % 2)), .08, .04))
    return o
def green(t, hs=True, col='7fc05a'):
    """town green with houses behind"""
    o = ground(hexc(col))
    if hs:
        for i, x in enumerate((-10.6, -3.4, 3.8, 11.0)): o += house(x, -13, 6.4, 6.2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[i])
    return o
def lround(t): return lounge_(t)
def lstorm(t, k=1.0): return env(cosy(t), sun_col=(.5, .5, .6), amb_sky=(.48, .47, .56))

def s_hook(t, d, G):
    sg = t / d; b = sg > .62
    items = green(t) + pram(M(T(-1.6, 0, .6), Ry(.12)), t, 'cry' if b else 'hmm', s=1.25) + character(M(T(2.0, 0, .2), Ry(-.15)), CON, dict(DOWN, mouth='flat' if b else 'smile', eyes='tired' if b else 'open', hyaw=-.3), t)
    items += rain(t) + cloud(-3, 11, -7, 1.3) + cloud(4, 11.6, -8, 1.3) if b else cloud(5, 12, -14, 1, 'ffffff')
    return dict(items=items, cam=fc(3.0, .4, sg, 41, 37, 7.4, .1), env=STORM if b else SUNNY, ov=[(ui.label_tag('DOT, 9 MONTHS', bg=(255, 255, 255), size=74), 540, 260)] if sg < .4 else [st('WAAAAH', t, d * .64, bg=(60, 90, 160), size=130, y=270)] if b else [], cap_y=1600, flash=.6 * max(0, 1 - abs(sg - .63) / .03))
def s_moods(t, d, G):
    sg = t / d; b = sg > .42; f = sg > .74
    items = green(t) + pram(M(T(0, 0, .8)), t, 'happy' if not b else 'push' if not f else 'calm', s=1.35)
    if not b: items += character(M(T(-4.2, 0, -3.5), Ry(.3)), dict(DAD0, glasses=hexc('111111'), shirt=hexc('ff7a3a'), sleeve=hexc('ff7a3a')), dict(mouth='grin', eyes='open', larm=(.4, .3), rarm=(2.6, .3)), t)
    r = random.Random(4)
    if f: items += [ball(M(T(r.uniform(-7, 7) + math.sin(t + i), r.uniform(.6, 5.5), r.uniform(-5, -1.4)), S(r.uniform(2, 4), r.uniform(1.2, 2), 1.6)), hexc('a8b86a'), .15) for i in range(16)]
    e = SUNNY if not b else env_mix(SUNNY, FOG, ease((sg - .66) / .1))
    return dict(items=items, cam=fc(1.9, .8, sg, 41, 36, 6.6, .1), env=e, ov=[st('SUNNY', t, d * .12, bg=(245, 160, 20), size=140, y=190)] if .12 < sg < .42 else [st('FOG', t, d * .76, bg=(110, 130, 50), size=170, y=190)] if f else [], cap_y=1600)
def s_wm(t, d, G):
    sg = t / d; b = sg > .52
    items = room(floor=hexc('3a4460'), wall=hexc('2f6fb8'), wall2=hexc('285e9c'), w=26, d=18, h=13) + ground(hexc('3a4460'), y=-.04) + [box(M(T(0, 17, -9.2), S(60, 14, .4)), hexc('2f6fb8'), 0, 0), box(M(T(0, 6.4, -8.6), S(15, 8.6, .2)), hexc('8fd0f4'), .35, .05)]
    r = random.Random(5); items += [box(M(T(x, y, -8.4), Rz(q), S(w, h, .1)), hexc('6cc05a'), .25, .2) for x, y, w, h, q in ((-.4, 8.8, 3, 2.6, .3), (.4, 6.4, 3.6, 3.6, -.2), (1.0, 4.4, 5.0, 2.4, .1), (-3.6, 6.2, 2.4, 2.8, .2))]
    items += [ball(M(T(3.6, 9.2, -8.2), S(1.7)), hexc('ffd23a'), .8)] + [i for q in (0,) for i in cloud(-3.4, 9.0, -8.0, .5, 'ffffff')]
    items += pram(M(T(-1.7, 0, .6), Ry(.2)), t, 'calm', s=1.2, hyaw=.4) + character(M(T(1.8, 0, .2), Ry(-.3 if not b else -.1)), WM, dict(mouth='open' if b and sg < .95 else 'smile', talk=1 if b else 0, eyes='open', lean=.32 if not b else 0, hyaw=-.45 if not b else 0, hpitch=.2 if not b else 0, larm=(.6, .1) if not b else (.1, .05), rarm=(.1, .05) if not b else (1.8, .5)), t)
    return dict(items=items, cam=fc(3.0, .4, sg, 41, 38, 7.8, .1), env=env(kenv(), sun_col=(.7, .7, .7)), ov=[(ui.label_tag('THE WEATHER', bg=(20, 40, 110), fg=(255, 255, 255), size=84), 540, 260)], cap_y=1600)
def s_tooth(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = green(t) + pram(M(T(0, 0, .8)), t, 'cry', s=1.4) + rain(t, 60) + cloud(0, 11, -8, 1.6)
        return dict(items=items, cam=cam((0, 5.4, 13.6), (0, 4.2, .8), 42), env=STORM, ov=[tag('FIRST TOOTH', 250, size=84)], cap_y=1600)
    k = (sg - .5) / .5; items = green(t) + twister(1.2, -4, t) + rain(t, 40)
    a = t * 3.2; m = M(T(1.2 + 3.4 * math.cos(a) * .7, 4.0 + 4.6 * k, -2.4 + 1.6 * math.sin(a)), Rz(.4 * math.sin(t * 4)), Ry(.5 * math.sin(a)))
    items += [box(M(m, S(3.4, 3.2, 2.6)), hexc('8a5f38'), 0, .08), box(M(m, T(0, 1.9, 0), S(3.8, .5, 3.0)), hexc('4a3a2a'), 0, .06), box(M(m, T(0, -.3, 1.33), S(1.2, 2.3, .08)), hexc('5e4026'), 0, .03)]
    items += character(M(T(-2.4, 0, 1.2), Ry(.3)), DAD0, dict(mouth='shock', eyes='wide', larm=(1.7, .1), rarm=(1.7, .1), hpitch=-.25, look=(.5, 1)), t)
    return dict(items=items, cam=cam((-.4, 5.0, 19.5), (-.2, 5.4, -1), 42), env=STORM, ov=[], cap_y=1600, shake=.05)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    if not b:
        items = lround(t) + character(M(T(0, 0, .8)), CON, dict(mouth='grin' if sg < .2 else 'open', talk=1 if sg > .2 else 0, eyes='open', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 10), .2) if sg < .22 else (.1, .05)), t)
        return dict(items=items, cam=fc(1.8, .8, sg, 40, 36, 6.6), env=cosy(t), ov=[tag('CONNIE, 11', 250, size=80)], cap_y=1600)
    items = lround(t) + pram(M(T(-1.9, 0, .7), Ry(.25)), t, 'happy', s=1.2) + character(M(T(1.8, 0, .6), Ry(-.3)), CONP, dict(mouth='grin', eyes='wide', larm=(2.2 + .3 * math.sin(t * 12), .5), rarm=(2.2 - .3 * math.sin(t * 12), .5), jump=.3 * abs(math.sin(t * 9))), t)
    return dict(items=items, cam=fc(3.0, .6, sg, 40, 38, 7.4), env=cosy(t), ov=[st('PANTS ON HEAD', t, d * .6, bg=(40, 150, 80), size=104, y=265)] if sg > .6 else [], cap_y=1600)
def s_eve(t, d, G):
    sg = t / d; b = sg > .5
    items = lround(t) + pram(M(T(-1.9, 0, .7), Ry(.2)), t, 'cry', s=1.2) + character(M(T(1.8, 0, .6), Ry(-.25)), CONP if b else CON, dict(mouth='flat' if b else 'open', eyes='wide' if not b else 'open', brows='sad', larm=(2.4, .5) if b else (.4, .2), rarm=(2.4, .5) if b else (.4, .2), hyaw=-.3), t)
    fl = .35 if int(t * 1.7) % 2 == 0 and (t * 1.7) % 1 < .12 else 0
    return dict(items=items, cam=fc(3.0, .6, sg, 41, 37, 7.6), env=lstorm(t), ov=[tag('CHRISTMAS EVE', 250, size=76)] if not b else [st("DIDN'T WORK", t, d * .62, size=110, y=265)] if sg > .62 else [], cap_y=1600, flash=fl, shake=.03)
def s_try(t, d, G):
    sg = t / d; n = 0 if sg < .36 else 1 if sg < .68 else 2; a0 = (0, .36, .68)[n]; k = (sg - a0) / (.36, .32, .32)[n]
    items = green(t) + pram(M(T(-2.0, 0, .8), Ry(.25)), t, 'cry', s=1.15) + cloud(-3, 11, -7, 1.3) + cloud(4, 11.6, -8, 1.3); q = k > .55; fl = 0; sh = 0
    if n == 0:
        op = int(t * 4) % 2 == 0
        items += rain(t, 40) + character(M(T(1.8, 0, .6), Ry(-.25)), MAYOR, dict(mouth='grin' if op else 'flat', eyes='wide', larm=(2.5, .3) if op else (2.35, -.5), rarm=(2.5, .3) if op else (2.35, -.5)) if not q else dict(mouth='shock', eyes='wide', larm=(2.9, .4), rarm=(2.9, .4), jump=.4 * abs(math.sin(t * 20))), t)
        if q: items += bolt(3.6, 10.5, -2.5, 1.4); fl = .75 * max(0, 1 - (k - .55) / .12); sh = .12 * max(0, 1 - (k - .55) / .3)
    elif n == 1:
        w = math.sin(t * 11); items += character(M(T(1.8, 0, .6), Ry(-.15 + .4 * w)), DAD0, dict(mouth='grin', eyes='happy', larm=(1.6 + w, .5), rarm=(1.6 - w, .5), jump=.35 * abs(w), roll=.18 * w), t) + (hail(t) if q or k > .3 else rain(t, 30))
    else:
        items += rain(t, 30) + character(M(T(1.8, 0, .6), Ry(-.15)), NAN0, dict(mouth='open' if abs(math.sin(t * 7)) > .3 else 'shock', eyes='closed', larm=(1.3, .7), rarm=(1.3, .7), hpitch=-.18), t)
        if k > .4:
            u = (k - .4) / .6; m = M(T(lerp(-3.4, 5, u), 6.6 + 5 * u, -12 + 8 * u), Rz(-2.2 * u), Ry(u * 2)); items += [box(M(m, Rz(q2 * -.7), T(q2 * 1.8, 0, 0), S(4.4, .4, 6)), hexc('8a3a2a'), 0, .05) for q2 in (-1, 1)]; sh = .06
    return dict(items=items, cam=fc(3.1, .6, .3, 41, 38, 8, .1), env=STORM, ov=[(ui.label_tag(('PEEKABOO', "DAD'S DANCE", 'NAN SINGS')[n], bg=(255, 255, 255), size=84), 540, 250)], cap_y=1600, flash=fl, shake=sh)
FACES = [dict(mouth='grin', eyes='wide', larm=(.5, .5), rarm=(2.9, .3)), dict(mouth='open', eyes='wide', larm=(.3, .3), rarm=(.3, .3)), dict(mouth='shock', eyes='happy', larm=(2.9, .4), rarm=(.4, .4))]
def s_crowd(t, d, G):
    sg = t / d; b = sg > .58
    if b:
        items = green(t, col='9a8a5a') + twister(-7, -9, t, 11, .7) * 0 + rain(t, 40); k = (sg - .58) / .42; x = lerp(-3.0, 3.4, k); y = 6.6 + math.sin(t * 6) * .8
        items += [box(M(T(x, y, 0), Rz(.5 * math.sin(t * 7)), S(4.6, 1.3, 2.2)), hexc('c8202a'), .05, .2), box(M(T(x, y - 1.0, .9), Rz(.5 * math.sin(t * 7)), S(5.4, .2, .3)), hexc('ffd23a'), .2, .04)]
        items += character(M(T(x, y - .6, 0), Rz(.5 * math.sin(t * 7)), Ry(.2)), dict(skin=SKIN, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('d42a2a'), beard=WHITE, hat=('santa', hexc('d42a2a')), seed=1249), dict(mouth='shock', eyes='wide', larm=(2.8, .4), rarm=(2.8, .4), lleg=-1.2, rleg=-1.2, jump=-1), t)
        return dict(items=items, cam=cam((0, 6.4, 16.5), (0, 5.8, 0), 52), env=STORM, ov=[(ui.label_tag('PORTUGAL →', bg=(30, 120, 60), fg=(255, 255, 255), size=96), 540, 270)], cap_y=1600)
    items = lstormroom(t)
    for i, (x, z, s) in enumerate(((-3.6, -1.6, MAYOR), (-1.2, -2.2, DAD0), (1.3, -2.2, NAN0), (3.7, -1.6, GD), (-5.2, -4.4, HALE0), (-2.4, -5, folk(2)), (0, -5.2, folk(3)), (2.5, -5, folk(5)), (5.2, -4.4, WM))): items += character(M(T(x, .5 if z < -4 else 0, z), Ry(-.06 * x)), s, dict(FACES[i % 3], jump=.3 * abs(math.sin(t * 9 + i)), hroll=.15 * math.sin(t * 8 + i)), t)
    items += pram(M(T(0, 0, 2.0)), t, 'cry', s=.95)
    return dict(items=items, cam=fc(3.6, .4, sg, 42, 40, 8, .12), env=lstorm(t), ov=[tag('THE WHOLE TOWN', 230, size=76)], cap_y=1600, shake=.03)
def lstormroom(t): return lounge_(t)
def s_look(t, d, G):
    sg = t / d; b = sg > .55
    if not b:
        items = lounge_(t) + pram(M(T(0, 0, 1.2)), t, 'cry', s=1.3)
        for x, s, i in ((-3.0, DAD0, 0), (3.0, NAN0, 1), (-1.4, MAYOR, 2), (1.5, GD, 0)): items += character(M(T(x, 0, .4 if abs(x) > 2 else -2.2), Ry(-.35 * x / 2)), s, dict(FACES[i], lean=.2), t)
        return dict(items=items, cam=cam((0, 5.8, lerp(15, 12.4, sg / .55)), (0, 4.1, 1), 42), env=lstorm(t), cap_y=1600, shake=.04)
    items = lounge_(t) + character(M(T(0, 0, .8)), CON, dict(DOWN, mouth='flat' if sg < .75 or sg > .95 else 'open', talk=.8 if .75 < sg < .95 else 0, eyes='open', brows='sad', look=(-.4, -.6)), t)
    return dict(items=items, cam=fc(1.5, .8, sg, 38, 34, 6.2), env=lstorm(t), cap_y=1600)
def s_out(t, d, G):
    sg = t / d; b = sg > .44
    if not b:
        items = lounge_(t) + character(M(T(0, 0, .8)), CON, dict(mouth='open', talk=1, eyes='open', brows='angry', larm=(.1, .05), rarm=(1.55, .1)), t)
        return dict(items=items, cam=fc(1.9, .8, sg, 39, 36, 6.6), env=lstorm(t), ov=[st('OUT', t, d * .06, size=170, y=280)], cap_y=1600)
    k = ease((sg - .44) / .3)
    items = lounge(t) + couch(0, -.2, hexc('4a5fa0')) + character(M(T(0, 1.95, .1)), CON, dict(lleg=-1.5, rleg=-1.5, jump=-1.45, mouth='smile' if sg > .7 else 'flat', eyes='closed' if sg > .86 else 'open', hpitch=.12, larm=(.95, -.15), rarm=(.95, -.15)), t)
    items += baby(M(T(0, 2.42, 1.3)), 'cry' if sg < .58 else 'hmm' if sg < .78 else 'sleep', t, s=.47, hroll=.0 if sg < .78 else .25)
    return dict(items=items, cam=cam((0, 5.8, lerp(12, 9.6, k)), (0, 3.6, .3), 40), env=env(cosy(t), sun_col=lerpv((.4, .4, .5), (.34, .3, .34), k), amb_sky=lerpv((.4, .4, .5), (.42, .36, .4), k)), cap_y=1600)
from v3 import lounge
def aurora(t):
    o = []
    for b, (z, y, c1, c2) in enumerate(((-34, 21, (.15, 1.0, .5), (.1, .7, .9)), (-40, 27, (1.0, .3, .8), (.5, .3, 1.0)), (-46, 34, (.2, .95, .6), (.9, .3, .9)))):
        for i in range(46):
            u = i / 45; x = -32 + 64 * u; w = math.sin(u * 9 + t * .8 + b * 2) * 3; k = .5 + .5 * math.sin(u * 14 + t * 1.6 + b)
            o.append(box(M(T(x, y + w, z), S(1.5, 9 + 4 * k, .1)), tuple(v * (.45 + .55 * k) for v in lerpv(c1, c2, k)), 1.0, 0))
    return o
AUR = env(nightenv(), sky_top=(.02, .03, .10), sky_bot=(.05, .16, .2), sun_col=(.45, .75, .65), amb_sky=(.42, .58, .6), amb_gnd=(.24, .3, .32), fog=(.05, .14, .18), fog_d=.0015)
def s_quiet(t, d, G):
    sg = t / d; items = ground(hexc('6a8a7a')) + aurora(t) + stars(120, 200, t=t)
    for i, x in enumerate((-10.6, -3.4, 3.8, 11.0)): items += house(x, -15, 6.4, 6.2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[i])
    k = ease(sg / .5); up = sg > .3
    for i, (x, s) in enumerate(((-3.6, DAD0), (-1.2, NAN0), (1.3, MAYOR), (3.7, WM))): items += character(M(T(x, 0, 0), Ry(math.pi + .7 * (1 if x < 0 else -1) * (1 if i in (1, 2) else 1.2))), s, dict(DOWN, mouth='shock', eyes='wide', hpitch=-.4), t)
    return dict(items=items, cam=dict(eye=(0, 4.0, 15), target=(0, lerp(4.5, 9.5, k), -4), fov=lerp(46, 54, k)), env=AUR, cap_y=1600)
def s_mood(t, d, G):
    sg = t / d; b = sg > .4
    if not b:
        items = lounge_(t) + character(M(T(1.9, 0, .4), Ry(-.4)), WM, dict(mouth='open', talk=1, eyes='wide', larm=(.1, .05), rarm=(1.0, .5), lean=.1), t) + character(M(T(-1.6, 0, .8), Ry(.3)), CON, dict(DOWN, mouth='smile', eyes='open', hyaw=.3), t)
        c = fc(2.7, .5, sg, 40, 38, 7.6)
        return dict(items=items, cam=c, env=env(cosy(t), sun_col=(.4, .6, .55), amb_sky=(.42, .52, .52)), ov=[bub(c, (1.9, 6.0, .4), "WHAT MOOD'S|THAT?", 'say', 76)] if sg > .08 else [], cap_y=1600)
    items = lounge_(t) + pram(M(T(0, 0, 1.0)), t, 'sleep', s=1.4, hroll=.15 + .03 * math.sin(t * 2)) + [box(M(T(0, 3.4, 2.65), S(3.4, 1.5, .3)), hexc('8fe0c0'), .1, .14)] * 0
    zz = [ui_z(t, i) for i in range(3)]
    return dict(items=items, cam=cam((0, 6.2, lerp(15, 12.4, (sg - .4) / .6)), (0, 4.4, 1), 40), env=env(cosy(t), sun_col=(.5, .52, .56), amb_sky=(.48, .5, .54)), ov=zz, cap_y=1600)
def ui_z(t, i):
    k = ((t * .5 + i / 3) % 1); return (ui.outlined_text('Z', size=120, fill=(255, 255, 255), sw=8), int(700 + 150 * k + 20 * math.sin(t * 3 + i)), int(640 - 330 * k), min(1, 3 * k) * min(1, 3 * (1 - k)), .5 + .6 * k)
def s_word(t, d, G):
    sg = t / d; b = sg > .76; ln = ease((sg - .4) / .2)
    items = lounge_(t); 
    if not b:
        for i, (x, z, s) in enumerate(((-3.2, -.6, MAYOR), (-1.7, -2.4, DAD0), (1.6, -2.4, NAN0), (3.3, -.6, WM), (0, -3.6, HALE0))): items += character(M(T(x, 0, z), Ry(-.2 * x)), s, dict(DOWN, mouth='smile' if sg < .4 else 'flat', eyes='wide', lean=.42 * ln, look=(-x * .3, -.5)), t)
        items += pram(M(T(0, 0, 1.8)), t, 'hmm' if sg > .4 else 'calm', s=1.05)
        return dict(items=items, cam=fc(3.3, .6, sg, 42, 36, 7.8, .12), env=cosy(t), ov=[tag('CHRISTMAS DAY', 230, size=76)] if sg < .4 else [], cap_y=1600)
    items += pram(M(T(0, 0, 1.0)), t, 'happy', s=1.45); c = cam((0, 6.0, lerp(14.6, 13.2, (sg - .76) / .24)), (0, 4.9, 1), 42)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (0, 7.3, 1.2), 'PANTS', 'say', 140)], cap_y=1600)
def prain(t, n=26, w=7, seed=3, zf=2.5):
    r = random.Random(seed); o = []
    for i in range(n):
        x, z, q, sp = r.uniform(-w, w), r.uniform(-7, zf), r.uniform(0, 13), r.uniform(6, 8.5); y = 12.5 - ((t * sp + q) % 13)
        o += pants(M(T(x, y, z), Rz(math.sin(t * 3 + i) * .6), Ry(t * 2 + i)), r.uniform(.6, .95), ('ffffff', 'ffd6e6', 'cfe6ff')[i % 3])
    return o
def s_rain(t, d, G):
    sg = t / d; items = green(t) + prain(t)
    r = random.Random(6)
    for i in range(16): items += pants(M(T(r.uniform(-7, 7), .3, r.uniform(-7, 3.4)), Ry(r.uniform(0, 6)), Rx(-1.45)), r.uniform(.7, 1.0), ('ffffff', 'ffd6e6', 'cfe6ff')[i % 3])
    items += character(M(T(-2.1, 0, .4), Ry(.12)), dict(MAYOR, head_extra=PHAT), dict(DOWN, mouth='flat', eyes='tired'), t) + character(M(T(1.9, 0, .4), Ry(-.12)), dict(WM, head_extra=PHAT), dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(1.7 + .3 * math.sin(t * 7), .4)), t)
    return dict(items=items, cam=fc(3.0, .4, sg, 41, 38, 8, .1), env=SUNNY, ov=[(ui.label_tag('100% CHANCE OF PANTS', bg=(20, 40, 110), fg=(255, 255, 255), size=66), 540, 250)], cap_y=1600)
def brolly(h):
    c = M(h, Rx(1.5), T(0, 2.6, .3)); o = [cyl(M(h, Rx(1.5), T(0, 1.2, .3), S(.14, 3.4, .14)), hexc('5a4030'))]
    for i in range(10): a = i / 10 * 6.283; o.append(box(M(c, Ry(a), T(0, 0, .95), Rx(.42), S(1.3, .12, 2.1)), hexc(('e8408a', 'ffffff')[i % 2]), .08, .02))
    return o
def s_end(t, d, G):
    sg = t / d; items = green(t) + prain(t, 20, 7, 5, -.8)
    items += pram(M(T(-1.7, 0, .6), Ry(.12)), t, 'happy', s=1.2) + character(M(T(1.8, 0, .6), Ry(-.1)), CONP, dict(mouth='open' if sg < .72 else 'grin', talk=1 if sg < .72 else 0, eyes='open', larm=(.1, .05), rarm=(1.2 + .1 * math.sin(t * 8), .5)), t)
    return dict(items=items, cam=fc(2.8, .6, sg, 40, 36, 7.4, .1), env=SUNNY, ov=[tag("WHAT'S THE WEATHER AT YOURS?", 260, dark=True, size=50)] if sg > .15 else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, the weather is whatever mood [flat] my baby sister's in.", fn=s_hook, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.62, 'boom', .7))),
    dict(say="[n] She giggles, it's sunny. She fills her nappy. [flat] It's fog.", fn=s_moods, music=1.0, pad=.35, sfx=P((.12, 'ding', .5), (.45, 'power_down', .3), (.75, 'sad_trombone', .45))),
    dict(say="[n] The weatherman just looks in the pram. [flat] He's very well paid.", fn=s_wm, music=1.0, pad=.25, sfx=P((.02, 'whoosh', .4), (.55, 'cash', .5))),
    dict(say="[n] In March, she got her first tooth. [flat] We lost the shed.", fn=s_tooth, music=1.0, pad=.45, sfx=P((.02, 'thud', .5), (.5, 'whoosh', .8), (.7, 'whoosh', .6))),
    dict(say="[up] Me? I'm Connie. I'm eleven. [n] I'm the only one who can make her laugh. [flat] Pants on my head. Works every time.", fn=s_me, music=.95, pad=.3, sfx=P((.02, 'pop', .4), (.56, 'whoosh', .4), (.62, 'ding', .6))),
    dict(say="[n] But Christmas Eve, she starts crying. [drama] And the pants don't work.", fn=s_eve, music=.6, pad=.4, sfx=P((.02, 'boom', .5), (.62, 'power_down', .6))),
    dict(say="[n] The mayor does peekaboo. Lightning. Dad does his dance. Hailstones. Nan sings. [flat] That's the roof gone.", fn=s_try, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.2, 'boom', .9), (.36, 'pop', .4), (.48, 'snap', .5), (.54, 'snap', .5), (.6, 'snap', .5), (.68, 'pop', .4), (.82, 'whoosh', .8))),
    dict(say="[fast] By teatime, the whole town's in our front room, pulling faces. [flat] Santa's been blown to Portugal.", fn=s_crowd, music=1.0, pad=.3, sfx=P((.02, 'cheer', .3), (.58, 'whoosh', .8))),
    dict(say="[n] Everyone's shouting. Everyone's staring at her. [sad] And I think, I'd cry as well.", fn=s_look, music=.5, pad=.5, sfx=P((.55, 'power_down', .4),)),
    dict(say="[punch] So I send them all out. [n] I turn the lights off. I put the pants away. [sad] And I just hold her.", fn=s_out, music=.35, pad=.7, sfx=P((.05, 'door', .8), (.44, 'snap', .5))),
    dict(say="[n] It goes quiet. The wind stops. [drama] And the whole sky, goes green, and pink.", fn=s_quiet, music=.5, pad=.8, sfx=P((.4, 'riser', .3), (.62, 'ding', .5))),
    dict(say="[n] The weatherman goes, what mood's that? [sad] I go, she's asleep. That's what she's dreaming.", fn=s_mood, music=.5, pad=.7, sfx=P((.08, 'pop', .4),)),
    dict(say="[n] Christmas Day, she says her first word. The whole town leans in. [up] Pants.", fn=s_word, music=.6, pad=.5, sfx=P((.02, 'whoosh', .4), (.42, 'riser', .4), (.76, 'boom', .6))),
    dict(say="[flat] It rained pants till New Year.", fn=s_rain, music=1.1, pad=.5, sfx=P((.02, 'whoosh', .5), (.3, 'thud', .3), (.5, 'thud', .3), (.7, 'thud', .3))),
    dict(say="[up] So. What's the weather like in your house?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5),)),
]
