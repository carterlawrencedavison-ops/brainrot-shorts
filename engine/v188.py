"""Short 188 — 'slow motion circle cam' trend (a chaotic moment frozen while the camera circles it in dramatic slow motion), Christmas family edition. 'Every family has a slow-motion moment.' Dad slips on the garden ice holding the last mince pies (mid-air, pies floating; he's been up there for three business days). Nan's trifle leaves the table, the dog has been waiting underneath since August. Grandad sneezes and his false teeth fly over the dinner table: YOU CHOOSE A catch them (in the gravy jug; Grandad still wants the gravy) / B let the dog have them (he smiles with Grandad's teeth, best day of his life). Then Mum walks in and sees everything: full circle around her face... 'Who wants pudding?' And it's fine. 'Because in our house...' loops into 'Every family has a slow-motion moment.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge, lounge_env
from v21 import GRANDAD
from v8 import chair
from v19 import pop
from v64 import tag, st
from v123 import dg, SPOT
from v71 import trifle
from v73 import mince_pie
from lib4 import gravy, pudding, roasties, pigs_blankets

OUTFILE = 'Short 188 - Slow Motion Family Moments.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1880; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['slow-motion', 'slow', 'motion', 'moment.', 'ice.', 'mince', 'pies.', 'business', 'days.', 'trifle', 'dog', 'august.', 'grandad', 'sneezes.',
             'choose.', 'teeth.', 'gravy', 'jug.', 'teeth', 'best', 'life.', 'mum', 'everything.', 'pudding?', 'fine.', 'house...']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD)
ME = dict(skin=SKIN, shirt=hexc('d4402a'), sleeve=hexc('d4402a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('5c3317'), 'spiky'), scale=.8, seed=1881)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); DARKC = (25, 25, 35)
SITC = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def S_(**k): d = dict(SITC, mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d

def denv(k=1.0): return lounge_env(0, warm=k)
def genv(): return env(WINTER_DAY, sun_col=(.85, .85, .9), shadow_center=(0, 2, 0), shadow_size=24)

def orb(c, r, h, a, fov=36, th=0.0):
    """camera on a circle of radius r around point c, angle a (0 = +z, in front)"""
    return orbit(c, r, h, a, fov, th)
def sweep(sg, a0, a1):
    """slow-mo orbit angle: eases in and out across the shot"""
    return lerp(a0, a1, ease(sg))
def slowmo(t, t0=0.0, rate='0.1x'):
    return (ui.label_tag('SLOW MO  ' + rate, bg=DARKC, fg=(255, 80, 80), size=50), 540, 175) if t >= t0 else None
def ovs(*a): return [o for o in a if o is not None]
def ts(t, sp=.12): return t * sp   # slowed time for idle animation

# ---------- sets ----------
TZ = -2.6   # diners' chairs on the far side of the table, facing +z
def table_set(t, trifle_on=True, teeth=False, jug=True):
    o = lounge(t) + dining_table(0, 0, 9, 5)
    for x in (-3.0, 0.0, 3.0): o.append(cyl(M(T(x, 3.22, 1.0), S(1.3, .08, 1.3)), WHITE))
    o += roasties(M(T(-1.5, 3.2, -.5), S(.6))) + pigs_blankets(M(T(1.6, 3.2, -.6), S(.8)), 6)
    if jug: o += gravy(M(T(-3.4, 3.2, .2), S(.8)))
    if trifle_on: o += trifle(M(T(2.6, 3.2, .2)), .8)
    return o
def diners(t, nan=None, gran=None, dad=None, me=None, skip=()):
    o = []
    for k, x, sty, p in (('nan', 3.0, NAN0, nan), ('gran', 0.0, GRAN, gran), ('dad', -3.0, DAD0, dad)):
        o += chair(x, TZ, 0.0)
        if k in skip: continue
        o += character(M(T(x, 0, TZ)), sty, p or S_(mouth='smile'), t)
    if 'me' not in skip:
        o += chair(-5.8, .6, math.pi / 2) + character(M(T(-5.8, 0, .6), Ry(math.pi / 2)), ME, me or S_(), t)
    return o

def garden(t):
    o = snowy_garden(t * .1)
    o += [box(M(T(0, .03, 2), S(9, .06, 5)), (.72, .86, 1.0), 0, 0), box(M(T(1, .07, 2.4), Ry(.4), S(3, .02, .2)), WHITE, .3, 0)]
    return o

# ---------- shots ----------
def dad_air(t, k):
    """Dad mid-slip: k 0..1 how far into the fall (slow)"""
    y = 1.2 + 1.0 * math.sin(math.pi * min(1, .35 + .3 * k))
    root = M(T(0, y, 2), Rx(-.9 - .25 * k))
    o = character(root, DAD0, P_(mouth='shock', eyes='wide', brows='angry', larm=(2.6, 1.1), rarm=(2.6, -.2), lleg=-1.1, rleg=-.3), t)
    # plate and pies floating above him
    px, py, pz = .9, 6.0 + .5 * k, 3.4
    o.append(cyl(M(T(px, py, pz), Rz(.3 + .2 * k), Rx(.4), S(1.6, .08, 1.6)), WHITE))
    for i in range(4):
        a = i * 1.6 + .3 * k
        o += mince_pie(M(T(px + 1.3 * math.cos(a), py + .6 + .5 * math.sin(a + 1) + .3 * k * i, pz + .6 * math.sin(a)), Rz(a + k), Rx(.6 * i + k)), 1.1)
    return o
def s_hook(t, d, G):
    sg = t / d
    items = garden(t) + dad_air(t, sg * .3)
    a = sweep(sg, -.55, -.1)
    ov = ovs(st('EVERY FAMILY HAS ONE', t, .02, size=86, y=330, bg=RED), slowmo(t))
    return dict(items=items, cam=orb((.4, 3.4, 2.4), 14.0, 2.0, a, 40, .8), env=genv(), ov=ov, cap_y=1640, vig=.35)
def s_dad(t, d, G):
    sg = t / d
    items = garden(t) + dad_air(t, .3 + sg * .4)
    a = sweep(sg, -.1, .65)
    ov = ovs(slowmo(t, 0, '0.05x'), tag('DAD. THE ICE. THE LAST MINCE PIES.', 320, size=50), st('3 BUSINESS DAYS', t, d * .55, size=110, y=470, bg=BLUE) if sg > .55 else None)
    return dict(items=items, cam=orb((.4, 3.4, 2.4), 14.0, 1.8, a, 40, .8), env=genv(), ov=ov, cap_y=1640, vig=.35)

def trifle_air(k):
    """trifle sliding off the front edge and tipping"""
    x = 2.6; z = .2 + 3.0 * min(1, k * 1.4); y = 3.2 + .9 * min(1, k * 1.4) - max(0, k - .75) * 1.5
    return trifle(M(T(x, y, z), Rx(min(1.1, max(0, k - .3) * 1.8))), .8)
def s_trifle(t, d, G):
    sg = t / d; k = .35 + .55 * sg
    items = table_set(t, trifle_on=False) + trifle_air(k)
    items += diners(t, nan=S_(mouth='shock', eyes='wide', larm=(1.8, .6), rarm=(1.8, .6)), gran=S_(mouth='open', eyes='wide'), dad=S_(mouth='open', eyes='wide'))
    items += dg(M(T(2.7, 0, 4.4), Ry(-.25)), t, **SPOT, sit=True, s=1.0, hp=-.5, happy=True, eyes='open')[0]
    a = sweep(sg, .45, -.05)
    ov = ovs(slowmo(t, 0, '0.1x'), tag("NAN'S TRIFLE", 320, size=80), st('WAITING SINCE AUGUST', t, d * .5, size=86, y=470, bg=GREEN) if sg > .5 else None)
    return dict(items=items, cam=orb((1.2, 2.6, 1.0), 15.0, 3.4, a, 40, 1.2), env=denv(), ov=ov, cap_y=1640, vig=.3)

def teeth(m, s=1.0):
    return [box(M(m, S(s), S(.9, .28, .6)), hexc('f6f2ea'), .15, .12), box(M(m, S(s), T(0, -.2, 0), S(.95, .14, .64)), hexc('e8889a'), 0, .06)]
def teeth_at(k):
    """teeth flying from Grandad's mouth over the table toward the camera"""
    x = lerp(0, -.4, k); z = lerp(TZ + 1.0, 2.2, k); y = 4.5 + 1.3 * math.sin(math.pi * min(1, k * .8))
    return teeth(M(T(x, y, z), Ry(k * 2.0), Rx(k * 2.5)), 1.0)
