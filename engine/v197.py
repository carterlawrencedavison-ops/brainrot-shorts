"""Short 197 — 'The dog's 2026 photo dump' (the Sunshine, Moonlight, Good Times, Boogie slideshow trend: photos cut to the beat while one big word
pops on screen at a time). Every beat is a polaroid with a camera flash and shutter snap. SUNSHINE: the dog on Dad's sunbed in sunglasses, Dad on the grass.
MOONLIGHT: the dog howling on the shed roof at the moon, Dad in pyjamas holding the ladder till 4am. GOOD TIMES: the dog on the table with the entire
Christmas turkey, then Mum's face. YOU CHOOSE the last photo, BOOGIE: A the dog leads the whole family's New Year's Eve conga (Nan at the back, still going) /
B DJ dog in headphones while Grandad breakdances (nobody asked him to). 'Same again in 2027. Starting with...' loops into 'The dog's photo dump.' ~30s loop.
Reusable: pframe(label) polaroid border overlay, snap_fx(t) flash, word(t, t0, text, col) stamped beat word, pdog(...) dog with shades/headphones/party hat/
howl/turkey extras, sunbed, decks, summer_garden, night_garden, PJ_DAD (pyjama Dad), lie(...) lying-on-back pose root, kit_table, nye(t) NYE lounge with balloons, conga_line(t, ..., cast) dog-led conga with every face visible."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN, kitchen, lounge
from v19 import pop
from v123 import dg, SPOT
from v143 import shed
from v159 import ladder
from v190 import moon
from v186 import tree
from v192 import phat, KID, DADH, MUMH, NANH, GDH, night_env

OUTFILE = "Short 197 - Dog Photo Dump.mp4"
HOOK = None
MUSIC = 'party'; BPM = 124; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1970; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty twenty six': '2026', 'Twenty twenty six': '2026', 'twenty twenty seven': '2027', 'Twenty twenty seven': '2027',
           'four a.m.': '4am', 'four am': '4am'}
HIGHLIGHT = ['dump.', 'photo', 'sunshine.', 'moonlight.', 'good', 'times.', 'boogie.', 'boogie?', 'turkey.', 'face.', 'conga.', 'dj.', 'dj', 'grandad',
             'nan', '2026.', '2027.', '4am.', 'ladder.', 'sunbed.', 'grass.']

DAD0 = dict(DAD, glasses=None)
PJ_DAD = dict(DAD0, shirt=hexc('8ab8e8'), sleeve=hexc('8ab8e8'), stripe=hexc('3a5ab0'), pants=hexc('8ab8e8'), shoes=hexc('6a3a8a'), hair=(hexc('3a2a1d'), 'spiky'))
MUM0 = dict(MUM, sleeve=MUM['shirt'])
CAPY = 1400

# ---------- overlays ----------
@functools.lru_cache(maxsize=16)
def pframe(label=''):
    """white polaroid border over the whole frame, handwritten-ish label in the thick bottom strip"""
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w = (250, 249, 244, 255)
    d.rectangle((0, 0, 1080, 96), fill=w); d.rectangle((0, 1560, 1080, 1920), fill=w)
    d.rectangle((0, 0, 44, 1920), fill=w); d.rectangle((1036, 0, 1080, 1920), fill=w)
    d.rectangle((44, 96, 1036, 1560), outline=(215, 212, 205, 255), width=3)
    if label: d.text((540, 1700), label, font=ui.font(78), fill=(60, 60, 74), anchor='mm')
    d.text((980, 1840), '2026', font=ui.font(40), fill=(170, 168, 160), anchor='rm')
    return im

def snap_fx(t, t0=0.0):
    """camera flash at a cut: returns flash amount"""
    k = t - t0
    return 0.0 if k < 0 else max(0.0, 1 - k / 0.2) * 0.95

@functools.lru_cache(maxsize=32)
def word_img(text, col):
    size = 180; d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    while max(d0.textlength(w, font=ui.font(size)) for w in text.split()) + 40 > 940 and size > 60: size -= 6
    return ui.outlined_text(text, size=size, fill=col, stroke=(10, 10, 16), sw=13, maxw=960)

def word(t, t0, text, col=(255, 230, 60), y=330):
    """big beat word stamped on screen at t0"""
    if t < t0: return None
    k = min(1.0, (t - t0) / 0.12)
    return (word_img(text, col), 540, y, k, 1 + 0.35 * (1 - eout(min(1, (t - t0) / 0.18))))

def capt(G, key, default):
    seg = G.get('seg')
    if seg:
        for c0, c1, c in seg['caps']:
            if key in c.lower(): return c0
    return default

def photo(items, cam_, env_, t, label, words, flash_at=(0.0,), cap_y=CAPY, extra=()):
    ov = [(pframe(label), 540, 960)] + [w for w in words if w] + list(extra)
    fl = max(snap_fx(t, f) for f in flash_at)
    return dict(items=items, cam=cam_, env=env_, ov=ov, flash=fl, cap_y=cap_y, vig=0.25)

def slow(t): return 2.0 + t * 0.25   # frozen-ish animation time

# ---------- the dog ----------
def shades(m): return [box(M(m, T(0, .58, -.28), S(1.2, .3, .08)), (.05, .05, .07), .0, .03), box(M(m, T(.29, .58, -.24), S(.42, .3, .04)), (.1, .1, .14), .3, .02),
                       box(M(m, T(-.29, .58, -.24), S(.42, .3, .04)), (.1, .1, .14), .3, .02)]
def phones_(m, col=hexc('d42a2a')): return [box(M(m, T(0, 1.02, -.85), S(1.5, .16, .32)), col, .1, .04)] + [box(M(m, T(.7 * q, .45, -.85), S(.3, .62, .62)), col, .1, .06) for q in (-1, 1)]
def howl(m): return [ball(M(m, T(0, -.02, .02), S(.34, .3, .12)), hexc('3a0a10'))]
def dhat(m): return [box(M(m, T(0, 1.05 + i * .25, -.85), Ry(.4 * i), S(w, .28, w)), hexc('3a6ee0') if i % 2 == 0 else hexc('ffd84a'), .1, .05) for i, w in enumerate((.8, .62, .44, .28))] + [ball(M(m, T(0, 2.1, -.85), S(.2)), WHITE, .2)]
def whole_turkey(m):
    b = M(m, T(0, -.15, .55))
    return [ball(M(b, S(1.5, .95, 1.15)), hexc('b06a2c'), .03)] + sum([[ball(M(b, T(.55 * q, .1, .6), S(.42, .38, .62)), hexc('9a5a24')), box(M(b, T(.6 * q, .12, 1.0), S(.13, .13, .32)), WHITE)] for q in (-1, 1)], [])

def pdog(m, t, extras=(), s=1.4, **k):
    """the family dog (white with dark ears); extras: functions of the mouth-point matrix (shades, phones_, howl, dhat, whole_turkey)"""
    def mouth(mp): return sum([f(mp) for f in extras], [])
    return dg(m, t, **SPOT, s=s, mouth=mouth if extras else None, **k)[0]

# ---------- sets ----------
def lie(x, y, z, yaw=0.0):
    """root matrix for a character lying on its back (face up), head toward +x at yaw 0"""
    return M(T(x, y, z), Ry(yaw - math.pi / 2), Rx(-math.pi / 2), T(0, -2.6, 0))

def sunbed(x, z, col=hexc('2fa8c8')):
    f = hexc('e8e8ea'); o = [box(M(T(x, 1.0, z + .6), S(3.0, .3, 5.0)), col, 0, .08), box(M(T(x, 2.3, z - 2.4), Rx(-.75), S(3.0, .3, 3.0)), col, 0, .08)]
    return o + [box(M(T(x + a * 1.35, .5, z + b * 2.6), S(.18, 1.0, .18)), f) for a in (-1, 1) for b in (-1, 1)]

def summer_garden(t):
    o = ground(hexc('6fb24a')) + [box(M(T(0, 1.6, -11), S(40, 3.2, .3)), hexc('a8784a'), 0, .03)]
    o += [box(M(T(x, 1.9, -10.8), S(.35, 3.8, .35)), hexc('8a5a32')) for x in range(-18, 19, 4)]
    o += tree(-9, -14, 1.1) + tree(9.5, -15, 1.2) + [ball(M(T(10, 15, -40), S(5)), (1.0, .95, .6), 1.0)]
    o += [cyl(M(T(-6, .1, 3), S(3.2, .2, 3.2)), hexc('5aa0e0'), .3)]  # paddling pool
    return o

def night_garden(t):
    o = ground(hexc('2a4a30')) + [box(M(T(0, 1.6, -11), S(40, 3.2, .3)), hexc('4a3a2a'), 0, .03)]
    o += moon(M(T(6.5, 12.0, -14)), 4.6, 1.0) + stars(160, 120, t=t)
    return o

def nenv(): return env(NIGHT, sun_col=(.55, .6, .85), amb_sky=(.42, .45, .62), amb_gnd=(.2, .22, .3), lights=[((-3, 9, 6), (.7, .75, 1.0), 20)], shadow_center=(0, 2, 0), shadow_size=24)
def denv(): return env(DAY, sun_dir=(-.35, -1, -.6), shadow_center=(0, 1, 0), shadow_size=24)
def kenv(): return env(INDOOR, sun_col=(.8, .74, .62), amb_sky=(.6, .56, .5), lights=[((0, 9, 6), (1.0, .9, .7), 18)], shadow_center=(0, 3, 2), shadow_size=20)

def kit_table(x=0, z=2.0):
    o = [box(M(T(x, 2.9, z), S(8, .3, 3.4)), hexc('8a5a3a'), 0, .1), box(M(T(x, 3.08, z), S(8.2, .06, 3.6)), hexc('d42a2a'), 0, 0)]
    o += [box(M(T(x + a * 3.7, 1.4, z + b * 1.4), S(.3, 2.8, .3)), hexc('6b4430')) for a in (-1, 1) for b in (-1, 1)]
    o += [cyl(M(T(x + 2.6, 3.2, z + .6), S(1.4, .08, 1.4)), WHITE, .05), cyl(M(T(x - 2.8, 3.2, z + .7), S(.9, .4, .9)), hexc('3a9a2a'), .05)]
    return o

def decks(x, z):
    o = [box(M(T(x, 1.8, z), S(5.0, 3.6, 2.0)), hexc('1a1a24'), 0, .05), box(M(T(x, 3.65, z), S(5.2, .12, 2.2)), hexc('2a2a3a'))]
    o += [box(M(T(x, 1.8, z + 1.02), S(3.6, .5, .05)), hexc('ff3ad0'), 1.0, 0)]
    for q in (-1, 1): o += [cyl(M(T(x + 1.4 * q, 3.75, z), S(1.6, .1, 1.6)), hexc('222222'), .2), cyl(M(T(x + 1.4 * q, 3.82, z), S(.4, .04, .4)), hexc('ffd23a'), .3)]
    return o

# ---------- shots ----------
def s_hook(t, d, G):
    tt = slow(t)
    items = summer_garden(t) + pdog(M(T(0, 0, 1.0)), tt, (shades,), s=1.6, sit=True, happy=True)
    items += character(M(T(-3.6, 0, -1.0), Ry(.3)), DAD0, dict(mouth='grin', eyes='happy', larm=(.2, .1), rarm=(1.9, .1)), tt)
    items += character(M(T(3.6, 0, -1.0), Ry(-.3)), MUM0, dict(mouth='smile', eyes='happy', larm=(1.9, .1), rarm=(.2, .1)), tt)
    c = cam_lerp(((0, 6.4, 19.0), (0, 3.6, 0)), ((0, 6.3, 18.0), (0, 3.6, 0)), t / d, (46, 45))
    t2 = capt(G, 'twenty', d * 0.55)
    ws = [(ui.stamp("THE DOG'S PHOTO DUMP", bg=(230, 40, 90), size=82, rot=-3), 540, 300, 1.0, pop(t, 0.05)), word(t, t2, '2026', (255, 255, 255), y=480)]
    return photo(items, c, denv(), t, 'me & my staff', ws, (0.0, t2))

def s_sun(t, d, G):
    tt = slow(t)
    items = summer_garden(t) + sunbed(0.6, -.6) + pdog(M(T(0.6, 1.15, 0.4)), tt, (shades,), s=1.25, sit=True, happy=True)
    items += character(lie(-5.4, .5, 1.6, 0.0), DAD0, dict(mouth='flat', eyes='open', larm=(.3, .3), rarm=(.3, .3), hyaw=0), tt)
    items += [box(M(T(3.4, 2.6, -.4), S(.15, 5.2, .15)), WHITE)] + [cyl(M(T(3.4, 5.3, -.4), S(4.4, .5, 4.4)), hexc('f05a3a'), .1)]  # parasol
    c = cam_lerp(((-1.6, 11.0, 15.5), (-1.6, 1.6, .6)), ((-1.6, 10.8, 14.6), (-1.6, 1.6, .6)), t / d, (46, 45))
    return photo(items, c, denv(), t, 'july. his sunbed now', [word(t, 0.02, 'SUNSHINE')], cap_y=1470)

def s_moon(t, d, G):
    tt = slow(t)
    items = night_garden(t) + shed(1.0, -2.0) + ladder(3.0, 0.4, 6.2, lean=.18)
    items += pdog(M(T(0.6, 5.35, -2.0), Ry(.25)), tt, (howl,), s=1.05, sit=True, hp=-.75, eyes='closed')
    items += character(M(T(3.0, 0, 1.6), Ry(-.25)), PJ_DAD, dict(mouth='flat', eyes='tired', larm=(1.6, -.1), rarm=(1.6, -.1), hpitch=-.15), tt)
    c = cam_lerp(((-2.0, 5.0, 19.5), (1.4, 5.0, -.4)), ((-1.9, 5.0, 18.6), (1.4, 5.0, -.4)), t / d, (48, 47))
    return photo(items, c, nenv(), t, 'august. 4am. again', [word(t, 0.02, 'MOONLIGHT', (200, 220, 255))])

def s_good(t, d, G):
    tt = slow(t)
    items = kitchen(t) + kit_table(0, 2.0) + pdog(M(T(-0.6, 3.1, 2.2), Ry(.15)), tt, (whole_turkey,), s=1.05, walk=0.0, eyes='wide')
    c = cam_lerp(((.4, 7.0, 13.0), (-.4, 4.4, 2.0)), ((.4, 6.9, 12.0), (-.4, 4.4, 2.0)), t / d, (40, 39))
    tt2 = capt(G, 'times', 0.35)
    return photo(items, c, kenv(), t, 'christmas day. 1:04pm', [word(t, 0.02, 'GOOD', y=300), word(t, max(0.3, tt2), 'TIMES', y=500)])

def s_mum(t, d, G):
    tt = slow(t)
    items = kitchen(t) + kit_table(0, 2.0) + character(M(T(0.2, 0, -.4)), MUM0, dict(mouth='shock', eyes='wide', larm=(2.6, .5), rarm=(2.6, .5)), tt)
    items += pdog(M(T(-2.2, 3.1, 2.6), Ry(.4)), tt, (whole_turkey,), s=.9, eyes='wide')
    c = cam_lerp(((.2, 6.4, 9.6), (.0, 5.0, .6)), ((.2, 6.4, 8.8), (.0, 5.0, .6)), t / d, (40, 38))
    return photo(items, c, kenv(), t, "mum's face", [word(t, 0.02, 'GOOD TIMES', y=300)])

def nye(t):
    """v3 lounge dressed for New Year's Eve: balloons, bunting, 2027 banner"""
    o = lounge(t) + [box(M(T(-1.5, 9.0, -10.6), S(9.0, 1.6, .1)), hexc('1a1a30'), 0, .02)]
    o += [box(M(T(-5.4 + i * 1.3, 9.0, -10.5), S(.8, 1.0, .06)), ((1, .85, .2), (1, .4, .8), (.3, .8, 1))[i % 3], .9, 0) for i in range(7)]
    r = random.Random(3)
    for i in range(9):
        x, z = r.uniform(-12, 12), r.uniform(-9, -3)
        o += [ball(M(T(x, 9.5 + .3 * math.sin(t * 2 + i), z), S(.8, 1.0, .8)), ((.9, .2, .3), (.2, .5, .95), (1, .8, .2), (.6, .3, .9))[i % 4], .25)]
    return o

