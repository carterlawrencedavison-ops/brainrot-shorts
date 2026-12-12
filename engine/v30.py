"""Short 30 — Dad tries the headstand push-up challenge and goes 'locked in'. YOU CHOOSE: spot him, or keep filming?"""
import math, random
from common import *
from lib2 import *
from lib3 import *
from lib4 import turkey
import ui, choices as C
from v3 import lounge, lounge_env, NAN, MUM
from v19 import pop

OUTFILE = 'Short 30 - Dad Locked In.mp4'
HOOK = 'DAD TRIED THE HEADSTAND PUSH-UP CHALLENGE'
HOOK_BG = (40, 120, 200)
MUSIC = 'trap'; BPM = 140; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'happy'; SEED = 300; HANDHELD = True; GRADE = True
CAP_FIX = {'nineteen seventy four': '1974', 'fifty two': '52', 'Two million': '2 million', 'six A M': '6 AM', 'does ten': 'does 10', 'did ten': 'did 10', 'does eleven': 'does 11'}
HIGHLIGHT = ['locked', 'in.', 'in,', 'easy.', '52.', 'wobbling.', 'tree.', 'rep!', 'nan', '11.', 'a,', 'b,', 'filming?', 'him,', 'prove.']

DAD = dict(skin=SKIN, shirt=hexc('2f7d4f'), sleeve=hexc('2f7d4f'), pants=hexc('3a3f4a'), hair=(hexc('3a2a1d'), 'flat'), beard=hexc('3a2a1d'), seed=301)
DAD_GYM = dict(DAD, shirt=hexc('1e1e24'), sleeve=SKIN, pants=hexc('3a6ea5'), hat=('headband', hexc('d42a2a')))
YOU = dict(skin=SKIN, shirt=hexc('e0a030'), sleeve=hexc('e0a030'), pants=hexc('3a3f4a'), hair=(hexc('5c3317'), 'spiky'), seed=302)
NAN_GYM = dict(NAN, shirt=hexc('e85d8a'), sleeve=hexc('e85d8a'), hat=('headband', hexc('3fae5a')))
WALL_Z = -10.6
HS = (2.5, WALL_Z + 1.1)      # headstand spot

def xform(items, m):
    return [(s, m @ mm, c, e, b) for (s, mm, c, e, b) in items]

def headstand(t, st, x=HS[0], z=HS[1], wobble=0.0, bob=0.0, face='flat', eyes='wide', fall=0.0):
    """Upside-down character with hands on the floor and feet up the wall."""
    H = 7.8 - bob
    p = dict(larm=(3.05, 0.15), rarm=(3.05, -0.15), mouth=face, eyes=eyes, sweat=True, lleg=0.05 * math.sin(t * 9) * wobble)
    root = M(T(x, 0, z), Rz(fall * 1.4), T(0, H, 0), Rz(math.pi + 0.12 * math.sin(t * 7) * wobble), Ry(math.pi))
    return character(root, st, p, t)

def phone_hand(h):
    return phone_prop((0.9, 0.95, 1.0))(h)

def views_tag(n):
    return ui.label_tag(f'VIEWS  {n:,}', bg=(220, 30, 60), fg=(255, 255, 255), size=62)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(0, 0, 1.4)), DAD, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, rarm=(1.3, -0.2), rprop=phone_hand, hpitch=0.25,
                       mouth='grin' if sg > 0.4 else 'flat', talk=0.6 if 0.4 < sg < 0.65 else 0, eyes='open'), t)
    c = frame_cam([(0, 0, 1.4)], (0.25, 0.3, 1), fov=42, margin=1.5)
    ov = []
    if sg > 0.4: ov.append((ui.stamp('"EASY"', bg=(250, 250, 252), fg=(20, 20, 20), size=110, rot=-4), 540, 500, 1.0, pop(t, d * 0.4)))
    if sg > 0.72: ov.append((ui.label_tag('DAD: 52 YEARS OLD', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 660))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    breath = 0.5 + 0.5 * math.sin(t * 2.2)
    items = lounge(t) + character(M(T(-2, 0, 0), Ry(0.2)), DAD_GYM, dict(mouth='open' if breath > 0.5 else 'flat', eyes='closed', larm=(0.3 + 0.4 * breath, 0.4), rarm=(0.3 + 0.4 * breath, -0.4),
                                  hpitch=-0.15 * breath, jump=0.08 * breath), t)
    c = frame_cam([(-2, 0, 0)], (0.15, 0.22, 1), fov=40, margin=lerp(1.8, 1.3, ease(sg)))
    ov = [(ui.stamp('LOCKED IN', bg=(40, 120, 200), size=120), 540, 500, 1.0, pop(t, d * 0.25))] if sg > 0.25 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.45)

