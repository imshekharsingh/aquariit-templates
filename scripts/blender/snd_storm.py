"""Sound for storm.py: no voice. Real CC0 recordings (freesound.org/s/<number>, via FSD50K), each on something you see.
python3 snd_storm.py <ignored> <out.flac>     Times are film seconds: look 0, tree 2.17, shelter 5.02, car 6.64, leap 9.39, end 14.24"""
import subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt
from realsound import load, take, SR
SECONDS = 14.24
CLIPS = {380153: 'dev', 397409: 'eval', 73260: 'eval', 17057: 'dev', 332543: 'dev', 427417: 'dev', 424136: 'dev', 118967: 'dev', 208031: 'dev', 
         403893: 'dev', 173009: 'dev', 50698: 'dev', 396240: 'dev', 434344: 'dev', 415019: 'dev', 362249: 'dev', 260248: 'dev', 198335: 'dev', 198331: 'dev', 198347: 'dev', 434570: 'dev'}
# the beds: (clip, from in the clip, film from, film to, level in dB, low-pass)
BEDS = [(380153, 2, 0, 5.02, -28, 0), (397409, 4, 5.0, 6.70, -28, 0), (380153, 9, 6.62, 7.06, -29, 0),
        (73260, 1, 7.04, 9.55, -31, 1500), (380153, 13, 9.45, 12.80, -29, 0), (73260, 3, 12.76, 14.24, -32, 1500)]
def strike(at, clip, t0, db, dur=2.6, lp=0, **k): return dict(at=at, clip=clip, t0=t0, dur=dur, db=db, lp=lp, fin=.001, fout=min(1.4, dur * .6), **k)
def crack(at, clip, t0, db, dur=.5): return dict(at=at, clip=clip, t0=t0, dur=dur, db=db, hp=450, fin=.001, fout=dur * .8)      # the sharp edge of a close strike, so that a phone speaker has it too
CUES = [strike(.50, 427417, 1.96, -8, 1.8), dict(at=1.02, clip=208031, t0=.62, dur=.5, db=-13),
        dict(at=2.17, clip=403893, t0=1.0, dur=.98, db=-21, fin=.08, fout=.1),
        crack(3.18, 198335, 0, -4), strike(3.18, 332543, 5.35, -2, 2.4), dict(at=4.10, clip=118967, t0=2.1, dur=.6, db=-12),
        dict(at=5.02, clip=434344, t0=2, dur=.72, db=-24, fin=.05, fout=.03),
        crack(5.75, 198331, 0, -13, .25), strike(5.75, 17057, 3.32, -3, 1.6), dict(at=5.80, clip=396240, t0=2.0, dur=.8, db=-14, hp=1500),
        dict(at=7.02, clip=173009, t0=.07, dur=.6, db=-9), crack(7.45, 198347, .74, -9, .4), strike(7.45, 424136, 5.7, -5, 1.6, lp=1100),
        dict(at=8.62, clip=118967, t0=5.4, dur=.7, db=-15, lp=2400),
        dict(at=12.46, clip=260248, t0=4.1, dur=.3, db=-15), dict(at=12.77, clip=50698, t0=.08, dur=.5, db=-8),
        crack(12.87, 198335, 0, -18, .2), strike(12.87, 332543, 5.35, -6, 1.2, lp=800), dict(at=13.27, clip=415019, t0=1.75, dur=.95, db=-9, hp=250), dict(at=13.35, clip=434570, t0=1.0, dur=.85, db=-15, hp=500)]
# the paws in the wet grass and on the road: one step per bound
CUES += [dict(at=10.06 + .15 * i, clip=362249, t0=(1.28, 2.38, 3.13, 4.03, 2.08, 3.73)[i % 6], dur=.13, db=-19 + .5 * i, hp=250) for i in range(12)]
def main(_, out):
    n = int(SECONDS * SR); mix = np.zeros((2, n)); C = {c: load(c, p) for c, p in CLIPS.items()}
    for c, t0, a, b, db, lp in BEDS:
        i, m = int(a * SR), int((b - a) * SR); x = C[c][int(t0 * SR):int(t0 * SR) + m + 480]; s2 = C[c][int((t0 + 3.3) * SR):int((t0 + 3.3) * SR) + m + 480]
        for ch, y in enumerate((x, s2)):
            y = y[:m].copy()
            if lp: y = sosfilt(butter(2, lp, 'low', fs=SR, output='sos'), y)
            y *= 10 ** (db / 20) / (np.sqrt((y ** 2).mean()) + 1e-9); e = np.minimum(1, np.minimum(np.arange(m), np.arange(m)[::-1]) / (.04 * SR)); e = e[:len(y)]
            j = min(len(y), n - i); mix[ch, i:i + j] += (y * e)[:j]
    for c in CUES:
        y = take(C[c['clip']], c); i = int(c['at'] * SR); j = min(len(y), n - i); p = c.get('pan', 0)
        for ch in (0, 1): mix[ch, i:i + j] += y[:j] * (1 - p * (1 if ch == 0 else -1))
    mix *= np.clip((SECONDS - np.arange(n) / SR) / .25, 0, 1)
    raw = mix.T.astype(np.float32).tobytes(); pcm = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-']
    log = subprocess.run(['ffmpeg', '-hide_banner', *pcm, '-af', 'ebur128', '-f', 'null', '-'], input=raw, stderr=subprocess.PIPE).stderr.decode(); lufs = float(log.rsplit('I:', 1)[1].split('LUFS')[0])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *pcm, '-af', f'volume={min(9, -14 - lufs):.2f}dB,alimiter=limit=.80:attack=2:release=90:level=false', '-c:a', 'flac', '-sample_fmt', 's32', out], input=raw, check=True)
    print(f'loudness before {lufs}; SOUND SOURCE: {len(CLIPS)} real recordings, all CC0 (freesound.org/s/<number>): {", ".join(map(str, CLIPS))}')
if __name__ == '__main__': main(*sys.argv[1:3])