Q = 'Pick the last photo: BOOGIE'
A_ = 'The family conga'
B_ = 'DJ dog'
def s_choice(t, d, G):
    tt = slow(t)
    items = nye(t) + pdog(M(T(0, 0, 3.0)), tt, (dhat,), s=1.4, sit=True, happy=True)
    c = cam_lerp(((0, 5.6, 15.0), (0, 4.3, 2.0)), ((0, 5.6, 14.2), (0, 4.3, 2.0)), t / d, (44, 42))
    r = photo(items, c, night_env(t), t, "new year's eve", [C.choice_ov(t, d, Q, A_, B_, y=600)], cap_y=1490)
    r['vig'] = 0.4
    return r

def conga_line(t, x0=-4.2, z0=4.0, yaw=-.75, step=(1.75, -1.25), cast=None):
    """the dog leading a conga toward camera-left; family trailing back-right so every face shows; last in line is at the back"""
    o = pdog(M(T(x0, 0, z0), Ry(yaw)), t, (dhat,), s=1.15, walk=1.0, happy=True)
    for i, sty in enumerate(cast or (DADH, MUMH, GDH, NANH)):
        k = i + 1.15; ph = t * 7 + k; last = i == len(cast or (0, 0, 0, 0)) - 1
        o += character(M(T(x0 + step[0] * k + .7 * last, .12 * abs(math.sin(ph)), z0 + step[1] * k), Ry(yaw), Rz(math.sin(ph) * .08)), sty,
                       dict(mouth='open' if last else 'grin', eyes='wide' if last else 'happy', walk=.6, larm=(1.4, -.25), rarm=(1.4, -.25)), t)
    return o

