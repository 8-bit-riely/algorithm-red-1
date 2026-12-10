# Algorithm Red 1: research evidence

Algorithm Red 1 is a hybrid quantum-classical research program by Riely Dionne. It studies how circuit design changes measured outcomes, how those outcomes reveal relationships between bits, and how measured feedback can change a classical learner's retained parameters.

## Circuit design on Sirius

In a matched physical comparison, one ordering of the submitted circuit reached the target bit string in 2,512 of 6,000 shots (41.87%), versus 1,928 of 6,000 (32.13%) for the reference ordering. The difference was in the same direction in all ten matched job pairs. This was a circuit-ordering comparison on the same task.

## Pathway tests on Emerald

With control bit 6 high and the other controls low, target bit 11 read high in 236/258 shots with the connections intact, 228/241 after the neighboring bit-5 cut, and 22/233 after the bit-6 cut. With both selected controls high, the bit-6 cut reversed the effect: 12/128 target-high shots with the circuit intact versus 113/125 with the bit-6 connection cut. The neighboring cut gave 5/121. The hardware results identify a dependence on which submitted connection is removed in each control context.

## Physical feedback and retained learning

A retained Sirius42 checkpoint is the starting checkpoint for Garnet42. Within Garnet42, 18 QPU jobs supplied 14,400 shot records across three learning episodes. A classical native optimizer used measured branch feedback and verified task outcomes to update the retained model. A physical sensitivity check supported a branch update in the first episode; the branch was held fixed in the next two while the core continued updating. The retained sequence ends at B105.

## Audit scope and evidence

**[Download the measured evidence and replay verifier](../Algorithm-Red-1-Measured-Evidence-6455.zip).** This bundle contains all 137,200 measured shot words from the 154 release jobs, expected count tables, per-job hash commitments, and the recorded Garnet42-to-B105 checkpoint links. Extract it and run `python3 verify.py` to rebuild and check every count table. The bundled ALGO-1557 example and its five tests passed in an isolated CPython 3.14.10 run with no third-party packages.

**Red 1 release audit (retained records).** For all 154 jobs and 137,200 shots across the four release campaigns, the local review matched job IDs, checked the saved source and result hashes, and rebuilt the count tables from the retained shot strings. The learning review compared the three recorded updates with the retained checkpoints.

**Broader research inventory.** A separate reconciliation of records across nine sessions identified at least 275 distinct physical jobs and 229,060 shots, including the 154 release jobs. The additional 121 jobs were counted in the inventory; the shot-by-shot reconstruction described above covers the release subset. The inventory also counted 152,555,520 Aer simulator samples separately. The target-phase sweep was an ideal circuit replay, separate from the measured pathway tests.

The public tree includes a [campaign summary](../windows-x64/evidence/campaign-summary.json) and [a Sirius source example](../03-hardware/Sirius30/circuits/S01.qasm3). The full [offline verifier](../verify-evidence.py) requires the separately retained owner archive. The measurements, audit of retained records, and a new provider run are different steps. Original provider wrappers, provider job IDs, and checkpoint files remain in the separate owner archive.

## Independent audit: seven review questions

1. **Remaining evidence, proofs, and checkpoints.** The release provides the [campaign summary](../windows-x64/evidence/campaign-summary.json), [Sirius circuit source](../03-hardware/Sirius30/circuits/S01.qasm3), and [verifier source](../verify-evidence.py). A complete review of the 154-job release also needs the archived `AUDIT-INDEX.json`, hash manifest, campaign rosters and raw result records, circuit bindings, proof records, and retained learning checkpoints listed in [START-HERE](../START-HERE.md). Those supporting files remain in the owner archive. This repository does not announce a date or grant permission for their release.

2. **ALGO-1557 from a clean environment.** The [public source and run instructions](../02-algorithms/1557/current/README.md) specify Python 3.10 or newer for the standalone parity-recovery example. It uses Python standard-library modules and the bundled `relational_operations` package; no QPU credentials are needed for the ideal example. A clean-environment run certificate with an exact interpreter version for this public revision is not included. This is separate from reproducing the archived hardware-to-model work.

3. **Sirius, Garnet, and Emerald provider verification.** The local audit compares stored job IDs, result files, and hashes. Independent provider confirmation of those specific historical jobs would require provider-authorized access or an independently verifiable provider attestation matched to the jobs. The public release supplies neither; a new run would be a replication, not authentication of the archived jobs.

4. **Raw results through a retained checkpoint.** [START-HERE](../START-HERE.md) identifies the Garnet42-to-B105 case: 18 physical jobs, 14,400 shots, and three retained updates. A third-party rerun needs the raw results and their decoding inputs, the initial checkpoint, the optimizer and its run configuration, and the expected outputs and checkpoint hashes for each update. The public files document the case; they do not form a runnable end-to-end bundle.

5. **What `verify-evidence.py` checks.** With the full archive, the [offline verifier](../verify-evidence.py) checks the evidence index, saved job records and shot totals, file hashes, the retained learning chain, and the final B105 checkpoint identity. It checks internal consistency against the retained files. It does not authenticate records with the provider, submit a circuit, or rerun optimization. The separate local shot replay described above rebuilt the count tables.

6. **Unaffiliated review or replication.** This release does not cite a published unaffiliated replication or review. The retained-record review described here is a local review.

7. **MIT scope and remaining material.** The [license](../windows-x64/LICENSE) names `examples/smoke1287.cpp` and the original ALGO-1557 Python implementation, hybrid example, and tests under `source/1557/`, excluding `source/1557/bridge/` (paths are relative to the Windows distribution). It excludes coefficients, hardware records, QASM, the bridge, and imported source. The [notice](../windows-x64/NOTICE.md) preserves existing file-specific terms; there is no repository-wide MIT grant.
