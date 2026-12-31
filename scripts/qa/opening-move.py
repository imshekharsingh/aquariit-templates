#!/usr/bin/env python3
"""Does the first picture move? (morning audit, 31 Dec 2026). By hand on finished or rough films; it reports, it never blocks.

    python3 scripts/qa/opening-move.py film.mp4 [more.mp4 ...]

For each half second from 0 to 3 s: the share of the picture that changed (percent of pixels, grey, over 0.5 s). QUIET = under 5 % on average before
1.5 s. Why: of 18 posted films on all channels with their number (25-30 Dec), the five quiet ones lost 41, 42, 44, 51 and 76 % of viewers in 3 s; of the
other 13, twelve lost 22-37 % and one 59 % (a menu whose fault can't be seen without the words). A link found after looking, not a cause: the mark was
set on these same films, so judge it on the next ones. It is no reason to add things: one object, closer, doing its big move at once."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np

W, H, FPS, QUIET = 108, 192, 10, 5.0


def halves(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-t', '4', '-i', path, '-vf', f'fps={FPS},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    if r.returncode or a.size < W * H * 31:
        raise ValueError(f'{path}: unreadable or shorter than 3 s')
    a = a[:a.size // (W * H) * W * H].reshape(-1, H, W).astype(np.int16)
    return [float((abs(a[i + 5] - a[i]) > 14).mean() * 100) for i in range(0, 30, 5)]


def quiet(h):
    return sum(h[:3]) / 3 < QUIET   # nearly nothing moves before 1.5 s


def line(path):
    try:
        h = halves(path)
    except ValueError as e:
        return f'OPENING MOVE ? {e}'
    return f"OPENING MOVE {'QUIET' if quiet(h) else 'moves'} {path.split('/')[-1]}: " + ' '.join(f'{x:.0f}' for x in h) + ' % of the picture per half second'


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with ThreadPoolExecutor(4) as pool:
        print('\n'.join(pool.map(line, sys.argv[1:])))
