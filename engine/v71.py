"""Short 71 — 'In this town, your shadow does whatever you actually want to do.' At the dentist every shadow is already out the door; Dad says he loves Mum's cooking while his shadow orders a pizza; Mr Hale's shadow has been asleep in every lesson since 2009. Leah's shadow just copies her, exactly (the doctor has never seen it). Christmas dinner at Nan's: Nan's famous sprout trifle. Everyone says 'mmm, lovely' while every shadow on the wall climbs out of the window; Dad's shadow feeds his to the dog, Grandad's hides under the table. Nan turns round and sees the wall; even her own shadow is putting the trifle in the bin. Everyone looks at Leah: her shadow is having seconds. Turns out it never copied her: she just always does what she wants, and she really loves sprout trifle. Now Nan's shadow and hers have trifle every Sunday. ~65s story."""
import math, random
from common import *
from lib2 import *
import ui
from v3 import MUM, DAD, NAN, dog
from v8 import chair
from v17 import classroom, class_env, HALE
from v19 import pop
from v21 import GRANDAD
from v64 import tag, st, folk, day_env

OUTFILE = 'Short 71 - Shadows Do What You Want.mp4'
HOOK = None
MUSIC = 'lofi'; BPM = 86; MUSIC_GAIN = 0.14
EXPRESSIVE = True; VOICE = 'northern'; SEED = 710; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'two thousand and nine.': '2009.'}
HIGHLIGHT = ['shadow', 'shadow?', 'door.', 'pizza.', 'asleep', 'leah.', 'copies', 'exactly.', 'trifle.', 'trifle', 'window.', 'lovely.', 'bin.', 'seconds.', 'wall.', 'want.', 'sunday.']

LEAH = dict(skin=SKIN, shirt=hexc('7a4fd0'), sleeve=hexc('7a4fd0'), pants=hexc('2b2f3a'), hair=(hexc('c0392b'), 'long'), scale=0.8, seed=711)
NANX = dict(NAN, hat=('santa', hexc('d42a2a')))
DOC = dict(skin=SKIN2, shirt=WHITE, sleeve=WHITE, pants=hexc('3a3f4a'), hair=(hexc('111111'), 'flat'), glasses=hexc('222222'), seed=712)
SIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.62)
SHC = (0.07, 0.05, 0.09)
WALL_Z = -10.7

def shade(st):
    """black silhouette version of a style"""
    d = dict(skin=SHC, shirt=SHC, sleeve=SHC, pants=SHC, shoes=SHC, scale=st.get('scale', 1.0), seed=st.get('seed', 0))
    if st.get('hair'): d['hair'] = (SHC, st['hair'][1])
    if st.get('hat'): d['hat'] = (st['hat'][0], SHC)
    return d

def shadow(x, y, st, pose, t, z=WALL_Z, s=1.25, rot=0.0):
    """character flattened onto the wall at depth z"""
    return character(M(T(x, y, z), Rz(rot), S(s, s, 0.03)), shade(st), pose, t)

# ---------- sets ----------
def dining(t, window=True):
    items = room(floor=hexc('8a5a3a'), wall=hexc('f2e6c9'), wall2=hexc('e6d8b8'), w=28, d=22, h=18)
    if window:
        items += [box(M(T(8.0, 6.8, -10.85), S(4.4, 4.4, 0.2)), hexc('f5f5f5')), box(M(T(8.0, 6.8, -10.75), S(3.8, 3.8, 0.1)), (0.35, 0.45, 0.75), 0.6, 0)]
    items += [box(M(T(-9.5, 8.5, -10.8), S(2.4, 1.8, 0.1)), hexc('6b4430')), box(M(T(-9.5, 8.5, -10.72), S(2.0, 1.4, 0.05)), hexc('9ac0d8'), 0.2, 0)]
    return items

def room_env(t, warm=1.0):
    return env(INDOOR, sun_dir=(0.4, -1, -0.5), sun_col=(0.75, 0.72, 0.66), amb_sky=(0.56, 0.54, 0.52), amb_gnd=(0.3, 0.24, 0.2),
               lights=[((-6, 8, -2), (0.9 * warm, 0.75 * warm, 0.5 * warm), 16)], shadow_center=(0, 2, -3), shadow_size=22)

