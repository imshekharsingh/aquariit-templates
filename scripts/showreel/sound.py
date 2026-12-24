# Sound for seekable reels (owner, 23 Oct 2026: "audio and transition sounds are really important to support the hook").
# The reel study (scripts/study-reels.mjs) showed what holds people: sound from frame 0, a voice reading the hook, a quiet bed,
# and a hit or whoosh on every cut, all dense and loud (-14 LUFS). Here every sound is made in code from the scene's own cue list
# (window.CUES, written next to the MP4 by seek.mjs), so sound and picture share one timeline.
# Usage: python3 scripts/showreel/sound.py <cues.json> <out.wav> [narration.wav]
#   cues.json: { dur, bed: { bpm, origin, chords, soft?, lift? }, cues: [ { t, k, g?, p?, d?, text?, voice?, speed? } ] }
#   bed.dips: [[t0, t1, dB]] (optional): the bed drops dB over t0-t1 (the near silence before a reveal; 7 Dec 2026)
#   k: whoosh (d = length), swish (d; soft, for narrated reels), hit, boom, pop (p = pitch step), tap, thud, tick, click, shimmer, riser (d), voice (text; Kokoro, Apache-2.0, runs on the runner)
# Seeded noise only, so the same cues always give the same sound. The workflow levels the mix to -14 LUFS when it muxes.
# Sound follows the motion (sample 2, 6 Nov 2026). New cue kinds, each with its own seeded noise so the kinds above sound exactly as before:
#   move    (d, dir = 1 up / -1 down): air shaped to a transform's own length; starts ON the cue and swells with the move's speed (ease-in-out)
#   touch   a soft fingertip tap for micro-interactions (a tap ripple, a cursor press): rounded, low, with a tiny glint
#   snap    (p): a settle click with a short pitched body that overshoots and settles, like a spring landing
#   blip    (p): a soft tuned pluck for an element landing; give p from the bed's chord so pops sit in key
#   swell   (d): a soft riser that ENDS on the cue (into the fix): darker than riser, no hiss on top
#   resolve (notes = midi list): a low soft hit plus a bell chord that blooms on the fix
#   rustle  (d, p): paper: small crackles under soft air over d (page turns, folds, cut paper; 8 Nov 2026)
# New optional fields on any cue: x (screen x 0-540 px; with x2 it travels from x to x2 over the sound) places it in stereo,
#   r (0-1) sends it to a short room reverb (a tail on transitions). A cue without them sounds as before.
# Optional "mix" block: { duck: dB the bed drops under the voice (sidechain-style, attack/release in s), room: room length in s }.
#   Without "mix" the bed ducks the old way, so earlier reels render the same.
# Kit sound (13 Dec 2026, scripts/kit/kitsound.js; client: "sounds as things happen on the screen without breaking the audio apart"). Optional, only when set:
#   mix.tone: dB (e.g. -38): a soft room tone (warm noise, 70 Hz-1.6 kHz, slow breath) at that RMS under the voice's speech peak, half-ducked under the voice,
#     so a gap between phrases never drops to digital silence. Prints "ROOM TONE: ...".
#   mix.keys: [t, ...] key-word times, mix.key_db (default 6): every effect stem that starts from 0.15 s before to 0.40 s after a key word is ducked key_db more.
#     Prints "KEY DUCK: ...".
#   moments: { n, m, added, miss } from the kit: prints "SOUND MOMENTS: n of m on-screen moments carry a sound" (the draft report shows it).
# The element-detail bus (8 Nov 2026, scripts/showreel/detail.py): tick, blip, snap, touch, tap, click, pop and rustle cues get their own
#   level against the voice (peaks 10-16 dB under its speech peak), a 250 Hz high-pass and a transient lift, no voice duck; cues closer
#   than 60 ms merge. Prints "SOUND DETAIL: n of m element cues audible ..." and fails under 80% (design/mandatory.md item 8).
import json, os, sys, wave
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'voice'))
import say   # noqa: E402  the shared lexicon (scripts/voice/say.json): the hook voice says words the way the narration does
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ceiling   # noqa: E402  the N14 ceiling (12 Dec 2026): each effect hit stays at most 6.0 dB over the local bed, up to 2 marked accents at 8.0
import detail   # noqa: E402  the element-detail bus (8 Nov 2026): ticks, blips, snaps, touches heard, not buried under the voice
import foley   # noqa: E402  a scene's own list of placed recordings (24 Dec 2026)
import realsound   # noqa: E402  "sound": "real" in the reel config (24 Dec 2026): real recorded objects, no bed and no music
import samples   # noqa: E402  recorded CC0 effects (12 Nov 2026): each effect kind plays a real recorded sample; synthesized only as a fallback
# SOUND_DETAIL=off renders the old routing (details on the effects bus at their cue gain) and still prints the gate line: a before/after check
LEGACY = os.environ.get('SOUND_DETAIL') == 'off'
# SAY_CONFIG=<reel config.json> (set by the Showreel workflow) adds the config's own "say" on top of the lexicon
CONFIG = json.load(open(os.environ['SAY_CONFIG'])) if os.environ.get('SAY_CONFIG') else {}
SAY = CONFIG.get('say')
SAY_USED = []

SR = 48000
rng = np.random.default_rng(20)


def env_exp(n, tau):
    return np.exp(-np.arange(n) / (tau * SR))


def bandpass_sweep(x, f0, f1, q=1.2):
    # state-variable filter whose centre glides from f0 to f1 (log), the shape of a whoosh
    n = len(x); out = np.empty(n); lo = bp = 0.0
    fc = np.exp(np.linspace(np.log(f0), np.log(f1), n))
    fk = 2 * np.sin(np.pi * np.minimum(fc, SR / 6) / SR); dq = 1 / q
    for i in range(n):
        f = fk[i]; hi = x[i] - lo - dq * bp; bp += f * hi; lo += f * bp; out[i] = bp
    return out


