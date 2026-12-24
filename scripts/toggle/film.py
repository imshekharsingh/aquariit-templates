# Films one re.toggle piece from its source and compares it with the film that was looked at (24 Dec 2026).
#   python3 scripts/toggle/film.py <piece> <out.mp4>          films, mixes, encodes, compares; stops when picture or sound differ
#   python3 scripts/toggle/film.py <piece> --learn <film.mp4> writes check.json from the film that was looked at
# A piece = scripts/toggle/<piece>/: film.c (args from film.json, raw rgb24 frames to stdout), its lettering as grey 1080x1920 PNGs,
# mix.py (writes mix.wav from the CC0 recordings in rec/), SOURCES.md, check.json (small pictures and half-second levels of the checked film).
import json, os, shutil, subprocess, sys, tempfile
import numpy as np
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, SW, SH = 1080, 1920, 18, 32
run = lambda *a, **k: subprocess.run(a, check=True, **k)


def look(film, seconds):
    """Two small pictures a second and the level of every half second."""
    raw = run('ffmpeg', '-v', 'error', '-i', film, '-vf', f'fps=2,scale={SW}:{SH}:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-', stdout=subprocess.PIPE).stdout
    pcm = run('ffmpeg', '-v', 'error', '-i', film, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-', stdout=subprocess.PIPE).stdout
    pics, a = np.frombuffer(raw, np.uint8).reshape(-1, SH * SW * 3).astype(int), np.frombuffer(pcm, np.float32)
    n = int(seconds * 2)
    level = [round(float(20 * np.log10(np.sqrt((a[i * 24000:(i + 1) * 24000] ** 2).mean()) + 1e-6)), 1) for i in range(n)]
    return pics[:n], level


def main(piece, out, film=None):
    src = os.path.join(HERE, piece)
    cfg = json.load(open(os.path.join(src, 'film.json')))
    ref = os.path.join(src, 'check.json')
    if out == '--learn':
        pics, level = look(film, cfg['seconds'])
        json.dump({'pics': [bytes(p.astype(np.uint8)).hex() for p in pics], 'level': level}, open(ref, 'w'))
        return
    out, tmp = os.path.abspath(out), tempfile.mkdtemp()
    for f in os.listdir(os.path.join(src, 'rec')):
        run('ffmpeg', '-v', 'error', '-i', os.path.join(src, 'rec', f), os.path.join(tmp, f.rsplit('.', 1)[0] + '.wav'))
    for t in cfg['text']:
        run('ffmpeg', '-v', 'error', '-i', os.path.join(src, t + '.png'), '-pix_fmt', 'gray', '-f', 'rawvideo', os.path.join(tmp, t + '.raw'))
    shutil.copy(os.path.join(src, 'mix.py'), tmp)
    run(sys.executable, 'mix.py', cwd=tmp)
    run('gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', os.path.join(src, 'film.c'), '-o', os.path.join(tmp, 'film'), '-lm')
    frames = subprocess.Popen(['./film', *cfg['args']], cwd=tmp, stdout=subprocess.PIPE)
    run('ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(cfg['fps']), '-i', '-', '-i', os.path.join(tmp, 'mix.wav'),
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
        '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-t', str(cfg['seconds']), '-movflags', '+faststart', out, stdin=frames.stdout)
    if frames.wait():
        sys.exit('the film program stopped early')
    want = json.load(open(ref))
    pics, level = look(out, cfg['seconds'])
    old = np.array([list(bytes.fromhex(p)) for p in want['pics']])
    if pics.shape != old.shape:
        sys.exit(f'{len(pics)} pictures, the checked film has {len(old)}')
    off = float(abs(pics - old).mean(1).max())
    db = max(abs(a - b) for a, b in zip(level, want['level']))
    print(f'FILM {piece}: {os.path.getsize(out)} bytes, picture differs by at most {off:.2f} of 255, sound by at most {db:.1f} dB')
    if off > 2.5 or db > 1:
        sys.exit('this is not the film that was looked at')


main(*sys.argv[1:])