def facade(t):
    items = snowy_street(t, night=False, with_party=False, z_road=-14)
    items += [box(M(T(0, 7, -8.5), S(22, 14, 1.0)), hexc('e8dcc0'), 0, 0.0), box(M(T(0, 14.3, -8.5), S(22.5, 0.6, 1.4)), hexc('9a8a70'))]
    items += [box(M(T(-8.5, 2.5, -7.95), S(2.4, 5.0, 0.1)), hexc('5b3d29'))]
    return items

def trifle(m, s=1.0, eaten=0.0):
    out = [cyl(M(m, T(0, 0.5 * s, 0), S(1.3 * s, 1.0 * s, 1.3 * s)), (0.85, 0.92, 0.95), 0.05)]
    out += [cyl(M(m, T(0, 0.25 * s, 0), S(1.2 * s, 0.4 * s, 1.2 * s)), hexc('5aa83e')),
            cyl(M(m, T(0, 0.6 * s, 0), S(1.2 * s, 0.3 * s, 1.2 * s)), hexc('f2d27a')),
            cyl(M(m, T(0, 0.9 * s * (1 - 0.5 * eaten), 0), S(1.22 * s, 0.25 * s, 1.22 * s)), hexc('fbf7ee'))]
    for i in range(5):
        a = i * 1.26
        out.append(ball(M(m, T(0.7 * s * math.cos(a), 1.05 * s, 0.7 * s * math.sin(a)), S(0.32 * s)), hexc('3f8a2e')))
    return out

def trifle_prop(hand):
    return trifle(M(hand, T(0, -0.3, 0.9)), 0.7)

def spoon_prop(hand):
    return [box(M(hand, T(0, 0.1, 0.5), Rx(-0.6), S(0.12, 1.0, 0.12)), (0.8, 0.8, 0.85), 0.1, 0), ball(M(hand, T(0, 0.55, 0.85), S(0.3, 0.12, 0.35)), (0.8, 0.8, 0.85), 0.1)]

def bowl(x, z, full=True):
    out = [cyl(M(T(x, 3.25, z), S(0.9, 0.35, 0.9)), WHITE)]
    if full: out.append(cyl(M(T(x, 3.45, z), S(0.75, 0.05, 0.75)), hexc('9ac860')))
    return out

TABLE_Z = -3.0
def cushion(x, z):
    return [box(M(T(x, 1.75, z + 0.1), S(1.9, 0.95, 1.9)), hexc('e86a9a'), 0, 0.3)]
FAM = [(-3.3, MUM), (-1.1, DAD), (1.1, GRANDAD), (3.3, LEAH)]
def family(t, mood=None, skip=(), yaws=None):
    out = dining_table(0, TABLE_Z, w=9, d=3.2)
    for i, (x, S_) in enumerate(FAM):
        out += chair(x, TABLE_Z - 2.6, 0.0)
        out += bowl(x, TABLE_Z + 0.4)
        if i in skip: continue
        p = dict(SIT, mouth='smile', eyes='open')
        if mood: p.update(mood(i))
        if S_ is LEAH:
            p['jump'] = 0.35; out += cushion(x, TABLE_Z - 2.6)
        yaw = yaws[i] if yaws else 0.0
        out += character(M(T(x, 0, TABLE_Z - 2.3), Ry(yaw)), S_, p, t)
    return out

def fam_cam(k=0.0):
    return dict(eye=(0.0, 7.4, 8.5), target=(0.0, 5.2, -6.0), fov=54 - 4 * k)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    items = facade(t)
    for k, (x, i) in enumerate([(-3.2, 1), (0.0, 2), (3.2, 4)]):
        items += character(M(T(x, 0, -2.0), Ry(0.0)), folk(i), dict(mouth='flat', eyes='open'), t)
        jy = abs(math.sin(t * 6 + k)) * 0.8
        items += shadow(x + 1.4, 0.3, folk(i), dict(mouth='grin', jump=jy, larm=(2.8, 0.8), rarm=(2.8, -0.8), lean=0.2 * math.sin(t * 6)), t, z=-7.9, s=1.2)
    c = frame_cam([(-3.2, 0, -2.0), (4.6, 0, -7.9)], (0.0, 0.12, 1), fov=40, margin=1.2, height=8.0)
    ov = [tag('IN THIS TOWN')]
    if sg > 0.55: ov.append(st('YOUR SHADOW DOES WHAT YOU WANT', t, d * 0.55, bg=(40, 40, 60), size=56))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1640)

