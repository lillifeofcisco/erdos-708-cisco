# erdos-708-cisco

Work on [Erdős Problem 708](https://www.erdosproblems.com/708): is g(n) ≤ 2n?

Here τ(A, I) is the fewest elements of a block I of max A consecutive integers whose product is divisible by the product of A, and g(n) is the largest τ over all sets A of size n.

## Status (15 December 2026)

- **Computer-assisted, n ≤ 60.** The supplied certificate shows g(n) ≤ 2n for n ≤ 44. An extended certificate plus an exact integer-programming step clears every case up to n ≤ 60. Not independently reviewed.
- **All n, by someone else.** M. Flanagan's Lean 4 proof (github.com/mfflanag1/erdos-708, commit `b89ca0e`) was rebuilt here from source with Lean 4.32.1 and Mathlib v4.32.1: 8,674 jobs, no errors. `Erdos708.erdos708` depends only on `propext`, `Classical.choice`, `Quot.sound` and four `native_decide` computations, and takes the Rosser–Schoenfeld (1962) prime estimates as a hypothesis `RSHyp`. The written argument has not been refereed.
- **Errors found** in the earlier Executive Summary: β(G) is 24, not 9, and the "any interval of length 3d" claim is false. Details in `docs/audit.md`.

## Contents

| Folder | What it holds |
|---|---|
| `docs/audit.md` | Full audit: what each program proves, the exact gap, Lemma G′, errors, how to rerun |
| `code/supplied/` | `erdos708_certificate.cpp` (n ≤ 44 certificate) and `verify_grouping_obstruction.py` |
| `code/mine/` | Independent recheck `cert5.cpp`, exact case solver `solvecases.py`, Lemma G′ tests and exact τ search |
| `results/` | Surviving case lists for L = 44, 50, 60, logs, and the four solver outputs for L = 60 (all 0 unresolved) |
| `lean/` | Build summary and `#print axioms` output for Flanagan's Lean proof |

## Rerun

```
c++ -O2 -std=c++17 code/supplied/erdos708_certificate.cpp -o cert && ./cert
python3 code/supplied/verify_grouping_obstruction.py
c++ -O2 -std=c++17 code/mine/cert5.cpp -o cert5 && ./cert5 50
python3 code/mine/solvecases.py cases_L50.txt 50     # needs SciPy
```

For the Lean check: clone Flanagan's repository, install Lean 4.32.1, run `lake build` in its `lean` folder, then `lake env lean AxiomCheck.lean`.
