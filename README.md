# GPU Rack Power Controller

A learning project exploring how power allocation affects energy use and job completion time in a simulated eight-GPU rack. The baseline is in Python; the planned controller implementation is in C.

**Status: starter simulation — in progress.** The original model and baseline tests were generated with AI assistance. Student-authored controller changes and experiments will be documented in subsequent commits. All figures are synthetic, not measured hardware performance.

## Run the baseline

Requires Python 3; no GPU or external package is needed.

```sh
python3 check.py
python3 rack.py > rack.csv
```

## Model

Eight GPU jobs start simultaneously. The rack has a 3,000 W cap. Each GPU consumes 60 W idle and at most 540 W additional power. A hypothetical square-root throughput curve relates dynamic power to work completed. Fixed allocation reserves equal power shares; adaptive allocation redistributes available shares after jobs finish. Each time step is one second.

Baseline results for work units [4, 5, 6, 10, 14, 18, 25, 45]:

| Policy | Completion time | Energy |
|---|---:|---:|
| Fixed | 59 s | 22.42 Wh |
| Adaptive | 47 s | 23.71 Wh |

The adaptive policy reduces simulated makespan by roughly 20.3% but increases energy by about 5.8%. These numbers describe this workload and model only. Cooling, GPU communication and real throughput/power measurements are excluded.

## Build milestones

- [x] AI-assisted Python baseline and reproducibility checks
- [ ] Explain every line and derive energy and throughput calculations
- [ ] Port the simulator and controller to C; compare outputs to Python
- [ ] Implement a controller targeting a 55 s deadline while minimizing energy
- [ ] Sweep power caps and test at least 20 seeded workload mixes
- [ ] Identify infeasible deadlines and compare alternative throughput models
- [ ] Plot time versus energy and document limitations and individual contributions

## Structure

- `rack.py`: original simulation and per-second CSV output
- `check.py`: baseline regression, balanced workloads and power-cap checks

This repository is not connected to any real GPU hardware or power controls.
