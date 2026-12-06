# Algorithm-Red-1

Hybrid quantum-classical research archive by Riely Dionne.

Parameterized quantum circuits were executed on real QPUs (Sirius, Garnet, Emerald). Measured shot counts from those jobs were used by classical code—exact moment recovery, scoring, and learners—to produce documented model updates and committed checkpoints. The repository contains the circuit sources, the exact recovery library, hash-pinned job and proof records, and the learning-audit trail that binds physical measurements to model children.

## What is in the archive

- **Parameterized circuit models.** Retained q128 profile (128 classical angles across eight 6-qubit modules) and related 256-angle work. Circuits can be simulated on CPU or were executed on hardware.
- **ALGO-1557 — exact parity-moment recovery.** Rational-arithmetic library that reconstructs higher-order Walsh/parity moments from lower-order means plus same-shot covariances. Given binary counts it can rebuild the joint table, compute conditionals, or certify which relationships remain unidentified when only partial statistics are kept. Works on simulated or measured data.
- **Hardware campaigns (154 jobs, 137,200 shots).**
  - Sirius30 (backend recorded as QPU-SIRIUS-24PQ): 30 jobs, 18,000 shots — circuit comparison and device-response work.
  - Garnet42: 42 jobs, 33,600 shots — diagnostics plus the physical-feedback learning episodes.
  - Emerald32 + Emerald50: 82 jobs, 85,600 shots — joint-measurement campaigns and named-input bridge material.
  - Circuit sources (OpenQASM 3 / QPY), job rosters, raw-result hashes, and per-job proof files.
- **Hybrid learning trail (Garnet).** 18 physical jobs supplied 14,400 measured shots across three episodes. Branch measurements from ALGO-1287 and ALGO-1636 fed a classical optimizer; verified task outcomes produced three committed children. A physical sensitivity check authorized one branch-angle update; later episodes held those angles while the core updated. The final child hash matches the retained B105 checkpoint. This was hybrid (quantum hardware supplied measurements; classical code performed the updates), not full-QPU optimization of every parameter.
- **Verification and audit.** `verify-evidence.py` checks campaign totals, shot counts, circuit-to-job bindings, raw-result hashes, and the learning-chain identity. SHA256SUMS and AUDIT-INDEX.json pin the evidence.
- **Additional research material.** Phase-learner experiments, frame-design and operator studies, and capacity comparisons (under research-revisions in the full archive). These explore readout and feature choices; they do not silently replace the retained checkpoints.

The paired evaluation recorded in the learning audit did not demonstrate a better selected action. No quantum advantage is claimed.

## What others can use it for

- **Exact recovery from measurement counts.** Feed ALGO-1557 binary counts (or means + same-shot covariances) and obtain a certified joint table, a conditional probability, or an explicit list of which higher-order moments are still free. Useful whenever you have partial statistics and need to know what they do and do not determine. The hybrid example shows the difference: pairs alone leave a conditional unidentified; the recovered joint identifies it.
- **Reproducible experiment template.** The layout (job roster → proof JSON with raw hash → circuit binding → learning episode → child checkpoint hash) is a concrete pattern for hybrid runs. An AI coding assistant or a collaborator can read `verify-evidence.py` and the proof structure and generate the same audit scaffolding for a different set of jobs.
- **Worked hybrid loop.** The Garnet learning-audit is a closed example of measured shots entering a classical optimizer and producing an identifiable model child. The pattern (shots in, verified outcome, parameter update, hash of result) can be adapted without using the specific retained models.
- **Reference for current-hardware practice.** Small modules, real provider jobs, hash-pinned results, and an explicit record of what the evaluation did not improve. Useful as a grounded example of what a hybrid NISQ loop looks like, including the bounded outcome.
- **Building block for AI-assisted workflows.** Point a coding assistant at the 1557 sources or the verification script when you need exact moment recovery or a hash-checked hardware trail. The code is ordinary Python/C++ with clear entry points; no special runtime is required for the recovery library.

## Repository layout

- `README.md` — this file
- `START-HERE.md` — orientation and how to trace hardware into a model
- `verify-evidence.py` — offline audit (expects the full evidence tree)
- `02-algorithms/1557/current/` — ALGO-1557 library, hybrid example, and tests
- `windows-x64/` — cleaned Windows distribution notes, LICENSE, NOTICE, campaign summary, example circuits
- `03-hardware/` — selected circuit sources (additional job records and proofs can be added)
- `UPLOAD-NOTE.md` — notes on completing the tree

Large private checkpoints, Fedora-specific binaries, and absolute internal paths are omitted or scrubbed. Windows executables remain in the original distribution ZIP (see `windows-x64/BINARIES.md`).

## Quick start

1. For moment recovery: `cd 02-algorithms/1557/current && python3 hybrid_example.py`
2. For the Windows verification path and licensing boundary: see `windows-x64/README.md`
3. For the full hardware-to-checkpoint trail: the learning-audit and proof files (once the remaining archive contents are added) plus `verify-evidence.py`

## License

See `windows-x64/LICENSE` and `windows-x64/NOTICE.md`. The MIT grant covers the listed original ALGO-1557 Python files and the small smoke example. Other materials retain their existing notices. No warranty.

## Citation

Riely Dionne. Algorithm-Red-1: hybrid quantum-classical research archive (parameterized circuits, exact parity-moment recovery, and verified QPU job records). https://github.com/8-bit-riely/algorithm-red-1

---

Hardware executions on Sirius, Garnet, and Emerald were performed. Results are hybrid quantum-classical. The archive records both the measurements that were used and the limits of what those updates demonstrated.
