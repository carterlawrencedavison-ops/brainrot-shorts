"""Short 19 — Rock paper scissors for the last roast potato."""
import math, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
from lib3 import *
import ui
from v3 import lounge, lounge_env, MUM, NAN
from v8 import chair, ELLA, BRO, DAD

OUTFILE = 'Short 19 - The Last Roast Potato.mp4'
HOOK = 'ONE ROAST POTATO LEFT…'
HOOK_BG = (200, 130, 40)
MUSIC = 'xmas'; BPM = 110; MUSIC_GAIN = 0.15
EXPRESSIVE = True; SEED = 190
CAP_FIX = {'nineteen sixty eight': '1968', 'Forty minutes': '40 minutes'}
HIGHLIGHT = ['one.', 'potato.', 'potato', 'shoot!', 'cries.', 'scissors.', 'paper.', 'rock.', 'again!', 'nervous.', 'patrick', 'dad.', '1968.']

SITC = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
SEATS = dict(dad=(-5.4, 0.0, math.pi / 2), ella=(-2.0, 4.3, math.pi), nan=(2.0, 4.3, math.pi), mum=(-2.0, -4.3, 0.0), bro=(2.0, -4.3, 0.0))
CAST = dict(dad=DAD, ella=ELLA, nan=NAN, mum=MUM, bro=BRO)
POT = (0.0, 3.55, 0.0)

def potato(m, glow=0.0):
    return [box(M(m, Ry(0.4), S(0.62, 0.48, 0.52)), hexc('e8b04a'), 0.15 + glow, 0.4),
            box(M(m, T(0.07, 0.15, 0.03), Ry(0.4), S(0.38, 0.2, 0.34)), hexc('f5cf6a'), 0.2 + glow, 0.3)]

def table_spread(t, pot=True, glow=0.0, eaten=0.0):
    out = dining_table(0, 0)
    for x, z in ((-1.6, 1.4), (1.6, 1.4), (-1.6, -1.4), (1.6, -1.4), (-3.2, 0)):
        out.append(cyl(M(T(x, 3.22, z), S(1.3, 0.08, 1.3)), WHITE))
    out += [cyl(M(T(0, 3.25, 0), S(2.0, 0.1, 2.0)), hexc('e8e0d0'))]
    out += [box(M(T(2.4, 3.3, 0.2), S(1.2, 0.3, 0.8)), hexc('8a5a2a'), 0, 0.3)]  # empty gravy boat
    if pot:
        s = 1 - eaten
        if s > 0.05:
            out += potato(M(T(*POT), S(s)), glow)
    if glow > 0:
        for i in range(6):
            a = t * 1.5 + i * math.pi / 3
            out.append(box(M(T(POT[0] + 0.9 * math.cos(a), POT[1] + 0.6 + 0.2 * math.sin(t * 3 + i), POT[2] + 0.9 * math.sin(a)), S(0.12)), (1, 0.9, 0.5), 1.0))
    return out

def family(t, poses=None, skip=()):
    poses = poses or {}
    items = []
    for k, (x, z, yaw) in SEATS.items():
        items += chair(x, z, yaw)
        if k in skip: continue
        p = dict(SITC, mouth='smile'); p.update(poses.get(k, {}))
        items += character(M(T(x, 0, z), Ry(yaw)), CAST[k], p, t)
    return items

def scene(t, poses=None, glow=0.0, eaten=0.0, pot=True):
    return lounge(t) + table_spread(t, pot, glow, eaten) + family(t, poses)

def seat_cam(k, dist=6.5, h=5.2, side=0.0, fov=40):
    x, z, yaw = SEATS[k]
    fx, fz = math.sin(yaw), math.cos(yaw)
    rx, rz = fz, -fx
    return dict(eye=(x + fx * dist + rx * side, h, z + fz * dist + rz * side), target=(x, 4.4, z), fov=fov)

def wide(t, d, k0=0.0):
    return cam_lerp(((9, 11, 13), (0, 3.2, 0)), ((8, 10.5, 11.5), (0, 3.3, 0)), t / d, (50, 48))

