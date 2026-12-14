"""Short 49 — 'In this town, your social battery floats above your head. At zero you fall asleep wherever you are'... Zara has been on 1% since birth. Mum's 40-relative Christmas party drains everyone else to zero. ~70s story."""
import math, random
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge, lounge_env
from v21 import GARY, GRANDAD
from v19 import pop, SITC
from v8 import chair
from lib4 import pigs_blankets, plate

OUTFILE = 'Short 49 - Social Battery.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 490; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'one percent': '1%', 'ten percent': '10%', 'forty': '40', 'nine': '9', 'eight': '8', 'forty minute': '40 minute'}
HIGHLIGHT = ['battery', 'zero,', 'asleep.', 'zara.', 'percent', 'forty', 'party', 'asleep', 'me.', 'forever', 'silence.', 'talk']

ZARA = dict(skin=SKIN2, shirt=hexc('7a4fd0'), sleeve=hexc('7a4fd0'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('111111'), 'bun'), scale=0.8, seed=491)
PAM = dict(skin=SKIN, shirt=hexc('e04a8a'), sleeve=hexc('e04a8a'), pants=hexc('3a3a4a'), hair=(hexc('d9a441'), 'curly'), seed=492)
JAKE = dict(skin=SKIN3, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), pants=hexc('2f3a4a'), hair=(hexc('111111'), 'spiky'), scale=0.85, seed=493)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i):
    rng = random.Random(900 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])),
                hat=('santa', hexc('d42a2a')) if i % 3 == 0 else None, seed=910 + i)

# ---------- 2D ----------
def battery(pct, w=250, h=104):
    im = Image.new('RGBA', (w + 26, h + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w, h + 4), 18, fill=(20, 20, 26, 235), outline=(255, 255, 255, 255), width=7)
    d.rounded_rectangle((w + 2, h * 0.32 + 4, w + 22, h * 0.68 + 4), 6, fill=(255, 255, 255, 255))
    col = (60, 210, 90) if pct > 40 else ((245, 190, 40) if pct > 15 else (235, 50, 50))
    fw = max(8, int((w - 26) * pct / 100))
    d.rounded_rectangle((16, 16, 16 + fw, h - 8), 10, fill=col + (255,))
    f = ui.font(54)
    txt = f'{int(round(pct))}%'
    tw = d.textlength(txt, font=f)
    d.text(((w + 8 - tw) / 2, h / 2 - 30), txt, font=f, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    return im

def bat_ov(pct, x, y, scale=1.0):
    return (battery(pct), x, y, 1.0, scale)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def zz(t, x, y, t0=0.0):
    k = (t - t0) % 1.2
    return (ui.outlined_text('Z z z', size=70, fill=(200, 220, 255)), x, int(y - 40 * k), max(0.0, 1 - k / 1.2))

# ---------- 3D ----------
def town(t):
    return snowy_street(t, night=False, with_party=False) + snow(t, (0, 0, 0), 70, 34)

def day_env(t):
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34)

