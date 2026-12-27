"""Short 178 — 'In this town, if you don't finish something, it follows you around. Until you finish it.' Dad never finished the shed (it follows him to work with no roof, it rains on him); Nan never finished her jigsaw (one piece missing, it sits next to her at bingo); Mr Hale started a sentence in 2009 ('and the answer is...'), it's still behind him. Cal (10) finishes everything, so nothing ever follows him. Ever. After Christmas nobody's finished anything: half a turkey follows Mum, the Christmas film follows the whole family (nobody saw the end). By New Year's Eve the high street is blocked and the mayor is being chased by a bypass. 'Everybody finish everything. Now.' Mum eats turkey for a week, Dad finishes the shed (wonky), but nobody can finish the film: Grandad recorded the snooker over the ending. So Cal makes one up, and everyone's in it; the telly says THE END and walks off happy. Grandad gives him a 5,000-piece jigsaw of the sea: he'll never finish it, so now it follows him everywhere. A bit every Sunday: him, Grandad and the jigsaw. 'What's following you around? Be honest.' ~68s story."""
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
from v126 import street as street126
from v151 import screen
from v163 import turkey
from v144 import sofa
from v129 import face
from v145 import fc

OUTFILE = 'Short 178 - Unfinished Things Follow You.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1780; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'two thousand and nine.': '2009.', 'Five thousand': '5,000'}
HIGHLIGHT = ['follows', 'finish', 'shed.', 'rains', 'jigsaw.', 'bingo.', 'sentence', 'cal.', 'everything.', 'ever.', 'turkey', 'film', 'end.', 'blocked.', 'bypass.',
             'now.', 'wonky.', 'snooker', 'ending.', 'happy.', 'sea.', 'everywhere.', 'sunday.', 'honest.']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
CAL = dict(skin=SKIN, shirt=hexc('e06a1a'), sleeve=hexc('e06a1a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('d9a441'), 'spiky'), scale=.8, seed=1781)
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=20)
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def street(t, n=10): return street126(t, n=n)

# ---------- followers (things with little legs) ----------
def legs(m, t, h=.9, sp=.5, walk=1.0):
    a = math.sin(t * 9) * .5 * walk
    return [box(M(m, T(q * sp, h, 0), Rx(q * a), T(0, -h / 2, 0), S(.22, h, .22)), hexc('2a2a30'), 0, .03) for q in (-1, 1)] + [box(M(m, T(q * sp, .06, .12), S(.36, .14, .48)), hexc('222222'), 0, .03) for q in (-1, 1)]
def bob(t): return .12 * abs(math.sin(t * 9))
def shed_f(x, z, t, yaw=0.0, walk=1.0, roof=False, wonky=0.0):
    m = M(T(x, bob(t) * walk, z), Ry(yaw)); w = hexc('9a6a3a'); o = legs(m, t, 1.0, 1.1, walk); b = M(m, T(0, 1.0, 0), Rz(wonky))
    o += [box(M(b, T(0, 1.4, -1.2), S(3.0, 2.8, .2)), w, 0, .03)]
    o += [box(M(b, T(q * 1.45, 1.4, 0), S(.2, 2.8, 2.6)), w, 0, .03) for q in (-1, 1)] + [box(M(b, T(.7, 1.4, 1.2), S(1.6, 2.8, .2)), w, 0, .03), box(M(b, T(-.9, 2.5, 1.2), S(1.2, .6, .2)), w, 0, .03)]
    if roof: o += [box(M(b, T(0, 3.0, 0), Rz(.1 + wonky), S(3.6, .25, 3.2)), hexc('5a3a2a'), 0, .03)]
    return o
def rain(x, z, t, h=5.4):
    r = random.Random(3); o = []
    for i in range(26):
        px = x + r.uniform(-1.4, 1.4); pz = z + r.uniform(-1.2, 1.2); py = h - ((t * 9 + r.random() * h) % h)
        o.append(box(M(T(px, py, pz), S(.05, .4, .05)), hexc('9ad0ff'), .4, 0))
    return o + [ball(M(T(x, h + .3, z), S(1.8, .7, 1.4)), hexc('8a8e98'), .05)]
def jig_f(x, z, t, yaw=0.0, walk=1.0, sea=False, s=1.0):
    m = M(T(x, bob(t) * walk, z), Ry(yaw), S(s)); o = legs(m, t, .9, .6, walk); b = M(m, T(0, 2.2, 0), Rx(-.15))
    o += [box(M(b, S(2.8, 2.0, .15)), hexc('5aa0e8') if sea else hexc('e8d8a0'), 0, .03)]
    r = random.Random(7)
    for i in range(5):
        for j in range(4):
            if not sea and (i, j) == (3, 1): o.append(box(M(b, T(-1.12 + i * .56, -.75 + j * .5, .09), S(.5, .44, .05)), hexc('2a2a2a'))); continue
            c = (hexc('3a7ad0') if (i + j) % 2 else hexc('4a8ae0')) if sea else hexc(r.choice(['d84a3a', '3a9a5a', 'e8c040', '4a7ad0', 'f0f0f0']))
            o.append(box(M(b, T(-1.12 + i * .56, -.75 + j * .5, .09), S(.5, .44, .05)), c, .05, .02))
    o += face(M(b, T(0, 1.4, 0)), .5, 'grin' if sea else 'flat', t)
    return o
@functools.lru_cache(maxsize=8)
def sign_img(txt):
    f = ui.font(64); d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10))); w = int(d0.textlength(txt, font=f) + 80)
    im = Image.new('RGBA', (w, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, 129), 50, fill=(255, 255, 255, 245), outline=(20, 20, 20, 255), width=5)
    d.text((w / 2, 65), txt, font=f, fill=(20, 20, 20), anchor='mm'); return im
