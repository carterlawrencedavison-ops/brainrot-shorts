"""Short 112 — Leo (Pleccative Leo) finds a secret 13th month between Christmas and New Year: Decembuary. ~45s, classroom. Manual batch 2026-12-20, original voice."""
import math, functools
from PIL import ImageDraw
from common import *
from lib2 import *
import ui
from v8 import chair
from v19 import SITC
from v17 import classroom, class_env, kids, hale, DESKS, LEO_I, LEO, HEAD, SITK, pop

OUTFILE = 'Short 112 - Decembuary.mp4'
HOOK = 'HE FOUND A SECRET 13TH MONTH'
HOOK_BG = (40, 90, 60)
MUSIC = 'party'; BPM = 120; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1120; HANDHELD = True; GRADE = True
CAP_FIX = {'thirteen': '13', 'Thirteen': '13'}
HIGHLIGHT = ['decembuary', 'thursday', 'leo', 'thirteen', '13', 'vibes']

def leo_close(t, d, k=0.0):
    x, z = DESKS[LEO_I]
    return cam_lerp(((x - 0.6, 4.6, z - 6.0), (x, 4.2, z)), ((x - 0.4, 4.6, z - 5.0), (x, 4.3, z)), k, (40, 36))

def hale_cam(k=0.0):
    return cam_lerp(((1.0, 6.2, 4.5), (-4.5, 4.6, -7.5)), ((0.0, 6.0, 2.5), (-4.5, 4.7, -7.5)), k, (40, 38))

def back_cam(t, d):
    return cam_lerp(((4.5, 9.5, 13.0), (-2.0, 3.6, -5.5)), ((4.0, 9.0, 11.5), (-2.0, 3.6, -5.5)), t / d, (54, 52))

def class_cam(t, d):
    return cam_lerp(((7, 8.5, -9.5), (-1.5, 3.4, 1.0)), ((6.2, 8.2, -9.0), (-1.5, 3.4, 0.5)), t / d, (56, 54))

