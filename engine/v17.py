"""Short 17 — Pleccative numbers: a kid invents a number that's neither positive nor negative."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v8 import chair
from lib4 import notepad_hand

OUTFILE = 'Short 17 - Pleccative Numbers.mp4'
HOOK = 'HE INVENTED A NEW TYPE OF NUMBER'
HOOK_BG = (40, 90, 60)
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.13
EXPRESSIVE = True; SEED = 170
CAP_FIX = {'twenty two': '22', 'minus five': '-5', 'pleccative eight': 'pleccative 8', 'pleccative four': 'pleccative 4', 'Mr Hale': 'Mr Hale'}
HIGHLIGHT = ['pleccative', 'pleccative.', 'pleccatives', 'Neither.', 'thidroom.', 'thidroom', 'marks.', 'up.']

LEO = dict(skin=SKIN, shirt=hexc('2f4f8f'), sleeve=hexc('2f4f8f'), tie=hexc('c9a227'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), scale=0.8, seed=1)
HALE = dict(skin=SKIN2, shirt=hexc('e8e8e0'), sleeve=hexc('e8e8e0'), tie=hexc('7a2b3a'), pants=hexc('4a4a52'), hair=(hexc('3a2a1a'), 'flat'),
            glasses=hexc('222222'), beard=hexc('3a2a1a'), scale=1.1, seed=2)
HEAD = dict(skin=SKIN3, shirt=hexc('5a3a7a'), sleeve=hexc('5a3a7a'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'bun'), glasses=hexc('c9a227'), seed=3)
KIDCOL = ['b5413a', '3fae5a', 'e0a030', '7a4fa0', '3a8fb0', 'd06a9a', '8a6a4a', '4a7a3a']
HAIRS = [('111111', 'flat'), ('5c3317', 'curly'), ('d9a441', 'long'), ('3a2a1a', 'spiky'), ('8a3a1a', 'bun'), ('111111', 'curly')]
SKINS = [SKIN, SKIN2, SKIN3]

DESKS = [(x, z) for z in (-1.5, 3.5) for x in (-6.5, -2.2, 2.2, 6.5)]
LEO_I = 2

def kid_style(i):
    r = random.Random(i * 7)
    h = HAIRS[i % len(HAIRS)]
    return dict(skin=SKINS[i % 3], shirt=hexc('2f4f8f'), sleeve=hexc('2f4f8f'), tie=hexc('c9a227'), pants=hexc('3a3f4a'),
                hair=(hexc(h[0]), h[1]), scale=0.8, seed=10 + i)

def classroom(t):
    items = room(floor=hexc('9a8a6a'), wall=hexc('d8e2c8'), wall2=hexc('c8d4b6'), w=26, d=22, h=12)
    items += [box(M(T(0, 6.2, -10.6), S(13, 5.2, 0.2)), (0.97, 0.97, 0.98), 0.25, 0.04),
              box(M(T(0, 6.2, -10.7), S(13.6, 5.8, 0.15)), hexc('8a8a90')),
              box(M(T(0, 3.45, -10.3), S(13, 0.2, 0.6)), hexc('8a8a90'))]
    # teacher desk
    items += [box(M(T(-8, 1.6, -7), S(5, 0.3, 2.6)), hexc('7a5a3a')), box(M(T(-8, 0.8, -7), S(4.6, 1.5, 2.2)), hexc('6b4a33'))]
    # clock + posters
    items += [cyl(M(T(8, 9.5, -10.6), Rx(math.pi / 2), S(1.6, 0.2, 1.6)), WHITE), box(M(T(8, 9.5, -10.4), Rz(-t * 0.5), S(0.08, 0.6, 0.04)), (0.1, 0.1, 0.1))]
    for i, c in enumerate(['e85d5d', '5d8ae8', 'e8c35d']):
        items.append(box(M(T(-12.7, 6.5, -6 + i * 4.5), S(0.1, 2.6, 2.0)), hexc(c), 0.1, 0.02))
    for k, (x, z) in enumerate(DESKS):
        items += [box(M(T(x, 2.5, z - 1.4), S(3.0, 0.25, 2.0)), hexc('c8a070')),
                  box(M(T(x, 1.25, z - 1.4), S(2.6, 2.4, 1.6)), hexc('8a8a90'), 0, 0.05)]
        items += chair(x, z + 0.4, math.pi)
    return items

def class_env(t, warm=1.0):
    return env(INDOOR, sun_dir=(0.4, -1, -0.3), sun_col=(0.8, 0.8, 0.76), amb_sky=(0.58, 0.6, 0.6), amb_gnd=(0.3, 0.28, 0.24),
               shadow_center=(0, 2, 0), shadow_size=24)

SITK = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)

def kids(t, leo=None, others=None, skip=()):
    out = []
    for k, (x, z) in enumerate(DESKS):
        if k in skip: continue
        root = M(T(x, 0, z + 0.4), Ry(math.pi))
        if k == LEO_I:
            p = dict(SITK, mouth='smile'); p.update(leo or {})
            out += character(root, LEO, p, t)
        else:
            p = dict(SITK, mouth='flat', hyaw=0.15 * math.sin(t * 0.7 + k)); p.update((others or {}) if not callable(others) else others(k))
            out += character(root, kid_style(k), p, t)
    return out

def hale(t, pose=None, pos=(-4.5, -7.5), yaw=0.35):
    p = dict(mouth='flat'); p.update(pose or {})
    return character(M(T(pos[0], 0, pos[1]), Ry(yaw)), HALE, p, t)

# ---------- 2D boards ----------
@functools.lru_cache(maxsize=32)
def number_line(stage):
    w, h = 940, 620
    img = ui.rounded(w, h, 30, (250, 250, 252, 255), (40, 40, 40, 255), 8)
    d = ImageDraw.Draw(img)
    f = ui.font(44, 2); fb = ui.font(56)
    y = 430
    d.line((60, y, w - 60, y), fill=(30, 30, 30), width=8)
    for i, n in enumerate(range(-3, 4)):
        x = 110 + i * 120
        d.line((x, y - 18, x, y + 18), fill=(30, 30, 30), width=6)
        d.text((x - (22 if n < 0 else 12), y + 28), str(n), font=f, fill=(30, 30, 30))
    if stage >= 1:
        d.text((70, 300), 'NEGATIVE', font=fb, fill=(200, 40, 40))
        d.text((w - 360, 300), 'POSITIVE', font=fb, fill=(40, 130, 60))
    if stage >= 2:
        x0 = 470
        d.line((x0, y, x0, 120), fill=(60, 90, 220), width=10)
        d.polygon([(x0 - 30, 140), (x0 + 30, 140), (x0, 80)], fill=(60, 90, 220))
        d.text((x0 + 30, 70), 'PLECCATIVE', font=fb, fill=(60, 90, 220))
    return ui.drop_shadow(img)

@functools.lru_cache(maxsize=8)
def floorplan(stage):
    w, h = 900, 900
    img = ui.rounded(w, h, 30, (250, 250, 252, 255), (40, 40, 40, 255), 8)
    d = ImageDraw.Draw(img)
    f = ui.font(52)
    rooms = [((60, 60, 450, 450), 'BEDROOM', (232, 180, 180)), ((450, 60, 840, 450), 'BATHROOM', (180, 210, 235)),
             ((60, 450, 450, 840), 'LIVING\nROOM', (200, 230, 190)), ((450, 450, 840, 840), 'THIDROOM', (40, 30, 60))]
    for i, (r, name, col) in enumerate(rooms):
        if i > stage: break
        d.rectangle(r, fill=col, outline=(30, 30, 30), width=8)
        fc = (255, 230, 80) if i == 3 else (30, 30, 30)
        d.multiline_text(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), name, font=f, fill=fc, anchor='mm', align='center')
    return ui.drop_shadow(img)

@functools.lru_cache(maxsize=4)
def exam_paper(stage):
    w, h = 860, 1000
    img = ui.rounded(w, h, 20, (252, 252, 248, 255), (60, 60, 60, 255), 6)
    d = ImageDraw.Draw(img)
    d.text((50, 50), 'END OF YEAR MATHS EXAM', font=ui.font(48), fill=(30, 30, 30))
    d.text((50, 190), 'Q1. Is -5 positive or negative?', font=ui.font(40, 2), fill=(30, 30, 30))
    if stage >= 1:
        d.text((90, 290), 'pleccative', font=ui.font(80), fill=(40, 60, 200))
    if stage >= 2:
        d.line((560, 330, 620, 400), fill=(220, 30, 30), width=18); d.line((620, 400, 770, 230), fill=(220, 30, 30), width=18)
        d.text((380, 560), '100%', font=ui.font(180), fill=(220, 30, 30))
    return ui.drop_shadow(img)

def pop(t, t0, dur=0.22):
    if t < t0: return 0
    return 1 + 0.25 * (1 - eout(min(1, (t - t0) / dur)))

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    up = sg > 0.55
    items = classroom(t) + kids(t, leo=dict(rarm=(3.0, 0.1) if up else (0.3, 0), mouth='grin' if up else 'smile'))
    items += hale(t, dict(rarm=(2.2, -0.3), talk=0.6 if sg < 0.5 else 0, mouth='open' if sg < 0.5 else 'flat'))
    c = cam_lerp(((7, 8.5, -9.5), (-1.5, 3.4, 1.0)), ((6.2, 8.2, -9.0), (-1.5, 3.4, 0.5)), sg, (56, 54))
    ov = [(ui.label_tag('MATHS · PERIOD 3', bg=(20, 60, 40), fg=(255, 255, 255), size=52), 540, 600)]
    return dict(items=items, cam=c, env=class_env(t), ov=ov)

def leo_close(t, d, k=0.0):
    x, z = DESKS[LEO_I]
    return cam_lerp(((x - 0.6, 4.6, z - 6.0), (x, 4.2, z)), ((x - 0.4, 4.6, z - 5.0), (x, 4.3, z)), k, (40, 36))

def s2(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, leo=dict(rarm=(3.0, 0.1) if sg < 0.3 else (0.4, 0), mouth='grin', talk=0.6, brows='up'))
    sc = pop(t, d * 0.45)
    ov = [(ui.stamp('PLECCATIVE', bg=(60, 90, 220), size=96), 540, 470, 1.0, sc)] if sc else []
    return dict(items=items, cam=leo_close(t, d, sg), env=class_env(t), ov=ov)

def hale_close(t, d, pose, k=0.0):
    c = cam_lerp(((-1.6, 6.6, 1.0), (-4.5, 5.0, -7.5)), ((-2.0, 6.4, -0.5), (-4.5, 5.1, -7.5)), k, (44, 40))
    return classroom(t) + hale(t, pose), c

def s3(t, d, G):
    sg = t / d
    items, c = hale_close(t, d, dict(mouth='shock' if sg > 0.35 else 'flat', eyes='wide' if sg > 0.35 else 'open', brows='up', sweat=sg > 0.6), sg)
    ov = [(ui.stamp('???', bg=(30, 30, 30), size=110, rot=6), 540, 470, 1.0, pop(t, d * 0.35))] if sg > 0.35 else []
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1660, shake=0.015 if 0.35 < sg < 0.5 else 0)

def s4(t, d, G):
    sg = t / d
    walk = min(1, t / 1.6)
    x0, z0 = DESKS[LEO_I]
    px, pz = lerp(x0, 3.2, ease(walk)), lerp(z0 + 0.4, -8.2, ease(walk))
    pose = dict(walk=t * 2.4 if walk < 1 else 0, mouth='grin', talk=0.5) if walk < 1 else dict(rarm=(2.6, 0.2), mouth='grin', talk=0.6, hyaw=0.5)
    items = classroom(t) + kids(t, skip=(LEO_I,), others=lambda k: dict(hyaw=0.0))
    items += character(M(T(px, 0, pz), Ry(math.pi if walk < 1 else math.pi + 0.5)), LEO, pose, t)
    items += hale(t, dict(mouth='flat', eyes='wide'), pos=(-7.5, -7.6), yaw=0.6)
    c = cam_lerp(((2, 7.5, 7), (1, 5, -9)), ((1.5, 7, 4.5), (0.8, 5.5, -10)), sg, (54, 50))
    stage = 0 if sg < 0.3 else (1 if sg < 0.62 else 2)
    ov = [(number_line(stage), 540, 560, 1.0, 0.95)] if sg > 0.18 else []
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    sg = t / d
    def oth(k):
        nod = 0.25 * max(0, math.sin(t * 5 + k)) if sg > 0.2 else 0
        return dict(hpitch=nod, mouth='smile' if sg > 0.2 else 'flat', eyes='wide' if sg > 0.65 else 'open', brows='up' if sg > 0.65 else None)
    items = classroom(t) + kids(t, skip=(LEO_I,), others=oth)
    items += character(M(T(3.2, 0, -8.2), Ry(0.2)), LEO, dict(mouth='grin', talk=0.5 if sg > 0.65 else 0, larm=(0.3, 0), rarm=(1.0, -0.3)), t)
    items += hale(t, dict(mouth='flat', eyes='wide'), pos=(-7.5, -7.6), yaw=0.6)
    c = cam_lerp(((-1, 7.5, -9.5), (0.5, 3, 4)), ((-0.5, 7.2, -9.0), (0.5, 3.2, 3)), sg, (58, 56))
    ov = []
    if sg > 0.6: ov.append((ui.stamp('PLECCATIVE 4 + PLECCATIVE 4 = PLECCATIVE 8', bg=(60, 90, 220), size=52, rot=-3), 540, 470, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=class_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    stage = min(3, int(sg * 4.6))
    items = classroom(t) + kids(t, skip=(LEO_I,))
    items += character(M(T(3.2, 0, -8.2), Ry(0.2)), LEO, dict(mouth='grin', talk=0.6, rarm=(1.6, -0.4)), t)
    c = cam((1, 6.8, 2), (2.6, 5.2, -9), 44)
    ov = [(floorplan(stage), 540, 600, 1.0, 0.95 * (pop(t, d * 0.78) or 1) if stage == 3 else 0.95)]
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640, vig=0.3 + 0.3 * (stage == 3))

def s7(t, d, G):
    sg = t / d
    # inside the thidroom: dark void with floating question marks and glowing numbers
    items = [box(M(T(0, -0.5, 0), S(30, 1, 30)), (0.08, 0.06, 0.12))]
    rng = random.Random(3)
    for i in range(26):
        x, y, z = rng.uniform(-9, 9), rng.uniform(1, 12), rng.uniform(-12, 2)
        items.append(box(M(T(x, y + 0.3 * math.sin(t * 1.5 + i), z), Ry(t * 0.8 + i), Rx(i), S(0.7)), [(0.3, 0.45, 1.0), (1.0, 0.85, 0.3), (0.7, 0.3, 1.0)][i % 3], 1.0))
    items += character(M(T(0, 0, -1), Ry(0)), LEO, dict(walk=t * 1.6, mouth='grin', eyes='happy' if sg > 0.5 else 'open', larm=(0.6, 0.3), rarm=(0.6, -0.3)), t)
    c = cam_lerp(((0, 4, 9), (0, 3.4, -1)), ((2.5, 5, 7), (0, 3.6, -1)), sg, (50, 46))
    e = env(NIGHT, sun_col=(0.25, 0.2, 0.4), amb_sky=(0.2, 0.15, 0.32), amb_gnd=(0.1, 0.06, 0.16), sky_top=(0.04, 0.02, 0.08), sky_bot=(0.12, 0.06, 0.2),
            lights=[((0, 6, 2), (0.6, 0.5, 1.4), 16)], fog=(0.06, 0.03, 0.12), fog_d=0.03)
    ov = [(ui.label_tag('THE THIDROOM', bg=(20, 10, 40), fg=(255, 230, 80), size=64), 540, 420)]
    return dict(items=items, cam=c, env=e, ov=ov, vig=0.6)

def s8(t, d, G):
    sg = t / d
    walk = min(1, t / 1.5)
    hx, hz = lerp(11, 6.5, ease(walk)), -6.5
    items = classroom(t) + kids(t, skip=(LEO_I,), others=lambda k: dict(hyaw=0.7, mouth='shock' if sg > 0.4 else 'flat'))
    items += character(M(T(3.2, 0, -8.2), Ry(-0.5)), LEO, dict(mouth='flat' if sg < 0.6 else 'grin', eyes='wide' if sg < 0.6 else 'happy'), t)
    items += character(M(T(hx, 0, hz), Ry(-math.pi / 2 - 0.3)), HEAD, dict(walk=t * 2.2 if walk < 1 else 0, mouth='flat',
                       rarm=(1.3, -0.2) if sg > 0.55 else (0, 0), rprop=notepad_hand if sg > 0.55 else None), t)
    c = cam_lerp(((-3.5, 7.8, 5), (5.5, 4.4, -7.0)), ((-3.0, 7.6, 4), (5.5, 4.5, -7.0)), sg, (50, 48))
    ov = [(ui.label_tag('HEAD OF MATHS', bg=(90, 50, 130), fg=(255, 255, 255), size=52), 540, 420)] if sg > 0.15 else []
    return dict(items=items, cam=c, env=class_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    stage = 0 if sg < 0.4 else (1 if sg < 0.68 else 2)
    items = classroom(t) + kids(t, leo=dict(rarm=(1.1, -0.2), mouth='grin' if stage else 'flat', eyes='happy' if stage == 2 else 'open'))
    x, z = DESKS[LEO_I]
    c = cam((x - 1.5, 7.5, z - 5), (x, 3, z), 50)
    sc = pop(t, d * 0.68) if stage == 2 else 1
    ov = [(exam_paper(stage), 540, 640, 1.0, 0.95 * sc)]
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640, flash=0.35 if 0 < t - d * 0.68 < 0.12 else 0)

def s10(t, d, G):
    sg = t / d
    # Hale outside in the snow, searching houses with a torch for the thidroom
    items = snowy_street(t, with_party=False)
    items += character(M(T(lerp(-2, 2, sg), 0, 3), Ry(math.pi / 2 - 0.3)), HALE, dict(walk=t * 1.6, mouth='flat', eyes='wide', hyaw=0.4 * math.sin(t * 1.3),
                       rarm=(1.4, -0.1), rprop=lambda h: [cyl(M(h, T(0, -0.6, 0.6), Rx(math.pi / 2), S(0.35, 1.0, 0.35)), (0.2, 0.2, 0.2)),
                                                          ball(M(h, T(0, -0.6, 1.15), S(0.4)), (1, 0.95, 0.7), 1.0)]), t)
    c = cam_lerp(((5, 6, 18), (0, 4.6, 2)), ((4, 5.8, 16), (0.5, 4.6, 2)), sg, (46, 44))
    ov = [(ui.label_tag('MR HALE · EX-TEACHER', bg=(20, 20, 30), fg=(255, 210, 60), size=52), 540, 420)]
    return dict(items=items, cam=c, env=env(NIGHT, lights=street_lights()), ov=ov)

SHOTS = [
    dict(say="[n] In maths, Mr Hale asks the class, [q] is minus five positive or negative? [n] Leo puts his hand up. [drama] Neither.", fn=s1,
         sfx=lambda d, v: [(d * 0.55, 'pop', 0.5), (d - 0.6, 'boom', 0.6)]),
    dict(say="[hype] It's pleccative. [n] A brand new type of number. [flat] He made it up at lunch. [n] Between a sausage roll and a yoghurt.", fn=s2, music=0.3,
         sfx=lambda d, v: [(d * 0.1, 'ding', 0.6)]),
    dict(say="[n] Mr Hale has been teaching for twenty two years. [drama] He has never been this quiet.", fn=s3, music=0.0, pad=0.4),
    dict(say="[n] So Leo goes up to the board. [up] Negatives go left. Positives go right. [hype] And pleccatives? [punch] They go up.", fn=s4, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.5), (d * 0.62, 'whoosh', 0.6)]),
    dict(say="[n] The whole class is nodding. [up] Someone at the back asks, what's pleccative four plus pleccative four? [flat] Pleccative eight, obviously.", fn=s5,
         music=1.0, sfx=lambda d, v: [(d * 0.6, 'ding', 0.6)]),
    dict(say="[n] Then Leo explains rooms. [up] Bedroom. Bathroom. Living room. [drama] And the thidroom.", fn=s6, music=0.5,
         sfx=lambda d, v: [(d * k / 4.6, 'pop', 0.45) for k in range(1, 4)] + [(d * 0.78, 'boom', 0.7)]),
    dict(say="[whisper] Nobody knows what's in the thidroom. [n] Leo says that's where the pleccative numbers live.", fn=s7, music=0.0, pad=0.4,
         sfx=[(0.1, 'whoosh', 0.5)]),
    dict(say="[n] Then the head of maths walks in. [q] Is he in trouble? [n] No. [up] She's taking notes.", fn=s8, music=0.8,
         sfx=[(0.2, 'door', 0.6)]),
    dict(say="[n] End of year exam. Question one. [q] Is minus five positive or negative? [n] Leo writes, [hype] pleccative. [punch] Full marks.", fn=s9,
         music=1.0, sfx=lambda d, v: [(d * 0.4, 'snap', 0.5), (d * 0.68, 'ding', 0.8), (d * 0.68, 'boom', 0.5)]),
    dict(say="[n] Mr Hale quit teaching. He's still out there, [drama] looking for the thidroom. [up] Comment your favourite pleccative number.", fn=s10, pad=1.4, music=0.9),
]
