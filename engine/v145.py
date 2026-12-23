"""Short 145 — 'In this town, whatever you're scared of follows you around. On a lead.' Dad's scared of the dentist (he takes him to the shops); Nan's scared of spiders (hers is the size of a car, she's knitted it eight socks); Mr Hale's scared of Year Six (all thirty of us, on one lead). Arlo (10): his lead's empty; everyone says he's the bravest kid in town, the mayor gave him a medal. Christmas Eve there's a power cut and every lead snaps: the dentist chases Dad down the high street, the spider's on the church, Year Six are running the school. The mayor: 'Arlo, you're not scared of anything. Round them up.' He does: the dentist, the spider, Year Six, and Mr Hale, who was hiding in a bin. Then Nan runs over to say well done, and suddenly his lead's not empty: it's her. He's scared of Nan's kisses, the big lipstick ones. The mayor takes the medal back; Nan gives him a kiss instead. 'What's on the end of your lead? Be honest.' ~65s story."""
import math, random
import numpy as np
from common import *
from lib2 import *
import ui
from v3 import DAD, NAN
from v17 import HALE
from v19 import pop
from v64 import tag, st, day_env
from v85 import nightenv
from v94 import house
from v109 import MAYOR
from v126 import church

OUTFILE = 'Short 145 - Fears On A Lead.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 104; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1450; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'All thirty of us.': 'All 30 of us.', "I'm ten.": "I'm 10.", 'eight socks.': '8 socks.'}
HIGHLIGHT = ['scared', 'lead', 'lead.', 'dentist', 'spiders', 'spider', 'car', 'socks', 'year', 'six', 'arlo', 'empty', 'bravest', 'medal', 'power', 'snaps',
             'church', 'school', 'round', 'bin', 'nan', "nan's", 'kisses', 'lipstick', 'kiss', 'honest']

ARLO = dict(skin=SKIN, shirt=hexc('e8702a'), sleeve=hexc('e8702a'), stripe=hexc('2f4f8f'), pants=hexc('2b3a5a'), hair=(hexc('8a5a2b'), 'curly'), scale=.8, seed=1451)
def medal(hd): return [box(M(hd, T(0, -.7, .38), S(.12, .7, .04)), hexc('2f6fd0')), cyl(M(hd, T(0, -1.15, .42), Rx(math.pi / 2), S(.5, .08, .5)), hexc('e8b830'), .4)]
ARLOM = dict(ARLO, head_extra=medal)
def kissmark(hd): return [box(M(hd, T(.5, .45, .66), S(.32, .18, .04)), hexc('e0203a'))]
ARLOK = dict(ARLO, head_extra=kissmark)
def lips(hd): return [box(M(hd, T(0, .3, .7), S(.8, .34, .22)), hexc('e0203a'), .1, .12)]
NAN0 = dict(NAN, sleeve=NAN['shirt']); NANL = dict(NAN0, head_extra=lips)
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'])
def mask(hd): return [box(M(hd, T(0, .3, .66), S(.9, .45, .06)), hexc('8ac8e8'), 0, .03)]
DENT = dict(skin=SKIN2, shirt=WHITE, sleeve=WHITE, pants=hexc('8ac8e8'), shoes=WHITE, hair=(hexc('222222'), 'flat'), head_extra=mask, seed=1452)
def brush(h): return [box(M(h, T(0, -.1, .4), Rx(-.3), T(0, 1.4, 0), S(.25, 3.2, .25)), hexc('3aa0e8'), .1, .05), box(M(h, T(0, -.1, .4), Rx(-.3), T(0, 3.0, .2), S(.35, .9, .5)), WHITE, 0, .05)]
KIDC = ['d42a2a', 'e8b830', '3aa65a', '9b59d0', '2f6fd0', 'e07ab0']
def kid(i): return dict(skin=(SKIN, SKIN2, SKIN3)[i % 3], shirt=hexc(KIDC[i % 6]), sleeve=hexc(KIDC[i % 6]), pants=hexc('3a3f4a'), hair=(hexc(('d9a441', '3a2a1d', '8a5a2b')[i % 3]), ('spiky', 'long', 'curly', 'flat')[i % 4]), scale=.74, seed=1460 + i)
L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); RED = hexc('d42a2a')
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.3): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h * 1.4)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def dark(): return env(nightenv(), sun_col=(.4, .4, .55), amb_sky=(.3, .3, .42), amb_gnd=(.12, .12, .16))
def street(t, night=False, n=10, lit=True):
    return snowy_street(t, night=night, with_party=False, z_road=-14) + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=night and lit)] + (snow(t, (0, 0, 0), n, 18) if n else [])

