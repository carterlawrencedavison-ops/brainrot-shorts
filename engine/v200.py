"""Short 200 — 'Piggyback flip' trend (one person rides piggyback on another, then they flip together mid-air and land), family edition.
'The piggyback flip. My whole family tried it.' (all three pairs take off at once, slow-mo freeze upside down at the top). Mum and Dad: Mum flips,
Dad doesn't move; Mum sticks the landing, Dad's in the hedge. Nan and Grandad: perfect flip (Nan cleans her glasses mid-air), perfect landing, 10 10 10,
practising since 1971. The dog on my little brother: the dog flips, my brother doesn't (still upside down, the dog stood on his feet).
YOU CHOOSE my turn: A me on Grandad's back (he flips so hard we go over the house, next door's garden) / B Grandad on MY back (I can't move,
he flips off my head on his own, lands, bows). 'Now Grandad wants a rematch. So...' loops into 'The piggyback flip.' ~30s loop.
Reusable: piggy(m, carrier, rider, t, ...) piggyback pair (any two characters, any scales), flip(t, t0, dur, h, turns) jump-arc + spin state,
spin(m, ang, c) rotate about a body centre (Rx backflip), hop(...) lone flip from A to B, pgarden(t, house_col, hedge, next_door) snowy garden with
pitched-roof house + hedge, hedge(x, z), poof(x, z, t, t_land) landing snow burst, dizzy(m, t) orbiting stars over a head, cards_img(scores)
judges' score cards, specs/cloth hand props, BRO_B/ME_B beanie kids, dogpig(...) dog sat on a kid's shoulders."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v8 import BRO
from v21 import GRANDAD
from v19 import pop
from v188 import slowmo
from v197 import pdog, shades
from v186 import tree

OUTFILE = "Short 200 - Piggyback Flip.mp4"
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2000; HANDHELD = True; GRADE = True
CAP_FIX = {'nineteen seventy one': '1971', 'nineteen seventy-one': '1971', 'Nineteen seventy one': '1971'}
HIGHLIGHT = ['piggyback', 'flip.', 'flip', 'flipped.', 'flipped', 'family', 'hedge.', 'mum', 'dad', 'nan', 'grandad', '1971.', 'glasses.',
             'dog', 'upside', 'down.', 'house.', 'head.', 'bow.', 'rematch.', 'perfect', 'move.', 'next', "door's"]

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt'])
MUM0 = dict(MUM, sleeve=MUM['shirt'])
NAN0 = dict(NAN, sleeve=NAN['shirt'])
NAN_NG = dict(NAN0, glasses=None)
GD = dict(GRANDAD)
ME = dict(skin=SKIN, shirt=hexc('2f6fd0'), sleeve=hexc('2f6fd0'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), hair=(hexc('5c3317'), 'spiky'),
          hat=('beanie', hexc('e8402a'), WHITE), scale=.8, seed=2001)
ME_B = ME
BRO_B = dict(BRO, sleeve=BRO['shirt'], hat=('beanie', hexc('3a7ae0'), WHITE), scale=.72)
CAPY = 1560

def P_(**k):
    d = dict(mouth='grin', eyes='happy', larm=(.15, .08), rarm=(.15, .08)); d.update(k); return d

# ---------- flip mechanics ----------
def flip(t, t0, dur=0.7, h=3.0, turns=1.0, crouch=.25):
    """state of a flip that takes off at t0: y offset, spin angle, phase ('pre'|'air'|'post'), k (0..1 progress), s (time since landing)"""
    k = (t - t0) / dur
    if k < 0:
        c = max(0.0, 1 + (t - t0) / crouch)
        return dict(y=-.25 * c, ang=0.0, ph='pre', k=0.0, s=-1, c=c)
    if k <= 1:
        return dict(y=h * 4 * k * (1 - k), ang=2 * math.pi * turns * (0.5 - 0.5 * math.cos(math.pi * k)), ph='air', k=k, s=-1, c=0)
    s = t - t0 - dur
    return dict(y=-.3 * max(0.0, 1 - s / .25), ang=2 * math.pi * turns, ph='post', k=1.0, s=s, c=0)

def spin(m, ang, c=3.2, axis='z', dirn=1):
    """flip rotation about a body centre at height c. axis 'z' = side flip / aerial (faces stay toward a front camera the whole way round,
    upside down at the top); axis 'x' = backflip (head goes back, -z). dirn=+1 head leads toward +x for side flips"""
    R = Rz(-ang * dirn) if axis == 'z' else Rx(-ang)
    return M(m, T(0, c, 0), R, T(0, -c, 0))

def rider_at(cst, rst):
    """local offset of a piggyback rider behind a carrier (both facing +z): high and a little to the left so both faces show"""
    sc, sr = cst.get('scale', 1.0), rst.get('scale', 1.0)
    return (-.75 * sc, sc * 3.75 - sr * 2.0, -(sc * .5 + sr * .55))

def piggy(m, cst, rst, t, cp=None, rp=None, rider=True, rider_m=None):
    """piggyback pair at root m (carrier's feet, facing +z): carrier leans forward holding the rider's legs; rider's arms over the shoulders"""
    p1 = P_(lean=.18, larm=(-.55, .3), rarm=(-.55, .3)); p1.update(cp or {})
    o = character(m, cst, p1, t)
    if rider:
        p2 = P_(lleg=-.55, rleg=-.55, larm=(1.25, -.32), rarm=(1.25, -.32)); p2.update(rp or {})
        rm = rider_m if rider_m is not None else M(m, T(*rider_at(cst, rst)))
        o += character(rm, rst, p2, t)
    return o

def hop(m, a, b, f, c=2.6, axis='z', dirn=1):
    """lone flip from local point a to b (x, y, z) driven by flip state f; returns the root matrix"""
    if f['ph'] == 'pre': p = a
    elif f['ph'] == 'post': p = (b[0], b[1] + f['y'] * .5, b[2])
    else: p = tuple(lerp(a[i], b[i], f['k']) for i in range(3)); p = (p[0], p[1] + f['y'], p[2])
    return spin(M(m, T(*p)), f['ang'], c, axis, dirn)

# ---------- props ----------
def specs(h): return [box(M(h, T(0, -.15, .35), S(1.0, .3, .06)), hexc('8a6a2a'), 0, .02)]
def cloth(h): return [box(M(h, T(0, -.2, .3), Rz(math.sin(h[0, 3] * 9) * .3), S(.55, .55, .1)), hexc('ffffff'), .05, .04)]

def hedge(x, z, w=7.0, h=3.0):
    g = hexc('2f7a3a'); o = [box(M(T(x, h / 2, z), S(w, h, 2.6)), g, 0, .5)]
    o += [ball(M(T(x - w / 2 + .9 + i * (w - 1.8) / 4, h, z), S(1.5, .9, 2.4)), hexc('3a8a44')) for i in range(5)]
    o += [box(M(T(x, h + .25, z), S(w - .3, .28, 2.3)), hexc('f4f7fb'), 0, .12)]
    return o

def house(x, z, col, w=18.0, h=9.0, d=10.0):
    o = building(x, z, w, h, d, col, seed=5)
    rc = hexc('5a3a34'); half = d / 2 + .6; L = math.hypot(half, 4.0)
    for q in (-1, 1):
        a = math.atan2(4.0, half)
        o += [box(M(T(x, h + 2.0, z + q * half / 2), Rx(q * a), S(w + 1.0, .5, L)), rc, 0, .05),
              box(M(T(x, h + 2.25, z + q * half / 2), Rx(q * a), S(w + 1.1, .2, L)), hexc('f4f7fb'), 0, .05)]
    o += [box(M(T(x + w / 2 - 3, h + 4.5, z - 1), S(1.4, 3.0, 1.4)), hexc('8a4a3a'))]
    return o

def pgarden(t, house_col=hexc('b56f5a'), hedge_at=None, next_door=False, nsnow=110):
    o = ground(hexc('eef2f8')) + house(0, -16, house_col)
    fc = hexc('6a8a5a') if next_door else hexc('8a6a4a')
    o += [box(M(T(x, 1.2, -6), S(0.3, 2.4, 0.3)), fc) for x in range(-16, 17, 2)]
    o += [box(M(T(0, 2.0, -6), S(34, 0.3, 0.2)), fc), box(M(T(0, 1.0, -6), S(34, 0.3, 0.2)), fc)]
    o += tree_pine(-12, -9, 0.8, snow=True, star=False) if not next_door else tree(-12, -9, 1.0)
    if next_door:
        o += [ball(M(T(9, 1.2, -3), S(2.4, 2.4, 2.4)), hexc('ffffff'), .05), ball(M(T(9, 3.0, -3), S(1.6)), hexc('ffffff'), .05),
              ball(M(T(9, 3.0, -2.2), S(.25, .25, .6)), hexc('ff8a2a'))]  # snowman
    if hedge_at: o += hedge(*hedge_at)
    o += snow(t, (0, 0, 0), nsnow, 30)
    return o

def denv(): return env(WINTER_DAY, sun_dir=(-.4, -1, -.55), shadow_center=(0, 2, 0), shadow_size=26)

def poof(x, z, t, t_land, y=0.0, n=9, s=1.0):
    """snow burst ring at a landing"""
    a = t - t_land
    if a < 0 or a > .6: return []
    r = (1.0 + a * 5) * s; o = []
    for i in range(n):
        q = i / n * 2 * math.pi
        o.append(ball(M(T(x + math.cos(q) * r, y + .3 + a * 1.2, z + math.sin(q) * r), S((.9 - a) * s)), hexc('ffffff'), .15))
    return o

def dizzy(m, t, r=1.0, n=4):
    """yellow stars orbiting above a head point matrix"""
    return [ball(M(m, T(math.cos(t * 6 + i * 2 * math.pi / n) * r, .2 * math.sin(t * 9 + i), math.sin(t * 6 + i * 2 * math.pi / n) * r), S(.32)), hexc('ffd23a'), .8) for i in range(n)]

@functools.lru_cache(maxsize=8)
def cards_img(scores=('10', '10', '10')):
    w = 300 * len(scores); im = Image.new('RGBA', (w, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, s in enumerate(scores):
        x = i * 300 + 20
        d.rounded_rectangle((x, 0, x + 260, 250), 20, fill=(255, 255, 255, 255), outline=(20, 20, 30, 255), width=8)
        d.text((x + 130, 125), s, font=ui.font(150), fill=(220, 30, 50), anchor='mm')
        d.rectangle((x + 115, 250, x + 145, 330), fill=(120, 80, 50, 255))
    return ui.drop_shadow(im)

def cards_ov(t, t0, y=520):
    if t < t0: return None
    return (cards_img(), 540, y, min(1, (t - t0) / .1), pop(t, t0, .3))

def stamp_ov(t, t0, text, bg, y=300, size=80, rot=-3):
    if t < t0: return None
    return (ui.stamp(text, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

def capt(G, key, default):
    seg = G.get('seg') if G else None
    if seg:
        for c0, c1, c in seg['caps']:
            if key in c.lower(): return c0
    return default

def ovs(*a): return [o for o in a if o is not None]

YAW = .3   # pairs face the camera (slightly right); side flips keep faces visible all the way round
def root(x, z, yaw=YAW, y=0.0): return M(T(x, y, z), Ry(yaw))

def slow_ov(t, t0, rate='0.5x', y=175):
    o = slowmo(t, t0, rate)
    return (o[0], o[1], y) if o else None

def pair_flip(x, z, cst, rst, t, f, cp=None, rp=None, c=3.6, yaw=YAW):
    """the whole piggyback pair side-flipping as one"""
    m = spin(M(root(x, z, yaw), T(0, f['y'], 0)), f['ang'], c)
    cp2 = dict(cp or {}); rp2 = dict(rp or {})
    if f['ph'] == 'air':
        cp2.setdefault('lleg', -.9); cp2.setdefault('rleg', -.9); cp2.setdefault('eyes', 'wide'); cp2.setdefault('mouth', 'open')
        rp2.setdefault('eyes', 'wide'); rp2.setdefault('mouth', 'open')
    return piggy(m, cst, rst, t, cp2, rp2)

def dogpig(x, z, t, f_dog, f_bro, yaw=YAW):
    """dog sat on my little brother's shoulders; the dog side-flips a full turn and lands on his feet, the brother only gets halfway (upside down)"""
    sb = BRO_B['scale']; H = 5.3 * sb
    mb = spin(M(root(x, z, yaw), T(0, f_bro['y'], 0)), min(f_bro['ang'], math.pi), H / 2)
    upside = f_bro['ang'] >= math.pi - 1e-3
    bp = P_(mouth='shock' if upside else 'grin', eyes='wide' if f_bro['ph'] != 'pre' else 'happy',
            larm=(.2, 1.2) if upside else (2.6, .3), rarm=(.2, 1.2) if upside else (2.6, .3))
    o = character(mb, BRO_B, bp, t)
    a = (-.2, sb * 3.6, -.6); b = (0.0, H + .02, -.15)
    post = f_dog['ph'] == 'post'
    dm = hop(root(x, z, yaw), a, b, dict(f_dog, y=f_dog['y'] if f_dog['ph'] == 'air' else (f_dog['y'] * .3 if not post else -.1 * (f_dog['s'] < .2))), c=1.2)
    o += pdog(dm, t, (shades,) if post else (), s=.85, sit=not post, happy=True, walk=0)
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    # everyone takes off at once; slow-mo kicks in near the top of the arc
    T0 = .35; ts = t if t < T0 + .3 else T0 + .3 + (t - T0 - .3) * .12
    f = flip(ts, T0, .7, 3.2)
    items = pgarden(t)
    rD = root(-4.6, -3.0); ra = rider_at(DAD0, MUM0)
    items += piggy(rD, DAD0, MUM0, t, P_(mouth='flat', eyes='open'), rider=False)
    mp = P_(mouth='grin', eyes='happy', lleg=-.9, rleg=-.9, larm=(2.8, .3), rarm=(2.8, .3)) if f['ph'] == 'air' else P_(lleg=-.55, rleg=-.55, larm=(1.25, -.32), rarm=(1.25, -.32))
    items += character(hop(rD, ra, (2.8, 0, 0), dict(f, y=f['y'] * 1.3)), MUM0, mp, t)
    items += pair_flip(0, 0, GD, NAN0, t, f)
    items += dogpig(4.0, 2.6, t, f, dict(f, ang=min(f['ang'], math.pi)))
    c = cam_lerp(((.5, 7.5, 22.0), (0, 6.0, 0)), ((.5, 7.4, 20.5), (0, 6.0, 0)), t / d, (46, 45))
    ov = ovs(stamp_ov(t, 0.0, 'PIGGYBACK FLIP CHALLENGE', (230, 40, 90), y=300, size=78), slow_ov(t, T0 + .3, '0.1x', 150))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.3)

def s_mum(t, d, G):
    T0 = .9; f = flip(t, T0, .75, 3.6)
    items = pgarden(t)
    ra = rider_at(DAD0, MUM0)
    tip = 0.0 if f['ph'] == 'pre' else min(1.0, (t - T0) / .5)
    rD = root(-1.6, 0.0)
    items += piggy(M(rD, Rx(.3 * eout(tip))), DAD0, MUM0, t, P_(mouth='flat' if tip < .3 else 'shock', eyes='open' if tip < .3 else 'wide'), rider=False)
    mp = P_(lleg=-.55, rleg=-.55, larm=(1.25, -.32), rarm=(1.25, -.32)) if f['ph'] == 'pre' else \
         P_(mouth='grin', eyes='happy', lleg=-1.0 if f['ph'] == 'air' else 0, rleg=-1.0 if f['ph'] == 'air' else 0, larm=(2.8, .3), rarm=(2.8, .3))
    items += character(hop(rD, ra, (3.8, 0, .3), f), MUM0, mp, t)
    if f['ph'] == 'post': items += poof(-1.6 + 3.6, .9, t, T0 + .75)
    c = cam_lerp(((1.0, 7.5, 18.5), (.4, 6.0, 0)), ((1.0, 7.4, 17.5), (.4, 6.0, 0)), t / d, (46, 46))
    return dict(items=items, cam=c, env=denv(), ov=ovs(slow_ov(t, T0, '0.5x') if f['ph'] == 'air' else None), cap_y=CAPY, vig=.25)

def s_hedge(t, d, G):
    items = pgarden(t, hedge_at=(3.0, 0.5, 6.0))
    items += character(root(-2.6, 1.0, .35), MUM0, P_(larm=(2.9, .45), rarm=(2.9, .45), mouth='grin', eyes='happy'), t)
    # Dad upside down in the hedge, legs sticking out the top, kicking
    k = math.sin(t * 7) * .3
    items += character(M(T(3.0, 6.0, 0.5), Rz(.12), Rx(math.pi)), DAD0, P_(lleg=k, rleg=-k, larm=(0, .3), rarm=(0, .3)), t)
    items += poof(3.0, 0.5, t, 0.0, y=3.0, s=1.2)
    c = cam_lerp(((.8, 7.0, 22.5), (.8, 4.4, 0)), ((.8, 6.8, 21.5), (.8, 4.4, 0)), t / d, (44, 44))
    ts = capt(G, 'hedge', d * .5)
    ov = ovs(stamp_ov(t, .05, 'MUM: 10/10', (50, 170, 90), y=300, size=70), stamp_ov(t, ts, 'DAD: HEDGE', (60, 120, 40), y=470, size=70, rot=4))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.25, shake=.12 * max(0, 1 - t / .3))

def s_nan(t, d, G):
    T0 = .55; f = flip(t, T0, 2.2, 3.4)
    items = pgarden(t)
    rp = {}; nan_st = NAN0
    if f['ph'] == 'air' and .15 < f['k'] < .92:
        nan_st = NAN_NG; rp = dict(larm=(1.5, -.45), rarm=(1.6, -.35), lprop=specs, rprop=cloth, eyes='open', mouth='flat')
    items += pair_flip(0, 0, GD, nan_st, t, f, cp=dict(mouth='grin', eyes='happy') if f['ph'] == 'air' else None, rp=rp)
    c = cam_lerp(((.5, 7.2, 20.5), (0, 5.6, 0)), ((.5, 7.1, 19.5), (0, 5.6, 0)), t / d, (46, 46))
    tg = T0 + .45
    ov = ovs(slow_ov(t, T0, '0.5x') if f['ph'] == 'air' else None,
             (ui.label_tag('cleaning her glasses', bg=(255, 255, 255), size=52), 540, 330, 1.0, pop(t, tg)) if t > tg and f['ph'] == 'air' else None)
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.25)

def s_1971(t, d, G):
    items = pgarden(t)
    items += piggy(root(0, 0, .3), GD, NAN0, t, P_(lean=.05, larm=(-.55, .3), rarm=(2.9, .4), mouth='smile', eyes='happy'),
                   P_(lleg=-.55, rleg=-.55, larm=(1.25, -.32), rarm=(2.9, .2), mouth='smile', eyes='happy'))
    items += poof(0, 0, t, 0.0, s=1.1)
    c = cam_lerp(((-1.0, 7.0, 15.0), (-.3, 5.4, 0)), ((-1.0, 6.8, 13.5), (-.3, 5.4, 0)), t / d, (44, 42))
    ty = capt(G, 'since', d * .4)
    ov = ovs(cards_ov(t, .05, y=300), stamp_ov(t, ty, 'SINCE 1971', (40, 90, 200), y=560, size=86, rot=3))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.25)

def s_dog(t, d, G):
    T0 = 1.15; fd = flip(t, T0, .8, 4.0); fb = flip(t, T0, .8, 1.6, turns=.5)
    items = pgarden(t) + dogpig(0, 0, t, fd, fb, yaw=.25)
    if fb['ph'] == 'post': items += poof(0, 0, t, T0 + .8, s=.8)
    c = cam_lerp(((.5, 6.0, 16.5), (0, 4.6, 0)), ((.5, 5.9, 15.5), (0, 4.6, 0)), t / d, (44, 44))
    return dict(items=items, cam=c, env=denv(), ov=ovs(slow_ov(t, T0, '0.5x') if fd['ph'] == 'air' else None), cap_y=CAPY, vig=.25)

def s_stuck(t, d, G):
    f = flip(9, 0, .8, 1.6, turns=.5)
    items = pgarden(t) + dogpig(0, 0, t, flip(9, 0, .8), f, yaw=.25)
    c = cam_lerp(((.8, 5.0, 13.5), (0, 4.0, 0)), ((.7, 4.9, 12.8), (0, 4.0, 0)), t / d, (44, 44))
    ts = capt(G, 'upside', d * .4)
    ov = ovs(stamp_ov(t, .05, 'STILL STUCK', (230, 120, 30), y=250, size=82),
             (ui.label_tag('DAY 2', bg=(20, 20, 30), fg=(255, 255, 255), size=56), 540, 410, 1.0, pop(t, ts)) if t > ts else None)
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1770, vig=.25)