@functools.lru_cache(maxsize=4)
def calendar(stage):
    w, h = 900, 760
    img = ui.rounded(w, h, 30, (252, 252, 248, 255), (40, 40, 40, 255), 6)
    dr = ImageDraw.Draw(img)
    dr.text((450, 60), "LEO'S CALENDAR", font=ui.font(54, 1), fill=(30, 30, 30), anchor='mm')
    months = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC', 'DECEMBUARY']
    for i, m in enumerate(months):
        if i == 12:
            if stage < 1: continue
            dr.rounded_rectangle((70, 560, 830, 720), 26, fill=(60, 90, 220))
            dr.text((450, 620), 'DECEMBUARY', font=ui.font(66, 1), fill=(255, 255, 255), anchor='mm')
            dr.text((450, 690), 'no dates, just vibes and leftovers', font=ui.font(30, 2), fill=(220, 230, 255), anchor='mm')
            continue
        x = 70 + (i % 4) * 195; y = 120 + (i // 4) * 140
        dr.rounded_rectangle((x, y, x + 175, y + 120), 18, fill=(235, 238, 242), outline=(170, 170, 180), width=3)
        dr.text((x + 87, y + 60), m, font=ui.font(44, 1), fill=(60, 60, 70), anchor='mm')
    return ui.drop_shadow(img)

def phone_card(day):
    return ui.stamp(day, bg=(20, 20, 30), size=96)

def s1(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, leo=dict(mouth='smile'))
    items += hale(t, dict(rarm=(2.2, -0.3), talk=0.7 if sg < 0.55 else 0, mouth='open' if sg < 0.55 else 'flat'))
    ov = [(ui.label_tag('LAST WEEK BEFORE CHRISTMAS', bg=(20, 60, 40), fg=(255, 255, 255), size=50), 540, 600)]
    if sg > 0.35: ov.append((ui.label_tag('WHAT COMES AFTER DECEMBER?', bg=(255, 255, 255), size=52), 540, 720, min(1, (sg - 0.35) * 8)))
    return dict(items=items, cam=back_cam(t, d), env=class_env(t), ov=ov)

def s2(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, leo=dict(rarm=(3.0, 0.1) if sg < 0.45 else (0.4, 0), mouth='grin' if sg > 0.4 else 'flat', talk=0.6 if sg > 0.4 else 0, brows='up'))
    ov = [(ui.stamp('DECEMBUARY', bg=(60, 90, 220), size=104), 540, 470, 1.0, pop(t, d * 0.45))] if sg > 0.45 else []
    return dict(items=items, cam=leo_close(t, d, sg), env=class_env(t), ov=ov)

def s3(t, d, G):
    sg = t / d
    if sg < 0.35:
        items = classroom(t) + hale(t, dict(mouth='flat', talk=0.6, larm=(1.2, 0.5), rarm=(1.2, 0.5)))
        return dict(items=items, cam=hale_cam(sg), env=class_env(t), cap_y=1660)
    items = classroom(t) + kids(t, leo=dict(mouth='grin', talk=0.7, larm=(1.6, 0.6), rarm=(1.6, 0.6), brows='up'))
    ov = []
    for i, (txt, y) in enumerate((('27TH?', 420), ('28TH?', 560), ('BLURSDAY?', 700))):
        k = sg - (0.45 + i * 0.12)
        if k > 0: ov.append((ui.label_tag(txt, bg=(255, 255, 255), size=58), 540 + (-170, 170, 0)[i], y, min(1, k * 8)))
    return dict(items=items, cam=leo_close(t, d, 0.5), env=class_env(t), ov=ov)

def s4(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, leo=dict(mouth='grin'), skip=())
    ov = [(calendar(1 if sg > 0.35 else 0), 540, 620, min(1, t / 0.25), 0.95)]
    return dict(items=items, cam=class_cam(t, d), env=class_env(t), ov=ov, cap_y=1640)

def s5(t, d, G):
    sg = t / d
    pose = dict(rarm=(1.7, -0.2), hpitch=0.35, rprop=phone_prop((0.9, 0.95, 1.0)), mouth='flat' if sg < 0.5 else 'shock',
                eyes='open' if sg < 0.5 else 'wide', sweat=sg > 0.6)
    items = classroom(t) + hale(t, pose)
    ov = [(phone_card('THURSDAY'), 540, 470, 1.0, pop(t, d * 0.2))] if sg > 0.2 else []
    if sg > 0.6: ov.append((ui.label_tag('(FOR 4 DAYS)', bg=(255, 255, 255), size=56), 540, 610))
    return dict(items=items, cam=hale_cam(0.6 + 0.4 * sg), env=class_env(t), ov=ov, cap_y=1660, shake=0.012 if sg > 0.6 else 0)

def s6(t, d, G):
    sg = t / d
    walk = ease(min(1, sg / 0.4))
    shout = sg > 0.55
    jump = lambda k: dict(SITK, larm=(2.8, 0.4), rarm=(2.8, 0.4), mouth='open', eyes='happy', jump=-0.62 + 0.25 * abs(math.sin(t * 8 + k))) if shout else dict(SITK)
    items = classroom(t) + kids(t, leo=jump(LEO_I), others=jump)
    items += character(M(T(9 - 4 * walk, 0, -8), Ry(-0.5)), HEAD, dict(walk=1.0 if walk < 1 else 0, mouth='flat' if not shout else 'shock',
                                                                        eyes='open' if not shout else 'wide'), t)
    items += hale(t, dict(mouth='flat', eyes='tired'))
    ov = [(ui.stamp('DECEMBUARY!', bg=(60, 90, 220), size=110, rot=-4), 540, 470, 1.0, pop(t, d * 0.55))] if shout else []
    return dict(items=items, cam=back_cam(t, d), env=class_env(t), ov=ov, shake=0.02 if 0.55 < sg < 0.7 else 0)

@functools.lru_cache(maxsize=2)
def cert():
    w, h = 820, 420
    img = ui.rounded(w, h, 20, (255, 250, 230, 255), (200, 160, 40, 255), 10)
    dr = ImageDraw.Draw(img)
    dr.text((410, 80), 'CERTIFICATE', font=ui.font(64, 1), fill=(150, 110, 20), anchor='mm')
    dr.text((410, 190), 'Leo, Year 7', font=ui.font(52, 2), fill=(40, 40, 40), anchor='mm')
    dr.text((410, 280), 'for discovering Decembuary', font=ui.font(40, 2), fill=(60, 60, 60), anchor='mm')
    return ui.drop_shadow(img)

def s7(t, d, G):
    sg = t / d
    if sg < 0.55:
        items = classroom(t) + kids(t, leo=dict(mouth='grin', eyes='happy', larm=(1.4, 0.3), rarm=(1.4, 0.3)))
        ov = [(cert(), 540, 560, min(1, t / 0.25), 0.9)]
        return dict(items=items, cam=leo_close(t, d, 0.3), env=class_env(t), ov=ov, cap_y=1640)
    items = classroom(t) + chair(-8, -9.4, 0.0) + hale(t, dict(SITC, mouth='flat', eyes='closed', lean=0.45, hpitch=0.8, larm=(1.0, 0.2), rarm=(1.0, 0.2)), pos=(-8, -9.4), yaw=0.0)
    items += [ball(M(T(-7.2 + 0.4 * math.sin(t * 2), 6.6 + 0.3 * ((t * 0.8) % 1), -8.4), S(0.25 + 0.2 * ((t * 0.8) % 1))), WHITE, 0.3)]
    ov = [(ui.label_tag('MR HALE: HAVING A LIE DOWN', bg=(255, 255, 255), size=50), 540, 470)]
    c = cam_lerp(((-5.0, 6.6, 0.5), (-8, 3.6, -8.0)), ((-5.5, 6.2, -0.8), (-8, 3.6, -8.0)), (sg - 0.55) / 0.45, (44, 40))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1640)

