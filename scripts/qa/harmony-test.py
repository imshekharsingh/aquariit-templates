"""Test of the HARMONY check (scripts/qa/harmony.py; design/colour-system.md section 6). Part of npm run check (numpy only).
Fixtures: scripts/qa/harmony-fixtures.npz = the colour study's stills (design/colour-study-10dec.jpg sources) at 270 x 480, made with Pillow BOX:
  web_after  review/web/showreel-65-lazy-v2.regrade-study.jpg         tech_after review/tech/showreel-tech-ear-note-v2.regrade.jpg
  c3_after   review/c3/showreel-c3-map-heads-up-v2.regrade.jpg   web_before review/web/showreel-65-lazy-v2.t00.0.jpg (v2 at 0.0 s)
  c3_before  review/c3/showreel-c3-map-heads-up-v2.style.png (the cream v2 style frame)
When Pillow is installed the sources are read again and must give the same verdicts. Run: python3 scripts/qa/harmony-test.py"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..'); sys.path.insert(0, HERE)
import harmony as h

bad = 0
def ok(n, c, extra=''):
    global bad; bad += not c; print(('PASS ' if c else 'FAIL ') + n + (f'  [{extra}]' if extra else ''))

def run(frame, ch, pal=None):
    st, msg, d = h.check_stills([frame], pal or h.CHANNEL[ch]); return st, msg, d

def failed(d): return {k for k, v in d['ok'].items() if not v}

FX = dict(np.load(os.path.join(HERE, 'harmony-fixtures.npz')))
SRC = {'web_after': 'review/web/showreel-65-lazy-v2.regrade-study.jpg', 'tech_after': 'review/tech/showreel-tech-ear-note-v2.regrade.jpg',
       'c3_after': 'review/c3/showreel-c3-map-heads-up-v2.regrade.jpg', 'web_before': 'review/web/showreel-65-lazy-v2.t00.0.jpg',
       'c3_before': 'review/c3/showreel-c3-map-heads-up-v2.style.png'}
try:
    from PIL import Image
    for k, p in SRC.items():
        FX[k + '_src'] = np.asarray(Image.open(os.path.join(ROOT, p)).convert('RGB').resize((270, 480), Image.BOX))
except ImportError: print('note: Pillow not installed; the sources are judged from the fixture file only')

for tag in ('', '_src'):
    if 'web_after' + tag not in FX: continue
    w = ' (source)' if tag else ''
    for ch in ('web', 'tech', 'c3'):
        st, msg, d = run(FX[f'{ch}_after{tag}'], ch); ok(f'{ch} re-grade (after) PASSES{w}', st == 'PASS', msg[:140])
    st, msg, d = run(FX['web_before' + tag], 'web'); ok(f'web v2 before frame fails H1 or H2 (violet / red / peach spread){w}', st == 'FAIL' and failed(d) & {'H1', 'H2'}, msg[:140])
    st, msg, d = run(FX['c3_before' + tag], 'c3'); ok(f'Turns Out cream v2 fails H2 and H4 (p99 0.20, range 0.46){w}', st == 'FAIL' and {'H2', 'H4'} <= failed(d), msg[:140])

grey = np.full((480, 270, 3), 128, np.uint8)
st, msg, d = run(grey, 'web'); ok('a flat grey frame fails H3 and H4', st == 'FAIL' and {'H3', 'H4'} <= failed(d), msg[:140])
toy = np.zeros((480, 270, 3), np.uint8); toy[:] = (20, 22, 30)   # a slate ground with pure primary blocks (C 0.26-0.32), 9 % of the frame each
for i, c in enumerate([(255, 0, 0), (0, 255, 0), (0, 0, 255)]): toy[140 + i * 80:200 + i * 80, 30:240] = c
toy[20:60, 20:250] = 235
st, msg, d = run(toy, 'web'); ok('a toy-saturated frame (pure primaries) fails H2', st == 'FAIL' and 'H2' in failed(d), msg[:140])

# a reel of samples: 6 harmonised frames and 1 off-palette one still pass H1 (80 %+ of samples), and the palette comes from qa.palette
F = np.stack([FX['web_after']] * 6 + [FX['web_before']]); st, msg, d = h.check_frames(F, 2, h.CHANNEL['web'])
ok('one off frame in seven does not fail H1 (80 %+ of samples)', 'H1' not in failed(d), msg[:100])
pal, src = h.palette_of({'palette': 'black', 'qa': {'palette': {'lead': '#62d286'}}}, 'web'); ok('qa.palette wins over the kit palette name', pal == {'lead': '#62d286'}, src)
pal, src = h.palette_of({'palette': 'black'}, 'tech'); ok('no palette object -> the channel palette', pal is h.CHANNEL['tech'], src)
st, msg, d = run(FX['web_after'], 'web', {'lead': '#62d286'}); ok('the palette matters: the web re-grade against a green-only palette fails H1', 'H1' in failed(d))
st, msg, d = run(FX['web_after'], 'web'); ok('the line reads like the others', msg.startswith('H1 ') and ', H2 p99 ' in msg and ', H6 ' in msg and 'H7 ' in msg, msg[:90])

print(f'HARMONY TEST: {bad} failed' if bad else 'HARMONY TEST: all passed'); sys.exit(1 if bad else 0)
