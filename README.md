# Can blueprints outrun starships?

*How the power available to a self-replicating AI changes the race across the Milky Way*

[Read the illustrated article](https://renkernel.github.io/fermi-paradox-distributed-ai/) · [Citation](CITATION.cff) · renkernel · Revised December 20, 2026

[Part 2 · Islands of Intelligence →](https://renkernel.github.io/fermi-paradox-distributed-ai/islands/)

A factory ten light-years from Earth receives plans for an engine three times as fast as the one that brought it there. The design works. The factory knows how to build it. Should it?

With the old engine, the next flight takes 1,000 years. The new one takes 333. But the factory has promised to send a hundred copies of itself to each of six neighboring systems. At the higher speed, collecting enough energy for the fleet could take longer than the trip.

In one model of expansion from Earth, adopting the new engine **cut the time to reach 90% of the Milky Way’s disk from 8.33 million years to 6.98 million**. A second decision saved even more time. Sending ten probes to each destination brought the estimate down to **4.07 million years**. The smaller and larger fleets both reached the target in 271 of 300 trials.

![Projected fronts after four million years. A fixed engine reaches a radius of 31,200 light-years, a faster engine 36,400 and a smaller fleet with that engine 63,600.](galaxy/fronts.png)

*Each circle shows the same model galaxy. Earth is the white dot. The shaded regions show median radial extent among successful runs. Small gaps inside the frontier count against coverage.*

These numbers describe an engineering thought experiment. The target is area represented by sites that received working industrial equipment. It says little about the number of stars visited or whether any colonies remain active today. The most interesting result is that **with less power, accepting the same upgrade made expansion slower**.

## What would count as a first generation?

Start on the Moon. An autonomous factory mines local material, refines metal, builds machines and assembles another factory. Then Earth stops sending parts. Can the second factory make a third?

A [NASA study of a self-replicating lunar factory](https://ntrs.nasa.gov/citations/19830007081) explored this kind of industrial growth. The hard part is easy to hide in a percentage. Suppose a 100-tonne factory makes 99.9% of its own mass locally. Each copy still needs 100 kilograms of imports. A million copies need 100,000 tonnes. If the missing part controls the power supply, even a small shortage can halt production.

Within the Solar System, specialization might help. A lunar plant could make electronics, an asteroid operation could supply metals and an orbital workshop could assemble ships. A design update could pass between Earth and Neptune in roughly four hours. The hardware could take years. A convincing demonstration would track every imported part through several generations, including the equipment that makes spare parts.

Energy independence has the same test. Can the colony build a second power plant, fuel it and maintain it? At 30 times Earth's distance from the Sun, a collector intercepts about one nine-hundredth as much sunlight per unit area. Solar collectors, fission or a future fusion plant could all be considered. Compact, locally reproducible fusion remains an open engineering question. The calculation below specifies the power left for shipbuilding and launches, leaving its source open.

The first interstellar crossing breaks that local supply chain. A probe has to carry enough equipment to start again. Whether a 100-tonne seed can do that is one of the largest uncertainties in this essay.

## What travels at light speed?

Imagine a ship going 100 light-years at 1% of light speed. Five thousand years into its journey, a lab at home invents an engine. Its drawings can reach the destination 4,900 years ahead of the ship. A repeating broadcast lets the ship pick them up after landing. They can change what it builds next.

[Martin Barlow](https://arxiv.org/abs/1206.0953) had already described interstellar factories, communications and upgrades in 2012. [Nicholson and Forgan](https://arxiv.org/abs/1307.1648) also studied how self-replicating probes could explore the galaxy. Here I separate two questions. How much time can sharing discoveries save? And how much of that advantage survives when a factory pays for every ship?

The first experiment gives each of 709 potential factory sites a laboratory once a probe arrives. I ran seven strategies on the same 100 maps, using the same underlying discovery draws. Ships already in flight keep their launch speed. Each new site builds once and uses the best plans it has received by the relevant deadline.

![One local experiment after 80,000 years. Fixed designs reach 22% of sites and shared research reaches 86%.](spread.svg)

*One example, seed 0. This patch spans roughly 3,000 light-years. Its targets are industrial sites on a perturbed grid. This experiment gives launches unlimited resources.*

Each lab draws an exponential waiting time with a mean of 300,000 years for each of eight improvements. Four improve propulsion and four reduce setup time. Duplicate discoveries add nothing. The maps start with sites spaced 100 light-years apart, shift each coordinate by up to 15 light-years, and link neighbors within 165 light-years.

The cleanest comparison gives all labs the same opportunities to discover improvements. In one version, couriers carry their results at 1% of light speed. In the other, every lab broadcasts at light speed. **Faster delivery saved a median 48.2%** of the time to reach 90% of sites, calculated within each pair of runs. Earlier arrivals let additional labs start work sooner.

![Median years to reach 90% of 709 sites. Couriers take 149,791 years and direct sharing takes 77,433.](times.svg)

*The fastest benchmark starts with every improvement. The horizontal ranges show the middle 90% of runs. The clocks for all seven strategies start together.*

Routing messages through Earth cost only 0.06% in median paired time compared with direct broadcasts. Many messages arrived before the same launch deadline either way. Concentrating all research on Earth had a much larger effect. The median time rose from 77,433 to 130,567 years.

That comparison assumes independent research. What happens if every lab is a copy of the same AI?

## A thousand copies of the same idea

For each design I gave the labs two clocks, both starting when the local factory arrives. One waiting time is shared by all labs. Each lab draws its own second waiting time. The earlier clock wins. I changed the share of the total discovery rate assigned to the common clock while keeping the expected wait for any one lab fixed.

| Common share of discovery rate | Many labs, years to 90% | Time saved vs. home lab |
|---:|---:|---:|
| 0% | 77,433 | 40.9% |
| 50% | 82,036 | 38.1% |
| 90% | 94,207 | 28.4% |
| 99% | 118,777 | 8.0% |
| 100% | 131,257 | 0.0% |

*Each row uses 100 paired maps. The common share is a parameter of the clocks. It cannot be read as a measured similarity between AI systems.*

At 100%, the first lab always has a head start on the same discoveries. A hundred copies of it add nothing. Even a small independent component gives later labs a chance to solve a problem first.

What the labs can invent matters just as much. The main experiment allows ships to improve from 1% to 3% of light speed and factory setup to fall from 1,000 to 500 years. If only setup improves, direct sharing saves just 3.2% against fixed designs. A fleet that already has the fastest engine at departure reaches 90% in 62,049 years even with the original factories. Waiting for that engine before leaving would add an unknown delay.

## The price of a faster engine

The second experiment starts over with different geography and a different research rule. Neighboring sites are ten light-years apart. A breakthrough at Earth after one million years raises cruise speed from 1% to 3% of light speed. The update travels at light speed until it catches the advancing frontier. This comparison measures invention and adoption together. The courier experiment above isolates delivery speed.

Each colony spends 100 years setting up. It then has **one terawatt** available for its fleet and can manufacture **1,000 tonnes a year**. It prepares one batch for six neighboring sites. A hundred 100-tonne probes for each site add up to 60,000 tonnes. Fabrication takes 60 years. Energy collection and fabrication proceed in parallel, so the slower job determines the launch date.

![At one terawatt, setup, fleet preparation and flight take 100, 60 and 1,000 years with the original engine and 100, 513 and 333 years with the upgrade.](galaxy/timing.png)

*The faster engine saves 667 flight years but adds 453 years of preparation. The resulting generation is about 214 years shorter.*

I charge twice the fleet's relativistic kinetic energy, once for departure and once for braking, at an assumed 30% efficiency. Manufacturing adds 200 megajoules per kilogram. The [energy calculation](galaxy/run.py) omits propellant mass, storage losses and the infrastructure to deliver braking energy at the destination. It provides an optimistic budget for comparing fleets. A specific propulsion system would require its own mass and energy accounting.

| Power available per colony | Keep the original engine | Adopt the upgrade |
|---|---:|---:|
| 100 gigawatts | 12.00M years | 37.62M years |
| 1 terawatt | 8.33M years | 6.98M years |
| 10 terawatts | 8.33M years | 4.12M years |

At 100 gigawatts, accumulating energy for the faster fleet takes about 5,130 years. In that time the original design could have completed three ten-light-year hops, including the setup and fleet preparation at each stop. At ten terawatts the same energy takes about 51 years, so manufacturing sets the pace again.

The model adopts the upgrade automatically. A colony with a choice could keep the old engine, send fewer ships or enlarge its power plant. In a separate scenario where power and manufacturing capacity double every 20 years after setup, up to 100 times their starting values, the median falls to 4.27 million years. That optimistic case assumes the colony finances its expansion separately.

## How many copies are enough?

At 1% of light speed each probe spends 1,000 years in transit. Suppose self-repair gives it a mean lifetime of 1,000 years before an unrecoverable failure, with constant risk over time. About 37% survive the flight. Give each survivor a further independent 50% chance of completing the mission. That leaves **18.4% per probe** before failures shared by the fleet.

Every launch site has a 10% chance of losing its entire campaign. Each design family also has a 20% chance of failing across all six directions at that site. The fleet uses up to ten families, with equal numbers of probes in each. New sites draw fresh failures. A permanent flaw inherited by every colony could be more damaging.

![Fleet-size comparison. At three probes per destination 61 of 300 runs succeed, at ten and at one hundred 271 succeed. The larger fleet takes substantially longer.](galaxy/fleets.png)

*Each colony sends the indicated number in each of six directions. A failed campaign gets no second attempt. The lower chart includes only trials that reached the target.*

With three probes per direction, only 61 of 300 trials reached 90% coverage. Six probes gave the shortest median at one terawatt, 4.02 million years, with 268 successes. Eight and ten gave 271 successes in 4.03 and 4.07 million years. A difference of three trials is too small to establish a precise optimum.

The more useful comparison is **ten versus a hundred**. Both fleets use ten families. The smaller fleet sends a single example of each design per destination. It cuts the upgraded energy wait from 513 years to 51 years, yet in this sample it matches the larger fleet’s success count. Most of the remaining risk comes from losing the first campaign entirely. One retry from Earth could change those odds.

Self-repair and redundancy can substitute for each other up to a point. With a 300-year effective lifetime, ten probes per direction failed to spread far enough in every trial. A hundred per direction reached the target in 271 trials. With a 200-year lifetime even the hundred-probe fleet failed in all 300. The model represents repair through a lifetime parameter. [Part 2](https://renkernel.github.io/fermi-paradox-distributed-ai/islands/) follows finite repair supplies explicitly.

Some risks defeat sheer numbers. When the probability of losing all launches from a site rose to 60%, even a million probes per direction failed to establish sustained expansion in these runs. And at the reference power level, charging six million upgraded probes would itself take over five million years for one generation.

## What should the factory build first?

The answer depends on what holds up the next departure. Four comparisons show where an engineering improvement would pay off. Each changes one input while holding the fleet at 100 probes per direction.

| Change | Median time to 90% |
|---|---:|
| Reference assumptions | 6.98M years |
| Increase output from 1,000 to 10,000 tonnes a year | 6.98M years |
| Cut each probe from 100 to 10 tonnes | 4.05M years |
| Increase each probe to 1,000 tonnes | 37.68M years |
| Extend site setup from 100 to 1,000 years | 13.37M years |

At one terawatt the factory already finishes building the upgraded fleet long before it can launch. A second assembly line does little. Lighter ships reduce both workloads. That advantage vanishes if removing equipment leaves the new factory unable to reproduce. The calculation gives every mass the same chance of success, a generous assumption for the smallest seed.

## From a local grid to a galaxy

I approximate the [Milky Way disk](https://imagine.gsfc.nasa.gov/ask_astro/galaxies.html) as a circle 100,000 light-years across, with [Earth 26,000 light-years from the center](https://science.nasa.gov/svs/milky-way-center-in-multiple-wavelengths/). A perfectly filled circular front needs to advance about 64,941 light-years from Earth to cover 90% of that disk.

Simulating every launch over the entire galaxy would be a different experiment. Here each trial follows branching paths on a local triangular grid with six neighbors. I measure the fraction of sites reached and the radial distance gained per generation in a ring 405 to 720 light-years from the origin. I then project those averages outward and calculate how much of the disk lies inside the front. The update changes the speed and coverage of the next region. Earlier gaps remain.

There are 7,500 pairs of local simulations, one at each speed per pair. Reusing paths for different energy budgets produces 24,600 scenario rows. Doubling the measurement distances gave 6.976 million years for the reference case versus 6.985 million on the smaller grid. That checks sensitivity to the local grid size. It cannot establish that the same conditions persist for 65,000 light-years.

One important limitation is the absence of a deadline. A colony can save energy indefinitely. Waiting longer by itself rarely changes whether expansion succeeds. The model also ignores stellar motion, differences in resources, long gaps between suitable sites, and the possibility of sending a second fleet later. [Carroll-Nellenback and colleagues](https://arxiv.org/abs/1902.04450) explored how stellar motion and finite settlement lifetimes can change the picture. The success counts here describe this particular launch policy, with no estimate of how often a real civilization would choose it.

## Why this matters for the Fermi paradox

If a machine civilization can reproduce across star systems, several million years may be enough for its descendants to reach much of our galaxy. That makes the first few generations especially interesting. A factory that can build another factory only while Earth keeps shipping controllers has yet to cross the threshold assumed on the first line of the simulation.

There is a practical way to test the idea closer to home. Give a second-generation factory a new engine design and record when its first working descendant departs. Account for the equipment imported, the energy stored and the replacement parts used along the way. If the ship arrives earlier but its descendant departs later, the new engine may have lost the race.

Reaching a region leaves open how long machines stay there, what traces they leave, and whether anyone on Earth would recognize them. These experiments cannot tell us whether humanity is first. They do suggest a reason to look separately at travel between stars and travel between galaxies. A nearby industrial network can help replace a missing tool. Across millions of light-years, the first shipment may have to contain the whole workshop.

**Continue to [Part 2 · Islands of Intelligence](https://renkernel.github.io/fermi-paradox-distributed-ai/islands/)**

## Reproduce the experiment

Use Python 3.11 or 3.12 in a fresh environment at the repository root.

```sh
python -m pip install -r requirements.txt
python simulate.py
python report.py
python verify.py
python dependence.py
python galaxy/run.py
python galaxy/check.py
python galaxy/figures.py
```

**Local research network.** [Model](simulate.py) · [4,900 trials](trials.csv) · [Paired summaries](summary.csv) · [Dependence test](dependence.py) · [Clock results](dependence.csv) · [Checks](verify.py)

**Galactic projection.** [Method](galaxy/README.md) · [Network](galaxy/network.py) · [Fleet costs](galaxy/run.py) · [Inputs](galaxy/inputs.csv) · [Summary](galaxy/summary.csv) · [All rows, compressed CSV](galaxy/trials.csv.gz) · [Checks](galaxy/check.py) · [Figures](galaxy/figures.py)

*Independent computational essay by renkernel. AI tools assisted with research, writing, implementation and testing. This work has not been peer reviewed.*
