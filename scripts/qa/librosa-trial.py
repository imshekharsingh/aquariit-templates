"""TRIAL of librosa (ISC) beat and onset tracking against the lab's own (11 Dec 2026, tooling job). NOT ADOPTED: on lazy-v3 and on a c3 draft it did not find onsets closer to the
real hits than the lab's onset envelope (review/kit/librosa/report.md). Kept so the trial can be repeated; nothing imports it and librosa is not in any requirements.

  python3 scripts/qa/librosa-trial.py <mp4> <cues.json>     F1 at 50 ms of the real effect-cue times: librosa onsets / beat grid, the lab's envelope peaks / beat grid, random
(needs: pip install librosa==0.11.0; the cue file comes from the scene: window.CUES, as scripts/showreel/seek.mjs writes it)
Onsets are read from the mix with the voice band taken out (below 220 Hz and above 3.6 kHz, as the lab's own envelope), peak picked by librosa with
backtracking off, then moved to the attack (the first frame of the rise). Nothing here changes a reel; it measures one."""
import json, subprocess, sys
import numpy as np

SR, HOP = 22050, 128           # 5.8 ms per frame
SLOW = {'swell', 'whoosh', 'resolve', 'swish', 'move'}   # slow attacks: no sharp onset (as ref-lab SLOW_CUES, plus the glide)


def _audio(path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(p.stdout[:len(p.stdout) // 4 * 4], np.float32)


def analyse(path, y=None):
    try:
        import librosa
    except ImportError:
        return None
    y = _audio(path) if y is None else y
    if len(y) < SR:
        return None
    # the bed bands only: the voice lives between the two
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=HOP))
    f = librosa.fft_frequencies(sr=SR, n_fft=1024); band = (f < 220) | (f > 3600)
    env = librosa.onset.onset_strength(S=librosa.amplitude_to_db(S[band], ref=np.max), sr=SR, hop_length=HOP, lag=2, max_size=3)
    on = librosa.onset.onset_detect(onset_envelope=env, sr=SR, hop_length=HOP, backtrack=False, delta=0.25, wait=int(0.04 * SR / HOP), units='frames')
    tempo, beats = librosa.beat.beat_track(onset_envelope=env, sr=SR, hop_length=HOP, tightness=100, units='frames')
    pk = env[beats] if len(beats) else np.array([0.0])
    return {'bpm': float(np.atleast_1d(tempo)[0]), 'beats': librosa.frames_to_time(beats, sr=SR, hop_length=HOP).tolist(),
            'onsets': librosa.frames_to_time(on, sr=SR, hop_length=HOP).tolist(),
            'strength': float(np.mean(pk) / (np.mean(env) + 1e-9))}


def real_hits(cues):
    """Effect cue times from a cue file (sharp attacks only)."""
    return sorted(float(c['t']) for c in cues.get('cues', []) if c.get('k') not in SLOW and isinstance(c.get('t'), (int, float)) and c['t'] > 0.05)


def closeness(real, found, win=0.08):
    """For each real hit: the offset to the nearest found time. Returns dict of share within 40 / 80 ms, median abs ms, and the spurious share."""
    r, f = np.array(real), np.array(sorted(found))
    if not len(r) or not len(f):
        return {'n': len(r), 's40': 0.0, 's80': 0.0, 'med_ms': float('nan'), 'extra': 100.0, 'n_found': len(f)}
    d = np.array([np.min(np.abs(f - t)) for t in r]); near = np.array([np.min(np.abs(r - t)) for t in f])
    return {'n': len(r), 's40': float(np.mean(d <= .04) * 100), 's80': float(np.mean(d <= win) * 100), 'med_ms': float(np.median(d) * 1000),
            'extra': float(np.mean(near > win) * 100), 'n_found': len(f)}


def line(label, c):
    return (f'{label}: {c["n_found"]} found, a real hit within 40 ms {c["s40"]:.0f} %, within 80 ms {c["s80"]:.0f} %, median distance {c["med_ms"]:.0f} ms, '
            f'{c["extra"]:.0f} % of the found times match no real hit')


def f1(real, found, tol=.05):
    """Precision, recall and F1 of found times against real hits (one match each, within tol seconds)."""
    f, used, tp = np.array(sorted(found)), set(), 0
    if not len(f) or not len(real):
        return 0.0, 0.0, 0.0
    for t in real:
        d = np.abs(f - t); j = int(np.argmin(d))
        if d[j] <= tol and j not in used:
            used.add(j); tp += 1
    p, r = tp / len(f), tp / len(real)
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


if __name__ == '__main__':
    import importlib.util, os
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location('lab3', os.path.join(here, 'lab-v3.py')); lab3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab3)
    path, cf = sys.argv[1], sys.argv[2]
    real = real_hits(json.load(open(cf))); y = lab3._audio(path); dur = len(y) / lab3.SR
    a = analyse(path)
    if a is None:
        sys.exit('no audio, or librosa is not installed (pip install librosa==0.11.0)')
    e = lab3.onset_env(y); tp = lab3.tempo(e); grid = lab3.beat_times(e, tp['period_s'], dur)
    peaks = [(i * lab3.FRAME_H + 512) / lab3.SR for i in range(1, len(e) - 1) if e[i] > e[i - 1] and e[i] >= e[i + 1] and e[i] > 2 * np.mean(e)]
    rng = np.random.default_rng(0); n = max(len(a['onsets']), 1)
    rnd = float(np.mean([f1(real, np.sort(rng.uniform(0, dur, n)))[2] for _ in range(200)]))
    print(f'{len(real)} real effect hits in {dur:.1f} s')
    for name, found in (('librosa onsets', a['onsets']), ('lab envelope peaks', peaks), ('librosa beat grid', a['beats']), ('lab beat grid', grid)):
        p, r, f = f1(real, found); print(f'{name:20s} n={len(found):3d}  precision {p:.2f}  recall {r:.2f}  F1 {f:.2f}')
    print(f'random times (same count as librosa onsets) F1 {rnd:.2f}')
