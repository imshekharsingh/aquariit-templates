# Output QA waivers (owner chat, 4 Dec 2026), numpy-free so the waiver test can run anywhere (the pipeline runner has no numpy).
# The same line and regex as scripts/draft.mjs and scripts/preflight-all.mjs: 'WAIVED: CHECK CHECK ... (who, why)' in review/<channel>/<name>.md
# turns exactly those named checks from FAIL into WARN, with the reason. Nothing else is waived. output-qa.py main() loads it.
import os, re

WAIVED = {'checks': set(), 'why': ''}
# 10 Dec 2026 (ground rule 4, design/archive/colour-system.md section 6): the colour check cannot be waived. HARMONY is never waived, and a waiver
# of the old name VIBRANCY maps to nothing (VIBRANCY is now a HARMONY alias line that never fails on its own). Same set in draft.mjs, preflight-all.mjs.
NO_WAIVER = {'HARMONY', 'VIBRANCY'}


def load_waivers(ch, name):
    rf = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'review', ch, f'{name}.md')
    m = re.search(r'^WAIVED: ([A-Z0-9 -]+?)\s*\((.+)\)\s*$', open(rf).read(), re.M) if name and os.path.exists(rf) else None
    if m: WAIVED['checks'], WAIVED['why'] = set(m.group(1).split()) - NO_WAIVER, m.group(2); print(f'Output QA waivers ({rf}): {" ".join(sorted(WAIVED["checks"]))} ({m.group(2)})', flush=True)
    load_lean(name)


def waive(check, status, msg):
    """FAIL -> WARN with the reason when the check is named in the waiver line; anything else unchanged."""
    if status == 'FAIL' and check in WAIVED['checks'] and check not in NO_WAIVER: return 'WARN', f'waived ({WAIVED["why"]}): ' + msg
    return lean(check, status, msg)


# LEAN MODE (client, 23 Dec 2026; scripts/lean.mjs is the twin, same date and set): reels posting from LEAN_FROM block only on what a
# viewer would call broken (BROKEN_OQA); every other check still prints, as WARN "taste: reported, not blocking". Revert: LEAN_FROM = '9999-12-31'.
LEAN_FROM = '2026-12-24'
BROKEN_OQA = {'FLICKER', 'LOUD', 'SOUND', 'ENDING', 'PACE', 'STRAY', 'SYNC', 'NUMBERS', 'LICENCE', 'EDGES'}
LEAN = {'on': False}


def load_lean(name):
    import json
    try: caps = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'templates', 'showreels', 'captions.json')))
    except Exception: return
    e = caps.get(name) if name else None
    LEAN['on'] = bool(isinstance(e, dict) and (e.get('postOn') or '') >= LEAN_FROM)
    if LEAN['on']: print(f'Output QA lean mode ({name} posts {e.get("postOn")}): only {" ".join(sorted(BROKEN_OQA))} can FAIL; the rest is reported', flush=True)


def lean(check, status, msg):
    if LEAN['on'] and status == 'FAIL' and check not in BROKEN_OQA: return 'WARN', 'taste: reported, not blocking (lean mode): ' + msg
    return status, msg
