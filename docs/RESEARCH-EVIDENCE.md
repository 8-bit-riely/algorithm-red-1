# Algorithm Red 1 research evidence

Algorithm Red 1 is a hybrid quantum-classical research program by Riely Dionne. It studies how circuit design changes measured outcomes, how those outcomes reveal relationships between bits, and how measured feedback can change a classical learner's retained parameters.

## Circuit design on Sirius

In the matched physical comparison, C03 reached the target bit string in 2,512 of 6,000 shots (41.87%), versus 1,928 of 6,000 (32.13%) for B0. The difference was in the same direction in all ten matched pairs. The prespecified two-sided randomization calculation gives 2/252 (0.00794). Three quality controls failed in the earlier exploratory campaign, and the original absolute-fidelity threshold also failed in the matched follow-up. The follow-up tests the ordering contrast. Its 20 primary jobs belong to the separate October control session in the broader inventory. The public audit repeats the randomization calculation from the retained pair totals.

## Pathway tests on Emerald

With control bit 6 high and the other four controls low, target bit 11 read high in 236/258 shots with the connections intact, 228/241 after the neighboring bit-5 cut, and 22/233 after the bit-6 cut. With both bits 2 and 6 high and the other three controls low, the bit-6 cut reversed the result from 12/128 to 113/125. The neighboring cut gave 5/121. All totals come from four matched blocks. The verifier recomputes both sets from the original Emerald50 return bodies. The hardware results identify a dependence on which submitted connection is removed in each control context. The target-phase sweep is an ideal replay.

## Physical feedback and retained learning

The retained Sirius42 child is the exact starting checkpoint for Garnet42. Within Garnet42, 18 QPU jobs supplied 14,400 shot records across three learning episodes. A classical native optimizer used branch measurements and verified task outcomes to commit three successive children. The first episode passed the frozen measurement-sensitivity gate and changed 32 branch angles. The next two held the branch while the core continued updating. The chain ends at B105. The paired evaluations kept the same selected actions.

The public replay follows this measured case through original results, logical histograms, the four means and full covariance of the mean for each of the 18 measured inputs, the sensitivity decisions from the archived scalar loss and variance inputs, and the three recorded checkpoint links. The four features are target Z, average source Z over the branch mask, average source Z over its complement, and the target–selected-source product. The result uses the joint outcomes from each job. The gate combines four recorded variance contributions under the independent-jobs approximation. It does not model drift.

## Audit files and execution

| Campaign | Original result wrappers | Physical readouts |
| --- | ---: | ---: |
| Sirius30 | 30 | 18,000 |
| Garnet42 | 42 | 33,600 |
| Emerald32 | 32 | 25,600 |
| Emerald50 | 50 | 60,000 |
| **Four-campaign release** | **154** | **137,200** |

The broader local audit re-decoded at least 275 distinct physical jobs and 229,060 readouts, including these 154. The additional 121 jobs and 91,860 readouts are outside the release ZIPs. The separately re-decoded 152,555,520 Aer samples are simulated. The retained q128 model comes from the Aer128 lineage.

From the repository root, run the verifier with the two checked-in ZIPs in place.

```sh
python3 -I -S -B verify-evidence.py
```

Tested with **CPython 3.14.10** using only the standard library. The verifier uses an isolated subprocess for ALGO-1557 and runs the ideal example, one actual 800-readout Emerald32 S04 projection, and all five bundled tests. The measured example reconstructs the joint table exactly, with `P(C=1 | A=1, B=0) = 2/3` from 15 observed cases. In this projection A, B, and C are logical bits 5, 6, and 11.

- [Original evidence and allowlisted records](../Algorithm-Red-1-Audit-Evidence.zip) contains the 154 byte-identical result wrappers, 108 exact OpenQASM exports, 154 per-job proof projections, and the three Garnet receipt projections. Its SHA-256 is `78d2d69b43a4ec4741f646452b166e7cd71ac5f1b593878652d1ad4fed79fe36`.
- [Measured word and histogram bundle](../Algorithm-Red-1-Measured-Evidence-6455.zip) contains the 137,200 ordered words, count tables, the saved lineage links and ALGO-1557 with its tests. Its SHA-256 is `6455a7f90a6f3282f100e5298a9176424b9a2237d7364e3c19c6b9a3e5895a58`.
- Both ZIPs include member-level `SHA256SUMS`. Original hashes in the proof projections refer to the archived objects. The manifest hashes the bytes included here. The original result and included QASM hashes both verify against the archived commitments. Proof projections are new files and have their own hashes.

## Independent audit questions

1. **Remaining evidence, proofs, and checkpoints.** The evidence supplement now provides all 154 original returned result bodies and 108 submitted OpenQASM files. Its 154 proof projections preserve original source, result, and applicable proof and job-record commitments. The 46 QASM exports held for review are Emerald32 S07–S10 and S23–S26, Emerald50 S11–S14 and S45–S48, and Garnet42 S07–S36. These are transfer, learning, and evaluation exports with bound parameters. Original job rosters and unredacted proofs include provider identifiers. The QPY transports, full checkpoint bytes, native learner, unredacted task and optimizer receipts, and account or authority material remain in the owner archive.
2. **ALGO-1557 from a clean environment.** The public command above exercises the three byte-identical public ALGO-1557 files in the bundled source, its bundled extensions, and the bundled test file. The exact tested version is CPython 3.14.10 in isolated mode with site initialization disabled and no third-party dependencies. The 800-shot case exercises measured counts. The ideal example is simulated.
3. **Independent hardware-provider verification.** The returned result bodies contain shot data and a generic circuit label. They carry no public provider signature or job lookup handle. The repo allows independent checks against retained archive hashes. Provider-side authentication of individual historical jobs would require provider-authorized access or provider-issued attestations that match the original job records.
4. **Raw results through a checkpoint.** The Garnet replay recomputes the 18 histograms and feature means/covariances from original returned words. It reconstructs the frozen update/hold decision from retained scalar losses and variance contributions and checks the linkage of the recorded decisions, validation, and child commitments. To generate the checkpoint from scratch, a reviewer would still need the initial Sirius42 checkpoint (`2077e69a…`), the native update implementation and frozen policy, sanitized replayable task inputs and verifiable outcomes, and the reference child bytes including B105. The replay deliberately uses recorded losses and variance contributions. It does not recompute native loss sensitivities or adjoints, execute the resource task, or generate checkpoint bytes.
5. **What the verifier establishes.** Public mode verifies both archive hashes and manifests, the original result hashes, exact order and counts of returned shot words, available OpenQASM hashes, specified aggregation and statistical checks, and internal consistency of the projected learning links. It establishes archive integrity and repeatable analysis. Provider attribution, timestamps, compiled physical placement, and optimization are outside that check. The separate owner mode verifies the full retained evidence tree and B105 file identity.
6. **Unaffiliated review or replication.** No publicly documented unaffiliated review or replication was located for this release. The recorded checks are retained-evidence reviews and reproductions of that evidence.
7. **MIT scope.** The [Windows license](../windows-x64/LICENSE) names `examples/smoke1287.cpp` and the original ALGO-1557 Python implementation, hybrid example, and tests under `source/1557/` in that package. It excludes the bridge. The [notice](../windows-x64/NOTICE.md) also identifies the snapshots, supporting headers, coefficients, QASM, and hardware evidence as outside the grant. The new evidence files are supplied for inspection and audit under their existing terms. This update makes no broader license grant.