Q = 'My turn. Who goes on whose back?'
A_ = "Me on Grandad's back"
B_ = 'Grandad on MY back'
def s_choice(t, d, G):
    items = pgarden(t)
    items += character(root(-1.9, 0, .35), ME, P_(mouth='smile', eyes='open', larm=(.3, .2), rarm=(.3, .2)), t)
    items += character(root(1.9, 0, -.35), GD, P_(mouth='grin', eyes='happy', larm=(2.0, .9), rarm=(.4, .2), hyaw=-.3), t)
    c = dict(eye=(0, 7.2, 15.0), target=(0, 6.7, 0), fov=44)
    return dict(items=items, cam=c, env=denv(), ov=[C.choice_ov(t, d, Q, A_, B_, y=540)], cap_y=1760, vig=.35)

def s_a(t, d, G):
    # backflip so big the pair goes up and over the house (house is behind, -z); side-on follow camera
    T0 = .75; DUR = 1.7; f = flip(t, T0, DUR, 17.0)
    k = f['k']; zz = lerp(0.0, -30.0, k)
    items = pgarden(t, nsnow=60)
    m = spin(M(T(0, f['y'], 4.0 + zz)), f['ang'], 3.4, axis='x')
    air = f['ph'] == 'air'
    items += piggy(m, GD, ME, t, P_(mouth='open' if air else 'grin', eyes='wide' if air else 'happy', lleg=-.9 if air else 0, rleg=-.9 if air else 0),
                   P_(lleg=-.55, rleg=-.55, larm=(1.25, -.32), rarm=(1.25, -.32), mouth='shock' if air else 'smile', eyes='wide' if air else 'open'))
    py = f['y'] + 3.5; pz = 4.0 + zz
    if f['ph'] == 'pre':
        c = cam_lerp(((9.0, 7.0, 16.0), (0, 4.6, 4.0)), ((10.0, 7.0, 15.0), (0, 4.6, 4.0)), t / T0, (44, 44))
    else:
        tgt = (0, lerp(4.6, py, min(1, k * 3)), pz - 1.0)
        c = dict(eye=(lerp(10.0, 17.0, min(1, k * 3)), tgt[1] + 1.5, lerp(15.0, pz + 4.0, min(1, k * 3))), target=tgt, fov=46)
    ov = ovs(C.banner_ov(t, 'A', A_, y=240), slow_ov(t, T0 + .4, '0.5x', 400) if air and .2 < k < .85 else None)
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.25)

