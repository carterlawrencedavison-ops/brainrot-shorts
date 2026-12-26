"""Short 168 — 'In this town, if you sit in someone else's chair, you turn into them. Until you stand up.' Dad sat in the dentist's chair once (he did six fillings); Nan sat in the mayor's chair (she cancelled Mondays); nobody, nobody sits in Grandad's chair. Ash (10) has never had a chair: she sits on the floor. Boxing Day, Nan shouts 'musical chairs!' The music stops and everybody sits in the wrong chair: Dad's Nan (complaining about the heating), Mum's Dad (asleep with his mouth open), Nan's in the dog's basket (licking the window), and the dog is in Grandad's chair, reading the paper. By round nine nobody knows who they are. Ash is the only one still herself, because she's never sat on anything, so she sorts everyone out, chair by chair. One left: Grandad, on the floor in her spot, being her: 'I've never had a chair. Nobody's ever noticed.' She sits him back in his chair; he's very quiet. Next Boxing Day there's a new chair with ASH on it: Grandad made it. It's a bit wonky. Nobody else is allowed to sit in it. 'Whose chair would you sit in?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v21 import GRANDAD
from v19 import pop
from v64 import tag, st
from v109 import MAYOR
from v123 import dg, SPOT, arm
from v141 import notes
from v145 import fc, DENT

OUTFILE = 'Short 168 - Sit In Their Chair Become Them.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1680; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'six fillings.': '6 fillings.', 'round nine,': 'round 9,'}
HIGHLIGHT = ['chair', 'chair.', 'them.', 'dentist', 'fillings', 'mayor', 'mondays', 'grandad', "grandad's", 'ash', 'floor', 'musical', 'wrong', 'heating', 'asleep',
             'basket', 'window', 'dog', 'paper', 'nine', 'me', 'noticed', 'quiet', 'new', 'wonky', 'whose']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None)
ASH = dict(skin=SKIN2, shirt=hexc('f0b030'), sleeve=hexc('f0b030'), stripe=WHITE, pants=hexc('2f3a5a'), hair=(hexc('2a1810'), 'long'), scale=.8, seed=1681)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
FLOOR = dict(lleg=-1.5, rleg=-1.5, jump=-1.5)
GOLD = (230, 180, 40); RED = (212, 42, 42); BLUE = (40, 120, 220); GREEN = (40, 150, 80); PURP = (150, 70, 200)
# chair colours: Grandad brown, Dad green, Mum blue, Nan pink
CH = dict(gran='6a3a2a', dad='4a6a3a', mum='3a5a8a', nan='b05a7a')
CX = dict(nan=-6.0, mum=-2.0, gran=2.0, dad=6.0)
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=20)
def P_(**k): d = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)); d.update(k); return d
def room_(t): return lounge(t)
def chair(key, z=.4, yaw=0.0, x=None): return arm(CX[key] if x is None else x, z - .2, CH[key], yaw)
def sitter(x, z, sty, pose, t, yaw=0.0): return character(M(T(x, 0, z), Ry(yaw)), sty, dict(SIT, **pose), t)
def floorer(x, z, sty, pose, t, yaw=0.0): return character(M(T(x, 0, z), Ry(yaw)), sty, dict(FLOOR, **pose), t)
def cushion(x, z): return [box(M(T(x, .2, z), S(1.8, .35, 1.8)), hexc('c84a4a'), 0, .15)]
def basket(x, z): return [cyl(M(T(x, .45, z), S(1.6, .9, 1.3)), hexc('a8783a'), .1), cyl(M(T(x, .75, z), S(1.4, .3, 1.1)), hexc('e8d0e0'), 0)]
def dog_in(x, y, z, t, s=1.15, **k): return dg(M(T(x, y, z)), t, **SPOT, sit=True, s=s, **k)[0]
def paper(h): return [box(M(h, T(0, -.25, .55), Rx(-1.2), S(1.5, 1.1, .04)), hexc('ecebe4'), .1, 0), box(M(h, T(0, -.1, .6), Rx(-1.2), S(1.2, .2, .02)), hexc('333333'), 0, 0)]
def plate_sign(x, y, z, txt):
    return [box(M(T(x, y, z), S(1.6, .6, .06)), hexc('f4e8c8'), .1, .02)]
def wide(sg, a=40, b=36): return fc(6.6, .8, sg, a, b, 5.2, .1, 1.0)
def seat_cam(key, sg, w=2.0, h=4.6): return fc(w, .4, sg, 40, 34, h, .1)
def shift(sty, key): return sty
def all_chairs(): return chair('nan', yaw=.15) + chair('mum', yaw=.05) + chair('gran', yaw=-.05) + chair('dad', yaw=-.15)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; b = sg > .5
    items = room_(t) + chair('mum', x=0)
    items += sitter(0, .4, DAD0 if not b else MUM0, P_(mouth='flat' if not b else 'smile', eyes='open' if not b else 'happy', rarm=(.1, .05) if not b else (1.2, .2)), t)
    ov = [st('SIT IN THEIR CHAIR', t, .05, size=86, y=300, rot=-3, bg=RED)] + ([st('= BECOME THEM', t, d * .5, size=100, y=450, bg=BLUE)] if b else [])
    return dict(items=items, cam=fc(2.2, .4, sg, 38, 33, 4.6, .1), env=lenv(), ov=ov, cap_y=1600, flash=.35 if abs(sg - .5) < .03 else 0)
def s_dent(t, d, G):
    sg = t / d; b = sg > .45
    items = room(floor=hexc('dfe6ee'), wall=hexc('bfe0f0'), wall2=hexc('a8d0e8'), w=20, d=16, h=10)
    items += [box(M(T(0, .9, .2), Rx(.2), S(3.0, .6, 4.6)), hexc('2fa0b0'), .3, .2), box(M(T(0, 2.4, -1.6), Rx(-.4), S(3.0, 3.0, .6)), hexc('2fa0b0'), .3, .2), box(M(T(2.6, 4.6, 0), S(1.2, .2, 1.2)), WHITE, .6, .05)]
    items += character(M(T(0, 0, .4)), dict(DENT, head_extra=None) if b else DAD0, dict(SIT, mouth='grin' if b else 'flat', eyes='happy' if b else 'open', larm=(.1, .05), rarm=(1.5, .4) if b else (.1, .05)), t)
    return dict(items=items, cam=fc(2.2, .4, sg, 40, 34, 5.0, .1), env=lenv(), ov=[tag("DAD IN THE DENTIST'S CHAIR", 300, size=60)] + ([st('6 FILLINGS', t, d * .45, size=110, y=450, bg=BLUE)] if b else []), cap_y=1600)
def s_mayor(t, d, G):
    sg = t / d; b = sg > .45
    items = room(floor=hexc('5a3a2a'), wall=hexc('2a3a5a'), wall2=hexc('22304a'), w=20, d=16, h=10) + arm(0, .2, 'c8a030') + [box(M(T(0, 5.2, -.9), S(1.4, .9, .3)), hexc('ffd23a'), .7, .05)]
    items += sitter(0, .4, dict(NAN0, tie=MAYOR.get('tie')) if b else NAN0, P_(mouth='grin', eyes='happy', rarm=(1.8, .3) if b else (.1, .05)), t)
    return dict(items=items, cam=fc(2.2, .4, sg, 40, 34, 5.0, .1), env=lenv(), ov=[tag("NAN IN THE MAYOR'S CHAIR", 300, size=64)] + ([st('MONDAYS: CANCELLED', t, d * .45, size=84, y=450, bg=RED)] if b else []), cap_y=1600)
def s_gchair(t, d, G):
    sg = t / d; items = room_(t) + chair('gran', x=0) + sitter(0, .4, GRAN, P_(mouth='flat', eyes='tired'), t)
    return dict(items=items, cam=fc(2.0, .4, sg, 40, 32, 4.6, .1), env=lenv(), ov=[st("GRANDAD'S CHAIR", t, .1, size=100, y=300, bg=(120, 70, 30)), st('DO NOT SIT', t, d * .45, size=110, y=450, bg=RED)] if sg > .45 else [st("GRANDAD'S CHAIR", t, .1, size=100, y=300, bg=(120, 70, 30))], cap_y=1600, vig=.3)
def s_me(t, d, G):
    sg = t / d; items = room_(t) + cushion(0, 1.0) + floorer(0, 1.0, ASH, P_(mouth='grin', eyes='happy', rarm=(1.6, .3)), t)
    return dict(items=items, cam=fc(1.8, 1.0, sg, 40, 34, 3.4, .06), env=lenv(), ov=[tag('ASH, 10', 300, size=100)] + ([st('NO CHAIR', t, d * .45, size=120, y=440, bg=RED)] if sg > .45 else []), cap_y=1600)
def s_music(t, d, G):
    sg = t / d; items = room_(t) + all_chairs()
    for i, (x, sty) in enumerate(((-6, NAN0), (-3.0, MUM0), (0, DAD0), (3.0, GRAN), (6, ASH))):
        a = t * 1.4 + i * 1.25; items += character(M(T(x + .6 * math.sin(a), 0, 3.6), Ry(.4 * math.sin(a))), sty, P_(walk=1, mouth='grin', eyes='happy', larm=(.9, .3), rarm=(.9, .3)), t)
    items += dog_in(-1.4, 0, 5.6, t, 1.0, wag=1.5)
    ov = [st('MUSICAL CHAIRS!', t, .25, size=100, y=300, bg=PURP)] + notes(t, 200, 700) + notes(t + .5, 880, 760)
    return dict(items=items, cam=wide(sg), env=lenv(), ov=ov, cap_y=1600)
def s_stop(t, d, G):
    sg = t / d; b = sg > .4; items = room_(t) + all_chairs() + basket(-1.0, 4.4)
    if not b:
        for i, (x, sty) in enumerate(((-6, NAN0), (-3.0, MUM0), (0, DAD0), (3.0, GRAN), (6, ASH))): items += character(M(T(x, 0, 3.6)), sty, P_(mouth='shock', eyes='wide', larm=(1.2, .6), rarm=(1.2, .6)), t)
    else:
        items += sitter(CX['nan'], .4, DAD0, P_(mouth='shock', eyes='wide'), t, .15) + sitter(CX['mum'], .4, MUM0, P_(mouth='shock', eyes='wide'), t, .05)
        items += dog_in(CX['gran'], 1.35, .2, t) + sitter(CX['dad'], .4, MUM0 if False else GRAN, P_(mouth='shock', eyes='wide'), t, -.15)
        items += floorer(-1.0, 4.6, NAN0, P_(mouth='shock', eyes='wide'), t) + floorer(4.4, 4.4, ASH, P_(mouth='flat', eyes='open'), t)
    return dict(items=items, cam=wide(sg, 42, 40), env=lenv(), ov=[st('STOP!', t, .05, size=150, y=300, bg=RED)] + ([tag('EVERYONE IN THE WRONG CHAIR', 470, size=56)] if b else []), cap_y=1600, flash=.4 if abs(sg - .4) < .03 else 0, shake=.08 if sg < .45 else 0)
def s_dadnan(t, d, G):
    sg = t / d; items = room_(t) + chair('nan', x=0) + sitter(0, .4, dict(DAD0, hair=NAN0['hair']) if sg > .3 else DAD0, P_(mouth='open', talk=1, eyes='tired', larm=(1.2, .4), rarm=(1.2, .4), hyaw=.2 * math.sin(t * 3)), t)
    return dict(items=items, cam=fc(2.0, .4, sg, 40, 34, 4.8, .1), env=lenv(), ov=[tag("DAD... IS NAN", 300, size=90)] + ([st("WHO'S TOUCHED THE HEATING?", t, d * .45, size=64, y=440, bg=BLUE)] if sg > .45 else []), cap_y=1600)
def s_mumdad(t, d, G):
    sg = t / d; items = room_(t) + chair('dad', x=0) + sitter(0, .4, MUM0, P_(mouth='open', eyes='closed', hpitch=-.25, larm=(.3, .6), rarm=(.3, .6)), t)
    return dict(items=items, cam=fc(2.0, .4, sg, 40, 34, 4.8, .1), env=lenv(), ov=[tag('MUM... IS DAD', 300, size=90)] + ([st('ZZZ', t, d * .45, size=120, y=440, bg=PURP)] if sg > .45 else []), cap_y=1600)
def s_nandog(t, d, G):
    sg = t / d; items = room_(t) + basket(0, 1.0) + floorer(0, 1.0, NAN0, P_(mouth='open', eyes='happy', larm=(1.0, .2), rarm=(1.0, .2), hyaw=.3 * math.sin(t * 6)), t)
    return dict(items=items, cam=fc(1.8, 1.0, sg, 40, 34, 3.6, .06), env=lenv(), ov=[tag('NAN... IS THE DOG', 300, size=90)] + ([st('WOOF', t, d * .45, size=130, y=440, bg=(120, 70, 30))] if sg > .45 else []), cap_y=1600, shake=.03)
def s_dogchair(t, d, G):
    sg = t / d; items = room_(t) + chair('gran', x=0) + dog_in(0, 1.35, .2, t, 1.2, wag=0, eyes='tired')
    items += [box(M(T(0, 2.4, 1.6), Rx(-.25), S(2.2, 1.6, .05)), hexc('ecebe4'), .1, 0), box(M(T(0, 2.95, 1.66), Rx(-.25), S(1.8, .3, .03)), hexc('333333'), 0, 0)]
    return dict(items=items, cam=fc(2.0, .4, sg, 40, 32, 4.6, .1), env=lenv(), ov=[tag("DOG IN GRANDAD'S CHAIR", 300, size=64)] + ([st('READING THE PAPER', t, d * .45, size=84, y=440, bg=(120, 70, 30))] if sg > .45 else []), cap_y=1600, vig=.3)
def s_chaos(t, d, G):
    sg = t / d; items = room_(t) + all_chairs()
    rng = random.Random(int(t * 3))
    sts = [NAN0, MUM0, DAD0, GRAN, ASH]
    for i in range(5):
        a = t * 3.2 + i * 1.25; items += character(M(T(-6 + 3 * i + .9 * math.sin(a), 0, 3.4 + .6 * math.cos(a)), Ry(a)), sts[i], P_(walk=1.4, mouth='shock', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)), t)
    items += dog_in(math.sin(t * 4) * 3, 0, 5.8, t, 1.0, wag=2)
    n = 1 + min(8, int(sg * 9))
    return dict(items=items, cam=wide(sg, 42, 38), env=lenv(), ov=[st('ROUND %d' % n, t, 0, size=120, y=300, rot=-3 + n, bg=PURP), tag('WHO AM I?', 450, size=90)] + notes(t, 160, 760) + notes(t + .3, 920, 700), cap_y=1600, shake=.07)
def s_still(t, d, G):
    sg = t / d; items = room_(t) + character(M(T(0, 0, 2.0)), ASH, P_(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05)), t)
    items += character(M(T(-3.0, 0, .6), Ry(.4 * math.sin(t * 5))), DAD0, P_(walk=1, mouth='shock', eyes='wide', larm=(1.6, .5), rarm=(1.6, .5)), t) + character(M(T(3.2, 0, .6), Ry(-.4 * math.sin(t * 4))), NAN0, P_(walk=1, mouth='open', eyes='wide'), t)
    return dict(items=items, cam=fc(3.4, 1.4, sg, 40, 35, 4.4, .08), env=lenv(), ov=[tag('STILL ME', 300, size=100)] + ([st('NEVER SAT ON ANYTHING', t, d * .45, size=70, y=440, bg=GREEN)] if sg > .45 else []), cap_y=1600)
def s_sort(t, d, G):
    sg = t / d; k = ease(min(1, sg * 1.2)); x = lerp(4.0, .2, k)
    items = room_(t) + chair('dad', x=-1.2) + character(M(T(x + 1.4, 0, 2.2), Ry(-1.4)), ASH, P_(walk=1 - k, mouth='flat', eyes='open', larm=(1.1, .2)), t)
    items += (character(M(T(x, 0, 2.2), Ry(-1.4)), DAD0, P_(walk=1 - k, mouth='flat', eyes='tired'), t) if sg < .85 else sitter(-1.2, .4, DAD0, P_(mouth='smile', eyes='happy'), t))
    return dict(items=items, cam=fc(3.4, 1.2, sg, 40, 36, 4.6, .08), env=lenv(), ov=[tag('CHAIR BY CHAIR', 300, size=96)], cap_y=1600)
def s_gfloor(t, d, G):
    sg = t / d; items = room_(t) + cushion(0, 1.0) + floorer(0, 1.0, GRAN, P_(mouth='sad', eyes='tired', hpitch=.15), t)
    return dict(items=items, cam=fc(1.8, 1.0, sg, 40, 32, 3.6, .06), env=lenv(), ov=[tag("GRANDAD... IN MY SPOT", 300, size=76)] + ([st('BEING ME', t, d * .5, size=120, y=440, bg=GOLD)] if sg > .5 else []), cap_y=1600, vig=.35)
def s_noticed(t, d, G):
    sg = t / d; items = room_(t) + cushion(-.8, 1.0) + floorer(-.8, 1.0, GRAN, P_(mouth='sad', eyes='tired', hyaw=.35), t) + character(M(T(2.0, 0, 1.6), Ry(-.6)), ASH, P_(mouth='sad', eyes='open'), t)
    return dict(items=items, cam=fc(2.8, 1.3, sg, 40, 36, 4.0, .06), env=lenv(), ov=[st('NOBODY NOTICED', t, d * .5, size=96, y=300, bg=BLUE)] if sg > .5 else [], cap_y=1600, vig=.45)
def s_back(t, d, G):
    sg = t / d; items = room_(t) + chair('gran', x=-.8) + sitter(-.8, .4, GRAN, P_(mouth='flat', eyes='open', hyaw=.4), t) + character(M(T(2.0, 0, 1.6), Ry(-.6)), ASH, P_(mouth='smile', eyes='open'), t)
    return dict(items=items, cam=fc(2.8, 1.0, sg, 40, 36, 4.6, .08), env=lenv(), ov=[tag('GRANDAD AGAIN', 300, size=96)] + ([tag('VERY QUIET', 450, size=80, dark=True)] if sg > .5 else []), cap_y=1600, vig=.3)
def ashchair(x, z, t):
    m = M(T(x, 0, z), Rz(.06)); c = hexc('d89a3a')
    o = [box(M(m, T(0, .9, -.2), S(2.4, .3, 2.2)), c, 0, .05), box(M(m, T(.1, 2.4, -1.2), Rz(-.05), S(2.4, 2.8, .3)), c, 0, .05)] + [box(M(m, T(qx * 1.0, .4, -.2 + qz * .9), S(.25, .9 + .12 * qx * qz, .25)), hexc('a8742a'), 0, .02) for qx in (-1, 1) for qz in (-1, 1)]
    return o + [box(M(m, T(.1, 2.7, -1.03), S(1.6, .7, .04)), WHITE, 0, .02)]
def s_new(t, d, G):
    sg = t / d; b = sg > .45; items = room_(t) + ashchair(0, 1.2, t)
    if b: items += character(M(T(0, -.3, 1.2)), ASH, dict(SIT, mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .3)), t)
    items += sitter(-4.0, .4, GRAN, P_(mouth='smile', eyes='happy'), t, .3) + chair('gran', x=-4.0, yaw=.3)
    return dict(items=items, cam=fc(3.4, .8, sg, 40, 36, 4.6, .08), env=lenv(), ov=[tag('NEXT BOXING DAY', 300, size=90)] + ([st('ASH', t, d * .45, size=150, y=450, bg=GOLD)] if b else []), cap_y=1600)
def s_wonky(t, d, G):
    sg = t / d; items = room_(t) + ashchair(0, 1.2, t) + character(M(T(0, -.3, 1.2), Rz(.06 * math.sin(t * 5))), ASH, dict(SIT, mouth='grin', eyes='happy'), t)
    items += character(M(T(3.2, 0, 2.2), Ry(-.5)), DAD0, P_(mouth='sad', eyes='open', larm=(.6, .3)), t)
    return dict(items=items, cam=fc(3.0, 1.4, sg, 40, 36, 4.4, .08), env=lenv(), ov=[tag('A BIT WONKY', 300, size=96)] + ([st('NO SITTING', t, d * .5, size=110, y=440, bg=RED)] if sg > .5 else []), cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = room_(t) + all_chairs() + sitter(CX['gran'], .4, GRAN, P_(mouth='smile', eyes='happy'), t, -.05) + sitter(CX['nan'], .4, NAN0, P_(mouth='smile', eyes='happy'), t, .15)
    items += sitter(CX['mum'], .4, MUM0, P_(mouth='smile', eyes='happy'), t, .05) + sitter(CX['dad'], .4, DAD0, P_(mouth='smile', eyes='happy'), t, -.15) + dog_in(-.2, 0, 3.2, t, 1.0)
    items += ashchair(0, 4.6, t) + character(M(T(0, -.3, 4.6)), ASH, dict(SIT, mouth='grin', eyes='happy', rarm=(1.8, .3)), t)
    return dict(items=items, cam=wide(sg, 42, 40), env=lenv(), ov=[st('WHOSE CHAIR', t, .05, size=100, y=300, bg=GREEN), st('WOULD YOU SIT IN?', t, .15, size=80, y=440, bg=GOLD)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you sit in someone else's chair, [drama] you turn into them. Until you stand up.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.5, 'boom', .5))),
    dict(say="[n] Dad sat in the dentist's chair once. [flat] He did six fillings.", fn=s_dent, music=1.0, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] Nan sat in the mayor's chair. [flat] She cancelled Mondays.", fn=s_mayor, music=1.0, pad=.1, sfx=P((.45, 'thud', .5),)),
    dict(say="[n] And nobody, [drama] nobody, sits in Grandad's chair.", fn=s_gchair, music=.6, pad=.15, sfx=P((.45, 'boom', .4),)),
    dict(say="[n] Me? I'm Ash. I'm ten. [flat] I've never had a chair. I sit on the floor.", fn=s_me, music=1.0, pad=.15, sfx=P((.45, 'pop', .4),)),
    dict(say="[n] But on Boxing Day, Nan shouts: [up] musical chairs!", fn=s_music, music=1.2, pad=.1, sfx=P((.3, 'cheer', .4),)),
    dict(say="[n] The music stops. [drama] Everybody sits in the wrong chair.", fn=s_stop, music=.2, pad=.1, sfx=P((.02, 'scratch', .6), (.4, 'whoosh', .5))),
    dict(say="[n] Dad's Nan. [flat] He's complaining about the heating.", fn=s_dadnan, music=1.0, pad=.1, sfx=P((.3, 'pop', .4),)),
    dict(say="[n] Mum's Dad. [flat] She's asleep with her mouth open.", fn=s_mumdad, music=1.0, pad=.1, sfx=P((.4, 'huss', .3),)),
    dict(say="[n] Nan's in the dog's basket. [flat] She's licking the window.", fn=s_nandog, music=1.0, pad=.1, sfx=P((.45, 'pop', .4),)),
    dict(say="[n] And the dog is in Grandad's chair. [drama] He's reading the paper.", fn=s_dogchair, music=.8, pad=.15, sfx=P((.45, 'boom', .4),)),
    dict(say="[n] The music goes again. And again. [drama] By round nine, nobody knows who they are.", fn=s_chaos, music=1.2, pad=.1, sfx=P((.1, 'scratch', .4), (.4, 'scratch', .4), (.7, 'riser', .4))),
    dict(say="[n] I'm the only one still me. [flat] Because I've never sat on anything.", fn=s_still, music=.5, pad=.1, sfx=P((.45, 'ding', .4),)),
    dict(say="[n] So I sort everyone out. [flat] Chair by chair.", fn=s_sort, music=1.0, pad=.1, sfx=P((.85, 'pop', .4),)),
    dict(say="[n] One left. Grandad. [flat] He's on the floor, in my spot. Being me.", fn=s_gfloor, music=.4, pad=.15, sfx=P(),),
    dict(say="[sad] He says, I've never had a chair. Nobody's ever noticed.", fn=s_noticed, music=.3, pad=.25, sfx=P(),),
    dict(say="[n] So I sit him back in his chair. [flat] He's Grandad again. He's very quiet.", fn=s_back, music=.4, pad=.2, sfx=P((.3, 'whoosh', .3),)),
    dict(say="[n] Next Boxing Day, there's a new chair. [up] It says Ash on it. Grandad made it.", fn=s_new, music=1.0, pad=.1, sfx=P((.45, 'ding', .5), (.5, 'cheer', .3))),
    dict(say="[flat] It's a bit wonky. Nobody else is allowed to sit in it.", fn=s_wonky, music=1.0, pad=.1, sfx=P((.5, 'buzz', .3),)),
    dict(say="[q] Whose chair would you sit in?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
