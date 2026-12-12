#!/usr/bin/env python3
"""studio-ear (12 Dec 2026): METERS for a reel's sound, so the client listens to 3-4 flagged moments (about 20 s) instead of the whole reel.

  python3 scripts/qa/ear.py <file.mp4|wav> [--label NAME] [--out DIR] [--words words.json] [--events events.json] [--cues x.cues.json] [--no-clips]

I CANNOT HEAR. Everything below is read from numbers (ffmpeg ebur128 / silencedetect / showspectrumpic, numpy FFT) and says what the numbers say.
A meter can tell a tonal glide from a noise burst and a centre sound from a side sound; it cannot tell whether either sounds good.
No third-party installs: ffmpeg + numpy only; the picture-sync maths is scripts/qa/ref-lab.py sound_sync (loaded when present).

Inputs
  <file>         MP4 or WAV with audio (any layout; summed/split as L, R, mid = (L+R)/2 = the MONO fold-down, side = (L-R)/2).
  --words F      JSON: {"words": [{"t": 1.2, "w": "return", "key": true, "end": 1.6}, ...], "last": 12.9}  (or a bare list of such rows, or {"keys": [t, ...]}).
                 `t` is the heard onset (voice.at line starts alone are not enough). Without it the masking check says "not checked".
  --events F     JSON list of picture-event times in seconds ([1.2, 3.4] or [{"t": 1.2, "name": "landing"}]); each is matched to the nearest sound hit (SYNC).
  --cues F       the reel's <name>.cues.json: each cue time is used as a picture event when --events is not given (placement check only).
Output: a plain-text report (stdout and DIR/ear.txt), DIR/ear.json (all numbers) and, unless --no-clips, per FLAG a 6 s WAV and a spectrogram PNG.
"""
import argparse, importlib.util, json, math, os, re, subprocess, sys
import numpy as np

SR = 48000
N, HOP = 1024, 240                # STFT: 21 ms window, 5 ms hop
HF = (1500, 9000)                 # effect band: where our effects (ticks, plips, glass) live and syllable vowels do not
VOICE = (150, 1200)               # voice band: fundamentals + first formants; a 2.3 kHz plip is outside it
ONSET_BIAS = 0.008                 # seconds added to the flux-frame time to give the onset (calibrated on tone bursts in ear-test.py)
PROTECT_BEFORE, PROTECT_AFTER, LAST_AFTER = 0.05, 0.15, 0.30   # studio-sound-designer "Protected words"
LEAD_LO, LEAD_HI = -90, 0         # ms: sound onset against its picture event (Ref 42: -60 to -90)


def run(cmd, text=True):
    return subprocess.run(cmd, capture_output=True, text=text)


def has_audio(path):
    r = run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=codec_name', '-of', 'csv=p=0', path])
    return bool(r.stdout.strip())


