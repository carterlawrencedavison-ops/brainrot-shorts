"""Short 18 — Ollie soft launches his relationship. It's Patrick the rabbit."""
import math, functools
from PIL import Image, ImageDraw, ImageFilter
from common import *
from lib2 import *
from lib3 import *
import ui
from v3 import lounge, lounge_env, MUM
from v7 import pen, RB, KNEEL, SITF
from v8 import chair

OUTFILE = 'Short 18 - The Soft Launch.mp4'
HOOK = 'HE SOFT LAUNCHED HIS NEW PARTNER'
HOOK_BG = (150, 60, 90)
MUSIC = 'lofi'; BPM = 80; MUSIC_GAIN = 0.17
EXPRESSIVE = True; SEED = 180
CAP_FIX = {'twelve thousand': '12,000', 'Four hundred': '400', 'four hundred': '400', 'part one': 'part 1', 'part two': 'part 2', 'part three': 'part 3'}
HIGHLIGHT = ['patrick', 'patrick.', 'patrick,', 'him.', 'paws.', 'cabbage.', 'vegan?', 'serious.', 'wall.', 'ollie.', 'betrayed.', 'taken.', 'launch.']

OLLIE = dict(skin=SKIN, shirt=hexc('3fa3d9'), sleeve=hexc('3fa3d9'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), seed=1)
OLLIE_J = dict(OLLIE, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), stripe=WHITE)
RABBIT_COL = hexc('e9e4da')
OL = (-2.6, 0, 4)

def ollie(t, pose, pos=OL, yaw=math.pi / 2, st=OLLIE):
    return character(M(T(*pos), Ry(yaw)), st, pose, t)

def patrick(t, x=RB[0], z=RB[2], turn=math.pi / 2, hop=0.0, eat=0.0, jumper=False, y=0.0):
    out = rabbit(M(T(x, y, z), Ry(turn)), t, hop=hop, eat=eat, col=RABBIT_COL)
    if jumper:
        r = M(T(x, y, z), Ry(turn))
        out += [box(M(r, T(0, 0.95, -0.2), S(1.72, 1.2, 2.1)), hexc('c8283a'), 0, 0.3),
                box(M(r, T(0, 0.95, -0.2), S(1.76, 0.18, 2.14)), WHITE, 0, 0.05)]
    return out

def couch_scene(t, pose):
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    p = dict(lleg=-1.5, rleg=-1.5, jump=-0.15, rarm=(1.3, -0.2), larm=(0.3, 0), hpitch=0.25, rprop=phone_prop((0.9, 0.95, 1.0)))
    p.update(pose)
    items += character(M(T(1.2, 0, 1.4)), OLLIE, p, t)
    return items

def couch_cam(t, d, close=False):
    if close:
        return cam_lerp(((2.6, 6.4, 11), (1.2, 4.6, 1.4)), ((2.4, 6.3, 10), (1.2, 4.7, 1.4)), t / d, (42, 40))
    return cam_lerp(((3.5, 7.2, 16), (0.8, 4.0, 1.4)), ((3, 7.0, 14.5), (0.8, 4.1, 1.4)), t / d, (48, 46))

def side_cam(t, d, push=0.0):
    return cam_lerp(((-0.8, 6.0, 17), (-0.8, 2.4, 4)), ((-0.8, 5.6, 15.5 - push), (-0.8, 2.5, 4)), t / d, (46, 44))

# ---------- 2D story cards ----------
def story_frame(draw_photo, caption, likes=None, w=720, h=1000):
    img = ui.rounded(w, h, 36, (18, 18, 22, 255), (255, 255, 255, 255), 6)
    ph = Image.new('RGBA', (w - 60, h - 220), (40, 40, 48, 255))
    draw_photo(ph)
    mask = Image.new('L', ph.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, ph.size[0], ph.size[1]), 24, fill=255)
    img.paste(ph, (30, 110), mask)
    d = ImageDraw.Draw(img)
    d.ellipse((30, 28, 92, 90), fill=(63, 163, 217)); d.text((110, 38), 'ollie_', font=ui.font(40, 2), fill=WHITE_RGB)
    d.text((w - 150, 42), 'story', font=ui.font(32, 2), fill=(170, 170, 180))
    if caption:
        f = ui.font(64)
        tw = d.textlength(caption, font=f)
        d.rounded_rectangle(((w - tw) / 2 - 24, h - 330, (w + tw) / 2 + 24, h - 240), 18, fill=(255, 255, 255))
        d.text(((w - tw) / 2, h - 325), caption, font=f, fill=(20, 20, 20))
    if likes is not None:
        d.text((40, h - 90), f'{likes} likes', font=ui.font(48), fill=(255, 80, 110))
    return ui.drop_shadow(img)

