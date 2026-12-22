"""Short 137 — 'Deck the Halls' side-by-side family dance trend: my family tries it and it's not going well. Dad's doing it holding the turkey (still raw); Grandad's hip clicks on every beat (never been more on time); Nan learnt it from a mirror, so she's going the wrong way, into Dad. YOU CHOOSE who goes in the middle: A the dog (better than all of us, two million views, he's got a manager now) / B the baby (one move, falls asleep, still more views than Dad). Mum says delete it; 'So, we film it again,' loops into 'This is my family doing the Deck the Halls dance.' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v90 import cosy
from v94 import lounge_
from v123 import dg
from v124 import baby
from lib4 import turkey

OUTFILE = 'Short 137 - Deck The Halls Dance.mp4'
HOOK = None
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1370; HANDHELD = True; GRADE = True
CAP_FIX = {'Two million views.': '2 million views.'}
HIGHLIGHT = ['deck', 'halls', 'dance', 'turkey', 'raw', 'hip', 'clicks', 'beat', 'mirror', 'wrong', 'dad', 'dog', 'baby', 'middle', 'manager', 'views', 'asleep', 'delete', 'again']

NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); GD = dict(GRANDAD, glasses=None)
BEAT = 60 / BPM
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def ph(t): return math.sin(t * math.pi / BEAT)
def dpose(t, k=1.0, off=0.0, **extra):
    """side-by-side dance: arms swap up on each beat, bounce"""
    w = ph(t + off); p = dict(mouth='grin', eyes='happy', larm=(1.5 + 1.1 * w * k, 1.0), rarm=(1.5 - 1.1 * w * k, 1.0), jump=.25 * abs(w) * k, lean=.1 * w * k, hroll=.08 * w * k)
    p.update(extra); return p
def step(t, off=0.0, amp=.35): return amp * ph(t * .5 + off)
def dancer(x, z, sty, t, k=1.0, off=0.0, sgn=1, yaw=0.0, **extra): return character(M(T(x + sgn * step(t, off), 0, z), Ry(yaw)), sty, dpose(t, k, off, **extra), t)
def raw(h): return turkey(M(h, T(0, -.2, .9), S(.75)))
def views(n, y=430, col=(120, 255, 120), who='VIEWS'): return (ui.label_tag('%s: %s' % (who, n), bg=(20, 20, 30), fg=col, size=70), 540, y)
def shades(hd): return [box(M(hd, T(0, .75, .7), S(1.2, .22, .06)), BLACK, .3, .02)]
ROW = [(-4.2, MUM0), (-1.4, DAD0), (1.4, GD), (4.2, NAN0)]
def row(t, skip=(), gap=False, **kw):
    o = []
    for i, (x, s) in enumerate(ROW):
        if i in skip: continue
        xx = x * (1.25 if gap else 1)
        o += dancer(xx, 1.4, s, t, off=.1 * i, **kw)
    return o
def dogd(x, z, t, s=1.4):
    w = ph(t); o, _ = dg(M(T(x + .3 * ph(t * .5), .35 * abs(w), z), Ry(.35 * w)), t, c=hexc('d99a4a'), dk=hexc('a8692a'), mz=hexc('f0d0a0'), s=s, walk=1.0, happy=True, eyes='open')
    return o

def s_row(t, d, G):
    sg = t / d
    return dict(items=lounge_(t) + row(t), cam=fc(5.4, 1.4, sg, 40, 37, 5.2, .1), env=cosy(t), ov=[st('DECK THE HALLS DANCE', t, .05, size=74, y=300, rot=-3, bg=(40, 150, 80))] + ([tag("IT'S NOT GOING WELL", 430, dark=True, size=66)] if sg > .55 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d
    items = lounge_(t) + dancer(0, 1.6, DAD0, t, rprop=raw)
    return dict(items=items, cam=fc(1.8, 1.6, sg, 40, 35, 5.2, .1), env=cosy(t), ov=[tag('DAD', 300, size=90)] + ([st('STILL RAW', t, d * .55, size=100, y=430)] if sg > .55 else []), cap_y=1600)
def s_gd(t, d, G):
    sg = t / d; b = int(t / BEAT); click = (t % BEAT) < .18
    items = lounge_(t) + dancer(0, 1.6, GD, t, k=.6, mouth='flat' if click else 'grin', eyes='wide' if click else 'happy')
    ov = [tag('GRANDAD', 300, size=90)] + ([(ui.stamp('CLICK', bg=(255, 210, 60), fg=(20, 20, 20), size=90, rot=(-6, 6)[b % 2]), 760 if b % 2 else 320, 620)] if click else [])
    return dict(items=items, cam=fc(1.8, 1.6, sg, 40, 35, 5.2, .1), env=cosy(t), ov=ov, cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; hit = sg > .62
    o = dancer(-1.4, 1.4, DAD0, t, mouth='shock' if hit else 'grin', eyes='wide' if hit else 'happy')
    nx = lerp(2.6, -.2, min(1, sg / .62))
    o += character(M(T(nx, 0, 1.6), Rz(.25 if hit else 0)), NAN0, dpose(t, off=BEAT, mouth='grin'), t)
    return dict(items=lounge_(t) + o, cam=fc(2.8, 1.5, sg, 40, 36, 5.2, .1), env=cosy(t), ov=[tag('NAN: LEARNT IT FROM A MIRROR', 300, size=48)] + ([st('BONK', t, d * .62, size=120, y=460)] if hit else []), cap_y=1600, shake=.08 if .62 < sg < .72 else 0)
def s_choice(t, d, G):
    items = lounge_(t) + row(t, gap=True, k=.5)
    return dict(items=items, cam=frame_cam([(-5.0, 0, 1.4), (5.0, 0, 1.4)], (0, .12, 1), fov=42, margin=1.1, height=5.4, lift=-2.2), env=cosy(t), ov=[C.choice_ov(t, d, 'Who goes in the middle?', 'The dog', 'The baby', t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; bn = [C.banner_ov(t, 'A', 'The dog', y=140)]
    n = int(2000000 * min(1, sg / .6) ** 3)
    items = lounge_(t) + row(t, gap=True, k=.4) + dogd(0, 2.6, t)
    ov = bn + [views('{:,}'.format(n), 300)] + ([st("HE'S GOT A MANAGER", t, d * .7, size=78, y=430, bg=(40, 40, 50))] if sg > .7 else [])
    return dict(items=items, cam=fc(4.4, 1.8, sg, 40, 37, 5.0, .1), env=cosy(t), ov=ov, cap_y=1600)
def s_B(t, d, G):
    sg = t / d; bn = [C.banner_ov(t, 'B', 'The baby', y=140)]; asleep = sg > .4
    items = lounge_(t) + row(t, gap=True, k=.4) + [box(M(T(0, .7, 2.6), S(2.4, 1.4, 2.0)), hexc('e0564a'), 0, .2)] + baby(M(T(0, 1.4, 2.6)), 'calm' if asleep else 'happy', t, s=.9, eyes='closed' if asleep else 'happy', larm=(2.6, .4) if not asleep else (.3, .3), rarm=(2.6, .4) if not asleep else (.3, .3), hroll=.35 if asleep else 0)
    ov = bn + ([views('48,000', 300, who='BABY'), views('3', 400, (255, 90, 60), who='DAD')] if sg > .6 else [])
    return dict(items=items, cam=fc(4.4, 1.8, sg, 40, 37, 5.0, .1), env=cosy(t), ov=ov, cap_y=1600)
def s_loop(t, d, G):
    sg = t / d
    items = lounge_(t) + character(M(T(-1.4, 0, 1.8), Ry(.4)), MUM0, dict(mouth='open' if sg < .5 else 'flat', talk=1 if sg < .5 else 0, eyes='happy', larm=(.1, .05), rarm=(1.0, -.4)), t)
    items += character(M(T(1.6, 0, 1.6), Ry(-.4)), DAD0, dict(mouth='grin', eyes='happy', larm=(1.4 + 1.2 * ph(t), .4), rarm=(1.4 - 1.2 * ph(t), .4)), t)
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 5.2, .1), env=cosy(t), ov=[tag('MUM: DELETE IT', 300, size=80)] + ([st('TAKE 47', t, d * .5, size=100, y=430, bg=(40, 40, 50))] if sg > .5 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
def beats(g=.35): return lambda d, v: [(i * BEAT, 'snap', g) for i in range(int(d / BEAT))]
SHOTS = [
    dict(say="[n] This is my family doing the Deck the Halls dance. [flat] It's not going well.", fn=s_row, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.55, 'scratch', .4))),
    dict(say="[n] Dad's doing it holding the turkey. [flat] It's still raw.", fn=s_dad, music=1.0, pad=.3, sfx=P((.55, 'boom', .5),)),
    dict(say="[n] Grandad's hip clicks on every beat. [up] He's never been more on time.", fn=s_gd, music=1.0, pad=.3, sfx=beats(.5)),
    dict(say="[n] Nan learnt it from a mirror. [flat] She's going the wrong way. Into Dad.", fn=s_nan, music=1.0, pad=.35, sfx=P((.62, 'thud', .8),)),
    dict(say="[drama] We need someone for the middle. [n] You choose. A, the dog. B, the baby. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, the dog's better than all of us. [up] Two million views. [flat] He's got a manager now.", fn=s_A, music=1.1, pad=.35, sfx=P((.3, 'cash', .5), (.7, 'ding', .5))),
    dict(say="[n] If you picked B, the baby does one move. Then falls asleep. [flat] Still more views than Dad.", fn=s_B, music=1.0, pad=.35, sfx=P((.4, 'huss', .4), (.6, 'sad_trombone', .4))),
    dict(say="[n] Mum says delete it. [flat] So, we film it again.", fn=s_loop, music=1.0, pad=.0, sfx=P((.5, 'pop', .4),)),
]
