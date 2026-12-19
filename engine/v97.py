"""Short 97 — 'In this town, everybody gets one undo. One. For life.' Dad used his at four (dropped ice cream); Mr Hale used his on a bad haircut, then went back to the same barber; Nan sat on hers. Nell (11) still has hers. Grandad used his on a bus: worst undo in town. Christmas Eve: Dad sets fire to the turkey, Uncle Gary falls through the tree, the mayor blows up the Christmas lights: 'use it!' No. Then it goes quiet: she left the gate open and the dog's gone. Click. One minute earlier, she shuts the gate. 'You wasted it on a dog?' Grandad didn't say that: he'd missed a bus once, pressed undo and caught it. Nan was on that bus. Best undo in town. Christmas Day the dog eats the whole turkey, and nobody's got an undo left. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog
from v8 import chair
from v17 import HALE
from v19 import pop, SITC
from v21 import GRANDAD, GARY
from lib4 import turkey, plate
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import house, lounge_
from v95 import busfront

OUTFILE = 'Short 97 - Everybody Gets One Undo.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 100; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 970; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'eleven': '11', 'he was four': 'he was 4'}
HIGHLIGHT = ['one', 'undo.', 'undo', 'life.', 'cream.', 'haircut.', 'barber.', 'hers.', 'nell.', 'mine.', 'exams.', 'wedding.', 'football.', 'bus.', 'turkey.', 'tree.', 'no.', 'open.', 'gone.', 'click.', 'gate.', 'dog?', 'town.', 'left.', 'it!']

RED = hexc('e02424'); GREY = hexc('7c828c')
NELL = dict(skin=SKIN, shirt=hexc('f2b01e'), sleeve=hexc('f2b01e'), pants=hexc('3a5a9a'), stripe=WHITE, hair=(hexc('b5501e'), 'long'), scale=.82, seed=971)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
UPARMS = dict(larm=(2.7, .3), rarm=(2.7, .3))

def btn(m, on=True, s=1.0, press=0.0):
    c = RED if on else GREY; m = M(m, S(s))
    return [box(M(m, T(0, .22, 0), S(1.7, .45, 1.7)), hexc('f2c230') if on else hexc('a8a89a'), .05, .08), cyl(M(m, T(0, .5, 0), S(1.35, .18, 1.35)), BLACK),
            cyl(M(m, T(0, .72 - .2 * press, 0), S(1.15, .45, 1.15)), c, .55 if on else 0), ball(M(m, T(0, .94 - .2 * press, 0), S(1.15, .34, 1.15)), c, .55 if on else 0)]
def post(x, z, on=True, press=0.0, h=2.3): return [cyl(M(T(x, h / 2, z), S(.9, h, .9)), hexc('4a5262'))] + btn(M(T(x, h, z)), on, 1, press)
def held(on=True, press=0.0): return lambda h: btn(M(h, T(0, -.15, .55), Rx(math.pi / 2), Rx(.35)), on, .72, press)
HOLD = dict(rarm=(1.25, -.35), larm=(1.25, -.35))
def left(n, y=240): return (ui.label_tag(f'UNDOS LEFT: {n}', bg=(20, 20, 30), fg=(255, 80, 70) if n == 0 else (90, 240, 120), size=58), 540, y)
def rew(t): return (ui.outlined_text('<< UNDO', size=120, sw=10, fill=(255, 90, 80)), 540, 330, 1.0 if int(t * 8) % 2 == 0 else .55)
def street(t, n=20): return snowy_street(t, night=False, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 22) if n else [])

def s_hook(t, d, G):
    sg = t / d; b = sg > .5; pr = 1 if b and int(t * 3) % 2 else 0
    items = street(t) + tree_pine(-7.5, -6, 1.1, lights=True, t=t, snow=True)
    for i, (x, s) in enumerate(((-2.9, folk(3)), (0, MUM0), (2.9, folk(7)))):
        items += post(x, 2.2, True, pr if i == 1 else 0)
        items += character(M(T(x, 0, .6)), s, dict(mouth='smile' if not b else 'flat', eyes='open' if not b else 'wide', look=(0, -1), hpitch=.15, rarm=(1.3, -.5), larm=(.2, .1) if i != 1 else (1.3, -.5)), t)
    c = frame_cam([(-3.2, 0, 1.6), (3.2, 0, 1.6)], (0, .22, 1), fov=lerp(40, 36, ease(sg)), margin=1.04, height=6.4)
    ov = [tag('IN THIS TOWN', 230), st('ONE UNDO EACH', t, .35, bg=(224, 36, 36), size=120, y=1450)] if not b else [tag('IN THIS TOWN', 230), st('FOR LIFE', t, d * .68, bg=(20, 20, 30), size=150, y=1450)] if sg > .68 else [tag('IN THIS TOWN', 230)]
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1650)

def cone(m, ice=True): return [box(M(m, T(0, 0, 0), Rz(.0), S(.5, .9, .5)), hexc('d99a4a'), 0, .1), box(M(m, T(0, -.5, 0), S(.28, .4, .28)), hexc('c98a3a'), 0, .08)] + ([ball(M(m, T(0, .75, 0), S(1.0)), hexc('ff9ac0'), .1), ball(M(m, T(0, 1.4, 0), S(.75)), hexc('fff0d8'), .1)] if ice else [])
def s_dad(t, d, G):
    sg = t / d; back = sg > .52
    items = ground(hexc('7ab85a')) + [box(M(T(0, 8, -14), S(60, 5, 4)), hexc('4a8f45')), box(M(T(0, .03, 1), S(12, .06, 6)), hexc('d8c8a0'), 0, 0)] + [ball(M(T(x, 5, -13), S(7)), hexc('3f8a3f')) for x in (-11, -4, 4, 11)]
    kid = dict(DAD0, scale=.7, shirt=hexc('4ac08a'), sleeve=hexc('4ac08a'), seed=973)
    cn = lambda h: cone(M(h, T(0, -.1, .4), Rx(math.pi / 2)), back)
    items += character(M(T(-.7, 0, 1.2), Ry(.1)), kid, dict(mouth='shock' if not back else 'grin', eyes='wide' if not back else 'happy', tear=not back, rarm=(1.6, .15), rprop=cn, larm=(.4, .5), hpitch=.2 if not back else 0), t)
    if not back: items += [ball(M(T(1.1, .25, 2.4), S(1.1, .5, 1.1)), hexc('ff9ac0'), .1), ball(M(T(1.5, .2, 2.7), S(.8, .4, .8)), hexc('fff0d8'), .1)]
    items += post(1.9, .6, not back, 1 if back else 0, h=1.6)
    c = frame_cam([(-2.1, 0, 1.2), (2.4, 0, 1.2)], (0, .12, 1), fov=38, margin=1.1, height=5)
    ov = [tag('DAD, AGE 4', 240)]
    if back: ov.append(st('UNDO: GONE', t, d * .56, bg=(90, 96, 108), size=120, y=1430))
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 2, 0), shadow_size=20), ov=ov, cap_y=1630, flash=.5 * max(0, 1 - (t - d * .52) * 7) if back else 0)

def bowlcut(hd): return [box(M(hd, T(0, 1.35, 0), S(1.75, .5, 1.75)), hexc('3a2a1a'), 0, .15), box(M(hd, T(-.45, 1.0, .72), S(.75, .55, .2)), hexc('3a2a1a')), box(M(hd, T(.5, 1.12, .72), S(.7, .25, .2)), hexc('3a2a1a')), box(M(hd, T(0, 2.0, 0), Rz(.2), S(.35, 1.1, .35)), hexc('3a2a1a')), box(M(hd, T(-.85, .75, 0), S(.25, 1.0, 1.1)), hexc('3a2a1a'))]
def s_hale(t, d, G):
    sg = t / d; b = sg > .5
    items = room(floor=hexc('8a8f99'), wall=hexc('bfe0dc'), wall2=hexc('b0d2ce'), w=24, d=16, h=24) + ground(hexc('8a8f99'), y=-.04)
    items += [box(M(T(0, 6, -7.6), S(7, 6, .2)), (.7, .85, .95), .35, .03), box(M(T(0, 6, -7.7), S(7.6, 6.6, .15)), hexc('c8323a'))] + [cyl(M(T(5.2, 5 + k * .8, -6.8), S(.9, .4, .9)), [RED, WHITE, hexc('2f7de0')][(k + int(t * 4)) % 3], .3) for k in range(6)]
    items += chair(0, .4, 0)
    h = dict(HALE0, hair=None, head_extra=bowlcut)
    items += character(M(T(-.2, 0, .6)), h, dict(SITC, mouth='sad' if not b else 'flat', eyes='wide' if not b else 'tired', rarm=(.5, .1), larm=(.5, .1), tear=not b), t)
    items += character(M(T(2.5, 0, .2), Ry(-.6)), folk(9, shirt=WHITE, sleeve=WHITE), dict(mouth='grin', eyes='happy', rarm=(1.7 + .2 * math.sin(t * 16), -.3), rprop=lambda hh: [box(M(hh, T(s * .12, -.2, .6), Rx(1.4), Rz(s * .25), S(.1, 1.1, .1)), hexc('c8d0d8')) for s in (-1, 1)]), t)
    items += post(-2.6, 1.0, not b, b, h=1.8)
    c = frame_cam([(-2.8, 0, .8), (2.8, 0, .8)], (0, .08, 1), fov=38, margin=1.06, height=7.4)
    ov = [tag('HAIRCUT 1' if not b else 'HAIRCUT 2', 220)]
    if b: ov.append(st('SAME BARBER', t, d * .62, bg=(40, 120, 220), size=120, y=1450))
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1650, flash=.5 * max(0, 1 - (t - d * .5) * 7) if b else 0)

def s_nan(t, d, G):
    sg = t / d; k = ease((sg - .12) / .3); sat = sg > .42
    items = lounge_(t) + couch(0, -.6, hexc('3f6fb5')) + btn(M(T(0, 1.95, .1)), not sat, 1, sat)
    y = lerp(0, 2.0, k); z = lerp(2.4, .1, k)
    items += character(M(T(lerp(-2.6, 0, ease(sg / .3)), y + (.18 if sat else 0), z)), NAN0, dict(lleg=-1.5 * k, rleg=-1.5 * k, jump=-1.7 * k, mouth='smile' if not sat else 'flat', eyes='happy' if not sat else 'wide', larm=(.6, .3), rarm=(.6, .3)), t)
    c = frame_cam([(-2.6, 0, .6), (2.6, 0, .6)], (0, .12, 1), fov=lerp(38, 34, sg), margin=1.04, height=6.2)
    ov = [tag('NAN, 1994', 240)] + ([st('CLICK', t, d * .44, size=150, y=1440)] if sat else [])
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1640, flash=.4 * max(0, 1 - (t - d * .42) * 7) if sat else 0)

def s_me(t, d, G):
    sg = t / d
    items = street(t) + tree_pine(7, -6, 1.1, lights=True, t=t, snow=True)
    items += character(M(T(0, 0, 1.4)), NELL, dict(HOLD, rprop=lambda h: btn(M(h, T(-1.1, -.25, -.35), Rx(math.pi / 2), Rx(.25)), True, .95), mouth='smile', eyes='open' if sg < .6 else 'look', look=(0, -1)), t)
    c = frame_cam([(-1.6, 0, 1.4), (1.6, 0, 1.4)], (0, .1, 1), fov=lerp(38, 34, ease(sg)), margin=1.15, height=5.0)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('NELL, 11', 240)] + ([st('UNDOS LEFT: 1', t, d * .58, bg=(46, 139, 58), size=120, y=1440)] if sg > .58 else []), cap_y=1640)

def s_save(t, d, G):
    sg = t / d; k = 0 if sg < .42 else 1 if sg < .7 else 2
    items = kitchen(t)
    items += character(M(T(0, 0, 2.6)), NELL, dict(HOLD, rprop=lambda h: btn(M(h, T(-1.1, -.25, -.35), Rx(math.pi / 2), Rx(.25)), True, .9), mouth='flat', eyes='tired', hyaw=[-.35, .35, 0][k]), t)
    for i, (x, z, s, y) in enumerate(((-2.4, .4, MUM0, .4), (2.4, .4, NAN0, -.4), (0, -1.0, DAD0, 0))):
        on = k == i; items += character(M(T(x, 0 if i < 2 else .9, z), Ry(y)), s, dict(mouth='open' if on else 'smile', talk=1 if on else 0, eyes='open', rarm=(1.8, -.1) if on else (.2, .1), larm=(.2, .1)), t)
    c = frame_cam([(-2.9, 0, 1), (2.9, 0, 1)], (0, .1, 1), fov=38, margin=1.08, height=7.6)
    pts = [(-2.4, 5.4, .4), (2.4, 5.0, .4), (0, 6.4, -1)]
    return dict(items=items, cam=c, env=kenv(), ov=[bub(c, pts[k], ['YOUR EXAMS', 'YOUR WEDDING', 'THE FOOTBALL'][k], 'say', 70)] if sg > .2 else [], cap_y=1600)

def s_grandad(t, d, G):
    sg = t / d; b = sg > .46
    items = lounge_(t) + couch(1.2, -.6, hexc('3f6fb5')) + btn(M(T(3.6, 2.4, .2)), False, .9)
    items += character(M(T(1.2, 2.0, 0), Ry(-.15)), GD, dict(lleg=-1.5, rleg=-1.5, jump=-1.7, mouth='smile', talk=.6 if .46 < sg < .7 else 0, eyes='happy', hyaw=-.2, larm=(.7, .1), rarm=(.7, .1)), t)
    items += character(M(T(-1.9, 0, 1.6), Ry(.5)), NELL, dict(mouth='open' if not b else 'flat', talk=1 if not b else 0, eyes='open' if not b else 'wide', larm=(.3, .1), rarm=(1.2, -.2) if not b else (.2, .1)), t)
    c = frame_cam([(-2.6, 0, .6), (3.0, 0, .6)], (0, .1, 1), fov=38, margin=1.04, height=6.8)
    ov = [tag('GRANDAD', 230)] if not b else [bub(c, (1.2, 6.0, 0), 'A BUS', 'say', 110, t=t, t0=d * .46)]
    if sg > .72: ov.append(st('WORST UNDO IN TOWN', t, d * .74, bg=(90, 96, 108), size=100, y=1450))
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1650)

def fire(x, y, z, t, s=1.0, n=14):
    r = random.Random(8); o = []
    for i in range(n):
        q = (t * 1.7 + r.random()) % 1; a = r.uniform(0, 6.28); rr = r.uniform(.1, .9) * s
        o.append(box(M(T(x + math.cos(a) * rr * (1 - q), y + q * 2.6 * s, z + math.sin(a) * rr * .6), Rz(.785 + t * 2), S((.85 - .7 * q) * s)), [(1, .35, .05), (1, .7, .1), (1, .9, .4)][i % 3], .9, .05))
    return o
NO = lambda t: dict(mouth='flat', eyes='tired', hyaw=.45 * math.sin(t * 11))
def bt(h): return btn(M(h, T(-1.1, -.25, -.35), Rx(math.pi / 2), Rx(.25)), True, .85)
def use(c, p, t, t0, sz=88): return bub(c, p, 'USE IT!', 'say', sz, t=t, t0=t0)
def s_turkey(t, d, G):
    sg = t / d; b = sg > .66; say = sg > .46
    items = kitchen(t) + dining_table(.1, -1.6, 4.6, 2.6) + plate(M(T(.1, 3.15, -1.4), S(1.5))) + turkey(M(T(.1, 3.3, -1.4), S(1.2))) + fire(.1, 4.0, -1.3, t, 1.3, 18)
    items += character(M(T(-2.1, 0, 1.0), Ry(.2)), DAD0, dict(mouth='shock' if not say else 'open', talk=1 if say and not b else 0, eyes='wide', larm=(2.7, .4), rarm=(1.5, .5), jump=.3 * abs(math.sin(t * 10))), t)
    items += character(M(T(2.1, 0, 1.4), Ry(-.15)), NELL, dict(HOLD, rprop=bt, mouth='flat', eyes='open', hyaw=-.4) | (NO(t) if b else {}), t)
    c = frame_cam([(-3.2, 0, .6), (3.0, 0, .6)], (0, .12, 1), fov=38, margin=1.04, height=7.4)
    ov = [tag('CHRISTMAS EVE', 210)] if not say else [use(c, (-2.1, 5.9, 1), t, d * .46)]
    if b: ov.append(st('NO', t, d * .74, size=170, y=1450))
    return dict(items=items, cam=c, env=env(kenv(), lights=[((-1.4, 6, 2), (1, .5, .15), 14)]), ov=ov, cap_y=1660, shake=.05)

def s_gary(t, d, G):
    sg = t / d; b = sg > .7; say = sg > .5; k = ease((sg - .08) / .2)
    items = lounge_(t) if False else lounge_(t)[:]
    items += tv_stand(1.8, -3.4, 6) + tv(1.8, 4.2, -3.4, (.2, .4, .9) if k < .9 else (.05, .05, .07), w=5.4, h=3.6, glow=.8 if k < .9 else 0)
    tr = tree_pine(0, 0, .95, lights=True, t=t); m = M(T(-3.6, 0, -2.0), Rz(-1.0 * k))
    items += [(i[0], M(m, i[1])) + tuple(i[2:]) for i in tr]
    items += character(M(T(lerp(-3.8, -1.3, k), lerp(1.2, 1.6, k), .2), Rz(-1.25 * k), Ry(.1)), dict(GARY, hat=('santa', hexc('d42a2a'))), dict(UPARMS, mouth='shock' if not say else 'open', talk=1 if say and not b else 0, eyes='wide'), t)
    items += character(M(T(-2.4, 0, 2.6), Ry(.15)), NELL, dict(HOLD, rprop=bt, mouth='flat', eyes='wide' if sg < .5 else 'open', hyaw=.4) | (NO(t) if b else {}), t)
    c = frame_cam([(-3.4, 0, .6), (3.4, 0, .6)], (0, .12, 1), fov=40, margin=1.04, height=7.4)
    ov = [tag('UNCLE GARY', 210)] if not say else [use(c, (2.0, 4.4, .4), t, d * .5)]
    if b: ov.append(st('NO', t, d * .78, size=170, y=1450))
    return dict(items=items, cam=c, env=cosy(t), ov=ov, cap_y=1660, shake=.16 if .2 < sg < .4 else 0)

def s_town(t, d, G):
    sg = t / d; b = sg > .46; nn = sg > .78
    if not b:
        items = ground(hexc('dfe6f0')) + [box(M(T(0, 5, -7), S(11, 10, 6)), hexc('b8a890'), 0, .05), box(M(T(0, 11, -7), S(4, 4, 4)), hexc('a89880')), cyl(M(T(0, 11.5, -4.95), Rx(math.pi / 2), S(2, .1, 2)), WHITE, .5)] + [box(M(T(x, 4, -3.95), S(1.2, 7, .3)), hexc('d8ccb8')) for x in (-4, -2, 2, 4)]
        if sg > .2: items += fire(0, 7.5, -3.5, t, 3.6, 26) + fire(-3.5, 5, -3.2, t + .4, 2.2) + fire(3.5, 5, -3.2, t + .7, 2.2)
        ch = lambda hd: [box(M(hd, T(0, 1.4, 0), S(1.9, .14, 1.9)), BLACK), box(M(hd, T(0, 1.9, 0), S(1.2, 1.0, 1.2)), BLACK, 0, .04)]
        items += character(M(T(0, 0, 1.6)), folk(5, shirt=hexc('b8202c'), sleeve=hexc('b8202c'), head_extra=ch), dict(mouth='grin' if sg < .2 else 'flat', eyes='happy' if sg < .2 else 'wide', rarm=(1.5, .2), larm=(1.5, .2), lprop=lambda h: [box(M(h, T(0, -.1, .5), S(.7, .5, 1.0)), hexc('ffb020'))], rprop=lambda h: [box(M(h, T(0, -.1, .5), S(.7, .5, 1.0)), hexc('ffb020'))]), t)
        c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .04, 1), fov=42, margin=1.04, height=11.5)
        return dict(items=items, cam=c, env=env(nightenv(), sun_col=(.6, .58, .72), amb_sky=(.48, .46, .58)), ov=[tag('LIGHTS SWITCH-ON', 210)], cap_y=1560, shake=.2 if .2 < sg < .34 else 0, flash=.8 * max(0, 1 - abs(t - d * .2) * 6))
    items = ground(hexc('dfe6f0')) + house(0, -9, 12, 9) + snow(t, (0, 0, 0), 20, 12)
    for i in range(9):
        x = (i % 5 - 2) * 1.75 + (.8 if i > 4 else 0); z = -.8 if i < 5 else -3.2
        items += character(M(T(x, (1.7 if i > 4 else 0) + .3 * abs(math.sin(t * 8 + i)), z)), [MUM0, HALE0, folk(1), DAD0, NAN0, folk(4), GARY, folk(6), folk(8)][i], dict(mouth='open', talk=1, eyes='wide', larm=(2.9, .15) if i > 4 else (.5, .1), rarm=(2.9, .15) if i > 4 else (.5, .1)), t)
    items += character(M(T(0, 0, 2.0)), NELL, dict(HOLD, rprop=bt, mouth='flat', eyes='tired') | (NO(t) if nn else {}), t)
    c = frame_cam([(-3.6, 0, 0), (3.6, 0, 0)], (0, .16, 1), fov=40, margin=1.04, height=7.4)
    ov = [use(c, (0, 6.8, -2), t, d * .5, 120)] + ([st('NO', t, d * .82, size=170, y=1450)] if nn else [])
    return dict(items=items, cam=c, env=env(nightenv(), sun_col=(.66, .64, .78), amb_sky=(.52, .5, .62)), ov=ov, cap_y=1660)

# garden ------------------------------------------------------------
def garden(t, op, n=40):
    items = ground(hexc('dde5f2')) + [box(M(T(0, .03, -13), S(140, .08, 8)), hexc('4a5060'), 0, 0)] + [box(M(T(i * 5 - 22, .09, -13), S(2.4, .03, .3)), (.9, .85, .4), .2, 0) for i in range(10)]
    for i, x in enumerate((-15, -8, -1, 6, 13)): items += house(x, -24, 6, 7 + i % 2, ['8a6a5a', '7a8a9a', 'a85a48', '6a7a5a', '9a7a5a'][i])
    for s in (-1, 1):
        for i in range(8):
            x = s * (2.1 + i * .75); items.append(box(M(T(x, 1.3, -3), S(.5, 2.6, .18)), hexc('e8ecf2'), 0, .05))
        items += [box(M(T(s * 4.9, y, -3.1), S(6, .22, .12)), hexc('c8ced8')) for y in (.8, 1.9)] + [box(M(T(s * 1.75, 1.6, -3), S(.4, 3.2, .4)), hexc('c8ced8')), ball(M(T(s * 1.75, 3.35, -3), S(.5)), WHITE)]
    g = M(T(-1.55, 0, -3), Ry(1.35 * op))
    items += [box(M(g, T(.35 + i * .6, 1.3, 0), S(.42, 2.5, .16)), hexc('c8323a'), 0, .05) for i in range(5)] + [box(M(g, T(1.55, y, -.08), S(3.0, .22, .12)), hexc('9a2028')) for y in (.8, 1.9)]
    return items + snow(t, (0, 0, -2), n, 14)
def paws(n=14):
    o = []
    for i in range(n):
        z = 2.4 - i * .95; x = .35 * math.sin(i * .5) + (.28 if i % 2 else -.28)
        o += [cyl(M(T(x, .04, z), S(.42, .06, .46)), hexc('6478a8'))] + [cyl(M(T(x + dx, .04, z - .32), S(.16, .06, .18)), hexc('6478a8')) for dx in (-.17, 0, .17)]
    return o
def genv(): return env(nightenv(), sun_col=(.58, .62, .84), amb_sky=(.48, .51, .68), lights=[((4, 6, 3), (1, .8, .5), 18)])
def s_quiet(t, d, G):
    sg = t / d; on = sg > .5
    items = garden(t, 1.0) + paws(8)
    items += [cyl(M(T(2.7, .25, 1.2), S(1.7, .5, 1.7)), hexc('2f7de0')), cyl(M(T(2.7, .5, 1.2), S(1.4, .06, 1.4)), hexc('8a5a2b'))]
    items += character(M(T(-1.9, 0, 1.3), Ry(.2)), NELL, dict(HOLD, rprop=bt, mouth='flat' if not on else 'shock', eyes='open' if not on else 'wide', hyaw=.6 * math.sin(t * 1.6) if not on else .2), t)
    c = frame_cam([(-2.8, 0, 0), (2.8, 0, 0)], (0, .3, 1), fov=lerp(42, 38, ease(sg)), margin=1.06, height=6.2)
    ov = [tag('TOO QUIET', 260)] if not on else [st('THE GATE', t, d * .56, size=140, y=1440)]
    return dict(items=items, cam=c, env=genv(), ov=ov, cap_y=1640)
def s_gone(t, d, G):
    sg = t / d; X = lerp(-40, 40, sg)
    items = garden(t, 1.0, 30) + paws(16) + [car_ for car_ in car(X, -13, hexc('3a6ab0'), rot=math.pi / 2)] + [ball(M(T(X + 4.3, 1.4, -13 + s * 1.2), S(.9)), (1, 1, .8), 1) for s in (-1, 1)]
    items += [box(M(T(1.1, .75, 1.2), Ry(.3), S(.9, .12, .9)), hexc('d42a2a'), .1, .05), cyl(M(T(1.1, .84, 1.65), Rx(1.2), S(.4, .08, .4)), hexc('f2c230'), .4)]
    items += [box(M(T(1.1, .35, 1.2), S(1.0, .7, 1.0)), hexc('e9eff8'), 0, .2)]
    items += character(M(T(-1.2, 0, 2.2), Ry(.35)), NELL, dict(larm=(.1, .05), rarm=(1.0, -.2), rprop=held(), mouth='sad', eyes='tired', brows='sad', tear=True, hpitch=.12), t)
    c = frame_cam([(-2.3, 0, 1.6), (2.2, 0, 1.6)], (0, .42, 1), fov=40, margin=1.12, height=5.0)
    return dict(items=items, cam=c, env=genv(), ov=[tag('THE DOG: GONE', 250)], cap_y=1560)
def s_click(t, d, G):
    sg = t / d; p = t > .28
    if not p:
        items = garden(t, 1, 20) + btn(M(T(0, 1.6, 1.5), Rx(.35)), True, 1.7) + [box(M(T(.2, 4.6 - t * 5, 1.4), S(1.0, 2.2, 1.0)), NELL['skin'], 0, .15), box(M(T(.2, 6.4 - t * 5, 1.4), S(1.05, 2, 1.05)), NELL['shirt'])]
        return dict(items=items, cam=cam((0, 5.4, 8.6), (0, 3.0, 1), 44), env=genv(), ov=[], cap_y=1500)
    k = min(1, (t - .28) / max(.1, d - .3)); rt = 3 - 6 * k
    items = garden(-t * 6, 1 - .15 * k, 40) + paws(int(16 * (1 - k)))
    items += dog(M(T(.3 * math.sin(k * 8), .15 * abs(math.sin(t * 22)), lerp(-12, 2.0, k)), Ry(math.pi), S(1.2)), -t, wag=2)
    items += character(M(T(-2.0, 0, 1.6), Ry(.3)), NELL, dict(HOLD, rprop=bt, mouth='shock', eyes='wide', hroll=.1 * math.sin(t * 30)), -t * 3)
    return dict(items=items, cam=cam((0, 8.0, 14), (0, 2.2, -1.5), 46), env=genv(), ov=[rew(t)], vhs=1.0, cap_y=1500, shake=.12, flash=.8 * max(0, 1 - (t - .28) * 4))
def s_back(t, d, G):
    sg = t / d; b = sg > .58; op = 1 - ease((sg - .1) / .3)
    items = garden(t, op, 30)
    if not b:
        items += character(M(T(.9, 0, -1.6), Ry(-.35)), NELL, dict(rarm=(1.2, .3), larm=(1.5, .2), mouth='flat', eyes='wide'), t) + dog(M(T(-1.5, 0, 1.4), Ry(.35), S(1.35)), t, wag=1.5)
        c = frame_cam([(-2.6, 0, 0), (2.6, 0, 0)], (0, .3, 1), fov=40, margin=1.04, height=5.6)
        return dict(items=items, cam=c, env=genv(), ov=[tag('1 MINUTE EARLIER', 260)], cap_y=1560)
    items += dog(M(T(.5, 0, 1.8), Ry(.25), S(1.45)), t, wag=2) + character(M(T(-1.15, -.1, 1.4), Ry(.75)), NELL, dict(lleg=-.5, rleg=.4, lean=.25, larm=(1.4, .1), rarm=(1.5, -.3), mouth='smile', eyes='closed', tear=True), t)
    c = frame_cam([(-1.9, 0, 1.6), (2.0, 0, 1.6)], (0, .18, 1), fov=lerp(38, 34, sg), margin=1.08, height=4.6)
    return dict(items=items, cam=c, env=genv(), ov=[left(0, 260), tag("HE HAS NO IDEA", 1440, size=60)], cap_y=1600)
def s_mad(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge_(t)
    for i, (x, z, s) in enumerate(((-2.9, -.6, MUM0), (-1.0, -1.4, GARY), (1.0, -1.4, HALE0), (2.9, -.6, DAD0))):
        items += character(M(T(x, .25 * abs(math.sin(t * 8 + i)), z), Ry(-.1 * x)), s, dict(mouth='open', talk=1, eyes='wide', brows='angry', larm=(1.1 + .2 * math.sin(t * 12 + i), .25), rarm=(1.1 - .2 * math.sin(t * 12 + i), .25)), t)
    items += character(M(T(-.9, 0, 2.2), Ry(.1)), NELL, dict(mouth='flat', eyes='tired', larm=(.2, .1), rarm=(.3, .2)), t) + dog(M(T(1.2, 0, 2.2), Ry(-.15), S(1.1)), t, wag=1.6)
    c = frame_cam([(-3.4, 0, .6), (3.4, 0, .6)], (0, .12, 1), fov=40, margin=1.04, height=7.2)
    return dict(items=items, cam=c, env=cosy(t), ov=[left(0, 220)] if not b else [bub(c, (0, 6.5, -1.2), 'ON A DOG?!', 'say', 110, t=t, t0=d * .5)], cap_y=1600, shake=.05)

YGD = dict(GD, hair=(hexc('4a2a1a'), 'flat'), shirt=hexc('c86a2a'), sleeve=hexc('c86a2a'), tie=None, pants=hexc('5a4a6a'))
YNAN = dict(NAN0, hair=(hexc('c8501e'), 'curly'), shirt=hexc('f2c0d0'), sleeve=hexc('f2c0d0'), seed=13)
SEPIA = lambda: env(DAY, sun_col=(1.0, .88, .66), amb_sky=(.6, .54, .44), amb_gnd=(.4, .34, .26), sky_bot=(.96, .86, .68), sky_top=(.8, .72, .58), fog=(.95, .86, .7), shadow_center=(0, 2, 0), shadow_size=24)
def oldst(): return ground(hexc('b8a88a')) + [x for i, cx in enumerate((-14, -7, 0, 7, 14)) for x in [box(M(T(cx, 5, -9), S(6.6, 10 + i % 2, 5)), hexc(['a8705a', '9a8a6a', 'b08060'][i % 3]), 0, .05), box(M(T(cx, 5, -6.45), S(2, 2.4, .1)), (1, .9, .65), .4, 0)]]
def s_bus(t, d, G):
    sg = t / d; b = sg > .3; rw = .52 < sg < .62; got = sg >= .62
    if not b:
        items = lounge_(t) + couch(0, -.6, hexc('3f6fb5'))
        sit = dict(lleg=-1.5, rleg=-1.5, jump=-1.7)
        items += character(M(T(1.4, 2.0, 0), Ry(-.2)), GD, dict(sit, mouth='smile', talk=.7, eyes='happy', hyaw=-.25, larm=(.7, .1), rarm=(.7, .1)), t)
        items += character(M(T(-1.3, 2.0, .1), Ry(.2)), NELL, dict(sit, jump=-1.5, mouth='flat', eyes='open', hyaw=.3, larm=(.7, .1), rarm=(.7, .1)), t) + dog(M(T(-.1, 0, 2.9), Ry(.5), S(1.0)), t, wag=1)
        return dict(items=items, cam=frame_cam([(-2.6, 0, .6), (2.6, 0, .6)], (0, .1, 1), fov=36, margin=1.06, height=6.4), env=cosy(t), ov=[tag('EXCEPT GRANDAD', 240)], cap_y=1600)
    z = lerp(-2, -1.6, sg)
    bx = 1.8 + ((sg - .3) / .22 * 7 if sg < .52 else (1 - (sg - .52) / .1) * 7 if rw else 0)
    items = oldst() + busfront(bx, -1.8, t, [])
    run = not got
    items += character(M(T(-2.0 if not got else -2.4, 0, 1.6), Ry(.8 if not got else .3)), YGD, dict(walk=1 if run else 0, phase=t * 14 * (-1 if rw else 1), mouth='pant' if run else 'grin', eyes='wide' if run else 'happy', **(dict(rarm=(2.2, .3)) if not got else dict(UPARMS, jump=.4 * abs(math.sin(t * 7))))), t)
    c = frame_cam([(-3.4, 0, 0), (4.2, 0, 0)], (0, .06, 1), fov=40, margin=1.02, height=8.6)
    ov = [tag('1968', 220)] + ([rew(t)] if rw else [])
    if sg < .5: ov.append(st('MISSED IT', t, d * .38, size=120, y=1450)) if sg > .38 else None
    if sg > .72: ov.append(st('CAUGHT IT', t, d * .74, bg=(46, 139, 58), size=120, y=1450))
    return dict(items=items, cam=c, env=SEPIA(), ov=ov, cap_y=1650, vhs=1.0 if rw else 0)
def s_nanbus(t, d, G):
    sg = t / d; k = ease(sg / .35)
    items = [box(M(T(0, -.1, 0), S(30, .2, 20)), hexc('6a5040'), 0, 0), box(M(T(0, 8, -5), S(30, 6, .3)), hexc('c8a878'), 0, 0), box(M(T(0, 2, -5), S(30, 5, .3)), hexc('a83a2a'), 0, 0)] + [box(M(T(x, 6.4, -4.8), S(4.2, 3.2, .1)), (1, .93, .72), .7, 0) for x in (-5, 0, 5)]
    for x in (-5.4, 0, 5.4): items += [box(M(T(x, 1.2, -1.5), S(4.8, .6, 2.4)), hexc('3a6a5a'), 0, .12), box(M(T(x, 2.8, -2.6), S(4.8, 3.4, .5)), hexc('3a6a5a'), 0, .15)]
    sit = dict(lleg=-1.5, rleg=-1.5, jump=-.55)
    items += character(M(T(1.15, 0, -1.2), Ry(-.2)), YNAN, dict(sit, mouth='smile', eyes='open' if sg < .45 else 'happy', hyaw=-.35, blush=True, larm=(.8, -.1), rarm=(.8, -.1)), t)
    items += character(M(T(lerp(-5, -1.25, k), 0, -1.2), Ry(.2)), YGD, dict(sit, mouth='pant' if sg < .4 else 'smile', eyes='wide' if sg < .45 else 'happy', hyaw=.35, blush=sg > .4, larm=(.8, -.1), rarm=(.8, -.1)), t)
    if sg > .5:
        for i in range(5):
            q = ((t - d * .5) * .5 + i * .2) % 1; m = M(T(-.1 + .9 * math.sin(i * 2.3 + t), 5.8 + q * 2.6, -.6), S(.75 * (1 - q * .5)))
            items += [ball(M(m, T(s * .22, .15, 0), S(.6, .6, .3)), (1, .3, .4), .6) for s in (-1, 1)] + [box(M(m, T(0, -.08, 0), Rz(.785), S(.5, .5, .25)), (1, .3, .4), .6, 0)]
    c = frame_cam([(-2.6, 0, -1), (2.6, 0, -1)], (0, .06, 1), fov=lerp(38, 34, ease(sg)), margin=1.04, height=6.0)
    ov = [tag('1968', 250)] if sg < .62 else [st('BEST UNDO IN TOWN', t, d * .66, bg=(46, 139, 58), size=104, y=1440)]
    return dict(items=items, cam=c, env=env(INDOOR, sun_col=(.85, .74, .56), amb_sky=(.58, .52, .42), shadow_center=(0, 2, 0), shadow_size=16), ov=ov, cap_y=1620)
def s_end(t, d, G):
    sg = t / d; b = sg > .56
    items = kitchen(t) + dining_table(0, 1.2, 7.4, 3.2) + plate(M(T(0, 3.15, 1.4), S(1.7))) + turkey(M(T(0, 3.3, 1.4), S(1.1)), eaten=min(1, sg * 2.2))
    items += dog(M(T(1.5, 3.1, 1.3), Ry(-1.1), S(.95)), t, wag=2)
    for i, (x, s) in enumerate(((-3.3, DAD0), (-1.2, MUM0), (1.0, NAN0), (3.2, GD))):
        items += character(M(T(x, 1.5, -1.5), Ry(-.04 * x)), dict(s, hat=('santa', hexc('d42a2a'))), dict(mouth='shock' if not b else 'flat', eyes='wide' if not b else 'tired', larm=(1.3, -.2), rarm=(1.3, -.2)), t)
        items += btn(M(T((-3.0, -1.6, 2.6, 3.3)[i], 3.1, (2.2, 2.4, 2.5, 1.2)[i])), False, .5, int(t * 9 + i) % 2 if b else 0)
    items += character(M(T(-2.1, 0, 3.6), Ry(.25)), NELL, dict(mouth='smile' if b else 'shock', eyes='happy' if b else 'wide', hyaw=.1), t)
    c = frame_cam([(-3.8, 0, .6), (3.8, 0, .6)], (0, .16, 1), fov=40, margin=1.02, height=8.8)
    ov = [tag('CHRISTMAS DAY', 210)] if not b else [st('UNDOS LEFT: 0', t, d * .62, size=120, y=1450), tag('WHAT WOULD YOU UNDO?', 1800, dark=True, size=54)]
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[drama] In this town, everybody gets one undo. [flat] One. For life.", fn=s_hook, music=.8, sfx=lambda d, v: [(.05, 'notif', .5), (d * .68, 'boom', .5)]),
    dict(say="[n] Dad used his when he was four. [flat] He dropped an ice cream.", fn=s_dad, music=.9, sfx=lambda d, v: [(.1, 'sad_trombone', .25), (d * .52, 'scratch', .5), (d * .56, 'ding', .5)]),
    dict(say="[n] Mr Hale used his on a bad haircut. [flat] Then he went back to the same barber.", fn=s_hale, music=.9, sfx=lambda d, v: [(.1, 'snap', .4), (.35, 'snap', .4), (d * .5, 'scratch', .5), (d * .62, 'buzz', .5)]),
    dict(say="[flat] Nan sat on hers.", fn=s_nan, music=.5, pad=.8, sfx=lambda d, v: [(d * .42, 'beep', .6), (d * .46, 'pop', .6)]),
    dict(say="[n] Me? I'm Nell. I'm eleven. [up] And I've still got mine.", fn=s_me, music=.8, sfx=lambda d, v: [(d * .58, 'ding', .6)]),
    dict(say="[n] Everyone says, save it. Save it for your exams. Save it for your wedding. [flat] Save it for the football.", fn=s_save, music=.8, sfx=lambda d, v: [(d * .2, 'pop', .4), (d * .42, 'pop', .4), (d * .7, 'pop', .4)]),
    dict(say="[q] I asked Grandad what he used his on. [n] He said, a bus. [flat] Worst undo in town.", fn=s_grandad, music=.6, pad=.4, sfx=lambda d, v: [(d * .46, 'pop', .4), (d * .74, 'buzz', .4)]),
    dict(say="[drama] Then it's Christmas Eve. [fast] Dad sets fire to the turkey. [hype] Use it! [flat] No.", fn=s_turkey, music=1.0, sfx=lambda d, v: [(.1, 'whoosh', .6), (d * .74, 'thud', .6)]),
    dict(say="[fast] Uncle Gary falls through the tree. [hype] Use it! [flat] No.", fn=s_gary, music=1.0, sfx=lambda d, v: [(d * .1, 'whoosh', .6), (d * .28, 'boom', .7), (d * .78, 'thud', .6)]),
    dict(say="[fast] The mayor turns the Christmas lights on, and blows up the town hall. [hype] Use it! [flat] No.", fn=s_town, music=1.1, sfx=lambda d, v: [(d * .2, 'boom', .9), (d * .5, 'cheer', .5), (d * .82, 'thud', .6)]),
    dict(say="[n] Then it goes quiet. [drama] And I realise, I left the gate open.", fn=s_quiet, music=.1, pad=.6, sfx=lambda d, v: [(.1, 'power_down', .3), (d * .56, 'boom', .4)]),
    dict(say="[sad] And the dog's gone.", fn=s_gone, music=0, pad=1.3, sfx=lambda d, v: [(d * .35, 'whoosh', .35)]),
    dict(say="[flat] Click.", fn=s_click, music=0, pad=1.1, sfx=lambda d, v: [(.22, 'beep', .5), (.28, 'boom', .7), (.32, 'scratch', .7), (.7, 'riser', .5)]),
    dict(say="[n] One minute earlier, I shut the gate. [sad] He doesn't even know.", fn=s_back, music=.4, pad=.8, sfx=lambda d, v: [(d * .38, 'door', .8)]),
    dict(say="[n] Everyone went mad. [hype] You used it, on a dog?", fn=s_mad, music=.7, sfx=lambda d, v: [(.1, 'buzz', .5), (d * .5, 'pop', .5)]),
    dict(say="[n] Grandad didn't. He said, I missed a bus once. [n] So I pressed undo. [up] And I caught it.", fn=s_bus, music=.35, pad=.45, sfx=lambda d, v: [(d * .3, 'whoosh', .4), (d * .52, 'scratch', .6), (d * .74, 'ding', .6)]),
    dict(say="[drama] Your nan was on that bus. [n] Best undo in town.", fn=s_nanbus, music=.4, pad=1.0, sfx=lambda d, v: [(d * .5, 'ding', .4), (d * .66, 'cheer', .3)]),
    dict(say="[n] On Christmas Day, that dog ate the whole turkey. [flat] And nobody in this town's got an undo left.", fn=s_end, music=1.0, pad=.9, sfx=lambda d, v: [(.1, 'pop', .5), (d * .3, 'boom', .4), (d * .62, 'beep', .5), (d * .68, 'beep', .5), (d * .74, 'beep', .5)]),
]
