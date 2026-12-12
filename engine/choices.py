"""'Choose your path' overlays: question card with A/B buttons and countdown, result banners, poll bars."""
import functools, math
from PIL import Image, ImageDraw
import ui

G_REF = {}
A_COL = (232, 60, 70)
B_COL = (50, 120, 235)

def _wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

@functools.lru_cache(maxsize=64)
def choice_card(question, a, b, count=None, pick=None):
    """count: 3/2/1 countdown number or None. pick: 'A'/'B' to highlight."""
    w, h = 960, 1120
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    OY = 50
    d.rounded_rectangle((0, OY, w, OY + 330), 40, fill=(20, 20, 30, 235), outline=(255, 210, 60, 255), width=8)
    d.rounded_rectangle((330, OY - 40, 630, OY + 40), 26, fill=(255, 210, 60, 255))
    d.text((480, OY), 'YOU CHOOSE', font=ui.font(40), fill=(20, 20, 30), anchor='mm')
    f = ui.font(56)
    lines = _wrap(d, question.upper(), f, w - 100)
    y0 = OY + 175 - (len(lines) - 1) * 34
    for i, ln in enumerate(lines):
        d.text((w / 2, y0 + i * 68), ln, font=f, fill=(255, 255, 255), anchor='mm')
    for i, (letter, txt, col) in enumerate((('A', a, A_COL), ('B', b, B_COL))):
        y = OY + 380 + i * 250
        dim = pick is not None and pick != letter
        c = tuple(int(v * (0.35 if dim else 1)) for v in col)
        ow = 12 if pick == letter else 6
        d.rounded_rectangle((20, y, w - 20, y + 210), 36, fill=c + (255,), outline=(255, 255, 255, 255), width=ow)
        d.ellipse((50, y + 35, 190, y + 175), fill=(255, 255, 255, 255))
        d.text((120, y + 105), letter, font=ui.font(96), fill=c, anchor='mm')
        ft = ui.font(54)
        tl = _wrap(d, txt.upper(), ft, w - 280)
        ty = y + 105 - (len(tl) - 1) * 32
        for j, ln in enumerate(tl):
            d.text((230, ty + j * 64), ln, font=ft, fill=(255, 255, 255), anchor='lm')
    img = ui.drop_shadow(img)
    if count:
        big = Image.new('RGBA', img.size, (0, 0, 0, 0))
        bd = ImageDraw.Draw(big)
        cx, cy = img.size[0] // 2, OY + 950
        bd.ellipse((cx - 90, cy - 90, cx + 90, cy + 90), fill=(255, 210, 60, 255), outline=(20, 20, 30, 255), width=8)
        bd.text((cx, cy), str(count), font=ui.font(120), fill=(20, 20, 30), anchor='mm')
        img = Image.alpha_composite(img, big)
    return img

def choice_ov(t, d, question, a, b, t_count=0.45, t_pick=None, pick=None, y=760, step=0.6):
    """Overlay tuple for a choice shot: card slides in, countdown 3-2-1 from t_count*d, optional highlight."""
    seg = G_REF.get('seg') if G_REF else None
    if seg is not None:  # sync the 3-2-1 to the moment the narrator says "three"
        for c0, c1, txt in seg.get('caps', []):
            if 'three' in txt.lower():
                t_count = c0 / d
                words = len(txt.split())
                step = max(0.3, min(0.6, (c1 - c0) / max(3, words)))
                break
    k = min(1, t / 0.35)
    sc = 0.6 + 0.4 * (1 - (1 - k) ** 3)
    cnt = None
    tc = t - t_count * d
    if 0 <= tc < 3 * step:
        cnt = 3 - int(tc / step)
    pk = pick if (t_pick is not None and t >= t_pick * d) else None
    return (choice_card(question, a, b, cnt, pk), 540, y, min(1, t / 0.15), sc * 0.9)

@functools.lru_cache(maxsize=16)
def result_banner(letter, text):
    col = A_COL if letter == 'A' else B_COL
    w, h = 960, 190
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w, h), 40, fill=col + (255,), outline=(255, 255, 255, 255), width=8)
    d.ellipse((24, 25, 164, 165), fill=(255, 255, 255, 255))
    d.text((94, 95), letter, font=ui.font(96), fill=col, anchor='mm')
    f = ui.font(54)
    tl = _wrap(d, text.upper(), f, w - 230)
    ty = 95 - (len(tl) - 1) * 32
    for j, ln in enumerate(tl):
        d.text((200, ty + j * 64), ln, font=f, fill=(255, 255, 255), anchor='lm')
    return ui.drop_shadow(img)

def banner_ov(t, letter, text, y=330):
    k = min(1, t / 0.3)
    x = 540 + (1 - (1 - (1 - k) ** 3)) * (-1100 if letter == 'A' else 1100)
    return (result_banner(letter, text), int(x), y)

@functools.lru_cache(maxsize=32)
def poll(pa, pb, label='WHAT EVERYONE PICKED'):
    w, h = 960, 430
    img = ui.rounded(w, h, 40, (20, 20, 30, 240), (255, 255, 255, 255), 6)
    d = ImageDraw.Draw(img)
    d.text((w / 2, 60), label, font=ui.font(48), fill=(255, 210, 60), anchor='mm')
    for i, (letter, pct, col) in enumerate((('A', pa, A_COL), ('B', pb, B_COL))):
        y = 130 + i * 140
        d.rounded_rectangle((40, y, w - 40, y + 110), 30, fill=(60, 60, 75))
        if pct > 0:
            d.rounded_rectangle((40, y, 40 + max(60, int((w - 80) * pct / 100)), y + 110), 30, fill=col)
        d.text((90, y + 55), letter, font=ui.font(70), fill=(255, 255, 255), anchor='mm')
        d.text((w - 80, y + 55), f'{pct}%', font=ui.font(64), fill=(255, 255, 255), anchor='rm')
    return ui.drop_shadow(img)

def poll_ov(t, d, pa, pb, t0=0.0, y=700):
    k = min(1, max(0, (t - t0 * d) / 1.0))
    e = 1 - (1 - k) ** 3
    return (poll(int(pa * e), int(pb * e)), 540, y)
