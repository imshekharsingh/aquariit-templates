# Test for the N14 STEMS measure (18 Dec 2026, scripts/showreel/ceiling.py): a quiet tick placed on a loud syllable is NOT a loud hit (the old full-mix measure
# said it was), and a really loud hit is still caught and lowered under the cap.
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import ceiling

SR = 48000; n = SR * 6; t = np.arange(n) / SR
bed = .02 * np.sin(2 * np.pi * 110 * t)
voice = np.zeros(n)
for s in (1.0, 3.0, 5.0):   # loud syllable bursts at 1, 3, 5 s
    i = int(s * SR); voice[i:i + int(.2 * SR)] = .5 * np.sin(2 * np.pi * 220 * t[:int(.2 * SR)]) * np.hanning(int(.2 * SR))
def tick(g):
    k = int(.03 * SR); return g * np.random.default_rng(1).standard_normal(k) * np.exp(-np.arange(k) / (.004 * SR))
stems = [{'c': {'k': 'tick', 't': 1.0}, 's': tick(.01), 't': 1.0}, {'c': {'k': 'tick', 't': 2.0}, 's': tick(.9), 't': 2.0}]
def assemble(scale):
    m = bed + voice
    for st, sc in zip(stems, scale):
        i = int(st['t'] * SR); m = m.copy(); m[i:i + len(st['s'])] += st['s'] * sc
    return np.vstack([m, m])
old = ceiling.levels(assemble([1, 1]), [1.0, 2.0]); new = ceiling.stem_levels(assemble, [1, 1], [1.0, 2.0])
bad = 0
def ok(name, c):
    global bad; bad += 0 if c else 1; print(('PASS ' if c else 'FAIL ') + name)
ok(f'the quiet tick on a loud syllable reads loud on the full mix ({old[0]:+.1f} dB) and quiet as a stem ({new[0]:+.1f} dB)', old[0] > 6 and new[0] < 0)
ok(f'the loud tick reads loud either way ({old[1]:+.1f} / {new[1]:+.1f} dB)', old[1] > 6 and new[1] > 6)
sc, line = ceiling.fit(assemble, stems, SR, stems_mode=True)
ok('stems mode: only the loud tick is lowered: ' + line.split('\n')[0][:90], sc[0] == 1.0 and sc[1] < 1.0)
ok('stems mode prints the N14 STEMS line', 'N14 STEMS:' in line)
sc0, _ = ceiling.fit(assemble, stems, SR)
ok('the old mode lowers the quiet tick too (what it did on glass-door)', sc0[0] < 1.0)
print('N14 STEMS TEST: ' + ('all passed' if not bad else f'{bad} FAILED')); sys.exit(1 if bad else 0)
