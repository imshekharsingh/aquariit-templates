#!/usr/bin/env python3
"""Reference lab v3 (owner-approved 29 Nov 2026): four more measures for scripts/qa/ref-lab.py (it loads this file and prints these lines next to the v2 lines).

  1. CAPTIONS     tesseract words at 4 fps on the cropped reel (first 50 s): where text sits (3x3 grid, share of word-samples), share of frames with text,
                  words on screen at once, new words a second, and whether a highlighted word moves through a line (word-by-word highlight), words appear one
                  by one in a line (build-up) or lines arrive whole. Highlight = one word in a line of 3+ words whose ink / background colour differs from the others.
  2. TEXT SIZES   the same OCR boxes at the key moments: largest and median word-box height in px at 1080 wide (box height = ascender to descender, a little
                  over the cap height) and the keyword-to-body ratio (largest / median). Words under 55 confidence are ignored.
  3. MUSIC BEAT   onset strength outside the voice band (below 220 Hz and above 3.6 kHz), autocorrelation -> tempo 70-180 BPM and its strength, a beat grid
                  fitted to the onsets, and the share of cuts and big actions (moves over 20 % of the frame) within 80 ms of a beat, next to the share chance alone gives.
  4. PERFORMANCE  the phone screen recording's own Instagram UI, read BEFORE the crop: likes / comments / shares in the button column on the right and a
                  "views" or "plays" line at the bottom; "not shown" when nothing reads.
Python 3 + numpy + ffmpeg; tesseract for 1, 2 and 4 (each says "OCR not available" and goes on without it). No PIL: frames reach tesseract as PGM files.
"""
import concurrent.futures as cf, math, os, re, shutil, subprocess, tempfile
import numpy as np

OCR_W = 540            # OCR frame width (the reel crop is scaled to this; boxes are scaled back to 1080)
OCR_FPS = 4
OCR_MAX_S = 50
MIN_CONF = 55
BEAT_LAG = 0.009       # seconds added to beat times: the 120 BPM test (ref-lab-v3-test.py) put actions 9 ms after the fitted grid
BEAT_WIN = 0.08
FRAME_H = 256          # STFT hop at 22050 Hz
SR = 22050


def have_tesseract():
    return shutil.which('tesseract') is not None


# ---------------------------------------------------------------- OCR helpers
def _pgm(path, g):
    with open(path, 'wb') as f:
        f.write(b'P5\n%d %d\n255\n' % (g.shape[1], g.shape[0])); f.write(g.tobytes())


def _tess(path):
    env = dict(os.environ, OMP_THREAD_LIMIT='1')
    tsv = subprocess.run(['tesseract', path, '-', '--psm', '11', 'tsv'], capture_output=True, text=True, env=env).stdout
    out = []
    for row in tsv.splitlines()[1:]:
        c = row.split('\t')
        if len(c) < 12 or not c[11].strip():
            continue
        try:
            conf = float(c[10]); l, t, w, h = (int(c[i]) for i in (6, 7, 8, 9))
        except ValueError:
            continue
        out.append((c[11].strip(), conf, l, t, l + w, t + h))
    return out


def _iou(a, b):
    ix = max(0, min(a[4], b[4]) - max(a[2], b[2])); iy = max(0, min(a[5], b[5]) - max(a[3], b[3])); i = ix * iy
    u = (a[4] - a[2]) * (a[5] - a[3]) + (b[4] - b[2]) * (b[5] - b[3]) - i
    return i / u if u > 0 else 0.0


def ocr_frame(rgb, td, tag):
    """Words on one RGB frame (H, W, 3 uint8): gray and inverted (light type on dark ground), merged. (text, conf, l, t, r, b) in frame pixels."""
    g = (rgb[..., 0] * 0.299 + rgb[..., 1] * 0.587 + rgb[..., 2] * 0.114).astype(np.uint8)
    res = []
    for k, im in enumerate((g, 255 - g)):
        p = os.path.join(td, f'{tag}-{k}.pgm'); _pgm(p, im); res += _tess(p); os.unlink(p)
    res = [w for w in res if w[1] >= MIN_CONF and (len(re.sub(r'[^A-Za-z0-9]', '', w[0])) >= 2 or re.fullmatch(r'\d', w[0]))
           and (w[5] - w[3]) >= 5 and (w[4] - w[2]) <= 14 * (w[5] - w[3])]
    res.sort(key=lambda w: -w[1]); keep = []
    for w in res:
        if not any(_iou(w, k) > 0.4 for k in keep):
            keep.append(w)
    return keep