def pop(t, t0, dur=0.22):
    return 1 + 0.25 * (1 - eout(min(1, max(0, t - t0) / dur)))

@functools.lru_cache(maxsize=32)
def duel(a, b, na, nb):
    cols = dict(ROCK=(120, 120, 130), PAPER=(240, 240, 235), SCISSORS=(220, 60, 70))
    w, h = 960, 380
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, (word, who) in enumerate(((a, na), (b, nb))):
        x0 = 20 + i * 500
        d.rounded_rectangle((x0, 60, x0 + 420, 320), 30, fill=cols[word] + (255,), outline=(255, 255, 255, 255), width=8)
        f = ui.font(64 if word != 'SCISSORS' else 54)
        tw = d.textlength(word, font=f)
        fc = (20, 20, 20) if word == 'PAPER' else (255, 255, 255)
        d.text((x0 + 210 - tw / 2, 150), word, font=f, fill=fc)
        fw = ui.font(40, 2); tw = d.textlength(who, font=fw)
        d.rounded_rectangle((x0 + 210 - tw / 2 - 20, 10, x0 + 210 + tw / 2 + 20, 70), 20, fill=(20, 20, 30, 255))
        d.text((x0 + 210 - tw / 2, 16), who, font=fw, fill=(255, 255, 255))
    d.text((w / 2 - 34, 150), 'VS', font=ui.font(60), fill=(255, 210, 60))
    return ui.drop_shadow(img)

@functools.lru_cache(maxsize=4)
def bracket(stage):
    w, h = 900, 760
    img = ui.rounded(w, h, 30, (250, 250, 245, 255), (40, 40, 40, 255), 8)
    d = ImageDraw.Draw(img)
    d.text((40, 30), 'THE POTATO CUP', font=ui.font(64), fill=(200, 60, 40))
    f = ui.font(40, 2)
    names = [('MUM', 120), ('BROTHER', 220), ('DAD', 420), ('NAN', 520)]
    for n, y in names:
        d.rectangle((40, y + 150, 300, y + 205), outline=(30, 30, 30), width=5)
        d.text((56, y + 157), n, font=f, fill=(30, 30, 30))
    for y0, y1, win in ((120, 220, 'MUM'), (420, 520, 'NAN')):
        ym = (y0 + y1) / 2 + 178
        d.line((300, y0 + 178, 360, y0 + 178, 360, y1 + 178, 300, y1 + 178), fill=(30, 30, 30), width=5)
        d.line((360, ym, 420, ym), fill=(30, 30, 30), width=5)
        d.rectangle((420, ym - 28, 650, ym + 28), outline=(30, 30, 30), width=5, fill=(255, 235, 160))
        d.text((436, ym - 22), win, font=f, fill=(30, 30, 30))
    d.line((650, 348, 710, 348, 710, 648, 650, 648), fill=(30, 30, 30), width=5)
    d.line((710, 498, 740, 498), fill=(30, 30, 30), width=5)
    d.rectangle((740, 470, 870, 526), outline=(200, 60, 40), width=6)
    d.text((770, 476), '?', font=ui.font(44), fill=(200, 60, 40))
    return ui.drop_shadow(img)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    full = dict(mouth='pant', eyes='tired', hpitch=-0.15)
    items = scene(t, {k: dict(full, mouth='pant' if sg < 0.45 else 'open', eyes='tired' if sg < 0.45 else 'wide') for k in SEATS}, glow=0.6 if sg > 0.45 else 0)
    if sg < 0.45:
        c = wide(t, d)
    else:
        k = ease((sg - 0.45) / 0.4)
        c = dict(eye=(lerp(4, 2.0, k), lerp(7, 5.0, k), lerp(5, 2.6, k)), target=POT, fov=lerp(46, 34, k))
    ov = [(ui.stamp('THE LAST ONE', bg=(200, 130, 40), size=90), 540, 470, 1.0, pop(t, d * 0.75))] if sg > 0.75 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.3 if sg > 0.45 else 0)

