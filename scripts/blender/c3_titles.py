"""Turns Out "Why is it like that?" type for a Blender film: hook line, series header and question, caption pill, end card (the same places and sizes as
the three.js episodes). Used by finish.py when the captions file is an object with "series": "c3":
  {"series": "c3", "ep": 3, "hook": ["line", from, to], "title": [["line", "line"], from, to], "captions": [[from, to, "line\\nline"], ...], "end": [["Next:", "question"], "Source: ...", from], "fade": [from, to]}
"plain": true sets every line in white with a soft shadow instead of boxes, and centres the end line (the Turns Out standard for reels made from 24 Dec 2026); "shade": true makes that shadow stronger, for busy cloth behind the words (0.5 = half of that);
"dim": .4 darkens the picture softly behind the top words; "size": 1.2 sets the captions and the end line larger; "hook_y" moves the first line; "title_x", "title_y" move the question; "close": [[from, to], ...] puts the captions of a close-up in the lower third (or at "close_y"; [from, to, y] or [from, to, y, px to the right] for one of them); "labels": [[from, to, "line\\nline", x or null, y, size], ...] adds small words of their own at a place (null = centred).
The font ships with the repository (scripts/cover/InterDisplay-Bold.otf), so a render machine cannot fall back to another one."""
import os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cover', 'InterDisplay-Bold.otf')
INK, PAPER = '#15191c', '#f7f3ec'


@lru_cache(None)
def font(px): return ImageFont.truetype(FONT, px)


def spaced(d, x, y, s, f, fill, gap):
    for c in s: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + gap
    return x


def shadowed(im, k, deep=1.5, dark=.7):
    a = im.getchannel('A'); halo = a.filter(ImageFilter.GaussianBlur(14 * k)).point(lambda v: int(min(255, v * deep) * dark)); sh = Image.new('RGBA', im.size, (6, 9, 14, 0)); sh.putalpha(halo)
    return Image.alpha_composite(sh, im)