def s_dentist(t, d, G):
    sg = t / d
    items = dining(t, window=False)
    items += [box(M(T(-7.5, 3.5, -10.8), S(3.0, 7.0, 0.15)), hexc('5b3d29'))]
    for k, x in enumerate((-2.5, 0.5, 3.5)):
        items += chair(x, -5.0, 0.0)
        items += character(M(T(x, 0, -4.7), Ry(0.0)), folk(k + 5), dict(SIT, mouth='flat', eyes='tired'), t)
        sx = x + 1.2 - (sg * 9.0 + k * 0.3)
        if sx > -7.5:
            items += shadow(sx, 0.2, folk(k + 5), dict(walk=1.0, mouth='grin'), t)
    c = frame_cam([(-2.5, 0, -4.7), (3.5, 0, -4.7), (-7.5, 0, WALL_Z)], (0.1, 0.15, 1), fov=42, margin=1.15, height=8.0)
    ov = [tag('THE DENTIST')]
    if sg > 0.5: ov.append(st('SHADOWS: GONE', t, d * 0.5, size=96, y=1380))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1660)

def phone_sh(hand):
    return [box(M(hand, T(0, -0.1, 0.45), S(0.6, 1.0, 0.1)), SHC)]

def s_dad(t, d, G):
    sg = t / d
    items = dining(t) + dining_table(0, TABLE_Z, w=7, d=3.2)
    items += chair(-1.4, TABLE_Z - 2.6, 0.0) + chair(1.4, TABLE_Z - 2.6, 0.0) + bowl(-1.4, TABLE_Z + 0.4) + bowl(1.4, TABLE_Z + 0.4)
    items += character(M(T(-1.4, 0, TABLE_Z - 2.3), Ry(0.2)), MUM, dict(SIT, mouth='grin', eyes='happy'), t)
    items += character(M(T(1.4, 0, TABLE_Z - 2.3), Ry(-0.2)), DAD, dict(SIT, mouth='grin', eyes='happy', rarm=(1.2, -0.2), rprop=spoon_prop), t)
    items += shadow(3.6, 0.4, DAD, dict(mouth='open', rarm=(2.7, 0.3), rprop=phone_sh, talk=1.0), t)
    c = frame_cam([(-1.4, 0, TABLE_Z - 2.3), (1.4, 0, TABLE_Z - 2.3), (3.6, 7, WALL_Z)], (0.0, 0.15, 1), fov=40, margin=1.25, height=7.5)
    ov = [tag("DAD: 'I LOVE YOUR COOKING'", size=48)]
    if sg > 0.45: ov.append(st("SHADOW: ORDERING PIZZA", t, d * 0.45, bg=(230, 120, 30), size=64, y=1400))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1680)

def s_hale(t, d, G):
    sg = t / d
    items = classroom(t)
    items += character(M(T(-2.4, 0, -7.0), Ry(0.3)), HALE, dict(mouth='open', eyes='wide', talk=1.0, rarm=(1.0, -0.4)), t)
    items += shadow(2.2, 6.8, HALE, dict(eyes='closed', mouth='flat'), t, z=-10.45, s=1.0, rot=math.pi / 2)
    c = dict(eye=(-0.4, 6.2, 5.0), target=(-0.4, 5.2, -8.0), fov=56)
    ov = [tag("MR HALE'S SHADOW")]
    zz = 'Z' * (1 + int(t * 2) % 3)
    ov.append((ui.label_tag(zz, bg=(30, 30, 40), fg=(255, 255, 255), size=60), 760, 560))
    if sg > 0.45: ov.append(st('ASLEEP SINCE 2009', t, d * 0.45, bg=(40, 90, 170), size=76, y=1400))
    return dict(items=items, cam=c, env=class_env(t), ov=ov, cap_y=1680)

