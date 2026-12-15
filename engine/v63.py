"""Short 63 — VR horror reaction trend: Mum tries the scariest VR horror game in the world (it's set in a kitchen). Ten seconds in she screams at a cupboard; then she karate chops the lamp (the lamp was real). YOU CHOOSE when the monster comes round the corner: A hide behind the sofa with her (the dog and Dad are already back there) or B sneak up on her in real life (the neighbours' lights come on; you're grounded, not her). She takes the headset off, out of breath, then puts it straight back on. ~28s loop; last line runs into the first."""
import math, random
from common import *
from lib2 import *
import ui, choices as C
from v3 import lounge, lounge_env, kitchen, dog, MUM, DAD
from v19 import pop

OUTFILE = 'Short 63 - Mum vs VR Horror.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 100; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 630; HANDHELD = True; GRADE = True
CAP_FIX = {'Ten seconds in.': '10 seconds in.'}
HIGHLIGHT = ['vr', 'horror', 'kitchen.', 'cupboard.', 'lamp.', 'real.', 'monster', 'a,', 'b,', 'dad.', 'grounded.', 'her.', 'because']

def headset(hd):
    return [box(M(hd, T(0, 0.78, 0.74), S(1.38, 0.58, 0.42)), hexc('1a1a1f'), 0, 0.08),
            box(M(hd, T(0, 0.78, 0.96), S(1.0, 0.3, 0.04)), (0.3, 0.6, 1.0), 0.9, 0),
            box(M(hd, T(0, 0.82, 0), S(1.32, 0.22, 1.32)), hexc('2a2a30'), 0, 0.02)]

MUMVR = dict(MUM, head_extra=headset)
ME = dict(skin=SKIN2, shirt=hexc('3a8fb0'), sleeve=hexc('3a8fb0'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'spiky'), scale=0.82, seed=631)
MONSTER = dict(skin=hexc('3a3a44'), shirt=hexc('1a1a20'), sleeve=hexc('1a1a20'), pants=hexc('1a1a20'), shoes=hexc('1a1a20'), hair=(hexc('101014'), 'long'), scale=1.45, seed=632,
               head_extra=lambda hd: [ball(M(hd, T(0.27 * s, 0.76, 0.66), S(0.2)), (1.0, 0.1, 0.1), 1.0) for s in (-1, 1)])

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

def screams(n, t, t0):
    return st(f'SCREAMS: {n}', t, t0, bg=(20, 20, 30), size=84, y=470, rot=0)

SCREAM = dict(mouth='shock', eyes='wide', larm=(2.8, 1.2), rarm=(2.8, -1.2), jump=0.6)

def mum(t, pose=None, x=0.0, z=0.0, yaw=0.0):
    p = dict(mouth='flat', eyes='open', larm=(1.0, 0.5), rarm=(1.0, -0.5)); p.update(pose or {})
    return character(M(T(x, 0, z), Ry(yaw)), MUMVR, p, t)

def game_env():
    return env(NIGHT, sun_col=(0.12, 0.14, 0.2), amb_sky=(0.22, 0.24, 0.32), amb_gnd=(0.1, 0.1, 0.14),
               lights=[((0, 9, -2), (0.6, 0.75, 1.0), 16), ((-6, 3, -6), (1.0, 0.2, 0.15), 8)], shadow_center=(0, 2, -3), shadow_size=24)