def asleep(x, z, st, t, yaw=0.0, side=1):
    """lying on the floor on their side, face towards +z"""
    return character(M(T(x, 0.75, z), Ry(yaw), Rz(side * math.pi / 2)), st, dict(mouth='open', eyes='closed', larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)

def s_hook(t, d, G):
    sg = t / d
    items = town(t)
    fell = sg > 0.6
    if fell: items += asleep(0, 1.0, folk(1), t)
    else: items += character(M(T(0, 0, 1.0), Ry(0.1), Rz(0.25 * max(0, (sg - 0.4) / 0.2))), folk(1), dict(mouth='flat', eyes='tired', walk=0.4 if sg < 0.35 else 0), t)
    for i, (x, z) in enumerate(((-3.6, -1.5), (3.6, -1.2))):
        items += character(M(T(x, 0, z), Ry(-0.3 * (1 if x > 0 else -1))), folk(i + 3), dict(mouth='flat', eyes='open', hpitch=0.3 * fell), t)
    c = frame_cam([(-3.6, 0, -1.5), (3.6, 0, -1.2), (0, 0, 1.0)], (0.05, 0.2, 1), fov=46, margin=1.1, height=6.0)
    pct = max(0, 18 - sg / 0.6 * 18)
    ov = [bat_ov(pct, 540, 420)]
    if fell:
        ov.append((ui.stamp('0% = ASLEEP', bg=(230, 40, 40), size=100), 540, 1380, 1.0, pop(t, d * 0.6)))
        ov.append(zz(t, 620, 1000, d * 0.6))
    return dict(items=items, cam=c, env=day_env(t), ov=ov, cap_y=1600)

def postoffice(t):
    items = room(floor=hexc('8a8a8a'), wall=hexc('d8d0c0'), wall2=hexc('c8c0b0'), w=26, d=20, h=12)
    items += [box(M(T(0, 2.2, -7), S(14, 4.4, 2)), hexc('a04030'), 0, 0.1), box(M(T(0, 6.5, -7.6), S(14, 4.0, 0.3)), (0.7, 0.85, 0.95), 0.1, 0.05)]
    return items

def s_gags(t, d, G):
    sg = t / d
    B0, B1 = 0.34, 0.66
    if sg < B0:  # post office queue
        items = postoffice(t)
        q = [(-3.0, -1.0), (2.5, 1.8), (3.2, -1.0)]
        for i, (x, z) in enumerate(q):
            if i == 1: items += asleep(x, z, folk(5), t)
            else: items += character(M(T(x, 0, z), Ry(-0.5)), folk(i + 6), dict(mouth='flat', eyes='tired', hpitch=0.4), t)
        c = dict(eye=(0.0, 7.0, 21.0), target=(0, 2.4, 0.5), fov=50)
        ov = [tag('THE POST OFFICE QUEUE'), bat_ov(0, 540, 470, 0.9), zz(t, 560, 980)]
        e = env(INDOOR, sun_col=(0.8, 0.8, 0.78), amb_sky=(0.55, 0.55, 0.55), shadow_center=(0, 2, 0), shadow_size=20)
        return dict(items=items, cam=c, env=e, ov=ov, cap_y=1600)
    if sg < B1:  # nan at bingo
        items = lounge(t) + chair(0, -1, 0.0) + dining_table(0, 2.2, 6, 3)
        k = (sg - B0) / (B1 - B0)
        nod = k > 0.45
        items += character(M(T(0, 0, -1), Ry(0)), NAN, dict(SITC, mouth='open' if nod else 'smile', eyes='closed' if nod else 'open', hpitch=0.2 if nod else 0, rarm=(1.2, -0.2), larm=(1.2, 0.2)), t)
        for i in range(6):
            items.append(box(M(T(-2 + i * 0.8, 2.95, 1.6), S(0.6, 0.05, 0.6)), (0.95, 0.95, 0.9)))
        c = dict(eye=(1.2, 7.2, 10.5), target=(0, 4.0, -1.0), fov=40)
        pct = max(0, 9 - k * 20)
        ov = [tag('NAN AT BINGO'), bat_ov(pct, 540, 470, 0.9)]
        if nod: ov += [zz(t, 600, 900), (ui.stamp('ONE NUMBER AWAY', bg=(230, 40, 40), size=84), 540, 1380, 1.0, pop(t, d * (B0 + (B1 - B0) * 0.45)))]
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)
    # every party ends at nine
    k = (sg - B1) / (1 - B1)
    items = lounge(t)
    spots = [(-4, 1.5), (-1, 3.0), (2.5, 1.0), (5, 3.2), (0.5, -1.0)]
    for i, (x, z) in enumerate(spots):
        items += asleep(x, z, folk(i + 10), t, side=1 if i % 2 else -1)
    c = dict(eye=(0.5, 15.0, 15.0), target=(0.5, 0.0, 1.5), fov=50)
    ov = [tag('EVERY PARTY', 330), tag('ENDS AT 9PM', 430, dark=True)]
    if k > 0.3: ov.append(zz(t, 540, 1000))
    return dict(items=items, cam=c, env=lounge_env(t, 0.7), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(0, 0, 1.0), Ry(0.05)), ZARA, dict(mouth='flat', eyes='open', larm=(0.2, 0.1), rarm=(0.2, -0.1)), t)
    c = frame_cam([(0, 0, 1.0)], (0.1, 0.12, 1), fov=lerp(40, 34, ease(sg)), margin=1.6, height=5.0)
    ov = [tag('ZARA, 12'), bat_ov(1, 540, 480, 1.1)]
    if sg > 0.35: ov.append((ui.stamp('SINCE BIRTH', bg=(30, 30, 40), size=90), 540, 1380, 1.0, pop(t, d * 0.35)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

PARTY = [(-5.0, -2.5), (-2.0, -3.5), (1.5, -3.0), (4.5, -2.0), (-4.0, 1.5), (4.0, 1.8), (-1.5, -0.2), (2.0, 0.2)]
def party_people(t, sleep_n=0, poses=None):
    out = []
    for i, (x, z) in enumerate(PARTY):
        st = [MUM, PAM, GARY, JAKE, DAD, GRANDAD, folk(1), folk(2)][i]
        if i < sleep_n: out += asleep(x, z, st, t, side=1 if i % 2 else -1)
        else:
            p = dict(mouth='grin', eyes='happy', jump=0.25 * abs(math.sin(t * 5 + i)), larm=(1.6 + 0.6 * math.sin(t * 6 + i), 0.4), rarm=(1.6 + 0.6 * math.sin(t * 6 + i + 1), -0.4))
            p.update((poses or {}).get(i, {}))
            out += character(M(T(x, 0, z), Ry(0.3 * math.sin(i))), st, p, t)
    return out

def s_party(t, d, G):
    sg = t / d
    items = lounge(t)
    n = min(8, int(1 + sg * 10))
    out = []
    for i, (x, z) in enumerate(PARTY[:n]):
        st = [MUM, PAM, GARY, JAKE, DAD, GRANDAD, folk(1), folk(2)][i]
        out += character(M(T(x, 0, z), Ry(0.3 * math.sin(i))), st, dict(mouth='grin', eyes='happy', jump=0.25 * abs(math.sin(t * 5 + i)), larm=(1.6 + 0.6 * math.sin(t * 6 + i), 0.4)), t)
    items += out
    c = dict(eye=(0.0, 7.5, 15.5), target=(0, 3.0, -1.0), fov=52)
    ov = [tag("MUM'S CHRISTMAS PARTY")]
    if sg > 0.45: ov.append((ui.stamp('40 RELATIVES', bg=(230, 40, 40), size=100), 540, 1380, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=0.15 if sg < 0.05 else 0, cap_y=1600)

def s_mum(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(-1.3, 0, 1.0), Ry(0.5)), MUM, dict(mouth='grin', eyes='happy', talk=0.8, larm=(1.3, 0.5), rarm=(0.6 + 0.8 * abs(math.sin(t * 3)), -0.4)), t)
    items += character(M(T(1.3, 0, 1.2), Ry(-0.5)), ZARA, dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-1.3, 0, 1.0), (1.3, 0, 1.2)], (0.0, 0.15, 1), fov=40, margin=1.35, height=6.2)
    ov = [tag('MUM'), bat_ov(97, 330, 470, 0.8), bat_ov(1, 750, 470, 0.8)]
    if sg > 0.55: ov.append((ui.stamp('"MINGLE"', bg=(230, 40, 40), size=110), 540, 1380, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_drain(t, d, G):
    sg = t / d
    items = lounge(t)
    B0, B1 = 0.25, 0.5
    zx, zz_ = 0.5, 1.0
    if sg < B0:   # auntie pam hug
        items += character(M(T(zx, 0, zz_), Ry(-0.5)), ZARA, dict(mouth='flat', eyes='open'), t)
        items += character(M(T(zx - 1.6, 0, zz_ - 0.4), Ry(0.9)), PAM, dict(mouth='grin', eyes='happy', larm=(1.5, 0.1), rarm=(1.5, -0.1)), t)
        c = frame_cam([(zx, 0, zz_), (zx - 1.6, 0, zz_ - 0.4)], (0.25, 0.15, 1), fov=40, margin=1.4, height=6.4)
        ov = [tag('AUNTIE PAM: HUG'), bat_ov(1, 540, 470)]
    elif sg < B1:  # selfie
        items += character(M(T(zx, 0, zz_), Ry(0.2)), ZARA, dict(mouth='flat', eyes='open'), t)
        items += character(M(T(zx + 1.5, 0, zz_ + 0.2), Ry(-0.2)), JAKE, dict(mouth='grin', eyes='happy', rarm=(2.6, 0.4), rprop=phone_prop()), t)
        c = frame_cam([(zx, 0, zz_), (zx + 1.5, 0, zz_ + 0.2)], (0.0, 0.15, 1), fov=40, margin=1.4, height=5.5)
        ov = [tag('COUSIN JAKE: SELFIE'), bat_ov(1, 540, 470)]
    else:  # uncle gary's story
        k = (sg - B1) / (1 - B1)
        items += chair(zx - 1.4, zz_, 0.5) + chair(zx + 1.4, zz_, -0.5)
        items += character(M(T(zx - 1.4, 0, zz_), Ry(0.5)), GARY, dict(SITC, mouth='open', eyes='happy', talk=1.0, rarm=(1.4 + 0.5 * math.sin(t * 4), -0.5)), t)
        items += character(M(T(zx + 1.4, 0, zz_), Ry(-0.5)), ZARA, dict(SITC, mouth='flat', eyes='open'), t)
        c = frame_cam([(zx - 1.4, 0, zz_), (zx + 1.4, 0, zz_)], (0.0, 0.2, 1), fov=40, margin=1.35, height=5.0)
        mins = int(k * 40)
        ov = [tag("UNCLE GARY'S PARKING STORY"), (ui.label_tag(f'{mins} MIN', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 440), bat_ov(1, 540, 560, 0.8)]
    fl = 0.8 * max(0, 1 - abs(sg - (B0 + 0.12)) / 0.03) if B0 < sg < B1 else 0
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=fl, cap_y=1600)

def s_drop(t, d, G):
    sg = t / d
    n = min(8, int(sg * 11))
    items = lounge(t) + party_people(t, sleep_n=n, poses={i: dict(mouth='flat', eyes='tired', jump=0, larm=(0.3, 0.2), rarm=(0.3, -0.2)) for i in range(8)})
    c = dict(eye=(0.0, 8.5, 15.0), target=(0, 2.0, -1.0), fov=52)
    pct = max(0, 10 - sg * 14)
    ov = [tag('THE WHOLE FAMILY'), bat_ov(pct, 540, 470)]
    if n >= 3: ov.append(zz(t, 380, 1050))
    if n >= 6: ov.append(zz(t, 700, 1000, 0.5))
    return dict(items=items, cam=c, env=lounge_env(t, 0.8), ov=ov, cap_y=1600)

def s_eight(t, d, G):
    sg = t / d
    items = lounge(t) + party_people(t, sleep_n=8)
    items += character(M(T(0.0, 0, 4.5), Ry(0.0)), ZARA, dict(mouth='flat', eyes='open', hyaw=0.5 * math.sin(t * 1.5)), t)
    c = frame_cam([(0, 0, 4.5), (-4.0, 0, 1.5), (4.0, 0, 1.8)], (0.0, 0.35, 1), fov=40, margin=1.0, height=5.0)
    ov = [tag('8:00 PM'), bat_ov(1, 540, 470)]
    if sg > 0.45: ov.append((ui.stamp('STILL AWAKE', bg=(30, 120, 70), size=96), 540, 1380, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=lounge_env(t, 0.8), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t) + party_people(t, sleep_n=8) + chair(0, 4.5, 0.0) + dining_table(0, 7.2, 5, 3)
    eat = sg < 0.6
    items += character(M(T(0, 0, 4.5), Ry(0.0)), ZARA, dict(SITC, mouth='grin' if eat else 'smile', eyes='happy', talk=0.8 if eat else 0, rarm=(1.6 + 0.6 * abs(math.sin(t * 5)), -0.3)), t)
    left = max(0, 8 - int(sg * 14))
    items += pigs_blankets(M(T(0, 2.8, 6.4)), n=8, left=left)
    c = dict(eye=(1.5, 10.5, 14.5), target=(0, 3.4, 4.8), fov=40)
    ov = [bat_ov(1, 540, 420)]
    if sg < 0.6: ov.append(tag('EVERY PIG IN BLANKET', 560, dark=True, size=52))
    else: ov.append((ui.stamp("WHAT'S YOUR BATTERY ON?", bg=(230, 40, 40), size=70), 540, 1380, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t, 0.8), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, your social battery floats above your head. [flat] When it hits zero, you fall asleep. Wherever you are.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.6, 'thud', 0.8), (d * 0.62, 'power_down', 0.6)]),
    dict(say="[n] The post office queue is a bedroom. [flat] Nan has never finished a game of bingo. [n] Every party ends at nine. [flat] On the floor.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.4), (d * 0.34, 'whoosh', 0.4), (d * 0.5, 'thud', 0.5), (d * 0.66, 'whoosh', 0.4), (d * 0.9, 'thud', 0.6)]),
    dict(say="[n] Me? I'm Zara. [flat] My battery has been on one percent since I was born. [n] It never goes up. [flat] It never goes down.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'ding', 0.5)]),
    dict(say="[drama] But one day, Mum throws the biggest Christmas party in town. [up] Forty relatives. In our living room.", fn=s_party, music=1.1,
         sfx=lambda d, v: [(0.1, 'door', 0.6), (d * 0.45, 'cheer', 0.7)]),
    dict(say="[up] Mum says this is my year. [n] She wants me to mingle. [flat] I don't know what mingle means.", fn=s_mum, music=0.9,
         sfx=lambda d, v: [(d * 0.55, 'scratch', 0.6)]),
    dict(say="[n] Auntie Pam wants a hug. [flat] Cousin Jake wants a selfie. [n] Uncle Gary tells his forty minute story about a parking space.", fn=s_drain, music=1.0,
         sfx=lambda d, v: [(0.1, 'pop', 0.5), (d * 0.25, 'whoosh', 0.4), (d * 0.37, 'snap', 0.8), (d * 0.5, 'whoosh', 0.4)]),
    dict(say="[n] But it's not my battery that drops. [flat] It's theirs. [drama] One by one, they fall asleep.", fn=s_drop, music=0.7,
         sfx=lambda d, v: [(d * (0.27 + i * 0.09), 'thud', 0.5) for i in range(8)]),
    dict(say="[n] By eight o'clock, the whole party is asleep on the carpet. [flat] Auntie Pam. Cousin Jake. [n] Uncle Gary, halfway through the parking space. [flat] Everyone except me. [n] Still on one percent.", fn=s_eight, music=0.6,
         sfx=lambda d, v: [(d * 0.45, 'ding', 0.6)]),
    dict(say="[n] Turns out one percent lasts forever if nobody talks to you. [up] I ate every pig in blanket in the house. [flat] In total silence. [q] What's your battery on right now? [flat] Actually, don't talk to me.", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(d * 0.15, 'pop', 0.4), (d * 0.3, 'pop', 0.4), (d * 0.45, 'pop', 0.4), (d * 0.6, 'cheer', 0.4)]),
]
