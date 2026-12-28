"""Short 183 — 'In this town, nobody's allowed to say goodbye. So nobody ever leaves.' Nan came round for a cup of tea in 2014 and she's still here (she sleeps in the kitchen); the postman's been on our doorstep since Tuesday (we bring him toast); the bus has never left the bus stop (the driver's taken up knitting). Kai (10) is the only one who's ever said it: once, to a balloon (it's in space now). Then his best friend Leo's family moves to Australia, and nobody will say goodbye: the removal van's been stuck on their drive all week, their whole house is in boxes in the street, Leo's dad has been halfway out the front door since Monday, and there's a plane at the end of the road with everyone on it, waiting. Leo whispers that his grandma's there, and the new house has a pool. So Kai says it: goodbye, Leo. The van leaves, the plane leaves, the bus finally leaves, the postman leaves (with his toast), and Nan goes home (furious). That night the laptop rings: a video call from Australia. It's Leo, and he says hello. Nobody ever said you can't say hello. 'Who would you never say goodbye to?' ~80s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, kitchen, bedroom
from v19 import pop
from v64 import tag, st, folk
from v132 import street as street132, nt
from v94 import house
from v103 import bus
from v145 import fc
from v179 import table, laptop

OUTFILE = 'Short 183 - Nobody Says Goodbye.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1830; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'twenty fourteen.': '2014.', "I'm ten.": "I'm 10."}
HIGHLIGHT = ['goodbye.', 'goodbye,', 'leaves.', 'still', 'kitchen.', 'toast.', 'knitting.', 'kai.', 'balloon.', 'space', 'australia.', 'van', 'boxes.', 'street.',
             'monday.', 'plane', 'waiting.', 'grandma', 'pool.', 'leo.', 'furious.', 'laptop', 'hello.', 'hello', 'never']

NAN0 = dict(NAN, sleeve=NAN['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt'])
KAI = dict(skin=SKIN, shirt=hexc('e8702a'), sleeve=hexc('e8702a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('2a1a10'), 'spiky'), scale=.8, seed=1831)
LEO = dict(skin=SKIN2, shirt=hexc('2fa84a'), sleeve=hexc('2fa84a'), stripe=hexc('ffd23a'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'curly'), hat=('backcap', hexc('2f5fa0')), scale=.8, seed=1832)
LDAD = folk(12, shirt=hexc('6b7a8f'), sleeve=hexc('6b7a8f'), hair=(hexc('d9a441'), 'flat'))
LMUM = folk(13, hair=(hexc('d9a441'), 'long'))
POST = folk(7, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('2b2f3a'), hat=('cap', hexc('d42a2a')))
DRV = folk(9, shirt=hexc('2f5fa0'), sleeve=hexc('2f5fa0'), hat=('cap', hexc('20242c')))
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def kenv(): return env(INDOOR, sun_col=(.68, .64, .58), amb_sky=(.66, .62, .56), amb_gnd=(.36, .3, .26), lights=[((0, 7, 8), (1.0, .9, .75), 18), ((-8, 6, -4), (.9, .75, .5), 14)], shadow_center=(0, 2, 0), shadow_size=20)
def benv(): return env(nightenv(), sun_col=(.4, .42, .6), amb_sky=(.36, .38, .56), amb_gnd=(.16, .16, .24), lights=[((0, 4, 3), (.6, .8, 1.3), 12), ((5, 7, -6), (.5, .6, 1.0), 14)], shadow_center=(0, 2, 0), shadow_size=18)
def sunny(): return env(WINTER_DAY, sky_top=(.25, .55, .95), sky_bot=(.75, .9, 1.0), sun_col=(1.1, 1.0, .85), shadow_center=(0, 2, 0), shadow_size=30)
from v85 import nightenv
def spenv(): return env(nightenv(), sun_col=(.55, .55, .7), amb_sky=(.45, .45, .6), amb_gnd=(.2, .2, .3))

# ---------- props / sets ----------
def mug(h): return [cyl(M(h, T(0, -.3, .55), S(.5, .6, .5)), WHITE, .1)]
def toast(h): return [box(M(h, T(0, -.2, .55), S(.75, .75, .14)), hexc('d9a050'), .1, .12), box(M(h, T(0, -.2, .63), S(.6, .6, .02)), hexc('f0d080'), .1, 0)]
def needles(h): return [cyl(M(h, T(.2, -.1, .6), Rz(.5), S(.06, 1.2, .06)), hexc('c0c4cc'), .3)] + [box(M(h, T(.1, -.8, .7), S(.7, 1.4, .25)), hexc('d42a2a'), 0, .1)]
def scarf(x, y, z, n): return [box(M(T(x, y - .25 * i, z), S(.7, .26, .22)), hexc('d42a2a' if i % 2 else 'ffffff'), 0, .05) for i in range(n)]
def balloon_items(x, y, z, t, col='d42a2a'): return [ball(M(T(x, y + .12 * math.sin(t * 2), z), S(1.1, 1.3, 1.1)), hexc(col), .15), cyl(M(T(x, y - 2.2, z), S(.03, 2.6, .03)), WHITE)]
def bhand(h): return [cyl(M(h, T(0, 1.4, .4), S(.03, 3.2, .03)), WHITE), ball(M(h, T(0, 3.6, .4), S(1.1, 1.3, 1.1)), hexc('d42a2a'), .15)]
def cbox(x, y, z, s=1.0, r=0.0): return [box(M(T(x, y + .8 * s, z), Ry(r), S(1.8 * s, 1.6 * s, 1.6 * s)), hexc('c8a070'), 0, .06), box(M(T(x, y + 1.62 * s, z), Ry(r), S(.3 * s, .04, 1.62 * s)), hexc('e8d8a0'), 0, 0)]
def boxes(t, cx=0.0, cz=0.0):
    o = []; r = random.Random(4)
    for i in range(14):
        x = cx + r.uniform(-7.5, 7.5); z = cz + r.uniform(-5.5, -1.2); s = r.uniform(.8, 1.3)
        o += cbox(x, 0, z, s, r.uniform(-.5, .5))
        if r.random() < .5: o += cbox(x + .2, 1.6 * s, z, s * .8, r.uniform(-.5, .5))
    o += [box(M(T(cx - 4.6, 1.0, cz + .6), S(5, 1.2, 2.2)), hexc('5a6b8c'), 0, .2), box(M(T(cx - 4.6, 2.0, cz - .4), S(5, 1.6, .5)), hexc('5a6b8c'), 0, .2)]   # sofa
    o += [cyl(M(T(cx + 4.8, 1.6, cz + .4), S(.15, 3.2, .15)), hexc('3a3a3a')), cyl(M(T(cx + 4.8, 3.4, cz + .4), S(1.1, .9, 1.1)), hexc('f0e0b0'), .4)]   # lamp
    return o
def van(x, z, t=0.0, gone=0.0):
    x = x + gone
    m = M(T(x, 0, z))
    o = car(x + 4.0, z, hexc('ffffff'), rot=math.pi / 2, roof=True)
    o += [box(M(m, T(-1.6, 3.6, 0), S(8.5, 6.0, 4.6)), hexc('f2c94c'), 0, .15), box(M(m, T(-1.6, 3.8, 2.32), S(7.2, 1.4, .05)), hexc('20242c'), 0, 0)]
    o += [cyl(M(m, T(-3.6, .75, q * 2.1), Rx(math.pi / 2), S(1.5, .6, 1.5)), (.08, .08, .08)) for q in (-1, 1)]
    return o
def plane(x, y, z, s=1.0, faces=True, t=0.0):
    m = M(T(x, y, z), S(s))
    o = [cyl(M(m, Rz(math.pi / 2), S(3.4, 22, 3.4)), WHITE, .05), ball(M(m, T(11, 0, 0), S(2.6, 1.7, 1.7)), WHITE, .05), ball(M(m, T(-11, .3, 0), S(2.2, 1.6, 1.6)), WHITE, .05),
         box(M(m, T(0, -.6, 0), S(4.5, .35, 24)), hexc('c0c8d8'), 0, .1), box(M(m, T(-10.5, 3.2, 0), S(2.6, 4.5, .4)), hexc('d42a2a'), 0, .1),
         box(M(m, T(-10.5, .6, 0), S(2.2, .3, 8)), hexc('c0c8d8'), 0, .05), box(M(m, T(0, .2, 1.71), S(20, .35, .05)), hexc('2f5fa0'), 0, 0)]
    for i in range(8):
        px = -7 + i * 2.0
        o.append(box(M(m, T(px, .9, 1.68), S(.9, .9, .06)), (1, .9, .6), .7, .05))
        if faces: o.append(ball(M(m, T(px, .9, 1.6), S(.55)), SKIN if i % 2 else SKIN2, 0))
    o += [box(M(m, T(10.4, .9, 1.4), S(1.6, .7, .05)), hexc('20242c'), .2, 0)]
    return o
def stop_sign(x, z): return [cyl(M(T(x, 3.0, z), S(.15, 6.0, .15)), hexc('c0c4cc'), .2), box(M(T(x, 5.8, z), S(1.6, 1.2, .1)), hexc('d42a2a'), .1, .05), box(M(T(x, 5.8, z + .06), S(1.2, .8, .02)), WHITE, .2, 0)]
def palm(x, z, s=1.0):
    o = [cyl(M(T(x + .15 * i * s, (.9 * i + .45) * s, z), Rz(-.06 * i), S(.5 * s, 1.0 * s, .5 * s)), hexc('8a6a40')) for i in range(9)]
    return o + [box(M(T(x + 1.3 * s, 8.4 * s, z), Ry(a), Rz(-.35), T(1.8 * s, 0, 0), S(3.6 * s, .2, 1.0 * s)), hexc('3a9a4a'), 0, .1) for a in (0, 1.25, 2.5, 3.75, 5.0)]
def aus(t):
    o = ground(hexc('f0dca0')) + [box(M(T(0, .05, -1.5), S(12, .12, 5.5)), (.3, .75, 1.0), .5, .2), box(M(T(0, .02, -1.5), S(13, .06, 6.5)), WHITE, 0, .1)]
    o += house(-1, -12, w=12, h=6.5, col='f2e8d8', lit=False) + palm(-8, -6, 1.0) + palm(8.5, -7, .9)
    return o
def front(t, door_open=True, lit=False):
    """Leo's house front, door at (0, 2.52)"""
    o = street132(t, False, n=0) + house(0, 0, w=10, h=7, col='a3866a', lit=lit)
    if door_open: o += [box(M(T(0, 1.6, 2.58), S(2.0, 3.2, .06)), hexc('1a1410'), 0, 0)]
    return o
