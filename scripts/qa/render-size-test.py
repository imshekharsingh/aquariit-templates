#!/usr/bin/env python3
"""Fixtures for scripts/qa/render-size.py (13 Dec 2026). Synthetic stills and card tracks shaped like reel 75's three late failures:
a pale card that reads as a near-white block for 1 s (render #1 BULK), a lower third left 25 % empty (SPREAD), a card whose bouncy landing
overlaps its neighbour for 4 frames (draft #3 critic), plus the cases that must pass: a fading 'into' exit, a deliberate stack, a lone still."""
import importlib.util, json, os, sys, tempfile
import numpy as np
try: from PIL import Image
except ImportError: Image = None   # the pipeline's check job has no Pillow: the card fixtures still run
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rs', os.path.join(here, 'render-size.py')); rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
bad = []
def ok(cond, what):
    print(('PASS ' if cond else 'FAIL ') + what)
    if not cond: bad.append(what)

def frame(white=0, empty=False):   # 1080x1920: a busy dark ground, a white block of side `white` px (at 1080)
    y, x = np.mgrid[0:1920, 0:1080]; a = np.repeat((30 + 60 * (((y // 40) + (x // 40)) % 2)).astype(np.uint8)[..., None], 3, 2)   # 40 px tiles: never 'empty'
    if empty: a[1120:1580] = 30
    if white: a[300:300 + white, 200:200 + white] = 245
    return a

def stills(d, frames):
    meta = {'step': .5, 'stills': []}
    for i, a in enumerate(frames):
        f = f's{i:03d}.jpg'; Image.fromarray(a).save(os.path.join(d, f), quality=95); meta['stills'].append([i * .5, f])
    return meta

if Image is None: print('note: Pillow not installed; the BULK and SPREAD fixtures are skipped here (they run wherever preflight-all runs)')
else:
  with tempfile.TemporaryDirectory() as d:
    r = dict((c, s) for c, s, _ in rs.stills_checks(d, stills(d, [frame(), frame(200), frame(200), frame(200), frame()])))
    ok(r['BULK'] == 'FAIL', 'BULK: a 200 px near-white block (at 1080) held 1 s fails')
    ok(r['SPREAD'] == 'PASS', 'SPREAD: a filled lower third passes')
  with tempfile.TemporaryDirectory() as d:
    r = dict((c, s) for c, s, _ in rs.stills_checks(d, stills(d, [frame(), frame(200), frame(), frame(), frame()])))
    ok(r['BULK'] == 'PASS', 'BULK: one lone still over the limit (under 0.5 s) passes')
    r = dict((c, s) for c, s, _ in rs.stills_checks(d, stills(d, [frame(empty=True)] * 3)))
    ok(r['SPREAD'] == 'FAIL', 'SPREAD: an empty band across the lower third fails')
    r = dict((c, s) for c, s, _ in rs.stills_checks(d, stills(d, [frame(48)] * 3)))
    ok(r['BULK'] == 'PASS', 'BULK: a 48 px block (12 px at 270, a knob) passes')

def track(tops, ops=None, other=(40, 300, 500, 540)):   # card B under card A (A bottom 540); tops = B's top per 1/30 s frame
    fr = []
    for i, t in enumerate(tops):
        o = ops[i] if ops else 1
        fr.append([i / 30, [['#a', *other, 1], ['#b', 60, t, 480, t + 96, o]]])
    return {'width': 540, 'fps': 30, 'frames': fr}

def cards(tr, allow=()): return dict((c, (s, m)) for c, s, m in rs.card_checks(tr, allow))
r = cards(track([600] * 10 + [570, 552, 538, 537, 541, 550, 562] + [562] * 10))
ok(r['CARDS'][0] == 'FAIL', 'CARDS: a landing overshoot that overlaps the card above for 4 frames fails (settled gap 22 px)')
r = cards(track([600] * 10 + [575, 562, 552, 549, 551, 556, 562] + [562] * 10))
ok(r['CARDS'][0] == 'PASS' and 'CARDS-REST' not in r, 'CARDS: overshoot to 9 px, 22 px at rest passes')
r = cards(track([552] * 20))
ok(r['CARDS'][0] == 'PASS' and r.get('CARDS-REST', ('',))[0] == 'WARN', 'CARDS: 12 px at rest passes with a WARN (under 20 px)')
r = cards(track([600] * 10 + [530] * 3 + [500] * 6, [1] * 10 + [1, .95, .92] + [.6, .3, 0, 0, 0, 0]))
ok(r['CARDS'][0] == 'PASS', "CARDS: an 'into' exit that fades out within 0.25 s is a transition, not a seam")
r = cards(track([350] * 10))
ok(r['CARDS'][0] == 'PASS', 'CARDS: a card stacked fully over another (30 %+ overlap) is skipped')
r = cards(track([600] * 10 + [530] * 10), [['#a', '#b']])
ok(r['CARDS'][0] == 'PASS', 'CARDS: a pair named in qa.cardsAllow is skipped')
print(f'render-size test: {"ALL PASS" if not bad else str(len(bad)) + " FAIL"}')
sys.exit(1 if bad else 0)
