#!/usr/bin/env python3
"""Audio window report (29 Nov 2026, STRAY waiver evidence): level and voice-band content of chosen windows of a finished MP4.
Usage: python3 scripts/qa/tail-audio.py reel.mp4 [t0-t1 ...]   (default windows: 25.2-28.4 speaking, 28.6-29.7, 29.8-30.5)
Per 100 ms step it prints the level (dBFS, RMS), the share of the energy in the voice band 120-4000 Hz, and the syllabic share: the energy of the
level envelope between 2 and 8 Hz (speech has a 3-6 Hz syllable rhythm; a bed, a chord or a swish does not). A window summary follows:
median level, peak level, median voice-band share, syllabic share and a verdict line VOICE-LIKE or NO VOICE (level under -45 dBFS, or voice band
under 50 % with no syllabic rhythm). Needs ffmpeg and numpy."""
import subprocess, sys
import numpy as np
SR = 16000
mp4 = sys.argv[1]
wins = [tuple(map(float, a.split('-'))) for a in sys.argv[2:]] or [(25.2, 28.4), (28.6, 29.7), (29.8, 30.5)]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
x = np.frombuffer(raw, np.float32)
print(f'AUDIO {len(x) / SR:.2f} s decoded')
STEP = SR // 10
def frame(t): return x[int(t * SR):int(t * SR) + STEP]
for (a, b) in wins:
    ts = np.arange(a, b, 0.1); lv, vb, env = [], [], []
    for t in ts:
        f = frame(t)
        if len(f) < STEP: f = np.pad(f, (0, STEP - len(f)))
        rms = float(np.sqrt(np.mean(f ** 2)) + 1e-9); lv.append(20 * np.log10(rms))
        S = np.abs(np.fft.rfft(f * np.hanning(len(f)))) ** 2; fr = np.fft.rfftfreq(len(f), 1 / SR)
        tot = S.sum() + 1e-12; vb.append(float(S[(fr >= 120) & (fr <= 4000)].sum() / tot)); env.append(rms)
    # syllabic share: the level envelope at 10 ms hops, its power between 2 and 8 Hz against all non-DC power
    seg = x[int(a * SR):int(b * SR)]; hop = SR // 100; e = np.array([np.sqrt(np.mean(seg[i:i + hop] ** 2)) for i in range(0, len(seg) - hop, hop)]) if len(seg) > hop * 8 else np.zeros(8)
    e = e - e.mean(); P = np.abs(np.fft.rfft(e)) ** 2; fq = np.fft.rfftfreq(len(e), 0.01); syl = float(P[(fq >= 2) & (fq <= 8)].sum() / (P[fq > 0.5].sum() + 1e-12))
    print(f'WINDOW {a:.1f}-{b:.1f} s: ' + ' '.join(f'{t:.1f}:{l:.0f}dB/{v * 100:.0f}%' for t, l, v in zip(ts, lv, vb)))
    med, pk, mv = float(np.median(lv)), float(np.max(lv)), float(np.median(vb))
    verdict = 'NO VOICE' if (pk < -45 or (mv < .5 and syl < .35)) else 'VOICE-LIKE'
    print(f'SUMMARY {a:.1f}-{b:.1f} s: median {med:.1f} dBFS, peak {pk:.1f} dBFS, median voice-band share {mv * 100:.0f} %, syllabic share {syl * 100:.0f} %: {verdict}')
