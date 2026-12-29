"""Short 202 — 'In this town, whoever you sit next to on the bus becomes your family. Until you get off.' Grandad sat next to a footballer once (still calls him son, goes to every match); Nan rides the number nine all day for company (forty-two grandchildren); Dad sat next to a goat once (it came to Christmas, it's in the family photo). Milo (10) walks everywhere, so his family is just him and Mum (a table for two). Then the big snowstorm: the whole town squeezes onto the last bus, Milo and Mum too; now the mayor is his uncle and Mr Hale is his little brother. The bus gets stuck in the snow all night: the mayor reads a bedtime story, Mr Hale shares his sandwiches (four hundred ways), Nan knits everybody a hat. Milo has never had a big family before. In the morning the snowplough comes: time to get off and be strangers again. Nobody gets off. The driver turns the engine off: 'This is the last stop.' Now the whole town lives on the number nine. 'Who would you NOT want to sit next to?' ~75s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, bub, to_screen
from v85 import nightenv
from v94 import lounge_
from v103 import bus
from v109 import MAYOR
from v145 import street as street145

OUTFILE = 'Short 202 - Whoever You Sit Next To On The Bus.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 2020; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'forty two': '42', 'number nine': 'number 9', 'Four hundred': '400', "I'm ten.": "I'm 10."}
HIGHLIGHT = ['bus', 'bus.', 'family.', 'family', 'off.', 'footballer', 'son.', 'match.', 'nan', '9', '42', 'grandchildren.', 'goat', 'christmas.', 'milo.', 'walk',
             'everywhere.', 'mum.', 'snowstorm.', 'whole', 'town', 'uncle.', 'brother.', 'stuck.', 'night.', 'story.', 'sandwiches.', '400', 'hat.', 'big',
             'snowplough', 'strangers', 'nobody', 'engine', 'last', 'stop.', 'lives', 'not']

# ---------- cast ----------
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, sleeve=DAD['shirt'], glasses=None); NAN0 = dict(NAN, sleeve=NAN['shirt']); GD = dict(GRANDAD, glasses=None)
MILO = dict(skin=SKIN2, shirt=hexc('2fb07a'), sleeve=hexc('2fb07a'), stripe=hexc('ffd23a'), pants=hexc('2b3a5a'), shoes=hexc('ff7a2a'), hair=(hexc('1a1410'), 'curly'), scale=.8, seed=2021)
FOOT = folk(21, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), stripe=WHITE, pants=WHITE, shoes=hexc('20242c'), hair=(hexc('d9a441'), 'spiky'), number=9)
DRV = folk(9, shirt=hexc('2f5fa0'), sleeve=hexc('2f5fa0'), hat=('cap', hexc('20242c')))
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); TEAL = (30, 160, 150); NAVY = (30, 40, 90)
HATC = ['d42a2a', '2f7fd0', 'ffd23a', '2fb07a', 'e84a8a', '8a4ad8', 'ff7a2a']
def hatted(s, i): return dict(s, hat=('beanie', hexc(HATC[i % len(HATC)]), WHITE))
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
FOLD = dict(larm=(.7, -.75), rarm=(.7, -.75))
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def at(t, t0): return t >= t0

# ---------- envs ----------
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def benv(): return env(INDOOR, sun_col=(.7, .68, .64), amb_sky=(.66, .64, .62), amb_gnd=(.36, .34, .32), lights=[((0, 7, 6), (1.0, .95, .85), 18), ((0, 7, -8), (.9, .9, .85), 18)], shadow_center=(0, 2, 0), shadow_size=20)
def bnight(): return env(INDOOR, sun_col=(.36, .38, .55), amb_sky=(.36, .38, .52), amb_gnd=(.18, .18, .24), lights=[((0, 7, 4), (1.1, .8, .45), 14), ((0, 7, -8), (.8, .6, .35), 12)], shadow_center=(0, 2, 0), shadow_size=20)
def kenv(): return env(INDOOR, sun_col=(.68, .64, .58), amb_sky=(.66, .62, .56), amb_gnd=(.36, .3, .26), lights=[((0, 7, 8), (1.0, .9, .75), 18), ((-8, 6, -4), (.9, .75, .5), 14)], shadow_center=(0, 2, 0), shadow_size=20)
def storm(k=1.0): return env(WINTER_DAY, sky_top=(.7, .74, .82), sky_bot=(.9, .92, .96), fog=(.88, .9, .95), fog_d=.03 * k, sun_col=(.7, .72, .8))
def snight(): return env(nightenv(), sun_col=(.45, .5, .75), amb_sky=(.4, .42, .58), fog_d=.012)
def morning(): return env(WINTER_DAY, sky_top=(.35, .6, .95), sky_bot=(1.0, .86, .7), sun_col=(1.15, 1.0, .82), shadow_center=(0, 2, 0), shadow_size=30)
def golden(): return env(WINTER_DAY, sky_top=(.35, .35, .7), sky_bot=(1.0, .7, .45), sun_col=(1.2, .9, .6), amb_sky=(.6, .52, .5), shadow_center=(0, 2, 0), shadow_size=34)

# ---------- bus interior (camera looks down the bus from the front, passengers face +z) ----------
ROWS = (4.0, -.5, -5.0, -9.5, -14.0, -18.5)
SEATX = (-4.6, -2.4, 2.4, 4.6)   # two benches, two places each, aisle in the middle
def bus9_in(t, night=False, snowy=0.0, near=ROWS[1] + .5):
    o = [box(M(T(0, -.5, -4), S(15, 1, 48)), hexc('4a4f5a'), 0, 0), box(M(T(0, .02, -4), S(2.2, .03, 48)), hexc('3a3f4a'), 0, 0)]
    win = (.14, .2, .42) if night else (.78, .9, 1.0)
    for q in (-1, 1):
        x = q * 7.3
        o += [box(M(T(x, 1.9, -4), S(.4, 3.8, 48)), hexc('c43030'), 0, 0), box(M(T(x, 7.3, -4), S(.4, 1.4, 48)), hexc('e8e4d8'), 0, 0)]
        for z in ROWS + (8.5, 13.0):
            o.append(box(M(T(x - q * .05, 5.2, z), S(.1, 2.8, 3.6)), win, .75 if not night else .35, 0))
            if snowy > 0: o.append(box(M(T(x - q * .08, 3.8 + 1.4 * snowy * .5, z), S(.1, 1.4 * snowy, 3.6)), (.96, .97, 1.0), .6, 0))
            o.append(box(M(T(x - q * .1, 5.2, z + 1.9), S(.16, 3.0, .3)), hexc('e8e4d8'), 0, 0))
    o += [box(M(T(0, 8.1, -4), S(15, .3, 48)), hexc('f0ece0'), 0, 0), box(M(T(0, 4, -27), S(15, 8, .4)), hexc('c43030'), 0, 0), box(M(T(0, 5.4, -26.7), S(10, 2.6, .1)), win, .6, 0)]
    for z in ROWS:
        if z > near: continue
        for q in (-1, 1):
            cx = q * 3.5
            o += [box(M(T(cx, 1.25, z), S(4.6, .6, 2.0)), hexc('2f4fa0'), 0, .12), box(M(T(cx, .5, z), S(4.0, 1.0, 1.6)), hexc('22283a'), 0, .05),
                  box(M(T(cx, 2.7, z - 1.05), Rx(-.12), S(4.6, 2.9, .45)), hexc('2f4fa0'), 0, .15), box(M(T(cx, 4.1, z - 1.05), S(4.6, .25, .5)), hexc('ffd23a'), .1, .05)]
    o += [cyl(M(T(q * 1.25, 4.1, z + 1.6), S(.12, 8.2, .12)), hexc('ffd23a'), .2) for q in (-1, 1) for z in ROWS[1::2]]
    o += [cyl(M(T(0, 7.6, -4), Rx(math.pi / 2), S(.1, 48, .1)), hexc('c8ccd6'), .2)]
    o += [ball(M(T(0, 7.9, z), S(1.6, .2, .8)), (1, .95, .8), .9) for z in ROWS]
    return o
def seated(x, z, sty, pose, t, yaw=0.0):
    return character(M(T(x, .9, z + .15), Ry(yaw)), sty, P_(**dict(SIT, **pose)), t)
def standing(x, z, sty, pose, t, yaw=0.0):
    return character(M(T(x, 0, z), Ry(yaw)), sty, P_(**pose), t)
def full_bus(t, row0=1, pose=None, hats=False, skip=(), night=False):
    """every seat taken, aisle full (rows >= row0)"""
    o = []; i = 0
    for r, z in enumerate(ROWS):
        if r < row0: continue
        for x in SEATX:
            if (r, x) in skip: i += 1; continue
            s = folk(40 + i); s = hatted(s, i) if hats else s
            p = pose(i) if pose else dict(mouth='smile', eyes='open')
            o += seated(x, z, s, p, t); i += 1
        if r % 2 == 0 and r > 0:
            s = folk(70 + r); s = hatted(s, r) if hats else s
            o += standing(0, z + 1.4, s, (pose(i) if pose else dict(mouth='smile')) | dict(rarm=(2.9, .05)), t)
    return o
def bcam(xa, xb, z, sg=0.0, fov=(40, 37), h=6.4, m=1.12, up=.1):
    return frame_cam([(xa, 0, z), (xb, 0, z)], (0, up, 1), fov=lerp(fov[0], fov[1], ease(sg)), margin=m, height=h)
def lab(c, p, txt, bg=(20, 20, 30), fg=(255, 220, 60), size=54, t=None, t0=0.0):
    x, y = to_screen(c, p); im = ui.label_tag(txt, bg=bg, fg=fg, size=size)
    x = min(max(x, im.size[0] / 2 + 10), 1070 - im.size[0] / 2)
    return (im, x, y, 1.0, pop(t, t0) if t is not None else 1.0)

# ---------- bus exterior ----------
def bus9(x, z, t, faces=0, drift=0.0, door=True, home=False, night=False):
    o = bus(x, z, t, door)
    o += [box(M(T(x + 8.5, 6.9, z), S(.12, 1.0, 2.4)), (.08, .08, .1), 0, .02), box(M(T(x + 8.57, 6.9, z), S(.05, .7, .7)), (1, .75, .2), .9, 0)]
    if faces:
        r = random.Random(9)
        for i in range(6):
            for k in range(faces):
                o.append(ball(M(T(x - 7.4 + i * 2.35 + .7 * k - .35 * (faces - 1) + .05 * math.sin(t * 3 + i + k), 5.0 + .25 * r.random(), z + 2.15), S(.8)), [SKIN, SKIN2, SKIN3][(i + k) % 3]))
    if drift > 0:
        o += [box(M(T(x + dx, drift / 2, z + 2.6), S(6.5, drift, 3.6)), (.95, .97, 1.0), .05, .6) for dx in (-6, 0, 6)]
        o += [box(M(T(x, 7.9, z), S(16.6, .6 * min(1, drift / 3), 4.4)), (.97, .98, 1.0), .05, .3)]
    if home:
        o += [box(M(T(x - 5, 8.9, z - .6), S(.9, 2.2, .9)), hexc('7a4436'), 0, .05), box(M(T(x + 3.2, 1.0, z + 2.6), S(1.6, .08, 1.0)), hexc('8a5a3a'), 0, 0)]
        o += [ball(M(T(x - 5 + .4 * math.sin(t * 1.5 + k), 10.4 + k * .9 + (t * .6) % .9, z - .6), S(.6 + .2 * k)), (.85, .86, .9), .2) for k in range(3)]
        o += [cyl(M(T(x + 1, 8.6, z + .3), Rz(math.pi / 2), S(.05, 12, .05)), WHITE)] + [cyl(M(T(x - 5 + i * .1, 8.6, z + .3), S(.05, 1.0, .05)), hexc('8a8f98')) for i in (0,)]
        cols = ('d42a2a', 'ffd23a', '2f7fd0', '2fb07a', 'e84a8a')
        o += [box(M(T(x - 4 + i * 1.6, 8.05, z + .3), S(1.0, 1.1 if i % 2 else .8, .06)), hexc(cols[i % 5]), .1, 0) for i in range(6)]
        o += [ball(M(T(x - 8 + i * 1.0, 7.75 - .25 * math.sin(i * .6), z + 2.3), S(.32)), (1, .8, .3) if (i + int(t * 3)) % 2 else (1, .3, .3), .9) for i in range(17)]
    return o
def plough(x, z, t):
    y = hexc('ffb31a'); o = [box(M(T(x, 3.0, z), S(6.0, 3.6, 3.8)), y, 0, .12), box(M(T(x - 2.0, 5.4, z), S(2.4, 2.0, 3.6)), y, 0, .12), box(M(T(x - 2.0, 5.4, z + 1.85), S(1.9, 1.3, .06)), hexc('9ad0f0'), .2, 0)]
    o += [box(M(T(x - 4.3, 1.4, z), Ry(.25), S(.4, 2.6, 5.2)), hexc('c8ccd6'), .1, .05)] + [cyl(M(T(x + q, 1.0, z + 1.9), Rx(math.pi / 2), S(1.9, .6, 1.9)), BLACK) for q in (-1, 1.8)]
    o += [ball(M(T(x - 2.0, 6.7, z), S(.5)), (1, .55, .1), 1.0 if int(t * 4) % 2 else .2)]
    return o
def heap(x, z, s): return [ball(M(T(x, 0, z), S(4 * s, 3 * s, 3 * s)), (.96, .97, 1.0), .05)]

# ---------- props ----------
def goat(m, t, hat=False, chew=True):
    W = (.95, .94, .9); o = [ball(M(m, T(0, 2.2, 0), S(1.6, 1.4, 2.6)), W, .05)]
    for qx in (-1, 1):
        for qz in (-1, 1): o.append(cyl(M(m, T(qx * .5, .8, qz * .8), S(.22, 1.6, .22)), W)); o.append(box(M(m, T(qx * .5, .05, qz * .8), S(.3, .15, .3)), (.2, .18, .16), 0, .02))
    hd = M(m, T(0, 3.3, 1.5), Rx(.2 + (.08 * math.sin(t * 9) if chew else 0)))
    o += [ball(M(hd, S(1.0, 1.1, 1.3)), W, .05), ball(M(hd, T(-.25, .2, .6), S(.22)), (.15, .12, .1)), ball(M(hd, T(.25, .2, .6), S(.22)), (.15, .12, .1))]
    o += [box(M(hd, T(-.3 * q, .6, -.2), Rz(.4 * q), Rx(-.6), S(.16, .9, .16)), (.55, .45, .35), 0, .05) for q in (-1, 1)]
    o += [box(M(hd, T(.6 * q, .2, -.1), Rz(-1.1 * q), S(.18, .55, .3)), W, 0, .1) for q in (-1, 1)]
    o += [box(M(hd, T(0, -.75, .35), S(.22, .55, .2)), (.8, .78, .72), 0, .08), box(M(hd, T(0, -.3, .67), S(.4, .08, .05)), (.3, .2, .2), 0, 0)]
    if hat:
        o += [box(M(hd, T(0, .75, 0), S(1.1, .25, 1.1)), WHITE), box(M(hd, T(0, 1.1, -.1), Rx(-.3), S(.9, .6, .9)), hexc('d42a2a')), ball(M(hd, T(0, 1.45, -.4), S(.35)), WHITE)]
    return o
def book_h(h): return [box(M(h, T(.6, -.2, .7), Ry(.4), S(1.6, 1.2, .14)), hexc('2f5fa0'), 0, .03), box(M(h, T(.6, -.2, .78), Ry(.4), S(1.4, 1.05, .04)), WHITE, .2, 0)]
def sand_h(h): return [box(M(h, T(0, -.2, .6), S(.9, .25, .9)), hexc('e8c37a'), .05, .05), box(M(h, T(0, -.05, .6), S(.85, .08, .85)), hexc('5fae4a'), .05, 0), box(M(h, T(0, .1, .6), S(.9, .2, .9)), hexc('e8c37a'), .05, .05)]
def crumb_h(h): return [box(M(h, T(0, -.2, .55), S(.22, .14, .22)), hexc('e8c37a'), .1, .02)]
def needles_h(h): return [cyl(M(h, T(.2, -.1, .6), Rz(.5), S(.06, 1.2, .06)), hexc('c0c4cc'), .3)] + [box(M(h, T(.1, -.8, .7), S(.8, 1.1, .3)), hexc('e84a8a'), 0, .1)]
def key_h(h): return [box(M(h, T(0, -.1, .5), S(.25, .5, .1)), hexc('d0d4dc'), .3, .03)]
def scarf_h(h): return [box(M(h, T(0, .9, .3), S(3.2, .9, .1)), hexc('d42a2a'), .1, .05), box(M(h, T(0, .9, .36), S(2.6, .3, .03)), WHITE, .1, 0)]

@functools.lru_cache(maxsize=4)
def sign_img(txt, bg=(255, 255, 255), fg=(212, 42, 42)):
    im = ui.rounded(560, 230, 26, bg + (255,), (20, 20, 20, 255), 8); d = ImageDraw.Draw(im)
    d.text((280, 115), txt, font=ui.font(96), fill=fg, anchor='mm'); return ui.drop_shadow(im)
@functools.lru_cache(maxsize=2)
def photo_frame(w=980, h=760):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w - 1, h - 1), outline=(255, 255, 255, 255), width=26); d.rectangle((0, h - 120, w, h), fill=(255, 255, 255, 255))
    d.text((w / 2, h - 60), 'FAMILY PHOTO 2026', font=ui.font(58), fill=(40, 40, 50), anchor='mm'); return im

# ---------- sets ----------
def pitch(t):
    o = ground(hexc('5fae4a')) + [box(M(T(0, .02, -10 + i * 4), S(60, .04, 2)), hexc('54a040'), 0, 0) for i in range(6)]
    for x in (-5, 5): o.append(box(M(T(x, 3.2, -9), S(.35, 6.4, .35)), WHITE, .1))
    o.append(box(M(T(0, 6.4, -9), S(10.3, .35, .35)), WHITE, .1))
    o += [box(M(T(0, 2 + r * 1.6, -22 - r * 2), S(60, 1.6, 2)), hexc('7a8090'), 0, 0) for r in range(5)]
    o += [ball(M(T(-20 + i * 2.1, 3.6 + (i % 5) * 1.6, -22.5 - (i % 5) * 2), S(.9)), [SKIN, SKIN2, SKIN3][i % 3]) for i in range(20)]
    return o
def kitchen(t):
    o = room(floor=hexc('c8b8a0'), wall=hexc('e8dcc8'), wall2=hexc('d8ccb8'), w=20, d=18, h=16)
    o += [box(M(T(-5, 1.6, -8.4), S(7, 3.2, 1.6)), hexc('6a8fb0'), 0, .1), box(M(T(-5, 3.3, -8.4), S(7.2, .2, 1.8)), hexc('e8e8e0')), box(M(T(5, 5.6, -8.8), S(3.4, 2.6, .1)), (.75, .88, 1.0), .6, 0)]
    o += [box(M(T(0, 2.1, 1.6), S(4.0, .3, 2.4)), hexc('8a5a3a'), 0, .1)] + [box(M(T(q * 1.7, 1.0, 1.6 + w * .9), S(.25, 2.0, .25)), hexc('6b4430')) for q in (-1, 1) for w in (-1, 1)]
    o += [cyl(M(T(q * .9, 2.3, 1.6), S(.9, .1, .9)), WHITE) for q in (-1, 1)] + [cyl(M(T(0, 2.6, 1.6), S(.15, .6, .15)), hexc('f0e0b0'), .3), ball(M(T(0, 3.05, 1.6), S(.2, .35, .2)), (1, .75, .3), 1)]
    o += [box(M(T(q * 1.3, .9, -.2), S(1.4, .25, 1.4)), hexc('6b4430'), 0, .05) for q in (-1, 1)] + [box(M(T(q * 1.3, .45, -.2), S(.2, .9, .2)), hexc('5a3a26')) for q in (-1, 1)]
    return o
def stormy(t, n=220): return street145(t, False, 0) + snow(t, (0, 0, 0), n, 16, hgt=14)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .45; k = ease((sg - .12) / .3)
    items = bus9_in(t) + seated(-4.6, ROWS[1], folk(3), dict(mouth='flat', eyes='open', hyaw=.3 if not b else -.2), t)
    if not b:
        items += standing(lerp(0, -2.3, k), ROWS[1] + 1.4 - 1.2 * k, folk(5), dict(walk=1 - k), t, yaw=lerp(0, .3, k)) if k < 1 else seated(-2.4, ROWS[1], folk(5), dict(mouth='flat', eyes='open'), t)
    else:
        items = bus9_in(t) + seated(-4.6, ROWS[1], folk(3), dict(mouth='grin', eyes='happy', rarm=(1.1, .9)), t, .25) + seated(-2.4, ROWS[1], folk(5), dict(mouth='grin', eyes='happy', larm=(1.1, .9)), t, -.25)
    items += full_bus(t, 2)
    c = bcam(-5.8, -1.2, ROWS[1], sg, (40, 36))
    ov = [tag('IN THIS TOWN', 300, size=80)] + ([st('SIT DOWN = FAMILY', t, d * .45, size=90, y=450, bg=RED)] if b else [])
    if sg > .75: ov.append(st('UNTIL YOU GET OFF', t, d * .75, size=70, y=1480, bg=NAVY, rot=3))
    return dict(items=items, cam=c, env=benv(), ov=ov, cap_y=1620 if sg <= .75 else 1250)
def s_gd(t, d, G):
    sg = t / d; b = sg > .45
    items = bus9_in(t) + seated(-4.6, ROWS[1], GD, dict(mouth='smile' if not b else 'grin', eyes='open' if not b else 'happy', hyaw=.4, rarm=(1.1, .9) if b else (.1, .05)), t, .1 if not b else .25)
    items += seated(-2.4, ROWS[1], FOOT, dict(mouth='flat', eyes='open' if not b else 'wide', hyaw=-.3), t, -.2 if b else 0) + full_bus(t, 2)
    return dict(items=items, cam=bcam(-5.8, -1.2, ROWS[1], sg, (39, 35)), env=benv(), ov=[tag('GRANDAD', 300, size=86)] + ([st('+1 FOOTBALLER', t, d * .45, size=90, y=450, bg=RED)] if b else []), cap_y=1620)
def s_match(t, d, G):
    sg = t / d; jump = .5 * abs(math.sin(t * 7)) if sg > .4 else 0
    items = pitch(t) + standing(1.8, -3.0, FOOT, dict(mouth='flat', eyes='open', look=(-1, 0), hyaw=-.4), t, -.3)
    items += standing(-1.8, 1.0, GD, dict(mouth='open' if sg > .4 else 'grin', eyes='happy', jump=jump, larm=(2.8, .3), rarm=(2.8, .3), lprop=scarf_h), t, .2)
    items += [ball(M(T(3.2, .5, -2.0), S(.9)), WHITE, .1)]
    c = frame_cam([(-3.2, 0, 1.0), (3.2, 0, -3.0)], (0, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.12, height=7.0)
    ov = [bub(c, (-1.8, 7.8, 1.0), "THAT'S MY SON!", 'say', 64, t, d * .4)] if sg > .4 else [tag('EVERY MATCH', 300, size=86)]
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1620)
def s_nan(t, d, G):
    sg = t / d; b = sg > .5
    items = bus9_in(t) + seated(-2.4, ROWS[1], NAN0, dict(mouth='smile', eyes='happy', larm=(1.6, .6), rarm=(1.6, .6)), t)
    kids = [dict(folk(80 + i), scale=.62) for i in range(8)]
    items += seated(-4.6, ROWS[1], kids[0], dict(mouth='grin', eyes='happy'), t) + seated(2.4, ROWS[1], kids[1], dict(mouth='grin', eyes='happy', hyaw=-.5), t) + seated(4.6, ROWS[1], kids[2], dict(mouth='smile', eyes='happy', hyaw=-.5), t)
    if b:
        items += standing(-.4, ROWS[1] + 2.0, kids[3], dict(mouth='grin', eyes='happy', rarm=(2.8, .1)), t) + standing(.9, ROWS[1] + 1.3, kids[4], dict(mouth='grin', eyes='happy', larm=(2.8, .1)), t)
        items += seated(-4.6, ROWS[2], kids[5], dict(mouth='grin', eyes='happy'), t) + seated(-2.4, ROWS[2], kids[6], dict(mouth='grin', eyes='happy'), t) + seated(2.4, ROWS[2], kids[7], dict(mouth='grin', eyes='happy'), t)
    items += full_bus(t, 3)
    ov = [tag('NUMBER 9. ALL DAY.', 300, size=80)] + ([st('42 GRANDCHILDREN', t, d * .5, size=96, y=450, bg=PURP)] if b else [])
    return dict(items=items, cam=bcam(-5.8, 1.8, ROWS[1], sg, (40, 37), h=6.4, m=1.1), env=benv(), ov=ov, cap_y=1620)
def s_goat(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = bus9_in(t) + seated(-4.6, ROWS[1], DAD0, dict(mouth='flat', eyes='wide', hyaw=.4), t) + goat(M(T(-2.2, 1.1, ROWS[1] - .4), Ry(-.15)), t) + full_bus(t, 2)
        return dict(items=items, cam=bcam(-5.8, -1.0, ROWS[1], sg, (39, 36)), env=benv(), ov=[tag('DAD', 300, size=86), st('+1 GOAT', t, d * .2, size=110, y=450, bg=GREEN)], cap_y=1620)
    items = lounge_(t) + couch(0, -.8, hexc('3f6fb5')) + goat(M(T(0, 1.6, -.6), Ry(0)), t, hat=True, chew=sg < .8)
    items += character(M(T(-2.6, 0, .6), Ry(.2)), dict(DAD0, hat=('santa', hexc('d42a2a'))), P_(mouth='grin', eyes='happy', rarm=(1.9, .6)), t) + character(M(T(2.6, 0, .6), Ry(-.2)), MUM0, P_(mouth='smile', eyes='happy', larm=(1.9, .6)), t)
    c = frame_cam([(-3.4, 0, .4), (3.4, 0, .4)], (0, .1, 1), fov=40, margin=1.12, height=7.2)
    return dict(items=items, cam=c, env=kenv(), ov=[(photo_frame(), 540, 900, 1.0, 1.0)] if sg > .62 else [tag('CHRISTMAS', 300, size=86)], cap_y=1620, flash=.8 * max(0, 1 - abs(sg - .62) / .05), flash_col=(1, 1, 1), locked=sg > .62)
def s_me(t, d, G):
    sg = t / d; bx = lerp(-30, 30, sg)
    items = street145(t, False, 12) + bus9(bx, -9.0, t, faces=1, door=False) + standing(0, 1.2, MILO, dict(walk=.9, phase=t * 9, mouth='smile', eyes='open'), t)
    c = frame_cam([(-1.6, 0, 1.2), (1.6, 0, 1.2)], (0, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.3, height=5.0)
    return dict(items=items, cam=c, env=denv(), ov=[tag('MILO, 10', 300, size=86)] + ([st('I WALK EVERYWHERE', t, d * .45, size=86, y=450, bg=TEAL)] if sg > .45 else []), cap_y=1620)
def s_two(t, d, G):
    sg = t / d
    items = kitchen(t) + character(M(T(-1.3, .1, -.2)), MILO, P_(**SIT, mouth='smile', eyes='open'), t) + character(M(T(1.3, .1, -.2)), MUM0, P_(**SIT, mouth='smile', eyes='happy', hyaw=-.3), t)
    c = frame_cam([(-2.0, 0, -.2), (2.0, 0, -.2)], (0, .14, 1), fov=lerp(40, 35, ease(sg)), margin=1.25, height=5.6)
    return dict(items=items, cam=c, env=kenv(), ov=[st('FAMILY OF 2', t, d * .4, size=110, y=380, bg=BLUE)] if sg > .4 else [], cap_y=1620)
def s_storm(t, d, G):
    sg = t / d
    items = stormy(t, 260) + standing(-.8, 1.2, MUM0, dict(mouth='shock', eyes='wide', lean=.2, walk=.4, larm=(1.0, .2)), t, .2) + standing(1.0, 1.4, MILO, dict(mouth='shock', eyes='wide', lean=.2, walk=.4, rarm=(1.0, .2)), t, -.2)
    c = frame_cam([(-2.2, 0, 1.2), (2.2, 0, 1.2)], (0, .1, 1), fov=lerp(42, 36, ease(sg)), margin=1.2, height=6.0)
    return dict(items=items, cam=c, env=storm(), ov=[st('THE BIG SNOWSTORM', t, d * .3, size=90, y=380, bg=NAVY)] if sg > .3 else [], cap_y=1620, shake=.05)
def s_squeeze(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = stormy(t, 160) + bus9(0, -4.0, t, faces=3, door=True) + [box(M(T(5.6, 3.4, 1.0), S(.25, 6.8, .25)), hexc('3a3f4a')), box(M(T(5.6, 6.6, 1.0), S(1.6, 1.3, .2)), hexc('d42a2a'), .2, .05)]
        items += [i for k in range(6) for i in standing(7.8 + k * 1.2, .2 + (k % 2) * 1.0, folk(50 + k), dict(walk=.8, phase=t * 9 + k, mouth='open', eyes='wide'), t, -1.4)]
        c = frame_cam([(-8.5, 0, -2), (12, 0, 0)], (0, .1, 1), fov=40, margin=1.05, height=8)
        return dict(items=items, cam=c, env=storm(.35), ov=[st('THE LAST BUS', t, .1, size=100, y=380, bg=RED)], cap_y=1620, shake=.04)
    items = bus9_in(t) + seated(-2.4, ROWS[1], MILO, dict(mouth='shock', eyes='wide'), t) + seated(-4.6, ROWS[1], MUM0, dict(mouth='flat', eyes='wide'), t)
    items += seated(2.4, ROWS[1], folk(61), dict(mouth='smile'), t) + seated(4.6, ROWS[1], folk(62), dict(mouth='smile'), t)
    items += standing(1.0, ROWS[1] + 1.6, folk(63), dict(mouth='flat', rarm=(2.9, .05)), t) + standing(1.9, ROWS[1] + .4, folk(64), dict(mouth='open', larm=(2.9, .05)), t) + full_bus(t, 2)
    return dict(items=items, cam=bcam(-5.8, 1.8, ROWS[1], sg, (40, 37), h=6.6, m=1.1), env=benv(), ov=[st('EVEN ME AND MUM', t, d * .5, size=90, y=380, bg=TEAL)], cap_y=1620, shake=.02)
def s_uncle(t, d, G):
    sg = t / d; z = ROWS[1]
    items = bus9_in(t) + seated(-2.4, z, MILO, dict(mouth='flat', eyes='open', hyaw=.3 if sg < .5 else -.3), t) + seated(-4.6, z, MAYOR, dict(mouth='grin', eyes='happy', rarm=(1.1, .9)), t, .2)
    items += standing(1.2, z + 1.3, HALE, dict(mouth='flat', eyes='tired', rarm=(2.9, .05)), t, -.3) + full_bus(t, 2)
    c = bcam(-5.8, 1.4, z, sg, (39, 36), h=6.6)
    ov = [lab(c, (-4.6, 7.4, z), 'UNCLE', t=t, t0=.05)] + ([lab(c, (1.2, 7.7, z + 1.3), 'LITTLE BROTHER', bg=(40, 120, 220), fg=(255, 255, 255), t=t, t0=d * .5)] if sg > .5 else [])
    return dict(items=items, cam=c, env=benv(), ov=ov, cap_y=1620)
def s_stuck(t, d, G):
    sg = t / d; dr = lerp(1.5, 4.2, ease(sg / .6))
    items = ground(hexc('dfe6f0')) + stars(120, 180, t=t) + bus9(0, -3.0, t, faces=2, drift=dr, door=False) + snow(t, (0, 0, 0), 120, 18, hgt=14) + heap(-12, -1, 1.2) + heap(12, -2, 1.4)
    c = frame_cam([(-9.5, 0, -3), (9.5, 0, -3)], (0, .14, 1), fov=lerp(40, 37, ease(sg)), margin=1.05, height=9)
    return dict(items=items, cam=c, env=snight(), ov=[st('STUCK', t, d * .25, size=140, y=380, bg=RED)] + ([tag('ALL NIGHT', 560, size=80, dark=True)] if sg > .6 else []), cap_y=1620)
def s_story(t, d, G):
    sg = t / d; z = ROWS[1]
    sleepy = lambda i: dict(mouth='smile' if sg < .5 else 'flat', eyes='open' if sg < .5 else 'closed', hpitch=0 if sg < .5 else .25)
    items = bus9_in(t, night=True, snowy=1.0) + standing(1.1, z + 1.8, MAYOR, dict(mouth='open', talk=1, eyes='open', rarm=(1.4, .1), rprop=book_h), t)
    items += seated(-4.6, z, MUM0, sleepy(0), t) + seated(-2.4, z, MILO, sleepy(1), t) + seated(2.4, z, NAN0, sleepy(2), t) + seated(4.6, z, GD, sleepy(3), t) + full_bus(t, 2, pose=sleepy)
    c = bcam(-5.8, 1.6, z, sg, (40, 37), h=7.0, m=1.1)
    return dict(items=items, cam=c, env=bnight(), ov=[tag('BEDTIME STORY', 300, size=86)] + ([tag('ZZZ', 460, size=70, dark=True)] if sg > .6 else []), cap_y=1620)
def s_sand(t, d, G):
    sg = t / d; b = sg > .45; z = ROWS[1]
    items = bus9_in(t, night=True, snowy=1.0) + standing(1.1, z + 1.8, HALE, dict(mouth='flat', eyes='open', rarm=(1.4, .1), rprop=sand_h if not b else crumb_h, larm=(1.4, -.1)), t)
    eat = lambda i: dict(mouth='flat', eyes='open', rarm=(1.5, -.4), rprop=crumb_h) if b else dict(mouth='smile', eyes='open')
    items += seated(-4.6, z, MUM0, eat(0), t) + seated(-2.4, z, MILO, eat(1), t) + seated(2.4, z, NAN0, eat(2), t) + seated(4.6, z, MAYOR, eat(3), t) + full_bus(t, 2, pose=eat)
    c = bcam(-5.8, 1.6, z, sg, (40, 37), h=7.0, m=1.1)
    return dict(items=items, cam=c, env=bnight(), ov=[tag('1 SANDWICH', 300, size=86)] + ([st('400 WAYS', t, d * .45, size=120, y=450, bg=GOLD)] if b else []), cap_y=1620)
def s_hats(t, d, G):
    sg = t / d; z = ROWS[1]
    k = min(4, int(sg / .16))
    S4 = [MUM0, MILO, MAYOR, GD]
    items = bus9_in(t, night=True, snowy=1.0) + standing(1.1, z + 1.8, NAN0, dict(mouth='smile', eyes='happy', larm=(1.2 + .15 * math.sin(t * 16), -.1), rarm=(1.2 - .15 * math.sin(t * 16), -.1), rprop=needles_h), t)
    for i, x in enumerate(SEATX): items += seated(x, z, hatted(S4[i], i) if i < k else S4[i], dict(mouth='grin' if i < k else 'smile', eyes='happy' if i < k else 'open'), t)
    items += full_bus(t, 2, hats=sg > .7)
    c = bcam(-5.8, 1.6, z, sg, (40, 37), h=7.0, m=1.1)
    return dict(items=items, cam=c, env=bnight(), ov=[tag('HATS FOR EVERYONE', 300, size=80)] + ([st(f'{k * 100} HATS' if k < 4 else '400 HATS', t, .16 * k * d, size=100, y=450, bg=PURP)] if k else []), cap_y=1620)
def s_never(t, d, G):
    sg = t / d; z = ROWS[1]
    items = bus9_in(t, night=True, snowy=1.0) + seated(-3.5, z, hatted(MILO, 1), dict(mouth='smile', eyes='happy', hpitch=-.05), t) + seated(-5.4, z, hatted(MUM0, 0), dict(mouth='smile', eyes='closed', hyaw=.4), t, .2)
    items += seated(-1.6, z, hatted(NAN0, 4), dict(mouth='smile', eyes='closed', hyaw=-.5), t, -.3) + full_bus(t, 2, hats=True, pose=lambda i: dict(mouth='smile', eyes='closed'))
    c = bcam(-6.2, -.8, z, sg, (39, 35), h=6.6, m=1.12)
    return dict(items=items, cam=c, env=env(bnight(), lights=[((-2, 6, z + 5), (1.3, .9, .5), 12)]), ov=[st('BIG FAMILY', t, d * .55, size=110, y=380, bg=RED)] if sg > .55 else [], cap_y=1620)
def s_plough(t, d, G):
    sg = t / d; px = lerp(17, 10.5, ease(sg / .7)); dr = lerp(4.2, 1.2, ease(sg / .7))
    items = ground(hexc('eef2f8')) + bus9(-1.5, -3.0, t, faces=2, drift=dr, door=sg > .7) + plough(px, -.5, t) + heap(px - 5.5, 1.5, .6 + .3 * sg) + heap(-14, -1, 1.2)
    items += [box(M(T(0, 18, -40), S(300, 40, 1)), (1.0, .86, .7), .3, 0)]
    c = frame_cam([(-10.5, 0, -3), (13, 0, -1)], (0, .12, 1), fov=40, margin=1.05, height=8.5)
    ov = [tag('MORNING', 300, size=86)] + ([st('TIME TO GET OFF', t, d * .7, size=90, y=450, bg=NAVY)] if sg > .7 else [])
    return dict(items=items, cam=c, env=morning(), ov=ov, cap_y=1620)
def s_nobody(t, d, G):
    sg = t / d; z = ROWS[1]
    stay = lambda i: dict(mouth='flat', eyes='open', **FOLD)
    items = bus9_in(t, snowy=.6) + seated(-4.6, z, hatted(MUM0, 0), stay(0), t) + seated(-2.4, z, hatted(MILO, 1), stay(1), t) + seated(2.4, z, hatted(NAN0, 4), stay(2), t) + seated(4.6, z, hatted(MAYOR, 2), stay(3), t)
    items += full_bus(t, 2, hats=True, pose=stay)
    c = bcam(-5.8, 1.6, z, sg, (40, 36), h=6.6, m=1.1)
    return dict(items=items, cam=c, env=morning(), ov=[st('NOBODY MOVED', t, d * .3, size=110, y=380, bg=RED)] if sg > .3 else [], cap_y=1620)
def s_driver(t, d, G):
    sg = t / d; z = ROWS[0] + 2.0; b = sg > .45
    items = bus9_in(t, snowy=.6, near=9) + full_bus(t, 0, hats=True, pose=lambda i: dict(mouth='smile' if b else 'flat', eyes='open'))
    items += [box(M(T(-3.0, 1.0, z), S(2.6, .4, 2.2)), hexc('22283a'), 0, .1), box(M(T(-3.0, 2.4, z - 1.0), S(2.6, 3.0, .4)), hexc('22283a'), 0, .1)]
    items += character(M(T(-3.0, .5, z + .2)), DRV, P_(**SIT, mouth='flat', eyes='open', larm=(1.4, -.2), rarm=(1.4 + .2 * (sg > .25), -.2), rprop=key_h), t)
    items += [box(M(T(-3.0, 1.1, z + 2.8), S(4.0, 2.2, 1.0)), hexc('3a3f4a'), 0, .1), cyl(M(T(-3.0, 2.9, z + 1.9), Rx(1.3), S(1.3, .15, 1.3)), BLACK, .1)]
    items += [ball(M(T(-1.6, 2.4, z + 2.4), S(.3)), (1, .2, .2) if sg > .3 else (.2, 1, .3), .9)]
    c = frame_cam([(-4.8, 0, z), (-.4, 0, z)], (.12, .06, 1), fov=lerp(38, 34, ease(sg)), margin=1.2, height=6.4)
    ov = [tag('THE DRIVER', 300, size=86)] if not b else [bub(c, (-3.0, 7.0, z + .2), 'THIS IS THE|LAST STOP.', 'say', 66, t, d * .45)]
    return dict(items=items, cam=c, env=benv(), ov=ov, cap_y=1620, shake=.03 if .25 < sg < .35 else 0)
def s_home(t, d, G):
    sg = t / d
    items = ground(hexc('eef2f8')) + bus9(0, -3.0, t, faces=1, home=True, door=True) + heap(-13, -1, 1.0) + heap(13, -2, 1.1)
    items += [box(M(T(0, 18, -40), S(300, 40, 1)), (1.0, .7, .45), .4, 0)]
    items += standing(2.2, 2.0, hatted(MILO, 1), dict(mouth='grin', eyes='happy', rarm=(2.7 + .3 * math.sin(t * 9), .3)), t) + standing(4.2, 1.6, hatted(MUM0, 0), dict(mouth='smile', eyes='happy', larm=(2.6, .3)), t)
    c = frame_cam([(-3.0, 0, 1.5), (6.5, 0, 1.5)], (0, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.1, height=9.5)
    return dict(items=items, cam=c, env=golden(), ov=[st('HOME: BUS NUMBER 9', t, d * .35, size=84, y=380, bg=GREEN)] if sg > .35 else [], cap_y=1620)
def s_end(t, d, G):
    sg = t / d; z = ROWS[1]
    items = bus9_in(t) + seated(-4.6, z, hatted(MILO, 1), dict(mouth='flat', eyes='open', look=(.6, 0) if sg < .6 else (0, 0)), t, .15) + full_bus(t, 2, hats=True)
    items += [box(M(T(-2.4, 2.1, z + .2), S(1.2, .1, 1.2)), hexc('ffd23a'), .6, 0)] if int(t * 3) % 2 else []
    c = bcam(-5.8, -1.2, z, sg, (39, 34), h=6.4)
    return dict(items=items, cam=c, env=benv(), ov=[lab(c, (-2.4, 2.6, z + .5), 'EMPTY SEAT', bg=(255, 220, 60), fg=(20, 20, 30), size=60)] + ([tag('COMMENT BELOW', 300, size=80, dark=True)] if sg > .5 else []), cap_y=1620)

SHOTS = [
    dict(say="[drama] In this town, whoever you sit next to on the bus becomes your family. [flat] Until you get off.", fn=s_hook, music=.8, sfx=lambda d, v: [(d * .45, 'ding', .7), (d * .75, 'pop', .5)]),
    dict(say="[n] Grandad sat next to a footballer once.", fn=s_gd, music=1.0, sfx=lambda d, v: [(d * .45, 'pop', .6)]),
    dict(say="[flat] He still calls him son. He goes to every match.", fn=s_match, music=1.0, sfx=lambda d, v: [(.05, 'cheer', .4), (d * .4, 'pop', .5)]),
    dict(say="[n] Nan rides the number nine all day. For company. [flat] She's got forty two grandchildren.", fn=s_nan, music=1.0, sfx=lambda d, v: [(d * .5, 'ding', .6)]),
    dict(say="[n] Dad sat next to a goat once. [flat] It came to Christmas.", fn=s_goat, music=1.0, pad=.3, sfx=lambda d, v: [(d * .2, 'pop', .5), (d * .5, 'whoosh', .4), (d * .62, 'snap', .7)]),
    dict(say="[n] Me? I'm Milo. I'm ten. [flat] I walk everywhere.", fn=s_me, music=.7, sfx=lambda d, v: [(d * .45, 'pop', .5)]),
    dict(say="[flat] So my family is just me. And Mum.", fn=s_two, music=.4, pad=.5, sfx=lambda d, v: [(d * .4, 'ding', .4)]),
    dict(say="[drama] But one day, the big snowstorm came.", fn=s_storm, music=.3, sfx=lambda d, v: [(.05, 'whoosh', .7), (d * .3, 'boom', .5)]),
    dict(say="[fast] The whole town squeezed onto the last bus. [flat] Even me and Mum.", fn=s_squeeze, music=.9, sfx=lambda d, v: [(.1, 'door', .5), (d * .5, 'thud', .6)]),
    dict(say="[n] Now the mayor was my uncle. [flat] And Mr Hale was my little brother.", fn=s_uncle, music=.9, pad=.3, sfx=lambda d, v: [(.05, 'pop', .5), (d * .5, 'pop', .6)]),
    dict(say="[drama] Then the bus got stuck. In the snow. All night.", fn=s_stuck, music=.3, pad=.4, sfx=lambda d, v: [(.1, 'power_down', .5), (d * .25, 'thud', .7)]),
    dict(say="[n] The mayor read everyone a bedtime story.", fn=s_story, music=.6, sfx=lambda d, v: [(d * .6, 'pop', .3)]),
    dict(say="[n] Mr Hale shared his sandwiches. [flat] Four hundred ways.", fn=s_sand, music=.7, sfx=lambda d, v: [(d * .45, 'ding', .6)]),
    dict(say="[n] And Nan knitted everybody a hat.", fn=s_hats, music=.8, sfx=lambda d, v: [(d * .16 * k, 'pop', .4) for k in range(1, 5)]),
    dict(say="[sad] I'd never had a big family before.", fn=s_never, music=.5, pad=.8, sfx=lambda d, v: [(d * .55, 'ding', .4)]),
    dict(say="[n] In the morning, the snowplough came. [drama] Time to get off. And be strangers again.", fn=s_plough, music=.6, pad=.5, sfx=lambda d, v: [(.1, 'riser', .4), (d * .7, 'door', .6)]),
    dict(say="[flat] Nobody got off.", fn=s_nobody, music=.2, pad=1.0, sfx=lambda d, v: [(d * .3, 'boom', .6)]),
    dict(say="[n] The driver turned the engine off. [punch] This is the last stop.", fn=s_driver, music=.3, pad=.6, sfx=lambda d, v: [(d * .28, 'power_down', .7), (d * .45, 'ding', .7)]),
    dict(say="[up] Now the whole town lives on the number nine.", fn=s_home, music=1.1, pad=.5, sfx=lambda d, v: [(d * .35, 'cheer', .5)]),
    dict(say="[q] So, who would you not want to sit next to?", fn=s_end, music=.8, pad=1.2, sfx=lambda d, v: [(d * .5, 'pop', .5)]),
]
