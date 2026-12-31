#!/usr/bin/env python3
"""Listening check (31 Dec 2026): what free, open tools hear in a finished film, in plain words.
   listen.py <film.mp4|sound> [more films] [--script "the words"|file.txt] [--out DIR]
It writes down what the voice says (two listeners, a strong and a weak one) and compares it with the script, names the other sounds and when they
come, looks for faults (clicks, a sound that stops dead, clipping, dropouts, long silences, a cut ending, a voice hard to make out), and measures how
much the voice moves. It does NOT judge taste: see CANNOT at the end of every report. Setup: README.md beside this file."""
import argparse, difflib, glob, json, os, re, subprocess, sys, warnings
import numpy as np
warnings.filterwarnings('ignore'); os.environ.setdefault('TRANSFORMERS_VERBOSITY', 'error')
MODELS = os.environ.get('LISTEN_MODELS', '/tmp/au/m')
REPO = os.environ.get('STUDIO_REPO', '/home/user/aquariit-templates')
SR = 48000
CANNOT = 'It cannot tell whether the voice sounds human or pleasant, whether a sound fits the picture, or whether a correct word has an odd stress. A person decides those.'

def run(c, text=True): return subprocess.run(c, capture_output=True, text=text)
def load(p, sr, ch):
    x = np.frombuffer(run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'], False).stdout, np.float32)
    return x.reshape(-1, ch).T if ch > 1 else x
def db(x): return 20 * np.log10(np.maximum(x, 1e-9))
def rms(x, n):
    k = len(x) // n; return np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1) + 1e-18)

# ---------- the script the film was made from
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n):
    o = lambda k: SAME.get(ONES[k], ONES[k])                      # twenty-four and 24 must come out the same
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + (o(n % 10) if n % 10 else '')
    if n < 1000: return o(n // 100) + 'hundred' + (say(n % 100) if n % 100 else '')
    return str(n)
SAME = {'ok': 'okay', 'till': 'until', 'tv': 'tv', 'colour': 'color', 'colours': 'colors', 'grey': 'gray', 'whos': 'whose',
        'where': 'wear', 'their': 'there', 'theyre': 'there', 'youre': 'your', 'its': 'its', 'to': 'to', 'too': 'to', 'two': 'to', 'no': 'no', 'know': 'no', 'buy': 'by', 'write': 'right', 'here': 'hear', 'for': 'for', 'four': 'for', 'one': 'one', 'won': 'one', 'plane': 'plain', 'pane': 'pain'}   # words that sound the same
def words(t):
    t = t.lower().replace('’', "'").replace('%', ' percent ').replace('$', ' ')
    t = re.sub(r'(?<=\d),(?=\d)', '', t); t = re.sub(r"[-–—/]", ' ', t)
    out = []
    for w in re.findall(r"[a-z0-9']+", t):
        w = w.replace("'", ''); w = say(int(w)) if w.isdigit() and len(w) < 4 else w
        if w: out.append(SAME.get(w, w))
    return out
def script_of(path):
    m = re.search(r'showreel-([a-z0-9-]+?)(?:\.mp4|_|\.|$)', os.path.basename(path)); n = m.group(1) if m else None
    if not n: return None
    f = f'{REPO}/scripts/explainer/{n}.json'
    if os.path.exists(f):
        v = json.load(open(f)).get('voice') or {}
        if v.get('text'): return v['text']
    q = f'{REPO}/design/render-queue/{n}.json'
    if os.path.exists(q):
        Q = json.load(open(q)); s = (Q.get('inputs') or {}).get('scene'); f = f'{REPO}/scripts/blender/voiced/{s}.json'
        if os.path.exists(f): return ' '.join(l[0] for l in json.load(open(f)).get('lines', []))
        f = f'{REPO}/scripts/blender/{(Q.get("finish") or {}).get("captions")}'
        if n.startswith('c3-') and os.path.exists(f):     # Turns Out: the words on screen are the words spoken
            c = json.load(open(f)); return ' '.join(list((c.get('hook') or [[]])[0]) + [x[2] for x in c.get('captions', [])]).replace('{', '').replace('}', '')
    m = re.match(r'aquarii-\w+-(.+)', n)
    for f in glob.glob(f'/mnt/project-files/aquarii-technologies/posts/*-{m.group(1)}/film.json') if m else []:
        return ' '.join(l['say'] for l in json.load(open(f))['lines'])
    return None

def compare(script, heard):
    a, b = words(script), [w for h in heard for w in [h['n']]]
    out = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal' or ''.join(a[i:j]) == ''.join(b[k:l]): continue
        t = heard[min(k, len(heard) - 1)]['s'] if heard else 0
        out.append((t, ' '.join(a[i:j]), ' '.join(b[k:l])))
    return out

_m = {}
def model(name):
    if name in _m: return _m[name]
    if name in ('medium', 'small'):
        from faster_whisper import WhisperModel
        _m[name] = WhisperModel(f'{MODELS}/faster-whisper-{name}.en', device='cpu', compute_type='int8', cpu_threads=4)
    elif name == 'ast':
        import torch; from transformers import ASTForAudioClassification as C, ASTFeatureExtractor as F
        d = f'{MODELS}/ast-finetuned-audioset-10-10-0.4593'; _m[name] = (torch, C.from_pretrained(d).eval(), F.from_pretrained(d))
    return _m[name]

def hear(x16, name):
    seg, _ = model(name).transcribe(x16, language='en', word_timestamps=True, beam_size=5, condition_on_previous_text=False, vad_filter=False, temperature=0)
    out = []
    for s in seg:
        if s.no_speech_prob > .8 and s.avg_logprob < -1 or re.search(r'thank(s| you)( so much)? for watching|subscribe|see you next time', s.text, re.I): continue   # what this listener makes up over noise
        for w in s.words:
            for n in words(w.word): out.append(dict(w=w.word.strip(), n=n, s=float(w.start), e=float(w.end), p=float(w.probability)))
    return out

HUMAN = re.compile(r'speech|narration|conversation|speaking|monologue|inside, small|silence|outside|inside,', re.I)
ODD = re.compile(r'music|song|sing|dog|bark|cat|meow|animal|baby|cry|laugh|cough|sneeze|scream|siren|alarm|gun|explosion|static|hum$|noise|buzz|vomit|fart|snor|burp', re.I)
def sounds(x16, dur):
    torch, m, f = model('ast'); L = m.config.id2label; W, H = 2.0, 1.0; S = []
    for t in np.arange(0, max(dur - 1, .1), H):
        c = x16[int(t * 16000):int((t + W) * 16000)]
        if len(c) < 8000 or np.abs(c).max() < 10 ** (-50 / 20): continue
        S.append((t, np.resize(c, 160000)))
    ev = []
    for i in range(0, len(S), 6):
        b = S[i:i + 6]
        with torch.no_grad(): p = torch.sigmoid(m(**f([c for _, c in b], sampling_rate=16000, return_tensors='pt')).logits).numpy()
        for (t, _), q in zip(b, p):
            top = [(L[j], float(q[j])) for j in np.argsort(-q)[:12] if not HUMAN.search(L[j]) and q[j] > .06][:3]
            for n, v in top: ev.append((float(t), n, v))
    out = {}
    for t, n, v in ev:
        r = out.setdefault(n, [])
        if r and t - r[-1][1] <= 1.01: r[-1][1] = t; r[-1][2] = max(r[-1][2], v)
        else: r.append([t, t, v])
    return sorted([(a, min(b + 2, dur), n, v) for n, r in out.items() for a, b, v in r], key=lambda z: (z[0], -z[3]))

def faults(st, dur):
    """clicks, sounds that stop dead, dropouts, clipping, one-sided or cancelling channels"""
    mono = st.mean(0); F = []
    e = db(rms(mono, 96)); t = np.arange(len(e)) * .002                       # 2 ms steps
    # stops dead: loud for 30 ms, then 30 dB lower within 6 ms and it stays low for 20 ms
    i = 20
    while i < len(e) - 14:
        a, b = np.median(e[i - 15:i]), np.max(e[i + 3:i + 13])
        if a > -38 and a - b > 28: F.append((float(t[i]), 'stop', a - b)); i += 40
        i += 1
    # hole: digital-like silence shorter than .6 s between two loud parts
    q = e < -75; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if 5 <= j - i <= 300 and i > 25 and j < len(q) - 25 and np.median(e[i - 20:i - 2]) > -45 and np.median(e[j + 2:j + 20]) > -45: F.append((float(t[i]), 'hole', (j - i) * .002))
            i = j
        else: i += 1
    # click: a jump far above everything within 15 ms around it, gone within 1 ms
    d = np.abs(np.diff(mono, 3)); n = 48; k = len(d) // n; pk = d[:k * n].reshape(k, n).max(1)
    for i in range(15, k - 15):
        nb = np.r_[pk[i - 15:i - 1], pk[i + 2:i + 16]]
        if pk[i] > .08 and pk[i] > 9 * np.percentile(nb, 90): F.append((i * n / SR, 'click', float(pk[i] / np.percentile(nb, 90))))
    # clipping: flat tops. share of samples near the local peak (speech about 5-15 %, crackle 40 % and up) in 20 ms pieces that are loud
    n = 960; k = len(mono) // n; s = np.abs(mono[:k * n].reshape(k, n)); p = s.max(1); flat = (s > .75 * p[:, None]).mean(1)
    bad = [i for i in range(k) if p[i] > .2 and flat[i] > .38]
    g = []
    for i in bad:
        if g and i - g[-1][1] <= 8: g[-1][1] = i; g[-1][2] += 1
        else: g.append([i, i, 1])
    F += [(a * .02, 'clip', c * .02) for a, b, c in g if c >= 4]
    F.sort(); return F

def pitch(x16, heard):
    """how far the voice's pitch moves, in semitones, on spoken words only"""
    import librosa
    if len(heard) < 6: return None
    f, v, p = librosa.pyin(x16.astype(float), fmin=70, fmax=420, sr=16000, frame_length=1024, hop_length=256)
    t = np.arange(len(f)) * 256 / 16000; keep = np.zeros(len(f), bool)
    for h in heard: keep |= (t >= h['s']) & (t <= h['e'])
    g = keep & v & np.isfinite(f)
    if g.sum() < 40: return None
    s = 12 * np.log2(f[g] / np.median(f[g])); s = s[np.abs(s) < 10]
    return dict(move=float(s.std()), span=float(np.percentile(s, 95) - np.percentile(s, 5)), hz=float(np.median(f[g])))

def check(path, script=None):
    st = load(path, SR, 2); x = load(path, 16000, 1); dur = st.shape[1] / SR
    R = []; A = []                                   # report lines; asks (moments to listen to)
    say_ = lambda t, s: A.append((t, s))
    small = '_audio.aac' in path
    ff = run(['ffmpeg', '-nostats', '-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr.split('Summary:')[-1]
    g = lambda r: (lambda m: float(m.group(1)) if m else None)(re.search(r, ff)); lufs, tp = g(r'I:\s+(-?[\d.]+) LUFS'), g(r'Peak:\s+(-?[\d.]+) dBFS')
    if not small and tp is not None and tp > -.5: say_(0, f'loudest point is {tp} dB: too close to the limit, it can crackle after upload')
    if lufs is not None and lufs < -24: say_(0, f'the whole film is quiet ({lufs} LUFS)')
    script = script or script_of(path)
    h = hear(x, 'medium'); made_up = lambda: np.mean([w['p'] < .3 or w['e'] - w['s'] < .02 for w in h]) > .35   # guesses squeezed into no time: there is no voice
    talk = len({w['n'] for w in h}) >= 5 and np.mean([w['p'] for w in h]) > .45 and not made_up()
    if talk:
        h2 = hear(x, 'small'); R.append('HEARD: ' + ' '.join(w['w'] for w in h))
        if script:
            D = compare(script, h); D2 = compare(script, h2); both = []
            for t, a, b in D:
                same = any(abs(t - t2) < 1.2 and a and set(a.split()) & set(a2.split()) for t2, a2, _ in D2) or (not a and any(abs(t - t2) < 1.2 and not a2 for t2, a2, _ in D2))
                txt = f'the script says "{a}", heard "{b}"' if a and b else f'"{a}" from the script was not heard' if a else f'an extra "{b}" was heard'
                say_(t, txt + ('' if same else ' (only one of the two listeners)'))
            R.append(f'WORDS: {len(words(script))} in the script, ' + ('every one heard.' if not D else f'{len(D)} place(s) differ, see below.'))
        else: R.append('WORDS: no script found for this film, so read the line above against it.')
        # hard to make out: the weak listener loses it although the strong one has it, or the strong one was unsure
        b2 = ' '.join(w['n'] for w in h2).split(); sm = difflib.SequenceMatcher(None, [w['n'] for w in h], b2, autojunk=False); lost = set()
        for op, i, j, k, l in sm.get_opcodes():
            if op != 'equal' and ''.join(w['n'] for w in h[i:j]) != ''.join(b2[k:l]): lost |= set(range(i, j))
        e = rms(x, 160); D0 = {round(t, 1) for t, _ in A}
        for i, w in enumerate(h):
            if (i in lost and w['p'] < .8) or w['p'] < .3:
                if round(w['s'], 1) not in D0: say_(w['s'], f'"{w["w"]}" is hard to make out')
        lv = lambda a, b: float(np.sqrt((e[int(a * 100):max(int(b * 100), int(a * 100) + 1)] ** 2).mean() + 1e-18))
        voice = float(np.median([db(lv(w['s'], w['e'])) for w in h])); gaps = [(a['e'] + .06, b['s'] - .06) for a, b in zip(h, h[1:]) if b['s'] - a['e'] > .25]
        lo = [(a, db(lv(a, b))) for a, b in gaps]
        if lo:
            under = voice - float(np.median([v for _, v in lo])); R.append(f'VOICE OVER THE REST: {under:.0f} dB louder than what is under it in the pauses' + ('.' if under > 9 else ': that is little.'))
            if under <= 9: say_(lo[0][0], 'the sounds under the voice are nearly as loud as the voice')
            for a, v in lo:
                if v > voice + 1: say_(a, 'a sound in a pause is louder than the voice')
        big = [(a['e'], b['s'] - a['e']) for a, b in zip(h, h[1:]) if b['s'] - a['e'] > 1.6]
        p = pitch(x, h); n = len(h); span = h[-1]['e'] - h[0]['s']
        if p: R.append(f'VOICE MOVEMENT: {p["move"]:.1f} semitones ' + ('(flat; our flattest voice is about 2.5, lively ones 4 and up)' if p['move'] < 3 else '(some life)' if p['move'] < 4 else '(lively)') + f', {n / span:.1f} words a second.')
        for a, L in big: R.append(f'PAUSE: {L:.1f} s without a word at {a:.1f} s.')
        end = dur - h[-1]['e']; last = db(rms(x[int((h[-1]['e'] - .1) * 16000):], 160)) if end < .3 else None
        if end < .12: say_(h[-1]['s'], f'the last word "{h[-1]["w"]}" runs right up to the end of the film: cut off?')
    else:
        R.append('VOICE: nobody speaks.'); 
        if len({w['n'] for w in h}) >= 2 and np.mean([w['p'] for w in h]) > .6: say_(h[0]['s'], 'something that sounds like words: "' + ' '.join(w['w'] for w in h)[:80] + '"')
    e = db(rms(st.mean(0), 480)); i = 0
    while i < len(e):                                # silence: 1.5 s or more with nothing at all
        if e[i] < -60:
            j = i
            while j < len(e) and e[j] < -60: j += 1
            if (j - i) * .01 >= 1.5: say_(i * .01, f'{(j - i) * .01:.1f} s of complete silence')
            i = j
        else: i += 1
    if e[-5:].max() > -30: say_(dur - .1, 'the sound is still loud on the last frame: it ends abruptly')
    l, r = rms(st[0], 4800), rms(st[1], 4800)
    if len(l) and np.abs(np.median(db(l) - db(r))) > 6: say_(0, 'one ear is much louder than the other')
    if db(np.sqrt((st.mean(0) ** 2).mean())) < db(np.sqrt((st ** 2).mean())) - 6: say_(0, 'the two channels cancel each other: on a phone the sound nearly disappears')
    T = {'stop': 'a sound stops dead', 'hole': 'a short hole in the sound', 'click': 'a sharp tick (fine if something clicks on screen)', 'clip': 'crackling: the sound is cut off at the top'}
    fl = faults(st, dur); tk = [t for t, k, v in fl if k == 'click']
    if len(tk) > 3 and not small: say_(tk[0], f'{len(tk)} sharp ticks (fine if something clicks or taps on screen then): ' + ', '.join(f'{t:.1f}' for t in tk[:14]) + ' s')
    for t, k, v in fl:
        if not (k == 'click' and (small or len(tk) > 3)): say_(t, T[k] + (f', {v * 1000:.0f} ms' if k == 'hole' else ''))
    S = sounds(x, dur); f2 = lambda Q: '; '.join(f'{a:.0f}-{b:.0f} s {n.lower()} {v:.0%}' for a, b, n, v in Q)
    R.append('SOUNDS IT IS FAIRLY SURE OF (does the picture show this?): ' + (f2([z for z in S if z[3] >= .3]) or 'none') + '.')
    R.append('FAINT GUESSES (often wrong): ' + (f2([z for z in S if .1 <= z[3] < .3]) or 'none') + '.')
    A.sort(); M = []
    for t, s in A:                                   # the same finding again within .4 s is one finding
        if any(s == s2 and abs(t - t2) < .4 for t2, s2 in M): continue
        M.append((t, s))
    name = re.sub(r'^(v_)?showreel-|\.mp4_(audio|sound)\.aac$|\.mp4$|\.wav$', '', os.path.basename(path))
    L = [f'== {name}  ({dur:.1f} s, {lufs} LUFS' + (', small copy: peaks and high ticks not judged' if small else f', loudest {tp} dB') + ')']
    L.append('LISTEN TO THESE: ' + ('nothing found.' if not M else '')); L += [f'   {t:5.1f} s  {s}' for t, s in M[:14]]
    if len(M) > 14: L.append(f'   and {len(M) - 14} more')
    return '\n'.join(L + R + ['']), dict(film=name, seconds=dur, lufs=lufs, peak=tp, asks=M, heard=h, sounds=S)

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('films', nargs='+'); a.add_argument('--script'); a.add_argument('--out'); o = a.parse_args()
    s = open(o.script).read() if o.script and os.path.exists(o.script) else o.script
    for f in o.films:
        rep, js = check(f, s); print(rep, flush=True)
        if o.out: os.makedirs(o.out, exist_ok=True); open(f'{o.out}/{js["film"]}.txt', 'w').write(rep + 'CANNOT: ' + CANNOT + '\n'); json.dump(js, open(f'{o.out}/{js["film"]}.json', 'w'), default=float)
    print('CANNOT: ' + CANNOT)
