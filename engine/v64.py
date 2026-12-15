"""Short 64 — 'In this town, whatever you're thinking floats above your head. In a bubble.' Poker night lasts four seconds; first dates are short (both bubbles say 'chips'); nobody has ever had a surprise party. Oscar's bubble has always been empty (doctor: he's just not thinking anything). Nan turns one hundred on Christmas Eve; the family's bubbles all say SURPRISE PARTY, so they send the only one who can keep a secret. Shops, bingo, the duck pond; Nan's bubble: 'why is my grandson being so nice?'. At five o'clock Oscar's bubble fills for the first time ever: NAN'S SURPRISE PARTY, 6PM, OUR HOUSE. Nan reads it; her bubble: 'act surprised. for him.' Best acting in town history. His bubble's never been empty since; mostly it just says Nan. ~65s story."""
import math, random, functools
import numpy as np
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, bedroom, MUM, DAD, NAN
from v19 import pop
from v21 import GRANDAD

OUTFILE = 'Short 64 - Thought Bubbles.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 640; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'four seconds.': '4 seconds.', 'hundredth': '100th', 'five': '5', 'Six': '6'}
HIGHLIGHT = ['bubble.', 'bubble', 'chips.', 'surprise', 'party.', 'oscar.', 'empty.', 'nan.', 'nan', 'me.', 'fills', 'up.', 'him.', 'surprised.', 'right', 'now?']

OSCAR = dict(skin=SKIN2, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), pants=hexc('2b2f3a'), hair=(hexc('3a2a1d'), 'curly'), scale=0.8, seed=641)
NANX = dict(NAN, hat=('santa', hexc('d42a2a')))
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i, **kw):
    rng = random.Random(6400 + i)
    d = dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
             hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])), seed=6410 + i)
    d.update(kw); return d

# ---------- bubbles ----------
def to_screen(cam, p):
    """world point -> (x, y) pixel on the 1080x1920 frame (ignores handheld drift)"""
    e = np.array(cam['eye'], float); tg = np.array(cam['target'], float)
    f = tg - e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r)
    u = np.cross(r, f)
    v = np.array(p, float) - e
    z = v @ f
    tv = math.tan(math.radians(cam.get('fov', 50)) / 2)
    return 540 + (v @ r) / (z * tv * 1080 / 1920) * 540, 960 - (v @ u) / (z * tv) * 960

@functools.lru_cache(maxsize=128)
def bubble_img(text, kind='think', size=44, fg=(20, 20, 20), bg=(255, 255, 255)):
    f = ui.font(size, 1)
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    lines = text.split('|')
    tw = max(d0.textlength(l, font=f) for l in lines) if text else size * 1.6
    w = int(max(tw, size * 1.6) + 70); bh = int(size * 1.35 * max(1, len(lines)) + 44)
    tail = 70
    img = Image.new('RGBA', (w + 8, bh + tail + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((4, 4, w + 3, bh + 3), min(bh // 2, 48), fill=bg + (255,), outline=(20, 20, 20, 255), width=5)
    cx = (w + 8) // 2
    if kind == 'think':
        for (ox, oy, rr) in ((0, bh + 22, 15), (-10, bh + 52, 9)):
            d.ellipse((cx + ox - rr, oy - rr, cx + ox + rr, oy + rr), fill=bg + (255,), outline=(20, 20, 20, 255), width=4)
    else:
        d.polygon([(cx - 26, bh), (cx + 26, bh), (cx - 6, bh + tail - 4)], fill=bg + (255,), outline=(20, 20, 20, 255))
        d.line([(cx - 22, bh + 2), (cx + 22, bh + 2)], fill=bg + (255,), width=8)
    for i, l in enumerate(lines):
        lw = d0.textlength(l, font=f)
        d.text((cx - lw / 2, 22 + i * size * 1.35 - size * 0.1), l, font=f, fill=fg)
    return ui.drop_shadow(img, blur=8, alpha=80)

def bub(cam, head, text, kind='think', size=44, t=None, t0=0.0, dy=0.0, **kw):
    """bubble whose tail points at world point `head` (top of a head)"""
    img = bubble_img(text, kind, size, **kw)
    x, y = to_screen(cam, head)
    h = img.size[1]
    x = min(max(x, img.size[0] / 2 + 10), 1070 - img.size[0] / 2)
    sc = pop(t, t0) if t is not None else 1.0
    return (img, x, y - h / 2 - 10 + dy, 1.0, sc)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

HEAD = 4.8   # top of an adult head (scale 1)
def top(x, z, s=1.0): return (x, HEAD * s + 0.2, z)

def day_env():
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)

def street(t, n=40):
    items = snowy_street(t, night=False, with_party=False, z_road=-10)
    items += tree_pine(-10, -3, 1.0, lights=True, t=t, snow=True)
    if n: items += snow(t, (0, 0, 0), n, 30)
    return items

SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t)
    people = [(-2.6, 0.5, 0.5, 1, 'IS IT LUNCH YET'), (0.4, -1.0, -0.1, 2, 'I LEFT THE OVEN ON'), (3.0, 1.0, -0.5, 4, 'NICE HAT... NOT')]
    for x, z, yaw, i, _ in people:
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i), dict(mouth='flat', eyes='open', walk=0.0), t)
    c = frame_cam([(-2.6, 0, 0.5), (3.0, 0, 1.0)], (0.0, 0.1, 1), fov=40, margin=1.35, height=7.0)
    ov = [tag('IN THIS TOWN')]
    for k, (x, z, _, _, txt) in enumerate(people):
        if sg > 0.12 + k * 0.12:
            ov.append(bub(c, top(x, z), txt, size=40, t=t, t0=d * (0.12 + k * 0.12), dy=-110 * (k % 2)))
    if sg > 0.55: ov.append(st('YOUR THOUGHTS FLOAT', t, d * 0.55, bg=(30, 120, 200), size=78))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1600)

