"""Short 61 — 'In this town, when you get embarrassed, you turn into a goose. For a whole minute.' School photos are just geese; first dates last eleven seconds; Dad waved back at someone who wasn't waving at him and has been a goose since Tuesday. Jack has never been embarrassed, not even when he called his teacher Mum. The school Christmas show: Mum signs up and does the worm in a sequin onesie. The front row turns into geese, then the back row, then the headteacher: three hundred geese and Jack, the only human left. Mum grabs the mic: 'This one's for my baby boy, Jacky Wacky.' Honk. Jack becomes the biggest goose the town has ever seen. Mum's doing it again next year. ~65s story."""
import math, random
from common import *
from lib2 import *
from lib4 import goose
import ui
from v3 import lounge, lounge_env, MUM, DAD
from v19 import pop
from v17 import classroom, class_env, kids, DESKS, HALE
from v8 import chair
from v53 import hall, hall_env, STAGE_Y

OUTFILE = 'Short 61 - Embarrassed Means Goose.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 94; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 610; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Three hundred geese.': '300 geese.', 'eleven seconds.': '11 seconds.'}
HIGHLIGHT = ['goose.', 'goose', 'geese.', 'geese', 'embarrassed,', 'embarrassed.', 'jack.', 'mum.', 'worm.', 'onesie.', 'honk.', 'wacky.', 'headteacher.', 'tuesday.']

JACK = dict(skin=SKIN, shirt=hexc('2e6fd0'), sleeve=hexc('2e6fd0'), pants=hexc('2b2f3a'), hair=(hexc('c8742a'), 'spiky'), scale=0.82, seed=611)
ONESIE = dict(MUM, shirt=hexc('e0b0e8'), sleeve=hexc('e0b0e8'), pants=hexc('e0b0e8'), stripe=hexc('f6e27a'), seed=612)
HEAD = dict(skin=SKIN3, shirt=hexc('5a3a7a'), sleeve=hexc('5a3a7a'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'bun'), glasses=hexc('c9a227'), seed=613)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i):
    rng = random.Random(1600 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('santa', hexc('d42a2a')) if i % 4 == 0 else None, seed=1610 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

def g(x, z, yaw, t, s=1.0, y=0.0, **kw):
    return goose(M(T(x, y, z), Ry(yaw), S(s)), t, **kw)

def puff(x, y, z, k):
    """white feather poof when someone turns"""
    if k <= 0 or k >= 1: return []
    r = 0.6 + 3.0 * k
    return [ball(M(T(x + r * math.cos(a), y + r * math.sin(a) * 0.8, z), S(0.6 * (1 - k) + 0.1)), WHITE, 0.4) for a in [i * 0.9 for i in range(7)]]

def mic_hand(h):
    return [cyl(M(h, T(0, 0.4, 0.4), S(0.22, 1.1, 0.22)), hexc('222222')), ball(M(h, T(0, 1.1, 0.4), S(0.38)), hexc('555555'))]

def flowers_hand(h):
    out = [cyl(M(h, T(0, 0.3, 0.4), S(0.3, 1.2, 0.3)), hexc('2e8b3a'))]
    for i in range(5):
        a = i * 1.25
        out.append(ball(M(h, T(0.3 * math.cos(a), 1.1, 0.4 + 0.3 * math.sin(a)), S(0.35)), [hexc('e04a6a'), hexc('f2c94c')][i % 2], 0.1))
    return out

def street(t, n=60):
    items = snowy_street(t, night=False, with_party=False, z_road=-10)
    items += tree_pine(-9, -2, 1.0, lights=True, t=t, snow=True)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

def day_env(lights=()):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30, lights=list(lights))

ROWS = [(x, z) for z in (2.0, 6.0) for x in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5)]
JX, JZ = 1.5, 10.0
def audience(t, geese_n=0, angry=False, jack=None, jack_goose=False):
    """seats in rows facing the stage (-z). first geese_n seats are geese."""
    out = []
    for i, (x, z) in enumerate(ROWS):
        out += chair(x, z, math.pi)
        if i < geese_n:
            out += g(x, z + 0.2, math.pi, t + i, 0.85, y=1.2, angry=angry, run=0.3 if angry else 0.0)
        else:
            out += character(M(T(x, 0, z), Ry(math.pi)), folk(i), dict(mouth='shock', eyes='wide', lleg=-1.5, rleg=-1.5, jump=-0.7), t)
    return out