def _lines(words):
    """Group words into lines by their vertical centre; each line sorted left to right."""
    out = []
    for w in sorted(words, key=lambda w: (w[3] + w[5]) / 2):
        yc = (w[3] + w[5]) / 2; h = w[5] - w[3]
        for ln in out:
            if abs(yc - ln['yc']) < 0.6 * max(h, ln['h']):
                ln['w'].append(w); ln['yc'] = float(np.mean([(x[3] + x[5]) / 2 for x in ln['w']])); ln['h'] = max(ln['h'], h); break
        else:
            out.append({'w': [w], 'yc': yc, 'h': h})
    for ln in out:
        ln['w'].sort(key=lambda w: w[2])
    return out


def _feat(rgb, w):
    """Ink colour (median of the pixels far from the ground) and ground colour (median of a 4 px ring around the word box) of one word."""
    H, W = rgb.shape[:2]; m = 4
    l, t, r, b = max(w[2], 0), max(w[3], 0), min(w[4], W), min(w[5], H)
    L, T, R, B = max(l - m, 0), max(t - m, 0), min(r + m, W), min(b + m, H)
    px = rgb[t:b, l:r].reshape(-1, 3).astype(np.float32)
    if len(px) < 12:
        return None
    ring = np.concatenate([rgb[T:t, L:R].reshape(-1, 3), rgb[b:B, L:R].reshape(-1, 3), rgb[t:b, L:l].reshape(-1, 3), rgb[t:b, r:R].reshape(-1, 3)]).astype(np.float32)
    bg = np.median(ring, axis=0) if len(ring) >= 8 else np.median(px, axis=0)
    d = np.linalg.norm(px - bg, axis=1); ink = px[d > 80]
    return np.concatenate([np.median(ink, axis=0) if len(ink) >= 6 else bg, bg])


def accent_index(rgb, ln):
    """Index of the one word in a 3+ word line whose ink / background colour differs from the rest, else -1."""
    if len(ln['w']) < 3:
        return -1
    f = [_feat(rgb, w) for w in ln['w']]
    if any(x is None for x in f):
        return -1
    F = np.stack(f); mid = np.median(F, axis=0); dev = np.linalg.norm(F - mid, axis=1)
    order = np.argsort(-dev)
    return int(order[0]) if dev[order[0]] > 90 and dev[order[1]] < 45 else -1


def _worker(i, rgb, scale, td):
    words = ocr_frame(rgb, td, f's{i}')
    lines = [{'words': [w[0].lower() for w in ln['w']], 'yc': ln['yc'], 'h': ln['h'], 'acc': accent_index(rgb, ln), 'n': len(ln['w'])} for ln in _lines(words)]
    return {'t': i / OCR_FPS, 'words': [(w[0], w[1], w[2] * scale, w[3] * scale, w[4] * scale, w[5] * scale) for w in words], 'lines': lines}


def ocr_samples(path, crop, dur):
    """OCR samples (OCR_FPS) of the cropped reel; None when tesseract is missing. Frames are streamed, 8 in flight."""
    if not have_tesseract():
        return None
    cw, ch = crop[2], crop[3]; H = max(2, int(round(OCR_W * ch / cw / 2)) * 2)
    vf = f'crop={cw}:{ch}:{crop[0]}:{crop[1]},fps={OCR_FPS},scale={OCR_W}:{H}:flags=area,format=rgb24'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-t', f'{min(dur, OCR_MAX_S):.2f}', '-i', path, '-vf', vf, '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    n = OCR_W * H * 3; res = []; scale = 1080.0 / OCR_W
    with tempfile.TemporaryDirectory() as td, cf.ThreadPoolExecutor(4) as ex:
        pend = []; i = 0
        while True:
            b = p.stdout.read(n)
            if len(b) < n:
                break
            pend.append(ex.submit(_worker, i, np.frombuffer(b, np.uint8).reshape(H, OCR_W, 3), scale, td)); i += 1
            if len(pend) >= 8:
                res.append(pend.pop(0).result())
        res += [f.result() for f in pend]
    p.stdout.close(); p.wait()
    return {'samples': res, 'H': H * scale, 'W': 1080.0}