def s_poker(t, d, G):
    sg = t / d
    items = lounge(t, tree=False) + dining_table(0, -1.5, w=8, d=5)
    pl = [(-3.8, -1.5, math.pi / 2, 0), (3.8, -1.5, -math.pi / 2, 3), (0, -5.0, 0.0, 5)]
    for x, z, yaw, i in pl:
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i), dict(SIT, mouth='flat', eyes='open', larm=(1.3, 0.2), rarm=(1.3, -0.2)), t)
    c = frame_cam([(-3.8, 0, -1.5), (3.8, 0, -1.5), (0, 0, -5)], (0.0, 0.35, 1), fov=42, margin=1.1, height=6.0)
    ov = [tag('POKER NIGHT')]
    for k, ((x, z, _, _), txt) in enumerate(zip(pl, ['TWO ACES', 'NOTHING', 'BLUFFING'])):
        if sg > 0.15 + k * 0.1: ov.append(bub(c, (x, 4.5, z), txt, size=46, t=t, t0=d * (0.15 + k * 0.1)))
    if sg > 0.65: ov.append(st('GAME OVER: 4 SECONDS', t, d * 0.65, size=66, y=1420))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_date(t, d, G):
    sg = t / d
    items = lounge(t, tree=False, fire=False) + dining_table(0, -1.0, w=5, d=4)
    items += [cyl(M(T(0, 3.2, -1.0), S(0.3, 0.9, 0.3)), hexc('f0f0e0')), ball(M(T(0, 3.8, -1.0), S(0.25, 0.4, 0.25)), (1.0, 0.7, 0.2), 1.0)]
    items += character(M(T(-2.8, 0, -1.0), Ry(math.pi / 2)), folk(6), dict(SIT, mouth='smile', eyes='happy'), t)
    items += character(M(T(2.8, 0, -1.0), Ry(-math.pi / 2)), folk(1, hair=(hexc('111111'), 'long')), dict(SIT, mouth='smile', eyes='happy'), t)
    c = frame_cam([(-2.8, 0, -1.0), (2.8, 0, -1.0)], (0.0, 0.2, 1), fov=40, margin=1.25, height=6.0)
    ov = [tag('FIRST DATES')]
    if sg > 0.45:
        ov += [bub(c, (-2.8, 4.5, -1.0), 'CHIPS', size=60, t=t, t0=d * 0.45), bub(c, (2.8, 4.5, -1.0), 'CHIPS', size=60, t=t, t0=d * 0.55)]
    if sg > 0.75: ov.append(st('MARRIED BY FRIDAY', t, d * 0.75, bg=(220, 70, 130), size=76))
    return dict(items=items, cam=c, env=lounge_env(t, 0.7), ov=ov, cap_y=1600)

VICAR = dict(skin=SKIN3, shirt=hexc('1a1a20'), sleeve=hexc('1a1a20'), pants=hexc('1a1a20'), hair=(hexc('cccccc'), 'flat'), seed=6450,
             head_extra=lambda hd: [box(M(hd, T(0, -0.72, 0.42), S(0.36, 0.14, 0.06)), WHITE, 0, 0)])

