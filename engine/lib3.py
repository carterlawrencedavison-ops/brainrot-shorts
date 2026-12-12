"""Props/sets for shorts 7-9: rabbit, cabbage, apples, vikings, shopping centre."""
import math, random
from gl3d import T, S, Rx, Ry, Rz, M, hexc
from lib import *

# ---------------------------------------------------------------- rabbit
def rabbit(root, t, turn=0.0, hop=0.0, eat=0.0, look=0.0, col=hexc('8a6a4f')):
    """root at floor; faces +z. turn: extra yaw. hop: 0..1 jump arc. eat: chewing amount."""
    out = []
    r = M(root, Ry(turn), T(0, 1.2 * math.sin(math.pi * hop), 0))
    light = tuple(min(1, c * 1.35) for c in col)
    out.append(box(M(r, T(0, 0.9, -0.2), S(1.6, 1.4, 2.0)), col, 0, 0.35))
    out.append(ball(M(r, T(0, 1.1, -1.3), S(0.7)), (0.95, 0.95, 0.95)))                   # tail
    for s in (-1, 1):
        out.append(box(M(r, T(0.55 * s, 0.25, 0.6), S(0.4, 0.5, 0.8)), col, 0, 0.15))      # front paws
        out.append(box(M(r, T(0.7 * s, 0.35, -0.6), S(0.5, 0.7, 1.4)), col, 0, 0.2))       # hind legs
    hd = M(r, T(0, 1.9, 0.75), Ry(look), Rx(-0.1 + 0.08 * math.sin(t * 3)))
    out.append(box(M(hd, S(1.2, 1.1, 1.1)), col, 0, 0.3))
    out.append(box(M(hd, T(0, -0.25, 0.5), S(0.7, 0.5, 0.3)), light, 0, 0.15))
    tw = 0.04 * math.sin(t * 25)
    out.append(box(M(hd, T(0, -0.05 + tw, 0.66), S(0.22, 0.16, 0.06)), hexc('e88a9a'), 0, 0))  # nose (twitches)
    chew = 0.08 * abs(math.sin(t * 14)) * eat
    out.append(box(M(hd, T(0, -0.42 - chew, 0.62), S(0.18, 0.08 + chew, 0.04)), (0.2, 0.05, 0.05), 0, 0))
    for s in (-1, 1):
        out.append(box(M(hd, T(0.36 * s, 0.15, 0.56), S(0.18, 0.26, 0.04)), BLACK, 0, 0))
        out.append(box(M(hd, T(0.36 * s + 0.04, 0.2, 0.58), S(0.06, 0.07, 0.03)), WHITE, 0, 0))
        ear = M(hd, T(0.3 * s, 0.55, -0.1), Rz(-0.15 * s), Rx(-0.15 + 0.05 * math.sin(t * 2 + s)))
        out.append(box(M(ear, T(0, 0.75, 0), S(0.32, 1.5, 0.18)), col, 0, 0.12))
        out.append(box(M(ear, T(0, 0.75, 0.1), S(0.18, 1.2, 0.04)), hexc('e8a8b0'), 0, 0))
    return out

def cabbage(m, s=1.0):
    return [ball(M(m, S(1.0 * s)), hexc('7fc25a')), ball(M(m, T(0, 0.08 * s, 0.1 * s), S(0.86 * s, 0.8 * s, 0.86 * s)), hexc('a9dd7a')),
            ball(M(m, T(0.25 * s, 0.1 * s, 0.3 * s), S(0.4 * s)), hexc('5aa83e'))]

def carrot(m):
    return [box(M(m, Rz(0.0), S(0.3, 1.2, 0.3)), hexc('f07f1e'), 0, 0.1), box(M(m, T(0, 0.75, 0), S(0.4, 0.4, 0.2)), hexc('4fa83a'))]

def apple(m, s=1.0):
    return [ball(M(m, S(0.8 * s)), hexc('d42a2a'), 0.08), box(M(m, T(0, 0.45 * s, 0), S(0.07 * s, 0.25 * s, 0.07 * s)), hexc('5b3d29')),
            box(M(m, T(0.12 * s, 0.48 * s, 0), Rz(-0.6), S(0.2 * s, 0.06 * s, 0.12 * s)), hexc('4fa83a'))]

def apple_hand(hand):
    return apple(M(hand, T(0, -0.2, 0.25)))

def hutch(x, z, rot=0.0):
    b = M(T(x, 0, z), Ry(rot))
    out = [box(M(b, T(0, 0.15, 0), S(9, 0.3, 6)), hexc('c9a77a')),
           box(M(b, T(0, 3.2, -3), S(9, 6.4, 0.3)), hexc('a3866a')),
           box(M(b, T(-4.5, 3.2, 0), S(0.3, 6.4, 6)), hexc('a3866a')), box(M(b, T(4.5, 3.2, 0), S(0.3, 6.4, 6)), hexc('a3866a')),
           box(M(b, T(0, 6.5, 0), S(9.6, 0.4, 6.6)), hexc('7a4e2c'))]
    for i in range(10):  # straw
        out.append(box(M(b, T(-3.5 + i * 0.8, 0.35, -1 + (i % 3) * 0.7), Ry(i), S(1.2, 0.08, 0.15)), hexc('e8c96a')))
    return out

