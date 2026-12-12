"""Short 6 — The 1 in 137,600 token grind (Fortnite pirate shop token + 'paws at you hop online' + Wrapped season)."""
import math, random
from common import *
from lib2 import *
import ui
from PIL import Image, ImageDraw
from v3 import MUM, dog

OUTFILE = 'Short 6 - The 1 in 137600 Token.mp4'
HOOK = 'HE OPENED 90,000 CHESTS FOR THIS'
HOOK_BG = (230, 150, 20)
MUSIC = 'trap'; BPM = 130; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 60
CAP_FIX = {'One in a hundred and thirty seven thousand, six hundred': '1 in 137,600', 'Forty thousand minutes': '40,000 minutes',
           'ninety thousand and one': '90,001', 'Chest ninety thousand': 'Chest 90,000', 'Chest one hundred': 'Chest 100',
           'Chest five hundred': 'Chest 500', 'Chest two thousand': 'Chest 2,000'}
HIGHLIGHT = ['token.', 'token!', 'nothing.', 'bandage.', 'paws', 'online.', 'gold!', 'pickaxe.', 'first', 'try.', 'one.', 'busy.',
             'cat.', 'eyes.', 'school.', 'sound.', '137,600', '90,001.', 'free']

LEO = dict(skin=SKIN, shirt=hexc('6a3cc9'), sleeve=hexc('6a3cc9'), pants=hexc('2b2f3a'), shoes=WHITE, hair=(hexc('7a4a24'), 'spiky'),
           headphones=hexc('1c1c1c'), seed=1)
SIS = dict(skin=SKIN, shirt=hexc('ff8fb8'), pants=hexc('7ea7d8'), hair=(hexc('7a4a24'), 'bun'), scale=0.72, seed=4)

def room_env(dark=0.0, screen=(0.3, 0.5, 1.0)):
    L = [((0, 5.5, -6), tuple(c * 1.5 for c in screen), 16), ((-6, 11, -8), (0.6, 0.3, 0.9), 14)]
    return env(INDOOR, sun_col=lerpv((0.45, 0.42, 0.5), (0.12, 0.12, 0.2), dark), amb_sky=lerpv((0.42, 0.4, 0.5), (0.14, 0.14, 0.22), dark),
               amb_gnd=(0.15, 0.13, 0.15), lights=L, shadow_center=(0, 2, -2), shadow_size=14)

SITP = dict(lleg=-1.5, rleg=-1.5, jump=0.3, larm=(1.05, -0.35), rarm=(1.05, -0.35))

def leo_sit(t, extra=None, controller=True):
    p = dict(SITP)
    if controller:
        p['rprop'] = lambda h: [box(M(h, T(-0.7, -0.1, 0.4), S(1.5, 0.35, 0.7)), (0.12, 0.12, 0.14), 0, 0.08)]
    p.update(extra or {})
    return gamer_chair(0, -2, math.pi) + character(M(T(0, 0, -2.1), Ry(math.pi)), LEO, p, t)

def back_cam(t, d):
    return cam_lerp(((5.5, 8.5, 6), (-0.5, 4.6, -6.5)), ((4.8, 8.2, 5.2), (-0.5, 4.8, -6.5)), t / d, (52, 48))

def front_cam(t, d, tight=False):
    if tight:
        return cam_lerp(((5.2, 6.2, -6.4), (0, 5.0, -2.2)), ((4.6, 6.0, -6.0), (0, 5.1, -2.2)), t / d, (42, 39))
    return cam_lerp(((6.5, 6.6, -6.8), (-0.3, 4.4, -2.4)), ((6.0, 6.4, -6.4), (-0.3, 4.6, -2.4)), t / d, (50, 48))

def s1(t, d, G):
    items = stars(200, 120, 2, t) + token(M(T(0, 5 + 0.3 * math.sin(t * 2), 0), S(2.2)), t * 1.6)
    items += [box(M(T(0, 5, 0), Ry(t), Rz(t * 0.7), S(9, 0.06, 0.06)), (1, .9, .4), 0.8, 0) for _ in range(1)]
    c = cam_lerp(((0, 5, 18), (0, 5, 0)), ((0, 5, 13), (0, 5, 0)), t / d, (46, 44))
    e = env(INDOOR, sky_top=(0.05, 0.02, 0.1), sky_bot=(0.2, 0.08, 0.25), sun_col=(1, 0.9, 0.7), amb_sky=(0.5, 0.45, 0.4),
            fog=(0.05, 0.02, 0.1), fog_d=0.001, lights=[((3, 8, 6), (1.5, 1.2, 0.6), 20)], shadow=False)
    ov = [(ui.stamp('1 IN 137,600', bg=(240, 180, 20), fg=(20, 20, 20), size=110), 540, 640, min(1, t / 0.2), 1 + 0.25 * (1 - eout(t / 0.3)))]
    return dict(items=items, cam=c, env=e, ov=ov, vig=0.5)

