"""Short 13 — I Hate Chess: Ethan (rating 400) vs Grandad."""
import math
from common import *
from lib2 import *
from lib4 import *
import ui
from v3 import lounge, lounge_env, MUM, DAD, SIS
from v8 import chair

OUTFILE = 'Short 13 - I Hate Chess.mp4'
HOOK = 'MY RATING IS 400 AND I HATE CHESS'
HOOK_BG = (40, 40, 50)
MUSIC = 'lofi'; BPM = 78; MUSIC_GAIN = 0.16
EXPRESSIVE = True; SEED = 130
CAP_FIX = {'four hundred': '400', 'twenty eight hundred': '2800', 'seventy three': '73'}
HIGHLIGHT = ['checkmate.', 'checkmate,', '400.', 'grandmaster.', 'grandad', 'chess.', 'draw.', 'honest.', 'sweating.', 'winning.', 'same.']

ETHAN = dict(skin=SKIN, shirt=hexc('2e6fb5'), sleeve=hexc('2e6fb5'), pants=hexc('3a3f4a'), hair=(hexc('3a2a1d'), 'spiky'), seed=1)
GRANDAD = dict(skin=SKIN, shirt=hexc('7a6a4a'), sleeve=hexc('7a6a4a'), jacket=hexc('5b4a33'), pants=hexc('4a4a55'), hair=(hexc('d9d9d9'), 'flat'),
               glasses=hexc('5a4a2a'), hat=('cap', hexc('4a4a40')), seed=2)

ASIT = dict(lleg=-1.5, rleg=-1.5, jump=-0.7)
BOARD = M(T(0, 3.25, 0))
EP = (-3.1, 0, 0.0, math.pi / 2)     # Ethan seat
GP = (3.1, 0, 0.0, -math.pi / 2)     # Grandad seat

def table_scene(t, ethan=None, grandad=None, moves=None, scatter=None, crowd=False, board=True):
    items = lounge(t) + [box(M(T(0, 3.0, 0), S(4.6, 0.35, 4.6)), hexc('8a5a3a'), 0, 0.12)] + \
            [box(M(T(sx * 1.9, 1.4, sz * 1.9), S(0.45, 2.8, 0.45)), hexc('6b4430')) for sx in (-1, 1) for sz in (-1, 1)]
    if board:
        items += chessboard(BOARD, 0.5) + chess_setup(BOARD, 0.5, moves, scatter, t)
    x, y, z, yaw = EP
    items += chair(x, z, yaw) + character(M(T(x, 0, z), Ry(yaw)), ETHAN, dict(ASIT, **(ethan or dict(mouth='grin'))), t)
    x, y, z, yaw = GP
    items += chair(x, z, yaw) + character(M(T(x, 0, z), Ry(yaw)), GRANDAD, dict(ASIT, **(grandad or dict(mouth='flat'))), t)
    if crowd:
        for st, (x, z, yaw) in ((MUM, (-1.5, -5.0, 0.0)), (DAD, (1.5, -5.0, 0.0)), (SIS, (0.0, 5.0, math.pi))):
            items += character(M(T(x, 0, z), Ry(yaw)), st, dict(mouth='shock', eyes='wide', larm=(1.0, 0.3), rarm=(1.0, 0.3)), t)
    return items

def side_cam(t, d, h=8.5, z=14, fov=52):
    return cam_lerp(((0, h, z), (0, 3.6, 0)), ((0, h - 0.5, z - 1.5), (0, 3.8, 0)), t / d, (fov, fov - 2))

def board_cam(t, d):
    return cam_lerp(((0.5, 7.5, 3.5), (0, 3.25, 0)), ((0.3, 7.0, 3.0), (0, 3.25, 0)), t / d, (44, 40))