def s_me(t, d, G):
    sg = t / d
    items = facade(t)
    w = math.sin(t * 2.2)
    pose = dict(mouth='flat', eyes='open', larm=(1.5 + 1.2 * w, 0.4), rarm=(0.2, 0))
    items += character(M(T(0, 0, -3.0), Ry(0.0)), LEAH, pose, t)
    items += shadow(2.8, 0.3, LEAH, pose, t, z=-7.9, s=1.2)
    if sg > 0.65:
        items += character(M(T(-3.2, 0, -2.4), Ry(0.4)), DOC, dict(mouth='shock', eyes='wide', larm=(1.2, 0.3), lprop=item_prop(WHITE, (0.9, 1.2, 0.1))), t)
    c = frame_cam([(-3.2, 0, -2.4), (0, 0, -3.0), (3.6, 0, -7.9)], (0.0, 0.1, 1), fov=40, margin=1.2, height=5.5)
    ov = [tag('LEAH, 10')]
    if sg > 0.3: ov.append(st('SHADOW: COPIES ME', t, d * 0.3, bg=(120, 60, 200), size=74, y=1380))
    if sg > 0.7: ov.append(tag('DOCTOR: NEVER SEEN IT', 470, dark=True, size=48))
    return dict(items=items, cam=c, env=day_env(), ov=ov, cap_y=1680)

def s_trifle(t, d, G):
    sg = t / d
    items = dining(t) + family(t, mood=lambda i: dict(mouth='flat', eyes='wide') if sg > 0.55 else {})
    items += character(M(T(-5.4, 0, TABLE_Z + 0.6), Ry(0.9)), NANX, dict(mouth='grin', eyes='happy', larm=(1.5, 0.2), rarm=(1.5, -0.2), lprop=trifle_prop, walk=0.4 if sg < 0.4 else 0), t)
    c = frame_cam([(-5.4, 0, TABLE_Z + 0.6), (3.3, 0, TABLE_Z - 2.3)], (0.0, 0.18, 1), fov=42, margin=1.12, height=7.0)
    ov = [tag("CHRISTMAS DINNER AT NAN'S")]
    if sg > 0.5: ov.append(st('SPROUT TRIFLE', t, d * 0.5, bg=(60, 150, 60), size=100, y=1420))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1700)

def fleeing(t, k, idx=(0, 1, 2)):
    out = []
    for j, i in enumerate(idx):
        x0, S_ = FAM[i]
        kk = min(1.0, max(0.0, k * 1.3 - j * 0.15))
        x = lerp(x0 + 0.8, 8.0, kk); y = lerp(0.4, 4.8, kk)
        if kk < 0.98:
            out += shadow(x, y, S_, dict(walk=1.0, mouth='grin', larm=(2.6, 0.5), rarm=(1.0, -0.3), lean=0.3), t, s=1.0)
    return out

def s_lovely(t, d, G):
    sg = t / d
    items = dining(t) + family(t, mood=lambda i: dict(mouth='grin', eyes='happy', rarm=(1.2, -0.2), rprop=spoon_prop))
    items += character(M(T(-5.4, 0, TABLE_Z + 0.6), Ry(0.9)), NANX, dict(mouth='grin', eyes='happy'), t)
    if sg > 0.35: items += fleeing(t, (sg - 0.35) / 0.65)
    c = fam_cam(0.0)
    ov = [tag("'MMM, LOVELY'")]
    if sg > 0.55: ov.append(st('SHADOWS: CLIMBING OUT THE WINDOW', t, d * 0.55, size=52, y=1420))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1700)

def s_dog(t, d, G):
    sg = t / d
    items = dining(t) + family(t, mood=lambda i: dict(mouth='grin', eyes='happy'))
    items += dog(M(T(-0.2, 0, TABLE_Z + 2.6), Ry(-0.3)), t)
    items += shadow(-1.6, 0.4, DAD, dict(larm=(1.2, 0.2), lean=0.5, mouth='grin'), t)
    items += [box(M(T(0.6, 1.0, WALL_Z), S(2.2, 1.2, 0.03)), SHC)]
    if sg > 0.45:
        items += shadow(3.4, 0.2, GRANDAD, dict(SIT, jump=-1.4, mouth='shock', eyes='wide', larm=(2.6, 0.6), rarm=(2.6, -0.6)), t, s=1.0)
    c = fam_cam(0.0)
    lab = "DAD'S SHADOW: FEEDS THE DOG" if sg < 0.45 else "GRANDAD'S SHADOW: UNDER THE TABLE"
    ov = [tag(lab, size=44)]
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1700)

def wall_mess(t):
    out = fleeing(t, 0.6, idx=(0, 1, 2))
    return out

