#!/usr/bin/env python3
"""Render-size checks (13 Dec 2026, preflight-all step 5; design/runbook-reels.md "Preflight"). Reads what scripts/showreel/render-size.mjs wrote.

  python3 scripts/qa/render-size.py <probeDir> [--channel web] [--cards-only]

Why: on 13 Dec three checks passed locally and failed later. Reel 75's preview and draft passed BULK and render #1 failed it (347 px at 7.0 s);
its SPREAD read 9 % locally and 10 % on CI (limit 10 %); its toggle card's bouncy landing overlapped the page card for 4 frames while the
settled gap was fine. Each check here reads the scene at render size with a MARGIN, so a reel that passes here passes on the render.

BULK    the 1080x1920 stills scaled to 270x480 with an area filter (as the render's Output QA reads them): solid near-white cores
        (V > .82, S < .2, 7x7) over 120 px (Output QA fails at 150; the margin is 20 %) for 0.5 s+ FAIL. Calibrated 13 Dec on reel 75:
        the scene of render #1 (889db3e^) reads 180-210 px at 0.0-7.0 s and 375 px at 7.0 s (render: 347 px); the fixed scene 0 px with one
        lone 140 px still.
SPREAD  the lower-third emptiness of Output QA on the same stills, FAIL over 9 % (Output QA 10 %; CI read ~1 % over local; posted reel 75
        reads 9.8 % here: too close to the line).
CARDS   every pair of cards both at opacity .9+ (a card that fades under .9 within 0.25 s, or came up from under .9 in the last 0.1 s, is in an
        'into' or 'become' transition and is skipped, as the critic accepted on reel 75): the gap between their boxes (css px at a 540-wide frame) under
        8 px at ANY 1/30 s frame FAILS (it is measured through the landing overshoot); under 20 px at rest is reported (WARN: a bouncy
        landing overshoots ~10 px). Pairs that overlap by 30 %+ of the smaller card are a deliberate stack, not a seam (skipped);
        config "qa": {"cardsAllow": [["#a", "#b"]]} skips a pair by name.
"""
import json, os, sys, glob
import numpy as np

BULK_V, BULK_S, BULK_K, BULK_PX = .82, .2, 7, 120          # Output QA: 150 px
SPR_Y, SPR_K, SPR_DL, SPR_FRAC, SPR_MAX = (.589, .818), 8, 14, .02, .09   # Output QA: .10
GAP_MIN, GAP_REST, STACK = 8.0, 20.0, .30


def hsv_sv(a):
    a = a.astype(np.float32) / 255; mx, mn = a.max(-1), a.min(-1)
    return np.where(mx == 0, 0, (mx - mn) / np.where(mx == 0, 1, mx)), mx


