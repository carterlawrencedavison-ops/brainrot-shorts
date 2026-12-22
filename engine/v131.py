"""Short 131 — 'Dear Santa, I'm a size...' trend (on-screen letter, size, then a ridiculous wish), family edition. Dad: size large, he'd like a nap until March. Nan: size sixteen, she'd like a motorbike. The dog: size dog, he'd like the turkey, all of it. YOU CHOOSE my letter: A size small, so just a PS5 (Santa sends a PS5, size small, it's this big) / B size Santa, so I'd like your job (he says yes: he's on our sofa, I'm on the roof). Now Santa's on our sofa writing his own letter. 'It says,' loops into 'Dear Santa, I'm a size large...' ~30s loop."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v19 import pop
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_, house
from v108 import tbl
from v123 import dg
from v128 import helm
from lib4 import SANTA, turkey

OUTFILE = 'Short 131 - Dear Santa Im A Size.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 122; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1310; HANDHELD = True; GRADE = True
CAP_FIX = {'sixteen': '16', 'Sixteen': '16'}
HIGHLIGHT = ['santa', 'size', 'large', 'nap', 'march', '16', 'motorbike', 'dog', 'turkey', 'small', 'ps5', 'big', 'job', 'yes', 'sofa', 'roof', 'letter']

MILO = dict(skin=SKIN2, shirt=hexc('35b0ff'), sleeve=hexc('35b0ff'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('3a2414'), 'spiky'), scale=.84, seed=1311)
MSAN = dict(SANTA, scale=.84, seed=1312)
NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, sleeve=DAD['shirt'])
DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); L = 'look'; SIT = dict(lleg=-1.5, rleg=-1.5, jump=-1.45); Z = 3.4
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def nt(**k): return env(nightenv(), sun_col=(.72, .68, .84), amb_sky=(.56, .54, .68), **k)
def pen(h): return [box(M(h, T(0, -.4, .25), Rx(.3), S(.16, 1.1, .16)), hexc('d42a2a'), .1, .03)]
def pad(h): return [box(M(h, T(0, -.3, .7), Rx(-1.2), S(1.3, 1.7, .06)), hexc('fffceb'), .2, 0)]
def letter(size, wish):
    from PIL import Image, ImageDraw
    W, H = 860, 470; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 18, fill=(255, 252, 235, 255), outline=(40, 40, 40, 255), width=5)
    d.text((40, 24), 'Dear Santa,', font=ui.font(70, 1), fill=(200, 30, 40))
    d.text((40, 140), "I'm a size", font=ui.font(58, 1), fill=(25, 25, 35)); d.text((40 + d.textlength("I'm a size ", font=ui.font(58, 1)), 140), size, font=ui.font(58, 1), fill=(40, 120, 220))
    for i, l in enumerate(wish.split('|')): d.text((40, 240 + i * 82), l, font=ui.font(54, 1), fill=(25, 25, 35))
    return ui.drop_shadow(im, blur=10, alpha=90)
L_DAD = letter('LARGE', "I'd like a nap.|Until March.")
L_NAN = letter('16', "I'd like a|MOTORBIKE.")
L_DOG = letter('DOG', "I'd like the turkey.|All of it.")
def card(img, t, t0=.05, y=300): return (img, 540, y, 1.0, pop(t, t0) * .8)

def sofa_writer(t, who, style, writing=True):
    pose = dict(SIT, mouth='flat', eyes=L, hpitch=.35, larm=(1.0, -.1), rarm=(1.0 + .08 * math.sin(t * 14), -.15), lprop=pad, rprop=pen)
    return lounge_(t) + couch(0, .3, hexc('3f6fb5')) + character(M(T(0, 1.95, .6)), style, pose, t)
def s_dad(t, d, G):
    sg = t / d
    items = sofa_writer(t, 'dad', DAD0)
    return dict(items=items, cam=fc(2.2, .8, sg, 40, 36, 7.0, .12), env=cosy(t), ov=[card(L_DAD, t)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .55
    if not b:
        items = kitchen(t) + tbl(Z) + character(M(T(0, .8, Z - 2.3)), NAN0, dict(mouth='flat', eyes=L, hpitch=.3, larm=(1.1, -.2), rarm=(1.1 + .08 * math.sin(t * 14), -.2), rprop=pen), t) + [box(M(T(0, 2.4, Z - .4), S(1.4, .04, 1.8)), hexc('fffceb'), .2, 0)]
        return dict(items=items, cam=fc(2.2, Z - 1, sg, 40, 37, 7.6, .14), env=kenv(), ov=[card(L_NAN, t)], cap_y=1600)
    k = (sg - .55) / .45; x = lerp(-3, 2, k)
    bike = lambda m: [box(M(m, T(0, 1.9, 0), S(4.2, 1.0, 1.0)), hexc('d42a2a'), .1, .2), cyl(M(m, T(-1.9, 1.0, 0), Rx(1.571), S(1.9, .5, 1.9)), hexc('1a1a1a')), cyl(M(m, T(1.9, 1.0, 0), Rx(1.571), S(1.9, .5, 1.9)), hexc('1a1a1a')), box(M(m, T(1.9, 3.0, 0), S(.2, 1.4, 2.2)), hexc('8a92a0'), .1, .05), ball(M(m, T(2.2, 2.4, 0), S(.5)), (1, 1, .7), 1)]
    items = snowy_street(t, night=False, with_party=False, z_road=-14) + [i for j, xx in enumerate((-9.6, -3.2, 3.2, 9.6)) for i in house(xx, -23, 5.8, 6.6, ('a85a48', '6b7a8f', 'a3866a', '7a6b8a')[j], lit=False)] + bike(M(T(x, 0, 1.0), Ry(-.9)))
    items += character(M(T(x, 0, 1.0), Ry(-.9), T(-.3, 2.2, 0), Ry(math.pi / 2)), dict(NAN0, hair=None, head_extra=helm), dict(SIT, mouth='grin', eyes='wide', larm=(1.4, -.1), rarm=(1.4, -.1)), t)
    return dict(items=items, cam=cam((x * .6, 4.6, 15), (x * .6, 3.8, 0), 42), env=day_env(), ov=[st('NAN', t, d * .57, size=140, y=300)], cap_y=1600, shake=.04)
def s_dog(t, d, G):
    sg = t / d; b = sg > .55
    o, _ = dg(M(T(-1.4, 0, .8), Ry(.3)), t, c=hexc('c98a4a'), dk=hexc('8a5a2a'), mz=hexc('f0d8b0'), sit=True, s=1.5, happy=b, hy=.3 if b else 0)
    items = lounge_(t) + o + [box(M(T(1.0, .05, 2.0), Ry(-.2), S(1.6, .04, 2.0)), hexc('fffceb'), .2, 0)]
    if b: items += turkey(M(T(1.9, .3, 1.0), S(1.4)))
    return dict(items=items, cam=fc(2.6, .9, sg, 40, 36, 6.6, .12), env=cosy(t), ov=[card(L_DOG, t)] if not b else [st('ALL OF IT', t, d * .56, size=130, y=300)], cap_y=1600)
def s_choice(t, d, G):
    items = lounge_(t) + character(M(T(0, 0, 1.0)), MILO, dict(mouth='grin', eyes=L, larm=(1.0, -.1), rarm=(1.0 + .08 * math.sin(t * 14), -.15), lprop=pad, rprop=pen), t)
    return dict(items=items, cam=frame_cam([(-2.6, 0, 1.0), (2.6, 0, 1.0)], (0, .1, 1), fov=42, margin=1.25, height=6.6, lift=-3.0), env=cosy(t), ov=[C.choice_ov(t, d, 'What do I write?', "Size small: just a PS5", "Size Santa: your job", t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300)
def ps5(m, s=1.0):
    m = M(m, S(s)); return [box(M(m, T(0, 1.0, 0), S(.5, 2.0, 1.4)), WHITE, .2, .15), box(M(m, T(0, 1.0, 0), S(.56, 1.9, .5)), hexc('1a1a22'), .05, .05), box(M(m, T(.6, .25, .3), S(1.0, .3, .7)), WHITE, .2, .1)]
def s_A(t, d, G):
    sg = t / d; b = sg > .55; bn = [C.banner_ov(t, 'A', 'Size small: just a PS5', y=140)]
    if not b:
        items = lounge_(t) + character(M(T(0, 0, 1.0)), MILO, dict(mouth='grin', eyes=L, larm=(1.0, -.1), rarm=(1.0, -.15), lprop=pad, rprop=pen), t)
        return dict(items=items, cam=fc(2.0, 1.0, sg, 40, 36, 6.4, .1), env=cosy(t), ov=bn + [card(letter('SMALL', 'So just a PS5.|Thanks.'), t, y=440)], cap_y=1600)
    k = (sg - .55) / .45
    hand = lambda h: [box(M(h, T(0, -.35, .35), S(1.0, .14, 1.0)), MILO['skin'], .03, .08)] + ps5(M(h, T(0, -.3, .4)), .16)
    items = lounge_(t) + character(M(T(0, 0, 1.6)), MILO, dict(mouth='shock' if k < .5 else 'flat', eyes='wide', larm=(1.25, -.35), rarm=(1.25, -.35), hpitch=.25), t) + [box(M(T(0, 2.55, 3.15), S(1.3, .14, 1.0)), MILO['skin'], .03, .08)] + ps5(M(T(0, 2.62, 3.2), Ry(.5)), .17)
    return dict(items=items, cam=cam((0, 4.2, 12.5), (-.4, 3.3, 1.6), 34), env=cosy(t), ov=bn + [st('ACTUAL SIZE', t, d * .7, size=110, y=420)] if sg > .7 else bn, cap_y=1600)
def s_B(t, d, G):
    sg = t / d; n = 0 if sg < .38 else 1 if sg < .6 else 2 if sg < .8 else 3; bn = [C.banner_ov(t, 'B', 'Size Santa: your job', y=140)]
    if n == 0:
        items = lounge_(t) + character(M(T(0, 0, 1.0)), MILO, dict(mouth='grin', eyes=L, larm=(1.0, -.1), rarm=(1.0, -.15), lprop=pad, rprop=pen), t)
        return dict(items=items, cam=fc(2.0, 1.0, sg, 40, 36, 6.4, .1), env=cosy(t), ov=bn + [card(letter('SANTA', "So I'd like|your job."), t, y=440)], cap_y=1600)
    if n == 1:
        items = lounge_(t) + character(M(T(0, 0, 1.0)), SANTA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.6, .2)), t)
        c = fc(1.8, 1.0, sg, 40, 36, 6.8, .1)
        return dict(items=items, cam=c, env=cosy(t), ov=bn + [bub(c, (0, 5.4, 1.0), 'YES!', 'say', 120)], cap_y=1600)
    if n == 2:
        items = lounge_(t) + couch(0, .3, hexc('3f6fb5')) + character(M(T(-1.5, 1.95, .6), Ry(.15)), SANTA, dict(SIT, mouth='grin', eyes='happy', larm=(.4, .1), rarm=(.4, .1)), t) + character(M(T(1.6, 1.95, .6), Ry(-.15)), DAD0, dict(SIT, mouth='flat', eyes=L, larm=(.4, .1), rarm=(.4, .1), hyaw=-.5), t)
        return dict(items=items, cam=fc(2.8, .8, sg, 40, 37, 7.0, .1), env=cosy(t), ov=bn + [tag('SANTA', 300, size=84)], cap_y=1600)
    items = ground(hexc('dfe6f0')) + stars(90, 180, t=t) + snow(t, (0, 0, 0), 14, 18) + house(0, -3, 9.5, 7.2, 'a85a48') + character(M(T(0, 7.1, -3.0)), MSAN, dict(mouth='flat', eyes='wide', larm=(.6, .6), rarm=(.6, .6), lleg=.1), t)
    return dict(items=items, cam=cam((0, 7.5, 19), (0, 8.2, -3.0), 40), env=nt(), ov=bn + [tag('ME', 300, size=84)], cap_y=1600)
def s_loop(t, d, G):
    sg = t / d
    items = sofa_writer(t, 'santa', SANTA)
    return dict(items=items, cam=fc(2.2, .8, sg, 40, 36, 7.0, .12), env=cosy(t), ov=[tag("SANTA'S LETTER", 280, size=80)] if sg > .4 else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] Dear Santa, I'm a size large. [flat] And I'd like a nap. Until March.", fn=s_dad, music=1.0, pad=.2, sfx=P((.02, 'pop', .5), (.55, 'snap', .4))),
    dict(say="[n] Nan's letter. Dear Santa, I'm a size sixteen. [up] And I'd like a motorbike.", fn=s_nan, music=1.0, pad=.25, sfx=P((.02, 'pop', .5), (.55, 'whoosh', .7), (.6, 'boom', .6))),
    dict(say="[n] The dog's letter. I'm a size dog. [flat] I'd like the turkey. All of it.", fn=s_dog, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.56, 'boom', .6))),
    dict(say="[drama] You choose mine. [n] A, size small, just a PS5. B, size Santa, your job. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, Santa sends a PS5. Size small. [flat] It's this big.", fn=s_A, music=1.0, pad=.45, sfx=P((.02, 'whoosh', .4), (.55, 'ding', .6), (.7, 'sad_trombone', .4))),
    dict(say="[n] If you picked B, Santa says yes. [up] He's on our sofa. [flat] I'm on the roof.", fn=s_B, music=1.1, pad=.35, sfx=P((.02, 'whoosh', .4), (.38, 'cheer', .5), (.6, 'pop', .5), (.8, 'whoosh', .6))),
    dict(say="[n] Now Santa's on our sofa, writing his own letter. [flat] It says,", fn=s_loop, music=1.0, pad=.0, sfx=P((.02, 'riser', .3),)),
]
