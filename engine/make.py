import math
"""Build a short: TTS -> timeline -> render frames -> mix audio -> mux.
usage: python make.py v1 [--preview t1,t2,...] [--fps 30]"""
import sys, os, re, math, importlib, subprocess, time
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
import audio as A
import ui
from gl3d import Renderer, W, H
from PIL import Image

FPS = 30
OUT = os.environ.get('SHORTS_OUT', '/home/claude/out')

import cv2 as _cv2
_LUT = None
def grade(img):
    """Punchier look: gentle S-curve contrast + 14% saturation, done with cv2 LUT/HSV on uint8."""
    global _LUT
    if _LUT is None:
        x = np.arange(256) / 255.0
        y = x + 0.35 * (x * x * (3 - 2 * x) - x)
        _LUT = np.clip(y * 255, 0, 255).astype(np.uint8)
    out = _cv2.LUT(np.ascontiguousarray(img), _LUT)
    hsv = _cv2.cvtColor(out, _cv2.COLOR_RGB2HSV)
    hsv[..., 1] = _cv2.multiply(hsv[..., 1], 1.14)
    return _cv2.cvtColor(hsv, _cv2.COLOR_HSV2RGB)

def chunks_for(text, max_words=3):
    words = text.split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= max_words or re.search(r'[.,!?…:;]$', w):
            out.append(' '.join(cur)); cur = []
    if cur: out.append(' '.join(cur))
    return out

def weight(chunk):
    w = len(re.sub(r'[^A-Za-z0-9]', '', chunk)) + 3
    if re.search(r'[.!?…]$', chunk): w += 9
    elif re.search(r'[,:;]$', chunk): w += 5
    return w

def build_timeline(mod):
    shots = mod.SHOTS
    t = 0.0
    tl = []
    expressive = getattr(mod, 'EXPRESSIVE', False)
    fix = getattr(mod, 'CAP_FIX', {})
    for i, s in enumerate(shots):
        marks = None
        if s.get('say') and expressive:
            import voice2 as V
            V.set_profile(getattr(mod, 'VOICE', 'classic'))
            v, marks = V.speak(s['say'], seed=i + getattr(mod, 'SEED', 0))
            v = V.mic_chain(v)
        else:
            v = A.voice_polish(A.tts(s['say'])) if s.get('say') else np.zeros(1, np.float32)
        vlen = len(v) / A.SR if s.get('say') else 0.0
        pre = s.get('pre', 0.08)
        d = pre + vlen + s.get('pad', 0.32)
        d = max(d, s.get('min', 0.0))
        cap = s.get('cap', s.get('say', ''))
        caps = []
        if marks:
            for m0, m1, txt in marks:
                for k_, r_ in fix.items(): txt = txt.replace(k_, r_)
                ch = chunks_for(txt, s.get('cw', getattr(mod, 'CAPTION_WORDS', 3)))
                ws = [weight(c) for c in ch]; tot = sum(ws); acc = 0.0
                for c, w_ in zip(ch, ws):
                    c0 = pre + m0 + (m1 - m0) * acc / tot
                    acc += w_
                    caps.append((c0, pre + m0 + (m1 - m0) * acc / tot, c))
        elif cap:
            ch = chunks_for(cap, s.get('cw', getattr(mod, 'CAPTION_WORDS', 3)))
            ws = [weight(c) for c in ch]; tot = sum(ws)
            acc = 0.0
            for c, w_ in zip(ch, ws):
                c0 = pre + vlen * acc / tot
                acc += w_
                c1 = pre + vlen * acc / tot
                caps.append((c0, c1, c))
        tl.append(dict(shot=s, start=t, dur=d, voice=v, vstart=t + pre, vlen=vlen, caps=caps, idx=i))
        t += d
    return tl, t