def board_f(x, z, t, walk=1.0):
    m = M(T(x, bob(t) * walk, z)); return legs(m, t, 1.2, .7, walk) + [box(M(m, T(0, 2.6, 0), S(3.6, 1.8, .2)), hexc('2a4a3a'), .05, .04), box(M(m, T(0, 2.6, .11), S(3.3, 1.5, .02)), hexc('3a6a4a'), .1, 0)]
def turkey_f(x, z, t, walk=1.0, k=.5):
    m = M(T(x, bob(t) * walk, z)); o = legs(m, t, .8, .5, walk) + [box(M(m, T(0, .95, 0), S(2.4, .15, 1.8)), WHITE, .1, .05)]
    tk = [(it[0], M(m, T(0, 1.0, 0), S(1, 1, 1), it[1])) + tuple(it[2:]) for it in turkey(0, 0, 0, 1.0)]
    return o + (tk if k > .3 else []) + ([box(M(m, T(.4, 1.4, 0), S(.8, .9, 1.3)), hexc('f4f0e8'), 0, .05)] if k > .3 else [])
def tv_f(x, z, t, walk=1.0, mode='cartoon', end=False):
    m = M(T(x, bob(t) * walk, z)); o = legs(m, t, 1.0, .8, walk) + [(it[0], M(m, T(0, 0, 0), it[1])) + tuple(it[2:]) for it in screen(0, 2.6, 0, 3.0, 1.9, mode, t)]
    return o
def road_f(x, z, t, walk=1.0, n=4):
    o = []
    for i in range(n):
        m = M(T(x - i * 3.2, bob(t + i * .3) * walk, z - .3 * i)); o += legs(m, t + i * .3, .9, 1.0, walk)
        o += [box(M(m, T(0, 1.0, 0), S(3.2, .3, 3.0)), hexc('4a4a50'), 0, .02), box(M(m, T(0, 1.17, 0), S(1.2, .03, .25)), WHITE, .3, 0)]
    return o
def jbox(m, sea=True): return [box(M(m, S(1.6, 1.1, .3)), hexc('2a6ad0'), .05, .05), box(M(m, T(0, .1, .16), S(1.3, .6, .02)), hexc('7ac0ff'), .2, 0)]
def jbox_hand(h): return jbox(M(h, T(0, -.4, .6)))

