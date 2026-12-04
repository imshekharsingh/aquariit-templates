"""POP (4 Dec 2026, owner on showreel-59-label: "the code tile just pops in like a black patch, it doesn't flow in or animate well").

An element (card, tile, code block, panel) that goes from absent to nearly its full look in 2 frames or fewer at 30 fps is a pop, and a flat,
hard-edged dark block on its first visible frame is a black patch. Measured on the rendered frames (135x240 grey, 30 fps), no scene knowledge:
 - a candidate: a blob (4-connected, 2%-45% of the frame, bbox at least half full) where |frame[k+2] - frame[k-1]| > THR, quiet before
   (|frame[k-1] - frame[k-4]| small inside its box, so it is a new element and not something already moving) and flat inside as it lands (60%+ of its pixels within 30 grey levels of the median: a card, not a page) and its surroundings stay put (a camera move changes both);
 - ARRIVED = how much of the change that is complete 2 frames later: mean |f[k+2]-f[k-1]| / mean |f[k+9]-f[k-1]| inside the box (a fade or scale-in
   ramps over 8+ frames and reads 0.2-0.5; a pop reads 0.8-1.0). POP when ARRIVED >= 0.8 (the owner's "80 % in 2 frames or fewer");
 - HARD EDGE on the first frame: the blob is dark (mean grey < 70) and no soft shadow rings it: the band 2-6 px outside the box is not darker
   than the band 10-14 px outside it by 3+ grey levels (a soft shadow or an edge ramp darkens the near band).
 - whole-frame changes (cuts, fades of the whole reel: over 45 % of the frame) are not elements and are skipped.
Reads only frames, so it runs on a draft and on the final MP4 alike. Fixture test: scripts/qa/pop-test.py."""
import numpy as np

THR = 24          # grey levels: a pixel that changed
MIN_AREA, MAX_AREA, MIN_FILL = .05, .45, .75   # a card, tile or panel: 5%+ of the frame, a solid rectangle (a tab pill, a text swap or a ripple is not)
FLAT = 30         # a card is flat: 60%+ of its pixels within 30 grey levels of its median as it lands (a page of text or a picture is not)
QUIET = 4.0       # mean grey change inside the box over the 3 frames before
ARRIVED = .8      # share of the change complete 2 frames after the start
SETTLED = .5      # after the first 2 frames the box changes under half as much again over the next 6 (a landing settles; a camera move keeps going)
RING = .4         # the ring around a landing element changes under 40% as much as the element itself (else it is a camera move)
DARK = 70
SHADOW = 3.0      # grey levels the near band must be darker than the far band for a soft shadow


def blobs(mask, min_px):
    """4-connected blobs of a boolean mask as (area, (y0, y1, x0, x1)); iterative flood fill on a small image."""
    H, W = mask.shape; seen = np.zeros_like(mask, bool); out = []
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]: continue
        st = [(y, x)]; seen[y, x] = True; n = 0; y0 = y1 = y; x0 = x1 = x
        while st:
            cy, cx = st.pop(); n += 1
            y0 = min(y0, cy); y1 = max(y1, cy); x0 = min(x0, cx); x1 = max(x1, cx)
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not seen[ny, nx]: seen[ny, nx] = True; st.append((ny, nx))
        if n >= min_px: out.append((n, (y0, y1 + 1, x0, x1 + 1)))
    return out


def band(g, box, a, b):
    """mean of g over the ring a..b px outside the box (clipped to the frame)."""
    H, W = g.shape; y0, y1, x0, x1 = box
    big = np.zeros((H, W), bool); big[max(0, y0 - b):min(H, y1 + b), max(0, x0 - b):min(W, x1 + b)] = True
    big[max(0, y0 - a):min(H, y1 + a), max(0, x0 - a):min(W, x1 + a)] = False
    return float(g[big].mean()) if big.any() else float(g.mean())