def s2(t, d, G):
    items = gamer_room(t) + leo_sit(t, dict(mouth='grin', brows='angry'))
    c = front_cam(t, d)
    if t > d * 0.55:
        c = cam((6, 8, 6), (-1.5, 3.5, -1), 50)
        items += [box(M(T(-3.5, 1.4, 1.5), S(3, 2.8, 1.5)), hexc('3a6ea5')), box(M(T(-3.5, 3.2, 1.5), S(2.6, 0.8, 1.2)), hexc('3a6ea5'))]  # school bag
    return dict(items=items, cam=c, env=room_env())

def game_world(t, opened, chest_x=0, glow=(1.0, 0.85, 0.3)):
    items = ground(hexc('5fbf4a'))
    rng = random.Random(8)
    for i in range(10):
        x, z = rng.uniform(-30, 30), rng.uniform(-40, -10)
        items += [box(M(T(x, 2, z), S(1.2, 4, 1.2)), hexc('7a4e2c')), box(M(T(x, 5.6, z), Ry(i), S(4.5, 3.5, 4.5)), hexc('3f9d3a'), 0, 0.3)]
    items += chest(M(T(chest_x, 0, 0)), opened, glow)
    return items

GAME = env(DAY, sky_top=(0.25, 0.55, 1.0), sky_bot=(0.7, 0.88, 1.0), shadow_center=(0, 0, 0), shadow_size=14)

