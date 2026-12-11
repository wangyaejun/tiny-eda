# Instructions for Claude (daily development agent)

This repo is a learning project: an educational EDA toolchain (`tiny-eda`).
The owner wants to deeply understand chip-design automation for hardware/EDA jobs.
Code must be **correct, readable and explained** — not just large.

## Daily workflow (one task per run)
1. `git pull`, then read `ROADMAP.md`; pick the **first unchecked** task.
   If it is too big for one day, split it into sub-tasks in ROADMAP.md and do only the first.
2. Implement in `src/tinyeda/` with type hints and docstrings that explain *the algorithm*.
3. Add tests in `tests/` (pytest). Prefer known-answer tests (truth tables, hand-computed slack, textbook examples).
4. Run `ruff check . && pytest -q`. Everything must pass. Never delete or weaken tests to make them pass.
5. Check the task off in `ROADMAP.md`, update the status table in `README.md` if a stage changes.
6. Add a new entry at the top of `docs/LEARNING_LOG.md`:
   Built / Concept (with complexity) / Interview angle / Think about. Keep it short and concrete.
7. Commit on a branch `daily/YYYY-MM-DD-<task-id>` with message `<task-id>: <summary>`
   and open a PR titled the same. Body: what, why, how tested, what to review.

## Rules
- Small diffs (≈50–300 lines). One task per PR.
- Pure Python 3.11+, stdlib first. Allowed deps: numpy, scipy, networkx (tests only), pytest, ruff.
  ML phase may add scikit-learn / torch — add them as optional extras.
- No external EDA binaries required for tests. Benchmarks must be small and redistributable.
- Don't refactor unrelated code. If you find a bug elsewhere, note it in ROADMAP.md under "Bugs".
- If blocked, write the reason in the PR and stop instead of guessing.

## Layout
- `src/tinyeda/netlist.py` — core netlist + simulation
- `src/tinyeda/io/` — parsers/writers (BLIF, Verilog, Liberty-lite, DEF)
- `src/tinyeda/synth/` — AIG, rewriting, mapping
- `src/tinyeda/timing/` — STA
- `src/tinyeda/place/`, `src/tinyeda/route/` — physical design
- `src/tinyeda/ml/` — ML for EDA
