"""Expressive narrator: per-phrase delivery styles on top of Kokoro.
Each phrase is synthesized separately, then Praat (PSOLA) reshapes its pitch:
- widens the pitch range (kills the flat TTS monotone)
- shifts the register per emotion (hype = higher, deadpan/dramatic = lower)
- adds rising tails for questions and falling tails for punchlines
Pauses, speed, loudness and a soft mic chain are varied per phrase."""
import os, hashlib, re
import numpy as np, soundfile as sf
import parselmouth
from parselmouth.praat import call
from scipy.signal import resample_poly
import audio as A

SR = A.SR
CACHE = os.environ.get('SHORTS_CACHE', '/home/claude/cache_tts2')

# style: speed, semitone shift, pitch-range factor, gain dB, tail ('rise'|'fall'|None), pause after (s)
STYLES = {
    'n':       dict(sp=1.06, st=0.0,  rng=1.4, db=0.0,  tail=None,   pause=0.16),   # normal storytelling
    'up':      dict(sp=1.10, st=1.2,  rng=1.6, db=1.0,  tail=None,   pause=0.12),   # upbeat / excited
    'hype':    dict(sp=1.14, st=2.4,  rng=1.8, db=2.5,  tail=None,   pause=0.10),   # shouting-ish excitement
    'q':       dict(sp=1.06, st=0.6,  rng=1.6,  db=0.5,  tail='rise', pause=0.20),   # question
    'flat':    dict(sp=0.98, st=-1.6, rng=0.75, db=-1.0, tail='fall', pause=0.28),   # deadpan
    'drama':   dict(sp=0.90, st=-2.0, rng=1.35, db=0.0,  tail='fall', pause=0.34),   # trailer / dramatic
    'whisper': dict(sp=0.96, st=-0.8, rng=1.1,  db=-7.0, tail=None,   pause=0.22),   # hushed
    'fast':    dict(sp=1.22, st=0.6,  rng=1.5,  db=0.5,  tail=None,   pause=0.06),   # rattled-off aside
    'punch':   dict(sp=1.0,  st=-0.6, rng=1.5,  db=1.5,  tail='fall', pause=0.30),   # punchline landing
    'sad':     dict(sp=0.92, st=-1.8, rng=0.9,  db=-2.0, tail='fall', pause=0.30),
}

# voice profile (overridable per video): mix, global semitone lift, range/speed/pause multipliers
PROFILES = {
    'classic': dict(mix=(('am_puck', 0.6), ('am_michael', 0.4)), st=0.0, rng=1.0, sp=1.0, pause=1.0, bright=0.0),
    'northern': dict(mix=(('am_puck', 1.0),), st=0.0, rng=1.0, sp=1.0, pause=0.9, bright=0.0, engine='piper'),
    'happy':   dict(mix=(('am_fenrir', 0.4), ('am_puck', 0.35), ('am_eric', 0.25)), st=1.8, rng=1.18, sp=1.05, pause=0.85, bright=1.0),
}
PROFILE = dict(PROFILES['classic'])

def set_profile(name):
    PROFILE.clear(); PROFILE.update(PROFILES[name])
    A.VOICE_MIX = PROFILE['mix']

def _kokoro(text, speed):
    k = A.kokoro()
    style = sum(k.get_voice_style(v) * w for v, w in A.VOICE_MIX)
    a, sr = k.create(text, voice=style, speed=speed, lang='en-us')
    return a.astype(np.float64), sr

def _trim(a, sr, thr=0.008):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx): return a
    return a[max(0, idx[0] - int(0.02 * sr)): min(len(a), idx[-1] + int(0.06 * sr))]

def reshape_pitch(a, sr, st=0.0, rng=1.5, tail=None, seed=0):
    snd = parselmouth.Sound(a, sampling_frequency=sr)
    man = call(snd, 'To Manipulation', 0.01, 70, 300)
    tier = call(man, 'Extract pitch tier')
    n = call(tier, 'Get number of points')
    if n < 3:
        return a
    ts = np.array([call(tier, 'Get time from index', i + 1) for i in range(n)])
    fs = np.array([call(tier, 'Get value at index', i + 1) for i in range(n)])
    lf = np.log2(fs)
    centre = np.median(lf)
    rnd = np.random.default_rng(seed)
    shift = (st + rnd.uniform(-0.35, 0.35)) / 12.0
    new = centre + (lf - centre) * rng + shift
    dur = snd.duration
    if tail:
        k = np.clip((ts - (dur - 0.45)) / 0.45, 0, 1)
        new += (k ** 1.5) * (4.0 / 12 if tail == 'rise' else -2.5 / 12)
    # gentle declination across a phrase (natural speech drifts down)
    new += -0.8 / 12 * (ts / max(dur, 0.1))
    new = np.clip(new, np.log2(60), np.log2(380))
    call(tier, 'Remove points between', 0, dur)
    for t, f in zip(ts, 2 ** new):
        call(tier, 'Add point', float(t), float(f))
    call([man, tier], 'Replace pitch tier')
    out = call(man, 'Get resynthesis (overlap-add)')
    return out.values[0].astype(np.float64)

def breath(n_sec=0.22, level=0.018):
    n = int(n_sec * SR)
    t = np.linspace(0, 1, n)
    env = np.sin(np.pi * t) ** 1.5
    return (A.bp(A.noise(n), 500, 2500) * env * level).astype(np.float32)

