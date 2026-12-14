"""Short 55 — 'In this town, when you sneeze, you swap bodies with whoever's closest.' Olly has never sneezed. Christmas Eve at the grotto, Santa's beard goes up his nose: he's Santa, Santa's him. Two billion houses, forty chimneys, a goose across Leeds, nine hundred mince pies. The last house is his: Santa's by the tree in his pyjamas, crying over his first ever present (socks). He's asked to stay till New Year. ~65s story."""
import math, random
from common import *
from lib2 import *
from lib4 import SANTA, grotto, goose
import ui
from v3 import lounge, lounge_env, bedroom, dog, MUM
from v19 import pop, SITC
from v21 import GRANDAD

OUTFILE = 'Short 55 - Sneeze and You Swap Bodies.mp4'
HOOK = None
MUSIC = 'xmas'; BPM = 120; MUSIC_GAIN = 0.13
EXPRESSIVE = True; VOICE = 'northern'; SEED = 550; HANDHELD = True; GRADE = True
CAPTION_WORDS = 1
CAP_FIX = {'twenty nineteen': '2019', 'Two billion': '2,000,000,000', 'forty': '40', 'nine hundred': '900'}
HIGHLIGHT = ['sneeze,', 'sneezed', 'swap', 'bodies', 'olly.', 'santa.', 'santa', 'achoo!', 'himself.', 'crossword', 'billion', 'goose',
             'socks.', 'nose.', 'nothing.', 'never', 'bless']

OLLY = dict(skin=SKIN, shirt=hexc('2f7de0'), sleeve=hexc('2f7de0'), pants=hexc('2b2f3a'), hair=(hexc('c86a2a'), 'spiky'), scale=0.8, seed=551)
OLLY_PJ = dict(OLLY, shirt=hexc('3aa0c8'), sleeve=hexc('3aa0c8'), pants=hexc('3aa0c8'), stripe=WHITE, shoes=hexc('3aa0c8'))
POSTIE = dict(skin=SKIN2, shirt=hexc('c8283a'), sleeve=hexc('c8283a'), pants=hexc('2b2f3a'), hair=(hexc('111111'), 'flat'), hat=('cap', hexc('c8283a')), seed=552)
GROOM = dict(skin=SKIN3, shirt=hexc('f0f0f0'), sleeve=hexc('2b2b33'), jacket=hexc('2b2b33'), tie=hexc('c8283a'), pants=hexc('2b2b33'), hair=(hexc('111111'), 'flat'), seed=553)
BRIDE = dict(skin=SKIN, shirt=WHITE, sleeve=WHITE, pants=WHITE, shoes=WHITE, hair=(hexc('5c3317'), 'long'), seed=554)
ELF = dict(skin=SKIN, shirt=hexc('2e8b3a'), sleeve=hexc('2e8b3a'), pants=hexc('c8283a'), shoes=hexc('2e8b3a'), stripe=hexc('f2c94c'), hat=('santa', hexc('2e8b3a')), scale=0.6)
SHIRTS = ['c8283a', '1e4fa0', 'e0a030', '3a8f4a', '7a4fd0', 'd06a9a', '3a8fb0', '8a6a4a']

def folk(i):
    rng = random.Random(900 + i)
    return dict(skin=[SKIN, SKIN2, SKIN3][i % 3], shirt=hexc(SHIRTS[i % 8]), sleeve=hexc(SHIRTS[i % 8]), pants=hexc('3a3f4a'),
                hair=(hexc(rng.choice(['111111', '5c3317', 'd9a441', 'cccccc'])), rng.choice(['flat', 'curly', 'long', 'bun', 'spiky'])), seed=910 + i)

def tag(txt, y=330, size=56, dark=False):
    if dark: return (ui.label_tag(txt, bg=(20, 20, 30), fg=(255, 210, 60), size=size), 540, y)
    return (ui.label_tag(txt, bg=(250, 250, 252), fg=(20, 20, 20), size=size), 540, y)

def st(txt, t, t0, bg=(230, 40, 40), size=90, y=1380, rot=-4):
    return (ui.stamp(txt, bg=bg, size=size, rot=rot), 540, y, 1.0, pop(t, t0))

# ---------- props ----------
def stick_hand(h):
    return [box(M(h, T(0, 0, 0.3), S(2.4, 0.18, 0.18)), hexc('7a4e2c'))]

