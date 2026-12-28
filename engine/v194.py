"""Short 194 — 'Grandad's 2026 Travel Wrapped' (2026 Travel Wrapped trend: a little plane flies across a 3D globe to each place you went, ending on total miles).
Grandad's: countries visited 0, top destination the shed (412 trips), longest trip the loft (3 hours, came back with a lamp), total distance 3.2 miles looking for
his glasses (on his head the whole time). YOU CHOOSE his top 1% (shed visitors / armchair naps): it's both. Nan's Wrapped is one slide: bingo, 365 days. ~42s, original voice.
Chat batch 2026-12-28. Reusable: wcard(head, big, sub, pal) Wrapped-style stat card, globe(t, spin) garden planet with tiny house + shed, tplane(m) tiny plane, trail(pts, k)."""
import math, random, functools
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, NAN
from v21 import THEO
from v17 import pop
from v123 import arm
from v180 import GRAN
from v106 import loft

OUTFILE = "Short 194 - Grandad's 2026 Travel Wrapped.mp4"
HOOK = "GRANDAD'S 2026 TRAVEL WRAPPED"
HOOK_BG = (90, 40, 160)
MUSIC = 'party'; BPM = 118; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1940; HANDHELD = True; GRADE = True
CAP_FIX = {'twenty twenty six': '2026', 'Twenty twenty six': '2026', 'Four hundred and twelve': '412', 'four hundred and twelve': '412',
           'three hours': '3 hours', 'three point two miles': '3.2 miles', 'one percent': '1%', 'Three hundred and sixty five': '365',
           'three hundred and sixty five': '365'}
HIGHLIGHT = ['wrapped', 'zero.', 'shed.', '412', 'loft.', 'lamp.', '3.2', 'head.', '1%', 'both.', 'bingo.', '365']

PALS = {'purple': ((120, 40, 200), (240, 70, 150)), 'green': ((20, 140, 90), (40, 200, 200)), 'orange': ((230, 90, 30), (250, 190, 40)),
        'blue': ((30, 60, 190), (60, 170, 240)), 'pink': ((210, 40, 110), (250, 140, 90))}

@functools.lru_cache(maxsize=32)
def wcard(head, big, sub='', pal='purple', w=900, h=560):
    a, b = PALS[pal]
    g = Image.new('RGBA', (w, h))
    px = g.load()
    for y in range(h):
        for x in range(0, w, 1):
            k = (x / w * 0.6 + y / h * 0.4)
            px[x, y] = (int(a[0] + (b[0] - a[0]) * k), int(a[1] + (b[1] - a[1]) * k), int(a[2] + (b[2] - a[2]) * k), 255)
    mask = ui.rounded(w, h, 44, (255, 255, 255, 255))
    card = Image.new('RGBA', (w, h), (0, 0, 0, 0)); card.paste(g, (0, 0), mask)
    d = ImageDraw.Draw(card)
    for i in range(6):
        r = random.Random(i)
        cx, cy, rr = r.randint(0, w), r.randint(0, h), r.randint(40, 120)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 255, 255, 50), width=10)
    d.text((48, 56), head, font=ui.font(42), fill=(255, 255, 255, 235), anchor='lm')
    size = 170 if len(big) <= 6 else (120 if len(big) <= 10 else 92)
    d.text((48, h / 2 + 10), big, font=ui.font(size), fill=(255, 255, 255), anchor='lm')
    if sub: d.text((48, h - 64), sub, font=ui.font(46), fill=(255, 255, 255, 240), anchor='lm')
    return ui.drop_shadow(card)

def wc(t, t0, *a, y=560):
    return (wcard(*a), 540, y, 1.0, pop(t, t0))