# ---------------------------------------------------------------- 1. captions and on-screen words
def captions(S):
    """S = ocr_samples(). Heatmap, share of frames with text, words at once, new words a second, highlight kind."""
    smp = S['samples']; n = len(smp)
    if not n:
        return None
    W, H = S['W'], S['H']; grid = np.zeros((3, 3)); txt = 0; on = []; new = 0; prev = set()
    for s in smp:
        cur = set()
        for w in s['words']:
            cx, cy = (w[2] + w[4]) / 2, (w[3] + w[5]) / 2
            grid[min(2, int(cy / H * 3)), min(2, int(cx / W * 3))] += 1
            cur.add((w[0].lower(), int(cx // 120), int(cy // 120)))
        if s['words']:
            txt += 1; on.append(len(s['words']))
        new += len(cur - prev); prev = cur
    dur = n / OCR_FPS
    heat = (grid / grid.sum() * 100) if grid.sum() else grid
    # tracks of 3+ word lines across samples
    tracks = []
    for s in smp:
        for ln in s['lines']:
            if ln['n'] < 3:
                continue
            ws = set(ln['words']); hit = None
            for tr in tracks:
                if s['t'] - tr['last'] <= 0.6 and abs(ln['yc'] - tr['yc']) < max(ln['h'], tr['h']) * 1.2 and len(ws & tr['ws']) / max(len(ws | tr['ws']), 1) >= 0.4:
                    hit = tr; break
            if hit is None:
                hit = {'ws': set(), 'yc': ln['yc'], 'h': ln['h'], 's': [], 'last': s['t']}; tracks.append(hit)
            hit['ws'] |= ws; hit['last'] = s['t']; hit['yc'] = ln['yc']; hit['s'].append((s['t'], ln['acc'], ln['n']))
    moving = build = static = 0
    for tr in tracks:
        if len(tr['s']) < 3:
            continue
        acc = [a for _, a, _ in tr['s'] if a >= 0]; ns = [k for _, _, k in tr['s']]
        changes = sum(1 for i in range(1, len(acc)) if acc[i] != acc[i - 1])
        if changes >= 2 and len(set(acc)) >= 2:
            moving += 1
        elif len(acc) >= max(3, 0.6 * len(tr['s'])):
            static += 1
        if sum(1 for i in range(1, len(ns)) if ns[i] > ns[i - 1]) >= 2:
            build += 1
    longtr = sum(1 for tr in tracks if len(tr['s']) >= 3)
    kinds = []
    if moving:
        kinds.append(f'word-by-word highlight ({moving} lines)')
    if build:
        kinds.append(f'words appear one by one ({build} lines)')
    if static:
        kinds.append(f'one static accent word ({static} lines)')
    if not kinds:
        kinds.append('whole lines (no moving highlight)' if longtr else 'no 3+ word caption lines read')
    cell = np.unravel_index(int(np.argmax(heat)), heat.shape) if grid.sum() else None
    return {'text_share': txt / n, 'words_on': float(np.mean(on)) if on else 0.0, 'new_words_s': new / max(dur, 0.1), 'heat': heat, 'kind': '; '.join(kinds),
            'moving': moving, 'build': build, 'peak': (['top', 'middle', 'bottom'][cell[0]] + ' ' + ['left', 'centre', 'right'][cell[1]]) if cell else '-', 'n': n}


def captions_lines(label, c):
    if not c:
        return [f'CAPTIONS {label}: no OCR samples']
    rows = ['top', 'middle', 'bottom']
    heat = ' | '.join(f'{rows[r]} {c["heat"][r][0]:.0f} {c["heat"][r][1]:.0f} {c["heat"][r][2]:.0f}' for r in range(3))
    return [f'CAPTIONS {label}: text on {c["text_share"] * 100:.0f} % of {c["n"]} samples (4 a second), {c["words_on"]:.1f} words on screen when there is text, {c["new_words_s"]:.1f} new words a second; '
            f'caption style: {c["kind"]} (4 fps: changes faster than 4 a second undercount)',
            f'TEXTMAP {label} (share of words, left / centre / right in thirds): {heat}; most text: {c["peak"]}']


# ---------------------------------------------------------------- 2. text sizes at the key moments
def text_sizes(S, windows):
    """windows = [(t0, t1)]. Per window largest and median word-box height (px at 1080 wide); overall medians and the ratio."""
    out = []
    for t0, t1 in windows:
        hs = {}
        for s in S['samples']:
            if t0 <= s['t'] < t1:
                for w in s['words']:
                    hs[(w[0].lower(), int(w[2] // 100), int(w[3] // 100))] = max(hs.get((w[0].lower(), int(w[2] // 100), int(w[3] // 100)), 0), w[5] - w[3])
        v = sorted(hs.values())
        if len(v) >= 2:
            out.append({'t0': t0, 'n': len(v), 'max': v[-1], 'med': float(np.median(v)), 'ratio': v[-1] / max(float(np.median(v)), 1)})
        elif len(v) == 1:
            out.append({'t0': t0, 'n': 1, 'max': v[0], 'med': v[0], 'ratio': 1.0})
    if not out:
        return None
    return {'per': out, 'max': float(np.median([o['max'] for o in out])), 'med': float(np.median([o['med'] for o in out])), 'ratio': float(np.median([o['ratio'] for o in out]))}


def sizes_lines(label, z):
    if not z:
        return [f'TEXTSIZE {label}: no words read at the key moments']
    return [f'TEXTSIZE {label}: largest word box {z["max"]:.0f} px, median {z["med"]:.0f} px at 1080 wide (medians over {len(z["per"])} key moments), keyword-to-body ratio {z["ratio"]:.1f}; '
            + ', '.join(f'{o["t0"]:.1f} s: {o["max"]:.0f}/{o["med"]:.0f} px ({o["n"]} words)' for o in z['per'])]


# ---------------------------------------------------------------- 3. music beat
def _audio(path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(p.stdout[:len(p.stdout) // 4 * 4], np.float32)


def onset_env(y):
    """Spectral flux in the bed bands (below 220 Hz, above 3.6 kHz), 1024 window, hop FRAME_H. Frame i is centred at (i * hop + 512) / SR."""
    if len(y) < 4096:
        return None
    win = np.hanning(1024).astype(np.float32)
    idx = np.arange(0, len(y) - 1024, FRAME_H)
    X = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, 1024)[idx] * win, axis=1))
    f = np.fft.rfftfreq(1024, 1 / SR); band = (f < 220) | (f > 3600)
    L = np.log1p(30 * X[:, band]); d = np.maximum(L[1:] - L[:-1], 0).sum(axis=1)
    e = np.concatenate([[0], d]); k = int(0.5 * SR / FRAME_H)
    e = e - np.convolve(e, np.ones(k) / k, mode='same')
    return np.maximum(e, 0)


def tempo(e):
    fps = SR / FRAME_H; e = e - e.mean()
    if len(e) < 3 * fps or not np.any(e):
        return None
    n = 1 << int(math.ceil(math.log2(len(e) * 2)))
    ac = np.fft.irfft(np.abs(np.fft.rfft(e, n)) ** 2)[:len(e)]; ac = ac / max(ac[0], 1e-9)
    lo, hi = int(fps * 60 / 180), int(fps * 60 / 70)
    best = None
    for L in range(max(lo, 2), min(hi, len(ac) // 2 - 1)):
        s = ac[L] + 0.5 * ac[2 * L] + (0.25 * ac[L // 2] if L // 2 > 1 else 0)
        if ac[L] >= ac[L - 1] and ac[L] >= ac[L + 1] and (best is None or s > best[0]):
            best = (s, L)
    if best is None:
        return None
    L = best[1]; a, b, c = ac[L - 1], ac[L], ac[L + 1]
    off = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0.0
    T = L + off
    return {'bpm': 60.0 * fps / T, 'period_s': T / fps, 'strength': float(ac[L])}


def beat_times(e, T_s, dur):
    fps = SR / FRAME_H; T = T_s * fps; best = (-1, 0.0)
    for ph in np.arange(0, T, 0.5):
        ks = np.arange(ph, len(e) - 1, T).round().astype(int)
        s = float(e[ks].sum()) / max(len(ks), 1)
        if s > best[0]:
            best = (s, ph)
    t0 = (best[1] + 512 / FRAME_H) / fps + BEAT_LAG
    return [t0 + k * T_s for k in range(int(-t0 / T_s) - 1, int((dur - t0) / T_s) + 2) if t0 + k * T_s >= -0.05]


def beat_study(path, onset_times, dur):
    """Tempo, strength, beat grid and the share of onset_times (cuts, big actions; seconds) within BEAT_WIN of a beat. None without audio."""
    y = _audio(path)
    e = onset_env(y) if len(y) else None
    if e is None:
        return None
    tp = tempo(e)
    if tp is None:
        return {'bpm': None, 'strength': 0.0}
    bt = np.array(beat_times(e, tp['period_s'], dur))
    r = dict(tp); r['n_on'] = len(onset_times)
    if len(onset_times):
        off = np.array([float((bt - t)[np.argmin(np.abs(bt - t))]) for t in onset_times])
        r['share'] = float(np.mean(np.abs(off) <= BEAT_WIN)) * 100; r['offset_ms'] = float(np.median(-off)) * 1000
    r['chance'] = min(1.0, 2 * BEAT_WIN / tp['period_s']) * 100
    return r


def onsets_for_beat(cut_frames, moves, fps=30.0):
    """Cuts (frame numbers at 30 fps) and big moves (travel over 20 %), seconds, merged within 0.1 s."""
    ts = sorted([f / fps for f in cut_frames] + [m['start'] for m in moves if m['travel'] >= 20]); out = []
    for t in ts:
        if not out or t - out[-1] > 0.1:
            out.append(t)
    return out


def beat_lines(label, b):
    if b is None:
        return [f'BEAT {label}: no audio track']
    if b.get('bpm') is None:
        return [f'BEAT {label}: too short or silent for a tempo estimate']
    steady = b['strength'] >= 0.15
    t = (f'BEAT {label}: tempo {b["bpm"]:.0f} BPM (strength {b["strength"]:.2f}: {"a steady pulse" if steady else "WEAK, treat the tempo as a guess"}; the onsets come from the mixed track outside the voice band)')
    if 'share' in b:
        t += (f'; {b["share"]:.0f} % of {b["n_on"]} cuts and big actions land within {BEAT_WIN * 1000:.0f} ms of a beat (chance alone {b["chance"]:.0f} %), '
              f'median offset {b["offset_ms"]:+.0f} ms ({"actions after the beat" if b["offset_ms"] > 5 else "actions before the beat" if b["offset_ms"] < -5 else "on the beat"})')
    else:
        t += '; no cuts or big actions to compare'
    return [t]


# ---------------------------------------------------------------- 4. performance numbers on the phone UI
COUNT = re.compile(r'^\d[\d,.]*[KkMm]?$')


def _frame_png_rgb(path, t, w):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', path, '-frames:v', '1', '-vf', f'scale={w}:-2:flags=area,format=rgb24', '-f', 'rawvideo', '-'], capture_output=True)
    return p.stdout


def performance(path, pw, ph, dur):
    """Counts from the Instagram UI around a phone recording (read on the uncropped frame, 1080 wide). Returns a dict or None (not a phone recording / no OCR)."""
    if ph / pw <= 2.0:
        return {'shown': False, 'why': 'not a phone screen recording'}
    if not have_tesseract():
        return {'shown': False, 'why': 'OCR not available'}
    W = 1080; H = int(round(ph * W / pw / 2)) * 2; cols, bots = [], []
    with tempfile.TemporaryDirectory() as td:
        for k, f in enumerate((0.2, 0.4, 0.6, 0.8)):
            raw = _frame_png_rgb(path, max(dur * f, 0.2), W)
            if len(raw) < W * H * 3:
                continue
            fr = np.frombuffer(raw[:W * H * 3], np.uint8).reshape(H, W, 3)
            x0, y0, y1 = int(W * 0.78), int(H * 0.40), int(H * 0.92)
            col = ocr_frame(np.ascontiguousarray(fr[y0:y1, x0:]), td, f'c{k}')
            toks = sorted([(w[3], w[0]) for w in col if COUNT.match(w[0].replace(' ', ''))])
            cols.append([t for _, t in toks])
            b0 = int(H * 0.80)
            bot = ocr_frame(np.ascontiguousarray(fr[b0:, :int(W * 0.8)]), td, f'b{k}')
            txt = ' '.join(w[0] for w in sorted(bot, key=lambda w: (w[3] // 40, w[2])))
            m = re.search(r'(\d[\d,.]*\s?[KkMm]?)\s*(views?|plays?)', txt, re.I)
            if m:
                bots.append(m.group(1).replace(' ', ''))
    names = ['likes', 'comments', 'shares']; res = {}
    for r in range(3):
        v = [c[r] for c in cols if len(c) > r]
        if v:
            res[names[r]] = max(set(v), key=v.count)
    if bots:
        res['views'] = max(set(bots), key=bots.count)
    if not res:
        return {'shown': False, 'why': 'no counts read in the button column or the caption'}
    res['shown'] = True; res['note'] = 'button column read top to bottom (a hidden count shifts the order)' if len(res) < 4 else ''
    return res


def performance_line(label, p):
    if p is None or not p.get('shown'):
        return f'PERFORMANCE {label}: not shown' + (f' ({p["why"]})' if p else '')
    parts = [f'{k} {p[k]}' for k in ('likes', 'comments', 'shares', 'views') if k in p]
    return f'PERFORMANCE {label}: ' + ', '.join(parts) + ('; ' + p['note'] if p.get('note') else '') + ('; views not shown' if 'views' not in p else '')