def pad_hand(h):
    return [box(M(h, T(0, 0.3, 0.5), Rx(-0.5), S(1.0, 1.3, 0.08)), (0.97, 0.97, 0.92)),
            box(M(h, T(0, 0.3, 0.55), Rx(-0.5), S(0.8, 0.06, 0.02)), (0.2, 0.2, 0.2)),
            box(M(h, T(0, 0.55, 0.42), Rx(-0.5), S(0.8, 0.06, 0.02)), (0.2, 0.2, 0.2))]

def scroll_hand(h):
    out = [cyl(M(h, T(0, 0.2, 0.4), Rz(math.pi / 2), S(0.35, 1.6, 0.35)), (0.96, 0.93, 0.82))]
    out.append(box(M(h, T(0, -2.0, 0.6), S(1.4, 4.4, 0.05)), (0.96, 0.93, 0.82)))
    for i in range(7):
        out.append(box(M(h, T(0, -0.4 - i * 0.55, 0.64), S(1.0, 0.07, 0.02)), (0.2, 0.2, 0.25)))
    return out

def sock(m, col):
    return [box(M(m, T(0, 0.6, 0), S(0.5, 1.2, 0.3)), col), box(M(m, T(0.25, 0.1, 0), S(0.9, 0.4, 0.3)), col),
            box(M(m, T(0, 1.05, 0.0), S(0.52, 0.18, 0.32)), WHITE)]

def socks_hand(h):
    return sock(M(h, T(-0.2, 0.0, 0.5)), hexc('c8283a')) + sock(M(h, T(0.4, 0.0, 0.5)), hexc('2e8b3a'))

def mince_pie(m):
    return [cyl(M(m, T(0, 0.15, 0), S(0.7, 0.3, 0.7)), hexc('d9a050')), ball(M(m, T(0, 0.32, 0), S(0.5, 0.12, 0.5)), hexc('f5f0e0'))]

def chimney(x, y, z):
    return [box(M(T(x, y + 1.5, z), S(3.0, 3.0, 3.0)), hexc('8c4a3a'), 0, 0.1), box(M(T(x, y + 3.1, z), S(3.4, 0.4, 3.4)), hexc('6a3a2a')),
            box(M(T(x, y + 3.35, z), S(3.3, 0.15, 3.3)), (0.95, 0.96, 1.0))]

def sneeze_puff(t, x, y, z, k):
    if k <= 0 or k > 1: return []
    out = []
    for i in range(14):
        a = i * 2.4
        r = 0.4 + 3.0 * k * (0.6 + 0.4 * math.sin(i))
        out.append(ball(M(T(x + r * math.cos(a), y + 0.6 * math.sin(a * 1.3) * k, z + 0.6 + r * 0.4 * math.sin(a)), S(0.35 + 0.3 * (1 - k))), (0.9, 0.95, 1.0), 0.5))
    return out

# ---------- sets ----------
def street(t, night=False, n=25):
    items = snowy_street(t, night=night, with_party=False)
    items += tree_pine(-9, -4, 1.5, lights=True, t=t, star=True, snow=True)
    if n: items += snow(t, (0, 0, 0), n, 30, 4, 18)
    return items

def street_env(night=False, lights=()):
    if night:
        e = env(NIGHT, shadow_center=(0, 2, 0), shadow_size=34); e['lights'] = (list(lights) + street_lights())[:12]; return e
    return env(WINTER_DAY, shadow_center=(0, 2, 0), shadow_size=34, lights=list(lights))

def mall_env():
    return env(INDOOR, sun_col=(0.7, 0.68, 0.64), amb_sky=(0.6, 0.58, 0.56), lights=[((0, 7, 6), (1.0, 0.85, 0.6), 18)], shadow_center=(0, 2, 0), shadow_size=18)

