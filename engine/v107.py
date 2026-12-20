"""Short 107 — 'In this town, the mirrors show you what you'll look like in five minutes.' Dad's covered in gravy (he hasn't made it yet); everyone looks in the barber's mirror and leaves; Mr Hale checks his every morning, then goes back to bed. Ivy (10) is the only one who never looks: she likes surprises. Christmas Eve Mum looks in the mirror and she isn't there. Nor is Dad. Nor is Nan. Every mirror in town is empty. Five minutes left, so everyone confesses: Dad ate the advent calendars; Grandad can't drive (he drives the school bus); Nan says Ivy's her favourite, in front of all the others. One minute: everyone's staring at the mirror, so Ivy looks out of the window. It's snowing. It's never snowed here before. The whole town runs outside, and that's why nobody was in the mirror. Best Christmas ever (Grandad's not allowed the bus). She did look once, that night: she was smiling, so she went to find out why. Would you look? ~65s story."""
import math, random, functools
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v21 import GRANDAD, GARY
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from v95 import busfront, classr

OUTFILE = 'Short 107 - Five Minute Mirrors.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 108; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1070; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'five minutes.': '5 minutes.'}
HIGHLIGHT = ['mirrors', 'mirror', 'five', 'minutes', '5', 'gravy', 'leaves', 'bed', 'ivy', 'never', 'surprises', 'nobodys', 'nobody', 'empty', 'confessing', 'advent', 'drive', 'bus', 'favourite', 'minute', 'window', 'snowing', 'outside', 'look', 'smiling', 'why', 'there']

IVY = dict(skin=SKIN2, shirt=hexc('ffd23a'), sleeve=hexc('ffd23a'), pants=hexc('5a3fa0'), hair=(hexc('2a1710'), 'long'), scale=.82, seed=1071)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
GOLD = hexc('e0a92e')
def mirror(m, w=3.6, h=7.4, inside=None, y0=.5, bg='a9cfe6'):
    """standing mirror; front at m's z=0, facing +z. inside(m2) -> items placed behind the glass"""
    o = [box(M(m, T(0, y0 + h / 2, -2.3), S(w, h, .2)), hexc(bg), .55, 0), box(M(m, T(0, y0 + .02, -1.15), S(w, .1, 2.3)), hexc('8fb4cc'), .35, 0)]
    o += [box(M(m, T(s * w / 2, y0 + h / 2, -1.15), S(.1, h, 2.3)), hexc('8fb8d2'), .45, 0) for s in (-1, 1)]
    o += [box(M(m, T(s * (w / 2 + .15), y0 + h / 2, .05), S(.5, h + .9, .5)), GOLD, .12, .12) for s in (-1, 1)] + [box(M(m, T(0, y0 + q * h, .05), S(w + .7, .5, .5)), GOLD, .12, .12) for q in (0, 1)]
    o += [box(M(m, T(-.9, y0 + h * .74, -2.15), Rz(-.7), S(.22, 2.6, .05)), WHITE, .9, 0), box(M(m, T(-.4, y0 + h * .7, -2.15), Rz(-.7), S(.12, 1.8, .05)), WHITE, .9, 0)]
    return o + (inside(M(m, T(0, y0 + .05, -1.2))) if inside else [])
def gravy(hd):
    g = hexc('6a3a14'); return [box(M(hd, T(0, 1.36, 0), S(1.5, .34, 1.5)), g, .08, .15)] + [box(M(hd, T(x, 1.15 - l / 2, .68), S(.24, l, .14)), g, .08, .07) for x, l in ((-.5, .9), (-.15, .45), (.2, .75), (.5, .4))] + [box(M(hd, T(s * .7, .95, .1), S(.14, .8, .5)), g, .08, .07) for s in (-1, 1)] + [box(M(hd, T(.1, -.9, .56), S(1.2, 1.0, .08)), g, .08, .3)]
def splat(hd):
    o = []
    r = random.Random(3)
    for c in ('ff4fa0', '3adf7a', 'ffd23a', '4fb0ff'):
        for _ in range(3): o.append(box(M(hd, T(r.uniform(-.5, .5), r.uniform(.15, 1.2), .64), S(r.uniform(.16, .34), r.uniform(.16, .34), .05)), hexc(c), .2, .1))
    return o + [cyl(M(hd, T(.1, 1.9, 0), Rz(.15), S(1.2, 1.0, 1.2)), hexc('ff4fa0'), .1), cyl(M(hd, T(.1, 1.42, 0), Rz(.15), S(1.45, .14, 1.45)), hexc('ff4fa0'), .1)]
