# Algorithm Red 1: research evidence

Algorithm Red 1 is a hybrid quantum-classical research program by Riely Dionne. It studies how circuit design changes measured outcomes, how those outcomes reveal relationships between bits, and how measured feedback can change a classical learner's retained parameters.

## Circuit design on Sirius

In a matched physical comparison, one ordering of the submitted circuit reached the target bit string in 2,512 of 6,000 shots (41.87%), versus 1,928 of 6,000 (32.13%) for the reference ordering. The difference was in the same direction in all ten matched job pairs. This was a circuit-ordering comparison on the same task.

## Pathway tests on Emerald

With control bit 6 high and the other controls low, target bit 11 read high in 236/258 shots with the connections intact, 228/241 after the neighboring bit-5 cut, and 22/233 after the bit-6 cut. With both selected controls high, the bit-6 cut reversed the effect: 12/128 target-high shots with the circuit intact versus 113/125 with the bit-6 connection cut. The neighboring cut gave 5/121. The hardware results identify a dependence on which submitted connection is removed in each control context.

## Physical feedback and retained learning

A retained Sirius42 checkpoint is the starting checkpoint for Garnet42. Within Garnet42, 18 QPU jobs supplied 14,400 shot records across three learning episodes. A classical native optimizer used measured branch feedback and verified task outcomes to update the retained model. A physical sensitivity check supported a branch update in the first episode; the branch was held fixed in the next two while the core continued updating. The retained sequence ends at B105.

## Audit scope and evidence

The Red 1 handoff covers four named campaigns: 154 jobs and 137,200 shots. A wider local reconciliation across nine sessions accounts for at least 275 distinct physical jobs and 229,060 shots. The former is a subset; the figures are not additive. The audit matched job IDs, verified saved source and result hashes, and rebuilt count tables from retained shot strings. The learning review checked the three recorded updates against their retained checkpoints. The target-phase sweep is an ideal circuit replay, separate from the measured pathway tests. The local reconciliation counted 152,555,520 simulated Aer samples separately from physical measurements.

The public tree includes a [campaign summary](../windows-x64/evidence/campaign-summary.json) and [a Sirius source example](../03-hardware/Sirius30/circuits/S01.qasm3). The full [offline verifier](../verify-evidence.py) requires the separately retained owner archive. The measurements, audit of retained records, and a new provider run are different steps. Raw shots, provider job IDs, and checkpoints are not included here.