def s1(t, d, G):
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    items += character(M(T(0, 0, 1.4)), ETHAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin', brows='angry', rarm=(1.3, -0.2), hpitch=0.3,
                                                    rprop=phone_prop((0.9, 0.95, 1.0))), t)
    items += chessboard(M(T(2.6, 0.5, 4), Ry(0.3)), 0.3)
    c = cam_lerp(((1.5, 6, 13), (0, 3.8, 1.4)), ((1.2, 5.6, 11), (0, 4.0, 1.4)), t / d, (46, 42))
    ov = [(ui.stamp('THE GRANDMASTER', bg=(40, 40, 50), size=90), 540, 640, min(1, (t - d * 0.6) / 0.2))] if t > d * 0.6 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def rating_card():
    from PIL import ImageDraw
    w, h = 860, 420
    img = ui.rounded(w, h, 36, (250, 250, 250, 255), (30, 30, 30, 255), 6)
    d = ImageDraw.Draw(img)
    d.text((50, 40), 'CHESS RATINGS', font=ui.font(56, 1), fill=(30, 30, 30))
    d.text((50, 150), 'ETHAN', font=ui.font(60, 2), fill=(40, 40, 40)); d.text((560, 150), '400', font=ui.font(70, 1), fill=(210, 40, 40))
    d.text((50, 270), 'THE LEGENDS', font=ui.font(60, 2), fill=(40, 40, 40)); d.text((520, 270), '2800', font=ui.font(70, 1), fill=(40, 160, 70))
    return ui.drop_shadow(img)

_RC = None
def s2(t, d, G):
    global _RC
    if _RC is None: _RC = rating_card()
    items = lounge(t) + couch(0, 1, hexc('56607a'))
    smug = t > d * 0.7
    items += character(M(T(0, 0, 1.4)), ETHAN, dict(lleg=-1.5, rleg=-1.5, jump=-0.15, mouth='grin' if smug else 'flat', eyes='happy' if smug else 'open',
                                                    rarm=(1.3, -0.2), rprop=phone_prop((0.9, 0.95, 1.0))), t)
    c = cam((1.0, 5.4, 9.5), (0, 4.8, 1.4), 42)
    ov = [(_RC, 540, 600, min(1, t / 0.25), 0.9)]
    if smug: ov.append((ui.label_tag('"basically the same"', bg=(255, 255, 255), size=50), 540, 900))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, cap_y=1600)

def s3(t, d, G):
    sg = t / d
    walk = ease(t / 1.6)
    items = table_scene(t, ethan=dict(mouth='grin', larm=(2.6, 0.2) if sg < 0.5 else (0.9, 0), rarm=(0.9, 0), talk=0.6 if sg < 0.5 else 0), grandad=None)
    items = [it for it in items]
    # grandad walks in and sits, coat still on (jacket)
    items = table_scene(t, ethan=dict(mouth='grin', larm=(2.6, 0.2) if sg < 0.5 else (0.9, 0), rarm=(0.9, 0), talk=0.6 if sg < 0.5 else 0),
                        grandad=dict(mouth='flat', rarm=(1.2, 0), larm=(0.9, 0), rprop=lambda h: [box(M(h, T(0, -0.2, 0.4), S(0.3, 0.5, 0.06)), hexc('c0c6cc'), 0.2, 0)]))
    c = side_cam(t, d)
    ov = [(ui.label_tag('LOSER WASHES UP', bg=(255, 255, 255), size=56), 540, 470)] if sg > 0.35 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

