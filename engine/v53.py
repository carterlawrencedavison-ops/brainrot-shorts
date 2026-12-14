"""Short 53 — 'In this town, when you're hungry, your stomach says out loud what it wants.' Kai's stomach has never said a word in eleven years... until Silent Night at the school nativity, where it says eleven years of words and proposes to the vending machine. ~70s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN
from v17 import classroom, class_env, kids, DESKS
from v19 import pop
from v8 import chair

OUTFILE = 'Short 53 - Stomachs Talk.mp4'
HOOK = None
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'northern'; SEED = 530; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {}
HIGHLIGHT = ['stomach', 'stomach.', 'loud.', 'pizza.', 'kebab.', 'kai.', 'never', 'nothing.', 'joseph', 'rumble.', 'star.', 'crisps.', 'proposes.', 'yes.', 'agent.', 'lives', 'say?']

KAI = dict(skin=SKIN2, shirt=hexc('e07a2a'), sleeve=hexc('e07a2a'), pants=hexc('3a3f4a'), hair=(hexc('111111'), 'curly'), scale=0.8, seed=531)
JOSEPH = dict(KAI, shirt=hexc('8a6a44'), sleeve=hexc('8a6a44'), pants=hexc('8a6a44'), hair=None,
              head_extra=lambda hd: [box(M(hd, T(0, 2.15, -0.15), S(2.35, 0.5, 2.3)), hexc('e8d9b0')), box(M(hd, T(0, 1.95, 0.0), S(2.45, 0.2, 2.45)), hexc('a33a2a')), box(M(hd, T(0, 1.2, -1.1), S(2.3, 1.8, 0.3)), hexc('e8d9b0'))], seed=532)
MARY = dict(skin=SKIN, shirt=hexc('3a6ec8'), sleeve=hexc('3a6ec8'), pants=hexc('3a6ec8'), hair=(hexc('5c3317'), 'long'),
            head_extra=lambda hd: [box(M(hd, T(0, 2.15, -0.2), S(2.35, 0.45, 2.3)), hexc('dbe6f5')), box(M(hd, T(0, 1.2, -1.15), S(2.35, 2.0, 0.3)), hexc('dbe6f5'))], scale=0.8, seed=533)
ANGEL = dict(skin=SKIN3, shirt=hexc('f4f4f4'), sleeve=hexc('f4f4f4'), pants=hexc('f4f4f4'), hair=(hexc('111111'), 'bun'),
             head_extra=lambda hd: [cyl(M(hd, T(0, 2.9, 0), S(1.5, 0.12, 1.5)), hexc('ffd84a'), 0.9)], scale=0.8, seed=534)
VICAR = dict(skin=SKIN, shirt=hexc('1a1a22'), sleeve=hexc('1a1a22'), pants=hexc('1a1a22'), tie=WHITE, hair=(hexc('b0b0b0'), 'flat'), glasses=hexc('222222'), seed=535)
GYMDAD = dict(DAD, shirt=hexc('d42a2a'), sleeve=SKIN, pants=hexc('2b2b33'))
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i):
    rng = random.Random(900 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])), seed=910 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def bubble(txt, x=540, y=560, size=64, t=0.0, t0=0.0):
    return (ui.stamp(txt, bg=(255, 255, 255), fg=(200, 30, 30), size=size, rot=random.Random(hash(txt) % 99).uniform(-6, 6)), x, y, 1.0, pop(t, t0))

def belly(root, t, talk=0.0, sc=1.0, jump=0.0):
    """a little mouth on the stomach. root = character root matrix (before scale)."""
    o = 0.12 + (0.4 * abs(math.sin(t * 13)) * talk)
    b = M(root, S(sc), T(0, 2.85 + jump, 0.53))
    return [box(M(b, S(0.9, o, 0.06)), hexc('5a0f14'), 0, 0.02), box(M(b, T(0, o / 2 + 0.03, 0.01), S(1.0, 0.07, 0.06)), hexc('c0392b'), 0, 0.0),
            box(M(b, T(0, -o / 2 - 0.03, 0.01), S(1.0, 0.07, 0.06)), hexc('c0392b'), 0, 0.0)]

def person(x, z, yaw, st, pose, t, talk=0.0, sitting=False, y=0.0):
    root = M(T(x, y, z), Ry(yaw))
    pose = dict(pose)
    if sitting: pose.update(dict(lleg=-1.5, rleg=-1.5, jump=-0.62 if st.get('scale', 1) < 1 else -0.7))
    return character(root, st, pose, t) + (belly(root, t, talk, st.get('scale', 1.0), pose.get('jump', 0.0)) if talk is not None else [])

# ---------- sets ----------
def church(t):
    items = room(floor=hexc('8a7a6a'), wall=hexc('d8d0c0'), wall2=hexc('c8bfae'), w=26, d=26, h=16)
    for i, c in enumerate(['c83a3a', '3a6ec8', 'e0b030']):  # stained glass
        items.append(box(M(T(-6 + i * 6, 9.5, -12.7), S(2.4, 5.0, 0.1)), hexc(c), 0.6, 0.02))
    items += [box(M(T(1.8, 1.5, -6.0), S(1.8, 3.0, 1.2)), hexc('6b4430')), box(M(T(1.8, 3.1, -5.8), Rx(-0.3), S(2.2, 0.2, 1.4)), hexc('6b4430'))]
    for z in (0.0, 3.5, 7.0):
        for sx in (-1, 1):
            items += [box(M(T(sx * 5.5, 1.1, z), S(7, 0.3, 1.6)), hexc('7a5233')), box(M(T(sx * 5.5, 2.3, z + 0.8), S(7, 2.2, 0.25)), hexc('7a5233'))]
    return items

def church_env(t):
    return env(INDOOR, sun_dir=(0.3, -1, -0.4), sun_col=(0.85, 0.78, 0.65), amb_sky=(0.55, 0.52, 0.48), shadow_center=(0, 2, 0), shadow_size=26)

def barbell(h):
    return [cyl(M(h, T(0, 0, 0.3), Rz(math.pi / 2), S(0.2, 7.0, 0.2)), hexc('aaaaaa')),
            cyl(M(h, T(-2.9, 0, 0.3), Rz(math.pi / 2), S(1.8, 0.5, 1.8)), hexc('222222')), cyl(M(h, T(2.9, 0, 0.3), Rz(math.pi / 2), S(1.8, 0.5, 1.8)), hexc('222222'))]

STAGE_Y = 1.5
def hall(t, back=False):
    items = room(floor=hexc('b08a5a'), wall=hexc('cfd8e8'), wall2=hexc('bfc8d8'), w=32, d=30, h=14)
    items += [box(M(T(0, STAGE_Y / 2, -10.5), S(20, STAGE_Y, 9)), hexc('6b4430')), box(M(T(0, STAGE_Y + 0.02, -10.5), S(20, 0.05, 9)), hexc('7a5233'))]
    # curtains + stable
    for sx in (-1, 1):
        items.append(box(M(T(sx * 10.5, 7, -10), S(2.0, 12, 1.0)), hexc('a01c2c')))
    items += [box(M(T(0, STAGE_Y + 5.5, -14.2), S(9, 0.4, 3.5)), hexc('8a6a44')), box(M(T(-4.2, STAGE_Y + 2.7, -13.5), S(0.4, 5.5, 0.4)), hexc('6b4430')),
              box(M(T(4.2, STAGE_Y + 2.7, -13.5), S(0.4, 5.5, 0.4)), hexc('6b4430'))]
    items += [box(M(T(0, STAGE_Y + 0.6, -12.0), S(2.2, 1.2, 1.2)), hexc('a07850')), box(M(T(0, STAGE_Y + 1.25, -12.0), S(1.8, 0.3, 0.9)), hexc('e8d36a'))]
    items.append(ball(M(T(0, 12.5, -14.5), S(0.9)), hexc('ffd84a'), 1.0))
    if back:  # the back wall with the vending machine
        items.append(box(M(T(0, 7, 15), S(32, 14, 0.5)), hexc('cfd8e8'), 0, 0))
    items += vending(t)
    return items

VM = (9.5, 13.4)
def vending(t, love=0.0):
    x, z = VM
    b = M(T(x, 0, z), Ry(math.pi))
    out = [box(M(b, T(0, 3.6, 0), S(3.6, 7.2, 2.2)), hexc('c8283a')), box(M(b, T(-0.4, 4.2, 1.12), S(2.4, 5.0, 0.05)), (0.55, 0.85, 1.0), 0.7, 0.02)]
    for r in range(5):
        for c in range(3):
            out.append(box(M(b, T(-1.2 + c * 0.8, 2.3 + r * 0.95, 1.0), S(0.5, 0.6, 0.3)), hexc(SHIRTS[(r * 3 + c) % 8]), 0.2))
    out.append(box(M(b, T(1.3, 4.5, 1.12), S(0.6, 1.6, 0.05)), (0.15, 0.15, 0.18)))
    return out

def hall_env(t, dim=0.0):
    return env(INDOOR, sun_dir=(0.2, -1, -0.5), sun_col=lerpv((0.85, 0.82, 0.76), (0.45, 0.42, 0.5), dim), amb_sky=lerpv((0.58, 0.58, 0.6), (0.3, 0.3, 0.38), dim),
               lights=[((0, 10, -6), (1.0, 0.9, 0.7), 18)], shadow_center=(0, 2, -4), shadow_size=30)

ROWS = [(x, z) for z in (0.0, 4.0, 8.0) for x in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5)]
NAN_I, MUM_I = 2, 3
def audience(t, mood=None, stand=0.0):
    out = []
    for i, (x, z) in enumerate(ROWS):
        st = NAN if i == NAN_I else (MUM if i == MUM_I else folk(i))
        p = dict(mouth='flat', eyes='open', rarm=(1.6, -0.1), rprop=phone_prop((0.9, 0.95, 1.0)))
        if mood: p.update(mood(i))
        out += chair(x, z, math.pi)
        if stand > 0:
            p = dict(p, jump=abs(math.sin(t * 7 + i)) * 0.5, larm=(2.8, 0.4), rarm=(2.8, -0.4), rprop=None, mouth='open', eyes='happy')
            out += character(M(T(x, 0, z), Ry(math.pi)), st, p, t)
        else:
            out += person(x, z, math.pi, st, p, t, talk=None, sitting=True)
    return out

KX, KZ = 1.6, -8.5
MX, MZ = -1.6, -8.5
AX, AZ = -5.0, -9.5
def cast(t, kai=None, kai_talk=0.0, mary=None, angel=None, kai_yaw=0.0):
    kp = dict(mouth='flat', eyes='open'); kp.update(kai or {})
    mp = dict(mouth='smile', eyes='open', larm=(0.9, 0.4), rarm=(0.9, -0.4)); mp.update(mary or {})
    ap = dict(mouth='smile', eyes='happy', larm=(2.4, 0.6), rarm=(1.5, -0.2), rprop=item_prop(hexc('3a8fb0'), (0.7, 1.0, 0.3))); ap.update(angel or {})
    return (person(KX, KZ, kai_yaw, JOSEPH, kp, t, talk=kai_talk, y=STAGE_Y) + person(MX, MZ, 0.15, MARY, mp, t, talk=None, y=STAGE_Y)
            + person(AX, AZ, 0.5, ANGEL, ap, t, talk=None, y=STAGE_Y))

def stage_cam(k=0.0):
    return dict(eye=(-1.6, 13.0, 10.5), target=(-1.6, STAGE_Y + 3.0, -9.0), fov=lerp(48, 44, k))

def kai_cam(fov=34, side=0.0):
    return dict(eye=(KX + 0.3 + side, STAGE_Y + 5.3, KZ + 7.3), target=(KX, STAGE_Y + 2.7, KZ), fov=fov + 16)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, others=lambda k: dict(hpitch=0.35, mouth='flat'), leo=dict(hpitch=0.35, mouth='flat'))
    talk = 1.0 if sg > 0.35 else 0.0
    for k, (x, z) in enumerate(DESKS):
        items += belly(M(T(x, 0, z + 0.4), Ry(math.pi)), t + k, talk, 0.8, -0.62)
    c = dict(eye=(0, 7.0, -9.5), target=(0, 3.0, 2.0), fov=52)
    ov = []
    if sg > 0.35:
        for i, (x, y) in enumerate(((260, 520), (800, 470), (540, 640))):
            ov.append(bubble('PIZZA!', x, y, 70, t, d * (0.35 + 0.08 * i)))
    if sg > 0.55: ov.append((ui.stamp('HUNGRY = STOMACH TALKS', bg=(230, 40, 40), size=70), 540, 1380, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1600, shake=0.008 if talk else 0)

def s_gags(t, d, G):
    sg = t / d
    B0, B1 = 0.3, 0.6
    if sg < B0:  # exams: everyone shouts pizza (close)
        items = classroom(t) + kids(t, others=lambda k: dict(hpitch=0.3, eyes='closed', mouth='flat'), leo=dict(hpitch=0.3, eyes='closed'))
        for k, (x, z) in enumerate(DESKS):
            items += belly(M(T(x, 0, z + 0.4), Ry(math.pi)), t + k, 1.0, 0.8, -0.62)
        c = dict(eye=(-2.2, 7.5, -8.8), target=(-2.2, 3.2, 3.0), fov=44)
        ov = [tag('EXAMS'), bubble('PIZZA! PIZZA!', 540, 560, 70, t, 0.1)]
        return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1600)
    if sg < B1:  # dad at the gym
        k = (sg - B0) / (B1 - B0)
        items = gym(t, crowd_n=0)
        lift = 0.5 + 0.5 * math.sin(t * 4)
        items += person(0, 2, 0.1, GYMDAD, dict(mouth='flat', eyes='tired', larm=(0.9 + 0.5 * lift, 0.3), rarm=(0.9 + 0.5 * lift, -0.3), rprop=barbell), t, talk=1.0 if k > 0.3 else 0.0)
        c = frame_cam([(0, 0, 2)], (0.1, 0.12, 1), fov=42, margin=1.5, height=7.0)
        ov = [tag("DAD AT THE GYM")]
        if k > 0.3: ov.append(bubble('KEBAB.', 540, 500, 90, t, d * (B0 + (B1 - B0) * 0.3)))
        return dict(items=items, cam=c, env=env(INDOOR, shadow_center=(0, 2, 0), shadow_size=24), ov=ov, cap_y=1600)
    k = (sg - B1) / (1 - B1)
    items = church(t)
    items += person(-0.6, -6.5, 0.15, VICAR, dict(mouth='flat' if k > 0.3 else 'smile', eyes='open', larm=(1.2, 0.3), rarm=(1.2, -0.3), talk=0.5 if k < 0.3 else 0), t, talk=1.0 if k > 0.3 else 0.0)
    items = [i for i in items]
    c = dict(eye=(0.2, 5.0, 3.5), target=(0.3, 3.4, -6.5), fov=42)
    ov = [tag('SUNDAY. THE VICAR.')]
    if k > 0.3: ov.append(bubble('IS IT LUNCH YET?', 540, 520, 70, t, d * (B1 + (1 - B1) * 0.3)))
    return dict(items=items, cam=c, env=church_env(t), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = snowy_street(t, night=False, with_party=False)
    items += person(0, 1.0, 0.1, KAI, dict(mouth='flat', eyes='open'), t, talk=0.0)
    B = 0.55
    if sg < B:
        c = frame_cam([(0, 0, 1.0)], (0.1, 0.1, 1), fov=lerp(40, 34, ease(sg / B)), margin=1.6, height=4.5)
        ov = [tag('KAI, 11')]
        if sg > 0.25: ov.append((ui.stamp('0 WORDS', bg=(30, 30, 40), size=110), 540, 1380, 1.0, pop(t, d * 0.25)))
        return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30), ov=ov, cap_y=1600)
    # doctors from London listening
    for i, x in enumerate((-2.6, 2.6)):
        items += character(M(T(x, 0, 1.6), Ry(-0.9 * (1 if x > 0 else -1))), dict(folk(i + 3), shirt=WHITE, sleeve=WHITE), dict(mouth='flat', eyes='look', lean=0.4, hpitch=0.3), t)
    c = frame_cam([(-2.6, 0, 1.6), (2.6, 0, 1.6), (0, 0, 1)], (0.0, 0.2, 1), fov=42, margin=1.2, height=5.0)
    ov = [tag('DOCTORS FROM LONDON', size=50)]
    if sg > 0.8: ov.append((ui.stamp('NOTHING', bg=(30, 30, 40), size=110), 540, 1380, 1.0, pop(t, d * 0.8)))
    return dict(items=items, cam=c, env=env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=30), ov=ov, cap_y=1600)

def s_nativity(t, d, G):
    sg = t / d
    items = hall(t) + cast(t) + audience(t)
    if sg < 0.45:
        c = stage_cam(ease(sg / 0.45))
        ov = [tag('THE SCHOOL NATIVITY'), tag('KAI = JOSEPH', 430, dark=True)]
    else:
        c = dict(eye=(0, 8.5, -7.5), target=(0, 2.5, 4.0), fov=55)
        ov = [tag('EVERY PARENT FILMING', size=52)]
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)

def s_silent(t, d, G):
    sg = t / d
    rum = sg > 0.6
    items = hall(t) + cast(t, kai=dict(eyes='wide' if rum else 'open', mouth='flat', hpitch=0.35 if rum else 0)) + audience(t)
    c = stage_cam(0.5) if sg < 0.6 else kai_cam(lerp(34, 28, ease((sg - 0.6) / 0.4)))
    ov = [tag('SILENT NIGHT', dark=True)]
    if rum: ov.append((ui.stamp('*RUMBLE*', bg=(230, 40, 40), size=110), 540, 1380, 1.0, pop(t, d * 0.6)))
    return dict(items=items, cam=c, env=hall_env(t, 0.6), ov=ov, vig=0.3 + 0.3 * sg, shake=0.012 if rum else 0, cap_y=1600)

def s_dinner(t, d, G):
    sg = t / d
    items = hall(t) + cast(t, kai=dict(eyes='wide', mouth='shock'), kai_talk=1.0, mary=dict(mouth='open', eyes='wide')) + audience(t, mood=lambda i: dict(mouth='open', eyes='wide'))
    c = kai_cam(32)
    ov = [tag('HIS STOMACH', dark=True)]
    if sg > 0.25: ov.append(bubble('THANK YOU, DINNER LADIES', 540, 520, 60, t, d * 0.25))
    if sg > 0.7: ov.append((ui.stamp('ALL SIX. BY NAME.', bg=(30, 120, 200), size=84), 540, 1380, 1.0, pop(t, d * 0.7)))
    return dict(items=items, cam=c, env=hall_env(t, 0.3), ov=ov, cap_y=1600)

def s_review(t, d, G):
    sg = t / d
    B = 0.5
    if sg < B:
        items = hall(t) + cast(t, kai=dict(eyes='wide', mouth='shock'), kai_talk=1.0) + audience(t, mood=lambda i: dict(mouth='shock', eyes='wide') if i == NAN_I else dict(mouth='open'))
        c = dict(eye=(-1.5, 4.2, -5.0), target=(-1.5, 3.0, 1.0), fov=44)
        ov = [bubble("NAN'S SPROUTS: 1 STAR", 540, 520, 62, t, 0.15), tag('NAN. FRONT ROW.', 330)]
        return dict(items=items, cam=c, env=hall_env(t, 0.3), ov=ov, cap_y=1600)
    items = hall(t) + cast(t, kai=dict(eyes='wide', mouth='flat'), kai_talk=1.0, kai_yaw=-0.6, angel=dict(mouth='shock', eyes='wide', larm=(1.0, 0.4), rarm=(1.5, -0.2))) + audience(t)
    c = dict(eye=(-1.7, 11.0, 6.5), target=(-1.7, STAGE_Y + 3.0, -9.0), fov=46)
    ov = [bubble('GABRIEL. YOU FINISHING THOSE CRISPS?', 540, 520, 52, t, d * B + 0.1)]
    return dict(items=items, cam=c, env=hall_env(t, 0.3), ov=ov, cap_y=1600)

def s_propose(t, d, G):
    sg = t / d
    if sg < 0.45:
        items = hall(t) + cast(t, kai=dict(eyes='wide', mouth='flat', hyaw=0.5), kai_talk=1.0, kai_yaw=0.35 * ease(min(1, sg * 3))) + audience(t)
        c = kai_cam(34)
        ov = [tag('IT TURNS TO...', size=52)]
        return dict(items=items, cam=c, env=hall_env(t, 0.3), ov=ov, cap_y=1600)
    items = hall(t, back=True) + audience(t, mood=lambda i: dict(hyaw=0.0, mouth='open', eyes='wide'))
    if sg > 0.75:
        items.append(ball(M(T(VM[0], 8.6 + 0.2 * math.sin(t * 5), VM[1] - 1), S(0.9 + 0.1 * math.sin(t * 8))), hexc('ff4f9a'), 1.0))
    c = dict(eye=(4.0, 9.8, -0.5), target=(VM[0], 4.2, VM[1]), fov=42)
    ov = [tag('THE VENDING MACHINE', size=52), bubble('WILL YOU MARRY ME?', 540, 520, 66, t, d * 0.5)]
    if sg > 0.75: ov.append((ui.stamp('ON ONE KNEE. MY KNEE.', bg=(230, 40, 120), size=80), 540, 1380, 1.0, pop(t, d * 0.75)))
    return dict(items=items, cam=c, env=hall_env(t, 0.3), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    B0, B1 = 0.25, 0.75
    if sg < B0:
        items = hall(t) + cast(t, kai=dict(eyes='happy', mouth='grin')) + audience(t, stand=1.0)
        c = dict(eye=(0, 8.5, -7.5), target=(0, 3.0, 4.0), fov=55)
        ov = [(ui.stamp('STANDING OVATION', bg=(30, 120, 200), size=90), 540, 400, 1.0, pop(t, 0.1))]
        return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)
    if sg < B1:
        items = hall(t) + cast(t, kai=dict(eyes='tired', mouth='flat'), kai_talk=1.0) + audience(t, stand=1.0)
        c = kai_cam(lerp(34, 30, ease((sg - B0) / (B1 - B0))))
        ov = [tag('THE VENDING MACHINE SAID YES', size=48)]
        if sg > 0.42: ov.append((ui.stamp('1.2M SUBSCRIBERS', bg=(230, 40, 40), size=84), 540, 1380, 1.0, pop(t, d * 0.42)))
        if sg > 0.6: ov.append(tag("I'M JUST THE GUY IT LIVES IN", 450, dark=True, size=46))
        return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)
    items = hall(t) + cast(t, kai=dict(eyes='open', mouth='flat'), kai_talk=0.0) + audience(t, stand=1.0)
    c = stage_cam(1.0)
    ov = [(ui.stamp('WHAT WOULD YOUR STOMACH SAY?', bg=(230, 40, 40), size=56), 540, 400, 1.0, pop(t, d * B1))]
    return dict(items=items, cam=c, env=hall_env(t), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, when you're hungry, your stomach says what it wants. [flat] Out loud.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.35, 'pop', 0.6), (d * 0.43, 'pop', 0.6), (d * 0.51, 'pop', 0.6)]),
    dict(say="[n] In exams, every stomach shouts pizza. [flat] Dad's stomach at the gym only says kebab. [n] The vicar's stomach asks if it's lunch yet. [flat] Every Sunday. [n] Nobody here has ever needed a dinner bell.", fn=s_gags, music=0.9,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.4), (d * 0.3, 'whoosh', 0.4), (d * 0.4, 'thud', 0.5), (d * 0.6, 'whoosh', 0.4), (d * 0.75, 'ding', 0.4)]),
    dict(say="[n] Me? I'm Kai. [flat] My stomach has never said a word. Not once in eleven years. [n] Mum thought it was broken. Doctors came from London. [flat] They listened for an hour. Nothing.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.25, 'ding', 0.5), (d * 0.55, 'whoosh', 0.4), (d * 0.8, 'sad_trombone', 0.4)]),
    dict(say="[drama] But one day, I'm Joseph in the school nativity. [n] The whole town is watching. [flat] Every parent is filming.", fn=s_nativity, music=0.8,
         sfx=lambda d, v: [(0.1, 'cheer', 0.4), (d * 0.45, 'whoosh', 0.4)]),
    dict(say="[whisper] We get to Silent Night. The whole hall goes quiet. [drama] Then I feel a rumble.", fn=s_silent, music=0.2,
         sfx=lambda d, v: [(d * 0.6, 'boom', 0.7), (d * 0.62, 'riser', 0.5)]),
    dict(say="[n] My stomach clears its throat. [up] It thanks the dinner ladies. By name. [flat] All six of them. [n] Then it reviews every school dinner since Year One.", fn=s_dinner, music=0.7,
         sfx=lambda d, v: [(d * 0.25, 'pop', 0.6), (d * 0.7, 'ding', 0.5)]),
    dict(say="[flat] It gives Nan's sprouts one star. Nan is in the front row. [q] Then it asks the Angel Gabriel if she's finishing her crisps.", fn=s_review, music=0.8,
         sfx=lambda d, v: [(0.15, 'scratch', 0.6), (d * 0.5, 'whoosh', 0.4)]),
    dict(say="[drama] Then it turns to the vending machine at the back of the hall. [up] And it proposes. [flat] On one knee. My knee.", fn=s_propose, music=0.9,
         sfx=lambda d, v: [(0.1, 'whoosh', 0.5), (d * 0.5, 'riser', 0.5), (d * 0.6, 'ding', 0.6)]),
    dict(say="[hype] Standing ovation. [n] The vending machine said yes. [flat] Now my stomach has its own agent. And its own channel. [flat] I'm just the guy it lives in. [q] What would your stomach say?", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.1, 'cheer', 0.9), (d * 0.25, 'cash', 0.5), (d * 0.42, 'notif', 0.6), (d * 0.75, 'ding', 0.5)]),
]