def pan(m, p):   # p -1..1, constant power; p may be an array
    a = (np.asarray(p) + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)])


def whoosh(d, g=1, p=0):
    n = int(d * SR); k = np.linspace(0, 1, n)
    e = np.where(k < .68, (k / .68) ** 2.2, ((1 - k) / .32) ** 1.4)   # swells to the moment of the cut, then falls away fast
    f0, f1 = 300 * 2 ** p, 3200 * 2 ** p
    m = bandpass_sweep(rng.standard_normal(n), f0, f1, 1.4) * e
    return pan(m / (np.abs(m).max() + 1e-9) * .9 * g, np.linspace(-.6, .6, n))


def riser(d, g=1, p=0):
    n = int(d * SR); k = np.linspace(0, 1, n); e = k ** 2.6
    m = bandpass_sweep(rng.standard_normal(n), 400 * 2 ** p, 7000 * 2 ** p, 2.5)
    m = m / (np.abs(m).max() + 1e-9)
    f = 110 * 2 ** p * 2 ** (3 * k); ph = 2 * np.pi * np.cumsum(f) / SR
    m = (.7 * m + .25 * np.sin(ph) + .12 * np.sin(2 * ph)) * e
    return pan(m * g, np.sin(k * 9) * .4)


def hit(g=1, p=0, deep=False):
    n = int((1.1 if deep else .6) * SR); tt = np.arange(n) / SR
    f = (45 if deep else 70) * 2 ** p + (170 if deep else 140) * np.exp(-tt / .045)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, .38 if deep else .17)
    nz = rng.standard_normal(n); nz = np.convolve(nz, np.ones(6) / 6, 'same') * env_exp(n, .012)
    m = np.tanh(1.6 * (body + .55 * nz)) * g
    return pan(m, 0)


def pop(g=1, p=0):   # a word landing: woody pitched blip
    n = int(.16 * SR); tt = np.arange(n) / SR
    f0 = 520 * 2 ** (p / 12)
    f = f0 * (1 + .6 * np.exp(-tt / .012))
    m = (np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * env_exp(n, .045)
    m += .3 * rng.standard_normal(n) * env_exp(n, .003)
    return pan(m * g * .8, (p % 5 - 2) * .12)


def tap(g=1, p=0):   # a quiet UI tap (owner, 24 Oct: the pops were "big funky"): a soft, low-passed click with a short body
    n = int(.06 * SR); tt = np.arange(n) / SR
    nz = np.convolve(rng.standard_normal(n), np.ones(9) / 9, 'same') * env_exp(n, .004)
    m = .6 * nz + .5 * np.sin(2 * np.pi * 820 * 2 ** (p / 12) * tt) * env_exp(n, .012)
    return pan(m * g * .35, 0)


def thud(g=1, p=0):   # a soft stop: a low, short body, no click
    n = int(.25 * SR); tt = np.arange(n) / SR
    m = np.sin(2 * np.pi * (70 * 2 ** (p / 12) + 40 * np.exp(-tt / .03)) * tt) * env_exp(n, .07) * np.clip(tt / .004, 0, 1)
    return pan(m * g * .6, 0)


def swish(d=.4, g=1, p=0):   # a gentle air move for a cut under a voice: low, wide, no whistle
    n = int(d * SR); k = np.linspace(0, 1, n); e = np.sin(np.pi * k) ** 2
    m = bandpass_sweep(rng.standard_normal(n), 250 * 2 ** p, 1400 * 2 ** p, .7) * e
    return pan(m / (np.abs(m).max() + 1e-9) * .35 * g, np.linspace(-.4, .4, n))


def tick(g=1, p=0):
    n = int(.05 * SR); tt = np.arange(n) / SR
    m = np.sin(2 * np.pi * 2400 * 2 ** (p / 12) * tt) * env_exp(n, .008) + .5 * rng.standard_normal(n) * env_exp(n, .0015)
    return pan(m * g * .45, ((p * 7) % 9 - 4) * .1)


def click(g=1, p=0):
    n = int(.04 * SR); tt = np.arange(n) / SR
    m = np.diff(rng.standard_normal(n + 1)) * env_exp(n, .002) + np.sin(2 * np.pi * 1700 * tt) * env_exp(n, .006)
    return pan(m * g * .5, 0)


def shimmer(g=1, p=0):
    n = int(1.2 * SR); tt = np.arange(n) / SR; m = np.zeros(n)
    for j, f in enumerate([1760, 2637, 3520, 4186]):
        m += np.sin(2 * np.pi * f * 2 ** (p / 12) * tt + j) * env_exp(n, .25 + .1 * j) * np.clip(tt / (.03 + .04 * j), 0, 1)
    return pan(m * g * .14, np.sin(tt * 6) * .5)


# ---- sample 2 (6 Nov 2026): sound that follows the motion. Own seeded noise per cue, so the global rng (older kinds) is untouched ----
def _rng(t, k):
    return np.random.default_rng(abs(int(round(t * 1000))) * 31 + sum(map(ord, k)))   # abs: a cue may sit a little before 0 s


def lowpass(x, fc):
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (fr / fc) ** 4), len(x))


def move(d=.5, g=1, p=0, dir=1, r=None):
    # air whose loudness follows the speed of an ease-in-out move (sin^2), its filter sweeping the way the element travels
    r = r or np.random.default_rng(1); n = max(int(d * SR), 64); k = np.linspace(0, 1, n)
    e = np.sin(np.pi * k) ** 2 * np.clip(k / .05, 0, 1)
    lo, hi = 260 * 2 ** p, 2000 * 2 ** p
    m = bandpass_sweep(r.standard_normal(n), lo if dir >= 0 else hi, hi if dir >= 0 else lo, .9) * e
    m = m / (np.abs(m).max() + 1e-9)
    f = 90 * 2 ** p * 2 ** (dir * .5 * k); body = np.sin(2 * np.pi * np.cumsum(f) / SR) * e * .18   # a little weight under the air
    return (m * .42 + body) * g


