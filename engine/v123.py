"""Short 123 — 'In this town, dogs own the people.' Dad gets two walks a day (he pulls); Mr Hale bit the postman, so he's got the cone on; Nan won't come in from the garden until they shake the biscuits. Alfie's ten and lives at the rescue centre: seven Christmases, nobody's picked him. The juggler goes, the lady who rolls over goes; Alfie can do 'sit'. Christmas Eve he's the last one, lights off, and Duke walks in: oldest, grumpiest dog in town, doesn't like people. Alfie tries paw, roll over, fetch ('he looks at me like I'm a hoover'). So he stops and just sits, and Duke sits down next to him. An hour, no tricks. Then he drops an old lead in his lap with a name on it: Arthur. He had a person once. Two chairs by the fire. In the morning he throws Alfie the ball: 'I'm not getting that.' 'Would your dog pick you?' ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import HALE
from v19 import pop
from v53 import VICAR
from v64 import tag, st, folk, day_env, bub
from v65 import POSTIE
from v85 import nightenv
from v90 import cosy
from v94 import lounge_

OUTFILE = 'Short 123 - Dogs Own People.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1230; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'Seven Christmases.': '7 Christmases.', 'two walks': '2 walks'}
HIGHLIGHT = ['dogs', 'own', 'people', 'pulls', 'cone', 'bit', 'biscuits', 'alfie', 'rescue', 'nobodys', "nobody's", '7', 'picked', 'sit', 'duke', 'hoover', 'lead', 'arthur', 'person', 'mine', 'ball', 'dog', 'you']

ALF = dict(skin=SKIN2, shirt=hexc('2fb8c8'), sleeve=hexc('2fb8c8'), stripe=WHITE, pants=hexc('3a3f6a'), hair=(hexc('2a1810'), 'spiky'), scale=.84, seed=1231)
MUM0 = dict(MUM, sleeve=MUM['shirt']); DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); NAN0 = dict(NAN, glasses=None, sleeve=NAN['shirt'], scale=1.0); HALE0 = dict(HALE, glasses=None)
DOWN = dict(larm=(.1, .05), rarm=(.1, .05))
GOLDY = dict(c=hexc('d99a4a'), dk=hexc('a8692a'), mz=hexc('f0d0a0')); SPOT = dict(c=hexc('f2f0ea'), dk=hexc('3a3634'), mz=hexc('ffffff')); CHOC = dict(c=hexc('7a4a2c'), dk=hexc('4a2a18'), mz=hexc('b98a62'))
DUKE = dict(c=hexc('7c8088'), dk=hexc('54585f'), mz=hexc('e8e8ea'), grump=True)
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def dg(m, t, c, dk, mz, s=1.45, sit=False, walk=0, hy=0, hp=0, hr=0, grump=False, eyes='open', wag=1.0, happy=False, mouth=None, scarf=None):
    """dog facing +z that can sit, walk, turn its head and look grumpy. returns (items, mouth point matrix)"""
    r = M(m, S(s)); o = []
    if sit:
        o += [box(M(r, T(0, 1.45, -.25), Rx(-.85), S(1.35, 1.15, 2.3)), c, 0, .2)] + [ball(M(r, T(q * .55, .55, -.75), S(.9, 1.1, 1.3)), c) for q in (-1, 1)]
        o += [box(M(r, T(q * .4, .85, .55), S(.4, 1.7, .42)), c) for q in (-1, 1)] + [box(M(r, T(q * .4, .14, .7), S(.46, .28, .62)), mz) for q in (-1, 1)]
        h = M(r, T(0, 2.75, .75)); o.append(box(M(r, T(0, .35, -1.6), Ry(math.sin(t * 10) * .5 * wag), T(0, 0, -.4), S(.24, .24, 1.1)), c))
    else:
        b = .08 * abs(math.sin(t * 9)) * walk; r = M(r, T(0, b, 0))
        o.append(box(M(r, T(0, 1.3, 0), S(1.3, 1.1, 2.4)), c, 0, .2))
        for i, (q, z) in enumerate(((-.4, -.8), (.4, -.8), (-.4, .8), (.4, .8))): o.append(box(M(r, T(q, .9, z), Rx(math.sin(t * 9 + (i in (0, 3)) * math.pi) * .5 * walk), T(0, -.5, 0), S(.4, .85, .4)), c))
        h = M(r, T(0, 2.15, 1.3)); o.append(box(M(r, T(0, 1.75, -1.3), Rx(-.7), Rz(math.sin(t * 14) * .6 * wag), T(0, .35, 0), S(.22, .8, .22)), c))
    if scarf: o.append(box(M(h, T(0, -.62, -.1), S(1.25, .28, 1.15)), scarf, 0, .08))
    h = M(h, Ry(hy), Rx(hp), Rz(hr)); o += [box(M(h, S(1.2, 1.08, 1.0)), c, 0, .2), box(M(h, T(0, -.2, .62), S(.7, .5, .46)), mz, 0, .12), ball(M(h, T(0, .0, .86), S(.32, .22, .16)), BLACK)]
    for q in (-1, 1):
        o.append(box(M(h, T(.6 * q, .15, -.05), Rz(.22 * q), S(.24, .8, .52)), dk, 0, .06)); e = M(h, T(.29 * q, .2, .51))
        if eyes == 'closed': o.append(box(M(e, S(.24, .05, .05)), BLACK))
        elif eyes == 'tired' or grump: o += [box(M(e, S(.2, .2, .05)), BLACK), box(M(e, T(.04, .04, .02), S(.06, .06, .04)), WHITE), box(M(e, T(0, .12, .02), Rz(.32 * q if grump else 0), S(.36, .13, .08)), dk)]
        else: o += [box(M(e, S(.2, .28, .05)), BLACK), box(M(e, T(.04, .06, .02), S(.07, .08, .04)), WHITE)]
    if happy: o += [box(M(h, T(0, -.5, .7), S(.36, .16, .1)), hexc('5a1a1a')), box(M(h, T(.03, -.66, .74), S(.22, .3, .08)), hexc('ff7f9a'), .1, .04)]
    elif grump: o += [box(M(h, T(0, -.34, .86), S(.34, .05, .04)), BLACK)]
    if mouth: o += mouth(M(h, T(0, -.38, .85)))
    return o, M(h, T(0, -.38, .85))
def pt(m, p=(0, 0, 0)): v = m @ np.array([*p, 1.0]); return v[:3]
def rope(a, b, sag=.6, col=hexc('e8302a'), n=26, w=.16):
    a, b = np.array(a, float), np.array(b, float); return [ball(M(T(*(a + (b - a) * k / n - np.array([0, 4 * sag * (k / n) * (1 - k / n), 0]))), S(w * 1.25)), col, .08) for k in range(n + 1)]
def belt(m, sc=1.0): return [box(M(m, S(sc), T(0, 2.75, 0), S(2.12, .34, 1.14)), hexc('e8302a'), .08, .03), ball(M(m, S(sc), T(-.75, 2.75, .62), S(.36)), hexc('ffd23a'), .2)]
def owned(dm, d_kw, pm, sty, pose, t, sag=.7, side=-.9):
    """dog holding a lead that goes to a belt round the person"""
    o, mp = dg(dm, t, **d_kw); s = sty.get('scale', 1.0)
    return o + character(pm, sty, pose, t) + belt(pm, s) + rope(pt(mp), pt(M(pm, S(s)), (side, 2.75, .65)), sag)
def street(t, n=16, night=False): return snowy_street(t, night=night, with_party=False, z_road=-14) + (snow(t, (0, 0, 0), n, 18) if n else [])
def nt(): return env(nightenv(), sun_col=(.68, .64, .8), amb_sky=(.54, .52, .66))
def bed(x, z, full=False, col='e0564a'):
    return [box(M(T(x, .7, z), S(3.0, .5, 5.2)), hexc('b98a5a'), 0, .08), box(M(T(x, 1.15, z), S(2.8, .5, 5.0)), WHITE, 0, .12), box(M(T(x, 1.3, z + .7), S(2.95, .45, 3.6)), hexc(col), 0, .12), box(M(T(x, 1.6, z - 1.8), S(2.0, .45, 1.1)), hexc('f6f2ff'), 0, .16), box(M(T(x, 1.7, z - 2.6), S(3.1, 2.4, .25)), hexc('b98a5a'), 0, .1)]
def centre(t, door=False, beds=True):
    """human rescue centre: row of little beds, paw prints on the wall"""
    w = hexc('9fc8d8'); o = room(floor=hexc('b8bcc4'), wall=w, wall2=hexc('8db8c8'), w=26, d=20, h=12) + ground(hexc('b8bcc4'), y=-.04) + [box(M(T(0, 18, -10.2), S(60, 13, .4)), w, 0, 0)]
    if beds: o += bed(-8.4, -6.6) + bed(-4.4, -6.6, col='4a8ae0') + bed(4.4, -6.6, col='f0b429') + bed(8.4, -6.6, col='4ab06a')
    for x, y in ((-8, 6.8), (-4, 8), (4, 8), (8, 6.8)):
        o += [ball(M(T(x, y, -9.7), S(1.1, .9, .1)), WHITE, .1)] + [ball(M(T(x + math.sin(a) * .85, y + math.cos(a) * .85, -9.7), S(.42, .5, .1)), WHITE, .1) for a in (-.9, -.3, .3, .9)]
    o += [box(M(T(0, 3.6, -9.7), S(4.2, 7.2, .3)), hexc('f0ece0'), 0, .05), box(M(T(0, 3.5, -9.55), S(3.4, 6.8, .2)), hexc('2a3350') if door else hexc('8a5a3a'), 0, .04)]
    if door: o += snow(t, (0, 0, -9), 14, 1.4, hgt=7)
    return o
def cenv(dim=0): return env(INDOOR, sun_col=lerpv((.68, .66, .62), (.26, .3, .46), dim), amb_sky=lerpv((.58, .58, .58), (.3, .34, .5), dim), amb_gnd=lerpv((.36, .35, .34), (.16, .18, .28), dim), shadow_center=(0, 2, 1), shadow_size=22)
FLOOR = dict(lleg=-1.5, rleg=-1.5, jump=-1.5)

def s_hook(t, d, G):
    sg = t / d; z = lerp(-1.4, .5, sg)
    items = street(t) + owned(M(T(-2.0, 0, z + .5), Ry(.12)), dict(GOLDY, walk=1, happy=True, s=1.6), M(T(1.6, 0, z), Ry(-.08)), DAD0, dict(walk=.8, mouth='grin', eyes='happy', larm=(.2, .1), rarm=(.2, .1)), t)
    for x, kw, s, q in ((-8.5, SPOT, MUM0, 1), (6.0, CHOC, VICAR, -1)): items += owned(M(T(x, 0, -6.5), Ry(.2 * q)), dict(kw, walk=1, s=1.4), M(T(x + 2.8, 0, -7), Ry(.1 * q)), dict(s, glasses=None), dict(walk=.8, mouth='smile', eyes='open'), t)
    return dict(items=items, cam=fc(2.9, .4, sg, 42, 37, 7.6, .1), env=day_env(), ov=[st('DOGS OWN PEOPLE', t, d * .42, size=100, y=280)] if sg > .42 else [], cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; b = sg > .56; pull = math.sin(t * 14) * .08 if b else 0
    items = ground(hexc('e6ecf4')) + snow(t, (0, 0, 0), 12, 16) + [box(M(T(5.6, 5, -6), S(9, 10, 4)), hexc('3a6ea8'), 0, .1), box(M(T(5.6, 6.9, -3.9), S(8.6, 1.7, .3)), hexc('ffd23a'), .3, .06), box(M(T(5.6, 3.2, -3.95), S(6.4, 4.2, .1)), (1, .86, .55), .8, .02)] + building(-7, -12, 13, 11, 6, hexc('a85a48'), seed=3)
    items += [box(M(T(5.6 + x, 7.6 + .25 * (i % 2), -3.6), Rz(.2 * (i % 3 - 1)), S(.28, 1.5, .28)), hexc('f7c744'), .15, .03) for i, x in enumerate((-1.2, -.75, -.3, .15, .6, 1.05))]
    if not b: items += owned(M(T(-1.9, 0, .6), Ry(.25)), dict(GOLDY, walk=1, s=1.55), M(T(1.5, 0, .2), Ry(.15)), DAD0, dict(walk=.8, mouth='smile', eyes='open'), t)
    else: items += owned(M(T(-2.3 + pull, 0, .6), Ry(.9)), dict(GOLDY, s=1.55, hy=-.5, eyes='tired', hp=-.1), M(T(2.1 + pull, 0, .3), Ry(.75)), DAD0, dict(walk=1.0, lean=.42, mouth='grin', eyes='wide', larm=(1.5, .1), rarm=(1.5, .1), hyaw=-.45), t, sag=.05, side=-1.0)
    return dict(items=items, cam=fc(3.5, .4, sg, 41, 39, 8, .1), env=day_env(), ov=[tag('WALK NUMBER 2', 250, size=70)] if not b else [st('HE PULLS', t, d * .6, size=130, y=270)], cap_y=1600)
def cone(hd):
    o = []
    for i in range(16):
        a = i / 16 * 2 * math.pi; o.append(box(M(hd, T(0, .62, .15), Rz(a), T(0, 1.32, .35), Rx(.62), S(.62, .06, 1.7)), hexc('eef4fb'), .12, .01))
    return o
def s_hale(t, d, G):
    sg = t / d; b = sg > .5
    items = street(t, 10)
    if not b:
        items += character(M(T(1.8, 0, .4), Ry(-.3)), dict(POSTIE), dict(mouth='shock', eyes='wide', larm=(1.2, .5), rarm=(1.2, .5), rleg=-.7), t) + [box(M(T(2.3, 1.5, 1.35), Rz(.5), S(.8, .24, .06)), hexc('f6d6b0'), .1, .02), box(M(T(2.3, 1.5, 1.35), Rz(-.5), S(.8, .24, .06)), hexc('f6d6b0'), .1, .02)]
        items += character(M(T(-1.9, 0, .4), Ry(.45)), HALE0, dict(mouth='grin', eyes='wide', brows='angry', larm=(.1, .05), rarm=(.1, .05), lean=.12 + .05 * math.sin(t * 12)), t) + [box(M(T(-.7, 3.6, 1.9), Rz(.3), S(.7, .9, .08)), hexc('d42a2a'), 0, .03)] * 0
        return dict(items=items, cam=fc(3.0, .4, sg, 41, 39, 8, .1), env=day_env(), ov=[st('BIT HIM', t, d * .22, size=130, y=270)] if sg > .22 else [], cap_y=1600)
    items += character(M(T(0, 0, .4)), dict(HALE0, head_extra=cone), dict(DOWN, mouth='flat', eyes='tired' if sg > .75 else 'open'), t)
    return dict(items=items, cam=fc(2.2, .4, sg, 41, 35, 8.6, .1), env=day_env(), ov=[tag('2 WEEKS', 230, size=80)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .5
    items = ground(hexc('eef2f8')) + snow(t, (0, 0, 0), 26, 14) + [box(M(T(0, 7, -7), S(40, 14, .5)), hexc('a85a48'), 0, 0), box(M(T(-3.2, 3.6, -6.7), S(3.8, 7.2, .3)), WHITE, 0, .04), box(M(T(-3.2, 3.5, -6.6), S(3.0, 6.6, .3)), (1, .86, .55), .8, .03), box(M(T(4.6, 5.2, -6.7), S(4, 3.4, .3)), (1, .86, .55), .7, .03)]
    items += [box(M(T(7, 1.2, -5.5 + i * 2), S(.3, 2.4, 1.6)), hexc('8a6a4a'), 0, .04) for i in range(4)]
    if not b:
        items += dg(M(T(-3.0, 0, -4.6), Ry(.4)), t, **SPOT, s=1.35)[0] + character(M(T(1.0, 0, .9), Ry(.1)), NAN0, dict(mouth='flat', eyes='closed', larm=(1.0, -.5), rarm=(1.0, -.5), hyaw=.35), t)
        c = cam((0, 5.2, 16.5), (-.3, 3.6, -.5), 40)
        return dict(items=items, cam=c, env=day_env(), ov=[bub(c, (1.0, 6.1, .9), 'NO', 'say', 110)] if sg > .15 else [], cap_y=1600)
    k = ease((sg - .5) / .35); sh = .18 * math.sin(t * 26)
    tin = lambda h: [cyl(M(h, T(0, -.2 + sh, .3), S(1.0, .95, 1.0)), hexc('3a6ec8'), .1), cyl(M(h, T(0, .34 + sh, .3), S(1.08, .16, 1.08)), hexc('ffd23a'), .1)] + [box(M(h, T(.7 * q, .6 + sh * 2, .3), Rz(q * .5 + t * 5), S(.3, .3, .1)), hexc('d8a45a')) for q in (-1, 1)]
    items += dg(M(T(-2.2, 0, .6), Ry(.35)), t, **SPOT, s=1.6, mouth=tin)[0] + character(M(T(lerp(5.4, 1.7, k), 0, .5), Ry(-.35)), NAN0, dict(walk=1 if k < 1 else 0, jump=.35 * abs(math.sin(t * 9)) if k >= 1 else 0, mouth='grin', eyes='wide' if k < 1 else 'happy', larm=(1.6, .1), rarm=(1.6, .1)), t)
    return dict(items=items, cam=fc(3.2, .5, sg, 40, 38, 8, .1), env=day_env(), ov=[tag('SHAKE SHAKE', 250, size=80)], cap_y=1600)
def s_me(t, d, G):
    sg = t / d; b = sg > .52
    items = centre(t)
    if not b: items += character(M(T(0, 0, .8)), ALF, dict(mouth='grin' if sg < .25 else 'open', talk=1 if sg > .28 else 0, eyes='open', larm=(.1, .05), rarm=(2.5 + .3 * math.sin(t * 10), .2) if sg < .3 else (.1, .05)), t)
    else: items += bed(0, -1.2, col='c03a8a') + character(M(T(0, 1.4, .5)), ALF, dict(DOWN, lleg=-1.35, rleg=-1.35, jump=-1.5, mouth='sad' if sg > .8 else 'flat', eyes='open', brows='sad'), t)
    ov = [tag('ALFIE, 10', 250, size=80)] if sg < .3 else [(ui.label_tag('HUMAN RESCUE CENTRE', bg=(42, 110, 160), fg=(255, 255, 255), size=62), 540, 250)] if not b else [st('CHRISTMAS NO. 7', t, d * .78, size=96, y=260, bg=(70, 90, 120))] if sg > .78 else [(ui.label_tag('STILL AVAILABLE', bg=(255, 210, 60), size=76), 540, 250)]
    return dict(items=items, cam=fc(2.0, .8, sg, 40, 36, 7), env=cenv(), ov=ov, cap_y=1600)
def s_sat(t, d, G):
    sg = t / d; n = 0 if sg < .37 else 1 if sg < .68 else 2; l = (sg - (0, .37, .68)[n]) * d; L = (.37, .31, .32)[n] * d
    items = centre(t, beds=n == 2) if n == 2 else centre(t); ov = []
    if n == 0:
        items += character(M(T(1.3, 0, .8)), folk(2, hat=('cap', hexc('d42a2a'))), dict(mouth='grin', eyes='happy', larm=(1.4 + .3 * math.sin(t * 14), .3), rarm=(1.4 - .3 * math.sin(t * 14), .3)), t)
        for i in range(4): a = t * 7 + i * math.pi / 2; items.append(ball(M(T(1.3 + 1.5 * math.cos(a), 6.6 + 1.1 * math.sin(a), 1.8), S(.75)), hexc(('ff4f5a', '4fc3ff', 'ffd23a', '57d06a')[i]), .15))
        items += dg(M(T(-2.3, 0, 1.0), Ry(.5)), t, **CHOC, sit=True, happy=True, s=1.35)[0]
    elif n == 1:
        k = l / L; a = min(1, k / .6) * 2 * math.pi; items += character(M(T(1.3, .1 + 1.1 * abs(math.sin(a / 2)), .8), T(0, 2.6, 0), Rz(-a), T(0, -2.6, 0)), folk(1, hair=(hexc('d9a441'), 'bun')), dict(mouth='grin', eyes='happy', larm=(2.8, .3), rarm=(2.8, .3)), t)
        items += dg(M(T(-2.4, 0, 1.0), Ry(.5)), t, **SPOT, sit=True, happy=True, s=1.35)[0]
    else: items += character(M(T(0, 0, 1.2)), ALF, dict(FLOOR, larm=(.5, .1), rarm=(.5, .1), mouth='grin' if sg < .88 else 'flat', eyes='open'), t)
    if n < 2:
        if l > L * .6: ov = [st('PICKED!', t, d * (0, .37)[n] + L * .6, bg=(40, 150, 80), size=140, y=270)]
    else: ov = [tag('SKILLS: SIT', 250, size=80)]
    return dict(items=items, cam=fc(3.0, .9, sg, 41, 39, 8.2) if n < 2 else fc(1.8, 1.2, (sg - .68) * 3, 40, 35, 5.6, .16), env=cenv(), ov=ov, cap_y=1600)
def s_alone(t, d, G):
    sg = t / d; k = ease((sg - .58) / .1)
    items = centre(t) + character(M(T(0, 0, .6)), ALF, dict(FLOOR, larm=(.5, .1), rarm=(.5, .1), mouth='flat' if sg < .6 else 'sad', eyes='open', brows='sad', hyaw=.4 * math.sin(t * 1.3) if sg < .55 else 0), t)
    items += tree_pine(-4.6, -1.5, .5, lights=sg < .62, t=t)
    return dict(items=items, cam=cam((0, 5.4, lerp(13.5, 17.5, ease(sg))), (0, 3.3, 0), 40), env=cenv(k), ov=[tag('CHRISTMAS EVE', 250, size=76)] if sg < .56 else [], cap_y=1600)
def s_duke(t, d, G):
    sg = t / d; b = sg > .3
    if not b:
        k = ease(sg / .3); items = centre(t, door=True) + dg(M(T(0, 0, lerp(-9.6, -5.5, k))), t, **DUKE, walk=1, s=1.6, wag=0)[0] + character(M(T(1.9, 0, 2.2), Ry(math.pi + .3)), ALF, dict(FLOOR), t)
        return dict(items=items, cam=cam((-.6, 4.6, 9.5), (0, 2.9, -7), 40), env=env(cenv(.75), lights=[((0, 5, -7), (.9, .85, .8), 12)]), cap_y=1600)
    items = centre(t, door=True) + dg(M(T(0, 0, .6)), t, **DUKE, sit=True, s=1.7, wag=0, hy=.12 * math.sin(t))[0]
    ov = [(ui.label_tag('DUKE, 14', bg=(20, 20, 30), fg=(255, 210, 60), size=90), 540, 250)] if sg < .75 else [st("DOESN'T LIKE PEOPLE", t, d * .75, size=84, y=260)]
    return dict(items=items, cam=cam((0, 5.4, 13.2), (0, 3.4, .5), lerp(42, 33, ease((sg - .3) / .7))), env=cenv(.45), ov=ov, cap_y=1600)
def s_tricks(t, d, G):
    sg = t / d; n = 0 if sg < .27 else 1 if sg < .42 else 2 if sg < .64 else 3
    items = centre(t)
    if n == 3:
        items += dg(M(T(0, 0, .6)), t, **DUKE, sit=True, s=1.7, wag=0, hr=.12)[0]
        return dict(items=items, cam=cam((0, 5.6, lerp(10.8, 8.8, ease((sg - .64) / .36))), (0, 4.5, .8), 38), env=cenv(.4), ov=[], cap_y=1600)
    items += dg(M(T(-2.3, 0, .2), Ry(.55)), t, **DUKE, sit=True, s=1.5, wag=0)[0]
    if n == 0: p = character(M(T(1.5, 0, 1.0), Ry(-.35)), ALF, dict(larm=(1.5, .05), rarm=(.6 + .2 * math.sin(t * 8), .1), mouth='grin', eyes='wide'), t)
    elif n == 1: a = (sg - .27) / .15 * 2 * math.pi; p = character(M(T(1.5, .9, 1.0), T(0, 2, 0), Rz(-a), T(0, -2, 0)), ALF, dict(larm=(2.8, .2), rarm=(2.8, .2), mouth='grin', eyes='happy'), t)
    else: p = character(M(T(1.5, 0, 1.0), Ry(-.2)), dict(ALF, head_extra=lambda hd: [box(M(hd, T(0, .3, .78), Rz(.08), S(2.7, .24, .24)), hexc('8a5a30'), .05, .06), box(M(hd, T(.9, .52, .78), Rz(.7), S(.14, .6, .14)), hexc('8a5a30'))]), dict(DOWN, mouth='flat', eyes='wide', jump=.25 * abs(math.sin(t * 8))), t)
    return dict(items=items + p, cam=fc(2.9, .8, sg, 40, 39, 7.2, .1), env=cenv(.35), ov=[(ui.label_tag(('PAW', 'ROLL OVER', 'FETCH')[n], bg=(255, 255, 255), size=96), 540, 260)], cap_y=1600)
def s_stop(t, d, G):
    sg = t / d; b = sg > .5
    items = centre(t) + character(M(T(1.3, 0, .8), Ry(-.08)), ALF, dict(FLOOR, larm=(.45, .05), rarm=(.45, .05), mouth='sad' if not b else 'flat', eyes='tired' if not b else 'look', brows='sad', hpitch=.12 if sg < .62 else 0, hyaw=0 if sg < .68 else -.5), t)
    x = lerp(-8, -3.5, ease((sg - .36) / .24)) if sg < .6 else lerp(-3.0, -1.7, eout((sg - .6) / .07)); s = sg > .6
    if sg > .36: items += dg(M(T(x, 0, .4), Ry(0 if s else 1.2)), t, **DUKE, sit=s, walk=0 if s else 1, s=1.5, wag=0, hy=0 if s else -.5)[0]
    return dict(items=items, cam=cam((lerp(.9, -.2, ease((sg - .36) / .2)), 4.9, 13.8), (lerp(.9, -.2, ease((sg - .36) / .2)), 3.1, .5), lerp(38, 43, ease((sg - .36) / .2))), env=cenv(.5), ov=[], cap_y=1600)
def s_lead(t, d, G):
    sg = t / d
    if sg < .4:
        items = centre(t) + character(M(T(1.3, 0, .8), Ry(-.15)), ALF, dict(FLOOR, larm=(.45, .05), rarm=(.45, .05), mouth='flat', eyes='open', hyaw=-.45 if sg > .2 else 0), t)
        coil = lambda h: [ball(M(h, T(.45 * math.cos(a), -.35 + .35 * math.sin(a), .1), S(.2)), hexc('a8342c'), .05) for a in [i / 16 * 6.283 for i in range(16)]]
        items += dg(M(T(-1.6, 0, .4), Ry(.1)), t, **DUKE, sit=True, s=1.5, wag=0, hy=.45 if sg > .2 else 0, hp=.15 if sg > .2 else 0, mouth=coil)[0]
        return dict(items=items, cam=fc(2.7, .5, sg, 40, 37, 6.6, .12), env=cenv(.45), ov=[tag('1 HOUR LATER', 250, size=76)] if sg < .2 else [], cap_y=1600)
    if sg < .76:
        items = [box(M(T(0, -.3, 0), S(12, .5, 12)), ALF['pants'], 0, .1)] + [ball(M(T(2.05 * math.cos(a) * (1 + .1 * j), .02 + .06 * j, -.1 + 2.0 * math.sin(a) * (1 + .1 * j)), S(.34)), hexc('a8342c'), .05) for j in range(3) for a in [i / 34 * 6.283 for i in range(34)]]
        items += [cyl(M(T(0, .3, .2), S(2.6, .2, 2.6)), hexc('e0b040'), .25), cyl(M(T(0, .36, .2), S(2.2, .2, 2.2)), hexc('f4cc62'), .25)]
        return dict(items=items, cam=cam((0, 8.6, 4.2), (0, 0, .1), lerp(44, 36, sg)), env=cenv(0), ov=[(ui.outlined_text('ARTHUR', size=130, fill=(90, 50, 10), stroke=(255, 235, 170), sw=5), 540, 960, 1.0, .8)], cap_y=1500)
    items = centre(t) + dg(M(T(0, 0, .6)), t, **dict(DUKE, grump=False), eyes='tired', sit=True, s=1.7, wag=0, hp=.12)[0]
    return dict(items=items, cam=cam((0, 5.5, lerp(10.6, 9.0, (sg - .76) / .24)), (0, 4.5, .8), 38), env=cenv(.45), cap_y=1600)
def arm(x, z, col, yaw=0):
    m = M(T(x, 0, z), Ry(yaw)); c = hexc(col); return [box(M(m, T(0, .9, 0), S(3.2, 1.5, 2.8)), c, 0, .25), box(M(m, T(0, 2.7, -1.2), S(3.2, 3.2, .8)), c, 0, .3)] + [box(M(m, T(q * 1.6, 1.6, 0), S(.7, 1.7, 2.8)), c, 0, .25) for q in (-1, 1)]
def s_home(t, d, G):
    sg = t / d; b = sg > .36
    if not b:
        z = lerp(-2.5, .4, sg / .36); pm = M(T(1.5, 0, z), Ry(-.05)); items = street(t, 40, True)
        items += owned(M(T(-1.7, 0, z + .3), Ry(.08)), dict(DUKE, walk=1, s=1.55, wag=.6), pm, ALF, dict(walk=.8, mouth='grin', eyes='open', larm=(.2, .1), rarm=(.2, .1)), t)
        return dict(items=items, cam=fc(2.9, .4, sg, 41, 39, 7.4, .1), env=nt(), cap_y=1600)
    m = sg > .7
    items = lounge_(t) + arm(-2.2, .4, '7a4a3a', .12) + arm(2.2, .4, '3a5a8a', -.12) + dg(M(T(-2.1, 1.35, .3), Ry(.12)), t, **dict(DUKE, grump=not m), eyes='tired', sit=True, s=1.15, wag=.8 if m else 0, hy=.35 if m else 0)[0]
    if m: items += character(M(T(2.2, 1.7, .5), Ry(-.12)), ALF, dict(DOWN, lleg=-1.45, rleg=-1.45, jump=-1.45, mouth='grin', eyes='happy'), t)
    else: items += [box(M(T(2.2, 2.0, .7), Rx(-.9), S(1.5, .1, 1.1)), hexc('d8c8a0'), .1, .02)] * 0
    return dict(items=items, cam=fc(3.3, .4, sg, 40, 38, 7.0, .1), env=cosy(t), ov=[st('MINE', t, d * .74, bg=(40, 150, 80), size=150, y=280)] if sg > .74 else [], cap_y=1600)
def s_ball(t, d, G):
    sg = t / d; items = ground(hexc('eef2f8')) + [box(M(T(x, 1.3, -6), S(1.5, 2.6, .3)), hexc('9a7450'), 0, .05) for x in range(-14, 15, 2)] + [i for x in (-7.5, 7.5) for i in tree_pine(x, -10, 1.1, snow=True, star=False)] + building(0, -20, 14, 11, 6, hexc('a85a48'), seed=5) + snow(t, (0, 0, 0), 12, 14)
    k = min(1, sg / .34); bx = lerp(-1.4, 4.3, k); by = .45 + 5.2 * 4 * k * (1 - k) * .6 + (3.2 * (1 - k) if k < 1 else 0); bz = lerp(1.8, 2.8, k)
    look = sg > .36
    items += [ball(M(T(bx, by, bz), S(.95)), hexc('c8f03a'), .3)] + dg(M(T(-2.0, 0, .3), Ry(.1)), t, **DUKE, sit=True, s=1.5, wag=0, hy=.55 if .12 < sg < .7 else .3)[0]
    items += character(M(T(1.3, 0, .4), Ry(-.05)), dict(ALF, hat=('beanie', hexc('e8302a'), WHITE)), dict(DOWN, mouth='flat', eyes='look' if False else 'open', hyaw=.5 if .12 < sg < .5 else -.4 if sg > .74 else 0), t)
    return dict(items=items, cam=frame_cam([(-3.0, 0, .4), (3.7, 0, .4)], (0, .1, 1), fov=lerp(42, 39, ease(sg)), margin=1.0, height=7), env=day_env(), ov=[tag('CHRISTMAS MORNING', 250, size=70)] if sg < .5 else [st('NO', t, d * .62, size=170, y=290)] if sg > .62 else [], cap_y=1600)
def s_end(t, d, G):
    sg = t / d
    items = lounge_(t) + dg(M(T(-1.5, 0, .7), Ry(.1)), t, **dict(DUKE, grump=False), eyes='open', sit=True, s=1.5, wag=1, happy=True, hr=.1 * math.sin(t * 3), scarf=hexc('d42a2a'))[0] + character(M(T(1.3, 0, .9), Ry(-.08)), ALF, dict(larm=(1.35, -.0), rarm=(.1, .05), mouth='grin' if sg > .75 else 'open', talk=1 if sg < .75 else 0, eyes='open'), t)
    return dict(items=items, cam=fc(2.7, .8, sg, 40, 36, 7.2, .1), env=cosy(t), ov=[tag('WOULD YOUR DOG PICK YOU?', 260, dark=True, size=52)] if sg > .15 else [], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, dogs own the people. [flat] It's better, to be honest.", fn=s_hook, music=1.0, pad=.2, sfx=P((.02, 'whoosh', .4), (.42, 'boom', .6))),
    dict(say="[n] Dad gets two walks a day. [flat] He pulls.", fn=s_dad, music=1.0, pad=.35, sfx=P((.02, 'pop', .4), (.57, 'whoosh', .6))),
    dict(say="[n] Mr Hale bit the postman. [flat] So he's got the cone on.", fn=s_hale, music=1.0, pad=.3, sfx=P((.02, 'pop', .4), (.22, 'snap', .7), (.5, 'sad_trombone', .45))),
    dict(say="[n] Nan won't come in from the garden. [flat] They have to shake the biscuits.", fn=s_nan, music=1.0, pad=.25, sfx=P((.02, 'whoosh', .4), (.15, 'thud', .5), (.52, 'scratch', .35), (.64, 'scratch', .35), (.85, 'ding', .5))),
    dict(say="[up] Me? I'm Alfie. I'm ten. [n] I live at the rescue centre. [flat] Nobody's picked me. Seven Christmases.", fn=s_me, music=.85, pad=.25, sfx=P((.02, 'whoosh', .4), (.3, 'pop', .4), (.78, 'thud', .6))),
    dict(say="[n] That man can juggle. Picked. That lady can roll over. Picked. [flat] I can do, sit.", fn=s_sat, music=.95, pad=.45, sfx=P((.02, 'pop', .4), (.22, 'ding', .6), (.38, 'whoosh', .4), (.56, 'ding', .6), (.86, 'thud', .5))),
    dict(say="[n] Christmas Eve, there's only me left. [sad] They turn the lights off.", fn=s_alone, music=.5, pad=.4, sfx=P((.58, 'power_down', .6),)),
    dict(say="[drama] Then the door goes. [n] It's Duke. Oldest, grumpiest dog in town. [flat] He doesn't even like people.", fn=s_duke, music=.6, pad=.3, sfx=P((.02, 'door', .8), (.3, 'boom', .6), (.75, 'thud', .6))),
    dict(say="[fast] I give him my paw. I roll over. I fetch an actual stick. [flat] He looks at me like I'm a hoover.", fn=s_tricks, music=.95, pad=.4, sfx=P((.02, 'pop', .5), (.27, 'whoosh', .5), (.42, 'pop', .5), (.64, 'scratch', .5))),
    dict(say="[sad] So I stop. I just sit there. [drama] And he sits down next to me.", fn=s_stop, music=.4, pad=.6, sfx=P((.64, 'thud', .5),)),
    dict(say="[n] An hour. No tricks. Then he drops an old lead in my lap. It's got a name on it. Arthur. [sad] He had a person, once.", fn=s_lead, music=.45, pad=.6, sfx=P((.3, 'pop', .3), (.4, 'ding', .5))),
    dict(say="[n] So he takes me home. There's two chairs by the fire. [flat] That one's mine now.", fn=s_home, music=.8, pad=.4, sfx=P((.02, 'whoosh', .4), (.74, 'ding', .6))),
    dict(say="[n] In the morning, he throws me a ball. [flat] I'm not getting that.", fn=s_ball, music=1.0, pad=.5, sfx=P((.02, 'whoosh', .5), (.33, 'thud', .5), (.62, 'power_down', .35))),
    dict(say="[up] So. Would your dog pick you? [flat] Be honest.", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5), (.6, 'cheer', .3))),
]
