"""Short 163 — 'In this town, if you fall asleep after Christmas dinner, you don't wake up until next Christmas.' So nobody sits down, ever (dinner standing up). Uncle Gary has nodded off six Christmases in a row (still holding the same gravy); Mr Hale drinks nine coffees and stands on one leg; Grandad's been asleep for four Christmases (Nan just adds a new paper hat). Lyra (10) has never been sleepy after dinner, not once. This year Mum makes the biggest dinner in history: three turkeys, nine hundred roast potatoes, a pudding the size of a car. By two o'clock Dad's eyes are closing: Lyra bangs the pans, puts the dog on him, plays Nan's recorder. Nan goes, Mum goes, the whole street goes; Dad puts on the slow Christmas film. Everyone's asleep except Lyra. Then Grandad opens one eye: 'Has she gone? Your Nan. She makes me do the washing up.' He's been awake the whole time, four years. They eat the whole pudding. Next Christmas everyone wakes up, Grandad yawns, Nan hands him a tea towel. 'Who's asleep in your house right now?' ~75s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, lounge
from v17 import HALE
from v21 import GRANDAD, GARY
from v19 import pop
from v64 import tag, st, day_env
from v123 import arm, dg, SPOT
from v125 import mug
from v126 import street as street126
from v142 import zz
from v145 import fc
from v146 import crown
from v151 import screen
from v157 import tbl, food, stack

OUTFILE = 'Short 163 - Asleep Until Next Christmas.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 96; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1630; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'in twenty nineteen.': 'in 2019.', 'six Christmases': '6 Christmases', 'nine coffees.': '9 coffees.', 'four Christmases.': '4 Christmases.', "I'm ten.": "I'm 10.",
           'Three turkeys.': '3 turkeys.', 'Nine hundred': '900', 'two o\'clock,': '2 o\'clock,', 'Four years.': '4 years.'}
HIGHLIGHT = ['asleep', 'christmas.', 'sits', 'gary', 'gravy.', 'coffees.', 'leg.', 'grandad', 'hat.', 'lyra.', 'sleepy', 'biggest', 'turkeys.', 'potatoes.', 'car.',
             'closing.', 'pans.', 'dog', 'recorder.', 'street.', 'slow', 'except', 'eye.', 'gone?', 'washing', 'whole', 'years.', 'pudding.', 'towel.', 'right']

DAD0 = dict(DAD, glasses=None, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt']); NAN0 = dict(NAN, sleeve=NAN['shirt'])
GRAN = dict(GRANDAD, glasses=None, shirt=hexc('8a6a4a'), sleeve=hexc('8a6a4a'))
def hats(n): return lambda hd: [i for k in range(n) for i in [box(M(hd, T(0, 1.42 + .34 * k, 0), S(1.42 - .06 * k, .3, 1.42 - .06 * k)), hexc(('e8d040', 'd42a2a', '2e8b3a', '2e6ad0')[k % 4]), .1, .02)]]
GRANH = dict(GRAN, head_extra=hats(4))
LYRA = dict(skin=SKIN3, shirt=hexc('7a3ad0'), sleeve=hexc('7a3ad0'), stripe=WHITE, pants=hexc('2f3a4a'), hair=(hexc('1a1210'), 'bun'), scale=.8, seed=1631)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-.7)
SLEEP = dict(mouth='open', eyes='closed', hpitch=.35, larm=(.15, .1), rarm=(.15, .1))
AWAKE = dict(mouth='flat', eyes='open', larm=(.1, .05), rarm=(.1, .05))
def lenv(k=1.0): return env(INDOOR, sun_col=(.6 * k, .56 * k, .52 * k), amb_sky=(.62 * k, .56 * k, .5 * k), amb_gnd=(.34, .26, .2), lights=[((6, 2.5, -8), (1.2, .55, .2), 16), ((-8, 6, -4), (.9, .7, .4), 14), ((0, 6, 9), (.9 * k, .8 * k, .7 * k), 16)], shadow_center=(0, 2, 0), shadow_size=18)

# ---------- props ----------
def gravy(h): return [box(M(h, T(0, -.2, .55), S(.8, .4, .5)), WHITE, .1, .15), box(M(h, T(0, -.02, .55), S(.7, .04, .4)), hexc('6a3a18'), .2, 0), box(M(h, T(0, -.1, .95), S(.2, .14, .4)), WHITE, .1, .05)]
def mug_hand(h): return mug(M(h, T(0, -.3, 0)))
def pan(h): return [cyl(M(h, T(0, -.2, .9), Rx(1.57), S(1.1, .12, 1.1)), hexc('3a3a40'), .4), box(M(h, T(0, -.2, .35), S(.14, .14, .7)), hexc('1a1a1e'))]
def recorder(h): return [cyl(M(h, T(0, .1, .3), Rx(-.4), S(.12, .9, .12)), hexc('f0e0c0'), .2)]
def turkey(x, y, z, s=1.0):
    return [ball(M(T(x, y + .5 * s, z), S(1.5 * s, 1.0 * s, 1.2 * s)), hexc('c8823e'), .06), ball(M(T(x, y + .8 * s, z + .2 * s), S(1.0 * s, .6 * s, .8 * s)), hexc('dc9a52'), .08)] + \
           [box(M(T(x + q * .9 * s, y + .6 * s, z + .6 * s), Rx(-.5), S(.25 * s, .25 * s, .9 * s)), hexc('f2dcb0'), 0, .05) for q in (-1, 1)]
def pudding(x, y, z, s=1.0):
    return [ball(M(T(x, y + s, z), S(1.4 * s, 1.1 * s, 1.4 * s)), hexc('4a2a18'), .05), ball(M(T(x, y + 1.75 * s, z), S(1.25 * s, .45 * s, 1.25 * s)), hexc('f4f0e6'), .1),
            box(M(T(x, y + 2.25 * s, z), S(.12 * s, .4 * s, .12 * s)), hexc('2e8b3a')), ball(M(T(x + .15 * s, y + 2.3 * s, z), S(.15 * s)), hexc('d42a2a'), .3)]
def spuds(x, z, n=40, r=1.8, y=3.3):
    rr = random.Random(5); o = []
    for i in range(n):
        a = rr.uniform(0, 6.28); d = rr.uniform(0, r) ** .7; h = (r - d) * .6
        o.append(box(M(T(x + math.cos(a) * d * r * .6, y + h * rr.uniform(.3, 1), z + math.sin(a) * d * .7), Rz(a), S(.42, .34, .36)), hexc('e2a74a'), 0, .14))
    return o
def table_set(t, big=False):
    o = tbl(-4.5, 4.5, 3.4, 3.0)
    if not big:
        for x in (-3, -1, 1, 3): o += food(x, 3.4, 1.0)
        return o
    o += turkey(-3.0, 3.2, 3.4, 1.0) + turkey(-.4, 3.2, 3.6, 1.15) + turkey(2.3, 3.2, 3.3, .95) + spuds(.8, 4.4, 60, 2.2)
    return o
def chair(t, sty, pose, x=0.0, z=1.4, yaw=0.0, col='6a3a2a'): return arm(x, z - .2, col, yaw) + character(M(T(x, 0, z), Ry(yaw)), sty, dict(SIT, **pose), t)
def droop(t, k):
    """pose for someone falling asleep standing up; k 0..1"""
    return dict(mouth='flat' if k < .7 else 'open', eyes='tired' if k < .7 else 'closed', hpitch=.4 * k, lean=.1 * k, larm=(.1, .05), rarm=(.1, .05))
def street(t): return street126(t, night=False, n=10)
def slumped(x, z, sty, t, yaw=0.0): return character(M(T(x, 0, z), Ry(yaw), Rz(.18 if x > 0 else -.18)), sty, dict(SLEEP, jump=-.1), t)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d; items = lounge(t) + chair(t, GRANH, SLEEP, 0, 1.4)
    ov = [st('FALL ASLEEP AFTER DINNER?', t, .05, size=66, y=300, rot=-3)] + ([st('= ASLEEP TILL NEXT XMAS', t, d * .55, size=66, y=440, bg=(40, 120, 220))] if sg > .55 else []) + zz(t, 700, 760)
    return dict(items=items, cam=fc(1.5, 1.4, sg, 40, 33, 4.0, .1), env=lenv(), ov=ov, cap_y=1600)
def s_stand(t, d, G):
    sg = t / d; items = lounge(t) + table_set(t)
    for x, s in ((-3, DAD0), (-1, MUM0), (1, NAN0), (3, LYRA)):
        items += character(M(T(x, 0, 1.4)), s, dict(mouth='flat', eyes='wide', larm=(.9, .3), rarm=(.9, .3)), t)
    return dict(items=items, cam=frame_cam([(-3.5, 0, 1.4), (3.5, 0, 3.4)], (0, .25, 1), fov=lerp(42, 38, ease(sg)), margin=1.05, height=5.6), env=lenv(), ov=[st('NOBODY SITS DOWN', t, .1, size=88, y=300)] + ([tag('EVER.', 440, size=90)] if sg > .5 else []), cap_y=1600)
def s_gary(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge(t) + character(M(T(0, 0, 2.4)), GARY, dict(SLEEP if not b else dict(mouth='shock', eyes='wide'), larm=(.1, .05), rarm=(1.3, .2), rprop=gravy), t)
    ov = [tag('UNCLE GARY', 300, size=96), st('ASLEEP 6 CHRISTMASES', t, .2, size=76, y=440, bg=(40, 120, 220))] + ([st('SAME GRAVY', t, d * .5, size=100, y=590)] if b else zz(t, 700, 760))
    return dict(items=items, cam=fc(1.5, 2.4, sg, 40, 34, 4.6, .1), env=lenv(), ov=ov, cap_y=1600)
def s_hale(t, d, G):
    sg = t / d; items = street(t) + [i for k in range(9) for i in mug(M(T(-2.6 + (k % 3) * .7, .35 + (k // 3) * .7, 2.6)))]
    items += character(M(T(.6, .3 * abs(math.sin(t * 3)) * 0, 2.0)), HALE, dict(mouth='flat', eyes='wide', lleg=-1.2, larm=(1.4, .5), rarm=(1.3, .2), rprop=mug_hand, lean=.05 * math.sin(t * 4)), t)
    return dict(items=items, cam=fc(2.4, 2.0, sg, 40, 35, 4.8, .1), env=day_env(), ov=[tag('MR HALE', 300, size=100), st('9 COFFEES', t, .2, size=100, y=440, bg=(120, 70, 30))] + ([st('ONE LEG', t, d * .55, size=100, y=590)] if sg > .55 else []), cap_y=1600, shake=.03)
def s_gran(t, d, G):
    sg = t / d; n = 3 if sg < .55 else 4
    items = lounge(t) + chair(t, dict(GRAN, head_extra=hats(n)), SLEEP, 0, 1.4)
    items += character(M(T(2.8, 0, 2.2), Ry(-.6)), NAN0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.6, -.4) if sg > .45 else (.1, .05)), t)
    ov = [tag('GRANDAD', 300, size=100), st('ASLEEP 4 CHRISTMASES', t, .2, size=76, y=440, bg=(40, 120, 220))] + ([st('+1 HAT', t, d * .55, size=110, y=590, bg=(230, 180, 40))] if sg > .55 else []) + zz(t, 330, 820)
    return dict(items=items, cam=fc(2.4, 1.8, sg, 40, 35, 4.4, .1), env=lenv(), ov=ov, cap_y=1600)
def s_me(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.6)), LYRA, dict(mouth='grin', eyes='wide', larm=(.1, .05), rarm=(2.3, .4), jump=.25 * abs(math.sin(t * 5))), t)
    return dict(items=items, cam=fc(1.3, 2.6, sg, 40, 34, 3.8, .1), env=lenv(), ov=[tag('LYRA, 10', 300, size=100), st('NEVER SLEEPY. EVER.', t, d * .4, size=80, y=440, bg=(150, 70, 200))] if sg > .4 else [tag('LYRA, 10', 300, size=100)], cap_y=1600)
def s_mum(t, d, G):
    sg = t / d; items = lounge(t) + table_set(t, True) + character(M(T(-4.6, 0, 1.6), Ry(.35)), MUM0, dict(mouth='grin', eyes='happy', larm=(1.6, .5), rarm=(1.6, .5)), t)
    return dict(items=items, cam=frame_cam([(-4.8, 0, 1.6), (4.5, 0, 3.4)], (0, .3, 1), fov=lerp(42, 38, ease(sg)), margin=1.05, height=5.6), env=lenv(), ov=[st('BIGGEST DINNER IN HISTORY', t, .1, size=66, y=300, bg=(40, 150, 80))], cap_y=1600)
def s_food(t, d, G):
    sg = t / d; k = 0 if sg < .3 else (1 if sg < .6 else 2)
    items = lounge(t) + table_set(t, True) + pudding(6.4, 0, 3.0, 2.6 if k == 2 else .01) + ([box(M(T(5.8, .9, 6.4), S(3.0, 1.6, .1)), hexc('2e6ad0'), .1, .05)] * 0)
    lab = [st('3 TURKEYS', t, .05, size=100, y=300, bg=(200, 120, 40))] + ([st('900 ROAST POTATOES', t, d * .3, size=74, y=440, bg=(230, 180, 40))] if k >= 1 else []) + ([st('PUDDING = SIZE OF A CAR', t, d * .6, size=64, y=580, bg=(90, 50, 30))] if k >= 2 else [])
    return dict(items=items, cam=frame_cam([(-4.0, 0, 3.4), (8.6, 0, 3.0)], (0, .3, 1), fov=lerp(40, 37, ease(sg)), margin=.95, height=6.4), env=lenv(), ov=lab, cap_y=1600)
def s_dad(t, d, G):
    sg = t / d; items = lounge(t) + character(M(T(0, 0, 2.4)), DAD0, droop(t, ease(min(1, sg * 1.3))), t)
    return dict(items=items, cam=fc(1.4, 2.4, sg, 40, 32, 4.6, .1), env=lenv(), ov=[tag('2:00PM', 300, size=110, dark=True), st("DAD'S EYES ARE CLOSING", t, d * .3, size=70, y=440, bg=(40, 120, 220))] if sg > .3 else [tag('2:00PM', 300, size=110, dark=True)], cap_y=1600)
def s_wake(t, d, G):
    sg = t / d; ph = 0 if sg < .34 else (1 if sg < .66 else 2)
    items = lounge(t) + character(M(T(1.2, 0, 2.4), Ry(-.2)), DAD0, droop(t, .9 if ph == 1 else (1 - .5 * abs(math.sin(t * 6)) if ph == 0 else .6)), t)
    if ph == 0: items += character(M(T(-1.6, 0, 2.4), Ry(.4)), LYRA, dict(mouth='open', eyes='wide', larm=(1.5, .9 * math.sin(t * 14)), rarm=(1.5, -.9 * math.sin(t * 14)), lprop=pan, rprop=pan), t)
    elif ph == 1:
        items += character(M(T(-1.8, 0, 2.4), Ry(.4)), LYRA, dict(mouth='grin', eyes='wide', larm=(.1, .05), rarm=(1.2, .3)), t)
        items += dg(M(T(1.6, 1.5, 3.3), Ry(-.3)), t, **SPOT, s=.85, happy=True)[0]
    else: items += character(M(T(-1.6, 0, 2.4), Ry(.4)), LYRA, dict(mouth='open', eyes='closed', larm=(1.5, .3), rarm=(1.5, -.1), rprop=recorder, hpitch=-.1), t)
    lab = st(('BANG THE PANS', 'DOG ON DAD', "NAN'S RECORDER")[ph], t, d * (0, .34, .66)[ph], size=86, y=300, bg=((200, 40, 40), (40, 120, 220), (150, 70, 200))[ph])
    return dict(items=items, cam=fc(2.4, 2.4, sg, 40, 37, 4.6, .1), env=lenv(), ov=[lab], cap_y=1600, shake=.12 if ph == 0 else 0)
def s_street(t, d, G):
    sg = t / d; ph = 0 if sg < .3 else (1 if sg < .6 else 2)
    if ph < 2:
        items = lounge(t) + character(M(T(0, 0, 2.4)), (NAN0, MUM0)[ph], droop(t, ease(min(1, (sg - (0, .3)[ph]) / .25))), t)
        cm = fc(1.5, 2.4, sg, 40, 36, 4.6, .1); e = lenv()
    else:
        items = street(t); rr = random.Random(3)
        for i in range(7):
            x = -6 + i * 2; s = dict(skin=(SKIN, SKIN2, SKIN3)[i % 3], shirt=hexc(('d42a2a', '2e6ad0', '2e8b3a', 'e0a030', '7a3ad0', 'c8283a', '2bb5a5')[i]), pants=hexc('2f3a4a'), hair=(hexc('3a2a1a'), ('flat', 'spiky', 'long', 'curly')[i % 4]), seed=1640 + i)
            s['sleeve'] = s['shirt']; items += character(M(T(x, 0, 1.0 + (i % 2) * 1.2), Rz(.12 * (1 if i % 2 else -1))), s, dict(SLEEP, lean=.1), t)
        cm = frame_cam([(-6.5, 0, 1.0), (6.5, 0, 2.2)], (0, .15, 1), fov=40, margin=1.05, height=5.2); e = day_env()
    lab = st(('NAN: GONE', 'MUM: GONE', 'THE WHOLE STREET: GONE')[ph], t, d * (0, .3, .6)[ph], size=(100, 100, 66)[ph], y=300, bg=(40, 120, 220))
    return dict(items=items, cam=cm, env=e, ov=[lab] + (zz(t, 620, 760) if ph == 2 else []), cap_y=1600)
def s_film(t, d, G):
    sg = t / d; items = lounge(t) + screen(0, 3.4, -2.0, 4.6, 2.8, 'snooker', t) + [box(M(T(0, 1.0, -2.0), S(5.0, 2.0, 1.4)), hexc('5b3d29'), 0, .05)]
    items += character(M(T(-3.4, 0, 1.0), Ry(.4)), DAD0, dict(mouth='flat', eyes='tired', larm=(.1, .05), rarm=(1.2, .2)), t)
    return dict(items=items, cam=frame_cam([(-3.8, 0, 1.0), (2.6, 0, -2.0)], (.1, .2, 1), fov=lerp(42, 38, ease(sg)), margin=1.1, height=5.4), env=lenv(.8), ov=[st('THE SLOW FILM', t, .3, size=100, y=300, bg=(20, 20, 30))], cap_y=1600)
def s_all(t, d, G):
    sg = t / d; items = lounge(t) + chair(t, GRANH, SLEEP, -4.0, 1.4, .35) + chair(t, NAN0, SLEEP, 4.0, 1.4, -.35, '3a5a8a')
    items += slumped(-1.6, 2.4, DAD0, t, .2) + slumped(1.6, 2.4, MUM0, t, -.2)
    items += character(M(T(0, 0, 3.4)), LYRA, dict(mouth='flat', eyes='wide', larm=(.1, .05), rarm=(.1, .05), hyaw=.4 * math.sin(t * 2)), t)
    return dict(items=items, cam=frame_cam([(-5.6, 0, 1.4), (5.6, 0, 1.4), (0, 0, 3.4)], (0, .2, 1), fov=lerp(42, 38, ease(sg)), margin=1.02, height=5.0), env=lenv(.7), ov=[st('EVERYONE: ASLEEP', t, .1, size=86, y=300, bg=(40, 120, 220))] + ([tag('EXCEPT ME', 440, size=90)] if sg > .5 else []) + zz(t, 230, 900) + zz(t, 830, 900), cap_y=1600)
def s_eye(t, d, G):
    sg = t / d; b = sg > .45
    items = lounge(t) + chair(t, GRANH, dict(SLEEP, eyes='look', mouth='flat', hpitch=.1, hyaw=-.25) if b else SLEEP, 0, 1.4)
    return dict(items=items, cam=fc(1.0, 1.4, sg, 36, 26, 3.2, .1), env=lenv(.7), ov=([st('...', t, 0, size=120, y=300, bg=(20, 20, 30))] if not b else [st('ONE EYE OPENS', t, d * .45, size=90, y=300, bg=(230, 180, 40))]), cap_y=1600, vig=.5)
def s_gone(t, d, G):
    sg = t / d; items = lounge(t) + chair(t, GRANH, dict(mouth='open', eyes='look', larm=(.6, .4), rarm=(1.2, .2), hyaw=-.35, hpitch=.05), -1.0, 1.4, .3)
    items += character(M(T(2.0, 0, 2.6), Ry(-.5)), LYRA, dict(mouth='shock', eyes='wide', larm=(.1, .05), rarm=(.1, .05)), t)
    ov = [tag('"HAS SHE GONE?"', 300, size=80)] + ([st('SHE MAKES ME DO THE WASHING UP', t, d * .5, size=54, y=440, bg=(40, 120, 220))] if sg > .5 else [])
    return dict(items=items, cam=fc(2.2, 2.0, sg, 40, 35, 4.4, .1), env=lenv(.7), ov=ov, cap_y=1600)
def s_awake(t, d, G):
    sg = t / d; items = lounge(t) + chair(t, GRANH, dict(mouth='grin', eyes='happy', larm=(1.3, .4), rarm=(1.3, .4)), 0, 1.4)
    return dict(items=items, cam=fc(1.4, 1.4, sg, 40, 33, 4.2, .1), env=lenv(.7), ov=[st('AWAKE THE WHOLE TIME', t, .1, size=74, y=300, bg=(230, 180, 40))] + ([st('4 YEARS', t, d * .45, size=130, y=450)] if sg > .45 else []), cap_y=1600)
def s_pud(t, d, G):
    sg = t / d; s = lerp(1.8, .7, ease(sg)); items = lounge(t) + pudding(0, 0, 3.6, s)
    items += chair(t, GRAN, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, .3) if math.sin(t * 6) > 0 else (.8, .3)), -3.2, 2.0, .5)
    items += character(M(T(3.2, 0, 2.6), Ry(-.5)), LYRA, dict(mouth='grin', eyes='happy', larm=(.1, .05), rarm=(1.3, .3) if math.sin(t * 6 + 1) > 0 else (.8, .3)), t)
    return dict(items=items, cam=frame_cam([(-4.2, 0, 2.0), (4.0, 0, 2.6), (0, 0, 3.6)], (0, .2, 1), fov=lerp(42, 38, ease(sg)), margin=1.05, height=5.0), env=lenv(.7), ov=[st('THE WHOLE PUDDING', t, .1, size=86, y=300, bg=(90, 50, 30))] + ([tag('BEST CHRISTMAS EVER', 440, size=76)] if sg > .55 else []), cap_y=1600)
def s_next(t, d, G):
    sg = t / d; b = sg > .55
    items = lounge(t) + chair(t, GRAN, dict(mouth='open' if not b else 'shock', eyes='closed' if not b else 'wide', larm=(2.2, .5) if not b else (.1, .05), rarm=(2.2, .5) if not b else (1.3, .3), rprop=(lambda h: [box(M(h, T(0, -.6, .35), S(.9, 1.3, .1)), hexc('f4f0e6'), 0, .05), box(M(h, T(0, -.6, .41), S(.9, .2, .02)), hexc('d42a2a'))]) if b else None), -1.0, 1.4, .3)
    items += character(M(T(2.0, 0, 2.6), Ry(-.5)), NAN0, dict(mouth='smile', eyes='happy', larm=(.1, .05), rarm=(1.6, -.3)), t)
    ov = [tag('NEXT CHRISTMAS', 300, size=90, dark=True)] + ([st('*YAWN*', t, .2, size=110, y=440, bg=(150, 70, 200))] if not b else [st('A TEA TOWEL', t, d * .55, size=100, y=440, bg=(40, 120, 220))])
    return dict(items=items, cam=fc(2.2, 2.0, sg, 40, 35, 4.4, .1), env=lenv(), ov=ov, cap_y=1600)
def s_end(t, d, G):
    sg = t / d; items = lounge(t) + chair(t, DAD0, SLEEP, -2.2, 1.4, .3) + chair(t, GRAN, dict(SLEEP, eyes='look', mouth='smile'), 2.2, 1.4, -.3)
    return dict(items=items, cam=fc(3.6, 1.4, sg, 40, 36, 4.6, .1), env=lenv(.8), ov=[st("WHO'S ASLEEP IN YOUR HOUSE?", t, .1, size=64, y=300, bg=(40, 150, 80))] + zz(t, 300, 820), cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] In this town, if you fall asleep after Christmas dinner, [drama] you don't wake up until next Christmas.", fn=s_hook, music=.9, pad=.15, sfx=P((.02, 'whoosh', .4), (.55, 'boom', .5))),
    dict(say="[flat] So nobody sits down. Ever.", fn=s_stand, music=1.0, pad=.1, sfx=P((.1, 'thud', .5),)),
    dict(say="[n] Uncle Gary has nodded off six Christmases in a row. [flat] Still holding the same gravy.", fn=s_gary, music=1.0, pad=.1, sfx=P((.5, 'pop', .5),)),
    dict(say="[n] Mr Hale drinks nine coffees. [flat] And stands on one leg.", fn=s_hale, music=1.0, pad=.1, sfx=P((.2, 'ding', .4), (.55, 'pop', .4))),
    dict(say="[n] Grandad's been asleep for four Christmases. [flat] Nan just adds a new paper hat.", fn=s_gran, music=1.0, pad=.1, sfx=P((.55, 'pop', .6),)),
    dict(say="[n] Me? I'm Lyra. I'm ten. [n] The only one in town who's never been sleepy after dinner. [flat] Not once.", fn=s_me, music=1.0, pad=.15, sfx=P((.4, 'ding', .4),)),
    dict(say="[n] But this year, Mum makes the biggest Christmas dinner in history.", fn=s_mum, music=1.0, pad=.1, sfx=P((.1, 'riser', .4),)),
    dict(say="[n] Three turkeys. Nine hundred roast potatoes. [drama] A pudding the size of a car.", fn=s_food, music=1.0, pad=.1, sfx=P((.05, 'pop', .5), (.3, 'pop', .5), (.6, 'boom', .5))),
    dict(say="[n] By two o'clock, Dad's eyes are closing.", fn=s_dad, music=.8, pad=.1, sfx=P((.3, 'power_down', .4),)),
    dict(say="[up] I bang the pans. I put the dog on him. I play Nan's recorder.", fn=s_wake, music=1.0, pad=.1, sfx=P((.05, 'thud', .7), (.15, 'thud', .7), (.34, 'pop', .5), (.66, 'scratch', .4))),
    dict(say="[n] Then Nan goes. Then Mum. [drama] Then the whole street.", fn=s_street, music=.8, pad=.1, sfx=P((.2, 'power_down', .4), (.5, 'power_down', .4), (.62, 'boom', .5))),
    dict(say="[flat] Then Dad puts on the Christmas film. The slow one.", fn=s_film, music=.5, pad=.1, sfx=P((.3, 'notif', .3),)),
    dict(say="[drama] Everyone's asleep. Except me.", fn=s_all, music=.4, pad=.2, sfx=P((.5, 'ding', .3),)),
    dict(say="[whisper] Then Grandad opens one eye.", fn=s_eye, music=.2, pad=.2, sfx=P((.45, 'snap', .5),)),
    dict(say="[whisper] Has she gone? Your Nan. [n] She makes me do the washing up.", fn=s_gone, music=.4, pad=.1, sfx=P((.5, 'scratch', .4),)),
    dict(say="[flat] He's been awake the whole time. [drama] Four years.", fn=s_awake, music=.9, pad=.1, sfx=P((.45, 'boom', .6),)),
    dict(say="[n] So me and Grandad eat the whole pudding. [up] Best Christmas ever.", fn=s_pud, music=1.1, pad=.1, sfx=P((.1, 'cheer', .4),)),
    dict(say="[n] Next Christmas, everyone wakes up. Grandad yawns. [flat] Nan hands him a tea towel.", fn=s_next, music=1.0, pad=.1, sfx=P((.55, 'sad_trombone', .4),)),
    dict(say="[q] Who's asleep in your house right now?", fn=s_end, music=1.0, pad=.3, sfx=P((.1, 'ding', .4),)),
]
