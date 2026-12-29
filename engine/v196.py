"""Short 196 — 'In this town, every time you say happy new year, you get one year younger.' Nan said it to everyone at last year's party and went home in a pram;
Mr Hale said it to the whole school assembly, he's in Year Two now (tiny chair, still does the register); Dad only says it once a year, very carefully, into a pillow.
Finn (9) is the only one in town who wants to be older: Grandad always says 'when you're older, we'll watch the fireworks from the shed roof'. Grandad is ninety-nine and
has never said it, not once (tape over his mouth). But on New Year's Eve Grandad starts saying it, to everyone, even the dog: 99, 80, 70, 40 (Mum tries to cover his
mouth), 20 (he says it to Nan in her pram, she says it back out of habit, now she's in a smaller pram). At midnight Grandad is nine, the same as Finn: 'I just wanted to
play with you, before I got too old.' They watch the fireworks from the shed roof, both nine. 'Next year I'm saying it too. Just once.' Comment hook: who would you say it
to? ~80s story. Reusable: age_ov(cam, point, n) big age badge over a head, aged(style, age) (grey -> brown hair, kid scale under 16), pram_with(m, style, t) (pram with any
character sat in it), tiny_chair, fshed(x, z) flat-roof garden shed you can sit on (ROOF), garden_n night garden, party(t, ...) NYE party guests with age badges."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, bedroom
from v17 import HALE, classroom, class_env, kid_style
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, to_screen
from v85 import nightenv
from v94 import house
from v106 import jx
from v123 import dg, SPOT
from v135 import lists
from v169 import burst
from v180 import clock_img
from v192 import phat, night_env, street_fw
from v3 import lounge
from v149 import tv

OUTFILE = 'Short 196 - Happy New Year Younger.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1960; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm nine.": "I'm 9.", 'ninety nine.': '99.', 'Ninety nine.': '99.', 'Eighty.': '80.', 'Seventy.': '70.', 'Forty.': '40.', 'Twenty.': '20.',
           'nine.': '9.', 'Nine.': '9.', 'Two': '2'}
HIGHLIGHT = ['younger.', 'happy', 'new', 'year', 'pram.', 'two', '2', 'register.', 'pillow.', 'finn.', '9.', 'older.', 'grandad', '99.', 'once.', 'shed', 'roof.',
             'everyone.', 'dog.', '80.', '70.', '40.', '20.', 'mouth.', 'habit.', 'smaller', 'midnight.', 'play', 'old.', 'fireworks', 'together.']

RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); NAVY = (30, 40, 90); PINK = (208, 106, 154)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def SAY(t, **k): return P_(mouth='open', eyes='happy', talk=.7, rarm=(1.1 + .2 * math.sin(t * 8), .6), **k)

# ---------- styles ----------
FINN = dict(skin=SKIN, shirt=hexc('2e8b57'), sleeve=hexc('2e8b57'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), shoes=hexc('d42a2a'), hair=(hexc('c8642a'), 'spiky'),
            scale=.8, seed=1961)
GD = dict(GRANDAD, shirt=hexc('9a8a6a'), sleeve=hexc('9a8a6a'))           # cardigan Grandad
def aged(age, hat=None):
    """Grandad at any age: grey hair turns brown under ~60, kid-sized under 16 (keeps glasses + cardigan)"""
    k = clamp((age - 35) / 45.0, 0, 1)
    s = dict(GD, hair=(lerpv(hexc('5a3a1e'), hexc('e0e0e0'), k), 'flat'), scale=1.0 if age >= 16 else .8)
    if age < 16: s['seed'] = 1962
    if hat: s['head_extra'] = phat(hat)
    return s
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
NANH = dict(NAN, head_extra=phat(hexc('d06a9a')))
MUMH = dict(MUM, head_extra=phat(hexc('2e8b3a')))
DADH = dict(DAD, head_extra=phat(hexc('d42a2a')))
FINNH = dict(FINN, head_extra=phat(hexc('3a6ee0')))
HALEK = dict(HALE, scale=.62)
GUESTS = [dict(folk(70 + i), head_extra=phat(hexc(c))) for i, c in enumerate(('e0a020', '3a6ee0', 'd42a2a', '2e8b3a', '9a4ad0'))]
GAGES = [41, 36, 58, 27, 63]

# ---------- overlays ----------
def age_ov(c, p, n, col=(255, 215, 60), size=70):
    """big age badge over the world point p (top of a head)"""
    x, y = to_screen(c, p)
    return (ui.label_tag(str(n), bg=(20, 20, 30), fg=col, size=size), int(min(990, max(90, x))), int(max(150, y)))
def head(x, z, s=1.0, y=0.0, extra=1.6): return (x, y + 4.8 * s + extra, z)
def cnt(sg, a, b, k0, k1): return int(round(lerp(a, b, clamp((sg - k0) / (k1 - k0)))))

# ---------- builders ----------
def nye_room(t, nan_under=False):
    """v192 party lounge without the tall table (it blocked faces)"""
    return lounge(t) + couch(0.0, 1.0, hexc('3a4a6a')) + tv(-1.0, -8.6, (0.35, 0.3, 0.8))
def pram_with(m, sty, t, pose=None, s=1.0):
    """navy pram facing +z with any (small) character sat up in it"""
    m = M(m, S(s)); n = hexc('2f4f9a')
    o = [box(M(m, T(0, 1.75, 0), S(3.0, 1.5, 2.2)), n, 0, .22), box(M(m, T(0, 2.2, 1.12), S(3.1, .3, .12)), WHITE, .05, .04)]
    for i in range(7):
        a = -1.35 + i * .45; o.append(box(M(m, T(0, 2.5, -.7), Rz(a), T(0, 1.95, 0), S(1.05, .22, 1.3)), n, 0, .06))
    for x in (-1.2, 1.2):
        for z in (-.8, .8): o += [cyl(M(m, T(x, .55, z), Rz(math.pi / 2), S(1.1, .2, 1.1)), BLACK), cyl(M(m, T(x * 1.09, .55, z), Rz(math.pi / 2), S(.6, .08, .6)), hexc('d0d6e0'), .1)]
    o += [box(M(m, T(0, 3.0, -1.4), Rx(-.5), S(.12, 1.8, .12)), hexc('c0c0c8'), .1), box(M(m, T(0, 3.8, -1.85), S(2.4, .14, .14)), hexc('c0c0c8'), .1)]
    o += character(M(m, T(0, 1.9, .1)), sty, dict(SIT, mouth='open', eyes='happy', larm=(1.2, .3), rarm=(1.2, .3), **(pose or {})), t)
    return o
def tiny_chair(x, z, col='e0a030'):
    c = hexc(col); return [box(M(T(x, .9, z), S(1.5, .16, 1.4)), c, 0, .03), box(M(T(x, 1.75, z - .65), S(1.5, 1.5, .14)), c, 0, .03)] + \
        [box(M(T(x + a * .62, .45, z + b * .56), S(.12, .9, .12)), hexc('6a6a72')) for a in (-1, 1) for b in (-1, 1)]
def tiny_desk(x, z): return [box(M(T(x, 1.8, z), S(2.4, .16, 1.4)), hexc('c8a070'), 0, .03)] + [box(M(T(x + a * 1.05, .9, z + b * .55), S(.12, 1.8, .12)), hexc('6a6a72')) for a in (-1, 1) for b in (-1, 1)]
ROOF = 4.6
def fshed(x, z, lit=True):
    """flat-roof blue garden shed (roof top at y = ROOF), door + window on the +z front"""
    b = hexc('2f6fd0')
    return [box(M(T(x, 2.2, z), S(6, 4.4, 4.2)), b, 0, .05), box(M(T(x, ROOF - .1, z), S(6.6, .25, 4.8)), hexc('4a3a2e'), 0, .03),
            box(M(T(x - 1.4, 1.5, z + 2.12), S(1.5, 3.0, .06)), hexc('1a3a7a')), box(M(T(x + 1.5, 2.8, z + 2.12), S(1.4, 1.0, .06)), (1, .85, .5) if lit else (.4, .5, .6), .9 if lit else 0, 0),
            box(M(T(x + 2.7, 2.3, z + 2.6), Rz(-.15), S(.18, 4.8, .18)), hexc('c89a50'))] + [box(M(T(x + 2.55 - .12 * k, .6 + k * .9, z + 2.6), S(.8, .12, .14)), hexc('c89a50')) for k in range(5)]
def garden_n(t, shed=True):
    o = ground(hexc('dfe6f0')) + house(-7.0, -11.0, w=11, h=6.4, col='a3866a', lit=True) + house(8.0, -13.0, w=9, h=6.0, col='6b7a8f', lit=True)
    o += [box(M(T(0, .9, -6.5), S(40, 1.8, .2)), hexc('8a6a4a'))] + stars(220, 200, t=t) + snow(t, (0, 0, 0), 10, 16)
    if shed: o += fshed(1.0, -3.0)
    return o
def genv(extra=()):
    e = nightenv(); return env(e, lights=list(e['lights']) + [((1.0, 3.0, 2.0), (1.0, .85, .55), 12)] + list(extra), sun_col=(.62, .62, .8), amb_sky=(.52, .52, .66))
def sky_fw(t, pts, d, rep=1.7):
    o, L = [], []
    for i, (bx, by, bz, t0) in enumerate(pts):
        for r0 in (0, rep, 2 * rep):
            k = (t - (t0 + r0)) / 1.4
            a, b = burst((bx, by, bz), k, ((1, .3, .3), (.3, 1, .4), (1, .85, .2), (.4, .6, 1), (1, .4, 1))[i % 5], 4.5, 18); o += a; L += b
    return o, L

def party(t, ages=None, says=-1, ys=(3.4, 4.6), xs=(-4.2, -2.1, 0.0, 2.1, 4.2), skip=()):
    """five party guests in hats in front of the couch; returns items, list of (head point, age)"""
    o, heads = [], []
    for i, x in enumerate(xs):
        if i in skip: continue
        z = ys[i % 2]; sty = GUESTS[i]; a = (ages or GAGES)[i]
        p = SAY(t + i) if i == says else P_(mouth='smile', eyes='happy', larm=(.5, .2), rarm=(.5, .2))
        o += character(M(T(x, 0, z), Ry(-.06 * x)), sty, p, t)
        heads.append((head(x, z, sty.get('scale', 1), extra=2.3), a))
    return o, heads
def pcam(pts, up=.18, fov=44, m=1.15, h=6.4, lift=0.0, side=0.0): return frame_cam(pts, (side, up, 1), fov=fov, margin=m, height=h, lift=lift)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; ages = list(GAGES); ages[2] = 58 if sg < .55 else 57
    items, hs = party(t, ages, says=2)
    items = nye_room(t, nan_under=False) + items
    c = pcam([(-4.2, 0, 3.4), (4.2, 0, 3.4)], up=.12, fov=lerp(44, 41, ease(sg)), m=1.0, h=6.6)
    ov = [age_ov(c, p, a, col=(120, 255, 120) if (a == 57) else (255, 215, 60)) for p, a in hs]
    ov += [st('SAY IT = 1 YEAR YOUNGER', t, d * .5, size=74, y=300, bg=PURP)] if sg > .5 else [tag('IN THIS TOWN...', 300, size=90, dark=True)]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640, flash=.35 if abs(sg - .55) < .03 else 0)
def s_nan(t, d, G):
    sg = t / d; b = sg > .52
    if not b:
        items, hs = party(t, skip=(2,), xs=(-4.4, -2.4, 0.0, 2.6, 4.6), ys=(2.4, 2.0))
        nx, nz = 0.2, 4.6
        items = nye_room(t, nan_under=False) + items + character(M(T(nx, 0, nz)), NANH, SAY(t), t)
        c = pcam([(nx - 2.2, 0, nz), (nx + 2.2, 0, nz)], fov=42, m=1.25, h=5.6)
        n = cnt(sg, 72, 30, .1, .52)
        ov = [age_ov(c, head(nx, nz, .92, extra=2.2), n, col=(120, 255, 120)), tag('NAN, LAST YEAR', 300, size=90)]
        return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)
    items = street_fw(t, -3.0)[0] + pram_with(M(T(0, 0, 2.0)), dict(NAN, scale=.5), t)
    c = cam((0, 4.4, 14.0), (0, 3.2, 2.0), 40)
    ov = [age_ov(c, (0, 5.3, 2.2), 1, col=(120, 255, 120)), st('HOME IN A PRAM', t, d * .52, size=96, y=320, bg=PINK)]
    return dict(items=items, cam=c, env=env(NIGHT, lights=[((0, 8, 6), (1.0, .85, .6), 24)], shadow_center=(0, 2, 1), shadow_size=24), ov=ov, cap_y=1640)
def s_hale(t, d, G):
    sg = t / d; b = sg > .45
    items = classroom(t) + hale_class(t, talk=b)
    c = pcam([(-2.8, 0, 7.0), (2.8, 0, 7.0)], up=.14, fov=40, m=1.0, h=3.6)
    ov = [age_ov(c, (0, 4.6, 7.0), 7), tag('MR HALE', 300, size=110) if not b else st('YEAR 2. STILL DOES THE REGISTER', t, d * .45, size=58, y=300, bg=BLUE)]
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640)
def hale_class(t, talk=False, kids_=((-2.6, 3), (2.6, 4)), extra=(), z0=4.0):
    """tiny Mr Hale on a tiny chair holding the register, kids on tiny chairs either side, all facing +z"""
    o = tiny_chair(0, z0 + 2.9, '3a8fb0') + character(M(T(0, 0, z0 + 3.0)), HALEK, dict(SIT, jump=-.55, mouth='open' if talk else 'flat', eyes='open', talk=.5 if talk else 0, rprop=lists, rarm=(1.3, .25)), t)
    for x, i in kids_:
        o += tiny_chair(x, z0 + 3.1) + character(M(T(x, 0, z0 + 3.2), Ry(-.1 * x)), kid_style(i), dict(SIT, jump=-.55, mouth='smile', eyes='happy'), t)
    for x, sty, p in extra:
        o += tiny_chair(x, z0 + 3.1) + character(M(T(x, 0, z0 + 3.2), Ry(-.1 * x)), sty, dict(SIT, jump=-.55, **p), t)
    return o
def pillow(m): return [box(M(m, S(2.6, 1.0, .9)), hexc('f6f2ff'), 0, .3)]
def s_dad(t, d, G):
    sg = t / d; up = ease(clamp((sg - .45) / .15))
    items = bedroom(t) + character(M(T(-5.0, 2.0, -2.4)), DAD, dict(SIT, jump=-.7, mouth='flat', eyes='open' if up < .5 else 'closed', larm=(1.2 + .4 * up, .35), rarm=(1.2 + .4 * up, .35)), t)
    items += pillow(M(T(-5.0, lerp(4.4, 5.05, up), -2.4 + lerp(1.4, 1.2, up)), S(1.0, lerp(1.0, .55, up), 1.0)))
    c = cam((-3.8, 5.2, 9.0), (-5.0, 4.6, -2.4), 40)
    ov = [age_ov(c, (-5.0, 9.0, -2.4), 44), tag('DAD: ONCE A YEAR', 300, size=90)] + ([st('INTO A PILLOW', t, d * .55, size=96, y=440, bg=GREEN)] if sg > .55 else [])
    return dict(items=items, cam=c, env=genv(), ov=ov, cap_y=1640)
def s_me(t, d, G):
    sg = t / d; b = sg > .5
    items = garden_n(t) + character(M(T(0, 0, 3.4), Ry(-.1)), FINN, P_(mouth='smile' if not b else 'flat', eyes='happy' if not b else 'open', rarm=(2.6, .4) if b else (.1, .05)), t)
    c = pcam([(-1.6, 0, 3.4), (1.6, 0, 3.4)], up=.1, fov=40, m=1.1, h=4.4)
    ov = [age_ov(c, head(0, 3.4, .8, extra=1.2), 9, size=90), tag('FINN', 300, size=110) if not b else st('WANTS TO BE OLDER', t, d * .5, size=86, y=300, bg=RED)]
    return dict(items=items, cam=c, env=genv(), ov=ov, cap_y=1640)
def s_gd(t, d, G):
    sg = t / d; b = sg > .45
    items = nye_room(t, nan_under=False) + character(M(T(0, 0, 1.6)), jx(GD), dict(SIT, jump=-.15, mouth='flat', eyes='open', larm=(.5, .1), rarm=(.5, .1)), t)
    c = pcam([(-2.0, 0, 1.6), (2.0, 0, 1.6)], up=.15, fov=40, m=1.3, h=4.8)
    ov = [age_ov(c, (0, 5.4, 1.6), 99, size=90), tag('GRANDAD', 300, size=110)] + ([st('NEVER SAID IT. NOT ONCE.', t, d * .45, size=70, y=440, bg=NAVY)] if b else [])
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)
def s_promise(t, d, G):
    sg = t / d; b = sg > .5
    items = garden_n(t) + character(M(T(-1.5, 0, 3.6), Ry(.35)), GD, P_(mouth='open', talk=.5, eyes='happy', larm=(2.4, .4) if b else (.3, .1), hyaw=-.2), t)
    items += character(M(T(1.5, 0, 3.8), Ry(-.35)), FINN, P_(mouth='smile', eyes='happy', hpitch=-.3 if b else 0, hyaw=.4 if not b else 0), t)
    c = cam((0, 4.6, 22.0), (0, 4.6, 1.0), 40)
    ov = [tag('"WHEN YOU\'RE OLDER..."', 300, size=80)] + ([st('THE SHED ROOF', t, d * .5, size=96, y=440, bg=BLUE)] if b else [])
    return dict(items=items, cam=c, env=genv(), ov=ov, cap_y=1640)
def s_oneday(t, d, G):
    sg = t / d; b = sg > .5
    items, hs = party(t, skip=(2,))
    gp = SAY(t) if b else P_(mouth='flat', eyes='open')
    items = nye_room(t, nan_under=False) + items + character(M(T(0, 0, 4.2)), jx(aged(99, hexc('e0a020')), on=not b), dict(gp, mouth='open') if b else gp, t)
    c = pcam([(-2.6, 0, 4.2), (2.6, 0, 4.2)], fov=42, m=1.2, h=5.4)
    ov = [age_ov(c, head(0, 4.2), 99), (clock_img('NYE 21:00'), 540, 300, 1.0, pop(t, .05))] + ([st('HAPPY NEW YEAR!', t, d * .5, size=100, y=470, bg=RED)] if b else [])
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640, shake=.06 if b and sg < .6 else 0, flash=.3 if abs(sg - .5) < .03 else 0)
def s_spree(t, d, G):
    sg = t / d; dog = sg > .6
    a = cnt(sg, 99, 80, .05, .9)
    if not dog:
        gx = lerp(-1.0, 1.0, sg / .6)
        items = nye_room(t, nan_under=False) + character(M(T(gx, 0, 4.2), Ry(-.3)), aged(a, hexc('e0a020')), SAY(t), t)
        items += character(M(T(3.2, 0, 3.2), Ry(-.5)), GUESTS[1], P_(mouth='shock', eyes='wide'), t) + character(M(T(-3.6, 0, 3.0), Ry(.4)), GUESTS[3], P_(mouth='shock', eyes='wide'), t)
        c = pcam([(-3.6, 0, 3.6), (3.6, 0, 3.6)], fov=42, m=1.1, h=5.6)
        ov = [age_ov(c, head(gx, 4.2), a)] + [st('HAPPY NEW YEAR!', t, d * k, size=66, y=300 + 110 * i, bg=(RED, GREEN, BLUE)[i], rot=(-4, 3, -2)[i]) for i, k in enumerate((.02, .2, .4)) if sg > k]
        return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)
    items = nye_room(t, nan_under=False) + character(M(T(-1.6, 0, 3.6), Ry(.5)), aged(a, hexc('e0a020')), dict(SAY(t), lean=.3), t)
    items += dg(M(T(1.6, 0, 3.6), Ry(-.5)), t, **SPOT, sit=True, s=1.45, eyes='wide')[0]
    c = pcam([(-3.0, 0, 3.6), (2.8, 0, 3.6)], fov=40, m=1.2, h=5.2)
    ov = [age_ov(c, head(-1.6, 3.6), a), st('EVEN THE DOG', t, d * .6, size=96, y=320, bg=GOLD)]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640)
def s_mum(t, d, G):
    sg = t / d; a = 70 if sg < .3 else 40; b = sg > .45
    items = nye_room(t, nan_under=False) + character(M(T(.9, 0, 4.0), Ry(-.25)), aged(a, hexc('e0a020')), SAY(t) if not b else P_(mouth='open', eyes='happy', talk=.6), t)
    reach = ease(clamp((sg - .45) / .2))
    items += character(M(T(-1.5, 0, 4.0), Ry(.9)), MUMH, P_(mouth='shock', eyes='wide', larm=(.4 + 1.3 * reach, -.1), rarm=(.4 + 1.2 * reach, .2), lean=.15 * reach), t)
    c = pcam([(-2.8, 0, 4.0), (2.4, 0, 4.0)], fov=42, m=1.2, h=5.4)
    ov = [age_ov(c, head(.9, 4.0), a, col=(120, 255, 120)), st('MUM: NO!', t, d * .45, size=110, y=320, bg=PURP)] if b else [age_ov(c, head(.9, 4.0), a, col=(120, 255, 120))]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640, flash=.4 if abs(sg - .3) < .03 else 0)
def s_nan2(t, d, G):
    sg = t / d; b = sg > .62
    s = .52 if not b else .4
    nan = dict(NAN, scale=s, head_extra=phat(hexc('d06a9a')))
    items = nye_room(t, nan_under=False) + character(M(T(-2.0, 0, 3.4), Ry(.6)), aged(20, hexc('e0a020')), P_(mouth='open', talk=.6, eyes='happy', larm=(.6, .3)), t)
    items += pram_with(M(T(1.4, 0, 5.6), Ry(-.35)), nan, t, pose=dict(talk=.6 if .35 < sg < .62 else 0), s=1.0 if not b else .78)
    c = pcam([(-3.2, 0, 3.4), (2.6, 0, 5.6)], up=.12, fov=40, m=1.0, h=5.2)
    ov = ([] if b else [age_ov(c, head(-2.0, 3.4, extra=2.3), 20, col=(120, 255, 120))]) + [age_ov(c, (1.4, 5.6 if not b else 4.5, 5.6), 1 if not b else 0, col=(120, 255, 120))]
    ov += [st('OUT OF HABIT', t, d * .35, size=96, y=320, bg=PINK)] if .35 < sg <= .62 else ([st('SMALLER PRAM', t, d * .62, size=100, y=320, bg=PINK)] if b else [])
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640, flash=.35 if abs(sg - .62) < .03 else 0)
def s_midnight(t, d, G):
    sg = t / d; b = sg > .4
    items, L = street_fw(t, 0.3)
    gs = aged(9 if b else 20, hexc('e0a020'))
    items += character(M(T(-1.4, 0, 2.6), Ry(.2)), gs, P_(mouth='grin' if b else 'open', eyes='happy'), t) + character(M(T(1.4, 0, 2.6), Ry(-.2)), FINNH, P_(mouth='shock' if b else 'smile', eyes='wide' if b else 'happy'), t)
    c = pcam([(-2.4, 0, 2.6), (2.4, 0, 2.6)], up=.1, fov=40, m=1.05, h=4.6 if b else 5.8, lift=.6)
    ov = [age_ov(c, head(-1.4, 2.6, .8 if b else 1.0, extra=1.2), 9 if b else 20, col=(120, 255, 120)), age_ov(c, head(1.4, 2.6, .8, extra=1.2), 9)]
    ov += [st('MIDNIGHT', t, .05, size=100, y=300, bg=NAVY)] + ([st('THE SAME AS ME', t, d * .55, size=86, y=430, bg=RED)] if sg > .55 else [])
    e = env(NIGHT, lights=[((0, 8, 6), (1.0, .85, .6), 24)] + L[:6], shadow_center=(0, 2, 1), shadow_size=24)
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1640, flash=.6 if abs(sg - .4) < .04 else 0)
def s_why(t, d, G):
    sg = t / d; b = sg > .3
    items, L = street_fw(t, -2.0)
    items += character(M(T(-1.2, 0, 2.6), Ry(.45)), aged(9), P_(mouth='open' if b else 'smile', talk=.5 if b else 0, eyes='happy' if sg > .7 else 'open', hpitch=.1), t)
    items += character(M(T(1.2, 0, 2.6), Ry(-.45)), FINN, P_(mouth='flat' if b else 'open', eyes='open', hpitch=.1), t)
    c = pcam([(-2.0, 0, 2.6), (2.0, 0, 2.6)], up=.06, fov=38, m=1.0, h=4.2, lift=.6)
    ov = [tag('"I JUST WANTED', 280, size=70), tag('TO PLAY WITH YOU"', 370, size=70)] + ([st('BEFORE I GOT TOO OLD', t, d * .62, size=78, y=490, bg=PURP)] if sg > .62 else [])
    e = env(NIGHT, lights=[((0, 8, 6), (1.0, .85, .6), 24)] + L[:4], shadow_center=(0, 2, 1), shadow_size=24)
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1640, vig=.25)
def roof_kids(t, gmood='happy', fmood='happy', look=0.0):
    o = character(M(T(-.2, ROOF - .45, -1.0), Ry(.1)), aged(9), dict(SIT, mouth='smile', eyes=gmood, hpitch=-.25 + look, larm=(.3, .1), rarm=(.6, -.3)), t)
    return o + character(M(T(2.2, ROOF - .45, -1.0), Ry(-.1)), FINN, dict(SIT, mouth='smile', eyes=fmood, hpitch=-.25 + look, rarm=(.3, .1), larm=(.6, -.3)), t)
def s_roof(t, d, G):
    sg = t / d
    fi, L = sky_fw(t, ((-6, 13, -14, .1), (6, 15, -16, .5), (0, 17, -18, .9), (-3, 12, -12, 1.3), (5, 11, -12, 1.6)), d)
    items = garden_n(t) + roof_kids(t, look=.35 * (sg > .5)) + fi
    c = cam((1.0, 3.6, 19.0), (1.0, 6.2, -2), 44)
    ov = [st('THE SHED ROOF', t, .05, size=96, y=300, bg=BLUE)] + ([st('BOTH 9', t, d * .55, size=110, y=430, bg=GOLD)] if sg > .55 else [])
    return dict(items=items, cam=c, env=genv(L[:5]), ov=ov, cap_y=1660)
def s_end(t, d, G):
    sg = t / d; b = sg > .45
    fi, L = sky_fw(t, ((-5, 13, -14, .2), (5, 15, -16, .7), (0, 16, -18, 1.1)), d)
    items = garden_n(t) + roof_kids(t, gmood='happy', fmood='open') + fi
    c = cam((1.0, 5.0, 11.0), (1.0, 6.6, -1), 42)
    ov = [tag('NEXT YEAR...', 300, size=100)] + ([st("I'M SAYING IT. ONCE.", t, d * .45, size=80, y=440, bg=RED)] if b else [])
    return dict(items=items, cam=c, env=genv(L[:4]), ov=ov, cap_y=1660)
def s_q(t, d, G):
    sg = t / d
    fi, L = sky_fw(t, ((-5, 13, -14, .0), (5, 14, -16, .4), (1, 16, -18, .8)), d)
    items = garden_n(t) + roof_kids(t, look=.3) + fi
    c = cam((1.0, 4.2, 15.5), (1.0, 6.6, -2), 44)
    ov = [st('WHO WOULD YOU SAY IT TO?', t, .05, size=70, y=320, bg=NAVY)]
    return dict(items=items, cam=c, env=genv(L[:4]), ov=ov, cap_y=1660)

def s_bed(t, d, G):
    sg = t / d; b = sg > .5
    items = nye_room(t) + character(M(T(0, 0, 1.6), Ry(.1)), FINN, dict(SIT, jump=-.15, mouth='flat' if not b else 'open', eyes='open' if not b else 'closed', hroll=.35 * ease(clamp((sg - .5) / .2)), larm=(.4, .1), rarm=(.4, .1)), t)
    c = pcam([(-1.8, 0, 1.6), (1.8, 0, 1.6)], up=.12, fov=40, m=1.15, h=4.0)
    ov = [tag('FIREWORKS = GROWN-UPS ONLY', 300, size=50)] + ([(clock_img('20:10', (230, 80, 60)), 540, 440, 1.0, pop(t, d * .5))] if b else [])
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1640, vig=.2 + .2 * b)
def s_class(t, d, G):
    sg = t / d; b = sg > .45
    items = classroom(t) + hale_class(t, talk=b, kids_=(), extra=((-2.6, aged(9), dict(mouth='grin', eyes='happy')), (2.6, FINN, dict(mouth='smile', eyes='happy', hyaw=-.3))))
    c = pcam([(-2.8, 0, 7.0), (2.8, 0, 7.0)], up=.14, fov=40, m=1.0, h=3.6)
    ov = [age_ov(c, (-2.6, 4.8, 7.2), 9, col=(120, 255, 120)), age_ov(c, (2.6, 4.8, 7.2), 9), age_ov(c, (0, 4.6, 7.0), 7)]
    ov += [tag('SAME CLASS', 300, size=110)] if not b else [st('MR HALE DOES THE REGISTER', t, d * .45, size=64, y=300, bg=BLUE)]
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, every time you say happy new year, [drama] you get one year younger.", fn=s_hook, music=.9, pad=.40, sfx=P((.02, 'boom', .45), (.55, 'pop', .4))),
    dict(say="[n] Nan said it to everyone at last year's party. [flat] She went home in a pram.", fn=s_nan, music=1.0, pad=.35, sfx=P((.52, 'pop', .4),)),
    dict(say="[n] Mr Hale said it to the whole school assembly. [flat] He's in Year Two now. He still does the register.", fn=s_hale, music=1.0, pad=.35, sfx=P((.45, 'ding', .35),)),
    dict(say="[n] Dad only says it once a year. [flat] Very carefully. Into a pillow.", fn=s_dad, music=1.0, pad=.35, sfx=P((.55, 'thud', .35),)),
    dict(say="[n] Me? I'm Finn. I'm nine. [flat] The only one in town who wants to be older.", fn=s_me, music=.85, pad=.40, sfx=P((.5, 'pop', .35),)),
    dict(say="[n] Only grown-ups stay up for the fireworks. [flat] Last year I fell asleep at ten past eight.", fn=s_bed, music=.8, pad=.35, sfx=P((.5, 'power_down', .3),)),
    dict(say="[n] My Grandad is ninety nine. [flat] He has never said it. Not once.", fn=s_gd, music=.85, pad=.35, sfx=P((.45, 'thud', .3),)),
    dict(say="[n] He always says, when you're older, [n] we'll watch the fireworks from the shed roof.", fn=s_promise, music=.9, pad=.40, sfx=P((.5, 'ding', .35),)),
    dict(say="[n] But then, on New Year's Eve, [drama] Grandad starts saying it.", fn=s_oneday, music=.5, pad=.50, sfx=P((.5, 'boom', .5),)),
    dict(say="[hype] Happy new year! Happy new year! [fast] To everyone. To the dog.", fn=s_spree, music=1.1, pad=.35, sfx=P((.02, 'pop', .35), (.2, 'pop', .35), (.4, 'pop', .35), (.6, 'ding', .4))),
    dict(say="[fast] Seventy. Forty. [flat] Mum tries to cover his mouth.", fn=s_mum, music=1.0, pad=.35, sfx=P((.3, 'whoosh', .4), (.45, 'scratch', .35))),
    dict(say="[fast] Twenty. [flat] He says it to Nan. Nan says it back. Out of habit. [flat] Now she's in a smaller pram.", fn=s_nan2, music=1.0, pad=.40, sfx=P((.62, 'pop', .45),)),
    dict(say="[n] Then it's midnight. [drama] And Grandad is nine. The same as me.", fn=s_midnight, music=.6, pad=.55, sfx=P((.05, 'boom', .45), (.4, 'boom', .5))),
    dict(say="[n] I asked him why. [sad] He said, I just wanted to play with you. Before I got too old.", fn=s_why, music=.5, pad=.60, sfx=P()),
    dict(say="[n] So we watched the fireworks from the shed roof. [flat] Together. Both nine.", fn=s_roof, music=1.15, pad=.45, sfx=P((.05, 'boom', .4), (.35, 'boom', .35), (.7, 'boom', .35))),
    dict(say="[n] Now we're in the same class. [flat] Mr Hale does the register.", fn=s_class, music=1.0, pad=.40, sfx=P((.45, 'ding', .35),)),
    dict(say="[n] Next year, I'm saying it too. [flat] Just once. To Grandad.", fn=s_end, music=1.0, pad=.45, sfx=P((.45, 'ding', .35),)),
    dict(say="[q] Who would you say it to?", fn=s_q, music=1.0, pad=.80, sfx=P((.05, 'pop', .4),)),
]
