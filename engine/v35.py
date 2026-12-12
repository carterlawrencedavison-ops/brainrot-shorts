"""Short 35 — 'Wait, let me wipe the lens' reveal: Dad's Christmas lights vs next door. YOU CHOOSE: help him, or pull the plug?"""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v3 import DAD, MUM
from v19 import pop

OUTFILE = 'Short 35 - Dads Christmas Lights.mp4'
HOOK = 'DAD VS NEXT DOOR: CHRISTMAS LIGHTS'
HOOK_BG = (230, 170, 40)
MUSIC = 'xmas'; BPM = 116; MUSIC_GAIN = 0.15
EXPRESSIVE = True; VOICE = 'happy'; SEED = 350; HANDHELD = True; GRADE = True
CAP_FIX = {'nine P M': '9 PM', 'forty thousand': '40,000', 'Forty thousand': '40,000', 'two hundred': '200', 'Two hundred': '200'}
HIGHLIGHT = ['lens.', 'lights', 'lights.', 'brighter.', 'plug?', 'him,', 'space.', 'blackout.', 'street.', 'news.', 'a,', 'b,', 'dad', 'dad.']

YOU = dict(skin=SKIN, shirt=hexc('3a8fb0'), sleeve=hexc('3a8fb0'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), hat=('beanie', hexc('c8283a')), scale=0.85, seed=351)
DAD_C = dict(DAD, jacket=hexc('2b3a5a'), hat=('beanie', hexc('2e8b3a')))
NEIGH = dict(skin=SKIN2, shirt=hexc('7a2b3a'), sleeve=hexc('7a2b3a'), pants=hexc('2b2f3a'), hair=(hexc('a0a0a0'), 'flat'), beard=hexc('a0a0a0'), seed=352)
OURS = (-8.5, -14)
THEIRS = (8.5, -14)
COLS = [(1, .15, .15), (.15, 1, .3), (1, .8, .15), (.25, .5, 1), (1, .3, .8)]

def house(x, z, col, win=True):
    out = building(x, z, 13, 9, 9, col, night=win, seed=int(abs(x)), door=True)
    out += [box(M(T(x, 9.7, z), Ry(0), S(13.6, 1.4, 9.6)), (0.95, 0.96, 1.0))]
    return out

def lights(x, z, t, n, on=1.0, flicker=0.0, seed=0):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        side = rng.random()
        if side < 0.55:
            px, py, pz = x + rng.uniform(-6.4, 6.4), rng.uniform(0.5, 10.2), z + 4.65
        elif side < 0.8:
            px, py, pz = x + rng.uniform(-6.4, 6.4), 10.3 + rng.uniform(0, 0.8), z + rng.uniform(-4.6, 4.6)
        else:
            px, py, pz = x + rng.uniform(-9, 9), rng.uniform(0.3, 2.5), z + rng.uniform(5.5, 9)
        c = COLS[(i + int(t * 3)) % 5]
        e = on * (0.6 + 0.4 * math.sin(t * 6 + i)) * (1 if rng.random() > flicker else 0)
        out.append(ball(M(T(px, py, pz), S(0.3)), c if e > 0.05 else (0.2, 0.2, 0.22), e))
    return out

def reindeer(x, z, s=1.0, on=1.0):
    m = M(T(x, 0, z), S(s))
    c = (1, 1, 0.9)
    return [box(M(m, T(0, 1.6, 0), S(2.2, 0.8, 0.8)), c, 0.8 * on, 0), box(M(m, T(1.2, 2.3, 0), S(0.6, 0.9, 0.5)), c, 0.8 * on, 0)] + \
           [box(M(m, T(sx, 0.6, sz), S(0.15, 1.2, 0.15)), c, 0.8 * on, 0) for sx in (-0.8, 0.8) for sz in (-0.3, 0.3)]

