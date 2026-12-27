"""Short 175 — 'In this town, you can take anything back to the shop. Anything. As long as you've got the receipt.' Dad took back his haircut (bald till he finds a better one); Nan took back Monday (the week starts on Tuesday now); Mr Hale tried to take back our class (the shop said no). Pip (10) has never had a receipt: everything he's got, Grandad made. On the twenty-seventh the returns queue goes round the whole town. The mayor takes back Christmas (it didn't fit), so everybody does: the tree, the snow, the lights, Grandad takes back his teeth. By lunch the shop is full and the town is just grey. All Pip has is his wooden robot, no receipt. The man at the till asks where it's from: 'My Grandad made it.' He goes very quiet: nobody's ever made him anything. So he swaps it, for everything: the snow, the tree, Grandad's teeth (in Dad's pocket) come back. Now the robot sits on his till and he says good morning to it every day. Grandad's making Pip a new one, this time with a receipt: 'For Pip. No returns.' 'What would you take back?' ~65s story."""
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
from v105 import shop
from v126 import street as street126
from v94 import house
from v145 import fc

OUTFILE = 'Short 175 - Take Anything Back.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1750; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'twenty-seventh,': '27th,'}
HIGHLIGHT = ['anything.', 'receipt.', 'haircut.', 'bald', 'monday.', 'tuesday', 'class.', 'no.', 'pip.', 'grandad', 'made.', 'queue', 'christmas.', 'fit.', 'teeth.', 'grey.',
             'robot.', 'robot', 'quiet.', 'anything', 'everything.', 'pocket.', 'morning', 'receipt.', 'returns.', 'you']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
BALD = dict(DAD0, hair=None)
PIP = dict(skin=SKIN, shirt=hexc('2f9a8a'), sleeve=hexc('2f9a8a'), stripe=WHITE, pants=hexc('3a3a4a'), hair=(hexc('c86a2a'), 'spiky'), scale=.8, seed=1751)
CLERK = dict(skin=SKIN3, shirt=hexc('1f8fe0'), sleeve=hexc('1f8fe0'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), hair=(hexc('1a1210'), 'flat'), glasses=hexc('222222'), seed=1752)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=20)
def senv(): return env(INDOOR, sun_col=(.74, .72, .7), amb_sky=(.64, .63, .64), shadow_center=(0, 2, 0), shadow_size=24)
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def genv(): return env(DAY, sky_top=(.5, .5, .52), sky_bot=(.62, .62, .64), sun_col=(.6, .6, .62), amb_sky=(.55, .55, .57), amb_gnd=(.35, .35, .36), fog=(.6, .6, .62), shadow_center=(0, 2, 0), shadow_size=30)
def street(t, n=14): return street126(t, n=n) + tree_pine(-8, -6, 1.2, lights=True, t=t, snow=True)
def grey_street(t):
    o = ground(hexc('8a8a88')) + road(-14, 300, 10)
    return o + [i for j, x in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(x, -23, 5.8, 6.6 + j % 2, '8c8c90', lit=False)]

# ---------- props ----------
def counter(x=0, z=-1.4, w=7.0):
    return [box(M(T(x, 1.25, z), S(w, 2.5, 1.6)), hexc('d8dce4'), 0, .05), box(M(T(x, 2.55, z), S(w + .3, .15, 1.9)), hexc('3a4a6a'), .2, .03),
            box(M(T(x + w / 2 - .8, 3.1, z), S(1.2, .9, 1.0)), hexc('2a2a30'), .2, .05), box(M(T(x + w / 2 - .8, 3.6, z + .1), Rx(-.5), S(.9, .5, .08)), (.3, .8, .5), .8, 0)]
