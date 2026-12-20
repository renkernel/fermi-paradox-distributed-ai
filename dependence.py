"""Common and independent design clocks for the 709-site experiment."""
import csv
import numpy as np
from simulate import field, run, CASES, HERE, TRIALS


def compare(seed):
    world = field(seed)
    independent = world[-1]
    same = np.random.default_rng(10000 + seed).exponential(size=8)
    for fraction in [0, .5, .9, .99, 1]:
        # The faster of two exponential clocks has the sum of their rates.
        # Each clock starts at local arrival. Each lab's marginal law is unchanged.
        if fraction == 0:
            clocks = independent
        elif fraction == 1:
            clocks = np.broadcast_to(same, independent.shape)
        else:
            clocks = np.minimum(same / fraction, independent / (1 - fraction))
        sample = (*world[:-1], clocks)
        home, shared = [np.sort(run(sample, m, CASES['main']))[638]
                        for m in ('home', 'shared')]
        if fraction == 1:
            assert np.isclose(home, shared)
        yield seed, fraction, home, shared, 100 * (1 - shared / home)


if __name__ == '__main__':
    rows = [row for seed in range(TRIALS) for row in compare(seed)]
    with (HERE / 'dependence.csv').open('w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['seed', 'common_rate_share', 'home', 'shared', 'saving_pct'])
        writer.writerows(rows)
    for share in sorted({r[1] for r in rows}):
        print(share, np.median([r[2:] for r in rows if r[1] == share], axis=0))