class Titles:
    def __init__(self, spec, w, h): self.s, self.w, self.h, self.k = spec, w, h, h / 1920; self.cache = {}; q = float(spec.get('shade', 0)); self.deep = (1.5 + 1.3 * q, .7 + .15 * q)

    def layer(self, key):
        if key in self.cache: return self.cache[key]
        k, w = self.k, self.w; im = Image.new('RGBA', (w, self.h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); px = lambda v: round(v * k); kind = key[0]
        if kind == 'hook':
            f = font(px(78)); s = self.s['hook'][0]
            for i, line in enumerate(s if isinstance(s, list) else [s]): d.text(((w - d.textlength(line, font=f)) / 2, px(self.s.get('hook_y', 246) + 88 * i)), line, font=f, fill=PAPER)      # one line, or a list of two
            im = shadowed(im, k, *self.deep)
        if kind == 'head':
            f = font(px(36)); spaced(d, px(86), px(252), 'WHY IS IT LIKE THAT?', f, PAPER, px(2)); d.text((px(880), px(252)), f"Nº {self.s['ep']}", font=f, fill=PAPER if self.s.get('plain') else '#c3ced1'); im = shadowed(im, k, *self.deep)
        if kind == 'title':
            f = font(px(82))
            for i, s in enumerate(self.s['title'][0]): d.text((px(self.s.get('title_x', 84)), px(self.s.get('title_y', 308) + 88 * i)), s, font=f, fill=PAPER)
            im = shadowed(im, k, *self.deep)
        if kind == 'cap' and self.s.get('plain'):
            z = self.s.get('size', 1); f = font(px(60 * z))
            for i, s in enumerate(key[1].split('\n')): d.text(((w - d.textlength(s, font=f)) / 2 + px(key[3] if key[3:] else 0), px((key[2] if key[2:] else 326) + 70 * z * i)), s, font=f, fill=PAPER)
            im = shadowed(im, k, *self.deep)
        elif kind == 'cap':
            f = font(px(48)); L = key[1].split('\n'); tw = max(d.textlength(s, font=f) for s in L); y0 = px(330); d.rounded_rectangle([(w - tw) / 2 - px(30), y0, (w + tw) / 2 + px(30), y0 + px(58 * len(L) + 32)], px(18), fill=INK)
            for i, s in enumerate(L): d.text(((w - d.textlength(s, font=f)) / 2, y0 + px(12 + 58 * i)), s, font=f, fill='#ffffff')
        if kind == 'label':
            _, s, x, y, z = key; f = font(px(z))
            for i, l in enumerate(s.split('\n')): d.text(((w - d.textlength(l, font=f)) / 2 if x is None else px(x), px(y + 1.2 * z * i)), l, font=f, fill=PAPER)
            im = shadowed(im, k, *self.deep)
        if kind == 'end' and self.s.get('plain'):
            z = self.s.get('size', 1); f = font(px(60 * z))
            for i, s in enumerate(self.s['end'][0]): d.text(((w - d.textlength(s, font=f)) / 2, px((326 if self.s['end'][1] == 'top' else self.s.get('end_y', 1330)) + 72 * z * i)), s, font=f, fill=PAPER)
            im = shadowed(im, k, *self.deep)
        elif kind == 'end':
            (a, b), src, _ = self.s['end']; f, g = font(px(42)), font(px(36)); y0 = px(1395); tw = d.textlength(a + ' ' + b, font=f); d.rounded_rectangle([px(64), y0, px(880) if src else px(132) + tw, y0 + px(156 if src else 98)], px(28), fill='#ffffff')      # one line when there is no source to name
            d.text((px(98), y0 + px(24)), a + ' ', font=f, fill=INK); d.text((px(98) + d.textlength(a + ' ', font=f), y0 + px(24)), b, font=f, fill='#d0401c'); d.text((px(98), y0 + px(90)), src or '', font=g, fill='#5a6366')
        self.cache[key] = im; return im

    def dimmed(self, q):      # a soft band from y 150 to 580, strongest behind the words
        if 'dim' not in self.cache:
            m = Image.new('L', (1, self.h)); m.putdata([round(255 * q * max(0, min(1, (y / self.k - 120) / 130, (620 - y / self.k) / 170))) for y in range(self.h)]); self.cache['dim'] = m.resize((self.w, self.h))
        return self.cache['dim']

    def draw(self, frame, t):
        f = self.s.get('fade')      # out of a black beat: the next shot comes up over these seconds, so it reads as a new place
        if f and f[0] - .05 <= t < f[1]: frame = Image.blend(Image.new('RGB', frame.size, (3, 4, 6)), frame, max(0, min(1, (t - f[0]) / (f[1] - f[0]))))
        q = self.s.get('dim', 0)
        if q: frame.paste(Image.new('RGB', frame.size, (6, 9, 14)), (0, 0), self.dimmed(q))
        def put(key, a, dy=0):
            if a <= 0: return
            im = self.layer(key); frame.paste(im, (0, round(dy * self.k)), im.getchannel('A').point(lambda v: int(v * min(1, a))))
        S = self.s; _, a, b = S['hook']; q, c, e = S['title']; r = lambda x: max(0, min(1, x))
        if a <= t < b: put(('hook',), 1 if a == 0 else r((t - a) / .1))
        now = next((c for c in S.get('close', []) if c[0] <= t < c[1]), None); low = (now[2] if now[2:] else S.get('close_y', 1440)) if now else 0; dx = now[3] if now and now[3:] else 0      # a close-up fills the top of the frame: the series line rests and the captions move to the clear space below
        if t >= c and not low: put(('head',), r((t - c) / .15))
        if c <= t < e: put(('title',), min(r((t - c) / .15), r((e - t) / .12)), 26 * (1 - r((t - c) / .3)) ** 2)
        for x, y, s in S['captions']:
            if x <= t < y: put(('cap', s, low, dx) if low else ('cap', s), .4 + r((t - x) / .1))
        for x, y, *l in S.get('labels', []):
            if x <= t < y: put(('label', *l), min(r((t - x) / .25), r((y - t) / .25)))
        if t >= S['end'][2]: put(('end',), r((t - S['end'][2]) / .2), 50 * (1 - r((t - S['end'][2]) / .35)) ** 2)
        return frame
