#!/usr/bin/env python3
"""Reference lab (owner yes 28 Nov 2026): tools that do the SEEING, so a study reads 5 measured moments instead of 100 tiny frames.

  python3 scripts/qa/ref-lab.py [--no-strips] <label>=<video> [<label>=<video> ...]

Python with ffmpeg + numpy only. Run by the "Owner answers" workflow, action refs-study, ASKS {"lab": true} (scripts/asks.mjs).
Per video it prints text lines; the key-moment strips go to stderr as "B64 <file> <base64>" log lines (scripts/media/from-log.mjs turns them back into files).
Labels that start with "ref-" are references; anything else is one of OUR reels (the scorecard compares them).

import json, os, re, shutil, subprocess, sys
               and top bar, a static bottom area) is stripped. Prints "CROP x,y,w,h" in source pixels. Every later measure uses it.
2. MOVES       main moving elements at 30 fps: changed regions tracked frame to frame; per move start, duration, travel (% of the frame),
               ease (linear / ease-out / ease-in / ease-in-out / overshoot + settle, from the speed profile) and overshoot %.
3. HITS        scripts/qa/action-count.py's sound onsets, each with its band (low < 250 Hz thud, mid 250-2k click, high > 2k tick),
               length (ms until 15 dB below its peak) and loudness against the median level (the voice or bed).
4. KEY         the 5 busiest 1-second windows (picture actions + sound hits): one strip of 6 frames over that second (cropped, 360 px each,
               time stamped) and TEXT LIFE: the largest text block in it, how it arrives (fade / scale / slide / word by word / pop) and its
               line height in px at 1080 wide.
5. SCORECARD   one table row per video with all numbers side by side, and GAP lines: the 3 largest gaps of our reels against the references.
LAB V3 (owner, 29 Nov 2026; scripts/qa/lab-v3.py, needs tesseract for text and performance): CAPTIONS (where text sits, share of frames with text, words on screen, highlight kind),
               TEXTSIZE (largest / median word box px at 1080 wide at the key moments, keyword-to-body ratio), BEAT (tempo of the bed, cuts and big actions within 80 ms of a beat
               against chance), PERFORMANCE (the Instagram UI of a phone recording read before the crop); SCORECARD 3 and COVERAGE lines for rows 5, 6, 9 and 12 of the coverage card.
LAB V2 (owner, 28-29 Nov 2026):
6. SYNC        every picture action onset (30 fps, camera removed) against the nearest sound hit: share with a hit within 40 ms / 80 ms and the median
               offset (+ = sound late, - = sound early). Audio hit times are corrected by HIT_LAG (the flux peak fires ~50 ms before the onset; measured on tone bursts).
7. BALANCE     ESTIMATES (no stem separation): voice = windows where the 300-3400 Hz envelope pulses at syllable rate (2.5-7 Hz) with pauses; effects = hits outside voice;
               "effects over voice" in dB, whether effects are quieter inside speech (ducking), and whether a music bed exists (the 10th-percentile level is audible all through).
8. CAMERA      global translation per frame by phase correlation on 180x320 grey, subtracted before counting; reports actions a second without (raw) and with compensation.
               Only translation is removed: zoom, rotation and parallax stay in the residual.
9. COLOUR      per reel a weighted 5-colour palette (k-means, 2 fps), mean hue / saturation, contrast; SAMENESS (0-100) against the channel's last 3 reels
               (--last3=<label>=<p1>,<p2>,<p3>, newest first) and the flag "looks like the last reels" over a threshold calibrated on reference-against-reference pairs.
All of it is measured from pixels and audio, with simple rules (listed in the code); the strips are there to confirm by eye.
"""
import base64, importlib.util, itertools, json, math, os, re, shutil, subprocess, sys, tempfile
import numpy as np

_spec = importlib.util.spec_from_file_location('ac', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'action-count.py'))
ac = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ac)

_spec3 = importlib.util.spec_from_file_location('lab3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lab-v3.py'))
lab3 = importlib.util.module_from_spec(_spec3); _spec3.loader.exec_module(lab3)

TW, TH, TC = 180, 320, 6          # motion frames: 180 x 320 grey, 6 px cells (30 x 53 grid)
KEYS = 5
HIT_LAG = 0.05                    # seconds: the sound onset sits this long after its spectral-flux peak (tone bursts in ref-lab-test.py)
SAME_FLOOR, SAME_CEIL = 55, 90    # limits of the calibrated "looks like the last reels" threshold


# ---------------------------------------------------------------- helpers
def probe_ffmpeg(path):
    """width, height, duration from `ffmpeg -i` when ffprobe is missing (the Tools steps fall back to a static ffmpeg without ffprobe when apt is slow; 2 Dec 2026)"""
    t = subprocess.run(['ffmpeg', '-hide_banner', '-i', path], capture_output=True, text=True).stderr
    d = re.search(r'Duration: (\d+):(\d+):([\d.]+)', t); v = re.search(r'Video:.*?(\d{2,5})x(\d{2,5})', t)
    if not d or not v: raise RuntimeError('no duration or size from ffmpeg -i')
    w, h = int(v.group(1)), int(v.group(2)); rot = re.search(r'rotation of (-?[\d.]+) degrees', t)
    if rot and abs(int(float(rot.group(1)))) % 180 == 90: w, h = h, w
    return w, h, int(d.group(1)) * 3600 + int(d.group(2)) * 60 + float(d.group(3))


def probe(path):
    if not shutil.which('ffprobe'): return probe_ffmpeg(path)
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:stream_side_data=rotation:format=duration',
                          '-of', 'json', path], capture_output=True, text=True).stdout
    j = json.loads(out); st = j['streams'][0]; w, h = int(st['width']), int(st['height'])
    rot = 0
    for sd in st.get('side_data_list', []) or []:
        rot = abs(int(float(sd.get('rotation', 0)))) % 180 or rot
    if rot == 90:
        w, h = h, w
    return w, h, float(j['format']['duration'])


def dil(m, ry, rx):
    o = m.copy()
    for dy in range(-ry, ry + 1):
        for dx in range(-rx, rx + 1):
            if dy or dx:
                s = np.zeros_like(m)
                ys, yd = (slice(dy, None), slice(0, -dy)) if dy > 0 else ((slice(0, dy), slice(-dy, None)) if dy < 0 else (slice(None), slice(None)))
                xs, xd = (slice(dx, None), slice(0, -dx)) if dx > 0 else ((slice(0, dx), slice(-dx, None)) if dx < 0 else (slice(None), slice(None)))
                s[ys, xs] = m[yd, xd]; o |= s
    return o


def comps(mask):
    """4-neighbour connected components of a boolean grid, as lists of (y, x); only active cells are visited."""
    H, W = mask.shape; seen = np.zeros_like(mask, bool); out = []
    for y, x in np.argwhere(mask):
        if seen[y, x]:
            continue
        st, cells = [(y, x)], []; seen[y, x] = True
        while st:
            cy, cx = st.pop(); cells.append((cy, cx))
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True; st.append((ny, nx))
        out.append(cells)
    return out


def med(v, default=0.0):
    return float(np.median(v)) if len(v) else default


# ---------------------------------------------------------------- 1. crop
def phone_trim(crop, pw, ph):
    """A screen recording of a phone (taller than 2:1) carries the app's own overlay on top of the reel: status bar and header on top (13 %),
    caption and account row at the bottom (14 %) and the button column on the right (14 %). Those overlays sit over changing pictures, so the
    'what changes' rule cannot see them (28 Nov run: refs 15, 16, 19 kept them); this cuts them from whatever the change rule found."""
    if ph / pw <= 2.0:
        return crop
    x, y, w, h = crop
    y0, y1, x1 = max(y, int(round(ph * 0.13 / 2) * 2)), min(y + h, int(round(ph * 0.86 / 2) * 2)), min(x + w, int(round(pw * 0.86 / 2) * 2))
    return (x, y0, x1 - x, y1 - y0)


