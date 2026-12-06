# ALGO-1557 · Parity Relationships

**Original mathematics, algorithm, and research by Riely Dionne.**

Exact recovery of higher-order parity (Walsh) moments from lower-order means and same-shot covariances. Reconstructs joint probability tables or certifies what is identifiable from partial statistics. Works on binary counts from simulation or real measurements.

## Run the hybrid example

From this directory (Python 3.10+):

```sh
python3 hybrid_example.py
```

Simulates an ideal three-qubit circuit and recovers the joint table. With the recovered table it predicts the conditional; with only pair statistics the conditional is not identified.

Supply your own counts:

```sh
python3 hybrid_example.py --counts counts.json
```

## What it provides

- Exact `JointTable` operations (marginals, conditionals, movement of relationships while preserving lower-order statistics).
- Moment recovery via inverse Walsh transform when same-shot covariances are available.
- Coverage analysis of which higher-order moments are determined by a given set of features.

See `relational_operations/core.py` and `extensions.py` for the implementation. The hybrid example is self-contained and requires no external packages.

This is research code. It does not claim quantum advantage.
