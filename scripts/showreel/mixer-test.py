#!/usr/bin/env python3
"""Calm-mix test (owner, 29 Nov 2026): a synthetic reel (one 300-3400 Hz voice band, three tick cues at known times, a crowd of cues in one
beat) goes through scripts/showreel/sound.py. Checks: (1) each effect's audible onset is within 10 ms of (cue time - 20 ms); (2) effects sit
UNDER the voice (median 8-24 dB under its speech peak) and a per-reel fx_db moves them; (3) a beat of 6 cues in 0.2 s becomes one sound and
no second holds over 3 sounds; (4) the gate fails 5 onsets in 1 s and a too-loud level, and passes the calm mix; (6) kit sound: a room tone
fills the gaps, an effect on a key word is ducked deeper, the moment count is printed. Runs in about 10 s.
  python3 scripts/showreel/mixer-test.py"""
import json, os, subprocess, sys, tempfile, wave
try:
    import numpy as np
except ImportError:   # the check runner has no numpy: skip, as ref-lab-test.py does
    print('mixer-test: skipped (numpy missing)'); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import detail  # noqa: E402
SR = 48000; fails = []


def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)


def voice_band(dur):
    r = np.random.default_rng(3); n = int(dur * SR); x = r.standard_normal(n)
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); f[(fr < 300) | (fr > 3400)] = 0; x = np.fft.irfft(f, n)
    x *= (np.sin(2 * np.pi * 4 * np.arange(n) / SR) > -.3); return x / np.abs(x).max() * .5


def run(tmp, cues, fx_db=None, dur=6.0):
    nar = os.path.join(tmp, 'v.wav'); v = (voice_band(dur) * 32767).astype('<i2')
    with wave.open(nar, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(v.tobytes())
    C = {'dur': dur, 'cues': cues}
    if fx_db is not None: C['mix'] = {'fx_db': fx_db}
    cp, op = os.path.join(tmp, 'c.json'), os.path.join(tmp, 'o.wav'); json.dump(C, open(cp, 'w'))
    env = dict(os.environ); env.pop('SFX_SAMPLES', None)
    r = subprocess.run([sys.executable, os.path.join(HERE, 'sound.py'), cp, op, nar], capture_output=True, text=True, env=env)
    with wave.open(op) as w: y = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).T / 32767
    return r, y, v / 32767


def effect_only(tmp, cues, dur=6.0):
    """The same reel with the voice muted: only the effects (renders with a silent narration)."""
    nar = os.path.join(tmp, 'z.wav')
    with wave.open(nar, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.zeros(int(dur * SR), '<i2').tobytes())
    cp, op = os.path.join(tmp, 'c2.json'), os.path.join(tmp, 'o2.wav'); json.dump({'dur': dur, 'cues': cues}, open(cp, 'w'))
    subprocess.run([sys.executable, os.path.join(HERE, 'sound.py'), cp, op, nar], capture_output=True, text=True)
    with wave.open(op) as w: return np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).T / 32767


