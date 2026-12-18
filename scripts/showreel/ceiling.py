# N14 mixer ceiling (client, 12 Dec 2026). N14 says an effect hit may sit at most 6.5 dB over the bed (the median audible level of the mix). On 66-focus the hits
# ran +9.3 dB through 11 drafts and the check only stopped it at the final render. So the mixer now holds each effect hit at CAP_DB (6.0, a small margin under
# 6.5) over that level, by itself, on every new reel. A reel may mark up to MAX_ACCENTS cues "accent": true (the payoff); those may reach ACCENT_CAP_DB (8.0).
# A third accent is held to the normal cap. The measure is the lab's (scripts/qa/ref-lab.py hit_kinds): 16 kHz mono, 1024 frames every 256 samples, RMS dB;
# a hit's level = its loudest frame in the 6 frames from just before its onset, minus the median of the audible (over -50 dB) frames. The same functions
# the final OWNERCHECK reads, so the mixer, the draft and the final agree.
import json, os, re, numpy as np

CAP_DB, ACCENT_CAP_DB, MAX_ACCENTS = 6.0, 8.0, 2
N14_FROM = '2026-12-12'   # reels whose direction card GO line is dated on or after this get the ceiling by default (and the draft FAIL); scripts/draft.mjs holds the same date
SLOW = {'swell', 'whoosh', 'resolve', 'swish', 'riser', 'voice', 'rewind'}   # the lab leaves slow attacks out of N14 (ref-lab.py SLOW_CUES); the ceiling does too
GROUP_S = .2   # effects starting within this of an over-cap hit come down with it
FLOOR_DB = -12.0   # never lower one cue by more than this: a hit the voice sits on top of is left alone rather than silenced
# STEMS (18 Dec 2026, kit K0 "repeat faults first"; client yes on fixing the loud hits once in the kit). The old measure read the FULL mix at each cue: on
# glass-door draft #7 it said +8.3 dB, and the same mix with every effect removed still read +8.7 dB: it measured the voice's syllables under the cues, not the
# hits. So the ceiling pulled 20 of 24 effects down to its -12 dB floor and the effects sat 27 dB under the voice, while N14 never moved. From STEMS_FROM the
# level of a hit is what the EFFECTS add: the effects-only part of the mix (the mix minus the same mix with every effect silent), at the hit, over the median
# audible level of the full mix. The mixer prints it as "N14 STEMS: ..." and scripts/qa/lab-lines.py reads that line for N14 (sound.log next to the MP4).
STEMS_FROM = '2026-12-20'   # reels posting from the day-ahead builds of Sat 19 Dec; reels in progress keep the old measure
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def new_reel(cfg_path):
    """True when the reel's direction card has a GO line dated N14_FROM or later. The card is review/<channel>/<name>.direction.md, <name> from the config's "name".
    No card, no date or an older date: grandfathered (a client Good on an older mix stays)."""
    try: name = json.load(open(cfg_path)).get('name') or ''
    except (OSError, ValueError): return False
    for ch in ('web', 'tech', 'c3'):
        f = os.path.join(ROOT, 'review', ch, f'{name}.direction.md')
        if name and os.path.exists(f):
            g = re.search(r'^GO: [^\n]*?(\d{4}-\d{2}-\d{2})', open(f, encoding='utf8').read(), re.M)
            return bool(g) and g.group(1) >= N14_FROM
    return False


def enabled(C, cfg_path):
    """mix.ceiling true/false wins, then SOUND_CEILING=on|off, then: on for a new reel; with no reel config at all (a bare cue file) on."""
    v = (C.get('mix') or {}).get('ceiling')
    if v is not None: return bool(v)
    e = os.environ.get('SOUND_CEILING')
    if e in ('on', 'off'): return e == 'on'
    return True if not cfg_path else new_reel(cfg_path)


def stems_on(cfg_path):
    """SOUND_STEMS=on|off wins; else on for a reel whose captions.json postOn is STEMS_FROM or later (a bare cue file with no config: off, as before)."""
    e = os.environ.get('SOUND_STEMS')
    if e in ('on', 'off'): return e == 'on'
    if not cfg_path: return False
    try:
        name = json.load(open(cfg_path)).get('name') or ''
        post = (json.load(open(os.path.join(ROOT, 'templates/showreels/captions.json'))).get(name) or {}).get('postOn') or ''
    except (OSError, ValueError): return False
    return bool(post) and STEMS_FROM <= post < '2099'


