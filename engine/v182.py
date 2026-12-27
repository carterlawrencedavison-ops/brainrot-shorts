"""Short 182 — 'Orochimaru evil laugh' trend (a high-pitched evil laugh and a wide-jaw grin for petty wins), the week after Christmas edition: 'Me, when Mum says no chocolate before breakfast.' She never said selection box (heh heh heh). Dad falls asleep holding the remote, I change it to my channel; Nan asks who ate the last mince pie, I point at the dog (crumbs on his face, he looks shocked). Every 'heh heh heh' gets a grin, a punch-in and a purple flash. YOU CHOOSE what happens to the last purple chocolate in the tin: A eat it in front of my brother (slowly, very slowly; he's still crying) / B swap it for the coffee one and give it to Dad (he'll never trust me again). Then Grandad walks in with the whole tin, and his laugh is way worse than mine. 'So I wait. Because next year, it's my turn. Me, when' loops into 'Me, when Mum says...' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v123 import dg, SPOT
from v144 import sofa
from v151 import screen
from v145 import fc

OUTFILE = 'Short 182 - Evil Laugh Petty Wins.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1820; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['heh', 'heh.', 'chocolate', 'breakfast.', 'selection', 'box.', 'remote.', 'channel.', 'mince', 'pie.', 'dog.', 'purple', 'one.', 'choose.',
             'brother.', 'coffee', 'dad.', 'slowly.', 'crying.', 'trust', 'again.', 'grandad', 'tin.', 'worse', 'turn.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
ME = dict(skin=SKIN, shirt=hexc('2fa84a'), sleeve=hexc('2fa84a'), stripe=hexc('ffd23a'), pants=hexc('2b3a5a'), hair=(hexc('6b3a1a'), 'spiky'), scale=.8, seed=1821)
BRO = dict(skin=SKIN, shirt=hexc('3a8ad8'), sleeve=hexc('3a8ad8'), stripe=WHITE, pants=hexc('3a3f6a'), hair=(hexc('6b3a1a'), 'curly'), scale=.66, seed=1822)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (140, 50, 210); FCOL = (170, 60, 255)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
EVIL = dict(mouth='grin', eyes='happy', brows='angry')
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
def penv(k=1.0): return env(INDOOR, sun_col=(.62, .56, .68), amb_sky=(.62, .52, .72), amb_gnd=(.3, .2, .36), lights=[((0, 6, 9), (.95, .8, 1.0), 16), ((-7, 5, -3), (.8 * k, .25, 1.3 * k), 16), ((7, 3, -6), (.8 * k, .2, 1.2 * k), 16)], shadow_center=(0, 2, 0), shadow_size=18)

# ---------- 'heh heh heh' beat ----------
def heh_t(G, d, fb=.72, key=('heh', 'hehe', 'ha')):
    seg = G.get('seg') if G else None
    if seg:
        for c0, c1, txt in seg.get('caps', []):
            w = txt.lower().replace('.', ' ').replace(',', ' ').split()
            if any(x in key for x in w): return c0
    return fb * d
def blend(a, b, k):
    k = ease(max(0.0, min(1.0, k))); return dict(eye=lerpv(a['eye'], b['eye'], k), target=lerpv(a['target'], b['target'], k), fov=lerp(a['fov'], b['fov'], k))
def close(x, z, s=.8, dx=0.0, fov=32, h=3.4, m=1.55):
    """head-and-shoulders punch-in on a character at (x, z) of scale s"""
    y0 = 4.6 * s - h * .62
    return frame_cam([(x, y0, z)], (dx, .08, 1), fov=fov, margin=m, height=h)
def heh(t, th, base, cl, size=130, y=330, big=1.0):
    """returns (on, cam, flash, shake, overlays) for the evil-laugh beat"""
    on = t >= th; k = (t - th) / .14
    cam = blend(base, cl, k) if on else base
    fl = .55 * big * max(0, 1 - (t - th) * 3.5) if on else 0
    sh = .05 * big * max(0, 1 - (t - th) * 2.5) if on else 0
    ov = [st('HEH HEH HEH', t, th, bg=PURP, size=size, y=y)] if on else []
    return on, cam, fl, sh, ov

# ---------- props ----------
def selbox(h): return [box(M(h, T(0, -.3, .7), S(1.6, 1.1, .3)), hexc('d42a2a'), .1, .05), box(M(h, T(0, -.3, .86), S(1.3, .8, .02)), hexc('ffd23a'), .3, 0)] + [box(M(h, T(-.45 + i * .3, -.3, .9), S(.22, .55, .06)), hexc(c), .3, .02) for i, c in enumerate(('7a3ad0', '3a9a5a', 'e8c040', '4a7ad0'))]
def remote(h): return [box(M(h, T(0, -.3, .45), S(.35, .9, .2)), hexc('1a1a1e'), .1, .05), box(M(h, T(0, -.05, .56), S(.14, .14, .05)), hexc('d42a2a'), .5, 0)]
def plate(h): return [cyl(M(h, T(0, -.25, .7), S(1.1, .06, 1.1)), WHITE, .1)] + [box(M(h, T(.1 * i - .1, -.2, .7 + .1 * i), S(.08, .05, .08)), hexc('c8904a')) for i in range(3)]
def tin_items(m, open_=True, n=1, s=1.0):
    o = [cyl(M(m, S(s), S(1.3, .55, 1.3)), hexc('1e4aa0'), .15), cyl(M(m, S(s), T(0, .28, 0), S(1.32, .06, 1.32)), hexc('d8c070'), .3)]
    r = random.Random(5)
    for i in range(n):
        a = i * 2.4; rr = 0 if n == 1 else .55 * (i % 3) / 2 + .2
        col = '7a3ad0' if i == 0 else r.choice(['d42a2a', 'e8c040', '3a9a5a', '7a3ad0', 'c8904a'])
        o.append(box(M(m, S(s), T(rr * math.cos(a), .38, rr * math.sin(a)), Ry(a), S(.36, .2, .22)), hexc(col), .4, .04))
    return o
def tin(h, n=1, s=1.0): return tin_items(M(h, T(0, -.4, .75)), n=n, s=s)
def choc(h, col='7a3ad0'): return [box(M(h, T(0, -.15, .55), S(.34, .2, .22)), hexc(col), .4, .04)] + [box(M(h, T(q * .26, -.15, .55), Rz(.6 * q), S(.16, .14, .1)), hexc('ffd23a'), .4, 0) for q in (-1, 1)]
def bigtin(h): return tin_items(M(h, T(0, -.6, .9)), n=9, s=1.5)
def crumbs(x, y, z): return [box(M(T(x + a, y + b, z), S(.09, .07, .05)), hexc('c8904a')) for a, b in ((-.25, 0), (.18, .06), (.05, -.12), (.3, -.05))]

def room(t): return lounge(t)

# ---------- shots ----------
def s_mum(t, d, G):
    sg = t / d; th = heh_t(G, d, .76); b = sg > .42
    on = t >= th
    items = room(t) + character(M(T(-1.6, 0, 1.0), Ry(.35)), MUM0, P_(mouth='open' if not b else 'flat', talk=0 if b else 1, eyes='open', rarm=(1.6, -.2) if not b else (.1, .05)), t)
    items += character(M(T(1.6, 0, 1.4), Ry(-.35 if not on else -.1)), ME, P_(**(EVIL if on else dict(mouth='flat', eyes='open')), rarm=(1.3, .1), rprop=selbox if b else None, jump=.08 * abs(math.sin(t * 14)) if on else 0), t)
    base = fc(2.0, 1.2, sg, 40, 36, 5.6, .18)
    on, cam, fl, sh, hov = heh(t, th, base, close(1.6, 1.4, dx=-.15))
    ov = [st('ME WHEN...', t, .02, size=130, y=300, bg=PURP)] if not on else hov
    if b and not on: ov.append(st('SELECTION BOX', t, d * .42, size=100, y=450, bg=RED))
    return dict(items=items, cam=cam, env=penv() if on else lenv(), ov=ov, cap_y=1640, flash=fl, flash_col=FCOL, shake=sh)
def s_dad(t, d, G):
    sg = t / d; th = heh_t(G, d, .74); b = sg > .45; on = t >= th
    items = room(t) + sofa(-.6, .2) + screen(4.6, 3.2, -1.6, 2.6, 1.7, 'cartoon' if b else 'snooker', t)
    items += character(M(T(-1.6, 0, .6)), DAD0, P_(**SIT, mouth='open', eyes='closed', hroll=.25, rarm=(1.0, .1), rprop=remote if not b else None), t)
    items += character(M(T(1.0, 0, 1.6), Ry(-.15)), ME, P_(**(EVIL if on else dict(mouth='flat', eyes='open')), rarm=(1.5, .1), rprop=remote if b else None), t)
    if not b: items += [box(M(T(-1.2 + .4 * math.sin(t * 3), 5.0 + .3 * (t % 1), .8), S(.3, .3, .05)), WHITE, .6, 0)]
    base = fc(2.0, 1.1, sg, 40, 36, 5.4, .18)
    on, cam, fl, sh, hov = heh(t, th, base, close(1.0, 1.6, dx=-.1))
    ov = ([tag('DAD: ASLEEP', 300, size=90)] + ([st('MY CHANNEL', t, d * .45, size=100, y=450, bg=GREEN)] if b else [])) if not on else hov
    return dict(items=items, cam=cam, env=penv() if on else lenv(), ov=ov, cap_y=1640, flash=fl, flash_col=FCOL, shake=sh)
def s_nan(t, d, G):
    sg = t / d; th = heh_t(G, d, .74); b = sg > .5; on = t >= th
    items = room(t) + character(M(T(-2.2, 0, .8), Ry(.4)), NAN0, P_(mouth='open' if not b else 'flat', talk=0 if b else 1, eyes='open', brows='angry' if b else None, rarm=(1.3, .1) if t < th else (.4, .1), rprop=plate), t)
    items += character(M(T(.2, 0, 1.6), Ry(.15)), ME, P_(**(EVIL if on else dict(mouth='flat', eyes='open')), larm=(1.6, -.6) if b and not on else (.1, .05)), t)
    dog = dg(M(T(2.4, 0, 1.2), Ry(-.35)), t, **SPOT, sit=True, s=1.0, eyes='open', wag=0 if b else 1, mouth=(lambda m: [box(M(m, T(0, -.05, .02), S(.2, .26, .05)), hexc('3a0a0a'))]) if b else None)[0]
    items += dog + crumbs(2.4 - .35 * .35, 2.45, 1.2 + .9)
    if b: items += [ball(M(T(2.0, 3.6 - (t * .8 % .5), 2.0), S(.1, .16, .1)), hexc('7fd0ff'), .4)]
    base = fc(2.4, 1.2, sg, 40, 36, 5.2, .18)
    on, cam, fl, sh, hov = heh(t, th, base, close(.2, 1.6, dx=.1))
    ov = ([tag('THE LAST MINCE PIE', 300, size=84)] + ([st('IT WAS THE DOG', t, d * .5, size=96, y=450, bg=RED)] if b else [])) if not on else hov
    return dict(items=items, cam=cam, env=penv() if on else lenv(), ov=ov, cap_y=1640, flash=fl, flash_col=FCOL, shake=sh)
def kid_tin(t, mood='grin'):
    return room(t) + character(M(T(0, 0, 1.4)), ME, P_(mouth=mood, eyes='happy' if mood == 'grin' else 'open', brows='angry' if mood == 'grin' else None, rarm=(1.4, .25), larm=(1.4, .25)), t) + tin_items(M(T(0, 2.05, 2.35)), s=.75)
def ccam(): return dict(eye=(0, 3.0, 12.5), target=(0, 2.25, 1.4), fov=34)
def s_choice(t, d, G):
    items = kid_tin(t, 'smile')
    return dict(items=items, cam=ccam(), env=lenv(), ov=[C.choice_ov(t, d, 'The last purple one?', 'Eat it in front of my brother', 'Swap it for the coffee one, give it to Dad', t_count=9, y=1250)], cap_y=270)
def s_choice2(t, d, G):
    items = kid_tin(t, 'grin')
    return dict(items=items, cam=ccam(), env=lenv(), ov=[C.choice_ov(t + 1, d, 'The last purple one?', 'Eat it in front of my brother', 'Swap it for the coffee one, give it to Dad', t_count=(d - 1.3 + 1) / d, step=.4, y=1250)], cap_y=270)
def s_A(t, d, G):
    sg = t / d; b = sg > .55
    items = room(t) + character(M(T(1.4, 0, 1.4), Ry(-.35)), ME, P_(mouth='open' if (t * 1.2) % 1 < .5 else 'flat', eyes='happy', brows='angry', rarm=(1.9 + .15 * math.sin(t * 2), .05), rprop=choc), t)
    items += character(M(T(-1.6, 0, 1.6), Ry(.4)), BRO, P_(mouth='sad', eyes='closed' if b else 'wide', tear=True, larm=(.6, .3), rarm=(.6, .3), jump=.05 * abs(math.sin(t * 12)) if b else 0), t)
    ov = [C.banner_ov(t, 'A', 'Eat it in front of him', y=140), st('VERY SLOWLY', t, d * .2, size=96, y=330, bg=PURP)] + ([st('STILL CRYING', t, d * .55, size=96, y=470, bg=BLUE)] if b else [])
    return dict(items=items, cam=fc(1.8, 1.4, sg, 38, 34, 4.4, .15), env=lenv(), ov=ov, cap_y=1640)
def s_B(t, d, G):
    sg = t / d; th = heh_t(G, d, .76); b = sg > .35; on = t >= th
    items = room(t) + character(M(T(-1.6, 0, 1.0), Ry(.35)), DAD0, P_(mouth='shock' if b else 'open', eyes='wide' if b else 'open', brows='sad' if b else None, rarm=(1.9 if not b else 1.2, .05), rprop=lambda h: choc(h, '5a3420'), sweat=b), t)
    items += character(M(T(1.6, 0, 1.6), Ry(-.3 if not on else -.1)), ME, P_(**(EVIL if on else dict(mouth='smile', eyes='open'))), t)
    base = fc(2.0, 1.2, sg, 40, 36, 5.6, .18)
    on, cam, fl, sh, hov = heh(t, th, base, close(1.6, 1.6, dx=-.15))
    ov = [C.banner_ov(t, 'B', 'The coffee one', y=140)] + (([st('COFFEE', t, d * .35, size=110, y=330, bg=(110, 62, 34))] + ([tag('NEVER TRUSTS ME AGAIN', 470, size=60)] if sg > .5 else [])) if not on else hov)
    return dict(items=items, cam=cam, env=penv() if on else lenv(), ov=ov, cap_y=1640, flash=fl, flash_col=FCOL, shake=sh)
def s_gran(t, d, G):
    sg = t / d; th = heh_t(G, d, .55, key=('and',)); on = sg > .5
    gx = lerp(-4.5, -1.4, ease(min(1, sg / .35)))
    items = room(t) + character(M(T(gx, 0, 1.0), Ry(.4)), GRAN, P_(**(dict(mouth='grin', eyes='happy', brows='angry') if on else dict(mouth='smile', eyes='open')), walk=1.0 if sg < .35 else 0,
                                                                   larm=(1.5, .3), rarm=(1.5, .3), jump=.12 * abs(math.sin(t * 16)) if on else 0, hpitch=-.15 if on else 0), t)
    jy = .12 * abs(math.sin(t * 16)) if on else 0
    items += tin_items(M(T(gx + .45, 2.55 + jy, 2.1), Ry(.4)), n=9, s=1.05)
    items += character(M(T(2.6, 0, 1.6), Ry(-.4)), ME, P_(mouth='shock' if on else 'flat', eyes='wide', larm=(.4, .3), rarm=(.4, .3)), t)
    base = fc(2.4, 1.2, sg, 38, 34, 5.2, .2)
    cl = close(-1.4, 1.0, s=1.0, dx=.25, fov=34, h=4.0, m=1.5)
    cam = blend(base, cl, (sg - .5) / .05) if on else base
    t0 = d * .5
    fl = .8 * max(0, 1 - (t - t0) * 2.2) + .25 * max(0, math.sin((t - t0) * 18)) * max(0, 1 - (t - t0) * .8) if on else 0
    ov = [st('THE WHOLE TIN', t, d * .2, size=110, y=330, bg=GOLD)] if not on else [st('MWAHAHAHA', t, t0, bg=PURP, size=150, y=330, rot=4)]
    return dict(items=items, cam=cam, env=penv(1.3) if on else lenv(), ov=ov, cap_y=1660, flash=fl, flash_col=FCOL, shake=.08 * max(0, 1 - (t - t0)) if on else 0)
def s_loop(t, d, G):
    sg = t / d; b = sg > .6
    items = room(t) + sofa(0, -.4) + character(M(T(0, 0, .2)), ME, P_(**SIT, mouth='smile', eyes='tired', brows='angry', larm=(1.2, .3), rarm=(1.2, .3)), t)
    ov = [tag('NEXT YEAR...', 300, size=96)] + ([st('ME WHEN...', t, d * .6, size=130, y=450, bg=PURP)] if b else [])
    return dict(items=items, cam=fc(1.4, .6, sg, 38, 32, 4.2, .15), env=lenv(), ov=ov, cap_y=1640, vig=.3 + .2 * sg)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
HEH = lambda x: ((x, 'boom', .5), (x, 'whoosh', .35))
SHOTS = [
    dict(say="[fast] Me, when Mum says no chocolate before breakfast. [flat] She never said selection box. [drama] Heh heh heh.", fn=s_mum, music=1.0, pad=.06, sfx=P((.02, 'whoosh', .4), (.45, 'pop', .35), *HEH(.82))),
    dict(say="[fast] Me, when Dad falls asleep holding the remote. [fast] I change it to my channel. [drama] Heh heh heh.", fn=s_dad, music=1.0, pad=.06, sfx=P((.45, 'snap', .4), *HEH(.77))),
    dict(say="[fast] Me, when Nan asks who ate the last mince pie. [fast] And I point at the dog. [drama] Heh heh heh.", fn=s_nan, music=1.0, pad=.06, sfx=P((.5, 'scratch', .4), *HEH(.77))),
    dict(say="[fast] One chocolate left in the tin. The purple one. [up] You choose.", fn=s_choice, music=.6, pad=.05, sfx=P((.05, 'riser', .5),)),
    dict(say="[fast] A, eat it in front of my brother. [fast] Or B, swap it for the coffee one. Give it to Dad.", fn=s_choice2, music=.6, pad=.12, sfx=lambda d, v: [(d - 1.2 + i * .4, 'snap', .5) for i in range(3)]),
    dict(say="[fast] If A, I eat it slowly. [n] Very slowly. [fast] He's still crying.", fn=s_A, music=1.1, pad=.06, sfx=P((.05, 'boom', .4), (.55, 'sad_trombone', .3))),
    dict(say="[fast] If B, Dad bites it. [fast] He'll never trust me again. [drama] Heh heh heh.", fn=s_B, music=1.0, pad=.06, sfx=P((.05, 'boom', .4), (.35, 'buzz', .35), *HEH(.7))),
    dict(say="[fast] Then Grandad walks in. With the whole tin. [up] And his laugh is way worse than mine.", fn=s_gran, music=1.1, pad=.1, sfx=P((.05, 'door', .4), (.5, 'boom', .6), (.5, 'riser', .3))),
    dict(say="[fast] So I wait. Because next year, it's my turn. [n] Me, when", fn=s_loop, music=1.0, pad=.05, sfx=P((.6, 'whoosh', .3),)),
]
