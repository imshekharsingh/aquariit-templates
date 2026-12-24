"""Real recordings under a voice: every sound is a CC0 clip (FSD50K / Freesound, public domain), cut from a named moment and placed on a visible action.
A snd_*.py lists CLIPS {freesound number: 'dev' or 'eval'} and CUES [dict(at=s, clip=n, t0=s, dur=s, db=level, pitch=1, hp=Hz, lp=Hz)] and calls make().
db is the peak of that take compared with full scale before the final loudness step. ROOM is a quiet real room under everything, about 30 dB below the voice.
Rules (24 Dec 2026): one sound per visible action, no synth pads or chimes, effects drop 6 dB while the voice speaks, near silence before the key moment, no take twice in a row."""
import os, subprocess, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt, sosfiltfilt

SR = 48000
CACHE = os.environ.get('REAL_SOUNDS', os.path.expanduser('~/.cache/cc0-fsd50k'))
URL = 'https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/{}/{}.wav'


def load(clip, part):
    path = f'{CACHE}/{clip}.wav'
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(['curl', '-fsSL', '--retry', '6', '--retry-delay', '5', '--retry-all-errors', '-m', '90', '-o', path + '.part', URL.format(part, clip)], check=True)
        os.replace(path + '.part', path)
    rate, x = wavfile.read(path)
    x = x.astype(float) / (32768 if x.dtype == np.int16 else np.abs(x).max() + 1e-9)
    x = x if x.ndim == 1 else x.mean(1)
    g = np.gcd(rate, SR)
    return resample_poly(x, SR // g, rate // g)


def take(x, c):
    a = int(c.get('t0', 0) * SR); p = c.get('pitch', 1.)
    y = x[a:a + int(c['dur'] * p * SR)].copy()
    if p != 1.: y = np.interp(np.arange(0, len(y) - 1, p), np.arange(len(y)), y)
    if c.get('hp'): y = sosfilt(butter(2, c['hp'], 'high', fs=SR, output='sos'), y)
    if c.get('lp'): y = sosfilt(butter(2, c['lp'], 'low', fs=SR, output='sos'), y)
    i, o = int(c.get('fin', .002) * SR), int(c.get('fout', min(.12, c['dur'] * .4)) * SR)
    y[:i] *= np.linspace(0, 1, i); y[-o:] *= np.linspace(1, 0, o) ** 2
    return y / (np.abs(y).max() + 1e-9) * 10 ** (c['db'] / 20)


def make(narration, out, seconds, clips, cues, room, quiet=()):
    "quiet: (from, to) spans in which the room itself almost stops"
    rate, v = wavfile.read(narration)
    assert rate == SR, f'narration is {rate} Hz, not {SR}'
    v = v.astype(float) / 32768; v = v if v.ndim == 1 else v.mean(1)
    n = int(seconds * SR); voice = np.zeros(n); voice[:min(n, len(v))] = v[:n]
    X = {k: load(k, p) for k, p in clips.items()}; fx = np.zeros(n); last = None
    for c in sorted(cues, key=lambda c: c['at']):
        if (c['clip'], c.get('t0', 0)) == last: sys.exit(f'same take twice in a row at {c["at"]} s')
        last = (c['clip'], c.get('t0', 0)); y = take(X[c['clip']], c); a = int(c['at'] * SR); y = y[:max(0, n - a)]; fx[a:a + len(y)] += y
    env = np.sqrt(np.convolve(voice ** 2, np.ones(4800) / 4800, 'same')); talk = np.clip(env / (env.max() * .12), 0, 1); talk = np.convolve(talk, np.ones(3600) / 3600, 'same')
    fx *= 10 ** (-6 * talk / 20)
    r = X[room]; k = len(r) - SR; q = np.sin(np.pi / 2 * np.linspace(0, 1, SR)); loop = r[:k].copy(); loop[:SR] = r[:SR] * q + r[k:k + SR] * q[::-1]       # an even loop, joined with a one second cross-fade
    bed = np.resize(loop, n); level = lambda x: np.sqrt((x ** 2).mean() + 1e-12); said = voice[env > env.max() * .1]
    t = np.arange(n) / SR; g = np.clip(t / .15, 0, 1) * np.clip((seconds - t) / .4, 0, 1)
    for a, b in quiet: g *= 1 - .8 * np.clip((t - a) / .08, 0, 1) * np.clip((b - t) / .02, 0, 1)
    bed = bed / level(bed) * level(said) * 10 ** (-30 / 20) * g
    W = SR // 10; k = n // W; rms = lambda x: np.sqrt((x[:k * W].reshape(k, W) ** 2).mean(1)); hpf = butter(2, 300, 'high', fs=SR, output='sos')
    s = rms(voice) > rms(voice).max() * .15; gap = np.minimum(*[np.where(s, 20 * np.log10((rms(f(voice)) + 1e-9) / (rms(f(fx + bed)) + 1e-9)), 99) for f in (lambda x: x, lambda x: sosfiltfilt(hpf, x))]); worst, m = gap.min(), gap
    print(f'VOICE CLEAR: {"PASS" if worst >= 10 else "FAIL"} the closest effect is {worst:.1f} dB under the voice (at about {int(m.argmin()) / 10:.1f} s; needs 10 dB)')
    print(f'SOUND SOURCE: {len(clips)} real recordings, all CC0 (freesound.org/s/<number>): {", ".join(map(str, clips))}')
    if worst < 10: sys.exit('::error::VOICE CLEAR: an effect covers the voice')
    mix = voice + fx + bed; raw = np.stack([mix, mix], 1).astype(np.float32).tobytes(); pcm = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-']
    log = subprocess.run(['ffmpeg', '-hide_banner', *pcm, '-af', 'ebur128', '-f', 'null', '-'], input=raw, stderr=subprocess.PIPE).stderr.decode()
    lufs = float(log.rsplit('I:', 1)[1].split('LUFS')[0]); gain = -14 - lufs
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *pcm, '-af', f'volume={gain + .3}dB,alimiter=limit=.72:attack=3:release=60:level=false', '-c:a', 'flac', '-sample_fmt', 's32', out], input=raw, check=True)
