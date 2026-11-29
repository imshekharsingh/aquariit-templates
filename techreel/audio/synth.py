"""Sound design: effects are real recorded CC0 samples (scripts/showreel/samples.py, 12 Nov 2026; synthesized only as a fallback), music synthesized in numpy: a pad per scene (the chord changes with the scene), a sound for every element
(owner, 8 Nov 2026: small = a high blip, medium = a mid snap, large = a low thud with a swish, panned by the element's x; make.py elements()),
bells on the hook and the takeaways, whooshes on scene changes, a kick on the hook, a thud on the hard stop,
and a resolving chord at the end. Light convolution reverb. The music ducks under the voice: voice about -15.6 dB RMS, music about
-25 dB RMS while the voice plays. Plucks and clicks ride the element-detail bus (scripts/showreel/detail.py, 8 Nov 2026): their own
level against the voice, no duck, and the SOUND DETAIL gate. render(events, vo_wav, dur, out_wav); the final loudness pass happens in make.py with ffmpeg."""
import os
import sys
import wave

import numpy as np
from scipy.signal import fftconvolve

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts', 'showreel'))
import detail   # noqa: E402  the element-detail bus shared with every channel (scripts/showreel/detail.py, 8 Nov 2026)
import samples   # noqa: E402  recorded CC0 effects (12 Nov 2026): bells, whooshes, kicks, thuds and element sounds play real recordings

SR = 48000
rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
CHORDS = {   # MIDI notes, low to high; a calm minor-to-major arc
    'Am9': [45, 57, 60, 64, 71], 'Fmaj7': [41, 57, 60, 64, 69], 'Cadd9': [48, 55, 60, 62, 67], 'G6': [43, 55, 59, 62, 64],
    'Dm9': [50, 57, 60, 65, 69], 'Em7': [40, 55, 59, 62, 67], 'Fmaj9': [41, 57, 60, 64, 67], 'Csus2': [48, 55, 60, 62, 67], 'C': [36, 55, 60, 64, 67],
}
PROGRESSION = ['Am9', 'Fmaj7', 'Cadd9', 'G6', 'Dm9', 'Em7', 'Fmaj9']


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def dec(n, tau):
    return np.exp(-np.arange(n) / (tau * SR))


def pad(notes, dur):
    n = int(dur * SR); tt = np.arange(n) / SR; out = np.zeros(n)
    for j, m in enumerate(notes):
        for det in (-.004, .004):
            for h in (1, 2, 3):
                out += np.sin(2 * np.pi * hz(m) * (1 + det) * h * tt + j * 1.3 + h) / h ** 1.8 * (.55 if j == 0 else .3)
    lfo = 1 + .08 * np.sin(2 * np.pi * .4 * tt)
    return out * lfo * env(n, .35, .45) / len(notes)


def pluck(m, g=1.0):
    n = int(.9 * SR); tt = np.arange(n) / SR; f = hz(m)
    out = sum(np.sin(2 * np.pi * f * h * tt) * dec(n, .5 / h) / h for h in (1, 2, 3, 4))
    return out * np.clip(tt / .003, 0, 1) * g * .5


def bell(m, g=1.0):
    n = int(2.2 * SR); tt = np.arange(n) / SR; f = hz(m)
    idx = 3.0 * dec(n, .25)
    out = np.sin(2 * np.pi * f * tt + idx * np.sin(2 * np.pi * f * 3.5 * tt)) * dec(n, .8)
    return out * np.clip(tt / .002, 0, 1) * g * .35


def click(g=1.0):
    n = int(.03 * SR)
    nz = np.diff(rng.standard_normal(n + 1)) * dec(n, .002)
    return (nz * .5 + np.sin(2 * np.pi * 2200 * np.arange(n) / SR) * dec(n, .004) * .4) * g * .5


def blip(f, g=1.0):
    """A small element: a short high tick (a sine blip with a click on top), 2-4 kHz."""
    n = int(.07 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * tt) * dec(n, .018) + .5 * np.sin(2 * np.pi * f * 1.5 * tt) * dec(n, .008)
    return (s + np.pad(click(1.4), (0, max(0, n - int(.03 * SR))))[:n]) * np.clip(tt / .0015, 0, 1) * g * .5


def snap(m, g=1.0):
    """A medium element: a mid pluck (400-1000 Hz) with a short noise snap on its attack."""
    p = pluck(m, 1.0)[:int(.45 * SR)]
    n = int(.02 * SR); nz = np.diff(rng.standard_normal(n + 1)) * dec(n, .003) * .35
    p[:n] += nz
    return p * env(len(p), 0, .1) * g