def touch(g=1, p=0, r=None):
    r = r or np.random.default_rng(2); n = int(.09 * SR); tt = np.arange(n) / SR
    pad = lowpass(r.standard_normal(n) * env_exp(n, .006), 1400) * 3
    knock = np.sin(2 * np.pi * (300 * 2 ** (p / 12)) * tt) * env_exp(n, .02) * np.clip(tt / .002, 0, 1)
    glint = np.sin(2 * np.pi * 2600 * 2 ** (p / 12) * tt) * env_exp(n, .01) * .12
    return (pad * .5 + knock * .45 + glint) * g * .5


def snap(g=1, p=0, r=None):
    r = r or np.random.default_rng(3); n = int(.22 * SR); tt = np.arange(n) / SR
    f = 660 * 2 ** (p / 12) * (1 - .06 * np.exp(-tt / .03) * np.cos(2 * np.pi * 18 * tt))   # pitch overshoots, then settles
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, .05) * np.clip(tt / .0015, 0, 1)
    cl = lowpass(r.standard_normal(n) * env_exp(n, .0025), 5000)
    return (body * .55 + cl * .5) * g * .5


def blip(g=1, p=0, r=None):
    n = int(.14 * SR); tt = np.arange(n) / SR; f = 440 * 2 ** ((p + 12) / 12)
    m = (np.sin(2 * np.pi * f * tt) + .25 * np.sin(4 * np.pi * f * tt)) * env_exp(n, .05) * np.clip(tt / .003, 0, 1)
    m = m * np.clip((tt[-1] - tt) / .02, 0, 1)   # 23 Dec 2026: a 20 ms release; the note used to stop at 6 % level and tick (heard as scratch in a music-box theme)
    return m * g * .4


def swell(d=1, g=1, p=0, r=None):
    r = r or np.random.default_rng(4); n = int(d * SR); k = np.linspace(0, 1, n); e = k ** 2.2 * np.clip((1 - k) / .03, 0, 1)
    m = bandpass_sweep(r.standard_normal(n), 300 * 2 ** p, 3500 * 2 ** p, 1.6); m = m / (np.abs(m).max() + 1e-9)
    f = 220 * 2 ** (p / 12) * 2 ** k; ph = 2 * np.pi * np.cumsum(f) / SR
    return (.55 * m + .3 * np.sin(ph) + .1 * np.sin(1.5 * ph)) * e * g


def resolve(g=1, p=0, notes=None, r=None):
    n = int(1.8 * SR); tt = np.arange(n) / SR; hz = lambda m: 440 * 2 ** ((m - 69 + p) / 12)
    low = np.sin(2 * np.pi * (55 * 2 ** (p / 12) + 60 * np.exp(-tt / .04)) * tt) * env_exp(n, .22) * np.clip(tt / .003, 0, 1)
    bell = np.zeros(n)
    for j, m in enumerate(notes or [57, 64, 69, 73]):
        a = np.clip((tt - .012 * j) / .015, 0, 1)
        bell += (np.sin(2 * np.pi * hz(m) * tt + j) + .2 * np.sin(2 * np.pi * hz(m) * 2.01 * tt)) * env_exp(n, .55 - .06 * j) * a
    return (low * .6 + bell / 4 * .55) * g


def rustle(d=.5, g=1, p=0, r=None):
    # paper (8 Nov 2026, Turns Out journeys: page turns and folds): dense small crackles under a soft band of air, swelling and fading over d
    r = r or np.random.default_rng(5); n = max(int(d * SR), 64); k = np.linspace(0, 1, n)
    cr = r.standard_normal(n) * (r.random(n) < .012) * 3; cr = lowpass(cr, 6000 * 2 ** p) - lowpass(cr, 900 * 2 ** p)
    air = lowpass(r.standard_normal(n), 2600 * 2 ** p) - lowpass(r.standard_normal(n), 500)
    m = (cr * .8 + air * .25) * np.sin(np.pi * k) ** 1.5
    return m / (np.abs(m).max() + 1e-9) * .5 * g


# Elegant air (owner, 8 Nov 2026: "the whooshes and swells are too much; tone them down for a more elegant tone"): every air kind
# (whoosh, swish, riser, move, swell) sits AIR_DB lower, loses its top end above AIR_LP and has a shorter tail, so the element details
# (ticks, blips, snaps on the detail bus, unchanged) lead and the air sits behind them. Every channel that renders through this file.
AIR = {'whoosh', 'swish', 'riser', 'move', 'swell'}; AIR_DB = -5.5; AIR_LP = 7000


def air(s, tail=True):
    s = np.atleast_2d(np.asarray(s, dtype=float)); n = s.shape[1]
    out = np.stack([lowpass(ch, AIR_LP) for ch in s]) * 10 ** (AIR_DB / 20)
    if tail:   # the last 40% falls away faster (about a third shorter audible tail); a riser or swell ends on its cue and keeps its end
        k = np.linspace(0, 1, n); out *= np.where(k < .6, 1, np.clip((1 - k) / .4, 0, 1) ** .9)
    return out


def chime(g=1, p=0, r=None):   # 14 Dec 2026: a bright bell-like ping for a signature moment (the fix lands, the save card); recorded: elec_chime / triangle
    n = int(.9 * SR); tt = np.arange(n) / SR; f = 880 * 2 ** (p / 12)
    return (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * f * 2.76 * tt) * env_exp(n, .12)) * env_exp(n, .35) * np.clip(tt / .002, 0, 1) * g * .35