def s_vicar(t, d, G):
    sg = t / d
    items = street(t, 20) + building(0, -8, 12, 14, 6, hexc('9a9a92'), seed=7)
    items += character(M(T(0, 0, 0), Ry(0.0)), VICAR, dict(mouth='smile', eyes='closed', larm=(0.4, 0.3), rarm=(0.4, -0.3)), t)
    c = frame_cam([(0, 0, 0)], (0.0, 0.1, 1), fov=40, margin=2.0, height=6.0)
    ov = [tag('THE VICAR, EVERY SUNDAY')]
    if sg > 0.4: ov.append(bub(c, top(0, 0), 'IS THE FOOTBALL ON?', size=48, t=t, t0=d * 0.4))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_party(t, d, G):
    sg = t / d
    items = lounge(t)
    guests = [(-3.2, -3.0, 0.5, 3), (-0.6, -3.6, 0.3, 5), (2.0, -3.2, 0.0, 0)]
    for x, z, yaw, i in guests:
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i), dict(mouth='grin', eyes='happy'), t)
    items += character(M(T(4.0, 0, 0.5), Ry(-1.9)), folk(7), dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-3.2, 0, -3.0), (4.0, 0, 0.5), (2.0, 0, -3.2)], (0.0, 0.15, 1), fov=42, margin=1.1, height=6.0)
    ov = [tag('SURPRISE PARTIES')]
    for k, (x, z, _, _) in enumerate(guests[:2]):
        if sg > 0.08 + k * 0.08: ov.append(bub(c, top(x, z), 'SURPRISE|PARTY', size=38, t=t, t0=d * (0.08 + k * 0.08), dy=0))
    if sg > 0.45: ov.append(bub(c, top(4.0, 0.5), 'OH. A SURPRISE|PARTY.', size=42, t=t, t0=d * 0.45, bg=(255, 245, 200)))
    if sg > 0.7: ov.append(st('NEVER WORKED. NOT ONCE.', t, d * 0.7, bg=(30, 30, 40), size=64, y=1450))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_me(t, d, G):
    sg = t / d
    items = bedroom(t)
    items += character(M(T(1.5, 0, -1.0), Ry(-0.2)), OSCAR, dict(mouth='flat', eyes='open', hyaw=0.2 * math.sin(t)), t)
    c = frame_cam([(1.5, 0, -1.0)], (0.1, 0.12, 1), fov=40, margin=1.9, height=5.5)
    ov = [tag('OSCAR, 11'), bub(c, (1.5, 4.1, -1.0), '', size=70)]
    if sg > 0.4: ov.append(st('EMPTY SINCE BIRTH', t, d * 0.4, bg=(30, 30, 40), size=78))
    if sg > 0.7: ov.append(tag("DOCTOR: 'JUST NOT THINKING'", 1530, dark=True, size=44))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1700)

def family_row(t, mood='grin'):
    out = []
    for (x, z, yaw, S_) in [(-4.0, -2.0, 0.3, MUM), (-1.3, -2.8, 0.1, DAD), (1.4, -2.8, -0.1, GRANDAD), (4.0, -2.0, -0.3, folk(2))]:
        out += character(M(T(x, 0, z), Ry(yaw)), S_, dict(mouth=mood, eyes='happy'), t)
    return out