def pile(x, z, n=9, seed=1):
    r = random.Random(seed); o = []
    for i in range(n):
        o.append(box(M(T(x + r.uniform(-1.4, 1.4), .5 + (i // 3) * 1.0, z + r.uniform(-.6, .6)), Ry(r.uniform(-.5, .5)), S(r.uniform(.9, 1.5), .9, r.uniform(.8, 1.3))), hexc(r.choice(['d42a2a', '2e8b3a', 'e8c030', '2f6fd0', 'c8a8f0'])), .1, .05))
    return o
def wbot(m, s=1.0, glow=0.0):
    """small wooden robot, ~1.4 tall"""
    w = hexc('c88a4a'); dk = hexc('8a5a2a'); m = M(m, S(s))
    o = [box(M(m, T(0, .55, 0), S(.7, .6, .45)), w, 0, .05), box(M(m, T(0, 1.05, 0), S(.55, .45, .45)), w, 0, .05)]
    o += [box(M(m, T(q * .2, .12, 0), S(.2, .3, .25)), dk, 0, .03) for q in (-1, 1)] + [box(M(m, T(q * .45, .6, 0), S(.16, .45, .2)), dk, 0, .03) for q in (-1, 1)]
    o += [ball(M(m, T(q * .13, 1.1, .23), S(.1, .1, .04)), (.1, .1, .1) if glow < .3 else (.4, 1, .5), glow) for q in (-1, 1)] + [box(M(m, T(0, .97, .23), S(.22, .05, .02)), dk)]
    return o + [cyl(M(m, T(0, 1.4, 0), S(.04, .25, .04)), dk), ball(M(m, T(0, 1.55, 0), S(.1)), hexc('d42a2a'), .3)]
def bot_hand(h): return wbot(M(h, T(0, -.4, .6)), 1.0)
def hair_hand(h): return [box(M(h, T(0, -.3, .6), S(1.0, .5, .9)), hexc('3a2a1d'), 0, .1)]
def page_hand(h): return [box(M(h, T(0, -.3, .55), S(1.2, 1.4, .05)), WHITE, 0, .02), box(M(h, T(0, .2, .58), S(1.2, .35, .02)), hexc('d42a2a'))]
def tree_hand(h): return tree_pine(0, 0, .5)[:0] + [(k, M(h, T(0, -.3, .7), mm), c, e, bv) for k, mm, c, e, bv in tree_pine(0, 0, .55, lights=True)]
def teeth_hand(h): return [box(M(h, T(0, -.3, .6), S(.7, .25, .5)), hexc('f4f0e8'), .1, .1), box(M(h, T(0, -.42, .6), S(.72, .1, .52)), hexc('e88a9a'), 0, .05)]
@functools.lru_cache(maxsize=4)
def rec_img(a, b):
    W, H = 520, 640; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(0, 0), (W - 10, 0), (W - 10, H - 40)] + [(W - 10 - i * 40, H - 40 + (20 if i % 2 else 0)) for i in range(1, 14)] + [(0, H - 40)]
    d.polygon([(x + 8, y + 12) for x, y in pts], fill=(20, 20, 30, 110)); d.polygon(pts, fill=(252, 250, 244, 255), outline=(40, 40, 40, 255))
    d.text(((W - 10) / 2, 70), 'RECEIPT', font=ui.font(64), fill=(40, 40, 40), anchor='mm'); d.line((40, 120, W - 50, 120), fill=(120, 120, 120), width=4)
    d.text((40, 170), '1 x ROBOT', font=ui.font(48), fill=(40, 40, 40)); d.text((40, 240), 'MADE BY GRANDAD', font=ui.font(40), fill=(90, 90, 90))
    d.line((40, 320, W - 50, 320), fill=(120, 120, 120), width=4)
    d.text(((W - 10) / 2, 390), a, font=ui.font(80), fill=(40, 120, 220), anchor='mm'); d.text(((W - 10) / 2, 490), b, font=ui.font(62), fill=(212, 42, 42), anchor='mm')
    return im
def till_scene(t, cust, pose, yaw=-.5, clerk_pose=None, extra=None, cx=-1.8):
    items = shop(t) + counter() + character(M(T(1.2, 0, -2.8), Ry(-.25)), CLERK, clerk_pose or P_(mouth='smile', eyes='open', larm=(.9, .2), rarm=(.9, .2)), t)
    if cust: items += character(M(T(cx, 0, .4), Ry(yaw)), cust, pose, t)
    return items + (extra or [])
def tcam(sg, a=38, b=34): return fc(3.0, -.4, sg, a, b, 6.0, .1)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = till_scene(t, None, None, clerk_pose=P_(mouth='grin', eyes='happy', larm=(1.8, .5), rarm=(1.8, .5))) + pile(-2.0, -.4, 12)
    ov = [st('RETURNS: ANYTHING', t, .05, size=90, y=300, rot=-3, bg=RED)] + ([st('KEEP THE RECEIPT', t, d * .55, size=80, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=tcam(sg), env=senv(), ov=ov, cap_y=1620, flash=.3 if abs(sg - .55) < .03 else 0)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45
    items = till_scene(t, BALD, P_(mouth='flat', eyes='open', rarm=(1.5, .1) if not b else (.1, .05), rprop=hair_hand if not b else None, hyaw=.3), -.4)
    return dict(items=items, cam=tcam(sg), env=senv(), ov=[tag("DAD'S HAIRCUT", 300, size=86)] + ([st('RETURNED', t, d * .45, size=110, y=450, bg=RED)] if b else []), cap_y=1620)
def s_nan(t, d, G):
    sg = t / d; b = sg > .45
    items = till_scene(t, NAN0, P_(mouth='grin', eyes='happy', rarm=(1.5, .1), rprop=page_hand, hyaw=.3), -.4)
    return dict(items=items, cam=tcam(sg), env=senv(), ov=[tag('NAN RETURNS MONDAY', 300, size=80)] + ([st('WEEK STARTS TUESDAY', t, d * .45, size=76, y=450, bg=GOLD)] if b else []), cap_y=1620)
def s_hale(t, d, G):
    sg = t / d; b = sg > .45
    items = till_scene(t, HALE, P_(mouth='open', eyes='wide', larm=(1.2, .4), rarm=(1.2, .4), hyaw=.3), -.4, clerk_pose=P_(mouth='flat', eyes='tired', larm=(1.1, -.6), rarm=(1.1, -.6)) if b else None, cx=-1.2)
    for i, x in enumerate((-5.4, -4.0, -2.6)): items += character(M(T(x, 0, 2.6), Ry(.3)), folk(i + 2, scale=.75), P_(mouth='sad', eyes='open'), t)
    return dict(items=items, cam=fc(4.4, -.2, sg, 40, 36, 6.8, .12), env=senv(), ov=[tag('HALE RETURNS OUR CLASS', 300, size=58)] + ([st('NO.', t, d * .45, size=150, y=460, bg=RED)] if b else []), cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t) + character(M(T(-.6, 0, 2.2), Ry(.2)), PIP, P_(mouth='smile', eyes='happy', rarm=(1.5, .1), rprop=bot_hand), t)
    items += character(M(T(2.6, 0, 1.4), Ry(-.4)), GRAN, P_(mouth='smile', eyes='happy', larm=(.5, .2)), t)
    return dict(items=items, cam=fc(3.0, 2.0, sg, 40, 36, 6.0, .1), env=lenv(), ov=[tag('PIP, 10', 300, size=100)] + ([st('GRANDAD MADE IT', t, d * .55, size=84, y=450, bg=GOLD)] if b else []), cap_y=1620)
def s_queue(t, d, G):
    sg = t / d; items = street(t, 10)
    for i in range(9):
        x = 9 - i * 2.4; items += character(M(T(x, 0, -2 + .4 * (i % 2)), Ry(-.9)), folk(i), P_(mouth='flat', eyes='tired', walk=.2, rarm=(1.2, .1), rprop=lambda h, i=i: [box(M(h, T(0, -.5, .6), S(1.2, 1.0, .9)), hexc(('d42a2a', '2e8b3a', 'e8c030', '2f6fd0')[i % 4]), .1, .05)]), t)
    return dict(items=items, cam=fc(6.0, -1.6, sg, 40, 36, 5.2, .12), env=denv(), ov=[st('27TH: RETURNS DAY', t, .05, size=86, y=300, bg=RED), tag('THE QUEUE', 450, size=80)], cap_y=1620)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .45
    items = till_scene(t, MAYOR, P_(mouth='flat', eyes='open', larm=(.9, .5), hyaw=.3), -.4) + tree_pine(-3.6, .9, .5, lights=True, t=t)
    return dict(items=items, cam=tcam(sg), env=senv(), ov=[tag('MAYOR RETURNS CHRISTMAS', 300, size=58)] + ([st("DIDN'T FIT", t, d * .45, size=120, y=450, bg=RED)] if b else []), cap_y=1620)
def s_all(t, d, G):
    sg = t / d; k = min(1, sg * 1.3)
    items = street(t, int(14 * (1 - k))) if sg < .4 else grey_street(t)
    items += character(M(T(-2.0, 0, 1.4), Ry(.3)), GRAN, P_(mouth='flat', eyes='open', rarm=(1.5, .1), rprop=teeth_hand), t) + character(M(T(2.2, 0, 1.0), Ry(-.3)), NAN0, P_(mouth='shock', eyes='wide'), t)
    ov = [st('THE TREE', t, .05, size=80, y=280, bg=GREEN, rot=-6)] + ([st('THE SNOW', t, d * .2, size=80, y=390, bg=BLUE, rot=4)] if sg > .2 else []) + ([st("GRANDAD'S TEETH", t, d * .55, size=80, y=500, bg=RED, rot=-3)] if sg > .55 else [])
    return dict(items=items, cam=fc(3.4, 1.2, sg, 40, 36, 6.6, .1), env=denv() if sg < .4 else genv(), ov=ov, cap_y=1620)
def s_grey(t, d, G):
    sg = t / d; items = grey_street(t)
    for i, x in enumerate((-4, 0, 4)): items += character(M(T(x, 0, 0)), dict(folk(i + 4), shirt=(.5, .5, .52), sleeve=(.5, .5, .52)), P_(mouth='sad', eyes='tired'), t)
    return dict(items=items, cam=fc(4.4, 0, sg, 40, 36, 6.6, .1), env=genv(), ov=[tag('JUST GREY', 300, size=100, dark=True)], cap_y=1620, vig=.4)
def s_robot(t, d, G):
    sg = t / d; items = grey_street(t) + character(M(T(0, 0, 1.6)), PIP, P_(mouth='sad', eyes='open', rarm=(1.3, .1), rprop=bot_hand, hpitch=.2), t)
    return dict(items=items, cam=fc(1.8, 1.6, sg, 40, 36, 4.4, .08), env=genv(), ov=[st('NO RECEIPT', t, d * .4, size=110, y=300, bg=GREY)] if sg > .4 else [], cap_y=1620, vig=.4)
def s_where(t, d, G):
    sg = t / d; items = till_scene(t, PIP, P_(mouth='open', talk=1, eyes='open', rarm=(1.5, .1), rprop=bot_hand, hyaw=.4), -.6, clerk_pose=P_(mouth='flat', eyes='open', hpitch=.2), cx=-1.2)
    return dict(items=items, cam=fc(3.0, -.6, sg, 40, 36, 6.2, .1), env=senv(), ov=[tag("WHERE'S IT FROM?", 300, size=90)] + ([st('GRANDAD MADE IT', t, d * .5, size=84, y=450, bg=GOLD)] if sg > .5 else []), cap_y=1620)
def s_quiet(t, d, G):
    sg = t / d; items = shop(t) + counter() + character(M(T(1.0, 0, -3.0), Ry(-.15)), CLERK, P_(mouth='sad', eyes='tired', hpitch=.15, larm=(.6, .3), rarm=(.6, .3)), t) + wbot(M(T(-.6, 2.6, -1.3)), 1.3)
    return dict(items=items, cam=fc(2.0, -2.4, sg, 40, 36, 5.6, .08), env=senv(), ov=[tag('NOBODY EVER', 300, size=80, dark=True), tag('MADE HIM ANYTHING', 420, size=70, dark=True)] if sg > .4 else [], cap_y=1620, vig=.45)
def s_swap(t, d, G):
    sg = t / d; b = sg > .35
    items = till_scene(t, PIP, P_(mouth='shock' if b else 'open', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)), -.4, clerk_pose=P_(mouth='grin', eyes='happy', larm=(2.4, .5), rarm=(2.4, .5)), cx=-1.2)
    if b:
        k = (sg - .35) / .65
        for i in range(14):
            a = i * .9 + 1; r = 2 + 9 * k
            items.append(box(M(T(math.cos(a) * r * .7, 3 + 5 * math.sin(a) * k + 2 * k, -2 + 4 * k), Rz(t * 4 + i), S(.9)), hexc(('d42a2a', '2e8b3a', 'e8c030', '2f6fd0', 'ffffff')[i % 5]), .3, .05))
    return dict(items=items, cam=tcam(sg), env=senv(), ov=[st('SWAPPED', t, .05, size=110, y=300, bg=GREEN)] + ([st('FOR EVERYTHING', t, d * .35, size=96, y=450, bg=GOLD)] if b else []), cap_y=1620, flash=.5 if abs(sg - .35) < .04 else 0)
def s_back(t, d, G):
    sg = t / d; b = sg > .55
    items = street(t, 30) + character(M(T(-1.8, 0, 1.4), Ry(.4)), DAD0, P_(mouth='shock' if b else 'grin', eyes='wide' if b else 'happy', rarm=(1.4, .1) if b else (1.8, .4), rprop=teeth_hand if b else None), t)
    items += character(M(T(2.0, 0, 1.4), Ry(-.4)), GRAN, P_(mouth='open' if b else 'smile', eyes='happy', larm=(1.6, .4) if b else (.2, .1)), t)
    return dict(items=items, cam=fc(3.4, 1.4, sg, 40, 36, 6.6, .1), env=denv(), ov=[tag('IT ALL COMES BACK', 300, size=86)] + ([st("IN DAD'S POCKET", t, d * .55, size=84, y=450, bg=RED)] if b else []), cap_y=1620, flash=.4 if sg < .05 else 0)
def s_morning(t, d, G):
    sg = t / d; items = shop(t) + counter() + character(M(T(1.0, 0, -3.0), Ry(-.15)), CLERK, P_(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(1.8, .4)), t) + wbot(M(T(-.6, 2.6, -1.3)), 1.3, glow=.0)
    return dict(items=items, cam=fc(2.0, -2.4, sg, 40, 36, 5.6, .08), env=senv(), ov=[st('GOOD MORNING, ROBOT', t, .1, size=76, y=300, bg=GOLD)], cap_y=1620)
def s_new(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge(t) + character(M(T(-1.8, 0, 1.6), Ry(.5)), GRAN, P_(mouth='smile', eyes='happy', rarm=(1.4, .3), rprop=bot_hand if not b else None), t)
    items += character(M(T(1.8, 0, 1.8), Ry(-.5)), PIP, P_(mouth='grin', eyes='happy', larm=(1.4, .3), lprop=bot_hand if b else None), t)
    ov = [tag('A NEW ONE', 300, size=96)] if not b else [(rec_img('FOR PIP', 'NO RETURNS'), 540, 430, 1.0, .85 * pop(t, d * .5))]
    return dict(items=items, cam=fc(3.4, 1.7, sg, 40, 36, 6.2, .1), env=lenv(), ov=ov, cap_y=1620)
def s_end(t, d, G):
    sg = t / d; items = till_scene(t, PIP, P_(mouth='smile', eyes='open', larm=(1.4, .6), rarm=(1.4, .6), hyaw=.2), -.2, cx=-1.4)
    return dict(items=items, cam=tcam(sg), env=senv(), ov=[st('WHAT WOULD YOU', t, .05, size=100, y=300, bg=PURP), st('TAKE BACK?', t, .15, size=110, y=450, bg=RED)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, you can take anything back to the shop. [drama] Anything. As long as you've got the receipt.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.55, 'cash', .5))),
    dict(say="[n] Dad took back his haircut. [flat] He's bald till he finds a better one.", fn=s_dad, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Nan took back Monday. [flat] Our week starts on Tuesday now.", fn=s_nan, music=1.0, pad=.1, sfx=P((.45, 'cash', .4),)),
    dict(say="[n] Mr Hale tried to take back our class. [flat] The shop said no.", fn=s_hale, music=1.0, pad=.1, sfx=P((.45, 'buzz', .5),)),
    dict(say="[n] Me? I'm Pip. I'm ten. [flat] I've never had a receipt. Everything I've got, Grandad made.", fn=s_me, music=1.0, pad=.15, sfx=P((.3, 'pop', .4),)),
    dict(say="[n] But on the twenty-seventh, the returns queue goes round the whole town.", fn=s_queue, music=1.0, pad=.1, sfx=P((.05, 'whoosh', .4),)),
    dict(say="[n] Then the mayor takes back Christmas. [drama] It didn't fit.", fn=s_mayor, music=.6, pad=.1, sfx=P((.45, 'boom', .5),)),
    dict(say="[n] So everybody does. The tree. The snow. [flat] Grandad takes back his teeth.", fn=s_all, music=1.0, pad=.1, sfx=P((.05, 'cash', .3), (.25, 'cash', .3), (.55, 'pop', .4))),
    dict(say="[n] By lunch, the shop is full, [drama] and the town is just grey.", fn=s_grey, music=.4, pad=.15, sfx=P((.1, 'power_down', .4),)),
    dict(say="[n] All I've got is my robot. [flat] No receipt.", fn=s_robot, music=.3, pad=.15, sfx=P()),
    dict(say="[n] The man at the till says, where's it from? [flat] I say, my Grandad made it.", fn=s_where, music=.4, pad=.15, sfx=P()),
    dict(say="[sad] He goes very quiet. He says nobody's ever made him anything.", fn=s_quiet, music=.3, pad=.25, sfx=P()),
    dict(say="[n] So he swaps it. [up] For everything.", fn=s_swap, music=1.2, pad=.1, sfx=P((.35, 'boom', .5), (.4, 'cheer', .4))),
    dict(say="[n] The snow comes back. The tree comes back. [flat] Grandad's teeth come back. In Dad's pocket.", fn=s_back, music=1.0, pad=.1, sfx=P((.05, 'whoosh', .4), (.6, 'pop', .4))),
    dict(say="[n] Now my robot sits on his till. [flat] He says good morning to it. Every day.", fn=s_morning, music=1.0, pad=.1, sfx=P((.4, 'ding', .3),)),
    dict(say="[n] And Grandad's making me a new one. [up] This time with a receipt. It says, for Pip. No returns.", fn=s_new, music=1.0, pad=.15, sfx=P((.5, 'ding', .5),)),
    dict(say="[q] What would you take back?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