def s_a(t, d, G):
    items = nye(t) + conga_line(t)
    c = frame_cam([(-6.2, 0, 4.6), (3.0, 0, -1.2)], (.05, .22, 1), fov=44, margin=1.0, height=6.0)
    tn = capt(G, 'nan', d * 0.55)
    ex = [C.banner_ov(t, 'A', A_, y=230)]
    if t > tn: ex.append((ui.label_tag('NAN (still going)', bg=(255, 255, 255), size=56), 760, 640, 1.0, pop(t, tn)))
    return photo(items, c, night_env(t), t, 'conga. 11:59pm', [word(t, 0.1, 'BOOGIE', y=420)], extra=ex)

def s_b(t, d, G):
    b = math.sin(t * 8)
    items = nye(t) + decks(0, -0.8)
    items += pdog(M(T(0, 1.5, -2.6)), t, (phones_,), s=1.3, sit=True, happy=True, hy=.25 * b, hr=.12 * b)
    items += character(M(T(0.0, .6, 1.8), Ry(t * 6 - math.pi / 2), Rx(-math.pi / 2), T(0, -4.7, 0)), GDH, dict(mouth='grin', eyes='happy', larm=(.9, 1.2), rarm=(.9, 1.2), lleg=-.5, rleg=-.15), t)
    for x, sty in ((-3.4, MUMH), (3.4, NANH)):
        items += character(M(T(x, 0, -1.6), Ry(-.25 * (x / abs(x)))), sty, dict(mouth='open', eyes='wide', larm=(2.9 + .2 * b, .6), rarm=(2.9 - .2 * b, .6), jump=.2 * abs(b)), t)
    c = cam_lerp(((0, 9.0, 17.0), (0, 2.2, 0.0)), ((0, 8.9, 16.3), (0, 2.2, 0.0)), t / d, (46, 45))
    tg = capt(G, 'grandad', d * 0.4)
    ex = [C.banner_ov(t, 'B', B_, y=230)]
    if t > tg: ex.append((ui.label_tag('GRANDAD (73)', bg=(255, 210, 60), size=56), 300, 1330, 1.0, pop(t, tg)))
    fl = snap_fx(t) + 0.12 * max(0, math.sin(t * 13)) * (t > 0.3)
    r = photo(items, c, night_env(t, flash=.4 * abs(b)), t, 'dj set. 12:01am', [word(t, 0.1, 'BOOGIE', (255, 120, 230), y=420)], extra=ex, cap_y=1480)
    r['flash'] = min(1.0, fl); r['flash_col'] = (255, 220, 255)
    return r