WHITE_RGB = (255, 255, 255)

def mugs(ph):
    d = ImageDraw.Draw(ph); w, h = ph.size
    d.rectangle((0, h * 0.62, w, h), fill=(120, 80, 50))
    d.rectangle((0, 0, w, h * 0.62), fill=(60, 40, 40))
    for i, x in enumerate((w * 0.3, w * 0.62)):
        d.rounded_rectangle((x - 90, h * 0.45, x + 90, h * 0.7), 20, fill=[(230, 230, 235), (200, 60, 70)][i])
        d.ellipse((x - 85, h * 0.43, x + 85, h * 0.5), fill=(110, 70, 40))
        d.arc((x + 60, h * 0.5, x + 140, h * 0.64), -90, 90, fill=[(230, 230, 235), (200, 60, 70)][i], width=18)
    for i in range(14):
        d.ellipse((w * 0.2 + i * 33, h * 0.2 + (i % 3) * 30, w * 0.2 + i * 33 + 18, h * 0.2 + (i % 3) * 30 + 18), fill=(255, 210, 120))
    return ph

def paw(ph):
    d = ImageDraw.Draw(ph); w, h = ph.size
    d.rectangle((0, 0, w, h), fill=(150, 120, 100))
    d.rounded_rectangle((-60, h * 0.42, w * 0.55, h * 0.62), 60, fill=(242, 195, 139))
    d.ellipse((w * 0.42, h * 0.36, w * 0.86, h * 0.68), fill=(240, 236, 228))
    ph.paste(ph.filter(ImageFilter.GaussianBlur(26)))
    return ph

def dinner(ph):
    d = ImageDraw.Draw(ph); w, h = ph.size
    d.rectangle((0, 0, w, h), fill=(40, 22, 22))
    d.rectangle((0, h * 0.5, w, h), fill=(120, 30, 40))
    for x, food in ((w * 0.28, 'pasta'), (w * 0.72, 'cab')):
        d.ellipse((x - 120, h * 0.6, x + 120, h * 0.78), fill=(245, 245, 245))
        if food == 'pasta':
            d.ellipse((x - 70, h * 0.63, x + 70, h * 0.74), fill=(240, 200, 90))
            d.ellipse((x - 30, h * 0.65, x + 30, h * 0.7), fill=(200, 50, 40))
        else:
            d.ellipse((x - 65, h * 0.58, x + 65, h * 0.74), fill=(140, 200, 100))
            d.ellipse((x - 40, h * 0.61, x + 40, h * 0.71), fill=(180, 225, 140))
    d.rectangle((w * 0.48, h * 0.32, w * 0.52, h * 0.6), fill=(250, 245, 230))
    d.ellipse((w * 0.47, h * 0.24, w * 0.53, h * 0.33), fill=(255, 190, 60))
    return ph

@functools.lru_cache(maxsize=8)
def story(kind, likes=None):
    if kind == 1: return story_frame(mugs, 'him.', likes)
    if kind == 2: return story_frame(paw, 'my favourite', likes)
    return story_frame(dinner, 'date night', likes)