def s_nan100(t, d, G):
    sg = t / d
    items = lounge(t)
    if sg < 0.45:
        items += character(M(T(0, 0, 0.0), Ry(0.0)), NANX, dict(mouth='grin', eyes='happy', larm=(0.6, 0.4)), t)
        c = frame_cam([(0, 0, 0)], (0.05, 0.12, 1), fov=40, margin=1.9, height=6.0)
        ov = [tag('NAN, 99 AND 364 DAYS'), st('100 ON CHRISTMAS EVE', t, 0.15, bg=(200, 40, 50), size=74)]
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)
    items += family_row(t)
    c = frame_cam([(-4.0, 0, -2.0), (4.0, 0, -2.0)], (0.0, 0.12, 1), fov=42, margin=1.12, height=6.5)
    ov = [tag('THE FAMILY')]
    for k, (x, z) in enumerate([(-4.0, -2.0), (-1.3, -2.8), (1.4, -2.8), (4.0, -2.0)]):
        if sg > 0.5 + k * 0.06: ov.append(bub(c, (x, 5.0, z), 'SURPRISE|PARTY', size=38, t=t, t0=d * (0.5 + k * 0.06), dy=-70 * (k % 2)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_mission(t, d, G):
    sg = t / d
    items = lounge(t) + family_row(t, 'smile')
    items += character(M(T(0.0, 0, 1.5), Ry(0.0)), OSCAR, dict(mouth='flat', eyes='open'), t)
    c = frame_cam([(-4.0, 0, -2.0), (4.0, 0, -2.0), (0, 0, 1.5)], (0.0, 0.12, 1), fov=42, margin=1.1, height=6.5)
    ov = [tag('THE ONLY ONE WHO', size=50), tag('CAN KEEP A SECRET', 420, size=50, dark=True)]
    if sg > 0.5: ov.append(st('MISSION: KEEP NAN OUT', t, d * 0.5, bg=(30, 120, 200), size=74, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_outing(t, d, G):
    sg = t / d
    items = street(t, 30)
    lab = 'THE SHOPS' if sg < 0.15 else ('BINGO' if sg < 0.28 else ('THE DUCK POND' if sg < 0.4 else 'BINGO AGAIN'))
    items += character(M(T(-1.3, 0, 0.5), Ry(0.35)), OSCAR, dict(mouth='grin', eyes='happy', rarm=(0.9, -0.3)), t)
    items += character(M(T(1.3, 0, 0.3), Ry(-0.35)), NANX, dict(mouth='flat' if sg > 0.5 else 'smile', eyes='open', larm=(0.9, 0.3)), t)
    c = frame_cam([(-1.3, 0, 0.5), (1.3, 0, 0.3)], (0.0, 0.1, 1), fov=40, margin=1.6, height=6.0)
    ov = [tag(lab)]
    if sg > 0.55: ov.append(bub(c, (1.3, 4.7, 0.3), 'WHY IS MY GRANDSON|BEING SO NICE?', size=46, t=t, t0=d * 0.55))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_fills(t, d, G):
    sg = t / d
    items = street(t, 50)
    full = sg > 0.5
    items += character(M(T(0, 0, 0), Ry(0.0)), OSCAR, dict(mouth='shock' if full else 'flat', eyes='wide' if full else 'open',
                                                         jump=0.4 * abs(math.sin(t * 9)) if full else 0), t)
    c = frame_cam([(0, 0, 0)], (0.0, 0.1, 1), fov=40, margin=2.2, height=5.5)
    ov = [tag('5:00 PM')]
    ov.append(bub(c, (0, 4.1, 0), "NAN'S SURPRISE PARTY|6PM. OUR HOUSE." if full else '', size=44 if full else 60, t=t, t0=d * 0.5 if full else 0))
    if full: ov.append(st('FIRST THOUGHT EVER', t, d * 0.62, size=84, y=1450))
    return dict(items=items, cam=c, env=day_env(), ov=ov, shake=0.25 if 0.5 < sg < 0.62 else 0, flash=0.8 if 0.5 < sg < 0.53 else 0, cap_y=1660)

def s_nanreads(t, d, G):
    sg = t / d
    items = street(t, 40)
    items += character(M(T(-1.3, 0, 0.5), Ry(0.35)), OSCAR, dict(mouth='open', eyes='wide'), t)
    items += character(M(T(1.3, 0, 0.3), Ry(-0.35)), NANX, dict(mouth='flat' if sg < 0.55 else 'smile', eyes='open', hpitch=-0.25 if sg < 0.5 else 0.0), t)
    c = frame_cam([(-1.3, 0, 0.5), (1.3, 0, 0.3)], (0.0, 0.1, 1), fov=40, margin=1.6, height=6.0)
    ov = [bub(c, (-1.3, 4.1, 0.5), "NAN'S SURPRISE PARTY|6PM. OUR HOUSE.", size=36, dy=-170)] if sg < 0.55 else []
    if sg > 0.55: ov.append(bub(c, (1.3, 4.7, 0.3), 'ACT SURPRISED.|FOR HIM.', size=54, t=t, t0=d * 0.55, bg=(255, 235, 245)))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_surprise(t, d, G):
    sg = t / d
    items = lounge(t)
    on = sg > 0.12
    for k, (x, z, i) in enumerate([(-3.0, -2.2, 1), (-1.4, -4.0, 4), (1.6, -4.0, 6), (3.1, -2.2, 2)]):
        yaw = math.atan2(0 - x, -0.5 - z)
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i, hat=('santa', hexc('d42a2a')) if k % 2 else None),
                           dict(mouth='grin', eyes='happy', larm=(3.0, 0.2) if on else (0, 0), rarm=(3.0, -0.2) if on else (0, 0),
                                jump=0.5 * abs(math.sin(t * 7 + k)) if on else 0), t)
    jump = sg > 0.3
    items += character(M(T(0, 0, -0.5), Ry(0.0)), NANX, dict(mouth='shock' if jump else 'flat', eyes='wide', jump=0.6 * abs(math.sin(t * 7)) if jump else 0), t)
    c = frame_cam([(-2.4, 0, -0.5), (2.4, 0, -0.5)], (0.0, 0.15, 1), fov=40, margin=1.25, height=6.5)
    ov = [st('SURPRISE!', t, 0.05, size=130, y=360, rot=3)]
    if sg > 0.55: ov.append(st('BEST ACTING IN TOWN HISTORY', t, d * 0.55, bg=(230, 160, 30), size=58, y=1450))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, flash=0.6 if sg < 0.05 else 0, cap_y=1660)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += character(M(T(-0.9, 0, -3.0), Ry(0.0)), NANX, dict(SIT, jump=-0.7, mouth='grin', eyes='happy', larm=(0.8, 0.3)), t)
    items += character(M(T(1.6, 0, -2.6), Ry(-0.3)), OSCAR, dict(SIT, jump=-0.55, mouth='grin', eyes='happy'), t)
    c = frame_cam([(-0.9, 0, -3.0), (1.6, 0, -2.6)], (0.0, 0.12, 1), fov=40, margin=1.45, height=5.5)
    ov = [bub(c, (1.6, 3.7, -2.6), 'NAN', size=80)]
    if sg > 0.45: ov.append(tag('NEVER EMPTY SINCE', 330, dark=True))
    if sg > 0.65: ov.append(st('WHAT DOES YOURS SAY?', t, d * 0.65, size=70, y=1430))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[drama] In this town, whatever you're thinking floats above your head. [flat] In a bubble.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.12, 'pop', 0.4), (d * 0.24, 'pop', 0.4), (d * 0.36, 'pop', 0.4), (d * 0.55, 'ding', 0.5)]),
    dict(say="[n] Poker night lasts four seconds. [flat] Then everyone goes home.", fn=s_poker, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.15, 'pop', 0.4), (d * 0.25, 'pop', 0.4), (d * 0.35, 'pop', 0.4), (d * 0.65, 'sad_trombone', 0.3)]),
    dict(say="[n] First dates are very short. [flat] Both bubbles just say chips.", fn=s_date, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'pop', 0.5), (d * 0.55, 'pop', 0.5), (d * 0.75, 'ding', 0.5)]),
    dict(say="[n] The vicar's bubble, every Sunday, [flat] is the football on?", fn=s_vicar, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'pop', 0.5)]),
    dict(say="[n] And nobody in this town has ever had a surprise party. [flat] Not one.", fn=s_party, music=0.9,
         sfx=lambda d, v: [(0.05, 'door', 0.5), (d * 0.45, 'pop', 0.5), (d * 0.7, 'thud', 0.5)]),
    dict(say="[n] Me? I'm Oscar. [flat] My bubble has always been empty. [n] The doctor says I'm just not thinking anything.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.4, 'thud', 0.5), (d * 0.7, 'ding', 0.3)]),
    dict(say="[drama] But one day, Nan turns one hundred. On Christmas Eve. [n] And the whole family wants to throw her a surprise party.", fn=s_nan100, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (0.15, 'boom', 0.5), (d * 0.5, 'pop', 0.4), (d * 0.56, 'pop', 0.4), (d * 0.62, 'pop', 0.4), (d * 0.68, 'pop', 0.4)]),
    dict(say="[n] So they send in the only one who can keep a secret. [flat] Me.", fn=s_mission, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'boom', 0.6)]),
    dict(say="[n] I take her to the shops. Bingo. The duck pond. [flat] Bingo again. [n] Her bubble says, [flat] why is my grandson being so nice?", fn=s_outing, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.3), (d * 0.2, 'whoosh', 0.3), (d * 0.38, 'whoosh', 0.3), (d * 0.55, 'pop', 0.5)]),
    dict(say="[drama] Then at five o'clock, my bubble does something it has never done. [hype] It fills up.", fn=s_fills, music=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5), (d * 0.5, 'boom', 0.9)]),
    dict(say="[n] Nan reads it. [flat] Of course she does. [n] And her bubble says, [sad] act surprised. For him.", fn=s_nanreads, music=0.5,
         sfx=lambda d, v: [(0.05, 'thud', 0.4), (d * 0.55, 'ding', 0.5)]),
    dict(say="[up] Six o'clock. Surprise! [hype] Nan screams. [n] Best acting in town history.", fn=s_surprise, music=1.2,
         sfx=lambda d, v: [(0.05, 'cheer', 0.8), (d * 0.35, 'boom', 0.5), (d * 0.55, 'ding', 0.5)]),
    dict(say="[n] My bubble's never been empty since. [flat] Mostly it just says Nan. [q] What would yours say right now? [flat] Tell me.", fn=s_end, music=0.9, pad=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.65, 'pop', 0.5)]),
]
