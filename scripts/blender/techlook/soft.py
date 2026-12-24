"upholstery: woven cloth, piping along the seams and cushions that bulge a little"
import math, numpy as np
from lib import mat, N
from sdf import rbox

def woven(name, col, dark, threads=13.):
    "a plain weave seen from any side: threads per desk unit, two tones of yarn, a little unevenness, soft fuzz at the edges"
    m = mat(name, col, .92, sheen=.45); k = N(m); co = k.n('ShaderNodeTexCoord').outputs['Object']; x = k.n('ShaderNodeSeparateXYZ', {'Vector': co}).outputs
    nr = k.n('ShaderNodeSeparateXYZ', {'Vector': k.n('ShaderNodeTexCoord').outputs['Normal']}).outputs; f = 2 * math.pi * threads
    wob = k.n('ShaderNodeTexNoise', {'Vector': co, 'Scale': 3.2, 'Detail': 3.}).outputs[0]; s = [k.math('SINE', k.math('ADD', k.math('MULTIPLY', c, f), k.math('MULTIPLY', wob, 2.4))) for c in x]
    w = [k.math('POWER', k.math('ABSOLUTE', n), 4.) for n in nr]; tot = k.math('ADD', k.math('ADD', w[0], w[1]), w[2])
    pair = lambda a, b: k.math('MULTIPLY', s[a], s[b]); mixd = k.math('ADD', k.math('ADD', k.math('MULTIPLY', pair(1, 2), w[0]), k.math('MULTIPLY', pair(0, 2), w[1])), k.math('MULTIPLY', pair(0, 1), w[2]))
    h = k.math('ADD', k.math('MULTIPLY', k.math('DIVIDE', mixd, tot), .5), .5); slub = k.n('ShaderNodeTexNoise', {'Vector': co, 'Scale': 38., 'Detail': 2.}).outputs[0]
    tone = k.math('ADD', k.math('MULTIPLY', h, .62), k.math('MULTIPLY', slub, .5)); k.l(k.ramp(tone, [(.18, dark), (.80, col)]), k.b.inputs['Base Color'])
    k.bump(k.math('ADD', h, k.math('MULTIPLY', slub, .6)), .55, .016); return m

def cushion(c, h, r, puff=(0, 0, 0)):
    "a rounded block whose faces bulge: puff = how far along x, y, z"
    f = rbox(c, h, r); c = np.array(c, float); h = np.array(h, float)
    def g(p):
        q = np.clip(1 - ((p - c) / h) ** 2, 0, 1); d = f(p)
        for i, a in enumerate(puff):
            if a: j, l = [n for n in range(3) if n != i]; d = d - a * (q[:, j] * q[:, l]) ** .75
        return d
    return g

def loop(c, half, r, plane, n=10):
    "corner points of a rounded rectangle, for a line of piping; plane = the two axes it lies in"
    P = []; a, b = plane; hx, hy = half
    for cx, cy, s in ((hx - r, hy - r, 0), (-hx + r, hy - r, 90), (-hx + r, -hy + r, 180), (hx - r, -hy + r, 270)):
        for i in range(n + 1): t = math.radians(s + 90 * i / n); p = list(c); p[a] += cx + r * math.cos(t); p[b] += cy + r * math.sin(t); P.append(tuple(p))
    return P + [P[0], P[1]]