SNEEZE = S_(mouth='open', eyes='closed', hpitch=-.2, larm=(1.2, .5), rarm=(1.2, .5))
def s_sneeze(t, d, G):
    sg = t / d; k = .1 + .35 * sg
    items = table_set(t) + teeth_at(k) + diners(t, gran=SNEEZE, nan=S_(mouth='shock', eyes='wide'), dad=S_(mouth='shock', eyes='wide'), me=S_(mouth='shock', eyes='wide'))
    a = sweep(sg, -.55, .45)
    ov = ovs(slowmo(t, 0, '0.1x'), st("GRANDAD'S TEETH", t, d * .3, size=100, y=330, bg=RED) if sg > .3 else None)
    return dict(items=items, cam=orb((-.5, 3.0, -1.0), 12.5, 2.6, a, 38, 1.5), env=denv(), ov=ov, cap_y=1640, vig=.3)
Q = "Grandad's teeth are flying"; A_ = 'Catch them'; B_ = 'Let the dog have them'
def choice_scene(t):
    return table_set(t) + teeth_at(.5) + diners(t, gran=SNEEZE, nan=S_(mouth='shock', eyes='wide'), dad=S_(mouth='shock', eyes='wide'), me=S_(mouth='shock', eyes='wide'))
def ccam(t): return orb((-.5, 3.0, 0), 14.0, 4.6, .3 + .02 * t, 40, -.4)
def s_choice(t, d, G):
    return dict(items=choice_scene(t), cam=ccam(t), env=denv(), ov=ovs(slowmo(t, 0, '0.0x'), C.choice_ov(t, d, Q, A_, B_, t_count=9, y=1250)), cap_y=290)
