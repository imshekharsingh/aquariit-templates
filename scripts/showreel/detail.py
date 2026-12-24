# The element-detail bus (owner, 8 Nov 2026: "Where are the tick sounds? Have you only got whoosh and swish?").
# The small UI and texture sounds (tick, blip, snap, touch, tap, click, pop, rustle; techreel: plucks and clicks) were written into the
# cue lists at g 0.05-0.26, so after the -14 LUFS leveling they sat 25-35 dB under the voice and vanished, while whooshes stayed loud.
# This bus gives them their own level, set from the voice: each cue's peak sits 10-16 dB under the voice's speech peak (-13 dB, +-3 dB
# from the cue's own g against the reel's typical g, so a stagger that falls away still falls away), a gentle high-pass at 250 Hz and a
# short transient lift so they cut through, and NO voice duck (the bed still ducks). Pitch and stereo stay the cue's own.
# Cues closer than 60 ms merge into one (the louder g wins), so a dense stagger does not turn into noise.
# Gate (design/mandatory.md item 8): each cue's peak against the local voice level (the voice's speech peak within 1.5 s):
#   "SOUND DETAIL: n of m element cues audible (>= -18 dB vs voice); quietest -x dB": under 80% fails the render.
# CALM MIX (owner, 29 Nov 2026: "too many tick sounds, they feel unnecessary, make them less noisy or more soothing"; replaces the lab aim of
# effects over the voice): FEWER and SOFTER. (1) one sound per story beat: cues within BEAT_S (0.30 s) fold into the first, which takes the
# loudest g, and at most MAX_PER_S (3) sounds in any one second (the quietest go first); (2) softer and warmer: peak FX_DB (-17 dB) under the
# voice's speech peak (a reel may set cues "mix": {"fx_db": n}, relative to the voice so it survives the final -14 LUFS leveling), the
# high end rolled off above LPF_HZ (4.5 kHz), a short soft attack; (3) sync: each sample's silent lead-in is trimmed so its audible onset lands on
# the cue time, and every effect plays LEAD_S (20 ms) before it. Gate: SOUND DETAIL prints the density (max in 1 s, mean a second) and the level
# against the voice; it fails over MAX_ONSETS_1S (4) onsets in a second or a median level over LOUD_DB (-8 dB) against the voice.
# Used by scripts/showreel/sound.py (every scene on every channel) and techreel/audio/synth.py.
import numpy as np

SR = 48000
KINDS = {'tick', 'blip', 'snap', 'touch', 'tap', 'click', 'pop', 'rustle'}   # zap (14 Dec) stays on the effects bus: fast passes are texture, not counted details
TARGET_DB = FX_DB = -17.0
SPREAD_DB, HPF_HZ, LPF_HZ = 2.0, 250.0, 4500.0
BEAT_S, MAX_PER_S, MAX_ONSETS_1S, LOUD_DB = .30, 3, 4, -8.0
LEAD_S, ATTACK_S, ONSET_FRAC = .020, .004, .08


def merge(cues, kinds=KINDS, key='k'):
    """One sound per story beat: a detail cue within BEAT_S of the last kept one folds into it (the kept cue takes the larger g), then at most
    MAX_PER_S detail sounds in any one second (the quietest in a crowded second go first)."""
    out, last = [], None
    for c in sorted(cues, key=lambda c: float(c['t'])):
        if c.get(key) in kinds:
            if last is not None and float(c['t']) - float(last['t']) < BEAT_S:
                last['g'] = max(last.get('g', 1), c.get('g', 1)); last['accent'] = bool(last.get('accent') or c.get('accent')); continue
            c = dict(c); last = c
        out.append(c)
    while True:
        det = sorted((c for c in out if c.get(key) in kinds), key=lambda c: float(c['t']))
        bad = next((det[i:i + MAX_PER_S + 1] for i in range(len(det))
                    if len(det[i:i + MAX_PER_S + 1]) > MAX_PER_S and float(det[min(i + MAX_PER_S, len(det) - 1)]['t']) - float(det[i]['t']) < 1.0), None)
        if not bad: return out
        drop = min(bad, key=lambda c: float(c.get('g', 1))); out = [c for c in out if c is not drop]


