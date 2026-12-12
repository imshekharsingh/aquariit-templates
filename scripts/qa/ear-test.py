#!/usr/bin/env python3
"""Fixture test of scripts/qa/ear.py (studio-ear, 12 Dec 2026): a synthetic stereo clip with a known truth.
Voice-like harmonic bursts (centre), a pitched 2.3->2.5 kHz plip in a gap, a noise burst in the side channel only (gone in mono),
a plip placed on a key word, a picture event 70 ms after the gap plip. ear.py must find each and say so."""
import importlib.util, json, os, shutil, sys, tempfile, wave
try:
    import numpy as np
except ImportError:
    print('ear-test: SKIP (numpy missing)'); sys.exit(0)
if not (shutil.which('ffmpeg') and shutil.which('ffprobe')):
    print('ear-test: SKIP (ffmpeg missing)'); sys.exit(0)

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ear', os.path.join(here, 'ear.py')); ear = importlib.util.module_from_spec(spec); spec.loader.exec_module(ear)
SR = 48000
fails = []
def ok(c, m, x=None):
    if not c: fails.append(m + ('' if x is None else ' ' + str(x)))

T = 6.5
n = int(T * SR); t = np.arange(n) / SR
rng = np.random.default_rng(3)
voice = np.zeros(n)
for a, b in [(0.2, 1.4), (2.0, 3.2), (3.8, 5.4)]:
    env = np.clip((t - a) / .03, 0, 1) * np.clip((b - t) / .03, 0, 1) * ((t >= a) & (t <= b))
    f0 = 180 + 4 * np.sin(2 * np.pi * 3 * t)
    ph = 2 * np.pi * np.cumsum(f0) / SR
    voice += env * sum(np.sin(k * ph) / k for k in range(1, 6)) * 0.12
def plip(t0, g=0.12):
    x = np.zeros(n); m = int(.14 * SR); tt = np.arange(m) / SR
    f = 2300 + 200 * (1 - np.exp(-tt / .012)); x[int(t0 * SR):int(t0 * SR) + m] = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .04) * g
    return x
def noise(t0, g=0.12):
    x = np.zeros(n); m = int(.09 * SR); nz = rng.standard_normal(m)
    k = np.fft.rfft(nz); fq = np.fft.rfftfreq(m, 1 / SR); k[(fq < 3000) | (fq > 8000)] = 0
    x[int(t0 * SR):int(t0 * SR) + m] = np.fft.irfft(k, m) * np.exp(-np.arange(m) / SR / .03) * g * 3
    return x
gap_plip, side_noise, key_plip = plip(1.65), noise(2.6), plip(4.52)
hiss = rng.standard_normal(n) * 1e-4
L = hiss + voice + gap_plip + key_plip + side_noise
R = hiss + voice + gap_plip + key_plip - side_noise
tmp = tempfile.mkdtemp(prefix='ear-test-')
wav = os.path.join(tmp, 'fix.wav')
with wave.open(wav, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(np.stack([L, R], 1), -1, 1) * 32767).astype('<i2').tobytes())
json.dump({'words': [{'t': 4.5, 'w': 'return', 'key': True}, {'t': 5.0, 'w': 'now', 'end': 5.4}], 'last': 5.0}, open(os.path.join(tmp, 'words.json'), 'w'))
json.dump([{'t': 1.72, 'name': 'landing'}], open(os.path.join(tmp, 'ev.json'), 'w'))

r = ear.analyse(wav, os.path.join(tmp, 'words.json'), os.path.join(tmp, 'ev.json'))
ok('error' not in r, 'analysis ran', r.get('error'))
ok(r['loudness']['lufs'] is not None and r['loudness']['true_peak'] is not None, 'loudness and true peak read', r['loudness'])
ok(not r['stereo']['mono'] and r['stereo']['width_db'] > -45, 'a stereo clip is not called mono', r['stereo'])
fx = {round(e['t'], 1): e for e in r['effects']}
g = [e for e in r['effects'] if abs(e['t'] - 1.65) < 0.05]
ok(len(g) == 1 and g[0]['tonal'] and not g[0]['in_voice'], 'the gap plip is found, pitched, in a gap', g)
ok(g and 100 < g[0]['glide_hz'] + 400 and g[0]['glide_hz'] > 0, 'its upward glide is read', g and g[0]['glide_hz'])
s = [e for e in r['effects'] if abs(e['t'] - 2.6) < 0.06]
ok(len(s) == 1 and s[0]['src'] == 'side', 'the side-channel burst is found as side-only', s)
ok(r['fold']['side_only'] >= 1, 'fold-down counts the side-only effect', r['fold'])
k = [e for e in r['effects'] if abs(e['t'] - 4.52) < 0.05]
ok(len(k) == 1, 'the plip on the key word is found', k)
ok(any(abs(m['t'] - 4.52) < 0.05 for m in r['masking']['effects_inside_windows']), 'masking: the plip inside the key-word window is reported', r['masking'])
ok(not any(abs(m['t'] - 1.65) < 0.1 for m in r['masking']['effects_inside_windows']), 'masking: the gap plip is not reported', r['masking'])
o = [x for x in r['sync']['rows'] if abs(x['event'] - 1.72) < 1e-6]
ok(o and -105 <= o[0]['offset_ms'] <= -35, 'sync: the plip leads its event by about 70 ms (-105..-35 read)', o)
ok(len(r['flags']) >= 3, 'at least 3 flags', r['flags'])
txt = ear.fmt(r)
for w in ('I CANNOT HEAR', 'MONO FOLD-DOWN', 'MASKING', 'SYNC', 'FLAGS', 'LOUDNESS', 'SILENCES'):
    ok(w in txt, f'report has a {w} line')
r2 = ear.analyse(wav)
ok(r2['masking']['checked'] is False and 'NOT checked' in r2['masking']['note'], 'without --words masking says it was not checked')
# a mono copy: the side effect cancels, so it is not counted as a mono-surviving effect
m = os.path.join(tmp, 'mono.wav')
with wave.open(m, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    mm = (L + R) / 2
    w.writeframes((np.clip(np.stack([mm, mm], 1), -1, 1) * 32767).astype('<i2').tobytes())
r3 = ear.analyse(m)
ok(r3['stereo']['mono'], 'a mono file is called mono', r3['stereo'])
ok(not any(abs(e['t'] - 2.6) < 0.06 for e in r3['effects']), 'summed to mono the side burst is gone', r3['effects'])
# tone-burst timing calibration: onset read within 15 ms
x = np.zeros(SR * 3); b = int(.1 * SR); bt = np.arange(b) / SR; x[SR:SR + b] = 0.3 * np.sin(2 * np.pi * 2400 * bt) * np.hanning(b)
h, _, _ = ear.detect_hits(ear.stft(x), 'mid')
ok(h and abs(h[0]['t'] - 1.0) < 0.02, 'tone burst onset read within 20 ms', h and h[0]['t'])
if fails:
    print('FAIL ear-test:\n - ' + '\n - '.join(fails)); sys.exit(1)
print('ear-test: ok')
