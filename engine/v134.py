"""Short 134 — 'Why would I deceive you?' trend (suspiciously innocent excuse, deadpan), family Christmas edition. Little brother: 'I did not open my presents early' (wrapping paper on his head, robot behind his back). Nan: 'I've only had one mince pie' (a tower of foil cases). The dog: 'I did not touch the turkey' (turkey leg in his mouth). YOU CHOOSE Dad, who says he knows how to carve a turkey: A believe him (the turkey goes out the window, so does the knife) / B check his search history ('how to carve a turkey', searched four minutes ago). Mum asks who opened the presents; everybody looks at my little brother; 'he says,' loops into 'I did not open my presents early. Why would I deceive you?' ~30s loop."""
import math, random
from PIL import Image, ImageDraw
from common import *
from lib2 import *
import ui, choices as C
from v3 import MUM, DAD, NAN
from v19 import pop
from v64 import tag, st, bub
from v88 import kitchen, kenv
from v90 import cosy
from v94 import lounge_
from v108 import tbl
from v123 import dg
from lib4 import turkey

OUTFILE = 'Short 134 - Why Would I Deceive You.mp4'
HOOK = None
MUSIC = 'trap'; BPM = 120; MUSIC_GAIN = 0.12
EXPRESSIVE = True; VOICE = 'classic'; SEED = 1340; HANDHELD = True; GRADE = True
CAP_FIX = {'four minutes': '4 minutes', 'Twenty three': '23'}
HIGHLIGHT = ['deceive', 'presents', 'early', 'mince', 'pie', 'turkey', 'carve', 'window', 'search', 'history', 'minutes', 'brother', 'knife']

BRO = dict(skin=SKIN, shirt=hexc('3aa65a'), sleeve=hexc('3aa65a'), stripe=WHITE, pants=hexc('2b3a5a'), hair=(hexc('d9a441'), 'spiky'), scale=.72, seed=1341)
NAN0 = dict(NAN, sleeve=NAN['shirt']); DAD0 = dict(DAD, sleeve=DAD['shirt']); MUM0 = dict(MUM, sleeve=MUM['shirt'])
L = 'look'; Z = 3.4
def fc(w, dz, sg, a=40, b=37, h=8, up=.08, m=1.05): return frame_cam([(-w, 0, dz), (w, 0, dz)], (0, up, 1), fov=lerp(a, b, ease(sg)), margin=m, height=h)
def paper_head(hd): return [box(M(hd, T(.2, 1.35, .1), Rz(-.3), S(1.3, .5, 1.2)), hexc('d42a2a'), .1, .05), box(M(hd, T(-.3, 1.45, -.1), Rz(.4), S(.9, .4, .9)), hexc('ffd23a'), .3, .05), box(M(hd, T(.05, 1.6, .2), S(.12, .5, 1.25)), hexc('2f7de0'), .2, 0)]
BROP = dict(BRO, head_extra=paper_head)
def robot(h): return [box(M(h, T(0, -.6, -.2), S(.9, 1.1, .7)), hexc('9aa4b4'), .4, .1), box(M(h, T(0, .2, -.2), S(.7, .6, .6)), hexc('9aa4b4'), .4, .1), ball(M(h, T(0, .6, -.2), S(.16)), hexc('ff3030'), .9)]
def knife(h): return [box(M(h, T(0, -.3, .25), Rx(.4), S(.14, .5, .14)), hexc('3a2a20'), .05, .03), box(M(h, T(0, .25, .5), Rx(.4), S(.06, 1.0, .28)), hexc('d8dde6'), .6, .02)]
def cases(x, z, n):
    return [cyl(M(T(x, 2.45 + i * .16, z), S(.75, .14, .75)), hexc('c8ccd4'), .7) for i in range(n)]
def search_card(q, sub):
    W, H = 900, 330; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 26, fill=(255, 255, 255, 255), outline=(40, 40, 40, 255), width=5)
    d.text((36, 22), 'SEARCH HISTORY', font=ui.font(44, 1), fill=(120, 120, 130))
    d.rounded_rectangle((30, 90, W - 30, 200), 50, fill=(240, 242, 246, 255), outline=(180, 184, 192, 255), width=3)
    d.ellipse((58, 118, 104, 164), outline=(90, 90, 100), width=6); d.line((98, 158, 116, 178), fill=(90, 90, 100), width=7)
    d.text((136, 112), q, font=ui.font(50, 1), fill=(25, 25, 35))
    d.text((40, 236), sub, font=ui.font(46, 1), fill=(220, 50, 50))
    return ui.drop_shadow(im, blur=10, alpha=90)
