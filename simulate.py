"""A race between blueprints and ships. Units: light-years and years (c=1)."""
import csv
from heapq import heappush, heappop
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist

HERE = Path(__file__).resolve().parent
MODES = ('fixed', 'home', 'inherited', 'courier', 'relay', 'shared', 'ceiling')
# Mean discovery time per module per lab, fastest ship, minimum setup, adoption lag.
CASES = {
    'main': (300000, .03, 500, 0),
    'rare': (3000000, .03, 500, 0),
    'frequent': (30000, .03, 500, 0),
    'factory_only': (300000, .01, 500, 0),
    'modest': (300000, .012, 900, 0),
    'slow_adoption': (300000, .03, 500, 30000),
    'no_gains': (300000, .01, 1000, 0),
}
N = 8
TRIALS = 100


def field(seed, radius=15):
    # A perturbed grid of potential industrial sites, not a stellar catalogue.
    rng = np.random.default_rng(seed)
    p = np.array([(x, y) for x in range(-radius, radius + 1)
                  for y in range(-radius, radius + 1) if x*x+y*y <= radius**2])
    home = len(p)//2
    assert not p[home].any()
    xy = 100*p + rng.uniform(-15, 15, p.shape)
    xy[home] = 0
    dist = cdist(xy, xy)
    links = [np.flatnonzero((row > 0) & (row <= 165)) for row in dist]
    clocks = rng.exponential(size=(len(p), N))
    return xy, dist, links, clocks


def run(world, mode, case):
    """First arrival builds once. Tied arrivals use the heap's index order."""
    xy, dist, links, clocks = world
    mean, vmax, floor, lag = case
    n = len(xy)
    home = n//2
    reached = np.full(n, np.inf)
    messages = np.full((n, N), np.inf)
    queue = [(0., 0, home, 0)]
    speed = np.geomspace(.01, vmax, N//2 + 1)
    setup = np.geomspace(1000., floor, N//2 + 1)
    while queue:
        t, stage, i, cargo = heappop(queue)
        if stage == 1:
            # Launch after all earlier arrivals and same-time arrivals.
            have = messages[i] <= t
            v = speed[np.count_nonzero(have[:N//2])]
            payload = sum(1 << int(k) for k in np.flatnonzero(have)) if mode == 'inherited' else 0
            for j in links[i]:
                if np.isinf(reached[j]):
                    heappush(queue, (t + dist[i,j]/v, 0, int(j), payload))
            continue
        if np.isfinite(reached[i]):
            continue
        reached[i] = t
        # Clocks for all modules run independently, including redundant work.
        if (mode == 'home' and i == home) or mode in ('shared', 'relay', 'courier'):
            ready = t + mean*clocks[i] + lag
            delay = dist[i] if mode != 'relay' else dist[i, home] + dist[home]
            if mode == 'courier':
                delay = dist[i]/.01
            # Skip broadcasts already dominated everywhere by earlier designs.
            for k in np.flatnonzero(ready < messages[i]):
                np.minimum(messages[:, k], ready[k]+delay, out=messages[:, k])
            if mode == 'relay':
                # Local use never needs a return trip.
                messages[i] = np.minimum(messages[i], ready)
        if mode == 'inherited':
            messages[i] = t + mean*clocks[i] + lag
            for k in range(N):
                if cargo & (1 << k):
                    messages[i, k] = t
        if mode == 'ceiling':
            messages[i] = t
        build = setup[np.count_nonzero(messages[i, N//2:] <= t)]
        heappush(queue, (t + build, 1, i, 0))
    assert np.isfinite(reached).all()
    return reached


def trial(seed):
    world = field(seed)
    rows = []
    for case, params in CASES.items():
        for mode in MODES:
            times = run(world, mode, params)
            rows.append((seed, case, mode, *np.sort(times)[np.ceil(
                np.array([.5, .9, 1])*len(times)).astype(int)-1]))
    return rows


if __name__ == '__main__':
    with Pool(4) as pool:
        data = pool.map(trial, range(TRIALS))
    with (HERE/'trials.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(('seed','case','mode','t50','t90','t100'))
        for block in data:
            writer.writerows(block)
