"""Short 160 — 'In this town, batteries are money.' Dad's saving up for a car (he keeps it in a sock); Nan pays the milkman in double As (he bites them to check they're real); Mr Hale gets paid one nine-volt a month (he licks it to check: ow). The richest man in town is Grandad: it's all in his ear (his hearing aid battery is worth a thousand double As). Zeb (10): poorest family in town, the telly runs on a hamster. Christmas morning he gets a robot: batteries not included. It needs four, more than the whole street has. He sells his bike (one), does Nan's shopping till June (two); Dad opens his sock: empty, he spent it all on the robot. Three batteries, the robot just twitches. Then Grandad turns his hearing aid off, takes out the battery and gives it to him. The robot stands up: 'Merry Christmas.' Grandad can't hear it; he cries anyway, he can see Zeb's face. Now the robot does Grandad's hearing: it repeats everything Nan says, louder (she's not happy). 'What would you pay with?' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE
from v19 import pop
from v64 import tag, st, day_env
from v64 import street as street64
from v62 import hamster
from v104 import bike
from v101 import OLD
from v123 import arm
from v145 import fc
from v151 import screen

OUTFILE = 'Short 160 - Batteries Are Money.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 90; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1600; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {"I'm ten.": "I'm 10.", 'one nine volt': 'one 9 volt', 'a thousand double As.': '1,000 double As.', 'needs four.': 'needs 4.'}
HIGHLIGHT = ['batteries', 'money.', 'car.', 'sock.', 'milkman', 'bites', 'real.', 'volt', 'licks', 'ow.', 'richest', 'ear.', 'grandad', 'zeb.', 'poorest', 'hamster.',
             'robot.', 'included.', 'four.', 'bike.', 'battery.', 'june.', 'empty.', 'twitched.', 'hearing', 'aid', 'merry', 'christmas.', 'face.', 'louder.', 'happy.', 'pay']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(OLD, shirt=hexc('8a6a4a'), sleeve=hexc('8a6a4a'), seed=1601)
ZEB = dict(skin=SKIN3, shirt=hexc('2e6ad0'), sleeve=hexc('2e6ad0'), stripe=hexc('ffd23a'), pants=hexc('3a3a44'), hair=(hexc('1a1210'), 'spiky'), scale=.8, seed=1602)
MILK = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, pants=hexc('2f3a4a'), hat=('cap', WHITE), hair=(hexc('5c3317'), 'flat'), seed=1603)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
GOLD = hexc('e8b830')
def lenv(): return env(INDOOR, sun_col=(.6, .56, .52), amb_sky=(.62, .56, .5), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9, .8, .7), 16)], shadow_center=(0, 2, 0), shadow_size=18)

# ---------- props ----------
def aa(m, s=1.0):
    return [cyl(M(m, S(.36 * s, 1.0 * s, .36 * s)), hexc('1a1a1e'), .2), cyl(M(m, T(0, .32 * s, 0), S(.37 * s, .36 * s, .37 * s)), hexc('d87a20'), .3), cyl(M(m, T(0, .55 * s, 0), S(.14 * s, .1 * s, .14 * s)), hexc('c8c8cc'), .4)]
def nine(m): return [box(M(m, S(.7, 1.0, .4)), hexc('1a1a1e'), .1, .05), box(M(m, T(0, .2, .21), S(.6, .3, .02)), GOLD, .3, 0)] + [cyl(M(m, T(q * .17, .58, 0), S(.16, .16, .16)), hexc('c8c8cc'), .4) for q in (-1, 1)]
def aa_hand(h): return aa(M(h, T(0, -.3, .45), Rx(1.57)), .9)
def nine_hand(h): return nine(M(h, T(0, -.2, .5)))
def sock(m, full=True):
    o = [box(M(m, S(.8, 1.4 if full else 1.0, .7 if full else .25)), hexc('d42a2a'), 0, .3), box(M(m, T(0, .8 if full else .55, 0), S(.86, .3, .76 if full else .3)), WHITE, 0, .1)]
    if full: o += aa(M(m, T(-.15, 1.05, 0), Rz(.3)), .8) + aa(M(m, T(.2, 1.0, .1), Rz(-.2)), .8)
    return o
def sock_hand(full): return lambda h: sock(M(h, T(0, -.6, .5)), full)
def toy(m, t, on=0.0, walk=0.0, twitch=0.0):
    """toy robot, ~2 tall. on: eyes glow; walk: leg swing; twitch: jerky shake"""
    g = hexc('9aa4b4'); j = .08 * math.sin(t * 40) * twitch; sw = .5 * math.sin(t * 8) * walk
    m = M(m, T(j, 0, 0), Rz(j))
    o = []
    for q in (-1, 1): o += [box(M(m, T(q * .3, .5, 0), Rx(q * sw), T(0, -.1, 0), S(.3, .8, .35)), hexc('6a7484'), .2, .05)]
    o += [box(M(m, T(0, 1.25, 0), S(1.0, .9, .6)), g, .3, .1), box(M(m, T(0, 1.3, .31), S(.5, .3, .02)), hexc('d42a2a'), .4 + .6 * on, 0)]
    o += [box(M(m, T(q * .62, 1.3, 0), Rz(q * (.3 + .6 * on * abs(math.sin(t * 4)))), T(0, -.3, 0), S(.22, .7, .25)), hexc('6a7484'), .2, .05) for q in (-1, 1)]
    o += [box(M(m, T(0, 2.0, 0), S(.8, .6, .6)), g, .3, .12), cyl(M(m, T(0, 2.45, 0), S(.06, .4, .06)), hexc('6a7484')), ball(M(m, T(0, 2.7, 0), S(.16)), hexc('ff3030'), .3 + .7 * on)]
    eye = (.3, 1.0, .4) if on > .3 else (.15, .15, .18)
    return o + [ball(M(m, T(q * .18, 2.05, .3), S(.16, .16, .06)), eye, 1.0 if on > .3 else 0) for q in (-1, 1)]
def robobox(h): return [box(M(h, T(0, -.4, .7), S(1.6, 1.8, .8)), hexc('d42a2a'), .1, .05), box(M(h, T(0, -.25, 1.11), S(1.0, 1.0, .02)), hexc('ffd23a'), .2, 0)]
def bags(h): return [box(M(h, T(0, -.6, .2), S(.9, 1.0, .6)), hexc('f0e8d8'), 0, .1), box(M(h, T(.1, -.05, .25), S(.3, .4, .3)), hexc('5aa83e'))]
def wheel(x, z, t):
    o = [cyl(M(T(x, 1.3, z), Rx(1.57), S(2.4, .7, 2.4)), hexc('c0c4cc'), .2), cyl(M(T(x, 1.3, z + .02), Rx(1.57), S(2.0, .72, 2.0)), hexc('e8eef6'), .1)]
    return o + hamster(x, z + .1, 1.57, t, carry=False, s=.55) + [box(M(T(x, .3, z), S(.3, .6, .3)), hexc('8a8a90'))]
def aid(x, y, z, glow=1.0): return [ball(M(T(x, y, z), S(.32, .4, .3)), hexc('e8c8a0'), .1), ball(M(T(x, y, z), S(.5)), GOLD, .6 * glow)] if glow else [ball(M(T(x, y, z), S(.32, .4, .3)), hexc('e8c8a0'), .1)]
def gran_chair(t, pose, x=0.0, z=1.4, yaw=0.0, glow=1.0):
    o = arm(x, z - .2, '6a3a2a', yaw) + character(M(T(x, 0, z), Ry(yaw)), GRAN, dict(SIT, **pose), t)
    return o + (aid(x + .72 * math.cos(yaw), 3.9, z - .72 * math.sin(yaw), glow) if glow is not None else [])
def rain(t, n=26):
    r = random.Random(4); o = []
    for i in range(n):
        x = r.uniform(-7, 7); z = r.uniform(-4, 4); y = 14 - ((t * r.uniform(3, 6) + r.uniform(0, 14)) % 14)
        o += aa(M(T(x, y, z), Rz(t * 3 + i), Rx(i)), 1.1)
    return o
def street(t): return street64(t, 30)
def coins(n, tot=4, y=430):
    s = '  '.join(['[AA]' if i < n else '[  ]' for i in range(tot)])
    return (ui.stamp(s, bg=(20, 20, 30), fg=(255, 210, 60), size=70, rot=0), 540, y)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = street(t) + rain(t)
    for i, (x, s) in enumerate(((-2.4, MILK), (2.4, NAN0))):
        items += character(M(T(x, 0, 1.6), Ry(-.4 if x > 0 else .4)), s, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, -.2), rprop=aa_hand), t)
    return dict(items=items, cam=fc(2.8, 1.6, sg, 42, 37, 4.8, .1), env=day_env(), ov=[st('BATTERIES', t, .05, size=120, y=300, rot=-3)] + ([st('= MONEY', t, d * .45, size=110, y=450, bg=(230, 180, 40))] if sg > .45 else []), cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.4)), DAD0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.6, .3), rprop=sock_hand(True)), t)
    return dict(items=items, cam=fc(1.6, 2.4, sg, 40, 36, 4.6, .1), env=lenv(), ov=[tag('DAD', 300, size=100), st('SAVING FOR A CAR', t, .3, size=76, y=440, bg=(40, 120, 220))] + ([st('IN A SOCK', t, d * .6, size=96, y=580)] if sg > .6 else []), cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .5; items = street(t)
    items += character(M(T(-2.0, 0, 1.6), Ry(.6)), NAN0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.3, .2) if not b else (.1, .05), rprop=aa_hand if not b else None), t)
    items += character(M(T(2.0, 0, 1.6), Ry(-.6)), MILK, dict(mouth='flat', eyes='look', larm=(.1, .05), rarm=(1.95, -.3) if b else (1.2, .2), rprop=aa_hand if b else None, hyaw=-.2), t)
    items += [box(M(T(4.6, 1.0, 2.2), S(1.6, 2.0, .9)), WHITE, .1, .1)] + [cyl(M(T(4.2 + .4 * i, 2.4, 2.2), S(.3, .9, .3)), WHITE, .3) for i in range(3)]
    return dict(items=items, cam=fc(2.6, 1.6, sg, 40, 36, 4.8, .1), env=day_env(), ov=[tag('NAN PAYS THE MILKMAN', 300, size=66), st('IN DOUBLE As', t, .3, size=90, y=440, bg=(230, 180, 40))] + ([st('*BITE*', t, d * .55, size=100, y=580)] if b else []), cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; b = sg > .62
    items = street(t) + character(M(T(0, 0, 2.0)), HALE, dict(mouth='shock' if b else 'open', eyes='wide' if b else 'closed', larm=(.1, .05), rarm=(1.95, -.3) if not b else (1.4, .5), rprop=nine_hand, hpitch=-.1), t)
    ov = [tag('MR HALE', 300, size=100), st('PAID: 1 x 9 VOLT A MONTH', t, .2, size=60, y=440, bg=(20, 20, 30))] + ([st('OW.', t, d * .62, size=150, y=600, bg=(230, 180, 40))] if b else [])
    return dict(items=items, cam=fc(1.5, 2.0, sg, 40, 34, 4.8, .1), env=day_env(), ov=ov, cap_y=1600, shake=.08 if b and sg < .8 else 0, flash=.4 if .62 < sg < .67 else 0, flash_col=(1, 1, .6))
def s_gran(t, d, G):
    sg = t / d; items = lounge(t) + gran_chair(t, dict(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(.6, .3), hyaw=-.35), glow=.6 + .4 * abs(math.sin(t * 3)))
    return dict(items=items, cam=fc(1.4, 1.4, sg, 38, 32, 4.0, .1), env=lenv(), ov=[st('RICHEST MAN IN TOWN', t, .05, size=72, y=300, bg=(230, 180, 40))] + ([tag("IT'S ALL IN HIS EAR", 440, size=74)] if sg > .3 else []) + ([st('= 1,000 DOUBLE As', t, d * .62, size=76, y=580, bg=(20, 20, 30))] if sg > .62 else []), cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = lounge(t) + screen(1.8, 3.0, -.4, 3.4, 2.2, 'cartoon', t) + [box(M(T(1.8, .9, -.4), S(4.0, 1.8, 1.4)), hexc('5b3d29'), 0, .05)] + wheel(4.4, .4, t)
    items += character(M(T(-1.0, 0, 1.8), Ry(.25)), ZEB, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=frame_cam([(-1.8, 0, 1.8), (5.0, 0, .4)], (.05, .1, 1), fov=lerp(42, 38, ease(sg)), margin=1.05, height=5.2), env=lenv(), ov=[tag('ZEB, 10', 300, size=100), st('POOREST FAMILY IN TOWN', t, .3, size=64, y=440, bg=(40, 120, 220))] + ([st('TELLY: 1 HAMSTER', t, d * .62, size=80, y=580)] if sg > .62 else []), cap_y=1600)
def s_robot(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.4)), ZEB, dict(mouth='grin', eyes='happy', larm=(1.3, .3), rarm=(1.3, .3), rprop=robobox, jump=.3 * abs(math.sin(t * 5)) if sg < .5 else 0), t)
    return dict(items=items, cam=fc(1.5, 2.4, sg, 40, 34, 4.0, .1), env=lenv(), ov=[st('CHRISTMAS MORNING', t, .05, size=78, y=300, bg=(40, 150, 80))] + ([st('BATTERIES NOT INCLUDED', t, d * .5, size=64, y=440, bg=(20, 20, 30))] if sg > .5 else []), cap_y=1600)
def s_four(t, d, G):
    sg = t / d; items = lounge(t) + toy(M(T(0, 0, 3.0), S(1.3)), t)
    items += character(M(T(-2.4, 0, 2.2), Ry(.5)), ZEB, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.8, 2.6, sg, 40, 36, 3.6, .1), env=lenv(), ov=[tag('IT NEEDS 4', 300, size=100), coins(0)] + ([st('MORE THAN OUR WHOLE STREET', t, d * .45, size=58, y=580)] if sg > .45 else []), cap_y=1600)
def s_sell(t, d, G):
    sg = t / d; b = sg > .5; items = street(t)
    if not b: items += character(M(T(-1.2, 0, 1.8), Ry(.3)), ZEB, dict(mouth='sad', eyes='tired', larm=(.1, .05), rarm=(1.1, .3)), t) + bike(M(T(1.4, 0, 1.8), Ry(.2)), 'd42a2a')
    else:
        items += character(M(T(-1.4, 0, 1.8), Ry(.3)), ZEB, dict(mouth='flat', eyes='tired', larm=(.3, .2), rarm=(.3, .2), lprop=bags, rprop=bags, walk=.6), t)
        items += character(M(T(1.6, 0, 1.6), Ry(-.4)), NAN0, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.4, .4)), t)
    ov = [st('SOLD MY BIKE', t, .05, size=90, y=300, bg=(200, 40, 40)) if not b else st("NAN'S SHOPPING TILL JUNE", t, d * .5, size=62, y=300, bg=(40, 120, 220)), coins(1 if not b else 2)]
    return dict(items=items, cam=fc(2.2, 1.8, sg, 40, 36, 4.4, .1), env=day_env(), ov=ov, cap_y=1600)
def s_sock(t, d, G):
    sg = t / d; b = sg > .4; items = lounge(t) + character(M(T(0, 0, 2.4)), DAD0, dict(mouth='sad' if b else 'smile', eyes='tired' if b else 'happy', larm=(.1, .05), rarm=(1.6, .3), rprop=sock_hand(not b), hpitch=.2 if b else 0), t)
    items += character(M(T(-2.6, 0, 2.6), Ry(.6)), ZEB, dict(mouth='flat', eyes='wide' if b else 'happy', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(2.2, 2.4, sg, 40, 36, 4.6, .1), env=lenv(), ov=[tag("DAD'S SOCK", 300, size=96)] + ([st('EMPTY', t, d * .4, size=130, y=440, bg=(20, 20, 30))] if b else []) + ([tag('HE SPENT IT ON THE ROBOT', 590, size=56)] if sg > .7 else []), cap_y=1600)
def s_twitch(t, d, G):
    sg = t / d; items = lounge(t) + toy(M(T(0, 0, 3.0), S(1.3)), t, on=.2 * abs(math.sin(t * 7)), twitch=1.0 if (t * 2) % 1 < .3 else 0)
    items += character(M(T(-2.4, 0, 2.2), Ry(.5)), ZEB, dict(mouth='sad', eyes='tired', larm=(.1, .05), rarm=(.1, .05)), t)
    return dict(items=items, cam=fc(1.8, 2.6, sg, 40, 36, 3.6, .1), env=lenv(), ov=[tag('3 BATTERIES', 300, size=100), coins(3)] + ([st('*TWITCH*', t, d * .5, size=90, y=580, bg=(40, 120, 220))] if sg > .5 else []), cap_y=1600)
def s_aid(t, d, G):
    sg = t / d; k = min(1, sg / .45); off = sg > .25
    items = lounge(t) + gran_chair(t, dict(mouth='smile', eyes='happy', larm=(.6, .3), rarm=(lerp(2.6, 1.2, ease(k)), lerp(-.3, -.2, k)), hyaw=.3, rprop=(lambda h: [ball(M(h, T(0, -.25, .3), S(.3)), GOLD, .9)]) if off else None), glow=0 if off else 1.0, yaw=.3)
    items += character(M(T(2.4, 0, 2.6), Ry(-.7)), ZEB, dict(mouth='shock' if sg > .55 else 'flat', eyes='wide', larm=(.1, .05), rarm=(1.2, .2) if sg > .6 else (.1, .05)), t)
    return dict(items=items, cam=fc(2.0, 1.8, sg, 40, 36, 4.4, .1), env=lenv(), ov=[st('HEARING AID: OFF', t, .1, size=80, y=300, bg=(20, 20, 30))] + ([tag('HE GAVE IT TO ME', 440, size=80)] if sg > .6 else []), cap_y=1600)
def s_walk(t, d, G):
    sg = t / d; b = sg > .45; x = lerp(-.6, .8, sg)
    items = lounge(t) + toy(M(T(x, 0, 2.6), Ry(.5), S(1.4)), t, on=1.0, walk=1.0)
    items += gran_chair(t, dict(mouth='grin', eyes='closed' if b else 'happy', larm=(.6, .3), rarm=(.6, .3), hyaw=.25), x=-2.2, z=1.2, yaw=.5, glow=0)
    items += character(M(T(2.6, 0, 1.8), Ry(-.6)), ZEB, dict(mouth='grin', eyes='happy', larm=(2.4, .5), rarm=(2.4, .5)), t)
    if b: items += [ball(M(T(-2.2 + q * .4 + .3, 4.0 - .9 * ((t * 1.3 + i * .33) % 1), 1.75), S(.14, .2, .14)), hexc('7ac0ff'), .6) for q in (-1, 1) for i in range(3)]
    ov = [(ui.stamp('"MERRY CHRISTMAS"', bg=(40, 150, 80), fg=(255, 255, 255), size=80, rot=0), 540, 300, 1.0, pop(t, .1)), coins(4)] + ([tag("GRANDAD CAN'T HEAR IT", 580, size=64)] if b else [])
    return dict(items=items, cam=frame_cam([(-3.0, 0, 1.2), (3.4, 0, 1.8)], (.05, .1, 1), fov=lerp(42, 38, ease(sg)), margin=1.05, height=5.4), env=lenv(), ov=ov, cap_y=1600)
def s_now(t, d, G):
    sg = t / d; b = sg > .4
    items = lounge(t) + gran_chair(t, dict(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(.6, .3)), x=-1.6, z=1.2, yaw=.2, glow=0) + toy(M(T(.4, 0, 2.4), Ry(-.2), S(1.4)), t, on=1.0)
    items += character(M(T(2.6, 0, 1.6), Ry(-.6)), NAN0, dict(mouth='open' if not b else 'flat', talk=1 if not b else 0, eyes='happy' if not b else 'tired', larm=(.1, .05), rarm=(.1, .05) if not b else (1.4, -.6)), t)
    q = [(ui.stamp('"put the kettle on"', bg=(255, 252, 235), fg=(20, 20, 20), size=54, rot=0), 540, 300)]
    if b: q += [(ui.stamp('"PUT THE KETTLE ON!!"', bg=(200, 40, 40), fg=(255, 255, 255), size=74, rot=-3), 540, 440, 1.0, pop(t, d * .4) * (1 + .04 * math.sin(t * 30)))]
    if sg > .75: q += [tag('NAN: NOT HAPPY', 590, size=70, dark=True)]
    return dict(items=items, cam=fc(2.4, 1.6, sg, 40, 36, 4.0, .1), env=lenv(), ov=q, cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = lounge(t) + gran_chair(t, dict(mouth='grin', eyes='happy', larm=(.6, .3), rarm=(.6, .3)), x=-1.4, z=1.2, yaw=.2, glow=0) + toy(M(T(.6, 0, 2.6), Ry(-.2), S(1.4)), t, on=1.0, walk=.3)
    items += character(M(T(2.4, 0, 1.8), Ry(-.4)), ZEB, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.5, .4)), t)
    return dict(items=items, cam=fc(2.2, 1.6, sg, 40, 37, 4.0, .1), env=lenv(), ov=[tag('WHAT WOULD YOU', 280, size=84, dark=True), tag('PAY WITH?', 390, size=84, dark=True)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, batteries are money.", fn=s_hook, music=1.0, pad=.35, sfx=P((.02, 'whoosh', .4), (.45, 'cash', .6))),
    dict(say="[n] Dad's saving up for a car. [flat] He keeps it in a sock.", fn=s_dad, music=1.0, pad=.3, sfx=P((.6, 'pop', .4),)),
    dict(say="[n] Nan pays the milkman in double As. [flat] He bites them to check they're real.", fn=s_nan, music=1.0, pad=.3, sfx=P((.3, 'cash', .4), (.55, 'snap', .5))),
    dict(say="[n] Mr Hale gets paid one nine volt a month. [flat] He licks it to check. [punch] Ow.", fn=s_hale, music=1.0, pad=.3, sfx=P((.62, 'buzz', .6),)),
    dict(say="[n] The richest man in town is Grandad. [flat] It's all in his ear. [n] His hearing aid battery is worth a thousand double As.", fn=s_gran, music=1.0, pad=.35, sfx=P((.05, 'ding', .4), (.62, 'cash', .5))),
    dict(say="[up] Me? I'm Zeb. I'm ten. [flat] We're the poorest family in town. Our telly runs on a hamster.", fn=s_me, music=.8, pad=.35, sfx=P((.02, 'pop', .4), (.62, 'sad_trombone', .3))),
    dict(say="[drama] But on Christmas morning, I got a robot. [flat] Batteries not included.", fn=s_robot, music=.9, pad=.3, sfx=P((.05, 'cheer', .4), (.5, 'thud', .6))),
    dict(say="[n] It needs four. [flat] That's more than our whole street has.", fn=s_four, music=.6, pad=.3, sfx=P((.45, 'power_down', .4),)),
    dict(say="[n] I sold my bike. One battery. [n] I did Nan's shopping till June. Two.", fn=s_sell, music=.8, pad=.3, sfx=P((.3, 'cash', .5), (.8, 'cash', .5))),
    dict(say="[n] Then Dad opened his sock. [sad] It was empty. [flat] He'd spent it all on the robot.", fn=s_sock, music=.5, pad=.4, sfx=P((.4, 'sad_trombone', .3),)),
    dict(say="[flat] Three batteries. [n] The robot just twitched.", fn=s_twitch, music=.4, pad=.35, sfx=P((.5, 'buzz', .4),)),
    dict(say="[drama] Then Grandad turned his hearing aid off. [n] He took out the battery. And gave it to me.", fn=s_aid, music=.5, pad=.4, sfx=P((.2, 'power_down', .4), (.6, 'ding', .4))),
    dict(say="[n] The robot stood up and said, Merry Christmas. [flat] Grandad couldn't hear it. [sad] He cried anyway. He could see my face.", fn=s_walk, music=1.0, pad=.45, sfx=P((.05, 'riser', .4), (.3, 'cheer', .3))),
    dict(say="[n] Now the robot does Grandad's hearing. [flat] It repeats everything Nan says. Louder. [n] She's not happy.", fn=s_now, music=1.0, pad=.35, sfx=P((.4, 'boom', .4),)),
    dict(say="[q] What would you pay with? Tell me in the comments.", fn=s_end, music=1.0, pad=1.2, sfx=P((.02, 'pop', .5),)),
]