# ---------- the garden planet ----------
GR = 4.2
def on_globe(lat, lon, h=0.0, spin=0.0):
    """position + up vector on the globe (centre (0, GR, 0)); lon spins with the globe"""
    lo = lon + spin
    up = (math.cos(lat) * math.sin(lo), math.sin(lat), math.cos(lat) * math.cos(lo))
    r = GR + h
    return (up[0] * r, GR + up[1] * r, up[2] * r), up

def place(lat, lon, spin, s=1.0):
    p, up = on_globe(lat, lon, 0.0, spin)
    return M(T(*p), Ry(lon + spin), Rx(math.pi / 2 - lat), S(s))

HOUSE = (1.05, -0.25); SHED = (1.0, 0.35)
def globe(t, spin=0.0):
    o = [ball(M(T(0, GR, 0), S(GR)), hexc('2f6fd0'), 0.15)]
    r = random.Random(4)
    for i in range(9):
        lat, lon = r.uniform(-1.0, 0.9), r.uniform(0, 6.28)
        o.append(ball(M(place(lat, lon, spin), T(0, -0.3, 0), S(0.9 + 0.5 * r.random(), 0.4, 0.7 + 0.5 * r.random())), hexc('3aa05a'), 0.05))
    o.append(ball(M(place(1.15, 0.05, spin), T(0, -0.25, 0), S(1.7, 0.45, 1.5)), hexc('5ab85a'), 0.05))
    hm = place(*HOUSE, spin, 0.42)
    o += [box(M(hm, T(0, 1.0, 0), S(2.0, 2.0, 1.6)), hexc('a85a48')), box(M(hm, T(0, 2.25, 0), Rz(0.0), S(2.2, 0.5, 1.8)), hexc('5a3a2a')),
          box(M(hm, T(0.5, 1.2, 0.81), S(0.5, 0.5, 0.05)), (1, 0.85, 0.5), 0.8, 0)]
    sm = place(*SHED, spin, 0.4)
    o += [box(M(sm, T(0, 0.8, 0), S(1.4, 1.6, 1.2)), hexc('2f6fd0')), box(M(sm, T(0, 1.75, 0), S(1.6, 0.3, 1.4)), hexc('5a3a2a'))]
    return o

def tplane(m):
    return [box(M(m, S(1.1, 0.22, 0.22)), WHITE, 0.2, 0.06), box(M(m, T(0.05, 0, 0), S(0.25, 0.06, 1.1)), hexc('c0c8d8')),
            box(M(m, T(-0.5, 0.18, 0), S(0.2, 0.3, 0.06)), hexc('d42a2a')), ball(M(m, T(0.55, 0, 0), S(0.12)), WHITE)]

def flight(k, a, b, spin, hmax=1.4):
    """point along a great-circle-ish arc from a to b (lat, lon) at progress k"""
    lat = lerp(a[0], b[0], k); lon = lerp(a[1], b[1], k)
    h = 0.4 + hmax * math.sin(math.pi * k)
    return on_globe(lat, lon, h, spin)[0]

def trip(t, k, a, b, spin):
    o = []
    for i in range(int(k * 24)):
        p = flight(i / 24, a, b, spin)
        o.append(ball(M(T(*p), S(0.07)), WHITE, 0.8))
    p0 = flight(max(0.0, k - 0.01), a, b, spin); p1 = flight(min(1.0, k + 0.01), a, b, spin)
    dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
    yaw = math.atan2(-dz, dx); pitch = math.atan2(dy, math.hypot(dx, dz))
    o += tplane(M(T(*flight(k, a, b, spin)), Ry(yaw), Rz(pitch), S(0.9)))
    return o

def space_env():
    return env(INDOOR, sky_top=(0.02, 0.02, 0.06), sky_bot=(0.05, 0.04, 0.12), sun_dir=(-0.4, -0.7, -0.5), sun_col=(1.0, 0.97, 0.92),
               amb_sky=(0.35, 0.35, 0.5), amb_gnd=(0.15, 0.15, 0.2), shadow_center=(0, GR, 0), shadow_size=14)

