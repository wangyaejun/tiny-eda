# Roadmap

Rule: the daily agent picks the **first unchecked task**, implements it with tests, and checks it off.
Each task should fit in one day (~50–300 lines incl. tests). Split a task if it is bigger.

## Phase 0 — Foundations
- [x] P0.1 Netlist data model (nets, gates, primary I/O) + topological sort
- [x] P0.2 Zero-delay logic simulator for combinational netlists
- [ ] P0.3 BLIF parser (`.model/.inputs/.outputs/.names`) → Netlist
- [ ] P0.4 Vendor ISCAS-85 `c17` and add simulator test with known truth table
- [ ] P0.5 BLIF writer + round-trip test
- [ ] P0.6 Structural Verilog subset parser (`module`, `input/output/wire`, gate primitives `and/or/nand/nor/xor/not/buf`)
- [ ] P0.7 Structural Verilog writer
- [ ] P0.8 CLI: `tinyeda sim <file> --vectors random` with stats
- [ ] P0.9 Netlist statistics: gate count by type, logic depth, fanout histogram

## Phase 1 — Logic Synthesis
- [ ] P1.1 And-Inverter Graph (AIG) data structure with complemented edges
- [ ] P1.2 Netlist → AIG conversion
- [ ] P1.3 Structural hashing (strash)
- [ ] P1.4 Constant propagation & trivial simplification
- [ ] P1.5 Random simulation-based equivalence check (AIG vs original)
- [ ] P1.6 SAT-based combinational equivalence checking (use `pysat` or a tiny DPLL)
- [ ] P1.7 AIG balancing (depth reduction)
- [ ] P1.8 k-feasible cut enumeration
- [ ] P1.9 Cut truth-table computation
- [ ] P1.10 4-input cut rewriting with precomputed NPN classes (simplified)
- [ ] P1.11 Synthesis script runner (`strash; balance; rewrite`) with QoR report
- [ ] P1.12 Two-level minimization: Quine–McCluskey for small functions

## Phase 2 — Technology Mapping
- [ ] P2.1 Liberty-lite parser (cell name, area, pins, function, simple delay)
- [ ] P2.2 Small sample library (INV, NAND2, NOR2, AOI21, OAI21, XOR2, BUF)
- [ ] P2.3 Tree-covering mapper (dynamic programming, area-optimal)
- [ ] P2.4 Delay-optimal mapping
- [ ] P2.5 Cut-based mapping on AIG
- [ ] P2.6 LUT-k mapping for FPGA (FlowMap-style depth-optimal)

## Phase 3 — Static Timing Analysis
- [ ] P3.1 Timing graph construction from mapped netlist
- [ ] P3.2 Arrival time propagation (unit/linear delay model)
- [ ] P3.3 Required time + slack, WNS / TNS
- [ ] P3.4 Critical path report (PrimeTime-like text report)
- [ ] P3.5 NLDM lookup tables (slew × load) with bilinear interpolation
- [ ] P3.6 Slew propagation
- [ ] P3.7 Wire load model / later: wire RC from placement (Elmore delay)
- [ ] P3.8 Sequential support: DFF, clock period, setup/hold checks
- [ ] P3.9 Incremental STA
- [ ] P3.10 Gate sizing to fix negative slack

## Phase 4 — Physical Design
- [ ] P4.1 Floorplan: die/core area, rows, sites
- [ ] P4.2 HPWL wirelength metric
- [ ] P4.3 Random placement + SVG visualizer
- [ ] P4.4 Simulated annealing placement
- [ ] P4.5 Quadratic (analytical) placement with sparse solver
- [ ] P4.6 Legalization (Tetris / Abacus)
- [ ] P4.7 Detailed placement (cell swapping)
- [ ] P4.8 Routing grid + capacity model
- [ ] P4.9 Lee maze router (2-pin nets)
- [ ] P4.10 A* router
- [ ] P4.11 Multi-pin nets via Steiner tree (RSMT approximation / FLUTE-like)
- [ ] P4.12 Rip-up and reroute + congestion map
- [ ] P4.13 DEF-lite writer
- [ ] P4.14 Timing-driven placement (net weighting from STA slack)

## Phase 5 — ML for EDA
- [ ] P5.1 Dataset generator: random circuits → run flow → features/labels
- [ ] P5.2 Baseline: predict post-route wirelength from netlist features (sklearn)
- [ ] P5.3 Congestion map prediction (CNN on placement density images)
- [ ] P5.4 GNN for path delay prediction (PyTorch Geometric or plain PyTorch)
- [ ] P5.5 RL / bandit for synthesis script selection (choose pass order)
- [ ] P5.6 Write-up: results table + plots

## Phase 6 — Architecture tie-in
- [ ] P6.1 Generate gate-level ripple-carry / carry-lookahead / Kogge-Stone adders
- [ ] P6.2 Compare adder architectures: area, depth, delay through full flow
- [ ] P6.3 Array & Wallace-tree multipliers
- [ ] P6.4 Small RISC-V ALU through the full flow
- [ ] P6.5 End-to-end benchmark dashboard (QoR over time)