CARD = search_card('how to carve a turkey', 'Searched 4 minutes ago')
def deceive(t, t0): return st('WHY WOULD I DECEIVE YOU?', t, t0, size=72, y=330, rot=-3)

def s_bro(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t) + character(M(T(0, 0, 1.6)), BROP, dict(mouth='smile' if not b else 'flat', eyes='open' if not b else L, larm=(.1, .05), rarm=(-.5, .1), rprop=robot, hyaw=.0), t)
    for i in range(3): items.append(box(M(T(-2.2 + i * 1.9, .25, 2.6 + (i % 2) * .6), Ry(.4 * i), S(1.4, .08, 1.0)), hexc(('d42a2a', 'ffd23a', '2f7de0')[i]), .2, 0))
    return dict(items=items, cam=fc(1.7, 1.6, sg, 40, 35, 4.6, .1), env=cosy(t), ov=[tag('LITTLE BROTHER', 300, size=80)] if not b else [deceive(t, d * .5)], cap_y=1600)
def s_nan(t, d, G):
    sg = t / d; b = sg > .5
    items = kitchen(t) + tbl(Z) + character(M(T(0, .8, Z - 2.3)), NAN0, dict(mouth='smile' if not b else 'flat', eyes='happy' if not b else L, larm=(.1, .05), rarm=(1.2, .3)), t) + cases(2.0, Z, 23)
    return dict(items=items, cam=fc(2.6, Z - 1, sg, 40, 37, 7.6, .14), env=kenv(), ov=[tag('NAN', 300, size=90)] if not b else [deceive(t, d * .5), (ui.label_tag('MINCE PIES: 23', bg=(20, 20, 30), fg=(255, 210, 60), size=64), 540, 500)], cap_y=1600)
def leg(m): m = M(m, T(0, -.25, 0), S(.7)); return [cyl(M(m, T(0, 0, .3), Rz(math.pi / 2), S(.35, 1.6, .35)), hexc('c98a4a'), .1), ball(M(m, T(.9, 0, .3), S(.55)), hexc('d89a5a'), .1), ball(M(m, T(-.95, 0, .3), S(.3)), WHITE, .2)]
def s_dog(t, d, G):
    sg = t / d; b = sg > .5
    o, _ = dg(M(T(0, 0, 1.2)), t, c=hexc('3a2a20'), dk=hexc('1a1410'), mz=hexc('8a6a4a'), sit=True, s=1.6, hy=.0 if not b else .35, mouth=leg, eyes='open')
    items = kitchen(t) + o + turkey(M(T(-3.0, 0, -.6), S(1.3)), eaten=.4)
    return dict(items=items, cam=fc(2.2, 1.0, sg, 40, 36, 5.4, .1), env=kenv(), ov=[tag('THE DOG', 300, size=90)] if not b else [deceive(t, d * .5)], cap_y=1600)
def dad_table(t, mouth='grin', eyes='happy', tk=True, rp=knife, ra=(1.4, .3)):
    items = kitchen(t) + tbl(Z) + character(M(T(0, .8, Z - 2.3)), DAD0, dict(mouth=mouth, eyes=eyes, larm=(.1, .05), rarm=ra, rprop=rp), t)
    if tk: items += turkey(M(T(1.6, 2.35, Z - .2), S(.9)))
    return items
def s_choice(t, d, G):
    items = dad_table(t)
    return dict(items=items, cam=frame_cam([(-3.2, 0, Z - 1), (3.2, 0, Z - 1)], (0, .12, 1), fov=42, margin=1.2, height=7.4, lift=-2.6), env=kenv(), ov=[C.choice_ov(t, d, 'Dad says he can carve it.', 'Believe him', 'Check his search history', t_count=(d - 1.9) / d, step=.45, y=1420)], cap_y=300)
