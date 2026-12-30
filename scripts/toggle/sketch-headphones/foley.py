"""Sound for a wordless story: real recordings only, placed one by one on what the picture shows (client, 24 Dec 2026: "Real objects"),
and for some stories a soft live piano recording under them (client, 25 Dec: mild music, never a synth); a clip whose name starts with piano_ is that music.
A scene lists them in window.CUES.foley; sound.py hands the whole mix to this file. Recordings: scripts/sound/foley/<clip>.flac (SOURCE.md there).
One entry: { clip, at: s on the reel, from: s into the recording, len: s, db: level, and optionally
  bed: true (db is the average level, not the peak; the recording loops with 0.5 s cross-fades when it is shorter than len),
  rate (1.1 = higher and shorter), rev: true (backwards, for a rewind), lp / hp (Hz), fin / fout (s), pan (-1 .. 1), env: [[t, dB], ...] on the reel's clock }.
The levels are dB against full scale before the loudness step; the balance between them is the sound design."""
import os, subprocess, sys, wave
from functools import lru_cache
import numpy as np

SR = 48000
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sound', 'foley')


@lru_cache(None)
def clip(name):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(DIR, os.path.basename(name) + '.flac'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, '<f4').astype(float)


def tone(x, lp=None, hp=None):
    L = 1 << int(np.ceil(np.log2(len(x) + 4800))); fr = np.fft.rfftfreq(L, 1 / SR); h = np.ones(len(fr))
    if lp: h /= np.sqrt(1 + (fr / lp) ** 4)
    if hp: h /= np.sqrt(1 + (hp / np.maximum(fr, 1e-3)) ** 4)
    return np.fft.irfft(np.fft.rfft(x, L) * h, L)[:len(x)]


def take(c):
    x = clip(c['clip']); rate = float(c.get('rate', 1)); a = int(float(c.get('from', 0)) * SR); want = int(float(c['len']) * SR)
    x = x[a:] if c.get('bed') else x[a:a + int(want * rate) + 2]
    if rate != 1: x = np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)
    if c.get('bed') and len(x) < want:
        f = SR // 2; w = np.ones(len(x)); up = np.sin(np.linspace(0, np.pi / 2, f)); w[:f] = up; w[-f:] = up[::-1]; y = np.zeros(want + 2 * len(x))
        for i in range(0, want + len(x), len(x) - f): y[i:i + len(x)] += x * w
        x = y[f:]
    if c.get('rev'): x = x[:want][::-1]
    x = tone(x[:want], c.get('lp'), c.get('hp', 60)); n = len(x)
    x = x / ((np.sqrt(np.mean(x ** 2)) if c.get('bed') else np.abs(x).max()) + 1e-9) * 10 ** (float(c['db']) / 20)
    q = np.arange(n) / SR; fin, fout = float(c.get('fin', .3 if c.get('bed') else .004)), float(c.get('fout', .3 if c.get('bed') else .05))
    x = x * np.sin(np.clip(q / fin, 0, 1) * np.pi / 2) * np.sin(np.clip((q[-1] - q) / fout, 0, 1) * np.pi / 2)
    if c.get('env'): x = x * 10 ** (np.interp(q + float(c['at']), [e[0] for e in c['env']], [e[1] for e in c['env']]) / 20)
    p = (float(c.get('pan', 0)) + 1) * np.pi / 4
    return np.stack([x * np.cos(p), x * np.sin(p)]) * np.sqrt(2)


def mix(cues, dur):
    n = int(dur * SR); out = np.zeros((2, n)); last = {}
    for c in sorted(cues, key=lambda c: float(c['at'])):
        key = (round(float(c.get('from', 0)), 2), float(c.get('rate', 1)))
        if not c.get('bed') and last.get(c['clip']) == key: sys.exit(f"::error::foley: the same take of {c['clip']} twice in a row at {c['at']} s")
        last[c['clip']] = key
        i = int(round(float(c['at']) * SR)); s = take(c); s = s[:, max(0, -i):]; i = max(0, i); s = s[:, :max(0, n - i)]; out[:, i:i + s.shape[1]] += s
    return out


def main(C, out_path):
    dur = float(C['dur']); cues = [c for c in C['foley'] if float(c['at']) < dur]; x = mix(cues, dur)
    x = np.tanh(1.15 * x) / 1.15; k = int(.012 * SR); x[:, :k] *= np.linspace(0, 1, k); f = int(.35 * SR); x[:, -f:] *= np.cos(np.linspace(0, np.pi / 2, f))
    with wave.open(out_path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').T.copy().tobytes())
    names = sorted({c['clip'] for c in cues})
    print('REAL OBJECTS: recorded sounds only, ' + ('with a live piano recording' if any(k.startswith('piano_') for k in names) else 'no music'))
    print(f"SOUND SOURCE: recorded CC0 samples (scripts/sound/foley): {len(cues)} placed, {len(names)} recordings: {', '.join(names)}")
    print(f'wrote {out_path}: {dur:.2f} s')


def ride(x, lift=6., floor=-24.):
    "lift the quiet events by level, so the hits need not be squashed: the gain follows the 0.4 s loudness slowly, at most `lift` dB, and leaves near-silence alone"
    h = SR // 100; n = len(x) // h; k = np.hanning(41); q = np.hanning(61)
    e = 10 * np.log10(np.convolve((x[:n * h] ** 2).mean(1).reshape(n, h).mean(1), k / k.sum(), 'same') + 1e-12); top = np.percentile(e, 95)
    d = np.clip((top - e) * .6, 0, lift) * np.clip((e - top - floor) / 6, 0, 1); d = np.convolve(np.pad(d, 30, 'edge'), q / q.sum(), 'valid')
    return x * 10 ** (np.interp(np.arange(len(x)), np.arange(n) * h + h / 2, d) / 20)[:, None]


def master(src, dst, target=-14., lift=6.):
    "for a Blender reel, which has no render step to level it: quiet events lifted, then one gain to `target` LUFS with true peaks under -2 dBTP (the limiter works at 192 kHz)"
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-af', 'highpass=f=45', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True).stdout
    y = ride(np.frombuffer(raw, '<f4').reshape(-1, 2).astype(float), lift).astype('<f4').tobytes(); pcm = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-']; g = 0.
    fx = lambda: f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.75:attack=4:release=90:level=false,aresample={SR}'
    for _ in range(5):
        log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *pcm, '-af', fx() + ',ebur128', '-f', 'null', '-'], input=y, stderr=subprocess.PIPE, check=True).stderr.decode()
        g += target - float([r for r in log.splitlines() if r.strip().startswith('I:')][-1].split()[1])
    tmp = dst + '.tmp.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *pcm, '-af', fx(), '-ar', str(SR), '-c:a', 'pcm_s16le', tmp], input=y, check=True); os.replace(tmp, dst)
    print(f'levelled to {target} LUFS (gain {g:.1f} dB)')
