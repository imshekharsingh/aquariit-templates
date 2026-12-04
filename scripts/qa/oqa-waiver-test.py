# Output QA waivers (4 Dec 2026): 'WAIVED: CHECK ... (who, why)' in review/<channel>/<name>.md turns exactly the named checks from FAIL into WARN.
# Run: python3 scripts/qa/oqa-waiver-test.py
import importlib.util, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x']
spec = importlib.util.spec_from_file_location('oqa', os.path.join(HERE, 'output-qa.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
bad = 0
def ok(n, c):
    global bad; bad += not c; print(('PASS ' if c else 'FAIL ') + n)
rf = os.path.join(HERE, '..', '..', 'review', 'web', 'zz-oqa-waiver-test.md')
try:
    open(rf, 'w').write('# test\nHUE WAIVER (critic): not this form.\nWAIVED: VIBRANCY DEMO (owner chat 4 Dec: calm base)\n')
    m.load_waivers('web', 'zz-oqa-waiver-test')
    m.line('VIBRANCY', 'FAIL', 'a'); m.line('DEMO', 'FAIL', 'b'); m.line('HUE', 'FAIL', 'c'); m.line('SYNC', 'FAIL', 'd'); m.line('DEMO', 'PASS', 'e')
    ok('named checks are WARN, not FAIL', not any(f.startswith(('VIBRANCY', 'DEMO')) for f in m.fails))
    ok('the reason is in the line', 'OQA VIBRANCY: WARN waived (owner chat 4 Dec: calm base): a' in m.out[0])
    ok('an unnamed check still fails', [f[:4] for f in m.fails] == ['HUE:', 'SYNC'])
    ok('a PASS stays PASS', m.out[-1].startswith('OQA DEMO: PASS'))
    m.WAIVED['checks'] = set(); m.fails.clear(); m.load_waivers('web', 'no-such-reel'); m.line('DEMO', 'FAIL', 'x')
    ok('no review file = no waiver', m.fails == ['DEMO: x'])
finally:
    os.remove(rf)
print(f'OQA WAIVER TEST: {bad} failed' if bad else 'OQA WAIVER TEST: all passed'); sys.exit(1 if bad else 0)
