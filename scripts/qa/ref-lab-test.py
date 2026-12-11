#!/usr/bin/env python3
"""Test of scripts/qa/ref-lab.py on synthetic videos made with ffmpeg lavfi (nothing to download):
  A. a moving background inside black bars and a static bottom strip      -> CROP finds the moving area
  B. a box easing in with overshoot at 1.0 s, three tone bursts (120 Hz at 0.5 s, 800 Hz at 2.0 s, 5 kHz at 4.0 s),
     a text line fading in at 3.0 s                                         -> MOVES, HITS by kind, TEXT LIFE
  C. lab v2: a panning textured background with two box pops (1.0 s, 2.5 s) and a click on each -> camera-compensated actions find the 2 pops (raw finds
     the camera's residue), SOUND SYNC within 80 ms; D. voice-like pulsed noise + steady bed + loud effects -> BALANCE; E. red / red / blue -> SAMENESS.
  python3 scripts/qa/ref-lab-test.py        (skips with a note when ffmpeg or numpy is missing)
"""
import importlib.util, os, shutil, subprocess, sys, tempfile

try:
    import numpy  # noqa: F401
except ImportError:
    print('ref-lab-test: SKIP (numpy missing)'); sys.exit(0)
if not shutil.which('ffmpeg'):
    print('ref-lab-test: SKIP (ffmpeg missing)'); sys.exit(0)

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('lab', os.path.join(here, 'ref-lab.py'))
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)
fails = []


def check(ok, what):
    print(('ok   ' if ok else 'FAIL ') + what)
    if not ok:
        fails.append(what)


def ff(*a):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr); sys.exit('ffmpeg failed')


# N14 level on effect hits only (studio daily 11 Dec 2026): loud voice syllables must not count, effect hits at the cue times must
voice = [{'t': 0.4 * i, 'db': 12.0} for i in range(1, 30)]; fxh = [{'t': t - lab.HIT_LAG, 'db': 4.0} for t in (1.0, 4.6, 8.2)]
lv, n = lab.effect_level(voice + fxh, [1.0, 4.6, 8.2])
check(lv == 4.0 and n == 3, f'N14 level reads the 3 effect hits (+4 dB), not the voice syllables (+12 dB): got {lv} from {n}')
check(lab.effect_level(voice, None) == (None, 0), 'N14 level without a cue file: not measured here (the old all-hits median stays)')

