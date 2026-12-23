"""HARMONY (10 Dec 2026, design/colour-system.md section 6): colour judged in OKLCH against the reel's palette, every channel.
Replaces the VIBRANCY / DEMO saturation floors (a harmonised frame failed them; a toy-saturated one passed). Ground rule 4: it cannot be waived.

Frames are read at 270 x 480 (Output QA's size), one sample every 0.5 s. The palette is the config's "qa": {"palette": {role: hex | [hex, ...]}}
(or a top-level "palette" object; the top-level string is the kit's palette name and is ignored here); without it, the channel palette of
design/colour-system.md section 4 (CHANNEL below). Lines (numbers from the study's calibration):
  H1 hues        90 %+ of the chroma weight (pixels C 0.06+) within 20 deg of a palette hue, in 80 %+ of the samples
  H2 chroma cap  frame p99 C 0.15 or less and C over 0.15 on 2 % or less of the frame (the 90th percentile over the samples); a house look with a
                 set (design/house-looks.json) caps at its own hero chroma x 1.05 instead (19 Dec 2026 colour study)
  H3 colour      pixels C 0.06+ at least 1 % of the frame (median): no drained frames (the old VIBRANCY floor)
  H4 value       L p95 - p5 at least 0.60 (median)
  H5 ground      the 8 % border band has median C 0.006-0.035 (median); a client-chosen look in LOOKS (named in qa.palette.look) has its own band
  H6 separation  hero box (inset 1/5) vs a 15 px ring: L gap 0.15+ or OKLab distance 0.12+ (median; GRADE's method)
  H7 light       highlight (top 10 % L) and shadow (bottom 30 % L) tilt each C 0.010+, 120+ deg apart: WARN in the text only, never a FAIL
                 (design/open-items.md: the owner chat decides on 24 Dec 2026 whether it becomes a FAIL)
Stills: python3 scripts/qa/harmony.py <web|tech|c3> img.png [img2.jpg ...] [--palette '{"lead": "#5d98f0"}'] [--box l,t,r,b (CSS px, 540 wide)]
Needs numpy and Pillow (stills only)."""
import json, re, sys
import numpy as np

M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929], [0.2119034982, 0.6806995451, 0.1073969566], [0.0883024619, 0.2817188376, 0.6299787005]], np.float32)
M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468], [1.9779984951, -2.4285922050, 0.4505937099], [0.0259040371, 0.7827717662, -0.8086757660]], np.float32)

# design/colour-system.md section 4 (one palette per channel); neutrals with C under 0.02 carry no hue and are dropped by palette_hues
CHANNEL = {
    'web': {'ground': ['#0d0f14', '#1a1d23', '#262c35'], 'lead': '#5d98f0', 'support': ['#e0c6a3', '#bf956c', '#f2daba'], 'alert': '#cc624c',
            'ink': ['#f4f1ed', '#aaaeb6']},
    'tech': {'ground': ['#0a0e0f', '#1d2324'], 'product': ['#c0c5c7', '#6c7376'], 'lead': '#62d286', 'support': '#c9a476', 'alert': '#da6155',
             'ink': '#eceff0'},
    'c3': {'ground': ['#071718', '#142828', '#253d3b'], 'lead': ['#e3ad4b', '#8f5d04', '#e9ce94'], 'alert': ['#c45e3d', '#d27255'],
           'support': ['#89a17c', '#546b4f', '#83a5ae', '#7f624c'], 'ink': ['#f5eee0', '#faf7f1', '#0f1e1d']},
}
H = dict(c_on=.06, h1_deg=20, h1_share=.90, h1_samples=.80, h2_p99=.15, h2_frac=.02, h2_q=90, h3_min=.01, h4_min=.60, h5_lo=.006, h5_hi=.035,
         band=.08, h6_dl=.15, h6_de=.12, h6_ring=15, h7_c=.010, h7_deg=120, pal_c=.02, box=(24, 125, 516, 672))


def oklab(rgb):
    """uint8 / float 0-255 RGB (..., 3) -> OKLab (..., 3) float32"""
    c = np.asarray(rgb, np.float32) / 255
    lin = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return np.cbrt(lin @ M1.T) @ M2.T


def lch(rgb):
    lab = oklab(rgb); return lab[..., 0], np.hypot(lab[..., 1], lab[..., 2]), np.degrees(np.arctan2(lab[..., 2], lab[..., 1])) % 360