def stars(t):
    r = random.Random(9)
    return [box(M(T(r.uniform(-30, 30), r.uniform(-6, 30), r.uniform(-40, -20)), S(0.12 + 0.1 * r.random())), WHITE, 0.6 + 0.4 * math.sin(t * 3 + i), 0) for i in range(80)]

def globe_cam(t, d, k0=0.0, k1=1.0, top=False):
    k = lerp(k0, k1, ease(t / d))
    if top:
        return cam_lerp(((0.0, 13.5, 9.0), (0.0, 7.2, 0.6)), ((0.0, 13.0, 8.0), (0.0, 7.4, 0.6)), k, (44, 40))
    return cam_lerp(((0.0, 9.0, 16.0), (0.0, 5.6, 0.0)), ((0.0, 9.5, 14.5), (0.0, 6.0, 0.0)), k, (46, 44))

# ---------- lounge bits ----------
CH = (-2.0, 1.0)
def gd(t, p=None):
    q = dict(lleg=-1.5, rleg=-1.5, jump=-0.1, mouth='flat', eyes='open', larm=(0.6, 0.15), rarm=(0.6, 0.15))
    q.update(p or {})
    return arm(CH[0], CH[1], '7a4a3a', 0.15) + character(M(T(CH[0], 0, CH[1] + 0.2), Ry(0.15)), GRAN, q, t)

def kid(t, p=None, x=2.4, z=2.6):
    q = dict(mouth='grin', eyes='happy', rarm=(1.7, -0.2), rprop=phone_prop((0.9, 0.95, 1.0)))
    q.update(p or {})
    return character(M(T(x, 0, z), Ry(-0.5)), THEO, q, t)

def room_cam(t, d, k=None):
    k = ease(t / d) if k is None else k
    return cam_lerp(((0.8, 7.0, 14.5), (0.2, 3.6, 1.6)), ((0.6, 6.8, 13.2), (0.2, 3.7, 1.6)), k, (48, 46))