with tempfile.TemporaryDirectory() as td:
    A, B = os.path.join(td, 'a.mp4'), os.path.join(td, 'b.mp4')
    # A: 360x640 moving pattern, padded into 400x800 with a 20 px / 100 px black border, a static light strip over the bottom 60 px
    ff('-f', 'lavfi', '-i', "color=c=gray:s=360x640:r=10:d=4,geq=r='128+90*sin(X/25+3*T)':g='128+90*sin(Y/30+4*T)':b='128+60*sin((X+Y)/40+2*T)'",
       '-vf', 'pad=400:800:20:100:black,drawbox=x=0:y=740:w=400:h=60:color=0xdddddd:t=fill', '-pix_fmt', 'yuv420p', A)
    # B: static bg, white box easing in with overshoot (easeOutBack, 0.7 s from 1.0 s), tone bursts, a text line fading in at 3.0 s
    ease = "1+2.70158*pow(min(max((t-1)/0.7,0),1)-1,3)+1.70158*pow(min(max((t-1)/0.7,0),1)-1,2)"
    vf = (f"[0:v][1:v]overlay=x='20+230*({ease})':y=300:eval=frame,"
          "drawtext=text='LAB TEXT':x=(w-text_w)/2:y=120:fontsize=64:fontcolor=white:alpha='if(lt(t,3),0,min(1,(t-3)/0.4))'[v]")
    ff('-f', 'lavfi', '-i', 'color=c=0x202030:s=360x640:r=30:d=6', '-f', 'lavfi', '-i', 'color=c=white:s=90x90:r=30:d=6',
       '-f', 'lavfi', '-i', 'sine=f=120:d=0.12', '-f', 'lavfi', '-i', 'sine=f=800:d=0.1', '-f', 'lavfi', '-i', 'sine=f=5000:d=0.08',
       '-filter_complex', vf + ";[2]adelay=500|500[a];[3]adelay=2000|2000[b];[4]adelay=4000|4000[c];[a][b][c]amix=inputs=3:normalize=0,apad=whole_dur=6[aud]",
       '-map', '[v]', '-map', '[aud]', '-t', '6', '-pix_fmt', 'yuv420p', B)

    pw, ph, _ = lab.probe(A)
    crop, note = lab.find_crop(A, pw, ph)
    print('CROP', crop, note)
    check(abs(crop[0] - 20) <= 6 and abs(crop[1] - 100) <= 6 and abs(crop[2] - 360) <= 8 and abs(crop[3] - 640) <= 8, f'crop finds the moving area (20,100,360,640), got {crop}')

    check(lab.phone_trim((0, 0, 400, 800), 400, 800) == (0, 0, 400, 800), 'a 2:1 video is not a phone recording: no trim')
    check(lab.phone_trim((0, 0, 1206, 2622), 1206, 2622) == (0, 340, 1038, 1914), 'a phone recording loses the header, the caption and the button column')

    pw, ph, dur = lab.probe(B)
    moves, _ = lab.motion(B, (0, 0, pw, ph))
    big = [m for m in moves if 0.8 <= m['start'] <= 1.5 and m['travel'] >= 25]
    print('MOVES', [(round(m['start'], 2), round(m['dur'], 2), round(m['travel']), m['ease'], round(m['over'])) for m in moves])
    check(len(big) == 1, 'the box move is found once (starts near 1.0 s, travels over 25 % of the frame)')
    if big:
        m = max(big, key=lambda x: x['travel'])
        check(m['ease'] == 'overshoot + settle' and m['over'] >= 5, f"the box move is an overshoot with settle (got {m['ease']}, {m['over']:.0f} %)")
        check(0.3 <= m['dur'] <= 1.0, f"the box move lasts about 0.7 s (got {m['dur']:.2f})")

    sd = lab.ac.sound_hits(B)
    hits = lab.hit_kinds(sd) if sd else []
    print('HITS', [(round(h['t'], 2), h['band'], round(h['ms']), round(h['db'], 1)) for h in hits])
    for t, band in ((0.5, 'low'), (2.0, 'mid'), (4.0, 'high')):
        near = [h for h in hits if abs(h['t'] - t) < 0.12]
        check(bool(near) and near[0]['band'] == band, f'a {band} hit at {t} s')

    G = lab.grab(B, (0, 0, pw, ph), 2.8, 4.2, 360, 640)
    tl = lab.text_life(G)
    print('TEXT', tl)
    check(tl is not None and tl['how'] == 'fade', f"the text line arrives as a fade (got {tl and tl['how']})")
    check(tl is not None and 100 <= tl['line_px'] <= 250, f"its line height is about 145 px at 1080 wide (got {tl and tl['line_px']})")

    out = subprocess.run([sys.executable, os.path.join(here, 'ref-lab.py'), '--no-strips', 'ref-1=' + B, 'ours=' + B], capture_output=True, text=True)
    check(out.returncode == 0 and 'SCORECARD' in out.stdout and 'GAP' in out.stdout and out.stdout.count('KEY ') >= 4, 'the full run prints CROP, MOVES, HITS, KEY lines, the scorecard and GAP lines')
    if out.returncode:
        print(out.stderr)

    # C. camera-compensated actions + sound sync
    Cv = os.path.join(td, 'c.mp4')
    ff('-f', 'lavfi', '-i', "color=c=gray:s=360x640:r=30:d=5,geq=r='128+60*sin((X+120*T)/14)+30*sin((X+120*T+Y)/37)':g='128+60*sin((X+120*T)/23)+30*sin(Y/29)':b='128+50*sin((X+120*T)/31+Y/17)'",
       '-f', 'lavfi', '-i', 'sine=f=800:d=0.1', '-f', 'lavfi', '-i', 'sine=f=800:d=0.1',
       '-filter_complex', "[0:v]drawbox=x=100:y=250:w=90:h=90:color=magenta:t=fill:enable='gte(t,1)',drawbox=x=220:y=450:w=90:h=90:color=yellow:t=fill:enable='gte(t,2.5)'[v];"
                          "[1]adelay=1000|1000[a];[2]adelay=2500|2500[b];[a][b]amix=inputs=2:normalize=0,apad=whole_dur=5[aud]",
       '-map', '[v]', '-map', '[aud]', '-t', '5', '-pix_fmt', 'yuv420p', Cv)
    a30 = lab.actions30(Cv, (0, 0, 360, 640))
    print('ACTIONS30', {k: v for k, v in a30.items() if k not in ('raw', 'comp')}, 'comp onsets', [round((f - .5) / 30, 2) for f in a30['comp']])
    pops = [t for t in ((f - .5) / 30 for f in a30['comp'])]
    check(len(pops) == 2 and abs(pops[0] - 1.0) < 0.1 and abs(pops[1] - 2.5) < 0.1, f'camera removed: exactly the 2 box pops remain (got {pops})')
    check(a30['raw_s'] >= 3 * a30['comp_s'], f"without compensation the pan's residue inflates the count ({a30['raw_s']:.2f} against {a30['comp_s']:.2f} a second)")
    check(a30['panned'] > 0.9, f"the translation is found in nearly every frame (got {a30['panned']:.2f})")
    sdc = lab.ac.sound_hits(Cv); hc = lab.hit_kinds(sdc)
    ss = lab.sound_sync(a30['comp'], [h['t'] for h in hc])
    print('SYNC', ss)
    check(ss is not None and ss['s80'] == 100 and abs(ss['median_ms']) <= 50, f'sound sync: both pops have a hit within 80 ms, median offset small (got {ss})')
    late = lab.sound_sync(a30['comp'], [h['t'] + 0.15 for h in hc])
    check(late is not None and late['s80'] == 0 and late['median_ms'] > 150, f'sound sync: clicks 150 ms late are not within 80 ms and read as late (got {late})')

    # D. balance (estimates): voice-like pulsed noise, a steady bed, loud effects
    D, D2 = os.path.join(td, 'd.mp4'), os.path.join(td, 'd2.mp4')
    ff('-f', 'lavfi', '-i', 'color=c=black:s=90x160:r=10:d=8', '-f', 'lavfi', '-i', 'anoisesrc=d=8:c=pink:a=0.5:r=16000,bandpass=f=1200:w=1500:t=h,tremolo=f=4:d=1,volume=0.5',
       '-f', 'lavfi', '-i', 'sine=f=200:d=8,volume=0.02', '-filter_complex', '[1][2]amix=inputs=2:normalize=0[aud]', '-map', '0:v', '-map', '[aud]', '-t', '8', D)
    ff('-f', 'lavfi', '-i', 'color=c=black:s=90x160:r=10:d=8', '-f', 'lavfi', '-i', 'sine=f=200:d=8,volume=0.4', '-f', 'lavfi', '-i', 'sine=f=1500:d=0.1,volume=0.9',
       '-filter_complex', '[2]asplit=3[x1][x2][x3];[x1]adelay=1000|1000[a];[x2]adelay=3500|3500[b];[x3]adelay=6000|6000[c];[1][a][b][c]amix=inputs=4:normalize=0[aud]', '-map', '0:v', '-map', '[aud]', '-t', '8', D2)
    bd = lab.balance(lab.ac.sound_hits(D)); b2 = lab.balance(lab.ac.sound_hits(D2)); b0 = lab.balance(sd)
    print('BALANCE voice', {k: v for k, v in bd.items()}); print('BALANCE bed+fx', b2); print('BALANCE none', b0)
    check(bd['voice_share'] >= 40 and bd['voice_db'] is not None, f"voice-like pulsed noise is read as speech (got {bd['voice_share']:.0f} %)")
    check(b2['voice_share'] < 10 and b2['bed'] and b2['fx_n'] >= 3, f"a steady bed with 3 loud clicks: no voice, a bed, 3 effects (got {b2['voice_share']:.0f} %, bed {b2['bed']}, effects {b2['fx_n']})")
    check(not b0['bed'], 'a track that is silent between its bursts has no music bed')
    check('music bed: no' in lab.balance_line('x', b0) and 'ESTIMATE' in lab.balance_line('x', b0), 'the balance line says "ESTIMATE" and reports the bed')

    # D2. 1 Dec 2026 regression: the lab read effects +5.7 dB OVER the voice on a reel whose Output QA gate read -16.7 dB UNDER, because the voice level was its
    # MEDIAN (not its speech peak) and sentence-first syllables outside the voice windows counted as effects. (a) a voice alone, with a pause and a loud
    # first syllable after it, has NO effects and must not read "over the voice"; (b) soft clicks in the voice-free tail (about 18 dB under the speech peak) read UNDER the voice.
    F, F2 = os.path.join(td, 'f.mp4'), os.path.join(td, 'f2.mp4')
    vox = "anoisesrc=d=6:c=pink:a=0.5:r=16000,bandpass=f=1200:w=1500:t=h,tremolo=f=4:d=1,volume=6,volume='if(between(t,2.4,2.9),0.15,1)':eval=frame"
    ff('-f', 'lavfi', '-i', 'color=c=black:s=90x160:r=10:d=9', '-f', 'lavfi', '-i', vox, '-filter_complex', '[1]apad=whole_dur=9[aud]', '-map', '0:v', '-map', '[aud]', '-t', '9', F)
    ff('-f', 'lavfi', '-i', 'color=c=black:s=90x160:r=10:d=9', '-f', 'lavfi', '-i', vox, '-f', 'lavfi', '-i', 'sine=f=1500:d=0.1,volume=0.9',
       '-filter_complex', '[2]asplit=3[x1][x2][x3];[x1]adelay=6800|6800[a];[x2]adelay=7500|7500[b];[x3]adelay=8200|8200[c];[1]apad=whole_dur=9[v];[v][a][b][c]amix=inputs=4:normalize=0[aud]',
       '-map', '0:v', '-map', '[aud]', '-t', '9', F2)
    bf, bf2 = lab.balance(lab.ac.sound_hits(F)), lab.balance(lab.ac.sound_hits(F2))
    print('BALANCE voice alone', bf); print('BALANCE voice + soft clicks', bf2)
    check(bf['voice_db'] is not None and bf['voice_db'] > lab.med(lab.ac.sound_hits(F)['db'][lab.ac.sound_hits(F)['db'] > -40]) - 0.5, 'the voice level is its speech peak (95th percentile), not its median')
    check(bf['fx_over_voice'] is None or bf['fx_over_voice'] <= 3, f"a voice alone (syllable onsets, no effects) never reads effects over the voice (got {bf['fx_over_voice']})")
    check(bf2['fx_over_voice'] is not None and bf2['fx_over_voice'] <= -3, f"soft clicks clearly under the speech peak read under the voice (got {bf2['fx_over_voice']})")
    check('read SOUND DETAIL' in lab.balance_line('x', bf) or bf['fx_over_voice'] is not None, 'when effects cannot be told from syllables the line says so and points to SOUND DETAIL')

    # E. colour world and sameness
    cols = {}
    for name, bg, box in (('r1', '0xd02020', 'white'), ('r2', '0xc82828', 'white'), ('bl', '0x2030d0', 'white')):
        pth = os.path.join(td, name + '.mp4')
        ff('-f', 'lavfi', '-i', f'color=c={bg}:s=180x320:r=10:d=4', '-vf', f'drawbox=x=40:y=100:w=100:h=100:color={box}:t=fill:enable=\'gte(t,1)\',drawbox=x=0:y=0:w=180:h=40:color=0x101010:t=fill:enable=\'gte(t,2)\'', '-pix_fmt', 'yuv420p', pth)
        cols[name] = lab.video_colour(pth)
    print('COLOUR', {k: (round(v['hue']), round(v['sat']), v['hexes']) for k, v in cols.items()})
    s_rr, s_rb = lab.sameness(cols['r1'], cols['r2']), lab.sameness(cols['r1'], cols['bl'])
    check(s_rr >= 60 and s_rb <= 20 and s_rr > s_rb + 40, f'sameness: two reds {s_rr:.0f}, red against blue {s_rb:.0f}')
    check(abs(cols['r1']['hue'] - 0) < 15 or abs(cols['r1']['hue'] - 360) < 15, f"mean hue of the red reel is red (got {cols['r1']['hue']:.0f})")
    check(len(cols['r1']['pal']) >= 3 and abs(sum(c[0] for c in cols['r1']['pal']) - 1) < 1e-6, 'a palette of up to 5 colours whose shares add up to 1')

    # the full run with --last3: scorecard 2, SAMENESS and CALIBRATION lines
    out3 = subprocess.run([sys.executable, os.path.join(here, 'ref-lab.py'), '--no-strips', 'ref-1=' + B, 'ref-2=' + D2, 'ref-3=' + os.path.join(td, 'bl.mp4'), 'ours=' + os.path.join(td, 'r1.mp4'),
                           '--last3=ours=' + os.path.join(td, 'r2.mp4') + ',' + os.path.join(td, 'r1.mp4')], capture_output=True, text=True)
    check(out3.returncode == 0 and all(k in out3.stdout for k in ('SCORECARD 2', 'CALIBRATION', 'SAMENESS ours against its last 2', 'SYNC ', 'BALANCE ', 'CAMERA ', 'COLOUR ')),
          'the full run prints CAMERA, SYNC, BALANCE, COLOUR, CALIBRATION, SAMENESS and scorecard 2')
    check('LOOKS LIKE THE LAST REELS' in out3.stdout, 'a red reel against two earlier red reels is flagged "LOOKS LIKE THE LAST REELS"')
    if out3.returncode or 'LOOKS LIKE' not in out3.stdout:
        print(out3.stdout[-3000:]); print(out3.stderr[-1500:])

print('ref-lab-test: ' + ('FAILED: ' + '; '.join(fails) if fails else 'all passed'))
sys.exit(1 if fails else 0)