def s3(t, d, G):
    k = min(2, int(3 * t / d)); lt = t - k * d / 3
    op = ease(lt / 0.4)
    items = game_world(t, op)
    reward = [None, None, 'bandage'][k]
    if op > 0.6 and reward == 'bandage':
        items += [box(M(T(0, 3.2 + 0.2 * math.sin(t * 4), 0), Ry(t * 2), S(1.6, 0.6, 0.15)), hexc('f2e6d0'), 0.4, 0.05),
                  box(M(T(0, 3.2 + 0.2 * math.sin(t * 4), 0.08), Ry(t * 2), S(0.4, 0.4, 0.05)), hexc('d42a2a'), 0.4, 0)]
    c = cam((3, 4.5, 7.5), (0, 1.8, 0), 46)
    label = ['CHEST #100', 'CHEST #500', 'CHEST #2,000'][k]
    ov = [(ui.label_tag(label, bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 470, 1.0, 1 + 0.2 * (1 - eout(lt / 0.2)))]
    if op > 0.6 and k < 2:
        ov.append((ui.stamp('NOTHING', bg=(120, 120, 130), size=90), 540, 760, 1.0))
    return dict(items=items, cam=c, env=GAME, ov=ov)

def s4(t, d, G):
    items = gamer_room(t) + leo_sit(t, dict(mouth='flat', eyes='open'))
    c = back_cam(t, d)
    k = min(1, t / 0.25)
    chat = ui.phone_chat('jaylen', 'l§*paws at you*¶l§hop online¶l§hop on¶l§HOP ON')
    ov = [(chat, 540, 620, k, 0.85 + 0.15 * eout(k))]
    if t > d * 0.6:
        ov.append((ui.label_tag('Read 3:14 AM', bg=(255, 255, 255), size=44), 540, 1060))
    return dict(items=items, cam=c, env=room_env(0.5))

def s4_wrap(t, d, G):
    r = s4(t, d, G)
    k = min(1, t / 0.25)
    chat = ui.phone_chat('jaylen', 'l§*paws at you*¶l§hop online¶l§hop on¶l§HOP ON')
    r['ov'] = [(chat, 540, 600, k, 0.85 + 0.15 * eout(k))]
    if t > d * 0.62:
        r['ov'].append((ui.label_tag('Read  3:14 AM', bg=(255, 255, 255), size=44), 540, 1000))
    return r

def s5(t, d, G):
    items = gamer_room(t, mess=0.6) + leo_sit(t, dict(mouth='flat', eyes='tired', hpitch=0.1 * math.sin(t * 1.5)))
    c = front_cam(t, d, tight=True)
    ov = [(ui.stamp('DAY 3', bg=(30, 30, 40), size=90), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=room_env(0.8), ov=ov, vig=0.6)

def s6(t, d, G):
    items = gamer_room(t, mess=0.8) + leo_sit(t, dict(mouth='flat', eyes='tired'))
    # door on right wall, mum crouching to place a plate
    items += [box(M(T(11.7, 3.5, -4), S(0.3, 7, 3.6)), hexc('8a6a4a')), box(M(T(11.5, 3.5, -4), S(0.2, 7.2, 3.8)), hexc('e8e0d0'))]
    place = ease((t - 0.3) / 1.0)
    items += character(M(T(9.6, -0.6 * place, -4), Ry(-math.pi / 2)), MUM, dict(lean=0.6 * place, larm=(0.9 * place, 0), rarm=(0.9 * place, 0), mouth='flat'), t)
    px = lerp(8.4, 8.0, place); py = lerp(3.2, 0.12, place)
    items += [cyl(M(T(px, py, -4), S(1.6, 0.12, 1.6)), WHITE), box(M(T(px, py + 0.25, -4), S(0.7, 0.35, 0.5)), hexc('c98b4a'))]
    c = cam((0.5, 7.0, 6.5), (8.5, 2.8, -4), 48)
    ov = [(ui.stamp('DAY 5', bg=(30, 30, 40), size=90), 540, 470, min(1, t / 0.2))]
    return dict(items=items, cam=c, env=room_env(0.5), ov=ov)

def pickaxe(m):
    g = hexc('f5c518')
    return [box(M(m, S(0.3, 3.2, 0.3)), hexc('8a5a2b')), box(M(m, T(0, 1.5, 0), Rz(0.0), S(2.6, 0.45, 0.35)), g, 0.6, 0.1),
            box(M(m, T(-1.35, 1.25, 0), Rz(0.5), S(0.6, 0.35, 0.3)), g, 0.6, 0.05), box(M(m, T(1.35, 1.25, 0), Rz(-0.5), S(0.6, 0.35, 0.3)), g, 0.6, 0.05)]

def s7(t, d, G):
    op = ease((t - 1.2) / 0.6)
    items = game_world(t, op, glow=(1.0, 0.8, 0.15))
    if op > 0.5:
        rise = ease((op - 0.5) * 2)
        items += pickaxe(M(T(0, 2 + 2 * rise, 0), Ry(t * 1.5), S(0.8)))
    k = ease(t / d)
    c = dict(eye=(lerp(3, 1.5, k), lerp(4.5, 3.8, k), lerp(7.5, 5.5, k)), target=(0, 2.4, 0), fov=lerp(46, 40, k))
    ov = [(ui.label_tag('CHEST #90,000', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 470)]
    flat = t > d * 0.72
    if flat:
        ov.append((ui.stamp('GOLD PICKAXE (not the token)', bg=(120, 120, 130), size=58), 540, 760, 1.0))
    e = dict(GAME); e['lights'] = [((0, 3, 1), (1.6, 1.3, 0.4), 10)] if op > 0.3 else []
    return dict(items=items, cam=c, env=e, ov=ov, flash=0.4 * max(0, 1 - abs(t - 1.5) / 0.15))

def s8(t, d, G):
    items = gamer_room(t, mess=0.8)
    hand = t > d * 0.6
    x = lerp(-9, -2.4, ease(t / 1.4))
    items += character(M(T(x, 0, -0.8), Ry(math.pi / 2 + 0.3)), SIS, dict(walk=1.0 if t < 1.4 else 0, mouth='grin', eyes='open',
                                                                          rarm=(1.2, -0.2) if hand else None,
                                                                          rprop=(lambda h: [box(M(h, T(0, -0.1, 0.4), S(1.5, 0.35, 0.7)), (0.12, 0.12, 0.14), 0, 0.08)]) if hand else None), t)
    items += leo_sit(t, dict(mouth='flat', eyes='tired', hyaw=-0.7, larm=(0.3, 0), rarm=(1.0 if not hand else 0.4, -0.2)), controller=not hand)
    c = cam((8.5, 7.5, 1.5), (-1.2, 4, -2), 50)
    return dict(items=items, cam=c, env=room_env(0.4))

def s9(t, d, G):
    if t < d * 0.42:
        op = ease((t - 0.2) / 0.5)
        items = game_world(t, op)
        c = cam((3, 4.5, 7.5), (0, 1.8, 0), 46)
        return dict(items=items, cam=c, env=GAME, ov=[(ui.label_tag('CHEST #1', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 470)])
    lt = t - d * 0.42
    if lt < 1.2:
        items = game_world(t, 1.0, glow=(1.0, 0.85, 0.1)) + token(M(T(0, 2.5 + 2.5 * ease(lt / 0.6), 0), S(1.8)), t * 3)
        c = cam((0, 4.6, 8), (0, 4.0, 0), 44)
        e = dict(GAME); e['lights'] = [((0, 4, 2), (2.0, 1.6, 0.4), 14)]
        return dict(items=items, cam=c, env=e, flash=0.7 * max(0, 1 - lt / 0.2), flash_col=(255, 220, 80),
                    ov=[(ui.stamp('THE TOKEN', bg=(240, 180, 20), fg=(20, 20, 20), size=110), 540, 470, 1.0, 1 + 0.3 * (1 - eout(lt / 0.3)))])
    fall = ease((lt - 1.2) / 0.5)
    items = gamer_room(t, mess=0.8, screen_col=(1.0, 0.8, 0.2))
    items += character(M(T(-2.4, 0.5 * abs(math.sin(t * 8)), -0.8), Ry(math.pi / 2 + 0.3)), SIS, dict(larm=(2.8, 0.3), rarm=(2.8, 0.3), mouth='open', eyes='happy',
                                                                                                    rprop=lambda h: [box(M(h, T(0, -0.1, 0.4), S(1.5, 0.35, 0.7)), (0.12, 0.12, 0.14), 0, 0.08)]), t)
    items += gamer_chair(0, -2, math.pi)
    lroot = M(T(0, 0, -2.1), Ry(math.pi), T(0, 0.2, 0), Rx(-1.45 * fall), T(0, -0.2 * fall, 0))
    items += character(lroot, LEO, dict(SITP, mouth='shock', eyes='wide', larm=(0.3, 1.0), rarm=(0.3, 1.0), jump=0.3 * (1 - fall)), t)
    c = cam((8.5, 7.5, 1.5), (-1, 3.4, -2), 50)
    return dict(items=items, cam=c, env=room_env(0.2, (1.0, 0.8, 0.2)))

def s10(t, d, G):
    items = snowy_garden(t)
    items += character(M(T(0, 0.55, 2), Rx(-math.pi / 2), T(0, -0.5, 0)), LEO, dict(eyes='open', mouth='flat', larm=(0.0, 1.2), rarm=(0.0, 1.2), lleg=0, rleg=0), t)
    k = ease(t / d)
    c = dict(eye=(0.01, lerp(17, 11, k), -0.7), target=(0, 0.5, -0.7), fov=lerp(50, 44, k), up=(0, 0, -1))
    return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(0, 0, 2), shadow_size=14))

def wrapped_card():
    w, h = 820, 1060
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    bg = Image.new('RGBA', (w, h))
    px = bg.load()
    for y in range(h):
        for x in range(0, w):
            k = y / h
            px[x, y] = (int(30 + 200 * k), int(215 - 150 * k), int(96 + 60 * (1 - k)), 255)
    mask = ui.rounded(w, h, 60, (255, 255, 255, 255)).split()[3]
    img.paste(bg, (0, 0), mask)
    d = ImageDraw.Draw(img)
    d.text((60, 60), 'YOUR YEAR', font=ui.font(64, 1), fill=(10, 10, 10))
    d.text((60, 135), 'IN MUSIC', font=ui.font(64, 1), fill=(10, 10, 10))
    d.rounded_rectangle((60, 260, w - 60, 640), 30, fill=(10, 10, 10, 255))
    d.text((100, 300), 'TOP SONG', font=ui.font(46, 2), fill=(255, 255, 255))
    d.text((100, 380), 'chest_open.wav', font=ui.font(72, 1), fill=(255, 215, 60))
    d.text((100, 480), 'by: the game', font=ui.font(44, 3), fill=(200, 200, 200))
    d.text((100, 545), 'played 31,402 times', font=ui.font(44, 3), fill=(200, 200, 200))
    d.text((60, 700), 'MINUTES LISTENED', font=ui.font(46, 2), fill=(10, 10, 10))
    d.text((60, 770), '40,000', font=ui.font(150, 1), fill=(10, 10, 10))
    d.text((60, 960), 'top 0.001% of chest openers', font=ui.font(40, 2), fill=(10, 10, 10))
    return ui.drop_shadow(img)

_WR = None
def s11(t, d, G):
    global _WR
    if _WR is None: _WR = wrapped_card()
    items = gamer_room(t, mess=0.8) + leo_sit(t, dict(mouth='shock', eyes='wide', rarm=(1.3, -0.2), larm=(0.2, 0),
                                                       rprop=phone_prop((0.3, 0.9, 0.5))), controller=False)
    c = front_cam(t, d)
    k = min(1, t / 0.3)
    ov = [(_WR, 540, 800, k, 0.75 + 0.15 * eout(k))]
    return dict(items=items, cam=c, env=room_env(0.3), ov=ov, cap_y=1500)

def s12(t, d, G):
    items = gamer_room(t, mess=1.0) + leo_sit(t, dict(mouth='flat', eyes='tired', brows='angry'))
    c = back_cam(t, d)
    ov = [(ui.label_tag('CHEST #90,001', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 470)]
    return dict(items=items, cam=c, env=room_env(0.6), ov=ov)

SHOTS = [
    dict(say="[n] In this game, there's a token. [drama] The odds? One in a hundred and thirty seven thousand, six hundred chests. [up] Find it, and the shop is free for two whole weeks.",
         fn=s1, music=0.6, sfx=[(0, 'boom', 0.6), (0.2, 'ding', 0.5)]),
    dict(say="[n] Leo decided he was gonna find it. [flat] He did not decide to go to school.", fn=s2,
         sfx=lambda d, v: [(d * 0.55, 'scratch', 0.6)]),
    dict(say="[n] Chest one hundred. [fast] Nothing. [n] Chest five hundred. [fast] Nothing. [n] Chest two thousand. [flat] A bandage.",
         fn=s3, sfx=lambda d, v: [(k * d / 3, 'pop', 0.6) for k in range(3)] + [(k * d / 3 + 0.3, 'ding', 0.35) for k in range(3)]),
    dict(say="[n] His mate texts him, [up] paws at you, hop online. [flat] Leo leaves him on read. He's busy.", fn=s4_wrap,
         sfx=[(0.05, 'notif', 0.7), (0.5, 'notif', 0.6), (0.9, 'notif', 0.6), (1.2, 'notif', 0.6)]),
    dict(say="[n] Day three. Leo hasn't slept. [drama] He hears the chest sound every time he closes his eyes.", fn=s5,
         music=0.4, sfx=lambda d, v: [(d - 1.2, 'ding', 0.4), (d - 0.9, 'ding', 0.3)]),
    dict(say="[n] Day five. His mum leaves his dinner outside the door, [q] like he's a cat?", fn=s6, sfx=[(0, 'whoosh', 0.5), (1.2, 'thud', 0.4)]),
    dict(say="[n] Chest ninety thousand. [whisper] Something glows. [hype] It's gold! [up] It's... | [flat] a gold pickaxe. Not the token.",
         fn=s7, music=0.5, sfx=lambda d, v: [(1.2, 'riser', 0.5), (1.5, 'boom', 0.6), (d * 0.72, 'sad_trombone', 0.6)]),
    dict(say="[n] Then his little sister walks in. [q] Can I have a go? [n] Leo sighs, and hands her the controller.", fn=s8,
         sfx=[(0, 'door', 0.6)]),
    dict(say="[n] She opens one chest. [drama] One. | [hype] The token! [punch] First try.", fn=s9, music=0.3,
         sfx=lambda d, v: [(0.2, 'pop', 0.5), (d * 0.42, 'boom', 0.8), (d * 0.42, 'cash', 0.8), (d * 0.42 + 0.2, 'cheer', 0.7), (d * 0.42 + 1.4, 'thud', 0.9)]),
    dict(say="[n] Leo didn't say a word. [flat] He walked outside, lay down in the snow, [n] and stared at the sky for two hours.", fn=s10,
         music=0.0, sfx=[(0, 'whoosh', 0.4)]),
    dict(say="[n] Then his Wrapped came out. [q] Top song of the year? [punch] The chest opening sound. [up] Forty thousand minutes.", fn=s11,
         music=1.0, sfx=lambda d, v: [(0.1, 'pop', 0.6), (d * 0.55, 'ding', 0.5)]),
    dict(say="[q] How many chests have you opened? [n] Comment below. [flat] Leo's on ninety thousand and one.", fn=s12, pad=1.2,
         sfx=[(0, 'pop', 0.6)]),
]
