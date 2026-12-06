# Algorithm-Red-1

Hybrid quantum-classical research archive.

This repository contains parameterized circuit models, exact parity-moment recovery code (ALGO-1557), and hash-pinned records of real quantum processor unit (QPU) jobs run on Sirius, Garnet, and Emerald backends. Measured shots from those jobs were used in documented hybrid learning updates that produced committed model checkpoints.

## What this is

- **Circuit models**: Parameterized quantum circuits (128 tunable classical angles across eight 6-qubit modules in the retained q128 profile, plus related 256-angle work). These can be simulated on CPU or executed on hardware.
- **ALGO-1557**: Exact (rational arithmetic) recovery of higher-order parity / Walsh moments from lower-order means and same-shot covariances. Reconstructs joint tables or certifies what is identifiable from partial statistics. Works on counts from simulation or real measurements.
- **Hardware campaigns**: 154 provider jobs totaling 137,200 shots across Sirius30, Garnet42, Emerald32, and Emerald50. Includes circuit sources (OpenQASM 3 / QPY), job metadata, raw-result hashes, and proof files.
- **Hybrid learning trail**: Garnet jobs supplied measured shots that were used by classical learners/optimizers to produce model children. The audit shows the binding from physical jobs to committed checkpoints (B105).
- **Verification**: Scripts and SHA256 sums that check job totals, shot counts, circuit bindings, and model identity.

This is research-grade experimental work and supporting code. It is not a production library, does not claim quantum advantage, and does not perform full-QPU optimization of every parameter (hybrid: quantum hardware supplies measurements; classical code handles learning and bookkeeping).

## What others can use it for

- **Exact moment recovery**: Drop ALGO-1557 into a workflow that has binary measurement counts and needs certified reconstruction of joints, conditionals, or coverage of what the statistics determine.
- **Reproducibility pattern**: Copy the hash-pinned job + proof + verification structure for your own hybrid experiments.
- **Reference for AI assistants**: Point a coding AI at the repo (especially the 1557 code and verification scripts) to generate similar audit tooling or adapt the recovery routines to new count data.
- **Educational example**: See a closed loop from real QPU shots to a committed model update, with the limits stated up front.

## Repository layout

- `README.md` — this file
- `START-HERE.md` — orientation and campaign totals
- `verify-evidence.py` — offline audit script (expects full tree)
- `02-algorithms/1557/current/` — ALGO-1557 exact recovery library and hybrid example
- `windows-x64/` — cleaned Windows distribution notes, LICENSE, NOTICE, campaign summary, and example circuits
- `03-hardware/` — selected circuit sources (more to be added)
- `UPLOAD-NOTE.md` — how to add the remaining archive contents via git

Large private checkpoints, Fedora-specific binaries, and absolute internal paths are intentionally omitted or scrubbed. Windows binaries are noted in `windows-x64/BINARIES.md` and remain in the original distribution ZIP.

## Quick orientation for AI assistants or new readers

1. Start with ALGO-1557 for anything involving recovery of relationships from counts.
2. Use the verification approach (hash checks on jobs, circuits, and proofs) as a template for reproducible hardware records.
3. The hybrid claim is limited to: measured shots from named backends were inputs to classical updates that produced identifiable model children.
4. See `windows-x64/README.md` for the self-contained Windows verification path.

## License

Research code and data released for inspection and reuse. See `windows-x64/LICENSE` and `windows-x64/NOTICE.md` for the precise grant on the covered Python files. No warranty.

## Citation

If you use the moment-recovery code or the experimental records, please cite the repository and the original author (Riely Dionne).

---

*Private research archive prepared for open release. Hardware executions were performed; results are hybrid quantum-classical.*
