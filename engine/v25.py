"""Short 25 — 'We should all meet up before Christmas': six weeks of group chat planning, nobody turns up."""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui
from v3 import bedroom
from v19 import pop

OUTFILE = 'Short 25 - We Should All Meet Up.mp4'
HOOK = '"WE SHOULD ALL MEET UP BEFORE CHRISTMAS"'
HOOK_BG = (40, 140, 90)
MUSIC = 'lofi'; BPM = 82; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 250
CAP_FIX = {'three days': '3 days', 'twenty third': '23rd', 'Seven thirty': '7:30', 'seven thirty': '7:30'}
HIGHLIGHT = ['yes.', 'yes!', 'callum.', 'callum', 'josh', 'nine', 'late.', 'where?', 'mates.', 'cousin,', 'cousin', 'weekends.']

ME = dict(skin=SKIN, shirt=hexc('3a6ea5'), sleeve=hexc('3a6ea5'), pants=hexc('3a3f4a'), hair=(hexc('3a2a1a'), 'spiky'), seed=51)
COUSIN = dict(skin=SKIN3, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'curly'), beard=hexc('111111'), seed=52)
BARMAN = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, tie=hexc('111111'), pants=hexc('2b2f3a'), hair=(hexc('8a3a1a'), 'flat'), beard=hexc('8a3a1a'), seed=53)

def chat(msgs, header='THE LADS (9)'):
    return ui.phone_chat(header, '¶'.join(f'{a}§{b}' for a, b in msgs))

def bed_env(t):
    e = env(INDOOR, sun_dir=(0.3, -1, -0.6), shadow_center=(0, 2, 0), shadow_size=16)
    e.update(sun_col=(0.7, 0.72, 0.8), amb_sky=(0.56, 0.58, 0.66))
    return e

def me_bed(t, pose):
    p = dict(lleg=-1.5, rleg=-1.5, jump=0.1, rarm=(1.3, -0.2), larm=(0.3, 0), hpitch=0.3, rprop=phone_prop((0.9, 0.95, 1.0)), mouth='flat')
    p.update(pose)
    return bedroom(t) + character(M(T(-5, 0, -4.5), Ry(0.5)), ME, p, t)

def bed_cam(t, d):
    return cam_lerp(((1.0, 7.5, 9), (-4.5, 3.6, -4.5)), ((0.6, 7.2, 7.8), (-4.5, 3.8, -4.5)), t / d, (48, 46))

