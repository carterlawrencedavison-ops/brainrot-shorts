"""Voice (Kokoro), original synthesized music beds and SFX, mixing."""
import os, hashlib, math
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt

SR = 48000
_K = None
def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(os.path.join(os.environ.get('SHORTS_KOKORO', '/home/claude/tts'), 'kokoro-v1.0.onnx'), os.path.join(os.environ.get('SHORTS_KOKORO', '/home/claude/tts'), 'voices-v1.0.bin'))
    return _K

VOICE_MIX = (('am_puck', 0.6), ('am_michael', 0.4))
SPEED = 1.08

def tts(text, cache='/home/claude/cache_tts', speed=None):
    os.makedirs(cache, exist_ok=True)
    sp = speed or SPEED
    key = hashlib.md5((text + str(VOICE_MIX) + str(sp)).encode()).hexdigest()
    fn = f'{cache}/{key}.wav'
    if os.path.exists(fn):
        a, _ = sf.read(fn, dtype='float32'); return a
    k = kokoro()
    style = sum(k.get_voice_style(v) * w for v, w in VOICE_MIX)
    a, sr = k.create(text, voice=style, speed=sp, lang='en-us')
    a = resample_poly(a.astype(np.float64), SR, sr).astype(np.float32)
    # trim silence
    thr = 0.01
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx):
        a = a[max(0, idx[0] - int(0.03 * SR)): min(len(a), idx[-1] + int(0.08 * SR))]
    sf.write(fn, a, SR)
    return a

def voice_polish(a):
    """light presence EQ + gentle compression so it sounds like a mic'd creator voice."""
    sos_hp = butter(2, 80, 'hp', fs=SR, output='sos')
    a = sosfilt(sos_hp, a)
    # presence boost: add a bit of band 2.5-5k
    sos_b = butter(2, [2500, 5500], 'bp', fs=SR, output='sos')
    a = a + 0.25 * sosfilt(sos_b, a)
    # soft compression
    a = np.tanh(a * 1.6) / np.tanh(1.6)
    # tiny room
    ir_len = int(0.06 * SR)
    ir = np.exp(-np.linspace(0, 8, ir_len)) * np.random.default_rng(1).normal(0, 1, ir_len) * 0.015
    ir[0] = 1.0
    a = np.convolve(a, ir)[:len(a)]
    return a.astype(np.float32)

# ---------------------------------------------------------------- synthesis helpers
def env_ad(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    e = np.minimum(t / max(a, 1e-4), 1.0) * np.exp(-np.maximum(t - a, 0) / max(d, 1e-4))
    return e
def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'lp', fs=SR, output='sos'), x)
def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'hp', fs=SR, output='sos'), x)
def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'bp', fs=SR, output='sos'), x)
RNG = np.random.default_rng(7)
def noise(n):
    return RNG.normal(0, 1, n).astype(np.float32)

def kick(dur=0.35):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 45 + 110 * np.exp(-t * 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 9) + 0.3 * noise(n) * np.exp(-t * 200)) * 0.9
def snare(dur=0.25):
    n = int(dur * SR); t = np.arange(n) / SR
    return (bp(noise(n), 1200, 7000) * np.exp(-t * 18) * 0.6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25) * 0.4)
def clap(dur=0.25):
    n = int(dur * SR); t = np.arange(n) / SR
    e = np.zeros(n)
    for o in (0, 0.012, 0.024):
        k = int(o * SR); e[k:] += np.exp(-(t[:n - k]) * 60)
    e += np.exp(-t * 14) * 0.5
    return bp(noise(n), 900, 5000) * e * 0.5
def hat(dur=0.06, open_=False):
    n = int((0.25 if open_ else dur) * SR); t = np.arange(n) / SR
    return hp(noise(n), 7000) * np.exp(-t * (12 if open_ else 70)) * 0.25
