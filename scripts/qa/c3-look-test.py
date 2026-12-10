# Turns Out colour-neutral quality test (10 Dec 2026): GRADE and LOOK for c3 judge quality only (separation, value range, no flat grey, no mud, no crushed or blown frame), never a ground colour; other channels keep their gold.
# Run: python3 scripts/qa/c3-paper-test.py   (needs ffmpeg, numpy; reads the v1/v2 style frames in review/c3 as real cream frames; the other grounds are synthetic)
import contextlib, importlib.util, io, os, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location('oqa', os.path.join(HERE, 'output-qa.py')); q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
bad = 0
def ok(n, c):
    global bad; bad += not c; print(('PASS ' if c else 'FAIL ') + n)
tmp = tempfile.mkdtemp()
def scene(ground, subj=None, detail=None, hi=None, noise=3, seed=1):
    """270x480 frame: soft-lit ground, optional subject block in the GRADE box (12,141)-(258,320), dark detail strokes and a highlight on the subject."""
    rng = np.random.default_rng(seed); H, W = 480, 270; yy, xx = np.mgrid[0:H, 0:W]
    light = (1.04 - .14 * np.hypot(xx / W - .3, yy / H - .25))[..., None]
    a = np.zeros((H, W, 3), np.float32) + np.array(ground, np.float32); a = a * light
    if subj is not None:
        a[141:320, 12:258] = np.array(subj, np.float32)
        if detail is not None:
            for y in range(160, 310, 22): a[y:y + 5, 30:240] = np.array(detail, np.float32)
        if hi is not None: a[150:175, 150:250] = np.array(hi, np.float32)
    return np.clip(a + rng.normal(0, noise, a.shape), 0, 255).astype(np.uint8)
def clip(a, name):
    out = os.path.join(tmp, name + '.mp4'); p = os.path.join(tmp, name + '.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '270x480', '-i', '-', p], input=a.tobytes(), check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', p, '-t', '3', '-r', '10', '-vf', 'scale=1080:1920,format=yuv420p', out], check=True); return out
def mp4(name, src):
    out = os.path.join(tmp, name + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', src, '-t', '3', '-r', '10', '-vf', 'scale=1080:1920,format=yuv420p', out], check=True); return out
def run(ch, path, box=(24, 282, 516, 640)):
    q.out.clear(); q.fails.clear(); q.WAIVED['checks'] = set()
    with contextlib.redirect_stdout(io.StringIO()):
        q.look_check(path, ch, 'zz-test'); F = q.frames(path, 10, 270, 480); q.grade_check(F, 10, 1.2, list(box), 540, neutral=(ch == 'c3'))
    if os.environ.get('SHOW'): print('\n'.join(q.out))
    return {l.split()[1].rstrip(':'): l.split()[2] for l in q.out if l.startswith('OQA ')}
ST = os.path.join(ROOT, 'review', 'c3')
# PASS: any ground colour, light or dark, as long as the quality holds (LOOK and GRADE both pass)
for nm in ('showreel-c3-map-heads-up.style.png', 'showreel-c3-map-heads-up-v2.style.png'):
    r = run('c3', mp4('p' + nm[-12:-4], os.path.join(ST, nm))); ok(f'PASS cream paper, real style frame {nm}', r.get('LOOK') == 'PASS' and r.get('GRADE') == 'PASS' or print(r))
PASS = {'deep teal ground, lit subject': scene((16, 74, 82), (232, 214, 170), (24, 30, 34), (255, 247, 220)),
        'terracotta ground': scene((196, 98, 66), (246, 236, 214), (44, 28, 24), (255, 252, 240)),
        'ink blue ground, light objects': scene((18, 28, 74), (236, 232, 218), (22, 26, 52), (255, 255, 245)),
        'dark charcoal-navy ground, lit subject': scene((26, 30, 44), (226, 196, 120), (14, 16, 24), (255, 240, 200))}
for nm, a in PASS.items():
    r = run('c3', clip(a, nm[:6].replace(' ', '_') + str(len(nm)))); ok(f'PASS {nm}', r.get('LOOK') == 'PASS' and r.get('GRADE') == 'PASS' or print(r))
# FAIL: quality, whatever the colour
FAIL = {'flat mid grey (subject too)': (scene((128, 128, 128), (134, 134, 134), None, None, 2), 'LOOK'),
        'washed-out near-white, low contrast': (scene((238, 238, 236), (232, 232, 230), (216, 216, 214), (244, 244, 242), 2), 'LOOK'),
        'muddy low-contrast brown': (scene((112, 92, 70), (118, 98, 76), (100, 82, 62), (126, 106, 84), 2), 'LOOK'),
        'empty ground, no subject': (scene((196, 98, 66), None, None, None, 3), 'GRADE')}
for nm, (a, chk) in FAIL.items():
    r = run('c3', clip(a, 'f' + str(len(nm)))); ok(f'FAIL {nm} fails {chk}', r.get(chk) == 'FAIL' or print(r))
paper = os.path.join(ST, 'showreel-c3-map-heads-up-v2.style.png')
r = run('web', mp4('webpaper', paper)); ok('web: the cream frame still fails LOOK against the dark gold (unchanged)', r.get('LOOK') == 'FAIL' or print(r))
r = run('web', clip(scene((14, 16, 24), None, None, None, 2), 'webdark')); ok('web: a dark frame still passes LOOK (unchanged)', r.get('LOOK') in ('PASS', 'WARN') or print(r))
print(f'C3 LOOK TEST: {bad} failed' if bad else 'C3 LOOK TEST: all passed'); sys.exit(1 if bad else 0)
