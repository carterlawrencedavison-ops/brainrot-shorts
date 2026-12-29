"""Short 195 — 'In this town, when you hiccup, you teleport.' Dad hiccuped at the dentist and landed on the church roof, still wearing the bib; Nan drinks fizzy pop and has been to Spain four times this week (look at that tan); the school banned fizzy drinks, but Mr Hale hiccups through the register and the class watch him pop from the board to the desk to the window. Tess (10) is the only person in town who has never had the hiccups. Then, New Year's Eve: the mayor is on stage for the midnight countdown and gets the hiccups. Hic: the duck pond. Hic: the top of the town tree. Hic: Spain, next to Nan. Hic: gone. Ten seconds to midnight, no mayor, no countdown, no fireworks; the whole town shouts BOO at nobody to scare his hiccups away. So Tess drinks Nan's whole bottle of fizzy pop, gets her first ever hiccup and lands on the moon, right next to the mayor. She grabs his hand, they hiccup together and pop back on stage with one second to go: 'ONE! Happy New Year!' Fireworks. Now every New Year the town gives her fizzy pop, just in case. 'Hic.' (she's gone) 'Where would you hiccup to?' ~85s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import DAD, NAN, bedroom, lounge, lounge_env
from v17 import HALE, classroom, class_env, kids
from v19 import pop
from v64 import tag, st, folk
from v85 import nightenv
from v109 import MAYOR
from v132 import square
from v156 import church
from v164 import beach, SHADES
from v169 import burst, crowd
from v177 import postcard
from v180 import clock_img
from v186 import park, ducky

OUTFILE = 'Short 195 - Hiccup Teleport.mp4'
HOOK = None
MUSIC = 'party'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1950; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'four times': '4 times', 'Ten seconds': '10 seconds', 'One!': '1!', 'one second': '1 second'}
HIGHLIGHT = ['hiccup', 'hiccups', 'hiccuped', 'teleport', 'hic', 'dentist', 'church', 'roof', 'bib', 'fizzy', 'pop', 'spain', '4', 'tan', 'banned', 'register',
             'tess', '10', 'never', 'eve', 'mayor', 'countdown', 'pond', 'tree', 'nan', 'gone', 'midnight', 'fireworks', 'boo', 'nobody', 'bottle', 'moon',
             'hand', 'stage', '1', 'happy', 'new', 'year']

# ---------- cast ----------
def bib(hd): return [box(M(hd, T(0, -.95, .56), S(1.5, 1.3, .05)), hexc('8fd0f0'), .1, .04), box(M(hd, T(0, -.2, .5), S(1.2, .08, .05)), hexc('c0c4cc'), .3, 0)]
DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'], head_extra=bib)
NAN0 = dict(NAN, sleeve=NAN['shirt'])
NANT = dict(NAN0, skin=hexc('c8865a'), head_extra=SHADES, shirt=hexc('ff8ac0'), sleeve=hexc('ff8ac0'))
TESS = dict(skin=SKIN, shirt=hexc('7a3ad8'), sleeve=hexc('7a3ad8'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), shoes=hexc('2fd0a0'), hair=(hexc('d9a441'), 'long'),
            hat=('beanie', hexc('2fd0a0'), WHITE), scale=.8, seed=1951)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); NAVY = (30, 40, 90); TEAL = (30, 160, 150)
FCOL = [(1, .3, .3), (.3, 1, .4), (1, .85, .2), (.4, .6, 1), (1, .4, 1)]
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def HIC(**k):
    """the hiccup jolt: little hop, shoulders up, eyes wide"""
    d = dict(jump=.35, mouth='open', eyes='wide', larm=(.5, .45), rarm=(.5, .45), hpitch=-.15); d.update(k); return d

# ---------- the teleport effect ----------
def hicpop(c, t, t0, s=1.0, seed=1):
    """teleport pop at c (x, y, z = body centre): white flash core, ring of puffs, sparks; ~.5 s"""
    k = (t - t0) / .5
    if k < 0 or k > 1: return []
    x, y, z = c; o = []
    if k < .25: o.append(ball(M(T(x, y, z), S(s * (1.0 + 3 * k))), (1, 1, 1), 1.0))
    for i in range(10):
        a = 2 * math.pi * i / 10
        r = s * (.6 + 2.8 * eout(k))
        o.append(ball(M(T(x + math.cos(a) * r, y + math.sin(a) * r * .8, z + .3), S(s * .8 * (1 - k) + .05)), (.95, .97, 1), .6))
    rng = random.Random(seed)
    for i in range(14):
        a = rng.uniform(0, 2 * math.pi); r = s * (1 + 4 * eout(k)) * rng.uniform(.6, 1.1)
        o.append(box(M(T(x + math.cos(a) * r, y + math.sin(a) * r, z + .5), Rz(a), S(.12 * s, .5 * s * (1 - k) + .05, .05)), FCOL[i % 5], 1.0, 0))
    return o
def hic_ov(t, t0, y=520, size=120, bg=TEAL): return [st('HIC!', t, t0, size=size, y=y, bg=bg, rot=6)] if t >= t0 else []
def at(t, t0): return t >= t0

# ---------- props ----------
def fizzy(m, s=1.0, full=1.0, t=0.0):
    """2-litre bottle of fizzy pop (green bottle, red label, red cap), base at m"""
    g = (.25, .8, .4)
    o = [cyl(M(m, T(0, 1.1 * s, 0), S(.95 * s, 2.2 * s, .95 * s)), g, .35), cyl(M(m, T(0, 1.2 * s, 0), S(1.0 * s, .7 * s, 1.0 * s)), hexc('d42a2a'), .2),
         cyl(M(m, T(0, 2.5 * s, 0), S(.6 * s, .6 * s, .6 * s)), g, .35), cyl(M(m, T(0, 2.95 * s, 0), S(.36 * s, .4 * s, .36 * s)), g, .35),
         cyl(M(m, T(0, 3.2 * s, 0), S(.42 * s, .22 * s, .42 * s)), hexc('d42a2a'), .3), box(M(m, T(0, 1.2 * s, .5 * s), S(.5 * s, .3 * s, .02)), WHITE, .5, 0)]
    if full > 0: o += [ball(M(m, T(.25 * s * math.sin(i * 2.1), (.3 + ((t * .9 + i * .23) % 1) * 1.8 * full) * s, .3 * s * math.cos(i * 2.1)), S(.12 * s)), (.85, 1, .9), .8) for i in range(6)]
    return o
def bottle_h(h): return fizzy(M(h, T(0, -.6, .45)), .45)
def mic(x, y, z, h=3.2): return [cyl(M(T(x, y + 1.6, z), S(.12, 3.2, .12)), hexc('333333'), .2), ball(M(T(x, y + 3.3, z), S(.4)), hexc('555555'), .3), cyl(M(T(x, y + .05, z), S(.9, .1, .9)), hexc('333333'))]
SX, SZ, SY = 3.0, -3.6, 1.2          # stage centre and top
def stage(t):
    o = [box(M(T(SX, SY / 2, SZ), S(9, SY, 5)), hexc('5a3a2a'), 0, .05), box(M(T(SX, SY + .02, SZ), S(8.6, .04, 4.6)), hexc('8a2a3a'), .05, 0)]
    o += [box(M(T(SX + q * 4.3, 4.0, SZ - 2.2), S(.3, 8, .3)), hexc('333333')) for q in (-1, 1)] + [box(M(T(SX, 7.8, SZ - 2.2), S(9, 1.2, .2)), hexc('1a1a3a'), .1, .02)]
    o += [ball(M(T(SX - 4 + i * .8, 7.1 + .15 * math.sin(i), SZ - 2.05), S(.3)), FCOL[(i + int(t * 3)) % 5], 1.0) for i in range(11)]
    return o
def sq(t, stg=True, mic_on=True, mdx=0.0):
    o = square(t, True, stage=False) + stars(160, 180, t=t)
    if stg: o += stage(t) + (mic(SX + mdx, SY, SZ + 1.6) if mic_on else [])
    return o
def nenv(fl=(), k=1.0): e = nightenv(); return env(e, lights=list(e['lights']) + [((SX, 9, SZ + 6), (1.2 * k, 1.1 * k, .9 * k), 22)] + list(fl), sun_col=(.6, .6, .8), amb_sky=(.5, .5, .64))
def ienv(): return env(INDOOR, sun_col=(.66, .62, .58), amb_sky=(.62, .58, .55), amb_gnd=(.32, .28, .26), lights=[((0, 8, 8), (.9, .85, .8), 20), ((-6, 6, -4), (.8, .7, .5), 14)], shadow_center=(0, 2, 0), shadow_size=20)
def denv(): return env(DAY, sun_col=(1.05, .95, .82), shadow_center=(0, 2, 0), shadow_size=30)
def menv(): return env(NIGHT, sun_dir=(-.4, -.8, -.5), sun_col=(1.1, 1.08, 1.0), amb_sky=(.36, .38, .5), amb_gnd=(.2, .2, .24), shadow_center=(0, 2, 0), shadow_size=24)
def dent_room():
    o = room(floor=hexc('dfe6ee'), wall=hexc('bfe0f0'), wall2=hexc('a8d0e8'), w=20, d=16, h=10)
    o += [box(M(T(0, .9, .2), Rx(.2), S(3.0, .6, 4.6)), hexc('2fa0b0'), .3, .2), box(M(T(0, 2.4, -1.6), Rx(-.4), S(3.0, 3.0, .6)), hexc('2fa0b0'), .3, .2)]
    return o + [box(M(T(3.0, 6.2, -.4), S(1.4, .25, 1.0)), WHITE, .8, .05), cyl(M(T(3.0, 3.1, -.9), S(.14, 6.2, .14)), hexc('c0c4cc'), .2)]
def moonland(t):
    """grey moon surface with craters, stars and the Earth in the sky"""
    o = ground(hexc('a8a8b2')) + stars(320, 160, t=t)
    for (x, z, r) in ((-6, -4, 2.6), (5, -8, 3.4), (-2, 4, 1.4), (8, 1, 1.8), (-10, -12, 4), (2, -16, 3)):
        o += [cyl(M(T(x, .12, z), S(r * 2, .25, r * 2)), hexc('8e8e98'), 0), cyl(M(T(x, .14, z), S(r * 1.6, .25, r * 1.6)), hexc('7a7a84'), 0)]
    e = M(T(-7, 15, -40))
    o += [ball(M(e, S(9)), (.25, .5, 1.0), .7)] + [ball(M(e, T(dx, dy, 3.4), S(sx, sy, 2.0)), (.3, .8, .35), .6) for dx, dy, sx, sy in ((-1.5, 1.2, 3, 2), (2, -1.5, 2.4, 2.8), (1.2, 2.6, 1.6, 1.0))]
    return o + [box(M(T(5.5, 2.2, -3), S(.12, 4.4, .12)), hexc('c0c4cc'), .2), box(M(T(6.4, 3.8, -3), S(1.8, 1.1, .05)), hexc('d42a2a'), .3, 0)]
def fwsky(t, d, y0=9.0, z=-10.0, n=7, sc=1.0):
    items, fl = [], []
    for i in range(n):
        bx = (i - (n - 1) / 2) * 3.4 * sc + SX; by = y0 + (i % 3) * 2.2
        for rep in (0, 1.5, 3.0):
            k = (t - (i * .19 + rep)) / 1.3
            o2, l2 = burst((bx, by, z - (i % 2) * 3), k, FCOL[i % 5], 4.5 * sc, 16); items += o2; fl += l2
    return items, fl[:6]
def cr(t, mood='open', eyes='wide', arms=(.1, .05), n=(5, 4), z0=2.0): return crowd(t, mood, eyes, arms, n=n, z0=z0)
def fcm(pts, h, dirn=(0, .1, 1), fov=40, m=1.25, lift=0.0): return frame_cam(pts, dirn, fov=fov, margin=m, height=h, lift=lift)
def mayor_at(x, y, z, pose, t, yaw=0.0): return character(M(T(x, y, z), Ry(yaw)), MAYOR, P_(**pose), t)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; t0 = d * .5; b = at(t, t0)
    items = sq(t, stg=False)
    if not at(t, t0 - .25): items += character(M(T(-2.6, 0, 2.0), Ry(.3)), folk(2), P_(mouth='flat', eyes='open'), t)
    elif not b: items += character(M(T(-2.6, 0, 2.0), Ry(.3)), folk(2), HIC(), t)
    else: items += character(M(T(2.8, 0, .4), Ry(-.3)), folk(2), P_(mouth='shock', eyes='wide', larm=(.6, .5), rarm=(.6, .5)), t)
    items += hicpop((-2.6, 3, 2.0), t, t0 - .05) + hicpop((2.8, 3, .4), t, t0, seed=2)
    ov = [st('HICCUP', t, .05, size=120, y=300, bg=TEAL)] + ([st('= TELEPORT', t, t0, size=110, y=450, bg=PURP)] if b else [])
    return dict(items=items, cam=fcm([(-2.6, 0, 2.0), (2.8, 0, .4)], 6.5, (0, .12, 1), lerp(42, 38, ease(sg)), 1.4), env=nenv(), ov=ov, cap_y=1600, flash=.45 if abs(t - t0) < .08 else 0)
def s_dad(t, d, G):
    sg = t / d; t0 = d * .3
    if t < t0 + .05:
        items = dent_room() + character(M(T(0, 0, .4)), DAD0, dict(SIT, **(HIC() if t > t0 - .3 else P_(mouth='open', eyes='tired', hpitch=-.2))), t) + hicpop((0, 3.5, .6), t, t0)
        return dict(items=items, cam=fcm([(-1.6, 0, .4), (1.6, 0, .4)], 5.5, (0, .1, 1), 40, 1.3), env=ienv(), ov=[tag('DAD AT THE DENTIST', 300, size=80)] + hic_ov(t, t0), cap_y=1600, flash=.4 if abs(t - t0) < .08 else 0)
    y = 13.2; b = sg > .68
    items = church(t) + character(M(T(-2.8, y, -4.3), Ry(.15)), DAD0, P_(mouth='flat', eyes='tired', larm=(.6, .6), rarm=(.6, .6)), t) + hicpop((-2.8, y + 3, -4.3), t, t0, seed=3)
    return dict(items=items, cam=fcm([(-2.8, y, -4.3)], 6.0, (.12, .06, 1), 40, 2.0, lift=.6), env=env(WINTER_DAY, shadow_center=(0, 10, -5), shadow_size=24), ov=[tag('THE CHURCH ROOF', 300, size=90)] + ([st('STILL IN THE BIB', t, d * .68, size=86, y=450, bg=BLUE)] if b else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; t0 = d * .3; t1 = d * .72
    if t < t0 or t >= t1:
        back = t >= t1; sty = NANT if back else NAN0
        hic = (not back) and t > t0 - .3
        p = HIC(rprop=bottle_h, rarm=(1.2, .3)) if hic else P_(mouth='grin' if back else 'smile', eyes='happy', rarm=(1.2, .3) if not back else (2.4, .4), rprop=bottle_h if not back else None)
        items = lounge(t) + character(M(T(0, 0, 2.6)), sty, p, t) + hicpop((0, 3.2, 2.8), t, t1 - .02, seed=4)
        return dict(items=items, cam=fcm([(-1.8, 0, 2.6), (1.8, 0, 2.6)], 5.4, (0, .1, 1), 40, 1.3), env=lounge_env(t), ov=[tag('NAN + FIZZY POP', 300, size=84)] if not back else [st('LOOK AT THAT TAN', t, t1, size=90, y=320, bg=GOLD)], cap_y=1600,
                    flash=.35 if abs(t - t1) < .08 else 0)
    items = beach(t) + character(M(T(0, 0, 1.0)), NANT, P_(mouth='grin', eyes='happy', rarm=(2.6, .5), larm=(1.2, .3), lprop=bottle_h), t) + hicpop((0, 3.2, 1.2), t, t0, seed=5)
    return dict(items=items, cam=fcm([(-1.8, 0, 1.0), (1.8, 0, 1.0)], 5.4, (0, .12, 1), 42, 1.4), env=denv(), ov=[(postcard(), 540, 330, 1.0, .9 * pop(t, t0)), st('4 TIMES THIS WEEK', t, d * .45, size=76, y=560, bg=RED)] if sg > .45 else [(postcard(), 540, 330, 1.0, .9 * pop(t, t0))], cap_y=1600,
                flash=.4 if abs(t - t0) < .08 else 0)
HPOS = [(0, 0, -8.4, 0.0), (-2.4, 0, -7.6, .3), (1.8, 0, -6.2, -.2), (-1.0, 0, -5.8, .1), (2.4, 0, -8.2, -.3)]
def s_hale(t, d, G):
    sg = t / d; t0 = d * .38; b = t >= t0
    if not b:
        items = classroom(t) + kids(t, leo=dict(mouth='flat'), others=lambda k: dict(mouth='flat')) + character(M(T(0, 0, -8.4)), HALE, P_(mouth='flat', eyes='open'), t)
        items += [box(M(T(0, 6.2, -10.45), S(9, 1.4, .05)), hexc('d42a2a'), .3, 0)]
        return dict(items=items, cam=cam((1.0, 8.2, 9.6), (-.5, 3.4, -6), 50), env=class_env(t), ov=[st('FIZZY DRINKS: BANNED', t, .05, size=80, y=300, bg=RED)], cap_y=1600)
    k = int((t - t0) / .55); ph = ((t - t0) / .55) % 1; x, y, z, yw = HPOS[k % len(HPOS)]
    items = classroom(t) + kids(t, leo=dict(mouth='shock', hyaw=-.5 * x / 8), others=lambda kk: dict(mouth='open', eyes='wide', hyaw=-.5 * x / 8))
    items += character(M(T(x, y, z), Ry(yw)), HALE, HIC(rarm=(1.6, .3), larm=(.3, .1)) if ph > .8 else P_(mouth='flat', eyes='open', rarm=(1.6, .3)), t)
    items += hicpop((x, y + 3.5, z), t, t0 + k * .55, .9, seed=k)
    return dict(items=items, cam=cam((1.0, 8.2, 9.6), (-.5, 3.4, -6), 50), env=class_env(t), ov=[tag('MR HALE: THE REGISTER', 300, size=72)] + hic_ov(t, t0, 460, 110), cap_y=1600, flash=.25 if ph < .1 else 0)
def s_me(t, d, G):
    sg = t / d; b = sg > .45
    items = bedroom(t) + character(M(T(1.2, 0, -1.0), Ry(-.25)), TESS, P_(mouth='smile' if not b else 'flat', eyes='happy' if not b else 'open', rarm=(1.0, .3) if not b else (.1, .05)), t)
    items += fizzy(M(T(-2.0, 0, -1.6)), 1.0, 1.0, t)
    return dict(items=items, cam=fcm([(-2.2, 0, -1.4), (2.2, 0, -1.0)], 5.0, (.1, .08, 1), 40, 1.25), env=ienv(),
                ov=[tag('TESS, 10', 300, size=110)] + ([st('0 HICCUPS. EVER.', t, d * .45, size=90, y=450, bg=TEAL)] if b else []), cap_y=1600)
def s_nye(t, d, G):
    sg = t / d; b = sg > .45
    items = sq(t) + mayor_at(SX, SY, SZ + .6, dict(mouth='open', talk=1 if b else 0, eyes='happy', rarm=(1.8, .4) if b else (.1, .05)), t)
    return dict(items=items, cam=fcm([(SX - 3, SY, SZ + .6), (SX + 3, SY, SZ + .6)], 6.0, (0, .12, 1), lerp(40, 36, ease(sg)), 1.15), env=nenv(),
                ov=[tag("NEW YEAR'S EVE", 300, size=96)] + ([(clock_img('23:59'), 540, 470, 1.0, pop(t, d * .45))] if b else []), cap_y=1600)
def s_hics(t, d, G):
    sg = t / d; t0 = d * .62; b = at(t, t0)
    items = sq(t) + ([] if b else mayor_at(SX, SY, SZ + .6, HIC() if t > t0 - .3 else dict(mouth='shock', eyes='wide', hpitch=-.1), t)) + hicpop((SX, SY + 3, SZ + .6), t, t0)
    return dict(items=items, cam=fcm([(SX - 1.8, SY, SZ + .6), (SX + 1.8, SY, SZ + .6)], 5.4, (0, .1, 1), 38, 1.25), env=nenv(), ov=hic_ov(t, t0, 320), cap_y=1600, vig=.3, flash=.45 if abs(t - t0) < .08 else 0, shake=.1 if 0 < t - t0 < .3 else 0)
def s_pond(t, d, G):
    sg = t / d
    items = park(t, 8.0) + mayor_at(0, -1.9, 7.5, dict(mouth='flat', eyes='open', larm=(.9, .7), rarm=(.9, .7)), t) + hicpop((0, 2, 7.5), t, .02)
    for i, (x, z, yw) in enumerate(((-3.0, 8.4, .9), (2.8, 8.2, -.9), (-1.8, 10.2, .4), (2.2, 10.0, -.5))): items += ducky(x, z, t + i, .9, yw)
    return dict(items=items, cam=cam((0, 4.8, 22), (0, 1.9, 7.5), 40), env=env(nightenv(), sun_col=(.65, .65, .85), amb_sky=(.55, .55, .7)), ov=hic_ov(t, 0, 320, 100) + [tag('THE DUCK POND', 470, size=90)], cap_y=1600, flash=.4 if t < .1 else 0)
def s_tree(t, d, G):
    sg = t / d; y = 10.9
    items = sq(t) + mayor_at(-6.5, y, -5.1, dict(mouth='shock', eyes='wide', larm=(1.4, -.5), rarm=(1.4, -.5)), t) + hicpop((-6.5, y + 2.5, -5.1), t, .02)
    return dict(items=items, cam=cam((-5.0, y + .5, 9), (-6.5, y + 2.6, -5.5), 46), env=nenv(), ov=hic_ov(t, 0, 320, 100) + [tag('THE TOWN TREE', 470, size=90)], cap_y=1600, flash=.4 if t < .1 else 0)
def s_spain(t, d, G):
    sg = t / d; b = sg > .45
    items = beach(t) + mayor_at(1.7, 0, 1.0, dict(mouth='shock', eyes='wide', larm=(.6, .5), rarm=(.6, .5)), t, -.2) + hicpop((1.7, 3, 1.0), t, .02)
    items += character(M(T(-1.8, 0, 1.0), Ry(.3)), NANT, P_(mouth='grin', eyes='happy', larm=(2.6 + .2 * math.sin(t * 9), .5) if b else (1.2, .3), lprop=None if b else bottle_h), t)
    return dict(items=items, cam=fcm([(-1.8, 0, 1.0), (1.7, 0, 1.0)], 5.4, (0, .12, 1), 40, 1.45), env=denv(), ov=hic_ov(t, 0, 300, 100) + [tag('SPAIN', 440, size=110)] + ([st('HI NAN', t, d * .45, size=90, y=580, bg=GOLD)] if b else []), cap_y=1600,
                flash=.4 if t < .1 else 0)
def s_gone(t, d, G):
    sg = t / d
    items = sq(t) + hicpop((SX, SY + 3, SZ + .6), t, .02)
    return dict(items=items, cam=fcm([(SX - 1.8, SY, SZ + .6), (SX + 1.8, SY, SZ + .6)], 5.4, (0, .1, 1), lerp(38, 34, ease(sg)), 1.25), env=nenv(k=.6), ov=hic_ov(t, 0, 320, 100) + [st('GONE', t, d * .35, size=140, y=480, bg=NAVY)] if sg > .35 else hic_ov(t, 0, 320, 100), cap_y=1600, vig=.4,
                flash=.4 if t < .1 else 0)
def s_ten(t, d, G):
    sg = t / d; b = sg > .4
    items = sq(t, stg=False) + cr(t, 'shock' if b else 'flat', 'wide', (.1, .05), (5, 4), 2.0)
    return dict(items=items, cam=fcm([(-5, 0, 2), (5, 0, -1)], 6.0, (0, .14, 1), 40, 1.0), env=nenv(k=.5),
                ov=[(clock_img('23:59:50', (230, 80, 60)), 540, 320, 1.0, pop(t, .05))] + ([st('NO MAYOR. NO FIREWORKS.', t, d * .4, size=70, y=500, bg=RED)] if b else []), cap_y=1600, vig=.3)
def s_boo(t, d, G):
    sg = t / d; t0 = d * .45; t1 = d * .72; b = at(t, t0)
    items = sq(t, stg=False) + cr(t, 'open' if b and t < t1 else 'flat', 'wide' if b else 'open', (2.4, .5) if b and t < t1 else (.1, .05), (5, 4), 2.0)
    return dict(items=items, cam=fcm([(-5, 0, 2), (5, 0, -1)], 6.0, (0, .14, 1), 40 if t < t1 else 36, 1.0), env=nenv(k=.5),
                ov=[tag('SCARE THE HICCUPS AWAY', 300, size=66)] + ([st('BOO!', t, t0, size=170, y=470, bg=RED)] if b and t < t1 else []) + ([st('...AT NOBODY', t, t1, size=96, y=470, bg=NAVY)] if t >= t1 else []),
                cap_y=1600, shake=.12 if b and t < t0 + .4 else 0)
def s_see(t, d, G):
    sg = t / d
    items = sq(t, stg=False) + character(M(T(-1.4, 0, 2.6), Ry(.35)), TESS, P_(mouth='flat', eyes='look', hyaw=.6), t)
    items += character(M(T(2.0, 0, 1.6), Ry(-.3)), NANT, P_(mouth='flat', eyes='open', rarm=(1.2, .3), rprop=bottle_h), t)
    return dict(items=items, cam=fcm([(-1.6, 0, 2.6), (2.4, 0, 1.6)], 5.2, (0, .1, 1), lerp(40, 35, ease(sg)), 1.2), env=nenv(k=.5), ov=[tag("NAN'S FIZZY POP", 300, size=90)], cap_y=1600)
def s_drink(t, d, G):
    sg = t / d
    r = M(T(0, 0, 2.6), Ry(1.0))
    items = sq(t, stg=False) + character(r, TESS, P_(mouth='open', eyes='closed', rarm=(2.0, .1), larm=(2.0, .1), hpitch=-.3), t)
    items += fizzy(M(r, T(0, 3.55 + .7, .6 + 1.2), Rx(-2.1)), .42, max(0, 1 - sg), t)
    return dict(items=items, cam=fcm([(-1.4, 0, 2.6), (1.4, 0, 2.6)], 4.6, (0, .12, 1), lerp(40, 34, ease(sg)), 1.25), env=nenv(k=.5), ov=[st('THE WHOLE BOTTLE', t, .1, size=96, y=300, bg=GREEN)] + ([tag('GLUG GLUG GLUG', 460, size=80)] if sg > .4 else []), cap_y=1600,
                shake=.04)
def s_hic(t, d, G):
    sg = t / d; t0 = d * .78; b = at(t, t0)
    items = sq(t, stg=False) + ([] if b else character(M(T(0, 0, 2.6)), TESS, HIC() if t > t0 - .35 else P_(mouth='flat', eyes='wide', larm=(.4, .2), rarm=(.4, .2)), t)) + hicpop((0, 2.6, 2.8), t, t0, .9)
    return dict(items=items, cam=fcm([(-1.4, 0, 2.6), (1.4, 0, 2.6)], 4.6, (0, .1, 1), lerp(36, 32, ease(sg)), 1.25), env=nenv(k=.5), ov=[tag('FIRST TIME EVER', 300, size=90)] + hic_ov(t, t0 - .3, 470, 150), cap_y=1600, vig=.35,
                flash=.7 if abs(t - t0) < .1 else 0)
def s_moon(t, d, G):
    sg = t / d; b = sg > .5; mh = (t % .9) < .25
    items = moonland(t) + character(M(T(-1.6, .15, 1.6), Ry(.4)), TESS, P_(mouth='shock' if not b else 'smile', eyes='wide' if not b else 'happy', hyaw=.4 if b else 0), t) + hicpop((-1.6, 2.6, 1.6), t, .02, .9)
    items += character(M(T(2.0, .15, 1.0), Ry(-.3)), MAYOR, dict(SIT, **(HIC(jump=-.4) if mh else P_(mouth='sad', eyes='tired', larm=(.9, -.3), rarm=(.9, -.3)))), t)
    return dict(items=items, cam=fcm([(-1.8, 0, 1.6), (2.3, 0, 1.0)], 5.0, (0, .14, 1), 42, 1.25), env=menv(), ov=[tag('THE MOON', 300, size=110)] + ([st('+ THE MAYOR', t, d * .5, size=96, y=450, bg=NAVY)] if b else []), cap_y=1600, flash=.45 if t < .1 else 0)
def s_grab(t, d, G):
    sg = t / d; t0 = d * .84; b = at(t, t0)
    hic = t > t0 - .3
    items = moonland(t) + hicpop((0, 2.8, 1.4), t, t0, 1.3)
    if not b:
        items += character(M(T(-1.1, .15, 1.4), Ry(.3)), TESS, HIC(rarm=(.7, -.25)) if hic else P_(mouth='smile', eyes='open', rarm=(.7, -.25), hyaw=.2), t)
        items += character(M(T(1.5, .15, 1.4), Ry(-.3)), MAYOR, HIC(larm=(.7, -.25)) if hic else P_(mouth='flat', eyes='wide', larm=(.7, -.25), hyaw=-.2), t)
    return dict(items=items, cam=fcm([(-1.8, 0, 1.4), (2.1, 0, 1.4)], 5.0, (0, .12, 1), 38, 1.25), env=menv(), ov=[tag('GRAB HIS HAND', 300, size=90)] + ([st('3... 2... 1...', t, d * .35, size=96, y=450, bg=PURP)] if sg > .35 else []) + hic_ov(t, t0 - .3, 600, 120), cap_y=1600,
                flash=.7 if abs(t - t0) < .1 else 0)
def s_back(t, d, G):
    sg = t / d; b = sg > .45
    items = sq(t, mdx=1.0) + hicpop((SX, SY + 3, SZ + .6), t, .02, 1.3)
    items += character(M(T(SX - .6, SY, SZ + 1.0), Ry(.1)), TESS, P_(mouth='open', eyes='wide', rarm=(1.6, .3)), t) + mayor_at(SX + 2.5, SY, SZ + .6, dict(mouth='shock', eyes='wide', larm=(.6, .5), rarm=(.6, .5)), t, -.2)
    return dict(items=items, cam=fcm([(SX - 2.2, SY, SZ + 1.0), (SX + 2.6, SY, SZ + .6)], 5.6, (0, .1, 1), 38, 1.2), env=nenv(), ov=[tag('BACK ON STAGE', 300, size=96)] + ([(clock_img('23:59:59', (230, 80, 60)), 540, 470, 1.0, pop(t, d * .45))] if b else []), cap_y=1600,
                flash=.45 if t < .1 else 0)
def s_hny(t, d, G):
    sg = t / d; t0 = d * .25; b = at(t, t0)
    fi, fl = fwsky(t - t0, d) if b else ([], [])
    items = sq(t, mdx=1.0) + fi + character(M(T(SX - .6, SY, SZ + 1.0)), TESS, P_(mouth='open', eyes='happy' if b else 'wide', rarm=(2.7, .3) if b else (1.6, .3), larm=(2.7, .3) if b else (.1, .05), jump=.4 * abs(math.sin(t * 6)) if b else 0), t)
    items += mayor_at(SX + 2.5, SY, SZ + .6, dict(mouth='grin', eyes='happy', larm=(2.4, .4), rarm=(2.4, .4)) if b else dict(mouth='open', eyes='wide'), t, -.2)
    return dict(items=items, cam=fcm([(SX - 2.2, SY, SZ + 1.0), (SX + 2.6, SY, SZ + .6)], 7.5, (0, .14, 1), 42, 1.1), env=nenv(fl), ov=[st('1!', t, .05, size=200, y=320, bg=RED)] if not b else [st('HAPPY NEW YEAR!', t, t0, size=100, y=320, bg=RED)], cap_y=1600,
                flash=.5 if abs(t - t0) < .08 else 0)
def s_now(t, d, G):
    sg = t / d; b = sg > .6
    items = sq(t, mdx=-1.4) + character(M(T(SX, SY, SZ + 1.0)), TESS, P_(mouth='grin', eyes='happy', rarm=(1.2, .3), rprop=bottle_h), t)
    items += [i for j, x in enumerate((-1.4, 1.4)) for i in fizzy(M(T(SX + x, SY, SZ + .2)), .8, 1.0, t + j)] + [i for j, x in enumerate((-.7, .7, 2.1, -2.1)) for i in fizzy(M(T(SX + x, SY, SZ - .8)), .8, 1.0, t + j)]
    return dict(items=items, cam=fcm([(SX - 2.0, SY, SZ + 1.0), (SX + 2.0, SY, SZ + 1.0)], 4.8, (0, .1, 1), 38, 1.25), env=nenv(), ov=[tag('EVERY NEW YEAR', 300, size=96)] + ([st('JUST IN CASE', t, d * .6, size=96, y=450, bg=GREEN)] if b else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; t0 = d * .2; b = at(t, t0)
    items = sq(t, mdx=-1.4) + ([] if b else character(M(T(SX, SY, SZ + 1.0)), TESS, HIC(rprop=bottle_h), t)) + hicpop((SX, SY + 2.6, SZ + 1.0), t, t0, .9)
    return dict(items=items, cam=fcm([(SX - 2.0, SY, SZ + 1.0), (SX + 2.0, SY, SZ + 1.0)], 4.8, (0, .1, 1), 38, 1.25), env=nenv(),
                ov=hic_ov(t, t0 - .2, 320, 130) + ([st('WHERE WOULD YOU', t, d * .4, size=86, y=480, bg=NAVY), st('HICCUP TO?', t, d * .5, size=110, y=620, bg=TEAL)] if sg > .4 else []), cap_y=1600, flash=.5 if abs(t - t0) < .08 else 0)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, when you hiccup, [drama] you teleport.", fn=s_hook, music=.9, pad=0.40, sfx=P((.02, 'boom', .4), (.48, 'pop', .6), (.5, 'whoosh', .3))),
    dict(say="[n] Dad hiccuped at the dentist. [flat] He landed on the church roof. Still wearing the bib.", fn=s_dad, music=1.0, pad=0.35, sfx=P((.3, 'pop', .6), (.68, 'ding', .35))),
    dict(say="[n] Nan drinks fizzy pop. [flat] She's been to Spain four times this week. [flat] Look at that tan.", fn=s_nan, music=1.0, pad=0.35, sfx=P((.3, 'pop', .6), (.72, 'pop', .6))),
    dict(say="[n] School banned fizzy drinks. [flat] Didn't help. Mr Hale hiccups through the register.", fn=s_hale, music=1.0, pad=0.35, sfx=lambda d, v: [(d * .38 + .55 * k, 'pop', .5) for k in range(int(d * .62 / .55) + 1)]),
    dict(say="[n] Me? I'm Tess. I'm ten. [flat] I've never had the hiccups. Not once.", fn=s_me, music=.85, pad=0.40, sfx=P((.45, 'ding', .35),)),
    dict(say="[n] But one day, it's New Year's Eve. [n] The mayor's on stage, ready for the countdown.", fn=s_nye, music=.9, pad=0.35, sfx=P((.05, 'cheer', .3), (.45, 'notif', .35))),
    dict(say="[drama] And he gets the hiccups.", fn=s_hics, music=.4, pad=0.45, sfx=P((.62, 'pop', .7), (.64, 'scratch', .35))),
    dict(say="[flat] Hic. He's in the duck pond.", fn=s_pond, music=.9, pad=0.30, sfx=P((.01, 'pop', .6),)),
    dict(say="[flat] Hic. He's on top of the town tree.", fn=s_tree, music=.9, pad=0.30, sfx=P((.01, 'pop', .6),)),
    dict(say="[flat] Hic. He's in Spain. With Nan.", fn=s_spain, music=.9, pad=0.30, sfx=P((.01, 'pop', .6), (.5, 'ding', .3))),
    dict(say="[flat] Hic. Gone.", fn=s_gone, music=.5, pad=0.50, sfx=P((.01, 'pop', .6), (.4, 'sad_trombone', .3))),
    dict(say="[fast] Ten seconds to midnight. [flat] No mayor. No countdown. No fireworks.", fn=s_ten, music=.7, pad=0.35, sfx=P((.05, 'buzz', .35),)),
    dict(say="[n] So the whole town tries to scare his hiccups away. [punch] Boo! [flat] At nobody.", fn=s_boo, music=.8, pad=0.40, sfx=P((.45, 'boom', .45), (.72, 'sad_trombone', .25))),
    dict(say="[n] Then I see Nan's fizzy pop.", fn=s_see, music=.6, pad=0.35, sfx=P((.5, 'riser', .3),)),
    dict(say="[drama] I drink the whole bottle.", fn=s_drink, music=.6, pad=0.40, sfx=P((.2, 'huss', .4),)),
    dict(say="[n] And for the first time in my life. [punch] Hic.", fn=s_hic, music=.5, pad=0.45, sfx=P((.78, 'pop', .8), (.79, 'whoosh', .4))),
    dict(say="[n] I land on the moon. [flat] Right next to the mayor.", fn=s_moon, music=1.0, pad=0.35, sfx=P((.01, 'pop', .6), (.5, 'ding', .35))),
    dict(say="[n] I grab his hand. [drama] Three. Two. One. Hic!", fn=s_grab, music=.8, pad=0.35, sfx=P((.35, 'riser', .35), (.84, 'pop', .8))),
    dict(say="[n] We pop back on stage. [fast] With one second to go.", fn=s_back, music=.9, pad=0.30, sfx=P((.01, 'pop', .6), (.45, 'notif', .4))),
    dict(say="[hype] One! Happy New Year!", fn=s_hny, music=1.2, pad=0.70, sfx=P((.25, 'boom', .5), (.3, 'cheer', .45), (.55, 'boom', .4), (.8, 'boom', .35))),
    dict(say="[n] Now every New Year, the town gives me fizzy pop. [flat] Just in case.", fn=s_now, music=1.0, pad=0.35, sfx=P((.6, 'ding', .35),)),
    dict(say="[flat] Hic. [q] Where would you hiccup to?", fn=s_end, music=1.0, pad=0.70, sfx=P((.2, 'pop', .7),)),
]
