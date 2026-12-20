"""Independent checks and fixed-speed sensitivity. Run after simulate.py."""
import csv
import numpy as np
from scipy.sparse.csgraph import dijkstra
from simulate import HERE, TRIALS, MODES, CASES, field, run

def fixed(world, speed, setup=1000):
    _, dist, _, _ = world
    edges = np.where((dist>0)&(dist<=165), setup + dist/speed, 0.)
    return dijkstra(edges, indices=len(dist)//2)

def check():
    # Three sites on a line. Home's engine design arrives before a launch,
    # then just after it. A launch must never benefit retroactively.
    x, _, _, z = field(0,1)
    x = np.array([[-100.,0.],[0.,0.],[100.,0.]])
    d = np.abs(x[:,0,None]-x[:,0])
    z = np.full((3,8),10.)
    w = x,d,[[1],[0,2],[1]],z
    assert run(w,'fixed',CASES['main'])[0] == 11000
    for t in [999,1001]:
        z[1,0] = t/300000
        expected = 1000+10000/(3**.25 if t<1000 else 1)
        assert np.isclose(run(w,'shared',CASES['main'])[0],expected)
    # A lab at another site reports while its peer builds.
    # Only light can deliver the design in time for the second hop.
    x = np.array([[-100.,0.],[-200.,0.],[0.,0.],[100.,0.],[200.,0.]])
    d = np.abs(x[:,0,None]-x[:,0])
    z = np.full((5,8),10.)
    w = x,d,[[1],[0],[0,3],[4],[]],z
    z[0,0] = 500/300000
    assert run(w,'shared',CASES['main'])[4] < 22000
    assert run(w,'courier',CASES['main'])[4] == 22000
    with open(HERE/'trials.csv') as f:
        table = {(int(r['seed']),r['case'],r['mode']):float(r['t90'])
                 for r in csv.DictReader(f)}
    values = []
    for seed in range(TRIALS):
        w = field(seed)
        t = fixed(w,.01)
        assert np.allclose(run(w,'fixed',CASES['main']),t)
        assert np.allclose(run(w,'ceiling',CASES['main']),fixed(w,.03,500))
        assert all(table[seed,'no_gains',m] == table[seed,'main','fixed'] for m in MODES)
        if seed < 3:
            for m in MODES:
                assert np.sort(run(w,m,CASES['main']))[638] == table[seed,'main',m]
        values.append([np.sort(fixed(w,v))[638] for v in [.01,.02,.03,.1]])
    print('Median T90 for .01, .02, .03, .10c:',np.median(values,axis=0))
    print('All checks passed.')

if __name__ == '__main__':
    check()
