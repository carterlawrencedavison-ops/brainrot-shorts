"""Short 34 — Little brother only speaks Italian brainrot. YOU CHOOSE: learn it, or take his tablet?"""
import math, random
from common import *
from lib2 import *
from lib3 import *
import ui, choices as C
from v3 import lounge, lounge_env, NAN
from v26 import dinner, seat_cam, SEATS, wide, YOU, THEO, PIG_HAND
from v21 import GRANDAD
from v19 import pop

OUTFILE = 'Short 34 - Italian Brainrot Brother.mp4'
HOOK = 'MY BROTHER ONLY SPEAKS ITALIAN BRAINROT'
HOOK_BG = (40, 150, 70)
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'happy'; SEED = 340; HANDHELD = True; GRADE = True
CAP_FIX = {}
HIGHLIGHT = ['patapim.', 'tung', 'sahur.', 'tralalero', 'tralala.', 'bombardiro', 'crocodilo.', 'ballerina', 'cappuccina.', 'gravyolini.', 'sproutini', 'brainrot', 'brainrot,', 'tablet?', 'a,', 'b,', 'lessons.']

def bubble(text, col=(255, 255, 255)):
    return ui.stamp(text.upper(), bg=col, fg=(20, 20, 30), size=70, rot=-3)

def tablet(h):
    return [box(M(h, T(0, -0.3, 0.55), Rx(-0.3), S(1.1, 0.8, 0.08)), (0.12, 0.12, 0.14)), box(M(h, T(0, -0.3, 0.6), Rx(-0.3), S(0.95, 0.65, 0.02)), (0.5, 0.9, 0.6), 0.8, 0)]

def sofa_scene(t, theo_pose, you_pose=None):
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    tp = dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin'); tp.update(theo_pose)
    items += character(M(T(-1.6, 0, 1.4), Ry(0.3)), THEO, tp, t)
    yp = dict(mouth='flat', eyes='open'); yp.update(you_pose or {})
    items += character(M(T(4.2, 0, 1.6), Ry(-1.75)), YOU, yp, t)
    return items

def sofa_cam(t, d):
    return frame_cam([(-1.6, 0, 1.4), (4.2, 0, 1.6)], (0.05, 0.28, 1), fov=44, margin=1.15)

