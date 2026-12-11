# tiny-eda 🔧

**A from-scratch, educational RTL-to-Layout EDA toolchain in Python — built one small step a day.**

```
 Verilog/BLIF ──► Netlist ──► Logic Synthesis (AIG) ──► Tech Mapping
                                                           │
   SVG / DEF ◄── Routing ◄── Placement ◄── Static Timing Analysis
                                   │
                         ML predictors (timing / congestion)
```

`tiny-eda` re-implements the core algorithms inside commercial tools
(Synopsys Design Compiler / PrimeTime, Cadence Innovus) and open tools (Yosys, ABC, OpenROAD)
at small scale, so every algorithm is readable, tested, and explained.

## Why
- Learn chip-design automation by *building* it: synthesis, STA, placement, routing.
- Every day = one small feature + tests + a written explanation in [`docs/LEARNING_LOG.md`](docs/LEARNING_LOG.md).
- Progress is tracked in [`ROADMAP.md`](ROADMAP.md).

## How it's built: human + AI agent
This project is developed together with an AI coding agent ([Claude Code](https://claude.com/claude-code)),
and that is part of the experiment:

- The agent follows the rules in [`CLAUDE.md`](CLAUDE.md): one small, tested task per day, opened as a pull request.
- I review every change and write down what I learned in [`docs/LEARNING_LOG.md`](docs/LEARNING_LOG.md)
  before merging. Correctness is enforced by tests and formal equivalence checking, not trust.
- Experiment results are recorded with tool versions so they can be reproduced later.

## Baseline (Day 1)
ABC `resyn2` on selected [EPFL benchmarks](https://github.com/lsils/benchmarks)
(AIG nodes = area proxy, levels = delay proxy; all results pass `cec` equivalence checking).

| Circuit | AND nodes before → after | Levels before → after |
|---|---|---|
| adder | 1020 → 1019 | 255 → 255 |
| multiplier | 27062 → 24556 | 274 → 262 |
| sin | 5416 → 5039 | 225 → 177 |
| router | 257 → 177 | 54 → 19 |
| cavlc | 693 → 662 | 16 → 16 |

<sub>ABC commit `ff1075f`, EPFL benchmarks commit `82d8cc6`.</sub>

## Status
| Stage | Status |
|---|---|
| Netlist core + logic simulation | ✅ started |
| Parsers (BLIF, structural Verilog, Liberty-lite) | ⏳ |
| Logic synthesis (AIG, rewriting, balancing) | ⏳ |
| Technology mapping | ⏳ |
| Static timing analysis | ⏳ |
| Placement (SA → analytical) | ⏳ |
| Global routing (maze / A*) | ⏳ |
| ML for EDA | ⏳ |

## Quick start
```bash
pip install -e ".[dev]"
pytest
```

## Benchmarks
ISCAS-85 / EPFL combinational benchmarks (small ones vendored under `benchmarks/`).
