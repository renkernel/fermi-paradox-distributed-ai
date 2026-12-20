# How long to reach 90% of a model Milky Way with limited launch resources?

From the repository root, install the pinned requirements, then run `python galaxy/run.py`, `python galaxy/check.py` and `python galaxy/figures.py`. The local branching model lives in [network.py](network.py). Inputs are hypothetical engineering choices, not empirical estimates.

## Files

* inputs.csv lists scenarios, early and late campaign energy (J), energy collection, fabrication and total prelaunch years. Legacy ignores the two resource constraints. Duplicate parameter combinations are intentional for comparisons.
* [trials.csv.gz](trials.csv.gz) records each scenario, grid radius parameter L, seed, local reachable fractions and speeds (fraction of light speed) at each engine setting, and projected time to 90% of disk area in million years. inf denotes failure to reach the target.
* summary.csv gives success counts and 10th, 50th and 90th percentiles among successes. The spread represents seed variation only. Blank percentiles mean zero successes. Rows with L=180 use 100 seeds to check spatial scale. L=90 uses 300. Scenarios with the same reliability parameters reuse simulated paths. The 7,500 distinct patch pairs (two speeds each) are not independent galaxy simulations.

## Campaign costs

Each occupied site has one launch opportunity to six neighbors. Standard campaigns send n=100 complete probes per neighbor, M=6 n mass tonnes. A 100-year setup brings net fleet power P=1 TW and throughput Q=1,000 tonnes/year online. All campaigns pay for all six directions, including duplicates. Energy collection and fabrication run in parallel after setup. No partial launches. The generation time is

    boot + max(M/Q, E/(P * 1e12 * 31557600)) + 10/v years
    E = 1000 M [2 (gamma(v) - 1) c² / eta + 2e8] joules

v is cruise speed in units of c, gamma the Lorentz factor and c in m/s. The two kinetic-energy allowances cover acceleration and braking with assumed aggregate efficiency 30%. Fabrication uses an assumed 200 MJ/kg. This is an energy budget, not a propulsion design. No explicit reaction mass, storage loss, launch duration, mass penalty for carrying braking energy or cost of establishing the initial power station. Each site sustains its capacity indefinitely. Lower mass is assumed to retain full capabilities. Each is optimistic.

The concurrent variant starts at full capacity during setup. The growth variant doubles both net capacities every 20 years after setup, capped at 100 times the starting values. It assumes capacity expansion has already paid for itself out of other resources. No degradation in long waits. Extreme delays on the order of galactic lifetimes are accounting stress tests only.

## Reliability and spatial extrapolation

On each triangular lattice the origin is active. Each reached site has a 10% risk of losing the entire outgoing campaign. Otherwise each of ten design families has a 20% risk of loss across all directions at that site. For n below ten, use n families. Defects are redrawn by site. Surviving families have equal probe counts. Each probe independently succeeds with probability (1-floor) exp[-(10/v)/lifetime], where floor=0.5 and lifetime=1,000 years after repair. Repair is represented by that residual hazard, not by individual spare parts. No reliability penalty for the faster engine beyond energy. Shared defects across all generations are not included here.

The breadth-first search finds reached sites and radial progress per generation within a ring at 405–720 light-years on a 181 by 181 patch. The larger check doubles the distances. Since every site has the same generation time for a given technology, resource costs rescale speeds exactly within a fixed regime. Fit a circular front with the measured mean speed and reached fraction. Clip to a uniform 50,000 light-year radius disk starting 26,000 light-years off center using circle overlap. This projects coverage of geographic area represented by successfully seeded sites, not star counts. The early front travels at b in units of c. A signal leaving home at year one million catches the front at 1e6/(1-b). Then switch from 1% to 3% c in the projection, keeping earlier gaps. No restarting stalled campaigns or step-by-step treatment of fleets under construction at the transition. Fixed holds 1% c. Mature uses 3% c immediately.

Static geography, no long-range barriers, no alternate launch schedules or retries. Strongly delayed cases may violate the continuous-front approximation. The 90.3% observed reference success is driven mainly by the one-shot risk at the origin. With unlimited waiting and no deadline, changes in power alone affect speed rather than single-regime success. The code checks the legacy baseline and verifies projected disk fractions for all finite results.