def hook_scene(t, style, refl, pose, rpose, b, room_=None, x=-1.7, yaw=.25, dz=0):
    items = (room_ or lounge_)(t) + mirror(M(T(1.5, 0, -1.2 + dz), Ry(-.12)), inside=(lambda m: character(M(m, S(.92)), refl, rpose, t)))
    return items + character(M(T(x, 0, .9 + dz), Ry(yaw)), style, pose, t)
def fr(sg, a=40, b=38, h=8.8, w=3.2, dz=0): return frame_cam([(-w + .3, 0, dz), (w, 0, dz)], (0, .07, 1), fov=lerp(a, b, ease(sg)), margin=1.04, height=h)

def s_hook(t, d, G):
    sg = t / d; b = sg > .5; F = folk(4, shirt=WHITE, sleeve=WHITE)
    items = hook_scene(t, F, dict(F, head_extra=splat, shirt=hexc('ff8ac0')), dict(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide', rarm=(2.6, -.1) if not b else (.5, .5), larm=(.1, .05), hyaw=.15), dict(DOWN, mouth='flat', eyes='tired'), b)
    return dict(items=items, cam=fr(sg), env=cosy(t), ov=[tag('IN THIS TOWN', 150)] + ([st('+5 MINUTES', t, d * .55, size=120, y=320)] if sg > .55 else []), cap_y=1580)
def s_gravy(t, d, G):
    sg = t / d; b = sg > .56
    items = hook_scene(t, DAD0, dict(DAD0, head_extra=gravy), dict(mouth='smile' if not b else 'flat', eyes='open' if not b else 'wide', larm=(.1, .05), rarm=(1.5, .2) if b else (.1, .05), rprop=(lambda h: [box(M(h, T(0, .1, .5), S(.9, .7, 1.3)), WHITE, .05, .2)]) if b else None), dict(DOWN, mouth='sad', eyes='tired'), b, kitchen, dz=4)
    return dict(items=items, cam=fr(sg, dz=4), env=kenv(), ov=[tag('NOW', 250, size=70)] if not b else [st('GRAVY: NOT MADE YET', t, d * .62, bg=(122, 72, 30), size=76, y=290)] if sg > .62 else [], cap_y=1600)
def s_barber(t, d, G):
    sg = t / d; b = sg > .62; F = folk(2, skin=SKIN, hair=(hexc('3a2415'), 'curly'))
    BAD = lambda hd: [box(M(hd, T(0, 1.3, 0), S(1.36, .2, 1.36)), hexc('3a2415'), 0, .03), box(M(hd, T(0, 1.36, 0), S(.5, .2, 1.4)), F['skin'], 0, .02), box(M(hd, T(.45, 1.65, .3), Rz(-.2), S(.16, .7, .16)), hexc('3a2415')), box(M(hd, T(-.5, 1.6, -.1), Rz(.3), S(.16, .5, .16)), hexc('3a2415'))]
    BARB = dict(skin=SKIN3, shirt=WHITE, sleeve=WHITE, pants=hexc('22283a'), hair=(hexc('111111'), 'flat'), tie=hexc('d42a2a'), seed=1072)
    rm = lambda t: room(floor=hexc('d8dce4'), wall=hexc('8fc7c0'), wall2=hexc('7ab8b0'), w=26, d=18, h=26) + ground(hexc('d8dce4'), y=-.04)
    items = rm(t) + mirror(M(T(1.5, 0, -1.6), Ry(-.12)), inside=None if b else (lambda m: character(M(m, S(.92)), dict(F, hair=None, head_extra=BAD), dict(DOWN, mouth='sad', eyes='open'), t)))
    if not b: items += character(M(T(-1.3, 0, 1.0), Ry(.2)), F, dict(mouth='smile' if sg < .4 else 'shock', eyes='open' if sg < .4 else 'wide', larm=(.1, .05), rarm=(.1, .05) if sg < .4 else (2.6, .1)), t)
    else: k = (sg - .62) / .38; items += character(M(T(-.2 - 5.5 * k, 0, 1.9), Ry(-1.0)), F, dict(walk=1.2, phase=t * 16, mouth='shock', eyes='wide'), t)
    items += character(M(T(-3.3, 0, -2.2), Ry(.35)), BARB, dict(mouth='smile' if not b else 'sad', eyes='open', rarm=(1.5, .1), larm=(.1, .05), rprop=lambda h: [box(M(h, T(s * .12, .1, .6), Ry(s * .22), S(.1, .1, 1.1)), hexc('c8d0dc'), .2, 0) for s in (-1, 1)]), t)
    c = frame_cam([(-3.4, 0, 0), (3.2, 0, 0)], (0, .07, 1), fov=40, margin=1.04, height=8.8)
    return dict(items=items, cam=c, env=kenv(), ov=[tag('CUSTOMERS THIS YEAR: 0', 250, size=58)] if b else [], cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; b = sg > .58
    PJ = dict(HALE0, shirt=hexc('7aa8e0'), sleeve=hexc('7aa8e0'), pants=hexc('7aa8e0'), tie=None, stripe=WHITE)
    from v3 import bedroom
    if not b:
        mess = lambda hd: [ball(M(hd, T(x, y, z), S(.34)), WHITE, .2) for x, y, z in ((-.3, 1.5, .2), (.4, 1.45, .1), (0, 1.5, -.4))] + [box(M(hd, T(.35, 1.0, .66), S(.5, .7, .04)), hexc('ffe14a'), .2, 0), box(M(hd, T(.66, .6, .1), Rz(.3), S(.9, .12, .12)), hexc('f2a922'), .1)]
        items = bedroom(t) + [box(M(T(0, 18, -10), S(60, 13, .4)), hexc('bcd3e8'), 0, 0)] + mirror(M(T(1.5, 0, -1.2), Ry(-.12)), inside=lambda m: character(M(m, S(.92)), dict(HALE0, head_extra=mess), dict(mouth='pant', eyes='tired', larm=(.6, .4), rarm=(.6, .4)), t)) + character(M(T(-1.7, 0, .9), Ry(.25)), PJ, dict(mouth='flat', eyes='open' if sg < .4 else 'wide', rarm=(.1, .05), larm=(.1, .05)), t)
        return dict(items=items, cam=fr(sg), env=kenv(), ov=[tag('MY TEACHER, 7AM', 250, size=66)], cap_y=1600)
    items = bedroom(t) + [box(M(T(0, 18, -10), S(60, 13, .4)), hexc('bcd3e8'), 0, 0), box(M(T(0, 1.0, 0), S(5.2, 2.0, 7)), hexc('6b4a33'), 0, .1), box(M(T(0, 2.5, -2.6), S(3.6, .8, 1.8)), WHITE, 0, .35)]
    items += character(M(T(0, 2.75, 1.8), Rx(-math.pi / 2 + .25)), PJ, dict(DOWN, mouth='flat', eyes='closed'), t) + [box(M(T(0, 2.75, 1.2), S(5.0, 1.5, 4.6)), hexc('e85d5d'), 0, .35)]
    c = cam((0, 9.2, 10.5), (0, 3.4, -1.2), 44)
    return dict(items=items, cam=c, env=kenv(), ov=[(ui.label_tag('NOPE', bg=(20, 20, 30), fg=(255, 220, 60), size=120), 540, 330, 1.0, pop(t, d * .64))] if sg > .64 else [], cap_y=1500)
def s_me(t, d, G):
    sg = t / d; b = sg > .42
    ph = t * 9; x = lerp(-2.4, 1.2, ease((sg - .42) / .4)) if b else 0
    items = lounge_(t) + [i for q in (-2.6, 2.4) for i in mirror(M(T(q, 0, -3.6)), w=2.8, h=6.4)]
    if not b: items += character(M(T(0, 0, 1.4)), IVY, dict(mouth='smile', eyes='open', rarm=(2.4 + .3 * math.sin(t * 9), .3), larm=(.1, .05)), t)
    else: items += character(M(T(x, 0, .6), Ry(.85 if sg < .82 else 0)), IVY, dict(walk=.8 if sg < .82 else 0, phase=ph, mouth='smile' if sg < .82 else 'grin', eyes='closed' if sg < .82 else 'happy', larm=(2.0, -.35) if sg < .82 else (.1, .05), rarm=(1.2, .2) if sg < .82 else (.1, .05)), t)
    c = frame_cam([(-2.0, 0, 1.4), (2.0, 0, 1.4)], (0, .07, 1), fov=lerp(39, 37, sg), margin=1.06, height=7)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('IVY, 10', 250, size=76)] if not b else [st('NEVER LOOKS', t, d * .5, size=112, y=290)] if sg > .5 else [], cap_y=1580)
def empty(t, s, sg, d, at, lab=None, rm=None, e=None):
    b = sg > at; dz = 4 if rm is kitchen else 0
    items = (rm or lounge_)(t) + mirror(M(T(1.5, 0, -1.2 + dz), Ry(-.12))) + character(M(T(-1.7, 0, .9 + dz), Ry(.25)), s, dict(mouth='smile' if not b else 'shock', eyes='open' if not b else 'wide', larm=(.1, .05) if not b else (.5, .6), rarm=(.1, .05) if not b else (2.3 + .2 * math.sin(t * 16), .1), hyaw=.1), t)
    return dict(items=items, cam=fr(sg, dz=dz), env=e or cosy(t), ov=[lab] if lab else [], cap_y=1600, shake=.05 if b else 0)
def s_mum(t, d, G):
    sg = t / d
    return empty(t, MUM0, sg, d, .66, tag('CHRISTMAS EVE', 250, size=66) if sg < .7 else st("WHERE'S MUM?", t, d * .7, size=110, y=290))
def s_gone(t, d, G):
    sg = t / d; n = 0 if sg < .36 else 1 if sg < .68 else 2
    return empty(t, (DAD0, NAN0, GD)[n], sg - (0, .36, .68)[n], d, .12, st(('NO DAD', 'NO NAN', 'NOBODY')[n], t, d * (.16, .5, .74)[n], size=130, y=290) if sg > (.16, .5, .74)[n] else None, (kitchen, lounge_, lounge_)[n], (kenv(), None, None)[n])
def s_town(t, d, G):
    sg = t / d
    items = ground(hexc('8a8f9c')) + [box(M(T(0, 12, -9), S(60, 40, .4)), hexc('7a4b8a'), 0, 0)]
    for i in range(3):
        for j in range(2): items += mirror(M(T((i - 1) * 3.5, 4.1 * j + 4.2, -5)), w=2.2, h=2.9)
    for i, (x, z, s) in enumerate(((-3.2, 0, GARY), (0, .6, HALE0), (3.2, 0, folk(5)))): items += character(M(T(x, 0, z), Ry(-.1 * x)), s, dict(mouth='shock', eyes='wide', talk=1, larm=(2.6 + .2 * math.sin(t * 15 + i), .4) if i == 0 else (.2, .1), rarm=(2.6 - .2 * math.sin(t * 15 + i), .4) if i == 2 else (.2, .1), jump=.2 * abs(math.sin(t * 11 + i))), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .06, 1), fov=42, margin=1.04, height=12.5)
    return dict(items=items, cam=c, env=env(kenv(), shadow_size=28), ov=[st('EVERY MIRROR: EMPTY', t, d * .5, size=78, y=200)] if sg > .5 else [tag('THE MIRROR SHOP', 200, size=62)], cap_y=1640, shake=.1)