_PIPER = {}
PIPER_DIR = os.path.join(os.environ.get('SHORTS_TTS', '/home/claude/tts/sherpa'), 'vits-piper-en_GB-northern_english_male-medium/')
PIPER_SPEED = dict(n=1.0, up=1.04, hype=1.1, q=1.0, flat=0.94, drama=0.9, whisper=0.92, fast=1.2, punch=1.05, sad=0.9)
PIPER_NOISE = dict(n=(0.667, 0.8), up=(0.75, 0.9), hype=(0.8, 0.95), q=(0.72, 0.85), flat=(0.55, 0.7), drama=(0.6, 0.75),
                   whisper=(0.6, 0.7), fast=(0.7, 0.8), punch=(0.75, 0.9), sad=(0.55, 0.7))

def _piper(text, style, seed):
    import sherpa_onnx
    ns = PIPER_NOISE.get(style, (0.667, 0.8))
    if ns not in _PIPER:
        cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(
            model=PIPER_DIR + 'en_GB-northern_english_male-medium.onnx', tokens=PIPER_DIR + 'tokens.txt', data_dir=PIPER_DIR + 'espeak-ng-data',
            noise_scale=ns[0], noise_scale_w=ns[1], length_scale=1.0), num_threads=2))
        _PIPER[ns] = sherpa_onnx.OfflineTts(cfg)
    rnd = np.random.default_rng(seed)
    g = _PIPER[ns].generate(text, sid=0, speed=PIPER_SPEED.get(style, 1.0) * rnd.uniform(0.97, 1.03))
    return np.array(g.samples, dtype=np.float32), g.sample_rate

def phrase(text, style='n', seed=0):
    s = STYLES[style]
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.md5(f'{text}|{style}|{seed}|{A.VOICE_MIX}|{sorted(PROFILE.items())}|v4'.encode()).hexdigest()
    fn = f'{CACHE}/{key}.wav'
    if os.path.exists(fn):
        a, _ = sf.read(fn, dtype='float32'); return a
    rnd = np.random.default_rng(seed)
    if PROFILE.get('engine') == 'piper':
        a, sr = _piper(text, style, seed)       # natural voice: no pitch reshaping at all
        a = _trim(a, sr)
    else:
        a, sr = _kokoro(text, s['sp'] * PROFILE['sp'] * rnd.uniform(0.97, 1.03))
        a = _trim(a, sr)
        a = reshape_pitch(a, sr, s['st'] + PROFILE['st'], s['rng'] * PROFILE['rng'], s['tail'], seed)
    from math import gcd
    g_ = gcd(SR, sr); a = resample_poly(a, SR // g_, sr // g_)
    a = a / (np.max(np.abs(a)) + 1e-9) * 0.8 * 10 ** (s['db'] / 20)
    if style == 'whisper':
        a = A.hp(a, 300) * 0.9 + A.bp(A.noise(len(a)), 1500, 6000) * np.abs(a).mean() * 0.25
    a = a.astype(np.float32)
    sf.write(fn, a, SR)
    return a

def parse(line):
    """'[hype] text [flat] more text | [n] ...' -> list of (style, text). '|' = extra beat."""
    segs = []
    for part in re.split(r'(\[[a-z]+\])', line):
        part = part.strip()
        if not part: continue
        m = re.fullmatch(r'\[([a-z]+)\]', part)
        if m:
            segs.append([m.group(1), '']); continue
        if not segs: segs.append(['n', ''])
        segs[-1][1] += (' ' if segs[-1][1] else '') + part
    return [(s, t) for s, t in segs if t]

def speak(line, seed=0):
    """Returns (audio float32, segments[(t0, t1, text)]) for caption timing."""
    out = []
    marks = []
    t = 0.0
    for i, (st, text) in enumerate(parse(line)):
        pause_extra = 0.0
        if text.endswith('|'):
            text = text[:-1].strip(); pause_extra = 0.35
        a = phrase(text, st, seed * 31 + i)
        if i > 0 and len(a) / SR > 1.6 and st not in ('whisper', 'fast') and (seed + i) % 3 == 0:
            b = breath()
            out.append(b); t += len(b) / SR
        out.append(a)
        marks.append((t, t + len(a) / SR, text))
        t += len(a) / SR
        p = STYLES[st]['pause'] * PROFILE['pause'] + pause_extra
        out.append(np.zeros(int(p * SR), np.float32)); t += p
    audio = np.concatenate(out) if out else np.zeros(1, np.float32)
    # drop the final pause (shot padding handles it)
    last = STYLES[parse(line)[-1][0]]['pause'] if parse(line) else 0
    audio = audio[:max(1, len(audio) - int(last * SR))]
    return audio, marks

def mic_chain(a):
    sos_hp = A.butter(2, 85, 'hp', fs=SR, output='sos')
    a = A.sosfilt(sos_hp, a)
    low = A.sosfilt(A.butter(2, [120, 300], 'bp', fs=SR, output='sos'), a)
    pres = A.sosfilt(A.butter(2, [2500, 5500], 'bp', fs=SR, output='sos'), a)
    a = a + 0.18 * low + (0.22 + 0.16 * PROFILE['bright']) * pres
    # simple RMS compressor
    env = np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, mode='same')) + 1e-6
    gain = np.minimum(1.0, (0.12 / env) ** 0.45)
    a = a * gain
    if PROFILE.get('engine') != 'piper':
        a = np.tanh(a * 2.2) / np.tanh(2.2)
    ir_len = int(0.05 * SR)
    ir = np.exp(-np.linspace(0, 9, ir_len)) * np.random.default_rng(1).normal(0, 1, ir_len) * 0.012
    ir[0] = 1.0
    a = np.convolve(a, ir)[:len(a)]
    return (a / (np.max(np.abs(a)) + 1e-9) * 0.85).astype(np.float32)