def week_tag(n):
    return (ui.label_tag(f'WEEK {n}', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 300)

def chat_shot(t, d, msgs, week, face, reveal=None, extra=None):
    sg = t / d
    n = len(msgs) if reveal is None else max(1, min(len(msgs), 1 + int(sg * reveal)))
    items = me_bed(t, face)
    ov = []
    if week: ov.append(week_tag(week))
    ov.append((chat_cached(tuple(msgs[:n])), 540, 700, 1.0, 0.85))
    if extra: ov += extra
    return dict(items=items, cam=bed_cam(t, d), env=bed_env(t), ov=ov, cap_y=1660)

import functools
@functools.lru_cache(maxsize=64)
def chat_cached(msgs):
    return chat(list(msgs))

def s1(t, d, G):
    msgs = [('l', 'we should all meet up before christmas'), ('l', 'yes!!'), ('l', 'deffo'), ('r', '100%'), ('l', "i'm in"), ('l', 'yesss')]
    return chat_shot(t, d, msgs, None, dict(mouth='grin', eyes='happy'), reveal=7,
                     extra=[(ui.label_tag('NOVEMBER', bg=(40, 140, 90), fg=(255, 255, 255), size=60), 540, 1240)])

def s2(t, d, G):
    msgs = [('l', "can't do weekends"), ('l', 'weekends are bad for me too'), ('l', 'weekdays are worse tbh'), ('r', 'so... never?')]
    return chat_shot(t, d, msgs, 1, dict(mouth='flat'), reveal=4.5)

def s3(t, d, G):
    sg = t / d
    items = me_bed(t, dict(mouth='flat', eyes='tired'))
    from PIL import Image, ImageDraw
    ov = [week_tag(2), (poll_card(), 540, 720, 1.0, 0.85)]
    if sg > 0.55: ov.append((ui.stamp('THERE ARE 9 OF US', bg=(200, 30, 40), size=80), 540, 1220, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=bed_cam(t, d), env=bed_env(t), ov=ov, cap_y=1660)

@functools.lru_cache(maxsize=2)
def poll_card():
    from PIL import ImageDraw
    w, h = 820, 620
    img = ui.rounded(w, h, 36, (250, 250, 252, 255), (30, 30, 30, 255), 6)
    d = ImageDraw.Draw(img)
    d.text((40, 30), 'POLL: when are we free?', font=ui.font(46, 2), fill=(30, 30, 30))
    opts = [('Fri 13th', 1), ('Sat 14th', 0), ('Fri 20th', 2), ('Mon 23rd', 1)]
    for i, (o, v) in enumerate(opts):
        y = 130 + i * 115
        d.rounded_rectangle((40, y, w - 40, y + 90), 20, outline=(200, 200, 210), width=4)
        d.rounded_rectangle((40, y, 40 + int((w - 80) * v / 4), y + 90), 20, fill=(60, 160, 100))
        d.text((70, y + 20), o, font=ui.font(42, 2), fill=(30, 30, 30))
        d.text((w - 130, y + 20), f'{v}', font=ui.font(46), fill=(30, 30, 30))
    d.text((40, h - 60), '4 votes', font=ui.font(36, 2), fill=(130, 130, 140))
    return ui.drop_shadow(img)

def s4(t, d, G):
    msgs = [('r', 'ok the 23rd works for everyone'), ('l', 'yes'), ('l', 'yes'), ('l', 'yes'), ('l', 'callum: cant do the 23rd sorry lads')]
    sg = t / d
    return chat_shot(t, d, msgs, 3, dict(mouth='grin' if sg < 0.6 else 'flat', eyes='happy' if sg < 0.6 else 'tired'), reveal=5.5)

def s5(t, d, G):
    msgs = [('l', 'callum: actually i CAN do the 23rd'), ('r', 'amazing'), ('l', "josh: oh i can't now")]
    sg = t / d
    return chat_shot(t, d, msgs, 4, dict(mouth='grin' if sg < 0.55 else 'flat', eyes='open' if sg < 0.55 else 'tired', brows='angry' if sg > 0.6 else None), reveal=3.5)

def pub(t):
    items = room(floor=hexc('6b4430'), wall=hexc('5a2a22'), wall2=hexc('4a2420'), w=26, d=22, h=11)
    items += [box(M(T(-6, 1.8, -7), S(10, 3.6, 2.0)), hexc('5b3a22'), 0, 0.1), box(M(T(-6, 3.65, -7), S(10.4, 0.2, 2.4)), hexc('3a2414'))]
    for i in range(6):
        items.append(box(M(T(-10 + i * 1.6, 5.5, -10.3), S(0.5, 1.2, 0.5)), [hexc('3a8f4a'), hexc('8a3a1a'), hexc('c9a227')][i % 3], 0.2, 0.05))
    items += [box(M(T(-6, 7.2, -10.4), S(10, 0.2, 0.8)), hexc('3a2414'))]
    for x, z in ((4, -3), (4, 4), (-4, 4)):
        items += [cyl(M(T(x, 2.8, z), S(3.4, 0.2, 3.4)), hexc('6b4430')), cyl(M(T(x, 1.4, z), S(0.4, 2.8, 0.4)), hexc('3a2414'))]
    for i in range(12):
        cols = [(1, .3, .2), (.3, 1, .4), (1, .85, .3), (.4, .6, 1)]
        items.append(ball(M(T(-12 + i * 2.2, 9.8 - 0.3 * math.sin(i), -10.4), S(0.35)), cols[(i + int(t * 2)) % 4], 1.0))
    items += [box(M(T(10, 3.5, -10.6), S(3.0, 6.0, 0.2)), hexc('3a2414')), box(M(T(10, 6.8, -10.55), S(3.0, 0.6, 0.1)), hexc('c9a227'), 0.4)]
    return items

def pub_env(t):
    return env(INDOOR, sun_col=(0.45, 0.38, 0.32), amb_sky=(0.42, 0.34, 0.28), amb_gnd=(0.22, 0.16, 0.12),
               lights=[((-6, 7, -6), (1.2, 0.75, 0.4), 14), ((4, 7, 2), (1.1, 0.7, 0.4), 14)], shadow_center=(0, 2, 0), shadow_size=24)

def table_seats(x, z):
    out = []
    for i in range(6):
        a = i * math.pi / 3
        out += [cyl(M(T(x + 2.6 * math.cos(a), 0.9, z + 2.6 * math.sin(a)), S(0.9, 1.8, 0.9)), hexc('3a2414'))]
    return out

def s6(t, d, G):
    sg = t / d
    items = pub(t) + table_seats(4, -3)
    items += [box(M(T(4, 2.95, -3), S(1.4, 0.06, 0.9)), WHITE, 0.2, 0.01)]
    items += character(M(T(-6, 0, -9)), BARMAN, dict(mouth='smile', rarm=(1.2, -0.2), rprop=lambda h: [cyl(M(h, T(0, -0.3, 0.5), S(0.4, 0.7, 0.4)), (0.85, 0.55, 0.15), 0.2)]), t)
    c = cam_lerp(((9, 8, 17), (0, 3.5, -4)), ((8.4, 7.8, 15.5), (0, 3.6, -4)), sg, (46, 44))
    ov = [week_tag(5), (ui.label_tag('TABLE FOR 9 · 7:30PM', bg=(40, 140, 90), fg=(255, 255, 255), size=56), 540, 420)]
    return dict(items=items, cam=c, env=pub_env(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    walk = min(1, t / (d * 0.45))
    items = pub(t) + table_seats(4, -3)
    items += character(M(T(lerp(10, 5.5, ease(walk)), 0, lerp(-8.5, 0.2, ease(walk))), Ry(-0.6 if walk < 1 else math.pi + 0.3)), ME,
                       dict(walk=t * 2 if walk < 1 else 0, mouth='grin' if walk < 1 else 'flat', eyes='open' if walk < 1 else 'wide'), t)
    if sg > 0.55:
        items += character(M(T(4 + 2.6 * math.cos(-2.1), 0, -3 + 2.6 * math.sin(-2.1)), Ry(0.5)), COUSIN,
                           dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='smile', rarm=(2.6, -0.4)), t)
    c = cam_lerp(((-4, 8, 14), (5, 3.5, -2.5)), ((-3.6, 7.8, 13), (5, 3.6, -2.5)), sg, (48, 46))
    ov = [(ui.label_tag('THE 23RD · 7:30PM', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 300)]
    if sg > 0.6: ov.append((ui.stamp("JOSH'S COUSIN?", bg=(224, 160, 48), fg=(20, 20, 20), size=86), 540, 480, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=pub_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = pub(t) + table_seats(4, -3)
    a = -2.1
    items += character(M(T(4 + 2.6 * math.cos(a), 0, -3 + 2.6 * math.sin(a)), Ry(0.5)), COUSIN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat'), t)
    items += character(M(T(4 + 2.6 * math.cos(1.2), 0, -3 + 2.6 * math.sin(1.2)), Ry(math.pi + 0.4)), ME, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='tired',
                       rarm=(1.6, -0.2), rprop=phone_prop((0.9, 0.95, 1.0))), t)
    msgs = [('l', 'running 5 mins late'), ('l', 'running late lads'), ('l', 'on my way!!'), ('l', 'just leaving now'), ('l', 'wait is it tonight??')]
    n = max(1, min(5, 1 + int(sg * 5.5)))
    c = cam_lerp(((-9, 10, 11), (3.8, 2.6, -2.8)), ((-8.4, 9.7, 10.2), (3.8, 2.7, -2.8)), sg, (46, 44))
    ov = [(chat_cached(tuple(msgs[:n])), 540, 520, 1.0, 0.72)]
    return dict(items=items, cam=c, env=pub_env(t), ov=ov, cap_y=1660)

def s9(t, d, G):
    sg = t / d
    items = pub(t) + table_seats(4, -3)
    pints = lambda h: [cyl(M(h, T(0, -0.3, 0.5), S(0.4, 0.7, 0.4)), (0.85, 0.55, 0.15), 0.2), cyl(M(h, T(0, 0.08, 0.5), S(0.42, 0.12, 0.42)), (0.97, 0.95, 0.9))]
    items += character(M(T(3.2, 0, -1.6), Ry(-0.8)), COUSIN, dict(mouth='grin', eyes='happy', talk=0.6, rarm=(2.4, -0.3), rprop=pints, larm=(1.0, 0.8)), t)
    items += character(M(T(5.6, 0, -0.8), Ry(0.8 + math.pi * 0.0 - 1.6)), ME, dict(mouth='grin', eyes='happy', rarm=(2.4, -0.3), rprop=pints, larm=(1.0, 0.8)), t)
    for i in range(3):
        y = 6.5 + ((t * 1.1 + i * 0.6) % 2)
        items.append(box(M(T(3.8 + i * 0.6, y, -1.2), Rz(math.pi / 4), S(0.45, 0.45, 0.15)), hexc('ff4f7a'), 0.6))
    c = cam_lerp(((4.4, 7.2, 14.5), (4.4, 4.2, -1.2)), ((4.4, 7.0, 13.2), (4.4, 4.3, -1.2)), sg, (44, 42))
    ov = [(ui.label_tag('NEW GROUP CHAT: THE LADS (2)', bg=(40, 140, 90), fg=(255, 255, 255), size=50), 540, 420)] if sg > 0.5 else []
    return dict(items=items, cam=c, env=pub_env(t), ov=ov)

def s10(t, d, G):
    msgs = [('l', 'we should all meet up after christmas'), ('l', 'yes!!'), ('l', 'deffo'), ('l', '100%')]
    sg = t / d
    return chat_shot(t, d, msgs, None, dict(mouth='flat', eyes='tired'), reveal=5,
                     extra=[(ui.label_tag('DECEMBER 27TH', bg=(200, 30, 40), fg=(255, 255, 255), size=60), 540, 300)])

SHOTS = [
    dict(say="[n] November. The lads group chat. [up] Someone says, we should all meet up before Christmas. [hype] Everyone says yes.", fn=s1,
         sfx=lambda d, v: [(d * k / 7, 'notif', 0.4) for k in range(1, 6)]),
    dict(say="[n] Week one. Nobody can do weekends. [q] Weekdays are worse. [flat] So, never then. [n] Someone sends a gif. Nobody replies for three days.", fn=s2, music=0.6,
         sfx=lambda d, v: [(d * k / 4.5, 'notif', 0.4) for k in range(1, 4)]),
    dict(say="[n] Week two. Someone makes a poll. [up] Four people vote. [drama] There are nine of us.", fn=s3, music=0.5,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.6)]),
    dict(say="[n] Week three. The twenty third works for everyone. [hype] Everyone! [flat] Except Callum.", fn=s4, music=0.7,
         sfx=lambda d, v: [(d * k / 5.5, 'notif', 0.4) for k in range(1, 5)]),
    dict(say="[n] Week four. Callum can do the twenty third now. [up] Amazing. [flat] Now Josh can't. [q] Josh doesn't say why. [n] Josh never says why.", fn=s5, music=0.6,
         sfx=lambda d, v: [(d * k / 3.5, 'notif', 0.4) for k in range(1, 3)]),
    dict(say="[n] Week five. We actually book it. [up] Table for nine, seven thirty, at the pub. [flat] I put my good shirt on.", fn=s6, music=0.9),
    dict(say="[n] The night arrives. I walk in. [whisper] It's just me. [n] And Josh's cousin, [flat] who isn't even in the group chat.", fn=s7, music=0.4,
         sfx=lambda d, v: [(d * 0.6, 'scratch', 0.5)]),
    dict(say="[n] Everyone else is running late. [q] Running from where? [flat] One of them asks if it's tonight.", fn=s8, music=0.5,
         sfx=lambda d, v: [(d * k / 5.5, 'notif', 0.4) for k in range(1, 5)]),
    dict(say="[n] Four hours later, me and Josh's cousin are best mates. [up] We've got our own group chat now. [hype] We meet up every week.", fn=s9,
         music=1.1, sfx=[(0.2, 'cheer', 0.4)]),
    dict(say="[n] Meanwhile, the lads have a new plan. [up] We should all meet up after Christmas. [flat] Everyone says yes. [q] Tag the mate who always cancels.", fn=s10,
         pad=1.4, music=1.0),
]
