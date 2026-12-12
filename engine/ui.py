"""2D overlays: captions, cards, stamps. All return RGBA PIL images; comp() blends onto frames."""
import math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
FONT2 = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
FONT3 = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'

@functools.lru_cache(maxsize=64)
def font(size, which=1):
    return ImageFont.truetype({1: FONT, 2: FONT2, 3: FONT3}[which], size)

def comp(frame, img, cx, cy, alpha=1.0, scale=1.0):
    """frame: HxWx3 uint8 writable; img: RGBA PIL; (cx, cy) is center."""
    if img is None or alpha <= 0.01: return
    if abs(scale - 1.0) > 0.01:
        w, h = img.size
        img = img.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.BILINEAR)
    a = np.asarray(img, dtype=np.float32)
    h, w = a.shape[:2]
    x0 = int(cx - w / 2); y0 = int(cy - h / 2)
    H, W = frame.shape[:2]
    sx0, sy0 = max(0, -x0), max(0, -y0)
    ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx0 or ey <= sy0: return
    sub = a[sy0:ey, sx0:ex]
    al = sub[..., 3:4] / 255.0 * alpha
    dst = frame[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex].astype(np.float32)
    frame[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex] = (dst * (1 - al) + sub[..., :3] * al).astype(np.uint8)

def outlined_text(text, size=96, fill=(255, 255, 255), stroke=(0, 0, 0), sw=10, which=1, maxw=960, hl=None, shadow=True):
    """Multi-line centered, auto-wrapped text with thick outline. hl: set of words to colour yellow."""
    f = font(size, which)
    words = text.split()
    lines, cur = [], []
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    for w_ in words:
        test = ' '.join(cur + [w_])
        if d0.textlength(test, font=f) + sw * 2 > maxw and cur:
            lines.append(cur); cur = [w_]
        else:
            cur.append(w_)
    if cur: lines.append(cur)
    lh = int(size * 1.12)
    W = int(max(d0.textlength(' '.join(l), font=f) for l in lines) + sw * 2 + 30)
    Hh = lh * len(lines) + sw * 2 + 30
    img = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    space = d0.textlength(' ', font=f)
    for li, l in enumerate(lines):
        lw = d0.textlength(' '.join(l), font=f)
        x = (W - lw) / 2; y = 15 + sw + li * lh
        for w_ in l:
            key = w_.strip('.,!?…"\'').lower()
            col = fill
            if hl and key in hl: col = (255, 221, 0)
            if shadow:
                d.text((x + 6, y + 8), w_, font=f, fill=(0, 0, 0, 140), stroke_width=sw, stroke_fill=(0, 0, 0, 140))
            d.text((x, y), w_, font=f, fill=col, stroke_width=sw, stroke_fill=stroke)
            x += d0.textlength(w_, font=f) + space
    return img

@functools.lru_cache(maxsize=512)
def caption_img(text, hl_key=''):
    hl = set(hl_key.split('|')) if hl_key else None
    return outlined_text(text.upper(), size=92, sw=11, hl=hl, maxw=940)

def rounded(w, h, r, fill, outline=None, ow=0):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=fill, outline=outline, width=ow)
    return img