def bed_night(t): return bedroom(t) + table(2.2, -1.0, w=4.4)

@functools.lru_cache(maxsize=4)
def call_img(name='LEO', where='AUSTRALIA'):
    W, H = 760, 300; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 50, fill=(28, 30, 40, 240), outline=(80, 210, 120, 255), width=6)
    d.ellipse((40, 60, 220, 240), fill=(47, 168, 74)); d.text((130, 150), name[0], font=ui.font(110), fill=(255, 255, 255), anchor='mm')
    d.text((260, 70), name + ' is calling', font=ui.font(62), fill=(255, 255, 255)); d.text((262, 160), where, font=ui.font(48), fill=(150, 230, 170))
    return im

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = front(t) + character(M(T(-1.8, 0, 3.8), Ry(.55)), folk(3), P_(mouth='open', talk=1, eyes='happy', rarm=(2.3, .8)), t) + character(M(T(1.5, 0, 3.6), Ry(-.55)), folk(5), P_(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide', larm=(1.2, .4)), t)
    ov = [st('NO GOODBYES', t, .05, size=120, y=300, bg=RED)] + ([tag('NOBODY EVER LEAVES', 460, size=74)] if b else [])
    return dict(items=items, cam=fc(2.8, 3.7, sg, 40, 36, 5.4, .1), env=denv(), ov=ov, cap_y=1620, flash=.4 if sg < .05 else 0)
def s_nan(t, d, G):
    sg = t / d; b = sg > .5
    items = kitchen(t) + [box(M(T(0, 1.0, 1.6), S(3.2, 2.0, 2.8)), hexc('8a3a3a'), 0, .2), box(M(T(0, 2.6, .5), S(3.2, 2.8, .7)), hexc('8a3a3a'), 0, .2)]
    items += character(M(T(0, 1.3, 1.9)), NAN0, P_(**SIT, mouth='smile' if not b else 'flat', eyes='happy' if not b else 'closed', rarm=(1.2, -.2), rprop=mug if not b else None, hpitch=.0 if not b else .25), t)
    if b: items += [box(M(T(0, 2.2, 2.6), S(3.0, .3, 2.0)), hexc('6a8ad0'), 0, .1), box(M(T(0, 4.5, .6), S(1.6, .7, .6)), WHITE, 0, .2)]
    ov = [tag('NAN: HERE SINCE 2014', 300, size=74)] + ([st('SLEEPS IN THE KITCHEN', t, d * .5, size=80, y=450, bg=PURP)] if b else [])
    return dict(items=items, cam=fc(1.6, 2.2, sg, 40, 35, 4.0, .04), env=kenv(), ov=ov, cap_y=1620, vig=.15 + (.2 if b else 0))
def s_post(t, d, G):
    sg = t / d; b = sg > .5
    items = front(t, door_open=False) + character(M(T(0, 0, 3.6)), POST, P_(mouth='flat', eyes='tired', rarm=(1.3, .1), rprop=toast if b else None), t)
    items += [box(M(T(-1.3, .6, 3.6), S(1.2, 1.2, 1.2)), hexc('c8a070'), 0, .06)]
    ov = [tag('POSTMAN: SINCE TUESDAY', 300, size=60)] + ([st('WE BRING HIM TOAST', t, d * .5, size=86, y=450, bg=GOLD)] if b else [])
    return dict(items=items, cam=fc(2.0, 3.6, sg, 40, 36, 5.6, .1), env=denv(), ov=ov, cap_y=1620)
def s_bus(t, d, G):
    sg = t / d; b = sg > .5
    items = street132(t, False, n=0) + bus(-2.5, -3.0, t) + stop_sign(6.6, 0.4)
    items += [box(M(T(3.8, .9, 1.4), S(1.6, 1.8, 1.6)), hexc('7a5232'), 0, .05)] + character(M(T(3.8, 1.2, 1.6), Ry(-.2)), DRV, P_(**SIT, mouth='flat', eyes='open', hpitch=.2, larm=(1.0, -.3), rarm=(1.0, -.3), rprop=needles), t)
    if b: items += scarf(3.6, 1.8, 2.6, 9)
    ov = [tag('THE BUS: NEVER LEFT', 300, size=74)] + ([st('THE DRIVER KNITS NOW', t, d * .5, size=80, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=frame_cam([(-1.0, 0, 1.6), (6.4, 0, 1.6)], (0, .08, 1), fov=lerp(40, 37, ease(sg)), margin=1.2, height=6.0), env=denv(), ov=ov, cap_y=1620)
def s_me(t, d, G):
    sg = t / d; ph = 0 if sg < .42 else (1 if sg < .72 else 2)
    if ph < 2:
        items = street132(t, False, n=0) + character(M(T(0, 0, 2.4)), KAI, P_(mouth='flat' if ph == 0 else 'open', talk=ph, eyes='open', rarm=(1.5, .1), rprop=bhand if ph == 1 else None), t)
        ov = [tag('KAI, 10', 300, size=100)] + ([st('SAID IT ONCE', t, d * .42, size=96, y=450, bg=RED), tag('TO A BALLOON', 600, size=72)] if ph == 1 else [])
        return dict(items=items, cam=fc(1.6, 2.4, sg, 40, 36, 4.6, .1), env=denv(), ov=ov, cap_y=1620)
    k = (sg - .72) / .28
    items = stars(200, 120, t=t) + [ball(M(T(0, -38, -30), S(32)), hexc('3a7ad0'), .15), ball(M(T(6, -16, -12), S(6)), hexc('3a9a4a'), 0)] + balloon_items(0, lerp(1.0, 3.5, k), 0, t)
    return dict(items=items, cam=cam((0, 2.4, 14), (0, 2.6, 0), 40), env=spenv(), ov=[st("IT'S IN SPACE NOW", t, d * .72, size=90, y=300, bg=PURP)], cap_y=1620)
def s_leo(t, d, G):
    sg = t / d; b = sg > .5
    items = front(t) + character(M(T(-1.5, 0, 3.8), Ry(.45)), KAI, P_(mouth='smile' if not b else 'sad', eyes='happy' if not b else 'open', rarm=(1.0, .5)), t) + character(M(T(1.5, 0, 3.8), Ry(-.45)), LEO, P_(mouth='smile' if not b else 'sad', eyes='happy' if not b else 'open', larm=(1.0, .5)), t)
    ov = [tag('LEO: BEST FRIEND', 300, size=80)] + ([st('MOVING TO AUSTRALIA', t, d * .45, size=80, y=450, bg=GOLD)] if sg > .45 else [])
    return dict(items=items, cam=fc(2.4, 3.8, sg, 40, 36, 4.2, .1), env=denv(), ov=ov, cap_y=1620, vig=.1 + .2 * b)
def s_van(t, d, G):
    sg = t / d
    items = front(t) + van(-6.5, 5.0, t) + character(M(T(3.8, 0, 4.4), Ry(-.4)), folk(15, hat=('cap', hexc('f2c94c'))), P_(mouth='flat', eyes='tired', larm=(.6, .2), rarm=(.6, .2)), t)
    return dict(items=items, cam=frame_cam([(-9, 0, 5), (4.6, 0, 5)], (.12, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.05, height=6.4), env=denv(),
                ov=[tag('THE REMOVAL VAN', 300, size=86), st('DAY 7', t, d * .35, size=120, y=450, bg=RED)] if sg > .35 else [tag('THE REMOVAL VAN', 300, size=86)], cap_y=1620)
def s_boxes(t, d, G):
    sg = t / d
    items = street132(t, False, n=0) + boxes(t, 0, 2.0) + cbox(1.6, 0, 3.8, 1.0) + character(M(T(1.6, 1.4, 4.2), Ry(-.2)), LMUM, P_(**SIT, mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=frame_cam([(-3.2, 0, 3.8), (4.6, 0, 3.8)], (0, .12, 1), fov=lerp(40, 36, ease(sg)), margin=1.1, height=5.4), env=denv(),
                ov=[tag('THE WHOLE HOUSE', 300, size=86)] + ([st('IN THE STREET', t, d * .45, size=100, y=450, bg=GOLD)] if sg > .45 else []), cap_y=1620)
def s_dad(t, d, G):
    sg = t / d; w = .08 * math.sin(t * 2)
    items = front(t) + character(M(T(0, 0, 2.7)), LDAD, P_(mouth='open', talk=.6, eyes='tired', lleg=.6, rleg=-.3, larm=(1.8, .6), rarm=(.3, .2), lean=w), t)
    return dict(items=items, cam=fc(1.6, 2.7, sg, 40, 35, 4.8, .1), env=denv(),
                ov=[tag("LEO'S DAD", 300, size=96)] + ([st('HALFWAY OUT SINCE MONDAY', t, d * .4, size=70, y=450, bg=BLUE)] if sg > .4 else []), cap_y=1620)
def s_plane(t, d, G):
    sg = t / d; b = sg > .5
    items = street132(t, False, n=0) + plane(-.6, 2.0, -1, .55, t=t) + [box(M(T(-4.2, .7, -1), S(.3, 1.4, .3)), hexc('20242c')), box(M(T(3.4, .8, -1), S(.3, 1.6, .3)), hexc('20242c'))]
    items += character(M(T(8.4, 0, 9.0), Ry(.45)), KAI, P_(mouth='shock', eyes='wide'), t)
    ov = [tag('THE END OF OUR ROAD', 300, size=78)] + ([st('EVERYONE ON IT. WAITING.', t, d * .5, size=70, y=450, bg=GREY)] if b else [])
    return dict(items=items, cam=cam((lerp(15, 14, ease(sg)), 5.0, 20), (-.5, 3.0, -1), lerp(46, 43, ease(sg))), env=denv(), ov=ov, cap_y=1620)
def s_whisper(t, d, G):
    sg = t / d; b = sg > .55
    items = front(t) + character(M(T(-1.2, 0, 3.8), Ry(.9)), KAI, P_(mouth='flat', eyes='open', hyaw=.3), t) + character(M(T(1.0, 0, 3.8), Ry(-.9)), LEO, P_(mouth='open', talk=.5, eyes='open' if not b else 'happy', larm=(1.9, -.5), lean=-.1), t)
    ov = [st('HIS GRANDMA', t, .1, size=96, y=300, bg=GREEN)] + ([st('A POOL', t, d * .55, size=110, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=fc(1.6, 3.8, sg, 40, 34, 4.0, .1), env=denv(), ov=ov, cap_y=1620, vig=.3)
def s_say(t, d, G):
    sg = t / d; b = sg > .35
    items = front(t) + character(M(T(0, 0, 4.0)), KAI, P_(mouth='sad' if not b else 'open', talk=1 if b else 0, eyes='open', rarm=(2.3, .7) if b else (.1, .05)), t)
    return dict(items=items, cam=fc(1.2, 4.0, sg, 38, 32, 3.8, .1), env=denv(), ov=[st('GOODBYE, LEO.', t, d * .35, size=110, y=300, bg=RED)] if b else [], cap_y=1620,
                flash=.6 if abs(sg - .37) < .04 else 0, shake=.05 if b and sg < .5 else 0, vig=.25)
def s_leave(t, d, G):
    sg = t / d; ph = min(3, int(sg * 4)); k = (sg * 4) % 1
    if ph == 0:
        items = front(t) + van(-6.5, 5.0, t, gone=-22 * ease(k))
        cm = frame_cam([(-9, 0, 5), (4.6, 0, 5)], (.12, .1, 1), fov=40, margin=1.05, height=6.4); lbl = ('THE VAN', RED)
    elif ph == 1:
        items = street132(t, False, n=0) + plane(-.6 + 24 * k * k, 2.0 + 12 * k * k, -1, .55, t=t)
        cm = cam((14, 5.0, 20), (1, 5.0, -1), 50); lbl = ('THE PLANE', BLUE)
    elif ph == 2:
        items = street132(t, False, n=0) + bus(-2.5 + 26 * k * k, -3.0, t) + stop_sign(6.6, 0.4) + character(M(T(3.8, 0, 1.6), Ry(-.2)), folk(18), P_(mouth='grin', eyes='happy', larm=(2.3, .7), rarm=(2.3, .7)), t)
        cm = frame_cam([(-1.0, 0, 1.6), (6.4, 0, 1.6)], (0, .08, 1), fov=40, margin=1.25, height=6.0); lbl = ('THE BUS', GOLD)
    else:
        items = front(t, door_open=False) + character(M(T(-2.0 * ease(k), 0, 3.6), Ry(-1.4)), POST, P_(mouth='smile', eyes='happy', walk=1.0, rarm=(1.3, .1), rprop=toast), t)
        cm = fc(2.0, 3.6, k, 40, 38, 4.6, .1); lbl = ('THE POSTMAN (WITH TOAST)', GREEN)
    return dict(items=items, cam=cm, env=denv(), ov=[st(lbl[0] + ' LEAVES', t, ph * d / 4 + .02, size=78, y=300, bg=lbl[1])], cap_y=1620)
def s_nan_go(t, d, G):
    sg = t / d
    items = street132(t, False, n=0) + character(M(T(-1.0 + 2.2 * sg, 0, 2.4), Ry(1.2)), NAN0, P_(mouth='sad', eyes='open', brows='angry', walk=1.0, rarm=(.5, .1), rprop=lambda h: [box(M(h, T(0, -.8, .2), S(1.0, .8, .4)), hexc('6a2a4a'), 0, .1)]), t)
    return dict(items=items, cam=fc(2.2, 2.4, sg, 40, 37, 4.6, .1), env=denv(), ov=[tag('NAN GOES HOME', 300, size=96)] + ([st('FURIOUS', t, d * .4, size=130, y=450, bg=RED)] if sg > .4 else []), cap_y=1620)
def s_ring(t, d, G):
    sg = t / d
    items = bed_night(t) + laptop(2.2, 2.1, -.6, glow=.9 + .3 * math.sin(t * 14)) + character(M(T(-1.4, 0, 1.6), Ry(.5)), KAI, P_(mouth='shock', eyes='wide', hyaw=.4), t)
    return dict(items=items, cam=fc(1.9, 1.2, sg, 40, 36, 4.0, .1), env=benv(), ov=[(call_img(), 540, 330, 1.0, pop(t, .05) * (1 + .03 * math.sin(t * 20)))], cap_y=1620)
def s_hello(t, d, G):
    sg = t / d
    items = aus(t) + character(M(T(0, 0, 2.6)), dict(LEO, hat=('backcap', hexc('2f5fa0'))), P_(mouth='grin', eyes='happy', larm=(2.4, .8), rarm=(.1, .05), jump=.15 * abs(math.sin(t * 6))), t)
    return dict(items=items, cam=fc(1.6, 2.6, sg, 40, 36, 4.4, .1), env=sunny(), ov=[tag('VIDEO CALL: AUSTRALIA', 300, size=70)] + ([st('HELLO!', t, d * .4, size=140, y=460, bg=GREEN)] if sg > .4 else []), cap_y=1620)
def s_night(t, d, G):
    sg = t / d; b = sg > .5
    items = bed_night(t) + laptop(2.2, 2.1, -.6) + character(M(T(-1.4, 0, 1.6), Ry(.5)), KAI, P_(mouth='grin' if not b else 'flat', eyes='happy' if not b else 'open', hyaw=.4, larm=(1.4, .6), talk=0 if b else .6), t)
    return dict(items=items, cam=fc(1.9, 1.2, sg, 40, 36, 4.0, .1), env=benv(), ov=[tag('EVERY NIGHT', 300, size=96)] + ([st("NAN'S NOT SPEAKING TO ME", t, d * .5, size=68, y=450, bg=RED)] if b else []), cap_y=1620)
def s_rule(t, d, G):
    sg = t / d
    items = bed_night(t) + laptop(2.2, 2.1, -.6) + character(M(T(-1.4, 0, 1.6), Ry(.5)), KAI, P_(mouth='smile', eyes='happy', hyaw=.4, larm=(1.4, .6)), t)
    return dict(items=items, cam=fc(1.9, 1.2, sg, 40, 35, 4.0, .1), env=benv(), ov=[st('NOBODY SAID', t, d * .15, size=96, y=300, bg=GREEN), st("YOU CAN'T SAY HELLO", t, d * .5, size=64, y=440, bg=BLUE)] if sg > .2 else [], cap_y=1620)
def s_end(t, d, G):
    sg = t / d
    items = front(t) + character(M(T(0, 0, 4.0)), KAI, P_(mouth='smile', eyes='open'), t)
    return dict(items=items, cam=fc(1.4, 4.0, sg, 40, 36, 4.2, .1), env=denv(), ov=[st('WHO WOULD YOU NEVER', t, .05, size=72, y=300, bg=PURP), st('SAY GOODBYE TO?', t, .3, size=86, y=450, bg=RED)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, nobody's allowed to say goodbye. [drama] So nobody ever leaves.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'boom', .45), (.5, 'whoosh', .4))),
    dict(say="[n] Nan came round for a cup of tea in twenty fourteen. [flat] She's still here. She sleeps in the kitchen.", fn=s_nan, music=1.0, pad=.1, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] The postman's been on our doorstep since Tuesday. [flat] We bring him toast.", fn=s_post, music=1.0, pad=.1, sfx=P((.5, 'pop', .4),)),
    dict(say="[n] The bus has never left the bus stop. [flat] The driver's taken up knitting.", fn=s_bus, music=1.0, pad=.1, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] Me? I'm Kai. I'm ten. [flat] I'm the only one who's ever said it. Once. To a balloon. [flat] It's in space now.", fn=s_me, music=.8, pad=.2, sfx=P((.42, 'pop', .35), (.72, 'whoosh', .45))),
    dict(say="[n] But one day, my best friend Leo moves to Australia. [sad] And nobody will say goodbye.", fn=s_leo, music=.7, pad=.15, sfx=P((.45, 'thud', .35),)),
    dict(say="[n] The removal van's been stuck on their drive all week.", fn=s_van, music=1.0, pad=.1, sfx=P((.35, 'buzz', .3),)),
    dict(say="[n] Their whole house is in boxes. [flat] In the street.", fn=s_boxes, music=1.0, pad=.1, sfx=P((.45, 'thud', .4),)),
    dict(say="[n] Leo's dad has been halfway out the front door since Monday.", fn=s_dad, music=1.0, pad=.1, sfx=P((.4, 'ding', .35),)),
    dict(say="[n] There's a plane at the end of our road. [flat] Everyone's on it. Waiting.", fn=s_plane, music=1.05, pad=.1, sfx=P((.05, 'riser', .35), (.5, 'pop', .3))),
    dict(say="[whisper] Then Leo whispers, his grandma's there. [whisper] And the new house has a pool.", fn=s_whisper, music=.5, pad=.2, sfx=P()),
    dict(say="[n] So I say it. [drama] Goodbye, Leo.", fn=s_say, music=.3, pad=.35, sfx=P((.36, 'boom', .5),)),
    dict(say="[fast] The van leaves. The plane leaves. The bus finally leaves. [flat] The postman leaves. With his toast.", fn=s_leave, music=1.15, pad=.1, sfx=P((.02, 'whoosh', .4), (.27, 'whoosh', .45), (.52, 'cheer', .35), (.77, 'whoosh', .35))),
    dict(say="[n] Nan goes home. [flat] She's furious.", fn=s_nan_go, music=1.0, pad=.15, sfx=P((.4, 'door', .4),)),
    dict(say="[n] That night, the laptop rings.", fn=s_ring, music=.5, pad=.15, sfx=P((.05, 'notif', .5), (.45, 'notif', .5))),
    dict(say="[up] It's Leo. In Australia. [n] And he says hello.", fn=s_hello, music=1.0, pad=.15, sfx=P((.4, 'ding', .45),)),
    dict(say="[n] We talk every night. [flat] Nan's still not speaking to me.", fn=s_night, music=1.0, pad=.15, sfx=P((.5, 'thud', .35),)),
    dict(say="[n] Because nobody ever said you can't say hello.", fn=s_rule, music=1.0, pad=.25, sfx=P((.2, 'ding', .35),)),
    dict(say="[q] Who would you never say goodbye to?", fn=s_end, music=1.0, pad=.35, sfx=P((.1, 'ding', .4),)),
]
