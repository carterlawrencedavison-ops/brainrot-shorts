"""Short 179 — 'Wizard cat typing' trend (a cat in a wizard hat typing furiously), family group chat edition: 'Nan's been typing in the family group chat. For forty minutes.' Nan in a wizard hat at the laptop, sparks flying, 'Nan is typing...' bubble. Dad's been watching the dots (hasn't blinked since lunch); Grandad's typing back with one finger (still on the first letter); the dog's typing too (nobody knows where he got a phone). YOU CHOOSE what Nan sends: A an essay (four thousand words about the sprouts, Dad's still reading) / B a voice note (forty minutes of 'is it on?'). Then it arrives: 'Happy Christmas!' It's the twenty-seventh. 'Ten seconds later,' loops into 'Nan's been typing in the family group chat.' ~30s loop."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v123 import dg, SPOT, arm
from v144 import sofa
from v145 import fc

OUTFILE = 'Short 179 - Nan Is Typing.mp4'
HOOK = None
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1790; HANDHELD = True; GRADE = True
CAP_FIX = {'forty minutes.': '40 minutes.', 'Forty minutes': '40 minutes', 'Four thousand': '4,000', 'twenty-seventh.': '27th.', 'Three, two, one.': '3, 2, 1.', 'Ten seconds': '10 seconds'}
HIGHLIGHT = ['typing', 'nan', 'minutes.', 'dots.', 'blinked', 'finger.', 'letter.', 'dog', 'phone.', 'essay.', 'sprouts.', 'reading', 'voice', 'on?', 'christmas.', '27th.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GRAN = dict(GRANDAD, glasses=None)
def wizhat(hd):
    o = [box(M(hd, T(0, .62, 0), S(1.6, .12, 1.6)), hexc('3a2a8a'), .05, .03)]
    for i in range(5): o.append(box(M(hd, T(.04 * i, .78 + i * .3, -.03 * i), Rz(-.06 * i), S(1.05 - i * .2, .32, 1.05 - i * .2)), hexc('3a2a8a'), .05, .03))
    o += [box(M(hd, T(q * .35, 1.0 + .2 * abs(q), .53), Rz(.785), S(.14, .14, .04)), hexc('ffd23a'), .9, 0) for q in (-1, .3, 1)]
    return o
NANW = dict(NAN0, head_extra=wizhat, hair=None)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)

# ---------- props ----------
def table(x, z, w=4.0): return [box(M(T(x, 2.0, z), S(w, .2, 2.4)), hexc('7a5232'), 0, .04)] + [box(M(T(x + a * (w / 2 - .3), 1.0, z + b * .9), S(.25, 2.0, .25)), hexc('5a3a22')) for a in (-1, 1) for b in (-1, 1)]
def laptop(x, y, z, glow=.8): return [box(M(T(x, y + .06, z), S(2.2, .12, 1.4)), hexc('b8bcc4'), .1, .03), box(M(T(x, y + .75, z - .72), Rx(.25), S(2.2, 1.4, .08)), hexc('b8bcc4'), .1, .03), box(M(T(x, y + .75, z - .66), Rx(.25), S(2.0, 1.2, .02)), (.6, .85, 1.0), glow, 0)]
def sparks(t, x, y, z, n=10):
    r = random.Random(int(t * 12)); return [box(M(T(x + r.uniform(-1.4, 1.4), y + r.uniform(0, 1.6), z + r.uniform(-.3, .6)), Rz(r.random() * 3), S(.14)), hexc(r.choice(['ffd23a', 'ff7ab0', '7ad0ff', 'ffffff'])), 1.0, 0) for _ in range(n)]
def phone_hand(h): return [box(M(h, T(0, -.3, .55), Rx(-.3), S(.6, 1.0, .1)), hexc('1a1a1e'), .1, .05), box(M(h, T(0, -.3, .61), Rx(-.3), S(.5, .85, .02)), (.6, .85, 1.0), .8, 0)]
def tap(t): return .25 * abs(math.sin(t * 22))

@functools.lru_cache(maxsize=32)
def typing_img(who, k):
    W, H = 660, 150; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 60, fill=(235, 236, 240, 250), outline=(150, 150, 160, 255), width=3)
    d.text((40, H / 2), f'{who} is typing', font=ui.font(54), fill=(70, 70, 80), anchor='lm')
    for i in range(3): r = 14 if i == k % 3 else 9; cx = 520 + i * 42; d.ellipse((cx - r, H / 2 - r, cx + r, H / 2 + r), fill=(90, 90, 100))
    return im
def typing(t, who, y=560): return (typing_img(who, int(t * 5)), 540, y)
@functools.lru_cache(maxsize=8)
def msg_img(txt, sub=''):
    f = ui.font(70); d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10))); w = int(max(d0.textlength(txt, font=f), 300) + 90)
    H = 200 if sub else 150; im = Image.new('RGBA', (w, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, H - 1), 50, fill=(60, 200, 110, 255)); d.text((45, 30), 'NAN', font=ui.font(30), fill=(225, 255, 230))
    d.text((45, 75), txt, font=f, fill=(255, 255, 255)); return im
@functools.lru_cache(maxsize=4)
def essay_img():
    W, H = 600, 1400; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, W - 1, H - 1), 40, fill=(60, 200, 110, 255))
    d.text((40, 30), 'NAN', font=ui.font(30), fill=(225, 255, 230)); r = random.Random(4)
    words = 'the sprouts were lovely this year but not as lovely as 1987 when your grandad boiled them for nine hours and'.split()
    y = 80
    while y < H - 60:
        line = ' '.join(r.choice(words) for _ in range(5)); d.text((40, y), line, font=ui.font(34), fill=(255, 255, 255)); y += 52
    return im
@functools.lru_cache(maxsize=4)
def voice_img():
    W, H = 640, 170; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, W - 1, H - 1), 60, fill=(60, 200, 110, 255))
    d.polygon([(50, 55), (50, 115), (100, 85)], fill=(255, 255, 255)); r = random.Random(2)
    for i in range(26): h = r.randint(10, 60); x = 130 + i * 14; d.rectangle((x, 85 - h / 2, x + 7, 85 + h / 2), fill=(255, 255, 255))
    d.text((W - 40, 85), '40:00', font=ui.font(44), fill=(255, 255, 255), anchor='rm'); return im

def room_(t): return lounge(t)
def nan_typing(t, x=0, z=1.0, mood='grin'):
    o = room_(t) + table(x, z + 1.0) + laptop(x, 2.1, z + 1.2) + sparks(t, x, 2.2, z + 1.4)
    return o + character(M(T(x, 0, z - .4)), NANW, P_(mouth=mood, eyes='wide', larm=(1.3 + tap(t), .1), rarm=(1.3 + tap(t + .1), .1), jump=.05 * abs(math.sin(t * 11))), t)
def ncam(sg): return frame_cam([(-2.2, 0, 1.0), (2.2, 0, 1.0)], (.75, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.3, height=6.4)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .45
    items = nan_typing(t)
    ov = [typing(t, 'Nan', 340)] + ([st('40 MINUTES', t, d * .45, size=120, y=500, bg=RED)] if b else [])
    return dict(items=items, cam=ncam(sg), env=lenv(), ov=ov, cap_y=1640, shake=.02)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t) + sofa(0, .4) + character(M(T(0, 0, 1.0)), DAD0, P_(**SIT, mouth='flat', eyes='wide', rarm=(1.3, .1), rprop=phone_hand, hpitch=.15), t)
    return dict(items=items, cam=fc(2.0, 1.4, sg, 40, 32, 4.8, .1), env=lenv(), ov=[typing(t, 'Nan', 340)] + ([st("HASN'T BLINKED", t, d * .45, size=100, y=500, bg=PURP)] if b else []), cap_y=1640)
def s_gran(t, d, G):
    sg = t / d; b = sg > .5; poke = .2 * max(0, math.sin(t * 2))
    items = room_(t) + arm(0, .6, '6a3a2a', 0) + character(M(T(0, 0, .8)), GRAN, P_(**SIT, mouth='flat', eyes='tired', larm=(1.3, .3), lprop=phone_hand, rarm=(1.2 + poke, -.25), hpitch=.2), t)
    return dict(items=items, cam=fc(2.0, 1.2, sg, 40, 34, 4.8, .1), env=lenv(), ov=[tag('GRANDAD: ONE FINGER', 300, size=84)] + ([st('ON THE FIRST LETTER', t, d * .5, size=88, y=450, bg=GOLD)] if b else []), cap_y=1640)
def s_dog(t, d, G):
    sg = t / d; b = sg > .45
    items = room_(t) + dg(M(T(0, 0, 1.6)), t, **SPOT, sit=True, s=1.6, eyes='open', wag=1)[0] + [box(M(T(0, .12, 3.2), S(.9, .1, 1.5)), hexc('1a1a1e'), .1, .05), box(M(T(0, .18, 3.2), S(.78, .02, 1.3)), (.6, .85, 1.0), .8, 0)]
    return dict(items=items, cam=fc(2.0, 2.0, sg, 40, 34, 4.4, .12), env=lenv(), ov=[typing(t, 'Dog', 340)] + ([st('WHERE DID HE GET A PHONE?', t, d * .45, size=70, y=500, bg=BLUE)] if b else []), cap_y=1640)
def s_choice(t, d, G):
    items = nan_typing(t)
    return dict(items=items, cam=ncam(0), env=lenv(), ov=[C.choice_ov(t, d, 'What does Nan send?', 'An essay', 'A voice note', t_count=(d - 1.9) / d, step=.45, y=1250)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .5
    items = room_(t) + sofa(0, .4) + character(M(T(0, 0, 1.0)), DAD0, P_(**SIT, mouth='flat', eyes='tired', rarm=(1.3, .1), rprop=phone_hand, hpitch=.15), t)
    ov = [C.banner_ov(t, 'A', 'An essay', y=140), (essay_img(), 540, int(1100 - 500 * sg), 1.0, .6)] + ([st('STILL READING', t, d * .5, size=100, y=1450, bg=RED)] if b else [])
    return dict(items=items, cam=fc(2.0, 1.4, sg, 40, 34, 4.8, .1), env=lenv(), ov=ov, cap_y=1700)
def s_B(t, d, G):
    sg = t / d; b = sg > .5
    items = room_(t) + table(0, 2.0) + character(M(T(0, 0, .8)), NANW, P_(mouth='open', talk=1, eyes='wide', rarm=(1.5, .1), rprop=phone_hand, hpitch=-.1), t)
    ov = [C.banner_ov(t, 'B', 'A voice note', y=140), (voice_img(), 540, 330, 1.0, .9 * pop(t, .1))] + ([st('"IS IT ON?"', t, d * .5, size=110, y=520, bg=BLUE)] if b else [])
    return dict(items=items, cam=fc(2.0, 1.4, sg, 40, 34, 5.0, .12), env=lenv(), ov=ov, cap_y=1640)
def s_arrive(t, d, G):
    sg = t / d; b = sg > .4; c = sg > .7
    items = room_(t) + sofa(0, .2)
    for x, sty in ((-1.6, DAD0), (1.6, GRAN)): items += character(M(T(x, 0, .8), Ry(-x * .1)), sty, P_(**SIT, mouth='shock' if c else 'flat', eyes='wide', rarm=(1.3, .1) if x < 0 else (.1, .05), larm=(1.3, .1) if x > 0 else (.1, .05), rprop=phone_hand if x < 0 else None, lprop=phone_hand if x > 0 else None), t)
    ov = ([(msg_img('Happy Christmas!'), 540, 380, 1.0, pop(t, d * .4))] if b else [typing(t, 'Nan', 380)]) + ([st("IT'S THE 27TH", t, d * .7, size=110, y=560, bg=RED)] if c else [])
    return dict(items=items, cam=fc(3.0, 1.2, sg, 40, 34, 5.0, .1), env=lenv(), ov=ov, cap_y=1640, flash=.4 if abs(sg - .4) < .04 else 0)
def s_loop(t, d, G):
    sg = t / d; items = nan_typing(t, mood='grin')
    return dict(items=items, cam=ncam(sg), env=lenv(), ov=[st('10 SECONDS LATER', t, .05, size=100, y=300, bg=PURP), typing(t, 'Nan', 470)], cap_y=1640)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] Nan's been typing in the family group chat. [flat] For forty minutes.", fn=s_hook, music=1.0, pad=.1, sfx=P((.02, 'whoosh', .4), (.45, 'boom', .4))),
    dict(say="[n] Dad's been watching the dots. [flat] He hasn't blinked since lunch.", fn=s_dad, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Grandad's typing back. With one finger. [flat] He's on the first letter.", fn=s_gran, music=1.0, pad=.1, sfx=P((.5, 'beep', .3),)),
    dict(say="[n] The dog's typing too. [flat] Nobody knows where he got a phone.", fn=s_dog, music=1.0, pad=.1, sfx=P((.45, 'notif', .4),)),
    dict(say="[n] So what does Nan send? You choose. A, an essay. B, a voice note. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.25, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] A. An essay. Four thousand words about the sprouts. [flat] Dad's still reading it.", fn=s_A, music=1.1, pad=.1, sfx=P((.05, 'boom', .4), (.5, 'sad_trombone', .3))),
    dict(say="[n] B. A voice note. [flat] Forty minutes of her saying, is it on?", fn=s_B, music=1.0, pad=.1, sfx=P((.05, 'boom', .4), (.5, 'notif', .4))),
    dict(say="[n] Then it arrives. [drama] Happy Christmas! [flat] It's the twenty-seventh.", fn=s_arrive, music=.6, pad=.15, sfx=P((.4, 'notif', .6), (.7, 'scratch', .4))),
    dict(say="[n] Ten seconds later,", fn=s_loop, music=1.0, pad=.0, sfx=P((.1, 'whoosh', .3),)),
]
