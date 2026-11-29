#!/usr/bin/env python3
"""Test of scripts/qa/lab-v3.py on synthetic videos made with ffmpeg lavfi (nothing to download):
  A. captions: a 4-word line in the bottom third whose highlighted (yellow) word moves one place a second, plus a big keyword at the top
     -> text map (bottom row), highlight kind "word-by-word", text sizes (keyword-to-body ratio), share of frames with text
  B. music beat: 120 BPM kick bursts; a white/dark flash on every beat -> tempo 120, cuts on the beat; the same flash half a beat off -> share near 0
  C. performance: a tall (phone) video with likes / comments / shares in the right column and "12.3K views" at the bottom -> counts read; a plain video -> not shown
  python3 scripts/qa/ref-lab-v3-test.py       (OCR parts skip with a note when tesseract is missing; exit 1 on a wrong verdict)
"""
import importlib.util, os, shutil, subprocess, sys, tempfile

try:
    import numpy  # noqa: F401
except ImportError:
    print('ref-lab-v3-test: SKIP (numpy missing)'); sys.exit(0)
if not shutil.which('ffmpeg'):
    print('ref-lab-v3-test: SKIP (ffmpeg missing)'); sys.exit(0)
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('lab3', os.path.join(here, 'lab-v3.py'))
lab3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab3)
fails = []


def check(ok, what):
    print(('ok   ' if ok else 'FAIL ') + what)
    if not ok:
        fails.append(what)


def ff(*a):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr); sys.exit('ffmpeg failed')


FONT = "fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:" if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else ''


def dt(text, x, y, size, color='white', extra=''):
    return f"drawtext={FONT}text='{text}':x={x}:y={y}:fontsize={size}:fontcolor={color}{extra}"