def moved(a, b, y0, y1, x0, x1, R=8):
    """True when the box of b is the box of a shifted by up to R px (a pan or push of the same picture): the best shifted match is under half the plain difference."""
    H, W = a.shape; y0, y1, x0, x1 = max(R, y0), min(H - R, y1), max(R, x0), min(W - R, x1)
    if y1 - y0 < 4 or x1 - x0 < 4: return False
    ref = b[y0:y1, x0:x1]; plain = np.abs(ref - a[y0:y1, x0:x1]).mean()
    best = min(np.abs(ref - a[y0 + dy:y1 + dy, x0 + dx:x1 + dx]).mean() for dy in range(-R, R + 1) for dx in range(-R, R + 1))
    return best < .5 * plain


def pop_events(G, fps=30):
    """list of dicts {t, arrived, area, box, dark, shadow, pop, hard} for every element that arrives; G: (n, H, W) grey frames."""
    G = G.astype(np.float32); n, H, W = G.shape; ev = []; k = 4; last = -99
    while k < n - 10:
        d = np.abs(G[k + 2] - G[k - 1])
        if (d > THR).mean() < MIN_AREA: k += 1; continue
        for area, (y0, y1, x0, x1) in sorted(blobs(d > THR, int(MIN_AREA * H * W)), reverse=True)[:3]:
            if area > MAX_AREA * H * W or area < MIN_FILL * (y1 - y0) * (x1 - x0): continue
            sl = (slice(y0, y1), slice(x0, x1))
            if np.abs(G[k - 1][sl] - G[k - 4][sl]).mean() > QUIET: continue
            bx = G[k + 2][sl]
            if (np.abs(bx - np.median(bx)) < FLAT).mean() < .6: continue    # busy content (a page, a picture) changing is not a card landing
            fin = np.abs(G[k + 9][sl] - G[k - 1][sl]).mean()
            if fin < 8: continue
            if band(d, (y0, y1, x0, x1), 3, 12) > RING * d[sl].mean() or moved(G[k - 1], G[k + 2], y0, y1, x0, x1): continue    # a camera move or a zoom (the surroundings move, or the same picture shifted), not an element landing
            if np.abs(G[k + 9][sl] - G[k + 3][sl]).mean() > SETTLED * np.abs(G[k + 2][sl] - G[k - 1][sl]).mean(): continue   # still changing a lot after landing: a move or a zoom, not a landing
            arr = float(np.abs(G[k + 2][sl] - G[k - 1][sl]).mean() / fin)
            if arr < .45: continue    # a slow arrival: not a candidate for either verdict
            box = (y0, y1, x0, x1); inside = float(G[k + 2][sl].mean())
            near, far = band(G[k + 2], box, 2, 6), band(G[k + 2], box, 10, 14)
            e = {'t': (k + 1) / fps, 'arrived': arr, 'area': area / (H * W), 'box': box, 'dark': inside, 'shadow': far - near,
                 'pop': arr >= ARRIVED, 'hard': inside < DARK and far - near < SHADOW and arr >= ARRIVED}
            if ev and k - last < int(.3 * fps):    # the same arrival seen from the next frame: keep the sharper reading
                if arr > ev[-1]['arrived']: ev[-1] = e
            else: ev.append(e)
            last = k
        k += 1
    return ev


def pop_check(G, fps, line):
    """G at 30 fps; line(check, status, msg) is output-qa's reporter."""
    ev = pop_events(G, fps); bad = [e for e in ev if e['pop']]
    msg = f'{len(ev)} elements arrive fast; ' if ev else 'no element arrives in 2 frames; '
    if bad:
        line('POP', 'FAIL', msg + 'POP (80%+ of the change in 2 frames at 30 fps): ' + ', '.join(
            f'{e["t"]:.2f} s ({e["arrived"]:.0%}, {e["area"]:.0%} of the frame' + (', a flat dark block with no soft shadow' if e['hard'] else '') + ')' for e in bad[:5])
             + '. Fix: ease it in over 0.3-0.4 s (opacity, scale, blur) with a soft shadow that grows with it, never a patch')
    else:
        line('POP', 'PASS', msg + 'none arrives with 80%+ of its change in 2 frames' + (f' (the quickest: {max(e["arrived"] for e in ev):.0%} complete after 2 frames)' if ev else ''))
    return ev
