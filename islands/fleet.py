"""Islands of Intelligence. Time in million years, distance in million light-years.
Run python fleet.py to regenerate both data files. No network access needed.
"""
import csv
from pathlib import Path
from math import exp, expm1, log1p, sqrt
import numpy as np
from scipy.stats import poisson
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
TRIALS = 100_000
SEED = 271828
FLEET = 10**12


def any_hit(p, n):
    """Probability of >=1 success in n independent attempts, stable for tiny p."""
    if p == 1:
        return 1.0
    return -expm1(n * log1p(-p))


def factors(t, repair, stock, share, rate=1.0):
    """Family survival and conditional individual survival by Poisson thinning."""
    fatal = t * rate * (1-repair)
    supply = 1.0 if stock is None else poisson.cdf(stock, t*rate*repair)
    return exp(-fatal*share), exp(-fatal*(1-share))*supply


def success(t, n, families, repair, stock, share, rate=1.0):
    assert 1 <= families <= n and n % families == 0
    a, b = factors(t, repair, stock, share, rate)
    return any_hit(a*any_hit(b, n//families), families)


def simulate(rng, t, n, families, repair, stock, share):
    # First count surviving families. Only then sample surviving craft.
    # A binomial draw replaces up to 10^12 Bernoulli trials without rounding
    # the individual survival probability to an integer number of survivors.
    a, b = factors(t, repair, stock, share)
    live = rng.binomial(families, a, TRIALS)
    survivors = rng.binomial(live*(n//families), b)
    return int(np.count_nonzero(survivors))


def run():
    rng = np.random.default_rng(SEED)
    with (HERE/'campaigns.csv').open('w',newline='') as file:
        w = csv.writer(file,lineterminator='\n')
        w.writerow(['Myr','probes','families','repair_probability','repair_limit',
                    'shared_fraction_of_fatal','p_one','p_campaign','successes','trials'])
        for t in (.01, 25, 250, 500):
            for n in (1, 10**6, 10**9, FLEET):
                for g in (1, 10, 100, 1000, 10**6):
                    if g > n:
                        continue
                    for q,k in [(0,0),(.9,100),(.9,200),(.9,225),(.9,250),
                                (.9,None),(.95,None),(.99,None)]:
                        for f in (0,.05,.25,.5):
                            p = success(t,n,g,q,k,f)
                            wins = simulate(rng,t,n,g,q,k,f)
                            one = success(t,1,1,q,k,f)
                            assert abs(wins-p*TRIALS) <= 7*sqrt(TRIALS*p*(1-p))+5
                            w.writerow([t,n,g,q,k if k is not None else 'unlimited',f,one,p,wins,TRIALS])
    with (HERE/'ranges.csv').open('w',newline='') as file:
        w = csv.writer(file,lineterminator='\n')
        w.writerow(['probes','families','repair_probability','shared_fraction_of_fatal',
                    'faults_per_Myr','T50_Myr','D50_Mly_at_0.01c'])
        for n in (1,10**3,10**6,10**9,FLEET):
            for g,f in [(1,0),(1,.25),(1000,.25)]:
                if g>n:
                    continue
                for q in (0,.9,.99):
                    for rate in (.1,1,10):
                        t = brentq(lambda t: success(t,n,g,q,None,f,rate)-.5,0,1e6)
                        w.writerow([n,g,q,f,rate,t,.01*t])


if __name__ == '__main__':
    run()