with tempfile.TemporaryDirectory() as tmp:
    times = [1.0, 2.5, 4.0]
    cues = [{'k': 'tick', 't': t, 'g': 1} for t in times]
    r, y, v = run(tmp, cues)
    check(r.returncode == 0 and 'DENSITY max 1 in 1 s' in r.stdout, 'a calm reel renders and prints its density: ' + (r.stdout.strip().splitlines() or ['(nothing)'])[-3 if 'wrote' in r.stdout else -1][:150])
    # (1) onset of each effect (the voice muted run, so only the effects)
    e = effect_only(tmp, cues); m = np.abs(e).max(0)
    offs = []
    for t in times:
        a, b = int((t - .15) * SR), int((t + .15) * SR); w = m[a:b]; on = (a + int(np.argmax(w > .1 * w.max()))) / SR
        offs.append((on - t) * 1000)
    check(all(-32 <= o <= -8 for o in offs), f'each effect starts 8-32 ms before its cue (-20 ms lead, silent attack trimmed): {", ".join(f"{o:.0f} ms" for o in offs)}')
    # (2) level under the voice: mix of effects vs the voice's speech peak
    ref = detail.speech_peaks(v[None])[2]
    peaks = [np.abs(e[:, int((t - .05) * SR):int((t + .25) * SR)]).max() for t in times]
    db = 20 * np.log10(np.median(peaks) / ref)
    check(-24 <= db <= -8, f'effects sit under the voice: median effect peak {db:.1f} dB against the voice speech peak (want -24 to -8)')
    r2, _, _ = run(tmp, cues, fx_db=-24)
    line = [l for l in r2.stdout.splitlines() if l.startswith('SOUND DETAIL')][0]
    med = float(line.split('median ')[1].split(' dB')[0])
    line0 = [l for l in r.stdout.splitlines() if l.startswith('SOUND DETAIL')][0]; med0 = float(line0.split('median ')[1].split(' dB')[0])
    check(med < med0 - 4, f'a per-reel fx_db of -24 lowers the level against the voice ({med:.1f} dB, default {med0:.1f} dB)')
    # (3) one beat = one sound
    crowd = [{'k': k, 't': 2.0 + i * .035, 'g': 1} for i, k in enumerate(['tick', 'blip', 'snap', 'tap', 'click', 'pop'])]
    r3, _, _ = run(tmp, crowd)
    check('1 element sounds (from 6 cues)' in r3.stdout, 'six cues inside 0.2 s fold into one sound: ' + [l for l in r3.stdout.splitlines() if l.startswith('SOUND DETAIL')][0][:90])
    many = [{'k': 'tick', 't': 1.0 + i * .31, 'g': 1 + (i % 3) * .1} for i in range(14)]
    kept = [c for c in detail.merge(many) if c['k'] == 'tick']; ts = sorted(c['t'] for c in kept)
    check(max(sum(1 for u in ts if a <= u < a + 1) for a in ts) <= 3, f'a steady 0.31 s stagger is thinned to at most 3 a second (14 -> {len(kept)})')

    # (5) N14 ceiling (12 Dec 2026): loud effects (fx_db -2) sit well over the bed with the ceiling off and under 6.0 dB with it on; up to 2 "accent" cues may reach 8.0, a third is held
    import ceiling
    loud = [{'k': 'tick', 't': t, 'g': 1} for t in (1.0, 2.5, 4.0, 5.2)]
    def levels_of(cs, **mixkw):
        C = {'dur': 6.0, 'cues': cs, 'bed': {'bpm': 100, 'origin': 0, 'chords': [[45, 57, 64, 67, 71]], 'soft': True}, 'mix': {'fx_db': 2, **mixkw}}   # a quiet bed, no voice: the bed is what the hits are measured against
        cp, op = os.path.join(tmp, 'c5.json'), os.path.join(tmp, 'o5.wav'); json.dump(C, open(cp, 'w'))
        env = dict(os.environ); env.pop('SFX_SAMPLES', None); env.pop('SOUND_CEILING', None)
        r = subprocess.run([sys.executable, os.path.join(HERE, 'sound.py'), cp, op], capture_output=True, text=True, env=env)
        with wave.open(op) as w: y = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).T / 32767
        return ceiling.levels(y, [c['t'] for c in cs]), r.stdout
    off, _ = levels_of(loud, ceiling=False)
    on, out = levels_of(loud)
    check(max(off) > 6.5, f'without the ceiling the loud effects read over 6.5 dB ({max(off):+.1f} dB)')
    check(max(on) <= ceiling.CAP_DB + .3 and 'CEILING:' in out, f'with the ceiling every hit is held to 6.0 dB over the bed ({max(on):+.1f} dB): ' + [l for l in out.splitlines() if l.startswith('CEILING')][0][:120])
    acc = [dict(c, accent=True) for c in loud[:3]]
    lv_a, out_a = levels_of(acc + loud[3:])
    check(6.5 < max(lv_a[:2]) <= ceiling.ACCENT_CAP_DB + .3 and lv_a[2] <= ceiling.CAP_DB + .3 and lv_a[3] <= ceiling.CAP_DB + .3 and 'extra held' in out_a,
          f'two accents may reach 8.0 dB, the third is held to 6.0 ({", ".join(f"{x:+.1f}" for x in lv_a)} dB; levels of cues 1-4)')
    check(not ceiling.enabled({'mix': {'ceiling': False}}, None) and ceiling.enabled({}, None) and not ceiling.new_reel('scripts/explainer/focus.json'), 'the ceiling is on for a bare cue file, off when the reel says so, and off for a reel started before 12 Dec (66-focus)')

    # (6) kit sound (13 Dec 2026, scripts/kit/kitsound.js): a room tone fills the voice's gaps, and an effect on a key word is ducked about key_db more
    def gap_db(y, v):   # the mix's RMS in the voice's silent blocks, against the voice's speech peak
        blk = int(.01 * SR); m = np.abs(y).max(0); nb = min(len(m), len(v)) // blk
        vb = np.abs(v[:nb * blk]).reshape(nb, blk).max(1); yb = np.sqrt(np.mean(y[:, :nb * blk].reshape(2, nb, blk) ** 2, axis=(0, 2)))
        quiet = vb < .01 * vb.max(); return 20 * np.log10(max(float(np.median(yb[quiet])), 1e-9) / detail.speech_peaks(v[None])[2])
    def run_mix(cs, mix, silent=False):
        nar = os.path.join(tmp, 'v6.wav'); vv = (voice_band(6.0) * 32767 * (0 if silent else 1)).astype('<i2')
        with wave.open(nar, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(vv.tobytes())
        cp, op = os.path.join(tmp, 'c6.json'), os.path.join(tmp, 'o6.wav'); json.dump({'dur': 6.0, 'cues': cs, 'mix': mix}, open(cp, 'w'))
        env = dict(os.environ); env.pop('SFX_SAMPLES', None)
        rr = subprocess.run([sys.executable, os.path.join(HERE, 'sound.py'), cp, op, nar], capture_output=True, text=True, env=env)
        with wave.open(op) as w: yy = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).T / 32767
        return rr, yy, vv / 32767
    _, y0, v0 = run_mix([], {'duck': 8})
    r6, y6, v6 = run_mix([], {'duck': 8, 'tone': -38})
    g0, g6 = gap_db(y0, v0), gap_db(y6, v6)
    check(g0 < -70 and -52 <= g6 <= -32 and 'ROOM TONE: -38 dB' in r6.stdout, f'a room tone (mix.tone -38) fills the gaps between phrases: {g6:.1f} dB vs the speech peak (none: {g0:.1f} dB)')
    tk = [{'k': 'tick', 't': t, 'g': 1} for t in (1.0, 2.5, 4.0)]
    ra, ya, _ = run_mix(tk, {'duck': 8}, silent=True)   # the voice muted, so only the effects are measured
    rb, yb, _ = run_mix(tk, {'duck': 8, 'keys': [2.45], 'key_db': 6}, silent=True)
    lvl = lambda y, t: float(np.abs(y[:, int((t - .03) * SR):int((t + .12) * SR)]).max())
    da = 20 * np.log10(lvl(yb, 2.5) / lvl(ya, 2.5)); dn = 20 * np.log10(lvl(yb, 4.0) / lvl(ya, 4.0))
    check('KEY DUCK: 1 of 3' in rb.stdout and da < -2.5 and abs(dn) < 1.0, f'an effect on a key word is ducked deeper (key 2.45 s: {da:+.1f} dB at 2.5 s, {dn:+.1f} dB at 4.0 s off the key)')
    cp = os.path.join(tmp, 'c7.json'); json.dump({'dur': 6.0, 'cues': tk, 'moments': {'n': 5, 'm': 6, 'added': 2, 'miss': ['nudge #a 3.00 s']}}, open(cp, 'w'))
    r7 = subprocess.run([sys.executable, os.path.join(HERE, 'sound.py'), cp, os.path.join(tmp, 'o7.wav')], capture_output=True, text=True)
    check('SOUND MOMENTS: 5 of 6 on-screen moments carry a sound (83%)' in r7.stdout, 'the kit\'s moment count is printed for the draft report')

    # (8) real objects (24 Dec 2026, realsound.py): a config with "sound": "real" drops the bed and the musical cues and plays recordings only
    import realsound
    every = sorted(set(realsound.TAKES) | realsound.MUSICAL)
    C = {'dur': 24.0, 'cues': [{'k': k, 't': 1.0 + i, 'g': .3} for i, k in enumerate(every)] + [{'k': 'chime', 't': 23.0, 'take': 'shutter'}],
         'bed': {'bpm': 100, 'origin': 0, 'chords': [[45, 57, 64, 67, 71]]}, 'mix': {'duck': 8}}
    done = realsound.prepare(C)[0]
    check(done['bed'] is None and not any(c['k'] in realsound.MUSICAL for c in done['cues']) and all(os.path.exists(os.path.join(realsound.DIR, c['take'] + '.wav')) for c in done['cues']), 'real objects: no bed, no musical cue, and every take exists')
    cp, kp, op = (os.path.join(tmp, f) for f in ('c8.json', 'k8.json', 'o8.wav')); json.dump(C, open(cp, 'w')); json.dump({'name': 'x', 'sound': 'real'}, open(kp, 'w'))
    env = dict(os.environ, SAY_CONFIG=kp); env.pop('SFX_SAMPLES', None)
    r8 = subprocess.run([sys.executable, os.path.join(HERE, 'sound.py'), cp, op], capture_output=True, text=True, env=env)
    src = next((l for l in r8.stdout.splitlines() if l.startswith('SOUND SOURCE')), r8.stderr[-200:])
    check(r8.returncode == 0 and 'recorded CC0 samples (scripts/blender/recordings)' in src and 'synthesized' not in src and ', bed' not in r8.stdout, 'real objects: the mix renders from recordings only: ' + src[:110])

# (4) the gate
vox = voice_band(6.0)[None]
dense = [(1.0 + i * .2, .02) for i in range(5)]
line, ok = detail.gate(dense, vox); check(not ok and 'FAIL' in line and 'over 4 in 1 s' in line, 'the gate fails 5 onsets in one second: ' + line[-70:])
line, ok = detail.gate([(1.0, .02), (2.0, .02)], vox); check(ok, 'the gate passes two quiet sounds: ' + line[-60:])
line, ok = detail.gate([(1.0, .6), (2.0, .6)], vox); check(not ok and 'vs voice' in line, 'the gate fails effects at the voice level or louder: ' + line[-70:])
print('FAILED: ' + '; '.join(fails) if fails else 'mixer test: all pass'); sys.exit(1 if fails else 0)