def s2(t, d, G):
    sg = t / d
    reach = sg < 0.3
    slap = 0.3 <= sg < 0.45
    poses = dict(dad=dict(rarm=(1.6 if reach else 0.6, 0.3), mouth='grin' if reach else 'shock', eyes='open' if reach else 'wide'),
                 nan=dict(rarm=(2.2 if slap else 0.8, -0.6 if slap else -0.1), mouth='flat', brows='angry', talk=0.6 if sg > 0.45 else 0),
                 mum=dict(mouth='shock' if sg > 0.3 else 'smile'), bro=dict(mouth='grin'), ella=dict(eyes='wide'))
    items = scene(t, poses, glow=0.3)
    c = cam_lerp(((-1.7, 11.0, -10.3), (-1.7, 3.8, 2.0)), ((-1.7, 10.6, -10.0), (-1.7, 3.9, 2.0)), sg, (62, 58))
    ov = []
    if slap: ov.append((ui.stamp('SLAP', bg=(220, 40, 40), size=110, rot=-8), 540, 520, 1.0, pop(t, d * 0.3)))
    if sg > 0.72: ov.append((ui.stamp('ROCK · PAPER · SCISSORS', bg=(40, 40, 60), size=72), 540, 470, 1.0, pop(t, d * 0.72)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.03 if 0.3 < sg < 0.36 else 0)

def pump(t, t0):
    """arm pumping for 'rock paper scissors' chant."""
    if t < t0: return (1.0, 0.0)
    ph = (t - t0) * 4.5
    return (1.0 + 0.6 * abs(math.sin(ph * math.pi / 2)) if ph < 3 else 1.3, 0.0)

def s3(t, d, G):
    sg = t / d
    shoot = sg > 0.7
    poses = dict(mum=dict(rarm=pump(t, d * 0.25), mouth='grin', brows='angry'), bro=dict(rarm=pump(t, d * 0.25), mouth='grin', brows='angry'),
                 dad=dict(mouth='open', eyes='wide'), nan=dict(mouth='flat'), ella=dict(mouth='open'))
    items = scene(t, poses, glow=0.2)
    c = cam_lerp(((0, 7.6, 12), (0, 4.3, -4.3)), ((0, 7.4, 10.5), (0, 4.4, -4.3)), sg, (42, 40))
    ov = [(ui.label_tag('ROUND 1', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 380)]
    if shoot: ov.append((duel('ROCK', 'SCISSORS', 'MUM', 'BROTHER'), 540, 640, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=0.4 if 0 < t - d * 0.7 < 0.1 else 0)

def s4(t, d, G):
    sg = t / d
    k = 0 if sg < 0.35 else (1 if sg < 0.68 else 2)
    poses = dict(bro=dict(mouth=['open', 'open', 'sad'][k], brows='angry' if k < 2 else 'sad', talk=0.6 if k < 2 else 0, tear=k == 2, rarm=(2.4, 0.3) if k < 2 else (0.3, 0)),
                 mum=dict(mouth='grin', eyes='happy'))
    items = scene(t, poses, glow=0.2)
    c = seat_cam('bro', dist=6.5, h=5.4, side=0.6, fov=40)
    lab = ['BEST OF 3', 'BEST OF 5', ''][k]
    ov = [(ui.stamp(lab, bg=(60, 90, 220), size=90), 540, 470, 1.0, pop(t, [0, 0.35, 0.68][k] * d))] if lab else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.4 if k == 2 else 0)

def s5(t, d, G):
    sg = t / d
    poses = dict(dad=dict(rarm=pump(t, d * 0.35), mouth='grin', brows='angry'),
                 nan=dict(rarm=(1.3, -0.4) if sg > 0.2 else (0.6, 0), mouth='flat', eyes='tired', brows='angry'))
    items = scene(t, poses, glow=0.2)
    if sg < 0.4:
        c = seat_cam('nan', dist=6.0, h=5.0, side=-0.8, fov=40)
    else:
        c = cam_lerp(((-1.5, 7.5, -2.5), (-2.5, 4.2, 2.5)), ((-1.2, 7.2, -3.2), (-2.5, 4.3, 2.5)), (sg - 0.4) / 0.6, (52, 50))
    ov = [(ui.label_tag('ROUND 2', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 380)]
    if sg < 0.4 and sg > 0.15: ov.append((ui.label_tag('UNBEATEN SINCE 1968', bg=(150, 30, 40), fg=(255, 255, 255), size=56), 540, 500))
    if sg > 0.62: ov.append((duel('PAPER', 'SCISSORS', 'DAD', 'NAN'), 540, 640, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    poses = {k: dict(mouth='grin', eyes='happy', talk=0.5) for k in SEATS}
    items = scene(t, poses, glow=0.4)
    c = wide(t, d)
    ov = [(bracket(0), 540, 600, 1.0, 0.95 * pop(t, 0.1))]
    if sg > 0.66: ov.append((ui.label_tag('LIVE  ·  2.1K WATCHING', bg=(220, 30, 40), fg=(255, 255, 255), size=52), 540, 1080))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

def s7(t, d, G):
    sg = t / d
    poses = dict(mum=dict(mouth='flat', brows='angry', eyes='tired'), nan=dict(mouth='flat', brows='angry', eyes='tired'),
                 dad=dict(mouth='flat', eyes='wide'), bro=dict(mouth='flat', eyes='wide'), ella=dict(mouth='flat', eyes='wide'))
    items = scene(t, poses, glow=0.8)
    c = cam_lerp(((7, 5.2, 0), (0, 4.4, 0)), ((5.5, 5.0, 0), (0, 4.4, 0)), sg, (60, 50))
    ov = [(ui.label_tag('THE FINAL · MUM vs NAN', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 380)]
    return dict(items=items, cam=c, env=lounge_env(t, warm=0.7), ov=ov, vig=0.6)

def s8(t, d, G):
    sg = t / d
    beats = [0.3, 0.5, 0.72]
    k = sum(sg > b for b in beats)
    words = [None, 'ROCK', 'PAPER', 'SCISSORS'][k]
    poses = dict(mum=dict(rarm=pump(t, 0.0) if k == 0 else (1.4, 0), mouth='grin', brows='angry'),
                 nan=dict(rarm=pump(t, 0.0) if k == 0 else (1.4, 0), mouth='grin', brows='angry'),
                 dad=dict(mouth='shock', eyes='wide'), bro=dict(mouth='shock', eyes='wide'), ella=dict(mouth='open', eyes='wide'))
    items = scene(t, poses, glow=0.8)
    alt = k % 2
    c = seat_cam('mum' if alt else 'nan', dist=6.2, h=5.2, side=0.5, fov=40) if k else cam((7, 5.2, 0), (0, 4.4, 0), 50)
    ov = [(duel(words, words, 'MUM', 'NAN'), 540, 600, 1.0, pop(t, beats[k - 1] * d))] if words else []
    if k: ov.append((ui.stamp('AGAIN!', bg=(220, 40, 40), size=90, rot=6), 540, 1000, 1.0, pop(t, beats[k - 1] * d + 0.3)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.02 if k else 0, flash=0.3 if k and 0 < t - beats[k - 1] * d < 0.08 else 0)

def s9(t, d, G):
    sg = t / d
    look = sg > 0.35
    poses = {k: dict(mouth='shock' if look else 'flat', eyes='wide' if look else 'tired', hpitch=0.35 if look else 0) for k in SEATS}
    items = lounge(t) + table_spread(t, True, 0.0, eaten=min(1, 0.5 + sg)) + family(t, poses)
    items += rabbit(M(T(0.9, 3.3, -0.2), Ry(math.pi / 2 - 0.3), S(0.55)), t, eat=1.0, col=hexc('e9e4da'))
    if sg < 0.35:
        c = wide(t, d)
    else:
        k = ease((sg - 0.35) / 0.4)
        c = dict(eye=(lerp(9.5, 7.5, k), lerp(7.5, 6.5, k), lerp(1.5, 1.0, k)), target=(0.5, 3.8, 0), fov=lerp(46, 36, k))
    ov = [(ui.label_tag('40 MINUTES LATER', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 380)]
    if sg > 0.62: ov.append((ui.stamp('PATRICK WINS', bg=(120, 80, 50), size=96), 540, 520, 1.0, pop(t, d * 0.62)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    sg = t / d
    poses = dict(dad=dict(mouth='sad', eyes='tired', brows='sad', tear=True), nan=dict(mouth='grin', eyes='happy'), mum=dict(mouth='grin'),
                 bro=dict(mouth='grin'), ella=dict(mouth='grin'))
    items = scene(t, poses, pot=False)
    items += rabbit(M(T(0.9, 3.3, -0.2), Ry(math.pi / 2 - 0.3), S(0.55)), t, eat=0.6, col=hexc('e9e4da'))
    c = seat_cam('dad', dist=7.5, h=5.6, side=-1.0, fov=44)
    ov = [(ui.stamp('NOT DAD.', bg=(60, 60, 70), size=100), 540, 470, 1.0, pop(t, d * 0.7))] if sg > 0.7 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Christmas dinner. Everyone's stuffed. [up] But there is one roast potato left. [drama] One.", fn=s1,
         sfx=lambda d, v: [(d * 0.45, 'riser', 0.5), (d * 0.75, 'boom', 0.7)]),
    dict(say="[n] Dad reaches for it. [up] Nan slaps his hand. [n] Nan says we settle this properly. [hype] Rock, paper, scissors.", fn=s2, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'snap', 0.9), (d * 0.72, 'boom', 0.6)]),
    dict(say="[n] Round one. Mum versus my brother. [up] Rock, paper, scissors, [punch] shoot!", fn=s3, music=0.8,
         sfx=lambda d, v: [(d * 0.25 + i * 0.22, 'thud', 0.4) for i in range(3)] + [(d * 0.7, 'boom', 0.6)]),
    dict(say="[n] Mum wins. [q] My brother demands best of three. [n] Then best of five. [flat] Then he cries.", fn=s4, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'pop', 0.5), (d * 0.68, 'sad_trombone', 0.4)]),
    dict(say="[n] Round two. Dad versus Nan. [drama] Nan has not lost since nineteen sixty eight. [up] Dad throws paper. [punch] Nan throws scissors. [flat] Before Dad even finished.", fn=s5,
         music=0.7, sfx=lambda d, v: [(d * 0.62, 'snap', 0.7), (d * 0.62, 'boom', 0.5)]),
    dict(say="[n] It's now a full tournament. [fast] Bracket on the fridge. Commentary from Grandad. [up] Someone's doing a live stream.", fn=s6, music=1.1,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.5), (d * 0.66, 'ding', 0.5)]),
    dict(say="[n] The final. Mum versus Nan. [whisper] The whole table goes silent. [drama] Even the turkey looks nervous.", fn=s7, music=0.0, pad=0.4,
         sfx=[(0.1, 'riser', 0.4)]),
    dict(say="[up] Rock, paper, scissors, [punch] shoot! [n] Rock. Rock. [up] Again! [n] Paper. Paper. [hype] Again! [drama] Scissors. Scissors.", fn=s8, music=1.2,
         sfx=lambda d, v: [(d * b, 'boom', 0.6) for b in (0.3, 0.5, 0.72)]),
    dict(say="[n] Forty minutes later, they finally look down. [flat] Patrick the rabbit has eaten the potato. [n] He doesn't even like potatoes.", fn=s9, music=0.4,
         sfx=lambda d, v: [(d * 0.62, 'sad_trombone', 0.5)]),
    dict(say="[q] Who always wins rock paper scissors in your family? [n] Comment below. [flat] It's not Dad.", fn=s10, pad=1.4, music=1.0),
]
