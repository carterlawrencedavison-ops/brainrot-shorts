"""Short 103 — 'In this town, if you hug someone, you get stuck together. For one hour.' The football team scored once and lost nine one (all eleven stuck); Nan hugged the postman, now she's doing his round; Dad hugged a snowman and he's still off work. Toby (10) doesn't hug anyone, he's got things to do; with his big brother Danny it's a handshake, very professional. Danny gets a job in Australia. Christmas Eve, last bus to the airport, everyone waves from a safe distance (the postman has to wave as well). Danny puts his hand out. The driver says one minute. An hour's quite a long time, actually: so he hugs him. The bus goes, the plane goes, Danny's not on it. 'You did that on purpose.' 'Yeah.' Then everyone piles in; Christmas dinner in one lump; and when the hour was up nobody let go. Apart from the postman: he had a round to finish. ~65s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env, bub
from v82 import snowman
from v85 import nightenv
from v88 import POST, kenv
from v90 import cosy
from v94 import lounge_

OUTFILE = 'Short 103 - Hugs Get You Stuck.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1030; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'one hour.': '1 hour.', 'nine one.': '9-1.', 'One minute.': '1 minute.'}
HIGHLIGHT = ['anyone', 'australia', 'distance', 'finish', 'go', 'handshake', 'him', 'hour', 'hug', 'hugged', 'minute', 'nine', 'one', 'professional', 'purpose', 'round', 'snowman', 'stuck', 'together', 'wave', 'work', 'yeah']

TOBY = dict(skin=SKIN, shirt=hexc('ffc21f'), sleeve=hexc('ffc21f'), pants=hexc('2f4f8f'), hair=(hexc('6a3a1a'), 'spiky'), scale=.82, seed=1031)
DANNY = dict(skin=SKIN, shirt=hexc('1f9f8f'), sleeve=hexc('1f9f8f'), stripe=WHITE, pants=hexc('2b2f3a'), hair=(hexc('6a3a1a'), 'spiky'), scale=1.04, seed=1032)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); GD = GRANDAD | dict(glasses=None)
DRIVER = dict(skin=SKIN3, shirt=hexc('2b3f6a'), sleeve=hexc('2b3f6a'), tie=hexc('d42a2a'), pants=hexc('22283a'), hat=('cap', hexc('2b3f6a')), seed=1033)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))

@functools.lru_cache(maxsize=256)
def clock(txt, w=520, size=150, label='STUCK'):
    im = ui.rounded(w, 270, 36, (18, 18, 24, 255), (230, 40, 40, 255), 9); d = ImageDraw.Draw(im)
    d.text((w / 2, 52), label, font=ui.font(48), fill=(255, 255, 255), anchor='mm'); d.text((w / 2, 165), txt, font=ui.font(size), fill=(255, 70, 60), anchor='mm'); return ui.drop_shadow(im)
def hug(x, z, a, b, t, pa=None, pb=None, gap=.82, y=0):
    """two people stuck in a hug, faces turned to camera"""
    pa = dict(dict(mouth='flat', eyes='open', hyaw=-.55, larm=(1.3, .1), rarm=(1.45, -.2)), **(pa or {})); pb = dict(dict(mouth='flat', eyes='open', hyaw=.55, larm=(1.45, -.2), rarm=(1.3, .1)), **(pb or {}))
    return character(M(T(x - gap, y, z), Ry(.95)), a, pa, t) + character(M(T(x + gap, y, z - .1), Ry(-.95)), b, pb, t)
def street(t, n=20, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 20) if n else [])
def night(): return env(nightenv(), sun_col=(.68, .64, .8), amb_sky=(.54, .52, .66))
def bus(x, z, t, door=True, wheel=0.0):
    r = hexc('d42a2a'); o = [box(M(T(x, 4.2, z), S(17, 6.4, 4.4)), r, 0, .2), box(M(T(x, 7.55, z), S(16.4, .3, 4.2)), WHITE, 0, .08)]
    for i in range(6): o.append(box(M(T(x - 7 + i * 2.35, 5.3, z + 2.24), S(1.95, 2.0, .08)), (1, .88, .55), .75, .02))
    o += [box(M(T(x + 7.1, 3.9, z + 2.26), S(1.9, 5.0, .08)), hexc('20242c') if not door else (1, .86, .5), .7 if door else .1, .02), box(M(T(x, 2.9, z + 2.24), S(13.5, .35, .05)), WHITE)]
    for q in (-5, 4.2): o += [cyl(M(T(x + q, 1.1, z + 2.0), Rx(math.pi / 2), S(2.2, .7, 2.2)), BLACK), cyl(M(T(x + q, 1.1, z + 2.38), Rx(math.pi / 2), S(1.1, .1, 1.1)), hexc('aab2c4'))]
    return o + [ball(M(T(x + 8.55, 2.2, z + s * 1.4), S(.7)), (1, 1, .8), 1) for s in (-1, 1)]
def case(x, z, col='ff8a1f'): return [box(M(T(x, 1.1, z), S(1.5, 1.9, .8)), hexc(col), 0, .12), box(M(T(x, 2.35, z), S(.6, .7, .12)), BLACK, 0, .02)]

def s_hook(t, d, G):
    sg = t / d; b = sg > .5; k = ease(sg / .38)
    items = street(t) + tree_pine(-7, -7, 1.1, lights=True, t=t, snow=True)
    items += hug(0, .6, folk(1), folk(4), t, dict(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide'), dict(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide'), gap=lerp(3.0, .82, k))
    if b: items = street(t) + tree_pine(-7, -7, 1.1, lights=True, t=t, snow=True) + hug(.12 * math.sin(t * 24), .6, folk(1), folk(4), t, dict(mouth='shock', eyes='wide', lean=-.18), dict(mouth='shock', eyes='wide', lean=-.18))
    c = frame_cam([(-2.6, 0, .6), (2.6, 0, .6)], (0, .07, 1), fov=lerp(41, 37, ease(sg)), margin=1.04, height=8.6)
    s = int(max(0, t - d * .74) * 1.0)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('IN THIS TOWN', 150)] + ([st('STUCK!', t, d * .52, size=150, y=360)] if .5 < sg < .74 else [(clock('60:00' if s < 1 else f'59:{60 - s:02d}'), 540, 390, 1.0, pop(t, d * .74))] if sg >= .74 else []), cap_y=1560, shake=.05 if .5 < sg < .75 else 0)
def s_goal(t, d, G):
    sg = t / d; b = sg > .55
    items = ground(hexc('5fae4a')) + [box(M(T(0, .02, -10 + i * 4), S(60, .04, 2)), hexc('54a040'), 0, 0) for i in range(6)] + [ball(M(T(x, 2, -30), S(12, 14, 8)), hexc('2f7a3a')) for x in (-18, -8, 3, 13, 22)]
    for x in (-5, 5): items.append(box(M(T(x, 3.2, -7), S(.35, 6.4, .35)), WHITE, .1))
    items.append(box(M(T(0, 6.4, -7), S(10.3, .35, .35)), WHITE, .1)); items += [box(M(T(-5 + i, 3.2, -8.4), S(.06, 6.4, .06)), (.85, .88, .9)) for i in range(11)] + [box(M(T(0, .8 * i, -8.4), S(10, .06, .06)), (.85, .88, .9)) for i in range(1, 9)]
    kit = [folk(i, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), stripe=WHITE, pants=WHITE) for i in range(11)]
    for i, (x, y, z) in enumerate(((-2.5, 0, 1.2), (-.85, 0, 1.7), (.85, 0, 1.7), (2.5, 0, 1.2), (-1.7, 2.3, .3), (0, 2.6, .4), (1.7, 2.3, .3), (-.9, 4.6, -.4), (.9, 4.6, -.4))):
        items += character(M(T(x, y + (.12 * math.sin(t * 9 + i) if not b else 0), z), Ry(-.22 * x), Rz(-.06 * x)), kit[i], dict(mouth='grin' if not b else ['flat', 'sad', 'shock'][i % 3], eyes='happy' if not b else ['tired', 'look'][i % 2], larm=(1.4, .7), rarm=(1.4, .7), look=(1, 1)), t)
    if b:
        for i, (x, z) in enumerate(((-4.6, -4.2), (4.6, -4.2))): items += character(M(T(x, 0, z)), folk(i + 3, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), pants=hexc('1e3f80')), dict(mouth='open', eyes='happy', jump=.9 * abs(math.sin(t * 8 + i)), larm=(2.8, .3), rarm=(2.8, .3)), t)
        items += [ball(M(T(lerp(5, 3.6, (t * 1.2) % 1), 1.2 + 5 * ((t * 1.2) % 1), -7.6), S(1.0)), WHITE, .2)]
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .08, 1), fov=40, margin=1.05, height=10.4)
    n = 1 + min(8, int((sg - .55) / .3 * 9)) if b else 0
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 3, 0), shadow_size=24), ov=[(ui.label_tag(f'US 1 - {n} THEM', bg=(20, 20, 30), fg=(255, 220, 60), size=92), 540, 260)], cap_y=1620)
def parcel(h): return [box(M(h, T(0, -.1, .6), S(1.3, 1.0, 1.0)), hexc('c89a5a'), 0, .04)]
def s_nan(t, d, G):
    sg = t / d; b = sg > .46
    items = street(t)
    if not b: items += hug(0, .6, NAN0, POST, t, dict(mouth='smile', eyes='happy'), dict(mouth='shock', eyes='wide'))
    else:
        x = lerp(-1.2, .6, (sg - .46) / .54)
        items += [box(M(T(4.4, 4.5, -3.4), S(6, 9, 4)), hexc('a85a48'), 0, .05), box(M(T(3.4, 2.2, -1.36), S(2.2, 4.2, .1)), hexc('2f5fa0'), 0, .03), box(M(T(3.4, 2.4, -1.3), S(.9, .22, .06)), hexc('e8c34a'), .3)]
        items += character(M(T(x + .85, 0, .6), Ry(.25)), NAN0, dict(walk=.8, phase=t * 9, mouth='grin', eyes='happy', rarm=(1.5, .1), larm=(1.2, .5), rprop=parcel), t) + character(M(T(x - .95, 0, .3), Ry(.45)), POST, dict(walk=.8, phase=t * 9, mouth='flat', eyes='tired', larm=(1.3, .1), rarm=(1.5, -.1)), t)
    c = frame_cam([(-2.9, 0, .4), (2.9, 0, .4)], (0, .08, 1), fov=40, margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=day_env(), ov=[st('FIRST CLASS NAN', t, d * .62, bg=(214, 40, 50), size=84, y=290)] if sg > .62 else [(clock('59:59', 420, 120), 540, 300)] if not b else [], cap_y=1580)
def s_snowman(t, d, G):
    sg = t / d; b = sg > .52
    if not b:
        items = street(t, 40) + snowman(M(T(1.15, 0, .3), Ry(-.35)), scarf=hexc('d42a2a'), eyes='wide') + character(M(T(-1.1, 0, .9), Ry(.95)), DAD0, dict(mouth='shock' if sg > .25 else 'smile', eyes='wide' if sg > .25 else 'happy', hyaw=-.6, larm=(1.3, .1), rarm=(1.45, -.2)), t)
        c = frame_cam([(-2.6, 0, .4), (2.8, 0, .4)], (0, .08, 1), fov=38, margin=1.04, height=7.6); e = day_env()
    else:
        ICE = dict(DAD0, skin=hexc('8ac0ee'), shirt=hexc('6a9ad0'), sleeve=hexc('6a9ad0'), hair=(hexc('dff0ff'), 'flat'))
        items = lounge_(t) + couch(0, -.6, hexc('3f6fb5')) + character(M(T(.05 * math.sin(t * 45), 2.0, 0)), ICE, dict(lleg=-1.5, rleg=-1.5, jump=-1.7, mouth='sad', eyes='wide', larm=(1.2, -.35), rarm=(1.2, -.35)), t)
        items += [box(M(T(0, 2.2, 1.3), S(3.6, .7, 2.6)), hexc('d8503a'), 0, .25)] + [box(M(T(x, .9, 2.8), S(.5, 1.6, .2)), hexc('a8d8ff'), .3, .1) for x in (-1, .2, 1.1)] + [box(M(T(-.56 + i * .28, 5.42, .72), S(.12, .2 + .12 * (i % 2), .12)), hexc('cfeaff'), .3, .03) for i in range(5)]
        c = frame_cam([(-2.4, 0, .6), (2.4, 0, .6)], (0, .12, 1), fov=38, margin=1.05, height=7.6); e = cosy(t)
    return dict(items=items, cam=c, env=e, ov=[st('OFF SICK', t, d * .64, bg=(47, 125, 224), size=120, y=290)] if sg > .64 else [], cap_y=1580, flash=.3 * max(0, 1 - (t - d * .52) * 7) if b else 0)
def s_me(t, d, G):
    sg = t / d; b = sg > .4
    items = street(t) + character(M(T(0, 0, 1.4)), TOBY, dict(mouth='smile' if not b else 'flat', eyes='open', rarm=(2.4 + .3 * math.sin(t * 9), .3) if not b else (1.5, -.5), larm=(.1, .05) if not b else (1.5, -.5)), t)
    if b: items += character(M(T(3.1 + .3 * math.sin(t * 5), 0, -.8), Ry(-.5)), dict(NAN0), dict(mouth='smile', eyes='happy', larm=(1.5, .7), rarm=(1.5, .7)), t)
    c = frame_cam([(-2.0, 0, 1.0), (2.8, 0, 1.0)], (0, .07, 1), fov=lerp(39, 36, ease(sg)), margin=1.06, height=7)
    return dict(items=items, cam=c, env=day_env(), ov=[st('NO HUGS', t, d * .46, size=130, y=290)] if sg > .46 else [tag('TOBY, 10', 250, size=76)], cap_y=1580)
def brief(h): return [box(M(h, T(0, -.6, .1), S(.5, 1.2, 1.6)), hexc('4a2f1a'), 0, .08)]
def s_shake(t, d, G):
    sg = t / d; b = sg > .42; y = .12 * math.sin(t * 16) if b else 0
    items = lounge_(t)
    items += character(M(T(-1.8, 0, 1.2), Ry(1.05)), dict(TOBY, tie=hexc('d42a2a')), dict(mouth='flat', eyes='open', hyaw=-.45, rarm=(1.5 + y, 0), larm=(.1, .05), lprop=brief), t)
    items += character(M(T(1.85, 0, 1.0), Ry(-1.05)), dict(DANNY, tie=hexc('d42a2a')), dict(mouth='flat', eyes='open', hyaw=.45, larm=(1.12 + y, 0), rarm=(.1, .05), rprop=brief), t)
    c = frame_cam([(-2.8, 0, 1), (2.8, 0, 1)], (0, .08, 1), fov=lerp(40, 37, sg), margin=1.04, height=7.8)
    return dict(items=items, cam=c, env=cosy(t), ov=[st('VERY PROFESSIONAL', t, d * .66, bg=(20, 20, 30), size=84, y=290)] if sg > .66 else [tag('DANNY, 18', 250, size=70)], cap_y=1580)
@functools.lru_cache(maxsize=2)
def letter():
    im = ui.rounded(860, 480, 30, (252, 250, 244, 255), (31, 159, 143, 255), 12); d = ImageDraw.Draw(im)
    for y, s, t, f in ((80, 44, 'DEAR DANNY,', (90, 90, 100)), (180, 84, "YOU'RE HIRED!", (31, 140, 125)), (300, 104, 'AUSTRALIA', (230, 60, 50)), (410, 44, '10,000 MILES AWAY', (90, 90, 100))): d.text((430, y), t, font=ui.font(s), fill=f, anchor='mm')
    return ui.drop_shadow(im)
def s_job(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t)
    items += character(M(T(1.5, 0, .4), Ry(-.2)), DANNY, dict(mouth='grin' if not b else 'smile', eyes='happy' if not b else 'open', larm=(1.2, -.1), rarm=(2.6, .2) if not b else (.2, .1), hyaw=-.1 if not b else -.4, lprop=lambda h: [box(M(h, T(0, 0, .5), Rx(.3), S(1.2, 1.6, .06)), WHITE, .2, 0)]), t)
    items += character(M(T(-1.7, 0, 1.2), Ry(.12)), TOBY, dict(DOWN, mouth='smile' if not b else 'sad', eyes='open' if not b else 'wide', brows=None if not b else 'sad', look=(1, 1) if not b else (0, -1), hyaw=.35 if not b else 0), t)
    c = frame_cam([(-2.8, 0, .8), (2.8, 0, .8)], (0, .08, 1), fov=lerp(40, 36, ease(sg)), margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=cosy(t), ov=[(letter(), 540, 350, 1.0, .9 * pop(t, d * .5))] if b else [], cap_y=1600)
def stop(t, bx=0.0, door=True, n=36):
    return street(t, n, True) + (bus(bx, -5.2, t, door) if bx is not None else []) + [box(M(T(5.6, 3.4, 1.0), S(.25, 6.8, .25)), hexc('3a3f4a')), box(M(T(5.6, 6.6, 1.0), S(1.6, 1.3, .2)), hexc('d42a2a'), .2, .05)]
def crew(t, pose, z=0):
    """Mum, Nan stuck to the postman, Dad with blanket"""
    o = []
    for x, zz, s, k in ((-3.9, 0, MUM0, 0), (-1.0, .3, NAN0, 1), (.75, 0, POST, 2), (3.9, .2, DAD0, 3)): o += character(M(T(x, 0, zz + z), Ry(-.06 * x + (.35 if k == 1 else -.35 if k == 2 else 0))), s, pose(k), t)
    return o
def s_eve(t, d, G):
    sg = t / d; b = sg > .56
    if not b:
        items = stop(t, 0, True) + character(M(T(1.5, 0, .4), Ry(-.15)), DANNY, dict(mouth='smile', eyes='open', larm=(.1, .05), rarm=(2.4 + .3 * math.sin(t * 8), .3)), t) + case(-.6, .6)
        c = frame_cam([(-3.4, 0, 0), (3.6, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=9.4)
    else:
        def ps(k): return dict(mouth='smile', eyes='open', rarm=(1.5, .1) if k in (0, 3) else (.2, .1), larm=(.2, .1) if k != 2 else (1.4, -.1), **({}))
        items = street(t, 36, True) + crew(t, ps)
        items += [box(M(T(0, .08, 2.6), S(11, .05, .35)), hexc('ffd23a'), .4, 0)]
        c = frame_cam([(-4.2, 0, 0), (4.2, 0, 0)], (0, .1, 1), fov=40, margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=night(), ov=[tag('CHRISTMAS EVE', 230, size=66)] if not b else [st('SAFE HUG DISTANCE', t, d * .66, bg=(255, 170, 20), size=84, y=290)] if sg > .66 else [], cap_y=1600)
def s_wave(t, d, G):
    sg = t / d; n = 0 if sg < .26 else 1 if sg < .5 else 2
    w = lambda k: (2.75 + .2 * math.sin(t * 11 + k), .12 + .1 * math.sin(t * 11))
    def ps(k): return dict(mouth='smile' if k != 2 else 'flat', eyes='happy' if k != 2 else 'tired', tear=k == 0, rarm=w(k) if (k == 0 or (k == 2 and n == 2)) else (.2, .1), larm=w(k) if k == 1 and n >= 1 else (1.4, -.1) if k == 2 else (.2, .1))
    items = street(t, 36, True) + crew(t, ps)
    p = [(-3.9, 0), (-.9, .3), (-.1, .2)][n]
    c = frame_cam([(p[0] - 1.6, 0, p[1]), (p[0] + 1.6, 0, p[1])], (0, .07, 1), fov=38, margin=1.2, height=7.2) if n < 2 else frame_cam([(-2.5, 0, 0), (2.3, 0, 0)], (0, .07, 1), fov=38, margin=1.05, height=7.8)
    return dict(items=items, cam=c, env=night(), ov=[(clock('47:12', 420, 120), 540, 260)] if n == 2 else [], cap_y=1580)
def pair(t, pT, pD, gx=1.5):
    return character(M(T(-gx, 0, 1.0), Ry(.9)), TOBY, pT, t) + character(M(T(gx, 0, .9), Ry(-.9)), DANNY, pD, t)
def s_hand(t, d, G):
    sg = t / d; b = sg > .55
    items = stop(t, 0) + pair(t, dict(DOWN, mouth='flat', eyes='open', look=(0, -1) if b else (1, 1), hyaw=-.4), dict(mouth='smile', eyes='open', hyaw=.4, larm=(1.12 * ease(sg / .4), 0), rarm=(.1, .05)), 2.0) + case(3.5, .2)
    c = frame_cam([(-2.8, 0, 1), (2.9, 0, 1)], (0, .08, 1), fov=lerp(40, 36, ease(sg)), margin=1.04, height=8)
    return dict(items=items, cam=c, env=night(), ov=[], cap_y=1580)
def s_minute(t, d, G):
    sg = t / d; b = sg > .34
    if not b:
        items = stop(t, -6.0) + [box(M(T(1.2, .35, -1.9), S(3.4, .7, 1.8)), hexc('3a3f4a'), 0, .05)] + character(M(T(1.2, .7, -1.7), Ry(-.1)), DRIVER, dict(mouth='open', talk=1, eyes='open', rarm=(2.7, .1), larm=(.1, .05)), t)
        c = frame_cam([(-1.2, 0, -1.4), (3.4, 0, -1.4)], (0, .07, 1), fov=38, margin=1.05, height=9)
        return dict(items=items, cam=c, env=night(), ov=[bub(c, (1.2, 6.6, -1.7), 'ONE MINUTE!', 'say', 88)], cap_y=1580)
    items = stop(t, 0) + character(M(T(0, 0, 1.4)), TOBY, dict(DOWN, mouth='flat', eyes='open', look=(0, 0) if sg < .6 else (.8, .8), hyaw=0 if sg < .6 else .25, brows=None if sg < .6 else 'up'), t)
    c = frame_cam([(-1.7, 0, 1.4), (1.7, 0, 1.4)], (0, .07, 1), fov=lerp(39, 31, ease((sg - .34) / .6)), margin=1.06, height=7)
    return dict(items=items, cam=c, env=night(), ov=[(ui.label_tag('1 HOUR > 1 MINUTE', bg=(20, 20, 30), fg=(255, 220, 60), size=74), 540, 270, 1.0, pop(t, d * .72))] if sg > .72 else [], cap_y=1580)
HT = dict(eyes='closed', mouth='flat', hpitch=.1); HD = dict(eyes='wide', mouth='shock')
def s_hug(t, d, G):
    sg = t / d; k = ease(sg / .22)
    items = stop(t, 0) + hug(lerp(-.3, 0, k), 1.0, TOBY, DANNY, t, HT if sg > .2 else dict(mouth='open', eyes='wide'), HD, gap=lerp(2.4, .8, k)) + case(3.6, -.2)
    c = frame_cam([(-2.3, 0, 1), (2.3, 0, 1)], (0, .07, 1), fov=lerp(39, 35, ease(sg)), margin=1.05, height=8.2)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 6), (1.2, .85, .45), 16)]), ov=[(clock('60:00'), 540, 330, 1.0, 1.1 * pop(t, d * .28))] if sg > .28 else [], cap_y=1580, flash=.6 * max(0, 1 - (t - d * .22) * 4) if sg > .22 else 0, flash_col=(255, 225, 150))
def plane(m):
    o = [box(M(m, S(13, 2.6, 2.6)), WHITE, .1, .9), box(M(m, T(0, -.3, 1.8), Rx(.1), S(3.4, .25, 8)), hexc('c8d0dc')), box(M(m, T(-5.6, 2.0, 0), Rz(.5), S(1.4, 3.6, .3)), hexc('d42a2a')), box(M(m, T(5.6, .5, 0), S(1.2, .6, 2.64)), hexc('20242c'))]
    return o + [box(M(m, T(-4 + i * 1.1, .35, 1.32), S(.5, .6, .06)), (1, .88, .5) if i != 4 else (.1, .1, .12), .8 if i != 4 else 0, 0) for i in range(9)]
def s_gone(t, d, G):
    sg = t / d; n = 0 if sg < .44 else 1 if sg < .68 else 2
    if n == 1:
        q = (sg - .44) / .24
        items = stars(200) + [ball(M(T(-12, 4, -50), S(9)), (1, .97, .85), 1)] + [ball(M(T(x, y, -24), S(9, 3, 4)), hexc('9aa4c8'), .1) for x, y in ((-9, -8), (2, -10), (10, -7))] + plane(M(T(lerp(-3, 4, q), lerp(-1, 2.5, q), 0), Rz(.22), S(.8)))
        return dict(items=items, cam=cam((0, 0, 25), (0, 0, 0), 42), env=night(), ov=[st('1 EMPTY SEAT', t, d * .52, size=110, y=330)] if sg > .52 else [], cap_y=1560, locked=True)
    bx = 0 + 46 * max(0, (sg - .16) / .28) ** 2 if n == 0 else None
    items = stop(t, bx, sg < .12) + hug(0, 1.0, TOBY, DANNY, t, HT, dict(eyes='wide', mouth='shock') if n == 0 else dict(eyes='open', mouth='flat', look=(1, 0)), gap=.8) + case(3.6, -.2)
    c = frame_cam([(-3.0, 0, 1), (3.0, 0, 1)], (0, .08, 1), fov=40 if n == 0 else 36, margin=1.04, height=8.8)
    return dict(items=items, cam=c, env=night(), ov=[(clock(f'59:{50 - int(t * 4) % 50:02d}' if n == 0 else '58:30', 420, 120), 540, 280)], cap_y=1580, shake=.06 if n == 0 else 0)
def s_purpose(t, d, G):
    sg = t / d; b = sg > .64
    items = stop(t, None, n=50) + hug(0, 1.0, TOBY, DANNY, t, dict(mouth='flat' if not b else 'smile', talk=1 if .66 < sg < .85 else 0, eyes='open', look=(0, 1) if not b else (0, 0)), dict(mouth='flat' if sg < .85 else 'smile', talk=1 if .2 < sg < .6 else 0, eyes='open' if sg < .85 else 'happy', look=(-1, -1)), gap=.8) + case(3.6, -.2)
    c = frame_cam([(-1.9, 0, 1), (1.9, 0, 1)], (0, .06, 1), fov=lerp(38, 34, sg), margin=1.04, height=8)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 6), (1.0, .75, .42), 16)]), ov=[bub(c, (.7, 5.8, .9), 'YOU DID THAT|ON PURPOSE', 'say', 70)] if .2 < sg <= .64 else [bub(c, (-.8, 4.7, 1), 'YEAH', 'say', 110)] if b else [], cap_y=1580)
def pile(t, happy=True, y=0.0, z=.8):
    o = hug(0, z + .4, TOBY, DANNY, t, dict(mouth='grin', eyes='happy'), dict(mouth='grin', eyes='happy'), gap=.8, y=y)
    for x, zz, s, yw, yy in ((-2.45, -.1, MUM0, .5, .5), (2.5, -.1, DAD0, -.5, .5), (-1.35, -1.5, NAN0, .25, 2.3), (1.25, -1.5, POST, -.2, 2.2)):
        o += character(M(T(x, y + yy, z + zz), Ry(yw)), s, dict(mouth='grin' if s is not POST else 'flat', eyes='happy' if s is not POST else 'wide', larm=(1.35, -.1 if x > 0 else .1) if yy < 1 else (2.7, .3) if x < 0 else (.1, .05), rarm=(1.35, .1 if x > 0 else -.1) if yy < 1 else (2.7, .3) if x > 0 else (.1, .05)), t)
    return o
def s_pile(t, d, G):
    sg = t / d
    items = stop(t, None, n=50)
    # each one lands on their word
    k = [ease((sg - a) / .1) for a in (.1, .34, .54)]
    items += hug(0, 1.2, TOBY, DANNY, t, dict(mouth='grin', eyes='happy'), dict(mouth='grin', eyes='happy'), gap=.8)
    for i, (x, zz, s, yw) in enumerate(((-2.45, .7, MUM0, .5), (2.5, .7, DAD0, -.5))): items += character(M(T(x * lerp(3, 1, k[i]), 0, zz), Ry(yw)), s, dict(mouth='open' if k[i] < 1 else 'grin', eyes='happy', walk=1 - k[i], larm=(1.35, -.1 if x > 0 else .1), rarm=(1.35, .1 if x > 0 else -.1)), t)
    for x, s in ((-1.1, NAN0), (.95, POST)): items += character(M(T(x, lerp(13, 2.4, k[2]), -.7), Ry(-.15 * x)), s, dict(mouth='grin' if s is NAN0 else 'shock', eyes='happy' if s is NAN0 else 'wide', larm=(2.7, .3) if x < 0 else (.1, .05), rarm=(2.7, .3) if x > 0 else (.1, .05)), t)
    c = frame_cam([(-3.2, 0, .6), (3.2, 0, .6)], (0, .08, 1), fov=lerp(41, 39, sg), margin=1.04, height=9.6)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 6), (1.0, .75, .42), 18)]), ov=[(clock('60:00', 420, 120, 'ALL STUCK'), 540, 250, 1.0, pop(t, d * .64))] if sg > .64 else [], cap_y=1600, shake=.05)
def s_dinner(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t) + pile(t, y=0, z=-1.6)
    items += [box(M(T(0, 1.9, 2.2), S(7.4, .3, 2.6)), hexc('8a5a3a'), 0, .1)] + [box(M(T(s * 3.1, .9, 2.2), S(.4, 1.8, 2)), hexc('6b4430')) for s in (-1, 1)]
    items += [cyl(M(T(0, 2.12, 2.2), S(2.4, .12, 1.8)), WHITE), ball(M(T(0, 2.75, 2.2), S(1.9, 1.3, 1.4)), hexc('c07a34'), .05)] + [cyl(M(T(s * .75, 2.95, 2.5), Rz(-s * .9), S(.35, .9, .35)), hexc('a8642a')) for s in (-1, 1)]
    for x in (-2.5, 2.5): items += [cyl(M(T(x, 2.12, 2.4), S(1.4, .1, 1.4)), WHITE)] + [ball(M(T(x + .3 * math.cos(i * 2.1), 2.3, 2.4 + .3 * math.sin(i * 2.1)), S(.4)), [hexc('4f9a3a'), hexc('e0b050'), hexc('f07a2a')][i]) for i in range(3)]
    c = frame_cam([(-3.3, 0, -1), (3.3, 0, -1)], (0, .14, 1), fov=lerp(41, 37, ease(sg)), margin=1.05, height=9)
    return dict(items=items, cam=c, env=cosy(t), ov=[(clock('00:0%d' % max(0, 3 - int((t - d * .45) / (d * .12))), 420, 120) if sg < .8 else clock('00:00', 420, 120, 'UNSTUCK'), 540, 260)] if sg > .45 else [tag('CHRISTMAS DINNER', 250, size=64)], cap_y=1600)
def s_post(t, d, G):
    sg = t / d; k = ease((sg - .12) / .5)
    items = lounge_(t) + hug(-1.5, -.4, TOBY, DANNY, t, dict(mouth='smile', eyes='closed'), dict(mouth='smile', eyes='closed'), gap=.8) + character(M(T(-3.6, 0, -1.6), Ry(.4)), MUM0, dict(mouth='smile', eyes='happy', larm=(1.3, .1), rarm=(1.3, -.1)), t) + character(M(T(-2.4, 2.2, -2.0), Ry(.1)), NAN0, dict(mouth='smile', eyes='happy', larm=(1.3, .3), rarm=(1.3, .3)), t) + character(M(T(1.3, 0, -1.7), Ry(-.3)), DAD0, dict(mouth='smile', eyes='happy', larm=(1.3, 0), rarm=(1.3, 0)), t)
    items += character(M(T(lerp(1.5, 2.7, k), 0, lerp(-.4, 1.6, k)), Ry(.35 if k < 1 else -.1)), POST, dict(walk=1 if 0 < k < 1 else 0, phase=t * 9, mouth='flat', eyes='open', rarm=(1.4, .1), larm=(.2, .1), rprop=parcel, hyaw=-.1), t)
    c = frame_cam([(-3.7, 0, 0), (3.5, 0, 0)], (0, .1, 1), fov=40, margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=cosy(t), ov=[tag('WHO WOULD YOU GET STUCK TO?', 260, dark=True, size=48)] if sg > .5 else [], cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, if you hug someone, you get stuck together. [flat] For one hour.", fn=s_hook, music=.8, sfx=lambda d, v: [(d * .3, 'thud', .5), (d * .52, 'buzz', .5), (d * .74, 'ding', .6)]),
    dict(say="[n] Our football team scored a goal. Once. [flat] They lost, nine one.", fn=s_goal, music=1.0, sfx=lambda d, v: [(.05, 'cheer', .5)] + [(d * .57 + i * .17, 'pop', .3) for i in range(8)]),
    dict(say="[n] Nan hugged the postman. [flat] Now she's doing his round.", fn=s_nan, music=1.0, sfx=lambda d, v: [(.1, 'buzz', .4), (d * .62, 'ding', .5)]),
    dict(say="[n] And my dad hugged a snowman. [flat] He's still off work.", fn=s_snowman, music=1.0, pad=.4, sfx=lambda d, v: [(d * .25, 'buzz', .4), (d * .52, 'whoosh', .4), (d * .64, 'sad_trombone', .4)]),
    dict(say="[n] Me? I'm Toby. I don't hug anyone. [flat] I've got things to do.", fn=s_me, music=.7, sfx=lambda d, v: [(d * .46, 'boom', .4)]),
    dict(say="[n] Even with my big brother, it's just a handshake. [flat] It's very professional.", fn=s_shake, music=.8, sfx=lambda d, v: [(d * .66, 'pop', .6)]),
    dict(say="[drama] Then Danny got a job. [sad] In Australia.", fn=s_job, music=.3, pad=.6, sfx=lambda d, v: [(.05, 'cheer', .25), (d * .5, 'power_down', .4)]),
    dict(say="[n] Christmas Eve. The last bus to the airport. Everyone came to say goodbye. [flat] From a safe distance.", fn=s_eve, music=.5, pad=.3, sfx=lambda d, v: [(d * .66, 'pop', .4)]),
    dict(say="[n] Mum waved. Nan waved. [flat] The postman had to wave as well.", fn=s_wave, music=.6, pad=.4, sfx=lambda d, v: [(d * .5, 'pop', .5)]),
    dict(say="[n] And Danny put his hand out. [sad] Professional.", fn=s_hand, music=.2, pad=.7),
    dict(say="[hype] One minute! [n] And I thought, [drama] an hour's quite a long time, actually.", fn=s_minute, music=.2, pad=.5, sfx=lambda d, v: [(0, 'beep', .4), (d * .72, 'riser', .4)]),
    dict(say="[punch] So I hugged him.", fn=s_hug, music=.3, pad=1.3, sfx=lambda d, v: [(d * .22, 'boom', .7), (d * .28, 'ding', .9)]),
    dict(say="[fast] The bus went. The plane went. [flat] Danny didn't.", fn=s_gone, music=.9, pad=.6, sfx=lambda d, v: [(d * .1, 'door', .6), (d * .18, 'whoosh', .6), (d * .44, 'whoosh', .5), (d * .52, 'pop', .4)]),
    dict(say="[n] He said, you did that on purpose. [n] I said, [flat] yeah.", fn=s_purpose, music=.3, pad=.8, sfx=lambda d, v: [(d * .2, 'pop', .3), (d * .64, 'pop', .4)]),
    dict(say="[up] Then Mum joined in. And Dad. And Nan, so, the postman as well.", fn=s_pile, music=1.0, pad=.3, sfx=lambda d, v: [(d * .2, 'thud', .6), (d * .44, 'thud', .6), (d * .64, 'boom', .6)]),
    dict(say="[n] We had Christmas dinner like that. [drama] And when the hour was up, nobody let go.", fn=s_dinner, music=.7, pad=.8, sfx=lambda d, v: [(d * .8, 'ding', .8)]),
    dict(say="[flat] Apart from the postman. He had a round to finish.", fn=s_post, music=.9, pad=1.2, sfx=lambda d, v: [(d * .15, 'pop', .6)]),
]
