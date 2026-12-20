"""Recompute campaign costs, compare geometry with quadrature and audit every summary."""
import csv
import gzip
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.integrate import quad

from run import Case, cost, scenarios
from network import overlap, radius, wave

ROOT = Path(__file__).resolve().parent
for v in [.01, .03]:
    energy, years, fab, delay = cost(Case(), v)
    expected = 6e7 * (2 * (1/math.sqrt(1-v*v)-1) * 299792458**2 / .3 + 2e8)
    assert math.isclose(energy, expected, rel_tol=1e-10)
    assert fab == 60 and delay == 100 + max(years, fab)
    assert wave(20, 42, Case(common=1).key(), v) == (0., 0.)
    assert wave(20, 42, Case(floor=1).key(), v) == (0., 0.)

# Integrate vertical disk slices independently of the circle-lens formula.
for r in [10000, 35000, 50000, radius(.9), 75000]:
    def height(x):
        return 2*math.sqrt(max(0, min(50000**2-x*x, r*r-(x-26000)**2)))
    area = quad(height, max(-50000, 26000-r), min(50000, 26000+r),
                points=[(50000**2 + 26000**2 - r*r)/52000])[0]
    assert abs(overlap(r) - area/(math.pi*50000**2)) < 1e-7

groups = defaultdict(dict)
with gzip.open(ROOT / 'trials.csv.gz', 'rt') as f:
    for row in csv.DictReader(f):
        t = float(row['T90_Myr'])
        name = row['scenario']
        group = groups[name, row['L']]
        assert row['seed'] not in group
        group[row['seed']] = t
        assert t > 0
        if math.isinf(t):
            continue
        a, b, c, d = [float(row[k]) for k in
                      ['early_fraction','early_speed_c','late_fraction','late_speed_c']]
        mode = scenarios[name].engine
        switch = {'share': 1e6/(1-b), 'fixed': math.inf, 'mature': 0}[mode]
        r1 = min(switch, t*1e6) * b
        r2 = r1 + max(0, t*1e6-switch) * d
        assert abs(a*overlap(r1) + c*(overlap(r2)-overlap(r1)) - .90) < 1e-8

assert sum(map(len, groups.values())) == 24600
with (ROOT / 'summary.csv').open() as f:
    for row in csv.DictReader(f):
        values = groups.pop((row['scenario'], row['L']))
        times = [t for t in values.values() if math.isfinite(t)]
        assert len(values) == int(row['runs']) and len(times) == int(row['successes'])
        if times:
            reported = [float(row[k]) for k in ['p10_Myr','median_Myr','p90_Myr']]
            assert np.allclose(np.percentile(times, [10,50,90]), reported, rtol=0, atol=.0000051)
        if row['scenario'] == 'legacy':
            assert len(times) == 271 and abs(np.median(times)-3.7244) < .0001
assert not groups
print('Campaign, geometry, projection and summary checks passed.')