with tempfile.TemporaryDirectory() as td:
    # ---- B. beat: 120 BPM (a beat every 0.5 s), 10 s. Kick = 80 Hz burst + a click; flash toggles every 0.5 s on (on=0) or half a beat off
    def beat_video(name, off):
        out = os.path.join(td, name)
        # build the audio separately: one kick every 0.5 s for 10 s
        ff('-f', 'lavfi', '-i', 'sine=f=70:d=0.12', '-f', 'lavfi', '-i', 'sine=f=6000:d=0.02', '-filter_complex', '[0][1]amix=inputs=2:normalize=0,apad=pad_dur=0.38,atrim=0:0.5,asetpts=N/SR/TB[b]; [b]aloop=loop=19:size=22050[l]',
           '-map', '[l]', '-t', '10', os.path.join(td, 'kick.wav'))
        ff('-f', 'lavfi', '-i', 'color=c=0x202030:s=360x640:r=30:d=10', '-i', os.path.join(td, 'kick.wav'),
           '-vf', f"drawbox=x=0:y=0:w=360:h=640:color=white@1:t=fill:enable='lt(mod(t-{off},1.0),0.5)'", '-t', '10', '-pix_fmt', 'yuv420p', out)
        return out
    on, offb = beat_video('beat-on.mp4', 0.0), beat_video('beat-off.mp4', 0.25)
    for name, p, want_hi in (('on the beat', on, True), ('half a beat off', offb, False)):
        e = lab3.onset_env(lab3._audio(p)); tp = lab3.tempo(e)
        print('TEMPO', name, tp)
        check(tp is not None and 115 <= tp['bpm'] <= 125, f'{name}: tempo 120 BPM (got {tp and round(tp["bpm"], 1)})')
        check(tp is not None and tp['strength'] >= 0.15, f'{name}: a steady pulse (strength {tp and round(tp["strength"], 2)})')
        # cuts at the flash toggles: flash on at k*1.0+off, off at k*1.0+off+0.5
        cuts = [off_ + 0.5 * k for k in range(1, 18) for off_ in [0.0 if want_hi else 0.25]]
        b = lab3.beat_study(p, cuts, 10.0); print('BEAT', name, b)
        if want_hi:
            check(b['share'] >= 85, f'{name}: cuts on the beat (got {b["share"]:.0f} %)')
        else:
            check(b['share'] <= 25 and b['chance'] > 0, f'{name}: cuts half a beat off are not on the beat (got {b["share"]:.0f} %, chance {b["chance"]:.0f} %)')
    check('tempo 120' in lab3.beat_lines('x', lab3.beat_study(on, [0.5, 1.0], 10.0))[0] or '120 BPM' in lab3.beat_lines('x', lab3.beat_study(on, [0.5, 1.0], 10.0))[0], 'the beat line names the tempo')
    check(lab3.beat_study(os.path.join(td, 'beat-on.mp4.v.mp4'), [], 1.0) is None, 'a video with no audio track gives no beat result')

    if not lab3.have_tesseract():
        print('ref-lab-v3-test: OCR parts SKIP (tesseract not installed)')
    else:
        # ---- A. captions: 360x640, 8 s; four words at the bottom, the yellow one moves each second (0-3 then stays); a big keyword at the top from 1 s
        words = ['MAKE', 'THIS', 'TEXT', 'MOVE']
        vf = ','.join([dt(w, 20 + 88 * k, 470, 24, 'white', f":enable='not(between(t,{k},{k + 1}))'") for k, w in enumerate(words)]
                      + [dt(w, 20 + 88 * k, 470, 24, 'yellow', f":enable='between(t,{k},{k + 1})'") for k, w in enumerate(words)]
                      + [dt('BIGWORD', 30, 100, 110, 'white', ":enable='gte(t,1)'")])
        A = os.path.join(td, 'cap.mp4')
        ff('-f', 'lavfi', '-i', 'color=c=0x202030:s=360x640:r=30:d=4', '-vf', vf, '-pix_fmt', 'yuv420p', A)
        S = lab3.ocr_samples(A, (0, 0, 360, 640), 4.0)
        c = lab3.captions(S); print('CAPTIONS', c)
        check(c is not None and c['text_share'] >= 0.7, f'text is on most samples (got {c and round(c["text_share"], 2)})')
        check(c is not None and c['heat'][2].sum() >= 20, f'text sits in the bottom row (got bottom {c and round(c["heat"][2].sum())} %)')
        check(c is not None and c['moving'] >= 1 and 'word-by-word' in c['kind'], f'a moving highlight is found (got {c and c["kind"]})')
        z = lab3.text_sizes(S, [(1.2, 3.0)]); print('SIZES', z)
        check(z is not None and z['max'] >= 2.0 * z['med'] and z['ratio'] >= 2.0, f'keyword-to-body ratio over 2 (got {z and round(z["ratio"], 1)})')
        check(z is not None and 150 <= z['max'] <= 320, f'largest word box about 200 px at 1080 wide (got {z and round(z["max"])})')
        # ---- C. performance on a phone-shaped recording
        P = os.path.join(td, 'phone.mp4')
        ff('-f', 'lavfi', '-i', 'color=c=0x101018:s=540x1170:r=10:d=4',
           '-vf', ','.join([dt('1,234', 440, 520, 30), dt('56', 460, 600, 30), dt('78', 460, 680, 30), dt('12.3K views', 20, 1060, 30)]), '-pix_fmt', 'yuv420p', P)
        pf = lab3.performance(P, 540, 1170, 4.0); print('PERF', pf)
        check(pf.get('shown') and pf.get('likes') == '1,234' and pf.get('comments') == '56' and pf.get('shares') == '78', f'likes / comments / shares read (got {pf})')
        check(pf.get('views') in ('12.3K', '12.3k'), f'views read (got {pf.get("views")})')
        Q = os.path.join(td, 'plain.mp4')
        ff('-f', 'lavfi', '-i', 'color=c=0x101018:s=540x1170:r=10:d=2', '-pix_fmt', 'yuv420p', Q)
        check(not lab3.performance(Q, 540, 1170, 2.0)['shown'] and 'not shown' in lab3.performance_line('x', lab3.performance(Q, 540, 1170, 2.0)), 'a UI-less recording prints "not shown"')
        check('not shown' in lab3.performance_line('x', lab3.performance(A, 360, 640, 4.0)), 'a normal 9:16 video is not a phone recording: "not shown"')

if fails:
    print(f'ref-lab-v3-test: {len(fails)} FAILED'); sys.exit(1)
print('ref-lab-v3-test: all passed')