def s_a2(t, d, G):
    items = pgarden(t, house_col=hexc('6a7aa0'), next_door=True)
    r = root(0, 0, .3)
    items += piggy(r, GD, ME, t, P_(lean=.05, larm=(2.9, .4), rarm=(2.9, .4), mouth='grin', eyes='happy'),
                   P_(lleg=-.55, rleg=-.55, larm=(1.25, -.32), rarm=(1.25, -.32), mouth='flat', eyes='tired', hroll=.25 * math.sin(t * 3)))
    ra = rider_at(GD, ME)
    items += dizzy(M(r, T(ra[0], ra[1] + .8 * 6.0, ra[2])), t, r=.9)
    items += poof(0, 0, t, 0.0, s=1.2)
    c = cam_lerp(((-1.0, 7.0, 15.0), (-.3, 5.4, 0)), ((-1.0, 6.8, 13.6), (-.3, 5.4, 0)), t / d, (44, 42))
    ov = ovs(C.banner_ov(t, 'A', A_, y=240), stamp_ov(t, .05, "NEXT DOOR'S GARDEN", (60, 150, 90), y=430, size=70, rot=3))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.25, shake=.25 * max(0, 1 - t / .3))

def s_b(t, d, G):
    # Grandad on my back: I'm squashed, he springs off my head, side-flips on his own and lands next to me
    T0 = d * .55; f = flip(t, T0, .9, 4.2)
    items = pgarden(t)
    pre = f['ph'] == 'pre'
    sq = (1.0 - .06 * (0.5 + 0.5 * math.sin(t * 20)) - .1) if pre else 1.0
    rM = root(-1.2, 0, YAW)
    items += character(M(rM, S(1.06, sq, 1.06)), ME, P_(lean=.45 if pre else .1, mouth='shock', eyes='wide', larm=(-.5, .3), rarm=(-.5, .3), sweat=True), t)
    ra = rider_at(ME, GD); ra = (ra[0], ra[1] * sq, ra[2])
    gp = P_(lleg=-.55, rleg=-.55, larm=(1.25, -.32), rarm=(1.25, -.32), mouth='smile', eyes='open') if pre else \
         P_(lleg=-1.0 if f['ph'] == 'air' else 0, rleg=-1.0 if f['ph'] == 'air' else 0, larm=(2.7, .3), rarm=(2.7, .3), mouth='grin', eyes='happy')
    items += character(hop(rM, ra, (4.4, 0, .4), f), GD, gp, t)
    if f['ph'] == 'post': items += poof(-1.2 + 4.2, 1.6, t, T0 + .9)
    c = cam_lerp(((1.8, 7.4, 19.0), (1.0, 5.8, 0)), ((1.8, 7.3, 18.0), (1.0, 5.8, 0)), t / d, (46, 46))
    ov = ovs(C.banner_ov(t, 'B', B_, y=240), slow_ov(t, T0, '0.5x', 400) if f['ph'] == 'air' else None)
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.25)