def seg(a, b, r=.07, col=RED):
    a = np.array(a, float); b = np.array(b, float); dv = b - a; Ln = float(np.linalg.norm(dv)) + 1e-6; m = (a + b) / 2
    return [cyl(M(T(*m), Ry(math.atan2(dv[0], dv[2])), Rx(math.acos(max(-1, min(1, dv[1] / Ln)))), S(r, Ln, r)), col)]
def rope(a, b, sag=.6, col=RED):
    a = np.array(a, float); b = np.array(b, float); m = (a + b) / 2 - (0, sag, 0); return seg(a, m, col=col) + seg(m, b, col=col)
def walker(root, sty, pose, t, hand='r'):
    """character + world position of its hand"""
    H = []; p = dict(pose); p[hand + 'prop'] = (lambda f: (lambda h: (H.append(h), f(h) if f else [])[1]))(p.get(hand + 'prop'))
    o = character(root, sty, p, t); return o, (H[0][:3, 3] + (0, -.2, 0)) if H else None
def collar(x, y, z): return [cyl(M(T(x, y, z), S(.7, .14, .7)), RED)]
def spider(x, z, t, yaw=0.0, s=1.0, socks=True, mood='happy', y=0.0):
    r = M(T(x, y, z), Ry(yaw), S(s)); o = [ball(M(r, T(0, 2.2, -.8), S(3.0, 2.2, 3.2)), hexc('2a2a2e')), ball(M(r, T(0, 2.0, 1.2), S(1.8, 1.6, 1.6)), hexc('333338'))]
    for q in (-1, 1): o += [ball(M(r, T(.42 * q, 2.35, 1.95), S(.5)), WHITE), ball(M(r, T(.45 * q, 2.35, 2.17), S(.22)), BLACK)]
    if mood == 'happy': o.append(box(M(r, T(0, 1.7, 2.0), S(.6, .12, .1)), hexc('ff7f9a')))
    for i in range(4):
        for q in (-1, 1):
            zz = 1.2 - i * .9; w = math.sin(t * 8 + i + q) * .3
            k = M(r, T(q * 3.0, 3.2 + .2 * w, zz + .2 * w)); f = M(r, T(q * 4.2, 0.2, zz + .4 * w))
            o += seg(M(r, T(q * .9, 2.3, zz))[:3, 3], k[:3, 3], .28, hexc('2a2a2e')) + seg(k[:3, 3], f[:3, 3], .25, hexc('2a2a2e'))
            if socks: o.append(box(M(f, T(0, .25, 0), S(.6, .7, .6)), hexc(KIDC[(i * 2 + (q > 0)) % 6]), 0, .15))
    return o
def binx(x, z): return [cyl(M(T(x, 1.5, z), S(2.2, 3.0, 2.2)), hexc('4a5a4a'), .05), cyl(M(T(x, 3.1, z), S(2.4, .2, 2.4)), hexc('3a4a3a'))]

