"""Short 70 — 'In this town, everyone has a theme tune that plays when they walk into a room.' Mr Hale's is horror music (nobody sits at the front); the postman's is shark music (every dog already knows); Nan's is heavy metal (she's eighty-four); surprise parties don't exist. Jamie has no theme tune: he walks in and nothing; teachers mark him absent while he's talking. Christmas concert: the whole town walks into the school hall at once, two hundred theme tunes; the choir can't hear the piano, Nan headbangs in the front row, the windows crack. The mayor: 'we need someone with no tune.' Jamie walks on stage: silence, the town hears the quiet for the first time. He sings, no music, and two hundred people sing along. Turns out he does have a theme tune: it's everyone else singing it. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, NAN, dog
from v17 import classroom, class_env, kids, DESKS, HALE
from v19 import pop
from v53 import hall, hall_env, STAGE_Y, audience, ROWS
from v64 import tag, st, folk, street, day_env

OUTFILE = 'Short 70 - Theme Tunes.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 94; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 700; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'eighty-four.': '84.', 'Two hundred': '200', 'two hundred': '200'}
HIGHLIGHT = ['tune', 'tune.', 'horror', 'shark', 'metal.', 'jamie.', 'silence.', 'nothing.', 'absent.', 'quiet.', 'crack.', 'sing', 'along.', 'it.', 'same', 'time.']

JAMIE = dict(skin=SKIN2, shirt=hexc('3a8f4a'), sleeve=hexc('3a8f4a'), pants=hexc('2b2f3a'), hair=(hexc('3a2a1d'), 'curly'), scale=0.8, seed=701)
POSTIE = dict(skin=SKIN, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('2b2f3a'), hair=(hexc('5c3317'), 'flat'), hat=('cap', hexc('d42a2a')), seed=702)
MAYOR = dict(skin=SKIN3, shirt=hexc('22222a'), sleeve=hexc('22222a'), pants=hexc('22222a'), hair=(hexc('cccccc'), 'flat'), tie=hexc('d4a020'), seed=703)
NANM = dict(NAN, shirt=hexc('1a1a20'), sleeve=hexc('1a1a20'))
NOTE_COLS = [(1.0, 0.3, 0.5), (0.3, 0.7, 1.0), (1.0, 0.85, 0.2), (0.4, 0.95, 0.5), (0.8, 0.4, 1.0)]

# ---------- music notes ----------
def note(x, y, z, col, s=1.0, rot=0.0):
    m = M(T(x, y, z), Rz(rot), S(s))
    return [ball(M(m, S(0.55, 0.42, 0.3)), col, 0.6),
            box(M(m, T(0.25, 0.75, 0), S(0.09, 1.5, 0.09)), col, 0.6, 0),
            box(M(m, T(0.48, 1.38, 0), Rz(-0.5), S(0.5, 0.14, 0.09)), col, 0.6, 0)]

def notes(x, z, t, y0=4.5, n=4, col=None, seed=0, spread=1.6, s=0.8):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        ph = (t * 0.6 + i / n + rng.random() * 0.2) % 1.0
        c = col or NOTE_COLS[(seed + i) % len(NOTE_COLS)]
        out += note(x + rng.uniform(-spread, spread) + 0.3 * math.sin(t * 3 + i), y0 + ph * 3.0, z + rng.uniform(-0.3, 0.3), c, s * (0.6 + 0.4 * (1 - ph)), 0.3 * math.sin(t * 4 + i))
    return out

def song(txt, y=1480, bg=(30, 30, 40), t=None, t0=0.0):
    img = ui.label_tag('THEME TUNE: ' + txt, bg=bg, fg=(255, 220, 80), size=52)
    return (img, 540, y, 1.0, pop(t, t0) if t is not None else 1.0)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t, 0)
    people = [(-2.8, 0.6, 0.4, 1), (0.2, -0.8, 0.0, 2), (3.0, 0.8, -0.4, 4)]
    for k, (x, z, yaw, i) in enumerate(people):
        items += character(M(T(x, 0, z), Ry(yaw)), folk(i), dict(mouth='grin', eyes='happy', walk=0.6), t)
        if t > d * (0.3 + 0.1 * k):
            items += notes(x, z, t, y0=5.2, n=3, seed=k * 3)
    c = frame_cam([(-2.8, 0, 0.6), (3.0, 0, 0.8)], (0.0, 0.1, 1), fov=40, margin=1.3, height=9.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.55: ov.append(st('EVERYONE HAS A THEME TUNE', t, d * 0.55, bg=(120, 60, 200), size=60))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_hale(t, d, G):
    sg = t / d
    items = classroom(t)
    items += character(M(T(0, 0, -2.0), Ry(0.0)), HALE, dict(mouth='flat', eyes='open', walk=0.4), t)
    items += notes(0, -2.0, t, y0=5.4, n=4, col=(0.75, 0.1, 0.1), seed=9)
    c = frame_cam([(0, 0, -2.0)], (0.0, 0.12, 1), fov=42, margin=1.7, height=7.5)
    fl = 0.6 if (sg > 0.5 and int(t * 4) % 5 == 0) else 0
    ov = [tag('MR HALE, MATHS'), song('HORROR', t=t, t0=0.25)]
    if sg > 0.55: ov.append(st('FRONT ROW: EMPTY', t, d * 0.55, size=74, y=1300))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, flash=fl, flash_col=(1, 0.2, 0.2), shake=0.2 if fl else 0, cap_y=1660)

def s_postie(t, d, G):
    sg = t / d
    items = street(t, 10)
    items += character(M(T(-1.6, 0, 0.4), Ry(0.35)), POSTIE, dict(mouth='flat', eyes='wide', walk=0.5, rarm=(1.0, -0.2), rprop=item_prop(WHITE, (0.9, 0.6, 0.1))), t)
    items += notes(-1.6, 0.4, t, y0=5.2, n=3, col=(0.2, 0.4, 0.9), seed=4)
    for k, x in enumerate((1.6, 3.2)):
        items += dog(M(T(x, 0, -0.6 + k * 1.2), Ry(-1.2)), t, mood='angry' if sg > 0.4 else 'happy')
    c = frame_cam([(-1.6, 0, 0.4), (3.2, 0, 0.6)], (0.0, 0.12, 1), fov=40, margin=1.35, height=6.5)
    ov = [tag('THE POSTMAN'), song('SHARK MUSIC', t=t, t0=0.25)]
    if sg > 0.55: ov.append(st('THE DOGS KNOW', t, d * 0.55, bg=(40, 90, 170), size=86, y=1300))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1660)

def s_nan(t, d, G):
    sg = t / d
    items = lounge(t)
    bang = math.sin(t * 14)
    items += character(M(T(0, 0, -1.0), Ry(0.0)), NANM, dict(mouth='open', eyes='closed', hpitch=0.35 * bang, larm=(2.8, 0.5), rarm=(2.8, -0.5), jump=0.15 * abs(bang)), t)
    items += notes(0, -1.0, t, y0=5.4, n=5, col=(1.0, 0.25, 0.1), seed=12, spread=2.0)
    c = frame_cam([(0, 0, -1.0)], (0.0, 0.12, 1), fov=40, margin=1.8, height=6.8)
    ov = [tag('NAN'), song('HEAVY METAL', t=t, t0=0.2)]
    if sg > 0.55: ov.append(st("SHE'S 84", t, d * 0.55, size=110, y=1300))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.25 * abs(bang), cap_y=1680)

def s_party(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -4.0)
    for k, x in enumerate((-3.0, -1.0, 1.0, 3.0)):
        items += character(M(T(x, 0, -2.0 + 0.3 * (k % 2)), Ry(0.0)), folk(k + 3), dict(mouth='flat', eyes='tired', larm=(1.6, 0.2), rarm=(1.6, -0.2)), t)
    items += notes(0, -2.0, t, y0=6.0, n=4, seed=20, spread=3.0)
    c = frame_cam([(-3.0, 0, -2.0), (3.0, 0, -2.0)], (0.0, 0.12, 1), fov=40, margin=1.25, height=7.0)
    ov = [tag('SURPRISE PARTIES')]
    if sg > 0.3: ov.append(st("DON'T EXIST", t, d * 0.3, bg=(30, 30, 40), size=100, y=1340))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1680)

def s_me(t, d, G):
    sg = t / d
    items = street(t, 20)
    items += character(M(T(0, 0, 0), Ry(0.0)), JAMIE, dict(mouth='flat', eyes='open', walk=0.5 if sg < 0.5 else 0, hyaw=0.2 * math.sin(t * 1.5)), t)
    c = frame_cam([(0, 0, 0)], (0.0, 0.1, 1), fov=40, margin=2.0, height=5.0)
    ov = [tag('JAMIE, 11')]
    if sg > 0.35: ov.append(song('NONE', t=t, t0=d * 0.35, bg=(200, 40, 50), y=1300))
    if sg > 0.65: ov.append(st('TOTAL SILENCE', t, d * 0.65, bg=(30, 30, 40), size=90, y=1460))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1680)

def s_absent(t, d, G):
    sg = t / d
    items = classroom(t)
    items += character(M(T(-2.6, 0, -7.0), Ry(0.4)), HALE, dict(mouth='flat', eyes='open', larm=(1.2, 0.2), lprop=item_prop(hexc('f0f0f0'), (0.9, 1.2, 0.1))), t)
    items += character(M(T(2.0, 0, -6.0), Ry(-0.4)), JAMIE, dict(mouth='open', eyes='wide', talk=1.0, larm=(2.9, 1.0), rarm=(0.3, -0.1), jump=0.3 * abs(math.sin(t * 6))), t)
    c = frame_cam([(-2.6, 0, -7.0), (2.0, 0, -6.0)], (0.0, 0.3, 1), fov=40, margin=1.45, height=6.5)
    ov = [tag('REGISTER')]
    if sg > 0.3: ov.append(st('JAMIE: ABSENT', t, d * 0.3, size=90, y=1300))
    if sg > 0.5: ov.append(tag('EVERY DAY', 1480, dark=True))
    if sg > 0.75: ov.append(tag("MUM: 'JASON?'", 470, dark=True))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1700)

def hall_scene(t, mood=None, stand=0.0, crowd_notes=0.0):
    items = hall(t) + audience(t, mood=mood, stand=stand)
    if crowd_notes > 0:
        for i, (x, z) in enumerate(ROWS):
            if (i * 7) % 10 < 10 * crowd_notes:
                items += notes(x, z, t, y0=5.0, n=2, seed=30 + i, spread=0.8, s=0.7)
    return items

def s_concert(t, d, G):
    sg = t / d
    items = hall(t)
    for k in range(8):
        x = -7 + k * 2.0
        z = 12 - ((t * 3 + k * 1.3) % 6)
        items += character(M(T(x, 0, z), Ry(math.pi)), folk(k + 10), dict(walk=0.7, mouth='grin', eyes='happy'), t)
    items += audience(t)
    c = dict(eye=(0.0, 11.0, -8.0), target=(0.0, 2.5, 7.0), fov=56)
    ov = [tag('THE CHRISTMAS CONCERT')]
    if sg > 0.5: ov.append(st('WHOLE TOWN', t, d * 0.5, bg=(200, 40, 50), size=100, y=1380))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1640)

def s_chaos(t, d, G):
    sg = t / d
    items = hall_scene(t, mood=lambda i: dict(mouth='open', eyes='wide'), crowd_notes=min(1.0, 0.2 + sg * 1.5))
    c = dict(eye=(0.0, 11.0, -7.5), target=(0.0, 3.0, 5.0), fov=56)
    ov = [tag('200 THEME TUNES')]
    if sg > 0.55: ov.append(st('AT THE SAME TIME', t, d * 0.55, size=86, y=1380))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, shake=0.15 + 0.5 * sg, cap_y=1640)

def s_choir(t, d, G):
    sg = t / d
    items = hall_scene(t, mood=lambda i: dict(mouth='open', eyes='wide') if i != 2 else dict(mouth='open', eyes='closed', hpitch=0.35 * math.sin(t * 14), rprop=None, larm=(2.8, 0.5), rarm=(2.8, -0.5)), crowd_notes=0.0)
    items += notes(0, -9.0, t, y0=STAGE_Y + 5.2, n=6, seed=60, spread=5.0)
    for k, x in enumerate((-4.5, -1.5, 1.5, 4.5)):
        items += character(M(T(x, STAGE_Y, -9.0), Ry(0.0)), folk(k + 20, shirt=hexc('7a1c2c'), sleeve=hexc('7a1c2c')), dict(mouth='open', eyes='wide', larm=(1.0, 0.8), rarm=(1.0, -0.8)), t)
    if sg < 0.62:
        c = dict(eye=(-1.5, 9.5, 6.0), target=(-1.0, STAGE_Y + 3.0, -9.0), fov=50)
    else:
        c = dict(eye=(-1.5, STAGE_Y + 3.2, -5.5), target=(-1.5, 3.4, 1.5), fov=48)
    lab = "CHOIR: CAN'T HEAR THE PIANO" if sg < 0.65 else 'NAN: FRONT ROW, HEADBANGING'
    ov = [tag(lab, size=48)]
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, shake=0.4, cap_y=1640)

def s_crack(t, d, G):
    sg = t / d
    items = hall_scene(t, mood=lambda i: dict(mouth='shock', eyes='wide'), crowd_notes=1.0)
    items += character(M(T(0, STAGE_Y, -7.5), Ry(0.0)), MAYOR, dict(mouth='open', eyes='wide', talk=1.0, larm=(2.2, 1.2), rarm=(2.2, -1.2)), t)
    c = dict(eye=(0.0, 9.5, 5.0), target=(0.0, STAGE_Y + 3.2, -7.5), fov=50)
    fl = 0.7 if sg < 0.12 else 0
    ov = [tag('THE WINDOWS CRACK')]
    if sg > 0.45: ov.append(st('WE NEED SOMEONE WITH NO TUNE', t, d * 0.45, bg=(30, 30, 40), size=56, y=1380))
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, flash=fl, shake=0.6 if sg < 0.4 else 0.2, cap_y=1640)

def s_stage(t, d, G):
    sg = t / d
    items = hall(t) + audience(t, mood=lambda i: dict(mouth='flat', eyes='open', rprop=None))
    items += character(M(T(0, STAGE_Y, -7.0), Ry(0.0)), JAMIE, dict(mouth='flat', eyes='open', walk=0.5 if sg < 0.3 else 0), t)
    k = ease(sg)
    c = dict(eye=(0.0, STAGE_Y + 4.5, lerp(3.0, 1.0, k)), target=(0.0, STAGE_Y + 2.6, -7.0), fov=44)
    ov = []
    if sg > 0.3: ov.append(st('SILENCE', t, d * 0.3, bg=(30, 30, 40), size=120, y=1300))
    if sg > 0.6: ov.append(tag('FIRST TIME IN HISTORY', 400, dark=True))
    return dict(items=items, cam=c, env=hall_env(t, dim=0.4), ov=ov, cap_y=1640)

def s_sing(t, d, G):
    sg = t / d
    stand = 1.0 if sg > 0.5 else 0.0
    items = hall(t) + audience(t, mood=lambda i: dict(mouth='open', eyes='happy', rprop=None), stand=stand)
    items += character(M(T(0, STAGE_Y, -7.0), Ry(0.0)), JAMIE, dict(mouth='open', eyes='closed', talk=1.0, larm=(1.8, 0.7), rarm=(1.8, -0.7)), t)
    items += notes(0, -7.0, t, y0=STAGE_Y + 4.6, n=3, col=(1.0, 0.85, 0.2), seed=40)
    if sg < 0.5:
        c = dict(eye=(0.0, STAGE_Y + 4.0, 0.5), target=(0.0, STAGE_Y + 2.6, -7.0), fov=44)
    else:
        c = dict(eye=(0.0, 12.0, -9.5), target=(0.0, 2.5, 6.0), fov=55)
    ov = []
    if sg < 0.5 and sg > 0.2: ov.append(tag('NO MUSIC. JUST ME.', 400, dark=True))
    if sg > 0.55: ov.append(st('200 PEOPLE SING ALONG', t, d * 0.55, bg=(60, 150, 60), size=70, y=1380))
    return dict(items=items, cam=c, env=hall_env(t, dim=0.2), ov=ov, cap_y=1640)

def s_end(t, d, G):
    sg = t / d
    items = street(t, 30)
    items += character(M(T(0, 0, 0.5), Ry(0.0)), JAMIE, dict(mouth='grin', eyes='happy', walk=0.5), t)
    for k, (x, z) in enumerate([(-3.0, -1.0), (3.0, -1.0), (-1.6, -2.6), (1.6, -2.6)]):
        items += character(M(T(x, 0, z), Ry(-0.15 * x)), folk(k + 30), dict(mouth='open', eyes='happy', walk=0.5, larm=(1.4, 0.5)), t)
    items += notes(0, 0.5, t, y0=4.6, n=5, seed=50, spread=3.0)
    c = frame_cam([(-3.0, 0, -1.0), (3.0, 0, -1.0), (0, 0, 0.5)], (0.0, 0.12, 1), fov=40, margin=1.25, height=7.0)
    ov = [(ui.label_tag('MY THEME TUNE: EVERYONE', bg=(60, 150, 60), fg=(255, 230, 90), size=48), 540, 330, 1.0, pop(t, 0.3))]
    if sg > 0.6: ov.append(tag("WHAT'S YOUR THEME TUNE?", 1460, dark=True, size=50))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1680)

SHOTS = [
    dict(say="[drama] In this town, [flat] everyone has a theme tune that plays when they walk into a room.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.3, 'ding', 0.4), (d * 0.4, 'ding', 0.4), (d * 0.5, 'ding', 0.4), (d * 0.55, 'thud', 0.5)]),
    dict(say="[n] Mr Hale's is horror music. [flat] Nobody sits at the front.", fn=s_hale, music=0.7,
         sfx=lambda d, v: [(0.05, 'riser', 0.5), (d * 0.55, 'boom', 0.5)]),
    dict(say="[n] The postman's is shark music. [flat] Every dog in town already knows.", fn=s_postie, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'thud', 0.5)]),
    dict(say="[n] Nan's is heavy metal. [flat] She's eighty-four.", fn=s_nan, music=1.0,
         sfx=lambda d, v: [(0.05, 'boom', 0.6), (d * 0.55, 'ding', 0.5)]),
    dict(say="[n] And surprise parties? [flat] They don't exist. [n] You can hear the birthday boy from the car park.", fn=s_party, music=1.0, pad=0.3,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.4, 'sad_trombone', 0.35)]),
    dict(say="[n] Me? I'm Jamie. [flat] I don't have a theme tune. [n] I walk in, and nothing. [flat] Total silence.", fn=s_me, music=0.3,
         sfx=lambda d, v: [(d * 0.35, 'pop', 0.5), (d * 0.65, 'thud', 0.4)]),
    dict(say="[n] Teachers mark me absent. [flat] Every day. Even while I'm talking. [n] My own mum calls me Jason.", fn=s_absent, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'buzz', 0.4), (d * 0.65, 'pop', 0.4)]),
    dict(say="[drama] But one day, [n] the whole town walks into the school hall for the Christmas concert.", fn=s_concert, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'boom', 0.5)]),
    dict(say="[n] Two hundred theme tunes. [drama] At the same time.", fn=s_chaos, music=1.2,
         sfx=lambda d, v: [(0.05, 'scratch', 0.5), (d * 0.3, 'huss', 0.4), (d * 0.55, 'boom', 0.6)]),
    dict(say="[n] The choir can't hear the piano. [n] The piano can't hear the choir. [flat] Nan's headbanging in the front row.", fn=s_choir, music=1.2,
         sfx=lambda d, v: [(0.05, 'buzz', 0.4), (d * 0.6, 'boom', 0.5)]),
    dict(say="[drama] The windows crack. [n] The mayor screams, we need someone with no tune!", fn=s_crack, music=1.0,
         sfx=lambda d, v: [(0.05, 'snap', 0.7), (0.1, 'boom', 0.6), (d * 0.45, 'riser', 0.4)]),
    dict(say="[n] So I walk on stage. [flat] Silence. [n] For the first time ever, the whole town hears the quiet.", fn=s_stage, music=0.0, pad=0.4,
         sfx=lambda d, v: [(d * 0.3, 'power_down', 0.4)]),
    dict(say="[n] Then I start singing. No music. Just me. [up] And two hundred people sing along.", fn=s_sing, music=0.8, pad=0.4,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.5, 'cheer', 0.7)]),
    dict(say="[n] Turns out I do have a theme tune. [flat] It's everyone else singing it. [q] What would yours be? Tell me.", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.6, 'ding', 0.5)]),
]
