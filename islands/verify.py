"""Independent numerical checks, including event-level trials on small fleets."""
import csv
from math import isclose, exp, log, factorial, sqrt
import numpy as np
from fleet import success, HERE, FLEET

def event_test():
    # 3 designs x 4 ships. Directly sample common losses, independent fault
    # counts and outcomes, without the closed form or campaign simulator.
    rng = np.random.default_rng(161803)
    trials = 80000
    for t,q,k,f in [(2,0,0,0),(5,.8,3,.5),(6,.9,6,.9),(10,.75,None,.25)]:
        lost = rng.exponential(1, (trials,3,1)) < t*(1-q)*f
        rate = 1 - (1-q)*f
        faults = rng.poisson(t*rate, (trials,3,4))
        repaired = rng.binomial(faults, q/rate)
        ok = (~lost) & (repaired == faults)
        if k is not None:
            ok &= repaired <= k
        observed = np.mean(ok.any(axis=(1,2)))
        p = success(t,12,3,q,k,f)
        assert abs(observed-p) < 6*sqrt(p*(1-p)/trials)
        print('Event-level and exact:',round(observed,5),round(p,5))

def check():
    for t in (0,.01,2,25,250):
        for q in (0,.9,1):
            for f in (0,.25,1):
                assert isclose(success(t,1,1,q,None,f),exp(-t*(1-q)))
                for k in (0,2,12):
                    # Sum over the original Poisson count with j successful repairs.
                    exact = exp(-t)*sum((q*t)**j/factorial(j) for j in range(k+1))
                    assert isclose(success(t,1,1,q,k,f),exact,abs_tol=1e-105)
                assert isclose(success(t,FLEET,1,q,None,1),exp(-t*(1-q)))
                assert isclose(success(t,1000,1000,q,None,f),success(t,1000,1,q,None,0))
    assert isclose(success(250,FLEET,1,0,0,0),FLEET*exp(-250))
    with (HERE/'campaigns.csv').open() as file:
        rows = list(csv.reader(file))[1:]
        assert len(rows)==2048 and len({tuple(r[:6]) for r in rows})==2048
        for t,n,g,q,k,f,one,p,w,m in rows:
            args = float(q),None if k=='unlimited' else int(k),float(f)
            assert float(p)==success(float(t),int(n),int(g),*args)
            assert float(one)==success(float(t),1,1,*args)
            assert abs(int(w)-float(p)*int(m)) <= 7*sqrt(int(m)*float(p)*(1-float(p)))+5
    with (HERE/'ranges.csv').open() as file:
        for n,g,q,f,rate,t,d in list(csv.reader(file))[1:]:
            assert abs(success(float(t),int(n),int(g),float(q),None,float(f),float(rate))-.5)<1e-8
            assert isclose(float(d),.01*float(t))
    event_test()
    print('Checks passed.')

if __name__ == '__main__':
    check()