def s_nan_turn(t, d, G):
    sg = t / d
    items = dining(t) + family(t, mood=lambda i: dict(mouth='shock', eyes='wide'))
    yaw = lerp(0.9, math.pi + 0.3, ease(sg / 0.5))
    items += character(M(T(-5.4, 0, TABLE_Z + 0.6), Ry(yaw)), NANX, dict(mouth='sad' if sg > 0.5 else 'grin', eyes='wide' if sg > 0.5 else 'happy'), t)
    items += wall_mess(t)
    c = frame_cam([(-5.4, 0, TABLE_Z + 0.6), (3.3, 0, TABLE_Z - 2.3)], (-0.2, 0.18, 1), fov=42, margin=1.12, height=8.0)
    ov = []
    if sg > 0.55: ov.append(st('SHE SEES THE WALL', t, d * 0.55, bg=(30, 30, 40), size=84, y=1420))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1700)

def bin_sh(x, y):
    return [box(M(T(x, y + 1.0, WALL_Z), S(1.6, 2.0, 0.03)), SHC), box(M(T(x, y + 2.1, WALL_Z), S(1.9, 0.25, 0.03)), SHC)]

def s_nan_bin(t, d, G):
    sg = t / d
    items = dining(t)
    items += character(M(T(-2.0, 0, -4.0), Ry(0.25)), NANX, dict(mouth='sad', eyes='tired', larm=(1.5, 0.2), lprop=trifle_prop), t)
    tip = ease(min(1, max(0, (sg - 0.3) / 0.4)))
    items += shadow(2.2, 0.3, NANX, dict(mouth='flat', larm=(1.8 - 0.8 * tip, 0.2 + 0.6 * tip), lean=0.4 * tip), t, s=1.15)
    items += bin_sh(5.0, 0.2)
    c = frame_cam([(-2.0, 0, -4.0), (5.0, 0, WALL_Z)], (0.0, 0.15, 1), fov=40, margin=1.25, height=7.0)
    ov = [tag("NAN'S OWN SHADOW")]
    if sg > 0.55: ov.append(st('TRIFLE: IN THE BIN', t, d * 0.55, size=80, y=1420))
    return dict(items=items, cam=c, env=room_env(t, 0.7), ov=ov, cap_y=1700)

def s_seconds(t, d, G):
    sg = t / d
    yaws = [-0.6, -0.5, -0.4, 0.0]
    items = dining(t) + family(t, mood=lambda i: dict(mouth='shock', eyes='wide') if i < 3 else dict(mouth='grin', eyes='happy', rarm=(1.3 + 0.4 * math.sin(t * 8), -0.2), rprop=spoon_prop), yaws=yaws)
    eat = math.sin(t * 8)
    items += shadow(5.6, 0.4, LEAH, dict(mouth='grin', rarm=(1.3 + 0.4 * eat, -0.2), larm=(1.5, 0.2), rprop=lambda h: [box(M(h, T(0, 0.2, 0.5), S(0.15, 1.0, 0.03)), SHC)], lprop=lambda h: [box(M(h, T(0, -0.3, 0.9), S(1.6, 0.9, 0.03)), SHC)]), t, s=1.3)
    c = dict(eye=(2.0, 7.6, 6.0), target=(2.6, 4.6, -6.0), fov=50)
    ov = [tag('EVERYONE LOOKS AT ME')]
    if sg > 0.5: ov.append(st('MY SHADOW: HAVING SECONDS', t, d * 0.5, bg=(60, 150, 60), size=60, y=1420))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1700)

def s_truth(t, d, G):
    sg = t / d
    items = dining(t) + dining_table(0, TABLE_Z, w=5, d=3.2) + chair(0, TABLE_Z - 2.6, 0.0) + cushion(0, TABLE_Z - 2.6)
    items += trifle(M(T(-0.5, 3.2, TABLE_Z + 1.0)), 0.6, eaten=sg)
    items += character(M(T(0, 0, TABLE_Z - 2.3), Ry(0.0)), LEAH, dict(SIT, jump=0.35, mouth='grin', eyes='happy', rarm=(1.3 + 0.4 * math.sin(t * 8), -0.2), rprop=spoon_prop), t)
    items += shadow(2.4, 0.6, LEAH, dict(SIT, mouth='grin', rarm=(1.3 + 0.4 * math.sin(t * 8), -0.2)), t, s=1.2)
    c = dict(eye=(0.6, 7.0, 4.5), target=(0.9, 4.4, -6.0), fov=48)
    ov = [tag('IT NEVER COPIED ME')]
    if sg > 0.55: ov.append(st('I JUST LOVE SPROUT TRIFLE', t, d * 0.55, bg=(60, 150, 60), size=64, y=1420))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1700)