# ---------- shots ----------
def s_hook(t, d, G):
    sg = t / d
    ks = 0.3
    swapped = sg > ks
    items = street(t)
    shock = dict(mouth='shock', eyes='wide', hpitch=0.5, larm=(1.0, 0.6), rarm=(1.0, -0.6))
    items += character(M(T(-1.8, 0, 1.0), Ry(0.5)), folk(2), shock if swapped else dict(mouth='open' if sg > ks - 0.12 else 'smile', eyes='closed' if sg > ks - 0.12 else 'open', lean=-0.25 if sg > ks - 0.1 else 0), t)
    items += character(M(T(1.8, 0, 1.0), Ry(-0.5)), POSTIE, shock if swapped else dict(mouth='smile', eyes='open'), t)
    items += sneeze_puff(t, -1.4, 4.6, 1.4, (sg - ks + 0.03) * 6)
    c = frame_cam([(-1.8, 0, 1.0), (1.8, 0, 1.0)], (0.0, 0.15, 1), fov=lerp(42, 36, ease(sg)), margin=1.45, height=6.5)
    ov = []
    if swapped: ov += [st('SNEEZE = SWAP BODIES', t, d * ks, bg=(230, 160, 30), size=74), tag('HE IS HIM NOW', 330, dark=True), tag('AND HE IS HIM', 430)]
    return dict(items=items, cam=c, env=street_env(), ov=ov, flash=0.7 * max(0, 1 - abs(sg - ks) / 0.04), shake=0.02 if abs(sg - ks) < 0.06 else 0, cap_y=1600)

def s_dog(t, d, G):
    sg = t / d
    items = lounge(t) + couch(0, -3.5)
    items += dog(M(T(-1.6, 1.0, -3.2), Ry(0.2)), t, wag=0.3)
    items += pad_hand(M(T(-1.6, 2.2, -1.5), S(1.2)))
    items += character(M(T(3.6, 0, -0.6), Ry(-0.6)), GRANDAD, dict(mouth='grin', eyes='happy', lean=0.55, jump=-0.5, larm=(1.4, 0.1), rarm=(1.4, -0.1), rprop=stick_hand), t)
    c = frame_cam([(-1.6, 0, -3.2), (3.6, 0, -0.6)], (0.1, 0.2, 1), fov=42, margin=1.35, height=6.5)
    ov = [tag('GRANDAD SNEEZED NEXT TO THE DOG', 330, size=46), tag('2019', 430, dark=True)]
    if sg > 0.45: ov.append(st('THE DOG DOES THE CROSSWORD', t, d * 0.45, bg=(30, 120, 200), size=60))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_wedding(t, d, G):
    sg = t / d
    swapped = sg > 0.3
    items = ground(hexc('6aa84f'))
    items += [box(M(T(0, 4, -4), S(6, 0.6, 0.6)), WHITE), box(M(T(-3, 2, -4), S(0.5, 4, 0.5)), WHITE), box(M(T(3, 2, -4), S(0.5, 4, 0.5)), WHITE)]
    for i in range(8):
        items.append(ball(M(T(-3 + i * 0.85, 4.4 + 0.2 * math.sin(i), -3.8), S(0.45)), [hexc('f2a0c0'), WHITE][i % 2]))
    pg = dict(mouth='shock', eyes='wide', hpitch=0.4, larm=(0.9, 0.6), rarm=(0.9, -0.6)) if swapped else dict(mouth='grin', eyes='happy')
    items += character(M(T(-2.0, 0, -1.6), Ry(0.7)), GROOM, pg, t)
    items += character(M(T(2.0, 0, -1.6), Ry(-0.7)), BRIDE, pg if swapped else dict(mouth='smile', eyes='happy'), t)
    items += sneeze_puff(t, -1.0, 4.6, -1.2, (sg - 0.27) * 6)
    c = frame_cam([(-2.0, 0, -1.6), (2.0, 0, -1.6)], (0.0, 0.15, 1), fov=40, margin=1.4, height=6.5)
    ov = [tag('MR AHMED SNEEZED AT HIS WEDDING', 330, size=46)]
    if sg > 0.5: ov.append(st('HE MARRIED HIMSELF', t, d * 0.5, size=80))
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 2, -2), shadow_size=20), ov=ov, flash=0.6 * max(0, 1 - abs(sg - 0.3) / 0.04), cap_y=1600)

