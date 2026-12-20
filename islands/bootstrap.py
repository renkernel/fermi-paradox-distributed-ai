"""Part 2 extension. Local crossing and cosmological envelope are separate tests.
Times in Myr for crossings, Gyr for cosmic expansion. Mass in kg. SI energy.
"""
import csv
from math import exp, sqrt, log, asinh, sinh, ceil, log2
import numpy as np
from scipy.integrate import quad
from fleet import HERE, factors, any_hit

C = 299792458
YEAR = 31557600
BUDGET = 1e23
TYPES = 10
HUBBLE_TIME = 3.08567758149e19 / 67.4 / YEAR / 1e9
OM = .315
OL = 1-OM
AGE = 2*HUBBLE_TIME*asinh(sqrt(OL/OM))/(3*sqrt(OL))


def mission(beta, dust=1., shared=.25, power=10., budget=BUDGET,
            payload=100000., spares=100, reserve=20, setup_years=10000):
    """Upper bound on a complete co-located kit, assuming an ideal rendezvous."""
    gamma = 1/sqrt(1-beta**2)
    t = 2.5/beta/gamma
    # Each ship carries one module with its own tools, power and reserve.
    energy_store = power*t*1e6*YEAR/2.46e13
    attrition = 1e-7*t*1e6
    mass = payload + 20000 + spares*100 + energy_store + attrition
    cost = 2*(gamma-1)*mass*C**2
    copies = int(budget/(TYPES*cost))
    a,b = factors(t,.9,spares-reserve,shared)
    b *= exp(-dust*(beta/.1)**2)
    one_type = any_hit(b,copies) if copies else 0.
    any_ship = a*any_hit(b,TYPES*copies) if copies else 0.
    complete = a*one_type**TYPES
    log_p = (log(a)+TYPES*log(one_type))/log(10) if one_type else -np.inf
    # A deterministic import inventory: 20 units, one per 500 years.
    startup = complete if setup_years <= 500*reserve else 0.
    return dict(beta=beta,ship_Myr=t,mass_kg=mass,energy_store_kg=energy_store,
                joules_per_ship=cost,copies_per_type=copies,common_survival=a,
                conditional_ship=b,any_eligible=any_ship,complete_kit=complete,
                startup_ceiling=startup,log10_complete=log_p)


def scale(t):
    return (sqrt(OM/OL)*sinh(1.5*sqrt(OL)*t/HUBBLE_TIME))**(2/3)


def radius(start, end, effective):
    """Comoving radius in Mly for constant speed in the local Hubble frame."""
    if start>=end:
        return 0.
    return 1000*effective*quad(lambda t:1/scale(t),start,end)[0]


def future(effective):
    return 1000*effective*HUBBLE_TIME*quad(lambda u:1/sqrt(OL+OM*u**3),0,1)[0]


def rows():
    for name,kw in [('reference',{}),('low_dust',dict(dust=.1)),
                    ('high_dust',dict(dust=10)),('no_dust',dict(dust=0)),
                    ('independent',dict(shared=0)),('high_power',dict(power=1000)),
                    ('heavy',dict(payload=1000000)),('slow_start',dict(setup_years=20000)),
                    ('more_stock',dict(setup_years=20000,spares=120,reserve=40)),
                    ('larger_budget',dict(budget=10*BUDGET))]:
        for step in range(5,301):
            yield dict(case=name,**mission(step/1000,**kw))


def write(name, data):
    with (HERE/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(data)


def main():
    results=list(rows())
    write('missions.csv',results)
    for name in dict.fromkeys(r['case'] for r in results):
        best=max((r for r in results if r['case']==name),key=lambda r:r['startup_ceiling'])
        print(name, best['beta'] if best['startup_ceiling'] else 'none',best['startup_ceiling'])
    # First launch times include all pre-launch delays. Targets have Hubble flow.
    data=[]
    for past in [.5,1,5,9.3]:
        for speed in [.01,.05,.1,.2]:
            for wait in [0,10,100,500]:
                u=5/(5/speed+wait)
                data.append(dict(first_launch_Gyr_ago=past,beta=speed,wait_Myr=wait,
                                 effective_beta=u,today_Mly=radius(AGE-past,AGE,u),
                                 future_from_today_Mly=future(u)))
    write('reach.csv',data)
    print('Age and light horizon:',AGE,future(1))
    print('Doublings from 1000 to 1 billion tonnes:',ceil(log2(1e9/1000)))

if __name__=='__main__':
    main()
