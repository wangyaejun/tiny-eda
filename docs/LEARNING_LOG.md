# Learning Log

Each entry: what was built, the core concept, and one question to think about.
Newest first.

---

## 2026-12-11 — Day 1: ABC + EPFL benchmarks
**Did:** Built Berkeley ABC from source, downloaded the EPFL combinational benchmarks,
ran the `resyn2` recipe on 5 circuits and verified each result with `cec`.

**Concept:** ABC represents every circuit as an **AIG** (2-input ANDs + inverters).
Area ≈ number of AND nodes, delay ≈ number of levels. `resyn2` is a fixed *recipe*
(`balance; rewrite; refactor; ...`). `cec` formally proves the optimized circuit is equivalent.

**Observation:** The same recipe gives −31% nodes on `router` but ~0% on `adder`.
The adder is a 255-level ripple-carry chain: local rewriting can't change that global
structure. → Different circuits need different recipes (motivation for recipe search).

**Think about:** Why can't local rewrites turn a ripple-carry adder into a carry-lookahead adder?

---

## 2026-12-11 — P0.1 / P0.2 Netlist + logic simulation
**Built:** `Netlist` (primary inputs/outputs, gates driving named nets), topological sort, zero-delay simulator.

**Concept:** A combinational netlist is a DAG. Simulating it = evaluating gates in
*topological order* so every gate's inputs are known before it runs (Kahn's algorithm, O(V+E)).
A cycle means a combinational loop — real tools (Yosys, PrimeTime) flag it as an error.

**Interview angle:** "How would you simulate a million-gate netlist fast?" →
levelize once, then bit-parallel simulation (pack 64 vectors into one integer) — that's P0.8.

**Think about:** Why is topological order also exactly what STA arrival-time propagation needs?