def lowhit(g=1.0, d=.32):
    """A large element: a low thud (90-150 Hz body) under a short band-passed swish, so it reads on a phone speaker too."""
    n = int(d * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(95 + 70 * np.exp(-tt / .03)) / SR) * dec(n, .11)
    x = rng.standard_normal(n); sw = np.convolve(x, np.ones(6) / 6, 'same') - np.convolve(x, np.ones(40) / 40, 'same')
    sw *= np.clip(tt / .04, 0, 1) * dec(n, .07)
    return (np.tanh(1.3 * body) * .8 + sw * 1.4) * g * .6


def pan(x, s):
    """Equal-power pan by the element's x (0-1080, the frame), up to 70% to a side. Returns (2, n)."""
    p = max(-1, min(1, (x - 540) / 540)) * .7
    a = (p + 1) * np.pi / 4
    return np.stack([s * np.cos(a), s * np.sin(a)]) * np.sqrt(2)


def whoosh(d=.5, g=1.0):
    """Noise through a band-pass whose centre sweeps up, swelling into the cut."""
    n = int(d * SR); k = np.linspace(0, 1, n)
    x = rng.standard_normal(n); out = np.empty(n); lo = bp = 0.0
    fc = np.exp(np.linspace(np.log(350), np.log(3200), n)); fk = 2 * np.sin(np.pi * fc / SR)
    for i in range(n):
        hi = x[i] - lo - .8 * bp; bp += fk[i] * hi; lo += fk[i] * bp; out[i] = bp
    e = np.where(k < .7, (k / .7) ** 2, ((1 - k) / .3) ** 2.2)   # a shorter tail (owner, 8 Nov 2026: "more elegant")
    out = out / (np.abs(out).max() + 1e-9) * e
    fr = np.fft.rfftfreq(n, 1 / SR); out = np.fft.irfft(np.fft.rfft(out) / np.sqrt(1 + (fr / 7000) ** 4), n)   # no top end above ~7 kHz
    return out * g * .5


def kick(g=1.0):
    n = int(.45 * SR); tt = np.arange(n) / SR
    f = 46 + 120 * np.exp(-tt / .035)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * dec(n, .14) * g * .9


def thud(g=1.0):
    n = int(.35 * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * (60 + 50 * np.exp(-tt / .02)) * tt) * dec(n, .09)
    nz = np.convolve(rng.standard_normal(n), np.ones(24) / 24, 'same') * dec(n, .015)
    return np.tanh(1.4 * (body + .6 * nz)) * g * .8


