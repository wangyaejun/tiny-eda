# Learning Log

Each entry: what was built, the core concept, and one question to think about.
Newest first.

---

## 2026-12-11 — P0.1 / P0.2 Netlist + logic simulation
**Built:** `Netlist` (primary inputs/outputs, gates driving named nets), topological sort, zero-delay simulator.

**Concept:** A combinational netlist is a DAG. Simulating it = evaluating gates in
*topological order* so every gate's inputs are known before it runs (Kahn's algorithm, O(V+E)).
A cycle means a combinational loop — real tools (Yosys, PrimeTime) flag it as an error.

**Interview angle:** "How would you simulate a million-gate netlist fast?" →
levelize once, then bit-parallel simulation (pack 64 vectors into one integer) — that's P0.8.

**Think about:** Why is topological order also exactly what STA arrival-time propagation needs?
