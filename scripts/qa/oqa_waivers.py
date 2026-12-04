# Output QA waivers (owner chat, 4 Dec 2026), numpy-free so the waiver test can run anywhere (the pipeline runner has no numpy).
# The same line and regex as scripts/draft.mjs and scripts/preflight-all.mjs: 'WAIVED: CHECK CHECK ... (who, why)' in review/<channel>/<name>.md
# turns exactly those named checks from FAIL into WARN, with the reason. Nothing else is waived. output-qa.py main() loads it.
import os, re

WAIVED = {'checks': set(), 'why': ''}


def load_waivers(ch, name):
    rf = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'review', ch, f'{name}.md')
    m = re.search(r'^WAIVED: ([A-Z0-9 ]+?)\s*\((.+)\)\s*$', open(rf).read(), re.M) if name and os.path.exists(rf) else None
    if m: WAIVED['checks'], WAIVED['why'] = set(m.group(1).split()), m.group(2); print(f'Output QA waivers ({rf}): {" ".join(sorted(WAIVED["checks"]))} ({m.group(2)})', flush=True)


def waive(check, status, msg):
    """FAIL -> WARN with the reason when the check is named in the waiver line; anything else unchanged."""
    if status == 'FAIL' and check in WAIVED['checks']: return 'WARN', f'waived ({WAIVED["why"]}): ' + msg
    return status, msg
