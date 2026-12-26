# GPU Rack Power Controller

A power and embedded systems project investigating the tradeoff between performance and energy consumption in a simulated multi-GPU rack. The objective is to design a controller that allocates a constrained power budget across workloads while meeting a target completion time, then compare it against simpler fixed and adaptive allocation policies.

**Project status:** In development. A Python reference simulation and regression checks are available; the C controller and independent optimization experiments are planned. All results are synthetic, not measurements from GPU hardware.

## Engineering problem

A rack has a limited electrical power budget, but GPU workloads do not complete simultaneously or respond linearly to power. Reserving equal power can leave capacity unused as jobs finish. Reallocating it may reduce completion time, but it can increase energy consumption. This project models that tradeoff under explicit assumptions.

## System architecture

```text
Workloads + rack power cap
            |
       Power allocator
            |
   Per-GPU power assignment
            |
 Performance / workload model
            |
  State update + energy integration
            |
   Metrics + controller feedback
```

| Parameter | Reference model |
|---|---|
| Number of GPUs | 8 |
| Shared rack cap | 3,000 W |
| Idle GPU power | 60 W each |
| Maximum additional GPU power | 540 W each |
| Throughput | Hypothetical square-root relationship to dynamic power |
| Time step | 1 s |
| Baseline policies | Fixed equal allocation and adaptive redistribution |

At each step, total GPU power must remain within the shared cap. Energy in watt-hours is calculated by summing power (W) × elapsed time (s) / 3,600. The workload model tracks remaining work and determines completion time.

## Run the reference simulation

Python 3 is sufficient. No physical GPU, external packages, or specialized hardware are required.

```bash
python3 check.py
python3 rack.py > rack.csv
```

## Reference benchmark

For simultaneous jobs with work units `[4, 5, 6, 10, 14, 18, 25, 45]`, the existing model produces:

| Policy | Completion time | Total energy |
|---|---:|---:|
| Fixed allocation | 59 s | 22.42 Wh |
| Adaptive allocation | 47 s | 23.71 Wh |

Adaptive allocation reduces simulated makespan by approximately 20.3% but increases energy consumption by approximately 5.8% for this workload and model. The next design challenge is to target a 55 s deadline while minimizing energy rather than simply completing all jobs as quickly as possible.

## Implementation roadmap

| Stage | Component | Validation |
|---|---|---|
| 1 | Power and energy accounting | Derive watts, watt-hours, idle power, and rack-cap constraints by hand |
| 2 | Workload and throughput model | Explain the assumed curve and verify time-step updates |
| 3 | Allocation algorithms | Implement fixed and adaptive policies; verify per-GPU and rack limits |
| 4 | C port | Model GPU state using structs, arrays, functions, and a simulation loop; compare against Python outputs |
| 5 | Deadline-aware control | Design a policy targeting 55 s; detect infeasible deadlines and compare energy |
| 6 | Experiments | Sweep power caps and at least 20 seeded workload mixes; test alternative throughput models |
| 7 | Reproducibility | Plot energy versus completion time, document edge cases and explain design tradeoffs |

## Repository structure

- `rack.py` — Python reference simulation and per-second CSV output.
- `check.py` — regression, balanced workloads, and rack-cap checks.
- Planned C implementation — to be added as development progresses.

## Scope and limitations

The simulation uses hypothetical throughput and power assumptions; it excludes cooling, communication overhead, and real GPU power or throughput measurements. This repository is not connected to real power controls or GPU hardware.

*Development note: the initial reference baseline was prepared with AI assistance. Independent controller development, experiments, and validation will be recorded in subsequent commits.*