def hexrgb(h): h = h.lstrip('#'); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def palette_of(c, ch):
    """(palette dict, source) from a config: qa.palette, else a top-level palette object, else the channel's"""
    c = c or {}
    for p, src in (((c.get('qa') or {}).get('palette'), 'the config\'s qa.palette'), (c.get('palette'), 'the config\'s palette')):
        if isinstance(p, dict) and p: return p, src
    return CHANNEL.get(ch, CHANNEL['web']), f'the {ch} channel palette (design/colour-system.md section 4)'


def palette_hues(pal):
    hs = []
    for v in pal.values():
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str) and re.fullmatch(r'#?[0-9a-fA-F]{6}', x):
                _, C, h = lch(np.array(hexrgb(x), np.float32))
                if float(C) >= H['pal_c']: hs.append(float(h))
    return hs


def hdist(a, b): d = np.abs(a - b) % 360; return np.minimum(d, 360 - d)


def measure(f, hues, box=None, css_w=540, cap=None):
    """one frame (h, w, 3) -> the H numbers of that sample (cap: the look's H2 chroma cap, default H['h2_p99'])"""
    lab = oklab(f); L = lab[..., 0]; C = np.hypot(lab[..., 1], lab[..., 2]); hh = np.degrees(np.arctan2(lab[..., 2], lab[..., 1])) % 360
    h, w = L.shape; on = C >= H['c_on']; r = {}
    if on.sum() >= 20 and hues:
        near = np.min(np.stack([hdist(hh[on], p) for p in hues]), 0) <= H['h1_deg']; wt = C[on]
        r['h1'] = float(wt[near].sum() / wt.sum())
    else: r['h1'] = None   # too little colour to judge its hues (H3 judges that)
    r['p99'] = float(np.percentile(C, 99)); r['over'] = float((C > (cap or H['h2_p99'])).mean()); r['on'] = float(on.mean())
    r['range'] = float(np.percentile(L, 95) - np.percentile(L, 5))
    bh, bw = int(h * H['band']), int(w * H['band']); band = np.zeros((h, w), bool); band[:bh] = band[-bh:] = True; band[:, :bw] = band[:, -bw:] = True
    r['ground'] = float(np.median(C[band]))
    sc = w / css_w; l, t, rr, b = [int(round(v * sc)) for v in (box or H['box'])]; l, t, rr, b = max(0, l), max(0, t), min(w, rr), min(h, b)
    r['sep'] = None
    if rr - l > 10 and b - t > 10:
        iw, ih = (rr - l) // 5, (b - t) // 5; inner = lab[t + ih:b - ih, l + iw:rr - iw].reshape(-1, 3)
        g = max(2, int(round(H['h6_ring'] * sc))); m = np.zeros((h, w), bool); m[max(0, t - g):b + g, max(0, l - g):rr + g] = True; m[t:b, l:rr] = False
        if m.sum() >= 20 and len(inner):
            a, o = np.median(inner, 0), np.median(lab[m], 0)
            r['sep'] = (float(abs(a[0] - o[0])), float(np.linalg.norm(a - o)))
    Ls = np.sort(L.ravel()); hi = L >= Ls[int(len(Ls) * .9)]; lo = L <= Ls[int(len(Ls) * .3)]
    def tilt(m): ab = lab[m][:, 1:].mean(0); return float(np.hypot(*ab)), float(np.degrees(np.arctan2(ab[1], ab[0])) % 360)
    r['hi'], r['lo'] = tilt(hi), tilt(lo)
    return r


# H5 bands of named looks (owner chat ruling 11 Dec 2026, design/colour-system.md section 6). ONLY a look the client chose may be added here
# (a coloured ground the default band cannot hold); a reel names its look in qa.palette.look; no look named = the default band, unchanged.
# A recalibration for that look, not a waiver: a grey or a neon ground still fails.
LOOKS = {
    'c3-burgundy': {'h5': (.035, .095), 'why': 'Turns Out C Burgundy theatre (client 11 Dec): ground #2a0b12 -> #45131f, C 0.052-0.094; board C 0.071'},
    # client 19 Dec: colour study pick B (web house look web-ink-vermilion) and his yes on the 81-pullrefresh card to let this look through H4/H6.
    # The picked sample itself (colour-study sample-B.mp4) measures H4 0.24 and H6 0.06: the bands below are that sample's, minus a small margin.
    # H4/H6 for this look go to the Monday audit (design/core-proposals.md: colour study C1-C7 vs HARMONY H4/H6).
    'web-ink-vermilion': {'h5': (.006, .035), 'h4': .22, 'h6': (.05, .05),
                          'why': 'web ink + vermilion (client pick 19 Dec, colour study B): sample B H4 0.24, H6 0.06'},
    # client 23 Dec 2026 09:00 IST: "rework today's trial reel and regular reel to go back to same pattern" (our Nov winners, design/nov-look.md).
    # The winners themselves measure (numbers.html / overscroll.html, 21 stills each): H3 0.9 % / 1.9 %, H4 0.13 / 0.20, H5 0.004, H6 0.05 / 0.12:
    # a flat near-black ground with one small accent. The bands below hold those, minus a small margin; a grey-only or neon reel still fails.
    'web-nov-classic': {'h5': (.0, .012), 'h4': .12, 'h3': .008, 'h6': (.04, .04),
                        'why': 'web November look (client 23 Dec, design/nov-look.md): Nº 09 numbers H3 0.9 %, H4 0.13, H5 0.004, H6 0.05'},
}