def render(mod, tl, total, preview=None, out_name=None):
    R = Renderer()
    hl = '|'.join(getattr(mod, 'HIGHLIGHT', []))
    nframes = int(math.ceil(total * FPS))
    G = dict(total=total)
    times = [float(x) for x in preview] if preview else None
    os.makedirs(OUT, exist_ok=True)
    proc = None
    if not times:
        tmp = f'{OUT}/{out_name}.video.tmp.mp4'
        proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                                 '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                                 '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    frames = [int(x * FPS) for x in times] if times else range(nframes)
    t0 = time.time()
    for fi in frames:
        gt = fi / FPS
        seg = tl[-1]
        for s in tl:
            if s['start'] <= gt < s['start'] + s['dur']:
                seg = s; break
        lt = gt - seg['start']; d = seg['dur']
        G['gt'] = gt; G['seg'] = seg
        try:
            import choices as _ch; _ch.G_REF = G
        except Exception: pass
        r = seg['shot']['fn'](lt, d, G)
        cam = dict(r['cam'])
        # punch-in at each cut
        cam['fov'] = cam.get('fov', 50) * (1 + 0.07 * (1 - ui_eout(lt / 0.28)))
        # gentle handheld drift (newer videos opt in with HANDHELD = True)
        if getattr(mod, 'HANDHELD', False) and not r.get('locked'):
            hx = 0.05 * math.sin(gt * 0.9) + 0.03 * math.sin(gt * 2.3 + 1.0)
            hy = 0.04 * math.sin(gt * 1.3 + 2.0)
            cam['eye'] = (cam['eye'][0] + hx, cam['eye'][1] + hy, cam['eye'][2])
        sh = r.get('shake', 0.0)
        if sh:
            rng = np.random.default_rng(fi)
            o = rng.normal(0, sh, 3)
            cam['eye'] = tuple(np.array(cam['eye']) + o)
            cam['target'] = tuple(np.array(cam['target']) + o * 0.6)
        img = R.render(r['items'], cam, r['env']).copy()
        if r.get('vhs'):
            import lib2; lib2.vhs(img, gt, r['vhs'])
        if getattr(mod, 'GRADE', False):
            img = grade(img)
        if r.get('vig', 0.3): ui.vignette(img, r.get('vig', 0.3))
        for ov in r.get('ov', []):
            im, cx, cy = ov[0], ov[1], ov[2]
            al = ov[3] if len(ov) > 3 else 1.0
            sc = ov[4] if len(ov) > 4 else 1.0
            ui.comp(img, im, cx, cy, al, sc)
        # hook title (top) during first seconds
        hook = getattr(mod, 'HOOK', None)
        if hook and gt < 3.6:
            a = min(1, gt / 0.15) * (1 - max(0, (gt - 3.3) / 0.3))
            ui.comp(img, ui.stamp(hook, bg=getattr(mod, 'HOOK_BG', (230, 40, 40)), size=62, rot=-2), W / 2, 330, a, 1 + 0.15 * (1 - ui_eout(gt / 0.25)))
        # captions
        if not r.get('nocap'):
            for c0, c1, c in seg['caps']:
                if c0 <= lt < c1 + 0.05:
                    pop = 1 + 0.18 * (1 - ui_eout((lt - c0) / 0.12))
                    ui.comp(img, ui.caption_img(c, hl), W / 2, r.get('cap_y', 1180), 1.0, pop)
                    break
        if r.get('flash'): ui.flash(img, r['flash'], r.get('flash_col', (255, 255, 255)))
        if times:
            Image.fromarray(img).save(f'{OUT}/prev_{out_name}_{gt:05.2f}.jpg', quality=90)
        else:
            proc.stdin.write(img.tobytes())
        if not times and fi % 150 == 0:
            print(f'{out_name}: frame {fi}/{nframes}  {time.time()-t0:.0f}s', flush=True)
    if proc:
        proc.stdin.close(); rc = proc.wait()
        if rc != 0: raise SystemExit('ffmpeg failed')
        return tmp

def ui_eout(x):
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3

def mix(mod, tl, total):
    n = int((total + 0.5) * A.SR)
    voice = np.zeros(n, np.float32); fx = np.zeros(n, np.float32)
    for s in tl:
        if s['vlen'] > 0: A.place(voice, s['voice'], s['vstart'])
        sh = s['shot']
        evs = sh.get('sfx', [])
        if callable(evs): evs = evs(s['dur'], s['vlen'])
        for ev in evs:
            tt, name = ev[0], ev[1]; g = ev[2] if len(ev) > 2 else 1.0
            if isinstance(tt, str):
                if tt.startswith('end'): tt = s['dur'] + float(tt[3:] or 0)
                elif tt.startswith('v'): tt = (s['vstart'] - s['start']) + float(tt[1:] or 0)
            snd = A.sfx(name) if isinstance(name, str) else name
            A.place(fx, snd, s['start'] + tt, g)
        if sh.get('sax'):
            A.place(fx, A.sax(s['dur'] + 0.4, sh['sax']), s['start'], 0.9)
    # music bed with ducking + per-shot gain
    style = getattr(mod, 'MUSIC', 'trap')
    mus = A.music(style, total + 0.5, getattr(mod, 'BPM', None))
    mus = np.pad(mus, (0, max(0, n - len(mus))))[:n]
    gain = np.ones(n, np.float32) * getattr(mod, 'MUSIC_GAIN', 0.22)
    for s in tl:
        g = s['shot'].get('music', 1.0)
        a, b = int(s['start'] * A.SR), int((s['start'] + s['dur']) * A.SR)
        gain[a:b] *= g
        if s['shot'].get('muffle'):
            seg = A.lp(mus[a:b], 350) * 1.8
            mus[a:b] = seg
    # smooth gain
    k = int(0.08 * A.SR)
    gain = np.convolve(gain, np.ones(k) / k, mode='same')
    env = np.convolve(np.abs(voice), np.ones(int(0.15 * A.SR)) / int(0.15 * A.SR), mode='same')
    duck = 1 - 0.45 * np.clip(env / 0.05, 0, 1)
    out = voice * 1.0 + mus * gain * duck + fx * 0.9
    out = A.normalize_mix(out, 0.92)
    return out

def main():
    name = sys.argv[1]
    mod = importlib.import_module(name)
    tl, total = build_timeline(mod)
    print(f'{name}: {len(tl)} shots, {total:.1f}s')
    if '--preview' in sys.argv:
        ts = sys.argv[sys.argv.index('--preview') + 1].split(',')
        if ts == ['auto']:
            ts = [f"{s['start'] + s['dur'] * 0.6:.2f}" for s in tl]
        render(mod, tl, total, preview=ts, out_name=name)
        return
    if '--timeline' in sys.argv:
        for s in tl: print(f"{s['idx']:2d} {s['start']:6.2f} {s['dur']:5.2f}  {s['shot'].get('say','')[:70]}")
        return
    vid = render(mod, tl, total, out_name=name)
    au = mix(mod, tl, total)
    wav = f'{OUT}/{name}.wav'
    sf.write(wav, au, A.SR)
    final = f'{OUT}/{mod.OUTFILE}'
    tmp = final.replace('.mp4', '.tmp.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, final)
    os.remove(vid)
    print('DONE', final, f'{total:.1f}s')

if __name__ == '__main__':
    main()