def gd_cam(t, d):
    x, z = CH
    return cam_lerp(((x + 0.8, 6.2, z + 9.5), (x, 4.0, z)), ((x + 0.6, 6.0, z + 8.5), (x, 4.1, z)), ease(t / d), (44, 42))

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = lounge(t) + gd(t, dict(mouth='smile', eyes='open')) + kid(t)
    ov = [(ui.label_tag('EVERYONE: 2026 TRAVEL WRAPPED', bg=(255, 255, 255), size=50), 540, 470)]
    if sg > 0.55: ov.append((ui.stamp("SO WE MADE GRANDAD'S", bg=(90, 40, 160), size=80), 540, 610, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=room_cam(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    spin = t * 0.5
    items = stars(t) + globe(t, spin)
    k = (t * 0.45) % 1.0
    items += trip(t, k, HOUSE, (HOUSE[0], HOUSE[1] + 6.28), spin)
    ov = [wc(t, 0.15, 'COUNTRIES VISITED', '0', '(he went round the house)', 'blue')]
    return dict(items=items, cam=globe_cam(t, d, 0.0, 1.0, top=True), env=space_env(), ov=ov, cap_y=1640)

def s3(t, d, G):
    sg = t / d
    spin = 0.0
    items = stars(t) + globe(t, spin)
    k = min(1.0, max(0.0, (sg - 0.1) / 0.6))
    items += trip(t, k, HOUSE, SHED, spin)
    t412 = next((c0 for c0, c1, c in (G['seg']['caps'] if G.get('seg') else []) if '412' in c), d * 0.5)
    ov = [wc(t, 0.15, 'TOP DESTINATION', 'THE SHED', '412 trips', 'green')]
    if t > t412: ov.append((ui.stamp('412 TRIPS', bg=(20, 140, 90), size=90), 540, 1400, 1.0, pop(t, t412)))
    return dict(items=items, cam=globe_cam(t, d, 0.0, 1.0, top=True), env=space_env(), ov=ov, cap_y=1640)

LAMP = lambda h: [cyl(M(h, T(0, -0.2, 0.4), S(0.12, 1.6, 0.12)), hexc('c8a040'), 0.2), cyl(M(h, T(0, 0.75, 0.4), S(0.9, 0.7, 0.9)), hexc('f0e0b0'), 0.6)]
def s4(t, d, G):
    sg = t / d
    items = loft(t) + character(M(T(0, 0, 0.6)), GRAN, dict(mouth='grin', eyes='happy', rarm=(1.8, -0.1), rprop=LAMP, larm=(0.4, 0.1)), t)
    c = frame_cam([(-2.0, 0, 0.6), (2.0, 0, 0.6)], (0, 0.1, 1), fov=40, margin=1.15, height=9.5)
    e = env(INDOOR, sun_col=(0.6, 0.5, 0.38), amb_sky=(0.46, 0.4, 0.36), lights=[((0, 8, 2), (1.2, 0.9, 0.5), 18), ((1.2, 6.0, 1.6), (1.4, 1.1, 0.6), 8)], shadow_center=(0, 2, 0), shadow_size=20)
    ov = [wc(t, 0.15, 'LONGEST TRIP', 'THE LOFT', 'missing for 3 hours', 'orange')]
    if sg > 0.65: ov.append((ui.label_tag('SOUVENIR: A LAMP', bg=(255, 255, 255), size=56), 540, 900))
    return dict(items=items, cam=c, env=e, ov=ov, cap_y=1640)

def s5(t, d, G):
    sg = t / d
    th = next((c0 for c0, c1, c in (G['seg']['caps'] if G.get('seg') else []) if 'head' in c.lower()), d * 0.75)
    look = t < th - 0.1
    a = math.sin(t * 6)
    if look:
        items = lounge(t) + couch(1.5, -1.5, hexc('3a4a6a')) + character(M(T(1.5, 0, 0.6), Ry(0.2 * a)), GRAN,
                     dict(lean=0.55, hpitch=0.5, mouth='flat', eyes='wide', larm=(1.0 + 0.4 * a, 0.3), rarm=(1.0 - 0.4 * a, 0.3)), t)
        ov = [wc(t, 0.15, 'TOTAL DISTANCE', '3.2 MILES', 'looking for his glasses', 'pink')]
        c = cam_lerp(((2.6, 6.6, 10.5), (1.5, 3.4, 0.4)), ((2.4, 6.4, 9.6), (1.5, 3.5, 0.4)), sg, (46, 44))
    else:
        items = lounge(t) + couch(1.5, -1.5, hexc('3a4a6a')) + character(M(T(1.5, 0, 0.6)), GRAN, dict(mouth='flat', eyes='open', larm=(0.4, 0.1), rarm=(0.4, 0.1)), t)
        ov = [(ui.stamp('THEY WERE ON HIS HEAD', bg=(200, 35, 45), size=78), 540, 470, 1.0, pop(t, th))]
        c = cam_lerp(((1.9, 6.2, 7.6), (1.5, 5.0, 0.6)), ((1.8, 6.1, 7.0), (1.5, 5.1, 0.6)), (t - th) / max(0.1, d - th), (40, 36))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s6(t, d, G):
    items = lounge(t) + gd(t, dict(mouth='flat', eyes='tired')) + kid(t, dict(mouth='open', eyes='wide'))
    ov = [C.choice_ov(t, d, "Grandad is top 1% in the world for...", 'Shed visits', 'Armchair naps')]
    return dict(items=items, cam=room_cam(t, d, 0.3), env=lounge_env(t), ov=ov, cap_y=1720)

def s7(t, d, G):
    sg = t / d
    items = lounge(t) + gd(t, dict(mouth='open', eyes='closed', hpitch=0.35, hroll=0.25, larm=(0.3, 0.2), rarm=(0.3, 0.2)))
    ov = [(ui.stamp("IT'S BOTH", bg=(20, 20, 30), fg=(255, 210, 60), size=100), 540, 400, 1.0, pop(t, 0.1)),
          (ui.label_tag('Z z z', bg=(255, 255, 255), size=60), 820 + int(20 * math.sin(t * 2)), 760)]
    if sg > 0.4: ov.append(wc(t, d * 0.4, 'GRANDAD IS IN THE', 'TOP 1%', 'worldwide (both)', 'purple', y=1180))
    return dict(items=items, cam=gd_cam(t, d), env=lounge_env(t), ov=ov, cap_y=1640)

def s8(t, d, G):
    sg = t / d
    dab = lambda h: [cyl(M(h, T(0, -0.3, 0.3), S(0.35, 1.0, 0.35)), hexc('d42a2a'), 0.1)]
    a = abs(math.sin(t * 8))
    items = lounge(t) + [box(M(T(0.0, 2.0, 1.6), S(4.0, 0.25, 2.6)), hexc('6a4a2a'))] + [box(M(T(q * 1.7, 1.0, 1.6), S(0.25, 2.0, 0.25)), hexc('5a3a22')) for q in (-1, 1)]
    items += [box(M(T(0.0, 2.15, 1.9), S(2.0, 0.04, 1.3)), WHITE, 0.2, 0)]
    items += character(M(T(0.0, 0, 0.0)), NAN, dict(mouth='grin', eyes='wide', rarm=(1.3 + 0.3 * a, -0.1), rprop=dab, larm=(1.0, 0.2)), t)
    c = cam_lerp(((0.6, 7.6, 10.5), (0.0, 5.0, 0.8)), ((0.5, 7.4, 9.6), (0.0, 5.1, 0.8)), sg, (46, 44))
    ov = [(wcard("NAN'S 2026 WRAPPED", 'BINGO', '365 days in a row', 'pink', 900, 440), 540, 430, 1.0, pop(t, 0.15))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s9(t, d, G):
    items = lounge(t) + gd(t, dict(mouth='smile', eyes='open')) + kid(t, dict(mouth='grin', eyes='happy'))
    ov = [wc(t, 0.1, 'YOUR 2026 WRAPPED', '???', 'comment yours below', 'blue')]
    return dict(items=items, cam=room_cam(t, d, 0.0), env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Everyone's posting their twenty twenty six Travel Wrapped. [up] So we made one for Grandad.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Countries visited. [flat] Zero.", fn=s2, pad=0.4, music=0.8, sfx=[(0.1, 'ding', 0.6)]),
    dict(say="[n] Top destination: the shed. [up] Four hundred and twelve trips.", fn=s3, sfx=[(0.1, 'ding', 0.6)]),
    dict(say="[n] Longest trip: the loft. [flat] Missing for three hours. [n] He came back with a lamp.", fn=s4, sfx=[(0.1, 'ding', 0.6)]),
    dict(say="[n] Total distance: three point two miles. [flat] All of it looking for his glasses. [drama] They were on his head.", fn=s5,
         sfx=lambda d, v: [(0.1, 'ding', 0.6), (d * 0.78, 'boom', 0.7)]),
    dict(say="[q] Grandad's top one percent. Is it A, shed visits, or B, armchair naps? [n] Three, two, one.", fn=s6, pad=0.6, sfx=[(0, 'pop', 0.5)]),
    dict(say="[n] It's both. [up] Top one percent. Worldwide.", fn=s7, music=1.1, sfx=[(0.05, 'boom', 0.7)]),
    dict(say="[n] Nan's Wrapped was one slide. [flat] Bingo. Three hundred and sixty five days.", fn=s8, sfx=[(0.1, 'ding', 0.6)]),
    dict(say="[n] Comment what your Wrapped would say.", fn=s9, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