def s_hook(t, d, G):
    sg = t / d; items = street(t)
    o, h = walker(M(T(-3.0, 0, 1.6), Ry(.25)), DAD0, dict(DOWN, mouth='sad', eyes='wide', rarm=(.5, .2)), t); items += o
    items += character(M(T(-.6, 0, 1.0), Ry(-.4)), DENT, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(.6, .2), rprop=brush), t) + rope(h, (-.6, 3.0, 1.0))
    items += spider(3.4, -.6, t, yaw=-.3, s=.7)
    return dict(items=items, cam=fc(3.6, 1.0, sg, 40, 36, 5.0, .1), env=day_env(), ov=[st('YOUR FEAR. ON A LEAD.', t, .1, size=72, y=300, rot=-3)], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; x0 = lerp(-1.0, .6, sg); items = street(t) + [box(M(T(0, 3.5, -8.5), S(10, 7, .5)), hexc('3a8fb0'), 0, .1), box(M(T(0, 5.8, -8.2), S(7, 1.2, .2)), WHITE, .3, .05)]
    o, h = walker(M(T(x0 - 1.6, 0, 1.6), Ry(.4)), DAD0, dict(mouth='flat', eyes='tired', walk=.5, larm=(.3, .1), rarm=(.5, .2)), t); items += o
    items += character(M(T(x0 + 1.4, 0, 1.2), Ry(-.2)), DENT, dict(mouth='smile', eyes='happy', walk=.5, larm=(.1, .05), rarm=(.6, .2), rprop=brush), t) + rope(h, (x0 + 1.4, 3.0, 1.2))
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 5.0, .1), env=day_env(), ov=[tag("DAD: THE DENTIST", 300, size=84)] + ([st('TO THE SHOPS', t, d * .5, size=80, y=470, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; items = street(t)
    o, h = walker(M(T(-2.6, 0, 2.2), Ry(.4)), NAN0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(.6, .2)), t); items += o
    items += spider(1.8, -.4, t, yaw=-.4, s=.75) + rope(h, (1.6, 1.8, .6), .3)
    return dict(items=items, cam=fc(3.8, .8, sg, 40, 36, 4.6, .1), env=day_env(), ov=[tag("NAN: SPIDERS", 300, size=90)] + ([st('8 SOCKS', t, d * .6, size=90, y=470, bg=(220, 80, 150))] if sg > .6 else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; items = street(t, n=6)
    o, h = walker(M(T(-3.6, 0, 1.8), Ry(.5)), HALE, dict(mouth='shock', eyes='wide', larm=(.3, .1), rarm=(.6, .2)), t); items += o
    pts = [h]
    for i in range(5):
        x = -1.6 + 1.4 * i; z = 1.0 - .5 * i
        items += character(M(T(x, 0, z), Ry(-.3)), kid(i), dict(mouth='grin', eyes='happy', larm=(1.6 + .6 * math.sin(t * 6 + i), .6), rarm=(1.6 - .6 * math.sin(t * 6 + i), .6), jump=.2 * abs(math.sin(t * 6 + i))), t)
        pts.append((x, 2.4, z))
    for a, b in zip(pts, pts[1:]): items += rope(a, b, .25)
    return dict(items=items, cam=fc(4.4, 1.0, sg, 40, 36, 4.6, .1), env=day_env(), ov=[tag("MR HALE: YEAR SIX", 300, size=84)] + ([st('ALL 30. ONE LEAD.', t, d * .55, size=74, y=470, bg=(40, 150, 80))] if sg > .55 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t)
    o, h = walker(M(T(-.8, 0, 1.6), Ry(.25)), ARLO, dict(DOWN, mouth='flat', eyes=L, rarm=(.5, .2)), t); items += o + collar(1.6, .08, 1.6) + rope(h, (1.6, .2, 1.6), .2)
    return dict(items=items, cam=fc(2.0, 1.6, sg, 40, 35, 4.0, .1), env=day_env(), ov=[tag('ARLO, 10', 300, size=96)] + ([st('EMPTY', t, d * .55, size=100, y=470, bg=(90, 90, 100))] if sg > .55 else []), cap_y=1600)
def s_medal(t, d, G):
    sg = t / d; b = sg > .7; items = street(t)
    items += character(M(T(-1.6, 0, 1.6), Ry(.35)), MAYOR, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .4)), t)
    items += character(M(T(1.4, 0, 1.8), Ry(-.35)), ARLOM if b else ARLO, dict(DOWN, mouth='smile' if b else 'flat', eyes='happy' if b else L), t)
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 5.0, .1), env=day_env(), ov=[tag('BRAVEST KID IN TOWN', 300, size=80)] + ([st('MEDAL', t, d * .7, size=100, y=470, bg=(200, 150, 30))] if sg > .7 else []), cap_y=1600)
def s_cut(t, d, G):
    sg = t / d; b = sg > .45; items = street(t, night=True, lit=not b)
    o, h = walker(M(T(-2.6, 0, 1.6), Ry(.3)), DAD0, dict(mouth='shock' if b else 'flat', eyes='wide', larm=(.3, .1), rarm=(.6, .2)), t); items += o
    items += character(M(T(1.2, 0, 1.2), Ry(-.3)), DENT, dict(mouth='grin' if b else 'smile', eyes='wide' if b else 'happy', larm=(.1, .05), rarm=(1.2, .3), rprop=brush), t)
    items += rope(h, (1.2, 3.0, 1.2)) if not b else seg(h, h + (.4, -1.4, .2)) + seg((1.2, 3.0, 1.2), (.6, 1.4, 1.5))
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 5.0, .1), env=dark() if b else nt(), ov=[tag('CHRISTMAS EVE', 300, size=96, dark=True)] + ([st('POWER CUT', t, d * .2, size=90, y=470, bg=(20, 20, 30))] if sg > .2 else []) + ([st('SNAP', t, d * .6, size=110, y=600)] if sg > .6 else []), cap_y=1600, shake=.06 if .6 < sg < .7 else 0)
def s_chaos(t, d, G):
    sg = t / d; k = sg * 3
    if k < 1:
        x = lerp(-3, 3, k); items = street(t, night=True, lit=False) + character(M(T(x + 1.8, 0, 1.4), Ry(math.pi / 2)), DAD0, dict(mouth='shock', eyes='wide', walk=1, larm=(2.4, .4), rarm=(2.4, .4)), t)
        items += character(M(T(x - 1.6, 0, 1.4), Ry(math.pi / 2)), DENT, dict(mouth='grin', eyes='wide', walk=1, larm=(.1, .05), rarm=(1.4, .3), rprop=brush), t)
        return dict(items=items, cam=cam((x, 4.6, 21), (x, 2.6, 1.4), 40), env=dark(), ov=[st('HIGH STREET CHASE', t, .05, size=74, y=300)], cap_y=1600)
    if k < 2:
        items = ground(hexc('dfe6f0')) + church(0, 8, -6) + spider(0, -3.6, t, s=.55, y=15.2) + snow(t, (0, 0, 0), 20, 20)
        return dict(items=items, cam=cam((0, 17.5, 9), (0, 16, -5), 48), env=dark(), ov=[st('SPIDER: ON THE CHURCH', t, d / 3, size=70, y=300, bg=(40, 120, 220))], cap_y=1600)
    items = street(t, night=True, lit=False)
    for i in range(5): items += character(M(T(-3.2 + 1.6 * i, 0, 1.4 - .6 * (i % 2)), Ry(-.1 * (i - 2))), kid(i), dict(mouth='grin', eyes='happy', larm=(2.4, .5), rarm=(2.4, .5), jump=.3 * abs(math.sin(t * 7 + i))), t)
    return dict(items=items, cam=fc(3.8, 1.2, (k - 2), 40, 36, 4.4, .1), env=dark(), ov=[st('YEAR SIX: IN CHARGE', t, d * 2 / 3, size=72, y=300, bg=(40, 150, 80))], cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; items = street(t, night=True, lit=False)
    items += character(M(T(-1.6, 0, 1.6), Ry(.35)), MAYOR, dict(mouth='open', talk=1, eyes='wide', larm=(.1, .05), rarm=(1.6, .5)), t) + character(M(T(1.4, 0, 1.8), Ry(-.35)), ARLOM, dict(DOWN, mouth='flat', eyes=L), t)
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 5.0, .1), env=dark(), ov=[tag('THE MAYOR', 300, size=96, dark=True)] + ([st('ROUND THEM UP', t, d * .55, size=84, y=470)] if sg > .55 else []), cap_y=1600)
def s_round(t, d, G):
    sg = t / d; items = street(t, night=True, lit=False)
    o, h = walker(M(T(-3.4, 0, 2.6), Ry(.6)), ARLOM, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.0, .3)), t); items += o
    ends = [(-1.0, 3.0, 2.0)]; items += character(M(T(-1.0, 0, 2.0), Ry(-.4)), DENT, dict(DOWN, mouth='flat', eyes='tired'), t)
    if sg > .25: items += spider(2.4, -3.0, t, yaw=-.4, s=.6); ends.append((1.6, 1.6, -1.8))
    if sg > .5:
        for i in range(3): items += character(M(T(-.4 + 1.2 * i, 0, 3.4), Ry(-.4)), kid(i), dict(DOWN, mouth='flat', eyes='tired'), t)
        ends.append((-.4, 2.2, 3.4))
    if sg > .72:
        items += binx(4.0, 1.6) + character(M(T(4.0, -1.6, 1.6), Ry(-.4)), HALE, dict(DOWN, mouth='shock', eyes='wide'), t); ends.append((3.2, 2.4, 1.8))
    for e in ends: items += rope(h, e, .3)
    ov = [tag('ROUNDED UP', 300, size=96, dark=True)] + ([st('MR HALE: IN A BIN', t, d * .72, size=70, y=470, bg=(90, 110, 90))] if sg > .72 else [])
    return dict(items=items, cam=fc(4.0, 1.2, sg, 40, 37, 5.0, .1), env=dark(), ov=ov, cap_y=1600)