def laptop(m, screen=(0.9, 0.9, 1.0)):
    return [box(M(m, S(2.4, 0.12, 1.6)), hexc('3a3f4a')), box(M(m, T(0, 0.8, -0.8), Rx(-0.25), S(2.4, 1.6, 0.1)), hexc('3a3f4a')),
            box(M(m, T(0, 0.8, -0.74), Rx(-0.25), S(2.2, 1.4, 0.02)), screen, 0.9, 0)]

# ---------------------------------------------------------------- vikings
def viking_helmet(hd, col=hexc('9aa0a8')):
    return [box(M(hd, T(0, 1.32, 0), S(1.42, 0.5, 1.42)), col, 0.05, 0.15),
            box(M(hd, T(0, 1.1, 0), S(1.46, 0.14, 1.46)), hexc('7a6a4a')),
            box(M(hd, T(0, 0.7, 0.72), S(0.16, 0.6, 0.1)), col),
            box(M(hd, T(-0.85, 1.55, 0), Rz(0.7), S(0.28, 0.8, 0.28)), hexc('f2ead8')),
            box(M(hd, T(-1.15, 1.95, 0), Rz(0.2), S(0.2, 0.55, 0.2)), hexc('f2ead8')),
            box(M(hd, T(0.85, 1.55, 0), Rz(-0.7), S(0.28, 0.8, 0.28)), hexc('f2ead8')),
            box(M(hd, T(1.15, 1.95, 0), Rz(-0.2), S(0.2, 0.55, 0.2)), hexc('f2ead8'))]

def round_shield(m, col=hexc('c0392b'), col2=hexc('f2c94c')):
    return [cyl(M(m, Rx(math.pi / 2), S(2.4, 0.18, 2.4)), col), cyl(M(m, T(0, 0, 0.06), Rx(math.pi / 2), S(0.7, 0.2, 0.7)), hexc('9aa0a8')),
            box(M(m, T(0, 0, 0.1), S(2.3, 0.3, 0.04)), col2, 0, 0), box(M(m, T(0, 0, 0.1), S(0.3, 2.3, 0.04)), col2, 0, 0)]

def shield_hand(hand):
    return round_shield(M(hand, T(0.2, -0.2, 0.5), Ry(0.3)))

def axe_hand(hand):
    return [box(M(hand, T(0, -0.1, 0.4), Rx(1.3), S(0.18, 2.6, 0.18)), hexc('7a4e2c')),
            box(M(hand, T(0, -0.1, 0.4), Rx(1.3), T(0.35, 1.1, 0), S(0.7, 0.7, 0.1)), hexc('c0c6cc'))]

def longship(m, t=0.0):
    out = []
    wood = hexc('7a4e2c'); dark = hexc('5b3a22')
    out.append(box(M(m, T(0, 1.0, 0), S(5, 1.6, 18)), wood, 0, 0.3))
    out.append(box(M(m, T(0, 1.95, 0), S(5.4, 0.3, 18.4)), dark))
    out.append(box(M(m, T(0, 2.6, 9.6), Rx(-0.3), S(0.8, 3.2, 0.8)), wood))
    out.append(box(M(m, T(0, 4.1, 10.2), S(0.9, 0.9, 1.4)), hexc('2e8b3a')))   # dragon-ish head
    out.append(box(M(m, T(0, 2.6, -9.6), Rx(0.3), S(0.8, 3.2, 0.8)), wood))
    out.append(box(M(m, T(0, 7, 0), S(0.4, 10, 0.4)), wood))
    for i in range(5):
        out.append(box(M(m, T(0, 9.5 - i * 1.2, 0.35), Rz(0.04 * math.sin(t + i)), S(8, 1.2, 0.1)), hexc('d42a2a') if i % 2 == 0 else WHITE, 0.05, 0.02))
    for i in range(5):
        for s in (-1, 1):
            out += round_shield(M(m, T(2.75 * s, 1.6, -6 + i * 3), Ry(s * math.pi / 2), S(0.6)), [hexc('c0392b'), hexc('2e6fb5'), hexc('f2c94c')][i % 3])
    return out

def sea(t, y=0.0, size=400, col=hexc('2d6fa3')):
    out = [box(M(T(0, y - 0.5, 0), S(size, 1, size)), col, 0.05, 0)]
    for i in range(30):
        x = -60 + (i * 37) % 120; z = -80 + (i * 53) % 110
        out.append(box(M(T(x + math.sin(t + i) * 2, y + 0.05, z), S(5, 0.1, 0.5)), hexc('9fd0f0'), 0.3, 0))
    return out

