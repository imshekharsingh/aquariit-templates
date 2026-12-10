# Turns Out paper baseline test (10 Dec 2026): GRADE and LOOK for c3 measure the light paper ground (look v2), other channels keep the dark gold.
# Run: python3 scripts/qa/c3-paper-test.py   (needs ffmpeg, numpy; reads the v1/v2 style frames in review/c3 as real paper frames)
import contextlib, importlib.util, io, os, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location('oqa', os.path.join(HERE, 'output-qa.py')); q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
bad = 0
def ok(n, c):
    global bad; bad += not c; print(('PASS ' if c else 'FAIL ') + n)
tmp = tempfile.mkdtemp()
def mp4(name, src=None, rgb=None, noise=0):
    out = os.path.join(tmp, name + '.mp4')
    if src: vf, inp = 'scale=1080:1920,format=yuv420p', ['-loop', '1', '-i', src]
    else:
        rng = np.random.default_rng(1); a = np.zeros((1920 // 4, 1080 // 4, 3), np.float32) + np.array(rgb, np.float32)
        a = np.clip(a + rng.normal(0, noise, a.shape), 0, 255).astype(np.uint8); p = os.path.join(tmp, name + '.png')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '270x480', '-i', '-', p], input=a.tobytes(), check=True)
        vf, inp = 'scale=1080:1920,format=yuv420p', ['-loop', '1', '-i', p]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inp, '-t', '3', '-r', '10', '-vf', vf, out], check=True); return out
def run(ch, path, box=(24, 282, 516, 640)):
    q.out.clear(); q.fails.clear(); q.WAIVED['checks'] = set()
    with contextlib.redirect_stdout(io.StringIO()):
        q.look_check(path, ch, 'zz-test'); F = q.frames(path, 10, 270, 480); q.grade_check(F, 10, 1.2, list(box), 540, paper=(ch == 'c3'))
    if os.environ.get('SHOW'): print('\n'.join(q.out))
    return {l.split()[1].rstrip(':'): l.split()[2] for l in q.out if l.startswith('OQA ')}
ST = os.path.join(ROOT, 'review', 'c3')
for nm in ('showreel-c3-map-heads-up.style.png', 'showreel-c3-map-heads-up-v2.style.png'):
    r = run('c3', mp4('p' + nm[-12:-4], src=os.path.join(ST, nm))); ok(f'c3 paper frame {nm} passes LOOK and GRADE without a waiver', r.get('LOOK') == 'PASS' and r.get('GRADE') == 'PASS' or print(r))
paper = os.path.join(ST, 'showreel-c3-map-heads-up-v2.style.png')
for nm, rgb in {'grey flat': (128, 128, 128), 'dark navy': (18, 26, 52), 'pure white': (255, 255, 255), 'cool light grey': (214, 218, 226)}.items():
    r = run('c3', mp4(nm.replace(' ', '_'), rgb=rgb, noise=3)); ok(f'c3 {nm} still fails LOOK', r.get('LOOK') == 'FAIL' or print(r))
r = run('c3', mp4('papernoobj', rgb=(236, 231, 221), noise=3)); ok('c3 empty paper (subject = ground) fails GRADE', r.get('GRADE') == 'FAIL' or print(r))
r = run('web', mp4('webpaper', src=paper)); ok('web: the paper frame still fails LOOK against the dark gold (unchanged)', r.get('LOOK') == 'FAIL' or print(r))
r = run('web', mp4('webdark', rgb=(14, 16, 24), noise=2)); ok('web: a dark frame still passes LOOK (unchanged)', r.get('LOOK') in ('PASS', 'WARN') or print(r))
print(f'C3 PAPER TEST: {bad} failed' if bad else 'C3 PAPER TEST: all passed'); sys.exit(1 if bad else 0)