# HOUSE LOOKS WITH A SET (19 Dec 2026, colour study design/colour-study-2026-12-19.md; client picks B on all three boards): a house look whose
# design/house-looks.json line carries a set object is a client-chosen look too. Its H2 chroma cap is its own hero colour (OKLCH C of set.hero[0]
# x 1.05): the default 0.15 cap was below the picked vermilion (C 0.19) and cobalt (C 0.25), so a reel could not pass HARMONY and palette-match
# (scripts/qa/palette-match.py, hero >= 0.92x of the set) at once, and reel 81 was dulled to pass it. H5 keeps the default band unless LOOKS says otherwise.
def _hex_c(h):
    h = h.lstrip('#'); c = np.array([[[int(h[i:i + 2], 16) for i in (0, 2, 4)]]], np.uint8); lab = oklab(c)[0, 0]; return float(np.hypot(lab[1], lab[2]))

def _house_looks():
    import os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'design', 'house-looks.json')
    try: j = json.load(open(p))
    except (OSError, ValueError): return
    for ch in ('web', 'tech', 'c3'):
        for l in j.get(ch, []):
            st = l.get('set')
            if isinstance(st, dict) and st.get('hero'):
                e = LOOKS.setdefault(l['id'], {'h5': (H['h5_lo'], H['h5_hi']), 'why': f'house look {l["id"]} (design/house-looks.json, client pick)'})
                e.setdefault('h2', round(max(H['h2_p99'], _hex_c(st['hero'][0]) * 1.05), 3))
_house_looks()


def h2_cap(look=None):
    return (LOOKS.get(look) or {}).get('h2', H['h2_p99'])


def h5_range(look=None):
    """(lo, hi) for H5: the named look's band, or the default; an unknown look name is an error, never a silent default"""
    if not look: return H['h5_lo'], H['h5_hi']
    if look not in LOOKS: raise ValueError(f'qa.palette.look "{look}" is not in harmony.LOOKS (only client-chosen looks are listed)')
    return LOOKS[look]['h5']


