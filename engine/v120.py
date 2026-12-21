"""Short 120 — 'In this town, the shortest day of the year is really short. Four minutes.' (made for the winter solstice, 21 December). School is one sentence; the football finished nil nil (nobody got to the ball); Dad has breakfast, lunch and dinner in one sandwich. Nora's (10) birthday is today: cake, candles, dark, every year; she's had forty minutes of birthday in her life. This year the town helps: Dad ties the sun to the town hall (it takes the town hall with it), Mr Hale tells it about his holiday (it goes down faster). Dark; she hadn't even cut the cake. Then Nan switches her Christmas lights on, next door, the whole street, every light in town; a plane lands. And the sun comes back up: 'what's all this?' It's never been to a party, because everyone always goes home when it leaves. So it stays: pass the parcel, blows out the candles and Dad's eyebrows. 'So if it's dark early at your house today, sorry. It's at mine.' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import classroom, class_env, kids, HALE
from v19 import pop
from v21 import GRANDAD, GARY
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v97 import house
from v103 import plane
from v104 import hall as townhall
from v110 import pitch, ball_f

OUTFILE = 'Short 120 - The Shortest Day.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 96; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1200; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Four': '4', 'four': '4', 'Forty': '40', 'forty': '40', 'nil nil.': '0-0.', "I'm ten": "I'm 10"}
HIGHLIGHT = ['shortest', 'short', '4', '40', 'minutes', '0-0', '00', 'sandwich', 'nora', 'birthday', 'dark', 'sun', 'faster', 'cake', 'lights', 'light', 'plane', 'back', 'party', 'stays', 'eyebrows', 'sorry', 'mine', 'goodbye', 'with']

NORA = dict(skin=SKIN3, shirt=hexc('ff5fa2'), sleeve=hexc('ff5fa2'), stripe=hexc('ffd23a'), pants=hexc('3a5fb0'), shoes=WHITE, hair=(hexc('1d1410'), 'bun'), scale=.82, seed=1201)
HATN = lambda c: lambda hd: [cyl(M(hd, T(0, 1.62, 0), S(.95, .4, .95)), hexc(c), .1), cyl(M(hd, T(0, 1.98, 0), S(.6, .36, .6)), WHITE, .1), ball(M(hd, T(0, 2.25, 0), S(.36)), hexc('ffd23a'), .2)]
NORA = dict(NORA, hair=(hexc('1d1410'), 'long'), head_extra=HATN('35c8d8'))
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def sun(x, y, z, s, t, mood='smile', hat=False, look=(0, 0), talk=0, gl=1.0):
    """the sun: a round orange face with turning rays"""
    m = M(T(x, y, z), S(s)); c = hexc('ffc832')
    o = [ball(M(m, S(4, 4, 3.4)), c, .82 * gl)]
    for i in range(12):
        a = i / 12 * 2 * math.pi + t * .5; L = 1.05 + .18 * math.sin(t * 5 + i * 2)
        o.append(box(M(m, Rz(a), T(0, 2.75, -.3), S(.5, L, .3)), hexc('ff9d1e'), .85 * gl, .1))
    for q in (-1, 1):
        ey = (q * .72 + look[0] * .12, .42 + look[1] * .12, 1.62)
        if mood in ('happy',): o += [box(M(m, T(q * .72 + w * .17, .42, 1.66), Rz(-w * .6), S(.42, .14, .1)), BLACK) for w in (-1, 1)]
        elif mood == 'bored': o += [box(M(m, T(q * .72, .4, 1.66), S(.52, .12, .1)), BLACK)]
        else: o += [ball(M(m, T(q * .72, .42, 1.42), S(.72, .9, .5)), WHITE, .7), ball(M(m, T(*ey), S(.34, .46, .2)), BLACK)]
        o.append(ball(M(m, T(q * 1.25, -.25, 1.3), S(.6, .4, .3)), hexc('ff8a5a'), .6))
    op = talk and abs(math.sin(t * 15)) > .3
    if op or mood in ('happy', 'shock'): o.append(ball(M(m, T(0, -.62, 1.42), S(.95 if mood != 'shock' else .6, .72, .5)), hexc('8a2a14'), .1))
    elif mood == 'smile': o += [box(M(m, T(0, -.66, 1.6), S(.62, .13, .12)), BLACK)] + [box(M(m, T(q * .4, -.57, 1.56), Rz(q * .6), S(.3, .13, .12)), BLACK) for q in (-1, 1)]
    else: o.append(box(M(m, T(0, -.66, 1.6), S(.7, .13, .12)), BLACK))
    if hat: o += [cyl(M(m, T(0, 2.2, .3), S(1.7, .7, 1.7)), hexc('ff4f8a'), .3), cyl(M(m, T(0, 2.8, .3), S(1.1, .6, 1.1)), WHITE, .3), cyl(M(m, T(0, 3.25, .3), S(.6, .4, .6)), hexc('ff4f8a'), .3), ball(M(m, T(0, 3.6, .3), S(.55)), hexc('35c8d8'), .4)]
    return o
def nenv(k=0.0): return env(nightenv(), sun_col=lerpv((.42, .44, .62), (.8, .7, .6), k), amb_sky=lerpv((.36, .37, .52), (.66, .58, .56), k))
def dusk(k):
    """day (0) -> sunset -> night (1)"""
    a = dict(day_env()); b = dict(nenv(0)); b.pop('lights', None)
    e = env_mix(a, b, k); m = max(0, 1 - abs(k - .45) / .45)
    e['sky_bot'] = lerpv(e['sky_bot'], (1.0, .5, .2), .8 * m); e['sun_col'] = lerpv(e['sun_col'], (1, .6, .3), .6 * m); return e
def cake(m, lit=True, t=0.0, n=5, cut=False):
    o = [cyl(M(m, T(0, .08, 0), S(3.2, .12, 3.2)), WHITE), cyl(M(m, T(0, .6, 0), S(2.6, 1.0, 2.6)), hexc('ff9ac0')), cyl(M(m, T(0, 1.14, 0), S(2.7, .22, 2.7)), WHITE, .1)]
    o += [ball(M(m, T(1.3 * math.sin(a), .16, 1.3 * math.cos(a)), S(.36)), WHITE) for a in [i / 12 * 6.283 for i in range(12)]]
    for i in range(n):
        x = (i - (n - 1) / 2) * .42; o.append(cyl(M(m, T(x, 1.6, .1 * (i % 2)), S(.14, .8, .14)), hexc(('35c8d8', 'ffd23a')[i % 2]), .1))
        if lit: o.append(ball(M(m, T(x, 2.12 + .03 * math.sin(t * 20 + i), .1 * (i % 2)), S(.2, .34, .2)), (1, .75, .25), 1.0))
    return o
def table(z, w=6.4): return [box(M(T(0, 2.1, z), S(w, .3, 2.6)), hexc('8a5a3a'), 0, .1), box(M(T(0, 2.29, z), S(w + .1, .08, 2.7)), hexc('bfe6ff'), .05, .02), box(M(T(0, 1.16, z + 1.36), S(w + .1, 2.3, .05)), hexc('bfe6ff'), .05, 0)]
XS = (-13.4, -6.1, 6.1, 13.4); HC = ('a85a48', '6b7a8f', 'a3866a', '5f6b5a')
def garden(t, lit=0, n=14, mid=True):
    """birthday table on the green, houses behind; lit = how many houses have their Christmas lights on"""
    o = ground(hexc('e6ecf4')) + (snow(t, (0, 0, 0), n, 18) if n else [])
    for i, x in enumerate(XS):
        o += house(x, -13, 6.6, 6.4, HC[i])
        if lit > i:
            for k in range(10):
                c = [(1, .2, .25), (.2, 1, .35), (1, .85, .2), (.35, .55, 1)][(k + int(t * 4)) % 4]
                o += [ball(M(T(x - 3.3 + k * .73, 6.6 - .25 * math.sin(k / 9 * math.pi * 3) ** 2, -9.5), S(.5)), c, 1.0), ball(M(T(x + (-3.4 if k < 5 else 3.4), 1.0 + (k % 5) * 1.25, -9.5), S(.45)), c, 1.0)]
            o += [box(M(T(x + q, 3.6, -9.62), S(1.5, 1.6, .1)), (1, .86, .45), 1.0, .03) for q in (-1.7, 1.7)]
    return o
def crowdrow(t, z=-5.0, n=9, pose=None, seed=0):
    o = []
    for i in range(n):
        x = -7 + i * 14 / (n - 1)
        if abs(x) > 1.0 or z < -4: o += character(M(T(x, 0, z + .8 * (i % 2)), Ry(-.04 * x)), folk(seed + i), dict(dict(DOWN, mouth='smile', eyes='open'), **(pose(i) if pose else {})), t)
    return o

def s_hook(t, d, G):
    sg = t / d; k = ease((sg - .12) / .75)
    items = garden(t, 0, 10) + sun(lerp(-3.4, 3.2, k), 9.6 + 3.6 * math.sin(math.pi * (.15 + .8 * k)) - 2.6 * k, -16, 1.25, t, 'smile')
    for i, (x, s) in enumerate(((-2.7, DAD0), (0, NAN0), (2.7, MUM0))): items += character(M(T(x, 0, 0), Ry(-.06 * x)), s, dict(DOWN, mouth='smile' if sg < .6 else 'flat', eyes='open', hyaw=lerp(.5, -.5, k) * -1), t)
    return dict(items=items, cam=cam((0, 5.2, 16.5), (0, 6.0, -2), 46), env=dusk(ease((sg - .5) / .45)), ov=[(ui.label_tag('21 DECEMBER', bg=(20, 20, 30), fg=(255, 210, 60), size=70), 540, 190)] + ([st('4 MINUTES', t, d * .72, size=130, y=330)] if sg > .72 else []), cap_y=1600)
def s_school(t, d, G):
    sg = t / d; b = sg > .7
    items = classroom(t) + character(M(T(0, 0, -7.6)), HALE0, dict(mouth='open' if .3 < sg < .97 else 'flat', talk=1 if .3 < sg < .97 else 0, eyes='open', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 12), .2) if sg > .4 else (.1, .05)), t)
    if not b: items += kids(t, leo=dict(mouth='flat'))
    c = cam_lerp(((0, 8.2, 9.5), (0, 4.4, -7)), ((0, 7.6, 6.5), (0, 4.6, -7.5)), sg, (44, 40))
    return dict(items=items, cam=c, env=class_env(t) if not b else env(class_env(t), amb_sky=(.4, .42, .56), sun_col=(.4, .4, .55)), ov=[(ui.label_tag('08:41 - SCHOOL STARTS' if not b else '08:42 - HOME TIME', bg=(20, 20, 30), fg=(255, 210, 60), size=62), 540, 240)], cap_y=1620)
def s_foot(t, d, G):
    sg = t / d; k = ease((sg - .3) / .6)
    items = pitch(t, 16) + ball_f(M(T(0, .55, 1.4), S(1.2)))
    for i, x in enumerate((-3.9, -1.55, 1.55, 3.9)):
        zz = -5.0 + 2.2 * min(1, sg * 1.6) + 1.2 * (i in (1, 2)); items += character(M(T(x, 0, zz), Ry(-.15 * x)), folk(i, shirt=hexc('e8303a' if i < 2 else '2f7de0'), sleeve=hexc('e8303a' if i < 2 else '2f7de0')), dict(mouth='open', eyes='wide', walk=1.1 if sg < .62 else 0, phase=t * 15 + i), t)
    return dict(items=items, cam=cam((0, 5.6, 14.0), (0, 3.6, -2), 46), env=dusk(k), ov=[(ui.label_tag('0 - 0  FULL TIME', bg=(20, 20, 30), fg=(255, 220, 60), size=92), 540, 270, 1.0, pop(t, d * .4))] if sg > .4 else [], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; Z = 3.4; b = sg > .6
    L = [('d9a04e', .5, 3.0), ('fff2d8', .25, 2.6), ('e8a020', .22, 2.4), ('8a3a22', .5, 2.8), ('5fc23a', .2, 3.1), ('c98a3a', .45, 2.7), ('fafafa', .28, 2.5), ('d42a2a', .3, 2.7), ('7a4a1c', .5, 2.8), ('5fae3a', .3, 2.6), ('ffc62a', .18, 2.9), ('d9a04e', .5, 3.0)]
    items = kitchen(t) + table(Z, 6.4); y = 2.35; n = min(len(L), 2 + int(sg / .5 * 11))
    for j, (c, h, w) in enumerate(L[:n]): items.append(box(M(T(-1.35 + .06 * math.sin(j * 2.1), y + h / 2, Z), Ry(.1 * math.sin(j)), S(w * .8, h * .88, 1.9)), hexc(c), .05, .08)); y += h * .88
    items += character(M(T(1.55, .7, Z - 2.2), Ry(-.25)), DAD0, dict(mouth='shock' if b else 'grin', eyes='wide' if b else 'happy', larm=(.1, .03), rarm=(.1, .05), hyaw=-.3 if b else 0), t)
    return dict(items=items, cam=fc(2.9, Z - .8, sg, 40, 37, 8.4, .12), env=kenv(), ov=[(ui.label_tag(x, bg=(255, 255, 255), size=56), 540 + o, 170 + i * 100, 1.0, pop(t, d * a)) for i, (x, o, a) in enumerate((('BREAKFAST', -190, .1), ('LUNCH', 190, .22), ('DINNER', -120, .34))) if sg > a], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; Z = 1.4
    items = garden(t, 0, 10) + sun(3.6, 8.6, -16, .95, t, 'smile') + character(M(T(0, 0, -.8)), NORA, dict(mouth='grin', eyes='happy' if sg > .4 else 'open', larm=(.1, .05), rarm=(2.6 + .3 * math.sin(t * 10), .2)), t)
    if sg > .42: items += [ball(M(T(x, 6.4 + .2 * math.sin(t * 2 + x), -1.6), S(1.3, 1.6, 1.3)), hexc(c), .15) for x, c in ((-2.3, 'ff4f4f'), (2.3, '35c8d8'))] + [box(M(T(x, 3.4, -1.6), S(.05, 4.6, .05)), WHITE) for x in (-2.3, 2.3)]
    return dict(items=items, cam=fc(2.3, -.4, sg, 40, 35, 7.0), env=day_env(), ov=[tag('NORA, 10', 230, size=76)] if sg < .42 else [st('BIRTHDAY: TODAY', t, d * .44, bg=(255, 80, 150), size=96, y=250)], cap_y=1600)
def s_every(t, d, G):
    sg = t / d; Z = 2.4; yrs = (7, 8, 9, 10); u = min(.999, max(0, sg / .5)); b = sg > .5
    if not b:
        i = int(u * 3); f = u * 3 - i; dk = f > .62
        items = garden(t, 0, 0) + table(Z, 5.2) + cake(M(T(1.15, 2.34, Z), S(.8)), True, t, 3 + i) + character(M(T(-1.0, .7, Z - 2.2), S(.78 + .09 * i)), NORA, dict(mouth='grin' if not dk else 'flat', eyes='happy' if not dk else 'tired', larm=(.1, .05), rarm=(.1, .05)), t)
        return dict(items=items, cam=fc(2.2, Z - .6, .5, 40, 38, 6.8, .14), env=dusk(1 if dk else 0), ov=[(ui.label_tag(f'BIRTHDAY {yrs[i]}', bg=(20, 20, 30), fg=(255, 210, 60), size=78), 540, 250)], cap_y=1600)
    items = garden(t, 0, 10) + character(M(T(0, 0, .4)), NORA, dict(DOWN, mouth='flat', eyes='open' if sg < .8 else 'tired'), t)
    return dict(items=items, cam=fc(1.9, .4, sg, 38, 34, 6.4), env=dusk(.85), ov=[(ui.label_tag('10 YEARS x 4 MINUTES', bg=(255, 255, 255), size=60), 540, 220), st('= 40 MINUTES', t, d * .72, size=104, y=340)] if sg > .72 else [(ui.label_tag('10 YEARS x 4 MINUTES', bg=(255, 255, 255), size=60), 540, 220)], cap_y=1600)
def s_rope(t, d, G):
    sg = t / d; b = sg > .62; k = ease((sg - .6) / .4) ** 1.2
    items = ground(hexc('e6ecf4')) + [i for x in (-15, 14) for i in tree_pine(x, -14, 1.6, snow=True)]
    hx = -3.2 + 7.5 * k; hy = 4.5 * k; sx, sy = lerp(3.4, 5.6, k), lerp(15.4, 17.4, k)
    items += [('%s' % i[0], M(T(hx + 3.2, hy, 0), Rz(.28 * k), i[1]), *i[2:]) for i in townhall(-3.2, -12, t)] + sun(sx, sy, -11, .95, t, 'smile' if not b else 'shock', look=(-1, -1))
    a = np.array((hx + .6, hy + 11.0, -9.6)); c_ = np.array((sx - 1.6, sy - .6, -9.6)); v = c_ - a; L = float(np.linalg.norm(v)); mid = (a + c_) / 2
    items += [box(M(T(*mid), Rz(math.atan2(v[1], v[0])), S(L, .28, .28)), hexc('b5783a'), .1, .05)]
    items += character(M(T(-1.8, 0, 1.4), Ry(.15)), DAD0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.6, .1)) if not b else dict(DOWN, mouth='shock', eyes='wide', hyaw=.4), t) + character(M(T(1.7, 0, 1.4), Ry(-.15)), NORA, dict(DOWN, mouth='grin' if not b else 'shock', eyes='happy' if not b else 'wide'), t)
    return dict(items=items, cam=cam((0, 6.4, 20), (0, 8.4, -4), 50), env=dusk(.2 * k), ov=[st('THERE GOES THE TOWN HALL', t, d * .72, size=62, y=220)] if sg > .72 else [], cap_y=1640, shake=.12 if b else 0)
def s_bore(t, d, G):
    sg = t / d; b = sg > .62; k = ease((sg - .62) / .3)
    items = garden(t, 0, 0) + sun(2.6, lerp(6.6, -3.4, k), -4.5, .95, t, 'bored', look=(-.6, 0))
    items += character(M(T(-1.55, 0, .2), Ry(.3)), HALE0, dict(mouth='open' if not b else 'flat', talk=1 if not b else 0, eyes='closed' if not b else 'wide', larm=(.1, .05), rarm=(1.2 + .2 * math.sin(t * 7), .4)), t)
    c = cam((.2, 5.6, 16.5), (.2, 5.2, -2), 44)
    return dict(items=items, cam=c, env=dusk(.25 + .55 * k), ov=[bub(c, (-1.55, 6.6, .2), 'SO THE CARAVAN|HAD TWO DOORS', 'say', 58)] if not b else [st('WENT DOWN FASTER', t, d * .72, size=92, y=260)] if sg > .72 else [], cap_y=1600)
def s_dark(t, d, G):
    sg = t / d; Z = 2.4; b = sg > .42; k = min(1, max(0, (sg - .3) / .12))
    items = garden(t, 0, 0) + table(Z, 5.6) + cake(M(T(1.2, 2.34, Z), S(.85)), not b, t) + character(M(T(-1.05, .75, Z - 2.2)), NORA, dict(mouth='open' if not b else 'sad', eyes='wide' if not b else 'open', brows='sad' if b else None, larm=(.1, .05), rarm=(1.5, .1), tear=sg > .7, rprop=lambda h: [box(M(h, T(0, 0, .7), S(.12, .35, 1.2)), hexc('d8dde6'), .2, .02), box(M(h, T(0, 0, .1), S(.2, .4, .5)), hexc('5a3a22'))]), t)
    n = 3 - min(2, int(sg / .13))
    e = dusk(.45 + .55 * k); e = env(e, amb_sky=lerpv(e['amb_sky'], (.33, .34, .5), k))
    return dict(items=items, cam=fc(2.3, Z - .6, sg, 40, 35, 7.0, .14), env=e, ov=[(ui.label_tag(str(n), bg=(230, 40, 40), fg=(255, 255, 255), size=170), 540, 260)] if sg < .38 else [], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; n = 0 if sg < .3 else 1 if sg < .55 else 2 if sg < .72 else 3 if sg < .8 else 4
    if sg < .5:
        items = ground(hexc('e6ecf4')) + house(0, -6, 9, 8, 'a85a48'); on = sg > .3
        if on:
            for k in range(14):
                c = [(1, .2, .25), (.2, 1, .35), (1, .85, .2), (.35, .55, 1)][(k + int(t * 4)) % 4]; items += [ball(M(T(-4.6 + k * .71, 7.9 - .3 * math.sin(k * 1.1) ** 2, -2.6 + .9), S(.55)), c, 1.0)] + [ball(M(T(s * 4.7, .8 + (k % 7) * 1.1, -1.7), S(.5)), c, 1.0) for s in (-1, 1)]
        items += character(M(T(0, 0, 1.6)), NAN0, dict(mouth='flat' if not on else 'grin', eyes='open', larm=(.1, .05), rarm=(1.5, .1), rprop=lambda h: [box(M(h, T(0, .1, .3), S(.9, .5, .4)), WHITE, .2, .06), box(M(h, T(0, .4, .3), S(.35, .2, .2)), hexc('d42a2a' if not on else '35d060'), .6, .03)]), t)
        e = nenv(.35 if on else 0); e = env(e, lights=[((0, 7, 3), (1.3, 1.0, .6), 20)] if on else [])
        return dict(items=items, cam=fc(3.0, 1.2, sg, 40, 38, 8.4), env=e, ov=[st('CLICK', t, d * .3, bg=(40, 170, 80), size=130, y=250)] if on else [], cap_y=1600)
    items = garden(t, n, 0) + character(M(T(0, 0, 2.6), Ry(math.pi - .5)), NORA, dict(DOWN, mouth='open', eyes='wide', hyaw=-.5), t)
    return dict(items=items, cam=cam((0, 5.6, 17), (0, 4.8, -8), 52), env=nenv(.12 * n), ov=[], cap_y=1600)
def s_plane(t, d, G):
    sg = t / d; b = sg > .5; k = eout((sg - .42) / .25)
    items = garden(t, 4, 0) + [box(M(T(x, 9, -13), Rz(.25 * math.sin(t * 1.3 + x)), T(0, 8, 0), S(.7, 18, .3)), (1, .95, .7), .75, 0) for x in (-9, 0, 9)] * (not b)
    items += crowdrow(t, -4.4, 8, lambda i: dict(rarm=(2.6, .15), eyes='happy', rprop=lambda h: [ball(M(h, T(0, -.1, .1), S(.6)), (1, .95, .6), 1.0)]) if not b else dict(mouth='shock', eyes='wide'), 20)
    if sg > .42:
        items += [(i[0], M(T(lerp(22, 1.0, k), lerp(14, .2, k), -.5), i[1]), *i[2:]) for i in plane(M(T(0, 2.2, 0), S(.5)))]
    return dict(items=items, cam=cam((0, 6.2, 17), (0, 5.2, -5), 52), env=nenv(.7), ov=[st('WRONG AIRPORT', t, d * .68, size=96, y=250)] if sg > .68 else [], cap_y=1600, shake=.15 if .55 < sg < .68 else 0)
def s_back(t, d, G):
    sg = t / d; k = ease((sg - .1) / .4); b = sg > .52
    items = garden(t, 4, 0) + sun(0, lerp(-4, 7.0, k), -7.5, 1.35, t, 'smile' if not b else 'shock' if sg < .6 else 'smile', look=(.7 * math.sin(t * 3), -.6), talk=b and sg < .95)
    items += character(M(T(-2.9, 0, .2), Ry(2.7)), DAD0, dict(DOWN), t) + character(M(T(2.7, 0, .2), Ry(-2.7)), NORA, dict(DOWN), t)
    c = cam((0, 5.4, 17), (0, 5.8, -5), 48)
    return dict(items=items, cam=c, env=dusk(lerp(.95, .1, k)), ov=[bub(c, (0, 10.6, -5), "WHAT'S ALL THIS?", 'say', 78, dy=-20)] if b else [], cap_y=1600)
def s_never(t, d, G):
    sg = t / d; b = sg > .45; w = ease((sg - .45) / .5)
    items = garden(t, 4, 0) + sun(0, 6.8, -6, 1.2, t, 'smile' if b else 'smile', look=(0, -1))
    if b: # flashback: everyone walks off home when it sets
        items = garden(t, 0, 0) + sun(0, lerp(6.6, 4.6, w), -8, 1.2, t, 'flat', look=(0, -1))
        for i in range(6): x = (-1, 1)[i % 2] * (1.8 + 1.6 * (i // 2) + 4 * w); items += character(M(T(x, 0, .5 - .9 * (i // 2)), Ry((-1, 1)[i % 2] * 1.3)), folk(i + 6), dict(walk=.8, phase=t * 9 + i, mouth='flat', eyes='open'), t)
        return dict(items=items, cam=cam((0, 5.0, 15), (0, 5.0, -4), 47), env=dusk(.45), ov=[(ui.label_tag('EVERY SINGLE NIGHT', bg=(255, 255, 255), size=62), 540, 230)], cap_y=1600)
    items += character(M(T(0, 0, 3.0), Ry(math.pi - .6)), NORA, dict(DOWN, hyaw=-.3), t)
    return dict(items=items, cam=cam((0, 4.9, 13.5), (0, 5.2, -4), 45), env=dusk(.12), ov=[st('FIRST PARTY EVER', t, d * .12, bg=(255, 80, 150), size=92, y=250)], cap_y=1600)
def s_party(t, d, G):
    sg = t / d; Z = 2.6; n = 0 if sg < .38 else 1 if sg < .68 else 2
    items = garden(t, 4, 0) + table(Z, 6.2)
    if n == 0:
        kx = lerp(-2.6, 2.2, ease(sg / .3)); items += gift(M(T(kx, 3.4 + .8 * math.sin(math.pi * min(1, sg / .3)), Z - .2), Ry(t * 2)), hexc('ff4f8a'), s=1.4)
        items += sun(1.6, 5.2, Z - 5.0, .85, t, 'happy', hat=True) + character(M(T(-2.0, .7, Z - 2.2), Ry(.2)), NORA, dict(mouth='grin', eyes='happy', larm=(1.6, .2), rarm=(1.6, .2)), t); ov = []
    else:
        items += cake(M(T(-.3, 2.34, Z), S(.85)), n == 1 and sg < .52, t)
        blow = .5 < sg < .68
        items += sun(-1.6, 5.4, Z - 5.0, .85, t, 'shock' if blow else 'happy', hat=True, look=(.6, -1))
        D2 = dict(DAD0)
        items += character(M(T(2.0, .7, Z - 2.1), Ry(-.2)), D2, dict(DOWN, mouth='smile' if n == 1 and sg < .52 else 'shock' if n == 1 else 'flat', eyes='open' if n == 2 else 'happy' if sg < .52 else 'wide', brows='up' if sg < .55 else None), t)
        if sg > .55: items += [ball(M(T(2.0 + .25 * q + .15 * math.sin(t * 3 + q), 6.6 + ((t * .9 + q * .37) % 1.2), Z - 1.8), S(.35 * (1 - ((t * .9 + q * .37) % 1.2) / 1.5))), (.3, .3, .33), .1) for q in (-1, 0, 1)]
        ov = [st('EYEBROWS: GONE', t, d * .72, size=100, y=230)] if sg > .72 else []
    return dict(items=items, cam=fc(3.0, Z - 1.5, sg, 40, 38, 8.8, .12), env=day_env(), ov=ov, cap_y=1600, flash=.35 * max(0, 1 - abs(sg - .53) / .03), flash_col=(255, 190, 90))
def s_end(t, d, G):
    sg = t / d; Z = 2.6; b = sg > .5
    items = garden(t, 4, 8) + table(Z, 6.2) + [cyl(M(T(x, 2.4, Z), S(1.6, .1, 1.6)), WHITE) for x in (-1.6, 1.6)] + [box(M(T(x, 2.75, Z), Ry(.5), S(.9, .6, .7)), hexc('ff9ac0'), .05, .06) for x in (-1.6, 1.6)]
    items += sun(1.55, 5.3, Z - 4.6, .85, t, 'happy' if b else 'smile', hat=True) + character(M(T(-1.8, .8, Z - 2.1), Ry(.15)), NORA, dict(mouth='open' if not b else 'grin', talk=.7 if sg < .9 else 0, eyes='open' if not b else 'happy', larm=(.1, .05), rarm=(1.3, .1) if b else (.1, .05)), t)
    return dict(items=items, cam=fc(2.9, Z - 1.5, sg, 40, 35, 8.2, .12), env=day_env(), ov=[tag('IS IT DARK AT YOURS?', 230, dark=True, size=64)] if b else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, the shortest day of the year is really short. [flat] Four minutes.", fn=s_hook, music=1.0, pad=.2, sfx=P((.02, 'whoosh', .4), (.72, 'boom', .6))),
    dict(say="[n] School is one sentence. [flat] Good morning class, goodbye class.", fn=s_school, music=1.0, pad=.15, sfx=P((.02, 'ding', .4), (.7, 'door', .6))),
    dict(say="[n] The football finished nil nil. [flat] Nobody got to the ball.", fn=s_foot, music=1.0, pad=.15, sfx=P((.02, 'whoosh', .4), (.4, 'pop', .5))),
    dict(say="[n] Dad has breakfast, lunch and dinner. [flat] In one sandwich.", fn=s_dad, music=1.0, pad=.15, sfx=P((.1, 'pop', .5), (.22, 'pop', .5), (.34, 'pop', .5), (.62, 'thud', .6))),
    dict(say="[up] Me? I'm Nora. [n] And today's my birthday.", fn=s_me, music=.9, pad=.1, sfx=P((.02, 'whoosh', .4), (.44, 'ding', .5))),
    dict(say="[n] Every year, cake, candles, dark. [flat] I'm ten. I've had forty minutes of birthday.", fn=s_every, music=.8, pad=.2, sfx=P((.1, 'power_down', .3), (.27, 'power_down', .3), (.43, 'power_down', .3), (.72, 'boom', .5))),
    dict(say="[n] This year, everyone tries to help. Dad ties the sun to the town hall. [flat] It takes the town hall with it.", fn=s_rope, music=1.1, pad=.15, sfx=P((.05, 'whoosh', .4), (.62, 'riser', .5), (.74, 'boom', .6))),
    dict(say="[n] Mr Hale tells it about his caravan, to slow it down. [flat] It goes down faster.", fn=s_bore, music=.9, pad=.15, sfx=P((.02, 'pop', .4), (.64, 'whoosh', .6))),
    dict(say="[drama] Three, two, one. Dark. [sad] I hadn't even cut the cake.", fn=s_dark, music=.3, pad=.5, sfx=P((.03, 'snap', .5), (.15, 'snap', .5), (.27, 'snap', .5), (.4, 'power_down', .7))),
    dict(say="[n] Then, Nan switches her Christmas lights on. Then next door. Then the whole street.", fn=s_nan, music=.6, pad=.15, sfx=P((.3, 'snap', .8), (.55, 'snap', .6), (.72, 'snap', .6), (.8, 'ding', .5))),
    dict(say="[up] Every single light in town. [flat] A plane lands. It wasn't meant to.", fn=s_plane, music=1.0, pad=.25, sfx=P((.02, 'riser', .4), (.42, 'whoosh', .7), (.56, 'thud', .8))),
    dict(say="[drama] And then, the sun comes back up. [q] It goes, what's all this?", fn=s_back, music=.4, pad=.4, sfx=P((.05, 'riser', .6), (.52, 'ding', .5))),
    dict(say="[n] It's never been to a party before. [sad] Everyone always goes home when it leaves.", fn=s_never, music=.6, pad=.4, sfx=P((.1, 'pop', .4),)),
    dict(say="[up] So it stays. We play pass the parcel. It blows out the candles. [flat] And Dad's eyebrows.", fn=s_party, music=1.1, pad=.4, sfx=P((.02, 'cheer', .5), (.5, 'whoosh', .7), (.72, 'boom', .5))),
    dict(say="[n] So if it's dark early at your house today, sorry. [flat] It's at mine.", fn=s_end, music=.9, pad=1.0, sfx=P((.5, 'ding', .5),)),
]