def fjord(z=-90):
    out = []
    for i in range(9):
        x = -120 + i * 30
        h = 30 + (i * 13) % 25
        out.append(box(M(T(x, h / 2, z - (i % 2) * 15), Ry(0.3 * i), S(32, h, 30)), hexc('5f6b78'), 0, 0.6))
        out.append(box(M(T(x, h + 1, z - (i % 2) * 15), Ry(0.3 * i), S(22, 4, 20)), WHITE, 0.1, 0.5))
    return out

def viking_hut(x, z, rot=0.0):
    b = M(T(x, 0, z), Ry(rot))
    return [box(M(b, T(0, 2.5, 0), S(10, 5, 7)), hexc('7a5a3a'), 0, 0.2),
            box(M(b, T(-2.6, 6.4, 0), Rz(0.75), S(7.5, 0.6, 7.6)), hexc('c9a96a'), 0, 0.2),
            box(M(b, T(2.6, 6.4, 0), Rz(-0.75), S(7.5, 0.6, 7.6)), hexc('c9a96a'), 0, 0.2),
            box(M(b, T(0, 1.6, 3.52), S(2, 3.2, 0.1)), hexc('3a2a1a'))]

def campfire(t, x, z):
    out = [box(M(T(x, 0.25, z), Ry(i * 1.1), S(2.4, 0.3, 0.3)), hexc('5b3a22')) for i in range(4)]
    for i in range(5):
        f = 0.6 + 0.4 * abs(math.sin(t * 8 + i * 1.7))
        out.append(box(M(T(x + math.sin(i * 2) * 0.4, 0.8 * f, z + math.cos(i * 2) * 0.4), Ry(i), S(0.6, 1.6 * f, 0.6)),
                       (1.0, 0.45 + 0.3 * (i % 2), 0.1), 1.0, 0.1))
    return out

def mall_front(t, crowd_items=None):
    out = ground(hexc('8f949c'))
    out.append(box(M(T(0, 9, -12), S(60, 18, 4)), hexc('d9dde3'), 0, 0.3))
    out.append(box(M(T(0, 15, -9.9), S(30, 3, 0.3)), hexc('1f4fa0'), 0.6, 0.1))
    out.append(box(M(T(0, 4, -9.9), S(14, 8, 0.2)), (0.6, 0.8, 0.9), 0.4, 0.02))
    out.append(box(M(T(0, 4, -9.75), S(0.3, 8, 0.2)), hexc('5f6b78')))
    for x in (-20, 20):
        out.append(box(M(T(x, 4, -9.9), S(10, 6, 0.2)), (0.9, 0.85, 0.6), 0.6, 0.02))
    for i in range(14):
        c = [(1, .2, .2), (.2, 1, .3), (1, .85, .2), (.3, .5, 1)][(i + int(t * 3)) % 4]
        out.append(ball(M(T(-26 + i * 4, 17.5, -9.8), S(0.6)), c, 1.0))
    return out

def mall_inside(t):
    out = [box(M(T(0, -0.5, 0), S(80, 1, 60)), hexc('e8e4dc'), 0, 0)]
    for i in range(-40, 40, 4):
        out.append(box(M(T(i, 0.005, 0), S(0.06, 0.02, 60)), hexc('cfc9bf'), 0, 0))
    out.append(box(M(T(0, 10, -20), S(80, 20, 1)), hexc('f2efe8'), 0, 0))
    shops = [('d42a2a', 'SALE'), ('2e6fb5', 'TVs'), ('2e8b3a', 'HOME'), ('f0a030', 'DEALS')]
    for i, (c, _) in enumerate(shops):
        x = -27 + i * 18
        out += [box(M(T(x, 5, -19.3), S(14, 8, 0.4)), (0.8, 0.9, 1.0), 0.4, 0.05), box(M(T(x, 10, -19.2), S(14, 2, 0.5)), hexc(c), 0.6, 0.05)]
    # shelves with boxes (air fryers, tellies, duvets)
    for i in range(3):
        x = -14 + i * 14
        out += [box(M(T(x, 2.5, -8), S(10, 5, 2)), hexc('7a808a'), 0, 0.1)]
        for k in range(4):
            out.append(box(M(T(x - 3.5 + k * 2.3, 5.8, -8), S(1.8, 1.6, 1.6)), hexc(['333333', 'f2f2f2', '2e6fb5'][i]), 0.05, 0.1))
    return out

def air_fryer(m, s=1.0):
    return [box(M(m, S(1.6 * s, 1.9 * s, 1.6 * s)), hexc('222428'), 0, 0.3), box(M(m, T(0, -0.25 * s, 0.81 * s), S(1.2 * s, 0.7 * s, 0.04 * s)), hexc('3a3f4a'), 0, 0),
            box(M(m, T(0, 0.65 * s, 0.81 * s), S(0.6 * s, 0.2 * s, 0.04 * s)), (0.3, 0.8, 1.0), 0.9, 0)]

def airfryer_hand(hand):
    return [box(M(hand, T(0, -0.1, 0.7), S(2.4, 1.4, 1.4)), hexc('f2efe8'), 0, 0.1),
            box(M(hand, T(0, -0.1, 1.42), S(1.6, 0.8, 0.02)), hexc('222428'), 0, 0)]
