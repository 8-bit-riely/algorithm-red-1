# Algorithm-Red-1

**Algorithm Red 1 is Riely Dionne’s quantum research release.** See [Research evidence](docs/RESEARCH-EVIDENCE.md) for the measured Sirius, Emerald, and Garnet results and the retained learning lineage.

Parameterized circuits ran on Sirius, Garnet, and Emerald. On Sirius, C03 reached the target in 2,512/6,000 shots against 1,928/6,000 for B0 in the matched control. On Emerald, cutting the submitted bit-6 pathway reduced the target-high fraction from 236/258 to 22/233 with bit 6 high and the other controls low. In the hybrid learner, the retained Sirius42 child became Garnet42’s parent. The Garnet feedback chain ends at B105.

## What is in the archive

- **Parameterized circuit models.** Retained q128 profile (128 classical angles across eight 6-qubit modules) and related 256-angle work. Circuits can be simulated on CPU or were executed on hardware.
- **ALGO-1557 — exact parity-moment recovery.** Rational-arithmetic library that reconstructs higher-order Walsh/parity moments from lower-order means plus same-shot covariances. Given binary counts it can rebuild the joint table, compute conditionals, or certify which relationships remain unidentified when only partial statistics are kept. Works on simulated or measured data.
- **Hardware campaigns (154 jobs, 137,200 shots).**
  - Sirius30 (backend recorded as QPU-SIRIUS-24PQ): 30 jobs, 18,000 shots — circuit comparison and device-response work.
  - Garnet42: 42 jobs, 33,600 shots — diagnostics plus the physical-feedback learning episodes.
  - Emerald32 + Emerald50: 82 jobs, 85,600 shots — joint-measurement campaigns and named-input bridge material.
  - The public supplement includes every original result wrapper, 108 exact OpenQASM sources and 154 proof projections. The broader local audit covers at least 275 physical jobs and 229,060 shots including these four campaigns. Aer simulation is accounted for separately.
- **Hybrid learning trail (Garnet).** 18 physical jobs supplied 14,400 measured shots across three episodes. Branch measurements from ALGO-1287 and ALGO-1636 fed a classical optimizer; verified task outcomes produced three committed children. A physical sensitivity check authorized one branch-angle update; later episodes held those angles while the core updated. The final child hash matches the retained B105 checkpoint. Quantum hardware supplied the measurements and classical code performed the updates.
- **Verification and audit.** Run `python3 -I -S -B verify-evidence.py` from this checkout with the two bundled ZIPs. The command checks both archives and recomputes every histogram from the original result wrappers.
- **Additional research material.** Phase-learner experiments, frame-design and operator studies, and capacity comparisons (under research-revisions in the full archive). These explore readout and feature choices; they do not silently replace the retained checkpoints.

## What others can use it for

- **Exact recovery from measurement counts.** Feed ALGO-1557 binary counts (or means + same-shot covariances) and obtain a certified joint table, a conditional probability, or an explicit list of which higher-order moments are still free. Useful whenever you have partial statistics and need to know what they do and do not determine. The hybrid example shows the difference: pairs alone leave a conditional unidentified; the recovered joint identifies it.
- **Reproducible analysis.** Follow the archived result hash, circuit binding, measured features, and checkpoint commitments through the [public evidence files](docs/RESEARCH-EVIDENCE.md#audit-files-and-execution).
- **Garnet measured case.** Recompute decoded measurements, feature means and covariance, and the update/hold gate from recorded loss inputs. Follow the recorded checkpoint commitments. Generating B105 also requires the private starting state and native replay inputs.
- **Reference for current-hardware practice.** Small modules, real provider jobs, and hash-pinned results from hybrid loops on current QPUs.
- **Building block for AI-assisted workflows.** Point a coding assistant at the 1557 sources or the verification script when you need exact moment recovery or a hash-checked hardware trail. The code is ordinary Python/C++ with clear entry points; no special runtime is required for the recovery library.

## Repository layout

- `README.md` — this file
- `START-HERE.md` — orientation and how to trace hardware into a model
- `verify-evidence.py` — runs the public audit by default and also supports the authorized full owner tree
- [Original result bodies, circuits, and proof projections](Algorithm-Red-1-Audit-Evidence.zip)
- [Measured shot words, histograms, lineage links, and ALGO-1557 tests](Algorithm-Red-1-Measured-Evidence-6455.zip)
- `02-algorithms/1557/current/` — public ALGO-1557 library and hybrid example
- `windows-x64/` — cleaned Windows distribution notes, LICENSE, NOTICE, campaign summary, example circuits
- `03-hardware/` — source example for Sirius30
- `UPLOAD-NOTE.md` — publication scope

Large private checkpoints, Fedora-specific binaries, and absolute internal paths are omitted or scrubbed. Windows executables remain in the original distribution ZIP (see `windows-x64/BINARIES.md`).

## Running the audit

```sh
python3 -I -S -B verify-evidence.py
```

The public path was tested with CPython 3.14.10 and the standard library only. It includes an ideal ALGO-1557 example, a measured Emerald32 projection and five tests. The [research evidence](docs/RESEARCH-EVIDENCE.md#independent-audit-questions) records the public replay scope, provider authentication, full checkpoint reproduction and licensing boundaries.

## License

See `windows-x64/LICENSE` and `windows-x64/NOTICE.md`. The MIT grant covers the listed original ALGO-1557 Python files and the small smoke example. Other materials retain their existing notices. No warranty.

## Citation

Riely Dionne. Algorithm-Red-1: hybrid quantum-classical research archive (parameterized circuits, exact parity-moment recovery, and verified QPU job records). https://github.com/8-bit-riely/algorithm-red-1

---

Hardware executions on Sirius, Garnet, and Emerald were performed. Results are hybrid quantum-classical.