def s_A(t, d, G):
    sg = t / d; b = sg > .45; bn = [C.banner_ov(t, 'A', 'Believe him', y=140)]
    if not b:
        items = dad_table(t, ra=(2.4 + .5 * math.sin(t * 14), .3))
        return dict(items=items, cam=fc(2.6, Z - 1, sg, 40, 37, 7.6, .14), env=kenv(), ov=bn, cap_y=1600)
    k = ease((sg - .45) / .4)
    items = dad_table(t, mouth='shock', eyes='wide', tk=False, rp=None, ra=(2.6, .6)) + turkey(M(T(lerp(1.6, 12, k), 2.35 + 9 * k - 4 * k * k, Z - .2), Rz(-6 * k), S(.9)))
    items += knife(M(T(lerp(.5, -11, k), 6 + 6 * k, Z - .5), Rz(9 * k)))
    return dict(items=items, cam=fc(2.6, Z - 1, sg, 41, 41, 7.6, .14), env=kenv(), ov=bn + ([st('GONE', t, d * .8, size=140, y=480)] if sg > .8 else []), cap_y=1600, shake=.06 if sg < .6 else 0)
def s_B(t, d, G):
    sg = t / d; b = sg > .4; bn = [C.banner_ov(t, 'B', 'Check his search history', y=140)]
    items = dad_table(t, mouth='grin' if not b else 'flat', eyes='happy' if not b else L)
    return dict(items=items, cam=fc(2.6, Z - 1, sg, 40, 37, 7.6, .14), env=kenv(), ov=bn + ([(CARD, 540, 470, 1.0, pop(t, d * .4) * .95)] if b else []), cap_y=1600)
def s_loop(t, d, G):
    sg = t / d; b = sg > .5
    items = lounge_(t) + character(M(T(-2.4, 0, .6), Ry(.4)), MUM0, dict(mouth='open' if not b else 'flat', talk=1 if not b else 0, eyes=L, larm=(.1, .05), rarm=(.1, .05), hyaw=.4), t)
    items += character(M(T(2.6, 0, .2), Ry(-.4)), DAD0, dict(mouth='flat', eyes=L, larm=(.1, .05), rarm=(.1, .05), hyaw=-.5 if b else 0), t)
    items += character(M(T(.3, 0, 2.2)), BROP, dict(mouth='smile', eyes='open', larm=(.1, .05), rarm=(-.5, .1), rprop=robot), t)
    return dict(items=items, cam=fc(3.2, 1.2, sg, 41, 38, 6.4, .1), env=cosy(t), ov=[tag('WHO OPENED THE PRESENTS?', 300, dark=True, size=58)], cap_y=1600)

P = lambda *a: lambda d, v: [(d * x, n, g) for x, n, g in a]
SHOTS = [
    dict(say="[n] I did not open my presents early. [flat] Why would I deceive you?", fn=s_bro, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'boom', .6))),
    dict(say="[n] Nan. I've only had one mince pie. [flat] Why would I deceive you?", fn=s_nan, music=1.0, pad=.3, sfx=P((.02, 'pop', .5), (.5, 'boom', .6))),
    dict(say="[n] The dog. I did not touch the turkey. [flat] Why would I deceive you?", fn=s_dog, music=1.0, pad=.35, sfx=P((.02, 'pop', .5), (.5, 'boom', .6))),
    dict(say="[drama] Dad says he knows how to carve a turkey. [n] You choose. A, believe him. B, check his search history. [fast] Three, two, one.", fn=s_choice, music=.5, pad=.35, sfx=lambda d, v: [(.05, 'riser', .5)] + [(d - 1.8 + i * .45, 'snap', .5) for i in range(3)]),
    dict(say="[n] If you picked A, he carves it. [flat] The turkey goes out the window. So does the knife.", fn=s_A, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.45, 'whoosh', .8), (.8, 'sad_trombone', .4))),
    dict(say="[n] If you picked B, his search history says, how to carve a turkey. [flat] Searched four minutes ago.", fn=s_B, music=1.0, pad=.4, sfx=P((.02, 'whoosh', .4), (.4, 'notif', .7))),
    dict(say="[n] Then Mum asks who opened the presents. Everybody looks at my little brother. [flat] He says,", fn=s_loop, music=1.0, pad=.0, sfx=P((.02, 'riser', .3),)),
]