def zap(g=1, p=0, r=None):   # a short bright air tick (a photo flying past); recorded: hat_zap / hat_star / hat_gem
    r = r or np.random.default_rng(6); n = int(.08 * SR); x = np.diff(r.standard_normal(n + 1)) * env_exp(n, .012)
    return x / (np.abs(x).max() + 1e-9) * g * .4


def spark(g=1, p=0, r=None):   # 14 Dec 2026: a bright glint for a small act (a glow, a blink, a small card landing): energy above 2 kHz (N5 high ticks); recorded: hat_gem / hat_star / triangle
    n = int(.14 * SR); tt = np.arange(n) / SR; f = 3520 * 2 ** (float(np.clip(p, -12, 12)) / 24)
    x = (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 1.5 * tt)) * env_exp(n, .03) * np.clip(tt / .001, 0, 1)
    return x / (np.abs(x).max() + 1e-9) * g * .55


def rewind(d=.8, g=1, p=0, r=None):   # a tape spin-back (the reel itself rushing past); recorded: vinyl_backspin / vinyl_rewind
    return move(d, g, p, -1, r)


NEW_KINDS = {'rustle': rustle, 'move': move, 'touch': touch, 'snap': snap, 'blip': blip, 'swell': swell, 'resolve': resolve, 'chime': chime, 'zap': zap, 'rewind': rewind, 'spark': spark}


def place(s, x, x2=None):   # stereo from the element's place on screen (540 px wide); gentle, never hard left or right
    m = s.mean(0) * np.sqrt(2) if s.ndim == 2 else s
    a = (float(x) / 540 * 2 - 1) * .6
    b = a if x2 is None else (float(x2) / 540 * 2 - 1) * .6
    return pan(m, np.linspace(a, b, len(m)) if b != a else a)


def room(x, sec=.55):   # a short, bright room: early reflections and a quick tail
    r = np.random.default_rng(55); n = int(sec * SR)
    ir = r.standard_normal((2, n)) * env_exp(n, sec / 6); ir[:, :int(.006 * SR)] = 0
    ir = np.stack([lowpass(ir[0], 6000), lowpass(ir[1], 6000)])
    L = 1 << int(np.ceil(np.log2(x.shape[1] + n)))
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[:, :x.shape[1]]
    return y / (np.abs(y).max() + 1e-9) * np.abs(x).max()


def sidechain(vox, n, depth_db=9, attack=.02, release=.3):
    # an envelope follower on the voice (10 ms blocks), fast attack, slow release; the bed drops depth_db while the voice talks
    blk = int(.01 * SR); nb = n // blk + 1; v = np.abs(vox).max(0)[:n]
    lev = np.array([v[i * blk:(i + 1) * blk].max() if i * blk < len(v) else 0 for i in range(nb)])
    lev = np.clip(lev / (np.percentile(lev[lev > 0], 90) + 1e-9 if (lev > 0).any() else 1), 0, 1)
    env = np.zeros(nb); a, rl = np.exp(-.01 / attack), np.exp(-.01 / release); y = 0
    for i in range(nb):
        y = a * y + (1 - a) * lev[i] if lev[i] > y else rl * y + (1 - rl) * lev[i]; env[i] = y
    g = 10 ** (-depth_db * np.clip(env * 1.6, 0, 1) / 20)
    return np.interp(np.arange(n), np.arange(nb) * blk, g)


def voice(text, speed=1.1, name='af_heart'):
    try:
        from kokoro import KPipeline
        pipe = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')
        spoken, used = say.apply(text, SAY); SAY_USED.extend(x for x in used if x not in SAY_USED)
        a = np.concatenate([np.asarray(c[2], dtype=float).reshape(-1) for c in pipe(spoken, voice=name, speed=speed)])
    except Exception as e:   # no voice model on this machine: the reel keeps its sound effects and bed
        print('voice skipped:', e); return None
    a = np.interp(np.arange(0, len(a) * 2) / 2, np.arange(len(a)), a)   # 24 kHz -> 48 kHz
    on = np.argmax(np.abs(a) > .02 * np.abs(a).max()); a = a[max(0, on - 240):]   # start on the first syllable
    a = a / (np.abs(a).max() + 1e-9)
    a = np.tanh(1.8 * a) / np.tanh(1.8)   # a little density, like a broadcast voice
    print(f'voice: "{text}" {len(a) / SR:.2f} s')
    return pan(a * .95, 0)


def bed(dur, bpm, origin, chords, soft=False):
    # a quiet bed in time with the cuts: pad chord per bar, a soft sub on 1 and 3, closed hats on the offbeats.
    # soft (Turns Out, owner 31 Oct 2026: "smoother bed"): pad only, chords crossfade over a second, a held low note, no kick or hats
    n = int(dur * SR); out = np.zeros((2, n)); beat = 60 / bpm; bar = 4 * beat
    if soft: return soft_bed(n, bar, origin, chords)
    tt = np.arange(n) / SR; ph = (tt - origin) / bar; bi = np.floor(ph).astype(int); kb = ph - bi
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    pad = np.zeros(n)
    for b in np.unique(bi):
        notes = chords[b % len(chords)]; sel = bi == b
        # each bar's chord fades in over 0.35 s and hands over to the next
        e = np.clip(kb[sel] * bar / .35, 0, 1) * np.clip((1 - kb[sel]) * bar / .25 + .15, 0, 1)
        for j, m in enumerate(notes[1:]):
            for det in (-.003, .003):
                for h in range(1, 5):
                    pad[sel] += np.sin(2 * np.pi * hz(m) * (1 + det) * h * tt[sel] + j + h) / h ** 1.6 * e * .08
        f = hz(notes[0]); kk = kb[sel] * 4 % 2 * beat   # seconds since beat 1 or 3
        sub = np.sin(2 * np.pi * f * tt[sel]) * np.exp(-kk / .55)
        kick = np.sin(2 * np.pi * (48 + 110 * np.exp(-kk / .03)) * kk) * np.exp(-kk / .16)
        pad[sel] += .28 * sub + .42 * kick   # light low end: phone speakers turn a heavy sub into mud under the voice
    out += pan(pad, 0) * .9
    hk = ((tt - origin) / (beat / 2)); hi = np.floor(hk).astype(int); hs = (hk - hi) * beat / 2
    nz = np.diff(rng.standard_normal(n + 1)) * .5
    hat = nz * np.exp(-hs / .025) * np.where(hi % 2 == 1, .16, .06)
    out += pan(hat, .25)
    return out


