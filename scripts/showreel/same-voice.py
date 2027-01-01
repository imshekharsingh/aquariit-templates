"""Is this narration the one in the stored film, at the same place? (31 Dec 2026, for new-sound.sh)
python3 scripts/showreel/same-voice.py <narration.wav> <film.mp4>   Reads both in the voice's band and lays each second of speech over the film: every one must fit
within 15 ms and look alike (0.8 or more; the film also holds effects). Exit 1 if not."""
import subprocess, sys
import numpy as np

SR, MAX_LAG, ALIKE = 8000, .015, .8


def read(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:a:0', '-ac', '1', '-af', 'highpass=f=250,lowpass=f=2800', '-ar', str(SR), '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, '<f4').astype(float)


def compare(voice, film):
    """[(second, how alike, lag in s)] for every second in which someone speaks."""
    out, r = [], int(.1 * SR); loud = np.sqrt(np.mean(voice ** 2)); film = np.pad(film, (r, r + SR))
    for a in range(0, len(voice) - SR + 1, SR):
        v = voice[a:a + SR]
        if np.sqrt(np.mean(v ** 2)) < .3 * loud: continue
        f = film[a:a + SR + 2 * r]
        if len(f) < SR + 2 * r: out.append((a / SR, 0., 0.)); continue
        c = np.correlate(f, v, 'valid'); e = np.sqrt(np.convolve(f ** 2, np.ones(SR), 'valid') * np.sum(v ** 2)) + 1e-12; k = c / e; i = int(k.argmax())
        out.append((a / SR, float(k[i]), (i - r) / SR))
    return out


if __name__ == '__main__':
    got = compare(read(sys.argv[1]), read(sys.argv[2])); bad = [g for g in got if g[1] < ALIKE or abs(g[2]) > MAX_LAG]
    print(f"SAME VOICE: {len(got) - len(bad)} of {len(got)} seconds fit; least alike {min([g[1] for g in got], default=0):.2f}, furthest off {max([abs(g[2]) for g in got], default=0) * 1000:.0f} ms")
    for t, k, lag in bad: print(f"  {t:.0f} s: alike {k:.2f}, off by {lag * 1000:.0f} ms")
    if bad or len(got) < 3: print('::error::this is not the narration in the stored film'); sys.exit(1)