def bulk_px(a):
    S, V = hsv_sv(a); m = ((V > BULK_V) & (S < BULK_S)).astype(np.int32); k = BULK_K
    ii = np.pad(m.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    s = ii[k:, k:] - ii[:-k, k:] - ii[k:, :-k] + ii[:-k, :-k]
    return int((s == k * k).sum())


def spread(a):
    g = a.astype(np.float32); g = .2126 * g[..., 0] + .7152 * g[..., 1] + .0722 * g[..., 2]
    H, W = g.shape; g = g[:H // 2 * 2, :W // 2 * 2].reshape(H // 2, 2, W // 2, 2).mean((1, 3)); H = g.shape[0]
    z = g[int(H * SPR_Y[0]):int(H * SPR_Y[1])]
    return float(np.mean([(np.abs(s - np.median(s)) > SPR_DL).mean() < SPR_FRAC for s in np.array_split(z, SPR_K, axis=0)]))


def stills_checks(d, meta):
    from PIL import Image   # only the stills need it (the pipeline's check job has numpy, not Pillow)
    rows = []
    for t, f in meta['stills']:
        a = np.asarray(Image.open(os.path.join(d, f)).convert('RGB').resize((270, 480), Image.BOX))
        rows.append((t, bulk_px(a), spread(a)))
    step = meta.get('step', .5); runs, cur = [], None
    for t, n, _ in rows:
        if n > BULK_PX: cur = [t, t] if cur is None else [cur[0], t]
        else:
            if cur and cur[1] > cur[0]: runs.append(cur)
            cur = None
    if cur and cur[1] > cur[0]: runs.append(cur)
    wt, wn = max(((t, n) for t, n, _ in rows), key=lambda x: x[1], default=(0, 0))
    res = [('BULK', 'FAIL' if runs else 'PASS', f'solid near-white cores over {BULK_PX} px (Output QA fails at 150) for 0.5 s+ at render size: '
            f'{", ".join(f"{a:.1f}-{b + step:.1f} s" for a, b in runs) or "none"} (largest {wn} px at {wt:.1f} s); fix: darken pale cards, knobs and discs (x0.85) or shrink them')]
    sp = [s for _, _, s in rows]; m = float(np.mean(sp)) if sp else 0; wi = int(np.argmax(sp)) if sp else 0
    res.append(('SPREAD', 'FAIL' if m > SPR_MAX else 'PASS', f'lower third (y {SPR_Y[0]:.0%}-{SPR_Y[1]:.0%}) {m:.1%} empty on average at render size (at most {SPR_MAX:.1%} here; '
                f'Output QA 10 %, CI reads ~1 % higher), worst {max(sp or [0]):.0%} at {rows[wi][0] if rows else 0:.1f} s; fix: fill y 59-82 % with text or parts, not a bigger plain card'))
    return res


def card_checks(cards, allow=()):
    sc = 540 / (cards.get('width') or 540); allow = {frozenset(p) for p in allow}
    worst, rest_low = {}, {}
    prev, fr = {}, cards['frames']; fps = cards.get('fps') or 30; ahead, back = max(1, round(.25 * fps)), max(1, round(.1 * fps))
    op = [{x[0]: x[5] for x in items} for _, items in fr]
    def moving(n, k):   # an exit fading out within 0.25 s, or a card that only just appeared (a become / into): a transition, not a seam
        return any(op[q].get(n, 0) < .9 for q in range(k, min(len(op), k + ahead + 1))) or any(op[q].get(n, 0) < .9 for q in range(max(0, k - back), k))
    for k, (t, items) in enumerate(fr):
        vis = [(n, l, tp, r, b) for n, l, tp, r, b, o in items if o >= .9 and r - l > 4 and b - tp > 4 and not moving(n, k)]
        cur = {n: (l, tp, r, b) for n, l, tp, r, b in vis}
        for i in range(len(vis)):
            for j in range(i + 1, len(vis)):
                A, B = vis[i], vis[j]; key = (A[0], B[0])
                if frozenset(key) in allow: continue
                ox = min(A[3], B[3]) - max(A[1], B[1]); oy = min(A[4], B[4]) - max(A[2], B[2])
                if ox <= 0 and oy <= 0: continue
                if ox > 0 and oy > 0:
                    small = min((A[3] - A[1]) * (A[4] - A[2]), (B[3] - B[1]) * (B[4] - B[2]))
                    if ox * oy >= STACK * small: continue   # a stack or a card inside a card, not a seam
                    gap = -min(ox, oy)
                elif ox > 0: gap = max(B[2] - A[4], A[2] - B[4])
                else: gap = max(B[1] - A[3], A[1] - B[3])
                gap *= sc
                if gap < worst.get(key, (1e9,))[0]: worst[key] = (gap, t)
                still = all(n in prev and max(abs(u - v) for u, v in zip(prev[n], cur[n])) < .15 for n in key)
                if still and gap < rest_low.get(key, (1e9,))[0]: rest_low[key] = (gap, t)
        prev = cur
    bad = sorted((g, t, k) for k, (g, t) in worst.items() if g < GAP_MIN)
    warn = sorted((g, t, k) for k, (g, t) in rest_low.items() if g < GAP_REST and k not in {b[2] for b in bad})
    fmt = lambda g, t, k: f'{k[0]}/{k[1]} {g:.1f} px at {t:.2f} s'
    res = [('CARDS', 'FAIL' if bad else 'PASS', f'gap between opaque cards at every 1/30 s frame (through the landing overshoot) at least {GAP_MIN:.0f} css px: '
            + ('; '.join(fmt(*b) for b in bad[:4]) if bad else f'ok ({len(worst)} pairs)') + ('; fix: move the card above up or cap the overshoot, keep 20 px+ at rest' if bad else ''))]
    if warn: res.append(('CARDS-REST', 'WARN', f'at rest under {GAP_REST:.0f} css px (a bouncy landing overshoots ~10 px): ' + '; '.join(fmt(*w) for w in warn[:4])))
    return res


def main():
    a = sys.argv[1:]; d = a[0]; ch = a[a.index('--channel') + 1] if '--channel' in a else 'web'
    cfg = json.load(open(a[a.index('--config') + 1])) if '--config' in a else {}
    meta = json.load(open(os.path.join(d, 'meta.json'))); cards = json.load(open(os.path.join(d, 'cards.json')))
    res = [] if ch != 'web' or '--cards-only' in a else stills_checks(d, meta)
    res += card_checks(cards, (cfg.get('qa') or {}).get('cardsAllow', ()))
    for c, s, m in res: print(f'RENDER-SIZE {c}: {s} {m}')
    sys.exit(1 if any(s == 'FAIL' for _, s, _ in res) else 0)


if __name__ == '__main__':
    main()