def mum_stage(t, pose=None, worm=False):
    if worm:
        k = math.sin(t * 7)
        return character(M(T(-1.0, STAGE_Y + 0.7 + 0.4 * abs(k), -13.0), Rx(math.pi / 2 + 0.2 * k)), ONESIE,
                         dict(mouth='grin', eyes='happy', hpitch=-1.1, larm=(0.3, 0.3), rarm=(0.3, -0.3)), t)
    p = dict(mouth='grin', eyes='happy'); p.update(pose or {})
    return character(M(T(-1.0, STAGE_Y, -8.5), Ry(0.0)), ONESIE, p, t)

def aud_cam(k=0.0):
    return dict(eye=(lerp(-1.0, 0.0, k), 11.5, 16.0), target=(0.0, 3.0, 0.0), fov=52)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t)
    turned = sg > 0.45
    if turned:
        items += g(0, 1.0, 0.2, t, 1.0) + puff(0, 3.0, 1.0, (sg - 0.45) / 0.25)
    else:
        slip = min(1, sg / 0.35)
        items += character(M(T(0, 0, 1.0), Ry(0.2), Rx(-0.5 * ease(slip))), folk(1), dict(mouth='shock', eyes='wide', larm=(2.4, 1.0), rarm=(2.4, -1.0), lleg=0.8 * slip), t)
    items += character(M(T(-3.2, 0, -0.5), Ry(0.5)), folk(2), dict(mouth='open' if turned else 'flat', eyes='wide' if turned else 'open', rarm=(1.6, -0.2), rprop=phone_prop()), t)
    c = frame_cam([(0, 0, 1.0), (-3.2, 0, -0.5)], (0.15, 0.12, 1), fov=42, margin=1.5, height=6.0)
    ov = [tag('IN THIS TOWN')]
    if turned: ov.append(st('EMBARRASSED = GOOSE', t, d * 0.45, bg=(230, 40, 40), size=80))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_photo(t, d, G):
    sg = t / d
    items = street(t, 30)
    items += [box(M(T(0, 0.8, -3.0), S(12, 1.6, 2.0)), hexc('6b4430'))]
    for i in range(5):
        items += g(-4.8 + i * 2.4, 0.5, 0.0, t + i * 0.3, 0.8)
        items += g(-3.6 + i * 2.4 if i < 4 else 20, -3.0, 0.0, t + i * 0.7, 0.8, y=1.6)
    items += character(M(T(-6.5, 0, -1.0), Ry(0.5)), HALE, dict(mouth='flat', eyes='tired'), t)
    c = frame_cam([(-6.5, 0, -1), (5, 0, 0.5), (0, 0, -3)], (0.0, 0.12, 1), fov=44, margin=1.1, height=6.0)
    flash = 1.0 if 0.42 < sg < 0.48 else 0.0
    ov = [tag('SCHOOL PHOTO 2026')]
    if sg > 0.6: ov.append(st('EVERY. YEAR.', t, d * 0.6, bg=(30, 30, 40), size=110))
    return dict(items=items, cam=c, env=day_env(), ov=ov, flash=flash, cap_y=1600)

