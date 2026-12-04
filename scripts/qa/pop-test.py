"""Fixture test for the POP check (scripts/qa/pop.py): synthetic 30 fps frames, no video needed. Part of npm run check."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from pop import pop_events

H, W, N = 240, 135, 60


def reel(ramp, shadow=False, text=False):
    """a lit page; at frame 20 a dark card (47x118 px at 135x240) arrives over `ramp` frames; ramp 1 = a pop."""
    G = np.full((N, H, W), 170, np.float32)
    for k in range(N):
        if text: G[k, 20:30, 10:100] = 60 + 90 * (np.arange(90) % 6 < 3)   # busy page content that never changes
        a = min(1.0, max(0.0, (k - 20 + 1) / ramp))
        if a <= 0: continue
        if shadow: G[k, 108:196, 10:125] -= 24 * a * np.array([[1.0]])   # a wide soft shadow under the card
        G[k, 100:160, 15:120] = (1 - a) * G[k, 100:160, 15:120] + a * 22
    return G


def verdict(G):
    ev = pop_events(G, 30)
    return [e for e in ev if e['pop']], ev


bad, _ = verdict(reel(1))
assert len(bad) == 1 and bad[0]['hard'], f'a 1-frame dark card must be a hard-edged pop, got {bad}'
bad, _ = verdict(reel(2, shadow=True))
assert len(bad) == 1, f'a 2-frame arrival is a pop, got {bad}'
for ramp in (9, 12):
    bad, ev = verdict(reel(ramp, shadow=True))
    assert not bad, f'a {ramp}-frame ease-in must pass, got {ev}'
bad, _ = verdict(reel(12, text=True))
assert not bad, 'busy static page content is not an element'
print('POP fixtures: PASS')
