# Islands of Intelligence

*Can a civilization fill its own galaxy and still struggle to reach the next one?*

[Read the illustrated article](https://renkernel.github.io/fermi-paradox-distributed-ai/islands/) · [Part 1 — Can blueprints outrun starships?](../README.md)

Imagine a trillion identical spacecraft leaving for another galaxy. Each carries a factory capable of building its own descendants. The fleet needs just one working ship at the far end.

Now imagine the factory controller has a counter that rolls over after 40 million years. Every copy inherits the same bug. A test flight between neighboring stars could succeed a thousand times without revealing it.

[The first article](https://renkernel.github.io/fermi-paradox-distributed-ai/) explored how quickly a useful blueprint could spread. This one asks what happens when the blueprint carries a flaw. **How many independent chances does a trillion-probe fleet actually buy?**

## The gap between repair shops

A 100-light-year hop at 1% of light speed takes 10,000 years. On arrival, a factory could replenish its spare parts and build a new generation. For comparison, [NASA places Andromeda about 2.5 million light-years away](https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-31/). At the same speed a direct crossing takes about 250 million years, or 25,000 of those short flights back to back.

That is a distance scale for a thought experiment. I hold the endpoints fixed, ignore acceleration, braking and time dilation, and assume no intermediate resupply. The model clock is distance divided by cruise speed. Success means one functioning arrival. Establishing an industrial base would be a further hurdle.

I gave each probe an average of one potentially disabling fault per million years, with a 90% chance of fixing each fault. Those are invented engineering assumptions. They put the experiment in a useful regime where a very large fleet might just make the trip. No spacecraft has demonstrated this reliability.

With unlimited repair supplies, one probe has a 99.90% chance of surviving the short hop. Its chance of surviving the long crossing is about **one in 72 billion**. Yet launching a trillion probes produces an average of nearly 14 working arrivals.

Here is the catch. All three fleets below average those same 14 arrivals.

![For a 250-million-year trip, at least one arrival is almost certain with independent losses, 85.5% likely with 1,000 design families and 0.193% likely with a single shared design.](crossing.png)

*Each point on a curve is an exact probability under the stated model. Dots mark the Andromeda-distance example. Each fleet contains a trillion probes.*

## The average hides two very different futures

Suppose a quarter of the fatal hazard comes from problems that kill every copy of a particular design. Each family has its own independent clock for such a failure. The remaining fatal events strike individual ships. The hypothetical timer bug is one way to picture a shared vulnerability. The actual calculation randomizes when the vulnerability strikes.

I kept the risk to any one ship fixed. Only the grouping of losses changes.

| Fleet of one trillion | Chance of at least one arrival | Successful campaigns out of 100,000 simulated |
|---|---:|---:|
| All losses independent | 99.9999% | 99,999 |
| One design, 25% shared fatal hazard | 0.193% | 210 |
| 10 independent designs | 1.91% | 1,907 |
| 100 independent designs | 17.57% | 17,525 |
| 1,000 independent designs | 85.50% | 85,689 |
| One million independent designs | 99.9999% | 100,000 |

*The probability column comes from the formula below. The last column is a separate random draw for each scenario. Every row after the first uses the same 25% shared fraction and equal-sized families.*

With one shared design, most campaigns lose everything. In the rare campaign that escapes the common failure, roughly **7,200** ships arrive on average. With independent losses, the arrivals are spread across almost every campaign. Counting expected arrivals alone misses the distinction that matters to a civilization trying to establish its first outpost.

Even a smaller shared component matters here. Moving just 5% of fatal hazard into the common clock drops the single-design fleet's success probability to 28.65%. The long journey gives a rare defect plenty of time to surface.

Design independence is a demanding assumption. Two factories can have different processors and still depend on the same compiler, material, repair procedure or astronomical data. A fleet-wide dependency can defeat diversification. Conversely, a warning transmitted at light speed might let later probes patch a defect before it strikes. That possibility connects the two articles and is absent from these numbers.

## How far can redundancy carry a fleet?

Start with unlimited supplies and independent losses. For a per-probe fatal rate h and trip time t, survival is exp(−ht). With N probes the chance of any arrival is 1 − [1 − exp(−ht)]<sup>N</sup>.

For a large fleet, the trip duration that gives a 50% chance of success is approximately **ln(N / ln 2) / h**. At a fatal rate of 0.1 per million years, multiplying the fleet by ten buys about 23 million more years of travel. At 0.01c, that is about 230,000 additional light-years.

| Probes launched | Chance of crossing 2.5 million light-years |
|---|---:|
| One million | 0.00139% |
| One billion | 1.38% |
| One trillion | 99.9999% |

A thousandfold increase can make all the difference near the threshold. Double the journey to 500 million years and even the trillion-probe fleet falls to about **one chance in 5.2 billion**. With no repairs at all, the original 250-million-year trip succeeds with probability only 2.67 × 10<sup>−97</sup> for the entire independent fleet.

A single shared design changes the scaling. Whatever the fleet size, its probability of success cannot exceed the probability that the design itself survives. At the assumed 25% shared fraction, the 50% range falls from about **2.80 million light-years to 277,000**. With 1,000 independent families it climbs back to 2.75 million. These are reliability thresholds for one campaign, not boundaries in space.

## When the repair shop runs dry

A machine able to replace a failed part still needs feedstock, working tools and energy. I imposed a simple inventory limit. Each successful repair consumes one unit. A further fault after the supply runs out ends the flight.

![With independent failures the chance of an arrival rises through 49.5% at 200 repairs. With one common design the curve stays below 0.2%.](repairs.png)

*The curves vary the number of repairs each probe can perform. Fleet size, flight duration and the probability of fixing each fault stay fixed.*

With independent losses and a budget of 200 repairs, success falls to **49.47%**. Raising that budget to 225 brings it up to **99.92%**. With a single shared design, both budgets yield about **0.193%**. Extra spares help only if the fleet has a way around its dominant failure.

There is also an escape route through better engineering. At 99% repair success instead of 90%, the single-design fleet with unlimited supplies reaches **53.53%** success. So does shortening the trip tenfold at the original repair rate. In this model both changes reduce cumulative fatal exposure by the same factor. Real propulsion may introduce new risks that break that equivalence.

## What previous work already covers

[Armstrong and Sandberg (2013), section 3.3](https://doi.org/10.1016/j.actaastro.2013.04.002), explicitly estimated how many redundant probes would compensate for collision losses on intergalactic journeys. [Hein and colleagues (2020)](https://arxiv.org/abs/2005.04100) examined the burden of automated replacement and repair on crewed world ships. [Loisel (2026)](https://doi.org/10.59332/jbis-079-10-0390) argues that cold, dormant machinery could suppress several degradation mechanisms over a 10,000-year interstellar trip. A constant hazard is only one possible model of aging.

At a much larger scale, [Kipping's 2026 preprint](https://arxiv.org/abs/2606.04044) studies cosmic spread as a function of emergence rate, propagation speed and start time. The experiment here asks what might limit an assumed propagation speed on a single long crossing.

The narrower contribution is a reproducible comparison of finite repair supplies and shared failures at matched individual reliability. The probability methods are standard. I found no exact match for this comparison in the work reviewed, and make no claim of priority.

## Does this resolve the Fermi paradox?

It gives the islands hypothesis a condition to meet. A civilization could spread across its own galaxy yet struggle with the next gap if its machines depend on frequent resupply or share persistent defects. A civilization that builds genuinely independent machines, finds intermediate stops or repairs almost every fault could escape.

One failed fleet would settle very little. For example, if every new campaign gets a fresh independent chance of 0.193%, about **359 campaigns** give roughly even odds of at least one success. Reusing the same doomed controller each time would invalidate that calculation. The crucial unknown is how often a civilization can eliminate the dependencies its last attempt exposed.

This model does not estimate how often intelligence emerges, whether a civilization would launch such fleets, or how visible a successful settlement would be. It cannot establish that we are first in the Milky Way. It does identify an engineering question that a short test flight cannot answer. **Which failures survive every redesign?**

## Reproduce the experiment

From the repository's `islands` directory, use Python 3.12 in a fresh virtual environment.

```sh
python -m pip install -r requirements.txt
python fleet.py
python verify.py
python figures.py
```

[Campaign data](campaigns.csv) · [50% ranges](ranges.csv) · [Model](fleet.py) · [Checks](verify.py) · [Charts](figures.py)

The sweep covers 2,048 parameter combinations, including equivalent controls, with 100,000 simulated campaigns each. Durations are 0.01, 25, 250 and 500 million years. The [range table](ranges.csv) varies the fault rate from 0.1 to 10 per million years. With unlimited spares, multiplying that rate by ten divides the 50% range by ten.

### Calculation and checks

Let λ be the fault rate, q the probability of repair, K the repair budget, f the fraction of fatal hazard shared within a design, and G the number of equally sized independent families. Time t is in millions of years. Put H = λt(1 − q).

- The probability that a family avoids a common loss is **A = exp(−fH)**.
- Conditional on that, an individual probe survives with probability **B = exp[−(1 − f)H] × Pr(X ≤ K)**, where X is Poisson with mean λtq. With unlimited supplies the last factor is one. This follows by separating a Poisson stream into repairable and fatal events.
- One ship's survival is **AB**, independent of f. The chance of any arrival is **1 − {1 − A[1 − (1 − B)<sup>N/G</sup>]}<sup>G</sup>**.

The simulator samples the number of surviving families, then the number of surviving ships in those families using binomial draws. This counts a trillion trials efficiently. It does not simulate a trillion trajectories. The simulation and formula share the same survival factors. A separate check samples faults and repairs directly for 12-ship fleets, with 80,000 campaigns in each of four cases. Closed forms handle outcomes too rare for the simulation to resolve.

Every design gets the same repair probability and inventory. Repairs take no time. Losses outside a family are independent. Neither building more ships nor developing new designs incurs a cost here. The results compare reliability at fixed fleet size, not equal spending.

*Independent computational essay by renkernel. AI tools assisted with research, writing, implementation and testing. This work has not been peer reviewed.*