def mum_cam():
    return frame_cam([(0, 0, 0)], (0.12, 0.12, 1), fov=40, margin=2.1, height=6.5)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = lounge(t) + couch(-1.5, -4.0)
    items += mum(t, dict(hyaw=0.4 * math.sin(t * 1.6), larm=(1.4, 0.5), rarm=(1.4, -0.5)), x=3.0, z=0.5, yaw=-0.3)
    items += character(M(T(-3.1, 0, -3.5), Ry(0.0)), DAD, dict(lleg=-1.5, rleg=-1.5, jump=-0.7, mouth='grin', eyes='open', rarm=(1.5, -0.3), rprop=phone_prop()), t)
    items += character(M(T(0.1, 0, -3.5), Ry(0.0)), ME, dict(lleg=-1.5, rleg=-1.5, jump=-0.62, mouth='grin', eyes='happy'), t)
    c = frame_cam([(3.0, 0, 0.5), (-3.1, 0, -3.5), (0.1, 0, -3.5)], (0.05, 0.15, 1), fov=42, margin=1.2, height=6.5)
    ov = [tag('SCARIEST VR GAME IN THE WORLD', size=44)]
    if sg > 0.65: ov.append(st("IT'S SET IN A KITCHEN", t, d * 0.65, bg=(230, 160, 30), size=70))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_cupboard(t, d, G):
    sg = t / d
    if sg < 0.45:  # in the game: a cupboard door creaks open
        items = kitchen(t)
        k = ease(min(1, sg / 0.4))
        items += [box(M(T(-4.0, 7.6, -9.1), Ry(-1.4 * k), T(1.5, 0, 0), S(3.0, 2.8, 0.2)), hexc('5a7a99'), 0, 0.05)]
        c = dict(eye=(0, 5.5, 4.0), target=(-3.0, 6.8, -9.0), fov=46)
        ov = [tag('IN THE GAME', dark=True)]
        return dict(items=items, cam=c, env=game_env(), ov=ov, vig=0.6, cap_y=1640)
    items = lounge(t)
    items += mum(t, SCREAM, z=0.5)
    c = mum_cam()
    ov = [screams(1, t, d * 0.45), st('AT A CUPBOARD', t, d * 0.6, size=78)] if sg > 0.6 else [screams(1, t, d * 0.45)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.3 if sg < 0.6 else 0, cap_y=1640)

def s_lamp(t, d, G):
    sg = t / d
    items = lounge(t, tree=False)
    hit = sg > 0.35
    items += mum(t, dict(kungfu_pose(1.0, 1 if int(t * 3) % 2 else -1), mouth='open') if hit else dict(kungfu_pose(0.6, 1)), z=0.5, yaw=0.5)
    fall = ease(min(1, max(0, (sg - 0.35) / 0.3)))
    lm = M(T(3.2, 0, 1.6), Rz(-1.4 * fall), T(-3.2, 0, -1.6))
    for it in lamp(3.2, 1.6, on=not hit):
        items.append((it[0], M(lm, it[1])) + tuple(it[2:]))
    c = frame_cam([(0, 0, 0.5), (3.2, 0, 1.6)], (0.0, 0.12, 1), fov=42, margin=1.35, height=6.5)
    ov = [screams(9 if hit else 4, t, d * 0.35)]
    if sg > 0.6: ov.append(st('THE LAMP WAS REAL', t, d * 0.6, size=66))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.3 if 0.35 < sg < 0.45 else 0, cap_y=1640)

def s_choice(t, d, G):
    sg = t / d
    items = kitchen(t)
    k = ease(min(1, sg / 0.35))
    items += character(M(T(lerp(-12.5, -6.0, k), 0, -1.5), Ry(1.2)), MONSTER, dict(mouth='open', eyes='wide', larm=(1.6, 0.2), rarm=(1.6, -0.2), walk=0.4 * (1 - k)), t)
    c = dict(eye=(1.0, 6.5, 9.0), target=(-4.5, 5.0, -2.0), fov=50)
    ov = [tag('IN THE GAME', dark=True),
          C.choice_ov(t, d, 'The monster comes round the corner', 'Hide behind the sofa with her', 'Sneak up on her in real life', t_count=(d - 2.0) / d, step=0.45, y=1230)]
    return dict(items=items, cam=c, env=game_env(), ov=ov, vig=0.5, cap_y=1800)

def s_A(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -0.5)
    CR = dict(lleg=-1.4, rleg=-1.4, jump=-1.5, mouth='shock', eyes='wide')
    items += mum(t, dict(CR, larm=(1.2, 0.3), rarm=(1.2, -0.3)), x=-1.5, z=-3.0, yaw=0.9)
    items += dog(M(T(0.8, 0, -3.2), Ry(0.9)), t, wag=0.0)
    if sg > 0.45:
        items += character(M(T(2.8, 0, -3.4), Ry(0.9)), DAD, dict(CR, larm=(1.2, 0.3), rarm=(1.2, -0.3)), t)
    c = dict(eye=(9.5, 11.0, 0.5), target=(0.3, 1.8, -3.0), fov=50)
    ov = [C.banner_ov(t, 'A', 'Hide behind the sofa')]
    if sg > 0.45: ov.append(st('SO IS DAD', t, d * 0.45, bg=(230, 160, 30), size=110))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