# ---------- shots ----------
def walker(x, z, style, t, yaw=0.0, walk=1.0, **p): return character(M(T(x, 0, z), Ry(yaw)), style, P_(walk=walk, **p), t)
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t) + walker(-1.2, 1.6, DAD0, t, .2, mouth='flat', eyes='tired') + shed_f(2.2, -1.2, t, -.2)
    ov = [st("DON'T FINISH IT?", t, .05, size=100, y=300, bg=RED)] + ([st('IT FOLLOWS YOU', t, d * .5, size=100, y=440, bg=GOLD)] if b else [])
    return dict(items=items, cam=fc(3.6, .8, sg, 40, 36, 6.6, .1), env=denv(), ov=ov, cap_y=1620)
def s_dad(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 0) + walker(-1.3, 1.4, DAD0, t, .2, mouth='sad' if b else 'flat', eyes='tired', larm=(1.1, .1), rprop=lambda h: [box(M(h, T(0, -.5, .5), S(.9, .7, .35)), hexc('3a2a1d'), 0, .05)]) + shed_f(2.0, -.6, t, -.2)
    if b: items += rain(-1.3, 1.4, t)
    return dict(items=items, cam=fc(2.6, .4, sg, 40, 36, 7.2, .1), env=denv(), ov=[tag('THE SHED. NO ROOF.', 300, size=86)] + ([st('IT RAINS ON HIM', t, d * .45, size=96, y=450, bg=BLUE)] if b else []), cap_y=1620)
def s_nan(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t, fire=False) + character(M(T(-1.6, 0, 1.4), Ry(.3)), NAN0, P_(mouth='flat', eyes='open', larm=(1.0, .2), rprop=lambda h: [box(M(h, T(0, -.3, .5), S(.8, 1.0, .05)), hexc('f4f0e8'), .1, 0)]), t) + jig_f(1.8, 1.0, t, -.3, walk=0)
    return dict(items=items, cam=fc(3.0, 1.2, sg, 40, 36, 6.0, .1), env=lenv(), ov=[tag("NAN'S JIGSAW", 300, size=96)] + ([st('ONE PIECE MISSING', t, d * .45, size=86, y=450, bg=RED)] if b else []), cap_y=1620)
def s_hale(t, d, G):
    sg = t / d; b = sg > .4
    items = street(t, 0) + walker(-1.0, 1.4, HALE, t, .15, mouth='flat', eyes='open') + board_f(2.0, -.6, t)
    c = fc(3.0, .6, sg, 40, 36, 6.6, .1)
    ov = [tag('MR HALE, 2009', 300, size=90)] + ([(sign_img('AND THE ANSWER IS...'), 540, 470, 1.0, .9 * pop(t, d * .4))] if b else [])
    return dict(items=items, cam=c, env=denv(), ov=ov, cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .6
    items = street(t, 6) + walker(0, 1.8, CAL, t, 0, mouth='flat' if not b else 'sad', eyes='open')
    items += walker(-5.0, -1.0, folk(2), t, .2) + jig_f(-3.0, -2.6, t, .2) + walker(4.6, -1.4, folk(4), t, -.2) + shed_f(6.6, -3.6, t, -.2)
    return dict(items=items, cam=fc(2.0, 1.8, sg, 40, 36, 4.6, .1), env=denv(), ov=[tag('CAL, 10', 300, size=100)] + ([st('NOTHING FOLLOWS ME', t, d * .6, size=80, y=450, bg=GREY)] if b else []), cap_y=1620, vig=.2 + .2 * sg)
def s_xmas(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t) + walker(-2.6, 1.6, MUM0, t, .3, mouth='flat', eyes='tired') + turkey_f(-.7, 2.6, t)
    if b: items += walker(1.2, 1.6, DAD0, t, -.3, mouth='flat', eyes='tired') + tv_f(3.6, 1.0, t)
    ov = [tag('HALF A TURKEY', 300, size=96)] + ([st('AND THE FILM', t, d * .45, size=100, y=450, bg=PURP)] if b else [])
    return dict(items=items, cam=fc(3.6, .8, sg, 40, 36, 6.6, .1), env=lenv(), ov=ov, cap_y=1620)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 0) + walker(2.4, 1.4, MAYOR, t, -.9, mouth='shock', eyes='wide', larm=(2.2, .4), rarm=(2.2, .4)) + road_f(-1.6, .6, t)
    for i, x in enumerate((-6, -3, 6)): items += walker(x, -3.6, folk(i + 5), t, .4) + (shed_f, jig_f, shed_f)[i](x + 1.4, -6.0, t)
    return dict(items=items, cam=fc(4.4, .2, sg, 42, 38, 6.6, .12), env=denv(), ov=[st('HIGH STREET: BLOCKED', t, .05, size=86, y=300, bg=RED)] + ([tag('CHASED BY A BYPASS', 450, size=78)] if b else []), cap_y=1620)