def s_hayfever(t, d, G):
    sg = t / d
    items = ground(hexc('6aa84f'))
    rng = random.Random(4)
    for i in range(60):
        items.append(ball(M(T(rng.uniform(-18, 18), 0.3, rng.uniform(-14, 4)), S(0.35)), [hexc('f2c94c'), hexc('e85d8a'), WHITE][i % 3]))
    for x in (-12, 12): items += tree_pine(x, -10, 1.2, star=False)
    for i, (x, z) in enumerate(((-4, -2), (-1.3, -3), (1.3, -2), (4, -3), (-2.6, 0.5), (2.6, 0.5))):
        flip = int(t * 3 + i) % 2
        items += character(M(T(x, 0, z), Ry(0.4 * math.sin(i + t))), folk(i + 10), dict(mouth='shock' if flip else 'open', eyes='wide' if flip else 'closed', lean=-0.2 * (1 - flip)), t)
        items += sneeze_puff(t, x + 0.3, 4.6, z, ((t * 3 + i) % 1.0))
    c = dict(eye=(0, 8.5, 17.0), target=(0, 3.2, -1.5), fov=46)
    ov = [tag('HAY FEVER SEASON')]
    if sg > 0.4: ov.append(st('WHO IS ANYONE??', t, d * 0.4, bg=(30, 30, 40), size=96))
    return dict(items=items, cam=c, env=env(DAY, shadow_center=(0, 2, -1), shadow_size=24), ov=ov, cap_y=1600)

def s_me(t, d, G):
    sg = t / d
    items = bedroom(t)
    items += character(M(T(1.0, 0, -1.0), Ry(-0.15)), OLLY, dict(mouth='flat', eyes='open', larm=(0.3, 0.2), rarm=(0.3, -0.2)), t)
    c = frame_cam([(1.0, 0, -1.0)], (0.0, 0.12, 1), fov=lerp(40, 34, ease(sg)), margin=1.8, height=5.4)
    ov = [tag('OLLY, 11')]
    if 0.25 < sg < 0.5: ov.append(st('NEVER SNEEZED', t, d * 0.25, bg=(30, 30, 40), size=100))
    if 0.5 < sg < 0.62: ov.append(st('PEPPER: NOTHING', t, d * 0.5, size=80, rot=4))
    if 0.62 < sg < 0.74: ov.append(st('DUST: NOTHING', t, d * 0.62, size=80))
    if sg > 0.74: ov.append(st("NAN'S PERFUME: NOTHING", t, d * 0.74, size=64, rot=4))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

GX, GZ = 0.0, -2.0
def grotto_scene(t, santa_pose=None, olly_pose=None, elves=False):
    items = [box(M(T(0, -0.5, 0), S(60, 1, 60)), hexc('e8e4dc'))] + grotto(GX, GZ, t)
    sp = dict(SITC, mouth='grin', eyes='happy'); sp.update(santa_pose or {})
    items += character(M(T(GX, 1.0, GZ + 0.2), Ry(0.0)), SANTA, sp, t)
    op = dict(SITC, mouth='smile', eyes='open'); op.update(olly_pose or {})
    items += character(M(T(GX + 1.0, 2.8, GZ + 1.3), Ry(-0.6)), OLLY, op, t)
    for x in (-5, 5):
        items += character(M(T(x, 0, GZ + 2.5), Ry(-0.3 * x / 5)), ELF, dict(mouth='grin', eyes='happy'), t)
    return items

def s_grotto(t, d, G):
    sg = t / d
    beard = sg > 0.55
    items = grotto_scene(t, olly_pose=dict(mouth='flat' if beard else 'smile', eyes='closed' if beard else 'open', hyaw=0.6 if beard else 0.0, lean=0.2 if beard else 0))
    if sg < 0.55:
        c = frame_cam([(-5, 0, GZ + 2.5), (5, 0, GZ + 2.5), (GX, 0, GZ)], (0.0, 0.15, 1), fov=46, margin=1.05, height=8.0)
        ov = [tag('CHRISTMAS EVE'), tag("SANTA'S GROTTO", 430, dark=True)]
    else:
        c = dict(eye=(GX - 3.2, 6.4, GZ + 9.5), target=(GX + 0.4, 5.2, GZ + 0.6), fov=lerp(34, 28, ease((sg - 0.55) / 0.45)))
        ov = [st('BEARD. UP. NOSE.', t, d * 0.55, size=96)]
    return dict(items=items, cam=c, env=mall_env(), ov=ov, cap_y=1600)

