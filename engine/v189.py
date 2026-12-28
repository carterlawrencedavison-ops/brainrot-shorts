"""Short 189 — 'In this town, when you get angry, you whistle. Like a kettle.' (steam out of both ears, a proper kettle whistle). Traffic jams sound like a train station; Dad built a wardrobe on Boxing Day and whistled for six hours; the football referee wears earmuffs (both teams whistle at him). Bex (10) has never been angry, not once, not even when her brother sat on her birthday cake. Then it's the town's New Year tea party in the village hall and the tea urn breaks: Nan has run the tea for fifty years and never missed a cup; four hundred people, no hot water. So Bex makes everyone angry, on purpose: tells Dad his team lost (whistle), tells Mr Hale he spelt it wrong (whistle), tells Grandad his sprouts are crunchy (full steam). Four hundred cups of tea, four hundred very angry people; then they drink it and all calm down. Then Nan says: we've run out of milk. And for the first time in her life, Bex whistles, the loudest in town history. Now she's the town kettle: every morning they just tell her there's no milk. 'What would make you whistle?' ~70s story."""
import math, random
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, kitchen, lounge, lounge_env
from v17 import HALE
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, folk
from v132 import street as street132
from v110 import pitch
from v95 import hall, henv
from v145 import fc
from v169 import crowd

OUTFILE = 'Short 189 - Angry Kettle Town.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 88; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1890; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'Fifty years.': '50 years.', 'Four hundred': '400', 'four hundred': '400', 'six hours.': '6 hours.'}
HIGHLIGHT = ['angry', 'whistle', 'whistle.', 'kettle.', 'train', 'wardrobe', 'hours.', 'earmuffs.', 'bex.', 'never', 'cake.', 'urn', 'breaks.', 'nan',
             'water.', 'purpose.', 'lost.', 'wrong.', 'crunchy.', 'steam.', 'tea', 'calm', 'milk.', 'first', 'kettle', 'comments.']

