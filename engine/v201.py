"""Short 201 — 'In this town, your shadow does what you really want to do.' Dad does the washing up while his shadow is asleep on the sofa; Nan goes to church, her shadow goes to bingo (it just shouted house); Mr Hale's shadow goes home at nine o'clock every morning. Juno (10) is the only one whose shadow copies her, exactly: the town thinks she's boring. One day the mayor gives his big speech in the square, the sun comes out, his shadow yawns and walks off; then every shadow in the crowd gets up and leaves. By sunset there are no shadows anywhere: the town goes flat and grey, Dad walks into a lamp post twice. Juno follows little black footprints in the snow to the park: every shadow in town is having a massive snowball fight, because that's what everybody really wanted to do. She tells the town; the grown-ups go and play, even the mayor, even Mr Hale (snowball in the face), and one by one the shadows come back and stick. 'My shadow? Still copies me. I was already at the park.' 'What would your shadow do?' ~80s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import DAD, NAN, kitchen
from v17 import HALE, classroom, class_env, kids
from v19 import pop
from v64 import tag, st, folk
from v109 import MAYOR
from v132 import street
from v156 import church
from v189 import vhall
from v180 import clock_img
from v195 import stage, mic, fcm, ienv, SX, SZ, SY

OUTFILE = 'Short 201 - Your Shadow Does What You Really Want.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2010; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", "nine o'clock.": '9:00.'}
HIGHLIGHT = ['shadow', 'shadow?', 'shadows', 'really', 'want', 'washing', 'asleep', 'sofa.', 'church.', 'bingo.', 'house.', 'hale', '9:00.', 'morning.',
             'juno.', '10.', 'copies', 'exactly.', 'boring.', 'mayor', 'speech', 'yawns.', 'leaves.', 'sunset,', 'grey.', 'lamp', 'post.', 'twice.',
             'footprints', 'park.', 'snowball', 'fight.', 'everyone', 'even', 'back.', 'stick.', 'already']

# ---------- cast ----------
DAD0 = dict(DAD, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
def nanhat(hd): return [cyl(M(hd, T(0, 1.05, 0), S(1.9, .12, 1.9)), hexc('8a3ad8')), cyl(M(hd, T(0, 1.3, 0), S(1.2, .45, 1.2)), hexc('8a3ad8')), ball(M(hd, T(.5, 1.4, .4), S(.3)), hexc('ff6ab0'))]
NANC = dict(NAN0, head_extra=nanhat)
JUNO = dict(skin=SKIN2, shirt=hexc('ffb21a'), sleeve=hexc('ffb21a'), stripe=hexc('2a6ad8'), pants=hexc('3a2f6a'), shoes=hexc('e83a3a'), hair=(hexc('1a1010'), 'curly'),
            scale=.8, seed=2011)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (140, 60, 210); NAVY = (30, 40, 90); INK = (25, 25, 35)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def at(t, t0): return t >= t0

# ---------- shadows ----------
SHD = (0.045, 0.045, 0.075); GLOW = (0.92, 0.95, 1.0)
def shadowize(items, glow=True):
    """turn any items into a shadow: all near-black; the black face features (eyes, mouth) glow white"""
    o = []
    for it in items:
        k, m, col, e, bv = it
        if glow and tuple(col) == tuple(BLACK): o.append((k, m, GLOW, 1.0, bv))
        else: o.append((k, m, SHD, 0.0, bv))
    return o
def shade(m, style, pose, t): return shadowize(character(m, style, pose, t))
def flat(x, z, style, pose, t, ang=.75, y=.04, k=1.0):
    """flat shadow on the ground from the feet at (x, z), cast away from camera at angle ang (k = length 0..1, for growing back)"""
    return shadowize(character(M(T(x, y, z), Ry(ang), Rx(-math.pi / 2), S(1, k, .03)), style, pose, t), glow=False)
def person(x, z, style, pose, t, yaw=0.0, sh=True, ang=.75):
    o = character(M(T(x, 0, z), Ry(yaw)), style, pose, t)
    return o + (flat(x, z, style, pose, t, ang + yaw) if sh else [])
def zzz(t, x, y, z): return [box(M(T(x + .5 * i + .2 * math.sin(t * 2 + i), y + .7 * i + ((t * .8) % .7), z), Rz(.3), S(.35 + .12 * i, .08, .05)), GLOW, 1.0, 0) for i in range(3)]

# ---------- sets ----------
def denv(): return env(WINTER_DAY, sun_col=(1.1, 1.0, .88), shadow_center=(0, 2, 0), shadow_size=30)
def genv(): return env(WINTER_DAY, sky_top=(.52, .53, .57), sky_bot=(.68, .68, .7), sun_col=(.18, .18, .2), amb_sky=(.8, .8, .82), amb_gnd=(.62, .62, .64), fog=(.66, .66, .68), fog_d=.012)
def senv(): return env(WINTER_DAY, sky_top=(.35, .3, .6), sky_bot=(1.0, .6, .4), sun_dir=(-.8, -.35, -.4), sun_col=(1.1, .7, .45), amb_sky=(.5, .45, .55), fog=(.9, .6, .5), shadow_center=(0, 2, 0), shadow_size=30)
def penv(): return env(WINTER_DAY, sun_col=(1.0, .95, .9), shadow_center=(0, 2, 0), shadow_size=34)
def lamp(x, z, bent=0.0):
    return [cyl(M(T(x, 3.5, z), Rz(bent), S(.25, 7, .25)), hexc('2a2f3a'), .1), box(M(T(x, 0, z), Rz(bent), T(.7, 7, 0), S(1.6, .25, .3)), hexc('2a2f3a')), ball(M(T(x, 0, z), Rz(bent), T(1.4, 6.7, 0), S(.6, .4, .6)), (1, .9, .6), .3)]
def spark(t):
    """snowy park: pines, bench, path, far houses"""
    o = ground(hexc('eef2f8')) + [box(M(T(0, .02, -2), S(3.6, .04, 40)), hexc('d6dce6'), 0, 0)]
    for (x, z, s) in ((-9, -8, 1.3), (9, -9, 1.4), (-15, -16, 1.6), (14, -17, 1.7), (-4, -20, 1.5), (5, -22, 1.4)): o += tree_pine(x, z, s, snow=True, star=False)
    o += [box(M(T(-7, 1.0, 2), S(4, .3, 1.2)), hexc('6b4a2a'), 0, .03), box(M(T(-7, 1.6, 1.4), S(4, 1.2, .2)), hexc('6b4a2a'), 0, .03)]
    return o + snow(t, (0, 0, 0), 30, 22)
def sball(p, s=.38): return [ball(M(T(*p), S(s)), hexc('f6f8ff'), .15)]
def fight(t, n=8, cast=None, shadows=True, z0=-1.0):
    """two lines throwing snowballs at each other; cast(i) -> style; shadows=True -> shadow figures"""
    o = []; r = random.Random(7)
    for i in range(n):
        side = -1 if i % 2 == 0 else 1; row = i // 2
        x = side * (3.4 + 1.6 * (row % 2)); z = z0 - row * 2.8 + (side * .5)
        ph = (t * 1.3 + i * .37) % 1.0
        sty = cast(i) if cast else folk(30 + i)
        p = P_(mouth='grin', eyes='happy', rarm=(2.4 if ph < .3 else .4, .3), larm=(.8, .5), jump=.25 * abs(math.sin(t * 5 + i)), lean=.1 * side)
        yaw = -side * 1.1
        o += shade(M(T(x, 0, z), Ry(yaw)), sty, p, t) if shadows else character(M(T(x, 0, z), Ry(yaw)), sty, p, t)
        # the ball in the air: from this thrower to the other side
        k = ((t * .9 + i * .29) % 1.0)
        bx = lerp(x, -x, k); bz = lerp(z, z - 1.0, k); by = 4.2 + 3.0 * math.sin(math.pi * k)
        o += sball((bx, by, bz))
    return o
def footprints(t, n=12, z0=4.0, k=1.0):
    o = []
    for i in range(int(n * k)):
        z = z0 - i * 1.3; x = .5 * ((-1) ** i) + .3 * math.sin(i * .7)
        o.append(ball(M(T(x, .03, z), S(.6, .05, 1.0)), SHD))
    return o
def sq(t):
    o = ground(hexc('e8eef6')) + [box(M(T(0, 5, -16), S(18, 10, 8)), hexc('d8c49a'), 0, .1), box(M(T(0, 10.4, -16), S(19.5, 1, 9.4)), WHITE, 0, .15)]
    o += [box(M(T(-5 + 2.5 * i, 7, -11.9), S(1.0, 2.0, .1)), hexc('6a8ab0'), .2, 0) for i in range(5)] + tree_pine(-8.5, -6, 1.4, snow=True, star=True)
    return o + stage(t) + mic(SX, SY, SZ + 1.6)
def mayor_up(t, pose, sh=True, ang=.75):
    o = character(M(T(SX, SY, SZ + .6)), MAYOR, P_(**pose), t)
    return o + (flat(SX, SZ + .6, MAYOR, P_(**pose), t, ang, y=SY + .03) if sh else [])
def crowd(t, mood='flat', shadows=True, leave=0.0, n=(5, 4), z0=2.0, pose=None):
    """the audience; leave 0..1: their shadow figures stand up and walk off to the right"""
    o = []
    for r in range(len(n)):
        for c in range(n[r]):
            x = (c - (n[r] - 1) / 2) * 2.5 + (r % 2) * .6; z = z0 - r * 3.0; s = folk(r * 10 + c)
            p = P_(mouth=mood, eyes='wide' if mood == 'shock' else 'open', hyaw=(.5 if leave > 0 else 0))
            if pose: p.update(pose)
            o += character(M(T(x, 0, z), Ry(-.04 * x)), s, p, t)
            if shadows and leave <= 0: o += flat(x, z, s, p, t, 2.4)
            elif leave > 0:
                kk = min(1, max(0, leave * 1.6 - (c + r) * .06))
                if kk < 1: o += shade(M(T(x + 1.0 + 14 * kk, 0, z + 1.4), Ry(1.4)), s, P_(walk=1.0, mouth='grin', eyes='happy'), t + c)
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, n=6) + person(-1.2, 1.4, folk(4), P_(mouth='flat', eyes='open', rarm=(.6, .3), rprop=None), t, .25, sh=False)
    items += flat(-1.2, 1.4, folk(4), P_(), t, 1.0) if not b else shade(M(T(2.2, 0, .2), Ry(-.3)), folk(4), P_(mouth='grin', eyes='happy', larm=(2.6, .4), rarm=(2.6, .4), jump=.3 * abs(math.sin(t * 7))), t)
    ov = [st('YOUR SHADOW', t, .05, size=110, y=300, bg=INK)] + ([st('= WHAT YOU REALLY WANT', t, d * .45, size=72, y=440, bg=PURP)] if b else [])
    return dict(items=items, cam=fcm([(-2.2, 0, 1.4), (3.0, 0, .2)], 5.4, (0, .12, 1), lerp(42, 38, ease(sg)), 1.3), env=denv(), ov=ov, cap_y=1600, flash=.3 if abs(t - d * .45) < .08 else 0)
def s_dad(t, d, G):
    sg = t / d; b = sg > .42
    if not b:
        items = kitchen(t)[:-1] + [box(M(T(0, 1.6, 1.0), S(3.6, 3.2, 2.2)), hexc('c0c4cc'), .1, .1), box(M(T(0, 3.22, 1.0), S(3.0, .1, 1.6)), hexc('6a8ab0'), .3, 0)]
        items += [ball(M(T(-1.1 + .45 * i, 3.35 + .15 * math.sin(t * 3 + i), .8 + .2 * (i % 2)), S(.32)), WHITE, .25) for i in range(6)]
        items += character(M(T(0, 0, -.8)), DAD0, P_(mouth='sad', eyes='tired', larm=(.9, -.4), rarm=(.9 + .2 * math.sin(t * 8), -.4)), t)
        return dict(items=items, cam=fcm([(-1.8, 0, -.8), (1.8, 0, -.8)], 5.4, (0, .14, 1), 40, 1.3), env=ienv(), ov=[tag('DAD: WASHING UP', 300, size=84)], cap_y=1600)
    items = kitchen(t)[:-1] + couch(0, -1.0, hexc('5a6b8c'))
    items += shade(M(T(-.8, .9, -.6), Rz(.25)), DAD0, dict(SIT, mouth='open', eyes='closed', larm=(.2, .4), rarm=(.2, .4), hpitch=.3), t) + zzz(t, -.4, 5.0, -.4)
    return dict(items=items, cam=fcm([(-3.4, 0, -1.0), (3.4, 0, -1.0)], 4.6, (0, .2, 1), 40, 1.1), env=ienv(), ov=[st('HIS SHADOW: ASLEEP', t, d * .42, size=80, y=300, bg=INK)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; t1 = d * .45
    if t < t1:
        items = church(t, .8) + character(M(T(0, 0, 0)), NANC, P_(mouth='smile', eyes='happy', larm=(.6, .1), rarm=(.6, .1)), t)
        return dict(items=items, cam=fcm([(-1.8, 0, 0), (1.8, 0, 0)], 5.4, (0, .12, 1), 40, 1.35), env=denv(), ov=[tag('NAN: CHURCH', 300, size=96), st('NO SHADOW?', t, d * .2, size=86, y=440, bg=INK)], cap_y=1600)
    j = (t - t1) > d * .2
    items = vhall(t) + shade(M(T(0, 0, 1.0)), NANC, P_(mouth='open' if j else 'grin', eyes='happy', rarm=(2.7, .3) if j else (1.2, .3), larm=(2.7, .3) if j else (.1, .05), jump=.4 * abs(math.sin(t * 6)) if j else 0), t)
    return dict(items=items, cam=fcm([(-1.8, 0, 1.0), (1.8, 0, 1.0)], 5.6, (0, .12, 1), 40, 1.35), env=ienv(),
                ov=[tag('HER SHADOW: BINGO', 300, size=86)] + ([st('HOUSE!', t, t1 + d * .2, size=170, y=480, bg=RED)] if j else []), cap_y=1600, shake=.08 if j and t < t1 + d * .3 else 0)
def s_hale(t, d, G):
    sg = t / d; b = sg > .3
    items = classroom(t) + kids(t, leo=dict(mouth='shock' if b else 'flat'), others=lambda k: dict(mouth='open' if b else 'flat', eyes='wide' if b else 'open'))
    items += character(M(T(-1.5, 0, -8.4)), HALE, P_(mouth='flat', eyes='open', rarm=(1.5, .3)), t)
    if b:
        k = (t - d * .3) / (d * .7)
        items += shade(M(T(lerp(1.0, 7.5, k), 0, -8.0), Ry(1.5)), HALE, P_(walk=1.0, mouth='grin', eyes='happy', rarm=(.2, .1)), t)
    return dict(items=items, cam=cam((1.0, 8.2, 9.6), (.5, 3.4, -6), 50), env=class_env(t), ov=[(clock_img('9:00'), 540, 330, 1.0, pop(t, .05))] + ([st('HOME TIME', t, d * .3, size=100, y=520, bg=INK)] if b else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; w = 2.6 if (t % 1.0) < .5 else 1.8
    p = P_(mouth='smile', eyes='happy', rarm=(w, .4))
    items = street(t, n=6) + character(M(T(0, 0, 1.6), Ry(-.15)), JUNO, p, t) + flat(0, 1.6, JUNO, p, t, .9)
    return dict(items=items, cam=fcm([(-2.0, 0, 1.6), (2.0, 0, .2)], 4.6, (0, .3, 1), 40, 1.3), env=denv(), ov=[tag('JUNO, 10', 300, size=110)] + ([st('COPIES ME. EXACTLY.', t, d * .55, size=78, y=440, bg=INK)] if sg > .55 else []), cap_y=1600)
def s_boring(t, d, G):
    sg = t / d
    items = street(t, n=6) + character(M(T(0, 0, 1.6)), JUNO, P_(mouth='flat', eyes='open'), t) + flat(0, 1.6, JUNO, P_(), t, .9)
    for i, (x, z) in enumerate(((-3.4, -1.0), (3.4, -1.0), (-2.2, -4.2), (2.2, -4.2))):
        s = folk(12 + i); p = P_(mouth='flat', eyes='tired', larm=(.5, .6), rarm=(.5, .6))
        items += character(M(T(x, 0, z), Ry(-.2 * x)), s, p, t) + shade(M(T(x + (2.0 if x > 0 else -2.0), 0, z - 1.4), Ry(-.2 * x)), s, P_(mouth='grin', eyes='happy', larm=(2.6, .4), rarm=(2.6, .4), jump=.3 * abs(math.sin(t * 6 + i))), t)
    return dict(items=items, cam=fcm([(-5.4, 0, -2.4), (5.4, 0, -2.4), (0, 0, 1.6)], 5.0, (0, .2, 1), 42, .95), env=denv(), ov=[st('BORING', t, d * .4, size=150, y=320, bg=NAVY)] if sg > .4 else [], cap_y=1600)
def s_speech(t, d, G):
    sg = t / d; b = sg > .45
    items = sq(t) + mayor_up(t, dict(mouth='open', talk=1, eyes='happy', rarm=(1.8, .4) if b else (.1, .05)))
    return dict(items=items, cam=fcm([(SX - 3, SY, SZ + .6), (SX + 3, SY, SZ + .6)], 6.0, (0, .14, 1), lerp(40, 36, ease(sg)), 1.15), env=denv(),
                ov=[tag("THE MAYOR'S BIG SPEECH", 300, size=80)], cap_y=1600)
def s_yawn(t, d, G):
    sg = t / d; t1 = d * .45; b = at(t, t1)
    items = sq(t) + mayor_up(t, dict(mouth='open', talk=1, eyes='happy', rarm=(1.8, .4)), sh=False)
    if not b: items += shade(M(T(SX + 2.4, SY, SZ), Ry(-.3)), MAYOR, P_(mouth='open', eyes='closed', larm=(2.6, .2), rarm=(2.6, .2), hpitch=-.3), t)
    else:
        k = (t - t1) / (d - t1); items += shade(M(T(SX + 2.4 + 9 * k, SY, SZ), Ry(1.5)), MAYOR, P_(walk=1.0, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fcm([(SX - 1.8, SY, SZ + .6), (SX + 4.0, SY, SZ)], 5.6, (0, .1, 1), 40, 1.2), env=denv(),
                ov=[st('YAWN', t, .1, size=130, y=300, bg=INK)] + ([st('...AND LEAVES', t, t1, size=96, y=440, bg=PURP)] if b else []), cap_y=1600)
def s_leave(t, d, G):
    sg = t / d
    items = sq(t) + mayor_up(t, dict(mouth='shock', eyes='wide'), sh=False) + crowd(t, 'shock', leave=sg)
    return dict(items=items, cam=fcm([(-5, 0, 2), (5, 0, -1)], 6.0, (0, .3, 1), 42, 1.0), env=denv(), ov=[tag('EVERY SHADOW', 300, size=110)], cap_y=1600)
def s_grey(t, d, G):
    sg = t / d; k = ease(min(1, sg * 1.4))
    items = street(t, n=8)
    for i, (x, z) in enumerate(((-3, .4), (0, 1.6), (3, .2))):
        items += character(M(T(x, 0, z), Ry(-.1 * x)), (JUNO if i == 1 else folk(20 + i)), P_(mouth='flat', eyes='open', hyaw=.3 * math.sin(t + i)), t)
    return dict(items=items, cam=fcm([(-4, 0, .4), (4, 0, .2)], 5.2, (0, .14, 1), 40, 1.2), env=env_mix(senv(), genv(), k),
                ov=[tag('SUNSET', 300, size=100)] + ([st('NO SHADOWS. ANYWHERE.', t, d * .45, size=76, y=440, bg=INK)] if sg > .45 else []), cap_y=1600, vig=.3)
def s_lamp(t, d, G):
    sg = t / d; hits = (d * .3, d * .7)
    bump = any(0 <= t - h < .35 for h in hits)
    x = -1.6 + (.3 if bump else .0)
    items = street(t, n=8) + lamp(1.2, 1.0) + character(M(T(x + .9 if not bump else x + 1.3, 0, 1.0), Ry(1.2)), DAD0, P_(mouth='shock' if bump else 'flat', eyes='closed' if bump else 'open', walk=0 if bump else .7, hpitch=-.2 if bump else 0, lean=-.15 if bump else 0), t)
    return dict(items=items, cam=fcm([(-1.8, 0, 1.0), (2.6, 0, 1.0)], 7.0, (0, .1, 1), 40, 1.2), env=genv(),
                ov=[tag('DAD', 300, size=110)] + ([st('TWICE', t, hits[1], size=130, y=450, bg=RED)] if t >= hits[1] else []), cap_y=1600, shake=.15 if bump else 0)
def s_prints(t, d, G):
    sg = t / d
    items = street(t, n=8) + footprints(t, 14, 3.0, min(1, .4 + sg)) + character(M(T(-1.3, 0, 3.4), Ry(.5)), JUNO, P_(mouth='open', eyes='wide', hpitch=.35, hyaw=.3), t)
    return dict(items=items, cam=cam((2.5, 6.5, 13), (-.3, 1.5, -1.0), 50), env=genv(), ov=[tag('LITTLE BLACK FOOTPRINTS', 300, size=74)], cap_y=1600)
def s_follow(t, d, G):
    sg = t / d
    items = spark(t) + footprints(t, 14, 6.0) + character(M(T(0, 0, lerp(6.0, 3.0, sg)), Ry(math.pi)), JUNO, P_(walk=1.0, mouth='flat'), t)
    return dict(items=items, cam=cam((2.0, 5.5, lerp(19, 16, sg)), (0, 2.2, -3), 46), env=genv(), ov=[tag('THE PARK', 300, size=110)], cap_y=1600)
def s_fight(t, d, G):
    sg = t / d; b = sg > .35
    items = spark(t) + fight(t, 10, shadows=True, z0=0.0) + character(M(T(-3.6, 0, 5.6), Ry(.6)), JUNO, P_(mouth='shock', eyes='wide', hyaw=.6), t)
    return dict(items=items, cam=cam(lerpv((0, 6.0, 15), (1.0, 7.5, 13), ease(sg)), (0, 2.6, -3), 48), env=penv(),
                ov=([st('MASSIVE', t, d * .35, size=120, y=300, bg=INK), st('SNOWBALL FIGHT', t, d * .5, size=100, y=440, bg=BLUE)] if b else []), cap_y=1600)
def s_why(t, d, G):
    sg = t / d
    items = spark(t) + fight(t, 8, shadows=True, z0=-1.5) + character(M(T(0, 0, 3.0)), JUNO, P_(mouth='smile', eyes='happy', hyaw=.3), t)
    return dict(items=items, cam=fcm([(-2, 0, 3.0), (2, 0, 3.0)], 5.0, (.15, .14, 1), 44, 1.5), env=penv(), ov=[tag('WHAT THEY REALLY WANTED', 300, size=60)], cap_y=1600)
def s_tell(t, d, G):
    sg = t / d
    items = sq(t) + character(M(T(SX, SY, SZ + .6)), JUNO, P_(mouth='open', talk=1, eyes='happy', rarm=(1.8, .4)), t) + crowd(t, 'shock' if sg < .5 else 'smile', shadows=False, z0=3.0, n=(6,))
    return dict(items=items, cam=fcm([(SX - 2.5, SY, SZ + .6), (SX + 2.5, SY, SZ + .6), (-6, 0, 3), (6, 0, 3)], 5.0, (0, .5, 1), 42, 1.0), env=genv(), ov=[tag('THE PARK. GO.', 300, size=96)], cap_y=1600)
CAST = [MAYOR, HALE, DAD0, NANC, folk(40), folk(41), folk(42), folk(43)]
def s_play(t, d, G):
    sg = t / d; hit = d * .62; h = 0 <= t - hit < .7
    items = spark(t) + fight(t, 8, cast=lambda i: CAST[i], shadows=False, z0=1.0)
    if h: items += [ball(M(T(3.4 + .3 * random.Random(i).uniform(-1, 1), 4.4 + .3 * random.Random(i + 9).uniform(-1, 1), 1.5), S(.25)), WHITE, .3) for i in range(8)]
    return dict(items=items, cam=fcm([(-5, 0, 1.5), (5, 0, 1.5), (-3.4, 0, -4)], 5.0, (0, .25, 1), 42, 1.05), env=penv(),
                ov=[tag('EVEN THE MAYOR', 300, size=96)] + ([st('EVEN MR HALE', t, d * .4, size=96, y=440, bg=GREEN)] if sg > .4 else []) + ([st('SPLAT', t, hit, size=120, y=580, bg=RED)] if t >= hit else []), cap_y=1600, shake=.1 if h else 0)
def s_back(t, d, G):
    sg = t / d; o = spark(t)
    for i, (x, z) in enumerate(((-4, 1.0), (-1.4, 2.0), (1.4, 1.6), (4, .6), (-2.6, -1.6), (2.6, -1.8))):
        s = CAST[i]; t0 = d * (.15 + .1 * i); p = P_(mouth='grin', eyes='happy', larm=(1.4, .3), rarm=(1.4, .3))
        o += character(M(T(x, 0, z), Ry(-.08 * x)), s, p, t)
        if t >= t0: o += flat(x, z, s, p, t, 2.4, k=min(1, pop(t, t0)))
    return dict(items=o, cam=fcm([(-5, 0, 1), (5, 0, .6), (0, 0, -1.8)], 5.4, (0, .35, 1), 42, 1.05), env=penv(),
                ov=[tag('ONE BY ONE', 300, size=100)] + ([st('AND STICK', t, d * .7, size=110, y=440, bg=INK)] if sg > .7 else []), cap_y=1600)
def s_still(t, d, G):
    sg = t / d; th = (t % 1.2) < .4
    p = P_(mouth='grin', eyes='happy', rarm=(2.4 if th else 1.0, .3))
    items = spark(t) + character(M(T(0, 0, 1.6), Ry(-.2)), JUNO, p, t) + flat(0, 1.6, JUNO, p, t, 1.0) + sball((.6, 4.0 if th else 3.0, 2.0))
    return dict(items=items, cam=fcm([(-2, 0, 1.6), (2, 0, .2)], 4.6, (0, .32, 1), 40, 1.3), env=penv(), ov=[tag('MY SHADOW?', 300, size=110)], cap_y=1600)
def s_already(t, d, G):
    sg = t / d
    items = spark(t) + fight(t, 6, cast=lambda i: CAST[i], shadows=False, z0=-1.0) + character(M(T(0, 0, 3.0)), JUNO, P_(mouth='smile', eyes='happy', hyaw=-.2), t) + flat(0, 3.0, JUNO, P_(), t, 1.0)
    return dict(items=items, cam=fcm([(-2, 0, 3.0), (2, 0, 3.0)], 4.8, (0, .14, 1), 40, 1.4), env=penv(), ov=[st('ALREADY AT THE PARK', t, d * .3, size=80, y=300, bg=BLUE)] if sg > .3 else [], cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    p = P_(mouth='flat', eyes='open')
    items = street(t, n=6) + character(M(T(-1.0, 0, 1.6), Ry(.2)), JUNO, p, t) + shade(M(T(1.8, 0, .6), Ry(-.3)), JUNO, P_(mouth='grin', eyes='happy', rarm=(2.6, .3), larm=(1.0, .3), jump=.25 * abs(math.sin(t * 6))), t)
    return dict(items=items, cam=fcm([(-2.0, 0, 1.6), (2.8, 0, .6)], 4.6, (0, .12, 1), 40, 1.3), env=denv(),
                ov=[st('WHAT WOULD YOUR', t, .1, size=86, y=300, bg=INK), st('SHADOW DO?', t, d * .3, size=110, y=440, bg=PURP)], cap_y=1600)

def bin_(x, z): return [cyl(M(T(x, 1.4, z), S(1.6, 2.8, 1.6)), hexc('3a6a3a'), .05), cyl(M(T(x, 2.9, z), S(1.8, .25, 1.8)), hexc('2a4a2a'), .05)]
def s_bin(t, d, G):
    sg = t / d; bow = sg > .3
    items = street(t, n=8) + bin_(1.6, .8) + character(M(T(-1.2, 0, 1.0), Ry(1.1)), MAYOR, P_(mouth='open', talk=1, eyes='closed' if bow else 'open', lean=.5 if bow else 0, hpitch=.3 if bow else 0, rarm=(.6, .3)), t)
    return dict(items=items, cam=fcm([(-2.2, 0, 1.0), (2.6, 0, .8)], 5.4, (0, .12, 1), 40, 1.25), env=genv(), ov=[tag('THE MAYOR', 300, size=100)] + ([st('SORRY, MADAM', t, d * .3, size=90, y=440, bg=NAVY)] if bow else []), cap_y=1600)
def s_dadwin(t, d, G):
    sg = t / d; th = (t % .8) < .3
    items = spark(t) + shade(M(T(-1.2, 0, 1.4), Ry(.5)), DAD0, P_(mouth='grin', eyes='happy', rarm=(2.6 if th else .6, .3), larm=(2.2, .4), jump=.3 * abs(math.sin(t * 6))), t)
    items += sball((-.6 + 3 * ((t * 1.25) % 1), 4.5, 1.4)) + [ball(M(T(2.8, 0, -.6 + .9 * i), S(.9, .5, .9)), hexc('f6f8ff'), .1) for i in range(3)]
    return dict(items=items, cam=fcm([(-2.6, 0, 1.4), (3.2, 0, .4)], 5.6, (0, .12, 1), 40, 1.25), env=penv(), ov=[tag("DAD'S SHADOW", 300, size=96)] + ([st('WINNING', t, d * .35, size=130, y=440, bg=GOLD)] if sg > .35 else []), cap_y=1600)
def s_laugh(t, d, G):
    sg = t / d; b = sg > .45
    items = sq(t) + character(M(T(SX, SY, SZ + .6)), JUNO, P_(mouth='flat', eyes='open'), t) + crowd(t, 'flat' if not b else 'shock', shadows=False, pose=dict(hyaw=.9) if b else dict(larm=(.5, .6), rarm=(.5, .6)), z0=3.0, n=(6,))
    return dict(items=items, cam=fcm([(SX - 2.5, SY, SZ + .6), (SX + 2.5, SY, SZ + .6), (-6, 0, 3), (6, 0, 3)], 5.0, (0, .5, 1), 42, 1.0), env=genv(),
                ov=[st('NOBODY BELIEVES ME', t, .05, size=76, y=300, bg=INK)] + ([st('HA HA HA', t, d * .45, size=120, y=440, bg=BLUE)] if b else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, your shadow does what you [drama] really want to do.", fn=s_hook, music=.9, pad=0.40, sfx=P((.02, 'boom', .4), (.45, 'whoosh', .4))),
    dict(say="[n] Dad does the washing up. [flat] His shadow? Asleep on the sofa.", fn=s_dad, music=1.0, pad=0.35, sfx=P((.42, 'pop', .5),)),
    dict(say="[n] Nan goes to church. [flat] Her shadow goes to bingo. [flat] It just shouted house.", fn=s_nan, music=1.0, pad=0.35, sfx=P((.45, 'whoosh', .4), (.66, 'cheer', .35))),
    dict(say="[n] Mr Hale's shadow goes home at nine o'clock. [flat] Every morning.", fn=s_hale, music=1.0, pad=0.35, sfx=P((.05, 'ding', .35), (.3, 'door', .4))),
    dict(say="[n] Me? I'm Juno. I'm ten. [flat] My shadow copies me. Exactly.", fn=s_me, music=.85, pad=0.40, sfx=P((.55, 'ding', .35),)),
    dict(say="[flat] The whole town thinks that's boring.", fn=s_boring, music=.8, pad=0.35, sfx=P((.4, 'sad_trombone', .25),)),
    dict(say="[n] But one day, the mayor gives his big speech in the square.", fn=s_speech, music=.9, pad=0.30, sfx=P((.05, 'cheer', .25),)),
    dict(say="[n] The sun comes out. [flat] His shadow yawns. And walks off.", fn=s_yawn, music=.7, pad=0.40, sfx=P((.45, 'whoosh', .4),)),
    dict(say="[drama] Then every shadow in the crowd gets up. And leaves.", fn=s_leave, music=.6, pad=0.40, sfx=P((.1, 'riser', .35), (.6, 'whoosh', .4))),
    dict(say="[n] By sunset, there are no shadows anywhere. [flat] Everything goes flat and grey.", fn=s_grey, music=.4, pad=0.40, sfx=P((.4, 'power_down', .35),)),
    dict(say="[flat] Dad walks into a lamp post. Twice.", fn=s_lamp, music=.6, pad=0.40, sfx=lambda d, v: [(d * .3, 'thud', .6), (d * .7, 'thud', .6)]),
    dict(say="[flat] The mayor said sorry to a bin.", fn=s_bin, music=.6, pad=0.35, sfx=P((.3, 'ding', .3),)),
    dict(say="[n] Then I see footprints in the snow. [whisper] Little black ones.", fn=s_prints, music=.5, pad=0.35, sfx=P((.6, 'riser', .3),)),
    dict(say="[n] I follow them to the park.", fn=s_follow, music=.6, pad=0.30, sfx=P((.1, 'whoosh', .3),)),
    dict(say="[n] Every shadow in town [hype] is having a massive snowball fight.", fn=s_fight, music=1.1, pad=0.40, sfx=P((.35, 'boom', .45), (.5, 'cheer', .4))),
    dict(say="[flat] Dad's shadow is winning. [n] He's never won anything.", fn=s_dadwin, music=1.0, pad=0.35, sfx=P((.35, 'cheer', .35),)),
    dict(say="[n] Because that's what everyone really wanted to do.", fn=s_why, music=.9, pad=0.35, sfx=P((.5, 'ding', .3),)),
    dict(say="[n] So I run back and tell the whole town.", fn=s_tell, music=.9, pad=0.30, sfx=P((.05, 'whoosh', .4),)),
    dict(say="[flat] Nobody believes me. [n] Then they hear the laughing.", fn=s_laugh, music=.7, pad=0.35, sfx=P((.45, 'cheer', .4),)),
    dict(say="[n] The grown-ups go to the park. [up] Even the mayor. [flat] Even Mr Hale.", fn=s_play, music=1.1, pad=0.40, sfx=P((.1, 'cheer', .35), (.62, 'thud', .6))),
    dict(say="[n] And one by one, the shadows come back. [punch] And stick.", fn=s_back, music=1.0, pad=0.35, sfx=lambda d, v: [(d * (.15 + .1 * i), 'pop', .45) for i in range(6)]),
    dict(say="[n] My shadow? [flat] Still copies me.", fn=s_still, music=.9, pad=0.30, sfx=P((.3, 'whoosh', .3),)),
    dict(say="[flat] I was already at the park.", fn=s_already, music=1.0, pad=0.40, sfx=P((.3, 'ding', .4),)),
    dict(say="[q] What would your shadow do?", fn=s_end, music=1.0, pad=1.0, sfx=P((.02, 'pop', .5),)),
]
