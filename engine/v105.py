"""Short 105 — 'He wanna pay full price' trend, Dad at the Christmas sales. Everyone wants a bargain, but my dad wants to pay full price. The telly's half price: he asks them to put it back up. Buy one get one free: he pays for both. The lady on the till offers ten percent off. YOU CHOOSE: A take it (he has to have a lie down, on the shop floor) / B pay double (they name the shop after him). Then Mum finds the receipt, so now he's taking it all back, because... 'everyone wants a bargain'. ~28s loop."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v19 import pop
from v64 import tag, st, folk, day_env, bub, to_screen
from v88 import kitchen, kenv

OUTFILE = 'Short 105 - Dad Wants To Pay Full Price.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1050; HANDHELD = True; GRADE = True
CAP_FIX = {'ten percent off': '10% off', 'ten percent': '10%'}
HIGHLIGHT = ['bargain', 'full', 'price', 'half', 'both', 'free', 'double', 'a', 'b', 'lie', 'down', 'shop', 'him', 'receipt', 'mum']

DADR = dict(DAD, glasses=hexc('111111'), shirt=hexc('1b1b22'), sleeve=hexc('1b1b22'), tie=hexc('f2c230'), pants=hexc('1b1b22'))
MUM0 = dict(MUM, sleeve=MUM['shirt'])
TILL = dict(skin=SKIN3, shirt=hexc('1f8fe0'), sleeve=hexc('1f8fe0'), stripe=hexc('ffd23a'), pants=hexc('2b2f3a'), hair=(hexc('1a1210'), 'bun'), seed=1051)
NOTE = hexc('6fcf7a')
def cash(h): return [box(M(h, T(0, .1, .4), Rz(-.6 + i * .3), T(0, .75, .05 * i), S(.6, 1.3, .05)), NOTE if i % 2 else hexc('4fae5e'), .2, .02) for i in range(5)]
UP = lambda h: M(h, T(0, -.1, 0), Rx(math.pi / 2), T(0, .45, .25))
def sh_env(): return env(INDOOR, sun_col=(.72, .7, .68), amb_sky=(.64, .63, .64), shadow_center=(0, 2, 0), shadow_size=24)

@functools.lru_cache(maxsize=16)
def sign(a, b, w=300, col=(226, 32, 44)):
    im = ui.rounded(w, 190, 18, col + (255,), (255, 255, 255, 255), 7); d = ImageDraw.Draw(im)
    d.text((w / 2, 78), a, font=ui.font(88), fill=(255, 240, 90), anchor='mm'); d.text((w / 2, 152), b, font=ui.font(40), fill=(255, 255, 255), anchor='mm'); return im
def shop(t):
    o = room(floor=hexc('e4e6ea'), wall=hexc('f6f2ea'), wall2=hexc('ece6da'), w=26, d=18, h=26) + ground(hexc('e4e6ea'), y=-.04); r = random.Random(6)
    for lv in range(4):
        o.append(box(M(T(0, 1.3 + lv * 1.9, -7.6), S(22, .2, 2)), hexc('c2c8d2')))
        for i in range(13): s = r.uniform(.8, 1.4); o.append(box(M(T(-10.2 + i * 1.7, 1.4 + lv * 1.9 + s / 2, -7.4), S(1.2, s, 1.2)), hexc(r.choice(['e85d5d', '5d8ae8', 'e8c35d', '5dc88a', 'b06ae8', 'ff9a4a'])), 0, .08))
    o.append(box(M(T(0, 10.2, -7.9), S(22, 2.2, .3)), hexc('e2202c'), .25, .06))
    return o
def tag_at(c, p, im, s=1.0): x, y = to_screen(c, p); return (im, x, y, 1.0, s)
def mob(t, loop=False):
    o = []
    for i, (x, z) in enumerate(((-3.3, -1.0), (3.3, -1.0), (-1.5, -3.4), (1.5, -3.4), (-4.4, -4.0), (4.4, -4.0))):
        dr = 1 if i % 2 else -1; xx = x + .5 * math.sin(t * 6 + i * 2)
        o += character(M(T(xx, 0, z), Ry(.5 * math.sin(t * 5 + i))), folk(i + 1), dict(mouth='open', eyes='wide', walk=.8, phase=t * 14 + i, larm=(2.7 + .2 * math.sin(t * 15 + i), .2), rarm=(2.7, .2), rprop=lambda h, i=i: [box(M(h, T(0, -.5, 0), S(2.2, 1.4, 1.2)), hexc(['5d8ae8', 'e85d5d', 'e8c35d', '5dc88a', 'b06ae8', 'ff9a4a'][i]), 0, .06)]), t)
    return o
def boxes(h): return [box(M(h, T(-1.4, -1.75 + i * 1.1, .6), Ry(.15 * (i % 2)), S(2.4 - .4 * i, 1.1, 1.5)), hexc(['5d8ae8', 'e85d5d', 'e8c35d'][i]), 0, .06) for i in range(2)]
def s_hook(t, d, G):
    sg = t / d; b = sg > .45
    items = shop(t) + mob(t) + character(M(T(0, 0, 1.9)), DADR, dict(mouth='flat' if not b else 'smile', eyes='open', larm=(.1, .05), rarm=(.4, .1) if not b else (2.2 + .12 * math.sin(t * 8), .25), rprop=cash if b else None), t)
    c = frame_cam([(-3.2, 0, 0), (3.2, 0, 0)], (0, .08, 1), fov=lerp(41, 37, ease((sg - .4) / .4)), margin=1.04, height=8.6)
    ov = [tag_at(c, (-2.7, 9.6, -7.4), sign('90%', 'OFF')), tag_at(c, (2.7, 9.6, -7.4), sign('SALE', 'TODAY ONLY'))] if not b else [st('FULL PRICE', t, d * .62, bg=(20, 20, 30), size=124, y=300)] * (sg > .62)
    return dict(items=items, cam=c, env=sh_env(), ov=ov, cap_y=1560, shake=.05 if not b else 0)
def s_telly(t, d, G):
    sg = t / d; b = sg > .46
    items = shop(t) + tv_stand(1.3, -2.2, 6) + tv(1.3, 4.4, -2.2, (.15, .45, .95) if int(t * 3) % 2 else (.5, .25, .9), w=5.4, h=3.6)
    items += character(M(T(-2.2, 0, 1.0), Ry(.35)), DADR, dict(mouth='flat' if not b else 'open', talk=1 if b else 0, eyes='open', hyaw=.15, larm=(.1, .05), rarm=(1.6, .1) if b else (.2, .1)), t)
    items += character(M(T(3.0, 0, 1.0), Ry(-.4)), TILL, dict(mouth='smile' if not b else 'shock', eyes='happy' if not b else 'wide', larm=(1.5, .1) if not b else (.3, .2), rarm=(.2, .1)), t)
    c = frame_cam([(-3.2, 0, 0), (3.6, 0, 0)], (0, .08, 1), fov=40, margin=1.04, height=8.4); k = (sg - .78) / .04
    return dict(items=items, cam=c, env=sh_env(), ov=[(sign('£200', 'WAS £400', 420), 540, 330, 1.0, 1.3)] if sg < .78 else [(sign('£400', 'THANK YOU', 420, (20, 20, 30)), 540, 330, 1.0, 1.3 * pop(t, d * .78))], cap_y=1580)
def jumper(m, col): return [box(M(m, S(1.6, 1.5, .4)), hexc(col), 0, .08)] + [box(M(m, T(s * 1.0, .1, 0), Rz(s * .5), S(.5, 1.4, .36)), hexc(col), 0, .08) for s in (-1, 1)] + [box(M(m, T(0, 0, .22), S(.7, .7, .04)), WHITE, 0, .02)]
def s_bogof(t, d, G):
    sg = t / d; b = sg > .52
    items = shop(t) + character(M(T(0, 0, 1.0)), DADR, dict(mouth='flat' if not b else 'smile', eyes='open' if not b else 'happy', look=(math.sin(t * 4), 0), larm=(1.3, .5), rarm=(1.3, .5), lprop=lambda h: jumper(M(UP(h), T(-.1, .9, .2)), 'd42a2a'), rprop=lambda h: jumper(M(UP(h), T(.1, .9, .2)), 'd42a2a')), t)
    c = frame_cam([(-3.4, 0, 1), (3.4, 0, 1)], (0, .08, 1), fov=lerp(40, 38, sg), margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=sh_env(), ov=[(sign('FREE!', 'BUY ONE GET ONE', 460), 540, 330, 1.0, 1.2)] if not b else [st('PAID FOR BOTH', t, d * .58, bg=(46, 139, 58), size=108, y=320)], cap_y=1580)
def till(x, z): return [box(M(T(x, 1.4, z), S(6.4, 2.8, 1.8)), hexc('1f8fe0'), 0, .1), box(M(T(x, 2.9, z), S(6.8, .25, 2.2)), WHITE, 0, .05), box(M(T(x + 2.2, 3.6, z), Rx(-.2), S(1.5, 1.1, .3)), hexc('2b2f3a'), 0, .06)]
def s_choice(t, d, G):
    items = shop(t) + till(1.2, -1.6) + character(M(T(1.6, 0, -3.4), Ry(-.2)), TILL, dict(mouth='open', talk=1 if t < d * .4 else 0, eyes='happy', rarm=(1.2, .5), larm=(1.2, .5)), t) + character(M(T(-1.9, 0, .8), Ry(.35)), DADR, dict(mouth='shock', eyes='wide', sweat=True, larm=(.4, .4), rarm=(.4, .4), hyaw=.1), t)
    c = frame_cam([(-3.0, 0, 0), (3.0, 0, 0)], (0, .1, 1), fov=40, margin=1.45, height=6.4, lift=-2.2)
    return dict(items=items, cam=c, env=sh_env(), ov=[C.choice_ov(t, d, '10% off, sir?', 'Take it', 'Pay double', t_count=(d - 2.0) / d, step=.45, y=1400)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; k = ease((sg - .18) / .2); a = k * math.pi / 2
    items = shop(t) + till(2.6, -4.2)
    items += character(M(T(lerp(0, 2.6, k), lerp(0, 1.3, k), 1.9), Rz(a)), dict(DADR, glasses=None), dict(mouth='shock' if k < 1 else 'flat', eyes='wide' if k < 1 else 'closed', larm=(.1, .05) if k < .9 else (.1, .9), rarm=(.1, .05)), t)
    items += character(M(T(-1.2, 0, -1.2), Ry(.1)), TILL, dict(mouth='open', eyes='wide', hpitch=.2, rarm=(1.2 + .5 * math.sin(t * 16), 0), larm=(.8, .4), rprop=lambda h: [box(M(h, T(0, -.1, .7), S(1.4, .1, 1.5)), hexc('c89a5a'))]), t)
    items += [box(M(T(3.6, 1.1, -.6), Rx(-.12), S(1.5, 2.2, .12)), hexc('ffd23a'), .1, .05), box(M(T(3.6, 1.3, -.5), Rx(-.12), S(.2, .9, .05)), BLACK), box(M(T(3.6, .6, -.42), Rx(-.12), S(.22, .22, .05)), BLACK)]
    c = frame_cam([(-3.4, 0, 1), (3.4, 0, 1)], (0, .16, 1), fov=lerp(40, 37, sg), margin=1.04, height=7.6)
    return dict(items=items, cam=c, env=sh_env(), ov=[C.banner_ov(t, 'A', 'Take it', y=220)] + ([st('SAVED: £4', t, d * .62, size=130, y=1480)] if sg > .62 else []), cap_y=1680)
def front(t):
    o = snowy_street(t, night=False, with_party=False, z_road=-24) + [box(M(T(0, 6, -7), S(16, 12, 5)), hexc('b04a3a'), 0, .15), box(M(T(0, 12.3, -7), S(17, .7, 6)), WHITE, 0, .15), box(M(T(0, 8.4, -4.3), S(9.4, 2.6, .5)), hexc('1b1b22'), .1, .08)]
    o += [box(M(T(s * 4.4, 3.4, -4.45), S(5.2, 4.8, .1)), (1, .88, .6), .7, .02) for s in (-1, 1)] + [box(M(T(0, 2.7, -4.45), S(2.8, 5.4, .12)), hexc('3a2a20'), 0, .02)]
    return o + [box(M(T(-6.8 + i * 1.24, 6.4, -3.9), Rx(.5), S(1.24, .16, 2.2)), hexc('d42a2a') if i % 2 else WHITE, 0, 0) for i in range(12)]
def s_B(t, d, G):
    sg = t / d; b = sg > .42
    items = front(t) + character(M(T(0, 0, 1.0)), DADR, dict(mouth='grin', eyes='happy', larm=(.4, .6), rarm=(2.9 - .1 * math.sin(t * 9), .05), rprop=cash, jump=.3 * abs(math.sin(t * 7))), t)
    for i, (x, s) in enumerate(((-3.3, TILL), (3.3, folk(2)))): items += character(M(T(x, 0, -.4), Ry(-.2 * x)), s, dict(mouth='open', eyes='happy', larm=(1.0, -.45 + .3 * math.sin(t * 18)), rarm=(1.0, -.45 + .3 * math.sin(t * 18))), t)
    r = random.Random(3)
    for i in range(50): items.append(box(M(T(r.uniform(-5, 5), 12 - (t * r.uniform(2, 4) + r.uniform(0, 12)) % 12, r.uniform(-3, 2)), Rz(t * 4 + i), S(.22, .3, .04)), hexc(r.choice(['ffd23a', 'ff4f6a', '4fb0ff', '6fcf7a'])), .4, 0))
    c = frame_cam([(-3.6, 0, 0), (3.6, 0, 0)], (0, .03, 1), fov=lerp(41, 39, sg), margin=1.04, height=10.5)
    nm = _nm('DAD\'S')
    return dict(items=items, cam=c, env=day_env(), ov=[tag_at(c, (0, 8.4, -4.0), nm, pop(t, d * .42))] * b + [C.banner_ov(t, 'B', 'Pay double', y=180)], cap_y=1600)
@functools.lru_cache(maxsize=2)
def _nm(s):
    im = Image.new('RGBA', (560, 190), (0, 0, 0, 0)); ImageDraw.Draw(im).text((280, 95), s, font=ui.font(150), fill=(255, 215, 70), anchor='mm'); return im
@functools.lru_cache(maxsize=2)
def receipt():
    im = ui.rounded(620, 620, 14, (252, 252, 248, 255), (180, 180, 180, 255), 4); d = ImageDraw.Draw(im)
    for i, (a, b) in enumerate((('TELLY', '£400'), ('JUMPER', '£30'), ('FREE JUMPER', '£30'), ('BAG FOR LIFE', '£80'), ('TIP', '£500'))): d.text((44, 60 + i * 78), a, font=ui.font(44), fill=(40, 40, 50), anchor='lm'); d.text((576, 60 + i * 78), b, font=ui.font(44), fill=(40, 40, 50), anchor='rm')
    d.rectangle((44, 446, 576, 452), fill=(40, 40, 50)); d.text((44, 525), 'TOTAL', font=ui.font(60), fill=(220, 30, 40), anchor='lm'); d.text((576, 525), '£1,040', font=ui.font(76), fill=(220, 30, 40), anchor='rm'); return ui.drop_shadow(im)
def s_end(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = kitchen(t) + character(M(T(-1.7, 0, .8), Ry(.3)), MUM0, dict(mouth='shock', eyes='wide', brows='angry', larm=(.3, .1), rarm=(1.5, -.1), rprop=lambda h: [box(M(h, T(0, -1.2, .4), S(.9, 3.4, .04)), WHITE, .2, 0)]), t)
        items += character(M(T(1.9, 0, .2), Ry(-.3)), DADR, dict(mouth='smile', eyes='wide', sweat=True, larm=(.1, .05), rarm=(.1, .05)), t)
        c = frame_cam([(-2.9, 0, .4), (2.9, 0, .4)], (0, .08, 1), fov=40, margin=1.04, height=8.8)
        return dict(items=items, cam=c, env=kenv(), ov=[(receipt(), 540, 400, 1.0, .95 * pop(t, d * .12))] if sg > .12 else [], cap_y=1580)
    items = shop(t) + mob(t) + character(M(T(0, 0, 1.9)), DADR, dict(mouth='sad', eyes='open', walk=.5, phase=t * 8, larm=(1.2, -.2), rarm=(1.2, -.2), rprop=boxes), t)
    c = frame_cam([(-3.2, 0, 0), (3.2, 0, 0)], (0, .08, 1), fov=41, margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=sh_env(), ov=[tag_at(c, (-2.7, 9.6, -7.4), sign('90%', 'OFF')), tag_at(c, (2.7, 9.6, -7.4), sign('SALE', 'TODAY ONLY'))], cap_y=1560, flash=.3 * max(0, 1 - (t - d * .5) * 7))

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[hype] Everyone wants a bargain! [drama] But my dad, wants to pay full price.", fn=s_hook, music=1.0, pad=.25, sfx=P((.0, 'cheer', .4), (.45, 'scratch', .4), (.62, 'cash', .7))),
    dict(say="[n] The telly was half price. [flat] He asked them to put it back up.", fn=s_telly, music=1.0, pad=.35, sfx=P((.05, 'ding', .4), (.78, 'cash', .7))),
    dict(say="[n] Buy one, get one free? [flat] He paid for both.", fn=s_bogof, music=1.0, pad=.35, sfx=P((.05, 'pop', .4), (.58, 'cash', .7))),
    dict(say="[drama] Then the lady on the till offered him ten percent off. You choose. [n] A, take it. B, pay double. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.9 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, [flat] he had to have a lie down.", fn=s_A, music=.8, pad=.6, sfx=P((.05, 'whoosh', .4), (.36, 'thud', .9), (.62, 'sad_trombone', .4))),
    dict(say="[n] If you picked B, [up] they named the shop after him.", fn=s_B, music=1.1, pad=.6, sfx=P((.05, 'whoosh', .4), (.42, 'cheer', .6), (.44, 'ding', .5))),
    dict(say="[n] Then Mum found the receipt. [flat] So now he's taking it all back, because,", fn=s_end, music=.8, pad=.0, sfx=P((.12, 'boom', .6), (.5, 'whoosh', .5))),
]
