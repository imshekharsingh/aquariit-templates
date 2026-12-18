# Narration for explainer reels (owner, 23 Oct 2026: the voice runs the whole reel, captions follow it word by word).
# Speaks the config's voice.text with Kokoro-82M (Apache-2.0, CPU, no key) and writes the audio plus a timestamp for every word,
# so the scene times its beats and captions to the real voice (seek.mjs hands the words to window.setVoice before rendering).
# Usage: python3 scripts/showreel/voice.py <config.json> <out.wav> <words.json>
#   config.voice: { text, voice? (default af_heart), speed? (default 1.0), gap? (seconds of silence after each sentence, or a list
#   with one value per sentence; default none) }
#   gap (owner, 26 Oct: "each statement should be clear and long enough to understand"): each sentence is spoken on its own, its
#   own leading and trailing silence trimmed, and followed by exactly that much silence: a breath before the next statement
#   at (Channel 3 pilots, 31 Oct: the story is told over a physics run whose events happen at fixed times): one start time per
#   sentence, in seconds from the reel's start (null = a breath of `gap`, default 0.25 s, after the previous one); each sentence is
#   spoken on its own, trimmed, and placed at its time, so the voice lands on the scene's events. The scene is the source of truth
#   (window.VOICE = { text, at }); scripts/channel3/qa.mjs checks that the config matches it, preflight.mjs that every sentence fits its slot.
#   Pronunciation (owner, 5 Nov 2026: one way to say each word on every channel): every sentence goes through the shared lexicon
#   scripts/voice/say.json, plus the config's own "say" (word as written -> Kokoro markup or spoken words; it wins). A config "say"
#   entry that matches no spoken word stops the run.
#   speeds (11 Nov 2026: "Lock in your guess." was heard at 7.7 words/s): with at, one speed per sentence (null = speed), so a short
#   fixed line can be spoken slower than the rest.
import hashlib, json, os, re, sys, wave
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'voice'))
import say   # noqa: E402

SR = 48000
# Voice lock (10 Dec 2026, open-items 21). (a) The Kokoro weights are fetched at the revision in scripts/voice/kokoro-revision.txt (env
# KOKORO_REVISION wins; empty = the repo's main branch, as before, and the log says so). kokoro 0.9.4 calls hf_hub_download without a
# revision, so it is added here. The revision actually served is printed ("voice: weights revision ..."): copy it into the file.
# (b) The tail pad is in the trim below (merged earlier as #2880). (c) "voice-hash" covers every input of the voice and is printed and written
# to words.json, so a Draft voice and a render voice can be compared.
HERE = os.path.dirname(os.path.abspath(__file__))
REV_FILE = os.path.join(HERE, '..', 'voice', 'kokoro-revision.txt')
SERVED = {}


def revision():
    r = os.environ.get('KOKORO_REVISION', '').strip()
    if not r and os.path.exists(REV_FILE):
        r = ''.join(l.split('#')[0].strip() for l in open(REV_FILE))
    return r or None


def pin_weights(rev):
    """Add revision= to kokoro's hf_hub_download calls (model.py and pipeline.py) and note which snapshot each file came from."""
    import kokoro.model, kokoro.pipeline
    for m in (kokoro.model, kokoro.pipeline):
        orig = getattr(m, 'hf_hub_download', None)
        if orig is None: sys.exit(f'voice: {m.__name__} has no hf_hub_download: cannot pin the weights, update voice.py for this kokoro version')
        def get(*a, _o=orig, **k):
            if rev: k.setdefault('revision', rev)
            path = _o(*a, **k); mm = re.search(r'snapshots[/\\]([0-9a-f]{40})', str(path))
            if mm: SERVED[mm.group(1)] = 1
            return path
        setattr(m, 'hf_hub_download', get)


def voice_hash(cfg, parts, rev):
    """One hash over everything that decides the narration: the spoken text per sentence (after the lexicon), voice id, lang, speed(s),
    gap, at, the lexicon file, the config's own say, the weights revision and this script."""
    V = cfg['voice']
    d = {k: V.get(k) for k in ('text', 'voice', 'lang', 'speed', 'speeds', 'gap', 'at')}
    d.update(parts=parts, say=cfg.get('say'), lex=hashlib.sha1(open(os.path.join(HERE, '..', 'voice', 'say.json'), 'rb').read()).hexdigest(),
             rev=rev, code=hashlib.sha1(open(os.path.abspath(__file__), 'rb').read()).hexdigest())
    return hashlib.sha1(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12]


def spoken(cfg):
    """The sentences as Kokoro will speak them (after the lexicon) and the overrides used; exits on a config error. Shared by main and --hash."""
    V = cfg['voice']
    gaps = V.get('gap', 0); gap = (max(gaps) if gaps else 0) if isinstance(gaps, list) else float(gaps)
    at = V.get('at')
    parts = [x.strip() for x in re.findall(r'(?:[^.?!]|\.(?=\d))+[.?!]?', V['text']) if x.strip()] if gap or at else [V['text']]
    if at and len(at) != len(parts): sys.exit(f'voice.at has {len(at)} times for {len(parts)} sentences')
    speeds = V.get('speeds') or []
    if speeds and len(speeds) != len(parts): sys.exit(f'voice.speeds has {len(speeds)} values for {len(parts)} sentences')
    used = []
    for n, part in enumerate(parts):
        parts[n], u = say.apply(part, cfg.get('say')); used += [x for x in u if x not in used]
    bad = say.unused(cfg.get('say'), used)
    if bad: sys.exit(f'"say" entries match no spoken word: {", ".join(bad)} (check the spelling as written in voice.text)')
    return parts, used