def trim(s, frac=ONSET_FRAC):
    """Cuts the silent lead-in so the first audible sample (over frac of the peak) is sample 0, then a short soft attack."""
    s = np.atleast_2d(np.asarray(s, float)); m = np.abs(s).max(0); on = int(np.argmax(m > frac * (m.max() + 1e-12)))
    s = s[:, on:].copy(); a = min(s.shape[1], int(ATTACK_S * SR))
    if a: s[:, :a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    return s


def onset_lead(t):
    """Where a detail sound is placed: LEAD_S before its cue (sound slightly before the picture)."""
    return max(0.0, float(t) - LEAD_S)


def shape(s, lpf=LPF_HZ):
    """Warm and soft: high-pass 250 Hz and low-pass LPF_HZ (2nd order, magnitude), no transient lift, silent lead-in trimmed, soft attack."""
    s = np.atleast_2d(np.asarray(s, float)); n = s.shape[1]; L = 1 << int(np.ceil(np.log2(n + 2048)))
    fr = np.fft.rfftfreq(L, 1 / SR); h = 1 / np.sqrt(1 + (HPF_HZ / np.maximum(fr, 1e-3)) ** 4) / np.sqrt(1 + (fr / lpf) ** 4)
    return trim(np.fft.irfft(np.fft.rfft(s, L) * h, L)[:, :n])


def speech_peaks(vox):
    """10 ms block peaks of the voice (mono), the blocks where it speaks, and its overall speech peak (95th percentile)."""
    v = np.abs(np.atleast_2d(vox)).max(0); blk = int(.01 * SR); nb = len(v) // blk
    pk = v[:nb * blk].reshape(nb, blk).max(1) if nb else np.zeros(0)
    act = pk > .08 * (pk.max() if len(pk) else 0) if len(pk) else np.zeros(0, bool)
    ref = float(np.percentile(pk[act], 95)) if act.any() else 0.0
    return pk, act, ref


def level(cues, ref, kinds=KINDS, fx_db=None):
    """The peak each detail cue gets on the bus: fx_db (default FX_DB) under the speech peak, +-SPREAD_DB from its g against the reel's median g."""
    gs = [float(c.get('g', 1)) for c in cues if c.get('k') in kinds]
    med = float(np.median(gs)) if gs else 1.0
    ref = ref or .9   # no voice in this mix: level against a full-scale voice
    def peak(g):
        rel = np.clip(20 * np.log10(max(float(g), 1e-6) / (med or 1)), -SPREAD_DB, SPREAD_DB)
        return ref * 10 ** (((FX_DB if fx_db is None else float(fx_db)) + rel) / 20)
    return peak


def density(times):
    """(most onsets in any 1 s window, mean onsets a second) of the sound onset times."""
    t = sorted(float(x) for x in times)
    if not t: return 0, 0.0
    return max(sum(1 for u in t if a <= u < a + 1.0) for a in t), len(t) / max(t[-1] - t[0], 1.0)


def gate(hits, vox, raw=None):
    """hits: [(t, peak in the mix)]; raw = cues the scene wrote before beats were merged. Returns (line, ok): FAIL when over MAX_ONSETS_1S
    onsets fall in one second, or the median effect level against the local voice level is over LOUD_DB."""
    if not hits: return 'SOUND DETAIL: n/a (no element cues)', True
    mx, mean = density([t for t, _ in hits]); pk, act, ref = speech_peaks(vox)
    head = f'SOUND DETAIL: {len(hits)} element sounds' + (f' (from {raw} cues)' if raw else '') + f'; DENSITY max {mx} in 1 s, mean {mean:.2f} a second (limit {MAX_ONSETS_1S} in 1 s)'
    rel = []
    if act.any():
        for t, p in hits:
            a, b = max(0, int((t - 1.5) * 100)), int((t + 1.5) * 100)
            w = pk[a:b][act[a:b]]; loc = float(np.percentile(w, 95)) if len(w) else ref
            rel.append(20 * np.log10(max(p, 1e-9) / loc))
    med = float(np.median(rel)) if rel else None
    ok = mx <= MAX_ONSETS_1S and (med is None or med <= LOUD_DB)
    why = ([f'over {MAX_ONSETS_1S} in 1 s'] if mx > MAX_ONSETS_1S else []) + ([f'median {med:.1f} dB over {LOUD_DB:.0f} dB vs voice'] if med is not None and med > LOUD_DB else [])
    return head + (f'; median {med:.1f} dB vs voice' if med is not None else '; no voice in the mix') + ': ' + ('ok' if ok else 'FAIL (' + ', '.join(why) + ')'), ok