DAD0 = dict(DAD, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt']); GD0 = dict(GRANDAD, sleeve=GRANDAD['shirt'])
BEX = dict(skin=SKIN3, shirt=hexc('e83a7a'), sleeve=hexc('e83a7a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('1a1010'), 'bun'), scale=.8, seed=1891)
BRO = dict(skin=SKIN3, shirt=hexc('2f8ad0'), sleeve=hexc('2f8ad0'), pants=hexc('3a3f4a'), hair=(hexc('1a1010'), 'spiky'), scale=.7, seed=1892)
REF = folk(4, shirt=hexc('111111'), sleeve=hexc('111111'), stripe=hexc('ffd23a'), pants=hexc('111111'))
RED = (212, 42, 42); BLUE = (40, 120, 220); GOLD = (230, 180, 40); GREEN = (40, 150, 80); PURP = (150, 70, 200); GREY = (110, 110, 120); STEAM = (230, 120, 40)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
ANGRY = dict(mouth='open', eyes='open', brows='angry')
def denv(): return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30)
def kenv(): return env(INDOOR, sun_col=(.68, .64, .58), amb_sky=(.66, .62, .56), amb_gnd=(.36, .3, .26), lights=[((0, 7, 8), (1.0, .9, .75), 18), ((-8, 6, -4), (.9, .75, .5), 14)], shadow_center=(0, 2, 0), shadow_size=20)

# ---------- steam / kettle bits ----------
def steam(x, y, z, t, k=1.0, s=1.0, n=5, seed=0):
    """puffs out of both ears of a head centred at (x, y, z); k = strength 0..1+"""
    if k <= 0: return []
    o = []
    for side in (-1, 1):
        for i in range(n):
            ph = (t * 1.6 + i / n + seed * .37) % 1.0
            r = (.18 + .5 * ph) * s * (.6 + .4 * k)
            px = x + side * (.7 * s + 1.6 * ph * s * k); py = y + 1.8 * ph * s * k + .1 * math.sin(t * 7 + i)
            o.append(ball(M(T(px, py, z), S(r)), (.97, .97, 1.0), .5))
    return o
def head_y(style, y0=0.0): return y0 + 4.1 * style.get('scale', 1.0)
def angry_at(x, y0, z, style, t, k=1.0, seed=0): return steam(x, head_y(style, y0), z, t, k, style.get('scale', 1.0), seed=seed)
def urn(x, y, z, broken=False, t=0.0):
    o = [cyl(M(T(x, y + 1.3, z), S(1.5, 2.6, 1.5)), hexc('c0c4cc'), .35), cyl(M(T(x, y + 2.7, z), S(1.2, .25, 1.2)), hexc('8a8e96'), .3),
         ball(M(T(x, y + 2.95, z), S(.3)), hexc('20242c'), .1), box(M(T(x, y + .6, z + .85), S(.25, .2, .5)), hexc('20242c'), .1)]
    if broken:
        o += [box(M(T(x + .1, y + 1.6, z + .76), Rz(.5), S(.08, 1.4, .04)), hexc('20242c'), 0, 0), box(M(T(x, y + .25, z + 1.6), S(2.2, .04, 1.6)), hexc('8ab8e0'), .3, 0)]
        o += [ball(M(T(x - .4 + .3 * i, y + 3.3 + ((t * 1.2 + i * .3) % 1) * 1.2, z), S(.15 + .1 * i)), hexc('606468'), 0) for i in range(3)]
    return o
def cup(x, y, z, full=True): return [cyl(M(T(x, y + .25, z), S(.45, .5, .45)), WHITE, .1)] + ([cyl(M(T(x, y + .5, z), S(.38, .02, .38)), hexc('b07a4a'), 0)] if full else [])
def cup_h(h): return [cyl(M(h, T(0, -.2, .55), S(.5, .55, .5)), WHITE, .1), cyl(M(h, T(0, .08, .55), S(.42, .02, .42)), hexc('b07a4a'), 0)]
def milk_h(h): return [box(M(h, T(0, -.2, .6), S(.55, 1.1, .55)), WHITE, .1, .1), box(M(h, T(0, .45, .6), S(.3, .25, .3)), hexc('2f8ad0'), .1, .04)]
def table(x, z, w=7.0):
    return [box(M(T(x, 2.6, z), S(w, .2, 2.0)), hexc('f0f0f0'), 0, .05), box(M(T(x, 2.0, z + 1.0), S(w, 1.2, .04)), hexc('e8e8f0'), 0, 0)] + [box(M(T(x + a, 1.25, z), S(.18, 2.5, .18)), hexc('6b4430')) for a in (-w / 2 + .3, w / 2 - .3)]
def vhall(t): return hall(t, 1.0) + [box(M(T(-7.5 + 2.5 * i, 9.5, -3.0), Rz(.15 * (-1) ** i), S(2.0, .25, .05)), (RED, GOLD, BLUE, GREEN, PURP, RED, GOLD)[i % 7], .4, 0) for i in range(7)]
def wardrobe(x, z, k):
    """flat-pack wardrobe, k = how built (0 pile, 1 leaning wreck)"""
    if k < .5:
        return [box(M(T(x + .2 * i, .1 + .16 * i, z + .1 * i), Ry(.2 * i), S(4.0, .14, 2.0)), hexc('d8b88a'), 0, .03) for i in range(6)]
    return [box(M(T(x, 3.0, z), Rz(.18), S(3.2, 6.0, 1.6)), hexc('d8b88a'), 0, .05), box(M(T(x + .4, 3.0, z + .82), Rz(.18), S(1.4, 5.4, .04)), hexc('c8a070'), 0, 0),
            box(M(T(x - 2.0, .4, z + 1.2), Rz(1.3), S(1.4, 2.4, .1)), hexc('c8a070'), 0, .02)] + [ball(M(T(x - 1 + .4 * i, .06, z + 2.2), S(.08)), hexc('8a8e96'), .3) for i in range(6)]
def cake_flat(x, y, z): return [cyl(M(T(x, y + .1, z), S(1.9, .2, 1.9)), hexc('f4a0c8'), .05), cyl(M(T(x, y + .05, z), S(2.4, .06, 2.4)), WHITE, .1)]

def rule_img():
    W, H = 760, 230; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 40, fill=(250, 250, 252, 245), outline=(212, 42, 42, 255), width=8)
    d.text((W // 2, 80), 'ANGRY  =  KETTLE', font=ui.font(64), fill=(212, 42, 42), anchor='mm')
    d.text((W // 2, 165), 'NO EXCEPTIONS', font=ui.font(46), fill=(30, 30, 40), anchor='mm')
    return im
_RI = None
def rule_ov(t, t0):
    global _RI
    if _RI is None: _RI = rule_img()
    return (_RI, 540, 330, 1.0, pop(t, t0))

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = street132(t, False, n=0) + character(M(T(0, 0, 3.0)), DAD0, P_(**(ANGRY if b else dict(mouth='flat')), larm=(.8, .4), rarm=(.8, .4)), t)
    items += angry_at(0, 0, 3.0, DAD0, t, 1.0 if b else .0)
    ov = [rule_ov(t, .05)] + ([st('WHISTLE!', t, d * .5, size=130, y=540, bg=RED)] if b else [])
    return dict(items=items, cam=fc(1.8, 3.0, sg, 40, 35, 5.4, .1), env=denv(), ov=ov, cap_y=1620, shake=.04 if b else 0, flash=.4 if sg < .05 else 0)
def s_traffic(t, d, G):
    sg = t / d
    items = street132(t, False, n=0)
    for i, (x, col) in enumerate(((-2.6, 'd42a2a'), (3.2, '2f5fa0'))):
        items += car(x, -1.0, hexc(col), rot=math.pi / 2, roof=True)
        items += character(M(T(x + .3, 0, 2.2), Ry(-.2)), folk(20 + i), P_(**ANGRY, larm=(1.4, .5)), t) + angry_at(x + .3, 0, 2.2, folk(20 + i), t, 1.0, seed=i)
    ov = [tag('TRAFFIC JAMS', 300, size=96)] + ([st('SOUND LIKE A TRAIN STATION', t, d * .4, size=62, y=450, bg=GREY)] if sg > .4 else [])
    return dict(items=items, cam=frame_cam([(-3.4, 0, 2.2), (4.4, 0, 2.2)], (0, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.15, height=6.0), env=denv(), ov=ov, cap_y=1620)
def s_wardrobe(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t, tree=True, fire=False) + wardrobe(2.4, -1.0, 1.0 if b else 0) + character(M(T(-1.6, 0, 1.6), Ry(.4)), DAD0, P_(**ANGRY, rarm=(1.6, .1), larm=(1.2, .6)), t)
    items += angry_at(-1.6, 0, 1.6, DAD0, t, .6 + .6 * b)
    ov = [tag('DAD vs WARDROBE', 300, size=90)] + ([st('WHISTLED FOR 6 HOURS', t, d * .45, size=78, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 5.6, .1), env=lounge_env(t), ov=ov, cap_y=1620)
def s_ref(t, d, G):
    sg = t / d; b = sg > .5
    def muffs(hd): return [cyl(M(hd, T(0, 1.15, 0), Rz(math.pi / 2), S(.08, 1.9, .08)), hexc('20242c')), ball(M(hd, T(-.95, .1, 0), S(.42)), hexc('ff7ab0'), .05), ball(M(hd, T(.95, .1, 0), S(.42)), hexc('ff7ab0'), .05)]
    items = pitch(t, 10) + character(M(T(0, 0, 3.0)), dict(REF, head_extra=muffs), P_(mouth='smile', eyes='happy'), t)
    for i, x in enumerate((-4.2, -2.4, 2.4, 4.2)):
        s = folk(30 + i, shirt=hexc('d42a2a' if i < 2 else '2f5fa0'), sleeve=hexc('d42a2a' if i < 2 else '2f5fa0'))
        items += character(M(T(x, 0, 1.0), Ry(-.15 * x)), s, P_(**ANGRY, larm=(1.8, .6), rarm=(1.8, .6)), t) + (angry_at(x, 0, 1.0, s, t, 1.0, seed=i) if b else [])
    ov = [tag('THE REFEREE', 300, size=96), st('WEARS EARMUFFS', t, d * .2, size=92, y=450, bg=PURP)] + ([tag('BOTH TEAMS WHISTLE AT HIM', 600, size=58)] if b else [])
    return dict(items=items, cam=frame_cam([(-4.6, 0, 1.0), (4.6, 0, 1.0)], (0, .1, 1), fov=lerp(40, 37, ease(sg)), margin=1.1, height=6.0), env=denv(), ov=ov, cap_y=1620)
def s_me(t, d, G):
    sg = t / d; b = sg > .55
    items = kitchen(t) + character(M(T(-1.0, 0, 2.4), Ry(.3)), BEX, P_(mouth='smile', eyes='open'), t)
    if b: items += cake_flat(1.4, 0, 2.6) + character(M(T(1.4, .1, 2.6), Ry(-.3)), BRO, P_(mouth='grin', eyes='happy', lleg=-1.5, rleg=-1.5, jump=-.55), t)
    ov = [tag('BEX, 10', 300, size=100), st('NEVER BEEN ANGRY', t, d * .2, size=86, y=450, bg=GREEN)] + ([tag('NOT EVEN THIS', 600, size=72)] if b else [])
    return dict(items=items, cam=fc(2.4, 2.4, sg, 40, 36, 4.2, .1), env=kenv(), ov=ov, cap_y=1620)
def s_urn(t, d, G):
    sg = t / d; b = sg > .5
    items = vhall(t) + table(0, 1.6) + urn(0, 2.7, 1.6, broken=b, t=t) + [p for i in range(6) for p in cup(-3.0 + 1.2 * i if i < 3 else 1.2 + .7 * i - .2, 2.7, 2.2, False)]
    ov = [tag('NEW YEAR TEA PARTY', 300, size=82)] + ([st('THE URN BREAKS', t, d * .5, size=104, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=cam((0, 4.6, 17), (0, 3.0, 1.6), lerp(42, 38, ease(sg))), env=henv(t), ov=ov, cap_y=1620, shake=.06 if b and sg < .62 else 0, flash=.4 if abs(sg - .5) < .03 else 0)
def s_nan(t, d, G):
    sg = t / d
    items = vhall(t) + table(0, -0.6) + urn(1.8, 2.7, -.6, True, t) + character(M(T(-.8, 0, 1.6), Ry(.2)), NAN0, P_(mouth='sad', eyes='open', brows='sad', rarm=(1.3, .1), rprop=cup_h), t)
    ov = [tag('NAN: TEA LADY', 300, size=90), st('50 YEARS. NEVER MISSED A CUP.', t, d * .3, size=60, y=450, bg=GOLD)]
    return dict(items=items, cam=fc(1.8, 1.6, sg, 38, 34, 4.4, .1), env=henv(t), ov=ov, cap_y=1620, vig=.25)
def s_queue(t, d, G):
    sg = t / d
    items = vhall(t) + crowd(t, mood='flat', eyes='open', arms=(1.2, .1), n=(6, 7, 8), z0=4.0)
    ov = [st('400 PEOPLE', t, .05, size=110, y=300, bg=BLUE)] + ([st('NO HOT WATER', t, d * .45, size=96, y=450, bg=RED)] if sg > .45 else [])
    return dict(items=items, cam=cam((0, 6.5, 21), (0, 3.0, 0), lerp(46, 42, ease(sg))), env=henv(t), ov=ov, cap_y=1620)
def s_idea(t, d, G):
    sg = t / d; b = sg > .5
    def bulb(hd): return [ball(M(hd, T(0, 1.7, 0), S(.45)), (1, .9, .3), 1.0), cyl(M(hd, T(0, 1.25, 0), S(.22, .25, .22)), hexc('8a8e96'), .3)] if b else []
    items = vhall(t) + character(M(T(0, 0, 2.6)), dict(BEX, head_extra=bulb), P_(mouth='grin' if b else 'flat', eyes='open', brows='angry' if b else None, rarm=(1.4, .3)), t)
    ov = [tag('I HAVE AN IDEA', 300, size=96)] + ([st('MAKE EVERYONE ANGRY', t, d * .5, size=80, y=450, bg=RED), tag('ON PURPOSE', 600, size=80)] if b else [])
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 33, 4.0, .1), env=henv(t), ov=ov, cap_y=1620)
def s_spree(t, d, G):
    sg = t / d; ph = min(2, int(sg * 3)); k = (sg * 3) % 1
    who, lbl, col = [(DAD0, 'YOUR TEAM LOST', BLUE), (HALE, "YOU SPELT IT WRONG", PURP), (GD0, 'YOUR SPROUTS ARE CRUNCHY', GREEN)][ph]
    on = k > .35; big = ph == 2
    items = vhall(t) + character(M(T(-1.5, 0, 2.6), Ry(.6)), BEX, P_(mouth='open', talk=.7, eyes='open', rarm=(1.3, .5)), t)
    items += character(M(T(1.6, 0, 2.2), Ry(-.5)), who, P_(**(ANGRY if on else dict(mouth='flat')), larm=(1.6, .6) if on else (.1, .05), rarm=(1.6, .6) if on else (.1, .05)), t)
    items += angry_at(1.6, 0, 2.2, who, t, (1.8 if big else 1.0) if on else 0, seed=ph)
    items += table(0, -1.2) + cup(-2, 2.7, -1.0) + cup(-1, 2.7, -1.0) + cup(0, 2.7, -1.0)
    ov = [st(lbl, t, ph * d / 3 + .05, size=66 if big else 78, y=300, bg=col)] + ([st('FULL STEAM' if big else 'WHISTLE', t, ph * d / 3 + d / 3 * .35, size=110, y=450, bg=RED)] if on else [])
    return dict(items=items, cam=fc(2.6, 2.4, k, 40, 36, 4.8, .1), env=henv(t), ov=ov, cap_y=1620, shake=.05 if on and big else 0)
def s_cups(t, d, G):
    sg = t / d; b = sg > .5
    items = vhall(t) + crowd(t, mood='open', eyes='open', arms=(1.2, .3), n=(6, 7, 8), z0=4.0)
    for r, (n, z) in enumerate(((6, 4.0), (7, 1.0), (8, -2.0))):
        for c in range(n):
            x = (c - (n - 1) / 2) * 2.5 + (r % 2) * .6
            items += steam(x, 4.1, z, t, 1.0, 1.0, n=3, seed=r * 10 + c) + cup(x + .5, 2.6, z + .7)
    ov = [st('400 CUPS OF TEA', t, .05, size=100, y=300, bg=GOLD)] + ([st('400 VERY ANGRY PEOPLE', t, d * .5, size=74, y=450, bg=RED)] if b else [])
    return dict(items=items, cam=cam((0, 6.5, 21), (0, 3.0, 0), lerp(44, 40, ease(sg))), env=henv(t), ov=ov, cap_y=1620)
def s_calm(t, d, G):
    sg = t / d
    items = vhall(t) + crowd(t, mood='smile', eyes='happy', arms=(1.2, .3), n=(6, 7, 8), z0=4.0)
    for r, (n, z) in enumerate(((6, 4.0), (7, 1.0), (8, -2.0))):
        for c in range(n): items += cup(((c - (n - 1) / 2) * 2.5 + (r % 2) * .6) + .5, 2.6, z + .7)
    ov = [tag('THEY DRINK THE TEA', 300, size=80)] + ([st('ALL CALM', t, d * .45, size=120, y=450, bg=GREEN)] if sg > .45 else [])
    return dict(items=items, cam=cam((0, 6.5, 21), (0, 3.0, 0), lerp(42, 40, ease(sg))), env=henv(t), ov=ov, cap_y=1620)
def s_milk(t, d, G):
    sg = t / d; b = sg > .45
    def emp(h): return [box(M(h, T(0, -.2, .6), Rz(.4 if b else 0), S(.55, 1.1, .55)), WHITE, .1, .1), box(M(h, T(0, .45, .6), S(.3, .25, .3)), hexc('2f8ad0'), .1, .04)]
    items = vhall(t) + character(M(T(0, 0, 2.6)), NAN0, P_(mouth='open', talk=.6 if not b else 0, eyes='open', rarm=(1.6, .2), rprop=emp), t)
    ov = [tag('NAN', 300, size=110)] + ([st("WE'VE RUN OUT OF MILK", t, d * .45, size=74, y=450, bg=GREY)] if b else [])
    return dict(items=items, cam=fc(1.4, 2.6, sg, 38, 32, 4.4, .1), env=henv(t), ov=ov, cap_y=1620, vig=.35)
def s_whistle(t, d, G):
    sg = t / d; t0 = d * .45; on = t >= t0; k = min(1.0, (t - t0) / .4) if on else 0
    items = vhall(t) + character(M(T(0, 0, 2.6)), BEX, P_(**(dict(ANGRY, eyes='wide') if on else dict(mouth='flat')), larm=(2.0, .7) if on else (.1, .05), rarm=(2.0, .7) if on else (.1, .05)), t)
    items += steam(0, head_y(BEX), 2.6, t, 2.6 * k, 1.3, n=7) if on else []
    ov = [tag('FIRST TIME EVER', 300, size=90)] + ([st('WHISTLE!!!', t, t0, size=150, y=460, bg=RED)] if on else [])
    return dict(items=items, cam=fc(2.2 if on else 1.4, 2.6, sg, 38, 42, 4.6 + 1.6 * k, .1), env=henv(t), ov=ov, cap_y=1620, shake=.1 * k * (1 - .5 * sg), flash=.6 if on and t - t0 < .12 else 0, vig=.2)
def s_kettle(t, d, G):
    sg = t / d; b = sg > .5
    items = kitchen(t) + character(M(T(-1.3, 0, 2.4), Ry(.4)), BEX, P_(**(ANGRY if b else dict(mouth='flat')), larm=(1.2, .4), rarm=(1.2, .4)), t) + (angry_at(-1.3, 0, 2.4, BEX, t, 1.4) if b else [])
    items += character(M(T(1.6, 0, 2.2), Ry(-.45)), dict(MUM, sleeve=MUM['shirt']), P_(mouth='open', talk=.5, eyes='open', rarm=(1.5, -.1), rprop=milk_h), t) + cup(.2, 2.5, 3.6)
    ov = [tag("I'M THE TOWN KETTLE", 300, size=80)] + ([st('"NO MILK, LOVE"', t, d * .5, size=96, y=450, bg=GREY)] if b else [])
    return dict(items=items, cam=fc(2.6, 2.4, sg, 40, 36, 4.6, .1), env=kenv(), ov=ov, cap_y=1620)
def s_end(t, d, G):
    sg = t / d
    items = kitchen(t) + character(M(T(0, 0, 2.6)), BEX, P_(mouth='smile', eyes='open', brows='angry'), t) + steam(0, head_y(BEX), 2.6, t, .4, .8, n=3)
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 36, 4.2, .1), env=kenv(), ov=[st('WHAT WOULD MAKE', t, .05, size=86, y=300, bg=PURP), st('YOU WHISTLE?', t, .3, size=110, y=450, bg=RED)], cap_y=1620)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, when you get angry, you whistle. [drama] Like a kettle.", fn=s_hook, music=.9, pad=.32, sfx=P((.02, 'boom', .45), (.5, 'riser', .4))),
    dict(say="[n] Traffic jams sound like a train station.", fn=s_traffic, music=1.0, pad=.32, sfx=P((.1, 'buzz', .35), (.4, 'riser', .3))),
    dict(say="[n] Dad built a wardrobe on Boxing Day. [flat] He whistled for six hours.", fn=s_wardrobe, music=1.0, pad=.32, sfx=P((.45, 'thud', .45), (.5, 'riser', .3))),
    dict(say="[n] The referee wears earmuffs. [flat] Both teams whistle at him.", fn=s_ref, music=1.0, pad=.32, sfx=P((.2, 'pop', .35), (.5, 'riser', .35))),
    dict(say="[n] Me? I'm Bex. I'm ten. [flat] I've never been angry. Not once. [flat] Not even when my brother sat on my birthday cake.", fn=s_me, music=.8, pad=.35, sfx=P((.2, 'ding', .35), (.55, 'scratch', .4))),
    dict(say="[n] But one day, it's the New Year tea party. [drama] And the tea urn breaks.", fn=s_urn, music=.7, pad=.35, sfx=P((.5, 'boom', .5), (.52, 'power_down', .3))),
    dict(say="[n] Nan runs the tea. [sad] Fifty years. She's never missed a cup.", fn=s_nan, music=.6, pad=.35, sfx=P()),
    dict(say="[n] Four hundred people. [flat] No hot water.", fn=s_queue, music=.8, pad=.35, sfx=P((.45, 'thud', .4),)),
    dict(say="[n] So I have an idea. [flat] I make everyone angry. On purpose.", fn=s_idea, music=1.0, pad=.35, sfx=P((.5, 'ding', .5),)),
    dict(say="[fast] I tell Dad his team lost. [fast] I tell Mr Hale he spelt it wrong. [fast] I tell Grandad his sprouts are crunchy. [drama] Full steam.", fn=s_spree, music=1.15, pad=.35, sfx=P((.13, 'riser', .4), (.46, 'riser', .4), (.8, 'riser', .5), (.9, 'boom', .45))),
    dict(say="[n] Four hundred cups of tea. [flat] Four hundred very angry people.", fn=s_cups, music=1.1, pad=.35, sfx=P((.05, 'ding', .4), (.5, 'riser', .4))),
    dict(say="[n] Then they drink it. [flat] And everyone calms down.", fn=s_calm, music=.8, pad=.35, sfx=P((.45, 'cheer', .3),)),
    dict(say="[n] Then Nan says, [sad] we've run out of milk.", fn=s_milk, music=.3, pad=.3, sfx=P((.45, 'thud', .45),)),
    dict(say="[n] And for the first time in my life, [drama] I whistle.", fn=s_whistle, music=1.2, pad=.45, sfx=P((.44, 'riser', .6), (.46, 'boom', .7))),
    dict(say="[n] Now I'm the town kettle. [flat] Every morning, they just tell me there's no milk.", fn=s_kettle, music=1.0, pad=.35, sfx=P((.5, 'riser', .4),)),
    dict(say="[q] What would make you whistle? [flat] Tell me in the comments.", fn=s_end, music=1.0, pad=.45, sfx=P((.1, 'ding', .4),)),
]
