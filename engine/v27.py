"""Short 27 — GTA 6 power cut at 99%. YOU CHOOSE: leave the room, or stay with him?"""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v3 import lounge, lounge_env, MUM
from v6 import SITP
from v19 import pop

OUTFILE = 'Short 27 - The Power Cut at 99 Percent.mp4'
HOOK = 'POWER CUT AT 99% ON THE FINAL MISSION'
HOOK_BG = (230, 120, 40)
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'happy'; SEED = 270
CAP_FIX = {'Seventy two': '72', 'Ninety six': '96', 'seventy two': '72', 'ninety nine': '99', 'ninety six': '96', 'Ninety nine': '99'}
HIGHLIGHT = ['gta', 'six', 'six.', 'lucia', 'appreciate', 'this.', 'autosave!', 'dignity.', 'mum.', 'trolley.', 'scream', 'a,', 'b,', 'room?', 'him?']

JAY = dict(skin=SKIN2, shirt=hexc('e8e8e8'), sleeve=hexc('e8e8e8'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'flat'), headphones=hexc('d42a2a'), seed=271)
JAY_OUT = dict(JAY, headphones=None, hat=('beanie', hexc('d42a2a')))
YOU = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), pants=hexc('3a3f4a'), hair=(hexc('3a2a1a'), 'spiky'), seed=272)
MUM2 = dict(MUM, shirt=hexc('7a4fa0'), sleeve=hexc('7a4fa0'))

def jay_sit(t, extra=None, controller=True, turn=0.0):
    p = dict(SITP)
    if controller:
        p['rprop'] = lambda h: [box(M(h, T(-0.7, -0.1, 0.4), S(1.5, 0.35, 0.7)), (0.12, 0.12, 0.14), 0, 0.08)]
    p.update(extra or {})
    return gamer_chair(0, -2, math.pi + turn) + character(M(T(0, 0, -2.1), Ry(math.pi + turn)), JAY, p, t)

def room_env(t, dark=False):
    e = env(INDOOR, sun_col=(0.35, 0.36, 0.5), amb_sky=(0.32, 0.32, 0.45), amb_gnd=(0.15, 0.14, 0.2),
            lights=[((0, 5, -6), (0.4, 0.55, 1.2), 12), ((-6, 9, 2), (0.9, 0.7, 0.5), 14)], shadow_center=(0, 2, 0), shadow_size=20)
    if dark:
        e.update(sun_col=(0.1, 0.1, 0.16), amb_sky=(0.14, 0.14, 0.22), amb_gnd=(0.05, 0.05, 0.08), lights=[((3, 6, 6), (0.5, 0.5, 0.75), 14)])
    return e

def front_cam(t, d):
    return cam_lerp(((10.5, 8.6, -7.8), (-0.3, 3.8, -2.4)), ((10.0, 8.4, -7.5), (-0.3, 3.9, -2.4)), t / d, (52, 50))

def back_cam(t, d):
    return cam_lerp(((6.5, 9.0, 8.5), (-0.5, 4.4, -6.0)), ((5.8, 8.7, 7.5), (-0.5, 4.6, -6.0)), t / d, (52, 50))

def you_door(t, pose=None):
    p = dict(mouth='flat', eyes='wide'); p.update(pose or {})
    return [box(M(T(9, 3.6, 7.5), S(3.4, 7.2, 0.3)), hexc('5a4030'))] + character(M(T(8.0, 0, 6.0), Ry(-2.6)), YOU, p, t)