def s_B(t, d, G):
    sg = t / d
    if sg < 0.55:
        items = lounge(t)
        boo = sg > 0.25
        items += mum(t, SCREAM if boo else dict(hyaw=0.3 * math.sin(t * 2)), z=0.0)
        items += character(M(T(-2.3, 0, -1.5), Ry(0.6)), ME, dict(larm=(2.6, 0.8), rarm=(2.6, -0.8), mouth='grin', eyes='wide', jump=0.3 if boo else 0.0), t)
        c = frame_cam([(0, 0, 0), (-2.3, 0, -1.5)], (0.1, 0.12, 1), fov=42, margin=1.35, height=6.5)
        ov = [C.banner_ov(t, 'B', 'Sneak up on her')]
        if boo: ov.append(screams(47, t, d * 0.25))
        return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.4 if 0.25 < sg < 0.4 else 0, flash=1.0 if 0.25 < sg < 0.28 else 0, cap_y=1640)
    items = snowy_street(t, night=True, with_party=False, z_road=-10)
    for i, x in enumerate((-14, 0, 14)):
        items += building(x, -18, 12, 9, 8, hexc(['b56f5a', '8c7a6a', 'a3866a'][i]), night=True, seed=40 + i)
    items += snow(t, (0, 0, 0), 60, 30)
    c = dict(eye=(0, 6.0, 14.0), target=(0, 6.0, -16.0), fov=52)
    ov = [C.banner_ov(t, 'B', 'Sneak up on her'), tag("NEIGHBOURS' LIGHTS: ON", 460, dark=True)]
    if sg > 0.75: ov.append(st("YOU'RE GROUNDED. NOT HER.", t, d * 0.75, size=64))
    return dict(items=items, cam=c, env=env(NIGHT, lights=street_lights(-10), shadow_center=(0, 2, 0), shadow_size=30), ov=ov, cap_y=1640)

def s_loop(t, d, G):
    sg = t / d
    items = lounge(t)
    on = sg > 0.55
    p = dict(mouth='open', eyes='tired', larm=(0.3, 0.6), rarm=(0.3, -0.6), lean=0.2 * math.sin(t * 8)) if not on else dict(mouth='grin', eyes='open', larm=(1.4, 0.5), rarm=(1.4, -0.5))
    st_ = MUMVR if on else MUM
    items += character(M(T(0, 0, 0.5), Ry(0.0)), st_, p, t)
    if not on:
        items += [box(M(T(1.6, 3.6, 1.6), S(1.38, 0.58, 0.42)), hexc('1a1a1f'), 0, 0.08)]
    c = mum_cam()
    ov = [tag('OUT OF BREATH') if not on else tag('ONE MORE GO')]
    if on: ov.append(st('AGAIN', t, d * 0.55, bg=(30, 30, 40), size=130))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1640)

SHOTS = [
    dict(say="[hype] Mum tried the scariest VR horror game in the world. [flat] It's set in a kitchen.", fn=s_hook, music=1.0,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.15, 'boom', 0.6), (d * 0.65, 'ding', 0.5)]),
    dict(say="[n] Ten seconds in. [drama] She screams at a cupboard.", fn=s_cupboard, music=0.6,
         sfx=lambda d, v: [(0.05, 'door', 0.5), (d * 0.45, 'boom', 0.8), (d * 0.6, 'thud', 0.5)]),
    dict(say="[n] Then she karate chops the lamp. [flat] The lamp was real.", fn=s_lamp, music=1.0,
         sfx=lambda d, v: [(d * 0.3, 'whoosh', 0.6), (d * 0.36, 'snap', 0.7), (d * 0.6, 'thud', 0.6)]),
    dict(say="[q] Then the monster comes round the corner. [n] A, hide behind the sofa with her. B, sneak up on her in real life. [fast] Three, two, one.", fn=s_choice, music=0.4, pad=0.5,
         sfx=lambda d, v: [(0.05, 'riser', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, the dog is already back there. [flat] So is Dad.", fn=s_A, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.45, 'pop', 0.6)]),
    dict(say="[n] If you picked B, she screams so loud the neighbours' lights come on. [flat] You're grounded. Not her.", fn=s_B, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.25, 'boom', 0.9), (d * 0.55, 'power_down', 0.4), (d * 0.75, 'sad_trombone', 0.4)]),
    dict(say="[n] She takes the headset off. Out of breath. [flat] Then puts it straight back on. [n] Because", fn=s_loop, music=1.0, pad=0.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.55, 'boom', 0.6)]),
]
