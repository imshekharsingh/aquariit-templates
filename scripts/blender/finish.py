"""Put captions and sound on a silent Blender master.
    python3 finish.py <silent.mp4> <captions.json> <sound file> <out.mp4>
captions.json: [{"from": s, "to": s, "lines": ["Earbuds can hush", "a {b:plane's roar.}"]}]; {b:..} is blue, {o:..} orange, the rest white.
A cue may also have "y" (top of the words), "size", "ink" and "shade"; cues may overlap, so a title can stand above the words. "serif": true sets the story films' own type (Cormorant Garamond, cream) and fades the line softly in and out. A web reel also has {"from": s, "to": s, "pill": "ONE-LINE FIX"} cues: the small series tag at the top (design/follow-fix.md), {o:..} orange. "y" and "size" on a pill make it a title with the reel's question.
{"cut": [s, s]} leaves that stretch of the silent master out; every other time in the file, and the sound, is in the finished film.
Needs ffmpeg, Pillow and the Inter Display font (Ubuntu package fonts-inter)."""
import json, os, re, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from c3_titles import Titles

FONT = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
SERIF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'story_button', 'CormorantGaramond_wght.ttf')
COLOURS = {'b': '#8fb4ff', 'o': '#ffa06a'}
INK = {'': '#10262b', 'b': '#0b6b5c', 'o': '#c8330a', 'u': '#0a49c2'}      # for bright scenes: "ink": true on a cue
VIOLET = {'': '#2a2438', 'v': '#6a4fd0'}      # Tech's lavender films (1 Jan 2027): "ink": "violet"
SIZE, TOP, LEADING = 80, 1385, 94      # px at 1080 x 1920: inside Instagram's safe area, above its buttons and caption


def probe(path, stream, field):
    return subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', stream, '-show_entries', field, '-of', 'csv=p=0', path], text=True).strip()


def caption(lines, w, h, ink=False, top=TOP, shade=False, size=SIZE, serif=False):
    k = h / 1920
    font = ImageFont.truetype(SERIF if serif else FONT, round(size * k))
    if serif:
        font.set_variation_by_axes([700])
    text = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(text)
    y = top * k + (0 if len(lines) > 1 else LEADING / 2 * k)
    for line in lines:
        runs = [(m[2] or m[3], (VIOLET if ink == 'violet' else INK if ink else COLOURS).get(m[1] or '', '#f7f0e4' if serif else '#ffffff')) for m in re.finditer(r'\{(\w):([^}]*)\}|([^{}]+)', line)]
        x = (w - sum(d.textlength(t, font=font) for t, _ in runs)) / 2
        for t, colour in runs:
            d.text((x, y), t, font=font, fill=colour)
            x += d.textlength(t, font=font)
        y += LEADING * k
    alpha = text.getchannel('A')         # a soft dark halo plus a tight shadow keeps the words clear on any picture
    halo = alpha.filter(ImageFilter.GaussianBlur(16 * k)).point(lambda v: int(min(255, v * 1.6) * .8))
    tight = alpha.filter(ImageFilter.GaussianBlur(4 * k)).point(lambda v: int(v * .75))
    if shade:                            # over bright metal: a wide, quiet dark fade behind the words
        halo = ImageChops.lighter(halo, alpha.filter(ImageFilter.GaussianBlur(38 * k)).point(lambda v: int(min(255, v * 3.2) * .66)))
    shadow = Image.new('RGBA', (w, h), (240, 236, 248, 0) if ink == 'violet' else (250, 228, 204, 0) if ink else (6, 12, 28, 0))
    shadow.putalpha(halo.point(lambda v: int(v * .8)) if ink else ImageChops.lighter(halo, tight))
    return Image.alpha_composite(shadow, text)


def pill(line, w, h, top=160, size=None):
    k, small = h / 1920, line.replace('{', '').isupper()
    font = ImageFont.truetype(FONT, round((size or (25 if small else 32)) * k))
    runs = [(m[2] or m[3], COLOURS.get(m[1], '#ffffff')) for m in re.finditer(r'\{(\w):([^}]*)\}|([^{}]+)', line)]
    gap = 3 * k if small else 0
    chars = [(c, colour) for t, colour in runs for c in t] if small else runs
    width = sum(font.getlength(c) + gap for c, _ in chars) - gap
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    x, y, tall, pad = (w - width) / 2, top * k, 2 * (size or 32) * k, (size or 32) * k
    d.rounded_rectangle((x - pad, y, x + width + pad, y + tall), tall / 2, fill=(16, 22, 30, 205))
    for c, colour in chars:
        d.text((x, y + tall / 2), c, font=font, fill=colour, anchor='lm')
        x += font.getlength(c) + gap
    return out


def main(video, captions, sound, out):
    w, h = map(int, probe(video, 'v:0', 'stream=width,height').split(','))
    num, den = map(int, probe(video, 'v:0', 'stream=r_frame_rate').split('/'))
    seconds, sound_seconds = float(probe(video, 'v:0', 'stream=duration')), float(probe(sound, 'a:0', 'stream=duration'))
    rows = json.load(open(captions))
    cuts = [[round(s * num / den) for s in c['cut']] for c in rows if 'cut' in c] if isinstance(rows, list) else []
    seconds -= sum(b - a for a, b in cuts) * den / num
    if abs(seconds - sound_seconds) > .1:
        sys.exit(f'picture is {seconds:.2f} s but sound is {sound_seconds:.2f} s')
    if cuts:
        rows = [c for c in rows if 'cut' not in c]
    titles = Titles(rows, w, h) if isinstance(rows, dict) and rows.get('series') == 'c3' else None      # the Turns Out series has its own type (c3_titles.py)
    if titles:
        rows = []
    tracks = [[(c['from'], c['to'], pill(c['pill'], w, h, c.get('y', 160), c.get('size')) if 'pill' in c else caption(c['lines'], w, h, c.get('ink'), c.get('y', TOP), c.get('shade'), c.get('size', SIZE), c.get('serif', False)), c.get('serif', False)) for c in rows if ('pill' in c) == p] for p in (False, True)]
    src = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', video, '-vf', 'scale=in_color_matrix=bt709', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    dst = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', f'{num}/{den}', '-i', '-', '-i', sound,
                            '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
                            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    n = read = 0
    while len(raw := src.stdout.read(w * h * 3)) == w * h * 3:
        read += 1
        if any(a < read <= b for a, b in cuts):
            continue
        t = n * den / num
        if titles:
            raw = titles.draw(Image.frombytes('RGB', (w, h), raw), t).tobytes()
        cues = [c for track in tracks for c in track if c[0] <= t < c[1]]
        if cues:
            frame = Image.frombytes('RGB', (w, h), raw)
            for cue in cues:
                show = min(1, .35 + (t - cue[0]) / .10) if cue[0] else 1      # a quick fade in, already readable on its first frame
                if cue[3]:
                    show = min(1, (t - cue[0]) / .4, (cue[1] - t) / .4)
                frame.paste(cue[2], (0, 0), cue[2].getchannel('A').point(lambda v: int(v * show)))
            raw = frame.tobytes()
        dst.stdin.write(raw)
        n += 1
    dst.stdin.close()
    if src.wait() or dst.wait():
        sys.exit('ffmpeg failed')
    print(f'{out}: {n} frames, {w}x{h}')


if __name__ == '__main__':
    main(*sys.argv[1:5])