def s_date(t, d, G):
    sg = t / d
    items = street(t, 40)
    T0 = 0.5
    if sg < T0:
        items += character(M(T(-1.6, 0, 0.5), Ry(0.9)), folk(5), dict(mouth='grin', eyes='happy', rarm=(1.5, -0.5), rprop=flowers_hand), t)
        items += character(M(T(1.6, 0, 0.5), Ry(-0.9)), folk(6), dict(mouth='smile', eyes='open'), t)
    else:
        k = (sg - T0) / 0.25
        items += g(-1.6, 0.5, 0.9, t, 1.0) + g(1.6, 0.5, -0.9, t + 1, 1.0) + puff(-1.6, 3, 0.5, k) + puff(1.6, 3, 0.5, k)
    c = frame_cam([(-1.6, 0, 0.5), (1.6, 0, 0.5)], (0.0, 0.1, 1), fov=40, margin=1.4, height=6.0)
    ov = [tag('FIRST DATES')]
    if sg > T0: ov.append(st('11 SECONDS', t, d * T0, size=120))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_dad(t, d, G):
    sg = t / d
    items = lounge(t)
    items += g(1.2, 0.0, -0.3, t, 1.0)
    hd = M(T(1.2, 0.0, 0.0), Ry(-0.3), T(0, 1.9, 0.9), Rx(-0.4), T(0, 1.9, 0.15))
    for s in (-1, 1):
        items.append(box(M(hd, T(0.32 * s, 0.12, 0.2), S(0.06, 0.3, 0.3)), hexc('222222'), 0, 0))
    items.append(box(M(hd, T(0, 0.12, 0.42), S(0.75, 0.08, 0.08)), hexc('222222'), 0, 0))
    items += character(M(T(-2.4, 0, -1.5), Ry(0.4)), MUM, dict(mouth='flat', eyes='tired', rarm=(1.5, -0.3), rprop=phone_prop()), t)
    c = frame_cam([(1.2, 0, 0.0), (-2.4, 0, -1.5)], (0.1, 0.12, 1), fov=42, margin=1.35, height=6.5)
    ov = [tag('DAD'), tag('WAVED BACK AT SOMEONE', 430, dark=True, size=48)]
    if sg > 0.55: ov.append(st('GOOSE SINCE TUESDAY', t, d * 0.55, bg=(230, 160, 30), size=74))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_mayor(t, d, G):
    sg = t / d
    items = street(t, 50)
    # mayor goose with a gold chain on a little podium, crowd cheering
    items += [box(M(T(0, 0.5, -1.0), S(3.2, 1.0, 2.4)), hexc('8a5a3a'))]
    items += g(0, -1.0, 0.0, t, 1.0, y=1.0)
    items += [cyl(M(T(0, 3.0 + 0.0, -0.1), Rx(0.3), S(1.3, 0.12, 1.3)), hexc('f2c94c'), 0.4), ball(M(T(0, 2.6, 0.5), S(0.35)), hexc('f2c94c'), 0.5)]
    for i, x in enumerate((-5.0, -3.2, 3.2, 5.0)):
        items += character(M(T(x, 0, 1.0 - abs(x) * 0.3), Ry(1.2 * (1 if x < 0 else -1))), folk(20 + i),
                           dict(mouth='grin', eyes='happy', larm=(2.7, 0.4) if sg > 0.55 else (0, 0), rarm=(2.7, -0.4) if sg > 0.55 else (0, 0)), t)
    c = frame_cam([(-5, 0, -0.5), (5, 0, -0.5), (0, 0, -1.0)], (0.0, 0.12, 1), fov=44, margin=1.1, height=6.0)
    ov = [tag('THE MAYOR')]
    if sg > 0.55: ov.append(st('RE-ELECTED', t, d * 0.55, bg=(30, 160, 80), size=120))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 40)
    items += character(M(T(0.8, 0, 1.0), Ry(-0.2)), JACK, dict(mouth='flat', eyes='open'), t)
    items += character(M(T(-2.6, 0, -0.5), Ry(0.6)), HALE, dict(mouth='shock' if sg > 0.55 else 'flat', eyes='wide' if sg > 0.55 else 'open'), t)
    c = frame_cam([(0.8, 0, 1.0), (-2.6, 0, -0.5)], (0.1, 0.1, 1), fov=42, margin=1.4, height=6.5)
    ov = [tag('JACK, 12')]
    if sg > 0.25: ov.append(st('TIMES A GOOSE: 0', t, d * 0.25, bg=(30, 120, 200), size=90))
    if sg > 0.6: ov.append(tag('CALLED MY TEACHER MUM', 430, dark=True, size=48))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_show(t, d, G):
    sg = t / d
    items = hall(t) + audience(t)
    items += mum_stage(t, dict(larm=(2.7, 0.5), rarm=(2.7, -0.5), jump=abs(math.sin(t * 5)) * 0.4))
    items += character(M(T(JX, 0, JZ), Ry(math.pi)), JACK, dict(mouth='flat', eyes='open'), t)
    c = dict(eye=(1.0, 10.5, 17.0), target=(-0.5, 3.6, -3.0), fov=50)
    ov = [tag('SCHOOL CHRISTMAS SHOW')]
    if sg > 0.5: ov.append(st('MUM SIGNED UP', t, d * 0.5, size=100))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)