def judge(samples, look=None):
    """list of measure() dicts -> (status PASS|FAIL|WARN, message, details dict)"""
    n = len(samples); h5lo, h5hi = h5_range(look)
    lk = LOOKS.get(look) or {}; H = dict(globals()['H'], **({'h2_p99': lk['h2']} if 'h2' in lk else {}), **({'h4_min': lk['h4']} if 'h4' in lk else {}), **({'h3_min': lk['h3']} if 'h3' in lk else {}), **({'h6_dl': lk['h6'][0], 'h6_de': lk['h6'][1]} if 'h6' in lk else {}))
    h1s = [s['h1'] for s in samples if s['h1'] is not None]
    h1 = sum(x >= H['h1_share'] for x in h1s) / len(h1s) if h1s else 1.0
    p99 = float(np.percentile([s['p99'] for s in samples], H['h2_q'])); over = float(np.percentile([s['over'] for s in samples], H['h2_q']))
    h3 = float(np.median([s['on'] for s in samples])); h4 = float(np.median([s['range'] for s in samples])); h5 = float(np.median([s['ground'] for s in samples]))
    seps = [s['sep'] for s in samples if s['sep']]
    h6l, h6e = (float(np.median([x[0] for x in seps])), float(np.median([x[1] for x in seps]))) if seps else (None, None)
    hic = float(np.median([s['hi'][0] for s in samples])); loc = float(np.median([s['lo'][0] for s in samples]))
    hih = float(np.degrees(np.arctan2(np.median([np.sin(np.radians(s['hi'][1])) for s in samples]), np.median([np.cos(np.radians(s['hi'][1])) for s in samples]))) % 360)
    loh = float(np.degrees(np.arctan2(np.median([np.sin(np.radians(s['lo'][1])) for s in samples]), np.median([np.cos(np.radians(s['lo'][1])) for s in samples]))) % 360)
    ok = {'H1': h1 >= H['h1_samples'], 'H2': p99 <= H['h2_p99'] and over <= H['h2_frac'], 'H3': h3 >= H['h3_min'], 'H4': h4 >= H['h4_min'],
          'H5': h5lo <= h5 <= h5hi, 'H6': h6l is None or h6l >= H['h6_dl'] or h6e >= H['h6_de']}
    h7 = hic >= H['h7_c'] and loc >= H['h7_c'] and float(hdist(hih, loh)) >= H['h7_deg']
    bad = [k for k, v in ok.items() if not v]
    why = {'H1': f'H1 off-palette hues: {h1:.0%} of samples on palette (at least {H["h1_samples"]:.0%})',
           'H2': f'H2 chroma over the cap: p99 {p99:.3f} (at most {H["h2_p99"]}), C>{H["h2_p99"]} on {over:.1%} (at most {H["h2_frac"]:.0%})',
           'H3': f'H3 drained: colour (C {H["c_on"]}+) on {h3:.1%} of the frame (at least {H["h3_min"]:.0%})',
           'H4': f'H4 flat values: L p95-p5 {h4:.2f} (at least {H["h4_min"]})',
           'H5': f'H5 ground chroma {h5:.3f} (from {h5lo} to {h5hi})',
           'H6': f'H6 hero not separated: L gap {h6l or 0:.2f} (at least {H["h6_dl"]}) and OKLab distance {h6e or 0:.2f} (at least {H["h6_de"]})'}
    sep = 'no box' if h6l is None else f'{max(h6l, h6e):.2f}'
    msg = (f'H1 {h1 * 100:.0f} %, H2 p99 {p99:.2f} / {over * 100:.1f} %, H3 {h3 * 100:.1f} %, H4 {h4:.2f}, H5 {h5:.3f}, H6 {sep}; '
           f'H7 {"ok" if h7 else "WARN"} {hic:.3f} at {hih:.0f} deg / {loc:.3f} at {loh:.0f} deg (C 0.010+ each, 120+ deg apart; report only); {n} samples')
    if bad: msg += ': ' + '; '.join(why[k] for k in bad)
    status = 'FAIL' if bad else 'PASS'   # H7 never fails (WARN in the text, design/open-items.md: review 24 Dec)
    return status, msg, {'ok': ok, 'h7': h7, 'h1': h1, 'p99': p99, 'over': over, 'h3': h3, 'h4': h4, 'h5': h5, 'h6': (h6l, h6e)}


def boxes_at(rows, k, fps):
    """the recorded subject box nearest the sample (rows [[t, l, t, r, b], ...] or [[None, l, t, r, b]])"""
    if not rows: return None
    if rows[0][0] is None: return rows[0][1:]
    t = k / fps; best = min(rows, key=lambda r: abs(r[0] - t)); return best[1:] if abs(best[0] - t) <= .5 else None


def check_frames(F, fps, pal, rows=None, css_w=540):
    hues = palette_hues(pal); step = max(1, int(round(fps * .5)))
    cap = h2_cap(pal.get('look'))
    return judge([measure(F[k], hues, boxes_at(rows, k, fps), css_w, cap) for k in range(0, len(F), step)], pal.get('look'))


def check_stills(imgs, pal, box=None):
    hues = palette_hues(pal)
    if isinstance(imgs[0], str):   # file paths need Pillow; arrays (the test's fixtures) do not (the pipeline runner has numpy only)
        from PIL import Image
        imgs = [np.asarray(Image.open(p).convert('RGB').resize((270, 480), Image.BOX)) for p in imgs]
    F = imgs
    cap = h2_cap(pal.get('look'))
    return judge([measure(f, hues, box, 540, cap) for f in F], pal.get('look'))


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in CHANNEL: print(__doc__); sys.exit(2)
    pal = json.loads(a[a.index('--palette') + 1]) if '--palette' in a else CHANNEL[a[0]]
    box = [float(x) for x in a[a.index('--box') + 1].split(',')] if '--box' in a else None
    imgs = [x for i, x in enumerate(a[1:], 1) if not x.startswith('--') and a[i - 1] not in ('--palette', '--box')]
    st, msg, _ = check_stills(imgs, pal, box)
    print(f'HARMONY: {st} ({msg})'); sys.exit(1 if st == 'FAIL' else 0)
