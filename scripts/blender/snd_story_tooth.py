"""Sound for tooth.py: no voice. Real CC0 recordings from recordings/ (numbers in recordings/SOURCES.md), each on something you see.
python3 snd_story_tooth.py <out.wav>     Film seconds: brush 0 to 2.0, water 3.1 to 4.4, brush 5.3 to 7.35, the glass comes 7.7 and leaves 9.5, "Spit." 9.63, glint 11.2, end 13.42"""
import os, subprocess, sys
import numpy as np
SR = 48000; D = 322 / 24; N = int(D * SR); HERE = os.path.dirname(os.path.abspath(__file__))
def load(f, a=0., d=None, rate=1., hp=40, soft=0.):
    c = ['ffmpeg', '-v', 'error', '-ss', str(a)] + (['-t', str(d)] if d else []) + ['-i', f'{HERE}/recordings/{f}.wav', '-af', f'aresample={SR},asetrate={int(SR * rate)},aresample={SR},highpass=f={hp}', '-ac', '1', '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).copy(); x /= abs(x).max() + 1e-9
    k = min(int(soft * SR) or 240, len(x) // 2); x[:k] *= np.linspace(0, 1, k); k = min(3000, len(x) // 3); x[-k:] *= np.linspace(1, 0, k); return x
def main(out):
    mix = np.zeros((2, N))
    def put(x, t, db, pan=0.):
        i = int(max(0, t) * SR); n = min(len(x), N - i)
        if n > 0:
            for ch in (0, 1): mix[ch, i:i + n] += x[:n] * 10 ** (db / 20) * (1 + (pan if ch else -pan))
    room = load('quiet_room'); t = 0.
    while t < D: put(room, t, -34); t += len(room) / SR - .1
    for a, b in ((-.3, 2.0), (5.3, 7.35)):        # one scrub at every turn of the brush, 2.7 a second
        k = 0
        while a + .3 + k / 2.7 <= b:
            if a + .3 + k / 2.7 >= -.05: put(load(('cloth_push1', 'cloth_push2')[k % 2], rate=1.0 + .07 * (k % 3), hp=600, soft=.09), a + .3 + k / 2.7, -15, .2 * (-1) ** k)
            k += 1
    put(load('swish1'), 2.45, -22, .3); put(load('water_pour', 0, 1.5), 3.15, -11, .1); put(load('splat'), 3.27, -22)
    for i, x in enumerate((4.75, 5.05, 5.4)): put(load(f'drip{1 + i % 2}'), x, -17, (-.3, .3, .1)[i])
    put(load('bottle_slosh', 0, .9), 8.35, -15, .3); put(load('foam_splat'), 9.63, -10, -.3); put(load('swish2'), 9.95, -22, .4)
    put(load('glass_tap', rate=1.5), 11.5, -19); put(load('glass_tap', rate=1.9), 11.9, -22)
    mix *= np.clip((D - np.arange(N) / SR) / .3, 0, 1); mix *= .5 / abs(mix).max(); raw = mix.T.astype(np.float32).tobytes(); pcm = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-']
    lufs = lambda r: float(subprocess.run(['ffmpeg', '-hide_banner', *pcm, '-af', 'ebur128', '-f', 'null', '-'], input=r, stderr=subprocess.PIPE).stderr.decode().rsplit('I:', 1)[1].split('LUFS')[0])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *pcm, '-af', f'volume={-10.5 - lufs(raw):.2f}dB,alimiter=limit=.46:attack=2:release=70:level=false,volume=3.6dB,aresample={SR}', '-c:a', 'pcm_s24le', out], input=raw, check=True)
    print('SOUND SOURCE: real recordings only, all CC0, listed in scripts/blender/recordings/SOURCES.md')
if __name__ == '__main__': main(sys.argv[1])