# ---------- shots ----------
def s1(t, d, G):
    sg = t / d
    said = sg > 0.55
    items = sofa_scene(t, dict(rarm=(1.3, -0.2), rprop=tablet, hpitch=0.25 if not said else 0, hyaw=0.5 if said else 0, talk=0.8 if said else 0),
                       dict(talk=0.6 if 0.25 < sg < 0.55 else 0))
    ov = []
    if 0.25 < sg < 0.55: ov.append((ui.label_tag('"WHAT DO YOU WANT FOR DINNER?"', bg=(20, 20, 30), fg=(255, 255, 255), size=48), 540, 420))
    if said: ov.append((bubble('TUNG TUNG TUNG SAHUR'), 540, 600, 1.0, pop(t, d * 0.55)))
    return dict(items=items, cam=sofa_cam(t, d), env=lounge_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    said = sg > 0.35
    items = sofa_scene(t, dict(rarm=(1.3, -0.2), rprop=tablet, hyaw=0.5 if said else 0, talk=0.8 if 0.35 < sg < 0.7 else 0, mouth='grin', eyes='happy'),
                       dict(talk=0.6 if sg < 0.35 else 0, mouth='flat', eyes='tired' if sg > 0.7 else 'open'))
    ov = []
    if sg < 0.35: ov.append((ui.label_tag('"HOW WAS SCHOOL?"', bg=(20, 20, 30), fg=(255, 255, 255), size=52), 540, 420))
    if said: ov.append((bubble('TRALALERO TRALALA', (180, 230, 255)), 540, 500, 1.0, pop(t, d * 0.35)))
    if sg > 0.72: ov.append((ui.label_tag('EVERY. SINGLE. TIME.', bg=(200, 40, 50), fg=(255, 255, 255), size=56), 540, 640))
    return dict(items=items, cam=sofa_cam(t, d), env=lounge_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    said = sg > 0.42
    poses = dict(nan=dict(talk=0.6 if sg < 0.4 else 0, mouth='shock' if said else 'smile', eyes='wide' if said else 'open', rarm=(1.4, -0.2)),
                 theo=dict(mouth='grin', eyes='happy', talk=0.8 if 0.42 < sg < 0.7 else 0, larm=(2.6, 0.4) if said else (0.5, 0)))
    items = dinner(t, poses, pigs=3)
    c = frame_cam([(SEATS['theo'][0], 0, SEATS['theo'][1])], (0.15, 0.5, -1), fov=42, margin=1.7, height=5) if said else frame_cam([(SEATS['nan'][0], 0, SEATS['nan'][1])], (-0.15, 0.5, -1), fov=42, margin=1.7, height=5)
    ov = [(ui.label_tag('"PASS THE GRAVY, LOVE"', bg=(20, 20, 30), fg=(255, 255, 255), size=52), 540, 420)] if not said else \
         [(bubble('BOMBARDIRO CROCODILO', (255, 220, 120)), 540, 500, 1.0, pop(t, d * 0.42))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.015 if 0.42 < sg < 0.5 else 0)

def s4(t, d, G):
    items = sofa_scene(t, dict(rarm=(1.3, -0.2), rprop=tablet, hpitch=0.25, mouth='grin'), dict(mouth='flat', eyes='wide', sweat=True))
    ov = [C.choice_ov(t, d, 'He only speaks Italian brainrot. Do you...', 'Learn Italian brainrot', 'Take his tablet')]
    return dict(items=items, cam=sofa_cam(t, d), env=lounge_env(t), ov=ov, vig=0.45, cap_y=1720)

def s5(t, d, G):
    sg = t / d
    morning = sg > 0.4
    if not morning:
        items = lounge(t) + couch(0, 1, hexc('56607a')) + character(M(T(0, 0, 1.4)), YOU, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, rarm=(1.3, -0.2), rprop=tablet,
                                                                                               hpitch=0.3, eyes='tired', mouth='flat'), t)
        c = frame_cam([(0, 0, 1.4)], (0.2, 0.3, 1), fov=42, margin=1.5)
        ov = [C.banner_ov(t, 'A', 'You learned Italian brainrot'), (ui.label_tag('STUDYING · 2:00 AM', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 520)]
        e = lounge_env(t, warm=0.6)
    else:
        items = sofa_scene(t, dict(rarm=(1.3, -0.2), rprop=tablet, hyaw=0.5, mouth='flat', eyes='wide', brows='up'),
                           dict(mouth='grin', eyes='happy', talk=0.7 if sg < 0.7 else 0, larm=(2.6, 0.3)))
        c = sofa_cam(t, d)
        ov = [C.banner_ov(t, 'A', 'You learned Italian brainrot'), (bubble('BALLERINA CAPPUCCINA', (255, 190, 220)), 540, 520, 1.0, pop(t, d * 0.4))]
        if sg > 0.72: ov.append((ui.label_tag("HE THINKS YOU'RE THE WEIRD ONE", bg=(200, 40, 50), fg=(255, 255, 255), size=46), 540, 660))
        e = lounge_env(t)
    return dict(items=items, cam=c, env=e, ov=ov)

def s6(t, d, G):
    sg = t / d
    taken = sg > 0.15
    items = sofa_scene(t, dict(rarm=(0.4, 0) if taken else (1.3, -0.2), rprop=None if taken else tablet, mouth='grin', eyes='happy', larm=(2.5, 0.4) if sg > 0.5 else (0.4, 0),
                               talk=0.8 if sg > 0.5 else 0), dict(rarm=(1.5, -0.2), rprop=tablet if taken else None, mouth='flat' if sg < 0.5 else 'shock', eyes='wide'))
    ov = [C.banner_ov(t, 'B', 'You took his tablet')]
    if sg > 0.5: ov.append((bubble('SPROUTINI GRAVYOLINI', (180, 240, 160)), 540, 520, 1.0, pop(t, d * 0.5)))
    if sg > 0.78: ov.append((ui.label_tag('HE MADE UP A NEW ONE', bg=(200, 40, 50), fg=(255, 255, 255), size=54), 540, 660))
    return dict(items=items, cam=sofa_cam(t, d), env=lounge_env(t), ov=ov)

def s7(t, d, G):
    sg = t / d
    poses = dict(nan=dict(mouth='grin', eyes='happy', talk=0.8 if sg > 0.45 else 0, larm=(2.6, 0.4) if sg > 0.45 else (0.5, 0)),
                 theo=dict(mouth='shock' if sg > 0.45 else 'grin', eyes='wide'))
    items = dinner(t, poses, pigs=3)
    c = frame_cam([(SEATS['nan'][0], 0, SEATS['nan'][1]), (SEATS['theo'][0], 0, SEATS['theo'][1])], (0.3, 0.75, -1), fov=54, margin=1.0, height=6)
    ov = [(bubble('TUNG TUNG TUNG… SAHUR', (255, 220, 120)), 540, 500, 1.0, pop(t, d * 0.45))] if sg > 0.45 else []
    if sg > 0.75: ov.append((ui.label_tag('NAN KNOWS ALL OF THEM', bg=(40, 150, 70), fg=(255, 255, 255), size=56), 540, 650))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    words = ['TRALALERO?', 'TRALALA!', 'BOMBARDIRO…', 'CROCODILO!']
    k = int(t * 1.6) % 4
    poses = dict(nan=dict(mouth='grin', eyes='happy', talk=0.8 if k % 2 == 0 else 0), theo=dict(mouth='grin', eyes='happy', talk=0.8 if k % 2 else 0),
                 mum=dict(mouth='flat', eyes='tired'), dad=dict(mouth='flat', eyes='wide'), grandad=dict(mouth='flat', eyes='wide'), you=dict(mouth='flat', eyes='tired'))
    items = dinner(t, poses, pigs=1)
    c = wide(t, d)
    ov = [(bubble(words[k], (255, 220, 120) if k % 2 == 0 else (180, 230, 255)), 540, 480, 1.0, pop(t, int(t * 1.6) / 1.6))]
    if sg > 0.55: ov.append((ui.label_tag('NOBODY ELSE UNDERSTANDS', bg=(20, 20, 30), fg=(255, 210, 60), size=56), 540, 640))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s9(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(-1.6, 0, 1.4), Ry(0.3)), GRANDAD, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='flat', eyes='open', rarm=(1.3, -0.2),
                       rprop=lambda h: [box(M(h, T(0, -0.3, 0.55), S(0.7, 0.9, 0.06)), WHITE, 0.2)], hpitch=0.3), t)
    items += character(M(T(1.8, 0, 2.6), Ry(-0.8)), THEO, dict(mouth='grin', eyes='happy', talk=0.7, rarm=(2.0, -0.6)), t)
    c = frame_cam([(-1.6, 0, 1.4), (1.8, 0, 2.6)], (0.1, 0.28, 1), fov=44, margin=1.25)
    ov = [(ui.stamp("GRANDAD'S TAKING LESSONS", bg=(40, 150, 70), size=72), 540, 470, 1.0, pop(t, d * 0.2))] if sg > 0.2 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s10(t, d, G):
    items = sofa_scene(t, dict(rarm=(1.3, -0.2), rprop=tablet, mouth='grin'), dict(mouth='grin'))
    ov = [(C.choice_card('Learn it or take the tablet? Comment below', 'Learn Italian brainrot', 'Take his tablet', None, None), 540, 720, 1.0, 0.9)]
    return dict(items=items, cam=sofa_cam(t, d), env=lounge_env(t), ov=ov, cap_y=1720)

