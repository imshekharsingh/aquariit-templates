#!/usr/bin/env python3
"""LAB lines on a finished reel (owner, 2 Dec 2026: "run the lab tool on every finished video"). REPORT ONLY: always exits 0, never writes a fail.

  python3 scripts/qa/lab-lines.py <video> [--channel web|tech|c3] [--prev <previous reel mp4>] [--review <review .md>] [--summary <file>] [--full <file>]

Runs scripts/qa/ref-lab.py's study() on the final MP4 (the same measures as the Owner answers lab) and prints one LAB line per rule of
design/direction.md "10. Lab line", next to the reference medians (design/references.md "Lab v3 results", R-ref 30 Nov):
  (a) keyword jump  (b) longest still gap  (c) ticks on small changes  (d) sound: timing, hits over the bed, effects against voice, bed under voice
  (e) ground hue distance from the channel's previous reel (needs --prev; the workflow fetches it from R2, which keeps MP4s 15 days)
A measure that is missing prints "LAB <name>: not measured (<why>)". The full lab output goes to --full (default lab-full.txt) for the critic.
--summary appends the lines to a file (the job summary); --review appends them under a "## LAB lines" heading to the reel's review file (once per run).
"""
import contextlib, importlib.util, io, math, os, re, sys, tempfile, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
# reference medians: keyword ratio and largest word = Lab v3 table refs 15,16,18,19,20,22 (median 4.8x, largest 165 px); gap = ref longest gaps 1.9-2.6 s;
# sync = ref 23 -41 ms, others -32 to -73 ms (sound early); bed = refs 10-14 dB under the voice. Rule limits come from direction.md line 10.
REF = {'ratio': 4.8, 'largest_px': 165, 'gap_s': 2.3, 'sync_ms': -41, 'bed_vs_voice': -12}


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def hue_of_ground(cw):
    """Hue (deg) and saturation (0-1) of the biggest palette colour (the ground), from the lab's weighted 5-colour palette."""
    share, (r, g, b), _ = cw['pal'][0]
    x = [v / 255.0 for v in (r, g, b)]; mx, mn = max(x), min(x); d = mx - mn
    if d < 1e-6:
        return 0.0, 0.0
    if mx == x[0]:
        h = ((x[1] - x[2]) / d) % 6
    elif mx == x[1]:
        h = (x[2] - x[0]) / d + 2
    else:
        h = (x[0] - x[1]) / d + 4
    return h * 60 % 360, d / mx if mx else 0.0