def s_end(t, d, G):
    tt = slow(t)
    items = summer_garden(t) + pdog(M(T(0, 0, 1.0)), tt, (shades,), s=1.6, sit=True, happy=True)
    c = cam_lerp(((0, 5.6, 16.0), (0, 3.2, 0.5)), ((0, 5.4, 14.5), (0, 3.2, 0.5)), t / d, (44, 42))
    t7 = capt(G, 'twenty', 0.4)
    return photo(items, c, denv(), t, '2027 loading...', [word(t, t7, '2027', (255, 255, 255), y=330)], (0.0,))

SNAP = lambda d, v: [(0.0, 'snap', 0.8), (0.02, 'boom', 0.35)]
SHOTS = [
    dict(say="[up] The dog's photo dump. Twenty twenty six.", fn=s_hook, music=1.0, sfx=lambda d, v: [(0.0, 'snap', 0.8), (0.0, 'boom', 0.5), (d * .55, 'snap', 0.7)]),
    dict(say="[hype] Sunshine. [flat] Dad's sunbed. Dad got the grass.", fn=s_sun, music=1.0, sfx=SNAP),
    dict(say="[hype] Moonlight. [flat] Shed roof. Dad held the ladder. Till four a.m.", fn=s_moon, music=0.9, sfx=SNAP),
    dict(say="[hype] Good times. [flat] The entire turkey.", fn=s_good, music=1.0, sfx=SNAP),
    dict(say="[n] And Mum's face.", fn=s_mum, music=0.9, pad=0.3, sfx=lambda d, v: [(0.0, 'snap', 0.8), (0.1, 'scratch', 0.5)]),
    dict(say="[q] Last photo. Boogie. A, the family conga? Or B, DJ dog? [n] Three, two, one.", fn=s_choice, music=0.7, pad=0.5, sfx=[(0, 'pop', 0.5)]),
    dict(say="[hype] A! [n] The dog leads the New Year's conga. [flat] Nan's at the back. Still going.", fn=s_a, music=1.15, sfx=lambda d, v: [(0.0, 'snap', 0.8), (0.05, 'cheer', 0.4)]),
    dict(say="[hype] B! [n] DJ dog. [flat] Grandad's breakdancing. [drama] Nobody asked him to.", fn=s_b, music=1.15, sfx=lambda d, v: [(0.0, 'snap', 0.8), (0.05, 'scratch', 0.6), (d * .8, 'boom', 0.5)]),
    dict(say="[n] Same again in twenty twenty seven. [flat] Starting with...", fn=s_end, music=1.0, pad=0.2, sfx=SNAP),
]
