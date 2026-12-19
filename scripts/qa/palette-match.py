#!/usr/bin/env python3
"""Palette match (19 Dec 2026, design/colour-study-2026-12-19.md section 6): does a built reel keep the colour of the look sample the client picked?

Why: the client picked look B (ink + vermilion) from a 5 s sample; reel 81 was then recoloured by swapping its PC set, but the scene's own hand-set
"you" bubbles (#d87d61) and coral kept their old values, so the reel's hero colour came out ~20 % weaker (peak chroma .15 vs .19) and the client
saw "the samples looked far better". This measures the reel's frames against the house look's set, the same way the study measured the references.

  python3 scripts/qa/palette-match.py <frames dir | video.mp4> --look <house look id> [--every 2]

Prints one line per measure and PALETTE MATCH: PASS | FAIL (reasons). Measures (OKLab, frames resized to 180x320):
  hero chroma   the best frame's 99.9th-percentile chroma vs the set's hero[0] chroma: FAIL under 0.92x (the picked colour went dull; samples read 0.98-1.03x, reel 81 #1 0.87x)
  hero hue      the hue of the most saturated pixels vs the set's hero hue: FAIL over 20 deg apart (a different colour leads)
  families      30-deg hue families with C > .07 over 1.5 % of the frame: FAIL over 2 (rule C1)
  mud           pixels at L .30-.68 and C .025-.07: FAIL over 6 % (rule C5)
Light looks (set.light) also need top L (98th percentile) >= .94.
"""
import sys, os, json, glob, subprocess, tempfile, argparse
import numpy as np
from PIL import Image

def oklab(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    m1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929], [0.2119034982, 0.6806995451, 0.1073969566], [0.0883024619, 0.2817188376, 0.6299787005]])
    m2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468], [1.9779984951, -2.4285922050, 0.4505937099], [0.0259040371, 0.7827717662, -0.8086757660]])
    return np.cbrt(c @ m1.T) @ m2.T

def hexlab(h):
    h = h.lstrip('#'); return oklab(np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)]], dtype=np.float64))[0]

def frames(src, every):
    if os.path.isdir(src): return sorted(glob.glob(os.path.join(src, '*.jpg')) + glob.glob(os.path.join(src, '*.png')))[::every]
    d = tempfile.mkdtemp(prefix='pm-')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-vf', 'fps=1,scale=360:-2', os.path.join(d, 'f%03d.jpg')], check=True)
    return sorted(glob.glob(os.path.join(d, '*.jpg')))[::every]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('--look', required=True); ap.add_argument('--every', type=int, default=1)
    a = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    hl = json.load(open(os.path.join(root, 'design/house-looks.json')))
    look = next((l for ch in ('web', 'tech', 'c3') for l in hl.get(ch, []) if l.get('id') == a.look), None)
    if not look or not isinstance(look.get('set'), dict): sys.exit(f'house look {a.look} has no set object in design/house-looks.json')
    s = look['set']; fs = frames(a.src, a.every)
    if not fs: sys.exit('no frames')
    per = [oklab(np.asarray(Image.open(f).convert('RGB').resize((180, 320))).reshape(-1, 3).astype(np.float64)) for f in fs]
    lab = np.concatenate(per)
    L = lab[:, 0]; C = np.hypot(lab[:, 1], lab[:, 2]); H = (np.degrees(np.arctan2(lab[:, 2], lab[:, 1])) + 360) % 360
    hero = hexlab(s['hero'][0]); heroC = float(np.hypot(hero[1], hero[2])); heroH = float((np.degrees(np.arctan2(hero[2], hero[1])) + 360) % 360)
    # the hero may be small (a 2 % arrow): take each frame's 99.9th-percentile chroma and the best frame, so area does not dilute it
    peak = max(float(np.percentile(np.hypot(q[:, 1], q[:, 2]), 99.9)) for q in per); top = C >= np.percentile(C, 99.9)
    topH = float((np.degrees(np.arctan2(lab[top, 2].mean(), lab[top, 1].mean())) + 360) % 360)
    chrom = C > .07; hb = np.bincount((H[chrom] // 30).astype(int), minlength=12) / len(L); fam = int((hb > .015).sum())
    mud = float(((L > .3) & (L < .68) & (C > .025) & (C < .07)).mean()); topL = float(np.percentile(L, 98))
    dh = abs((topH - heroH + 180) % 360 - 180); why = []
    print(f'frames {len(fs)} | look {a.look} hero {s["hero"][0]} C {heroC:.3f} h {heroH:.0f}')
    print(f'hero chroma  {peak:.3f} = {peak / heroC:.2f}x of the set'); print(f'hero hue     {topH:.0f} deg ({dh:.0f} deg from the set)')
    print(f'families     {fam}'); print(f'mud          {mud * 100:.1f} %'); print(f'top L        {topL:.2f}')
    if peak < .92 * heroC: why.append(f'hero colour went dull ({peak / heroC:.2f}x of the picked set): paint the hero from the set, not a hand-set hex')
    if dh > 20: why.append(f'the most saturated colour is {dh:.0f} deg away from the set hero: another colour leads')
    if fam > 2: why.append(f'{fam} hue families (rule C1: at most 2)')
    if mud > .06: why.append(f'mud {mud * 100:.1f} % (rule C5: under 6 %)')
    if s.get('light') and topL < .94: why.append(f'top L {topL:.2f} (light look needs >= .94)')
    print('PALETTE MATCH: ' + ('PASS' if not why else 'FAIL (' + '; '.join(why) + ')')); sys.exit(1 if why else 0)

if __name__ == '__main__': main()