def lines_for(m, prev_cw, cw, label):
    L = []
    nm = lambda name, why: f'LAB {name}: not measured ({why})'
    # (a) keyword jump
    if m.get('size_max') is not None and m.get('size_ratio') is not None:
        ok = 'inside' if m['size_ratio'] >= 4 and m['size_max'] >= 180 else 'under'
        L.append(f'LAB keyword jump: largest word {m["size_max"]:.0f} px at 1080 wide, {m["size_ratio"]:.1f}x the median word ({m["size_med"]:.0f} px) - {ok} the rule (180+ px, 4-10x); '
                 f'references median {REF["largest_px"]} px and {REF["ratio"]}x (OCR word boxes at the key moments, read the strips to confirm)')
    else:
        L.append(nm('keyword jump', 'no words read at the key moments or no tesseract'))
    # (b) still gap
    if m.get('gap_s') is not None:
        ok = 'inside' if m['gap_s'] <= 1.5 else 'OVER'
        L.append(f'LAB still gap: longest stretch with no new action in the picture {m["gap_s"]:.1f} s - {ok} the rule (1.5 s); references about {REF["gap_s"]} s; still share {m.get("still", 0):.2f}')
    else:
        L.append(nm('still gap', 'no action count'))
    # (c) ticks
    if m.get('high_s') is not None and m.get('actions_s'):
        s80 = f'{m["sync80"]:.0f} % of actions have a hit within 80 ms' if m.get('sync80') is not None else 'action-to-hit sync not measured'
        L.append(f'LAB ticks: {m["high_s"]:.2f} high-band ticks a second against {m["actions_s"]:.2f} picture actions a second; {s80} (the lab does not tell a tick on a small change from any other hit: '
                 f'read it as "a high tick for most actions"; the critic confirms on the HITLIST in lab-full.txt)')
    else:
        L.append(nm('ticks', 'no audio track or no actions'))
    # (d) sound
    if m.get('sync_ms') is not None:
        d = m['sync_ms']; ok = 'on target' if -45 <= d <= 5 else ('sound LATE' if d > 5 else 'sound early by more than 45 ms')
        L.append(f'LAB sound timing: median hit offset {d:+.0f} ms against its frame ({ok}; rule: on the frame or up to about 20 ms before; references median {REF["sync_ms"]:+d} ms)')
    else:
        L.append(nm('sound timing', 'no audio hits or no actions to compare'))
    if m.get('loud_db') is not None:
        ok = 'inside' if m['loud_db'] <= 6.5 else 'OVER'
        L.append(f'LAB hits over bed: median hit {m["loud_db"]:+.1f} dB over the median level - {ok} the rule (at most about 6 dB)' + (f' (the mixer\'s stems; the full mix at the cues reads {m["loud_mix_db"]:+.1f} dB, mostly the voice)' if m.get('loud_mix_db') is not None else ''))
    else:
        L.append(nm('hits over bed', 'no audio hits'))
    if m.get('fx_voice') is not None:
        L.append(f'LAB effects against voice: {m["fx_voice"]:+.1f} dB (estimate; the Output QA SOUND DETAIL line is the gate; rule: effects level with the voice or quieter)')
    else:
        L.append(nm('effects against voice', 'speech covers the track so the lab cannot separate effects; read SOUND DETAIL in the Output QA log'))
    if m.get('bed_vs_voice') is not None:
        d = m['bed_vs_voice']; ok = 'inside' if -14 <= d <= -8 else ('too LOUD' if d > -8 else 'more than 14 dB under')
        L.append(f'LAB bed under voice: {d:+.0f} dB (estimate) - {ok} the rule (8-14 dB under); references about {REF["bed_vs_voice"]} dB')
    else:
        L.append(nm('bed under voice', 'no music bed found or no voice found'))
    # (e) hue
    if cw is None:
        L.append(nm('ground hue', 'no colour read'))
    elif prev_cw is None:
        h, s = hue_of_ground(cw)
        L.append(nm('ground hue', f'no previous reel of the channel to compare (this ground is hue {h:.0f} deg, saturation {s * 100:.0f} %)'))
    else:
        h, s = hue_of_ground(cw); ph, ps = hue_of_ground(prev_cw)
        dist = abs(h - ph) % 360; dist = min(dist, 360 - dist)
        note = ' (one ground is nearly neutral, so hue says little: judge by the palettes)' if min(s, ps) < 0.08 else ''
        ok = 'inside' if dist >= 40 else 'UNDER'
        L.append(f'LAB ground hue: {h:.0f} deg against {ph:.0f} deg of the previous reel = {dist:.0f} deg apart - {ok} the rule (40+ deg){note}; palette sameness is in lab-full.txt')
    return L