def load(path):
    r = run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], text=False)
    x = np.frombuffer(r.stdout, dtype=np.float32)
    x = x[:len(x) // 2 * 2].reshape(-1, 2)
    return x[:, 0].astype(np.float64), x[:, 1].astype(np.float64)


def loudness(path):
    r = run(['ffmpeg', '-nostats', '-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    s = r.stderr.split('Summary:')[-1]
    g = lambda pat: (lambda m: float(m.group(1)) if m else None)(re.search(pat, s))
    return {'lufs': g(r'I:\s+(-?[\d.]+) LUFS'), 'lra': g(r'LRA:\s+(-?[\d.]+) LU'), 'true_peak': g(r'Peak:\s+(-?[\d.]+) dBFS')}


def true_silence(path, db=-45, d=0.2):
    r = run(['ffmpeg', '-nostats', '-i', path, '-vn', '-af', f'silencedetect=n={db}dB:d={d}', '-f', 'null', '-'])
    st = [float(v) for v in re.findall(r'silence_start: (-?[\d.]+)', r.stderr)]
    du = [float(v) for v in re.findall(r'silence_duration: ([\d.]+)', r.stderr)]
    return [(s, d_) for s, d_ in zip(st, du)]


def stft(x):
    if len(x) < N: x = np.pad(x, (0, N - len(x)))
    fr = np.lib.stride_tricks.sliding_window_view(x, N)[::HOP]
    return np.abs(np.fft.rfft(fr * np.hanning(N), axis=1)).astype(np.float32) / (N / 4)   # sine of amplitude 1 -> about 1


FQ = np.fft.rfftfreq(N, 1 / SR)
BAND = lambda lo, hi: (FQ >= lo) & (FQ < hi)
TF = lambda i: (i * HOP + N / 2) / SR                  # frame centre time


def band_db(mag, lo, hi):
    return 10 * np.log10((mag[:, BAND(lo, hi)] ** 2).sum(axis=1) + 1e-12)


def smooth(v, k):
    return np.convolve(v, np.ones(k) / k, mode='same')


def voice_activity(mid):
    """Voice = the 150-1200 Hz band above (its 95th percentile - 30 dB), smoothed 55 ms, widened 40 ms. An estimate: no stem separation."""
    vdb = smooth(band_db(mid, *VOICE), 11)
    thr = np.percentile(vdb, 95) - 30
    act = vdb > thr
    k = 9
    act = np.convolve(act.astype(float), np.ones(k), mode='same') > 0
    return act, vdb, thr


def runs(mask, min_frames=1):
    out, i, n = [], 0, len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and mask[j]: j += 1
            if j - i >= min_frames: out.append((i, j))
            i = j
        else: i += 1
    return out


def detect_hits(mag, label):
    """Spectral-flux onsets in the effect band (HF). Per bin: positive step of the log magnitude; summed; peaks over median + 6 MAD, 60 ms apart."""
    m = mag[:, BAND(*HF)]
    lg = 20 * np.log10(m + 1e-6) + 100                          # 0 = -100 dBFS
    lg = np.clip(lg, 0, None)
    fl = np.concatenate([[0], np.maximum(lg[1:] - lg[:-1], 0).sum(axis=1)])
    med = float(np.median(fl)); mad = float(np.median(np.abs(fl - med))) or 1e-6
    thr = med + 6 * mad
    hits, last = [], -99
    for i in range(2, len(fl) - 2):
        if fl[i] > thr and fl[i] >= fl[i - 1] and fl[i] >= fl[i + 1] and (i - last) * HOP / SR > 0.06:
            j = i
            while j > 1 and fl[j - 1] > 0.3 * fl[i]: j -= 1     # walk back to where the rise starts
            last = i
            if hits and abs(TF(j) + ONSET_BIAS - hits[-1]['t']) < 0.03: continue     # two flux peaks off one rise
            hits.append({'i': j, 't': TF(j) + ONSET_BIAS, 'flux': float(fl[i]), 'src': label})
    return hits, med, thr


def tone_track(mag, i0):
    """Peak frequency (parabolic) of the effect band at frames i0+1, +4, +8 (5, 20, 40 ms after the rise), flatness of the 60 ms from the rise."""
    sel = np.where(BAND(*HF))[0]
    out = []
    for d in (1, 4, 8):
        i = min(i0 + d, len(mag) - 1)
        p = mag[i, sel] ** 2; k = int(p.argmax())
        if 0 < k < len(p) - 1:
            a, b, c = np.log(p[k - 1] + 1e-12), np.log(p[k] + 1e-12), np.log(p[k + 1] + 1e-12)
            off = 0.5 * (a - c) / (a - 2 * b + c + 1e-12)
        else: off = 0
        out.append(float(FQ[sel[k]] + off * (FQ[1] - FQ[0])))
    seg = mag[i0:i0 + 12][:, sel] ** 2 + 1e-12
    pw = seg.mean(axis=0)
    flat = float(np.exp(np.log(pw).mean()) / pw.mean())
    return out, flat


def describe(h, mid, side, left, right, vdb, vact, vmed):
    i = h['i']
    sl = slice(i, i + 20)                                       # 100 ms from the rise
    pre = slice(max(i - 25, 0), max(i - 8, 1))                  # 125 to 40 ms before
    e_mid = band_db(mid[sl], *HF); e_side = band_db(side[sl], *HF)
    em, es = float(e_mid.max()), float(e_side.max())
    pre_m = float(np.median(band_db(mid[pre], *HF))) if pre.stop > pre.start else -120
    srcmag = side if h['src'] == 'side' else mid
    freqs, flat = tone_track(srcmag, i)
    el, er = band_db(left[sl], *HF).max(), band_db(right[sl], *HF).max()
    lr = 10 * math.log10((10 ** (el / 10) + 10 ** (er / 10)) / 2 + 1e-12)
    in_voice = bool(vact[max(i - 6, 0):i + 1].any())            # voice active within 30 ms before the rise
    ch = side if h['src'] == 'side' else mid
    hfb = band_db(ch, *HF)
    pre_hf = float(np.median(hfb[pre])) if pre.stop > pre.start else -120
    hf_rise = float(hfb[i:i + 12].max()) - pre_hf                      # effect-band rise within 60 ms of the onset
    vpre = float(np.median(vdb[pre])) if pre.stop > pre.start else -120
    voice_rise = float(vdb[i:i + 12].max()) - vpre                     # voice-band rise: a syllable raises it, a 2 kHz plip does not
    sel = np.where(BAND(*HF))[0]; fr = 20 * np.log10(ch[min(i + 2, len(ch) - 1), sel] + 1e-9)
    prom = float(fr.max() - np.median(fr))                             # narrow line above the band floor: pitched sounds read 15+ dB
    h.update({
        'mid_db': em, 'side_db': es, 'side_minus_mid_db': es - em, 'rise_db': hf_rise, 'voice_rise_db': voice_rise, 'prominence_db': prom,
        'under_voice_db': (em if h['src'] != 'side' else es) - vmed,   # effect-band peak against the voice's median broadband level (estimate)
        'mono_loss_db': em - lr,                                    # < -6: the effect mostly cancels when L and R are summed
        'freq_hz': freqs, 'glide_hz': freqs[1] - freqs[0], 'flatness': flat,
        'tonal': prom >= 15 and flat < 0.2, 'in_voice': in_voice})
    return h


def merge_hits(hm, hs):
    """Union of mid and side hits: a side hit within 40 ms of a mid hit is the same event (kept as mid, side level recorded); otherwise side-only."""
    out = list(hm)
    tm = np.array([h['t'] for h in hm]) if hm else np.array([])
    for h in hs:
        if len(tm) and np.abs(tm - h['t']).min() <= 0.04: continue
        out.append(h)
    return sorted(out, key=lambda h: h['t'])


def read_words(path):
    d = json.load(open(path))
    rows = d if isinstance(d, list) else d.get('words', [])
    keys = [] if isinstance(d, list) else list(d.get('keys', []))
    words = [r for r in rows if isinstance(r, dict) and isinstance(r.get('t'), (int, float))]
    last = d.get('last') if isinstance(d, dict) else None
    if last is None and words: last = max(w['t'] for w in words)
    keyrows = [w for w in words if w.get('key')] + [{'t': k, 'w': '?', 'key': True} for k in keys]
    return words, keyrows, last


def load_events(path, cues):
    ev = []
    if path:
        d = json.load(open(path))
        ev = [float(e if isinstance(e, (int, float)) else e['t']) for e in d]
    elif cues:
        d = json.load(open(cues)).get('cues', [])
        ev = [float(c['t']) for c in d if isinstance(c.get('t'), (int, float))]
    return sorted(ev)


def sync(events, hit_times):
    """Offset of the nearest effect hit to each event (ms; - = sound early = the Ref 42 habit). Uses ref-lab sound_sync for the summary when it loads."""
    rows = []
    ht = np.array(sorted(hit_times))
    for t in events:
        if not len(ht): break
        j = int(np.abs(ht - t).argmin()); o = (ht[j] - t) * 1000
        rows.append({'event': t, 'hit': float(ht[j]), 'offset_ms': float(o), 'matched': abs(o) <= 250})
    summ = None
    try:
        spec = importlib.util.spec_from_file_location('reflab', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ref-lab.py'))
        rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
        summ = rl.sound_sync([int(round(t * 30 + 0.5)) for t in events], list(hit_times), lag=0.0)
    except Exception as e:                                       # ref-lab not loadable: own numbers only
        summ = None
    return rows, summ


def pcm_clip(path, t, out_wav, out_png, label):
    t0 = max(0.0, t - 2.0)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-t', '6', '-i', path, '-vn', '-ar', '48000', '-c:a', 'pcm_s16le', out_wav])
    r = run(['ffmpeg', '-v', 'error', '-y', '-i', out_wav, '-lavfi', 'showspectrumpic=s=900x360:legend=1:scale=log:fscale=lin:stop=10000:mode=combined', '-frames:v', '1', out_png])
    if r.returncode != 0:
        run(['ffmpeg', '-v', 'error', '-y', '-i', out_wav, '-lavfi', 'showspectrumpic=s=900x360:legend=0:stop=10000', '-frames:v', '1', out_png])
    return t0


def pick_flags(effects, protected, sync_rows, gaps, mono_lost):
    """3-4 moments worth the client's ears: (1) the loudest effect (the section turn?), (2) the effect nearest a protected word, (3) the worst picture sync
    (or, with no events, the first clean pitched effect in a gap), (4) the widest effect in the side channel / the effect most under the voice. 0.9 s apart."""
    f = []
    def add(t, why, kind):
        if all(abs(t - x['t']) > 0.9 for x in f) and len(f) < 4: f.append({'t': round(t, 3), 'why': why, 'kind': kind})
    if effects:
        loud = max(effects, key=lambda h: h['under_voice_db'])
        add(loud['t'], f"loudest effect ({loud['under_voice_db']:+.0f} dB against the voice level): is it the section turn, and does it feel too big?", 'loudest')
    if protected:
        near = min(protected, key=lambda p: abs(p['margin_ms']))
        if abs(near['margin_ms']) <= 500: add(near['t'], f"effect {near['margin_ms']:+.0f} ms from the key word '{near['word']}' (window -50 to +150 ms): is the word still clear?", 'mask')
    if sync_rows:
        m = [r for r in sync_rows if r['matched']]
        if m:
            w = max(m, key=lambda r: abs(r['offset_ms'] - (LEAD_LO + LEAD_HI) / 2))
            add(w['hit'], f"worst picture sync: sound {w['offset_ms']:+.0f} ms against its event at {w['event']:.2f} s (target {LEAD_LO} to {LEAD_HI}): does it feel early or late?", 'sync')
    else:
        tonal = [h for h in effects if h.get('tonal') and not h['in_voice']]
        if tonal: add(tonal[0]['t'], f"first clean pitched effect in a voice gap (glide {tonal[0]['glide_hz']:+.0f} Hz): the kind of sound that reads as a 'droplet'", 'tonal')
    side = [h for h in effects if h['src'] == 'side']
    if side:
        w = max(side, key=lambda h: h['side_db'])
        add(w['t'], 'the widest effect (side channel only, gone in mono): how does it sit under the voice?', 'wide')
    else:
        under = [h for h in effects if h['in_voice']]
        if under:
            w = max(under, key=lambda h: h['under_voice_db'])
            add(w['t'], f"the effect most exposed under the voice ({w['under_voice_db']:+.0f} dB against the voice level)", 'under')
    if len(f) < 3 and effects:
        ts = np.array([h['t'] for h in effects]); cnt = [(int((np.abs(ts - t) <= 0.5).sum()), t) for t in ts]
        n, t = max(cnt)
        if n >= 4: add(t, f'the busiest second ({n} effects within 1 s): does it sound like a machine gun or a rhythm?', 'busy')
    if len(f) < 3 and effects:
        w = max(effects, key=lambda h: abs(h['glide_hz']) if h['tonal'] else 0)
        if w['tonal']: add(w['t'], f"the pitched effect with the biggest glide ({w['glide_hz']:+.0f} Hz in 20 ms): does the pitch move read as 'arrival'?", 'glide')
    if len(f) < 3 and effects:
        add(effects[0]['t'], 'the first effect of the reel: does the sound language start in the first 2 s?', 'first')
    if len(f) < 3 and gaps:
        g = max(gaps, key=lambda g: g[1]); add(g[0] + g[1] / 2, f'the longest voice gap ({g[1] * 1000:.0f} ms): does the silence feel right?', 'gap')
    return sorted(f, key=lambda x: x['t'])


def analyse(path, words_path=None, events_path=None, cues_path=None):
    if not has_audio(path): return {'error': 'no audio track'}
    L, R = load(path); dur = len(L) / SR
    mid, side = (L + R) / 2, (L - R) / 2
    rep = {'file': os.path.basename(path), 'dur': dur, 'loudness': loudness(path)}
    rep['true_silence'] = true_silence(path)
    rmsdb = lambda x: 10 * math.log10(float((x ** 2).mean()) + 1e-12)
    corr = float(np.corrcoef(L, R)[0, 1]) if L.std() > 0 and R.std() > 0 else 1.0
    sec = int(dur)
    pc = [float(np.corrcoef(L[s * SR:(s + 1) * SR], R[s * SR:(s + 1) * SR])[0, 1]) for s in range(sec)
          if L[s * SR:(s + 1) * SR].std() > 1e-6 and R[s * SR:(s + 1) * SR].std() > 1e-6]
    rep['stereo'] = {'mid_dbfs': rmsdb(mid), 'side_dbfs': rmsdb(side), 'width_db': rmsdb(side) - rmsdb(mid), 'correlation': corr,
                     'min_second_correlation': min(pc) if pc else None, 'mono': (rmsdb(side) - rmsdb(mid)) < -45}
    M, S, ML, MR = stft(mid), stft(side), stft(L), stft(R)
    vact, vdb, thr = voice_activity(M)
    vmed = float(np.median(band_db(M, 100, 8000)[vact])) if vact.any() else -60.0
    rep['voice'] = {'active_share': float(vact.mean()), 'threshold_db': float(thr), 'median_level_db': vmed}
    gaps = [(TF(a) - N / 2 / SR + 0.0, (b - a) * HOP / SR) for a, b in runs(~vact, 24)]       # voice-free runs of 120 ms or more
    gaps = [(max(0, t), d) for t, d in gaps]
    rep['gaps'] = [{'t': round(t, 3), 'ms': round(d * 1000)} for t, d in gaps]
    rep['phrase_gaps_ms'] = [round(d * 1000) for t, d in gaps if d >= 0.25]
    hm, med_m, thr_m = detect_hits(M, 'mid'); hs, _, _ = detect_hits(S, 'side')
    side_active = rmsdb(side) > -75      # a side channel at numerical-noise level (a mono master) has no hits to find
    allh = merge_hits(hm, hs if side_active else [])
    words, keys, last = ([], [], None)
    if words_path: words, keys, last = read_words(words_path)
    wt = np.array([w['t'] for w in words]) if words else np.array([])
    effects, voice_hits = [], []
    for h in allh:
        describe(h, M, S, ML, MR, vdb, vact, vmed)
        is_voice = bool(len(wt) and np.abs(wt - h['t']).min() <= 0.045 and not h['tonal'])   # a pitched line on a word onset is a plip on the word (the masking case), not a consonant
        if is_voice: voice_hits.append(h); continue
        # an effect lifts the effect band by 8+ dB WITHOUT lifting the voice band (a syllable lifts both); side-only hits are effects when the voice is centred
        if h['rise_db'] < 8 or (h['src'] != 'side' and h['voice_rise_db'] >= 6 and not h['tonal']): voice_hits.append(h); continue
        h['confidence'] = 'high' if (h['src'] == 'side' or h['tonal'] or not h['in_voice']) else 'low (could be a consonant)'
        effects.append(h)
    sure = [h for h in effects if not h['confidence'].startswith('low')]
    rep['hits'] = {'detected': len(allh), 'voice_onsets_removed': len(voice_hits), 'effects': len(effects), 'effects_sure': len(sure)}
    rep['effects'] = [{k: (round(v, 3) if isinstance(v, float) else v) for k, v in h.items() if k != 'i' and k != 'flux'} for h in effects]
    n = len(sure) or 1
    rep['fold'] = {
        'effects_sure': len(sure), 'in_gaps': sum(1 for h in sure if not h['in_voice']), 'under_voice': sum(1 for h in sure if h['in_voice']),
        'side_only': sum(1 for h in sure if h['src'] == 'side'), 'lost_in_mono': sum(1 for h in sure if h['mono_loss_db'] < -6),
        'tonal': sum(1 for h in sure if h['tonal']), 'median_side_minus_mid_db': float(np.median([h['side_minus_mid_db'] for h in sure])) if sure else None}
    # masking against the protected windows
    prot, mask_hits = [], []
    if words_path:
        wins = [(k['t'] - PROTECT_BEFORE, k['t'] + PROTECT_AFTER, k['t'], k.get('w', '?'), 'key') for k in keys]
        if last is not None:
            lw = [w for w in words if w['t'] == last]
            lend = (lw[0].get('end') if lw and lw[0].get('end') else last + 0.4) + LAST_AFTER
            wins.append((last, lend, last, lw[0].get('w', 'last') if lw else 'last', 'last'))
        for h in effects:
            best = None
            for a, b, t0, w, kind in wins:
                inside = a <= h['t'] <= b
                margin = (h['t'] - a) * 1000 if h['t'] < t0 else (b - h['t']) * 1000
                d = min(abs(h['t'] - a), abs(h['t'] - b)) * 1000
                if best is None or d < best['d']: best = {'t': h['t'], 'word': w, 'kind': kind, 'inside': inside, 'd': d, 'margin_ms': (h['t'] - t0) * 1000}
            if best:
                prot.append(best)
                if best['inside']: mask_hits.append(best)
        rep['masking'] = {'checked': True, 'windows': len(wins), 'effects_inside_windows': [{'t': round(m['t'], 3), 'word': m['word'], 'kind': m['kind']} for m in mask_hits]}
    else:
        rep['masking'] = {'checked': False, 'note': 'no --words file: protected windows unknown, so masking is NOT checked'}
    ev = load_events(events_path, cues_path)
    srows, summ = sync(ev, [h['t'] for h in sure]) if ev else ([], None)
    rep['sync'] = {'events': len(ev), 'rows': [{k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()} for r in srows], 'ref_lab': summ,
                   'source': 'cue times' if (cues_path and not events_path) else 'picture events'}
    if srows:
        m = [r['offset_ms'] for r in srows if r['matched']]
        rep['sync']['median_ms'] = float(np.median(m)) if m else None
        rep['sync']['in_target'] = sum(1 for o in m if LEAD_LO <= o <= LEAD_HI)
        rep['sync']['matched'] = len(m)
    rep['flags'] = pick_flags(sure or effects, prot, srows, gaps, None)
    rep['_audio'] = {'dur': dur}
    return rep


def fmt(rep):
    if 'error' in rep: return f"EAR {rep.get('file', '')}: {rep['error']}"
    o, l, s, v = [], rep['loudness'], rep['stereo'], rep['voice']
    o.append(f"EAR {rep['file']}  ({rep['dur']:.1f} s).  I CANNOT HEAR: this is meters, not listening. Flags below are for the client's ears.")
    o.append(f"LOUDNESS  integrated {l['lufs']} LUFS (target -14 +-1), loudness range {l['lra']} LU, true peak {l['true_peak']} dBTP (target -1 or lower)")
    o.append(f"STEREO    {'MONO (side channel empty)' if s['mono'] else 'stereo'}: side {s['side_dbfs']:.1f} dBFS vs mid {s['mid_dbfs']:.1f} dBFS (width {s['width_db']:+.1f} dB), L/R correlation {s['correlation']:.3f}, lowest single second {s['min_second_correlation']}")
    f = rep['fold']; ne = f['effects_sure']
    o.append(f"MONO FOLD-DOWN  mono = (L+R)/2. Of {ne} effects found with confidence: {f['in_gaps']} start in a voice gap, {f['under_voice']} under the voice; {f['side_only']} exist only in the side channel and {f['lost_in_mono']} lose over 6 dB in mono (cancel when summed).")
    if ne:
        cl = f['in_gaps'] / ne * 100
        o.append(f"          -> {cl:.0f} % of effects stay clear of the voice in time; {f['lost_in_mono'] / ne * 100:.0f} % would vanish on a mono speaker; {f['tonal']} of {ne} are pitched (a narrow line 15+ dB above the band floor), the rest noise-like.")
    o.append(f"VOICE     active {v['active_share'] * 100:.0f} % of the time (estimate from the 150-1200 Hz band, no stem split)")
    pg = rep['phrase_gaps_ms']
    o.append(f"SILENCES  voice gaps of 250 ms or more (ms): {pg if pg else 'none'};  {len(rep['gaps'])} gaps of 120 ms or more in all;  true silence (everything under -45 dB for 200 ms+): {len(rep['true_silence'])}")
    h = rep['hits']
    o.append(f"HITS      {h['detected']} onsets in 1.5-9 kHz; {h['voice_onsets_removed']} dropped as voice (word onset or voice-band rise); {h['effects']} effects ({h['effects_sure']} sure: in a gap, pitched or side-only; the rest could be consonants)")
    shown = sorted([e for e in rep['effects'] if not e['confidence'].startswith('low')], key=lambda e: e['t'])[:40]
    for e in shown:
        fr = e['freq_hz']
        o.append(f"  fx {e['t']:7.3f} s {e['src']:>4} {'tonal' if e['tonal'] else 'noise'} f {fr[0]:.0f}->{fr[1]:.0f}->{fr[2]:.0f} Hz (glide {e['glide_hz']:+.0f}), side-mid {e['side_minus_mid_db']:+.0f} dB, vs voice {e['under_voice_db']:+.0f} dB, mono loss {e['mono_loss_db']:+.0f} dB, {'UNDER VOICE' if e['in_voice'] else 'in gap'}, {e['confidence']}")
    if len(rep['effects']) > len(shown): o.append(f"  ... {len(rep['effects']) - len(shown)} more (low confidence or past the first 40) in the json file")
    m = rep['masking']
    if not m['checked']: o.append('MASKING   ' + m['note'])
    else:
        ins = m['effects_inside_windows']
        o.append(f"MASKING   {m['windows']} protected windows (key word -50..+150 ms; last word to +300 ms after it): " + ('none hit' if not ins else 'HIT: ' + ', '.join(f"{i['t']:.2f} s on '{i['word']}' ({i['kind']})" for i in ins)))
    sy = rep['sync']
    if sy['events']:
        o.append(f"SYNC      {sy['events']} {sy['source']}; matched to an effect within 250 ms: {sy.get('matched', 0)}; median offset {sy.get('median_ms')} ms (- = sound early; target {LEAD_LO} to {LEAD_HI}); in target: {sy.get('in_target', 0)}")
        if sy['ref_lab']: o.append(f"          ref-lab SYNC: within 40 ms {sy['ref_lab']['s40']:.0f} %, within 80 ms {sy['ref_lab']['s80']:.0f} %, median {sy['ref_lab']['median_ms']:+.0f} ms")
        for r in sy['rows'][:12]: o.append(f"  event {r['event']:7.3f} s -> hit {r['hit']:7.3f} s  {r['offset_ms']:+6.0f} ms{'' if r['matched'] else '  (no hit within 250 ms)'}")
    else: o.append('SYNC      no picture events given (--events or --cues): sound/picture sync NOT checked')
    o.append('FLAGS     moments worth the client\'s ears (listen to each 6 s clip; the spectrogram crop is beside it):')
    for i, fl in enumerate(rep['flags'], 1): o.append(f"  {i}. {fl['t']:.2f} s  [{fl['kind']}] {fl['why']}" + (f"\n     clip {fl['wav']} (effect at 2.0 s into the clip)  spectrogram {fl['png']}" if fl.get('wav') else ''))
    if not rep['flags']: o.append('  none found (no effects detected)')
    return '\n'.join(o)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('media'); ap.add_argument('--label'); ap.add_argument('--out'); ap.add_argument('--words'); ap.add_argument('--events'); ap.add_argument('--cues')
    ap.add_argument('--no-clips', action='store_true')
    a = ap.parse_args()
    label = a.label or re.sub(r'\W+', '-', os.path.splitext(os.path.basename(a.media))[0])
    rep = analyse(a.media, a.words, a.events, a.cues)
    if 'error' not in rep and a.out and not a.no_clips:
        os.makedirs(a.out, exist_ok=True)
        for i, fl in enumerate(rep['flags'], 1):
            w, p = os.path.join(a.out, f'{label}-flag{i}-{fl["t"]:.1f}s.wav'), os.path.join(a.out, f'{label}-flag{i}-{fl["t"]:.1f}s.png')
            pcm_clip(a.media, fl['t'], w, p, label); fl['wav'], fl['png'] = w, p
    txt = fmt(rep)
    print(txt)
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        open(os.path.join(a.out, f'{label}-ear.txt'), 'w').write(txt + '\n')
        json.dump(rep, open(os.path.join(a.out, f'{label}-ear.json'), 'w'), indent=1, default=float)


if __name__ == '__main__':
    main()