def s3(t, d, G):
    sg = t / d
    wob = max(0, (sg - 0.6) / 0.4) * 2.5
    items = lounge(t) + headstand(t, DAD_GYM, wobble=wob, face='grin' if sg < 0.6 else 'shock')
    c = frame_cam([(HS[0], 0, HS[1])], (0.55, 0.2, 1), fov=44, margin=1.45, height=8.5)
    ov = []
    if 0.35 < sg < 0.6: ov.append((ui.stamp("HE'S DOING IT!", bg=(60, 160, 90), size=90), 540, 470, 1.0, pop(t, d * 0.35)))
    if sg > 0.6: ov.append((ui.stamp('WOBBLE', bg=(200, 40, 50), size=110, rot=7 * math.sin(t * 12)), 540, 470, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.02 * wob)

def s4(t, d, G):
    items = lounge(t) + headstand(t, DAD_GYM, wobble=2.5, face='shock')
    items += character(M(T(7.5, 0, -4), Ry(-0.6)), YOU, dict(mouth='shock', eyes='wide', rarm=(1.6, -0.2), rprop=phone_hand), t)
    c = frame_cam([(HS[0], 0, HS[1]), (7.5, 0, -4)], (0.3, 0.2, 1), fov=46, margin=1.15, height=8)
    ov = [C.choice_ov(t, d, "Dad's wobbling upside down. Do you...", 'Spot him', 'Keep filming', t_count=(d - 2.0) / d, step=0.45)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.45, cap_y=1720, shake=0.01)

def s5(t, d, G):
    sg = t / d
    bob = 1.2 * max(0, math.sin(min(1, sg / 0.5) * math.pi)) if sg < 0.5 else 0
    items = lounge(t) + headstand(t, DAD_GYM, bob=bob, wobble=0.2, face='grin', eyes='happy' if sg > 0.5 else 'wide')
    items += character(M(T(HS[0] + 1.6, 0, HS[1] + 1.4), Ry(-2.5)), YOU, dict(mouth='grin', larm=(2.7, 0.2), rarm=(2.7, -0.2)), t)
    c = frame_cam([(HS[0], 0, HS[1]), (HS[0] + 1.6, 0, HS[1] + 1.4)], (0.7, 0.2, 1), fov=44, margin=1.4, height=8.5)
    ov = [C.banner_ov(t, 'A', 'You spotted him')]
    if sg > 0.5: ov.append((ui.stamp('1 REP', bg=(60, 160, 90), size=110), 540, 500, 1.0, pop(t, d * 0.5)))
    if sg > 0.78: ov.append((ui.label_tag('(HE SAYS 10)', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 650))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    fall = ease(min(1, sg / 0.35))
    tree_tilt = ease(max(0, min(1, (sg - 0.2) / 0.3)))
    items = lounge(t, tree=False)
    items += xform(tree_pine(0, 0, 1.3, lights=True, t=t), M(T(-8, 0, -6), Rz(tree_tilt * 1.35)))
    for i in range(10 if tree_tilt > 0.5 else 0):
        rng = random.Random(i)
        items.append(ball(M(T(-10 + rng.uniform(-3, 3), 0.35, -6 + rng.uniform(-2.5, 2.5)), S(0.45)), [(1, .2, .2), (.2, .5, 1), (1, .85, .2)][i % 3], 0.3))
    items += headstand(t, DAD_GYM, fall=fall, face='shock')
    items += character(M(T(7.5, 0, -4), Ry(-0.6)), YOU, dict(mouth='grin', eyes='happy', rarm=(1.6, -0.2), rprop=phone_hand), t)
    c = frame_cam([(-8, 0, -6), (HS[0], 0, HS[1])], (0.6, 0.35, 1), fov=46, margin=1.2, height=7)
    ov = [C.banner_ov(t, 'B', 'You kept filming')]
    if sg > 0.55: ov.append((views_tag(int(2_000_000 * ease(min(1, (sg - 0.55) / 0.35)))), 540, 520))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.05 if 0.3 < sg < 0.45 else 0)

def s7(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(0, 0, 1.4)), DAD_GYM, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', brows='angry', eyes='open', larm=(0.8, 0.5), rarm=(0.8, -0.5)), t)
    c = frame_cam([(0, 0, 1.4)], (0.2, 0.25, 1), fov=40, margin=lerp(1.6, 1.2, ease(sg)))
    ov = [C.poll_ov(t, d, 18, 82, t0=0.05, y=600)] if sg < 0.55 else [(ui.stamp('SOMETHING TO PROVE', bg=(40, 120, 200), size=80), 540, 500, 1.0, pop(t, d * 0.55))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, vig=0.4)

def s8(t, d, G):
    sg = t / d
    k = min(3, int(sg * 3.6))
    if k == 0:   # push-ups at dawn
        a = 1.25 + 0.12 * math.sin(t * 7)
        items = lounge(t) + character(M(T(0, 0.3, 0), Rx(a)), DAD_GYM, dict(larm=(1.6, 0.2), rarm=(1.6, -0.2), mouth='grin', brows='angry', eyes='open'), t)
        c = frame_cam([(0, 0, 2)], (1, 0.35, 0.4), fov=44, margin=1.3, height=4)
        lab = '6:00 AM · PUSH-UPS'
    elif k == 1:  # turkey squats
        sq = 0.5 + 0.5 * math.sin(t * 6)
        items = lounge(t) + character(M(T(0, 0, 1)), DAD_GYM, dict(jump=-0.9 * sq, lleg=-1.3 * sq, rleg=-1.3 * sq, larm=(1.6, 0.3), rarm=(1.6, -0.3), mouth='open', brows='angry',
                                      rprop=lambda h: turkey(M(h, T(0.7, -0.6, 0.6), S(0.45)), 0)), t)
        c = frame_cam([(0, 0, 1)], (0.4, 0.25, 1), fov=42, margin=1.5)
        lab = 'TURKEY SQUATS'
    else:          # locked in breathing in the snow
        breath = 0.5 + 0.5 * math.sin(t * 3)
        items = snowy_garden(t) + character(M(T(0, 0, 2)), DAD_GYM, dict(eyes='closed', mouth='open' if breath > 0.5 else 'flat', larm=(0.4 + 0.5 * breath, 0.4), rarm=(0.4 + 0.5 * breath, -0.4)), t)
        c = frame_cam([(0, 0, 2)], (0.2, 0.2, 1), fov=42, margin=1.5)
        lab = 'LOCKED IN · -2°C'
    ov = [(ui.label_tag(lab, bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 420, 1.0, pop(t, k * d / 3.6))]
    e = env(WINTER_DAY) if k >= 2 else lounge_env(t)
    return dict(items=items, cam=c, env=e, ov=ov)

def s9(t, d, G):
    sg = t / d
    nan_turn = sg > 0.6
    items = lounge(t)
    if not nan_turn:
        bob = 1.0 * max(0, math.sin(t * 5))
        items += headstand(t, DAD_GYM, bob=bob, face='grin', eyes='happy')
        reps = min(10, int(sg / 0.6 * 11))
        c = frame_cam([(HS[0], 0, HS[1])], (0.55, 0.2, 1), fov=44, margin=1.45, height=8.5)
        ov = [(ui.label_tag(f'DAD: {reps} REPS', bg=(40, 120, 200), fg=(255, 255, 255), size=64), 540, 420)]
    else:
        bob = 1.0 * max(0, math.sin(t * 6))
        items += headstand(t, NAN_GYM, x=HS[0] + 2.5, bob=bob, face='grin', eyes='happy')
        items += character(M(T(HS[0] - 1.5, 0, HS[1] + 3)), DAD_GYM, dict(mouth='shock', eyes='wide'), t)
        c = frame_cam([(HS[0] + 2.5, 0, HS[1]), (HS[0] - 1.5, 0, HS[1] + 3)], (0.3, 0.15, 1), fov=44, margin=1.2, height=8.5)
        ov = [(ui.stamp('NAN: 11 REPS', bg=(232, 93, 138), size=100), 540, 470, 1.0, pop(t, d * 0.6))]
    ov.insert(0, (ui.label_tag('CHRISTMAS DAY', bg=(190, 40, 50), fg=(255, 255, 255), size=56), 540, 300))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    items = lounge(t) + headstand(t, DAD_GYM, bob=0.8 * max(0, math.sin(t * 5)), face='grin', eyes='happy')
    c = frame_cam([(HS[0], 0, HS[1])], (0.55, 0.2, 1), fov=44, margin=1.55, height=8.5)
    ov = [(C.choice_card('Spot him or keep filming? Comment below', 'Spot him', 'Keep filming', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] Dad saw the headstand push-up challenge. [up] He looked at it, and said, easy. [flat] Dad is fifty two. [n] Last week he pulled a hamstring getting off the sofa.", fn=s1,
         sfx=lambda d, v: [(d * 0.4, 'boom', 0.6)]),
    dict(say="[n] He clears the living room. [hype] He's locked in. [whisper] Breathe in. Breathe out. [n] Locked in.", fn=s2, music=0.5,
         sfx=lambda d, v: [(d * 0.25, 'boom', 0.7)]),
    dict(say="[n] Hands down. Feet up the wall. [hype] He's actually doing it! [up] Three seconds. Five seconds. [drama] Then, he starts wobbling.", fn=s3, music=0.8,
         sfx=lambda d, v: [(d * 0.35, 'ding', 0.5), (d * 0.6, 'riser', 0.5)]),
    dict(say="[q] So, do you spot him, [up] or keep filming? [n] Choose wisely. [fast] Three, two, one.", fn=s4, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)] + [(d - 2.0 + i * 0.45, 'snap', 0.5) for i in range(3)]),
    dict(say="[n] If you picked A, [up] you grab his legs. [hype] One full rep! [n] He tells everyone he did ten.", fn=s5, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'ding', 0.8)]),
    dict(say="[n] If you picked B, [drama] he falls straight into the Christmas tree. [up] Baubles everywhere. [n] Nan screams. [hype] Two million views by teatime.", fn=s6, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.3, 'boom', 1.0), (d * 0.55, 'cash', 0.5)]),
    dict(say="[n] Most of you picked B. [flat] Honestly, so did I. [n] And now, Dad's got something to prove. [whisper] He's been breathing loudly since breakfast.", fn=s7, music=0.6,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.6)]),
    dict(say="[fast] Push-ups at six A M. Squats holding the turkey. Breathing in the snow. [hype] Locked in, locked in, locked in.", fn=s8, music=1.3,
         sfx=lambda d, v: [(d * k / 3.6, 'whoosh', 0.4) for k in range(3)]),
    dict(say="[n] Christmas Day. Dad does ten headstand push-ups. [hype] The whole family cheers! [flat] Then Nan does eleven. [n] She's been doing them since nineteen seventy four.", fn=s9, music=1.1,
         sfx=lambda d, v: [(d * 0.45, 'cheer', 0.6), (d * 0.6, 'boom', 0.8)]),
    dict(say="[q] Spot him, or keep filming? [n] Comment A or B. [flat] Dad's still locked in.", fn=s10, pad=1.8, music=1.0),
]
