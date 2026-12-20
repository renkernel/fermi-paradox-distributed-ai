# Can blueprints outrun starships?

*Distributed AI, self-replicating probes and the Fermi paradox*

[Read the illustrated article](https://renkernel.github.io/fermi-paradox-distributed-ai/) · [Citation](CITATION.cff) · December 19, 2026 · renkernel

**Continue with [Part 2 · Islands of Intelligence](https://renkernel.github.io/fermi-paradox-distributed-ai/islands/)** — [Simulation and data](islands/)

How quickly could self-replicating spacecraft (von Neumann probes) explore nearby star systems if each new settlement could share its discoveries? This Python simulation compares seven strategies for interstellar expansion.

A starship leaves for a system 100 light-years away at 1% of light speed. Halfway through the trip, a lab back home invents a better engine. If the lab broadcasts the plans immediately, the plans can reach the destination **4,900 years before the ship**. A repeated signal could still be there for the crewless factory to pick up when it arrives.

Now give every new factory a research lab. How much sooner could the next generation of probes reach distant stars?

I tested that question on 100 simulated networks. In the main scenario, sharing discoveries at light speed cut the median time to reach 90% of sites from **160,913 to 77,433 years**. The result depends heavily on what the labs can invent. Give a fixed fleet the best engine from day one and it wins in **62,049 years**, even with the original slow factories.

![At 80,000 years, fixed probes have reached 22% of the first simulated disk and probes sharing research have reached 86%.](spread.svg)

*One run, selected by seed number 0. Each dot represents a potential factory site. The two disks use identical coordinates.*

## Where the time goes

[Martin Barlow's 2012 proposal](https://arxiv.org/pdf/1206.0953) already included interstellar factories, a communications network and system upgrades. Section 2.1 gives a useful benchmark. If each hop spans distance d, the ship cruises at speed v and the new factory takes T years to launch its successors, the speed of a straight line of expansion is

**front speed = d / (T + d/v)**

At Barlow's example values of 100 light-years, 0.01c and 1,000 years, a hop takes 11,000 years. The front advances at 0.00909c. Even an instantaneous factory would save only 9.1% of the time. Halving construction time saves 4.5%. Most of the waiting happens in flight.

That arithmetic motivated the experiment. A lab that can shave another century off construction has modest leverage. An engine design that cuts thousands of years from every subsequent trip can change the outcome across many branches at once.

## Who gets the blueprints?

I made seven versions of the same experiment. Each starts with one site at the center. The clock stops for the primary comparison when the 639th of 709 sites receives its first probe. The simulation keeps running to record full coverage.

![Median coverage times for all seven strategies, with 5th to 95th percentile ranges.](times.svg)

| Strategy | How a design travels | Median years to 90% |
|---|---|---:|
| Fixed designs | No research | 160,913 |
| Home lab only | One lab broadcasts to all sites at c | 130,567 |
| Inherited designs | Descendants carry their parent's available designs at launch | 151,846 |
| Slow couriers | All labs send independent design packets at 0.01c | 149,791 |
| Via home | All labs send discoveries through the origin at c | 77,615 |
| Direct sharing | All labs broadcast directly at c | 77,433 |
| All upgrades at start | Every site begins with the best ship and factory | 55,728 |

The most revealing comparison is **slow couriers versus direct sharing**. Both give every site the same research opportunities and the same potential breakthroughs. Only the delivery speed changes. A courier cruising at the speed of the first ships struggles to catch the expanding frontier. Light can cross the entire simulated disk in about 3,000 years, less than one early hop.

In paired runs, direct sharing saved a median **48.2%** against couriers, **40.9%** against the home lab and **51.9%** against fixed designs. It beat all three in every main run. Against fixed designs, the middle 90% of savings spanned 48.1% to 56.0%. For a common coverage target, the median ratio of fixed to shared time was **2.08×**. This measures coverage speed, not the velocity of any particular ship.

One surprise was how little the network layout mattered. Direct delivery saved only **0.06%** in median paired time compared with routing every message through home. Most messages still arrived before the same construction or launch deadline. A central relay could be quite adequate if it stayed online. A single central research lab did considerably worse.

Ratios are calculated within each pair before taking the median. They can differ from ratios of the displayed medians. These ranges measure variation across simulated layouts and discovery times. They say nothing about the probability of inventing a real engine.

## How fast is fast enough?

[Earlier exploration studies reviewed by Nicholson and Forgan](https://arxiv.org/pdf/1307.1648) also considered ships traveling at 0.1c. Those studies used different routes, fleet sizes and definitions of exploration. To compare cruise speeds fairly, I kept the same maps, replication rule and 1,000-year factory delay and changed only the fixed fleet's speed.

| Starting and final cruise speed | Median years to 90% |
|---|---:|
| 0.01c | 160,913 |
| 0.02c | 86,710 |
| 0.03c | 62,049 |
| 0.10c | 27,632 |

The network that learns its way from 0.01c to at most 0.03c finishes between the two middle fleets. It does not set a speed record. The engineering question is whether an early launch can exploit **later** discoveries without waiting for all the technology to mature at home. This comparison gives every fleet the same start date and leaves the cost of waiting for a better first ship out of the clock.

## What if progress is modest?

The main case grants researchers a threefold gain in cruise speed and a twofold gain in factory speed. These are deliberately hypothetical. I varied one assumption at a time, and also tried smaller gains and no gains at all.

| Change from main case | Median time saved vs. fixed |
|---|---:|
| Main assumptions | 51.9% |
| Discoveries ten times rarer | 38.2% |
| Discoveries ten times more frequent | 58.6% |
| 30,000 years to validate each design | 39.0% |
| Speed capped at 0.012c, setup at least 900 years | 12.7% |
| Only factories improve | 3.2% |
| No physical improvements | 0.0% |

The last two rows are the strongest caution. The network can move drawings quickly. It cannot make a faster engine physically possible. If propulsion is already close to its practical limit, most of the dramatic gain disappears.

## Inside the simulation

The [Python model](simulate.py) uses a priority queue of arrivals and launches. Here are the choices that matter for reproducing or challenging it.

- **Geography.** Start with a circular patch of a square grid, radius 1,500 light-years and spacing 100 light-years. Shift each coordinate independently by up to 15 light-years, except at home. Connect sites within 165 light-years. These are selected industrial targets on a static two-dimensional map, not a catalog of stars.
- **Factories.** First arrival establishes a site and starts research. The available factory designs at that moment determine its build time. At launch it uses the latest engine plans and sends one probe to every linked site still unreached. Parallel launches are free. Later arrivals do nothing. Ships already in flight never change speed.
- **Discovery.** Each participating site draws eight independent exponential waiting times, one per design. The assumed mean is 300,000 years per design per lab. Four designs multiply cruise speed in equal logarithmic steps from 0.01c to 0.03c. Four similarly reduce setup from 1,000 to 500 years. Designs combine in any order. Duplicate discoveries add nothing. With ten independent labs working on the same unsolved design, the expected wait for the first success falls to 30,000 years.
- **Delivery.** Each discovery becomes usable after any validation delay plus travel time. Locally there is no travel delay. Broadcasts repeat continuously and couriers are modeled as a continuous stream. A new site can therefore use information whose leading edge has already passed. In the inheritance case only designs ready by the parent's single launch can leave that site.
- **Comparison.** Seeds 0 through 99 reuse the same map and underlying random draws across strategies and sensitivity cases. Arrival dates change when ships get faster, so research can begin sooner at newly reached sites. The eight-design ceiling eventually stops the feedback. All 4,900 runs record 50%, 90% and 100% coverage.

## What this says about the Fermi paradox

The idea worth testing is that a civilization could launch relatively primitive factories and keep supplying their descendants with newer engineering. A discovery in one quiet backwater could influence ships built much farther out. Under favorable assumptions that substantially shortens the period during which the civilization is still spreading.

The model buys that result with strong assumptions. Every factory works, every target has usable resources, labs have independent ideas, and designs transfer perfectly between sites. The calculation charges nothing for launch energy, experiments, communication bandwidth or production tooling. It ignores stellar motion, failure, political decisions and the possibility that independent labs all get stuck on the same problem. A real engine upgrade might require rebuilding an entire industrial base.

Reaching a site also says little about whether an astronomer could detect the visit. This experiment cannot tell us whether humanity is early, alone or simply looking in the wrong places. It does suggest a useful next test. **How much shared dependence on the same unsolved engineering problems would erase the advantage of having hundreds of labs?**

## Reproduce the experiment

Use Python 3.11 or 3.12 in a fresh virtual environment. Run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python simulate.py
python report.py
python verify.py
```

[Trial data](trials.csv) · [Paired summaries](summary.csv) · [Figure generator](report.py) · [Verification code](verify.py)

The checks compare fixed and fully upgraded runs with an independent shortest-path calculation, test the timing of information on small networks and confirm that all strategies coincide when improvements are disabled. The fixed-speed comparison is printed by the verification script.

*Independent computational essay. AI tools assisted with research, writing, implementation and testing. This work has not been peer reviewed.*