def s_lights(t, d, G):
    sg = t / d; b = sg > .5; items = street(t, night=True)
    o, h = walker(M(T(-1.8, 0, 1.8), Ry(.4)), ARLOM, dict(mouth='shock' if b else 'grin', eyes='wide' if b else 'happy', larm=(.1, .05), rarm=(.6, .2)), t); items += o
    items += character(M(T(lerp(5, 1.4, ease(min(1, sg * 1.6))), 0, 1.4), Ry(-.5)), NAN0, dict(mouth='grin', eyes='happy', larm=(2.0, .6), rarm=(2.0, .6), walk=1 - min(1, sg * 1.6)), t)
    if b: items += rope(h, (1.4, 3.4, 1.4), .3)
    return dict(items=items, cam=fc(2.8, 1.6, sg, 40, 36, 5.0, .1), env=nt(), ov=[tag('LIGHTS BACK ON', 300, size=90, dark=True)] + ([st('NOT EMPTY', t, d * .55, size=96, y=470)] if b else []), cap_y=1600, flash=max(0, .4 - t), flash_col=(1, 1, .9))
def s_nankiss(t, d, G):
    sg = t / d; b = sg > .4; items = street(t, night=True)
    o, h = walker(M(T(-1.6, 0, 1.8), Ry(.45)), ARLOM, dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(.6, .2), lean=-.15), t); items += o
    items += character(M(T(1.3, 0, 1.6), Ry(-.5)), NANL, dict(mouth='flat', eyes='closed' if b else 'happy', larm=(1.6, .7), rarm=(1.6, .7), lean=.2 if b else 0), t) + rope(h, (1.3, 3.4, 1.6), .3)
    return dict(items=items, cam=fc(2.2, 1.6, sg, 40, 34, 4.8, .1), env=nt(), ov=[tag("IT'S NAN", 300, size=100, dark=True)] + ([st("NAN'S KISSES", t, d * .4, size=90, y=470, bg=(224, 32, 58))] if b else []), cap_y=1600, vig=.3)