SCORE_CHORDS = {   # 14 Dec 2026 (client: "audio is still monotonous"): default chord sets per mood (midi; first note is the bass)
    'tense':   [[45, 57, 60, 64], [41, 57, 60, 65], [43, 55, 58, 62], [40, 55, 59, 64]],
    'lift':    [[48, 60, 64, 67, 71], [53, 60, 65, 69, 72], [55, 62, 67, 71, 74], [45, 60, 64, 69, 72]],
    'resolve': [[41, 57, 60, 64, 69], [48, 55, 64, 67, 72]],
}


def _pluck(n, f, dec=.12):
    tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) + .45 * np.sin(4 * np.pi * f * tt) * np.exp(-tt / (dec * .4)) + .2 * np.sin(6 * np.pi * f * tt) * np.exp(-tt / (dec * .25))) * np.exp(-tt / dec) * np.clip(tt / .002, 0, 1)


def score_bed(dur, bpm, origin, score):
    """A score in parts instead of one loop (14 Dec 2026): bed.score = [[t, mood, chords?], ...], mood tense | lift | resolve.
    tense: minor pad + a muted 8th-note pulse that builds through the part + quiet 16th hats (unease, forward motion)
    lift: major pad + kick on every beat + a bright 16th arpeggio of the chord tones + open hats on the offbeat (the fix: energy, brightness)
    resolve: a held major chord, no drums, the pulse gone (the payoff settles). Parts cross over in 0.25 s; a lift comes in hard (60 ms)."""
    n = int(dur * SR); tt = np.arange(n) / SR; beat = 60 / bpm; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    parts = sorted([[float(x[0]), x[1], x[2] if len(x) > 2 and x[2] else SCORE_CHORDS.get(x[1], SCORE_CHORDS['tense'])] for x in score])
    out = np.zeros((2, n))
    for i, (t0, mood, chords) in enumerate(parts):
        t1 = parts[i + 1][0] if i + 1 < len(parts) else dur + 1
        fi = .06 if mood == 'lift' else .25
        w = np.clip(np.minimum((tt - t0) / fi + 1, (t1 - tt) / .25 + .5), 0, 1); w = w * w * (3 - 2 * w)
        if not w.any(): continue
        if mood == 'resolve':
            layer = soft_bed(n, 4 * beat, t0, chords) * 1.15
        else:
            layer = bed(dur, bpm, origin, chords)
            bar = 4 * beat; ph = (tt - origin) / bar; bi = np.floor(ph).astype(int)
            pulse = np.zeros(n); step = beat / 2 if mood == 'tense' else beat / 4
            k0 = int(np.floor((t0 - origin) / step)); k1 = int(np.ceil((min(t1, dur) - origin) / step))
            for k in range(k0, k1):
                ts = origin + k * step
                if ts < t0 - 1e-6 or ts >= min(t1, dur): continue
                b = int(np.floor((ts - origin) / bar)); ch = chords[b % len(chords)]
                if mood == 'tense': m = ch[0] + 12 if k % 2 == 0 else ch[0] + 19; f = hz(m); dec = .07; amp = .10 * (.55 + .45 * min(1, (ts - t0) / max(.5, t1 - t0)))   # builds
                else: up = ch[1:] + [x + 12 for x in ch[1:]]; m = up[k % len(up)] + 12; f = hz(m); dec = .11; amp = .085
                i0 = int(ts * SR); L = min(int(.4 * SR), n - i0)
                if L > 0: pulse[i0:i0 + L] += _pluck(L, f, dec) * amp
            layer = layer + pan(pulse, -.2 if mood == 'tense' else .2)
            if mood == 'lift':   # four on the floor + an open hat on the offbeat
                for k in range(int(np.floor((t0 - origin) / beat)), int(np.ceil((min(t1, dur) - origin) / beat))):
                    ts = origin + k * beat
                    if ts < t0 - 1e-6 or ts >= min(t1, dur): continue
                    i0 = int(ts * SR); L = min(int(.25 * SR), n - i0)
                    if L <= 0: continue
                    q = np.arange(L) / SR; kick = np.sin(2 * np.pi * (50 + 120 * np.exp(-q / .025)) * q) * np.exp(-q / .14) * .32
                    layer[:, i0:i0 + L] += pan(kick, 0)
                    j0 = int((ts + beat / 2) * SR); L2 = min(int(.12 * SR), n - j0)
                    if L2 > 0: oh = np.diff(rng.standard_normal(L2 + 1)) * np.exp(-np.arange(L2) / SR / .06) * .07; layer[:, j0:j0 + L2] += pan(oh, .3)
        out += layer * w
    return out


