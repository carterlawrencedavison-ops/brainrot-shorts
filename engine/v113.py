"""Short 113 — Last day before Christmas: Mr Hale puts on the same film every year and nobody has ever seen the ending. YOU CHOOSE: run for the bus or stay. ~48s. Manual batch 2026-12-20, original voice."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v8 import chair
from v19 import SITC
from v17 import classroom, class_env, kids, hale, DESKS, LEO_I, LEO, SITK, pop

OUTFILE = 'Short 113 - The Christmas Film Nobody Has Seen the End Of.mp4'
HOOK = 'NOBODY HAS EVER SEEN THE ENDING'
HOOK_BG = (120, 30, 40)
MUSIC = 'xmas'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1130; HANDHELD = True; GRADE = True
CAP_FIX = {'Year 7': 'Year 7', 'forty minutes': '40 minutes', 'Forty-one minutes': '41 minutes', 'Forty one minutes': '41 minutes'}
HIGHLIGHT = ['film', 'ending', 'bell', 'lights', 'eleven', 'forty', 'bus']

def screen(t, mode='film', k=0.0):
    """big TV over the whiteboard"""
    out = [box(M(T(0, 6.4, -10.1), S(11.6, 6.4, 0.4)), (0.08, 0.08, 0.09), 0.1, 0.05)]
    if mode == 'off':
        out.append(box(M(T(0, 6.4, -9.88), S(11.0, 5.8, 0.05)), (0.02, 0.02, 0.03), 0.3, 0))
        return out
    # a snowy film scene: sky, hills, a tiny house, a hero silhouette
    sky = (0.25, 0.35, 0.7) if mode != 'climax' else (0.6, 0.3, 0.5)
    out += [box(M(T(0, 6.4, -9.88), S(11.0, 5.8, 0.05)), sky, 0.9, 0),
            box(M(T(0, 4.3, -9.84), S(11.0, 1.6, 0.05)), (0.9, 0.92, 0.98), 0.9, 0),
            box(M(T(-3.2, 5.4, -9.82), S(1.6, 1.4, 0.05)), (0.7, 0.3, 0.25), 0.9, 0),
            box(M(T(-3.2, 5.4, -9.80), S(0.5, 0.5, 0.05)), (1.0, 0.85, 0.4), 1.0, 0)]
    hx = 2.0 + 0.6 * math.sin(t * 0.7)
    turn = k if mode == 'climax' else 0
    out += [box(M(T(hx, 5.6, -9.80), S(0.7, 1.5, 0.05)), (0.08, 0.08, 0.1), 0.6, 0),
            box(M(T(hx, 6.65, -9.80), S(0.55 + 0.1 * turn, 0.55, 0.05)), (0.08, 0.08, 0.1) if turn < 0.5 else (0.85, 0.65, 0.5), 0.6, 0)]
    for i in range(10):
        r = random.Random(i)
        out.append(box(M(T(r.uniform(-5.3, 5.3), 9.0 - ((t * 0.8 + r.random() * 6) % 5.5), -9.78), S(0.12, 0.12, 0.04)), WHITE, 1.0, 0))
    return out

def back_cam(t, d):
    return cam_lerp(((4.5, 9.5, 13.0), (-0.5, 4.6, -6.5)), ((4.0, 9.0, 11.5), (-0.5, 4.8, -6.5)), t / d, (54, 52))

def faces_cam(t, d, k=0.0):
    x, z = DESKS[LEO_I]
    return cam_lerp(((x - 1.5, 5.6, z - 7.5), (x - 1.0, 3.6, z + 1.0)), ((x - 1.2, 5.4, z - 6.5), (x - 1.0, 3.7, z + 1.0)), k, (50, 46))

WATCH = lambda k: dict(SITK, mouth='flat', eyes='open', hpitch=-0.05)

def scene(t, mode='film', k=0.0, others=None, leo=None, skip=()):
    return classroom(t) + screen(t, mode, k) + kids(t, leo=leo or WATCH(0), others=others or WATCH, skip=skip)

def s1(t, d, G):
    sg = t / d
    items = scene(t) + hale(t, dict(rarm=(1.4, 0.2), rprop=lambda h: [box(M(h, T(0, -0.3, 0.35), S(0.35, 0.8, 0.15)), (0.15, 0.15, 0.17))]), pos=(-7.5, -7.0), yaw=0.6)
    ov = [(ui.label_tag('LAST DAY BEFORE CHRISTMAS', bg=(120, 30, 40), fg=(255, 255, 255), size=52), 540, 600)]
    if sg > 0.55: ov.append((ui.label_tag('SAME FILM. EVERY YEAR.', bg=(255, 255, 255), size=54), 540, 720, min(1, (sg - 0.55) * 8)))
    return dict(items=items, cam=back_cam(t, d), env=class_env(t, 0.6), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = scene(t)
    ov = [(ui.stamp('MINUTE 40', bg=(20, 20, 30), size=96), 540, 470, 1.0, pop(t, d * 0.45))] if sg > 0.45 else \
         [(ui.label_tag('SINCE YEAR 7', bg=(255, 255, 255), size=58), 540, 470)]
    return dict(items=items, cam=faces_cam(t, d, sg), env=class_env(t, 0.6), ov=ov)

def s3(t, d, G):
    sg = t / d
    caps = G['seg']['caps'] if G.get('seg') else []
    t9 = next((c0 for c0, c1, c in caps if '9' in c), d / 3); t10 = next((c0 for c0, c1, c in caps if '10' in c), 2 * d / 3)
    part = 0 if t < t9 - 0.15 else (1 if t < t10 - 0.15 else 2)
    k = [t / max(t9, 0.1), (t - t9) / max(t10 - t9, 0.1), (t - t10) / max(d - t10, 0.1)][part]
    if part == 0:
        panic = lambda i: dict(SITK, mouth='shock', eyes='wide', larm=(2.6, 0.5), rarm=(2.6, 0.5))
        items = scene(t, others=panic, leo=panic(0))
        fl = 0.35 if (t * 2.5) % 1 < 0.5 else 0.0
        ov = [(ui.label_tag('YEAR 8: FIRE ALARM', bg=(200, 35, 45), fg=(255, 255, 255), size=58), 540, 470)]
        return dict(items=items, cam=back_cam(t, d), env=class_env(t), ov=ov, flash=fl, flash_col=(255, 40, 40))
    if part == 1:
        items = scene(t, 'off', others=lambda i: dict(SITK, mouth='shock', eyes='wide'), leo=dict(SITK, mouth='shock', eyes='wide'))
        for i in range(14):
            r = random.Random(i); a = k * 1.5
            items.append(ball(M(T(r.uniform(-4, 4) * (0.4 + a), 7 + r.uniform(-1, 2) + a * 2, -9.5 + a * 2), S(0.6 + a)), (0.35, 0.35, 0.38), 0.0))
        ov = [(ui.label_tag('YEAR 9: PROJECTOR EXPLODED', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 470)]
        return dict(items=items, cam=back_cam(t, d), env=class_env(t), ov=ov, shake=0.03 if k < 0.3 else 0)
    items = classroom(t) + screen(t, 'off') + chair(-8, -9.4, 0.0) + hale(t, dict(SITC, mouth='open', eyes='closed', hpitch=0.6, lean=0.2), pos=(-8, -9.4), yaw=0.0)
    items += [box(M(T(-8, 2.1, -8.6), S(0.35, 0.15, 0.8)), (0.15, 0.15, 0.17))]
    for i in range(3):
        ph = (t * 0.7 + i / 3) % 1
        items.append(box(M(T(-7.4 + ph * 1.2, 6.5 + ph * 2.0, -9.0), S(0.5 * (0.5 + ph), 0.5 * (0.5 + ph), 0.1)), WHITE, 0.5, 0))
    ov = [(ui.label_tag('YEAR 10: ASLEEP ON THE REMOTE', bg=(255, 255, 255), size=54), 540, 470)]
    c = cam_lerp(((-5.0, 6.6, 0.5), (-8, 3.6, -8.0)), ((-5.4, 6.3, -0.5), (-8, 3.6, -8.0)), k, (44, 40))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640)

def s4(t, d, G):
    sg = t / d
    lock = lambda i: dict(SITK, mouth='flat', eyes='open', brows='angry', lean=0.15)
    if sg < 0.5:
        items = scene(t, others=lock, leo=lock(0))
        ov = [(ui.stamp('YEAR 11: LOCKED IN', bg=(60, 90, 220), size=92), 540, 470, 1.0, pop(t, 0.2))]
        return dict(items=items, cam=faces_cam(t, d, 0.5), env=class_env(t, 0.6), ov=ov)
    # Leo sticks a sign on the door
    items = classroom(t) + screen(t) + kids(t, others=lock, skip=(LEO_I,))
    items += [box(M(T(12.8, 3.6, 4.0), S(0.2, 7.2, 3.6)), hexc('8a5a3a'))]
    items += [box(M(T(12.6, 4.6, 4.0), S(0.05, 1.4, 2.2)), WHITE, 0.3, 0)]
    items += character(M(T(11.0, 0, 4.0), Ry(math.pi / 2)), dict(LEO), dict(mouth='grin', rarm=(1.8, 0.2), larm=(0.3, 0)), t)
    ov = [(ui.label_tag('DO NOT DISTURB. SERIOUSLY.', bg=(255, 255, 255), size=52), 540, 470)]
    c = cam_lerp(((4.5, 6.0, 9.5), (11.8, 4.0, 4.0)), ((5.5, 5.8, 8.5), (11.8, 4.2, 4.0)), (sg - 0.5) * 2, (46, 42))
    return dict(items=items, cam=c, env=class_env(t, 0.6), ov=ov)

def s5(t, d, G):
    sg = t / d
    bell = G['seg']['caps'] and any('bell' in c.lower() and c0 <= t for c0, c1, c in G['seg']['caps'])
    shock = lambda i: dict(SITK, mouth='shock' if bell else 'flat', eyes='wide' if bell else 'open', hyaw=0.6 * math.sin(t * 5 + i) if bell else 0)
    items = scene(t, others=shock, leo=shock(0))
    ov = [C.choice_ov(t, d, 'The bell goes at minute 41. Do you...', 'Run for the bus', 'Stay for the ending')]
    return dict(items=items, cam=faces_cam(t, d, 0.3), env=class_env(t, 0.6), ov=ov, cap_y=1720, shake=0.01 if bell else 0)

def s6(t, d, G):
    sg = t / d
    items = classroom(t) + screen(t) + kids(t, skip=(LEO_I,), others=lambda i: dict(SITK, mouth='flat'))
    run = ease(sg)
    items += character(M(T(2.2 + 9 * run, 0, 4.5), Ry(math.pi / 2)), LEO, dict(walk=2.0, mouth='open', eyes='wide', larm=(0.8, 0.2), rarm=(0.8, 0.2)), t)
    ov = [C.banner_ov(t, 'A', 'You ran for the bus')]
    if sg > 0.5: ov.append((ui.label_tag('ENDING: STILL UNKNOWN', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 620))
    return dict(items=items, cam=back_cam(t, d), env=class_env(t, 0.6), ov=ov)

def s7(t, d, G):
    sg = t / d
    dark = sg > 0.72
    wow = lambda i: dict(SITK, mouth='open' if sg > 0.35 else 'flat', eyes='wide', lean=0.2 * min(1, sg * 2))
    items = scene(t, 'climax' if not dark else 'off', k=min(1, max(0, (sg - 0.4) * 3)), others=wow, leo=wow(0))
    ov = [C.banner_ov(t, 'B', 'You stayed')]
    if dark:
        ov.append((ui.stamp('LIGHTS OFF', bg=(20, 20, 30), fg=(255, 210, 60), size=96), 540, 620, 1.0, pop(t, d * 0.72)))
    e = class_env(t, 0.6)
    if dark:
        e = env(INDOOR, sun_col=(0.05, 0.05, 0.08), amb_sky=(0.07, 0.07, 0.1), amb_gnd=(0.03, 0.03, 0.04), shadow_center=(0, 2, 0), shadow_size=24)
    return dict(items=items, cam=back_cam(t, d) if sg < 0.4 else faces_cam(t, d, sg), env=e, ov=ov)

def s8(t, d, G):
    items = scene(t, others=lambda i: dict(SITK, mouth='flat', eyes='tired'), leo=dict(SITK, mouth='flat', eyes='tired'))
    ov = [(ui.label_tag('DID YOU EVER SEE THE END?', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 520)]
    return dict(items=items, cam=faces_cam(t, d, 0.2), env=class_env(t, 0.6), ov=ov)

SHOTS = [
    dict(say="[n] Last day of school before Christmas. [up] Mr Hale puts a film on. [n] The same film. Every single year.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] We've watched it since Year 7. [flat] We've seen the first forty minutes. Four times.", fn=s2),
    dict(say="[n] Year 8, fire alarm. [n] Year 9, the projector exploded. [flat] Year 10, Mr Hale fell asleep on the remote.", fn=s3,
         sfx=lambda d, v: [(0.1, 'buzz', 0.4), (d * 0.36, 'boom', 0.7)]),
    dict(say="[n] Now it's Year 11. Last chance. [drama] We lock in. [n] Leo puts a sign on the door. Do not disturb. Seriously.", fn=s4),
    dict(say="[n] Forty one minutes. New territory. [up] Then the bell goes. [q] Do you run for the bus, or stay for the ending? [n] Three, two, one.", fn=s5,
         pad=0.6, sfx=lambda d, v: [(d * 0.36, 'ding', 0.7)]),
    dict(say="[n] A, you run for the bus. [flat] You'll never know how it ends.", fn=s6, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] B, you stay. [up] The music builds. The hero turns around. [drama] And the cleaner switches the lights off.", fn=s7,
         sfx=lambda d, v: [(d * 0.72, 'snap', 0.8)]),
    dict(say="[n] Comment if you ever saw the end of the Christmas film. [flat] We didn't.", fn=s8, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