def s_worm(t, d, G):
    sg = t / d
    items = hall(t) + audience(t)
    items += mum_stage(t, worm=True)
    c = dict(eye=(8.5, STAGE_Y + 5.5, -2.5), target=(-1.0, STAGE_Y + 1.2, -10.0), fov=50)
    ov = [tag('THE WORM')]
    if sg > 0.45: ov.append(st('SEQUIN ONESIE', t, d * 0.45, bg=(200, 80, 200), size=100))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)

def s_turn(t, d, G):
    sg = t / d
    n = 0 if sg < 0.12 else (6 if sg < 0.45 else 12)
    items = hall(t) + audience(t, n)
    items += mum_stage(t, worm=True)
    for i in range(12):
        if (n == 6 and i < 6) or (n == 12 and i >= 6):
            x, z = ROWS[i]
            items += puff(x, 3.5, z, (sg - (0.12 if i < 6 else 0.45)) / 0.2)
    head_goose = sg > 0.75
    items += g(-7.0, -4.5, 0.4, t, 1.0) if head_goose else character(M(T(-7.0, 0, -4.5), Ry(0.4)), HEAD, dict(mouth='shock', eyes='wide'), t)
    c = dict(eye=(0.0, 13.0, 18.0), target=(-1.0, 2.5, -1.0), fov=54)
    ov = []
    if sg > 0.12: ov.append(tag('FRONT ROW'))
    if sg > 0.45: ov.append(tag('BACK ROW', 430, dark=True))
    if head_goose: ov.append(st('THE HEADTEACHER', t, d * 0.75, size=86))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600, shake=0.25 if 0.12 < sg < 0.2 or 0.45 < sg < 0.53 else 0)

def s_only(t, d, G):
    sg = t / d
    items = hall(t) + audience(t, 12, angry=True)
    rng = random.Random(9)
    for i in range(14):
        x, z = rng.uniform(-12, 12), rng.uniform(-2, 13)
        if abs(x - JX) < 2.5 and abs(z - JZ) < 2.5: continue
        items += g(x, z, rng.uniform(0, 6.28), t + i, 0.85, run=0.6, angry=True)
    items += character(M(T(JX, 0, JZ), Ry(math.pi)), JACK, dict(mouth='flat', eyes='open', hyaw=0.3 * math.sin(t * 2)), t)
    c = dict(eye=(JX + 1.5, 9.0, JZ + 9.0), target=(JX - 1.0, 2.6, JZ - 4.0), fov=52)
    ov = [st('300 GEESE', t, 0.1, bg=(30, 30, 40), size=110, y=560, rot=0)]
    if sg > 0.5: ov.append(tag('ONLY HUMAN LEFT: ME', 330, dark=True))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)

def s_mic(t, d, G):
    sg = t / d
    items = hall(t) + audience(t, 12)
    if sg < 0.45:
        items += mum_stage(t, dict(rarm=(1.6, -0.2), rprop=mic_hand, mouth='grin', eyes='happy', talk=0.6))
        c = dict(eye=(-1.0, STAGE_Y + 5.0, -2.2), target=(-1.0, STAGE_Y + 3.6, -8.5), fov=44)
        ov = [tag('MUM GRABS THE MIC')]
    else:
        items += character(M(T(JX, 0, JZ), Ry(math.pi)), JACK, dict(mouth='shock', eyes='wide', hpitch=-0.1), t)
        c = dict(eye=(JX - 0.5, 8.0, JZ - 4.5), target=(JX, 4.0, JZ), fov=lerp(48, 40, ease((sg - 0.45) / 0.55)))
        ov = [(ui.label_tag('"MY BABY BOY JACKY WACKY"', bg=(250, 230, 250), fg=(120, 30, 120), size=58), 540, 420)]
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)