def s_achoo(t, d, G):
    sg = t / d
    k0 = 0.12
    swapped = sg > k0
    shock = dict(mouth='shock', eyes='wide', hpitch=0.5, larm=(1.0, 0.6), rarm=(1.0, -0.6))
    items = grotto_scene(t, santa_pose=shock if swapped else None, olly_pose=dict(shock, hpitch=0.4) if swapped else dict(mouth='open', eyes='closed', lean=-0.3))
    items += sneeze_puff(t, GX + 0.8, 5.6, GZ + 1.6, (sg - k0 + 0.04) * 4)
    c = frame_cam([(GX, 0, GZ), (GX + 1.0, 0, GZ + 1.3)], (-0.2, 0.15, 1), fov=40, margin=1.55, height=7.6)
    ov = []
    if swapped: ov.append(st('ACHOO!', t, d * k0, size=130))
    if sg > 0.42: ov.append(tag("I'M SANTA", 330, dark=True))
    if sg > 0.7: ov.append(tag("SANTA'S ME", 430))
    return dict(items=items, cam=c, env=mall_env(), ov=ov, flash=0.9 * max(0, 1 - abs(sg - k0) / 0.05), shake=0.03 if abs(sg - k0) < 0.1 else 0, cap_y=1600)

def s_elves(t, d, G):
    sg = t / d
    items = [box(M(T(0, -0.5, 0), S(60, 1, 60)), hexc('e8e4dc'))] + grotto(GX, GZ - 3, t)
    items += character(M(T(0, 0, 0.5), Ry(0.0)), SANTA, dict(mouth='shock' if sg > 0.3 else 'flat', eyes='wide', larm=(1.2, 0.2), rarm=(1.5, -0.1), rprop=scroll_hand, hpitch=0.25), t)
    for i, (x, z) in enumerate(((-3.0, 1.5), (3.0, 1.5), (-2.0, 3.0), (2.0, 3.0))):
        items += character(M(T(x, 0, z), Ry(math.atan2(-x, 0.5 - z))), ELF, dict(mouth='grin', eyes='happy', jump=abs(math.sin(t * 6 + i)) * 0.3), t)
    c = frame_cam([(-3.0, 0, 1.5), (3.0, 0, 1.5), (0, 0, 0.5)], (0.0, 0.15, 1), fov=42, margin=1.2, height=7.4)
    ov = [tag("SANTA'S LIST")]
    if sg > 0.2: ov.append(st('2,000,000,000 HOUSES', t, d * 0.2, size=76))
    if sg > 0.6: ov.append(tag("I CAN'T EVEN RIDE NO HANDS", 430, dark=True, size=48))
    return dict(items=items, cam=c, env=mall_env(), ov=ov, cap_y=1600)