def s_order(t, d, G):
    sg = t / d
    items = street(t, 4) + character(M(T(0, 0, 1.6)), MAYOR, P_(mouth='open', talk=1, eyes='wide', rarm=(2.2, .2), larm=(1.6, .5)), t)
    return dict(items=items, cam=fc(1.6, 1.6, sg, 40, 34, 5.2, .1), env=denv(), ov=[st('FINISH EVERYTHING', t, .05, size=96, y=300, bg=GOLD), st('NOW.', t, d * .5, size=140, y=450, bg=RED)] if sg > .5 else [st('FINISH EVERYTHING', t, .05, size=96, y=300, bg=GOLD)], cap_y=1620, shake=.06 if sg > .5 else 0)
def s_finish(t, d, G):
    sg = t / d; b = sg > .5
    if not b:
        items = lounge(t) + character(M(T(-.6, 0, 1.6), Ry(.2)), MUM0, P_(mouth='open', eyes='tired', rarm=(1.6, -.1), rprop=lambda h: [cyl(M(h, T(0, -.2, .5), S(.06, .9, .06)), hexc('c0c0c8'))]), t) + turkey_f(1.8, 1.0, t, walk=0, k=1 - sg * 2)
        return dict(items=items, cam=fc(2.8, 1.4, sg, 40, 36, 5.6, .1), env=lenv(), ov=[st('A WEEK OF TURKEY', t, .05, size=90, y=300, bg=GOLD)], cap_y=1620)
    items = street(t, 0) + character(M(T(-2.0, 0, 1.2), Ry(.4)), DAD0, P_(mouth='grin', eyes='happy', larm=(2.2, .4), rarm=(2.2, .4)), t) + shed_f(1.6, -.4, t, -.2, walk=0, roof=True, wonky=.18)
    return dict(items=items, cam=fc(3.4, .6, sg, 40, 36, 7.0, .1), env=denv(), ov=[st('SHED: FINISHED', t, d * .5, size=96, y=300, bg=GREEN), tag("IT'S WONKY", 450, size=90)], cap_y=1620)
def s_film(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t, fire=False) + screen(0, 3.4, -1.6, 4.6, 2.8, 'snooker' if b else 'cartoon', t) + [box(M(T(0, 1.0, -1.6), S(3.6, 2.0, 1.2)), hexc('5a3a22'), 0, .05)]
    for i, (x, sty) in enumerate(((-3.2, MUM0), (3.2, DAD0))): items += character(M(T(x, 0, 1.8), Ry(-x * .1)), sty, P_(mouth='shock' if b else 'flat', eyes='wide' if b else 'open'), t)
    if b: items += character(M(T(1.4, 0, 3.0), Ry(-.3)), GRAN, P_(mouth='grin', eyes='happy', rarm=(1.6, .2)), t)
    ov = [tag("THE FILM'S ENDING", 300, size=86)] + ([st('SNOOKER', t, d * .45, size=120, y=450, bg=GREEN)] if b else [])
    return dict(items=items, cam=fc(3.6, 1.6, sg, 40, 36, 6.4, .1), env=lenv(), ov=ov, cap_y=1620)
