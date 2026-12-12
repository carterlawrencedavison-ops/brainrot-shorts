"""Short 23 — Dad assembles a flatpack toy kitchen on Christmas Eve. Six spare screws."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
from lib3 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD
from v19 import pop

OUTFILE = 'Short 23 - Some Assembly Required.mp4'
HOOK = 'EASY ASSEMBLY. 45 MINUTES.'
HOOK_BG = (200, 150, 60)
MUSIC = 'lofi'; BPM = 84; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 230
CAP_FIX = {'forty seven': '47', 'eleven A': '11 A', 'eleven P M': '11 PM', 'forty five minutes': '45 minutes', 'Forty five minutes': '45 minutes', 'three hundred and twelve': '312',
           'One A M': '1 AM', 'Two A M': '2 AM', 'Three A M': '3 AM', 'ninety': '90'}
HIGHLIGHT = ['minutes.', 'key.', 'smiling.', 'fine.', 'screws.', 'box.', 'beautiful.', 'counting.', 'six', 'one']

LILY = dict(skin=SKIN, shirt=hexc('e85d8a'), pants=hexc('7a4fa0'), hair=(hexc('d9a441'), 'bun'), scale=0.66, seed=31)
DAD_PJ = dict(DAD, shirt=hexc('3a5a8a'), sleeve=hexc('3a5a8a'), stripe=hexc('e8e8f0'), pants=hexc('3a5a8a'))

def big_box(m, opened=0.0, s=1.0):
    col = hexc('c8a070')
    out = [box(M(m, T(0, 1.3 * s, 0), S(4.2 * s, 2.6 * s, 2.6 * s)), col, 0, 0.1),
           box(M(m, T(0, 1.6 * s, 1.31 * s), S(2.6 * s, 1.0 * s, 0.02)), hexc('e85d8a'), 0.1, 0.02)]
    if opened > 0:
        a = 1.8 * opened
        out += [box(M(m, T(0, 2.6 * s, 1.3 * s), Rx(a), T(0, 0, -0.6 * s), S(4.2 * s, 0.06, 1.3 * s)), col),
                box(M(m, T(0, 2.6 * s, -1.3 * s), Rx(-a), T(0, 0, 0.6 * s), S(4.2 * s, 0.06, 1.3 * s)), col)]
    return out

def parts(n, seed=3, spread=4.5, center=(0, 3)):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        x = center[0] + rng.uniform(-spread, spread); z = center[1] + rng.uniform(-spread * 0.6, spread * 0.6)
        kind = rng.random()
        if kind < 0.45:
            out.append(box(M(T(x, 0.06, z), Ry(rng.uniform(0, 3)), S(rng.uniform(0.8, 2.2), 0.1, rng.uniform(0.4, 1.0))), hexc('f2ece0'), 0, 0.02))
        elif kind < 0.75:
            out.append(box(M(T(x, 0.06, z), Ry(rng.uniform(0, 3)), S(rng.uniform(0.6, 1.4), 0.1, 0.3)), hexc('e85d8a'), 0, 0.02))
        else:
            out.append(cyl(M(T(x, 0.05, z), S(0.15, 0.1, 0.15)), (0.6, 0.6, 0.65)))
    return out

def allen(h):
    return [box(M(h, T(0, -0.35, 0.5), S(0.08, 0.5, 0.08)), (0.25, 0.25, 0.28)), box(M(h, T(0.15, -0.58, 0.5), S(0.3, 0.08, 0.08)), (0.25, 0.25, 0.28))]

def toy_kitchen(m, k=1.0):
    """k: build progress 0..1 (pieces appear in order)."""
    pieces = [box(M(m, T(0, 1.4, 0), S(4.0, 2.8, 1.8)), hexc('f2ece0'), 0, 0.12),
              box(M(m, T(0, 2.85, 0), S(4.1, 0.12, 1.9)), hexc('e85d8a')),
              box(M(m, T(-1.0, 1.3, 0.91), S(1.6, 1.8, 0.05)), hexc('e85d8a')),
              box(M(m, T(1.0, 1.3, 0.91), S(1.6, 1.8, 0.05)), hexc('e85d8a')),
              cyl(M(m, T(-1.0, 2.95, 0), S(0.8, 0.06, 0.8)), (0.15, 0.15, 0.15)), cyl(M(m, T(1.0, 2.95, 0), S(0.8, 0.06, 0.8)), (0.15, 0.15, 0.15)),
              box(M(m, T(0, 4.2, -0.8), S(4.0, 2.6, 0.2)), hexc('f2ece0'), 0, 0.1),
              box(M(m, T(0, 3.8, -0.4), S(1.0, 0.1, 0.6)), hexc('e85d8a')),
              ball(M(m, T(-1.3, 1.9, 0.98), S(0.15)), hexc('c9a227')), ball(M(m, T(1.3, 1.9, 0.98), S(0.15)), hexc('c9a227'))]
    return pieces[:max(1, int(len(pieces) * k + 0.001))]

def night_env(t, lamp=1.0):
    e = lounge_env(t, warm=0.55)
    e.update(sun_col=(0.18, 0.2, 0.32), amb_sky=(0.2, 0.2, 0.3))
    e['lights'] = e['lights'] + [((2, 6, 5), (1.0 * lamp, 0.85 * lamp, 0.6 * lamp), 12)]
    return e

def clock(text):
    return (ui.label_tag(text, bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 400)

@functools.lru_cache(maxsize=4)
def instructions(step):
    w, h = 820, 980
    img = ui.rounded(w, h, 20, (252, 252, 248, 255), (40, 40, 40, 255), 6)
    d = ImageDraw.Draw(img)
    d.text((40, 30), f'STEP {step} / 90', font=ui.font(56), fill=(30, 30, 30))
    # smiling little man
    cx, cy = 230, 420
    d.ellipse((cx - 60, cy - 200, cx + 60, cy - 80), outline=(30, 30, 30), width=8)
    d.arc((cx - 35, cy - 160, cx + 35, cy - 100), 20, 160, fill=(30, 30, 30), width=6)
    d.ellipse((cx - 30, cy - 160, cx - 16, cy - 146), fill=(30, 30, 30)); d.ellipse((cx + 16, cy - 160, cx + 30, cy - 146), fill=(30, 30, 30))
    d.line((cx, cy - 80, cx, cy + 80), fill=(30, 30, 30), width=8)
    d.line((cx, cy - 40, cx + 120, cy - 70), fill=(30, 30, 30), width=8); d.line((cx, cy - 40, cx - 90, cy + 10), fill=(30, 30, 30), width=8)
    d.line((cx, cy + 80, cx - 60, cy + 200), fill=(30, 30, 30), width=8); d.line((cx, cy + 80, cx + 60, cy + 200), fill=(30, 30, 30), width=8)
    # exploded parts with arrows
    for i in range(5):
        x0, y0 = 450 + (i % 2) * 150, 250 + i * 110
        d.rectangle((x0, y0, x0 + 120, y0 + 60), outline=(30, 30, 30), width=5)
        d.line((x0 + 60, y0 + 70, x0 + 60, y0 + 100), fill=(30, 30, 30), width=4)
    d.text((440, 830), 'x 48', font=ui.font(60), fill=(30, 30, 30))
    d.text((60, 830), 'EASY!', font=ui.font(60), fill=(60, 160, 80))
    return ui.drop_shadow(img)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = lounge(t) + big_box(M(T(0.5, 0, 2.5)), opened=ease(max(0, (sg - 0.3) / 0.3)))
    items += character(M(T(-3.2, 0, 3.5), Ry(0.9)), DAD_PJ, dict(mouth='grin', eyes='happy' if sg > 0.5 else 'open', rarm=(1.4, 0.2), larm=(1.4, -0.2)), t)
    c = cam_lerp(((2.5, 8, 20), (-1.3, 3.0, 2.8)), ((2.2, 7.8, 18.5), (-1.3, 3.1, 2.8)), sg, (46, 44))
    ov = [clock('CHRISTMAS EVE · 11:00 PM')]
    if sg > 0.55: ov.append((ui.stamp('"EASY ASSEMBLY · 45 MINS"', bg=(250, 250, 252), fg=(30, 30, 30), size=64, rot=3), 540, 560, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    n = int(120 * ease(min(1, sg / 0.5)))
    items = lounge(t) + big_box(M(T(3.5, 0, -2), Ry(0.4)), 1.0, s=0.8) + parts(n)
    hold = sg > 0.55
    items += character(M(T(-0.5, 0, 3.5), Ry(0.3)), DAD_PJ, dict(KNEELD, mouth='flat' if hold else 'open', eyes='wide' if not hold else 'tired',
                       rarm=(2.0, -0.3) if hold else (0.8, 0), rprop=allen if hold else None), t)
    c = cam_lerp(((0, 14, 17), (0, 1.5, 2.5)), ((0, 13.5, 15.5), (0, 1.8, 2.5)), sg, (50, 48))
    ov = [(ui.label_tag(f'PIECES: {int(312 * ease(min(1, sg / 0.5)))}', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 400)]
    if hold: ov.append((ui.stamp('ALLEN KEYS: 1', bg=(200, 30, 40), size=86), 540, 540, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov)

KNEELD = dict(lleg=1.45, rleg=1.45, jump=-1.25)

def s3(t, d, G):
    sg = t / d
    items = lounge(t) + parts(120)
    items += character(M(T(-0.5, 0, 3.5), Ry(0.3)), DAD_PJ, dict(KNEELD, mouth='flat', eyes='wide', rarm=(1.6, -0.2), larm=(1.6, 0.2), hpitch=0.3), t)
    c = cam_lerp(((1.0, 6.5, 10), (-0.5, 2.6, 3.5)), ((0.8, 6.2, 9), (-0.5, 2.7, 3.5)), sg, (44, 42))
    ov = [(instructions(4), 540, 760, 1.0, 0.85 * pop(t, 0.1))]
    return dict(items=items, cam=c, env=night_env(t), ov=ov, cap_y=1700)

def s4(t, d, G):
    sg = t / d
    items = lounge(t) + parts(100) + toy_kitchen(M(T(0.5, 0, 1.5)), 0.2)
    items += character(M(T(-2.5, 0, 3.5), Ry(0.7)), DAD_PJ, dict(KNEELD, mouth='shock' if sg > 0.45 else 'flat', brows='angry', eyes='open',
                       rarm=(1.5, -0.2), rprop=allen, sweat=True), t)
    c = cam_lerp(((1.0, 7.5, 18), (-1.0, 2.8, 2.5)), ((0.8, 7.3, 16.5), (-1.0, 2.9, 2.5)), sg, (44, 42))
    ov = [clock('MIDNIGHT · STEP 4 OF 90')]
    if sg > 0.55: ov.append((ui.stamp('*BEEEEP*', bg=(30, 30, 30), size=110, rot=-6), 540, 560, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, shake=0.02 if 0.55 < sg < 0.65 else 0)

def s5(t, d, G):
    sg = t / d
    items = lounge(t) + parts(80) + toy_kitchen(M(T(0.5, 0, 1.5)), 0.45)
    items += character(M(T(-2.5, 0, 3.5), Ry(0.7)), DAD_PJ, dict(KNEELD, mouth='grin' if 0.35 < sg < 0.7 else 'flat', eyes='tired', rarm=(1.5, -0.2), rprop=allen,
                       talk=0.6 if 0.35 < sg < 0.7 else 0, hyaw=-0.6 if sg > 0.3 else 0), t)
    items += character(M(T(-6, 0, 6.5), Ry(2.3)), MUM, dict(mouth='smile', talk=0.6 if sg < 0.35 else 0, larm=(0.6, 0.2), rarm=(0.6, -0.2),
                       rprop=lambda h: [cyl(M(h, T(0, -0.25, 0.5), S(0.45, 0.6, 0.45)), WHITE)]), t)
    c = cam_lerp(((3.0, 7.8, 20), (-3.6, 3.4, 4.5)), ((2.7, 7.6, 18.8), (-3.6, 3.5, 4.5)), sg, (46, 44))
    ov = [clock('1:00 AM')]
    if sg > 0.78: ov.append((ui.stamp('HE IS NOT FINE', bg=(200, 30, 40), size=90), 540, 540, 1.0, pop(t, d * 0.78)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov)

def screws_ov(n):
    return ui.label_tag('SPARE SCREWS: ' + str(n), bg=(200, 30, 40), fg=(255, 255, 255), size=64)

def s6(t, d, G):
    sg = t / d
    done = True
    items = lounge(t) + toy_kitchen(M(T(0.5, 0, 1.5)), 1.0)
    screws = sg > 0.55
    items += character(M(T(-2.8, 0, 4.2), Ry(0.6)), DAD_PJ, dict(mouth='grin' if not screws else 'shock', eyes='happy' if not screws else 'wide',
                       larm=(2.6, 0.5) if not screws else (1.3, 0.2), rarm=(2.6, -0.5) if not screws else (1.3, -0.2),
                       rprop=(lambda h: [cyl(M(h, T(0.12 * i - 0.3, -0.15, 0.5), S(0.12, 0.3, 0.12)), (0.7, 0.7, 0.75)) for i in range(6)]) if screws else None), t)
    for i in range(10):
        if not screws:
            a = t * 2 + i
            items.append(box(M(T(0.5 + 3 * math.cos(a), 6 + math.sin(a * 1.3), 1.5 + 1.5 * math.sin(a)), S(0.2)), (1, 0.9, 0.4), 1.0))
    c = cam_lerp(((1.8, 7.6, 18.5), (-0.8, 3.3, 2.5)), ((1.6, 7.4, 17), (-0.8, 3.4, 2.5)), sg, (46, 44))
    ov = [clock('2:00 AM')]
    if screws: ov.append((screws_ov(6), 540, 540, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=night_env(t), ov=ov, vig=0.5 if screws else 0.2)

def s7(t, d, G):
    sg = t / d
    k = 1 - ease(min(1, sg / 0.7))
    items = lounge(t) + parts(int(120 * (1 - k)), seed=8) + toy_kitchen(M(T(0.5, 0, 1.5)), max(0.1, k))
    items += character(M(T(-2.5, 0, 3.5), Ry(0.7)), DAD_PJ, dict(KNEELD, mouth='flat', eyes='tired', rarm=(1.5 + 0.3 * math.sin(t * 10), -0.2), rprop=allen), t)
    c = cam_lerp(((1.0, 7.5, 18), (-1.0, 2.8, 2.5)), ((0.8, 7.3, 16.5), (-1.0, 2.9, 2.5)), sg, (44, 42))
    ov = [clock('3:00 AM')]
    return dict(items=items, cam=c, env=night_env(t, lamp=0.7), ov=ov, vig=0.5)

def s8(t, d, G):
    sg = t / d
    in_box = sg > 0.62
    items = lounge(t) + toy_kitchen(M(T(-2.5, 0, 0.5), Ry(0.4)), 1.0)
    items += big_box(M(T(2.0, 0, 3.0), Ry(-0.3)), 1.0)
    if in_box:
        items += character(M(T(2.0, 0.6, 3.0), Ry(-0.3)), LILY, dict(mouth='grin', eyes='happy', larm=(2.8, 0.3), rarm=(2.8, -0.3)), t)
    else:
        items += character(M(T(-1.8, 0, 3.0), Ry(math.pi + 0.4)), LILY, dict(mouth='grin', eyes='happy', rarm=(1.4, -0.1), larm=(1.4, 0.1), jump=0.3 * abs(math.sin(t * 6))), t)
    c = cam_lerp(((0.8, 7.0, 19), (0.0, 2.8, 2.0)), ((0.6, 6.8, 17.5), (0.2, 2.8, 2.5)), sg, (46, 44))
    ov = [(ui.label_tag('CHRISTMAS MORNING', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 400)]
    if in_box: ov.append((ui.stamp('THE BOX WINS', bg=(200, 150, 60), size=96), 540, 540, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    items = lounge(t) + toy_kitchen(M(T(-2.5, 0, 0.5), Ry(0.4)), 1.0) + big_box(M(T(2.0, 0, 3.0), Ry(-0.3)), 1.0)
    items += character(M(T(-1.5, 0.35, 5.5), Rz(math.pi / 2), Ry(0.0)), DAD_PJ, dict(eyes='closed', mouth='open', rarm=(1.5, 0), rprop=allen), t)
    for i in range(3):
        y = 1.5 + ((t * 0.8 + i * 0.5) % 1.5)
        items.append(box(M(T(-1.5 + 0.4 * i, 2.0 + y, 5.5), S(0.3, 0.3, 0.05)), WHITE, 0.4, 0.02))
    c = cam_lerp(((-4.5, 7.5, 16), (-5.2, 0.8, 5.5)), ((-4.5, 7.0, 14.5), (-5.2, 0.8, 5.5)), sg, (44, 42))
    ov = [(ui.label_tag('STILL HOLDING THE ALLEN KEY', bg=(20, 20, 30), fg=(255, 210, 60), size=52), 540, 400)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    sg = t / d
    items = lounge(t) + toy_kitchen(M(T(0, 0, 1.0)), 1.0)
    items += character(M(T(3.0, 0, 3.2), Ry(-0.5)), DAD_PJ, dict(mouth='flat', eyes='tired', rarm=(1.3, -0.2), hpitch=0.35,
                       rprop=lambda h: [cyl(M(h, T(0.12 * i - 0.3, -0.15, 0.5), S(0.12, 0.3, 0.12)), (0.7, 0.7, 0.75)) for i in range(6)]), t)
    c = cam_lerp(((2.5, 7.2, 18.5), (1.2, 3.4, 2.0)), ((2.3, 7.0, 17), (1.2, 3.5, 2.0)), sg, (46, 44))
    ov = [(screws_ov(6), 540, 400)]
    if sg > 0.75: ov.append((ui.stamp("DAD'S STILL COUNTING", bg=(30, 30, 40), size=78), 540, 540, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Christmas Eve, eleven P M. Dad opens the box for my little sister's toy kitchen. [up] It says, easy assembly. [flat] Forty five minutes.", fn=s1,
         sfx=lambda d, v: [(d * 0.3, 'scratch', 0.4)]),
    dict(say="[n] Inside, there are three hundred and twelve pieces, [drama] and one Allen key.", fn=s2, music=0.6,
         sfx=lambda d, v: [(d * k * 0.1, 'snap', 0.25) for k in range(5)] + [(d * 0.55, 'boom', 0.6)]),
    dict(say="[n] The instructions have no words. [q] Just a little cartoon man, [flat] smiling. [n] Step four just says, insert A into B. [q] There are eleven A's.", fn=s3, music=0.5),
    dict(say="[n] Midnight. Step four of ninety. [drama] Dad has already said a word I'm not allowed to repeat.", fn=s4, music=0.5,
         sfx=lambda d, v: [(d * 0.55, 'buzz', 0.7)]),
    dict(say="[n] One A M. Mum offers to help. [up] Dad says, I'm fine. [flat] He is not fine.", fn=s5, music=0.6),
    dict(say="[n] Two A M. It's finished. [hype] It's beautiful. [n] Then he looks down. [drama] Six spare screws.", fn=s6, music=0.8,
         sfx=lambda d, v: [(d * 0.2, 'ding', 0.6), (d * 0.55, 'boom', 0.7)]),
    dict(say="[n] Three A M. He takes the whole thing apart, [flat] to find out where they go. [n] By four, he knows. [drama] They don't go anywhere. They were spares.", fn=s7, music=0.3, pad=0.4,
         sfx=lambda d, v: [(0.3 + i * 0.4, 'snap', 0.25) for i in range(8)]),
    dict(say="[n] Christmas morning. My sister sees the kitchen. [up] She loves it! [n] For about five minutes. [flat] Then she plays with the box.", fn=s8,
         music=1.0, sfx=lambda d, v: [(d * 0.62, 'sad_trombone', 0.5)]),
    dict(say="[n] Dad is asleep on the floor. [whisper] Still holding the Allen key. [n] Mumbling about step forty seven.", fn=s9, music=0.6, pad=0.6),
    dict(say="[q] How many spare screws did your dad end up with? [n] Comment below. [flat] Mine's still counting.", fn=s10, pad=1.4, music=1.0),
]
