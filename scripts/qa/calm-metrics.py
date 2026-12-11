#!/usr/bin/env python3
"""Calm and elegance meter (client, 11 Dec 2026, Ref 43: "studied for design calmness and elegance").

  python3 scripts/qa/calm-metrics.py <label>=<video> [<label>=<video> ...]

Python with ffmpeg + numpy only. Runs locally on our reels and in the "Owner answers" workflow (refs-study ASKS {"calm": true}) on references,
so a reference and our reels are measured the same way. A phone screen recording (taller than 9:16) is cut to its 9:16 reel area first
(top at 7.6 % of the recording, the iPhone Instagram layout). Every measure then uses the same inner window: x 0-88 %, y 8-88 % of the reel,
which leaves out the app's header, button column and caption band.
Samples at 10 fps, 240 px wide. Prints one CALM line per video (JSON) and a table:
  move_area     mean % of the window that changes between samples 0.1 s apart (threshold 10/255 grey)
  regions       median number of separate moving regions at once (moving 10x10 blocks, 8-connected), over samples that move
  calm_share    share of samples where under 0.3 % of the window moves (a pause); still_1_5 = spans of over 1.5 s with under 0.3 % moving
  neg_space     mean % of the window in flat 12x12 blocks (grey std under 3, no edge): empty, quiet space
  edges         mean % of pixels on an edge (gradient over 24): a clutter proxy
  things        median number of separate busy areas on screen (non-flat blocks, 8-connected, 3+ blocks): how many objects compete
  hues          number of 30-degree hue bins that hold 5 %+ of the coloured pixels (S over 0.25, V over 0.25), over the whole reel
  colour_px     % of pixels that are coloured (the rest is neutral); sat = mean saturation of all pixels; lum = mean luminance
  align         share of vertical-edge pixels in the 6 strongest columns (2 px bins): higher = edges line up on fewer verticals (a grid)
"""
import json, subprocess, sys
import numpy as np

W = 240


def probe(path):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path],
                       capture_output=True, text=True).stdout.strip().split(',')
    return int(o[0]), int(o[1])


def frames(path):
    w, h = probe(path)
    rh = round(w * 16 / 9)
    top = round(h * 0.0763) if h > rh * 1.05 else 0
    if h <= rh * 1.05: rh = h
    x0, y0, cw, ch = 0, top + round(rh * 0.08), round(w * 0.88), round(rh * 0.80)
    H = round(W * ch / cw) // 2 * 2
    vf = f'crop={cw}:{ch}:{x0}:{y0},fps=10,scale={W}:{H}'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
    p.wait()


def components(mask):
    """count 8-connected components in a small boolean grid; returns sizes"""
    seen = np.zeros_like(mask, bool); sizes = []
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]: continue
        st = [(y, x)]; seen[y, x] = True; s = 0
        while st:
            cy, cx = st.pop(); s += 1
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < mask.shape[0] and 0 <= nx < mask.shape[1] and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True; st.append((ny, nx))
        sizes.append(s)
    return sizes


def blocks(a, k):
    h, w = a.shape[0] // k * k, a.shape[1] // k * k
    return a[:h, :w].reshape(h // k, k, w // k, k)


def measure(path):
    prev = None; mv, regs, neg, edg, things, alig = [], [], [], [], [], []
    hue_hist = np.zeros(12); colour_px = sat_sum = lum_sum = npx = 0
    for f in frames(path):
        g = f @ np.array([0.299, 0.587, 0.114], np.float32)
        gy, gx = np.gradient(g); mag = np.hypot(gx, gy); e = mag > 24
        edg.append(e.mean() * 100)
        b = blocks(g, 12); flat = (b.std(axis=(1, 3)) < 3) & ~blocks(e, 12).any(axis=(1, 3))
        neg.append(flat.mean() * 100)
        busy = [s for s in components(~flat) if s >= 3]; things.append(len(busy))
        vert = (np.abs(gx) > 24) & (np.abs(gx) > 2 * np.abs(gy)); col = vert.sum(0)
        col2 = col[: col.size // 2 * 2].reshape(-1, 2).sum(1)
        if col2.sum() > 50: alig.append(np.sort(col2)[-6:].sum() / col2.sum())
        mx, mn = f.max(2), f.min(2); s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0); v = mx / 255
        c = (s > 0.25) & (v > 0.25)
        if c.any():
            r, gg, bb = f[..., 0][c], f[..., 1][c], f[..., 2][c]; d = np.maximum(mx[c] - mn[c], 1e-6)
            hh = np.where(mx[c] == r, ((gg - bb) / d) % 6, np.where(mx[c] == gg, (bb - r) / d + 2, (r - gg) / d + 4)) * 60
            hue_hist += np.bincount((hh // 30).astype(int) % 12, minlength=12)
        colour_px += c.sum(); sat_sum += s.sum(); lum_sum += (g / 255).sum(); npx += g.size
        if prev is not None:
            d = np.abs(g - prev) > 10; mv.append(d.mean() * 100)
            mb = blocks(d, 10).mean(axis=(1, 3)) > 0.2
            if mb.any(): regs.append(len(components(mb)))
        prev = g
    mv = np.array(mv); calm = mv < 0.3
    spans, run = [], 0
    for c in calm:
        run = run + 1 if c else 0
        if run == 16: spans.append(1)
    longest, run = 0, 0
    for c in calm:
        run = run + 1 if c else 0; longest = max(longest, run)
    tot = hue_hist.sum() or 1
    return {'seconds': round(len(mv) / 10, 1), 'move_area': round(float(mv.mean()), 2), 'move_area_p90': round(float(np.percentile(mv, 90)), 2),
            'regions': float(np.median(regs)) if regs else 0, 'calm_share': round(float(calm.mean()), 2), 'still_1_5': len(spans),
            'longest_calm_s': round(longest / 10, 1), 'neg_space': round(float(np.mean(neg)), 1), 'edges': round(float(np.mean(edg)), 1),
            'things': float(np.median(things)), 'hues': int((hue_hist / tot >= 0.05).sum()), 'colour_px': round(float(colour_px) / npx * 100, 1),
            'sat': round(float(sat_sum) / npx, 3), 'lum': round(float(lum_sum) / npx, 3), 'align': round(float(np.mean(alig)), 3) if alig else 0}


def main(argv):
    rows = []
    for a in argv:
        if '=' not in a: continue
        label, path = a.split('=', 1)
        try: m = measure(path)
        except Exception as ex: print(f'CALM {label}: failed ({ex})'); continue
        print(f'CALM {label} {json.dumps(m)}'); rows.append((label, m))
    if rows:
        keys = list(rows[0][1].keys())
        print('| video | ' + ' | '.join(keys) + ' |'); print('|---' * (len(keys) + 1) + '|')
        for label, m in rows: print(f'| {label} | ' + ' | '.join(str(m[k]) for k in keys) + ' |')


if __name__ == '__main__':
    main(sys.argv[1:])