def tone(freq, dur, kind='sine', vol=0.3, a=0.01, d=None):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == 'sine': w = np.sin(2 * np.pi * freq * t)
    elif kind == 'saw': w = 2 * ((t * freq) % 1) - 1
    elif kind == 'square': w = np.sign(np.sin(2 * np.pi * freq * t))
    elif kind == 'tri': w = 2 * np.abs(2 * ((t * freq) % 1) - 1) - 1
    elif kind == 'bell':
        w = np.sin(2 * np.pi * freq * t + 2.5 * np.exp(-t * 4) * np.sin(2 * np.pi * freq * 3.5 * t))
    e = env_ad(n, a, d if d else dur * 0.6)
    return w * e * vol
def place(buf, snd, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i + len(snd) <= 0: return
    j = min(len(buf), i + len(snd))
    s0 = max(0, -i)
    buf[max(0, i):j] += snd[s0:j - i] * g

NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)

def music(style, dur, bpm=None):
    n = int(dur * SR) + SR
    buf = np.zeros(n, np.float32)
    if style == 'trap':
        bpm = bpm or 140; beat = 60 / bpm
        prog = [(57, 60, 64), (53, 57, 60), (55, 59, 62), (52, 55, 59)]  # Am F G Em
        bar = beat * 4
        nb = int(dur / bar) + 1
        for b in range(nb):
            t0 = b * bar
            ch = prog[b % 4]
            # pad
            for m in ch:
                place(buf, lp(tone(NOTE(m), bar, 'saw', 0.05, 0.2, bar), 1800), t0)
            # bell melody
            mel = [ch[2] + 12, ch[1] + 12, ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[2] + 14, ch[1] + 12, ch[0] + 12]
            for i, m in enumerate(mel):
                place(buf, tone(NOTE(m), beat * 0.6, 'bell', 0.06, 0.003, 0.25), t0 + i * beat / 2)
            # 808
            place(buf, np.tanh(tone(NOTE(ch[0] - 24), beat * 1.6, 'sine', 0.6, 0.005, 0.6) * 2) * 0.35, t0)
            place(buf, np.tanh(tone(NOTE(ch[0] - 24), beat * 1.0, 'sine', 0.6, 0.005, 0.4) * 2) * 0.3, t0 + beat * 2.5)
            for k in (0, 2.5):
                place(buf, kick(), t0 + k * beat, 0.8)
            for k in (1, 3):
                place(buf, clap(), t0 + k * beat, 0.7)
            for k in range(16):
                place(buf, hat(), t0 + k * beat / 4, 0.6 if k % 2 == 0 else 0.35)
            if b % 2 == 1:
                for k in range(6):
                    place(buf, hat(), t0 + 3 * beat + k * beat / 6, 0.4)
    elif style == 'lofi':
        bpm = bpm or 82; beat = 60 / bpm; bar = beat * 4
        prog = [(62, 65, 69, 72), (60, 64, 67, 71), (57, 60, 64, 67), (59, 62, 65, 69)]
        nb = int(dur / bar) + 1
        for b in range(nb):
            t0 = b * bar; ch = prog[b % 4]
            for i, m in enumerate(ch):
                place(buf, lp(tone(NOTE(m), bar * 0.95, 'tri', 0.06, 0.02, bar * 0.5), 2500), t0 + i * 0.03)
            place(buf, tone(NOTE(ch[0] - 24), bar * 0.9, 'sine', 0.3, 0.01, 0.8), t0)
            for k in (0, 2.5):
                place(buf, kick(), t0 + k * beat + 0.01, 0.65)
            for k in (1, 3):
                place(buf, lp(snare(), 5000), t0 + k * beat + 0.02, 0.5)
            for k in range(8):
                sw = 0.035 if k % 2 else 0
                place(buf, hat(), t0 + k * beat / 2 + sw, 0.45)
        buf += lp(noise(n), 3000) * 0.006  # vinyl hiss
    elif style == 'xmas':
        bpm = bpm or 120; beat = 60 / bpm; bar = beat * 4
        prog = [(60, 64, 67), (65, 69, 72), (62, 65, 69), (67, 71, 74)]
        mel_bars = [[76, 76, 76, None, 76, 76, 76, None], [76, 79, 72, 74, 76, None, None, None],
                    [77, 77, 77, 77, 77, 76, 76, 76], [76, 74, 74, 76, 74, None, 79, None]]
        nb = int(dur / bar) + 1
        for b in range(nb):
            t0 = b * bar; ch = prog[b % 4]
            for m in ch:
                place(buf, lp(tone(NOTE(m), bar, 'tri', 0.04, 0.05, bar), 3000), t0)
            for i, m in enumerate(mel_bars[b % 4]):
                if m: place(buf, tone(NOTE(m), beat * 0.5, 'bell', 0.07, 0.002, 0.3), t0 + i * beat / 2)
            for k in range(4):
                place(buf, tone(NOTE(ch[0] - 24 + (7 if k % 2 else 0)), beat * 0.9, 'sine', 0.28, 0.005, 0.3), t0 + k * beat)
                place(buf, kick(), t0 + k * beat, 0.5 if k % 2 == 0 else 0)
            for k in (1, 3):
                place(buf, snare(), t0 + k * beat, 0.4)
            for k in range(8):  # sleigh bells
                place(buf, hp(noise(int(0.08 * SR)), 6000) * env_ad(int(0.08 * SR), 0.005, 0.04) * 0.25, t0 + k * beat / 2)
    elif style == 'party':  # muffled house beat (heard through walls) - caller filters
        bpm = bpm or 124; beat = 60 / bpm; bar = beat * 4
        nb = int(dur / bar) + 1
        for b in range(nb):
            t0 = b * bar
            for k in range(4):
                place(buf, kick(), t0 + k * beat, 1.0)
                place(buf, hat(open_=True), t0 + k * beat + beat / 2, 0.5)
                place(buf, np.tanh(tone(NOTE(40 + (b % 2) * 3), beat * 0.45, 'saw', 0.4, 0.005, 0.15) * 2) * 0.25, t0 + k * beat + beat / 2)
            for k in (1, 3): place(buf, clap(), t0 + k * beat, 0.7)
    return buf[:int(dur * SR)]