def find_crop(path, pw, ph):
    """The reel area (x, y, w, h in source pixels) and a note. A pixel is 'reel' when it changes over time (temporal std over 4 fps)."""
    full = (0, 0, pw, ph)
    sw = 180; sh = max(2, int(round(ph * sw / pw / 2)) * 2)
    fs = list(itertools.islice(ac.frames(path, None, sw, sh, 4, np.uint8), 240))
    if len(fs) < 8:
        return full, 'too short to find a crop: full frame'
    F = np.stack(fs).astype(np.float32); sd = F.std(axis=0)
    hi = float(np.percentile(sd, 90))
    if hi < 1.5:
        return full, 'nothing moves: full frame'
    act = sd > 0.2 * hi

    def span(prof):
        ok = np.where(prof >= 0.5 * np.percentile(prof, 75))[0]
        return (int(ok[0]), int(ok[-1]) + 1) if len(ok) else (0, len(prof))
    y0, y1 = span(act.mean(axis=1)); x0, x1 = span(act[y0:y1].mean(axis=0)); y0, y1 = span(act[:, x0:x1].mean(axis=1))
    if (x1 - x0) * (y1 - y0) < 0.35 * sw * sh:
        return full, 'changing area under 35 % of the frame: full frame'
    kx, ky = pw / sw, ph / sh
    x, y, w, h = int(round(x0 * kx / 2) * 2), int(round(y0 * ky / 2) * 2), int(round((x1 - x0) * kx / 2) * 2), int(round((y1 - y0) * ky / 2) * 2)
    w, h = min(w, pw - x), min(h, ph - y)
    if w >= 0.98 * pw and h >= 0.98 * ph:
        return full, 'no static border found: full frame'
    return (x, y, w, h), f'stripped {x} px left, {pw - x - w} right, {y} top, {ph - y - h} bottom of {pw}x{ph}'


# ---------------------------------------------------------------- 2. motion tracks
def motion(path, crop):
    gh, gw = TH // TC, TW // TC
    prev, tracks, closed, fno = None, [], [], -1
    for f in ac.frames(path, crop, TW, TH, 30, np.uint8):
        fno += 1; cur = f.astype(np.int16)
        if prev is None:
            prev = cur; continue
        d = np.abs(cur - prev) > 12; prev = cur
        cnt = d[:gh * TC, :gw * TC].reshape(gh, TC, gw, TC).sum(axis=(1, 3))
        cm = cnt >= 0.1 * TC * TC
        if cm.mean() > 0.45:           # a cut or a camera move: no element tracks across it
            closed += tracks; tracks = []; continue
        regs = []
        for cells in comps(dil(cm, 1, 1)):
            ys = np.array([c[0] for c in cells]); xs = np.array([c[1] for c in cells])
            if cm[ys, xs].sum() < 2:
                continue
            w = cnt[ys, xs].astype(float) + 1e-6
            regs.append((len(cells), float(((xs + 0.5) @ w) / w.sum() * TC / TW), float(((ys + 0.5) @ w) / w.sum() * TC / TH)))
        used = set()
        for n, cx, cy in sorted(regs, reverse=True):
            best, bd = None, 0.22
            for i, t in enumerate(tracks):
                if i in used or t[-1][0] < fno - 3:
                    continue
                dd = math.hypot(cx - t[-1][1], cy - t[-1][2])
                if dd < bd:
                    best, bd = i, dd
            if best is None:
                tracks.append([(fno, cx, cy)]); used.add(len(tracks) - 1)
            else:
                tracks[best].append((fno, cx, cy)); used.add(best)
        alive = []
        for t in tracks:
            (alive if t[-1][0] >= fno - 3 else closed).append(t)
        tracks = alive
    closed += tracks
    return dedupe([m for m in (analyse_move(t) for t in closed) if m]), (fno + 1) / 30.0


def analyse_move(tr):
    f = np.array([p[0] for p in tr]); P = np.array([[p[1], p[2]] for p in tr])
    fr = np.arange(f[0], f[-1] + 1)
    if len(fr) < 6 or len(fr) > 75:
        return None
    pos = np.stack([np.interp(fr, f, P[:, 0]), np.interp(fr, f, P[:, 1])], 1)
    if len(pos) >= 5:                                      # 3-tap smoothing
        pos = np.stack([np.convolve(np.pad(pos[:, i], 1, mode='edge'), np.ones(3) / 3, mode='valid') for i in (0, 1)], 1)
    dist = np.hypot(*(pos - pos[0]).T); k = int(dist.argmax()); travel = float(dist[k])
    if travel < 0.04 or k < 4:                             # under 4 % of the frame, or too few frames to see an ease
        return None
    u = (pos[k] - pos[0]) / travel; s = (pos - pos[0]) @ u
    final, peak = float(s[-1]), float(s.max())
    over = max(0.0, peak - final) / max(peak, 1e-6) * 100 if len(s) - k > 3 else 0.0
    v = np.diff(s[:k + 1]); v = np.convolve(np.pad(v, 1, mode='edge'), np.ones(3) / 3, mode='valid')
    tp = int(np.abs(v).argmax()) / max(len(v) - 1, 1); cv = float(np.std(v) / max(abs(np.mean(v)), 1e-6))
    if over >= 5:
        ease = 'overshoot + settle'
    elif cv < 0.3:
        ease = 'linear'
    elif tp < 0.3:
        ease = 'ease-out'
    elif tp > 0.7:
        ease = 'ease-in'
    else:
        ease = 'ease-in-out'
    return {'start': float(fr[0]) / 30.0, 'dur': len(fr) / 30.0, 'travel': travel * 100, 'ease': ease, 'over': over, 'dir': u, 'end': pos[k]}


def dedupe(moves):
    """A fast element leaves two changed regions (its old and new edge) that track as two moves: keep the longer when two start together, go the same way and end near each other."""
    keep = []
    for m in sorted(moves, key=lambda x: -x['dur']):
        if not any(abs(m['start'] - k['start']) < 0.1 and float(m['dir'] @ k['dir']) > 0.9 and float(np.hypot(*(m['end'] - k['end']))) < 0.3 for k in keep):
            keep.append(m)
    return sorted(keep, key=lambda x: x['start'])


# ---------------------------------------------------------------- 3. sound hits by kind
def hit_kinds(sd):
    """Per hit: time, band, length (ms), dB against the median audible level."""
    mag, db, step = sd['mag'], sd['db'], sd['step']
    fq = np.fft.rfftfreq(1024, 1 / 16000)
    bands = [fq < 250, (fq >= 250) & (fq < 2000), fq >= 2000]
    level = med(db[sd['audible']], -30.0)
    out = []
    for i in sd['hit_idx']:
        a, b = mag[i + 1:i + 4].mean(axis=0), mag[max(i - 6, 0):max(i - 1, 1)].mean(axis=0)
        pos = np.maximum(a - b, 0) ** 2
        e = [float(pos[m].sum()) for m in bands]
        peak = float(db[i:i + 6].max()); j = i
        while j < len(db) - 1 and db[j] > peak - 15 and (j - i) * step < 1.0:
            j += 1
        out.append({'t': i * step, 'band': ('low', 'mid', 'high')[int(np.argmax(e))], 'ms': (j - i) * step * 1000, 'db': peak - level})
    return out