def clk(s): return (ui.label_tag(s, bg=(214, 30, 40), fg=WHITE if False else (255, 255, 255), size=130), 540, 270)
def s_five(t, d, G):
    sg = t / d; b = sg > .42
    items = lounge_(t)
    if not b:
        for i, (x, z, s) in enumerate(((-3.0, -.6, MUM0), (3.0, -.6, DAD0), (0, -1.8, NAN0))): items += character(M(T(x + .5 * math.sin(t * 6 + i * 2), 0, z), Ry(.8 * math.sin(t * 5 + i))), s, dict(mouth='shock', eyes='wide', walk=1, phase=t * 15 + i, larm=(2.8, .3), rarm=(2.8, .3)), t)
        items += character(M(T(0, 0, 1.6)), IVY, dict(DOWN, mouth='flat', eyes='open'), t)
    else:
        for i, (x, z, s) in enumerate(((-2.6, 0, MUM0), (0, -.6, GD), (2.6, 0, DAD0))): items += character(M(T(x, 0, z), Ry(-.12 * x)), s, dict(mouth='open', talk=1, eyes='closed' if i != 1 else 'wide', brows='sad', larm=(1.5, -.45), rarm=(1.5, -.45), hroll=.06 * math.sin(t * 9 + i)), t)
    c = frame_cam([(-3.3, 0, 0), (3.3, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=cosy(t), ov=[clk('5:00' if sg < .5 else '4:%02d' % (59 - int((sg - .5) * 40)))], cap_y=1600, shake=.08 if not b else 0)
def cal(h): return [box(M(h, T(.1, .4, .55), Rx(1.2), S(2.0, 2.4, .25)), hexc('c8202c'), .05, .03)] + [box(M(h, T(.1, .4, .55), Rx(1.2), T(-.6 + i * .4, .75 - j * .5, .14), S(.28, .34, .05)), BLACK if (i + j) % 4 else hexc('ffd23a'), .1, 0) for i in range(4) for j in range(4)]
def s_conf(t, d, G):
    sg = t / d; n = 0 if sg < .37 else 1 if sg < .6 else 2
    if n == 0:
        items = lounge_(t) + character(M(T(0, 0, .8), Ry(.05)), DAD0, dict(mouth='sad', talk=1, eyes='open', brows='sad', tear=True, larm=(.95, -.15), rarm=(.95, -.15), lprop=lambda h: cal(M(h, T(.9, -.75, .2)))), t)
        c = frame_cam([(-2.2, 0, .8), (2.2, 0, .8)], (0, .09, 1), fov=38, margin=1.04, height=8); return dict(items=items, cam=c, env=cosy(t), ov=[clk('3:30')], cap_y=1600)
    if n == 1:
        items = lounge_(t) + character(M(T(0, 0, .8)), GD, dict(mouth='sad', talk=1, eyes='look', look=(math.sin(t * 6), 0), larm=(.5, .4), rarm=(.5, .4)), t)
        c = frame_cam([(-2.2, 0, .8), (2.2, 0, .8)], (0, .07, 1), fov=38, margin=1.04, height=8); return dict(items=items, cam=c, env=cosy(t), ov=[clk('2:45')], cap_y=1600)
    q = .14 * math.sin(t * 7)
    ins = character(M(T(q * 2 + .6, 1.4, -1.5)), GD, dict(mouth='shock', eyes='wide', larm=(1.2, .1), rarm=(1.2, .1)), t)
    items = ground(hexc('565c68')) + [box(M(T(x, 4, -14), S(6, 8 + (x % 3), 5)), hexc('8c5a4a'), 0, .1) for x in (-13, -6.5, 0, 6.5, 13)] + busfront(0, 0, t, []) + character(M(T(1.0, 2.2, -.15), S(.8)), dict(GD), dict(mouth='shock', eyes='wide', larm=(1.2, .1), rarm=(1.2, .1), hroll=q), t)
    items = [(M(Rz(q * .5), i[0]) if False else i[0],) + tuple(i[1:]) if isinstance(i, tuple) else i for i in items]
    c = frame_cam([(-3.4, 0, .5), (3.4, 0, .5)], (.12 * math.sin(t * 3), .06, 1), fov=40, margin=1.06, height=8.6)
    return dict(items=items, cam=c, env=day_env(), ov=[st('SCHOOL BUS', t, d * .64, bg=(255, 170, 20), size=110, y=270)] if sg > .64 else [], cap_y=1640, shake=.25)
def s_nan(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge_(t) + character(M(T(1.2, 0, .9), Ry(-.4)), NAN0, dict(mouth='smile', talk=1 if .1 < sg < .55 else 0, eyes='happy', larm=(.1, .05), rarm=(1.4, .3)), t) + character(M(T(-1.3, 0, 1.3), Ry(.3)), IVY, dict(DOWN, mouth='grin' if not b else 'flat', eyes='happy' if not b else 'look', look=(1, 0)), t)
    if b:
        for i, x in enumerate((-3.2, -1.1, 1.0, 3.2)): items += character(M(T(x, 1.6, -2.4), Ry(-.06 * x)), folk(i + 30, scale=.8), dict(mouth='shock' if i % 2 else 'sad', eyes='wide', larm=(.1, .05), rarm=(.1, .05), look=(0, 0)), t)
        items += [box(M(T(0, .8, -2.4), S(9, 1.6, 1.6)), hexc('3f6fb5'), 0, .2)]
    c = frame_cam([(-2.9, 0, .6), (2.9, 0, .6)], (0, .09, 1), fov=lerp(40, 38, sg), margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=cosy(t), ov=[bub(c, (1.2, 5.5, .9), "YOU'RE MY|FAVOURITE", 'say', 72)] if .12 < sg <= .55 else [st('THE OTHERS', t, d * .6, size=104, y=290)] if sg > .6 else [], cap_y=1600)
def s_minute(t, d, G):
    sg = t / d; b = sg > .68
    items = lounge_(t)
    for i, (x, s) in enumerate(((-3.5, DAD0), (-1.35, MUM0), (2.6, NAN0))): items += character(M(T(x, 0, 0), Ry(.0)), s, dict(mouth='flat', eyes='wide', look=(0, 0), larm=(.35, .42), rarm=(.35, .42), sweat=True), t)
    items += character(M(T(.7, 0, 1.0), Ry(0 if not b else .25)), IVY, dict(DOWN, mouth='flat', eyes='open', look=(0, 0) if not b else (1, .4), hyaw=.75 * ease((sg - .66) / .14)), t)
    c = frame_cam([(-3.6, 0, 0), (3.2, 0, 0)], (0, .07, 1), fov=lerp(41, 38, ease(sg)), margin=1.04, height=8.4)
    s = max(0, 59 - int(sg * 50))
    return dict(items=items, cam=c, env=cosy(t), ov=[clk('1:00' if sg < .04 else f'0:{s:02d}')], cap_y=1600)
def s_window(t, d, G):
    sg = t / d; b = sg > .38
    wl = hexc('7a2b2b'); items = ground(hexc('8a5a3a'))
    items += [box(M(T(s * 9.4, 8, -3), S(12, 24, .4)), wl, 0, 0) for s in (-1, 1)] + [box(M(T(0, 14.6, -3), S(8, 11, .4)), wl, 0, 0), box(M(T(0, 1.2, -3), S(8, 2.4, .4)), wl, 0, 0)]
    items += [box(M(T(s * 3.5, 5.8, -2.8), S(.4, 7.2, .5)), WHITE, .1, .05) for s in (-1, 0, 1)] + [box(M(T(0, y, -2.8), S(7.4, .4, .5)), WHITE, .1, .05) for y in (2.4, 5.8, 9.2)] + [box(M(T(s * 4.2, 6, -2.4), S(1.7, 8.4, .5)), hexc('2f7a4a'), 0, .25) for s in (-1, 1)]
    items += [box(M(T(0, 14, -30), S(90, 60, .4)), hexc('2a3a78'), .5, 0)] + [box(M(T(x, 2.5, -22), S(5, 7, 4)), hexc('4a4468'), .15, .05) for x in (-9, -2.5, 4, 10)] + [box(M(T(x, 3, -19.9), S(1.2, 1.4, .1)), (1, .85, .5), .9, 0) for x in (-9, -2.5, 4, 10)]
    r = random.Random(7)
    for i in range(90): v = r.uniform(1.4, 2.6); items.append(box(M(T(r.uniform(-6, 6) + .3 * math.sin(t * 2 + i), 13 - (t * v + r.uniform(0, 12)) % 12, r.uniform(-12, -5)), S(.2)), WHITE, .9, 0))
    items += character(M(T(-.3, 0, .6), Ry(math.pi - .7 if not b else .15)), IVY, dict(mouth='open' if b else 'smile', eyes='wide' if sg < .75 else 'happy', larm=(.4, .5) if b else (.1, .05), rarm=(2.5, .3) if b else (.1, .05), jump=.25 * abs(math.sin(t * 8)) if b else 0), t)
    c = frame_cam([(-2.4, 0, .4), (2.4, 0, .4)], (0, .07, 1), fov=lerp(42, 37, ease(sg)), margin=1.06, height=8.2)
    return dict(items=items, cam=c, env=cosy(t), ov=[st('FIRST SNOW. EVER.', t, d * .6, bg=(47, 125, 224), size=92, y=250)] if sg > .6 else [], cap_y=1580)
def street(t, n=20): return snowy_street(t, night=True, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 16) if n else [])
def night(**k): return env(nightenv(), sun_col=(.7, .66, .82), amb_sky=(.56, .54, .68), **k)
def s_run(t, d, G):
    sg = t / d; items = street(t, 110)
    for i, (x, z, s) in enumerate(((-2.6, .6, MUM0), (2.6, .6, DAD0), (-3.7, -2.4, GD), (3.7, -2.4, GARY), (0, -2.8, NAN0), (-1.6, -5, HALE0), (1.8, -5, folk(5)))):
        k = ease((sg - .04 * i) / .35); items += character(M(T(x, 0, lerp(z - 9, z, k)), Ry(-.06 * x)), s, dict(mouth='open', eyes='happy', walk=1 if k < 1 else 0, phase=t * 14 + i, larm=(2.8, .35) if x < 0 else (.5, .2), rarm=(2.8, .35) if x >= 0 else (.5, .2), jump=.5 * abs(math.sin(t * 8 + i)) if k >= 1 else 0), t)
    items += character(M(T(0, 0, lerp(-6, 1.7, ease(sg / .35)))), IVY, dict(mouth='grin', eyes='happy', larm=(2.9, .15), rarm=(2.9, .15), jump=.7 * abs(math.sin(t * 7))), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .1, 1), fov=41, margin=1.04, height=9.4)
    return dict(items=items, cam=c, env=night(), ov=[], cap_y=1600, shake=.05)
def s_why(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge_(t) + mirror(M(T(0, 0, -1.0)), w=4.0)
    items += [box(M(T(-3.2, 1.0, .8), Rz(1.4), S(.5, 1.5, .5)), hexc('d42a2a'), 0, .1), cyl(M(T(2.6, .4, 1.4), S(.8, .8, .8)), WHITE)]
    if b: # the photo in the mirror frame: everybody outside
        pass
    c = frame_cam([(-2.6, 0, 0), (2.6, 0, 0)], (0, .07, 1), fov=lerp(41, 35, ease(sg)), margin=1.04, height=9)
    return dict(items=items, cam=c, env=cosy(t), ov=[clk('0:00')] + [(ui.label_tag('EVERYONE: OUTSIDE', bg=(20, 20, 30), fg=(255, 220, 60), size=74), 540, 1330, 1.0, pop(t, d * .5))] * b, cap_y=1600)
def s_best(t, d, G):
    sg = t / d; b = sg > .46
    items = street(t, 70)
    if not b:
        for i, (x, z, s) in enumerate(((-2.4, .4, DAD0), (2.4, .4, MUM0), (0, -1.8, NAN0))):
            items += character(M(T(x, 0, z), Ry(-.3 * x)), s, dict(mouth='grin', eyes='happy', larm=(2.4 + .6 * math.sin(t * 9 + i), .2) if x > 0 else (.1, .05), rarm=(2.4 + .6 * math.sin(t * 9 + i), .2) if x <= 0 else (.1, .05)), t)
        for i in range(3): k = (t * 1.6 + i / 3) % 1; items.append(ball(M(T(lerp(-2, 2, k if i % 2 else 1 - k), 4.4 + 2.2 * k * (1 - k) * 2, .9), S(.55)), WHITE, .2))
        items += character(M(T(0, 0, 1.8)), IVY, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.6, .2), jump=.3 * abs(math.sin(t * 8))), t)
    else:
        items += busfront(1.6, -4.5, t, []) + character(M(T(-1.5, 0, 1.0), Ry(.1)), GD, dict(mouth='sad', eyes='open', larm=(.1, .05), rarm=(.1, .05)), t) + character(M(T(1.5, 0, .8), Ry(-.4)), HALE0, dict(mouth='flat', eyes='tired', larm=(1.5, -.2), rarm=(.1, .05), lprop=lambda h: [box(M(h, T(0, -.25, .2), S(.16, .7, .1)), GOLD, .3, 0), cyl(M(h, T(0, 0, .2), Rx(math.pi / 2), S(.5, .1, .5)), GOLD, .3)]), t)
    c = frame_cam([(-3.0, 0, 0), (3.0, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=8.8)
    return dict(items=items, cam=c, env=night(), ov=[st('KEYS: GONE', t, d * .6, size=110, y=290)] if sg > .6 else [], cap_y=1600)
PJI = dict(IVY, shirt=hexc('8ad0ff'), sleeve=hexc('8ad0ff'), pants=hexc('8ad0ff'))
def s_look(t, d, G):
    sg = t / d; b = sg > .52
    items = lounge_(t) + mirror(M(T(1.5, 0, -1.2), Ry(-.12)), inside=lambda m: character(M(m, S(.95)), PJI, dict(DOWN, mouth='grin', eyes='happy'), t)) + character(M(T(-1.5, 0, 1.0), Ry(.3)), PJI, dict(DOWN, mouth='flat' if not b else 'smile', eyes='open' if not b else 'wide', hyaw=.25), t)
    return dict(items=items, cam=fr(sg, 40, 37, 8.4, 3.0), env=env(cosy(t), sun_col=(.5, .46, .48)), ov=[tag('THAT NIGHT', 250, size=66)], cap_y=1580)
def mug(h): return [cyl(M(h, T(0, .1, .4), S(.7, .8, .7)), hexc('d42a2a')), cyl(M(h, T(0, .52, .4), S(.58, .08, .58)), hexc('5a2f16'))] + [ball(M(h, T(x, .62, .4 + x), S(.22)), WHITE, .1) for x in (-.12, .1)]
def s_end(t, d, G):
    sg = t / d
    items = lounge_(t)
    for x, z, s, pz in ((-2.5, -.6, DAD0, dict(rarm=(1.3, -.2), rprop=mug, larm=(.1, .05))), (2.5, -.6, NAN0, dict(larm=(.1, .05), rarm=(.1, .05))), (.75, .2, MUM0, dict(larm=(.1, .02), rarm=(.1, .05)))): items += character(M(T(x, 0, z), Ry(-.12 * x)), s, dict(pz, mouth='smile', eyes='happy'), t)
    items += character(M(T(-.75, 0, 1.0), Ry(.1)), PJI, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.2, -.2), rprop=mug), t)
    c = frame_cam([(-2.9, 0, 0), (2.9, 0, 0)], (0, .08, 1), fov=lerp(40, 36, ease(sg)), margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('WOULD YOU LOOK? YES / NO', 260, dark=True, size=56)] if sg > .5 else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[drama] In this town, the mirrors show you what you'll look like, in five minutes.", fn=s_hook, music=.8, sfx=P((.5, 'boom', .6), (.56, 'ding', .4))),
    dict(say="[n] Dad looked in his, and he was covered in gravy. [flat] He hadn't even made it yet.", fn=s_gravy, music=1.0, pad=.2, sfx=P((.3, 'pop', .5), (.62, 'sad_trombone', .4))),
    dict(say="[n] At the barber's, everyone sits down, looks up, [flat] and leaves.", fn=s_barber, music=1.0, pad=.4, sfx=P((.4, 'pop', .5), (.64, 'whoosh', .5))),
    dict(say="[n] My teacher checks his every morning. [flat] Then he goes back to bed.", fn=s_hale, music=1.0, pad=.25, sfx=P((.1, 'ding', .4), (.6, 'thud', .6))),
    dict(say="[n] Me? I'm Ivy. I'm the only one who never looks. [flat] I like surprises.", fn=s_me, music=.8, pad=.25, sfx=P((.05, 'pop', .4), (.5, 'buzz', .3))),
    dict(say="[drama] Then, on Christmas Eve, Mum looks in the mirror. [flat] And she's not there.", fn=s_mum, music=.5, pad=.4, sfx=P((.4, 'riser', .5), (.68, 'boom', .7))),
    dict(say="[n] Dad's not there. [n] Nan's not there. [flat] Nobody's there.", fn=s_gone, music=.4, pad=.25, sfx=P((.14, 'boom', .5), (.48, 'boom', .5), (.74, 'boom', .7))),
    dict(say="[drama] Every mirror in town, is empty.", fn=s_town, music=.9, pad=.3, sfx=P((.1, 'riser', .4), (.5, 'boom', .6))),
    dict(say="[up] Five minutes left! [n] So everyone starts confessing.", fn=s_five, music=1.1, sfx=P((.02, 'buzz', .5), (.45, 'ding', .4))),
    dict(say="[n] Dad ate all the advent calendars. [n] Grandad can't drive. [flat] He drives the school bus.", fn=s_conf, music=1.0, pad=.3, sfx=P((.37, 'pop', .4), (.62, 'huss', .4), (.8, 'scratch', .4))),
    dict(say="[n] And Nan says I've always been her favourite. [flat] In front of all the others.", fn=s_nan, music=.8, pad=.3, sfx=P((.12, 'pop', .4), (.57, 'boom', .6))),
    dict(say="[drama] One minute. [n] Everyone's staring at the mirror. [flat] So I look out of the window.", fn=s_minute, music=.3, pad=.2, sfx=P((.05, 'riser', .5), (.3, 'snap', .3), (.5, 'snap', .3))),
    dict(say="[up] It's snowing! [n] It's never snowed here before.", fn=s_window, music=.8, pad=.3, sfx=P((.02, 'ding', .7), (.6, 'pop', .4))),
    dict(say="[hype] And the whole town runs outside!", fn=s_run, music=1.2, pad=.5, sfx=P((.1, 'cheer', .7),)),
    dict(say="[flat] And that's why, nobody was in the mirror.", fn=s_why, music=.2, pad=.5, sfx=P((.02, 'ding', .5),)),
    dict(say="[n] Best Christmas ever. [flat] Grandad's not allowed to drive the bus.", fn=s_best, music=1.0, pad=.2, sfx=P((.05, 'cheer', .4), (.6, 'buzz', .4))),
    dict(say="[n] I did look, once. That night. [n] And I was smiling.", fn=s_look, music=.5, pad=.2, sfx=P((.5, 'ding', .5),)),
    dict(say="[n] So I went to find out why. [q] Would you look?", fn=s_end, music=.9, pad=.3, sfx=P((.05, 'whoosh', .3), (.5, 'pop', .4))),
]