def s8(t, d, G):
    sg = t / d
    items = classroom(t) + kids(t, leo=dict(mouth='grin', larm=(1.2, 0.4), rarm=(1.2, 0.4)))
    ov = [(ui.label_tag('WHAT DAY IS IT RIGHT NOW?', bg=(20, 20, 30), fg=(255, 210, 60), size=54), 540, 520)]
    return dict(items=items, cam=leo_close(t, d, 0.2), env=class_env(t), ov=ov)

SHOTS = [
    dict(say="[n] Last week before Christmas. Mr Hale asks, [q] what comes after December? [n] Everyone says January.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] Leo puts his hand up. | [flat] Decembuary.", fn=s2, sfx=[(0.9, 'boom', 0.6)]),
    dict(say="[n] Mr Hale says that's not a month. [up] Leo says, then what are the days between Christmas and New Year? [n] Nobody knows what day it is.", fn=s3),
    dict(say="[n] Leo draws the calendar. Thirteen months. [up] Decembuary has no dates. [n] Just vibes, leftovers, and the same film on every channel.", fn=s4, sfx=[(0.3, 'pop', 0.5)]),
    dict(say="[n] Mr Hale checks his phone. [flat] It says Thursday. [drama] It's been Thursday for four days.", fn=s5, sfx=[(0.5, 'ding', 0.5)]),
    dict(say="[n] The head teacher walks in. [q] What's going on? [n] And the whole class shouts, | [hype] Decembuary!", fn=s6, music=1.1,
         sfx=[(0.2, 'door', 0.5), (2.8, 'cheer', 0.6)]),
    dict(say="[n] Now it's on the school calendar. [up] Leo got a certificate. [flat] Mr Hale is having a lie down.", fn=s7),
    dict(say="[n] Comment what day it is right now. [flat] Be honest. You don't know.", fn=s8, pad=1.2, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
