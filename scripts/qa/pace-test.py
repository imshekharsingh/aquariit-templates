# Test for the PACE line in scripts/qa/output-qa.py (7 Dec 2026: density cap, rushed short lines, pauses 0.25-1.2 s, one payoff pause up to 1.6 s).
import importlib.util, sys, os
spec = importlib.util.spec_from_file_location('oqa', os.path.join(os.path.dirname(__file__), 'output-qa.py'))
oqa = importlib.util.module_from_spec(spec); sys.argv = ['output-qa.py']; spec.loader.exec_module(oqa)
out = []
oqa.line = lambda name, st, msg: out.append((name, st, msg))
def heard_for(sents, rate, gaps):
    h, t = [], 0.5
    for k, s in enumerate(sents):
        for w in oqa.vwords(s):
            h.append((w, t, t + 1 / rate, .99, w)); t += 1 / rate
        if k < len(gaps): t += gaps[k]
    return h
def pace(sents, rate, gaps, speeds=(1.0,)):
    out.clear(); oqa.voice_checks(' '.join(sents), list(speeds), heard_for(sents, rate, gaps)); return [o for o in out if o[0] == 'PACE']
bad = 0
def t(ok, m):
    global bad; print(('PASS' if ok else 'FAIL') + ' pace: ' + m); bad += 0 if ok else 1
calm = ['Why won\'t this number call?', 'It is plain text, so it only gets selected.', 'Make it a tel link, and one tap opens the call.']
r = pace(calm, 3.0, [.5, .8]); t(r and r[-1][1] == 'PASS', f'natural pace with 0.5 / 0.8 s pauses passes ({r[-1][1] if r else None})')
r = pace(calm, 4.4, [.3, .3]); t(r and r[-1][1] == 'FAIL', 'a squeezed script (dense overall) fails')
r = pace(calm, 3.0, [.5, 2.2]); t(r and r[-1][1] == 'FAIL' and 'pause' in r[-1][2], 'a 2.2 s pause fails')
r = pace(calm, 3.0, [1.4, 1.5]); t(r and r[-1][1] == 'FAIL', 'two long pauses fail (one payoff pause only)')
r = pace(calm, 3.0, [.5, 1.5]); t(r and r[-1][1] == 'PASS', 'one payoff pause of 1.5 s passes')
r = pace(['Maybe it is just the tip.'] + calm[1:], 3.0, [.5, .5]); t(r and r[-1][1] == 'PASS', 'a short line at a natural rate passes')
r = pace(calm, 2.6, [.5, .8], speeds=(.9,)); t(r and r[-1][1] == 'PASS' and r[0][1] != 'FAIL', 'a calm slowed voice (0.9) passes (16 Dec rules: slow the voice, do not cut words)')
r = pace(calm, 3.0, [.5, .8], speeds=(.8,)); t(r and r[0][1] == 'FAIL', 'a voice slowed below 0.85 fails')
sys.exit(1 if bad else 0)
