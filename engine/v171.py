"""Short 171 — 'In this town, if enough people shout oh no it isn't, it stops being true.' (panto call-and-response). Mr Hale says there's a maths test: thirty kids shout, no maths test; the weatherman says rain for the match, forty thousand fans disagree, sunshine; Dad's going bald, the family shouts it every morning, best hair in town. Hattie (10) can only ever say 'oh yes it is', nobody's ever listened. Boxing Day: the town panto, Dad's the dame. Someone says it's cold: four hundred people shout oh no it isn't, heatwave in December, the snowman on stage melts. The villain says the panto's over: oh no it isn't, it's been on for six hours. Grandad yawns 'it's Christmas': oh no it isn't. The tree, the presents, Grandad's paper hat: gone. Hattie stands up on her own: 'Oh yes it is!' One voice isn't enough. Then Grandad, then Dad in his dress, then all four hundred: Christmas comes back (Grandad's hat is on the dog now). The mayor says next year Hattie's the star of the panto; the whole town: oh no she isn't. She's a tree. 'Is this the best Short you've watched today? Oh yes it is.' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v17 import HALE
from v19 import pop
from v64 import tag, st, day_env
from v95 import hall, SY
from v99 import seat
from v109 import MAYOR
from v120 import sun
from v123 import dg, SPOT
from v124 import rain
from v127 import MAN
from v132 import square
from v145 import fc
from v150 import folk
from v162 import poof
from v24 import snowman

OUTFILE = 'Short 171 - Oh No It Isnt.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 108; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1710; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'Thirty kids': '30 kids', 'Forty thousand fans': '40,000 fans', 'Four hundred people:': '400 people:', 'six hours.': '6 hours.', 'all four hundred.': 'all 400.'}
HIGHLIGHT = ['isnt', 'true', 'test', 'sunshine', 'hair', 'hattie', 'yes', 'listened', 'panto', 'dame', 'cold', 'heatwave', 'december', 'over', 'hours', 'christmas', 'gone',
             'cancelled', 'own', 'enough', 'grandad', 'dress', 'back', 'dog', 'star', 'tree', 'best']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
def phat(hd): return [box(M(hd, T(0, 1.45, 0), S(1.45, .32, 1.45)), hexc('e8303a'), .15, .02)] + [box(M(hd, T(x, 1.68, .7), Rz(.785), S(.3, .3, .06)), hexc('e8303a'), .15, 0) for x in (-.45, 0, .45)]
GRAN = dict(GRANDAD, glasses=None, head_extra=phat); GRAN0 = dict(GRANDAD, glasses=None)
BALD = dict(DAD0, hair=None)
HAIRY = dict(DAD0, hair=(hexc('3a2a1d'), 'curly'))
def wig(hd): return [ball(M(hd, T(0, 1.4, -.1), S(1.9, 1.5, 1.8)), hexc('ff7ab0'), .2)] + [ball(M(hd, T(x, .4, .66), S(.36, .2, .1)), hexc('ff3a6a'), .2) for x in (-.62, .62)]
DAME = dict(DAD0, glasses=None, hair=None, shirt=hexc('ff4aa0'), sleeve=hexc('ffffff'), pants=hexc('ff4aa0'), stripe=hexc('ffe040'), head_extra=wig)
HAT = dict(skin=SKIN2, shirt=hexc('2e9a8a'), sleeve=hexc('2e9a8a'), stripe=WHITE, pants=hexc('3a2a5a'), hair=(hexc('3a1e12'), 'bun'), scale=.82, seed=1711)
def treeh(hd): return [cyl(M(hd, T(0, 1.2 + .9 * i, -.1), S(2.6 - .7 * i, 1.0, 2.6 - .7 * i)), hexc('2e8a3a'), .1) for i in range(3)] + [box(M(hd, T(0, 4.0, -.1), Rz(.785), S(.45, .45, .12)), (1, .85, .3), .8, 0)]
HTREE = dict(HAT, shirt=hexc('2e8a3a'), sleeve=hexc('2e8a3a'), pants=hexc('6a4a2a'), hair=None, head_extra=treeh)
GOLD = (230, 180, 40); RED = (212, 42, 42); BLUE = (40, 120, 220); GREEN = (40, 150, 80); PURP = (150, 70, 200); PINK = (230, 70, 150)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
SHOUT = dict(mouth='open', eyes='wide', larm=(1.4, 1.1), rarm=(1.4, 1.1))
def nono(t, t0, y=300, size=110): return st("OH NO IT ISN'T!", t, t0, size=size, y=y, bg=RED)
def yes(t, t0, y=300, size=110): return st('OH YES IT IS!', t, t0, size=size, y=y, bg=GREEN)

def crowd(t, mode='flat', n=(5, 4), z0=2.0, skip=(), seed=0):
    o = []
    for r in range(len(n)):
        for c in range(n[r]):
            if (r, c) in skip: continue
            x = (c - (n[r] - 1) / 2) * 2.5 + (r % 2) * .6; z = z0 - r * 3.0; s = folk(r * 10 + c + seed)
            p = dict(SHOUT, jump=.25 * abs(math.sin(t * 6 + c + r))) if mode == 'shout' else dict(mouth=mode, eyes='open')
            o += character(M(T(x, 0, z), Ry(-.04 * x)), s, p, t + c)
    return o

# ---------- theatre ----------
def stage(t, tree=True, presents=True, snowy=0.0, sm=True):
    o = hall(t, 1.0)
    if tree: o += lift(tree_pine(-5.2, -5.4, 1.1, lights=True, t=t, star=True), SY)
    if presents: o += gift(M(T(-3.4, SY + .6, -4.6)), hexc('d42a2a')) + gift(M(T(-2.4, SY + .5, -4.0), S(.8)), hexc('2f6fd0')) + gift(M(T(-4.4, SY + .5, -3.6), S(.7)), hexc('e8c030'))
    if sm: o += lift(snowman(4.6, -4.4, 3.2, scarf=hexc('d42a2a'), hat=True, melt=snowy), SY)
    return o
def lift(items, dy):
    return [(i[0], M(T(0, dy, 0), i[1]), *i[2:]) for i in items]
def tstage(t, **k):
    o = stage(t, **k)
    return o
def senv(warm=0.0, fl=()):
    return env(INDOOR, sun_col=lerpv((.62, .58, .54), (1.0, .62, .3), warm), amb_sky=lerpv((.5, .46, .5), (.7, .46, .3), warm), amb_gnd=(.3, .26, .24),
               lights=[((0, 9, 4), lerpv((1.0, .85, .6), (1.4, .6, .2), warm), 18), ((-6, 7, 0), (.6, .5, .9), 10)] + list(fl), shadow_center=(0, 2, -2), shadow_size=24)
def scam(sg, x=0.0, h=7.0, w=4.0, a=40, b=36): return frame_cam([(x - w, SY, -2.3), (x + w, SY, -2.3)], (0, .12, 1), fov=lerp(a, b, ease(sg)), margin=1.1, height=h * 1.05, lift=SY * .5)
def on_stage(x, z=-2.4, yaw=0.0): return M(T(x, SY, z), Ry(yaw))

def aud(t, mode='sit', n=3, hero=None, hero_pose=None, standers=(), gone=False, smap=None):
    """theatre audience facing camera. mode: sit / shout / sad"""
    o = ground(hexc('3a1a22')) + [box(M(T(0, 12, -13), S(60, 40, .5)), hexc('3a1a2a'), 0, 0)] + [box(M(T(s * 9.5, 7, -6), S(.5, 24, 24)), hexc('4a2232'), 0, 0) for s in (-1, 1)]
    o += [box(M(T(s * 9.1, 7, -4 - k * 4), S(.3, 1.2, .8)), (1, .7, .35), .9, .05) for s in (-1, 1) for k in (0, 1)]
    for r in range(n):
        y = r * 2.5; z = 1.0 - r * 2.7
        o.append(box(M(T(0, y / 2 - .1, z), S(18, y + .1 if y else .1, 2.8)), hexc('5a2a3a'), 0, 0))
        xs = [-4.6, -2.3, 0, 2.3, 4.6] if r % 2 == 0 else [-3.45, -1.15, 1.15, 3.45]
        for j, x in enumerate(xs):
            i = r * 5 + j; ph = i * 1.7; o += seat(x, y, z)
            s = folk(i * 3 + 7)
            if hero and (r, j) == (0, 2): continue
            if gone: s = dict(s, hat=None)
            if smap and (r, j) in smap: s = smap[(r, j)]
            stand = mode == 'shout' or (r, j) in standers
            if stand:
                p = dict(SHOUT, jump=.3 * abs(math.sin(t * 7 + ph)), hroll=.08 * math.sin(t * 8 + ph))
                o += character(M(T(x, y, z + .35)), s, p, t + ph)
            else:
                p = dict(lleg=-1.5, rleg=-1.5, jump=-.75, mouth='sad' if mode == 'sad' else 'flat', eyes='tired' if mode == 'sad' else 'open', larm=(1.1, -.4), rarm=(1.1, -.4))
                o += character(M(T(x, y, z + .35)), s, p, t + ph)
    if hero: o += character(M(T(0, 0, 1.35)), hero, hero_pose, t)
    return o
def acam(sg=0, z=20.5): return cam((0, lerp(8.4, 8.0, sg), lerp(z, z - 2, sg)), (0, 5.2, -1), 44)
def aenv(warm=0.0): return env(INDOOR, sun_dir=(-.1, -.7, -1), sun_col=lerpv((.78, .72, .7), (1.0, .6, .3), warm), amb_sky=(.52, .46, .52), amb_gnd=(.3, .24, .28), lights=[((0, 8, 8), lerpv((1.0, .8, .55), (1.4, .6, .2), warm), 18)], shadow_center=(0, 3, 0), shadow_size=24)

def paper(h): return [box(M(h, T(0, -.1, .55), S(1.1, 1.4, .06)), WHITE, .3, 0), box(M(h, T(0, .25, .59), S(.8, .14, .02)), hexc('222222'))]
def sweat(x, y, z, t): return [ball(M(T(x + q * .8, y - ((t * 1.5 + q * .3) % 1) * 1.2, z), S(.12, .2, .12)), (.6, .8, 1), .5) for q in (-1, 1)]

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .45
    items = square(t, False, stage=False) + crowd(t, 'shout' if b else 'flat', (4, 3), z0=1.6)
    return dict(items=items, cam=frame_cam([(-5, 0, 1.6), (5, 0, -2)], (0, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.05, height=6.4), env=day_env(),
                ov=([nono(t, d * .45)] if b else [tag('IN THIS TOWN...', 300, size=90)]) + ([st('= NOT TRUE', t, d * .72, size=96, y=460, bg=BLUE)] if sg > .72 else []), cap_y=1600, shake=.06 if b else 0)
def s_test(t, d, G):
    sg = t / d; b = sg > .5
    items = square(t, False, stage=False) + character(M(T(-2.6, 0, 1.6), Ry(.35)), HALE, P_(mouth='grin' if not b else 'shock', eyes='happy' if not b else 'wide', rarm=(1.5, .2), rprop=paper if not b else None), t)
    items += [i for k, x in enumerate((.8, 2.6, 4.4)) for i in character(M(T(x, 0, 1.0 + .3 * k), Ry(-.3)), folk(20 + k) | dict(scale=.75, hat=None), dict(SHOUT, jump=.2 * abs(math.sin(t * 7 + k))) if b else P_(mouth='sad'), t)]
    items += poof(t, d * .5, -1.9, 4.2, 2.4, 1.6)
    return dict(items=items, cam=fc(3.6, 1.3, sg, 40, 36, 5.4, .1), env=day_env(), ov=[st('MATHS TEST', t, .05, size=110, y=300, bg=BLUE)] + ([nono(t, d * .5, 450, 90)] if b else []), cap_y=1600)
def s_match(t, d, G):
    sg = t / d; b = sg > .5
    items = square(t, False, stage=False) + crowd(t, 'shout' if b else 'sad', (5, 4), z0=2.0, seed=40)
    items += sun(0, 13, -14, 1.1, t, 'grin') if b else rain(t, 120, 2, 10)
    return dict(items=items, cam=frame_cam([(-6, 0, 2), (6, 0, -7)], (0, .14, 1), fov=40, margin=1.0, height=12), env=day_env() if b else day_env(),
                ov=[tag('40,000 FANS', 300, size=96)] + ([st('SUNSHINE', t, d * .5, size=120, y=450, bg=GOLD)] if b else [st('RAIN', t, .1, size=120, y=450, bg=(90, 100, 120))]), cap_y=1650)
def s_dad(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t, tree=True) + character(M(T(0, 0, 2.4)), HAIRY if b else BALD, P_(mouth='grin' if b else 'sad', eyes='happy' if b else 'tired'), t)
    items += character(M(T(-2.8, 0, 3.0), Ry(.4)), MUM0, dict(SHOUT) if not b else P_(mouth='smile', eyes='happy'), t) + character(M(T(2.8, 0, 3.0), Ry(-.4)), NAN0, dict(SHOUT) if not b else P_(mouth='smile', eyes='happy'), t)
    items += poof(t, d * .55, 0, 5.0, 2.6, 1.4)
    return dict(items=items, cam=fc(3.6, 2.6, sg, 40, 36, 5.6, .45), env=env(INDOOR, sun_col=(.62, .58, .54), amb_sky=(.6, .55, .5), amb_gnd=(.34, .26, .2), lights=[((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18),
                ov=[tag('DAD: GOING BALD', 300, size=80)] + ([st('BEST HAIR IN TOWN', t, d * .55, size=84, y=450, bg=PURP)] if b else [nono(t, .2, 450, 90)]), cap_y=1650)
def s_me(t, d, G):
    sg = t / d; b = sg > .5
    items = square(t, False, stage=False) + character(M(T(0, 0, 2.4)), HAT, P_(mouth='grin' if not b else 'open', eyes='happy', rarm=(1.6, .3) if b else (.1, .05)), t)
    items += [i for k, x in enumerate((-3.6, 3.6)) for i in character(M(T(x, 0, .4), Ry(math.pi / 2 * (1 if x < 0 else -1))), folk(30 + k), dict(walk=t * 3, mouth='flat', eyes='open'), t)]
    return dict(items=items, cam=fc(1.9, 2.4, sg, 40, 34, 4.4, .1), env=day_env(), ov=[tag('HATTIE, 10', 300, size=100)] + ([yes(t, d * .5, 450, 96)] if b else []), cap_y=1600)
def s_listen(t, d, G):
    sg = t / d
    items = square(t, False, stage=False) + crowd(t, 'flat', (4, 3), z0=-1.0) + character(M(T(0, 0, 3.4)), HAT, P_(mouth='open', talk=1, eyes='wide', larm=(1.4, .5), rarm=(1.4, .5)), t)
    return dict(items=items, cam=frame_cam([(-4.4, 0, 3.4), (4.4, 0, -4)], (0, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.05, height=6.2), env=day_env(), ov=[st('LISTENERS: 0', t, .1, size=110, y=300, bg=(60, 70, 100))], cap_y=1600)
def s_panto(t, d, G):
    sg = t / d
    items = stage(t) + character(on_stage(0, -2.2), DAME, P_(mouth='grin', eyes='happy', larm=(1.6, .5), rarm=(1.6, .5), jump=.2 * abs(math.sin(t * 5))), t)
    return dict(items=items, cam=scam(sg, 0, 5.6, 3.6), env=senv(), ov=[st('BOXING DAY PANTO', t, .05, size=90, y=300, bg=PINK)] + ([tag('THE DAME: DAD', 450, size=84)] if sg > .45 else []), cap_y=1620)
def s_cold(t, d, G):
    sg = t / d; b = sg > .3; w = ease(max(0, (sg - .55) / .45))
    items = aud(t, 'shout' if b else 'sit')
    return dict(items=items, cam=acam(sg), env=aenv(w), ov=[st('"IT\'S COLD!"', t, .05, size=100, y=300, bg=BLUE)] + ([nono(t, d * .3, 450, 96)] if b else []), cap_y=1650, shake=.05 if b else 0)
def s_heat(t, d, G):
    sg = t / d
    items = stage(t, snowy=min(.95, .2 + sg)) + character(on_stage(-.6, -2.2, .2), DAME, P_(mouth='open', eyes='tired', rarm=(1.6, .3), rprop=lambda h: [box(M(h, T(0, .2, .5), Rz(math.sin(t * 14) * .4), S(.9, 1.2, .06)), hexc('ffe040'), .3, 0)]), t) + sweat(-.6, SY + 4.6, -1.4, t)
    return dict(items=items, cam=scam(sg, .6, 5.6, 5.0), env=senv(1.0), ov=[st('HEATWAVE', t, .05, size=130, y=300, bg=(255, 120, 30)), tag('IN DECEMBER', 460, size=90, dark=True)], cap_y=1620)
def s_over(t, d, G):
    sg = t / d; b = sg > .45
    items = stage(t) + character(on_stage(1.6, -2.2, -.3), MAN, P_(mouth='grin', eyes='happy', rarm=(2.0, .3), larm=(.4, .2)), t) + character(on_stage(-2.0, -2.2, .3), DAME, P_(mouth='shock' if b else 'flat', eyes='wide'), t)
    return dict(items=items, cam=scam(sg, -.2, 6.2, 4.2), env=senv(.3), ov=[st('"THE PANTO\'S OVER"', t, .05, size=80, y=300, bg=PURP)] + ([nono(t, d * .45, 450, 90)] if b else []), cap_y=1620)
def s_hours(t, d, G):
    sg = t / d
    items = stage(t) + character(on_stage(1.6, -2.2, -.3), MAN, P_(mouth='flat', eyes='tired', hpitch=.2), t) + character(on_stage(-2.0, -2.2, .3), DAME, P_(mouth='sad', eyes='tired', larm=(.6, .2)), t)
    hrs = 1 + int(sg * 5.99)
    return dict(items=items, cam=scam(sg, -.2, 6.2, 4.2), env=senv(.3), ov=[st('HOUR %d' % hrs, t, .05, size=130, y=300, bg=(20, 20, 30))] + ([tag("IT WON'T END", 460, size=96)] if sg > .5 else []), cap_y=1620, vig=.3)
def s_yawn(t, d, G):
    sg = t / d; b = sg > .55
    items = aud(t, 'shout' if b else 'sit', hero=GRAN, hero_pose=dict(lleg=-1.5, rleg=-1.5, jump=-.75, mouth='open', eyes='closed' if not b else 'wide', larm=(2.4, .3) if not b else (1.1, -.4), rarm=(2.4, .3) if not b else (1.1, -.4)))
    return dict(items=items, cam=acam(sg, 17.5), env=aenv(), ov=[st('"IT\'S CHRISTMAS"', t, .05, size=100, y=300, bg=GREEN)] + ([nono(t, d * .55, 450, 96)] if b else []), cap_y=1660, shake=.05 if b else 0)
def s_gone(t, d, G):
    sg = t / d; k1, k2 = sg > .2, sg > .5
    items = stage(t, tree=not k1, presents=not k2, sm=False) + poof(t, d * .2, -5.2, 4.6, -5.4, 3.0) + poof(t, d * .5, -3.4, SY + .8, -4.2, 2.0)
    items += character(on_stage(1.4, -2.0, -.2), GRAN if sg < .75 else GRAN0, P_(mouth='sad', eyes='wide'), t) + poof(t, d * .75, 1.4, SY + 6.0, -1.8, 1.2)
    return dict(items=items, cam=scam(sg, -1.6, 6.6, 4.6), env=senv(), ov=[st('CHRISTMAS: CANCELLED', t, d * .82, size=80, y=300, bg=(60, 70, 100))] if sg > .82 else [], cap_y=1620, vig=.35)
def s_stand(t, d, G):
    sg = t / d; b = sg > .45
    items = aud(t, 'sad', hero=HAT, hero_pose=P_(mouth='open' if b else 'flat', eyes='wide', larm=(2.2, .5) if b else (.1, .05), rarm=(2.2, .5) if b else (.1, .05), jump=.2 if b else 0), gone=True)
    return dict(items=items, cam=acam(sg, 16.5), env=aenv(), ov=[tag('ON MY OWN', 300, size=96)] + ([yes(t, d * .45, 450, 100)] if b else []), cap_y=1660)
def s_nothing(t, d, G):
    sg = t / d
    items = aud(t, 'sad', hero=HAT, hero_pose=P_(mouth='sad', eyes='tired'), gone=True)
    return dict(items=items, cam=acam(sg, 19), env=aenv(), ov=[st('NOTHING HAPPENS', t, .1, size=100, y=300, bg=(60, 70, 100))], cap_y=1660, vig=.4)
def s_join(t, d, G):
    sg = t / d; st_ = []
    if sg > .2: st_.append((0, 1))
    if sg > .45: st_ += [(0, 3)]
    items = aud(t, 'shout' if sg > .7 else 'sad', hero=HAT, hero_pose=dict(SHOUT, jump=.2 * abs(math.sin(t * 6))), standers=st_, gone=True, smap={(0, 1): GRAN0, (0, 3): DAME})
    lab = [tag('GRANDAD', 300, size=100)] if sg < .45 else [tag('DAD. IN HIS DRESS.', 300, size=84)] if sg < .7 else [yes(t, d * .7, 300, 110)]
    return dict(items=items, cam=acam(sg, 17.5), env=aenv(), ov=lab, cap_y=1660, shake=.05 if sg > .7 else 0)
def s_back(t, d, G):
    sg = t / d
    items = stage(t, sm=False)
    dog, mz = dg(M(T(1.8, SY, -1.6), Ry(-.3)), t, **SPOT, sit=True, s=1.1)
    items += dog + [box(M(mz, T(0, 1.0, -.5), S(1.0, .3, 1.0)), hexc('e8303a'), .15, .02)] + [box(M(mz, T(x, 1.25, 0), Rz(.785), S(.24, .24, .05)), hexc('e8303a'), .15, 0) for x in (-.3, 0, .3)]
    items += character(on_stage(-1.2, -2.2, .2), GRAN0, P_(mouth='grin', eyes='happy', larm=(1.6, .5), rarm=(1.6, .5)), t)
    return dict(items=items, cam=scam(sg, -1.6, 6.2, 4.4), env=senv(), ov=[st('CHRISTMAS IS BACK!', t, .05, size=90, y=300, bg=GREEN)] + ([tag("GRANDAD'S HAT: ON THE DOG", 450, size=66)] if sg > .5 else []), cap_y=1620, flash=.2 if sg < .05 else 0)
def s_star(t, d, G):
    sg = t / d; b = sg > .5
    items = stage(t, sm=False) + character(on_stage(-2.0, -2.2, .2), MAYOR, P_(mouth='open', talk=1, eyes='happy', larm=(1.8, .3)), t) + character(on_stage(1.8, -2.2, -.2), HAT, P_(mouth='grin', eyes='happy'), t)
    return dict(items=items, cam=scam(sg, 0, 5.6, 3.6), env=senv(), ov=[tag('NEXT YEAR: THE STAR', 300, size=84)] + ([st("OH NO SHE ISN'T!", t, d * .5, size=96, y=450, bg=RED)] if b else []), cap_y=1620)
def s_tree(t, d, G):
    sg = t / d
    items = stage(t, tree=False, sm=False) + character(on_stage(0, -2.4), HTREE, P_(mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=scam(sg, 0, 7.4, 3.2), env=senv(), ov=[st("I'M A TREE", t, .1, size=130, y=300, bg=GREEN)], cap_y=1620)
def s_end(t, d, G):
    sg = t / d; b = sg > .55
    items = stage(t, sm=False) + character(on_stage(0, -2.2), HAT, P_(mouth='grin', eyes='happy', rarm=(1.8, .4) if b else (.1, .05)), t)
    return dict(items=items, cam=scam(sg, 0, 4.4, 2.0), env=senv(), ov=[st('BEST SHORT TODAY?', t, .05, size=96, y=300, bg=BLUE)] + ([yes(t, d * .55, 450, 100)] if b else []), cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if enough people shout, oh no it isn't, [drama] it stops being true.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.45, 'cheer', .5), (.72, 'boom', .4))),
    dict(say="[n] Mr Hale says there's a maths test. Thirty kids shout. [flat] No maths test.", fn=s_test, music=1.0, pad=.1, sfx=P((.5, 'cheer', .4), (.5, 'pop', .5))),
    dict(say="[n] The weatherman says rain for the match. Forty thousand fans disagree. [flat] Sunshine.", fn=s_match, music=1.0, pad=.1, sfx=P((.5, 'cheer', .5), (.55, 'ding', .4))),
    dict(say="[n] Dad's going bald. The family shouts it every morning. [flat] Best hair in town.", fn=s_dad, music=1.0, pad=.1, sfx=P((.55, 'pop', .5),)),
    dict(say="[n] Me? I'm Hattie. I'm ten. [flat] I can only ever say, oh yes it is.", fn=s_me, music=1.0, pad=.15, sfx=P((.5, 'ding', .4),)),
    dict(say="[flat] Nobody's ever listened.", fn=s_listen, music=.6, pad=.15, sfx=P((.3, 'sad_trombone', .3),)),
    dict(say="[n] But on Boxing Day, it's the town panto. [up] Dad's the dame.", fn=s_panto, music=1.1, pad=.1, sfx=P((.05, 'cheer', .4), (.5, 'ding', .4))),
    dict(say="[n] Somebody says, it's cold. [drama] Four hundred people: oh no it isn't!", fn=s_cold, music=1.0, pad=.1, sfx=P((.3, 'cheer', .5),)),
    dict(say="[flat] Heatwave. In December. The snowman melts.", fn=s_heat, music=1.0, pad=.1, sfx=P((.1, 'power_down', .3),)),
    dict(say="[n] The villain says, the panto's over. [drama] Oh no it isn't!", fn=s_over, music=1.0, pad=.1, sfx=P((.45, 'cheer', .5),)),
    dict(say="[flat] It's been on for six hours.", fn=s_hours, music=.5, pad=.15, sfx=P((.2, 'bong', .3),)),
    dict(say="[n] Then Grandad yawns, it's Christmas. [drama] And the whole theatre shouts, oh no it isn't.", fn=s_yawn, music=.8, pad=.1, sfx=P((.55, 'cheer', .5),)),
    dict(say="[sad] The tree. The presents. Grandad's paper hat. [flat] Gone.", fn=s_gone, music=.3, pad=.2, sfx=P((.2, 'pop', .5), (.5, 'pop', .5), (.75, 'pop', .4), (.85, 'sad_trombone', .3))),
    dict(say="[n] So I stand up. On my own. [drama] Oh yes it is!", fn=s_stand, music=.5, pad=.15, sfx=P((.45, 'riser', .4),)),
    dict(say="[flat] One voice isn't enough. Nothing happens.", fn=s_nothing, music=.2, pad=.2, sfx=()),
    dict(say="[n] Then Grandad stands up. Then Dad, in his dress. [up] Then all four hundred. Oh yes it is!", fn=s_join, music=1.1, pad=.1, sfx=P((.2, 'thud', .4), (.45, 'thud', .4), (.7, 'cheer', .6))),
    dict(say="[up] Christmas comes back. [flat] Grandad's hat is on the dog now.", fn=s_back, music=1.2, pad=.1, sfx=P((.02, 'boom', .5), (.5, 'ding', .4))),
    dict(say="[n] The mayor says next year, I'm the star of the panto. [drama] The whole town shouts, oh no she isn't.", fn=s_star, music=1.0, pad=.1, sfx=P((.5, 'cheer', .5),)),
    dict(say="[flat] I'm a tree.", fn=s_tree, music=.8, pad=.3, sfx=P((.2, 'sad_trombone', .3),)),
    dict(say="[q] Is this the best Short you've watched today? [up] Oh yes it is.", fn=s_end, music=1.0, pad=.3, sfx=P((.55, 'ding', .5),)),
]
