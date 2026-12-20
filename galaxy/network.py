"""Local triangular network and circular disk geometry. Units are years and ly."""
import math
from functools import lru_cache
import numpy as np


def overlap(r):
    """Area fraction reached by a circular front offset from the disk center."""
    R, d = 50000, 26000
    if r <= R - d:
        return (r / R)**2
    if r >= R + d:
        return 1.
    a = math.acos((d*d + r*r - R*R) / (2*d*r))
    b = math.acos((d*d + R*R - r*r) / (2*d*R))
    return (r*r*a + R*R*b - d*r*math.sin(a)) / (math.pi*R*R)


def radius(q):
    lo, hi = 0., 76000.
    for _ in range(45):
        mid = (lo + hi) / 2
        if overlap(mid) < q:
            lo = mid
        else:
            hi = mid
    return hi


@lru_cache(None)
def grid(L):
    width = 2*L + 1
    x, y = np.mgrid[-L:L+1, -L:L+1]
    r = np.sqrt(x*x + y*y + x*y).ravel()
    ring = np.flatnonzero((r >= .45*L) & (r <= .80*L))
    return width, r, np.array([1, -1, width, -width, width-1, 1-width]), ring


def wave(L, seed, key, v):
    """Return reached fraction and speed for a standard 100-year setup."""
    n, families, life, floor, common = key
    assert n % families == 0
    w, r, delta, ring = grid(L)
    rng = np.random.default_rng(seed)
    reached = np.zeros(w*w, dtype=bool)
    reached[w*w//2] = True
    # All six directions share the same campaign and design outcomes.
    count = rng.binomial(families, .80, w*w)
    count[rng.random(w*w) < common] = 0
    p = (1-floor) * math.exp(-10/v/life)
    copies = np.arange(families+1) * (n//families)
    probs = -np.expm1(copies * math.log1p(-p))
    links = rng.random((w*w, 6)) < probs[count, None]
    edges = links.reshape(w, w, 6)
    edges[[0, -1], :] = False
    edges[:, [0, -1]] = False
    steps = np.zeros(w*w, np.int32)
    front = np.array([w*w//2])
    generation = 0
    while len(front):
        generation += 1
        adjacent = front[:, None] + delta
        candidates = adjacent[links[front]]
        front = np.unique(candidates[~reached[candidates]])
        reached[front] = True
        steps[front] = generation
    active = ring[reached[ring]]
    if not len(active):
        return 0., 0.
    progress = 10 * np.mean(r[active] / steps[active])
    return len(active)/len(ring), progress/(100 + 10/v)
