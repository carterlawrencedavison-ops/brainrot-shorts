import numpy as np
"""Shared scene helpers for the three shorts."""
import math
from gl3d import T, S, Rx, Ry, Rz, M, hexc
from lib import *

def cam(eye, target, fov=50):
    return dict(eye=eye, target=target, fov=fov)

def cam_lerp(a, b, t, fov=(50, 50)):
    k = ease(t)
    return dict(eye=lerpv(a[0], b[0], k), target=lerpv(a[1], b[1], k), fov=lerp(fov[0], fov[1], k))

def orbit(center, r, h, ang, fov=50, th=0.0):
    cx, cy, cz = center
    return dict(eye=(cx + math.sin(ang) * r, cy + h, cz + math.cos(ang) * r), target=(cx, cy + th, cz), fov=fov)

NIGHT = dict(sky_top=(0.02, 0.03, 0.10), sky_bot=(0.12, 0.13, 0.28), sun_dir=(-0.5, -1, -0.35), sun_col=(0.38, 0.45, 0.72),
             amb_sky=(0.20, 0.22, 0.36), amb_gnd=(0.10, 0.10, 0.14), fog=(0.10, 0.11, 0.24), fog_d=0.011)
DAY = dict(sky_top=(0.30, 0.55, 0.95), sky_bot=(0.78, 0.88, 1.0), sun_dir=(-0.45, -1, -0.55), sun_col=(1.0, 0.95, 0.85),
           amb_sky=(0.50, 0.56, 0.68), amb_gnd=(0.30, 0.27, 0.24), fog=(0.78, 0.86, 0.98), fog_d=0.006)
WINTER_DAY = dict(sky_top=(0.45, 0.60, 0.85), sky_bot=(0.85, 0.90, 0.97), sun_dir=(-0.5, -0.8, -0.6), sun_col=(0.95, 0.92, 0.88),
                  amb_sky=(0.58, 0.62, 0.72), amb_gnd=(0.45, 0.45, 0.50), fog=(0.85, 0.89, 0.96), fog_d=0.007)
INDOOR = dict(sky_top=(0.1, 0.1, 0.1), sky_bot=(0.2, 0.2, 0.2), sun_dir=(-0.3, -1, -0.45), sun_col=(0.75, 0.72, 0.66),
              amb_sky=(0.55, 0.53, 0.50), amb_gnd=(0.33, 0.30, 0.27), fog=(0.3, 0.28, 0.26), fog_d=0.002)

def env(base, **kw):
    e = dict(base); e.update(kw); return e

def env_mix(a, b, k):
    out = {}
    for key in a:
        if isinstance(a[key], tuple) and key in b:
            out[key] = lerpv(a[key], b[key], k)
        elif isinstance(a[key], float) and key in b:
            out[key] = lerp(a[key], b[key], k)
        else:
            out[key] = a[key]
    return out

def dribble(t, P=0.46, amp=1.0, low=0.55):
    fr = (t / P) % 1
    y = low + amp * (1 - (2 * fr - 1) ** 2)
    return y, fr

def dribble_pose(t, P=0.46, amp=1.0, **extra):
    y, fr = dribble(t, P, amp)
    pose = dict(rarm=(0.6 + 0.2 * (y - 0.55) / max(amp, 0.1), 0.05), larm=(0.35, 0.15), lean=0.12, hpitch=0.05)
    pose.update(extra)
    return pose, y

def ball_at(root, y, side=1.5, fwd=1.35):
    return basketball(M(root, T(side, y, fwd)))

def puffs(root, t, P=0.92, n=3, origin=(0, 4.55, 0.9)):
    """breath clouds from the mouth (cold air)."""
    out = []
    for k in range(n):
        age = (t - k * P / n) % P
        if age < 0: continue
        s = 0.25 + age * 0.9
        if age > P * 0.85: continue
        y = origin[1] + age * 0.6
        z = origin[2] + age * 1.6
        out.append(ball(M(root, T(origin[0] + math.sin(k * 3) * 0.2, y, z), S(s * (1 - age / P))), (0.85, 0.88, 0.95), 0.45))
    return out

def thuds(P, t0, t1, offset=0.0, g=0.9):
    """sfx events for dribble bounces inside a shot window."""
    ev = []
    k = math.ceil((t0 - offset) / P)
    while offset + k * P < t1:
        ev.append((offset + k * P, 'thud', g)); k += 1
    return ev

def snowy_street(t, night=True, with_party=True, z_road=-12):
    out = ground(hexc('dfe6f0') if night else hexc('eef2f8'))
    out += road(z_road, 300, 10, snowy=True)
    pal = [hexc('8c5a4a'), hexc('6b7a8f'), hexc('a3866a'), hexc('5f6b5a'), hexc('9a6d7d'), hexc('70645a')]
    xs = [-58, -40, -22, 22, 40, 58, 76, -76]
    for i, x in enumerate(xs):
        out += building(x, z_road - 15, 15, 10 + (i * 7) % 12, 10, pal[i % len(pal)], night=night, seed=i)
        out.append(box(M(T(x, 10 + (i * 7) % 12 + 0.5, z_road - 15), S(15.4, 0.4, 10.4)), (0.95, 0.96, 1.0)))
    if with_party:
        out += party_house(0, z_road - 15, t, night)
        out.append(box(M(T(0, 10.6, z_road - 15), S(14.6, 0.5, 10.6)), (0.95, 0.96, 1.0)))
    for x in (-30, -10, 10, 30, 50, -50):
        out += streetlight(x, z_road + 6.5, night, rot=math.pi)
    return out

def street_lights(z_road=-12):
    return [((x, 8.5, z_road + 4.9), (1.0, 0.78, 0.45), 20) for x in (-30, -10, 10, 30)]


def frame_cam(points, direction, fov=46, margin=1.15, height=6.5, lift=0.0, aspect=9 / 16):
    """Camera that fits all `points` (feet positions of characters/props, each ~`height` tall)
    in a vertical frame, looking along -direction. direction: vector from subject toward camera."""
    pts = np.array(points, dtype=float)
    cx, cz = pts[:, 0].mean(), pts[:, 2].mean() if pts.shape[1] > 2 else pts[:, 1].mean()
    if pts.shape[1] == 2:
        pts = np.stack([pts[:, 0], np.zeros(len(pts)), pts[:, 1]], 1)
    cy = pts[:, 1].mean() + height * 0.5
    dv = np.array(direction, float); dv /= np.linalg.norm(dv)
    # spread perpendicular to view direction (horizontal) and vertical extent
    right = np.cross(dv, [0, 1, 0]); right /= (np.linalg.norm(right) + 1e-9)
    half_w = max(1.2, np.abs((pts - [cx, 0, cz]) @ right).max() + 1.2)
    half_h = height * 0.5 + 0.6
    vf = math.radians(fov) / 2
    hf = math.atan(math.tan(vf) * aspect)
    dist = max(half_w / math.tan(hf), half_h / math.tan(vf)) * margin
    eye = np.array([cx, cy + lift, cz]) + dv * dist
    return dict(eye=tuple(eye), target=(cx, cy + lift * 0.3, cz), fov=fov)