# ---------------------------------------------------------------- 4. key moments and text life
def grab(path, crop, t0, t1, w, h, fps=30):
    vf = f'crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]},fps={fps},scale={w}:{h},format=gray'
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(t0, 0):.3f}', '-t', f'{t1 - max(t0, 0):.3f}', '-i', path, '-vf', vf, '-f', 'rawvideo', '-'], capture_output=True)
    n = w * h; b = p.stdout
    return np.frombuffer(b[:len(b) // n * n], np.uint8).reshape(-1, h, w).astype(np.float32)


def text_life(G):
    """The largest text-like block in the frames G (T, H, W) and how it arrives. Text-like = dense strong edges in a wide, low box."""
    T, H, W = G.shape
    gx = np.zeros_like(G); gx[:, :, 1:] = np.abs(G[:, :, 1:] - G[:, :, :-1])
    gy = np.zeros_like(G); gy[:, 1:, :] = np.abs(G[:, 1:, :] - G[:, :-1, :])
    E = (gx + gy) > 60
    cs = 4; gh, gw = H // cs, W // cs
    cellE = E[:, :gh * cs, :gw * cs].reshape(T, gh, cs, gw, cs).mean(axis=(2, 4)) > 0.12
    best = None
    for t in range(0, T, 3):
        for cells in comps(dil(cellE[t], 1, 2)):
            ys = [c[0] for c in cells]; xs = [c[1] for c in cells]
            bw, bh = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
            ink = sum(1 for y, x in cells if cellE[t, y, x]); fill = ink / (bw * bh)
            if bw < 6 or bh < 2 or bw / bh < 1.5 or (bw > 0.92 * gw and bh > 0.3 * gh) or not 0.12 <= fill <= 0.85:
                continue
            if best is None or ink > best[0]:
                best = (ink, min(xs), min(ys), max(xs) + 1, max(ys) + 1)
    if best is None:
        return None
    _, cx0, cy0, cx1, cy1 = best
    x0, y0, x1, y1 = max(cx0 * cs - 8, 0), max(cy0 * cs - 8, 0), min(cx1 * cs + 8, W), min(cy1 * cs + 8, H)
    cnt = np.zeros(T); xl = np.zeros(T); xr = np.zeros(T); yt = np.zeros(T); yb = np.zeros(T); con = np.zeros(T)
    for t in range(T):
        e = E[t, y0:y1, x0:x1]; cnt[t] = e.sum()
        cols = np.where(e.sum(axis=0) >= 2)[0]; rows = np.where(e.sum(axis=1) >= 2)[0]
        if len(cols) and len(rows):
            xl[t], xr[t], yt[t], yb[t] = cols[0], cols[-1] + 1, rows[0], rows[-1] + 1
        g = G[t, y0:y1, x0:x1]; con[t] = np.percentile(g, 95) - np.percentile(g, 5)
    mx = cnt.max()
    full = int(np.argmax(cnt >= 0.9 * mx)); first = int(np.argmax(cnt >= 0.2 * mx))
    # size: the tallest text line of the settled frame (ink rows), at 1080 wide
    e = E[full, y0:y1, x0:x1]; rows = e.sum(axis=1) >= 2; runs, run = [], 0
    for r in list(rows) + [False]:
        if r:
            run += 1
        elif run:
            runs.append(run); run = 0
    scale = 1080.0 / W
    out = {'box': (int((x1 - x0) * scale), int((y1 - y0) * scale)), 'line_px': int(max(runs or [0]) * scale), 'arrive_s': 0.0, 'how': 'unclear'}
    if cnt[0] >= 0.9 * mx:
        out['how'] = 'already on screen (arrived before this window)'; return out
    n = full - first + 1; out['arrive_s'] = n / 30.0
    w = xr - xl; h = np.maximum(yb - yt, 1)
    seg = slice(first, full + 1)
    hr = float(h[full] / h[first]); cxs = float((xl[full] + xr[full]) / 2 - (xl[first] + xr[first]) / 2) / W; cys = float((yt[full] + yb[full]) / 2 - (yt[first] + yb[first]) / 2) / H
    jumps = int(np.sum(np.diff(xr[seg]) > 0.06 * max(w[full], 1))) if n > 2 else 0
    left_ok = abs(xl[full] - xl[first]) < 0.04 * W and 0.85 < hr < 1.18
    cr = float(con[first] / max(con[full], 1e-6))
    if n <= 2:
        out['how'] = 'pop (in 1-2 frames)'
    elif jumps >= 3 and left_ok:
        out['how'] = 'word by word / typed'
    elif hr >= 1.25 or hr <= 0.8:
        out['how'] = f'scale ({"grows" if hr > 1 else "shrinks"} {abs(hr - 1) * 100:.0f} %)'
    elif abs(cxs) >= 0.04 or abs(cys) >= 0.04:
        out['how'] = 'slide ' + ('right' if cxs >= 0.04 else 'left' if cxs <= -0.04 else 'down' if cys > 0 else 'up')
    elif cr < 0.6:
        out['how'] = 'fade'
    return out


def pick_keys(dur, onsets_pic, hits):
    """The KEYS busiest 1-second windows (score, picture actions, sound hits, start s), in time order."""
    cand = []
    for k in range(0, max(int((dur - 1) * 2), 0) + 1):
        t0 = k / 2.0
        a = sum(onsets_pic[int(t0 * 10):int(t0 * 10) + 10]); s = sum(1 for h in hits if t0 <= h['t'] < t0 + 1)
        cand.append((a + s, a, s, t0))
    picked = []
    for sc, a, s, t0 in sorted(cand, key=lambda c: (-c[0], c[3])):
        if sc and all(abs(t0 - p[3]) >= 1.0 for p in picked):
            picked.append((sc, a, s, t0))
        if len(picked) == KEYS:
            break
    picked.sort(key=lambda p: p[3])
    return picked


def key_moments(path, crop, dur, onsets_pic, hits, strips, tmp, label):
    """The KEYS busiest 1-second windows: picture action onsets + sound hits; each a strip of 6 frames and a text-life line."""
    cw, ch = crop[2], crop[3]; th = max(2, int(round(360 * ch / cw / 2)) * 2)
    picked = pick_keys(dur, onsets_pic, hits)
    picked.sort(key=lambda p: p[3]); lines, sizes, hows = [], [], []
    for n, (sc, a, s, t0) in enumerate(picked, 1):
        kinds = {b: sum(1 for h in hits if t0 <= h['t'] < t0 + 1 and h['band'] == b) for b in ('low', 'mid', 'high')}
        txt = ''
        try:
            G = grab(path, crop, t0 - 0.6, t0 + 1.2, 360, th)
            tl = text_life(G) if len(G) >= 6 else None
        except Exception as e:                       # a failed text read must not stop the study
            tl = None; txt = f' (text read failed: {e})'
        if tl:
            sizes.append(tl['line_px']); hows.append(tl['how'].split(' (')[0])
            txt = f"TEXT: arrives {tl['how']}" + (f" in {tl['arrive_s']:.2f} s" if tl['arrive_s'] else '') + f", block {tl['box'][0]}x{tl['box'][1]} px, line height {tl['line_px']} px at 1080 wide"
        elif not txt:
            txt = 'TEXT: no text block found'
        name = f'lab-{label}-km{n}-t{t0:.1f}.jpg'; out = os.path.join(tmp, name)
        vf = f'crop={cw}:{ch}:{crop[0]}:{crop[1]},fps=6,scale=360:-2,setpts=PTS+{t0:.3f}/TB,'
        stamp = "drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,"
        for extra in (stamp, ''):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-t', '1', '-i', path, '-vf', vf + extra + 'tile=6x1', '-frames:v', '1', '-q:v', '6', out],
                           capture_output=True)
            if os.path.exists(out):
                break
        if strips and os.path.exists(out):
            with open(out, 'rb') as fh:
                print(f'B64 {name} {base64.b64encode(fh.read()).decode()}', file=sys.stderr)
        lines.append(f'KEY {label} {n} at {t0:.1f}-{t0 + 1:.1f} s: {a} picture actions, {s} sound hits (low {kinds["low"]} / mid {kinds["mid"]} / high {kinds["high"]}); strip {name} (6 frames, 0.17 s apart); {txt}')
    return lines, sizes, hows


# ---------------------------------------------------------------- 6. camera-compensated actions (30 fps)
def phase_candidates(a, b, win, n=3):
    """Whole-pixel translation candidates of b against a by phase correlation: b(y, x) ~ a(y - dy, x - dx). The n strongest peaks as (dy, dx, peak 0-1)."""
    A = np.fft.rfft2(a * win); B = np.fft.rfft2(b * win)
    R = B * np.conj(A); R /= np.abs(R) + 1e-6
    r = np.fft.irfft2(R, s=a.shape); H, W = a.shape; out = []
    for _ in range(n):
        py, px = np.unravel_index(int(r.argmax()), r.shape); out.append(((py if py < H // 2 else py - H), (px if px < W // 2 else px - W), float(r[py, px])))
        r[max(py - 2, 0):py + 3, max(px - 2, 0):px + 3] = -1
    return out


def best_shift(a, b, win):
    """The camera translation of this frame pair: of the correlation peaks (and no shift) the one that leaves the smallest difference over the area still inside both frames.
    A static overlay (caption, UI frame) votes for 'no shift' in the correlation but costs little in the residual, so the residual decides; a shift must cut the difference by a quarter."""
    def resid(dy, dx):
        d = np.abs(b - np.roll(a, (dy, dx), axis=(0, 1))); H, W = d.shape
        return float(d[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)].mean())
    base = resid(0, 0); best = (0, 0)
    for dy, dx, pk in phase_candidates(a, b, win):
        if (dy or dx) and abs(dy) <= 40 and abs(dx) <= 40 and pk >= 0.05:
            e = resid(dy, dx)
            if e < 0.75 * base and e < resid(*best) - 1e-6:
                best = (dy, dx)
    return best


def shifted_diff(prev, cur, dy, dx):
    """|cur - prev moved by (dy, dx)|, with the strip that wrapped around zeroed."""
    d = np.abs(cur - np.roll(prev, (dy, dx), axis=(0, 1)))
    if dy > 0: d[:dy] = 0
    elif dy < 0: d[dy:] = 0
    if dx > 0: d[:, :dx] = 0
    elif dx < 0: d[:, dx:] = 0
    return d


def actions30(path, crop):
    """One 30 fps pass, the picture measure of action-count.py (12 levels, 20 px cells over 15 % or 6 % over 80 levels (ac.active_cells; the second test since 29 Nov 2026), new region = none active in the last 0.3 s, picture rows only)
    run twice: on the raw frame difference and on the difference left after the camera's translation is subtracted. Returns frame lists of picture onsets + counts."""
    W, H, C = TW, TH, 20; gy, gx = H // C, W // C
    win = np.outer(np.hanning(H), np.hanning(W)).astype(np.float32)
    top, bot = int(gy * 0.12), gy - int(gy * 0.25)
    prev, base, hist = None, [], {'raw': [], 'comp': []}
    cut_frames = []
    on = {'raw': [], 'comp': []}; cam = {'raw': 0, 'comp': 0}; n = moved = cuts = 0
    for f in ac.frames(path, crop, W, H, 30, np.float32):
        n += 1
        if prev is None:
            prev = f; continue
        d = np.abs(f - prev); m = float(d.mean()); b = float(np.median(base[-30:])) if base else m; base.append(m)
        cut = m > 40 and m > 4 * max(b, 1)
        sh = (0, 0)
        if cut:
            cuts += 1; cut_frames.append(n - 1)
        elif m > 1.0:
            sh = best_shift(prev, f, win)
            if sh != (0, 0):
                moved += 1
        for key, dd in (('raw', d), ('comp', shifted_diff(prev, f, *sh) if sh != (0, 0) else d)):
            cell = np.zeros((gy, gx), bool) if cut else ac.active_cells(dd, gy, gx, C)
            if not cut and cell.mean() > 0.45:
                cam[key] += 1; cell = np.zeros_like(cell)
            elif not cut:
                recent = np.any(np.stack(hist[key][-9:]), axis=0) if hist[key] else np.zeros_like(cell)
                for r in ac.regions(cell):
                    if any(top <= y < bot for y, _ in r) and not any(recent[y, x] for y, x in r):
                        on[key].append(n - 1)
            hist[key].append(cell)
        prev = f
    dur = n / 30.0
    return {'seconds': dur, 'raw': on['raw'], 'comp': on['comp'], 'raw_s': len(on['raw']) / max(dur, 0.1), 'comp_s': len(on['comp']) / max(dur, 0.1),
            'cam_raw': cam['raw'] / max(n, 1), 'cam_comp': cam['comp'] / max(n, 1), 'panned': moved / max(n, 1), 'cuts': cuts, 'cut_frames': cut_frames}


# ---------------------------------------------------------------- 7. sound sync
SLOW_CUES = {'swell', 'whoosh', 'resolve', 'swish'}   # slow attacks: no sharp onset to time against a frame


def effect_hits(path, sd):
    """Effect-sound onsets from the reel's cue file (<name>.cues.json next to the MP4), each matched to the mix: the spectral-flux peak within +-80 ms
    of the cue (plus HIT_LAG, as for every hit), else the cue time itself (an effect masked by the voice still starts when it was placed). None without a cue file."""
    cf = re.sub(r'(\.silent)?\.mp4$', '', path) + '.cues.json'
    if not os.path.exists(cf): return None
    try: cues = json.load(open(cf)).get('cues', [])
    except (ValueError, OSError): return None
    mag, step = sd['mag'], sd['step']; logm = np.log1p(mag); flux = np.concatenate([[0], np.maximum(logm[1:] - logm[:-1], 0).sum(axis=1)])
    med_f = float(np.median(flux)); mad = float(np.median(np.abs(flux - med_f))) or 1e-6; out = []
    for c in cues:
        if c.get('k') in SLOW_CUES or not isinstance(c.get('t'), (int, float)): continue
        t = float(c['t']); i0, i1 = max(0, int((t - .08) / step)), min(len(flux), int((t + .08) / step) + 1)
        if i1 <= i0: continue
        i = i0 + int(np.argmax(flux[i0:i1]))
        out.append(i * step + HIT_LAG if flux[i] > med_f + 4 * mad else t)
    return sorted(set(round(x, 4) for x in out)) or None


def effect_level(hits, fx, win=0.08):
    """N14 level on EFFECT hits only (studio daily 11 Dec 2026: on 66-focus the 'hits over the bed' median read +7.0 to +8.1 dB whatever the cues did,
    because most detected hits are voice syllables). Keeps the hits whose onset (t + HIT_LAG) is within `win` s of an effect cue onset from the cue file;
    returns (median dB of those hits against the median level, how many matched), or (None, 0) when no effect hit is found in the mix."""
    if not fx or not hits: return None, 0
    ft = np.array(sorted(fx)); sel = [h['db'] for h in hits if np.abs(ft - (h['t'] + HIT_LAG)).min() <= win]
    return (med(sel) if sel else None), len(sel)


def sound_sync(onset_frames, hit_times, lag=None):
    """Per distinct action onset (time = middle of the frame pair that changed): the nearest sound hit. Returns share within 40 / 80 ms, median offset (ms, + = sound late), actions with a hit within 250 ms."""
    acts = sorted({(f - 0.5) / 30.0 for f in onset_frames}); ht = np.array(sorted(hit_times)) + (HIT_LAG if lag is None else lag) if hit_times else np.array([])
    if not len(acts) or not len(ht):
        return None
    offs = np.array([float(ht[int(np.abs(ht - t).argmin())] - t) for t in acts])
    near = np.abs(offs) <= 0.25
    return {'n': len(acts), 's40': float((np.abs(offs) <= 0.04).mean() * 100), 's80': float((np.abs(offs) <= 0.08).mean() * 100), 'with_hit': float(near.mean() * 100),
            'median_ms': float(np.median(offs[near]) * 1000) if near.any() else 0.0}


# ---------------------------------------------------------------- 8. voice / effects / music balance (estimates)
def balance(sd):
    """ESTIMATES from the mixed track alone. Voice: 1.5 s windows whose 300-3400 Hz envelope pulses at 2.5-7 Hz (a third or more of its variation) and has pauses (10th-90th percentile spread over 8 dB).
    The windows are widened by 0.4 s each side (a sentence's first syllable is a sound onset too), and the voice level is its 95th-percentile level (the speech PEAK, the same definition as the Output QA SOUND DETAIL gate; it was the median until 1 Dec 2026, which put it about 7 dB lower and
    counted syllables as effects: +5.7 dB over the voice on a reel whose gate read -16.7 dB under). Effects: sound hits that start outside those windows; with speech over most of the track (our reels: 85-95 %) fewer than 3 are left and the level is NOT estimated ('fx_over_voice' None):
    in a mix with a continuous voice only the stems can tell effects from syllables, so read the SOUND DETAIL line of the render. Music bed: the 10th-percentile level is audible (over -50 dBFS) and the track is audible 85 % of the time."""
    db, mag, step = sd['db'], sd['mag'], sd['step']
    fq = np.fft.rfftfreq(1024, 1 / 16000); band = (fq >= 300) & (fq < 3400)
    env = np.sqrt((mag[:, band] ** 2).mean(axis=1)); n = len(db); win = max(int(1.5 / step), 16)
    voice = np.zeros(n, bool); hw = np.hanning(win)
    for s in range(0, max(n - win, 0) + 1, max(win // 3, 1)):
        seg = env[s:s + win]
        if len(seg) < win or db[s:s + win].mean() < -45 or np.percentile(db[s:s + win], 90) - np.percentile(db[s:s + win], 10) < 8:
            continue
        P = np.abs(np.fft.rfft((seg - seg.mean()) * hw)) ** 2; f = np.fft.rfftfreq(win, step)
        tot = P[(f >= 0.5) & (f <= 16)].sum()
        if tot > 0 and P[(f >= 2.5) & (f <= 7)].sum() / tot >= 0.33:
            voice[s + win // 3:s + 2 * win // 3 + 1] = True
    k = int(0.4 / step); wide = np.convolve(voice.astype(float), np.ones(2 * k + 1), 'same') > 0
    peaks = [(float(db[i:i + 6].max()), bool(wide[min(i, n - 1)])) for i in sd['hit_idx']]
    fx_out = [p for p, v in peaks if not v]; fx_in = [p for p, v in peaks if v]
    voice_db = float(np.percentile(db[wide], 95)) if voice.sum() > 20 else None
    floor = float(np.percentile(db, 10)); bed = floor > -50 and float(sd['audible'].mean()) >= 0.85
    o = {'voice_share': float(wide.mean() * 100), 'voice_db': voice_db, 'fx_n': len(fx_out), 'fx_db': med(fx_out) if len(fx_out) >= 3 else None,
         'bed': bed, 'bed_db': floor if bed else None}
    o['fx_over_voice'] = (o['fx_db'] - voice_db) if (voice_db is not None and o['fx_db'] is not None) else None
    o['bed_vs_voice'] = (floor - voice_db) if (bed and voice_db is not None) else None
    o['duck_db'] = (med(fx_out) - med(fx_in)) if (len(fx_out) >= 3 and len(fx_in) >= 3) else None
    return o


def balance_line(label, b):
    f = lambda v, u='dB': 'n/a' if v is None else f'{v:+.1f} {u}'
    duck = 'not measurable (too few effects inside or outside speech)' if b['duck_db'] is None else (f'YES, {b["duck_db"]:.1f} dB quieter inside speech' if b['duck_db'] >= 3 else f'no ({b["duck_db"]:+.1f} dB)')
    bed = (f'yes at {b["bed_db"]:.0f} dBFS' + ('' if b['bed_vs_voice'] is None else f' ({b["bed_vs_voice"]:+.0f} dB against the voice)')) if b['bed'] else 'no'
    return (f'BALANCE {label} (ESTIMATE from the mixed track): voice-like {b["voice_share"]:.0f} % of the time' + ('' if b['voice_db'] is None else f' at {b["voice_db"]:.0f} dBFS') +
            f'; effects outside speech {b["fx_n"]}, '+('n/a (speech covers the track; read SOUND DETAIL)' if b['fx_over_voice'] is None else f(b['fx_over_voice']))+f' against the voice; effects duck under speech: {duck}; music bed: {bed}')


# ---------------------------------------------------------------- 9. colour world
def grab_rgb(path, crop, fps=2, w=36, h=64):
    vf = f'crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]},fps={fps},scale={w}:{h},format=rgb24'
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-'], capture_output=True)
    n = w * h * 3; b = p.stdout
    return np.frombuffer(b[:len(b) // n * n], np.uint8).reshape(-1, h * w, 3)


def rgb2lab(c):
    c = np.asarray(c, np.float64) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    xyz = c @ np.array([[0.4124, 0.2126, 0.0193], [0.3576, 0.7152, 0.1192], [0.1805, 0.0722, 0.9505]]) / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], axis=-1)


def palette(px, k=5, seed=7):
    """Weighted k-means palette in Lab: list of (share, (r, g, b), lab centre), biggest first."""
    lab = rgb2lab(px); rng = np.random.default_rng(seed)
    if len(lab) > 30000:
        sel = rng.choice(len(lab), 30000, replace=False); lab, px = lab[sel], px[sel]
    cen = [lab[rng.integers(len(lab))]]
    for _ in range(k - 1):                               # k-means++ start
        d2 = np.min([((lab - c) ** 2).sum(axis=1) for c in cen], axis=0)
        cen.append(lab[rng.choice(len(lab), p=d2 / d2.sum())] if d2.sum() > 0 else lab[rng.integers(len(lab))])
    cen = np.array(cen)
    for _ in range(14):
        lbl = np.argmin(((lab[:, None, :] - cen[None]) ** 2).sum(axis=2), axis=1)
        for j in range(k):
            if (lbl == j).any():
                cen[j] = lab[lbl == j].mean(axis=0)
    lbl = np.argmin(((lab[:, None, :] - cen[None]) ** 2).sum(axis=2), axis=1)
    out = [((lbl == j).mean(), tuple(int(v) for v in px[lbl == j].mean(axis=0)), cen[j]) for j in range(k) if (lbl == j).any()]
    out.sort(key=lambda t: -t[0])
    return out


def colour_world(path, crop):
    fr = grab_rgb(path, crop)
    if not len(fr):
        return None
    px = fr.reshape(-1, 3); pal = palette(px)
    x = px.astype(np.float64) / 255.0; mx, mn = x.max(axis=1), x.min(axis=1); sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    r, g, b = x[:, 0], x[:, 1], x[:, 2]; dlt = np.maximum(mx - mn, 1e-6)
    hue = np.where(mx == r, ((g - b) / dlt) % 6, np.where(mx == g, (b - r) / dlt + 2, (r - g) / dlt + 4)) * 60
    w = sat * mx + 1e-9; hrad = np.deg2rad(hue)
    mean_hue = float(np.rad2deg(np.arctan2((w * np.sin(hrad)).sum(), (w * np.cos(hrad)).sum())) % 360)
    luma = 100 * (0.2126 * r + 0.7152 * g + 0.0722 * b)
    return {'pal': pal, 'hue': mean_hue, 'sat': float(sat.mean() * 100), 'contrast': float(np.percentile(luma, 95) - np.percentile(luma, 5)),
            'hexes': ' '.join('#%02x%02x%02x %d%%' % (c[0], c[1], c[2], round(s * 100)) for s, c, _ in pal)}


def palette_distance(a, b):
    """Symmetric mean Lab distance from each colour to the nearest colour of the other palette; weights are sqrt(share), so small accent colours still count."""
    def one(p, q):
        w = np.array([np.sqrt(s) for s, _, _ in p]); w /= w.sum()
        return float(sum(wi * min(float(np.linalg.norm(c - c2)) for _, _, c2 in q) for wi, (_, _, c) in zip(w, p)))
    return (one(a['pal'], b['pal']) + one(b['pal'], a['pal'])) / 2


def sameness(a, b):
    """0-100: 100 = the same palette, about 37 = a palette distance of 18 Lab units, near 0 = unrelated."""
    return 100.0 * math.exp(-palette_distance(a, b) / 18.0)


def video_colour(path):
    pw, ph, _ = probe(path); crop, _ = find_crop(path, pw, ph)
    return colour_world(path, phone_trim(crop, pw, ph))


# ---------------------------------------------------------------- per video
def study(label, path, strips, tmp):
    pw, ph, dur = probe(path)
    crop, note = find_crop(path, pw, ph)
    t = phone_trim(crop, pw, ph)
    if t != crop:
        crop, note = t, note + '; phone recording: app header, caption and button column cut'
    print(f'CROP {label} {crop[0]},{crop[1]},{crop[2]},{crop[3]} ({note})')
    res, onsets_pic, lines = ac.count(path, label, crop)
    print('ACTIONS ' + json.dumps(res))
    for l in lines:
        print(l)
    m = {'label': label, 'crop': f'{crop[2]}x{crop[3]}', 'seconds': res['seconds'], 'actions_s': res['picture_onsets_per_s'], 'moving': res['picture_moving_at_once'],
         'gap_s': res['longest_gap_s'], 'cuts_min': res['cuts_per_min'], 'camera': res['camera_share'], 'still': res['still_share']}
    # sound
    sd = ac.sound_hits(path); hits = []
    if sd is None:
        print(f'SOUND {label}: no audio track'); m.update(hits_s=0, low_s=0, mid_s=0, high_s=0, silence_s=res['seconds'], loud_db=0)
    else:
        hits = hit_kinds(sd); d = max(sd['dur'], 0.1); q = ac.quiet_stretch(sd)
        by = {b: sum(1 for h in hits if h['band'] == b) for b in ('low', 'mid', 'high')}
        print(f'HITS {label} {len(hits) / d:.2f} a second ({len(hits)} in {d:.1f} s): low {by["low"] / d:.2f} / mid {by["mid"] / d:.2f} / high {by["high"] / d:.2f} a second; median length {med([h["ms"] for h in hits]):.0f} ms, '
              f'median loudness {med([h["db"] for h in hits]):+.1f} dB against the median level; longest silence {q[0]:.1f} s ({q[1]:.1f}-{q[2]:.1f} s)')
        print(f'HITLIST {label} (time s:band:ms:dB) ' + ' '.join(f'{h["t"]:.2f}:{h["band"][0]}:{h["ms"]:.0f}:{h["db"]:+.0f}' for h in hits[:60]) + (' ...' if len(hits) > 60 else ''))
        m.update(hits_s=len(hits) / d, low_s=by['low'] / d, mid_s=by['mid'] / d, high_s=by['high'] / d, silence_s=q[0], loud_db=med([h['db'] for h in hits]))
    # moves
    moves, mdur = motion(path, crop)
    kinds = {}
    for mv in moves:
        kinds[mv['ease']] = kinds.get(mv['ease'], 0) + 1
    typical = max(kinds, key=kinds.get) if kinds else '-'
    m.update(moves_10s=len(moves) / max(mdur, 0.1) * 10, move_s=med([x['dur'] for x in moves]), travel=med([x['travel'] for x in moves]),
             overshoot=(sum(1 for x in moves if x['ease'].startswith('overshoot')) / len(moves) * 100) if moves else 0, ease=typical)
    print(f'MOVES {label} {len(moves)} moves ({m["moves_10s"]:.1f} per 10 s): median {m["move_s"]:.2f} s, median travel {m["travel"]:.0f} % of the frame, overshoot share {m["overshoot"]:.0f} %, typical ease {typical} '
          + '(' + ', '.join(f'{k} {v}' for k, v in sorted(kinds.items(), key=lambda kv: -kv[1])) + ')')
    for mv in sorted(moves, key=lambda x: -x['travel'])[:10]:
        print(f'  MOVE {label} at {mv["start"]:.2f} s, {mv["dur"]:.2f} s, travel {mv["travel"]:.0f} %, {mv["ease"]}, overshoot {mv["over"]:.0f} %')
    # lab v2: camera-compensated actions, sound sync, balance
    a30 = actions30(path, crop)
    m.update(raw30_s=a30['raw_s'], comp_s=a30['comp_s'], cam_raw=a30['cam_raw'], cam_comp=a30['cam_comp'])
    print(f'CAMERA {label}: actions a second at 30 fps without compensation {a30["raw_s"]:.2f}, with the camera subtracted {a30["comp_s"]:.2f}; camera frames {a30["cam_raw"] * 100:.0f} % -> {a30["cam_comp"] * 100:.0f} % '
          f'(translation found in {a30["panned"] * 100:.0f} % of frames; zoom and rotation are not removed)')
    # N14 on EFFECT sounds only (owner chat, 4 Dec 2026: 14 of 17 detected hits on the 59-label render were voice syllables, so the old median measured
    # the picture against the voice). Our own reels have <name>.cues.json next to the MP4 (seek.mjs writes it; the draft and the Showreel workflow keep it):
    # each effect cue is matched to its onset in the final mix; a reference video without a cue file keeps the old measure (every hit, syllables included).
    fx = effect_hits(path, sd) if sd is not None else None
    if fx is not None: print(f'SYNC {label}: effect cues only ({len(fx)} cue onsets from the cue file; voice syllables left out)')
    if fx and hits:   # N14 level on effect hits only (11 Dec 2026): the all-hits median measured the voice
        lv, n_fx = effect_level(hits, fx); all_db = m.get('loud_db')
        m.update(loud_db=lv, loud_all_db=all_db)
        print(f'LEVEL {label}: effect hits {("n/a" if lv is None else f"{lv:+.1f} dB")} over the median level ({n_fx} of {len(fx)} cues matched to a hit within 80 ms); '
              f'all hits incl. voice syllables {all_db:+.1f} dB (report only)')
    ss = sound_sync(a30['comp'], fx, lag=0.0) if fx else (sound_sync(a30['comp'], [h['t'] for h in hits]) if hits else None)
    if ss:
        m.update(sync40=ss['s40'], sync80=ss['s80'], sync_ms=ss['median_ms'], sync_with=ss['with_hit'])
        print(f'SYNC {label}: {ss["n"]} action onsets; a sound hit within 40 ms {ss["s40"]:.0f} %, within 80 ms {ss["s80"]:.0f} %, any hit within 250 ms {ss["with_hit"]:.0f} %; median offset {ss["median_ms"]:+.0f} ms '
              f'({"sound late" if ss["median_ms"] > 5 else "sound early" if ss["median_ms"] < -5 else "on the frame"}; {"effect cues only" if fx else "voice syllables count as hits"})')
    else:
        print(f'SYNC {label}: ' + ('no audio track' if sd is None else 'no hits or no actions to compare'))
    if sd is not None:
        bl = balance(sd); print(balance_line(label, bl))
        m.update(fx_voice=bl['fx_over_voice'], bed_db=bl['bed_db'], voice_share=bl['voice_share'])
    # key moments
    klines, sizes, hows = key_moments(path, crop, dur, onsets_pic, hits, strips, tmp, label)
    for l in klines:
        print(l)
    m.update(text_px=med(sizes), arrival=(max(set(hows), key=hows.count) if hows else '-'))
    # lab v3: captions and on-screen words, text sizes, music beat, performance (UI read on the uncropped frame)
    v3 = lab3_study(label, path, crop, (pw, ph), dur, onsets_pic, hits, moves, a30, m)
    cw = colour_world(path, crop)
    if cw:
        m.update(hue=cw['hue'], sat=cw['sat'], contrast=cw['contrast']); m['_colour'] = cw
        print(f'COLOUR {label}: palette {cw["hexes"]}; mean hue {cw["hue"]:.0f} deg, saturation {cw["sat"]:.0f} %, contrast {cw["contrast"]:.0f} %')
    coverage_lines(label, m)
    return m


# ---------------------------------------------------------------- lab v3
def lab3_study(label, path, crop, pwh, dur, onsets_pic, hits, moves, a30, m):
    """Lab v3 measures (scripts/qa/lab-v3.py). Each is wrapped: a failed read must not stop the study."""
    pw, ph = pwh
    try:
        S = lab3.ocr_samples(path, crop, dur)
    except Exception as e:
        S = None; print(f'CAPTIONS {label}: OCR failed ({type(e).__name__}: {e})')
    if S is None:
        print(f'CAPTIONS {label}: OCR not available (no tesseract); text rows left as LOOKED')
    else:
        c = lab3.captions(S)
        for l in lab3.captions_lines(label, c):
            print(l)
        if c:
            m.update(text_share=c['text_share'], words_on=c['words_on'], new_words_s=c['new_words_s'], cap_kind=c['kind'].split(' (')[0].split(';')[0], cap_peak=c['peak'], _heat=c['heat'])
        keys = [(p[3] - 0.6, p[3] + 1.2) for p in pick_keys(dur, onsets_pic, hits)]
        z = lab3.text_sizes(S, keys)
        for l in lab3.sizes_lines(label, z):
            print(l)
        if z:
            m.update(size_max=z['max'], size_med=z['med'], size_ratio=z['ratio'])
    try:
        b = lab3.beat_study(path, lab3.onsets_for_beat(a30.get('cut_frames', []), moves), dur)
    except Exception as e:
        b = None; print(f'BEAT {label}: failed ({type(e).__name__}: {e})')
    for l in lab3.beat_lines(label, b):
        print(l)
    if b and b.get('bpm'):
        m.update(bpm=b['bpm'], beat_strength=b['strength'])
        if 'share' in b:
            m.update(beat_share=b['share'], beat_chance=b['chance'], beat_ms=b['offset_ms'])
    try:
        pf = lab3.performance(path, pw, ph, dur)
    except Exception as e:
        pf = {'shown': False, 'why': f'read failed: {type(e).__name__}'}
    print(lab3.performance_line(label, pf)); m['_perf'] = pf
    return True


def coverage_lines(label, m):
    """Auto-filled MEASURED lines for rows 5, 6, 9 and 12 of the REQUIRED COVERAGE CARD (design/references.md STUDY RULES 6)."""
    if m.get('text_share') is not None:
        h = m.get('_heat')
        print(f'COVERAGE {label} row 5 captions and on-screen words: MEASURED text on {m["text_share"] * 100:.0f} % of samples, mostly {m["cap_peak"]}, {m["words_on"]:.1f} words on screen, '
              f'{m["new_words_s"]:.1f} new words a second, style: {m["cap_kind"]}; text arrival {m.get("arrival", "-")}')
    else:
        print(f'COVERAGE {label} row 5 captions and on-screen words: LOOKED (no OCR on this runner); text arrival {m.get("arrival", "-")}')
    if m.get('size_max') is not None:
        print(f'COVERAGE {label} row 6 typography: MEASURED largest word box {m["size_max"]:.0f} px, median {m["size_med"]:.0f} px at 1080 wide, keyword-to-body {m["size_ratio"]:.1f}; fonts and weights are LOOKED')
    else:
        print(f'COVERAGE {label} row 6 typography: LOOKED (no words read at the key moments); line height at key moments {m.get("text_px", 0):.0f} px')
    snd = f'{m.get("hits_s", 0):.2f} hits a second'
    if m.get('sync80') is not None:
        snd += f', {m["sync80"]:.0f} % of actions with a hit within 80 ms (median {m["sync_ms"]:+.0f} ms)'
    if m.get('fx_voice') is not None:
        bed = f'bed {m["bed_db"]:.0f} dBFS (est.)' if m.get('bed_db') is not None else 'no music bed'
        snd += f', effects {m["fx_voice"]:+.1f} dB against the voice (est.), {bed}'
    if m.get('bpm'):
        snd += f'; tempo {m["bpm"]:.0f} BPM (strength {m["beat_strength"]:.2f})'
        if m.get('beat_share') is not None:
            snd += f', {m["beat_share"]:.0f} % of cuts and big actions on a beat (chance {m["beat_chance"]:.0f} %)'
    print(f'COVERAGE {label} row 9 sound: MEASURED {snd}')
    pf = m.get('_perf')
    print(f'COVERAGE {label} row 12 performance: ' + (('MEASURED ' + lab3.performance_line(label, pf).split(': ', 1)[1]) if pf and pf.get('shown') else 'not shown' + (f' ({pf["why"]})' if pf else '')))


# ---------------------------------------------------------------- 5. scorecard
COLS = [('crop', 'crop', '{}'), ('seconds', 's', '{:.0f}'), ('actions_s', 'actions/s', '{:.2f}'), ('moving', 'moving at once', '{:.2f}'), ('gap_s', 'longest gap s', '{:.1f}'),
        ('cuts_min', 'cuts/min', '{:.0f}'), ('camera', 'camera share', '{:.2f}'), ('still', 'still share', '{:.2f}'), ('moves_10s', 'moves/10 s', '{:.1f}'),
        ('move_s', 'move s', '{:.2f}'), ('overshoot', 'overshoot %', '{:.0f}'), ('ease', 'typical ease', '{}'), ('hits_s', 'hits/s', '{:.2f}'), ('low_s', 'low/s', '{:.2f}'),
        ('mid_s', 'mid/s', '{:.2f}'), ('high_s', 'high/s', '{:.2f}'), ('silence_s', 'silence s', '{:.1f}'), ('loud_db', 'hit dB', '{:+.1f}'), ('text_px', 'text px@1080', '{:.0f}'),
        ('arrival', 'text arrival', '{}')]
# (key, name, higher is better): the gap is the share by which ours falls short of the reference median
GAPS = [('actions_s', 'actions a second', True), ('moving', 'things moving at once', True), ('moves_10s', 'moves per 10 s', True), ('hits_s', 'sound hits a second', True),
        ('high_s', 'high ticks a second', True), ('comp_s', 'actions a second with the camera removed', True), ('sync80', 'actions with a sound hit within 80 ms (%)', True), ('gap_s', 'longest still gap (s)', False), ('still', 'still share', False), ('silence_s', 'longest silence (s)', False)]


COLS2 = [('raw30_s', 'actions/s raw 30 fps', '{:.2f}'), ('comp_s', 'actions/s camera removed', '{:.2f}'), ('cam_raw', 'camera share raw', '{:.2f}'), ('cam_comp', 'camera share left', '{:.2f}'),
         ('sync40', 'sync 40 ms %', '{:.0f}'), ('sync80', 'sync 80 ms %', '{:.0f}'), ('sync_ms', 'sync median ms', '{:+.0f}'), ('voice_share', 'voice-like % (est.)', '{:.0f}'),
         ('fx_voice', 'effects vs voice dB (est.)', '{:+.1f}'), ('bed_db', 'music bed dBFS (est.)', '{:.0f}'), ('hue', 'hue deg', '{:.0f}'), ('sat', 'sat %', '{:.0f}'),
         ('contrast', 'contrast %', '{:.0f}'), ('same', 'sameness vs nearest of last 3', '{:.0f}')]


COLS3 = [('text_share', 'text on frames', '{:.0%}'), ('words_on', 'words on screen', '{:.1f}'), ('new_words_s', 'new words/s', '{:.1f}'), ('cap_peak', 'most text', '{}'),
         ('cap_kind', 'caption style', '{}'), ('size_max', 'largest word px', '{:.0f}'), ('size_med', 'median word px', '{:.0f}'), ('size_ratio', 'keyword/body', '{:.1f}'),
         ('bpm', 'BPM', '{:.0f}'), ('beat_strength', 'beat strength', '{:.2f}'), ('beat_share', 'on-beat % (80 ms)', '{:.0f}'), ('beat_chance', 'chance %', '{:.0f}')]


def colour_calibration(rows, last3):
    """Sameness of each of our reels against its channel's last reels, and the threshold: just over the highest reference-against-reference sameness (unrelated reels), kept between SAME_FLOOR and SAME_CEIL."""
    refs = [r for r in rows if r['label'].startswith('ref-') and '_colour' in r]; pairs = []
    for i in range(len(refs)):
        for j in range(i + 1, len(refs)):
            pairs.append(sameness(refs[i]['_colour'], refs[j]['_colour']))
    thr = min(max(max(pairs) + 5, SAME_FLOOR), SAME_CEIL) if len(pairs) >= 3 else 70.0
    print(f'CALIBRATION sameness (0-100): reference-against-reference pairs ' + (' '.join(f'{p:.0f}' for p in sorted(pairs)) or 'none') + f'; threshold {thr:.0f} (highest reference pair + 5, kept {SAME_FLOOR}-{SAME_CEIL}; 70 when under 3 pairs)')
    for r in rows:
        if r['label'].startswith('ref-') or '_colour' not in r:
            continue
        prev = last3.get(r['label'], [])
        if not prev:
            print(f'SAMENESS {r["label"]}: no earlier reels of its channel given (--last3)'); continue
        sc = [(n, sameness(r['_colour'], c)) for n, c in prev]; mean = float(np.mean([v for _, v in sc])); top = max(v for _, v in sc); r['same'] = top
        flag = 'LOOKS LIKE THE LAST REELS' if top >= thr else 'distinct enough'   # the nearest earlier reel decides: "seems like the previous reel" (owner, 28 Nov)
        print(f'SAMENESS {r["label"]} against its last {len(sc)}: ' + ', '.join(f'{n} {v:.0f}' for n, v in sc) + f'; nearest {top:.0f}, mean {mean:.0f}, threshold {thr:.0f}: {flag}; '
              f'mean hue {r["hue"]:.0f} deg against ' + ', '.join(f'{c["hue"]:.0f}' for _, c in prev) + f'; palette {r["_colour"]["hexes"]}')
        r['same_flag'] = top >= thr


def scorecard(rows, last3=None):
    colour_calibration(rows, last3 or {})
    print('\nSCORECARD 3 (lab v3: captions, text sizes, music beat; "-" = not measured)')
    print('| video | ' + ' | '.join(c[1] for c in COLS3) + ' |'); print('|' + '---|' * (len(COLS3) + 1))
    for r in rows:
        print(f'| {r["label"]} | ' + ' | '.join((f.format(r[k]) if r.get(k) is not None else '-') for k, _, f in COLS3) + ' |')
    print('\nSCORECARD 2 (lab v2: camera, sound sync, balance and colour; "(est.)" = estimated from the mixed track)')
    print('| video | ' + ' | '.join(c[1] for c in COLS2) + ' |'); print('|' + '---|' * (len(COLS2) + 1))
    for r in rows:
        print(f'| {r["label"]} | ' + ' | '.join((f.format(r[k]) if r.get(k) is not None else '-') for k, _, f in COLS2) + ' |')
    print('\nSCORECARD (one line per video; ref-* are references, the rest ours)')
    print('| video | ' + ' | '.join(c[1] for c in COLS) + ' |'); print('|' + '---|' * (len(COLS) + 1))
    for r in rows:
        print(f'| {r["label"]} | ' + ' | '.join(f.format(r[k]) if k in r else '-' for k, _, f in COLS) + ' |')
    refs = [r for r in rows if r['label'].startswith('ref-')]; ours = [r for r in rows if not r['label'].startswith('ref-')]
    if not refs or not ours:
        print('GAP: needs at least one reference (ref-<id>) and one of our reels in the same run'); return

    def gaps(subset):
        out = []
        for k, name, up in GAPS:
            if not [r for r in refs if r.get(k) is not None] or not [r for r in subset if r.get(k) is not None]:
                continue
            rv = med([r[k] for r in refs if r.get(k) is not None]); ov = float(np.mean([r[k] for r in subset if r.get(k) is not None]))
            g = (rv - ov) / max(rv, 0.05) if up else (ov - rv) / max(ov, 0.05)
            if g > 0.05:
                out.append((g, f'{name}: {ov:.2f} against {rv:.2f}' + (f' ({g * 100:.0f} % short)' if up else f' ({g * 100:.0f} % worse)')))
        return [t for _, t in sorted(out, reverse=True)[:3]]
    for r in ours:
        print(f'GAP {r["label"]} against the reference median of {len(refs)}: ' + ('; '.join(f'{i}) {t}' for i, t in enumerate(gaps([r]), 1)) or 'none over 5 %'))
    for r in ours:
        if r.get('same') is not None:
            print(f'GAP {r["label"]} colour: sameness {r["same"]:.0f} against its nearest earlier reel' + (' - LOOKS LIKE THE LAST REELS: change the accent hue or the ground colour, not only the layout' if r.get('same_flag') else ' - distinct enough'))
        b = [x for x in refs if x.get('fx_voice') is not None]
        if r.get('fx_voice') is not None and b and r['fx_voice'] - med([x['fx_voice'] for x in b]) > 3:
            print(f'GAP {r["label"]} balance: effects {r["fx_voice"]:+.1f} dB against the voice, references {med([x["fx_voice"] for x in b]):+.1f} dB (estimates): effects too loud')
    if len(ours) > 1:
        print(f'GAP all {len(ours)} of ours: ' + ('; '.join(f'{i}) {t}' for i, t in enumerate(gaps(ours), 1)) or 'none over 5 %'))


def main():
    args = sys.argv[1:]; strips = '--no-strips' not in args
    vids = [a.split('=', 1) for a in args if '=' in a and not a.startswith('--')]
    l3 = [a[len('--last3='):] for a in args if a.startswith('--last3=')]   # --last3=<our label>=<p1>,<p2>,<p3> (newest first), repeatable
    if not vids:
        print(__doc__); sys.exit(2)
    last3 = {}
    for item in l3:
        lab_, _, paths = item.partition('=')
        for pth in [x for x in paths.split(',') if x]:
            try:
                c = video_colour(pth)
                if c:
                    last3.setdefault(lab_, []).append((os.path.basename(pth).rsplit('.', 1)[0], c))
            except Exception as e:
                print(f'LAB last3 {lab_}: {pth} failed ({type(e).__name__}: {e})')
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for label, path in vids:
            try:
                rows.append(study(label, path, strips, tmp))
            except Exception as e:
                print(f'LAB {label}: failed ({type(e).__name__}: {e})')
            sys.stdout.flush()
    scorecard(rows, last3)


if __name__ == '__main__':
    main()
