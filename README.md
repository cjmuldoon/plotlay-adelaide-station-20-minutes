# Same 20 minutes from Adelaide Railway Station: who gets where?

Twenty minutes from the main entrance of Adelaide Railway Station on North Terrace, along the streets and paths, for six people walking (or wheeling) at typical speeds from published studies, and what steps, hills and traffic lights do to each walk. **Live version, with an interactive map:** [getplotlay.com/showcase/adelaide-station-20-minutes](https://www.getplotlay.com/showcase/adelaide-station-20-minutes/)

![Same 20 minutes, six walkers](visuals/walkers_16x9.png)

A young adult at 4.9 km/h reaches **4.25 km²** of the city in 20 minutes, 1.75 times the 2.43 km² of 15 minutes. Someone in a manual wheelchair at 2.8 km/h, going round steps, reaches **1.36 km², 32%** of the young adult's.

Then one setting at a time against that base: everyone avoiding steps takes 0.0% to 2.4% off the area, hills 6.3% to 9.1%, a 20 s wait at each signalled junction 10.1% to 12.9%, and all three together **17.5% to 20.3%**.

These are modelled reaches from typical speeds, not measured trips. Real people vary widely, and OpenStreetMap does not map every kerb, step or light.

[Plotlay](https://www.getplotlay.com) worked them out with its walking catchments: the OpenStreetMap network fetched once, walkers with cited speeds, step-free routing, hills slowing walking by Tobler's hiking function on Plotlay's bare-earth terrain, a wait at each traffic light, and minute bands.

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=adelaide-station-20-minutes&as=client)

## Six walkers, 20 minutes

| Walker | km/h | Walk (m) | Area (km²) | Share of the young adult's | Streets and paths (km) | 15 minutes (km²) | 20 minutes as times 15 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Young adult (20 to 29) | 4.9 | 1,633 | 4.25 | 100% | 222 | 2.43 | 1.75 |
| Older adult (70 to 79) | 4.3 | 1,433 | 3.27 | 77% | 173 | 1.84 | 1.78 |
| Pushing a pram or stroller | 4.0 | 1,333 | 2.77 | 65% | 145 | 1.56 | 1.78 |
| Late pregnancy (third trimester) | 3.6 | 1,200 | 2.32 | 55% | 122 | 1.30 | 1.79 |
| Older adult (80 and over) | 3.4 | 1,133 | 2.05 | 48% | 108 | 1.15 | 1.78 |
| Manual wheelchair | 2.8 | 933 | 1.36 | 32% | 71 | 0.71 | 1.91 |

The area is the streets and paths reached, 25 m either side, so it follows the street grid rather than a circle. A third more time gives about 1.8 times the area, close to (20/15)² = 1.78, because the area grows with the square of the distance walked.

## Every five minutes

The young adult at 5, 10, 15 and 20 minutes, and the same with hills and 20 s at each signalled junction.

| Minutes | Area (km²) | Streets (km) | With hills and lights (km²) |
|---:|---:|---:|---:|
| 5 | 0.26 | 12 | 0.19 (25.5% less) |
| 10 | 1.06 | 54 | 0.82 (22.6% less) |
| 15 | 2.43 | 127 | 1.93 (20.3% less) |
| 20 | 4.25 | 222 | 3.45 (18.7% less) |

## What each setting does

Each setting against the base (walkers on foot take steps, the pram and the wheelchair go round them; level ground; no waits). km² in 20 minutes, with the share lost.

| Walker | Base | Steps avoided by everyone | Hills | 20 s at each signalled junction | All three |
|---|---:|---:|---:|---:|---:|
| Young adult | 4.25 | 4.19 (1.4%) | 3.96 (6.7%) | 3.70 (12.9%) | 3.39 (20.3%) |
| Older adult 70s | 3.27 | 3.23 (1.2%) | 3.06 (6.3%) | 2.92 (10.7%) | 2.66 (18.6%) |
| Pram | 2.77 | 2.77 (0.0%) | 2.58 (6.9%) | 2.44 (12.0%) | 2.28 (17.7%) |
| Late pregnancy | 2.32 | 2.26 (2.4%) | 2.15 (7.3%) | 2.06 (11.0%) | 1.88 (19.0%) |
| Older adult 80+ | 2.05 | 2.01 (2.2%) | 1.91 (7.0%) | 1.84 (10.1%) | 1.69 (17.5%) |
| Wheelchair | 1.36 | 1.36 (0.0%) | 1.24 (9.1%) | 1.22 (10.1%) | 1.11 (18.1%) |

- **Steps avoided.** Every walker keeps off OpenStreetMap steps (`highway=steps`, unless tagged with a ramp for them). 195 flights are mapped within the young adult's reach (1,853 m). The pram and the wheelchair avoid them anyway, so they lose nothing.
- **Hills.** Each street's slope from Plotlay's bare-earth terrain tiles (Geoscience Australia 5 m LiDAR via Mapterhorn), read over at least 20 m in the direction walked, slows the walker by Tobler's hiking function, 6 exp(-3.5 |s + 0.05|) km/h, taken as a share of its level-ground value (5.04 km/h) and never faster than level ground (a modelling choice: the speeds were measured on the level). Bridges and tunnels are taken as level. 94.6% of the network nearby had heights.
- **Traffic lights.** 20 s at each signalled junction passed: the average wait r² / 2C for someone arriving at random (FHWA-RD-98-107, section 4.2, the same as Australian Road Research Board Report 123), with an assumed 90 s cycle and 30 s of walk and clearance. These are assumptions, not Adelaide's timings. OpenStreetMap tags a light at each stop line and signalled crossing, so lights within 50 m of each other count as one junction (its zone the nodes within 25 m), and passing through costs one wait, crossing or not. 112 signalled junctions are within the young adult's reach. At 10 s the young adult loses 7.1%, at 30 s 17.4%.

## Steps and slopes for the pram and the wheelchair

| | Steps allowed (km²) | Step-free | Step-free, no street over 1 in 14 |
|---|---:|---:|---:|
| Pram, 4.0 km/h | 2.87 | 2.77 (3.3% less) | 2.41 (16.0% less) |
| Manual wheelchair, 2.8 km/h | 1.40 | 1.36 (2.8% less) | 1.17 (16.6% less) |

Step-free walkers do not use OpenStreetMap steps (unless tagged with a ramp for them), ways tagged `wheelchair=no` or kerbs tagged raised, and an untagged crossing counts 20 m further, so a crossing tagged with lowered or flush kerbs is preferred (a modelling choice). "No street over 1 in 14" keeps them off streets steeper than 7.1%, the steepest ramp AS 1428.1-2009 allows on an accessible path.

## How much of the network had the tags

Within the young adult's walk, as the crow flies: **33%** of 2,056 crossings have their kerbs tagged, **57.5%** of 137 km of streets have their footpaths tagged, 195 flights of steps are mapped, and 112 signalled junctions. Where a kerb or a step is not mapped, the walk takes it as passable.

## Read it carefully

- **Typical speeds, not people.** The speeds are averages from studies of healthy people, mostly in a lab or at crossings; anyone may be faster or slower.
- **The wait at lights is an assumption.** 20 s comes from a formula with an assumed cycle, not from Adelaide's signal timings; the table above gives 10 s and 30 s too.
- **Tobler's function was fitted to hikers.** Here it stands in for every walker, the wheelchair too; a wheelchair on a slope may slow more than that.
- **OpenStreetMap is incomplete.** Kerbs, crossings, steps and lights are only as good as their mapping.
- **Slopes come from a bare-earth model**, which cannot see decks or ramps built over the ground; bridges and tunnels are taken as level.
- **Not a measure of anyone's access.** It does not say whether a street is safe, shaded or comfortable.

## The speeds and where they come from

| Walker | km/h | Source |
|---|---:|---|
| Young adult (20 to 29) | 4.9 | Bohannon RW, Williams Andrews A. Normal walking speed: a descriptive meta-analysis. Physiotherapy 2011; 97(3): 182-189 (comfortable speed, ages 20 to 29: men 1.36 m/s, women 1.34 m/s (mean 1.35 m/s)) |
| Adult (40 to 49) | 5.1 | Bohannon RW, Williams Andrews A. Normal walking speed: a descriptive meta-analysis. Physiotherapy 2011; 97(3): 182-189 (comfortable speed, ages 40 to 49: men 1.43 m/s, women 1.39 m/s (mean 1.41 m/s)) |
| Older adult (70 to 79) | 4.3 | Bohannon RW, Williams Andrews A. Normal walking speed: a descriptive meta-analysis. Physiotherapy 2011; 97(3): 182-189 (comfortable speed, ages 70 to 79: men 1.26 m/s, women 1.13 m/s (mean 1.195 m/s)) |
| Older adult (80 and over) | 3.4 | Bohannon RW, Williams Andrews A. Normal walking speed: a descriptive meta-analysis. Physiotherapy 2011; 97(3): 182-189 (comfortable speed, ages 80 to 99: men 0.97 m/s, women 0.94 m/s (mean 0.955 m/s)) |
| Young child holding an adult’s hand | 4.4 | Gates TJ, Noyce DA, Bill AR, Van Ee N. Recommended walking speeds for timing of pedestrian clearance intervals based on characteristics of the pedestrian population. Transportation Research Record 2006; 1982: 38-47 (Table 3, child with an adult: 3.99 ft/s (1.22 m/s), measured at street crossings) |
| Pushing a pram or stroller | 4.0 | Zhang Y, Yao M, Chen X, Yang H, Fan G. Towards sustainable and inclusive transit environments: quantifying pedestrian accessibility efficiency and equity for temporarily mobility-impaired pedestrians. Sustainability 2026; 18(12): 6123 (median speed pushing a stroller, 1.10 m/s, on real routes of 400 to 730 m) |
| Late pregnancy (third trimester) | 3.6 | Bertuit J, Feipel V, Rooze M, et al. Pelvic belts and pregnancy-related pelvic girdle pain: influence on temporal and spatial gait parameters. International Biomechanics 2018; 5(1): 104-112 (Table 2, preferred speed, healthy pregnant women at about 33 weeks: 0.99 m/s) |
| Manual wheelchair | 2.8 | Tolerico ML, Ding D, Cooper RA, et al. Assessing mobility characteristics and activity levels of manual wheelchair users. Journal of Rehabilitation Research and Development 2007; 44(4): 561-572 (mean speed over everyday travel, 52 manual wheelchair users: 0.79 m/s) |
| Walking frame | 2.3 | Fitzpatrick K, Turner S, Brewer M, et al. Improving Pedestrian Safety at Unsignalized Crossings. NCHRP Report 562, Transportation Research Board, 2006 (also TCRP Report 112) (Table 4, users of a walker: 2.07 ft/s (0.63 m/s), from Dewar (2002)) |

Hills: Tobler W. Three presentations on geographical analysis and modeling. NCGIA Technical Report 93-1, University of California, Santa Barbara, 1993. Traffic lights: Rouphail N, Hummer J, Milazzo J, Allen P. Capacity Analysis of Pedestrian and Bicycle Facilities. FHWA-RD-98-107, Federal Highway Administration, 1998. Both in `data/tables/model.csv`.

## What is here

- `data/tables/walkers.csv`, `settings.csv`, `bands.csv`, `avoiding.csv`, `coverage.json`, `presets.csv`, `model.csv`
- `data/geometry/catchments.geojson`: every run's areas (`run`: base, base15, stairs_off, hills, lights, all_three, bands, bands_slowed, steep, steps_allowed, lights_10, lights_30); `walkers.topojson`: the six walkers at 20 minutes
- `data/osm/walkways.geojson`, `data/osm/nodes.geojson`: the OpenStreetMap ways, and the crossing, kerb and traffic light nodes, the walks used
- `python/adelaide_station_20_minutes.ipynb`: the tables, a chart, the map, and a check of the walks with its own shortest paths over the same ways, hills and lights included (largest difference 0.05 km of streets over 30 runs)
- `powerbi/`: a Power BI project (open `AdelaideStation20Minutes.pbip` in Power BI Desktop; see `powerbi/OPEN-ME.md`)
- `scripts/terrain.py`: reads the ground heights again from Plotlay's terrain tiles
- `visuals/`: the map pictures and charts, made in Plotlay

## Sources and licences

- Streets, paths, crossings, kerbs, steps and traffic lights: © OpenStreetMap contributors, ODbL 1.0, fetched 4 December 2026. Everything in `data/` is made from them and is under the ODbL (`LICENSE-DATA`).
- Ground heights: © Commonwealth of Australia (Geoscience Australia), 5 m LiDAR Digital Elevation Model, CC BY 4.0, via Mapterhorn (mapterhorn.com/attribution).
- Speeds, hills and lights: the sources above.
- Code: MIT (`LICENSE`). Visuals: CC BY 4.0 (`NOTICE`).