def soft_bed(n, bar, origin, chords):
    tt = np.arange(n) / SR; hz = lambda m: 440 * 2 ** ((m - 69) / 12); pad = np.zeros(n)
    nb = int(np.ceil((tt[-1] - origin) / bar)) + 2
    for b in range(-1, nb):
        t0 = origin + b * bar; sel = (tt > t0 - 1.2) & (tt < t0 + bar + 1.2)
        if not sel.any(): continue
        k = tt[sel] - t0; e = np.clip((k + 1.0) / 2.0, 0, 1) * np.clip((bar + 1.0 - k) / 2.0, 0, 1); e = e * e * (3 - 2 * e)   # smooth 2 s crossfades
        notes = chords[b % len(chords)]
        for j, m in enumerate(notes[1:]):
            for det in (-.002, .002):
                for h in (1, 2):
                    pad[sel] += np.sin(2 * np.pi * hz(m) * (1 + det) * h * tt[sel] + j * 1.3 + h) / h ** 2.2 * e * .07
        pad[sel] += np.sin(2 * np.pi * hz(notes[0]) * tt[sel]) * e * .13
    trem = 1 + .06 * np.sin(2 * np.pi * .18 * tt)   # a slow breath in the pad
    y = pad * trem; fr = np.fft.rfftfreq(n, 1 / SR)   # a gentle low-pass in the frequency domain: warm, no fizz on phone speakers
    z = np.fft.irfft(np.fft.rfft(y) / np.sqrt(1 + (fr / 2200) ** 4), n)
    return pan(z, 0) * .95


def room_tone(n, seed=91):
    """A soft room tone, RMS 1: seeded noise shaped warm (high-pass 70 Hz, a gentle 1/f tilt, low-pass 1.6 kHz), a slow breath, slightly wide."""
    r = np.random.default_rng(seed); x = r.standard_normal((2, n)); x[1] = .7 * x[0] + .3 * x[1]
    L = 1 << int(np.ceil(np.log2(n + 1))); fr = np.fft.rfftfreq(L, 1 / SR)
    h = 1 / np.sqrt(1 + (70 / np.maximum(fr, 1e-3)) ** 4) / np.sqrt(1 + (fr / 1600) ** 4) / np.sqrt(np.maximum(fr, 20) / 200)
    y = np.fft.irfft(np.fft.rfft(x, L) * h, L)[:, :n]
    tt = np.arange(n) / SR; y *= 1 + .12 * np.sin(2 * np.pi * .09 * tt) + .06 * np.sin(2 * np.pi * .23 * tt + 1.1)
    return y / (np.sqrt(np.mean(y ** 2)) + 1e-12)


def key_duck(stems, keys, db=6.0, before=.15, after=.40):
    """Ducks every effect stem whose start falls in a key word's window by db (stems change in place). Returns how many were ducked."""
    f, n = 10 ** (-float(db) / 20), 0
    for st in stems:
        t = float(st['t'])
        if any(k - before <= t <= k + after for k in keys):
            st['s'] = st['s'] * f; n += 1
            if st['peak'] is not None: st['peak'] *= f
    return n


def reverb(x, sec=1.4, mix=.18):
    n = int(sec * SR); ir = rng.standard_normal((2, n)) * env_exp(n, sec / 5); ir[:, :int(.012 * SR)] = 0
    L = 1 << int(np.ceil(np.log2(x.shape[1] + n)))
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[:, :x.shape[1]]
    return x + mix * y / (np.abs(y).max() + 1e-9) * np.abs(x).max()