def s_choice2(t, d, G):
    return dict(items=choice_scene(t + 2), cam=ccam(t + 2), env=denv(), ov=[C.choice_ov(t + 1, d, Q, A_, B_, t_count=(d - 1.3 + 1) / d, step=.4, y=1250)], cap_y=290)
def jug_hand(k):
    def f(h):
        o = gravy(M(h, T(0, -.1, .9), S(.85)))
        if k > 0: o += teeth(M(h, T(0, .75 + 2.5 * (1 - k), .9), Ry(.4 + 2 * (1 - k))), .55)
        return o
    return f
def s_A(t, d, G):
    sg = t / d; k = min(1, sg / .45)
    items = table_set(t, jug=False) + diners(t, gran=S_(mouth='smile', eyes='happy', rarm=(1.3, .1)), nan=S_(mouth='open', eyes='wide'), dad=S_(mouth='grin', eyes='happy'), skip=('me',))
    items += chair(-5.8, .6, math.pi / 2) + character(M(T(-5.4, 0, 1.4), Ry(1.0)), ME, P_(mouth='grin' if k >= 1 else 'shock', eyes='wide', brows='angry', rarm=(1.5, .1), rprop=jug_hand(k)), t)
    a = sweep(sg, .5, 1.3)
    ov = ovs(C.banner_ov(t, 'A', 'Catch them', y=150), st('IN THE GRAVY JUG', t, d * .3, size=100, y=340, bg=RED) if sg > .3 else None,
             tag('GRANDAD: "STILL WANT THE GRAVY"', 480, size=50) if sg > .6 else None)
    return dict(items=items, cam=orb((-4.0, 2.6, 1.6), 10.0, 2.4, a, 40, .9), env=denv(), ov=ov, cap_y=1640)
def dog_teeth(m): return teeth(M(m, T(0, .05, .1)), .62)
def s_B(t, d, G):
    sg = t / d
    items = table_set(t) + diners(t, gran=S_(mouth='sad', eyes='wide'), nan=S_(mouth='open', eyes='wide'), dad=S_(mouth='grin', eyes='happy'), me=S_(mouth='shock', eyes='wide'))
    items += dg(M(T(-1.0, 0, 4.4), Ry(.15)), t, **SPOT, sit=True, s=1.25, eyes='open', hp=-.1, mouth=dog_teeth, wag=2.0)[0]
    a = sweep(sg, .6, -.3)
    ov = ovs(C.banner_ov(t, 'B', 'Let the dog have them', y=150), st('BEST DAY OF HIS LIFE', t, d * .45, size=90, y=340, bg=BLUE) if sg > .45 else None)
    return dict(items=items, cam=orb((-1.0, 2.6, 4.4), 8.0, 1.6, a, 38, .6), env=denv(), ov=ov, cap_y=1640)

MX, MZ = -6.5, 6.0
def mess(t):
    o = table_set(t, trifle_on=False, jug=False) + trifle(M(T(2.6, .3, 3.2), Rx(1.4)), .8) + gravy(M(T(-3.4, .1, 2.6), Rz(1.4), S(.8)))
    o += diners(t, gran=S_(mouth='flat', eyes='wide'), nan=S_(mouth='flat', eyes='wide'), dad=S_(mouth='flat', eyes='wide'), me=S_(mouth='flat', eyes='wide'))
    o += dg(M(T(1.5, 0, 4.4), Ry(-.6)), t, **SPOT, sit=True, s=1.15, eyes='open', mouth=dog_teeth)[0]
    return o
