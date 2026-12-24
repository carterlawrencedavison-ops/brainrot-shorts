"""Short 154 — 'In this town, if you get left out, you turn invisible.' The new kid at school is just a floating backpack; Grandad hasn't been asked a question at dinner since 2009, he's just a paper hat. Milo (10) is the only one who can see them: he plays football with the backpack and asks Grandad questions (he's got a lot of answers saved up). Christmas Eve the mayor throws the biggest party in town, invite only: half the town doesn't get an invite, poof. The mayor forgets his wife, then his mum, dances on his own, then forgets to invite himself: just a gold chain, dancing. The whole town's invisible except Milo, and Santa can't deliver to people he can't see. Milo knocks on every door with one piece of paper: 'You're invited. Everyone. To mine.' Four hundred people in the kitchen, everyone's back, even the mayor, even the backpack (a kid called Sam). Grandad's first question in years: 'Mince pie?' He said yes seventeen times. Santa found every house in one go. 'So who would you invite?' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st, day_env
from v8 import chair
from v26 import table
from v109 import MAYOR
from v121 import crown
from v126 import poof
from v132 import square, note
from v141 import dance
from v143 import bag
from v151 import arm
from v145 import fc, nt, street
from lib4 import SANTA

OUTFILE = 'Short 154 - Left Out Means Invisible.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 96; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1540; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'two thousand and nine.': '2009.', 'Four hundred': '400', 'Seventeen': '17', 'seventeen': '17', "ten o'clock": "10 o'clock"}
HIGHLIGHT = ['invisible.', 'invisible', 'backpack.', 'backpack', 'grandad', 'hat.', 'milo.', 'see', 'football', 'questions.', 'party', 'invite', 'invited.', 'poof.', 'gone.',
             'chain.', 'dancing.', 'santa', 'everyone.', 'mine.', 'sam.', 'yes.', 'times.', 'mince']

L = 'look'; DOWN = dict(larm=(.1, .05), rarm=(.1, .05)); GOLD = hexc('e8c030')
MILO = dict(skin=SKIN2, shirt=hexc('e8642a'), sleeve=hexc('e8642a'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('1a1a1a'), 'curly'), scale=.8, seed=1541)
SAM = dict(skin=SKIN, shirt=hexc('3a8ad0'), sleeve=hexc('3a8ad0'), pants=hexc('3a3f4a'), hair=(hexc('d9a441'), 'spiky'), scale=.78, seed=1542, head_extra=bag)
GRAN = dict(GRANDAD, glasses=None, head_extra=crown('e8d040'))
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
def chainx(hd): return [ball(M(hd, T(math.sin(a) * .75, -.35 - .55 * math.cos(a), .58), S(.13)), GOLD, .5) for a in [(i - 4) * .3 for i in range(9)]] + [cyl(M(hd, T(0, -.95, .62), Rx(1.57), S(.32, .08, .32)), GOLD, .6)]
MAY = dict(MAYOR, head_extra=chainx)
def blend(c, k=.62, to=(.72, .86, 1.0)): return tuple(a * (1 - k) + b * k for a, b in zip(c, to))
def ghost(sty):
    g = dict(sty)
    for key in ('skin', 'shirt', 'sleeve', 'pants', 'shoes', 'stripe', 'tie'):
        if g.get(key) is not None and isinstance(g[key], tuple): g[key] = blend(g[key])
    if g.get('hair'): g['hair'] = (blend(g['hair'][0]), g['hair'][1])
    return g
def floaty(root, sty, pose, t, bob=True):
    """only the head_extra items (hat/bag/chain) of an invisible character"""
    cap = {}; s = dict(sty, head_extra=lambda hd: (cap.__setitem__('h', hd), [])[1]); character(root, s, pose, t)
    hd = M(T(0, .12 * math.sin(t * 2.5) if bob else 0, 0), cap['h']); return sty['head_extra'](hd)
SHIRTS = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', '9b59d0', 'ef7fb0', '2bb5a5', 'f27d2b']
HATS = ['e64c4c', '4ca3e6', '57c25a', 'f0b429', 'ef7fb0']
def folk(i):
    r = random.Random(1570 + i); h = r.choice([('3a2a1d', 'flat'), ('111111', 'spiky'), ('d9a441', 'long'), ('5c3317', 'curly'), ('888888', 'bun')])
    return dict(skin=r.choice([SKIN, SKIN2, SKIN3, YELLOW]), shirt=hexc(r.choice(SHIRTS)), pants=hexc(r.choice(['2f3a4a', '3a3a3a', '5a4a3a', '1e3a6e'])), hair=(hexc(h[0]), h[1]), seed=1570 + i, scale=r.uniform(.9, 1.02), head_extra=crown(HATS[i % 5]))
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)
SITC = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
SEATS = dict(milo=(-2.0, 4.3, math.pi), nan=(2.0, 4.3, math.pi), mum=(-2.0, -4.3, 0.0), grandad=(2.0, -4.3, 0.0), dad=(5.4, 0.0, -math.pi / 2))
def dinner(t, cast, poses=None):
    o = lounge(t) + table(t, 1)
    for k, (x, z, yaw) in SEATS.items():
        o += chair(x, z, yaw); sty = cast.get(k)
        if sty is None: continue
        p = dict(SITC, mouth='smile'); p.update((poses or {}).get(k, {}))
        if sty == 'inv': o += floaty(M(T(x, 0, z), Ry(yaw)), GRAN, p, t)
        else: o += character(M(T(x, 0, z), Ry(yaw)), sty, p, t)
    return o
def ball_(x, z, t): return [ball(M(T(x, .6 + .5 * abs(math.sin(t * 5)), z), S(.6)), WHITE, .1)]
def rows(t, keep, mood='grin', arms=True, n=(5, 4), k_poof=None):
    o = []
    for r in range(len(n)):
        for c in range(n[r]):
            i = r * 10 + c; x = (c - (n[r] - 1) / 2) * 2.6 + (r % 2) * .6; z = 3.0 - r * 3.0; s = folk(i); root = M(T(x, 0, z), Ry(-.04 * x))
            p = dict(mouth=mood, eyes='happy' if mood == 'grin' else 'wide', larm=(1.4, 1.1) if arms else (.1, .05), rarm=(1.4, 1.1) if arms else (.1, .05), jump=.2 * abs(math.sin(t * 6 + c + r)) if arms else 0)
            if keep(i): o += character(root, s, p, t)
            else:
                o += floaty(root, s, p, t)
                if k_poof is not None: o += poof(x, 2.5, z, k_poof)
    return o

def s_hook(t, d, G):
    sg = t / d; b = sg > .45; items = street(t, False, 8)
    for x, s in ((-2.6, folk(1)), (2.6, folk(2))): items += character(M(T(x, 0, 2.2), Ry(-.25 * x / 2.6)), s, dict(DOWN, mouth='grin', eyes='happy', hyaw=-.5 * x / 2.6), t)
    sty = dict(MILO, head_extra=crown('4ca3e6'))
    items += floaty(M(T(0, 0, 3.0)), sty, DOWN, t) + poof(0, 2.0, 3.0, (sg - .45) / .4) if b else character(M(T(0, 0, 3.0)), sty, dict(DOWN, mouth='sad', eyes=L), t)
    return dict(items=items, cam=fc(3.0, 2.6, sg, 40, 36, 5.2, .1), env=day_env(), ov=[st('LEFT OUT?', t, .1, size=110, y=290, rot=-3)] + ([st('INVISIBLE', t, d * .45, size=110, y=440, bg=(40, 120, 220))] if b else []), cap_y=1600)
def s_sam(t, d, G):
    sg = t / d; items = street(t, False, 8)
    for x, s in ((-2.8, dict(folk(3), scale=.78, head_extra=None)), (2.8, dict(folk(4), scale=.78, head_extra=None))): items += character(M(T(x, 0, 2.0), Ry(-.3 * x / 2.8)), s, dict(DOWN, mouth='grin', eyes='happy'), t)
    items += floaty(M(T(0, 0, 2.6), Ry(math.pi)), SAM, DOWN, t)
    return dict(items=items, cam=fc(2.9, 2.4, sg, 38, 34, 4.0, .1), env=day_env(), ov=[tag('THE NEW KID', 300, size=100)] + ([st('JUST A BACKPACK', t, d * .45, size=84, y=450, bg=(60, 160, 90))] if sg > .45 else []), cap_y=1600)
def s_gran(t, d, G):
    sg = t / d; items = lounge(t) + arm(0, 1.2, '6a3a2a', 0) + floaty(M(T(0, 0, 1.4)), GRAN, dict(SITC, mouth='smile'), t)
    items += character(M(T(-3.0, 0, 2.6), Ry(1.2)), MUM0, dict(mouth='grin', eyes='happy', talk=1, larm=(.1, .05), rarm=(1.0, .5)), t)
    items += character(M(T(3.0, 0, 2.6), Ry(-1.2)), DAD0, dict(mouth='grin', eyes='happy', talk=1, larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(3.4, 2.2, sg, 40, 36, 5.0, .1), env=lenv(), ov=[tag('GRANDAD', 300, size=100)] + ([st('SINCE 2009', t, d * .35, size=96, y=450, bg=(40, 120, 220))] if sg > .35 else []) + ([st('JUST A PAPER HAT', t, d * .72, size=72, y=590, bg=(200, 150, 30))] if sg > .72 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = street(t, False, 8) + character(M(T(0, 0, 2.6)), MILO, dict(DOWN, mouth='smile', eyes='happy'), t)
    if sg > .45:
        items += character(M(T(-2.4, 0, 1.6), Ry(.35)), ghost(SAM), dict(DOWN, mouth='grin', eyes='happy'), t)
        items += character(M(T(2.6, 0, 1.4), Ry(-.35)), ghost(GRAN), dict(DOWN, mouth='smile', eyes='happy'), t)
    return dict(items=items, cam=fc(2.9, 2.2, sg, 40, 36, 4.8, .1), env=day_env(), ov=[tag('MILO, 10', 300, size=100)] + ([st('ONLY I CAN SEE THEM', t, d * .45, size=70, y=450, bg=(40, 120, 220))] if sg > .45 else []), cap_y=1600)
def s_foot(t, d, G):
    sg = t / d; bx = 1.8 * math.sin(t * 2.2)
    items = street(t, False, 8) + character(M(T(-2.2, 0, 2.4), Ry(.5)), MILO, dict(mouth='grin', eyes='happy', larm=(.6, .4), rarm=(.6, .4), walk=t * 3), t)
    items += character(M(T(2.4, 0, 2.0), Ry(-.5)), ghost(SAM), dict(mouth='grin', eyes='happy', larm=(.6, .4), rarm=(.6, .4), walk=t * 3), t) + ball_(bx * .8, 3.2, t)
    return dict(items=items, cam=fc(2.8, 2.4, sg, 40, 36, 4.6, .1), env=day_env(), ov=[tag('BREAK TIME', 300, size=100)], cap_y=1600)
def s_ask(t, d, G):
    sg = t / d; items = lounge(t) + arm(1.6, 1.2, '6a3a2a', -.35) + character(M(T(1.6, 0, 1.4), Ry(-.35)), ghost(GRAN), dict(SITC, mouth='grin', eyes='happy', talk=1 if sg > .4 else 0), t)
    items += character(M(T(-1.8, 0, 2.6), Ry(.6)), MILO, dict(mouth='open' if sg < .4 else 'grin', talk=1 if sg < .4 else 0, eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(2.6, 2.4, sg, 40, 36, 4.6, .1), env=lenv(), ov=[tag('I ASK GRANDAD QUESTIONS', 300, size=56)] + ([st('ANSWERS SAVED UP', t, d * .5, size=80, y=450, bg=(200, 150, 30))] if sg > .5 else []), cap_y=1600)
def s_party(t, d, G):
    sg = t / d; b = sg > .55; card = lambda h: [box(M(h, T(0, -.2, .55), Rx(-1.3), S(1.4, 1.0, .05)), GOLD, .4, 0)]
    items = square(t, True, False) + character(M(T(0, 0, 2.0)), MAY, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .35), rprop=card), t)
    return dict(items=items, cam=fc(1.8, 2.0, sg, 40, 36, 5.6, .1), env=nt(), ov=[st('CHRISTMAS EVE PARTY', t, .05, size=80, y=290, bg=(20, 20, 30))] + ([st('INVITE ONLY', t, d * .55, size=100, y=440, bg=(200, 150, 30))] if b else []), cap_y=1600)
def s_half(t, d, G):
    sg = t / d; k = (sg - .5) / .35
    items = square(t, True, False) + rows(t, (lambda i: True) if sg < .5 else (lambda i: (i * 7) % 2 == 0), k_poof=k)
    return dict(items=items, cam=cam((0, 8.0, 24), (0, 3.2, 0), 42), env=nt(), ov=[st('NO INVITE', t, .05, size=100, y=290, bg=(20, 20, 30))] + ([st('POOF', t, d * .5, size=130, y=440, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600, shake=.03 if .5 < sg < .6 else 0)
def s_alone(t, d, G):
    sg = t / d; b = sg > .55; items = square(t, True, False) + character(M(T(0, 0, 2.0)), MAY, dance(t, sp=7, mouth='grin' if b else 'smile'), t)
    if not b:
        for x, s in ((-2.8, dict(folk(30), head_extra=crown('ef7fb0'))), (2.8, dict(NAN0, head_extra=crown('4ca3e6')))):
            items += floaty(M(T(x, 0, 1.6)), s, DOWN, t) + poof(x, 2.5, 1.6, (sg - (.1 if x < 0 else .3)) / .3)
    return dict(items=items, cam=fc(2.8 if not b else 1.8, 2.0, sg, 40, 36, 5.4, .1), env=nt(), ov=[tag('HIS WIFE. HIS MUM.', 300, size=90, dark=True)] + ([st('DANCING ON HIS OWN', t, d * .55, size=74, y=450)] if b else []), cap_y=1600)
def s_chain(t, d, G):
    sg = t / d; p = dance(t, sp=7); root = M(T(0, 0, 2.0))
    items = square(t, True, False) + (character(root, MAY, p, t) if sg < .3 else floaty(root, MAY, p, t, False) + poof(0, 3.0, 2.0, (sg - .3) / .3, .5))
    return dict(items=items, cam=fc(1.6, 2.0, sg, 40, 34, 5.2, .1), env=nt(), ov=[tag('FORGOT HIMSELF', 300, size=96, dark=True)] + ([st('JUST A GOLD CHAIN', t, d * .45, size=80, y=450, bg=(200, 150, 30))] if sg > .45 else []), cap_y=1600)
def s_empty(t, d, G):
    sg = t / d; items = square(t, True, False) + rows(t, lambda i: False, arms=False) + character(M(T(0, 0, 5.5)), MILO, dict(DOWN, mouth='sad', eyes=L), t)
    return dict(items=items, cam=cam((0, 6.5, lerp(20, 17, ease(sg))), (0, 3.4, 2), 42), env=nt(), ov=[st('EXCEPT ME', t, .05, size=110, y=290, bg=(20, 20, 30))] + ([tag("SANTA CAN'T SEE ANYONE", 440, size=70, dark=True)] if sg > .45 else []), cap_y=1600, vig=.35)
def s_door(t, d, G):
    sg = t / d; b = sg > .5; items = street(t, True, 8)
    items += character(M(T(0, 0, 2.6)), MILO, dict(mouth='grin' if b else 'smile', eyes='happy', larm=(.1, .05), rarm=(1.8 if b else 1.3, .35), rprop=note), t)
    return dict(items=items, cam=fc(1.4, 2.6, sg, 40, 35, 5.0, .1), env=nt(), ov=[tag('EVERY DOOR', 300, size=100, dark=True)] + ([(ui.stamp('"YOU\'RE INVITED. EVERYONE. TO MINE."', bg=(255, 252, 235), fg=(20, 20, 20), size=50, rot=0), 540, 450, 1.0, pop(t, d * .5))] if b else []), cap_y=1600)
def s_back(t, d, G):
    sg = t / d; b = sg > .55; items = lounge(t)
    for r, n in enumerate((4, 3)):
        for c in range(n):
            x = (c - (n - 1) / 2) * 2.6 + r * .9; z = 1.2 - r * 2.6
            items += character(M(T(x, 0, z), Ry(-.04 * x)), folk(40 + r * 10 + c), dance(t, c + r * 2, k=.6), t)
    items += character(M(T(-1.6, 0, 3.6), Ry(.3)), SAM if b else MAY, dict(mouth='grin', eyes='happy', larm=(2.2, .5), rarm=(2.2, .5) if b else (.1, .05)), t)
    items += character(M(T(1.6, 0, 3.6), Ry(-.3)), MILO, dict(mouth='grin', eyes='happy', larm=(2.2, .5), rarm=(2.2, .5)), t)
    return dict(items=items, cam=fc(2.4, 3.4, sg, 42, 38, 5.0, .1), env=lenv(), ov=[st('EVERYONE IS BACK', t, .05, size=84, y=290, bg=(60, 160, 90))] + ([tag("IT'S A KID CALLED SAM", 440, size=76)] if b else []), cap_y=1600)
def s_pie(t, d, G):
    sg = t / d; b = sg > .5; pie = lambda h: [cyl(M(h, T(0, -.3, .5), S(.55, .25, .55)), hexc('d8a050'), .05)]
    items = lounge(t) + character(M(T(-1.6, 0, 2.6), Ry(.45)), MILO, dict(mouth='open', talk=1 if not b else 0, eyes='happy', larm=(.1, .05), rarm=(1.4, .3), rprop=pie), t)
    items += character(M(T(1.8, 0, 2.6), Ry(-.45)), GRAN, dict(mouth='grin', eyes='happy', talk=1 if b else 0, larm=(.1, .05), rarm=(1.2, .4) if b else (.1, .05), jump=.15 * abs(math.sin(t * 7)) if b else 0), t)
    return dict(items=items, cam=fc(2.6, 2.6, sg, 40, 36, 5.2, .1), env=lenv(), ov=[tag('"MINCE PIE, GRANDAD?"', 300, size=64)] + ([st('YES x17', t, d * .55, size=120, y=450, bg=(60, 160, 90))] if sg > .55 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 1.2)), SANTA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(2.2, .5)), t)
    for x, s in ((-2.8, MILO), (2.8, GRAN)): items += character(M(T(x, 0, 2.6), Ry(-.3 * x / 2.8)), s, dict(mouth='grin', eyes='happy', larm=(1.4, 1.1), rarm=(1.4, 1.1)), t)
    return dict(items=items, cam=fc(3.0, 2.2, sg, 40, 37, 5.0, .1), env=lenv(), ov=[tag('EVERY HOUSE. ONE GO.', 280, size=66)] + ([tag('WHO WOULD YOU INVITE?', 400, size=70, dark=True)] if sg > .4 else []), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you get left out, [flat] you turn invisible.", fn=s_hook, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.46, 'pop', .8))),
    dict(say="[n] The new kid at school? [flat] He's just a floating backpack.", fn=s_sam, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.46, 'ding', .4))),
    dict(say="[n] Nobody's asked Grandad a question at dinner since two thousand and nine. [flat] He's just a paper hat.", fn=s_gran, music=1.0, pad=.35, sfx=P((.35, 'thud', .4), (.72, 'sad_trombone', .3))),
    dict(say="[up] Me? I'm Milo. I'm ten. [flat] I'm the only one who can see them.", fn=s_me, music=.9, pad=.35, sfx=P((.02, 'pop', .4), (.46, 'riser', .3))),
    dict(say="[n] So at break, I play football with the backpack.", fn=s_foot, music=1.0, pad=.25, sfx=P((.3, 'thud', .3), (.7, 'thud', .3))),
    dict(say="[n] And at dinner, I ask Grandad questions. [flat] He's got a lot of answers saved up.", fn=s_ask, music=.9, pad=.3, sfx=P((.5, 'ding', .4),)),
    dict(say="[drama] But on Christmas Eve, the mayor throws the biggest party in town. [flat] Invite only.", fn=s_party, music=1.0, pad=.3, sfx=P((.02, 'riser', .4), (.56, 'boom', .5))),
    dict(say="[n] Half the town doesn't get an invite. [flat] Poof. Gone.", fn=s_half, music=1.0, pad=.35, sfx=P((.5, 'pop', .8), (.53, 'whoosh', .6))),
    dict(say="[n] Then the mayor forgets his wife. Then his mum. [flat] By ten o'clock, he's dancing on his own.", fn=s_alone, music=1.0, pad=.3, sfx=P((.12, 'pop', .6), (.32, 'pop', .6), (.56, 'scratch', .4))),
    dict(say="[n] Then he forgets to invite himself. [flat] Now it's just a gold chain. Dancing.", fn=s_chain, music=1.0, pad=.35, sfx=P((.3, 'pop', .8), (.5, 'ding', .4))),
    dict(say="[drama] The whole town's invisible. Except me. [n] And Santa can't deliver to people he can't see.", fn=s_empty, music=.4, pad=.4, sfx=P((.02, 'power_down', .5),)),
    dict(say="[n] So I knock on every door with one piece of paper. [up] You're invited. Everyone. To mine.", fn=s_door, music=.8, pad=.3, sfx=P((.1, 'door', .4), (.5, 'riser', .4))),
    dict(say="[up] Four hundred people in our kitchen. Everyone's back. [n] Even the mayor. Even the backpack. [flat] It's a kid called Sam.", fn=s_back, music=1.1, pad=.3, sfx=P((.02, 'cheer', .6), (.56, 'pop', .5))),
    dict(say="[n] And Grandad? First question in years. [q] Mince pie, Grandad? [flat] He said yes. Seventeen times.", fn=s_pie, music=1.0, pad=.35, sfx=P((.5, 'ding', .5), (.6, 'cheer', .3))),
    dict(say="[n] Santa found every house in one go. [q] So who would you invite?", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.45, 'ding', .4))),
]