def s_b2(t, d, G):
    items = pgarden(t)
    # me flat in the snow, Grandad bowing next to me
    items += character(M(T(-2.6, .5, .8), Ry(math.pi / 2 + .2), Rx(-math.pi / 2), T(0, -2.6, 0)), ME, P_(mouth='flat', eyes='tired', larm=(.3, .6), rarm=(.3, .6)), t)
    tb = capt(G, 'bow', d * .5)
    bow = min(1.0, max(0.0, (t - tb) / .35))
    items += character(root(2.2, .5, -.35), GD, P_(lean=.75 * bow, larm=(2.8 * (1 - bow) + .9 * bow, .4), rarm=(2.8 * (1 - bow) + .3 * bow, .2 * (1 - bow)),
                                                  mouth='grin', eyes='happy', hpitch=-.3 * bow), t)
    items += dizzy(M(T(-2.6 + 2.1, 1.3, .8)), t, r=.8)
    items += poof(2.2, .5, t, 0.0, s=1.1)
    c = frame_cam([(-4.6, 0, .8), (3.0, 0, .5)], (0, .2, 1), fov=44, margin=1.0, height=6.4)
    ov = ovs(C.banner_ov(t, 'B', B_, y=240), cards_ov(t, tb, y=480))
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=CAPY, vig=.25)