SHOTS = [
    dict(say="[n] My little brother only speaks Italian brainrot now. [up] Ask him what he wants for dinner? [hype] Tung tung tung sahur.", fn=s1,
         sfx=lambda d, v: [(d * 0.55, 'boom', 0.7)]),
    dict(say="[n] Ask him how school was? [hype] Tralalero tralala. [flat] Every single time. [n] Has he done his homework? [hype] Brr brr patapim.", fn=s2, music=0.7,
         sfx=lambda d, v: [(d * 0.35, 'pop', 0.6)]),
    dict(say="[n] At Christmas dinner, Nan asks him to pass the gravy. [hype] Bombardiro crocodilo. [n] Nan nearly drops her fork.", fn=s3, music=0.6,
         sfx=lambda d, v: [(d * 0.42, 'boom', 0.8)]),
    dict(say="[q] So, do you learn Italian brainrot, [up] or take his tablet? [n] Choose wisely. [fast] Three, two, one.", fn=s4, music=0.3, pad=0.6,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5)]),
    dict(say="[n] If you picked A, [up] you study all night. [n] Next morning, you look him in the eye and say, [hype] ballerina cappuccina. [flat] He looks at you like you're the weird one.", fn=s5,
         music=0.8, sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.4, 'ding', 0.6)]),
    dict(say="[n] If you picked B, [flat] you take the tablet. [drama] So he starts inventing new ones. [hype] Sproutini gravyolini.", fn=s6, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.5), (d * 0.5, 'boom', 0.7)]),
    dict(say="[n] Then Nan gets involved. [up] Turns out she's been watching them all week. [hype] She knows every single one.", fn=s7, music=1.0,
         sfx=lambda d, v: [(d * 0.45, 'boom', 0.7)]),
    dict(say="[n] Now Nan and my brother only talk to each other in brainrot. [flat] Nobody else understands a word. [n] Mum has started a support group.", fn=s8, music=1.1),
    dict(say="[n] Grandad's taking lessons. [up] He's got a notebook. [flat] He's on chapter two.", fn=s9, music=0.9),
    dict(say="[q] Learn it, or take the tablet? [n] Comment A or B. [hype] Tung tung tung sahur.", fn=s10, pad=1.8, music=1.0),
]