# ---------------------------------------------------------------- SFX
def sfx(name):
    if name == 'whoosh':
        n = int(0.35 * SR); t = np.arange(n) / SR
        e = np.sin(np.pi * t / 0.35) ** 2
        return bp(noise(n), 400, 4000) * e * 0.25
    if name == 'boom':
        n = int(1.4 * SR); t = np.arange(n) / SR
        f = 30 + 70 * np.exp(-t * 6)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
        return np.tanh(s * 3) * 0.55 + lp(noise(n), 300) * np.exp(-t * 5) * 0.2
    if name == 'thud':  # basketball bounce
        n = int(0.22 * SR); t = np.arange(n) / SR
        f = 70 + 90 * np.exp(-t * 40)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) + lp(noise(n), 900) * np.exp(-t * 80) * 0.6) * 0.55
    if name == 'huss':  # breathy exhale
        n = int(0.32 * SR); t = np.arange(n) / SR
        e = np.minimum(t / 0.03, 1) * np.exp(-t * 9)
        return bp(noise(n), 700, 3500) * e * 0.22
    if name == 'ding':
        return tone(NOTE(88), 0.6, 'bell', 0.25, 0.002, 0.3) + tone(NOTE(95), 0.6, 'bell', 0.12, 0.002, 0.25)
    if name == 'notif':
        a = tone(NOTE(84), 0.12, 'sine', 0.25, 0.002, 0.08); b = tone(NOTE(91), 0.25, 'sine', 0.25, 0.002, 0.15)
        return np.concatenate([a, b])
    if name == 'buzz':
        n = int(0.5 * SR); t = np.arange(n) / SR
        return lp(np.sign(np.sin(2 * np.pi * 150 * t)) * ((t * 6) % 1 < 0.6), 600) * 0.12
    if name == 'cheer':
        n = int(2.8 * SR); t = np.arange(n) / SR
        e = np.minimum(t / 0.3, 1) * np.exp(-np.maximum(t - 1.2, 0) * 1.8)
        x = bp(noise(n), 500, 3000) * e * 0.35
        for k in range(30):
            f0 = RNG.uniform(300, 900); st = RNG.uniform(0, 1.2)
            place_n = int(st * SR); ln = int(0.4 * SR)
            tt = np.arange(ln) / SR
            v = np.sin(2 * np.pi * (f0 + 200 * np.sin(tt * 8)) * tt) * env_ad(ln, 0.05, 0.2) * 0.03
            x[place_n:place_n + ln] += v[:max(0, min(ln, n - place_n))]
        return x
    if name == 'power_down':
        n = int(1.3 * SR); t = np.arange(n) / SR
        f = 400 * np.exp(-t * 2.5) + 30
        s = 2 * ((np.cumsum(f) / SR) % 1) - 1
        return lp(s, 1200) * np.exp(-t * 1.5) * 0.3 + sfx('boom')[:n] * 0.5
    if name == 'scratch':
        n = int(0.45 * SR); t = np.arange(n) / SR
        f = 900 + 700 * np.sin(t * 40)
        return bp(noise(n), 600, 3000) * np.abs(np.sin(t * 22)) * 0.35 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.05 * np.exp(-t * 4)
    if name == 'bong':  # big church bell
        return sum(tone(f, 2.6, 'sine', v, .003, dd) for f, v, dd in ((98, .30, 1.3), (196, .26, 1.0), (233, .16, .8), (294, .14, .6), (392, .14, .5), (523, .07, .3), (660, .05, .2)))
    if name == 'beep':  # contactless card reader
        n = int(0.16 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * 1960 * t) * np.minimum(1, np.minimum(t, 0.16 - t) / 0.006) * 0.3
    if name == 'pop':
        n = int(0.12 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * (500 + 900 * np.exp(-t * 60)) * t) * np.exp(-t * 40) * 0.3
    if name == 'cash':
        return np.concatenate([tone(NOTE(96), 0.08, 'bell', 0.2, 0.001, 0.06), tone(NOTE(100), 0.5, 'bell', 0.22, 0.001, 0.3)])
    if name == 'sad_trombone':
        out = []
        for m, d in ((55, 0.4), (54, 0.4), (53, 0.4), (52, 1.1)):
            n = int(d * SR); t = np.arange(n) / SR
            vib = 1 + (0.012 * np.sin(2 * np.pi * 6 * t) if d > 1 else 0)
            out.append(lp(2 * ((NOTE(m) * vib * t) % 1) - 1, 1500) * env_ad(n, 0.03, d) * 0.18)
        return np.concatenate(out)
    if name == 'riser':
        n = int(1.5 * SR); t = np.arange(n) / SR
        return hp(noise(n), 2000) * (t / 1.5) ** 2 * 0.25
    if name == 'door':
        return lp(noise(int(0.3 * SR)), 400) * env_ad(int(0.3 * SR), 0.005, 0.08) * 0.8
    if name == 'snap':
        return hp(noise(int(0.05 * SR)), 2000) * env_ad(int(0.05 * SR), 0.001, 0.01) * 0.6
    raise KeyError(name)