# move sequence for s4: (from) -> (to) with timing windows
def s4(t, d, G):
    sg = t / d
    mv = {}
    p1 = ease((sg - 0.05) / 0.15); p2 = ease((sg - 0.38) / 0.15); p3 = ease((sg - 0.72) / 0.12)
    mv[(4, 1)] = (4, 3, p1)            # e-pawn
    mv[(3, 7)] = (7, 3, p2)            # queen out (black is grandad's side)
    if p3 > 0:
        mv[(3, 7)] = (lerp(7, 5, p3), lerp(3, 1, p3), 1.0)   # queen to f2-ish
    items = table_scene(t, ethan=dict(mouth='grin' if sg < 0.72 else 'shock', eyes='wide' if sg > 0.72 else 'open', larm=(1.0, 0), rarm=(1.4 if sg < 0.25 else 1.0, 0)),
                        grandad=dict(mouth='flat', larm=(1.0, 0), rarm=(1.5 if 0.38 < sg < 0.55 or sg > 0.72 else 1.0, 0)), moves=mv)
    c = board_cam(t, d)
    ov = [(ui.stamp('CHECKMATE', bg=(210, 40, 40), size=100), 540, 470, 1.0, 1 + 0.25 * (1 - eout((t - d * 0.82) / 0.25)))] if sg > 0.82 else []
    labels = ['MOVE 1', 'MOVE 2', 'MOVE 3']
    k = 0 if sg < 0.33 else (1 if sg < 0.66 else 2)
    ov.insert(0, (ui.label_tag(labels[k], bg=(255, 255, 255), size=50), 540, 300))
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s5(t, d, G):
    sg = t / d
    n = 1 + int(sg * 72)
    items = table_scene(t, ethan=dict(mouth='sad' if sg > 0.5 else 'flat', eyes='tired' if sg > 0.5 else 'open', larm=(1.0, 0), rarm=(1.0, 0), talk=0.5),
                        grandad=dict(mouth='flat', larm=(1.0, 0), rarm=(1.2 + 0.3 * math.sin(t * 12), 0)))
    c = side_cam(t, d, 7.5, 13)
    ov = [(ui.label_tag(f'GRANDAD {n}  -  ETHAN 0', bg=(20, 20, 30), fg=(255, 210, 60), size=60), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s6(t, d, G):
    sg = t / d
    k = 0 if sg < 0.33 else (1 if sg < 0.55 else 2)
    items = lounge(t) + [box(M(T(0, 3.0, 0), S(4.6, 0.35, 4.6)), hexc('8a5a3a'), 0, 0.12)] + chessboard(BOARD, 0.5) + chess_setup(BOARD, 0.5)
    x, y, z, yaw = EP
    items += chair(x, z, yaw) + character(M(T(x, 0, z), Ry(yaw)), ETHAN, dict(ASIT, mouth='flat', brows='angry', rarm=(2.1, -0.5), larm=(0.9, 0), look=(1, -1)), t)
    if k >= 1:
        items += laptop(M(T(-2.0, 3.25, -1.6), Ry(math.pi / 2 + 0.3)), screen=(0.3, 0.6, 1.0)) if False else []
    if k == 2:
        items += dining_table(0, -8) if False else []
    c = cam_lerp(((0.2, 6.4, 5.5), (-3.1, 4.6, 0)), ((-0.2, 6.2, 4.6), (-3.1, 4.7, 0)), sg, (44, 40))
    labels = ['PUZZLES', 'VIDEOS', 'THINKING 6 MOVES AHEAD']
    ov = [(ui.label_tag(labels[k], bg=(255, 255, 255), size=56), 540, 470)]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s7(t, d, G):
    items = table_scene(t, ethan=dict(mouth='flat', brows='angry', larm=(1.0, 0), rarm=(1.0, 0)), grandad=dict(mouth='flat', larm=(1.0, 0), rarm=(1.0, 0)), crowd=True)
    c = cam_lerp(((7, 10, 12), (0, 3.6, 0)), ((6, 9, 10), (0, 3.8, 0)), t / d, (50, 48))
    ov = [(ui.stamp('THE REMATCH', bg=(210, 40, 40), size=100), 540, 470, min(1, t / 0.2), 1 + 0.2 * (1 - eout(t / 0.3)))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

def s8(t, d, G):
    sg = t / d
    items = table_scene(t, ethan=dict(mouth='grin', brows='angry', larm=(1.0, 0), rarm=(1.0, 0)),
                        grandad=dict(mouth='flat', eyes='wide' if sg > 0.6 else 'open', sweat=sg > 0.6, larm=(1.0, 0), rarm=(1.0, 0)), crowd=True)
    if sg < 0.6:
        c = board_cam(t, d)
    else:
        x, y, z, yaw = GP
        c = cam((x - 4.4, 4.7, z + 1.8), (x, 4.0, z), 38)
    return dict(items=items, cam=c, env=lounge_env(t), ov=[(ui.label_tag('MOVE 40', bg=(255, 255, 255), size=50), 540, 300)])

def s9(t, d, G):
    sg = t / d
    flip = sg > 0.6
    sc = max(0.0, (sg - 0.6) * d) if flip else None
    x, y, z, yaw = GP
    items = table_scene(t, ethan=dict(mouth='shock' if flip else 'grin', eyes='wide' if flip else 'open', larm=(1.0, 0), rarm=(1.0, 0)),
                        grandad=dict(mouth='flat', talk=0.5 if 0.3 < sg < 0.55 else 0, brows='angry', larm=(1.0, 0),
                                     rarm=(lerp(1.0, 2.4, ease((sg - 0.58) / 0.08)), lerp(0, 1.2, ease((sg - 0.58) / 0.08)))),
                        scatter=sc, crowd=True)
    if sg < 0.58:
        c = cam((x - 4.4, 4.7, z + 1.8), (x, 4.0, z), 38)
    else:
        c = side_cam(t, d, 9, 14, 50)
    ov = [(ui.stamp('"I HATE CHESS"', bg=(20, 20, 30), size=90), 540, 470, min(1, (sg - 0.3) * d / 0.2))] if 0.3 < sg < 0.6 else []
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov, shake=0.06 if flip else 0)

def s10(t, d, G):
    items = table_scene(t, ethan=dict(mouth='flat', eyes='wide', larm=(1.0, 0), rarm=(1.0, 0)),
                        grandad=dict(mouth='grin', eyes='happy', larm=(1.0, 0), rarm=(2.2, -0.4)), scatter=3.0, board=True)
    c = side_cam(t, d, 8, 13)
    ov = [(ui.stamp('DRAW', bg=(120, 120, 130), size=120), 540, 470, min(1, t / 0.15), 1 + 0.3 * (1 - eout(t / 0.3)))]
    return dict(items=items, cam=c, env=lounge_env(t), ov=ov)

SHOTS = [
    dict(say="[n] For Christmas, Ethan got a chess set. [up] One game on his phone, [n] and he thinks he's a grandmaster.", fn=s1, sfx=[(0, 'whoosh', 0.5)]),
    dict(say="[n] His rating? | [flat] Four hundred. [n] The legends are up around twenty eight hundred. [up] Ethan says that's basically the same.", fn=s2,
         sfx=lambda d, v: [(0.1, 'pop', 0.5), (d * 0.7, 'scratch', 0.5)]),
    dict(say="[n] So he challenges Grandad. [up] Loser washes up. [n] Grandad doesn't even take his coat off. [flat] He's still holding his car keys.", fn=s3, sfx=[(0.1, 'boom', 0.5)]),
    dict(say="[n] Move one. Ethan pushes a pawn. [drama] Move two. Grandad brings out his queen. [n] Move three. | [flat] Checkmate.", fn=s4,
         music=0.3, sfx=lambda d, v: [(d * 0.15, 'thud', 0.4), (d * 0.48, 'thud', 0.4), (d * 0.82, 'boom', 0.8)]),
    dict(say="[n] Ethan says, [q] best of three? [flat] Checkmate. [q] Best of five? [flat] Checkmate. [fast] Best of seventy three? Checkmate, checkmate, checkmate.",
         fn=s5, sfx=lambda d, v: [(d * k / 6, 'thud', 0.35) for k in range(1, 6)]),
    dict(say="[n] So Ethan trains. Every single day. [up] Puzzles. Videos. [n] He stops talking at dinner, [drama] because he's thinking six moves ahead.", fn=s6,
         sfx=lambda d, v: [(d * 0.33, 'pop', 0.5), (d * 0.55, 'pop', 0.5)]),
    dict(say="[n] Christmas Eve. The rematch. [hype] The whole family is watching!", fn=s7, music=1.0, sfx=[(0, 'boom', 0.7), (0.3, 'cheer', 0.5)]),
    dict(say="[n] Ethan plays the best game of his life. Forty moves. [up] He's actually winning. [whisper] Grandad is sweating.", fn=s8, music=0.4,
         sfx=lambda d, v: [(d * 0.6, 'riser', 0.5)]),
    dict(say="[n] Then Grandad leans over and says, [drama] I hate chess. | [n] And flips the entire board.", fn=s9, music=0.0,
         sfx=lambda d, v: [(d * 0.6, 'whoosh', 0.8), (d * 0.62, 'thud', 0.8), (d * 0.7, 'thud', 0.6), (d * 0.78, 'thud', 0.6), (d * 0.86, 'thud', 0.5)]),
    dict(say="[punch] Draw. [up] Grandad says it counts as a win. [n] Comment your chess rating. [flat] Be honest.", fn=s10, pad=1.4, music=1.0, sfx=[(0, 'ding', 0.6)]),
]