@functools.lru_cache(maxsize=4)
def photo_border(likes):
    w, h = 1080, 1920
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, w, 300), fill=(18, 18, 22, 255)); d.rectangle((0, 1500, w, h), fill=(18, 18, 22, 255))
    d.rectangle((0, 0, 40, h), fill=(18, 18, 22, 255)); d.rectangle((w - 40, 0, w, h), fill=(18, 18, 22, 255))
    d.ellipse((60, 190, 150, 280), fill=(63, 163, 217)); d.text((175, 205), 'ollie_', font=ui.font(52, 2), fill=WHITE_RGB)
    d.text((60, 1530), f'{likes} likes', font=ui.font(64), fill=(255, 80, 110))
    d.text((60, 1630), 'ollie_  christmas with my favourite', font=ui.font(44, 2), fill=WHITE_RGB)
    return img

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = couch_scene(t, dict(mouth='flat', eyes='tired' if sg < 0.7 else 'open'))
    ov = []
    for i, (txt, col) in enumerate([('blurry hands', (200, 120, 140)), ('two coffees', (120, 80, 50)), ('a mystery shoulder', (90, 110, 150))]):
        if sg > 0.18 + i * 0.16:
            ov.append((ui.label_tag(txt.upper(), bg=col, fg=(255, 255, 255), size=50), 540, 420 + i * 110))
    return dict(items=items, cam=couch_cam(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = couch_scene(t, dict(mouth='grin', eyes='happy' if sg > 0.6 else 'open'))
    ov = [(ui.label_tag('SOFT LAUNCH · PART 1', bg=(150, 60, 90), fg=(255, 255, 255), size=52), 540, 330),
          (story(1), 540, 860, 1.0, 0.82 * (1 + 0.15 * (1 - eout(min(1, t / 0.3)))))]
    return dict(items=items, cam=couch_cam(t, d, True), env=lounge_env(t), ov=ov, cap_y=1660, vig=0.4)

def s3(t, d, G):
    sg = t / d
    items = couch_scene(t, dict(mouth='grin', eyes='happy'))
    msgs = [('l', 'WHO IS IT??'), ('l', 'since when'), ('l', 'is it josh from work'), ('r', 'you will see x')]
    n = 1 + int(sg * 4.2)
    ov = [(ui.phone_chat('the lads', '¶'.join(f'{a}§{b}' for a, b in msgs[:min(4, n)])), 540, 560, 1.0, 0.88)]
    return dict(items=items, cam=couch_cam(t, d), env=lounge_env(t), ov=ov, cap_y=1660, shake=0.008)

def s4(t, d, G):
    sg = t / d
    items = lounge(t) + pen(t) + patrick(t, turn=-math.pi / 2)
    items += ollie(t, dict(KNEEL, mouth='grin', rarm=(1.1, -0.1), larm=(1.6, 0.2), lprop=phone_prop((0.9, 0.95, 1.0))))
    c = cam_lerp(((-0.8, 5.8, 18), (-0.8, 2.8, 4)), ((-0.8, 5.6, 16.5), (-0.8, 2.9, 4)), sg, (46, 44))
    ov = [(ui.label_tag('SOFT LAUNCH · PART 2', bg=(150, 60, 90), fg=(255, 255, 255), size=52), 540, 330)]
    if sg > 0.3: ov.append((story(2), 540, 860, 1.0, 0.8))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

def candle(x, y, z, t):
    return [cyl(M(T(x, y + 0.6, z), S(0.25, 1.2, 0.25)), hexc('f5efe0')),
            ball(M(T(x, y + 1.35 + 0.03 * math.sin(t * 20), z), S(0.2, 0.32, 0.2)), (1.0, 0.75, 0.25), 1.0)]

def dinner_scene(t, sg):
    items = lounge(t, tree=True, fire=True) + dining_table(0, 3, 4.6, 4)
    items += candle(0, 3.2, 3, t)
    items += [cyl(M(T(-1.3, 3.22, 3), S(1.5, 0.08, 1.5)), WHITE), cyl(M(T(-1.3, 3.35, 3), S(0.9, 0.2, 0.9)), hexc('f0c860')),
              cyl(M(T(1.3, 3.22, 3), S(1.5, 0.08, 1.5)), WHITE)] + cabbage(M(T(1.3, 3.7, 3), S(0.7)))
    items += chair(-3.1, 3, math.pi / 2) + chair(3.1, 3, -math.pi / 2)
    items += [box(M(T(3.1, 1.95, 3), S(1.8, 1.3, 1.8)), hexc('6b4430'))]
    items += patrick(t, x=3.1, z=3, y=2.6, turn=math.pi, eat=0.0)
    items += character(M(T(-3.1, 0, 3), Ry(math.pi / 2)), OLLIE, dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='grin', eyes='happy',
                       rarm=(1.2, -0.1), larm=(0.9, 0.1)), t)
    return items

def s5(t, d, G):
    sg = t / d
    items = dinner_scene(t, sg)
    c = cam_lerp(((0, 8.0, 21), (0, 3.8, 3)), ((0, 7.6, 19.5), (0, 3.9, 3)), sg, (50, 48))
    e = lounge_env(t, warm=0.6); e['lights'] = e['lights'] + [((0, 5, 3), (1.3, 0.8, 0.35), 9)]
    ov = [(ui.label_tag('SOFT LAUNCH · PART 3', bg=(150, 60, 90), fg=(255, 255, 255), size=52), 540, 330)]
    if sg > 0.7: ov.append((ui.stamp('"is she vegan??"', bg=(250, 250, 252), fg=(30, 30, 30), size=70, rot=3), 540, 520, 1.0, 1 + 0.2 * (1 - eout(min(1, (t - d * 0.7) / 0.25)))))
    return dict(items=items, cam=c, env=e, ov=ov, vig=0.45)

def s6(t, d, G):
    sg = t / d
    items = lounge(t) + character(M(T(0, 0, 3), Ry(0.2)), OLLIE, dict(rarm=(2.4, -1.0), rprop=phone_prop((0.3, 0.9, 0.4)), mouth='grin',
                                  talk=0.6 if sg > 0.45 else 0, eyes='open' if sg < 0.8 else 'wide', brows='up' if sg > 0.75 else None), t)
    c = cam_lerp(((1.8, 6.6, 15), (0, 4.4, 3)), ((1.5, 6.4, 13), (0, 4.6, 3)), sg, (44, 42))
    ov = [(ui.label_tag('INCOMING CALL · MUM', bg=(40, 160, 80), fg=(255, 255, 255), size=56), 540, 420)]
    if sg > 0.78: ov.append((ui.stamp("IT'S SERIOUS", bg=(200, 30, 40), size=90), 540, 560, 1.0, 1 + 0.25 * (1 - eout(min(1, (t - d * 0.78) / 0.2)))))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    items = lounge(t) + pen(t)
    items += patrick(t, x=-0.4, turn=math.pi, jumper=True)
    items += ollie(t, dict(KNEEL, mouth='grin', eyes='happy', larm=(2.5, 0.6), rarm=(0.6, -0.2)), pos=(-2.4, 0, 4.2), yaw=0.0, st=OLLIE_J)
    c = cam((-1.4, 4.2, 17.5), (-1.4, 3.0, 4), 40)
    flash = 0.8 if 0 < t - d * 0.12 < 0.12 else 0
    ov = [(photo_border(412 if sg > 0.4 else 0), 540, 960)] if sg > 0.12 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=flash, nocap=False, cap_y=1830)

