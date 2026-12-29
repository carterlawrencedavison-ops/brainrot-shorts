"""Short 209 — 'In this town, the New Year fireworks only go off if everyone in town is happy.'
2019: Mr Hale stubbed his toe, no fireworks; 2022: Nan lost at bingo, one sad sparkler. Ruby (10) checks everyone's happy every year.
This year at 11:50 one person isn't: Alfie from number nine. She tries a joke, the dog in a hat, Nan's dance. Then she asks what's wrong:
'nobody ever knocks on my door.' So the whole town knocks, two hundred people, one at a time. Midnight: he smiles, best fireworks ever.
'Who would you knock for?' ~52s story, original voice. Chat batch 2026-12-29 for 30 Dec.
Reusable: square(t, lit) night street with terrace + bunting, clip(h) clipboard, sparkler(h, t), door9(x, z) door with number sign."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import NAN, DAD, MUM
from v17 import pop, HALE
from v21 import GRANDAD
from v53 import folk
from v96 import terrace
from v169 import rocket, FCOL
from v123 import dg, SPOT
from v180 import clock_img
from v192 import cap, phat

OUTFILE = 'Short 209 - In This Town Fireworks Need Everyone Happy.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2090; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Twenty nineteen.': '2019.', 'Twenty twenty two.': '2022.', 'eleven fifty,': '11:50,', 'nine.': '9.', 'Two hundred': '200'}
HIGHLIGHT = ['happy.', 'fireworks.', 'ruby.', 'alfie.', 'knocks', 'knocked.', 'door.', 'smiled.', 'midnight.']

RUBY = dict(skin=SKIN2, shirt=hexc('e8a030'), sleeve=hexc('e8a030'), pants=hexc('3a3f6a'), hair=(hexc('8a3a1a'), 'long'), scale=0.8, seed=2091)
ALFIE = dict(skin=SKIN, shirt=hexc('5a6a7a'), sleeve=hexc('5a6a7a'), pants=hexc('2f3a4a'), hair=(hexc('3a2a1a'), 'curly'), scale=0.78, seed=2092)
DOOR = (-1.3, 0.0)  # terrace(1, z=-2): middle house door is at x-1.3, z 0.55

def clip(h):
    return [box(M(h, T(0, 0.1, 0.5), Rx(-0.9), S(0.9, 1.2, 0.08)), hexc('8a5a2a'), 0.1, 0.03), box(M(h, T(0, 0.12, 0.56), Rx(-0.9), S(0.75, 0.95, 0.02)), WHITE, 0.1, 0)]

def sparkler(t):
    def f(h):
        o = [box(M(h, T(0, 0.6, 0.4), S(0.06, 1.4, 0.06)), (0.5, 0.5, 0.5), 0.3, 0)]
        r = random.Random(int(t * 20))
        o += [ball(M(h, T(r.uniform(-0.15, 0.15), 1.35 + r.uniform(-0.1, 0.2), 0.4 + r.uniform(-0.1, 0.1)), S(0.07)), (1.0, 0.85, 0.4), 1.0) for _ in range(6)]
        return o
    return f

def street(t, lit=True, n=1):
    o = terrace(t, n, z=-2, lit=lit) + snow(t, (0, 0, 2), 30, 14)
    o += [box(M(T(x, 9.0 - 0.6 * math.sin((x + 8) / 16 * math.pi), 2.2), Rz(0.2), S(0.6, 0.6, 0.06)), (hexc('d42a2a'), hexc('ffd84a'), hexc('3a6ee0'))[i % 3], 0.2, 0)
          for i, x in enumerate(range(-8, 9, 2))]
    return o

def nenv(extra=None, k=1.0):
    L = [((0, 7, 8), (1.0 * k, 0.82 * k, 0.6 * k), 26)] + (extra or [])
    return env(NIGHT, lights=L, shadow_center=(0, 2, 1), shadow_size=24)

def scam(pts, side=0.06, up=0.16, fov=46, m=1.2, h=6.0, lift=0.0):
    return frame_cam(pts, (side, up, 1), fov=fov, margin=m, height=h, lift=lift)

def fw(t, t0=0.0, n=5, z=-9.0, y=14.0):
    items, lights = [], []
    for i, (x, dt) in enumerate(((-5, 0.0), (0, 0.3), (5, 0.6), (-2.5, 0.9), (3, 1.2))[:n]):
        for k in range(3):
            it, li = rocket((x, y, z), t, t0 + dt + k * 1.6, FCOL[(i + k) % 5], h=5.0, r=3.8)
            items += it; lights += li
    return items, lights

def s1(t, d, G):
    sg = t / d
    items = street(t)
    for i, x in enumerate((-5.0, -3.0, -1.0, 1.0, 3.0, 5.0)):
        items += character(M(T(x, 0, 2.4 + (i % 2) * 1.4), Ry(0.15 * math.sin(i))), folk(60 + i), dict(mouth='grin', eyes='happy', larm=(1.0, 0.5), rarm=(1.0, 0.5)), t)
    if sg > 0.6:
        it, li = fw(t, d * 0.6); items += it
    c = scam([(-5.5, 0, 2.4), (5.5, 0, 3.8)], 0.05, 0.2, 48, 1.05, 10.0)
    ov = [(ui.label_tag('IN THIS TOWN...', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 380)]
    if sg > 0.35: ov.append((ui.stamp('EVERYONE HAPPY = FIREWORKS', bg=(200, 35, 45), size=72), 540, 500, 1.0, pop(t, d * 0.35)))
    return dict(items=items, cam=c, env=nenv(), ov=ov, cap_y=1500)

def s2(t, d, G):
    sg = t / d
    hop = abs(math.sin(t * 7)) * 0.4
    items = street(t) + character(M(T(0, hop, 3.0)), HALE, dict(mouth='shock', eyes='closed', lleg=1.2, larm=(1.6, 0.7), rarm=(1.6, 0.7), sweat=1.0), t)
    c = scam([(-1.6, 0, 3.0), (1.6, 0, 3.0)], 0.05, 0.12, 42, 1.3, 9.6)
    ov = [(ui.stamp('2019', bg=(20, 20, 30), fg=(255, 210, 60), size=110), 540, 360, 1.0, pop(t, 0.05))]
    if sg > 0.65: ov.append((ui.stamp('NO FIREWORKS', bg=(90, 90, 100), size=86), 540, 490, 1.0, pop(t, d * 0.65)))
    return dict(items=items, cam=c, env=nenv(k=0.8), ov=ov, cap_y=1500)

def s3(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(0, 0, 3.0)), NAN, dict(mouth='sad', eyes='tired', rarm=(1.5, 0.2), rprop=sparkler(t) if sg > 0.55 else None), t)
    c = scam([(-1.6, 0, 3.0), (1.6, 0, 3.0)], 0.05, 0.12, 42, 1.3, 9.6)
    ov = [(ui.stamp('2022', bg=(20, 20, 30), fg=(255, 210, 60), size=110), 540, 360, 1.0, pop(t, 0.05))]
    if sg > 0.55: ov.append((ui.label_tag('1 SAD SPARKLER', bg=(255, 255, 255), size=60), 540, 480))
    return dict(items=items, cam=c, env=nenv(k=0.8), ov=ov, cap_y=1500)

def s4(t, d, G):
    sg = t / d
    items = street(t) + character(M(T(0, 0, 3.6)), RUBY, dict(mouth='grin', eyes='happy', rarm=(1.5, 0.15), rprop=clip, talk=0.3), t)
    c = scam([(-1.3, 0, 3.6), (1.3, 0, 3.6)], 0.05, 0.12, 40, 1.3, 6.0)
    ov = [(ui.label_tag('RUBY, 10', bg=(255, 255, 255), size=60), 540, 420)]
    if sg > 0.45: ov.append((ui.stamp('HAPPINESS CHECKER', bg=(40, 160, 90), size=86), 540, 560, 1.0, pop(t, d * 0.45)))
    return dict(items=items, cam=c, env=nenv(), ov=ov, cap_y=1500)

def s5(t, d, G):
    sg = t / d
    ta = cap(G, 'alfie', d * 0.55)
    items = street(t) + [box(M(T(DOOR[0], 0.2, 1.1), S(2.4, 0.4, 1.0)), hexc('9a9aa0'), 0.1, 0.03)]
    items += character(M(T(DOOR[0], 0.4, 1.2)), ALFIE, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='sad', eyes='tired', hpitch=0.25, larm=(0.5, 0.2), rarm=(0.5, 0.2)), t)
    c = scam([(DOOR[0] - 1.6, 0, 1.2), (DOOR[0] + 1.6, 0, 1.2)], 0.1, 0.14, 42, 1.3, 6.0)
    ov = [(clock_img('23:50'), 540, 420)]
    if t > ta - 0.05: ov.append((ui.label_tag('ALFIE, NUMBER 9', bg=(255, 255, 255), size=60), 540, 560))
    return dict(items=items, cam=c, env=nenv(k=0.7), ov=ov, cap_y=1500)

def s6(t, d, G):
    sg = t / d
    tj = cap(G, 'joke', d * 0.25); td = cap(G, 'dog', d * 0.5); tn = cap(G, 'dance', d * 0.78)
    items = street(t) + [box(M(T(DOOR[0], 0.2, 1.1), S(2.4, 0.4, 1.0)), hexc('9a9aa0'), 0.1, 0.03)]
    items += character(M(T(DOOR[0], 0.4, 1.2)), ALFIE, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='tired', larm=(0.5, 0.2), rarm=(0.5, 0.2)), t)
    if t < td - 0.05:
        items += character(M(T(DOOR[0] + 2.6, 0, 2.8), Ry(-0.7)), RUBY, dict(mouth='open', eyes='happy', talk=0.8, larm=(1.4, 0.6), rarm=(1.4, 0.6)), t)
        lab = 'A JOKE'
    elif t < tn - 0.05:
        dm = M(T(DOOR[0] + 2.4, 0, 2.6), Ry(-0.7))
        items += dg(dm, t, **SPOT, sit=True, happy=True, s=1.2)[0]
        items += [box(M(T(DOOR[0] + 2.2, 3.05 + i * 0.25, 2.8), S(0.6 - i * 0.12, 0.27, 0.6 - i * 0.12)), hexc('3a6ee0') if i % 2 == 0 else hexc('ffd84a'), 0.1, 0.05) for i in range(4)]
        lab = 'THE DOG IN A HAT'
    else:
        a = math.sin(t * 8)
        items += character(M(T(DOOR[0] + 2.6, 0.2 * abs(a), 2.8), Ry(-0.7 + 0.4 * a)), NAN, dict(mouth='grin', eyes='happy', larm=(2.4, 0.3 + 0.3 * a), rarm=(2.4, 0.3 - 0.3 * a), lean=0.2 * a), t)
        lab = "NAN'S DANCE"
    c = scam([(DOOR[0] - 1.4, 0, 1.2), (DOOR[0] + 3.6, 0, 2.8)], 0.1, 0.14, 44, 1.2, 6.0)
    ov = [(ui.label_tag(lab, bg=(255, 255, 255), size=60), 540, 420), (ui.stamp('NOTHING', bg=(90, 90, 100), size=80, rot=-6), 540, 560)]
    return dict(items=items, cam=c, env=nenv(k=0.7), ov=ov, cap_y=1500)

def s7(t, d, G):
    sg = t / d
    tk = cap(G, 'knocks', d * 0.75)
    items = street(t) + [box(M(T(DOOR[0], 0.2, 1.1), S(2.4, 0.4, 1.0)), hexc('9a9aa0'), 0.1, 0.03)]
    items += character(M(T(DOOR[0], 0.4, 1.2)), ALFIE, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='sad', eyes='open', talk=0.5 if sg > 0.4 else 0, larm=(0.5, 0.2), rarm=(0.5, 0.2)), t)
    items += character(M(T(DOOR[0] + 1.9, 0, 2.2), Ry(-0.9)), RUBY, dict(lleg=-1.5, rleg=-1.5, jump=-0.5, mouth='flat', eyes='open', hyaw=-0.2), t)
    c = scam([(DOOR[0] - 1.2, 0, 1.2), (DOOR[0] + 2.6, 0, 2.2)], 0.15, 0.1, 40, 1.3, 4.6)
    ov = []
    if t > tk - 0.6: ov.append((ui.label_tag('"NOBODY EVER KNOCKS ON MY DOOR"', bg=(255, 255, 255), size=48), 540, 440))
    return dict(items=items, cam=c, env=nenv(k=0.6), ov=ov, cap_y=1500)

def s8(t, d, G):
    sg = t / d
    items = street(t) + [box(M(T(DOOR[0], 0.2, 1.1), S(2.4, 0.4, 1.0)), hexc('9a9aa0'), 0.1, 0.03)]
    items += character(M(T(DOOR[0], 0.4, 0.9)), ALFIE, dict(mouth='shock', eyes='wide'), t)
    for i in range(14):
        x = DOOR[0] + 1.6 + i * 1.5; z = 1.8 + 0.25 * math.sin(i)
        st = (RUBY, NAN, HALE, DAD, MUM, GRANDAD)[i] if i < 6 else folk(70 + i)
        knock = i == 0 and math.sin(t * 9) > 0
        items += character(M(T(x, 0, z), Ry(-1.4)), st, dict(mouth='smile', eyes='happy', rarm=(1.6, 0.1) if knock else (0.3, 0.1)), t)
    c = scam([(DOOR[0] - 1.2, 0, 1.0), (DOOR[0] + 6.5, 0, 2.0)], 0.75, 0.14, 46, 1.05, 6.0)
    ov = [(ui.stamp('THE WHOLE TOWN KNOCKED', bg=(40, 160, 90), size=78), 540, 420, 1.0, pop(t, 0.1))]
    if sg > 0.45: ov.append((ui.label_tag('200 PEOPLE. ONE AT A TIME.', bg=(255, 255, 255), size=54), 540, 560))
    return dict(items=items, cam=c, env=nenv(), ov=ov, cap_y=1500)

def s9(t, d, G):
    sg = t / d
    ts = cap(G, 'smiled', d * 0.3)
    items = street(t)
    items += character(M(T(DOOR[0], 0, 2.6)), ALFIE, dict(mouth='grin' if t > ts else 'flat', eyes='happy' if t > ts else 'open', larm=(2.2, 0.4) if t > ts + 0.6 else (0.3, 0.1), rarm=(2.2, 0.4) if t > ts + 0.6 else (0.3, 0.1)), t)
    items += character(M(T(DOOR[0] + 2.0, 0, 3.0), Ry(-0.3)), RUBY, dict(mouth='grin', eyes='happy', larm=(2.2, 0.4), rarm=(2.2, 0.4)), t)
    lights = []
    if t > ts:
        it, lights = fw(t, ts, n=5, z=-9.0, y=15.0); items += it
    c = dict(eye=(DOOR[0] + 1.0, 2.6, 15.0), target=(DOOR[0] + 1.0, 9.0, -2.0), fov=56)
    ov = [(clock_img('00:00'), 540, 400)]
    if sg > 0.6: ov.append((ui.stamp('BEST FIREWORKS EVER', bg=(200, 35, 45), size=80), 540, 550, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=nenv(lights[:6]), ov=ov, cap_y=1780, flash=max(0, 0.5 - (t - ts) * 2) if t > ts else 0)

def s10(t, d, G):
    items = street(t)
    items += character(M(T(DOOR[0], 0, 2.4)), ALFIE, dict(mouth='smile', eyes='happy'), t) + character(M(T(DOOR[0] + 1.8, 0, 2.6), Ry(-0.3)), RUBY, dict(mouth='smile', eyes='happy'), t)
    it, li = fw(t, 0.0, n=3, z=-9.0, y=15.0); items += it
    c = dict(eye=(DOOR[0] + 1.0, 2.6, 15.0), target=(DOOR[0] + 1.0, 9.0, -2.0), fov=56)
    ov = [(ui.stamp('WHO WOULD YOU KNOCK FOR?', bg=(60, 40, 140), size=72), 540, 430, 1.0, pop(t, 0.1))]
    return dict(items=items, cam=c, env=nenv(li[:6]), ov=ov, cap_y=1780)

SHOTS = [
    dict(say="[n] In this town, the New Year fireworks only go off if everyone in town is happy.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[flat] Twenty nineteen. Mr Hale stubbed his toe. No fireworks.", fn=s2, music=0.7),
    dict(say="[flat] Twenty twenty two. Nan lost at bingo. Just one sad sparkler.", fn=s3, music=0.7),
    dict(say="[n] Me? I'm Ruby. Every year, I check that everyone's happy.", fn=s4),
    dict(say="[drama] This year, at eleven fifty, one person isn't. [n] Alfie. From number nine.", fn=s5, music=0.5),
    dict(say="[n] I tried everything. A joke. The dog in a hat. Nan's dance.", fn=s6, music=0.8),
    dict(say="[n] Then I asked him what was wrong. [sad] He said, nobody ever knocks on my door.", fn=s7, music=0.4),
    dict(say="[n] So the whole town knocked. [up] Two hundred people. One at a time.", fn=s8, music=1.0, sfx=lambda d, v: [(0.2, 'door', 0.5), (0.9, 'door', 0.4)]),
    dict(say="[n] Midnight. [hype] He smiled. [up] Best fireworks this town has ever seen.", fn=s9, music=1.2, sfx=lambda d, v: [(0.3 * d, 'boom', 0.9), (0.6 * d, 'cheer', 0.6)]),
    dict(say="[n] Who would you knock for?", fn=s10, pad=1.0, music=1.0),
]
