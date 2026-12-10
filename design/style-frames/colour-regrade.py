"""Colour-system re-grade of a rendered frame (design/colour-system.md, 10 Dec 2026).
Used where a reel has no style-frame HTML (web showreel-65-lazy-v2): every pixel is moved in OKLCH by the channel's rules:
hue families snap toward the palette hue, chroma is capped per role, neutrals carry the channel tint (highlights the warm key),
then a light split-tone and a fine mono grain. A study tool only, not part of a render.
Usage: python3 design/style-frames/colour-regrade.py web in.jpg out.png"""
import sys
import numpy as np
from PIL import Image

M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929], [0.2119034982, 0.6806995451, 0.1073969566], [0.0883024619, 0.2817188376, 0.6299787005]])
M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468], [1.9779984951, -2.4285922050, 0.4505937099], [0.0259040371, 0.7827717662, -0.8086757660]])
def to_lin(c): return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def to_srgb(c): c = np.clip(c, 0, 1); return np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)
def lch(rgb):
    lab = np.cbrt(to_lin(rgb / 255.0) @ M1.T) @ M2.T
    return lab[..., 0], np.hypot(lab[..., 1], lab[..., 2]), np.degrees(np.arctan2(lab[..., 2], lab[..., 1])) % 360
def rgb(L, C, H):
    for _ in range(10):   # pull chroma in until the colour is inside sRGB
        lab = np.stack([L, C * np.cos(np.radians(H)), C * np.sin(np.radians(H))], -1)
        lin = ((lab @ np.linalg.inv(M2).T) ** 3) @ np.linalg.inv(M1).T
        bad = ((lin < -0.002) | (lin > 1.002)).any(-1)
        if not bad.any(): break
        C = np.where(bad, C * 0.92, C)
    return np.round(to_srgb(lin) * 255).astype(np.uint8)
def hd(a, b): return (a - b + 180) % 360 - 180
def inr(h, lo, hi): return (h >= lo) & (h < hi) if lo < hi else (h >= lo) | (h < hi)

# channel: tint hue / C for dark neutrals, key hue for highlights, families (lo, hi, target hue, pull 0-1, chroma cap by L)
SYS = {
    'web': dict(tint=262, tintC=0.012, key=75, fam=[
        (225, 330, 258, 0.8, lambda L: np.where(L < 0.45, 0.035, 0.145)),   # lead focus blue (violet and navy panels land here)
        (345, 40, 33, 0.6, lambda L: 0.14 + 0 * L),                         # alert brick (the fault red)
        (40, 115, 72, 0.6, lambda L: np.where(L < 0.45, 0.03, np.where(L > 0.75, 0.05, 0.075))),  # support sand (tiles, key light)
        (115, 225, 135, 0.6, lambda L: 0.05 + 0 * L)]),                     # sage (plants)
}

def regrade(img, ch):
    s = SYS[ch]; L, C, H = lch(img.astype(float))
    neu = C < 0.035
    for lo, hi, t, pull, cap in s['fam']:
        m = inr(H, lo, hi) & ~neu
        H = np.where(m, (t + hd(H, t) * (1 - pull)) % 360, H); C = np.where(m, np.minimum(C, cap(L)), C)
    k = np.clip(C / 0.035, 0, 1); hi = L > 0.82
    tc = np.where(hi, 0.010, s['tintC']); th = np.where(hi, s['key'], s['tint'])
    a, b = C * np.cos(np.radians(H)), C * np.sin(np.radians(H))
    a = np.where(neu, tc * np.cos(np.radians(th)) * (1 - k) + a * k * .5, a); b = np.where(neu, tc * np.sin(np.radians(th)) * (1 - k) + b * k * .5, b)
    # split-tone: highlights lean to the warm key, shadows to the cool tint (about 0.006 C each)
    w = np.clip((L - 0.6) / 0.4, 0, 1)[..., None] * 0.006; c = np.clip((0.35 - L) / 0.35, 0, 1)[..., None] * 0.006
    a = a + w[..., 0] * np.cos(np.radians(s['key'])) + c[..., 0] * np.cos(np.radians(s['tint']))
    b = b + w[..., 0] * np.sin(np.radians(s['key'])) + c[..., 0] * np.sin(np.radians(s['tint']))
    L = L + np.random.default_rng(7).normal(0, 0.008, L.shape)            # mono grain, sigma 0.008 L (about 2/255)
    return rgb(L, np.hypot(a, b), np.degrees(np.arctan2(b, a)) % 360)

if __name__ == '__main__':
    ch, src, out = sys.argv[1:4]
    Image.fromarray(regrade(np.asarray(Image.open(src).convert('RGB')), ch)).save(out)
    print('wrote', out)