def counter(n, label, col):
    return ui.label_tag(f'{label}  {n:,}', bg=col, fg=(255, 255, 255), size=50)

def s8(t, d, G):
    sg = t / d
    items = couch_scene(t, dict(mouth='flat' if sg > 0.65 else 'grin', eyes='wide' if sg > 0.65 else 'happy'))
    likes = int(400 * eout(min(1, sg / 0.3)))
    fans = int(12400 * ease(max(0, min(1, (sg - 0.3) / 0.4))))
    ov = [(counter(likes, 'LIKES', (220, 60, 90)), 540, 400)]
    if sg > 0.3: ov.append((counter(fans, "PATRICK'S FAN PAGE", (120, 80, 50)), 540, 520))
    if sg > 0.65: ov.append((counter(312, 'OLLIE', (60, 60, 70)), 540, 640))
    return dict(items=items, cam=couch_cam(t, d, True), env=lounge_env(t), ov=ov, cap_y=1660)

def s9(t, d, G):
    sg = t / d
    mumpos = (5.2, 0, 4)
    hopk = ease((sg - 0.35) / 0.35)
    x = lerp(RB[0], mumpos[0] - 2.2, hopk)
    hop = (hopk * 3) % 1 if 0 < hopk < 1 else 0
    turn = -math.pi / 2 if sg < 0.25 else math.pi / 2
    items = lounge(t) + pen(t) + patrick(t, x=x, turn=turn, hop=hop, eat=1.0 if sg > 0.75 else 0)
    items += character(M(T(*mumpos), Ry(-math.pi / 2)), MUM, dict(KNEEL, mouth='smile', eyes='happy' if sg > 0.7 else 'open',
                       rarm=(1.1, 0.1), rprop=lambda h: carrot(M(h, T(0, -0.2, 0.5), Rx(1.4)))), t)
    items += ollie(t, dict(KNEEL, mouth='shock' if sg > 0.55 else 'grin', eyes='wide' if sg > 0.55 else 'happy', larm=(1.0, 0.2), rarm=(1.0, -0.2)))
    c = cam_lerp(((1.2, 6.8, 21.5), (1.2, 2.8, 4)), ((1.2, 6.5, 20), (1.2, 2.9, 4)), sg, (50, 48))
    ov = [(ui.stamp('BETRAYED', bg=(60, 60, 70), size=100), 540, 470, 1.0, 1 + 0.25 * (1 - eout(min(1, (t - d * 0.8) / 0.2))))] if sg > 0.8 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    sg = t / d
    items = lounge(t) + pen(t) + patrick(t, turn=math.pi / 2, jumper=True)
    items += ollie(t, dict(KNEEL, rarm=(2.6 + 0.3 * math.sin(t * 9), -0.4), mouth='grin', eyes='happy'), st=OLLIE_J)
    c = cam_lerp(((-0.8, 5.4, 17), (-0.8, 2.8, 4)), ((-0.8, 5.2, 15.5), (-0.8, 2.9, 4)), sg, (46, 44))
    ov = [(ui.stamp("SORRY. PATRICK'S TAKEN", bg=(150, 60, 90), size=76), 540, 470, min(1, max(0, (sg - 0.55) / 0.08)))] if sg > 0.55 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Everyone on Ollie's feed is soft launching. [up] Blurry hands. Two coffees. A mystery shoulder. [n] So Ollie decides, [hype] it's his turn.", fn=s1,
         sfx=lambda d, v: [(d * (0.18 + i * 0.16), 'pop', 0.45) for i in range(3)]),
    dict(say="[n] Soft launch, part one. [up] Two hot chocolates by the fire. [n] Caption? [whisper] Him.", fn=s2, music=0.5,
         sfx=[(0.1, 'whoosh', 0.5)]),
    dict(say="[n] The group chat explodes. [fast] Who is it? Since when? [q] Is it Josh from work? [flat] It is not Josh from work.", fn=s3, music=0.9,
         sfx=lambda d, v: [(d * k / 4.2, 'notif', 0.6) for k in range(4)]),
    dict(say="[n] Soft launch, part two. [up] A blurry photo, holding hands. [q] Well. [flat] Holding paws. [n] Nobody notices.", fn=s4, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'whoosh', 0.5)]),
    dict(say="[n] Part three. A candlelit dinner for two. [up] One plate of pasta. [flat] One plate of raw cabbage. [q] The comments ask, is she vegan?", fn=s5,
         music=0.5, sfx=lambda d, v: [(d * 0.7, 'ding', 0.6)]),
    dict(say="[n] Then Mum rings. [q] When are we meeting them? [up] Christmas Day, Mum. [drama] It's serious.", fn=s6, music=0.6,
         sfx=lambda d, v: [(0.1, 'buzz', 0.5), (d * 0.78, 'boom', 0.7)]),
    dict(say="[n] Christmas morning. The hard launch. [hype] Matching jumpers. [n] Ollie, grinning. [flat] Patrick, facing the wall.", fn=s7,
         music=0.9, sfx=lambda d, v: [(d * 0.12, 'snap', 0.8), (d * 0.12, 'whoosh', 0.4)]),
    dict(say="[n] Four hundred likes. [up] Patrick gets his own fan account. [drama] It has more followers than Ollie. [flat] By about twelve thousand.", fn=s8, music=1.1,
         sfx=lambda d, v: [(d * 0.3, 'ding', 0.5), (d * 0.65, 'sad_trombone', 0.4)]),
    dict(say="[n] Then Mum finally meets Patrick. [up] She holds out a carrot, [hype] and Patrick hops straight to her! [sad] Ollie has never felt so betrayed.", fn=s9,
         music=1.0, sfx=lambda d, v: [(d * 0.4, 'pop', 0.4), (d * 0.5, 'pop', 0.4), (d * 0.6, 'pop', 0.4), (d * 0.8, 'boom', 0.6)]),
    dict(say="[q] Would you soft launch your pet? [n] Comment their name. [flat] Sorry ladies. Patrick's taken.", fn=s10, pad=1.4, music=1.0),
]
