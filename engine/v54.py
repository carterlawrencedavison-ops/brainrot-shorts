"""Short 54 — 'Turkey today, turkey tomorrow, turkey forever' (the 'Panem today, Panem tomorrow, Panem forever' lip-sync trend). Mum lifts the Christmas turkey like a speech; Boxing Day sandwiches, 27th curry, New Year's Eve trifle. YOU CHOOSE: feed it to the dog (dog the size of a sofa) or hide it in Nan's handbag (comes back as a pie). Mum opens the fridge: another turkey. ~30s trend loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
from lib4 import turkey
import ui, choices as C
from v3 import lounge, lounge_env, kitchen, MUM, NAN, dog
from v8 import chair
from v19 import SITC, pop
from v21 import THEO

OUTFILE = 'Short 54 - Turkey Forever.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 540; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty seventh': '27th', 'Twenty seventh': '27th'}
HIGHLIGHT = ['turkey', 'turkey.', 'today.', 'tomorrow.', 'forever.', 'sandwiches.', 'curry.', 'trifle.', 'a,', 'b,', 'sofa.', 'pie.', 'one.']

MX, MZ = 0.0, -4.4                     # Mum stands at the back of the table, facing camera
TX, TZ, TYAW = -3.0, -3.3, 0.25  # Theo behind the table, left, facing camera
NX, NZ, NYAW = 3.0, -3.3, -0.25  # Nan behind the table, right
TOP = 3.18

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

# ---------- props ----------
def sandwich(m):
    return [box(M(m, T(0, 0, 0), S(1.2, 0.18, 1.2)), hexc('e8c890')), box(M(m, T(0, 0.17, 0), S(1.15, 0.16, 1.15)), hexc('d8b08a')),
            box(M(m, T(0, 0.27, 0), S(1.25, 0.06, 1.25)), hexc('6aa84f')), box(M(m, T(0, 0.38, 0), S(1.2, 0.18, 1.2)), hexc('e8c890'))]

def sandwich_hand(h):
    return sandwich(M(h, T(0, 0.1, 0.6), Rx(-0.3)))

def curry(m, t=0.0):
    out = [cyl(M(m, T(0, 0.5, 0), S(2.0, 1.0, 2.0)), hexc('3a3a40')), cyl(M(m, T(0, 1.0, 0), S(1.8, 0.05, 1.8)), hexc('d98a1a'), 0.1)]
    for i in range(4):
        a = (t * 0.8 + i * 0.25) % 1
        out.append(ball(M(m, T(0.4 * math.sin(i * 2), 1.2 + a * 2.2, 0.3 * math.cos(i * 3)), S(0.5 + a * 0.6)), (0.92, 0.92, 0.95), 0.3))
    return out

def trifle(m):
    out = [cyl(M(m, T(0, 0.35, 0), S(2.2, 0.7, 2.2)), hexc('e05050')), cyl(M(m, T(0, 0.95, 0), S(2.25, 0.5, 2.25)), hexc('f0d060')),
           cyl(M(m, T(0, 1.35, 0), S(2.3, 0.35, 2.3)), hexc('fafaf0'))]
    out += [box(M(m, T(0.2, 1.9, 0.1), Rz(-0.5), S(0.35, 1.3, 0.35)), hexc('c8823e')), ball(M(m, T(0.5, 2.5, 0.1), S(0.55)), hexc('c8823e')),
            box(M(m, T(0.62, 2.85, 0.1), Rz(-0.5), S(0.15, 0.5, 0.15)), WHITE)]
    return out

def pie(m):
    out = [cyl(M(m, T(0, 0.3, 0), S(2.4, 0.6, 2.4)), hexc('d9a050'), 0.05)]
    for i in range(-2, 3):
        out.append(box(M(m, T(i * 0.4, 0.62, 0), S(0.15, 0.06, 2.0)), hexc('b87a30')))
        out.append(box(M(m, T(0, 0.64, i * 0.4), S(2.0, 0.06, 0.15)), hexc('b87a30')))
    return out

def pie_hand(h):
    return pie(M(h, T(0, 0.2, 0.9), S(0.8)))

def handbag(m):
    return [box(M(m, T(0, 0.7, 0), S(1.8, 1.4, 0.8)), hexc('7a2b5a'), 0, 0.2),
            box(M(m, T(0, 1.65, 0), S(1.2, 0.12, 0.12)), hexc('5a1a40')),
            box(M(m, T(-0.6, 1.5, 0), S(0.12, 0.4, 0.12)), hexc('5a1a40')), box(M(m, T(0.6, 1.5, 0), S(0.12, 0.4, 0.12)), hexc('5a1a40')),
            box(M(m, T(0, 1.0, 0.42), S(0.3, 0.2, 0.04)), hexc('e0c040'), 0.3)]

# ---------- set ----------
def dining(t, food=None, theo=None, nan=None):
    items = lounge(t) + dining_table(0, 0, 9, 5)
    for x, z in ((-3.2, -1.2), (3.2, -1.2), (0, -1.0)):
        items.append(cyl(M(T(x, TOP + 0.04, z), S(1.3, 0.08, 1.3)), WHITE))
    pt = dict(mouth='smile', eyes='open', jump=1.1); pt.update(theo or {})
    pn = dict(mouth='smile', eyes='open'); pn.update(nan or {})
    items += character(M(T(TX, 0, TZ), Ry(TYAW)), THEO, pt, t)
    items += character(M(T(NX, 0, NZ), Ry(NYAW)), NAN, pn, t)
    if food: items += food
    return items

def mum(t, pose=None, held=False, lift=1.0):
    p = dict(mouth='grin', eyes='happy'); p.update(pose or {})
    if held:
        p.update(larm=(lerp(0.4, 2.9, lift), 0.15), rarm=(lerp(0.4, 2.9, lift), -0.15))
    out = character(M(T(MX, 0, MZ), Ry(0.0)), MUM, p, t)
    if held:
        y = lerp(TOP, 8.2, ease(lift))
        out += turkey(M(T(MX, y, MZ + 0.4), S(1.25)))
    return out

def table_cam(k=0.0, fov=(46, 42), h=10.5):
    c = frame_cam([(-3.2, 0, -3.4), (3.2, 0, -3.4), (0, 0, -4.4)], (0.0, 0.32, 1), fov=lerp(fov[0], fov[1], ease(k)), margin=1.1, height=h)
    return c

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    lift = ease(min(1, sg * 3))
    items = dining(t, theo=dict(hyaw=-0.6, eyes='wide' if sg > 0.6 else 'open', mouth='flat'), nan=dict(hyaw=0.6, mouth='smile'))
    items += mum(t, dict(mouth='open' if sg > 0.3 else 'grin', eyes='happy', talk=0.8, hpitch=-0.15), held=True, lift=lift)
    ov = [tag('CHRISTMAS DAY')]
    if sg > 0.33: ov.append((ui.stamp('TURKEY TODAY', bg=(200, 40, 50), size=100), 540, 1420, 1.0, pop(t, d * 0.33)))
    if sg > 0.55: ov.append((ui.stamp('TOMORROW', bg=(200, 120, 30), size=90, rot=-4), 540, 1550, 1.0, pop(t, d * 0.55)))
    if sg > 0.75: ov.append((ui.stamp('FOREVER', bg=(20, 20, 30), size=110, rot=4), 540, 1680, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=table_cam(sg, h=11.5), env=lounge_env(t), ov=ov, flash=0.6 * max(0, 1 - abs(sg - 0.75) / 0.04), cap_y=1800)

def theo_cam(fov=36):
    return dict(eye=(TX + 1.5, 7.2, TZ + 11.0), target=(TX + 0.4, 4.4, TZ + 0.5), fov=fov)

def s_boxing(t, d, G):
    sg = t / d
    items = dining(t, food=sandwich(M(T(-1.6, TOP + 0.15, -1.2), S(1.0))),
                   theo=dict(mouth='flat', eyes='tired', rarm=(1.4, -0.1), rprop=sandwich_hand))
    items += mum(t, dict(mouth='grin', eyes='happy', larm=(1.2, 0.3)))
    ov = [tag('BOXING DAY'), tag('TURKEY SANDWICHES', 430, dark=True)]
    return dict(items=items, cam=theo_cam(lerp(38, 34, ease(sg))), env=lounge_env(t), ov=ov, cap_y=1600)

def s_curry(t, d, G):
    sg = t / d
    items = dining(t, food=curry(M(T(0, TOP, -0.6)), t), theo=dict(mouth='flat', eyes='tired', hyaw=0.3), nan=dict(mouth='flat', eyes='tired'))
    items += mum(t, dict(mouth='grin', eyes='happy', larm=(1.6, 0.6), rarm=(1.6, -0.6)))
    ov = [tag('THE 27TH'), tag('TURKEY CURRY', 430, dark=True)]
    return dict(items=items, cam=table_cam(0.6 + 0.4 * sg), env=lounge_env(t), ov=ov, cap_y=1600)

def s_trifle(t, d, G):
    sg = t / d
    k = sg > 0.4
    items = dining(t, food=trifle(M(T(-1.6, TOP + 0.08, -1.4), S(0.7))),
                   theo=dict(mouth='shock' if k else 'flat', eyes='wide' if k else 'open', lean=-0.25 * k))
    items += mum(t, dict(mouth='grin', eyes='happy'))
    ov = [tag("NEW YEAR'S EVE"), tag('TURKEY TRIFLE', 430, dark=True)]
    if k: ov.append((ui.stamp("THEO'S FACE", bg=(200, 40, 50), size=96), 540, 560, 1.0, pop(t, d * 0.4)))
    c = dict(eye=(TX - 1.8, 7.2, TZ + 10.0), target=(TX + 0.9, 4.8, TZ), fov=lerp(40, 34, ease(sg)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.01 if k else 0, cap_y=1600)

def s_choice(t, d, G):
    items = dining(t, theo=dict(mouth='flat', eyes='look', hyaw=-0.5), nan=dict(mouth='smile'))
    items += mum(t, dict(mouth='grin', eyes='happy'), held=True, lift=0.0)
    ov = [C.choice_ov(t, d, 'How do you get rid of it?', 'Feed it to the dog', "Hide it in Nan's handbag", t_count=(d - 2.0) / d, step=0.45, y=1230)]
    return dict(items=items, cam=table_cam(0.0), env=lounge_env(t), ov=ov, vig=0.4, cap_y=1800)

def s_A(t, d, G):
    sg = t / d
    big = ease(min(1, max(0, (sg - 0.35) * 3)))
    sc = lerp(1.0, 2.6, big)
    items = lounge(t)
    items += dog(M(T(1.8, 0, 1.0), Ry(-0.6), S(sc)), t, wag=1.0)
    if big < 0.5:
        items += turkey(M(T(0.2, 0, 3.4), S(0.9)), eaten=min(1, sg * 3))
    items += character(M(T(-3.2, 0, 2.4), Ry(0.6)), THEO, dict(mouth='shock' if big > 0.5 else 'grin', eyes='wide' if big > 0.5 else 'happy',
                       larm=(1.0, 0.4), rarm=(1.0, -0.4)), t)
    c = frame_cam([(-3.2, 0, 2.4), (1.8, 0, 1.0)], (0.15, 0.2, 1), fov=42, margin=1.3, height=lerp(8.5, 11.5, big))
    ov = [C.banner_ov(t, 'A', 'Feed it to the dog')]
    if sg > 0.5: ov.append((ui.stamp('THE SIZE OF A SOFA', bg=(200, 40, 50), size=84), 540, 530, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_B(t, d, G):
    sg = t / d
    back = sg > 0.45
    items = lounge(t)
    items += character(M(T(-1.8, 0, 1.0), Ry(0.4)), NAN, dict(mouth='grin', eyes='happy', larm=(1.3, 0.1), rarm=(1.3, -0.1),
                       rprop=pie_hand if back else None, talk=0.6 if back else 0), t)
    if not back:
        items += handbag(M(T(1.8, 0, 1.6), Ry(-0.3)))
        items += turkey(M(T(1.8, 1.45, 1.6), Ry(-0.3), S(0.55)))
    items += character(M(T(2.2, 0, 0.4), Ry(-0.5)), THEO, dict(mouth='flat' if back else 'grin', eyes='tired' if back else 'happy'), t)
    c = frame_cam([(-1.8, 0, 1.0), (2.2, 0, 0.4)], (0.0, 0.18, 1), fov=42, margin=1.5, height=7.5)
    ov = [C.banner_ov(t, 'B', "Hide it in Nan's handbag")]
    if back: ov += [tag("NEW YEAR'S DAY", 1530, dark=True), (ui.stamp('TURKEY PIE', bg=(200, 40, 50), size=100), 540, 1380, 1.0, pop(t, d * 0.45))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

FRX, FRZ = 0.5, -7.6
def fridge(t, open_=0.0):
    fx, fz = FRX, FRZ
    W, H, D = 4.4, 8.4, 3.0
    wc = hexc('e8ecf0')
    items = [box(M(T(fx, H / 2, fz - D / 2 + 0.1), S(W, H, 0.2)), (1.0, 0.98, 0.92), 0.6 * open_ + 0.05, 0.02),   # lit back
             box(M(T(fx - W / 2 + 0.1, H / 2, fz), S(0.2, H, D)), wc), box(M(T(fx + W / 2 - 0.1, H / 2, fz), S(0.2, H, D)), wc),
             box(M(T(fx, H - 0.1, fz), S(W, 0.2, D)), wc), box(M(T(fx, 0.3, fz), S(W, 0.6, D)), wc)]
    items += [box(M(T(fx, y, fz), S(W - 0.4, 0.1, D - 0.3)), (0.85, 0.9, 0.95), 0.3 * open_) for y in (2.6, 5.6)]
    items += turkey(M(T(fx, 2.7, fz + 0.1), S(0.95)))
    items += [ball(M(T(fx + sx, 5.9, fz), S(0.5)), c) for sx, c in ((-1.2, hexc('3aa04a')), (1.2, hexc('e0c040')))]
    hinge = M(T(fx + W / 2, H / 2, fz + D / 2), Ry(1.9 * ease(open_)), T(-W / 2, 0, 0.15))
    items += [box(M(hinge, S(W, H, 0.3)), hexc('dfe4ea'), 0, 0.15), box(M(hinge, T(-1.7, 0.8, 0.25), S(0.25, 2.2, 0.25)), hexc('9aa0a8'))]
    return items

def s_loop(t, d, G):
    sg = t / d
    op = ease(min(1, max(0, (sg - 0.15) * 3)))
    items = kitchen(t) + fridge(t, op)
    items += character(M(T(-3.8, 0, -5.0), Ry(0.8)), MUM, dict(mouth='grin', eyes='happy', rarm=(1.2, -0.3)), t)
    items += character(M(T(-6.4, 0, -2.8), Ry(0.7)), THEO, dict(mouth='shock' if op > 0.6 else 'flat', eyes='wide' if op > 0.6 else 'open'), t)
    c = frame_cam([(-3.8, 0, -5.0), (-6.4, 0, -2.8), (FRX, 0, FRZ)], (-0.05, 0.3, 1), fov=lerp(46, 42, ease(sg)), margin=1.05, height=8.6)
    L = [((FRX, 4.5, FRZ + 2.0), (1.0, 0.95, 0.8), 10 * op + 0.01)]
    ov = [tag('JANUARY 2ND')]
    if op > 0.6: ov.append((ui.stamp('ANOTHER ONE', bg=(200, 40, 50), size=100), 540, 450, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=env(INDOOR, lights=L, shadow_center=(0, 2, -3), shadow_size=20), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] Turkey today. [up] Turkey tomorrow. [punch] Turkey forever.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(0.05, 'riser', 0.5), (d * 0.33, 'boom', 0.7), (d * 0.55, 'boom', 0.6), (d * 0.75, 'boom', 0.9)]),
    dict(say="[n] Boxing Day. [flat] Turkey sandwiches.", fn=s_boxing, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.6, 'pop', 0.5)]),
    dict(say="[n] Twenty seventh. [flat] Turkey curry.", fn=s_curry, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.6, 'huss', 0.4)]),
    dict(say="[n] New Year's Eve. [drama] Turkey trifle.", fn=s_trifle, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.4, 'scratch', 0.7)]),
    dict(say="[q] How do you get rid of it? [n] A, feed it to the dog. B, hide it in Nan's handbag. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, the dog ate the lot. [flat] Now he's the size of a sofa.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.35, 'power_down', 0.4), (d * 0.5, 'thud', 0.8)]),
    dict(say="[n] If you picked B, Nan found it. [flat] New Year's Day, it came back as a pie.", fn=s_B, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.45, 'ding', 0.6)]),
    dict(say="[n] Then Mum opens the fridge. [drama] There's another one. [up] So.", fn=s_loop, music=1.0, pad=0.0,
         sfx=lambda d, v: [(d * 0.15, 'door', 0.6), (d * 0.45, 'boom', 0.7)]),
]