def s_end(t, d, G):
    sg = t / d
    items = dining(t) + couch(0, -8.5)
    items += character(M(T(-1.2, 0, -8.0), Ry(0.15)), NANX, dict(SIT, jump=-0.7, mouth='grin', eyes='happy', larm=(1.3, 0.2), lprop=spoon_prop), t)
    items += character(M(T(1.2, 0, -8.0), Ry(-0.15)), LEAH, dict(SIT, jump=-0.55, mouth='grin', eyes='happy', rarm=(1.3, -0.2), rprop=spoon_prop), t)
    items += shadow(-3.6, 0.8, NANX, dict(mouth='grin', rarm=(1.9, 1.0), larm=(0.8, 0.3)), t, s=0.95)
    items += shadow(-2.0, 0.8, LEAH, dict(mouth='grin', larm=(1.9, 1.0), rarm=(0.8, -0.3)), t, s=0.95)
    c = frame_cam([(-3.8, 0, WALL_Z), (1.2, 0, -8.0)], (0.0, 0.12, 1), fov=40, margin=1.2, height=6.5)
    ov = [tag('EVERY SUNDAY')]
    if sg > 0.55: ov.append(tag("WHAT'S YOUR SHADOW DOING?", 1460, dark=True, size=50))
    return dict(items=items, cam=c, env=room_env(t), ov=ov, cap_y=1700)

SHOTS = [
    dict(say="[drama] In this town, [flat] your shadow does whatever you actually want to do.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.55, 'thud', 0.5)]),
    dict(say="[n] At the dentist, [flat] everyone's shadow is already out the door. [n] Including the dentist's.", fn=s_dentist, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'door', 0.5)]),
    dict(say="[n] Dad says he loves Mum's cooking. [flat] His shadow is ordering a pizza.", fn=s_dad, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'notif', 0.5)]),
    dict(say="[n] Mr Hale's shadow [flat] has been asleep in every lesson since two thousand and nine.", fn=s_hale, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.4)]),
    dict(say="[n] Me? I'm Leah. [flat] My shadow just copies me. Exactly. [n] The doctor says he's never seen it before.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.3, 'pop', 0.5), (d * 0.7, 'ding', 0.4)]),
    dict(say="[drama] But one day, [n] it's Christmas dinner at Nan's. [flat] And Nan has made her famous sprout trifle.", fn=s_trifle, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.5, 'boom', 0.5)]),
    dict(say="[n] Everyone says, mmm, lovely. [drama] And every shadow on the wall [flat] is climbing out of the window.", fn=s_lovely, music=1.1,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.4, 'whoosh', 0.5), (d * 0.55, 'thud', 0.5)]),
    dict(say="[n] Dad's shadow feeds his to the dog. [flat] Grandad's shadow is hiding under the table.", fn=s_dog, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'pop', 0.5)]),
    dict(say="[sad] Then Nan turns round. [n] And she sees the wall.", fn=s_nan_turn, music=0.3, pad=0.4,
         sfx=lambda d, v: [(0.05, 'scratch', 0.5), (d * 0.55, 'sad_trombone', 0.4)]),
    dict(say="[n] Even Nan's own shadow [sad] is putting the trifle in the bin.", fn=s_nan_bin, music=0.3,
         sfx=lambda d, v: [(d * 0.55, 'thud', 0.5)]),
    dict(say="[n] Everyone looks at me. [q] And my shadow? [up] It's having seconds.", fn=s_seconds, music=0.9,
         sfx=lambda d, v: [(0.05, 'riser', 0.4), (d * 0.5, 'ding', 0.6)]),
    dict(say="[n] Turns out it never copied me. [flat] I just always do what I want. [n] And I really, really love sprout trifle.", fn=s_truth, music=1.0,
         sfx=lambda d, v: [(0.05, 'pop', 0.4), (d * 0.55, 'cheer', 0.5)]),
    dict(say="[n] Now Nan's shadow and mine [up] have trifle every Sunday. [flat] Everyone else's shadow is at the pizza place. [q] What's your shadow doing right now? Tell me.", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'ding', 0.4), (d * 0.55, 'pop', 0.5)]),
]
