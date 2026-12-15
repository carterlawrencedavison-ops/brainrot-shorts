"""Short 65 — 'In this town, every dog can talk. But only to say what they really think of you.' The postman has been insulted by every dog on his round (112); the dog show is the dogs judging the owners; Mr Patel's poodle has reviewed every restaurant in town (one star, all of them). Ava's dog Biscuit has never said a word in eleven years; the vet says he's fine, next door's dog says he's broken. Town Christmas dog show: every dog roasts its owner (a man cries, a woman moves house). Biscuit's turn: silence, then the whole hall laughs. Then Biscuit speaks for the first time: 'That's Ava. She's the best human in this town.' The hall goes quiet. 'Also, she eats my biscuits.' They win. He hasn't said a word since; he didn't need to. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import lounge, lounge_env, bedroom, MUM, DAD
from v19 import pop
from v64 import bub, tag, st, folk, street, day_env, top

OUTFILE = 'Short 65 - Dogs Say What They Think.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 92; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 650; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'a hundred and twelve.': '112.', 'Eleven years.': '11 years.', 'eleven years,': '11 years,', 'One star.': '1 star.'}
HIGHLIGHT = ['dog', 'think', 'biscuit', 'biscuit.', 'ava.', 'broken.', 'silence.', 'laughs.', 'speaks.', 'best', 'human', 'biscuits.', 'win.', 'star.', 'you?']

AVA = dict(skin=SKIN, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('2b2f3a'), hair=(hexc('c0392b'), 'long'), scale=0.8, seed=651)
POSTIE = dict(skin=SKIN2, shirt=hexc('d42a2a'), sleeve=hexc('d42a2a'), pants=hexc('2b2f3a'), hair=(hexc('3a2a1d'), 'flat'), hat=('cap', hexc('d42a2a')), seed=652)
PATEL = dict(skin=SKIN3, shirt=hexc('3a6ec8'), sleeve=hexc('3a6ec8'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'flat'), glasses=hexc('222222'), seed=653)

def pup(root, t, c=hexc('c98b4a'), dk=hexc('8a5a2b'), muzzle=hexc('e8c08a'), wag=1.0, mouth=0.0, fluffy=False, s=1.0):
    """recoloured dog (v3 shape) that can open its mouth to talk"""
    root = M(root, S(s))
    out = [box(M(root, T(0, 1.3, 0), S(1.3, 1.1, 2.4)), c, 0, 0.2)]
    for sx in (-0.4, 0.4):
        for sz in (-0.8, 0.8):
            out.append(box(M(root, T(sx, 0.4, sz), S(0.38, 0.8, 0.38)), c))
    hd = M(root, T(0, 2.1, 1.35))
    out.append(box(M(hd, S(1.1, 1.0, 1.0)), c, 0, 0.2))
    out.append(box(M(hd, T(0, -0.15 - 0.12 * mouth, 0.6), S(0.6, 0.45, 0.4)), muzzle))
    if mouth > 0.05:
        out.append(box(M(hd, T(0, -0.32, 0.79), S(0.4, 0.22 * mouth, 0.05)), hexc('5a1a1a'), 0, 0))
    out.append(box(M(hd, T(0, 0.0, 0.82), S(0.25, 0.18, 0.06)), BLACK, 0, 0))
    for sd in (-1, 1):
        out.append(box(M(hd, T(0.5 * sd, 0.3, -0.05), Rz(0.25 * sd), S(0.25, 0.7, 0.5)), dk))
        out.append(box(M(hd, T(0.25 * sd, 0.2, 0.51), S(0.14, 0.2, 0.04)), BLACK, 0, 0))
    if fluffy:
        out.append(ball(M(hd, T(0, 0.65, -0.1), S(0.9, 0.6, 0.8)), c))
        out.append(ball(M(root, T(0, 1.9, -1.3), S(0.6)), c))
    out.append(box(M(root, T(0, 1.75, -1.3), Rx(-0.7), Rz(math.sin(t * 14) * 0.6 * wag), T(0, 0.35, 0), S(0.22, 0.8, 0.22)), c))
    return out

def talk(t): return 0.5 + 0.5 * abs(math.sin(t * 11))
BISCUIT = dict(c=hexc('d8c8a8'), dk=hexc('a08a6a'), muzzle=hexc('f2ead8'))
POODLE = dict(c=hexc('f4f4f4'), dk=hexc('dddddd'), muzzle=hexc('ffffff'), fluffy=True)
NEXTDOOR = dict(c=hexc('3a3a3a'), dk=hexc('222222'), muzzle=hexc('777777'))
DOGHEAD = 3.0   # top of a dog's head (s=1)

def hall(t, cheer=0.0, mood='smile'):
    items = gym(t, crowd_n=32, cheer=cheer, mood=mood)
    items += [box(M(T(0, 0.3, -1.0), S(14, 0.6, 6)), hexc('c8283a'), 0, 0.05)]  # stage rug
    return items

def hall_env():
    return env(INDOOR, sun_col=(0.5, 0.5, 0.5), amb_sky=(0.5, 0.5, 0.55), amb_gnd=(0.3, 0.25, 0.2),
               lights=[((0, 12, 4), (1.0, 0.95, 0.85), 30)], shadow_center=(0, 2, 0), shadow_size=30)

def banner():
    return tag('TOWN CHRISTMAS DOG SHOW', 250, size=46, dark=True)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = street(t)
    items += pup(M(T(-1.6, 0, 0.8), Ry(0.6)), t, mouth=talk(t) if sg > 0.4 else 0)
    items += character(M(T(1.8, 0, 0.0), Ry(-0.7)), folk(3, hat=('beanie', hexc('7a4fd0'))), dict(mouth='flat' if sg < 0.6 else 'sad', eyes='open'), t)
    c = frame_cam([(-1.6, 0, 0.8), (1.8, 0, 0.0)], (0.0, 0.1, 1), fov=40, margin=1.5, height=6.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.4: ov.append(bub(c, (-1.6, DOGHEAD, 1.8), 'YOUR HAT|IS STUPID', kind='say', size=48, t=t, t0=d * 0.4))
    if sg > 0.6: ov.append(st('DOGS SAY WHAT THEY THINK', t, d * 0.6, bg=(30, 120, 200), size=66, y=1420))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_postie(t, d, G):
    sg = t / d
    items = street(t, 30)
    items += pup(M(T(-1.6, 0, 1.0), Ry(0.7)), t, mouth=talk(t) if sg > 0.3 else 0, **NEXTDOOR)
    items += character(M(T(1.8, 0, 0.0), Ry(-0.6)), POSTIE, dict(mouth='flat', eyes='tired', larm=(0.9, 0.4), lprop=item_prop(hexc('f0f0f0'), (0.9, 0.6, 0.1))), t)
    c = frame_cam([(-1.6, 0, 1.0), (1.8, 0, 0.0)], (0.0, 0.1, 1), fov=40, margin=1.5, height=6.0)
    ov = [tag('THE POSTMAN')]
    if sg > 0.3: ov.append(bub(c, (-1.6, DOGHEAD, 2.0), 'YOU SMELL|OF CATS', kind='say', size=48, t=t, t0=d * 0.3))
    if sg > 0.6: ov.append(st('INSULTS: 112', t, d * 0.6, bg=(30, 30, 40), size=96))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_judges(t, d, G):
    sg = t / d
    items = hall(t) + dining_table(-2.4, -1.0, w=6.5, d=3)
    for k, sty in enumerate([dict(), NEXTDOOR, dict(c=hexc('6a4a2a'), dk=hexc('3a2a1a'), muzzle=hexc('a07a5a'))]):
        items += pup(M(T(-4.4 + k * 2.0, 3.2, -1.2), Ry(0.5), S(0.75)), t, mouth=talk(t) if (k == 1 and sg > 0.3) else 0, wag=0.3, **sty)
    items += character(M(T(3.2, 0, 1.0), Ry(-0.8)), folk(5), dict(mouth='grin' if sg < 0.45 else 'sad', eyes='happy' if sg < 0.45 else 'open'), t)
    c = frame_cam([(-4.6, 0, -1.0), (3.2, 0, 1.0)], (0.15, 0.12, 1), fov=40, margin=1.12, height=6.5)
    ov = [tag('THE DOG SHOW'), tag('JUDGES: THE DOGS', 430, dark=True)]
    if sg > 0.3: ov.append(bub(c, (-2.0, 4.9, -0.6), '3/10. WHO|DRESSED YOU?', kind='say', size=44, t=t, t0=d * 0.3))
    if sg > 0.65: ov.append(st("NOBODY'S EVER PASSED", t, d * 0.65, size=70, y=1430))
    return dict(items=items, cam=c, env=hall_env(), ov=ov, cap_y=1640)

def s_poodle(t, d, G):
    sg = t / d
    items = street(t, 20) + shopfront(0, -6, hexc('8a3a3a'), hexc('f0e0a0'), t)
    items += character(M(T(1.8, 0, 0.0), Ry(-0.5)), PATEL, dict(mouth='flat', eyes='open'), t)
    items += pup(M(T(-1.3, 0, 1.0), Ry(0.5)), t, mouth=talk(t) if sg > 0.35 else 0, **POODLE)
    c = frame_cam([(-1.3, 0, 1.0), (1.8, 0, 0.0)], (0.0, 0.1, 1), fov=40, margin=1.5, height=6.0)
    ov = [tag("MR PATEL'S POODLE"), tag('FOOD CRITIC', 430, dark=True)]
    if sg > 0.35: ov.append(bub(c, (-1.3, DOGHEAD + 0.4, 2.0), 'ONE STAR.', kind='say', size=56, t=t, t0=d * 0.35))
    if sg > 0.65: ov.append(st('EVERY RESTAURANT IN TOWN', t, d * 0.65, size=62, y=1430))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_me(t, d, G):
    sg = t / d
    items = bedroom(t)
    items += character(M(T(0.2, 0, -1.2), Ry(0.2)), AVA, dict(mouth='smile' if sg < 0.6 else 'flat', eyes='happy' if sg < 0.6 else 'open'), t)
    items += pup(M(T(2.6, 0, 0.0), Ry(-0.4)), t, wag=0.4, **BISCUIT)
    c = frame_cam([(0.2, 0, -1.2), (2.6, 0, 0.0)], (0.05, 0.12, 1), fov=40, margin=1.6, height=5.0)
    ov = [tag('AVA, 11 + BISCUIT')]
    if sg > 0.45: ov.append(st('WORDS SAID: 0', t, d * 0.45, bg=(30, 30, 40), size=96))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_broken(t, d, G):
    sg = t / d
    items = street(t, 30)
    items += character(M(T(-2.0, 0, 0.0), Ry(0.5)), AVA, dict(mouth='flat', eyes='open'), t)
    items += pup(M(T(-0.5, 0, 1.2), Ry(0.4)), t, wag=0.3, **BISCUIT)
    items += pup(M(T(2.6, 0, 0.6), Ry(-0.9)), t, mouth=talk(t) if sg > 0.45 else 0, **NEXTDOOR)
    c = frame_cam([(-2.0, 0, 0.0), (2.6, 0, 0.6)], (0.0, 0.1, 1), fov=40, margin=1.2, height=5.0)
    ov = [tag('VET: HE IS FINE')]
    if sg > 0.45: ov.append(bub(c, (2.8, DOGHEAD, 1.4), "HE'S BROKEN,|MATE", kind='say', size=50, t=t, t0=d * 0.45))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_show(t, d, G):
    sg = t / d
    items = hall(t, cheer=0.6)
    items += character(M(T(-1.0, 0, 1.0), Ry(0.2)), AVA, dict(mouth='shock' if sg > 0.55 else 'smile', eyes='wide' if sg > 0.55 else 'open'), t)
    items += pup(M(T(1.2, 0, 2.0), Ry(-0.3)), t, **BISCUIT)
    c = dict(eye=(0.5, 5.5, 13.5), target=(0.0, 3.8, -2.0), fov=48)
    ov = [banner()]
    if sg > 0.55: ov.append(st('NEXT UP: BISCUIT', t, d * 0.55, size=86, y=470))
    return dict(items=items, cam=c, env=hall_env(), ov=ov, cap_y=1640)

def s_roast(t, d, G):
    sg = t / d
    items = hall(t)
    first = sg < 0.5
    who = folk(2) if first else folk(5, hair=(hexc('d9a441'), 'long'))
    items += character(M(T(1.6, 0, 0.0), Ry(-0.5)), who, dict(mouth='sad', eyes='closed' if first else 'wide', hpitch=0.3 if first else 0), t)
    items += pup(M(T(-1.4, 0, 1.2), Ry(0.5)), t, mouth=talk(t), **(dict() if first else POODLE))
    c = frame_cam([(-1.4, 0, 1.2), (1.6, 0, 0.0)], (0.0, 0.12, 1), fov=40, margin=1.5, height=6.0)
    txt = 'HE CRIES AT|ADVERTS' if first else 'YOUR SOUP|IS GREY'
    ov = [banner(), bub(c, (-1.4, DOGHEAD, 2.2), txt, kind='say', size=46)]
    ov.append(st('A MAN CRIES' if first else 'A WOMAN MOVES HOUSE', t, 0.05 if first else d * 0.5, bg=(30, 30, 40), size=78, y=1430))
    return dict(items=items, cam=c, env=hall_env(), ov=ov, cap_y=1640)

def s_silence(t, d, G):
    sg = t / d
    laugh = sg > 0.4
    items = hall(t, cheer=0.0, mood='grin' if laugh else 'flat')
    items += character(M(T(-1.0, 0, 0.5), Ry(0.2)), AVA, dict(mouth='sad' if laugh else 'flat', eyes='open', hpitch=0.35 if sg > 0.7 else 0), t)
    items += pup(M(T(1.2, 0, 1.5), Ry(-0.3)), t, wag=0.0, **BISCUIT)
    c = frame_cam([(-1.0, 0, 0.5), (1.2, 0, 1.5)], (0.0, 0.15, 1), fov=40, margin=1.7, height=5.0)
    ov = [banner(), st('...', t, 0.05, bg=(30, 30, 40), size=110, y=430, rot=0)]
    if laugh: ov.append(st('HA HA HA HA', t, d * 0.4, bg=(230, 160, 30), size=90, y=1420))
    return dict(items=items, cam=c, env=hall_env(), ov=ov, cap_y=1640)

def s_speaks(t, d, G):
    sg = t / d
    items = hall(t, mood='shock' if sg > 0.5 else 'grin')
    items += pup(M(T(0, 0, 1.0), Ry(0.0)), t, wag=0.0, mouth=talk(t) if sg > 0.75 else 0, **BISCUIT)
    k = ease(min(1, sg / 0.9))
    c = dict(eye=(0.0, lerp(4.5, 3.2, k), lerp(11.0, 6.5, k)), target=(0.0, 2.2, 1.0), fov=44)
    ov = [banner()]
    if sg > 0.5: ov.append(st('FIRST WORDS IN 11 YEARS', t, d * 0.5, size=66, y=1420))
    return dict(items=items, cam=c, env=hall_env(), ov=ov, flash=0.5 if 0.5 < sg < 0.53 else 0, cap_y=1640)

def s_best(t, d, G):
    sg = t / d
    items = hall(t, mood='flat')
    items += character(M(T(-1.2, 0, 0.5), Ry(0.3)), AVA, dict(mouth='open' if sg < 0.6 else 'smile', eyes='wide' if sg < 0.6 else 'happy'), t)
    items += pup(M(T(1.2, 0, 1.4), Ry(-0.5)), t, mouth=talk(t) if sg < 0.6 else 0, wag=0.3, **BISCUIT)
    c = frame_cam([(-1.2, 0, 0.5), (1.2, 0, 1.4)], (0.0, 0.15, 1), fov=40, margin=1.6, height=5.0)
    ov = [banner(), bub(c, (1.4, DOGHEAD, 2.4), "THAT'S AVA.|BEST HUMAN|IN THIS TOWN.", kind='say', size=46, bg=(255, 245, 200))]
    if sg > 0.65: ov.append(st('THE HALL GOES QUIET', t, d * 0.65, bg=(30, 30, 40), size=74, y=1440))
    return dict(items=items, cam=c, env=hall_env(), ov=ov, cap_y=1660)

def s_also(t, d, G):
    sg = t / d
    win = sg > 0.55
    items = hall(t, cheer=1.0 if win else 0.0, mood='grin')
    items += character(M(T(-1.2, 0, 0.5), Ry(0.3)), AVA, dict(mouth='shock' if not win else 'grin', eyes='wide' if not win else 'happy',
                                                         jump=0.5 * abs(math.sin(t * 7)) if win else 0, larm=(2.9, 0.3) if win else (0, 0), rarm=(2.9, -0.3) if win else (0, 0)), t)
    items += pup(M(T(1.2, 0, 1.4), Ry(-0.5)), t, mouth=talk(t) if sg < 0.45 else 0, wag=2.0 if win else 0.3, **BISCUIT)
    c = frame_cam([(-1.2, 0, 0.5), (1.2, 0, 1.4)], (0.0, 0.15, 1), fov=40, margin=1.6, height=5.0)
    ov = [banner()]
    if sg < 0.55: ov.append(bub(c, (1.4, DOGHEAD, 2.4), 'ALSO, SHE EATS|MY BISCUITS.', kind='say', size=50))
    if win: ov.append(st('WINNER', t, d * 0.55, bg=(230, 160, 30), size=130, y=1420))
    return dict(items=items, cam=c, env=hall_env(), ov=ov, flash=0.5 if 0.55 < sg < 0.58 else 0, cap_y=1660)

def s_end(t, d, G):
    sg = t / d
    items = bedroom(t)
    items += [box(M(T(-0.5, 0.8, -1.0), S(6, 1.6, 4)), hexc('6b4a33'), 0, 0.1)]
    items += character(M(T(-1.2, 0, -0.6), Ry(0.3)), AVA, dict(lleg=-1.5, rleg=-1.5, jump=-0.62 + 1.0, mouth='grin', eyes='happy'), t)
    items += pup(M(T(1.0, 1.6, -0.6), Ry(-0.4)), t, wag=1.5, **BISCUIT)
    c = frame_cam([(-1.2, 0, -0.6), (1.0, 0, -0.6)], (0.05, 0.12, 1), fov=40, margin=1.6, height=6.0)
    ov = [tag('WORDS SINCE: 0'), tag("HE DIDN'T NEED TO", 430, dark=True)]
    if sg > 0.55: ov.append(st('WHAT WOULD YOUR PET SAY?', t, d * 0.55, size=62, y=1430))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1660)

SHOTS = [
    dict(say="[drama] In this town, every dog can talk. [flat] But only to say what they really think of you.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.4, 'pop', 0.5), (d * 0.6, 'ding', 0.5)]),
    dict(say="[n] The postman has been insulted by every dog on his round. [flat] He's on a hundred and twelve.", fn=s_postie, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'pop', 0.5), (d * 0.6, 'thud', 0.5)]),
    dict(say="[n] The dog show is just the dogs judging their owners. [flat] Nobody's ever passed.", fn=s_judges, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'pop', 0.4), (d * 0.42, 'pop', 0.4), (d * 0.54, 'pop', 0.4)]),
    dict(say="[n] Mr Patel's poodle has reviewed every restaurant in town. [flat] One star. All of them.", fn=s_poodle, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.35, 'pop', 0.5), (d * 0.65, 'thud', 0.5)]),
    dict(say="[n] Me? I'm Ava. And my dog Biscuit has never said a single word. [flat] Eleven years. Nothing.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.45, 'thud', 0.5)]),
    dict(say="[n] The vet says he's fine. [flat] Next door's dog says he's broken.", fn=s_broken, music=0.8,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'pop', 0.5)]),
    dict(say="[drama] But one day, it's the town Christmas dog show. [n] And Biscuit's name gets pulled out of the hat.", fn=s_show, music=1.0,
         sfx=lambda d, v: [(0.05, 'cheer', 0.4), (d * 0.55, 'boom', 0.6)]),
    dict(say="[n] Every dog before him roasts its owner. [flat] A man cries. [n] A woman moves house.", fn=s_roast, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'whoosh', 0.4), (d * 0.52, 'sad_trombone', 0.3)]),
    dict(say="[n] Then it's Biscuit's turn. [flat] Silence. [n] Someone laughs. [sad] Then everyone laughs.", fn=s_silence, music=0.3,
         sfx=lambda d, v: [(d * 0.4, 'cheer', 0.3)]),
    dict(say="[drama] And then, for the first time in eleven years, Biscuit speaks.", fn=s_speaks, music=0.4,
         sfx=lambda d, v: [(0.05, 'riser', 0.6), (d * 0.5, 'boom', 0.8)]),
    dict(say="[up] That's Ava. She's the best human in this town. [n] The whole hall goes quiet.", fn=s_best, music=0.6,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.65, 'huss', 0.2)]),
    dict(say="[flat] Also, she eats my biscuits. [hype] We win.", fn=s_also, music=1.2,
         sfx=lambda d, v: [(0.05, 'scratch', 0.4), (d * 0.55, 'cheer', 0.9), (d * 0.55, 'boom', 0.6)]),
    dict(say="[n] He hasn't said a word since. [flat] He didn't need to. [q] So what would your pet say about you? [flat] Be honest.", fn=s_end, music=0.9, pad=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.55, 'pop', 0.5)]),
]
