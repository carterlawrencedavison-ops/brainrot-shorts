"""Short 106 — 'In this town, if two people say the same thing at the same time, they both go silent.' (Jinx.) The only way out is someone saying your name. Mum and Dad both said 'what's for tea' (best weekend ever); forty thousand people shouted goal (quiet drive home); the school choir lasted one note. Wilf (10) has never been jinxed: nobody else says what he says ('I like your elbows'). Christmas Eve the lights go on and the whole town shouts Merry Christmas at once. Wilf said 'nice bulbs'. He says every name in town, all night. One left: Mum. 'Mum!' Nothing. He doesn't know his mum's name. Dad calls her love, Nan calls her that woman. In the loft, an old school book: 'Debbie, age ten, wants to be an astronaut.' Debbie; she smiles: nobody's called me that in years. 'Love you.' 'Love you.' Same time. Worth it. What's your mum's real name? ~65s story."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v21 import GRANDAD, GARY
from v64 import tag, st, folk, day_env, bub
from v85 import nightenv
from v88 import kitchen, kenv, POST
from v90 import cosy
from v94 import lounge_
from v95 import hall
from v104 import MAYOR

OUTFILE = 'Short 106 - Jinx Town.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 96; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 1060; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'Forty thousand': '40,000'}
HIGHLIGHT = ['silent', 'name', 'same', 'weekend', 'goal', 'quiet', 'one', 'wilf', 'never', 'jinxed', 'merry', 'christmas', 'once', 'bulbs', 'mum', 'nothing', 'love', 'woman', 'debbie', 'astronaut', 'worth', 'real', 'night', 'thousand', '40000']

WILF = dict(skin=SKIN, shirt=hexc('ff7a1f'), sleeve=hexc('ff7a1f'), stripe=WHITE, pants=hexc('2f4f8f'), hair=(hexc('b5541c'), 'curly'), scale=.82, seed=1061)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt']); HALE0 = dict(HALE, glasses=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
def tp(hd):
    """strip of tape across the mouth"""
    return [box(M(hd, T(0, .33, .69), Rz(a), S(1.12, .25, .06)), c, .12, .02) for a, c in ((.42, hexc('e8e8ee')), (-.42, WHITE))]
def jx(s, on=True):
    if not on: return s
    e = s.get('head_extra'); return dict(s, head_extra=(lambda hd: e(hd) + tp(hd)) if e else tp)
JP = dict(mouth='flat', eyes='wide')
def street(t, n=20, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 20) if n else [])
def night(**k): return env(nightenv(), sun_col=(.7, .66, .82), amb_sky=(.56, .54, .68), **k)
def flyt(x, y, z, k): return [box(M(T(x + 2.2 * k, y + 2.4 * k - 3 * k * k, z + k), Rz(5 * k + a), S(1.1, .25, .06)), WHITE, .1, .02) for a in (.4, -.4)] if 0 < k < 1 else []
def bigtree(x, z, t, on=True): return tree_pine(x, z, 2.2, lights=on, t=t, snow=True)

def s_hook(t, d, G):
    sg = t / d; b = sg > .62; A, B = folk(1), folk(5)
    sh = .05 * math.sin(t * 40) if .62 < sg < .75 else 0
    items = street(t) + tree_pine(-7, -7, 1.1, lights=True, t=t, snow=True)
    for x, s, yw in ((-1.75, A, .3), (1.75, B, -.3)): items += character(M(T(x + sh, 0, .8), Ry(yw)), jx(s, b), dict(JP, larm=(.5, .6) if x < 0 else (.1, .02), rarm=(.5, .6) if x > 0 else (.1, .02)) if b else dict(mouth='open', talk=1 if .2 < sg else 0, eyes='happy', rarm=(2.1, .05) if x < 0 else (.1, .05), larm=(2.1, .05) if x > 0 else (.1, .05)), t)
    c = frame_cam([(-2.5, 0, .8), (2.5, 0, .8)], (0, .07, 1), fov=lerp(41, 37, ease(sg)), margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('IN THIS TOWN', 150)] + ([bub(c, (-1.5, 5.6, .8), 'NICE HAT', 'say', 70), bub(c, (1.6, 5.6, .8), 'NICE HAT', 'say', 70)] if .22 < sg <= .62 else [st('JINX!', t, d * .62, size=170, y=360)] if b else []), cap_y=1580, shake=.06 if .62 < sg < .75 else 0)
def s_name(t, d, G):
    sg = t / d; b = sg > .62; k = (sg - .62) / .25
    items = street(t) + character(M(T(1.3, 0, .8), Ry(-.3)), jx(GARY, not b), dict(JP, larm=(.1, .02), rarm=(.5, .6), hpitch=-.05) if not b else dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.7, .5), jump=.3 * abs(math.sin(t * 8))), t)
    items += character(M(T(-1.6, 0, 1.0), Ry(.4)), folk(4), dict(mouth='open' if b else 'flat', talk=1 if b else 0, eyes='open', rarm=(1.5, 0) if b else (.1, .05), larm=(.1, .05), hyaw=.1), t) + (flyt(1.3, 4.2, 1.7, k) if b else [])
    c = frame_cam([(-2.6, 0, .8), (2.6, 0, .8)], (0, .07, 1), fov=39, margin=1.04, height=8.2)
    return dict(items=items, cam=c, env=day_env(), ov=[bub(c, (-1.5, 5.5, 1), 'GARY!', 'say', 110)] if b else [tag('WAY OUT: 1', 250, size=70)], cap_y=1580)
def crisps(h): return [box(M(h, T(0, -.2, .3), S(.9, 1.2, .5)), hexc('d42a2a'), .05, .08), box(M(h, T(0, -.2, .56), S(.5, .5, .03)), hexc('ffd23a'), .1, 0)]
def s_tea(t, d, G):
    sg = t / d; b = sg > .56
    items = kitchen(t)
    for x, s in ((-1.9, MUM0), (1.9, DAD0)): items += character(M(T(x, 0, -.9 if b else .3), Ry(-.28 * x / 1.9)), jx(s, b), dict(JP, brows='angry' if x < 0 else None, larm=(1.4, -.4), rarm=(1.4, -.4)) if b else dict(mouth='open', talk=1 if sg > .25 else 0, eyes='open', larm=(1.2, .3), rarm=(.1, .05)), t)
    if b: items += character(M(T(0, 0, 2.2)), dict(WILF, headphones=hexc('20242c')), dict(mouth='grin', eyes='happy', larm=(1.1, -.3), rarm=(1.6 + .25 * math.sin(t * 10), -.35), lprop=crisps, hroll=.1 * math.sin(t * 8)), t)
    c = frame_cam([(-3.0, 0, 0), (3.0, 0, 0)], (0, .09, 1), fov=39, margin=1.04, height=8.4)
    return dict(items=items, cam=c, env=kenv(), ov=[bub(c, (-1.8, 5.7, .3), "WHAT'S|FOR TEA?", 'say', 64), bub(c, (1.8, 5.7, .3), "WHAT'S|FOR TEA?", 'say', 64)] if .25 < sg <= .56 else [st('PEACE AT LAST', t, d * .62, bg=(46, 139, 58), size=96, y=290)] if sg > .62 else [], cap_y=1600)
def s_goal(t, d, G):
    sg = t / d; b = sg > .6
    items = ground(hexc('5a6070')); r = random.Random(8)
    for row in range(5):
        y, z = row * 1.9, -row * 2.2
        items.append(box(M(T(0, y - .95, z - .2), S(40, 1.9, 2.3)), hexc('8a92a4'), 0, .03))
        for i in range(-3, 4):
            x = i * 2.5 + (row % 2) * 1.25; s = folk(r.randrange(40), shirt=hexc('d42a2a'), sleeve=hexc('d42a2a')) ; s['head_extra'] = lambda hd: [box(M(hd, T(0, -.02, 0), S(1.3, .36, 1.3)), WHITE, 0, .08)]
            items += character(M(T(x, y, z), Ry(-.04 * x)), jx(s, b), dict(JP if not (i + row) % 3 else dict(mouth='flat', eyes='look', look=(math.sin(t * 3 + i), 0)), **DOWN) if b else dict(mouth='open', eyes='happy', larm=(2.9, .12) if i % 2 else (.2, .1), rarm=(2.9, .12) if not i % 2 else (.2, .1), jump=.6 * abs(math.sin(t * 9 + i * 1.3 + row))), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .16, 1), fov=42, margin=1.06, height=10.6)
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 5, -4), shadow_size=34), ov=[st('GOAL!!!', t, d * .34, bg=(46, 139, 58), size=170, y=300)] if .34 < sg <= .6 else [tag('40,000 PEOPLE', 250, size=70)] if sg < .34 else [], cap_y=1580, shake=.12 if not b else 0)
def s_choir(t, d, G):
    sg = t / d; b = sg > .66
    items = hall(t)
    for i, x in enumerate((-3.4, -1.15, 1.15, 3.4)): items += character(M(T(x, 1.9, -1.2)), jx(folk(i + 8, shirt=WHITE, sleeve=WHITE, scale=.8), b), dict(JP, **DOWN) if b else dict(mouth='open' if sg > .3 else 'smile', eyes='closed' if sg > .3 else 'open', larm=(1.2, -.35), rarm=(1.2, -.35)), t)
    for i, x in enumerate((-2.2, 0, 2.2)): items += [box(M(T(x, 2.5, -3.2), S(2.2, 1.7, 1.2)), hexc('6b4430'))] + character(M(T(x, 3.6, -3.2)), jx(folk(i + 13, shirt=WHITE, sleeve=WHITE, scale=.8), b), dict(JP, **DOWN) if b else dict(mouth='open' if sg > .3 else 'smile', eyes='closed' if sg > .3 else 'open', larm=(1.2, -.35), rarm=(1.2, -.35)), t)
    c = frame_cam([(-3.4, 1.4, 0), (3.4, 1.4, 0)], (0, .05, 1), fov=40, margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=env(kenv(), shadow_center=(0, 4, -1), shadow_size=26), ov=[(ui.label_tag('♪ LAAAA', bg=(255, 220, 60), size=110), 540, 300, 1.0, pop(t, d * .36))] if .36 < sg <= .66 else [st('CONCERT OVER', t, d * .7, size=104, y=300)] if sg > .7 else [], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .56
    items = street(t)
    if not b:
        items += character(M(T(0, 0, 1.4)), WILF, dict(mouth='smile', eyes='open', rarm=(2.4 + .3 * math.sin(t * 9), .3), larm=(.1, .05)), t); c = frame_cam([(-1.9, 0, 1.4), (1.9, 0, 1.4)], (0, .07, 1), fov=lerp(39, 36, ease(sg)), margin=1.06, height=6.8)
    else:
        items += character(M(T(-1.6, 0, 1.2), Ry(.4)), WILF, dict(mouth='open', talk=1, eyes='happy', rarm=(1.6, 0), larm=(.1, .05)), t) + character(M(T(1.6, 0, .6), Ry(-.35)), POST, dict(mouth='flat', eyes='wide', larm=(1.5, -.4), rarm=(.1, .05), hpitch=.12), t)
        c = frame_cam([(-2.6, 0, .9), (2.6, 0, .9)], (0, .07, 1), fov=38, margin=1.04, height=8)
    return dict(items=items, cam=c, env=day_env(), ov=[tag('WILF, 10', 250, size=76)] if not b else [bub(c, (-1.5, 4.8, 1.2), 'I LIKE|YOUR ELBOWS', 'say', 84)], cap_y=1580)
def s_eve(t, d, G):
    sg = t / d; b = sg > .56
    items = street(t, 40, True) + bigtree(0, -8, t, sg > .3)
    if not b:
        items += character(M(T(-1.6, 0, 1.0), Ry(.25)), MAYOR, dict(mouth='grin', eyes='happy', rarm=(1.5 if sg < .3 else .9, 0), larm=(.1, .05)), t)
        items += [box(M(T(.5, 1.2, 1.4), S(1.3, 2.4, 1.0)), hexc('d42a2a'), 0, .08), cyl(M(T(.5, 2.6, 1.4), Rz(-.5 if sg < .3 else .5), T(0, .5, 0), S(.22, 1.2, .22)), hexc('c8d0dc')), ball(M(T(.5, 2.6, 1.4), Rz(-.5 if sg < .3 else .5), T(0, 1.2, 0), S(.5)), hexc('ffd23a'), .3)]
        c = frame_cam([(-3.0, 0, 0), (3.0, 0, 0)], (0, .08, 1), fov=42, margin=1.1, height=12)
        ov = [tag('CHRISTMAS EVE', 230, size=66)]
    else:
        for i, (x, z, s) in enumerate(((-2.6, 1, MUM0), (0, 1.3, DAD0), (2.6, 1, NAN0), (-3.7, -1.8, folk(3)), (-1.3, -1.8, GARY), (1.3, -1.8, HALE0), (3.7, -1.8, folk(6)))): items += character(M(T(x, .9 if z < 0 else 0, z), Ry(-.08 * x)), s, dict(mouth='open', eyes='happy', larm=(2.9, .1) if x < 0 else (.2, .1), rarm=(2.9, .1) if x >= 0 else (.2, .1), jump=.4 * abs(math.sin(t * 8 + i))), t)
        c = frame_cam([(-3.3, 0, 0), (3.3, 0, 0)], (0, .08, 1), fov=41, margin=1.04, height=10); ov = [st('MERRY CHRISTMAS!', t, d * .6, bg=(46, 139, 58), size=96, y=290)]
    return dict(items=items, cam=c, env=night(), ov=ov, cap_y=1600, shake=.08 if b else 0)
def s_silent(t, d, G):
    sg = t / d; b = sg > .46
    items = street(t, 40, True) + bigtree(0, -9, t)
    for i, (x, z, s) in enumerate(((-2.7, .4, MUM0), (2.7, .4, NAN0), (-1.3, -1.9, GARY), (1.3, -1.9, DAD0), (-3.9, -2.1, folk(3)), (3.9, -2.1, HALE0), (0, -3.8, MAYOR), (-2.6, -3.9, folk(6)), (2.6, -3.9, folk(9)))): items += character(M(T(x, 0 if z > 0 else .9 if z > -3 else 1.9, z), Ry(-.08 * x)), jx(s), dict(JP, larm=(.3, .4), rarm=(.3, .4), hyaw=.5 * math.sin(t * 3 + i) if not b else -.2 * x), t)
    items += character(M(T(0, 0, 1.9)), WILF, dict(DOWN, mouth='flat' if not b else 'smile', talk=1 if .5 < sg < .85 else 0, eyes='open', look=(0, 0)), t)
    c = frame_cam([(-3.4, 0, 0), (3.4, 0, 0)], (0, .08, 1), fov=lerp(41, 38, ease(sg)), margin=1.04, height=10)
    return dict(items=items, cam=c, env=night(), ov=[bub(c, (0, 4.7, 1.9), 'NICE BULBS', 'say', 88)] if b else [], cap_y=1600)
WHO = [('GARY!', GARY), ('BRENDA!', folk(5, hair=(hexc('cccccc'), 'bun'))), ('PRIYA!', folk(2, hair=(hexc('111111'), 'long'))), ('BIG STEVE!', folk(7, scale=1.3, hair=(hexc('3a2415'), 'flat')))]
def s_names(t, d, G):
    sg = t / d; q = (sg - .38) / .155; n = -1 if sg < .38 else min(3, int(q)); k = q - n if n >= 0 else 0
    items = street(t, 40, True)
    if n < 0:
        for i, x in enumerate((-4, -1.8, 1.8, 4)): items += character(M(T(x, 0, -2.6), Ry(-.08 * x)), jx(folk(i + 20)), dict(JP, **DOWN), t)
        items += character(M(T(0, 0, 1.4)), WILF, dict(DOWN, mouth='flat', eyes='open', look=(math.sin(t * 5), 0), rarm=(1.5, -.4), rprop=lambda h: [box(M(h, T(0, -.1, .5), Rx(.4), S(1.1, 1.5, .08)), WHITE, .15, 0)]), t)
        c = frame_cam([(-2.6, 0, 1), (2.6, 0, 1)], (0, .08, 1), fov=39, margin=1.04, height=8)
        return dict(items=items, cam=c, env=night(), ov=[tag('NAMES LEFT: 400', 250, size=70)], cap_y=1580)
    s = WHO[n][1]; off = k > .35
    items += character(M(T(1.5, 0, .4), Ry(-.25)), jx(s, not off), dict(mouth='grin' if off else 'flat', eyes='happy' if off else 'wide', larm=(.1, .05), rarm=(2.6, .4) if off else (.2, .2)), t) + character(M(T(-1.7, 0, 1.0), Ry(.45)), WILF, dict(mouth='open', talk=1, eyes='open' if n < 3 else 'tired', rarm=(1.6, 0), larm=(.1, .05)), t) + flyt(1.5, 4.2, 1.4, (k - .35) / .6)
    c = frame_cam([(-2.6, 0, .7), (2.8, 0, .7)], (0, .07, 1), fov=39, margin=1.04, height=8.6)
    return dict(items=items, cam=c, env=night(), ov=[bub(c, (-1.6, 4.8, 1), WHO[n][0], 'say', 84), tag(('9PM', '1AM', '3AM', '5AM')[n], 200, dark=True, size=70)], cap_y=1600)
def s_mum(t, d, G):
    sg = t / d; b = sg > .52; e = sg > .78
    items = street(t, 40, True) + bigtree(-5, -10, t) + character(M(T(1.4, 0, .4), Ry(-.35)), jx(MUM0), dict(JP, eyes='open', brows='sad' if e else None, larm=(.1, .02), rarm=(.2, .1) if not e else (.5, .6)), t)
    items += character(M(T(-1.5, 0, 1.0), Ry(.4)), WILF, dict(mouth='open' if b and not e else 'smile' if not e else 'shock', talk=1 if b and not e else 0, eyes='happy' if not e else 'wide', rarm=(1.6, .1) if b else (.1, .05), larm=(.1, .05)), t)
    c = frame_cam([(-2.5, 0, .7), (2.5, 0, .7)], (0, .07, 1), fov=lerp(40, 37, sg), margin=1.04, height=8)
    return dict(items=items, cam=c, env=night(), ov=[bub(c, (-1.4, 4.8, 1), 'MUM!', 'say', 120)] if b and not e else [tag('NAMES LEFT: 1', 250, size=70)], cap_y=1580)
def s_real(t, d, G):
    sg = t / d; b = sg > .42
    items = street(t, 40, True) + character(M(T(0, 0, 1.4)), WILF, dict(DOWN, mouth='flat' if not b else 'shock', eyes='open' if not b else 'wide', brows='up' if b else None, look=(0, 0)), t)
    c = frame_cam([(-1.5, 0, 1.4), (1.5, 0, 1.4)], (0, .06, 1), fov=lerp(38, 29, ease(sg)), margin=1.05, height=7)
    return dict(items=items, cam=c, env=night(), ov=[(ui.label_tag('MUM = ???', bg=(20, 20, 30), fg=(255, 220, 60), size=110), 540, 280, 1.0, pop(t, d * .6))] if sg > .6 else [], cap_y=1560)
def s_ask(t, d, G):
    sg = t / d; b = sg > .46; q = sg > .72; s = DAD0 if not b else NAN0
    items = (lounge_(t) if b else kitchen(t)) + character(M(T(1.4, 0, .2), Ry(-.3)), s, dict(mouth='open' if (sg > .28 if not b else q) else 'flat', talk=1 if (sg > .28 if not b else q) else 0, eyes=('happy' if not b else 'tired') , brows='angry' if b else None, larm=(1.4, -.4) if b else (.1, .02), rarm=(1.4, -.4) if b else (.4, .4)), t)
    items += character(M(T(-1.6, 0, 1.0), Ry(.4)), WILF, dict(DOWN, mouth='flat', eyes='open' if not b else 'wide', look=(1, 1)), t)
    c = frame_cam([(-2.5, 0, .6), (2.6, 0, .6)], (0, .08, 1), fov=39, margin=1.04, height=8.2)
    return dict(items=items, cam=c, env=cosy(t) if b else kenv(), ov=[bub(c, (1.4, 5.8, .2), 'THAT WOMAN' if b else 'LOVE', 'say', 84 if b else 120)] if (sg > .28 if not b else q) else [], cap_y=1580)
@functools.lru_cache(maxsize=2)
def page():
    im = ui.rounded(820, 900, 22, (250, 244, 222, 255), (200, 60, 70, 255), 12); d = ImageDraw.Draw(im)
    for i in range(7): d.line((50, 150 + i * 105, 770, 150 + i * 105), fill=(170, 195, 225), width=4)
    d.text((410, 90), 'MY NAME IS', font=ui.font(50), fill=(90, 90, 110), anchor='mm'); d.text((410, 200), 'DEBBIE', font=ui.font(150), fill=(47, 95, 200), anchor='mm'); d.text((410, 330), 'I AM 10', font=ui.font(70), fill=(90, 90, 110), anchor='mm')
    d.text((410, 425), 'WHEN I GROW UP:', font=ui.font(56), fill=(220, 60, 60), anchor='mm')
    L = dict(outline=(60, 60, 80), width=8)   # kid's crayon astronaut
    d.rounded_rectangle((330, 610, 490, 770), 30, fill=(235, 238, 245), **L); d.ellipse((315, 480, 505, 660), fill=(235, 238, 245), **L); d.ellipse((345, 520, 475, 635), fill=(250, 214, 170), **L)
    d.ellipse((380, 560, 394, 578), fill=(40, 30, 30)); d.ellipse((426, 560, 440, 578), fill=(40, 30, 30)); d.arc((382, 575, 438, 615), 10, 170, fill=(200, 50, 50), width=7)
    for a in ((250, 600, 335, 660), (485, 660, 570, 600), (365, 770, 350, 850), (455, 770, 470, 850)): d.line(a, fill=(60, 60, 80), width=20)
    for x, y, r in ((140, 560, 22), (680, 520, 26), (200, 760, 18), (650, 760, 22)): d.polygon([(x + r * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5) * 1.6, y - r * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5) * 1.6) for i in range(10)], fill=(245, 190, 40))
    return ui.drop_shadow(im)
def loft(t):
    o = ground(hexc('7a5636')) + [box(M(T(0, 8, -8), S(40, 24, .4)), hexc('5a3d28'), 0, 0)] + [box(M(T(s * 5.2, 7.0, -3), Rz(s * .75), S(.6, 14, .6)), hexc('8a5f3c'), 0, .05) for s in (-1, 1)] + [box(M(T(0, 9.6, -3.4), S(9, .5, .5)), hexc('8a5f3c'))]
    for x, y, z, s in ((-3.6, 1.1, -3.6, 2.2), (-3.4, 3.1, -3.7, 1.8), (3.7, 1.2, -3.4, 2.4), (3.5, 3.2, -3.6, 1.6), (-1.1, .9, -5.4, 1.8)): o += [box(M(T(x, y, z), Ry(x * .06), S(s, s * .9, s)), hexc('c89a5a'), 0, .04), box(M(T(x, y, z), Ry(x * .06), S(s * .22, s * .92, s * 1.01)), hexc('e8d0a0'), 0, 0)]
    return o + [ball(M(T(0, 8.8, -2), S(.6)), (1, .9, .6), 1)]
def s_loft(t, d, G):
    sg = t / d; b = sg > .38
    items = loft(t) + character(M(T(0, 0, .6)), WILF, dict(mouth='flat' if sg < .6 else 'smile', eyes='look' if not b else 'open', look=(0, -1), hpitch=.22, larm=(1.35, -.15), rarm=(1.35, -.15), rprop=lambda h: [box(M(h, T(-.95, .1, .45), Rx(-.6), S(1.7, 1.3, .12)), hexc('d42a2a'), .05, .02), box(M(h, T(-.95, .18, .5), Rx(-.6), S(1.5, 1.15, .12)), WHITE, .2, 0)]), t)
    c = frame_cam([(-2.0, 0, .6), (2.0, 0, .6)], (0, .08, 1), fov=lerp(40, 36, sg), margin=1.06, height=8)
    return dict(items=items, cam=c, env=env(INDOOR, sun_col=(.6, .5, .38), amb_sky=(.46, .4, .36), lights=[((0, 8, 2), (1.2, .9, .5), 18)], shadow_center=(0, 2, 0), shadow_size=20), ov=[(page(), 540, 620, 1.0, pop(t, d * .38))] if b else [tag('THE LOFT', 250, size=70)], cap_y=1500)
def s_say(t, d, G):
    sg = t / d; b = sg > .5; k = (sg - .55) / .35
    items = street(t, 50, True) + bigtree(-5, -10, t) + character(M(T(1.3, 0, .5), Ry(-.4)), jx(MUM0, sg < .55), dict(mouth='flat' if sg < .75 else 'smile', eyes='wide', tear=sg > .75, larm=(.1, .05), rarm=(.1, .05)), t)
    items += character(M(T(-1.3, 0, 1.1), Ry(.45)), WILF, dict(DOWN, mouth='open' if sg > .3 else 'flat', talk=1 if .35 < sg < .8 else 0, eyes='open', look=(1, 1)), t) + flyt(1.3, 4.2, 1.5, k)
    c = frame_cam([(-2.2, 0, .8), (2.2, 0, .8)], (0, .07, 1), fov=lerp(39, 35, ease(sg)), margin=1.04, height=7.8)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 6), (1.0, .75, .42), 16)]), ov=[bub(c, (-1.2, 4.8, 1.1), 'DEBBIE?', 'say', 100)] if sg > .34 else [], cap_y=1580)
def s_smile(t, d, G):
    sg = t / d
    items = street(t, 50, True) + bigtree(-5, -10, t) + character(M(T(0, 0, 1.2), Ry(-.12)), MUM0, dict(mouth='smile', talk=1 if sg > .4 else 0, eyes='happy' if sg < .4 else 'open', tear=True, larm=(1.3, -.45), rarm=(1.3, -.45)), t)
    c = frame_cam([(-1.7, 0, 1.2), (1.7, 0, 1.2)], (0, .06, 1), fov=lerp(37, 32, ease(sg)), margin=1.05, height=8)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 6), (1.1, .8, .45), 16)]), ov=[], cap_y=1580)
def s_love(t, d, G):
    sg = t / d; b = sg > .72
    items = street(t, 50, True) + bigtree(0, -10, t)
    for x, s, yw, sp in ((-1.15, WILF, .4, 0), (1.15, MUM0, -.4, 1)): items += character(M(T(x, 0, 1 - .3 * sp), Ry(yw)), jx(s, b), dict(JP, larm=(.4, .5) if x < 0 else (.1, .02), rarm=(.4, .5) if x > 0 else (.1, .02)) if b else dict(mouth='open' if sg > .1 else 'smile', talk=1, eyes='happy', larm=(1.2, .2) if x < 0 else (.1, .02), rarm=(1.2, .2) if x > 0 else (.1, .02)), t)
    c = frame_cam([(-2.2, 0, .8), (2.2, 0, .8)], (0, .07, 1), fov=lerp(39, 36, sg), margin=1.04, height=8.2)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 6), (1.0, .75, .42), 16)]), ov=[bub(c, (-1.3, 4.8, 1), 'LOVE YOU', 'say', 74)] * (.12 < sg < .72) + [bub(c, (1.4, 5.9, .7), 'LOVE YOU', 'say', 74)] * (.12 < sg < .72) + [st('JINX!', t, d * .72, size=170, y=330)] * b, cap_y=1580, shake=.06 if .72 < sg < .82 else 0)
def s_end(t, d, G):
    sg = t / d; b = sg > .34
    items = street(t, 50, True) + bigtree(0, -10, t)
    items += character(M(T(-.85, 0, 1.3), Ry(.12)), jx(WILF), dict(mouth='flat', eyes='happy', larm=(2.3, .5), rarm=(.3, .1), ), t) + character(M(T(.95, 0, .7), Ry(-.12)), jx(MUM0), dict(mouth='flat', eyes='happy', larm=(.1, .02), rarm=(2.3, .5)), t)
    c = frame_cam([(-2.1, 0, 1), (2.1, 0, 1)], (0, .07, 1), fov=lerp(38, 35, sg), margin=1.04, height=8.2)
    return dict(items=items, cam=c, env=env(night(), lights=[((0, 7, 6), (1.0, .75, .42), 16)]), ov=[tag("WHAT'S YOUR MUM'S REAL NAME?", 270, dark=True, size=46)] if b else [], cap_y=1580)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[drama] In this town, if two people say the same thing at the same time, [flat] they both go silent.", fn=s_hook, music=.8, sfx=P((.22, 'pop', .5), (.62, 'boom', .6))),
    dict(say="[n] The only way out, is someone saying your name.", fn=s_name, music=1.0, pad=.25, sfx=P((.62, 'ding', .6), (.66, 'whoosh', .3))),
    dict(say="[n] Mum and Dad both said, what's for tea? [flat] Best weekend ever.", fn=s_tea, music=1.0, pad=.2, sfx=P((.25, 'pop', .5), (.56, 'boom', .5), (.66, 'ding', .4))),
    dict(say="[n] Forty thousand people shouted, goal! [flat] Quiet drive home.", fn=s_goal, music=.9, pad=.25, sfx=P((.1, 'cheer', .6), (.6, 'power_down', .5))),
    dict(say="[n] And our school choir, lasted one note.", fn=s_choir, music=.9, pad=.5, sfx=P((.36, 'ding', .5), (.66, 'scratch', .5))),
    dict(say="[n] Me? I'm Wilf. I've never been jinxed. [flat] Nobody else says what I say.", fn=s_me, music=.8, pad=.35, sfx=P((.05, 'pop', .4), (.57, 'pop', .5))),
    dict(say="[drama] Then, on Christmas Eve, the tree lights go on. [up] And the whole town shouts, Merry Christmas!", fn=s_eve, music=1.0, sfx=P((.3, 'ding', .6), (.6, 'cheer', .7))),
    dict(say="[flat] All at once. [n] I said, nice bulbs.", fn=s_silent, music=0, pad=.6, sfx=P((.02, 'boom', .7), (.5, 'pop', .4))),
    dict(say="[n] So I have to say every name in town. [fast] Gary! Brenda! Priya! Big Steve! [flat] It takes all night.", fn=s_names, music=1.1, sfx=P((.42, 'pop', .5), (.57, 'pop', .5), (.73, 'pop', .5), (.88, 'boom', .5))),
    dict(say="[n] Then there's just one left. My mum. [up] Mum! [flat] Nothing.", fn=s_mum, music=.6, pad=.4, sfx=P((.52, 'pop', .5), (.8, 'buzz', .4))),
    dict(say="[drama] And that's when I realise. [flat] I don't know my mum's name.", fn=s_real, music=.2, pad=.5, sfx=P((.1, 'riser', .4), (.6, 'boom', .7))),
    dict(say="[n] I ask Dad. He calls her, love. [n] I ask Nan. [flat] She calls her, that woman.", fn=s_ask, music=.8, pad=.35, sfx=P((.28, 'pop', .4), (.72, 'thud', .5))),
    dict(say="[n] So I look in the loft. An old school book. [sad] Debbie. Age ten. Wants to be an astronaut.", fn=s_loft, music=.5, pad=.3, sfx=P((.04, 'door', .4), (.38, 'whoosh', .4))),
    dict(say="[n] So I go back, and I say it. [sad] Debbie?", fn=s_say, music=.4, pad=1.0, sfx=P((.56, 'ding', .7),)),
    dict(say="[n] And she smiles. Nobody's called me that in years.", fn=s_smile, music=.6, pad=.2),
    dict(say="[n] So I say, love you. And she says, love you. [flat] Same time.", fn=s_love, music=.7, pad=.5, sfx=P((.12, 'pop', .4), (.72, 'boom', .7))),
    dict(say="[flat] Worth it. [q] What's your mum's real name?", fn=s_end, music=.9, pad=.3, sfx=P((.05, 'ding', .5),)),
]