def s_mum(t, d, G):
    sg = t / d
    items = mess(t) + character(M(T(MX, 0, MZ), Ry(.75)), MUM0, P_(mouth='flat', eyes='wide', brows='angry'), t)
    a = .75 + 2 * math.pi * ease(sg)
    ov = ovs(slowmo(t, 0, '0.01x'), st('MUM.', t, .02, size=140, y=330, bg=RED), tag('SHE SAW EVERYTHING', 490, size=64) if sg > .4 else None)
    return dict(items=items, cam=orb((MX, 3.2, MZ), 9.0, 1.2, a, 36, 1.5), env=denv(.7), ov=ov, cap_y=1640, vig=.5)
def pud_hand(h): return pudding(M(h, T(0, .1, .9), S(.4)))
def s_pud(t, d, G):
    sg = t / d; b = sg > .5
    items = mess(t) + character(M(T(MX + .5, 0, MZ - .5), Ry(.6)), MUM0, P_(mouth='smile', eyes='happy', rarm=(1.5, -.1), larm=(1.5, -.1), rprop=pud_hand), t)
    ov = ovs(st('WHO WANTS PUDDING?', t, .05, size=96, y=330, bg=GOLD), st("AND IT'S FINE", t, d * .5, size=110, y=480, bg=GREEN) if b else None)
    cam = frame_cam([(MX + .5, 0, MZ - .5), (-1.0, 0, 2.5)], (.55, .12, 1), fov=40, margin=1.0, height=6.0)
    return dict(items=items, cam=cam, env=denv(), ov=ov, cap_y=1640)
def s_loop(t, d, G):
    sg = t / d
    items = mess(t) + character(M(T(MX + .5, 0, MZ - .5), Ry(.6)), MUM0, P_(mouth='smile', eyes='happy', rarm=(1.5, -.1), larm=(1.5, -.1), rprop=pud_hand), t)
    a = sweep(sg, -.2, .4)
    ov = ovs(slowmo(t, d * .4, '0.1x'), tag('IN OUR HOUSE...', 330, size=80))
    return dict(items=items, cam=orb((-2.0, 2.4, 1.5), 13.0, 3.2, a, 40, 1.2), env=denv(), ov=ov, cap_y=1640, vig=.3)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[drama] Every family has a slow-motion moment.", fn=s_hook, music=1.0, pad=.08, sfx=P((.02, 'whoosh', .5), (.6, 'riser', .25))),
    dict(say="[flat] Dad. The ice. The last mince pies. [flat] He's been up there three business days.", fn=s_dad, music=1.0, pad=.08, sfx=P((.05, 'scratch', .35), (.55, 'boom', .4))),
    dict(say="[flat] Nan's trifle, leaving the table. [flat] The dog's been waiting since August.", fn=s_trifle, music=1.0, pad=.08, sfx=P((.05, 'whoosh', .45), (.5, 'ding', .3))),
    dict(say="[fast] Then Grandad sneezes. [drama] And the teeth come out.", fn=s_sneeze, music=1.1, pad=.06, sfx=P((.05, 'pop', .5), (.3, 'whoosh', .5))),
    dict(say="[fast] You choose.", fn=s_choice, music=.6, pad=.05, sfx=P((.02, 'riser', .5),)),
    dict(say="[fast] A, catch them. [fast] Or B, let the dog have them.", fn=s_choice2, music=.6, pad=.12, sfx=lambda d, v: [(d - 1.2 + i * .4, 'snap', .5) for i in range(3)]),
    dict(say="[fast] If A, you catch them. In the gravy jug. [flat] Grandad still wants the gravy.", fn=s_A, music=1.0, pad=.06, sfx=P((.3, 'pop', .5), (.6, 'sad_trombone', .25))),
    dict(say="[fast] If B, the dog's smiling with Grandad's teeth. [up] Best day of his life.", fn=s_B, music=1.0, pad=.06, sfx=P((.05, 'snap', .4), (.45, 'cheer', .35))),
    dict(say="[flat] Then Mum walks in. [drama] And sees everything.", fn=s_mum, music=1.15, pad=.12, sfx=P((.02, 'door', .4), (.2, 'riser', .35), (.85, 'boom', .6))),
    dict(say="[up] Who wants pudding? [flat] And it's fine.", fn=s_pud, music=.9, pad=.06, sfx=P((.05, 'ding', .4), (.5, 'pop', .3))),
    dict(say="[flat] Because in our house...", fn=s_loop, music=1.0, pad=.02, sfx=P((.3, 'whoosh', .35),)),
]
