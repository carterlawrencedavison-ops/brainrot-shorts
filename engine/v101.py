"""Short 101 — 'In this town, your name is whatever people say to you the most.' The dog's called Get Down, Dad's called Wrong Bin, the teacher's called Sir Can I Go Toilet, the baby next door was called Aww until he turned two (now he's called No). The narrator (10) is called Hurry Up; it's on his passport. An old man on the street has a blank badge: nobody ever says anything to him. Christmas Eve Santa's got 400 presents with everyone's real names on and nobody knows who they are ('Who's Keith?' Nobody moves. Then Dad starts crying). Everyone's shouting hurry up, but the old man's still stood there, so for once he doesn't hurry: he walks all the way back and says Merry Christmas. The badge lights up: MERRY CHRISTMAS. So now everyone reads it out to him every single day, even in July. And the kid's name changes too: Fancy A Biscuit. ~65s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog
from v8 import chair
from v17 import HALE
from v19 import pop
from v21 import GRANDAD, GARY
from lib4 import SANTA
from v64 import tag, st, folk, day_env, bub, to_screen
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from v95 import classr, desk, busfront
from v96 import wbin

OUTFILE = 'Short 101 - Your Name Is What People Say Most.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 98; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1010; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'Four hundred': '400', 'turned two': 'turned 2'}
HIGHLIGHT = ['name', 'most.', 'down.', 'bin.', 'toilet.', 'aww.', 'no.', 'up.', 'passport.', 'blank.', 'him.', 'real', 'keith?', 'crying.', 'back.', 'christmas.', 'july.', 'biscuit.']

KID = dict(skin=SKIN, shirt=hexc('ff8a1f'), sleeve=hexc('ff8a1f'), pants=hexc('2f3f6a'), stripe=WHITE, hair=(hexc('c8501e'), 'spiky'), scale=.82, seed=1011)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'])
GD = GRANDAD | dict(glasses=None); HALE0 = dict(HALE, glasses=None)
def flatcap(hd): return [box(M(hd, T(0, 1.32, .05), S(1.45, .36, 1.5)), hexc('6a5a44'), 0, .14), box(M(hd, T(0, 1.2, .85), S(1.2, .12, .5)), hexc('6a5a44'), 0, .04), box(M(hd, T(0, -.12, .05), S(1.5, .45, 1.3)), hexc('a83a3a'), 0, .12)]
OLD = dict(skin=SKIN, shirt=hexc('5a6478'), sleeve=hexc('5a6478'), pants=hexc('3a3a44'), beard=WHITE, head_extra=flatcap, scale=1.0, seed=1012)
UPARMS = dict(larm=(2.8, .3), rarm=(2.8, .3))

@functools.lru_cache(maxsize=128)
def card(text, gold=False, size=62, w=None):
    lines = text.split('|'); f = ui.font(size); d0 = ImageDraw.Draw(Image.new('RGBA', (9, 9)))
    w = w or int(max([d0.textlength(l, font=f) for l in lines] + [300]) + 70); hh = 62; h = hh + int(size * 1.16) * len(lines) + 40
    col = (232, 170, 20) if gold else (214, 40, 50)
    im = ui.rounded(w, h, 26, (255, 255, 255, 255), col + (255,), 9); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w - 5, hh + 14), 24, fill=col + (255,)); d.rectangle((9, hh, w - 10, hh + 18), fill=(255, 255, 255, 255)) 
    d.text((w / 2, hh / 2 + 2), 'MY NAME IS', font=ui.font(32), fill=(255, 255, 255), anchor='mm')
    for i, l in enumerate(lines): d.text((w / 2, hh + 24 + size * .55 + i * size * 1.16), l, font=f, fill=(20, 20, 30), anchor='mm')
    return ui.drop_shadow(im)
def name(c, p, text, t=None, t0=0.0, gold=False, size=62, dy=0):
    im = card(text, gold, size); x, y = to_screen(c, p); x = min(max(x, im.size[0] / 2 - 10), 1090 - im.size[0] / 2)
    return (im, x, y - im.size[1] / 2 + dy, 1.0, pop(t, t0) if t is not None else 1.0)
def street(t, n=20): return snowy_street(t, night=False, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 22) if n else [])
def night(): return env(nightenv(), sun_col=(.68, .64, .8), amb_sky=(.54, .52, .66))
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))

def s_hook(t, d, G):
    sg = t / d; items = street(t) + tree_pine(-7.5, -7, 1.1, lights=True, t=t, snow=True)
    pp = ((0, -4.2, HALE0, 'NOT YOU|AGAIN'), (-2.7, -.6, NAN0, 'YOU ALRIGHT|LOVE'), (2.3, 1.6, GARY, 'SIT DOWN|GARY'))
    for i, (x, z, s, n) in enumerate(pp): items += ([box(M(T(0, .8, z), S(3.4, 1.6, 2)), WHITE, 0, .2)] if i == 0 else []) + character(M(T(x, 1.6 if i == 0 else 0, z), Ry(-.07 * x)), s, dict(mouth=['flat', 'smile', 'grin'][i], eyes=['tired', 'happy', 'open'][i], rarm=(2.4 + .3 * math.sin(t * 9), .3) if i == 2 else (.2, .1), larm=(.2, .1)), t)
    c = cam((0, 8.6, lerp(17.5, 16, ease(sg))), (0, 5.2, -1), 42)
    ov = [name(c, (x, (7.8, 5.0, 5.5)[i], z), n, t, d * (.2 + .2 * i), size=(54, 46, 54)[i]) for i, (x, z, s, n) in enumerate(pp) if t > d * (.2 + .2 * i)]
    return dict(items=items, cam=c, env=day_env(), ov=[tag('IN THIS TOWN', 150)] + ov, cap_y=1600)
def s_dog(t, d, G):
    sg = t / d; b = sg > .45
    items = kitchen(t) + dining_table(0, 0, 6, 3) + dog(M(T(0, 3.1, .2), Ry(.35), S(1.25)), t, wag=2) + character(M(T(2.6, 0, 2.2), Ry(-.7)), MUM0, dict(mouth='open', talk=1, eyes='wide', brows='angry', rarm=(1.7 + .2 * math.sin(t * 14), .1), larm=(.8, .5), hyaw=-.3), t)
    items += [cyl(M(T(-1.8, 3.2, .8), S(1.6, .12, 1.6)), WHITE)] + [ball(M(T(-1.8 + i * .4 - .4, 3.4, .8), S(.5)), hexc('c8823e')) for i in range(3)]
    c = frame_cam([(-3, 0, 0), (3.2, 0, 0)], (0, .08, 1), fov=40, margin=1.05, height=9.6)
    return dict(items=items, cam=c, env=kenv(), ov=[name(c, (.1, 7.4, .5), 'GET DOWN', t, d * .48, size=90)] if b else [], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t)
    for i, (x, col) in enumerate(((-3.0, '2f7de0'), (3.0, '2e9b4a'))): items += wbin(M(T(x, 0, -.6)), hexc(col))
    items += character(M(T(0, 0, .8), Ry(.3 * math.sin(t * 3))), dict(DAD0, shirt=hexc('3f78c8'), sleeve=hexc('3f78c8'), pants=hexc('c8d4e8')), dict(mouth='sad' if b else 'flat', eyes='wide', hyaw=.5 * math.sin(t * 3), larm=(.75, -.3), rarm=(.75, -.3), rprop=lambda h: [ball(M(h, T(-.9, -.2, .6), S(2.0, 2.0, 1.7)), (.1, .1, .12)), box(M(h, T(-.9, .85, .6), S(.35, .5, .35)), hexc('f2c230'))]), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=8.8)
    return dict(items=items, cam=c, env=day_env(), ov=[name(c, (0, 5.6, .8), 'WRONG BIN', t, d * .48, size=90)] if b else [], cap_y=1600)
def s_teach(t, d, G):
    sg = t / d; b = sg > .42
    items = classr(t) + character(M(T(0, 0, -3.2)), HALE0, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t)
    for i, x in enumerate((-3.3, 0, 3.3)):
        items += desk(x, 2.4, 2.6) + character(M(T(x, .7 - .5, 3.4), Ry(math.pi + .12 * x)), folk(i + 3, shirt=hexc('2458b8'), sleeve=hexc('2458b8'), scale=.78), dict(rarm=(2.95 + .15 * math.sin(t * 12 + i), .05), larm=(.5, .1), jump=.3 * abs(math.sin(t * 9 + i))), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .22, 1), fov=40, margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=kenv(), ov=[name(c, (0, 6.0, -3.2), 'SIR CAN I|GO TOILET', t, d * .45, size=84)] if b else [], cap_y=1600)
BABY = dict(skin=SKIN2, shirt=hexc('8ac8ff'), sleeve=hexc('8ac8ff'), pants=WHITE, scale=.62, seed=1013, head_extra=lambda hd: [box(M(hd, T(.1, 1.4, .2), Rz(.4), S(.2, .5, .2)), hexc('2a1a12'))])
def s_baby(t, d, G):
    sg = t / d; b = sg > .56
    items = room(floor=hexc('d8c8a8'), wall=hexc('bfe0f0'), wall2=hexc('a8d0e4'), w=24, d=14, h=26) + ground(hexc('d8c8a8'), y=-.04)
    if not b:
        items += [box(M(T(0, 1.2, 0), S(4.2, .4, 2.8)), WHITE, 0, .1), box(M(T(0, 3.3, 1.4), S(4.4, .22, .22)), WHITE), box(M(T(0, 3.3, -1.4), S(4.4, .22, .22)), WHITE)] + [box(M(T(-2.1 + i * .6, 2.2, s * 1.4), S(.14, 2.2, .14)), WHITE) for i in range(8) for s in (-1, 1)]
        items += character(M(T(0, 1.4, .2)), BABY, dict(mouth='smile', eyes='happy', larm=(2.4 + .4 * math.sin(t * 9), .3), rarm=(2.4 - .4 * math.sin(t * 9), .3)), t)
        for x, s in ((-3.2, NAN0), (3.2, MUM0)): items += character(M(T(x, 0, -.3), Ry(-.28 * x)), s, dict(mouth='open', eyes='happy', larm=(.9, -.4), rarm=(.9, -.4)), t)
    else:
        items += [box(M(T(r[0], r[1], -6.65), Rz(r[2]), S(r[3], .28, .06)), hexc(r[4]), .1, .02) for r in ((-3, 5, .4, 4, 'd42a2a'), (1.5, 6.4, -.5, 5, '2f7de0'), (3.4, 3.2, .9, 3, '2e9b4a'), (-.5, 3.2, .1, 4, 'ff8a1f'), (-3.6, 7.4, -.9, 2.6, '7b4fd0'))]
        items += character(M(T(0, 0, 1.2), Ry(.1)), dict(BABY, scale=.8, pants=hexc('3a5a9a')), dict(mouth='grin', eyes='wide', brows='angry', rarm=(2.4, .2), larm=(2.4, .2), rprop=lambda h: [cyl(M(UP(h), T(0, .3, .2), S(.3, 1.3, .3)), hexc('d42a2a'))], lprop=lambda h: [cyl(M(UP(h), T(0, .3, .2), S(.3, 1.3, .3)), hexc('2f7de0'))], jump=.3 * abs(math.sin(t * 10))), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)] if not b else [(-2.2, 0, 1), (2.2, 0, 1)], (0, .08, 1), fov=40, margin=1.04, height=8 if not b else 7)
    ov = [name(c, (0, 5.6, 0), 'AWW', t, d * .24, size=110)] if .24 < sg <= .56 else [name(c, (0, 5.3, 1), 'NO', t, d * .74, size=130)] if sg > .74 else [tag('AGE 2', 240)] if b else []
    return dict(items=items, cam=c, env=kenv(), ov=ov, cap_y=1600, flash=.3 * max(0, 1 - (t - d * .56) * 7) if b else 0)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = street(t) + character(M(T(0, 0, 1.4)), KID, dict(mouth='smile' if not b else 'flat', eyes='open' if not b else 'tired', rarm=(2.4 + .3 * math.sin(t * 9), .3) if not b else (.1, .05), larm=(.1, .05)), t)
    c = frame_cam([(-1.9, 0, 1.4), (1.9, 0, 1.4)], (0, .07, 1), fov=lerp(38, 35, ease(sg)), margin=1.1, height=6.6)
    return dict(items=items, cam=c, env=day_env(), ov=[name(c, (0, 4.7, 1.4), 'HURRY UP', t, d * .62, size=110)] if sg > .62 else [], cap_y=1600)
@functools.lru_cache(maxsize=2)
def passport():
    im = ui.rounded(900, 560, 40, (236, 226, 214, 255), (110, 24, 40, 255), 16); d = ImageDraw.Draw(im)
    d.rectangle((16, 30, 884, 112), fill=(110, 24, 40, 255)); d.text((450, 70), 'PASSPORT', font=ui.font(56), fill=(240, 200, 90), anchor='mm')
    d.rounded_rectangle((50, 150, 330, 470), 16, fill=(180, 205, 225, 255))
    d.rectangle((110, 220, 270, 380), fill=(242, 195, 139, 255)); d.polygon([(100, 235), (120, 180), (150, 215), (185, 170), (215, 212), (250, 178), (280, 235)], fill=(200, 80, 30, 255))
    for x in (155, 225): d.rectangle((x - 10, 270, x + 10, 300), fill=(20, 20, 20, 255))
    d.rectangle((165, 340, 215, 350), fill=(20, 20, 20, 255)); d.rectangle((90, 385, 290, 470), fill=(255, 138, 31, 255))
    for i, (a, b) in enumerate((('FIRST NAME', 'HURRY'), ('LAST NAME', 'UP'), ('AGE', '10'))): d.text((370, 160 + i * 108), a, font=ui.font(28), fill=(120, 100, 90)); d.text((370, 194 + i * 108), b, font=ui.font(62), fill=(20, 20, 30))
    return ui.drop_shadow(im)
def s_hurry(t, d, G):
    sg = t / d; n = 0 if sg < .25 else 1 if sg < .48 else 2 if sg < .7 else 3
    run = dict(walk=1, phase=t * 16, mouth='pant', eyes='wide', sweat=True); hy = 'HURRY UP!'
    if n == 0:
        items = kitchen(t) + character(M(T(-1.4, 0, 1.6), Ry(.4)), KID, dict(run, rarm=(1.6, -.1), rprop=lambda h: [box(M(h, T(-.2, .0, .5), S(1.1, 1.1, .3)), hexc('c8823e'), 0, .12)]), t); e = kenv(); w = MUM0; h = 7.8
    elif n == 1:
        items = lounge_(t) + character(M(T(-1.4, 0, 1.6), Ry(.3)), KID, dict(run, lean=.3, larm=(1.1, 0), rarm=(1.1, 0), lprop=lambda h: [box(M(h, T(0, -.2, .4), S(.8, .6, 1.3)), BLACK, 0, .1)]), t); e = cosy(t); w = DAD0; h = 7.8
    elif n == 2:
        items = street(t) + busfront(2.4, -4.6, t, []) + character(M(T(-1.9, 0, 1.8), Ry(.6)), KID, dict(run, rarm=(2.6, .2)), t); e = day_env(); w = NAN0; h = 9.4
    else:
        items = street(t, 10) + character(M(T(0, 0, 1.2)), KID, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t)
        c = frame_cam([(-2.2, 0, 1), (2.2, 0, 1)], (0, .06, 1), fov=38, margin=1.06, height=9.6)
        return dict(items=items, cam=c, env=day_env(), ov=[(passport(), 540, 420, 1.0, 1.05 * pop(t, d * .7))], cap_y=1600)
    items += character(M(T(1.9, 0, -.2), Ry(-.35)), w, dict(mouth='open', talk=1, eyes='wide', larm=(.4, .2), rarm=(1.6 + .4 * math.sin(t * 13), .1)), t)
    c = frame_cam([(-3.0, 0, 0), (3.0, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=h)
    return dict(items=items, cam=c, env=e, ov=[bub(c, (1.7, 5.3, -.2), hy, 'say', 92)], cap_y=1600, flash=.25 * max(0, 1 - (t - d * (0, .25, .48)[n]) * 8), shake=.04)
def bench(x, z): return [box(M(T(x, 1.5, z), S(5, .3, 1.6)), hexc('8a5a34'), 0, .05), box(M(T(x, 2.8, z - .8), S(5, 1.3, .25)), hexc('8a5a34'), 0, .05)] + [box(M(T(x + s * 2.1, .75, z), S(.3, 1.5, 1.4)), hexc('3a3f4a')) for s in (-1, 1)] + [box(M(T(x, 1.72, z + .1), S(4.8, .16, 1.4)), WHITE, 0, .06)]
def s_old(t, d, G):
    sg = t / d
    items = street(t, 40) + tree_pine(-6.5, -6, 1.0, snow=True) + character(M(T(0, 0, 1.0)), OLD, dict(mouth='flat', eyes='tired', larm=(.9, -.35), rarm=(.9, -.35), hyaw=.25 * math.sin(t * 1.2)), t)
    c = frame_cam([(-2.2, 0, 1), (2.2, 0, 1)], (0, .07, 1), fov=lerp(40, 35, ease(sg)), margin=1.08, height=8)
    return dict(items=items, cam=c, env=day_env(), ov=[name(c, (0, 5.7, 1), ' ', t, d * .55, size=100)] if sg > .55 else [], cap_y=1600)
def s_nobody(t, d, G):
    items = street(t, 40) + character(M(T(0, 0, .2)), OLD, dict(mouth='smile' if t / d < .5 else 'sad', eyes='open' if t / d < .5 else 'tired', rarm=(2.2, .3) if t / d < .5 else (.1, .05), larm=(.1, .05), hyaw=.5 * math.sin(t * 1.5)), t)
    for i in range(5):
        dr = 1 if i % 2 else -1; x = ((t * 3.6 + i * 3.1) % 15 - 7.5) * dr; z = (2.4 if i % 2 else -2.0)
        items += character(M(T(x, 0, z), Ry(dr * 1.45)), folk(i + 2, scale=.9), dict(walk=1, phase=t * 10 + i, mouth='flat', eyes='open', hpitch=.2, rarm=(1.3, -.1), rprop=phone_prop()), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .2, 1), fov=40, margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=day_env(), ov=[name(c, (0, 5.7, .2), ' ', size=80)], cap_y=1600)
def square(t, n=40, x=0, z=-8): return snowy_street(t, night=True, with_party=False, z_road=-16) + snow(t, (0, 0, 0), n, 20) + tree_pine(x, z, 1.5, lights=True, t=t, snow=True)
@functools.lru_cache(maxsize=4)
def gtag(nm):
    im = ui.rounded(640, 300, 36, (255, 246, 220, 255), (200, 40, 50, 255), 10); d = ImageDraw.Draw(im); d.ellipse((30, 125, 80, 175), fill=(200, 40, 50, 255))
    d.text((350, 80), 'TO:', font=ui.font(48), fill=(200, 40, 50), anchor='mm'); d.text((350, 190), nm, font=ui.font(120), fill=(20, 20, 30), anchor='mm'); return ui.drop_shadow(im)
def s_santa(t, d, G):
    sg = t / d; b = sg > .6; items = square(t)
    r = random.Random(4)
    for i in range(16): items += gift(M(T(-3.6 + (i % 6) * 1.45, .65 + 1.25 * (i // 6), -2.6 - .3 * (i // 6)), Ry(r.uniform(-.3, .3))), hexc(['d42a2a', '2f7de0', '2e9b4a', '7b4fd0', 'ff8a1f'][i % 5]), s=1.3)
    items += character(M(T(-.2, 0, .8)), SANTA, dict(mouth='smile' if not b else 'flat', eyes='open' if not b else 'look', look=(0, -1), larm=(2.2, .5) if not b else (.5, .8), rarm=(1.4, -.2), rprop=lambda h: gift(M(h, T(0, .1, .7)), hexc('2e9b4a'), s=1.2)), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .08, 1), fov=lerp(40, 37, sg), margin=1.04, height=9.6)
    return dict(items=items, cam=c, env=night(), ov=[(gtag('KEITH'), 540, 330, 1.0, pop(t, d * .36))] if sg > .36 else [tag('CHRISTMAS EVE', 230)], cap_y=1600)
def crowd_(t, dadp, oth, y=0):
    o = []
    for i, (x, z, s) in enumerate(((0, 1.2, DAD0), (-2.4, .2, MUM0), (2.4, .2, NAN0), (-1.3, -2.2, HALE0), (1.3, -2.2, GARY), (-3.9, -2.4, folk(4)), (3.9, -2.4, folk(7)))):
        o += character(M(T(x, 1.1 if z < -2 else 0, z), Ry(-.06 * x)), s, dict(dadp if i == 0 else oth(i, x)), t)
    return o
def s_keith(t, d, G):
    sg = t / d; b = sg > .58
    items = square(t) + crowd_(t, dict(mouth='flat', eyes='look', look=(math.sin(t * 5), 0)) if not b else dict(mouth='sad', eyes='wide', brows='sad', tear=True, rarm=(2.7, .1), larm=(.3, .1)), lambda i, x: dict(mouth='flat', eyes='look' if not b else 'wide', look=(math.sin(t * 5 + i), 0), hyaw=.4 * math.sin(t * 3 + i * 2) if not b else -.16 * x))
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .12, 1), fov=40, margin=1.04, height=8.2) if not b else frame_cam([(-1.8, 0, 1.2), (1.8, 0, 1.2)], (0, .08, 1), fov=lerp(40, 35, (sg - .58) / .42), margin=1.08, height=7.4)
    ov = [bub(c, (0, 8.2, 0), "WHO'S KEITH?", 'say', 100)] if not b else [name(c, (0, 6.1, 1.2), 'KEITH', t, d * .76, size=130, gold=True, dy=-150)] if sg > .76 else []
    return dict(items=items, cam=c, env=night(), ov=ov, cap_y=1600)
def s_rush(t, d, G):
    sg = t / d; b = sg > .52
    if not b:
        items = square(t) + character(M(T(0, 0, 2.0)), KID, dict(mouth='flat', eyes='open', hyaw=.5, hpitch=0, lprop=lambda h: gift(M(h, T(0, -.6, .3)), hexc('7b4fd0'), s=1.1)), t)
        for i, (x, s) in enumerate(((-2.7, MUM0), (2.7, DAD0), (-1.3, NAN0), (1.5, GARY))): items += character(M(T(x, 0 if i < 2 else .9, -.2 if i < 2 else -2.2), Ry(-.08 * x)), s, dict(mouth='open', talk=1, eyes='wide', rarm=(2.0 + .5 * math.sin(t * 12 + i), .2), larm=(.8, .3)), t)
        c = frame_cam([(-3.3, 0, 0), (3.3, 0, 0)], (0, .1, 1), fov=40, margin=1.04, height=8.4)
        return dict(items=items, cam=c, env=night(), ov=[bub(c, (0, 7.6, -1), 'HURRY UP!!', 'say', 120, t=t, t0=.1)], cap_y=1600, shake=.05)
    items = square(t, 80, -5.5, -13) + character(M(T(1.4, 0, -5.6), Ry(-.1)), OLD, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t) + character(M(T(-1.5, 0, 2.6), Ry(math.pi - .35)), KID, dict(larm=(.1, .05), rarm=(.1, .05), lprop=lambda h: gift(M(h, T(0, -.6, .3)), hexc('7b4fd0'), s=1.1)), t)
    c = cam((-.6, 5.6, 13.5), (.5, 3.4, -4), lerp(42, 34, ease((sg - .52) / .48)))
    return dict(items=items, cam=c, env=night(), ov=[name(c, (1.4, 5.9, -5.6), ' ', size=60)], cap_y=1600)
def s_back(t, d, G):
    sg = t / d; b = sg > .62; k = ease(sg / .55)
    items = square(t, 70) + character(M(T(1.9, 0, .4), Ry(-.35)), OLD, dict(mouth='flat', eyes='tired' if not b else 'wide', hyaw=-.25, hpitch=.12, larm=(.1, .05), rarm=(.1, .05)), t)
    items += character(M(T(lerp(-8, -1.7, k), 0, 1.0), Ry(1.2 if k < .97 else .55)), KID, dict(walk=.6 if k < .97 else 0, phase=t * 6, mouth='flat' if not b else 'smile', talk=1 if b else 0, eyes='open', hyaw=.2, hpitch=-.15 if b else 0, larm=(.2, .1), rarm=(2.0, .2) if b else (.2, .1)), t)
    c = frame_cam([(-3.0, 0, .6), (3.0, 0, .6)], (0, .08, 1), fov=lerp(40, 37, ease(sg)), margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=night(), ov=[bub(c, (-1.7, 4.5, 1), 'MERRY|CHRISTMAS', 'say', 84, t=t, t0=d * .64)] if sg > .64 else [name(c, (1.9, 5.9, .4), ' ', size=64)], cap_y=1600)
def s_badge(t, d, G):
    sg = t / d; b = sg > .4
    items = square(t, 60) + character(M(T(0, 0, 1.0)), OLD, dict(mouth='flat' if not b else 'smile', eyes='wide' if sg < .7 else 'happy', tear=sg > .5, larm=(.1, .05) if sg < .6 else (1.5, -.75), rarm=(.1, .05) if sg < .6 else (1.5, -.75)), t)
    c = frame_cam([(-1.8, 0, 1), (1.8, 0, 1)], (0, .06, 1), fov=lerp(38, 33, ease(sg)), margin=1.08, height=8.4)
    fl = not b and int(t * 14) % 2
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 5), (1.3, .95, .4) if b else (.5, .5, .6), 14)]), ov=[name(c, (0, 5.8, 1), 'MERRY|CHRISTMAS' if b else ('M ?| ' if fl else ' '), t, d * .4 if b else 0, gold=b, size=104 if b else 90)], cap_y=1600, flash=.5 * max(0, 1 - (t - d * .4) * 4) if b else 0, flash_col=(255, 225, 140))
def s_july(t, d, G):
    sg = t / d; b = sg > .58
    pp = [(-3.0, 1.0, POSTY), (3.0, 1.0, NAN0), (-1.7, -2.4, HALE0), (1.8, -2.4, GARY)]
    if not b: items = street(t, 30); e = day_env(); o = OLD
    else:
        items = ground(hexc('6fb84e')) + [ball(M(T(x, 4.6, -14), S(8)), hexc('3f8f3a')) for x in (-14, -7, 0, 7, 14)] + [box(M(T(0, .03, 0), S(60, .06, 5)), hexc('d8c8a0'), 0, 0), ball(M(T(7, 17, -40), S(6)), (1, .9, .3), 1)]
        e = env(DAY, shadow_center=(0, 2, 0), shadow_size=24); o = dict(OLD, shirt=hexc('ffd84a'), sleeve=None, pants=hexc('3a9ad0'), head_extra=lambda hd: [cyl(M(hd, T(0, 1.25, 0), S(2.5, .1, 2.5)), hexc('e8d090')), cyl(M(hd, T(0, 1.5, 0), S(1.4, .6, 1.4)), hexc('e8d090'))])
    items += character(M(T(0, 0, .4)), o, dict(mouth='grin', eyes='happy', rarm=(2.5 + .3 * math.sin(t * 8), .3), larm=(.2, .1)), t)
    for i, (x, z, s) in enumerate(pp):
        if b: s = dict(s, sleeve=None, hat=None, glasses=hexc('222222'))
        items += character(M(T(x, .8 if i > 1 else 0, z), Ry(-.12 * x)), s, dict(mouth='open', talk=1, eyes='happy', rarm=(2.6 + .3 * math.sin(t * 10 + i), .2), larm=(.2, .1)), t)
    c = frame_cam([(-3.6, 0, 0), (3.6, 0, 0)], (0, .12, 1), fov=40, margin=1.04, height=9)
    ov = [name(c, (0, 5.9, .4), 'MERRY|CHRISTMAS', gold=True, size=78, dy=-170)] + ([st('JULY', t, d * .72, bg=(255, 140, 20), size=170, y=1430)] if sg > .72 else [])
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1620, flash=.3 * max(0, 1 - (t - d * .58) * 7) if b else 0)
POSTY = dict(skin=SKIN2, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('2b3f6a'), hair=(hexc('222222'), 'flat'), hat=('cap', hexc('2b3f6a')), seed=1014)
def mug(col): return lambda h0: (lambda h: [cyl(M(h, T(0, .2, .1), S(.75, .85, .75)), hexc(col)), cyl(M(h, T(0, .63, .1), S(.6, .04, .6)), hexc('6a3a1a'))])(UP(h0))
def bisc(m): return [cyl(M(m, Rx(math.pi / 2), S(1.3, .22, 1.3)), hexc('d9a05a'))] + [ball(M(m, T(.36 * math.cos(i * 1.6), .36 * math.sin(i * 1.6), .12), S(.18)), hexc('4a2a1a')) for i in range(4)]
def s_end(t, d, G):
    sg = t / d; b = sg > .6
    items = lounge_(t) + couch(0, -.6, hexc('3f6fb5')); sit = dict(lleg=-1.5, rleg=-1.5, jump=-1.7)
    items += character(M(T(1.6, 2.0, 0), Ry(-.2)), dict(OLD, head_extra=lambda hd: flatcap(hd)[:2]), dict(sit, mouth='smile', talk=1 if .4 < sg < .85 else 0, eyes='happy', hyaw=-.25, larm=(1.35, -.1), rarm=(1.1, .1), lprop=lambda h: bisc(M(h, T(0, .1, .8))), rprop=mug('2f7de0')), t)
    items += character(M(T(-1.6, 2.0, .1), Ry(.15)), KID, dict(sit, jump=-1.5, mouth='grin', eyes='happy', hyaw=.2, larm=(1.1, .1), rarm=(1.3, 0), lprop=mug('d42a2a'), rprop=lambda h: bisc(M(h, T(0, .1, .8)))), t)
    items += [box(M(T(0, 1.2, 3.0), S(4, .3, 1.6)), hexc('6b4a33'), 0, .05), box(M(T(0, .6, 3.0), S(3, 1.1, 1.2)), hexc('5b3d29')), cyl(M(T(0, 1.7, 3.0), S(1.7, .7, 1.7)), hexc('c8283a'), .1)] + [cyl(M(T(-.35 + i * .35, 2.15, 3.0), Rx(.3), S(.8, .15, .8)), hexc('d9a05a')) for i in range(3)]
    c = frame_cam([(-2.9, 0, .6), (2.9, 0, .6)], (0, .12, 1), fov=lerp(40, 37, ease(sg)), margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=cosy(t), ov=([name(c, (-1.0, 6.3, .1), 'FANCY A|BISCUIT', t, d * .64, gold=True, size=110)] if sg > .64 else []) + ([tag('WHAT WOULD YOUR NAME BE?', 1790, dark=True, size=54)] if sg > .5 else []), cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, your name is whatever people say to you the most.", fn=s_hook, music=.8, sfx=lambda d, v: [(d * .2, 'pop', .5), (d * .4, 'pop', .5), (d * .6, 'pop', .5)]),
    dict(say="[n] Our dog's called, [flat] Get Down.", fn=s_dog, music=.9, sfx=lambda d, v: [(d * .48, 'ding', .6)]),
    dict(say="[n] My dad's called, [flat] Wrong Bin.", fn=s_dad, music=.9, sfx=lambda d, v: [(d * .48, 'buzz', .5)]),
    dict(say="[n] My teacher's called, [flat] Sir Can I Go Toilet.", fn=s_teach, music=.9, sfx=lambda d, v: [(d * .45, 'ding', .6)]),
    dict(say="[n] The baby next door was called, [up] Aww. [n] Then he turned two. [flat] Now he's called No.", fn=s_baby, music=.9, sfx=lambda d, v: [(d * .24, 'ding', .5), (d * .56, 'scratch', .6), (d * .74, 'boom', .5)]),
    dict(say="[n] Me? I'm ten. [flat] And I'm called Hurry Up.", fn=s_me, music=.7, sfx=lambda d, v: [(d * .62, 'ding', .6)]),
    dict(say="[fast] Hurry up, your toast! Hurry up, your shoes! Hurry up, the bus! [flat] It's on my passport.", fn=s_hurry, music=1.2, sfx=lambda d, v: [(0, 'whoosh', .5), (d * .25, 'whoosh', .5), (d * .48, 'whoosh', .5), (d * .7, 'thud', .6)]),
    dict(say="[n] But there's an old man on our street. [drama] And his badge is blank.", fn=s_old, music=.3, pad=.5, sfx=lambda d, v: [(d * .55, 'power_down', .35)]),
    dict(say="[n] Nobody ever says anything to him. [sad] So he hasn't got a name.", fn=s_nobody, music=.25, pad=.5),
    dict(say="[drama] Then it's Christmas Eve. [n] Santa's got four hundred presents, with everyone's real names on.", fn=s_santa, music=.9, sfx=lambda d, v: [(.1, 'ding', .5), (d * .36, 'pop', .5)]),
    dict(say="[q] Who's Keith? [flat] Nobody moves. [n] Then Dad starts crying.", fn=s_keith, music=.2, pad=.7, sfx=lambda d, v: [(.1, 'pop', .4), (d * .76, 'ding', .7)]),
    dict(say="[fast] Now everyone's shouting, hurry up, we're going home! [sad] But the old man's still stood there.", fn=s_rush, music=.5, pad=.5, sfx=lambda d, v: [(.1, 'buzz', .4), (d * .52, 'power_down', .4)]),
    dict(say="[n] So for once, I didn't hurry. [n] I walked all the way back. [n] And I said, Merry Christmas.", fn=s_back, music=.25, pad=.5, sfx=lambda d, v: [(d * .64, 'pop', .5)]),
    dict(say="[drama] And his badge lit up.", fn=s_badge, music=.3, pad=1.5, sfx=lambda d, v: [(0, 'riser', .5), (d * .4, 'ding', .9), (d * .42, 'cheer', .3)]),
    dict(say="[up] So now, everyone who sees him says it. Every single day. [flat] Even in July.", fn=s_july, music=1.0, pad=.45, sfx=lambda d, v: [(.1, 'cheer', .4), (d * .58, 'whoosh', .4), (d * .72, 'boom', .5)]),
    dict(say="[n] And I go round his every day after school. So my name's changed as well. [flat] It's, Fancy A Biscuit.", fn=s_end, music=.9, pad=1.1, sfx=lambda d, v: [(d * .64, 'ding', .8)]),
]