def main(cues_path, out_path, narration=None):
    C = json.load(open(cues_path)); dur = float(C['dur']); n = int(dur * SR); real = realsound.on(CONFIG) and not C.get('fx3d')
    if C.get('foley'): foley.main(C, out_path); return   # a wordless story: real recordings placed one by one (scripts/showreel/foley.py)
    if real:
        C, left = realsound.prepare(C)
        print(f'REAL OBJECTS: recorded sounds and a recorded room, no bed, no music; {left} musical cues left out')
    if SAY:   # a config "say" entry that matches no word of the narration or the hook voice stops the run, as in voice.py and techreel
        v = json.load(open(os.environ['SAY_CONFIG'])).get('voice')
        texts = [c['text'] for c in C['cues'] if c['k'] == 'voice'] + ([v['text']] if isinstance(v, dict) and v.get('text') else [])
        used = [u for t in texts for u in say.apply(t, SAY)[1]]
        bad = say.unused(SAY, used)
        if bad: sys.exit(f'"say" entries match no spoken word: {", ".join(bad)}')
    sfx = np.zeros((2, n + SR * 2)); vox = np.zeros((2, n + SR * 4)); wet = np.zeros((2, n + SR * 2)); det = np.zeros((2, n + SR * 2))
    def put(buf, s, t):
        i = int(round(t * SR)); a = max(0, i); s = s[:, a - i:]; buf[:, a:a + s.shape[1]] += s[:, :buf.shape[1] - a]
    # the voice first (hook voice cues + the narration), so the detail bus can be levelled against it
    for c in C['cues']:
        if c['k'] != 'voice' or float(c['t']) >= dur: continue
        v = voice(c['text'], c.get('speed', 1.1), c.get('voice', 'af_heart'))
        if v is not None: put(vox, v * c.get('g', 1), float(c['t']))
    if narration:   # the whole-reel voice from voice.py, from frame 0; the bed ducks under it
        with wave.open(narration) as w: v = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels()).T / 32767
        put(vox, v[:2] if v.shape[0] > 1 else np.vstack([v, v]), 0)
    if C.get('fx3d'):   # Turns Out 3D episodes: their own physical effects and mix (scripts/showreel/sound3d.py), VOICE CLEAR checked
        import sound3d
        mix = sound3d.mix(C['fx3d'], vox[:, :n], dur); fade = int(.004 * SR); mix[:, :fade] *= np.linspace(0, 1, fade); mix[:, -fade:] *= np.linspace(1, 0, fade)
        with wave.open(out_path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').T.copy().tobytes())
        print(f"wrote {out_path}: {dur:.2f} s, {len(C['fx3d']['cues'])} 3D-lane effects, bed"); return
    cues = C['cues'] if LEGACY else detail.merge(C['cues'])
    raw = sum(1 for c in C['cues'] if c.get('k') in detail.KINDS)
    stems = []   # every effect cue as its own stem, so the ceiling can set one hit's level without touching the others
    dpeak = detail.level(cues, detail.speech_peaks(vox[:, :n])[2], fx_db=(C.get('mix') or {}).get('fx_db')); hits = []
    bpeak = realsound.big(cues, detail.speech_peaks(vox[:, :n])[2], C['mix']['fx_db'], detail.KINDS) if real else None
    def _detail(s, k, g, t):   # a detail cue: shaped and set to its level on its own bus (the old routing: as is, on the effects bus at .75)
        if k not in detail.KINDS: return s / (np.abs(s).max() + 1e-9) * bpeak(k, g) if real else s
        if LEGACY: hits.append((t, .75 * float(np.abs(s).max()))); return s
        s = detail.shape(s, realsound.LPF_HZ) if real else detail.shape(s); s = s / (np.abs(s).max() + 1e-9) * dpeak(g); hits.append((t, dpeak(g))); return s
    for c in cues:
        k, t, g, p = c['k'], float(c['t']), c.get('g', 1), c.get('p', 0)
        if t >= dur or k == 'voice': continue
        if not LEGACY: t = detail.onset_lead(t)   # calm mix: every effect plays 20 ms before its cue (sound slightly before the picture)
        bus = sfx if LEGACY or k not in detail.KINDS else det
        if k in NEW_KINDS:   # sample 2 kinds: own seeded noise, stereo from x, room send r
            kw = {'r': _rng(t, k)}
            if k in ('move', 'swell', 'rustle', 'rewind'): kw['d'] = c.get('d', 1 if k == 'swell' else .5)
            if k == 'move': kw['dir'] = c.get('dir', 1)
            if k == 'resolve' and c.get('notes'): kw['notes'] = c['notes']
            s = NEW_KINDS[k](g=g, p=p, **kw)
            if not c.get('synth'): s = samples.swap(k, s, t, p, bool(c.get('tuned')), c.get('take'))   # synth: true keeps the tuned synthesized sound (21 Nov 2026: the fallback pack's blip is a tom drum)
            if k == 'swell': t -= kw['d']   # ends on the cue
            s = place(s, c.get('x', 270), c.get('x2'))
            if k in AIR: s = air(s, k != 'swell')
            s = _detail(s, k, g, t)
            stems.append({'bus': bus, 's': s, 't': t, 'c': c, 'peak': hits[-1][1] if k in detail.KINDS else None}); continue
        if k == 'whoosh': s = whoosh(c.get('d', .6), g, p); t -= .68 * c.get('d', .6)   # peak lands on the cue
        elif k == 'swish': s = swish(c.get('d', .4), g, p); t -= .5 * c.get('d', .4)
        elif k == 'riser': s = riser(c.get('d', 1), g, p); t -= c.get('d', 1)   # ends on the cue
        elif k == 'boom': s = hit(g, p, True)
        else: s = {'hit': hit, 'pop': pop, 'tick': tick, 'click': click, 'shimmer': shimmer, 'tap': tap, 'thud': thud}[k](g, p)
        if not c.get('synth'): s = samples.swap(k, s, t, p, bool(c.get('tuned')), c.get('take'))
        if c.get('x') is not None: s = place(s, c['x'], c.get('x2'))
        if k in AIR: s = air(s, k != 'riser')
        s = _detail(s, k, g, t)
        stems.append({'bus': bus, 's': s, 't': t, 'c': c, 'peak': hits[-1][1] if k in detail.KINDS else None})
    det0 = det; vox = vox[:, :n]
    M = C.get('mix')
    keys = [float(k) for k in ((M or {}).get('keys') or [])]
    if keys and not LEGACY:
        kd = float((M or {}).get('key_db', 6)); nd = key_duck(stems, keys, kd)
        print(f'KEY DUCK: {nd} of {len(stems)} effects start on one of {len(keys)} key words, ducked {kd:.0f} dB more')
    B = C.get('bed')
    if B and B.get('score'):   # a score in parts (14 Dec 2026): tense -> lift -> resolve
        b = score_bed(dur, B['bpm'], B['origin'], B['score']); print('SCORE: ' + ' -> '.join(f"{x[1]} {float(x[0]):.2f} s" for x in sorted(B['score'], key=lambda x: float(x[0]))))
    else:
        b = bed(dur, B['bpm'], B['origin'], B['chords'], B.get('soft', False)) if B else np.zeros((2, n))
    if B and B.get('lift') is not None:   # the bed lifts into the payoff (Turns Out quality bar, point 7): +5 dB over 1.5 s from 'lift'
        k = np.clip((np.arange(n) / SR - float(B['lift'])) / 1.5, 0, 1); b = b * (1 + .78 * k * k * (3 - 2 * k))
    for d0, d1, db in (B or {}).get('dips') or []:   # a dip (7 Dec 2026, premium-standard Sound): the bed drops db from d0 to d1 with 60 ms ramps, the near silence before a reveal
        tt = np.arange(n) / SR; k = np.clip(np.minimum((tt - float(d0)) / .06, (float(d1) - tt) / .06), 0, 1); b = b * (1 - (1 - 10 ** (-float(db) / 20)) * k)
    tone = None
    if M and M.get('tone') is not None:   # kit sound: the room tone under everything, half-ducked under the voice
        ref = detail.speech_peaks(vox)[2] or .9
        tone = (realsound.room(n) if real else room_tone(n)) * ref * 10 ** (float(M['tone']) / 20)
        print(f"ROOM TONE: {float(M['tone']):.0f} dB under the voice's speech peak (RMS), half-ducked under the voice")
    if M:   # sample 2: sidechain-style ducking (attack / release) instead of the smoothed level below
        duck = sidechain(vox, n, M.get('duck', 9), M.get('attack', .02), M.get('release', .3))
    else:
        duck = np.convolve(np.abs(vox[0]), np.ones(2400) / 2400, 'same'); duck = 1 - .55 * np.clip(duck / (duck.max() + 1e-9) * 3, 0, 1)
    fx_duck = sidechain(vox, n, realsound.FX_DUCK_DB, .02, .2) if real else 1
    def assemble(scale):   # the whole mix with each effect stem at its own scale (1.0 = as placed); the ceiling below re-runs this
        sfx_, det_, wet_ = np.zeros((2, n + SR * 2)), np.zeros((2, n + SR * 2)), np.zeros((2, n + SR * 2))
        for st, sc in zip(stems, scale):
            put(det_ if st['bus'] is det0 else sfx_, st['s'] * sc, st['t'])
            if st['c'].get('r'): put(wet_, st['s'] * sc * float(st['c']['r']), st['t'])
        sfx_, det_, wet_ = sfx_[:, :n], det_[:, :n], wet_[:, :n]
        mix = B.get('gain', .5) * b * duck + .75 * reverb(sfx_) + 1.0 * vox if B else .75 * (sfx_ * fx_duck if real else reverb(sfx_)) + 1.0 * vox
        mix = mix + (det_ * fx_duck if real else det_)   # the detail bus: its own level against the voice, no voice duck (real objects step back 6 dB while words are spoken)
        if tone is not None: mix = mix + tone * np.sqrt(duck)   # half the bed's duck (in dB) under the voice
        if np.abs(wet_).max() > 0: mix = mix + .45 * room(wet_, (M or {}).get('room', .55))   # the room tail on transitions (cues with r)
        return np.tanh(1.3 * mix) * .8
    scale = [1.0] * len(stems)
    if ceiling.enabled(C, os.environ.get('SAY_CONFIG')) and not LEGACY:
        scale, cline = ceiling.fit(assemble, stems, SR, stems_mode=ceiling.stems_on(os.environ.get('SAY_CONFIG')))
        print(cline)
    hits = [(st['t'], st['peak'] * sc) for st, sc in zip(stems, scale) if st['peak'] is not None]
    line, ok = detail.gate(hits, vox, raw)
    print(line)
    mo = C.get('moments')
    if mo and mo.get('m'):
        pct = round(100 * mo['n'] / mo['m'])
        print(f"SOUND MOMENTS: {mo['n']} of {mo['m']} on-screen moments carry a sound ({pct}%), {mo.get('added', 0)} kit cues added" + (f"; silent: {', '.join(mo['miss'])}" if mo.get('miss') else ''))
    samples.report()
    # SOUND VARIETY (14 Dec 2026, client: "audio is still monotonous, sound elements way below expectation"): distinct recorded takes, the fewest distinct
    # kinds in any 5 s of the reel, the pitch range of tuned cues and the score's parts. Report row in the draft (PASS: 12+ takes, 4+ kinds in every 5 s, a
    # score in 2+ parts); WARN otherwise.
    fx = [(float(st['t']), st['c']['k']) for st in stems]
    takes = len({(k, f) for _, k, f in samples.TAKES}) if samples.TAKES else len({k for _, k in fx})
    wins = [len({k for t, k in fx if a <= t < a + 5}) for a in np.arange(0, max(.1, dur - 4.99), 1.0)] or [0]
    tp = [float(st['c'].get('p', 0)) for st in stems if st['c'].get('tuned')]
    parts = len((B or {}).get('score') or []) or 1
    vok = takes >= 12 and min(wins) >= 4 and parts >= 2
    print(f"SOUND VARIETY: {'ok' if vok else 'low'}: {takes} distinct sound takes, {min(wins)}-{max(wins)} kinds in any 5 s, tuned pitch range {(max(tp) - min(tp)) if tp else 0:.0f} semitones over {len(tp)} cues, score in {parts} part{'s' if parts > 1 else ''}")
    # BED LEVEL (14 Dec 2026, kit round): the bed under the voice and in the voice's gaps, in dB against the speech level (RMS of the loud voice frames).
    # The 76 review: a bed loud enough to fill pauses masks the cues; too quiet and the reel sounds empty. ok: -24..-12 under the voice, -18..-6 in the gaps.
    if B and float(np.abs(vox).max()) < 1e-4:
        print('BED LEVEL: skip: no voice in this mix (fake voice) to measure the bed against')
    elif B:
        fr = 2400; nb = n // fr
        def rms(x): return np.sqrt((x[:, :nb * fr].reshape(2, nb, fr) ** 2).mean(axis=(0, 2)) + 1e-12)
        vr, br = rms(vox), rms(B.get('gain', .5) * b * duck)
        sp = vr > np.percentile(vr, 60) * .5 if vr.max() > 0 else np.zeros(nb, bool); ref = float(np.median(vr[sp])) if sp.any() else 1.0
        under = 20 * np.log10(float(np.median(br[sp])) / ref) if sp.any() else 0.0; gap = 20 * np.log10(float(np.median(br[~sp])) / ref) if (~sp).any() else under
        bok = -24 <= under <= -12 and -18 <= gap <= -6
        print(f"BED LEVEL: {'ok' if bok else 'off'}: the bed sits {under:+.1f} dB under the voice and {gap:+.1f} dB in its gaps (against the speech level; ok -24..-12 and -18..-6)")
    hi = [st for st in stems if st['c']['k'] in ('spark', 'zap', 'chime')]
    print(f"HIGH TICKS: {len(hi) / max(dur, .1):.2f} bright cues a second ({len(hi)}: spark, zap, chime; N5 wants 0.15+ a second)")
    mix = assemble(scale)
    fade = int(.004 * SR); mix[:, :fade] *= np.linspace(0, 1, fade); mix[:, -fade:] *= np.linspace(1, 0, fade)
    pcm = (np.clip(mix, -1, 1) * 32767).astype('<i2').T.copy()
    with wave.open(out_path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print(f'wrote {out_path}: {dur:.2f} s, {len(cues)} cues' + (', bed' if B else ''))
    if not ok and not LEGACY: sys.exit('::error::' + line)


if __name__ == '__main__':
    main(*sys.argv[1:4])