def drop_shadow(img, off=(0, 14), blur=18, alpha=110):
    w, h = img.size
    pad = blur * 2
    out = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, alpha))
    sh.putalpha(img.split()[3].point(lambda v: v * alpha // 255))
    out.paste(sh, (pad + off[0], pad + off[1]), sh)
    out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(img, (pad, pad))
    return out

@functools.lru_cache(maxsize=64)
def stamp(text, bg=(230, 40, 40), fg=(255, 255, 255), size=78, rot=-4):
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    while d0.textlength(text, font=font(size)) + 70 > 960 and size > 30: size -= 2
    f = font(size)
    tw = d0.textlength(text, font=f)
    w, h = int(tw + 70), int(size * 1.55)
    img = rounded(w, h, 22, bg + (255,), (255, 255, 255, 255), 6)
    d = ImageDraw.Draw(img)
    d.text((35, h / 2 - size * 0.62), text, font=f, fill=fg)
    img = img.rotate(rot, expand=True, resample=Image.BICUBIC)
    return drop_shadow(img)

@functools.lru_cache(maxsize=64)
def phone_chat(header, msgs_key):
    """msgs: tuple of (side, text) side 'l' or 'r'."""
    msgs = [m.split('§', 1) for m in msgs_key.split('¶')]
    w = 860
    f = font(54, 2); fh = font(56, 2)
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    bubbles = []
    for side, text in msgs:
        words = text.split(); lines = []; cur = ''
        for wd in words:
            t2 = (cur + ' ' + wd).strip()
            if d0.textlength(t2, font=f) > 600: lines.append(cur); cur = wd
            else: cur = t2
        lines.append(cur)
        bw = int(max(d0.textlength(l, font=f) for l in lines) + 56)
        bh = int(len(lines) * 68 + 40)
        bubbles.append((side, lines, bw, bh))
    H = 150 + sum(b[3] + 22 for b in bubbles) + 40
    img = rounded(w, H, 48, (250, 250, 252, 255), (30, 30, 30, 255), 10)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((10, 10, w - 11, 120), 38, fill=(240, 240, 244, 255))
    d.ellipse((40, 28, 110, 98), fill=(120, 140, 170, 255))
    d.text((130, 40), header, font=fh, fill=(20, 20, 20))
    y = 150
    for side, lines, bw, bh in bubbles:
        x = 34 if side == 'l' else w - 34 - bw
        col = (229, 229, 234, 255) if side == 'l' else (40, 130, 250, 255)
        tc = (15, 15, 15) if side == 'l' else (255, 255, 255)
        d.rounded_rectangle((x, y, x + bw, y + bh), 30, fill=col)
        for i, l in enumerate(lines):
            d.text((x + 28, y + 12 + i * 68), l, font=f, fill=tc)
        y += bh + 22
    return drop_shadow(img)

def progress_card(pct, title, sub, col=(60, 200, 90), w=860):
    h = 300
    img = rounded(w, h, 40, (18, 20, 28, 240), (255, 255, 255, 60), 4)
    d = ImageDraw.Draw(img)
    d.text((48, 36), title, font=font(48, 2), fill=(255, 255, 255))
    d.rounded_rectangle((48, 130, w - 48, 180), 25, fill=(60, 62, 75))
    fw = int((w - 96) * max(0.0, min(1.0, pct / 100)))
    if fw > 10:
        d.rounded_rectangle((48, 130, 48 + fw, 180), 25, fill=col)
    d.text((48, 205), sub, font=font(42, 3), fill=(190, 195, 210))
    pt = f'{pct:.0f}%'
    d.text((w - 48 - d.textlength(pt, font=font(48, 2)), 36), pt, font=font(48, 2), fill=col)
    return drop_shadow(img)

@functools.lru_cache(maxsize=32)
def bank_card(amount, label='Current account', note=''):
    w, h = 820, 420
    img = rounded(w, h, 44, (255, 255, 255, 255), (20, 20, 20, 255), 8)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((8, 8, w - 9, 120), 36, fill=(255, 90, 95, 255))
    d.text((44, 32), 'MY BANK', font=font(52, 1), fill=(255, 255, 255))
    d.text((44, 150), label, font=font(42, 3), fill=(110, 110, 120))
    d.text((44, 205), amount, font=font(120, 1), fill=(20, 20, 30))
    if note:
        d.text((44, 345), note, font=font(38, 2), fill=(230, 60, 60))
    return drop_shadow(img)

def meter(level, label='SAXOPHONE VOLUME', w=820):
    h = 190
    img = rounded(w, h, 34, (20, 14, 8, 235), (255, 200, 80, 255), 5)
    d = ImageDraw.Draw(img)
    d.text((40, 24), label, font=font(46, 1), fill=(255, 205, 90))
    n = 12
    for i in range(n):
        on = i < round(level * n)
        c = (80, 220, 90) if i < 6 else (250, 200, 40) if i < 9 else (240, 60, 50)
        x = 40 + i * ((w - 80) / n)
        d.rounded_rectangle((x, 104, x + (w - 80) / n - 10, 160), 8, fill=c if on else (60, 55, 50))
    return drop_shadow(img)

@functools.lru_cache(maxsize=32)
def label_tag(text, bg=(255, 255, 255), fg=(20, 20, 20), size=54):
    f = font(size, 1)
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    w = int(d0.textlength(text, font=f) + 60); h = int(size * 1.6)
    img = rounded(w, h, h // 2, bg + (255,))
    ImageDraw.Draw(img).text((30, h / 2 - size * 0.66), text, font=f, fill=fg)
    return drop_shadow(img, blur=10, alpha=90)

def flash(frame, amount, col=(255, 255, 255)):
    if amount <= 0: return
    f = frame.astype(np.float32)
    frame[:] = (f * (1 - amount) + np.array(col, np.float32) * amount).astype(np.uint8)

_VIG = None
def vignette(frame, strength=0.35):
    global _VIG
    H, W = frame.shape[:2]
    if _VIG is None or _VIG.shape[:2] != (H, W):
        y, x = np.mgrid[0:H, 0:W]
        r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 1.414
        _VIG = (1 - strength * np.clip(r - 0.35, 0, 1) ** 1.5 * 1.6)[..., None].astype(np.float32)
    frame[:] = np.clip(frame.astype(np.float32) * _VIG, 0, 255).astype(np.uint8)