def s_act(t, d, G):
    sg = t / d; w = math.sin(t * 5)
    items = lounge(t, fire=False) + sofa(0, -1.8) + tv_f(4.2, -.8, t, walk=0)
    for i, (x, sty) in enumerate(((-1.6, MUM0), (0, GRAN), (1.6, DAD0))): items += character(M(T(x, 0, -1.6)), sty, P_(**SIT, mouth='grin', eyes='happy'), t)
    items += character(M(T(0, 0, 2.2), Ry(.2 * w)), CAL, P_(mouth='open', talk=1, eyes='happy', larm=(1.8 + .5 * w, .5), rarm=(1.8 - .5 * w, .5), jump=.2 * abs(w)), t)
    return dict(items=items, cam=fc(3.2, .6, sg, 40, 36, 6.0, .1), env=lenv(), ov=[st('I MAKE UP AN ENDING', t, .05, size=86, y=300, bg=GOLD)] + ([tag("EVERYONE'S IN IT", 450, size=86)] if sg > .5 else []), cap_y=1620)
def s_end_tv(t, d, G):
    sg = t / d; x = 1.2 + 6 * max(0, sg - .4)
    items = lounge(t, fire=False) + tv_f(x, .2, t, walk=1.0 if sg > .4 else 0) + character(M(T(-2.0, 0, 1.6), Ry(.4)), CAL, P_(mouth='grin', eyes='happy', larm=(2.2, .5), rarm=(2.2, .5)), t)
    return dict(items=items, cam=fc(3.0, 1.0, sg, 40, 36, 6.0, .1), env=lenv(), ov=[st('THE END', t, .05, size=140, y=300, bg=RED)] + ([tag('IT WALKS OFF HAPPY', 450, size=80)] if sg > .4 else []), cap_y=1620)
def s_gift(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t) + character(M(T(-1.6, 0, 1.4), Ry(.4)), GRAN, P_(mouth='smile', eyes='happy', rarm=(1.4, .3), rprop=jbox_hand if not b else None), t)
    items += character(M(T(1.6, 0, 1.6), Ry(-.4)), CAL, P_(mouth='shock' if b else 'flat', eyes='wide', larm=(1.4, .3), lprop=jbox_hand if b else None), t)
    return dict(items=items, cam=fc(3.0, 1.5, sg, 40, 36, 5.8, .1), env=lenv(), ov=[tag('5,000 PIECES', 300, size=96)] + ([st('ALL SEA', t, d * .45, size=130, y=450, bg=BLUE)] if b else []), cap_y=1620)
def s_follow(t, d, G):
    sg = t / d; b = sg > .45
    items = street(t, 8) + walker(-.8, 1.6, CAL, t, .2, mouth='grin' if b else 'flat', eyes='happy' if b else 'open') + jig_f(1.6, -.2, t, -.2, sea=True, s=.8)
    return dict(items=items, cam=fc(2.6, .8, sg, 40, 36, 5.2, .1), env=denv(), ov=[st("I'LL NEVER FINISH IT", t, .05, size=86, y=300, bg=GREY)] + ([st('IT FOLLOWS ME', t, d * .45, size=100, y=450, bg=GOLD)] if b else []), cap_y=1620)
def s_sunday(t, d, G):
    sg = t / d
    items = lounge(t) + [box(M(T(0, 1.1, 1.0), S(4.4, .2, 3.0)), hexc('7a5232'), 0, .05)] + [box(M(T(0, .55, 1.0), S(.3, 1.0, .3)), hexc('5a3a22'))]
    items += [box(M(T(-1.2 + i * .5, 1.24, .4 + j * .45), S(.46, .06, .4)), hexc('3a7ad0') if (i + j) % 2 else hexc('4a8ae0'), .1) for i in range(5) for j in range(3)]
    items += character(M(T(-2.6, 0, 1.0), Ry(1.2)), GRAN, P_(mouth='smile', eyes='happy', rarm=(1.0, .1)), t) + character(M(T(2.6, 0, 1.0), Ry(-1.2)), CAL, P_(mouth='smile', eyes='happy', larm=(1.0, .1)), t) + jig_f(0, -1.6, t, 0, walk=0, sea=True, s=.8)
    return dict(items=items, cam=fc(3.4, .6, sg, 40, 36, 5.8, .1), env=lenv(), ov=[tag('EVERY SUNDAY', 300, size=100)], cap_y=1620)