def street(t, ours=40, theirs=120, on=1.0, theirs_on=1.0, flicker=0.0, extra=None, win=True):
    items = ground(hexc('dfe6f0')) + road(-2, 300, 8, snowy=True)
    items += house(*OURS, hexc('8c5a4a'), win) + house(*THEIRS, hexc('6b7a8f'), win)
    items += lights(*OURS, t, ours, on, flicker, seed=1) + lights(*THEIRS, t, theirs, theirs_on, 0, seed=2)
    items += reindeer(THEIRS[0] - 4, THEIRS[1] + 7.5, 1.2, theirs_on) + reindeer(THEIRS[0] + 3, THEIRS[1] + 7.5, 1.2, theirs_on)
    items += snow(t, (0, 0, -6), 100, 30)
    return items

def night(glow=1.0):
    L = [((OURS[0], 6, OURS[1] + 7), (1.0 * glow, 0.8 * glow, 0.5 * glow), 18), ((THEIRS[0], 6, THEIRS[1] + 7), (0.9, 0.7, 1.0), 18)]
    return env(NIGHT, lights=L)

def wipe_ov(t, t0, d=0.6):
    """A thumb smearing across the lens, then clearing (the 'let me wipe the lens' reveal)."""
    k = (t - t0) / d
    if k < 0 or k > 1: return []
    from PIL import Image, ImageDraw, ImageFilter
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    x = int(-300 + k * 1700)
    dr.ellipse((x - 420, 500, x + 420, 1500), fill=(220, 170, 140, 210))
    img = img.filter(ImageFilter.GaussianBlur(60))
    return [(img, 540, 960)]

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = street(t, ours=40, theirs=160)
    items += character(M(T(OURS[0] + 1, 0, OURS[1] + 9)), DAD_C, dict(mouth='flat', brows='angry', hyaw=0.9), t)
    c = frame_cam([(OURS[0], 0, OURS[1]), (THEIRS[0], 0, THEIRS[1])], (0, 0.18, 1), fov=46, margin=1.05, height=11)
    ov = [(ui.label_tag('OUR HOUSE', bg=(20, 20, 30), fg=(255, 210, 60), size=48), 300, 560), (ui.label_tag('NEXT DOOR', bg=(20, 20, 30), fg=(255, 210, 60), size=48), 780, 560)]
    return dict(items=items, cam=c, env=night(), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = street(t, ours=int(40 + 160 * ease(min(1, sg / 0.8))), theirs=160)
    items += character(M(T(OURS[0] - 3, 0, OURS[1] + 8), Ry(math.pi)), DAD_C, dict(walk=t * 3, rarm=(2.4, -0.2), mouth='grin', brows='angry',
                       rprop=lambda h: [box(M(h, T(0, -0.3, 0.5), S(0.15, 0.15, 1.8)), (0.2, 0.9, 0.3), 0.6)]), t)
    c = frame_cam([(OURS[0], 0, OURS[1])], (0.25, 0.2, 1), fov=46, margin=1.25, height=11)
    ov = [(ui.label_tag(f'BULBS: {int(200 * ease(min(1, sg / 0.8))):,}', bg=(230, 170, 40), fg=(20, 20, 20), size=60), 540, 420)]
    return dict(items=items, cam=c, env=night(), ov=ov)

def s3(t, d, G):
    sg = t / d
    items = street(t, ours=220, theirs=160)
    items += character(M(T(OURS[0] + 2, 0, OURS[1] + 9.5), Ry(0.3)), DAD_C, dict(mouth='grin', eyes='happy', rarm=(1.4, -0.2),
                       rprop=lambda h: [box(M(h, T(0, -0.3, 0.5), S(0.8, 0.5, 0.5)), (0.85, 0.15, 0.15), 0.3)]), t)
    items += character(M(T(OURS[0] - 1.5, 0, OURS[1] + 10.5), Ry(0.6)), YOU, dict(mouth='shock', eyes='wide'), t)
    c = frame_cam([(OURS[0], 0, OURS[1] + 10)], (0.15, 0.25, 1), fov=42, margin=1.5, height=6)
    ov = [C.choice_ov(t, d, 'Dad wants MORE lights. Do you...', 'Help him', 'Pull the plug')]
    return dict(items=items, cam=c, env=night(), ov=ov, vig=0.4, cap_y=1720)

def s4(t, d, G):
    sg = t / d
    k = ease(min(1, sg / 0.6))
    items = street(t, ours=int(220 + 280 * k), theirs=160)
    c = cam_lerp(((OURS[0], 8, OURS[1] + 30), (OURS[0], 6, OURS[1])), ((OURS[0], 120, OURS[1] + 40), (OURS[0], 0, OURS[1])), ease(max(0, (sg - 0.45) / 0.55)), (50, 40))
    ov = [C.banner_ov(t, 'A', 'You helped him')] + wipe_ov(t, d * 0.05)
    if sg > 0.75: ov.append((ui.stamp('VISIBLE FROM SPACE', bg=(230, 170, 40), fg=(20, 20, 20), size=86), 540, 520, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=night(1.6), ov=ov)

def s5(t, d, G):
    sg = t / d
    off = sg > 0.35
    back = sg > 0.7
    items = street(t, ours=220, theirs=160, on=0.0 if (off and not back) else 1.0)
    items += [box(M(T(OURS[0] + 5, 1.0, OURS[1] + 4.8), S(1.0, 1.0, 0.3)), (0.85, 0.85, 0.85))]
    items += character(M(T(OURS[0] + 5, 0, OURS[1] + 6.5), Ry(math.pi)), YOU, dict(rarm=(1.6, -0.1), mouth='grin'), t)
    if back:
        items += character(M(T(OURS[0] + 2, 0, OURS[1] + 7.5), Ry(math.pi - 0.5)), DAD_C, dict(rarm=(1.8, -0.1), mouth='grin', brows='angry'), t)
    c = frame_cam([(OURS[0], 0, OURS[1] + 5)], (0.35, 0.3, 1), fov=46, margin=1.4, height=8)
    ov = [C.banner_ov(t, 'B', 'You pulled the plug')]
    if back: ov.append((ui.stamp('DAD PLUGGED IT BACK IN', bg=(200, 40, 50), size=70), 540, 520, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=night(0.0 if (off and not back) else 1.0), ov=ov)

def s6(t, d, G):
    sg = t / d
    k = ease(min(1, sg / 0.4))
    items = street(t, ours=500, theirs=160, theirs_on=1.0)
    items += character(M(T(OURS[0] + 3, 0, OURS[1] + 9)), DAD_C, dict(larm=(2.7, 0.3), rarm=(2.7, -0.3), mouth='grin', eyes='happy'), t)
    items += character(M(T(THEIRS[0] - 3, 0, THEIRS[1] + 9), Ry(-0.4)), NEIGH, dict(mouth='shock' if sg > 0.5 else 'flat', eyes='wide', brows='up'), t)
    c = frame_cam([(OURS[0], 0, OURS[1]), (THEIRS[0], 0, THEIRS[1])], (0, 0.18, 1), fov=46, margin=1.05, height=11)
    ov = [(ui.label_tag('500 vs 160', bg=(20, 20, 30), fg=(255, 210, 60), size=72), 540, 420)]
    if sg > 0.5: ov.append((ui.stamp('DAD WINS', bg=(230, 170, 40), fg=(20, 20, 20), size=110), 540, 560, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=night(1.6), ov=ov)

def s7(t, d, G):
    sg = t / d
    out = sg > 0.35
    items = street(t, ours=500, theirs=160, on=0.0 if out else 1.0, theirs_on=0.0 if out else 1.0, flicker=0.6 if 0.25 < sg < 0.35 else 0, win=not out)
    c = cam_lerp(((0, 14, 36), (0, 5, -10)), ((0, 18, 44), (0, 5, -10)), sg, (50, 54))
    e = night(0.0 if out else 1.6)
    if out: e = env(NIGHT, sun_col=(0.05, 0.06, 0.1), amb_sky=(0.07, 0.08, 0.14), amb_gnd=(0.03, 0.03, 0.05), lights=[])
    ov = [(ui.stamp('BLACKOUT', bg=(20, 20, 30), fg=(255, 210, 60), size=120), 540, 500, 1.0, pop(t, d * 0.35))] if out else []
    return dict(items=items, cam=c, env=e, ov=ov, flash=0.6 if 0.33 < sg < 0.36 else 0, vig=0.6 if out else 0.3)

def s8(t, d, G):
    sg = t / d
    items = street(t, ours=500, theirs=0, on=1.0)
    items += character(M(T(OURS[0] + 2, 0, OURS[1] + 9)), DAD_C, dict(mouth='grin', eyes='happy', talk=0.7, larm=(1.2, 0.4)), t)
    items += [box(M(T(OURS[0] + 2, 0.08, OURS[1] + 12.5), S(4, 0.15, 3)), (0.2, 0.2, 0.22))]
    c = frame_cam([(OURS[0] + 2, 0, OURS[1] + 9)], (0.1, 0.18, 1), fov=40, margin=1.5)
    ov = [(ui.label_tag('LOCAL NEWS · LIVE', bg=(200, 30, 40), fg=(255, 255, 255), size=56), 540, 300),
          (ui.label_tag('"I REGRET NOTHING"', bg=(250, 250, 252), fg=(20, 20, 20), size=60), 540, 1450)]
    return dict(items=items, cam=c, env=night(1.6), ov=ov)

def s9(t, d, G):
    items = street(t, ours=500, theirs=160)
    items += character(M(T(OURS[0] + 2, 0, OURS[1] + 9)), DAD_C, dict(mouth='grin', eyes='happy'), t)
    c = frame_cam([(OURS[0], 0, OURS[1])], (0.2, 0.2, 1), fov=46, margin=1.3, height=11)
    ov = [(C.choice_card('Help Dad or pull the plug? Comment below', 'Help him', 'Pull the plug', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=night(1.6), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] Every year, Dad tries to beat next door's Christmas lights. [up] Every year, next door wins. [flat] They've got light up reindeer. [n] Dad hates the reindeer.", fn=s1,
         sfx=[(0.2, 'whoosh', 0.4)]),
    dict(say="[n] This year, Dad's had enough. [fast] He orders two hundred more bulbs. [hype] Then two hundred more.", fn=s2, music=0.9,
         sfx=lambda d, v: [(d * k / 5, 'pop', 0.3) for k in range(1, 5)]),
    dict(say="[n] He's still not happy. [up] He's found another box. [flat] It's labelled, extra. [q] So, do you help him, [up] or pull the plug before the fuse box explodes? [fast] Three, two, one.", fn=s3, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)]),
    dict(say="[n] If you picked A, [up] wait, let me wipe the lens. [hype] Forty thousand lights. [n] Our house is visible from space.", fn=s4, music=1.2,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.75, 'boom', 0.8)]),
    dict(say="[n] If you picked B, [flat] you pull the plug. [n] Everything goes dark. [drama] Five seconds later, Dad plugs it back in. [flat] He's not even mad.", fn=s5,
         music=0.6, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.35, 'power_down', 0.8), (d * 0.7, 'ding', 0.6)]),
    dict(say="[n] So, Dad wins. [hype] For the first time ever, he wins. [n] Next door just stands there. [flat] He drops his mince pie.", fn=s6, music=1.1,
         sfx=lambda d, v: [(d * 0.5, 'cheer', 0.7)]),
    dict(say="[n] Then, at nine P M, [drama] the whole street goes black. [whisper] Every house. [flat] Including next door's reindeer. [n] Somewhere, a fuse box gave up.", fn=s7, music=0.0,
         sfx=lambda d, v: [(d * 0.34, 'power_down', 1.0)]),
    dict(say="[n] Now Dad's on the local news. [up] They asked if he had any regrets. [hype] He said, no. [n] Next door is moving house.", fn=s8, music=0.9),
    dict(say="[q] Help him, or pull the plug? [n] Comment A or B. [flat] Dad's already ordering more bulbs.", fn=s9, pad=2.4, music=1.0),
]
