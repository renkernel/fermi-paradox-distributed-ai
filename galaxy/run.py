"""Run with Python 3.11+, NumPy. No external data."""
from network import wave, overlap, radius
from pathlib import Path
import gzip, os
import math,csv,numpy as np
from multiprocessing import Pool
from functools import lru_cache
from typing import NamedTuple


class Case(NamedTuple):
    n:int=100 # per neighbor
    power:float=1 # TW net for fleet
    rate:float=1000 # tonnes/year
    mass:float=100 # tonnes
    eta:float=.30
    families:int=10
    lifetime:int=1000
    boot:float=100
    floor:float=.50
    common:float=.10
    engine:str='share'
    growth:float=0 # optional capacity doubling time, years, capped at 100x
    free:bool=False
    concurrent:bool=False
    def key(self):
        return (self.n,self.families,self.lifetime,self.floor,self.common)


scenarios = {
    'legacy': Case(free=True),
    'reference': Case(),
    'no_upgrade': Case(engine='fixed'),
    'mature': Case(engine='mature'),
    'concurrent': Case(concurrent=True),
    'growing_capacity': Case(growth=20),
    'lower_efficiency': Case(eta=0.1),
    'slow_boot': Case(boot=1000),
    'fast_boot': Case(boot=10),
    'single_design': Case(families=1),
    'weak_repair': Case(lifetime=200),
    'high_common': Case(common=0.6),
    'million_high_common': Case(common=0.6, n=1000000, families=100),
    'million': Case(n=1000000, families=100),
    'floor9999_million': Case(n=1000000, families=100, floor=0.9999),
}
for n in [1, 2, 3, 4, 5, 6, 8, 10, 20, 30, 50, 100, 200, 1000]:
    for power in [0.1, 1, 10]:
        scenarios[f'n{n}_p{power}'] = Case(n=n, families=min(10, n), power=power)
for mass in [10, 100, 1000]:
    for rate in [100, 1000, 10000]:
        scenarios[f'm{mass}_r{rate}'] = Case(mass=mass, rate=rate)
for power in [0.1, 1, 10]:
    for mode in ['fixed', 'share']:
        scenarios[f'power{power}_{mode}'] = Case(power=power, engine=mode)
for rate in [10, 100, 1000, 10000]:
    scenarios[f'factory{rate}'] = Case(rate=rate, power=10)
for lifetime in [200, 300, 500, 1000, 10000]:
    scenarios[f'repair{lifetime}'] = Case(n=10, lifetime=lifetime)


def elapsed(work, g):
    """Integrate exponential growth until installed capacity reaches 100 times baseline."""
    if not g:
        return work
    k = math.log(2) / g
    if work <= 99 / k:
        return math.log1p(k * work) / k
    return math.log(100) / k + (work - 99 / k) / 100

@lru_cache(None)
def cost(case, v):
    """Return campaign joules, collection time, build time and prelaunch delay."""
    kg = case.mass * 1000 * 6 * case.n
    gamma_minus_one = v * v / (math.sqrt(1 - v * v) * (1 + math.sqrt(1 - v * v)))
    joules = kg * (2 * gamma_minus_one * 299792458 ** 2 / case.eta + 200000000.0)
    yr = elapsed(joules / (case.power * 1000000000000.0 * 31557600), case.growth)
    fab = elapsed(kg / (1000 * case.rate), case.growth)
    delay = case.boot + max(yr, fab)
    if case.concurrent:
        delay = max(case.boot, yr, fab)
    if case.free:
        delay = case.boot
    return (joules, yr, fab, delay)

def draw(job):
    key, L, seed = job
    return ((key, L, seed), (*wave(L, seed, key, 0.01), *wave(L, seed, key, 0.03)))

def projection(case, draws):
    """Rescale local speeds for the fleet budget. Leave early gaps unfilled."""
    a, b, c, d = draws
    b *= 1100 / (1000 + cost(case, 0.01)[-1])
    d *= (100 + 10 / 0.03) / (10 / 0.03 + cost(case, 0.03)[-1])
    t = math.inf
    if case.engine == 'mature':
        if c >= 0.9:
            t = radius(0.9 / c) / d
    elif b > 0:
        switch = 1000000.0 / (1 - b) if case.engine == 'share' else math.inf
        if a >= 0.9 and radius(0.9 / a) / b <= switch:
            t = radius(0.9 / a) / b
        elif d > 0 and math.isfinite(switch):
            r = b * switch
            inside = overlap(r)
            need = inside + (0.9 - a * inside) / c
            if need <= 1:
                t = switch + (radius(need) - r) / d
    return (a, b, c, d, t / 1000000.0)

def main():
    os.chdir(Path(__file__).resolve().parent)
    cases = [(name, 90, 300) for name in scenarios] + [(name, 180, 100) for name in ['reference', 'n10_p1', 'n5_p1']]
    keys = list(dict.fromkeys(((scenarios[name].key(), L, i) for name, L, N in cases for i in range(N))))
    with Pool(5) as pool:
        samples = dict(pool.map(draw, keys, chunksize=8))
    print(len(keys), 'unique paired draws')
    with open('summary.csv', 'w') as out, open('trials.csv', 'w') as raw, open('inputs.csv', 'w') as params:
        summary = csv.writer(out, lineterminator="\n")
        trials = csv.writer(raw, lineterminator="\n")
        inputs = csv.writer(params, lineterminator="\n")
        inputs.writerow(['scenario', *Case._fields, 'J_early', 'energy_yr_early', 'fab_yr', 'delay_yr_early', 'J_late', 'energy_yr_late', 'fab_yr_late', 'delay_yr_late'])
        for name, c in scenarios.items():
            inputs.writerow([name, *c, *cost(c, 0.01), *cost(c, 0.03)])
        summary.writerow('scenario L runs successes p10_Myr median_Myr p90_Myr'.split())
        trials.writerow('scenario L seed early_fraction early_speed_c late_fraction late_speed_c T90_Myr'.split())
        for name, L, N in cases:
            c = scenarios[name]
            times = []
            for seed in range(N):
                result = projection(c, samples[c.key(), L, seed])
                trials.writerow([name, L, seed, *result])
                if math.isfinite(result[-1]):
                    times.append(result[-1])
            q = np.percentile(times, [10, 50, 90]).round(5) if times else [''] * 3
            row = [name, L, N, len(times), *q]
            summary.writerow(row)
            print(*row, flush=True)
    with open('trials.csv.gz', 'wb') as file:
        with gzip.GzipFile(filename='', fileobj=file, mode='wb', mtime=0) as stream:
            stream.write(Path('trials.csv').read_bytes())
if __name__ == '__main__':
    main()
