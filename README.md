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