def main(cfg_path, wav_path, words_path):
    cfg = json.load(open(cfg_path)); V = cfg['voice']
    rev = revision(); pin_weights(rev)
    from kokoro import KPipeline
    # lang (15 Nov 2026, the Echoes engine's British narrator bm_george): Kokoro's 'b' pipeline (British English), 'a' (American) by default
    pipe = KPipeline(lang_code=V.get('lang', 'a'), repo_id='hexgrad/Kokoro-82M')
    audio, words, off = [], [], 0.0
    gaps = V.get('gap', 0)   # one number for every breath, or a list: one breath per sentence (owner, 26 Oct: pauses that follow the thought)
    gap = (max(gaps) if gaps else 0) if isinstance(gaps, list) else float(gaps)
    at = V.get('at')
    speeds = V.get('speeds') or []
    parts, used = spoken(cfg)
    vh = voice_hash(cfg, parts, rev)
    print(f'voice-hash: {vh} (weights revision {rev or "UNPINNED"})')
    print(f'voice: {len(used)} pronunciation overrides: {say.label(used) or "none"}')
    for n, part in enumerate(parts):
        if at:   # placed at its own time: silence up to it (at least 0.12 s after the previous sentence)
            want = at[n] if at[n] is not None else off + (gap or .25)
            pad = max(want - off, .12 if n else 0)
            if pad > want - off + .01: print(f'voice: sentence {n + 1} starts {pad - (want - off):.2f} s late ({want:.2f} s wanted): the previous one ran long')
            if pad > 0: audio.append(np.zeros(int(pad * 24000))); off += pad
        pa, pw, po = [], [], 0.0   # this sentence's audio and words, timed from its own start
        sp = (speeds[n] if speeds and speeds[n] else None) or V.get('speed', 1.0)
        for r in pipe(part, voice=V.get('voice', 'af_heart'), speed=sp):
            a = np.asarray(r.audio, dtype=float).reshape(-1)
            toks = [k for k in (r.tokens or []) if re.search(r'\w', k.text or '')]
            if toks and all(k.start_ts is not None for k in toks):
                for k in toks: pw.append({'w': k.text, 's': po + k.start_ts, 'e': po + (k.end_ts or k.start_ts + .2)})
            else:   # no timestamps from the model: spread the chunk's words by length (good enough for captions)
                ws = r.graphemes.split(); L = sum(len(w) for w in ws) or 1; c = po
                for w in ws: d = len(a) / 24000 * len(w) / L; pw.append({'w': w, 's': c, 'e': c + d}); c += d
            pa.append(a); po += len(a) / 24000
        pa = np.concatenate(pa); lead = 0.0
        if gap or at:   # spoken one sentence at a time: trim the model's own silence (40 ms kept before, 90 ms after) so the pause is the gap
            env = np.convolve(np.abs(pa), np.ones(240) / 240, 'same'); nz = np.flatnonzero(env > .004 * env.max())
            if len(nz):   # 10 Dec 2026 (tech ear-note v2: "written" heard as "writ."): the start is found as before (word times unchanged); the end looks
                # down to 0.05 % of peak (-66 dB), keeps 150 ms after it and fades the last 40 ms, so a soft "-ten" survives
                nt = np.flatnonzero(env > .0005 * env.max()); last = max(nz[-1], nt[-1])
                i0, i1 = max(0, nz[0] - 960), min(len(pa), last + 3600); lead = i0 / 24000; pa = pa[i0:i1].copy()
                f = min(960, len(pa)); pa[-f:] *= .5 * (1 + np.cos(np.linspace(0, np.pi, f)))
        for w in pw: words.append({'w': w['w'], 's': round(off + max(0, w['s'] - lead), 3), 'e': round(off + max(0, w['e'] - lead), 3)})
        audio.append(pa); off += len(pa) / 24000
        if at: print(f'voice: sentence {n + 1} at {off - len(pa) / 24000:.2f}-{off:.2f} s: {part}')
        if gap and not at and n < len(parts) - 1:   # the breath after a sentence
            g = float(gaps[min(n, len(gaps) - 1)]) if isinstance(gaps, list) else gap
            audio.append(np.zeros(int(g * 24000))); off += g
    a = np.concatenate(audio)
    a = np.interp(np.arange(0, len(a) * 2) / 2, np.arange(len(a)), a)   # 24 kHz -> 48 kHz
    a = a / (np.abs(a).max() + 1e-9) * .9
    pcm = (np.stack([a, a]).T * 32767).astype('<i2')
    with wave.open(wav_path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    json.dump({'dur': round(off, 3), 'hash': vh, 'revision': sorted(SERVED) or rev, 'words': words}, open(words_path, 'w'), indent=0)
    print(f'voice: weights revision served {", ".join(sorted(SERVED)) or "unknown"}' + (f' (pinned to {rev})' if rev else ' (UNPINNED: put it in scripts/voice/kokoro-revision.txt)'))
    print(f'narration {off:.2f} s, {len(words)} words; first {words[:3]}; last {words[-1:]}')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--hash']:   # 18 Dec 2026 (local draft step, scripts/voice-pack.mjs): the voice-hash of a config without Kokoro, to find its cached voice pack
        c = json.load(open(sys.argv[2])); print(voice_hash(c, spoken(c)[0], revision()))
    else:
        main(*sys.argv[1:4])