def place(buf, x, t):
    i = int(t * SR)
    if i >= len(buf): return
    if i < 0: x, i = x[-i:], 0
    buf[i:i + len(x)] += x[:len(buf) - i]


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def render(ev, vo_wav, dur, out_wav, chords=None):
    """ev: {'scenes': [(start, end)], 'plucks': [t], 'bells': [t], 'clicks': [t], 'whooshes': [t], 'kicks': [t], 'thuds': [t], 'final': t}"""
    n = int(dur * SR)
    music = np.zeros(n + SR * 3); sfx = np.zeros(n + SR * 3)
    prog = chords or PROGRESSION
    dets = []   # every element's sound by its size (make.py elements()): the detail bus, levelled against the voice below, no duck
    sc = ev['scenes']
    for i, (s, e) in enumerate(sc):
        place(music, pad(CHORDS[prog[i % len(prog)]], e - s + .5), s - .2)
    for j, el in enumerate(ev.get('elements', [])):
        i = max([k for k, (s, e) in enumerate(sc) if s <= el['t']] or [0])
        notes = CHORDS[prog[i % len(prog)]]
        k = {'s': 'blip', 'm': 'snap', 'l': 'low'}[el['size']]
        dets.append({'t': el['t'], 'k': k, 'g': el.get('g', 1) * {'s': .9, 'm': 1.0, 'l': 1.15}[el['size']], 'x': el['x'],
                     'm': notes[1 + (j % 4)] + 12, 'f': 2300 * 2 ** ((j * 5 % 12) / 24)})
    for t in ev['bells']: place(sfx, samples.swap('bell', bell(84, .7), t), t)
    for t in ev['whooshes']: place(sfx, samples.swap('whoosh', whoosh(.45, .7 * 10 ** (-5.5 / 20)), t), t - .32)   # 5.5 dB under the old level: the element details lead
    for t in ev['kicks']: place(sfx, samples.swap('kick', kick(1.0), t), t)
    for t in ev['thuds']: place(sfx, samples.swap('thud', thud(.9), t), t)
    if ev.get('final') is not None:   # the resolve: a full C major chord with a bell on top, ringing into the fade
        place(music, pad(CHORDS['C'], dur - ev['final'] + 1.5) * 1.6, ev['final'])
        for j, m in enumerate([60, 64, 67, 72]): place(sfx, pluck(m + 12, .45), ev['final'] + j * .06)
        place(sfx, samples.swap('bell', bell(96, .6), ev['final'] + .1), ev['final'] + .1)
        place(sfx, samples.swap('kick', kick(.7), ev['final']), ev['final'])
    ir = rng.standard_normal(int(1.5 * SR)) * dec(int(1.5 * SR), .32); ir[:int(.015 * SR)] = 0; ir /= np.abs(ir).sum() ** .5 * 6
    bed = music + sfx
    bed = bed + fftconvolve(bed, ir)[:len(bed)] * .9   # light room
    bed = bed[:n]
    # the voice: mono 48 kHz from tts.py, set to about -15.6 dB RMS where it speaks
    with wave.open(vo_wav) as w:
        v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float64) / 32767
    vo = np.zeros(n); vo[:min(n, len(v))] = v[:n]
    win = int(.05 * SR)
    venv = np.sqrt(np.convolve(vo ** 2, np.ones(win) / win, 'same'))
    active = venv > .02 * venv.max()
    vo *= 10 ** ((-15.6 - rms_db(vo[active])) / 20)
    # duck: music sits at about -25 dB RMS while the voice plays, and rises about 5 dB in the gaps
    # slow duck: the music only rises in pauses longer than about half a second, so it does not pump between lines
    act = np.convolve(active.astype(float), np.ones(int(.6 * SR)) / int(.6 * SR), 'same')
    bed *= 10 ** ((-25 - rms_db(bed[active])) / 20) if active.any() else 1
    bed *= 1 + (10 ** (5 / 20) - 1) * (1 - np.clip(act, 0, 1))
    # the detail bus: 250 Hz high-pass, a transient lift, each peak 10-16 dB under the voice's speech peak, cues within 60 ms merged
    # small = high blip, medium = mid snap, large = low thud with a swish; panned by the element's x
    det = np.zeros((2, n)); hits = []; K = {'blip', 'snap', 'low'}
    dets_raw = dets; dets = detail.merge(dets, K); peak = detail.level(dets, detail.speech_peaks(vo)[2], K)
    for c in dets:
        x = blip(c['f'], 1) if c['k'] == 'blip' else snap(c['m'], 1) if c['k'] == 'snap' else lowhit(1)
        x = samples.swap({'blip': 'tick', 'snap': 'snap', 'low': 'low'}[c['k']], x, c['t'])
        if c['k'] != 'low':   # the low hit keeps its body: the 250 Hz high-pass would take it away
            x = detail.shape(x)[0]
        else:
            x = detail.trim(x)[0]
        if c['k'] == 'snap':
            x = x + .25 * fftconvolve(x, ir)[:len(x)]
        st = pan(c['x'], x); st = st / (np.abs(st).max() + 1e-9) * peak(c['g']); hits.append((detail.onset_lead(c['t']), peak(c['g'])))
        i0 = int(detail.onset_lead(c['t']) * SR)
        if i0 < n: det[:, i0:i0 + st.shape[1]] += st[:, :n - i0]
    line, ok = detail.gate(hits, vo, len(dets_raw))
    print(line)
    src = samples.report()
    mix = (vo + bed)[None, :] + det
    fade = int(.35 * SR); mix[:, -fade:] *= np.linspace(1, 0, fade)
    # a look-ahead peak limiter at -1.5 dBFS instead of saturation (tanh bent the voice's loudest syllables)
    thr = 10 ** (-1.5 / 20)
    need = np.minimum(1, thr / (np.abs(mix).max(0) + 1e-9))
    la = int(.004 * SR)
    from scipy.ndimage import minimum_filter1d
    g = minimum_filter1d(need, size=2 * la + 1)
    rel = np.exp(-1 / (.08 * SR)); out_g = np.empty_like(g); cur = 1.0
    for i in range(len(g)):
        cur = g[i] if g[i] < cur else cur * rel + g[i] * (1 - rel)
        out_g[i] = cur
    mix = mix * out_g
    st = (np.clip(mix.T, -1, 1) * 32767).astype('<i2')
    with wave.open(out_wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
    return {'voice_rms_db': float(round(rms_db(vo[active]), 1)), 'music_rms_under_voice_db': float(round(rms_db(bed[active]), 1)),
            'detail': line, 'detail_ok': ok, 'source': src}