def mission_bar(pct, label='FINAL MISSION'):
    from PIL import ImageDraw
    w = 820
    img = ui.rounded(w, 150, 30, (20, 20, 30, 235), (255, 255, 255, 255), 5)
    dr = ImageDraw.Draw(img)
    dr.text((30, 22), label, font=ui.font(40), fill=(255, 210, 60))
    dr.text((w - 30, 22), f'{pct}%', font=ui.font(40), fill=(255, 255, 255), anchor='ra')
    dr.rounded_rectangle((30, 85, w - 30, 125), 18, fill=(60, 60, 75))
    dr.rounded_rectangle((30, 85, 30 + int((w - 60) * pct / 100), 125), 18, fill=(60, 200, 110))
    return img

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    hrs = int(72 * ease(min(1, sg / 0.6)))
    items = gamer_room(t, mess=min(1, sg * 1.2), screen_col=(1.0, 0.55, 0.85)) + jay_sit(t, dict(mouth='grin', eyes='tired' if sg > 0.5 else 'open', brows='angry'))
    if sg > 0.7:
        k = ease((sg - 0.7) / 0.2)
        items += [box(M(T(lerp(9.5, 7.8, k), 0.08, 6.5), S(1.0, 0.12, 1.0)), WHITE), box(M(T(lerp(9.5, 7.8, k), 0.22, 6.5), S(0.7, 0.12, 0.7)), hexc('d9a860'))]
    c = front_cam(t, d) if sg < 0.7 else cam((3.5, 4.5, 11), (8, 0.4, 6.5), 44)
    ov = [(ui.label_tag(f'HOURS PLAYED: {hrs}', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 560)]
    if sg > 0.75: ov.append((ui.stamp('TOAST UNDER THE DOOR', bg=(230, 120, 40), size=70), 540, 700, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=room_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    cut = sg > 0.55
    items = gamer_room(t, mess=1.0, screen_col=(0.02, 0.02, 0.02) if cut else (1.0, 0.55, 0.85)) + jay_sit(t, dict(mouth='shock' if cut else 'grin', eyes='wide', brows='up' if cut else 'angry'))
    items += you_door(t, dict(eyes='wide', mouth='shock' if cut else 'smile'))
    c = back_cam(t, d)
    pct = min(99, int(80 + 30 * sg))
    ov = [(mission_bar(pct), 540, 520)] if not cut else [(ui.stamp('POWER CUT', bg=(20, 20, 30), fg=(255, 80, 80), size=110), 540, 520, 1.0, pop(t, d * 0.55))]
    return dict(items=items, cam=c, env=room_env(t, dark=cut), ov=ov, flash=0.5 if 0 < t - d * 0.55 < 0.08 else 0, flash_col=(0, 0, 0), vig=0.6 if cut else 0.2)

def s3(t, d, G):
    items = gamer_room(t, mess=1.0, screen_col=(0.02, 0.02, 0.02)) + jay_sit(t, dict(mouth='shock', eyes='wide', hpitch=0.1 * math.sin(t * 9)))
    items += you_door(t, dict(eyes='wide', mouth='flat'))
    c = cam((10.5, 7.5, 12.5), (5.0, 4.0, 3.0), 50)
    ov = [C.choice_ov(t, d, 'The power just cut at 99%. Do you...', 'Leave the room', 'Stay with him', t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=c, env=room_env(t, dark=True), ov=ov, vig=0.6, cap_y=1720)

def s4(t, d, G):
    sg = t / d
    scream = sg > 0.5
    items = lounge(t) + dining_table(0, 0, 6, 4)
    items += [cyl(M(T(0, 3.4, 0), S(1.6, 0.8, 1.6)), hexc('f2e2c8')), cyl(M(T(0, 3.85, 0), S(1.62, 0.12, 1.62)), hexc('e85d8a'))]
    items += character(M(T(-3.5, 0, 0), Ry(math.pi / 2)), YOU, dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='grin' if not scream else 'shock',
                       eyes='happy' if not scream else 'wide', rarm=(1.5, -0.1), hpitch=-0.4 if scream else 0,
                       rprop=lambda h: [box(M(h, T(0, -0.25, 0.5), S(0.5, 0.35, 0.5)), hexc('f2e2c8'))]), t)
    c = cam_lerp(((2, 7.5, 13), (-1.5, 3.8, 0)), ((1.8, 7.2, 11.5), (-1.5, 3.9, 0)), sg, (48, 46))
    ov = [C.banner_ov(t, 'A', 'You left the room')]
    if scream: ov.append((ui.stamp('NOOOOOOOO', bg=(200, 40, 50), size=110, rot=-6), 540, 560, 1.0, pop(t, d * 0.5)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.04 if scream else 0)

def trolley(m):
    out = [box(M(m, T(0, 1.9, 0), S(2.2, 1.4, 3.0)), (0.75, 0.75, 0.8), 0, 0.3), box(M(m, T(0, 2.9, -1.7), S(2.0, 0.15, 0.15)), hexc('d42a2a'))]
    out += [cyl(M(m, T(sx * 0.9, 0.3, sz * 1.2), Rz(math.pi / 2), S(0.5, 0.2, 0.5)), (0.1, 0.1, 0.1)) for sx in (-1, 1) for sz in (-1, 1)]
    out += [box(M(m, T(sx * 0.9, 0.9, sz * 1.2), S(0.1, 1.2, 0.1)), (0.6, 0.6, 0.65)) for sx in (-1, 1) for sz in (-1, 1)]
    return out

def s5(t, d, G):
    sg = t / d
    ov = [C.banner_ov(t, 'B', 'You stayed with him')]
    if sg < 0.45:
        turn = ease(min(1, sg / 0.4)) * 2.4
        items = gamer_room(t, mess=1.0, screen_col=(0.02, 0.02, 0.02)) + jay_sit(t, dict(mouth='flat', eyes='wide'), controller=False, turn=-turn)
        items += you_door(t, dict(eyes='wide', mouth='flat'))
        c = cam_lerp(((6.5, 7.6, 7.0), (0, 4.6, -2.1)), ((5.8, 7.4, 6.0), (0, 4.7, -2.1)), sg / 0.45, (44, 40))
        if sg > 0.22: ov.append((ui.stamp('"LUCIA WILL APPRECIATE THIS"', bg=(230, 120, 40), size=64), 540, 560, 1.0, pop(t, d * 0.22)))
        e = room_env(t, dark=True)
    else:
        k = (sg - 0.45) / 0.55
        x = lerp(-10, 4, k)
        items = snowy_street(t, with_party=False) + trolley(M(T(x + 2.4, 0, 3), Ry(math.pi / 2)))
        items += character(M(T(x, 0, 3), Ry(math.pi / 2)), JAY_OUT, dict(walk=t * 3.2, larm=(1.4, 0.1), rarm=(1.4, -0.1), mouth='grin', eyes='happy'), t)
        c = cam_lerp(((x + 2, 7.0, 18), (x + 1.2, 5.6, 3)), ((x + 2.5, 6.8, 17), (x + 1.7, 5.6, 3)), k, (46, 44))
        ov.append((ui.stamp('REAL LIFE MISSION', bg=(40, 130, 70), size=80), 540, 560, 1.0, pop(t, d * 0.45)))
        e = env(NIGHT, lights=street_lights())
    return dict(items=items, cam=c, env=e, ov=ov, vig=0.4)

def s6(t, d, G):
    sg = t / d
    k = sg
    x = lerp(-6, 6, k)
    items = snowy_street(t, with_party=False) + trolley(M(T(x + 2.4, 0, 3), Ry(math.pi / 2)))
    items += character(M(T(x, 0, 3), Ry(math.pi / 2)), JAY_OUT, dict(walk=t * 3.6, larm=(1.4, 0.1), rarm=(1.4, -0.1), mouth='grin', eyes='wide'), t)
    if sg > 0.3:
        mx = x - 7 + 3 * ease((sg - 0.3) / 0.7)
        items += character(M(T(mx, 0, 3.4), Ry(math.pi / 2)), MUM2, dict(walk=t * 3.8, rarm=(2.6, -0.3), mouth='open', brows='angry', talk=0.8), t)
    c = cam_lerp(((x - 2, 7, 19), (x - 2, 5.6, 3)), ((x - 1.5, 7, 18), (x - 1.5, 5.6, 3)), sg, (50, 48))
    ov = [(ui.label_tag('WANTED LEVEL: MUM', bg=(200, 40, 50), fg=(255, 255, 255), size=62), 540, 420)] if sg > 0.3 else []
    return dict(items=items, cam=c, env=env(NIGHT, lights=street_lights()), ov=ov)

def s7(t, d, G):
    sg = t / d
    on = sg > 0.2
    items = gamer_room(t, mess=1.0, screen_col=(1.0, 0.55, 0.85) if on else (0.02, 0.02, 0.02))
    items += jay_sit(t, dict(mouth='grin' if 0.2 < sg < 0.7 else 'flat', eyes='happy' if 0.2 < sg < 0.7 else 'tired', larm=(2.7, 0.3) if 0.25 < sg < 0.65 else SITP['larm'],
                             rarm=(2.7, -0.3) if 0.25 < sg < 0.65 else SITP['rarm']), controller=not (0.25 < sg < 0.65))
    c = front_cam(t, d)
    ov = []
    if on: ov.append((ui.stamp('AUTOSAVE: 99%', bg=(60, 180, 100), size=96), 540, 520, 1.0, pop(t, d * 0.2)))
    if sg > 0.7: ov.append((ui.label_tag('DIGNITY: 0%', bg=(20, 20, 30), fg=(255, 80, 80), size=62), 540, 680))
    return dict(items=items, cam=c, env=room_env(t, dark=not on), ov=ov, flash=0.5 if 0 < t - d * 0.2 < 0.1 else 0)

def s8(t, d, G):
    sg = t / d
    items = gamer_room(t, mess=1.0, screen_col=(1.0, 0.55, 0.85)) + jay_sit(t, dict(mouth='grin', eyes='tired', brows='angry'))
    c = back_cam(t, d)
    ov = [(ui.label_tag('HOURS PLAYED: 96', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420)]
    if sg > 0.55: ov.append((ui.stamp('LUCIA WILL APPRECIATE THIS', bg=(230, 120, 40), size=64), 540, 560, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=room_env(t), ov=ov)

def s9(t, d, G):
    items = gamer_room(t, mess=1.0, screen_col=(1.0, 0.55, 0.85)) + jay_sit(t, dict(mouth='grin', eyes='tired'))
    c = front_cam(t, d)
    ov = [(C.choice_card('Leave or stay? Comment below', 'Leave the room', 'Stay with him', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] My mate Jay got GTA six on release day. [up] Seventy two hours later, he still hasn't left his chair. [up] Four energy drinks an hour. [flat] His mum slides toast under the door.", fn=s1,
         sfx=[(0.2, 'whoosh', 0.4)]),
    dict(say="[n] Final mission. Ninety nine percent. [up] One more checkpoint. [drama] Then, the power cuts out.", fn=s2, music=0.3,
         sfx=lambda d, v: [(d * 0.55, 'power_down', 0.9)]),
    dict(say="[whisper] Total silence. [q] So, do you leave the room, [up] or stay with him? [n] Choose wisely. [fast] Three, two, one.", fn=s3, music=0.0, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [up] smart move. You're downstairs eating cake. [n] Then, from upstairs, [drama] a scream so loud the neighbour's dog starts howling. [flat] You keep eating cake. [n] It's really good cake.", fn=s4,
         music=0.6, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'boom', 0.9)]),
    dict(say="[n] If you picked B, [whisper] he turns to you, very slowly, [drama] and says, Lucia will appreciate this. [up] Then he walks outside, [hype] and does the mission in real life.", fn=s5,
         music=0.8, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.22, 'boom', 0.6), (d * 0.45, 'riser', 0.5)]),
    dict(say="[n] He steals a shopping trolley. [fast] Wheelspins it down the street. [hype] Five star wanted level. [flat] From his mum. [n] Nan is filming the whole thing.", fn=s6, music=1.2,
         sfx=lambda d, v: [(d * 0.3, 'buzz', 0.5)]),
    dict(say="[n] Then the power comes back. [hype] Autosave! He didn't lose anything. [flat] Except his dignity.", fn=s7, music=1.0,
         sfx=lambda d, v: [(d * 0.2, 'ding', 0.8), (d * 0.72, 'sad_trombone', 0.4)]),
    dict(say="[n] Now he's back in the chair. [up] Hour ninety six. [n] He hasn't blinked since Tuesday. [whisper] Lucia will appreciate this.", fn=s8, music=0.7),
    dict(say="[q] Leave the room, or stay with him? [n] Comment A or B. [flat] Jay's still playing.", fn=s9, pad=1.5, music=1.0),
]
