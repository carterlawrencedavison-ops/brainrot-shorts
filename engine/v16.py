"""Short 16 — Overthinking one text: 'ok.' (Paid Me No Mind overthinking trend)."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import bedroom, lounge, lounge_env, NAN

OUTFILE = 'Short 16 - He Replied Ok.mp4'
HOOK = 'HE REPLIED "OK." WITH A FULL STOP'
HOOK_BG = (30, 30, 40)
MUSIC = 'lofi'; BPM = 76; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 160
CAP_FIX = {'twenty twenty one': '2021', 'Three A M': '3 AM', 'Ok': 'OK', 'ok': 'ok'}
HIGHLIGHT = ['ok.', 'ok!', 'ok?', 'ok', 'him.', 'stop.', 'love.', 'long.', 'know.', 'driving!', 'emojis.', 'hard.']

SAM = dict(skin=SKIN, shirt=hexc('3a6ea5'), sleeve=hexc('3a6ea5'), pants=hexc('3a3f4a'), hair=(hexc('5c3317'), 'curly'), seed=1)

def bed_env(t, dark=False):
    e = env(INDOOR, sun_dir=(0.3, -1, -0.6), shadow_center=(0, 2, 0), shadow_size=16)
    if dark:
        e.update(sun_col=(0.16, 0.18, 0.32), amb_sky=(0.14, 0.15, 0.26), amb_gnd=(0.05, 0.05, 0.08), lights=[((-2, 7, 1), (0.6, 0.75, 1.3), 14)])
    else:
        e.update(sun_col=(0.7, 0.72, 0.8), amb_sky=(0.56, 0.58, 0.66))
    return e

SITB = dict(lleg=-1.5, rleg=-1.5, jump=0.1)

def sam_bed(t, pose=None, phone=True):
    root = M(T(-5, 0, -4.5), Ry(0.5))
    p = dict(SITB, mouth='flat', eyes='open')
    if phone: p.update(rarm=(1.3, -0.2), larm=(0.3, 0), hpitch=0.3, rprop=phone_prop((0.9, 0.95, 1.0)))
    p.update(pose or {})
    return character(root, SAM, p, t)

def chat(msgs, header='Callum'):
    return ui.phone_chat(header, '¶'.join(f'{a}§{b}' for a, b in msgs))

def bed_cam(t, d, close=False):
    if close:
        return cam_lerp(((-1.6, 5.8, 1.0), (-5, 4.6, -4.5)), ((-2.0, 5.7, 0.2), (-5, 4.7, -4.5)), t / d, (40, 36))
    return cam_lerp(((1.5, 7, 6), (-4.5, 3.4, -4.5)), ((1.0, 6.7, 5), (-4.5, 3.6, -4.5)), t / d, (48, 46))

def s1(t, d, G):
    sg = t / d
    items = bedroom(t) + sam_bed(t, dict(mouth='grin' if sg < 0.4 else 'flat', eyes='open' if sg < 0.8 else 'wide'))
    msgs = [('r', 'you still coming round on christmas eve?')]
    if sg > 0.55: msgs.append(('l', 'ok.'))
    ov = [(chat(msgs), 540, 400, 1.0, 0.85)]
    if 0.35 < sg < 0.55: ov.append((ui.label_tag('5 HOURS LATER', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 980))
    return dict(items=items, cam=bed_cam(t, d), env=bed_env(t), ov=ov, cap_y=1660)

def ok_card(style):
    return ui.stamp(style, bg=(250, 250, 252), fg=(20, 20, 20), size=150, rot=0)

def s2(t, d, G):
    sg = t / d
    items = bedroom(t) + sam_bed(t, dict(mouth='flat', eyes='wide', brows='up'))
    ov = [(ok_card('ok.'), 540, 560, 1.0, 1 + 0.08 * math.sin(t * 3))]
    if sg < 0.45: ov[0] = (ui.stamp('ok!', bg=(250, 250, 252), fg=(150, 150, 150), size=150, rot=0), 540, 560, 0.7)
    return dict(items=items, cam=bed_cam(t, d, True), env=bed_env(t), ov=ov, cap_y=1660, vig=0.5)

def s3(t, d, G):
    sg = t / d
    k = 0 if sg < 0.3 else (1 if sg < 0.5 else (2 if sg < 0.7 else 3))
    faces = [dict(mouth='grin', eyes='happy'), dict(mouth='flat'), dict(mouth='shock', eyes='wide', brows='up'), dict(mouth='sad', eyes='tired', brows='sad')]
    items = bedroom(t) + sam_bed(t, faces[k])
    labels = ['ok!', 'ok.', 'ok?', 'ok.']
    lt = t - [0, 0.3, 0.5, 0.7][k] * d
    ov = [(ok_card(labels[k]), 540, 560, 1.0, 1 + 0.25 * (1 - eout(lt / 0.2)))] if sg > 0.18 else []
    return dict(items=items, cam=bed_cam(t, d, True), env=bed_env(t, dark=k == 3), ov=ov, cap_y=1660, shake=0.02 * k)

def s4(t, d, G):
    items = bedroom(t) + sam_bed(t, dict(mouth='flat', eyes='wide', brows='angry'), phone=True)
    c = cam_lerp(((-0.5, 6.5, 3.5), (-5, 4.2, -4.5)), ((-1.5, 6.0, 1.5), (-5, 4.4, -4.5)), t / d, (46, 42))
    ov = [(ui.stamp('THEORY: CALLUM HATES HIM', bg=(200, 30, 40), size=60), 540, 470, min(1, (t - d * 0.45) / 0.2))] if t > d * 0.45 else []
    return dict(items=items, cam=c, env=bed_env(t, dark=True), ov=ov, vig=0.6)

def evidence_board(t, k=1.0):
    out = [box(M(T(4, 6, -9.5), S(9, 6, 0.3)), hexc('b08a5a'), 0, 0.1)]
    rng = random.Random(5)
    pts = []
    for i in range(int(10 * k) + 1):
        x = 4 + rng.uniform(-3.8, 3.8); y = 6 + rng.uniform(-2.4, 2.4)
        pts.append((x, y))
        out.append(box(M(T(x, y, -9.3), Rz(rng.uniform(-0.2, 0.2)), S(1.3, 1.0, 0.04)), WHITE, 0.2, 0.02))
        out.append(box(M(T(x + 0.1, y + 0.1, -9.27), S(0.9, 0.1, 0.02)), (0.2, 0.2, 0.25), 0, 0))
        out.append(box(M(T(x, y + 0.45, -9.25), S(0.15, 0.15, 0.06)), (0.9, 0.1, 0.1)))
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        L = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1)
        out.append(box(M(T((x1 + x2) / 2, (y1 + y2) / 2 + 0.45, -9.22), Rz(a), S(L, 0.06, 0.03)), (0.9, 0.1, 0.1), 0.5, 0))
    return out

def s5(t, d, G):
    k = min(1, t / (d * 0.8))
    items = bedroom(t) + evidence_board(t, k)
    items += character(M(T(0.8, 0, -5.0), Ry(math.pi - 0.6)), SAM, dict(rarm=(2.3, 0.2), larm=(0.4, 0), mouth='flat', brows='angry'), t)
    c = cam_lerp(((4, 6, 6), (4, 5.6, -9)), ((4, 6, 4), (4, 5.8, -9)), t / d, (48, 44))
    return dict(items=items, cam=c, env=bed_env(t, dark=True), vig=0.55)

def s6(t, d, G):
    items = bedroom(t) + sam_bed(t, dict(mouth='flat', eyes='wide', sweat=True))
    lines = int(min(11, 1 + t / d * 12))
    from PIL import Image, ImageDraw
    w, h = 760, 900
    img = ui.rounded(w, h, 40, (250, 250, 252, 255), (30, 30, 30, 255), 8)
    dr = ImageDraw.Draw(img)
    dr.text((40, 30), 'Draft to Callum', font=ui.font(46, 2), fill=(30, 30, 30))
    for i in range(lines):
        y = 110 + i * 70
        dr.rounded_rectangle((40, y, w - 40 - (i * 37 % 160), y + 40), 12, fill=(200, 205, 215))
    ov = [(ui.drop_shadow(img), 540, 620, 1.0, 0.85),
          (ui.label_tag(f'PARAGRAPHS: {lines}', bg=(20, 20, 30), fg=(255, 210, 60), size=50), 540, 1050)]
    return dict(items=items, cam=bed_cam(t, d), env=bed_env(t, dark=True), ov=ov, cap_y=1660)

def s7(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(-1.6, 0, 1.4)), NAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='smile', talk=0.6 if sg > 0.65 else 0, eyes='happy' if sg > 0.65 else 'open'), t)
    items += character(M(T(2.2, 0, 3.2), Ry(-0.9)), SAM, dict(mouth='open' if sg < 0.6 else 'flat', talk=0.7 if 0.15 < sg < 0.6 else 0, rarm=(1.3, -0.2),
                                                           rprop=phone_prop((0.9, 0.95, 1.0))), t)
    c = cam_lerp(((-0.6, 6.2, 18), (0.3, 3.4, 2.2)), ((-0.4, 6.0, 16.5), (0.3, 3.5, 2.2)), sg, (48, 46))
    return dict(items=items, cam=c, env=lounge_env(t))

def s8(t, d, G):
    items = bedroom(t)
    root = M(T(-5, 2.6, -5.5), Rx(-math.pi / 2), T(0, 0, 0))
    items += character(M(T(-5, 2.8, -3.0), Rx(-math.pi / 2)), SAM, dict(eyes='wide', mouth='flat', talk=0.3 if t > d * 0.6 else 0, larm=(0, 0.1), rarm=(0, 0.1)), t)
    c = dict(eye=(-5.0, 15.0, -5.9), target=(-5, 2.8, -6.0), fov=lerp(50, 40, ease(t / d)), up=(0, 0, -1))
    ov = [(ui.label_tag('3:00 AM', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 300)]
    return dict(items=items, cam=c, env=bed_env(t, dark=True), ov=ov, vig=0.65)

def s9(t, d, G):
    sg = t / d
    items = bedroom(t) + sam_bed(t, dict(mouth='grin' if sg > 0.4 else 'flat', eyes='happy' if sg > 0.4 else 'tired'))
    msgs = [('l', 'ok.'), ('l', "sorry mate was driving!!"), ('l', "can't wait for christmas eve 🎄🎄🎄".replace(' 🎄🎄🎄', ' !!!'))]
    ov = [(chat(msgs[:1 + (sg > 0.15) + (sg > 0.45)]), 540, 420, 1.0, 0.85)]
    return dict(items=items, cam=bed_cam(t, d), env=bed_env(t), ov=ov, cap_y=1660)

def s10(t, d, G):
    items = bedroom(t) + sam_bed(t, dict(mouth='smile', eyes='open'))
    msgs = [('l', "can't wait for christmas eve !!!"), ('r', 'ok.')]
    ov = [(chat(msgs[:1 + (t > d * 0.25)]), 540, 360, 1.0, 0.8)]
    return dict(items=items, cam=bed_cam(t, d, True), env=bed_env(t), ov=ov, cap_y=1660)

SHOTS = [
    dict(say="[n] Sam texted his best mate, [up] you still coming round on Christmas Eve? [n] Five hours later, he got a reply. [flat] Ok.", fn=s1,
         sfx=lambda d, v: [(0.2, 'pop', 0.5), (d * 0.55, 'notif', 0.7)]),
    dict(say="[n] Not okay with an exclamation mark. [drama] Just, ok. [flat] With a full stop.", fn=s2, music=0.3, sfx=[(0.2, 'boom', 0.5)]),
    dict(say="[n] So Sam reads it again. [hype] Ok! [n] Ok. [q] Ok? [sad] Ok.", fn=s3, music=0.2,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.4), (d * 0.5, 'pop', 0.4), (d * 0.7, 'boom', 0.5)]),
    dict(say="[n] By midnight, Sam has a theory. [drama] Callum hates him. [n] Has probably hated him since year seven.", fn=s4, music=0.0, sfx=lambda d, v: [(d * 0.45, 'boom', 0.7)]),
    dict(say="[n] He builds an evidence board. [fast] Red string. Screenshots. A timeline of every full stop Callum has used since twenty twenty one.", fn=s5,
         music=0.6, sfx=[(0.3 + i * 0.45, 'snap', 0.4) for i in range(8)]),
    dict(say="[n] He drafts an apology. [q] For what? [flat] He doesn't know. [n] It's eleven paragraphs long.", fn=s6, music=0.5,
         sfx=[(0.2 + i * 0.3, 'snap', 0.2) for i in range(12)]),
    dict(say="[n] He asks his nan. [q] Nan, what does ok with a full stop mean? [n] Nan says, [flat] it means ok, love. [n] Sam does not believe Nan.", fn=s7, music=0.8,
         sfx=lambda d, v: [(d - 0.7, 'ding', 0.5)]),
    dict(say="[n] He doesn't sleep. [drama] Three A M, he's still staring at the ceiling, [whisper] whispering, ok.", fn=s8, music=0.0, pad=0.8),
    dict(say="[n] Next morning, Callum texts. [hype] Sorry mate, was driving! Can't wait for Christmas Eve! [n] With three exclamation marks.", fn=s9,
         music=1.1, sfx=lambda d, v: [(d * 0.15, 'notif', 0.7), (d * 0.45, 'notif', 0.7)]),
    dict(say="[up] So Sam replies. | [flat] Ok. [n] Comment if you've overthought a text this hard.", fn=s10, pad=1.4, music=1.0,
         sfx=lambda d, v: [(d * 0.25, 'pop', 0.6)]),
]