def s_end(t, d, G):
    items = pgarden(t)
    items += character(root(1.8, 0, -.4), GD, P_(mouth='grin', eyes='open', brows='angry', lean=.15, rarm=(1.6, 0), larm=(.3, .3)), t)
    items += character(root(-2.0, 0, .3), ME, P_(mouth='shock', eyes='wide'), t)
    c = cam_lerp(((-.2, 6.4, 15.5), (0, 4.8, 0)), ((-.2, 6.2, 14.0), (0, 4.8, 0)), t / d, (44, 42))
    tr = capt(G, 'rematch', d * .4)
    return dict(items=items, cam=c, env=denv(), ov=ovs(stamp_ov(t, tr, 'REMATCH', (230, 40, 40), y=320, size=110)), cap_y=CAPY, vig=.3)


FLIP_SFX = lambda t0, dur, g=.7: [(t0, 'whoosh', g), (t0 + dur, 'thud', .9), (t0 + dur + .02, 'boom', .35)]
SHOTS = [
    dict(say="[up] The piggyback flip. [n] My whole family tried it.", fn=s_hook, music=1.0, sfx=lambda d, v: [(0.0, 'boom', .5), (.35, 'whoosh', .8), (.72, 'riser', .4)]),
    dict(say="[n] Mum and Dad. [hype] Mum flipped. [flat] Dad didn't.", fn=s_mum, music=1.0, sfx=lambda d, v: FLIP_SFX(.9, .75)),
    dict(say="[n] Mum landed. [flat] Dad's in the hedge.", fn=s_hedge, music=1.0, sfx=[(0.0, 'thud', .9), (.05, 'scratch', .4)]),
    dict(say="[n] Nan and Grandad. [flat] Nan cleaned her glasses.", fn=s_nan, music=1.0, sfx=lambda d, v: [(.55, 'whoosh', .8)]),
    dict(say="[hype] Perfect landing. [flat] Since nineteen seventy one.", fn=s_1971, music=1.0, sfx=[(0.0, 'thud', .9), (.05, 'ding', .5), (.1, 'cheer', .35)]),
    dict(say="[n] The dog on my brother. [hype] The dog flipped.", fn=s_dog, music=1.0, sfx=lambda d, v: FLIP_SFX(1.15, .8)),
    dict(say="[flat] My brother's still upside down.", fn=s_stuck, music=.9, sfx=[(0.0, 'scratch', .5)]),
    dict(say="[q] My turn. A, me on Grandad? B, Grandad on me? [n] Three, two, one.", fn=s_choice, music=.7, pad=.25, sfx=[(0, 'pop', .5)]),
    dict(say="[hype] A! [n] Grandad flipped us [drama] over the house.", fn=s_a, music=1.15, sfx=lambda d, v: [(.75, 'whoosh', .9), (.9, 'riser', .5)]),
    dict(say="[flat] Next door's garden.", fn=s_a2, music=1.0, sfx=[(0.0, 'thud', .9), (0.02, 'boom', .5)]),
    dict(say="[hype] B! [flat] I couldn't move. [n] Grandad flipped off my head.", fn=s_b, music=1.15, sfx=lambda d, v: FLIP_SFX(d * .55, .9)),
    dict(say="[n] Landed it. [flat] Took a bow.", fn=s_b2, music=1.0, sfx=[(0.0, 'thud', .9), (0.05, 'cheer', .4)]),
    dict(say="[n] Grandad wants a rematch. [up] So...", fn=s_end, music=1.0, pad=.1, sfx=[(0.0, 'scratch', .4)]),
]
