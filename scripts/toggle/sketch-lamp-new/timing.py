"""film time -> the time each moment had in the first cut (20.2 s). The finished lamp comes first, the drawing runs faster, the logo leaves sooner."""
import numpy as np
from scipy.interpolate import PchipInterpolator
CUT=1.5; DUR=16.6; OFF=(1.38,16.2)
K=[(1.5,.05),(2.3,1.35),(3.3,2.95),(3.85,3.75),(4.35,4.35),(5.2,5.35),(6.05,6.35),(7.2,7.75),(8.0,8.7),(8.75,9.55),(9.35,10.45),(9.75,10.9),(10.65,11.85),(11.75,13.15),(12.45,14.1),(13.05,14.85),(13.95,15.95),(14.25,16.3),(15.25,17.5),(16.6,18.9)]
_f=PchipInterpolator(*zip(*K)); _g=PchipInterpolator([b for a,b in K],[a for a,b in K])
def old(T): return min(14.88+T,16.) if T<CUT else float(_f(T))      # the lamp is switched on 0.12 s in
def new(t): return float(_g(t))
