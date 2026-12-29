# Films one re.toggle piece from its source and compares it with the film that was looked at (24 Dec 2026).
#   python3 scripts/toggle/film.py <piece> <out.mp4>          films it with make.sh, then compares; stops when picture or sound differ
#   python3 scripts/toggle/film.py <piece> --learn <film.mp4> writes check.json from the film that was looked at
# A piece = scripts/toggle/<piece>/ (see make.sh), SOURCES.md and check.json (two small pictures and two sound levels a second).
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SW, SH = 18, 32
run = lambda *a, **k: subprocess.run(a, check=True, **k)


def look(film):
    """Two small pictures a second and the level of every half second."""
    raw = run('ffmpeg', '-v', 'error', '-i', film, '-vf', f'fps=2,scale={SW}:{SH}:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-', stdout=subprocess.PIPE).stdout
    pcm = run('ffmpeg', '-v', 'error', '-i', film, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-', stdout=subprocess.PIPE).stdout
    pics, a = np.frombuffer(raw, np.uint8).reshape(-1, SH * SW * 3).astype(int), np.frombuffer(pcm, np.float32)
    n = len(a) // 24000
    level = [round(float(20 * np.log10(np.sqrt((a[i * 24000:(i + 1) * 24000] ** 2).mean()) + 1e-6)), 1) for i in range(n)]
    return pics, level


def main(piece, out, film=None):
    ref = os.path.join(HERE, piece, 'check.json')
    if out == '--learn':
        pics, level = look(film)
        json.dump({'pics': [bytes(p.astype(np.uint8)).hex() for p in pics], 'level': level}, open(ref, 'w'))
        return
    run('bash', os.path.join(HERE, 'make.sh'), piece, out)
    want = json.load(open(ref))
    pics, level = look(out)
    if want.get('first') is True:   # {"first": true}: nobody has a full film yet; this one is looked at afterwards, then --learn writes the real check.json before any release
        print(f'FILM {piece}: {os.path.getsize(out)} bytes, first filming, {len(pics)} pictures and {len(level)} levels, NOT compared: look at it before it goes anywhere')
        return
    old = np.array([list(bytes.fromhex(p)) for p in want['pics']])
    if pics.shape != old.shape or len(level) != len(want['level']):
        sys.exit(f'{len(pics)} pictures and {len(level)} levels, the checked film has {len(old)} and {len(want["level"])}')
    off = float(abs(pics - old).mean(1).max())
    db = max(abs(max(a, -60) - max(b, -60)) for a, b in zip(level, want['level']))   # below -60 dB is silence either way
    print(f'FILM {piece}: {os.path.getsize(out)} bytes, picture differs by at most {off:.2f} of 255, sound by at most {db:.1f} dB')
    if off > 2.5 or db > 1:
        sys.exit('this is not the film that was looked at')


main(*sys.argv[1:])