def frame_db(mix, sr=48000):
    """The lab's level track of a stereo mix: 16 kHz mono, 1024-sample frames, hop 256, RMS in dB. Returns (db, step seconds)."""
    x = mix.mean(0); k = sr // 16000; x = x[:len(x) // k * k].reshape(-1, k).mean(1).astype(np.float32)
    N, hop = 1024, 256
    if len(x) < N + hop: return np.full(1, -90.0), hop / 16000.0
    idx = np.arange(N)[None, :] + hop * np.arange(1 + (len(x) - N) // hop)[:, None]
    return 20 * np.log10(np.sqrt((x[idx] ** 2).mean(1) + 1e-12)), hop / 16000.0


def levels(mix, times, sr=48000):
    """dB over the median audible level of the hit at each time (s), the loudest of the 6 frames from 70 ms before the onset to 100 ms after it."""
    db, step = frame_db(mix, sr); aud = db[db > -50]; ref = float(np.median(aud)) if len(aud) else -30.0
    out = []
    for t in times:
        i = int(max(t - .07, 0) / step); w = db[i:i + 6]
        out.append(float(w.max()) - ref if len(w) else -99.0)
    return out


def caps_for(cues):
    """Cap per cue, in order: CAP_DB, or ACCENT_CAP_DB for the first MAX_ACCENTS cues marked accent (by time)."""
    acc = sorted((i for i, c in enumerate(cues) if c.get('accent')), key=lambda i: float(cues[i]['t']))[:MAX_ACCENTS]
    return [ACCENT_CAP_DB if i in acc else CAP_DB for i in range(len(cues))]


def stem_levels(assemble, scale, times, sr=48000):
    """What the effects add at each hit: dB of (mix - the mix with every effect silent) over the median audible level of the full mix."""
    full = assemble(scale); dry = assemble([0.0] * len(scale))
    db, step = frame_db(full, sr); aud = db[db > -50]; ref = float(np.median(aud)) if len(aud) else -30.0
    fx, _ = frame_db(full - dry, sr); out = []
    for t in times:
        i = int(max(t - .07, 0) / step); w = fx[i:i + 6]
        out.append(float(w.max()) - ref if len(w) else -99.0)
    return out


def fit(assemble, stems, sr=48000, passes=6, stems_mode=False):
    """Lower each over-cap effect stem until its level is under its cap. assemble(scales) renders the mix. Returns (scales, one CEILING line).
    stems_mode: the level is what the effects add (stem_levels), not the full mix at the cue (levels), and an extra "N14 STEMS:" line follows."""
    cues = [st['c'] for st in stems]; caps = caps_for(cues)
    track = [i for i, c in enumerate(cues) if c.get('k') not in SLOW]
    times = [float(cues[i]['t']) for i in track]
    scale = [1.0] * len(stems); first = None; lv = []
    measure = (lambda sc: stem_levels(assemble, sc, times, sr)) if stems_mode else (lambda sc: levels(assemble(sc), times, sr))
    for _ in range(passes):
        lv = measure(scale)
        if first is None: first = list(lv)
        over = [(i, l - caps[i]) for i, l in zip(track, lv) if l - caps[i] > .05]
        if not over: break
        before = list(scale)
        for i, o in over:   # the frame at a hit holds every effect that starts with it (a whoosh, a move), so those come down by the same amount
            for j, st in enumerate(stems):
                if abs(float(cues[j]['t']) - float(cues[i]['t'])) <= GROUP_S and (j == i or not cues[j].get('accent')):
                    scale[j] = max(scale[j] * 10 ** (-(o + .15) / 20), 10 ** (FLOOR_DB / 20))
        if scale == before: break   # every stem at the floor: what is left over comes from the bed or the voice itself
    else:
        lv = measure(scale)
    held = sum(1 for i, l in zip(track, lv) if l - caps[i] > .5)   # still over after the effects were lowered: the bed or the voice is that loud there
    acc = sum(1 for c in cues if c.get('accent')); lowered = sum(1 for s in scale if s < .999)
    line = (f'CEILING: {len(track)} effect hits, loudest {max(first):+.1f} dB over the bed before, {max(lv):+.1f} dB after (cap {CAP_DB:+.1f}, accent {ACCENT_CAP_DB:+.1f}); '
            f'{lowered} lowered' + (f', {held} still over (bed beats over: lower the bed or pick a softer bed; the effects are already at the floor there)' if held else '') + f'; accents {min(acc, MAX_ACCENTS)} of {MAX_ACCENTS} allowed' + (f' ({acc - MAX_ACCENTS} extra held to the normal cap)' if acc > MAX_ACCENTS else '')) if track else 'CEILING: no effect hits'
    if stems_mode and track:
        mixed = levels(assemble(scale), times, sr)
        line += (f'\nN14 STEMS: median effect hit {float(np.median(lv)):+.1f} dB over the bed, loudest {max(lv):+.1f} dB ({len(track)} hits, what the effects add); '
                 f'the full mix at those moments {float(np.median(mixed)):+.1f} dB (mostly the voice; the old measure)')
    return scale, line
