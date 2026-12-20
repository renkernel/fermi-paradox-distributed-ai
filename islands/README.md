# Islands of Intelligence

*Could a civilization fill its home galaxy and still struggle to build a second home?*

[Read the illustrated article](https://renkernel.github.io/fermi-paradox-distributed-ai/islands/) · [Part 1 — Can blueprints outrun starships?](../README.md)

Nine shipments arrive in another galaxy. The mining robots are intact. The power plant starts. The machine tools unfold. But the equipment for making replacement controllers never shows up. Every robot works today. What happens when the last controller fails?

In a model of that expedition, raising cruise speed from 10% to 15% of light speed improved the chance of getting at least one usable shipment through, from **54% to 66%**. Yet the chance of delivering the complete set fell from **50% to 1.5%**. Faster ships spent less time wearing out. They also took more energy to launch, leaving fewer backups for each indispensable machine.

![At 10% of light speed, about half the fleets deliver every equipment type. At 15%, fewer than two in a hundred do, even though more fleets deliver something.](delivery.png)

*An illustrative crossing with a fixed energy budget. The gold line counts any usable shipment. The green line requires all ten equipment types. Neither line measures an established settlement.*

[Part 1](https://renkernel.github.io/fermi-paradox-distributed-ai/) asked how much faster factories could spread if they shared discoveries at light speed. Here the first factory has yet to be built. The crucial question is **what must travel with the blueprints?**

## The first factory has to build its suppliers

Imagine working backward from the first replacement controller. It needs a functioning electronics line. The line needs clean materials, precise instruments and power. The refinery and the power plant both use controllers. A library containing every drawing still leaves a circular dependency.

A founding expedition has to break that circle. It can bring a simpler controller it knows how to make locally, enough replacements to last until a better line works, or the tools to build the tools. Each choice changes how much cargo must survive.

[Metzger and colleagues](https://arxiv.org/abs/1612.03238) studied how a small lunar industry might acquire manufacturing capabilities in stages. Their idea of **industrial closure** is useful here. A settlement achieves closure when it can replace everything essential to its continued operation from local resources. Making 99.99% of its equipment by mass may be insufficient if the missing fraction is the only sensor that can calibrate its tools.

For a concrete test, give the expedition ten equally heavy modules. They cover power, excavation, refining, machine tools, electronics, robotics, computing, metrology, chemical processing and maintenance. This list is a way to count dependencies. Nobody knows the minimum mass or equipment list for an independent machine civilization.

Three strategies follow. A complete factory in one ship needs only one survivor, but every duplicate carries the entire factory. Specialized ships can pool surviving cargo, but missing one specialty can stop the whole project. A hybrid might duplicate a small set of essential tools on every ship and specialize the rest. The numerical experiment below tests the specialized fleet. A fair comparison of all three would require different masses, failure rates and shielding for each.

## What crosses the gap?

[NASA puts Andromeda about 2.5 million light-years away](https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-31/). Use that distance as a fixed test course. At 1% of light speed it takes 250 million years, roughly 25,000 consecutive 100-light-year trips without a chance to restock. The Milky Way and Andromeda are [gravitationally bound](https://imagine.gsfc.nasa.gov/features/yba/M31_velocity/hubble_law/answer_correct.html). The cosmic expansion calculation comes later.

Coasting in a vacuum needs no sustained thrust. Keeping a machine alive is another matter. Here is the illustrative packing list for **one** ship at 1% of light speed.

| Item | Mass | What it covers |
|---|---:|---|
| Industrial cargo | 100 tonnes | One specialty, including its startup equipment |
| Fixed allowance | 20 tonnes | Structure, shielding, power hardware and controls |
| Repair inventory | 10 tonnes | 100 units of 100 kg each |
| Cruise energy store | 3.21 tonnes | 10 watts averaged over the voyage |
| Replacement material | 25 kg | Irrecoverable losses of 0.1 mg per year |
| **Total** | **133.23 tonnes** | Before any onboard propulsion system or propellant |

The energy store assumes 24.6 trillion joules of usable electricity per kilogram, an optimistic fission-scale accounting value. At one watt that comes to about 321 kg over 250 million years. At a kilowatt it comes to 321 tonnes. The calculation ignores fuel decay, conversion equipment aging and heat rejection. It does not establish that a reactor can run or restart that long.

A ship that draws 100 kW for one day every 10,000 years and nothing in between averages just 27 milliwatts. Its ideal store falls to about nine kilograms. That saving depends on a timer that survives the entire trip, a reliable cold start and a hull that can tolerate damage while the repair shop sleeps. The model varies power independently of fault rate, which gives hibernation the benefit of the doubt.

## Why the faster fleet can lose

Give the whole campaign **10²³ joules** for acceleration and braking, separate from the cruise supply. Charge twice the relativistic kinetic energy of the loaded ship, once to accelerate it and once to stop it. This is an idealized external energy budget. There is no onboard rocket equation, beam loss or demonstrated braking mechanism here. At 0.1c a single tonne carries about 126 TWh of kinetic energy before braking.

Each shipment faces two hazards. Time in flight brings equipment faults. Higher speed makes impacts more destructive. [Hoang and colleagues](https://arxiv.org/abs/1608.05284) modeled gas and dust damage in interstellar space. Their study does not tell us the probability of destroying a heavy probe in intergalactic space. I therefore vary that risk explicitly.

| Cruise speed | Copies per specialty | Any usable shipment | All ten specialties |
|---|---:|---:|---:|
| 3% of light speed | 942 | 12.46% | 0.41% |
| 5% | 340 | 28.70% | 28.18% |
| 10% | 84 | 53.69% | 49.92% |
| 15% | 37 | 66.24% | 1.48% |
| 20% | 20 | 56.65% | Below 0.001% |

At 15% of light speed, a single missing cargo type is enough to explain a failed mission. Consider a much smaller example with one ship per specialty and independent arrival probabilities of 90%. The chance of receiving all ten is 0.9 raised to the tenth power, or **34.9%**. Two copies of each lift that to **90.4%**. Each specialist can be backed up, but each backup competes for launch energy.

I searched 296 speeds from 0.5% to 30% of light speed. For each case the table reports the grid point that maximizes the chance of a complete usable kit within the startup deadline.

| One change to the reference case | Best tested speed | Chance of complete kit |
|---|---:|---:|
| Reference assumptions | 9.8% of light speed | 50.06% |
| One tenth the impact exposure | 20.8% | 72.60% |
| Ten times the impact exposure | 3.9% | 0.20% |
| Ten times the energy budget | 16.3% | 67.99% |
| Ten times the industrial cargo per ship | 6.8% | 0.29% |
| 1 kW average cruise load | 9.2% | 45.88% |

**There is no universal optimum here.** The 9.8% result belongs to a particular packing list, budget and invented hazard curve. Even the small steps in the chart reflect the decision to buy whole sets of ten ships. A civilization trying to maximize settled volume by a deadline could make a different choice.

## What if they send a trillion?

Remove the energy limit and let each ship carry a complete factory. This is the original reliability experiment, preserved as a separate comparison. It uses 250 million years of exposure, unlimited repairs, no additional impact term and one working arrival as its goal.

Assume one potentially disabling fault per million years and a 90% chance of repairing each fault. One ship has about one chance in 72 billion of surviving. A trillion ships produce an average of almost 14 arrivals. How often does the fleet deliver at least one?

![A trillion probes have nearly certain success under independent losses, an 85.5% chance with 1,000 designs and a 0.193% chance with one shared design.](crossing.png)

| Fleet architecture | At least one arrival | Successful campaigns in 100,000 trials |
|---|---:|---:|
| All losses independent | 99.9999% | 99,999 |
| One design | 0.193% | 210 |
| 10 independent designs | 1.91% | 1,907 |
| 100 independent designs | 17.57% | 17,525 |
| 1,000 independent designs | 85.50% | 85,689 |
| One million independent designs | 99.9999% | 100,000 |

*The middle column is calculated exactly within the model. In every row except the first, a quarter of the fatal hazard is shared within each design family. Each ship keeps the same individual survival probability.*

Imagine a clock counter that overflows after millions of years. Every copy of the controller carries the same defect. Almost every single-design campaign loses everything. On the rare occasions the family escapes its common failure, roughly 7,200 ships arrive on average. That is how all six fleets can average the same 14 arrivals and have such different odds of success.

Design diversity helps only where the underlying risks are independent. Different processors may share a compiler or a calibration procedure. Conversely, a light-speed warning from home could reach a later fleet in time to patch a defect. That is one way the network in Part 1 could change the answer.

![At 200 available repairs, independent fleets have a 49.5% chance of an arrival. Shared design failures limit the value of extra repairs.](repairs.png)

Limiting each ship to 200 repairs lowers independent fleet success to **49.47%**. Raising the allowance to 225 brings it back to **99.92%**. In the single-design case both budgets give about 0.193%. A warehouse full of spare controllers is little help if every controller has the same bug.

## The clock keeps running after arrival

A survivor can spend its last spare part on landing. The delivery model therefore protects 20 of the 100 repair units on every ship for use after arrival. Suppose each specialty consumes one imported unit every 500 years while local production comes online. The settlement has **10,000 years** to close its supply chain.

If the last essential production line takes 20,000 years, every campaign fails that deadline under this rule. Giving each ship 40 reserved units and 80 transit units adds two tonnes. That restores the best modeled chance to **49.83%**. The sharp cutoff comes directly from the inventory rule. Real consumption would vary, and pooling spare inventory from duplicate arrivals might extend the deadline. This model gives no credit for pooling.

After closure, growth could be remarkably fast. Turning 1,000 tonnes of productive equipment into a billion tonnes takes 20 doublings. At 1,000 years per doubling, that is 20,000 years. Gathering 10²³ joules at a net surplus of one gigawatt takes another 3.17 million years if done sequentially. At one terawatt the same energy takes about 3,170 years. Production and energy collection could overlap.

Three clocks now matter. How long before the first factory can repair itself? How long before it can manufacture a fleet? How long before it can afford to send it? Treating the entire settlement delay as a fixed fraction of flight time hides all three.

## How far could intelligence have spread by today?

The universe is about 13.8 billion years old. The useful clock for an expanding civilization starts with its **first launch**. Star formation, suitable planets, evolution, intelligence and construction of the first industrial base all come first. We have no measured date for the earliest such launch elsewhere.

For this separate calculation, imagine successful hops averaging five million light-years and a fresh fleet departing after each stop. A 10%-of-light-speed ship takes 50 million years per hop in the local approximation. Wait another 500 million years and the front averages only 0.91% of light speed. Doubling the ship's speed to 20% raises the front to just 0.95%.

![With five billion years of expansion at ten percent cruise speed, the model radius drops from 605 million light-years without settlement delays to 55 million with 500 million years at each stop.](reach.png)

*The delays are sensitivity tests. The manufacturing example above does not predict a 500-million-year wait. The chart treats the average speed as continuous and assumes every settlement succeeds.*

Hold cruise speed at 10% of light speed and allow 100 million years per settlement. The front then averages one thirtieth of light speed. In an expanding universe its approximate radius today depends on the launch date.

| First launch | Present radius |
|---|---:|
| 500 million years ago | 17 million light-years |
| 1 billion years ago | 35 million light-years |
| 5 billion years ago | 202 million light-years |
| 9.3 billion years ago | 468 million light-years |

A different question is how far a civilization **starting today** could ever get. With constant dark energy and a sustained front speed of one thirtieth of light speed, the limiting radius is about **556 million light-years**, measured at today's scale. Light itself has about 16.7 billion light-years of future reach in this model. Gravity dominates inside bound systems. There is no abrupt cosmic wall at the edge of every galaxy group.

The radii are idealized distances, not counts of occupied galaxies. The calculation replaces many stops with a smooth average, which is especially rough for a handful of hops. It ignores failed routes, the uneven distribution of galaxies and the possibility of bypassing a slow settlement. The single-crossing probabilities above cannot simply be multiplied into these radii.

## What this means for the Fermi paradox

The strongest version of the islands hypothesis would say that civilizations cannot escape their home galaxies. These calculations do not establish that. They show how a civilization could become very good at short hops, where the next repair shop is nearby, yet struggle to start a second industrial system across a long gap.

There are credible ways around the difficulty. A civilization could send a simpler universal workshop, establish intermediate depots, diversify its designs, improve dormant storage or launch new expeditions after learning what went wrong. A pioneer could also send information home before its settlement fails. Even a 0.193% chance per attempt gives roughly even odds after 359 genuinely independent attempts.

The question I would ask about an apparently empty sky is how often an expedition can **build the next launch site**. A successful crossing could leave a transmitter. A successful settlement could leave descendants. The difference matters when extrapolating from one flight to the history of the universe.

## What previous work already covers

[Armstrong and Sandberg](https://doi.org/10.1016/j.actaastro.2013.04.002) considered intergalactic redundancy against impacts. [Hein and colleagues](https://arxiv.org/abs/2005.04100) examined automated maintenance on world ships. [Loisel](https://doi.org/10.59332/jbis-079-10-0390) considered protection through cold storage. [Carroll-Nellenback and colleagues](https://arxiv.org/abs/1902.04450) modeled settlement fronts in a moving galaxy. [Kipping's 2026 preprint](https://arxiv.org/abs/2606.04044) explored emergence and propagation on cosmological scales.

The comparison here asks how the preferred cruise speed changes when a working industrial kit is the minimum useful delivery. It draws on established ideas about redundancy and industrial closure. I make no claim of priority.

## Reproduce the experiment

Use Python 3.12 in a fresh virtual environment. Run the following from the repository's `islands` directory.

```sh
python -m pip install -r requirements.txt
python fleet.py
python verify.py
python figures.py
python bootstrap.py
python check_bootstrap.py
python plot_bootstrap.py
```

[Mission grid](missions.csv) · [Cosmic reach](reach.csv) · [Delivery model](bootstrap.py) · [Checks](check_bootstrap.py) · [New charts](plot_bootstrap.py)

[Original campaigns](campaigns.csv) · [50% ranges](ranges.csv) · [Fleet model](fleet.py) · [Original checks](verify.py) · [Original charts](figures.py)

### Reliability and delivery equations

Time t is in millions of years. Let λ be the fault rate, q the repair probability, K the transit repair allowance and f the fraction of fatal hazard shared by a family. With H = λt(1 − q), the family escapes shared loss with probability A = exp(−fH). Conditional individual survival is B = exp[−(1 − f)H] × Pr(X ≤ K), where X is Poisson with mean λtq. Unlimited supplies make the last factor one.

For G independent families and N complete probes, the chance of any arrival is **1 − {1 − A[1 − (1 − B)<sup>N/G</sup>]}<sup>G</sup>**. The original simulation used binomial counts for 100,000 campaigns in each of 2,048 cases. A separate check simulated fault and repair events on small fleets.

The specialized campaign uses a shared platform across ten cargo types. It sets λ = 1, q = 0.9, f = 0.25 and K = 80 in the reference case. For speed β in units of c, γ = 1/√(1 − β²) and t = 2.5/(βγ) in ship time. Multiply B by exp[−k(β/0.1)²] to obtain b, including independent impact losses. The reference k = 1 means one expected lethal impact per ship along this route at 0.1c. The square law is a sensitivity assumption. It is not an empirical distribution of dust strikes.

With loaded mass m in kilograms, a ship costs 2(γ − 1)mc² joules. Divide the fleet budget by ten times that cost and round down to get n copies per type. The probability of any eligible arrival is A[1 − (1 − b)<sup>10n</sup>]. A complete set requires **A[1 − (1 − b)<sup>n</sup>]<sup>10</sup>**. Both assume perfect rendezvous. The startup ceiling additionally applies the inventory deadline. A usable shipment must retain its full reserve. The CSV includes the base-10 logarithm of the kit probability because extremely small values can round to zero.

The grid contains 2,960 cases. At six speeds, a separate finite Poisson sum and 200,000 simulated fleets per speed check the calculated probabilities. These tests address numerical consistency. They do not validate the physical assumptions.

### Cosmic distances

Use a flat matter-plus-cosmological-constant model with [Planck parameters](https://arxiv.org/abs/1807.06209) H₀ = 67.4 km/s/Mpc and Ωₘ = 0.315. Ignore radiation over the modeled interval. For local hop distance d, cruise speed v and delay T, use effective speed u = d/(d/v + T). Integrate u/a(t) from launch to today for the present comoving radius, with scale factor a = 1 today. Integrate from today to the infinite future for the separate horizon. The checks repeat the past calculation in redshift coordinates.

*Independent computational essay by renkernel. AI tools assisted with research, writing, implementation and testing. This work has not been peer reviewed.*