def owner_checks(m, channel, mode):
    """OWNERCHECK lines (owner, 2 Dec 2026; design/owner-inputs-web.md N5, N7, N14). N7 and N14 FAIL straight away on web (they split tabwiggle from viewport:
    median move 0.37 against 0.63 s, sound offset -9 against +45 ms); N5 follows the new-check mode (WARN for the first 3 web reels, then FAIL; scripts/story-gate.mjs).
    Other channels only WARN. A missing measure prints "not measured" and never fails."""
    web = channel == 'web'; hard = 'FAIL' if web else 'WARN'; soft = mode if web else 'WARN'
    L = []
    if m.get('move_s') is not None:
        # 9 Dec 2026 (client): detail moves at 0.3-0.4 s were too quick to notice; detail reveals now run 0.6-0.9 s with a hold, so N7 reports only (WARN) until it is re-tuned on the new reels
        L.append(f'OWNERCHECK N7 {"PASS" if 0.3 <= m["move_s"] <= 0.9 else "WARN"}: median move {m["move_s"]:.2f} s (9 Dec: detail reveals 0.6-0.9 s with a hold, pushes and cuts may be fast; report only)')
    else:
        L.append('OWNERCHECK N7 not measured: no moves found')
    if m.get('sync_ms') is not None:
        bad = []
        if not -60 <= m['sync_ms'] <= 45: bad.append(f'hit offset {m["sync_ms"]:+.0f} ms (rule -60 to +45; owner 4 Dec: +20 was stricter than viewers notice)')
        if m.get('loud_db') is not None and m['loud_db'] > 6.5: bad.append(f'hits {m["loud_db"]:+.1f} dB over the bed (rule at most 6.5)')
        if (m.get('accents') or 0) > 2: bad.append(f'{m["accents"]} cues marked accent (at most 2 may reach +8 dB; 12 Dec 2026)')
        L.append(f'OWNERCHECK N14 {hard if bad else "PASS"}: ' + ('; '.join(bad) if bad else f'median hit offset {m["sync_ms"]:+.0f} ms, level inside the rule') + ' (owner 2 Dec, lab line 10 d; effect cues only when the reel has its cue file, owner chat 4 Dec)')
    else:
        L.append('OWNERCHECK N14 not measured: no audio hits or no actions')
    if m.get('sync80') is not None and m.get('high_s') is not None:
        bad = []
        if m['sync80'] < 20: bad.append(f'only {m["sync80"]:.0f} % of picture actions have a hit within 80 ms (rule 20 % or more)')
        if m['high_s'] < 0.15: bad.append(f'{m["high_s"]:.2f} high ticks a second (rule 0.15 or more)')
        L.append(f'OWNERCHECK N5 {soft if bad else "PASS"}: ' + ('; '.join(bad) if bad else f'{m["sync80"]:.0f} % of actions have a hit, {m["high_s"]:.2f} high ticks a second') + ' (owner 2 Dec, lab line 10 c; thresholds from 2 reels, tune after 3)')
    else:
        L.append('OWNERCHECK N5 not measured: no audio hits or no actions')
    return L


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith('--'):
        print(__doc__); return 0
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else d
    video, prev = a[0], opt('--prev'); label = opt('--channel', 'ours')
    full, summary, review = opt('--full', 'lab-full.txt'), opt('--summary'), opt('--review')
    try:
        lab = load('reflab', 'ref-lab.py')
        buf = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            m = lab.study(label, video, False, tmp)
            bl = None
            try:
                sd = lab.ac.sound_hits(video)
                if sd is not None:
                    bl = lab.balance(sd)
            except Exception:
                pass
        if bl:
            m['bed_vs_voice'] = bl.get('bed_vs_voice')
        open(full, 'w').write(buf.getvalue())
        prev_cw = None
        if prev and os.path.exists(prev):
            try:
                prev_cw = lab.video_colour(prev)
            except Exception as e:
                print(f'LAB ground hue: previous reel unreadable ({type(e).__name__})')
        try:   # accent hits (12 Dec 2026): the cue file next to the video says which cues are marked "accent"; more than 2 break N14
            import json, re
            cf = re.sub(r'(\.silent)?\.mp4$', '', video) + '.cues.json'
            m['accents'] = sum(1 for c in json.load(open(cf)).get('cues', []) if c.get('accent')) if os.path.exists(cf) else None
        except Exception:
            m['accents'] = None
        # N14 level from the mixer's stems (18 Dec 2026, scripts/showreel/ceiling.py STEMS): the mix alone cannot tell a hit from the voice under it (glass-door: +8.7 dB
        # with every effect removed). When the sound log next to the video has the "N14 STEMS:" line, that is the level; the mix-based number stays in the full log.
        try:
            sl = opt('--sound-log') or os.path.join(os.path.dirname(os.path.abspath(video)), 'sound.log')
            ms = re.search(r'^N14 STEMS: median effect hit ([+-]?[\d.]+) dB', open(sl).read(), re.M) if os.path.exists(sl) else None
            if ms and m.get('loud_db') is not None: m['loud_mix_db'] = m['loud_db']; m['loud_db'] = float(ms.group(1))
        except (OSError, ValueError):
            pass
        out = lines_for(m, prev_cw, m.get('_colour'), label) + owner_checks(m, label, opt('--mode', 'WARN'))
    except Exception as e:
        out = [f'LAB all: not measured (lab failed: {type(e).__name__}: {e})'] + [f'LAB {n}: not measured (lab failed)' for n in ('keyword jump', 'still gap', 'ticks', 'sound timing', 'hits over bed', 'effects against voice', 'bed under voice', 'ground hue')]
    print('\n'.join(out))
    try:
        if summary:
            open(summary, 'a').write('\n### LAB lines (report only)\n```\n' + '\n'.join(out) + '\n```\n')
        if review and os.path.exists(review):
            txt = open(review).read()
            stamp = datetime.date.today().isoformat()
            block = f'\n## LAB lines ({stamp}, report only: never NOT READY by themselves)\n' + '\n'.join('- ' + l for l in out) + '\n'
            if '## LAB lines' in txt:   # replace the last block (a re-render writes new numbers)
                i = txt.rindex('\n## LAB lines'); j = txt.find('\n## ', i + 5)
                txt = (txt[:i] + (txt[j:] if j > 0 else '')).rstrip('\n') + '\n'
            open(review, 'w').write(txt + block)
    except Exception as e:
        print(f'LAB write: not measured ({type(e).__name__})')
    return 0


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f'LAB all: not measured ({type(e).__name__}: {e})')
    sys.exit(0)
