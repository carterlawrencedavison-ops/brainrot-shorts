"""Short 83 — 'In this town, every time someone tells a joke that isn't funny, a cricket appears.' Dad has four hundred in the garden (all his); Christmas crackers banned since 1998 (the Great Cricket Christmas); the comedy club is just a field now, a very loud field. Ade has never told a joke in his life: too scared. Christmas Day, Grandad turns ninety and all he wants is one good laugh. Uncle Gary: cricket. Mum: cricket. Dad tries eleven: eleven crickets. The room is so full you can't hear the telly. Everyone looks at Ade; he's only got one joke, from a cracker: 'What do you call a snowman with a six pack? An abdominal snowman.' A cricket appears... then Grandad laughs so hard his teeth fall out, then the cricket laughs, then all of them. Turns out crickets had waited forty years for a joke they actually liked. Now they come every Christmas, just to hear it. 'What's your worst cracker joke?' ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD
from v21 import GRANDAD, GARY
from v19 import pop
from v64 import tag, st, folk, day_env, to_screen, bubble_img

OUTFILE = 'Short 83 - Bad Jokes Make Crickets.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 830; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'nineteen eighty-six.': '1986.', 'four hundred': '400', 'nineteen ninety-eight.': '1998.', 'ninety.': '90.', 'eleven.': '11.', 'Eleven': '11', 'forty years': '40 years', 'six pack?': 'six pack?'}
HIGHLIGHT = ['cricket.', 'cricket', 'crickets.', 'his.', '1998.', 'field.', 'ade.', 'joke.', 'scared.', '1986.', '90.', 'laugh.', '11', 'telly.',
             'cracker.', 'snowman.', 'out.', 'them.', 'liked.', 'it.', 'joke?']

ADE = dict(skin=SKIN3, shirt=hexc('f2c94c'), sleeve=hexc('f2c94c'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'flat'), scale=0.8, seed=831)
GRAN90 = dict(GRANDAD, head_extra=lambda hd: [box(M(hd, T(0, 0.8, 0), S(1.25, 0.45, 1.25)), hexc('f2c94c'))])
DADX = dict(DAD, hat=('santa', hexc('d42a2a')))
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)

# ---------- props ----------
def cricket(m, t=0.0, laugh=False, ph=0.0):
    g = hexc('3f6b2a'); dk = hexc('2a4a1a')
    hop = abs(math.sin(t * (12 if laugh else 3) + ph)) * (0.35 if laugh else 0.08)
    b = M(m, T(0, hop, 0))
    out = [box(M(b, T(0, 0.3, 0), S(0.5, 0.35, 0.9)), g, 0, 0.08), box(M(b, T(0, 0.38, 0.55), S(0.38, 0.32, 0.32)), dk, 0, 0.06)]
    for s in (-1, 1):
        out.append(box(M(b, T(0.3 * s, 0.35, -0.25), Rz(0.9 * s), S(0.08, 0.6, 0.08)), dk, 0, 0))
        out.append(box(M(b, T(0.12 * s, 0.6, 0.85), Rx(-0.9), Rz(0.25 * s), S(0.04, 0.7, 0.04)), dk, 0, 0))
        out.append(ball(M(b, T(0.12 * s, 0.45, 0.72), S(0.1)), WHITE))
    if laugh:
        out.append(box(M(b, T(0, 0.28, 0.72), S(0.22, 0.12, 0.02)), BLACK, 0, 0))
    return out

def swarm(t, n, cx, cz, sx, sz, seed=5, laugh=False, face=(0, 20), area=None):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        x = cx + rng.uniform(-sx, sx); z = cz + rng.uniform(-sz, sz)
        y = 0.0
        if area: x, y, z = area(i, rng)
        yaw = math.atan2(face[0] - x, face[1] - z) + rng.uniform(-0.5, 0.5)
        out += cricket(M(T(x, y, z), Ry(yaw), S(rng.uniform(0.8, 1.2))), t, laugh, rng.uniform(0, 6))
    return out

def say_ov(c, head, text, t=None, t0=0.0, size=40):
    img = bubble_img(text, 'speech', size)
    x, y = to_screen(c, head)
    x = min(max(x, img.size[0] / 2 + 10), 1070 - img.size[0] / 2)
    return (img, x, y - img.size[1] / 2 - 10, 1.0, pop(t, t0) if t is not None else 1.0)

def cracker(m):
    return [cyl(M(m, Rz(math.pi / 2), S(0.55, 2.2, 0.55)), hexc('d42a2a')), cyl(M(m, T(1.3, 0, 0), Rz(math.pi / 2), S(0.4, 0.5, 0.4)), hexc('f2c94c')),
            cyl(M(m, T(-1.3, 0, 0), Rz(math.pi / 2), S(0.4, 0.5, 0.4)), hexc('f2c94c'))]

def garden(t, n=10):
    items = ground(hexc('6a9a4a'))
    items += building(0, -11, 14, 9, 6, hexc('c9b8a6'), seed=2)
    items += [box(M(T(x, 0.6, -6.0), S(0.25, 1.2, 0.25)), hexc('8a6a4a')) for x in range(-9, 10, 2)]
    items.append(box(M(T(0, 1.0, -6.0), S(20, 0.15, 0.1)), hexc('8a6a4a')))
    return items

def dinner_room(t):
    items = lounge(t, tree=True, fire=True)
    items += dining_table(0, -2.0, w=9, d=3)
    return items

TABLE_Y = 3.25

def ovens(t, d):
    return []

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = garden(t)
    items += character(M(T(-0.8, 0, 0.5), Ry(0.2)), DADX, dict(mouth='grin' if sg < 0.6 else 'flat', eyes='happy' if sg < 0.6 else 'open',
                       rarm=(1.6, -0.3), talk=sg < 0.5), t)
    if sg > 0.55:
        items += cricket(M(T(1.8, 0, 1.6), Ry(-0.5), S(1.8)), t)
    c = frame_cam([(-2.0, 0, 0.5), (2.6, 0, 1.6)], (0.0, 0.15, 1), fov=38, margin=1.35, height=5.0)
    ov = [tag('IN THIS TOWN')]
    if sg < 0.55: ov.append(say_ov(c, (-0.8, 5.2, 0.5), 'why did the turkey|cross the road?', t, 0.2))
    if sg > 0.55: ov.append(st('BAD JOKE = CRICKET', t, d * 0.55, bg=(63, 107, 42), size=76, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def s_dad(t, d, G):
    sg = t / d
    items = garden(t)
    items += swarm(t, 60, 0, 0, 7, 4, seed=1, face=(0, 20))
    items += character(M(T(0, 0, 3.0), Ry(0.0)), DADX, dict(mouth='flat', eyes='tired', larm=(0.6, 0.6), rarm=(0.6, -0.6)), t)
    c = frame_cam([(-4, 0, 0), (4, 0, 0), (0, 0, 3.0)], (0.0, 0.35, 1), fov=40, margin=1.05, height=4.5)
    ov = [tag("DAD'S GARDEN")]
    if sg > 0.15: ov.append(st('400 CRICKETS', t, d * 0.15, bg=(30, 30, 40), size=100, y=1430))
    if sg > 0.55: ov.append(tag('ALL HIS', 1590, dark=True, size=60))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1760)

def s_banned(t, d, G):
    sg = t / d
    items = dinner_room(t)
    items += cracker(M(T(0, TABLE_Y + 0.5, -1.6), Ry(0.2)))
    items += [box(M(T(0, TABLE_Y + 0.05, -1.6), S(5.0, 0.04, 0.3)), hexc('d42a2a'), 0, 0), box(M(T(0, TABLE_Y + 0.05, -1.6), Ry(1.2), S(5.0, 0.04, 0.3)), hexc('d42a2a'), 0, 0)]
    c = dict(eye=(0, 8.5, 5.0), target=(0, TABLE_Y, -1.6), fov=40)
    ov = [tag('CHRISTMAS CRACKERS')]
    if sg > 0.3: ov.append(st('BANNED SINCE 1998', t, d * 0.3, bg=(200, 30, 40), size=80, y=1430))
    if sg > 0.65: ov.append(tag('THE GREAT CRICKET CHRISTMAS', 1590, dark=True, size=46))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1760)

def s_club(t, d, G):
    sg = t / d
    items = ground(hexc('6a9a4a')) + [box(M(T(0, 0.3, -3), S(6, 0.6, 3)), hexc('5b3d29'))]
    items += [box(M(T(0, 4.0, -4.6), S(0.15, 7.4, 0.15)), hexc('333333')), box(M(T(0, 7.6, -4.6), S(6, 0.8, 0.2)), hexc('d42a2a'), 0.3)]
    items += [cyl(M(T(0.0, 0.6 + 2.6, -2.6), S(0.12, 5.2, 0.12)), hexc('333333')), ball(M(T(0.0, 5.9, -2.6), S(0.4)), hexc('222222'))]
    items += swarm(t, 70, 0, 3, 7, 4, seed=4, face=(0, -3))
    c = frame_cam([(-5, 0, 3), (5, 0, 3), (0, 0, -3)], (0.0, 0.3, 1), fov=40, margin=1.0, height=6.0)
    ov = [tag('THE COMEDY CLUB')]
    if sg > 0.5: ov.append(st('A VERY LOUD FIELD', t, d * 0.5, bg=(63, 107, 42), size=80, y=1440))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1740)

def s_me(t, d, G):
    sg = t / d
    items = lounge(t, tree=True, fire=True)
    items += character(M(T(0, 0, 0.5), Ry(0.0)), ADE, dict(mouth='flat', eyes='open', larm=(0.3, 0.4), rarm=(0.3, -0.4)), t)
    c = frame_cam([(-1.8, 0, 0.5), (1.8, 0, 0.5)], (0.0, 0.15, 1), fov=36, margin=1.5, height=4.0)
    ov = [tag('ADE, 11')]
    if sg > 0.35: ov.append(st('JOKES TOLD: 0', t, d * 0.35, bg=(30, 30, 40), size=90, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def seated(t, moods=None):
    """Christmas dinner: Grandad at the head, family round the table (facing camera side)."""
    moods = moods or {}
    items = dinner_room(t)
    items += character(M(T(0, 0, -4.4), Ry(0.0)), GRAN90, dict(SIT, **moods.get('g', dict(mouth='smile', eyes='open'))), t)
    items += character(M(T(-3.0, 0, -4.4), Ry(0.2)), MUM, dict(SIT, **moods.get('m', dict(mouth='smile'))), t)
    items += character(M(T(3.0, 0, -4.4), Ry(-0.2)), GARY, dict(SIT, **moods.get('y', dict(mouth='smile'))), t)
    return items

def cam_table():
    return frame_cam([(-4.0, 0, -4.4), (4.0, 0, -4.4)], (0.0, 0.42, 1), fov=38, margin=0.92, height=4.6, lift=0.2)

def s_grandad(t, d, G):
    sg = t / d
    items = seated(t)
    items += turkey_lite()
    c = cam_table()
    ov = [tag('GRANDAD, 90 TODAY')]
    if sg > 0.45: ov.append(st('WANTS: 1 LAUGH', t, d * 0.45, bg=(200, 30, 40), size=90, y=1430))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def turkey_lite():
    from lib4 import turkey
    return turkey(M(T(-1.8, TABLE_Y, -2.0), S(0.6)))

def s_tries(t, d, G):
    sg = t / d
    ph = 0 if sg < 0.3 else (1 if sg < 0.55 else 2)
    n = [1, 2, 13][ph] if sg > 0.12 else 0
    if ph == 2: n = 2 + int(min(1, (sg - 0.55) / 0.3) * 11)
    items = seated(t, dict(g=dict(mouth='flat', eyes='tired'), y=dict(mouth='grin' if ph == 0 else 'flat', talk=ph == 0),
                           m=dict(mouth='grin' if ph == 1 else 'flat', talk=ph == 1)))
    items += turkey_lite()
    if ph == 2:
        items += character(M(T(5.0, 0, -0.6), Ry(-0.15)), DADX, dict(mouth='grin', eyes='happy', talk=True, rarm=(2.4, -0.3)), t)
    rng = random.Random(9)
    for i in range(n):
        items += cricket(M(T(rng.uniform(-4, 4), TABLE_Y, rng.uniform(-2.9, -1.1)), Ry(rng.uniform(-1, 1)), S(1.5)), t, False, i)
    c = frame_cam([(-4.0, 0, -4.4), (6.4, 0, -0.6)], (0.0, 0.42, 1), fov=38, margin=0.95, height=4.6, lift=0.2)
    lab = ['UNCLE GARY', 'MUM', 'DAD: 11 JOKES'][ph]
    ov = [tag(lab), (ui.label_tag(f'CRICKETS: {n}', bg=(63, 107, 42), fg=(255, 255, 255), size=64), 540, 1440)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def s_full(t, d, G):
    sg = t / d
    items = seated(t, dict(g=dict(mouth='flat', eyes='tired'), m=dict(mouth='flat', eyes='tired'), y=dict(mouth='flat', eyes='tired')))
    items += turkey_lite()
    items += swarm(t, 90, 0, 0, 8, 5, seed=12, face=(0, 20), area=lambda i, r: (r.uniform(-8, 8), 0.0, r.uniform(-1, 5)) if i % 3 else (r.uniform(-4, 4), TABLE_Y, r.uniform(-3, -0.8)))
    items += tv(9.5, 4.5, -2.0, rot=-math.pi / 2, w=5, h=3)
    c = cam_table()
    ov = [tag('CRICKETS: 400+', dark=True)]
    if sg > 0.45: ov.append(st("CAN'T HEAR THE TELLY", t, d * 0.45, bg=(30, 30, 40), size=76, y=1430))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def s_look(t, d, G):
    sg = t / d
    items = dinner_room(t)
    items += character(M(T(0, 0, 1.5), Ry(math.pi)), MUM, dict(), t)  # backs to camera? keep off-frame
    items = dinner_room(t)
    items += character(M(T(0, 0, 0.2), Ry(0.0)), ADE, dict(mouth='flat', eyes='wide', larm=(0.4, 0.4), rarm=(0.4, -0.4),
                       jump=0.03 * math.sin(t * 30)), t)
    items += swarm(t, 20, 0, 3.0, 5, 1.0, seed=14, face=(0, -2))
    c = frame_cam([(-1.8, 0, 0.2), (1.8, 0, 0.2)], (0.0, 0.15, 1), fov=36, margin=1.5, height=4.0)
    ov = [tag('EVERYONE LOOKS AT ME')]
    if sg > 0.45: ov.append(st('1 JOKE. FROM A CRACKER.', t, d * 0.45, bg=(200, 30, 40), size=64, y=1440))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def s_joke(t, d, G):
    sg = t / d
    items = dinner_room(t)
    items += character(M(T(0, 0, 0.2), Ry(0.0)), ADE, dict(mouth='open' if sg < 0.85 else 'flat', eyes='open', talk=sg < 0.85, rarm=(1.2, -0.3)), t)
    c = frame_cam([(-1.8, 0, 0.2), (1.8, 0, 0.2)], (0.0, 0.15, 1), fov=36, margin=1.5, height=4.0)
    ov = []
    if sg < 0.5: ov.append(say_ov(c, (0, 4.2, 0.2), 'what do you call a snowman|with a six pack?', t, 0.1, size=50))
    else: ov.append(say_ov(c, (0, 4.2, 0.2), 'an ABDOMINAL snowman.', t, d * 0.5, size=58))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740)

def s_laugh(t, d, G):
    sg = t / d
    k1, k2, k3 = 0.22, 0.45, 0.65
    g_l = sg > k1
    items = seated(t, dict(g=dict(mouth='open' if g_l else 'flat', eyes='closed' if g_l else 'tired', lean=-0.25 if g_l else 0,
                                  jump=-0.7 + (0.15 * abs(math.sin(t * 14)) if g_l else 0), larm=(1.0, 0.6) if g_l else (0, 0)),
                           m=dict(mouth='shock' if g_l else 'flat'), y=dict(mouth='shock' if g_l else 'flat')))
    items += turkey_lite()
    items += cricket(M(T(-1.2, TABLE_Y, -0.9), Ry(0.3), S(1.7)), t, laugh=sg > k2)
    if g_l:
        u = min(1, (sg - k1) / 0.2)
        items += [box(M(T(0.0 + 0.3 * u, lerp(4.6, TABLE_Y + 0.15, u), lerp(-4.0, -2.6, u)), Rx(u * 3), S(0.7, 0.2, 0.4)), WHITE, 0, 0.05)]
    if sg > k3:
        items += swarm(t, 50, 0, 0, 8, 4, seed=15, laugh=True, face=(0, 20), area=lambda i, r: (r.uniform(-8, 8), 0.0, r.uniform(-1, 4)) if i % 3 else (r.uniform(-4, 4), TABLE_Y, r.uniform(-3, -0.8)))
    c = frame_cam([(-1.8, 0, -4.4), (2.4, 0, -1.2)], (0.0, 0.42, 1), fov=36, margin=1.05, height=4.4, lift=0.3)
    lab = 'GRANDAD LAUGHS' if sg < k2 else ('THE CRICKET LAUGHS' if sg < k3 else 'THEY ALL LAUGH')
    ov = [tag(lab)]
    if g_l and sg < k2 + 0.1: ov.append(st('TEETH: OUT', t, d * k1, bg=(30, 30, 40), size=90, y=1430))
    if sg > k3: ov.append(st('HA HA HA HA', t, d * k3, bg=(63, 107, 42), size=100, y=1430))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.3 if sg > k3 else 0, cap_y=1740)

def s_end(t, d, G):
    sg = t / d
    items = seated(t, dict(g=dict(mouth='grin', eyes='happy'), m=dict(mouth='grin', eyes='happy'), y=dict(mouth='grin', eyes='happy')))
    items += turkey_lite()
    items += swarm(t, 30, 0, 0, 7, 1, seed=16, laugh=sg > 0.5, face=(0, 20), area=lambda i, r: (r.uniform(-4, 4), TABLE_Y, r.uniform(-3, -0.8)) if i % 2 else (r.uniform(-8, 8), 0.0, r.uniform(-1, 3)))
    c = cam_table()
    ov = [tag('EVERY CHRISTMAS SINCE')]
    if sg > 0.2: ov.append(st('40 YEARS WAITING', t, d * 0.2, bg=(63, 107, 42), size=80, y=1430))
    if sg > 0.65: ov.append(tag("WHAT'S YOUR WORST CRACKER JOKE?", 1590, dark=True, size=44))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1740 if sg < 0.65 else 1250)

SHOTS = [
    dict(say="[drama] In this town, [flat] every time someone tells a joke that isn't funny, [n] a cricket appears.", fn=s_hook, music=0.9,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.55, 'pop', 0.6)]),
    dict(say="[n] Dad's got four hundred in the garden. [flat] They're all his.", fn=s_dad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.15, 'thud', 0.5)]),
    dict(say="[n] Christmas crackers have been banned since nineteen ninety-eight. [flat] The Great Cricket Christmas.", fn=s_banned, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'buzz', 0.5)]),
    dict(say="[n] The comedy club is just a field now. [flat] A very loud field.", fn=s_club, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'pop', 0.5)]),
    dict(say="[n] Me? I'm Ade. [flat] I've never told a joke in my life. Not even a knock knock. [n] Too scared.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'scratch', 0.5)]),
    dict(say="[drama] But on Christmas Day, [n] Grandad turns ninety. [n] All he wants for his birthday is one good laugh. [flat] He hasn't had one since nineteen eighty-six.", fn=s_grandad, music=0.6,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Uncle Gary tries. [flat] Cricket. [n] Mum tries. [flat] Cricket. [up] Dad tries eleven. [flat] Eleven crickets.", fn=s_tries, music=0.9,
         sfx=lambda d, v: [(d * 0.15, 'pop', 0.5), (d * 0.42, 'pop', 0.5)] + [(d * (0.6 + 0.025 * i), 'pop', 0.35) for i in range(11)]),
    dict(say="[n] Now the room is so full of crickets, [flat] you can't even hear the telly.", fn=s_full, music=0.5,
         sfx=lambda d, v: [(d * 0.45, 'buzz', 0.4)]),
    dict(say="[n] Everyone looks at me. [whisper] I've only got one joke. [flat] It's from a cracker.", fn=s_look, music=0.3, pad=0.2,
         sfx=lambda d, v: [(0.05, 'riser', 0.3), (d * 0.45, 'thud', 0.5)]),
    dict(say="[n] What do you call a snowman with a six pack? [flat] An abdominal snowman.", fn=s_joke, music=0.0, pad=0.6,
         sfx=lambda d, v: [(d * 0.5, 'ding', 0.4)]),
    dict(say="[drama] A cricket appears. [n] Then Grandad laughs so hard his teeth fall out. [up] Then the cricket laughs. [hype] Then all of them.", fn=s_laugh, music=1.1,
         sfx=lambda d, v: [(0.05, 'pop', 0.5), (d * 0.22, 'cheer', 0.4), (d * 0.3, 'thud', 0.4), (d * 0.65, 'cheer', 0.6)]),
    dict(say="[n] Turns out crickets had waited forty years for a joke they actually liked. [flat] Now they come every Christmas. Just to hear it. [q] What's your worst cracker joke?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.2, 'ding', 0.5), (d * 0.65, 'pop', 0.5)]),
]