def s_roofs(t, d, G):
    sg = t / d
    if sg < 0.34:  # stuck in a chimney
        items = street(t, night=True, n=40)
        items += [box(M(T(0, 4, -2), S(12, 8, 8)), hexc('8c5a4a'), 0, 0.1), box(M(T(0, 8.1, -2), S(12.4, 0.3, 8.4)), (0.95, 0.96, 1.0))]
        items += chimney(0, 8.2, -1.0)
        wig = math.sin(t * 9) * 0.3
        items += character(M(T(0, 8.9, -1.0), Ry(0.0)), SANTA, dict(mouth='shock', eyes='wide', larm=(2.6, 0.4 + wig), rarm=(2.6, -0.4 - wig)), t)
        c = dict(eye=(2.0, 15.0, 20.0), target=(0, 11.8, -1.0), fov=40)
        ov = [st('STUCK: 40 CHIMNEYS', t, 0.15, size=84)]
        return dict(items=items, cam=c, env=street_env(True), ov=ov, cap_y=1600)
    if sg < 0.66:  # goose chase
        k = (sg - 0.34) / 0.32
        items = street(t, night=True, n=40)
        sx = lerp(-6, 6, k)
        items += character(M(T(sx, 0, 1.0), Ry(math.pi / 2)), SANTA, dict(mouth='shock', eyes='wide', walk=1.4, phase=t * 16, larm=(2.4, 0.3), rarm=(2.4, -0.3)), t)
        items += goose(M(T(sx - 3.6, 0, 1.0), Ry(math.pi / 2), S(1.6)), t, run=1.0, angry=True)
        c = frame_cam([(sx, 0, 1.0), (sx - 3.6, 0, 1.0)], (0.0, 0.18, 1), fov=42, margin=1.7, height=7.5)
        ov = [tag('LEEDS'), st('GOOSE', t, d * 0.4, bg=(30, 30, 40), size=110)]
        return dict(items=items, cam=c, env=street_env(True, [((sx, 7, 7), (1.0, 0.9, 0.75), 18)]), ov=ov, cap_y=1600)
    items = lounge(t)
    items += character(M(T(0, 0, 0.5), Ry(0.0)), SANTA, dict(SITC, mouth='flat', eyes='tired', larm=(0.8, 0.3), rarm=(0.8, -0.3), jump=-1.3), t)
    rng = random.Random(9)
    for i in range(26):
        items += mince_pie(M(T(rng.uniform(-3.5, 3.5), 0.05 + 0.3 * (i // 9), rng.uniform(1.6, 4.0))))
    c = frame_cam([(0, 0, 0.5)], (0.0, 0.2, 1), fov=40, margin=1.6, height=6.0)
    ov = [st('900 MINCE PIES', t, d * 0.7, size=90)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_sunrise(t, d, G):
    sg = t / d
    items = street(t, night=False, n=0)
    items += [box(M(T(0, 0.4, 1.2), S(8, 0.8, 1.4)), (0.7, 0.7, 0.72))]
    items += character(M(T(0, 0.8, 1.2), Ry(0.0)), SANTA, dict(SITC, mouth='flat', eyes='tired', hpitch=0.2), t)
    c = frame_cam([(0, 0, 1.2)], (0.1, 0.15, 1), fov=lerp(40, 34, ease(sg)), margin=1.7, height=6.4)
    ov = [tag('SUNRISE')]
    if sg > 0.35: ov.append(st('HOUSES DONE: 6', t, d * 0.35, bg=(30, 30, 40), size=96))
    if sg > 0.65: ov.append(tag('1,999,999,994 TO GO', 430, dark=True, size=50))
    return dict(items=items, cam=c, env=street_env(False, [((0, 8, 8), (1.0, 0.7, 0.45), 18)]), ov=ov, cap_y=1600)

def s_home(t, d, G):
    sg = t / d
    items = lounge(t)
    for i in range(3): items += gift(M(T(-6.5 + i * 1.4, 0, -3.5)), hexc(['c8283a', '2e8b3a', '1e4fa0'][i]))
    cry = 0.4 < sg
    items += character(M(T(-4.2, 0, -1.6), Ry(0.6)), OLLY_PJ, dict(SITC, mouth='sad' if cry else 'smile', eyes='closed' if cry else 'happy', rarm=(1.6, -0.2), larm=(1.6, 0.2), rprop=socks_hand if sg > 0.7 else None, jump=-1.3), t)
    if cry:
        for s in (-1, 1):
            items.append(ball(M(T(-4.2 + 0.35 * s + 0.2, 4.4 - ((t * 2 + s) % 1) * 1.2, -1.0), S(0.15)), (0.5, 0.8, 1.0), 0.8))
    items += character(M(T(3.0, 0, 0.5), Ry(-0.7)), SANTA, dict(mouth='open', eyes='wide'), t)
    if sg < 0.4:
        c = frame_cam([(-4.2, 0, -1.6), (3.0, 0, 0.5)], (0.05, 0.2, 1), fov=44, margin=1.15, height=7.2)
        ov = [tag('THE LAST HOUSE'), tag("IT'S MINE", 430, dark=True)]
    else:
        c = dict(eye=(-1.8, 4.2, 6.5), target=(-4.0, 2.4, -1.4), fov=lerp(38, 32, ease((sg - 0.4) / 0.6)))
        ov = [tag('SANTA. IN MY PYJAMAS.', 330, size=52)]
        if sg > 0.7: ov.append(st('FIRST PRESENT IN 400 YEARS', t, d * 0.7, bg=(30, 120, 200), size=58))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s_end(t, d, G):
    sg = t / d
    items = lounge(t)
    items += character(M(T(-1.6, 0, 0.6), Ry(0.4)), MUM, dict(mouth='grin', eyes='happy', larm=(1.4, 0.8), rarm=(1.4, -0.2)), t)
    items += character(M(T(0.3, 0, 1.2), Ry(-0.2)), OLLY_PJ, dict(mouth='grin', eyes='happy', larm=(2.6, 0.4), rarm=(1.6, -0.2), rprop=socks_hand), t)
    c = frame_cam([(-1.6, 0, 0.6), (0.3, 0, 1.2)], (0.1, 0.18, 1), fov=40, margin=1.45, height=7.0)
    ov = [tag("HE'S STAYING TILL NEW YEAR")]
    if sg > 0.3: ov.append(tag("MUM HASN'T NOTICED", 430, dark=True))
    if sg > 0.55:
        c = dict(eye=(0, 7, 17), target=(0, 10.0, -2), fov=50)
        items = street(t, night=True, n=60)
        a = (sg - 0.55) / 0.45
        items += character(M(T(lerp(-5, 5, a), 6.5 + 1.0 * math.sin(a * 3), -2), Ry(0.35)), SANTA, dict(mouth='grin', eyes='happy', larm=(2.6, 0.4), rarm=(2.6, -0.4)), t)
        ov = [st('WHO WOULD YOU SNEEZE ON?', t, d * 0.62, size=66)]
        return dict(items=items, cam=c, env=street_env(True, [((0, 10, 6), (1.0, 0.9, 0.8), 22)]), ov=ov, cap_y=1600)
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

SHOTS = [
    dict(say="[drama] In this town, when you sneeze, you swap bodies with whoever's closest. [flat] It's been like this since the eighties.", fn=s_hook, music=0.8,
         sfx=lambda d, v: [(0.1, 'boom', 0.5), (d * 0.3, 'pop', 0.8), (d * 0.3, 'whoosh', 0.6)]),
    dict(say="[n] Grandad sneezed next to the dog in twenty nineteen. [flat] The dog does his crossword now.", fn=s_dog, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.45, 'ding', 0.5)]),
    dict(say="[n] Mr Ahmed sneezed at his own wedding. [flat] He married himself.", fn=s_wedding, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'pop', 0.6), (d * 0.5, 'scratch', 0.6)]),
    dict(say="[n] Hay fever season? [flat] Nobody knows who anyone is.", fn=s_hayfever, music=0.9,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.3, 'pop', 0.4), (d * 0.5, 'pop', 0.4), (d * 0.7, 'pop', 0.4)]),
    dict(say="[n] Me? I'm Olly. [flat] I've never sneezed. Not once. [n] Pepper. Dust. Nan's perfume. [flat] Nothing.", fn=s_me, music=0.6,
         sfx=lambda d, v: [(d * 0.25, 'thud', 0.5), (d * 0.5, 'buzz', 0.3), (d * 0.62, 'buzz', 0.3), (d * 0.74, 'sad_trombone', 0.4)]),
    dict(say="[drama] But one day, on Christmas Eve, Mum takes me to see Santa. [flat] His beard goes right up my nose.", fn=s_grotto, music=0.5,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'riser', 0.6)]),
    dict(say="[punch] Achoo! [drama] Now I'm Santa. [flat] And Santa's me.", fn=s_achoo, music=1.1,
         sfx=lambda d, v: [(d * 0.1, 'boom', 0.9), (d * 0.12, 'whoosh', 0.7), (d * 0.7, 'ding', 0.5)]),
    dict(say="[n] The elves hand me a list. [up] Two billion houses. Tonight. [flat] I'm eleven. I can't even ride a bike with no hands.", fn=s_elves, music=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.2, 'cash', 0.6), (d * 0.6, 'sad_trombone', 0.3)]),
    dict(say="[n] I get stuck in forty chimneys. [n] A goose chases me across Leeds. [flat] I eat nine hundred mince pies.", fn=s_roofs, music=1.1,
         sfx=lambda d, v: [(0.05, 'thud', 0.6), (d * 0.34, 'whoosh', 0.6), (d * 0.42, 'scratch', 0.6), (d * 0.66, 'whoosh', 0.5), (d * 0.75, 'pop', 0.5)]),
    dict(say="[n] By sunrise, I've done six houses. [flat] Out of two billion.", fn=s_sunrise, music=0.6,
         sfx=lambda d, v: [(d * 0.35, 'sad_trombone', 0.4)]),
    dict(say="[n] The last house is mine. [drama] Santa's by our tree, in my pyjamas. Crying. [sad] He's never opened a present before. [flat] It's socks. He loves them.", fn=s_home, music=0.7,
         sfx=lambda d, v: [(0.05, 'door', 0.5), (d * 0.4, 'riser', 0.4), (d * 0.75, 'ding', 0.6)]),
    dict(say="[n] He's asked if he can stay till New Year. [flat] Mum hasn't noticed. [q] So if Santa looks a bit short this year? [punch] Bless you.", fn=s_end, music=1.0, pad=1.0,
         sfx=lambda d, v: [(0.05, 'whoosh', 0.4), (d * 0.55, 'whoosh', 0.6), (d * 0.9, 'pop', 0.6)]),
]