def s_honk(t, d, G):
    sg = t / d
    items = hall(t) + audience(t, 12)
    grow = ease(min(1, sg / 0.35))
    items += g(JX, JZ, math.pi, t, lerp(0.6, 2.6, grow), angry=False) + puff(JX, 4.0, JZ, sg / 0.3)
    items += mum_stage(t, dict(rarm=(2.7, -0.3), rprop=mic_hand, larm=(2.7, 0.4), jump=abs(math.sin(t * 6)) * 0.4))
    c = dict(eye=(JX - 5.0, 15.0, -7.0), target=(JX, 7.5, JZ), fov=60)
    ov = []
    if sg > 0.2: ov.append(st('HONK', t, d * 0.2, size=160, y=560, rot=0))
    if sg > 0.5: ov.append(tag('BIGGEST GOOSE IN HISTORY', 330, dark=True, size=52))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600, shake=0.3 if 0.2 < sg < 0.3 else 0)

def s_end(t, d, G):
    sg = t / d
    items = street(t, 50)
    items += g(1.8, 0.5, -0.4, t, 1.8)
    items += character(M(T(-2.2, 0, 1.0), Ry(0.4)), MUM, dict(mouth='grin', eyes='happy', larm=(2.6, 0.5), rarm=(1.4, -0.9)), t)
    c = frame_cam([(-2.2, 0, 1.0), (1.8, 0, 0.5)], (0.1, 0.1, 1), fov=42, margin=1.3, height=8.5)
    ov = [tag("MUM: 'WORTH IT'"), tag('DOING IT AGAIN NEXT YEAR', 430, dark=True, size=50)]
    if sg > 0.55: ov.append(st('WHAT TURNS YOU INTO A GOOSE?', t, d * 0.55, size=54))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, when you get embarrassed, you turn into a goose. [flat] For a whole minute.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.3, 'thud', 0.5), (d * 0.45, 'pop', 0.6)]),
    dict(say="[n] School photos are just geese. [flat] Every year. [n] The photographer has given up.", fn=s_photo, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'snap', 0.6), (d * 0.6, 'thud', 0.5)]),
    dict(say="[n] First dates last eleven seconds. [flat] Then it's two geese and a bill.", fn=s_date, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'pop', 0.6)]),
    dict(say="[n] Dad waved back at someone who wasn't waving at him. [flat] He's been a goose since Tuesday.", fn=s_dad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'sad_trombone', 0.4)]),
    dict(say="[n] The mayor tripped at the Christmas lights switch on. [flat] The town voted to keep the goose.", fn=s_mayor, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'thud', 0.5), (d * 0.6, 'cheer', 0.5)]),
    dict(say="[n] Me? I'm Jack. [flat] I've never been embarrassed. Not once. [n] Not even when I called my teacher Mum.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.25, 'thud', 0.5), (d * 0.6, 'scratch', 0.4)]),
    dict(say="[drama] But one day, it's the school Christmas show. [flat] And Mum signs up.", fn=s_show, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'boom', 0.6)]),
    dict(say="[n] She does the worm. [flat] In a sequin onesie.", fn=s_worm, music=1.2,
         sfx=lambda d, v: [(0.05, 'scratch', 0.5), (d * 0.45, 'ding', 0.5)]),
    dict(say="[up] The front row turns into geese. [n] Then the back row. [flat] Then the headteacher.", fn=s_turn, music=1.1,
         sfx=lambda d, v: [(d * 0.12, 'pop', 0.6), (d * 0.45, 'pop', 0.6), (d * 0.75, 'pop', 0.7)]),
    dict(say="[n] Three hundred geese. Honking. Flapping. On the chairs. [flat] And me. The only human left. [n] Totally calm.", fn=s_only, music=0.7,
         sfx=lambda d, v: [(0.05, 'buzz', 0.4), (d * 0.5, 'thud', 0.5)]),
    dict(say="[n] Then Mum grabs the microphone. [drama] This one's for my baby boy. Jacky Wacky.", fn=s_mic, music=0.3,
         sfx=lambda d, v: [(0.05, 'notif', 0.4), (d * 0.45, 'riser', 0.5)]),
    dict(say="[hype] Honk. [n] I'm a goose. [flat] The biggest goose this town has ever seen. [n] The size of a bus.", fn=s_honk, music=1.2,
         sfx=lambda d, v: [(d * 0.2, 'boom', 0.8), (d * 0.25, 'cheer', 0.5)]),
    dict(say="[n] Mum says it was worth it. [flat] She's doing it again next year. [q] In this town, what would turn you into a goose? [flat] Be honest.", fn=s_end, music=0.9, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'pop', 0.5)]),
]