def s_end1(t, d, G):
    sg = t / d; b = sg > .5; items = street(t, night=True)
    items += character(M(T(-3.0, 0, 1.2), Ry(.35)), MAYOR, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.7, .1), rprop=lambda h: [cyl(M(h, T(0, -.2, .4), Rx(math.pi / 2), S(.5, .08, .5)), hexc('e8b830'), .4)] if not b else []), t)
    items += character(M(T(0, 0, 1.8)), ARLOK if b else ARLO, dict(DOWN, mouth='sad' if not b else 'flat', eyes='tired' if not b else 'wide'), t)
    items += character(M(T(2.6, 0, 1.4), Ry(-.4)), NANL, dict(mouth='grin', eyes='happy', larm=(2.0, .6), rarm=(.1, .05), lean=.15 if b else 0), t)
    return dict(items=items, cam=fc(3.2, 1.6, sg, 40, 36, 5.0, .1), env=nt(), ov=[st('MEDAL: GONE', t, .1, size=80, y=300, bg=(90, 90, 100))] + ([st('KISS: RECEIVED', t, d * .5, size=80, y=430, bg=(224, 32, 58))] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = street(t)
    o, h = walker(M(T(-.6, 0, 1.6), Ry(.25)), ARLOK, dict(DOWN, mouth='smile', eyes='happy', rarm=(.5, .2)), t); items += o + collar(1.8, .08, 1.8) + rope(h, (1.8, .2, 1.8), .2)
    return dict(items=items, cam=fc(2.0, 1.6, sg, 40, 35, 4.0, .1), env=day_env(), ov=[tag("WHAT'S ON YOUR LEAD?", 300, size=80, dark=True)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whatever you're scared of follows you around. [flat] On a lead.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.6, 'boom', .7))),
    dict(say="[n] Dad's scared of the dentist. [flat] He takes him to the shops.", fn=s_dad, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'ding', .5))),
    dict(say="[n] Nan's scared of spiders. [flat] Hers is the size of a car. She's knitted it eight socks.", fn=s_nan, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.6, 'ding', .5))),
    dict(say="[n] Mr Hale's scared of Year Six. [flat] All thirty of us. On one lead.", fn=s_hale, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.55, 'cheer', .4))),
    dict(say="[up] Me? I'm Arlo. I'm ten. [flat] My lead's empty.", fn=s_me, music=.9, pad=.4, sfx=P((.02, 'pop', .4), (.55, 'thud', .5))),
    dict(say="[n] Everyone says I'm the bravest kid in town. I hold spiders. I go to the dentist on my own. [flat] The mayor gave me a medal.", fn=s_medal, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.7, 'ding', .6))),
    dict(say="[drama] But on Christmas Eve, there's a power cut. [flat] And every lead snaps.", fn=s_cut, music=.6, pad=.35, sfx=P((.2, 'power_down', .6), (.6, 'snap', .8))),
    dict(say="[fast] The dentist chases Dad down the high street. The spider's on the church. [up] And Year Six are running the school.", fn=s_chaos, music=1.1, pad=.35, sfx=P((.02, 'whoosh', .5), (.34, 'boom', .5), (.67, 'cheer', .5))),
    dict(say="[n] The mayor says, Arlo, you're not scared of anything. [flat] Round them up.", fn=s_mayor, music=.8, pad=.35, sfx=P((.02, 'riser', .4), (.55, 'boom', .6))),
    dict(say="[n] So I do. The dentist. The spider. Year Six. [flat] And Mr Hale, who was hiding in a bin.", fn=s_round, music=1.0, pad=.4, sfx=P((.02, 'pop', .5), (.25, 'pop', .5), (.5, 'pop', .5), (.75, 'thud', .6))),
    dict(say="[n] Then the lights come back on, and Nan runs over to say well done. [drama] And suddenly, my lead's not empty.", fn=s_lights, music=.6, pad=.4, sfx=P((.02, 'ding', .4), (.55, 'boom', .7))),
    dict(say="[whisper] It's Nan. [flat] I'm scared of Nan's kisses. The big lipstick ones.", fn=s_nankiss, music=.5, pad=.4, sfx=P((.02, 'riser', .3), (.4, 'scratch', .5))),
    dict(say="[n] The mayor takes my medal back. [up] Nan gives me a kiss instead.", fn=s_end1, music=1.0, pad=.35, sfx=P((.02, 'sad_trombone', .4), (.55, 'pop', .6))),
    dict(say="[q] What's on the end of your lead? [flat] Be honest.", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.5, 'ding', .4))),
]
