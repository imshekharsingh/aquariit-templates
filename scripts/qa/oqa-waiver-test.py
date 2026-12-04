# Output QA waivers (4 Dec 2026): 'WAIVED: CHECK ... (who, why)' in review/<channel>/<name>.md turns exactly the named checks from FAIL into WARN.
# Run: python3 scripts/qa/oqa-waiver-test.py
# Imports only the numpy-free helper (the pipeline runner has no numpy); output-qa.py's line() calls waive() from it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import oqa_waivers as m
out, fails = [], []
def line(check, status, msg):
    status, msg = m.waive(check, status, msg); out.append(f'OQA {check}: {status} {msg}')
    if status == 'FAIL': fails.append(f'{check}: {msg}')
bad = 0
def ok(n, c):
    global bad; bad += not c; print(('PASS ' if c else 'FAIL ') + n)
rf = os.path.join(HERE, '..', '..', 'review', 'web', 'zz-oqa-waiver-test.md')
try:
    open(rf, 'w').write('# test\nHUE WAIVER (critic): not this form.\nWAIVED: VIBRANCY DEMO (owner chat 4 Dec: calm base)\n')
    m.load_waivers('web', 'zz-oqa-waiver-test')
    line('VIBRANCY', 'FAIL', 'a'); line('DEMO', 'FAIL', 'b'); line('HUE', 'FAIL', 'c'); line('SYNC', 'FAIL', 'd'); line('DEMO', 'PASS', 'e')
    ok('named checks are WARN, not FAIL', not any(f.startswith(('VIBRANCY', 'DEMO')) for f in fails))
    ok('the reason is in the line', 'OQA VIBRANCY: WARN waived (owner chat 4 Dec: calm base): a' in out[0])
    ok('an unnamed check still fails', [f[:4] for f in fails] == ['HUE:', 'SYNC'])
    ok('a PASS stays PASS', out[-1].startswith('OQA DEMO: PASS'))
    m.WAIVED['checks'] = set(); fails.clear(); m.load_waivers('web', 'no-such-reel'); line('DEMO', 'FAIL', 'x')
    ok('no review file = no waiver', fails == ['DEMO: x'])
finally:
    os.remove(rf)
print(f'OQA WAIVER TEST: {bad} failed' if bad else 'OQA WAIVER TEST: all passed'); sys.exit(1 if bad else 0)
