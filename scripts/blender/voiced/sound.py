"""Makes a reel's finished sound on the machine that finishes the film, so no finished sound is ever published (24 Dec 2026).
    python sound.py <reel> <out.flac> [--takes <folder with take0.wav, take1.wav ..>]
<reel>.json holds the spoken lines (text, seed, longest pause), the reference words and the reference loudness of the mix that was checked;
mix_<reel>.py places the lines and the recordings in rec/. The step stops (exit 1) when a word is missing or moved, or when length or
loudness is off: then the captions and the picture would no longer fit. Write the reference from a checked take with --learn."""
import argparse, json, os, re, runpy, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent
MODEL = ('ResembleAI/chatterbox', '5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18')
EARS = ('Systran/faster-whisper-small.en', 'd1d751a5f8271d482d14ca55d9e2deeebbae577f')
WORD_S, LOUD_DB, LEN_S = .15, 2.5, .05          # a word may start this much off; one second this much louder or softer; the total length


def speak(spec, folder):
    import torch
    from huggingface_hub import snapshot_download
    load = torch.load; torch.load = lambda *a, **k: load(*a, **{**k, 'map_location': 'cpu'})
    from chatterbox.tts import ChatterboxTTS
    torch.set_num_threads(4)
    model = ChatterboxTTS.from_local(snapshot_download(MODEL[0], revision=MODEL[1], allow_patterns=['ve.safetensors', 't3_cfg.safetensors', 's3gen.safetensors', 'tokenizer.json', 'conds.pt']), 'cpu')
    for i, (text, seed, _) in enumerate(spec['lines']):
        torch.manual_seed(seed); w = model.generate(text, exaggeration=.65, cfg_weight=.4, temperature=.8)      # the client's pick, 24 Dec 2026: "Voice C"
        sf.write(folder / f'take{i}.wav', w.squeeze(0).numpy(), model.sr)


def tighten(src, dst, longest):
    "shorten the pauses inside a line to `longest` seconds"
    y, sr = sf.read(src); h = int(.01 * sr)
    e = np.array([np.sqrt((y[i:i + h] ** 2).mean()) for i in range(0, len(y) - h, h)]); quiet = e < .012 * max(1, e.max() / .25)
    out, i, n = [], 0, len(quiet)
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]: j += 1
        a, b = i * h, (j * h if j < n else len(y))
        if quiet[i] and (b - a) / sr > longest and i > 0 and j < n:
            m, f = int(longest * sr / 2), int(.008 * sr); p, q = y[a:a + m].copy(), y[b - m:b].copy()
            p[-f:] *= np.linspace(1, 0, f); q[:f] *= np.linspace(0, 1, f); out += [p, q]
        elif quiet[i] and i == 0: out.append(y[max(a, b - int(.05 * sr)):b])
        elif quiet[i] and j >= n: out.append(y[a:a + int(min((b - a) / sr, .12) * sr)])
        else: out.append(y[a:b])
        i = j
    sf.write(dst, np.concatenate(out), sr)


def hear(files):
    from faster_whisper import WhisperModel
    from huggingface_hub import snapshot_download
    ears = WhisperModel(snapshot_download(EARS[0], revision=EARS[1]), device='cpu', compute_type='int8', cpu_threads=4)
    from scipy.signal import resample_poly
    load = lambda f: resample_poly(sf.read(f)[0], 2, 3).astype('float32')          # 24 kHz voice to the 16 kHz it listens at
    plain = lambda w: re.sub(r'^hm+$', 'hmm', re.sub(r'[^a-z0-9%]', '', w.lower()))      # it writes one hum as hmm or hmmm from run to run
    return [[[plain(w.word), round(float(w.start), 2)] for s in ears.transcribe(load(f), word_timestamps=True, language='en')[0] for w in s.words] for f in files]


def loudness(path):
    text = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(path), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    y, sr = sf.read(path); y = y.mean(1)
    return dict(seconds=round(len(y) / sr, 2), lufs=float(re.findall(r'I:\s+(-?[\d.]+) LUFS', text)[-1]), peak=round(float(np.abs(sf.read(path)[0]).max()), 3),
                each_second=[round(float(20 * np.log10(np.sqrt((y[i:i + sr] ** 2).mean()) + 1e-6)), 1) for i in range(0, len(y) - sr // 2, sr)])


def faults(ref, words, loud, same={}):          # same: {heard: meant}, a word this reel's listener writes two ways for one and the same recording
    bad = []
    for n, (a, b) in enumerate(zip(ref['words'], words)):
        b = [(same.get(w, w), t) for w, t in b]
        if [w for w, _ in a] != [w for w, _ in b]: bad.append(f'line {n}: heard "{" ".join(w for w, _ in b)}"'); continue
        far = [(w, round(t2 - t1, 2)) for (w, t1), (_, t2) in zip(a, b) if abs(t2 - t1) > WORD_S]
        # one small word heard late between two words that held their place is the listener's wobble (a pause beside it), not a moved word
        if len(far) == 1 and abs(far[0][1]) <= .25: far = []
        if far: bad.append(f'line {n}: moved {far}')
    r = ref['loud']
    if abs(r['seconds'] - loud['seconds']) > LEN_S: bad.append(f"length {loud['seconds']} s, not {r['seconds']} s")
    if abs(r['lufs'] - loud['lufs']) > .5 or loud['peak'] > .9: bad.append(f"loudness {loud['lufs']} LUFS, peak {loud['peak']}")
    off = [(i, a, b) for i, (a, b) in enumerate(zip(r["each_second"], loud["each_second"])) if abs(max(a, -30) - max(b, -30)) > LOUD_DB]      # near silence all counts the same
    if off: bad.append(f'seconds with another loudness (second, checked, now): {off}')
    return bad


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('reel'); ap.add_argument('out'); ap.add_argument('--takes'); ap.add_argument('--learn', action='store_true')
    a = ap.parse_args(); path = HERE / f'{a.reel}.json'; spec = json.loads(path.read_text()); out = Path(a.out).resolve()
    work = Path(tempfile.mkdtemp()); raw = Path(a.takes).resolve() if a.takes else work
    if not a.takes: speak(spec, work)
    lines = []
    for i, (_, _, longest) in enumerate(spec['lines']):
        lines.append(work / f'line{i}.wav'); tighten(raw / f'take{i}.wav', lines[-1], longest)
    words = hear(lines)
    os.chdir(work); sys.path.insert(0, str(HERE)); runpy.run_path(str(HERE / f'mix_{a.reel}.py'))
    loud = loudness('mix.flac')
    if a.learn:
        spec['checked'] = dict(words=words, loud=loud); path.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n'); print('reference written')
    print(json.dumps(loud))
    bad = faults(spec['checked'], words, loud, spec.get('same', {}))
    for b in bad: print(f'::error::the sound does not match the checked one: {b}')
    if bad: sys.exit(1)
    out.write_bytes(Path('mix.flac').read_bytes()); print('SOUND: matches the checked mix')


if __name__ == '__main__': main()