def sax(dur, level=1.0, root=50):
    """Original moody 'saxophone-ish' phrase (minor, breathy). level 0..1 scales volume+brightness."""
    notes = [(root, 0.9), (root + 3, 0.45), (root + 5, 0.45), (root + 7, 1.2), (root + 5, 0.6), (root + 3, 0.6), (root, 1.4)]
    out = np.zeros(int(dur * SR) + SR, np.float32)
    t0 = 0.0
    while t0 < dur:
        for m, d in notes:
            n = int(d * SR); t = np.arange(n) / SR
            f = NOTE(m) * (1 + 0.008 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(t / 0.3, 1))
            ph = np.cumsum(f) / SR
            w = 2 * (ph % 1) - 1
            w = w + 0.5 * np.sign(np.sin(2 * np.pi * ph))
            s = lp(w, 900 + 1800 * level) * env_ad(n, 0.06, d * 1.2)
            s += bp(noise(n), 1500, 4000) * env_ad(n, 0.02, 0.15) * 0.08
            place(out, s * 0.22 * (0.25 + 0.75 * level), t0)
            t0 += d
            if t0 >= dur: break
    return out[:int(dur * SR)]

def normalize_mix(x, peak=0.95):
    x = np.tanh(x * 1.1)
    m = np.max(np.abs(x)) + 1e-9
    return (x / m * peak).astype(np.float32)