def s_end(t, d, G):
    sg = t / d; items = street(t, 8) + walker(0, 1.8, CAL, t, 0, mouth='smile', eyes='open', walk=0) + jig_f(2.2, -.4, t, -.2, walk=0, sea=True, s=.8)
    return dict(items=items, cam=fc(2.4, 1.2, sg, 40, 36, 5.2, .1), env=denv(), ov=[st("WHAT'S FOLLOWING YOU?", t, .05, size=86, y=300, bg=PURP), st('BE HONEST', t, .4 * d, size=110, y=450, bg=RED)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you don't finish something, it follows you around. [drama] Until you finish it.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .45))),
    dict(say="[n] Dad never finished the shed. [flat] It follows him to work. It rains on him.", fn=s_dad, music=1.0, pad=.1, sfx=P((.45, 'thud', .4),)),
    dict(say="[n] Nan never finished her jigsaw. [flat] One piece missing. It sits next to her at bingo.", fn=s_nan, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Mr Hale started a sentence in two thousand and nine. [flat] It's still behind him. It says, and the answer is...", fn=s_hale, music=1.0, pad=.1, sfx=P((.4, 'pop', .4),)),
    dict(say="[n] Me? I'm Cal. I'm ten. [flat] I finish everything. So nothing ever follows me. [sad] Ever.", fn=s_me, music=.6, pad=.2, sfx=P()),
    dict(say="[n] But after Christmas, nobody's finished anything. Half a turkey follows Mum. [flat] The Christmas film follows all of us. Nobody saw the end.", fn=s_xmas, music=1.0, pad=.1, sfx=P((.45, 'pop', .4),)),
    dict(say="[n] By New Year's Eve, the high street is blocked. [drama] The mayor's being chased by a bypass.", fn=s_mayor, music=1.1, pad=.1, sfx=P((.05, 'buzz', .4), (.45, 'whoosh', .4))),
    dict(say="[n] The mayor says, everybody finish everything. [punch] Now.", fn=s_order, music=.8, pad=.1, sfx=P((.5, 'boom', .5),)),
    dict(say="[n] Mum eats turkey for a week. [flat] Dad finishes the shed. It's wonky.", fn=s_finish, music=1.0, pad=.1, sfx=P((.5, 'ding', .4),)),
    dict(say="[n] But nobody can finish the film. [drama] Grandad recorded the snooker over the ending.", fn=s_film, music=.6, pad=.15, sfx=P((.45, 'scratch', .5),)),
    dict(say="[n] So I finish it. I make up an ending. [up] And everyone's in it.", fn=s_act, music=1.1, pad=.1, sfx=P((.1, 'pop', .3), (.5, 'cheer', .4))),
    dict(say="[n] The telly says, the end. [up] And it walks off. Happy.", fn=s_end_tv, music=1.0, pad=.1, sfx=P((.05, 'ding', .5), (.45, 'whoosh', .3))),
    dict(say="[n] Then Grandad gives me a jigsaw. Five thousand pieces. [flat] All sea.", fn=s_gift, music=1.0, pad=.15, sfx=P((.45, 'pop', .4),)),
    dict(say="[flat] I'll never finish it. [up] So now it follows me everywhere.", fn=s_follow, music=1.1, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] We do a bit every Sunday. Me, Grandad, and the jigsaw.", fn=s_sunday, music=.9, pad=.2, sfx=P()),
    dict(say="[q] What's following you around? [n] Be honest.", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
