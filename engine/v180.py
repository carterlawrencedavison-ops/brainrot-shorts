"""Short 180 — 'In this town, whatever you're doing at midnight on New Year's Eve, you keep doing. All year.' Nan was doing the conga (still is: the post office queue follows her); Dad was halfway through a sausage roll (been eating it for a year); Grandad was looking for his glasses (since 1984; they're on his head). Rory (10) is always in bed by nine, so he's never done anything at midnight. This year Mum says he can stay up, so the whole town tells him what to do: the mayor says be the mayor, Mr Hale says homework, Dad says sausage roll. Ten seconds to midnight everybody panics: the dog's halfway up the tree, Mum's mid-yawn, the mayor trips over the conga. Three, two... Rory looks at Grandad, still looking for his glasses, forty years, on his own. At midnight he gives him a hug. Now it's 2027: the dog lives up the tree, the mayor's still falling over, and Rory's still hugging Grandad, they go everywhere like that. Grandad's stopped looking for his glasses: he says he's found what he was looking for. 'What would you be doing at midnight? Choose carefully.' ~65s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk
from v17 import HALE
from v109 import MAYOR
from v132 import square, street as street132, nt
from v123 import dg, SPOT
from v145 import fc

OUTFILE = 'Short 180 - Whatever You Do At Midnight.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1800; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'nineteen eighty-four.': '1984.', 'nine.': '9.', 'Ten seconds': '10 seconds', 'Three.': '3.', 'Two.': '2.',
           'twenty twenty-seven.': '2027.', 'Forty years.': '40 years.'}
HIGHLIGHT = ['midnight', 'keep', 'year.', 'conga.', 'queue', 'sausage', 'roll.', 'glasses.', 'head.', 'rory.', 'bed', 'nine.', 'anything', 'stay', 'up.',
             'mayor.', 'homework.', 'obviously.', 'panics.', 'tree.', 'yawn.', 'conga.', 'hug.', 'hugging', 'grandad.', 'found', 'carefully.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
def ghead(hd):
    """glasses pushed up on top of the head"""
    return [box(M(hd, T(0, 1.42, .5), Rx(-.35), S(1.25, .36, .08)), hexc('1a1a1a'), 0, .02)] + [box(M(hd, T(q * .32, 1.42, .55), Rx(-.35), S(.44, .26, .04)), hexc('bfe4ff'), .5, 0) for q in (-1, 1)]
GRAN = dict(GRANDAD, glasses=None, head_extra=ghead)
RORY = dict(skin=SKIN, shirt=hexc('2f7fd0'), sleeve=hexc('2f7fd0'), stripe=WHITE, pants=hexc('2b2f3a'), hair=(hexc('8a4a20'), 'curly'), scale=.8, seed=1801)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=20)
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def sqr(t): return square(t, True, stage=False)

# ---------- props ----------
def sroll(h): return [box(M(h, T(0, -.15, .55), Rz(.3), S(.9, .4, .4)), hexc('d9a050'), .15, .15)]
def sroll_mouth(m):
    return [box(M(m, T(.25, 2.72, .62), Rz(.15), S(.9, .32, .32)), hexc('d9a050'), .15, .12)]
def book(h): return [box(M(h, T(0, -.2, .5), S(.8, 1.0, .12)), hexc('2a4a8a'), .05, .03)]
def dog(x, y, z, t, yaw=0.0, **k): return dg(M(T(x, y, z), Ry(yaw)), t, **SPOT, sit=True, s=1.0, **k)[0]
def walker(x, z, style, t, yaw=0.0, walk=1.0, **p): return character(M(T(x, 0, z), Ry(yaw)), style, P_(walk=walk, **p), t)
CONGA = dict(larm=(1.4, -.25), rarm=(1.4, -.25))
def conga(x, z, t, n=4, lead=NAN0, yaw=.9, step=1.7):
    """a conga line heading along +x (rotated by yaw); leader first"""
    o = []; dx, dz = math.sin(yaw), math.cos(yaw)
    for i in range(n + 1):
        sty = lead if i == 0 else folk(i + 40)
        k = math.sin(t * 7 + i) * .25
        o += character(M(T(x - dx * step * i, .1 * abs(math.sin(t * 7 + i)), z - dz * step * i), Ry(yaw), Rz(k * .3)), sty,
                       P_(mouth='grin' if i == 0 else 'smile', eyes='happy', walk=.6, **(CONGA if i else dict(larm=(1.0, 1.1), rarm=(1.0, 1.1)))), t)
    return o
@functools.lru_cache(maxsize=16)
def clock_img(txt, col=(230, 180, 40)):
    W, H = max(420, 90 * len(txt) + 60), 220; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 40, fill=(15, 15, 25, 235), outline=col + (255,), width=8)
    d.text((W / 2, H / 2), txt, font=ui.font(120), fill=col, anchor='mm'); return im
def hug(x, z, t, yaw=0.0, walk=0.0, happy=True):
    """Rory hugging Grandad side-on to camera (both visible)"""
    m = M(T(x, 0, z), Ry(yaw))
    o = character(M(m, T(.75, 0, 0), Ry(-.9)), GRAN, P_(mouth='smile' if happy else 'flat', eyes='happy' if happy else 'open', larm=(1.2, -.4), rarm=(1.0, -.2), walk=walk), t)
    o += character(M(m, T(-.55, 0, .25), Ry(.9)), RORY, P_(mouth='smile', eyes='closed' if happy else 'open', larm=(1.5, -.55), rarm=(1.5, -.55), walk=walk), t)
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = sqr(t) + character(M(T(-1.6, 0, 1.4), Ry(.3)), folk(3), P_(mouth='grin', eyes='happy', rarm=(2.2, .9)), t) + character(M(T(1.6, 0, 1.2), Ry(-.3)), folk(5), P_(mouth='grin', eyes='happy', larm=(2.2, .9)), t)
    ov = [(clock_img('00:00'), 540, 300, 1.0, pop(t, .02))] + ([st('YOU KEEP DOING IT', t, d * .5, size=86, y=480, bg=RED), tag('ALL YEAR', 600, size=90)] if b else [])
    return dict(items=items, cam=fc(3.4, 1.2, sg, 40, 36, 5.6, .1), env=nt(), ov=ov, cap_y=1620, flash=.5 if sg < .05 else 0)
def s_nan(t, d, G):
    sg = t / d; b = sg > .45
    items = street132(t, False) + conga(-1.4 - sg * 1.0, 1.6, t, n=3, yaw=-1.15, step=2.3)
    return dict(items=items, cam=frame_cam([(-2.4, 0, 1.6), (4.6, 0, -1.0)], (-.55, .12, 1), fov=lerp(42, 38, ease(sg)), margin=1.15, height=5.0), env=denv(),
                ov=[tag('NAN: THE CONGA', 300, size=96)] + ([st('STILL GOING', t, d * .45, size=100, y=450, bg=GOLD)] if b else []), cap_y=1620)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45; m = M(T(0, 0, 1.8), Ry(.15))
    items = lounge(t) + character(m, DAD0, P_(mouth='open', eyes='happy' if not b else 'tired', talk=.5, rarm=(1.4, -.1), rprop=sroll), t)
    return dict(items=items, cam=fc(1.8, 1.8, sg, 40, 35, 4.8, .1), env=lenv(), ov=[tag('DAD: A SAUSAGE ROLL', 300, size=72)] + ([st('FOR A YEAR', t, d * .45, size=110, y=450, bg=RED)] if b else []), cap_y=1620)
def s_gran(t, d, G):
    sg = t / d; b = sg > .55
    looky = math.sin(t * 3) * .6
    items = lounge(t) + character(M(T(0, 0, 1.8), Ry(looky * .6)), GRAN, P_(mouth='flat', eyes='look' if not b else 'open', hyaw=looky, hpitch=-.3 if not b else 0, larm=(.8, .5), rarm=(.8, .5)), t)
    ov = [tag('GRANDAD: HIS GLASSES', 300, size=68), st('SINCE 1984', t, .05, size=100, y=450, bg=GREY)] if not b else [tag('GRANDAD: HIS GLASSES', 300, size=68), st('ON HIS HEAD', t, d * .55, size=110, y=450, bg=BLUE)]
    return dict(items=items, cam=fc(1.6, 1.8, sg, 40, 34, 4.8, .1), env=lenv(), ov=ov, cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .6
    items = lounge(t, fire=False) + character(M(T(0, 0, 2.2)), RORY, P_(mouth='flat' if not b else 'sad', eyes='open' if not b else 'tired', rprop=book), t)
    return dict(items=items, cam=fc(1.6, 2.2, sg, 40, 35, 4.0, .1), env=lenv(), ov=[tag('RORY, 10', 300, size=100)] + ([st('BED BY 9', t, d * .35, size=110, y=450, bg=PURP)] if sg > .35 else []), cap_y=1620, vig=.2 + .25 * sg)
def s_stay(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t) + character(M(T(1.6, 0, 1.6), Ry(-.4)), MUM0, P_(mouth='open', talk=1 if not b else 0, eyes='open', rarm=(1.2, .2)), t)
    items += character(M(T(-1.4, 0, 2.0), Ry(.4)), RORY, P_(mouth='grin' if not b else 'shock', eyes='wide', larm=(2.2, .4), rarm=(2.2, .4), jump=.3 * abs(math.sin(t * 6)) if not b else 0), t)
    if b:
        for i, (x, sty) in enumerate(((-4.4, MAYOR), (4.4, HALE))): items += character(M(T(x, 0, -.4), Ry(-x * .12)), sty, P_(mouth='open', talk=1, eyes='wide', rarm=(1.8, .2)), t)
    return dict(items=items, cam=fc(3.0 if not b else 4.2, 1.2, sg, 40, 37, 5.6, .1), env=lenv(), ov=[st('STAY UP?!', t, .05, size=130, y=300, bg=GREEN)] + ([tag('EVERYONE HAS AN OPINION', 450, size=64)] if b else []), cap_y=1620)
def s_advice(t, d, G):
    sg = t / d; ph = 0 if sg < .35 else (1 if sg < .68 else 2)
    sty, lbl, col = ((MAYOR, '"BE THE MAYOR"', GOLD), (HALE, '"DO YOUR HOMEWORK"', BLUE), (DAD0, '"SAUSAGE ROLL"', RED))[ph]
    pr = dict(rprop=sroll) if ph == 2 else {}
    items = sqr(t) + character(M(T(1.0, 0, 1.2), Ry(-.35)), sty, P_(mouth='open', talk=1, eyes='wide', larm=(1.8, .3), **pr), t) + character(M(T(-1.8, 0, 2.2), Ry(.6)), RORY, P_(mouth='flat', eyes='open'), t)
    t0 = (0, .35, .68)[ph] * d
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 5.0, .1), env=nt(), ov=[st(lbl, t, t0 + .02, size=76, y=300, bg=col)], cap_y=1620)
def s_panic(t, d, G):
    sg = t / d; ph = min(2, int(sg * 3))
    items = sqr(t)
    items += tree_pine(-2.6, 0, .9, lights=True, t=t) + dg(M(T(-2.3, 2.6 + .1 * math.sin(t * 8), 1.0), Ry(.3)), t, **SPOT, sit=True, s=1.4, eyes='wide')[0]
    items += character(M(T(.4, 0, 1.4), Ry(-.1)), MUM0, P_(mouth='open', eyes='closed', larm=(2.0, .4), hpitch=-.2), t) if ph >= 1 else character(M(T(.4, 0, 1.4)), MUM0, P_(mouth='shock', eyes='wide'), t)
    if ph >= 2:
        items += character(M(T(3.2, .3, .8), Ry(-.6), Rx(.7)), MAYOR, P_(mouth='shock', eyes='wide', larm=(2.4, .6), rarm=(2.4, .6)), t) + conga(5.6, -1.4, t, n=2, yaw=-1.4, step=1.6)
    lbl = (('THE DOG: UP THE TREE', RED), ('MUM: MID-YAWN', PURP), ('THE MAYOR: TRIPS', GOLD))[ph]
    return dict(items=items, cam=fc(4.4, .6, sg, 42, 38, 6.4, .1), env=nt(), ov=[(clock_img('23:59:50', (255, 90, 90)), 540, 280, 1.0, .8), st(lbl[0], t, ph * d / 3 + .02, size=70, y=470, bg=lbl[1])], cap_y=1620, shake=.05)
def s_count(t, d, G):
    sg = t / d; b = sg > .45
    if not b:
        items = sqr(t) + character(M(T(0, 0, 1.8)), RORY, P_(mouth='shock', eyes='wide'), t)
        n = '3' if sg < .22 else '2'
        return dict(items=items, cam=fc(1.4, 1.8, sg, 40, 36, 4.0, .1), env=nt(), ov=[(clock_img(n, (255, 90, 90)), 540, 320, 1.0, 1.0)], cap_y=1620)
    looky = math.sin(t * 2.5) * .6
    items = sqr(t) + character(M(T(.8, 0, .6), Ry(looky * .4)), GRAN, P_(mouth='sad', eyes='look', hyaw=looky, hpitch=-.3, larm=(.6, .4), rarm=(.6, .4)), t) + character(M(T(-2.2, 0, 2.6), Ry(.7)), RORY, P_(mouth='sad', eyes='open'), t)
    return dict(items=items, cam=fc(2.4, 1.4, sg, 40, 36, 4.6, .1), env=nt(), ov=[st('40 YEARS. ON HIS OWN.', t, d * .65, size=70, y=300, bg=GREY)] if sg > .65 else [], cap_y=1620, vig=.35)
def s_hug(t, d, G):
    sg = t / d
    items = sqr(t) + hug(0, 1.4, t)
    for i, x in enumerate((-4.6, 4.6)): items += character(M(T(x, 0, -1.4), Ry(-x * .1)), folk(i + 20), P_(mouth='grin', eyes='happy', larm=(2.2, .4), rarm=(2.2, .4)), t)
    return dict(items=items, cam=fc(2.2, 1.4, sg, 40, 35, 4.6, .1), env=nt(), ov=[(clock_img('00:00'), 540, 300, 1.0, pop(t, .02))] + ([st('A HUG', t, d * .4, size=130, y=470, bg=RED)] if sg > .4 else []), cap_y=1620, flash=.7 if sg < .06 else 0)
def s_2027(t, d, G):
    sg = t / d; ph = 0 if sg < .3 else (1 if sg < .58 else 2)
    if ph == 0:
        items = street132(t, False) + tree_pine(0, -1.0, 1.0, lights=True, t=t) + dog(.5, 3.0, .2, t, 0, eyes='open')
        return dict(items=items, cam=fc(2.0, .4, sg, 40, 36, 6.2, .1), env=denv(), ov=[st('2027', t, .02, size=140, y=300, bg=GOLD), tag('THE DOG LIVES UP THE TREE', 450, size=60)], cap_y=1620)
    if ph == 1:
        k = (t * 1.6) % 1
        items = street132(t, False) + character(M(T(0, .2, 1.6), Rx(.25 + .5 * k)), MAYOR, P_(mouth='shock', eyes='wide', larm=(2.4, .6), rarm=(2.4, .6)), t)
        return dict(items=items, cam=fc(1.8, 1.6, sg, 40, 36, 5.0, .1), env=denv(), ov=[st('2027', t, .02, size=140, y=300, bg=GOLD), tag('THE MAYOR: STILL FALLING', 450, size=64)], cap_y=1620)
    items = street132(t, False) + hug(-.3 + sg * 1.2, 1.4, t, yaw=-.15, walk=.6)
    return dict(items=items, cam=fc(2.0, 1.4, sg, 40, 36, 4.6, .1), env=denv(), ov=[st('2027', t, .02, size=140, y=300, bg=GOLD), tag('STILL HUGGING GRANDAD', 450, size=64)], cap_y=1620)
def s_shop(t, d, G):
    sg = t / d
    items = street132(t, False) + hug(-1.0 + sg * 2.0, 1.6, t, yaw=-.15, walk=1.0)
    return dict(items=items, cam=fc(2.2, 1.6, sg, 40, 36, 4.8, .1), env=denv(), ov=[tag('EVERYWHERE. LIKE THIS.', 300, size=62)], cap_y=1620)
def s_found(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t) + hug(0, 1.8, t)
    return dict(items=items, cam=fc(1.8, 1.8, sg, 40, 34, 4.4, .1), env=lenv(), ov=[st('STOPPED LOOKING', t, .05, size=90, y=300, bg=BLUE)] + ([tag("HE'S FOUND IT", 450, size=90)] if b else []), cap_y=1620)
def s_end(t, d, G):
    sg = t / d
    items = sqr(t) + character(M(T(0, 0, 2.0)), RORY, P_(mouth='smile', eyes='open'), t)
    return dict(items=items, cam=fc(1.4, 2.0, sg, 40, 36, 4.0, .1), env=nt(), ov=[(clock_img('00:00'), 540, 280, 1.0, .9), st('WHAT WOULD YOU BE DOING?', t, .05, size=62, y=470, bg=PURP)] + ([st('CHOOSE CAREFULLY', t, d * .5, size=86, y=600, bg=RED)] if sg > .5 else []), cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, whatever you're doing at midnight on New Year's Eve, [drama] you keep doing. All year.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'boom', .45), (.5, 'whoosh', .4))),
    dict(say="[n] Nan was doing the conga. [flat] She's still doing it. The queue at the post office follows her.", fn=s_nan, music=1.0, pad=.1, sfx=P((.45, 'pop', .4),)),
    dict(say="[n] Dad was halfway through a sausage roll. [flat] He's been eating it for a year.", fn=s_dad, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Grandad was looking for his glasses. [flat] He's been looking since nineteen eighty-four. They're on his head.", fn=s_gran, music=1.0, pad=.1, sfx=P((.55, 'ding', .45),)),
    dict(say="[n] Me? I'm Rory. I'm ten. [flat] Every year, I'm in bed by nine. [sad] I've never done anything at midnight.", fn=s_me, music=.6, pad=.2, sfx=P()),
    dict(say="[n] But this year, Mum says I can stay up. [drama] So the whole town tells me what to do.", fn=s_stay, music=1.0, pad=.1, sfx=P((.05, 'cheer', .3), (.45, 'whoosh', .4))),
    dict(say="[n] The mayor says, be the mayor. Mr Hale says, do your homework. [flat] Dad says, sausage roll. Obviously.", fn=s_advice, music=1.0, pad=.1, sfx=P((.36, 'pop', .35), (.69, 'pop', .35))),
    dict(say="[n] Ten seconds to midnight. Everybody panics. [fast] The dog's halfway up the tree. Mum's mid-yawn. The mayor trips over the conga.", fn=s_panic, music=1.15, pad=.1, sfx=P((.05, 'riser', .4), (.7, 'thud', .45))),
    dict(say="[drama] Three. Two. [n] And I look at Grandad. Still looking for his glasses. [sad] Forty years. On his own.", fn=s_count, music=.5, pad=.15, sfx=P((.02, 'ding', .4), (.22, 'ding', .4))),
    dict(say="[n] So at midnight, I give him a hug.", fn=s_hug, music=1.1, pad=.2, sfx=P((.03, 'boom', .5), (.4, 'cheer', .4))),
    dict(say="[n] Now it's twenty twenty-seven. The dog lives up the tree. The mayor's still falling over. [flat] And I'm still hugging Grandad.", fn=s_2027, music=1.0, pad=.1, sfx=P((.3, 'pop', .3), (.58, 'pop', .3))),
    dict(say="[n] We go everywhere like this.", fn=s_shop, music=1.0, pad=.1, sfx=P()),
    dict(say="[n] He's stopped looking for his glasses. [up] He says he's found what he was looking for.", fn=s_found, music=.9, pad=.25, sfx=P((.5, 'ding', .35),)),
    dict(say="[q] What would you be doing at midnight? [n] Choose carefully.", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
