"""Alternative calculations for arrival probabilities and cosmic distances."""
import csv
from math import exp, factorial, isclose, log, sqrt
import numpy as np
from scipy.integrate import quad
from bootstrap import AGE, HERE, HUBBLE_TIME, OM, OL, mission, scale, future, radius, rows

def check():
    rng=np.random.default_rng(91210)
    campaigns=200000
    for beta in [.03,.05,.098,.10,.15,.2]:
        r=mission(beta)
        t=2.5*sqrt(1-beta**2)/beta
        # Direct finite Poisson sum instead of the model's Poisson CDF.
        p=exp(-.075*t-(beta/.1)**2-.9*t)*sum((.9*t)**j/factorial(j) for j in range(81))
        assert isclose(p,r['conditional_ship'],rel_tol=1e-11)
        survives=rng.random(campaigns)<exp(-.025*t)
        delivered=rng.binomial(r['copies_per_type'],p,(campaigns,10))>0
        print(beta,end=' ')
        for field,event in [('any_eligible',delivered.any(axis=1)),('complete_kit',delivered.all(axis=1))]:
            measured=(event&survives).mean()
            expected=r[field]
            print(round(measured,6),end=' ')
            assert abs(measured-expected)<6*sqrt(expected*(1-expected)/campaigns)+5/campaigns
        print()
    assert mission(.1,setup_years=10001)['startup_ceiling']==0
    assert mission(.1,setup_years=20000,spares=120,reserve=40)['startup_ceiling']>0
    assert mission(.1,budget=1)['any_eligible']==0
    assert isclose(scale(AGE),1)
    assert isclose(future(1),radius(AGE,600,1),rel_tol=1e-10)
    with (HERE/'reach.csv').open() as f:
        data=list(csv.DictReader(f))
        assert len(data)==64
        for row in data:
            past,beta,delay,u,d,h=map(float,row.values())
            z=1/scale(AGE-past)-1
            independent=1000*HUBBLE_TIME*u*quad(lambda x:1/sqrt(OM*(1+x)**3+OL),0,z)[0]
            assert isclose(d,independent) and isclose(h,future(u))
            assert isclose(u,beta/(1+beta*delay/5))
    with (HERE/'missions.csv').open() as f:
        data=list(csv.DictReader(f))
        assert len(data)==2960
        for line,r in zip(data,rows(),strict=True):
            assert all(str(v)==line[k] for k,v in r.items())
            assert 0<=r['startup_ceiling']<=r['complete_kit']<=r['any_eligible']<=1
    print('All checks passed.')

if __name__=='__main__':
    check()
